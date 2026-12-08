# -*- coding: utf-8 -*-
"""Parche Anest Assist v1.16 -> v1.17: envio de nota al Expediente (78 pruebas)."""
import os
from _rx_pv import ROOT, rd, wr, rep, eol


def main():
    H = os.path.join(ROOT, "apps", "anest", "index.html")
    W = os.path.join(ROOT, "apps", "anest", "sw.js")

    raw_h = rd(H)
    h = raw_h.replace("\r\n", "\n")
    if 'id="btn-nota-expediente"' in h:
        print("Anest ya tiene #btn-nota-expediente")
        return

    # Bumps de version y contador
    h = rep(h, "Anest Assist v1.16", "Anest Assist v1.17", h.count("Anest Assist v1.16"))
    h = rep(h, '<span class="badge accent">v1.16</span>', '<span class="badge accent">v1.17</span>')
    h = rep(h, 'version: "1.16"', 'version: "1.17"')
    h = rep(h, 'ANEST_CFG.version === "1.16"', 'ANEST_CFG.version === "1.17"')
    h = rep(h, 'cacheName: "anest-assist-v1.16"', 'cacheName: "anest-assist-v1.17"')
    h = rep(h, "anest-assist-v1.16", "anest-assist-v1.17", h.count("anest-assist-v1.16"))
    h = rep(h, "Autodiagnóstico (76 pruebas)", "Autodiagnóstico (78 pruebas)")
    h = rep(h, "Pruebas (76)", "Pruebas (78)")
    h = rep(h, "76 PRUEBAS", "78 PRUEBAS", h.count("76 PRUEBAS"))

    anchor_btn = '          <button class="btn sm" id="btn-nota-save" type="button">Guardar historial</button>'
    h = rep(
        h,
        anchor_btn,
        anchor_btn + '\n          <button class="btn sm gold" id="btn-nota-expediente" type="button">Enviar al Expediente</button>',
    )

    nota_js = r"""  const RA_NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";
  function raBuildNotaInboxPayload(src) {
    const s = src || {};
    const px = s.px || getActivePatient();
    const pos = (x) => { const n = Number(x); return Number.isFinite(n) && n > 0 ? n : null; };
    const ed = $("nota-editor");
    const txt = s.texto !== undefined ? String(s.texto || "").trim() : (ed ? String(ed.value || "").trim() : "");
    const rawDx = String(s.dx || (px && !px.isDemo && px.cx ? px.cx : "")).trim();
    if (!txt && !rawDx) return null;
    const nt = String(($("nota-tipo") && $("nota-tipo").value) || "").toLowerCase();
    const tipo = /evol|ucpa|post/.test(nt) ? "Evolución" : (/prean|cons/.test(nt) ? "Consulta externa" : "Procedimiento");
    let rid = "";
    try { const a = new Uint8Array(6); crypto.getRandomValues(a); rid = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rid = Date.now().toString(36); }
    const now = Date.now();
    return {
      formato: "ra-nota-borrador",
      version: "1.0.0",
      id: "nb_" + rid.slice(0, 12),
      creado: new Date(now).toISOString(),
      expira: new Date(now + RA_INBOX_TTL).toISOString(),
      origen: { app: "anest", nombre: "Anest Assist", version: ANEST_CFG.version },
      paciente: {
        nombre: px.isDemo ? "" : String(px.ini || "").trim(),
        edad: pos(px.edad),
        sexo: px.sexo === "F" || px.sexo === "M" ? px.sexo : "",
        pesoKg: pos(px.peso),
        tallaCm: pos(px.talla)
      },
      nota: {
        tipo,
        motivo: px && !px.isDemo && px.cx ? String(px.cx).trim() : "",
        subjetivo: txt,
        exploracion: "",
        diagnostico: rawDx || "Valoración anestésica",
        cie10: "",
        plan: "",
        pronostico: "",
        signos: {
          ta: raScribeRead("sv:ta"), fc: raScribeRead("sv:fc"), fr: raScribeRead("sv:fr"),
          temp: raScribeRead("sv:temp"), sat: raScribeRead("sv:spo2"), glu: raScribeRead("sv:glu"),
          peso: px.peso ? String(px.peso) : "", talla: px.talla ? String(px.talla) : ""
        }
      }
    };
  }
  function raSendNotaToExpediente(src) {
    const b = raBuildNotaInboxPayload(src);
    if (!b) { showToast("Escribe o carga una plantilla de nota antes de enviarla al Expediente."); return; }
    const P = b.paciente, N = b.nota, li = (k, val) => "<li><strong>" + esc(k) + ":</strong> " + esc(val) + "</li>";
    let html = '<p style="font-size:13px;color:var(--muted);margin:0 0 8px">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
    html += '<div class="ai-prev-lbl">Paciente</div><ul class="ai-prev-list">' +
      li("Nombre / iniciales", P.nombre || "(lo eliges en el Recetario)") +
      li("Tipo de nota", N.tipo) +
      li("Procedimiento / Dx", N.diagnostico || "--") + "</ul>";
    if (N.subjetivo) html += '<div class="ai-prev-lbl">Resumen</div><p style="font-size:13px;margin:4px 0 0">' + esc(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
    $("receta-envio-body").innerHTML = html;
    const m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio"), ttl = $("receta-envio-title");
    const prevTtl = ttl ? ttl.textContent : "", prevSend = send ? send.textContent : "";
    if (ttl) ttl.textContent = "Enviar nota al Expediente";
    if (send) send.textContent = "Enviar al Expediente";
    const done = () => {
      m.classList.remove("open");
      if (ttl && prevTtl) ttl.textContent = prevTtl;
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
        '  function buildRecetaText(val, pxName, dx, px) {\n',
        nota_js + '\n  function buildRecetaText(val, pxName, dx, px) {\n',
    )

    h = rep(
        h,
        '    $("btn-nota-save").addEventListener("click", () => { addHistory("Nota NOM", $("nota-tipo").options[$("nota-tipo").selectedIndex].text, $("nota-editor").value); showToast("Nota guardada en historial"); });',
        '    $("btn-nota-save").addEventListener("click", () => { addHistory("Nota NOM", $("nota-tipo").options[$("nota-tipo").selectedIndex].text, $("nota-editor").value); showToast("Nota guardada en historial"); });\n'
        '    $("btn-nota-expediente").addEventListener("click", () => raSendNotaToExpediente());',
    )

    new_tests = r"""    t("77. v1.17 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y sin demo", (function () {
      const ed = $("nota-editor"), prev = ed.value;
      try {
        ed.value = "Registro transanestésico\nTA 115/72, FC 68, SpO2 99\nSin incidentes.";
        const b = raBuildNotaInboxPayload({ px: { isDemo: true, ini: "DEMO", edad: 45, sexo: "M", peso: 75, talla: 170 } });
        ed.value = "";
        const emptyRes = raBuildNotaInboxPayload({ px: { isDemo: true, ini: "DEMO", edad: 45, sexo: "M", peso: 75, talla: 170 }, texto: "", dx: "" });
        return !!$("btn-nota-expediente") && !!b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
          /^nb_/.test(b.id) && b.origen.app === "anest" && b.paciente.nombre === "" &&
          b.nota.signos.ta === "115/72" && b.nota.signos.fc === "68" &&
          (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
      } finally { ed.value = prev; }
    })());
    t("78. v1.17 Expediente: raSendNotaToExpediente abre #modal-receta-envio y cancela sin escribir sessionStorage", (function () {
      const ed = $("nota-editor"), prev = ed.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
      try {
        sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        ed.value = "Nota preanestésica ASA II estable.";
        raSendNotaToExpediente();
        const m = $("modal-receta-envio");
        const isOpen = m.classList.contains("open");
        const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
        $("btn-receta-envio-cancel").click();
        const closed = !m.classList.contains("open");
        return isOpen && noWrite && closed;
      } finally {
        ed.value = prev;
        if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
      }
    })());
"""
    h = rep(
        h,
        '    return res;\n  }\n\n  let activeGView = "labs";',
        new_tests + '    return res;\n  }\n\n  let activeGView = "labs";',
    )
    wr(H, eol(raw_h, h))

    raw_w = rd(W)
    w = raw_w.replace("\r\n", "\n")
    w = rep(w, "Anest Assist v1.16", "Anest Assist v1.17", w.count("Anest Assist v1.16"))
    w = rep(w, 'const CACHE_NAME = "anest-assist-v1.16";', 'const CACHE_NAME = "anest-assist-v1.17";')
    wr(W, eol(raw_w, w))
    print("OK anest v1.17 (78 pruebas)")


if __name__ == "__main__":
    main()
