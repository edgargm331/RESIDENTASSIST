#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Psiq Assist v1.7 -> v1.8: boton «Emitir en Recetario» (ra-receta-borrador 1.0.0).
Solo apps/psiq/index.html y apps/psiq/sw.js. Aplica todo en memoria y escribe solo si cada conteo coincide.
Uso: patch_psiq_v1.8.py <repo residentassist>
"""
import pathlib
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CR, LF = chr(13), chr(10)


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            raw = f.read()
        self.crlf = (CR + LF) in raw
        self.t = raw.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        out = self.t.replace(LF, CR + LF) if self.crlf else self.t
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(out)


html = Doc("apps/psiq/index.html")
sw = Doc("apps/psiq/sw.js")
rep = html.rep

# ---------------- versiones ----------------
rep("Psiq Assist v1.7 · Extensiones mínimas compatibles Base44", "Psiq Assist v1.8 · Extensiones mínimas compatibles Base44")
rep("PSIQ · v1.7</span>", "PSIQ · v1.8</span>")
rep("Psiq Assist v1.7 · Resident Assist Ecosystem", "Psiq Assist v1.8 · Resident Assist Ecosystem")
rep('          version: "1.7",\n          exportedAt', '          version: "1.8",\n          exportedAt')
rep("<h4>4. Suite de 50 Pruebas Determinísticas</h4>", "<h4>4. Suite de 52 Pruebas Determinísticas</h4>")
rep("Ejecutar 50 pruebas determinísticas</button>", "Ejecutar 52 pruebas determinísticas</button>")
rep("// 14. SUITE DE 50 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 52 PRUEBAS DETERMINÍSTICAS OFFLINE")
sw.rep("Service Worker Offline-First para Psiq Assist v1.7 (", "Service Worker Offline-First para Psiq Assist v1.8 (")
sw.rep('const CACHE_NAME = "psiq-assist-v1.7";', 'const CACHE_NAME = "psiq-assist-v1.8";')

# ---------------- boton ----------------
rep(
    '''            <button type="button" class="btn btn-danger" id="btn-rx-clear">Vaciar receta</button>
          </div>
''',
    '''            <button type="button" class="btn btn-danger" id="btn-rx-clear">Vaciar receta</button>
          </div>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-recetario" disabled><svg class="ic gold"><use href="#i-shield"/></svg>Emitir en Recetario</button>
          </div>
''',
)

# ---------------- hoja ----------------
rep(
    '''  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->''',
    '''  <!-- v1.8: hoja «Esto es lo que va al Recetario» (borrador por sessionStorage; cero alert/confirm nativo) -->
  <div class="modal-backdrop" id="modal-receta-envio">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="receta-envio-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="receta-envio-title"><svg class="ic gold"><use href="#i-shield"/></svg> Esto es lo que va al Recetario</h3><button type="button" class="icon-round" id="btn-close-receta-envio" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div id="receta-envio-body"></div>
      <div class="btn-duo" style="margin-top:14px">
        <button type="button" class="btn btn-secondary" id="btn-receta-envio-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-receta-envio-send">Enviar</button>
      </div>
    </div>
  </div>

  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->''',
)

# ---------------- logica ----------------
JS = r'''    /* =======================================================
       v1.8 · EMITIR EN RECETARIO (ra-receta-borrador 1.0.0)
       El borrador viaja solo por sessionStorage (10 min). No toca localStorage ni la IA.
       Lista blanca: nunca folio, fecha de nacimiento, CURP, teléfono, correo, cama, pendientes, notas ni examen mental.
    ======================================================= */
    const RA_INBOX_KEY = "ra_v1_receta_inbox";
    const RA_INBOX_TTL = 10 * 60 * 1000;
    const RA_PSIQ_VERSION = "1.8";
    /* Claves de RX_CATALOG que NO existen en apps/receta/catalogo.js: catId vacío (el Recetario las resuelve por RX_ALIAS). */
    const RA_CATID_AUSENTE = ["valproato"];
    function raRecetarioEnabled(items, lockRes) {
      return Array.isArray(items) && items.length > 0 && !!lockRes && lockRes.blockedCount === 0 && items.every((it) => RX_CATALOG.some((c) => c.id === it.id));
    }
    function raAlergiaClases(txt) {
      const out = [];
      const add = (c) => { if (out.indexOf(c) < 0) out.push(c); };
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
    /* Solo si el intervalo es claro («cada 12 h»). Rangos («cada 12–24 h») o texto libre («al acostarse») dan 0 y el texto queda en sig. */
    function raParseFreqH(freq) {
      const m = /cada\s+(\d+)\s*h\b/i.exec(String(freq || ""));
      const n = m ? Number(m[1]) : 0;
      return n > 0 && n <= 168 ? n : 0;
    }
    /* Solo si la dosis es un número único en mg («50 mg»). «5–10 mg» da 0. */
    function raParseMg(dose) {
      const m = /^\s*(\d+(?:[.,]\d+)?)\s*mg\s*$/i.exec(String(dose || ""));
      const n = m ? Number(m[1].replace(",", ".")) : 0;
      return Number.isFinite(n) && n > 0 ? n : 0;
    }
    function raRxFormNow() {
      return { nombre: $("rx-pt-name").value.trim(), edad: $("rx-pt-age").value.trim(), dx: $("rx-pt-dx").value.trim(), alergias: $("rx-pt-allergies").value.trim() };
    }
    /* src opcional (para pruebas puras): { items, flags, form, ficha }. Devuelve null si no hay nada que enviar o la receta está bloqueada. */
    function raBuildBorrador(src) {
      const s = src || {};
      const items = s.items || state.rxItems;
      const flags = s.flags || getRxFlags();
      const lockRes = evaluateRxLocks(items, flags);
      if (!raRecetarioEnabled(items, lockRes)) return null;
      const fo = s.form || raRxFormNow();
      const fi = s.ficha !== undefined ? s.ficha : getActiveFicha();
      const pos = (v) => { const n = Number(v); return Number.isFinite(n) && n > 0 ? n : null; };
      const fin0 = (v) => { const n = Number(v); return Number.isFinite(n) && n >= 0 ? n : 0; };
      const alg = fo.alergias || (fi ? String(fi.alergias || "") : "");
      const dx = fo.dx || (fi ? String(fi.dx || "") : "");
      const bItems = items.map((it) => ({
        origenKey: it.id, catId: RA_CATID_AUSENTE.indexOf(it.id) >= 0 ? "" : it.id, gen: it.name, pres: it.pres,
        via: /\bVO\b/i.test(String(it.freq || "")) ? "oral" : "",
        dosis: String(it.dose || ""), mgToma: raParseMg(it.dose), freqH: raParseFreqH(it.freq), dias: fin0(it.days), cant: fin0(it.qty),
        unidad: String(it.unit || ""), ind: String(it.notes || ""),
        sig: "Dosis: " + it.dose + " | " + it.freq + " | Por " + it.days + " días",
        grupoOrigen: it.controlled ? String(it.group || "") : ""
      }));
      let rnd = "";
      try { const a = new Uint8Array(8); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36).slice(-8).padStart(8, "0"); }
      const now = Date.now();
      return {
        formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,
        creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
        origen: { app: "psiq", nombre: "Psiq Assist", version: RA_PSIQ_VERSION, protocolo: "" },
        paciente: {
          nombre: fo.nombre || (fi ? String(fi.ini || "") : ""),
          edad: pos(fo.edad) || (fi ? pos(fi.edad) : null), edadMeses: null,
          sexo: fi && (fi.sexo === "F" || fi.sexo === "M") ? fi.sexo : "",
          pesoKg: null, tallaCm: null, tfg: null,
          embarazo: !!flags.preg, lactancia: false, hepatopatia: !!flags.hepatic,
          alergias: { clases: raAlergiaClases(alg), texto: alg }
        },
        diagnostico: { texto: dx, cie10: "" },
        signos: { ta: "", fc: "", temp: "" },
        items: bItems, indicaciones: "",
        alertasOrigen: lockRes.alerts.map((a) => (a.level === "danger" ? "⛔ " : "") + a.text)
      };
    }
    function raSendToRecetario() {
      const b = raBuildBorrador();
      if (!b) { showToast("No hay una receta lista para enviar al Recetario."); return; }
      const P = b.paciente, li = (k, v) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(v) + "</li>";
      const sino = (v) => (v ? "Sí" : "No");
      let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. No usa IA. No viaja fecha de nacimiento, CURP, teléfono, correo, cama, pendientes, notas ni examen mental.</p>';
      h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
        li("Nombre / iniciales", P.nombre || "(lo eliges en el Recetario)") + li("Edad", P.edad ? P.edad + " años" : "--") + li("Sexo", P.sexo || "--") +
        li("Embarazo / edad fértil", sino(P.embarazo)) + li("Hepatopatía", sino(P.hepatopatia)) +
        li("Alergias", (P.alergias.texto || (P.alergias.clases.length ? "" : "Sin referir")) + (P.alergias.clases.length ? " [" + P.alergias.clases.join(", ") + "]" : "")) + "</ul>";
      h += '<div class="mini-label" style="margin-top:12px;">Diagnóstico</div><p class="cfg-help">' + escapeHtml(b.diagnostico.texto || "--") + "</p>";
      h += '<div class="mini-label" style="margin-top:12px;">Medicamentos (' + b.items.length + ')</div><ul class="ai-prev-list">' +
        b.items.map((i) => "<li><strong>" + escapeHtml(i.gen) + "</strong> — " + escapeHtml(i.pres) + "<br>" + escapeHtml(i.sig) + "<br>Surtir: " + escapeHtml(i.cant) + " " + escapeHtml(i.unidad) +
          (i.ind ? "<br>Indicación: " + escapeHtml(i.ind) : "") + (i.grupoOrigen ? "<br>Controlado: Grupo " + escapeHtml(i.grupoOrigen) : "") + "</li>").join("") + "</ul>";
      if (b.alertasOrigen.length) h += '<div class="mini-label" style="margin-top:12px;">Alertas de Psiq</div>' + b.alertasOrigen.map((w) => '<div class="alert ' + (w.indexOf("⛔") === 0 ? "danger" : "warn") + '">' + escapeHtml(w) + "</div>").join("");
      $("receta-envio-body").innerHTML = h;
      const send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio");
      const done = () => { closeModal("modal-receta-envio"); send.onclick = null; cancel.onclick = null; x.onclick = null; };
      send.onclick = () => {
        let habia = false;
        try { habia = sessionStorage.getItem(RA_INBOX_KEY) !== null; sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(b)); }
        catch (_) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
        done();
        if (habia) showToast("Se reemplazó el borrador pendiente.");
        location.href = "../receta/#importar";
      };
      cancel.onclick = done; x.onclick = done;
      openModal("modal-receta-envio");
    }

    function renderRx() {
      const flags = getRxFlags();'''
rep(
    '''    function renderRx() {
      const flags = getRxFlags();''',
    JS,
)

rep(
    '''        .join("");

      const listEl = $("rx-items-list");''',
    '''        .join("");
      $("btn-rx-recetario").disabled = !raRecetarioEnabled(state.rxItems, lockRes);

      const listEl = $("rx-items-list");''',
)

rep(
    '''        if (ok) { state.rxItems = []; renderRx(); showToast("Receta vaciada."); }
      });
''',
    '''        if (ok) { state.rxItems = []; renderRx(); showToast("Receta vaciada."); }
      });
      $("btn-rx-recetario").addEventListener("click", raSendToRecetario);
''',
)

# ---------------- pruebas ----------------
TESTS = r'''            renderFichasUI();
          }
        }],
        ["51. v1.8: borrador al Recetario solo con lista blanca (sin cama, pendientes, CURP, teléfono ni nota), valproato sin catId y metilfenidato Grupo I", () => {
          const it = (id, extra) => { const c = RX_CATALOG.find((x) => x.id === id); return Object.assign({}, c, { dose: c.defDose, freq: c.defFreq, days: c.defDays, qty: c.defQty, notes: "" }, extra || {}); };
          const fi = { id: "t-b", ini: "ZQ", edad: "34", sexo: "F", cama: "CAMA-77", alergias: "", dx: "Depresión", pend: "PEND-SECRETO", curp: "XXXX900304MGTRRR00", tel: "4491112233", nota: "NOTA-SECRETA", ts: 1 };
          const fo = { nombre: "", edad: "", dx: "Episodio depresivo (F32.1)", alergias: "sulfas y penicilina" };
          const b = raBuildBorrador({ items: [it("sertralina", { notes: "con alimento" }), it("valproato"), it("metilfenidato")], flags: { preg: false, qtc: false, hepatic: true, renal: false }, form: fo, ficha: fi });
          if (!b) return false;
          const s = JSON.stringify(b), c = b.paciente.alergias.clases;
          const pk = Object.keys(b.paciente).sort().join(",");
          const vp = b.items.find((x) => x.origenKey === "valproato"), mf = b.items.find((x) => x.origenKey === "metilfenidato"), se = b.items.find((x) => x.origenKey === "sertralina");
          return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
            !/CAMA-77|PEND-SECRETO|XXXX900304|4491112233|NOTA-SECRETA|"curp"|"cama"|"pend"|"nota"|"tel"/.test(s) &&
            b.paciente.nombre === "ZQ" && b.paciente.edad === 34 && b.paciente.sexo === "F" && b.paciente.hepatopatia === true && b.paciente.embarazo === false &&
            c.indexOf("sulfonamida") >= 0 && c.indexOf("betalactamico_penicilina") >= 0 && b.diagnostico.texto === "Episodio depresivo (F32.1)" &&
            vp.catId === "" && vp.origenKey === "valproato" && mf.grupoOrigen === "I" && se.grupoOrigen === "" && se.catId === "sertralina" && se.ind === "con alimento" &&
            b.formato === "ra-receta-borrador" && b.version === "1.0.0" && b.origen.app === "psiq" && b.origen.version === RA_PSIQ_VERSION &&
            Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
        }],
        ["52. v1.8: items del borrador iguales a lo impreso (sig, mg, intervalo, surtir); rangos y texto libre van en 0; bloqueo por embarazo o receta vacía = sin borrador", () => {
          const it = (id) => { const c = RX_CATALOG.find((x) => x.id === id); return Object.assign({}, c, { dose: c.defDose, freq: c.defFreq, days: c.defDays, qty: c.defQty, notes: "" }); };
          const fl = { preg: false, qtc: false, hepatic: false, renal: false };
          const fo = { nombre: "", edad: "", dx: "", alergias: "" };
          const ids = ["sertralina", "litio", "haloperidol", "zolpidem", "clonazepam"];
          const its = ids.map(it);
          const b = raBuildBorrador({ items: its, flags: fl, form: fo, ficha: null });
          if (!b || b.items.length !== 5) return false;
          const iguales = its.every((x, i) => {
            const y = b.items[i];
            return y.sig === "Dosis: " + x.dose + " | " + x.freq + " | Por " + x.days + " días" && y.dosis === x.dose && y.dias === x.days && y.cant === x.qty && y.unidad === x.unit && y.gen === x.name && y.pres === x.pres && y.catId === x.id;
          });
          const bp = { preg: true, qtc: false, hepatic: false, renal: false };
          return iguales && b.items[0].mgToma === 50 && b.items[0].freqH === 24 && b.items[1].freqH === 12 && b.items[1].mgToma === 300 &&
            b.items[2].freqH === 0 && b.items[3].mgToma === 0 && b.items[3].freqH === 0 && b.items[3].grupoOrigen === "II" && b.items[4].grupoOrigen === "II" &&
            b.paciente.nombre === "" && b.paciente.edad === null && b.paciente.tfg === null &&
            raParseFreqH("VO cada 12–24 h") === 0 && raParseFreqH("VO cada 8 h") === 8 && raParseMg("5–10 mg") === 0 && raParseMg("0.25 mg") === 0.25 &&
            raBuildBorrador({ items: [it("valproato")], flags: bp, form: fo, ficha: null }) === null &&
            raBuildBorrador({ items: [it("valproato")], flags: fl, form: fo, ficha: null }) !== null &&
            raBuildBorrador({ items: [], flags: fl, form: fo, ficha: null }) === null &&
            raRecetarioEnabled(its, { blockedCount: 0 }) === true && raRecetarioEnabled(its, { blockedCount: 1 }) === false && raRecetarioEnabled([], { blockedCount: 0 }) === false;
        }]
      ];
'''
rep(
    '''            renderFichasUI();
          }
        }]
      ];
''',
    TESTS,
)

html.save()
sw.save()
print("OK: Psiq v1.8 aplicado (index.html y sw.js)")
