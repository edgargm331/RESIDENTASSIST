# Geri Assist v1.13 -> v1.14: criterios y citas (DECISIONES-MEDICO filas 71 y 72, 6 dic 2026).
# Fila 71: quetiapina ACB = 3 (ACB 2012); tramadol en ACB deja el valor 2 con «POR PRECISAR»; tramadol y clonazepam
# sin «Fracción III» (quedan Grupo II); metas por CFS: sano HbA1c < 7.0–7.5 % y PA < 130/80 si se tolera (AHA/ACC 2025),
# complejo HbA1c < 8.0 %, muy complejo sin depender de la HbA1c y evitando hipoglucemia (ADA 2026 sec. 13).
# Fila 72: cada protocolo lleva guía y año (Beers 2023, STOPP/START v3 2023); «CENETEC GPC VGI» -> clave y año POR PRECISAR.
# Sin claves nuevas de localStorage. 59 -> 60 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump
H = os.path.join(ROOT, "apps", "geri", "index.html"); W = os.path.join(ROOT, "apps", "geri", "sw.js")
s = rd(H)


def R(a, b, n=1):
    global s
    s = rep(s, eol(s, a), eol(s, b), n)


# --- Fila 71: ACB ---
R('<input type="checkbox" class="vgi-acb-chk" data-acb="1" data-beers="Antipsicótico atípico: vigilar sedación/ortostatismo" data-name="Quetiapina" /> Quetiapina (ACB 1)',
  '<input type="checkbox" class="vgi-acb-chk" data-acb="3" data-beers="Antipsicótico atípico: vigilar sedación/ortostatismo" data-name="Quetiapina" /> Quetiapina (ACB 3)')
R('dias: 14, cant: 1, acb: 1, ctrl: null, beers: "Antipsicótico en demencia:', 'dias: 14, cant: 1, acb: 3, ctrl: null, beers: "Antipsicótico en demencia:')
R('data-beers="Riesgo de delirium y síndrome serotoninérgico" data-name="Tramadol"',
  'data-beers="Riesgo de delirium y síndrome serotoninérgico. Carga anticolinérgica (ACB 2): POR PRECISAR" data-name="Tramadol"')
R('beers: "Opioide débil con riesgo de delirium, hipoglucemia, hiponatremia y caídas." }',
  'beers: "Opioide débil con riesgo de delirium, hipoglucemia, hiponatremia y caídas. Carga anticolinérgica (ACB 2): POR PRECISAR." }')

# --- Fila 71: sin «Fracción III» (queda Grupo II) ---
R('pres: "Cápsulas 50 mg (Fracción III)"', 'pres: "Cápsulas 50 mg"')
R('pres: "Tabletas 0.5 mg (Fracción III)"', 'pres: "Tabletas 0.5 mg"')

# --- Fila 71: metas por CFS ---
R('let targets = "Metas estándar: HbA1c <7.0–7.5 %, PA <130/80 mmHg si bien tolerada. Ejercicio multicomponente y proteína 1.0–1.2 g/kg/d.";',
  'let targets = "Metas estándar (adulto mayor sano): HbA1c < 7.0–7.5 % (ADA 2026 sec. 13), PA < 130/80 mmHg si se tolera (AHA/ACC 2025). Ejercicio multicomponente y proteína 1.0–1.2 g/kg/d.";')
R('targets = "CFS >=6 (Fragilidad moderada-severa): FLEXIBILIZAR metas — HbA1c 8.0–8.5 % (evitar hipoglucemia), PA objetivo 140–150/90 mmHg si asintomático, deprescribir preventivos de largo plazo y priorizar calidad de vida.";',
  'targets = "CFS >=6 (Fragilidad moderada o mayor; salud muy compleja): FLEXIBILIZAR metas — sin depender de la HbA1c; evitar hipoglucemia (ADA 2026 sec. 13). PA: individualizar según fragilidad y tolerancia (AHA/ACC 2025). Deprescribir preventivos de largo plazo y priorizar calidad de vida.";')
