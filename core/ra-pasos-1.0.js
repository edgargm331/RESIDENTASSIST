/* RAPasos 1.0 · Resident Assist — barra guiada del paciente activo (Bloque 4 del Pulido Final, fila 124).
 *
 * Con un paciente activo muestra arriba «1 Ficha → 2 Escalas / HC → 3 Nota → 4 Receta y cierre» y un botón
 * «Siguiente paso: … →»; en el último paso, el cierre que dé la app (p. ej. «Guardar consulta en Expediente»).
 * Sin paciente activo no se ve: las 5 pestañas quedan libres para consultar dosis o escalas en 1 toque.
 * No guarda nada, no usa la red y no lee datos clínicos: la app le da el rótulo del paciente (iniciales y edad).
 * Si la app no sabe en qué paso está (p. ej. en «Más»), se queda marcado el último paso de ese mismo paciente.
 * ES5 (mismo estilo que los demás núcleos que cargan apps ES5).
 *
 * API:
 *   RAPasos.mount({ host, pasos: [{ id, etiqueta, ir }], paciente: () => "J.P. · 34 a" | "", actual: () => id | "",
 *                   cierre: { etiqueta, ir } })  -> { refresh(), el, destroy() } | null
 *   RAPasos.selfTest() -> [{ name, ok }]
 */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";

  function esc(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function mount(opts) {
    var o = opts || {};
    var host = o.host;
    var pasos = Object.prototype.toString.call(o.pasos) === "[object Array]" ? o.pasos : [];
    if (!host || !host.parentNode || !pasos.length) return null;
    var el = document.createElement("nav");
    el.className = "rap-bar hidden";
    el.setAttribute("aria-label", "Pasos de la consulta");
    host.parentNode.insertBefore(el, host);
    var ultimo = "", ultimoPx = "";

    function indice(id) {
      for (var i = 0; i < pasos.length; i++) if (pasos[i].id === id) return i;
      return -1;
    }
    /* En el teléfono los pasos se deslizan de lado: deja a la vista el paso actual y el que sigue. */
    function enfocar(ci) {
      var ol = el.querySelector(".rap-pasos");
      if (!ol) return;
      var items = ol.children;
      if (ci < 0 || !items[ci]) { ol.scrollLeft = 0; return; }
      var cur = items[ci], nxt = items[Math.min(ci + 1, items.length - 1)];
      var x = Math.max(0, nxt.offsetLeft + nxt.offsetWidth - ol.clientWidth);
      if (x > cur.offsetLeft) x = cur.offsetLeft;
      ol.scrollLeft = x;
    }
    function render() {
      var px = "";
      try { px = typeof o.paciente === "function" ? String(o.paciente() || "") : ""; } catch (e) { px = ""; }
      if (!px) { el.className = "rap-bar hidden"; el.innerHTML = ""; ultimo = ""; ultimoPx = ""; return; }
      if (px !== ultimoPx) { ultimoPx = px; ultimo = ""; }
      var cur = "";
      try { cur = typeof o.actual === "function" ? String(o.actual() || "") : ""; } catch (e2) { cur = ""; }
      if (indice(cur) >= 0) ultimo = cur; else cur = ultimo;
      var ci = indice(cur);
      var html = '<ol class="rap-pasos">';
      for (var i = 0; i < pasos.length; i++) {
        var clase = "rap-paso" + (i === ci ? " rap-on" : "") + (ci > i ? " rap-hecho" : "");
        html += '<li><button type="button" class="' + clase + '" data-rap="' + i + '"' + (i === ci ? ' aria-current="step"' : "") + '><span class="rap-n">' + (i + 1) + "</span>" + esc(pasos[i].etiqueta) + "</button></li>";
      }
      html += '</ol><span class="rap-px" title="Paciente activo">' + esc(px) + "</span>";
      var sig = ci < 0 ? 0 : ci + 1;
      if (sig < pasos.length) html += '<button type="button" class="rap-sig" data-rap="' + sig + '">Siguiente paso: ' + esc(pasos[sig].etiqueta) + " →</button>";
      else if (o.cierre && typeof o.cierre.ir === "function") html += '<button type="button" class="rap-sig rap-cierre" data-rap-cierre="1">' + esc(o.cierre.etiqueta || "Cerrar consulta") + " →</button>";
      el.innerHTML = html;
      el.className = "rap-bar";
      enfocar(ci);
    }
    el.addEventListener("click", function (e) {
      var t = e.target;
      while (t && t !== el && !(t.getAttribute && (t.getAttribute("data-rap") !== null || t.getAttribute("data-rap-cierre") !== null))) t = t.parentNode;
      if (!t || t === el) return;
      try {
        if (t.getAttribute("data-rap-cierre") !== null) o.cierre.ir();
        else { var p = pasos[Number(t.getAttribute("data-rap"))]; if (p && typeof p.ir === "function") p.ir(); }
      } catch (err) {}
      render();
    });
    render();
    return { refresh: render, el: el, destroy: function () { if (el.parentNode) el.parentNode.removeChild(el); } };
  }

  function selfTest() {
    var out = [];
    var t = function (name, fn) { var ok = false; try { ok = !!fn(); } catch (e) { ok = false; } out.push({ name: name, ok: ok }); };
    if (typeof document === "undefined") return out;
    var caja = document.createElement("div"), host = document.createElement("div");
    caja.appendChild(host);
    var px = "", actual = "", ido = [], cerrado = 0;
    var bar = mount({ host: host, paciente: function () { return px; }, actual: function () { return actual; },
      pasos: [{ id: "a", etiqueta: "Ficha", ir: function () { ido.push("a"); } }, { id: "b", etiqueta: "Nota", ir: function () { ido.push("b"); actual = "b"; } }],
      cierre: { etiqueta: "Guardar <consulta>", ir: function () { cerrado++; } } });
    var on = function () { var b = bar.el.querySelector(".rap-on"); return b ? b.textContent : ""; };
    t("Sin paciente activo la barra no se ve", function () { return !!bar && /hidden/.test(bar.el.className) && bar.el.innerHTML === ""; });
    px = "J.P. · 34 a"; bar.refresh();
    t("Con paciente: rótulo, pasos numerados y «Siguiente paso» al primero", function () {
      return !/hidden/.test(bar.el.className) && bar.el.querySelectorAll(".rap-paso").length === 2 && /Siguiente paso: Ficha →/.test(bar.el.textContent) && bar.el.querySelector(".rap-px").textContent === "J.P. · 34 a";
    });
    actual = "a"; bar.refresh();
    t("Paso actual marcado y «Siguiente paso» al que sigue", function () { return on().indexOf("Ficha") > 0 && /Siguiente paso: Nota →/.test(bar.el.textContent); });
    t("Tocar «Siguiente paso» corre la acción del paso y marca los anteriores como hechos", function () {
      bar.el.querySelector(".rap-sig").click();
      return ido.join(",") === "b" && !!bar.el.querySelector(".rap-hecho") && !!bar.el.querySelector(".rap-cierre");
    });
    actual = ""; bar.refresh();
    t("Si la app no sabe el paso, se queda el último del mismo paciente", function () { return on().indexOf("Nota") > 0 && !!bar.el.querySelector(".rap-cierre"); });
    t("En el último paso aparece el cierre (escapado) y lo ejecuta", function () {
      var c = bar.el.querySelector(".rap-cierre");
      var okTxt = c.innerHTML.indexOf("&lt;consulta&gt;") >= 0;
      c.click();
      return okTxt && cerrado === 1;
    });
    px = "K.L. · 50 a"; bar.refresh();
    t("Otro paciente empieza de cero", function () { return on() === "" && /Siguiente paso: Ficha →/.test(bar.el.textContent); });
    t("destroy quita la barra", function () { bar.destroy(); return caja.querySelectorAll(".rap-bar").length === 0; });
    return out;
  }

  root.RAPasos = { version: VERSION, mount: mount, selfTest: selfTest };
})(typeof window !== "undefined" ? window : this);
