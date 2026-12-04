#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pedi Assist v1.8: «Emitir en Recetario» (borrador ra-receta-borrador 1.0.0 por sessionStorage).
Réplica de MG v1.5.6 / Cx v1.9 adaptada a PEDI_MEDS y formatRxItem(item, ctx). No recalcula dosis:
usa computePediDose/formatRxItem tal como imprime la receta. Aplica en memoria; escribe solo si todos los conteos coinciden.
Uso: patch_pedi_v1.8.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
docs = []


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        self.crlf = "\r\n" in self.t
        self.t = self.t.replace("\r\n", "\n")
        self.rel = rel
        docs.append(self)

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace("\n", "\r\n") if self.crlf else self.t)


d = Doc("apps/pedi/index.html")
rep = d.rep

# ---- versión y contadores
rep('Pedi Assist v1.7 · Tema "Base44"', 'Pedi Assist v1.8 · Tema "Base44"')
rep('PEDI · v1.7</span>', 'PEDI · v1.8</span>')
rep('<strong>Pedi Assist v1.7</strong>', '<strong>Pedi Assist v1.8</strong>')
rep('Ajustes · Pedi Assist v1.7', 'Ajustes · Pedi Assist v1.8')
rep('(54 pruebas)', '(56 pruebas)')
rep('Ejecutar pruebas (54)', 'Ejecutar pruebas (56)')
rep('version: "1.7", prefix', 'version: "1.8", prefix')
rep('RESPALDO AES-GCM & 54 PRUEBAS', 'RESPALDO AES-GCM & 56 PRUEBAS')
rep('// 54 Pruebas Determinísticas Pediátricas', '// 56 Pruebas Determinísticas Pediátricas')

# ---- botón
rep('''          <div class="btn-row no-print">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-save">''',
'''          <div class="btn-row no-print">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-recetario"><svg class="ic gold"><use href="#i-shield"/></svg>Emitir en Recetario</button>
          </div>
          <div class="btn-row no-print">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-save">''')

# ---- hoja modal
rep('''  <!-- MODAL VISION IA: RECORTE Y PRIVACIDAD''',
'''  <!-- MODAL v1.8: LO QUE VA AL RECETARIO (sessionStorage, 10 min; no usa IA) -->
  <div class="modal-backdrop" id="modal-receta-envio">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="receta-envio-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="receta-envio-title"><svg class="ic gold"><use href="#i-shield"/></svg> Esto es lo que va al Recetario</h3><button type="button" class="icon-round" id="btn-close-receta-envio" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div id="receta-envio-body"></div>
      <div class="btn-duo" style="margin-top:14px">
        <button type="button" class="btn btn-secondary" id="btn-receta-envio-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-receta-envio-send">Enviar y abrir</button>
      </div>
    </div>
  </div>

  <!-- MODAL VISION IA: RECORTE Y PRIVACIDAD''')

# ---- habilitar/deshabilitar el botón
rep('''        $("rx-receta-output").textContent = rxState.items.length ? buildRecetaText() : "";
        const m = readMedico();''',
'''        $("rx-receta-output").textContent = rxState.items.length ? buildRecetaText() : "";
        raRefreshBtn();
        const m = readMedico();''')
rep('''        it[rf] = rf === "nota" ? e.target.value : Number(e.target.value);
        rxState.edited = true;''',
'''        it[rf] = rf === "nota" ? e.target.value : Number(e.target.value);
        raRefreshBtn();
        rxState.edited = true;''')

