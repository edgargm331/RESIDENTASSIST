#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Anest Assist v1.7: «Emitir en Recetario» (borrador ra-receta-borrador 1.0.0 por sessionStorage).
Adaptado de MG v1.5.6 / Cx v1.9 a RX_CATALOG de Anest. Aplica en memoria y escribe solo si todos los conteos coinciden.
Uso: patch_anest_v1.7.py <repo residentassist>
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


d = Doc("apps/anest/index.html")
rep = d.rep

# ---- versión y contadores
rep('<title>Anest Assist v1.6 ', '<title>Anest Assist v1.7 ')
rep('Anest Assist v1.6 · Tema "Base44"', 'Anest Assist v1.7 · Tema "Base44"')
rep('badge accent">v1.6</span>', 'badge accent">v1.7</span>')
rep('Anest Assist v1.6 · Anestesiología (México) · Caché <code>anest-assist-v1.6</code>', 'Anest Assist v1.7 · Anestesiología (México) · Caché <code>anest-assist-v1.7</code>')
rep('version: "1.6",\n    specialty', 'version: "1.7",\n    specialty')
rep('cacheName: "anest-assist-v1.6",', 'cacheName: "anest-assist-v1.7",')
rep('PRODID:-//Anest Assist v1.6//', 'PRODID:-//Anest Assist v1.7//')
rep('t("01. CACHE_NAME === \'anest-assist-v1.6\'", ANEST_CFG.cacheName === "anest-assist-v1.6")', 't("01. CACHE_NAME === \'anest-assist-v1.7\'", ANEST_CFG.cacheName === "anest-assist-v1.7")')
rep('ANEST_CFG.version === "1.6")', 'ANEST_CFG.version === "1.7")')
rep('Autodiagnóstico (55 pruebas)', 'Autodiagnóstico (57 pruebas)')
rep('Pruebas (55)</button>', 'Pruebas (57)</button>')
rep('ROL · 55 PRUEBAS', 'ROL · 57 PRUEBAS')
rep('DETERMINÍSTICO (55 PRUEBAS)', 'DETERMINÍSTICO (57 PRUEBAS)')

# ---- hoja modal
rep('''  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA''',
'''  <!-- MODAL v1.7: LO QUE VA AL RECETARIO (sessionStorage, 10 min; no usa IA) -->
  <div class="modal-bg" id="modal-receta-envio" role="dialog" aria-modal="true" aria-labelledby="receta-envio-title">
    <div class="modal">
      <div class="modal-hd">
        <h2 id="receta-envio-title" style="font-size:17px">Esto es lo que va al Recetario</h2>
        <button class="btn sm" id="btn-close-receta-envio" type="button">Cancelar</button>
      </div>
      <div id="receta-envio-body"></div>
      <div class="btn-row" style="margin-top:14px">
        <button class="btn" id="btn-receta-envio-cancel" type="button">Cancelar</button>
        <button class="btn primary" id="btn-receta-envio-send" type="button">Enviar y abrir</button>
      </div>
    </div>
  </div>

  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA''')

# ---- botón
rep('''          <button class="btn" id="btn-rx-save" type="button">Guardar historial</button>
''', '''          <button class="btn" id="btn-rx-save" type="button">Guardar historial</button>
          <button class="btn" id="btn-rx-recetario" type="button">Emitir en Recetario</button>
''')

# ---- estado del botón + envío (dentro de updRx / listeners)
rep('''        $("rx-preview").textContent = buildRecetaText(v, $("rx-px-name").value || px.ini, $("rx-dx").value, px);
      };''', '''        $("rx-preview").textContent = buildRecetaText(v, $("rx-px-name").value || px.ini, $("rx-dx").value, px);
        rxLastItems = items;
        $("btn-rx-recetario").disabled = !raRecetarioEnabled(v);
      };''')
rep('''      const updRx = () => {
        const items = [];''', '''      let rxLastItems = [];
      const updRx = () => {
        const items = [];''')
rep('''      $("btn-rx-save").addEventListener("click", () => { addHistory("Receta RIS",''',
'''      $("btn-rx-recetario").addEventListener("click", () => raSendToRecetario({ px: px, items: rxLastItems, dx: $("rx-dx").value, nombre: $("rx-px-name").value }));
      $("btn-rx-save").addEventListener("click", () => { addHistory("Receta RIS",''')

# ---- texto de alarma compartido entre lo impreso y lo enviado
rep('''        `\\n\\nDatos de alarma: dificultad respiratoria, somnolencia marcada, sangrado o fiebre ≥38 °C → acudir a urgencias.`);''',
'''        `\\n\\n${RX_ALARMA_TXT}`);''')

