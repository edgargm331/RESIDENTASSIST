# Ayudante común de la interacción de las apps de estudio (Study, ENARM, USMLE), 6 dic 2026.
# Pedido del médico: «más accesibles y funcionales, con interacción fluida para cualquier persona».
# RA_FLOW 1.0: pantalla enfocada al estudiar (sin barra de pestañas), barra de avance con «×»,
# botón principal fijo abajo, ✓/✗ en las opciones, aviso para lector de pantalla, teclado,
# tarjetas que se voltean al tocarlas y se califican deslizando, y piso de accesibilidad
# (44 px, letra de 13 px, prefers-reduced-motion). Solo interacción: sin cambios de contenido
# clínico ni de claves de localStorage.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def rd(p): return io.open(p, encoding="utf-8", newline="").read().replace(chr(13) + chr(10), chr(10))
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)


def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:90], c, n); return s.replace(a, b)


FLOW_CSS = """
    /* RA_FLOW 1.0 · Interacción de estudio (pantalla enfocada, gestos, teclado y accesibilidad) */
    .ra-sr { position: absolute !important; width: 1px; height: 1px; margin: -1px; padding: 0; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0; }
    .ra-top { display: flex; align-items: center; gap: 10px; margin: 0 0 12px; }
    .ra-x { flex: none; width: 44px; height: 44px; border-radius: 14px; border: 1px solid var(--line-2); background: var(--tint-1); color: var(--text); font-size: 26px; line-height: 1; display: inline-flex; align-items: center; justify-content: center; padding: 0 0 2px; }
    .ra-top-mid { flex: 1 1 auto; min-width: 0; }
    .ra-top-txt { display: flex; justify-content: space-between; gap: 10px; font-size: 13px; color: var(--muted); font-weight: 600; margin-bottom: 6px; }
    .ra-top-txt span:first-child { flex: none; white-space: nowrap; }
    .ra-top-txt span:last-child { min-width: 0; text-align: right; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .ra-bar { height: 6px; border-radius: 999px; background: var(--tint-2); overflow: hidden; }
    .ra-bar i { display: block; height: 100%; border-radius: 999px; background: var(--gold); transition: width 0.25s ease; }
    body.ra-foco .bottom-nav, body.ra-foco .app-foot { display: none !important; }
    body.ra-foco main { padding-bottom: calc(28px + env(safe-area-inset-bottom)); }
    .ra-dock { position: sticky; bottom: calc(10px + env(safe-area-inset-bottom)); z-index: 20; margin-top: 14px; padding: 8px; border-radius: 20px; background: var(--nav-bg); -webkit-backdrop-filter: blur(16px); backdrop-filter: blur(16px); border: 1px solid var(--line-2); box-shadow: 0 10px 28px rgba(0,0,0,0.22); display: flex; flex-direction: column; gap: 8px; }
    .ra-dock .btn { width: 100%; min-height: 52px; font-size: 16px; }
    .ra-g2 { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 8px; }
    .ra-g2 .btn { flex-direction: column; gap: 2px; min-height: 60px; }
    .ra-g2 .btn small, .ra-g-mini .btn small { font-size: 13px; font-weight: 600; opacity: 0.85; }
    .ra-g-mini { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 8px; }
    .ra-g-mini .btn { min-height: 44px; font-size: 14px; padding: 6px 8px; }
    .ra-hint { text-align: center; font-size: 13px; color: var(--muted); margin-top: 10px; }
    .flash { cursor: pointer; touch-action: pan-y; -webkit-user-select: none; user-select: none; will-change: transform; }
    .flash.ra-arrastre { transition: none; }
    .flash.ra-suelta { transition: transform 0.2s ease; }
    .opt.ok, .opt.bad { font-weight: 600; }
    .opt.ok::after, .opt.bad::after { flex: none; align-self: flex-start; margin-left: auto; padding: 2px 8px; border-radius: 999px; font-size: 13px; font-weight: 800; white-space: nowrap; }
    .opt.ok::after { content: "✓ Correcta"; color: var(--ok-ink); background: var(--ok-bg); border: 1px solid var(--ok-line); }
    .opt.bad::after { content: "✗ Tu respuesta"; color: var(--danger-ink); background: var(--danger-bg); border: 1px solid var(--danger-line); }
    .ra-fb { scroll-margin-top: 90px; outline: none; }
    .ra-start { display: block; width: 100%; margin-top: 14px; padding: 18px; border-radius: 22px; border: 1px solid var(--gold-line); background: var(--gold); color: var(--gold-ink); text-align: left; font-family: inherit; }
    .ra-start b { display: block; font-size: 20px; font-weight: 800; letter-spacing: -0.01em; }
    .ra-start span { display: block; margin-top: 4px; font-size: 14px; font-weight: 600; opacity: 0.9; }
    .ra-cont { display: flex; align-items: center; gap: 12px; width: 100%; margin-top: 10px; padding: 14px; border-radius: 18px; border: 1px solid var(--gold-line); background: var(--card); color: var(--text); text-align: left; font-family: inherit; }
    .ra-cont .ra-cont-main { flex: 1 1 auto; min-width: 0; }
    .ra-cont .ra-cont-k { display: block; font-size: 13px; font-weight: 700; color: var(--gold-text); }
    .ra-cont .ra-cont-t { display: block; font-size: 15px; font-weight: 700; margin-top: 2px; }
    .ra-cont .ra-cont-s { display: block; font-size: 13px; color: var(--muted); margin-top: 2px; }
    .ra-meta { margin-top: 14px; }
    .ra-meta .ra-top-txt { margin-bottom: 6px; }
    .ra-seg2 { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 4px; padding: 4px; border-radius: 15px; background: var(--tint-2); border: 1px solid var(--line); margin: 0 0 14px; }
    .ra-seg2 button { min-height: 44px; border: none; border-radius: 11px; background: none; color: var(--muted); font-size: 14.5px; font-weight: 700; font-family: inherit; }
    .ra-seg2 button.on { background: var(--card); color: var(--gold-text); box-shadow: 0 1px 0 var(--line-2); }
    /* Piso de accesibilidad: blancos de 44 px y letra de al menos 13 px */
    .hbtn { min-height: 44px; min-width: 44px; }
    .chip, .seg button, .back, .link-gold, .btn-sm { min-height: 44px !important; }
    .mini-label, .kpi-lbl, .topic-sub, .flash-meta, .q-meta, .a-sub, .plan-day-top, .plan-day-sub, .cfg-help, .ref-text, .flash-ref { font-size: 13px !important; }
    .tag { font-size: 12.5px; letter-spacing: 0.05em; }
    .nav-btn { font-size: 12px !important; }
    .opt { min-height: 48px; }
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
    }
"""

