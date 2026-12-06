# Ayudante de los parches de la etiqueta de versión en teléfono (6 dic 2026).
# En <= 430 px la etiqueta del título muestra solo la versión («v1.11»): el prefijo («PSIQ · ») va en <span class="pill-pre"> y se oculta.
# El texto completo de la etiqueta no cambia (textContent igual), así que las pruebas y el e2e que lo leen siguen igual.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, add_test, bump

CSS = "    /* v-pill-pre: en teléfono la etiqueta del título muestra solo la versión (el nombre ya está al lado) */\n" \
      "    @media (max-width: 430px) { h1 .pill-pre { display: none; } }\n"


def test_js(label):
    return ('["%s", () => { const h = document.querySelector("h1"), pre = h && h.querySelector(".pill-pre"); if (!pre) return false; '
            'const chica = matchMedia("(max-width: 430px)").matches, oculto = getComputedStyle(pre).display === "none"; '
            'return chica ? oculto && h.scrollWidth <= h.clientWidth + 1 : !oculto; }],\n') % label


def patch(app, cls, pre, vo, vn, test_anchor, test_indent, test_label, pairs, sw_pairs):
    H = os.path.join(ROOT, "apps", app, "index.html"); W = os.path.join(ROOT, "apps", app, "sw.js")
    s = rd(H)
    s = rep(s, '<span class="%s">%s · v%s</span>' % (cls, pre, vo), '<span class="%s"><span class="pill-pre">%s · </span>v%s</span>' % (cls, pre, vn))
    s = rep(s, eol(s, "  </style>\n"), eol(s, CSS + "  </style>\n"))
    s = add_test(s, test_anchor, test_indent + test_js(test_label))
    s = bump(s, pairs)
    wr(H, s)
    w = rd(W)
    w = bump(w, sw_pairs)
    wr(W, w)
    print("ok %s v%s" % (app, vn))
