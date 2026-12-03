#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MG Assist v1.5: historia clinica completa NOM-004 (formato ra-hc 1.0.0, nucleo herramientas/hc/ra-hc-core.js).
- Hoja modal con acordeon por secciones NOM-004 (estado por seccion, listas repetibles, IMC automatico, firma desde
  ra_v1_med_*). Se abre desde la ficha del paciente (boton "Historia clinica completa").
- Clave nueva ra_v1_mg_hc = KA("hc") con forma { "<fichaId>": <ra-hc> }. Ninguna clave existente cambia.
- Caduca con la ficha (expiresAt); al abrir la app y al restaurar un respaldo se purgan las vencidas o sin ficha.
- Copiar texto, Imprimir / PDF (mismo mecanismo de #print-sheet), exportar/importar .ra-hc cifrado (mismo sobre del
  respaldo: AES-GCM, PBKDF2 600000).
- NUNCA a la IA: el modulo no llama a la red y ningun constructor del cuerpo hacia el puente lee ra_v1_mg_hc.
- Es captura y formato: sin dosis, criterios ni escalas nuevas.
- Pruebas 37 -> 43.
Uso: patch_mg_v1.5.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "mg" / "index.html"
h = p.read_text(encoding="utf-8")
NUEVAS = 43
VIEJAS = 37


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"mg v1.5: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


core = (root / "herramientas" / "hc" / "ra-hc-core.js").read_text(encoding="utf-8").rstrip("\n")
assert "var RAHC" in core and "=>" not in core.split("*/", 1)[1]

# 1) Version visible y contador de pruebas
rep('MG Assist v1.4 · Tema "Base44"', 'MG Assist v1.5 · Tema "Base44"')
rep('<span class="spec-pill">MG · v1.4</span>', '<span class="spec-pill">MG · v1.5</span>')
rep('<strong>MG Assist v1.4</strong> · Base Resident Assist', '<strong>MG Assist v1.5</strong> · Base Resident Assist')
rep('Ajustes · MG Assist v1.4', 'Ajustes · MG Assist v1.5')
rep('specialty: "mg", version: "1.4"', 'specialty: "mg", version: "1.5"')
rep(f'Autodiagnóstico determinístico ({VIEJAS} pruebas)', f'Autodiagnóstico determinístico ({NUEVAS} pruebas)')
rep(f'Ejecutar pruebas ({VIEJAS})', f'Ejecutar pruebas ({NUEVAS})')
rep(f'& {VIEJAS} PRUEBAS', f'& {NUEVAS} PRUEBAS')
rep(f'// {VIEJAS} Pruebas Determin', f'// {NUEVAS} Pruebas Determin')

# 2) CSS (pantalla y hoja de impresion)
rep("    /* ---------- Hoja de Impresión / PDF (Media Carta / Carta limpia) ---------- */", r"""    /* ---------- Historia clínica completa (v1.5) ---------- */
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
    #hc-resumen { font-size: 13.5px; color: var(--text-2); overflow-wrap: anywhere; }

    /* ---------- Hoja de Impresión / PDF (Media Carta / Carta limpia) ---------- */""")
rep("      .ps-pagebreak { page-break-before: always; break-before: page; }\n", r"""      .ps-pagebreak { page-break-before: always; break-before: page; }
      .hc-titulo { text-align: center; font-weight: 700; font-size: 11.5pt; margin: 4px 0 10px; letter-spacing: 0.03em; }
      .hc-sec { margin: 0 0 8px; padding: 0; background: none; border: none; border-radius: 0; break-inside: avoid; }
      .hc-sec h3 { font-size: 10.5pt; color: #1b365d; border-bottom: 1px solid #ccc; margin: 0 0 3px; padding-bottom: 2px; }
      .hc-estado { font-weight: 400; font-size: 9pt; color: #555; }
      .hc-fila { white-space: pre-wrap; font-family: ui-sans-serif, system-ui, sans-serif; font-size: 9.8pt; line-height: 1.4; }
      .hc-vacio { color: #777; }
      .hc-pie { margin-top: 12px; font-size: 8.5pt; color: #555; border-top: 1px solid #ccc; padding-top: 4px; }
""")

# 3) HTML: boton en la ficha + hojas modales
rep("""          <button type="button" class="btn btn-primary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar y sincronizar</button>
        </div>""", """          <button type="button" class="btn btn-primary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar y sincronizar</button>
          <button type="button" class="btn btn-secondary" id="btn-ficha-hc"><svg class="ic gold"><use href="#i-file"/></svg>Historia clínica completa</button>
        </div>
        <p class="cfg-help">La historia clínica se guarda solo en este teléfono, caduca con la ficha y nunca se envía a la IA.</p>""")

