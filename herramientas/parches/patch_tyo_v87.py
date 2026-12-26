# -*- coding: utf-8 -*-
"""TyO Assist v87 · Nuevo ingreso con un toque (fila 128). Pedido del médico, 23 dic 2026: «es muy complicado hacer un
ingreso; quiero un signo de más abajo a la derecha que abra una pestaña para capturar la historia clínica de un paciente
nuevo». Eligió «TyO Assist (Recomendado)» (primero en TyO; después, si le gusta, las demás).

  · Botón (+) fijo abajo a la derecha (arriba de la barra en el teléfono; en la esquina en computadora), en todas
    las pestañas. Se esconde con el teclado abierto y al imprimir.
  · Abre la hoja «Nuevo ingreso»: paciente, motivo y padecimiento actual, antecedentes, signos vitales y somatometría,
    exploración física, estudios, diagnóstico, plan y pronóstico. Frases rápidas = las de la historia clínica que ya
    existen (hcChipDefs y EXAM_CHIPS_BY_TYPE["Historia clínica"]); los selectores copian sus opciones de la HC.
  · «Guardar ingreso»: guarda el trabajo del paciente activo (switchFichaPatient), agrega al nuevo a la lista de la
    guardia (saveFicha + applyFichaToApp), llena la historia clínica NOM-004 6.1 de Notas y la deja armada
    (btn-hc-armar → Estructurar NOM-004, en el teléfono). Si en pantalla hay nota, laboratorios o registros sin
    paciente, la hoja pregunta si son de este paciente (sin confirm nativo).
  · La primera vez que se abre, TyO ya no se recarga sola al terminar de guardarse para usarse sin internet: borraba lo que ya
    se estaba escribiendo (y hacía fallar al azar el paso del Atlas en e2e_ra.cjs).
Sin claves nuevas (tyo_fichas_v2 y tyo_nota_draft_v1 de siempre); nada va a la IA; sin contenido clínico nuevo.
+3 pruebas (119), caché tyo-assist-v87, tarjeta del Hub, e2e, CLAUDE.md, DECISIONES-MEDICO (fila 128) y plan.

Botón en contorno, no dorado liso: la Marca pide un solo botón dorado por pantalla (docs/MARCA.md). Dentro de la página principal, con un
paciente del Expediente, el (+) no se ve: ya está registrado allá y aquí se haría otro.

Uso:  python herramientas/parches/patch_tyo_v87.py
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

# ---------------------------------------------------------------- apps/tyo/index.html
d = Doc("apps/tyo/index.html")
d.rep('<span id="foot-version">v86 Intuitiva</span>', '<span id="foot-version">v87 Intuitiva</span>', 1)
d.rep('<h3 id="cfg-title">Ajustes <span class="ver-chip">v86</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v87</span></h3>', 1)
d.rep('      version: "86",\n      versionLabel: "v86 Intuitiva",', '      version: "87",\n      versionLabel: "v87 Intuitiva",', 1)
d.rep("Autodiagnóstico determinístico (116 pruebas)", "Autodiagnóstico determinístico (119 pruebas)", 1)
d.rep("Ejecutar pruebas (116)", "Ejecutar pruebas (119)", 1)

# CSS al final del bloque principal (después de las reglas de 1100 px, para que el relleno de main no se pierda)
d.rep('''  </style>
  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />
''', '''    /* ---------- v87 · Nuevo ingreso: botón (+) abajo a la derecha y su hoja ---------- */
    .fab-ingreso {
      position: fixed; right: calc(16px + env(safe-area-inset-right)); bottom: calc(84px + env(safe-area-inset-bottom)); z-index: 61;
      width: 58px; height: 58px; padding: 0; border-radius: 50%;
      display: inline-flex; align-items: center; justify-content: center;
      border: 1.5px solid var(--gold); background: var(--card); color: var(--gold-text);
      box-shadow: 0 10px 26px rgba(0, 0, 0, 0.32);
      transition: transform 0.12s ease;
    }
    .fab-ingreso .ic { width: 28px; height: 28px; stroke-width: 2.4; }
    .fab-ingreso:active { transform: scale(0.94); }
    .fab-ingreso:focus-visible { outline: 3px solid var(--gold-line); outline-offset: 3px; }
    html.ra-kb-open .fab-ingreso { display: none; }
    main { padding-bottom: calc(156px + env(safe-area-inset-bottom)); }
    #modal-ingreso .field > .checks { margin: 0; }
    #modal-ingreso .chips { margin: 0; }
    #modal-ingreso .modal-section > .checks { margin: 14px 0 0; }
    #modal-ingreso .modal-foot { display: grid; gap: 8px; }
    #modal-ingreso .modal-foot .alert { margin: 0; }
    #modal-ingreso .modal-intro .link-gold { display: inline; padding: 0; font-size: 13.5px; }
    @media (max-width: 1079.98px) { #modal-ingreso .modal { padding-bottom: 0; } } /* la barra fija de «Guardar ingreso» llega hasta abajo */
    @media (min-width: 1080px) {
      .fab-ingreso { right: 32px; bottom: 32px; }
      main { padding-bottom: 104px; }
    }
  </style>
  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />
''', 1)

# Botón (+), antes de la barra de abajo
d.rep('''  <!-- NAVEGACIÓN INFERIOR -->
''', '''  <!-- v87 · NUEVO INGRESO: botón (+) abajo a la derecha → hoja con la historia clínica del paciente nuevo -->
  <button type="button" class="fab-ingreso no-print" id="btn-fab-ingreso" aria-label="Nuevo ingreso" title="Nuevo ingreso" aria-haspopup="dialog" aria-controls="modal-ingreso"><svg class="ic" aria-hidden="true"><use href="#i-plus"/></svg></button>

  <!-- NAVEGACIÓN INFERIOR -->
''', 1)

# Hoja «Nuevo ingreso»
d.rep('''  <!-- MODAL ENVÍO DE NOTA AL EXPEDIENTE (v72) -->
''', '''  <!-- v87 · HOJA «NUEVO INGRESO»: solo en este teléfono; el nombre y la cama nunca se envían a la IA -->
  <div class="modal-backdrop" id="modal-ingreso">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ingreso-title">
      <div class="modal-grab" aria-hidden="true"></div>
      <div class="modal-head">
        <h3 id="ingreso-title">Nuevo ingreso</h3>
        <button type="button" class="icon-round" id="btn-close-ingreso" aria-label="Cerrar nuevo ingreso"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="modal-intro">La historia clínica del paciente nuevo en una sola hoja. Llena lo que tengas: lo vacío sale como <strong>[NO REFERIDO]</strong>. Se guarda <strong>solo en este teléfono</strong> y el nombre y la cama <strong>nunca se envían a la IA</strong>. <button type="button" class="link-gold" id="btn-ni-limpiar">Limpiar hoja</button></p>

      <div class="modal-section">
        <h4>1. Paciente</h4>
        <label class="field">Nombre (solo en este teléfono)
          <input type="text" id="ni-nombre" maxlength="80" placeholder="Nombre y apellidos" autocomplete="off" />
        </label>
        <div class="grid-2">
          <label class="field">Edad
            <input type="number" id="ni-edad" inputmode="numeric" min="0" step="1" placeholder="45" />
          </label>
          <label class="field">Unidad
            <span class="select-wrap"><select id="ni-edad-unidad"><option value="a">años</option><option value="m">meses</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
          </label>
        </div>
        <div class="grid-2">
          <label class="field">Sexo
            <span class="select-wrap"><select id="ni-sexo"><option value="">Sin capturar</option><option value="M">Masculino</option><option value="F">Femenino</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
          </label>
          <label class="field">Cama / Exp.
            <input type="text" id="ni-folio" maxlength="40" placeholder="Cama 14 / Exp. 004521" autocomplete="off" />
          </label>
        </div>
        <label class="field">Servicio
          <input type="text" id="ni-servicio" maxlength="60" placeholder="Urgencias / Piso TyO" autocomplete="off" />
        </label>
        <div class="grid-2">
          <label class="field">Ocupación
            <input type="text" id="ni-ocupacion" placeholder="Albañil, estudiante…" autocomplete="off" />
          </label>
          <label class="field">Mano dominante
            <span class="select-wrap"><select id="ni-mano" data-ni-opciones="hc-mano"></select><svg class="ic"><use href="#i-chevron"/></svg></span>
          </label>
        </div>
        <label class="field">Interrogatorio
          <span class="select-wrap"><select id="ni-informante" data-ni-opciones="hc-informante"></select><svg class="ic"><use href="#i-chevron"/></svg></span>
        </label>
      </div>

      <div class="modal-section">
        <h4>2. Motivo y padecimiento actual</h4>
        <label class="field">Motivo de ingreso
          <input type="text" id="ni-motivo" placeholder="Trauma en extremidad pélvica derecha" autocomplete="off" />
        </label>
        <div class="field hc-field">
          <label for="ni-pa">Padecimiento actual</label>
          <div class="chips hc-chips" data-ni-chips="ni-pa"></div>
          <textarea id="ni-pa" class="hc-ta" placeholder="Inicio, mecanismo de lesión, evolución y síntomas…"></textarea>
        </div>
        <div class="field hc-field">
          <label for="ni-trat-previos">Tratamientos previos</label>
          <div class="chips hc-chips" data-ni-chips="ni-trat-previos"></div>
          <input type="text" id="ni-trat-previos" placeholder="Paracetamol por automedicación; valoración por huesero" autocomplete="off" />
        </div>
      </div>

      <div class="modal-section">
        <h4>3. Antecedentes</h4>
        <label class="field">Alergias
          <span class="select-wrap"><select id="ni-alergia-estado"><option value="">Sin preguntar</option><option value="niega">Niega alergias</option><option value="si">Sí, es alérgico</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
        </label>
        <div id="ni-alergia-detalle" class="hidden">
          <label class="field">¿A qué?
            <input type="text" id="ni-alergias" maxlength="120" placeholder="Ej. AINE, látex, sulfas" autocomplete="off" />
          </label>
          <div class="checks"><label class="check-pill danger-pill"><input type="checkbox" id="ni-alergia-betalact" /> Betalactámicos (penicilina, cefalosporinas)</label></div>
        </div>
        <div class="field" role="group" aria-labelledby="ni-comorb-lbl">
          <span id="ni-comorb-lbl">Enfermedades crónicas</span>
          <div class="checks" id="ni-comorb"><label class="check-pill"><input type="checkbox" id="ni-comorb-niega" /> Niega</label></div>
        </div>
        <label class="field">Otras enfermedades
          <input type="text" id="ni-comorb-otras" maxlength="120" placeholder="Ej. EPOC, hipotiroidismo" autocomplete="off" />
        </label>
        <label class="field">Medicamentos actuales
          <input type="text" id="ni-meds" maxlength="200" placeholder="Ninguno / metformina 850 mg c/12 h" autocomplete="off" />
        </label>
        <div class="field hc-field">
          <label for="ni-quirurgicos">Quirúrgicos</label>
          <div class="chips hc-chips" data-ni-chips="ni-quirurgicos"></div>
          <input type="text" id="ni-quirurgicos" placeholder="Apendicectomía en 2015" autocomplete="off" />
        </div>
        <div class="field hc-field">
          <label for="ni-traumaticos">Traumáticos</label>
          <div class="chips hc-chips" data-ni-chips="ni-traumaticos"></div>
          <input type="text" id="ni-traumaticos" placeholder="Fractura de radio distal izquierdo en 2019" autocomplete="off" />
        </div>
        <div class="grid-2">
          <label class="field">Tabaquismo
            <span class="select-wrap"><select id="ni-tabaco" data-ni-opciones="hc-tabaco"></select><svg class="ic"><use href="#i-chevron"/></svg></span>
          </label>
          <label class="field">Alcoholismo
            <span class="select-wrap"><select id="ni-alcohol" data-ni-opciones="hc-alcohol"></select><svg class="ic"><use href="#i-chevron"/></svg></span>
          </label>
        </div>
        <label class="field">Vacuna antitetánica
          <span class="select-wrap"><select id="ni-tetanos" data-ni-opciones="hc-tetanos"></select><svg class="ic"><use href="#i-chevron"/></svg></span>
        </label>
        <label class="field hidden" id="ni-embarazo-field">Embarazo / lactancia
          <span class="select-wrap"><select id="ni-embarazo"><option value="">Sin preguntar</option><option value="no">No</option><option value="embarazo">Embarazo</option><option value="lactancia">Lactancia</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
        </label>
        <div class="checks"><label class="check-pill"><input type="checkbox" id="ni-neg" /> Lo que no anoté del interrogatorio: interrogado y negado</label></div>
        <p class="cfg-help">Solo llena lo que quedó vacío: heredofamiliares, personales patológicos y no patológicos, y aparatos y sistemas.</p>
      </div>

      <div class="modal-section">
        <h4>4. Signos vitales y somatometría</h4>
        <div class="grid-2">
          <label class="field">TA (mmHg)<input type="text" id="ni-ta" placeholder="120/80" autocomplete="off" /></label>
          <label class="field">FC (lpm)<input type="number" id="ni-fc" inputmode="numeric" placeholder="78" /></label>
          <label class="field">FR (rpm)<input type="number" id="ni-fr" inputmode="numeric" placeholder="18" /></label>
          <label class="field">Temp (°C)<input type="number" id="ni-temp" inputmode="decimal" step="0.1" placeholder="36.6" /></label>
          <label class="field">SatO₂ (%)<input type="number" id="ni-spo2" inputmode="numeric" placeholder="96" /></label>
          <label class="field">Dolor EVA (0–10)<input type="number" id="ni-eva" inputmode="numeric" min="0" max="10" placeholder="5" /></label>
          <label class="field">Peso (kg)<input type="number" id="ni-peso" inputmode="decimal" step="0.1" placeholder="70" /></label>
          <label class="field">Talla (cm)<input type="number" id="ni-talla" inputmode="numeric" step="1" placeholder="170" /></label>
        </div>
        <label class="field">Estado de alerta / Glasgow
          <input type="text" id="ni-mental" placeholder="Alerta, orientado, Glasgow 15/15" autocomplete="off" />
        </label>
      </div>

      <div class="modal-section">
        <h4>5. Exploración física</h4>
        <div class="field hc-field">
          <label for="ni-miembros">Miembros (exploración traumatológica)</label>
          <div class="chips hc-chips" data-ni-chips="ni-miembros"></div>
          <textarea id="ni-miembros" class="hc-ta" placeholder="Rodilla derecha con aumento de volumen…"></textarea>
        </div>
        <div class="checks"><label class="check-pill"><input type="checkbox" id="ni-ef-normal" /> Cabeza, cuello, tórax y abdomen sin alteraciones</label></div>
      </div>

      <div class="modal-section">
        <h4>6. Estudios, diagnóstico y plan</h4>
        <label class="field">Estudios de laboratorio y gabinete
          <textarea id="ni-estudios" class="hc-ta" placeholder="Radiografía AP y lateral de tobillo derecho: …"></textarea>
        </label>
        <label class="field">Diagnóstico de ingreso
          <textarea id="ni-dx" rows="2" maxlength="120" placeholder="Ej. fractura transtrocantérica de cadera derecha"></textarea>
        </label>
        <label class="field">Plan e indicaciones
          <textarea id="ni-plan" class="hc-ta" placeholder="Inmovilización con férula posterior, analgesia, valoración preoperatoria…"></textarea>
        </label>
        <div class="field hc-field">
          <label for="ni-pron">Pronóstico</label>
          <div class="chips hc-chips" data-ni-chips="ni-pron"></div>
          <input type="text" id="ni-pron" placeholder="Bueno para la vida, reservado para la función" autocomplete="off" />
        </div>
      </div>

      <div class="modal-section">
        <h4>Privacidad</h4>
        <label class="field">Borrar la ficha automáticamente después de
          <span class="select-wrap"><select id="ni-ttl"><option value="12">12 horas</option><option value="24" selected>24 horas</option><option value="72">72 horas</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
        </label>
      </div>

      <div class="modal-foot">
        <div id="ni-status" role="status" aria-live="polite"></div>
        <div class="alert warn hidden" id="ni-pantalla">
          <strong>En pantalla hay datos sin paciente</strong> (nota, laboratorios o registros). ¿Son de este paciente?
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-ni-conservar">Sí, guardarlos con él</button>
            <button type="button" class="btn btn-danger btn-sm" id="btn-ni-borrar">No, borrarlos</button>
          </div>
        </div>
        <button type="button" class="btn btn-primary btn-lg btn-block" id="btn-ingreso-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar ingreso</button>
      </div>
    </div>
  </div>

  <!-- MODAL ENVÍO DE NOTA AL EXPEDIENTE (v72) -->
''', 1)

# Lógica, junto a la lista de pacientes de la guardia
d.rep('''      function fichaInitials(nombre) {
''', r'''      /* =======================================================
         v87: NUEVO INGRESO CON UN TOQUE (pedido del médico, 23 dic 2026, fila 128: «es muy complicado hacer un ingreso»)
         Botón (+) abajo a la derecha → hoja «Nuevo ingreso» con la historia clínica del paciente nuevo → «Guardar ingreso»:
         guarda el trabajo del paciente activo, agrega al nuevo a la lista de la guardia (ficha), llena la HC NOM-004 6.1
         de Notas y la deja armada para copiar. Claves de siempre (tyo_fichas_v2 y tyo_nota_draft_v1); nada va a la IA.
      ======================================================= */
      // Lo de la hoja que pasa tal cual a Notas (id de la hoja → ids de Notas).
      const NI_CAMPOS = {
        "ni-ocupacion": ["hc-ocupacion"], "ni-mano": ["hc-mano"], "ni-informante": ["hc-informante"],
        "ni-motivo": ["ing-motivo"], "ni-pa": ["nota-input"], "ni-trat-previos": ["hc-trat-previos"],
        "ni-quirurgicos": ["hc-quirurgicos"], "ni-traumaticos": ["hc-traumaticos"],
        "ni-tabaco": ["hc-tabaco"], "ni-alcohol": ["hc-alcohol"], "ni-tetanos": ["hc-tetanos"],
        "ni-ta": ["nv-ta"], "ni-fc": ["nv-fc"], "ni-fr": ["nv-fr"], "ni-temp": ["nv-temp"], "ni-spo2": ["nv-spo2"], "ni-eva": ["nv-eva"],
        "ni-mental": ["ing-mental"], "ni-miembros": ["hc-miembros"],
        "ni-estudios": ["hc-estudios"], "ni-plan": ["hc-trat"], "ni-pron": ["hc-pron", "ing-pron"]
      };
      const NI_CHIPS_VISIBLES = 4;

      // Frases rápidas de la hoja: las mismas de la historia clínica (sin frases nuevas).
      function niChipDefs() {
        const hc = hcChipDefs();
        const pa = (EXAM_CHIPS_BY_TYPE[HC_TIPO] || []).map((c) => [String(c.label).replace(/^\+\s*/, ""), c.text]);
        return { "ni-pa": { sep: " ", items: pa }, "ni-trat-previos": hc["hc-trat-previos"], "ni-quirurgicos": hc["hc-quirurgicos"],
          "ni-traumaticos": hc["hc-traumaticos"], "ni-miembros": hc["hc-miembros"], "ni-pron": hc["hc-pron"] };
      }

      // Pura: lo capturado en la hoja → { ficha, campos, ttl }; «campos» = id de Notas → valor. actual(id) es lo que ya hay
      // en pantalla: «negado» y «sin alteraciones» solo llenan lo vacío. El nombre y la cama solo van a la ficha.
      function niPlan(v, actual) {
        v = v || {};
        const ya = typeof actual === "function" ? actual : () => "";
        const t = (k) => String(v[k] == null ? "" : v[k]).trim();
        const ficha = normalizeFicha({
          nombre: t("ni-nombre"), edad: t("ni-edad"), edadUnidad: t("ni-edad-unidad"), sexo: t("ni-sexo"), folio: t("ni-folio"),
          servicio: t("ni-servicio"), dx: t("ni-dx"), peso: t("ni-peso"), talla: t("ni-talla"),
          alergiaEstado: t("ni-alergia-estado"), alergias: t("ni-alergias"), alergiaBetalact: v["ni-alergia-betalact"] === true,
          embarazo: t("ni-embarazo"), comorb: Array.isArray(v.comorb) ? v.comorb : [], comorbOtras: t("ni-comorb-otras"), meds: t("ni-meds")
        });
        const campos = {};
        Object.keys(NI_CAMPOS).forEach((k) => { const x = t(k); if (x) NI_CAMPOS[k].forEach((id) => { campos[id] = x; }); });
        // Igual que hcPrefillFromFicha: crónicos, medicamentos y embarazo salen de la ficha
        const cron = ficha.comorb.map(hcComorbTexto).filter(Boolean);
        if (ficha.comorbOtras) cron.push(ficha.comorbOtras);
        if (cron.length) campos["hc-cronicos"] = cron.join("; ");
        else if (v["ni-comorb-niega"] === true && !ficha.comorb.length) campos["hc-cronicos"] = hcChipDefs()["hc-cronicos"].neg[1];
        const meds = [];
        if (ficha.comorb.includes("Anticoagulado")) meds.push("Anticoagulante oral");
        if (ficha.meds) meds.push(ficha.meds);
        if (meds.length) campos["hc-meds"] = meds.join("; ");
        if (ficha.sexo === "F" && ficha.embarazo) campos["hc-embarazo"] = ({ no: "No", embarazo: "Sí (embarazo referido)", lactancia: "En lactancia" })[ficha.embarazo];
        const get = (id) => campos[id] || ya(id) || "";
        const secs = (v["ni-neg"] === true ? ["ahf", "apnp", "app", "ipas"] : []).concat(v["ni-ef-normal"] === true ? ["ef"] : []);
        secs.forEach((s) => Object.assign(campos, hcNegDefaults(s, get)));
        return { ficha, campos, ttl: fichaTtl(v["ni-ttl"]) };
      }

      // Pura: lo que falta o está mal antes de guardar (las reglas de la ficha, más nombre o cama).
      function niValidar(plan, nPacientes) {
        const f = plan && plan.ficha ? plan.ficha : normalizeFicha({});
        const errs = [];
        if (!f.nombre && !f.folio) errs.push("Anota el nombre o la cama/expediente para encontrarlo en tu lista.");
        validateFicha(f).errors.forEach((e) => errs.push(e));
        if (nPacientes >= FICHA_MAX_PATIENTS) errs.push("Tu guardia ya tiene " + FICHA_MAX_PATIENTS + " pacientes. Quita a alguno de la lista para agregar otro.");
        return errs;
      }

      function niLeer() {
        const v = {};
        document.querySelectorAll("#modal-ingreso input[id^='ni-'], #modal-ingreso select[id^='ni-'], #modal-ingreso textarea[id^='ni-']").forEach((el) => {
          v[el.id] = el.type === "checkbox" ? el.checked : el.value;
        });
        v.comorb = Array.from(document.querySelectorAll("#ni-comorb input[data-comorb]:checked")).map((el) => el.dataset.comorb);
        return v;
      }

      function niEstado(tipo, lineas) {
        const box = $("ni-status");
        if (!box) return;
        if (!lineas || !lineas.length) { box.innerHTML = ""; return; }
        box.innerHTML = '<div class="alert ' + tipo + '"><strong>Revisa el ingreso:</strong><br>• ' + lineas.map(escapeHtml).join("<br>• ") + "</div>";
      }

      function niRenderChips() {
        const defs = niChipDefs();
        document.querySelectorAll("#modal-ingreso [data-ni-chips]").forEach((box) => {
          const id = box.dataset.niChips, def = defs[id];
          const lbl = document.querySelector('#modal-ingreso label[for="' + id + '"]');
          const campo = lbl ? lbl.textContent.trim() : "";
          const all = [];
          if (def && def.neg) all.push({ neg: true, label: def.neg[0], phrase: def.neg[1] });
          if (def) def.items.forEach((it) => all.push({ label: it[0], phrase: it[1] }));
          box.textContent = "";
          box.classList.remove("show-all");
          box.classList.toggle("hidden", !all.length);
          const limit = all.length > NI_CHIPS_VISIBLES + 1 ? NI_CHIPS_VISIBLES : all.length;
          all.forEach((c, k) => {
            const b = document.createElement("button");
            b.type = "button";
            b.className = "chip ni-chip" + (k >= limit ? " hc-more-item" : "");
            b.dataset.phrase = c.phrase;
            if (c.neg) b.dataset.neg = "1";
            b.setAttribute("aria-label", c.label + (campo ? " (" + campo + ")" : ""));
            b.setAttribute("aria-pressed", "false");
            const plus = document.createElement("span");
            plus.className = "chip-plus";
            plus.textContent = "+";
            b.appendChild(plus);
            b.appendChild(document.createTextNode(c.label));
            box.appendChild(b);
          });
          if (limit < all.length) {
            const more = document.createElement("button");
            more.type = "button";
            more.className = "chip hc-more-toggle";
            more.dataset.rest = String(all.length - limit);
            more.setAttribute("aria-expanded", "false");
            more.textContent = "+ " + (all.length - limit) + " más";
            box.appendChild(more);
          }
        });
        niSyncChips();
      }

      function niSyncChips() {
        const defs = niChipDefs();
        document.querySelectorAll("#modal-ingreso [data-ni-chips]").forEach((box) => {
          const id = box.dataset.niChips, def = defs[id] || {}, el = $(id);
          const v = el ? String(el.value || "").trim() : "", low = v.toLowerCase();
          box.querySelectorAll(".ni-chip").forEach((b) => {
            const ph = b.dataset.phrase || "";
            const on = (b.dataset.neg === "1" || def.exclusive) ? hcNorm(v) === hcNorm(ph) : (!!ph && low.indexOf(ph.toLowerCase()) !== -1);
            b.classList.toggle("is-on", on);
            b.setAttribute("aria-pressed", on ? "true" : "false");
            const plus = b.querySelector(".chip-plus");
            if (plus) plus.textContent = on ? "✓" : "+";
          });
        });
      }

      function niSync() {
        $("ni-alergia-detalle").classList.toggle("hidden", $("ni-alergia-estado").value !== "si");
        $("ni-embarazo-field").classList.toggle("hidden", $("ni-sexo").value !== "F");
        niSyncChips();
      }

      function niAbrir(opts) {
        const bg = $("modal-ingreso");
        if (!bg) return false;
        niEstado("", []);
        $("ni-pantalla").classList.add("hidden");
        niSync();
        bg.classList.add("open");
        const sheet = bg.querySelector(".modal");
        if (sheet) sheet.scrollTop = 0;
        if (!opts || opts.foco !== false) setTimeout(() => { try { if (!$("ni-nombre").value) $("ni-nombre").focus({ preventScroll: true }); } catch (_) {} }, 60);
        return true;
      }

      function niCerrar() {
        const bg = $("modal-ingreso");
        if (!bg || !bg.classList.contains("open")) return;
        bg.classList.remove("open");
        $("ni-pantalla").classList.add("hidden");
      }

      function niLimpiar() {
        document.querySelectorAll("#modal-ingreso input, #modal-ingreso select, #modal-ingreso textarea").forEach((el) => {
          if (el.type === "checkbox") { el.checked = false; return; }
          if (el.tagName === "SELECT") { const o = Array.from(el.options).find((x) => x.defaultSelected) || el.options[0]; el.value = o ? o.value : ""; return; }
          el.value = "";
        });
        niEstado("", []);
        $("ni-pantalla").classList.add("hidden");
        document.querySelectorAll("#modal-ingreso [data-ni-chips]").forEach((box) => {
          box.classList.remove("show-all");
          const more = box.querySelector(".hc-more-toggle");
          if (more) { more.setAttribute("aria-expanded", "false"); more.textContent = "+ " + more.dataset.rest + " más"; }
        });
        niSync();
      }

      // pantalla: undefined = preguntar si hay datos sin paciente; "conservar" = son de este paciente; "borrar" = se borran.
      function niGuardar(pantalla) {
        const v = niLeer();
        const errs = niValidar(niPlan(v), listFichas().length);
        if (errs.length) { niEstado("danger", errs); return false; }
        niEstado("", []);
        const activo = loadFicha();
        let sinDueno = false;
        if (!activo) { try { sinDueno = snapshotHasData(captureWorkSnapshot()) || pxSinLabels().length > 0; } catch (_) { sinDueno = false; } }
        if (sinDueno && pantalla !== "conservar" && pantalla !== "borrar") {
          $("ni-pantalla").classList.remove("hidden");
          try { $("ni-pantalla").scrollIntoView({ block: "nearest" }); } catch (_) {}
          return false;
        }
        $("ni-pantalla").classList.add("hidden");
        if (activo) {
          // Guarda la nota y los registros del paciente activo (siguen en su lista) y deja la pantalla limpia
          if (!switchFichaPatient(null)) return false;
        } else if (sinDueno && pantalla === "borrar") {
          resetAllPatientData(true);
          pxStores().forEach((s) => { const raw = pxRawGet(s.key); if (raw && raw.byId && raw.byId._sin) { delete raw.byId._sin; pxRawSet(s.key, raw); } });
          document.dispatchEvent(new Event("tyo-patient-change"));
          pxRenderAll();
        }
        // Ya con la pantalla del paciente nuevo: «negado» y «sin alteraciones» miran lo que quedó en ella
        const plan = niPlan(v, hcVal);
        if (!saveFicha(plan.ficha, plan.ttl)) { niEstado("warn", ["Tu guardia ya tiene " + FICHA_MAX_PATIENTS + " pacientes. Quita a alguno de la lista para agregar otro."]); return false; }
        applyFichaToApp(plan.ficha, true);
        updateFichaChip();
        $("nota-tipo").value = HC_TIPO;
        updateNotaUI();
        syncNotaTypePills();
        Object.keys(plan.campos).forEach((id) => { const el = $(id); if (el) el.value = plan.campos[id]; });
        const rec = loadFicha();
        if (rec && $("hc-prefill-id")) $("hc-prefill-id").value = String(rec.id);
        try { $("nota-input").dispatchEvent(new Event("input", { bubbles: true })); } catch (_) {}
        try { updateVitalsSummaryUI(); } catch (_) {}
        try { updateNotaPacienteSummary(); } catch (_) {}
        try { hcRefresh(); } catch (_) {}
        try { saveNotaDraftLocal(); } catch (_) {}
        niLimpiar();
        niCerrar();
        const quien = fichaInitials(plan.ficha.nombre) || plan.ficha.folio || "Px";
        if (isTabOn("tab-notas")) {
          switchTab("tab-notas");
          try { $("btn-hc-armar").click(); } catch (_) {}
          showToast("✅ Ingreso guardado (" + quien + "). Su historia clínica quedó armada en Notas.");
        } else {
          showToast("✅ Ingreso guardado (" + quien + "). Enciende «Notas» en Ajustes para ver su historia clínica.");
        }
        return true;
      }

      /* Dentro de tu página principal y con un paciente del Expediente, el (+) no se ve: ya está registrado allá */
      function niSyncFab() {
        const f = $("btn-fab-ingreso");
        if (!f) return;
        let rx = false;
        if (window.parent !== window) { try { const s = loadFichaStore(), it = s.items.find((x) => x.id === s.activeId); rx = !!(it && it.rxPacienteId); } catch (_) {} }
        f.classList.toggle("hidden", rx);
      }

      function initIngresoV87() {
        const fab = $("btn-fab-ingreso"), bg = $("modal-ingreso");
        if (!fab || !bg) return;
        niSyncFab();
        // Selectores con las mismas opciones de la historia clínica
        bg.querySelectorAll("select[data-ni-opciones]").forEach((sel) => {
          const src = $(sel.dataset.niOpciones);
          if (!src || sel.options.length) return;
          Array.from(src.options).forEach((o) => sel.appendChild(new Option(o.textContent, o.value)));
        });
        // Enfermedades crónicas: «Niega» + las mismas de la ficha
        const box = $("ni-comorb");
        FICHA_COMORB.forEach((c) => {
          const lab = document.createElement("label");
          lab.className = "check-pill";
          const inp = document.createElement("input");
          inp.type = "checkbox";
          inp.dataset.comorb = c;
          lab.appendChild(inp);
          lab.appendChild(document.createTextNode(" " + c));
          box.appendChild(lab);
        });
        box.addEventListener("change", (e) => {
          const t = e.target;
          if (!t || t.type !== "checkbox" || !t.checked) return;
          if (t.id === "ni-comorb-niega") box.querySelectorAll("input[data-comorb]").forEach((x) => { x.checked = false; });
          else $("ni-comorb-niega").checked = false;
        });
        niRenderChips();
        fab.addEventListener("click", () => niAbrir());
        $("btn-close-ingreso").addEventListener("click", () => { niCerrar(); try { fab.focus({ preventScroll: true }); } catch (_) {} });
        bg.addEventListener("click", (e) => {
          if (e.target === bg) { niCerrar(); return; }
          const more = e.target.closest(".hc-more-toggle");
          if (more) {
            const chips = more.closest("[data-ni-chips]");
            const open = !chips.classList.contains("show-all");
            chips.classList.toggle("show-all", open);
            more.setAttribute("aria-expanded", open ? "true" : "false");
            more.textContent = open ? "Menos" : "+ " + more.dataset.rest + " más";
            return;
          }
          const chip = e.target.closest(".ni-chip");
          if (chip) {
            const id = chip.closest("[data-ni-chips]").dataset.niChips;
            const def = niChipDefs()[id], el = $(id);
            if (!def || !el) return;
            el.value = hcApplyPhrase(el.value, chip.dataset.phrase || "", def, chip.dataset.neg === "1");
            niSyncChips();
          }
        });
        bg.addEventListener("input", () => { niSyncChips(); niEstado("", []); }); // al corregir, el aviso de error se va
        bg.addEventListener("change", niSync);
        $("btn-ingreso-guardar").addEventListener("click", () => niGuardar());
        $("btn-ni-conservar").addEventListener("click", () => niGuardar("conservar"));
        $("btn-ni-borrar").addEventListener("click", () => niGuardar("borrar"));
        $("btn-ni-limpiar").addEventListener("click", () => { niLimpiar(); showToast("Hoja de ingreso en blanco."); });
      }

      function fichaInitials(nombre) {
''', 1)

d.rep('''      function updateFichaChip() {
        const rec = loadFicha();
''', '''      function updateFichaChip() {
        try { niSyncFab(); } catch (_) {} /* v87 */
        const rec = loadFicha();
''', 1)
d.rep('''        ["Barra guiada v80", initPasosV80],
''', '''        ["Barra guiada v80", initPasosV80],
        ["Nuevo ingreso v87", initIngresoV87],
''', 1)
d.rep('''          get "raPasos"() { return raPasos; },
''', '''          get "raPasos"() { return raPasos; },
          get "FICHA_COMORB"() { return FICHA_COMORB; },
          get "hcChipDefs"() { return hcChipDefs; },
          get "niPlan"() { return niPlan; },
          get "niValidar"() { return niValidar; },
          get "niChipDefs"() { return niChipDefs; },
          get "niAbrir"() { return niAbrir; },
          get "niCerrar"() { return niCerrar; },
''', 1)
d.rep('''          if (waitingSwWorker) waitingSwWorker.postMessage({ type: "SKIP_WAITING" });
          else window.location.reload();
        });
      }
''', '''          swRecarga = true;
          if (waitingSwWorker) waitingSwWorker.postMessage({ type: "SKIP_WAITING" });
          else window.location.reload();
        });
      }
      /* v87 · Se recarga solo al cambiar de versión. La primera vez no hay versión anterior de TyO (aunque vengas de la portada, que ya controla
         la página): recargar a los pocos segundos borraba lo que el médico estaba escribiendo */
      let swRecarga = "serviceWorker" in navigator && ((navigator.serviceWorker.controller || {}).scriptURL || "") === new URL("./sw.js", location.href).href;
''', 1)
d.rep('''          if (refreshing) return;
          refreshing = true;
          window.location.reload();''', '''          if (refreshing || !swRecarga) { swRecarga = true; return; }
          refreshing = true;
          window.location.reload();''', 1)
d.rep('''            const next = reg.installing;
            if (!next) return;
            next.addEventListener("statechange", () => {
              if (next.state === "installed" && navigator.serviceWorker.controller) {''', '''            const next = reg.installing, habia = !!reg.active; /* v87 · la primera vez no hay nada que actualizar */
            if (!next) return;
            next.addEventListener("statechange", () => {
              if (next.state === "installed" && habia) {''', 1)
d.save()

# ---------------------------------------------------------------- apps/tyo/selftest.js
s = Doc("apps/tyo/selftest.js")
T = r'''

        addTest("117. v87 Nuevo ingreso: botón (+) fijo abajo a la derecha que abre y cierra la hoja «Nuevo ingreso» (campos con nombre y opciones de la HC)",
          (() => {
            const fab = $("btn-fab-ingreso"), bg = $("modal-ingreso");
            if (!fab || !bg) return false;
            const cs = getComputedStyle(fab);
            const fabOk = fab.getAttribute("aria-label") === "Nuevo ingreso" && cs.position === "fixed" && parseFloat(cs.right) <= 40 && !!fab.querySelector('use[href="#i-plus"]');
            const dlg = bg.querySelector('[role="dialog"]');
            const dlgOk = !!dlg && dlg.getAttribute("aria-labelledby") === "ingreso-title" && $("ingreso-title").textContent === "Nuevo ingreso";
            const campos = Array.from(bg.querySelectorAll("input, select, textarea"));
            const conNombre = campos.length >= 35 && campos.every((el) => el.getAttribute("aria-label") || el.closest("label") || bg.querySelector('label[for="' + el.id + '"]'));
            const opciones = ["tabaco", "alcohol", "tetanos", "mano", "informante"].every((k) => {
              const a = $("ni-" + k), b = $("hc-" + k);
              return !!a && !!b && a.options.length === b.options.length && Array.from(a.options).every((o, i) => o.value === b.options[i].value);
            });
            const chips = bg.querySelectorAll(".ni-chip").length >= 25 && bg.querySelectorAll("#ni-comorb input[data-comorb]").length === FICHA_COMORB.length;
            const estaba = bg.classList.contains("open");
            let abre = false, cierra = estaba;
            try { abre = niAbrir({ foco: false }) && bg.classList.contains("open"); }
            finally { if (!estaba) { niCerrar(); cierra = !bg.classList.contains("open"); } }
            return fabOk && dlgOk && conNombre && opciones && chips && abre && cierra;
          })(), "#btn-fab-ingreso, #modal-ingreso con nombre, campos con etiqueta y las opciones de la historia clínica");

        addTest("118. v87 Nuevo ingreso: la hoja llena la ficha y la historia clínica (crónicos, medicamentos y embarazo de la ficha; «negado» y «sin alteraciones» solo en lo vacío; el nombre no entra a la nota)",
          (() => {
            const v = { "ni-nombre": " Ana Prueba ", "ni-edad": "34", "ni-edad-unidad": "a", "ni-sexo": "F", "ni-folio": "Cama 7", "ni-dx": "Fractura de radio distal izquierdo",
              "ni-peso": "60", "ni-talla": "160", "ni-alergia-estado": "niega", "ni-embarazo": "no", comorb: ["HAS", "Anticoagulado"], "ni-meds": "Losartán 50 mg c/12 h",
              "ni-motivo": "Caída de su altura", "ni-pa": "Inicia hace 2 horas.", "ni-ta": "130/80", "ni-pron": "Bueno para la vida", "ni-traumaticos": "Fractura de clavícula en 2010",
              "ni-neg": true, "ni-ef-normal": true, "ni-ttl": "72" };
            const p = niPlan(v, (id) => (id === "hc-abdomen" ? "Doloroso en hipogastrio" : ""));
            const dd = hcChipDefs(), f = p.ficha, c = p.campos;
            const fichaOk = f.nombre === "Ana Prueba" && f.edad === 34 && f.sexo === "F" && f.folio === "Cama 7" && f.alergiaEstado === "niega" && f.embarazo === "no" &&
              f.comorb.join() === "HAS,Anticoagulado" && f.peso === 60 && f.dx === "Fractura de radio distal izquierdo" && p.ttl === 72;
            const notaOk = c["ing-motivo"] === "Caída de su altura" && c["nota-input"] === "Inicia hace 2 horas." && c["nv-ta"] === "130/80" &&
              c["hc-pron"] === "Bueno para la vida" && c["ing-pron"] === "Bueno para la vida" && c["hc-cronicos"] === "Hipertensión arterial sistémica" &&
              c["hc-meds"] === "Anticoagulante oral; Losartán 50 mg c/12 h" && c["hc-embarazo"] === "No";
            const negOk = c["hc-ahf"] === dd["hc-ahf"].neg[1] && c["hc-traumaticos"] === "Fractura de clavícula en 2010" && c["hc-quirurgicos"] === "Negados" && c["hc-tabaco"] === "Negado" &&
              c["hc-cabeza"] === dd["hc-cabeza"].items[0][1] && !("hc-abdomen" in c) && !("hc-tetanos" in c);
            const sinNombre = Object.keys(c).every((id) => String(c[id]).indexOf("Ana Prueba") === -1 && String(c[id]).indexOf("Cama 7") === -1);
            const m = niPlan({ "ni-nombre": "Luis", "ni-sexo": "M", "ni-embarazo": "embarazo", "ni-comorb-niega": true });
            const mOk = m.ficha.embarazo === "" && !("hc-embarazo" in m.campos) && m.campos["hc-cronicos"] === dd["hc-cronicos"].neg[1] && m.ttl === 24 && !("hc-ahf" in m.campos);
            return fichaOk && notaOk && negOk && sinNombre && mOk;
          })(), "ficha + campos de Notas; lo ya escrito en pantalla no se pisa");

        addTest("119. v87 Nuevo ingreso: no se guarda sin nombre ni cama, con datos fuera de rango, con alergia sin detalle ni con la lista de la guardia llena",
          (() => {
            const vacio = niValidar(niPlan({}), 0);
            const ok = niValidar(niPlan({ "ni-folio": "Cama 3" }), 0);
            const rango = niValidar(niPlan({ "ni-nombre": "Px", "ni-edad": "150", "ni-peso": "900" }), 0);
            const alergia = niValidar(niPlan({ "ni-nombre": "Px", "ni-alergia-estado": "si" }), 0);
            const llena = niValidar(niPlan({ "ni-nombre": "Px" }), FICHA_MAX_PATIENTS);
            return vacio.length === 1 && /nombre o la cama/.test(vacio[0]) && ok.length === 0 && rango.length === 2 && alergia.length === 1 && /Alergias/.test(alergia[0]) &&
              llena.length === 1 && llena[0].indexOf(String(FICHA_MAX_PATIENTS)) !== -1;
          })(), "mismas reglas que la ficha, más nombre o cama");'''
i = s.txt.index('addTest("116. v86 Marca 2.1')
FIN116 = '"capa común core/ra-ds-1.0.css");'
j = s.txt.index(FIN116, i) + len(FIN116)
s.txt = s.txt[:j] + T + s.txt[j:]
s.save()

# ---------------------------------------------------------------- apps/tyo/sw.js
w = Doc("apps/tyo/sw.js")
w.rep("para TyO Assist (v86)", "para TyO Assist (v87)", 1)
w.rep('const CACHE_NAME = "tyo-assist-v86";', 'const CACHE_NAME = "tyo-assist-v87";', 1)
w.save()

# ---------------------------------------------------------------- Hub: tarjeta de TyO
h = Doc("index.html")
i = h.txt.index('appName: "TyO Assist",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = (blk.replace('version: "v86"', 'version: "v87"', 1)
         .replace('desc: "Guardia ortopédica completa: clasificación', 'desc: "Guardia ortopédica completa: nuevo ingreso con su historia clínica en una sola hoja (+), clasificación', 1)
         .replace('"116 pruebas"', '"119 pruebas"', 1))
assert nb.count('v87') == 1 and '119 pruebas' in nb and 'nuevo ingreso' in nb, "tarjeta de TyO en el Hub"
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

# ---------------------------------------------------------------- e2e: nombre del caché
e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'tyo-assist-v86'") == 2, "e2e: caché de TyO"
e.txt = e.txt.replace("'tyo-assist-v86'", "'tyo-assist-v87'")
e.save()

# ---------------------------------------------------------------- CLAUDE.md
c = Doc("CLAUDE.md")
c.rep("| tyo | TyO Assist | v86 | 116 |", "| tyo | TyO Assist | v87 | 119 |", 1)
c.rep("casillas alineadas y etiquetas en minúsculas] (v86)) |", "casillas alineadas y etiquetas en minúsculas] (v86) + nuevo ingreso con un toque [botón (+) abajo a la derecha → hoja «Nuevo ingreso» con la historia clínica del paciente nuevo → «Guardar ingreso» lo agrega a la lista de la guardia y deja la HC NOM-004 6.1 armada en Notas; sin claves nuevas; fila 128] (v87)) |", 1)
c.save()

# ---------------------------------------------------------------- DECISIONES-MEDICO.md (fila 127)
m = Doc("docs/DECISIONES-MEDICO.md")
FILA = ("| 128 | 23 dic 2026 | TyO Assist · nuevo ingreso | «ES MUY COMPLICADO HACER UN INGRESO, QUIERO QUE PARA INGRESAR UN PACIENTE TENGA EN LA PARTE INFERIOR DERECHA DE LA PANTALLA UN SIGNO DE MAS, LE PICO Y ME ABRE UNA PESTAÑA PARA CAPTURAR LOS DATOS DE LA HISORIA CLINICA DE UN PACIENTE NUEVO». "
        "Pregunta: ¿en qué app va el botón (+)? Opciones: «TyO Assist (Recomendado)» o «Las 15 especialidades» | "
        "«TyO Assist (Recomendado)». Botón (+) abajo a la derecha en todas las pestañas → hoja «Nuevo ingreso» con la historia clínica del paciente nuevo "
        "(paciente, motivo y padecimiento actual, antecedentes, signos vitales y somatometría, exploración física, estudios, diagnóstico, plan y pronóstico) → "
        "«Guardar ingreso» guarda el trabajo del paciente activo, agrega al nuevo a la lista de la guardia y deja la HC NOM-004 6.1 armada en Notas. "
        "Usa las frases rápidas y opciones que la historia clínica de TyO ya tenía: sin contenido clínico nuevo, sin claves nuevas y nada va a la IA. "
        "Pedido directo del médico durante la pausa de la fila 123; vale solo para esta función. | "
        "TyO v87 (`patch_tyo_v87.py`, caché `tyo-assist-v87`, 119 pruebas) | Chat con Claude Code, 23 dic 2026 |\n")
i = m.txt.index("| 127 | 25 dic 2026 |")
j = m.txt.index("\n", i) + 1
m.txt = m.txt[:j] + FILA + m.txt[j:]
m.save()

# ---------------------------------------------------------------- Resident-Assist-plan.md (fines de línea mezclados: se toca por bytes)
p = os.path.join(ROOT, "docs", "Resident-Assist-plan.md")
with io.open(p, "rb") as fh:
    raw = fh.read()
FIN = b"\r\n" if b"## Pendientes\r\n\r\n" in raw else b"\n"  # el mismo fin de línea que sus vecinas
ANCLA = b"## Pendientes" + FIN + FIN
assert raw.count(ANCLA) == 1, "plan: ancla de Pendientes"
ENTRADA = ("- **TyO v87 · nuevo ingreso con un toque (23 dic 2026, fila 128; pedido del médico: «es muy complicado hacer un ingreso»):** "
           "botón (+) abajo a la derecha en todas las pestañas. Abre la hoja «Nuevo ingreso» con la historia clínica del paciente nuevo: "
           "paciente, motivo y padecimiento actual, antecedentes, signos vitales, exploración física, estudios, diagnóstico, plan y pronóstico, "
           "con las mismas frases rápidas de la HC. «Guardar ingreso» guarda el trabajo del paciente activo, agrega al nuevo a la lista de la guardia "
           "y deja la HC NOM-004 6.1 armada en Notas. Si en pantalla hay una nota sin paciente, la hoja pregunta si es de él. "
           "Sin claves nuevas; nada va a la IA; 119 pruebas. Siguiente, si al médico le gusta en guardia: el mismo botón en las demás especialidades.").encode("utf-8") + FIN
raw = raw.replace(ANCLA, ANCLA + ENTRADA, 1)
with io.open(p, "wb") as fh:
    fh.write(raw)
print("ok docs/Resident-Assist-plan.md")
