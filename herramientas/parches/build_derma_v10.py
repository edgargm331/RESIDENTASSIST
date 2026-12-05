#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Derma Assist v1.0: genera apps/derma/ a partir de apps/orl/ (ORL Assist v1.5, plantilla A, estilo «Suave»).
Conserva la infraestructura de ORL (APP_META, K()/KA(), helpers ra*, encabezado y barra Base44, hojas modales,
fichas, historial con hist_ttl, rol, respaldo cifrado, aiGuard ra-estricto con vista previa, Vision IA con recorte,
emisor al Recetario, autodiagnostico) y sustituye el contenido clinico por el de Dermatologia.
Los fragmentos JS grandes viven en herramientas/parches/derma_v10/ (calc.js, rx.js, tests_new.js).
Cada corte y cada reemplazo afirma su conteo (falla si ORL cambia).
Uso: build_derma_v10.py [repo residentassist]
"""
import json, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
FR = root / "herramientas" / "parches" / "derma_v10"
SRC = (root / "apps" / "orl" / "index.html").read_text(encoding="utf-8")
SW_SRC = (root / "apps" / "orl" / "sw.js").read_text(encoding="utf-8")
ICON_SRC = (root / "apps" / "orl" / "icon.svg").read_text(encoding="utf-8")
OUT = root / "apps" / "derma"
OUT.mkdir(parents=True, exist_ok=True)

# La base debe ser ORL v1.5 (falla si ORL cambia)
assert 'specialty: "otorrinolaringologia", version: "1.5"' in SRC, "derma v1.0: ORL ya no es v1.5"
assert 'const CACHE_NAME = "orl-assist-v1.5";' in SW_SRC


def one(s, marker):
    c = s.count(marker)
    assert c == 1, f"derma v1.0: marcador esperado 1 vez y hay {c}: {marker[:80]!r}"
    return s.index(marker)


def cut(s, a, b):
    """Texto de s desde el marcador a (incluido) hasta el marcador b (excluido)."""
    i = one(s, a)
    j = s.index(b, i)
    assert s.count(b, i) >= 1 and j > i, f"derma v1.0: marcador final no esta despues: {b[:60]!r}"
    return s[i:j]


def rep(s, old, new, count=1):
    c = s.count(old)
    assert c == count, f"derma v1.0: se esperaban {count} y hay {c}: {old[:90]!r}"
    return s.replace(old, new)


def swap(s, a, b, new):
    """Reemplaza el tramo [a, b) de s por new (a y b marcadores unicos de la zona)."""
    old = cut(s, a, b)
    return s.replace(old, new, 1)


# =====================================================================================
# HELPERS DE HTML
# =====================================================================================
def ic(n, gold=False):
    return f'<svg class="ic{" gold" if gold else ""}"><use href="#i-{n}"/></svg>'


def sel(id_, label, opts, cls="", extra=""):
    o = "".join(f'<option value="{v}">{t}</option>' for v, t in opts)
    return f'<label class="field">{label}<span class="select-wrap"><select id="{id_}"{(" class=" + chr(34) + cls + chr(34)) if cls else ""}{extra}>{o}</select>{ic("chevron")}</span></label>'


def num(id_, label, ph="", step="1", mn="", mx="", cls=""):
    a = (f' min="{mn}"' if mn != "" else "") + (f' max="{mx}"' if mx != "" else "")
    return f'<label class="field">{label}<input type="number" id="{id_}"{(" class=" + chr(34) + cls + chr(34)) if cls else ""} inputmode="decimal" step="{step}"{a} placeholder="{ph}" /></label>'


def chk(cls, flag, text, danger=False, id_=None, checked=False):
    i = f' id="{id_}"' if id_ else ""
    c = f' class="{cls}"' if cls else ""
    f = f' data-flag="{flag}"' if flag else ""
    return f'<label class="check-pill{" danger-pill" if danger else ""}"><input type="checkbox"{i}{c}{f}{" checked" if checked else ""} /> {text}</label>'


def checks(*items):
    return '<div class="checks">' + "".join(items) + "</div>"


def tile(key, icon, valid, title, sub, active=False, mod=""):
    return (f'<button type="button" class="tile{" active" if active else ""}" data-calc="{key}" data-mod="{mod or key}">'
            f'<div class="tile-top"><span class="tile-ico">{ic(icon)}</span><span class="tile-val" id="{valid}">--</span></div>'
            f'<span class="tile-title">{title}</span><span class="tile-sub">{sub}</span></button>')


def panel(key, icon, title, badge_id, body, note_btn, topic, active=False, help_="", extra_btns="", res_id=None):
    res = res_id or (key + "-res")
    h = f'<p class="cfg-help">{help_}</p>' if help_ else ""
    btns = f'<button type="button" class="btn btn-secondary btn-lg" id="{note_btn}">{ic("clip")}Copiar a Nota</button>'
    duo = f'<div class="btn-duo">{extra_btns}{btns}</div>' if extra_btns else f'<div class="btn-stack">{btns}</div>'
    return (f'\n        <div id="calc-{key}" class="calc-panel{" active" if active else ""}">\n          <div class="card">\n'
            f'            <div class="card-head"><h3>{ic(icon, True)}{title}</h3><span class="badge" id="{badge_id}">--</span></div>\n'
            f'            {h}\n            {body}\n            <div id="{res}" class="alert"></div>\n            {duo}\n'
            f'            <div class="alert info fuente-derma" data-topic="{topic}"></div>\n          </div>\n        </div>\n')


def btn_p(id_, icon, text):
    return f'<button type="button" class="btn btn-primary btn-lg" id="{id_}">{ic(icon)}{text}</button>'


def grid2(*items):
    return '<div class="grid-2">' + "".join(items) + "</div>"


def inset(*items):
    return '<div class="inset">' + "".join(items) + "</div>"


SEL04 = [(str(i), str(i)) for i in range(5)]
SEL03 = [(str(i), str(i)) for i in range(4)]
SEL06 = [(str(i), str(i)) for i in range(7)]
YN = [("desc", "Desconocido / no se hizo"), ("si", "Sí"), ("no", "No")]

# =====================================================================================
# 1. CABEZA, SPRITE, ENCABEZADO, ATAJOS
# =====================================================================================
s = SRC
s = rep(s, '<meta name="apple-mobile-web-app-title" content="ORL Assist" />', '<meta name="apple-mobile-web-app-title" content="Derma Assist" />')
s = rep(s, "<title>ORL Assist — Otorrinolaringología &amp; Urgencias</title>", "<title>Derma Assist — Dermatología &amp; Urgencias</title>")
s = rep(s, 'ORL Assist v1.5 · Tema "Base44"', 'Derma Assist v1.0 · Tema "Base44"')
s = rep(s, 'id="orlBg"', 'id="dermaBg"')
s = rep(s, "url(#orlBg)", "url(#dermaBg)")
s = rep(s, 'id="orlAu"', 'id="dermaAu"')

BRAND = ('<symbol id="i-brand" viewBox="0 0 512 512"><g stroke="none"><rect width="512" height="512" rx="112" fill="url(#dermaBg)"/></g>'
         '<g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M112 196c48-34 96-34 144 0s96 34 144 0"/><path d="M112 276c48-34 96-34 144 0s96 34 144 0"/><path d="M112 356c48-34 96-34 144 0s96 34 144 0"/></g>'
         '<circle cx="256" cy="116" r="26" fill="url(#dermaAu)"/></symbol>')
s = swap(s, '<symbol id="i-brand"', '    <symbol id="i-calc"', "    " + BRAND + "\n")

s = rep(s, 'id="header-greeting">Buenos días · ORL</span>', 'id="header-greeting">Buenos días · Derma</span>')
s = rep(s, '<h1>ORL Assist <span class="spec-pill">ORL · v1.5</span></h1>', '<h1>Derma Assist <span class="spec-pill">v1.0</span></h1>')

QUICK = ('  <div id="quick-strip" class="no-print" data-mod="quick-strip" role="toolbar" aria-label="Atajos clínicos">\n' +
         "".join(f'    <button type="button" class="quick-chip" data-qact="{a}">{ic(i)}{t}</button>\n' for a, i, t in [
             ("calc-scorten", "alert", "SCORTEN"), ("calc-regiscar", "shield", "RegiSCAR"), ("calc-ctop", "droplets", "Corticoide tópico"),
             ("calc-ftu", "calc", "FTU"), ("urg-urt", "siren", "Urticaria"), ("rx-cel", "pill", "Celulitis"),
             ("rx-esc", "pill", "Escabiosis"), ("nota-ce", "file", "Nota")]) + "  </div>\n\n")
s = swap(s, '  <div id="quick-strip"', "  <main>", QUICK)

# =====================================================================================
# 2. TAB 1: INICIO (escalas y calculadoras)
# =====================================================================================
s = rep(s, "TAB 1: INICIO & CALCULADORAS DE CONSULTA (3)", "TAB 1: INICIO & ESCALAS Y CALCULADORAS (9)")
s = rep(s, "Buscar escala, tema, dosis o nota (ej. HINTS, epistaxis, Bell)...", "Buscar escala, tema, dosis o nota (ej. SCORTEN, PASI, FTU)...")
s = rep(s, "Consulta externa, urgencias ORL, interconsulta o referencia con auditoría local y pulido IA opcional.", "Consulta externa, urgencias dermatológicas, interconsulta o referencia con auditoría local y pulido IA opcional.")
s = rep(s, "<h2>Escalas de consulta (3)</h2>", "<h2>Escalas y calculadoras (9)</h2>")

renal_html = cut(s, "        <!-- 3. FUNCIÓN RENAL (ajuste de dosis; ADULTO + SCHWARTZ PEDIÁTRICO) -->",
                 "      </div>\n    </section>\n\n    <!-- =========================================================\n         TAB 2: URGENCIAS ORL (4 TEMAS)")
renal_html = rep(renal_html, "<!-- 3. FUNCIÓN RENAL", "<!-- 9. FUNCIÓN RENAL")

tiles1 = "".join([
    tile("scorten", "alert", "tile-sco-val", "SCORTEN", "SJS / NET", True),
    tile("regiscar", "shield", "tile-reg-val", "RegiSCAR", "DRESS"),
    tile("sct", "user", "tile-sct-val", "% de SCT", "Palma · regla de 9"),
    tile("pasi", "activity", "tile-pasi-val", "PASI", "Psoriasis"),
    tile("scorad", "heart", "tile-sd-val", "SCORAD", "Dermatitis atópica"),
    tile("easi", "clipboard" if False else "clip", "tile-easi-val", "EASI", "Dermatitis atópica"),
    tile("abcde", "search", "tile-abc-val", "ABCDE", "Lesión pigmentada"),
    tile("ctop", "droplets", "tile-ct-val", "Corticoide + FTU", "Zona y potencia"),
    tile("renal", "activity", "tile-ren-val", "Función Renal", "CG · CKD-EPI · Schwartz"),
])

p_scorten = panel("scorten", "alert", "SCORTEN y clasificación SJS/NET", "sco-badge",
    inset(grid2(num("sco-edad", "Edad (años)", "45", "1", "0", "110", "sco-in"), num("sco-fc", "FC (lpm)", "100", "1", "20", "250", "sco-in"),
                num("sco-desp", "% SCT desprendida", "15", "1", "0", "100", "sco-in"), num("sco-glu", "Glucosa (mg/dL)", "120", "1", "20", "1500", "sco-in"),
                num("sco-hco3", "HCO₃ (mEq/L)", "22", "1", "2", "50", "sco-in")),
          grid2(num("sco-n", "BUN o urea", "20", "1", "1", "500", "sco-in"), sel("sco-nunit", "Unidad", [("bun", "BUN (mg/dL)"), ("urea", "Urea (mg/dL)")], "sco-in")),
          checks(chk("", "", "Cáncer o neoplasia activa", False, "sco-cancer").replace('id="sco-cancer"', 'id="sco-cancer" class="sco-in"'))),
    "btn-sco-note", "scorten", True,
    "7 criterios de 1 punto: edad ≥ 40, cáncer, FC ≥ 120, desprendimiento &gt; 10 % de SCT, urea (BUN &gt; 28 o urea &gt; 60 mg/dL), glucosa &gt; 252 mg/dL y HCO₃ &lt; 20. Calcula en las primeras 24 h y el día 3.", res_id="sco-res")
p_regiscar = panel("regiscar", "shield", "RegiSCAR (DRESS)", "reg-badge",
    inset(checks(chk("reg-in", "", "Fiebre ≥ 38.5 °C", False, "reg-fiebre"), chk("reg-in", "", "Ganglios en ≥ 2 sitios (&gt; 1 cm)", False, "reg-gang"),
                 chk("reg-in", "", "Linfocitos atípicos", False, "reg-atip"), chk("reg-in", "", "Exantema &gt; 50 % de la SCT", False, "reg-ext")),
          num("reg-eos", "Eosinófilos (células/µL)", "1500", "10", "0", "20000", "reg-in"),
          grid2(sel("reg-rash", "Exantema sugestivo de DRESS (≥ 2: edema, infiltración, púrpura, descamación)", YN, "reg-in"), sel("reg-bx", "Biopsia sugestiva", YN, "reg-in")),
          '<div class="mini-label">Órganos afectados (cada uno suma al conteo)</div>',
          checks(*[chk("reg-in reg-org", "", t) for t in ["Hígado", "Riñón", "Músculo o corazón", "Páncreas", "Otro órgano"]]),
          checks(chk("reg-in", "", "Resolución en ≥ 15 días", False, "reg-res"), chk("reg-in", "", "Otras causas excluidas (≥ 3 estudios negativos)", False, "reg-excl"))),
    "btn-reg-note", "regiscar", False, "Puntaje de −4 a 9. Suspende el fármaco sospechoso y no pospongas la valoración.", res_id="reg-res-out")
SCT_REGS = [("cabeza", "Cabeza y cuello (9 %)"), ("brazo_der", "Brazo derecho (9 %)"), ("brazo_izq", "Brazo izquierdo (9 %)"), ("tronco_ant", "Tronco anterior (18 %)"),
            ("tronco_post", "Tronco posterior (18 %)"), ("pierna_der", "Pierna derecha (18 %)"), ("pierna_izq", "Pierna izquierda (18 %)"), ("genitales", "Genitales (1 %)")]
FRAC = [("0", "0 %"), ("25", "25 %"), ("50", "50 %"), ("75", "75 %"), ("100", "100 %")]
p_sct = panel("sct", "user", "% de superficie corporal (SCT)", "sct-badge",
    inset(num("sct-palmas", "Palmas del paciente (con dedos) afectadas", "5", "0.5", "0", "100", "sct-in"),
          '<div class="mini-label">Regla de los 9 (adulto): fracción afectada de cada región</div>',
          grid2(*[sel("sct-" + k, t, FRAC, "sct-in sct-reg", f' data-reg="{k}"') for k, t in SCT_REGS])),
    "btn-sct-note", "sct", False, "La palma del paciente con los dedos ≈ 1 % de su SCT. Tablas pediátricas (Lund-Browder): v1.1.",
    extra_btns=btn_p("btn-sct-to-sco", "arrow", "Enviar a SCORTEN"))
PAS = [("h", "Cabeza (× 0.1)"), ("a", "Brazos (× 0.2)"), ("t", "Tronco (× 0.3)"), ("l", "Piernas (× 0.4)")]
p_pasi = panel("pasi", "activity", "PASI (psoriasis)", "pasi-badge",
    "".join(f'<div class="mini-label">{t}</div>' + grid2(*[sel(f"pasi-{k}-{x}", n, SEL04, "pasi-in") for x, n in [("e", "Eritema 0–4"), ("i", "Induración 0–4"), ("d", "Descamación 0–4")]],
                                                        sel(f"pasi-{k}-a", "Área 0–6", SEL06, "pasi-in")) for k, t in PAS),
    "btn-pasi-note", "pasi", False, "Área: 0 = 0 %; 1 = &lt; 10 %; 2 = 10–29 %; 3 = 30–49 %; 4 = 50–69 %; 5 = 70–89 %; 6 = 90–100 %. Rango 0–72.")
SDI = ["Eritema", "Edema / pápulas", "Exudado / costras", "Excoriación", "Liquenificación", "Xerosis"]
p_scorad = panel("scorad", "heart", "SCORAD / oSCORAD", "sd-badge",
    inset(num("sd-a", "A · Extensión (% de SCT, 0–100)", "30", "1", "0", "100", "sd-in"),
          '<div class="mini-label">B · Intensidad de 6 signos (0–3)</div>',
          grid2(*[sel(f"sd-i{i + 1}", n, SEL03, "sd-in") for i, n in enumerate(SDI)]),
          '<div class="mini-label">C · Síntomas subjetivos (EVA 0–10)</div>',
          grid2(num("sd-prur", "Prurito", "5", "1", "0", "10", "sd-in"), num("sd-sueno", "Pérdida de sueño", "3", "1", "0", "10", "sd-in"))),
    "btn-sd-note", "scorad", False, "SCORAD = A/5 + 7B/2 + C (máx. 103). oSCORAD = A/5 + 7B/2 (sin C).", res_id="sd-res")
EREG = [("h", "Cabeza y cuello"), ("u", "Miembros superiores"), ("t", "Tronco"), ("l", "Miembros inferiores")]
ESG = ["Eritema", "Edema / pápulas", "Excoriación", "Liquenificación"]
p_easi = panel("easi", "clip", "EASI (dermatitis atópica)", "easi-badge",
    sel("easi-grupo", "Pesos por edad", [("adulto", "Adulto o ≥ 8 años"), ("nino", "Niño de 0 a 7 años")], "easi-in") +
    "".join(f'<div class="mini-label">{t}</div>' + grid2(*[sel(f"easi-{k}-s{i + 1}", n + " 0–3", SEL03, "easi-in") for i, n in enumerate(ESG)], sel(f"easi-{k}-a", "Área 0–6", SEL06, "easi-in")) for k, t in EREG),
    "btn-easi-note", "easi", False, "Área: 0 = 0 %; 1 = &lt; 10 %; 2 = 10–29 %; 3 = 30–49 %; 4 = 50–69 %; 5 = 70–89 %; 6 = 90–100 %. Rango 0–72.")
p_abcde = panel("abcde", "search", "ABCDE y «patito feo»", "abc-badge",
    checks(chk("abc-in", "a", "A · Asimetría"), chk("abc-in", "b", "B · Bordes irregulares"), chk("abc-in", "c", "C · Color variado"),
           chk("abc-in", "d", "D · Diámetro &gt; 6 mm"), chk("abc-in", "e", "E · Evolución (cambio reciente)", True), chk("abc-in", "feo", "«Patito feo»: distinta a las demás lesiones", True)),
    "btn-abc-note", "abcde", False, "Lista de cotejo para referir, no para diagnosticar. No se diagnostica melanoma con esta herramienta.", res_id="abc-res")
CTZ = [("tronco_ext", "Tronco y extremidades"), ("cara_pliegues", "Cara, párpados, pliegues, genitales o pañal"), ("palmas_plantas", "Palmas y plantas"), ("cuero", "Cuero cabelludo")]
CTR = [("cabeza_cuello", "cabeza_cuello", "Cabeza y cuello"), ("brazo", "brazo_der", "Brazo y mano der."), ("brazo", "brazo_izq", "Brazo y mano izq."),
       ("pierna", "pierna_der", "Pierna y pie der."), ("pierna", "pierna_izq", "Pierna y pie izq."), ("tronco_ant", "tronco_ant", "Tronco anterior"), ("tronco_post", "tronco_post", "Tronco posterior (con glúteos)")]
p_ctop = panel("ctop", "droplets", "Corticoide tópico por zona y FTU", "ct-badge",
    inset(grid2(num("ct-edad", "Edad (años)", "30", "0.5", "0", "110", "ct-in"), sel("ct-sev", "Gravedad", [("leve", "Leve"), ("moderada", "Moderada"), ("grave", "Grave")], "ct-in")),
          sel("ct-zona", "Zona", CTZ, "ct-in"),
          '<div class="mini-label">Regiones afectadas (unidades de punta de dedo, FTU)</div>',
          '<div class="checks">' + "".join(f'<label class="check-pill"><input type="checkbox" class="ct-in ct-reg" data-reg="{g}" value="{k}" /> {t}</label>' for g, k, t in CTR) + "</div>"),
    "btn-ct-note", "ctop", False, "4 potencias: baja, media (POR PRECISAR), alta y muy alta. Sin muy alta potencia en menores de 12 años. 1 FTU = 0.5 g.",
    extra_btns=btn_p("btn-ct-rx", "pill", "Abrir protocolo"), res_id="ct-res")

s = swap(s, '        <div class="tile-grid no-print" id="calc-subnav">',
         "      </div>\n    </section>\n\n    <!-- =========================================================\n         TAB 2: URGENCIAS ORL (4 TEMAS)",
         '        <div class="tile-grid no-print" id="calc-subnav">\n' + tiles1 + "        </div>\n" +
         p_scorten + p_regiscar + p_sct + p_pasi + p_scorad + p_easi + p_abcde + p_ctop + "\n" + renal_html)

# =====================================================================================
# 3. TAB 2: URGENCIAS
# =====================================================================================
s = rep(s, "TAB 2: URGENCIAS ORL (4 TEMAS)", "TAB 2: URGENCIAS DERMATOLÓGICAS (6 TEMAS)")
s = rep(s, "<h2>Urgencias ORL (4)</h2>", "<h2>Urgencias dermatológicas (6)</h2>")
tiles2 = "".join([
    tile("sjs", "alert", "tile-sjs-val", "SJS / NET", "SCORTEN y UCI", True, "urg-sjs"),
    tile("dress", "shield", "tile-dress-val", "DRESS", "Órgano afectado", False, "urg-dress"),
    tile("urt", "siren", "tile-urt-val", "Urticaria y anafilaxia", "Adrenalina IM", False, "urg-urt"),
    tile("fasc", "alert", "tile-fasc-val", "Fascitis necrosante", "Banderas rojas", False, "urg-fasc"),
    tile("zos", "activity", "tile-zos-val", "Zóster de riesgo", "Ojo · diseminado", False, "urg-zos"),
    tile("erit", "user", "tile-erit-val", "Eritrodermia", "≥ 90 % de SCT", False, "urg-erit"),
])
DRUGS_SJS = "alopurinol, carbamazepina, lamotrigina, fenitoína, sulfonamidas, nevirapina y oxicams"
u_sjs = panel("sjs", "alert", "SJS / NET: urgencia", "sjs-badge",
    inset(grid2(num("sjs-pct", "% de SCT desprendida", "15", "1", "0", "100"), sel("sjs-sco", "SCORTEN", [("", "Sin calcular")] + [(str(i), str(i)) for i in range(8)])),
          checks(chk("sjs-in", "farmaco", "Fármaco de alto riesgo reciente"), chk("sjs-in", "mucosas", "Afectación de mucosas (ojos, boca, genitales)"),
                 chk("sjs-in", "nikolsky", "Signo de Nikolsky positivo"), chk("sjs-in", "ampollas", "Ampollas o erosiones con dolor cutáneo"))),
    "btn-sjs-note", "sjs", True,
    "Fármacos de alto riesgo: " + DRUGS_SJS + ". Suspende el sospechoso. Sin dosis de inmunomoduladores (ciclosporina, IgIV, esteroide): POR PRECISAR.",
    extra_btns=btn_p("btn-sjs-from-sco", "arrow", "Traer de SCORTEN"))
u_dress = panel("dress", "shield", "DRESS: urgencia", "dress-badge",
    checks(chk("dress-in", "exantema", "Exantema extenso"), chk("dress-in", "fiebre", "Fiebre"), chk("dress-in", "eos", "Eosinofilia"), chk("dress-in", "ganglios", "Adenopatías"),
           chk("dress-in", "higado", "Hígado: transaminasas elevadas", True), chk("dress-in", "rinon", "Riñón: creatinina elevada", True),
           chk("dress-in", "pulmon", "Pulmón", True), chk("dress-in", "corazon", "Corazón o músculo", True)),
    "btn-dress-note", "dress", False, "Laboratorio: transaminasas, creatinina y eosinófilos. Esteroide sistémico: POR PRECISAR; valoración por dermatología o medicina interna.",
    extra_btns=btn_p("btn-dress-reg", "shield", "Calcular RegiSCAR"))
u_urt = panel("urt", "siren", "Urticaria, angioedema y anafilaxia", "urt-badge",
    inset(num("urt-peso", "Peso (kg) para la adrenalina", "70", "0.5", "3", "250", "urt-in"), num("urt-edad", "Edad (años) para el tope de adrenalina", "35", "0.5", "0", "120", "urt-in"),
          checks(chk("urt-in", "ronchas", "Ronchas (urticaria)"), chk("urt-in", "angio", "Angioedema (labios, lengua, cara)"), chk("urt-in", "ieca", "Toma IECA", False),
                 chk("urt-in", "resp", "Disnea, estridor o sibilancias", True), chk("urt-in", "hipot", "Hipotensión o síncope", True),
                 chk("urt-in", "gi", "Vómito o dolor abdominal intenso", True), chk("urt-in", "alergeno", "Exposición a alérgeno conocido"), chk("urt-in", "bb", "Toma betabloqueador"))),
    "btn-urt-note", "urt", False, "Anafilaxia: adrenalina IM primero (copiada de Urg Assist). Angioedema sin ronchas (con o sin IECA): posible bradicinina; ni antihistamínico ni esteroide sirven. Con ronchas es histamínica aunque tome IECA.",
    extra_btns=btn_p("btn-urt-rx", "pill", "Abrir protocolo urticaria"))
u_fasc = panel("fasc", "alert", "Infección grave de piel", "fasc-badge",
    checks(chk("fasc-in", "dolor", "Dolor desproporcionado al aspecto", True), chk("fasc-in", "crepitacion", "Crepitación", True), chk("fasc-in", "bulas", "Bulas hemorrágicas", True),
           chk("fasc-in", "toxicidad", "Toxicidad sistémica (fiebre, hipotensión)", True), chk("fasc-in", "progresion", "Progresión en horas", True)),
    "btn-fasc-note", "fasc", False, "Sin LRINEC: su sensibilidad es baja y no descarta.", extra_btns=btn_p("btn-fasc-rx", "pill", "Abrir protocolo celulitis"))
u_zos = panel("zos", "activity", "Herpes zóster de riesgo", "zos-badge",
    checks(chk("zos-in", "oftalmico", "Oftálmico (punta de la nariz, signo de Hutchinson)", True), chk("zos-in", "diseminado", "Diseminado (más de un dermatoma)", True), chk("zos-in", "inmuno", "Inmunocomprometido", True)),
    "btn-zos-note", "zos", False, "Aciclovir IV: dosis POR PRECISAR, sin receta automática.", extra_btns=btn_p("btn-zos-rx", "pill", "Abrir protocolo zóster"))
u_erit = panel("erit", "user", "Eritrodermia", "erit-badge",
    inset(num("erit-pct", "% de SCT con eritema", "90", "1", "0", "100", "erit-in")),
    "btn-erit-note", "erit", False, "Definición: eritema en ≥ 90 % de la SCT.")
s = swap(s, '        <div class="tile-grid no-print" id="urg-subnav">',
         "      </div>\n    </section>\n\n    <!-- =========================================================\n         TAB 3: RECETAS & PROTOCOLOS ORL",
         '        <div class="tile-grid no-print" id="urg-subnav">\n' + tiles2 + "        </div>\n" + u_sjs + u_dress + u_urt + u_fasc + u_zos + u_erit)

# =====================================================================================
# 4. TAB 3: RECETAS
# =====================================================================================
s = rep(s, "TAB 3: RECETAS & PROTOCOLOS ORL (ART. 29-30 RIS)", "TAB 3: RECETAS & PROTOCOLOS DERMA (ART. 29-30 RIS)")
s = rep(s, "Protocolos ORL · Art. 29–30 RIS · Offline", "Protocolos Derma · Art. 29–30 RIS · Offline")
s = rep(s, "Agregar medicamento del catálogo ORL", "Agregar medicamento del catálogo Derma")
s = rep(s, 'placeholder="Ej. Otitis media aguda"', 'placeholder="Ej. Escabiosis"')
PROTOS = [("ctop", "Corticoide tópico", "Zona, potencia y FTU"), ("urt", "Urticaria aguda", "Antihistamínico"), ("cel", "Celulitis / erisipela", "IDSA 2014"),
          ("imp", "Impétigo", "Mupirocina"), ("zos", "Herpes zóster", "Valaciclovir"), ("esc", "Escabiosis", "Permetrina / ivermectina"),
          ("tin", "Tiña", "Cuerpo, ingle, pie"), ("acne", "Acné", "Sin isotretinoína"), ("da", "Dermatitis atópica", "Emoliente y tópicos")]
RXH = ('<div class="mini-label" style="margin-top:16px">1. Elige un protocolo de Dermatología</div>\n        <div class="tile-grid no-print" id="rx-proto-grid">\n' +
       "".join(f'          <button type="button" class="tile{" active" if i == 0 else ""}" data-proto="{k}"><span class="tile-title">{t}</span><span class="tile-sub">{u}</span></button>\n' for i, (k, t, u) in enumerate(PROTOS)) +
       "        </div>\n\n        <div class=\"card\" style=\"margin-top:14px\">\n          <div class=\"card-head\"><h3 class=\"h-sm\" id=\"rx-active-title\">Corticoide tópico por zona y FTU</h3><span class=\"tag tag-gold\">PROTOCOLO</span></div>\n" +
       '          <div id="rx-extra-ctop" class="hidden"><p class="cfg-help">Zona, gravedad y regiones se toman de la calculadora «Corticoide + FTU» de Inicio.</p><button type="button" class="btn btn-secondary btn-sm" id="btn-rx-ct-open">' + ic("calc") + 'Abrir calculadora</button></div>\n' +
       '          <div id="rx-extra-urt" class="hidden">' + checks(chk("", "", "Angioedema sin ronchas (con o sin IECA)", True, "rx-urt-angio"), chk("", "", "Datos de anafilaxia", True, "rx-urt-ana")) + "</div>\n" +
       '          <div id="rx-extra-cel" class="hidden">' + checks(chk("", "", "Purulenta o con absceso", False, "rx-cel-pur")) + "</div>\n" +
       '          <div id="rx-extra-imp" class="hidden">' + checks(chk("", "", "Extenso o bulloso", False, "rx-imp-ext")) + "</div>\n" +
       '          <div id="rx-extra-zos" class="hidden">' + checks(chk("", "", "Oftálmico, diseminado o inmunocomprometido", True, "rx-zos-riesgo"), chk("", "", "Inicio ≤ 72 h", False, "rx-zos-72", True)) + "</div>\n" +
       '          <div id="rx-extra-esc" class="hidden">' + sel("rx-esc-metodo", "Tratamiento", [("permetrina", "Permetrina 5 %"), ("ivermectina", "Ivermectina 200 mcg/kg (≥ 15 kg, sin embarazo)")]) + checks(chk("", "", "Escabiosis costrosa", True, "rx-esc-costrosa")) + "</div>\n" +
       '          <div id="rx-extra-tin" class="hidden">' + sel("rx-tin-ag", "Antimicótico", [("clotrimazol", "Clotrimazol 1 %"), ("terbinafina", "Terbinafina 1 %")]) + checks(chk("", "", "Tiña de la cabeza", True, "rx-tin-cabeza")) + "</div>\n" +
       '          <div id="rx-extra-acne" class="hidden">' + sel("rx-acn-sev", "Gravedad", [("leve", "Leve"), ("moderado", "Moderado inflamatorio"), ("grave", "Grave o noduloquístico (referencia)")]) + "</div>\n" +
       '          <div id="rx-extra-da" class="hidden">' + sel("rx-da-sev", "Brote en tronco y extremidades", [("moderada", "Moderado"), ("leve", "Leve")]) + checks(chk("", "", "Cara o pliegues", False, "rx-da-cara")) + "</div>\n" +
       '          <div id="rx-alerts"></div>\n          <div class="output-box" id="rx-output"></div>\n          <div class="alert info fuente-derma" id="rx-fuente" data-topic="ctop"></div>\n'
       '          <div class="btn-duo no-print">\n            <button type="button" class="btn btn-primary" id="btn-rx-copy">' + ic("copy") + 'Copiar guía</button>\n'
       '            <button type="button" class="btn btn-secondary" id="btn-rx-note">' + ic("clip") + 'Enviar a Nota</button>\n          </div>\n        </div>\n\n')
s = swap(s, '        <div class="mini-label" style="margin-top:16px">1. Elige un protocolo de Otorrinolaringología</div>', "        <!-- RECETA MÉDICA ART. 29-30 RIS -->", RXH)

# =====================================================================================
# 5. NOTAS, MÁS, PIE, MODALES
# =====================================================================================
s = rep(s, "Frases rápidas de exploración (ORL)", "Frases rápidas de exploración (Derma)")
s = rep(s, "Glosario ORL</button>", "Glosario Derma</button>")
s = rep(s, "<!-- MODAL GLOSARIO ORL -->", "<!-- MODAL GLOSARIO DERMA -->")
s = rep(s, "Glosario ORL (NOM-004 5.11)", "Glosario Derma (NOM-004 5.11)")
s = rep(s, "</svg>Estudios</button>", "</svg>Foto IA</button>")
s = rep(s, "<span>Estudios</span>", "<span>Foto IA</span>")
s = rep(s, "<!-- 5.1 ESTUDIOS: AUDIOMETRÍA OFFLINE + VISION IA -->", "<!-- 5.1 FOTO IA: VISION IA DERMATOLÓGICA -->")
VISION = ('<div class="card" data-mod="ia-vision">\n'
          '            <div class="card-head"><h3>' + ic("camera", True) + 'Vision IA (lesión cutánea)</h3><span class="tag tag-gold">CANDADOS JS</span></div>\n'
          '            <p class="cfg-help">Solo descripción morfológica orientativa; no diagnostica malignidad. La foto no debe mostrar rostro, genitales, tatuajes ni datos del paciente (nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono, código de barras o QR). Al elegirla debes recortarla; se envía solo el recorte, sin EXIF/GPS, después del filtro de privacidad y de una vista previa. La foto nunca se guarda con datos del paciente.</p>\n'
          '            <label class="field">Tipo de imagen\n              <span class="select-wrap"><select id="vision-mode"><option value="morf">Lesión cutánea (descripción morfológica orientativa)</option></select>' + ic("chevron") + '</span>\n            </label>\n'
          '            <label class="file-drop">\n              ' + ic("camera", True) + '\n              <span><strong>Tomar o elegir foto recortada</strong><br/><small style="color:var(--muted)">Sin datos personales (LFPDPPP)</small></span>\n              <input type="file" id="vision-file" accept="image/*" />\n            </label>\n'
          '            <div id="vision-preview-wrap" class="hidden" style="margin-top:12px">\n              <img id="vision-preview" alt="Vista previa" style="max-width:150px;max-height:170px;border-radius:12px;border:1px solid var(--line);display:block;margin-bottom:8px" />\n'
          '              <label class="check-pill danger-pill"><input type="checkbox" id="vision-pii-confirm" /> Confirmo foto sin datos personales</label>\n'
          '              <label class="check-pill danger-pill" style="margin-top:8px"><input type="checkbox" id="vision-zona-confirm" /> Confirmo: sin rostro, genitales ni tatuajes</label>\n            </div>\n'
          '            <div class="btn-duo">\n              <button type="button" class="btn btn-primary" id="btn-vision-run" disabled="disabled">Analizar con IA</button>\n              <button type="button" class="btn btn-secondary" id="btn-vision-note">Copiar resumen limpio</button>\n            </div>\n'
          '            <div id="vision-alerts"></div>\n            <div class="output-box" id="vision-output"></div>\n          </div>\n        </div>\n\n')
s = swap(s, '          <div class="card">\n            <div class="card-head"><h3><svg class="ic gold"><use href="#i-flask"/></svg>Audiometría tonal rápida',
         "        <!-- 5.2 HISTORIAL LOCAL LFPDPPP -->", "          " + VISION)
s = rep(s, "<strong>ORL Assist v1.5</strong>", "<strong>Derma Assist v1.0</strong>")
s = rep(s, "Ajustes · ORL Assist v1.5", "Ajustes · Derma Assist v1.0")
s = rep(s, "Autodiagnóstico determinístico (71 pruebas)", "Autodiagnóstico determinístico ({{N}} pruebas)")
s = rep(s, "Ejecutar pruebas (71)", "Ejecutar pruebas ({{N}})")
s = rep(s, "RESPALDO CIFRADO AES-GCM & 71 PRUEBAS", "RESPALDO CIFRADO AES-GCM & {{N}} PRUEBAS")
s = rep(s, "// 71 Pruebas Determinísticas Reales", "// {{N}} Pruebas Determinísticas Reales")
s = rep(s, "Alertas de ORL", "Alertas de Derma")
s = rep(s, "Vision IA (Otoscopia / Audiograma / TC)", "Vision IA (lesión cutánea)", 0)  # ya fue sustituido junto con la tarjeta

# =====================================================================================
# 6. JAVASCRIPT
# =====================================================================================
s = rep(s, 'const APP_META = { id: "orl-assist", name: "ORL Assist", specialty: "otorrinolaringologia", version: "1.5", prefix: "ra_v1_" };',
        'const APP_META = { id: "derma-assist", name: "Derma Assist", specialty: "dermatologia", version: "1.0", prefix: "ra_v1_" };')
s = rep(s, "(NÚCLEO RESIDENT ASSIST → ORL ASSIST)", "(NÚCLEO RESIDENT ASSIST → DERMA ASSIST)")
s = rep(s, 'const APP_KEY = "orl";', 'const APP_KEY = "derma";')
s = rep(s, '$("header-greeting").textContent = g + " · ORL";', '$("header-greeting").textContent = g + " · Derma";')
s = rep(s, 'a.download = "orl-assist-respaldo-"', 'a.download = "derma-assist-respaldo-"')

# 6.1 calculadoras + urgencias
renal_js = cut(s, "      const renalState = {", "      // 2. CENTOR / McISAAC")
renal_js = rep(renal_js, "ajustar por TFG los antibióticos y antivirales (valaciclovir, cefuroxima, ampicilina-sulbactam).",
               "ajustar por TFG los antibióticos y antivirales (valaciclovir, cefalexina, TMP-SMX) y la cetirizina.")
calc = (FR / "calc.js").read_text(encoding="utf-8")
calc = rep(calc, "@@RENAL_JS@@", renal_js.rstrip("\n"))
calc = rep(calc, "@@RENAL_PANEL_JS@@\n", "")
s = swap(s, "      /* =======================================================\n         CALCULADORAS Y GUÍAS ORL",
         "      /* =======================================================\n         RECETAS, PROTOCOLOS ORL", calc)

# 6.2 recetas/protocolos
rx = (FR / "rx.js").read_text(encoding="utf-8")
s = swap(s, "      /* =======================================================\n         RECETAS, PROTOCOLOS ORL", "      function readMedico() {", rx)
s = rep(s, '["rx-peso", "rx-edad", "rx-tfg", "rx-alergia", "rx-embarazo", "rx-gastritis", "rx-hepato",\n        "rx-oma-grave", "rx-oma-otorrea", "rx-oma-bilat", "rx-oma-abx", "rx-oea-ext", "rx-far-pos", "rx-rsa-c1", "rx-rsa-c2", "rx-rsa-c3",\n        "rx-bell-72", "rx-bell-antiv", "rx-bell-roja", "rx-hsn-ns", "rx-hsn-roja"].forEach',
        '["rx-peso", "rx-edad", "rx-tfg", "rx-alergia", "rx-embarazo", "rx-gastritis", "rx-hepato",\n        "rx-urt-angio", "rx-urt-ana", "rx-cel-pur", "rx-imp-ext", "rx-zos-riesgo", "rx-zos-72", "rx-esc-metodo", "rx-esc-costrosa",\n        "rx-tin-cabeza", "rx-tin-ag", "rx-acn-sev", "rx-da-cara", "rx-da-sev"].forEach')
s = rep(s, 'const k = $("rx-receta-add").value; if (!k) return;\n        rxState.items.push({ key: k, cant: 1, freq: 8, dias: 5, nota: "" });',
        'const k = $("rx-receta-add").value; if (!k) return;\n        rxState.items.push({ key: k, cant: 1, freq: DERMA_DRUGS[k].tipo === "top" ? 24 : 8, dias: DERMA_DRUGS[k].tipo === "top" ? 7 : 5, nota: "" });')
s = rep(s, 'if (f.edad) { $("ren-edad").value = f.edad; $("rx-edad").value = f.edad; }',
        'if (f.edad) { $("ren-edad").value = f.edad; $("rx-edad").value = f.edad; $("ct-edad").value = f.edad; $("sco-edad").value = f.edad; }')
s = rep(s, "calcRenal(); renderProtocol();\n      }\n\n      function renderFichaModal", "calcRenal(); calcCtop(); calcScorten(); renderProtocol();\n      }\n\n      function renderFichaModal")
s = rep(s, "calcRenal(); calcCentor(); calcBell(); calcHints(); calcEpi(); calcApa(); calcHsn(); calcAudio();",
        "calcRenal(); calcScorten(); calcRegiscar(); calcSct(); calcPasi(); calcScorad(); calcEasi(); calcAbcde(); calcCtop();\n      calcSjs(); calcDress(); calcUrt(); calcFasc(); calcZos(); calcErit();")

# 6.3 emisor al Recetario
s = swap(s, "      /* Claves de ORL_DRUGS con id idéntico en el catálogo del Recetario.", "      function raRecetarioEnabled",
         "      /* Las claves de DERMA_DRUGS son ids del catálogo del Recetario (o llevan «cat» con el id); ver catIdDe(). */\n")
s = swap(s, "        const items = st.items.map((it) => {\n          const d = ORL_DRUGS[it.key];", '        let rnd = "";',
         '''        const items = st.items.map((it) => {
          const d = DERMA_DRUGS[it.key];
          const fx = formatRxItem(it);
          return {
            origenKey: it.key, catId: catIdDe(it.key), gen: d.gen, pres: d.pres, via: d.via,
            dosis: fx.dosis, mgToma: d.mg ? fin0(d.mg * Number(it.cant || 1)) : 0, freqH: fin0(it.freq), dias: fin0(it.dias), cant: fin0(fx.n),
            unidad: fx.unidad, ind: String(it.nota || ""), sig: fx.line + " " + fx.total, grupoOrigen: ""
          };
        });
''')
s = rep(s, 'origen: { app: "orl", nombre: "ORL Assist", version: APP_META.version', 'origen: { app: "derma", nombre: "Derma Assist", version: APP_META.version')
s = rep(s, "raRecetarioEnabled(st) { return !!st && !st.blocked && Array.isArray(st.items) && st.items.length > 0 && st.items.every((i) => !!ORL_DRUGS[i.key]); }",
        "raRecetarioEnabled(st) { return !!st && !st.blocked && Array.isArray(st.items) && st.items.length > 0 && st.items.every((i) => !!DERMA_DRUGS[i.key]); }")

# 6.4 glosario y frases rápidas
GLOS = '''      const DERMA_GLOSSARY = [
        ["SJS", "síndrome de Stevens-Johnson"], ["NET", "necrólisis epidérmica tóxica"], ["DRESS", "reacción a fármaco con eosinofilia y síntomas sistémicos"],
        ["SCT", "superficie corporal total"], ["FTU", "unidad de punta de dedo"], ["DA", "dermatitis atópica"], ["PASI", "índice de área y gravedad de psoriasis"],
        ["SCORAD", "índice de gravedad de dermatitis atópica"], ["EASI", "índice de área y gravedad del eccema"], ["SCORTEN", "escala de gravedad de necrólisis epidérmica tóxica"],
        ["TFG", "tasa de filtración glomerular"], ["VO", "vía oral"], ["IV", "intravenosa"], ["IM", "intramuscular"], ["IECA", "inhibidor de la enzima convertidora de angiotensina"]
      ];
      const EXAM_CHIPS = [
        "Consciente, orientado, cooperador, hidratado",
        "Dermatosis localizada, simétrica, de evolución aguda, caracterizada por placas eritematosas",
        "Lesión primaria: mácula, pápula, placa, vesícula, ampolla o pústula (especificar número, tamaño en mm o cm y color)",
        "Lesión secundaria: escama, costra, erosión, excoriación o liquenificación",
        "Bordes bien definidos, regulares, sin signo de Nikolsky",
        "Surcos y vesículas en espacios interdigitales y muñecas, con prurito nocturno",
        "Placas eritematoescamosas en codos y rodillas, bien delimitadas",
        "Vesículas agrupadas sobre base eritematosa con distribución en un dermatoma",
        "Sin afectación de mucosas ni de palmas y plantas"
      ];

'''
s = swap(s, "      const ORL_GLOSSARY = [", '      $("exam-chips").innerHTML', GLOS)

# 6.5 privacidad: perfil «mg» (no «orl-legacy»)
s = rep(s, 'RAC.pii.detect(text, "orl-legacy")', 'RAC.pii.detect(text, "mg")')
s = rep(s, 'RAC.pii.stripForAi(text, folio, { profile: "orl-legacy" })', 'RAC.pii.stripForAi(text, folio, { profile: "mg" })')

# 6.6 Vision IA
s = rep(s, '$("btn-vision-run").disabled = !(visionCropImg && visionCropRect && $("vision-pii-confirm").checked);',
        '$("btn-vision-run").disabled = !(visionCropImg && visionCropRect && $("vision-pii-confirm").checked && $("vision-zona-confirm").checked);')
s = rep(s, '        $("vision-pii-confirm").checked = false;\n', '        $("vision-pii-confirm").checked = false; $("vision-zona-confirm").checked = false;\n', 2)
s = rep(s, '$("vision-pii-confirm").addEventListener("change", updateVisionRunGate);',
        '$("vision-pii-confirm").addEventListener("change", updateVisionRunGate);\n      $("vision-zona-confirm").addEventListener("change", updateVisionRunGate);')
s = rep(s, 'if (!$("vision-pii-confirm").checked) { showToast("Confirma que recortaste datos personales (LFPDPPP)."); return; }',
        'if (!$("vision-pii-confirm").checked || !$("vision-zona-confirm").checked) { showToast("Confirma foto sin datos personales y sin rostro, genitales ni tatuajes (LFPDPPP)."); return; }')
VIS_RUN = '''const prompt = 'Devuelve ÚNICAMENTE JSON válido con: {"topografia":"","lesion_primaria":"","lesion_secundaria":"","numero":"","color":"","bordes":"","tamano":"","distribucion":"","alertas":[],"resumen_nota":"descripción morfológica concisa de 4 líneas"}. Describe solo lo visible con terminología dermatológica; no emitas diagnóstico, no valores malignidad ni propongas dosis.';
        const prevV = aiPrepare([prompt]);
        if (!prevV) { showToast(RA_CORE_MSG); return; }
        if (!(await aiPreview(prevV))) return; /* filtro de privacidad + vista previa antes de enviar la foto */
        $("btn-vision-run").disabled = true; showToast("Analizando imagen...");
'''
s = swap(s, '        const mode = $("vision-mode").value;', "        try {\n          const raw = await callAiBridge({", "        " + VIS_RUN)
s = rep(s, 'task: mode === "tc" ? "radiografia" : "imagen",', 'task: "imagen",')

# 6.7 atajos y buscador
JUMP = '''      const JUMP_ITEMS = [
        { lbl: "SCORTEN y clasificación SJS/NET", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("scorten"); } },
        { lbl: "RegiSCAR (DRESS)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("regiscar"); } },
        { lbl: "% de superficie corporal (palma, regla de los 9)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("sct"); } },
        { lbl: "PASI (psoriasis)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("pasi"); } },
        { lbl: "SCORAD / oSCORAD (dermatitis atópica)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("scorad"); } },
        { lbl: "EASI (dermatitis atópica)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("easi"); } },
        { lbl: "ABCDE y patito feo (lesión pigmentada)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("abcde"); } },
        { lbl: "Corticoide tópico por zona y FTU", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("ctop"); } },
        { lbl: "Función Renal (CG / CKD-EPI / Schwartz)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("renal"); } },
        { lbl: "SJS / NET (urgencia)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("sjs"); } },
        { lbl: "DRESS (urgencia)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("dress"); } },
        { lbl: "Urticaria, angioedema y anafilaxia (adrenalina)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("urt"); } },
        { lbl: "Fascitis necrosante (banderas rojas)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("fasc"); } },
        { lbl: "Herpes zóster de riesgo", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("zos"); } },
        { lbl: "Eritrodermia", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("erit"); } },
        { lbl: "Receta Corticoide tópico", tag: "Recetas", fn: () => { selectProtocol("ctop"); switchTab("tab-rx"); } },
        { lbl: "Receta Urticaria aguda", tag: "Recetas", fn: () => { selectProtocol("urt"); switchTab("tab-rx"); } },
        { lbl: "Receta Celulitis / erisipela", tag: "Recetas", fn: () => { selectProtocol("cel"); switchTab("tab-rx"); } },
        { lbl: "Receta Impétigo", tag: "Recetas", fn: () => { selectProtocol("imp"); switchTab("tab-rx"); } },
        { lbl: "Receta Herpes zóster", tag: "Recetas", fn: () => { selectProtocol("zos"); switchTab("tab-rx"); } },
        { lbl: "Receta Escabiosis", tag: "Recetas", fn: () => { selectProtocol("esc"); switchTab("tab-rx"); } },
        { lbl: "Receta Tiña", tag: "Recetas", fn: () => { selectProtocol("tin"); switchTab("tab-rx"); } },
        { lbl: "Receta Acné", tag: "Recetas", fn: () => { selectProtocol("acne"); switchTab("tab-rx"); } },
        { lbl: "Receta Dermatitis atópica", tag: "Recetas", fn: () => { selectProtocol("da"); switchTab("tab-rx"); } },
        { lbl: "Nota Médica NOM-004", tag: "Notas", fn: () => switchTab("tab-notas") },
        { lbl: "Vision IA (foto de lesión)", tag: "Foto IA", fn: () => { switchTab("tab-more"); switchMorePanel("estudios"); } },
        { lbl: "Rol de Guardias", tag: "Rol", fn: () => { switchTab("tab-more"); switchMorePanel("rol"); } }
      ];
'''
s = swap(s, "      const JUMP_ITEMS = [", '      $("quick-jump-input").addEventListener("input"', JUMP)
QACT = '''      document.querySelectorAll("#quick-strip .quick-chip").forEach((c) => c.addEventListener("click", () => {
        const a = c.dataset.qact;
        if (a === "calc-scorten") { switchTab("tab-calc"); switchCalcPanel("scorten"); }
        else if (a === "calc-regiscar") { switchTab("tab-calc"); switchCalcPanel("regiscar"); }
        else if (a === "calc-ctop" || a === "calc-ftu") { switchTab("tab-calc"); switchCalcPanel("ctop"); }
        else if (a === "urg-urt") { switchTab("tab-urg"); switchCalcPanel("urt"); }
        else if (a === "rx-cel") { selectProtocol("cel"); switchTab("tab-rx"); }
        else if (a === "rx-esc") { selectProtocol("esc"); switchTab("tab-rx"); }
        else if (a === "nota-ce") switchTab("tab-notas");
      }));

'''
s = swap(s, '      document.querySelectorAll("#quick-strip .quick-chip").forEach', "      /* =======================================================\n         AJUSTES: MÓDULOS", QACT)

# 6.8 comentario general de pruebas heredado
# =====================================================================================
# 7. AUTODIAGNÓSTICO: heredadas de ORL (infraestructura) + nuevas de Derma
# =====================================================================================
ti = one(s, "        const tests = [\n") + len("        const tests = [\n")
tj = s.index("        ];\n        let ok = 0; const fails = [];", ti)
body = s[ti:tj]
entries = re.split(r'(?m)^(?=          \[")', body)
entries = [e for e in entries if e.strip()]
KEEP = ["Renal adulto CG", "Renal adulto mujer", "Renal CKD-EPI", "Renal pediátrico Schwartz", "Renal pediátrico exige", "Renal rechaza",
        "PediDose tope", "PediDose cálculo", "IA: stripForAi", "PII detecta número de expediente", "Entrega de guardia", "Claves con prefijo",
        "Ninguna clave de localStorage", "Vision IA: la foto nunca", "sw.js: CACHE_NAME", "Contador de pruebas", "PII detecta CURP", "PII detecta teléfono",
        "Número en letras", "Iniciales LFPDPPP", "v1.1: datos clínicos con prefijo propio", "v1.1: puente v31/v32", "v1.2: Vision IA re-codifica",
        "v1.3: al cargar las fichas", "v1.1: Usa el núcleo RACore", "v1.1: modo seguro sin núcleo", "v1.2: centinela", "v1.2: bloqueo", "v1.2: negativo clínico",
        "v1.2: falla cerrada", "Estilo «Suave»"]
kept = []
for k in KEEP:
    m = [e for e in entries if e.lstrip().startswith('["' + k)]
    assert len(m) == 1, f"derma v1.0: prueba heredada no encontrada o repetida ({len(m)}): {k}"
    kept.append(m[0])
kept = [(e.rstrip() if e.rstrip().endswith(",") else e.rstrip() + ",") + chr(10) for e in kept]
kt = "".join(kept)
kt = rep(kt, "ra_v1_orl_", "ra_v1_derma_", kt.count("ra_v1_orl_"))
assert kt.count("ra_v1_derma_") >= 3, kt.count("ra_v1_derma_")
kt = rep(kt, 'isOwn(k, "orl")', 'isOwn(k, "derma")')
kt = rep(kt, 'appKey: "orl"', 'appKey: "derma"', 2)
kt = rep(kt, '"orl-legacy"', '"mg"', 2)
kt = rep(kt, 'specialty === "otorrinolaringologia"', 'specialty === "dermatologia"')
kt = rep(kt, "CACHE_NAME orl-assist-v + versión y limpia solo cachés orl-assist-", "CACHE_NAME derma-assist-v + versión y limpia solo cachés derma-assist-")
kt = rep(kt, "'const CACHE_NAME = \"orl-assist-v'", "'const CACHE_NAME = \"derma-assist-v'")
kt = rep(kt, "'k.startsWith(\"orl-assist-\")'", "'k.startsWith(\"derma-assist-\")'")
kt = rep(kt, "Claves con prefijo: propias ra_v1_derma_ y compartidas", "Claves con prefijo: propias ra_v1_derma_ y compartidas")
assert "orl" not in kt.lower().replace("worl", ""), "derma v1.0: quedan menciones a orl en pruebas heredadas: " + ", ".join(sorted(set(re.findall(r".{20}orl.{20}", kt, flags=re.I)))[:5])
PUENTE = '''          ["Puente: specialty dermatologia, mismo formato que MG y sin datos del paciente", () => {
            const b = buildBridgeBody({ task: "texto", prompt: "p", systemInstruction: "s" });
            return APP_META.specialty === "dermatologia" && b.specialty === "dermatologia" && JSON.stringify(Object.keys(b)) === '["specialty","task","prompt","contents","systemInstruction"]' && b.task === "texto" && !("nombre" in b) && !("folio" in b);
          }],
'''
new_tests = (FR / "tests_new.js").read_text(encoding="utf-8")
all_tests = kt + PUENTE + new_tests
N = len(re.findall(r'(?m)^          \["', all_tests))
assert N >= 50, f"derma v1.0: solo {N} pruebas"
s = s[:ti] + all_tests + s[tj:]
s = s.replace("{{N}}", str(N))
assert "{{N}}" not in s

# =====================================================================================
# 8. NOMBRES: ORL_* -> DERMA_*, fuente-orl -> fuente-derma
# =====================================================================================
s = rep(s, "ORL_DRUGS", "DERMA_DRUGS", s.count("ORL_DRUGS"))
s = rep(s, "ORL_TOPICS", "DERMA_TOPICS", s.count("ORL_TOPICS"))
s = rep(s, "ORL_GLOSSARY", "DERMA_GLOSSARY", s.count("ORL_GLOSSARY"))
s = rep(s, "fuente-orl", "fuente-derma", s.count("fuente-orl"))

# Verificaciones finales de la app
assert s.count("orl-legacy") == 0, "derma v1.0: quedo orl-legacy (R5): " + s[s.index("orl-legacy")-200:s.index("orl-legacy")+40]
assert s.count("ORL Assist") == s.count("copiado de ORL Assist"), "derma v1.0: quedo marca ORL"
for bad in ["otorrinolaringologia", "ra_v1_orl", "orl-assist", "Centor", "House-Brackmann", "HINTS", "audiometr"]:
    assert bad not in s, f"derma v1.0: quedo texto de ORL: {bad}: " + s[s.index(bad)-80:s.index(bad)+60]
(OUT / "index.html").write_text(s, encoding="utf-8")

# =====================================================================================
# 9. sw.js, manifest.json, icon.svg
# =====================================================================================
sw = SW_SRC
sw = rep(sw, "Service Worker Offline-First para ORL Assist v1.5", "Service Worker Offline-First para Derma Assist v1.0")
sw = rep(sw, 'const CACHE_NAME = "orl-assist-v1.5";', 'const CACHE_NAME = "derma-assist-v1.0";')
sw = rep(sw, 'k.startsWith("orl-assist-")', 'k.startsWith("derma-assist-")')
sw = rep(sw, "ORL Assist sin conexión.", "Derma Assist sin conexión.")
assert "orl" not in sw.lower()
(OUT / "sw.js").write_text(sw, encoding="utf-8")

manifest = {
    "name": "Derma Assist — Dermatología & Urgencias", "short_name": "Derma Assist",
    "description": "Asistente clínico offline para Dermatología: SCORTEN, RegiSCAR, % de SCT, PASI, SCORAD, EASI, corticoide tópico con FTU, urgencias (SJS/NET, DRESS, anafilaxia), protocolos con receta Art. 29-30 RIS, notas NOM-004, rol de guardias y respaldo cifrado.",
    "start_url": "./", "scope": "./", "display": "standalone", "orientation": "portrait",
    "background_color": "#0b0b0c", "theme_color": "#0b0b0c", "lang": "es-MX",
    "icons": [{"src": "./icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any maskable"}]
}
(OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

icon = ICON_SRC
i0 = one(icon, '  <g fill="none" stroke="#f6f1e6"')
i1 = icon.index("</svg>", i0)
icon = icon[:i0] + ('  <g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">\n'
                    '    <path d="M112 196c48-34 96-34 144 0s96 34 144 0"/>\n    <path d="M112 276c48-34 96-34 144 0s96 34 144 0"/>\n    <path d="M112 356c48-34 96-34 144 0s96 34 144 0"/>\n  </g>\n'
                    '  <circle cx="256" cy="116" r="26" fill="url(#au)"/>\n') + icon[i1:]
(OUT / "icon.svg").write_text(icon, encoding="utf-8")
print(f"Derma Assist v1.0 generado en {OUT} con {N} pruebas.")
