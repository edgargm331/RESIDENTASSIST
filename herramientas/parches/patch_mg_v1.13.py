# -*- coding: utf-8 -*-
"""
Parche atomico MG Assist v1.13 (Hito 4 · DOSIS-CANONICAS #2).

Aclara la cita regulatoria de rosuvastatina con TFG < 30 mL/min:
- Mantiene tope 10 mg/dia con TFG < 60 (KDIGO 2013) y max 10 mg/dia (iniciar 5 mg) con TFG < 30
  citando correctamente la ficha FDA EE. UU. y advirtiendo que la ficha europea (UE) la contraindica con DCr < 30 mL/min.
- Sube cache/version a v1.13 (mg-assist-v1.13) y agrega prueba deterministica #149.
"""
import io
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SW_PATH = os.path.join(ROOT, "apps", "mg", "sw.js")
HTML_PATH = os.path.join(ROOT, "apps", "mg", "index.html")


def read_text(path):
    with io.open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_text(path, txt):
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)


def sub_once(text, old, new, ctx):
    n = text.count(old)
    if n != 1:
        sys.exit("ERROR [%s]: esperaba 1 ocurrencia de %r, halle %d" % (ctx, old[:90], n))
    return text.replace(old, new)


def main():
    sw = read_text(SW_PATH)
    sw = sub_once(sw, "// sw.js — Service Worker Offline-First para MG Assist v1.12 (Núcleo Resident Assist)", "// sw.js — Service Worker Offline-First para MG Assist v1.13 (Núcleo Resident Assist)", "mg/sw.js comment")
    sw = sub_once(sw, 'const CACHE_NAME = "mg-assist-v1.12";', 'const CACHE_NAME = "mg-assist-v1.13";', "mg/sw.js CACHE_NAME")
    write_text(SW_PATH, sw)

    html = read_text(HTML_PATH)
    repls = [
        ("       MG Assist v1.12 · Tema \"Base44\" (Núcleo Resident Assist)", "       MG Assist v1.13 · Tema \"Base44\" (Núcleo Resident Assist)"),
        ('<h1>MG Assist <span class="spec-pill">MG · v1.12</span></h1>', '<h1>MG Assist <span class="spec-pill">MG · v1.13</span></h1>'),
        ("<strong>MG Assist v1.12</strong>", "<strong>MG Assist v1.13</strong>"),
        ('<h3 id="cfg-title">Ajustes · MG Assist v1.12</h3>', '<h3 id="cfg-title">Ajustes · MG Assist v1.13</h3>'),
        ('<h4>Autodiagnóstico determinístico (148 pruebas)</h4>', '<h4>Autodiagnóstico determinístico (149 pruebas)</h4>'),
        ('<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (148)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (149)</button>'),
        ('version: "1.12", prefix: "ra_v1_"', 'version: "1.13", prefix: "ra_v1_"'),
        (
            'if (Number.isFinite(tfg) && tfg < 60) ibody += " Rosuvastatina con TFG &lt; 60: máximo 10 mg/día (KDIGO 2013); con TFG &lt; 30, iniciar 5 mg (ficha técnica UE)." + (ind.nivel === "alta" ? " Con intensidad alta, sugiere atorvastatina." : "");',
            'if (Number.isFinite(tfg) && tfg < 60) ibody += " Rosuvastatina con TFG &lt; 60: máximo 10 mg/día (KDIGO 2013); con TFG &lt; 30, iniciar 5 mg y máx. 10 mg/día (ficha FDA EE. UU.; contraindicada en ficha europea UE con DCr &lt; 30 mL/min)." + (ind.nivel === "alta" ? " Con intensidad alta, sugiere atorvastatina." : "");',
        ),
        (
            'rosuvastatina: { gen: "Rosuvastatina", pres: "tabletas de 10 mg", mg: 10, pm: [5, 10, 20], uni: "tableta", via: "oral", max: 40, tfgTope: [{ tfg: 30, max: 10, src: "ficha técnica UE" }, { tfg: 60, max: 10, txt: "KDIGO 2013: máximo 10 mg con TFG < 60" }], pregAvoid: true, crono: true },',
            'rosuvastatina: { gen: "Rosuvastatina", pres: "tabletas de 10 mg", mg: 10, pm: [5, 10, 20], uni: "tableta", via: "oral", max: 40, tfgTope: [{ tfg: 30, max: 10, src: "ficha FDA EE. UU.; contraindicada en ficha europea UE con DCr < 30 mL/min" }, { tfg: 60, max: 10, txt: "KDIGO 2013: máximo 10 mg con TFG < 60" }], pregAvoid: true, crono: true },',
        ),
        (
            'if (est === "rosuvastatina" && t60) guide += "• TFG < 60: rosuvastatina máximo 10 mg/día (KDIGO 2013); con TFG < 30, iniciar 5 mg (ficha técnica UE).\\n";',
            'if (est === "rosuvastatina" && t60) guide += "• TFG < 60: rosuvastatina máximo 10 mg/día (KDIGO 2013); con TFG < 30, iniciar 5 mg y máx. 10 mg/día (ficha FDA EE. UU.; contraindicada en ficha europea UE con DCr < 30 mL/min).\\n";',
        ),
        (
            '            return hip.urgencia && !epocOk.urgencia && epocMal.urgencia && !iraOk.urgencia && /NO prescribir antibiótico/.test(iraOk.manejo.join(" "));\n          }]\n        ];',
            '            return hip.urgencia && !epocOk.urgencia && epocMal.urgencia && !iraOk.urgencia && /NO prescribir antibiótico/.test(iraOk.manejo.join(" "));\n          }],\n          ["v1.13 Rosuvastatina TFG < 30 (DOSIS-CANONICAS #2): cita FDA EE. UU. y contraindicación en ficha UE manteniendo tope 10 mg/día", () => {\n            const w20 = validateReceta([{ key: "rosuvastatina", cant: 1, freq: 24, dias: 30, mgTab: 20 }], { tfg: 25 });\n            const p = buildProtocolData("lipidos", { edad: 62, peso: 72, tfg: 25, redflags: 0, lipInt: "moderada", lipEst: "rosuvastatina" });\n            return MG_DRUGS.rosuvastatina.tfgTope[0].max === 10 && /FDA EE\\. UU\\./.test(MG_DRUGS.rosuvastatina.tfgTope[0].src) && /UE/.test(MG_DRUGS.rosuvastatina.tfgTope[0].src) &&\n              w20.some((x) => x.startsWith("⛔") && /FDA EE\\. UU\\./.test(x) && /UE/.test(x)) && /FDA EE\\. UU\\./.test(p.guide);\n          }]\n        ];',
        ),
    ]
    for old, new in repls:
        html = sub_once(html, old, new, "mg/index.html")
    if "\ufffd" in html:
        sys.exit("ERROR [apps/mg/index.html]: contiene U+FFFD")
    write_text(HTML_PATH, html)
    print("ok patch_mg_v1.13: MG Assist -> v1.13 (149 pruebas)")


if __name__ == "__main__":
    main()
