#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ORL Assist v1.4: «Emitir en Recetario» (borrador ra-receta-borrador 1.0.0 por sessionStorage).
Réplica de Cx v1.9 adaptada a ORL_DRUGS. Aplica en memoria y escribe solo si todos los conteos coinciden.
Uso: patch_orl_v1.4.py <repo residentassist>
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


d = Doc("apps/orl/index.html")
s = Doc("apps/orl/sw.js")
rep = d.rep

# ---- versión y contadores
rep('ORL Assist v1.3 · Tema "Base44"', 'ORL Assist v1.4 · Tema "Base44"')
rep('ORL · v1.3</span>', 'ORL · v1.4</span>')
rep('<strong>ORL Assist v1.3</strong>', '<strong>ORL Assist v1.4</strong>')
rep('Ajustes · ORL Assist v1.3', 'Ajustes · ORL Assist v1.4')
rep('(68 pruebas)', '(70 pruebas)')
rep('Ejecutar pruebas (68)', 'Ejecutar pruebas (70)')
rep('version: "1.3", prefix', 'version: "1.4", prefix')
rep('RESPALDO CIFRADO AES-GCM & 68 PRUEBAS', 'RESPALDO CIFRADO AES-GCM & 70 PRUEBAS')
rep('// 68 Pruebas Determinísticas Reales', '// 70 Pruebas Determinísticas Reales')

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
'''  <!-- MODAL v1.4: LO QUE VA AL RECETARIO (sessionStorage, 10 min; no usa IA) -->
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
rep('''      $("btn-receta-save").addEventListener("click",''',
r'''      /* =======================================================
         v1.4 · EMITIR EN RECETARIO (ra-receta-borrador 1.0.0)
         El borrador viaja solo por sessionStorage (10 min). No toca localStorage ni la IA.
      ======================================================= */
      const RA_INBOX_KEY = "ra_v1_receta_inbox";
      const RA_INBOX_TTL = 10 * 60 * 1000;
      /* Claves de ORL_DRUGS con id idéntico en el catálogo del Recetario. Las demás (alias de RX_ALIAS o ciprodex) van con catId vacío. */
      const RA_CAT_DIRECTO = ["paracetamol", "ibuprofeno", "amoxicilina", "amoxiclav", "cefuroxima", "cefalexina", "clindamicina", "azitromicina", "doxiciclina", "prednisona", "valaciclovir"];
      function raRecetarioEnabled(st) { return !!st && !st.blocked && Array.isArray(st.items) && st.items.length > 0 && st.items.every((i) => !!ORL_DRUGS[i.key]); }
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
        const emb = px ? px.embarazo : (ctx.embarazo ? "embarazo" : "no");
        const bl = !!((px && px.alergiaBL) || ctx.alergiaBL);
        const items = st.items.map((it) => {
          const d = ORL_DRUGS[it.key];
          const fx = formatRxItem(it);
          const cant = Number(it.cant || 1);
          const tpd = 24 / Number(it.freq || 8);
          const tot = Math.ceil(cant * tpd * Number(it.dias || 1));
          const uniPl = d.uniPl || d.uni + "s";
          return {
            origenKey: it.key, catId: RA_CAT_DIRECTO.indexOf(it.key) >= 0 ? it.key : "", gen: d.gen, pres: d.pres, via: d.via,
            dosis: cant + " " + (cant === 1 ? d.uni : uniPl) + (d.mg ? " (" + (d.mg * cant) + " mg)" : ""),
            mgToma: d.mg ? fin0(d.mg * cant) : 0, freqH: fin0(it.freq), dias: fin0(it.dias), cant: fin0(tot),
            unidad: tot === 1 ? d.uni : uniPl, ind: String(it.nota || ""), sig: fx.line + " " + fx.total,
            grupoOrigen: d.controlado ? String(d.controlado).replace(/^Grupo\s+/, "") : ""
          };
        });
        let rnd = "";
        try { const a = new Uint8Array(8); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36); }
        const now = Date.now();
        return {
          formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,
          creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
          origen: { app: "orl", nombre: "ORL Assist", version: APP_META.version, protocolo: s.proto || activeProto },
          paciente: {
            nombre: px ? String(px.nombre || "") : "",
            edad: pos(px ? px.edad : ctx.edad) || pos(ctx.edad), edadMeses: null,
            sexo: px && (px.sexo === "F" || px.sexo === "M") ? px.sexo : "",
            pesoKg: pos(px ? px.peso : ctx.peso) || pos(ctx.peso), tallaCm: px ? pos(px.talla) : null, tfg: pos(ctx.tfg),
            embarazo: emb === "embarazo", lactancia: emb === "lactancia", hepatopatia: !!((px && px.hepato) || ctx.hepato),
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
        if (b.alertasOrigen.length) h += '<div class="mini-label">Alertas de ORL</div>' + b.alertasOrigen.map((w) => '<div class="alert ' + (w.startsWith("⛔") ? "danger" : "warn") + '">' + escapeHtml(w) + "</div>").join("");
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

      $("btn-receta-save").addEventListener("click",''')

# ---- pruebas
rep('''          }]
        ];
        let ok = 0; const fails = [];''', r'''          }],
          ["v1.4: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, cr ni nota) y alergia BL = penicilinas y cefalosporinas", () => {
            const fi = { id: "px_t", nombre: "Paciente Prueba", fnac: "1990-03-04", edad: 34, sexo: "F", folio: "EXP-88123", peso: 70, talla: 165, dx: "Faringoamigdalitis", cr: 1.3, embarazo: "lactancia", alergias: "sulfas y AINEs", alergiaBL: true, hepato: false, curp: "XXXX900304MGTRRR00", nota: "texto de nota" };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "clindamicina", cant: 1, freq: 8, dias: 7, nota: "" }], diag: "Faringoamigdalitis", indic: "", ctx: { tfg: 90, edad: 34, peso: 70, alergiaBL: true, embarazo: true, hepato: false }, proto: "faringo", blocked: false });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|1990-03-04|XXXX900304|texto de nota|"folio"|"fnac"|"curp"|"cr"|"nota"/.test(s) &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 &&
              b.paciente.lactancia === true && b.paciente.embarazo === false && b.formato === "ra-receta-borrador" && b.version === "1.0.0" &&
              b.origen.app === "orl" && b.origen.version === APP_META.version && b.origen.protocolo === "faringo" && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.4: items del borrador iguales a lo impreso (sig, dosis, surtir), catId solo si la clave existe en el catálogo (alias y ciprodex vacío) y botón deshabilitado si está bloqueada o vacía", () => {
            const its = [{ key: "paracetamol", cant: 2, freq: 8, dias: 5, nota: "con agua" }, { key: "paracetamol_ped", cant: 7.5, freq: 6, dias: 3, nota: "" }, { key: "ciprodex", cant: 4, freq: 12, dias: 7, nota: "" }, { key: "penicilina_benz", cant: 1, freq: 24, dias: 1, nota: "" }];
            const ctx = { tfg: NaN, edad: 30, peso: 70, alergiaBL: false, embarazo: false, hepato: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: false });
            if (!b || b.items.length !== 4) return false;
            const iguales = its.every((it, i) => {
              const fx = formatRxItem(it), x = b.items[i], d = ORL_DRUGS[it.key];
              return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.ind === it.nota && x.freqH === it.freq && x.dias === it.dias &&
                x.cant === Math.ceil(it.cant * (24 / it.freq) * it.dias) && x.mgToma === (d.mg ? d.mg * it.cant : 0) && x.grupoOrigen === "";
            });
            return iguales && b.items[0].dosis === "2 tabletas (1000 mg)" && b.items[0].catId === "paracetamol" && b.items[1].catId === "" && b.items[1].dosis === "7.5 mL" && b.items[2].catId === "" && b.items[3].catId === "" &&
              b.paciente.tfg === null && b.paciente.nombre === "" &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raBuildBorrador({ ficha: null, items: [], ctx: ctx, blocked: false }) === null &&
              raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: its, blocked: true }) === false && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }]
        ];
        let ok = 0; const fails = [];''')

# ---- sw.js
s.rep('ORL Assist v1.3', 'ORL Assist v1.4')
s.rep('"orl-assist-v1.3"', '"orl-assist-v1.4"')

d.save()
s.save()
print("OK")
