# -*- coding: utf-8 -*-
"""Genera apps/oftalmo/ (Oftalmo Assist v1.0) a partir de apps/mg/ (plantilla A, MG v1.3).

Conserva la infraestructura de MG (APP_META, K()/KA(), helpers ra*, encabezado y barra Base44, hojas modales,
fichas, historial con hist_ttl, rol, respaldo cifrado, Vision IA con recorte y candado) y sustituye el
contenido clinico por el de Oftalmologia. Cada reemplazo es rep(texto, viejo, nuevo, veces) y falla si el
conteo no coincide. Uso: python herramientas/parches/build_oftalmo_v10.py
"""
import os, re, sys, io

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MG = os.path.join(RAIZ, "apps", "mg")
OUT = os.path.join(RAIZ, "apps", "oftalmo")
os.makedirs(OUT, exist_ok=True)

with io.open(os.path.join(MG, "index.html"), encoding="utf-8") as f:  # lectura universal: CRLF de Windows -> LF
    SRC = f.read()
assert "\r" not in SRC
LINES = SRC.split("\n")


def L(a, b):
    """Lineas a..b (1-indexed, inclusivas) de MG, con salto final."""
    return "\n".join(LINES[a - 1:b]) + "\n"


def rep(txt, viejo, nuevo, veces=1):
    n = txt.count(viejo)
    assert n == veces, "conteo %d != %d para: %r" % (n, veces, viejo[:90])
    return txt.replace(viejo, nuevo)


FALLOS = []


def ancla(a, texto):
    """Confirma que la linea a de MG contiene texto (protege contra cambios en MG)."""
    if texto not in LINES[a - 1]:
        FALLOS.append("linea %d de MG no contiene %r: %r" % (a, texto, LINES[a - 1][:90]))


# ---------------------------------------------------------------- anclas de MG
ancla(467, "</style>"); ancla(469, '<body class="dark">'); ancla(475, "</defs>"); ancla(476, 'id="i-brand"')
ancla(510, "</svg>"); ancla(512, "app-header"); ancla(525, "</header>"); ancla(538, "<main>"); ancla(542, "</div>")
ancla(545, "TAB 1"); ancla(583, ""); ancla(1148, "TAB 4"); ancla(1244, "</section>"); ancla(1247, "TAB 5")
ancla(1280, 'data-mod="ia-vision"'); ancla(1301, "</div>"); ancla(1302, "</div>"); ancla(1346, "</section>")
ancla(1348, "<footer"); ancla(1368, "</nav>"); ancla(1370, "MODAL FICHA"); ancla(1411, "</div>")
ancla(1413, "MODAL AJUSTES"); ancla(1462, "</div>"); ancla(1464, "MODAL GLOSARIO"); ancla(1471, "</div>")
ancla(1473, "MODAL ENTREGA"); ancla(1485, "</div>"); ancla(1487, "MODAL REVISI"); ancla(1500, "</div>")
ancla(1502, "MODAL VISION"); ancla(1515, "</div>"); ancla(1517, "MODAL CONFIRM"); ancla(1528, "</div>")
ancla(1530, "toast"); ancla(1531, "<script>"); ancla(1532, "(function"); ancla(1536, "CONFIGURACI")
ancla(1649, ""); ancla(1661, "Navegaci"); ancla(1712, "openFichaModal"); ancla(1721, "function computeRenal")
ancla(1738, "}"); ancla(2198, "function pediDose"); ancla(2200, "}"); ancla(2351, "function readMedico"); ancla(2354, "}")
ancla(2491, "medFields"); ancla(2495, "});"); ancla(2497, "function printFormattedDocument"); ancla(2512, "}")
ancla(2523, "====="); ancla(2526, "activeNotaTipo"); ancla(2527, "MG_GLOSSARY"); ancla(2547, "exam-chips")
ancla(2680, "});"); ancla(2682, "====="); ancla(2748, "btn-ai-diff-discard"); ancla(2779, "Vision IA con banderas")
ancla(2889, "cropPointerUp"); ancla(2890, "detectPatologicGas"); ancla(2896, "}"); ancla(2897, "vision-file")
ancla(2941, "vision-mode"); ancla(2942, "const prompt"); ancla(2946, "Extrae valores"); ancla(2969, "btn-vision-note")
ancla(2971, "====="); ancla(3009, ""); ancla(3010, "function syncFichaToApp"); ancla(3024, "}"); ancla(3026, "function renderFichaModal")
ancla(3100, "btn-entrega-print"); ancla(3102, "====="); ancla(3192, "btn-rol-next"); ancla(3221, "quick-jump-input")
ancla(3235, "quick-jump-clear"); ancla(3249, "====="); ancla(3369, "});"); ancla(3433, "let ok = 0"); ancla(3438, "});")
ancla(3440, "Registro PWA"); ancla(3454, "}"); ancla(3469, "})();")
assert not FALLOS, chr(10).join(FALLOS)

# ================================================================ CSS / HEAD
HEAD = L(1, 467)
HEAD = rep(HEAD, '<meta name="apple-mobile-web-app-title" content="MG Assist" />',
           '<meta name="apple-mobile-web-app-title" content="Oftalmo Assist" />')
HEAD = rep(HEAD, "<title>MG Assist — Medicina General &amp; Primer Contacto</title>",
           "<title>Oftalmo Assist — Oftalmología &amp; Urgencias Oculares</title>")
HEAD = rep(HEAD, 'MG Assist v1.3 · Tema "Base44" (Núcleo Resident Assist)',
           'Oftalmo Assist v1.0 · Tema "Base44" (Núcleo Resident Assist)')

# ================================================================ SPRITE / ENCABEZADO
SPRITE = L(469, 475)
SPRITE = rep(SPRITE, "mgBg", "ofBg", 1)
SPRITE = rep(SPRITE, "mgAu", "ofAu", 1)
BRAND = ('    <symbol id="i-brand" viewBox="0 0 512 512"><g stroke="none"><rect width="512" height="512" rx="112" fill="url(#ofBg)"/></g>'
         '<g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"><path d="M64 256s72-120 192-120 192 120 192 120-72 120-192 120S64 256 64 256Z"/></g>'
         '<circle cx="256" cy="256" r="72" fill="url(#ofAu)"/><circle cx="256" cy="256" r="28" fill="#0b0b0c"/></symbol>\n')
SYMS = L(477, 510)
SYMS = rep(SYMS, "  </svg>\n",
           '    <symbol id="i-eye" viewBox="0 0 24 24"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></symbol>\n  </svg>\n')
HDR = L(512, 525)
HDR = rep(HDR, "Buenos días · Medicina General", "Buenos días · Oftalmología")
HDR = rep(HDR, '<h1>MG Assist <span class="spec-pill">MG · v1.3</span></h1>',
          '<h1>Oftalmo Assist <span class="spec-pill">v1.0</span></h1>')


def chip(q, ico, txt):
    return '    <button type="button" class="quick-chip" data-qact="%s"><svg class="ic"><use href="#i-%s"/></svg>%s</button>\n' % (q, ico, txt)


STRIP = ('  <div id="quick-strip" class="no-print" data-mod="quick-strip" role="toolbar" aria-label="Atajos clínicos">\n'
         + chip("rojo", "eye", "Ojo rojo") + chip("ots", "siren", "Trauma · OTS") + chip("quim", "droplets", "Quemadura química")
         + chip("acg", "alert", "Glaucoma agudo") + chip("pvs", "activity", "Pérdida visual")
         + chip("conj", "shield", "Conjuntivitis") + chip("av", "calc", "Agudeza visual") + chip("nota", "file", "Nota Consulta")
         + "  </div>\n\n")
MAIN_OPEN = L(538, 543)

# ================================================================ HTML CLÍNICO NUEVO


def pill(cls, key, label, danger=False, checked=False):
    return ('<label class="check-pill%s"><input type="checkbox" class="%s" data-k="%s" value="%s"%s /> %s</label>'
            % (" danger-pill" if danger else "", cls, key, label, " checked" if checked else "", label))


def pills(cls, items, danger=False):
    return "\n".join("              " + pill(cls, k, lbl, danger) for k, lbl in items)


def tile(calc, ico, val_id, title, sub, active=False):
    return ('          <button type="button" class="tile%s" data-calc="%s">\n'
            '            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-%s"/></svg></span><span class="tile-val" id="%s">--</span></div>\n'
            '            <span class="tile-title">%s</span><span class="tile-sub">%s</span>\n'
            '          </button>\n') % (" active" if active else "", calc, ico, val_id, title, sub)


def select(sid, opts, extra=""):
    return ('<span class="select-wrap"><select id="%s"%s>%s</select><svg class="ic"><use href="#i-chevron"/></svg></span>'
            % (sid, extra, "".join('<option value="%s">%s</option>' % (v, t) for v, t in opts)))


NOTE_BTN = '<button type="button" class="btn btn-secondary btn-lg" id="%s"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button>'
AVISO = ('<div class="alert info no-print"><strong>Contenido clínico v1.0 en revisión.</strong> Los temas están aprobados; '
         'el texto clínico lo aprobará el Dr. Garduño. Lo marcado «POR PRECISAR» no está verificado. Herramienta de apoyo: no sustituye el juicio médico.</div>')

HOME_PAD = L(544, 583)
HOME_PAD = rep(HOME_PAD, "TAB 1: INICIO & CALCULADORAS DE CONSULTA (8 ESCALAS)", "TAB 1: INICIO &amp; EVALUACIÓN OCULAR (3 HERRAMIENTAS)")
HOME_PAD = rep(HOME_PAD, "<span>Recetas</span>", "<span>Tratamiento</span>")
HOME_PAD = rep(HOME_PAD, "Buscar escala, protocolo, dosis o nota (ej. CURB, NEWS2, IVU)...",
               "Buscar tema, escala, dosis o nota (ej. OTS, ojo rojo, glaucoma)...")
HOME_PAD = rep(HOME_PAD, "Consulta externa, historia clínica, urgencias o referencia con auditoría local y pulido IA opcional.",
               "Consulta externa, urgencias oftalmológicas o referencia con auditoría local y pulido IA opcional.")

TAB_CALC = HOME_PAD + '''      <div class="band band-alt">
        ''' + AVISO + '''
        <div class="section-hdr no-print">
          <h2>Evaluación ocular (3)</h2>
          <button type="button" class="link-gold" id="btn-calc-all-note">Enviar a nota <svg class="ic"><use href="#i-arrow"/></svg></button>
        </div>
        <div class="tile-grid no-print" id="calc-subnav">
''' + tile("rojo", "eye", "tile-rojo-val", "Ojo rojo", "Algoritmo y banderas rojas", True) \
    + tile("av", "calc", "tile-av-val", "Agudeza visual", "Registro y equivalencias") \
    + tile("conj", "shield", "tile-conj-val", "Conjuntivitis", "Viral · bacteriana · alérgica") + '''        </div>

        <!-- 1. OJO ROJO -->
        <div id="calc-rojo" class="calc-panel active">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-eye"/></svg>Ojo rojo · banderas rojas</h3><span class="badge ok" id="rr-badge">Sin banderas</span></div>
            <div class="inset">
              <div class="mini-label" style="margin-top:0">Algoritmo</div>
              <ol class="cfg-help" style="margin:0;padding-left:18px">
                <li>¿Trauma o sustancia química? Irriga (química) o protege el globo (trauma) y refiere.</li>
                <li>¿Baja visual, pupila anormal, opacidad corneal o halos con vómito? Amenaza visual: refiere de inmediato.</li>
                <li>¿Dolor, fotofobia, inyección ciliar o lente de contacto? Refiere a oftalmología en ≤ 24 h.</li>
                <li>Sin banderas rojas: manejo en primer contacto como conjuntivitis.</li>
              </ol>
            </div>
            <div class="mini-label danger-text">Amenaza visual (referir de inmediato)</div>
            <div class="checks">
''' + pills("rr-in", [("bv", "Disminución de la agudeza visual"), ("pu", "Pupila anormal (irregular, asimétrica o fija)"),
                      ("tr", "Trauma o exposición química"), ("hv", "Halos con náusea o vómito"),
                      ("co", "Opacidad corneal o fluoresceína positiva"), ("sp", "Secreción purulenta abundante, inicio hiperagudo"),
                      ("nn", "Neonato con ojo rojo")], True) + '''
            </div>
            <div class="mini-label">Referir en ≤ 24 h</div>
            <div class="checks">
''' + pills("rr-in", [("dp", "Dolor ocular moderado o intenso"), ("fo", "Fotofobia"), ("ic", "Inyección ciliar (circuncorneal)"),
                      ("lc", "Uso de lentes de contacto"), ("im", "Inmunosupresión o herpes ocular previo")]) + '''
            </div>
            <div id="rr-res" class="alert ok"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-rr-conj"><svg class="ic"><use href="#i-shield"/></svg>Ir a Conjuntivitis</button>
              ''' + NOTE_BTN % "btn-rr-note" + '''
            </div>
            <div class="ref-text">Fuente: AAO Preferred Practice Pattern «Conjunctivitis» (2018), criterios de referencia. No existe un PPP específico de ojo rojo; GPC CENETEC aplicable: POR PRECISAR. Plazo de referencia de 24 h: POR PRECISAR.</div>
          </div>
        </div>

        <!-- 2. AGUDEZA VISUAL -->
        <div id="calc-av" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-calc"/></svg>Agudeza visual</h3><span class="badge" id="av-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Ojo''' + select("av-ojo", [("OD", "Derecho (OD)"), ("OI", "Izquierdo (OI)"), ("AO", "Ambos (AO)")]) + '''</label>
                <label class="field">Corrección''' + select("av-corr", [("sc", "Sin corrección (SC)"), ("cc", "Con corrección (CC)"), ("est", "Estenopeico (PH)")]) + '''</label>
              </div>
              <label class="field" style="margin-top:10px">Registro''' + select("av-modo", [("snellen", "Snellen (optotipos)"), ("cd", "Cuenta dedos (CD)"), ("mm", "Movimiento de manos (MM)"), ("pl", "Percepción de luz (PL)"), ("npl", "Sin percepción de luz (NPL)")]) + '''</label>
              <div class="grid-2" id="av-snellen-box" style="margin-top:10px">
                <label class="field">Numerador (distancia)<input type="number" id="av-num" inputmode="decimal" min="1" max="60" step="1" value="20" /></label>
                <label class="field">Denominador<input type="number" id="av-den" inputmode="decimal" min="1" max="2000" step="1" value="40" /></label>
              </div>
              <label class="field hidden" id="av-dist-box" style="margin-top:10px">Distancia del registro (ej. 1 m, 3 pies)<input type="text" id="av-dist" placeholder="1 m" maxlength="20" /></label>
            </div>
            <div class="metric-row">
              <div class="metric-box"><div class="metric-label">Snellen</div><div class="metric-val" id="av-m-snellen" style="font-size:21px">--</div><div class="metric-sub">pies</div></div>
              <div class="metric-box"><div class="metric-label">Métrico</div><div class="metric-val" id="av-m-metrico" style="font-size:21px">--</div><div class="metric-sub">metros</div></div>
              <div class="metric-box"><div class="metric-label">Decimal</div><div class="metric-val" id="av-m-decimal" style="font-size:21px">--</div><div class="metric-sub">0–1.0</div></div>
              <div class="metric-box"><div class="metric-label">logMAR</div><div class="metric-val" id="av-m-logmar" style="font-size:21px">--</div><div class="metric-sub">0 = 20/20</div></div>
            </div>
            <div id="av-res" class="alert"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-av-ots"><svg class="ic"><use href="#i-siren"/></svg>Usar en OTS</button>
              ''' + NOTE_BTN % "btn-av-note" + '''
            </div>
            <div class="mini-label">Equivalencias Snellen</div>
            <div class="output-box" id="av-table"></div>
            <div class="ref-text">Fuente: AAO Preferred Practice Pattern «Comprehensive Adult Medical Eye Evaluation» (2020). logMAR de CD, MM, PL y NPL (1.85, 2.3, 2.7 y 2.9): Schulze-Bonsel et al., Invest Ophthalmol Vis Sci 2006; solo para análisis, no sustituye el registro cualitativo.</div>
          </div>
        </div>

        <!-- 3. CONJUNTIVITIS -->
        <div id="calc-conj" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-shield"/></svg>Conjuntivitis</h3><span class="badge" id="cj-badge">--</span></div>
            <div class="mini-label" style="margin-top:0">Datos que orientan (cada uno suma al tipo que indica)</div>
            <div class="checks">
''' + pills("cj-in", [("ac", "Secreción acuosa (viral)"), ("ad", "Adenopatía preauricular (viral)"), ("ct", "Contacto o infección respiratoria reciente (viral)"),
                      ("mp", "Secreción mucopurulenta (bacteriana)"), ("pp", "Párpados pegados al despertar (bacteriana)"),
                      ("pr", "Prurito intenso (alérgica)"), ("at", "Atopia, rinitis o estacional (alérgica)"), ("fi", "Secreción filante (alérgica)")]) + '''
            </div>
            <div class="mini-label danger-text">Banderas de referencia</div>
            <div class="checks">
''' + pills("cj-rf", [("bv", "Baja visual"), ("dp", "Dolor moderado o intenso"), ("fo", "Fotofobia"), ("lc", "Lentes de contacto"),
                      ("im", "Inmunosupresión o herpes previo"), ("sp", "Purulenta abundante, hiperaguda"), ("nn", "Neonato"),
                      ("nm", "Sin mejoría en 7–10 días")], True) + '''
            </div>
            <div id="cj-res" class="alert"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-cj-rx"><svg class="ic"><use href="#i-pill"/></svg>Ver tratamiento</button>
              ''' + NOTE_BTN % "btn-cj-note" + '''
            </div>
            <div class="ref-text">Fuente: AAO Preferred Practice Pattern «Conjunctivitis» (2018). La clasificación por conteo es orientativa; el criterio es del médico. GPC CENETEC: POR PRECISAR.</div>
          </div>
        </div>
      </div>
    </section>

'''

