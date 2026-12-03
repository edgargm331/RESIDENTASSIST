#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ORL Assist v1.0: genera apps/orl/ a partir de la plantilla A de apps/mg/ (MG Assist v1.3).
Conserva la infraestructura (APP_META, K()/KA(), helpers ra*, encabezado y barra Base44, hojas modales,
fichas, historial con hist_ttl, rol, respaldo cifrado, Vision IA con recorte y candado, autodiagnostico)
y sustituye el contenido clinico de MG por el de Otorrinolaringologia.
Cada corte y cada reemplazo afirma su conteo (falla si MG cambia).
Uso: build_orl_v10.py [repo residentassist]
"""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
SRC = (root / "apps" / "mg" / "index.html").read_text(encoding="utf-8")
SW_SRC = (root / "apps" / "mg" / "sw.js").read_text(encoding="utf-8")
OUT = root / "apps" / "orl"
OUT.mkdir(parents=True, exist_ok=True)


def one(s, marker):
    c = s.count(marker)
    assert c == 1, f"orl v1.0: marcador esperado 1 vez y hay {c}: {marker[:80]!r}"
    return s.index(marker)


def cut(a, b):
    """Texto de SRC desde el marcador a (incluido) hasta el marcador b (excluido)."""
    i = one(SRC, a)
    j = one(SRC, b)
    assert j > i, f"orl v1.0: orden de marcadores invertido: {a[:50]!r} / {b[:50]!r}"
    return SRC[i:j]


def rep(s, old, new, count=1):
    c = s.count(old)
    assert c == count, f"orl v1.0: se esperaban {count} y hay {c}: {old[:90]!r}"
    return s.replace(old, new)


# =====================================================================================
# 1. CABEZA, CSS Y SPRITE (se conservan; solo cambia la marca)
# =====================================================================================
head = cut("<!DOCTYPE html>", "<body class=\"dark\">")
head = rep(head, 'content="MG Assist" />', 'content="ORL Assist" />')
head = rep(head, "<title>MG Assist — Medicina General &amp; Primer Contacto</title>",
           "<title>ORL Assist — Otorrinolaringología &amp; Urgencias</title>")
head = rep(head, "MG Assist v1.3 · Tema \"Base44\"", "ORL Assist v1.0 · Tema \"Base44\"")

BRAND = ('<symbol id="i-brand" viewBox="0 0 512 512"><g stroke="none"><rect width="512" height="512" rx="112" fill="url(#orlBg)"/></g>'
         '<g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M232 100c-64 0-104 50-104 112 0 54 24 80 46 110 18 24 22 42 22 66 0 36 28 64 62 64 42 0 68-34 68-78"/>'
         '<path d="M232 172c-36 0-60 28-60 64 0 32 18 48 36 64"/></g>'
         '<circle cx="262" cy="262" r="24" fill="url(#orlAu)"/>'
         '<path d="M352 192c30 26 30 80 0 108M394 158c50 42 50 136 0 178" fill="none" stroke="url(#orlAu)" stroke-width="18" stroke-linecap="round"/></symbol>')

sprite = cut("<body class=\"dark\">", "  <header class=\"app-header no-print\">")
sprite = rep(sprite, 'id="mgBg"', 'id="orlBg"')
sprite = rep(sprite, 'id="mgAu"', 'id="orlAu"')
i0 = one(sprite, '<symbol id="i-brand"')
i1 = sprite.index("</symbol>", i0) + len("</symbol>")
sprite = sprite[:i0] + BRAND + sprite[i1:]

header = cut("  <header class=\"app-header no-print\">", "  <div id=\"quick-strip\"")
header = rep(header, "Buenos días · Medicina General", "Buenos días · ORL")
header = rep(header, '<h1>MG Assist <span class="spec-pill">MG · v1.3</span></h1>',
             '<h1>ORL Assist <span class="spec-pill">ORL · v1.0</span></h1>')

QUICK = r'''  <div id="quick-strip" class="no-print" data-mod="quick-strip" role="toolbar" aria-label="Atajos clínicos">
    <button type="button" class="quick-chip" data-qact="urg-hints"><svg class="ic"><use href="#i-activity"/></svg>HINTS</button>
    <button type="button" class="quick-chip" data-qact="urg-epi"><svg class="ic"><use href="#i-droplets"/></svg>Epistaxis</button>
    <button type="button" class="quick-chip" data-qact="calc-centor"><svg class="ic"><use href="#i-shield"/></svg>Centor</button>
    <button type="button" class="quick-chip" data-qact="calc-bell"><svg class="ic"><use href="#i-user"/></svg>House-Brackmann</button>
    <button type="button" class="quick-chip" data-qact="rx-oma"><svg class="ic"><use href="#i-pill"/></svg>Receta OMA</button>
    <button type="button" class="quick-chip" data-qact="rx-faringo"><svg class="ic"><use href="#i-pill"/></svg>Faringo</button>
    <button type="button" class="quick-chip" data-qact="nota-ce"><svg class="ic"><use href="#i-file"/></svg>Nota Consulta</button>
    <button type="button" class="quick-chip" data-qact="more-audio"><svg class="ic"><use href="#i-flask"/></svg>Audiometría</button>
  </div>

'''

main_open = cut("  <main>", "    <!-- =========================================================\n         TAB 1: INICIO")

# =====================================================================================
# 2. PESTAÑA 1: INICIO (KPI, hero, accesos + calculadoras: Centor, House-Brackmann, Función renal)
# =====================================================================================
tab1_top = cut("    <!-- =========================================================\n         TAB 1: INICIO",
               "        <div class=\"tile-grid no-print\" id=\"calc-subnav\">")
tab1_top = rep(tab1_top, "TAB 1: INICIO & CALCULADORAS DE CONSULTA (8 ESCALAS)", "TAB 1: INICIO & CALCULADORAS DE CONSULTA (3)")
tab1_top = rep(tab1_top, "Buscar escala, protocolo, dosis o nota (ej. CURB, NEWS2, IVU)...",
               "Buscar escala, tema, dosis o nota (ej. HINTS, epistaxis, Bell)...")
tab1_top = rep(tab1_top, "<h2>Escalas de consulta (8)</h2>", "<h2>Escalas de consulta (3)</h2>")
tab1_top = rep(tab1_top, "Consulta externa, historia clínica, urgencias o referencia con auditoría local y pulido IA opcional.",
               "Consulta externa, urgencias ORL, interconsulta o referencia con auditoría local y pulido IA opcional.")

TILES1 = r'''        <div class="tile-grid no-print" id="calc-subnav">
          <button type="button" class="tile active" data-calc="centor" data-mod="calc-centor">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-shield"/></svg></span><span class="tile-val" id="tile-centor-val">0 pts</span></div>
            <span class="tile-title">Centor / McIsaac</span><span class="tile-sub">Faringoamigdalitis</span>
          </button>
          <button type="button" class="tile" data-calc="bell" data-mod="calc-bell">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-user"/></svg></span><span class="tile-val" id="tile-bell-val">--</span></div>
            <span class="tile-title">House-Brackmann</span><span class="tile-sub">Parálisis facial · Bell</span>
          </button>
          <button type="button" class="tile" data-calc="renal" data-mod="calc-renal">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-ren-val">--</span></div>
            <span class="tile-title">Función Renal</span><span class="tile-sub">CG · CKD-EPI · Schwartz</span>
          </button>
        </div>

        <!-- 1. CENTOR / McISAAC -->
        <div id="calc-centor" class="calc-panel active">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-shield"/></svg>Centor / McIsaac</h3><span class="badge ok" id="cen-badge">0 pts</span></div>
            <div class="inset">
              <label class="field">Grupo de edad<span class="select-wrap"><select id="cen-edad"><option value="1">3 a 14 años (+1)</option><option value="0" selected>15 a 44 años (0)</option><option value="-1">45 años o más (−1)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
            <div class="checks">
              <label class="check-pill"><input type="checkbox" class="cen-in" value="Fiebre >38 °C" /> Fiebre &gt; 38 °C (+1)</label>
              <label class="check-pill"><input type="checkbox" class="cen-in" value="Ausencia de tos" /> Ausencia de tos (+1)</label>
              <label class="check-pill"><input type="checkbox" class="cen-in" value="Adenopatías cervicales anteriores dolorosas" /> Adenopatías cervicales anteriores dolorosas (+1)</label>
              <label class="check-pill"><input type="checkbox" class="cen-in" value="Exudado o hipertrofia amigdalina" /> Exudado o hipertrofia amigdalina (+1)</label>
            </div>
            <div id="cen-res" class="alert ok"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-cen-rx"><svg class="ic"><use href="#i-pill"/></svg>Abrir protocolo Faringo</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-cen-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button>
            </div>
            <div class="alert info fuente-orl" data-topic="faringo"></div>
          </div>
        </div>

        <!-- 2. HOUSE-BRACKMANN -->
        <div id="calc-bell" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-user"/></svg>House-Brackmann</h3><span class="badge" id="hbk-badge">--</span></div>
            <p class="cfg-help">Califica la peor de las tres regiones; la asimetría en reposo sube el grado a V como mínimo. Evalúa con esfuerzo máximo del paciente.</p>
            <div class="inset">
              <label class="field">Frente (elevar cejas)<span class="select-wrap"><select id="hbk-frente"><option value="1">Movimiento normal</option><option value="2">Moderado a bueno</option><option value="3">Leve a moderado</option><option value="4">Ninguno</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">Ojo (cierre palpebral)<span class="select-wrap"><select id="hbk-ojo"><option value="1">Cierre normal</option><option value="2">Completo con mínimo esfuerzo</option><option value="3">Completo con esfuerzo</option><option value="4">Incompleto</option><option value="6">Sin movimiento</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">Boca (sonrisa con esfuerzo máximo)<span class="select-wrap"><select id="hbk-boca"><option value="1">Normal</option><option value="2">Leve asimetría</option><option value="3">Leve debilidad con esfuerzo máximo</option><option value="4">Asimétrica con esfuerzo máximo</option><option value="5">Movimiento apenas perceptible</option><option value="6">Sin movimiento</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <div class="checks"><label class="check-pill"><input type="checkbox" id="hbk-reposo" /> Asimetría de la cara en reposo</label></div>
            </div>
            <div id="hbk-res" class="alert"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-bell-rx"><svg class="ic"><use href="#i-pill"/></svg>Abrir protocolo Bell</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-hbk-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button>
            </div>
            <div class="alert info fuente-orl" data-topic="bell"></div>
          </div>
        </div>

'''

renal_html = cut("        <!-- 1. FUNCIÓN RENAL (ADULTO + SCHWARTZ PEDIÁTRICO) -->", "        <!-- 2. ANTROPOMETRÍA -->")
renal_html = rep(renal_html, "<!-- 1. FUNCIÓN RENAL (ADULTO + SCHWARTZ PEDIÁTRICO) -->", "<!-- 3. FUNCIÓN RENAL (ajuste de dosis; ADULTO + SCHWARTZ PEDIÁTRICO) -->")
renal_html = rep(renal_html, '<div id="calc-renal" class="calc-panel active">', '<div id="calc-renal" class="calc-panel">')

TAB1_END = "      </div>\n    </section>\n\n"

# =====================================================================================
# 3. PESTAÑA 2: URGENCIAS ORL (HINTS, epistaxis, absceso periamigdalino, hipoacusia súbita)
# =====================================================================================
entrega_card = cut("        <div class=\"card no-print\" style=\"margin-bottom:14px;padding:14px\">", "        <div class=\"tile-grid no-print\" id=\"urg-subnav\">")

TAB2_A = r'''    <!-- =========================================================
         TAB 2: URGENCIAS ORL (4 TEMAS)
    ========================================================== -->
    <section id="tab-urg" class="tab-panel">
      <div class="band band-alt">
        <div class="section-hdr no-print">
          <h2>Urgencias ORL (4)</h2>
          <button type="button" class="link-gold" id="btn-urg-note">Enviar a nota <svg class="ic"><use href="#i-arrow"/></svg></button>
        </div>

'''

TAB2_B = r'''        <div class="tile-grid no-print" id="urg-subnav">
          <button type="button" class="tile active" data-calc="hints" data-mod="urg-hints">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-hints-val">--</span></div>
            <span class="tile-title">Vértigo agudo · HINTS</span><span class="tile-sub">Central vs periférico</span>
          </button>
          <button type="button" class="tile" data-calc="epistaxis" data-mod="urg-epi">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-droplets"/></svg></span><span class="tile-val" id="tile-epi-val">--</span></div>
            <span class="tile-title">Epistaxis</span><span class="tile-sub">Manejo escalonado</span>
          </button>
          <button type="button" class="tile" data-calc="apa" data-mod="urg-apa">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-alert"/></svg></span><span class="tile-val" id="tile-apa-val">--</span></div>
            <span class="tile-title">Absceso periamigdalino</span><span class="tile-sub">Alarma y manejo</span>
          </button>
          <button type="button" class="tile" data-calc="hsn" data-mod="urg-hsn">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-clock"/></svg></span><span class="tile-val" id="tile-hsn-val">--</span></div>
            <span class="tile-title">Hipoacusia súbita</span><span class="tile-sub">Abordaje y esteroide</span>
          </button>
        </div>

        <!-- U1. HINTS -->
        <div id="calc-hints" class="calc-panel active">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-activity"/></svg>HINTS (vértigo agudo)</h3><span class="badge" id="hints-badge">--</span></div>
            <p class="cfg-help">Solo aplica en síndrome vestibular agudo (vértigo continuo con nistagmo espontáneo) y con examinador entrenado. Sin nistagmo, HINTS no es válido. Un solo hallazgo central basta para considerar un evento vascular.</p>
            <div class="inset">
              <label class="field">Impulso cefálico (HIT)<span class="select-wrap"><select id="hints-hi"><option value="">Elegir...</option><option value="anormal">Anormal: sacada correctiva de refijación (periférico)</option><option value="normal">Normal: sin sacada correctiva (CENTRAL)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">Nistagmo espontáneo<span class="select-wrap"><select id="hints-nys"><option value="">Elegir...</option><option value="uni">Unidireccional, horizontal; se intensifica hacia la fase rápida (periférico)</option><option value="cambia">Cambia de dirección con la mirada, o vertical/torsional puro (CENTRAL)</option><option value="ausente">Ausente (HINTS no aplica)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">Test of skew (cover alterno)<span class="select-wrap"><select id="hints-skew"><option value="">Elegir...</option><option value="no">Sin desviación vertical de refijación (periférico)</option><option value="si">Desviación vertical de refijación (CENTRAL)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <div class="checks"><label class="check-pill danger-pill"><input type="checkbox" id="hints-hipo" /> Hipoacusia unilateral nueva (HINTS plus)</label></div>
            </div>
            <div id="hints-res" class="alert"></div>
            <div class="alert" id="hints-extra"><strong>Interpretación:</strong>
              <ul>
                <li><strong>Periférico</strong> (neuritis vestibular): los tres hallazgos periféricos a la vez (impulso anormal, nistagmo unidireccional, sin skew).</li>
                <li><strong>Central</strong> (EVC de fosa posterior): impulso normal, o nistagmo que cambia de dirección/vertical, o skew presente. Hipoacusia unilateral nueva sugiere AICA.</li>
                <li>HINTS no sustituye la valoración neurológica: busca ataxia de tronco, disartria, diplopía, déficit focal y cefalea súbita. La RM con difusión puede ser negativa en las primeras 24–48 h.</li>
                <li>Vértigo posicional breve y recurrente: maniobra de Dix-Hallpike y reposicionamiento (AAO-HNSF VPPB 2017), no HINTS.</li>
              </ul>
            </div>
            <div class="btn-stack"><button type="button" class="btn btn-primary btn-lg" id="btn-hints-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button></div>
            <div class="alert info fuente-orl" data-topic="hints"></div>
          </div>
        </div>

        <!-- U2. EPISTAXIS -->
        <div id="calc-epistaxis" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-droplets"/></svg>Epistaxis</h3><span class="badge ok" id="epi-badge">Sin banderas</span></div>
            <div class="mini-label danger-text">Banderas rojas</div>
            <div class="checks">
              <label class="check-pill danger-pill"><input type="checkbox" class="epi-in" data-flag="inestable" value="Inestabilidad hemodinámica" /> Inestabilidad hemodinámica (hipotensión, taquicardia, síncope)</label>
              <label class="check-pill danger-pill"><input type="checkbox" class="epi-in" data-flag="posterior" value="Sangrado posterior" /> Sangrado posterior (sangre abundante por la orofaringe)</label>
              <label class="check-pill danger-pill"><input type="checkbox" class="epi-in" data-flag="persiste" value="Persiste tras presión" /> Persiste tras 15 min de presión continua</label>
              <label class="check-pill"><input type="checkbox" class="epi-in" data-flag="anticoag" value="Anticoagulante o coagulopatía" /> Anticoagulante, antiagregante o coagulopatía</label>
              <label class="check-pill"><input type="checkbox" class="epi-in" data-flag="trauma" value="Trauma reciente" /> Trauma facial o craneal reciente</label>
              <label class="check-pill"><input type="checkbox" class="epi-in" data-flag="tumor" value="Sospecha de tumor o HHT" /> Sospecha de tumor (unilateral recurrente, masa, varón adolescente) o telangiectasias (HHT)</label>
            </div>
            <div id="epi-res" class="alert ok"></div>
            <div class="mini-label">Manejo escalonado</div>
            <div class="alert">
              <ul>
                <li><strong>Paso 1. Primeros auxilios:</strong> sentado e inclinado hacia adelante; comprimir la parte blanda de la nariz de forma continua 15 minutos sin soltar para revisar. Evitar la posición supina.</li>
                <li><strong>Paso 2. Vasoconstrictor tópico:</strong> retirar coágulos, aplicar vasoconstrictor tópico (p. ej. oximetazolina 0.05 %) y repetir la presión. Dosis y duración: POR PRECISAR.</li>
                <li><strong>Paso 3. Localizar el sitio:</strong> rinoscopia anterior con luz y espéculo. Si el sitio es visible: cauterización química con nitrato de plata, <strong>solo en un lado del tabique</strong> (nunca bilateral).</li>
                <li><strong>Paso 4. Taponamiento anterior:</strong> absorbible (preferido si hay anticoagulante o coagulopatía) o no absorbible. Con tapón no absorbible, reevaluar en un máximo de 72 h para retirarlo.</li>
                <li><strong>Paso 5. Sangrado posterior o falla:</strong> taponamiento posterior (balón), ingreso con monitoreo de SpO₂ y valoración de ORL para ligadura o embolización endoscópica.</li>
                <li><strong>Ácido tranexámico tópico:</strong> opción en sangrado persistente (AAO-HNSF 2020). Dosis y máximo: POR PRECISAR. No usar la vía sistémica de rutina.</li>
                <li><strong>Laboratorio y PA:</strong> Hb y TP/INR si hay anticoagulante o sangrado importante; controlar la presión arterial. Sin TC de rutina. Antibiótico sistémico con tapón: no de rutina (criterio individual: POR PRECISAR).</li>
                <li><strong>Niños:</strong> en menores de 2 años la epistaxis espontánea es rara: buscar trauma, cuerpo extraño (unilateral y fétida) o maltrato.</li>
                <li><strong>Prevención:</strong> humectar la mucosa (solución salina o emoliente), evitar manipulación nasal y AINE esa semana.</li>
              </ul>
            </div>
            <div class="btn-stack"><button type="button" class="btn btn-primary btn-lg" id="btn-epi-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button></div>
            <div class="alert info fuente-orl" data-topic="epistaxis"></div>
          </div>
        </div>

        <!-- U3. ABSCESO PERIAMIGDALINO -->
        <div id="calc-apa" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-alert"/></svg>Absceso periamigdalino</h3><span class="badge ok" id="apa-badge">Sin datos</span></div>
            <div class="mini-label danger-text">Datos de alarma (vía aérea y espacios profundos)</div>
            <div class="checks">
              <label class="check-pill danger-pill"><input type="checkbox" class="apa-in" data-flag="estridor" value="Estridor o disnea" /> Estridor, disnea o postura en trípode</label>
              <label class="check-pill danger-pill"><input type="checkbox" class="apa-in" data-flag="babeo" value="Babeo / no deglute saliva" /> Babeo o incapacidad para tragar saliva</label>
              <label class="check-pill danger-pill"><input type="checkbox" class="apa-in" data-flag="cuello" value="Tortícolis o edema cervical" /> Tortícolis, rigidez, edema o dolor cervical</label>
            </div>
            <div class="mini-label">Datos de absceso y de riesgo</div>
            <div class="checks">
              <label class="check-pill"><input type="checkbox" class="apa-in" data-flag="trismus" value="Trismus" /> Trismus</label>
              <label class="check-pill"><input type="checkbox" class="apa-in" data-flag="voz" value="Voz de papa caliente" /> Voz «de papa caliente»</label>
              <label class="check-pill"><input type="checkbox" class="apa-in" data-flag="uvula" value="Úvula desviada / abombamiento unilateral" /> Úvula desviada o abombamiento periamigdalino unilateral</label>
              <label class="check-pill"><input type="checkbox" class="apa-in" data-flag="toxico" value="Toxicidad o deshidratación" /> Fiebre alta, taquicardia, hipotensión o deshidratación</label>
              <label class="check-pill"><input type="checkbox" class="apa-in" data-flag="inmuno" value="Diabetes o inmunocompromiso" /> Diabetes o inmunocompromiso</label>
            </div>
            <div id="apa-res" class="alert ok"></div>
            <div class="mini-label">Manejo</div>
            <div class="alert">
              <ul>
                <li><strong>Confirmar:</strong> clínica; aspiración con aguja (confirma pus), ecografía intraoral o TC de cuello con contraste si hay duda o sospecha de extensión.</li>
                <li><strong>Drenaje:</strong> aspiración con aguja o incisión y drenaje; amigdalectomía en caliente en casos seleccionados (decisión de ORL).</li>
                <li><strong>Antibiótico IV inicial</strong> (cobertura de <em>S. pyogenes</em>, anaerobios y <em>S. aureus</em>): ampicilina-sulbactam 3 g IV c/6 h; máx. 12 g/día de la combinación. Ajuste renal: depuración 15–29 mL/min c/12 h; 5–14 mL/min c/24 h (ficha técnica; POR PRECISAR confirmar). Pediátrico: POR PRECISAR.</li>
                <li><strong>Alergia a betalactámicos:</strong> clindamicina 600 mg IV c/8 h; máx. 2,700 mg/día. Sin ajuste renal habitual (POR PRECISAR). Pediátrico: POR PRECISAR.</li>
                <li><strong>Paso a vía oral</strong> cuando ceda la fiebre y mejore el trismus, completando el ciclo total. Esquema y duración: POR PRECISAR.</li>
                <li><strong>Analgesia e hidratación:</strong> paracetamol 500–1,000 mg c/6–8 h; máx. 4,000 mg/día (2,000 mg/día con hepatopatía o &lt; 50 kg); pediátrico 10–15 mg/kg/dosis, máx. 75 mg/kg/día. Esteroide sistémico: POR PRECISAR (evidencia limitada).</li>
                <li><strong>Ingreso:</strong> datos de alarma, toxicidad, intolerancia a la vía oral, diabetes o inmunocompromiso, o drenaje no logrado.</li>
                <li><strong>Diferencial:</strong> absceso parafaríngeo o retrofaríngeo (sobre todo en niños), mononucleosis, tumor amigdalino.</li>
              </ul>
            </div>
            <div class="btn-stack"><button type="button" class="btn btn-primary btn-lg" id="btn-apa-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button></div>
            <div class="alert info fuente-orl" data-topic="apa"></div>
          </div>
        </div>

        <!-- U4. HIPOACUSIA SÚBITA -->
        <div id="calc-hsn" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-clock"/></svg>Hipoacusia súbita neurosensorial</h3><span class="badge" id="hsn-badge">--</span></div>
            <p class="cfg-help">Definición: pérdida neurosensorial de &ge; 30 dB en al menos 3 frecuencias contiguas, instalada en 72 h o menos. Es una urgencia otológica. Solo adultos (&ge; 18 años); en niños: POR PRECISAR.</p>
            <div class="checks">
              <label class="check-pill"><input type="checkbox" class="hsn-in" data-flag="ns" value="Pérdida neurosensorial confirmada" /> Pérdida neurosensorial confirmada (otoscopia normal y diapasones o audiometría)</label>
              <label class="check-pill danger-pill"><input type="checkbox" class="hsn-in" data-flag="neuro" value="Vértigo intenso o déficit neurológico" /> Vértigo intenso, déficit neurológico, diplopía, disartria o cefalea súbita</label>
            </div>
            <div id="hsn-res" class="alert"></div>
            <div class="mini-label">Abordaje</div>
            <div class="alert">
              <ul>
                <li><strong>1. Excluir pérdida conductiva:</strong> otoscopia (cerumen, líquido, perforación) y diapasones (Weber y Rinne).</li>
                <li><strong>2. Audiometría</strong> lo antes posible (idealmente en las primeras 2 semanas).</li>
                <li><strong>3. Datos centrales:</strong> vértigo o déficit focal obligan a descartar EVC (AICA): HINTS y neuroimagen.</li>
                <li><strong>4. Esteroide sistémico:</strong> prednisona 1 mg/kg/día VO en una toma; máx. 60 mg/día; 7–14 días (se usa 10 días en el protocolo). Mientras antes, mejor; iniciar en las primeras 2 semanas. Sin ajuste renal. Precaución en diabetes, HTA no controlada, úlcera y trastornos psiquiátricos (vigilar glucosa).</li>
                <li><strong>5. Esteroide intratimpánico</strong> (dexametasona): terapia de rescate (2–6 semanas) o inicial combinada/alternativa a cargo de ORL. Dosis: POR PRECISAR.</li>
                <li><strong>6. RM con gadolinio o ABR</strong> para descartar lesión retrococlear (schwannoma vestibular).</li>
                <li><strong>No indicar:</strong> TC de rutina, antivirales, trombolíticos, vasodilatadores, vasoactivos ni antioxidantes como tratamiento (recomendación en contra de la guía). Oxígeno hiperbárico: opción con esteroide en las primeras 2 semanas, a cargo de ORL.</li>
                <li><strong>Seguimiento:</strong> audiometría de control, orientar sobre pronóstico y rehabilitación auditiva (auxiliar auditivo) si persiste.</li>
              </ul>
            </div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-hsn-rx"><svg class="ic"><use href="#i-pill"/></svg>Abrir protocolo esteroide</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-hsn-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button>
            </div>
            <div class="alert info fuente-orl" data-topic="hsn"></div>
          </div>
        </div>
      </div>
    </section>

'''

# =====================================================================================
# 4. PESTAÑA 3: RECETAS Y PROTOCOLOS ORL
# =====================================================================================
TAB3 = r'''    <!-- =========================================================
         TAB 3: RECETAS & PROTOCOLOS ORL (ART. 29-30 RIS)
    ========================================================== -->
    <section id="tab-rx" class="tab-panel">
      <div class="band band-hero">
        <span class="tag tag-gold tag-badge"><svg class="ic"><use href="#i-shield"/></svg>Protocolos ORL · Art. 29–30 RIS · Offline</span>
        <h2 class="page-title">Recetas e indicaciones,<br /><span class="gold-text">seguras por paciente</span></h2>
        <p class="page-sub">Ajuste automático por peso, edad (pediatría mg/kg con tope), TFG, embarazo y alergias. Cada protocolo muestra su fuente. El texto clínico está pendiente de aprobación del médico.</p>
      </div>

      <div class="band band-alt">
        <details class="acc acc-card no-print" id="rx-patient-drawer">
          <summary><span><strong>Datos del paciente</strong> <small id="rx-patient-summary" style="color:var(--muted);font-weight:500">Captura peso, edad y TFG</small></span><svg class="ic chev"><use href="#i-chevron"/></svg></summary>
          <div class="acc-body">
            <div class="grid-3">
              <label class="field">Peso (kg)<input type="number" id="rx-peso" inputmode="decimal" step="0.5" placeholder="70" /></label>
              <label class="field">Edad (años)<input type="number" id="rx-edad" inputmode="decimal" step="0.5" placeholder="35" /></label>
              <label class="field">TFG<input type="number" id="rx-tfg" inputmode="numeric" placeholder="90" /></label>
            </div>
            <div class="checks">
              <label class="check-pill danger-pill"><input type="checkbox" id="rx-alergia" /> Alergia betalactámicos</label>
              <label class="check-pill danger-pill"><input type="checkbox" id="rx-embarazo" /> Embarazo / lactancia</label>
              <label class="check-pill"><input type="checkbox" id="rx-gastritis" /> Riesgo GI</label>
              <label class="check-pill"><input type="checkbox" id="rx-hepato" /> Hepatopatía</label>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-pull-renal"><svg class="ic"><use href="#i-refresh"/></svg>Traer de Función Renal / Ficha</button>
          </div>
        </details>

        <div class="mini-label" style="margin-top:16px">1. Elige un protocolo de Otorrinolaringología</div>
        <div class="tile-grid no-print" id="rx-proto-grid">
          <button type="button" class="tile active" data-proto="oma"><span class="tile-title">Otitis media aguda</span><span class="tile-sub">Observación vs antibiótico</span></button>
          <button type="button" class="tile" data-proto="oea"><span class="tile-title">Otitis externa aguda</span><span class="tile-sub">Gotas tópicas</span></button>
          <button type="button" class="tile" data-proto="faringo"><span class="tile-title">Faringoamigdalitis</span><span class="tile-sub">Solo si GAS confirmado</span></button>
          <button type="button" class="tile" data-proto="rsa"><span class="tile-title">Rinosinusitis aguda</span><span class="tile-sub">Criterios bacterianos</span></button>
          <button type="button" class="tile" data-proto="bell"><span class="tile-title">Parálisis de Bell</span><span class="tile-sub">Esteroide ≤ 72 h</span></button>
          <button type="button" class="tile" data-proto="hsn"><span class="tile-title">Hipoacusia súbita</span><span class="tile-sub">Esteroide sistémico</span></button>
        </div>

        <div class="card" style="margin-top:14px">
          <div class="card-head"><h3 class="h-sm" id="rx-active-title">Otitis media aguda</h3><span class="tag tag-gold">PROTOCOLO</span></div>
          <div id="rx-extra-oma" class="hidden">
            <div class="checks">
              <label class="check-pill"><input type="checkbox" id="rx-oma-grave" /> Gravedad: otalgia &ge; 48 h, fiebre &ge; 39 °C o toxicidad</label>
              <label class="check-pill"><input type="checkbox" id="rx-oma-otorrea" /> Otorrea</label>
              <label class="check-pill"><input type="checkbox" id="rx-oma-bilat" /> Bilateral</label>
              <label class="check-pill"><input type="checkbox" id="rx-oma-abx" /> Decidí iniciar antibiótico (decisión compartida)</label>
            </div>
          </div>
          <div id="rx-extra-oea" class="hidden">
            <div class="checks"><label class="check-pill"><input type="checkbox" id="rx-oea-ext" /> Extensión fuera del conducto, diabetes o inmunocompromiso</label></div>
          </div>
          <div id="rx-extra-faringo" class="hidden">
            <div class="checks"><label class="check-pill"><input type="checkbox" id="rx-far-pos" /> Prueba rápida o cultivo positivo para estreptococo del grupo A</label></div>
          </div>
          <div id="rx-extra-rsa" class="hidden">
            <div class="mini-label">Criterios de rinosinusitis bacteriana (cualquiera)</div>
            <div class="checks">
              <label class="check-pill"><input type="checkbox" id="rx-rsa-c1" /> Persistencia &ge; 10 días sin mejoría</label>
              <label class="check-pill"><input type="checkbox" id="rx-rsa-c2" /> Inicio grave: fiebre &ge; 39 °C y secreción purulenta &ge; 3–4 días seguidos</label>
              <label class="check-pill"><input type="checkbox" id="rx-rsa-c3" /> Doble empeoramiento (mejoría inicial y luego empeora)</label>
            </div>
          </div>
          <div id="rx-extra-bell" class="hidden">
            <div class="checks">
              <label class="check-pill"><input type="checkbox" id="rx-bell-72" checked /> Inicio &le; 72 h</label>
              <label class="check-pill"><input type="checkbox" id="rx-bell-antiv" /> Agregar antiviral (con esteroide, inicio &le; 72 h)</label>
              <label class="check-pill danger-pill"><input type="checkbox" id="rx-bell-roja" /> Frente respetada, déficit neurológico, vesículas, otorrea o trauma (no es Bell típica)</label>
            </div>
          </div>
          <div id="rx-extra-hsn" class="hidden">
            <div class="checks">
              <label class="check-pill"><input type="checkbox" id="rx-hsn-ns" /> Pérdida neurosensorial confirmada (no conductiva)</label>
              <label class="check-pill danger-pill"><input type="checkbox" id="rx-hsn-roja" /> Vértigo intenso o déficit neurológico (descartar EVC)</label>
            </div>
          </div>
          <div id="rx-alerts"></div>
          <div class="output-box" id="rx-output"></div>
          <div class="alert info fuente-orl" id="rx-fuente" data-topic="oma"></div>
          <div class="btn-duo no-print">
            <button type="button" class="btn btn-primary" id="btn-rx-copy"><svg class="ic"><use href="#i-copy"/></svg>Copiar guía</button>
            <button type="button" class="btn btn-secondary" id="btn-rx-note"><svg class="ic"><use href="#i-clip"/></svg>Enviar a Nota</button>
          </div>
        </div>

        <!-- RECETA MÉDICA ART. 29-30 RIS -->
        <div class="card" style="margin-top:14px">
          <div class="card-head"><h3 class="h-sm">2. Receta médica para el paciente</h3><span class="tag">ART. 29–30 RIS</span></div>
          <p class="cfg-help">Dosis única por fármaco con alertas de tope diario, duplicidad, alergia, función renal y embarazo.</p>
          <label class="field">Diagnóstico en receta<input type="text" id="rx-receta-diag" placeholder="Ej. Otitis media aguda" /></label>
          <div id="rx-receta-alerts"></div>
          <div id="rx-receta-items"></div>
          <label class="field" style="margin-top:12px">Agregar medicamento del catálogo ORL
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

# =====================================================================================
# 5. PESTAÑA 4: NOTAS (se conserva; cambia el texto de MG por el de ORL)
# =====================================================================================
tab4 = cut("    <!-- =========================================================\n         TAB 4: NOTAS CLÍNICAS NOM-004",
           "    <!-- =========================================================\n         TAB 5: MÁS")
tab4 = rep(tab4, "Frases rápidas de exploración (MG)", "Frases rápidas de exploración (ORL)")
tab4 = rep(tab4, "Glosario MG</button>", "Glosario ORL</button>")

# =====================================================================================
# 6. PESTAÑA 5: MÁS (Estudios: audiometría + Vision IA; Historial y Rol se conservan)
# =====================================================================================
TAB5_A = r'''    <!-- =========================================================
         TAB 5: MÁS (ESTUDIOS · HISTORIAL · ROL DE GUARDIAS)
    ========================================================== -->
    <section id="tab-more" class="tab-panel">
      <div class="band band-alt">
        <div class="seg no-print" id="more-subnav">
          <button type="button" class="active" data-more="estudios"><svg class="ic"><use href="#i-flask"/></svg>Estudios</button>
          <button type="button" data-more="historial"><svg class="ic"><use href="#i-clock"/></svg>Historial</button>
          <button type="button" data-more="rol"><svg class="ic"><use href="#i-calendar"/></svg>Rol</button>
        </div>

        <!-- 5.1 ESTUDIOS: AUDIOMETRÍA OFFLINE + VISION IA -->
        <div id="more-panel-estudios">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-flask"/></svg>Audiometría tonal rápida</h3><span class="tag">OFFLINE</span></div>
            <p class="cfg-help">Umbrales por vía aérea en dB HL. Promedio de 500, 1000, 2000 y 4000 Hz por oído y grado de pérdida según la OMS.</p>
            <div class="mini-label">Oído derecho</div>
            <div class="grid-2">
              <label class="field">500 Hz<input type="number" class="aud-in" id="aud-od-500" step="5" placeholder="15" /></label>
              <label class="field">1000 Hz<input type="number" class="aud-in" id="aud-od-1000" step="5" placeholder="15" /></label>
              <label class="field">2000 Hz<input type="number" class="aud-in" id="aud-od-2000" step="5" placeholder="20" /></label>
              <label class="field">4000 Hz<input type="number" class="aud-in" id="aud-od-4000" step="5" placeholder="25" /></label>
            </div>
            <div class="mini-label">Oído izquierdo</div>
            <div class="grid-2">
              <label class="field">500 Hz<input type="number" class="aud-in" id="aud-oi-500" step="5" placeholder="15" /></label>
              <label class="field">1000 Hz<input type="number" class="aud-in" id="aud-oi-1000" step="5" placeholder="15" /></label>
              <label class="field">2000 Hz<input type="number" class="aud-in" id="aud-oi-2000" step="5" placeholder="20" /></label>
              <label class="field">4000 Hz<input type="number" class="aud-in" id="aud-oi-4000" step="5" placeholder="25" /></label>
            </div>
            <div class="metric-row">
              <div class="metric-box"><div class="metric-label">PTA derecho</div><div class="metric-val" id="aud-od-pta">--</div><div class="metric-sub" id="aud-od-grado">dB HL</div></div>
              <div class="metric-box"><div class="metric-label">PTA izquierdo</div><div class="metric-val" id="aud-oi-pta">--</div><div class="metric-sub" id="aud-oi-grado">dB HL</div></div>
            </div>
            <div id="aud-res" class="alert"></div>
            <div class="btn-stack"><button type="button" class="btn btn-secondary btn-lg" id="btn-aud-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button></div>
            <div class="alert info fuente-orl" data-topic="audio"></div>
          </div>

          <div class="card" data-mod="ia-vision">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-camera"/></svg>Vision IA (Otoscopia / Audiograma / TC)</h3><span class="tag tag-gold">CANDADOS JS</span></div>
            <p class="cfg-help">La foto no debe incluir nombre, expediente, CURP, NSS, fecha de nacimiento, teléfono, código de barras o QR. Al elegirla podrás recortarla; se envía solo el recorte, sin EXIF/GPS. La lectura es orientativa y requiere validación del médico.</p>
            <label class="field">Tipo de imagen
              <span class="select-wrap"><select id="vision-mode"><option value="oto">Otoscopia o endoscopia (descripción orientativa)</option><option value="audio">Audiograma (lectura orientativa)</option><option value="tc">TC o radiografía de senos, oído o cuello (descripción orientativa)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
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
            <div id="vision-alerts"></div>
            <div class="output-box" id="vision-output"></div>
          </div>
        </div>

'''

more_tail = cut("        <!-- 5.2 HISTORIAL LOCAL LFPDPPP -->", "    </section>\n\n    <footer class=\"app-foot no-print\">")

footer = cut("    <footer class=\"app-foot no-print\">", "  <div id=\"print-sheet\"")
footer = rep(footer, "<strong>MG Assist v1.3</strong>", "<strong>ORL Assist v1.0</strong>")

NAV = r'''  <div id="print-sheet" aria-hidden="true"></div>

  <!-- NAVEGACIÓN INFERIOR (5 PESTAÑAS) -->
  <nav class="bottom-nav no-print">
    <svg class="nav-brand" aria-hidden="true"><use href="#i-brand"/></svg>
    <div class="bottom-nav-in">
      <button type="button" class="nav-btn active" data-tab="tab-calc"><span class="ico"><svg class="ic"><use href="#i-calc"/></svg></span><span>Inicio</span></button>
      <button type="button" class="nav-btn" data-tab="tab-urg"><span class="ico"><svg class="ic"><use href="#i-siren"/></svg><span class="nav-dot hidden" id="urg-nav-dot"></span></span><span>Urgencias</span></button>
      <button type="button" class="nav-btn" data-tab="tab-rx"><span class="ico"><svg class="ic"><use href="#i-pill"/></svg></span><span>Recetas</span></button>
      <button type="button" class="nav-btn" data-tab="tab-notas"><span class="ico"><svg class="ic"><use href="#i-file"/></svg></span><span>Notas</span></button>
      <button type="button" class="nav-btn" data-tab="tab-more"><span class="ico"><svg class="ic"><use href="#i-grid"/></svg></span><span>Más</span></button>
    </div>
  </nav>

'''

modals = cut("  <!-- MODAL FICHA DEL PACIENTE (Px) -->", "  <div class=\"toast\" id=\"toast\"")
modals = rep(modals, "Ajustes · MG Assist v1.3", "Ajustes · ORL Assist v1.0")
modals = rep(modals, "Autodiagnóstico determinístico (36 pruebas)", "Autodiagnóstico determinístico ({{N}} pruebas)")
modals = rep(modals, "Ejecutar pruebas (36)", "Ejecutar pruebas ({{N}})")
modals = rep(modals, "<!-- MODAL GLOSARIO MG -->", "<!-- MODAL GLOSARIO ORL -->")
modals = rep(modals, "Glosario MG (NOM-004 5.11)", "Glosario ORL (NOM-004 5.11)")
modals = rep(modals, "Llena automáticamente Calculadoras, Recetas y Notas.", "Llena automáticamente Calculadoras, Recetas y Notas (edad, peso, alergias).")

toast_to_script = cut("  <div class=\"toast\" id=\"toast\"", "      /* =======================================================\n         CONFIGURACIÓN BASE")



# =====================================================================================
# 7. JAVASCRIPT
# =====================================================================================
js_a = cut("      /* =======================================================\n         CONFIGURACIÓN BASE", "      /* ---------- Navegación, Saludo y Tema ---------- */")
js_a = rep(js_a, "CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → MG ASSIST)", "CONFIGURACIÓN BASE (NÚCLEO RESIDENT ASSIST → ORL ASSIST)")
js_a = rep(js_a, 'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.3", prefix: "ra_v1_" };',
           'const APP_META = { id: "orl-assist", name: "ORL Assist", specialty: "otorrinolaringologia", version: "1.0", prefix: "ra_v1_" };')
js_a = rep(js_a, 'const APP_KEY = "mg";', 'const APP_KEY = "orl";')

js_b = cut("      /* ---------- Navegación, Saludo y Tema ---------- */", "      /* =======================================================\n         16 ESCALAS CLÍNICAS")
js_b = rep(js_b, '" · Medicina General"', '" · ORL"')

renal_js = cut("      // 1. FUNCIÓN RENAL (Adulto CG/CKD-EPI + Pediatría Schwartz)", "      // 2. ANTROPOMETRÍA")
renal_js = rep(renal_js, "<strong>TFG &lt; 30 mL/min:</strong> Evitar metformina, nitrofurantoína, AINEs y DOACs sin ajuste; ajustar antibióticos renales.",
               "<strong>TFG &lt; 30 mL/min:</strong> Evitar AINEs; ajustar por TFG los antibióticos y antivirales (valaciclovir, cefuroxima, ampicilina-sulbactam).")
renal_js = rep(renal_js, "<strong>TFG 30–44 mL/min:</strong> Reducir metformina (máx. 1 g/día y no iniciar); evitar AINEs y nitrofurantoína.",
               "<strong>TFG 30–44 mL/min:</strong> Evitar AINEs; revisar el ajuste de dosis de valaciclovir y de los antibióticos.")

JS_C = r'''      /* =======================================================
         CALCULADORAS Y GUÍAS ORL (Centor/McIsaac, House-Brackmann, HINTS, epistaxis,
         absceso periamigdalino, hipoacusia súbita, audiometría) + FUENTES VISIBLES
      ======================================================= */
      const calcSummaries = {};

      /* Fuente visible de cada tema (una sola verdad: se pinta en todos los .fuente-orl). El texto clínico lo aprueba el médico. */
      const ORL_TOPICS = {
        hints: { titulo: "Vértigo agudo y HINTS", fuente: "Kattah et al., Stroke 2009 (HINTS); GRACE-3: mareo y vértigo en urgencias, Acad Emerg Med 2023; AAO-HNSF VPPB, actualización 2017. GPC CENETEC: POR PRECISAR." },
        epistaxis: { titulo: "Epistaxis", fuente: "AAO-HNSF Guía de práctica clínica: epistaxis, Tunkel et al., Otolaryngol Head Neck Surg 2020. GPC CENETEC: POR PRECISAR." },
        oma: { titulo: "Otitis media aguda", fuente: "AAP Diagnóstico y manejo de la otitis media aguda, Lieberthal et al., Pediatrics 2013 (niños de 6 meses a 12 años; el resto y la dosis de adulto: POR PRECISAR). GPC CENETEC Otitis media aguda: clave y año POR PRECISAR." },
        oea: { titulo: "Otitis externa aguda", fuente: "AAO-HNSF Otitis externa aguda, Rosenfeld et al., 2014 (actualización 2022: POR PRECISAR confirmar). GPC CENETEC: POR PRECISAR." },
        faringo: { titulo: "Faringoamigdalitis aguda", fuente: "IDSA Faringitis por estreptococo del grupo A, Shulman et al., Clin Infect Dis 2012; McIsaac et al., CMAJ 1998 (puntaje). GPC CENETEC Faringoamigdalitis aguda: clave y año POR PRECISAR." },
        apa: { titulo: "Absceso periamigdalino", fuente: "Sin guía de práctica específica: Galioto, Am Fam Physician 2017; Powell y Wilson, Clin Otolaryngol 2012 (revisiones). GPC CENETEC: POR PRECISAR." },
        rsa: { titulo: "Rinosinusitis aguda bacteriana", fuente: "AAO-HNSF Rinosinusitis del adulto (actualización), Rosenfeld et al., 2015; IDSA Rinosinusitis bacteriana aguda, Chow et al., Clin Infect Dis 2012; AAP Sinusitis pediátrica, Wald et al., Pediatrics 2013. GPC CENETEC: POR PRECISAR." },
        bell: { titulo: "Parálisis facial periférica (Bell)", fuente: "AAO-HNSF Parálisis de Bell, Baugh et al., Otolaryngol Head Neck Surg 2013 (verificar actualización vigente: POR PRECISAR); House y Brackmann, Otolaryngol Head Neck Surg 1985." },
        hsn: { titulo: "Hipoacusia súbita neurosensorial", fuente: "AAO-HNSF Hipoacusia súbita (actualización), Chandrasekhar et al., Otolaryngol Head Neck Surg 2019." },
        audio: { titulo: "Audiometría tonal", fuente: "OMS Informe mundial sobre la audición 2021 (grados de pérdida por el promedio de 500, 1000, 2000 y 4000 Hz del mejor oído)." }
      };
      function renderFuentes() {
        document.querySelectorAll(".fuente-orl").forEach((el) => {
          const t = ORL_TOPICS[el.dataset.topic];
          el.innerHTML = t ? "<strong>Fuente · " + escapeHtml(t.titulo) + ":</strong> " + escapeHtml(t.fuente) : "";
        });
      }

      const flagsOf = (sel) => { const o = {}; document.querySelectorAll(sel).forEach((e) => { o[e.dataset.flag] = e.checked; }); return o; };
      const plain = (h) => String(h).replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&le;/g, "≤").replace(/&ge;/g, "≥");

'''

JS_C2 = r'''
      // 2. CENTOR / McISAAC (puro + pantalla)
      function computeCentor(ageSel, nCriterios) {
        const pts = (Number(ageSel) || 0) + (Number(nCriterios) || 0);
        const nivel = pts >= 4 ? "alto" : pts >= 2 ? "intermedio" : "bajo";
        return { pts, nivel };
      }
      function calcCentor() {
        const items = Array.from(document.querySelectorAll(".cen-in:checked")).map((e) => e.value);
        const r = computeCentor($("cen-edad").value, items.length);
        let cls = "ok", rec = "Probabilidad baja: manejo sintomático; sin prueba ni antibiótico de rutina.";
        if (r.nivel === "alto") { cls = "danger"; rec = "Probabilidad alta: <strong>confirmar con prueba rápida de antígeno o cultivo antes de tratar</strong> (IDSA 2012). Si no hay prueba disponible, el tratamiento empírico lo decide el médico (POR PRECISAR)."; }
        else if (r.nivel === "intermedio") { cls = "warn"; rec = "Probabilidad intermedia: <strong>realizar prueba rápida de antígeno o cultivo</strong> y tratar solo si es positiva (IDSA 2012)."; }
        $("cen-badge").textContent = r.pts + " pts"; $("cen-badge").className = "badge " + cls;
        $("tile-centor-val").textContent = r.pts + " pts";
        $("cen-res").className = "alert " + cls;
        $("cen-res").innerHTML = "<strong>Centor/McIsaac: " + r.pts + " pts</strong><br>" + rec;
        calcSummaries.centor = "Escala Centor/McIsaac: " + r.pts + " pts" + (items.length ? " (" + items.join(", ") + ")" : "") + ". " + plain(rec);
      }

      // 3. HOUSE-BRACKMANN (puro + pantalla)
      const HB_ROMAN = ["", "I", "II", "III", "IV", "V", "VI"];
      const HB_DESC = ["", "Función facial normal.", "Disfunción leve: debilidad ligera solo a la inspección cercana; sincinesias mínimas.",
        "Disfunción moderada: diferencia evidente pero no desfigurante; cierre ocular completo con esfuerzo.",
        "Disfunción moderadamente severa: debilidad evidentemente desfigurante; cierre ocular incompleto; simetría y tono normales en reposo.",
        "Disfunción severa: movimiento apenas perceptible; asimetría en reposo.", "Parálisis total: sin movimiento."];
      function computeHB(frente, ojo, boca, reposoAsim) {
        const g0 = Math.max(Number(frente) || 1, Number(ojo) || 1, Number(boca) || 1);
        const grade = Math.min(6, reposoAsim ? Math.max(g0, 5) : g0);
        return { grade, roman: HB_ROMAN[grade], desc: HB_DESC[grade] };
      }
      /* Frente con movimiento normal y boca con debilidad: patrón central (respeta la frente), no Bell */
      function bellCentral(frente, boca) { return Number(frente) === 1 && Number(boca) >= 3; }
      function calcBell() {
        const fr = $("hbk-frente").value, oj = $("hbk-ojo").value, bo = $("hbk-boca").value, rp = $("hbk-reposo").checked;
        const r = computeHB(fr, oj, bo, rp);
        const cls = r.grade <= 2 ? "ok" : r.grade <= 4 ? "warn" : "danger";
        let msg = "<strong>House-Brackmann grado " + r.roman + ":</strong> " + r.desc;
        if (r.grade >= 4) msg += "<br><strong>Protección ocular:</strong> lubricante ocular de día, ungüento y oclusión por la noche (cierre incompleto).";
        if (r.grade >= 5) msg += "<br>Parálisis severa o completa: el electrodiagnóstico es una opción (AAO-HNSF 2013); pronóstico de recuperación menos favorable.";
        if (bellCentral(fr, bo)) msg += "<br><strong>Frente respetada con debilidad inferior:</strong> sospecha de lesión central (EVC); no es Bell típica. Descarta déficit neurológico.";
        $("hbk-badge").textContent = "Grado " + r.roman; $("hbk-badge").className = "badge " + cls;
        $("tile-bell-val").textContent = "HB " + r.roman;
        $("tile-bell-val").className = "tile-val" + (cls === "danger" ? " lvl-danger" : cls === "warn" ? " lvl-warn" : "");
        $("hbk-res").className = "alert " + (bellCentral(fr, bo) ? "danger" : cls); $("hbk-res").innerHTML = msg;
        calcSummaries.bell = "Parálisis facial, House-Brackmann grado " + r.roman + " (frente " + fr + ", ojo " + oj + ", boca " + bo + (rp ? ", asimetría en reposo" : "") + "). " + plain(r.desc) + (bellCentral(fr, bo) ? " Frente respetada: descartar causa central." : "");
      }

      // U1. HINTS (puro + pantalla)
      function computeHints(hi, nys, skew, hipo) {
        if (!hi || !nys || !skew) return { valid: false };
        if (nys === "ausente") return { valid: true, aplica: false, central: null, signos: [] };
        const signos = [];
        if (hi === "normal") signos.push("impulso cefálico normal");
        if (nys === "cambia") signos.push("nistagmo que cambia de dirección o vertical/torsional puro");
        if (skew === "si") signos.push("desviación vertical de refijación (skew)");
        if (hipo) signos.push("hipoacusia unilateral nueva (HINTS plus)");
        return { valid: true, aplica: true, central: signos.length > 0, signos };
      }
      function calcHints() {
        const r = computeHints($("hints-hi").value, $("hints-nys").value, $("hints-skew").value, $("hints-hipo").checked);
        let cls = "", badge = "--", msg = "";
        if (!r.valid) { msg = ""; }
        else if (!r.aplica) { cls = "warn"; badge = "No aplica"; msg = "<strong>Sin nistagmo espontáneo HINTS no es válido.</strong> Si el vértigo es episódico y posicional, usa Dix-Hallpike; si no, valoración neurológica completa."; }
        else if (r.central) { cls = "danger"; badge = "CENTRAL"; msg = "<strong>Hallazgo CENTRAL (" + escapeHtml(r.signos.join("; ")) + "):</strong> considerar EVC de fosa posterior. Neuroimagen urgente (RM con difusión; puede ser negativa en las primeras 24–48 h), valoración neurológica y referencia."; }
        else { cls = "ok"; badge = "Periférico"; msg = "<strong>Patrón periférico (impulso anormal, nistagmo unidireccional, sin skew):</strong> compatible con neuritis vestibular. Si hay factores de riesgo vascular o datos neurológicos, no excluye EVC: valorar imagen."; }
        $("hints-badge").textContent = badge; $("hints-badge").className = "badge" + (cls ? " " + cls : "");
        $("tile-hints-val").textContent = badge; $("tile-hints-val").className = "tile-val" + (cls === "danger" ? " lvl-danger" : cls === "warn" ? " lvl-warn" : "");
        $("hints-res").className = "alert" + (cls ? " " + cls : ""); $("hints-res").innerHTML = msg;
        calcSummaries.hints = r.valid ? "HINTS (vértigo agudo): " + badge + ". " + plain(msg) : "";
        updateUrgDot();
      }

      // U2. EPISTAXIS (puro + pantalla)
      function computeEpistaxis(f) {
        f = f || {};
        if (f.inestable || f.posterior) return { nivel: "danger", etiqueta: "Urgente", msg: "<strong>Epistaxis de alto riesgo (inestabilidad o sangrado posterior):</strong> acceso venoso, reposición según estado hemodinámico, Hb, grupo y TP/INR si hay anticoagulante, control de PA y <strong>valoración urgente por ORL</strong> para taponamiento posterior (balón) y ligadura o embolización si falla. Ingreso con monitoreo de SpO₂." };
        if (f.persiste || f.anticoag || f.trauma || f.tumor) return { nivel: "warn", etiqueta: "Escalar", msg: "<strong>Epistaxis persistente o con factor de riesgo:</strong> repetir compresión firme 15 min con vasoconstrictor tópico, localizar el sitio, cauterizar (un solo lado) o taponar (absorbible si hay anticoagulante o coagulopatía); reevaluar a las 72 h máximo si el tapón es no absorbible; valoración por ORL. Descartar tumor, HHT o fractura nasal según el dato." };
        return { nivel: "ok", etiqueta: "Anterior", msg: "<strong>Epistaxis anterior sin banderas rojas:</strong> sentado e inclinado al frente, compresión continua 15 min, vasoconstrictor tópico si persiste y cauterización o tapón anterior si hay sitio visible." };
      }
      function calcEpi() {
        const f = flagsOf(".epi-in");
        const r = computeEpistaxis(f);
        $("epi-badge").textContent = r.etiqueta; $("epi-badge").className = "badge " + r.nivel;
        $("tile-epi-val").textContent = r.etiqueta; $("tile-epi-val").className = "tile-val" + (r.nivel !== "ok" ? " lvl-" + r.nivel : "");
        $("epi-res").className = "alert " + r.nivel; $("epi-res").innerHTML = r.msg;
        const on = Array.from(document.querySelectorAll(".epi-in:checked")).map((e) => e.value);
        calcSummaries.epistaxis = "Epistaxis: " + r.etiqueta + (on.length ? " (" + on.join(", ") + ")" : "") + ". " + plain(r.msg);
        updateUrgDot();
      }

      // U3. ABSCESO PERIAMIGDALINO (puro + pantalla)
      function computeApa(f) {
        f = f || {};
        if (f.estridor || f.babeo || f.cuello) return { nivel: "danger", etiqueta: "ALARMA", msg: "<strong>Datos de alarma de vía aérea o extensión a espacios profundos:</strong> asegurar la vía aérea (personal y equipo para vía aérea difícil), acceso IV, <strong>TC de cuello con contraste</strong> si el paciente está estable para trasladarse, antibiótico IV y <strong>valoración urgente por ORL</strong>." };
        if (f.toxico || f.inmuno || f.trismus || f.voz || f.uvula) return { nivel: "warn", etiqueta: "Probable", msg: "<strong>Absceso periamigdalino probable o paciente de riesgo:</strong> confirmar (aspiración con aguja, ecografía intraoral o TC si hay duda), drenaje (aspiración o incisión y drenaje), antibiótico IV inicial, hidratación y analgesia. Valorar ingreso." };
        return { nivel: "ok", etiqueta: "Sin datos", msg: "Sin datos de alarma de absceso: valorar amigdalitis; reevaluar si aparecen trismus, desviación de la úvula o dolor unilateral progresivo." };
      }
      function calcApa() {
        const r = computeApa(flagsOf(".apa-in"));
        $("apa-badge").textContent = r.etiqueta; $("apa-badge").className = "badge " + r.nivel;
        $("tile-apa-val").textContent = r.etiqueta; $("tile-apa-val").className = "tile-val" + (r.nivel !== "ok" ? " lvl-" + r.nivel : "");
        $("apa-res").className = "alert " + r.nivel; $("apa-res").innerHTML = r.msg;
        const on = Array.from(document.querySelectorAll(".apa-in:checked")).map((e) => e.value);
        calcSummaries.apa = "Absceso periamigdalino: " + r.etiqueta + (on.length ? " (" + on.join(", ") + ")" : "") + ". " + plain(r.msg);
        updateUrgDot();
      }

      // U4. HIPOACUSIA SÚBITA (puro + pantalla)
      function computeHsn(f) {
        f = f || {};
        if (f.neuro) return { nivel: "danger", etiqueta: "Descartar EVC", msg: "<strong>Vértigo intenso o déficit neurológico:</strong> descartar EVC de fosa posterior (AICA) antes de tratar como hipoacusia súbita aislada: HINTS, neuroimagen y valoración urgente." };
        if (!f.ns) return { nivel: "warn", etiqueta: "Confirmar tipo", msg: "<strong>Confirma que la pérdida es neurosensorial</strong> (otoscopia, diapasones y audiometría) antes de indicar esteroide: la pérdida conductiva tiene otro manejo." };
        return { nivel: "ok", etiqueta: "Candidato", msg: "<strong>Hipoacusia súbita neurosensorial confirmada sin datos centrales:</strong> candidato a esteroide sistémico lo antes posible (primeras 2 semanas), audiometría de control y estudio retrococlear (RM o ABR)." };
      }
      function calcHsn() {
        const r = computeHsn(flagsOf(".hsn-in"));
        $("hsn-badge").textContent = r.etiqueta; $("hsn-badge").className = "badge " + r.nivel;
        $("tile-hsn-val").textContent = r.etiqueta; $("tile-hsn-val").className = "tile-val" + (r.nivel !== "ok" ? " lvl-" + r.nivel : "");
        $("hsn-res").className = "alert " + r.nivel; $("hsn-res").innerHTML = r.msg;
        calcSummaries.hsn = "Hipoacusia súbita: " + r.etiqueta + ". " + plain(r.msg);
        updateUrgDot();
      }

      // AUDIOMETRÍA (puro + pantalla)
      function computePta(v) {
        const a = (v || []).map(Number);
        if (a.length !== 4 || !a.every((x) => Number.isFinite(x))) return null;
        return a.reduce((s, x) => s + x, 0) / 4;
      }
      function whoGrade(p) {
        if (!Number.isFinite(p)) return "--";
        if (p < 20) return "Normal";
        if (p < 35) return "Leve";
        if (p < 50) return "Moderada";
        if (p < 65) return "Moderadamente severa";
        if (p < 80) return "Severa";
        if (p < 95) return "Profunda";
        return "Completa o sordera";
      }
      function calcAudio() {
        const g = (lado) => ["500", "1000", "2000", "4000"].map((f) => parseFloat($("aud-" + lado + "-" + f).value));
        const od = computePta(g("od")), oi = computePta(g("oi"));
        $("aud-od-pta").textContent = od === null ? "--" : od.toFixed(1); $("aud-od-grado").textContent = od === null ? "dB HL" : whoGrade(od);
        $("aud-oi-pta").textContent = oi === null ? "--" : oi.toFixed(1); $("aud-oi-grado").textContent = oi === null ? "dB HL" : whoGrade(oi);
        if (od === null && oi === null) { $("aud-res").className = "alert"; $("aud-res").innerHTML = ""; calcSummaries.audio = ""; return; }
        const mejor = Math.min(od === null ? Infinity : od, oi === null ? Infinity : oi);
        const peor = Math.max(od === null ? -Infinity : od, oi === null ? -Infinity : oi);
        const cls = mejor < 20 && peor < 35 ? "ok" : "warn";
        let msg = "<strong>Mejor oído: " + whoGrade(mejor) + " (" + mejor.toFixed(1) + " dB HL).</strong>";
        if (od !== null && oi !== null && mejor < 20 && peor >= 35) msg += " Pérdida unilateral (peor oído &ge; 35 dB con mejor oído normal).";
        msg += " Interpretación solo orientativa: correlaciona con otoscopia, diapasones y vía ósea.";
        $("aud-res").className = "alert " + cls; $("aud-res").innerHTML = msg;
        calcSummaries.audio = "Audiometría tonal (500–4000 Hz): OD " + (od === null ? "--" : od.toFixed(1) + " dB (" + whoGrade(od) + ")") + ", OI " + (oi === null ? "--" : oi.toFixed(1) + " dB (" + whoGrade(oi) + ")") + ". " + plain(msg);
      }

      function updateUrgDot() {
        const hasRed = document.querySelectorAll("#urg-subnav .tile-val.lvl-danger").length > 0;
        $("urg-nav-dot").classList.toggle("hidden", !hasRed);
      }

      // Bindings de las calculadoras
      ["ren-edad", "ren-peso", "ren-talla", "ren-cr", "ren-sexo"].forEach((id) => { $(id).addEventListener("input", calcRenal); $(id).addEventListener("change", calcRenal); });
      $("cen-edad").addEventListener("change", calcCentor);
      document.querySelectorAll(".cen-in").forEach((e) => e.addEventListener("change", calcCentor));
      ["hbk-frente", "hbk-ojo", "hbk-boca", "hbk-reposo"].forEach((id) => $(id).addEventListener("change", calcBell));
      ["hints-hi", "hints-nys", "hints-skew", "hints-hipo"].forEach((id) => $(id).addEventListener("change", calcHints));
      document.querySelectorAll(".epi-in").forEach((e) => e.addEventListener("change", calcEpi));
      document.querySelectorAll(".apa-in").forEach((e) => e.addEventListener("change", calcApa));
      document.querySelectorAll(".hsn-in").forEach((e) => e.addEventListener("change", calcHsn));
      document.querySelectorAll(".aud-in").forEach((e) => e.addEventListener("input", calcAudio));

      // Botones "Copiar a Nota" y cruces
      const noteMap = {
        "btn-ren-note": "renal", "btn-cen-note": "centor", "btn-hbk-note": "bell", "btn-hints-note": "hints",
        "btn-epi-note": "epistaxis", "btn-apa-note": "apa", "btn-hsn-note": "hsn", "btn-aud-note": "audio"
      };
      Object.entries(noteMap).forEach(([btnId, key]) => {
        $(btnId).addEventListener("click", () => {
          if (!calcSummaries[key]) { showToast("Captura primero los datos."); return; }
          appendToNota(calcSummaries[key]);
        });
      });
      $("btn-calc-all-note").addEventListener("click", () => {
        const act = document.querySelector("#tab-calc .calc-panel.active");
        const key = act ? act.id.replace("calc-", "") : "";
        if (calcSummaries[key]) appendToNota(calcSummaries[key]);
        else showToast("Captura datos en la calculadora abierta.");
      });
      $("btn-urg-note").addEventListener("click", () => {
        const act = document.querySelector("#tab-urg .calc-panel.active");
        const key = act ? act.id.replace("calc-", "") : "";
        if (calcSummaries[key]) appendToNota(calcSummaries[key]);
        else showToast("Captura datos en la guía abierta.");
      });
      $("btn-cen-rx").addEventListener("click", () => { selectProtocol("faringo"); switchTab("tab-rx"); });
      $("btn-bell-rx").addEventListener("click", () => { selectProtocol("bell"); switchTab("tab-rx"); });
      $("btn-hsn-rx").addEventListener("click", () => { selectProtocol("hsn"); switchTab("tab-rx"); });
      $("btn-ren-apply").addEventListener("click", () => {
        if (!renalState.valid) { showToast("Captura datos válidos de Función Renal."); return; }
        $("rx-edad").value = Math.round(renalState.age);
        if (renalState.weight) $("rx-peso").value = renalState.weight;
        $("rx-tfg").value = Math.round(renalState.crcl);
        renderProtocol(); switchTab("tab-rx");
        showToast("Datos renales aplicados a Recetas.");
      });

'''


# ---- Recetas, protocolos ORL y Art. 29-30 RIS ----
JS_D1 = r'''      /* =======================================================
         RECETAS, PROTOCOLOS ORL & ART. 29-30 RIS
         (dosis con máximo y ajuste pediátrico/renal; lo no verificado va como POR PRECISAR)
      ======================================================= */
      const ORL_DRUGS = {
        paracetamol: { gen: "Paracetamol", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 4000 },
        paracetamol_ped: { gen: "Paracetamol", pres: "solución oral 100 mg/mL o suspensión 3.2 g/100 mL", mg: null, uni: "toma", uniPl: "tomas", via: "oral", ped: true, maxTxt: "máx. 75 mg/kg/día, sin pasar de 4,000 mg/día" },
        ibuprofeno: { gen: "Ibuprofeno", pres: "tabletas de 400 mg", mg: 400, uni: "tableta", via: "oral", max: 2400, aine: true, pregAvoid: true },
        amoxicilina: { gen: "Amoxicilina", pres: "cápsulas de 500 mg", mg: 500, uni: "cápsula", via: "oral", max: 3000, bl: true },
        amoxicilina_susp: { gen: "Amoxicilina", pres: "suspensión 250 mg/5 mL", mg: null, uni: "mL", uniPl: "mL", via: "oral", bl: true, maxTxt: "hasta 90 mg/kg/día; tope 3,000 mg/día" },
        amoxiclav: { gen: "Amoxicilina con ácido clavulánico", pres: "tabletas de 875 mg/125 mg", mg: 875, uni: "tableta", via: "oral", max: 1750, bl: true },
        amoxiclav_susp: { gen: "Amoxicilina con ácido clavulánico", pres: "suspensión 400 mg/57 mg por 5 mL", mg: null, uni: "mL", uniPl: "mL", via: "oral", bl: true, maxTxt: "45 mg/kg/día de amoxicilina (hasta 90 mg/kg/día con factores de riesgo); tope 1,750 mg/día de amoxicilina" },
        cefuroxima: { gen: "Cefuroxima axetilo", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 1000, bl: true, ajusteTfg: 30, ajusteTxt: "cefuroxima con TFG < 30 mL/min: espaciar la dosis (10–29 mL/min c/24 h; < 10 mL/min c/48 h; ficha técnica, POR PRECISAR confirmar)." },
        cefalexina: { gen: "Cefalexina", pres: "cápsulas de 500 mg", mg: 500, uni: "cápsula", via: "oral", max: 4000, bl: true },
        clindamicina: { gen: "Clindamicina", pres: "cápsulas de 300 mg", mg: 300, uni: "cápsula", via: "oral", max: 1800 },
        azitromicina: { gen: "Azitromicina", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 500 },
        doxiciclina: { gen: "Doxiciclina", pres: "cápsulas de 100 mg", mg: 100, uni: "cápsula", via: "oral", max: 200, pregAvoid: true, minEdad: 8 },
        penicilina_benz: { gen: "Bencilpenicilina benzatínica", pres: "frasco ámpula de 1,200,000 UI", mg: null, uni: "frasco ámpula", uniPl: "frascos ámpula", via: "intramuscular profunda", verbo: "Aplicar", unica: true, bl: true, maxTxt: "dosis única: 1,200,000 UI (≥ 27 kg) o 600,000 UI (< 27 kg)" },
        prednisona: { gen: "Prednisona", pres: "tabletas de 5 mg", mg: 5, uni: "tableta", via: "oral", max: 60 },
        valaciclovir: { gen: "Valaciclovir", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 3000, ajusteTfg: 50, ajusteTxt: "valaciclovir con TFG < 50 mL/min: reducir la dosis o espaciarla (30–49 mL/min 1 g c/12 h; 10–29 mL/min 1 g c/24 h; < 10 mL/min 500 mg c/24 h; ficha técnica de herpes zóster, POR PRECISAR confirmar para parálisis facial)." },
        ciprodex: { gen: "Ciprofloxacino 0.3 % con dexametasona 0.1 %", pres: "solución ótica, frasco gotero", mg: null, uni: "gota", uniPl: "gotas", via: "ótica", maxTpd: 2, maxTxt: "máx. 2 aplicaciones al día; 7 días", surtir: "1 frasco gotero" },
        mometasona: { gen: "Mometasona nasal", pres: "aerosol nasal 50 mcg/disparo", mg: null, uni: "disparo", uniPl: "disparos", via: "nasal", maxUniDia: 4, maxTxt: "≥ 12 años máx. 200 mcg/día (4 disparos); 2–11 años máx. 100 mcg/día (2 disparos)", surtir: "1 frasco nebulizador" }
      };

      const RX_PROTOS = ["oma", "oea", "faringo", "rsa", "bell", "hsn"];
      let activeProto = "oma";
      const rxState = { items: [], diag: "", indic: "", edited: false, blocked: false };

      function pediDose(peso, mgKg, maxAdulto) {
        return Math.min(Math.round(peso * mgKg), maxAdulto);
      }
      const roundHalf = (x) => Math.round(x * 2) / 2;

      /* Puras: decisiones de la guía */
      // AAP 2013: ¿antibiótico inmediato o se puede observar?
      function omaAntibiotico(edadAnios, grave, otorrea, bilateral) {
        const m = (Number(edadAnios) || 0) * 12;
        if (m < 6) return "tratar";
        if (grave || otorrea) return "tratar";
        if (m < 24 && bilateral) return "tratar";
        return "opcion";
      }
      // AAP 2013: 10 días en < 2 años o gravedad; 7 días en 2–5 años; 5–7 días en ≥ 6 años (se usa 7)
      function omaDias(edadAnios, grave) { return (Number(edadAnios) < 2 || grave) ? 10 : 7; }
      // IDSA/AAO-HNSF: probable bacteriana si persiste ≥ 10 días, inicio grave o doble empeoramiento
      function rsaBacteriana(c1, c2, c3) { return !!(c1 || c2 || c3); }
      // AAO-HNSF 2019: prednisona 1 mg/kg/día, máx. 60 mg/día (en tabletas de 5 mg)
      function hsnDosis(peso) {
        if (!Number.isFinite(peso) || peso <= 0) return 50;
        return Math.min(60, Math.max(5, Math.round(peso / 5) * 5));
      }

      function getRxCtx() {
        return {
          peso: parseFloat($("rx-peso").value),
          edad: parseFloat($("rx-edad").value),
          tfg: parseFloat($("rx-tfg").value),
          alergiaBL: $("rx-alergia").checked,
          embarazo: $("rx-embarazo").checked,
          gastritis: $("rx-gastritis").checked,
          hepato: $("rx-hepato").checked,
          omaGrave: $("rx-oma-grave").checked, omaOtorrea: $("rx-oma-otorrea").checked, omaBilat: $("rx-oma-bilat").checked, omaAbx: $("rx-oma-abx").checked,
          oeaExt: $("rx-oea-ext").checked,
          farPos: $("rx-far-pos").checked,
          rsa1: $("rx-rsa-c1").checked, rsa2: $("rx-rsa-c2").checked, rsa3: $("rx-rsa-c3").checked,
          bell72: $("rx-bell-72").checked, bellAntiv: $("rx-bell-antiv").checked, bellRoja: $("rx-bell-roja").checked,
          hsnNs: $("rx-hsn-ns").checked, hsnRoja: $("rx-hsn-roja").checked
        };
      }

      function buildProtocolData(proto, c) {
        const isPed = Number.isFinite(c.edad) && c.edad > 0 && c.edad < 18;
        const pesoOk = Number.isFinite(c.peso) && c.peso > 0;
        const tfg = Number.isFinite(c.tfg) ? c.tfg : 90;
        const noAine = tfg < 60 || c.embarazo || c.gastritis;
        const paraMax = c.hepato || (pesoOk && c.peso < 50) ? 1 : 2;
        const it = (key, cant, freq, dias, nota = "") => ({ key, cant, freq, dias, nota });
        const T = ORL_TOPICS[proto];
        const d = { title: T.titulo, diag: T.titulo, fuente: T.fuente, topic: proto, guide: "", items: [], indic: "" };
        const stop = (msg) => { d.blocked = true; d.items = []; d.guide = msg; return d; };
        if (isPed && !pesoOk && proto !== "bell" && proto !== "hsn") return stop("⛔ Captura el peso (kg) del paciente pediátrico para calcular la dosis por kg.");
        const analg = (dias) => {
          if (isPed && !pesoOk) return [];
          if (isPed) return [it("paracetamol_ped", 1, 8, dias || 3, "dosis " + pediDose(c.peso, 15, 500) + " mg por toma si hay dolor o fiebre")];
          const out = [it("paracetamol", paraMax, 8, dias || 5, "si hay dolor o fiebre")];
          if (!noAine) out.push(it("ibuprofeno", 1, 8, 3, "con alimentos"));
          return out;
        };

        if (proto === "oma") {
          d.diag = "Otitis media aguda";
          const edadA = Number.isFinite(c.edad) ? c.edad : 30;
          const decision = omaAntibiotico(edadA, c.omaGrave, c.omaOtorrea, c.omaBilat);
          const tratar = decision === "tratar" || !!c.omaAbx;
          const dias = omaDias(edadA, c.omaGrave);
          let g = "PROTOCOLO: OTITIS MEDIA AGUDA (OMA)\n";
          g += "• Diagnóstico: inicio agudo, efusión del oído medio y signos de inflamación (abombamiento de la membrana timpánica, eritema marcado u otorrea) con otalgia.\n";
          g += "• Analgesia desde la primera consulta: paracetamol (máx. 4,000 mg/día; pediátrico 15 mg/kg/dosis, máx. 75 mg/kg/día) o ibuprofeno (máx. 2,400 mg/día) si no hay contraindicación.\n";
          g += decision === "tratar"
            ? "• Decisión: INICIAR ANTIBIÓTICO (menor de 6 meses, gravedad, otorrea, o bilateral en menor de 24 meses).\n"
            : "• Decisión: sin criterio de tratamiento inmediato. Opción de observación 48–72 h con analgesia y seguimiento asegurado, o antibiótico por decisión compartida (casilla del protocolo).\n";
          if (edadA < 0.5) g += "• Menor de 6 meses: valoración por pediatría u ORL; esquema POR PRECISAR.\n";
          if (tratar) {
            g += "• Duración (AAP 2013): 10 días en menor de 2 años o con gravedad; 7 días en 2–5 años; 5–7 días en mayores de 6 años con enfermedad leve o moderada (se usa " + dias + ").\n";
            if (c.alergiaBL) {
              g += "• ALERGIA a betalactámicos: no se prescribe antibiótico automáticamente. Sin reacción tipo I: cefuroxima 30 mg/kg/día VO c/12 h (máx. 1,000 mg/día; adulto 500 mg c/12 h). Reacción tipo I: POR PRECISAR (clindamicina u otra alternativa); considerar referencia. Agrega el fármaco elegido desde el catálogo.\n";
            } else if (isPed) {
              const dose = pediDose(c.peso, 45, 1500);
              g += "• Amoxicilina 80–90 mg/kg/día VO c/12 h por " + dias + " días: " + dose + " mg por toma (90 mg/kg/día; tope 3,000 mg/día) = " + roundHalf(dose / 50) + " mL de suspensión 250 mg/5 mL.\n";
              d.items.push(it("amoxicilina_susp", roundHalf(dose / 50), 12, dias, "= " + dose + " mg por toma (90 mg/kg/día)"));
            } else {
              g += "• Adulto: amoxicilina 500 mg VO c/8 h por " + dias + " días (máx. 3,000 mg/día). Dosis de adulto extrapolada de la guía pediátrica: POR PRECISAR.\n";
              d.items.push(it("amoxicilina", 1, 8, dias));
            }
            g += "• Si no mejora en 48–72 h: amoxicilina-clavulanato (pediátrico 90 mg/kg/día de amoxicilina c/12 h; máx. 1,750 mg/día de amoxicilina en adulto) o ceftriaxona 50 mg/kg IM/IV c/24 h por 1–3 días (máximo por dosis: POR PRECISAR).\n";
          }
          d.guide = g;
          d.items = d.items.concat(analg(isPed ? 3 : 5));
          d.indic = "No introducir cotonetes ni gotas no indicadas en el oído; mantener el oído seco si hay otorrea.\nAcudir a Urgencias si: dolor, enrojecimiento o inflamación detrás de la oreja, parálisis facial, vértigo, fiebre alta persistente más de 48–72 h, rigidez de cuello o decaimiento.";
          return d;
        }

        if (proto === "oea") {
          d.diag = "Otitis externa aguda";
          let g = "PROTOCOLO: OTITIS EXTERNA AGUDA (OEA)\n";
          g += "• Diagnóstico: inicio rápido (menos de 48 h), otalgia, dolor al tocar el trago o jalar el pabellón, edema o eritema del conducto, con o sin otorrea.\n";
          g += "• Limpieza o aspiración del conducto si hay detritus; mecha (wick) si el conducto está muy edematoso.\n";
          g += "• Tratamiento inicial: gotas tópicas, NO antibiótico sistémico (AAO-HNSF).\n";
          g += "• Si la membrana timpánica está perforada o no se ve: solo gotas no ototóxicas (quinolona); evitar neomicina y preparados con alcohol o ácido.\n";
          if (Number.isFinite(c.edad) && c.edad < 0.5) {
            g += "• Menor de 6 meses: esquema POR PRECISAR (no se prescribe gota automáticamente).\n";
          } else {
            g += "• Ciprofloxacino 0.3 % con dexametasona 0.1 % ótico: 4 gotas c/12 h por 7 días (adultos y niños desde 6 meses; máx. 2 aplicaciones al día). Sin ajuste renal ni por peso.\n";
            d.items.push(it("ciprodex", 4, 12, 7, "en el oído afectado; permanecer de lado 3–5 min; mantener el oído seco"));
          }
          if (c.oeaExt) g += "• Extensión fuera del conducto, diabetes o inmunocompromiso: antibiótico sistémico con cobertura de Pseudomonas y S. aureus y referencia a ORL (descartar otitis externa maligna si hay dolor desproporcionado o neuropatía craneal). Elección y dosis: POR PRECISAR.\n";
          g += "• Alternativa tópica (ofloxacino ótico u otras): esquema POR PRECISAR.\n";
          d.guide = g;
          d.items = d.items.concat(analg(5));
          d.indic = "Mantener el oído seco (no nadar; protegerlo al bañarse). No usar cotonetes.\nAcudir a Urgencias si: dolor intenso que empeora, fiebre, hinchazón alrededor de la oreja, parálisis facial o sin mejoría en 48–72 h.";
          return d;
        }

        if (proto === "faringo") {
          d.diag = c.farPos ? "Faringoamigdalitis aguda por estreptococo del grupo A" : "Faringoamigdalitis aguda";
          let g = "PROTOCOLO: FARINGOAMIGDALITIS AGUDA\n";
          g += "• Tratar con antibiótico solo si hay confirmación (prueba rápida de antígeno o cultivo). Sin confirmación: manejo sintomático (IDSA 2012).\n";
          if (!c.farPos) {
            g += "• Sin confirmación: no antibiótico. Marca «prueba positiva» si se confirma el estreptococo del grupo A.\n";
          } else if (isPed) {
            if (c.alergiaBL) {
              g += "• Alergia a betalactámicos: clindamicina 7 mg/kg/dosis c/8 h (" + pediDose(c.peso, 7, 300) + " mg por dosis; máx. 300 mg/dosis) por 10 días, o azitromicina 12 mg/kg c/24 h (" + pediDose(c.peso, 12, 500) + " mg; máx. 500 mg/día) por 5 días. Agrégalas desde el catálogo (presentación pediátrica a elección).\n";
            } else {
              const amoxD = pediDose(c.peso, 50, 1000);
              g += "• Primera línea: amoxicilina 50 mg/kg c/24 h (" + amoxD + " mg; máx. 1,000 mg/día) por 10 días = " + roundHalf(amoxD / 50) + " mL de suspensión 250 mg/5 mL.\n";
              g += "• Alternativa: bencilpenicilina benzatínica IM en dosis única: 600,000 UI (menos de 27 kg) o 1,200,000 UI (27 kg o más).\n";
              d.items.push(it("amoxicilina_susp", roundHalf(amoxD / 50), 24, 10, "= " + amoxD + " mg c/24 h (50 mg/kg/día; máx. 1,000 mg)"));
            }
          } else if (c.alergiaBL) {
            g += "• Alergia a betalactámicos: clindamicina 300 mg VO c/8 h por 10 días (máx. 1,800 mg/día). Si no fue reacción tipo I: cefalexina 500 mg VO c/12 h por 10 días (máx. 4,000 mg/día). Azitromicina es alternativa: esquema de adulto POR PRECISAR.\n";
            d.items.push(it("clindamicina", 1, 8, 10));
          } else {
            g += "• Primera línea: amoxicilina 500 mg VO c/12 h por 10 días (máx. 3,000 mg/día; también 1,000 mg c/24 h) o bencilpenicilina benzatínica 1,200,000 UI IM en dosis única.\n";
            d.items.push(it("amoxicilina", 1, 12, 10));
          }
          g += "• Analgesia: paracetamol o ibuprofeno según edad y función renal (máximos en el catálogo). Esteroide: no de rutina.\n";
          d.guide = g;
          d.items = d.items.concat(analg(5));
          d.indic = "Hidratación abundante, gárgaras tibias; completar el esquema antibiótico si se indicó.\nAcudir a Urgencias si: dificultad para respirar o tragar saliva, babeo, trismo, voz «de papa caliente», dolor unilateral intenso o fiebre persistente más de 72 h.";
          return d;
        }

        if (proto === "rsa") {
          const bact = rsaBacteriana(c.rsa1, c.rsa2, c.rsa3);
          d.diag = bact ? "Rinosinusitis aguda bacteriana" : "Rinosinusitis aguda";
          let g = "PROTOCOLO: RINOSINUSITIS AGUDA\n";
          g += "• Definición: secreción nasal purulenta y obstrucción nasal o dolor, presión o plenitud facial, por menos de 4 semanas.\n";
          g += "• Probable bacteriana (cualquiera): persistencia ≥ 10 días sin mejoría, inicio grave (fiebre ≥ 39 °C y secreción purulenta ≥ 3–4 días seguidos) o doble empeoramiento.\n";
          g += "• Alivio sintomático: lavados nasales con solución salina; esteroide intranasal opcional (mometasona 50 mcg/disparo: ≥ 12 años 2 disparos por narina c/24 h = 200 mcg/día, máx. 200 mcg/día; 2–11 años 1 disparo por narina c/24 h = 100 mcg/día; duración POR PRECISAR).\n";
          if (!bact) {
            g += "• No cumple criterios bacterianos: tratamiento sintomático y vigilancia, sin antibiótico (la observación inicial es una opción; AAO-HNSF 2015).\n";
          } else if (isPed) {
            if (c.alergiaBL) {
              g += "• Alergia a betalactámicos en niños: POR PRECISAR (cefalosporina oral si no fue reacción tipo I); no se prescribe automáticamente.\n";
            } else {
              const dose = pediDose(c.peso, 22.5, 875);
              g += "• Amoxicilina-clavulanato 45 mg/kg/día de amoxicilina VO c/12 h por 10–14 días: " + dose + " mg de amoxicilina por toma (tope 875 mg por toma) = " + roundHalf(dose / 80) + " mL de suspensión 400/57 mg por 5 mL. Dosis alta (80–90 mg/kg/día) si guardería, menor de 2 años o antibiótico reciente.\n";
              d.items.push(it("amoxiclav_susp", roundHalf(dose / 80), 12, 10, "= " + dose + " mg de amoxicilina por toma (45 mg/kg/día)"));
            }
          } else if (c.alergiaBL) {
            if (c.embarazo) g += "• Alergia a betalactámicos y embarazo: esquema POR PRECISAR; referir.\n";
            else { g += "• Alergia a betalactámicos: doxiciclina 100 mg VO c/12 h por 7 días (máx. 200 mg/día; no en embarazo ni en menores de 8 años).\n"; d.items.push(it("doxiciclina", 1, 12, 7)); }
          } else {
            g += "• Primera línea: amoxicilina-clavulanato 875/125 mg VO c/12 h por 5–10 días según la guía (máx. 1,750 mg/día de amoxicilina; se usa 7 días; con alimentos). Amoxicilina sola es alternativa (AAO-HNSF 2015).\n";
            d.items.push(it("amoxiclav", 1, 12, 7, "con alimentos"));
          }
          d.guide = g;
          d.items = d.items.concat(analg(5));
          d.indic = "Lavados nasales con solución salina; hidratación.\nAcudir a Urgencias si: hinchazón o enrojecimiento alrededor del ojo, visión doble o pérdida de visión, ojo saltado, cefalea intensa, rigidez de cuello, confusión o hinchazón de la frente.";
          return d;
        }

        if (proto === "bell") {
          d.diag = "Parálisis facial periférica (Bell)";
          if (c.bellRoja) return stop("⛔ No es una parálisis de Bell típica (frente respetada, déficit neurológico, vesículas, otorrea o trauma): descartar EVC, síndrome de Ramsay Hunt, otitis media/colesteatoma o fractura. Referir antes de indicar esteroide.");
          let g = "PROTOCOLO: PARÁLISIS DE BELL\n";
          g += "• Diagnóstico de exclusión: debilidad facial unilateral aguda que afecta también la frente. Califica con House-Brackmann.\n";
          if (isPed && c.edad < 16) {
            g += "• Menor de 16 años: la evidencia del esteroide es insuficiente en la guía; decisión individual con pediatría u ORL (dosis POR PRECISAR). Protección ocular y seguimiento.\n";
          } else if (c.bell72) {
            g += "• Esteroide oral dentro de las primeras 72 h: prednisona 50 mg VO c/24 h por 10 días (máx. 60 mg/día), sin reducción gradual, por la mañana con alimentos. Sin ajuste renal. Vigilar glucosa en diabetes y valorar riesgo GI.\n";
            d.items.push(it("prednisona", 10, 24, 10, "50 mg en una toma por la mañana, con alimentos"));
            if (c.bellAntiv) {
              g += "• Antiviral opcional junto con el esteroide (nunca solo): valaciclovir 1,000 mg VO c/8 h por 7 días (máx. 3,000 mg/día). Ajuste por TFG: 30–49 mL/min 1 g c/12 h; 10–29 mL/min 1 g c/24 h; menos de 10 mL/min 500 mg c/24 h (ficha técnica; POR PRECISAR confirmar para parálisis facial).\n";
              d.items.push(it("valaciclovir", 2, 8, 7, "1,000 mg por toma"));
            }
          } else {
            g += "• Fuera de las 72 h: el beneficio del esteroide no está establecido; individualizar (POR PRECISAR).\n";
          }
          if (c.embarazo) g += "• Embarazo: individualizar esteroide y antiviral con obstetricia (POR PRECISAR).\n";
          g += "• Protección ocular (obligatoria si el cierre es incompleto): lubricante ocular de día y ungüento con oclusión por la noche.\n";
          g += "• Electrodiagnóstico: opción en parálisis completa. Referir a ORL/neurología si hay progresión, otros pares craneales, parálisis recurrente o sin recuperación a los 3 meses.\n";
          d.guide = g;
          d.items = d.items.concat(analg(3));
          d.indic = "Cuidado del ojo: gotas lubricantes durante el día, ungüento y oclusión nocturna; lentes protectores.\nAcudir a Urgencias si: debilidad en brazo o pierna, dificultad para hablar, dolor de cabeza intenso, vesículas en el oído, ojo que no cierra con dolor o visión borrosa.";
          return d;
        }

        // hsn
        d.diag = "Hipoacusia súbita neurosensorial";
        if (isPed) return stop("⛔ Protocolo solo para adultos (≥ 18 años); en pediatría: POR PRECISAR. Referir a ORL.");
        if (c.hsnRoja) return stop("⛔ Vértigo intenso o déficit neurológico: descartar EVC de fosa posterior (AICA) con HINTS y neuroimagen antes de tratar como hipoacusia súbita aislada.");
        if (!c.hsnNs) return stop("⛔ Confirma que la pérdida es neurosensorial (otoscopia, diapasones o audiometría) antes de indicar esteroide.");
        const dosis = hsnDosis(c.peso);
        let g = "PROTOCOLO: HIPOACUSIA SÚBITA NEUROSENSORIAL\n";
        g += "• Pérdida neurosensorial ≥ 30 dB en al menos 3 frecuencias contiguas, instalada en 72 h o menos. Es una urgencia otológica.\n";
        g += "• Esteroide sistémico lo antes posible (primeras 2 semanas): prednisona 1 mg/kg/día VO en una toma, máx. 60 mg/día, por 7–14 días (se usa 10) = " + dosis + " mg/día" + (pesoOk ? "" : " (captura el peso para ajustar a 1 mg/kg; máx. 60 mg)") + ". Sin ajuste renal. Precaución en diabetes (vigilar glucosa), HTA no controlada, úlcera y trastornos psiquiátricos.\n";
        g += "• Esteroide intratimpánico (dexametasona): rescate a las 2–6 semanas o inicial combinado; a cargo de ORL (dosis POR PRECISAR).\n";
        g += "• RM con gadolinio o ABR para descartar lesión retrococlear; audiometría de control. No se recomiendan TC de rutina, antivirales, trombolíticos, vasodilatadores, vasoactivos ni antioxidantes.\n";
        d.guide = g;
        d.items = [it("prednisona", dosis / 5, 24, 10, "dosis de " + dosis + " mg una vez al día por la mañana, con alimentos; 7–14 días")];
        d.indic = "Tomar la prednisona por la mañana con alimentos; controlar la glucosa si eres diabético.\nAcudir a Urgencias si: vértigo intenso, debilidad o adormecimiento de la cara o extremidades, dificultad para hablar, visión doble o dolor de cabeza súbito intenso.";
        return d;
      }

      function formatRxItem(item) {
        const d = ORL_DRUGS[item.key];
        if (!d) return { title: "", line: "", total: "", controlado: "", max: "" };
        const tpd = 24 / Number(item.freq || 8);
        const cant = Number(item.cant || 1), dias = Number(item.dias || 1);
        const tot = Math.ceil(cant * tpd * dias);
        const uniPl = d.uniPl || d.uni + "s";
        const uni = cant === 1 ? d.uni : uniPl;
        const uniTot = tot === 1 ? d.uni : uniPl;
        const dosisMg = d.mg ? " (" + (d.mg * cant) + " mg)" : "";
        const verbo = d.verbo || "Tomar";
        const line = d.unica
          ? verbo + " " + cant + " " + uni + dosisMg + " por vía " + d.via + " en dosis única" + (item.nota ? ", " + item.nota : "") + "."
          : verbo + " " + cant + " " + uni + dosisMg + " por vía " + d.via + " cada " + item.freq + " horas durante " + dias + (dias === 1 ? " día" : " días") + (item.nota ? ", " + item.nota : "") + ".";
        const total = d.surtir ? "Surtir: " + d.surtir + "." : "Surtir: " + tot + (d.controlado ? " (" + numeroEnLetras(tot) + ")" : "") + " " + uniTot + ".";
        const max = d.max ? d.max + " mg/día" : (d.maxTxt || "").replace(/^máx\. /, "");
        return { title: d.gen.toUpperCase() + " — " + d.pres, line, total, max, controlado: d.controlado || "", gen: d.gen, dailyMg: d.mg ? d.mg * cant * tpd : 0 };
      }

      function validateReceta(items, ctx) {
        const warns = [];
        let aines = 0;
        items.forEach((it) => {
          const d = ORL_DRUGS[it.key]; if (!d) return;
          const fx = formatRxItem(it);
          const tpd = 24 / Number(it.freq || 8), cant = Number(it.cant || 1);
          const max = (it.key === "paracetamol" && (ctx.hepato || (Number.isFinite(ctx.peso) && ctx.peso < 50))) ? 2000 : d.max;
          if (max && fx.dailyMg > max) warns.push("⛔ Dosis diaria de " + d.gen + " (" + fx.dailyMg + " mg/d) excede el máximo (" + max + " mg/d).");
          if (d.maxTpd && tpd > d.maxTpd + 1e-9) warns.push("⛔ " + d.gen + ": máximo " + d.maxTpd + " aplicaciones al día.");
          if (d.maxUniDia && cant * tpd > d.maxUniDia + 1e-9) warns.push("⛔ " + d.gen + ": máximo " + d.maxUniDia + " " + (d.uniPl || d.uni) + " al día.");
          if (d.aine) { aines++; if (Number.isFinite(ctx.tfg) && ctx.tfg < 60) warns.push("⚠️ " + d.gen + " (AINE) con TFG < 60 mL/min: riesgo renal."); }
          if (d.bl && ctx.alergiaBL) warns.push("⛔ ALERGIA: " + d.gen + " es betalactámico y el paciente tiene alergia registrada.");
          if (d.pregAvoid && ctx.embarazo) warns.push("⛔ EMBARAZO: evitar " + d.gen + " en embarazo/lactancia.");
          if (d.minEdad && Number.isFinite(ctx.edad) && ctx.edad < d.minEdad) warns.push("⛔ EDAD: evitar " + d.gen + " en menores de " + d.minEdad + " años.");
          if (d.minTfg && Number.isFinite(ctx.tfg) && ctx.tfg < d.minTfg) warns.push("⛔ RENAL: " + d.gen + " contraindicado con TFG < " + d.minTfg + " mL/min.");
          if (d.ajusteTfg && Number.isFinite(ctx.tfg) && ctx.tfg < d.ajusteTfg) warns.push("⚠️ AJUSTE RENAL: " + d.ajusteTxt);
        });
        if (aines > 1) warns.push("⚠️ Duplicidad terapéutica: hay más de un AINE en la receta.");
        return warns;
      }

'''

JS_D2 = r'''      function renderProtocol() {
        const ctx = getRxCtx();
        const data = buildProtocolData(activeProto, ctx);
        $("rx-active-title").textContent = data.title;
        RX_PROTOS.forEach((p) => $("rx-extra-" + p).classList.toggle("hidden", activeProto !== p));
        $("rx-output").textContent = data.guide;
        $("rx-alerts").innerHTML = data.blocked ? '<div class="alert danger">' + escapeHtml(data.guide) + "</div>" : "";
        $("rx-fuente").dataset.topic = activeProto; renderFuentes();
        const sumParts = [];
        if (Number.isFinite(ctx.peso)) sumParts.push(ctx.peso + " kg");
        if (Number.isFinite(ctx.edad)) sumParts.push(ctx.edad + " a");
        if (Number.isFinite(ctx.tfg)) sumParts.push("TFG " + ctx.tfg);
        if (ctx.embarazo) sumParts.push("Embarazo");
        if (ctx.alergiaBL) sumParts.push("Alergia BL");
        $("rx-patient-summary").textContent = sumParts.length ? sumParts.join(" · ") : "Captura peso, edad y TFG";

        rxState.blocked = !!data.blocked;
        if (!rxState.edited) {
          rxState.items = data.items.map((x) => ({ ...x }));
          rxState.diag = (getActiveFicha()?.dx) || data.diag;
          rxState.indic = data.indic;
        }
        renderReceta();
      }

      function selectProtocol(p) {
        activeProto = p;
        rxState.edited = false;
        document.querySelectorAll("#rx-proto-grid .tile").forEach((t) => t.classList.toggle("active", t.dataset.proto === p));
        renderProtocol();
      }

      document.querySelectorAll("#rx-proto-grid .tile").forEach((t) => t.addEventListener("click", () => selectProtocol(t.dataset.proto)));
      ["rx-peso", "rx-edad", "rx-tfg", "rx-alergia", "rx-embarazo", "rx-gastritis", "rx-hepato",
        "rx-oma-grave", "rx-oma-otorrea", "rx-oma-bilat", "rx-oma-abx", "rx-oea-ext", "rx-far-pos", "rx-rsa-c1", "rx-rsa-c2", "rx-rsa-c3",
        "rx-bell-72", "rx-bell-antiv", "rx-bell-roja", "rx-hsn-ns", "rx-hsn-roja"].forEach((id) => {
        $(id).addEventListener("input", renderProtocol); $(id).addEventListener("change", renderProtocol);
      });
      $("btn-rx-pull-renal").addEventListener("click", () => {
        const f = getActiveFicha();
        if (renalState.valid) { $("rx-edad").value = renalState.age; if (renalState.weight) $("rx-peso").value = renalState.weight; $("rx-tfg").value = Math.round(renalState.crcl); }
        else if (f) { if (f.edad) $("rx-edad").value = f.edad; if (f.peso) $("rx-peso").value = f.peso; $("rx-alergia").checked = !!f.alergiaBL; $("rx-embarazo").checked = f.embarazo === "embarazo" || f.embarazo === "lactancia"; }
        renderProtocol(); showToast("Datos sincronizados en Recetas.");
      });
'''

# Bloques de MG que se reutilizan (con sus reemplazos)
rx_mid = cut("      function readMedico() {", "      function renderReceta() {")
rx_mid = rep(rx_mid, "MG_DRUGS", "ORL_DRUGS", 2)

rx_render = cut("      function renderReceta() {", "      function renderProtocol() {")
rx_render = rep(rx_render, "<strong>⛔ Receta bloqueada por banderas rojas.</strong>", "<strong>⛔ Receta bloqueada: revisa la alerta del protocolo.</strong>")
rx_render = rep(rx_render, "escapeHtml(fx.total) + '</small>' +",
                "escapeHtml(fx.total) + '</small>' + (fx.max ? '<br><small style=\"color:var(--muted)\">Máximo: ' + escapeHtml(fx.max) + '</small>' : \"\") +")

rx_bind = cut("      $(\"btn-rx-copy\").addEventListener(\"click\"", "      const medFields = [")
rx_bind = rep(rx_bind, "Object.entries(MG_DRUGS)", "Object.entries(ORL_DRUGS)")

rx_tail = cut("      const medFields = [", "      /* =======================================================\n         NOTAS CLÍNICAS NOM-004 + VOZ")


# ---- Notas (se conservan; glosario, frases y puente cambian) ----
js_notes = cut("      /* =======================================================\n         NOTAS CLÍNICAS NOM-004 + VOZ",
               "      /* =======================================================\n         ESTUDIOS: LABS OFFLINE")
ia = one(js_notes, "      const MG_GLOSSARY = [")
ib = one(js_notes, "      $(\"exam-chips\").innerHTML")
NEW_GLOSS = r'''      const ORL_GLOSSARY = [
        ["OMA", "otitis media aguda"], ["OEA", "otitis externa aguda"], ["RSA", "rinosinusitis aguda"], ["HSN", "hipoacusia súbita neurosensorial"],
        ["APA", "absceso periamigdalino"], ["VPPB", "vértigo posicional paroxístico benigno"], ["MT", "membrana timpánica"],
        ["CAE", "conducto auditivo externo"], ["PTA", "promedio tonal puro"], ["HB", "escala House-Brackmann"],
        ["PFP", "parálisis facial periférica"], ["GAS", "estreptococo beta hemolítico del grupo A"], ["ORL", "otorrinolaringología"],
        ["EVC", "enfermedad vascular cerebral"], ["TFG", "tasa de filtración glomerular"], ["VO", "vía oral"], ["IV", "intravenosa"], ["IM", "intramuscular"]
      ];
      const EXAM_CHIPS = [
        "Consciente, orientado, cooperador, hidratado",
        "Otoscopia: conducto auditivo externo libre, membrana timpánica íntegra, translúcida y con cono luminoso",
        "Membrana timpánica abombada, hiperémica, sin movilidad",
        "Rinoscopia anterior: mucosa rosada, cornetes eutróficos, septum central, sin secreción",
        "Orofaringe hiperémica, amígdalas grado II sin exudado",
        "Amígdalas con exudado y adenopatías cervicales anteriores dolorosas",
        "Rinne positivo bilateral, Weber central",
        "Movilidad facial simétrica, pares craneales sin alteración",
        "Sin nistagmo espontáneo, marcha y Romberg sin alteraciones"
      ];

'''
js_notes = js_notes[:ia] + NEW_GLOSS + js_notes[ib:]
js_notes = rep(js_notes, "MG_GLOSSARY", "ORL_GLOSSARY", 2)
js_notes = rep(js_notes, "      async function callAiBridge(",
               "      /* Pura: cuerpo que se manda al puente; mismo formato que MG (specialty, task, prompt, contents, systemInstruction). Sin datos del paciente. */\n"
               "      function buildBridgeBody({ task = \"texto\", prompt, contents, systemInstruction }) {\n"
               "        return { specialty: APP_META.specialty, task, prompt, contents, systemInstruction };\n"
               "      }\n\n      async function callAiBridge(")
js_notes = rep(js_notes, 'body: JSON.stringify({ specialty: "mg", task, prompt, contents, systemInstruction })',
               'body: JSON.stringify(buildBridgeBody({ task, prompt, contents, systemInstruction }))')

# ---- Estudios: Vision IA (se conserva con candado y recorte) ----
js_vision = cut("      // Vision IA con banderas booleanas (cero falsos positivos de gas intestinal)",
                "      /* =======================================================\n         FICHA MULTI-PACIENTE")
js_vision = rep(js_vision, "// Vision IA con banderas booleanas (cero falsos positivos de gas intestinal)",
                "// Vision IA con candado de privacidad (recorte + confirmación; la foto nunca se guarda)")
va = one(js_vision, "      function detectPatologicGas(parsed) {")
vb = one(js_vision, "      $(\"vision-file\").addEventListener(\"change\"")
js_vision = js_vision[:va] + js_vision[vb:]
pa = one(js_vision, "        const prompt = mode === \"rx\"")
pm = "resumen_nota\":\"resumen conciso\"}.';\n"
pb = one(js_vision, pm) + len(pm)
NEW_PROMPT = r'''        const prompt = mode === "tc"
          ? 'Devuelve ÚNICAMENTE JSON válido con: {"region":"senos paranasales|oído y mastoides|cuello","hallazgos":"","alertas":[],"resumen_nota":"resumen clínico conciso de 4 líneas sin jerga técnica"}. Describe solo lo visible; no emitas diagnóstico definitivo ni dosis.'
          : mode === "audio"
          ? 'Devuelve JSON con {"oido_derecho":"umbrales visibles por frecuencia","oido_izquierdo":"umbrales visibles por frecuencia","tipo_orientativo":"","alertas":[],"resumen_nota":"resumen conciso orientativo"}.'
          : 'Devuelve ÚNICAMENTE JSON válido con: {"estructura":"membrana timpánica|conducto auditivo|fosa nasal|orofaringe|laringe","hallazgos":"","alertas":[],"resumen_nota":"resumen clínico conciso de 4 líneas sin jerga técnica"}. Describe solo lo visible; no emitas diagnóstico definitivo ni dosis.';
'''
js_vision = js_vision[:pa] + NEW_PROMPT + js_vision[pb:]
js_vision = rep(js_vision, 'task: mode === "rx" ? "radiografia" : "imagen",', 'task: mode === "tc" ? "radiografia" : "imagen",')
js_vision = rep(js_vision, '            if (mode === "rx" && detectPatologicGas(parsed)) alerts.unshift("Gas patológico en partes blandas: correlacionar clínicamente.");\n', "")

# ---- Ficha, historial, rol ----
js_ficha = cut("      /* =======================================================\n         FICHA MULTI-PACIENTE",
               "      /* =======================================================\n         HISTORIAL LOCAL LFPDPPP + ROL DE GUARDIAS")
sa = one(js_ficha, "      function syncFichaToApp(f) {")
sb = one(js_ficha, "      function renderFichaModal() {")
NEW_SYNC = r'''      function syncFichaToApp(f) {
        if (!f) return;
        if (f.edad) { $("ren-edad").value = f.edad; $("rx-edad").value = f.edad; }
        if (f.peso) { $("ren-peso").value = f.peso; $("rx-peso").value = f.peso; }
        if (f.talla) $("ren-talla").value = f.talla;
        if (f.sexo) $("ren-sexo").value = f.sexo;
        if (f.cr) $("ren-cr").value = f.cr;
        $("rx-alergia").checked = !!f.alergiaBL;
        $("rx-embarazo").checked = f.embarazo === "embarazo" || f.embarazo === "lactancia";
        $("rx-hepato").checked = !!f.hepato;
        $("rx-gastritis").checked = !!f.gastritis;
        if (f.dx) $("nota-dx").value = f.dx;
        if (f.folio) $("nota-folio").value = f.folio;
        calcRenal(); renderProtocol();
      }

'''
js_ficha = js_ficha[:sa] + NEW_SYNC + js_ficha[sb:]

js_hist = cut("      /* =======================================================\n         HISTORIAL LOCAL LFPDPPP + ROL DE GUARDIAS",
              "      /* =======================================================\n         BUSCADOR RÁPIDO & ATAJOS")

JS_JUMP = r'''      /* =======================================================
         BUSCADOR RÁPIDO & ATAJOS
      ======================================================= */
      const JUMP_ITEMS = [
        { lbl: "Centor / McIsaac (Faringoamigdalitis)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("centor"); } },
        { lbl: "House-Brackmann (parálisis facial)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("bell"); } },
        { lbl: "Función Renal (CG / CKD-EPI / Schwartz)", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("renal"); } },
        { lbl: "HINTS (vértigo agudo: central vs periférico)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("hints"); } },
        { lbl: "Epistaxis (manejo escalonado)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("epistaxis"); } },
        { lbl: "Absceso periamigdalino (alarma y manejo)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("apa"); } },
        { lbl: "Hipoacusia súbita neurosensorial", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("hsn"); } },
        { lbl: "Receta Otitis media aguda", tag: "Recetas", fn: () => { selectProtocol("oma"); switchTab("tab-rx"); } },
        { lbl: "Receta Otitis externa aguda", tag: "Recetas", fn: () => { selectProtocol("oea"); switchTab("tab-rx"); } },
        { lbl: "Receta Faringoamigdalitis", tag: "Recetas", fn: () => { selectProtocol("faringo"); switchTab("tab-rx"); } },
        { lbl: "Receta Rinosinusitis aguda", tag: "Recetas", fn: () => { selectProtocol("rsa"); switchTab("tab-rx"); } },
        { lbl: "Receta Parálisis de Bell", tag: "Recetas", fn: () => { selectProtocol("bell"); switchTab("tab-rx"); } },
        { lbl: "Receta Hipoacusia súbita (esteroide)", tag: "Recetas", fn: () => { selectProtocol("hsn"); switchTab("tab-rx"); } },
        { lbl: "Nota Médica NOM-004", tag: "Notas", fn: () => switchTab("tab-notas") },
        { lbl: "Audiometría y Vision IA", tag: "Estudios", fn: () => { switchTab("tab-more"); switchMorePanel("estudios"); } },
        { lbl: "Rol de Guardias", tag: "Rol", fn: () => { switchTab("tab-more"); switchMorePanel("rol"); } }
      ];
'''
js_jump_handlers = cut("      $(\"quick-jump-input\").addEventListener(\"input\"", "      document.querySelectorAll(\"#quick-strip .quick-chip\")")
JS_QUICK = r'''      document.querySelectorAll("#quick-strip .quick-chip").forEach((c) => c.addEventListener("click", () => {
        const a = c.dataset.qact;
        if (a === "urg-hints") { switchTab("tab-urg"); switchCalcPanel("hints"); }
        else if (a === "urg-epi") { switchTab("tab-urg"); switchCalcPanel("epistaxis"); }
        else if (a === "calc-centor") { switchTab("tab-calc"); switchCalcPanel("centor"); }
        else if (a === "calc-bell") { switchTab("tab-calc"); switchCalcPanel("bell"); }
        else if (a === "rx-oma") { selectProtocol("oma"); switchTab("tab-rx"); }
        else if (a === "rx-faringo") { selectProtocol("faringo"); switchTab("tab-rx"); }
        else if (a === "nota-ce") switchTab("tab-notas");
        else if (a === "more-audio") { switchTab("tab-more"); switchMorePanel("estudios"); }
      }));

'''

# ---- Ajustes, respaldo ----
js_set = cut("      /* =======================================================\n         AJUSTES: MÓDULOS", "      // 36 Pruebas Determinísticas Reales")
js_set = rep(js_set, "AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & 36 PRUEBAS", "AJUSTES: MÓDULOS, PUENTE, RESPALDO CIFRADO AES-GCM & {{N}} PRUEBAS")
js_set = rep(js_set, '(data.specialties || data.supportedSpecialties || ["mg"])', '(data.specialties || data.supportedSpecialties || [APP_META.specialty])')
js_set = rep(js_set, 'const payload = { app: "mg-assist", schemaVersion: 1, specialty: "mg",', 'const payload = { app: APP_META.id, schemaVersion: 1, specialty: APP_META.specialty,')
js_set = rep(js_set, 'a.download = "mg-assist-respaldo-"', 'a.download = "orl-assist-respaldo-"')

# ---- Autodiagnóstico ----
TESTS = r'''      // {{N}} Pruebas Determinísticas Reales
      $("btn-run-selftest").addEventListener("click", () => {
        const tests = [
          ["Renal adulto CG 40a 70kg Cr 0.9 M", () => Math.abs(computeRenal(40, 70, 170, 0.9, "M").crcl - 108.02) < 0.2],
          ["Renal adulto mujer factor 0.85", () => Math.abs(computeRenal(78, 55, 160, 2.1, "F").crcl - 19.16) < 0.3],
          ["Renal CKD-EPI 2021 G1 sano", () => computeRenal(40, 70, 170, 0.9, "M").egfr > 95],
          ["Renal pediátrico Schwartz 100cm Cr 0.5", () => Math.abs(computeRenal(4, 16, 100, 0.5, "M").egfr - 82.6) < 0.2],
          ["Renal pediátrico exige talla", () => !computeRenal(5, 18, NaN, 0.5, "M").valid],
          ["Renal rechaza Cr fuera de rango", () => !computeRenal(40, 70, 170, 25, "M").valid],
          ["PediDose tope máximo adulto respetado", () => pediDose(40, 50, 1000) === 1000],
          ["PediDose cálculo proporcional 10kg x 15", () => pediDose(10, 15, 500) === 150],
          ["Centor/McIsaac: 4 criterios en adulto joven = 4 pts (alto)", () => computeCentor(0, 4).pts === 4 && computeCentor(0, 4).nivel === "alto"],
          ["McIsaac ajusta por edad: +1 a 3–14 años y −1 a ≥45", () => computeCentor(1, 3).pts === 4 && computeCentor(-1, 4).pts === 3 && computeCentor(-1, 4).nivel === "intermedio" && computeCentor(0, 1).nivel === "bajo"],
          ["House-Brackmann: normal = I y la peor región define el grado", () => computeHB(1, 1, 1, false).grade === 1 && computeHB(2, 2, 2, false).roman === "II" && computeHB(3, 4, 3, false).roman === "IV"],
          ["House-Brackmann: asimetría en reposo ≥ V y sin movimiento = VI", () => computeHB(1, 1, 1, true).grade === 5 && computeHB(4, 6, 6, false).roman === "VI" && computeHB(4, 6, 6, true).grade === 6],
          ["Bell: frente respetada con debilidad inferior sugiere causa central", () => bellCentral(1, 4) === true && bellCentral(3, 4) === false && bellCentral(1, 2) === false],
          ["HINTS: impulso anormal + nistagmo unidireccional + sin skew = periférico", () => { const r = computeHints("anormal", "uni", "no", false); return r.valid && r.aplica && r.central === false; }],
          ["HINTS: impulso normal, nistagmo cambiante o skew = central", () => computeHints("normal", "uni", "no", false).central === true && computeHints("anormal", "cambia", "no", false).central === true && computeHints("anormal", "uni", "si", false).central === true],
          ["HINTS: sin nistagmo no aplica; datos incompletos no son válidos; HINTS plus", () => computeHints("anormal", "ausente", "no", false).aplica === false && computeHints("", "uni", "no", false).valid === false && computeHints("anormal", "uni", "no", true).central === true],
          ["Epistaxis: inestabilidad o sangrado posterior = urgente; sin banderas = anterior", () => computeEpistaxis({ inestable: true }).nivel === "danger" && computeEpistaxis({ posterior: true }).nivel === "danger" && computeEpistaxis({ anticoag: true }).nivel === "warn" && computeEpistaxis({}).nivel === "ok"],
          ["Absceso periamigdalino: estridor, babeo o dolor cervical = alarma de vía aérea", () => computeApa({ estridor: true }).nivel === "danger" && computeApa({ cuello: true }).nivel === "danger" && computeApa({ trismus: true }).nivel === "warn" && computeApa({}).nivel === "ok"],
          ["Hipoacusia súbita: datos centrales = descartar EVC; sin tipo confirmado no se trata", () => computeHsn({ neuro: true, ns: true }).nivel === "danger" && computeHsn({}).nivel === "warn" && computeHsn({ ns: true }).nivel === "ok"],
          ["OMA (AAP 2013): <6 meses, gravedad u otorrea = tratar; unilateral leve ≥2 años = opción", () => omaAntibiotico(0.3, false, false, false) === "tratar" && omaAntibiotico(5, true, false, false) === "tratar" && omaAntibiotico(5, false, true, false) === "tratar" && omaAntibiotico(1, false, false, true) === "tratar" && omaAntibiotico(3, false, false, false) === "opcion"],
          ["OMA duración: 10 d si <2 años o grave; 7 d en 2–5 años", () => omaDias(1, false) === 10 && omaDias(8, true) === 10 && omaDias(3, false) === 7 && omaDias(8, false) === 7],
          ["RSA: bacteriana solo con persistencia, inicio grave o doble empeoramiento", () => rsaBacteriana(false, false, false) === false && rsaBacteriana(true, false, false) === true && rsaBacteriana(false, false, true) === true],
          ["Prednisona para hipoacusia súbita: 1 mg/kg, tope 60 mg, múltiplos de 5", () => hsnDosis(70) === 60 && hsnDosis(52) === 50 && hsnDosis(40) === 40 && hsnDosis(NaN) === 50],
          ["Audiometría: PTA de 4 frecuencias y grados OMS 2021", () => computePta([20, 25, 30, 25]) === 25 && computePta([20, 25, 30]) === null && whoGrade(19.9) === "Normal" && whoGrade(34.9) === "Leve" && whoGrade(35) === "Moderada" && whoGrade(95) === "Completa o sordera"],
          ["Catálogo: todo fármaco declara su máximo (mg/día o texto)", () => Object.values(ORL_DRUGS).every((d) => d.max > 0 || (typeof d.maxTxt === "string" && d.maxTxt.length > 0))],
          ["Protocolos: todo fármaco indicado existe en el catálogo (adulto, niño y alergia)", () => {
            const ctxs = [
              { edad: 35, peso: 70, tfg: 90, omaGrave: true, farPos: true, rsa1: true, bell72: true, bellAntiv: true, hsnNs: true, oeaExt: true },
              { edad: 6, peso: 20, tfg: 90, omaGrave: true, farPos: true, rsa1: true, bell72: true, hsnNs: true },
              { edad: 35, peso: 70, tfg: 90, alergiaBL: true, omaGrave: true, farPos: true, rsa1: true, bell72: true, hsnNs: true }
            ];
            return ctxs.every((c) => RX_PROTOS.every((p) => buildProtocolData(p, c).items.every((i) => !!ORL_DRUGS[i.key])));
          }],
          ["Protocolos: ninguna receta automática de adulto (80 kg) supera el máximo diario", () => {
            const c = { edad: 35, peso: 80, tfg: 90, omaGrave: true, farPos: true, rsa1: true, bell72: true, bellAntiv: true, hsnNs: true };
            return RX_PROTOS.every((p) => validateReceta(buildProtocolData(p, c).items, c).filter((w) => w.indexOf("⛔") === 0).length === 0);
          }],
          ["Bell: prednisona 50 mg/día x10 d y valaciclovir 1 g c/8 h; TFG < 50 avisa ajuste renal", () => {
            const d = buildProtocolData("bell", { edad: 40, peso: 80, tfg: 40, bell72: true, bellAntiv: true });
            const pr = d.items.find((i) => i.key === "prednisona"), va = d.items.find((i) => i.key === "valaciclovir");
            const w = validateReceta(d.items, { tfg: 40, peso: 80 });
            return !!pr && !!va && pr.cant * 5 === 50 && pr.dias === 10 && va.cant * 500 === 1000 && va.freq === 8 && w.some((x) => x.indexOf("AJUSTE RENAL") !== -1) && !w.some((x) => x.indexOf("⛔") === 0);
          }],
          ["Bell: datos de no ser Bell típica bloquean el esteroide", () => { const d = buildProtocolData("bell", { edad: 40, peso: 70, bell72: true, bellRoja: true }); return d.blocked === true && d.items.length === 0; }],
          ["Hipoacusia súbita: sin tipo confirmado o con datos centrales se bloquea; confirmada = prednisona ≤ 60 mg", () => {
            const a = buildProtocolData("hsn", { edad: 50, peso: 70, hsnNs: false }), b = buildProtocolData("hsn", { edad: 50, peso: 70, hsnNs: true, hsnRoja: true }), c = buildProtocolData("hsn", { edad: 50, peso: 70, hsnNs: true });
            return a.blocked === true && b.blocked === true && !c.blocked && c.items[0].key === "prednisona" && c.items[0].cant * 5 === 60;
          }],
          ["OMA pediátrica: amoxicilina 90 mg/kg/día en 2 tomas (14 kg = 12.5 mL c/12 h)", () => { const i = buildProtocolData("oma", { edad: 3, peso: 14, tfg: 90, omaGrave: true }).items.find((x) => x.key === "amoxicilina_susp"); return !!i && i.cant === 12.5 && i.freq === 12 && i.dias === 10; }],
          ["OMA con alergia a betalactámicos no prescribe un betalactámico automático", () => buildProtocolData("oma", { edad: 3, peso: 14, tfg: 90, alergiaBL: true, omaGrave: true }).items.every((i) => !ORL_DRUGS[i.key].bl)],
          ["Faringo: sin prueba positiva no hay antibiótico; con alergia usa clindamicina", () => {
            const a = buildProtocolData("faringo", { edad: 30, peso: 70, tfg: 90 }), b = buildProtocolData("faringo", { edad: 30, peso: 70, tfg: 90, farPos: true, alergiaBL: true });
            return a.items.every((i) => !ORL_DRUGS[i.key].bl) && b.items.some((i) => i.key === "clindamicina") && b.items.every((i) => !ORL_DRUGS[i.key].bl);
          }],
          ["Faringo pediátrico: amoxicilina 50 mg/kg c/24 h con tope 1,000 mg (30 kg = 20 mL)", () => { const i = buildProtocolData("faringo", { edad: 8, peso: 30, tfg: 90, farPos: true }).items.find((x) => x.key === "amoxicilina_susp"); return !!i && i.cant === 20 && i.freq === 24 && i.dias === 10; }],
          ["Otitis externa: ciprofloxacino/dexametasona 4 gotas c/12 h x7 d; avisa si pasa de 2 aplicaciones", () => {
            const i = buildProtocolData("oea", { edad: 30, peso: 70, tfg: 90 }).items.find((x) => x.key === "ciprodex");
            return !!i && i.cant === 4 && i.freq === 12 && i.dias === 7 && formatRxItem(i).line.indexOf("4 gotas") !== -1 && validateReceta([{ key: "ciprodex", cant: 4, freq: 6, dias: 7 }], {}).some((w) => w.indexOf("máximo 2") !== -1);
          }],
          ["RSA: sin criterios no hay antibiótico; con criterios amoxicilina-clavulanato 875/125 c/12 h", () => {
            const a = buildProtocolData("rsa", { edad: 30, peso: 70, tfg: 90 }), b = buildProtocolData("rsa", { edad: 30, peso: 70, tfg: 90, rsa1: true });
            return a.items.every((i) => i.key !== "amoxiclav") && b.items.some((i) => i.key === "amoxiclav" && i.freq === 12);
          }],
          ["Receta alerta alergia, embarazo, edad < 8 años y AINE con TFG < 60", () => {
            const w1 = validateReceta([{ key: "amoxicilina", cant: 1, freq: 8, dias: 7 }], { alergiaBL: true }), w2 = validateReceta([{ key: "doxiciclina", cant: 1, freq: 12, dias: 7 }], { embarazo: true, edad: 6 });
            const w3 = validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }], { tfg: 45 });
            return w1.some((x) => x.indexOf("ALERGIA") !== -1) && w2.some((x) => x.indexOf("EMBARAZO") !== -1) && w2.some((x) => x.indexOf("EDAD") !== -1) && w3.some((x) => x.indexOf("TFG") !== -1);
          }],
          ["Cada tema muestra su fuente visible con guía y año (o POR PRECISAR)", () => {
            const topics = Object.keys(ORL_TOPICS);
            const okTxt = topics.every((k) => /(19|20)\d\d/.test(ORL_TOPICS[k].fuente) && ORL_TOPICS[k].fuente.length > 40);
            const okDom = Array.from(document.querySelectorAll(".fuente-orl")).every((el) => el.textContent.indexOf("Fuente") === 0 && !!ORL_TOPICS[el.dataset.topic] && el.textContent.length > 40);
            const okPanel = ["hints", "epistaxis", "apa", "hsn", "faringo", "bell", "audio"].every((k) => !!document.querySelector('.fuente-orl[data-topic="' + k + '"]'));
            const okProto = RX_PROTOS.every((p) => buildProtocolData(p, { edad: 35, peso: 70, tfg: 90 }).fuente === ORL_TOPICS[p].fuente);
            return okTxt && okDom && okPanel && okProto && ["hints", "epistaxis", "oma", "oea", "faringo", "apa", "rsa", "bell", "hsn"].every((k) => !!ORL_TOPICS[k]);
          }],
          ["Claves con prefijo: propias ra_v1_orl_ y compartidas con los nombres de CLAUDE.md", () => KA("fichas") === "ra_v1_orl_fichas" && KA("history") === "ra_v1_orl_history" && K("theme") === "ra_v1_theme" && K("hist_ttl") === "ra_v1_hist_ttl" && K("rol") === "ra_v1_rol" && K("med_cedula") === "ra_v1_med_cedula" && raIsOwn(KA("modules")) && !raIsShared(KA("fichas"))],
          ["Ninguna clave de localStorage sin prefijo ra_v1_ en el código", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), re = /localStorage\.(?:get|set|remove)Item\(\s*"([^"]*)"/g;
            let m, n = 0, bad = 0;
            while ((m = re.exec(src))) { n++; if (m[1].indexOf("ra_v1_") !== 0) bad++; }
            return n >= 1 && bad === 0;
          }],
          ["Puente: specialty otorrinolaringologia, mismo formato que MG y sin datos del paciente", () => {
            const b = buildBridgeBody({ task: "texto", prompt: "p", systemInstruction: "s" });
            return APP_META.specialty === "otorrinolaringologia" && b.specialty === "otorrinolaringologia" && JSON.stringify(Object.keys(b)) === '["specialty","task","prompt","contents","systemInstruction"]' && b.task === "texto" && !("nombre" in b) && !("folio" in b);
          }],
          ["Vision IA: el candado exige recorte y confirmar foto sin datos personales", () => {
            const sImg = visionCropImg, sRect = visionCropRect, sCb = $("vision-pii-confirm").checked;
            try {
              clearVisionImage();
              const cerrado = $("btn-run-selftest") && $("btn-vision-run").disabled === true && $("vision-pii-confirm").checked === false;
              visionCropImg = {}; visionCropRect = { x: 0, y: 0, w: 1, h: 1 };
              updateVisionRunGate(); const sinConf = $("btn-vision-run").disabled === true;
              $("vision-pii-confirm").checked = true; updateVisionRunGate(); const abierto = $("btn-vision-run").disabled === false;
              return cerrado && sinConf && abierto;
            } finally { visionCropImg = sImg; visionCropRect = sRect; $("vision-pii-confirm").checked = sCb; updateVisionRunGate(); }
          }],
          ["Vision IA: la foto nunca queda en localStorage y el aviso pide recortar", () => {
            const sinFoto = Object.keys(localStorage).every((k) => String(localStorage.getItem(k)).indexOf("data:image") === -1);
            return sinFoto && $("modal-vision-crop").textContent.indexOf("Recorta") !== -1 && document.querySelector('[data-mod="ia-vision"]').textContent.indexOf("recortarla") !== -1;
          }],
          ["sw.js: CACHE_NAME orl-assist-v + versión y limpia solo cachés orl-assist-", () => {
            if (location.protocol !== "http:" && location.protocol !== "https:") return true;
            const x = new XMLHttpRequest(); x.open("GET", "./sw.js", false); x.send();
            return x.status === 200 && x.responseText.indexOf('const CACHE_NAME = "orl-assist-v' + APP_META.version + '";') !== -1 && x.responseText.indexOf('k.startsWith("orl-assist-")') !== -1 && x.responseText.indexOf('startsWith("mg') === -1;
          }],
          ["Contador de pruebas igual en el título, el botón y la lista", () => {
            const b = $("btn-run-selftest").textContent.match(/\((\d+)\)/), h = $("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/);
            return !!b && !!h && Number(b[1]) === tests.length && Number(h[1]) === tests.length;
          }],
          ["Glosario expande OMA y HSN", () => expandGlossary("Px con OMA y HSN").indexOf("otitis media aguda") !== -1 && expandGlossary("Px con OMA y HSN").indexOf("hipoacusia súbita neurosensorial") !== -1],
          ["PII detecta CURP", () => detectPii("CURP GAML010426HGTXYZ01").includes("CURP")],
          ["PII detecta teléfono 10 dígitos", () => detectPii("Tel 4431234567").some((x) => x.includes("10"))],
          ["Número en letras 24 = veinticuatro", () => numeroEnLetras(24) === "veinticuatro"],
          ["Iniciales LFPDPPP seguras", () => initialsOf("Juan Pérez López") === "JPL"],
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1_orl_fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
          ["v1.1: puente v31/v32 (candidates) y rol compartido con Psiq", () => raBridgeText({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }) === "ok" && raBridgeText({ ok: true, text: "t" }) === "t" && raBridgeText({}) === "" && raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === 5 && raRolRead({ pattern: 5, anchor: "2026-12-01" }).inicio === "2026-12-01" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).anchor === "2026-12-02" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).pattern === 3 && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).turno === "N"],
          ["v1.2: Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", () => {
            const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
            const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
            return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
          }],
          ["v1.3: al cargar las fichas, el chip de paciente muestra las iniciales de la ficha activa", () => {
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
          }]
        ];
'''
js_tail = cut("        let ok = 0; const fails = [];", "      /* ---------- Bootstrap inicial ---------- */")
BOOT = r'''      /* ---------- Bootstrap inicial ---------- */
      renderFuentes();
      raMigrateLegacy();
      updateGreeting();
      applyTheme(document.documentElement.dataset.initTheme !== "light");
      loadModules();
      loadFichas();
      loadHistory();
      loadRol();
      calcRenal(); calcCentor(); calcBell(); calcHints(); calcEpi(); calcApa(); calcHsn(); calcAudio();
      renderProtocol();
      const fInit = getActiveFicha();
      if (fInit) syncFichaToApp(fInit);
    })();
  </script>
</body>
</html>
'''

# =====================================================================================
# 8. ENSAMBLE
# =====================================================================================
html = "".join([
    head, sprite, header, QUICK, main_open,
    tab1_top, TILES1, renal_html, TAB1_END,
    TAB2_A, entrega_card, TAB2_B,
    TAB3, tab4,
    TAB5_A, more_tail, "    </section>\n\n", footer,
    NAV, modals, toast_to_script,
    js_a, js_b,
    JS_C, renal_js, JS_C2,
    JS_D1, rx_mid, rx_render, JS_D2, rx_bind, rx_tail,
    js_notes, js_vision, js_ficha, js_hist,
    JS_JUMP, js_jump_handlers, JS_QUICK,
    js_set, TESTS, js_tail, BOOT,
])

# contador de pruebas = entradas de primer nivel del arreglo `tests`
n_tests = len(re.findall(r'^          \["', TESTS, flags=re.M))
assert n_tests >= 25, n_tests
html = html.replace("{{N}}", str(n_tests))
assert "{{N}}" not in html

# nada de MG debe quedar
for bad in ["MG Assist", "mg-assist", "MG_DRUGS", "MG_GLOSSARY", "Medicina General", "specialty: \"mg\"", "detectPatologicGas", "evalLabs", "calcAntro", "computeNews2", "hid-peso", "lab-cr", "tile-news2"]:
    assert bad not in html, "orl v1.0: quedó texto de MG: " + bad
assert html.count("ORL Assist v1.0") >= 3

(OUT / "index.html").write_text(html, encoding="utf-8")

# ---- sw.js ----
sw = SW_SRC
sw = rep(sw, "Service Worker Offline-First para MG Assist v1.3", "Service Worker Offline-First para ORL Assist v1.0")
sw = rep(sw, 'const CACHE_NAME = "mg-assist-v1.3";', 'const CACHE_NAME = "orl-assist-v1.0";')
sw = rep(sw, 'k.startsWith("mg-assist-")', 'k.startsWith("orl-assist-")')
sw = rep(sw, "MG Assist sin conexión.", "ORL Assist sin conexión.")
assert "mg-assist" not in sw.lower().replace("orl-assist", "")
(OUT / "sw.js").write_text(sw, encoding="utf-8")

# ---- manifest.json ----
manifest = '''{
  "name": "ORL Assist — Otorrinolaringología & Urgencias",
  "short_name": "ORL Assist",
  "description": "Asistente clínico offline para Otorrinolaringología: HINTS, epistaxis, otitis, faringoamigdalitis, absceso periamigdalino, rinosinusitis, parálisis facial e hipoacusia súbita; recetas Art. 29-30 RIS, notas NOM-004, audiometría, rol de guardias y respaldo cifrado.",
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
}'''
(OUT / "manifest.json").write_text(manifest, encoding="utf-8")

# ---- icon.svg ----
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
  <g fill="none" stroke="#f6f1e6" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">
    <path d="M232 100c-64 0-104 50-104 112 0 54 24 80 46 110 18 24 22 42 22 66 0 36 28 64 62 64 42 0 68-34 68-78"/>
    <path d="M232 172c-36 0-60 28-60 64 0 32 18 48 36 64"/>
  </g>
  <circle cx="262" cy="262" r="24" fill="url(#au)"/>
  <path d="M352 192c30 26 30 80 0 108M394 158c50 42 50 136 0 178" fill="none" stroke="url(#au)" stroke-width="18" stroke-linecap="round"/>
</svg>
'''
(OUT / "icon.svg").write_text(icon, encoding="utf-8")

print("ORL Assist v1.0 generado:", OUT, "· pruebas:", n_tests, "· index.html:", len(html.encode("utf-8")), "bytes")
