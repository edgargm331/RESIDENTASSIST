#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UCI Assist v1.0 (Medicina Crítica): genera apps/uci/ a partir de apps/orl/ (ORL Assist v1.5, plantilla A, estilo «Suave»).
Conserva fichas, historial, rol, respaldo cifrado, notas NOM-004, IA con vista previa (ra-estricto) y renal.
Quita la receta, el emisor al Recetario, PediDose, Vision IA y todo el contenido ORL.
Copia de MI (por corte en tiempo de construcción) las funciones de gasometría y sodio.
Cada corte y cada reemplazo afirma su conteo. Uso: python herramientas/parches/build_uci_v10.py [raíz del repo]
Contenido clínico aprobado por escrito por el médico el 4 dic 2026 (chat); lo no aprobado va como POR PRECISAR.
"""
import pathlib, sys, re

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
ORL = (root / "apps" / "orl" / "index.html").read_text(encoding="utf-8")
MI = (root / "apps" / "mi" / "index.html").read_text(encoding="utf-8")
OUT = root / "apps" / "uci"
OUT.mkdir(parents=True, exist_ok=True)
assert 'id: "orl-assist"' in ORL and 'version: "1.5"' in ORL, "uci v1.0: la base debe ser ORL v1.5"


def one(s, m):
    c = s.count(m)
    assert c == 1, f"uci v1.0: marcador esperado 1 vez y hay {c}: {m[:80]!r}"
    return s.index(m)


def cut(s, a, b):
    i = one(s, a)
    j = one(s, b)
    assert j > i, f"uci v1.0: orden invertido {a[:40]!r} / {b[:40]!r}"
    return s[i:j]


def rep(s, old, new, count=1):
    c = s.count(old)
    assert c == count, f"uci v1.0: se esperaban {count} y hay {c}: {old[:90]!r}"
    return s.replace(old, new)


# ---------------------------------------------------------------- helpers de HTML
CH = '<svg class="ic"><use href="#i-chevron"/></svg>'


def num(i, label, ph="", step="any", val=None, cls=""):
    v = f' value="{val}"' if val is not None else ""
    c = f' class="{cls}"' if cls else ""
    return f'<label class="field">{label}<input type="number" id="{i}"{c} inputmode="decimal" step="{step}" placeholder="{ph}"{v} /></label>'


def sel(i, label, opts, selected=None):
    o = "".join(f'<option value="{v}"{" selected" if str(v) == str(selected) else ""}>{t}</option>' for v, t in opts)
    return f'<label class="field">{label}<span class="select-wrap"><select id="{i}">{o}</select>{CH}</span></label>'


def chk(i, text, danger=False, cls=""):
    return f'<label class="check-pill{" danger-pill" if danger else ""}"><input type="checkbox" id="{i}"{(" class=" + chr(34) + cls + chr(34)) if cls else ""} /> {text}</label>'


def tile(calc, ico, val_id, title, sub, active=False, v="--"):
    return (f'          <button type="button" class="tile{" active" if active else ""}" data-calc="{calc}">'
            f'<div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-{ico}"/></svg></span><span class="tile-val" id="{val_id}">{v}</span></div>'
            f'<span class="tile-title">{title}</span><span class="tile-sub">{sub}</span></button>\n')


def panel(cid, ico, title, badge_id, body, note_btn, topic, active=False, extra_head=""):
    return (f'        <div id="calc-{cid}" class="calc-panel{" active" if active else ""}">\n          <div class="card">\n'
            f'            <div class="card-head"><h3><svg class="ic gold"><use href="#i-{ico}"/></svg>{title}</h3><span class="badge" id="{badge_id}">--</span></div>\n'
            f'{body}\n'
            f'            <div class="btn-stack"><button type="button" class="btn btn-primary btn-lg" id="{note_btn}"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button></div>\n'
            f'            <div class="alert info fuente-uci" data-topic="{topic}"></div>\n          </div>\n        </div>\n\n')


def inset(*rows):
    return '            <div class="inset">' + "".join(rows) + '</div>\n'


def g2(*c):
    return '<div class="grid-2">' + "".join(c) + "</div>"


def g3(*c):
    return '<div class="grid-3">' + "".join(c) + "</div>"


def res(i, cls=""):
    return f'            <div id="{i}" class="alert{(" " + cls) if cls else ""}"></div>\n'


def mrow(items, three=False):
    b = "".join(f'<div class="metric-box"><div class="metric-label">{l}</div><div class="metric-val" id="{i}">--</div><div class="metric-sub" id="{i}-s">{s}</div></div>' for i, l, s in items)
    return f'            <div class="metric-row{" metric-row-3" if three else ""}">{b}</div>\n'


AVISO = '        <div class="alert danger edad-aviso hidden no-print"><strong>Menor de 16 años:</strong> UCI Assist es para adultos (≥ 16 años). Usa Pedi Assist.</div>\n'

# ====================================================================== 1. CABEZA, SPRITE, ENCABEZADO
head = cut(ORL, "<!DOCTYPE html>", '<body class="dark">')
head = rep(head, '<meta name="apple-mobile-web-app-title" content="ORL Assist" />', '<meta name="apple-mobile-web-app-title" content="UCI Assist" />')
head = rep(head, "<title>ORL Assist — Otorrinolaringología &amp; Urgencias</title>", "<title>UCI Assist — Medicina Crítica</title>")
head = rep(head, 'ORL Assist v1.5 · Tema "Base44"', 'UCI Assist v1.0 · Tema "Base44"')
head = rep(head, "  </style>", """    .metric-row-3 { grid-template-columns: repeat(3, minmax(0,1fr)); }
    .metric-row-3 .metric-val { font-size: 22px; }
    .metric-row-3 .metric-box { padding: 14px 6px; }
    .sp-clock { font-size: 28px; font-weight: 800; font-variant-numeric: tabular-nums; text-align: center; }
    .fuente-uci { font-size: 12px; margin-top: 12px; }
    .preset-row { display: flex; flex-wrap: wrap; gap: 6px; margin: 8px 0; }
  </style>""")

BRAND = ('<symbol id="i-brand" viewBox="0 0 512 512"><g stroke="none"><rect width="512" height="512" rx="112" fill="url(#uciBg)"/></g>'
         '<g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M96 288h92l36-104 64 208 44-136h84"/></g>'
         '<circle cx="396" cy="256" r="22" fill="url(#uciAu)"/>'
         '<path d="M120 120h272" fill="none" stroke="url(#uciAu)" stroke-width="18" stroke-linecap="round"/></symbol>')
sprite = cut(ORL, '<body class="dark">', '  <header class="app-header no-print">')
sprite = rep(sprite, 'id="orlBg"', 'id="uciBg"')
sprite = rep(sprite, 'id="orlAu"', 'id="uciAu"')
i0 = one(sprite, '<symbol id="i-brand"')
i1 = sprite.index("</symbol>", i0) + len("</symbol>")
sprite = sprite[:i0] + BRAND + sprite[i1:]

header = cut(ORL, '  <header class="app-header no-print">', '  <div id="quick-strip"')
header = rep(header, "Buenos días · ORL", "Buenos días · UCI")
header = rep(header, '<h1>ORL Assist <span class="spec-pill">ORL · v1.5</span></h1>', '<h1>UCI Assist <span class="spec-pill">UCI · v1.0</span></h1>')


def chip(q, ico, t):
    return f'    <button type="button" class="quick-chip" data-qact="{q}"><svg class="ic"><use href="#i-{ico}"/></svg>{t}</button>\n'


QUICK = ('  <div id="quick-strip" class="no-print" data-mod="quick-strip" role="toolbar" aria-label="Atajos clínicos">\n' +
         chip("sofa", "activity", "SOFA") + chip("pf", "activity", "P/F") + chip("sdra", "alert", "SDRA") + chip("vt", "activity", "VT 6 mL/kg") +
         chip("norad", "droplets", "Noradrenalina") + chip("sepsis", "siren", "Sepsis 1 h") + chip("gaso", "flask", "Gasometría") +
         chip("sodio", "droplets", "Sodio") + chip("rass", "user", "RASS/CAM-ICU") + '  </div>\n\n')

main_open = cut(ORL, "  <main>", "    <!-- =========================================================\n         TAB 1: INICIO")

# ====================================================================== 2. PESTAÑA INICIO (ESCALAS)
T1 = "    <!-- =========================================================\n         TAB 1: INICIO"
tab1_top = cut(ORL, T1, '        <div class="tile-grid no-print" id="calc-subnav">')
tab1_top = rep(tab1_top, "TAB 1: INICIO & CALCULADORAS DE CONSULTA (3)", "TAB 1: INICIO & ESCALAS DE CUIDADO CRÍTICO (7)")
tab1_top = rep(tab1_top, "Buscar escala, tema, dosis o nota (ej. HINTS, epistaxis, Bell)...", "Buscar escala, tema, infusión o nota (ej. SOFA, SDRA, noradrenalina)...")
tab1_top = rep(tab1_top, "Notas y recetas guardadas", "Notas guardadas")
tab1_top = rep(tab1_top, "Consulta externa, urgencias ORL, interconsulta o referencia con auditoría local y pulido IA opcional.",
               "Evolución de UCI por sistemas, ingreso, interconsulta o traslado con auditoría local y pulido IA opcional.")
tab1_top = rep(tab1_top, "<span>Estudios</span>", "<span>Metabólico</span>")
tab1_top = rep(tab1_top, '<span class="q3-ico rose"><svg class="ic"><use href="#i-pill"/></svg></span><span>Recetas</span>',
               '<span class="q3-ico rose"><svg class="ic"><use href="#i-droplets"/></svg></span><span>Infusiones</span>')
tab1_top = rep(tab1_top, "<h2>Escalas de consulta (3)</h2>", "<h2>Escalas de UCI (7)</h2>")
tab1_top = rep(tab1_top, '      <div class="band band-alt">\n', '      <div class="band band-alt">\n' + AVISO)

TILES1 = ('        <div class="tile-grid no-print" id="calc-subnav">\n' +
          tile("sofa", "activity", "tile-sof-val", "SOFA", "Sepsis-3 · 0–24", True, "0 pts") +
          tile("qsofa", "alert", "tile-qs-val", "qSOFA", "Tamizaje") +
          tile("apache", "clip", "tile-ap-val", "APACHE II", "0–71") +
          tile("gcs", "user", "tile-gcs-val", "Glasgow", "O + V + M") +
          tile("rass", "mic", "tile-rass-val", "RASS · CAM-ICU", "Sedación y delirio") +
          tile("cpot", "heart", "tile-cp-val", "CPOT", "Dolor en intubado") +
          tile("renal", "droplets", "tile-ren-val", "Función Renal", "CG · CKD-EPI") +
          '        </div>\n\n')

# SOFA
P_SOFA = panel("sofa", "activity", "SOFA (Sepsis-3)", "sof-badge",
    inset(g2(num("sf-pf", "PaO₂/FiO₂", "300"), num("sf-plt", "Plaquetas (×10³/µL)", "150"),
             num("sf-bil", "Bilirrubina (mg/dL)", "1.0"), num("sf-gcs", "Glasgow (3–15)", "", "1", "15"),
             num("sf-cr", "Creatinina (mg/dL)", "1.0"), num("sf-uop", "Diuresis mL/día (opc.)", "")),
          '<div class="checks">' + chk("sf-vent", "Con soporte ventilatorio") + '</div>',
          sel("sf-cv", "Cardiovascular", [(0, "PAM ≥ 70 mmHg (0)"), (1, "PAM &lt; 70 mmHg (+1)"), (2, "Dopamina ≤ 5 o dobutamina (+2)"),
              (3, "Dopamina &gt; 5 o NE/adrenalina ≤ 0.1 mcg/kg/min (+3)"), (4, "Dopamina &gt; 15 o NE/adrenalina &gt; 0.1 (+4)")]),
          num("sf-basal", "SOFA basal (previo)", "0", "1", "0")) +
    mrow([("sof-total", "SOFA", "de 24"), ("sof-delta", "Δ vs basal", "≥ 2 = sepsis")]) + res("sof-res"),
    "btn-sof-note", "sofa", True)
P_QS = panel("qsofa", "alert", "qSOFA", "qs-badge",
    inset(g2(num("qs-fr", "FR (rpm)", "22"), num("qs-pas", "PAS (mmHg)", "100")),
          '<div class="checks">' + chk("qs-mental", "Alteración del estado mental") + '</div>') + res("qs-res"),
    "btn-qs-note", "qsofa")
AP = [("ap-temp", "T rectal °C", "37"), ("ap-pam", "PAM mmHg", "90"), ("ap-fc", "FC lpm", "80"), ("ap-fr", "FR rpm", "16"),
      ("ap-fio2", "FiO₂ (0.21–1)", "0.21"), ("ap-pao2", "PaO₂ mmHg", "90"), ("ap-paco2", "PaCO₂ mmHg", "40"), ("ap-pb", "Pb mmHg", "760"),
      ("ap-ph", "pH arterial", "7.40"), ("ap-na", "Na mEq/L", "140"), ("ap-k", "K mEq/L", "4.0"), ("ap-cr", "Creat. mg/dL", "1.0"),
      ("ap-hct", "Hto %", "40"), ("ap-wbc", "Leuc. ×10³", "8"), ("ap-gcs", "Glasgow", "15"), ("ap-edad", "Edad (años)", "")]
P_AP = panel("apache", "clip", "APACHE II", "ap-badge",
    '            <p class="cfg-help">El peor valor de las primeras 24 h. Con FiO₂ ≥ 0.5 se usa la A-aDO₂; con menos, la PaO₂. Sin porcentaje de mortalidad.</p>\n' +
    inset(g3(*[num(i, l, p) for i, l, p in AP]),
          sel("ap-cron", "Enfermedad crónica grave o inmunosupresión", [(0, "No (0)"), (2, "Sí, posoperatorio electivo (+2)"), (5, "Sí, no quirúrgico o urgencia (+5)")]),
          '<div class="checks">' + chk("ap-ira", "Insuficiencia renal aguda (duplica la creatinina)") + '</div>') +
    mrow([("ap-total", "APACHE II", "de 71")]) + res("ap-res"),
    "btn-ap-note", "apache")
P_GCS = panel("gcs", "user", "Escala de Glasgow", "gcs-badge",
    inset(g3(sel("gc-o", "Ocular", [(4, "4 espontánea"), (3, "3 a la voz"), (2, "2 al dolor"), (1, "1 ninguna")]),
             sel("gc-v", "Verbal", [(5, "5 orientado"), (4, "4 confuso"), (3, "3 palabras"), (2, "2 sonidos"), (1, "1 ninguna"), ("T", "T intubado")]),
             sel("gc-m", "Motora", [(6, "6 obedece"), (5, "5 localiza"), (4, "4 retira"), (3, "3 flexión"), (2, "2 extensión"), (1, "1 ninguna")]))) +
    mrow([("gcs-total", "Glasgow", "3–15")]) + res("gcs-res"),
    "btn-gcs-note", "gcs")
RASS_OPT = [(4, "+4 combativo"), (3, "+3 muy agitado"), (2, "+2 agitado"), (1, "+1 inquieto"), (0, "0 alerta y tranquilo"), (-1, "−1 somnoliento"),
            (-2, "−2 sedación ligera"), (-3, "−3 sedación moderada"), (-4, "−4 sedación profunda"), (-5, "−5 sin respuesta")]
P_RASS = panel("rass", "mic", "RASS y CAM-ICU", "rass-badge",
    inset(sel("rs-rass", "RASS", RASS_OPT, 0),
          '<div class="mini-label">CAM-ICU (solo con RASS ≥ −3)</div><div class="checks">' +
          chk("cm-f1", "1. Inicio agudo o curso fluctuante") + chk("cm-f2", "2. Inatención") + chk("cm-f4", "4. Pensamiento desorganizado") + '</div>') +
    res("rass-res"),
    "btn-rass-note", "rass")
P_CPOT = panel("cpot", "heart", "CPOT (dolor en el intubado)", "cp-badge",
    inset(g2(sel("cp-cara", "Expresión facial", [(0, "0 relajada"), (1, "1 tensa"), (2, "2 mueca")]),
             sel("cp-cuerpo", "Movimientos corporales", [(0, "0 ausentes"), (1, "1 protección"), (2, "2 inquieto")]),
             sel("cp-tono", "Tensión muscular", [(0, "0 relajado"), (1, "1 tenso"), (2, "2 muy tenso")]),
             sel("cp-vent", "Ventilador o vocalización", [(0, "0 tolera / habla normal"), (1, "1 tose pero tolera / suspira"), (2, "2 lucha / llora o grita")]))) +
    mrow([("cp-total", "CPOT", "de 8")]) + res("cp-res"),
    "btn-cp-note", "cpot")
renal_html = cut(ORL, "        <!-- 3. FUNCIÓN RENAL (ajuste de dosis; ADULTO + SCHWARTZ PEDIÁTRICO) -->",
                 "\n      </div>\n    </section>\n\n    <!-- =========================================================\n         TAB 2: URGENCIAS ORL (4 TEMAS)")
renal_html = rep(renal_html, '<div id="calc-renal" class="calc-panel active">', '<div id="calc-renal" class="calc-panel">') if '<div id="calc-renal" class="calc-panel active">' in renal_html else renal_html
renal_html = rep(renal_html, '<span class="tag">ADULTO + PED</span>', '<span class="tag">ADULTO</span>')
renal_html = rep(renal_html, '''            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-ren-apply"><svg class="ic"><use href="#i-pill"/></svg>Aplicar a Recetas</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-ren-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button>
            </div>''', '''            <div class="btn-stack"><button type="button" class="btn btn-primary btn-lg" id="btn-ren-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button></div>
            <div class="alert info fuente-uci" data-topic="renal"></div>''')
renal_html += "\n"
TAB1_END = "      </div>\n    </section>\n\n"

# ====================================================================== 3. PESTAÑA URGENCIAS
entrega_card = cut(ORL, '        <div class="card no-print" style="margin-bottom:14px;padding:14px">', '        <div class="tile-grid no-print" id="urg-subnav">')
TAB2_A = ('    <!-- =========================================================\n         TAB 2: URGENCIAS (SEPSIS, SDRA, VENTILACIÓN)\n    ========================================================== -->\n'
          '    <section id="tab-urg" class="tab-panel">\n      <div class="band band-alt">\n' + AVISO +
          '        <div class="section-hdr no-print">\n          <h2>Urgencias de UCI (3)</h2>\n'
          '          <button type="button" class="link-gold" id="btn-urg-note">Enviar a nota <svg class="ic"><use href="#i-arrow"/></svg></button>\n        </div>\n\n')
TILES2 = ('        <div class="tile-grid no-print" id="urg-subnav">\n' +
          tile("sepsis", "siren", "tile-sp-val", "Sepsis · 1.ª hora", "Reloj y paquete", True) +
          tile("sdra", "alert", "tile-sd-val", "SDRA", "Global 2023 · P/F") +
          tile("vent", "activity", "tile-vt-val", "Ventilación protectora", "VT · Pplat · ΔP") +
          '        </div>\n\n')
SP_ITEMS = [("1. Lactato medido (repetir si &gt; 2 mmol/L)"), ("2. Hemocultivos antes del antibiótico"),
            ("3. Antibiótico de amplio espectro (≤ 1 h con choque o sepsis probable; ≤ 3 h si solo es posible)"),
            ("4. Cristaloide balanceado 30 mL/kg si hipotensión o lactato ≥ 4 (primeras 3 h)"),
            ("5. Noradrenalina si no hay respuesta, meta PAM ≥ 65 mmHg (la vía periférica sirve para iniciar)"),
            ("6. Reevaluar perfusión (llenado capilar) tras el volumen")]
P_SP = panel("sepsis", "siren", "Sepsis · primera hora", "sp-badge",
    '            <div class="inset"><div class="sp-clock" id="sp-clock">Sin hora cero</div><div class="cfg-help" id="sp-abx" style="text-align:center"></div>'
    '<div class="btn-row" style="justify-content:center"><button type="button" class="btn btn-primary btn-sm" id="btn-sp-t0">Marcar hora cero</button>'
    '<button type="button" class="btn btn-secondary btn-sm" id="btn-sp-t0-reset">Borrar hora cero</button></div></div>\n' +
    inset(g2(num("sp-peso", "Peso real (kg)", "70"), num("sp-lac", "Lactato (mmol/L)", "2.0"),
             num("sp-ne", "Noradrenalina (mcg/kg/min)", "0"), num("sp-neh", "Horas con NE ≥ 0.25", "0")),
          '<div class="checks">' + chk("sp-hipo", "Hipotensión (PAM &lt; 65 o PAS &lt; 90)") + chk("sp-choque", "Choque o sepsis probable") + '</div>') +
    '            <div class="checks">' + "".join(chk(f"sp-c{n}", t, cls="sp-chk") for n, t in enumerate(SP_ITEMS)) + '</div>\n' + res("sp-res"),
    "btn-sp-note", "sepsis", True)
P_SD = panel("sdra", "alert", "SDRA (definición global 2023)", "sd-badge",
    inset(g3(num("sd-pao2", "PaO₂ (mmHg)", "80"), num("sd-spo2", "SpO₂ (%)", "94"), num("sd-fio2", "FiO₂ (0.21–1)", "0.5"),
             num("sd-peep", "PEEP (cmH₂O)", "8"), num("sd-pb", "Pb (mmHg)", "", "1", "760")),
          sel("sd-modo", "Soporte respiratorio", [("vmi", "Ventilación mecánica invasiva"), ("hfno", "Cánula de alto flujo ≥ 30 L/min"),
              ("vni", "VNI / CPAP con PEEP ≥ 5"), ("ninguno", "Otro (oxígeno convencional)")]),
          '<div class="checks">' + chk("sd-img", "Opacidades bilaterales (Rx, TC o ultrasonido)") +
          chk("sd-orig", "No se explica del todo por falla cardiaca o sobrecarga") + '</div>') +
    mrow([("sd-pf", "P/F", "crudo"), ("sd-pfc", "P/F corr.", "por altitud"), ("sd-sf", "S/F", "SpO₂ ≤ 97 %")], True) + res("sd-res"),
    "btn-sd-note", "sdra")
P_VT = panel("vent", "activity", "Ventilación protectora", "vt-badge",
    inset(g3(sel("vt-sexo", "Sexo", [("M", "Hombre"), ("F", "Mujer")]), num("vt-talla", "Talla (cm)", "170"),
             sel("vt-mlkg", "VT meta mL/kg", [(4, "4"), (5, "5"), (6, "6"), (7, "7"), (8, "8")], 6)),
          g3(num("vt-vt", "VT programado (mL)", "400"), num("vt-peep", "PEEP", "8"), num("vt-pplat", "Pplat", "25"))) +
    mrow([("vt-pbw", "Peso predicho", "kg"), ("vt-meta", "VT meta", "mL"), ("vt-dp", "ΔP", "cmH₂O")], True) + res("vt-res"),
    "btn-vt-note", "vent")
TAB2 = TAB2_A + entrega_card + TILES2 + P_SP + P_SD + P_VT + "      </div>\n    </section>\n\n"

# ====================================================================== 4. PESTAÑA INFUSIONES
TAB3 = ('    <!-- =========================================================\n         TAB 3: INFUSIONES (mcg/kg/min ↔ mL/h)\n    ========================================================== -->\n'
        '    <section id="tab-inf" class="tab-panel">\n      <div class="band band-alt">\n' + AVISO +
        '        <div class="section-hdr no-print"><h2>Infusiones (7)</h2></div>\n'
        '        <div class="card">\n          <div class="card-head"><h3><svg class="ic gold"><use href="#i-droplets"/></svg>Bomba de infusión</h3><span class="badge" id="inf-badge">--</span></div>\n'
        '          <label class="field">Fármaco<span class="select-wrap"><select id="inf-drug"></select>' + CH + '</span></label>\n'
        '          <div class="seg seg-2 no-print" id="inf-mode" style="margin-top:12px"><button type="button" class="active" data-imode="dose">Dosis → mL/h</button><button type="button" data-imode="ml">mL/h → dosis</button></div>\n'
        '          <div class="inset"><div class="grid-2"><label class="field" id="inf-peso-wrap">Peso real (kg)<input type="number" id="inf-peso" inputmode="decimal" step="0.5" placeholder="70" /></label>'
        '<label class="field"><span id="inf-val-lbl">Dosis</span><input type="number" id="inf-val" inputmode="decimal" step="any" placeholder="0.1" /></label></div></div>\n'
        '          <details class="acc acc-card no-print" open><summary><span><strong>Dilución</strong> <small id="inf-dil-sum" style="color:var(--muted)"></small></span><svg class="ic chev"><use href="#i-chevron"/></svg></summary>'
        '<div class="acc-body"><p class="cfg-help">La dilución es editable y se guarda en este teléfono (sin datos del paciente). Revisa siempre la que usa tu hospital.</p>'
        '<div class="grid-2"><label class="field">Cantidad (<span id="inf-amt-u">mg</span>)<input type="number" id="inf-amt" inputmode="decimal" step="any" /></label>'
        '<label class="field">Volumen total (mL)<input type="number" id="inf-vol" inputmode="decimal" step="any" /></label></div>'
        '<div class="preset-row" id="inf-presets"></div><button type="button" class="btn btn-secondary btn-sm" id="btn-inf-reset"><svg class="ic"><use href="#i-refresh"/></svg>Restablecer dilución</button></div></details>\n'
        '          <div class="metric-row"><div class="metric-box"><div class="metric-label" id="inf-m1-l">mL/h</div><div class="metric-val" id="inf-m1">--</div><div class="metric-sub" id="inf-m1-s">velocidad de bomba</div></div>'
        '<div class="metric-box"><div class="metric-label">Concentración</div><div class="metric-val" id="inf-conc" style="font-size:20px">--</div><div class="metric-sub" id="inf-abs">dosis absoluta</div></div></div>\n'
        '          <div id="inf-res"></div>\n'
        '          <div class="btn-stack"><button type="button" class="btn btn-primary btn-lg" id="btn-inf-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a la nota</button></div>\n'
        '          <div class="alert info fuente-uci" data-topic="inf"></div>\n        </div>\n      </div>\n    </section>\n\n')

# ====================================================================== 5. NOTAS (se conserva)
tab4 = cut(ORL, "    <!-- =========================================================\n         TAB 4: NOTAS CLÍNICAS NOM-004",
           "    <!-- =========================================================\n         TAB 5: MÁS")
tab4 = rep(tab4, "NOM-004-SSA3-2012 · LFPDPPP Local", "NOM-004-SSA3-2012 · NOM-025-SSA3-2013 · LFPDPPP local")
tab4 = rep(tab4, "Frases rápidas de exploración (ORL)", "Frases rápidas por sistemas (UCI)")
tab4 = rep(tab4, "Glosario ORL</button>", "Glosario UCI</button>")
tab4 = rep(tab4, ">Nota de Consulta Externa</span>", ">Nota de Evolución</span>")
tab4 = rep(tab4, "Motivo de consulta, padecimiento actual, exploración física, diagnóstico y plan...", "Evolución por sistemas, hallazgos, diagnóstico y plan...")
tab4 = rep(tab4, "Cama / Exp. (solo local)", "Cama / Exp. (solo local; no va a la IA)")
tab4 = rep(tab4, '<label class="field">Pronóstico<input type="text" id="nota-pron" placeholder="Bueno para la vida y función" /></label>',
           '<label class="field">Pronóstico<input type="text" id="nota-pron" placeholder="Reservado a evolución" /></label>\n                <label class="field">Plan / indicaciones<input type="text" id="nota-plan" placeholder="Plan por sistemas" /></label>')
tab4 = rep(tab4, '<button type="button" class="btn btn-secondary btn-sm no-print" id="btn-nota-clear">Limpiar</button>',
           '<span class="no-print" style="display:flex;gap:6px"><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-sistemas">Por sistemas</button><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-clear">Limpiar</button></span>')
pills_old = cut(tab4, '<div class="pill-scroll no-print" id="nota-type-pills">\n', '        </div>\n\n        <div class="rec-card')
pills_new = "".join(f'          <button type="button" class="pill{" active" if n == "Evolución" else ""}" data-ntipo="{n}">{t}</button>\n'
                     for n, t in [("Evolución", "Evolución"), ("Ingreso UCI", "Ingreso a UCI"), ("Interconsulta", "Interconsulta"), ("Referencia", "Traslado / Referencia"), ("Egreso", "Egreso de UCI")])
tab4 = rep(tab4, pills_old, '<div class="pill-scroll no-print" id="nota-type-pills">\n' + pills_new)

# ====================================================================== 6. MÁS: METABÓLICO, HISTORIAL, ROL
mi_gn = cut(MI, "        <!-- 1. GASOMETRÍA COMPLETA -->\n", "        <!-- 3. POTASIO, CALCIO CORREGIDO & MAGNESIO -->")
mi_gn = rep(mi_gn, "alcalosis metabólica agregada.</div>", 'alcalosis metabólica agregada.</div>\n            <div class="alert info fuente-uci" data-topic="gaso"></div>')
mi_gn = rep(mi_gn, "desmielinización osmótica).</div>", 'desmielinización osmótica).</div>\n            <div class="alert info fuente-uci" data-topic="sodio"></div>')
P_K = panel("potasio", "flask", "Potasio y magnesio", "k-badge",
    inset(g2(num("pk-k", "Potasio K⁺ (mEq/L)", "3.1"), num("pk-mg", "Magnesio (mg/dL)", "1.6")),
          '<div class="checks">' + chk("pk-ecg", "Cambios en ECG (T picudas, QRS ancho, PR largo)", True) + '</div>') + res("pk-res"),
    "btn-pk-note", "potasio")
P_NU = panel("nutri", "droplets", "Nutrición del paciente crítico", "nu-badge",
    inset(g3(num("nu-peso", "Peso real (kg)", "70"), num("nu-talla", "Talla (cm)", "170"), sel("nu-sexo", "Sexo", [("M", "Hombre"), ("F", "Mujer")])),
          g2(num("nu-prop", "Propofol (mL/h)", "0", "any", "0"), num("nu-dex", "Dextrosa IV (g/día)", "0", "any", "0")),
          sel("nu-fase", "Fase", [("1", "Días 1–3 (≤ 70 % de la meta)"), ("2", "Día 4 en adelante (meta completa)")])) +
    mrow([("nu-kcal", "kcal/día", "meta"), ("nu-prot", "Proteína", "g/día"), ("nu-neto", "kcal netas", "sin propofol ni dextrosa")], True) + res("nu-res"),
    "btn-nu-note", "nutri")
TAB5_A = ('    <!-- =========================================================\n         TAB 5: MÁS (METABÓLICO · HISTORIAL · ROL DE GUARDIAS)\n    ========================================================== -->\n'
          '    <section id="tab-more" class="tab-panel">\n      <div class="band band-alt">\n'
          '        <div class="seg no-print" id="more-subnav">\n'
          '          <button type="button" class="active" data-more="metab"><svg class="ic"><use href="#i-flask"/></svg>Metabólico</button>\n'
          '          <button type="button" data-more="historial"><svg class="ic"><use href="#i-clock"/></svg>Historial</button>\n'
          '          <button type="button" data-more="rol"><svg class="ic"><use href="#i-calendar"/></svg>Rol</button>\n        </div>\n\n'
          '        <div id="more-panel-metab">\n        <div class="tile-grid no-print" id="metab-subnav">\n' +
          tile("gaso", "flask", "tile-gas-val", "Gasometría", "AG · Winter · Δ/Δ", True, "pH --") +
          tile("sodio", "droplets", "tile-na-val", "Sodio", "Adrogué · agua libre") +
          tile("potasio", "heart", "tile-k-val", "Potasio", "Regla periférica") +
          tile("nutri", "file", "tile-nu-val", "Nutrición", "25 kcal/kg · ASPEN") +
          '        </div>\n\n')
TAB5_B = "        </div>\n\n"
more_tail = cut(ORL, "        <!-- 5.2 HISTORIAL LOCAL LFPDPPP -->", "    </section>\n\n    <footer class=\"app-foot no-print\">")

footer = cut(ORL, '    <footer class="app-foot no-print">', '  <div id="print-sheet"')
footer = rep(footer, "<strong>ORL Assist v1.5</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004",
             "<strong>UCI Assist v1.0</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004")

NAV = '''  <div id="print-sheet" aria-hidden="true"></div>

  <!-- NAVEGACIÓN INFERIOR (5 PESTAÑAS) -->
  <nav class="bottom-nav no-print">
    <svg class="nav-brand" aria-hidden="true"><use href="#i-brand"/></svg>
    <div class="bottom-nav-in">
      <button type="button" class="nav-btn active" data-tab="tab-calc"><span class="ico"><svg class="ic"><use href="#i-calc"/></svg></span><span>Inicio</span></button>
      <button type="button" class="nav-btn" data-tab="tab-urg"><span class="ico"><svg class="ic"><use href="#i-siren"/></svg><span class="nav-dot hidden" id="urg-nav-dot"></span></span><span>Urgencias</span></button>
      <button type="button" class="nav-btn" data-tab="tab-inf"><span class="ico"><svg class="ic"><use href="#i-droplets"/></svg></span><span>Infusiones</span></button>
      <button type="button" class="nav-btn" data-tab="tab-notas"><span class="ico"><svg class="ic"><use href="#i-file"/></svg></span><span>Notas</span></button>
      <button type="button" class="nav-btn" data-tab="tab-more"><span class="ico"><svg class="ic"><use href="#i-grid"/></svg></span><span>Más</span></button>
    </div>
  </nav>

'''

modals = cut(ORL, "  <!-- MODAL FICHA DEL PACIENTE (Px) -->", '  <div class="toast" id="toast"')
modals = rep(modals, "Llena automáticamente Calculadoras, Recetas y Notas (edad, peso, alergias). Nombre y expediente nunca se envían a la IA.",
             "Llena escalas, infusiones, SDRA y notas (edad, peso, talla). Solo adultos (≥ 16 años). Nombre y cama o expediente nunca se envían a la IA.")
modals = rep(modals, 'placeholder="Consultorio 2 / Exp." />', 'placeholder="Cama / Exp." />')
modals = rep(modals, '''        <div class="grid-2" style="margin-top:10px">
          <label class="field">Creatinina (mg/dL)<input type="number" id="ficha-cr" step="0.05" placeholder="0.9" /></label>
          <label class="field">Embarazo / Lactancia<span class="select-wrap"><select id="ficha-embarazo"><option value="no">No</option><option value="embarazo">Embarazo</option><option value="lactancia">Lactancia</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
        </div>''', '''        <label class="field" style="margin-top:10px">Creatinina (mg/dL)<input type="number" id="ficha-cr" step="0.05" placeholder="0.9" /></label>''')
modals = rep(modals, '''        <div class="checks">
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia a betalactámicos</label>
          <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>
          <label class="check-pill"><input type="checkbox" id="ficha-gastritis" /> Gastritis / úlcera</label>
        </div>
''', "")
modals = rep(modals, "Ajustes · ORL Assist v1.5", "Ajustes · UCI Assist v1.0")
modals = rep(modals, "Autodiagnóstico determinístico (71 pruebas)", "Autodiagnóstico determinístico ({N} pruebas)")
modals = rep(modals, "Ejecutar pruebas (71)", "Ejecutar pruebas ({N})")
modals = rep(modals, "<!-- MODAL GLOSARIO ORL -->", "<!-- MODAL GLOSARIO UCI -->")
modals = rep(modals, "Glosario ORL (NOM-004 5.11)", "Glosario UCI (NOM-004 5.11)")
modals = rep(modals, cut(ORL, "  <!-- MODAL v1.4: LO QUE VA AL RECETARIO", "  <!-- MODAL CONFIRMACIÓN PROPIO"), "")

script_head = cut(ORL, '  <div class="toast" id="toast"', "      /* =======================================================\n         CALCULADORAS Y GUÍAS ORL")
script_head = rep(script_head, 'const APP_META = { id: "orl-assist", name: "ORL Assist", specialty: "otorrinolaringologia", version: "1.5", prefix: "ra_v1_" };',
                  'const APP_META = { id: "uci-assist", name: "UCI Assist", specialty: "medicina_critica", version: "1.0", prefix: "ra_v1_" };')
script_head = rep(script_head, "(NÚCLEO RESIDENT ASSIST → ORL ASSIST)", "(NÚCLEO RESIDENT ASSIST → UCI ASSIST)")
script_head = rep(script_head, 'const APP_KEY = "orl";', 'const APP_KEY = "uci";')
script_head = rep(script_head, 'g + " · ORL"', 'g + " · UCI"')
script_head = rep(script_head, '["estudios", "historial", "rol"].forEach((k) => {', '["metab", "historial", "rol"].forEach((k) => {')
script_head = rep(script_head, '$("q3-lab").addEventListener("click", () => { switchTab("tab-more"); switchMorePanel("estudios"); });',
                  '$("q3-lab").addEventListener("click", () => { switchTab("tab-more"); switchMorePanel("metab"); });')
script_head = rep(script_head, '$("q3-rx").addEventListener("click", () => switchTab("tab-rx"));', '$("q3-rx").addEventListener("click", () => switchTab("tab-inf"));')
script_head = rep(script_head, '"#calc-subnav button, #urg-subnav button"', '"#calc-subnav button, #urg-subnav button, #metab-subnav button"')

# ====================================================================== 7. JS: CALCULADORAS (nuevo)
renal_js = cut(ORL, "      // 1. FUNCIÓN RENAL (Adulto CG/CKD-EPI + Pediatría Schwartz)", "      // 2. CENTOR / McISAAC (puro + pantalla)")
renal_js = rep(renal_js, "      function computeRenal(age, weight, talla, cr, sex) {\n",
               '      function computeRenal(age, weight, talla, cr, sex) {\n        if (edadBloquea(age)) return { valid: false, msg: "Menor de 16 años: usa Pedi Assist." };\n')
renal_js = rep(renal_js, "'<div class=\"alert danger\"><strong>TFG &lt; 30 mL/min:</strong> Evitar AINEs; ajustar por TFG los antibióticos y antivirales (valaciclovir, cefuroxima, ampicilina-sulbactam).</div>'",
               "'<div class=\"alert danger\"><strong>TFG &lt; 30 mL/min:</strong> ajusta por TFG los fármacos de eliminación renal y evita nefrotóxicos. Con creatinina que cambia (choque, LRA) la TFG estimada no es confiable.</div>'")
renal_js = rep(renal_js, "'<div class=\"alert warn\"><strong>TFG 30–44 mL/min:</strong> Evitar AINEs; revisar el ajuste de dosis de valaciclovir y de los antibióticos.</div>'",
               "'<div class=\"alert warn\"><strong>TFG 30–44 mL/min:</strong> revisa el ajuste de dosis de los fármacos de eliminación renal. Con creatinina inestable la TFG no es confiable.</div>'")
renal_js = rep(renal_js, "'<div class=\"alert warn\"><strong>TFG &lt; 60 mL/min:</strong> Evitar AINEs por riesgo de lesión renal aguda.</div>'",
               "'<div class=\"alert warn\"><strong>TFG &lt; 60 mL/min:</strong> evita nefrotóxicos y vigila la diuresis.</div>'")
mi_js = cut(MI, "      // 1. GASOMETRÍA COMPLETA (AG, AG CORREGIDO, WINTER, DELTA/DELTA)\n", "      // 3. POTASIO, CALCIO CORREGIDO & MAGNESIO\n")

JS_CALC = (r'''      /* =======================================================
         CALCULADORAS Y GUÍAS DE MEDICINA CRÍTICA (UCI) · adulto ≥ 16 años
         Contenido clínico aprobado por escrito por el médico (4 dic 2026); lo no verificado va como POR PRECISAR.
      ======================================================= */
      const calcSummaries = {};
      const UCI_MIN_EDAD = 16;

      const UCI_TOPICS = {
        sofa: { titulo: "SOFA", fuente: "Vincent et al., Intensive Care Med 1996 (SOFA original); Sepsis-3, Singer et al., JAMA 2016 (aumento de 2 o más puntos). SOFA-2 (JAMA 2025): POR PRECISAR para la v1.1. Marco nacional: GPC IMSS de sepsis y choque séptico en el adulto (clave y año: POR PRECISAR). No se muestra mortalidad." },
        qsofa: { titulo: "qSOFA", fuente: "Singer et al., JAMA 2016 (Sepsis-3). Surviving Sepsis Campaign 2021 (Evans et al., Crit Care Med 2021): recomienda no usar qSOFA como única herramienta de tamizaje." },
        apache: { titulo: "APACHE II", fuente: "Knaus et al., Crit Care Med 1985 (puntaje 0–71 con el peor valor de 24 h). Sin porcentaje de mortalidad (decisión del médico). Fórmula de la A-aDO₂ con Pb editable: POR PRECISAR." },
        gcs: { titulo: "Glasgow", fuente: "Teasdale et al., Lancet Neurol 2014 (la escala a los 40 años). En el intubado la respuesta verbal se reporta «T» y no se suma." },
        rass: { titulo: "RASS y CAM-ICU", fuente: "RASS: Sessler et al., Am J Respir Crit Care Med 2002; PADIS 2018 (Devlin et al., Crit Care Med 2018), meta habitual −2 a 0. CAM-ICU: Ely et al., JAMA 2001; versión en español, Tobar et al., Med Intensiva 2010 (la secuencia de letras: POR PRECISAR)." },
        cpot: { titulo: "CPOT", fuente: "Gélinas et al., Am J Crit Care 2006; PADIS 2018 (Devlin et al., Crit Care Med 2018). Más de 2 puntos = dolor." },
        renal: { titulo: "Función renal", fuente: "Cockcroft-Gault 1976; CKD-EPI 2021 sin factor racial (Inker et al., N Engl J Med 2021). Válidas solo con creatinina estable." },
        sepsis: { titulo: "Sepsis, primera hora", fuente: "Surviving Sepsis Campaign 2021 (Evans et al., Crit Care Med 2021); paquete de la hora 1 (Levy et al., Crit Care Med 2018). Sin esquemas de antibiótico: dependen del antibiograma local. Marco nacional: GPC IMSS de sepsis y choque séptico en el adulto (clave y año: POR PRECISAR). Actualización de SSC posterior a 2021: POR PRECISAR." },
        sdra: { titulo: "SDRA", fuente: "Definición global 2023: Matthay et al., Am J Respir Crit Care Med 2024; Berlín: ARDS Definition Task Force, JAMA 2012 (referencia). Corrección por altitud: P/F × (Pb/760) si la altitud supera 1,000 m (aprox. Pb menor de 674 mmHg). S/F sin corrección: POR PRECISAR." },
        vent: { titulo: "Ventilación protectora", fuente: "ARDSNet, N Engl J Med 2000 (VT 6 mL/kg de peso predicho, Pplat ≤ 30); PROSEVA, Guérin et al., N Engl J Med 2013 (prono ≥ 16 h); ESICM 2023 (Grasselli et al., Intensive Care Med 2023); ATS 2024 (Qadir et al., Am J Respir Crit Care Med 2024). Sin tabla PEEP/FiO₂. Marco nacional: GPC IMSS de SDRA o ventilación mecánica (clave y año: POR PRECISAR)." },
        inf: { titulo: "Infusiones", fuente: "Surviving Sepsis Campaign 2021; Barr et al. (PAD), Crit Care Med 2013; PADIS 2018 (Devlin et al., Crit Care Med 2018). Diluciones y rangos de Urg Assist v1.6 (2026) y, para dexmedetomidina, de Anest Assist v1.8 (2026); rango de midazolam y fentanilo en UCI: POR PRECISAR. Marco nacional: GPC IMSS de sedación y analgesia en UCI (clave y año: POR PRECISAR)." },
        gaso: { titulo: "Gasometría", fuente: "Berend et al., N Engl J Med 2014; Kraut y Madias, Clin J Am Soc Nephrol 2007. Mismas fórmulas que MI Assist v1.9 (2026)." },
        sodio: { titulo: "Sodio", fuente: "Adrogué y Madias, N Engl J Med 2000; Spasovski et al., Eur J Endocrinol 2014. Mismas fórmulas que MI Assist v1.9 (2026)." },
        potasio: { titulo: "Potasio", fuente: "Reposición y tratamiento de la hiperkalemia como en MI Assist v1.9 (2026); guía primaria: POR PRECISAR. La reposición por vía central en UCI sigue el protocolo institucional (POR PRECISAR)." },
        nutri: { titulo: "Nutrición", fuente: "ASPEN/SCCM 2022 (Compher et al., JPEN 2022); ESPEN 2023 (Singer et al., Clin Nutr 2023). Peso ideal por la fórmula del peso predicho: POR PRECISAR. Marco nacional: GPC IMSS de nutrición en el paciente crítico (clave y año: POR PRECISAR)." }
      };
      function renderFuentes() {
        document.querySelectorAll(".fuente-uci").forEach((el) => {
          const t = UCI_TOPICS[el.dataset.topic];
          el.innerHTML = t ? "<strong>Fuente · " + escapeHtml(t.titulo) + ":</strong> " + escapeHtml(t.fuente) : "";
        });
      }

      const plain = (h) => String(h).replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&le;/g, "≤").replace(/&ge;/g, "≥");
      const nv = (id) => { const el = $(id); return el ? parseFloat(el.value) : NaN; };
      const fin = Number.isFinite;
      const rnd = (n, d) => { const f = Math.pow(10, d || 0); return Math.round(n * f) / f; };
      function edadBloquea(e) { return fin(e) && e >= 0 && e < UCI_MIN_EDAD; }
      function pedBlock() { const f = getActiveFicha(); return !!f && edadBloquea(Number(f.edad)); }
      function renderEdadAviso() { const b = pedBlock(); document.querySelectorAll(".edad-aviso").forEach((el) => el.classList.toggle("hidden", !b)); }
      function setTile(id, txt, lvl) { const el = $(id); if (!el) return; el.textContent = txt; el.className = "tile-val" + (lvl === "danger" ? " lvl-danger" : lvl === "warn" ? " lvl-warn" : ""); }
      function setBadge(id, txt, cls) { const el = $(id); el.textContent = txt; el.className = "badge" + (cls ? " " + cls : ""); }
      function setAlert(id, cls, html) { const el = $(id); el.className = "alert" + (cls ? " " + cls : ""); el.innerHTML = html; }
      function bandPts(v, tabla) { for (let i = 0; i < tabla.length; i++) if (v >= tabla[i][0] && v < tabla[i][1]) return tabla[i][2]; return null; }
      function imc(peso, talla) { return peso > 0 && talla > 0 ? peso / Math.pow(talla / 100, 2) : NaN; }
      function pesoPredicho(sexo, talla) { return (sexo === "F" ? 45.5 : 50) + 0.91 * (talla - 152.4); }

''' + renal_js + r'''
      // SOFA (1996)
      function computeSofa(o) {
        const faltan = [];
        const pf = o.pf;
        let resp = 0, coag = 0, hep = 0, sn = 0, ren = 0;
        if (!fin(pf)) faltan.push("PaO₂/FiO₂"); else resp = pf >= 400 ? 0 : pf >= 300 ? 1 : pf >= 200 ? 2 : pf >= 100 ? (o.vent ? 3 : 2) : (o.vent ? 4 : 2);
        if (!fin(o.plt)) faltan.push("plaquetas"); else coag = o.plt >= 150 ? 0 : o.plt >= 100 ? 1 : o.plt >= 50 ? 2 : o.plt >= 20 ? 3 : 4;
        if (!fin(o.bil)) faltan.push("bilirrubina"); else hep = o.bil < 1.2 ? 0 : o.bil < 2.0 ? 1 : o.bil < 6.0 ? 2 : o.bil < 12 ? 3 : 4;
        const cv = fin(o.cv) ? Math.max(0, Math.min(4, Math.round(o.cv))) : 0;
        if (!fin(o.gcs)) faltan.push("Glasgow"); else sn = o.gcs >= 15 ? 0 : o.gcs >= 13 ? 1 : o.gcs >= 10 ? 2 : o.gcs >= 6 ? 3 : 4;
        if (!fin(o.cr) && !fin(o.uop)) faltan.push("creatinina");
        if (fin(o.cr)) ren = o.cr < 1.2 ? 0 : o.cr < 2.0 ? 1 : o.cr < 3.5 ? 2 : o.cr < 5.0 ? 3 : 4;
        if (fin(o.uop)) ren = Math.max(ren, o.uop < 200 ? 4 : o.uop < 500 ? 3 : 0);
        const total = resp + coag + hep + cv + sn + ren;
        const basal = fin(o.basal) ? o.basal : 0;
        return { resp, coag, hep, cv, sn, ren, total, basal, delta: total - basal, sepsis: total - basal >= 2, faltan };
      }
      function calcSofa() {
        const r = computeSofa({ pf: nv("sf-pf"), vent: $("sf-vent").checked, plt: nv("sf-plt"), bil: nv("sf-bil"), cv: nv("sf-cv"), gcs: nv("sf-gcs"), cr: nv("sf-cr"), uop: nv("sf-uop"), basal: nv("sf-basal") });
        const cls = r.total >= 6 ? "danger" : r.total >= 2 ? "warn" : "ok";
        $("sof-total").textContent = r.total; $("sof-delta").textContent = (r.delta >= 0 ? "+" : "") + r.delta;
        setBadge("sof-badge", r.total + "/24", cls); setTile("tile-sof-val", r.total + " pts", cls === "ok" ? "" : cls);
        setAlert("sof-res", cls, "<strong>SOFA " + r.total + "/24</strong> (respiración " + r.resp + ", coagulación " + r.coag + ", hígado " + r.hep + ", cardiovascular " + r.cv + ", neurológico " + r.sn + ", renal " + r.ren + ")<br>" +
          (r.sepsis ? "<strong>Aumento ≥ 2 puntos sobre el basal:</strong> disfunción orgánica compatible con sepsis (Sepsis-3); revisa el paquete de la primera hora." : "Aumento menor de 2 puntos sobre el basal.") +
          (r.faltan.length ? "<br>Faltan: " + escapeHtml(r.faltan.join(", ")) + " (cuentan 0)." : ""));
        calcSummaries.sofa = "SOFA " + r.total + "/24 (resp " + r.resp + ", coag " + r.coag + ", hígado " + r.hep + ", CV " + r.cv + ", SNC " + r.sn + ", renal " + r.ren + "); basal " + r.basal + ", Δ " + r.delta + ".";
        updateUrgDot();
      }
      function computeQsofa(fr, pas, mental) {
        const p = (fin(fr) && fr >= 22 ? 1 : 0) + (fin(pas) && pas <= 100 ? 1 : 0) + (mental ? 1 : 0);
        return { pts: p, riesgo: p >= 2 };
      }
      function calcQsofa() {
        const r = computeQsofa(nv("qs-fr"), nv("qs-pas"), $("qs-mental").checked);
        const cls = r.riesgo ? "danger" : r.pts === 1 ? "warn" : "ok";
        setBadge("qs-badge", r.pts + "/3", cls); setTile("tile-qs-val", r.pts + "/3", cls === "ok" ? "" : cls);
        setAlert("qs-res", cls, "<strong>qSOFA " + r.pts + "/3.</strong> " + (r.riesgo ? "Riesgo elevado de mala evolución: valora disfunción orgánica (SOFA)." : "Por debajo del umbral.") + " La SSC 2021 recomienda <strong>no</strong> usar qSOFA como única herramienta de tamizaje.");
        calcSummaries.qsofa = "qSOFA " + r.pts + "/3.";
      }

      // APACHE II (Knaus 1985)
      const AP_T = {
        temp: [[41, Infinity, 4], [39, 41, 3], [38.5, 39, 1], [36, 38.5, 0], [34, 36, 1], [32, 34, 2], [30, 32, 3], [-Infinity, 30, 4]],
        pam: [[160, Infinity, 4], [130, 160, 3], [110, 130, 2], [70, 110, 0], [50, 70, 2], [-Infinity, 50, 4]],
        fc: [[180, Infinity, 4], [140, 180, 3], [110, 140, 2], [70, 110, 0], [55, 70, 2], [40, 55, 3], [-Infinity, 40, 4]],
        fr: [[50, Infinity, 4], [35, 50, 3], [25, 35, 1], [12, 25, 0], [10, 12, 1], [6, 10, 2], [-Infinity, 6, 4]],
        ph: [[7.7, Infinity, 4], [7.6, 7.7, 3], [7.5, 7.6, 1], [7.33, 7.5, 0], [7.25, 7.33, 2], [7.15, 7.25, 3], [-Infinity, 7.15, 4]],
        na: [[180, Infinity, 4], [160, 180, 3], [155, 160, 2], [150, 155, 1], [130, 150, 0], [120, 130, 2], [111, 120, 3], [-Infinity, 111, 4]],
        k: [[7, Infinity, 4], [6, 7, 3], [5.5, 6, 1], [3.5, 5.5, 0], [3, 3.5, 1], [2.5, 3, 2], [-Infinity, 2.5, 4]],
        cr: [[3.5, Infinity, 4], [2, 3.5, 3], [1.5, 2, 2], [0.6, 1.5, 0], [-Infinity, 0.6, 2]],
        hct: [[60, Infinity, 4], [50, 60, 2], [46, 50, 1], [30, 46, 0], [20, 30, 2], [-Infinity, 20, 4]],
        wbc: [[40, Infinity, 4], [20, 40, 2], [15, 20, 1], [3, 15, 0], [1, 3, 2], [-Infinity, 1, 4]]
      };
      const APACHE_NORMAL = { temp: 37, pam: 90, fc: 80, fr: 16, fio2: 0.21, pao2: 90, paco2: 40, pb: 760, ph: 7.4, na: 140, k: 4, cr: 1, hct: 40, wbc: 8, gcs: 15, edad: 40, cronica: 0, ira: false };
      function computeApache(o) {
        if (edadBloquea(o.edad)) return { valid: false, bloqueo: true, msg: "Menor de 16 años: usa Pedi Assist." };
        const faltan = [], parts = {};
        Object.keys(AP_T).forEach((k) => { if (!fin(o[k])) faltan.push(k); else parts[k] = bandPts(o[k], AP_T[k]); });
        let aado2 = null;
        if (!fin(o.fio2) || o.fio2 <= 0) faltan.push("fio2");
        if (!fin(o.pao2)) faltan.push("pao2");
        if (fin(o.fio2) && o.fio2 > 0 && fin(o.pao2)) {
          const fio = o.fio2 > 1 ? o.fio2 / 100 : o.fio2;
          if (fio >= 0.5) {
            if (!fin(o.paco2)) faltan.push("paco2");
            else { const pb = fin(o.pb) && o.pb > 300 ? o.pb : 760; aado2 = fio * (pb - 47) - o.paco2 / 0.8 - o.pao2; parts.oxi = aado2 >= 500 ? 4 : aado2 >= 350 ? 3 : aado2 >= 200 ? 2 : 0; }
          } else parts.oxi = o.pao2 > 70 ? 0 : o.pao2 >= 61 ? 1 : o.pao2 >= 55 ? 3 : 4;
        }
        if (!fin(o.gcs)) faltan.push("gcs"); else parts.gcs = 15 - Math.max(3, Math.min(15, o.gcs));
        if (!fin(o.edad)) faltan.push("edad"); else parts.edad = o.edad < 45 ? 0 : o.edad < 55 ? 2 : o.edad < 65 ? 3 : o.edad < 75 ? 5 : 6;
        parts.cronica = o.cronica === 2 || o.cronica === 5 ? o.cronica : 0;
        if (parts.cr != null && o.ira) parts.cr *= 2;
        if (faltan.length) return { valid: false, faltan, parts, msg: "Faltan: " + faltan.join(", ") };
        const total = Object.keys(parts).reduce((a, k) => a + parts[k], 0);
        return { valid: true, total, parts, aado2 };
      }
      function calcApache() {
        const o = { temp: nv("ap-temp"), pam: nv("ap-pam"), fc: nv("ap-fc"), fr: nv("ap-fr"), fio2: nv("ap-fio2"), pao2: nv("ap-pao2"), paco2: nv("ap-paco2"), pb: nv("ap-pb"), ph: nv("ap-ph"), na: nv("ap-na"), k: nv("ap-k"), cr: nv("ap-cr"), hct: nv("ap-hct"), wbc: nv("ap-wbc"), gcs: nv("ap-gcs"), edad: nv("ap-edad"), cronica: Number($("ap-cron").value), ira: $("ap-ira").checked };
        const r = computeApache(o);
        if (!r.valid) {
          $("ap-total").textContent = "--"; setBadge("ap-badge", "--"); setTile("tile-ap-val", "--");
          setAlert("ap-res", r.bloqueo ? "danger" : "", escapeHtml(r.msg || "Captura todas las variables."));
          delete calcSummaries.apache; return;
        }
        const cls = r.total >= 25 ? "danger" : r.total >= 15 ? "warn" : "ok";
        $("ap-total").textContent = r.total; setBadge("ap-badge", r.total + "/71", cls); setTile("tile-ap-val", r.total + " pts", cls === "ok" ? "" : cls);
        setAlert("ap-res", cls, "<strong>APACHE II: " + r.total + "/71.</strong> Sin porcentaje de mortalidad. " + (r.aado2 !== null ? "Oxigenación por A-aDO₂ " + Math.round(r.aado2) + " mmHg." : "Oxigenación por PaO₂."));
        calcSummaries.apache = "APACHE II " + r.total + "/71" + (r.aado2 !== null ? " (A-aDO₂ " + Math.round(r.aado2) + " mmHg)." : ".");
      }

      // Glasgow
      function computeGcs(o, v, m) {
        const O = Number(o), M = Number(m);
        if (v === "T") return { intubado: true, total: null, minimo: O + M + 1, texto: "O" + O + " M" + M + " T" };
        const V = Number(v);
        return { intubado: false, total: O + V + M, texto: "O" + O + " V" + V + " M" + M };
      }
      function calcGcs() {
        const r = computeGcs($("gc-o").value, $("gc-v").value, $("gc-m").value);
        if (r.intubado) {
          $("gcs-total").textContent = r.texto; setBadge("gcs-badge", r.texto, "warn"); setTile("tile-gcs-val", r.texto);
          setAlert("gcs-res", "warn", "<strong>" + r.texto + "</strong>: en el intubado no se suma la respuesta verbal. Para SOFA y APACHE usa tu mejor estimación (mínimo posible " + r.minimo + ").");
          calcSummaries.gcs = "Glasgow " + r.texto + " (intubado, sin suma).";
        } else {
          const cls = r.total <= 8 ? "danger" : r.total <= 12 ? "warn" : "ok";
          $("gcs-total").textContent = r.total; setBadge("gcs-badge", r.total + "/15", cls); setTile("tile-gcs-val", r.total + "/15", cls === "ok" ? "" : cls);
          setAlert("gcs-res", cls, "<strong>Glasgow " + r.total + "</strong> (" + r.texto + "): " + (r.total <= 8 ? "grave" : r.total <= 12 ? "moderado" : "leve") + ".");
          calcSummaries.gcs = "Glasgow " + r.total + " (" + r.texto + ").";
        }
      }

      // RASS y CAM-ICU
      function computeCam(rass, f1, f2, f4) {
        if (!fin(rass) || rass <= -4) return { valorable: false, positivo: null };
        const f3 = rass !== 0;
        return { valorable: true, positivo: !!(f1 && f2 && (f3 || f4)) };
      }
      function calcRass() {
        const rass = Number($("rs-rass").value);
        const c = computeCam(rass, $("cm-f1").checked, $("cm-f2").checked, $("cm-f4").checked);
        const meta = rass >= -2 && rass <= 0;
        let txt = "<strong>RASS " + rass + "</strong>: " + (meta ? "dentro de la meta habitual (−2 a 0)." : rass > 0 ? "agitación: busca dolor, delirio, hipoxia y abstinencia antes de sedar." : "sedación más profunda que la meta habitual (−2 a 0): valora aligerar.");
        let cls = meta ? "ok" : "warn";
        if (!c.valorable) txt += "<br>CAM-ICU <strong>no valorable</strong> (RASS ≤ −4): reevalúa al aligerar la sedación.";
        else { txt += "<br>CAM-ICU <strong>" + (c.positivo ? "POSITIVO: delirio" : "negativo") + "</strong> (criterio 3 por RASS " + (rass !== 0 ? "≠ 0" : "= 0") + ")."; if (c.positivo) cls = "danger"; }
        const lbl = c.valorable ? (c.positivo ? "CAM +" : "CAM −") : "CAM nv";
        setBadge("rass-badge", "RASS " + rass, cls); setTile("tile-rass-val", "RASS " + rass, cls === "ok" ? "" : cls);
        setAlert("rass-res", cls, txt);
        calcSummaries.rass = "RASS " + rass + "; CAM-ICU " + (c.valorable ? (c.positivo ? "positivo" : "negativo") : "no valorable") + ".";
        return lbl;
      }
      function computeCpot(a, b, c, d) { const t = Number(a) + Number(b) + Number(c) + Number(d); return { total: t, dolor: t > 2 }; }
      function calcCpot() {
        const r = computeCpot($("cp-cara").value, $("cp-cuerpo").value, $("cp-tono").value, $("cp-vent").value);
        const cls = r.dolor ? "danger" : "ok";
        $("cp-total").textContent = r.total; setBadge("cp-badge", r.total + "/8", cls); setTile("tile-cp-val", r.total + "/8", r.dolor ? "danger" : "");
        setAlert("cp-res", cls, "<strong>CPOT " + r.total + "/8:</strong> " + (r.dolor ? "dolor (más de 2). Analgesia primero (analgosedación) y reevalúa." : "sin dolor significativo (2 o menos)."));
        calcSummaries.cpot = "CPOT " + r.total + "/8" + (r.dolor ? " (dolor)." : ".");
      }

      // Sepsis, primera hora
      function computeSepsis(o) {
        const peso = o.peso, ne = fin(o.ne) ? o.ne : 0, h = fin(o.neh) ? o.neh : 0;
        const indica = !!o.hipo || (fin(o.lac) && o.lac >= 4);
        return {
          bolo: indica && peso > 0 ? Math.round(30 * peso) : null, indicaBolo: indica,
          lacRepetir: fin(o.lac) && o.lac > 2, abxMin: o.choque ? 60 : 180,
          vaso: ne >= 0.25 && ne <= 0.5, hidro: ne >= 0.25 && h >= 4
        };
      }
      function elapsedTxt(t0, now) {
        const m = Math.max(0, Math.floor((now - t0) / 60000));
        return Math.floor(m / 60) + " h " + String(m % 60).padStart(2, "0") + " min";
      }
      let sepsisMem = null;
      function getT0() { const f = getActiveFicha(); return f && f.sepsisT0 ? f.sepsisT0 : sepsisMem; }
      function setT0(v) { const f = getActiveFicha(); if (f) { f.sepsisT0 = v; saveFichas(); } else sepsisMem = v; tickSepsis(); }
      function tickSepsis() {
        const t0 = getT0();
        if (!t0) { $("sp-clock").textContent = "Sin hora cero"; $("sp-abx").textContent = ""; return; }
        const now = Date.now(), lim = $("sp-choque").checked ? 60 : 180, resta = lim - Math.floor((now - t0) / 60000);
        $("sp-clock").textContent = elapsedTxt(t0, now);
        $("sp-abx").textContent = "Antibiótico: " + (resta > 0 ? "quedan " + resta + " min (meta ≤ " + (lim / 60) + " h)" : "meta de " + (lim / 60) + " h excedida");
        setTile("tile-sp-val", elapsedTxt(t0, now), resta <= 0 ? "danger" : "");
      }
      function calcSepsis() {
        if (pedBlock()) { setAlert("sp-res", "danger", "Menor de 16 años: usa Pedi Assist."); return; }
        const r = computeSepsis({ peso: nv("sp-peso"), hipo: $("sp-hipo").checked, lac: nv("sp-lac"), ne: nv("sp-ne"), neh: nv("sp-neh"), choque: $("sp-choque").checked });
        const l = [];
        l.push(r.indicaBolo ? "<strong>Cristaloide balanceado 30 mL/kg: " + (r.bolo !== null ? r.bolo + " mL" : "captura el peso") + "</strong> en las primeras 3 h, con reevaluación (llenado capilar). Reevalúa con cuidado en insuficiencia cardiaca, enfermedad renal crónica u obesidad." : "Sin hipotensión ni lactato ≥ 4: el bolo de 30 mL/kg no está indicado por este criterio.");
        if (r.lacRepetir) l.push("Lactato &gt; 2 mmol/L: repetir.");
        l.push("Antibiótico en ≤ " + (r.abxMin / 60) + " h" + (r.abxMin === 60 ? " (choque o sepsis probable)." : " si la sepsis es solo posible y sin choque.") + " Sin esquemas empíricos en esta versión.");
        if (r.vaso) l.push("<strong>Noradrenalina 0.25–0.5 mcg/kg/min:</strong> valora agregar vasopresina.");
        if (r.hidro) l.push("<strong>Hidrocortisona 50 mg IV c/6 h (200 mg/día):</strong> noradrenalina ≥ 0.25 mcg/kg/min por ≥ 4 h.");
        const cls = r.hidro ? "danger" : r.vaso || r.indicaBolo ? "warn" : "ok";
        setBadge("sp-badge", r.bolo !== null ? r.bolo + " mL" : "--", cls);
        setAlert("sp-res", cls, l.join("<br>"));
        calcSummaries.sepsis = "Sepsis, primera hora: " + (r.bolo !== null ? "cristaloide 30 mL/kg = " + r.bolo + " mL" : "sin criterio de bolo") + (r.hidro ? "; hidrocortisona 200 mg/día" : "") + (r.vaso ? "; valorar vasopresina" : "") + ".";
        tickSepsis();
      }

      // SDRA (definición global 2023) y ventilación protectora
      function computeSdra(o) {
        const fio = fin(o.fio2) && o.fio2 > 0 ? (o.fio2 > 1 ? o.fio2 / 100 : o.fio2) : NaN;
        const pb = fin(o.pb) && o.pb > 300 ? o.pb : 760;
        const peepOk = fin(o.peep) && o.peep >= 5;
        const r = { fio, pb, pf: null, pfc: null, corr: false, sf: null, sfOk: false, metrica: null, valor: null, nivel: null, sev: null, cumple: false, prono: false, berlin: null, aplica: o.modo === "vmi" || o.modo === "hfno" || o.modo === "vni" };
        if (!fin(fio)) return r;
        if (fin(o.pao2) && o.pao2 > 0) { r.pf = o.pao2 / fio; r.corr = pb < 674; r.pfc = r.corr ? r.pf * (pb / 760) : r.pf; }
        if (fin(o.spo2) && o.spo2 > 0) { r.sfOk = o.spo2 <= 97; r.sf = o.spo2 / fio; }
        if (r.pfc !== null) { r.metrica = "pf"; r.valor = r.pfc; } else if (r.sf !== null && r.sfOk) { r.metrica = "sf"; r.valor = r.sf; }
        if (r.valor === null) return r;
        const u = r.metrica === "pf" ? [100, 200, 300] : [148, 235, 315];
        r.nivel = r.valor <= u[0] ? "grave" : r.valor <= u[1] ? "moderado" : r.valor <= u[2] ? "leve" : null;
        const invasiva = o.modo === "vmi", peepReq = o.modo === "vmi" || o.modo === "vni";
        r.sev = invasiva ? r.nivel : null;
        r.cumple = r.aplica && r.nivel !== null && (!peepReq || peepOk) && !!o.img && !!o.orig;
        r.prono = invasiva && r.metrica === "pf" && r.pfc < 150 && fio >= 0.6 && peepOk;
        if (r.pf !== null && peepOk) r.berlin = r.pf <= 100 ? "grave" : r.pf <= 200 ? "moderado" : r.pf <= 300 ? "leve" : null;
        return r;
      }
      function calcSdra() {
        const r = computeSdra({ pao2: nv("sd-pao2"), spo2: nv("sd-spo2"), fio2: nv("sd-fio2"), peep: nv("sd-peep"), pb: nv("sd-pb"), modo: $("sd-modo").value, img: $("sd-img").checked, orig: $("sd-orig").checked });
        $("sd-pf").textContent = r.pf !== null ? Math.round(r.pf) : "--";
        $("sd-pfc").textContent = r.pfc !== null ? Math.round(r.pfc) : "--";
        $("sd-pfc-s").textContent = r.corr ? "Pb " + r.pb + " (corregido)" : "sin corrección";
        $("sd-sf").textContent = r.sf !== null ? Math.round(r.sf) : "--";
        $("sd-sf-s").textContent = r.sf !== null && !r.sfOk ? "no válida (SpO₂ > 97 %)" : "SpO₂ ≤ 97 %";
        if (r.valor === null) { setBadge("sd-badge", "--"); setTile("tile-sd-val", "--"); setAlert("sd-res", "", "Captura PaO₂ y FiO₂ (o SpO₂ ≤ 97 % y FiO₂)."); delete calcSummaries.sdra; return; }
        const l = [];
        let cls = "warn", badge = "No cumple";
        if (!r.aplica) l.push("La definición global requiere ventilación mecánica, VNI/CPAP con PEEP ≥ 5 o cánula de alto flujo ≥ 30 L/min.");
        else if (r.nivel === null) { cls = "ok"; badge = "Sin SDRA"; l.push("Oxigenación por arriba de los cortes (P/F ≤ 300 o S/F ≤ 315)."); }
        else if (!r.cumple) l.push("Oxigenación en rango " + r.nivel + ", pero faltan criterios: " + [(!!$("sd-img").checked ? "" : "opacidades bilaterales"), (!!$("sd-orig").checked ? "" : "origen no cardiogénico"), ((r.aplica && (($("sd-modo").value === "vmi" || $("sd-modo").value === "vni") && !(nv("sd-peep") >= 5))) ? "PEEP ≥ 5" : "")].filter(Boolean).join(", ") + ".");
        else { cls = r.sev === "grave" ? "danger" : "warn"; badge = r.sev ? "SDRA " + r.sev : "SDRA no intubado"; l.push("<strong>" + (r.sev ? "SDRA " + r.sev : "SDRA en paciente no intubado (sin graduación)") + "</strong> por " + (r.metrica === "pf" ? "P/F" + (r.corr ? " corregido por altitud" : "") : "S/F") + " " + Math.round(r.valor) + "."); }
        if (r.corr) l.push("Altitud: P/F crudo " + Math.round(r.pf) + " y corregido " + Math.round(r.pfc) + " (× " + r.pb + "/760).");
        if (r.berlin) l.push("Berlín 2012 (referencia, P/F crudo): " + r.berlin + ".");
        if (r.prono) { cls = "danger"; l.push("<strong>Prono ≥ 16 h al día</strong>: P/F &lt; 150 con FiO₂ ≥ 0.6 y PEEP ≥ 5."); }
        setBadge("sd-badge", badge, cls); setTile("tile-sd-val", (r.metrica === "pf" ? "P/F " : "S/F ") + Math.round(r.valor), cls === "ok" ? "" : cls);
        setAlert("sd-res", cls, l.join("<br>"));
        calcSummaries.sdra = "SDRA: " + plain(l.join(" ")) ;
        updateUrgDot();
      }
      function computeVent(o) {
        const pbw = pesoPredicho(o.sexo, o.talla), alertas = [];
        const dp = fin(o.pplat) && fin(o.peep) ? o.pplat - o.peep : NaN;
        const mlkg = fin(o.vt) && pbw > 0 ? o.vt / pbw : NaN;
        if (fin(o.pplat) && o.pplat > 30) alertas.push("Pplat &gt; 30 cmH₂O");
        if (fin(dp) && dp > 15) alertas.push("Presión de distensión (ΔP) &gt; 15 cmH₂O");
        if (fin(mlkg) && mlkg > 8) alertas.push("VT &gt; 8 mL/kg de peso predicho");
        return { pbw, vtMeta: pbw * (o.mlkg || 6), vtMin: pbw * 4, vtMax: pbw * 8, mlkg, dp, cdin: fin(dp) && dp > 0 && fin(o.vt) ? o.vt / dp : NaN, alertas };
      }
      function calcVent() {
        if (pedBlock()) { setAlert("vt-res", "danger", "Menor de 16 años: usa Pedi Assist."); return; }
        const talla = nv("vt-talla");
        if (!(talla > 100)) { $("vt-pbw").textContent = "--"; $("vt-meta").textContent = "--"; $("vt-dp").textContent = "--"; setBadge("vt-badge", "--"); setTile("tile-vt-val", "--"); setAlert("vt-res", "", "Captura la talla (cm)."); return; }
        const r = computeVent({ sexo: $("vt-sexo").value, talla, mlkg: Number($("vt-mlkg").value), vt: nv("vt-vt"), peep: nv("vt-peep"), pplat: nv("vt-pplat") });
        $("vt-pbw").textContent = fmt(r.pbw, 1); $("vt-meta").textContent = Math.round(r.vtMeta); $("vt-dp").textContent = fin(r.dp) ? fmt(r.dp, 0) : "--";
        const cls = r.alertas.length ? "danger" : "ok";
        setBadge("vt-badge", "VT " + Math.round(r.vtMeta), cls); setTile("tile-vt-val", "VT " + Math.round(r.vtMeta), cls === "ok" ? "" : cls);
        setAlert("vt-res", cls, "Peso predicho <strong>" + fmt(r.pbw, 1) + " kg</strong>: VT " + Math.round(r.vtMeta) + " mL a " + $("vt-mlkg").value + " mL/kg (rango 4–8 = " + Math.round(r.vtMin) + "–" + Math.round(r.vtMax) + " mL)." +
          (fin(r.mlkg) ? "<br>VT programado: " + fmt(r.mlkg, 1) + " mL/kg." : "") + (fin(r.dp) ? "<br>ΔP " + fmt(r.dp, 0) + " cmH₂O" + (fin(r.cdin) ? "; distensibilidad " + fmt(r.cdin, 0) + " mL/cmH₂O." : ".") : "") +
          (r.alertas.length ? "<br><strong>ALERTA:</strong> " + r.alertas.join("; ") + "." : "<br>Metas: Pplat ≤ 30 y ΔP ≤ 15 cmH₂O."));
        calcSummaries.vent = "Ventilación: peso predicho " + fmt(r.pbw, 1) + " kg, VT meta " + Math.round(r.vtMeta) + " mL" + (fin(r.dp) ? ", ΔP " + fmt(r.dp, 0) + " cmH2O" : "") + (r.alertas.length ? " | ALERTA: " + plain(r.alertas.join("; ")) : "") + ".";
        updateUrgDot();
      }
      function fmt(n, d) { return fin(n) ? n.toFixed(d == null ? 1 : d) : "--"; }
      function updateUrgDot() {
        const hasRed = document.querySelectorAll("#urg-subnav .tile-val.lvl-danger").length > 0;
        $("urg-nav-dot").classList.toggle("hidden", !hasRed);
      }

      /* ---------- Infusiones (mcg/kg/min o mcg/kg/h <-> mL/h) ---------- */
      /* presets = [cantidad, volumen mL]; f = factor de la cantidad (mg, mcg, U) a la unidad de la dosis; urg = clave en PUMP_DRUGS de Urg */
      const UCI_INFUSIONES = {
        norad: { name: "Noradrenalina", unit: "mcg/kg/min", amtUnit: "mg", f: 1000, perMin: true, weight: true, min: 0.01, max: 1.0, presets: [[8, 250], [4, 250], [16, 250], [4, 50]], urg: "norepi", nota: "Primera línea en el choque séptico; meta PAM ≥ 65 mmHg. Vía central preferible; la periférica sirve para iniciar." },
        vaso: { name: "Vasopresina", unit: "U/min", amtUnit: "U", f: 1, perMin: true, weight: false, min: 0.01, max: 0.04, presets: [[20, 100]], urg: "vaso", nota: "Dosis fija 0.03 U/min (máx. 0.04) como segundo vasopresor." },
        dobu: { name: "Dobutamina", unit: "mcg/kg/min", amtUnit: "mg", f: 1000, perMin: true, weight: true, min: 2.5, max: 20, presets: [[250, 250]], urg: "dobuta", nota: "Inotrópico en bajo gasto o disfunción miocárdica." },
        propo: { name: "Propofol", unit: "mcg/kg/min", amtUnit: "mg", f: 1000, perMin: true, weight: true, min: 5, max: 50, presets: [[1000, 100]], urg: "propofol", nota: "10 mg/mL sin diluir. Aporta 1.1 kcal/mL (se descuenta en Nutrición). Vigila triglicéridos y no pases de 48 h con dosis altas." },
        midaz: { name: "Midazolam", unit: "mg/kg/h", amtUnit: "mg", f: 1, perMin: false, weight: true, min: 0.02, max: 0.15, presets: [[50, 50]], urg: "midaz", nota: "PADIS 2018 prefiere propofol o dexmedetomidina sobre las benzodiacepinas. Rango en UCI: POR PRECISAR." },
        fenta: { name: "Fentanilo", unit: "mcg/kg/h", amtUnit: "mcg", f: 1, perMin: false, weight: true, min: 0.5, max: 3.0, presets: [[500, 50]], urg: "fenta", nota: "Analgesia primero (analgosedación); titula por CPOT. Rango en UCI: POR PRECISAR." },
        dexme: { name: "Dexmedetomidina", unit: "mcg/kg/h", amtUnit: "mcg", f: 1, perMin: false, weight: true, min: 0.2, max: 0.7, presets: [[200, 50]], urg: null, nota: "Sin bolo en UCI. Vigila bradicardia e hipotensión." }
      };
      function calcInfusion(key, mode, peso, val, amt, vol) {
        const d = UCI_INFUSIONES[key];
        if (!d || !(amt > 0) || !(vol > 0) || !fin(val) || val < 0) return { valid: false };
        if (d.weight && !(peso > 0)) return { valid: false, msg: "Captura el peso." };
        const conc = (amt * d.f) / vol;
        const k = (d.weight ? peso : 1) * (d.perMin ? 60 : 1);
        let mlh, dose;
        if (mode === "ml") { mlh = val; dose = (mlh * conc) / k; } else { dose = val; mlh = (dose * k) / conc; }
        return { valid: true, conc: rnd(conc, 3), mlh: rnd(mlh, 2), dose: rnd(dose, 4), abs: rnd(dose * (d.weight ? peso : 1), 3), absUnit: d.unit.replace("/kg", ""), warns: infWarns(key, dose) };
      }
      function infWarns(key, dose) {
        const out = [], d = UCI_INFUSIONES[key], w = (cls, txt) => out.push({ cls, txt });
        if (!d || !(dose > 0)) return out;
        if (key === "norad") {
          if (dose > 1.0) w("danger", "Fuera de rango (&gt; 1.0 mcg/kg/min): verifica dilución, peso y bomba antes de continuar.");
          else if (dose > 0.5) w("danger", "Dosis alta (&gt; 0.5 mcg/kg/min): agrega vasopresina, valora hidrocortisona y busca la causa del choque refractario.");
          else if (dose >= 0.25) w("warn", "Dosis ≥ 0.25 mcg/kg/min: agregar vasopresina; valorar hidrocortisona (SSC 2021).");
        } else if (key === "propo") {
          if (dose > 4000 / 60) w("danger", "Más de 4 mg/kg/h: riesgo de síndrome por infusión de propofol. Vigila triglicéridos, CK, lactato y acidosis.");
          else if (dose > d.max) w("warn", "Arriba del rango habitual (&gt; 50 mcg/kg/min = 3 mg/kg/h).");
        } else if (key === "vaso") {
          if (dose > 0.04) w("danger", "Vasopresina &gt; 0.04 U/min: arriba del máximo habitual; verifica dilución y bomba.");
        } else if (key === "dexme") {
          if (dose > d.max) w("warn", "Arriba de 0.7 mcg/kg/h (hasta 1.5: POR PRECISAR). Vigila bradicardia e hipotensión; sin bolo.");
        } else if (dose > d.max) w("danger", "Supera el rango habitual (" + d.min + "–" + d.max + " " + d.unit + "): verifica dilución, peso y bomba.");
        if (dose < d.min) w("warn", "Por debajo del rango habitual (" + d.min + "–" + d.max + " " + d.unit + ").");
        return out;
      }
      function infNoteText(key, mode, r, peso, amt, vol) {
        const d = UCI_INFUSIONES[key];
        return "Infusión de " + d.name.toLowerCase() + " (" + amt + " " + d.amtUnit + "/" + vol + " mL = " + r.conc + " " + d.unit.split("/")[0] + "/mL): " + r.dose + " " + d.unit + (d.weight ? " con " + peso + " kg" : "") + " = " + r.mlh + " mL/h.";
      }
      let dilu = {};
      function loadDiluciones() { try { const o = JSON.parse(localStorage.getItem(KA("diluciones")) || "{}"); dilu = o && typeof o === "object" ? o : {}; } catch (_) { dilu = {}; } }
      function saveDilucion(key, amt, vol) {
        if (!(amt > 0) || !(vol > 0)) return false;
        dilu[key] = [amt, vol];
        try { localStorage.setItem(KA("diluciones"), JSON.stringify(dilu)); } catch (_) {}
        return true;
      }
      function getDil(key) { const s = dilu[key]; return Array.isArray(s) && s[0] > 0 && s[1] > 0 ? s : UCI_INFUSIONES[key].presets[0]; }
      let infMode = "dose";
      function setInfDrug(key) { $("inf-drug").value = key; loadDilInputs(); renderInfusion(); }
      function loadDilInputs() {
        const key = $("inf-drug").value, d = UCI_INFUSIONES[key], s = getDil(key);
        $("inf-amt").value = s[0]; $("inf-vol").value = s[1]; $("inf-amt-u").textContent = d.amtUnit;
        $("inf-presets").innerHTML = d.presets.map((p, i) => '<button type="button" class="chip" data-preset="' + i + '">' + p[0] + " " + d.amtUnit + " / " + p[1] + " mL</button>").join("");
        $("inf-peso-wrap").classList.toggle("hidden", !d.weight);
      }
      function renderInfusion() {
        const key = $("inf-drug").value, d = UCI_INFUSIONES[key];
        $("inf-val-lbl").textContent = infMode === "dose" ? "Dosis (" + d.unit + ")" : "Velocidad de bomba (mL/h)";
        $("inf-m1-l").textContent = infMode === "dose" ? "mL/h" : d.unit;
        if (pedBlock()) { setAlert("inf-res", "danger", "Menor de 16 años: usa Pedi Assist."); $("inf-m1").textContent = "--"; return; }
        const amt = nv("inf-amt"), vol = nv("inf-vol"), peso = nv("inf-peso");
        $("inf-dil-sum").textContent = amt + " " + d.amtUnit + " / " + vol + " mL";
        const r = calcInfusion(key, infMode, peso, nv("inf-val"), amt, vol);
        if (!r.valid) { $("inf-m1").textContent = "--"; $("inf-conc").textContent = fin(amt) && vol > 0 ? rnd((amt * d.f) / vol, 3) + " " + d.unit.split("/")[0] + "/mL" : "--"; $("inf-abs").textContent = "dosis absoluta"; setBadge("inf-badge", "--"); setAlert("inf-res", "", escapeHtml(r.msg || "") + '<div class="cfg-help">' + escapeHtml(d.nota) + "</div>"); delete calcSummaries.inf; return; }
        $("inf-m1").textContent = infMode === "dose" ? r.mlh : r.dose;
        $("inf-m1-s").textContent = infMode === "dose" ? "velocidad de bomba" : d.unit;
        $("inf-conc").textContent = r.conc + " " + d.unit.split("/")[0] + "/mL";
        $("inf-abs").textContent = r.abs + " " + r.absUnit;
        const worst = r.warns.some((x) => x.cls === "danger") ? "danger" : r.warns.length ? "warn" : "ok";
        setBadge("inf-badge", d.name, worst);
        let h = r.warns.map((x) => '<div class="alert ' + x.cls + '">' + x.txt + "</div>").join("") || '<div class="alert ok"><strong>Dentro del rango habitual</strong> (' + d.min + "–" + d.max + " " + d.unit + ").</div>";
        const f = getActiveFicha();
        if (d.weight && f && imc(Number(f.peso), Number(f.talla)) >= 30) h += '<div class="alert warn">Obesidad (IMC ≥ 30): confirma si dosificas con peso real o ajustado (POR PRECISAR).</div>';
        h += '<div class="cfg-help">' + escapeHtml(d.nota) + " Concentración siempre editable: verifica mg frente a mcg.</div>";
        $("inf-res").innerHTML = h;
        calcSummaries.inf = infNoteText(key, infMode, r, peso, amt, vol);
      }
      function renderInfSelect() { $("inf-drug").innerHTML = Object.keys(UCI_INFUSIONES).map((k) => '<option value="' + k + '">' + UCI_INFUSIONES[k].name + " (" + UCI_INFUSIONES[k].unit + ")</option>").join(""); }

      /* ---------- Metabólico: gasometría y sodio (copiados de MI Assist) ---------- */
''' + mi_js + r'''
      function computeK(k, ecg, mg) {
        const l = []; let cls = "ok", st = "Normal";
        if (fin(k)) {
          if (k >= 6.5 || (k >= 5.5 && ecg)) { cls = "danger"; st = "HiperK grave"; l.push("<strong>⛔ HIPERKALEMIA GRAVE / CAMBIOS ECG (K⁺ " + k + "):</strong> 1) <strong>Gluconato de calcio 10 % 1 g (10 mL) IV en 3–5 min</strong> (estabiliza la membrana); 2) insulina regular 10 UI IV + 25–50 g de dextrosa IV; 3) salbutamol nebulizado 10–20 mg; 4) furosemida IV, resinas o hemodiálisis."); }
          else if (k > 5.0) { cls = "warn"; st = "Hiperkalemia"; l.push("<strong>Hiperkalemia (" + k + " mEq/L):</strong> ECG de 12 derivaciones, suspende IECA/ARA-II/espironolactona y AINE, y valora diurético de asa o resinas."); }
          else if (k < 2.5) { cls = "danger"; st = "HipoK grave"; l.push("<strong>⛔ HIPOKALEMIA GRAVE (K⁺ " + k + "):</strong> monitorización ECG continua. KCl IV <strong>periférico ≤ 10 mEq/h con concentración ≤ 40 mEq/L</strong>; por vía central: según el protocolo institucional (POR PRECISAR). Corrige el magnesio (MgSO₄ 2 g IV)."); }
          else if (k < 3.5) { cls = "warn"; st = "Hipokalemia"; l.push("<strong>Hipokalemia (" + k + " mEq/L):</strong> KCl oral 40–80 mEq/día divididos si tolera la vía oral, o KCl IV periférico ≤ 10 mEq/h y ≤ 40 mEq/L; vigila el magnesio."); }
        } else st = "--";
        if (fin(mg) && mg < 1.7) { if (cls === "ok") cls = "warn"; l.push("<strong>Hipomagnesemia (Mg " + mg + "):</strong> sulfato de magnesio 2 g IV en 1–2 h (necesario para corregir el potasio)."); }
        return { cls, st, lines: l };
      }
      function calcK() {
        const r = computeK(nv("pk-k"), $("pk-ecg").checked, nv("pk-mg"));
        const k = nv("pk-k");
        setBadge("k-badge", fin(k) ? "K " + k : "--", r.cls === "ok" ? "" : r.cls); setTile("tile-k-val", fin(k) ? "K " + k : "--", r.cls === "ok" ? "" : r.cls);
        setAlert("pk-res", r.cls, r.lines.join("<br>"));
        calcSummaries.potasio = "Potasio: " + (fin(k) ? "K⁺ " + k + " mEq/L (" + r.st + ")" : "sin dato") + (fin(nv("pk-mg")) ? ", Mg " + nv("pk-mg") + " mg/dL" : "") + ".";
      }

      function computeNutri(o) {
        const peso = o.peso, im = imc(peso, o.talla), ideal = o.talla > 0 ? pesoPredicho(o.sexo, o.talla) : NaN;
        let kMin, kMax, pMin, pMax, regla;
        if (fin(im) && im >= 30 && fin(ideal)) {
          if (im <= 50) { kMin = 11 * peso; kMax = 14 * peso; regla = "Obesidad IMC 30–50: 11–14 kcal/kg de peso real (ASPEN)"; }
          else { kMin = 22 * ideal; kMax = 25 * ideal; regla = "Obesidad IMC > 50: 22–25 kcal/kg de peso ideal (ASPEN)"; }
          pMin = pMax = (im >= 40 ? 2.5 : 2.0) * ideal;
        } else { kMin = kMax = 25 * peso; pMin = 1.2 * peso; pMax = 2.0 * peso; regla = "25 kcal/kg de peso real; proteína 1.2–2.0 g/kg"; }
        const fase = o.fase === 1 ? 0.7 : 1;
        const prop = (fin(o.propMlH) ? o.propMlH : 0) * 24 * 1.1, dex = (fin(o.dexG) ? o.dexG : 0) * 3.4;
        const mn = Math.max(0, kMin * fase - prop - dex), mx = Math.max(0, kMax * fase - prop - dex);
        return { imc: im, ideal, kMin: Math.round(kMin), kMax: Math.round(kMax), pMin: Math.round(pMin), pMax: Math.round(pMax), regla, fase, propKcal: Math.round(prop), dexKcal: Math.round(dex), netoMin: Math.round(mn), netoMax: Math.round(mx), obeso: fin(im) && im >= 30 };
      }
      function calcNutri() {
        const peso = nv("nu-peso");
        if (!(peso > 20)) { $("nu-kcal").textContent = "--"; $("nu-prot").textContent = "--"; $("nu-neto").textContent = "--"; setBadge("nu-badge", "--"); setTile("tile-nu-val", "--"); setAlert("nu-res", "", "Captura el peso."); return; }
        const r = computeNutri({ peso, talla: nv("nu-talla"), sexo: $("nu-sexo").value, propMlH: nv("nu-prop"), dexG: nv("nu-dex"), fase: Number($("nu-fase").value) });
        const rg = (a, b) => (a === b ? String(a) : a + "–" + b);
        $("nu-kcal").textContent = rg(r.kMin, r.kMax); $("nu-prot").textContent = rg(r.pMin, r.pMax); $("nu-neto").textContent = rg(r.netoMin, r.netoMax);
        setBadge("nu-badge", fin(r.imc) ? "IMC " + r.imc.toFixed(1) : "--", r.obeso ? "warn" : ""); setTile("tile-nu-val", rg(r.kMin, r.kMax) + " kcal");
        setAlert("nu-res", r.obeso ? "warn" : "ok", "<strong>" + escapeHtml(r.regla) + ".</strong>" + (r.fase < 1 ? " Días 1–3: avanza hasta 70 % de la meta." : "") + "<br>Descuento por propofol (1.1 kcal/mL): " + r.propKcal + " kcal; por dextrosa (3.4 kcal/g): " + r.dexKcal + " kcal.<br>Riesgo de realimentación: vigila fósforo, potasio y magnesio al iniciar." + (fin(r.imc) ? "" : "<br>Sin talla no se ajusta por obesidad."));
        calcSummaries.nutri = "Nutrición: meta " + rg(r.kMin, r.kMax) + " kcal/día y proteína " + rg(r.pMin, r.pMax) + " g/día; kcal netas " + rg(r.netoMin, r.netoMax) + " (tras propofol " + r.propKcal + " y dextrosa " + r.dexKcal + " kcal).";
      }

      function calcAll() {
        calcSofa(); calcQsofa(); calcApache(); calcGcs(); calcRass(); calcCpot(); calcRenal();
        calcSepsis(); calcSdra(); calcVent(); renderInfusion(); calcGaso(); calcSodio(); calcK(); calcNutri(); renderEdadAviso();
      }
      [["#calc-sofa", calcSofa], ["#calc-qsofa", calcQsofa], ["#calc-apache", calcApache], ["#calc-gcs", calcGcs], ["#calc-rass", calcRass], ["#calc-cpot", calcCpot],
       ["#calc-sepsis", calcSepsis], ["#calc-sdra", calcSdra], ["#calc-vent", calcVent], ["#calc-gaso", calcGaso], ["#calc-sodio", calcSodio], ["#calc-potasio", calcK], ["#calc-nutri", calcNutri], ["#calc-renal", calcRenal]
      ].forEach(([sel, fn]) => document.querySelectorAll(sel + " input, " + sel + " select").forEach((e) => { e.addEventListener("input", fn); e.addEventListener("change", fn); }));
      $("sp-choque").addEventListener("change", tickSepsis);
      $("btn-sp-t0").addEventListener("click", () => setT0(Date.now()));
      $("btn-sp-t0-reset").addEventListener("click", () => setT0(null));
      $("inf-drug").addEventListener("change", () => { loadDilInputs(); renderInfusion(); });
      ["inf-peso", "inf-val"].forEach((id) => $(id).addEventListener("input", renderInfusion));
      ["inf-amt", "inf-vol"].forEach((id) => $(id).addEventListener("input", () => { saveDilucion($("inf-drug").value, nv("inf-amt"), nv("inf-vol")); renderInfusion(); }));
      $("inf-presets").addEventListener("click", (e) => {
        const b = e.target.closest("[data-preset]"); if (!b) return;
        const key = $("inf-drug").value, p = UCI_INFUSIONES[key].presets[Number(b.dataset.preset)];
        saveDilucion(key, p[0], p[1]); loadDilInputs(); renderInfusion();
      });
      $("btn-inf-reset").addEventListener("click", () => {
        const key = $("inf-drug").value; delete dilu[key];
        try { localStorage.setItem(KA("diluciones"), JSON.stringify(dilu)); } catch (_) {}
        loadDilInputs(); renderInfusion(); showToast("Dilución restablecida.");
      });
      $("inf-mode").querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
        infMode = b.dataset.imode;
        $("inf-mode").querySelectorAll("button").forEach((x) => x.classList.toggle("active", x === b));
        $("inf-val").value = ""; renderInfusion();
      }));

      const noteMap = { "btn-sof-note": "sofa", "btn-qs-note": "qsofa", "btn-ap-note": "apache", "btn-gcs-note": "gcs", "btn-rass-note": "rass", "btn-cp-note": "cpot", "btn-ren-note": "renal",
        "btn-sp-note": "sepsis", "btn-sd-note": "sdra", "btn-vt-note": "vent", "btn-inf-note": "inf", "btn-gas-note": "gaso", "btn-na-note": "sodio", "btn-pk-note": "potasio", "btn-nu-note": "nutri" };
      Object.entries(noteMap).forEach(([btnId, key]) => $(btnId).addEventListener("click", () => {
        if (!calcSummaries[key]) { showToast("Captura primero los datos."); return; }
        appendToNota(calcSummaries[key]);
      }));
      $("btn-calc-all-note").addEventListener("click", () => {
        const act = document.querySelector("#tab-calc .calc-panel.active"); const key = act ? act.id.replace("calc-", "") : "";
        if (calcSummaries[key]) appendToNota(calcSummaries[key]); else showToast("Captura datos en la escala abierta.");
      });
      $("btn-urg-note").addEventListener("click", () => {
        const act = document.querySelector("#tab-urg .calc-panel.active"); const key = act ? act.id.replace("calc-", "") : "";
        if (calcSummaries[key]) appendToNota(calcSummaries[key]); else showToast("Captura datos en la guía abierta.");
      });

      /* Plantilla de nota de evolución por sistemas (NOM-004-SSA3-2012; NOM-025-SSA3-2013: vigencia por verificar) */
      const UCI_SISTEMAS = [
        ["NEUROLÓGICO", "Glasgow [NO REFERIDO] | RASS [NO REFERIDO] | CAM-ICU [NO REFERIDO] | CPOT [NO REFERIDO]"],
        ["HEMODINÁMICO", "PAM [NO REFERIDO] mmHg | noradrenalina [NO REFERIDO] mcg/kg/min | lactato [NO REFERIDO] mmol/L"],
        ["VENTILATORIO", "modo [NO REFERIDO] | VT [NO REFERIDO] mL | PEEP [NO REFERIDO] | Pplat [NO REFERIDO] | FiO2 [NO REFERIDO] | PaO2/FiO2 [NO REFERIDO]"],
        ["RENAL-METABÓLICO", "diuresis [NO REFERIDO] | balance hídrico [NO REFERIDO] | creatinina [NO REFERIDO] | Na [NO REFERIDO] | K [NO REFERIDO]"],
        ["INFECCIOSO", "temperatura [NO REFERIDO] | cultivos [NO REFERIDO] | antibiótico y día [NO REFERIDO]"],
        ["HEMATOLÓGICO", "Hb [NO REFERIDO] | plaquetas [NO REFERIDO] | profilaxis antitrombótica [NO REFERIDO]"],
        ["NUTRICIONAL", "vía [NO REFERIDO] | meta kcal y proteína [NO REFERIDO] | glucosa [NO REFERIDO]"],
        ["DISPOSITIVOS", "tubo orotraqueal [NO REFERIDO] | CVC [NO REFERIDO] | línea arterial [NO REFERIDO] | sonda vesical [NO REFERIDO]"]
      ];
      function notaPorSistemas() { return UCI_SISTEMAS.map((s) => s[0] + ": " + s[1]).join("\n"); }
      $("btn-nota-sistemas").addEventListener("click", () => appendToNota(notaPorSistemas()));

      function readMedico() {
        const g = (k) => (localStorage.getItem(K(k)) || "").trim();
        return { nombre: g("med_nombre"), tituloProf: g("med_titulo_prof"), cedula: g("med_cedula"), titulo: g("med_titulo"), unidad: g("med_unidad"), domicilio: g("med_domicilio"), tel: g("med_tel") };
      }
      function printFormattedDocument(title, bodyText) {
        const m = readMedico(), px = getActiveFicha();
        const html = '<div class="ps-head"><h2>' + escapeHtml(m.nombre || title) + '</h2>' +
          '<div class="ps-meta">' + escapeHtml([m.tituloProf, m.cedula ? "Céd. Prof. " + m.cedula : "", m.titulo].filter(Boolean).join(" · ")) + '<br>' +
          escapeHtml([m.unidad, m.domicilio, m.tel ? "Tel. " + m.tel : ""].filter(Boolean).join(" · ")) + '</div></div>' +
          '<div class="ps-px"><span><strong>Fecha:</strong> ' + formatFechaMx() + '</span>' +
          (px?.nombre ? '<span><strong>Paciente:</strong> ' + escapeHtml(px.nombre) + '</span>' : "") +
          (px?.edad ? '<span><strong>Edad:</strong> ' + escapeHtml(px.edad) + ' a</span>' : "") + '</div>' +
          '<div class="ps-body">' + escapeHtml(bodyText) + '</div>';
        $("print-sheet").innerHTML = html;
        document.body.classList.add("print-sheet-active");
        window.print();
        setTimeout(() => document.body.classList.remove("print-sheet-active"), 500);
      }

''')

# ====================================================================== 8. NOTAS, FICHAS, AJUSTES (se conservan con cambios)
notes_js = cut(ORL, "      /* =======================================================\n         NOTAS CLÍNICAS NOM-004 + VOZ + GLOSARIO + PII + IA",
               "      // Vision IA con candado de privacidad (recorte + confirmación; la foto nunca se guarda)")
gl_old = cut(notes_js, '      let activeNotaTipo = "Consulta Externa";\n', '      $("exam-chips").innerHTML')
GL_NEW = r'''      let activeNotaTipo = "Evolución";
      const UCI_GLOSSARY = [
        ["UCI", "unidad de cuidados intensivos"], ["SDRA", "síndrome de dificultad respiratoria aguda"], ["VMI", "ventilación mecánica invasiva"],
        ["VNI", "ventilación no invasiva"], ["PEEP", "presión positiva al final de la espiración"], ["Pplat", "presión meseta"],
        ["PAM", "presión arterial media"], ["CVC", "catéter venoso central"], ["TRR", "terapia de reemplazo renal"],
        ["RASS", "escala de agitación y sedación de Richmond"], ["CAM-ICU", "método de evaluación de la confusión en la UCI"],
        ["SOFA", "evaluación secuencial de falla orgánica"], ["APACHE", "evaluación de fisiología aguda y salud crónica"], ["GCS", "escala de coma de Glasgow"],
        ["CPOT", "herramienta de observación del dolor en cuidados críticos"], ["VT", "volumen corriente"], ["PBW", "peso corporal predicho"],
        ["TFG", "tasa de filtración glomerular"], ["IV", "intravenosa"], ["EVC", "enfermedad vascular cerebral"]
      ];
      const EXAM_CHIPS = [
        "Neurológico: Glasgow [NO REFERIDO], RASS [NO REFERIDO], pupilas isocóricas normorreactivas",
        "Ventilatorio: VMI en modo [NO REFERIDO], VT [NO REFERIDO] mL, PEEP [NO REFERIDO], FiO2 [NO REFERIDO], Pplat [NO REFERIDO]",
        "Hemodinámico: PAM [NO REFERIDO] mmHg, noradrenalina [NO REFERIDO] mcg/kg/min, llenado capilar [NO REFERIDO]",
        "Renal-metabólico: diuresis [NO REFERIDO] mL/kg/h, balance hídrico [NO REFERIDO] mL, creatinina [NO REFERIDO]",
        "Infeccioso: temperatura [NO REFERIDO], cultivos [NO REFERIDO], antibiótico día [NO REFERIDO]",
        "Nutricional: vía [NO REFERIDO], meta [NO REFERIDO] kcal/día",
        "Dispositivos: tubo orotraqueal fijo a [NO REFERIDO] cm, CVC [NO REFERIDO], línea arterial [NO REFERIDO], sonda vesical [NO REFERIDO]"
      ];

'''
notes_js = rep(notes_js, gl_old, GL_NEW)
notes_js = rep(notes_js, "ORL_GLOSSARY", "UCI_GLOSSARY", 2)
notes_js = rep(notes_js, '"orl-legacy"', '"mg"', 2)
notes_js = rep(notes_js, '"PLAN / INDICACIONES: " + (rxState.items.length ? rxState.items.map((i) => formatRxItem(i).title + " — " + formatRxItem(i).line).join(" | ") : "[NO REFERIDO]"),',
               '"PLAN / INDICACIONES: " + ($("nota-plan").value.trim() || "[NO REFERIDO]"),')
notes_js = rep(notes_js, 'printFormattedDocument("Nota Médica", t, false)', 'printFormattedDocument("Nota Médica", t)')

fichas_js = cut(ORL, "      /* =======================================================\n         FICHA MULTI-PACIENTE (Px) + ENTREGA DE GUARDIA",
                "      /* =======================================================\n         BUSCADOR RÁPIDO & ATAJOS")
sync_old = cut(fichas_js, "      function syncFichaToApp(f) {\n", "      function renderFichaModal() {\n")
SYNC_NEW = r'''      function syncFichaToApp(f) {
        if (!f) return;
        const set = (id, v) => { const el = $(id); if (el && v !== "" && v != null) el.value = v; };
        ["ren-edad", "ap-edad"].forEach((id) => set(id, f.edad));
        ["ren-peso", "inf-peso", "sp-peso", "nu-peso", "na-peso"].forEach((id) => set(id, f.peso));
        ["ren-talla", "vt-talla", "nu-talla"].forEach((id) => set(id, f.talla));
        ["ren-sexo", "vt-sexo", "nu-sexo"].forEach((id) => set(id, f.sexo));
        set("ren-cr", f.cr);
        if (f.dx) $("nota-dx").value = f.dx;
        if (f.folio) $("nota-folio").value = f.folio;
        calcAll(); tickSepsis();
      }

'''
fichas_js = rep(fichas_js, sync_old, SYNC_NEW)
fichas_js = rep(fichas_js, '        $("ficha-cr").value = f?.cr || ""; $("ficha-embarazo").value = f?.embarazo || "no";\n', '        $("ficha-cr").value = f?.cr || "";\n')
fichas_js = rep(fichas_js, '''        $("ficha-alergia-bl").checked = !!f?.alergiaBL;
        $("ficha-hepato").checked = !!f?.hepato; $("ficha-gastritis").checked = !!f?.gastritis;
''', "")
fichas_js = rep(fichas_js, '          embarazo: $("ficha-embarazo").value,\n', "")
fichas_js = rep(fichas_js, '''          alergiaBL: $("ficha-alergia-bl").checked,
          hepato: $("ficha-hepato").checked,
          gastritis: $("ficha-gastritis").checked,
''', '          sepsisT0: ((fichas.find((x) => x.id === activeFichaId) || {}).sepsisT0) || null,\n')
fichas_js = rep(fichas_js, 'showToast("Ficha guardada y sincronizada.");', 'showToast(edadBloquea(obj.edad) ? "Ficha guardada. Menor de 16 años: usa Pedi Assist." : "Ficha guardada y sincronizada.");')
fichas_js = rep(fichas_js, 'printFormattedDocument("Entrega de Guardia", $("entrega-output").textContent, false)', 'printFormattedDocument("Entrega de Guardia", $("entrega-output").textContent)')

JUMPS = r'''      /* =======================================================
         BUSCADOR RÁPIDO & ATAJOS
      ======================================================= */
      const go = (tab, key) => () => { switchTab(tab); if (key) switchCalcPanel(key); };
      const goMore = (key) => () => { switchTab("tab-more"); switchMorePanel("metab"); switchCalcPanel(key); };
      const goInf = (key) => () => { switchTab("tab-inf"); setInfDrug(key); };
      const JUMP_ITEMS = [
        { lbl: "SOFA (Sepsis-3)", tag: "Escalas", fn: go("tab-calc", "sofa") },
        { lbl: "qSOFA", tag: "Escalas", fn: go("tab-calc", "qsofa") },
        { lbl: "APACHE II", tag: "Escalas", fn: go("tab-calc", "apache") },
        { lbl: "Glasgow", tag: "Escalas", fn: go("tab-calc", "gcs") },
        { lbl: "RASS y CAM-ICU", tag: "Escalas", fn: go("tab-calc", "rass") },
        { lbl: "CPOT (dolor)", tag: "Escalas", fn: go("tab-calc", "cpot") },
        { lbl: "Función Renal (CG / CKD-EPI)", tag: "Escalas", fn: go("tab-calc", "renal") },
        { lbl: "Sepsis, primera hora", tag: "Urgencias", fn: go("tab-urg", "sepsis") },
        { lbl: "SDRA y P/F (definición global 2023)", tag: "Urgencias", fn: go("tab-urg", "sdra") },
        { lbl: "Ventilación protectora (VT 6 mL/kg)", tag: "Urgencias", fn: go("tab-urg", "vent") },
        { lbl: "Noradrenalina (mL/h)", tag: "Infusiones", fn: goInf("norad") },
        { lbl: "Vasopresina (mL/h)", tag: "Infusiones", fn: goInf("vaso") },
        { lbl: "Propofol (mL/h)", tag: "Infusiones", fn: goInf("propo") },
        { lbl: "Dexmedetomidina (mL/h)", tag: "Infusiones", fn: goInf("dexme") },
        { lbl: "Gasometría (AG, Winter, Δ/Δ)", tag: "Metabólico", fn: goMore("gaso") },
        { lbl: "Sodio (Adrogué-Madias)", tag: "Metabólico", fn: goMore("sodio") },
        { lbl: "Potasio", tag: "Metabólico", fn: goMore("potasio") },
        { lbl: "Nutrición (25 kcal/kg)", tag: "Metabólico", fn: goMore("nutri") },
        { lbl: "Nota de evolución por sistemas", tag: "Notas", fn: () => switchTab("tab-notas") },
        { lbl: "Rol de Guardias", tag: "Rol", fn: () => { switchTab("tab-more"); switchMorePanel("rol"); } }
      ];
      $("quick-jump-input").addEventListener("input", () => {
        const q = $("quick-jump-input").value.toLowerCase().trim();
        $("quick-jump-clear").classList.toggle("hidden", !q);
        const menu = $("quick-jump-menu");
        if (!q) { menu.classList.add("hidden"); return; }
        const matches = JUMP_ITEMS.filter((x) => x.lbl.toLowerCase().includes(q) || x.tag.toLowerCase().includes(q)).slice(0, 8);
        menu.innerHTML = matches.map((m) => '<button type="button" class="quick-jump-item" data-ji="' + JUMP_ITEMS.indexOf(m) + '"><strong>' + escapeHtml(m.lbl) + '</strong><span>' + escapeHtml(m.tag) + "</span></button>").join("") || '<div style="padding:10px;color:var(--muted);font-size:13px">Sin resultados.</div>';
        menu.classList.remove("hidden");
      });
      $("quick-jump-menu").addEventListener("click", (e) => {
        const b = e.target.closest("[data-ji]"); if (!b) return;
        JUMP_ITEMS[Number(b.dataset.ji)].fn();
        $("quick-jump-input").value = ""; $("quick-jump-menu").classList.add("hidden"); $("quick-jump-clear").classList.add("hidden");
      });
      $("quick-jump-clear").addEventListener("click", () => { $("quick-jump-input").value = ""; $("quick-jump-menu").classList.add("hidden"); $("quick-jump-clear").classList.add("hidden"); });
      const QACT = { sofa: go("tab-calc", "sofa"), pf: go("tab-urg", "sdra"), sdra: go("tab-urg", "sdra"), vt: go("tab-urg", "vent"), norad: goInf("norad"), sepsis: go("tab-urg", "sepsis"),
        gaso: goMore("gaso"), sodio: goMore("sodio"), rass: go("tab-calc", "rass") };
      document.querySelectorAll("#quick-strip .quick-chip").forEach((c) => c.addEventListener("click", () => { const f = QACT[c.dataset.qact]; if (f) f(); }));

'''

settings_js = cut(ORL, "      /* =======================================================\n         AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & 71 PRUEBAS", "      // 71 Pruebas Determinísticas Reales")
settings_js = rep(settings_js, "& 71 PRUEBAS", "& {N} PRUEBAS")
settings_js = rep(settings_js, '["home-quick3", "Accesos rápidos"], ["ia-pulir", "Pulir nota con IA"], ["ia-vision", "Vision IA"]', '["home-quick3", "Accesos rápidos"], ["ia-pulir", "Pulir nota con IA"]')
settings_js = rep(settings_js, 'a.download = "orl-assist-respaldo-"', 'a.download = "uci-assist-respaldo-"')
settings_js = rep(settings_js, "loadFichas(); loadHistory(); loadRol(); loadModules();\n", "loadFichas(); loadHistory(); loadRol(); loadModules(); loadDiluciones(); loadDilInputs(); calcAll();\n")

# ====================================================================== 9. PRUEBAS
tests_src = cut(ORL, "        const tests = [\n", "        ];\n        let ok = 0; const fails = [];")


def grab(prefix):
    m = '          ["' + prefix
    i = one(tests_src, m)
    j = tests_src.find('\n          ["', i + 5)
    e = tests_src[i:j if j > 0 else len(tests_src)].rstrip()
    if e.endswith(","):
        e = e[:-1]
    e = e.replace('"orl-legacy"', '"mg"').replace("ra_v1_orl_", "ra_v1_uci_").replace("otorrinolaringologia", "medicina_critica").replace("orl-assist-", "uci-assist-").replace('"orl"', '"uci"')
    assert "orl" not in e.lower().replace("world", ""), f"uci v1.0: queda 'orl' en la prueba heredada {prefix!r}"
    return e.strip()


INH = ["Renal adulto CG 40a 70kg Cr 0.9 M", "Renal adulto mujer factor 0.85", "Renal CKD-EPI 2021 G1 sano", "Renal rechaza Cr fuera de rango",
       "IA: stripForAi quita", "PII detecta número de expediente", "Entrega de guardia: solo iniciales", "Claves con prefijo: propias ra_v1_orl_",
       "Ninguna clave de localStorage sin prefijo", "Puente: specialty otorrinolaringologia", "sw.js: CACHE_NAME orl-assist-v", "Contador de pruebas igual",
       "PII detecta CURP", "PII detecta teléfono", "Número en letras 24", "Iniciales LFPDPPP", "v1.1: datos clínicos con prefijo propio", "v1.1: puente v31/v32",
       "v1.3: al cargar las fichas", "v1.1: Usa el núcleo RACore", "v1.1: modo seguro sin núcleo", "v1.2: centinela", "v1.2: bloqueo", "v1.2: negativo clínico",
       "v1.2: falla cerrada", "Estilo «Suave»"]
inherited = [grab(p) for p in INH]

NEW = [
r'''["SOFA de 14 puntos igual a la suma de las opciones de MI (3+3+2+3+2+1)", () => computeSofa({ pf: 150, vent: true, plt: 30, bil: 3, cv: 3, gcs: 11, cr: 1.5 }).total === 14 && computeSofa({ pf: 150, vent: true, plt: 30, bil: 3, cv: 3, gcs: 11, cr: 1.5 }).faltan.length === 0]''',
r'''["SOFA 1996: bordes de cada órgano (400, 150, 20, 12, 5, 200/500 mL)", () => computeSofa({ pf: 399, vent: false, plt: 150, bil: 1.1, gcs: 15, cr: 1 }).resp === 1 && computeSofa({ pf: 80, vent: false, plt: 150, bil: 1, gcs: 15, cr: 1 }).resp === 2 && computeSofa({ pf: 80, vent: true, plt: 150, bil: 1, gcs: 15, cr: 1 }).resp === 4 && computeSofa({ pf: 400, plt: 149, bil: 1, gcs: 15, cr: 1 }).coag === 1 && computeSofa({ pf: 400, plt: 19, bil: 12, gcs: 5, cr: 5 }).coag === 4 && computeSofa({ pf: 400, plt: 19, bil: 12, gcs: 5, cr: 5 }).hep === 4 && computeSofa({ pf: 400, plt: 19, bil: 12, gcs: 5, cr: 5 }).sn === 4 && computeSofa({ pf: 400, plt: 200, bil: 1, gcs: 15, cr: 1, uop: 199 }).ren === 4 && computeSofa({ pf: 400, plt: 200, bil: 1, gcs: 15, cr: 1, uop: 499 }).ren === 3]''',
r'''["Sepsis-3: el aumento se mide contra el SOFA basal (≥ 2 puntos)", () => computeSofa({ pf: 400, plt: 150, bil: 1, gcs: 15, cr: 1.3, basal: 0 }).sepsis === false && computeSofa({ pf: 250, plt: 100, bil: 1, gcs: 15, cr: 1, basal: 0 }).sepsis === true && computeSofa({ pf: 250, plt: 100, bil: 1, gcs: 15, cr: 1, basal: 2 }).sepsis === false]''',
r'''["qSOFA: FR ≥ 22, PAS ≤ 100 y estado mental; 2 o más = riesgo", () => computeQsofa(22, 120, false).pts === 1 && computeQsofa(22, 100, false).riesgo === true && computeQsofa(21, 101, true).riesgo === false && computeQsofa(30, 90, true).pts === 3 && UCI_TOPICS.qsofa.fuente.indexOf("no") !== -1 && /no\*?\*? usar qSOFA|no usar qSOFA/.test(UCI_TOPICS.qsofa.fuente)]''',
r'''["APACHE II: todo normal a los 40 años = 0 y a los 70 años = 5", () => computeApache(APACHE_NORMAL).total === 0 && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 70 })).total === 5 && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 45 })).total === 2 && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 75 })).total === 6]''',
r'''["APACHE II: con FiO₂ 0.6 usa la A-aDO₂ (277.8 = 2 puntos); con 0.4 usa la PaO₂", () => { const a = computeApache(Object.assign({}, APACHE_NORMAL, { fio2: 0.6, pao2: 100 })), b = computeApache(Object.assign({}, APACHE_NORMAL, { fio2: 0.4, pao2: 100 })); return a.total === 2 && Math.abs(a.aado2 - 277.8) < 0.1 && a.parts.oxi === 2 && b.total === 0 && b.aado2 === null && computeApache(Object.assign({}, APACHE_NORMAL, { fio2: 0.4, pao2: 58 })).parts.oxi === 3; }]''',
r'''["APACHE II: bordes (38.5 °C = 1, 7.32 = 2, creatinina doble con LRA) y máximo 71", () => { const b = (x) => computeApache(Object.assign({}, APACHE_NORMAL, x)); const peor = { temp: 42, pam: 40, fc: 190, fr: 55, fio2: 1, pao2: 40, paco2: 30, ph: 7.8, na: 190, k: 8, cr: 4, hct: 70, wbc: 50, gcs: 3, edad: 80, cronica: 5, ira: true }; return b({ temp: 38.5 }).total === 1 && b({ temp: 38.4 }).total === 0 && b({ ph: 7.33 }).total === 0 && b({ ph: 7.32 }).total === 2 && b({ cr: 1.5 }).total === 2 && b({ cr: 4, ira: true }).total === 8 && b({ cr: 4 }).total === 4 && b(peor).total === 71; }]''',
r'''["APACHE II: sin todos los datos no calcula, y con menos de 16 años se bloquea", () => !computeApache({}).valid && computeApache(Object.assign({}, APACHE_NORMAL, { gcs: NaN })).faltan.indexOf("gcs") !== -1 && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 15 })).bloqueo === true && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 16 })).valid === true]''',
r'''["Glasgow: intubado = «O3 M5 T» sin sumar la verbal; no intubado suma", () => { const a = computeGcs(3, "T", 5), b = computeGcs(4, 4, 6); return a.texto === "O3 M5 T" && a.total === null && a.minimo === 9 && a.intubado === true && b.total === 14 && b.texto === "O4 V4 M6"; }]''',
r'''["RASS −4: CAM-ICU no valorable; con RASS −3 sí se valora", () => computeCam(-4, true, true, true).valorable === false && computeCam(-5, true, true, true).valorable === false && computeCam(-3, true, true, false).valorable === true]''',
r'''["CAM-ICU: positivo = 1 + 2 + (RASS ≠ 0 o pensamiento desorganizado); negativo si falta alguno", () => computeCam(1, true, true, false).positivo === true && computeCam(0, true, true, true).positivo === true && computeCam(0, true, true, false).positivo === false && computeCam(1, false, true, true).positivo === false && computeCam(1, true, false, true).positivo === false]''',
r'''["CPOT: 3 puntos = dolor; 2 no", () => computeCpot(1, 1, 1, 0).dolor === true && computeCpot(1, 1, 0, 0).dolor === false && computeCpot(2, 2, 2, 2).total === 8]''',
r'''["SDRA: P/F 80/0.5 = 160 (moderado, intubado con PEEP 8)", () => { const r = computeSdra({ pao2: 80, fio2: 0.5, peep: 8, modo: "vmi", img: true, orig: true, pb: 760 }); return Math.round(r.pf) === 160 && r.sev === "moderado" && r.cumple === true && r.berlin === "moderado"; }]''',
r'''["SDRA: S/F 94/0.5 = 188 (moderado); con SpO₂ 98 % la S/F no es válida", () => { const a = computeSdra({ spo2: 94, fio2: 0.5, peep: 8, modo: "vmi", img: true, orig: true }), b = computeSdra({ spo2: 98, fio2: 0.5, peep: 8, modo: "vmi", img: true, orig: true }); return Math.round(a.sf) === 188 && a.sev === "moderado" && b.sfOk === false && b.nivel === null && b.cumple === false; }]''',
r'''["SDRA: bordes de gravedad (P/F 300 leve, 200 moderado, 100 grave, 301 sin SDRA)", () => { const s = (p) => computeSdra({ pao2: p * 0.5, fio2: 0.5, peep: 5, modo: "vmi", img: true, orig: true, pb: 760 }).sev; return s(300) === "leve" && s(301) === null && s(201) === "leve" && s(200) === "moderado" && s(101) === "moderado" && s(100) === "grave"; }]''',
r'''["SDRA y altitud: Pb 610 corrige 160 a 128; con Pb 760 o 700 no se corrige", () => { const f = (pb) => computeSdra({ pao2: 80, fio2: 0.5, peep: 8, modo: "vmi", pb }); return Math.round(f(610).pfc) === 128 && f(610).corr === true && Math.round(f(610).pf) === 160 && f(760).corr === false && Math.round(f(760).pfc) === 160 && f(700).corr === false && f(673).corr === true; }]''',
r'''["SDRA no intubado: alto flujo con P/F 250 = sin graduación; otro soporte no aplica; sin imagen no cumple", () => { const a = computeSdra({ pao2: 125, fio2: 0.5, modo: "hfno", img: true, orig: true }), b = computeSdra({ pao2: 125, fio2: 0.5, modo: "ninguno", img: true, orig: true }), c = computeSdra({ pao2: 125, fio2: 0.5, peep: 8, modo: "vmi", img: false, orig: true }), d = computeSdra({ pao2: 125, fio2: 0.5, peep: 3, modo: "vmi", img: true, orig: true }); return a.cumple === true && a.sev === null && a.nivel === "leve" && b.cumple === false && b.aplica === false && c.cumple === false && d.cumple === false; }]''',
r'''["Prono ≥ 16 h: solo con P/F < 150, FiO₂ ≥ 0.6 y PEEP ≥ 5", () => { const p = (pao2, fio2, peep) => computeSdra({ pao2, fio2, peep, modo: "vmi", img: true, orig: true }).prono; return p(70, 0.8, 10) === true && p(70, 0.5, 10) === false && p(70, 0.8, 4) === false && p(100, 0.6, 8) === false && p(89, 0.6, 5) === true; }]''',
r'''["Peso predicho: hombre de 170 cm = 66.0 kg (VT 6 mL/kg = 396); mujer de 160 cm = 52.4 kg (314)", () => { const h = computeVent({ sexo: "M", talla: 170, mlkg: 6 }), m = computeVent({ sexo: "F", talla: 160, mlkg: 6 }); return rnd(h.pbw, 1) === 66 && Math.round(h.vtMeta) === 396 && rnd(m.pbw, 1) === 52.4 && Math.round(m.vtMeta) === 314 && Math.round(h.vtMin) === 264 && Math.round(h.vtMax) === 528; }]''',
r'''["Ventilación: ΔP 18 y Pplat 32 dan alerta; ΔP 15 y Pplat 30 no", () => { const a = computeVent({ sexo: "M", talla: 170, mlkg: 6, vt: 400, peep: 14, pplat: 32 }), b = computeVent({ sexo: "M", talla: 170, mlkg: 6, vt: 400, peep: 10, pplat: 28 }), c = computeVent({ sexo: "M", talla: 170, mlkg: 6, vt: 400, peep: 15, pplat: 30 }); return a.dp === 18 && a.alertas.length === 2 && b.dp === 18 && b.alertas.length === 1 && c.dp === 15 && c.alertas.length === 0 && Math.round(c.cdin) === 27; }]''',
r'''["Bombas (casos de Urg): noradrenalina 0.1 mcg/kg/min, 70 kg, 32 mcg/mL = 13.13 mL/h y a la inversa", () => { const a = calcInfusion("norad", "dose", 70, 0.1, 8, 250), b = calcInfusion("norad", "ml", 70, 13.125, 8, 250); return a.mlh === 13.13 && a.conc === 32 && Math.abs(b.dose - 0.1) < 0.0005; }]''',
r'''["Bombas (casos de Urg): vasopresina 0.03 U/min = 9 mL/h; dobutamina 5 = 21; propofol 25 = 10.5", () => calcInfusion("vaso", "dose", 70, 0.03, 20, 100).mlh === 9 && calcInfusion("vaso", "dose", 120, 0.03, 20, 100).mlh === 9 && calcInfusion("dobu", "dose", 70, 5, 250, 250).mlh === 21 && calcInfusion("propo", "dose", 70, 25, 1000, 100).mlh === 10.5]''',
r'''["Bombas: midazolam 0.05 mg/kg/h = 3.5 mL/h; fentanilo 1 mcg/kg/h = 7; dexmedetomidina 0.5 = 8.75", () => calcInfusion("midaz", "dose", 70, 0.05, 50, 50).mlh === 3.5 && calcInfusion("fenta", "dose", 70, 1, 500, 50).mlh === 7 && calcInfusion("dexme", "dose", 70, 0.5, 200, 50).mlh === 8.75 && Math.abs(calcInfusion("dexme", "ml", 70, 8.75, 200, 50).dose - 0.5) < 0.0005]''',
r'''["Bombas: unidades visibles, mg frente a mcg (4 mg/250 mL = 16 mcg/mL; 250 mg/250 mL = 1,000 mcg/mL; 50 mg/50 mL = 1 mg/mL)", () => calcInfusion("norad", "dose", 70, 0.1, 4, 250).conc === 16 && calcInfusion("norad", "dose", 70, 0.1, 4, 250).mlh === 26.25 && calcInfusion("dobu", "dose", 70, 5, 250, 250).conc === 1000 && calcInfusion("midaz", "dose", 70, 0.05, 50, 50).conc === 1 && calcInfusion("fenta", "dose", 70, 1, 500, 50).conc === 10 && calcInfusion("vaso", "dose", 70, 0.03, 20, 100).absUnit === "U/min" && calcInfusion("norad", "dose", 70, 0.1, 8, 250).absUnit === "mcg/min" && calcInfusion("norad", "dose", 70, 0.1, 8, 250).abs === 7]''',
r'''["Presets y rangos iguales a los de Urg Assist (se leen del código de Urg)", () => {
            if (location.protocol !== "http:" && location.protocol !== "https:") return true;
            const x = new XMLHttpRequest(); x.open("GET", "../urg/index.html", false); x.send();
            if (x.status !== 200) return false;
            const re = /(\w+):\s*\{ name: "[^"]*",\s*unit: "([^"]*)",\s*amtUnit: "([^"]*)",\s*stdAmt: ([\d.]+),\s*stdVol: ([\d.]+),\s*min: ([\d.]+),\s*max: ([\d.]+)/g, U = {};
            let m; while ((m = re.exec(x.responseText))) U[m[1]] = { unit: m[2], amt: m[3], a: Number(m[4]), v: Number(m[5]), min: Number(m[6]), max: Number(m[7]) };
            return Object.keys(UCI_INFUSIONES).filter((k) => UCI_INFUSIONES[k].urg).every((k) => { const d = UCI_INFUSIONES[k], u = U[d.urg]; return !!u && u.unit === d.unit && u.amt === d.amtUnit && u.a === d.presets[0][0] && u.v === d.presets[0][1] && u.max === d.max && (k === "norad" ? true : u.min === d.min); }) && U.norepi.max === 1.0 && UCI_INFUSIONES.norad.min === 0.01;
          }]''',
r'''["Noradrenalina: aviso en 0.25 (vasopresina e hidrocortisona), en 0.5 (dosis alta) y en > 1.0; 0.1 sin aviso", () => { const t = (d) => infWarns("norad", d).map((w) => w.txt).join("|"); return t(0.1) === "" && t(0.3).indexOf("vasopresina") !== -1 && t(0.3).indexOf("hidrocortisona") !== -1 && infWarns("norad", 0.25).length === 1 && t(0.6).indexOf("Dosis alta") !== -1 && t(1.2).indexOf("Fuera de rango") !== -1 && t(0.005).indexOf("Por debajo") !== -1; }]''',
r'''["Propofol 70 mcg/kg/min avisa síndrome por infusión (> 4 mg/kg/h = 66.7); 50 y 66 no; dexmedetomidina > 0.7 avisa", () => infWarns("propo", 70).some((w) => w.cls === "danger" && w.txt.indexOf("síndrome por infusión de propofol") !== -1) && infWarns("propo", 50).length === 0 && infWarns("propo", 66).every((w) => w.txt.indexOf("síndrome") === -1) && infWarns("dexme", 0.8).length === 1 && infWarns("dexme", 0.5).length === 0 && UCI_INFUSIONES.dexme.nota.indexOf("Sin bolo") !== -1]''',
r'''["Diluciones editables: se guardan en ra_v1_uci_diluciones, se leen y se restablecen", () => {
            const k = KA("diluciones"), old = localStorage.getItem(k), sv = dilu;
            try {
              dilu = {}; localStorage.removeItem(k);
              const a = getDil("norad"), ok1 = saveDilucion("norad", 4, 250), ok2 = saveDilucion("norad", 0, 250), raw = JSON.parse(localStorage.getItem(k));
              dilu = {}; loadDiluciones();
              return k === "ra_v1_uci_diluciones" && a[0] === 8 && a[1] === 250 && ok1 === true && ok2 === false && raw.norad[0] === 4 && getDil("norad")[0] === 4 && getDil("vaso")[0] === 20;
            } finally { if (old === null) localStorage.removeItem(k); else localStorage.setItem(k, old); dilu = sv; }
          }]''',
r'''["Copiar a la nota: la infusión lleva dilución, dosis, peso y mL/h", () => { const r = calcInfusion("norad", "dose", 70, 0.1, 8, 250), t = infNoteText("norad", "dose", r, 70, 8, 250); return t.indexOf("noradrenalina") !== -1 && t.indexOf("8 mg/250 mL = 32 mcg/mL") !== -1 && t.indexOf("0.1 mcg/kg/min con 70 kg = 13.13 mL/h") !== -1; }]''',
r'''["Sepsis: 30 mL/kg × 70 kg = 2,100 mL solo con hipotensión o lactato ≥ 4", () => computeSepsis({ peso: 70, hipo: true, lac: 2 }).bolo === 2100 && computeSepsis({ peso: 70, hipo: false, lac: 4 }).bolo === 2100 && computeSepsis({ peso: 70, hipo: false, lac: 3.9 }).bolo === null && computeSepsis({ peso: 70, lac: 2.5 }).lacRepetir === true && computeSepsis({ peso: 70, lac: 2 }).lacRepetir === false]''',
r'''["Sepsis: hidrocortisona solo con noradrenalina ≥ 0.25 por ≥ 4 h; vasopresina entre 0.25 y 0.5; antibiótico ≤ 1 h con choque o ≤ 3 h", () => computeSepsis({ peso: 70, ne: 0.25, neh: 4 }).hidro === true && computeSepsis({ peso: 70, ne: 0.24, neh: 6 }).hidro === false && computeSepsis({ peso: 70, ne: 0.3, neh: 3 }).hidro === false && computeSepsis({ peso: 70, ne: 0.3 }).vaso === true && computeSepsis({ peso: 70, ne: 0.6 }).vaso === false && computeSepsis({ peso: 70, choque: true }).abxMin === 60 && computeSepsis({ peso: 70 }).abxMin === 180]''',
r'''["Sepsis: el cronómetro de la hora cero marca h:min", () => elapsedTxt(0, 65 * 60000) === "1 h 05 min" && elapsedTxt(0, 0) === "0 h 00 min" && elapsedTxt(5 * 60000, 0) === "0 h 00 min"]''',
r'''["Gasometría: mismos casos de las pruebas de MI (AG 22, AG corregido 21, Winter, Δ/Δ)", () => computeGaso(7.24, 26, 12, 138, 104, 4.0, 4.0, "agudo").ag === 22 && computeGaso(7.30, 30, 14, 138, 108, 2.0, 1.0, "agudo").agCorr === 21 && computeGaso(7.25, 26, 12, 138, 104, 4.0, 1.0, "agudo").compDetail.includes("adecuada") && computeGaso(7.24, 26, 10, 138, 110, 4.0, 1.0, "agudo").dd < 1 && computeGaso(7.34, 34, 20, 140, 94, 4.0, 1.0, "agudo").dd > 2 && computeGaso(7.40, 40, 24, 140, 104, 4.0, 1.0, "agudo").cls === "ok"]''',
r'''["Sodio: mismos casos de MI (Adrogué con NaCl 3 %, agua libre con Na 160 = 6.0 L, Katz)", () => Math.abs(computeSodio(120, 100, 28, 70, 0.6, 513).deltaPerL - (393 / 43)) < 0.05 && Math.abs(computeSodio(160, 100, 28, 70, 0.6, 0).aguaDef - 6.0) < 0.05 && Math.abs(computeSodio(130, 300, 28, 70, 0.6, 154).naCorr - 133.2) < 0.05]''',
r'''["Potasio: hiperkalemia grave (calcio 1 g en 3–5 min); hipokalemia solo con la regla periférica y central POR PRECISAR", () => { const a = computeK(6.8, false, NaN).lines.join(" "), b = computeK(2.2, false, NaN).lines.join(" "); return computeK(6.8, false).cls === "danger" && a.indexOf("Gluconato de calcio 10 % 1 g") !== -1 && a.indexOf("3–5 min") !== -1 && computeK(5.6, true).cls === "danger" && computeK(5.6, false).cls === "warn" && b.indexOf("≤ 10 mEq/h") !== -1 && b.indexOf("≤ 40 mEq/L") !== -1 && b.indexOf("POR PRECISAR") !== -1 && b.indexOf("20–40 mEq/h") === -1 && b.indexOf("20 mEq/h") === -1 && computeK(4.2, false, 1.2).cls === "warn"; }]''',
r'''["Nutrición: 70 kg = 1,750 kcal y 84–140 g de proteína; propofol 10 mL/h descuenta 264 kcal", () => { const r = computeNutri({ peso: 70, talla: 170, sexo: "M", propMlH: 10, dexG: 0, fase: 2 }); return r.kMin === 1750 && r.kMax === 1750 && r.pMin === 84 && r.pMax === 140 && r.propKcal === 264 && r.netoMin === 1486 && computeNutri({ peso: 70, talla: 170, sexo: "M", fase: 1 }).netoMin === 1225 && computeNutri({ peso: 70, talla: 170, sexo: "M", dexG: 100, fase: 2 }).dexKcal === 340; }]''',
r'''["Nutrición con obesidad (ASPEN): IMC 35 = 11–14 kcal/kg reales y proteína 2.0 g/kg ideal; IMC > 50 = 22–25 kcal/kg ideal; proteína 2.5 con IMC ≥ 40", () => { const a = computeNutri({ peso: 105, talla: 173, sexo: "M", fase: 2 }), b = computeNutri({ peso: 190, talla: 170, sexo: "M", fase: 2 }), c = computeNutri({ peso: 125, talla: 175, sexo: "M", fase: 2 }); return a.obeso && a.kMin === 1155 && a.kMax === 1470 && a.pMin === Math.round(2.0 * pesoPredicho("M", 173)) && b.kMin === Math.round(22 * pesoPredicho("M", 170)) && b.kMax === Math.round(25 * pesoPredicho("M", 170)) && c.pMin === Math.round(2.5 * pesoPredicho("M", 175)) && !computeNutri({ peso: 70, talla: 170, sexo: "M" }).obeso; }]''',
r'''["Población: menos de 16 años se bloquea (renal, APACHE, ficha); 16 años pasa", () => edadBloquea(15.9) === true && edadBloquea(16) === false && edadBloquea(NaN) === false && !computeRenal(15, 60, 160, 0.8, "M").valid && /Pedi Assist/.test(computeRenal(15, 60, 160, 0.8, "M").msg) && computeRenal(40, 70, 170, 0.9, "M").valid && UCI_MIN_EDAD === 16 && $("sp-res").closest(".tab-panel").querySelector(".edad-aviso").textContent.indexOf("Pedi Assist") !== -1]''',
r'''["Sin Recetario: no existe raSendToRecetario y nunca se escribe la bandeja de recetas", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), ses = "session" + "Storage", inbox = "ra_v1_receta" + "_inbox";
            return typeof raSendToRecetario === "undefined" && typeof raBuildBorrador === "undefined" && sessionStorage.getItem(inbox) === null && src.indexOf(ses + ".setItem") === -1 && src.indexOf(inbox) === -1 && !document.getElementById("btn-receta-recetario") && !document.getElementById("tab-rx");
          }]''',
r'''["Privacidad: perfil «mg» (sin el perfil heredado de ORL) y mismo resultado que el núcleo", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), viejo = "orl" + "-legacy", n = "Elabora: Dr. X\nIdentificación: 62a M | EXP998877\nPEEP 10", t = "CURP GAML010426HGTXYZ01";
            return src.split(viejo).length === 1 && stripForAi(n, "EXP998877") === RACore.pii.stripForAi(n, "EXP998877", { profile: "mg" }) && detectPii(t).join() === RACore.pii.detect(t, "mg").join();
          }]''',
r'''["IA: «PEEP 10, Pplat 28, NE 0.12 mcg/kg/min, RASS −2, Glasgow 10T, Kirby 160, Winter» llega intacto al puente", () => {
            const realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const t = "PEEP 10, Pplat 28, NE 0.12 mcg/kg/min, RASS -2, Glasgow 10T, Kirby 160, Winter";
              const r = aiPrepare([t]);
              callAiBridge({ prompt: t }).catch(() => {});
              return !!r && r.ok === true && r.text[0] === t && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(t) !== -1 && bodies[0].indexOf('"specialty":"medicina_critica"') !== -1;
            } finally { window.fetch = realFetch; kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); }); }
          }]''',
r'''["Cama y expediente no salen: la entrega lleva solo iniciales y el folio se redacta antes de ir a la IA", () => {
            const sF = fichas, sA = activeFichaId, mod = $("modal-entrega"), had = mod.classList.contains("open"), prev = $("entrega-output").textContent;
            try {
              fichas = [{ id: "t-cama", nombre: "Juan Pérez López", folio: "CAMA 12", edad: 62, sexo: "M", dx: "Choque séptico" }]; activeFichaId = "t-cama";
              $("btn-open-entrega").click();
              const o = $("entrega-output").textContent, r = aiPrepare(["Paciente en CAMA 12, TA 100/60"]);
              return o.indexOf("JPL") !== -1 && o.indexOf("62a") !== -1 && o.toLowerCase().indexOf("cama") === -1 && !!r && r.text[0].indexOf("CAMA 12") === -1;
            } finally { fichas = sF; activeFichaId = sA; mod.classList.toggle("open", had); $("entrega-output").textContent = prev; }
          }]''',
r'''["Nota por sistemas: 8 sistemas y glosario de UCI (SDRA, PEEP, RASS, CAM-ICU, PAM, CVC, TRR)", () => { const t = notaPorSistemas(); return UCI_SISTEMAS.length === 8 && ["NEUROLÓGICO", "HEMODINÁMICO", "VENTILATORIO", "RENAL-METABÓLICO", "INFECCIOSO", "HEMATOLÓGICO", "NUTRICIONAL", "DISPOSITIVOS"].every((s) => t.indexOf(s + ":") !== -1) && ["SDRA", "PEEP", "RASS", "CAM-ICU", "PAM", "CVC", "TRR", "VMI", "Pplat"].every((a) => UCI_GLOSSARY.some((g) => g[0] === a)) && expandGlossary("Px con SDRA en VMI").indexOf("síndrome de dificultad respiratoria aguda") !== -1; }]''',
r'''["Cada tema muestra su fuente visible con guía y año (o POR PRECISAR)", () => {
            const ks = Object.keys(UCI_TOPICS);
            const okTxt = ks.every((k) => /(19|20)\d\d/.test(UCI_TOPICS[k].fuente) && UCI_TOPICS[k].fuente.length > 60);
            const okDom = Array.from(document.querySelectorAll(".fuente-uci")).every((el) => el.textContent.indexOf("Fuente") === 0 && !!UCI_TOPICS[el.dataset.topic] && el.textContent.length > 60);
            const okPanel = ks.every((k) => !!document.querySelector('.fuente-uci[data-topic="' + k + '"]'));
            return okTxt && okDom && okPanel && ks.length === 15 && UCI_TOPICS.sofa.fuente.indexOf("1996") !== -1 && UCI_TOPICS.sdra.fuente.indexOf("2024") !== -1 && UCI_TOPICS.apache.fuente.indexOf("1985") !== -1 && UCI_TOPICS.sepsis.fuente.indexOf("Sin esquemas") !== -1;
          }]''',
r'''["Navegación: 5 pestañas (Inicio, Urgencias, Infusiones, Notas, Más) y sin pestaña de recetas", () => Array.from(document.querySelectorAll(".nav-btn")).map((b) => b.dataset.tab).join() === "tab-calc,tab-urg,tab-inf,tab-notas,tab-more" && !!document.querySelector('.nav-btn[data-tab="tab-inf"] use[href="#i-droplets"]' ) && !!document.getElementById("i-droplets") && document.querySelectorAll("#quick-strip .quick-chip").length === 9]''',
r'''["Respaldo cifrado: la dilución propia ra_v1_uci_diluciones entra al respaldo de esta app y no pisa a otras", () => raIsOwn("ra_v1_uci_diluciones") && raBackupTarget("ra_v1_uci_diluciones", APP_META.id) === "ra_v1_uci_diluciones" && raBackupTarget("ra_v1_mg_fichas", APP_META.id) === null]''',
]

all_tests = inherited + NEW
N = len(all_tests)
assert N >= 50, N
TESTS_JS = "        const tests = [\n" + ",\n".join("          " + t.strip() for t in all_tests) + "\n"
tail = cut(ORL, "        let ok = 0; const fails = [];", "      // Registro PWA Service Worker")
pwa = cut(ORL, "      // Registro PWA Service Worker", "      /* ---------- Bootstrap inicial ---------- */")


BOOT = r'''      /* ---------- Bootstrap inicial ---------- */
      renderFuentes();
      raMigrateLegacy();
      updateGreeting();
      applyTheme(document.documentElement.dataset.initTheme !== "light");
      loadModules();
      loadDiluciones();
      loadFichas();
      loadHistory();
      loadRol();
      renderInfSelect();
      loadDilInputs();
      calcAll();
      const fInit = getActiveFicha();
      if (fInit) syncFichaToApp(fInit);
      tickSepsis();
      setInterval(tickSepsis, 20000);
    })();
  </script>
</body>
</html>
'''

html = (head + sprite + header + QUICK + main_open + tab1_top + TILES1 + P_SOFA + P_QS + P_AP + P_GCS + P_RASS + P_CPOT + renal_html + TAB1_END +
        TAB2 + TAB3 + tab4 + TAB5_A + mi_gn + P_K + P_NU + TAB5_B + more_tail + "    </section>\n\n" + footer + NAV + modals + script_head +
        JS_CALC + notes_js + fichas_js + JUMPS + settings_js + "      // {N} pruebas determinísticas reales\n" +
        '      $("btn-run-selftest").addEventListener("click", () => {\n' + TESTS_JS + "        ];\n" + tail + pwa + BOOT)
html = html.replace("{N}", str(N))

for bad in ["ORL Assist", "otorrino", "ORL_", "rxState", "ra_v1_orl", "Vision" + "Run"]:
    assert bad not in html, f"uci v1.0: quedó {bad!r}"
(OUT / "index.html").write_text(html, encoding="utf-8")

# ====================================================================== 10. sw.js, manifest, icono
SW = (root / "apps" / "orl" / "sw.js").read_text(encoding="utf-8")
SW = rep(SW, "Service Worker Offline-First para ORL Assist v1.5", "Service Worker Offline-First para UCI Assist v1.0")
SW = rep(SW, 'const CACHE_NAME = "orl-assist-v1.5";', 'const CACHE_NAME = "uci-assist-v1.0";')
SW = rep(SW, 'k.startsWith("orl-assist-")', 'k.startsWith("uci-assist-")')
SW = rep(SW, "ORL Assist sin conexión.", "UCI Assist sin conexión.")
(OUT / "sw.js").write_text(SW, encoding="utf-8")
(OUT / "manifest.json").write_text('''{
  "name": "UCI Assist — Medicina Crítica",
  "short_name": "UCI Assist",
  "description": "Asistente clínico offline para Medicina Crítica del adulto: SOFA, APACHE II, RASS y CAM-ICU, SDRA y ventilación protectora, sepsis en la primera hora, bombas de infusión en mL/h, gasometría, sodio, potasio y nutrición; notas por sistemas NOM-004, rol de guardias y respaldo cifrado.",
  "start_url": "./",
  "scope": "./",
  "display": "standalone",
  "orientation": "portrait",
  "background_color": "#0b0b0c",
  "theme_color": "#0b0b0c",
  "lang": "es-MX",
  "icons": [
    {
      "src": "./icon.svg",
      "sizes": "any",
      "type": "image/svg+xml",
      "purpose": "any maskable"
    }
  ]
}
''', encoding="utf-8")
(OUT / "icon.svg").write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.35" y2="1">
      <stop offset="0" stop-color="#27231c"/>
      <stop offset="0.55" stop-color="#141311"/>
      <stop offset="1" stop-color="#0b0b0c"/>
    </linearGradient>
    <radialGradient id="gl" cx="0.5" cy="0.36" r="0.62">
      <stop offset="0" stop-color="#d6a540" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#d6a540" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="au" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#f0cf80"/>
      <stop offset="1" stop-color="#b98a2e"/>
    </linearGradient>
  </defs>
  <rect width="512" height="512" rx="112" fill="url(#bg)"/>
  <rect width="512" height="512" rx="112" fill="url(#gl)"/>
  <g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">
    <path d="M96 288h92l36-104 64 208 44-136h84"/>
  </g>
  <circle cx="396" cy="256" r="22" fill="url(#au)"/>
  <path d="M120 120h272" fill="none" stroke="url(#au)" stroke-width="18" stroke-linecap="round"/>
</svg>
''', encoding="utf-8")
print(f"UCI Assist v1.0 generada en {OUT}: {N} pruebas, index.html {len(html)} bytes")
