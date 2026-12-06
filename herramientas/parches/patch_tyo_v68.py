# -*- coding: utf-8 -*-
"""
Parche determinístico para TyO Assist v67 -> v68:
Agrega el Atlas Interactivo «Clasificación de fracturas» (24 escalas en 7 regiones,
esquemas SVG offline, equivalencia AO/OTA, criterios, orientación clínica,
lateralidad y envío a nota NOM-004), más pruebas determinísticas 83-86.

Uso:
  python herramientas/parches/patch_tyo_v68.py
"""
import pathlib

TYO_ROOT = pathlib.Path(r"C:\Users\52445\tyoassist")
INDEX_PATH = TYO_ROOT / "index.html"
SW_PATH = TYO_ROOT / "sw.js"


def rep(text, old, new, expected=1, label=""):
    c = text.count(old)
    if c != expected:
        raise RuntimeError(f"[{label}] Esperaba {expected} ocurrencia(s), encontré {c} para:\n{old[:140]}")
    return text.replace(old, new)


CSS_CLF = r"""
    /* ---------- v68: clasificación de fracturas (atlas SVG offline) ---------- */
    .clf-search-row { display: flex; gap: 8px; align-items: center; margin-top: 12px; }
    .clf-search-row .input-ico { flex: 1; min-width: 0; }
    .clf-regions {
      display: flex; gap: 6px; overflow-x: auto; padding: 10px 0 4px;
      scrollbar-width: none;
    }
    .clf-regions::-webkit-scrollbar { display: none; }
    .clf-rpill {
      flex: none; min-height: 36px; padding: 0 13px; border-radius: 999px;
      border: 1px solid var(--line-2); background: var(--tint-1); color: var(--text-2);
      font-size: 13px; font-weight: 600; white-space: nowrap; cursor: pointer;
    }
    .clf-rpill.active {
      background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text);
    }
    .clf-bar {
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      margin: 6px 0 10px; font-size: 12.5px; color: var(--muted);
    }
    .clf-list {
      display: grid; grid-template-columns: minmax(0, 1fr); gap: 8px;
      max-height: 230px; overflow-y: auto; padding-right: 2px;
    }
    @media (min-width: 520px) {
      .clf-list { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    .clf-item {
      display: flex; flex-direction: column; align-items: flex-start; gap: 4px;
      width: 100%; min-width: 0; overflow: hidden; padding: 10px 12px; border-radius: 14px; text-align: left;
      background: var(--inset); border: 1px solid var(--line); color: var(--text);
      cursor: pointer; transition: border-color 0.16s, background 0.16s;
    }
    .clf-item:hover { border-color: var(--line-2); }
    .clf-item.active {
      background: var(--gold-soft); border-color: var(--gold-line);
    }
    .clf-item-top {
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 4px 8px; width: 100%; min-width: 0;
    }
    .clf-item-name { font-size: 13.5px; font-weight: 700; color: var(--text); line-height: 1.25; }
    .clf-item-ao {
      flex: none; max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
      font-family: var(--mono); font-size: 10.5px; font-weight: 700;
      padding: 2px 7px; border-radius: 999px; background: var(--tint-2);
      border: 1px solid var(--line); color: var(--gold-text);
    }
    .clf-item-sub { font-size: 12px; color: var(--muted); line-height: 1.3; }
    .clf-detail {
      margin-top: 14px; padding-top: 14px; border-top: 1px solid var(--line);
    }
    .clf-detail-head {
      display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; flex-wrap: wrap;
    }
    .clf-detail-title { font-size: 18px; font-weight: 800; color: var(--text); line-height: 1.2; margin: 0; }
    .clf-detail-bone { font-size: 13px; color: var(--muted); margin-top: 3px; }
    .clf-ao-tag {
      font-family: var(--mono); font-size: 12px; font-weight: 700;
      padding: 4px 10px; border-radius: 999px;
      background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text);
    }
    .clf-lat-row {
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      flex-wrap: wrap; margin-top: 12px;
    }
    .clf-lat-lbl { font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); }
    .clf-lat-pills { display: flex; gap: 6px; flex-wrap: wrap; }
    .clf-lat-btn {
      min-height: 32px; padding: 0 11px; border-radius: 999px;
      border: 1px solid var(--line-2); background: var(--inset); color: var(--text-2);
      font-size: 12.5px; font-weight: 600; cursor: pointer;
    }
    .clf-lat-btn.active { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); }
    .clf-subtypes {
      display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px;
    }
    .clf-st-btn {
      min-height: 38px; padding: 6px 12px; border-radius: 12px;
      border: 1px solid var(--line-2); background: var(--inset); color: var(--text-2);
      font-size: 13px; font-weight: 650; cursor: pointer; text-align: left;
    }
    .clf-st-btn.active {
      background: var(--gold-soft); border-color: var(--gold-line); color: var(--text);
      box-shadow: 0 0 0 2px var(--gold-soft);
    }
    .clf-svg-box {
      margin-top: 12px; padding: 12px; border-radius: 18px;
      background: var(--inset); border: 1px solid var(--line);
    }
    .clf-svg {
      display: block; width: 100%; max-width: 320px; height: auto; margin: 0 auto;
    }
    .clf-legend {
      display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 14px;
      margin-top: 8px; padding-top: 8px; border-top: 1px dashed var(--line);
      font-size: 11.5px; color: var(--muted);
    }
    .clf-lg { display: inline-flex; align-items: center; gap: 5px; }
    .clf-sw { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }
    .clf-sw.bone { background: var(--card-2); border: 1.5px solid var(--text-2); }
    .clf-sw.fx { background: var(--danger-ink); }
    .clf-sw.ref { background: var(--gold); }
    .clf-meta-grid {
      display: grid; grid-template-columns: minmax(0, 1fr); gap: 8px; margin-top: 12px;
    }
    @media (min-width: 480px) {
      .clf-meta-grid { grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.1fr); }
    }
    .clf-mbox {
      padding: 10px 12px; border-radius: 14px; border: 1px solid var(--line);
      background: var(--tint-1); font-size: 13px; line-height: 1.4; color: var(--text);
    }
    .clf-mbox.ok { background: var(--ok-bg); border-color: var(--ok-line); color: var(--ok-ink); }
    .clf-mbox.warn { background: var(--warn-bg); border-color: var(--warn-line); color: var(--warn-ink); }
    .clf-mbox.danger { background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); }
    .clf-mlbl {
      font-size: 10.5px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase;
      opacity: 0.85; margin-bottom: 3px;
    }
    .clf-box {
      margin-top: 10px; padding: 12px 14px; border-radius: 14px;
      background: var(--inset); border: 1px solid var(--line);
      font-size: 13.5px; line-height: 1.5; color: var(--text-2);
    }
    .clf-box strong { color: var(--text); }
    .clf-rel {
      margin-top: 10px; width: 100%; justify-content: space-between;
    }
    .clf-empty {
      padding: 16px; border-radius: 14px; border: 1px dashed var(--line-2);
      text-align: center; font-size: 13.5px; color: var(--muted);
    }
"""

HTML_CALC_PANEL = r"""
        <!-- 2.4 CLASIFICACIÓN DE FRACTURAS (v68) -->
        <div id="calc-clasif" class="calc-panel" data-mod="calc-clasif">
          <div class="card">
            <div class="card-head">
              <div>
                <div class="mini-label">Atlas interactivo TyO · 24 escalas</div>
                <h3>Clasificación de fracturas</h3>
              </div>
              <span class="badge" id="clf-count">24 escalas</span>
            </div>
            <p class="card-sub">Esquemas SVG offline, equivalencia AO/OTA, criterios radiográficos, orientación clínica y envío directo a nota NOM-004.</p>

            <div class="clf-search-row">
              <div class="input-ico">
                <svg class="ic"><use href="#i-search"/></svg>
                <input type="text" id="clf-search" placeholder="Buscar hueso, epónimo o AO/OTA (ej. Garden, Weber, 31B)..." autocomplete="off" />
              </div>
              <button type="button" class="btn btn-secondary btn-sm hidden" id="clf-search-clear" aria-label="Limpiar filtro">Limpiar</button>
            </div>

            <div class="clf-regions" id="clf-regions" role="tablist" aria-label="Filtrar por región anatómica">
              <button type="button" class="clf-rpill active" data-region="all">Todas</button>
              <button type="button" class="clf-rpill" data-region="general">General / Expuestas</button>
              <button type="button" class="clf-rpill" data-region="msup">Miembro sup.</button>
              <button type="button" class="clf-rpill" data-region="cadera">Pelvis / Cadera</button>
              <button type="button" class="clf-rpill" data-region="rodilla">Rodilla / Tibia</button>
              <button type="button" class="clf-rpill" data-region="tobillo">Tobillo / Pie</button>
              <button type="button" class="clf-rpill" data-region="pedia">Pediatría</button>
              <button type="button" class="clf-rpill" data-region="columna">Columna</button>
            </div>

            <div class="clf-list" id="clf-list" role="listbox" aria-label="Clasificaciones de fracturas"></div>
            <div id="clf-empty" class="clf-empty hidden">Sin clasificaciones que coincidan con ese filtro.</div>

            <div id="clf-detail" class="clf-detail">
              <div class="clf-detail-head">
                <div>
                  <h4 class="clf-detail-title" id="clf-title">Garden — Cuello femoral</h4>
                  <div class="clf-detail-bone" id="clf-bone">Fémur proximal (intracapsular)</div>
                </div>
                <span class="clf-ao-tag" id="clf-ao-badge">AO/OTA 31B</span>
              </div>

              <div class="clf-lat-row">
                <span class="clf-lat-lbl">Lateralidad (para nota)</span>
                <div class="clf-lat-pills" id="clf-lat">
                  <button type="button" class="clf-lat-btn active" data-lat="">Sin lateralidad</button>
                  <button type="button" class="clf-lat-btn" data-lat="derecha">Der.</button>
                  <button type="button" class="clf-lat-btn" data-lat="izquierda">Izq.</button>
                  <button type="button" class="clf-lat-btn" data-lat="bilateral">Bilateral</button>
                </div>
              </div>

              <div class="clf-subtypes" id="clf-subtypes" role="tablist" aria-label="Subtipos"></div>

              <div class="clf-svg-box">
                <div id="clf-svg-wrap"></div>
                <div class="clf-legend" id="clf-legend">
                  <span class="clf-lg"><span class="clf-sw bone"></span>Hueso / carilla</span>
                  <span class="clf-lg"><span class="clf-sw fx"></span>Trazo / lesión</span>
                  <span class="clf-lg"><span class="clf-sw ref"></span>Referencia / fisis / ligamento</span>
                </div>
              </div>

              <div class="clf-meta-grid">
                <div class="clf-mbox">
                  <div class="clf-mlbl">Equivalencia AO/OTA</div>
                  <div id="clf-sub-ao">--</div>
                </div>
                <div class="clf-mbox warn" id="clf-risk-box">
                  <div class="clf-mlbl">Estabilidad y riesgo</div>
                  <div id="clf-sub-risk">--</div>
                </div>
              </div>

              <div class="clf-box"><strong>Criterios radiográficos / clínicos:</strong> <span id="clf-sub-criteria">--</span></div>
              <div class="clf-box"><strong>Orientación en guardia:</strong> <span id="clf-sub-mgmt">--</span></div>

              <button type="button" class="btn btn-secondary btn-sm clf-rel hidden" id="btn-clf-rel">
                <span id="clf-rel-txt">Abrir módulo relacionado</span>
                <svg class="ic"><use href="#i-arrow"/></svg>
              </button>

              <div class="btn-duo" style="margin-top:12px;">
                <button type="button" class="btn btn-primary btn-lg" id="btn-clf-note" data-mod="tab-notas"><svg class="ic"><use href="#i-clip"/></svg>Enviar a nota</button>
                <button type="button" class="btn btn-secondary btn-lg" id="btn-clf-copy"><svg class="ic"><use href="#i-copy"/></svg>Copiar texto</button>
              </div>
              <div class="ref-text" id="clf-ref"></div>
            </div>
          </div>
        </div>
"""

