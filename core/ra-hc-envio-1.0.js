/* ra-hc-envio-1.0.js · RAHCEnvio 1.0 · Resident Assist
   Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6): la Historia clínica NOM-004 que el médico llenó en la
   especialidad (RAHCUi 1.0) viaja al Expediente del Recetario junto con la nota, como «ra-hc-borrador 1.0.0» en
   sessionStorage["ra_v1_receta_hc_inbox"]: mismo teléfono y mismo origen, caduca en 10 minutos, pesa ≤ 64 KB y el
   Recetario la borra al leerla. Nunca va a la nube ni a la IA. En el Recetario el médico decide: nueva, completar o
   reemplazar (Recetario v1.57, #modal-hc-import).
   · El paciente y el origen salen de la misma nota que ya se manda (mismo pacienteId del Expediente).
   · Sin ficha activa no se manda nada (nunca la HC «sin paciente»). Una HC caducada tampoco.
   · En las apps de solo iniciales (Psiq, Urg, Geri, Anest) la HC viaja sin nombre: solo iniciales.
   ES5 puro (var y function). Al cargarse NO lee ni escribe nada: solo cuando la app lo llama. Requiere RAHC 1.0. */
(function (root) {
  "use strict";
  var VERSION = "1.0.0";
  var FORMATO_VERSION = "1.0.0";
  var KEY = "ra_v1_receta_hc_inbox";
  var TTL_MS = 10 * 60 * 1000;
  var MAX_BYTES = 64 * 1024;
  var TOTAL = 11; /* apartados de la HC sin la ficha de identificación ni la firma (como los cuenta el Recetario) */

  function esObj(x) { return !!x && typeof x === "object" && !Array.isArray(x); }
  function lleno(v) { return !!v && v !== "no interrogado"; }
  function nucleo(c) { return c || root.RAHC || null; }

  /* Cuántos apartados traen algo: cualquier estado distinto de «no interrogado». */
  function apartados(doc, core) {
    var C = nucleo(core), es, sis, n = 0, i, j, id, k;
    if (!esObj(doc) || !C) { return 0; }
    es = esObj(doc.estadoSecciones) ? doc.estadoSecciones : {};
    for (i = 0; i < C.secciones.length; i++) {
      id = C.secciones[i].id;
      if (id === "identificacion" || id === "firma") { continue; }
      if (id === "ahf" || id === "apnp" || id === "app" || id === "ago") {
        if (esObj(doc[id]) && lleno(doc[id].estado)) { n++; }
      } else if (id === "sistemas") {
        sis = esObj(doc.sistemas) ? doc.sistemas : {};
        for (j = 0; j < C.sistemas.length; j++) {
          k = C.sistemas[j][0];
          if (esObj(sis[k]) && lleno(sis[k].estado)) { n++; break; }
        }
      } else if (lleno(es[id])) { n++; }
    }
    return n;
  }

  /* La HC que RAHCUi guardó para esa ficha ({ [fichaId]: doc } en hcKey), normalizada y vigente; si no, null. */
  function leer(hcKey, fichaId, core, ahoraMs) {
    var C = nucleo(core), ahora = typeof ahoraMs === "number" ? ahoraMs : new Date().getTime(), mapa, raw, d, m = {};
    if (!C || !hcKey || fichaId === undefined || fichaId === null || fichaId === "") { return null; }
    try { mapa = JSON.parse(root.localStorage.getItem(hcKey) || "{}"); } catch (e) { return null; }
    raw = esObj(mapa) ? mapa[String(fichaId)] : null;
    if (!esObj(raw)) { return null; }
    try { d = C.normalizar(JSON.parse(JSON.stringify(raw))); } catch (e2) { return null; }
    if (!esObj(d) || !esObj(d.identificacion)) { return null; }
    m.x = d;
    if (!C.purgarVencidas(m, ahora).mapa.x) { return null; } /* ya caducó: RAHCUi tampoco la muestra */
    return d;
  }

  function iniciales(nombre) {
    var p = String(nombre || "").replace(/^\s+|\s+$/g, "").split(/\s+/), out = "", i;
    for (i = 0; i < p.length; i++) { if (p[i]) { out += p[i].charAt(0).toUpperCase(); } }
    return out.slice(0, 3);
  }

  function rid() {
    var abc = "0123456789abcdefghijklmnopqrstuvwxyz", r = "", a, i;
    try {
      a = new Uint8Array(10);
      root.crypto.getRandomValues(a);
      for (i = 0; i < a.length; i++) { r += abc.charAt(a[i] % 36); }
    } catch (e) {
      r = "";
      for (i = 0; i < 10; i++) { r += abc.charAt(Math.floor(Math.random() * 36)); }
    }
    return r;
  }

  /* El borrador sale de la nota «ra-nota-borrador» que ya se manda: mismo origen y mismo paciente (con su pacienteId).
     opts: { hcKey, fichaId, soloIniciales, core, ahora }. Devuelve el objeto o null (sin ficha, sin HC o > 64 KB). */
  function borrador(nota, opts) {
    var o = opts || {}, C = nucleo(o.core), ahora = typeof o.ahora === "number" ? o.ahora : new Date().getTime();
    var O, P, d, nom, ini, edad, b;
    if (!C || !esObj(nota) || !esObj(nota.origen) || typeof nota.origen.app !== "string" || !nota.origen.app) { return null; }
    d = leer(o.hcKey, o.fichaId, C, ahora);
    if (!d) { return null; }
    O = nota.origen;
    P = esObj(nota.paciente) ? nota.paciente : {};
    nom = String(P.nombre || "").replace(/^\s+|\s+$/g, "");
    if (o.soloIniciales) {
      ini = nom.slice(0, 12);
      nom = "";
      if (!d.identificacion.iniciales) { d.identificacion.iniciales = ini; }
      d.identificacion.nombre = "";
    } else {
      ini = iniciales(nom);
    }
    d.identificacion.extendida = null;
    d.caduca = null;
    edad = typeof P.edad === "number" && isFinite(P.edad) && P.edad >= 0 && P.edad <= 130 ? P.edad : null;
    b = {
      formato: "ra-hc-borrador",
      version: FORMATO_VERSION,
      id: "hcb_" + rid(),
      creado: new Date(ahora).toISOString(),
      expira: new Date(ahora + TTL_MS).toISOString(),
      origen: { app: O.app, nombre: String(O.nombre || ""), version: String(O.version || "") },
      paciente: { pacienteId: P.pacienteId ? String(P.pacienteId) : "", nombre: nom, iniciales: ini, edad: edad, sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "" },
      hc: d
    };
    return JSON.stringify(b).length <= MAX_BYTES ? b : null;
  }

  /* La casilla para la hoja de envío (marcada; el médico la puede quitar). Solo números dentro: nada que escapar. */
  function casilla(b, core) {
    if (!b) { return ""; }
    return '<label style="display:flex;gap:8px;align-items:flex-start;margin-top:8px"><input type="checkbox" id="cc-incluir-hc" checked /> <span>Incluir la Historia clínica NOM-004 (' +
      apartados(b.hc, core) + " de " + TOTAL + " apartados). En el Recetario eliges si es nueva, si completa o si reemplaza la del Expediente.</span></label>";
  }

  /* Deja (o quita) la HC para el Recetario. Nunca lanza: si falla, la nota se manda igual. */
  function guardar(b, incluir) {
    var ss;
    try {
      ss = root.sessionStorage;
      if (b && incluir) { ss.setItem(KEY, JSON.stringify(b)); return true; }
      ss.removeItem(KEY);
      return false;
    } catch (e) {
      try { root.sessionStorage.removeItem(KEY); } catch (e2) { /* nada */ }
      return false;
    }
  }

  function selfTest() {
    var out = [], C = root.RAHC, ls = root.localStorage, ss = root.sessionStorage;
    var k = "ra_v1_selftest_hc_envio", prevLs = null, prevSs = null, ahora = new Date().getTime(), d, d2, b, bi, sin, venc, guardo, quito;
    var nota = { formato: "ra-nota-borrador", origen: { app: "orl", nombre: "ORL Assist", version: "9.9" }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_st01" } };
    function t(name, fn) { var ok = false; try { ok = !!fn(); } catch (e) { ok = false; } out.push({ name: name, ok: ok }); }
    if (!C || !ls || !ss) { out.push({ name: "RAHC 1.0 y almacenamiento disponibles", ok: false }); return out; }
    try {
      prevLs = ls.getItem(k); prevSs = ss.getItem(KEY);
      d = C.nuevo({ app: "orl", fichaId: "px_a", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: ahora + 3600000 });
      d.ahf.estado = "positivo"; d.ahf.texto = "Madre con DM2";
      d.estadoSecciones.plan = "positivo"; d.plan.texto = "Control en 7 días";
      d2 = C.nuevo({ app: "orl", fichaId: "px_v", nombre: "Vencida", caducaMs: ahora - 1000 });
      ls.setItem(k, JSON.stringify({ px_a: d, px_v: d2 }));
      sin = [borrador(nota, { hcKey: k, fichaId: "" }), borrador(nota, { hcKey: k, fichaId: "px_otro" }), borrador({}, { hcKey: k, fichaId: "px_a" })];
      venc = borrador(nota, { hcKey: k, fichaId: "px_v" });
      b = borrador(nota, { hcKey: k, fichaId: "px_a", ahora: ahora });
      bi = borrador({ origen: { app: "psiq", nombre: "Psiq Assist", version: "1" }, paciente: { nombre: "J.P.", edad: 30, sexo: "M" } }, { hcKey: k, fichaId: "px_a", soloIniciales: true });
      t("Sin ficha, sin HC de esa ficha o sin nota válida no se manda nada", function () { return sin[0] === null && sin[1] === null && sin[2] === null; });
      t("Una HC caducada no se manda", function () { return venc === null; });
      t("Contrato ra-hc-borrador 1.0.0: origen y paciente de la nota, 10 minutos, ≤ 64 KB", function () {
        return !!b && b.formato === "ra-hc-borrador" && b.version === "1.0.0" && /^hcb_[0-9a-z]{10}$/.test(b.id) && b.origen.app === "orl" && b.origen.nombre === "ORL Assist" &&
          b.paciente.pacienteId === "px_st01" && b.paciente.nombre === "Ana Ruiz Prueba" && b.paciente.iniciales === "ARP" && b.paciente.edad === 40 && b.paciente.sexo === "F" &&
          Date.parse(b.expira) - Date.parse(b.creado) === TTL_MS && JSON.stringify(b).length <= MAX_BYTES;
      });
      t("La HC viaja normalizada, válida para RAHC, sin datos extendidos ni caducidad", function () {
        return b.hc.formato === "ra-hc" && b.hc.identificacion.extendida === null && b.hc.caduca === null && b.hc.ahf.texto === "Madre con DM2" && C.validar(b.hc).ok === true;
      });
      t("Cuenta los apartados como el Recetario (antecedentes, plan; «no interrogado» no cuenta)", function () {
        var vacia = C.nuevo({ app: "orl", sexo: "F" });
        return apartados(b.hc) === 2 && apartados(vacia) === 0 && apartados(null) === 0;
      });
      t("Solo iniciales: sin nombre en el paciente ni en la identificación", function () {
        return !!bi && bi.paciente.nombre === "" && bi.paciente.iniciales === "J.P." && bi.hc.identificacion.nombre === "" && !!bi.hc.identificacion.iniciales && bi.origen.app === "psiq";
      });
      t("La casilla va marcada con id cc-incluir-hc y dice «2 de 11 apartados»", function () {
        var h = casilla(b);
        return h.indexOf('id="cc-incluir-hc" checked') > 0 && h.indexOf("2 de 11 apartados") > 0 && casilla(null) === "";
      });
      guardo = guardar(b, true) && JSON.parse(ss.getItem(KEY)).id === b.id;
      quito = guardar(b, false) === false && ss.getItem(KEY) === null;
      t("Guardar deja la HC en sessionStorage[ra_v1_receta_hc_inbox]; sin la casilla la quita", function () { return guardo && quito; });
    } catch (e) {
      out.push({ name: "Autodiagnóstico sin excepciones", ok: false });
    } finally {
      try { if (prevLs === null) { ls.removeItem(k); } else { ls.setItem(k, prevLs); } } catch (e1) { /* nada */ }
      try { if (prevSs === null) { ss.removeItem(KEY); } else { ss.setItem(KEY, prevSs); } } catch (e2) { /* nada */ }
    }
    return out;
  }

  root.RAHCEnvio = { version: VERSION, KEY: KEY, TOTAL: TOTAL, apartados: apartados, leer: leer, borrador: borrador, casilla: casilla, guardar: guardar, selfTest: selfTest };
})(typeof window !== "undefined" ? window : this);