R('targets = "CFS 4–5 (Vulnerable / Fragilidad leve): Metas intermedias — HbA1c 7.5–8.0 %, PA <140/90 mmHg, vigilancia estrecha de caídas, polifarmacia y reserva nutricional.";',
  'targets = "CFS 4–5 (Vulnerable / Fragilidad leve; salud compleja): Metas intermedias — HbA1c < 8.0 % (ADA 2026 sec. 13); PA: individualizar según fragilidad y tolerancia (AHA/ACC 2025); vigilancia estrecha de caídas, polifarmacia y reserva nutricional.";')
R('<div class="alert ok" id="fragil-alert">Metas estándar: HbA1c &lt;7.0–7.5 %, PA &lt;130/80 mmHg si bien tolerada. Promover ejercicio multicomponente y proteína 1.0–1.2 g/kg/d.</div>',
  '<div class="alert ok" id="fragil-alert">Metas estándar: HbA1c &lt; 7.0–7.5 % (ADA 2026 sec. 13), PA &lt; 130/80 mmHg si se tolera (AHA/ACC 2025). Promover ejercicio multicomponente y proteína 1.0–1.2 g/kg/d.</div>')
R('ADA Standards of Care Older Adults 2025 (flexibilizar HbA1c 8.0–8.5 % y PA &lt;150/90 en CFS &ge;6).',
  'ADA Standards of Care 2026, sec. 13 (HbA1c &lt; 8.0 % en salud compleja; en muy compleja sin depender de la HbA1c y evitando hipoglucemia); AHA/ACC 2025 (PA: &lt; 130/80 si se tolera; individualizar en fragilidad).')
R('desescalar hipoglucemiantes (meta frágil 7.5–8.5 %)."',
  'desescalar hipoglucemiantes (meta en salud compleja HbA1c < 8.0 %; en muy compleja sin depender de la HbA1c y evitando hipoglucemia, ADA 2026 sec. 13)."')

# --- Fila 72: citas ---
R('CENETEC GPC Valoración Geriátrica Integral. Cortes:', 'CENETEC GPC Valoración Geriátrica Integral (clave y año: POR PRECISAR). Cortes:')
R('<span class="tile-sub">Anticolinérgica · STOPP</span>', '<span class="tile-sub">Anticolinérgica · STOPP/START v3 2023</span>')
R('Beers 2023 · STOPP-START</span>', 'Beers 2023 · STOPP/START v3 2023</span>')
R("Alertas de Geri (Beers 2023, STOPP, carga anticolinérgica)", "Alertas de Geri (Beers 2023, STOPP/START v3 2023, carga anticolinérgica)")
R('''    const GLOSARIO_NOM004 = [''',
'''    /* v1.14 (fila 72): cada protocolo lleva guía y año. Lo no confirmado queda «POR PRECISAR». */
    const PROTO_GUIA_BASE = "AGS Beers 2023 · STOPP/START v3 2023 · GPC CENETEC del tema (clave y año: POR PRECISAR)";
    const PROTO_GUIA_EXTRA = { delirium: " · HELP (Inouye, 1999)", upp: " · NPIAP (año: POR PRECISAR)" };
    Object.keys(PROTOCOLS).forEach((k) => { PROTOCOLS[k].text += "\\nGuía: " + PROTO_GUIA_BASE + (PROTO_GUIA_EXTRA[k] || ""); });

    const GLOSARIO_NOM004 = [''')

# --- Pruebas existentes que fijaban las metas anteriores ---
R('["13. CFS 6 flexibiliza HbA1c y PA", () => GERI.calcCFS(6).lvl === "danger" && GERI.calcCFS(6).targets.includes("8.0–8.5")],',
  '["13. CFS 6 flexibiliza HbA1c y PA", () => GERI.calcCFS(6).lvl === "danger" && GERI.calcCFS(6).targets.includes("sin depender de la HbA1c")],')

# --- Prueba nueva ---
ancho = '''/Máx\\. 400 mg\\/día; > 75 años: máx\\. 300 mg\\/día; TFG < 30 mL\\/min: c\\/12 h, máx\\. 200 mg\\/día/.test(DRUG_CATALOG.tramadol.dosis);
        }]
      ];'''