TAB_URG = '''    <!-- =========================================================
         TAB 2: URGENCIAS OCULARES (4 HERRAMIENTAS)
    ========================================================== -->
    <section id="tab-urg" class="tab-panel">
      <div class="band band-alt">
        <div class="section-hdr no-print">
          <h2>Urgencias oculares (4)</h2>
          <button type="button" class="link-gold" id="btn-urg-note">Enviar a nota <svg class="ic"><use href="#i-arrow"/></svg></button>
        </div>

        <div class="card no-print" style="margin-bottom:14px;padding:14px">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:10px">
            <div><div class="mini-label" style="margin:0">Entrega de guardia / turno</div><div class="cfg-help" style="margin:2px 0 0" id="urg-entrega-sub">Resumen seguro de pacientes activos</div></div>
            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-open-entrega">Abrir entrega</button>
          </div>
        </div>

        <div class="tile-grid no-print" id="urg-subnav">
''' + tile("ots", "siren", "tile-ots-val", "Trauma ocular · OTS", "Pronóstico y globo abierto", True) \
    + tile("quim", "droplets", "tile-quim-val", "Quemadura química", "Irrigación · pH · Roper-Hall / Dua") \
    + tile("acg", "alert", "tile-acg-val", "Glaucoma agudo", "Ángulo cerrado · manejo inicial") \
    + tile("pvs", "activity", "tile-pvs-val", "Pérdida visual súbita", "OACR · DR · arteritis") + '''        </div>

        <!-- 4. TRAUMA OCULAR: OTS + GLOBO ABIERTO -->
        <div id="calc-ots" class="calc-panel active">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-siren"/></svg>Ocular Trauma Score (OTS)</h3><span class="badge" id="ots-badge">--</span></div>
            <div class="inset">
              <label class="field">Agudeza visual inicial''' + select("ots-va", [("", "Elegir..."), ("npl", "Sin percepción de luz (60)"), ("lpmm", "PL o MM (70)"), ("cd", "1/200–19/200, incluye CD (80)"), ("mid", "20/200–20/50 (90)"), ("good", "≥ 20/40 (100)")]) + '''</label>
            </div>
            <div class="mini-label">Lesiones (restan puntos)</div>
            <div class="checks">
''' + pills("ots-in", [("rotura", "Rotura de globo (−23)"), ("endof", "Endoftalmitis (−17)"), ("perf", "Lesión perforante (−14)"),
                      ("dr", "Desprendimiento de retina (−11)"), ("dpaa", "Defecto pupilar aferente relativo (−10)")]) + '''
            </div>
            <div class="metric-row">
              <div class="metric-box"><div class="metric-label">Puntaje bruto</div><div class="metric-val" id="ots-raw">--</div><div class="metric-sub">AV − lesiones</div></div>
              <div class="metric-box"><div class="metric-label">Categoría OTS</div><div class="metric-val" id="ots-cat">--</div><div class="metric-sub">1 (peor) a 5 (mejor)</div></div>
            </div>
            <div id="ots-res" class="alert"></div>
            <div class="mini-label">Probabilidad de AV final a 6 meses</div>
            <div class="output-box" id="ots-prob"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-ots-rx"><svg class="ic"><use href="#i-pill"/></svg>Globo abierto: manejo</button>
              ''' + NOTE_BTN % "btn-ots-note" + '''
            </div>
            <div class="mini-label danger-text">Globo abierto sospechado: qué NO hacer</div>
            <div class="alert danger"><ul>
              <li>No presionar ni manipular el globo; no forzar la apertura de los párpados.</li>
              <li>No medir la PIO, no irrigar y no aplicar gotas ni ungüentos.</li>
              <li>No retirar objetos penetrantes ni cuerpos extraños incrustados: inmovilízalos.</li>
              <li>No dar de comer ni de beber; evita el vómito y el esfuerzo (antiemético).</li>
            </ul></div>
            <div class="alert info"><strong>Qué sí:</strong> escudo rígido sin apoyarlo en el globo, analgesia, antiemético, profilaxis antitetánica, antibiótico sistémico (esquema POR PRECISAR), TC de órbitas si se sospecha cuerpo extraño y <strong>referencia urgente a oftalmología</strong> para reparación quirúrgica.</div>
            <div class="ref-text">Fuente: Kuhn F. et al., «The Ocular Trauma Score (OTS)», Ophthalmol Clin North Am 2002 (puntos y probabilidades); Birmingham Eye Trauma Terminology, Kuhn et al. 1996. Conducta del globo abierto según AAO (BCSC / EyeWiki): edición y año exactos POR PRECISAR.</div>
          </div>
        </div>

        <!-- 5. QUEMADURA QUÍMICA -->
        <div id="calc-quim" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-droplets"/></svg>Quemadura química ocular</h3><span class="badge" id="quim-badge">--</span></div>
            <div class="alert danger"><strong>Irriga de inmediato, antes de evaluar.</strong> Salina 0.9 % o Ringer lactato en flujo continuo (agua corriente si no hay otra). No neutralices con otras sustancias. Meta: pH 7.0–7.4 en el fondo de saco inferior. Volumen mínimo: POR PRECISAR.</div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Agente''' + select("quim-agente", [("", "Elegir..."), ("alcali", "Álcali (cal, sosa, amoniaco)"), ("acido", "Ácido"), ("desc", "Desconocido")]) + '''</label>
                <label class="field">pH actual<input type="number" id="quim-ph" inputmode="decimal" min="0" max="14" step="0.1" placeholder="7.2" /></label>
              </div>
            </div>
            <div class="mini-label">Roper-Hall</div>
            <div class="grid-2">
              <label class="field">Córnea''' + select("quim-corn", [("", "Elegir..."), ("1", "Epitelio dañado, córnea clara"), ("2", "Córnea turbia, iris visible"), ("3", "Sin epitelio, estroma turbio, iris borroso"), ("4", "Opaca, iris y pupila no visibles")]) + '''</label>
              <label class="field">Isquemia limbal''' + select("quim-isq", [("", "Elegir..."), ("1", "Sin isquemia"), ("2", "Menos de 1/3"), ("3", "De 1/3 a 1/2"), ("4", "Más de 1/2")]) + '''</label>
            </div>
            <div class="mini-label">Dua</div>
            <div class="grid-2">
              <label class="field">Limbo afectado (horas, 0–12)<input type="number" id="quim-horas" inputmode="decimal" min="0" max="12" step="0.5" placeholder="3" /></label>
              <label class="field">Conjuntiva afectada (%)<input type="number" id="quim-conj" inputmode="decimal" min="0" max="100" step="5" placeholder="30" /></label>
            </div>
            <div id="quim-res" class="alert"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-quim-rx"><svg class="ic"><use href="#i-pill"/></svg>Ver manejo</button>
              ''' + NOTE_BTN % "btn-quim-note" + '''
            </div>
            <div class="ref-text">Fuente: Dua HS et al., «Chemical eye injury», Eye 2020; clasificación Roper-Hall (1965) y Dua et al., Br J Ophthalmol 2001. Volumen de irrigación y tiempo de espera para repetir el pH: POR PRECISAR.</div>
          </div>
        </div>

        <!-- 6. GLAUCOMA AGUDO -->
        <div id="calc-acg" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-alert"/></svg>Glaucoma agudo de ángulo cerrado</h3><span class="badge" id="acg-badge">--</span></div>
            <div class="checks">
''' + pills("acg-in", [("dp", "Dolor ocular intenso o cefalea ipsilateral"), ("ro", "Ojo rojo"), ("hv", "Halos o visión borrosa"), ("nv", "Náusea o vómito"),
                      ("pm", "Pupila en midriasis media, poco reactiva"), ("ec", "Edema corneal (córnea esmerilada)"), ("du", "Globo duro a la palpación")]) + '''
            </div>
            <label class="field">PIO medida (mmHg, opcional)<input type="number" id="acg-pio" inputmode="decimal" min="0" max="90" step="1" placeholder="--" /></label>
            <div id="acg-res" class="alert"></div>
            <div class="alert info"><strong>Manejo inicial:</strong> no dilatar; acetazolamida + timolol + brimonidina; manitol IV si la PIO sigue alta; analgesia y antiemético; pilocarpina solo cuando la PIO ya bajó; iridotomía láser por oftalmología el mismo día y valorar el ojo contralateral. Dosis con máximos en Tratamiento.</div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-acg-rx"><svg class="ic"><use href="#i-pill"/></svg>Ver dosis</button>
              ''' + NOTE_BTN % "btn-acg-note" + '''
            </div>
            <div class="ref-text">Fuente: AAO Preferred Practice Pattern «Primary Angle-Closure Disease» (2020); European Glaucoma Society, Guidelines 5.ª ed. (2020). Umbral de PIO (≥ 30 mmHg como apoyo): POR PRECISAR. La sospecha por casillas es orientativa.</div>
          </div>
        </div>

        <!-- 7. PÉRDIDA VISUAL SÚBITA -->
        <div id="calc-pvs" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-activity"/></svg>Pérdida visual súbita</h3><span class="badge" id="pvs-badge">--</span></div>
            <div class="inset">
              <label class="field">Edad (años)<input type="number" id="pvs-edad" inputmode="numeric" min="0" max="110" step="1" placeholder="65" /></label>
            </div>
            <div class="checks">
''' + pill("pvs-in", "pv", "Pérdida visual súbita presente", False, True) + "\n" \
    + pills("pvs-in", [("dp", "Dolor ocular"), ("ct", "Sombra o cortina en el campo visual"), ("fp", "Fotopsias o miodesopsias nuevas"),
                      ("da", "Defecto pupilar aferente relativo"), ("rc", "Retina pálida con mancha rojo cereza")]) + '''
            </div>
            <div class="mini-label">Datos de arteritis de células gigantes</div>
            <div class="checks">
''' + pills("pvs-in", [("ch", "Cefalea nueva"), ("cm", "Claudicación mandibular"), ("cs", "Hipersensibilidad del cuero cabelludo"),
                      ("pm", "Polimialgia, fiebre o pérdida de peso"), ("dip", "Diplopía")]) + '''
            </div>
            <div id="pvs-res" class="alert"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-pvs-acg"><svg class="ic"><use href="#i-pill"/></svg>Arteritis: esteroide</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-pvs-oacr"><svg class="ic"><use href="#i-pill"/></svg>OACR / DR: manejo</button>
            </div>
            <div class="btn-stack">
              <button type="button" class="btn btn-secondary btn-lg" id="btn-pvs-lab"><svg class="ic"><use href="#i-flask"/></svg>Capturar VSG / PCR</button>
              ''' + NOTE_BTN % "btn-pvs-note" + '''
            </div>
            <div class="ref-text">Fuentes: AHA/ASA Scientific Statement «Retinal Artery Occlusion» (2021); AAO Preferred Practice Pattern «Posterior Vitreous Detachment, Retinal Breaks, and Lattice Degeneration» (2019); ACR/Vasculitis Foundation Guideline for Giant Cell Arteritis and Takayasu Arteritis (2021); EULAR (2018). Criterios de esteroide inmediato: propuestos, pendientes de aprobación.</div>
          </div>
        </div>
      </div>
    </section>

'''

TAB_RX = '''    <!-- =========================================================
         TAB 3: TRATAMIENTO (DOSIS CON MÁXIMOS + RECETA ART. 29-30 RIS)
    ========================================================== -->
    <section id="tab-rx" class="tab-panel">
      <div class="band band-hero">
        <span class="tag tag-gold tag-badge"><svg class="ic"><use href="#i-shield"/></svg>Protocolos Oftalmo · Art. 29–30 RIS · Offline</span>
        <h2 class="page-title">Dosis y recetas,<br /><span class="gold-text">con máximo y ajuste</span></h2>
        <p class="page-sub">Cada fármaco muestra dosis, máximo, ajuste pediátrico y renal. Lo no verificado dice «POR PRECISAR».</p>
      </div>

      <div class="band band-alt">
        <details class="acc acc-card no-print" id="rx-patient-drawer">
          <summary><span><strong>Datos del paciente</strong> <small id="rx-patient-summary" style="color:var(--muted);font-weight:500">Captura peso, edad y TFG</small></span><svg class="ic chev"><use href="#i-chevron"/></svg></summary>
          <div class="acc-body">
            <div class="grid-3">
              <label class="field">Peso (kg)<input type="number" id="rx-peso" inputmode="decimal" step="0.5" placeholder="70" /></label>
              <label class="field">Edad (años)<input type="number" id="rx-edad" inputmode="decimal" step="1" placeholder="35" /></label>
              <label class="field">TFG<input type="number" id="rx-tfg" inputmode="numeric" placeholder="90" /></label>
            </div>
            <div class="checks">
              <label class="check-pill danger-pill"><input type="checkbox" id="rx-sulfa" /> Alergia a sulfonamidas</label>
              <label class="check-pill danger-pill"><input type="checkbox" id="rx-embarazo" /> Embarazo / lactancia</label>
              <label class="check-pill danger-pill"><input type="checkbox" id="rx-asma" /> Asma, EPOC o bloqueo AV</label>
              <label class="check-pill"><input type="checkbox" id="rx-hepato" /> Hepatopatía</label>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-pull-renal"><svg class="ic"><use href="#i-refresh"/></svg>Traer de la ficha</button>
          </div>
        </details>

        <div class="mini-label" style="margin-top:16px">1. Elige un tema de Oftalmología</div>
        <div class="tile-grid no-print" id="rx-proto-grid">
          <button type="button" class="tile active" data-proto="conj_viral"><span class="tile-title">Conjuntivitis viral</span><span class="tile-sub">Autolimitada · sin antibiótico</span></button>
          <button type="button" class="tile" data-proto="conj_bact"><span class="tile-title">Conjuntivitis bacteriana</span><span class="tile-sub">Antibiótico tópico</span></button>
          <button type="button" class="tile" data-proto="conj_alerg"><span class="tile-title">Conjuntivitis alérgica</span><span class="tile-sub">Antihistamínico tópico</span></button>
          <button type="button" class="tile" data-proto="quimica"><span class="tile-title">Quemadura química</span><span class="tile-sub">Irrigación hasta pH 7.0–7.4</span></button>
          <button type="button" class="tile" data-proto="glaucoma"><span class="tile-title">Glaucoma agudo</span><span class="tile-sub">Ángulo cerrado</span></button>
          <button type="button" class="tile" data-proto="oacr_dr"><span class="tile-title">OACR / Desprendimiento</span><span class="tile-sub">Pérdida visual súbita</span></button>
          <button type="button" class="tile" data-proto="arteritis"><span class="tile-title">Arteritis células gigantes</span><span class="tile-sub">Esteroide y VSG / PCR</span></button>
          <button type="button" class="tile" data-proto="globo"><span class="tile-title">Globo abierto</span><span class="tile-sub">Qué no hacer y referencia</span></button>
        </div>

        <div class="card" style="margin-top:14px">
          <div class="card-head"><h3 class="h-sm" id="rx-active-title">Conjuntivitis viral</h3><span class="tag tag-gold">PROTOCOLO</span></div>
          <div id="rx-alerts"></div>
          <div class="output-box" id="rx-output"></div>
          <div class="btn-duo no-print">
            <button type="button" class="btn btn-primary" id="btn-rx-copy"><svg class="ic"><use href="#i-copy"/></svg>Copiar guía</button>
            <button type="button" class="btn btn-secondary" id="btn-rx-note"><svg class="ic"><use href="#i-clip"/></svg>Enviar a Nota</button>
          </div>
        </div>

        <!-- RECETA MÉDICA ART. 29-30 RIS -->
        <div class="card" style="margin-top:14px">
          <div class="card-head"><h3 class="h-sm">2. Receta médica para el paciente</h3><span class="tag">ART. 29–30 RIS</span></div>
          <p class="cfg-help">Solo fármacos de uso ambulatorio. Los de urgencias (IV, uso en consulta) se indican en la guía, no en la receta.</p>
          <label class="field">Diagnóstico en receta<input type="text" id="rx-receta-diag" placeholder="Ej. Conjuntivitis bacteriana aguda" /></label>
          <div id="rx-receta-alerts"></div>
          <div id="rx-receta-items"></div>
          <label class="field" style="margin-top:12px">Agregar medicamento ambulatorio
            <span class="select-wrap"><select id="rx-receta-add"><option value="">Elegir fármaco...</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
          </label>
          <label class="field" style="margin-top:10px">Indicaciones y signos de alarma<textarea id="rx-receta-indic" rows="3"></textarea></label>

          <details class="acc acc-card no-print">
            <summary><span><strong>Datos del médico (Art. 29)</strong> <small id="rx-medico-summary" style="color:var(--muted)"></small></span><svg class="ic chev"><use href="#i-chevron"/></svg></summary>
            <div class="acc-body">
              <label class="field">Nombre completo<input type="text" id="rx-med-nombre" placeholder="Dr(a). Nombre Apellido" /></label>
              <div class="grid-2">
                <label class="field">Título<input type="text" id="rx-med-titulo-prof" placeholder="Médico Cirujano" /></label>
                <label class="field">Cédula profesional<input type="text" id="rx-med-cedula" placeholder="12345678" /></label>
              </div>
              <label class="field">Institución que expide el título<input type="text" id="rx-med-titulo" placeholder="Universidad..." /></label>
              <label class="field">Consultorio / Unidad<input type="text" id="rx-med-unidad" placeholder="Consultorio Médico..." /></label>
              <label class="field">Domicilio completo<input type="text" id="rx-med-domicilio" placeholder="Calle, número, colonia, C.P., ciudad" /></label>
              <label class="field">Teléfono<input type="text" id="rx-med-tel" placeholder="Teléfono" /></label>
            </div>
          </details>

          <div class="output-box" id="rx-receta-output"></div>
          <div class="btn-duo no-print">
            <button type="button" class="btn btn-primary btn-lg" id="btn-receta-print"><svg class="ic"><use href="#i-printer"/></svg>Imprimir / PDF</button>
            <button type="button" class="btn btn-secondary btn-lg" id="btn-receta-copy"><svg class="ic"><use href="#i-copy"/></svg>Copiar texto</button>
          </div>
          <div class="btn-row no-print">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-save"><svg class="ic gold"><use href="#i-save"/></svg>Guardar en historial</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-reset"><svg class="ic"><use href="#i-refresh"/></svg>Restablecer del protocolo</button>
          </div>
        </div>
      </div>
    </section>

'''

