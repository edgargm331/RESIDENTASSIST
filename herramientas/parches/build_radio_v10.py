#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Radio Assist v1.0 (Radiologia e Imagen): genera apps/radio/ a partir de la plantilla A de apps/mg (MG v1.3).

Conserva la infraestructura de MG (encabezado y barra Base44, hojas modales, fichas Px, historial con hist_ttl,
rol, respaldo cifrado AES-GCM, Vision IA con recorte + candado + re-codificacion JPEG) y sustituye el contenido
clinico por el de Radiologia. Cada reemplazo de MG se hace con rep(viejo, nuevo, veces) y falla si el conteo no coincide.
Uso: build_radio_v10.py <repo residentassist>
"""
import json, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
mg_dir = root / "apps" / "mg"
out_dir = root / "apps" / "radio"
out_dir.mkdir(parents=True, exist_ok=True)
SRC = (mg_dir / "index.html").read_text(encoding="utf-8")
# MG ya sube de version por su cuenta: se normalizan los textos de version/contador para no depender de ellos.
SRC = re.sub(r"MG Assist v1\.\d+", "MG Assist v1.3", SRC)
SRC = re.sub(r"\d+ (pruebas|PRUEBAS|Pruebas)", lambda m: "36 " + m.group(1), SRC)
SRC = re.sub(r'specialty: "mg", version: "1\.\d+"', 'specialty: "mg", version: "1.3"', SRC)
SRC = re.sub(r"Ejecutar pruebas \(\d+\)", "Ejecutar pruebas (36)", SRC)


def rep(text, old, new, times=1):
    n = text.count(old)
    assert n == times, "conteo %d != %d para: %r" % (n, times, old[:90])
    return text.replace(old, new)


def between(text, start, end, include_start=True, include_end=False):
    """Devuelve text[start:end] con marcadores unicos."""
    assert text.count(start) == 1, "marcador inicial no unico (%d): %r" % (text.count(start), start[:80])
    i = text.index(start)
    j = text.index(end, i + len(start))
    assert text.count(end) >= 1
    a = i if include_start else i + len(start)
    b = j + len(end) if include_end else j
    return text[a:b]


def cut(text, start, end, repl=""):
    """Reemplaza text[start:end) (end excluido) por repl, con marcadores unicos."""
    assert text.count(start) == 1, "cut: marcador inicial no unico (%d): %r" % (text.count(start), start[:80])
    i = text.index(start)
    j = text.index(end, i + len(start))
    return text[:i] + repl + text[j:]


# ----------------------------------------------------------------------------------------------
# Datos de las guias (una sola fuente para pantalla, resumenes y pruebas)
# ----------------------------------------------------------------------------------------------
GUIAS = {
    "birads": ("BI-RADS", "ACR BI-RADS Atlas, 5.ª edición (2013)."),
    "tirads": ("TI-RADS", "ACR TI-RADS 2017 (Tessler et al., J Am Coll Radiol 2017)."),
    "lirads": ("LI-RADS", "ACR CT/MRI LI-RADS v2018."),
    "lungrads": ("Lung-RADS", "ACR Lung-RADS v2022 (tamizaje con TC de baja dosis)."),
    "pirads": ("PI-RADS", "ACR/ESUR PI-RADS v2.1 (Turkbey et al., Eur Urol 2019)."),
    "orads": ("O-RADS US", "ACR O-RADS US v2022."),
    "bosniak": ("Bosniak", "Clasificación de Bosniak 2019 (Silverman et al., Radiology 2019)."),
    "fleischner": ("Fleischner", "Fleischner Society 2017: nódulos pulmonares incidentales (MacMahon et al., Radiology 2017)."),
    "yod": ("Contraste yodado", "ACR–NKF Consensus Statement 2020 sobre contraste yodado y función renal (Davenport et al., Radiology 2020); metformina según ACR Manual on Contrast Media (versión web vigente, 2026)."),
    "pre": ("Premedicación", "ACR Manual on Contrast Media (versión web vigente, 2026): premedicación por reacción alérgica previa (esquemas electivos y acelerado)."),
    "gd": ("Gadolinio", "ACR Manual on Contrast Media (versión web vigente, 2026): grupos de agentes (I y II; gadoxetato reclasificado a II por el ACR en abril de 2024) y fibrosis sistémica nefrogénica (FSN)."),
    "emb": ("Embarazo y radiación", "ACOG Committee Opinion 723 (2017), tabla 2, y ACR–SPR Practice Parameter for Imaging Pregnant or Potentially Pregnant Patients with Ionizing Radiation (2018)."),
    "rxtor": ("Rx de tórax", "Lista de verificación didáctica (ABCDE); no es una guía normativa. Texto de referencia a citar: POR PRECISAR."),
    "rxabd": ("Rx de abdomen", "Lista de verificación didáctica; no es una guía normativa. Texto de referencia a citar: POR PRECISAR."),
    "vision": ("Vision IA", "Apoyo orientativo: no sustituye la interpretación del radiólogo."),
}

# ----------------------------------------------------------------------------------------------
# Ayudantes de HTML
# ----------------------------------------------------------------------------------------------
def esc(s):
    return s


def opt(v, t, selected=False):
    return '<option value="%s"%s>%s</option>' % (v, " selected" if selected else "", t)


def select(id_, label, opts, extra=""):
    return ('<label class="field">%s<span class="select-wrap"><select id="%s"%s>%s</select>'
            '<svg class="ic"><use href="#i-chevron"/></svg></span></label>') % (
        label, id_, extra, "".join(opt(*o) for o in opts))


def number(id_, label, ph, mn, mx, step="1", mode="decimal"):
    return ('<label class="field">%s<input type="number" id="%s" inputmode="%s" min="%s" max="%s" step="%s" placeholder="%s" /></label>'
            % (label, id_, mode, mn, mx, step, ph))


def check(id_, text, cls="", extra=""):
    return '<label class="check-pill%s"><input type="checkbox" id="%s"%s /> %s</label>' % (
        (" " + cls) if cls else "", id_, (" " + extra) if extra else "", text)


def panel(key, icon, title, body, active=False, extra_actions=""):
    short, cita = GUIAS[key]
    return """
        <div id="calc-%(k)s" class="calc-panel%(act)s">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-%(icon)s"/></svg>%(title)s</h3><span class="badge" id="%(k)s-badge">--</span></div>
%(body)s
            <div id="%(k)s-res" class="alert"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg js-copy" data-sum="%(k)s"><svg class="ic"><use href="#i-clip"/></svg>Copiar</button>
              <button type="button" class="btn btn-secondary btn-lg js-save" data-sum="%(k)s"><svg class="ic"><use href="#i-save"/></svg>Guardar</button>
            </div>%(extra)s
            <div class="ref-text"><strong>Guía vigente:</strong> %(cita)s</div>
          </div>
        </div>""" % dict(k=key, act=" active" if active else "", icon=icon, title=title, body=body, cita=cita, extra=extra_actions)


def tile(key, icon, title, sub, active=False, val="--"):
    return """          <button type="button" class="tile%s" data-calc="%s">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-%s"/></svg></span><span class="tile-val" id="tile-%s-val">%s</span></div>
            <span class="tile-title">%s</span><span class="tile-sub">%s</span>
          </button>""" % (" active" if active else "", key, icon, key, val, title, sub)


def grid2(*items):
    return '<div class="grid-2">' + "".join(items) + "</div>"


def checks(*items):
    return '<div class="checks">' + "".join(items) + "</div>"


# ----------------------------------------------------------------------------------------------
# 1) Cabecera (head + CSS) y sprite
# ----------------------------------------------------------------------------------------------
head_end = SRC.index("<body class=\"dark\">")
head = SRC[:head_end]
head = rep(head, 'content="MG Assist" />', 'content="Radio Assist" />')
head = rep(head, "<title>MG Assist — Medicina General &amp; Primer Contacto</title>",
           "<title>Radio Assist — Radiología e Imagen</title>")
head = rep(head, "MG Assist v1.3 · Tema \"Base44\"", "Radio Assist v1.0 · Tema \"Base44\"")
# CSS exclusivo de MG (grabadora, receta, glosario, notas, impresion)
head = cut(head, "    /* ---------- Grabadora ---------- */", "    /* ---------- Receta items & Rol & Historial ---------- */")
head = cut(head, "    .rx-item { margin-top", "    .history-item {")
head = rep(head, "    .nota-output { min-height: 280px; font-family: var(--mono); font-size: 12.5px; line-height: 1.5; margin-top: 10px; }\n", "")
head = cut(head, "    .glossary-row {", "    .toast {")
head = cut(head, "    /* ---------- Hoja de Impresión / PDF", "  </style>")
head = rep(head, "/* ---------- Receta items & Rol & Historial ---------- */", "/* ---------- Rol & Historial ---------- */")
RADIO_CSS = """
    /* ---------- Radio Assist v1.0 ---------- */
    .chk-row { display: flex; width: 100%; align-items: flex-start; margin-top: 8px; }
    .chk-row > span { min-width: 0; }
    .chk-row small { display: block; margin-top: 2px; font-weight: 500; color: var(--muted); line-height: 1.35; }
    .rd-line { padding: 10px 12px; border-radius: 13px; background: var(--inset); border: 1px solid var(--line); margin-top: 8px; font-size: 13.5px; line-height: 1.45; color: var(--text); overflow-wrap: anywhere; }
    .por-precisar { font-weight: 800; color: var(--warn-ink); background: var(--warn-bg); border: 1px solid var(--warn-line); border-radius: 6px; padding: 0 5px; font-size: 0.92em; white-space: nowrap; }
    .guide-row { padding: 10px 12px; border-radius: 13px; background: var(--inset); border: 1px solid var(--line); margin-top: 8px; font-size: 13px; line-height: 1.42; overflow-wrap: anywhere; }
    .guide-row strong { color: var(--gold-text); }
    .alert, .output-box, .ref-text, .cfg-help { overflow-wrap: anywhere; }
"""
head = rep(head, "  </style>", RADIO_CSS + "  </style>")

body_start = SRC.index("<body class=\"dark\">")
sprite_end = SRC.index("  <header class=\"app-header no-print\">")
sprite = SRC[body_start:sprite_end]
sprite = rep(sprite, "mgBg", "raBg", 2)
sprite = rep(sprite, "mgAu", "raAu", 3)
# Marca propia: placa radiografica con lesion y retícula
brand_old = re.search(r'    <symbol id="i-brand".*?</symbol>\n', sprite, re.S).group(0)
brand_new = ('    <symbol id="i-brand" viewBox="0 0 512 512"><g stroke="none"><rect width="512" height="512" rx="112" fill="url(#raBg)"/></g>'
             '<g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"><rect x="120" y="112" width="272" height="288" rx="44"/>'
             '<path d="M256 112v288M120 256h272" stroke-width="14" opacity="0.55"/></g><circle cx="318" cy="198" r="38" fill="url(#raAu)" stroke="none"/>'
             '<path d="M170 330c28-44 64-44 92 0s64 44 92 0" fill="none" stroke="url(#raAu)" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></symbol>\n')
sprite = rep(sprite, brand_old, brand_new)

# ----------------------------------------------------------------------------------------------
# 2) Encabezado, barra de atajos, aviso de actualizacion
# ----------------------------------------------------------------------------------------------
header = """  <header class="app-header no-print">
    <div class="app-header-in">
      <svg class="brand-mark" aria-hidden="true"><use href="#i-brand"/></svg>
      <div class="brand-copy">
        <span class="greet" id="header-greeting">Buenos días · Radiología e Imagen</span>
        <h1>Radio Assist <span class="spec-pill">RAD · v1.0</span></h1>
      </div>
      <div class="header-actions">
        <button class="hbtn hbtn-px" id="btn-new-patient" type="button" title="Ficha del paciente"><svg class="ic"><use href="#i-user"/></svg><span id="px-chip-label">Px</span></button>
        <button class="hbtn hbtn-round" id="btn-theme" type="button" aria-label="Alternar tema"><svg class="ic"><use href="#i-sun"/></svg></button>
        <button class="hbtn hbtn-round" id="btn-settings" type="button" aria-label="Ajustes"><svg class="ic"><use href="#i-settings"/></svg></button>
      </div>
    </div>
  </header>

  <div id="quick-strip" class="no-print" data-mod="quick-strip" role="toolbar" aria-label="Atajos clínicos">
    <button type="button" class="quick-chip" data-qact="tirads"><svg class="ic"><use href="#i-shield"/></svg>TI-RADS</button>
    <button type="button" class="quick-chip" data-qact="lung"><svg class="ic"><use href="#i-activity"/></svg>Lung-RADS</button>
    <button type="button" class="quick-chip" data-qact="fleischner"><svg class="ic"><use href="#i-search"/></svg>Fleischner</button>
    <button type="button" class="quick-chip" data-qact="birads"><svg class="ic"><use href="#i-heart"/></svg>BI-RADS</button>
    <button type="button" class="quick-chip" data-qact="tfg"><svg class="ic"><use href="#i-droplets"/></svg>TFG y contraste</button>
    <button type="button" class="quick-chip" data-qact="premed"><svg class="ic"><use href="#i-pill"/></svg>Premedicación</button>
    <button type="button" class="quick-chip" data-qact="rxtor"><svg class="ic"><use href="#i-book"/></svg>Rx de tórax</button>
    <button type="button" class="quick-chip" data-qact="vision"><svg class="ic"><use href="#i-camera"/></svg>Vision IA</button>
  </div>

  <main>
    <div id="pwa-update-bar" class="alert ok hidden no-print" style="margin:12px var(--gutter) 0;display:flex;align-items:center;justify-content:space-between;gap:10px">
      <span><strong>Nueva versión lista.</strong> Actualiza al terminar tu lectura.</span>
      <button type="button" class="btn btn-primary btn-sm" id="btn-pwa-reload">Actualizar</button>
    </div>
"""

# ----------------------------------------------------------------------------------------------
# 3) Pestaña Inicio
# ----------------------------------------------------------------------------------------------
guias_rows = "".join('<div class="guide-row"><strong>%s</strong> · %s</div>' % (GUIAS[k][0], GUIAS[k][1]) for k in
                     ["birads", "tirads", "lirads", "lungrads", "pirads", "orads", "bosniak", "fleischner", "yod", "pre", "gd", "emb"])

tab_inicio = """
    <section id="tab-calc" class="tab-panel active">
      <div class="pad">
        <div class="quick-search-wrap no-print">
          <div class="quick-search-box">
            <svg class="ic" style="color:var(--muted)"><use href="#i-search"/></svg>
            <input type="text" id="quick-jump-input" placeholder="Buscar RADS, contraste, Fleischner, Rx (ej. TI-RADS, TFG)..." autocomplete="off" />
            <button type="button" id="quick-jump-clear" class="hidden icon-round" style="width:30px;height:30px" aria-label="Limpiar"><svg class="ic"><use href="#i-x"/></svg></button>
          </div>
          <div id="quick-jump-menu" class="quick-jump-menu hidden"></div>
        </div>

        <div class="kpi-grid no-print" data-mod="home-kpis">
          <button type="button" class="kpi-card" id="kpi-card-notas">
            <span class="kpi-ico"><svg class="ic"><use href="#i-file"/></svg></span>
            <span class="kpi-num" id="kpi-notas-count">0</span>
            <span class="kpi-lbl">Resultados guardados</span>
          </button>
          <button type="button" class="kpi-card" id="kpi-card-px">
            <span class="kpi-ico"><svg class="ic"><use href="#i-user"/></svg></span>
            <span class="kpi-num" id="kpi-px-status">Sin Px</span>
            <span class="kpi-lbl" id="kpi-px-sub">Toca para capturar ficha</span>
          </button>
        </div>

        <button type="button" class="hero-card no-print" id="hero-banner-rads" data-mod="home-hero">
          <span class="tag tag-gold">ACCIÓN RÁPIDA</span> <span class="tag">ACR · Fleischner</span>
          <span class="hero-title">Calculadoras RADS y seguimiento</span>
          <span class="hero-desc">BI-, TI-, LI-, Lung-, PI- y O-RADS, Bosniak y Fleischner con categoría y conducta.</span>
        </button>

        <div class="quick-3 no-print" data-mod="home-quick3">
          <button type="button" class="q3" id="q3-con"><span class="q3-ico blue"><svg class="ic"><use href="#i-droplets"/></svg></span><span>Contraste</span></button>
          <button type="button" class="q3" id="q3-lect"><span class="q3-ico rose"><svg class="ic"><use href="#i-book"/></svg></span><span>Lectura Rx</span></button>
          <button type="button" class="q3" id="q3-rol"><span class="q3-ico gold"><svg class="ic"><use href="#i-calendar"/></svg></span><span>Rol / Hist.</span></button>
        </div>
      </div>

      <div class="band band-alt">
        <div class="section-hdr no-print"><h2>Guías vigentes en la app</h2></div>
        <div class="alert warn"><strong>Texto clínico pendiente de aprobación del médico.</strong> Lo que no se pudo verificar está marcado como POR PRECISAR. Las calculadoras apoyan, no sustituyen, la interpretación del radiólogo.</div>
        %(guias)s
      </div>
    </section>
