#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GyO Assist v1.8: «Emitir en Recetario» (borrador ra-receta-borrador 1.0.0 por sessionStorage).
Aplica en memoria y escribe solo si todos los conteos coinciden.
Uso: patch_gyo_v1.8.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        self.crlf = "\r\n" in self.t
        self.t = self.t.replace("\r\n", "\n")
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace("\n", "\r\n") if self.crlf else self.t)


d = Doc("apps/gyo/index.html")
rep = d.rep
s = Doc("apps/gyo/sw.js")

# ---- versión y contadores
rep('GyO Assist v1.7 · Tema "Base44"', 'GyO Assist v1.8 · Tema "Base44"')
rep('GyO · v1.7</span>', 'GyO · v1.8</span>')
rep('<strong>GyO Assist v1.7</strong>', '<strong>GyO Assist v1.8</strong>')
rep('Ajustes · GyO Assist v1.7', 'Ajustes · GyO Assist v1.8')
rep('(50 pruebas)', '(52 pruebas)')
rep('Ejecutar pruebas (50)', 'Ejecutar pruebas (52)')
rep('version: "1.7", prefix', 'version: "1.8", prefix')
rep('RESPALDO AES-GCM & 50 PRUEBAS', 'RESPALDO AES-GCM & 52 PRUEBAS')
rep('// 50 Pruebas Determinísticas', '// 52 Pruebas Determinísticas')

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

# ---- estado del botón en renderReceta
rep('''      function renderReceta() {
        const ctx = getRxCtx();
        const box = $("rx-receta-items");
''', '''      function renderReceta() {
        const ctx = getRxCtx();
        const box = $("rx-receta-items");
        $("btn-receta-recetario").disabled = !raRecetarioEnabled(rxState);
''')