# ---- funciones nuevas
rep('''  function buildRecetaText(val, pxName, dx, px) {''',
r'''  /* =======================================================
     v1.7 · EMITIR EN RECETARIO (ra-receta-borrador 1.0.0)
     El borrador viaja solo por sessionStorage (10 min). No toca localStorage ni la IA.
     Lista blanca: nunca ficha completa (sala, cirugía, ASA, creatinina, anticoagulación) ni datos de la valoración preanestésica.
  ======================================================= */
  const RA_INBOX_KEY = "ra_v1_receta_inbox";
  const RA_INBOX_TTL = 10 * 60 * 1000;
  const RX_ALARMA_TXT = "Datos de alarma: dificultad respiratoria, somnolencia marcada, sangrado o fiebre ≥38 °C → acudir a urgencias.";
  // Genérico y vía por clave de RX_CATALOG; catId solo si la clave existe en apps/receta/catalogo.js (morfina_vo no: queda vacío).
  const RX_GEN = { paracetamol: "Paracetamol", ketorolaco: "Ketorolaco", celecoxib: "Celecoxib", metamizol: "Metamizol sódico", ondansetron: "Ondansetrón", tramadol: "Tramadol", buprenorfina: "Buprenorfina", clonazepam: "Clonazepam", diazepam: "Diazepam", morfina_vo: "Morfina" };
  const RX_VIA = { buprenorfina: "sublingual" };
  const RX_EN_CATALOGO_RECETA = ["paracetamol", "ketorolaco", "celecoxib", "metamizol", "ondansetron", "tramadol", "buprenorfina", "clonazepam", "diazepam"];
  function raRecetarioEnabled(v) {
    if (!v || !Array.isArray(v.ordinarios) || !Array.isArray(v.controlados)) return false;
    const all = v.ordinarios.concat(v.controlados);
    return all.length > 0 && all.every((m) => !m.blocked && !!RX_GEN[m.id]);
  }
  function raAlergiaClases(txt) {
    const out = [];
    const add = (c) => { if (out.indexOf(c) < 0) out.push(c); };
    const t = String(txt || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
    if (/penicilin|amoxicilin|ampicilin/.test(t)) add("betalactamico_penicilina");
    if (/cefalospor|cefalexin|ceftriax|cefuroxim/.test(t)) add("betalactamico_cefalosporina");
    if (/sulfa|sulfonamid|trimetoprim/.test(t)) add("sulfonamida");
    if (/\baines?\b|antiinflamatorio|ibuprofen|naproxen|diclofen|ketorolac|celecoxib/.test(t)) add("aine");
    if (/salicil|aspirin/.test(t)) add("salicilato");
    if (/metamizol|dipirona|pirazolon/.test(t)) add("pirazolona");
    if (/opioid|morfin|tramadol|codein|fentanil|buprenorfin/.test(t)) add("opioide");
    if (/macrolid|azitromicin|claritromicin|eritromicin/.test(t)) add("macrolido");
    if (/quinolon|ciprofloxacin|levofloxacin|moxifloxacin/.test(t)) add("fluoroquinolona");
    if (/tetraciclin|doxiciclin/.test(t)) add("tetraciclina");
    return out;
  }
  /* src: { px, items:[{id,qty}], dx, nombre }. Valida igual que la receta impresa; devuelve null si bloquea o no hay nada que enviar. */
  function raBuildBorrador(src) {
    const s = src || {};
    const px = s.px || getActivePatient();
    const gfr = calcCKDEPI2021(px.cr, px.edad, px.sexo);
    const v = validateRxSelection({ selectedItems: s.items || [], alergias: px.alergias, gfr, emb: px.emb, anticoag: px.anticoag });
    if (!raRecetarioEnabled(v)) return null;
    const pos = (x) => { const n = Number(x); return Number.isFinite(n) && n > 0 ? n : null; };
    const items = v.ordinarios.concat(v.controlados).map((m) => {
      const ctrl = m.grupo === "I" || m.grupo === "II" || m.grupo === "III";
      return {
        origenKey: m.id, catId: RX_EN_CATALOGO_RECETA.indexOf(m.id) >= 0 ? m.id : "", gen: RX_GEN[m.id], pres: m.nombre, via: RX_VIA[m.id] || "oral",
        dosis: m.dosis, mgToma: 0, freqH: 0, dias: 0, cant: m.qty, unidad: m.envase,
        ind: "Surtir: " + (ctrl ? m.qtyLetra : m.qty) + " " + m.envase, sig: m.dosis, grupoOrigen: ctrl ? m.grupo : ""
      };
    });
    let rid = "";
    try { const a = new Uint8Array(8); crypto.getRandomValues(a); rid = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rid = Date.now().toString(36); }
    const now = Date.now();
    const typed = String(s.nombre || "").trim();
    return {
      formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rid,
      creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
      origen: { app: "anest", nombre: "Anest Assist", version: ANEST_CFG.version, protocolo: "" },
      paciente: {
        nombre: typed || (px.isDemo ? "" : String(px.ini || "")),
        edad: pos(px.edad), edadMeses: null, sexo: px.sexo === "F" || px.sexo === "M" ? px.sexo : "",
        pesoKg: pos(px.peso), tallaCm: pos(px.talla), tfg: pos(gfr),
        embarazo: px.emb === true, lactancia: false, hepatopatia: false,
        alergias: { clases: raAlergiaClases(px.alergias), texto: String(px.alergias || "") }
      },
      diagnostico: { texto: String(s.dx || ""), cie10: "" },
      signos: { ta: "", fc: "", temp: "" },
      items: items, indicaciones: v.ordinarios.length ? RX_ALARMA_TXT : "",
      alertasOrigen: v.alerts.map((a) => a.msg)
    };
  }
  function raSendToRecetario(src) {
    const b = raBuildBorrador(src);
    if (!b) { showToast("No hay una receta lista para enviar al Recetario."); return; }
    const P = b.paciente, li = (k, val) => "<li><strong>" + esc(k) + ":</strong> " + esc(val) + "</li>";
    const sino = (x) => (x ? "Sí" : "No");
    let h = '<p style="font-size:13px;color:var(--muted);margin:0 0 8px">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. No usa IA. No viaja la ficha completa, la creatinina, el ASA ni datos de la valoración preanestésica.</p>';
    h += '<div class="ai-prev-lbl">Paciente</div><ul class="ai-prev-list">' +
      li("Nombre", P.nombre || "(sin nombre: lo eliges en el Recetario)") + li("Edad", P.edad ? P.edad + " años" : "--") + li("Sexo", P.sexo || "--") +
      li("Peso", P.pesoKg ? P.pesoKg + " kg" : "--") + li("Talla", P.tallaCm ? P.tallaCm + " cm" : "--") + li("TFG", P.tfg ? P.tfg + " mL/min" : "--") +
      li("Embarazo", sino(P.embarazo)) +
      li("Alergias", (P.alergias.texto || "Sin referir") + (P.alergias.clases.length ? " [" + P.alergias.clases.join(", ") + "]" : "")) + "</ul>";
    h += '<div class="ai-prev-lbl">Diagnóstico</div><p style="font-size:13px;margin:4px 0 0">' + esc(b.diagnostico.texto || "--") + "</p>";
    h += '<div class="ai-prev-lbl">Medicamentos (' + b.items.length + ')</div><ul class="ai-prev-list">' +
      b.items.map((i) => "<li><strong>" + esc(i.gen) + "</strong> — " + esc(i.pres) + "<br>" + esc(i.sig) + "<br>" + esc(i.ind) + (i.grupoOrigen ? "<br>Controlado: Grupo " + esc(i.grupoOrigen) : "") + "</li>").join("") + "</ul>";
    if (b.alertasOrigen.length) h += '<div class="ai-prev-lbl">Alertas de Anest</div>' + b.alertasOrigen.map((w) => '<div class="res-box warn" style="margin-top:6px;font-size:12.5px">' + esc(w) + "</div>").join("");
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

  function buildRecetaText(val, pxName, dx, px) {''')