rep("  <!-- MODAL CONFIRMACIÓN PROPIO (REEMPLAZA window.confirm) -->", r"""  <!-- MODAL HISTORIA CLÍNICA COMPLETA (ra-hc 1.0.0, NOM-004) -->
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
  </div>

  <!-- MODAL FRASE DEL ARCHIVO .ra-hc (cero prompt nativo) -->
  <div class="modal-backdrop" id="modal-hc-frase">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="hc-frase-titulo">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="hc-frase-titulo">Frase del archivo</h3><button type="button" class="icon-round" id="btn-hc-frase-x" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <p class="cfg-help" id="hc-frase-ayuda"></p>
      <label class="field">Frase (&ge;8 caracteres)<input type="password" id="hc-frase-1" autocomplete="new-password" /></label>
      <label class="field" id="hc-frase-2-wrap">Repetir frase<input type="password" id="hc-frase-2" autocomplete="new-password" /></label>
      <div class="alert danger" id="hc-frase-msg"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-secondary" id="btn-hc-frase-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-hc-frase-ok">Continuar</button>
      </div>
    </div>
  </div>

  <!-- MODAL CONFIRMACIÓN PROPIO (REEMPLAZA window.confirm) -->""")

# 4) Ficha: guardado reutilizable, boton HC, marca HC en la lista
rep("""      $("btn-ficha-guardar").addEventListener("click", () => {
        const obj = {""", """      function guardarFichaDesdeForm() {
        const obj = {""")
rep("""        saveFichas(); syncFichaToApp(obj);
        $("modal-ficha").classList.remove("open");
        showToast("Ficha guardada y sincronizada.");
      });""", """        saveFichas(); syncFichaToApp(obj);
        hcRenovar(obj); /* v1.5: al renovar la ficha se renueva la caducidad de su historia clínica */
        return obj;
      }
      $("btn-ficha-guardar").addEventListener("click", () => {
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        showToast("Ficha guardada y sincronizada.");
      });
      $("btn-ficha-hc").addEventListener("click", () => {
        const obj = guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        hcAbrir(obj.id);
      });""")
rep("""escapeHtml(f.dx || f.folio || "") + "</span></button>\"""", """escapeHtml(f.dx || f.folio || "") + (hcExiste(f.id) ? " · HC" : "") + "</span></button>\"""")

# 5) Purga al abrir la app y al restaurar un respaldo
rep("          loadFichas(); loadHistory(); loadRol(); loadModules();\n", "          loadFichas(); hcPurgar(); loadHistory(); loadRol(); loadModules();\n")
rep("      loadFichas();\n      loadHistory();\n      loadRol();", "      loadFichas();\n      hcPurgar();\n      loadHistory();\n      loadRol();")