""" % dict(guias=guias_rows)

# ----------------------------------------------------------------------------------------------
# 4) Pestaña RADS
# ----------------------------------------------------------------------------------------------
BIRADS_OPTS = [("", "Elige la categoría final..."), ("0", "0 · Incompleto"), ("1", "1 · Negativo"), ("2", "2 · Benigno"),
               ("3", "3 · Probablemente benigno"), ("4A", "4A · Baja sospecha"), ("4B", "4B · Sospecha moderada"),
               ("4C", "4C · Sospecha alta"), ("5", "5 · Altamente sugestivo de malignidad"), ("6", "6 · Malignidad comprobada por biopsia")]

p_birads = panel("birads", "heart", "BI-RADS (mama)", select("bi-cat", "Categoría de evaluación final", BIRADS_OPTS) +
                 '<p class="cfg-help">Mamografía, ultrasonido y RM de mama. Elige la categoría que asignó el radiólogo; la app da la probabilidad de malignidad y la conducta.</p>', active=True)

TI_COMP = [("", "Elige..."), ("quis", "Quístico o casi completamente quístico (0; sin sumar más)"), ("esp", "Espongiforme (0; sin sumar más)"), ("1", "Mixto quístico y sólido (1)"),
           ("2", "Sólido o casi completamente sólido (2)"), ("2", "No determinable por calcificación (2)")]
TI_ECO = [("", "Elige..."), ("an", "Anecoico (0; solo en quísticos)"), ("1", "Hiper- o isoecoico (1)"), ("2", "Hipoecoico (2)"),
          ("3", "Marcadamente hipoecoico (3)"), ("1", "No determinable (1)")]
TI_FORMA = [("", "Elige..."), ("0", "Más ancho que alto (0)"), ("3", "Más alto que ancho (3)")]
TI_MARG = [("", "Elige..."), ("0", "Liso (0)"), ("0", "Mal definido (0)"), ("2", "Lobulado o irregular (2)"),
           ("3", "Extensión extratiroidea (3)"), ("0", "No determinable (0)")]
p_tirads = panel("tirads", "shield", "TI-RADS (tiroides)",
                 select("ti-comp", "Composición", TI_COMP) + select("ti-eco", "Ecogenicidad", TI_ECO) +
                 grid2(select("ti-forma", "Forma", TI_FORMA), select("ti-marg", "Margen", TI_MARG)) +
                 '<div class="mini-label">Focos ecogénicos (suma si hay varios)</div>' +
                 checks(check("ti-f1", "Macrocalcificaciones (1)", extra='class="ti-foci" data-pts="1"'),
                        check("ti-f2", "Calcificación periférica en anillo (2)", extra='class="ti-foci" data-pts="2"'),
                        check("ti-f3", "Focos ecogénicos puntiformes (3)", extra='class="ti-foci" data-pts="3"')) +
                 number("ti-mm", "Diámetro mayor del nódulo (mm)", "12", "1", "150", "1"))

p_lirads = panel("lirads", "droplets", "LI-RADS (hígado, TC/RM)",
                 '<div class="alert warn" style="margin-top:0">Solo en población de riesgo (cirrosis, hepatitis B crónica o antecedente de CHC). No aplica en menores de 18 años ni en cirrosis por fibrosis hepática congénita o enfermedad vascular hepática.</div>' +
                 select("li-tipo", "Tipo de observación", [
                     ("std", "Estándar: aplicar criterios mayores"), ("nc", "No categorizable por imagen (LR-NC)"),
                     ("lr1", "Definitivamente benigna (LR-1)"), ("lr2", "Probablemente benigna (LR-2)"),
                     ("tiv", "Trombo tumoral en vena (LR-TIV)"),
                     ("lrm", "Probable o definitivamente maligna, no específica de CHC (LR-M): targetoide, realce en anillo, etc.")]) +
                 grid2(select("li-aphe", "Hiperrealce arterial (APHE)", [("", "Elige..."), ("no", "Sin APHE"), ("nr", "APHE no en anillo")]),
                       number("li-mm", "Tamaño (mm)", "25", "1", "300", "1")) +
                 '<div class="mini-label">Otros criterios mayores presentes</div>' +
                 checks(check("li-lav", "Lavado no periférico"), check("li-cap", "Cápsula con realce"),
                        check("li-cre", "Crecimiento umbral (≥ 50 % en ≤ 6 meses)")) +
                 '<p class="cfg-help">El ajuste por características accesorias no está automatizado: POR PRECISAR (aplícalo manualmente en la categoría).</p>')

LU_TIPO = [("", "Elige..."), ("solido", "Sólido"), ("parte", "Parcialmente sólido"), ("vidrio", "Vidrio esmerilado (no sólido)"),
           ("inc", "Estudio incompleto o por comparar (categoría 0)")]
LU_EST = [("base", "Basal (detección inicial)"), ("estable", "Estable en seguimiento (sin cambios)"), ("nuevo", "Nuevo en el seguimiento"), ("crece", "Con crecimiento (&gt; 1.5 mm en 12 meses)")]
p_lung = panel("lungrads", "activity", "Lung-RADS (tamizaje TCBD)",
               '<p class="cfg-help">Para TC de baja dosis de tamizaje. Para nódulos incidentales usa Fleischner.</p>' +
               grid2(select("lu-tipo", "Tipo de nódulo", LU_TIPO), select("lu-estado", "Estado", LU_EST)) +
               grid2(number("lu-mm", "Diámetro medio total (mm)", "7", "1", "200", "0.5"),
                     number("lu-sol", "Componente sólido (mm, si es parcialmente sólido)", "4", "0", "200", "0.5")) +
               checks(check("lu-benigno", "Calcificación benigna completa/central/en palomita/concéntrica, o contenido graso"),
                      check("lu-endo", "Nódulo endobronquial"),
                      check("lu-x4", "Rasgos que aumentan la sospecha (espiculación, adenopatía, etc.)"),
                      check("lu-s", "Hallazgo significativo no pulmonar (modificador S)")) +
               '<p class="cfg-help">Quistes atípicos, hallazgos infecciosos y otros casos especiales: POR PRECISAR (valorar con el radiólogo).</p>')

p_pirads = panel("pirads", "user", "PI-RADS v2.1 (próstata, RM)",
                 grid2(select("pi-zona", "Zona de la lesión", [("", "Elige..."), ("pz", "Zona periférica (domina DWI)"), ("tz", "Zona de transición (domina T2W)")]),
                       select("pi-dce", "DCE (solo zona periférica)", [("na", "No aplica o no realizada"), ("neg", "Negativa"), ("pos", "Positiva")])) +
                 grid2(select("pi-t2", "Puntaje T2W", [("", "--"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4"), ("5", "5")]),
                       select("pi-dwi", "Puntaje DWI/ADC", [("", "--"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4"), ("5", "5")])))

OR_MENO = [("pre", "Premenopáusica"), ("pos", "Posmenopáusica")]
OR_PAT = [("", "Elige..."), ("simple", "Quiste simple (anecoico, uniloculado, pared lisa)"),
          ("tipica", "Lesión benigna típica (hemorrágico, endometrioma, dermoide)"),
          ("hidro", "Hidrosálpinx (cualquier tamaño)"),
          ("unilocular", "Uniloculado o biloculado liso, sin componente sólido (no típico)"),
          ("multi", "Multiloculado sin componente sólido"),
          ("uniso", "Uniloculado con componente sólido"),
          ("multiso", "Bi o multiloculado con componente sólido"),
          ("solido", "Sólido, contorno liso"), ("solidoirr", "Sólido, contorno irregular"),
          ("asc", "Ascitis o nodularidad peritoneal sugestiva de carcinomatosis")]
p_orads = panel("orads", "sparkles", "O-RADS US v2022 (anexos)",
                grid2(select("or-meno", "Estado menstrual", OR_MENO), number("or-cm", "Diámetro mayor (cm)", "4.5", "0.1", "40", "0.1")) +
                select("or-pat", "Patrón ecográfico", OR_PAT) +
                select("or-cs", "Score Doppler color", [("", "--"), ("1", "1 · sin flujo"), ("2", "2 · mínimo"), ("3", "3 · moderado"), ("4", "4 · marcado")]) +
                checks(check("or-irr", "Pared o septos irregulares"), check("or-sombra", "Sólido liso con sombra acústica")) +
                '<p class="cfg-help">Captura el Doppler para multiloculados, lesiones con componente sólido y sólidos. Hemorrágico en posmenopausia y otros casos especiales: valorar con el radiólogo.</p>')

BO_OPTS = [("", "Elige el hallazgo de mayor categoría..."),
           ("I", "Quiste simple: líquido homogéneo, pared fina, sin septos, calcificaciones ni realce"),
           ("II", "Pocos (1–3) septos finos y/o calcificación; o hiperatenuante homogéneo ≥ 70 UH sin contraste y sin realce (cualquier tamaño)"),
           ("IIF", "Pared o septos lisos mínimamente engrosados (3 mm) con realce, o ≥ 4 septos finos con realce"),
           ("III", "Pared o septos con realce engrosados (≥ 4 mm) o irregulares"),
           ("IV", "Nódulo con realce (protrusión convexa ≥ 4 mm con ángulos obtusos, o cualquier tamaño con ángulos agudos)")]
p_bosniak = panel("bosniak", "flask", "Bosniak 2019 (quistes renales)",
                  select("bo-cls", "Hallazgo en TC / RM", BO_OPTS) +
                  '<p class="cfg-help">Descriptores resumidos; los umbrales de densidad (UH) y de grosor exactos: POR PRECISAR (verificar contra la clasificación original).</p>')

FL_TIPO = [("", "Elige..."), ("solido", "Sólido"), ("vidrio", "Vidrio esmerilado puro"), ("parte", "Parcialmente sólido")]
p_fleischner = panel("fleischner", "search", "Fleischner 2017 (nódulo incidental)",
                     '<div class="alert warn" style="margin-top:0">Solo en ≥ 35 años, sin cáncer conocido ni inmunosupresión, y fuera de tamizaje. Mide el promedio del eje largo y corto, redondeado al mm.</div>' +
                     grid2(select("fl-tipo", "Tipo", FL_TIPO), select("fl-mult", "Número", [("uno", "Único"), ("mult", "Múltiples")])) +
                     grid2(number("fl-mm", "Diámetro medio (mm)", "7", "1", "100", "1"),
                           select("fl-riesgo", "Riesgo (solo sólidos)", [("bajo", "Bajo"), ("alto", "Alto")])) +
                     '<p class="cfg-help">Alto riesgo: tabaquismo, antecedente familiar, enfisema o fibrosis, nódulo espiculado, lóbulo superior (criterios del consenso).</p>')

tab_rads = """
    <section id="tab-rads" class="tab-panel">
      <div class="band band-alt">
        <div class="section-hdr no-print"><h2>RADS y seguimiento (8)</h2></div>
        <div class="tile-grid no-print" id="rads-subnav">
%(tiles)s
        </div>
%(panels)s
      </div>
    </section>
""" % dict(
    tiles="\n".join([
        tile("birads", "heart", "BI-RADS", "Mama · categoría y conducta", True),
        tile("tirads", "shield", "TI-RADS", "Tiroides · puntos y PAAF"),
        tile("lirads", "droplets", "LI-RADS", "Hígado CT/MRI v2018"),
        tile("lungrads", "activity", "Lung-RADS", "Tamizaje v2022"),
        tile("pirads", "user", "PI-RADS", "Próstata v2.1"),
        tile("orads", "sparkles", "O-RADS US", "Anexos v2022"),
        tile("bosniak", "flask", "Bosniak 2019", "Quistes renales"),
        tile("fleischner", "search", "Fleischner", "Nódulo incidental 2017"),
    ]),
    panels="".join([p_birads, p_tirads, p_lirads, p_lung, p_pirads, p_orads, p_bosniak, p_fleischner]))

# ----------------------------------------------------------------------------------------------
# 5) Pestaña Contraste
# ----------------------------------------------------------------------------------------------
renal_card = """
        <div class="card no-print" id="ctr-renal-card" style="margin-bottom:14px">
          <div class="card-head"><h3><svg class="ic gold"><use href="#i-activity"/></svg>Función renal</h3><span class="tag">CKD-EPI 2021</span></div>
          <div class="inset">
            <div class="grid-2">
              %(edad)s
              %(sexo)s
              %(cr)s
              %(egfr)s
            </div>
            <div class="checks">%(aki)s%(dial)s</div>
          </div>
          <div class="metric-row">
            <div class="metric-box"><div class="metric-label">TFG estimada</div><div class="metric-val" id="ctr-egfr-val">--</div><div class="metric-sub" id="ctr-egfr-src">Captura datos</div></div>
          </div>
          <div class="ref-text">CKD-EPI 2021 sin factor racial (Inker et al., NEJM 2021), solo en ≥ 18 años. En menores de 18 años captura la TFG calculada (Schwartz).</div>
        </div>""" % dict(
    edad=number("ctr-edad", "Edad (años)", "55", "1", "110", "1", "numeric"),
    sexo=select("ctr-sexo", "Sexo", [("", "Elegir..."), ("M", "Masculino"), ("F", "Femenino")]),
    cr=number("ctr-cr", "Creatinina (mg/dL)", "1.0", "0.1", "20", "0.05"),
    egfr=number("ctr-egfr", "o TFG directa (mL/min/1.73 m²)", "60", "1", "200", "1"),
    aki=check("ctr-aki", "Lesión renal aguda (AKI)", "danger-pill"),
    dial=check("ctr-dial", "En diálisis", "danger-pill"))

p_yod = panel("yod", "droplets", "Contraste yodado: TFG y nefropatía",
              '<div class="checks">' + check("yod-ia", "Intraarterial con exposición renal de primer paso") +
              check("yod-metf", "Toma metformina") + "</div>" +
              '<p class="cfg-help">Usa la TFG de la tarjeta superior. Aplica a contraste yodado IV; para vía intraarterial se agrega una advertencia.</p>', active=True)

PRE_ESQ = [("pred", "A · Prednisona VO + difenhidramina (electivo, ≥ 13 h)"), ("mp", "B · Metilprednisolona VO (electivo, ≥ 12 h)"),
           ("iv", "C · Acelerado IV (urgente, ≥ 4–5 h)")]
p_pre = panel("pre", "pill", "Premedicación por reacción previa",
              '<div class="alert info" style="margin-top:0">Indicada tras una reacción alérgica moderada o grave previa al mismo tipo de contraste; valora cambiar el agente. La alergia a mariscos o al yodo tópico no es una indicación específica. La premedicación no garantiza evitar la reacción: ten listo el manejo de reacciones agudas.</div>' +
              '<div id="pre-ficha-note" class="alert warn hidden"></div>' +
              select("pre-esq", "Esquema", PRE_ESQ) +
              grid2(number("pre-edad", "Edad (años)", "40", "0", "110", "0.5"), number("pre-peso", "Peso (kg)", "70", "2", "250", "0.5")) +
              '<label class="field" style="margin-top:12px">Hora del estudio (opcional, calcula los horarios)<input type="time" id="pre-hora" /></label>')

p_gd = panel("gd", "flask", "Gadolinio: grupos ACR y FSN",
             select("gd-agente", "Agente", [("", "Elige...")]) +
             '<p class="cfg-help">Usa la TFG y los datos de AKI/diálisis de la tarjeta superior.</p>')

p_emb = panel("emb", "shield", "Embarazo y radiación",
              '<div id="emb-ficha-note" class="alert warn hidden"></div>' +
              select("emb-estudio", "Estudio", [("", "Elige...")]) +
              '<p class="cfg-help">Dosis fetales aproximadas (rango publicado). No sustituyen la dosimetría del servicio.</p>')

tab_cont = """
    <section id="tab-cont" class="tab-panel">
      <div class="band band-alt">
        <div class="section-hdr no-print"><h2>Contraste y embarazo (4)</h2></div>
%(renal)s
        <div class="tile-grid no-print" id="cont-subnav">
%(tiles)s
        </div>
%(panels)s
      </div>
    </section>
