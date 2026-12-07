# Anest Assist v1.14 -> v1.15: filas 70 y 72 de DECISIONES-MEDICO (6 dic 2026, «aprobado todo, adelante»).
#  - Lidocaína IV: bolo <= 1.5 mg/kg y perfusión <= 1.5 mg/kg/h por peso ideal, máx. 24 h (Foo, Anaesthesia 2021); aviso si la bomba lo excede.
#  - Equianalgesia: sin buprenorfina ni nalbufina, con nota (CDC 2022; la nalbufina precipita abstinencia).
#  - Líquidos: objetivo de balance cercano a cero; sin reposición de ayuno si hubo líquidos claros hasta 2 h antes y sin «tercer espacio» (ERAS; ASA 2023).
#  - Citas con guía y año; clave de GPC no confirmada -> «POR PRECISAR»; DAS 2015: versión vigente POR PRECISAR (no se pudo confirmar sin conexión).
# 69 -> 70 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "anest", "index.html"); W = os.path.join(ROOT, "apps", "anest", "sw.js")
s = rd(H)

# 1) Lidocaína IV: rango y nota.
s = rep(s, 'rango: "16–33 mcg/kg/min (1–2 mg/kg/h)", nota: "Usar IBW; máx. 2 mg/kg/h; suspender si bloqueo con AL." },',
        'rango: "16–25 mcg/kg/min (1–1.5 mg/kg/h)", nota: "Usar peso ideal (IBW). Bolo ≤ 1.5 mg/kg y perfusión ≤ 1.5 mg/kg/h; máx. 24 h (Foo, Anaesthesia 2021). Suspender si bloqueo con AL." },')
s = rep(s, '''    return { drug: d, mode, peso, concMcgMl, dose: rnd(dose, 3), mlh: rnd(mlh, 2), mgPorHora: rnd(mgPorHora, 2), mgKgH: rnd(mgPorHora / peso, 2) };''',
        '''    const avisoLido = drugKey === "lidocaina" && rnd(mgPorHora / peso, 3) > LIDO_MAX_MG_KG_H;
    return { drug: d, mode, peso, concMcgMl, dose: rnd(dose, 3), mlh: rnd(mlh, 2), mgPorHora: rnd(mgPorHora, 2), mgKgH: rnd(mgPorHora / peso, 2), avisoLido };''')
s = rep(s, '''  function calcBombaTIVA({''', '''  const LIDO_MAX_MG_KG_H = 1.5;
  const LIDO_AVISO = "Lidocaína IV: la perfusión supera 1.5 mg/kg/h. Máx. 1.5 mg/kg/h por peso ideal y máx. 24 h (Foo, Anaesthesia 2021).";
  function calcBombaTIVA({''')
s = rep(s, '''<strong>Nota:</strong> ${esc(d.nota)}</div>`;
      };
      $("ct-drug")''', '''<strong>Nota:</strong> ${esc(d.nota)}</div>${r.avisoLido ? `<div class="res-box danger" style="font-size:13px">${esc(LIDO_AVISO)}</div>` : ""}`;
      };
      $("ct-drug")''')

# 2) Equianalgesia sin buprenorfina ni nalbufina.
s = rep(s, '''    tramadol_vo:  { nombre: "Tramadol VO", factorToOralMME: 0.2, unidad: "mg" },
    bupre_sl:     { nombre: "Buprenorfina SL", factorToOralMME: 30.0, unidad: "mg" },
    nalbufina_iv: { nombre: "Nalbufina IV", factorToOralMME: 3.0, unidad: "mg" }
  };''', '''    tramadol_vo:  { nombre: "Tramadol VO", factorToOralMME: 0.2, unidad: "mg" }
  };
  const EQ_NOTA_EXCLUIDOS = "Buprenorfina y nalbufina no se convierten con factor lineal (CDC 2022); la nalbufina precipita abstinencia en quien usa opioides.";''')
s = rep(s, 'CDC MME 2022. Metadona excluida de conversión lineal.</div></div>`;', 'CDC MME 2022. Metadona excluida de conversión lineal. ${esc(EQ_NOTA_EXCLUIDOS)}</div></div>`;')