JS_CLASIF = r"""
      /* =======================================================
         v68: CLASIFICACIÓN DE FRACTURAS (24 ESCALAS · ESQUEMAS SVG)
      ======================================================= */
      const CLF_REGIONS = [
        { id: "all", label: "Todas" },
        { id: "general", label: "General / Expuestas" },
        { id: "msup", label: "Miembro sup." },
        { id: "cadera", label: "Pelvis / Cadera" },
        { id: "rodilla", label: "Rodilla / Tibia" },
        { id: "tobillo", label: "Tobillo / Pie" },
        { id: "pedia", label: "Pediatría" },
        { id: "columna", label: "Columna" }
      ];

      const FRACTURE_CLASSIFICATIONS = [
        {
          id: "ao-ota",
          name: "Sistema AO/OTA (principio general)",
          bone: "Esqueleto apendicular (hueso · segmento · tipo)",
          region: "general",
          ao: "1–8 · A/B/C",
          keywords: "ao ota muller alfanumerica diafisis metafisis epifisis simple cuña compleja articular",
          ref: "Meinberg EG et al., Fracture and Dislocation Classification Compendium, J Orthop Trauma 2018.",
          subtypes: [
            { code: "Tipo A", label: "A · Simple / Extraarticular", ao: "XX-X A (1–3)", riskLevel: "ok", riskText: "Menor energía; arquitectura cortical conservada en su mayor parte.", criteria: "Diáfisis: 2 fragmentos (A1 espiroidea, A2 oblicua >=30°, A3 transversa <30°). Segmento articular: extraarticular (1A/3A).", mgmt: "Fijación por estabilidad absoluta (placa compresión) o relativa (clavo endomedular) según hueso y segmento.", svgKey: "ao-a" },
            { code: "Tipo B", label: "B · En cuña / Articular parcial", ao: "XX-X B (1–3)", riskLevel: "warn", riskText: "Estabilidad intermedia; requiere restaurar longitud/superficie articular.", criteria: "Diáfisis: fragmento en cuña con algún contacto cortical tras reducción (B2 intacta, B3 fragmentada). Articular: parcial (solo una parte de la carilla).", mgmt: "En articular parcial, reducción anatómica y compresión interfragmentaria; en diáfisis, enclavado o placa puente.", svgKey: "ao-b" },
            { code: "Tipo C", label: "C · Multifragmentaria / Articular completa", ao: "XX-X C (1–3)", riskLevel: "danger", riskText: "Alta energía, inestabilidad grave y lesión de tejidos blandos.", criteria: "Diáfisis: sin contacto cortical entre fragmentos principales tras reducción (C2 segmentaria, C3 conminuta). Articular: separación completa de diáfisis/metáfisis y carilla.", mgmt: "Estabilidad relativa diafisaria (placa puente / clavo) + reconstrucción anatómica articular; valorar control de daños.", svgKey: "ao-c" }
          ]
        },
        {
          id: "gustilo",
          name: "Gustilo-Anderson (fracturas expuestas)",
          bone: "Partes blandas en fractura abierta",
          region: "general",
          ao: "IO1–5 / VA",
          keywords: "expuesta abierta contaminada partes blandas herida colgajo vascular arteria iiia iiib iiic",
          ref: "Gustilo RB, Anderson JT, JBJS Am 1976; Gustilo RB et al., J Trauma 1984; BOAST Open Fractures.",
          rel: { label: "Abrir protocolo de Fractura Expuesta en Recetas", type: "rx", target: "expuesta" },
          subtypes: [
            { code: "Tipo I", label: "I · Herida < 1 cm", ao: "IO1 (limpia)", riskLevel: "ok", riskText: "Bajo riesgo de infección (~0–2 %). Contaminación mínima.", criteria: "Herida puntiforme < 1 cm, mecanismo de baja energía (generalmente de adentro hacia afuera), mínima lesión muscular y trazo simple.", mgmt: "Antibiótico profiláctico precoz (< 1 h) vs Gram positivos, lavado y desbridamiento quirúrgico, cierre primario si está limpia.", svgKey: "gustilo-1" },
            { code: "Tipo II", label: "II · Herida 1–10 cm", ao: "IO2", riskLevel: "warn", riskText: "Riesgo moderado (~2–7 %). Sin daño extenso de partes blandas.", criteria: "Herida > 1 cm y <= 10 cm, daño moderado de partes blandas, sin colgajos extensos, pérdida ósea severa ni aplastamiento.", mgmt: "Cefazolina (o alternativa si alergia) + desbridamiento en quirófano, inmovilización o fijación según estabilidad.", svgKey: "gustilo-2" },
            { code: "Tipo IIIA", label: "IIIA · > 10 cm con cobertura", ao: "IO3", riskLevel: "danger", riskText: "Alta energía, contaminación importante; hueso aún cubrible.", criteria: "Herida > 10 cm, conminución segmentaria o mecanismo de alta energía, pero con cobertura adecuada de partes blandas sobre el hueso.", mgmt: "Antibiótico de amplio espectro (cobertura Gram positivos + Gram negativos), refuerzo antitetánico, lavado/desbridamiento y fijación.", svgKey: "gustilo-3a" },
            { code: "Tipo IIIB", label: "IIIB · Pérdida de cobertura", ao: "IO4", riskLevel: "danger", riskText: "Riesgo alto de infección/seudoartrosis (~10–50 %). Requiere colgajo.", criteria: "Pérdida extensa de partes blandas con despegamiento perióstico y exposición ósea persistente; contaminación masiva.", mgmt: "Equipo combinado Traumatología + Cirugía Plástica (fijador externo temporal, terapia de presión negativa y colgajo precoz).", svgKey: "gustilo-3b" },
            { code: "Tipo IIIC", label: "IIIC · Lesión arterial", ao: "IO5 / VA", riskLevel: "danger", riskText: "Emergencia vascular y amenaza de extremidad.", criteria: "Cualquier fractura expuesta asociada a lesión arterial que requiere reparación vascular para preservar la viabilidad distal.", mgmt: "Cirugía vascular inmediata + fijación externa rápida (shunt si isquemia crítica). Evaluar escala MESS con todo el equipo.", svgKey: "gustilo-3c" }
          ]
        },
        {
          id: "tscherne",
          name: "Tscherne-Oestern (fracturas cerradas)",
          bone: "Tejidos blandos en fractura cerrada",
          region: "general",
          ao: "AO IC1–5",
          keywords: "cerrada contusion flictena compartimental edema abrasion partes blandas piel",
          ref: "Tscherne H, Oestern HJ, Unfallheilkunde 1982; Rüedi TP, AO Principles.",
          rel: { label: "Vigilar Síndrome Compartimental en Urgencias", type: "urg", target: "compart" },
          subtypes: [
            { code: "C0", label: "Grado C0 · Mínima", ao: "IC1", riskLevel: "ok", riskText: "Sin lesión apreciable de partes blandas.", criteria: "Fractura por trauma indirecto y trazo simple (ej. espiroidea de baja energía) con piel intacta sin edema significativo.", mgmt: "Osteosíntesis definitiva temprana sin restricción mayor por partes blandas.", svgKey: "tscherne-0" },
            { code: "C1", label: "Grado C1 · Abrasión / contusión", ao: "IC2", riskLevel: "ok", riskText: "Edema moderado; vigilar evolución cutánea.", criteria: "Abrasión superficial o contusión por presión interna de fragmentos; fractura de severidad baja a moderada.", mgmt: "Férula bien acolchada, elevación y revaloración cutánea previa a abordaje definitivo.", svgKey: "tscherne-1" },
            { code: "C2", label: "Grado C2 · Contusión profunda", ao: "IC3–IC4", riskLevel: "danger", riskText: "Alto riesgo de flictenas hemorrágicas y síndrome compartimental.", criteria: "Abrasión profunda contaminada, contusión muscular extensa o flictenas; trauma de alta energía (trazo conminuto/segmentario).", mgmt: "Fijación externa en puente o tracción temporal («span-scan-plan»), vigilancia compartimental horaria; diferir placa abierta.", svgKey: "tscherne-2" },
            { code: "C3", label: "Grado C3 · Aplastamiento / síndrome", ao: "IC5 / nv", riskLevel: "danger", riskText: "Crítico: desguantamiento subcutáneo cerrado o síndrome compartimental.", criteria: "Contusión o aplastamiento extenso, destrucción muscular, síndrome compartimental establecido o lesión vascular cerrada.", mgmt: "Fasciotomía de urgencia si compartimental, descompresión vascular y control de daños ortopédico.", svgKey: "tscherne-3" }
          ]
        },
        {
          id: "neer",
          name: "Neer (húmero proximal)",
          bone: "Húmero proximal (4 segmentos anatómicos)",
          region: "msup",
          ao: "AO/OTA 11A · 11B · 11C",
          keywords: "hombro humero proximal cuello quirurgico troquiter troquin luxofractura 4 partes",
          ref: "Neer CS II, JBJS Am 1970; Meinberg EG et al., AO/OTA 2018.",
          subtypes: [
            { code: "1 parte", label: "1 parte · Mínimo desplazamiento", ao: "11A1–A3 / B1", riskLevel: "ok", riskText: "Estable (~80 % de los casos); buena consolidación.", criteria: "Ninguno de los 4 segmentos (cabeza, cuello/diáfisis, troquíter, troquín) desplazado > 1 cm ni angulado > 45°.", mgmt: "Manejo conservador: cabestrillo, analgesia y movilidad pendular precoz (7–14 días) con control radiográfico.", svgKey: "neer-1" },
            { code: "2 partes", label: "2 partes · 1 fragmento desplazado", ao: "11A1.1 / 11A2", riskLevel: "warn", riskText: "Según segmento: cuello quirúrgico o troquíter (> 5 mm crítico en jóvenes).", criteria: "1 segmento desplazado > 1 cm o > 45° (o troquíter > 5 mm): cuello anatómico, cuello quirúrgico, troquíter o troquín.", mgmt: "Troquíter desplazado > 5 mm suele requerir fijación (pinzamiento del manguito); cuello quirúrgico valorar edad/demanda.", svgKey: "neer-2" },
            { code: "3 partes", label: "3 partes · Cuello + tuberosidad", ao: "11B1.1", riskLevel: "danger", riskText: "Inestable por fuerzas musculares opuestas; necrosis avascular moderada.", criteria: "Fractura desplazada del cuello quirúrgico + desplazamiento de troquíter o troquín (2 segmentos separados de cabeza y diáfisis).", mgmt: "RAFI (placa bloqueada o clavo) en pacientes activos; evaluar hueso osteoporótico y reducción del calcar medial.", svgKey: "neer-3" },
            { code: "4 partes", label: "4 partes / Fx-luxación", ao: "11C3", riskLevel: "danger", riskText: "Muy alto riesgo de necrosis avascular de cabeza humeral (> 30–50 %).", criteria: "Todos los segmentos desplazados; cabeza humeral aislada del aporte vascular (incluye fx-luxación anterior/posterior o split cefálico).", mgmt: "RAFI si cuello cortical medial íntegro en joven; en adulto mayor osteoporótico valorar artroplastia reversa de hombro.", svgKey: "neer-4" }
          ]
        },
        {
          id: "mason",
          name: "Mason-Johnston (cabeza radial)",
          bone: "Cúpula radial (codo)",
          region: "msup",
          ao: "AO/OTA 2R1B / 2R1C",
          keywords: "codo cupula cabeza radial pronosupinacion bloqueo terrible triada essex lopresti",
          ref: "Mason ML, Br J Surg 1954; Johnston GW 1962; AO/OTA 2018.",
          subtypes: [
            { code: "Tipo I", label: "I · Marginal / no desplazada", ao: "2R1B1", riskLevel: "ok", riskText: "Estable; sin bloqueo mecánico a la pronosupinación.", criteria: "Fractura fisuraria o marginal sin desplazamiento o < 2 mm, que afecta < 30 % de la carilla articular sin tope mecánico.", mgmt: "Evaluar bloqueo tras artrocentesis + anestésico si es necesario; manejo funcional con movilización precoz.", svgKey: "mason-1" },
            { code: "Tipo II", label: "II · Marginal desplazada", ao: "2R1B1–B3", riskLevel: "warn", riskText: "Posible bloqueo mecánico o incongruencia articular.", criteria: "Fragmento parcial desplazado >= 2 mm, angulado o escalón articular; puede bloquear flexoextensión o pronosupinación.", mgmt: "Si existe bloqueo mecánico o > 2 mm con compromiso articular relevante: osteosíntesis con tornillos sin cabeza.", svgKey: "mason-2" },
            { code: "Tipo III", label: "III · Conminuta total", ao: "2R1C3", riskLevel: "danger", riskText: "Inestable; cabeza radial irreconstruible. Descartar Essex-Lopresti.", criteria: "Conminución completa de toda la cabeza y cuello radial, sin posibilidad de reducción anatómica simple.", mgmt: "Prótesis de cabeza radial (especialmente si hay lesión de LCL/LCM o membrana interósea); evitar resección si hay inestabilidad.", svgKey: "mason-3" },
            { code: "Tipo IV", label: "IV · Con luxación de codo", ao: "2R1 + 21D", riskLevel: "danger", riskText: "Tríada terrible potencial (luxación + cúpula radial + coronoides).", criteria: "Cualquier fractura de cabeza radial asociada a luxación ulnohumeral aguda.", mgmt: "Reducción urgente del codo, TAC para valorar coronoides y LCL, y reparación/reemplazo quirúrgico estable.", svgKey: "mason-4" }
          ]
        },
        {
          id: "fernandez",
          name: "Fernández (radio distal)",
          bone: "Radio distal (por mecanismo de lesión)",
          region: "msup",
          ao: "AO/OTA 2R3A–C",
          keywords: "muneca muñeca colles smith barton chauffer die punch radio distal palmar volar dorsal",
          ref: "Fernandez DL, J Hand Surg Am 1993; AAOS CPG Distal Radius Fractures.",
          subtypes: [
            { code: "Tipo I", label: "I · Flexión metafisaria (Colles/Smith)", ao: "2R3A2–A3", riskLevel: "ok", riskText: "Extraarticular; falla cortical opuesta por compresión.", criteria: "Fractura metafisaria extraarticular (angulación dorsal = Colles; angulación volar = Smith) sin trazo hacia radiocarpiana.", mgmt: "Reducción cerrada y yeso; valorar RAFI con placa volar si inestabilidad (Lafontaine: >20° dorsal, conminución, edad).", svgKey: "fernandez-1" },
            { code: "Tipo II", label: "II · Cizallamiento (Barton / estiloides)", ao: "2R3B1–B3", riskLevel: "danger", riskText: "Muy inestable por subluxación del carpo con el fragmento.", criteria: "Trazo articular parcial oblicuo por cizallamiento: Barton dorsal, Barton volar o estiloides radial (Chauffeur).", mgmt: "Suelen requerir reducción abierta y placa de sostén (volar o dorsal) para impedir subluxación del carpo.", svgKey: "fernandez-2" },
            { code: "Tipo III", label: "III · Compresión (Die-punch)", ao: "2R3C1–C3", riskLevel: "warn", riskText: "Impactación subcondral articular (escalón >= 2 mm = artrosis).", criteria: "Compresión axial de la superficie articular con hundimiento central o conminución en múltiples fragmentos.", mgmt: "Restaurar congruencia (escalón < 2 mm); con frecuencia requiere TAC y fijación volar +/- soporte suplementario.", svgKey: "fernandez-3" },
            { code: "Tipo IV", label: "IV · Avulsión (fx-luxación radiocarpiana)", ao: "2R3 + lux", riskLevel: "danger", riskText: "Inestabilidad ligamentaria grave de muñeca.", criteria: "Avulsión de estiloides radial o cubital asociada a luxación o subluxación completa radiocarpiana.", mgmt: "Reducción urgente, fijación de fragmentos óseos avulsionados y reparación ligamentaria.", svgKey: "fernandez-4" },
            { code: "Tipo V", label: "V · Alta energía / combinada", ao: "2R3C3", riskLevel: "danger", riskText: "Extensa conminución, lesión blanda o nervio mediano.", criteria: "Mecanismo combinado de alta energía (aplastamiento/moto) con extensión metafisodiafisaria y conminución severa.", mgmt: "Exploración neurovascular (mediano), fijación combinada o puente/fijador externo según piel.", svgKey: "fernandez-5" }
          ]
        },
        {
          id: "herbert",
          name: "Herbert y Fisher (escafoides)",
          bone: "Escafoides carpiano",
          region: "msup",
          ao: "AO/OTA 72 (carpo)",
          keywords: "escafoides tabaquera anatomica polo proximal cintura seudoartrosis avascular mano carpo",
          ref: "Herbert TJ, Fisher WE, JBJS Br 1984; AO/OTA.",
          subtypes: [
            { code: "Tipo A", label: "A · Aguda estable", ao: "72A / 72B1", riskLevel: "ok", riskText: "Buen pronóstico (~90–95 % consolidación con inmovilización).", criteria: "A1: fractura del tubérculo; A2: fractura incompleta de la cintura sin desplazamiento cortical.", mgmt: "Inmovilización con yeso antebraquipalmar (con o sin pulgar según protocolo) y control radiográfico; fijación percutánea en atletas.", svgKey: "herbert-a" },
            { code: "Tipo B", label: "B · Aguda inestable", ao: "72B2–B3", riskLevel: "danger", riskText: "Alto riesgo de seudoartrosis y necrosis avascular (sobre todo B3).", criteria: "B1: oblicua distal; B2: completa de cintura desplazada (> 1 mm o DISI); B3: polo proximal; B4: transescafo-perilunar; B5: conminuta.", mgmt: "Indicación habitual de osteosíntesis con tornillo canulado sin cabeza (especialmente cintura desplazada y polo proximal).", svgKey: "herbert-b" },
            { code: "Tipo C", label: "C · Retardo de consolidación", ao: "Retardo", riskLevel: "warn", riskText: "Resorción ósea en foco tras inmovilización inicial.", criteria: "Persistencia de línea de fractura y reabsorción quística sin esclerosis establecida (> 6–12 semanas).", mgmt: "Valoración por TAC; osteosíntesis con o sin injerto óseo.", svgKey: "herbert-c" },
            { code: "Tipo D", label: "D · Seudoartrosis establecida", ao: "No unión", riskLevel: "danger", riskText: "Riesgo de colapso en joroba (humpback) y artrosis SNAC.", criteria: "D1: unión fibrosa estable; D2: seudoartrosis inestable con esclerosis marginal, deformidad en flexión y quistes.", mgmt: "Injerto óseo estructural o vascularizado + tornillo de compresión (descartar necrosis avascular del polo proximal por RM).", svgKey: "herbert-d" }
          ]
        },
        {
          id: "tile",
          name: "Tile / Young-Burgess (anillo pélvico)",
          bone: "Pelvis (anillo pélvico)",
          region: "cadera",
          ao: "AO/OTA 61A · 61B · 61C",
          keywords: "pelvis libro abierto apc lc vs cizallamiento vertical sinfisis sacroiliaca choque hemorragia",
          ref: "Tile M, JBJS Br 1988; Young JW, Burgess AR 1990; AO/OTA 61 2018.",
          subtypes: [
            { code: "Tile A", label: "A · Estable", ao: "61A (1–3)", riskLevel: "ok", riskText: "Estabilidad rotacional y vertical intactas; bajo riesgo hemorrágico.", criteria: "Avulsiones (EIAS, tuberosidad isquiática), fractura de ala ilíaca o ramas púbicas unilaterales sin interrupción posterior del anillo.", mgmt: "Analgesia, descarga/deambulación asistida según dolor; descartar lesión oculta sacra en adulto mayor (TAC).", svgKey: "tile-a" },
            { code: "Tile B1", label: "B1 · Libro abierto (APC II)", ao: "61B2.3 / B1", riskLevel: "warn", riskText: "Rotacionalmente inestable (sínfisis > 2.5 cm), verticalmente estable.", criteria: "Compresión anteroposterior con diástasis púbica > 2.5 cm y ruptura de ligamentos sacroilíacos anteriores (ligamento posterior íntegro).", mgmt: "ATLS + sábana/faja pélvica centrada en trocánteres mayores si choque; fijación sinfisaria o fijador externo.", svgKey: "tile-b1" },
            { code: "Tile B2/B3", label: "B2–B3 · Compresión lateral", ao: "61B2.1 / B3", riskLevel: "warn", riskText: "Inestable en rotación interna (LC I–II); menos volumen pélvico aumentado.", criteria: "Impactación sacra ipsilateral o fractura en creciente del ilíaco + ramas púbicas homolaterales (B2) o contralaterales «asa de cubo» (B3).", mgmt: "Evaluar estabilidad bajo examen/TAC; NO cerrar con faja si comprime en exceso la compresión lateral severa.", svgKey: "tile-b2" },
            { code: "Tile C", label: "C · Inestable vertical y rotacional", ao: "61C (1–3)", riskLevel: "danger", riskText: "Choque hemorrágico potencialmente letal; lesión completa anterior + posterior.", criteria: "Cizallamiento vertical (VS) o mecanismo combinado: ruptura completa del complejo sacroilíaco posterior (ascenso hemipelvis > 1 cm).", mgmt: "Emergencia ATLS (transfusión masiva, faja/C-clamp, embolización o empaquetamiento preperitoneal); fijación posterior + anterior.", svgKey: "tile-c" }
          ]
        },
        {
          id: "garden",
          name: "Garden (cuello femoral)",
          bone: "Cadera (fractura intracapsular)",
          region: "cadera",
          ao: "AO/OTA 31B1–B3",
          keywords: "cadera cuello femoral subcapital intracapsular necrosis avascular valgo varo trabéculas hemiartroplastia",
          ref: "Garden RS, JBJS Br 1961; AAOS CPG Hip Fractures in Older Adults 2021.",
          rel: { label: "Abrir protocolo Cadera Adulto Mayor en Urgencias", type: "urg", target: "cadera" },
          subtypes: [
            { code: "Garden I", label: "I · Incompleta / impactada valgo", ao: "31B1.1", riskLevel: "ok", riskText: "Estable intrínsecamente (~5 % necrosis); vigilar inclinación posterior > 20°.", criteria: "Fractura incompleta de la cortical inferior o impactada en valgo; las trabéculas mediales forman ángulo > 160° en AP.", mgmt: "Fijación in situ con tornillos canulados (previene desplazamiento secundario). En adulto mayor muy frágil valorar perfil lateral (retroversión > 20°).", svgKey: "garden-1" },
            { code: "Garden II", label: "II · Completa no desplazada", ao: "31B1.2", riskLevel: "warn", riskText: "No desplazada, pero alta tasa de desplazamiento si no se fija.", criteria: "Trazo completo a través de todo el cuello femoral, sin pérdida de alineación de las trabéculas cefalocervicales (~160°).", mgmt: "Fijación urgente con tornillos canulados o DHS (joven o adulto mayor según perfil lateral y demanda).", svgKey: "garden-2" },
            { code: "Garden III", label: "III · Completa parcial en varo", ao: "31B2 / B3", riskLevel: "danger", riskText: "Riesgo alto de necrosis avascular (~20–30 %) y falla de osteosíntesis.", criteria: "Fractura completa con desplazamiento parcial; los fragmentos conservan contacto posterior pero las trabéculas cefálicas quedan en varo (< 160°).", mgmt: "Joven (< 60–65 años): reducción anatómica urgente y RAFI. Adulto mayor: hemiartroplastia o artroplastia total de cadera.", svgKey: "garden-3" },
            { code: "Garden IV", label: "IV · Desplazada completa", ao: "31B3", riskLevel: "danger", riskText: "Máximo riesgo de necrosis avascular y seudoartrosis en osteosíntesis.", criteria: "Pérdida total de contacto entre cuello y cabeza femoral; la cabeza rota libre en el acetábulo (las trabéculas parecen alinearse con el acetábulo).", mgmt: "Joven: reducción urgente anatómica + RAFI estable. Adulto mayor: artroplastia total (activo) o hemiartroplastia cementada.", svgKey: "garden-4" }
          ]
        },
        {
          id: "pauwels",
          name: "Pauwels (ángulo del cuello femoral)",
          bone: "Cadera (biomecánica de cizallamiento)",
          region: "cadera",
          ao: "AO/OTA 31B2 (1–3)",
          keywords: "cadera cuello verticalidad cizallamiento compresion adulto joven angulo pauwels",
          ref: "Pauwels F, 1935; Bartoníček J, Injury 2001; AO/OTA 31B2.",
          rel: { label: "Abrir protocolo Cadera Adulto Mayor en Urgencias", type: "urg", target: "cadera" },
          subtypes: [
            { code: "Tipo I", label: "I · Ángulo < 30°", ao: "31B2.1", riskLevel: "ok", riskText: "Fuerzas de compresión favorecen la consolidación; baja tasa de falla.", criteria: "Ángulo entre la línea de fractura y la horizontal < 30° en radiografía AP en rotación neutra.", mgmt: "Tornillos canulados en triángulo invertido brindan excelente compresión.", svgKey: "pauwels-1" },
            { code: "Tipo II", label: "II · Ángulo 30°–50°", ao: "31B2.2", riskLevel: "warn", riskText: "Estrés mixto de compresión y cizallamiento moderado.", criteria: "Ángulo entre la línea de fractura y la horizontal entre 30° y 50°.", mgmt: "Requiere reducción anatómica y fijación antirrotacional precisa (3 tornillos canulados o DHS + tornillo antirrotacional).", svgKey: "pauwels-2" },
            { code: "Tipo III", label: "III · Ángulo > 50° (vertical)", ao: "31B2.3", riskLevel: "danger", riskText: "Cizallamiento intenso; alta tasa de colapso en varo y seudoartrosis.", criteria: "Trazo casi vertical (> 50° respecto a la horizontal), típico de alta energía en pacientes jóvenes.", mgmt: "Tornillos canulados solos tienen mayor falla: preferir DHS + tornillo antirrotacional o placa de sostén medial en jóvenes.", svgKey: "pauwels-3" }
          ]
        },
        {
          id: "ao31a",
          name: "AO/OTA 31A / Tronzo (trocantéreas)",
          bone: "Fémur proximal (extracapsular)",
          region: "cadera",
          ao: "AO/OTA 31A1 · 31A2 · 31A3",
          keywords: "cadera intertrocanterica pertrocanterica subtrocanterica tronzo oblicuidad inversa calcar pared lateral",
          ref: "Meinberg EG et al., AO/OTA Compendium 2018; Tronzo RG, Orthop Clin North Am 1974; AAOS CPG 2021.",
          rel: { label: "Abrir protocolo Cadera Adulto Mayor en Urgencias", type: "urg", target: "cadera" },
          subtypes: [
            { code: "31A1", label: "31A1 · Pertrocantérea simple (Tronzo I–II)", ao: "31A1.1–A1.3", riskLevel: "ok", riskText: "Estable; pared lateral íntegra (> 20.5 mm) y soporte posteromedial.", criteria: "Fractura simple en 2 partes desde trocánter mayor a menor; sin fragmentación del trocánter menor ni pared lateral delgada.", mgmt: "DHS o clavo cefalomedular corto, con TAD < 25 mm. Movilización y apoyo precoz tras fijación estable.", svgKey: "ao31a-1" },
            { code: "31A2", label: "31A2 · Multifragmentaria (Tronzo III–IV)", ao: "31A2.2–A2.3", riskLevel: "warn", riskText: "Inestable medialmente; riesgo de colapso o cut-out si pared lateral débil.", criteria: "1 o más fragmentos intermedios (trocánter menor desprendido, conminución posteromedial) y posible adelgazamiento de pared lateral.", mgmt: "Clavo cefalomedular preferido frente a DHS aislado cuando hay inestabilidad medial/pared lateral < 20.5 mm; cuidar TAD < 25 mm.", svgKey: "ao31a-2" },
            { code: "31A3", label: "31A3 · Oblicuidad inversa / intertroc. transversa (Tronzo V)", ao: "31A3.1–A3.3", riskLevel: "danger", riskText: "Muy inestable; el trazo compromete la cortical lateral (DHS contraindicado).", criteria: "Trazo transverso o de oblicuidad inversa que sale por debajo de la cresta del vasto externo (ruptura completa de pared lateral).", mgmt: "Clavo cefalomedular largo o corto bloqueado; evitar DHS estándar por deslizamiento lateral no controlado.", svgKey: "ao31a-3" }
          ]
        },
        {
          id: "pipkin",
          name: "Pipkin (cabeza femoral)",
          bone: "Cabeza femoral (asociada a luxación posterior)",
          region: "cadera",
          ao: "AO/OTA 31C1–C2",
          keywords: "cadera cabeza femoral fovea ligamento redondo luxacion posterior acetabulo ciatico",
          ref: "Pipkin G, JBJS Am 1957; AO/OTA 31C.",
          subtypes: [
            { code: "Tipo I", label: "I · Inferior a la fóvea", ao: "31C1.1", riskLevel: "ok", riskText: "No afecta la zona principal de carga.", criteria: "Fractura de cabeza femoral inferior al ligamento redondo (fóvea) tras luxación posterior de cadera.", mgmt: "Reducción cerrada urgente (< 6 h) + TAC postreducción; conservador si congruente o excisión/fijación si interpone.", svgKey: "pipkin-1" },
            { code: "Tipo II", label: "II · Superior a la fóvea", ao: "31C1.2", riskLevel: "warn", riskText: "Compromete superficie de carga; riesgo de artrosis y necrosis.", criteria: "El trazo involucra la porción cefálica superior a la fóvea (área de soporte de peso).", mgmt: "Reducción anatómica y fijación interna con tornillos sin cabeza hundidos bajo cartílago (salvo desplazamiento mínimo < 1 mm).", svgKey: "pipkin-2" },
            { code: "Tipo III", label: "III · Tipo I/II + cuello femoral", ao: "31C1/C2 + 31B", riskLevel: "danger", riskText: "Mayor riesgo de necrosis avascular (> 50 %); riesgo de fractura iatrogénica al reducir.", criteria: "Cualquier fractura de cabeza femoral combinada con fractura ipsilateral del cuello femoral.", mgmt: "Cuidado extremo en reducción cerrada (considerar abierta directa); joven: RAFI anatómica; mayor: artroplastia.", svgKey: "pipkin-3" },
            { code: "Tipo IV", label: "IV · Tipo I/II + ceja acetabular", ao: "31C + 62A1", riskLevel: "danger", riskText: "Inestabilidad persistente de cadera si ceja > 20–25 %.", criteria: "Fractura de cabeza femoral asociada a fractura de pared o ceja posterior del acetábulo.", mgmt: "Reconstrucción quirúrgica de la pared posterior acetabular + fijación o excisión del fragmento cefálico según ubicación.", svgKey: "pipkin-4" }
          ]
        },
        {
          id: "schatzker",
          name: "Schatzker (meseta tibial)",
          bone: "Tibia proximal (platillos tibiales)",
          region: "rodilla",
          ao: "AO/OTA 41B1–C3",
          keywords: "rodilla meseta tibial platillo lateral medial depresion bicondilea compartimental poplitea",
          ref: "Schatzker J et al., Clin Orthop Relat Res 1979; Kfuri & Schatzker, Injury 2018.",
          subtypes: [
            { code: "Tipo I", label: "I · Cizallamiento lateral puro", ao: "41B1.1", riskLevel: "ok", riskText: "Trauma en valgo/axial; suele ocurrir en hueso denso joven.", criteria: "Separación (split) de la meseta tibial lateral sin hundimiento articular; vigilar atrapamiento del menisco lateral.", mgmt: "Reducción anatómica (descartar menisco interpuesto) y tornillos canulados percutáneos o placa lateral.", svgKey: "schatzker-1" },
            { code: "Tipo II", label: "II · Cizallamiento + hundimiento lateral", ao: "41B3.1", riskLevel: "warn", riskText: "Tipo más frecuente; el escalón > 2–3 mm genera gonartrosis.", criteria: "Split del platillo lateral combinado con depresión osteocondral subyacente (hueso más osteopénico).", mgmt: "Elevación del fragmento hundido desde ventana cortical, relleno con injerto/sustituto óseo y placa lateral bloqueada.", svgKey: "schatzker-2" },
            { code: "Tipo III", label: "III · Hundimiento central lateral puro", ao: "41B2.1", riskLevel: "warn", riskText: "Cortical lateral intacta; suele requerir TAC para medir hundimiento.", criteria: "Depresión aislada de la superficie articular lateral sin cuña cortical separada.", mgmt: "Elevación mediante ventana ósea metafisaria + soporte óseo; si depresión mínima y rodilla estable en anciano, valorar manejo conservador.", svgKey: "schatzker-3" },
            { code: "Tipo IV", label: "IV · Platillo medial", ao: "41B1.3 / B3.3", riskLevel: "danger", riskText: "Alta energía: vigilar luxación de rodilla, arteria poplítea y nervio peroneo.", criteria: "Cizallamiento o hundimiento de la meseta medial (frecuente extensión hacia espinas tibiales).", mgmt: "Siempre descartar lesión vascular (índice tobillo-brazo / angiotac) y compartimental; placa de sostén posteromedial/medial.", svgKey: "schatzker-4" },
            { code: "Tipo V", label: "V · Bicondílea", ao: "41C1–C2", riskLevel: "danger", riskText: "Alta energía con continuidad metafisodiafisaria parcial; riesgo partes blandas.", criteria: "Compromiso de ambos platillos (medial y lateral) manteniendo alguna continuidad entre metáfisis y diáfisis.", mgmt: "Fijador externo temporal si edema/flictenas («span-scan-plan»), luego doble placa (posteromedial + anterolateral).", svgKey: "schatzker-5" },
            { code: "Tipo VI", label: "VI · Disociación metafisodiafisaria", ao: "41C3", riskLevel: "danger", riskText: "Altísimo riesgo de síndrome compartimental, necrosis cutánea e infección.", criteria: "Fractura de meseta tibial con separación completa transversal/conminuta entre el bloque articular y la diáfisis.", mgmt: "Vigilancia compartimental estricta, fijación externa en puente inicial en 2 tiempos, seguida de doble placa o fijador circular.", svgKey: "schatzker-6" }
          ]
        },
        {
          id: "ao33",
          name: "AO/OTA 33 (fémur distal)",
          bone: "Fémur distal (supracondílea / intercondílea)",
          region: "rodilla",
          ao: "AO/OTA 33A · 33B · 33C",
          keywords: "rodilla femur distal supracondilea intercondilea hoffa condilo poplitea",
          ref: "Meinberg EG et al., AO/OTA Compendium 2018.",
          subtypes: [
            { code: "33A", label: "33A · Extraarticular (supracondílea)", ao: "33A1–A3", riskLevel: "warn", riskText: "Deformidad en recurvatum/varo por tracción de gastrocnemios.", criteria: "Trazo metafisario o supracondíleo por encima de los cóndilos femorales, sin compromiso de la tróclea o escotadura.", mgmt: "Placa lateral bloqueada o clavo retrógrado femoral; explorar pulsos distales (arteria femoral superficial/poplítea).", svgKey: "ao33-a" },
            { code: "33B", label: "33B · Articular parcial (unicondílea / Hoffa)", ao: "33B1–B3", riskLevel: "warn", riskText: "Requiere TAC (la fractura coronal de Hoffa 33B3 pasa inadvertida en AP).", criteria: "Compromete un cóndilo: lateral sagital (B1), medial sagital (B2) o plano coronal posterior (Hoffa, B3).", mgmt: "Reducción anatómica abierta y fijación con tornillos de compresión AP o placa de sostén; movilización precoz.", svgKey: "ao33-b" },
            { code: "33C", label: "33C · Articular completa (supra e intercondílea)", ao: "33C1–C3", riskLevel: "danger", riskText: "Alta energía o fragilidad extrema; riesgo de rigidez y falla si conminución medial.", criteria: "Trazo en T o Y que separa ambos cóndilos entre sí y de la diáfisis femoral (C3 = conminución articular + metafisaria).", mgmt: "Reconstrucción articular anatómica primero + placa lateral (considerar doble placa o clavo-placa en conminución medial).", svgKey: "ao33-c" }
          ]
        },
        {
          id: "ruedi",
          name: "Rüedi-Allgöwer (pilón tibial)",
          bone: "Tibia distal (plafond tibial)",
          region: "rodilla",
          ao: "AO/OTA 43B · 43C",
          keywords: "pilon plafond tibia distal carga axial alta energia partes blandas flictenas",
          ref: "Rüedi TP, Allgöwer M, Injury 1969; Meinberg EG et al., AO/OTA 43 2018.",
          subtypes: [
            { code: "Tipo I", label: "I · Fisura sin desplazamiento", ao: "43B1 / C1", riskLevel: "ok", riskText: "Articulación congruente; mínimo riesgo si se respeta el tejido blando.", criteria: "Fractura intraarticular del plafond tibial sin desplazamiento significativo ni impactación articular.", mgmt: "Inmovilización inicial; fijación poco invasiva o manejo conservador muy seleccionado según estabilidad.", svgKey: "ruedi-1" },
            { code: "Tipo II", label: "II · Desplazada sin conminución severa", ao: "43C1–C2", riskLevel: "warn", riskText: "Incongruencia articular; riesgo alto cutáneo si se opera precozmente con edema.", criteria: "Trazo intraarticular con desplazamiento de fragmentos del pilón, pero sin pulverización articular ni impactación grave.", mgmt: "Protocolo en 2 tiempos si piel comprometida (fijador externo en delta); TAC previa para planear corredores quirúrgicos.", svgKey: "ruedi-2" },
            { code: "Tipo III", label: "III · Conminución e impactación severa", ao: "43C3", riskLevel: "danger", riskText: "Riesgo máximo de necrosis cutánea, infección y artrosis postraumática.", criteria: "Alta energía axial con multifragmentación metafisaria, impactación central del plafond y severa lesión de partes blandas.", mgmt: "Fijador externo spanning inmediato + elevación hasta aparición de arruga cutánea (~7–21 días), luego RAFI guiada por TAC.", svgKey: "ruedi-3" }
          ]
        },
        {
          id: "weber",
          name: "Danis-Weber (tobillo)",
          bone: "Peroné distal respecto a la sindesmosis",
          region: "tobillo",
          ao: "AO/OTA 44A · 44B · 44C",
          keywords: "tobillo perone sindesmosis maleolo lateral weber maisonneuve claro medial",
          ref: "Danis R 1949; Weber BG 1966; Meinberg EG et al., AO/OTA 44 2018.",
          rel: { label: "Aplicar Reglas de Ottawa de Tobillo en Urgencias", type: "urg", target: "ottawa" },
          subtypes: [
            { code: "Weber A", label: "A · Infrasindesmal", ao: "44A (1–3)", riskLevel: "ok", riskText: "Sindesmosis íntegra; estable salvo avulsión medial asociada.", criteria: "Fractura del peroné por debajo del plafond tibial (inferior a la sindesmosis), usualmente por avulsión en inversión.", mgmt: "Aislada con espacio claro medial normal (< 4 mm): bota / yeso y carga protegida. Descartar lesión medial.", svgKey: "weber-a" },
            { code: "Weber B", label: "B · Transindesmal", ao: "44B (1–3)", riskLevel: "warn", riskText: "Sindesmosis íntegra o parcialmente lesionada (~50 %); evaluar estabilidad medial.", criteria: "Trazo espiroideo/oblicuo en el peroné a nivel de la sindesmosis (inicia en el plafond y sube posterosuperior).", mgmt: "Si espacio claro medial < 4 mm y sin dolor medial ni prueba de estrés positiva: estable (conservador). Inestable o bimaleolar: RAFI.", svgKey: "weber-b" },
            { code: "Weber C", label: "C · Suprasindesmal", ao: "44C (1–3)", riskLevel: "danger", riskText: "Inestable: ruptura casi constante de sindesmosis y deltoideo/maléolo medial.", criteria: "Fractura diafisaria del peroné por encima de la sindesmosis (incluye C3 = Maisonneuve proximal si lesión deltoidea/medial).", mgmt: "Siempre palpar peroné proximal si hay dolor medial sin trazo distal. Fijación anatómica de peroné + fijación sindesmal si inestable.", svgKey: "weber-c" }
          ]
        },
        {
          id: "lauge",
          name: "Lauge-Hansen (mecanismo de tobillo)",
          bone: "Tobillo (posición del pie + fuerza deformante)",
          region: "tobillo",
          ao: "Equivalencia 44A–C",
          keywords: "tobillo ser sad per pab supinacion pronacion rotacion externa aduccion abduccion deltoideo",
          ref: "Lauge-Hansen N, Arch Surg 1950; BOAST Ankle Fractures.",
          rel: { label: "Aplicar Reglas de Ottawa de Tobillo en Urgencias", type: "urg", target: "ottawa" },
          subtypes: [
            { code: "SER", label: "SER · Supinación-Rotación Externa (I–IV)", ao: "44B (~85 %)", riskLevel: "warn", riskText: "Más común. SER II suele ser estable; SER IV es equivalente bimaleolar inestable.", criteria: "Secuencia: I lig. tibiofibular anterior -> II peroné oblicuo transindesmal -> III maléolo posterior -> IV maléolo medial o lig. deltoideo.", mgmt: "Diferenciar SER II (estable) de SER IV (inestable): evaluar dolor medial o Rx de estrés gravitacional antes de elegir yeso vs RAFI.", svgKey: "lauge-ser" },
            { code: "SAD", label: "SAD · Supinación-Aducción (I–II)", ao: "44A", riskLevel: "warn", riskText: "Vigilar impactación osteocondral del plafond medial en SAD II.", criteria: "Secuencia: I avulsión infrasindesmal de peroné o LCL -> II fractura casi vertical del maléolo medial.", mgmt: "En SAD II, revisar techo tibial medial en TAC por posible hundimiento marginal; fijar maléolo medial con tornillos paralelos al plafond.", svgKey: "lauge-sad" },
            { code: "PER", label: "PER · Pronación-Rotación Externa (I–IV)", ao: "44C", riskLevel: "danger", riskText: "Altamente inestable; ruptura sindesmal y membrana interósea.", criteria: "Secuencia: I deltoideo/maléolo medial -> II lig. tibiofibular anterior -> III peroné alto suprasindesmal -> IV lig. posterior.", mgmt: "Requiere reducción anatómica quirúrgica, restauración de longitud del peroné y estabilización sindesmal.", svgKey: "lauge-per" },
            { code: "PAB", label: "PAB · Pronación-Abducción (I–III)", ao: "44B / 44C", riskLevel: "danger", riskText: "Inestable; trazo transverso o conminución lateral por compresión.", criteria: "Secuencia: I maléolo medial/deltoideo -> II sindesmosis anterior/posterior -> III peroné transverso o conminuto en valgo a nivel o sobre sindesmosis.", mgmt: "Reducción y osteosíntesis estable (placa en peroné para restaurar longitud y eje valgo + fijación medial).", svgKey: "lauge-pab" }
          ]
        },
        {
          id: "sanders",
          name: "Sanders (calcáneo en TC)",
          bone: "Calcáneo (carilla subastragalina posterior)",
          region: "tobillo",
          ao: "AO/OTA 82C1–C3",
          keywords: "calcaneo talon tc coronal boehler bohler subastragalina caida altura",
          ref: "Sanders R et al., Clin Orthop Relat Res 1993; AO/OTA 82.",
          subtypes: [
            { code: "Tipo I", label: "I · No desplazada", ao: "82C (no despl.)", riskLevel: "ok", riskText: "Pronóstico favorable; congruencia subastragalina conservada.", criteria: "Fractura intraarticular del calcáneo (sin importar el número de líneas) con desplazamiento < 2 mm en TC coronal.", mgmt: "Manejo conservador: descarga, elevación, compresión elástica/hielo y movilización subtalar temprana sin apoyo.", svgKey: "sanders-1" },
            { code: "Tipo II", label: "II · 2 fragmentos (1 trazo)", ao: "82C1–C2", riskLevel: "warn", riskText: "Subtipos A (lat.), B (central), C (medial). Buen resultado con RAFI.", criteria: "1 trazo articular desplazado (>= 2 mm) que divide la carilla posterior en 2 fragmentos (en el corte TC más ancho del sustentáculo).", mgmt: "RAFI (abordaje del seno del tarso o lateral extendido) tras ceder edema; restaurar ángulo de Böhler y altura.", svgKey: "sanders-2" },
            { code: "Tipo III", label: "III · 3 fragmentos (2 trazos)", ao: "82C2", riskLevel: "danger", riskText: "Fragmento central hundido; mayor riesgo de artrosis subastragalina.", criteria: "2 líneas articulares desplazadas que crean 3 fragmentos articulares con depresión central (IIIAB, IIIAC o IIIBC).", mgmt: "Reducción quirúrgica precisa una vez desinflamada la piel (signo de la arruga) y profilaxis de necrosis de colgajo; valorar tabaquismo/DM.", svgKey: "sanders-3" },
            { code: "Tipo IV", label: "IV · >= 4 fragmentos (conminuta)", ao: "82C3", riskLevel: "danger", riskText: "Muy alto riesgo de artrosis dolorosa y secuelas funcionales.", criteria: "Conminución articular grave con >= 3 trazos (>= 4 fragmentos desplazados) en la carilla subastragalina posterior.", mgmt: "Valorar artrodesis subastragalina primaria o reconstrucción para recuperar forma del retropié; siempre descartar compartimental del pie.", svgKey: "sanders-4" }
          ]
        },
        {
          id: "hawkins",
          name: "Hawkins / Canale-Kelly (cuello de astrágalo)",
          bone: "Astrágalo (vascularización retrógrada)",
          region: "tobillo",
          ao: "AO/OTA 81.2",
          keywords: "astragalo talo cuello necrosis avascular hawkins signo subastragalina tibiotalar",
          ref: "Hawkins LG, JBJS Am 1970; Canale ST, Kelly FB, JBJS Am 1978.",
          subtypes: [
            { code: "Tipo I", label: "I · No desplazada", ao: "81.2A", riskLevel: "ok", riskText: "Riesgo de necrosis avascular ~0–13 %; 1 fuente vascular alterada.", criteria: "Fractura vertical del cuello del astrágalo sin desplazamiento ni subluxación articular; congruencia tibiotalar y subtalar intacta.", mgmt: "Descartar desplazamiento mínimo con TAC; yeso sin apoyo (o fijación percutánea si se busca movilización precoz).", svgKey: "hawkins-1" },
            { code: "Tipo II", label: "II · Subluxación subastragalina", ao: "81.2B", riskLevel: "danger", riskText: "Riesgo de necrosis avascular ~20–50 %. Urgencia quirúrgica de reducción.", criteria: "Fractura del cuello desplazada con subluxación o luxación de la articulación subastragalina (articulación tibiotalar aún reducida).", mgmt: "Reducción urgente para aliviar piel y vasos del seno del tarso, seguida de fijación anatómica (doble abordaje o tornillos).", svgKey: "hawkins-2" },
            { code: "Tipo III", label: "III · Luxación subastragalina y tibiotalar", ao: "81.2C", riskLevel: "danger", riskText: "Riesgo de necrosis avascular ~70–100 %; amenaza cutánea severa.", criteria: "Cuerpo del astrágalo luxado fuera de la mortaja tibiotalar y de la subastragalina (habitualmente desplazado posteromedial).", mgmt: "Emergencia ortopédica: reducción urgente (abierta si es irreductible) por necrosis cutánea y lesión tibial posterior; RAFI anatómica.", svgKey: "hawkins-3" },
            { code: "Tipo IV", label: "IV · Tipo III + luxación talonavicular", ao: "81.2C (Canale)", riskLevel: "danger", riskText: "Riesgo de necrosis avascular cercano al 100 % y lesión condral extensa.", criteria: "Agregado de Canale y Kelly (1978): cuerpo luxado de subtalar y tibiotalar + subluxación/luxación talonavicular.", mgmt: "Reducción abierta urgente + osteosíntesis estable. Buscar signo de Hawkins (osteopenia subcondral a las 6–8 sem) como dato de viabilidad.", svgKey: "hawkins-4" }
          ]
        },
        {
          id: "myerson",
          name: "Myerson / Quenu-Küss (Lisfranc)",
          bone: "Articulación tarsometatarsiana (pie medio)",
          region: "tobillo",
          ao: "AO/OTA 80D / 87",
          keywords: "pie lisfranc tarsometatarsiana fleck sign metatarsiano cuña medial diastasis compartimental",
          ref: "Myerson MS et al., Foot Ankle 1986; Quenu E, Küss G 1909.",
          subtypes: [
            { code: "Tipo A", label: "A · Incongruencia total", ao: "80D (total)", riskLevel: "danger", riskText: "Desplazamiento completo en una dirección; vigilar síndrome compartimental del pie.", criteria: "Todos los metatarsianos (1.° a 5.°) desplazados en bloque (homolateral lateral o dorsal/plantar) respecto al tarso.", mgmt: "Urgencia por edema y riesgo compartimental: reducción urgente + fijación temporal o RAFI/artrodesis primaria según lesión ligamentaria.", svgKey: "lisfranc-a" },
            { code: "Tipo B1", label: "B1 · Parcial medial", ao: "80D (medial)", riskLevel: "warn", riskText: "Inestabilidad de columna medial; paso > 2 mm = cirugía.", criteria: "Desplazamiento aislado del 1.er metatarsiano (o columna medial) medialmente; frecuente signo de fleck en 2.º MTF.", mgmt: "Evaluar Rx en carga o estrés/TAC si duda; reducción anatómica y fijación del complejo medial.", svgKey: "lisfranc-b1" },
            { code: "Tipo B2", label: "B2 · Parcial lateral", ao: "80D (lateral)", riskLevel: "warn", riskText: "Columna media/lateral afectada; requiere congruencia anatómica.", criteria: "Desplazamiento lateral de uno o más radios del 2.º al 5.º metatarsiano sin desplazamiento del 1.º.", mgmt: "RAFI anatómica de columnas media/medial con tornillos o placas puente; agujas K en columnas laterales (4.º–5.º).", svgKey: "lisfranc-b2" },
            { code: "Tipo C1/C2", label: "C1–C2 · Divergente", ao: "80D (divergente)", riskLevel: "danger", riskText: "Alta energía; máximo compromiso vascular y de partes blandas.", criteria: "El 1.er metatarsiano se desplaza medialmente mientras los radios laterales se desplazan lateralmente (C1 parcial, C2 total).", mgmt: "Reducción urgente, vigilancia compartimental del pie y reconstrucción en cuanto el estado cutáneo lo permita.", svgKey: "lisfranc-c" }
          ]
        },
        {
          id: "salter",
          name: "Salter-Harris (fisis pediátrica · SALTR)",
          bone: "Cartílago de crecimiento en niños",
          region: "pedia",
          ao: "AO Pediátrica (E1–E9)",
          keywords: "pediatria niño fisis placa crecimiento saltr epifisiolisis thurstan holland epifisis metafisis",
          ref: "Salter RB, Harris WR, JBJS Am 1963; Rang M (Tipo VI).",
          subtypes: [
            { code: "Tipo I", label: "I · S — Straight across (a través de fisis)", ao: "E1", riskLevel: "ok", riskText: "Muy bajo riesgo de cierre fisario si reducción suave.", criteria: "Separación pura a través de la zona hipertrófica de la fisis sin fractura ósea en epífisis ni metáfisis (Rx puede ser normal).", mgmt: "Sospechar clínicamente ante dolor puntual en la fisis con Rx normal. Inmovilización o reducción cerrada suave (evitar intentos repetidos).", svgKey: "salter-1" },
            { code: "Tipo II", label: "II · A — Above (fisis + metáfisis)", ao: "E2", riskLevel: "ok", riskText: "Más frecuente (~75 %); pronóstico usualmente favorable.", criteria: "El trazo cruza la fisis y sale hacia la metáfisis dejando el signo triangular de Thurston-Holland.", mgmt: "Reducción cerrada cuidadosa (el periostio del lado de Thurston-Holland ayuda a reducir y estabilizar) + yeso; vigilancia de crecimiento.", svgKey: "salter-2" },
            { code: "Tipo III", label: "III · L — Lower (fisis + epífisis)", ao: "E3", riskLevel: "warn", riskText: "Intraarticular: requiere reducción anatómica (escalón < 1–2 mm).", criteria: "El trazo corre por la fisis y atraviesa verticalmente la epífisis hasta el espacio articular (ej. fractura de Tillaux).", mgmt: "Reducción anatómica abierta o percutánea si desplazamiento >= 2 mm, con implantes paralelos que eviten cruzar la fisis.", svgKey: "salter-3" },
            { code: "Tipo IV", label: "IV · T — Through everything (metáfisis + fisis + epífisis)", ao: "E4", riskLevel: "danger", riskText: "Alto riesgo de puente óseo fisario, acortamiento o deformidad angular.", criteria: "Trazo vertical completo que atraviesa metáfisis, placa fisaria y epífisis hacia la articulación (ej. cóndilo lateral humeral).", mgmt: "Reducción anatómica abierta y fijación interna con pines/tornillos paralelos a la fisis sin cruzar el cartílago; seguimiento hasta cierre fisario.", svgKey: "salter-4" },
            { code: "Tipo V", label: "V · R — Rammed / Crush (aplastamiento)", ao: "E5", riskLevel: "danger", riskText: "Diagnóstico frecuentemente retrospectivo; altísimo riesgo de epifisiodesis prematura.", criteria: "Compresión axial grave que destruye la capa germinal de la fisis; Rx inicial puede parecer normal o con pinzamiento fisario.", mgmt: "Descarga inmediata y seguimiento radiográfico seriado a largo plazo para detectar precozmente barras fisarias.", svgKey: "salter-5" }
          ]
        },
        {
          id: "gartland",
          name: "Gartland (supracondílea pediátrica)",
          bone: "Húmero distal en niños (codo)",
          region: "pedia",
          ao: "AO Pediátrica 13-M/3.1",
          keywords: "niño pediatria supracondilea codo húmero pulso interoseo anterior mano palida",
          ref: "Gartland JJ 1959; Wilkins KE 1984; Leitch KK 2006; AAOS CPG.",
          rel: { label: "Abrir algoritmo Supracondílea en Urgencias", type: "urg", target: "supra" },
          subtypes: [
            { code: "Tipo I", label: "I · No desplazada", ao: "13-M/3.1 I", riskLevel: "ok", riskText: "Estable; línea humeral anterior cruza el tercio medio del capitellum.", criteria: "Sin desplazamiento ni rotación; signo de la almohadilla grasa posterior positivo puede ser el único hallazgo.", mgmt: "Yeso braquipalmar en flexión ~70–90° sin forzar circulación, vigilancia neurovascular y control Rx a la semana.", svgKey: "gartland-1" },
            { code: "Tipo IIA", label: "IIA · Desplazada sin rotación", ao: "13-M/3.1 II", riskLevel: "warn", riskText: "Cortical posterior íntegra; sin deformidad rotacional.", criteria: "Desplazamiento posterior leve/moderado con cortical posterior intacta y sin traslación/rotación; línea humeral anterior pasa anterior al capitellum.", mgmt: "Reducción cerrada y clavado percutáneo lateral (o yeso solo en casos muy seleccionados de ángulo de Baumann normal, según AAOS).", svgKey: "gartland-2a" },
            { code: "Tipo IIB", label: "IIB · Desplazada + rotación", ao: "13-M/3.1 II", riskLevel: "warn", riskText: "Inestabilidad rotacional; alto riesgo de cúbito varo si solo se pone yeso.", criteria: "Cortical posterior íntegra pero con deformidad rotacional o traslación evidente en AP/oblicua.", mgmt: "Reducción cerrada + fijación con 2–3 clavillos K laterales divergentes.", svgKey: "gartland-2b" },
            { code: "Tipo III", label: "III · Desplazamiento completo (sin contacto cortical)", ao: "13-M/3.1 III", riskLevel: "danger", riskText: "Riesgo alto de lesión de NIA (signo OK), arteria braquial y compartimental.", criteria: "Pérdida completa de contacto entre ambas corticales (habitualmente posteromedial = riesgo radial, o posterolateral = riesgo mediano/braquial).", mgmt: "Exploración vascular (pulso y mano tibia/rosada) y nerviosa previa. Reducción urgente + clavillos K. Si mano pálida/fría: exploración vascular inmediata.", svgKey: "gartland-3" },
            { code: "Tipo IV", label: "IV · Inestable multidireccional (Leitch)", ao: "13-M/3.1 IV", riskLevel: "danger", riskText: "Ruptura circunferencial del periostio (inestable en flexión y extensión).", criteria: "Hallazgo intraoperatorio (Leitch 2006): ausencia total de bisagra perióstica intacta, con inestabilidad en flexión y extensión.", mgmt: "Requiere técnica de joystick / fijación cuidadosa en quirófano con múltiples clavillos K laterales o cruzados protegiendo nervio cubital.", svgKey: "gartland-4" }
          ]
        },
        {
          id: "aospine",
          name: "AO Spine (columna toracolumbar)",
          bone: "Columna torácica y lumbar",
          region: "columna",
          ao: "AO Spine TLICS / A·B·C",
          keywords: "columna toracolumbar vertebra estallido compresion chance distraccion traslacion plc medula",
          ref: "Vaccaro AR et al., AO Spine Thoracolumbar Spine Injury Classification, Spine 2013.",
          subtypes: [
            { code: "A0–A1", label: "A0–A1 · Compresión menor / acuñamiento", ao: "Tipo A (A0–A1)", riskLevel: "ok", riskText: "Muro posterior intacto y PLC íntegro; mecánicamente estable.", criteria: "A0: apófisis transversa/espinosa; A1: acuñamiento de 1 platillo sin compromiso del muro posterior ni del complejo ligamentario posterior (PLC).", mgmt: "Exploración neurológica (ASIA). Si neurológicamente intacto y sin cifosis severa: manejo conservador con movilización precoz.", svgKey: "spine-a1" },
            { code: "A2–A4", label: "A2–A4 · Split / Estallido incompleto y completo", ao: "Tipo A (A2–A4)", riskLevel: "warn", riskText: "Compromiso del muro posterior en A3/A4; posible retropulsión al canal.", criteria: "A2: pincer/split en ambos platillos sin muro posterior; A3: estallido de 1 platillo + muro posterior; A4: estallido de ambos platillos + muro posterior.", mgmt: "TAC para medir retropulsión al canal y RM ante duda de PLC o déficit neurológico. Evaluar TLICS / manejo quirúrgico si PLC roto o déficit.", svgKey: "spine-a4" },
            { code: "Tipo B", label: "B1–B3 · Lesión de banda de tensión (Chance)", ao: "Tipo B (B1–B3)", riskLevel: "danger", riskText: "Inestable en flexión-distracción (B1/B2) o hiperextensión (B3).", criteria: "Falla de la banda de tensión: B1 disrupción ósea posterior (Chance óseo), B2 ruptura del PLC ligamentario posterior, B3 banda anterior.", mgmt: "Alto índice de sospecha en cinturón de seguridad (descartar trauma abdominal). Estabilización quirúrgica en B2 y la mayoría de B1/B3.", svgKey: "spine-b" },
            { code: "Tipo C", label: "C · Traslación / luxofractura", ao: "Tipo C", riskLevel: "danger", riskText: "Inestabilidad crítica en los 3 planos; altísimo riesgo medular.", criteria: "Desplazamiento o traslación en cualquier plano entre segmentos vertebrales adyacentes (disrupción anterior + posterior).", mgmt: "Inmovilización estricta en bloque, escala ASIA y estabilización/descompresión quirúrgica prioritaria.", svgKey: "spine-c" }
          ]
        },
        {
          id: "anderson",
          name: "Anderson y D'Alonzo (odontoides C2)",
          bone: "Axis (apófisis odontoides)",
          region: "columna",
          ao: "AO Spine C2 Odontoides",
          keywords: "cervical c2 odontoides axis cuello pseudartrosis halochaleco tornillo posterior",
          ref: "Anderson LD, D'Alonzo RT, JBJS Am 1974; Vaccaro AR, Spine.",
          rel: { label: "Abrir algoritmo Columna Cervical en Urgencias", type: "urg", target: "cervical" },
          subtypes: [
            { code: "Tipo I", label: "I · Punta oblicua de odontoides", ao: "C2 Odontoides I", riskLevel: "ok", riskText: "Estable casi siempre; descartar inestabilidad occipitoatloidea.", criteria: "Fractura oblicua por avulsión del ligamento alar en la punta proximal de la apófisis odontoides.", mgmt: "Collarín rígido 6–8 semanas una vez descartada disociación atlantooccipital mediante TAC/RM.", svgKey: "odont-1" },
            { code: "Tipo II", label: "II · Base / cuello de odontoides", ao: "C2 Odontoides II", riskLevel: "danger", riskText: "Más frecuente (~60 %) y mayor tasa de seudoartrosis (zona hipovascular).", criteria: "Trazo transversal u oblicuo en la unión de la odontoides con el cuerpo de C2 (sin extenderse a las masas articulares).", mgmt: "Inestable. Riesgo alto de no unión si > 5 mm desplazamiento, > 10° angulación o > 50 años: valorar tornillo anterior de odontoides o fusión posterior C1–C2.", svgKey: "odont-2" },
            { code: "Tipo III", label: "III · Cuerpo de C2", ao: "C2 Odontoides III", riskLevel: "warn", riskText: "Buen potencial de consolidación (~90 %) por hueso esponjoso.", criteria: "El trazo se extiende hacia el cuerpo esponjoso de C2 y puede comprometer las facetas articulares superiores.", mgmt: "Collarín cervical rígido o halo-chaleco si alineada; cirugía si desplazamiento severo, inestabilidad ligamentaria o falta de reducción.", svgKey: "odont-3" }
          ]
        }
      ];

      function clfNorm(s) {
        return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").trim();
      }

      function clfFilter(region, query) {
        const reg = region || "all";
        const q = clfNorm(query);
        return FRACTURE_CLASSIFICATIONS.filter((item) => {
          if (reg !== "all" && item.region !== reg) return false;
          if (!q) return true;
          const hay = clfNorm(
            item.name + " " + item.bone + " " + item.ao + " " + item.keywords + " " +
            item.subtypes.map((s) => s.code + " " + s.label + " " + s.ao + " " + s.criteria).join(" ")
          );
          return hay.indexOf(q) !== -1;
        });
      }

      // Esquemas SVG 100% offline con variables de tema Base44 (oscuro + claro)
      function clfRenderSvg(cls, sub) {
        const sk = (sub && sub.svgKey) || "";
        const bone = 'fill="var(--card-2)" stroke="var(--text-2)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"';
        const boneSub = 'fill="var(--inset)" stroke="var(--muted)" stroke-width="1.5" stroke-linejoin="round"';
        const fx = 'fill="none" stroke="var(--danger-ink)" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"';
        const fxFill = 'fill="var(--danger-bg)" stroke="var(--danger-ink)" stroke-width="2.2"';
        const ref = 'fill="none" stroke="var(--gold)" stroke-width="2" stroke-dasharray="4 3" stroke-linecap="round"';
        const refSolid = 'fill="var(--gold-soft)" stroke="var(--gold)" stroke-width="2"';
        const txt = 'font-family="var(--mono)" font-size="10.5" font-weight="700" fill="var(--text-2)"';
        const txtGold = 'font-family="var(--mono)" font-size="10.5" font-weight="700" fill="var(--gold)"';
        const txtDanger = 'font-family="var(--mono)" font-size="10.5" font-weight="700" fill="var(--danger-ink)"';
        let body = "";

        if (sk.startsWith("garden-") || sk.startsWith("pauwels-") || sk.startsWith("ao31a-") || sk.startsWith("pipkin-")) {
          // Fémur proximal + acetábulo
          const acetab = `<path d="M56 32 C38 48, 38 82, 58 96" fill="none" stroke="var(--muted)" stroke-width="4" stroke-linecap="round"/>`;
          if (sk === "garden-1") {
            body = acetab +
              `<g transform="translate(4,-4) rotate(-9 82 62)"><circle cx="80" cy="60" r="21" ${bone}/><path d="M98 54 L126 68 L116 90 L92 78" ${bone}/></g>` +
              `<path d="M116 68 L146 60 L152 152 L116 152 L118 94 Z" ${bone}/>` +
              `<line x1="86" y1="62" x2="134" y2="114" ${ref}/>` +
              `<path d="M106 54 L103 72" ${fx}/>` +
              `<text x="158" y="64" ${txtGold}>Valgo &gt;160°</text>` +
              `<text x="158" y="80" ${txt}>Incompleta</text>`;
          } else if (sk === "garden-2") {
            body = acetab +
              `<circle cx="80" cy="62" r="21" ${bone}/>` +
              `<path d="M97 54 L145 58 L152 152 L116 152 L116 92 L95 79 Z" ${bone}/>` +
              `<line x1="78" y1="64" x2="132" y2="116" ${ref}/>` +
              `<path d="M104 52 L98 84" ${fx}/>` +
              `<text x="158" y="64" ${txtGold}>160° alineado</text>` +
              `<text x="158" y="80" ${txtDanger}>Completa</text>`;
          } else if (sk === "garden-3") {
            body = acetab +
              `<g transform="rotate(24 80 62)"><circle cx="80" cy="62" r="21" ${bone}/><line x1="74" y1="64" x2="104" y2="62" ${ref}/></g>` +
              `<path d="M104 62 L146 58 L152 152 L116 152 L116 94 L100 84 Z" ${bone}/>` +
              `<path d="M101 50 L102 89" ${fx}/>` +
              `<text x="156" y="64" ${txtDanger}>Varo &lt;160°</text>` +
              `<text x="156" y="80" ${txt}>Contacto post.</text>`;
          } else if (sk === "garden-4") {
            body = acetab +
              `<circle cx="72" cy="58" r="21" ${bone}/>` +
              `<line x1="60" y1="58" x2="86" y2="58" ${ref}/>` +
              `<g transform="translate(10,-12)"><path d="M108 64 L146 56 L152 152 L116 152 L116 94 L104 86 Z" ${bone}/></g>` +
              `<path d="M98 46 L112 94" ${fx}/>` +
              `<text x="164" y="64" ${txtDanger}>Sin contacto</text>` +
              `<text x="164" y="80" ${txtDanger}>Alto riesgo AVN</text>`;
          } else if (sk.startsWith("pauwels-")) {
            const ang = sk === "pauwels-1" ? 24 : sk === "pauwels-2" ? 42 : 66;
            const rad = (ang * Math.PI) / 180;
            const x1 = 104 - Math.cos(rad) * 18, y1 = 69 + Math.sin(rad) * 18;
            const x2 = 104 + Math.cos(rad) * 18, y2 = 69 - Math.sin(rad) * 18;
            body = acetab +
              `<circle cx="80" cy="62" r="21" ${bone}/>` +
              `<path d="M97 54 L145 58 L152 152 L116 152 L116 92 L95 79 Z" ${bone}/>` +
              `<line x1="72" y1="88" x2="160" y2="88" ${ref}/>` +
              `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" ${fx}/>` +
              `<text x="158" y="62" ${txtDanger}>${ang}° cizalla</text>` +
              `<text x="158" y="80" ${txtGold}>Horizontal 0°</text>`;
          } else if (sk.startsWith("ao31a-")) {
            body = acetab +
              `<circle cx="80" cy="62" r="21" ${bone}/>` +
              `<path d="M97 54 L146 54 L152 152 L116 152 L116 94 L95 79 Z" ${bone}/>`;
            if (sk === "ao31a-1") {
              body += `<path d="M142 54 L115 98" ${fx}/><text x="158" y="68" ${txt}>Pared lat. íntegra</text>`;
            } else if (sk === "ao31a-2") {
              body += `<path d="M142 54 L115 98 M124 72 L134 106 L114 96" ${fx}/><polygon points="116,84 128,92 116,102" ${fxFill}/><text x="158" y="68" ${txtDanger}>Soporte medial roto</text>`;
            } else {
              body += `<path d="M114 78 L153 108" ${fx}/><text x="158" y="68" ${txtDanger}>Oblicuidad inversa</text><text x="158" y="84" ${txtDanger}>Pared lat. rota</text>`;
            }
          } else {
            // Pipkin
            body = `<path d="M56 26 C34 45, 34 86, 58 102" fill="none" stroke="var(--muted)" stroke-width="4" stroke-linecap="round"/>` +
              `<circle cx="84" cy="62" r="22" ${bone}/>` +
              `<circle cx="66" cy="64" r="3.5" fill="var(--gold)"/>` +
              `<path d="M102 54 L146 56 L152 152 L116 152 L116 94 L100 82 Z" ${bone}/>`;
            if (sk === "pipkin-1") body += `<path d="M65 72 L94 84" ${fx}/><text x="156" y="64" ${txt}>Inf. a fóvea</text>`;
            else if (sk === "pipkin-2") body += `<path d="M68 48 L96 74" ${fx}/><text x="156" y="64" ${txtDanger}>Zona de carga</text>`;
            else if (sk === "pipkin-3") body += `<path d="M68 50 L96 74 M112 52 L106 86" ${fx}/><text x="156" y="64" ${txtDanger}>Cabeza + cuello</text>`;
            else body += `<path d="M68 50 L96 74 M42 32 L58 46" ${fx}/><text x="156" y="64" ${txtDanger}>+ Ceja acetabular</text>`;
          }
        } else if (sk.startsWith("schatzker-")) {
          // Tibia proximal (platillo lateral izq, medial der) + peroné izq
          body = `<path d="M64 76 L72 154 M52 72 C52 60, 72 60, 72 74" ${boneSub}/>` +
            `<path d="M78 46 L184 46 C192 46, 194 64, 178 78 L168 96 L166 154 L98 154 L96 96 L82 78 C70 64, 72 46, 78 46 Z" ${bone}/>` +
            `<text x="80" y="36" ${txt}>Lat</text><text x="166" y="36" ${txt}>Med</text>`;
          if (sk === "schatzker-1") body += `<path d="M106 45 L88 94" ${fx}/><text x="192" y="72" ${txt}>Split lateral</text>`;
          else if (sk === "schatzker-2") body += `<path d="M108 45 L88 94" ${fx}/><rect x="88" y="48" width="22" height="14" rx="2" ${fxFill}/><text x="192" y="72" ${txtDanger}>Split + hundim.</text>`;
          else if (sk === "schatzker-3") body += `<path d="M88 46 Q104 68 120 46" ${fxFill}/><text x="192" y="72" ${txt}>Hundimiento puro</text>`;
          else if (sk === "schatzker-4") body += `<path d="M142 45 L168 106" ${fx}/><text x="192" y="72" ${txtDanger}>Platillo medial</text>`;
          else if (sk === "schatzker-5") body += `<path d="M108 45 L92 104 M148 45 L168 104" ${fx}/><text x="192" y="72" ${txtDanger}>Bicondílea</text>`;
          else body += `<path d="M106 45 L92 98 M150 45 L168 98 M92 104 L168 112" ${fx}/><text x="192" y="72" ${txtDanger}>Disociación M-D</text>`;
        } else if (sk.startsWith("ao33-")) {
          // Fémur distal
          body = `<path d="M108 20 L152 20 L156 84 C172 94, 174 134, 152 138 C138 140, 134 128, 130 124 C126 128, 122 140, 108 138 C86 134, 88 94, 104 84 Z" ${bone}/>`;
          if (sk === "ao33-a") body += `<path d="M104 68 L156 82" ${fx}/><text x="176" y="76" ${txt}>Extraarticular</text>`;
          else if (sk === "ao33-b") body += `<path d="M100 78 L116 136" ${fx}/><line x1="94" y1="108" x2="132" y2="108" ${ref}/><text x="176" y="76" ${txt}>Cóndilo / Hoffa</text>`;
          else body += `<path d="M103 74 L157 74 M130 74 L130 124 M114 86 L146 102" ${fx}/><text x="174" y="76" ${txtDanger}>Supraintercond.</text>`;
        } else if (sk.startsWith("ruedi-")) {
          // Pilón tibial + astrágalo abajo
          body = `<path d="M62 24 L74 24 L78 116 L60 116 Z" ${boneSub}/>` +
            `<path d="M102 22 L148 22 L154 88 L170 116 L96 116 L102 88 Z" ${bone}/>` +
            `<rect x="96" y="124" width="66" height="28" rx="10" ${boneSub}/>`;
          if (sk === "ruedi-1") body += `<path d="M128 76 L128 116" ${fx}/><text x="176" y="74" ${txt}>Sin desplazar</text>`;
          else if (sk === "ruedi-2") body += `<path d="M104 68 L128 116 M148 64 L128 116" ${fx}/><text x="176" y="74" ${txt}>Desplazada</text>`;
          else body += `<path d="M102 58 L154 80 M116 64 L110 116 M138 72 L146 116 M108 94 L148 94" ${fx}/><text x="176" y="74" ${txtDanger}>Impactación</text>`;
        } else if (sk.startsWith("weber-") || sk.startsWith("lauge-")) {
          // Tobillo AP: peroné izq, tibia centro-der, astrágalo abajo, sindesmosis dorada
          body = `<path d="M106 20 L158 20 L166 114 L182 126 L168 134 L152 108 L108 108 Z" ${bone}/>` +
            `<path d="M72 20 L88 20 L92 132 L72 134 Z" ${bone}/>` +
            `<rect x="104" y="114" width="54" height="34" rx="9" ${boneSub}/>` +
            `<rect x="86" y="88" width="24" height="16" rx="3" ${refSolid}/>` +
            `<text x="186" y="99" ${txtGold}>Sindesmosis</text>`;
          if (sk === "weber-a" || sk === "lauge-sad") {
            body += `<path d="M70 118 L93 116" ${fx}/>`;
            if (sk === "lauge-sad") body += `<path d="M158 96 L172 130" ${fx}/><text x="186" y="122" ${txt}>Med. vertical</text>`;
            else body += `<text x="186" y="122" ${txt}>Bajo plafond</text>`;
          } else if (sk === "weber-b" || sk === "lauge-ser") {
            body += `<path d="M71 108 L91 80" ${fx}/>`;
            if (sk === "lauge-ser") body += `<path d="M156 108 L174 126" ${fx}/>`;
            body += `<text x="186" y="122" ${txtDanger}>Nivel sindesm.</text>`;
          } else {
            body += `<path d="M71 52 L90 60" ${fx}/>` +
              `<path d="M88 86 L108 104 M156 110 L176 126" ${fx}/>` +
              `<text x="186" y="122" ${txtDanger}>Suprasindesmal</text>`;
          }
        } else if (sk.startsWith("sanders-")) {
          // Corte coronal TC de calcáneo (sustentáculo a la der, carilla posterior arriba)
          body = `<rect x="82" y="24" width="84" height="32" rx="10" ${boneSub}/>` +
            `<path d="M74 64 L168 64 L182 78 L166 94 L160 144 C156 154, 90 154, 82 142 Z" ${bone}/>` +
            `<text x="176" y="44" ${txt}>Astrágalo</text><text x="172" y="100" ${txtGold}>Sustentáculo</text>`;
          if (sk === "sanders-1") body += `<path d="M118 64 L118 112" stroke="var(--danger-ink)" stroke-width="1.8" stroke-dasharray="3 3"/><text x="18" y="96" ${txt}>&lt; 2 mm</text>`;
          else if (sk === "sanders-2") body += `<path d="M122 62 L114 134" ${fx}/><text x="16" y="96" ${txtDanger}>2 fragm.</text>`;
          else if (sk === "sanders-3") body += `<path d="M104 62 L100 132 M138 62 L144 132 M102 88 L142 88" ${fx}/><text x="16" y="96" ${txtDanger}>3 fragm.</text>`;
          else body += `<path d="M96 62 L90 132 M122 62 L122 138 M146 62 L150 130 M94 94 L148 90" ${fx}/><text x="16" y="96" ${txtDanger}>&gt;=4 fragm.</text>`;
        } else if (sk.startsWith("hawkins-")) {
          // Perfil lateral astrágalo + tibia arriba + calcáneo abajo + navicular der
          body = `<path d="M74 20 L118 20 L118 54 L72 54 Z" ${boneSub}/>` +
            `<path d="M54 114 L158 116 L166 138 L46 144 Z" ${boneSub}/>` +
            `<path d="M174 70 L198 66 L202 106 L174 106 Z" ${boneSub}/>` +
            `<path d="M62 68 C78 52, 118 56, 134 72 L166 74 L166 102 L122 108 L64 106 Z" ${bone}/>`;
          if (sk === "hawkins-1") body += `<path d="M132 70 L128 108" ${fx}/><text x="184" y="42" ${txt}>Sin luxar</text>`;
          else if (sk === "hawkins-2") body += `<path d="M132 70 L128 108" ${fx}/><path d="M66 112 L124 112" ${ref}/><text x="176" y="42" ${txtDanger}>Subtalar luxada</text>`;
          else if (sk === "hawkins-3") body += `<path d="M128 70 L124 108" ${fx}/><circle cx="72" cy="88" r="7" ${fxFill}/><text x="166" y="42" ${txtDanger}>Subt.+Tibiotalar</text>`;
          else body += `<path d="M128 70 L124 108 M170 68 L170 110" ${fx}/><text x="160" y="42" ${txtDanger}>3 artic. luxadas</text>`;
        } else if (sk.startsWith("lisfranc-")) {
          // Dorso del pie: 3 cuñas + cuboides abajo, 5 MTT arriba
          body = `<rect x="74" y="106" width="24" height="34" rx="5" ${boneSub}/>` +
            `<rect x="102" y="108" width="20" height="32" rx="5" ${refSolid}/>` +
            `<rect x="126" y="108" width="20" height="32" rx="5" ${boneSub}/>` +
            `<rect x="150" y="106" width="38" height="34" rx="5" ${boneSub}/>` +
            `<text x="194" y="128" ${txtGold}>M2-C2</text>`;
          const shifts = sk === "lisfranc-a" ? [14, 14, 14, 14, 14] : sk === "lisfranc-b1" ? [-16, 0, 0, 0, 0] : sk === "lisfranc-b2" ? [0, 14, 14, 14, 14] : [-14, 14, 14, 14, 14];
          [76, 102, 126, 150, 172].forEach((x, i) => {
            body += `<rect x="${x + shifts[i]}" y="34" width="16" height="62" rx="6" ${bone}/>`;
          });
          body += `<line x1="68" y1="101" x2="196" y2="101" ${fx}/>`;
        } else if (sk.startsWith("salter-")) {
          // Metáfisis arriba, fisis dorada medio, epífisis abajo
          body = `<path d="M90 22 L170 22 L176 80 L84 80 Z" ${bone}/>` +
            `<rect x="82" y="83" width="96" height="11" rx="4" ${refSolid}/>` +
            `<path d="M84 97 L176 97 C178 134, 156 144, 130 144 C104 144, 82 134, 84 97 Z" ${bone}/>` +
            `<text x="184" y="92" ${txtGold}>Fisis</text>`;
          if (sk === "salter-1") body += `<line x1="78" y1="88" x2="182" y2="88" ${fx}/>`;
          else if (sk === "salter-2") body += `<path d="M82 88 L138 88 L166 46" ${fx}/><text x="184" y="54" ${txtDanger}>Thurston-H.</text>`;
          else if (sk === "salter-3") body += `<path d="M82 88 L130 88 L130 144" ${fx}/><text x="184" y="128" ${txtDanger}>Articular</text>`;
          else if (sk === "salter-4") body += `<path d="M132 34 L132 144" ${fx}/><text x="184" y="128" ${txtDanger}>Puente óseo</text>`;
          else body += `<path d="M84 84 L176 93 M84 93 L176 84" ${fx}/><text x="184" y="58" ${txtDanger}>Aplastam.</text>`;
        } else if (sk.startsWith("gartland-")) {
          // Perfil húmero distal + capitellum + línea humeral anterior
          const rot = sk === "gartland-1" ? 0 : sk === "gartland-2a" ? 20 : sk === "gartland-2b" ? 32 : sk === "gartland-3" ? 45 : 52;
          const dx = sk === "gartland-3" ? 20 : sk === "gartland-4" ? 26 : 0;
          body = `<path d="M106 18 L138 18 L142 86 L104 86 Z" ${bone}/>` +
            `<line x1="138" y1="22" x2="138" y2="146" ${ref}/>` +
            `<g transform="translate(${dx},0) rotate(${rot} 122 92)"><path d="M104 88 L142 88 L142 124 C142 142, 110 144, 110 122 Z" ${bone}/><circle cx="128" cy="124" r="14" ${boneSub}/></g>` +
            `<path d="M100 87 L146 87" ${fx}/>` +
            `<text x="150" y="34" ${txtGold}>Línea hum. ant.</text>`;
        } else if (sk.startsWith("spine-")) {
          // Perfil vértebra + canal + PLC posterior
          body = `<rect x="78" y="24" width="60" height="32" rx="4" ${boneSub}/>` +
            `<rect x="78" y="64" width="60" height="40" rx="4" ${bone}/>` +
            `<rect x="78" y="112" width="60" height="32" rx="4" ${boneSub}/>` +
            `<path d="M138 72 L180 78 L184 90 L138 94" ${bone}/>` +
            `<line x1="168" y1="30" x2="168" y2="140" ${ref}/>` +
            `<text x="176" y="42" ${txtGold}>PLC</text>`;
          if (sk === "spine-a1") body += `<path d="M78 68 L112 82" ${fx}/><text x="18" y="88" ${txt}>Cuña ant.</text>`;
          else if (sk === "spine-a4") body += `<path d="M78 66 L138 102 M138 66 L94 102" ${fx}/><text x="12" y="88" ${txtDanger}>Estallido</text>`;
          else if (sk === "spine-b") body += `<path d="M78 82 L182 84" ${fx}/><text x="12" y="88" ${txtDanger}>Banda tens.</text>`;
          else body += `<g transform="translate(18,-4)"><rect x="78" y="24" width="60" height="32" rx="4" ${fxFill}/></g><path d="M74 60 L186 60" ${fx}/><text x="12" y="88" ${txtDanger}>Traslación</text>`;
        } else if (sk.startsWith("odont-")) {
          // Axis C2 AP con apófisis odontoides
          body = `<path d="M112 28 C112 18, 148 18, 148 28 L146 68 L186 78 L186 122 L74 122 L74 78 L114 68 Z" ${bone}/>` +
            `<circle cx="130" cy="36" r="10" fill="none" stroke="var(--gold)" stroke-width="1.5" stroke-dasharray="3 2"/>`;
          if (sk === "odont-1") body += `<path d="M118 22 L144 36" ${fx}/><text x="192" y="42" ${txt}>Punta</text>`;
          else if (sk === "odont-2") body += `<path d="M110 66 L150 66" ${fx}/><text x="190" y="68" ${txtDanger}>Base (no unión)</text>`;
          else body += `<path d="M96 74 L130 96 L166 74" ${fx}/><text x="192" y="96" ${txt}>Cuerpo C2</text>`;
        } else if (sk.startsWith("neer-")) {
          // Húmero proximal AP
          const dHead = sk === "neer-4" ? 'transform="translate(-14,8) rotate(-25 94 56)"' : sk === "neer-3" ? 'transform="translate(-6,4)"' : "";
          body = `<g ${dHead}><circle cx="94" cy="54" r="24" ${bone}/></g>` +
            `<path d="M114 58 L144 50 C156 50, 158 70, 148 84 L144 152 L106 152 L104 82 Z" ${bone}/>`;
          if (sk === "neer-1") body += `<path d="M104 80 L146 80" stroke="var(--gold)" stroke-width="2" stroke-dasharray="4 3"/><text x="164" y="68" ${txt}>&lt;1 cm / &lt;45°</text>`;
          else if (sk === "neer-2") body += `<path d="M102 82 L148 82" ${fx}/><text x="164" y="68" ${txt}>2 partes</text>`;
          else if (sk === "neer-3") body += `<path d="M102 82 L148 82 M128 52 L148 82" ${fx}/><text x="164" y="68" ${txtDanger}>3 partes</text>`;
          else body += `<path d="M102 82 L148 82 M126 50 L148 82 M110 42 L114 78" ${fx}/><text x="164" y="68" ${txtDanger}>4 partes / AVN</text>`;
        } else if (sk.startsWith("mason-")) {
          // Codo lateral / AP: húmero distal arriba, cabeza radial izq, cúbito der
          body = `<path d="M84 18 L168 18 L168 54 L84 54 Z" ${boneSub}/>` +
            `<path d="M140 62 L176 62 L172 152 L144 152 Z" ${boneSub}/>` +
            `<path d="M78 66 L124 66 L118 88 L116 152 L88 152 L86 88 Z" ${bone}/>`;
          if (sk === "mason-1") body += `<path d="M84 66 L94 84" ${fx}/><text x="184" y="88" ${txt}>&lt; 2 mm</text>`;
          else if (sk === "mason-2") body += `<path d="M78 66 L98 88" ${fx}/><rect x="74" y="70" width="14" height="16" ${fxFill}/><text x="184" y="88" ${txtDanger}>Escalón >=2mm</text>`;
          else if (sk === "mason-3") body += `<path d="M78 66 L122 86 M124 66 L82 88 M96 66 L104 92" ${fx}/><text x="184" y="88" ${txtDanger}>Conminuta</text>`;
          else body += `<g transform="translate(0,-14)"><path d="M78 66 L122 86" ${fx}/></g><path d="M84 58 L174 58" ${ref}/><text x="182" y="88" ${txtDanger}>+ Luxación codo</text>`;
        } else if (sk.startsWith("fernandez-")) {
          // Radio distal + carpo
          body = `<path d="M96 24 L144 24 L154 102 L90 102 Z" ${bone}/>` +
            `<ellipse cx="122" cy="126" rx="34" ry="16" ${boneSub}/>`;
          if (sk === "fernandez-1") body += `<path d="M92 78 L150 78" ${fx}/><text x="166" y="76" ${txt}>Flexión metaf.</text>`;
          else if (sk === "fernandez-2") body += `<path d="M92 72 L134 102" ${fx}/><text x="166" y="76" ${txtDanger}>Cizalla Barton</text>`;
          else if (sk === "fernandez-3") body += `<path d="M108 76 L108 102 M136 76 L136 102 M108 82 L136 82" ${fx}/><text x="166" y="76" ${txtDanger}>Die-punch</text>`;
          else if (sk === "fernandez-4") body += `<path d="M90 92 L106 102 M140 102 L154 90" ${fx}/><text x="166" y="76" ${txtDanger}>Avulsión/lux.</text>`;
          else body += `<path d="M94 56 L152 96 M148 56 L92 100 M92 78 L152 78" ${fx}/><text x="166" y="76" ${txtDanger}>Combinada</text>`;
        } else if (sk.startsWith("herbert-")) {
          // Escafoides en forma de cacahuate
          body = `<path d="M106 32 C126 24, 152 38, 146 62 L136 96 C152 114, 142 146, 114 144 C92 142, 86 116, 100 94 L106 64 C94 50, 94 38, 106 32 Z" ${bone}/>` +
            `<text x="158" y="48" ${txtGold}>Polo prox.</text><text x="158" y="132" ${txt}>Distal</text>`;
          if (sk === "herbert-a") body += `<path d="M104 114 L120 138" ${fx}/>`;
          else if (sk === "herbert-b") body += `<path d="M96 82 L142 82 M108 48 L142 54" ${fx}/>`;
          else if (sk === "herbert-c") body += `<path d="M98 84 L140 84" ${ref}/><circle cx="119" cy="84" r="6" ${fxFill}/>`;
          else body += `<path d="M96 80 L142 86 M96 90 L142 96" ${fx}/><text x="158" y="88" ${txtDanger}>Seudoartrosis</text>`;
        } else if (sk.startsWith("tile-")) {
          // Anillo pélvico simplificado
          const gap = sk === "tile-b1" ? 16 : sk === "tile-c" ? 18 : 2;
          const lift = sk === "tile-c" ? -14 : 0;
          body = `<path d="M62 42 C50 62, 56 108, 76 130 L122 130 L122 104 L92 98 C86 76, 94 52, 110 46 Z" ${bone}/>` +
            `<g transform="translate(${gap},${lift})"><path d="M198 42 C210 62, 204 108, 184 130 L138 130 L138 104 L168 98 C174 76, 166 52, 150 46 Z" ${bone}/></g>` +
            `<rect x="114" y="42" width="32" height="36" rx="6" ${boneSub}/>`;
          if (sk === "tile-a") body += `<path d="M150 106 L150 130" ${fx}/><text x="12" y="34" ${txt}>Anillo intacto</text>`;
          else if (sk === "tile-b1") body += `<path d="M124 108 L138 132" ${fx}/><text x="12" y="34" ${txtDanger}>Sínfisis &gt;2.5cm</text>`;
          else if (sk === "tile-b2") body += `<path d="M148 46 L154 78 M142 108 L156 128" ${fx}/><text x="12" y="34" ${txt}>Compresión lat.</text>`;
          else body += `<path d="M148 40 L156 80 M124 106 L142 132" ${fx}/><text x="12" y="34" ${txtDanger}>Ascenso vertical</text>`;
        } else if (sk.startsWith("gustilo-") || sk.startsWith("tscherne-")) {
          // Hueso + contorno piel/músculo + herida
          body = `<rect x="44" y="34" width="172" height="102" rx="22" fill="var(--tint-1)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="${sk.startsWith("gustilo") ? "6 4" : "none"}"/>` +
            `<rect x="56" y="64" width="66" height="40" rx="6" ${bone}/><rect x="132" y="64" width="72" height="40" rx="6" ${bone}/>` +
            `<path d="M120 62 L134 106" ${fx}/>`;
          if (sk === "gustilo-1") body += `<line x1="120" y1="34" x2="132" y2="34" ${fx}/><text x="58" y="24" ${txt}>Herida &lt; 1 cm</text>`;
          else if (sk === "gustilo-2") body += `<line x1="106" y1="34" x2="152" y2="34" ${fx}/><text x="58" y="24" ${txtDanger}>Herida 1–10 cm</text>`;
          else if (sk === "gustilo-3a") body += `<rect x="82" y="30" width="96" height="10" rx="4" ${fxFill}/><text x="58" y="24" ${txtDanger}>&gt;10 cm c/ cobertura</text>`;
          else if (sk === "gustilo-3b") body += `<rect x="74" y="30" width="112" height="36" rx="6" ${fxFill}/><text x="58" y="24" ${txtDanger}>Hueso expuesto</text>`;
          else if (sk === "gustilo-3c") body += `<path d="M50 116 L116 116 M136 116 L210 116" stroke="var(--danger-ink)" stroke-width="3"/><text x="58" y="24" ${txtDanger}>+ Lesión arterial</text>`;
          else if (sk === "tscherne-0") body += `<text x="58" y="24" ${txt}>Piel intacta</text>`;
          else if (sk === "tscherne-1") body += `<ellipse cx="126" cy="48" rx="24" ry="8" ${refSolid}/><text x="58" y="24" ${txt}>Contusión leve</text>`;
          else if (sk === "tscherne-2") body += `<ellipse cx="126" cy="48" rx="44" ry="12" ${fxFill}/><text x="58" y="24" ${txtDanger}>Flictenas / edema</text>`;
          else body += `<rect x="64" y="38" width="132" height="92" rx="14" ${fxFill}/><text x="58" y="24" ${txtDanger}>Aplastam. / Sx Comp.</text>`;
        } else {
          // AO/OTA diáfisis A/B/C
          body = `<path d="M104 20 L156 20 L156 76 L104 76 Z" ${bone}/><path d="M104 88 L156 88 L156 150 L104 150 Z" ${bone}/>`;
          if (sk === "ao-a") body += `<path d="M102 74 L158 92" ${fx}/><text x="170" y="84" ${txt}>Simple</text>`;
          else if (sk === "ao-b") body += `<polygon points="104,76 136,88 104,100" ${fxFill}/><path d="M102 74 L158 88 L102 102" ${fx}/><text x="170" y="84" ${txtDanger}>Cuña</text>`;
          else body += `<polygon points="104,74 156,74 156,104 104,104" ${fxFill}/><path d="M102 74 L158 104 M158 74 L102 104" ${fx}/><text x="170" y="84" ${txtDanger}>Compleja</text>`;
        }

        const aria = escapeHtml((cls ? cls.name : "") + " " + (sub ? sub.code : ""));
        return '<svg viewBox="0 0 300 164" xmlns="http://www.w3.org/2000/svg" class="clf-svg" role="img" aria-label="' + aria + '"><g transform="translate(8,0)">' + body + '</g></svg>';
      }

      const clfState = { region: "all", query: "", id: "garden", subIdx: 0, lat: "" };

      function clfGetById(id) {
        return FRACTURE_CLASSIFICATIONS.find((c) => c.id === id) || FRACTURE_CLASSIFICATIONS[0];
      }

      function clfNoteText(clsId, subIdx, lat) {
        const cls = clfGetById(clsId);
        const idx = Math.max(0, Math.min(cls.subtypes.length - 1, subIdx || 0));
        const sub = cls.subtypes[idx];
        const latTxt = lat ? ", extremidad " + lat : "";
        return [
          "CLASIFICACIÓN DE FRACTURA",
          "- Escala: " + cls.name + " (" + cls.bone + ") — " + sub.label + latTxt + ".",
          "- Equivalencia AO/OTA: " + sub.ao + " (" + cls.ao + ").",
          "- Criterios: " + sub.criteria,
          "- Estabilidad / riesgo: " + sub.riskText,
          "- Orientación clínica: " + sub.mgmt + " (confirmar con valoración clínica y médico adscrito).",
          "- Referencia: " + cls.ref
        ].join("\n");
      }

      function clfSelect(clsId, subIdx) {
        const cls = clfGetById(clsId);
        clfState.id = cls.id;
        clfState.subIdx = Math.max(0, Math.min(cls.subtypes.length - 1, subIdx || 0));
        clfRender();
      }

      function clfRender() {
        const listEl = $("clf-list");
        if (!listEl) return;
        const filtered = clfFilter(clfState.region, clfState.query);
        if ($("clf-count")) $("clf-count").textContent = filtered.length + " de " + FRACTURE_CLASSIFICATIONS.length;
        if ($("clf-search-clear")) $("clf-search-clear").classList.toggle("hidden", !clfState.query.trim());
        if ($("clf-empty")) $("clf-empty").classList.toggle("hidden", filtered.length > 0);
        listEl.classList.toggle("hidden", filtered.length === 0);

        document.querySelectorAll("#clf-regions .clf-rpill").forEach((b) => {
          b.classList.toggle("active", b.dataset.region === clfState.region);
        });

        listEl.innerHTML = filtered.map((item) => {
          const on = item.id === clfState.id;
          return '<button type="button" class="clf-item' + (on ? " active" : "") + '" data-clfid="' + escapeHtml(item.id) + '" role="option" aria-selected="' + (on ? "true" : "false") + '">' +
            '<div class="clf-item-top"><span class="clf-item-name">' + escapeHtml(item.name) + '</span><span class="clf-item-ao">' + escapeHtml(item.ao) + '</span></div>' +
            '<div class="clf-item-sub">' + escapeHtml(item.bone) + ' · ' + item.subtypes.length + ' tipos</div>' +
          '</button>';
        }).join("");

        const cls = filtered.find((c) => c.id === clfState.id) || filtered[0] || clfGetById(clfState.id);
        if (cls && cls.id !== clfState.id && filtered.length) {
          clfState.id = cls.id;
          clfState.subIdx = 0;
        }
        const subIdx = Math.max(0, Math.min(cls.subtypes.length - 1, clfState.subIdx));
        clfState.subIdx = subIdx;
        const sub = cls.subtypes[subIdx];

        if ($("clf-title")) $("clf-title").textContent = cls.name;
        if ($("clf-bone")) $("clf-bone").textContent = cls.bone;
        if ($("clf-ao-badge")) $("clf-ao-badge").textContent = /^AO/i.test(cls.ao) ? cls.ao : "AO/OTA " + cls.ao;

        document.querySelectorAll("#clf-lat .clf-lat-btn").forEach((b) => {
          b.classList.toggle("active", (b.dataset.lat || "") === clfState.lat);
        });

        if ($("clf-subtypes")) {
          $("clf-subtypes").innerHTML = cls.subtypes.map((s, idx) =>
            '<button type="button" class="clf-st-btn' + (idx === subIdx ? " active" : "") + '" data-subidx="' + idx + '">' + escapeHtml(s.label) + '</button>'
          ).join("");
        }

        if ($("clf-svg-wrap")) $("clf-svg-wrap").innerHTML = clfRenderSvg(cls, sub);
        if ($("clf-sub-ao")) $("clf-sub-ao").textContent = sub.ao;
        if ($("clf-sub-risk")) $("clf-sub-risk").textContent = sub.riskText;
        if ($("clf-risk-box")) $("clf-risk-box").className = "clf-mbox " + (sub.riskLevel || "warn");
        if ($("clf-sub-criteria")) $("clf-sub-criteria").textContent = sub.criteria;
        if ($("clf-sub-mgmt")) $("clf-sub-mgmt").textContent = sub.mgmt;
        if ($("clf-ref")) $("clf-ref").textContent = "Fuente: " + cls.ref;

        const relBtn = $("btn-clf-rel");
        if (relBtn) {
          if (cls.rel) {
            relBtn.classList.remove("hidden");
            $("clf-rel-txt").textContent = cls.rel.label;
            relBtn.dataset.relType = cls.rel.type;
            relBtn.dataset.relTarget = cls.rel.target;
          } else {
            relBtn.classList.add("hidden");
          }
        }
      }

      function initClasifV68() {
        const search = $("clf-search");
        if (search) {
          search.addEventListener("input", () => {
            clfState.query = search.value;
            const list = clfFilter(clfState.region, clfState.query);
            if (list.length && !list.some((x) => x.id === clfState.id)) {
              clfState.id = list[0].id;
              clfState.subIdx = 0;
            }
            clfRender();
          });
        }
        if ($("clf-search-clear")) {
          $("clf-search-clear").addEventListener("click", () => {
            clfState.query = "";
            if ($("clf-search")) $("clf-search").value = "";
            clfRender();
          });
        }
        if ($("clf-regions")) {
          $("clf-regions").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-region]");
            if (!b) return;
            clfState.region = b.dataset.region;
            const list = clfFilter(clfState.region, clfState.query);
            if (list.length && !list.some((x) => x.id === clfState.id)) {
              clfState.id = list[0].id;
              clfState.subIdx = 0;
            }
            clfRender();
          });
        }
        if ($("clf-list")) {
          $("clf-list").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-clfid]");
            if (!b) return;
            clfSelect(b.dataset.clfid, 0);
          });
        }
        if ($("clf-subtypes")) {
          $("clf-subtypes").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-subidx]");
            if (!b) return;
            clfState.subIdx = parseInt(b.dataset.subidx, 10) || 0;
            clfRender();
          });
        }
        if ($("clf-lat")) {
          $("clf-lat").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-lat]");
            if (!b) return;
            clfState.lat = b.dataset.lat || "";
            clfRender();
          });
        }
        if ($("btn-clf-note")) {
          $("btn-clf-note").addEventListener("click", () => {
            appendToNota(clfNoteText(clfState.id, clfState.subIdx, clfState.lat));
          });
        }
        if ($("btn-clf-copy")) {
          $("btn-clf-copy").addEventListener("click", () => {
            copyText(clfNoteText(clfState.id, clfState.subIdx, clfState.lat));
          });
        }
        if ($("btn-clf-rel")) {
          $("btn-clf-rel").addEventListener("click", () => {
            const btn = $("btn-clf-rel");
            const rtype = btn.dataset.relType;
            const rtarget = btn.dataset.relTarget;
            if (rtype === "rx") {
              $("rx-protocol").value = rtarget;
              renderProtocol();
              switchTab("tab-rx");
            } else if (rtype === "urg") {
              switchTab("tab-urg");
              switchCalcPanel(rtarget);
            }
          });
        }
        clfRender();
      }
"""

