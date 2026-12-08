# -*- coding: utf-8 -*-
"""Parche Urg Assist v1.12 -> v1.13: envio de nota al Expediente en ES5 puro (69 pruebas)."""
import os
from _rx_pv import ROOT, rd, wr, rep, eol


def main():
    H = os.path.join(ROOT, "apps", "urg", "index.html")
    W = os.path.join(ROOT, "apps", "urg", "sw.js")

    raw_h = rd(H)
    h = raw_h.replace("\r\n", "\n")
    if 'id="btn-nota-expediente"' in h:
        print("Urg ya tiene #btn-nota-expediente")
        return

    h = rep(h, "<strong>Urg Assist v1.12 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.13 · Motor determinístico offline</strong>")
    h = rep(h, "<strong>Urg Assist v1.12</strong>", "<strong>Urg Assist v1.13</strong>")
    h = rep(h, '<span class="ver-chip">Urg v1.12</span>', '<span class="ver-chip">Urg v1.13</span>')
    h = rep(h, "Autodiagnóstico Clínico Determinístico (67 pruebas)", "Autodiagnóstico Clínico Determinístico (69 pruebas)")

    anchor_btn = (
        '              <button type="button" class="btn btn-secondary btn-sm" id="btn-note-save"><svg class="ic"><use href="#i-save"/></svg> Guardar historial</button>\n'
        '              <button type="button" class="btn btn-danger btn-sm" id="btn-note-clear"><svg class="ic"><use href="#i-trash"/></svg> Limpiar</button>\n'
        '            </div>'
    )
    new_btn = anchor_btn + (
        '\n            <div class="btn-row no-print">\n'
        '              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg> Enviar al Expediente (Recetario)</button>\n'
        '            </div>'
    )
    h = rep(h, anchor_btn, new_btn)

    # ES5 estricto: var y function únicamente
    nota_js = r"""  var RA_NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";
  function raParseUrgSignos(svTxt) {
    var t = String(svTxt || "");
    function pick(re) {
      var m = t.match(re);
      return m ? String(m[1] || "").trim().slice(0, 20) : "";
    }
    return {
      ta: pick(/TA\s*:?\s*([0-9]+\s*\/\s*[0-9]+)/i),
      fc: pick(/FC\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
      fr: pick(/FR\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
      temp: pick(/T(?:emp)?\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
      sat: pick(/(?:SpO2?|SatO2?)\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
      glu: pick(/Gluc(?:osa)?\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
      peso: "",
      talla: ""
    };
  }
  function raBuildNotaInboxPayload() {
    var px = getActivePatient();
    function val(id) {
      var el = $(id);
      return el ? String(el.value || "").trim() : "";
    }
    function pos(v) { var n = Number(v); return isFinite(n) && n > 0 ? n : null; }
    var rawDx = val("note-dx") || (px && px.dx ? String(px.dx).trim() : "");
    var mCie = rawDx.match(/\s*\(([A-Z]\d{2}(?:\.[0-9A-Z])?)\)$/);
    var diagnostico = mCie ? rawDx.slice(0, mCie.index).trim() : rawDx;
    var cie10 = mCie ? mCie[1] : "";
    var hpi = val("note-hpi");
    var exam = val("note-exam");
    var res = val("note-results");
    var out = val("note-final-text");
    var subjetivo = out || hpi || res;
    var plan = val("note-plan");
    if (!diagnostico && !subjetivo && !exam && !plan) return null;
    var rnd = "";
    try {
      var a = new Uint8Array(6);
      crypto.getRandomValues(a);
      for (var k = 0; k < a.length; k++) rnd += (a[k] % 36).toString(36);
    } catch (e) { rnd = Date.now().toString(36); }
    var now = Date.now();
    return {
      formato: "ra-nota-borrador",
      version: "1.0.0",
      id: "nb_" + rnd.slice(0, 12),
      creado: new Date(now).toISOString(),
      expira: new Date(now + RA_INBOX_TTL).toISOString(),
      origen: { app: "urg", nombre: "Urg Assist", version: APP_VERSION },
      paciente: {
        nombre: px ? String(px.initials || "").trim() : "",
        edad: pos(px && px.age),
        sexo: px && (px.sex === "F" || px.sex === "M") ? px.sex : ""
      },
      nota: {
        tipo: "Urgencias",
        motivo: "",
        subjetivo: subjetivo,
        exploracion: exam,
        diagnostico: diagnostico,
        cie10: cie10,
        plan: plan,
        pronostico: val("note-prog"),
        signos: raParseUrgSignos(val("note-vitals"))
      }
    };
  }
  function raSendNotaToExpediente() {
    var b = raBuildNotaInboxPayload();
    if (!b) { showToast("Escribe al menos el padecimiento, diagnóstico o plan antes de enviar."); return; }
    var P = b.paciente, N = b.nota;
    function li(k, w) { return "<li><strong>" + esc(k) + ":</strong> " + esc(w) + "</li>"; }
    var h = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
    h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
      li("Nombre / iniciales", P.nombre || "(lo eliges en el Recetario)") +
      li("Tipo de nota", N.tipo) +
      li("Diagnóstico", (N.diagnostico || "--") + (N.cie10 ? " (" + N.cie10 + ")" : "")) + "</ul>";
    if (N.subjetivo) h += '<div class="mini-label" style="margin-top:12px;">Resumen</div><p class="cfg-help">' + esc(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
    $("receta-envio-body").innerHTML = h;
    var m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio"), ttl = $("receta-envio-title");
    var prevTtl = ttl ? ttl.innerHTML : "", prevSend = send ? send.textContent : "";
    if (ttl) ttl.innerHTML = '<svg class="ic gold"><use href="#i-shield"/></svg> Enviar nota al Expediente';
    if (send) send.textContent = "Enviar al Expediente";
    function done() {
      m.classList.remove("open");
      if (ttl && prevTtl) ttl.innerHTML = prevTtl;
      if (send && prevSend) send.textContent = prevSend;
      send.onclick = null; cancel.onclick = null; x.onclick = null;
    }
    send.onclick = function () {
      try { sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(b)); }
      catch (e) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
      done();
      location.href = "../receta/#importar-nota";
    };
    cancel.onclick = done; x.onclick = done;
    m.classList.add("open");
  }
"""
    h = rep(
        h,
        '  /* =========================================================================\n   * 8. PESTAÑA 4 — 8 NOTAS',
        nota_js + '\n  /* =========================================================================\n   * 8. PESTAÑA 4 — 8 NOTAS',
    )

    h = rep(
        h,
        '    $("btn-run-selftest").addEventListener("click", function () {',
        '    $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);\n\n    $("btn-run-selftest").addEventListener("click", function () {',
    )

    new_tests = r"""
    check("68. v1.13 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador en ES5", (function () {
      var dxEl = $("note-dx"), svEl = $("note-vitals"), hpiEl = $("note-hpi"), outEl = $("note-final-text"), exEl = $("note-exam"), plEl = $("note-plan");
      var pDx = dxEl.value, pSv = svEl.value, pHpi = hpiEl.value, pOut = outEl.value, pEx = exEl.value, pPl = plEl.value;
      var prevPxs = state.patients, prevId = state.activePxId;
      try {
        dxEl.value = "Cetoacidosis diabética (E10.1)";
        svEl.value = "TA 98/64, FC 116, SpO2 97";
        hpiEl.value = "Polidipsia y dolor abdominal de 24 h";
        outEl.value = ""; exEl.value = ""; plEl.value = "";
        var b = raBuildNotaInboxPayload();
        dxEl.value = ""; svEl.value = ""; hpiEl.value = ""; state.patients = []; state.activePxId = null;
        var emptyRes = raBuildNotaInboxPayload();
        return !!$("btn-nota-expediente") && !!b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
          /^nb_/.test(b.id) && b.origen.app === "urg" && b.nota.tipo === "Urgencias" &&
          b.nota.diagnostico === "Cetoacidosis diabética" && b.nota.cie10 === "E10.1" &&
          b.nota.signos.ta === "98/64" && b.nota.signos.fc === "116" &&
          (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
      } finally {
        dxEl.value = pDx; svEl.value = pSv; hpiEl.value = pHpi; outEl.value = pOut; exEl.value = pEx; plEl.value = pPl;
        state.patients = prevPxs; state.activePxId = prevId;
      }
    })(), "");

    check("69. v1.13 Expediente: raSendNotaToExpediente abre #modal-receta-envio y cancela sin escribir sessionStorage", (function () {
      var dxEl = $("note-dx"), hpiEl = $("note-hpi");
      var pDx = dxEl.value, pHpi = hpiEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
      try {
        sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        dxEl.value = "Crisis hipertensiva";
        hpiEl.value = "TA 190/110 en triage";
        raSendNotaToExpediente();
        var m = $("modal-receta-envio");
        var isOpen = m.classList.contains("open");
        var noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
        $("btn-receta-envio-cancel").click();
        var closed = !m.classList.contains("open");
        return isOpen && noWrite && closed;
      } finally {
        dxEl.value = pDx; hpiEl.value = pHpi;
        if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
      }
    })(), "");
"""
    anchor_t67 = (
        '      } catch (e) { return false; }\n'
        '    })(), "");\n\n'
        '    var passed = results.filter'
    )
    h = rep(
        h,
        anchor_t67,
        '      } catch (e) { return false; }\n'
        '    })(), "");\n' + new_tests + '\n    var passed = results.filter',
    )
    wr(H, eol(raw_h, h))

    raw_w = rd(W)
    w = raw_w.replace("\r\n", "\n")
    w = rep(w, "Urg Assist v1.12", "Urg Assist v1.13")
    w = rep(w, 'const CACHE_NAME = "urg-assist-v1.12";', 'const CACHE_NAME = "urg-assist-v1.13";')
    wr(W, eol(raw_w, w))
    print("OK urg v1.13 (69 pruebas)")


if __name__ == "__main__":
    main()