# ---- pruebas 56 y 57
rep('''        rxB.alerts.some((a) => a.msg.includes("COFEPRIS")) && rxB.controlados.length === 1;
    })());
''', r'''        rxB.alerts.some((a) => a.msg.includes("COFEPRIS")) && rxB.controlados.length === 1;
    })());

    t("56. v1.7: borrador al Recetario solo con lista blanca (sin sala, cirugía, ASA, creatinina, CURP, folio ni nota), alergia a clases y origen anest", (() => {
      const px = { id: "px_t", ini: "J.G.M.", sala: "Qx 7", edad: 40, sexo: "F", peso: 70, talla: 165, cr: 1.1, asa: "III", cx: "Colecistectomía", alergias: "sulfas y penicilina", emb: false, anticoag: true, folio: "EXP-88123", fnac: "1990-03-04", curp: "XXXX900304MGTRRR00", telefono: "5512345678", correo: "a@b.mx", nota: "texto de nota" };
      const b = raBuildBorrador({ px, items: [{ id: "ketorolaco", qty: 1 }], dx: "Dolor agudo", nombre: "" });
      if (!b) return false;
      const s = JSON.stringify(b), c = b.paciente.alergias.clases;
      return Object.keys(b.paciente).sort().join(",") === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
        !/EXP-88123|1990-03-04|XXXX900304|5512345678|a@b\.mx|texto de nota|Qx 7|Colecistectom|"asa"|"cr"|"folio"|"fnac"|"curp"|"nota"|"sala"|"cx"/.test(s) &&
        c.indexOf("sulfonamida") >= 0 && c.indexOf("betalactamico_penicilina") >= 0 && b.paciente.nombre === "J.G.M." && b.paciente.tfg === calcCKDEPI2021(1.1, 40, "F") &&
        b.alertasOrigen.length === 1 && /ANTICOAGULACI/.test(b.alertasOrigen[0]) &&
        b.formato === "ra-receta-borrador" && b.version === "1.0.0" && b.origen.app === "anest" && b.origen.version === ANEST_CFG.version &&
        Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id) &&
        raBuildBorrador({ px: Object.assign({}, px, { isDemo: true }), items: [{ id: "paracetamol", qty: 1 }], nombre: "" }).paciente.nombre === "";
    })());

    t("57. v1.7: items del borrador iguales a lo impreso (dosis, surtir, grupo), catId solo si existe en el Recetario y botón deshabilitado si bloquea o está vacío", (() => {
      const px = { ini: "X.Y.Z.", edad: 50, sexo: "M", peso: 80, talla: 170, cr: 0.9, alergias: "", emb: false, anticoag: false };
      const sel = [{ id: "paracetamol", qty: 2 }, { id: "tramadol", qty: 2 }, { id: "morfina_vo", qty: 1 }];
      const b = raBuildBorrador({ px, items: sel, dx: "Postop", nombre: "Paciente Ficticio" });
      if (!b || b.items.length !== 3) return false;
      const v = validateRxSelection({ selectedItems: sel, alergias: "", gfr: calcCKDEPI2021(0.9, 50, "M"), emb: false, anticoag: false });
      const imp = buildRecetaText(v, "Paciente Ficticio", "Postop", px);
      const [p, t2, mo] = b.items;
      const igualesAlTexto = b.items.every((i) => imp.indexOf(i.sig) >= 0 && imp.indexOf(i.pres) >= 0);
      const bloq = validateRxSelection({ selectedItems: [{ id: "ketorolaco", qty: 1 }], alergias: "AINEs" });
      const vacio = validateRxSelection({ selectedItems: [] });
      return igualesAlTexto && p.catId === "paracetamol" && p.grupoOrigen === "" && p.cant === 2 && p.ind === "Surtir: 2 caja con 20 tabletas" && p.via === "oral" &&
        t2.catId === "tramadol" && t2.grupoOrigen === "II" && t2.ind === "Surtir: 2 (DOS) caja con 10 cápsulas" &&
        mo.origenKey === "morfina_vo" && mo.catId === "" && mo.grupoOrigen === "I" && mo.mgToma === 0 && mo.freqH === 0 && mo.dias === 0 &&
        b.items.every((i) => i.catId === "" || RX_EN_CATALOGO_RECETA.indexOf(i.catId) >= 0) && b.indicaciones === RX_ALARMA_TXT && imp.indexOf(RX_ALARMA_TXT) >= 0 &&
        b.paciente.nombre === "Paciente Ficticio" && b.diagnostico.texto === "Postop" &&
        raRecetarioEnabled(v) === true && raRecetarioEnabled(bloq) === false && raRecetarioEnabled(vacio) === false &&
        raBuildBorrador({ px: Object.assign({}, px, { alergias: "AINEs" }), items: [{ id: "ketorolaco", qty: 1 }] }) === null && raBuildBorrador({ px, items: [] }) === null;
    })());
''')

# ---- sw.js
s = Doc("apps/anest/sw.js")
s.rep('Anest Assist v1.6', 'Anest Assist v1.7')
s.rep('const CACHE_NAME = "anest-assist-v1.6";', 'const CACHE_NAME = "anest-assist-v1.7";')
d.save()
s.save()
print("OK: Anest Assist v1.7 aplicado")