TESTS_V68 = r"""
        // 83. v68: catálogo de clasificación de fracturas (24 escalas en 7 regiones con AO/OTA y fuente)
        let ok83 = false, det83 = "";
        try {
          const regs83 = new Set(FRACTURE_CLASSIFICATIONS.map((c) => c.region));
          const reqIds83 = ["ao-ota", "gustilo", "garden", "weber", "schatzker", "salter", "gartland", "aospine"];
          const hasIds83 = reqIds83.every((id) => FRACTURE_CLASSIFICATIONS.some((c) => c.id === id));
          const metaOk83 = FRACTURE_CLASSIFICATIONS.every((c) => c.name && c.bone && c.ao && /\d{4}/.test(c.ref) && Array.isArray(c.subtypes) && c.subtypes.length >= 3 && c.subtypes.every((s) => s.code && s.label && s.ao && s.criteria && s.mgmt));
          ok83 = FRACTURE_CLASSIFICATIONS.length >= 24 && regs83.size === 7 && hasIds83 && metaOk83;
          det83 = FRACTURE_CLASSIFICATIONS.length + " escalas · " + regs83.size + " regiones · clave " + hasIds83 + " · fuentes con año " + metaOk83;
        } catch (e) { det83 = "Error: " + e.message; }
        addTest("83. v68: catálogo de clasificación de fracturas (24 escalas en 7 regiones con AO/OTA y fuente)", ok83, det83);

        // 84. v68: búsqueda y filtrado de fracturas (región, epónimo, AO/OTA y sin acentos)
        let ok84 = false, det84 = "";
        try {
          const r84a = clfFilter("cadera", "");
          const r84b = clfFilter("all", "supracondilea");
          const r84c = clfFilter("all", "31B");
          const r84d = clfFilter("tobillo", "sindesmosis");
          ok84 = r84a.length >= 4 && r84b.some((x) => x.id === "gartland") && r84c.some((x) => x.id === "garden") && r84d.some((x) => x.id === "weber");
          det84 = "cadera " + r84a.length + " · sin acentos " + r84b.length + " · AO 31B " + r84c.length + " · sindesmosis " + r84d.length;
        } catch (e) { det84 = "Error: " + e.message; }
        addTest("84. v68: búsqueda y filtrado de fracturas (región, epónimo, AO/OTA y sin acentos)", ok84, det84);

        // 85. v68: esquemas SVG offline para todos los subtipos (sin URLs externas ni scripts)
        let ok85 = false, det85 = "";
        try {
          let totalSub85 = 0, validSub85 = 0;
          FRACTURE_CLASSIFICATIONS.forEach((c) => c.subtypes.forEach((s) => {
            totalSub85++;
            const svg = clfRenderSvg(c, s);
            if (/^<svg[^>]+viewBox="0 0 300 164"/.test(svg) && /<\/svg>$/.test(svg) && !/<script|onerror=|href\s*=|src\s*=|https?:\/\/(?!www\.w3\.org\/2000\/svg)/i.test(svg)) validSub85++;
          }));
          ok85 = totalSub85 >= 80 && validSub85 === totalSub85;
          det85 = validSub85 + "/" + totalSub85 + " esquemas SVG válidos offline";
        } catch (e) { det85 = "Error: " + e.message; }
        addTest("85. v68: esquemas SVG offline para todos los subtipos (sin URLs externas ni scripts)", ok85, det85);

        // 86. v68: nota clínica limpia (pdfSafeText) y montaje DOM de Clasificación de fracturas
        let ok86 = false, det86 = "";
        try {
          const nt86 = clfNoteText("garden", 2, "izquierda");
          const safe86 = /^CLASIFICACIÓN DE FRACTURA\n/.test(nt86) && /Garden/.test(nt86) && /izquierda/.test(nt86) && /31B/.test(nt86) && pdfSafeText(nt86) === nt86;
          const dom86 = !!$("calc-clasif") && !!document.querySelector('#calc-subnav button[data-calc="clasif"]') && !!document.querySelector('#clf-svg-wrap svg') && isModuleOn("calc-clasif") === true;
          ok86 = safe86 && dom86;
          det86 = "nota limpia PDF " + safe86 + " · panel y SVG montados " + dom86;
        } catch (e) { det86 = "Error: " + e.message; }
        addTest("86. v68: nota clínica limpia (pdfSafeText) y montaje DOM de Clasificación de fracturas", ok86, det86);
"""