""" % dict(
    renal=renal_card,
    tiles="\n".join([
        tile("yod", "droplets", "Yodado y TFG", "Nefropatía y metformina", True),
        tile("pre", "pill", "Premedicación", "Reacción previa"),
        tile("gd", "flask", "Gadolinio", "Grupos ACR y FSN"),
        tile("emb", "shield", "Embarazo", "Dosis fetal y conducta"),
    ]),
    panels="".join([p_yod, p_pre, p_gd, p_emb]))

# ----------------------------------------------------------------------------------------------
# 6) Pestaña Lectura (listas de verificación + Vision IA)
# ----------------------------------------------------------------------------------------------
def checklist_panel(key, icon, title, active=False):
    short, cita = GUIAS[key]
    return """
        <div id="calc-%(k)s" class="calc-panel%(act)s">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-%(icon)s"/></svg>%(title)s</h3><span class="badge" id="%(k)s-badge">0/0</span></div>
            <p class="cfg-help">Marca cada paso al revisarlo. Los pasos sin marcar quedan como pendientes en el resumen.</p>
            <div id="%(k)s-list"></div>
            <div id="%(k)s-res" class="alert"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg js-copy" data-sum="%(k)s"><svg class="ic"><use href="#i-clip"/></svg>Copiar</button>
              <button type="button" class="btn btn-secondary btn-lg js-save" data-sum="%(k)s"><svg class="ic"><use href="#i-save"/></svg>Guardar</button>
            </div>
            <div class="btn-stack"><button type="button" class="btn btn-ghost-gold btn-sm" data-reset="%(k)s"><svg class="ic"><use href="#i-refresh"/></svg>Reiniciar lista</button></div>
            <div class="ref-text"><strong>Guía vigente:</strong> %(cita)s</div>
          </div>
        </div>""" % dict(k=key, act=" active" if active else "", icon=icon, title=title, cita=cita)


p_vision = """
        <div id="calc-vision" class="calc-panel">
          <div class="card" data-mod="ia-vision">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-camera"/></svg>Vision IA (lectura orientativa)</h3><span class="tag tag-gold">CANDADOS JS</span></div>
            <div class="alert warn" style="margin-top:0"><strong>La lectura de la IA es orientativa y no sustituye la interpretación del radiólogo.</strong> Correlaciona siempre con la clínica y con el estudio original.</div>
            <p class="cfg-help">La foto no debe incluir nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono, código de barras o QR. Al elegirla podrás recortarla; se envía solo el recorte, re-codificado a JPEG sin EXIF/GPS, y no se guarda en el teléfono.</p>
            <label class="field">Tipo de imagen
              <span class="select-wrap"><select id="vision-mode"><option value="torax">Radiografía de tórax</option><option value="abdomen">Radiografía de abdomen</option><option value="otra">Otra radiografía (columna, extremidades)</option><option value="captura">Captura de TC, RM o ecografía</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
            </label>
            <label class="file-drop">
              <svg class="ic gold"><use href="#i-camera"/></svg>
              <span><strong>Tomar o elegir foto recortada</strong><br/><small style="color:var(--muted)">Sin datos personales (LFPDPPP)</small></span>
              <input type="file" id="vision-file" accept="image/*" />
            </label>
            <div id="vision-preview-wrap" class="hidden" style="margin-top:12px">
              <img id="vision-preview" alt="Vista previa" style="max-width:150px;max-height:170px;border-radius:12px;border:1px solid var(--line);display:block;margin-bottom:8px" />
              <label class="check-pill danger-pill"><input type="checkbox" id="vision-pii-confirm" /> Confirmo foto sin datos personales</label>
            </div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary" id="btn-vision-run" disabled="disabled">Analizar con IA</button>
              <button type="button" class="btn btn-secondary" id="btn-vision-note">Copiar resumen limpio</button>
            </div>
            <div class="btn-stack"><button type="button" class="btn btn-ghost-gold btn-sm" id="btn-vision-save"><svg class="ic"><use href="#i-save"/></svg>Guardar en historial</button></div>
            <div id="vision-alerts"></div>
            <div class="output-box" id="vision-output"></div>
            <div class="ref-text"><strong>Guía vigente:</strong> %s</div>
          </div>
        </div>""" % GUIAS["vision"][1]

tab_lect = """
    <section id="tab-lect" class="tab-panel">
      <div class="band band-alt">
        <div class="section-hdr no-print"><h2>Lectura sistemática (3)</h2></div>
        <div class="tile-grid no-print" id="lect-subnav">
%(tiles)s
        </div>
%(panels)s
      </div>
    </section>
""" % dict(
    tiles="\n".join([
        tile("rxtor", "book", "Rx de tórax", "Lista de verificación", True, "0/0"),
        tile("rxabd", "clip", "Rx de abdomen", "Lista de verificación", False, "0/0"),
        tile("vision", "camera", "Vision IA", "Lectura orientativa"),
    ]),
    panels=checklist_panel("rxtor", "book", "Rx de tórax: lectura sistemática", True) + checklist_panel("rxabd", "clip", "Rx de abdomen: lectura sistemática") + p_vision)

# ----------------------------------------------------------------------------------------------
# 7) Pestaña Más (historial y rol, tomados de MG)
# ----------------------------------------------------------------------------------------------
more_tail = between(SRC, "        <!-- 5.2 HISTORIAL LOCAL LFPDPPP -->", "    </section>\n\n    <footer", True, False)
more_tail = rep(more_tail, '<div id="more-panel-historial" class="hidden">', '<div id="more-panel-historial">')
tab_more = """
    <section id="tab-more" class="tab-panel">
      <div class="band band-alt">
        <div class="seg seg-2 no-print" id="more-subnav">
          <button type="button" class="active" data-more="historial"><svg class="ic"><use href="#i-clock"/></svg>Historial</button>
          <button type="button" data-more="rol"><svg class="ic"><use href="#i-calendar"/></svg>Rol</button>
        </div>

""" + more_tail + "    </section>\n"

footer = """
    <footer class="app-foot no-print">
      <div class="foot-card">
        <strong>Radio Assist v1.0</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>
        Herramienta de apoyo clínico. No sustituye el juicio médico ni la interpretación del radiólogo.
      </div>
    </footer>
  </main>

  <!-- NAVEGACIÓN INFERIOR (5 PESTAÑAS) -->
  <nav class="bottom-nav no-print">
    <svg class="nav-brand" aria-hidden="true"><use href="#i-brand"/></svg>
    <div class="bottom-nav-in">
      <button type="button" class="nav-btn active" data-tab="tab-calc"><span class="ico"><svg class="ic"><use href="#i-calc"/></svg></span><span>Inicio</span></button>
      <button type="button" class="nav-btn" data-tab="tab-rads"><span class="ico"><svg class="ic"><use href="#i-activity"/></svg></span><span>RADS</span></button>
      <button type="button" class="nav-btn" data-tab="tab-cont"><span class="ico"><svg class="ic"><use href="#i-droplets"/></svg></span><span>Contraste</span></button>
      <button type="button" class="nav-btn" data-tab="tab-lect"><span class="ico"><svg class="ic"><use href="#i-book"/></svg></span><span>Lectura</span></button>
      <button type="button" class="nav-btn" data-tab="tab-more"><span class="ico"><svg class="ic"><use href="#i-grid"/></svg></span><span>Más</span></button>
    </div>
  </nav>