# ---- lógica
rep('''      $("btn-receta-save").addEventListener("click", () => { const t = buildRecetaText();''',
'''      /* =======================================================
         v1.8 · EMITIR EN RECETARIO (ra-receta-borrador 1.0.0)
         El borrador viaja solo por sessionStorage (10 min). No toca localStorage ni la IA.
         No recalcula nada: transporta lo que imprime la receta (computePediDose / formatRxItem).
      ======================================================= */
      const RA_INBOX_KEY = "ra_v1_receta_inbox";
      const RA_INBOX_TTL = 10 * 60 * 1000;
      const RA_AVISO_MGKG = "El Recetario no valida mg/kg: revisa las alertas de Pedi";
      // Claves de PEDI_MEDS que son id exacto del catálogo del Recetario (el resto va por alias RX_ALIAS o libre)
      const RA_CAT_DIRECTO = ["ibuprofeno", "azitromicina", "cefalexina", "cefixima", "clindamicina", "metronidazol", "prednisolona", "ondansetron", "cetirizina", "ceftriaxona", "doxiciclina", "tramadol"];
      function raRecetarioEnabled(st, ctx) {
        if (!st || !Array.isArray(st.items) || st.items.length === 0) return false;
        const c = ctx || getRxCtx();
        return st.items.every((i) => !!PEDI_MEDS[i.key] && !PEDI_MEDS[i.key].custom && Number(i.dias) > 0 && !!formatRxItem(i, c).line);
      }
      function raRefreshBtn() { const b = $("btn-receta-recetario"); if (b) b.disabled = !raRecetarioEnabled({ items: rxState.items }, getRxCtx()); }
      function raAlergiaClases(txt, bl) {
        const out = [];
        const add = (c) => { if (out.indexOf(c) < 0) out.push(c); };
        if (bl) { add("betalactamico_penicilina"); add("betalactamico_cefalosporina"); }
        const t = String(txt || "").normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();
        if (/penicilin|amoxicilin|ampicilin/.test(t)) add("betalactamico_penicilina");
        if (/cefalospor|cefalexin|ceftriax|cefuroxim|cefixim/.test(t)) add("betalactamico_cefalosporina");
        if (/sulfa|sulfonamid|trimetoprim/.test(t)) add("sulfonamida");
        if (/\\baines?\\b|antiinflamatorio|ibuprofen|naproxen|diclofen|ketorolac/.test(t)) add("aine");
        if (/salicil|aspirin/.test(t)) add("salicilato");
        if (/metamizol|dipirona|pirazolon/.test(t)) add("pirazolona");
        if (/opioid|morfin|tramadol|codein/.test(t)) add("opioide");
        if (/macrolid|azitromicin|claritromicin|eritromicin/.test(t)) add("macrolido");
        if (/quinolon|ciprofloxacin|levofloxacin|moxifloxacin/.test(t)) add("fluoroquinolona");
        if (/tetraciclin|doxiciclin/.test(t)) add("tetraciclina");
        return out;
      }
      /* src opcional (para pruebas puras): { ficha, items, diag, indic, ctx, proto }. Devuelve null si no hay nada que enviar. */
      function raBuildBorrador(src) {
        const s = src || {};
        const ctx = s.ctx || getRxCtx();
        const st = { items: s.items || rxState.items };
        if (!raRecetarioEnabled(st, ctx)) return null;
        const px = s.ficha !== undefined ? s.ficha : getActiveFicha();
        const pos = (v) => { const n = Number(v); return Number.isFinite(n) && n > 0 ? n : null; };
        const fin0 = (v) => { const n = Number(v); return Number.isFinite(n) && n >= 0 ? n : 0; };
        const bl = !!((px && px.alergiaBL) || ctx.alergiaBL);
        const items = st.items.map((it) => {
          const r = computePediDose(ctx.peso, it.key, ctx.ageMonths, {});
          const fx = formatRxItem(it, ctx);
          const m = r.m, txt = !!r.textOnly;
          const gotas = !txt && r.gotas ? " (" + r.gotas + " gotas)" : "";
          return {
            origenKey: it.key, catId: RA_CAT_DIRECTO.indexOf(it.key) >= 0 ? it.key : "", gen: m.gen, pres: m.pres, via: txt ? "" : "oral",
            dosis: txt ? r.line : round1(r.ml).toFixed(1) + " mL" + gotas + " [" + Math.round(r.doseMg) + " mg]",
            mgToma: txt ? 0 : fin0(Math.round(r.doseMg)), freqH: txt ? 0 : fin0(r.freq), dias: fin0(it.dias),
            cant: txt ? 0 : fin0(Math.ceil(r.ml * (24 / r.freq) * Number(it.dias || 1))), unidad: txt ? "" : "mL",
            ind: String(it.nota || ""), sig: fx.line + " " + fx.total,
            grupoOrigen: m.controlado ? String(m.controlado).replace(/^Grupo\\s+/, "") : ""
          };
        });
        let rnd = "";
        try { const a = new Uint8Array(8); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36); }
        const now = Date.now();
        const am = Number.isFinite(ctx.ageMonths) && ctx.ageMonths >= 0 ? ctx.ageMonths : null;
        return {
          formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,
          creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
          origen: { app: "pedi", nombre: "Pedi Assist", version: APP_META.version, protocolo: s.proto || activeProto },
          paciente: {
            nombre: px ? String(px.nombre || "") : "",
            edad: am !== null ? pos(round1(am / 12)) : null, edadMeses: am !== null ? pos(Math.round(am)) : null,
            sexo: px && (px.sexo === "F" || px.sexo === "M") ? px.sexo : "",
            pesoKg: pos(ctx.peso), tallaCm: px ? pos(px.talla) : null, tfg: null,
            embarazo: false, lactancia: false, hepatopatia: false,
            alergias: { clases: raAlergiaClases(px ? px.alergias : "", bl), texto: px ? String(px.alergias || "") : "" }
          },
          diagnostico: { texto: String(s.diag !== undefined ? s.diag : rxState.diag || ""), cie10: "" },
          signos: { ta: "", fc: "", temp: "" },
          items: items, indicaciones: String(s.indic !== undefined ? s.indic : rxState.indic || ""),
          alertasOrigen: validateReceta(st.items, ctx).concat([RA_AVISO_MGKG])
        };
      }
      function raSendToRecetario() {
        const b = raBuildBorrador();
        if (!b) { showToast("No hay una receta lista para enviar al Recetario."); return; }
        const P = b.paciente, li = (k, v) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(v) + "</li>";
        const edadTxt = P.edadMeses ? (P.edadMeses < 24 ? P.edadMeses + " meses" : (P.edad ? P.edad + " años" : "--")) : "--";
        let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. No usa IA. No viaja folio, fecha de nacimiento, CURP, teléfono, correo ni la nota clínica.</p>';
        h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
          li("Nombre", P.nombre || "(sin ficha: lo eliges en el Recetario)") + li("Edad", edadTxt) + li("Sexo", P.sexo || "--") +
          li("Peso", P.pesoKg ? P.pesoKg + " kg" : "--") + li("Talla", P.tallaCm ? P.tallaCm + " cm" : "--") +
          li("Alergias", (P.alergias.texto || (P.alergias.clases.length ? "" : "Sin referir")) + (P.alergias.clases.length ? " [" + P.alergias.clases.join(", ") + "]" : "")) + "</ul>";
        h += '<div class="mini-label">Diagnóstico</div><p class="cfg-help">' + escapeHtml(b.diagnostico.texto || "--") + "</p>";
        h += '<div class="mini-label">Medicamentos (' + b.items.length + ')</div><ul class="ai-prev-list">' +
          b.items.map((i) => "<li><strong>" + escapeHtml(i.gen) + "</strong> — " + escapeHtml(i.pres) + "<br>" + escapeHtml(i.sig) + (i.grupoOrigen ? "<br>Controlado: Grupo " + escapeHtml(i.grupoOrigen) : "") + "</li>").join("") + "</ul>";
        h += '<div class="mini-label">Alertas de Pedi</div>' + b.alertasOrigen.map((w) => '<div class="alert ' + (w.startsWith("⛔") ? "danger" : "warn") + '">' + escapeHtml(w) + "</div>").join("");
        $("receta-envio-body").innerHTML = h;
        const m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio");
        const done = () => { m.classList.remove("open"); send.onclick = null; cancel.onclick = null; x.onclick = null; };
        send.onclick = () => {
          let habia = false;
          try { habia = sessionStorage.getItem(RA_INBOX_KEY) !== null; sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(b)); }
          catch (_) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
          done();
          if (habia) showToast("Se reemplazó el borrador pendiente.");
          location.href = "../receta/#importar";
        };
        cancel.onclick = done; x.onclick = done;
        m.classList.add("open");
      }
      $("btn-receta-recetario").addEventListener("click", raSendToRecetario);

      $("btn-receta-save").addEventListener("click", () => { const t = buildRecetaText();''')