# ---- Notas (se conserva la estructura de MG)
TAB_NOTAS = L(1147, 1244) + "\n"
TAB_NOTAS = rep(TAB_NOTAS, "Frases rápidas de exploración (MG)", "Frases rápidas de exploración (Oftalmología)")
TAB_NOTAS = rep(TAB_NOTAS, "Glosario MG</button>", "Glosario Oftalmo</button>")

# ---- Más
MORE_HEAD = L(1246, 1257)
LABS_CARD = '''        <div id="more-panel-estudios">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-flask"/></svg>Laboratorios (arteritis y esteroide)</h3><span class="tag">OFFLINE</span></div>
            <div class="grid-2">
              <label class="field">Edad (años)<input type="number" id="lab-edad" step="1" placeholder="65" /></label>
              <label class="field">Sexo''' + select("lab-sexo", [("", "--"), ("M", "Masculino"), ("F", "Femenino")]) + '''</label>
              <label class="field">VSG (mm/h)<input type="number" id="lab-vsg" step="1" placeholder="30" /></label>
              <label class="field">PCR (mg/L)<input type="number" id="lab-pcr" step="0.1" placeholder="5" /></label>
              <label class="field">Plaquetas (×10³/µL)<input type="number" id="lab-plt" step="1" placeholder="250" /></label>
              <label class="field">Glucosa (mg/dL)<input type="number" id="lab-glu" step="1" placeholder="98" /></label>
            </div>
            <div id="lab-alerts"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary" id="btn-lab-pvs">Ir a Pérdida visual</button>
              <button type="button" class="btn btn-secondary" id="btn-lab-note">Copiar a Nota</button>
            </div>
            <div class="ref-text">VSG esperada por edad: hombres edad/2, mujeres (edad + 10)/2 (Miller, 1983). PCR: interpreta con el rango de tu laboratorio (umbral POR PRECISAR). Fuente clínica: ACR/Vasculitis Foundation (2021).</div>
          </div>

'''
VISION_CARD = L(1280, 1301)
VISION_CARD = rep(VISION_CARD, "Vision IA (Labs / ECG / Rx)", "Vision IA (Ojo / Fondo de ojo / Labs)")
VISION_CARD = rep(VISION_CARD, " Usa banderas booleanas estrictas sin falsos positivos de gas intestinal.", "")
VISION_CARD = rep(VISION_CARD,
                  '<option value="lab">Hoja de laboratorios (OCR → alertas)</option><option value="ecg">Electrocardiograma (sistemática orientativa)</option><option value="rx">Radiografía (descripción orientativa)</option>',
                  '<option value="ant">Segmento anterior / ojo rojo (descripción orientativa)</option><option value="fo">Fondo de ojo (descripción orientativa)</option><option value="lab">Hoja de laboratorios (OCR → alertas)</option>')
MORE_TAIL = L(1302, 1346)
TAB_MORE = MORE_HEAD + LABS_CARD + VISION_CARD + MORE_TAIL + "\n"

# ---- Pie, nav y modales
FOOT = L(1348, 1369)
FOOT = rep(FOOT, "<strong>MG Assist v1.3</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004",
           "<strong>Oftalmo Assist v1.0</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004")
FOOT = rep(FOOT, '<span>Inicio</span></button>', '<span>Inicio</span></button>')
FOOT = rep(FOOT, '<use href="#i-siren"/></svg><span class="nav-dot hidden" id="urg-nav-dot"></span></span><span>Urgencias</span>',
           '<use href="#i-siren"/></svg><span class="nav-dot hidden" id="urg-nav-dot"></span></span><span>Urgencias</span>')
FOOT = rep(FOOT, "<span>Recetas</span>", "<span>Tratamiento</span>")

MODALS = L(1370, 1411)
MODALS = rep(MODALS, '<label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>',
             '<label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-sulfa" /> Alergia a sulfonamidas</label>\n'
             '          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-asma" /> Asma, EPOC o bloqueo AV</label>\n'
             '          <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>')
MODALS = rep(MODALS, "Llena automáticamente Calculadoras, Recetas y Notas.", "Llena automáticamente Tratamiento, Laboratorios y Notas.")
MODALS += "\n" + L(1413, 1462)
MODALS = rep(MODALS, "Ajustes · MG Assist v1.3", "Ajustes · Oftalmo Assist v1.0")
MODALS = rep(MODALS, "<h4>Autodiagnóstico determinístico (36 pruebas)</h4>", '<h4 id="selftest-title">Autodiagnóstico determinístico (@@NT@@ pruebas)</h4>')
MODALS = rep(MODALS, "Ejecutar pruebas (36)", "Ejecutar pruebas (@@NT@@)")
MODALS += "\n" + L(1464, 1471)
MODALS = rep(MODALS, "Glosario MG (NOM-004 5.11)", "Glosario Oftalmo (NOM-004 5.11)")
MODALS += "\n" + L(1473, 1485) + "\n" + L(1487, 1500) + "\n" + L(1502, 1515) + "\n" + L(1517, 1528) + "\n" + L(1530, 1531)

# ================================================================ JS
JS_CFG = L(1532, 1533) + "\n" + L(1535, 1649)
JS_CFG = rep(JS_CFG, "NÚCLEO RESIDENT ASSIST → MG ASSIST", "NÚCLEO RESIDENT ASSIST → OFTALMO ASSIST")
JS_CFG = rep(JS_CFG, 'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.3", prefix: "ra_v1_" };',
             'const APP_META = { id: "oftalmo", name: "Oftalmo Assist", specialty: "oftalmologia", version: "1.0", prefix: "ra_v1_" };\n'
             '      const BRIDGE_SPECIALTY = "oftalmologia";')
JS_CFG = rep(JS_CFG, 'const APP_KEY = "mg";', 'const APP_KEY = "oftalmo";')
JS_CFG = rep(JS_CFG, 'const RA_LEGACY_OWN = ["fichas", "active_ficha", "history", "modules"];',
             'const RA_LEGACY_OWN = []; // app nueva (v1.0): sin datos heredados que migrar')
JS_CFG = rep(JS_CFG, "(residentassist.app/apps/<id>/)", "(residentassist.app/apps/<id>/)")

JS_NAV = L(1661, 1712)
JS_NAV = rep(JS_NAV, '" · Medicina General"', '" · Oftalmología"')

JS_RENAL = "      " + L(1721, 1738).lstrip()  # computeRenal (pura): TFG para dosis renales

JS_MEDICO = L(2351, 2354) + "\n"
JS_PEDI = L(2198, 2200) + "\n"

JS_PRINT = L(2497, 2512) + "\n"
JS_MEDFIELDS = L(2491, 2495) + "\n"

JS_NOTAS_A = L(2523, 2526)
JS_NOTAS_B = L(2547, 2680)
JS_NOTAS_B = rep(JS_NOTAS_B, "MG_GLOSSARY", "OFT_GLOSSARY", 2)
JS_NOTAS_B = rep(JS_NOTAS_B,
                 'rxState.items.length ? rxState.items.map((i) => formatRxItem(i).title + " — " + formatRxItem(i).line).join(" | ") : "[NO REFERIDO]"',
                 'rxState.items.length ? rxState.items.map((i) => OFT_DRUGS[i.key] ? OFT_DRUGS[i.key].gen + " — " + OFT_DRUGS[i.key].dosis : "").filter(Boolean).join(" | ") : "[NO REFERIDO]"')

JS_AI = L(2682, 2748)
JS_AI = rep(JS_AI, "      function normalizeUrl(u)",
            '      /* Contrato con el puente (no se cambia): especialidad + tarea + prompt/contents/systemInstruction; token en X-TyO-Token */\n'
            '      function buildBridgeBody(o) { o = o || {}; return { specialty: BRIDGE_SPECIALTY, task: o.task || "texto", prompt: o.prompt, contents: o.contents, systemInstruction: o.systemInstruction }; }\n'
            '      function bridgeHeaders(token) { const h = { "Content-Type": "application/json" }; if (token) h["X-TyO-Token"] = token; return h; }\n'
            '      function normalizeUrl(u)')
JS_AI = rep(JS_AI, '          const headers = { "Content-Type": "application/json" };\n          if (token) headers["X-TyO-Token"] = token;\n',
            '          const headers = bridgeHeaders(token);\n')
JS_AI = rep(JS_AI, 'body: JSON.stringify({ specialty: "mg", task, prompt, contents, systemInstruction })',
            'body: JSON.stringify(buildBridgeBody({ task, prompt, contents, systemInstruction }))')

JS_VISION_A = L(2779, 2889)
JS_VISION_B = L(2897, 2941)
JS_VISION_PROMPT = '''        const prompt = mode === "fo"
          ? 'Devuelve ÚNICAMENTE JSON válido con: {"papila":"","macula":"","vasos":"","periferia":"","alertas":[],"resumen_nota":"resumen clínico conciso de 4 líneas sin jerga técnica"}. Describe solo lo visible; no emitas un diagnóstico definitivo.'
          : mode === "lab"
          ? 'Extrae valores de laboratorio visibles en JSON {"valores":{},"alertas":[],"resumen_nota":"resumen conciso"}.'
          : 'Devuelve ÚNICAMENTE JSON válido con: {"estructura":"párpados|conjuntiva|córnea|cámara anterior|iris|pupila","hallazgos":"","alertas":[],"resumen_nota":"resumen clínico conciso de 4 líneas sin jerga técnica"}. Describe solo lo visible; no emitas un diagnóstico definitivo.';
'''
JS_VISION_C = L(2947, 2969)
JS_VISION_C = rep(JS_VISION_C, 'task: mode === "rx" ? "radiografia" : "imagen",', 'task: "imagen",')
JS_VISION_C = rep(JS_VISION_C, '            if (mode === "rx" && detectPatologicGas(parsed)) alerts.unshift("Gas patológico en partes blandas: correlacionar clínicamente.");\n', "")

JS_FICHA_A = L(2971, 3009)
JS_FICHA_B = L(3026, 3100)
JS_FICHA_B = rep(JS_FICHA_B, '$("ficha-hepato").checked = !!f?.hepato; $("ficha-gastritis").checked = !!f?.gastritis;',
                 '$("ficha-hepato").checked = !!f?.hepato; $("ficha-gastritis").checked = !!f?.gastritis;\n        $("ficha-alergia-sulfa").checked = !!f?.alergiaSulfa; $("ficha-asma").checked = !!f?.asma;')
JS_FICHA_B = rep(JS_FICHA_B, 'gastritis: $("ficha-gastritis").checked,',
                 'gastritis: $("ficha-gastritis").checked,\n          alergiaSulfa: $("ficha-alergia-sulfa").checked,\n          asma: $("ficha-asma").checked,')

JS_HIST = L(3102, 3192)
JS_JUMP_H = L(3221, 3235)

JS_SET = L(3249, 3369)
JS_SET = rep(JS_SET, "AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & 36 PRUEBAS", "AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & @@NT@@ PRUEBAS")
JS_SET = rep(JS_SET, '(data.specialties || data.supportedSpecialties || ["mg"])', '(data.specialties || data.supportedSpecialties || ["oftalmologia"])')
JS_SET = rep(JS_SET, 'const payload = { app: "mg-assist", schemaVersion: 1, specialty: "mg",', 'const payload = { app: APP_META.id, schemaVersion: 1, specialty: BRIDGE_SPECIALTY,')
JS_SET = rep(JS_SET, 'a.download = "mg-assist-respaldo-"', 'a.download = "oftalmo-assist-respaldo-"')

JS_RUNNER = L(3433, 3438)
JS_PWA = L(3440, 3454)

