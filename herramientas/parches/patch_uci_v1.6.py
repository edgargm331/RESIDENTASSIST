# -*- coding: utf-8 -*-
"""Parche UCI Assist v1.5 -> v1.6: envio de nota clinica al Expediente (85 pruebas)."""
import os
from _rx_pv import ROOT, rd, wr, rep, eol


def main():
    H = os.path.join(ROOT, "apps", "uci", "index.html")
    W = os.path.join(ROOT, "apps", "uci", "sw.js")

    raw_h = rd(H)
    h = raw_h.replace("\r\n", "\n")
    if 'id="btn-nota-expediente"' in h:
        print("UCI ya tiene #btn-nota-expediente")
        return

    h = rep(h, "UCI Assist v1.5 · Tema", "UCI Assist v1.6 · Tema")
    h = rep(h, '<span class="spec-pill">UCI · v1.5</span>', '<span class="spec-pill">UCI · v1.6</span>')
    h = rep(h, "<strong>UCI Assist v1.5</strong>", "<strong>UCI Assist v1.6</strong>")
    h = rep(h, "Ajustes · UCI Assist v1.5", "Ajustes · UCI Assist v1.6")
    h = rep(h, 'version: "1.5"', 'version: "1.6"')
    h = rep(h, "Autodiagnóstico determinístico (83 pruebas)", "Autodiagnóstico determinístico (85 pruebas)")
    h = rep(h, "Ejecutar pruebas (83)", "Ejecutar pruebas (85)")

    # Boton Enviar al Expediente en Notas
    h = rep(
        h,
        '            <button type="button" class="btn btn-secondary" id="btn-nota-print"><svg class="ic gold"><use href="#i-printer"/></svg>Imprimir / PDF</button>\n'
        '          </div>',
        '            <button type="button" class="btn btn-secondary" id="btn-nota-print"><svg class="ic gold"><use href="#i-printer"/></svg>Imprimir / PDF</button>\n'
        '          </div>\n'
        '          <div class="btn-row no-print" style="margin-top:8px">\n'
        '            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>\n'
        '          </div>',
    )

    # Modal propio #modal-nota-envio (UCI no tiene Recetario de medicamentos)
    modal_anchor = '  <!-- MODAL CONFIRMACIÓN PROPIO (REEMPLAZA window.confirm) -->'
    modal_html = (
        '  <!-- MODAL ENVÍO DE NOTA AL EXPEDIENTE (v1.6) -->\n'
        '  <div class="modal-backdrop" id="modal-nota-envio">\n'
        '    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="nota-envio-title">\n'
        '      <div class="modal-grab"></div>\n'
        '      <div class="modal-head"><h3 id="nota-envio-title"><svg class="ic gold"><use href="#i-shield"/></svg> Enviar nota al Expediente</h3><button type="button" class="icon-round" id="btn-close-nota-envio" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>\n'
        '      <div id="nota-envio-body"></div>\n'
        '      <div class="btn-duo" style="margin-top:14px">\n'
        '        <button type="button" class="btn btn-secondary" id="btn-nota-envio-cancel">Cancelar</button>\n'
        '        <button type="button" class="btn btn-primary" id="btn-nota-envio-send">Enviar al Expediente</button>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n\n'
    )
    h = rep(h, modal_anchor, modal_html + modal_anchor)

    nota_js = r"""      const RA_NOTA_INBOX_KEY = "ra_v1_receta" + "_nota_inbox";
      const RA_NOTA_INBOX_TTL = 10 * 60 * 1000;
      function raBuildNotaInboxPayload() {
        const f = getActiveFicha();
        const v = (id) => ($(id) ? String($(id).value || "").trim() : "");
        const pos = (x) => { const n = Number(x); return Number.isFinite(n) && n > 0 ? n : null; };
        const rawDx = v("nota-dx") || (f && f.dx ? String(f.dx).trim() : "");
        const mCie = rawDx.match(/\s*\(([A-Z]\d{2}(?:\.[0-9A-Z])?)\)$/);
        const diagnostico = mCie ? rawDx.slice(0, mCie.index).trim() : rawDx;
        const cie10 = mCie ? mCie[1] : "";
        const bodyRaw = v("nota-output") || v("nota-input");
        const subjetivo = $("nota-expand-jerga") && $("nota-expand-jerga").checked && bodyRaw === v("nota-input")
          ? expandGlossary(bodyRaw) : bodyRaw;
        if (!diagnostico && !subjetivo) return null;
        const tMap = { "Evolución": "Evolución", "Urgencias": "Urgencias", "Procedimiento": "Procedimiento" };
        const tipo = tMap[activeNotaTipo] || "Evolución";
        const now = Date.now(), rb = new Uint8Array(6);
        try { crypto.getRandomValues(rb); } catch (_) { rb.forEach((_, i) => { rb[i] = Math.floor(Math.random() * 256); }); }
        return {
          formato: "ra-nota-borrador",
          version: "1.0.0",
          id: "nb_" + Array.from(rb, (b) => b.toString(36).padStart(2, "0")).join("").slice(0, 10),
          creado: new Date(now).toISOString(),
          expira: new Date(now + RA_NOTA_INBOX_TTL).toISOString(),
          origen: { app: "uci", nombre: "UCI Assist", version: APP_META.version },
          paciente: {
            nombre: f ? String(f.nombre || "").trim() : "",
            edad: pos(f && f.edad),
            sexo: f && (f.sexo === "F" || f.sexo === "M") ? f.sexo : "",
            pesoKg: pos(f && f.peso),
            tallaCm: pos(f && f.talla)
          },
          nota: {
            tipo,
            motivo: "",
            subjetivo,
            exploracion: "",
            diagnostico,
            cie10,
            plan: "",
            pronostico: v("nota-pron"),
            signos: {
              ta: v("nv-ta"), fc: v("nv-fc"), fr: v("nv-fr"), temp: v("nv-temp"),
              sat: v("nv-spo2"), glu: v("nv-glu"),
              peso: f && f.peso ? String(f.peso) : "", talla: f && f.talla ? String(f.talla) : ""
            }
          }
        };
      }
      function raSendNotaToExpediente() {
        const b = raBuildNotaInboxPayload();
        if (!b) { showToast("Escribe al menos la evolución o diagnóstico antes de enviar."); return; }
        const P = b.paciente, N = b.nota, li = (k, w) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(w) + "</li>";
        let html = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
        html += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
          li("Nombre", P.nombre || "(lo eliges en el Recetario)") +
          li("Tipo de nota", N.tipo) +
          li("Diagnóstico", (N.diagnostico || "--") + (N.cie10 ? " (" + N.cie10 + ")" : "")) + "</ul>";
        if (N.subjetivo) html += '<div class="mini-label">Resumen</div><p class="cfg-help">' + escapeHtml(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
        $("nota-envio-body").innerHTML = html;
        const m = $("modal-nota-envio"), send = $("btn-nota-envio-send"), cancel = $("btn-nota-envio-cancel"), x = $("btn-close-nota-envio");
        const done = () => { m.classList.remove("open"); send.onclick = null; cancel.onclick = null; x.onclick = null; };
        send.onclick = () => {
          try { sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(b)); }
          catch (_) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
          done();
          location.href = "../receta/#importar-nota";
        };
        cancel.onclick = done; x.onclick = done;
        m.classList.add("open");
      }
      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);
"""
    h = rep(
        h,
        '      $("btn-nota-print").addEventListener("click", () => { const t = $("nota-output").value.trim(); if (t) printFormattedDocument("Nota Médica", t); });\n',
        '      $("btn-nota-print").addEventListener("click", () => { const t = $("nota-output").value.trim(); if (t) printFormattedDocument("Nota Médica", t); });\n' + nota_js,
    )

    # Ajustar prueba de aislamiento "Sin Recetario" para mantener prohibido ra_v1_receta_inbox pero permitir nota inbox
    h = rep(
        h,
        '            const src = Array.from(document.scripts).map((s) => s.textContent).join("\\n"), ses = "session" + "Storage", inbox = "ra_v1_receta" + "_inbox";\n'
        '            return typeof raSendToRecetario === "undefined" && typeof raBuildBorrador === "undefined" && sessionStorage.getItem(inbox) === null && src.indexOf(ses + ".setItem") === -1 && src.indexOf(inbox) === -1 && !document.getElementById("btn-receta-recetario") && !document.getElementById("tab-rx");',
        '            const src = Array.from(document.scripts).map((s) => s.textContent).join("\\n"), inbox = "ra_v1_receta" + "_inbox";\n'
        '            return typeof raSendToRecetario === "undefined" && typeof raBuildBorrador === "undefined" && sessionStorage.getItem(inbox) === null && src.indexOf(inbox) === -1 && !document.getElementById("btn-receta-recetario") && !document.getElementById("tab-rx");',
    )

    new_tests = r"""          ["v1.6 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador sin tocar recetas", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input"), taEl = $("nv-ta"), fcEl = $("nv-fc");
            const pDx = dxEl.value, pIn = inEl.value, pTa = taEl.value, pFc = fcEl.value;
            const sF = fichas, sA = activeFichaId;
            try {
              dxEl.value = "Choque séptico en resolución (R57.2)";
              inEl.value = "Destete paulatino de norepinefrina";
              taEl.value = "112/72"; fcEl.value = "86";
              const b = raBuildNotaInboxPayload();
              dxEl.value = ""; inEl.value = ""; $("nota-output").value = ""; activeFichaId = null;
              const emptyRes = raBuildNotaInboxPayload();
              return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
                /^nb_/.test(b.id) && b.origen.app === "uci" && b.nota.diagnostico === "Choque séptico en resolución" &&
                b.nota.cie10 === "R57.2" && b.nota.signos.ta === "112/72" && b.nota.signos.fc === "86" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_NOTA_INBOX_TTL && emptyRes === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
              fichas = sF; activeFichaId = sA;
            }
          }],
          ["v1.6 Expediente: raSendNotaToExpediente abre #modal-nota-envio y cancela sin escribir sessionStorage", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input");
            const pDx = dxEl.value, pIn = inEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
            try {
              sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              dxEl.value = "Ventilación mecánica invasiva";
              inEl.value = "Modo AC/VC estable";
              raSendNotaToExpediente();
              const isOpen = $("modal-nota-envio").classList.contains("open");
              const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
              $("btn-nota-envio-cancel").click();
              const closed = !$("modal-nota-envio").classList.contains("open");
              return isOpen && noWrite && closed;
            } finally {
              dxEl.value = pDx; inEl.value = pIn;
              if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
            }
          }],
"""
    h = rep(
        h,
        '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n',
        '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n' + new_tests,
    )
    wr(H, eol(raw_h, h))

    raw_w = rd(W)
    w = raw_w.replace("\r\n", "\n")
    w = rep(w, "UCI Assist v1.5", "UCI Assist v1.6")
    w = rep(w, 'const CACHE_NAME = "uci-assist-v1.5";', 'const CACHE_NAME = "uci-assist-v1.6";')
    wr(W, eol(raw_w, w))
    print("OK uci v1.6 (85 pruebas)")


if __name__ == "__main__":
    main()