# 6) Modulo HC (nucleo copiado + interfaz)
MODULO = r"""

      /* =======================================================
         HISTORIA CLÍNICA COMPLETA (ra-hc 1.0.0 · NOM-004) · v1.5
         Solo local en ra_v1_mg_hc. NUNCA va a la IA: este bloque no llama a la red
         y ningún constructor del cuerpo hacia el puente lee esa clave.
      ======================================================= */
/* RA-HC-CORE 1.0.0 INICIO */
@@CORE@@
/* RA-HC-CORE 1.0.0 FIN */

      const HC_KEY = KA("hc");
      const HC_ESTADO_ET = { "positivo": "Positivo", "negado": "Negado", "no interrogado": "No interrogado", "no aplica": "No aplica" };
      const HC_EST_PATH = {
        ahf: "ahf.estado", apnp: "apnp.estado", app: "app.estado", ago: "ago.estado",
        padecimientoActual: "estadoSecciones.padecimientoActual", exploracion: "estadoSecciones.exploracion",
        resultadosPrevios: "estadoSecciones.resultadosPrevios", diagnosticos: "estadoSecciones.diagnosticos",
        plan: "estadoSecciones.plan", pronostico: "estadoSecciones.pronostico"
      };
      const HC_BLANK = {
        "ahf.items": () => ({ parentesco: "", padecimiento: "", vivo: null }),
        "app.cronicos": () => ({ texto: "", cie10: null, desde: "", tratamiento: "" }),
        "app.quirurgicos": () => ({ texto: "", fecha: "", detalle: "" }),
        "app.traumaticos": () => ({ texto: "", fecha: "", detalle: "" }),
        "app.transfusionales": () => ({ texto: "", fecha: "", detalle: "" }),
        "app.hospitalizaciones": () => ({ texto: "", fecha: "", detalle: "" }),
        "app.alergias.items": () => ({ agente: "", reaccion: "", gravedad: "" }),
        "app.medicamentos": () => ({ nombre: "", dosis: "", via: "", frecuencia: "" }),
        "resultadosPrevios": () => ({ fecha: "", estudio: "", resultado: "" }),
        "diagnosticos": () => ({ texto: "", cie10: { sistema: "CIE-10", codigo: "", texto: "" }, tipo: "principal", certeza: "presuntivo" })
      };
      let hcDoc = null, hcFichaId = null, hcTimer = null, hcSucio = false, hcAbiertos = { identificacion: true };
      let hcFraseResolve = null, hcFraseModo = "export";

      function hcLeerMapa() {
        try { const m = JSON.parse(localStorage.getItem(HC_KEY) || "{}"); return m && typeof m === "object" && !Array.isArray(m) ? m : {}; }
        catch { return {}; }
      }
      function hcEsCuota(e) { return !!e && (e.name === "QuotaExceededError" || e.name === "NS_ERROR_DOM_QUOTA_REACHED" || e.code === 22 || e.code === 1014); }
      function hcMensaje(txt, tipo) { const el = $("hc-status"); if (el) el.innerHTML = txt ? '<div class="alert ' + (tipo || "") + '">' + escapeHtml(txt) + "</div>" : ""; }
      function hcEscribirMapa(m) {
        try { localStorage.setItem(HC_KEY, JSON.stringify(m)); return true; }
        catch (e) {
          const msg = hcEsCuota(e) ? "No hay espacio en el teléfono para guardar la historia clínica. Exporta el archivo cifrado (.ra-hc) y libera espacio (notas viejas o respaldos)." : "No se pudo guardar la historia clínica.";
          hcMensaje(msg, "danger"); showToast(msg); return false;
        }
      }
      function hcExiste(id) { try { return !!hcLeerMapa()[id]; } catch { return false; } }
      /* Purga las historias vencidas o cuya ficha ya no existe (al abrir la app y al restaurar un respaldo) */
      function hcPurgar() {
        try {
          if (localStorage.getItem(HC_KEY) === null) return 0;
          const r = RAHC.purgarVencidas(hcLeerMapa(), Date.now(), fichas.map((f) => f.id));
          if (r.purgadas.length) hcEscribirMapa(r.mapa);
          return r.purgadas.length;
        } catch { return 0; }
      }
      /* Al renovar la ficha se renueva la caducidad de su historia */
      function hcRenovar(f) {
        try {
          const m = hcLeerMapa(), d = m[f.id];
          if (!d || !f.expiresAt) return;
          d.caduca = RAHC.isoLocal(f.expiresAt);
          hcEscribirMapa(m);
        } catch {}
      }
      function hcCrear(f) {
        const d = RAHC.nuevo({
          app: "mg", appVersion: APP_META.version, fichaId: f.id, nombre: f.nombre || "", iniciales: f.nombre ? initialsOf(f.nombre) : "",
          edad: f.edad, sexo: f.sexo, folio: f.folio, caducaMs: f.expiresAt || 0, medico: readMedico()
        });
        const sg = d.exploracion.signos;
        if (f.peso) sg.peso_kg = Number(f.peso);
        if (f.talla) sg.talla_cm = Number(f.talla);
        sg.imc = RAHC.calcIMC(sg.peso_kg, sg.talla_cm);
        return d;
      }

      function hcGet(p) { return p.split(".").reduce((o, k) => (o == null ? undefined : o[k]), hcDoc); }
      function hcSet(p, v) {
        const ks = p.split(".");
        let o = hcDoc;
        for (let i = 0; i < ks.length - 1; i++) {
          if (o[ks[i]] == null || typeof o[ks[i]] !== "object") o[ks[i]] = /^\d+$/.test(ks[i + 1]) ? [] : {};
          o = o[ks[i]];
        }
        o[ks[ks.length - 1]] = v;
      }
      function hcGuardar(silencioso) {
        if (!hcDoc || !hcFichaId) return false;
        clearTimeout(hcTimer);
        hcDoc.actualizada = RAHC.isoLocal(Date.now());
        hcDoc.firma = RAHC.firmaDesde(readMedico());
        const f = fichas.find((x) => x.id === hcFichaId);
        if (f && f.expiresAt) hcDoc.caduca = RAHC.isoLocal(f.expiresAt);
        const m = hcLeerMapa();
        m[hcFichaId] = hcDoc;
        const ok = hcEscribirMapa(m);
        if (ok) {
          hcSucio = false;
          hcMensaje("Guardado " + new Date().toLocaleTimeString("es-MX", { hour: "2-digit", minute: "2-digit" }) + ".", "ok");
          if (!silencioso) showToast("Historia clínica guardada.");
        }
        return ok;
      }
      function hcProgramar() {
        hcSucio = true;
        clearTimeout(hcTimer);
        hcMensaje("Cambios sin guardar… se guardan solos.", "");
        hcTimer = setTimeout(() => hcGuardar(true), 700);
      }

      /* ----- Construcción del formulario ----- */
      function hcCampo(p, label, tipo, opt) {
        opt = opt || {};
        const v = hcGet(p);
        const a = 'data-hc="' + p + '" data-t="' + tipo + '"';
        let inner;
        if (tipo === "area") {
          inner = "<textarea " + a + ' rows="' + (opt.rows || 3) + '">' + escapeHtml(v == null ? "" : v) + "</textarea>";
        } else if (tipo === "sel" || tipo === "bool") {
          const cur = tipo === "bool" ? (v === true ? "true" : v === false ? "false" : "") : String(v == null ? "" : v);
          inner = '<span class="select-wrap"><select ' + a + ">" + opt.opts.map((o) => '<option value="' + escapeHtml(o[0]) + '"' + (o[0] === cur ? " selected" : "") + ">" + escapeHtml(o[1]) + "</option>").join("") +
            '</select><svg class="ic"><use href="#i-chevron"/></svg></span>';
        } else {
          const ty = tipo === "num" ? "number" : tipo === "date" ? "date" : "text";
          inner = "<input " + a + ' type="' + ty + '"' + (tipo === "num" ? ' inputmode="decimal" step="any"' : "") + (opt.ph ? ' placeholder="' + escapeHtml(opt.ph) + '"' : "") + ' value="' + escapeHtml(v == null ? "" : v) + '" autocomplete="off" />';
        }
        return '<label class="field">' + escapeHtml(label) + inner + "</label>";
      }
      const hcEstSel = (p) => hcCampo(p, "Estado de esta sección", "sel", { opts: RAHC.estados.map((e) => [e, HC_ESTADO_ET[e]]) });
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
        padecimientoActual: () => hcEstSel("estadoSecciones.padecimientoActual") + hcCampo("padecimientoActual.inicio", "Inicio", "txt") + hcCampo("padecimientoActual.texto", "Descripción", "area", { rows: 5 }),
        sistemas: () => RAHC.sistemas.map((s) => '<div class="hc-sis"><strong>' + escapeHtml(s[1]) + "</strong>" +
          hcCampo("sistemas." + s[0] + ".estado", "Estado", "sel", { opts: RAHC.estados.map((e) => [e, HC_ESTADO_ET[e]]) }) + hcCampo("sistemas." + s[0] + ".texto", "Detalle", "txt") + "</div>").join(""),
        exploracion: () => {
          const im = hcGet("exploracion.signos.imc");
          return hcEstSel("estadoSecciones.exploracion") + '<div class="mini-label">Signos vitales</div>' + hcGrid([
            hcCampo("exploracion.signos.taS", "TA sistólica", "num"), hcCampo("exploracion.signos.taD", "TA diastólica", "num"),
            hcCampo("exploracion.signos.fc", "FC (lpm)", "num"), hcCampo("exploracion.signos.fr", "FR (rpm)", "num"),
            hcCampo("exploracion.signos.temp_c", "Temp (°C)", "num"), hcCampo("exploracion.signos.spo2", "SpO₂ (%)", "num"),
            hcCampo("exploracion.signos.glucosa_mgdl", "Glucosa (mg/dL)", "num"), hcCampo("exploracion.signos.peso_kg", "Peso (kg)", "num"),
            hcCampo("exploracion.signos.talla_cm", "Talla (cm)", "num")
          ]) + '<div class="hc-imc">IMC: <strong id="hc-imc">' + (im == null ? "—" : escapeHtml(im)) + "</strong> kg/m² (se calcula con peso y talla)</div>" +
            hcCampo("exploracion.habitus", "Habitus exterior", "txt") + hcCampo("exploracion.cabeza", "Cabeza", "txt") + hcCampo("exploracion.cuello", "Cuello", "txt") +
            hcCampo("exploracion.torax", "Tórax", "txt") + hcCampo("exploracion.abdomen", "Abdomen", "txt") + hcCampo("exploracion.genitales", "Genitales", "txt") +
            hcCampo("exploracion.extremidades", "Extremidades", "txt") + hcCampo("exploracion.neurologico", "Neurológico", "txt") + hcCampo("exploracion.piel", "Piel y tegumentos", "txt");
        },
        resultadosPrevios: () => hcEstSel("estadoSecciones.resultadosPrevios") + hcLista("resultadosPrevios", "Estudios y resultados", [{ k: "fecha", l: "Fecha" }, { k: "estudio", l: "Estudio" }, { k: "resultado", l: "Resultado", t: "area", rows: 2 }]),
        diagnosticos: () => hcEstSel("estadoSecciones.diagnosticos") + hcLista("diagnosticos", "Diagnósticos", [
          { k: "texto", l: "Diagnóstico" }, { k: "cie10.codigo", l: "CIE-10 código (manual)" }, { k: "cie10.texto", l: "CIE-10 texto (manual)" },
          { k: "tipo", l: "Tipo", t: "sel", opts: [["principal", "Principal"], ["secundario", "Secundario"]] },
          { k: "certeza", l: "Certeza", t: "sel", opts: [["presuntivo", "Presuntivo"], ["confirmado", "Confirmado"]] }
        ]),
        plan: () => hcEstSel("estadoSecciones.plan") + hcCampo("plan.texto", "Plan", "area") + hcCampo("plan.estudios", "Estudios solicitados", "area", { rows: 2 }) + hcCampo("plan.interconsultas", "Interconsultas", "area", { rows: 2 }) + hcCampo("plan.tratamiento", "Tratamiento", "area"),
        pronostico: () => hcEstSel("estadoSecciones.pronostico") + hcCampo("pronostico.vida", "Para la vida", "txt") + hcCampo("pronostico.funcion", "Para la función", "txt") + hcCampo("pronostico.texto", "Notas", "area", { rows: 2 }),
        firma: () => {
          const m = readMedico();
          return '<p class="cfg-help">Se copian de «Datos del médico» (Receta). La firma es autógrafa al imprimir: la app nunca guarda imagen de firma.</p>' +
            [["Médico", m.nombre], ["Título", m.tituloProf], ["Cédula profesional", m.cedula], ["Institución del título", m.titulo]].map((r) => '<div class="hc-ro"><span>' + r[0] + "</span><strong>" + (escapeHtml(r[1]) || "—") + "</strong></div>").join("");
        }
      };
      function hcBadge(id) {
        const e = HC_EST_PATH[id] ? hcGet(HC_EST_PATH[id]) : "";
        return e ? '<span class="badge ' + (e === "positivo" ? "ok" : e === "no interrogado" ? "warn" : "") + '">' + escapeHtml(HC_ESTADO_ET[e] || e) + "</span>" : "";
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
        hcDoc.firma = RAHC.firmaDesde(readMedico());
        hcMensaje(guardada ? "" : "Historia nueva: se guarda en cuanto captures algo.", "");
        hcRender();
        $("modal-hc").classList.add("open");
      }
      function hcCerrar() {
        if (hcSucio) hcGuardar(true);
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
      $("hc-form").addEventListener("toggle", (e) => { const d = e.target; if (d && d.dataset && d.dataset.sec) hcAbiertos[d.dataset.sec] = d.open; }, true);
      $("btn-close-hc").addEventListener("click", hcCerrar);
      $("btn-hc-guardar").addEventListener("click", () => hcGuardar(false));
      $("btn-hc-copiar").addEventListener("click", () => { if (hcDoc) copyText(RAHC.aTexto(hcDoc, readMedico())); });
      $("btn-hc-imprimir").addEventListener("click", () => {
        if (!hcDoc) return;
        hcGuardar(true);
        $("print-sheet").innerHTML = RAHC.aHtmlImpresion(hcDoc, readMedico(), escapeHtml);
        document.body.classList.add("print-sheet-active");
        window.print();
        setTimeout(() => document.body.classList.remove("print-sheet-active"), 500);
      });
      window.addEventListener("pagehide", () => { if (hcSucio) hcGuardar(true); });

      /* ----- Frase y sobre cifrado .ra-hc (mismo sobre del respaldo: AES-GCM, PBKDF2 600000) ----- */
      function hcPedirFrase(modo) {
        return new Promise((resolve) => {
          hcFraseModo = modo; hcFraseResolve = resolve;
          $("hc-frase-titulo").textContent = modo === "export" ? "Frase para cifrar el archivo" : "Frase del archivo .ra-hc";
          $("hc-frase-ayuda").textContent = modo === "export"
            ? "El archivo .ra-hc sale cifrado. Sin esta frase nadie puede abrirlo y no se puede recuperar: anótala."
            : "Escribe la frase con la que se cifró el archivo.";
          $("hc-frase-1").value = ""; $("hc-frase-2").value = ""; $("hc-frase-msg").textContent = "";
          $("hc-frase-2-wrap").style.display = modo === "export" ? "" : "none";
          $("modal-hc-frase").classList.add("open");
          setTimeout(() => $("hc-frase-1").focus(), 50);
        });
      }
      function hcFraseCerrar(valor) {
        $("modal-hc-frase").classList.remove("open");
        const r = hcFraseResolve; hcFraseResolve = null;
        $("hc-frase-1").value = ""; $("hc-frase-2").value = "";
        if (r) r(valor);
      }
      $("btn-hc-frase-cancel").addEventListener("click", () => hcFraseCerrar(null));
      $("btn-hc-frase-x").addEventListener("click", () => hcFraseCerrar(null));
      $("btn-hc-frase-ok").addEventListener("click", () => {
        const a = $("hc-frase-1").value;
        if (a.length < 8) { $("hc-frase-msg").textContent = "Usa una frase de al menos 8 caracteres."; return; }
        if (hcFraseModo === "export" && a !== $("hc-frase-2").value) { $("hc-frase-msg").textContent = "Las dos frases no coinciden."; return; }
        hcFraseCerrar(a);
      });
      function hcB64(buf) { const u = new Uint8Array(buf); let s = ""; for (let i = 0; i < u.length; i += 8192) s += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); return btoa(s); }
      function hcUnB64(s) { return Uint8Array.from(atob(s), (c) => c.charCodeAt(0)); }
      async function hcCifrar(doc, pass) {
        const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
        const key = await deriveAesKey(pass, salt, RA_BK_ITER);
        const ct = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, new TextEncoder().encode(JSON.stringify(doc)));
        return JSON.stringify({ formato: "ra-hc-cifrado", v: 1, iter: RA_BK_ITER, salt: hcB64(salt), iv: hcB64(iv), data: hcB64(ct) });
      }
      async function hcDescifrar(texto, pass) {
        const env = JSON.parse(texto);
        if (!env || env.formato !== "ra-hc-cifrado") throw new Error("formato");
        const key = await deriveAesKey(pass, hcUnB64(env.salt), Number(env.iter) || RA_BK_ITER_LEGACY);
        const pt = await crypto.subtle.decrypt({ name: "AES-GCM", iv: hcUnB64(env.iv) }, key, hcUnB64(env.data));
        return JSON.parse(new TextDecoder().decode(pt));
      }
      $("btn-hc-exportar").addEventListener("click", async () => {
        if (!hcDoc) return;
        hcGuardar(true);
        const pass = await hcPedirFrase("export");
        if (!pass) return;
        try {
          const out = await hcCifrar(hcDoc, pass);
          const ini = String(hcDoc.identificacion.iniciales || initialsOf(hcDoc.identificacion.nombre) || "Px").replace(/[^A-Za-z0-9]/g, "") || "Px";
          const a = document.createElement("a");
          a.href = URL.createObjectURL(new Blob([out], { type: "application/octet-stream" }));
          a.download = "HC-" + ini + "-" + todayISO() + ".ra-hc";
          a.click();
          showToast("Archivo .ra-hc cifrado descargado.");
        } catch { showToast("No se pudo cifrar el archivo."); }
      });
      $("btn-hc-importar").addEventListener("click", () => { if (hcDoc) $("hc-file").click(); });
      $("hc-file").addEventListener("change", async (e) => {
        const file = e.target.files && e.target.files[0]; e.target.value = "";
        if (!file || !hcDoc) return;
        let texto;
        try { texto = await file.text(); } catch { showToast("No se pudo leer el archivo."); return; }
        const pass = await hcPedirFrase("import");
        if (!pass) return;
        try {
          const nd = RAHC.normalizar(await hcDescifrar(texto, pass));
          const v = RAHC.validar(nd);
          if (!v.ok) { showToast("El archivo no es una historia clínica válida."); return; }
          if (!await appConfirm("Importar historia clínica", "Se reemplazará la historia clínica de este paciente con la del archivo. ¿Continuar?")) return;
          if (nd.origen.fichaId !== hcFichaId) { nd.extra.importadoDe = { fichaId: nd.origen.fichaId, app: nd.origen.app }; nd.origen.fichaId = hcFichaId; }
          const f = fichas.find((x) => x.id === hcFichaId);
          if (f && f.expiresAt) nd.caduca = RAHC.isoLocal(f.expiresAt);
          hcDoc = nd;
          hcGuardar(true);
          hcRender();
          showToast("Historia clínica importada.");
        } catch { showToast("Frase incorrecta o archivo dañado."); }
      });
""".replace("@@CORE@@", core)

