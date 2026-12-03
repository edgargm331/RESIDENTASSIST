#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pedi Assist v1.3: el chip de paciente (#px-chip-label) y los KPI se actualizan al abrir la app.
Causa: loadFichas() cargaba fichas y activeFichaId pero no llamaba a updatePxIndicators() (solo saveFichas()).
Arranque y restauracion de respaldo llaman a loadFichas(), asi que el chip se quedaba en "Px" hasta guardar.
Arreglo: updatePxIndicators() al final de loadFichas(), fuera del try/catch (los nodos kpi-px-status,
kpi-px-sub, urg-entrega-sub y px-chip-label existen en la app). Prueba nueva: guarda una ficha en
KA("fichas")/KA("active_ficha"), llama loadFichas(), comprueba las iniciales y restaura el estado exacto.
Pruebas 45 -> 46.
Uso: patch_pedi_v13.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "pedi" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"pedi v1.3: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contador
rep('Pedi Assist v1.2 · Tema "Base44"', 'Pedi Assist v1.3 · Tema "Base44"')
rep('<span class="spec-pill">PEDI · v1.2</span>', '<span class="spec-pill">PEDI · v1.3</span>')
rep('<strong>Pedi Assist v1.2</strong> · Base Resident Assist', '<strong>Pedi Assist v1.3</strong> · Base Resident Assist')
rep('Ajustes · Pedi Assist v1.2', 'Ajustes · Pedi Assist v1.3')
rep('specialty: "pediatria", version: "1.2"', 'specialty: "pediatria", version: "1.3"')
rep('Autodiagnóstico determinístico (45 pruebas)', 'Autodiagnóstico determinístico (46 pruebas)')
rep('Ejecutar pruebas (45)', 'Ejecutar pruebas (46)')
rep('& 45 PRUEBAS', '& 46 PRUEBAS')
rep('// 45 Pruebas Determin', '// 46 Pruebas Determin')

# 2) Arreglo: indicadores del paciente al cargar las fichas
rep("""          activeFichaId = localStorage.getItem(KA("active_ficha")) || (fichas[0]?.id || null);
        } catch { fichas = []; activeFichaId = null; }
      }""", """          activeFichaId = localStorage.getItem(KA("active_ficha")) || (fichas[0]?.id || null);
        } catch { fichas = []; activeFichaId = null; }
        updatePxIndicators(); /* chip y KPI del paciente al abrir la app y al restaurar un respaldo */
      }""")

# 3) Prueba nueva
rep("""]
        ];
        let ok = 0; const fails = [];""", """],
          ["v1.3: al cargar las fichas, el chip de paciente muestra las iniciales de la ficha activa", () => {
            const kf = KA("fichas"), ka = KA("active_ficha");
            const oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId;
            const chip = $("btn-new-patient"), had = chip.classList.contains("has-ficha");
            const ids = ["px-chip-label", "kpi-px-status", "kpi-px-sub", "urg-entrega-sub"], prev = ids.map((i) => $(i).textContent);
            try {
              localStorage.setItem(kf, JSON.stringify([{ id: "ra-test-chip", nombre: "Juan Pérez López" }]));
              localStorage.setItem(ka, "ra-test-chip");
              loadFichas();
              return $("px-chip-label").textContent.indexOf("JPL") === 0 && $("kpi-px-status").textContent.indexOf("JPL") === 0 && chip.classList.contains("has-ficha");
            } finally {
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA;
              ids.forEach((i, n) => { $(i).textContent = prev[n]; });
              chip.classList.toggle("has-ficha", had);
            }
          }]
        ];
        let ok = 0; const fails = [];""")

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"pedi v1.3 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 4) sw.js
edit("apps/pedi/sw.js", [("Pedi Assist v1.2", "Pedi Assist v1.3"), ('const CACHE_NAME = "pedi-assist-v1.2";', 'const CACHE_NAME = "pedi-assist-v1.3";')])

# 5) Hub
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "pedi",')
j = hub.index("\n        {", i)
card = hub[i:j]
assert card.count('version: "v1.2"') == 1 and card.count('"45 pruebas"') == 1, "pedi: tarjeta del Hub"
card = card.replace('version: "v1.2"', 'version: "v1.3"').replace('"45 pruebas"', '"46 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 6) Documentos
edit("README.md", [("Pedi Assist v1.2  (45 pruebas)", "Pedi Assist v1.3  (46 pruebas)")])
edit("CLAUDE.md", [("| pedi | Pedi Assist | v1.2 | 45 |", "| pedi | Pedi Assist | v1.3 | 46 |")])
edit("docs/Resident-Assist-plan.md", [
    ("| Pedi | `residentassist.app/apps/pedi/` | v1.2 (45 pruebas, Vision IA con recorte) |", "| Pedi | `residentassist.app/apps/pedi/` | v1.3 (46 pruebas, chip de paciente al abrir) |"),
    ("Pedi 45/45 (v1.2, Vision IA con recorte)", "Pedi 46/46 (v1.3, chip de paciente al abrir)"),
])

print("pedi v1.3: parche completo")