def main():
    t = INDEX_PATH.read_text(encoding="utf-8")

    # 1. Versionado y metadata
    t = rep(t, 'TyO Assist v67 · Tema "Base44"', 'TyO Assist v68 · Tema "Base44"', 1, "css-ver")
    t = rep(t, 'v67 Intuitiva', 'v68 Intuitiva', 2, "ver-label")
    t = rep(t, '<span class="ver-chip">v67</span>', '<span class="ver-chip">v68</span>', 1, "cfg-chip")
    t = rep(t, 'Autodiagnóstico determinístico (82 pruebas)', 'Autodiagnóstico determinístico (86 pruebas)', 1, "st-h4")
    t = rep(t, 'Ejecutar pruebas (82)', 'Ejecutar pruebas (86)', 1, "st-btn")
    t = rep(t, 'CONFIGURACIÓN CENTRAL (v67 · Interfaz Base44)', 'CONFIGURACIÓN CENTRAL (v68 · Interfaz Base44)', 1, "cfg-comment")
    t = rep(t, 'version: "67",', 'version: "68",', 1, "cfg-ver")

    # 2. CSS .clf-*
    t = rep(t, "  </style>\n</head>", CSS_CLF + "\n  </style>\n</head>", 1, "css-insert")

    # 3. Quick-strip + Test 58 + quickActionV43
    t = rep(
        t,
        '<button type="button" class="quick-chip" data-qact="est-vision" data-mod="tab-estudios ia-vision"><svg class="ic"><use href="#i-camera"/></svg> Foto Lab / Rx</button>\n  </div>',
        '<button type="button" class="quick-chip" data-qact="calc-clasif" data-mod="calc-clasif"><svg class="ic"><use href="#i-bone"/></svg> Clasif. fracturas</button>\n    <button type="button" class="quick-chip" data-qact="est-vision" data-mod="tab-estudios ia-vision"><svg class="ic"><use href="#i-camera"/></svg> Foto Lab / Rx</button>\n  </div>',
        1,
        "quick-strip-chip",
    )
    t = rep(
        t,
        'const conocidos58 = ["rx-expuesta", "rx-trombo", "nota-evol", "calc-compart", "est-lab", "nota-audio", "calc-renal", "est-vision"];\n        const todos58 = acts58.length === 8 && acts58.every((a) => conocidos58.includes(a)) && conocidos58.every((a) => acts58.includes(a));',
        'const conocidos58 = ["rx-expuesta", "rx-trombo", "nota-evol", "calc-compart", "est-lab", "nota-audio", "calc-renal", "calc-clasif", "est-vision"];\n        const todos58 = acts58.length === 9 && acts58.every((a) => conocidos58.includes(a)) && conocidos58.every((a) => acts58.includes(a));',
        1,
        "test58-arr",
    )
    t = rep(
        t,
        'addTest("58. v43-v44: guardia a un pulgar (8 atajos, visibles de fábrica, 40 px)", todos58 && fabrica58 && alto58,',
        'addTest("58. v43-v44: guardia a un pulgar (9 atajos, visibles de fábrica, 40 px)", todos58 && fabrica58 && alto58,',
        1,
        "test58-title",
    )
    t = rep(
        t,
        '            } else if (act === "calc-renal") {\n              switchCalcPanel("renal");\n              switchTab("tab-calc");\n            }',
        '            } else if (act === "calc-renal") {\n              switchCalcPanel("renal");\n              switchTab("tab-calc");\n            } else if (act === "calc-clasif") {\n              switchCalcPanel("clasif");\n              switchTab("tab-calc");\n              clfRender();\n              quickGoTo($("calc-clasif"));\n            }',
        1,
        "quick-strip-handler",
    )

    # 4. #tab-calc: section-hdr + tile en #calc-subnav + panel #calc-clasif
    t = rep(
        t,
        '<div class="section-hdr no-print" data-mod-any="calc-renal calc-caprini calc-tad">',
        '<div class="section-hdr no-print" data-mod-any="calc-renal calc-caprini calc-clasif calc-tad">',
        1,
        "calc-hdr-mod",
    )
    t = rep(
        t,
        '          <button type="button" class="tile extra-calc-tile hidden" data-calc="tad" data-mod="calc-tad">',
        '          <button type="button" class="tile" data-calc="clasif" data-mod="calc-clasif">\n            <span class="tile-ico"><svg class="ic"><use href="#i-bone"/></svg></span>\n            <span class="tile-body"><span class="tile-title"><span class="tile-dot ok" id="dot-clf"></span>Clasificación de fracturas</span><span class="tile-sub">Atlas SVG · AO/OTA · Garden · Weber · 24 escalas</span></span>\n            <span class="tile-val" id="tile-clf-val">24</span>\n          </button>\n          <button type="button" class="tile extra-calc-tile hidden" data-calc="tad" data-mod="calc-tad">',
        1,
        "calc-subnav-tile",
    )
    t = rep(
        t,
        '            <div class="ref-text" data-fuente="tad">Baumgaertner MR et al., JBJS Am 1995.</div>\n          </div>\n        </div>\n\n      </div>',
        '            <div class="ref-text" data-fuente="tad">Baumgaertner MR et al., JBJS Am 1995.</div>\n          </div>\n        </div>\n' + HTML_CALC_PANEL + '\n      </div>',
        1,
        "calc-clasif-panel",
    )

    # 5. Módulos y catálogo
    t = rep(
        t,
        '        "calc-caprini": true,\n',
        '        "calc-caprini": true,\n        "calc-clasif": true,\n',
        1,
        "cfg-mod",
    )
    t = rep(
        t,
        '        { id: "calc-caprini", group: "Calculadoras", label: "Caprini (ETV)" },\n',
        '        { id: "calc-caprini", group: "Calculadoras", label: "Caprini (ETV)" },\n        { id: "calc-clasif", group: "Calculadoras", label: "Clasificación de fracturas" },\n',
        1,
        "mod-catalog",
    )

    # 6. Botón superior "Enviar a nota" en band-alt
    t = rep(
        t,
        '            else if (id === "calc-tad") $("btn-tad-note").click();\n',
        '            else if (id === "calc-tad") $("btn-tad-note").click();\n            else if (id === "calc-clasif") $("btn-clf-note").click();\n',
        1,
        "btn-calc-all-note",
    )

    # 7. Atajos en buscador global (#quick-jump-input)
    t = rep(
        t,
        '          { title: "Índice Punta-Ápice (TAD — Cadera)", mod: "calc-tad", cat: "Calculadora", keys: "tad cadera dhs pfn clavo cut out baumgaertner", run: () => { switchTab("tab-calc"); switchCalcPanel("tad"); } },',
        '          { title: "Índice Punta-Ápice (TAD — Cadera)", mod: "calc-tad", cat: "Calculadora", keys: "tad cadera dhs pfn clavo cut out baumgaertner", run: () => { switchTab("tab-calc"); switchCalcPanel("tad"); } },\n          { title: "Clasificación de fracturas (Atlas SVG · 24 escalas AO/OTA)", mod: "calc-clasif", cat: "Atlas TyO", keys: "clasificacion fracturas atlas ao ota esquema radiografia hueso eponimo", run: () => { switchTab("tab-calc"); switchCalcPanel("clasif"); clfRender(); quickGoTo($("calc-clasif")); } },',
        1,
        "quick-jump-main",
    )
    t = rep(
        t,
        '        function norm(s) {\n          return String(s || "").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "");\n        }',
        '        FRACTURE_CLASSIFICATIONS.forEach((fc) => {\n          shortcuts.push({\n            title: fc.name + " (" + fc.bone + ")",\n            mod: "calc-clasif",\n            cat: "Clasif. Fx",\n            keys: "clasificacion fractura " + fc.ao + " " + fc.keywords + " " + fc.subtypes.map((s) => s.code + " " + s.ao).join(" "),\n            run: () => { switchTab("tab-calc"); switchCalcPanel("clasif"); clfSelect(fc.id, 0); quickGoTo($("calc-clasif")); }\n          });\n        });\n\n        function norm(s) {\n          return String(s || "").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "");\n        }',
        1,
        "quick-jump-fx",
    )

    # 8. Lógica JS de Clasificación de fracturas (justo antes de FRACTURIUM DARK UX)
    t = rep(
        t,
        '      /* =======================================================\n         FRACTURIUM DARK UX: GRID RECETAS, ESTUDIOS 2 MODOS, ACORDEÓN NOTAS',
        JS_CLASIF + '\n      /* =======================================================\n         FRACTURIUM DARK UX: GRID RECETAS, ESTUDIOS 2 MODOS, ACORDEÓN NOTAS',
        1,
        "js-clasif-insert",
    )

    # 9. Pruebas 83-86 en runStep7SelfTest
    t = rep(
        t,
        '        addTest("82. v67: indicación de Recetas legible (pasos en tarjetas, ⛔ en rojo, subpasos); el texto original no cambia", ok82, det82);\n\n        const passed = tests.filter((t) => t.ok).length;',
        '        addTest("82. v67: indicación de Recetas legible (pasos en tarjetas, ⛔ en rojo, subpasos); el texto original no cambia", ok82, det82);\n' + TESTS_V68 + '\n        const passed = tests.filter((t) => t.ok).length;',
        1,
        "tests-83-86",
    )

    # 10. Registrar initClasifV68 antes de Módulos v26
    t = rep(
        t,
        '        ["Pulido v37", initPulidoV37],\n        ["Módulos v26", initModulesV26] /* siempre al final */',
        '        ["Pulido v37", initPulidoV37],\n        ["Clasificación de fracturas v68", initClasifV68],\n        ["Módulos v26", initModulesV26] /* siempre al final */',
        1,
        "init-clasif",
    )

    # Normalizar CRLF si el archivo original usaba CRLF
    INDEX_PATH.write_text(t.replace("\r\n", "\n"), encoding="utf-8", newline="\r\n")

    sw = SW_PATH.read_text(encoding="utf-8")
    sw = rep(sw, 'const CACHE_NAME = "tyo-assist-v67";', 'const CACHE_NAME = "tyo-assist-v68";', 1, "sw-cache")
    SW_PATH.write_text(sw.replace("\r\n", "\n"), encoding="utf-8", newline="\r\n")
    print("OK: TyO Assist actualizado a v68 (Clasificación de fracturas · 24 escalas · 86 pruebas).")


if __name__ == "__main__":
    main()
