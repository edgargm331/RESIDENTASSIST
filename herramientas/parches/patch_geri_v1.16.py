# -*- coding: utf-8 -*-
"""Parche Geri Assist v1.15 -> v1.16: envio de nota al Expediente (67 pruebas)."""
import os
from _rx_pv import ROOT, rd, wr, rep, eol


def main():
    H = os.path.join(ROOT, "apps", "geri", "index.html")
    W = os.path.join(ROOT, "apps", "geri", "sw.js")

    raw_h = rd(H)
    h = raw_h.replace("\r\n", "\n")
    if 'id="btn-nota-expediente"' in h:
        print("Geri ya tiene #btn-nota-expediente")
        return

    h = rep(h, "Geri Assist v1.15 · Arquitectura Base44", "Geri Assist v1.16 · Arquitectura Base44")
    h = rep(h, '<h1>Geri Assist <span class="ver-chip"><span class="pill-pre">GERI · </span>v1.15</span></h1>', '<h1>Geri Assist <span class="ver-chip"><span class="pill-pre">GERI · </span>v1.16</span></h1>')
    h = rep(h, '<p class="foot-name">Geri Assist v1.15 · Resident Assist (residentassist.app)</p>', '<p class="foot-name">Geri Assist v1.16 · Resident Assist (residentassist.app)</p>')
    h = rep(h, "Autodiagnóstico Clínico Determinístico (65 pruebas)", "Autodiagnóstico Clínico Determinístico (67 pruebas)")
    h = rep(h, '    const RA_APP_VERSION = "1.14";', '    const RA_APP_VERSION = "1.16";')

    anchor_btn = (
        '          <div class="btn-row">\n'
        '            <button type="button" class="btn btn-secondary btn-block" id="btn-nota-print"><svg class="ic"><use href="#i-print"/></svg> Imprimir nota</button>\n'
        '          </div>'
    )
    new_btn = anchor_btn + (
        '\n          <div class="btn-row no-print" style="margin-top:8px">\n'
        '            <button type="button" class="btn btn-ghost-gold btn-block btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg> Enviar al Expediente (Recetario)</button>\n'
        '          </div>'
    )
    h = rep(h, anchor_btn, new_btn)

    nota_js = r"""    const RA_NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";
    function raBuildNotaInboxPayload() {
      const fi = getActivePx();
      const v = (id) => ($(id) ? String($(id).value || "").trim() : "");
      const pos = (x) => { const n = Number(x); return Number.isFinite(n) && n > 0 ? n : null; };
      const rawDx = v("n-dx") || (fi && fi.dx ? String(fi.dx).trim() : "");
      const mCie = rawDx.match(/\s*\(([A-Z]\d{2}(?:\.[0-9A-Z])?)\)$/);
      const diagnostico = mCie ? rawDx.slice(0, mCie.index).trim() : rawDx;
      const cie10 = mCie ? mCie[1] : "";
      const subjetivo = v("nota-output") || v("nota-input");
      const exploracion = v("n-ef");
      const plan = v("n-plan");
      if (!diagnostico && !subjetivo && !exploracion && !plan) return null;
      const nt = String((state && state.activeNoteType) || "").toLowerCase();
      const tipo = /evol|reval/.test(nt) ? "Evolución" : (/urg/.test(nt) ? "Urgencias" : "Consulta externa");
      let rnd = "";
      try { const a = new Uint8Array(6); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36); }
      const now = Date.now();
      return {
        formato: "ra-nota-borrador",
        version: "1.0.0",
        id: "nb_" + rnd.slice(0, 12),
        creado: new Date(now).toISOString(),
        expira: new Date(now + RA_INBOX_TTL).toISOString(),
        origen: { app: "geri", nombre: "Geri Assist", version: RA_APP_VERSION },
        paciente: {
          nombre: fi ? String(fi.ini || "").trim() : "",
          edad: pos(fi && fi.edad),
          sexo: fi && (fi.sexo === "F" || fi.sexo === "M") ? fi.sexo : "",
          pesoKg: pos(fi && fi.peso)
        },
        nota: {
          tipo,
          motivo: "",
          subjetivo,
          exploracion,
          diagnostico,
          cie10,
          plan,
          pronostico: "",
          signos: {
            ta: v("n-ta"), fc: v("n-fc"), fr: v("n-fr"), temp: v("n-temp"),
            sat: v("n-spo2"), glu: v("n-glu"),
            peso: fi && fi.peso ? String(fi.peso) : "", talla: ""
          }
        }
      };
    }
    function raSendNotaToExpediente() {
      const b = raBuildNotaInboxPayload();
      if (!b) { showToast("Escribe al menos la evolución, diagnóstico o plan antes de enviar."); return; }
      const P = b.paciente, N = b.nota, li = (k, w) => "<li><strong>" + escHtml(k) + ":</strong> " + escHtml(w) + "</li>";
      let h = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
      h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
        li("Nombre / iniciales", P.nombre || "(lo eliges en el Recetario)") +
        li("Tipo de nota", N.tipo) +
        li("Diagnóstico", (N.diagnostico || "--") + (N.cie10 ? " (" + N.cie10 + ")" : "")) + "</ul>";
      if (N.subjetivo) h += '<div class="mini-label">Resumen</div><p class="cfg-help">' + escHtml(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
      $("receta-envio-body").innerHTML = h;
      const m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio"), ttl = $("receta-envio-title");
      const prevTtl = ttl ? ttl.innerHTML : "", prevSend = send ? send.textContent : "";
      if (ttl) ttl.innerHTML = '<svg class="ic gold"><use href="#i-shield"/></svg> Enviar nota al Expediente';
      if (send) send.textContent = "Enviar al Expediente";
      const done = () => {
        m.classList.remove("open");
        if (ttl && prevTtl) ttl.innerHTML = prevTtl;
        if (send && prevSend) send.textContent = prevSend;
        send.onclick = null; cancel.onclick = null; x.onclick = null;
      };
      send.onclick = () => {
        try { sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(b)); }
        catch (_) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
        done();
        location.href = "../receta/#importar-nota";
      };
      cancel.onclick = done; x.onclick = done;
      m.classList.add("open");
    }
"""
    h = rep(
        h,
        '    // =========================================================================\n    // 10. PESTAÑA 4: 8 NOTAS',
        nota_js + '\n    // =========================================================================\n    // 10. PESTAÑA 4: 8 NOTAS',
    )

    h = rep(
        h,
        '      $("btn-nota-print").addEventListener("click", () => printSheetText($("nota-output").value));',
        '      $("btn-nota-print").addEventListener("click", () => printSheetText($("nota-output").value));\n      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);',
    )

    new_tests = r"""        ,
        ["66. v1.16 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
          const dxEl = $("n-dx"), taEl = $("n-ta"), fcEl = $("n-fc"), plEl = $("n-plan"), inEl = $("nota-input"), outEl = $("nota-output"), efEl = $("n-ef");
          const pDx = dxEl.value, pTa = taEl.value, pFc = fcEl.value, pPl = plEl.value, pIn = inEl.value, pOut = outEl.value, pEf = efEl.value;
          const prevL = state.pxList, prevId = state.pxActiveId;
          try {
            dxEl.value = "Delirium hipoactivo (F05.9)";
            taEl.value = "128/74"; fcEl.value = "78";
            inEl.value = "Somnolencia vespertina"; outEl.value = ""; efEl.value = "";
            plEl.value = "Medidas no farmacológicas HELP";
            const b = raBuildNotaInboxPayload();
            dxEl.value = ""; inEl.value = ""; plEl.value = ""; state.pxList = []; state.pxActiveId = null;
            const emptyRes = raBuildNotaInboxPayload();
            return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
              /^nb_/.test(b.id) && b.origen.app === "geri" && b.nota.diagnostico === "Delirium hipoactivo" &&
              b.nota.cie10 === "F05.9" && b.nota.signos.ta === "128/74" && b.nota.signos.fc === "78" &&
              (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
          } finally {
            dxEl.value = pDx; taEl.value = pTa; fcEl.value = pFc; plEl.value = pPl; inEl.value = pIn; outEl.value = pOut; efEl.value = pEf;
            state.pxList = prevL; state.pxActiveId = prevId;
          }
        }],
        ["67. v1.16 Expediente: raSendNotaToExpediente abre #modal-receta-envio y cancela sin escribir sessionStorage", () => {
          const dxEl = $("n-dx"), inEl = $("nota-input");
          const pDx = dxEl.value, pIn = inEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
          try {
            sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            dxEl.value = "Fragilidad clínica";
            inEl.value = "Valoración geriátrica integral";
            raSendNotaToExpediente();
            const m = $("modal-receta-envio");
            const isOpen = m.classList.contains("open");
            const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
            $("btn-receta-envio-cancel").click();
            const closed = !m.classList.contains("open");
            return isOpen && noWrite && closed;
          } finally {
            dxEl.value = pDx; inEl.value = pIn;
            if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
          }
        }]
"""
    anchor_t65 = (
        '          return GERI_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("parkinson") && rTxt.includes("haloperidol") && fTxt.includes("beers");\n'
        '        }]\n'
        '      ];'
    )
    h = rep(
        h,
        anchor_t65,
        '          return GERI_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("parkinson") && rTxt.includes("haloperidol") && fTxt.includes("beers");\n'
        '        }]' + new_tests + '      ];',
    )
    wr(H, eol(raw_h, h))

    raw_w = rd(W)
    w = raw_w.replace("\r\n", "\n")
    w = rep(w, "Geri Assist v1.15", "Geri Assist v1.16")
    w = rep(w, 'const CACHE_NAME = "geri-assist-v1.15";', 'const CACHE_NAME = "geri-assist-v1.16";')
    wr(W, eol(raw_w, w))
    print("OK geri v1.16 (67 pruebas)")


if __name__ == "__main__":
    main()
