# Anest v1.8 -> v1.9: los 8 protocolos de Rx/Prot como acordeón (el primero abierto, los demás plegados) con borde dorado al abrir.
# Solo presentación. 58 -> 59 pruebas. Pedido del médico (5 dic 2026): «se ve muy tosca»; aprobó el rediseño de Recetas el mismo día.
# Antes: 8 tarjetas largas seguidas (~3,600 px a 390 px). Mismos títulos, guías, pasos y botón Copiar (mismo texto copiado).
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "anest", "index.html"); W = os.path.join(ROOT, "apps", "anest", "sw.js")
s = rd(H)
E = lambda t: eol(s, t)

s = rep(s, "</style>", E(
    "\n    /* v1.9 · Protocolos en acordeón (solo presentación) */\n"
    "    .pv-hint { font-size: 12.5px; color: var(--muted); margin: 0 4px 10px; }\n"
    "    .pv-acc > summary { list-style: none; cursor: pointer; margin-bottom: 0; align-items: center; }\n"
    "    .pv-acc > summary::-webkit-details-marker { display: none; }\n"
    "    .pv-acc > summary::after { content: \"\"; flex: none; width: 8px; height: 8px; margin: 0 4px 4px 2px; border-right: 2px solid var(--muted); border-bottom: 2px solid var(--muted); transform: rotate(45deg); transition: transform 0.2s; }\n"
    "    .pv-acc[open] > summary::after { transform: rotate(225deg); margin-bottom: -4px; }\n"
    "    .pv-acc[open] { border-color: var(--gold-line); }\n"
    "    .pv-acc[open] > summary { margin-bottom: 12px; }\n"
    "    .pv-acc > summary > div { flex: 1; min-width: 0; }\n"
    "  ") + "</style>")

s = rep(s, E(
    '      st.innerHTML = ANEST_PROTOCOLS.map((p) => `<div class="card"><div class="card-hd">\n'
    '        <div><div class="card-title">${esc(p.titulo)}</div><div class="card-sub">${esc(p.guia)} · ${pCalc.tbw} kg (IBW ${pCalc.ibw} / LBW ${pCalc.lbw})</div></div>\n'
    '        <button class="btn sm" data-copy-prot="${p.id}">Copiar</button></div>\n'
    '        <ol class="step-list">${p.resumen(pCalc.tbw, pCalc.ibw, pCalc.lbw).map((s) => `<li>${s}</li>`).join("")}</ol></div>`).join("");\n'
    '      st.querySelectorAll("[data-copy-prot]").forEach((btn) => btn.addEventListener("click", () => {\n'), E(
    '      st.innerHTML = `<p class="pv-hint">Toca un protocolo para abrirlo o plegarlo.</p>` + ANEST_PROTOCOLS.map((p, i) => `<details class="card pv-acc"${i === 0 ? " open" : ""}><summary class="card-hd">\n'
    '        <div><div class="card-title">${esc(p.titulo)}</div><div class="card-sub">${esc(p.guia)} · ${pCalc.tbw} kg (IBW ${pCalc.ibw} / LBW ${pCalc.lbw})</div></div>\n'
    '        <button class="btn sm" data-copy-prot="${p.id}">Copiar</button></summary>\n'
    '        <ol class="step-list">${p.resumen(pCalc.tbw, pCalc.ibw, pCalc.lbw).map((s) => `<li>${s}</li>`).join("")}</ol></details>`).join("");\n'
    '      st.querySelectorAll("[data-copy-prot]").forEach((btn) => btn.addEventListener("click", (ev) => {\n'
    '        ev.preventDefault(); ev.stopPropagation(); // Copiar no abre ni pliega el protocolo\n'))

s = rep(s, E("\n    return res;\n  }\n\n  let activeGView = \"labs\";\n"), E(
    "\n    t(\"59. v1.9: protocolos de Rx/Prot en acordeón (8, solo el primero abierto; Copiar dentro del encabezado) sin cambiar pasos\", (() => {\n"
    "      const prev = activeRxView, st = $(\"rx-stage\");\n"
    "      if (!st) return false;\n"
    "      renderRxTab(\"prot\");\n"
    "      const acc = st.querySelectorAll(\"details.pv-acc\"), open = st.querySelectorAll(\"details.pv-acc[open]\");\n"
    "      const ok = acc.length === ANEST_PROTOCOLS.length && open.length === 1 && open[0] === acc[0] &&\n"
    "        st.querySelectorAll(\"details.pv-acc > summary [data-copy-prot]\").length === ANEST_PROTOCOLS.length &&\n"
    "        acc[0].querySelectorAll(\".step-list li\").length === ANEST_PROTOCOLS[0].resumen(70, 60, 50).length;\n"
    "      renderRxTab(prev);\n"
    "      return ok;\n"
    "    })());\n"
    "\n    return res;\n  }\n\n  let activeGView = \"labs\";\n"))

s = bump(s, [
    ("<title>Anest Assist v1.8 —", "<title>Anest Assist v1.9 —"),
    ('/* Anest Assist v1.8 · Tema "Base44"', '/* Anest Assist v1.9 · Tema "Base44"'),
    ('<span class="badge accent">v1.8</span>', '<span class="badge accent">v1.9</span>'),
    ("Autodiagnóstico (58 pruebas).</p>", "Autodiagnóstico (59 pruebas).</p>"),
    ('data-gview="tests">Pruebas (58)</button>', 'data-gview="tests">Pruebas (59)</button>'),
    ("Anest Assist v1.8 · Anestesiología (México) · Caché <code>anest-assist-v1.8</code>", "Anest Assist v1.9 · Anestesiología (México) · Caché <code>anest-assist-v1.9</code>"),
    ('    version: "1.8",', '    version: "1.9",'),
    ('cacheName: "anest-assist-v1.8",', 'cacheName: "anest-assist-v1.9",'),
    ("· ROL · 58 PRUEBAS", "· ROL · 59 PRUEBAS"),
    ("PRODID:-//Anest Assist v1.8//ES-MX//EN", "PRODID:-//Anest Assist v1.9//ES-MX//EN"),
    ("DETERMINÍSTICO (58 PRUEBAS)", "DETERMINÍSTICO (59 PRUEBAS)"),
    ("t(\"01. CACHE_NAME === 'anest-assist-v1.8'\", ANEST_CFG.cacheName === \"anest-assist-v1.8\");", "t(\"01. CACHE_NAME === 'anest-assist-v1.9'\", ANEST_CFG.cacheName === \"anest-assist-v1.9\");"),
    ('ANEST_CFG.version === "1.8");', 'ANEST_CFG.version === "1.9");'),
])
wr(H, s)
w = rd(W)
w = rep(w, "Anest Assist v1.8", "Anest Assist v1.9")
w = rep(w, 'const CACHE_NAME = "anest-assist-v1.8";', 'const CACHE_NAME = "anest-assist-v1.9";')
wr(W, w)
print("ok anest v1.9 (59 pruebas)")
