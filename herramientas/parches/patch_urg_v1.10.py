# Urg v1.9 -> v1.10: protocolos de Recetas en 2 columnas compactas y protocolo cargado marcado en dorado. Solo presentación. 61 -> 62 pruebas.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el rediseño de Recetas el mismo día.
# Urg no tiene guía en texto (cada protocolo carga fármacos a la receta): aquí se arregla la lista (antes una sola columna de tarjetas grandes
# y sin marca del protocolo cargado). Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage. ES5.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "urg", "index.html"); W = os.path.join(ROOT, "apps", "urg", "sw.js")
s = rd(H)
s = rep(s, eol(s, "    .step-hdr { scroll-margin-top: 84px; }\n"), eol(s,
    "    /* v1.10 · Recetas: los 8 protocolos en 2 columnas compactas (icono y número de fármacos arriba) */\n"
    "    #proto-list { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }\n"
    "    #proto-list .tile { grid-template-columns: 34px minmax(0, 1fr); grid-template-areas: \"ico val\" \"body body\"; gap: 10px; padding: 14px; border-radius: 18px; }\n"
    "    #proto-list .tile-ico { grid-area: ico; }\n"
    "    #proto-list .tile-val { grid-area: val; justify-self: end; margin-top: 4px; }\n"
    "    #proto-list .tile-body { grid-area: body; }\n"
    "    #proto-list .tile-title { font-size: 15px; line-height: 1.25; }\n"
    "    #proto-list .tile-sub { font-size: 12.5px; margin-top: 4px; line-height: 1.3; }\n"
    "    .step-hdr { scroll-margin-top: 84px; }\n"))
s = rep(s, eol(s,
    "        if (!proto) return;\n"
    "        state.rxItems = proto.items.map(function (m) { return Object.assign({}, m); });\n"),
    eol(s,
    "        if (!proto) return;\n"
    "        markActiveProto(pid);\n"
    "        state.rxItems = proto.items.map(function (m) { return Object.assign({}, m); });\n"))
s = rep(s, eol(s, "  function buildRxText(items, safety) {\n"), eol(s,
    "  /* v1.10 · Marca en dorado el protocolo cargado (solo presentación) */\n"
    "  function markActiveProto(pid) {\n"
    "    qAll(\"#proto-list .tile\").forEach(function (t) { t.classList.toggle(\"active\", t.getAttribute(\"data-proto\") === pid); });\n"
    "  }\n\n"
    "  function buildRxText(items, safety) {\n"))
s = rep(s, eol(s, "\n    var passed = results.filter(function (r) { return r.pass; }).length;\n"), eol(s,
    "\n    /* 62: v1.10 · protocolos en 2 columnas y marca del protocolo cargado (solo presentación) (ES5) */\n"
    "    var pl62 = $(\"proto-list\"), t62 = qAll(\"#proto-list .tile\"), prev62 = [], ok62 = false, d62 = \"\";\n"
    "    try {\n"
    "      t62.forEach(function (t) { prev62.push(t.classList.contains(\"active\")); });\n"
    "      var id62 = t62.length ? t62[1].getAttribute(\"data-proto\") : \"\";\n"
    "      markActiveProto(id62);\n"
    "      var act62 = qAll(\"#proto-list .tile.active\");\n"
    "      ok62 = !!pl62 && getComputedStyle(pl62).display === \"grid\" && t62.length === URG_PROTOCOLS.length && act62.length === 1 && act62[0].getAttribute(\"data-proto\") === id62;\n"
    "      d62 = \"display \" + (pl62 ? getComputedStyle(pl62).display : \"sin lista\") + \" · tarjetas \" + t62.length + \" · activas \" + act62.length;\n"
    "    } catch (e62) { d62 = String(e62 && e62.message || e62); }\n"
    "    t62.forEach(function (t, i) { t.classList.toggle(\"active\", !!prev62[i]); });\n"
    "    check(\"62. v1.10: protocolos de Recetas en 2 columnas y protocolo cargado marcado en dorado (solo presentación)\", ok62, d62);\n"
    "\n    var passed = results.filter(function (r) { return r.pass; }).length;\n"))
s = bump(s, [
    ("<strong>Urg Assist v1.9 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.10 · Motor determinístico offline</strong>"),
    ("<div><strong>Urg Assist v1.9</strong> · Resident Assist", "<div><strong>Urg Assist v1.10</strong> · Resident Assist"),
    ('<span class="ver-chip">Urg v1.9</span>', '<span class="ver-chip">Urg v1.10</span>'),
    ("<!-- Suite de 61 pruebas determinísticas -->", "<!-- Suite de 62 pruebas determinísticas -->"),
    ("Autodiagnóstico Clínico Determinístico (61 pruebas)", "Autodiagnóstico Clínico Determinístico (62 pruebas)"),
])
wr(H, s)
w = rd(W)
w = rep(w, "Urg Assist v1.9", "Urg Assist v1.10")
w = rep(w, 'const CACHE_NAME = "urg-assist-v1.9";', 'const CACHE_NAME = "urg-assist-v1.10";')
wr(W, w)
print("ok urg v1.10 (62 pruebas)")