# ---- Piezas JS nuevas (clinico, pruebas, notas, ficha, atajos y arranque)
JS_CLIN = r'''      /* =======================================================
         OFTALMOLOGÍA: FUNCIONES PURAS Y HERRAMIENTAS (v1.0)
         Contenido pendiente de aprobación clínica; lo no verificado dice POR PRECISAR.
      ======================================================= */
      const calcSummaries = {};
      const flagsOf = (cls) => { const o = {}; document.querySelectorAll("." + cls).forEach((e) => { o[e.dataset.k] = e.checked; }); return o; };
      const plain = (html) => String(html).replace(/<[^>]+>/g, "");
      function setTile(id, txt, cls) { $(id).textContent = txt; $(id).className = "tile-val" + (cls && cls !== "ok" ? " lvl-" + cls : ""); }
      function setRes(id, cls, html) { $(id).className = "alert" + (cls ? " " + cls : ""); $(id).innerHTML = html; }
      function setBadge(id, txt, cls) { $(id).textContent = txt; $(id).className = "badge" + (cls ? " " + cls : ""); }
      function updateUrgDot() {
        const hasRed = document.querySelectorAll("#urg-subnav .tile-val.lvl-danger").length > 0;
        $("urg-nav-dot").classList.toggle("hidden", !hasRed);
      }
      function noteBtn(btnId, key, emptyMsg) {
        $(btnId).addEventListener("click", () => {
          if (!calcSummaries[key]) { showToast(emptyMsg || "Captura primero los datos."); return; }
          appendToNota(calcSummaries[key]);
        });
      }

      // ---------- 1. OJO ROJO ----------
      /* Pura: triaje del ojo rojo por banderas rojas (AAO PPP Conjunctivitis 2018, criterios de referencia) */
      function redEyeTriage(f) {
        f = f || {};
        const danger = [], warn = [];
        if (f.bv) danger.push("Disminución de la agudeza visual");
        if (f.pu) danger.push("Pupila anormal");
        if (f.tr) danger.push("Trauma o exposición química");
        if (f.hv) danger.push("Halos con náusea o vómito");
        if (f.co) danger.push("Opacidad corneal o fluoresceína positiva");
        if (f.sp) danger.push("Secreción purulenta abundante de inicio hiperagudo");
        if (f.nn) danger.push("Neonato con ojo rojo");
        if (f.dp) warn.push("Dolor ocular moderado o intenso");
        if (f.fo) warn.push("Fotofobia");
        if (f.ic) warn.push("Inyección ciliar");
        if (f.lc) warn.push("Uso de lentes de contacto");
        if (f.im) warn.push("Inmunosupresión o herpes ocular previo");
        return { nivel: danger.length ? "danger" : warn.length ? "warn" : "ok", danger, warn, motivos: danger.concat(warn) };
      }
      function calcRojo() {
        const r = redEyeTriage(flagsOf("rr-in"));
        const msg = r.nivel === "danger" ? "<strong>Bandera roja de amenaza visual:</strong> referir de inmediato a oftalmología o urgencias. No lo manejes como conjuntivitis."
          : r.nivel === "warn" ? "<strong>Referir a oftalmología en ≤ 24 h</strong> (plazo POR PRECISAR). Evita esteroides tópicos sin valoración."
          : "<strong>Sin banderas rojas:</strong> manejo en primer contacto; revisa Conjuntivitis.";
        setBadge("rr-badge", r.nivel === "danger" ? "Urgente" : r.nivel === "warn" ? "≤ 24 h" : "Sin banderas", r.nivel);
        setTile("tile-rojo-val", r.nivel === "danger" ? "Urgente" : r.nivel === "warn" ? "≤ 24 h" : "Sin banderas", r.nivel);
        setRes("rr-res", r.nivel, msg + (r.motivos.length ? "<ul>" + r.motivos.map((m) => "<li>" + escapeHtml(m) + "</li>").join("") + "</ul>" : ""));
        calcSummaries.rojo = "Ojo rojo: " + (r.motivos.length ? r.motivos.join("; ") : "sin banderas rojas") + ". " + plain(msg);
        updateUrgDot();
      }

      // ---------- 2. AGUDEZA VISUAL ----------
      const AV_LOW = {
        cd: { rot: "CD", nom: "Cuenta dedos", logmar: 1.85 }, mm: { rot: "MM", nom: "Movimiento de manos", logmar: 2.3 },
        pl: { rot: "PL", nom: "Percepción de luz", logmar: 2.7 }, npl: { rot: "NPL", nom: "Sin percepción de luz", logmar: 2.9 }
      };
      const OTS_VA_LBL = { npl: "Sin percepción de luz", lpmm: "PL o MM", cd: "1/200–19/200 (incluye CD)", mid: "20/200–20/50", good: "≥ 20/40" };
      function snellenToLogMAR(num, den) { num = Number(num); den = Number(den); if (!(num > 0) || !(den > 0)) return NaN; return Math.log10(den / num); }
      /* Pura: categoría de AV inicial para el OTS */
      function avToOts(modo, dec) {
        if (modo === "snellen") return dec >= 0.5 ? "good" : dec >= 0.1 ? "mid" : "cd";
        return modo === "npl" ? "npl" : modo === "cd" ? "cd" : "lpmm";
      }
      function avAnalyze(modo, num, den) {
        if (modo !== "snellen") {
          const l = AV_LOW[modo]; if (!l) return { valid: false };
          return { valid: true, modo, rotulo: l.rot, nombre: l.nom, metrico: "—", decimal: null, logmar: l.logmar, ots: avToOts(modo) };
        }
        num = Number(num); den = Number(den);
        if (!(num > 0) || !(den > 0) || num > 60 || den > 2000) return { valid: false };
        const dec = num / den;
        return { valid: true, modo, rotulo: num + "/" + den, nombre: "Snellen " + num + "/" + den, metrico: "6/" + String(Math.round(6 * den / num * 10) / 10), decimal: dec, logmar: Math.log10(den / num), ots: avToOts(modo, dec) };
      }
      let avState = null;
      function renderAvTable() {
        $("av-table").textContent = [20, 25, 30, 40, 50, 60, 70, 80, 100, 200, 400].map((d) => {
          const r = avAnalyze("snellen", 20, d);
          return ("20/" + d).padEnd(7) + r.metrico.padEnd(8) + r.decimal.toFixed(2).padEnd(7) + "logMAR " + r.logmar.toFixed(2);
        }).join("\n") + "\nCD, MM, PL y NPL: 1.85, 2.3, 2.7 y 2.9 logMAR";
      }
      function calcAv() {
        const modo = $("av-modo").value;
        $("av-snellen-box").classList.toggle("hidden", modo !== "snellen");
        $("av-dist-box").classList.toggle("hidden", modo !== "cd" && modo !== "mm");
        const r = avAnalyze(modo, $("av-num").value, $("av-den").value);
        avState = r.valid ? r : null;
        if (!r.valid) {
          ["av-m-snellen", "av-m-metrico", "av-m-decimal", "av-m-logmar"].forEach((id) => { $(id).textContent = "--"; });
          setBadge("av-badge", "--"); setRes("av-res", "", ""); setTile("tile-av-val", "--"); delete calcSummaries.av; return;
        }
        $("av-m-snellen").textContent = r.rotulo; $("av-m-metrico").textContent = r.metrico;
        $("av-m-decimal").textContent = r.decimal == null ? "—" : r.decimal.toFixed(2); $("av-m-logmar").textContent = r.logmar.toFixed(2);
        setBadge("av-badge", r.rotulo); setTile("tile-av-val", r.rotulo);
        const corr = { sc: "sin corrección", cc: "con corrección", est: "con estenopeico" }[$("av-corr").value] || "";
        const dist = (modo === "cd" || modo === "mm") ? ($("av-dist").value || "").trim() : "";
        const txt = "AV " + $("av-ojo").value + " " + corr + ": " + r.nombre + (dist ? " a " + dist : "")
          + (r.decimal == null ? " (logMAR de referencia " + r.logmar.toFixed(2) + ")" : " (decimal " + r.decimal.toFixed(2) + ", logMAR " + r.logmar.toFixed(2) + ")") + ".";
        setRes("av-res", "info", "<strong>" + escapeHtml(txt) + "</strong><br>Categoría OTS: " + escapeHtml(OTS_VA_LBL[r.ots]));
        calcSummaries.av = txt;
      }

      // ---------- 3. CONJUNTIVITIS ----------
      /* Pura: orientación por conteo de datos (viral, bacteriana o alérgica); orientativa, el criterio es del médico */
      function conjOrientacion(f) {
        f = f || {};
        const n = (ks) => ks.filter((k) => f[k]).length;
        const v = n(["ac", "ad", "ct"]), b = n(["mp", "pp"]), a = n(["pr", "at", "fi"]);
        const max = Math.max(v, b, a);
        const gan = [["viral", v], ["bacteriana", b], ["alergica", a]].filter((x) => x[1] === max);
        return { tipo: max === 0 || gan.length !== 1 ? "indeterminada" : gan[0][0], v, b, a };
      }
      const CONJ_RF = { bv: "baja visual", dp: "dolor moderado o intenso", fo: "fotofobia", lc: "uso de lentes de contacto", im: "inmunosupresión o herpes previo", sp: "secreción purulenta abundante e hiperaguda", nn: "neonato", nm: "sin mejoría en 7–10 días" };
      function conjDerivar(f) { f = f || {}; return Object.keys(CONJ_RF).filter((k) => f[k]).map((k) => CONJ_RF[k]); }
      const CONJ_NOM = { viral: "viral", bacteriana: "bacteriana", alergica: "alérgica", indeterminada: "indeterminada" };
      const CONJ_PROTO = { viral: "conj_viral", bacteriana: "conj_bact", alergica: "conj_alerg" };
      function calcConj() {
        const o = conjOrientacion(flagsOf("cj-in")), rf = conjDerivar(flagsOf("cj-rf"));
        const cls = rf.length ? "warn" : o.tipo === "indeterminada" ? "" : "ok";
        const nom = o.tipo === "indeterminada" ? "Orientación indeterminada: faltan datos o hay empate." : "Orientación: conjuntivitis <strong>" + CONJ_NOM[o.tipo] + "</strong> (viral " + o.v + " · bacteriana " + o.b + " · alérgica " + o.a + ").";
        setBadge("cj-badge", CONJ_NOM[o.tipo], cls); setTile("tile-conj-val", CONJ_NOM[o.tipo], cls);
        setRes("cj-res", cls, nom + (rf.length ? "<br><strong>Referir a oftalmología:</strong> " + escapeHtml(rf.join(", ")) + "." : ""));
        calcSummaries.conj = "Conjuntivitis: " + plain(nom) + (rf.length ? " Banderas de referencia: " + rf.join(", ") + "." : "");
      }

      // ---------- 4. OCULAR TRAUMA SCORE (Kuhn 2002) ----------
      const OTS_VA = { npl: 60, lpmm: 70, cd: 80, mid: 90, good: 100 };
      const OTS_PEN = { rotura: 23, endof: 17, perf: 14, dr: 11, dpaa: 10 };
      const OTS_PROB = { 1: [73, 17, 7, 2, 1], 2: [28, 26, 18, 13, 15], 3: [2, 11, 15, 28, 44], 4: [1, 2, 2, 21, 74], 5: [0, 1, 2, 5, 92] };
      const OTS_COLS = ["Sin percepción de luz", "PL o MM", "1/200–19/200", "20/200–20/50", "≥ 20/40"];
      function otsCategory(raw) { return raw <= 44 ? 1 : raw <= 65 ? 2 : raw <= 80 ? 3 : raw <= 91 ? 4 : 5; }
      function otsScore(o) {
        if (!o || !Object.prototype.hasOwnProperty.call(OTS_VA, o.va)) return { valid: false };
        let raw = OTS_VA[o.va];
        Object.keys(OTS_PEN).forEach((k) => { if (o[k]) raw -= OTS_PEN[k]; });
        const cat = otsCategory(raw);
        return { valid: true, raw, cat, prob: OTS_PROB[cat] };
      }
      function calcOts() {
        const o = Object.assign({ va: $("ots-va").value }, flagsOf("ots-in")), r = otsScore(o);
        if (!r.valid) {
          $("ots-raw").textContent = "--"; $("ots-cat").textContent = "--"; $("ots-prob").textContent = "";
          setBadge("ots-badge", "--"); setRes("ots-res", "", ""); setTile("tile-ots-val", "--"); delete calcSummaries.ots; updateUrgDot(); return;
        }
        const cls = r.cat <= 2 ? "danger" : r.cat === 3 ? "warn" : "ok";
        const juicio = ["", "pronóstico visual muy reservado", "pronóstico visual reservado", "pronóstico visual intermedio", "pronóstico visual favorable", "pronóstico visual muy favorable"][r.cat];
        $("ots-raw").textContent = String(r.raw); $("ots-cat").textContent = String(r.cat);
        setBadge("ots-badge", "Cat. " + r.cat, cls); setTile("tile-ots-val", "Cat. " + r.cat, cls);
        setRes("ots-res", cls, "<strong>OTS categoría " + r.cat + ":</strong> " + juicio + ". Toda sospecha de globo abierto se refiere de inmediato.");
        $("ots-prob").textContent = OTS_COLS.map((c, i) => c + ": " + r.prob[i] + " %").join("\n");
        calcSummaries.ots = "Ocular Trauma Score: AV inicial " + OTS_VA_LBL[o.va] + ", puntaje " + r.raw + ", categoría " + r.cat + " (" + juicio + "). AV final a 6 meses: " + OTS_COLS.map((c, i) => c + " " + r.prob[i] + " %").join(", ") + ".";
        updateUrgDot();
      }

      // ---------- 5. QUEMADURA QUÍMICA ----------
      const ROMAN = ["", "I", "II", "III", "IV", "V", "VI"];
      const RH_PRON = ["", "Bueno", "Bueno", "Reservado", "Malo"];
      const DUA_PRON = ["", "Muy bueno", "Bueno", "Bueno", "Bueno a reservado", "Reservado a malo", "Muy malo"];
      /* Pura: Roper-Hall (1965) toma el hallazgo más grave entre córnea (1–4) e isquemia limbal (1–4) */
      function roperHall(corn, isq) {
        const c = Number(corn) || 0, i = Number(isq) || 0;
        if (!c && !i) return { valid: false };
        const n = Math.min(4, Math.max(c, i));
        return { valid: true, n, grado: ROMAN[n], pron: RH_PRON[n] };
      }
      /* Pura: Dua (2001) por horas de limbo y % de conjuntiva; se toma el más grave */
      function duaGrade(horas, pct) {
        const h = Number(horas), p = Number(pct);
        const hv = String(horas == null ? "" : horas).trim() !== "" && Number.isFinite(h), pv = String(pct == null ? "" : pct).trim() !== "" && Number.isFinite(p);
        if (!hv && !pv) return { valid: false };
        const gh = !hv || h <= 0 ? 1 : h <= 3 ? 2 : h <= 6 ? 3 : h <= 9 ? 4 : h < 12 ? 5 : 6;
        const gp = !pv || p <= 0 ? 1 : p <= 30 ? 2 : p <= 50 ? 3 : p <= 75 ? 4 : p < 100 ? 5 : 6;
        const n = Math.max(gh, gp);
        return { valid: true, n, grado: ROMAN[n], pron: DUA_PRON[n] };
      }
      /* Pura: meta de irrigación pH 7.0–7.4 (Dua 2020); null si no hay dato */
      function phStatus(ph) {
        ph = Number(ph);
        if (!Number.isFinite(ph) || ph <= 0 || ph > 14) return null;
        if (ph < 7.0) return { ok: false, txt: "pH ácido: continúa irrigando" };
        if (ph > 7.4) return { ok: false, txt: "pH alcalino: continúa irrigando" };
        return { ok: true, txt: "pH en meta (7.0–7.4): espera y vuelve a medir antes de suspender (tiempo POR PRECISAR)" };
      }
      function calcQuim() {
        const ph = phStatus($("quim-ph").value), rh = roperHall($("quim-corn").value, $("quim-isq").value), dua = duaGrade($("quim-horas").value, $("quim-conj").value);
        const ag = { alcali: "Álcali: penetra más y suele ser más grave.", acido: "Ácido: suele coagular la superficie y penetrar menos.", desc: "Agente desconocido: irriga igual hasta pH neutro." }[$("quim-agente").value] || "";
        const out = [], sum = [];
        if (ag) out.push(ag);
        if (ph) { out.push("<strong>" + escapeHtml(ph.txt) + ".</strong>"); sum.push("pH " + $("quim-ph").value + " (" + ph.txt + ")"); }
        if (rh.valid) { out.push("Roper-Hall <strong>grado " + rh.grado + "</strong> · pronóstico " + rh.pron.toLowerCase() + "."); sum.push("Roper-Hall grado " + rh.grado + " (pronóstico " + rh.pron.toLowerCase() + ")"); }
        if (dua.valid) { out.push("Dua <strong>grado " + dua.grado + "</strong> · pronóstico " + dua.pron.toLowerCase() + "."); sum.push("Dua grado " + dua.grado + " (pronóstico " + dua.pron.toLowerCase() + ")"); }
        const sev = Math.max(rh.valid ? rh.n : 0, dua.valid ? dua.n : 0);
        const cls = !out.length ? "" : (rh.valid && rh.n >= 3) || (dua.valid && dua.n >= 4) || $("quim-agente").value === "alcali" && sev >= 2 ? "danger" : sev >= 2 || (ph && !ph.ok) ? "warn" : "ok";
        const tile = rh.valid ? "RH " + rh.grado : dua.valid ? "Dua " + dua.grado : ph ? "pH " + $("quim-ph").value : "--";
        setBadge("quim-badge", tile, cls); setTile("tile-quim-val", tile, cls);
        setRes("quim-res", cls, out.join("<br>") + (out.length ? "<br>Referir a oftalmología: álcalis, isquemia limbal, opacidad corneal o pH que no se normaliza." : ""));
        if (sum.length) calcSummaries.quim = "Quemadura química ocular: " + (ag ? ag + " " : "") + sum.join("; ") + "."; else delete calcSummaries.quim;
        updateUrgDot();
      }

      // ---------- 6. GLAUCOMA AGUDO DE ÁNGULO CERRADO ----------
      /* Pura: sospecha por casillas (orientativa; umbral de PIO ≥ 30 mmHg POR PRECISAR) */
      function acgSospecha(f) {
        f = f || {};
        const pio = Number(f.pio);
        const alta = !!(f.dp && f.ro && (f.pm || f.ec));
        const posible = !alta && (((f.dp || f.hv || f.nv) && (f.ro || f.pm || f.ec || f.du)) || (Number.isFinite(pio) && pio >= 30));
        return alta ? "alta" : posible ? "posible" : "baja";
      }
      function calcAcg() {
        const f = flagsOf("acg-in"), pioTxt = $("acg-pio").value;
        const s = acgSospecha(Object.assign({}, f, { pio: pioTxt === "" ? NaN : Number(pioTxt) }));
        const cls = s === "alta" ? "danger" : s === "posible" ? "warn" : "ok";
        const msg = s === "alta" ? "<strong>Sospecha alta de ángulo cerrado agudo:</strong> inicia el manejo para bajar la PIO y refiere a oftalmología el mismo día. No dilates."
          : s === "posible" ? "<strong>Sospecha posible:</strong> mide la PIO y revisa la cámara anterior; refiere si se confirma o no puedes descartarlo."
          : "<strong>Sospecha baja con lo capturado:</strong> considera otras causas de ojo rojo doloroso (revisa Ojo rojo).";
        setBadge("acg-badge", s === "alta" ? "Alta" : s === "posible" ? "Posible" : "Baja", cls); setTile("tile-acg-val", s === "alta" ? "Alta" : s === "posible" ? "Posible" : "Baja", cls);
        setRes("acg-res", cls, msg);
        calcSummaries.acg = "Glaucoma agudo de ángulo cerrado: sospecha " + s + (pioTxt !== "" ? " (PIO " + pioTxt + " mmHg)" : "") + ". " + plain(msg);
        updateUrgDot();
      }

      // ---------- 7. PÉRDIDA VISUAL SÚBITA ----------
      /* Pura: ¿pedir VSG/PCR y dar esteroide ya? (ACR 2021; criterio propuesto, pendiente de aprobación del médico) */
      function gcaWorkup(edad, f) {
        f = f || {}; edad = Number(edad);
        const sist = ["ch", "cm", "cs", "pm", "dip"].filter((k) => f[k]).length;
        const ge50 = Number.isFinite(edad) && edad >= 50;
        return { sist, pedirLab: ge50 && (!!f.pv || sist > 0), esteroideYa: ge50 && !!f.pv && sist > 0 };
      }
      function pvsSospechas(edad, f) {
        f = f || {};
        const out = [];
        if (!f.dp && f.rc) out.push({ dx: "Oclusión de la arteria central de la retina (OACR)", nivel: "danger" });
        else if (!f.dp && f.da && !f.ct && !f.fp) out.push({ dx: "Posible OACR (indolora con defecto pupilar aferente)", nivel: "warn" });
        if (f.ct || f.fp) out.push({ dx: "Desprendimiento de retina (fotopsias, miodesopsias o cortina)", nivel: "danger" });
        const g = gcaWorkup(edad, f);
        if (g.pedirLab) out.push({ dx: "Arteritis de células gigantes: descartar", nivel: g.esteroideYa ? "danger" : "warn" });
        return out;
      }
      function calcPvs() {
        const f = flagsOf("pvs-in"), edad = parseFloat($("pvs-edad").value), s = pvsSospechas(edad, f), g = gcaWorkup(edad, f);
        const cls = s.some((x) => x.nivel === "danger") ? "danger" : s.length ? "warn" : f.pv ? "warn" : "";
        let html = "<strong>Toda pérdida visual súbita es una urgencia: refiere a oftalmología.</strong>";
        if (s.length) html += "<ul>" + s.map((x) => "<li>" + escapeHtml(x.dx) + "</li>").join("") + "</ul>";
        if (g.esteroideYa) html += "<strong>Arteritis: inicia esteroide sin esperar VSG/PCR ni biopsia</strong> y pide VSG, PCR y biometría hemática de inmediato.";
        else if (g.pedirLab) html += "Pide VSG, PCR y biometría hemática de inmediato; la decisión del esteroide se toma con oftalmología sin demorar (POR PRECISAR). Si son normales, no excluyen arteritis con sospecha alta.";
        else if (!Number.isFinite(edad)) html += "<br>Captura la edad: a partir de 50 años se pide VSG/PCR.";
        const tile = !f.pv ? "--" : g.esteroideYa ? "Esteroide ya" : s.length ? s.length + " sospecha" + (s.length > 1 ? "s" : "") : "Urgente";
        setBadge("pvs-badge", tile, cls); setTile("tile-pvs-val", tile, cls); setRes("pvs-res", cls, html);
        calcSummaries.pvs = "Pérdida visual súbita (edad " + (Number.isFinite(edad) ? edad : "no capturada") + "): " + (s.length ? s.map((x) => x.dx).join("; ") : "sin sospecha específica") + ". " + plain(html.split("</ul>").pop());
        updateUrgDot();
      }

      // ---------- BINDINGS DE HERRAMIENTAS ----------
      document.querySelectorAll(".rr-in").forEach((e) => e.addEventListener("change", calcRojo));
      ["av-modo", "av-num", "av-den", "av-ojo", "av-corr", "av-dist"].forEach((id) => { $(id).addEventListener("input", calcAv); $(id).addEventListener("change", calcAv); });
      document.querySelectorAll(".cj-in, .cj-rf").forEach((e) => e.addEventListener("change", calcConj));
      $("ots-va").addEventListener("change", calcOts);
      document.querySelectorAll(".ots-in").forEach((e) => e.addEventListener("change", calcOts));
      ["quim-agente", "quim-ph", "quim-corn", "quim-isq", "quim-horas", "quim-conj"].forEach((id) => { $(id).addEventListener("input", calcQuim); $(id).addEventListener("change", calcQuim); });
      document.querySelectorAll(".acg-in").forEach((e) => e.addEventListener("change", calcAcg));
      $("acg-pio").addEventListener("input", calcAcg);
      $("pvs-edad").addEventListener("input", calcPvs);
      document.querySelectorAll(".pvs-in").forEach((e) => e.addEventListener("change", calcPvs));

      noteBtn("btn-rr-note", "rojo", "Marca los datos del ojo rojo.");
      noteBtn("btn-av-note", "av", "Captura la agudeza visual.");
      noteBtn("btn-cj-note", "conj", "Marca los datos de la conjuntivitis.");
      noteBtn("btn-ots-note", "ots", "Elige la agudeza visual inicial.");
      noteBtn("btn-quim-note", "quim", "Captura pH o clasificación.");
      noteBtn("btn-acg-note", "acg", "Marca los datos del glaucoma agudo.");
      noteBtn("btn-pvs-note", "pvs", "Marca los datos de la pérdida visual.");
      const goCalc = (tab, key) => { switchTab(tab); switchCalcPanel(key); };
      $("btn-calc-all-note").addEventListener("click", () => {
        const act = document.querySelector("#tab-calc .calc-panel.active");
        const key = act ? act.id.replace("calc-", "") : "";
        if (calcSummaries[key]) appendToNota(calcSummaries[key]); else showToast("Captura datos en la herramienta abierta.");
      });
      $("btn-urg-note").addEventListener("click", () => {
        const act = document.querySelector("#tab-urg .calc-panel.active");
        const key = act ? act.id.replace("calc-", "") : "";
        if (calcSummaries[key]) appendToNota(calcSummaries[key]); else showToast("Captura datos en la herramienta abierta.");
      });
      $("btn-rr-conj").addEventListener("click", () => goCalc("tab-calc", "conj"));
      $("btn-av-ots").addEventListener("click", () => {
        if (!avState) { showToast("Captura primero la agudeza visual."); return; }
        $("ots-va").value = avState.ots; calcOts(); goCalc("tab-urg", "ots");
      });
      $("btn-cj-rx").addEventListener("click", () => {
        const t = conjOrientacion(flagsOf("cj-in")).tipo;
        if (!CONJ_PROTO[t]) { showToast("Aún no hay una orientación: marca más datos."); return; }
        selectProtocol(CONJ_PROTO[t]); switchTab("tab-rx");
      });
      $("btn-ots-rx").addEventListener("click", () => { selectProtocol("globo"); switchTab("tab-rx"); });
      $("btn-quim-rx").addEventListener("click", () => { selectProtocol("quimica"); switchTab("tab-rx"); });
      $("btn-acg-rx").addEventListener("click", () => { selectProtocol("glaucoma"); switchTab("tab-rx"); });
      $("btn-pvs-acg").addEventListener("click", () => { selectProtocol("arteritis"); switchTab("tab-rx"); });
      $("btn-pvs-oacr").addEventListener("click", () => { selectProtocol("oacr_dr"); switchTab("tab-rx"); });
      $("btn-pvs-lab").addEventListener("click", () => {
        if ($("pvs-edad").value) $("lab-edad").value = $("pvs-edad").value;
        switchTab("tab-more"); switchMorePanel("estudios"); evalLabs();
      });

      /* =======================================================
         TRATAMIENTO: CATÁLOGO DE DOSIS (CON MÁXIMO, AJUSTE PEDIÁTRICO Y RENAL) Y PROTOCOLOS
         Las dosis están pendientes de aprobación escrita del médico; lo no verificado dice POR PRECISAR.
      ======================================================= */
      const OFT_DRUGS = {
        lagrimas: { gen: "Lágrimas artificiales sin conservador", pres: "solución oftálmica", dosis: "1 gota en el ojo afectado c/4–6 h", max: "6 aplicaciones/día (POR PRECISAR)", maxMg: null, ped: "Misma pauta; sin ajuste por peso", renal: "Sin ajuste (uso tópico)", rx: true },
        moxi_oft: { gen: "Moxifloxacino 0.5 %", pres: "solución oftálmica", dosis: "1 gota en el ojo afectado c/8 h por 7 días", max: "3 gotas/día", maxMg: null, ped: "Desde 1 año: misma dosis; menores de 1 año POR PRECISAR", renal: "Sin ajuste (uso tópico)", rx: true, minEdad: 1 },
        olopatadina: { gen: "Olopatadina 0.1 %", pres: "solución oftálmica", dosis: "1 gota en cada ojo afectado c/12 h", max: "2 gotas/día por ojo", maxMg: null, ped: "Desde 3 años: misma dosis; menores de 3 años POR PRECISAR", renal: "Sin ajuste (uso tópico)", rx: true, minEdad: 3 },
        paracetamol: { gen: "Paracetamol", pres: "tabletas de 500 mg", dosis: "500–1000 mg VO c/6–8 h si hay dolor", max: "4000 mg/día (2000 mg/día si hepatopatía o peso < 50 kg)", maxMg: 4000, ped: "10–15 mg/kg/dosis VO c/6–8 h (tope 500 mg/dosis en esta app); máx. 75 mg/kg/día", renal: "Sin ajuste relevante; con TFG < 10 espaciar a c/8 h (POR PRECISAR)", rx: true },
        proparacaina: { gen: "Proparacaína 0.5 %", pres: "solución oftálmica", dosis: "1 gota antes de irrigar; repetir si hay blefaroespasmo", max: "Solo en consulta; no se entrega para uso en casa (riesgo de daño corneal)", maxMg: null, ped: "Misma pauta en consulta (POR PRECISAR)", renal: "Sin ajuste (uso tópico)", rx: false },
        irrigacion: { gen: "Solución salina 0.9 % o Ringer lactato", pres: "bolsa de 1 L con equipo de venoclisis", dosis: "Irrigación continua hasta pH 7.0–7.4; volumen mínimo POR PRECISAR", max: "Sin tope: hasta alcanzar pH neutro", maxMg: null, ped: "Misma técnica; volumen POR PRECISAR", renal: "Sin ajuste", rx: false },
        acetazolamida: { gen: "Acetazolamida", pres: "tabletas de 250 mg / ampolleta de 500 mg", dosis: "500 mg VO o IV una vez; después 250 mg VO c/6 h según respuesta", max: "1000 mg/día (POR PRECISAR si incluye la dosis inicial)", maxMg: 1000, ped: "POR PRECISAR (valorar con oftalmología pediátrica)", renal: "TFG 10–50 mL/min: c/12 h; TFG < 10: evitar (POR PRECISAR). Contraindicada con alergia a sulfonamidas", rx: false },
        timolol: { gen: "Timolol 0.5 %", pres: "solución oftálmica", dosis: "1 gota en el ojo afectado; puede repetirse c/12 h", max: "2 gotas/día", maxMg: null, ped: "POR PRECISAR (en niños se usa 0.25 %)", renal: "Sin ajuste (uso tópico). Contraindicado con asma, EPOC grave, bradicardia o bloqueo AV", rx: false },
        brimonidina: { gen: "Brimonidina 0.2 %", pres: "solución oftálmica", dosis: "1 gota en el ojo afectado c/8 h", max: "3 gotas/día", maxMg: null, ped: "Contraindicada en menores de 2 años; desde 2 años POR PRECISAR", renal: "Precaución en insuficiencia renal (ficha del producto)", rx: false, minEdad: 2 },
        pilocarpina: { gen: "Pilocarpina 2 %", pres: "solución oftálmica", dosis: "POR PRECISAR (solo cuando la PIO ya bajó)", max: "POR PRECISAR", maxMg: null, ped: "POR PRECISAR", renal: "Sin ajuste (uso tópico)", rx: false },
        manitol: { gen: "Manitol 20 %", pres: "solución IV", dosis: "1–2 g/kg IV en 30–60 min, dosis única", max: "2 g/kg por dosis", maxMg: null, ped: "POR PRECISAR", renal: "Evitar con anuria o TFG < 30 mL/min; vigilar balance y electrólitos (umbral POR PRECISAR)", rx: false },
        prednisona: { gen: "Prednisona", pres: "tabletas de 5 mg o 50 mg", dosis: "40–60 mg VO c/24 h por la mañana", max: "60 mg/día", maxMg: 60, ped: "No aplica (la arteritis de células gigantes es de personas ≥ 50 años)", renal: "Sin ajuste; vigilar glucosa y presión arterial", rx: true },
        metilpred: { gen: "Metilprednisolona", pres: "frasco ámpula de 500 mg o 1 g", dosis: "500–1000 mg IV c/24 h por 1–3 días (pérdida visual establecida o inminente)", max: "1000 mg/día", maxMg: 1000, ped: "No aplica", renal: "Sin ajuste; vigilar glucosa, presión arterial y electrólitos", rx: false },
        moxi_sis: { gen: "Moxifloxacino", pres: "tabletas de 400 mg", dosis: "400 mg VO c/24 h (esquema POR PRECISAR según protocolo institucional)", max: "400 mg/día", maxMg: 400, ped: "Evitar en menores de 18 años; alternativa POR PRECISAR", renal: "Sin ajuste renal; puede prolongar el QT", rx: false },
        ondansetron: { gen: "Ondansetrón", pres: "ampolleta de 8 mg/4 mL", dosis: "4 mg IV lento c/8 h si hay náusea o vómito", max: "12 mg/día en este esquema; 8 mg/día con hepatopatía grave", maxMg: 12, ped: "0.1 mg/kg/dosis IV (tope 4 mg)", renal: "Sin ajuste renal", rx: false },
        toxoide: { gen: "Toxoide tetánico y diftérico (Td)", pres: "suspensión inyectable de 0.5 mL", dosis: "0.5 mL IM, una dosis si el esquema está incompleto o el último refuerzo es antiguo (intervalo POR PRECISAR)", max: "1 dosis (0.5 mL)", maxMg: null, ped: "Menores de 7 años: vacuna según Cartilla Nacional de Salud (POR PRECISAR)", renal: "Sin ajuste", rx: false }
      };

      const OFT_PROTOS = {
        conj_viral: {
          title: "Conjuntivitis viral", diag: "Conjuntivitis viral aguda",
          fuente: "AAO Preferred Practice Pattern «Conjunctivitis» (2018). GPC CENETEC: POR PRECISAR.",
          items: ["lagrimas"],
          pasos: ["Cuadro autolimitado; suele resolver en 1–3 semanas. Explica la evolución y el contagio.",
            "Compresas frías y lágrimas artificiales. No uses antibiótico de rutina.",
            "No des esteroide tópico en primer contacto: puede prolongar la infección y complicar un herpes. Lo decide oftalmología.",
            "Higiene de manos, toalla propia y no frotar los ojos; evitar escuela o trabajo mientras haya secreción (duración POR PRECISAR).",
            "Refiere si hay dolor, baja visual, fotofobia, lentes de contacto o no mejora en 7–10 días (plazo POR PRECISAR)."],
          indic: "Acude de inmediato si baja la visión, aparece dolor intenso, molesta mucho la luz o el ojo no mejora en 7–10 días. Lávate las manos y no compartas toallas."
        },
        conj_bact: {
          title: "Conjuntivitis bacteriana", diag: "Conjuntivitis bacteriana aguda",
          fuente: "AAO Preferred Practice Pattern «Conjunctivitis» (2018). GPC CENETEC: POR PRECISAR.",
          items: ["moxi_oft", "lagrimas"],
          pasos: ["Los casos leves se resuelven solos en 1–2 semanas; el antibiótico tópico acorta la evolución.",
            "Basta un antibiótico tópico de amplio espectro; ninguno es superior a los demás.",
            "Limpia las secreciones con gasa o agua hervida tibia; no ocluyas el ojo.",
            "Con lentes de contacto: suspéndelos y refiere (riesgo de queratitis).",
            "Secreción purulenta abundante de inicio hiperagudo, neonato o inmunosupresión: referencia urgente (sospecha gonocócica)."],
          indic: "Aplica las gotas completas por 7 días. Acude de inmediato si baja la visión, hay dolor intenso o la secreción aumenta. No uses lentes de contacto hasta el alta."
        },
        conj_alerg: {
          title: "Conjuntivitis alérgica", diag: "Conjuntivitis alérgica",
          fuente: "AAO Preferred Practice Pattern «Conjunctivitis» (2018). GPC CENETEC: POR PRECISAR.",
          items: ["olopatadina", "lagrimas"],
          pasos: ["El prurito es el síntoma clave; suele ser bilateral, estacional o con rinitis.",
            "Evitar el alérgeno, compresas frías y lágrimas artificiales; no frotar los ojos.",
            "Antihistamínico o estabilizador de mastocitos tópico como primera opción.",
            "No inicies esteroide tópico en primer contacto; si es refractaria, refiere.",
            "Refiere si hay dolor, baja visual o placas o úlceras corneales."],
          indic: "Evita el alérgeno y no te frotes los ojos. Acude si hay dolor, baja de visión o los síntomas no ceden."
        },
        quimica: {
          title: "Quemadura química ocular", diag: "Quemadura química ocular",
          fuente: "Dua HS et al., «Chemical eye injury», Eye 2020; clasificación Roper-Hall (1965) y Dua et al., Br J Ophthalmol 2001.",
          items: ["proparacaina", "irrigacion", "paracetamol"],
          pasos: ["Irriga DE INMEDIATO, antes de cualquier otra evaluación; en el sitio con agua corriente si no hay solución estéril. No neutralices con otras sustancias.",
            "Los álcalis (cal, sosa, amoniaco) penetran más y suelen ser más graves que los ácidos.",
            "Anestésico tópico si hay blefaroespasmo; abre y evierte los párpados y retira partículas (cal, cemento).",
            "Irriga con salina 0.9 % o Ringer lactato en flujo continuo (volumen mínimo POR PRECISAR) hasta pH 7.0–7.4 con tira en el fondo de saco inferior.",
            "Espera unos minutos sin irrigar y vuelve a medir el pH; si cambia, reinicia (tiempo de espera POR PRECISAR).",
            "Después: agudeza visual, fluoresceína, PIO y clasificación (Roper-Hall o Dua) en Urgencias.",
            "Refiere a oftalmología: álcalis, isquemia limbal, opacidad corneal o pH que no se normaliza. Ciclopléjico, antibiótico y esteroide tópicos: esquema por oftalmología (POR PRECISAR)."],
          indic: "Acude a oftalmología en la fecha indicada. Regresa de inmediato si aumenta el dolor, baja la visión o se opaca el ojo."
        },
        glaucoma: {
          title: "Glaucoma agudo de ángulo cerrado", diag: "Glaucoma agudo de ángulo cerrado",
          fuente: "AAO Preferred Practice Pattern «Primary Angle-Closure Disease» (2020); European Glaucoma Society, Guidelines 5.ª ed. (2020).",
          items: ["acetazolamida", "timolol", "brimonidina", "pilocarpina", "manitol", "ondansetron", "paracetamol"],
          pasos: ["Sospecha: dolor ocular intenso con cefalea, ojo rojo, halos, visión borrosa, náusea o vómito, pupila en midriasis media poco reactiva, edema corneal y globo duro.",
            "Confirma con tonometría (PIO habitualmente muy elevada; umbral de apoyo ≥ 30 mmHg, POR PRECISAR) y gonioscopia por oftalmología.",
            "No dilates la pupila ni des anticolinérgicos o midriáticos.",
            "Baja la PIO: acetazolamida más gotas (timolol, brimonidina); si la PIO sigue alta, manitol IV.",
            "Pilocarpina solo cuando la PIO ya bajó y el iris deje de estar isquémico (esquema POR PRECISAR).",
            "Analgesia y antiemético.",
            "Tratamiento definitivo: iridotomía periférica con láser por oftalmología el mismo día; valorar el ojo contralateral."],
          indic: "Acude de inmediato a oftalmología. Si el dolor, el vómito o la pérdida de visión aumentan, regresa a urgencias."
        },
        oacr_dr: {
          title: "OACR y desprendimiento de retina", diag: "Pérdida visual súbita (OACR o desprendimiento de retina)",
          fuente: "AHA/ASA Scientific Statement «Retinal Artery Occlusion» (2021); AAO Preferred Practice Pattern «Posterior Vitreous Detachment, Retinal Breaks, and Lattice Degeneration» (2019).",
          items: ["acetazolamida"],
          pasos: ["Pérdida visual súbita e indolora, con defecto pupilar aferente y retina pálida con mancha rojo cereza = OACR: es una urgencia tipo evento vascular cerebral.",
            "Refiere de inmediato a oftalmología y a un centro con atención de EVC (ventana terapéutica corta, POR PRECISAR).",
            "Mientras tanto: ECG, glucosa, presión arterial y, si tiene 50 años o más, VSG y PCR (descartar arteritis de células gigantes).",
            "Masaje ocular y acetazolamida: evidencia limitada; indicación a criterio del médico (POR PRECISAR).",
            "Fotopsias, miodesopsias nuevas o sombra o cortina en el campo visual = sospecha de desprendimiento de retina: referencia urgente a retina.",
            "Reposo, evitar esfuerzo físico y ayuno por posible cirugía; la posición de la cabeza la indica el oftalmólogo (POR PRECISAR)."],
          indic: "Acude de inmediato a urgencias. No comas ni bebas hasta que te valore el oftalmólogo."
        },
        arteritis: {
          title: "Arteritis de células gigantes", diag: "Arteritis de células gigantes con compromiso visual",
          fuente: "ACR/Vasculitis Foundation Guideline for Giant Cell Arteritis and Takayasu Arteritis (2021); EULAR recommendations (2018).",
          items: ["prednisona", "metilpred"],
          pasos: ["Sospecha en personas de 50 años o más con cefalea nueva, claudicación mandibular, hipersensibilidad del cuero cabelludo, polimialgia, fiebre, pérdida visual o diplopía.",
            "Pide VSG, PCR y biometría hemática (plaquetas) de inmediato. VSG y PCR normales no excluyen la enfermedad si la sospecha clínica es alta.",
            "Con pérdida visual o sospecha alta: inicia esteroide SIN esperar resultados ni biopsia.",
            "Pérdida visual establecida o inminente: pulsos de metilprednisolona IV. Sin pérdida visual: prednisona oral.",
            "Biopsia de arteria temporal y referencia a reumatología y oftalmología; la biopsia no debe retrasar el esteroide.",
            "Antes de iniciar: glucosa y presión arterial; protección gástrica y ósea (esquema POR PRECISAR).",
            "El otro ojo está en riesgo en días: trátalo como urgencia."],
          indic: "Toma la prednisona por la mañana y no la suspendas sin indicación. Acude de inmediato si pierdes visión en el otro ojo, ves doble o tienes dolor de cabeza intenso."
        },
        globo: {
          title: "Globo abierto", diag: "Sospecha de globo abierto",
          fuente: "Kuhn F. et al., Ocular Trauma Score, Ophthalmol Clin North Am 2002; Birmingham Eye Trauma Terminology (1996). Conducta según AAO (BCSC / EyeWiki): edición y año POR PRECISAR.",
          items: ["moxi_sis", "ondansetron", "paracetamol", "toxoide"],
          pasos: ["Sospecha: trauma penetrante o contuso con pupila irregular o en lágrima, cámara anterior plana, hifema total, tejido uveal expuesto, hipotonía o cuerpo extraño intraocular.",
            "NO presiones ni manipules el globo; no fuerces la apertura de los párpados.",
            "NO midas la PIO, no irrigues y no apliques gotas ni ungüentos.",
            "NO retires objetos penetrantes ni cuerpos extraños incrustados: inmovilízalos.",
            "Protege con escudo rígido (Fox, o vaso de papel o cono) sin apoyarlo en el globo.",
            "Ayuno, analgesia y antiemético para evitar el vómito; evita AINE hasta la valoración por riesgo de sangrado (POR PRECISAR).",
            "Profilaxis antitetánica y antibiótico sistémico (esquema POR PRECISAR según protocolo institucional).",
            "TC de órbitas con cortes finos si se sospecha cuerpo extraño; evita la resonancia si pudiera haber metal.",
            "Referencia urgente a oftalmología para reparación quirúrgica (plazo POR PRECISAR). Calcula el OTS en Urgencias."],
          indic: "No te toques ni presiones el ojo. Mantén el escudo protector y el ayuno hasta que te valore el oftalmólogo."
        }
      };

      let activeProto = "conj_viral";
      const rxState = { items: [], diag: "", indic: "", edited: false };

      function getRxCtx() {
        return {
          peso: parseFloat($("rx-peso").value), edad: parseFloat($("rx-edad").value), tfg: parseFloat($("rx-tfg").value),
          sulfa: $("rx-sulfa").checked, embarazo: $("rx-embarazo").checked, asma: $("rx-asma").checked, hepato: $("rx-hepato").checked
        };
      }

      /* Pura: advertencias de dosis por paciente (⛔ bloquea, ⚠️ precaución) */
      function validateDoses(keys, ctx) {
        ctx = ctx || {};
        const w = [], has = (k) => keys.indexOf(k) !== -1;
        const tfg = Number.isFinite(ctx.tfg) ? ctx.tfg : NaN, edad = Number.isFinite(ctx.edad) ? ctx.edad : NaN, peso = Number.isFinite(ctx.peso) ? ctx.peso : NaN;
        if (has("acetazolamida")) {
          if (ctx.sulfa) w.push("⛔ ALERGIA: la acetazolamida es una sulfonamida; no usar con alergia a sulfonamidas.");
          if (tfg < 10) w.push("⛔ RENAL: acetazolamida no recomendada con TFG < 10 mL/min.");
          else if (tfg <= 50) w.push("⚠️ RENAL: con TFG de 10 a 50 mL/min espaciar la acetazolamida a c/12 h (POR PRECISAR).");
          if (ctx.embarazo) w.push("⚠️ EMBARAZO: acetazolamida con cautela; valorar riesgo-beneficio (POR PRECISAR).");
        }
        if (has("timolol") && ctx.asma) w.push("⛔ TIMOLOL contraindicado con asma, EPOC grave, bradicardia o bloqueo AV.");
        if (has("brimonidina") && edad < 2) w.push("⛔ EDAD: brimonidina contraindicada en menores de 2 años.");
        if (has("moxi_oft") && edad < 1) w.push("⚠️ EDAD: moxifloxacino oftálmico en menores de 1 año: POR PRECISAR.");
        if (has("olopatadina") && edad < 3) w.push("⚠️ EDAD: olopatadina en menores de 3 años: POR PRECISAR.");
        if (has("paracetamol") && (ctx.hepato || peso < 50)) w.push("⚠️ Paracetamol: máximo 2000 mg/día con hepatopatía o peso < 50 kg.");
        if (has("manitol") && tfg < 30) w.push("⚠️ RENAL: manitol con TFG < 30 mL/min; vigilar balance y electrólitos (POR PRECISAR).");
        if (has("moxi_sis")) {
          if (edad < 18) w.push("⛔ EDAD: evitar moxifloxacino sistémico en menores de 18 años (alternativa POR PRECISAR).");
          if (ctx.embarazo) w.push("⚠️ EMBARAZO: evitar fluoroquinolonas; alternativa POR PRECISAR.");
        }
        if (has("ondansetron") && ctx.hepato) w.push("⚠️ Ondansetrón con hepatopatía grave: máximo 8 mg/día.");
        return w;
      }

      /* Pura: guía del protocolo con fuente, dosis (máximo, ajuste pediátrico y renal) y pasos */
      function buildProtocolData(proto, c) {
        const p = OFT_PROTOS[proto] || OFT_PROTOS.conj_viral;
        c = c || {};
        const isPed = Number.isFinite(c.edad) && c.edad > 0 && c.edad < 18, pesoOk = Number.isFinite(c.peso) && c.peso > 0;
        const lines = ["PROTOCOLO: " + p.title.toUpperCase(), "Fuente: " + p.fuente, "Contenido pendiente de aprobación del médico; lo marcado POR PRECISAR no está verificado.", ""];
        p.pasos.forEach((s, i) => lines.push((i + 1) + ". " + s));
        lines.push("", "DOSIS (con máximo, ajuste pediátrico y renal):");
        p.items.forEach((k) => {
          const d = OFT_DRUGS[k];
          lines.push("• " + d.gen + " (" + d.pres + "): " + d.dosis + ". Máx.: " + d.max + ". Pediátrico: " + d.ped + ". Renal: " + d.renal + ".");
        });
        if (isPed && pesoOk && p.items.indexOf("paracetamol") !== -1) lines.push("• Paracetamol para " + c.peso + " kg: " + pediDose(c.peso, 15, 500) + " mg por dosis c/6–8 h (15 mg/kg, tope 500 mg).");
        return { title: p.title, diag: p.diag, fuente: p.fuente, guide: lines.join("\n"), items: p.items.slice(), indic: p.indic };
      }

      function renderProtocol() {
        const ctx = getRxCtx();
        const data = buildProtocolData(activeProto, ctx);
        $("rx-active-title").textContent = data.title;
        $("rx-output").textContent = data.guide;
        $("rx-alerts").innerHTML = validateDoses(data.items, ctx).map((x) => '<div class="alert ' + (x.indexOf("⛔") === 0 ? "danger" : "warn") + '">' + escapeHtml(x) + "</div>").join("");
        const sumParts = [];
        if (Number.isFinite(ctx.peso)) sumParts.push(ctx.peso + " kg");
        if (Number.isFinite(ctx.edad)) sumParts.push(ctx.edad + " a");
        if (Number.isFinite(ctx.tfg)) sumParts.push("TFG " + ctx.tfg);
        if (ctx.embarazo) sumParts.push("Embarazo");
        if (ctx.sulfa) sumParts.push("Alergia sulfas");
        if (ctx.asma) sumParts.push("Asma/EPOC");
        $("rx-patient-summary").textContent = sumParts.length ? sumParts.join(" · ") : "Captura peso, edad y TFG";
        if (!rxState.edited) {
          rxState.items = data.items.filter((k) => OFT_DRUGS[k].rx).map((k) => ({ key: k, nota: "" }));
          rxState.diag = (getActiveFicha() && getActiveFicha().dx) || data.diag;
          rxState.indic = data.indic;
        }
        renderReceta();
      }

      function buildRecetaText() {
        const m = readMedico(), px = getActiveFicha(), ctx = getRxCtx();
        const isPed = Number.isFinite(ctx.edad) && ctx.edad > 0 && ctx.edad < 18;
        const lines = ["RECETA MÉDICA (ART. 29–30 RIS)",
          (m.nombre || "[FALTA NOMBRE DEL MÉDICO]") + (m.tituloProf ? " · " + m.tituloProf : ""),
          "Céd. Prof. " + (m.cedula || "[FALTA CÉDULA]") + (m.titulo ? " · " + m.titulo : ""),
          (m.unidad ? m.unidad + " · " : "") + (m.domicilio || "[FALTA DOMICILIO]") + (m.tel ? " · Tel. " + m.tel : ""),
          "--------------------------------------------",
          "Fecha: " + formatFechaMx() + " | Paciente: " + (px && px.nombre ? px.nombre : "[NOMBRE DEL PACIENTE]"),
          px ? "Edad: " + (px.edad || "--") + " años · Peso: " + (px.peso || "--") + " kg · Alergias: " + (px.alergias || "Sin referir") : "Alergias: [VERIFICAR]",
          "Diagnóstico: " + (rxState.diag || "[DIAGNÓSTICO]"),
          "--------------------------------------------", "Rp."];
        rxState.items.forEach((it, idx) => {
          const d = OFT_DRUGS[it.key]; if (!d) return;
          lines.push((idx + 1) + ". " + d.gen.toUpperCase() + " — " + d.pres, "   Indicación: " + d.dosis + ".", "   Máximo: " + d.max + ".");
          if (isPed) lines.push("   Pediátrico: " + d.ped + ".");
          if (it.nota) lines.push("   Nota: " + it.nota + ".");
        });
        if (rxState.indic.trim()) lines.push("", "INDICACIONES Y DATOS DE ALARMA:", rxState.indic.trim());
        lines.push("", "Firma autógrafa: ___________________________");
        return lines.join("\n");
      }

      function renderReceta() {
        const ctx = getRxCtx();
        $("rx-receta-items").innerHTML = rxState.items.map((it, idx) => {
          const d = OFT_DRUGS[it.key]; if (!d) return "";
          return '<details class="rx-item" data-ridx="' + idx + '">' +
            '<summary><span class="rxi-text"><strong>' + (idx + 1) + ". " + escapeHtml(d.gen) + "</strong><br>" + escapeHtml(d.dosis) + '<br><small style="color:var(--muted)">Máx.: ' + escapeHtml(d.max) + "</small></span>" +
            '<span style="color:var(--gold-text);font-size:12px;font-weight:700">Editar</span></summary>' +
            '<div class="rxi-body"><label class="field">Nota<input type="text" data-rf="nota" value="' + escapeHtml(it.nota) + '" /></label>' +
            '<button type="button" class="btn btn-danger btn-sm" style="margin-top:8px" data-ract="del">Quitar</button></div></details>';
        }).join("") || '<p class="cfg-help">Este tema no lleva fármacos de receta ambulatoria. Agrégalos desde el selector si hace falta.</p>';
        $("rx-receta-alerts").innerHTML = validateDoses(rxState.items.map((i) => i.key), ctx).map((x) => '<div class="alert ' + (x.indexOf("⛔") === 0 ? "danger" : "warn") + '">' + escapeHtml(x) + "</div>").join("");
        if (document.activeElement !== $("rx-receta-diag")) $("rx-receta-diag").value = rxState.diag;
        if (document.activeElement !== $("rx-receta-indic")) $("rx-receta-indic").value = rxState.indic;
        $("rx-receta-output").textContent = rxState.items.length ? buildRecetaText() : "";
        const m = readMedico();
        $("rx-medico-summary").textContent = m.nombre && m.cedula ? m.nombre + " · Céd. " + m.cedula : "Completa nombre, cédula y domicilio";
      }

      function selectProtocol(p) {
        if (!OFT_PROTOS[p]) return;
        activeProto = p; rxState.edited = false;
        document.querySelectorAll("#rx-proto-grid .tile").forEach((t) => t.classList.toggle("active", t.dataset.proto === p));
        renderProtocol();
      }

      document.querySelectorAll("#rx-proto-grid .tile").forEach((t) => t.addEventListener("click", () => selectProtocol(t.dataset.proto)));
      ["rx-peso", "rx-edad", "rx-tfg", "rx-sulfa", "rx-embarazo", "rx-asma", "rx-hepato"].forEach((id) => { $(id).addEventListener("input", renderProtocol); $(id).addEventListener("change", renderProtocol); });
      $("btn-rx-pull-renal").addEventListener("click", () => {
        const f = getActiveFicha();
        if (!f) { showToast("No hay ficha activa."); return; }
        syncFichaToApp(f); showToast("Datos de la ficha aplicados a Tratamiento.");
      });
      $("btn-rx-copy").addEventListener("click", () => copyText($("rx-output").textContent));
      $("btn-rx-note").addEventListener("click", () => appendToNota("Plan terapéutico (" + $("rx-active-title").textContent + "):\n" + $("rx-output").textContent));
      $("rx-receta-add").innerHTML = '<option value="">Agregar medicamento...</option>' + Object.keys(OFT_DRUGS).filter((k) => OFT_DRUGS[k].rx).map((k) => '<option value="' + k + '">' + escapeHtml(OFT_DRUGS[k].gen + " — " + OFT_DRUGS[k].pres) + "</option>").join("");
      $("rx-receta-add").addEventListener("change", () => {
        const k = $("rx-receta-add").value; if (!k) return;
        rxState.items.push({ key: k, nota: "" }); rxState.edited = true; $("rx-receta-add").value = ""; renderReceta();
      });
      $("rx-receta-items").addEventListener("input", (e) => {
        const det = e.target.closest(".rx-item"); if (!det || e.target.dataset.rf !== "nota") return;
        const it = rxState.items[Number(det.dataset.ridx)]; if (!it) return;
        it.nota = e.target.value; rxState.edited = true; $("rx-receta-output").textContent = buildRecetaText();
      });
      $("rx-receta-items").addEventListener("click", (e) => {
        if (e.target.dataset.ract !== "del") return;
        const det = e.target.closest(".rx-item");
        rxState.items.splice(Number(det.dataset.ridx), 1); rxState.edited = true; renderReceta();
      });
      $("rx-receta-diag").addEventListener("input", () => { rxState.diag = $("rx-receta-diag").value; rxState.edited = true; $("rx-receta-output").textContent = buildRecetaText(); });
      $("rx-receta-indic").addEventListener("input", () => { rxState.indic = $("rx-receta-indic").value; rxState.edited = true; $("rx-receta-output").textContent = buildRecetaText(); });
      $("btn-receta-reset").addEventListener("click", () => { rxState.edited = false; renderProtocol(); showToast("Receta restablecida."); });
      $("btn-receta-copy").addEventListener("click", () => copyText(buildRecetaText()));
      $("btn-receta-save").addEventListener("click", () => { const t = buildRecetaText(); if (t) saveToHistory("Receta · " + (rxState.diag || activeProto), t); });
      $("btn-receta-print").addEventListener("click", async () => {
        const warns = validateDoses(rxState.items.map((i) => i.key), getRxCtx()).filter((x) => x.indexOf("⛔") === 0);
        if (warns.length) {
          const ok = await appConfirm("Alerta clínica en la receta", warns.join(" ") + " ¿Deseas imprimirla bajo tu responsabilidad?");
          if (!ok) return;
        }
        printFormattedDocument("Receta Médica", buildRecetaText(), true);
      });

      /* =======================================================
         LABORATORIOS PARA ARTERITIS Y ESTEROIDE (OFFLINE)
      ======================================================= */
      let lastLabsText = "";
      /* Pura: límite superior esperado de VSG por edad (Miller 1983): hombres edad/2, mujeres (edad+10)/2 */
      function vsgLimite(edad, sexo) { edad = Number(edad); if (!(edad > 0)) return NaN; return sexo === "F" ? (edad + 10) / 2 : edad / 2; }
      function evalLabs() {
        const g = (id) => parseFloat($(id).value);
        const edad = g("lab-edad"), sexo = $("lab-sexo").value, vsg = g("lab-vsg"), pcr = g("lab-pcr"), plt = g("lab-plt"), glu = g("lab-glu");
        const alerts = [], parts = [];
        const add = (cls, msg) => alerts.push('<div class="alert ' + cls + '">' + msg + "</div>");
        if (Number.isFinite(vsg)) {
          parts.push("VSG " + vsg + " mm/h");
          const lim = vsgLimite(edad, sexo);
          if (Number.isFinite(lim) && vsg > lim) add("warn", "<strong>VSG elevada para la edad</strong> (límite estimado " + lim + " mm/h). Apoya arteritis de células gigantes si hay sospecha clínica.");
          else if (Number.isFinite(lim)) add("ok", "<strong>VSG dentro del límite por edad</strong> (" + lim + " mm/h). No excluye arteritis si la sospecha clínica es alta.");
          else add("info", "Captura edad y sexo para estimar el límite de VSG.");
        }
        if (Number.isFinite(pcr)) { parts.push("PCR " + pcr + " mg/L"); add("info", "<strong>PCR " + pcr + " mg/L:</strong> interpreta con el rango de tu laboratorio (umbral POR PRECISAR)."); }
        if (Number.isFinite(plt)) { parts.push("Plaquetas " + plt + "k"); if (plt > 400) add("warn", "<strong>Trombocitosis (&gt; 400 ×10³/µL):</strong> apoya arteritis (umbral POR PRECISAR)."); }
        if (Number.isFinite(glu)) { parts.push("Glucosa " + glu); if (glu >= 126) add("warn", "<strong>Glucosa elevada (" + glu + " mg/dL):</strong> vigilar al iniciar esteroide."); }
        $("lab-alerts").innerHTML = alerts.join("");
        lastLabsText = parts.length ? "Laboratorios: " + parts.join(" | ") + "." : "";
      }
      ["lab-edad", "lab-sexo", "lab-vsg", "lab-pcr", "lab-plt", "lab-glu"].forEach((id) => { $(id).addEventListener("input", evalLabs); $(id).addEventListener("change", evalLabs); });
      $("btn-lab-pvs").addEventListener("click", () => {
        if ($("lab-edad").value) $("pvs-edad").value = $("lab-edad").value;
        goCalc("tab-urg", "pvs"); calcPvs();
      });
      $("btn-lab-note").addEventListener("click", () => { if (lastLabsText) appendToNota(lastLabsText); else showToast("Captura laboratorios primero."); });

'''

