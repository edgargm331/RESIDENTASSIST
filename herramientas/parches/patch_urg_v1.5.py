# -*- coding: utf-8 -*-
"""Urg Assist v1.4 -> v1.5: boton «Emitir en Recetario» (ra-receta-borrador 1.0.0, sessionStorage 10 min).
Aplica todo en memoria y escribe solo si cada conteo coincide."""
import io, sys, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
IDX = os.path.join(ROOT, "apps", "urg", "index.html")
SW = os.path.join(ROOT, "apps", "urg", "sw.js")


def load(p):
    with io.open(p, "r", encoding="utf-8", newline="") as f:
        return f.read()


idx = load(IDX)
sw = load(SW)


def rep_in(text, viejo, nuevo, veces, etiqueta):
    if "\r\n" in text:  # los archivos de Urg son CRLF
        viejo = viejo.replace("\r\n", "\n").replace("\n", "\r\n")
        nuevo = nuevo.replace("\r\n", "\n").replace("\n", "\r\n")
    n = text.count(viejo)
    assert n == veces, "%s: se esperaban %d y hay %d" % (etiqueta, veces, n)
    return text.replace(viejo, nuevo)


def rep(viejo, nuevo, veces=1):
    global idx
    idx = rep_in(idx, viejo, nuevo, veces, viejo[:60])


def rep_sw(viejo, nuevo, veces=1):
    global sw
    sw = rep_in(sw, viejo, nuevo, veces, "sw: " + viejo[:60])


# ---------------- versión visible ----------------
rep("/* ---------- Urg Assist v1.4 — Extensiones Base44 ---------- */", "/* ---------- Urg Assist v1.5 — Extensiones Base44 ---------- */")
rep("<strong>Urg Assist v1.4 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.5 · Motor determinístico offline</strong>")
rep("<div><strong>Urg Assist v1.4</strong> · Resident Assist", "<div><strong>Urg Assist v1.5</strong> · Resident Assist")
rep('<span class="ver-chip">Urg v1.4</span>', '<span class="ver-chip">Urg v1.5</span>')
rep('var APP_VERSION = "1.4.0";', 'var APP_VERSION = "1.5.0";')

# ---------------- contador de pruebas 55 -> 57 ----------------
rep("<!-- Suite de 55 pruebas determinísticas -->", "<!-- Suite de 57 pruebas determinísticas -->")
rep("Autodiagnóstico Clínico Determinístico (55 pruebas)", "Autodiagnóstico Clínico Determinístico (57 pruebas)")
rep("* 11. SUITE DE 55 PRUEBAS DETERMINÍSTICAS", "* 11. SUITE DE 57 PRUEBAS DETERMINÍSTICAS")

# ---------------- HTML: botón en la receta ----------------
rep(
    '''              <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-save"><svg class="ic"><use href="#i-save"/></svg> Guardar historial</button>
            </div>''',
    '''              <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-save"><svg class="ic"><use href="#i-save"/></svg> Guardar historial</button>
              <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-recetario"><svg class="ic gold"><use href="#i-shield"/></svg> Emitir en Recetario</button>
            </div>''')

# ---------------- HTML: hoja modal ----------------
rep(
    '''  <!-- MODAL 2: AJUSTES (PERFIL RIS''',
    '''  <!-- MODAL v1.5: LO QUE VA AL RECETARIO (sessionStorage, 10 min; no usa IA) -->
  <div class="modal-backdrop" id="modal-receta-envio">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="receta-envio-title">
      <div class="modal-grab" aria-hidden="true"></div>
      <div class="modal-head">
        <h3 id="receta-envio-title"><svg class="ic gold"><use href="#i-shield"/></svg> Esto es lo que va al Recetario</h3>
        <button type="button" class="icon-round" id="btn-close-receta-envio" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div id="receta-envio-body"></div>
      <div class="btn-row" style="margin-top:14px">
        <button type="button" class="btn btn-secondary btn-sm" id="btn-receta-envio-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary btn-sm" id="btn-receta-envio-send">Enviar y abrir</button>
      </div>
    </div>
  </div>

  <!-- MODAL 2: AJUSTES (PERFIL RIS''')

