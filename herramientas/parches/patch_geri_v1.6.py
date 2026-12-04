#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Geri Assist v1.6: «Emitir en Recetario» (borrador ra-receta-borrador 1.0.0 por sessionStorage).
Adaptado de MG v1.5.6 / Cx v1.9 a DRUG_CATALOG, state.rxItems, getRxProfile y la ficha activa.
Aplica en memoria y escribe solo si todos los conteos coinciden.
Uso: patch_geri_v1.6.py <repo residentassist>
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


d = Doc("apps/geri/index.html")
rep = d.rep

# ---- versión y contadores
rep('Geri Assist v1.5 · Arquitectura Base44', 'Geri Assist v1.6 · Arquitectura Base44')
rep('GERI · v1.5</span>', 'GERI · v1.6</span>')
rep('Geri Assist v1.5 · Resident Assist (residentassist.app)', 'Geri Assist v1.6 · Resident Assist (residentassist.app)')
rep('version: "1.5",\n        exportedAt', 'version: "1.6",\n        exportedAt')
rep('(49 pruebas)', '(51 pruebas)')
rep('Ejecutar 49 pruebas determinísticas', 'Ejecutar 51 pruebas determinísticas')
rep('// 14. SUITE DE 49 PRUEBAS', '// 14. SUITE DE 51 PRUEBAS')

# ---- botón
rep('''          <div class="btn-row">
            <button type="button" class="btn btn-ghost-gold btn-block" id="btn-rx-save">Guardar en Historial local</button>
          </div>''',
'''          <div class="btn-row">
            <button type="button" class="btn btn-ghost-gold btn-block" id="btn-rx-save">Guardar en Historial local</button>
          </div>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-block" id="btn-rx-recetario" disabled><svg class="ic gold"><use href="#i-shield"/></svg> Emitir en Recetario</button>
          </div>''')

# ---- hoja modal
rep('''  <!-- Vision IA: recorte y privacidad antes de analizar''',
'''  <!-- MODAL v1.6: LO QUE VA AL RECETARIO (sessionStorage, 10 min; no usa IA) -->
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

  <!-- Vision IA: recorte y privacidad antes de analizar''')

# ---- indicaciones por defecto: una sola fuente para lo impreso y lo enviado
rep('''    function getRxProfile() {''',
'''    const RX_IND_DEFAULT = "Hidratación adecuada, prevención de caídas y acudir a urgencias ante confusión aguda, caída, sangrado o dificultad respiratoria.";

    function getRxProfile() {''')
rep('''($("rx-indicaciones").value || "").trim() || "Hidratación adecuada, prevención de caídas y acudir a urgencias ante confusión aguda, caída, sangrado o dificultad respiratoria.";''',
    '''($("rx-indicaciones").value || "").trim() || RX_IND_DEFAULT;''')

# ---- botón habilitado solo con receta lista
rep('''        $("rx-preview-ctrl").textContent = "";
      }
    }

    function addDrugToRx(key) {''',
'''        $("rx-preview-ctrl").textContent = "";
      }
      $("btn-rx-recetario").disabled = !raRecetarioEnabled(state.rxItems);
    }

    function addDrugToRx(key) {''')