R(ancho, '''/Máx\\. 400 mg\\/día; > 75 años: máx\\. 300 mg\\/día; TFG < 30 mL\\/min: c\\/12 h, máx\\. 200 mg\\/día/.test(DRUG_CATALOG.tramadol.dosis);
        }],
        ["60. v1.14 (filas 71 y 72): quetiapina ACB 3; tramadol ACB 2 con POR PRECISAR y sin «Fracción III» (Grupo II); metas HbA1c/PA por CFS (ADA 2026, AHA/ACC 2025); protocolos con guía y año", () => {
          const q = DRUG_CATALOG.quetiapina, tr = DRUG_CATALOG.tramadol, cl = DRUG_CATALOG.clonazepam;
          const aq = GERI.evalRxSafety([{ key: "quetiapina" }], { tfg: 65, peso: 65 }).alerts.map((a) => a.msg).join(" | ");
          const chipQ = document.querySelector('.vgi-acb-chk[data-name="Quetiapina"]'), chipT = document.querySelector('.vgi-acb-chk[data-name="Tramadol"]');
          const c2 = GERI.calcCFS(2).targets, c4 = GERI.calcCFS(4).targets, c7 = GERI.calcCFS(7).targets;
          const lb = GERI.evalLabsGeri({ fragil: true, a1c: 6.4 }).alerts.map((a) => a.msg).join(" | ");
          const cen = Array.from(document.querySelectorAll(".ref-text")).filter((e) => e.textContent.indexOf("CENETEC") >= 0);
          return q.acb === 3 && /CARGA ANTICOLINÉRGICA ALTA \\(ACB = 3\\)/.test(aq) && !!chipQ && chipQ.dataset.acb === "3" && /ACB 3/.test(chipQ.parentNode.textContent) &&
            tr.acb === 2 && /ACB 2\\): POR PRECISAR/.test(tr.beers) && !!chipT && chipT.dataset.acb === "2" && /POR PRECISAR/.test(chipT.dataset.beers) &&
            !/Fracción/.test(tr.pres + cl.pres) && tr.ctrl === "Grupo II" && cl.ctrl === "Grupo II" &&
            /7\\.0–7\\.5 %/.test(c2) && /130\\/80/.test(c2) && /ADA 2026 sec\\. 13/.test(c2) && /AHA\\/ACC 2025/.test(c2) &&
            /HbA1c < 8\\.0 %/.test(c4) && /individualizar/.test(c4) &&
            /sin depender de la HbA1c/.test(c7) && /evitar hipoglucemia/.test(c7) && !/8\\.0–8\\.5|150\\/90/.test(c7) && /SOBRETRATAMIENTO/.test(lb) && !/7\\.5–8\\.5/.test(lb) &&
            Object.keys(PROTOCOLS).length === 8 && Object.keys(PROTOCOLS).every((k) => /\\nGuía: AGS Beers 2023 · STOPP\\/START v3 2023 · GPC CENETEC del tema \\(clave y año: POR PRECISAR\\)/.test(PROTOCOLS[k].text)) &&
            /HELP \\(Inouye, 1999\\)/.test(PROTOCOLS.delirium.text) && cen.length >= 1 && cen.every((e) => /POR PRECISAR/.test(e.textContent));
        }]
      ];''')

s = bump(s, [
    ("Geri Assist v1.13 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.14 · Arquitectura Base44 (Resident Assist)"),
    ('<span class="pill-pre">GERI · </span>v1.13</span>', '<span class="pill-pre">GERI · </span>v1.14</span>'),
    ("Geri Assist v1.13 · Resident Assist (residentassist.app)", "Geri Assist v1.14 · Resident Assist (residentassist.app)"),
    ('const RA_APP_VERSION = "1.13";', 'const RA_APP_VERSION = "1.14";'),
    (eol(s, 'app: "geri-assist",\n        version: "1.13",'), eol(s, 'app: "geri-assist",\n        version: "1.14",')),
    ("Autodiagnóstico Clínico Determinístico (59 pruebas)", "Autodiagnóstico Clínico Determinístico (60 pruebas)"),
    ("Ejecutar 59 pruebas determinísticas", "Ejecutar 60 pruebas determinísticas"),
    ("// 14. SUITE DE 59 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 60 PRUEBAS DETERMINÍSTICAS OFFLINE"),
])
wr(H, s)
w = rd(W)
w = rep(w, "Geri Assist v1.13", "Geri Assist v1.14")
w = rep(w, 'const CACHE_NAME = "geri-assist-v1.13";', 'const CACHE_NAME = "geri-assist-v1.14";')
wr(W, w)
print("ok geri v1.14 (60 pruebas)")
