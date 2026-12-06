# Ayudante común del rediseño visual de la guía de protocolo (Recetas), 5 dic 2026.
# Solo presentación: RA_PV lee el texto del contenedor original (que se queda en el DOM, oculto)
# y dibuja una vista en tarjetas. Copiar guía / Enviar a Nota siguen leyendo el texto original.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)


def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:90], c, n); return s.replace(a, b)


PV_CSS = """
    /* RA_PV 1.1 · Guía de protocolo legible (solo presentación; el texto original queda intacto para Copiar y Nota) */
    .pv-src { display: none !important; }
    .pv { display: flex; flex-direction: column; gap: 8px; margin-top: 12px; }
    .pv:empty { display: none; }
    .pv-head { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
    .pv-title { font-family: var(--font-display, Georgia, serif); font-weight: 600; font-size: 18px; line-height: 1.2; color: var(--text); letter-spacing: -0.01em; width: 100%; }
    .pv-title.pv-caps { font-family: var(--font, system-ui, sans-serif); font-size: 12px; font-weight: 700; letter-spacing: 0.08em; color: var(--gold-text); }
    .pv-chip.is-danger, .pv-title.is-danger { color: var(--danger-ink); border-color: var(--danger-line); background: var(--danger-bg); }
    .pv-title.is-danger { background: transparent; }
    .pv.is-collapsed { max-height: 230px; overflow: hidden; -webkit-mask-image: linear-gradient(to bottom, #000 72%, transparent); mask-image: linear-gradient(to bottom, #000 72%, transparent); }
    .pv-chip { display: inline-flex; align-items: center; padding: 4px 10px; border-radius: 999px; border: 1px solid var(--gold-line); background: var(--gold-soft); color: var(--gold-text); font-size: 11.5px; font-weight: 600; line-height: 1.3; }
    .pv-src-line { font-size: 12.5px; line-height: 1.45; color: var(--muted); padding: 8px 12px; border-radius: 12px; background: var(--inset); border: 1px solid var(--line); }
    .pv-src-line b { color: var(--text); font-weight: 600; }
    .pv-sec { margin: 8px 2px 0; font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--gold-text); }
    .pv-step { display: grid; grid-template-columns: 24px minmax(0, 1fr); gap: 10px; align-items: start; padding: 11px 12px; border-radius: 14px; background: var(--inset); border: 1px solid var(--line); font-size: 14px; line-height: 1.5; color: var(--text); overflow-wrap: anywhere; }
    .pv-num { width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center; background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); font-size: 12px; font-weight: 700; font-variant-numeric: tabular-nums; }
    .pv-dot { display: block; width: 7px; height: 7px; border-radius: 50%; background: var(--gold); margin: 8px auto 0; }
    .pv-sub { margin-left: 34px; padding: 8px 12px; font-size: 13.5px; }
    .pv-sub .pv-dot { width: 5px; height: 5px; background: var(--muted); }
    .pv-step b { font-weight: 700; color: var(--text); }
    .pv-step.is-danger { background: var(--danger-bg); border-color: var(--danger-line); }
    .pv-step.is-danger .pv-num { background: transparent; border-color: var(--danger-line); color: var(--danger-ink); }
    .pv-step.is-danger .pv-dot { background: var(--danger-ink); }
    .pv-step.is-warn { background: var(--warn-bg); border-color: var(--warn-line); }
    .pv-step.is-warn .pv-dot { background: var(--warn-ink); }
    .pv-meta { display: grid; grid-template-columns: 74px minmax(0, 1fr); gap: 8px; margin-top: 6px; padding-top: 6px; border-top: 1px dashed var(--line); font-size: 13px; color: var(--text); }
    .pv-meta-k { font-size: 10.5px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); padding-top: 2px; }
    .pv-note { font-size: 13px; line-height: 1.45; padding: 9px 12px; border-radius: 12px; background: var(--warn-bg); border: 1px solid var(--warn-line); color: var(--warn-ink); }
    .pv-p { font-size: 14px; line-height: 1.5; color: var(--text); padding: 0 2px; }
    .pv-p.is-danger { color: var(--danger-ink); }
    .pv-pp { display: inline-block; padding: 0 6px; border-radius: 6px; background: var(--warn-bg); border: 1px solid var(--warn-line); color: var(--warn-ink); font-size: 0.86em; font-weight: 600; white-space: nowrap; }
    @media print { .pv { display: none !important; } .pv-src { display: block !important; } }
"""

