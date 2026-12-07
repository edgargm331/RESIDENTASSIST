"""Parche MG Assist v1.6.13 -> v1.6.14: envio de nota clinica al Expediente del Recetario (116 pruebas)."""
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

MG_HTML = Path(ROOT) / "apps" / "mg" / "index.html"
MG_SW = Path(ROOT) / "apps" / "mg" / "sw.js"

sw_raw = rd(MG_SW)
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "MG Assist v1.6.13", "MG Assist v1.6.14")
sw = rep(sw, 'const CACHE_NAME = "mg-assist-v1.6.13";', 'const CACHE_NAME = "mg-assist-v1.6.14";')
wr(MG_SW, eol(sw_raw, sw))

h_raw = rd(MG_HTML)
h = h_raw.replace("\r\n", "\n")

h = rep(h, "MG Assist v1.6.13", "MG Assist v1.6.14", h.count("MG Assist v1.6.13"))
h = rep(h, "MG · v1.6.13", "MG · v1.6.14")
h = rep(h, 'version: "1.6.13"', 'version: "1.6.14"')
h = rep(h, "Autodiagnóstico determinístico (114 pruebas)", "Autodiagnóstico determinístico (116 pruebas)")
h = rep(h, "Ejecutar pruebas (114)", "Ejecutar pruebas (116)")
h = rep(h, "// 114 Pruebas Determinísticas Reales", "// 116 Pruebas Determinísticas Reales")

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

NOTA_BRIDGE_JS = r"""      const RA_NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";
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
        const plan = rxState.items.length
          ? rxState.items.map((i) => formatRxItem(i).title + " — " + formatRxItem(i).line).join("; ")
          : "";
        if (!diagnostico && !subjetivo && !plan) return null;
        const tMap = { "Evolución": "Evolución", "Urgencias": "Urgencias", "Procedimiento": "Procedimiento" };
        const tipo = tMap[activeNotaTipo] || "Consulta externa";
        const now = Date.now(), rb = new Uint8Array(6);
        try { crypto.getRandomValues(rb); } catch (_) { rb.forEach((_, i) => { rb[i] = Math.floor(Math.random() * 256); }); }
        return {
          formato: "ra-nota-borrador",
          version: "1.0.0",
          id: "nb_" + Array.from(rb, (b) => b.toString(36).padStart(2, "0")).join("").slice(0, 10),
          creado: new Date(now).toISOString(),
          expira: new Date(now + RA_INBOX_TTL).toISOString(),
          origen: { app: "mg", nombre: "MG Assist", version: APP_META.version },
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
            plan,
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
        if (!b) { showToast("Escribe al menos la evolución, diagnóstico o plan antes de enviar."); return; }
        const P = b.paciente, N = b.nota, li = (k, v) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(v) + "</li>";
        let h = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
        h += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
          li("Nombre", P.nombre || "(lo eliges en el Recetario)") +
          li("Tipo de nota", N.tipo) +
          li("Diagnóstico", (N.diagnostico || "--") + (N.cie10 ? " (" + N.cie10 + ")" : "")) + "</ul>";
        if (N.subjetivo) h += '<div class="mini-label">Resumen</div><p class="cfg-help">' + escapeHtml(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
        $("receta-envio-body").innerHTML = h;
        const m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio");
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
    '      $("btn-receta-recetario").addEventListener("click", raSendToRecetario);\n',
    '      $("btn-receta-recetario").addEventListener("click", raSendToRecetario);\n' + NOTA_BRIDGE_JS,
)

NEW_MG_TESTS = r"""          ["v1.6.14 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input"), taEl = $("nv-ta"), fcEl = $("nv-fc");
            const pDx = dxEl.value, pIn = inEl.value, pTa = taEl.value, pFc = fcEl.value;
            try {
              dxEl.value = "Faringoamigdalitis aguda (J03.9)";
              inEl.value = "Odinofagia de 2 días, sin exudado";
              taEl.value = "120/80"; fcEl.value = "76";
              const b = raBuildNotaInboxPayload();
              return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
                /^nb_/.test(b.id) && b.origen.app === "mg" && b.nota.diagnostico === "Faringoamigdalitis aguda" &&
                b.nota.cie10 === "J03.9" && b.nota.signos.ta === "120/80" && b.nota.signos.fc === "76" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
            }
          }],
          ["v1.6.14 Expediente: raBuildNotaInboxPayload devuelve null sin texto clínico ni diagnóstico", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input"), outEl = $("nota-output"), sF = fichas, sA = activeFichaId, sItems = rxState.items;
            const pDx = dxEl.value, pIn = inEl.value, pOut = outEl.value;
            try {
              dxEl.value = ""; inEl.value = ""; outEl.value = ""; activeFichaId = null; rxState.items = [];
              return raBuildNotaInboxPayload() === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; outEl.value = pOut; fichas = sF; activeFichaId = sA; rxState.items = sItems;
            }
          }],
"""

h = rep(
    h,
    '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n',
    '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n' + NEW_MG_TESTS,
)

wr(MG_HTML, eol(h_raw, h))
print("OK MG v1.6.14 parcheado")