# 3) Líquidos: balance cercano a cero, sin ayuno si hubo claros <= 2 h, sin «tercer espacio».
s = rep(s, 'function calcLiquidosABL({ peso = 70, horasAyuno = 6, tipoCx = "moderada", perfilEBV = "hombre", hbIni = 13.5, hbMin = 8.0 }) {',
        '''const LIQ_OBJETIVO_MSG = "Objetivo: balance cercano a cero (euvolemia). Sin reposición de ayuno si hubo líquidos claros hasta 2 h antes y sin «tercer espacio»; guiar por respuesta a volumen (ERAS; ASA 2023).";
  function calcLiquidosABL({ peso = 70, horasAyuno = 6, tipoCx = "moderada", perfilEBV = "hombre", hbIni = 13.5, hbMin = 8.0, clarosHasta2h = false }) {''')
s = rep(s, 'const deficitTotal = mantH * Math.max(0, horasAyuno);', 'const deficitTotal = clarosHasta2h ? 0 : mantH * Math.max(0, horasAyuno);')
s = rep(s, '''          <div class="field"><label>Horas de ayuno</label><input id="fl-ayuno" type="number" value="6"/></div>''',
        '''          <div class="field"><label>Horas de ayuno</label><input id="fl-ayuno" type="number" value="6"/></div>
          <div class="field"><label>Líquidos claros hasta 2 h antes</label><select id="fl-claros"><option value="0" selected>No</option><option value="1">Sí (sin reposición de ayuno)</option></select></div>''')
s = rep(s, 'hbIni: $("fl-hbi").value, hbMin: $("fl-hbf").value });', 'hbIni: $("fl-hbi").value, hbMin: $("fl-hbf").value, clarosHasta2h: $("fl-claros").value === "1" });')
s = rep(s, '<div class="k">1ª Hora (Guía clásica)</div>', '<div class="k">1ª Hora (guía clásica, solo referencia)</div>')
s = rep(s, '''<strong>ERAS:</strong> Preferir Hartmann/Ringer Lactato; guiar bolos por VPP &lt;13% y lactato para evitar sobrecarga.</div>`;''',
        '''<strong>ERAS:</strong> Preferir Hartmann/Ringer Lactato; guiar bolos por VPP &lt;13% y lactato para evitar sobrecarga.<br>${esc(LIQ_OBJETIVO_MSG)}</div>`;''')
s = rep(s, '["fl-peso","fl-ayuno","fl-cx","fl-ebv","fl-hbi","fl-hbf"]', '["fl-peso","fl-ayuno","fl-claros","fl-cx","fl-ebv","fl-hbi","fl-hbf"]')

# 4) Citas con guía y año; GPC sin clave -> POR PRECISAR; DAS 2015 sin confirmar versión vigente.
s = rep(s, 'guia: "SIVA / AAGBI 2019 · NOM-006"', 'guia: "SIVA / AAGBI 2019 · NOM-006-SSA3-2011"')
s = rep(s, 'guia: "ASA Procedural Sedation 2018 · NOM-006"', 'guia: "ASA Procedural Sedation 2018 · NOM-006-SSA3-2011"')
s = rep(s, 'guia: "ASA Difficult Airway 2022 · NAP4"', 'guia: "ASA Difficult Airway 2022 · NAP4 (2011)"')
s = rep(s, 'guia: "SOAP / ASA Obstetric 2016 · GPC CENETEC"', 'guia: "SOAP / ASA Obstetric 2016 · GPC CENETEC (clave y año POR PRECISAR)"')
s = rep(s, 'Fuentes: ASA Difficult Airway 2022; DAS Guidelines Br J Anaesth 2015.', 'Fuentes: ASA Difficult Airway 2022; DAS Guidelines Br J Anaesth 2015 (Frerk et al.; versión vigente POR PRECISAR).')
s = rep(s, '(ASA 2022 / DAS) y Rescate CICO', '(ASA 2022 / DAS 2015) y Rescate CICO')