PV_JS = r"""<script>
/* RA_PV 1.1 · Vista legible de la guía de protocolo (Resident Assist, 5 dic 2026).
   Solo presentación: lee el texto del contenedor original, que se queda en el DOM (oculto)
   para Copiar guía y Enviar a Nota. Todo se escribe con textContent (sin innerHTML). */
(function () {
  "use strict";
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function rich(parent, s) {
    String(s).split(/(POR PRECISAR)/).forEach(function (part) {
      if (!part) return;
      if (part === "POR PRECISAR") parent.appendChild(el("span", "pv-pp", part));
      else parent.appendChild(document.createTextNode(part));
    });
  }
  function body(parent, s) {
    var k = s.search(/\.\s(?:Máx\.|Pediátrico|Renal):/);
    if (k > 0) {
      body(parent, s.slice(0, k + 1));
      s.slice(k + 2).split(/\.\s(?=(?:Máx\.|Pediátrico|Renal):)/).forEach(function (seg, i, a) {
        var mm = /^(Máx\.|Pediátrico|Renal):\s*([\s\S]*)$/.exec(seg), r = el("div", "pv-meta");
        if (mm) { r.appendChild(el("span", "pv-meta-k", mm[1].replace(/\.$/, ""))); var v = el("span"); rich(v, mm[2] + (i < a.length - 1 ? "." : "")); r.appendChild(v); }
        else rich(r, seg);
        parent.appendChild(r);
      });
      return;
    }
    var m = /^([^:]{2,60}?):\s+(.+)$/.exec(s);
    if (m && !/\d\s*$/.test(m[1]) && !/;/.test(m[1]) && m[1].split("(").length === m[1].split(")").length) {
      var b = el("b"); rich(b, m[1] + ":"); parent.appendChild(b); parent.appendChild(document.createTextNode(" ")); rich(parent, m[2]);
    } else rich(parent, s);
  }
  function tone(s) {
    if (/⛔|BLOQUEAD|CONTRAINDICAD|DETENER/.test(s)) return " is-danger";
    if (/⚠/.test(s)) return " is-warn";
    return "";
  }
  function row(view, cls, s, lead) {
    var r = el("div", "pv-step" + cls + tone(s)), l = el("span");
    if (lead) l = el("span", "pv-num", lead); else l.appendChild(el("span", "pv-dot"));
    r.appendChild(l); var t = el("div"); body(t, s); r.appendChild(t); view.appendChild(r);
  }
  function render(src, view, opt) {
    var txt = String(src.textContent || "").replace(/\r/g, "");
    view.textContent = "";
    if (!txt.trim()) return;
    var first = true;
    txt.split("\n").forEach(function (raw) {
      var s = raw.trim(), m, ind = /^\s/.test(raw);
      if (!s) { first = false; return; }
      if (/^[—\-=_]{6,}$/.test(s)) return; /* 1.1: líneas separadoras */
      if (first && (m = /^((?:⛔\s*)?[A-ZÁÉÍÓÚÑÜ][A-ZÁÉÍÓÚÑÜ ]{2,40}?)\s+—\s+(.+)$/.exec(s))) {
        /* 1.1: encabezado «INDICACIONES — …», «RECETA DE ALTA — …» o «⛔ BLOQUEO … — …» (TyO) */
        first = false;
        var h2 = el("div", "pv-head"), dz = /⛔/.test(m[1]);
        h2.appendChild(el("span", "pv-chip" + (dz ? " is-danger" : ""), m[1]));
        if (opt.title || dz) h2.appendChild(el("div", "pv-title pv-caps" + (dz ? " is-danger" : ""), m[2]));
        view.appendChild(h2);
        return;
      }
      if (first && (m = /^(?:PROTOCOLO:\s*|Protocolo\s+\d+\s*·\s*)(.+)$/.exec(s))) {
        first = false;
        var head = el("div", "pv-head");
        var cite = /^(.*?)\s*\(([^()]*(?:\d{4}|GPC|NOM|ADA|IDSA|AAO|ACOG|KDIGO|ESC|NICE)[^()]*)\)\s*$/.exec(m[1]);
        var tt = cite ? cite[1] : m[1];
        if (opt.title) head.appendChild(el("div", "pv-title" + (tt === tt.toUpperCase() ? " pv-caps" : ""), tt));
        if (cite) cite[2].split(/\s*·\s*/).forEach(function (c) { head.appendChild(el("span", "pv-chip", c)); });
        if (head.childNodes.length) view.appendChild(head);
        return;
      }
      first = false;
      if ((m = /^(Fuente|Marco nacional|Guía|Referencia|Parámetros)s?:\s*(.+)$/i.exec(s))) { var d = el("div", "pv-src-line"); d.appendChild(el("b", null, m[1] + ": ")); rich(d, m[2]); view.appendChild(d); return; }
      if (/^Contenido pendiente/i.test(s)) { var n = el("div", "pv-note"); rich(n, s); view.appendChild(n); return; }
      if (s.length < 90 && /:$/.test(s) && /^[A-ZÁÉÍÓÚÑÜ]{3,}/.test(s)) { view.appendChild(el("div", "pv-sec", s.replace(/:$/, ""))); return; }
      if ((m = /^(\d{1,2})[.)]\s+(.+)$/.exec(s))) return row(view, "", m[2], m[1]);
      if ((m = /^[•·]\s*(.+)$/.exec(s))) return row(view, ind ? " pv-sub" : "", m[1]);
      if ((m = /^[-–]\s+(.+)$/.exec(s))) return row(view, " pv-sub", m[1]);
      var p = el("div", "pv-p" + tone(s)); body(p, s); view.appendChild(p);
    });
  }
  function RA_PV(srcId, opt) {
    opt = opt || {};
    var src = document.getElementById(srcId);
    if (!src || src.getAttribute("data-pv")) return null;
    var view = el("div", "pv"); view.id = srcId + "-pv";
    src.setAttribute("data-pv", "1"); src.classList.add("pv-src");
    src.parentNode.insertBefore(view, src.nextSibling);
    var go = function () { render(src, view, opt); };
    new MutationObserver(go).observe(src, { childList: true, characterData: true, subtree: true });
    go();
    return view;
  }
  RA_PV.version = "1.1";
  RA_PV.render = render;
  /* Prueba determinística: muestra fija + vista real montada y texto original intacto. */
  RA_PV.selfTest = function (srcId) {
    var raw = "PROTOCOLO: PRUEBA (ADA 2024 · GPC IMSS-000-00)\nFuente: Guía 2020.\nContenido pendiente de aprobación del médico.\n1. Líquidos: NaCl 0.9 %\n• ⛔ BLOQUEADO <b>x</b>\n• Fármaco (oral): 1 g c/8 h. Máx.: 3 g/día. Pediátrico: POR PRECISAR. Renal: Sin ajuste.\nDOSIS (con máximo):\n   - sub";
    var s = el("div", null, raw), v = el("div");
    render(s, v, { title: true });
    var raw2 = "RECETA DE ALTA — ESGUINCE DE TOBILLO\n——————————————\nParámetros: Peso 70 kg\n1. Paracetamol 1 g VO c/8 h\n3. Medidas físicas:\n   • Elevación de extremidad.\n   • Carga progresiva.";
    var s2 = el("div", null, raw2), v2 = el("div");
    render(s2, v2, {});
    var ok2 = s2.textContent === raw2 && v2.querySelector(".pv-chip").textContent === "RECETA DE ALTA" && !v2.querySelector(".pv-title") &&
      v2.querySelectorAll(".pv-sub").length === 2 && v2.querySelectorAll(".pv-num").length === 2 && v2.querySelectorAll(".pv-src-line").length === 1 &&
      v2.textContent.indexOf("————") === -1;
    var ok = ok2 && s.textContent === raw &&
      v.querySelectorAll(".pv-step").length === 4 && v.querySelectorAll(".pv-num").length === 1 &&
      v.querySelectorAll(".pv-chip").length === 2 && v.querySelector(".pv-chip").textContent === "ADA 2024" &&
      v.querySelector(".pv-title").textContent === "PRUEBA" && v.querySelectorAll(".is-danger").length === 1 &&
      v.querySelectorAll(".pv-pp").length === 1 && v.querySelectorAll(".pv-meta").length === 3 &&
      v.querySelectorAll(".pv-sec").length === 1 && v.querySelectorAll(".pv-src-line").length === 1 &&
      v.querySelectorAll(".pv-note").length === 1 && v.querySelectorAll(".pv-sub").length === 1 &&
      v.innerHTML.indexOf("&lt;b&gt;x&lt;/b&gt;") !== -1 && v.querySelector(".pv-step b").textContent === "Líquidos:";
    if (!srcId) return ok;
    var src = document.getElementById(srcId), view = document.getElementById(srcId + "-pv");
    return !!(ok && src && view && src.classList.contains("pv-src") && view.previousElementSibling === src &&
      (!src.textContent.trim() || view.childElementCount > 0));
  };
  window.RA_PV = RA_PV;
})();
</script>
"""


