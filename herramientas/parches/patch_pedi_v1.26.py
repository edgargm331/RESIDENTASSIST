# -*- coding: utf-8 -*-
"""
Parche atomico Pedi Assist v1.26 (Hito 4 · DOSIS-CANONICAS #4).

Unifica amoxicilina/clavulanato en OMA pediatrica (amoxiclav_oma, formulacion 14:1
600/42.9 mg/5 mL):
- Sube maxDoseMg de 1,000 a 2,000 mg y maxDayMg de 2,000 a 4,000 mg de amoxicilina
  aclarando que la relacion 14:1 limita el clavulanato.
- Sube version/cache a v1.26 (pedi-assist-v1.26) y agrega prueba deterministica #88.
"""
import io
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SW_PATH = os.path.join(ROOT, "apps", "pedi", "sw.js")
HTML_PATH = os.path.join(ROOT, "apps", "pedi", "index.html")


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
    sw = sub_once(sw, "// sw.js — Service Worker Offline-First para Pedi Assist v1.25 (Núcleo Resident Assist)", "// sw.js — Service Worker Offline-First para Pedi Assist v1.26 (Núcleo Resident Assist)", "pedi/sw.js comment")
    sw = sub_once(sw, 'const CACHE_NAME = "pedi-assist-v1.25";', 'const CACHE_NAME = "pedi-assist-v1.26";', "pedi/sw.js CACHE_NAME")
    write_text(SW_PATH, sw)

    html = read_text(HTML_PATH)
    repls = [
        ("       Pedi Assist v1.25 · Tema \"Base44\" (Núcleo Resident Assist)", "       Pedi Assist v1.26 · Tema \"Base44\" (Núcleo Resident Assist)"),
        ('<h1>Pedi Assist <span class="spec-pill"><span class="pill-pre">PEDI · </span>v1.25</span></h1>', '<h1>Pedi Assist <span class="spec-pill"><span class="pill-pre">PEDI · </span>v1.26</span></h1>'),
        ("<strong>Pedi Assist v1.25</strong>", "<strong>Pedi Assist v1.26</strong>"),
        ('<h3 id="cfg-title">Ajustes · Pedi Assist v1.25</h3>', '<h3 id="cfg-title">Ajustes · Pedi Assist v1.26</h3>'),
        ("<h4>Autodiagnóstico determinístico (87 pruebas)</h4>", "<h4>Autodiagnóstico determinístico (88 pruebas)</h4>"),
        ('<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (87)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (88)</button>'),
        ('version: "1.25", prefix: "ra_v1_"', 'version: "1.26", prefix: "ra_v1_"'),
        (
            'amoxiclav_oma: { name: "Amoxi/Clav dosis alta 600/42.9 mg/5 mL (90 mg/kg/día · OMA)", gen: "Amoxicilina con ácido clavulánico", pres: "suspensión 600 mg/42.9 mg en 5 mL", mgKgDay: 90, freq: 12, concMg: 600, concMl: 5, maxDoseMg: 1000, maxDayMg: 2000, bl: true, note: "OMA resistente / con alimentos" },',
            'amoxiclav_oma: { name: "Amoxi/Clav dosis alta 600/42.9 mg/5 mL (90 mg/kg/día · OMA)", gen: "Amoxicilina con ácido clavulánico", pres: "suspensión 600 mg/42.9 mg en 5 mL", mgKgDay: 90, freq: 12, concMg: 600, concMl: 5, maxDoseMg: 2000, maxDayMg: 4000, bl: true, note: "OMA resistente · relación 14:1 (600/42.9) limita clavulanato · con alimentos" },',
        ),
        (
            '              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=pedi&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n            } finally { raStudyLink.close(); }\n          }]\n        ];',
            '              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=pedi&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n            } finally { raStudyLink.close(); }\n          }],\n          ["v1.26 Amoxi/Clav OMA 14:1 (DOSIS-CANONICAS #4): 90 mg/kg/día con tope 2,000 mg/toma y 4,000 mg/día (25 kg = 1,125 mg sin tope; 50 kg = 2,000 mg)", () => {\n            const r25 = computePediDose(25, "amoxiclav_oma", 72, {});\n            const r50 = computePediDose(50, "amoxiclav_oma", 120, {});\n            return PEDI_MEDS.amoxiclav_oma.maxDoseMg === 2000 && PEDI_MEDS.amoxiclav_oma.maxDayMg === 4000 &&\n              /14:1/.test(PEDI_MEDS.amoxiclav_oma.note) && Math.round(r25.doseMg) === 1125 && !r25.capped && r50.doseMg === 2000 && r50.capped === true;\n          }]\n        ];',
        ),
    ]
    for old, new in repls:
        html = sub_once(html, old, new, "pedi/index.html")
    if "\ufffd" in html:
        sys.exit("ERROR [apps/pedi/index.html]: contiene U+FFFD")
    write_text(HTML_PATH, html)
    print("ok patch_pedi_v1.26: Pedi Assist -> v1.26 (88 pruebas)")


if __name__ == "__main__":
    main()