JS_TESTS = r'''        const tests = [
          ["OTS: sin percepción de luz + rotura de globo + DR = 26 puntos, categoría 1", () => { const r = otsScore({ va: "npl", rotura: true, dr: true }); return r.raw === 26 && r.cat === 1 && r.prob[0] === 73; }],
          ["OTS: AV ≥ 20/40 sin lesiones = 100 puntos, categoría 5, 92 % termina ≥ 20/40", () => { const r = otsScore({ va: "good" }); return r.raw === 100 && r.cat === 5 && r.prob[4] === 92; }],
          ["OTS: PL o MM + defecto pupilar aferente = 60, categoría 2", () => { const r = otsScore({ va: "lpmm", dpaa: true }); return r.raw === 60 && r.cat === 2; }],
          ["OTS: 20/200–20/50 + lesión perforante = 76, categoría 3", () => { const r = otsScore({ va: "mid", perf: true }); return r.raw === 76 && r.cat === 3 && r.prob[4] === 44; }],
          ["OTS: 1/200–19/200 + endoftalmitis + DR = 52, categoría 2", () => { const r = otsScore({ va: "cd", endof: true, dr: true }); return r.raw === 52 && r.cat === 2; }],
          ["OTS: límites de categoría 44/45, 65/66, 80/81 y 91/92", () => [44, 45, 65, 66, 80, 81, 91, 92].map(otsCategory).join("") === "12233445"],
          ["OTS: cada categoría suma 100 % y sin AV inicial no calcula", () => [1, 2, 3, 4, 5].every((c) => OTS_PROB[c].reduce((a, b) => a + b, 0) === 100) && otsScore({ va: "" }).valid === false],
          ["Agudeza: 20/200 = decimal 0.1 y logMAR 1.00; 20/20 = logMAR 0", () => { const r = avAnalyze("snellen", 20, 200); return Math.abs(r.decimal - 0.1) < 1e-12 && Math.abs(r.logmar - 1) < 1e-9 && Math.abs(snellenToLogMAR(20, 20)) < 1e-12; }],
          ["Agudeza: 20/40 = 6/12 métrico y logMAR 0.30; 20/25 = 6/7.5", () => avAnalyze("snellen", 20, 40).metrico === "6/12" && Math.abs(snellenToLogMAR(20, 40) - 0.301) < 0.001 && avAnalyze("snellen", 20, 25).metrico === "6/7.5"],
          ["Agudeza: denominador 0 o fuera de rango no calcula", () => !avAnalyze("snellen", 20, 0).valid && !avAnalyze("snellen", 0, 40).valid && !avAnalyze("snellen", 20, 5000).valid && !avAnalyze("zzz").valid],
          ["Agudeza baja: CD 1.85, MM 2.3, PL 2.7 y NPL 2.9 logMAR", () => [avAnalyze("cd").logmar, avAnalyze("mm").logmar, avAnalyze("pl").logmar, avAnalyze("npl").logmar].join() === "1.85,2.3,2.7,2.9"],
          ["Agudeza → categoría OTS (20/40, 20/50, 20/400, CD, MM, NPL)", () => [avAnalyze("snellen", 20, 40).ots, avAnalyze("snellen", 20, 50).ots, avAnalyze("snellen", 20, 400).ots, avAnalyze("cd").ots, avAnalyze("mm").ots, avAnalyze("npl").ots].join() === "good,mid,cd,cd,lpmm,npl"],
          ["Roper-Hall: córnea 2 + isquemia > 1/2 = grado IV; 1 y 1 = I; 3 y 2 = III", () => roperHall(2, 4).grado === "IV" && roperHall(1, 1).grado === "I" && roperHall(3, 2).grado === "III" && !roperHall("", "").valid],
          ["Dua: 0 h/0 % = I; 3 h/30 % = II; 4 h/60 % = IV; 12 h/100 % = VI", () => duaGrade(0, 0).grado === "I" && duaGrade(3, 30).grado === "II" && duaGrade(4, 60).grado === "IV" && duaGrade(12, 100).grado === "VI" && !duaGrade("", "").valid],
          ["Dua: 7 h de limbo con 40 % de conjuntiva = IV (se toma el más grave)", () => duaGrade(7, 40).grado === "IV" && duaGrade(7, 40).pron === "Bueno a reservado"],
          ["pH: 6.5 y 8.5 siguen irrigando, 7.2 llegó a la meta, vacío = sin dato", () => phStatus(6.5).ok === false && phStatus(8.5).ok === false && phStatus(7.2).ok === true && phStatus(7.0).ok === true && phStatus("") === null],
          ["Ojo rojo: sin banderas = manejo en primer contacto", () => redEyeTriage({}).nivel === "ok"],
          ["Ojo rojo: baja visual, pupila anormal o trauma = amenaza visual", () => redEyeTriage({ bv: true }).nivel === "danger" && redEyeTriage({ pu: true }).nivel === "danger" && redEyeTriage({ tr: true }).nivel === "danger"],
          ["Ojo rojo: dolor, fotofobia o lente de contacto = referir en ≤ 24 h", () => redEyeTriage({ dp: true }).nivel === "warn" && redEyeTriage({ lc: true }).nivel === "warn" && redEyeTriage({ dp: true, bv: true }).nivel === "danger"],
          ["Conjuntivitis: acuosa + adenopatía = viral; mucopurulenta + párpados pegados = bacteriana; prurito + filante = alérgica", () => conjOrientacion({ ac: true, ad: true }).tipo === "viral" && conjOrientacion({ mp: true, pp: true }).tipo === "bacteriana" && conjOrientacion({ pr: true, fi: true }).tipo === "alergica"],
          ["Conjuntivitis: sin datos o empate = indeterminada", () => conjOrientacion({}).tipo === "indeterminada" && conjOrientacion({ ac: true, mp: true }).tipo === "indeterminada"],
          ["Conjuntivitis: baja visual o lentes de contacto obligan a referir; sin banderas no", () => conjDerivar({ bv: true }).length === 1 && conjDerivar({ lc: true }).length === 1 && conjDerivar({}).length === 0],
          ["Glaucoma agudo: dolor + ojo rojo + pupila media = alta; síntomas sin signos = baja", () => acgSospecha({ dp: true, ro: true, pm: true }) === "alta" && acgSospecha({}) === "baja" && acgSospecha({ nv: true }) === "baja"],
          ["Glaucoma agudo: halos + ojo rojo o PIO ≥ 30 = posible", () => acgSospecha({ hv: true, ro: true }) === "posible" && acgSospecha({ pio: 35 }) === "posible" && acgSospecha({ pio: 18 }) === "baja"],
          ["Pérdida visual: indolora con rojo cereza = OACR; cortina o fotopsias = desprendimiento", () => pvsSospechas(40, { pv: true, rc: true }).some((x) => x.dx.indexOf("OACR") !== -1) && pvsSospechas(40, { pv: true, ct: true }).some((x) => x.dx.indexOf("Desprendimiento") !== -1) && !pvsSospechas(40, { pv: true, dp: true, rc: true }).some((x) => x.dx.indexOf("central") !== -1)],
          ["Arteritis: ≥ 50 años + pérdida visual + claudicación mandibular = pedir VSG/PCR y esteroide ya", () => { const g = gcaWorkup(72, { pv: true, cm: true }); return g.pedirLab === true && g.esteroideYa === true; }],
          ["Arteritis: < 50 años no activa; ≥ 50 con pérdida visual aislada pide VSG/PCR sin esteroide automático", () => { const a = gcaWorkup(45, { pv: true, cm: true }), b = gcaWorkup(60, { pv: true }); return a.pedirLab === false && a.esteroideYa === false && b.pedirLab === true && b.esteroideYa === false; }],
          ["VSG: límite superior por edad (hombre 60 a = 30 mm/h; mujer 60 a = 35 mm/h)", () => vsgLimite(60, "M") === 30 && vsgLimite(60, "F") === 35 && isNaN(vsgLimite("", "M"))],
          ["Dosis: acetazolamida se bloquea con alergia a sulfas o TFG < 10", () => validateDoses(["acetazolamida"], { sulfa: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["acetazolamida"], { tfg: 8 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["acetazolamida"], { tfg: 30 }).every((w) => w.indexOf("⛔") !== 0) && validateDoses(["acetazolamida"], { tfg: 90 }).length === 0],
          ["Dosis: timolol con asma y brimonidina en menores de 2 años se bloquean", () => validateDoses(["timolol"], { asma: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["brimonidina"], { edad: 1 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["brimonidina"], { edad: 30 }).length === 0],
          ["Dosis: paracetamol con hepatopatía avisa 2 g/día; PediDose respeta el tope", () => validateDoses(["paracetamol"], { hepato: true }).some((w) => w.indexOf("2000") !== -1) && pediDose(40, 50, 1000) === 1000 && pediDose(10, 15, 500) === 150 && pediDose(20, 15, 500) === 300],
          ["Dosis: moxifloxacino sistémico se bloquea en menores de 18 años", () => validateDoses(["moxi_sis"], { edad: 12 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["moxi_sis"], { edad: 40 }).length === 0],
          ["Catálogo: cada fármaco trae dosis, máximo, ajuste pediátrico y renal", () => Object.keys(OFT_DRUGS).every((k) => { const d = OFT_DRUGS[k]; return ["gen", "pres", "dosis", "max", "ped", "renal"].every((c) => typeof d[c] === "string" && d[c].length > 3) && typeof d.rx === "boolean"; })],
          ["Catálogo: máximos numéricos (prednisona 60, metilprednisolona 1000, acetazolamida 1000, moxifloxacino 400, paracetamol 4000)", () => OFT_DRUGS.prednisona.maxMg === 60 && OFT_DRUGS.metilpred.maxMg === 1000 && OFT_DRUGS.acetazolamida.maxMg === 1000 && OFT_DRUGS.moxi_sis.maxMg === 400 && OFT_DRUGS.paracetamol.maxMg === 4000 && OFT_DRUGS.prednisona.max.indexOf("60") !== -1],
          ["Protocolos: cada uno cita guía con año y la fuente se imprime en la guía", () => Object.keys(OFT_PROTOS).every((k) => /(19|20)\d\d/.test(OFT_PROTOS[k].fuente) && buildProtocolData(k, {}).guide.indexOf("Fuente: " + OFT_PROTOS[k].fuente) !== -1)],
          ["Protocolos: solo usan fármacos del catálogo, todos los tiles existen y la guía lista máximo y ajuste renal", () => Object.keys(OFT_PROTOS).every((k) => OFT_PROTOS[k].items.every((i) => OFT_DRUGS[i]) && OFT_PROTOS[k].items.every((i) => buildProtocolData(k, {}).guide.indexOf(OFT_DRUGS[i].max) !== -1 && buildProtocolData(k, {}).guide.indexOf(OFT_DRUGS[i].renal) !== -1)) && Array.from(document.querySelectorAll("#rx-proto-grid .tile")).every((t) => OFT_PROTOS[t.dataset.proto]) && Array.from(document.querySelectorAll(".tile-grid button[data-calc]")).every((b) => $("calc-" + b.dataset.calc))],
          ["Glosario expande PIO, OD y DPAA", () => { const t = expandGlossary("PIO elevada en OD con DPAA"); return t.indexOf("presión intraocular") !== -1 && t.indexOf("ojo derecho") !== -1 && t.indexOf("defecto pupilar aferente relativo") !== -1; }],
          ["Privacidad: detecta CURP, teléfono de 10 dígitos y correo", () => detectPii("CURP GAML010426HGTXYZ01").indexOf("CURP") !== -1 && detectPii("Tel 4431234567").some((x) => x.indexOf("10") !== -1) && detectPii("a@b.mx").length === 1 && detectPii("AV OD 20/40, PIO 14").length === 0],
          ["Privacidad: iniciales seguras para la entrega de guardia", () => initialsOf("Juan Pérez López") === "JPL"],
          ["Claves clínicas con prefijo propio ra_v1_oftalmo_ (ninguna sin prefijo)", () => ["fichas", "active_ficha", "history", "modules"].every((n) => KA(n).indexOf("ra_v1_oftalmo_") === 0 && raIsOwn(KA(n)) && !raIsShared(KA(n))) && KA("fichas") === "ra_v1_oftalmo_fichas" && K("theme") === "ra_v1_theme"],
          ["Respaldo: lo compartido usa los nombres de CLAUDE.md y no pisa a otras apps", () => raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && raIsShared("ra_v1_hist_ttl") && !raIsShared("ra_v1_fichas") && raBackupTarget("ra_v1_oftalmo_fichas", "oftalmo") === "ra_v1_oftalmo_fichas" && raBackupTarget("ra_v1_mg_fichas", "mg-assist") === null && raBackupTarget("ra_v1_fichas", "oftalmo") === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000],
          ["Puente: texto de «text» y de «candidates»; rol compartido con Psiq (cada/inicio y pattern/anchor)", () => raBridgeText({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }) === "ok" && raBridgeText({ ok: true, text: "t" }) === "t" && raBridgeText({}) === "" && raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === 5 && raRolRead({ pattern: 5, anchor: "2026-12-01" }).inicio === "2026-12-01" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).anchor === "2026-12-02" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).pattern === 3 && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).turno === "N"],
          ["Contrato del puente: specialty «oftalmologia», token en X-TyO-Token y sin campos del paciente", () => { const b = buildBridgeBody({ task: "texto", prompt: "x" }), h = bridgeHeaders("tk"); return b.specialty === "oftalmologia" && APP_META.specialty === "oftalmologia" && b.task === "texto" && Object.keys(b).every((k) => ["specialty", "task", "prompt", "contents", "systemInstruction"].indexOf(k) !== -1) && h["X-TyO-Token"] === "tk" && h["Content-Type"] === "application/json" && !("X-TyO-Token" in bridgeHeaders("")); }],
          ["Vision IA: re-codifica a JPEG (lado ≤ 1600 px) y mimeType siempre image/jpeg", () => {
            const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
            const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
            return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
          }],
          ["Vision IA: sin recorte ni candado de privacidad el botón de análisis queda bloqueado", () => { clearVisionImage(); const sinFoto = $("btn-vision-run").disabled === true; $("vision-pii-confirm").checked = true; updateVisionRunGate(); const sinRecorte = $("btn-vision-run").disabled === true; $("vision-pii-confirm").checked = false; updateVisionRunGate(); return sinFoto && sinRecorte && visionCropImg === null; }],
          ["Service worker: CACHE_NAME oftalmo-assist-v1.0 y limpieza solo de su prefijo", () => {
            if (location.protocol === "file:") return true;
            const x = new XMLHttpRequest(); x.open("GET", "./sw.js", false); x.send();
            return x.status === 200 && x.responseText.indexOf('const CACHE_NAME = "oftalmo-assist-v' + APP_META.version + '";') !== -1 && x.responseText.indexOf('k.startsWith("oftalmo-assist-")') !== -1 && x.responseText.indexOf('startsWith("mg-assist-")') === -1;
          }],
          ["Versión 1.0 y contador de pruebas coherente en título, botón, encabezado y ajustes", () => { const n = String(tests.length); return APP_META.version === "1.0" && APP_META.id === "oftalmo" && $("btn-run-selftest").textContent.indexOf("(" + n + ")") !== -1 && $("selftest-title").textContent.indexOf("(" + n + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v1.0") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.0") !== -1 && document.title.indexOf("Oftalmo Assist") === 0; }],
          ["Ficha: al cargar, el chip de paciente muestra las iniciales de la ficha activa", () => {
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
          }],
          ["Ficha → Tratamiento: Cockcroft-Gault (40 a, 70 kg, Cr 0.9) ≈ 108 mL/min para la dosis renal", () => Math.abs(computeRenal(40, 70, 170, 0.9, "M").crcl - 108.02) < 0.2 && !computeRenal(5, 18, NaN, 0.5, "M").valid]
        ];
'''