"""

# ----------------------------------------------------------------------------------------------
# 8) Hojas modales: ficha (propia), ajustes, recorte Vision IA y confirmacion (de MG)
# ----------------------------------------------------------------------------------------------
modal_ficha = """  <!-- MODAL FICHA DEL PACIENTE (Px) -->
  <div class="modal-backdrop" id="modal-ficha">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ficha-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="ficha-title">Ficha del paciente (Local)</h3><button type="button" class="icon-round" id="btn-close-ficha" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <p class="cfg-help">Llena automáticamente Contraste, premedicación y embarazo. Nombre y expediente nunca se envían a la IA.</p>
      <div class="modal-section">
        <h4>Pacientes activos <span class="badge" id="ficha-lista-count">0</span></h4>
        <div id="ficha-lista"></div>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nuevo paciente</button>
          <button type="button" class="btn btn-danger btn-sm" id="btn-ficha-borrar-todos">Borrar todos</button>
        </div>
      </div>
      <div class="modal-section">
        <h4>Identificación y datos para contraste</h4>
        <label class="field">Nombre (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" /></label>
        <div class="grid-2">
          <label class="field">Fecha nacimiento<input type="date" id="ficha-fnac" /></label>
          <label class="field">Edad (años)<input type="number" id="ficha-edad" step="0.5" placeholder="35" /></label>
          <label class="field">Sexo<span class="select-wrap"><select id="ficha-sexo"><option value="">--</option><option value="M">Masculino</option><option value="F">Femenino</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
          <label class="field">Estudio / Exp.<input type="text" id="ficha-folio" placeholder="TC abdomen / Exp." /></label>
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.5" placeholder="70" /></label>
          <label class="field">Creatinina (mg/dL)<input type="number" id="ficha-cr" step="0.05" placeholder="0.9" /></label>
        </div>
        <label class="field" style="margin-top:10px">Indicación / Dx<input type="text" id="ficha-dx" placeholder="Indicación del estudio" /></label>
        <div class="grid-2" style="margin-top:10px">
          <label class="field">Embarazo / Lactancia<span class="select-wrap"><select id="ficha-embarazo"><option value="no">No</option><option value="embarazo">Embarazo</option><option value="lactancia">Lactancia</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
        </div>
        <label class="field" style="margin-top:10px">Alergias<input type="text" id="ficha-alergias" placeholder="Niega o especificar (ej. contraste, penicilina)" /></label>
        <div class="checks">
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-reaccion" /> Reacción previa a contraste</label>
          <label class="check-pill"><input type="checkbox" id="ficha-metf" /> Toma metformina</label>
        </div>
        <div class="btn-row">
          <button type="button" class="btn btn-primary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar y sincronizar</button>
        </div>
      </div>
    </div>
  </div>

"""

modal_settings = between(SRC, "  <!-- MODAL AJUSTES -->", "  <!-- MODAL GLOSARIO MG -->")
modal_settings = rep(modal_settings, "Ajustes · MG Assist v1.3", "Ajustes · Radio Assist v1.0")
modal_settings = rep(modal_settings, "<h4>Autodiagnóstico determinístico (36 pruebas)</h4>",
                     '<h4 id="cfg-selftest-title">Autodiagnóstico determinístico (@@N@@ pruebas)</h4>')
modal_settings = rep(modal_settings, "Ejecutar pruebas (36)", "Ejecutar pruebas (@@N@@)")
modal_settings = rep(modal_settings, "Cifra en tu teléfono pacientes, historial, datos del médico y rol de guardias (sin credenciales IA).",
                     "Cifra en tu teléfono pacientes, historial, datos del médico y rol de guardias (sin credenciales IA). No pisa los datos de otras apps.")

modal_vision = between(SRC, "  <!-- MODAL VISION IA: RECORTE Y PRIVACIDAD", "  <!-- MODAL CONFIRMACIÓN PROPIO")
modal_confirm = between(SRC, "  <!-- MODAL CONFIRMACIÓN PROPIO", '  <div class="toast" id="toast"')

# ----------------------------------------------------------------------------------------------
# 9) JavaScript: infraestructura de MG (con cambios) + logica de Radiologia
# ----------------------------------------------------------------------------------------------
js_infra = between(SRC, "      /* =======================================================\n         CONFIGURACIÓN BASE", "      function appendToNota(")
js_infra = rep(js_infra, "CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → MG ASSIST)", "CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → RADIO ASSIST)")
js_infra = rep(js_infra, 'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.3", prefix: "ra_v1_" };',
               'const APP_META = { id: "radio-assist", name: "Radio Assist", specialty: "radiologia", version: "1.0", prefix: "ra_v1_" };')
js_infra = rep(js_infra, 'const APP_KEY = "mg";', 'const APP_KEY = "radio";')
js_infra = rep(js_infra, 'const RA_LEGACY_OWN = ["fichas", "active_ficha", "history", "modules"];',
               'const RA_LEGACY_OWN = []; // Radio nace en v1.0 dentro de /apps/: no hay claves viejas que migrar')

js_dates = between(SRC, "      function todayISO() {", "      function formatFechaMx(")

js_nav_a = between(SRC, "      /* ---------- Navegación, Saludo y Tema ---------- */", "      function switchCalcPanel(")
js_nav_a = rep(js_nav_a, '" · Medicina General"', '" · Radiología e Imagen"')

JS_NAV_B = r'''      function switchCalcPanel(calcKey) {
        const panel = $("calc-" + calcKey);
        if (!panel) return;
        const root = panel.closest(".tab-panel") || document;
        root.querySelectorAll(".tile-grid button[data-calc]").forEach((b) => b.classList.toggle("active", b.dataset.calc === calcKey));
        root.querySelectorAll(".calc-panel").forEach((p) => p.classList.toggle("active", p.id === "calc-" + calcKey));
        const rc = $("ctr-renal-card");
        if (rc && root.id === "tab-cont") rc.classList.toggle("hidden", calcKey === "pre" || calcKey === "emb");
      }
      function switchMorePanel(key) {
        $("more-subnav").querySelectorAll("button").forEach((b) => b.classList.toggle("active", b.dataset.more === key));
        ["historial", "rol"].forEach((k) => { $("more-panel-" + k).classList.toggle("hidden", k !== key); });
      }
      function goTo(tab, key) { switchTab(tab); if (key) switchCalcPanel(key); }

      document.querySelectorAll(".nav-btn").forEach((b) => b.addEventListener("click", () => switchTab(b.dataset.tab)));
      document.querySelectorAll(".tile-grid button[data-calc]").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));
      $("more-subnav").querySelectorAll("button").forEach((b) => b.addEventListener("click", () => switchMorePanel(b.dataset.more)));
      $("btn-theme").addEventListener("click", () => applyTheme(!document.body.classList.contains("dark")));

      $("hero-banner-rads").addEventListener("click", () => goTo("tab-rads", "birads"));
      $("q3-con").addEventListener("click", () => goTo("tab-cont", "yod"));
      $("q3-lect").addEventListener("click", () => goTo("tab-lect", "rxtor"));
      $("q3-rol").addEventListener("click", () => { switchTab("tab-more"); switchMorePanel("rol"); });
      $("kpi-card-notas").addEventListener("click", () => { switchTab("tab-more"); switchMorePanel("historial"); });
      $("kpi-card-px").addEventListener("click", () => openFichaModal());

'''

# Contenido clinico (funciones puras + calculadoras). Los guiones de los textos van en espanol de Mexico.
JS_RAD = r'''      /* =======================================================
         RADIOLOGÍA · FUNCIONES PURAS Y CALCULADORAS
         Cada panel cita su guía vigente en pantalla. Lo no verificado va como POR PRECISAR.
      ======================================================= */
      const GUIAS = @@GUIAS@@;
      const calcSummaries = {};
      const n1 = (x) => String(Math.round(x * 10) / 10);
      const plain = (h) => String(h).replace(/<br\s*\/?>/gi, "\n").replace(/<\/?[a-z][^>]*>/gi, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
      const numOrNaN = (id) => { const v = parseFloat($(id).value); return Number.isFinite(v) ? v : NaN; };

      function paint(key, cls, html, tileTxt) {
        const r = $(key + "-res");
        if (r) { r.className = "alert " + cls; r.innerHTML = html.replace(/POR PRECISAR/g, '<span class="por-precisar">POR PRECISAR</span>'); }
        const b = $(key + "-badge");
        if (b) { b.textContent = tileTxt; b.className = "badge" + (cls === "ok" || cls === "warn" || cls === "danger" ? " " + cls : ""); }
        const t = $("tile-" + key + "-val");
        if (t) { t.textContent = tileTxt; t.className = "tile-val" + (cls === "warn" || cls === "danger" ? " lvl-" + cls : ""); }
        calcSummaries[key] = (GUIAS[key] ? GUIAS[key][0] + " (" + GUIAS[key][1] + ")\n" : "") + plain(html);
      }
      function clearRes(key, msg) {
        const r = $(key + "-res"); if (r) { r.className = "alert info"; r.innerHTML = msg; }
        const b = $(key + "-badge"); if (b) { b.textContent = "--"; b.className = "badge"; }
        const t = $("tile-" + key + "-val"); if (t) { t.textContent = "--"; t.className = "tile-val"; }
        calcSummaries[key] = "";
      }

      /* ---------- Función renal (compartida por contraste yodado y gadolinio) ---------- */
      // CKD-EPI 2021 sin factor racial; solo adultos. Devuelve null si algún dato no es válido.
      function egfrCkdEpi2021(age, sex, cr) {
        age = Number(age); cr = Number(cr);
        if (!(age >= 18 && age <= 120) || !(cr >= 0.1 && cr <= 20) || (sex !== "M" && sex !== "F")) return null;
        const f = sex === "F", k = f ? 0.7 : 0.9, a = f ? -0.241 : -0.302;
        return 142 * Math.pow(Math.min(cr / k, 1), a) * Math.pow(Math.max(cr / k, 1), -1.2) * Math.pow(0.9938, age) * (f ? 1.012 : 1);
      }

      /* ---------- Contraste yodado (ACR–NKF 2020) y metformina (ACR Manual) ---------- */
      function contrastoYodado(o) {
        o = o || {};
        const e = Number.isFinite(o.egfr) ? o.egfr : null;
        const r = { nivel: "info", titulo: "", prof: "", metf: "" };
        if (e === null && !o.aki && !o.dial) { r.titulo = "Faltan datos"; r.prof = "Captura edad, sexo y creatinina (o la TFG directa) para valorar el riesgo."; return r; }
        const bajo = e !== null && e < 30;
        if (o.dial) {
          r.nivel = "warn"; r.titulo = "Paciente en diálisis";
          r.prof = "No requiere diálisis urgente por haber recibido contraste yodado IV. Si conserva función renal residual importante, tratarlo como TFG menor de 30 y coordinar con nefrología.";
        } else if (o.aki || bajo) {
          r.nivel = "danger"; r.titulo = o.aki ? "Lesión renal aguda" : "TFG menor de 30";
          r.prof = "Profilaxis con solución salina isotónica IV: INDICADA (ACR–NKF 2020). Esquema y volumen: POR PRECISAR (individualizar según volemia y función cardiaca). Confirma que el estudio es necesario y usa la menor dosis de contraste que dé un estudio diagnóstico.";
        } else if (e < 45) {
          r.nivel = "warn"; r.titulo = "TFG 30–44";
          r.prof = "Profilaxis: individualizar (ACR–NKF 2020: considerarla solo en pacientes de alto riesgo, a juicio del médico y del radiólogo). Esquema: POR PRECISAR.";
        } else {
          r.nivel = "ok"; r.titulo = "TFG ≥ 45";
          r.prof = "Profilaxis: NO indicada (ACR–NKF 2020). El riesgo de lesión renal atribuible al contraste IV es bajo.";
        }
        if (o.ia) r.prof += " Vía intraarterial con exposición renal de primer paso: riesgo mayor que la IV; umbral y esquema POR PRECISAR (valorar con nefrología y hemodinamia).";
        if (o.metf) {
          const alto = !!(o.aki || o.dial || bajo || o.ia);
          r.metf = alto
            ? "Metformina: suspender al momento del estudio y 48 h después; reiniciar solo si la función renal se confirma estable (ACR Manual on Contrast Media)."
            : "Metformina: no es necesario suspenderla (TFG ≥ 30, sin lesión renal aguda, contraste IV) (ACR Manual on Contrast Media).";
        }
        return r;
      }

      /* ---------- Premedicación por reacción previa (ACR Manual on Contrast Media) ---------- */
      const PREMED_ESQ = {
        pred: "A · Prednisona VO + difenhidramina (electivo, con ≥ 13 h de anticipación)",
        mp: "B · Metilprednisolona VO (electivo, con ≥ 12 h de anticipación)",
        iv: "C · Acelerado IV (urgente, con ≥ 4–5 h de anticipación)"
      };
      // Pura: horarios "X horas antes" de la hora del estudio (HH:MM). prev = cae el día anterior.
      function premedHorasAntes(hhmm, offs) {
        const m = /^(\d{1,2}):(\d{2})$/.exec(String(hhmm || "").trim());
        if (!m || Number(m[1]) > 23 || Number(m[2]) > 59) return null;
        const base = Number(m[1]) * 60 + Number(m[2]);
        return offs.map((h) => {
          const t = base - h * 60, n = ((t % 1440) + 1440) % 1440;
          return { hora: String(Math.floor(n / 60)).padStart(2, "0") + ":" + String(n % 60).padStart(2, "0"), prev: t < 0 };
        });
      }
      function dosisPed(peso, mgkgMin, mgkgMax, tope) {
        const a = Math.min(peso * mgkgMin, tope), b = Math.min(peso * mgkgMax, tope);
        return a === b ? n1(a) + " mg" : n1(a) + "–" + n1(b) + " mg";
      }
      // Pura: esquema con dosis, máximo por toma y ajuste pediátrico (< 18 años: mg/kg con tope).
      function premedPlan(esq, edad, peso) {
        if (!PREMED_ESQ[esq]) return null;
        const ped = Number.isFinite(edad) && edad < 18, okPeso = Number.isFinite(peso) && peso > 0;
        const avisos = [], lines = [];
        const L = (f, via, dosis, max, cuando, offs) => lines.push({ f, via, dosis, max, cuando, offs: offs || null });
        const kg = (a, b, tope, lbl) => (okPeso ? dosisPed(peso, a, b, tope) + " (" + lbl + ")" : lbl + " (captura el peso)");
        if (ped && !okPeso) avisos.push("Paciente pediátrico: captura el peso para calcular mg/kg.");
        if (!Number.isFinite(edad)) avisos.push("Sin edad capturada: se muestran las dosis de adulto.");
        const dif = (via) => L("Difenhidramina", via, ped ? kg(1.25, 1.25, 50, "1.25 mg/kg") : "50 mg", "50 mg por toma", "1 h antes", [1]);
        if (esq === "pred") {
          L("Prednisona", "VO", ped ? kg(0.5, 0.7, 50, "0.5–0.7 mg/kg") : "50 mg", "50 mg por toma", "13 h, 7 h y 1 h antes", [13, 7, 1]);
          dif("VO / IV / IM");
        } else if (esq === "mp") {
          if (ped) {
            L("Metilprednisolona", "VO", "POR PRECISAR (el ACR pediátrico solo trae prednisona 0.5–0.7 mg/kg, máx 50 mg, y difenhidramina 1.25 mg/kg, máx 50 mg)", "POR PRECISAR", "12 h y 2 h antes", [12, 2]);
            avisos.push("Esquema B pediátrico: POR PRECISAR; no se calcula dosis. Usa el esquema A en menores de 18 años.");
          } else L("Metilprednisolona", "VO", "32 mg", "32 mg por toma", "12 h y 2 h antes", [12, 2]);
          dif("VO / IV / IM (opcional en este esquema)");
        } else {
          if (ped) {
            L("Metilprednisolona succinato", "IV", "POR PRECISAR (mg/kg)", "POR PRECISAR", "inmediatamente y cada 4 h hasta el estudio");
            L("o Hidrocortisona succinato (alternativa)", "IV", (okPeso ? dosisPed(peso, 2, 2, 200) + " (2 mg/kg)" : "2 mg/kg") + " · POR PRECISAR: fuente secundaria (MD Anderson 2025), pendiente de verificar en la tabla del ACR", "200 mg por toma (POR PRECISAR)", "inmediatamente y cada 4 h hasta el estudio");
            avisos.push("Dosis pediátricas IV de corticoides: POR PRECISAR (verificar en el ACR Manual vigente antes de usar).");
          } else {
            L("Metilprednisolona succinato", "IV", "40 mg", "40 mg por toma", "inmediatamente y cada 4 h hasta el estudio");
            L("o Hidrocortisona succinato (alternativa)", "IV", "200 mg", "200 mg por toma", "inmediatamente y cada 4 h hasta el estudio");
          }
          dif("IV");
        }
        return { nombre: PREMED_ESQ[esq], ped, lines, avisos };
      }

      /* ---------- Gadolinio: grupos ACR y FSN ---------- */
      const GD_AGENTES = [
        ["Gadodiamida (Omniscan)", 1], ["Gadopentetato de dimeglumina (Magnevist)", 1], ["Gadoversetamida (OptiMARK)", 1],
        ["Gadobenato de dimeglumina (MultiHance)", 2], ["Gadobutrol (Gadavist / Gadovist)", 2], ["Gadoterato de meglumina (Dotarem / Clariscan)", 2],
        ["Gadoteridol (ProHance)", 2], ["Gadopiclenol (Elucirem / Vueway)", 2, "prov"], ["Gadoxetato disódico (Eovist / Primovist)", 2]
      ];
      function gadolinio(o) {
        o = o || {};
        const g = Number(o.grupo), e = Number.isFinite(o.egfr) ? o.egfr : null;
        if (![1, 2, 3].includes(g)) return null;
        const riesgo = !!(o.aki || o.dial || (e !== null && e < 30));
        const r = { nivel: "ok", texto: "" };
        if (g === 1) {
          if (riesgo) { r.nivel = "danger"; r.texto = "Grupo I: mayor riesgo de FSN. Contraindicado (ACR) con TFG < 30, lesión renal aguda o diálisis; usar un agente del grupo II."; }
          else r.texto = "Grupo I: cribar la función renal antes de administrar (riesgo de FSN muy bajo con TFG ≥ 30 y sin lesión renal aguda).";
        } else if (g === 2) {
          if (riesgo) { r.nivel = "warn"; r.texto = "Grupo II: riesgo de FSN extremadamente bajo (pocos o ningún caso no confundido). Puede usarse; el cribado renal es opcional. No retrases un estudio necesario; usa la dosis estándar sin repetirla de forma innecesaria."; }
          else r.texto = "Grupo II: riesgo de FSN extremadamente bajo; cribado de función renal opcional.";
        } else {
          if (riesgo) { r.nivel = "warn"; r.texto = "Grupo III: datos limitados sobre FSN. Con TFG menor de 30, lesión renal aguda o diálisis, preferir un agente del grupo II si hay alternativa; recomendación de cribado: POR PRECISAR."; }
          else r.texto = "Grupo III: datos limitados sobre FSN; valora la función renal antes de administrar.";
        }
        if (o.dial) r.texto += " En diálisis crónica: usar grupo II; valorar diálisis pronta después (beneficio no demostrado) y coordinar con nefrología.";
        return r;
      }

      /* ---------- Embarazo y radiación (ACOG CO 723 / ACR–SPR) ---------- */
      // [estudio, rango, dosis máxima mGy, verificado]
      const FETAL = [
        ["Rx de columna cervical", "< 0.001 mGy", 0.001, true],
        ["Rx de extremidades", "< 0.001 mGy", 0.001, true],
        ["TC de cabeza o cuello", "0.001–0.01 mGy", 0.01, true],
        ["Rx de tórax (PA y lateral)", "0.0005–0.01 mGy", 0.01, true],
        ["Mamografía (2 proyecciones)", "0.001–0.01 mGy", 0.01, true],
        ["Rx de abdomen", "0.1–3.0 mGy", 3, true],
        ["Rx de columna lumbar", "1.0–10 mGy", 10, true],
        ["Urografía excretora", "5–10 mGy", 10, true],
        ["Enema baritado con doble contraste", "1.0–20 mGy", 20, true],
        ["TC de tórax o angio-TC pulmonar", "0.01–0.66 mGy", 0.66, true],
        ["TC de abdomen y pelvis", "1.3–35 mGy", 35, true],
        ["TC de pelvis", "10–50 mGy", 50, true]
      ];
      function fetalBanda(maxMGy) {
        if (!(maxMGy >= 0)) return null;
        if (maxMGy < 50) return { nivel: "ok", texto: "Por debajo de 50 mGy: no se asocia con aumento de anomalías fetales ni pérdida del embarazo (ACOG)." };
        if (maxMGy < 100) return { nivel: "warn", texto: "Alcanza o supera 50 mGy: individualizar con el radiólogo y el físico médico. Manejo de dosis ≥ 50 mGy: POR PRECISAR." };
        return { nivel: "danger", texto: "Dosis alta: consultar al físico médico y al radiólogo antes de decidir. Manejo: POR PRECISAR." };
      }
      const EMB_CONDUCTA = [
        "Preferir ultrasonido o RM sin gadolinio cuando respondan la pregunta clínica.",
        "No negar un estudio con radiación que esté indicado: el riesgo de no diagnosticar suele superar el riesgo fetal.",
        "Informar a la paciente y documentar la indicación; confirmar el embarazo antes de estudios con radiación en mujeres en edad fértil.",
        "Contraste yodado: no se niega si es indispensable. Gadolinio: solo si es esencial y cambia el desenlace materno o fetal.",
        "Lactancia: no es necesario suspenderla tras contraste yodado ni gadolinio."
      ];

      /* ---------- TI-RADS (ACR 2017) ---------- */
      function tiradsQuistico(o) { return o.comp === "quis" || o.comp === "esp"; }
      // Anecoico solo aplica a lesiones quísticas.
      function tiradsValido(o) { return tiradsQuistico(o) || o.eco !== "an"; }
      function tiradsPuntos(o) { if (tiradsQuistico(o)) return 0; return (Number(o.comp) || 0) + (Number(o.eco) || 0) + (Number(o.forma) || 0) + (Number(o.marg) || 0) + (o.focos || []).reduce((a, b) => a + (Number(b) || 0), 0); }
      function tiradsCat(p) { return p <= 0 ? 1 : p <= 2 ? 2 : p === 3 ? 3 : p <= 6 ? 4 : 5; }
      const TR_NOM = { 1: "TR1 · Benigno", 2: "TR2 · No sospechoso", 3: "TR3 · Levemente sospechoso", 4: "TR4 · Moderadamente sospechoso", 5: "TR5 · Altamente sospechoso" };
      // [PAAF desde mm, seguimiento desde mm, calendario]
      const TR_UMBRAL = { 3: [25, 15, "1, 3 y 5 años"], 4: [15, 10, "1, 2, 3 y 5 años"], 5: [10, 5, "anual hasta 5 años"] };
      function tiradsManejo(pts, mm) {
        const tr = tiradsCat(pts), u = TR_UMBRAL[tr];
        if (!u) return { tr, accion: "ninguna", texto: "Sin PAAF ni seguimiento por ultrasonido." };
        const reglas = "PAAF si ≥ " + u[0] + " mm; seguimiento si ≥ " + u[1] + " mm (US a " + u[2] + ").";
        if (!(mm > 0)) return { tr, accion: null, texto: "Captura el diámetro mayor (mm). " + reglas };
        if (mm >= u[0]) return { tr, accion: "paaf", texto: "PAAF indicada (≥ " + u[0] + " mm)." };
        if (mm >= u[1]) return { tr, accion: "seguimiento", texto: "Sin PAAF; seguimiento con ultrasonido (" + u[2] + ")." };
        return { tr, accion: "ninguna", texto: "Sin PAAF ni seguimiento por tamaño (menor de " + u[1] + " mm)." };
      }

      /* ---------- BI-RADS (ACR 5.ª ed.) ---------- */
      const BIRADS = {
        "0": { t: "Incompleto", p: "No aplica", c: "Evaluación de imagen adicional o comparar con estudios previos." },
        "1": { t: "Negativo", p: "≈ 0 %", c: "Tamizaje de rutina." },
        "2": { t: "Hallazgo benigno", p: "≈ 0 %", c: "Tamizaje de rutina." },
        "3": { t: "Probablemente benigno", p: "≤ 2 %", c: "Seguimiento por imagen a corto plazo (inicial a los 6 meses y luego hasta documentar estabilidad de 2 a 3 años); intervalos exactos según modalidad: POR PRECISAR." },
        "4A": { t: "Baja sospecha de malignidad", p: "> 2 % a ≤ 10 %", c: "Biopsia tisular." },
        "4B": { t: "Sospecha moderada de malignidad", p: "> 10 % a ≤ 50 %", c: "Biopsia tisular." },
        "4C": { t: "Sospecha alta de malignidad", p: "> 50 % a < 95 %", c: "Biopsia tisular." },
        "5": { t: "Altamente sugestivo de malignidad", p: "≥ 95 %", c: "Biopsia tisular y acción apropiada." },
        "6": { t: "Malignidad comprobada por biopsia", p: "Confirmada", c: "Tratamiento oncológico (excisión quirúrgica u otro) según el equipo tratante." }
      };

      /* ---------- LI-RADS (CT/MRI v2018) ---------- */
      function liradsCat(o) {
        o = o || {};
        if (o.tipo === "nc") return "LR-NC";
        if (o.tipo === "lr1") return "LR-1";
        if (o.tipo === "lr2") return "LR-2";
        if (o.tipo === "tiv") return "LR-TIV";
        if (o.tipo === "lrm") return "LR-M";
        const mm = Number(o.mm);
        if (!(mm > 0) || (o.aphe !== "no" && o.aphe !== "nr")) return null;
        const x = (o.lav ? 1 : 0) + (o.cap ? 1 : 0) + (o.cre ? 1 : 0);
        if (o.aphe === "no") return mm < 20 ? (x >= 2 ? "LR-4" : "LR-3") : (x >= 1 ? "LR-4" : "LR-3");
        if (mm < 10) return x === 0 ? "LR-3" : "LR-4";
        if (mm < 20) return x === 0 ? "LR-3" : x === 1 ? (o.cap && !o.lav && !o.cre ? "LR-4" : "LR-5") : "LR-5";
        return x === 0 ? "LR-4" : "LR-5";
      }
      const LR_INFO = {
        "LR-NC": ["No categorizable", "Repetir o usar otra técnica de imagen (≤ 3 meses)."],
        "LR-1": ["Definitivamente benigno", "Volver a la vigilancia de rutina (US cada 6 meses)."],
        "LR-2": ["Probablemente benigno", "Volver a la vigilancia de rutina (US cada 6 meses)."],
        "LR-3": ["Probabilidad intermedia de malignidad", "Repetir o usar otra técnica de imagen a los 3–6 meses."],
        "LR-4": ["Probablemente CHC", "Discusión multidisciplinaria; considerar biopsia, imagen de repetición o alterna (≤ 3 meses) o tratamiento."],
        "LR-5": ["Definitivamente CHC", "Discusión multidisciplinaria y tratamiento según práctica local (no requiere biopsia)."],
        "LR-M": ["Probable o definitivamente maligno, no específico de CHC", "Discusión multidisciplinaria; la biopsia suele estar indicada."],
        "LR-TIV": ["Tumor en vena", "Discusión multidisciplinaria; considerar biopsia."]
      };

      /* ---------- Lung-RADS v2022 ---------- */
      function lungRads(o) {
        o = o || {};
        const mm = Number(o.mm), sol = Number(o.sol), st = o.estado || "base", est = st === "estable";
        let c = null;
        if (o.tipo === "inc") c = "0";
        else if (o.benigno) c = "1";
        else if (o.endo) c = est ? "4B" : "4A"; // endobronquial que persiste a los 3 meses pasa a 4B
        else if (!(mm > 0)) return null;
        else if (o.tipo === "solido") {
          if (st === "crece") c = mm < 8 ? "4A" : "4B";
          else if (st === "nuevo") c = mm < 4 ? "2" : mm < 6 ? "3" : mm < 8 ? "4A" : "4B";
          else c = mm < 6 ? "2" : mm < 8 ? "3" : mm < 15 ? "4A" : "4B";
        } else if (o.tipo === "parte") {
          if (st === "base" || est) {
            if (mm < 6) c = "2";
            else if (!(sol >= 0)) return null;
            else c = sol < 6 ? "3" : sol < 8 ? "4A" : "4B";
          } else if (st === "nuevo" && mm < 6) c = "3";
          else if (!(sol >= 0)) return null;
          else c = sol < 4 ? "4A" : "4B";
        } else if (o.tipo === "vidrio") {
          c = (mm >= 30 && (st === "base" || st === "nuevo")) ? "3" : "2"; // 3 solo si ≥ 30 mm, basal o nuevo
        } else return null;
        // Manejo escalonado: 3 estable a los 6 meses pasa a 2; 4A estable a los 3 meses pasa a 3
        if (est && !o.endo && !o.benigno) { if (c === "3") c = "2"; else if (c === "4A") c = "3"; }
        if (o.x4 && (c === "3" || c === "4A" || c === "4B")) c = "4X";
        return c;
      }
      const LU_INFO = {
        "0": ["Incompleto", "—", "Imágenes adicionales o comparación con TC previa; si se sospecha proceso infeccioso o inflamatorio, TC de baja dosis en 1–3 meses (POR PRECISAR el intervalo exacto)."],
        "1": ["Negativo", "< 1 %", "TC de baja dosis a los 12 meses."],
        "2": ["Aspecto benigno", "< 1 %", "TC de baja dosis a los 12 meses."],
        "3": ["Probablemente benigno", "1–2 %", "TC de baja dosis a los 6 meses."],
        "4A": ["Sospechoso", "5–15 %", "TC de baja dosis a los 3 meses; considerar PET/TC si hay componente sólido ≥ 8 mm."],
        "4B": ["Muy sospechoso", "> 15 %", "TC de tórax diagnóstica con o sin contraste; PET/TC y/o muestreo tisular según probabilidad y comorbilidades; referir."],
        "4X": ["Muy sospechoso (rasgos adicionales)", "> 15 %", "Manejo como 4B: TC diagnóstica, PET/TC y/o muestreo tisular; referir."]
      };

      /* ---------- PI-RADS v2.1 ---------- */
      function piradsCat(o) {
        o = o || {};
        const t2 = Number(o.t2), dwi = Number(o.dwi);
        if (o.zona === "pz") {
          if (!(dwi >= 1 && dwi <= 5)) return null;
          return dwi === 3 && o.dce === "pos" ? 4 : dwi;
        }
        if (o.zona === "tz") {
          if (!(t2 >= 1 && t2 <= 5)) return null;
          if (t2 === 3 && dwi === 5) return 4;
          if (t2 === 2 && dwi >= 4) return 3;
          return t2;
        }
        return null;
      }
      const PI_INFO = {
        1: ["Cáncer clínicamente significativo muy improbable", "Sin biopsia por imagen; seguimiento clínico."],
        2: ["Cáncer clínicamente significativo improbable", "Seguimiento clínico; biopsia según PSA y clínica."],
        3: ["Equívoco", "Decidir biopsia según PSA, densidad de PSA, edad y clínica (decisión compartida con urología)."],
        4: ["Probable", "Biopsia dirigida (con o sin sistemática) según urología."],
        5: ["Muy probable", "Biopsia dirigida (con o sin sistemática) según urología."]
      };

      /* ---------- O-RADS US v2022 ---------- */
      function oradsUS(o) {
        o = o || {};
        const cm = Number(o.cm), cs = Number(o.cs), pre = o.meno !== "pos", irr = !!o.irr, doppler = cs >= 1 && cs <= 4;
        switch (o.pat) {
          case "asc": return 5;
          case "solidoirr": return 5;
          case "hidro": return 2;
          case "simple": if (!(cm > 0)) return null; return cm >= 10 ? 3 : (pre && cm <= 3) ? 1 : 2;
          case "tipica": if (!(cm > 0)) return null; return cm >= 10 ? 3 : 2;
          case "unilocular": if (irr) return 3; if (!(cm > 0)) return null; return cm >= 10 ? 3 : 2;
          case "multi": if (irr) return 4; if (!(cm > 0)) return null; if (cm >= 10) return 4; if (!doppler) return null; return cs === 4 ? 4 : 3;
          case "uniso": return 4;
          case "multiso": if (!doppler) return null; return cs <= 2 ? 4 : 5;
          case "solido": if (!doppler) return null; if (o.sombra && cs <= 3) return 3; return cs === 1 ? 3 : cs <= 3 ? 4 : 5;
          default: return null;
        }
      }
      const OR_INFO = {
        1: ["Ovario normal (premenopausia)", "—", "Sin seguimiento."],
        2: ["Casi con certeza benigno", "< 1 %", "Seguimiento con ultrasonido según tamaño y estado menstrual (intervalos: POR PRECISAR) o ninguno."],
        3: ["Riesgo bajo", "1 % a < 10 %", "Ultrasonido de seguimiento, RM, o valoración por ginecología."],
        4: ["Riesgo intermedio", "10 % a < 50 %", "RM con contraste (O-RADS MRI) y/o valoración por ginecología oncológica."],
        5: ["Riesgo alto", "≥ 50 %", "Valoración por ginecología oncológica."]
      };

      /* ---------- Bosniak 2019 ---------- */
      const BOSNIAK = {
        "I": ["Benigno", "Sin seguimiento."],
        "II": ["Benigno", "Sin seguimiento."],
        "IIF": ["Probablemente benigno, requiere vigilancia", "Seguimiento por imagen a los 6 y 12 meses y luego anual hasta 5 años."],
        "III": ["Probabilidad intermedia de malignidad", "Resección quirúrgica o vigilancia activa individualizada; referir a urología. Riesgo porcentual: POR PRECISAR."],
        "IV": ["Alta probabilidad de malignidad", "Tratamiento quirúrgico (p. ej. nefrectomía parcial) salvo contraindicación; referir a urología. Riesgo porcentual: POR PRECISAR."]
      };

      /* ---------- Fleischner 2017 ---------- */
      function fleischner(o) {
        o = o || {};
        const mm = Number(o.mm), alto = !!o.alto, mult = o.mult === true;
        if (!(mm > 0)) return null;
        if (o.tipo === "solido") {
          if (mm < 6) return alto ? "Opcional: TC a los 12 meses." : "Sin seguimiento rutinario.";
          if (!mult && mm <= 8) return alto ? "TC a los 6–12 meses y luego TC a los 18–24 meses." : "TC a los 6–12 meses y luego considerar TC a los 18–24 meses.";
          if (!mult) return "Considerar TC a los 3 meses, PET/TC o toma de muestra (biopsia).";
          return alto ? "TC a los 3–6 meses y luego TC a los 18–24 meses." : "TC a los 3–6 meses y luego considerar TC a los 18–24 meses.";
        }
        if (o.tipo === "vidrio") {
          if (!mult) return mm < 6 ? "Sin seguimiento rutinario." : "TC a los 6–12 meses para confirmar persistencia y, si persiste, TC cada 2 años hasta completar 5 años.";
          return mm < 6 ? "TC a los 3–6 meses; si es estable, considerar TC a los 2 y 4 años." : "TC a los 3–6 meses; el manejo posterior se basa en el nódulo más sospechoso.";
        }
        if (o.tipo === "parte") {
          if (!mult) return mm < 6 ? "Sin seguimiento rutinario." : "TC a los 3–6 meses para confirmar persistencia; si no cambia y el componente sólido sigue menor de 6 mm, TC anual por 5 años. Un componente sólido persistente ≥ 6 mm es altamente sospechoso (valorar resección).";
          return mm < 6 ? "TC a los 3–6 meses; si es estable, considerar TC a los 2 y 4 años." : "TC a los 3–6 meses; el manejo posterior se basa en el nódulo más sospechoso.";
        }
        return null;
      }

      /* ---------- Listas de verificación de lectura sistemática ---------- */
      const RX_TORAX = [
        { t: "Identificación y técnica", d: "Proyección (PA/AP), rotación (extremos mediales de las clavículas equidistantes de las apófisis espinosas), inspiración (≥ 9–10 arcos costales posteriores) y penetración (cuerpos vertebrales apenas visibles tras el corazón)." },
        { t: "Vía aérea", d: "Tráquea central, carina y bronquios principales; posición y tamaño relativos de los hilios." },
        { t: "Huesos y partes blandas", d: "Costillas, clavículas, escápulas, columna; enfisema subcutáneo, masas de mama o de pared." },
        { t: "Pleura", d: "Senos costofrénicos, línea pleural (neumotórax), derrame, engrosamiento." },
        { t: "Pulmones", d: "Comparar ambos campos; opacidades, nódulos, patrón intersticial o alveolar, broncograma aéreo, vascularidad." },
        { t: "Mediastino y corazón", d: "Índice cardiotorácico (< 0.5 en PA), contornos cardiacos y vasculares, ensanchamiento mediastinal, ventana aortopulmonar." },
        { t: "Diafragma y abdomen superior", d: "Hemidiafragmas, aire libre subdiafragmático, burbuja gástrica." },
        { t: "Dispositivos", d: "Tubo endotraqueal, sondas, catéteres, marcapasos, drenajes: posición de la punta y complicaciones." },
        { t: "Áreas ocultas", d: "Ápices, retrocardiaco, recesos costofrénicos posteriores, detrás de los diafragmas, hilios, bajo las clavículas." },
        { t: "Comparar y correlacionar", d: "Comparar con estudios previos y correlacionar con la clínica antes de concluir." }
      ];
      const RX_ABD = [
        { t: "Identificación y técnica", d: "Proyección (supino, bipedestación o decúbito lateral) y cobertura desde los diafragmas hasta la sínfisis del pubis." },
        { t: "Patrón gaseoso", d: "Estómago, intestino delgado, colon: calibre de las asas (regla 3-6-9: delgado > 3 cm, colon > 6 cm, ciego > 9 cm) y distribución del gas." },
        { t: "Niveles hidroaéreos y asas centinela", d: "Niveles en bipedestación o decúbito lateral; asas fijas o dilatadas aisladas." },
        { t: "Neumoperitoneo", d: "Aire libre bajo los diafragmas, signo de Rigler (ambas caras de la pared intestinal), signo del ligamento falciforme." },
        { t: "Gas anormal", d: "Neumatosis intestinal, gas en la vía biliar o en el sistema porta." },
        { t: "Calcificaciones", d: "Litos renales o ureterales, vesícula, apendicolito, flebolitos (centro radiolúcido), calcificaciones vasculares o pancreáticas." },
        { t: "Siluetas y partes blandas", d: "Hígado, bazo, riñones, bordes de los psoas, línea de grasa preperitoneal, signos de ascitis." },
        { t: "Huesos", d: "Columna lumbar, pelvis, caderas y costillas inferiores." },
        { t: "Pared y hernias", d: "Gas en las regiones inguinal o umbilical; masas de pared." },
        { t: "Cuerpos extraños y dispositivos", d: "Sondas, drenajes, material quirúrgico, DIU, catéteres." },
        { t: "Comparar y correlacionar", d: "Comparar con estudios previos y correlacionar con la clínica antes de concluir." }
      ];
      // Pura: avance de una lista (done = arreglo de booleanos).
      function checkSummary(list, done) {
        const hechos = list.filter((_, i) => !!done[i]).length;
        return { hechos, total: list.length, faltan: list.filter((_, i) => !done[i]).map((x) => x.t) };
      }

      /* ---------- Historial con plazo compartido (hist_ttl) ---------- */
      function filterHistoryTtl(raw, ttlH, now) {
        return Array.isArray(raw) ? raw.filter((it) => !ttlH || (now - it.ts) < ttlH * 3600000) : [];
      }

      /* ---------- Calculadoras (leen la pantalla y pintan el resultado) ---------- */
      function calcBirads() {
        const k = $("bi-cat").value, i = BIRADS[k];
        if (!i) { clearRes("birads", "Elige la categoría final BI-RADS."); return; }
        const cls = k === "0" ? "warn" : (k === "1" || k === "2") ? "ok" : k === "3" ? "info" : k === "4A" ? "warn" : "danger";
        paint("birads", cls, "<strong>BI-RADS " + k + " · " + i.t + "</strong><br>Probabilidad de malignidad: " + i.p + "<br><strong>Conducta:</strong> " + i.c, k);
      }
      function calcTirads() {
        const quis = $("ti-comp").value === "quis" || $("ti-comp").value === "esp";
        const ids = quis ? ["ti-comp"] : ["ti-comp", "ti-eco", "ti-forma", "ti-marg"];
        if (!quis && $("ti-eco").value === "an") { clearRes("tirads", "«Anecoico» solo aplica a lesiones quísticas o espongiformes. Elige otra ecogenicidad."); return; }
        if (ids.some((id) => $(id).value === "")) { clearRes("tirads", "Completa composición, ecogenicidad, forma y margen. Los focos ecogénicos son opcionales."); return; }
        const focos = Array.from(document.querySelectorAll(".ti-foci:checked")).map((e) => Number(e.dataset.pts));
        const pts = tiradsPuntos({ comp: $("ti-comp").value, eco: $("ti-eco").value, forma: $("ti-forma").value, marg: $("ti-marg").value, focos });
        const m = tiradsManejo(pts, numOrNaN("ti-mm"));
        const cls = m.tr <= 2 ? "ok" : m.tr === 3 ? "info" : m.tr === 4 ? "warn" : "danger";
        const extra = quis ? "<br>Composición quística o espongiforme: 0 puntos, no se suman los demás rasgos." : pts === 1 ? "<br>Con 1 punto la tabla ACR no define categoría: se asigna TR2 (POR PRECISAR)." : "";
        paint("tirads", cls, "<strong>" + pts + " puntos · " + TR_NOM[m.tr] + "</strong><br>" + m.texto + extra, "TR" + m.tr);
      }
      function calcLirads() {
        const o = { tipo: $("li-tipo").value, aphe: $("li-aphe").value, mm: numOrNaN("li-mm"), lav: $("li-lav").checked, cap: $("li-cap").checked, cre: $("li-cre").checked };
        const c = liradsCat(o);
        if (!c) { clearRes("lirads", "Elige APHE y captura el tamaño."); return; }
        const i = LR_INFO[c], cls = (c === "LR-1" || c === "LR-2") ? "ok" : (c === "LR-3" || c === "LR-NC") ? "info" : c === "LR-4" ? "warn" : "danger";
        paint("lirads", cls, "<strong>" + c + " · " + i[0] + "</strong><br><strong>Conducta:</strong> " + i[1], c);
      }
      function calcLung() {
        const o = { tipo: $("lu-tipo").value, estado: $("lu-estado").value, mm: numOrNaN("lu-mm"), sol: numOrNaN("lu-sol"), benigno: $("lu-benigno").checked, endo: $("lu-endo").checked, x4: $("lu-x4").checked };
        const c = lungRads(o);
        if (!c) { clearRes("lungrads", "Elige el tipo de nódulo y captura el diámetro (y el componente sólido si es parcialmente sólido)."); return; }
        const i = LU_INFO[c], cls = (c === "1" || c === "2") ? "ok" : (c === "0" || c === "3") ? "info" : c === "4A" ? "warn" : "danger";
        const s = $("lu-s").checked ? "S" : "";
        paint("lungrads", cls, "<strong>Lung-RADS " + c + s + " · " + i[0] + "</strong><br>Probabilidad de cáncer: " + i[1] + "<br><strong>Conducta:</strong> " + i[2] + (s ? "<br>Modificador S: hallazgo no pulmonar clínicamente significativo; manejarlo por separado." : ""), c + s);
      }
      function calcPirads() {
        const c = piradsCat({ zona: $("pi-zona").value, t2: $("pi-t2").value, dwi: $("pi-dwi").value, dce: $("pi-dce").value });
        if (!c) { clearRes("pirads", "Elige la zona y el puntaje dominante (DWI en periférica, T2W en transición)."); return; }
        const i = PI_INFO[c], cls = c <= 2 ? "ok" : c === 3 ? "info" : c === 4 ? "warn" : "danger";
        paint("pirads", cls, "<strong>PI-RADS " + c + " · " + i[0] + "</strong><br><strong>Conducta:</strong> " + i[1] + "<br>Reglas de ascenso: zona periférica DWI 3 con DCE positiva sube a 4; zona de transición T2W 3 con DWI 5 sube a 4; T2W 2 con DWI ≥ 4 sube a 3.", String(c));
      }
      function calcOrads() {
        const c = oradsUS({ meno: $("or-meno").value, pat: $("or-pat").value, cm: numOrNaN("or-cm"), cs: $("or-cs").value, irr: $("or-irr").checked, sombra: $("or-sombra").checked });
        if (!c) { clearRes("orads", "Elige el patrón y captura tamaño, Doppler, pared irregular o sombra acústica según corresponda."); return; }
        const i = OR_INFO[c], cls = c <= 2 ? "ok" : c === 3 ? "info" : c === 4 ? "warn" : "danger";
        paint("orads", cls, "<strong>O-RADS " + c + " · " + i[0] + "</strong><br>Riesgo de malignidad: " + i[1] + "<br><strong>Conducta:</strong> " + i[2], String(c));
      }
      function calcBosniak() {
        const k = $("bo-cls").value, i = BOSNIAK[k];
        if (!i) { clearRes("bosniak", "Elige el hallazgo de mayor categoría."); return; }
        const cls = (k === "I" || k === "II") ? "ok" : k === "IIF" ? "info" : k === "III" ? "warn" : "danger";
        paint("bosniak", cls, "<strong>Bosniak " + k + " · " + i[0] + "</strong><br><strong>Conducta:</strong> " + i[1], k);
      }
      function calcFleischner() {
        const o = { tipo: $("fl-tipo").value, mult: $("fl-mult").value === "mult", mm: numOrNaN("fl-mm"), alto: $("fl-riesgo").value === "alto" };
        const t = fleischner(o);
        if (!t) { clearRes("fleischner", "Elige el tipo y captura el diámetro medio."); return; }
        const sin = /^Sin seguimiento/.test(t);
        paint("fleischner", sin ? "ok" : /3 meses|biopsia/.test(t) ? "warn" : "info", "<strong>Nódulo " + ({ solido: "sólido", vidrio: "en vidrio esmerilado", parte: "parcialmente sólido" })[o.tipo] + (o.mult ? " múltiple" : " único") + " de " + n1(o.mm) + " mm</strong><br>" + t, sin ? "Sin seg." : "Seguir");
      }

      // Función renal compartida
      function ctrEgfr() {
        const man = numOrNaN("ctr-egfr"), age = numOrNaN("ctr-edad"), cr = numOrNaN("ctr-cr"), sex = $("ctr-sexo").value;
        if (Number.isFinite(man) && man > 0) return { v: man, src: "TFG capturada" };
        const v = egfrCkdEpi2021(age, sex, cr);
        if (v === null) return { v: null, src: Number.isFinite(age) && age < 18 ? "Menor de 18 años: captura la TFG (Schwartz)" : "Captura edad, sexo y creatinina" };
        return { v, src: "CKD-EPI 2021" };
      }
      function calcYod() {
        const g = ctrEgfr();
        const r = contrastoYodado({ egfr: g.v, aki: $("ctr-aki").checked, dial: $("ctr-dial").checked, ia: $("yod-ia").checked, metf: $("yod-metf").checked });
        if (r.nivel === "info") { clearRes("yod", r.prof); return; }
        const tile = r.nivel === "danger" ? "Profilaxis" : r.nivel === "warn" ? "Individ." : "Sin prof.";
        paint("yod", r.nivel, "<strong>" + r.titulo + (g.v !== null ? " · TFG " + n1(g.v) : "") + "</strong><br>" + r.prof + (r.metf ? "<br>" + r.metf : ""), tile);
      }
      function calcGd() {
        const g = ctrEgfr(), gv = $("gd-agente").value, ag = gv === "" ? null : GD_AGENTES[Number(gv)];
        if (!ag) { clearRes("gd", "Elige el agente de gadolinio."); return; }
        const r = gadolinio({ grupo: ag[1], egfr: g.v, aki: $("ctr-aki").checked, dial: $("ctr-dial").checked });
        paint("gd", r.nivel, "<strong>" + ag[0] + " · Grupo " + ["", "I", "II", "III"][ag[1]] + (ag[2] ? "* (provisional: POR PRECISAR)" : "") + "</strong><br>" + r.texto + "<br>FSN: fibrosis sistémica nefrogénica; el riesgo se concentra en TFG menor de 30, lesión renal aguda y agentes del grupo I." + (g.v === null && !$("ctr-aki").checked && !$("ctr-dial").checked ? "<br>Sin TFG capturada: el riesgo se valora con los datos disponibles." : ""), "G" + ["", "I", "II", "III"][ag[1]]);
      }
      function calcCtr() {
        const g = ctrEgfr();
        $("ctr-egfr-val").textContent = g.v === null ? "--" : n1(g.v);
        $("ctr-egfr-src").textContent = g.src;
        calcYod(); calcGd();
      }
      function calcPre() {
        const edad = numOrNaN("pre-edad"), peso = numOrNaN("pre-peso");
        const p = premedPlan($("pre-esq").value, edad, peso);
        if (!p) { clearRes("pre", "Elige el esquema."); return; }
        const hora = $("pre-hora").value;
        const rows = p.lines.map((l) => {
          const hs = l.offs ? premedHorasAntes(hora, l.offs) : null;
          const cuando = l.cuando + (hs ? " → " + hs.map((h) => h.hora + (h.prev ? " (día previo)" : "")).join(", ") : "");
          return '<div class="rd-line"><strong>' + l.f + "</strong> · " + l.via + "<br>Dosis: <strong>" + l.dosis + "</strong> · Máximo: " + l.max + "<br>Cuándo: " + cuando + "</div>";
        }).join("");
        const av = p.avisos.map((a) => "<br>" + a).join("");
        paint("pre", p.ped ? "warn" : "info", "<strong>" + p.nombre + "</strong><br>" + (p.ped ? "Paciente pediátrico (menor de 18 años): dosis por peso con tope del adulto." : "Dosis de adulto.") + av + rows, p.ped ? "Pediátrico" : "Adulto");
      }
      function calcEmb() {
        const ev = $("emb-estudio").value, f = ev === "" ? null : FETAL[Number(ev)];
        if (!f) { clearRes("emb", "Elige el estudio."); return; }
        const b = fetalBanda(f[2]);
        paint("emb", b.nivel, "<strong>" + f[0] + "</strong><br>Dosis fetal aproximada: <strong>" + f[1] + "</strong>" + (f[3] ? "" : " (cifra a verificar: POR PRECISAR)") + "<br>" + b.texto + "<br><strong>Conducta:</strong><br>• " + EMB_CONDUCTA.join("<br>• "), (f[2] < 0.1 ? "< 0.1" : n1(f[2])) + " mGy");
      }

      // Listas de verificación
      const CHECKS = { rxtor: { list: RX_TORAX, done: [] }, rxabd: { list: RX_ABD, done: [] } };
      function renderCheck(key) {
        const c = CHECKS[key];
        $(key + "-list").innerHTML = c.list.map((x, i) =>
          '<label class="check-pill chk-row"><input type="checkbox" data-ck="' + key + '" data-i="' + i + '"' + (c.done[i] ? " checked" : "") + " /><span><strong>" + (i + 1) + ". " + escapeHtml(x.t) + "</strong><small>" + escapeHtml(x.d) + "</small></span></label>"
        ).join("");
        calcCheck(key);
      }
      function calcCheck(key) {
        const c = CHECKS[key], s = checkSummary(c.list, c.done);
        const cls = s.hechos === s.total ? "ok" : s.hechos === 0 ? "info" : "warn";
        paint(key, cls, "<strong>Revisado " + s.hechos + "/" + s.total + "</strong>" + (s.faltan.length ? "<br>Pendiente: " + s.faltan.join("; ") + "." : "<br>Lista completa."), s.hechos + "/" + s.total);
      }
      ["rxtor", "rxabd"].forEach((key) => {
        $(key + "-list").addEventListener("change", (e) => {
          const t = e.target; if (!t.dataset.ck) return;
          CHECKS[key].done[Number(t.dataset.i)] = t.checked; calcCheck(key);
        });
      });
      document.querySelectorAll("[data-reset]").forEach((b) => b.addEventListener("click", () => { CHECKS[b.dataset.reset].done = []; renderCheck(b.dataset.reset); }));

      // Cableado: cada panel recalcula al cambiar cualquiera de sus campos
      const CALCS = { birads: calcBirads, tirads: calcTirads, lirads: calcLirads, lungrads: calcLung, pirads: calcPirads, orads: calcOrads, bosniak: calcBosniak, fleischner: calcFleischner, yod: calcYod, pre: calcPre, gd: calcGd, emb: calcEmb };
      Object.keys(CALCS).forEach((k) => ["input", "change"].forEach((ev) => $("calc-" + k).addEventListener(ev, CALCS[k])));
      ["input", "change"].forEach((ev) => $("ctr-renal-card").addEventListener(ev, calcCtr));
      $("gd-agente").innerHTML = '<option value="">Elige...</option>' + GD_AGENTES.map((a, i) => '<option value="' + i + '">' + escapeHtml(a[0]) + " · grupo " + ["", "I", "II", "III"][a[1]] + (a[2] ? "*" : "") + "</option>").join("");
      $("emb-estudio").innerHTML = '<option value="">Elige...</option>' + FETAL.map((f, i) => '<option value="' + i + '">' + escapeHtml(f[0]) + "</option>").join("");

      // Copiar y guardar el resumen de cada panel
      document.querySelectorAll(".js-copy").forEach((b) => b.addEventListener("click", () => copyText(calcSummaries[b.dataset.sum] || "")));
      document.querySelectorAll(".js-save").forEach((b) => b.addEventListener("click", () => {
        const s = calcSummaries[b.dataset.sum];
        if (!s) { showToast("Calcula primero el resultado."); return; }
        saveToHistory(GUIAS[b.dataset.sum] ? GUIAS[b.dataset.sum][0] : b.dataset.sum, s);
      }));

'''

JS_BRIDGE = r'''      /* =======================================================
         CONEXIÓN IA MULTIPACK (PUENTE WORKER + DIRECTO)
      ======================================================= */
      function normalizeUrl(u) { return String(u || "").trim().replace(/\/+$/, ""); }
      // Pura: cuerpo hacia el puente. La especialidad es "radiologia"; ningún dato del paciente entra aquí.
      function bridgeBody(o) {
        o = o || {};
        return { specialty: APP_META.specialty, task: o.task || "texto", prompt: o.prompt, contents: o.contents, systemInstruction: o.systemInstruction };
      }

      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";
        if (mode === "proxy") {
          const url = normalizeUrl(localStorage.getItem(K("proxy_url")));
          if (!url) throw new Error("Configura la URL de tu Puente Backend en Ajustes.");
          const token = (localStorage.getItem(K("proxy_token")) || "").trim();
          const headers = { "Content-Type": "application/json" };
          if (token) headers["X-TyO-Token"] = token;
          const resp = await fetch(url, {
            method: "POST",
            headers,
            body: JSON.stringify(bridgeBody({ task, prompt, contents, systemInstruction }))
          });
          const data = await resp.json().catch(() => ({}));
          if (!resp.ok || data.ok === false || data.error) throw new Error(data.error || "HTTP " + resp.status);
          return raBridgeText(data);
        }
        const apiKey = (localStorage.getItem(K("apikey")) || "").trim();
        const model = (localStorage.getItem(K("model")) || "gemini-2.5-flash").trim();
        if (!apiKey) throw new Error("Configura tu API Key en Ajustes.");
        const endpoint = "https://generativelanguage.googleapis.com/v1beta/models/" + encodeURIComponent(model) + ":generateContent";
        const resp = await fetch(endpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json", "x-goog-api-key": apiKey },
          body: JSON.stringify({
            systemInstruction: systemInstruction ? { parts: [{ text: systemInstruction }] } : undefined,
            contents: contents || [{ role: "user", parts: [{ text: prompt }] }],
            generationConfig: { temperature: 0.1 }
          })
        });
        const data = await resp.json().catch(() => ({}));
        if (!resp.ok) throw new Error(data?.error?.message || "HTTP " + resp.status);
        return data?.candidates?.[0]?.content?.parts?.map((p) => p.text || "").join("") || "";
      }

'''

JS_VISION_RUN = r'''      /* Pura: instrucción para la IA según el tipo de imagen (sin datos del paciente) */
      function visionPrompt(mode) {
        const base = "Eres un apoyo orientativo para el radiólogo; tu lectura no sustituye su interpretación. ";
        if (mode === "captura") return base + 'Describe la captura de TC, RM o ecografía y devuelve ÚNICAMENTE JSON válido con: {"modalidad":"","hallazgos":"","resumen_nota":"resumen conciso orientativo","alertas":[]}. No inventes lo que no se vea.';
        return base + 'Devuelve ÚNICAMENTE JSON válido con: {"region_tipo":"columna|extremidad|torax|abdomen","proyeccion":"","calidad_tecnica":"","hallazgos":"","tejidos_blandos":"","resumen_nota":"resumen clínico conciso de 4 líneas sin jerga técnica","alertas":[],"banderas":{"gas_partes_blandas_patologico":false}}. NUNCA marques gas_partes_blandas_patologico=true por gas intestinal o burbuja gástrica.';
      }
      const VISION_AVISO = "(Lectura orientativa de la IA; no sustituye la interpretación del radiólogo.)";
      $("btn-vision-run").addEventListener("click", async () => {
        if (!visionCropImg || !visionCropRect) { showToast("Selecciona una imagen primero."); return; }
        if (!$("vision-pii-confirm").checked) { showToast("Confirma que recortaste datos personales (LFPDPPP)."); return; }
        const mode = $("vision-mode").value;
        $("btn-vision-run").disabled = true; showToast("Analizando imagen...");
        try {
          const raw = await callAiBridge({
            task: mode === "captura" ? "imagen" : "radiografia",
            contents: [{ role: "user", parts: [{ text: visionPrompt(mode) }, buildVisionInline(reencodeCropToJpeg(visionCropImg, visionCropRect))] }]
          });
          const cleaned = raw.replace(/```json|```/g, "").trim();
          let parsed = null;
          try { parsed = JSON.parse(cleaned); } catch {}
          if (parsed) {
            const alerts = Array.isArray(parsed.alertas) ? [...parsed.alertas] : [];
            if (mode !== "captura" && detectPatologicGas(parsed)) alerts.unshift("Gas patológico en partes blandas: correlacionar clínicamente.");
            $("vision-alerts").innerHTML = alerts.map((a) => '<div class="alert warn">' + escapeHtml(a) + "</div>").join("");
            visionCleanNote = parsed.resumen_nota || cleaned;
          } else {
            $("vision-alerts").innerHTML = "";
            visionCleanNote = raw;
          }
          $("vision-output").textContent = visionCleanNote + "\n\n" + VISION_AVISO;
        } catch (e) { showToast("Error Vision IA: " + e.message); }
        finally { clearVisionImage(); } /* la foto no se conserva: se limpia y se desmarca el candado tras cada envío */
      });
      $("btn-vision-note").addEventListener("click", () => { if (visionCleanNote) copyText(visionCleanNote + "\n" + VISION_AVISO); else showToast("Analiza una imagen primero."); });
      $("btn-vision-save").addEventListener("click", () => { if (visionCleanNote) saveToHistory("Vision IA", visionCleanNote + "\n" + VISION_AVISO); else showToast("Analiza una imagen primero."); });

'''

# Fichas (de MG con cambios)
js_fichas = between(SRC, "      let fichas = [], activeFichaId = null;", "      // Entrega de guardia")
js_fichas = rep(js_fichas, '        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activos en turno" : "Sin pacientes capturados";\n', "")
JS_SYNC = r'''      function syncFichaToApp(f) {
        if (!f) return;
        if (f.edad) { $("ctr-edad").value = f.edad; $("pre-edad").value = f.edad; }
        if (f.peso) $("pre-peso").value = f.peso;
        if (f.sexo) $("ctr-sexo").value = f.sexo;
        if (f.cr) $("ctr-cr").value = f.cr;
        $("yod-metf").checked = !!f.metformina;
        const pn = $("pre-ficha-note");
        pn.classList.toggle("hidden", !f.reaccion);
        pn.textContent = f.reaccion ? "La ficha marca reacción previa a contraste: valora premedicación o cambio de agente." : "";
        const en = $("emb-ficha-note"), emb = f.embarazo === "embarazo" || f.embarazo === "lactancia";
        en.classList.toggle("hidden", !emb);
        en.textContent = emb ? (f.embarazo === "embarazo" ? "La ficha marca embarazo: prefiere ultrasonido o RM sin gadolinio y justifica la radiación." : "La ficha marca lactancia: no es necesario suspenderla tras contraste yodado ni gadolinio.") : "";
        calcCtr(); calcPre();
      }

'''
js_fichas = cut(js_fichas, "      function syncFichaToApp(f) {", "      function renderFichaModal() {", JS_SYNC)
js_fichas = rep(js_fichas, '$("ficha-talla").value = f?.talla || ""; $("ficha-dx").value = f?.dx || "";', '$("ficha-dx").value = f?.dx || "";')
js_fichas = rep(js_fichas, '        $("ficha-alergia-bl").checked = !!f?.alergiaBL;\n        $("ficha-hepato").checked = !!f?.hepato; $("ficha-gastritis").checked = !!f?.gastritis;\n',
                '        $("ficha-reaccion").checked = !!f?.reaccion; $("ficha-metf").checked = !!f?.metformina;\n')
js_fichas = rep(js_fichas, '          talla: parseFloat($("ficha-talla").value) || "",\n', "")
js_fichas = rep(js_fichas, '          alergiaBL: $("ficha-alergia-bl").checked,\n          hepato: $("ficha-hepato").checked,\n          gastritis: $("ficha-gastritis").checked,\n',
                '          reaccion: $("ficha-reaccion").checked,\n          metformina: $("ficha-metf").checked,\n')

js_hist = between(SRC, "      /* =======================================================\n         HISTORIAL LOCAL LFPDPPP + ROL DE GUARDIAS", "      /* =======================================================\n         BUSCADOR RÁPIDO & ATAJOS")
js_hist = rep(js_hist, "          historyItems = Array.isArray(raw) ? raw.filter((it) => !ttlH || (now - it.ts) < ttlH * 3600000) : [];\n",
              "          historyItems = filterHistoryTtl(raw, ttlH, now);\n")

JS_JUMP = r'''      /* =======================================================
         BUSCADOR RÁPIDO & ATAJOS
      ======================================================= */
      const JUMP_ITEMS = [
        { lbl: "BI-RADS (mama)", tag: "RADS", fn: () => goTo("tab-rads", "birads") },
        { lbl: "TI-RADS (tiroides, PAAF)", tag: "RADS", fn: () => goTo("tab-rads", "tirads") },
        { lbl: "LI-RADS (hígado, CHC)", tag: "RADS", fn: () => goTo("tab-rads", "lirads") },
        { lbl: "Lung-RADS (tamizaje de pulmón)", tag: "RADS", fn: () => goTo("tab-rads", "lungrads") },
        { lbl: "PI-RADS (próstata)", tag: "RADS", fn: () => goTo("tab-rads", "pirads") },
        { lbl: "O-RADS US (ovario y anexos)", tag: "RADS", fn: () => goTo("tab-rads", "orads") },
        { lbl: "Bosniak 2019 (quistes renales)", tag: "RADS", fn: () => goTo("tab-rads", "bosniak") },
        { lbl: "Fleischner 2017 (nódulo pulmonar incidental)", tag: "RADS", fn: () => goTo("tab-rads", "fleischner") },
        { lbl: "Contraste yodado: TFG, nefropatía y metformina", tag: "Contraste", fn: () => goTo("tab-cont", "yod") },
        { lbl: "Premedicación por reacción previa a contraste", tag: "Contraste", fn: () => goTo("tab-cont", "pre") },
        { lbl: "Gadolinio: grupos ACR y FSN", tag: "Contraste", fn: () => goTo("tab-cont", "gd") },
        { lbl: "Embarazo y radiación: dosis fetal", tag: "Contraste", fn: () => goTo("tab-cont", "emb") },
        { lbl: "Lectura sistemática de Rx de tórax", tag: "Lectura", fn: () => goTo("tab-lect", "rxtor") },
        { lbl: "Lectura sistemática de Rx de abdomen", tag: "Lectura", fn: () => goTo("tab-lect", "rxabd") },
        { lbl: "Vision IA (lectura orientativa)", tag: "Lectura", fn: () => goTo("tab-lect", "vision") },
        { lbl: "Historial local", tag: "Más", fn: () => { switchTab("tab-more"); switchMorePanel("historial"); } },
        { lbl: "Rol de guardias", tag: "Rol", fn: () => { switchTab("tab-more"); switchMorePanel("rol"); } }
      ];
'''
js_jump_rest = between(SRC, '      $("quick-jump-input").addEventListener("input", () => {', '      document.querySelectorAll("#quick-strip .quick-chip")')

JS_CHIPS = r'''      document.querySelectorAll("#quick-strip .quick-chip").forEach((c) => c.addEventListener("click", () => {
        const a = c.dataset.qact;
        const map = { tirads: ["tab-rads", "tirads"], lung: ["tab-rads", "lungrads"], fleischner: ["tab-rads", "fleischner"], birads: ["tab-rads", "birads"],
          tfg: ["tab-cont", "yod"], premed: ["tab-cont", "pre"], rxtor: ["tab-lect", "rxtor"], vision: ["tab-lect", "vision"] };
        if (map[a]) goTo(map[a][0], map[a][1]);
      }));

'''

js_settings = between(SRC, "      /* =======================================================\n         AJUSTES: MÓDULOS, PUENTE", "      // 36 Pruebas Determinísticas Reales")
js_settings = rep(js_settings, "AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & 36 PRUEBAS", "AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & @@N@@ PRUEBAS")
js_settings = rep(js_settings,
                  '''        ["quick-strip", "Barra de atajos"], ["home-kpis", "Tarjetas resumen"], ["home-hero", "Banner nueva nota"],
        ["home-quick3", "Accesos rápidos"], ["ia-pulir", "Pulir nota con IA"], ["ia-vision", "Vision IA"]''',
                  '''        ["quick-strip", "Barra de atajos"], ["home-kpis", "Tarjetas resumen"], ["home-hero", "Banner RADS"],
        ["home-quick3", "Accesos rápidos"], ["ia-vision", "Vision IA"]''')
js_settings = rep(js_settings, '      $("btn-open-glossary").addEventListener("click", () => $("modal-glossary").classList.add("open"));\n', "")
js_settings = rep(js_settings, '      $("btn-close-glossary").addEventListener("click", () => $("modal-glossary").classList.remove("open"));\n', "")
js_settings = rep(js_settings, '(data.specialties || data.supportedSpecialties || ["mg"])', '(data.specialties || data.supportedSpecialties || [APP_META.specialty])')
js_settings = rep(js_settings, '        const payload = { app: "mg-assist", schemaVersion: 1, specialty: "mg", exportedAt',
                  '        const payload = { app: APP_META.id, schemaVersion: 1, specialty: APP_META.specialty, exportedAt')
js_settings = rep(js_settings, 'a.download = "mg-assist-respaldo-"', 'a.download = "radio-assist-respaldo-"')

js_sw = between(SRC, "      // Registro PWA Service Worker", "      /* ---------- Bootstrap inicial ---------- */")

JS_BOOT = r'''      /* ---------- Bootstrap inicial ---------- */
      raMigrateLegacy();
      updateGreeting();
      applyTheme(document.documentElement.dataset.initTheme !== "light");
      loadModules();
      renderCheck("rxtor"); renderCheck("rxabd");
      calcBirads(); calcTirads(); calcLirads(); calcLung(); calcPirads(); calcOrads(); calcBosniak(); calcFleischner();
      calcCtr(); calcPre(); calcEmb();
      loadFichas();
      loadHistory();
      loadRol();
      const fInit = getActiveFicha();
      if (fInit) syncFichaToApp(fInit);
    })();
  </script>
</body>
</html>
'''

# ----------------------------------------------------------------------------------------------
# 10) Autodiagnostico (arreglo `tests`): lista de (nombre, expresion JS)
# ----------------------------------------------------------------------------------------------
TESTS = [
    ("TFG CKD-EPI 2021: hombre 40 a, Cr 0.9 = 110.7", 'Math.abs(egfrCkdEpi2021(40, "M", 0.9) - 110.7) < 0.3'),
    ("TFG CKD-EPI 2021: mujer 78 a, Cr 2.1 = 23.7", 'Math.abs(egfrCkdEpi2021(78, "F", 2.1) - 23.7) < 0.3'),
    ("TFG rechaza Cr fuera de rango, sexo vacío y menores de 18 años", 'egfrCkdEpi2021(40, "M", 25) === null && egfrCkdEpi2021(40, "", 1) === null && egfrCkdEpi2021(12, "M", 0.5) === null'),
    ("Contraste yodado: TFG 25 indica profilaxis (ACR-NKF 2020)", 'contrastoYodado({ egfr: 25 }).nivel === "danger" && /INDICADA/.test(contrastoYodado({ egfr: 25 }).prof)'),
    ("Contraste yodado: TFG 50 no indica profilaxis", 'contrastoYodado({ egfr: 50 }).nivel === "ok" && /NO indicada/.test(contrastoYodado({ egfr: 50 }).prof)'),
    ("Contraste yodado: TFG 35 individualiza; AKI con TFG normal indica profilaxis", 'contrastoYodado({ egfr: 35 }).nivel === "warn" && contrastoYodado({ egfr: 80, aki: true }).nivel === "danger"'),
    ("Metformina: TFG 50 sin AKI no se suspende", '/no es necesario suspenderla/.test(contrastoYodado({ egfr: 50, metf: true }).metf)'),
    ("Metformina: TFG 25, AKI o vía intraarterial se suspende 48 h", '/48 h/.test(contrastoYodado({ egfr: 25, metf: true }).metf) && /48 h/.test(contrastoYodado({ egfr: 80, aki: true, metf: true }).metf) && /48 h/.test(contrastoYodado({ egfr: 80, ia: true, metf: true }).metf)'),
    ("Premedicación: horarios de prednisona para estudio a las 10:00", 'premedHorasAntes("10:00", [13, 7, 1]).map((h) => h.hora + (h.prev ? "*" : "")).join(",") === "21:00*,03:00,09:00" && premedHorasAntes("25:00", [1]) === null'),
    ("Premedicación adulto: prednisona 50 mg y difenhidramina 50 mg", 'premedPlan("pred", 40, 70).lines[0].dosis === "50 mg" && premedPlan("pred", 40, 70).lines[1].dosis === "50 mg" && premedPlan("mp", 40, 70).lines[0].dosis === "32 mg"'),
    ("Premedicación pediátrica 20 kg: prednisona 10–14 mg y difenhidramina 25 mg", 'premedPlan("pred", 8, 20).lines[0].dosis.indexOf("10–14 mg") === 0 && premedPlan("pred", 8, 20).lines[1].dosis.indexOf("25 mg") === 0 && /POR PRECISAR/.test(premedPlan("mp", 8, 20).lines[0].dosis) && !/[0-9] mg[/]kg [(]/.test(premedPlan("mp", 8, 20).lines[0].dosis) && premedPlan("mp", 8, 20).lines[0].max === "POR PRECISAR"'),
    ("Premedicación pediátrica respeta los topes (90 kg, 17 años)", 'premedPlan("pred", 17, 90).lines[0].dosis.indexOf("45–50 mg") === 0 && premedPlan("pred", 17, 90).lines[1].dosis.indexOf("50 mg") === 0 && /POR PRECISAR/.test(premedPlan("mp", 17, 90).lines[0].dosis) && premedPlan("mp", 18, 90).lines[0].dosis === "32 mg"'),
    ("Premedicación IV pediátrica no inventa dosis del corticoide", '/POR PRECISAR/.test(premedPlan("iv", 10, 30).lines[0].dosis) && /2 mg[/]kg/.test(premedPlan("iv", 10, 30).lines[1].dosis) && /POR PRECISAR/.test(premedPlan("iv", 10, 30).lines[1].dosis) && /200 mg/.test(premedPlan("iv", 10, 30).lines[1].max) && premedPlan("iv", 10, 30).lines[1].dosis.indexOf("60 mg") === 0 && premedPlan("iv", 40, 70).lines[0].dosis === "40 mg" && premedPlan("iv", 40, 70).lines[1].dosis === "200 mg"'),
    ("Premedicación: cada dosis de cada esquema trae máximo (adulto y pediátrico)", '["pred", "mp", "iv"].every((e) => [40, 8].every((ed) => premedPlan(e, ed, 25).lines.every((l) => l.max && l.dosis && l.cuando))) && premedPlan("zz", 40, 70) === null'),
    ("Gadolinio: grupo I con TFG 20 se evita; grupo II no", 'gadolinio({ grupo: 1, egfr: 20 }).nivel === "danger" && gadolinio({ grupo: 2, egfr: 20 }).nivel !== "danger" && gadolinio({ grupo: 1, egfr: 80 }).nivel === "ok"'),
    ("Gadolinio: agentes en grupo I o II (Eovist en II, gadopiclenol II* provisional) y grupo I contraindicado con TFG < 30", 'GD_AGENTES.length === 9 && GD_AGENTES.every((a) => [1, 2].includes(a[1])) && GD_AGENTES.filter((a) => /Eovist/.test(a[0]))[0][1] === 2 && GD_AGENTES.filter((a) => a[2] === "prov").length === 1 && /Contraindicado [(]ACR[)]/.test(gadolinio({ grupo: 1, egfr: 20 }).texto) && gadolinio({ grupo: 9 }) === null'),
    ("Embarazo: dosis fetal de Rx de tórax menor de 50 mGy y 12 estudios con rango", 'FETAL.length === 12 && FETAL.every((f) => f[1] && f[2] > 0) && fetalBanda(FETAL[3][2]).nivel === "ok" && fetalBanda(10).nivel === "ok"'),
    ("Embarazo: bandas de dosis (50 y 100 mGy), enema baritado renombrado y cifras verificadas (ACOG CO 723, tabla 2)", 'fetalBanda(50).nivel === "warn" && fetalBanda(100).nivel === "danger" && fetalBanda(-1) === null && FETAL.filter((f) => !f[3]).length === 0 && FETAL.some((f) => f[0] === "Enema baritado con doble contraste" && f[1] === "1.0–20 mGy")'),
    ("TI-RADS: puntos a categoría (0, 2, 3, 4–6, ≥7)", '[0, 2, 3, 4, 6, 7, 12].map(tiradsCat).join("") === "1234455"'),
    ("TI-RADS: caso sólido + hipoecoico + más alto + irregular + puntiforme = 12 puntos TR5", 'tiradsPuntos({ comp: 2, eco: 2, forma: 3, marg: 2, focos: [3] }) === 12 && tiradsManejo(12, 10).accion === "paaf" && tiradsManejo(12, 7).accion === "seguimiento" && tiradsPuntos({ comp: "quis", eco: "2", forma: "3", marg: "3", focos: [3] }) === 0 && tiradsPuntos({ comp: "esp", eco: "3", forma: "3", marg: "3", focos: [3, 2] }) === 0 && tiradsCat(0) === 1 && tiradsValido({ comp: "2", eco: "an" }) === false && tiradsValido({ comp: "quis", eco: "an" }) === true && tiradsManejo(12, 4).accion === "ninguna"'),
    ("TI-RADS: umbrales de PAAF y seguimiento de TR3 y TR4", 'tiradsManejo(3, 25).accion === "paaf" && tiradsManejo(3, 20).accion === "seguimiento" && tiradsManejo(3, 10).accion === "ninguna" && tiradsManejo(5, 15).accion === "paaf" && tiradsManejo(5, 12).accion === "seguimiento" && tiradsManejo(5, 8).accion === "ninguna" && tiradsManejo(2, 40).accion === "ninguna" && tiradsManejo(5, NaN).accion === null'),
    ("BI-RADS: 3 ≤ 2 % con seguimiento; 4A–4C y 5 biopsia; 0 imagen adicional", 'BIRADS["3"].p === "≤ 2 %" && /6 meses/.test(BIRADS["3"].c) && ["4A", "4B", "4C", "5"].every((k) => /Biopsia/.test(BIRADS[k].c)) && /adicional/.test(BIRADS["0"].c) && Object.keys(BIRADS).length === 9'),
    ("LI-RADS: APHE no en anillo, tamaño y criterios mayores", 'liradsCat({ aphe: "nr", mm: 25 }) === "LR-4" && liradsCat({ aphe: "nr", mm: 15, lav: true }) === "LR-5" && liradsCat({ aphe: "nr", mm: 15, cap: true }) === "LR-4" && liradsCat({ aphe: "nr", mm: 8, lav: true, cap: true }) === "LR-4" && liradsCat({ aphe: "nr", mm: 25, cre: true }) === "LR-5" && liradsCat({ aphe: "nr", mm: 15 }) === "LR-3" && liradsCat({ aphe: "nr", mm: 10 }) === "LR-3" && liradsCat({ aphe: "nr", mm: 19 }) === "LR-3"'),
    ("LI-RADS: sin APHE, categorías manuales y datos faltantes", 'liradsCat({ aphe: "no", mm: 30 }) === "LR-3" && liradsCat({ aphe: "no", mm: 12, lav: true, cap: true }) === "LR-4" && liradsCat({ tipo: "lrm" }) === "LR-M" && liradsCat({ tipo: "tiv" }) === "LR-TIV" && liradsCat({ tipo: "std", aphe: "" }) === null && Object.keys(LR_INFO).length === 8'),
    ("Lung-RADS v2022: sólido basal 7 mm = 3, 10 mm = 4A, 16 mm = 4B, 5 mm = 2", '["7", "10", "16", "5"].map((mm) => lungRads({ tipo: "solido", mm: Number(mm), estado: "base" })).join(",") === "3,4A,4B,2"'),
    ("Lung-RADS v2022: sólido nuevo y con crecimiento", 'lungRads({ tipo: "solido", mm: 5, estado: "nuevo" }) === "3" && lungRads({ tipo: "solido", mm: 7, estado: "nuevo" }) === "4A" && lungRads({ tipo: "solido", mm: 9, estado: "crece" }) === "4B" && lungRads({ tipo: "solido", mm: 6, estado: "crece" }) === "4A"'),
    ("Lung-RADS v2022: parcialmente sólido, vidrio ≥ 30 mm, manejo escalonado, endobronquial, 4X y categoría 0", 'lungRads({ tipo: "parte", mm: 10, sol: 5 }) === "3" && lungRads({ tipo: "parte", mm: 12, sol: 8 }) === "4B" && lungRads({ tipo: "vidrio", mm: 35 }) === "3" && lungRads({ tipo: "vidrio", mm: 35, estado: "nuevo" }) === "3" && lungRads({ tipo: "vidrio", mm: 35, estado: "estable" }) === "2" && lungRads({ tipo: "vidrio", mm: 35, estado: "crece" }) === "2" && lungRads({ tipo: "vidrio", mm: 29, estado: "base" }) === "2" && lungRads({ tipo: "solido", mm: 7, estado: "estable" }) === "2" && lungRads({ tipo: "solido", mm: 10, estado: "estable" }) === "3" && lungRads({ tipo: "solido", mm: 16, estado: "estable" }) === "4B" && lungRads({ endo: true }) === "4A" && lungRads({ endo: true, estado: "estable" }) === "4B" && lungRads({ tipo: "vidrio", mm: 12 }) === "2" && lungRads({ tipo: "solido", mm: 10, estado: "base", x4: true }) === "4X" && lungRads({ tipo: "inc" }) === "0" && lungRads({ benigno: true }) === "1" && lungRads({ tipo: "solido" }) === null'),
    ("PI-RADS v2.1: zona periférica (DWI y DCE) y zona de transición (T2W y DWI)", 'piradsCat({ zona: "pz", dwi: 3, dce: "pos" }) === 4 && piradsCat({ zona: "pz", dwi: 3, dce: "neg" }) === 3 && piradsCat({ zona: "pz", dwi: 5 }) === 5 && piradsCat({ zona: "tz", t2: 3, dwi: 5 }) === 4 && piradsCat({ zona: "tz", t2: 3, dwi: 4 }) === 3 && piradsCat({ zona: "tz", t2: 2, dwi: 1 }) === 2 && piradsCat({ zona: "tz", t2: 2, dwi: 4 }) === 3 && piradsCat({ zona: "tz", t2: 2, dwi: 5 }) === 3 && piradsCat({ zona: "tz", t2: 2, dwi: 3 }) === 2 && piradsCat({ zona: "" }) === null'),
    ("O-RADS US v2022: quiste simple, típica, hidrosálpinx y uniloculado liso o irregular", 'oradsUS({ meno: "pre", pat: "simple", cm: 2 }) === 1 && oradsUS({ meno: "pos", pat: "simple", cm: 2 }) === 2 && oradsUS({ meno: "pre", pat: "simple", cm: 12 }) === 3 && oradsUS({ pat: "tipica", cm: 5 }) === 2 && oradsUS({ pat: "hidro", cm: 14 }) === 2 && oradsUS({ pat: "hidro" }) === 2 && oradsUS({ pat: "unilocular", cm: 6 }) === 2 && oradsUS({ pat: "unilocular", cm: 10 }) === 3 && oradsUS({ pat: "unilocular", cm: 6, irr: true }) === 3 && oradsUS({ pat: "simple" }) === null'),
    ("O-RADS US v2022: multiloculado, con componente sólido, sólidos y ascitis", 'oradsUS({ pat: "multi", cm: 6, cs: 2 }) === 3 && oradsUS({ pat: "multi", cm: 6, cs: 4 }) === 4 && oradsUS({ pat: "multi", cm: 11, cs: 1 }) === 4 && oradsUS({ pat: "multi", cm: 6, cs: 1, irr: true }) === 4 && oradsUS({ pat: "multi", cm: 6 }) === null && oradsUS({ pat: "uniso" }) === 4 && oradsUS({ pat: "multiso", cs: 2 }) === 4 && oradsUS({ pat: "multiso", cs: 3 }) === 5 && oradsUS({ pat: "multiso", cs: 4 }) === 5 && oradsUS({ pat: "solido", cs: 2 }) === 4 && oradsUS({ pat: "solido", cs: 4 }) === 5 && oradsUS({ pat: "solido", cs: 1 }) === 3 && oradsUS({ pat: "solido", cs: 3, sombra: true }) === 3 && oradsUS({ pat: "solido", cs: 4, sombra: true }) === 5 && oradsUS({ pat: "solidoirr" }) === 5 && oradsUS({ pat: "asc" }) === 5'),
    ("Bosniak 2019: clases I a IV con conducta (IIF vigilancia, IV cirugía)", 'Object.keys(BOSNIAK).join(",") === "I,II,IIF,III,IV" && /Sin seguimiento/.test(BOSNIAK.II[1]) && /6 y 12 meses y luego anual hasta 5 años/.test(BOSNIAK.IIF[1]) && !/POR PRECISAR/.test(BOSNIAK.IIF[1]) && /70 UH/.test($("bo-cls").options[2].textContent) && !/3 cm/.test($("bo-cls").textContent) && /urología/.test(BOSNIAK.IV[1])'),
    ("Fleischner 2017: sólido único según tamaño y riesgo", '/Sin seguimiento/.test(fleischner({ tipo: "solido", mm: 5 })) && /6–12 meses/.test(fleischner({ tipo: "solido", mm: 7 })) && /considerar TC a los 18–24/.test(fleischner({ tipo: "solido", mm: 7 })) && /3 meses/.test(fleischner({ tipo: "solido", mm: 10 })) && /Opcional/.test(fleischner({ tipo: "solido", mm: 5, alto: true })) && fleischner({ tipo: "solido" }) === null'),
    ("Fleischner 2017: subsólidos y nódulos múltiples", '/6–12 meses/.test(fleischner({ tipo: "vidrio", mm: 8 })) && /Sin seguimiento/.test(fleischner({ tipo: "vidrio", mm: 4 })) && /3–6 meses/.test(fleischner({ tipo: "parte", mm: 7 })) && /3–6 meses/.test(fleischner({ tipo: "solido", mm: 7, mult: true })) && /2 y 4 años/.test(fleischner({ tipo: "vidrio", mm: 4, mult: true }))'),
    ("Lectura sistemática: listas de tórax (10 pasos) y abdomen (11 pasos) con avance", 'RX_TORAX.length === 10 && RX_ABD.length === 11 && RX_TORAX.concat(RX_ABD).every((x) => x.t && x.d) && checkSummary(RX_TORAX, [true, true, false]).hechos === 2 && checkSummary(RX_TORAX, [true, true, false]).faltan.length === 8 && checkSummary(RX_ABD, []).hechos === 0'),
    ("Claves clínicas con prefijo propio y respaldo que no pisa otras apps", 'KA("fichas") === "ra_v1_radio_fichas" && KA("history") === "ra_v1_radio_history" && KA("modules") === "ra_v1_radio_modules" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_hist_ttl") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_mg_fichas") && raIsOwn("ra_v1_radio_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === null && raBackupTarget("ra_v1_mg_fichas", APP_META.id) === null && raBackupTarget("ra_v1_radio_history", "otra") === "ra_v1_radio_history" && RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000'),
    ("Contrato del puente: especialidad radiologia, tarea y sin datos del paciente", 'APP_META.specialty === "radiologia" && bridgeBody({ task: "radiografia", prompt: "x" }).specialty === "radiologia" && bridgeBody({}).task === "texto" && Object.keys(bridgeBody({ task: "imagen", contents: [] })).sort().join(",") === "contents,prompt,specialty,systemInstruction,task" && !/nombre|folio|fnac|expediente|curp/i.test(visionPrompt("torax") + visionPrompt("captura"))'),
    ("Puente v31–v33: texto de candidates y de text, y rol compartido con Psiq", 'raBridgeText({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }) === "ok" && raBridgeText({ ok: true, text: "t" }) === "t" && raBridgeText({}) === "" && raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === 5 && raRolRead({ pattern: 5, anchor: "2026-12-01" }).inicio === "2026-12-01" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).anchor === "2026-12-02" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).turno === "N"'),
    ("Vision IA: re-codifica a JPEG (lado ≤ 1600 px) y mimeType siempre image/jpeg", '''(() => {
            const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
            const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
            return VISION_MAX_SIDE === 1600 && a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
          })()'''),
    ("Vision IA: el candado de privacidad se cierra y se desmarca al limpiar la foto", '''(() => {
            $("vision-pii-confirm").checked = true; clearVisionImage();
            return $("btn-vision-run").disabled === true && $("vision-pii-confirm").checked === false && visionCropImg === null && visionCropRect === null && $("vision-preview-wrap").classList.contains("hidden");
          })()'''),
    ("Vision IA: gas intestinal no da falso positivo y el enfisema subcutáneo sí alerta", 'detectPatologicGas({ tejidos_blandos: "Burbuja gástrica y gas en asas intestinales" }) === false && detectPatologicGas({ tejidos_blandos: "Enfisema subcutáneo en pierna", banderas: { gas_partes_blandas_patologico: true } }) === true'),
    ("Vision IA: el aviso dice que la lectura es orientativa y no sustituye al radiólogo", '/no sustituye la interpretación del radiólogo/.test($("calc-vision").textContent) && /no sustituye la interpretación del radiólogo/.test(VISION_AVISO) && /orientativ/.test(visionPrompt("torax"))'),
    ("Historial: el plazo hist_ttl purga lo vencido y 0 es manual", '''(() => {
            const now = Date.now(), h = 3600000, raw = [{ ts: now - 2 * h }, { ts: now - 30 * h }, { ts: now - 100 * h }];
            return filterHistoryTtl(raw, 24, now).length === 1 && filterHistoryTtl(raw, 72, now).length === 2 && filterHistoryTtl(raw, 0, now).length === 3 && filterHistoryTtl(null, 24, now).length === 0;
          })()'''),
    ("Iniciales LFPDPPP seguras", 'initialsOf("Juan Pérez López") === "JPL" && initialsOf("ana") === "A"'),
    ("Al cargar las fichas, el chip de paciente muestra las iniciales de la ficha activa", '''(() => {
            const kf = KA("fichas"), ka = KA("active_ficha");
            const oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId;
            const chip = $("btn-new-patient"), had = chip.classList.contains("has-ficha");
            const ids = ["px-chip-label", "kpi-px-status", "kpi-px-sub"], prev = ids.map((i) => $(i).textContent);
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
          })()'''),
    ("Cada tema cita su guía vigente en pantalla (15 temas con cita)", 'Object.keys(GUIAS).length === 15 && Object.keys(GUIAS).every((k) => GUIAS[k][1] && $("calc-" + k) && $("calc-" + k).textContent.indexOf(GUIAS[k][1].slice(0, 20)) !== -1)'),
    ("CACHE_NAME de sw.js es radio-assist-v<versión> y solo limpia radio-assist-*", '''(() => {
            if (!/^https?:$/.test(location.protocol)) return true; /* sin servidor no se puede leer sw.js */
            const x = new XMLHttpRequest(); x.open("GET", "./sw.js", false); x.send();
            return x.status === 200 && x.responseText.indexOf('const CACHE_NAME = "radio-assist-v' + APP_META.version + '";') !== -1 && x.responseText.indexOf('k.startsWith("radio-assist-")') !== -1 && x.responseText.indexOf('"mg-assist-') === -1;
          })()'''),
    ("El contador de pruebas coincide en el título, el botón y la versión visible", '$("btn-run-selftest").textContent.indexOf("(" + tests.length + ")") !== -1 && $("cfg-selftest-title").textContent.indexOf("(" + tests.length + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v" + APP_META.version) !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v" + APP_META.version) !== -1'),
]
N = len(TESTS)
assert N >= 25, N

tests_js = "      // @@N@@ Pruebas Determinísticas Reales\n      $(\"btn-run-selftest\").addEventListener(\"click\", () => {\n        const tests = [\n"
tests_js += ",\n".join("          [%s, () => %s]" % (json.dumps(n, ensure_ascii=False), e) for n, e in TESTS)
tests_js += r'''
        ];
        let ok = 0; const fails = [];
        tests.forEach(([name, fn]) => { try { if (fn()) ok++; else fails.push(name); } catch (e) { fails.push(name + " (" + e.message + ")"); } });
        $("selftest-output").innerHTML = fails.length === 0
          ? '<div class="alert ok"><strong>✅ ' + ok + '/' + tests.length + ' pruebas aprobadas.</strong> Motor clínico determinístico íntegro.</div>'
          : '<div class="alert danger"><strong>' + ok + '/' + tests.length + ' aprobadas.</strong> Fallos: ' + escapeHtml(fails.join("; ")) + "</div>";
      });

'''

# ----------------------------------------------------------------------------------------------
# 11) Ensamblado
# ----------------------------------------------------------------------------------------------
html = head + sprite + header
html += tab_inicio + tab_rads + tab_cont + tab_lect + tab_more + footer
html += modal_ficha + modal_settings + modal_vision + modal_confirm
html += '  <div class="toast" id="toast" role="status" aria-live="polite"></div>\n  <script>\n    (function () {\n      "use strict";\n\n'
html += js_infra + js_dates + "\n" + js_nav_a + JS_NAV_B + JS_RAD.replace("@@GUIAS@@", json.dumps({k: list(v) for k, v in GUIAS.items()}, ensure_ascii=False))
html += JS_BRIDGE
html += between(SRC, "      // Vision IA con banderas booleanas", '      $("btn-vision-run").addEventListener("click", async () => {')
html += JS_VISION_RUN
html += "      /* =======================================================\n         FICHA MULTI-PACIENTE (Px)\n      ======================================================= */\n"
html += js_fichas + "\n" + js_hist + JS_JUMP + js_jump_rest + JS_CHIPS
html += js_settings + tests_js + js_sw + JS_BOOT
html = html.replace("@@N@@", str(N))
assert "@@" not in html, re.findall(r".{20}@@.{20}", html)[:3]
for pend in ["btn-open-entrega", "urg-", "nota-input", "appendToNota", "glossary", "MG_DRUGS", "calcRenal", "ren-edad", "rx-", "MG Assist", "mg-assist\""]:
    assert pend not in html, "queda texto de MG: " + pend
(out_dir / "index.html").write_text(html, encoding="utf-8")

# ----------------------------------------------------------------------------------------------
# 12) sw.js, manifest.json, icon.svg
# ----------------------------------------------------------------------------------------------
sw = (mg_dir / "sw.js").read_text(encoding="utf-8")
sw = re.sub(r"MG Assist v1\.\d+", "MG Assist v1.3", sw)
sw = re.sub(r"mg-assist-v1\.\d+", "mg-assist-v1.3", sw)
sw = rep(sw, "Service Worker Offline-First para MG Assist v1.3", "Service Worker Offline-First para Radio Assist v1.0")
sw = rep(sw, 'const CACHE_NAME = "mg-assist-v1.3";', 'const CACHE_NAME = "radio-assist-v1.0";')
sw = rep(sw, 'k.startsWith("mg-assist-")', 'k.startsWith("radio-assist-")')
sw = rep(sw, '"MG Assist sin conexión.', '"Radio Assist sin conexión.')
(out_dir / "sw.js").write_text(sw, encoding="utf-8")

manifest = {
    "name": "Radio Assist — Radiología e Imagen",
    "short_name": "Radio Assist",
    "description": "Asistente clínico offline para Radiología e Imagen: RADS (BI-, TI-, LI-, Lung-, PI-, O-RADS), Bosniak, Fleischner, contraste yodado y gadolinio, embarazo y radiación, lectura sistemática de Rx y Vision IA con privacidad.",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#0b0b0c",
    "theme_color": "#0b0b0c",
    "lang": "es-MX",
    "icons": [{"src": "./icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any maskable"}],
}
(out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

icon = (mg_dir / "icon.svg").read_text(encoding="utf-8")
g_old = re.search(r'  <g fill="none" stroke="#f6f1e6".*</svg>', icon, re.S).group(0)
g_new = ('  <g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">\n'
         '    <rect x="120" y="112" width="272" height="288" rx="44"/>\n'
         '    <path d="M256 112v288M120 256h272" stroke-width="14" opacity="0.55"/>\n'
         '  </g>\n'
         '  <circle cx="318" cy="198" r="38" fill="url(#au)"/>\n'
         '  <path d="M170 330c28-44 64-44 92 0s64 44 92 0" fill="none" stroke="url(#au)" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>\n'
         '</svg>')
icon = icon.replace(g_old, g_new)
(out_dir / "icon.svg").write_text(icon, encoding="utf-8")

print("OK: apps/radio generado. Pruebas:", N, "· index.html:", len(html.encode("utf-8")), "bytes")