# 5) Prueba 70.
a = eol(s, "    })());\n    return res;\n")
s = rep(s, a, eol(s, '''    })());
    t("70. v1.15: lidocaína IV ≤ 1.5 mg/kg/h con aviso, equianalgesia sin buprenorfina ni nalbufina, líquidos sin reposición de ayuno con claros ≤ 2 h y citas POR PRECISAR", (function () {
      const ok25 = calcBombaTIVA({ drugKey: "lidocaina", mode: "dose_to_ml", peso: 70, concMcgMl: 20000, value: 25 });
      const ok33 = calcBombaTIVA({ drugKey: "lidocaina", mode: "dose_to_ml", peso: 70, concMcgMl: 20000, value: 33 });
      const prop = calcBombaTIVA({ drugKey: "propofol", mode: "dose_to_ml", peso: 70, concMcgMl: 10000, value: 200 });
      const ayu = calcLiquidosABL({ peso: 70, horasAyuno: 6, clarosHasta2h: false });
      const claros = calcLiquidosABL({ peso: 70, horasAyuno: 6, clarosHasta2h: true });
      return ok25.avisoLido === false && ok33.avisoLido === true && prop.avisoLido === false &&
        /1\\.5 mg\\/kg\\/h/.test(TIVA_DRUGS.lidocaina.rango) && /Foo, Anaesthesia 2021/.test(TIVA_DRUGS.lidocaina.nota) &&
        !OPIOID_TABLE.bupre_sl && !OPIOID_TABLE.nalbufina_iv && /CDC 2022/.test(EQ_NOTA_EXCLUIDOS) && /nalbufina precipita abstinencia/.test(EQ_NOTA_EXCLUIDOS) &&
        ayu.deficitTotal === 660 && claros.deficitTotal === 0 && claros.mantH === ayu.mantH &&
        /balance cercano a cero/.test(LIQ_OBJETIVO_MSG) && /tercer espacio/.test(LIQ_OBJETIVO_MSG) &&
        ANEST_PROTOCOLS.every((p) => /\\d{4}/.test(p.guia)) && ANEST_PROTOCOLS.some((p) => /GPC CENETEC \\(clave y año POR PRECISAR\\)/.test(p.guia));
    })());
    return res;
'''))

s = bump(s, [
    ("<title>Anest Assist v1.14 —", "<title>Anest Assist v1.15 —"), ('/* Anest Assist v1.14 · Tema "Base44"', '/* Anest Assist v1.15 · Tema "Base44"'),
    ('<span class="badge accent">v1.14</span>', '<span class="badge accent">v1.15</span>'),
    ("Autodiagnóstico (69 pruebas).</p>", "Autodiagnóstico (70 pruebas).</p>"), ('data-gview="tests">Pruebas (69)</button>', 'data-gview="tests">Pruebas (70)</button>'),
    ("Anest Assist v1.14 · Anestesiología (México) · Caché <code>anest-assist-v1.14</code>", "Anest Assist v1.15 · Anestesiología (México) · Caché <code>anest-assist-v1.15</code>"),
    ('    version: "1.14",', '    version: "1.15",'), ('cacheName: "anest-assist-v1.14",', 'cacheName: "anest-assist-v1.15",'),
    ("· ROL · 69 PRUEBAS", "· ROL · 70 PRUEBAS"), ("PRODID:-//Anest Assist v1.14//ES-MX//EN", "PRODID:-//Anest Assist v1.15//ES-MX//EN"),
    ("DETERMINÍSTICO (69 PRUEBAS)", "DETERMINÍSTICO (70 PRUEBAS)"),
    ("t(\"01. CACHE_NAME === 'anest-assist-v1.14'\", ANEST_CFG.cacheName === \"anest-assist-v1.14\");", "t(\"01. CACHE_NAME === 'anest-assist-v1.15'\", ANEST_CFG.cacheName === \"anest-assist-v1.15\");"),
    ('ANEST_CFG.version === "1.14");', 'ANEST_CFG.version === "1.15");'),
])
wr(H, s)
w = rd(W)
w = bump(w, [("Anest Assist v1.14", "Anest Assist v1.15"), ('const CACHE_NAME = "anest-assist-v1.14";', 'const CACHE_NAME = "anest-assist-v1.15";')])
wr(W, w)
print("ok anest v1.15")