# ---- funciones nuevas
rep('''      /* =======================================================
         AJUSTES: MÓDULOS, PUENTE, RESPALDO AES-GCM & 52 PRUEBAS''',
r'''      /* =======================================================
         v1.8 · EMITIR EN RECETARIO (ra-receta-borrador 1.0.0)
         El borrador viaja solo por sessionStorage (10 min). No toca localStorage ni la IA.
      ======================================================= */
      const RA_INBOX_KEY = "ra_v1_receta_inbox";
      const RA_INBOX_TTL = 10 * 60 * 1000;
      // Estos 4 llevan catId vacío: el Recetario los resuelve por RX_ALIAS (gyo:<clave>).
      const RA_GYO_ALIAS = ["hierro", "aas", "alfametildopa", "clotrimazol_ov"];
      function raRecetarioEnabled(st) { return !!st && !st.blocked && Array.isArray(st.items) && st.items.length > 0 && st.items.every((i) => !!GYO_DRUGS[i.key]); }
      function raAlergiaClases(txt, bl) {
        const out = [];
        const add = (c) => { if (out.indexOf(c) < 0) out.push(c); };
        if (bl) { add("betalactamico_penicilina"); add("betalactamico_cefalosporina"); }
        const t = String(txt || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
        if (/penicilin|amoxicilin|ampicilin/.test(t)) add("betalactamico_penicilina");
        if (/cefalospor|cefalexin|ceftriax|cefuroxim/.test(t)) add("betalactamico_cefalosporina");
        if (/sulfa|sulfonamid|trimetoprim/.test(t)) add("sulfonamida");
        if (/\baines?\b|antiinflamatorio|ibuprofen|naproxen|diclofen|ketorolac/.test(t)) add("aine");
        if (/salicil|aspirin/.test(t)) add("salicilato");
        if (/metamizol|dipirona|pirazolon/.test(t)) add("pirazolona");
        if (/opioid|morfin|tramadol|codein/.test(t)) add("opioide");
        if (/macrolid|azitromicin|claritromicin|eritromicin/.test(t)) add("macrolido");
        if (/quinolon|ciprofloxacin|levofloxacin|moxifloxacin/.test(t)) add("fluoroquinolona");
        if (/tetraciclin|doxiciclin/.test(t)) add("tetraciclina");
        return out;
      }
      /* src opcional (para pruebas puras): { ficha, items, diag, indic, ctx, proto, blocked }. Devuelve null si no hay nada que enviar. */
      function raBuildBorrador(src) {
        const s = src || {};
        const st = { items: s.items || rxState.items, blocked: s.blocked !== undefined ? s.blocked : rxState.blocked };
        if (!raRecetarioEnabled(st)) return null;
        const px = s.ficha !== undefined ? s.ficha : getActiveFicha();
        const ctx = s.ctx || getRxCtx();
        const pos = (v) => { const n = Number(v); return Number.isFinite(n) && n > 0 ? n : null; };
        const fin0 = (v) => { const n = Number(v); return Number.isFinite(n) && n >= 0 ? n : 0; };
        const estado = px && px.estado ? px.estado : ctx.estado;
        const bl = !!((px && px.alergiaBL) || ctx.alergiaBL);
        const items = st.items.map((it) => {
          const d = GYO_DRUGS[it.key];
          const fx = formatRxItem(it);
          const cant = Number(it.cant || 1);
          const tpd = 24 / Number(it.freq || 8);
          const tot = Math.ceil(cant * tpd * Number(it.dias || 1));
          const uni = cant === 1 ? d.uni : d.uni + "s";
          return {
            origenKey: it.key, catId: RA_GYO_ALIAS.indexOf(it.key) >= 0 ? "" : it.key, gen: d.gen, pres: d.pres, via: d.via,
            dosis: cant + " " + uni + (d.mg ? " (" + (d.mg * cant) + " mg)" : ""),
            mgToma: d.mg ? fin0(d.mg * cant) : 0, freqH: fin0(it.freq), dias: fin0(it.dias), cant: fin0(tot),
            unidad: tot === 1 ? d.uni : d.uni + "s", ind: String(it.nota || ""), sig: fx.line + " " + fx.total,
            grupoOrigen: d.controlado ? String(d.controlado).replace(/^Grupo\s+/, "") : ""
          };
        });
        let rnd = "";
        try { const a = new Uint8Array(8); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36); }
        const now = Date.now();
        return {
          formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,
          creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
          origen: { app: "gyo", nombre: "GyO Assist", version: APP_META.version, protocolo: s.proto || activeProto },
          paciente: {
            nombre: px ? String(px.nombre || "") : "",
            edad: px ? pos(px.edad) : null, edadMeses: null,
            sexo: "F",
            pesoKg: pos(px ? px.peso : ctx.peso) || pos(ctx.peso), tallaCm: px ? pos(px.talla) : null, tfg: pos(ctx.tfg),
            embarazo: estado === "emb", lactancia: estado === "lact", hepatopatia: !!((px && px.hepato) || ctx.hepato),
            alergias: { clases: raAlergiaClases(px ? px.alergias : "", bl), texto: px ? String(px.alergias || "") : "" }
          },
          diagnostico: { texto: String(s.diag !== undefined ? s.diag : rxState.diag || ""), cie10: "" },
          signos: { ta: "", fc: "", temp: "" },
          items: items, indicaciones: String(s.indic !== undefined ? s.indic : rxState.indic || ""),
          alertasOrigen: validateReceta(st.items, ctx)
        };
      }
      function raSendToRecetario() {
        const b = raBuildBorrador();
        if (!b) { showToast("No hay una receta lista para enviar al Recetario."); return; }
        const P = b.paciente, li = (k, v) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(v) + "</li>";
        const sino = (v) => (v ? "Sí" : "No");
        let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. No usa IA. No viaja folio, fecha de nacimiento, CURP, teléfono, correo, creatinina ni la nota clínica.</p>';
        h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
          li("Nombre", P.nombre || "(sin ficha: lo eliges en el Recetario)") + li("Edad", P.edad ? P.edad + " años" : "--") + li("Sexo", P.sexo || "--") +
          li("Peso", P.pesoKg ? P.pesoKg + " kg" : "--") + li("Talla", P.tallaCm ? P.tallaCm + " cm" : "--") + li("TFG", P.tfg ? P.tfg + " mL/min" : "--") +
          li("Embarazo", sino(P.embarazo)) + li("Lactancia", sino(P.lactancia)) + li("Hepatopatía", sino(P.hepatopatia)) +
          li("Alergias", (P.alergias.texto || (P.alergias.clases.length ? "" : "Sin referir")) + (P.alergias.clases.length ? " [" + P.alergias.clases.join(", ") + "]" : "")) + "</ul>";
        h += '<div class="mini-label">Diagnóstico</div><p class="cfg-help">' + escapeHtml(b.diagnostico.texto || "--") + "</p>";
        h += '<div class="mini-label">Medicamentos (' + b.items.length + ')</div><ul class="ai-prev-list">' +
          b.items.map((i) => "<li><strong>" + escapeHtml(i.gen) + "</strong> — " + escapeHtml(i.pres) + "<br>" + escapeHtml(i.sig) + (i.grupoOrigen ? "<br>Controlado: Grupo " + escapeHtml(i.grupoOrigen) : "") + "</li>").join("") + "</ul>";
        if (b.alertasOrigen.length) h += '<div class="mini-label">Alertas de GyO</div>' + b.alertasOrigen.map((w) => '<div class="alert ' + (w.startsWith("⛔") ? "danger" : "warn") + '">' + escapeHtml(w) + "</div>").join("");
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

      /* =======================================================
         AJUSTES: MÓDULOS, PUENTE, RESPALDO AES-GCM & 52 PRUEBAS''')

