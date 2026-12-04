#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Oftalmo Assist v1.4: «Emitir en Recetario» (borrador ra-receta-borrador 1.0.0 por sessionStorage).
Adaptado de MG v1.5.6 / Cx v1.9 a OFT_DRUGS. En Oftalmo la dosis es texto: se transporta lo impreso en sig
y mgToma/freqH/dias/cant van en 0 (el Recetario los marca «Por completar»). Aplica en memoria; escribe solo si todo pasa.
Uso: patch_oftalmo_v1.4.py <repo residentassist>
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


d = Doc("apps/oftalmo/index.html")
rep = d.rep

# ---- versión y contadores
rep('Oftalmo Assist v1.3 · Tema "Base44"', 'Oftalmo Assist v1.4 · Tema "Base44"')
rep('<span class="spec-pill">v1.3</span>', '<span class="spec-pill">v1.4</span>')
rep('<strong>Oftalmo Assist v1.3</strong>', '<strong>Oftalmo Assist v1.4</strong>')
rep('Ajustes · Oftalmo Assist v1.3', 'Ajustes · Oftalmo Assist v1.4')
rep('(66 pruebas)', '(68 pruebas)')
rep('Ejecutar pruebas (66)', 'Ejecutar pruebas (68)')
rep('RESPALDO CIFRADO AES-GCM & 66 PRUEBAS', 'RESPALDO CIFRADO AES-GCM & 68 PRUEBAS')
rep('// Autodiagnóstico determinístico (66 pruebas reales)', '// Autodiagnóstico determinístico (68 pruebas reales)')
rep('specialty: "oftalmologia", version: "1.3"', 'specialty: "oftalmologia", version: "1.4"')

rep('["Versión 1.3 y contador de pruebas coherente', '["Versión 1.4 y contador de pruebas coherente')
rep('APP_META.version === "1.3" && APP_META.id', 'APP_META.version === "1.4" && APP_META.id')
rep('$("cfg-title").textContent.indexOf("v1.3") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.3")', '$("cfg-title").textContent.indexOf("v1.4") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.4")')

# ---- botón
rep('''            <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-save"><svg class="ic gold"><use href="#i-save"/></svg>Guardar en historial</button>
''', '''            <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-recetario"><svg class="ic gold"><use href="#i-shield"/></svg>Emitir en Recetario</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-save"><svg class="ic gold"><use href="#i-save"/></svg>Guardar en historial</button>
''')

# ---- modal
rep('''  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA (anonimizado estricto RACore 1.1; cero alert/confirm nativo) -->
''', '''  <!-- MODAL v1.4: LO QUE VA AL RECETARIO (sessionStorage, 10 min; no usa IA) -->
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

  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA (anonimizado estricto RACore 1.1; cero alert/confirm nativo) -->
''')

# ---- habilitar/deshabilitar botón
rep('''        $("rx-receta-output").textContent = rxState.items.length ? buildRecetaText() : "";
        const m = readMedico();''', '''        $("rx-receta-output").textContent = rxState.items.length ? buildRecetaText() : "";
        $("btn-receta-recetario").disabled = !raRecetarioEnabled(rxState);
        const m = readMedico();''')