FLOW_JS = r"""
  <script>
  /* RA_FLOW 1.0 · capa común de interacción de Study, ENARM y USMLE (sin red, sin diálogos nativos) */
  (function () {
    "use strict";
    var RF = window.RAFlow = { version: "1.0" };
    function reduce() { try { return !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches); } catch (_) { return false; } }
    RF.reduce = reduce;
    function liveEl() {
      var el = document.getElementById("ra-sr");
      if (!el) { el = document.createElement("div"); el.id = "ra-sr"; el.className = "ra-sr"; el.setAttribute("role", "status"); el.setAttribute("aria-live", "assertive"); document.body.appendChild(el); }
      return el;
    }
    RF.say = function (txt) { var el = liveEl(); el.textContent = ""; setTimeout(function () { el.textContent = String(txt || ""); }, 40); RF.last = String(txt || ""); };
    RF.top = function (o) {
      var i = Math.max(0, o.i || 0), n = Math.max(1, o.n || 1), w = Math.round(Math.min(100, (i / n) * 100));
      return '<div class="ra-top" data-ra-run="1"><button type="button" class="ra-x" data-ra-x="1" ' + (o.exitAttr || "") + ' aria-label="Salir. Tu avance queda guardado">×</button>' +
        '<div class="ra-top-mid"><div class="ra-top-txt"><span>' + (o.left || "") + "</span><span>" + (o.right || "") + "</span></div>" +
        '<div class="ra-bar" role="progressbar" aria-label="Avance" aria-valuemin="0" aria-valuemax="' + n + '" aria-valuenow="' + i + '"><i style="width:' + w + '%"></i></div></div></div>';
    };
    RF.feedback = function (ok, txt, box) {
      RF.say(txt);
      try { if (navigator.vibrate && !reduce()) navigator.vibrate(ok ? 18 : [40, 50, 40]); } catch (_) {}
      var fb = box && box.querySelector(".ra-fb");
      if (!fb) return;
      fb.setAttribute("tabindex", "-1");
      try { fb.scrollIntoView({ block: "center", behavior: reduce() ? "auto" : "smooth" }); } catch (_) { fb.scrollIntoView(); }
      try { fb.focus({ preventScroll: true }); } catch (_) {}
    };
    RF.sync = function () {
      var on = !!document.querySelector(".tab-panel.active [data-ra-run]");
      if (document.body.classList.contains("ra-foco") !== on) document.body.classList.toggle("ra-foco", on);
      return on;
    };
    function scope() { var r = document.querySelector(".tab-panel.active [data-ra-run]"); return r ? r.closest(".tab-panel") : null; }
    function hit(sc, sel) { var el = sc && sc.querySelector(sel); if (el && !el.disabled) { el.click(); return true; } return false; }
    RF.key = function (e) {
      if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey) return false;
      var tg = e.target;
      if (tg && (/^(INPUT|TEXTAREA|SELECT)$/.test(tg.tagName) || tg.isContentEditable)) return false;
      var sh = document.getElementById("sheet"); if (sh && sh.classList.contains("open")) return false;
      var sc = scope(); if (!sc) return false;
      var k = e.key || "", idx = -1;
      if (k.length === 1) { idx = "12345".indexOf(k); if (idx < 0) idx = "abcde".indexOf(k.toLowerCase()); }
      if (idx >= 0) {
        var ops = sc.querySelectorAll("button.opt");
        if (ops[idx] && !ops[idx].disabled) { ops[idx].click(); e.preventDefault(); return true; }
        return false;
      }
      if (k === "Enter" || k === " ") {
        if (tg && tg.tagName === "BUTTON" && tg !== document.body) return false;
        if (hit(sc, ".ra-main")) { e.preventDefault(); return true; }
        return false;
      }
      if (k === "ArrowRight") { if (hit(sc, "[data-ra-right]")) { e.preventDefault(); return true; } return false; }
      if (k === "ArrowLeft") { if (hit(sc, "[data-ra-left]")) { e.preventDefault(); return true; } return false; }
      if (k === "Escape") { if (hit(sc, "[data-ra-x]")) { e.preventDefault(); return true; } }
      return false;
    };
    document.addEventListener("keydown", RF.key);
    /* Tarjetas: tocar voltea; deslizar a la derecha = «La sabía», a la izquierda = «No la sabía» */
    var drag = null;
    document.addEventListener("pointerdown", function (e) {
      var card = e.target.closest && e.target.closest(".tab-panel.active .flash");
      if (!card || e.button > 0) return;
      drag = { card: card, x: e.clientX, y: e.clientY, dx: 0, dy: 0 };
    });
    document.addEventListener("pointermove", function (e) {
      if (!drag) return;
      drag.dx = e.clientX - drag.x; drag.dy = e.clientY - drag.y;
      if (Math.abs(drag.dx) > 12 && Math.abs(drag.dx) > Math.abs(drag.dy) && !reduce()) {
        drag.card.classList.add("ra-arrastre");
        drag.card.style.transform = "translateX(" + drag.dx + "px) rotate(" + (drag.dx / 28) + "deg)";
      }
    });
    function soltar(e) {
      if (!drag) return;
      var d = drag; drag = null;
      d.card.classList.remove("ra-arrastre"); d.card.classList.add("ra-suelta"); d.card.style.transform = "";
      setTimeout(function () { d.card.classList.remove("ra-suelta"); }, 220);
      if (e.type === "pointercancel") return;
      RF.gesto(d.dx, d.dy);
    }
    RF.gesto = function (dx, dy) {
      var sc = scope(); if (!sc) return "";
      if (Math.abs(dx) >= 70 && Math.abs(dx) > Math.abs(dy) * 1.3) {
        if (hit(sc, dx > 0 ? "[data-ra-right]" : "[data-ra-left]")) return dx > 0 ? "derecha" : "izquierda";
        if (hit(sc, "[data-ra-flip]")) return "voltear";
        return "";
      }
      if (Math.abs(dx) < 10 && Math.abs(dy) < 10 && hit(sc, "[data-ra-flip]")) return "voltear";
      return "";
    };
    document.addEventListener("pointerup", soltar);
    document.addEventListener("pointercancel", soltar);
    function arrancar() {
      var main = document.querySelector("main");
      if (main && window.MutationObserver) new MutationObserver(function () { RF.sync(); }).observe(main, { childList: true, subtree: true, attributes: true, attributeFilter: ["class"] });
      liveEl(); RF.sync();
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", arrancar); else arrancar();
  })();
  </script>
"""


def inject(s, cfg_marker):
    """Agrega el CSS al final del primer <style> y el script RA_FLOW antes del script principal de la app."""
    assert "RA_FLOW" not in s, "RA_FLOW ya está en el archivo"
    i = s.index("</style>")
    s = s[:i] + FLOW_CSS.lstrip("\n") + "  " + s[i:]
    j = s.index(cfg_marker); k = s.rindex("<script", 0, j); k = s.rindex("\n", 0, k) + 1
    return s[:k] + FLOW_JS.lstrip("\n") + s[k:]
