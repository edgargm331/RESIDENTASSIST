#!/usr/bin/env python3
"""Parche MG Assist v1.5.7: captura fluida de Historia Clínica (#modal-hc)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MG_HTML = ROOT / "apps" / "mg" / "index.html"
MG_SW = ROOT / "apps" / "mg" / "sw.js"


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    if n != 1:
        raise AssertionError(f"[{label}] se esperaba 1 coincidencia, se encontraron {n}")
    return text.replace(old, new, 1)


def main() -> None:
    html = MG_HTML.read_text(encoding="utf-8")
    sw = MG_SW.read_text(encoding="utf-8")

    # 1. Version bump v1.5.6 -> v1.5.7 en etiquetas visibles y APP_META
    for old, new, label in [
        ('MG Assist v1.5.6 · Tema "Base44"', 'MG Assist v1.5.7 · Tema "Base44"', "css-title"),
        ('<span class="spec-pill">MG · v1.5.6</span>', '<span class="spec-pill">MG · v1.5.7</span>', "header-pill"),
        ('<strong>MG Assist v1.5.6</strong>', '<strong>MG Assist v1.5.7</strong>', "footer-ver"),
        ('Ajustes · MG Assist v1.5.6', 'Ajustes · MG Assist v1.5.7', "cfg-title"),
        ('version: "1.5.6"', 'version: "1.5.7"', "app-meta"),
    ]:
        html = replace_once(html, old, new, label)

    sw = replace_once(sw, "MG Assist v1.5.6", "MG Assist v1.5.7", "sw-comment")
    sw = replace_once(sw, 'const CACHE_NAME = "mg-assist-v1.5.6";', 'const CACHE_NAME = "mg-assist-v1.5.7";', "sw-cache")

    # 2. CSS de Historia Clínica fluida (v1.5.7)
    old_css = """    /* ---------- Historia clínica completa (v1.5) ---------- */
    #modal-hc .modal, #modal-hc-frase .modal { max-width: 640px; }
    .hc-sec { margin-top: 10px; background: var(--card); border: 1px solid var(--line); border-radius: 16px; min-width: 0; }
    .hc-sec > summary { display: flex; align-items: center; gap: 8px; padding: 13px 14px; font-size: 14.5px; font-weight: 700; }
    .hc-sec-t { flex: 1; min-width: 0; overflow-wrap: anywhere; }
    .hc-body { padding: 0 14px 14px; display: flex; flex-direction: column; gap: 10px; min-width: 0; }
    .hc-body .field + .field, .hc-body .grid-2 + .field, .hc-body .field + .grid-2 { margin-top: 0; }
    .hc-body .field, .hc-body .grid-2 > * { min-width: 0; }
    .hc-body textarea { min-height: 64px; }
    .hc-body .mini-label { margin: 6px 0 0; }
    .hc-item { border: 1px solid var(--line); border-radius: 14px; padding: 10px; display: flex; flex-direction: column; gap: 10px; min-width: 0; }
    .hc-sis { display: flex; flex-direction: column; gap: 6px; padding-bottom: 10px; border-bottom: 1px solid var(--line); min-width: 0; }
    .hc-sis > strong { font-size: 13.5px; }
    .hc-ro { display: flex; justify-content: space-between; gap: 10px; flex-wrap: wrap; font-size: 13.5px; }
    .hc-ro span { color: var(--muted); }
    .hc-imc { font-size: 14px; padding: 10px 12px; border-radius: 13px; border: 1px dashed var(--gold-line); background: var(--gold-soft); }
    #hc-resumen { font-size: 13.5px; color: var(--text-2); overflow-wrap: anywhere; }"""

    new_css = """    /* ---------- Historia clínica completa (v1.5 / UX v1.5.7) ---------- */
    #modal-hc .modal { max-width: 680px; overscroll-behavior: contain; padding-top: 0; }
    #modal-hc-frase .modal { max-width: 640px; }
    .hc-sticky { position: sticky; top: 0; z-index: 6; background: var(--modal-bg); margin: 0 -18px 10px; padding: 8px 18px 10px; border-bottom: 1px solid var(--line); }
    .hc-top-row { display: flex; align-items: center; gap: 8px; min-width: 0; }
    .hc-top-row h3 { flex: 1; min-width: 0; font-size: 17px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .hc-prog-pill { flex: none; display: inline-flex; align-items: center; padding: 3px 9px; border-radius: 999px; font-size: 11.5px; font-weight: 700; font-variant-numeric: tabular-nums; background: var(--gold-soft); color: var(--gold-text); border: 1px solid var(--gold-line); }
    .hc-top-row #btn-hc-guardar { min-height: 36px; padding: 0 11px; flex: none; }
    .hc-top-row .icon-round { flex: none; }
    #hc-resumen { font-size: 12.5px; color: var(--text-2); overflow-wrap: anywhere; margin-top: 4px; }
    .hc-prog-bar { height: 4px; border-radius: 999px; background: var(--tint-2); overflow: hidden; margin-top: 8px; }
    .hc-prog-fill { height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, var(--gold), var(--gold-2)); transition: width 0.25s ease; }
    .hc-nav { display: flex; gap: 6px; overflow-x: auto; scrollbar-width: none; padding: 9px 0 2px; margin: 0 -2px; }
    .hc-nav::-webkit-scrollbar { display: none; }
    .hc-pill { flex: 0 0 auto; min-height: 32px; padding: 0 10px; border-radius: 999px; border: 1px solid var(--line); background: var(--inset); color: var(--text-2); font-size: 12px; font-weight: 600; display: inline-flex; align-items: center; gap: 6px; transition: border-color 0.16s, background 0.16s, color 0.16s; white-space: nowrap; }
    .hc-pill-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--muted); opacity: 0.45; flex: none; }
    .hc-pill.is-ok .hc-pill-dot { background: var(--green); opacity: 1; }
    .hc-pill.is-neg .hc-pill-dot { background: var(--gold); opacity: 0.85; }
    .hc-pill.is-na { opacity: 0.65; }
    .hc-pill.is-open { border-color: var(--gold-line); background: var(--gold-soft); color: var(--gold-text); }
    .hc-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 8px; }
    .hc-more { border: 1px solid var(--line); border-radius: 13px; background: var(--inset); margin-bottom: 8px; }
    .hc-more > summary { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 9px 12px; font-size: 12.5px; font-weight: 650; color: var(--text-2); cursor: pointer; list-style: none; }
    .hc-more > summary::-webkit-details-marker { display: none; }
    .hc-more-body { padding: 0 12px 12px; display: flex; flex-direction: column; gap: 8px; }
    .hc-sec { margin-top: 10px; background: var(--card); border: 1px solid var(--line); border-radius: 16px; min-width: 0; scroll-margin-top: 156px; transition: border-color 0.18s; }
    .hc-sec[open] { border-color: var(--gold-line); }
    .hc-sec > summary { display: flex; align-items: center; gap: 8px; min-height: 48px; padding: 12px 14px; font-size: 14.5px; font-weight: 700; cursor: pointer; list-style: none; }
    .hc-sec > summary::-webkit-details-marker { display: none; }
    .hc-sec > summary .chev { transition: transform 0.18s ease; flex: none; }
    .hc-sec[open] > summary .chev { transform: rotate(180deg); color: var(--gold-text); }
    .hc-sec-t { flex: 1; min-width: 0; overflow-wrap: anywhere; }
    .hc-body { padding: 0 14px 14px; display: flex; flex-direction: column; gap: 10px; min-width: 0; }
    .hc-body .field + .field, .hc-body .grid-2 + .field, .hc-body .field + .grid-2 { margin-top: 0; }
    .hc-body .field, .hc-body .grid-2 > *, .hc-vitals > * { min-width: 0; }
    .hc-body textarea { min-height: 64px; }
    .hc-body .mini-label { margin: 6px 0 0; }
    .hc-seg-wrap { position: relative; display: flex; flex-direction: column; gap: 6px; min-width: 0; }
    .hc-seg-lbl { font-size: 12px; font-weight: 650; color: var(--muted); }
    .hc-seg { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 5px; }
    .hc-seg-btn { min-height: 36px; padding: 0 4px; border-radius: 10px; border: 1px solid var(--line); background: var(--inset); color: var(--text-2); font-size: 11.5px; font-weight: 650; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; transition: background 0.14s, border-color 0.14s, color 0.14s; }
    .hc-seg-btn.is-active.is-pos { background: var(--ok-bg); border-color: var(--ok-line); color: var(--ok-ink); }
    .hc-seg-btn.is-active.is-neg { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); }
    .hc-seg-btn.is-active.is-pend { background: var(--warn-bg); border-color: var(--warn-line); color: var(--warn-ink); }
    .hc-seg-btn.is-active.is-na { background: var(--tint-2); border-color: var(--line-2); color: var(--text); }
    .hc-sr-sel { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); opacity: 0; pointer-events: none; }
    .hc-sub { border: 1px solid var(--line); border-radius: 13px; background: var(--inset); padding: 2px 10px 10px; }
    .hc-sub > summary { padding: 10px 2px; font-size: 13px; font-weight: 650; color: var(--text-2); cursor: pointer; }
    .hc-sub:not([open]) { padding-bottom: 2px; }
    .hc-item { border: 1px solid var(--line); border-radius: 14px; padding: 10px; display: flex; flex-direction: column; gap: 10px; min-width: 0; }
    .hc-sis-bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; padding: 8px 10px; border-radius: 13px; border: 1px solid var(--gold-line); background: var(--gold-soft); }
    .hc-sis-count { font-size: 12px; font-weight: 650; color: var(--gold-text); }
    .hc-sis { display: flex; flex-direction: column; gap: 8px; padding: 10px; border: 1px solid var(--line); border-radius: 13px; background: var(--inset); min-width: 0; }
    .hc-sis.is-pos { border-color: var(--ok-line); }
    .hc-sis-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .hc-sis-head > strong { font-size: 13.5px; }
    .hc-vitals { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; min-width: 0; }
    .hc-vitals .field { font-size: 11.5px; }
    .hc-vitals .field input { padding: 8px 9px; font-size: 14px; min-height: 40px; }
    .hc-next-row { display: flex; justify-content: flex-end; padding-top: 6px; border-top: 1px dashed var(--line); }
    .hc-next-row .btn { min-height: 38px; }
    .hc-ro { display: flex; justify-content: space-between; gap: 10px; flex-wrap: wrap; font-size: 13.5px; }
    .hc-ro span { color: var(--muted); }
    .hc-imc { font-size: 14px; padding: 10px 12px; border-radius: 13px; border: 1px dashed var(--gold-line); background: var(--gold-soft); }"""

    html = replace_once(html, old_css, new_css, "hc-css")

    # 3. HTML del modal #modal-hc
    old_modal_html = """  <!-- MODAL HISTORIA CLÍNICA COMPLETA (ra-hc 1.0.0, NOM-004) -->
  <div class="modal-backdrop" id="modal-hc">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="hc-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="hc-title">Historia clínica completa</h3><button type="button" class="icon-round" id="btn-close-hc" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div id="hc-resumen"></div>
      <p class="cfg-help">Borrador de apoyo (NOM-004-SSA3-2012). Solo en este teléfono, caduca con la ficha y nunca va a la IA. El expediente oficial es el de la unidad. No captures domicilio, teléfono, CURP ni correo.</p>
      <div class="btn-row">
        <button type="button" class="btn btn-primary btn-sm" id="btn-hc-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-copiar"><svg class="ic"><use href="#i-copy"/></svg>Copiar texto</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-imprimir"><svg class="ic"><use href="#i-file"/></svg>Imprimir / PDF</button>
      </div>
      <div class="btn-row">
        <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-hc-exportar"><svg class="ic gold"><use href="#i-shield"/></svg>Exportar cifrado (.ra-hc)</button>
        <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-hc-importar">Importar .ra-hc</button>
        <input type="file" id="hc-file" style="display:none" />
      </div>
      <div id="hc-status" style="margin-top:10px"></div>
      <div id="hc-form"></div>
    </div>
  </div>"""

    new_modal_html = """  <!-- MODAL HISTORIA CLÍNICA COMPLETA (ra-hc 1.0.0, NOM-004) -->
  <div class="modal-backdrop" id="modal-hc">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="hc-title">
      <div class="hc-sticky">
        <div class="modal-grab"></div>
        <div class="hc-top-row">
          <h3 id="hc-title">Historia clínica</h3>
          <span class="hc-prog-pill" id="hc-prog-text">0/12</span>
          <button type="button" class="btn btn-primary btn-sm" id="btn-hc-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar</button>
          <button type="button" class="icon-round" id="btn-close-hc" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
        </div>
        <div id="hc-resumen"></div>
        <div class="hc-prog-bar" aria-hidden="true"><div class="hc-prog-fill" id="hc-prog-fill"></div></div>
        <div class="hc-nav" id="hc-nav" role="tablist" aria-label="Secciones de historia clínica"></div>
      </div>
      <div class="hc-actions">
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-copiar"><svg class="ic"><use href="#i-copy"/></svg>Copiar texto</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-imprimir"><svg class="ic"><use href="#i-file"/></svg>Imprimir / PDF</button>
      </div>
      <details class="hc-more">
        <summary><span>Respaldo cifrado (.ra-hc) y aviso NOM-004</span><svg class="ic"><use href="#i-chevron"/></svg></summary>
        <div class="hc-more-body">
          <p class="cfg-help" style="margin:0">Borrador de apoyo (NOM-004-SSA3-2012). Solo en este teléfono, caduca con la ficha y nunca va a la IA. El expediente oficial es el de la unidad. No captures domicilio, teléfono, CURP ni correo.</p>
          <div class="btn-row" style="margin:0">
            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-hc-exportar"><svg class="ic gold"><use href="#i-shield"/></svg>Exportar cifrado (.ra-hc)</button>
            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-hc-importar">Importar .ra-hc</button>
            <input type="file" id="hc-file" style="display:none" />
          </div>
        </div>
      </details>
      <div id="hc-status"></div>
      <div id="hc-form"></div>
    </div>
  </div>"""

    html = replace_once(html, old_modal_html, new_modal_html, "hc-modal-html")

    # 4. JS de construcción, navegación rápida, píldoras 1-toque y progreso
    old_hc_js = """      const hcEstSel = (p, secId) => hcCampo(p, "Estado de esta sección", "sel", { opts: RAHC.estados.map((e) => [e, RAHC.etiquetaEstado(e, true, secId)]) });
      const hcGrid = (arr) => '<div class="grid-2">' + arr.join("") + "</div>";
      function hcLista(p, titulo, campos) {
        const arr = hcGet(p) || [];
        let h = '<div class="mini-label">' + escapeHtml(titulo) + "</div>";
        arr.forEach((it, i) => {
          h += '<div class="hc-item">' + campos.map((c) => hcCampo(p + "." + i + "." + c.k, c.l, c.t || "txt", c)).join("") +
            '<button type="button" class="btn btn-ghost-gold btn-sm" data-hc-del="' + p + '" data-i="' + i + '">Quitar</button></div>';
        });
        return h + '<button type="button" class="btn btn-secondary btn-sm" data-hc-add="' + p + '"><svg class="ic"><use href="#i-plus"/></svg>Agregar</button>';
      }
      const HC_VIVO = [["", "—"], ["true", "Vivo"], ["false", "Finado"]];
      const HC_ANTEC = [{ k: "texto", l: "Descripción" }, { k: "fecha", l: "Fecha o año" }, { k: "detalle", l: "Detalle" }];
      const HC_BODY = {
        identificacion: () => '<p class="cfg-help">Nombre solo local. Sin domicilio, teléfono, CURP ni correo.</p>' + hcCampo("identificacion.nombre", "Nombre (solo local)", "txt") +
          hcGrid([
            hcCampo("identificacion.iniciales", "Iniciales", "txt"), hcCampo("identificacion.edad.valor", "Edad", "num"),
            hcCampo("identificacion.edad.unidad", "Unidad de edad", "sel", { opts: [["a", "Años"], ["m", "Meses"], ["d", "Días"]] }),
            hcCampo("identificacion.sexo", "Sexo", "sel", { opts: [["", "--"], ["M", "Masculino"], ["F", "Femenino"]] }),
            hcCampo("identificacion.folio", "Cama / Exp.", "txt"), hcCampo("identificacion.fecha", "Fecha", "date"),
            hcCampo("identificacion.interrogatorio", "Interrogatorio", "sel", { opts: [["directo", "Directo"], ["indirecto", "Indirecto"], ["mixto", "Mixto"]] }),
            hcCampo("identificacion.informante", "Informante", "txt"), hcCampo("identificacion.ocupacion", "Ocupación", "txt"),
            hcCampo("identificacion.escolaridad", "Escolaridad", "txt"), hcCampo("identificacion.estadoCivil", "Estado civil", "txt"),
            hcCampo("identificacion.grupoEtnico", "Grupo étnico", "txt"), hcCampo("identificacion.lengua", "Lengua", "txt")
          ]),
        ahf: () => hcEstSel("ahf.estado") + hcLista("ahf.items", "Antecedentes familiares", [{ k: "parentesco", l: "Parentesco" }, { k: "padecimiento", l: "Padecimiento" }, { k: "vivo", l: "¿Vive?", t: "bool", opts: HC_VIVO }]) + hcCampo("ahf.texto", "Notas", "area"),
        apnp: () => hcEstSel("apnp.estado") + hcGrid([
          hcCampo("apnp.tabaquismo.estado", "Tabaquismo", "sel", { opts: [["", "--"], ["nunca", "Nunca"], ["exfumador", "Exfumador"], ["actual", "Actual"]] }),
          hcCampo("apnp.tabaquismo.cigDia", "Cigarros por día", "num"), hcCampo("apnp.tabaquismo.anios", "Años fumando", "num"), hcCampo("apnp.tabaquismo.it", "Índice tabáquico", "num"),
          hcCampo("apnp.alcohol.estado", "Alcohol", "sel", { opts: [["", "--"]].concat(RAHC.estados.map((e) => [e, HC_ESTADO_ET[e]])) }), hcCampo("apnp.alcohol.texto", "Alcohol: detalle", "txt"),
          hcCampo("apnp.sustancias.estado", "Otras sustancias", "sel", { opts: [["", "--"]].concat(RAHC.estados.map((e) => [e, HC_ESTADO_ET[e]])) }), hcCampo("apnp.sustancias.texto", "Sustancias: detalle", "txt")
        ]) + hcCampo("apnp.vivienda", "Vivienda y servicios", "txt") + hcCampo("apnp.alimentacion", "Alimentación", "txt") + hcCampo("apnp.actividadFisica", "Actividad física", "txt") +
          hcCampo("apnp.inmunizaciones", "Inmunizaciones", "txt") + hcCampo("apnp.zoonosis", "Zoonosis", "txt") + hcCampo("apnp.texto", "Notas", "area"),
        app: () => hcEstSel("app.estado") +
          hcLista("app.cronicos", "Enfermedades crónicas", [{ k: "texto", l: "Padecimiento" }, { k: "desde", l: "Desde (año)" }, { k: "tratamiento", l: "Tratamiento" }]) +
          hcLista("app.quirurgicos", "Quirúrgicos", HC_ANTEC) + hcLista("app.traumaticos", "Traumáticos", HC_ANTEC) +
          hcLista("app.transfusionales", "Transfusionales", HC_ANTEC) + hcLista("app.hospitalizaciones", "Hospitalizaciones previas", HC_ANTEC) +
          '<div class="mini-label">Alergias</div>' + hcEstSel("app.alergias.estado") +
          hcLista("app.alergias.items", "Alergias referidas", [{ k: "agente", l: "Agente" }, { k: "reaccion", l: "Reacción" }, { k: "gravedad", l: "Gravedad" }]) +
          hcLista("app.medicamentos", "Medicamentos actuales", [{ k: "nombre", l: "Medicamento" }, { k: "dosis", l: "Dosis" }, { k: "via", l: "Vía" }, { k: "frecuencia", l: "Frecuencia" }]) +
          hcCampo("app.texto", "Notas", "area"),
        ago: () => {
          if (hcGet("ago.estado") === "no aplica") return hcEstSel("ago.estado") + '<p class="cfg-help">Marcado como «No aplica». Cambia el estado para capturar antecedentes gineco-obstétricos.</p>';
          return hcEstSel("ago.estado") + hcGrid([
            hcCampo("ago.menarca", "Menarca (años)", "num"), hcCampo("ago.ritmo", "Ritmo menstrual", "txt"), hcCampo("ago.fum", "FUM", "date"), hcCampo("ago.ivsa", "IVSA (años)", "num"),
            hcCampo("ago.g", "Gestas", "num"), hcCampo("ago.p", "Partos", "num"), hcCampo("ago.c", "Cesáreas", "num"), hcCampo("ago.a", "Abortos", "num"), hcCampo("ago.e", "Ectópicos", "num"),
            hcCampo("ago.menopausia", "Menopausia (años)", "num")
          ]) + hcCampo("ago.mpf", "Método de planificación", "txt") + hcCampo("ago.citologia", "Citología cervical", "txt") + hcCampo("ago.mastografia", "Mastografía", "txt") + hcCampo("ago.texto", "Notas", "area");
        },
        padecimientoActual: () => hcEstSel("estadoSecciones.padecimientoActual", "padecimientoActual") + hcCampo("padecimientoActual.inicio", "Inicio", "txt") + hcCampo("padecimientoActual.texto", "Descripción", "area", { rows: 5 }),
        sistemas: () => RAHC.sistemas.map((s) => '<div class="hc-sis"><strong>' + escapeHtml(s[1]) + "</strong>" +
          hcCampo("sistemas." + s[0] + ".estado", "Estado", "sel", { opts: RAHC.estados.map((e) => [e, HC_ESTADO_ET[e]]) }) + hcCampo("sistemas." + s[0] + ".texto", "Detalle", "txt") + "</div>").join(""),
        exploracion: () => {
          const im = hcGet("exploracion.signos.imc"), avT = hcAvisoTalla(hcGet("exploracion.signos.talla_cm"));
          return hcEstSel("estadoSecciones.exploracion", "exploracion") + '<div class="mini-label">Signos vitales</div>' + hcGrid([
            hcCampo("exploracion.signos.taS", "TA sistólica", "num"), hcCampo("exploracion.signos.taD", "TA diastólica", "num"),
            hcCampo("exploracion.signos.fc", "FC (lpm)", "num"), hcCampo("exploracion.signos.fr", "FR (rpm)", "num"),
            hcCampo("exploracion.signos.temp_c", "Temp (°C)", "num"), hcCampo("exploracion.signos.spo2", "SpO₂ (%)", "num"),
            hcCampo("exploracion.signos.glucosa_mgdl", "Glucosa (mg/dL)", "num"), hcCampo("exploracion.signos.peso_kg", "Peso (kg)", "num"),
            hcCampo("exploracion.signos.talla_cm", "Talla (cm)", "num")
          ]) + '<div class="hc-imc">IMC: <strong id="hc-imc">' + (im == null ? "—" : escapeHtml(im)) + '</strong> kg/m² (se calcula con peso y talla)<span id="hc-imc-aviso" style="color:var(--danger-ink);font-weight:600">' + escapeHtml(avT) + "</span></div>" +
            hcCampo("exploracion.habitus", "Habitus exterior", "txt") + hcCampo("exploracion.cabeza", "Cabeza", "txt") + hcCampo("exploracion.cuello", "Cuello", "txt") +
            hcCampo("exploracion.torax", "Tórax", "txt") + hcCampo("exploracion.abdomen", "Abdomen", "txt") + hcCampo("exploracion.genitales", "Genitales", "txt") +
            hcCampo("exploracion.extremidades", "Extremidades", "txt") + hcCampo("exploracion.neurologico", "Neurológico", "txt") + hcCampo("exploracion.piel", "Piel y tegumentos", "txt");
        },
        resultadosPrevios: () => hcEstSel("estadoSecciones.resultadosPrevios", "resultadosPrevios") + hcLista("resultadosPrevios", "Estudios y resultados", [{ k: "fecha", l: "Fecha" }, { k: "estudio", l: "Estudio" }, { k: "resultado", l: "Resultado", t: "area", rows: 2 }]),
        diagnosticos: () => hcEstSel("estadoSecciones.diagnosticos", "diagnosticos") + hcLista("diagnosticos", "Diagnósticos", [
          { k: "texto", l: "Diagnóstico" }, { k: "cie10.codigo", l: "CIE-10 código (manual)" }, { k: "cie10.texto", l: "CIE-10 texto (manual)" },
          { k: "tipo", l: "Tipo", t: "sel", opts: [["principal", "Principal"], ["secundario", "Secundario"]] },
          { k: "certeza", l: "Certeza", t: "sel", opts: [["presuntivo", "Presuntivo"], ["confirmado", "Confirmado"]] }
        ]),
        plan: () => hcEstSel("estadoSecciones.plan", "plan") + hcCampo("plan.texto", "Plan", "area") + hcCampo("plan.estudios", "Estudios solicitados", "area", { rows: 2 }) + hcCampo("plan.interconsultas", "Interconsultas", "area", { rows: 2 }) + hcCampo("plan.tratamiento", "Tratamiento", "area"),
        pronostico: () => hcEstSel("estadoSecciones.pronostico", "pronostico") + hcCampo("pronostico.vida", "Para la vida", "txt") + hcCampo("pronostico.funcion", "Para la función", "txt") + hcCampo("pronostico.texto", "Notas", "area", { rows: 2 }),
        firma: () => {
          const m = hcMedicoEfectivo(hcDoc), imp = hcEsFirmaImportada(hcDoc);
          const ayuda = imp
            ? "Historia importada: se conserva el médico autor del archivo. La firma es autógrafa al imprimir: la app nunca guarda imagen de firma."
            : "Se copian de «Datos del médico» (Receta). La firma es autógrafa al imprimir: la app nunca guarda imagen de firma.";
          return '<p class="cfg-help">' + ayuda + "</p>" +
            [["Médico", m.nombre], ["Título", m.tituloProf], ["Cédula profesional", m.cedula], ["Institución del título", m.titulo]].map((r) => '<div class="hc-ro"><span>' + r[0] + "</span><strong>" + (escapeHtml(r[1]) || "—") + "</strong></div>").join("");
        }
      };
      function hcBadge(id) {
        const e = HC_EST_PATH[id] ? hcGet(HC_EST_PATH[id]) : "";
        return e ? '<span class="badge ' + (e === "positivo" ? "ok" : e === "no interrogado" ? "warn" : "") + '">' + escapeHtml(RAHC.etiquetaEstado(e, true, id)) + "</span>" : "";
      }
      function hcSeccionHtml(s, i) {
        return '<details class="hc-sec" data-sec="' + s.id + '"' + (hcAbiertos[s.id] ? " open" : "") + '><summary><span class="hc-sec-t">' + (i + 1) + ". " + escapeHtml(s.etiqueta) +
          '</span><span class="hc-badge">' + hcBadge(s.id) + '</span><svg class="ic chev"><use href="#i-chevron"/></svg></summary><div class="hc-body">' + HC_BODY[s.id]() + "</div></details>";
      }
      function hcRender() {
        if (!hcDoc) return;
        const modal = $("modal-hc").querySelector(".modal"), st = modal.scrollTop;
        $("hc-form").innerHTML = RAHC.secciones.map(hcSeccionHtml).join("");
        modal.scrollTop = st;
        const id = hcDoc.identificacion, ed = id.edad && id.edad.valor != null ? id.edad.valor + " " + (id.edad.unidad === "m" ? "meses" : id.edad.unidad === "d" ? "días" : "a") : "";
        const cad = hcDoc.caduca ? new Date(hcDoc.caduca) : null;
        $("hc-resumen").textContent = [id.iniciales || initialsOf(id.nombre), ed, id.sexo].filter(Boolean).join(" · ") +
          (cad && !isNaN(cad.getTime()) ? " · caduca con la ficha: " + formatFechaMx(cad) + " " + cad.toLocaleTimeString("es-MX", { hour: "2-digit", minute: "2-digit" }) : "");
      }

      function hcAbrir(fichaId) {
        const f = fichas.find((x) => x.id === fichaId);
        if (!f) { showToast("Guarda primero la ficha del paciente."); return; }
        const guardada = hcLeerMapa()[fichaId];
        hcDoc = guardada ? RAHC.normalizar(guardada) : hcCrear(f);
        hcFichaId = fichaId; hcSucio = false;
        if (f.expiresAt) hcDoc.caduca = RAHC.isoLocal(f.expiresAt);
        if (!hcEsFirmaImportada(hcDoc)) hcDoc.firma = RAHC.firmaDesde(readMedico());
        hcMensaje(guardada ? "" : "Historia nueva: se guarda en cuanto captures algo.", "");
        hcRender();
        $("modal-hc").classList.add("open");
      }
      function hcCerrar() {
        /* v1.5.1: si no se pudo guardar (cuota), la hoja sigue abierta con el aviso para poder exportar */
        if (hcSucio && hcDoc && hcFichaId && !hcGuardar(true)) return;
        clearTimeout(hcTimer);
        $("modal-hc").classList.remove("open");
        hcDoc = null; hcFichaId = null; hcSucio = false;
        updatePxIndicators();
      }

      function hcAlCambiar(e) {
        const el = e.target && e.target.closest ? e.target.closest("[data-hc]") : null;
        if (!el || !hcDoc) return;
        const p = el.dataset.hc, t = el.dataset.t;
        let v = el.value;
        if (t === "num") v = v === "" || isNaN(Number(v)) ? null : Number(v);
        else if (t === "bool") v = v === "true" ? true : v === "false" ? false : null;
        hcSet(p, v);
        if (p === "exploracion.signos.peso_kg" || p === "exploracion.signos.talla_cm") {
          const imc = RAHC.calcIMC(hcGet("exploracion.signos.peso_kg"), hcGet("exploracion.signos.talla_cm"));
          hcSet("exploracion.signos.imc", imc);
          if ($("hc-imc")) $("hc-imc").textContent = imc == null ? "—" : String(imc);
          if ($("hc-imc-aviso")) $("hc-imc-aviso").textContent = hcAvisoTalla(hcGet("exploracion.signos.talla_cm"));
        }
        const det = el.closest("details"), sec = det ? det.dataset.sec : "";
        if (p === "identificacion.sexo") {
          const ago = hcDoc.ago.estado;
          if (v === "F" && ago === "no aplica") { hcDoc.ago.estado = "no interrogado"; hcRender(); }
          else if (v === "M" && ago === "no interrogado") { hcDoc.ago.estado = "no aplica"; hcRender(); }
        } else if (p === "ago.estado") {
          hcRender();
        } else if (sec && HC_EST_PATH[sec] === p) {
          det.querySelector(".hc-badge").innerHTML = hcBadge(sec);
        }
        hcProgramar();
      }
      function hcAlClic(e) {
        const add = e.target.closest("[data-hc-add]"), del = e.target.closest("[data-hc-del]");
        if (!hcDoc || (!add && !del)) return;
        if (add) {
          const p = add.dataset.hcAdd;
          if (!HC_BLANK[p]) return;
          if (!Array.isArray(hcGet(p))) hcSet(p, []);
          hcGet(p).push(HC_BLANK[p]());
        } else {
          const arr = hcGet(del.dataset.hcDel);
          if (Array.isArray(arr)) arr.splice(Number(del.dataset.i), 1);
        }
        hcRender(); hcProgramar();
      }
      $("hc-form").addEventListener("input", hcAlCambiar);
      $("hc-form").addEventListener("change", hcAlCambiar);
      $("hc-form").addEventListener("click", hcAlClic);
      $("hc-form").addEventListener("toggle", (e) => { const d = e.target; if (d && d.dataset && d.dataset.sec) hcAbiertos[d.dataset.sec] = d.open; }, true);"""

    new_hc_js = """      const HC_NAV_SHORT = {
        identificacion: "Ident.", ahf: "AHF", apnp: "APNP", app: "APP", ago: "AGO",
        padecimientoActual: "PA", sistemas: "Sistemas", exploracion: "EF",
        resultadosPrevios: "Estudios", diagnosticos: "Dx", plan: "Plan", pronostico: "Pron.", firma: "Firma"
      };
      const HC_SEG_CLS = { "positivo": "is-pos", "negado": "is-neg", "no interrogado": "is-pend", "no aplica": "is-na" };
      const HC_SEG_SHORT = { "positivo": "Positivo", "negado": "Negado", "no interrogado": "Pendiente", "no aplica": "N/A" };
      function hcEstSegHtml(p, secId, label) {
        const cur = String(hcGet(p) || "no interrogado");
        const opts = RAHC.estados.map((e) => [e, RAHC.etiquetaEstado(e, true, secId)]);
        return '<div class="hc-seg-wrap">' +
          (label ? '<span class="hc-seg-lbl">' + escapeHtml(label) + "</span>" : "") +
          '<div class="hc-seg" role="group"' + (label ? ' aria-label="' + escapeHtml(label) + '"' : "") + ">" +
          opts.map((o) => '<button type="button" class="hc-seg-btn ' + (HC_SEG_CLS[o[0]] || "") + (o[0] === cur ? " is-active" : "") + '" data-hc-seg-path="' + p + '" data-hc-seg-val="' + o[0] + '" title="' + escapeHtml(o[1]) + '">' + escapeHtml(HC_SEG_SHORT[o[0]] || o[1]) + "</button>").join("") +
          '</div><select class="hc-sr-sel" tabindex="-1" aria-hidden="true" data-hc="' + p + '" data-t="sel">' +
          opts.map((o) => '<option value="' + escapeHtml(o[0]) + '"' + (o[0] === cur ? " selected" : "") + ">" + escapeHtml(o[1]) + "</option>").join("") +
          "</select></div>";
      }
      const hcEstSel = (p, secId) => hcEstSegHtml(p, secId, "Estado de esta sección");
      const hcGrid = (arr) => '<div class="grid-2">' + arr.join("") + "</div>";
      function hcLista(p, titulo, campos) {
        const arr = hcGet(p) || [];
        let h = '<div class="mini-label">' + escapeHtml(titulo) + "</div>";
        arr.forEach((it, i) => {
          h += '<div class="hc-item">' + campos.map((c) => hcCampo(p + "." + i + "." + c.k, c.l, c.t || "txt", c)).join("") +
            '<button type="button" class="btn btn-ghost-gold btn-sm" data-hc-del="' + p + '" data-i="' + i + '">Quitar</button></div>';
        });
        return h + '<button type="button" class="btn btn-secondary btn-sm" data-hc-add="' + p + '"><svg class="ic"><use href="#i-plus"/></svg>Agregar</button>';
      }
      const HC_VIVO = [["", "—"], ["true", "Vivo"], ["false", "Finado"]];
      const HC_ANTEC = [{ k: "texto", l: "Descripción" }, { k: "fecha", l: "Fecha o año" }, { k: "detalle", l: "Detalle" }];
      const HC_BODY = {
        identificacion: () => '<p class="cfg-help">Nombre solo local. Sin domicilio, teléfono, CURP ni correo.</p>' + hcCampo("identificacion.nombre", "Nombre (solo local)", "txt") +
          hcGrid([
            hcCampo("identificacion.iniciales", "Iniciales", "txt"), hcCampo("identificacion.edad.valor", "Edad", "num"),
            hcCampo("identificacion.edad.unidad", "Unidad de edad", "sel", { opts: [["a", "Años"], ["m", "Meses"], ["d", "Días"]] }),
            hcCampo("identificacion.sexo", "Sexo", "sel", { opts: [["", "--"], ["M", "Masculino"], ["F", "Femenino"]] }),
            hcCampo("identificacion.folio", "Cama / Exp.", "txt"),
            hcCampo("identificacion.interrogatorio", "Interrogatorio", "sel", { opts: [["directo", "Directo"], ["indirecto", "Indirecto"], ["mixto", "Mixto"]] })
          ]) +
          '<details class="hc-sub"><summary>Datos complementarios NOM-004 (opcional)</summary><div style="display:flex;flex-direction:column;gap:10px;padding-top:4px">' +
          hcGrid([
            hcCampo("identificacion.fecha", "Fecha", "date"), hcCampo("identificacion.informante", "Informante", "txt"),
            hcCampo("identificacion.ocupacion", "Ocupación", "txt"), hcCampo("identificacion.escolaridad", "Escolaridad", "txt"),
            hcCampo("identificacion.estadoCivil", "Estado civil", "txt"), hcCampo("identificacion.grupoEtnico", "Grupo étnico", "txt"),
            hcCampo("identificacion.lengua", "Lengua", "txt")
          ]) + "</div></details>",
        ahf: () => hcEstSel("ahf.estado") + hcLista("ahf.items", "Antecedentes familiares", [{ k: "parentesco", l: "Parentesco" }, { k: "padecimiento", l: "Padecimiento" }, { k: "vivo", l: "¿Vive?", t: "bool", opts: HC_VIVO }]) + hcCampo("ahf.texto", "Notas", "area"),
        apnp: () => hcEstSel("apnp.estado") + hcGrid([
          hcCampo("apnp.tabaquismo.estado", "Tabaquismo", "sel", { opts: [["", "--"], ["nunca", "Nunca"], ["exfumador", "Exfumador"], ["actual", "Actual"]] }),
          hcCampo("apnp.tabaquismo.cigDia", "Cigarros por día", "num"), hcCampo("apnp.tabaquismo.anios", "Años fumando", "num"), hcCampo("apnp.tabaquismo.it", "Índice tabáquico", "num"),
          hcCampo("apnp.alcohol.estado", "Alcohol", "sel", { opts: [["", "--"]].concat(RAHC.estados.map((e) => [e, HC_ESTADO_ET[e]])) }), hcCampo("apnp.alcohol.texto", "Alcohol: detalle", "txt"),
          hcCampo("apnp.sustancias.estado", "Otras sustancias", "sel", { opts: [["", "--"]].concat(RAHC.estados.map((e) => [e, HC_ESTADO_ET[e]])) }), hcCampo("apnp.sustancias.texto", "Sustancias: detalle", "txt")
        ]) + hcCampo("apnp.vivienda", "Vivienda y servicios", "txt") + hcCampo("apnp.alimentacion", "Alimentación", "txt") + hcCampo("apnp.actividadFisica", "Actividad física", "txt") +
          hcCampo("apnp.inmunizaciones", "Inmunizaciones", "txt") + hcCampo("apnp.zoonosis", "Zoonosis", "txt") + hcCampo("apnp.texto", "Notas", "area"),
        app: () => hcEstSel("app.estado") +
          hcLista("app.cronicos", "Enfermedades crónicas", [{ k: "texto", l: "Padecimiento" }, { k: "desde", l: "Desde (año)" }, { k: "tratamiento", l: "Tratamiento" }]) +
          hcLista("app.quirurgicos", "Quirúrgicos", HC_ANTEC) + hcLista("app.traumaticos", "Traumáticos", HC_ANTEC) +
          hcLista("app.transfusionales", "Transfusionales", HC_ANTEC) + hcLista("app.hospitalizaciones", "Hospitalizaciones previas", HC_ANTEC) +
          '<div class="mini-label">Alergias</div>' + hcEstSel("app.alergias.estado") +
          hcLista("app.alergias.items", "Alergias referidas", [{ k: "agente", l: "Agente" }, { k: "reaccion", l: "Reacción" }, { k: "gravedad", l: "Gravedad" }]) +
          hcLista("app.medicamentos", "Medicamentos actuales", [{ k: "nombre", l: "Medicamento" }, { k: "dosis", l: "Dosis" }, { k: "via", l: "Vía" }, { k: "frecuencia", l: "Frecuencia" }]) +
          hcCampo("app.texto", "Notas", "area"),
        ago: () => {
          if (hcGet("ago.estado") === "no aplica") return hcEstSel("ago.estado") + '<p class="cfg-help">Marcado como «No aplica». Cambia el estado para capturar antecedentes gineco-obstétricos.</p>';
          return hcEstSel("ago.estado") + hcGrid([
            hcCampo("ago.menarca", "Menarca (años)", "num"), hcCampo("ago.ritmo", "Ritmo menstrual", "txt"), hcCampo("ago.fum", "FUM", "date"), hcCampo("ago.ivsa", "IVSA (años)", "num"),
            hcCampo("ago.g", "Gestas", "num"), hcCampo("ago.p", "Partos", "num"), hcCampo("ago.c", "Cesáreas", "num"), hcCampo("ago.a", "Abortos", "num"), hcCampo("ago.e", "Ectópicos", "num"),
            hcCampo("ago.menopausia", "Menopausia (años)", "num")
          ]) + hcCampo("ago.mpf", "Método de planificación", "txt") + hcCampo("ago.citologia", "Citología cervical", "txt") + hcCampo("ago.mastografia", "Mastografía", "txt") + hcCampo("ago.texto", "Notas", "area");
        },
        padecimientoActual: () => hcEstSel("estadoSecciones.padecimientoActual", "padecimientoActual") + hcCampo("padecimientoActual.inicio", "Inicio", "txt") + hcCampo("padecimientoActual.texto", "Descripción", "area", { rows: 5 }),
        sistemas: () => {
          const pend = RAHC.sistemas.filter((s) => (hcGet("sistemas." + s[0] + ".estado") || "no interrogado") === "no interrogado").length;
          return '<div class="hc-sis-bar"><span class="hc-sis-count" id="hc-sis-count">' +
            (pend ? pend + " de " + RAHC.sistemas.length + " pendientes" : "Todos interrogados") +
            '</span><button type="button" class="btn btn-ghost-gold btn-sm" data-hc-sis-all="negado"><svg class="ic gold"><use href="#i-check"/></svg>Marcar pendientes negados</button></div>' +
            RAHC.sistemas.map((s) => {
              const est = hcGet("sistemas." + s[0] + ".estado") || "no interrogado";
              return '<div class="hc-sis' + (est === "positivo" ? " is-pos" : "") + '"><div class="hc-sis-head"><strong>' + escapeHtml(s[1]) + "</strong></div>" +
                hcEstSegHtml("sistemas." + s[0] + ".estado", "sistemas", "") +
                hcCampo("sistemas." + s[0] + ".texto", "Detalle", "txt", { ph: "Hallazgos o síntomas..." }) + "</div>";
            }).join("");
        },
        exploracion: () => {
          const im = hcGet("exploracion.signos.imc"), avT = hcAvisoTalla(hcGet("exploracion.signos.talla_cm"));
          return hcEstSel("estadoSecciones.exploracion", "exploracion") + '<div class="mini-label">Signos vitales</div><div class="hc-vitals">' +
            hcCampo("exploracion.signos.taS", "TA sistólica", "num") + hcCampo("exploracion.signos.taD", "TA diastólica", "num") +
            hcCampo("exploracion.signos.fc", "FC (lpm)", "num") + hcCampo("exploracion.signos.fr", "FR (rpm)", "num") +
            hcCampo("exploracion.signos.temp_c", "Temp (°C)", "num") + hcCampo("exploracion.signos.spo2", "SpO₂ (%)", "num") +
            hcCampo("exploracion.signos.glucosa_mgdl", "Gluc (mg/dL)", "num") + hcCampo("exploracion.signos.peso_kg", "Peso (kg)", "num") +
            hcCampo("exploracion.signos.talla_cm", "Talla (cm)", "num") +
            '</div><div class="hc-imc">IMC: <strong id="hc-imc">' + (im == null ? "—" : escapeHtml(im)) + '</strong> kg/m² (se calcula con peso y talla)<span id="hc-imc-aviso" style="color:var(--danger-ink);font-weight:600">' + escapeHtml(avT) + "</span></div>" +
            hcCampo("exploracion.habitus", "Habitus exterior", "txt") + hcCampo("exploracion.cabeza", "Cabeza", "txt") + hcCampo("exploracion.cuello", "Cuello", "txt") +
            hcCampo("exploracion.torax", "Tórax", "txt") + hcCampo("exploracion.abdomen", "Abdomen", "txt") + hcCampo("exploracion.genitales", "Genitales", "txt") +
            hcCampo("exploracion.extremidades", "Extremidades", "txt") + hcCampo("exploracion.neurologico", "Neurológico", "txt") + hcCampo("exploracion.piel", "Piel y tegumentos", "txt");
        },
        resultadosPrevios: () => hcEstSel("estadoSecciones.resultadosPrevios", "resultadosPrevios") + hcLista("resultadosPrevios", "Estudios y resultados", [{ k: "fecha", l: "Fecha" }, { k: "estudio", l: "Estudio" }, { k: "resultado", l: "Resultado", t: "area", rows: 2 }]),
        diagnosticos: () => hcEstSel("estadoSecciones.diagnosticos", "diagnosticos") + hcLista("diagnosticos", "Diagnósticos", [
          { k: "texto", l: "Diagnóstico" }, { k: "cie10.codigo", l: "CIE-10 código (manual)" }, { k: "cie10.texto", l: "CIE-10 texto (manual)" },
          { k: "tipo", l: "Tipo", t: "sel", opts: [["principal", "Principal"], ["secundario", "Secundario"]] },
          { k: "certeza", l: "Certeza", t: "sel", opts: [["presuntivo", "Presuntivo"], ["confirmado", "Confirmado"]] }
        ]),
        plan: () => hcEstSel("estadoSecciones.plan", "plan") + hcCampo("plan.texto", "Plan", "area") + hcCampo("plan.estudios", "Estudios solicitados", "area", { rows: 2 }) + hcCampo("plan.interconsultas", "Interconsultas", "area", { rows: 2 }) + hcCampo("plan.tratamiento", "Tratamiento", "area"),
        pronostico: () => hcEstSel("estadoSecciones.pronostico", "pronostico") + hcCampo("pronostico.vida", "Para la vida", "txt") + hcCampo("pronostico.funcion", "Para la función", "txt") + hcCampo("pronostico.texto", "Notas", "area", { rows: 2 }),
        firma: () => {
          const m = hcMedicoEfectivo(hcDoc), imp = hcEsFirmaImportada(hcDoc);
          const ayuda = imp
            ? "Historia importada: se conserva el médico autor del archivo. La firma es autógrafa al imprimir: la app nunca guarda imagen de firma."
            : "Se copian de «Datos del médico» (Receta). La firma es autógrafa al imprimir: la app nunca guarda imagen de firma.";
          return '<p class="cfg-help">' + ayuda + "</p>" +
            [["Médico", m.nombre], ["Título", m.tituloProf], ["Cédula profesional", m.cedula], ["Institución del título", m.titulo]].map((r) => '<div class="hc-ro"><span>' + r[0] + "</span><strong>" + (escapeHtml(r[1]) || "—") + "</strong></div>").join("");
        }
      };
      function hcEstadoSec(id) {
        if (!hcDoc) return "no interrogado";
        if (id === "identificacion") {
          const d = hcDoc.identificacion || {};
          return (d.nombre || d.iniciales || (d.edad && d.edad.valor != null)) ? "positivo" : "no interrogado";
        }
        if (id === "sistemas") {
          const sts = RAHC.sistemas.map((s) => hcGet("sistemas." + s[0] + ".estado") || "no interrogado");
          if (sts.some((x) => x === "positivo")) return "positivo";
          if (sts.some((x) => x !== "no interrogado")) return "negado";
          return "no interrogado";
        }
        if (id === "firma") return hcTieneFirma(hcDoc.firma) ? "positivo" : "no interrogado";
        return HC_EST_PATH[id] ? (hcGet(HC_EST_PATH[id]) || "no interrogado") : "no interrogado";
      }
      function hcProgreso() {
        const secs = RAHC.secciones.filter((s) => s.id !== "firma");
        const done = secs.filter((s) => hcEstadoSec(s.id) !== "no interrogado").length;
        return { done, total: secs.length, pct: Math.round((done / secs.length) * 100) };
      }
      function hcActualizarProgreso() {
        if (!hcDoc) return;
        const p = hcProgreso();
        if ($("hc-prog-text")) $("hc-prog-text").textContent = p.done + "/" + p.total;
        if ($("hc-prog-fill")) $("hc-prog-fill").style.width = p.pct + "%";
        if ($("hc-nav")) {
          $("hc-nav").querySelectorAll("[data-hc-jump]").forEach((btn) => {
            const id = btn.dataset.hcJump, st = hcEstadoSec(id);
            btn.classList.toggle("is-open", !!hcAbiertos[id]);
            btn.classList.toggle("is-ok", st === "positivo");
            btn.classList.toggle("is-neg", st === "negado");
            btn.classList.toggle("is-na", st === "no aplica");
            btn.setAttribute("aria-selected", hcAbiertos[id] ? "true" : "false");
          });
        }
        if ($("hc-sis-count")) {
          const pend = RAHC.sistemas.filter((s) => (hcGet("sistemas." + s[0] + ".estado") || "no interrogado") === "no interrogado").length;
          $("hc-sis-count").textContent = pend ? pend + " de " + RAHC.sistemas.length + " pendientes" : "Todos interrogados";
        }
      }
      function hcBadge(id) {
        const e = HC_EST_PATH[id] ? hcGet(HC_EST_PATH[id]) : "";
        return e ? '<span class="badge ' + (e === "positivo" ? "ok" : e === "no interrogado" ? "warn" : "") + '">' + escapeHtml(RAHC.etiquetaEstado(e, true, id)) + "</span>" : "";
      }
      function hcSeccionHtml(s, i) {
        const sig = RAHC.secciones[i + 1];
        const nextRow = sig ? '<div class="hc-next-row"><button type="button" class="btn btn-secondary btn-sm" data-hc-next="' + sig.id + '">Siguiente: ' + escapeHtml(HC_NAV_SHORT[sig.id] || sig.etiqueta) + ' <svg class="ic"><use href="#i-arrow"/></svg></button></div>' : "";
        return '<details class="hc-sec" data-sec="' + s.id + '"' + (hcAbiertos[s.id] ? " open" : "") + '><summary><span class="hc-sec-t">' + (i + 1) + ". " + escapeHtml(s.etiqueta) +
          '</span><span class="hc-badge">' + hcBadge(s.id) + '</span><svg class="ic chev"><use href="#i-chevron"/></svg></summary><div class="hc-body">' + HC_BODY[s.id]() + nextRow + "</div></details>";
      }
      function hcNavHtml() {
        return RAHC.secciones.map((s) => '<button type="button" role="tab" class="hc-pill" data-hc-jump="' + s.id + '"><span class="hc-pill-dot"></span>' + escapeHtml(HC_NAV_SHORT[s.id] || s.etiqueta) + "</button>").join("");
      }
      function hcIrASeccion(targetId, cerrarId) {
        if (!targetId || !hcDoc) return;
        if (cerrarId && cerrarId !== targetId) {
          hcAbiertos[cerrarId] = false;
          const prev = $("hc-form").querySelector('details.hc-sec[data-sec="' + cerrarId + '"]');
          if (prev) prev.open = false;
        }
        hcAbiertos[targetId] = true;
        const det = $("hc-form").querySelector('details.hc-sec[data-sec="' + targetId + '"]');
        if (det) {
          det.open = true;
          try { det.scrollIntoView({ behavior: "smooth", block: "start" }); } catch {}
        }
        hcActualizarProgreso();
      }
      function hcRender() {
        if (!hcDoc) return;
        const modal = $("modal-hc").querySelector(".modal"), st = modal.scrollTop;
        $("hc-form").innerHTML = RAHC.secciones.map(hcSeccionHtml).join("");
        if ($("hc-nav")) $("hc-nav").innerHTML = hcNavHtml();
        modal.scrollTop = st;
        const id = hcDoc.identificacion, ed = id.edad && id.edad.valor != null ? id.edad.valor + " " + (id.edad.unidad === "m" ? "meses" : id.edad.unidad === "d" ? "días" : "a") : "";
        const cad = hcDoc.caduca ? new Date(hcDoc.caduca) : null;
        $("hc-resumen").textContent = [id.iniciales || initialsOf(id.nombre), ed, id.sexo].filter(Boolean).join(" · ") +
          (cad && !isNaN(cad.getTime()) ? " · caduca con la ficha: " + formatFechaMx(cad) + " " + cad.toLocaleTimeString("es-MX", { hour: "2-digit", minute: "2-digit" }) : "");
        hcActualizarProgreso();
      }

      function hcAbrir(fichaId) {
        const f = fichas.find((x) => x.id === fichaId);
        if (!f) { showToast("Guarda primero la ficha del paciente."); return; }
        const guardada = hcLeerMapa()[fichaId];
        hcDoc = guardada ? RAHC.normalizar(guardada) : hcCrear(f);
        hcFichaId = fichaId; hcSucio = false;
        if (!guardada) {
          const d = hcDoc.identificacion || {};
          hcAbiertos = (d.nombre || (d.edad && d.edad.valor != null)) ? { padecimientoActual: true } : { identificacion: true };
        }
        if (f.expiresAt) hcDoc.caduca = RAHC.isoLocal(f.expiresAt);
        if (!hcEsFirmaImportada(hcDoc)) hcDoc.firma = RAHC.firmaDesde(readMedico());
        hcMensaje(guardada ? "" : "Historia nueva: se guarda en cuanto captures algo.", "");
        hcRender();
        $("modal-hc").classList.add("open");
      }
      function hcCerrar() {
        /* v1.5.1: si no se pudo guardar (cuota), la hoja sigue abierta con el aviso para poder exportar */
        if (hcSucio && hcDoc && hcFichaId && !hcGuardar(true)) return;
        clearTimeout(hcTimer);
        $("modal-hc").classList.remove("open");
        hcDoc = null; hcFichaId = null; hcSucio = false;
        updatePxIndicators();
      }

      function hcSyncSegDom(selEl) {
        const wrap = selEl && selEl.closest ? selEl.closest(".hc-seg-wrap") : null;
        if (!wrap) return;
        const val = selEl.value;
        wrap.querySelectorAll(".hc-seg-btn").forEach((b) => b.classList.toggle("is-active", b.dataset.hcSegVal === val));
        const sis = wrap.closest(".hc-sis");
        if (sis) sis.classList.toggle("is-pos", val === "positivo");
      }
      function hcAlCambiar(e) {
        const el = e.target && e.target.closest ? e.target.closest("[data-hc]") : null;
        if (!el || !hcDoc) return;
        const p = el.dataset.hc, t = el.dataset.t;
        let v = el.value;
        if (t === "num") v = v === "" || isNaN(Number(v)) ? null : Number(v);
        else if (t === "bool") v = v === "true" ? true : v === "false" ? false : null;
        hcSet(p, v);
        if (el.tagName === "SELECT") hcSyncSegDom(el);
        if (p === "exploracion.signos.peso_kg" || p === "exploracion.signos.talla_cm") {
          const imc = RAHC.calcIMC(hcGet("exploracion.signos.peso_kg"), hcGet("exploracion.signos.talla_cm"));
          hcSet("exploracion.signos.imc", imc);
          if ($("hc-imc")) $("hc-imc").textContent = imc == null ? "—" : String(imc);
          if ($("hc-imc-aviso")) $("hc-imc-aviso").textContent = hcAvisoTalla(hcGet("exploracion.signos.talla_cm"));
        }
        const det = el.closest("details.hc-sec"), sec = det ? det.dataset.sec : "";
        if (p === "identificacion.sexo") {
          const ago = hcDoc.ago.estado;
          if (v === "F" && ago === "no aplica") { hcDoc.ago.estado = "no interrogado"; hcRender(); }
          else if (v === "M" && ago === "no interrogado") { hcDoc.ago.estado = "no aplica"; hcRender(); }
        } else if (p === "ago.estado") {
          hcRender();
        } else if (sec && HC_EST_PATH[sec] === p) {
          det.querySelector(".hc-badge").innerHTML = hcBadge(sec);
        }
        hcActualizarProgreso();
        hcProgramar();
      }
      function hcAlClic(e) {
        if (!hcDoc) return;
        const seg = e.target.closest("[data-hc-seg-path]");
        if (seg) {
          const p = seg.dataset.hcSegPath, val = seg.dataset.hcSegVal;
          const wrap = seg.closest(".hc-seg-wrap"), sel = wrap ? wrap.querySelector("select[data-hc]") : null;
          if (sel) { sel.value = val; hcAlCambiar({ target: sel }); }
          return;
        }
        const sisAll = e.target.closest('[data-hc-sis-all="negado"]');
        if (sisAll) {
          let n = 0;
          RAHC.sistemas.forEach((s) => {
            const p = "sistemas." + s[0] + ".estado";
            if ((hcGet(p) || "no interrogado") === "no interrogado") { hcSet(p, "negado"); n++; }
          });
          hcRender();
          if (n) { hcProgramar(); showToast(n + " sistemas marcados como negados."); }
          return;
        }
        const nxt = e.target.closest("[data-hc-next]");
        if (nxt) {
          const cur = nxt.closest("details.hc-sec");
          hcIrASeccion(nxt.dataset.hcNext, cur ? cur.dataset.sec : "");
          return;
        }
        const add = e.target.closest("[data-hc-add]"), del = e.target.closest("[data-hc-del]");
        if (!add && !del) return;
        if (add) {
          const p = add.dataset.hcAdd;
          if (!HC_BLANK[p]) return;
          if (!Array.isArray(hcGet(p))) hcSet(p, []);
          hcGet(p).push(HC_BLANK[p]());
        } else {
          const arr = hcGet(del.dataset.hcDel);
          if (Array.isArray(arr)) arr.splice(Number(del.dataset.i), 1);
        }
        hcRender(); hcProgramar();
      }
      if ($("hc-nav")) {
        $("hc-nav").addEventListener("click", (e) => {
          const b = e.target.closest("[data-hc-jump]");
          if (b) hcIrASeccion(b.dataset.hcJump, "");
        });
      }
      $("hc-form").addEventListener("input", hcAlCambiar);
      $("hc-form").addEventListener("change", hcAlCambiar);
      $("hc-form").addEventListener("click", hcAlClic);
      $("hc-form").addEventListener("toggle", (e) => { const d = e.target; if (d && d.dataset && d.dataset.sec) { hcAbiertos[d.dataset.sec] = d.open; hcActualizarProgreso(); } }, true);"""

    html = replace_once(html, old_hc_js, new_hc_js, "hc-js")

    # 5. Dos pruebas determinísticas v1.5.7 (60 -> 62)
    old_tests_tail = """            return iguales && b.items[2].catId === "" && b.items[0].dosis === "2 tabletas (1000 mg)" && b.paciente.tfg === null && b.paciente.nombre === "" &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raBuildBorrador({ ficha: null, items: [], ctx: ctx, blocked: false }) === null &&
              raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: its, blocked: true }) === false && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }]
        ];"""

    new_tests_tail = """            return iguales && b.items[2].catId === "" && b.items[0].dosis === "2 tabletas (1000 mg)" && b.paciente.tfg === null && b.paciente.nombre === "" &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raBuildBorrador({ ficha: null, items: [], ctx: ctx, blocked: false }) === null &&
              raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: its, blocked: true }) === false && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }],
          ["v1.5.7: captura fluida HC — barra de salto (13), progreso, píldora 1-toque sincronizada y botón Siguiente", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, sAb = hcAbiertos, hadOpen = $("modal-hc").classList.contains("open");
            try {
              fichas = [{ id: "ra-test-ux", nombre: "María Ruiz", edad: 28, sexo: "F", expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-ux");
              const pills = $("hc-nav") ? $("hc-nav").querySelectorAll("[data-hc-jump]").length : 0;
              const secs = document.querySelectorAll("#hc-form details.hc-sec").length;
              const paOpen = !!(document.querySelector('#hc-form details.hc-sec[data-sec="padecimientoActual"]')?.open);
              const prog0 = $("hc-prog-text") ? $("hc-prog-text").textContent : "";
              const segBtn = document.querySelector('#hc-form [data-hc-seg-path="ahf.estado"][data-hc-seg-val="negado"]');
              if (!segBtn) return false;
              segBtn.click();
              const sel = document.querySelector('#hc-form select[data-hc="ahf.estado"]');
              const nxtBtn = document.querySelector('#hc-form details.hc-sec[data-sec="padecimientoActual"] [data-hc-next="sistemas"]');
              if (!nxtBtn) return false;
              nxtBtn.click();
              const sisOpen = !!(document.querySelector('#hc-form details.hc-sec[data-sec="sistemas"]')?.open);
              const paClosed = !(document.querySelector('#hc-form details.hc-sec[data-sec="padecimientoActual"]')?.open);
              const prog1 = $("hc-prog-text") ? $("hc-prog-text").textContent : "";
              return pills === 13 && secs === 13 && paOpen && prog0 === "1/12" &&
                hcDoc.ahf.estado === "negado" && sel && sel.value === "negado" && segBtn.classList.contains("is-active") &&
                sisOpen && paClosed && prog1 === "2/12";
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcAbiertos = sAb; hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = "";
              if ($("hc-nav")) $("hc-nav").innerHTML = "";
              hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5.7: «Marcar pendientes negados» en sistemas respeta positivos previos y mantiene esquema ra-hc válido", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, sAb = hcAbiertos, hadOpen = $("modal-hc").classList.contains("open");
            try {
              fichas = [{ id: "ra-test-sis", nombre: "Luis Gómez", edad: 45, sexo: "M", expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-sis");
              const posBtn = document.querySelector('#hc-form [data-hc-seg-path="sistemas.respiratorio.estado"][data-hc-seg-val="positivo"]');
              if (!posBtn) return false;
              posBtn.click();
              const allBtn = document.querySelector('#hc-form [data-hc-sis-all="negado"]');
              if (!allBtn) return false;
              allBtn.click();
              const okPos = hcDoc.sistemas.respiratorio.estado === "positivo";
              const restoNeg = RAHC.sistemas.every((s) => s[0] === "respiratorio" || hcDoc.sistemas[s[0]].estado === "negado");
              const val = RAHC.validar(hcDoc);
              return okPos && restoNeg && val.ok === true;
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcAbiertos = sAb; hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = "";
              if ($("hc-nav")) $("hc-nav").innerHTML = "";
              hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }]
        ];"""

    html = replace_once(html, old_tests_tail, new_tests_tail, "hc-tests")

    MG_HTML.write_text(html, encoding="utf-8", newline="")
    MG_SW.write_text(sw, encoding="utf-8", newline="")
    print("OK: MG Assist actualizado a v1.5.7 (HC fluida, 62 pruebas).")


if __name__ == "__main__":
    main()