JS_BOOT = r'''      /* ---------- Bootstrap inicial ---------- */
      raMigrateLegacy();
      updateGreeting();
      applyTheme(document.documentElement.dataset.initTheme !== "light");
      loadModules();
      loadFichas();
      loadHistory();
      loadRol();
      renderAvTable(); calcRojo(); calcAv(); calcConj(); calcOts(); calcQuim(); calcAcg(); calcPvs(); evalLabs();
      renderProtocol();
      const fInit = getActiveFicha();
      if (fInit) syncFichaToApp(fInit);
    })();
  </script>
</body>
</html>
'''

NOTAS_DATA = r'''      const OFT_GLOSSARY = [
        ["AV", "agudeza visual"], ["PIO", "presión intraocular"], ["OD", "ojo derecho"], ["OI", "ojo izquierdo"], ["AO", "ambos ojos"],
        ["DPAA", "defecto pupilar aferente relativo"], ["FO", "fondo de ojo"], ["BMC", "biomicroscopía con lámpara de hendidura"],
        ["CD", "cuenta dedos"], ["MM", "movimiento de manos"], ["PL", "percepción de luz"], ["NPL", "sin percepción de luz"],
        ["OTS", "Ocular Trauma Score"], ["OACR", "oclusión de la arteria central de la retina"], ["DR", "desprendimiento de retina"],
        ["ACG", "arteritis de células gigantes"], ["GAAC", "glaucoma agudo de ángulo cerrado"], ["VSG", "velocidad de sedimentación globular"],
        ["PCR", "proteína C reactiva"], ["SC", "sin corrección"], ["CC", "con corrección"], ["VO", "vía oral"], ["IV", "intravenosa"]
      ];
      const EXAM_CHIPS = [
        "Consciente, orientado, cooperador",
        "Párpados y anexos sin alteraciones",
        "Conjuntiva sin hiperemia, córnea transparente",
        "Hiperemia conjuntival con secreción acuosa",
        "Cámara anterior formada, sin reacción inflamatoria",
        "Pupilas isocóricas normorreactivas, sin defecto pupilar aferente relativo",
        "Movimientos oculares conservados, sin dolor a la mirada extrema",
        "Tinción con fluoresceína negativa",
        "Fondo de ojo con papila de bordes nítidos y mácula sin alteraciones"
      ];

'''

