/* RAPrepara 1.0 · deja listas las apps elegidas para usarlas sin internet, desde una sola página.
   No guarda ni envía datos: solo registra el sw.js de cada app (el mismo que se registra al abrirla) y comprueba que su página ya quedó guardada.
   Cuidados que resuelve:
   · iPhone: lo guardado en Safari no pasa al ícono de la pantalla de inicio; por eso ahí primero se agrega a inicio y se prepara desde el ícono.
   · Los navegadores de Instagram, Facebook y TikTok guardan aparte (o no guardan nada): se pide abrir en Safari o Chrome.
   · «Lista» solo se dice cuando la página de la app está de verdad en la caché; si algo falla, se dice que falló. */
(function (raiz) {
  "use strict";
  var ESPERA = 180000;

  function ruta(id) { return "/apps/" + id + "/"; }
  function idValido(id) { return /^[a-z0-9]{2,12}$/.test(String(id || "")); }
  function sw(n) { n = n || raiz.navigator; try { return n && n.serviceWorker ? n.serviceWorker : null; } catch (_) { return null; } }

  /** { tipo: "interno" | "iphone-safari" | "iphone-icono" | "listo" | "sin-soporte", app, sistema } */
  function entorno(nav, pantalla) {
    nav = nav || raiz.navigator || {};
    var ua = String(nav.userAgent || ""), ios = /iPad|iPhone|iPod/.test(ua) || (nav.platform === "MacIntel" && nav.maxTouchPoints > 1), android = /Android/.test(ua);
    var instalada = pantalla != null ? !!pantalla : !!(nav.standalone || (raiz.matchMedia && (raiz.matchMedia("(display-mode: standalone)").matches || raiz.matchMedia("(display-mode: fullscreen)").matches)));
    var m = /(Instagram)|(FBAN|FBAV|FB_IAB)|(TikTok|musical_ly|BytedanceWebview|trill)|(LinkedInApp)|(Twitter|TwitterAndroid)|(WhatsApp)/i.exec(ua), nombre = m ? (m[1] ? "Instagram" : m[2] ? "Facebook" : m[3] ? "TikTok" : m[4] ? "LinkedIn" : m[5] ? "X" : "WhatsApp") : "", sistema = ios ? "iphone" : android ? "android" : "otro";
    if (m && !instalada) return { tipo: "interno", app: nombre, sistema: sistema };
    if (ios) return { tipo: instalada ? "iphone-icono" : "iphone-safari", app: "", sistema: sistema };
    if (!sw(nav)) return { tipo: "sin-soporte", app: "", sistema: sistema };
    return { tipo: "listo", app: "", sistema: sistema };
  }

  /** ¿La página de la app está guardada en este navegador? */
  function guardada(id) {
    if (!raiz.caches || !idValido(id)) return Promise.resolve(false);
    var u = ruta(id);
    return raiz.caches.match(u, { ignoreSearch: true }).then(function (r) { return r || raiz.caches.match(u + "index.html", { ignoreSearch: true }); }).then(function (r) { return !!r; }).catch(function () { return false; });
  }

  /** ¿Ya abre sin internet? Hace falta la página guardada y su propio sw.js activo (no basta el del Hub, que cubre todo el sitio). */
  function estaLista(id) {
    var s = sw(); if (!s || !idValido(id)) return Promise.resolve(false);
    return s.getRegistration(ruta(id)).then(function (reg) {
      if (!reg || new URL(reg.scope).pathname !== ruta(id) || !(reg.active || reg.waiting)) return false;
      return guardada(id);
    }).catch(function () { return false; });
  }

  function espera(reg) {
    return new Promise(function (ok, mal) {
      var w = reg.installing || reg.waiting || reg.active, reloj;
      if (!w) return mal(new Error("sin-instalador"));
      function mira() {
        if (w.state === "activated" || (w.state === "installed" && reg.active)) { limpia(); ok(); }
        else if (w.state === "redundant") { limpia(); mal(new Error("interrumpida")); }
      }
      function limpia() { clearTimeout(reloj); try { w.removeEventListener("statechange", mira); } catch (_) {} }
      reloj = setTimeout(function () { limpia(); mal(new Error("tardo-demasiado")); }, ESPERA);
      w.addEventListener("statechange", mira); mira();
    });
  }

  /** Prepara una app. Se resuelve solo si quedó guardada y se rechaza con el motivo. */
  function prepara(id) {
    var s = sw(); if (!s) return Promise.reject(new Error("sin-soporte")); if (!idValido(id)) return Promise.reject(new Error("app-desconocida"));
    return s.register(ruta(id) + "sw.js", { scope: ruta(id) }).then(espera).then(function () { return guardada(id); }).then(function (si) { if (!si) throw new Error("no-quedo-guardada"); return id; });
  }

  /** Una por una, para no saturar una conexión lenta. avisa(id, "espera" | "guardando" | "lista" | "fallo", motivo) */
  function preparaVarias(ids, avisa) {
    var r = { listas: [], fallas: [] }; avisa = avisa || function () {};
    ids.forEach(function (id) { avisa(id, "espera"); });
    return ids.reduce(function (cadena, id) {
      return cadena.then(function () { return estaLista(id); }).then(function (ya) {
        if (ya) { r.listas.push(id); avisa(id, "lista"); return; }
        avisa(id, "guardando");
        return prepara(id).then(function () { r.listas.push(id); avisa(id, "lista"); }, function (e) { r.fallas.push(id); avisa(id, "fallo", String((e && e.message) || e)); });
      });
    }, Promise.resolve()).then(function () { return r; });
  }

  /** Le pide al navegador que no borre lo guardado cuando le falte espacio. No todos lo conceden. */
  function conserva() { try { return raiz.navigator.storage && raiz.navigator.storage.persist ? raiz.navigator.storage.persist().catch(function () { return false; }) : Promise.resolve(false); } catch (_) { return Promise.resolve(false); } }

  var API = { version: "1.0", entorno: entorno, estaLista: estaLista, guardada: guardada, prepara: prepara, preparaVarias: preparaVarias, conserva: conserva };
  if (typeof module === "object" && module.exports) module.exports = API; else raiz.RAPrepara = API;
})(typeof self !== "undefined" ? self : this);
