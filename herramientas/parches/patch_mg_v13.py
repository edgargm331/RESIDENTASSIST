#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.3: el chip de paciente (#px-chip-label) y los KPI se actualizan al abrir la app.
Causa: loadFichas() cargaba fichas y activeFichaId pero no llamaba a updatePxIndicators() (solo saveFichas()).
Arranque y restauracion de respaldo llaman a loadFichas(), asi que el chip se quedaba en "Px" hasta guardar.
Arreglo: updatePxIndicators() al final de loadFichas(), fuera del try/catch (los nodos kpi-px-status,
kpi-px-sub, urg-entrega-sub y px-chip-label existen en la app). Prueba nueva: guarda una ficha en
KA("fichas")/KA("active_ficha"), llama loadFichas(), comprueba las iniciales y restaura el estado exacto.
Pruebas 35 -> 36.
Uso: patch_mg_v13.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "mg" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"mg v1.3: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# 1) Version visible y contador
rep('MG Assist v1.2 · Tema "Base44"', 'MG Assist v1.3 · Tema "Base44"')
rep('<span class="spec-pill">MG · v1.2</span>', '<span class="spec-pill">MG · v1.3</span>')
rep('<strong>MG Assist v1.2</strong> · Base Resident Assist', '<strong>MG Assist v1.3</strong> · Base Resident Assist')
rep('Ajustes · MG Assist v1.2', 'Ajustes · MG Assist v1.3')
rep('specialty: "mg", version: "1.2"', 'specialty: "mg", version: "1.3"')
rep('Autodiagnóstico determinístico (35 pruebas)', 'Autodiagnóstico determinístico (36 pruebas)')
rep('Ejecutar pruebas (35)', 'Ejecutar pruebas (36)')
rep('& 35 PRUEBAS', '& 36 PRUEBAS')
rep('// 35 Pruebas Determin', '// 36 Pruebas Determin')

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
        assert t.count(old) == 1, f"mg v1.3 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 4) sw.js
edit("apps/mg/sw.js", [("MG Assist v1.2", "MG Assist v1.3"), ('const CACHE_NAME = "mg-assist-v1.2";', 'const CACHE_NAME = "mg-assist-v1.3";')])

# 5) Hub
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "mg",')
j = hub.index("\n        {", i)
card = hub[i:j]
assert card.count('version: "v1.2"') == 1 and card.count('"35 pruebas"') == 1, "mg: tarjeta del Hub"
card = card.replace('version: "v1.2"', 'version: "v1.3"').replace('"35 pruebas"', '"36 pruebas"')
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 6) Documentos
edit("README.md", [("MG Assist v1.2    (35 pruebas)", "MG Assist v1.3    (36 pruebas)")])
edit("CLAUDE.md", [("| mg | MG Assist | v1.2 | 35 |", "| mg | MG Assist | v1.3 | 36 |")])
edit("docs/Resident-Assist-plan.md", [
    ("| MG | `residentassist.app/apps/mg/` | v1.2 (35 pruebas, Vision IA con recorte) |", "| MG | `residentassist.app/apps/mg/` | v1.3 (36 pruebas, chip de paciente al abrir) |"),
    ("MG 35/35 (v1.2, Vision IA con recorte)", "MG 36/36 (v1.3, chip de paciente al abrir)"),
    ("6. **Ya venía así:** el chip de paciente de las apps v1.x no se actualiza al abrirlas (vive en cada app, no en el Hub).",
     "6. ~~**Ya venía así:** el chip de paciente de las apps v1.x no se actualiza al abrirlas~~ corregido en la plantilla A (MG v1.3, Cx v1.4, GyO, MI y Pedi v1.3): `loadFichas()` llama a `updatePxIndicators()`. Falta revisar el mismo caso en Psiq, Urg, Geri y Anest."),
])
edit("pruebas/e2e_ra.cjs", [("'mg-assist-v1.2'", "'mg-assist-v1.3'")])
print("mg v1.3: parche completo")
