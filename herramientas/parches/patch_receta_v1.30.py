# -*- coding: utf-8 -*-
"""
Parche atomico Recetario v1.30 (Hito 4 · DOSIS-CANONICAS #2, #3, #4, #5, #10).

1. Regenera apps/receta/catalogo.js desde docs/recetario-catalogo/ (amoxiclav tope
   explicito 3,000/4,000 mg, metocarbamol 6,000 mg/dia sin POR PRECISAR, rosuvastatina
   TFG < 30 cita FDA EE. UU. / contraindicada en UE).
2. En evalRecetaAlerts (apps/receta/index.html):
   - #3 Paracetamol pediatrico (< 18 anos): limite diario = min(4,000, round(peso * 75))
     cuando edad < 18 y peso > 0 (y 2,000 mg en adulto < 50 kg o hepatopatia).
   - #4 Amoxiclav: tope explicito 4,000 mg/dia en < 18 anos y 3,000 mg/dia en adulto.
   - #5 Amoxicilina/Amoxiclav con TFG < 30 mL/min: aviso amarillo de ajuste de intervalo.
   - #10 Metocarbamol en >= 65 anos: aviso amarillo Beers 2023.
3. Sube version/cache a v1.30 (receta-assist-v1.30) y agrega pruebas deterministicas 132-135.
"""
import io
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SW_PATH = os.path.join(ROOT, "apps", "receta", "sw.js")
HTML_PATH = os.path.join(ROOT, "apps", "receta", "index.html")
GEN_CAT = os.path.join(ROOT, "herramientas", "receta", "generar_catalogo.py")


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
    subprocess.check_call([sys.executable, GEN_CAT], cwd=ROOT)

    sw = read_text(SW_PATH)
    sw = sub_once(sw, "// sw.js — Service Worker Offline-First para Recetario v1.29 (residentassist.app/apps/receta/)", "// sw.js — Service Worker Offline-First para Recetario v1.30 (residentassist.app/apps/receta/)", "receta/sw.js comment")
    sw = sub_once(sw, 'const CACHE_NAME = "receta-assist-v1.29";', 'const CACHE_NAME = "receta-assist-v1.30";', "receta/sw.js CACHE_NAME")
    write_text(SW_PATH, sw)

    html = read_text(HTML_PATH)
    repls = [
        ("    /* Recetario v1.29 · Expediente clínico completo", "    /* Recetario v1.30 · Expediente clínico completo"),
        ('<h1>Recetario <span class="spec-pill">v1.29</span></h1>', '<h1>Recetario <span class="spec-pill">v1.30</span></h1>'),
        ("<h3>Autodiagnóstico determinístico (131 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (135 pruebas)</h3>"),
        ('<button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (127)</button>', '<button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (135)</button>'),
        ('const VERSION = "1.29";', 'const VERSION = "1.30";'),
        (
            '        const emb = !!(px && px.embarazo);\n        const lac = !!(px && px.lactancia);',
            '        const emb = !!(px && px.embarazo);\n        const lac = !!(px && px.lactancia);\n        const limitePara = hepato ? 2000 : (edad !== null && edad < 18 && peso !== null && peso > 0 ? Math.min(4000, Math.round(peso * 75)) : (peso !== null && peso < 50 ? 2000 : 4000));',
        ),
        (
            '          if ((cat.id === "metformina" || cat.id === "nitrofurantoina") && tfg !== null && tfg < 30) {\n            red.push(`⛔ RENAL (${cat.gen}): contraindicado con TFG ${tfg} (< 30 mL/min).`);\n          }',
            '          if ((cat.id === "metformina" || cat.id === "nitrofurantoina") && tfg !== null && tfg < 30) {\n            red.push(`⛔ RENAL (${cat.gen}): contraindicado con TFG ${tfg} (< 30 mL/min).`);\n          }\n          if ((cat.id === "amoxicilina" || cat.id === "amoxiclav") && tfg !== null && tfg < 30) {\n            yellow.push(`⚠️ RENAL (${cat.gen}): con TFG ${tfg} (< 30 mL/min) ajustar intervalo (500 mg cada 12 h si TFG 10–30; cada 24 h si < 10${cat.id === "amoxiclav" ? "; evitar tableta 875/125 mg" : ""}).`);\n          }\n          if (cat.id === "metocarbamol" && edad !== null && edad >= 65) {\n            yellow.push("⚠️ BEERS (Metocarbamol): evitar en adultos ≥ 65 años por sedación, efecto anticolinérgico y riesgo de caídas (AGS Beers 2023).");\n          }',
        ),
        (
            '          if (cat.id === "paracetamol") {\n            totalParacetamolDia += mgDia;\n            const limitePara = (hepato || (peso !== null && peso < 50)) ? 2000 : 4000;\n            if (mgDia > limitePara) red.push(`⛔ SOBREDOSIS Paracetamol (${Math.round(mgDia)} mg/día) rebasa tope de ${limitePara} mg/día.`);',
            '          if (cat.id === "paracetamol") {\n            totalParacetamolDia += mgDia;\n            if (mgDia > limitePara) red.push(`⛔ SOBREDOSIS Paracetamol (${Math.round(mgDia)} mg/día) rebasa tope de ${limitePara} mg/día.`);',
        ),
        (
            '          const topeMg = (cat.id === "amoxicilina" && edad !== null && edad < 18) ? 4000 : parseTopeMg(cat.tope);',
            '          const topeMg = (cat.id === "amoxicilina" && edad !== null && edad < 18) ? 4000 : (cat.id === "amoxiclav" ? (edad !== null && edad < 18 ? 4000 : 3000) : parseTopeMg(cat.tope));',
        ),
        (
            '        if (totalParacetamolDia > ((hepato || (peso !== null && peso < 50)) ? 2000 : 4000)) {\n          red.push(`⛔ ACUMULADO PARACETAMOL (${Math.round(totalParacetamolDia)} mg/día considerando combinaciones) excede el tope seguro.`);\n        }',
            '        if (totalParacetamolDia > limitePara) {\n          red.push(`⛔ ACUMULADO PARACETAMOL (${Math.round(totalParacetamolDia)} mg/día considerando combinaciones) excede el tope seguro de ${limitePara} mg/día.`);\n        }',
        ),
        (
            '            ev2.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x)) &&\n            !evUno.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x));\n        });',
            '            ev2.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x)) &&\n            !evUno.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x));\n        });\n\n        /* v1.30 · Cierre DOSIS-CANONICAS (#2–#5, #10) */\n        t("132. v1.30 Paracetamol pediátrico (45 kg, 12 años) permite 2,700 mg/día (75 mg/kg/d = 3,375 mg) pero en adulto 45 kg dispara ⛔ (> 2,000 mg/d)", () => {\n          const it = [{ catId: "paracetamol", gen: "Paracetamol", freqH: 6, mgToma: 675 }];\n          const pedOk = evalRecetaAlerts(it, normalizePaciente({ nombres: "A", apellidos: "B", edad: 12, peso: 45 }));\n          const pedSobre = evalRecetaAlerts([{ catId: "paracetamol", gen: "Paracetamol", freqH: 6, mgToma: 1000 }], normalizePaciente({ nombres: "A", apellidos: "B", edad: 12, peso: 45 }));\n          const adu = evalRecetaAlerts(it, normalizePaciente({ nombres: "A", apellidos: "B", edad: 35, peso: 45 }));\n          return !pedOk.red.some((x) => /PARACETAMOL/i.test(x)) && pedSobre.red.some((x) => /SOBREDOSIS Paracetamol/.test(x)) && adu.red.some((x) => /SOBREDOSIS Paracetamol/.test(x));\n        });\n\n        t("133. v1.30 Amoxiclav usa tope explícito (4,000 mg/día en < 18 años; 3,000 mg/día en adulto) sin depender de rango ambiguo", () => {\n          const ped = evalRecetaAlerts([{ catId: "amoxiclav", gen: "Amoxicilina con ácido clavulánico", freqH: 12, mgToma: 1800 }], normalizePaciente({ nombres: "A", apellidos: "B", edad: 10 }));\n          const adu = evalRecetaAlerts([{ catId: "amoxiclav", gen: "Amoxicilina con ácido clavulánico", freqH: 12, mgToma: 1800 }], normalizePaciente({ nombres: "A", apellidos: "B", edad: 30 }));\n          return !ped.red.some((x) => /SOBREDOSIS/.test(x)) && adu.red.some((x) => /SOBREDOSIS/.test(x));\n        });\n\n        t("134. v1.30 Amoxicilina y amoxiclav con TFG < 30 mL/min disparan aviso amarillo renal", () => {\n          const a = evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", freqH: 8, mgToma: 500 }], normalizePaciente({ nombres: "A", apellidos: "B", tfg: 22 }));\n          const c = evalRecetaAlerts([{ catId: "amoxiclav", gen: "Amoxicilina con ácido clavulánico", freqH: 12, mgToma: 500 }], normalizePaciente({ nombres: "A", apellidos: "B", tfg: 22 }));\n          return a.yellow.some((x) => /RENAL.*Amoxicilina/.test(x)) && c.yellow.some((x) => /RENAL.*clavulánico/.test(x) && /875\\/125/.test(x));\n        });\n\n        t("135. v1.30 Metocarbamol dispara aviso amarillo Beers en adulto ≥ 65 años y no en 40 años", () => {\n          const m = [{ catId: "metocarbamol", gen: "Metocarbamol", freqH: 8, mgToma: 500 }];\n          const mayor = evalRecetaAlerts(m, normalizePaciente({ nombres: "A", apellidos: "B", edad: 70 }));\n          const joven = evalRecetaAlerts(m, normalizePaciente({ nombres: "A", apellidos: "B", edad: 40 }));\n          return mayor.yellow.some((x) => /BEERS \\(Metocarbamol\\)/.test(x)) && !joven.yellow.some((x) => /BEERS/.test(x));\n        });',
        ),
    ]
    for old, new in repls:
        html = sub_once(html, old, new, "receta/index.html")
    if "\ufffd" in html:
        sys.exit("ERROR [apps/receta/index.html]: contiene U+FFFD")
    write_text(HTML_PATH, html)
    print("ok patch_receta_v1.30: Recetario -> v1.30 (135 pruebas)")


if __name__ == "__main__":
    main()