# ---- pruebas
rep('''          }]
        ];
        let ok = 0; const fails = [];''', r'''          }],
          ["v1.8: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, cr, fum ni nota), embarazo/lactancia desde la ficha y alergia BL = penicilinas y cefalosporinas", () => {
            const fi = { id: "px_t", nombre: "Paciente Prueba", fnac: "1995-03-04", edad: 28, folio: "EXP-88123", estado: "lact", sdg: 38, fum: "2026-01-01", peso: 70, talla: 160, dx: "Puerperio", cr: 1.3, alergias: "sulfas y AINEs", alergiaBL: true, hepato: false, curp: "XXXX950304MGTRRR00", nota: "texto de nota" };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "amoxicilina", cant: 1, freq: 12, dias: 10, nota: "" }], diag: "Puerperio", indic: "", ctx: { estado: "emb", tfg: 90, peso: 70, alergiaBL: true, hepato: false }, proto: "puerperio", blocked: false });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            const bE = raBuildBorrador({ ficha: null, items: [{ key: "paracetamol", cant: 1, freq: 8, dias: 3, nota: "" }], ctx: { estado: "emb", tfg: NaN, peso: 60, alergiaBL: false, hepato: false }, blocked: false });
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|1995-03-04|XXXX950304|texto de nota|2026-01-01|"folio"|"fnac"|"curp"|"cr"|"nota"|"fum"|"sdg"/.test(s) &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 &&
              b.paciente.lactancia === true && b.paciente.embarazo === false && bE.paciente.embarazo === true && bE.paciente.nombre === "" &&
              b.formato === "ra-receta-borrador" && b.version === "1.0.0" &&
              b.origen.app === "gyo" && b.origen.version === APP_META.version && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.8: items del borrador iguales a lo impreso (sig, dosis, surtir, grupo), catId vacío en alias y botón deshabilitado si vacía o con clave desconocida", () => {
            const its = [{ key: "paracetamol", cant: 2, freq: 8, dias: 5, nota: "con agua" }, { key: "tramadol", cant: 1, freq: 12, dias: 3, nota: "" }, { key: "hierro", cant: 1, freq: 24, dias: 30, nota: "" }, { key: "clotrimazol_ov", cant: 1, freq: 24, dias: 7, nota: "" }];
            const ctx = { estado: "no", tfg: NaN, peso: 70, alergiaBL: false, hepato: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: false });
            if (!b || b.items.length !== 4) return false;
            const iguales = its.every((it, i) => {
              const fx = formatRxItem(it), x = b.items[i], d = GYO_DRUGS[it.key];
              return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.ind === it.nota && x.freqH === it.freq && x.dias === it.dias &&
                x.cant === Math.ceil(it.cant * (24 / it.freq) * it.dias) && x.mgToma === (d.mg ? d.mg * it.cant : 0) && x.grupoOrigen === (d.controlado ? "II" : "");
            });
            return iguales && b.items[0].catId === "paracetamol" && b.items[2].catId === "" && b.items[3].catId === "" && b.items[0].dosis === "2 tabletas (1000 mg)" &&
              b.paciente.tfg === null && b.paciente.embarazo === false && b.paciente.lactancia === false &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raBuildBorrador({ ficha: null, items: [], ctx: ctx, blocked: false }) === null &&
              raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: [{ key: "xx" }], blocked: false }) === false && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }]
        ];
        let ok = 0; const fails = [];''')

d.save()

s.rep('GyO Assist v1.7', 'GyO Assist v1.8')
s.rep('"gyo-assist-v1.7"', '"gyo-assist-v1.8"')
s.save()
print("OK")