# ---------------- JS: constructor del borrador (ES5) ----------------
JS_BLOCK = r'''  /* =========================================================================
   * v1.5 · EMITIR EN RECETARIO (ra-receta-borrador 1.0.0)
   * El borrador viaja solo por sessionStorage (10 min). No toca localStorage ni la IA.
   * Urg solo maneja iniciales: paciente.nombre lleva las iniciales; el médico elige al paciente en la bóveda.
   * ========================================================================= */
  var RA_INBOX_KEY = "ra_v1_receta_inbox";
  var RA_INBOX_TTL = 10 * 60 * 1000;

  function raRecetarioEnabled(items) {
    if (!items || !items.length) return false;
    for (var i = 0; i < items.length; i++) {
      if (!items[i] || !String(items[i].name || "").trim()) return false;
    }
    return true;
  }

  function raAlergiaClases(txt) {
    var out = [];
    function add(c) { if (out.indexOf(c) < 0) out.push(c); }
    var t = String(txt || "").toLowerCase();
    if (typeof t.normalize === "function") t = t.normalize("NFD").replace(/[̀-ͯ]/g, "");
    if (/penicilin|amoxicilin|ampicilin/.test(t)) add("betalactamico_penicilina");
    if (/betalact/.test(t)) { add("betalactamico_penicilina"); add("betalactamico_cefalosporina"); }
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

  /* src opcional (pruebas puras): { px, items, dx, indic, allergies, egfr, preg }. Devuelve null si no hay nada que enviar. */
  function raBuildBorrador(src) {
    var s = src || {};
    var items = s.items !== undefined ? s.items : state.rxItems;
    if (!raRecetarioEnabled(items)) return null;
    var px = s.px || getActivePatient();
    var alg = s.allergies !== undefined ? s.allergies : $("rx-allergies").value;
    var egfr = s.egfr !== undefined ? s.egfr : $("rx-egfr").value;
    var preg = String(s.preg !== undefined ? s.preg : $("rx-preg").value || "no");
    var dx = s.dx !== undefined ? s.dx : $("rx-dx").value;
    var indic = s.indic !== undefined ? s.indic : $("rx-indications").value;

    function pos(v) { var n = Number(v); return isFinite(n) && n > 0 ? n : null; }
    var algTxt = String(alg || "").trim();
    var algLow = algTxt.toLowerCase();
    var sinAlg = !algTxt || algLow === "negadas" || algLow === "ninguna" || algLow === "niega" || algLow === "no";
    var gen = String(px.sex || "");

    var outItems = items.map(function (it) {
      var q = Number(it.qty);
      var cant = isFinite(q) && q > 0 && q <= 999 && Math.floor(q) === q ? q : 0;
      var g = String(it.group || "");
      return {
        origenKey: "", catId: "", gen: String(it.name || ""), pres: "", via: "",
        dosis: "", mgToma: 0, freqH: 0, dias: 0, cant: cant, unidad: "", ind: "",
        sig: String(it.sig || ""),
        grupoOrigen: (g === "I" || g === "II" || g === "III") ? g : ""
      };
    });

    var rnd = "";
    try {
      var a = new Uint8Array(8);
      crypto.getRandomValues(a);
      for (var k = 0; k < a.length; k++) rnd += (a[k] % 36).toString(36);
    } catch (e) { rnd = Date.now().toString(36); }
    var now = Date.now();

    var alerts = [];
    try {
      alerts = evaluateRxSafety(items, alg, egfr, preg).alerts.map(function (x) { return String(x.msg || ""); });
    } catch (e2) { alerts = []; }

    return {
      formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,
      creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
      origen: { app: "urg", nombre: "Urg Assist", version: APP_VERSION, protocolo: "" },
      paciente: {
        nombre: String(px.initials || ""),
        edad: pos(px.age), edadMeses: null,
        sexo: (gen === "F" || gen === "M") ? gen : "",
        pesoKg: pos(px.weight), tallaCm: null, tfg: pos(egfr),
        embarazo: preg === "t1" || preg === "t2" || preg === "t3", lactancia: preg === "lact", hepatopatia: false,
        alergias: { clases: sinAlg ? [] : raAlergiaClases(algTxt), texto: sinAlg ? "" : algTxt }
      },
      diagnostico: { texto: String(dx || ""), cie10: "" },
      signos: { ta: "", fc: "", temp: "" },
      items: outItems, indicaciones: String(indic || ""),
      alertasOrigen: alerts
    };
  }

  function raSendToRecetario() {
    var b = raBuildBorrador();
    if (!b) { showToast("No hay una receta lista para enviar al Recetario."); return; }
    var P = b.paciente;
    function li(k, v) { return "<li><strong>" + esc(k) + ":</strong> " + esc(v) + "</li>"; }
    function sino(v) { return v ? "Sí" : "No"; }
    var h = '<p class="modal-intro">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. No usa IA. No viaja folio, cama, expediente, CURP, teléfono ni la nota clínica. Solo van las iniciales: en el Recetario eliges o creas al paciente.</p>';
    h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
      li("Iniciales", P.nombre || "(sin iniciales: lo eliges en el Recetario)") + li("Edad", P.edad ? P.edad + " años" : "--") + li("Sexo", P.sexo || "--") +
      li("Peso", P.pesoKg ? P.pesoKg + " kg" : "--") + li("TFG", P.tfg ? P.tfg + " mL/min" : "--") +
      li("Embarazo", sino(P.embarazo)) + li("Lactancia", sino(P.lactancia)) +
      li("Alergias", P.alergias.texto || "Sin referir") + "</ul>";
    h += '<div class="mini-label" style="margin-top:12px;">Diagnóstico</div><p class="modal-intro">' + esc(b.diagnostico.texto || "--") + "</p>";
    h += '<div class="mini-label">Medicamentos (' + b.items.length + ')</div><ul class="ai-prev-list">' +
      b.items.map(function (i) {
        return "<li><strong>" + esc(i.gen) + "</strong><br>" + esc(i.sig) + (i.cant ? "<br>Cantidad: " + i.cant : "<br>Cantidad: por completar") +
          (i.grupoOrigen ? "<br>Controlado: Grupo " + esc(i.grupoOrigen) : "") + "</li>";
      }).join("") + "</ul>";
    if (b.alertasOrigen.length) {
      h += '<div class="mini-label" style="margin-top:12px;">Alertas de Urg</div>' + b.alertasOrigen.map(function (w) {
        return '<div class="alert warn">' + esc(w) + "</div>";
      }).join("");
    }
    $("receta-envio-body").innerHTML = h;
    var m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio");
    function done() { m.classList.remove("open"); send.onclick = null; cancel.onclick = null; x.onclick = null; }
    send.onclick = function () {
      var habia = false;
      try {
        habia = sessionStorage.getItem(RA_INBOX_KEY) !== null;
        sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(b));
      } catch (e) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
      done();
      if (habia) showToast("Se reemplazó el borrador pendiente.");
      location.href = "../receta/#importar";
    };
    cancel.onclick = done; x.onclick = done;
    m.classList.add("open");
  }

'''
rep('''  /* =========================================================================
   * 8. PESTAÑA 4 — 8 NOTAS NOM-004-SSA3-2012''', JS_BLOCK + '''  /* =========================================================================
   * 8. PESTAÑA 4 — 8 NOTAS NOM-004-SSA3-2012''')