# ---- pruebas
rep('''        ];
        let ok = 0; const fails = [];''',
'''          ,
          ["v1.8: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, tel, correo ni nota), edadMeses y pesoKg de la receta, alergia BL y aviso mg/kg", () => {
            const fi = { id: "px_t", nombre: "Niño Prueba", fnac: "2023-03-04", edad: 3, euni: "a", sexo: "M", folio: "EXP-88123", peso: 14, talla: 95, dx: "OMA", alergias: "penicilina y AINEs", alergiaBL: true, curp: "XXXX230304HGTRRR00", tel: "4451234567", correo: "a@b.mx", nota: "texto de nota", tutor: "Tutor Ficticio" };
            const ctx = { peso: 14, edadVal: 3, euni: "a", ageMonths: 36, alergiaBL: true, penRec: false };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "amoxiclav_oma", dias: 7, nota: "" }, { key: "paracetamol_jar", dias: 3, nota: "" }], diag: "Otitis media aguda", indic: "x", ctx: ctx, proto: "oma" });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|2023-03-04|XXXX230304|4451234567|a@b\\.mx|texto de nota|Tutor Ficticio|"folio"|"fnac"|"curp"|"tel"|"correo"|"nota"|"tutor"/.test(s) &&
              b.paciente.edadMeses === 36 && b.paciente.edad === 3 && b.paciente.pesoKg === 14 && b.paciente.tallaCm === 95 && b.paciente.sexo === "M" &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("aine") >= 0 &&
              b.alertasOrigen.indexOf("El Recetario no valida mg/kg: revisa las alertas de Pedi") >= 0 && b.alertasOrigen.some((w) => w.indexOf("ALERGIA") >= 0) &&
              b.formato === "ra-receta-borrador" && b.version === "1.0.0" && b.origen.app === "pedi" && b.origen.version === APP_META.version && b.origen.protocolo === "oma" &&
              Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.8: items del borrador iguales a lo impreso (sig, mg por toma ya calculados, mL totales, controlado), catId solo del catálogo y botón apagado si no hay receta", () => {
            const its = [{ key: "paracetamol_gotas", dias: 5, nota: "" }, { key: "ibuprofeno", dias: 3, nota: "con alimentos" }, { key: "vso", dias: 5, nota: "" }, { key: "tramadol", dias: 2, nota: "" }];
            const ctx = { peso: 14, edadVal: 3, euni: "a", ageMonths: 36, alergiaBL: false, penRec: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx });
            if (!b || b.items.length !== 4) return false;
            const iguales = its.every((it, i) => {
              const fx = formatRxItem(it, ctx), r = computePediDose(ctx.peso, it.key, ctx.ageMonths, {}), x = b.items[i];
              return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.ind === it.nota && x.dias === it.dias &&
                x.mgToma === (r.textOnly ? 0 : Math.round(r.doseMg)) && x.cant === (r.textOnly ? 0 : Math.ceil(r.ml * (24 / r.freq) * it.dias)) &&
                x.grupoOrigen === (r.m.controlado ? "II" : "");
            });
            return iguales && b.items[0].catId === "" && b.items[1].catId === "ibuprofeno" && b.items[2].catId === "" && b.items[3].catId === "tramadol" &&
              b.items[0].mgToma === 210 && b.items[1].mgToma === 140 && b.paciente.nombre === "" && b.paciente.pesoKg === 14 &&
              b.alertasOrigen.some((w) => w.startsWith("⛔")) && /^Administrar /.test(b.items[0].sig) &&
              raBuildBorrador({ ficha: null, items: [], ctx: ctx }) === null && raBuildBorrador({ ficha: null, items: [{ key: "custom", dias: 3, nota: "" }], ctx: ctx }) === null &&
              raRecetarioEnabled({ items: its }, ctx) === true && raRecetarioEnabled({ items: [] }, ctx) === false && raRecetarioEnabled({ items: [{ key: "no_existe", dias: 3 }] }, ctx) === false;
          }]
        ];
        let ok = 0; const fails = [];''')

# ---- sw.js
s = Doc("apps/pedi/sw.js")
s.rep('Pedi Assist v1.7 (Núcleo', 'Pedi Assist v1.8 (Núcleo')
s.rep('"pedi-assist-v1.7"', '"pedi-assist-v1.8"')

for x in docs:
    x.save()
print("OK: Pedi v1.8 aplicado")
