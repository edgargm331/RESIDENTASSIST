# -*- coding: utf-8 -*-
"""
Parche atomico ORL Assist v1.17 (Hito 4 · DOSIS-CANONICAS #4).

Unifica amoxiclav_susp para OMA pediatrica resistente en relacion 14:1
(600/42.9 mg/5 mL): tope 2,000 mg/toma y 4,000 mg/dia de amoxicilina
(conservando 45 mg/kg/dia estandar con tope 1,750 mg/dia y 875/125 en adulto).
Sube version/cache a v1.17 (orl-assist-v1.17) y agrega prueba deterministica #94.
"""
import io
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SW_PATH = os.path.join(ROOT, "apps", "orl", "sw.js")
HTML_PATH = os.path.join(ROOT, "apps", "orl", "index.html")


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
    sw = sub_once(sw, "// sw.js — Service Worker Offline-First para ORL Assist v1.16 (Núcleo Resident Assist)", "// sw.js — Service Worker Offline-First para ORL Assist v1.17 (Núcleo Resident Assist)", "orl/sw.js comment")
    sw = sub_once(sw, 'const CACHE_NAME = "orl-assist-v1.16";', 'const CACHE_NAME = "orl-assist-v1.17";', "orl/sw.js CACHE_NAME")
    write_text(SW_PATH, sw)

    html = read_text(HTML_PATH)
    repls = [
        ("       ORL Assist v1.16 · Tema \"Base44\" (Núcleo Resident Assist)", "       ORL Assist v1.17 · Tema \"Base44\" (Núcleo Resident Assist)"),
        ('<h1>ORL Assist <span class="spec-pill">ORL · v1.16</span></h1>', '<h1>ORL Assist <span class="spec-pill">ORL · v1.17</span></h1>'),
        ("<strong>ORL Assist v1.16</strong>", "<strong>ORL Assist v1.17</strong>"),
        ('<h3 id="cfg-title">Ajustes · ORL Assist v1.16</h3>', '<h3 id="cfg-title">Ajustes · ORL Assist v1.17</h3>'),
        ("<h4>Autodiagnóstico determinístico (93 pruebas)</h4>", "<h4>Autodiagnóstico determinístico (94 pruebas)</h4>"),
        ('<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (93)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (94)</button>'),
        ('version: "1.16", prefix: "ra_v1_"', 'version: "1.17", prefix: "ra_v1_"'),
        (
            'amoxiclav_susp: { gen: "Amoxicilina con ácido clavulánico", pres: "suspensión 400 mg/57 mg por 5 mL", mg: null, uni: "mL", uniPl: "mL", via: "oral", bl: true, maxTxt: "45 mg/kg/día de amoxicilina (hasta 90 mg/kg/día con factores de riesgo); tope 1,750 mg/día de amoxicilina" },',
            'amoxiclav_susp: { gen: "Amoxicilina con ácido clavulánico", pres: "suspensión 400 mg/57 mg por 5 mL", mg: null, uni: "mL", uniPl: "mL", via: "oral", bl: true, maxTxt: "45 mg/kg/día estándar (tope 1,750 mg/día); hasta 90 mg/kg/día en OMA resistente usando relación 14:1 (600/42.9 mg/5 mL), tope 2,000 mg/toma y 4,000 mg/día de amoxicilina" },',
        ),
        (
            'g += "• Si no mejora en 48–72 h: amoxicilina-clavulanato (pediátrico 90 mg/kg/día de amoxicilina c/12 h; máx. 1,750 mg/día de amoxicilina en adulto) o ceftriaxona 50 mg/kg IM/IV c/24 h por 1–3 días (máximo por dosis: POR PRECISAR).\\n";',
            'g += "• Si no mejora en 48–72 h: amoxicilina-clavulanato (pediátrico 90 mg/kg/día de amoxicilina c/12 h con relación 14:1, tope 2,000 mg/toma y 4,000 mg/día; adulto 875/125 mg c/12 h, máx. 1,750 mg/día) o ceftriaxona 50 mg/kg IM/IV c/24 h por 1–3 días (máximo por dosis: POR PRECISAR).\\n";',
        ),
        (
            '              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=orl&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n            } finally { raStudyLink.close(); }\n          }]\n        ];',
            '              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=orl&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n            } finally { raStudyLink.close(); }\n          }],\n          ["v1.17 Amoxi/Clav OMA 14:1 (DOSIS-CANONICAS #4): amoxiclav_susp aclara relación 14:1 y tope 2,000 mg/toma y 4,000 mg/día", () => {\n            const oma = buildProtocolData("oma", { peso: 15, edad: 3, omaGrave: true, alergiaBL: false });\n            return /relación 14:1/.test(ORL_DRUGS.amoxiclav_susp.maxTxt) && /2,000 mg\\/toma y 4,000 mg\\/día/.test(ORL_DRUGS.amoxiclav_susp.maxTxt) &&\n              /2,000 mg\\/toma y 4,000 mg\\/día/.test(oma.guide);\n          }]\n        ];',
        ),
    ]
    for old, new in repls:
        html = sub_once(html, old, new, "orl/index.html")
    if "\ufffd" in html:
        sys.exit("ERROR [apps/orl/index.html]: contiene U+FFFD")
    write_text(HTML_PATH, html)
    print("ok patch_orl_v1.17: ORL Assist -> v1.17 (94 pruebas)")


if __name__ == "__main__":
    main()