# ---- lógica
rep('''      $("btn-receta-save").addEventListener("click", () => { const t = buildRecetaText();''', r'''      /* =======================================================
         v1.4 · EMITIR EN RECETARIO (ra-receta-borrador 1.0.0)
         El borrador viaja solo por sessionStorage (10 min). No toca localStorage ni la IA.
         En Oftalmo la dosis es texto (gotas, aplicaciones): se transporta lo impreso en sig;
         mgToma/freqH/dias/cant van en 0 y el Recetario los marca «Por completar».
      ======================================================= */
      const RA_INBOX_KEY = "ra_v1_receta_inbox";
      const RA_INBOX_TTL = 10 * 60 * 1000;
      /* catId solo para fármacos con id en el catálogo del Recetario; los demás van vacíos (alias o libres) */
      const RA_CATID = { olopatadina: 1, paracetamol: 1, brimonidina: 1, pilocarpina: 1, prednisona: 1, ondansetron: 1, acetazolamida: 1 };
      function raRecetarioEnabled(st) { return !!st && !st.blocked && Array.isArray(st.items) && st.items.length > 0 && st.items.every((i) => !!OFT_DRUGS[i.key]); }
      function raAlergiaClases(txt, bl, sulfa) {
        const out = [];
        const add = (c) => { if (out.indexOf(c) < 0) out.push(c); };
        if (bl) { add("betalactamico_penicilina"); add("betalactamico_cefalosporina"); }
        if (sulfa) add("sulfonamida");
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
      /* src opcional (para pruebas puras): { ficha, items, diag, indic, ctx, proto }. Devuelve null si no hay nada que enviar. */
      function raBuildBorrador(src) {
        const s = src || {};
        const st = { items: s.items || rxState.items, blocked: s.blocked !== undefined ? s.blocked : false };
        if (!raRecetarioEnabled(st)) return null;
        const px = s.ficha !== undefined ? s.ficha : getActiveFicha();
        const ctx = s.ctx || getRxCtx();
        const pos = (v) => { const n = Number(v); return Number.isFinite(n) && n > 0 ? n : null; };
        const emb = px ? px.embarazo : (ctx.embarazo ? "embarazo" : "no");
        const bl = !!(px && px.alergiaBL);
        const sulfa = !!((px && px.alergiaSulfa) || ctx.sulfa);
        const items = st.items.map((it) => {
          const d = OFT_DRUGS[it.key];
          return {
            origenKey: it.key, catId: RA_CATID[it.key] ? it.key : "", gen: d.gen, pres: d.pres, via: "",
            dosis: d.dosis,
            mgToma: 0, freqH: 0, dias: 0, cant: 0,
            unidad: "", ind: String(it.nota || ""), sig: d.dosis + ". Máximo: " + d.max + ".",
            grupoOrigen: ""
          };
        });
        let rnd = "";
        try { const a = new Uint8Array(8); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36); }
        const now = Date.now();
        return {
          formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,
          creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
          origen: { app: "oftalmo", nombre: "Oftalmo Assist", version: APP_META.version, protocolo: s.proto || activeProto },
          paciente: {
            nombre: px ? String(px.nombre || "") : "",
            edad: pos(px ? px.edad : ctx.edad) || pos(ctx.edad), edadMeses: null,
            sexo: px && (px.sexo === "F" || px.sexo === "M") ? px.sexo : "",
            pesoKg: pos(px ? px.peso : ctx.peso) || pos(ctx.peso), tallaCm: px ? pos(px.talla) : null, tfg: pos(ctx.tfg),
            embarazo: emb === "embarazo", lactancia: emb === "lactancia", hepatopatia: !!((px && px.hepato) || ctx.hepato),
            alergias: { clases: raAlergiaClases(px ? px.alergias : "", bl, sulfa), texto: px ? String(px.alergias || "") : "" }
          },
          diagnostico: { texto: String(s.diag !== undefined ? s.diag : rxState.diag || ""), cie10: "" },
          signos: { ta: "", fc: "", temp: "" },
          items: items, indicaciones: String(s.indic !== undefined ? s.indic : rxState.indic || ""),
          alertasOrigen: validateDoses(st.items.map((i) => i.key), ctx)
        };
      }
      function raSendToRecetario() {
        const b = raBuildBorrador();
        if (!b) { showToast("No hay una receta lista para enviar al Recetario."); return; }
        const P = b.paciente, li = (k, v) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(v) + "</li>";
        const sino = (v) => (v ? "Sí" : "No");
        let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. No usa IA. No viaja folio, fecha de nacimiento, CURP, teléfono, correo, creatinina ni la nota clínica. Las dosis van como texto: en el Recetario completas lo que falte.</p>';
        h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
          li("Nombre", P.nombre || "(sin ficha: lo eliges en el Recetario)") + li("Edad", P.edad ? P.edad + " años" : "--") + li("Sexo", P.sexo || "--") +
          li("Peso", P.pesoKg ? P.pesoKg + " kg" : "--") + li("Talla", P.tallaCm ? P.tallaCm + " cm" : "--") + li("TFG", P.tfg ? P.tfg + " mL/min" : "--") +
          li("Embarazo", sino(P.embarazo)) + li("Lactancia", sino(P.lactancia)) + li("Hepatopatía", sino(P.hepatopatia)) +
          li("Alergias", (P.alergias.texto || (P.alergias.clases.length ? "" : "Sin referir")) + (P.alergias.clases.length ? " [" + P.alergias.clases.join(", ") + "]" : "")) + "</ul>";
        h += '<div class="mini-label">Diagnóstico</div><p class="cfg-help">' + escapeHtml(b.diagnostico.texto || "--") + "</p>";
        h += '<div class="mini-label">Medicamentos (' + b.items.length + ')</div><ul class="ai-prev-list">' +
          b.items.map((i) => "<li><strong>" + escapeHtml(i.gen) + "</strong> — " + escapeHtml(i.pres) + "<br>" + escapeHtml(i.sig) + "</li>").join("") + "</ul>";
        if (b.alertasOrigen.length) h += '<div class="mini-label">Alertas de Oftalmo</div>' + b.alertasOrigen.map((w) => '<div class="alert ' + (w.indexOf("⛔") === 0 ? "danger" : "warn") + '">' + escapeHtml(w) + "</div>").join("");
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
rep('''          }]
        ];
        let ok = 0; const fails = [];''', r'''          }],
          ["v1.4: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, cr ni nota) y alergias BL y sulfa mapeadas", () => {
            const fi = { id: "px_t", nombre: "Paciente Prueba", fnac: "1990-03-04", edad: 34, sexo: "F", folio: "EXP-88123", peso: 70, talla: 165, dx: "Conjuntivitis", cr: 1.3, embarazo: "lactancia", alergias: "sulfas y AINEs", alergiaBL: true, alergiaSulfa: true, hepato: false, curp: "XXXX900304MGTRRR00", nota: "texto de nota" };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "moxi_oft", nota: "" }], diag: "Conjuntivitis", indic: "", ctx: { tfg: 90, edad: 34, peso: 70, embarazo: true, hepato: false }, proto: "conj_bact" });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|1990-03-04|XXXX900304|texto de nota|"folio"|"fnac"|"curp"|"cr"|"nota"/.test(s) &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 &&
              b.paciente.lactancia === true && b.paciente.embarazo === false && b.formato === "ra-receta-borrador" && b.version === "1.0.0" &&
              b.origen.app === "oftalmo" && b.origen.version === APP_META.version && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.4: items del borrador iguales a lo impreso (sig = dosis + máximo), dosis numéricas en 0, catId solo si existe en el Recetario y botón deshabilitado si está vacía", () => {
            const its = [{ key: "lagrimas", nota: "en ambos ojos" }, { key: "olopatadina", nota: "" }, { key: "paracetamol", nota: "" }, { key: "moxi_oft", nota: "" }];
            const ctx = { tfg: NaN, edad: NaN, peso: NaN, embarazo: false, hepato: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx });
            if (!b || b.items.length !== 4) return false;
            const iguales = its.every((it, i) => {
              const d = OFT_DRUGS[it.key], x = b.items[i];
              return x.sig === d.dosis + ". Máximo: " + d.max + "." && x.dosis === d.dosis && x.gen === d.gen && x.pres === d.pres && x.origenKey === it.key && x.ind === it.nota &&
                x.mgToma === 0 && x.freqH === 0 && x.dias === 0 && x.cant === 0 && x.grupoOrigen === "";
            });
            return iguales && b.items[0].catId === "" && b.items[1].catId === "olopatadina" && b.items[2].catId === "paracetamol" && b.items[3].catId === "" &&
              b.paciente.tfg === null && b.paciente.nombre === "" && b.origen.app === "oftalmo" &&
              raBuildBorrador({ ficha: null, items: [], ctx: ctx }) === null &&
              raRecetarioEnabled({ items: its }) === true && raRecetarioEnabled({ items: [] }) === false && raRecetarioEnabled({ items: [{ key: "no_existe" }] }) === false;
          }]
        ];
        let ok = 0; const fails = [];''')
d.save()

s = Doc("apps/oftalmo/sw.js")
s.rep('Oftalmo Assist v1.3', 'Oftalmo Assist v1.4')
s.rep('const CACHE_NAME = "oftalmo-assist-v1.3";', 'const CACHE_NAME = "oftalmo-assist-v1.4";')
s.save()
print("OK Oftalmo v1.4")