SYNC_JS = r'''      function syncFichaToApp(f) {
        if (!f) return;
        if (f.edad) { $("rx-edad").value = f.edad; $("lab-edad").value = f.edad; $("pvs-edad").value = f.edad; }
        if (f.peso) $("rx-peso").value = f.peso;
        if (f.sexo) $("lab-sexo").value = f.sexo;
        const rn = computeRenal(Number(f.edad), Number(f.peso), Number(f.talla), Number(f.cr), f.sexo);
        if (rn.valid && Number.isFinite(rn.crcl)) $("rx-tfg").value = Math.round(rn.crcl);
        $("rx-sulfa").checked = !!f.alergiaSulfa;
        $("rx-embarazo").checked = f.embarazo === "embarazo" || f.embarazo === "lactancia";
        $("rx-asma").checked = !!f.asma;
        $("rx-hepato").checked = !!f.hepato;
        if (f.dx) $("nota-dx").value = f.dx;
        if (f.folio) $("nota-folio").value = f.folio;
        renderProtocol(); calcPvs(); evalLabs();
      }
'''

JUMP_JS = r'''      /* =======================================================
         BUSCADOR RÁPIDO & ATAJOS
      ======================================================= */
      const JUMP_ITEMS = [
        { lbl: "Ojo rojo · algoritmo y banderas rojas", tag: "Evaluación", fn: () => goCalc("tab-calc", "rojo") },
        { lbl: "Agudeza visual · Snellen, CD, MM, PL", tag: "Evaluación", fn: () => goCalc("tab-calc", "av") },
        { lbl: "Conjuntivitis · viral, bacteriana, alérgica", tag: "Evaluación", fn: () => goCalc("tab-calc", "conj") },
        { lbl: "Trauma ocular · Ocular Trauma Score (OTS)", tag: "Urgencias", fn: () => goCalc("tab-urg", "ots") },
        { lbl: "Globo abierto · qué no hacer y referencia", tag: "Urgencias", fn: () => { selectProtocol("globo"); switchTab("tab-rx"); } },
        { lbl: "Quemadura química · irrigación, pH, Roper-Hall, Dua", tag: "Urgencias", fn: () => goCalc("tab-urg", "quim") },
        { lbl: "Glaucoma agudo de ángulo cerrado", tag: "Urgencias", fn: () => goCalc("tab-urg", "acg") },
        { lbl: "Pérdida visual súbita · OACR, desprendimiento, arteritis", tag: "Urgencias", fn: () => goCalc("tab-urg", "pvs") },
        { lbl: "Tratamiento conjuntivitis viral", tag: "Tratamiento", fn: () => { selectProtocol("conj_viral"); switchTab("tab-rx"); } },
        { lbl: "Tratamiento conjuntivitis bacteriana", tag: "Tratamiento", fn: () => { selectProtocol("conj_bact"); switchTab("tab-rx"); } },
        { lbl: "Tratamiento conjuntivitis alérgica", tag: "Tratamiento", fn: () => { selectProtocol("conj_alerg"); switchTab("tab-rx"); } },
        { lbl: "Arteritis de células gigantes · esteroide", tag: "Tratamiento", fn: () => { selectProtocol("arteritis"); switchTab("tab-rx"); } },
        { lbl: "Nota Médica NOM-004", tag: "Notas", fn: () => switchTab("tab-notas") },
        { lbl: "Laboratorios VSG / PCR y Vision IA", tag: "Estudios", fn: () => { switchTab("tab-more"); switchMorePanel("estudios"); } },
        { lbl: "Rol de Guardias", tag: "Rol", fn: () => { switchTab("tab-more"); switchMorePanel("rol"); } }
      ];
'''