def eol(s, t):
    """Usa el mismo fin de línea que el archivo (CRLF o LF)."""
    t = t.replace("\r\n", "\n")
    return t.replace("\n", "\r\n") if "\r\n" in s else t


def add_pv(s, inits):
    """Inserta CSS (antes de </style>) y el script RA_PV + arranque (antes de </body>)."""
    s = rep(s, "</style>", eol(s, PV_CSS) + "  </style>")
    boot = "<script>\n" + "".join('  window.RA_PV && window.RA_PV(%s);\n' % a for a in inits) + "</script>\n"
    s = rep(s, "</body>", eol(s, PV_JS + boot) + "</body>")
    return s


def add_test(s, anchor, line):
    """Agrega una prueba justo después de la apertura del arreglo de pruebas."""
    a = eol(s, anchor)
    return rep(s, a, a + eol(s, line))


def patch_a(app, name, vo, vn, po, pn, pairs, inits=('"rx-output"',)):
    """Plantilla A (APP_META + const tests = [): CSS/JS, prueba nueva, versión, contador y sw.js."""
    H = os.path.join(ROOT, "apps", app, "index.html"); W = os.path.join(ROOT, "apps", app, "sw.js")
    s = rd(H)
    s = add_pv(s, list(inits))
    test = ('          ["v%s Guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado, '
            'Máx./Pediátrico/Renal separados; el texto original para Copiar y Nota no cambia", () => !!window.RA_PV && window.RA_PV.selfTest(%s)],\n') % (vn, inits[0])
    s = add_test(s, "        const tests = [\n", test)
    s = bump(s, pairs)
    wr(H, s)
    w = rd(W)
    w = rep(w, "%s v%s" % (name, vo), "%s v%s" % (name, vn))
    w = rep(w, 'const CACHE_NAME = "%s-assist-v%s";' % (app, vo), 'const CACHE_NAME = "%s-assist-v%s";' % (app, vn))
    wr(W, w)
    print("ok %s v%s (%d pruebas)" % (app, vn, pn))


def bump(s, pairs):
    for a, b in pairs:
        s = rep(s, a, b)
    return s
