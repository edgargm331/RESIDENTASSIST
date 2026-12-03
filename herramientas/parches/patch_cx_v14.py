#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cx Assist v1.4: el chip de paciente (#px-chip-label) y los KPI se actualizan al abrir la app.
Causa: loadFichas() cargaba fichas y activeFichaId pero no llamaba a updatePxIndicators() (solo saveFichas()).
Arranque y restauracion de respaldo llaman a loadFichas(), asi que el chip se quedaba en "Px" hasta guardar.
Arreglo: updatePxIndicators() al final de loadFichas(), fuera del try/catch (los nodos kpi-px-status,
kpi-px-sub, urg-entrega-sub y px-chip-label existen en la app). Prueba nueva: guarda una ficha en
KA("fichas")/KA("active_ficha"), llama loadFichas(), comprueba las iniciales y restaura el estado exacto.
Pruebas 40 -> 41.
Uso: patch_cx_v14.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "cx" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"cx v1.4: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contador
rep('Cx Assist v1.3 · Tema "Base44"', 'Cx Assist v1.4 · Tema "Base44"')
rep('<span class="spec-pill">CX · v1.3</span>', '<span class="spec-pill">CX · v1.4</span>')
rep('<strong>Cx Assist v1.3</strong> · Base Resident Assist', '<strong>Cx Assist v1.4</strong> · Base Resident Assist')
rep('Ajustes · Cx Assist v1.3', 'Ajustes · Cx Assist v1.4')
rep('specialty: "cirugia", version: "1.3"', 'specialty: "cirugia", version: "1.4"')
rep('Autodiagnóstico determinístico (40 pruebas)', 'Autodiagnóstico determinístico (41 pruebas)')
rep('Ejecutar pruebas (40)', 'Ejecutar pruebas (41)')
rep('& 40 PRUEBAS', '& 41 PRUEBAS')
rep('// 40 Pruebas Determin', '// 41 Pruebas Determin')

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
          ["v1.4: al cargar las fichas, el chip de paciente muestra las iniciales de la ficha activa", () => {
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
        assert t.count(old) == 1, f"cx v1.4 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 4) sw.js
edit("apps/cx/sw.js", [("Cx Assist v1.3", "Cx Assist v1.4"), ('const CACHE_NAME = "cx-assist-v1.3";', 'const CACHE_NAME = "cx-assist-v1.4";')])

# 5) Hub
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "cx",')
j = hub.index("\n        {", i)
card = hub[i:j]
assert card.count('version: "v1.3"') == 1 and card.count('"40 pruebas"') == 1, "cx: tarjeta del Hub"
card = card.replace('version: "v1.3"', 'version: "v1.4"').replace('"40 pruebas"', '"41 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 6) Documentos
edit("README.md", [("Cx Assist v1.3    (40 pruebas)", "Cx Assist v1.4    (41 pruebas)")])
edit("CLAUDE.md", [("| cx | Cx Assist | v1.3 | 40 |", "| cx | Cx Assist | v1.4 | 41 |")])
edit("docs/Resident-Assist-plan.md", [
    ("| Cx | `apps/cx/` | v1.3 (40 pruebas, Vision IA con recorte) |", "| Cx | `apps/cx/` | v1.4 (41 pruebas, chip de paciente al abrir) |"),
    ("Cx 40/40 (v1.3, Vision IA con recorte)", "Cx 41/41 (v1.4, chip de paciente al abrir)"),
])

print("cx v1.4: parche completo")