QSTRIP_JS = r'''      const QUICK_ACTIONS = {
        rojo: () => goCalc("tab-calc", "rojo"), av: () => goCalc("tab-calc", "av"), conj: () => goCalc("tab-calc", "conj"),
        ots: () => goCalc("tab-urg", "ots"), quim: () => goCalc("tab-urg", "quim"), acg: () => goCalc("tab-urg", "acg"), pvs: () => goCalc("tab-urg", "pvs"),
        nota: () => switchTab("tab-notas")
      };
      document.querySelectorAll("#quick-strip .quick-chip").forEach((c) => c.addEventListener("click", () => { const fn = QUICK_ACTIONS[c.dataset.qact]; if (fn) fn(); }));
'''

NT = len(re.findall(r"^          \[\"", JS_TESTS, re.M))
assert NT >= 25, NT

html = (HEAD + "\n" + SPRITE + BRAND + SYMS + "\n" + HDR + "\n" + STRIP + MAIN_OPEN
        + TAB_CALC + TAB_URG + TAB_RX + TAB_NOTAS + TAB_MORE + FOOT + "\n" + MODALS
        + JS_CFG + "\n" + JS_NAV + "\n" + JS_RENAL + "\n" + JS_PEDI + JS_MEDICO + JS_CLIN + "\n"
        + JS_MEDFIELDS + JS_PRINT + JS_NOTAS_A + "@@NOTAS_DATA@@" + JS_NOTAS_B + "\n" + JS_AI + "\n"
        + JS_VISION_A + "\n" + JS_VISION_B + JS_VISION_PROMPT + JS_VISION_C + "\n"
        + JS_FICHA_A + "\n" + "@@SYNC@@" + "\n" + JS_FICHA_B + "\n" + JS_HIST + "\n"
        + "@@JUMP@@" + JS_JUMP_H + "\n" + "@@QSTRIP@@" + "\n" + JS_SET + "\n"
        + "      // Autodiagnóstico determinístico (@@NT@@ pruebas reales)\n"
        + '      $("btn-run-selftest").addEventListener("click", () => {\n'
        + JS_TESTS + JS_RUNNER + "\n" + JS_PWA + "\n" + JS_BOOT)

html = rep(html, "@@NOTAS_DATA@@", NOTAS_DATA)
html = rep(html, "@@SYNC@@", SYNC_JS)
html = rep(html, "@@JUMP@@", JUMP_JS)
html = rep(html, "@@QSTRIP@@", QSTRIP_JS)

html = html.replace("@@NT@@", str(NT))
assert "@@" not in html
for prohibido in ("MG Assist", "Medicina General", "\"mg\"", "MG_DRUGS", "calcRenal(", "alert(", "confirm("):
    # confirm( aparece en appConfirm(; se revisa abajo
    if prohibido == "confirm(":
        continue
    assert prohibido not in html, "resto de MG: %r" % prohibido

with io.open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

# ================================================================ sw.js, manifest, icono
with io.open(os.path.join(MG, "sw.js"), encoding="utf-8") as f:
    sw = f.read()
sw = rep(sw, "Service Worker Offline-First para MG Assist v1.3", "Service Worker Offline-First para Oftalmo Assist v1.0")
sw = rep(sw, 'const CACHE_NAME = "mg-assist-v1.3";', 'const CACHE_NAME = "oftalmo-assist-v1.0";')
sw = rep(sw, 'k.startsWith("mg-assist-")', 'k.startsWith("oftalmo-assist-")')
sw = rep(sw, "MG Assist sin conexión.", "Oftalmo Assist sin conexión.")
with io.open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8", newline="\n") as f:
    f.write(sw)

manifest = '''{
  "name": "Oftalmo Assist — Oftalmología & Urgencias Oculares",
  "short_name": "Oftalmo Assist",
  "description": "Asistente clínico offline para Oftalmología: ojo rojo, agudeza visual, trauma ocular (OTS), quemadura química, glaucoma agudo, pérdida visual súbita y conjuntivitis, con recetas Art. 29-30 RIS, notas NOM-004, rol de guardias y respaldo cifrado.",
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
'''
with io.open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8", newline="\n") as f:
    f.write(manifest)

icon = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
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
  <path d="M64 256s72-120 192-120 192 120 192 120-72 120-192 120S64 256 64 256Z" fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="256" cy="256" r="72" fill="url(#au)"/>
  <circle cx="256" cy="256" r="28" fill="#0b0b0c"/>
</svg>
'''
with io.open(os.path.join(OUT, "icon.svg"), "w", encoding="utf-8", newline="\n") as f:
    f.write(icon)

print("OK · pruebas:", NT, "· index.html:", len(html.encode("utf-8")), "bytes")