# ---- funciones del borrador
rep('''      showToast("Agregado: " + d.name);
    }
''',
'''      showToast("Agregado: " + d.name);
    }

    // =========================================================================
    // v1.6 · EMITIR EN RECETARIO (ra-receta-borrador 1.0.0)
    // El borrador viaja solo por sessionStorage (10 min). No toca localStorage ni la IA.
    // =========================================================================
    const RA_APP_VERSION = "1.6";
    const RA_INBOX_KEY = "ra_v1_receta_inbox";
    const RA_INBOX_TTL = 10 * 60 * 1000;

    function raRecetarioEnabled(items) {
      return Array.isArray(items) && items.length > 0 && items.every((i) => !!DRUG_CATALOG[i.key] && !i._blocked);
    }

    function raAlergiaClases(txt) {
      const out = [];
      const add = (c) => { if (out.indexOf(c) < 0) out.push(c); };
      const t = String(txt || "").normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();
      if (/penicilin|amoxicilin|ampicilin|betalactam/.test(t)) add("betalactamico_penicilina");
      if (/cefalospor|cefalexin|ceftriax|cefuroxim|betalactam/.test(t)) add("betalactamico_cefalosporina");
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

    /* catId solo si el id existe en apps/receta/catalogo.js. peg se resuelve por RX_ALIAS (geri:peg); calciovitd y melatonina quedan libres a propósito. */
    const RA_CATID_GERI = {
      paracetamol: 1, alendronato: 1, sertralina: 1, quetiapina: 1, haloperidol: 1, donepezilo: 1, memantina: 1, amlodipino: 1, losartan: 1,
      metformina: 1, apixaban: 1, omeprazol: 1, lactulosa: 1, gabapentina: 1, tramadol: 1, clonazepam: 1, difenhidramina: 1, ibuprofeno: 1, glibenclamida: 1
    };

    /* src opcional (pruebas puras): { px, ficha, items, indic }. Devuelve null si no hay nada que enviar o hay un candado activo. */
    function raBuildBorrador(src) {
      const s = src || {};
      const its = (s.items || state.rxItems).map((i) => Object.assign({}, i));
      if (!its.length || !its.every((i) => !!DRUG_CATALOG[i.key])) return null;
      const px = s.px || getRxProfile();
      const safety = GERI.evalRxSafety(its, px);
      if (safety.blockedCount > 0) return null;
      const pos = (v) => { const n = Number(v); return Number.isFinite(n) && n > 0 ? n : null; };
      const fin0 = (v) => { const n = Number(v); return Number.isFinite(n) && n >= 0 ? n : 0; };
      const nom = px.nombre === "[NO REFERIDO]" ? "" : String(px.nombre || "").trim();
      const fi = s.ficha !== undefined ? s.ficha : getActivePx();
      const fiOk = !!(fi && nom && String(fi.ini || "").trim().toUpperCase() === nom.toUpperCase());
      const alTxt = fiOk ? String(fi.alergias || "") : "";
      const ind = String(s.indic !== undefined ? s.indic : ($("rx-indicaciones").value || "")).trim() || RX_IND_DEFAULT;
      const items = its.map((it) => {
        const d = DRUG_CATALOG[it.key];
        const cant = fin0(it.cant);
        return {
          origenKey: it.key, catId: RA_CATID_GERI[it.key] ? it.key : "", gen: d.name, pres: d.pres, via: "oral",
          dosis: String(it.dosis || ""), mgToma: 0, freqH: 0, dias: fin0(it.dias), cant: cant, unidad: cant === 1 ? "envase" : "envases", ind: "",
          sig: String(it.dosis || "") + " · Duración: " + it.dias + " días · Surtir: " + it.cant + " (" + GERI.numALetras(it.cant) + ") envase(s)",
          grupoOrigen: d.ctrl ? String(d.ctrl).replace(/^Grupo\\s+/, "") : ""
        };
      });
      let rnd = "";
      try { const a = new Uint8Array(8); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36); }
      const now = Date.now();
      return {
        formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,
        creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
        origen: { app: "geri", nombre: "Geri Assist", version: RA_APP_VERSION, protocolo: state.activeProto || "" },
        paciente: {
          nombre: nom, edad: pos(px.edad), edadMeses: null, sexo: fiOk && (fi.sexo === "F" || fi.sexo === "M") ? fi.sexo : "",
          pesoKg: pos(px.peso), tallaCm: null, tfg: pos(px.tfg),
          embarazo: false, lactancia: false, hepatopatia: false,
          alergias: { clases: raAlergiaClases(alTxt), texto: alTxt }
        },
        diagnostico: { texto: px.dx === "[NO REFERIDO]" ? "" : String(px.dx || ""), cie10: "" },
        signos: { ta: "", fc: "", temp: "" },
        items: items, indicaciones: ind,
        alertasOrigen: safety.alerts.map((a) => (a.lvl === "danger" ? "⛔ " : "") + a.msg)
      };
    }

    function raSendToRecetario() {
      const b = raBuildBorrador();
      if (!b) { showToast("No hay una receta lista para enviar al Recetario (vacía o con un candado activo)."); return; }
      const P = b.paciente, li = (k, v) => "<li><strong>" + escHtml(k) + ":</strong> " + escHtml(v) + "</li>";
      const sino = (v) => (v ? "Sí" : "No");
      let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. No usa IA. No viaja folio, fecha de nacimiento, CURP, teléfono, correo, cuidador ni la nota clínica.</p>';
      h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
        li("Nombre / iniciales", P.nombre || "(sin nombre: lo eliges en el Recetario)") + li("Edad", P.edad ? P.edad + " años" : "--") + li("Sexo", P.sexo || "--") +
        li("Peso", P.pesoKg ? P.pesoKg + " kg" : "--") + li("TFG", P.tfg ? P.tfg + " mL/min" : "--") +
        li("Embarazo", sino(P.embarazo)) + li("Lactancia", sino(P.lactancia)) + li("Hepatopatía", sino(P.hepatopatia)) +
        li("Alergias", (P.alergias.texto || (P.alergias.clases.length ? "" : "Sin referir")) + (P.alergias.clases.length ? " [" + P.alergias.clases.join(", ") + "]" : "")) + "</ul>";
      h += '<div class="mini-label">Diagnóstico</div><p class="cfg-help">' + escHtml(b.diagnostico.texto || "--") + "</p>";
      h += '<div class="mini-label">Medicamentos (' + b.items.length + ')</div><ul class="ai-prev-list">' +
        b.items.map((i) => "<li><strong>" + escHtml(i.gen) + "</strong> — " + escHtml(i.pres) + "<br>" + escHtml(i.sig) + (i.grupoOrigen ? "<br>Controlado: Grupo " + escHtml(i.grupoOrigen) : "") + "</li>").join("") + "</ul>";
      if (b.alertasOrigen.length) h += '<div class="mini-label">Alertas de Geri (Beers 2023, STOPP, carga anticolinérgica)</div>' + b.alertasOrigen.map((w) => '<div class="alert ' + (w.indexOf("⛔") === 0 ? "danger" : "warn") + '">' + escHtml(w) + "</div>").join("");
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
''')

