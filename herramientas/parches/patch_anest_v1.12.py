# Anest Assist v1.11 -> v1.12: «Fin de guardia» deja de usar confirm() nativo (regla Base44: cero alert/confirm).
# Ahora abre una hoja modal propia (modal-fin-guardia) con Cancelar / Purgar. Sin cambios de dosis, criterios ni claves. 66 -> 67 pruebas.
# Autorización: el médico, 6 dic 2026: «Sí, quítalo».
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "anest", "index.html"); W = os.path.join(ROOT, "apps", "anest", "sw.js")
s = rd(H)

# 1) Hoja modal propia, después de la del Recetario.
a = eol(s, '  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA')
s = rep(s, a, eol(s, '''  <!-- HOJA FIN DE GUARDIA (v1.12: reemplaza confirm() nativo) -->
  <div class="modal-bg" id="modal-fin-guardia" role="dialog" aria-modal="true" aria-labelledby="fin-guardia-title">
    <div class="modal">
      <div class="modal-hd">
        <h2 id="fin-guardia-title" style="font-size:17px">¿Ejecutar Fin de guardia?</h2>
        <button class="btn sm" id="btn-close-fin-guardia" type="button">Cancelar</button>
      </div>
      <div class="res-box warn" style="margin-top:0;font-size:13px">Se purgan todas las fichas de pacientes y el historial del turno en este dispositivo. Tus datos de médico, el rol y los ajustes se conservan. No se puede deshacer.</div>
      <div class="btn-row" style="margin-top:14px">
        <button class="btn" id="btn-fin-guardia-cancel" type="button">Cancelar</button>
        <button class="btn danger" id="btn-fin-guardia-ok" type="button">🧹 Purgar fichas e historial</button>
      </div>
    </div>
  </div>

''') + a)

# 2) El botón abre la hoja; la purga solo corre al confirmar dentro de la app.
s = rep(s, '$("btn-fin-guardia").addEventListener("click", () => { if (confirm("¿Ejecutar Fin de guardia y purgar fichas e historial del turno?")) finDeGuardiaPurge(); });',
        '$("btn-fin-guardia").addEventListener("click", openFinGuardiaSheet);')
a = eol(s, "  function finDeGuardiaPurge() {\n")
s = rep(s, a, eol(s, '''  function openFinGuardiaSheet() {
    const m = $("modal-fin-guardia"), ok = $("btn-fin-guardia-ok"), cancel = $("btn-fin-guardia-cancel"), x = $("btn-close-fin-guardia");
    const done = () => { m.classList.remove("open"); ok.onclick = null; cancel.onclick = null; x.onclick = null; };
    ok.onclick = () => { done(); finDeGuardiaPurge(); };
    cancel.onclick = done; x.onclick = done;
    m.classList.add("open");
  }
''') + a)

# 3) Prueba 67.
a = eol(s, "    })());\n    return res;\n")
s = rep(s, a, eol(s, '''    })());
    t("67. v1.12: Fin de guardia usa hoja propia (modal-fin-guardia) y no confirm() nativo", (function () {
      const src = Array.from(document.scripts).map((x) => x.textContent).join("\\n");
      return !!$("modal-fin-guardia") && !!$("btn-fin-guardia-ok") && typeof openFinGuardiaSheet === "function" && !/[(=!&|]\\s*(window\\.)?confirm\\s*\\(/.test(src);
    })());
    return res;
'''))

s = bump(s, [
    ("<title>Anest Assist v1.11 —", "<title>Anest Assist v1.12 —"), ('/* Anest Assist v1.11 · Tema "Base44"', '/* Anest Assist v1.12 · Tema "Base44"'),
    ('<span class="badge accent">v1.11</span>', '<span class="badge accent">v1.12</span>'),
    ("Autodiagnóstico (66 pruebas).</p>", "Autodiagnóstico (67 pruebas).</p>"), ('data-gview="tests">Pruebas (66)</button>', 'data-gview="tests">Pruebas (67)</button>'),
    ("Anest Assist v1.11 · Anestesiología (México) · Caché <code>anest-assist-v1.11</code>", "Anest Assist v1.12 · Anestesiología (México) · Caché <code>anest-assist-v1.12</code>"),
    ('    version: "1.11",', '    version: "1.12",'), ('cacheName: "anest-assist-v1.11",', 'cacheName: "anest-assist-v1.12",'),
    ("· ROL · 66 PRUEBAS", "· ROL · 67 PRUEBAS"), ("PRODID:-//Anest Assist v1.11//ES-MX//EN", "PRODID:-//Anest Assist v1.12//ES-MX//EN"),
    ("DETERMINÍSTICO (66 PRUEBAS)", "DETERMINÍSTICO (67 PRUEBAS)"),
    ("t(\"01. CACHE_NAME === 'anest-assist-v1.11'\", ANEST_CFG.cacheName === \"anest-assist-v1.11\");", "t(\"01. CACHE_NAME === 'anest-assist-v1.12'\", ANEST_CFG.cacheName === \"anest-assist-v1.12\");"),
    ('ANEST_CFG.version === "1.11");', 'ANEST_CFG.version === "1.12");'),
])
wr(H, s)
w = rd(W)
w = bump(w, [("Anest Assist v1.11", "Anest Assist v1.12"), ('const CACHE_NAME = "anest-assist-v1.11";', 'const CACHE_NAME = "anest-assist-v1.12";')])
wr(W, w)
print("ok anest v1.12")
