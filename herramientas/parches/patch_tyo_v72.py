# -*- coding: utf-8 -*-
"""Parche TyO Assist v71 -> v72: envio de nota al Expediente (94 pruebas), preservando callGemini y tyo_*."""
import os
from _rx_pv import ROOT, rd, wr, rep, eol


def main():
    H = os.path.join(ROOT, "apps", "tyo", "index.html")
    W = os.path.join(ROOT, "apps", "tyo", "sw.js")

    raw_h = rd(H)
    h = raw_h.replace("\r\n", "\n")
    if 'id="btn-nota-expediente"' in h:
        print("TyO ya tiene #btn-nota-expediente")
        return

    h = rep(h, '<h3 id="cfg-title">Ajustes <span class="ver-chip">v71</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v72</span></h3>')
    h = rep(h, '<div class="foot-name">TyO Assist · <span id="foot-version">v71 Intuitiva</span>', '<div class="foot-name">TyO Assist · <span id="foot-version">v72 Intuitiva</span>')
    h = rep(h, '      version: "71",\n      versionLabel: "v71 Intuitiva",', '      version: "72",\n      versionLabel: "v72 Intuitiva",')
    h = rep(h, "Autodiagnóstico determinístico (92 pruebas)", "Autodiagnóstico determinístico (94 pruebas)")
    h = rep(h, "Ejecutar pruebas (92)</button>", "Ejecutar pruebas (94)</button>")

    anchor_btn = (
        '            <button type="button" class="btn btn-secondary btn-lg" id="btn-nota-save" data-mod="tab-hist"><svg class="ic gold"><use href="#i-save"/></svg>Guardar</button>\n'
        '            <button type="button" class="btn btn-secondary btn-lg" id="btn-nota-pdf"><svg class="ic gold"><use href="#i-file"/></svg>PDF</button>\n'
        '          </div>'
    )
    new_btn = anchor_btn + (
        '\n          <div class="btn-row no-print" style="margin-top:8px">\n'
        '            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg>Enviar al Expediente (Recetario)</button>\n'
        '          </div>'
    )
    h = rep(h, anchor_btn, new_btn)

    modal_anchor = '  <!-- MODAL AJUSTES: MÓDULOS + PUENTE IA + PWA + MÉTRICAS + AUTODIAGNÓSTICO -->'
    modal_html = (
        '  <!-- MODAL ENVÍO DE NOTA AL EXPEDIENTE (v72) -->\n'
        '  <div class="modal-backdrop" id="modal-nota-envio">\n'
        '    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="nota-envio-title">\n'
        '      <div class="modal-grab" aria-hidden="true"></div>\n'
        '      <div class="modal-head">\n'
        '        <h3 id="nota-envio-title"><svg class="ic gold"><use href="#i-shield"/></svg> Enviar nota al Expediente</h3>\n'
        '        <button type="button" class="icon-round" id="btn-close-nota-envio" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button>\n'
        '      </div>\n'
        '      <div id="nota-envio-body"></div>\n'
        '      <div class="btn-duo" style="margin-top:14px">\n'
        '        <button type="button" class="btn btn-secondary" id="btn-nota-envio-cancel">Cancelar</button>\n'
        '        <button type="button" class="btn btn-primary" id="btn-nota-envio-send">Enviar al Expediente</button>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n\n'
    )
    h = rep(h, modal_anchor, modal_html + modal_anchor)

    nota_js = r"""      const RA_NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";
      const RA_NOTA_INBOX_TTL = 10 * 60 * 1000;
      function raBuildNotaInboxPayload() {
        const fiRec = typeof loadFicha === "function" ? loadFicha() : null;
        const fd = fiRec && fiRec.data ? fiRec.data : null;
        const v = (id) => ($(id) ? String($(id).value || "").trim() : "");
        const pos = (x) => { const n = Number(x); return Number.isFinite(n) && n > 0 ? n : null; };
        const nTipo = v("nota-tipo");
        const dxMap = {
          "Ingreso": v("ing-dx"), "Evolución": v("evo-dx"), "Preoperatoria": v("pre-dx"),
          "Postquirúrgica": v("post-dxpost"), "Alta": v("alta-dx"),
          "Interconsulta": v("ic-dx"), "Referencia": v("ref-dx")
        };
        const rawDx = dxMap[nTipo] || v("evo-dx") || v("ing-dx") || v("pre-dx") || v("post-dxpost") || v("alta-dx") || v("ic-dx") || v("ref-dx") || (fd && fd.dx ? String(fd.dx).trim() : "");
        const mCie = rawDx.match(/\s*\(([A-Z]\d{2}(?:\.[0-9A-Z])?)\)$/);
        const diagnostico = mCie ? rawDx.slice(0, mCie.index).trim() : rawDx;
        const cie10 = mCie ? mCie[1] : "";
        const subjetivo = v("nota-output") || v("nota-input");
        const plan = nTipo === "Preoperatoria" ? v("pre-plan") : (nTipo === "Interconsulta" ? v("ic-sug") : (nTipo === "Alta" ? v("alta-vigil") : ""));
        if (!diagnostico && !subjetivo && !plan) return null;
        const tipo = nTipo === "Evolución" ? "Evolución"
          : (nTipo === "Preoperatoria" || nTipo === "Postquirúrgica" ? "Procedimiento"
          : (nTipo === "Ingreso" ? "Urgencias" : "Consulta externa"));
        const pronMap = {
          "Ingreso": v("ing-pron"), "Evolución": v("evo-pron"), "Preoperatoria": v("pre-pron"),
          "Postquirúrgica": v("post-pron"), "Alta": v("alta-pron"), "Interconsulta": v("ic-pron")
        };
        const pronostico = pronMap[nTipo] || v("evo-pron") || v("ing-pron") || "";
        const esTxt = v("nota-edadsexo");
        let esEdad = null, esSexo = "";
        const mEsEd = esTxt.match(/(\d{1,3})\s*a/i);
        if (mEsEd) esEdad = pos(mEsEd[1]);
        if (/fem|mujer|\bF\b/i.test(esTxt)) esSexo = "F";
        else if (/masc|hombre|\bM\b/i.test(esTxt)) esSexo = "M";
        let rnd = "";
        try { const a = new Uint8Array(6); crypto.getRandomValues(a); rnd = Array.from(a, (x) => (x % 36).toString(36)).join(""); } catch (_) { rnd = Date.now().toString(36); }
        const now = Date.now();
        return {
          formato: "ra-nota-borrador",
          version: "1.0.0",
          id: "nb_" + rnd.slice(0, 12),
          creado: new Date(now).toISOString(),
          expira: new Date(now + RA_NOTA_INBOX_TTL).toISOString(),
          origen: { app: "tyo", nombre: "TyO Assist", version: String((window.TYO_CONFIG && window.TYO_CONFIG.version) || "72") },
          paciente: {
            nombre: fd && fd.nombre ? String(fd.nombre).trim() : "",
            edad: pos(fd && fd.edad) || esEdad,
            sexo: fd && (fd.sexo === "F" || fd.sexo === "M") ? fd.sexo : esSexo,
            pesoKg: pos(fd && fd.peso)
          },
          nota: {
            tipo,
            motivo: v("ing-motivo") || v("ic-motivo") || v("ref-motivo"),
            subjetivo,
            exploracion: "",
            diagnostico,
            cie10,
            plan,
            pronostico,
            signos: {
              ta: v("nv-ta"), fc: v("nv-fc"), fr: v("nv-fr"), temp: v("nv-temp"),
              sat: v("nv-spo2"), glu: "", peso: fd && fd.peso ? String(fd.peso) : "", talla: ""
            }
          }
        };
      }
      function raSendNotaToExpediente() {
        const b = raBuildNotaInboxPayload();
        if (!b) { showToast("Escribe o genera la nota o el diagnóstico antes de enviarla al Expediente."); return; }
        const P = b.paciente, N = b.nota, li = (k, w) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(w) + "</li>";
        let html = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';
        html += '<div class="mini-label">Paciente</div><ul class="ai-prev-list">' +
          li("Nombre / iniciales", P.nombre || "(lo eliges en el Recetario)") +
          li("Tipo de nota", N.tipo) +
          li("Diagnóstico", (N.diagnostico || "--") + (N.cie10 ? " (" + N.cie10 + ")" : "")) + "</ul>";
        if (N.subjetivo) html += '<div class="mini-label" style="margin-top:12px;">Resumen</div><p class="cfg-help">' + escapeHtml(N.subjetivo.slice(0, 260)) + (N.subjetivo.length > 260 ? "…" : "") + "</p>";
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
    anchor_save = """      $("btn-nota-save").addEventListener("click", () => {
        const title = $("nota-tipo").value + " — " + ($("nota-folio").value.trim() || "Sin folio");
        saveHistory("Nota NOM-004", title, $("nota-output").value);
      });"""
    h = rep(h, anchor_save, anchor_save + "\n" + nota_js)

    new_tests = r"""
        const prevDx93 = $("evo-dx").value, prevOut93 = $("nota-output").value, prevIn93 = $("nota-input").value, prevTipo93 = $("nota-tipo").value, prevTa93 = $("nv-ta").value, prevFc93 = $("nv-fc").value;
        let ok93 = false, det93 = "";
        try {
          $("nota-tipo").value = "Evolución";
          $("evo-dx").value = "Fractura distal de radio (S52.5)";
          $("nv-ta").value = "122/78"; $("nv-fc").value = "75";
          $("nota-input").value = "Sin déficit neurovascular distal";
          $("nota-output").value = "";
          const b93 = raBuildNotaInboxPayload();
          $("evo-dx").value = ""; $("nota-input").value = ""; $("nota-output").value = "";
          const prevF93 = localStorage.getItem(FICHA_STORE_KEY);
          localStorage.removeItem(FICHA_STORE_KEY);
          const emp93 = raBuildNotaInboxPayload();
          if (prevF93 !== null) localStorage.setItem(FICHA_STORE_KEY, prevF93);
          ok93 = !!$("btn-nota-expediente") && !!b93 && b93.formato === "ra-nota-borrador" && b93.version === "1.0.0" &&
            /^nb_/.test(b93.id) && b93.origen.app === "tyo" && b93.nota.tipo === "Evolución" &&
            b93.nota.diagnostico === "Fractura distal de radio" && b93.nota.cie10 === "S52.5" &&
            b93.nota.signos.ta === "122/78" && b93.nota.signos.fc === "75" &&
            (Date.parse(b93.expira) - Date.parse(b93.creado)) === RA_NOTA_INBOX_TTL && emp93 === null;
          det93 = "ok=" + ok93;
        } catch (e) { det93 = "Error: " + e.message; }
        finally {
          $("nota-tipo").value = prevTipo93; $("evo-dx").value = prevDx93; $("nota-output").value = prevOut93;
          $("nota-input").value = prevIn93; $("nv-ta").value = prevTa93; $("nv-fc").value = prevFc93;
        }
        addTest("93. v72 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", ok93, det93);

        const prevDx94 = $("evo-dx").value, prevIn94 = $("nota-input").value, prevSs94 = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
        let ok94 = false, det94 = "";
        try {
          sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
          $("evo-dx").value = "Luxación acromioclavicular";
          $("nota-input").value = "Manejo conservador con cabestrillo";
          raSendNotaToExpediente();
          const m = $("modal-nota-envio");
          const isOpen = m.classList.contains("open");
          const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
          $("btn-nota-envio-cancel").click();
          ok94 = isOpen && noWrite && !m.classList.contains("open");
          det94 = "open=" + isOpen + " noWrite=" + noWrite;
        } catch (e) { det94 = "Error: " + e.message; }
        finally {
          $("evo-dx").value = prevDx94; $("nota-input").value = prevIn94;
          if (prevSs94 === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
          else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs94);
        }
        addTest("94. v72 Expediente: raSendNotaToExpediente abre #modal-nota-envio y cancela sin escribir sessionStorage", ok94, det94);
"""
    anchor_t92 = '        }, "Adaptador TyO verificado");\n'
    anchor_t92_full = (
        '        addTest("92. v71 Escriba adaptador TyO: 4 notas y reglas anti-invención neurovascular/clasificaciones", (() => {\n'
        '          const rTxt = TYO_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();\n'
        '          const fTxt = TYO_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();\n'
        '          return TYO_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("neurovascular") && fTxt.includes("lateralidad");\n'
        '        })(), "Adaptador TyO verificado");\n'
    )
    h = rep(h, anchor_t92_full, anchor_t92_full + new_tests)
    wr(H, eol(raw_h, h))

    raw_w = rd(W)
    w = raw_w.replace("\r\n", "\n")
    w = rep(w, 'const CACHE_NAME = "tyo-assist-v71";', 'const CACHE_NAME = "tyo-assist-v72";')
    wr(W, eol(raw_w, w))
    print("OK tyo v72 (94 pruebas)")


if __name__ == "__main__":
    main()