# ---- listener
rep('''        addHistory("Receta", "Receta RIS (" + state.rxItems.length + " fármacos)", all);
      });
''',
'''        addHistory("Receta", "Receta RIS (" + state.rxItems.length + " fármacos)", all);
      });
      $("btn-rx-recetario").addEventListener("click", raSendToRecetario);
''')

# ---- pruebas
rep('''            Object.keys(DRUG_CATALOG).every((k) => !DRUG_CATALOG[k].ctrl || DRUG_CATALOG[k].ctrl === "Grupo II");
        }]
      ];''',
'''            Object.keys(DRUG_CATALOG).every((k) => !DRUG_CATALOG[k].ctrl || DRUG_CATALOG[k].ctrl === "Grupo II");
        }],
        ["50. v1.6: borrador al Recetario solo con lista blanca (sin cuidador, cama, folio, CURP ni nota) y ficha solo si coincide con el paciente impreso", () => {
          const fi = { id: "px_t", ini: "M.G.R.", cama: "Cama 12", edad: 80, sexo: "F", peso: 58, tfg: 45, cuidador: "Ana Cuidadora", alergias: "Sulfas y AINEs", dx: "Osteoporosis", curp: "XXXX450304MGTRRR00", folio: "EXP-88123", nota: "texto de nota" };
          const px = { nombre: "M.G.R.", edad: 80, peso: 58, tfg: 45, dx: "Osteoporosis", parkinson: false, fragil: true };
          const b = raBuildBorrador({ px: px, ficha: fi, items: [{ key: "alendronato", dosis: DRUG_CATALOG.alendronato.dosis, dias: 28, cant: 1 }], indic: "" });
          if (!b) return false;
          const s = JSON.stringify(b), pk = Object.keys(b.paciente).sort().join(","), c = b.paciente.alergias.clases;
          const otra = raBuildBorrador({ px: Object.assign({}, px, { nombre: "OTRO" }), ficha: fi, items: [{ key: "alendronato", dosis: "x", dias: 1, cant: 1 }], indic: "" });
          return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
            !/Ana Cuidadora|Cama 12|XXXX450304|EXP-88123|texto de nota|"cuidador"|"cama"|"curp"|"folio"|"nota"/.test(s) &&
            b.paciente.nombre === "M.G.R." && b.paciente.sexo === "F" && b.paciente.tfg === 45 && b.paciente.pesoKg === 58 && b.paciente.edad === 80 &&
            c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 && otra.paciente.sexo === "" && otra.paciente.alergias.texto === "" &&
            b.formato === "ra-receta-borrador" && b.version === "1.0.0" && b.origen.app === "geri" && b.origen.version === RA_APP_VERSION &&
            b.indicaciones === RX_IND_DEFAULT && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
        }],
        ["51. v1.6: items del borrador iguales a lo impreso (posología, duración, surtir, grupo), catId solo si existe, Beers/ACB en alertasOrigen y sin envío con candado o vacía", () => {
          const its = [{ key: "peg", dosis: DRUG_CATALOG.peg.dosis, dias: 30, cant: 2 }, { key: "tramadol", dosis: DRUG_CATALOG.tramadol.dosis, dias: 7, cant: 1 }, { key: "difenhidramina", dosis: "EVITAR", dias: 3, cant: 1 }, { key: "quetiapina", dosis: "12.5 mg", dias: 14, cant: 1 }];
          const px = { nombre: "[NO REFERIDO]", edad: 80, peso: 60, tfg: 65, dx: "[NO REFERIDO]", parkinson: false, fragil: false };
          const b = raBuildBorrador({ px: px, ficha: null, items: its, indic: "" });
          if (!b || b.items.length !== 4) return false;
          const iguales = its.every((it, i) => {
            const x = b.items[i], d = DRUG_CATALOG[it.key];
            return x.origenKey === it.key && x.gen === d.name && x.pres === d.pres && x.dosis === it.dosis && x.dias === it.dias && x.cant === it.cant &&
              x.sig === it.dosis + " · Duración: " + it.dias + " días · Surtir: " + it.cant + " (" + GERI.numALetras(it.cant) + ") envase(s)" &&
              x.grupoOrigen === (d.ctrl ? "II" : "") && x.mgToma === 0 && x.freqH === 0;
          });
          return iguales && b.items[0].catId === "" && b.items[1].catId === "tramadol" && b.items[0].unidad === "envases" && b.paciente.nombre === "" && b.diagnostico.texto === "" &&
            b.alertasOrigen.some((a) => /CARGA ANTICOLIN/.test(a) && a.indexOf("⛔") === 0) && b.alertasOrigen.some((a) => /Beers 2023/.test(a)) &&
            raBuildBorrador({ px: Object.assign({}, px, { parkinson: true }), ficha: null, items: [{ key: "haloperidol", dosis: "x", dias: 3, cant: 1 }] }) === null &&
            raBuildBorrador({ px: Object.assign({}, px, { tfg: 25 }), ficha: null, items: [{ key: "ibuprofeno", dosis: "x", dias: 3, cant: 1 }] }) === null &&
            raBuildBorrador({ px: px, ficha: null, items: [] }) === null &&
            raRecetarioEnabled([{ key: "peg" }]) === true && raRecetarioEnabled([{ key: "peg", _blocked: true }]) === false && raRecetarioEnabled([]) === false;
        }]
      ];''')

d.save()
print("OK: apps/geri/index.html")

s = Doc("apps/geri/sw.js")
s.rep("Geri Assist v1.5 (apps/geri/)", "Geri Assist v1.6 (apps/geri/)")
s.rep('const CACHE_NAME = "geri-assist-v1.5";', 'const CACHE_NAME = "geri-assist-v1.6";')
s.save()
print("OK: apps/geri/sw.js")