rep('      $("btn-entrega-print").addEventListener("click", () => printFormattedDocument("Entrega de Guardia", $("entrega-output").textContent, false));\n',
    '      $("btn-entrega-print").addEventListener("click", () => printFormattedDocument("Entrega de Guardia", $("entrega-output").textContent, false));\n' + MODULO)

# 7) Pruebas nuevas (37 -> 44)
PRUEBAS = r"""],
          ["v1.5: la historia clínica nunca va a la IA (centinela ZZHC-CENTINELA en varias secciones)", () => {
            const S = "ZZHC-CENTINELA", rawHc = localStorage.getItem(HC_KEY), kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n));
            const oldK = kk.map((k) => localStorage.getItem(k)), realFetch = window.fetch, bodies = [];
            const d = RAHC.nuevo({ app: "mg", fichaId: "ra-test-hc-a", nombre: S, iniciales: "ZZ", edad: 40, sexo: "F", folio: S });
            d.ahf.texto = S; d.app.texto = S; d.app.alergias.items.push({ agente: S, reaccion: S, gravedad: "" }); d.padecimientoActual.texto = S;
            d.plan.texto = S; d.diagnosticos.push({ texto: S, cie10: { sistema: "CIE-10", codigo: "Z00", texto: S }, tipo: "principal", certeza: "presuntivo" });
            const fuente = String(buildNom004Note) + String(callAiBridge) + String(stripForAi) + String(raBridgeText);
            try {
              localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-hc-a": d }));
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const nota = buildNom004Note(), baseAi = stripForAi(nota, [S]);
              callAiBridge({ prompt: baseAi }).catch(() => {});
              callAiBridge({ prompt: nota, systemInstruction: "x" }).catch(() => {});
              return nota.indexOf(S) === -1 && baseAi.indexOf(S) === -1 && bodies.length === 2 && bodies.every((b) => b.indexOf(S) === -1) &&
                fuente.indexOf("HC_KEY") === -1 && fuente.indexOf("hcDoc") === -1 && fuente.indexOf("RAHC") === -1 && /ZZHC/.test(RAHC.aTexto(d, {}));
            } finally {
              window.fetch = realFetch;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5: núcleo ra-hc 1.0.0 — nuevo/normalizar/validar, campos desconocidos y extendida siempre null", () => {
            const d = RAHC.nuevo({ app: "mg", fichaId: "ra-test-hc-b", edad: 30, sexo: "M" });
            const n = RAHC.normalizar({ formato: "ra-hc", version: "1.0.0", id: "hc_t", creada: "2026-12-03T10:00:00-06:00", actualizada: "2026-12-03T10:00:00-06:00", origen: { app: "mg" },
              identificacion: { extendida: { domicilio: "x" } }, firma: { metodo: "imagen" }, campoFuturo: { a: 1 }, ahf: { estado: "negado", futuro: 2 } });
            const mal = RAHC.nuevo({ app: "mg" }); mal.ahf.estado = "quizá";
            return RAHC.VERSION === "1.0.0" && RAHC.validar(d).ok && d.ago.estado === "no aplica" && d.identificacion.extendida === null && d.firma.metodo === "ninguna" &&
              n.identificacion.extendida === null && n.firma.metodo === "ninguna" && n.campoFuturo.a === 1 && n.ahf.futuro === 2 && n.ahf.estado === "negado" && RAHC.validar(n).ok &&
              !RAHC.validar({}).ok && !RAHC.validar(mal).ok && RAHC.estados.length === 4 && RAHC.secciones.length === 13 && RAHC.secciones[0].id === "identificacion" &&
              RAHC.calcIMC(70, 170) === 24.2 && RAHC.calcIMC(0, 170) === null;
          }],
          ["v1.5: la historia caduca con la ficha — se purgan las vencidas y las sin ficha", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, ahora = Date.now();
            try {
              const mk = (id, cad) => RAHC.nuevo({ app: "mg", fichaId: id, caducaMs: cad });
              const puro = RAHC.purgarVencidas({ a: mk("a", ahora + 3600000), b: mk("b", ahora - 1000), c: mk("c", ahora + 3600000) }, ahora, ["a", "b"]);
              fichas = [{ id: "ra-test-v", expiresAt: ahora + 3600000 }];
              localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-v": mk("ra-test-v", ahora + 3600000), "ra-test-x": mk("ra-test-x", ahora + 3600000), "ra-test-old": mk("ra-test-old", ahora - 5) }));
              const n = hcPurgar(), quedan = Object.keys(hcLeerMapa());
              const f = { id: "ra-test-v", expiresAt: ahora + 7200000 };
              hcRenovar(f);
              return Object.keys(puro.mapa).join() === "a" && puro.purgadas.length === 2 && n === 2 && quedan.join() === "ra-test-v" && Date.parse(hcLeerMapa()["ra-test-v"].caduca) === Math.floor((ahora + 7200000) / 1000) * 1000;
            } finally {
              fichas = sF;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5: clave propia ra_v1_mg_hc con prefijo, entra en el respaldo y no pisa a otras apps", () =>
            HC_KEY === "ra_v1_mg_hc" && raIsOwn(HC_KEY) && !raIsShared(HC_KEY) && raBackupTarget(HC_KEY, APP_META.id) === HC_KEY && raBackupTarget(HC_KEY, "otra-assist") === HC_KEY &&
            raBackupTarget("ra_v1_gyo_hc", APP_META.id) === null && raBackupTarget("ra_v1_hc", APP_META.id) === null && !HC_KEY.includes("token") && !HC_KEY.includes("apikey") &&
            localStorage.key && KA("fichas") === "ra_v1_mg_fichas" && RA_BK_ITER === 600000],
          ["v1.5: la impresión escapa el HTML (script) y marca Negados / No interrogado, pie y firma autógrafa", () => {
            const d = RAHC.nuevo({ app: "mg", nombre: "<scr" + "ipt>alert(1)</scr" + "ipt>", sexo: "F" });
            d.ahf.estado = "negado"; d.plan.texto = "<img src=x onerror=alert(2)>";
            const html = RAHC.aHtmlImpresion(d, { nombre: "<b>Dr</b>", cedula: "123" }, escapeHtml), txt = RAHC.aTexto(d, { nombre: "Dr. X" });
            return html.indexOf("<scr" + "ipt") === -1 && html.indexOf("<img") === -1 && html.indexOf("<b>Dr") === -1 && html.indexOf("&lt;script&gt;") !== -1 &&
              /Negados/.test(html) && /No interrogado/.test(html) && html.indexOf("Borrador de apoyo (Resident Assist). El expediente oficial es el de la unidad.") !== -1 &&
              /Firma autógrafa/.test(html) && /\[Negados\]/.test(txt) && /\[No interrogado\]/.test(txt);
          }],
          ["v1.5: cuota — 50 historias completas caben con margen y la hoja se arma por secciones con IMC automático", () => {
            const d = RAHC.nuevo({ app: "mg", fichaId: "ra-test-hc-q", nombre: "Paciente Prueba", edad: 50, sexo: "F" });
            const rel = "texto de relleno ".repeat(40);
            ["ahf", "app", "apnp", "ago"].forEach((s) => { d[s].texto = rel; });
            d.padecimientoActual.texto = rel; d.plan.texto = rel; d.exploracion.torax = rel;
            for (let i = 0; i < 8; i++) { d.resultadosPrevios.push({ fecha: "2026-12-03", estudio: "E" + i, resultado: rel }); d.app.medicamentos.push({ nombre: "M" + i, dosis: "d", via: "v", frecuencia: "f" }); }
            const un = JSON.stringify(d).length, mapa = {};
            for (let i = 0; i < 50; i++) mapa["px_" + i] = d;
            const total = JSON.stringify(mapa).length;
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, hadOpen = $("modal-hc").classList.contains("open");
            const ahora = Date.now();
            try {
              fichas = [{ id: "ra-test-ui", nombre: "Ana López", edad: 30, sexo: "F", folio: "C1", peso: 70, talla: 170, expiresAt: ahora + 3600000 }];
              hcAbrir("ra-test-ui");
              const secs = document.querySelectorAll("#hc-form details.hc-sec").length, imc = $("hc-imc") ? $("hc-imc").textContent : "";
              const ok = secs === 13 && imc === "24.2" && hcDoc.identificacion.iniciales === "AL" && hcDoc.caduca !== null && localStorage.getItem(HC_KEY) === rawHc &&
                RAHC.sistemas.length === 11 && document.querySelectorAll('#hc-form [data-hc="sistemas.cardiovascular.estado"]').length === 1;
              return ok && un < 40000 && total < 2000000;
            } finally {
              $("modal-hc").classList.toggle("open", hadOpen);
              hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = "";
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }]
        ];
        let ok = 0; const fails = [];"""
