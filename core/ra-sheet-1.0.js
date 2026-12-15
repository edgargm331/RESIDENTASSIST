/* core/ra-sheet-1.0.js — Ergonomía iPhone para hojas modales (teclado iOS visualViewport, foco visible y gesto deslizar para cerrar).
 * ES5 estricto (var y function), cero dependencias externas y sin acceso a almacenamiento del navegador.
 */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var SHEET_SEL = ".modal, .rahc-modal, .ras-sheet, .ra-sc-sheet";
  var BG_SEL = ".modal-backdrop.open, .modal-bg.open, .rahc-bg.open, .ras-bg.open, .ra-sc-bg.open";
  var HANDLE_SEL = ".modal-grab, .rahc-grab, .modal-head, .modal-hd, .rahc-hd, .ras-hd, .ra-sc-hd";
  var INTERACTIVE_SEL = "button, a, input, select, textarea, label";
  var CLOSE_BTN_SEL = '[id^="btn-close-"], .rahc-close, [aria-label*="Cerrar"], [aria-label*="Cancelar"], .ras-hd button';

  function num(v, fallback) {
    var n = Number(v);
    return isFinite(n) && n >= 0 ? n : fallback;
  }

  function computeViewport(innerH, vvH, vvTop) {
    var ih = num(innerH, 0);
    var vh = num(vvH, ih);
    var top = num(vvTop, 0);
    if (!vh && ih) vh = ih;
    var inset = ih > 0 && vh > 0 ? Math.max(0, Math.round(ih - vh - top)) : 0;
    return {
      vvh: Math.round(vh),
      kbInset: inset,
      kbOpen: inset >= 110
    };
  }

  function shouldDismiss(dy, dt) {
    var dY = Number(dy);
    var dT = Number(dt);
    if (!isFinite(dY) || dY <= 0) return false;
    if (dY >= 72) return true;
    return dY >= 40 && isFinite(dT) && dT > 0 && dT < 220;
  }

  function findClosest(el, sel) {
    var cur = el;
    while (cur && cur.nodeType === 1) {
      if (typeof cur.matches === "function") {
        try {
          if (cur.matches(sel)) return cur;
        } catch (e) {}
      }
      cur = cur.parentNode;
    }
    return null;
  }

  function closeBackdrop(backdrop) {
    if (!backdrop) return false;
    var btn = null;
    if (typeof backdrop.querySelector === "function") {
      try {
        btn = backdrop.querySelector(CLOSE_BTN_SEL);
      } catch (e) {}
    }
    if (btn && typeof btn.click === "function") {
      btn.click();
      return true;
    }
    if (backdrop.classList && typeof backdrop.classList.remove === "function") {
      backdrop.classList.remove("open");
      return true;
    }
    return false;
  }

  function bind(doc, win) {
    var d = doc || (typeof document !== "undefined" ? document : null);
    var w = win || root;
    if (!d || !w) return false;
    if (d.__raSheetBound) return true;
    d.__raSheetBound = true;

    function syncViewport() {
      var vv = w.visualViewport;
      var ih = w.innerHeight || (d.documentElement && d.documentElement.clientHeight) || 0;
      var vh = vv && vv.height ? vv.height : ih;
      var vtop = vv && typeof vv.offsetTop === "number" ? vv.offsetTop : 0;
      var info = computeViewport(ih, vh, vtop);
      var rootEl = d.documentElement;
      if (!rootEl || !rootEl.style) return info;
      if (info.vvh > 0) rootEl.style.setProperty("--ra-vvh", info.vvh + "px");
      rootEl.style.setProperty("--ra-kb-inset", info.kbInset + "px");
      if (rootEl.classList && typeof rootEl.classList.toggle === "function") {
        rootEl.classList.toggle("ra-kb-open", !!info.kbOpen);
      }
      return info;
    }

    syncViewport();

    if (w.visualViewport && typeof w.visualViewport.addEventListener === "function") {
      w.visualViewport.addEventListener("resize", syncViewport);
      w.visualViewport.addEventListener("scroll", syncViewport);
    }
    if (typeof w.addEventListener === "function") {
      w.addEventListener("resize", syncViewport);
      w.addEventListener("orientationchange", syncViewport);
    }

    var focusTimer = null;
    if (typeof d.addEventListener === "function") {
      d.addEventListener("focusin", function (e) {
        var target = e && e.target;
        if (!target || target.nodeType !== 1) return;
        if (!findClosest(target, "input, textarea, select")) return;
        if (!findClosest(target, SHEET_SEL)) return;
        if (focusTimer) clearTimeout(focusTimer);
        focusTimer = setTimeout(function () {
          try {
            if (typeof target.scrollIntoView === "function") {
              target.scrollIntoView({ block: "nearest", behavior: "smooth" });
            }
          } catch (err) {}
        }, 120);
      });

      var drag = null;

      d.addEventListener("touchstart", function (e) {
        var touches = e && e.touches;
        var t;
        var sheet;
        var target;
        var rect;
        var onHandle;
        var nearTop;
        if (!touches || touches.length !== 1) return;
        t = touches[0];
        target = e.target;
        sheet = findClosest(target, SHEET_SEL);
        if (!sheet) return;
        if (findClosest(target, INTERACTIVE_SEL)) return;
        onHandle = !!findClosest(target, HANDLE_SEL);
        nearTop = false;
        if (!onHandle && (sheet.scrollTop || 0) <= 0 && typeof sheet.getBoundingClientRect === "function") {
          rect = sheet.getBoundingClientRect();
          nearTop = rect && (t.clientY - rect.top) <= 56;
        }
        if (!onHandle && !nearTop) return;
        drag = {
          sheet: sheet,
          startX: t.clientX,
          startY: t.clientY,
          dy: 0,
          t0: new Date().getTime(),
          active: false
        };
      }, { passive: true });

      d.addEventListener("touchmove", function (e) {
        var touches = e && e.touches;
        var t;
        var dx;
        var dy;
        if (!drag || !touches || touches.length !== 1) return;
        t = touches[0];
        dx = Math.abs(t.clientX - drag.startX);
        dy = t.clientY - drag.startY;
        if (dy <= 0 || (!drag.active && dx > dy)) {
          if (dx > 16) drag = null;
          return;
        }
        drag.active = true;
        drag.dy = dy;
        if (drag.sheet && drag.sheet.style) {
          drag.sheet.style.transition = "none";
          drag.sheet.style.transform = "translateY(" + Math.round(dy) + "px)";
        }
      }, { passive: true });

      function finishDrag() {
        var cur = drag;
        var dt;
        var backdrop;
        drag = null;
        if (!cur || !cur.active) return;
        dt = new Date().getTime() - cur.t0;
        if (cur.sheet && cur.sheet.style) {
          cur.sheet.style.transition = "";
          cur.sheet.style.transform = "";
        }
        if (shouldDismiss(cur.dy, dt)) {
          backdrop = findClosest(cur.sheet, BG_SEL);
          closeBackdrop(backdrop);
        }
      }

      d.addEventListener("touchend", finishDrag, { passive: true });
      d.addEventListener("touchcancel", finishDrag, { passive: true });
    }

    return true;
  }

  if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", function () { bind(document, root); });
    } else {
      bind(document, root);
    }
  }

  var api = {
    version: VERSION,
    computeViewport: computeViewport,
    shouldDismiss: shouldDismiss,
    bind: bind
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  } else {
    root.RASheet = api;
  }
})(typeof window !== "undefined" ? window : globalThis);
