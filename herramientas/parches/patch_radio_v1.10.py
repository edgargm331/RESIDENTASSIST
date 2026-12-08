# -*- coding: utf-8 -*-
"""Parche Radio Assist v1.9 -> v1.10: enviar informe radiologico al Expediente (64 pruebas)."""
import os
from _rx_pv import ROOT, rd, wr, rep, eol


def main():
    H = os.path.join(ROOT, "apps", "radio", "index.html")
    W = os.path.join(ROOT, "apps", "radio", "sw.js")

    raw_h = rd(H)
    h = raw_h.replace("\r\n", "\n")
    if 'id="btn-nota-expediente"' in h:
        print("Radio ya tiene #btn-nota-expediente")
        return

    h = rep(h, "Radio Assist v1.9 · Tema", "Radio Assist v1.10 · Tema")
    h = rep(h, '<span class="spec-pill"><span class="pill-pre">RAD · </span>v1.9</span>', '<span class="spec-pill"><span class="pill-pre">RAD · </span>v1.10</span>')
    h = rep(h, "<strong>Radio Assist v1.9</strong>", "<strong>Radio Assist v1.10</strong>")
    h = rep(h, "Ajustes · Radio Assist v1.9", "Ajustes · Radio Assist v1.10")
    h = rep(h, 'version: "1.9"', 'version: "1.10"')
    h = rep(h, "Autodiagnóstico determinístico (62 pruebas)", "Autodiagnóstico determinístico (64 pruebas)")
    h = rep(h, "Ejecutar pruebas (62)", "Ejecutar pruebas (64)")

    # Boton en #calc-informe
    anchor_btn = (
        '            <div class="btn-duo" style="margin-top:10px">\n'
        '              <button type="button" class="btn btn-primary btn-lg" id="btn-radio-inf-copy"><svg class="ic"><use href="#i-clip"/></svg>Copiar informe</button>\n'
        '              <button type="button" class="btn btn-secondary btn-lg" id="btn-radio-inf-save"><svg class="ic"><use href="#i-save"/></svg>Guardar en historial</button>\n'
        '            </div>'
    )
    new_btn = anchor_btn + (
        '\n            <div class="btn-row no-print" style="margin-top:8px">\n'
        '              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar informe al Expediente</button>\n'
        '            </div>'
    )
    h = rep(h, anchor_btn, new_btn)

    # Modal #modal-nota-envio
    modal_anchor = '  <!-- MODAL CONFIRMACIÓN PROPIO (REEMPLAZA window.confirm) -->'
    modal_html = (
        '  <!-- MODAL ENVÍO DE INFORME AL EXPEDIENTE (v1.10) -->\n'
        '  <div class="modal-backdrop" id="modal-nota-envio">\n'
        '    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="nota-envio-title">\n'
        '      <div class="modal-grab"></div>\n'
        '      <div class="modal-head"><h3 id="nota-envio-title"><svg class="ic gold"><use href="#i-shield"/></svg> Enviar informe al Expediente</h3><button type="button" class="icon-round" id="btn-close-nota-envio" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>\n'
        '      <div id="nota-envio-body"></div>\n'
        '      <div class="btn-duo" style="margin-top:14px">\n'
        '        <button type="button" class="btn btn-secondary" id="btn-nota-envio-cancel">Cancelar</button>\n'
        '        <button type="button" class="btn btn-primary" id="btn-nota-envio-send">Enviar al Expediente</button>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n\n'
    )
    h = rep(h, modal_anchor, modal_html + modal_anchor)

    radio_js = r"""      const RA_NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";
      const RA_NOTA_INBOX_TTL = 10 * 60 * 1000;
      function raBuildNotaInboxPayload() {
        const f = getActiveFicha();
        const pos = (x) => { const n = Number(x); return Number.isFinite(n) && n > 0 ? n : null; };
        const txt = $("radio-informe-input") ? String($("radio-informe-input").value || "").trim() : "";
        const rawDx = f && f.dx ? String(f.dx).trim() : "";
        let imp = "";
        const mImp = txt.match(/(?:IMPRESI[ÓO]N(?:\s+DIAGN[ÓO]STICA)?|CONCLUSI[ÓO]N)\s*:\s*([^\n]+)/i);
        if (mImp) imp = mImp[1].trim();
        const diagnostico = (imp || rawDx || (txt ? "Informe radiológico" : "")).slice(0, 280);
        if (!txt && !diagnostico) return null;
        const now = Date.now(), rb = new Uint8Array(6);
        try { crypto.getRandomValues(rb); } catch (_) { rb.forEach((_, i) => { rb[i] = Math.floor(Math.random() * 256); }); }
        return {
          formato: "ra-nota-borrador",
          version: "1.0.0",
          id: "nb_" + Array.from(rb, (b) => b.toString(36).padStart(2, "0")).join("").slice(0, 10),
          creado: new Date(now).toISOString(),
          expira: new Date(now + RA_NOTA_INBOX_TTL).toISOString(),
          origen: { app: "radio", nombre: "Radio Assist", version: APP_META.version },
          paciente: {
            nombre: f ? String(f.nombre || "").trim() : "",
            edad: pos(f && f.edad),
            sexo: f && (f.sexo === "F" || f.sexo === "M") ? f.sexo : "",
            pesoKg: pos(f && f.peso),
            tallaCm: pos(f && f.talla)
          },
          nota: {
            tipo: "Procedimiento",
            motivo: "Informe de imagenología",
            subjetivo: txt,
            exploracion: "",
            diagnostico,
            cie10: "",
            plan: "",
            pronostico: "",
            signos: {
              ta: "", fc: "", fr: "", temp: "", sat: "", glu: "",
              peso: f && f.peso ? String(f.peso) : "", talla: f && f.talla ? String(f.talla) : ""
            }
          }
        };
      }
      function raSendNotaToExpediente() {
        const b = raBuildNotaInboxPayload();
        if (!b) { showToast("Escribe o genera el informe antes de enviarlo al Expediente."); return; }
        const P = b.paciente, N = b.nota, li = (k, w) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(w) + "</li>";
        let html = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
        html += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
          li("Nombre", P.nombre || "(lo eliges en el Recetario)") +
          li("Tipo de nota", N.tipo) +
          li("Impresión / Dx", N.diagnostico || "--") + "</ul>";
        if (N.subjetivo) html += '<div class="mini-label">Informe</div><p class="cfg-help">' + escapeHtml(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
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
      if ($("btn-nota-expediente")) $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);
"""

    anchor_save = """      if ($("btn-radio-inf-save")) $("btn-radio-inf-save").addEventListener("click", () => {
        const t = $("radio-informe-input").value.trim();
        if (!t) { showToast("Escribe o genera el informe primero."); return; }
        saveToHistory("Informe · " + new Date().toLocaleTimeString("es-MX", { hour: "2-digit", minute: "2-digit" }), t);
      });"""
    h = rep(h, anchor_save, anchor_save + "\n" + radio_js)

    new_tests = r"""          ["v1.10 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload extrae impresión diagnóstica", () => {
            const inf = $("radio-informe-input"), prev = inf.value, sF = fichas, sA = activeFichaId;
            try {
              inf.value = "TC de tórax simple.\nHALLAZGOS: Sin derrame pleural.\nIMPRESIÓN: Estudio sin alteraciones agudas.";
              const b = raBuildNotaInboxPayload();
              inf.value = ""; activeFichaId = null;
              const emptyRes = raBuildNotaInboxPayload();
              return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
                /^nb_/.test(b.id) && b.origen.app === "radio" && b.nota.tipo === "Procedimiento" &&
                b.nota.diagnostico === "Estudio sin alteraciones agudas." &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_NOTA_INBOX_TTL && emptyRes === null;
            } finally {
              inf.value = prev; fichas = sF; activeFichaId = sA;
            }
          }],
          ["v1.10 Expediente: raSendNotaToExpediente abre #modal-nota-envio y cancela sin escribir sessionStorage", () => {
            const inf = $("radio-informe-input"), prev = inf.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
            try {
              sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              inf.value = "USG abdominal: hígado de morfología normal.";
              raSendNotaToExpediente();
              const isOpen = $("modal-nota-envio").classList.contains("open");
              const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
              $("btn-nota-envio-cancel").click();
              const closed = !$("modal-nota-envio").classList.contains("open");
              return isOpen && noWrite && closed;
            } finally {
              inf.value = prev;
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
    w = rep(w, "Radio Assist v1.9", "Radio Assist v1.10")
    w = rep(w, 'const CACHE_NAME = "radio-assist-v1.9";', 'const CACHE_NAME = "radio-assist-v1.10";')
    wr(W, eol(raw_w, w))
    print("OK radio v1.10 (64 pruebas)")


if __name__ == "__main__":
    main()