rep("""]
        ];
        let ok = 0; const fails = [];""", PRUEBAS)

p.write_text(h, encoding="utf-8")


def edit(rel, pairs):
    f = root / rel
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, f"mg v1.5 {rel}: {old[:80]!r} -> {t.count(old)}"
        t = t.replace(old, new)
    f.write_text(t, encoding="utf-8")


# 8) sw.js
edit("apps/mg/sw.js", [("MG Assist v1.4", "MG Assist v1.5"), ('const CACHE_NAME = "mg-assist-v1.4";', 'const CACHE_NAME = "mg-assist-v1.5";')])

# 9) Hub: tarjeta de MG
hub = (root / "index.html").read_text(encoding="utf-8")
i = hub.index('id: "mg",')
j = hub.index("\n        {", i)
card = hub[i:j]
for old, new in [('version: "v1.4"', 'version: "v1.5"'), (f'"{VIEJAS} pruebas"', f'"{NUEVAS} pruebas"'),
                 ("y dosis pediátricas.\",", "y dosis pediátricas. Historia clínica NOM-004.\","),
                 ('"Art. 29-30 RIS", ', '"Art. 29-30 RIS", "Historia clínica NOM-004", ')]:
    assert card.count(old) == 1, f"mg: tarjeta del Hub: {old!r} -> {card.count(old)}"
    card = card.replace(old, new)
(root / "index.html").write_text(hub[:i] + card + hub[j:], encoding="utf-8")

# 10) Documentos y prueba e2e (CLAUDE.md lo actualiza el orquestador)
edit("README.md", [(f"MG Assist v1.4    ({VIEJAS} pruebas)", f"MG Assist v1.5    ({NUEVAS} pruebas)")])
edit("docs/Resident-Assist-plan.md", [
    (f"| MG | `residentassist.app/apps/mg/` | v1.4 ({VIEJAS} pruebas, sin folio ni «Elabora» hacia la IA) |", f"| MG | `residentassist.app/apps/mg/` | v1.5 ({NUEVAS} pruebas, historia clínica completa NOM-004) |"),
    (f"MG {VIEJAS}/{VIEJAS} (v1.4, privacidad hacia la IA)", f"MG {NUEVAS}/{NUEVAS} (v1.5, historia clínica NOM-004)"),
])
edit("pruebas/e2e_ra.cjs", [("'mg-assist-v1.4'", "'mg-assist-v1.5'")])
print("mg v1.5: parche completo")