# habilitar/deshabilitar botón al renderizar la receta
rep('''    $("rx-preview").textContent = buildRxText(state.rxItems, safety);
  }''', '''    $("rx-preview").textContent = buildRxText(state.rxItems, safety);
    $("btn-rx-recetario").disabled = !raRecetarioEnabled(state.rxItems);
  }''')

# evento del botón
rep('''      showToast("Receta guardada en el historial local.");
    });
''', '''      showToast("Receta guardada en el historial local.");
    });
    $("btn-rx-recetario").addEventListener("click", raSendToRecetario);
''')

# ---------------- pruebas 56 y 57 ----------------
TESTS = r'''    /* 56: v1.5 · borrador puro para el Recetario */
    var ok56 = false, d56 = "";
    try {
      var b56 = raBuildBorrador({
        px: { initials: "J.P.", bed: "CAMA-ZZ9", age: 34, sex: "F", weight: 62, folio: "FOL-777" },
        items: [
          { name: "Amoxicilina/Ácido clavulánico 875/125 mg", group: "IV", sig: "1 tableta VO c/12h por 7 días", qty: 2, tags: [] },
          { name: "Tramadol 50 mg", group: "II", sig: "1 cápsula c/8h por 3 días", qty: "abc", tags: [] }
        ],
        dx: "Infección de vías urinarias", indic: "Acudir si hay fiebre.", allergies: "Penicilina, sulfa", egfr: 45, preg: "lact"
      });
      var j56 = JSON.stringify(b56);
      ok56 = !!b56 && b56.formato === "ra-receta-borrador" && b56.version === "1.0.0" && /^b_[A-Za-z0-9]{4,32}$/.test(b56.id) &&
        b56.origen.app === "urg" && b56.paciente.nombre === "J.P." && b56.paciente.edad === 34 && b56.paciente.sexo === "F" &&
        b56.paciente.pesoKg === 62 && b56.paciente.tfg === 45 && b56.paciente.lactancia === true && b56.paciente.embarazo === false &&
        b56.paciente.alergias.clases.indexOf("betalactamico_penicilina") >= 0 && b56.paciente.alergias.clases.indexOf("sulfonamida") >= 0 &&
        b56.items.length === 2 && b56.items[0].catId === "" && b56.items[0].gen.indexOf("Amoxicilina") === 0 && b56.items[0].cant === 2 &&
        b56.items[0].grupoOrigen === "" && b56.items[1].cant === 0 && b56.items[1].grupoOrigen === "II" &&
        b56.diagnostico.texto === "Infección de vías urinarias" && b56.indicaciones === "Acudir si hay fiebre." &&
        Array.isArray(b56.alertasOrigen) && b56.alertasOrigen.length >= 1 &&
        j56.indexOf("CAMA-ZZ9") < 0 && j56.indexOf("FOL-777") < 0 &&
        Date.parse(b56.expira) - Date.parse(b56.creado) === 600000;
      d56 = ok56 ? "borrador OK" : "borrador incorrecto";
    } catch (e56) { d56 = String(e56 && e56.message || e56); }
    check("56. v1.5: Emitir en Recetario — borrador ra-receta-borrador 1.0.0 (origen urg, iniciales, catId vacío, cant 0 si no es número, grupo II, alergias, sin cama/folio)", ok56, d56);

    /* 57: v1.5 · sin receta no hay envío; botón y hoja existen */
    var ok57 = false, d57 = "";
    try {
      var gp57 = { initials: "A.B.", age: 50, sex: "M", weight: 80 };
      var vacio57 = raBuildBorrador({ px: gp57, items: [], dx: "", indic: "", allergies: "", egfr: 90, preg: "no" });
      var libre57 = raBuildBorrador({ px: gp57, items: [{ name: "Paracetamol 500 mg", group: "IV", sig: "1 tab c/8h", qty: 1, tags: [] }], dx: "", indic: "", allergies: "Negadas", egfr: 90, preg: "no" });
      ok57 = vacio57 === null && raRecetarioEnabled([]) === false && raRecetarioEnabled([{ name: "", group: "IV", sig: "x", qty: 1 }]) === false &&
        raRecetarioEnabled([{ name: "Paracetamol", group: "IV", sig: "x", qty: 1 }]) === true &&
        !!libre57 && libre57.paciente.alergias.clases.length === 0 && libre57.paciente.alergias.texto === "" &&
        libre57.paciente.embarazo === false && libre57.paciente.lactancia === false &&
        !!$("btn-rx-recetario") && !!$("modal-receta-envio") && !!$("btn-receta-envio-send");
      d57 = ok57 ? "envío vacío bloqueado + hoja OK" : "falló envío vacío/hoja";
    } catch (e57) { d57 = String(e57 && e57.message || e57); }
    check("57. v1.5: Emitir en Recetario — sin medicamentos no hay borrador, sin alergias queda vacío y existen el botón y la hoja de confirmación", ok57, d57);

'''
rep('''    var passed = results.filter(function (r) { return r.pass; }).length;
    var summary = $("selftest-summary");''', TESTS + '''    var passed = results.filter(function (r) { return r.pass; }).length;
    var summary = $("selftest-summary");''')

# ---------------- sw.js ----------------
rep_sw("/* Urg Assist v1.4 — Service Worker", "/* Urg Assist v1.5 — Service Worker")
rep_sw('const CACHE_NAME = "urg-assist-v1.4";', 'const CACHE_NAME = "urg-assist-v1.5";')

# ---------------- escribir (todo pasó) ----------------
with io.open(IDX, "w", encoding="utf-8", newline="") as f:
    f.write(idx)
with io.open(SW, "w", encoding="utf-8", newline="") as f:
    f.write(sw)
print("OK: Urg Assist v1.5 aplicado")
