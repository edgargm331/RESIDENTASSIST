# -*- coding: utf-8 -*-
"""Parche Psiq Assist v1.13 -> v1.14: envio de nota al Expediente (62 pruebas)."""
import os
from _rx_pv import ROOT, rd, wr, rep, eol


def main():
    H = os.path.join(ROOT, "apps", "psiq", "index.html")
    W = os.path.join(ROOT, "apps", "psiq", "sw.js")

    raw_h = rd(H)
    h = raw_h.replace("\r\n", "\n")
    if 'id="btn-nota-expediente"' in h:
        print("Psiq ya tiene #btn-nota-expediente")
        return

    h = rep(h, "Psiq Assist v1.13 · Extensiones", "Psiq Assist v1.14 · Extensiones")
    h = rep(h, '<h1>Psiq Assist <span class="ver-chip"><span class="pill-pre">PSIQ · </span>v1.13</span></h1>', '<h1>Psiq Assist <span class="ver-chip"><span class="pill-pre">PSIQ · </span>v1.14</span></h1>')
    h = rep(h, '<div class="foot-name">Psiq Assist v1.13 · Resident Assist Ecosystem</div>', '<div class="foot-name">Psiq Assist v1.14 · Resident Assist Ecosystem</div>')
    h = rep(h, "Ejecutar 60 pruebas determinísticas", "Ejecutar 62 pruebas determinísticas")
    h = rep(h, '    const RA_PSIQ_VERSION = "1.12";', '    const RA_PSIQ_VERSION = "1.14";')

    anchor_btn = (
        '          <div class="btn-grid">\n'
        '            <button type="button" class="btn btn-secondary" id="btn-nota-next-nr">Siguiente pendiente <span class="nr-count hidden" id="nota-nr-badge">0</span></button>\n'
        '            <button type="button" class="btn btn-primary" id="btn-nota-copy"><svg class="ic"><use href="#i-copy"/></svg>Copiar nota</button>\n'
        '            <button type="button" class="btn btn-ghost-gold" id="btn-nota-save">Guardar historial</button>\n'
        '            <button type="button" class="btn btn-danger" id="btn-nota-clear">Limpiar nota</button>\n'
        '          </div>'
    )
    new_btn = anchor_btn + (
        '\n          <div class="btn-row no-print" style="margin-top:8px">\n'
        '            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg>Enviar al Expediente (Recetario)</button>\n'
        '          </div>'
    )
    h = rep(h, anchor_btn, new_btn)

    nota_js = r"""    const RA_NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";
    function raParsePsiqSignos(svTxt) {
      const t = String(svTxt || "");
      const m = (re) => { const r = t.match(re); return r ? String(r[1] || "").trim().slice(0, 20) : ""; };
      return {
        ta: m(/TA\s*:?\s*([0-9]+\s*\/\s*[0-9]+)/i),
        fc: m(/FC\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
        fr: m(/FR\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
        temp: m(/Temp?(?:eratura)?\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
        sat: m(/(?:SatO2?|SpO2?)\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
        glu: m(/Gluc(?:osa)?\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
        peso: m(/Peso\s*:?\s*([0-9]+(?:\.[0-9]+)?)/i),
        talla: ""
      };
    }
    function raBuildNotaInboxPayload() {
      const fi = getActiveFicha();
      const v = (id) => ($(id) ? String($(id).value || "").trim() : "");
      const pos = (x) => { const n = Number(x); return Number.isFinite(n) && n > 0 ? n : null; };
      const rawDx = v("n04-dx") || (fi ? String(fi.dx || "").trim() : "");
      const mCie = rawDx.match(/\s*\(([A-Z]\d{2}(?:\.[0-9A-Z])?)\)$/);
      const diagnostico = mCie ? rawDx.slice(0, mCie.index).trim() : rawDx;
      const cie10 = mCie ? mCie[1] : "";
      const subjetivo = v("nota-output") || v("nota-raw");
      const plan = v("n04-plan");
      if (!diagnostico && !subjetivo && !plan) return null;
      const nt = String((state && state.activeNoteType) || "").toLowerCase();
      const tipo = /evol/.test(nt) ? "Evolución" : (/urg/.test(nt) ? "Urgencias" : "Consulta externa");
      let rnd = "";
      try { const a = new Uint8Array(6); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36); }
      const now = Date.now();
      return {
        formato: "ra-nota-borrador",
        version: "1.0.0",
        id: "nb_" + rnd.slice(0, 12),
        creado: new Date(now).toISOString(),
        expira: new Date(now + RA_INBOX_TTL).toISOString(),
        origen: { app: "psiq", nombre: "Psiq Assist", version: RA_PSIQ_VERSION },
        paciente: {
          nombre: fi ? String(fi.ini || "").trim() : "",
          edad: pos(fi && fi.edad),
          sexo: fi && (fi.sexo === "F" || fi.sexo === "M") ? fi.sexo : ""
        },
        nota: {
          tipo,
          motivo: v("n04-motivo"),
          subjetivo,
          exploracion: "",
          diagnostico,
          cie10,
          plan,
          pronostico: v("n04-pronostico"),
          signos: raParsePsiqSignos(v("n04-sv"))
        }
      };
    }
    function raSendNotaToExpediente() {
      const b = raBuildNotaInboxPayload();
      if (!b) { showToast("Escribe al menos la evolución, diagnóstico o plan antes de enviar."); return; }
      const P = b.paciente, N = b.nota, li = (k, w) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(w) + "</li>";
      let h = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
      h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
        li("Nombre / iniciales", P.nombre || "(lo eliges en el Recetario)") +
        li("Tipo de nota", N.tipo) +
        li("Diagnóstico", (N.diagnostico || "--") + (N.cie10 ? " (" + N.cie10 + ")" : "")) + "</ul>";
      if (N.subjetivo) h += '<div class="mini-label" style="margin-top:12px;">Resumen</div><p class="cfg-help">' + escapeHtml(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
      $("receta-envio-body").innerHTML = h;
      const send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio"), ttl = $("receta-envio-title");
      const prevTtl = ttl ? ttl.innerHTML : "", prevSend = send ? send.textContent : "";
      if (ttl) ttl.innerHTML = '<svg class="ic gold"><use href="#i-shield"/></svg> Enviar nota al Expediente';
      if (send) send.textContent = "Enviar al Expediente";
      const done = () => {
        closeModal("modal-receta-envio");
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
      openModal("modal-receta-envio");
    }
"""
    h = rep(
        h,
        '    function renderRx() {\n',
        nota_js + '\n    function renderRx() {\n',
    )

    anchor_clear = '      $("btn-nota-save").addEventListener("click", () => saveToHistory("nota", $("nota-type-badge").textContent, $("nota-output").value));'
    h = rep(
        h,
        anchor_clear,
        anchor_clear + '\n      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);',
    )

    new_tests = r"""        ,
        ["61. v1.14 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
          const dxEl = $("n04-dx"), svEl = $("n04-sv"), plEl = $("n04-plan"), rawEl = $("nota-raw"), outEl = $("nota-output");
          const pDx = dxEl.value, pSv = svEl.value, pPl = plEl.value, pRaw = rawEl.value, pOut = outEl.value;
          const prevF = state.fichas, prevId = state.activeFichaId;
          try {
            dxEl.value = "Trastorno de pánico (F41.0)";
            svEl.value = "TA 120/76, FC 82, Temp 36.6";
            plEl.value = "ISRS + psicoterapia";
            rawEl.value = "Crisis de angustia autolimitada";
            outEl.value = "";
            const b = raBuildNotaInboxPayload();
            dxEl.value = ""; plEl.value = ""; rawEl.value = ""; outEl.value = ""; state.fichas = []; state.activeFichaId = null;
            const emptyRes = raBuildNotaInboxPayload();
            return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
              /^nb_/.test(b.id) && b.origen.app === "psiq" && b.nota.diagnostico === "Trastorno de pánico" &&
              b.nota.cie10 === "F41.0" && b.nota.signos.ta === "120/76" && b.nota.signos.fc === "82" &&
              (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
          } finally {
            dxEl.value = pDx; svEl.value = pSv; plEl.value = pPl; rawEl.value = pRaw; outEl.value = pOut;
            state.fichas = prevF; state.activeFichaId = prevId;
          }
        }],
        ["62. v1.14 Expediente: raSendNotaToExpediente abre #modal-receta-envio y cancela sin escribir sessionStorage", () => {
          const dxEl = $("n04-dx"), rawEl = $("nota-raw");
          const pDx = dxEl.value, pRaw = rawEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
          try {
            sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            dxEl.value = "Episodio depresivo moderado";
            rawEl.value = "Sin ideación autolítica referida";
            raSendNotaToExpediente();
            const m = $("modal-receta-envio");
            const isOpen = m.classList.contains("open");
            const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
            $("btn-receta-envio-cancel").click();
            const closed = !m.classList.contains("open");
            return isOpen && noWrite && closed;
          } finally {
            dxEl.value = pDx; rawEl.value = pRaw;
            if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
          }
        }]
"""
    anchor_t60 = (
        '            fTxt.includes("riesgo suicida") &&\n'
        '            fTxt.includes("nunca inferir");\n'
        '        }]\n'
        '      ];'
    )
    h = rep(
        h,
        anchor_t60,
        '            fTxt.includes("riesgo suicida") &&\n'
        '            fTxt.includes("nunca inferir");\n'
        '        }]' + new_tests + '      ];',
    )
    wr(H, eol(raw_h, h))

    raw_w = rd(W)
    w = raw_w.replace("\r\n", "\n")
    w = rep(w, "Psiq Assist v1.13", "Psiq Assist v1.14")
    w = rep(w, 'const CACHE_NAME = "psiq-assist-v1.13";', 'const CACHE_NAME = "psiq-assist-v1.14";')
    wr(W, eol(raw_w, w))
    print("OK psiq v1.14 (62 pruebas)")


if __name__ == "__main__":
    main()
