/* core/ra-metrics-1.0.js — Contador local del piloto cerrado Resident Assist (Fase 1-E, Modo A).
 * ES5 puro, sin red, sin cookies, sin texto libre y sin datos de pacientes.
 * Claves exclusivas: ra_v1_metrics_v1 y ra_v1_metrics_optin.
 */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var KEY_DATA = "ra_v1_metrics_v1";
  var KEY_OPTIN = "ra_v1_metrics_optin";

  var SLUG_RE = /^[a-z0-9_-]{1,24}$/;
  var WEEK_RE = /^\d{4}-W\d{2}$/;
  var DAY_RE = /^\d{4}-\d{2}-\d{2}$/;

  var ALLOWED_EVENTS = {
    scribe: { texto: 1, audio_whisper: 1, insertado: 1 },
    receta: { emitidas: 1, notas_importadas: 1 },
    estudio: { temas_vistos: 1, reactivos: 1, simulacros: 1 }
  };

  function getStorage() {
    try {
      return typeof localStorage !== "undefined" ? localStorage : null;
    } catch (e) {
      return null;
    }
  }

  function toDate(d) {
    if (d instanceof Date) {
      return isNaN(d.getTime()) ? new Date() : d;
    }
    if (d) {
      var parsed = new Date(d);
      if (!isNaN(parsed.getTime())) return parsed;
    }
    return new Date();
  }

  function pad2(n) {
    return (n < 10 ? "0" : "") + String(n);
  }

  function ymd(date) {
    var d = toDate(date);
    return String(d.getFullYear()) + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate());
  }

  function isoWeek(date) {
    var d = toDate(date);
    var u = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
    var dayNum = u.getUTCDay() || 7;
    u.setUTCDate(u.getUTCDate() + 4 - dayNum);
    var yearStart = new Date(Date.UTC(u.getUTCFullYear(), 0, 1));
    var weekNo = Math.ceil((((u - yearStart) / 86400000) + 1) / 7);
    return String(u.getUTCFullYear()) + "-W" + pad2(weekNo);
  }

  function clampInt(val, min, max) {
    var n = Number(val);
    if (!isFinite(n)) return min;
    n = Math.floor(n);
    if (n < min) return min;
    if (n > max) return max;
    return n;
  }

  function cloneCleanIntObj(src, allowedKeys, max) {
    var out = {};
    var i;
    for (i = 0; i < allowedKeys.length; i++) {
      var k = allowedKeys[i];
      out[k] = src && typeof src === "object" ? clampInt(src[k], 0, max || 999999) : 0;
    }
    return out;
  }

  function emptyState() {
    return {
      schema: "ra-metrics-1.0",
      mode: "A-manual-offline",
      weeks: {},
      apps: {},
      scribe: { texto: 0, audio_whisper: 0, insertado: 0 },
      receta: { emitidas: 0, notas_importadas: 0 },
      estudio: { temas_vistos: 0, reactivos: 0, simulacros: 0 },
      feedback: []
    };
  }

  function sanitizeState(raw) {
    var clean = emptyState();
    if (!raw || typeof raw !== "object") return clean;

    var weekKeys = raw.weeks && typeof raw.weeks === "object" ? Object.keys(raw.weeks).sort() : [];
    var wCount = 0;
    var i, j;
    for (i = 0; i < weekKeys.length && wCount < 52; i++) {
      var wk = weekKeys[i];
      if (!WEEK_RE.test(wk)) continue;
      var wObj = raw.weeks[wk];
      if (!wObj || typeof wObj !== "object") continue;
      var seen = {};
      var days = [];
      if (Array.isArray(wObj.days)) {
        for (j = 0; j < wObj.days.length && days.length < 7; j++) {
          var ds = String(wObj.days[j] || "");
          if (DAY_RE.test(ds) && !seen[ds]) {
            seen[ds] = 1;
            days.push(ds);
          }
        }
        days.sort();
      }
      clean.weeks[wk] = {
        days: days,
        actions: clampInt(wObj.actions, 0, 999999)
      };
      wCount++;
    }

    var appKeys = raw.apps && typeof raw.apps === "object" ? Object.keys(raw.apps).sort() : [];
    for (i = 0; i < appKeys.length && i < 64; i++) {
      var ak = appKeys[i];
      if (!SLUG_RE.test(ak)) continue;
      var cnt = clampInt(raw.apps[ak], 0, 999999);
      if (cnt > 0) clean.apps[ak] = cnt;
    }

    clean.scribe = cloneCleanIntObj(raw.scribe, ["texto", "audio_whisper", "insertado"]);
    clean.receta = cloneCleanIntObj(raw.receta, ["emitidas", "notas_importadas"]);
    clean.estudio = cloneCleanIntObj(raw.estudio, ["temas_vistos", "reactivos", "simulacros"]);

    if (Array.isArray(raw.feedback)) {
      var fbByWeek = {};
      for (i = 0; i < raw.feedback.length; i++) {
        var it = raw.feedback[i];
        if (!it || typeof it !== "object") continue;
        var sem = String(it.semana || "");
        if (!WEEK_RE.test(sem)) continue;
        fbByWeek[sem] = {
          semana: sem,
          tiempo_min: clampInt(it.tiempo_min, 0, 600),
          notas_sin_error: clampInt(it.notas_sin_error, 0, 999),
          bugs: clampInt(it.bugs, 0, 99)
        };
      }
      var fKeys = Object.keys(fbByWeek).sort();
      if (fKeys.length > 52) fKeys = fKeys.slice(fKeys.length - 52);
      for (i = 0; i < fKeys.length; i++) {
        clean.feedback.push(fbByWeek[fKeys[i]]);
      }
    }

    return clean;
  }

  function isEnabled() {
    var st = getStorage();
    return !!(st && st.getItem(KEY_OPTIN) === "1");
  }

  function setEnabled(flag) {
    var st = getStorage();
    var on = !!flag;
    if (st) {
      try {
        st.setItem(KEY_OPTIN, on ? "1" : "0");
      } catch (e) {}
    }
    return on;
  }

  function read() {
    var st = getStorage();
    if (!st) return emptyState();
    try {
      var raw = st.getItem(KEY_DATA);
      if (!raw) return emptyState();
      return sanitizeState(JSON.parse(raw));
    } catch (e) {
      return emptyState();
    }
  }

  function write(state) {
    var st = getStorage();
    if (!st) return false;
    try {
      st.setItem(KEY_DATA, JSON.stringify(sanitizeState(state)));
      return true;
    } catch (e) {
      return false;
    }
  }

  function touchWeek(state, date, deltaActions) {
    var wk = isoWeek(date);
    var dayStr = ymd(date);
    if (!state.weeks[wk]) {
      state.weeks[wk] = { days: [], actions: 0 };
    }
    var w = state.weeks[wk];
    if (w.days.indexOf(dayStr) === -1 && w.days.length < 7) {
      w.days.push(dayStr);
      w.days.sort();
    }
    w.actions = clampInt((w.actions || 0) + (deltaActions || 1), 0, 999999);
  }

  function recordApp(appId, date) {
    if (!isEnabled()) return false;
    if (typeof appId !== "string" || !SLUG_RE.test(appId)) return false;
    var state = read();
    state.apps[appId] = clampInt((state.apps[appId] || 0) + 1, 0, 999999);
    touchWeek(state, date, 1);
    return write(state);
  }

  function recordEvent(category, field, count, date) {
    if (!isEnabled()) return false;
    if (typeof category !== "string" || !ALLOWED_EVENTS[category]) return false;
    if (typeof field !== "string" || !ALLOWED_EVENTS[category][field]) return false;
    var n = count === undefined ? 1 : Number(count);
    if (!isFinite(n) || n < 1) return false;
    n = clampInt(n, 1, 1000);
    var state = read();
    state[category][field] = clampInt((state[category][field] || 0) + n, 0, 999999);
    touchWeek(state, date, 1);
    return write(state);
  }

  function recordFeedback(entry, date) {
    if (!isEnabled()) return false;
    if (!entry || typeof entry !== "object") return false;
    var sem = entry.semana !== undefined && entry.semana !== null && entry.semana !== ""
      ? String(entry.semana)
      : isoWeek(date);
    if (!WEEK_RE.test(sem)) return false;
    var item = {
      semana: sem,
      tiempo_min: clampInt(entry.tiempo_min, 0, 600),
      notas_sin_error: clampInt(entry.notas_sin_error, 0, 999),
      bugs: clampInt(entry.bugs, 0, 99)
    };
    var state = read();
    var replaced = false;
    var i;
    for (i = 0; i < state.feedback.length; i++) {
      if (state.feedback[i].semana === sem) {
        state.feedback[i] = item;
        replaced = true;
        break;
      }
    }
    if (!replaced) state.feedback.push(item);
    return write(state);
  }

  function isActiveWeek(weekObj) {
    if (!weekObj || typeof weekObj !== "object") return false;
    var nDays = Array.isArray(weekObj.days) ? weekObj.days.length : 0;
    var nActions = clampInt(weekObj.actions, 0, 999999);
    return nDays >= 2 || nActions >= 3;
  }

  function buildSummary(now) {
    var state = read();
    var weeksOut = {};
    var wKeys = Object.keys(state.weeks).sort();
    var activeCount = 0;
    var i;
    for (i = 0; i < wKeys.length; i++) {
      var wk = wKeys[i];
      var wObj = state.weeks[wk];
      var activo = isActiveWeek(wObj);
      if (activo) activeCount++;
      weeksOut[wk] = {
        dias_distintos: wObj.days.length,
        acciones: wObj.actions,
        activo: activo
      };
    }
    return {
      formato: "ra-piloto-resumen",
      version: VERSION,
      modo: "manual-offline-sin-red",
      generado: ymd(now),
      regla_usuario_activo: "dias >= 2 o acciones >= 3 por semana ISO",
      semanas_activas: activeCount,
      semanas_totales: wKeys.length,
      semanas: weeksOut,
      apps: state.apps,
      scribe: state.scribe,
      receta: state.receta,
      estudio: state.estudio,
      feedback: state.feedback
    };
  }

  function reset() {
    var st = getStorage();
    if (!st) return false;
    try {
      st.removeItem(KEY_DATA);
      return true;
    } catch (e) {
      return false;
    }
  }

  function selfTest() {
    var st = getStorage();
    var prevData = st ? st.getItem(KEY_DATA) : null;
    var prevOpt = st ? st.getItem(KEY_OPTIN) : null;
    var results = [];
    function check(name, fn) {
      var ok = false;
      try {
        ok = !!fn();
      } catch (e) {
        ok = false;
      }
      results.push({ name: name, pass: ok });
    }

    try {
      check("01. estado inicial apagado si KEY_OPTIN no es 1", function () {
        if (st) st.removeItem(KEY_OPTIN);
        return isEnabled() === false;
      });
      check("02. opt-in apagado bloquea recordApp, recordEvent y recordFeedback", function () {
        reset();
        setEnabled(false);
        return recordApp("mg") === false &&
          recordEvent("scribe", "texto", 1) === false &&
          recordFeedback({ tiempo_min: 15, notas_sin_error: 3, bugs: 0 }) === false &&
          Object.keys(read().apps).length === 0;
      });
      check("03. setEnabled(true) habilita registro y ymd/isoWeek calculan ISO-8601", function () {
        setEnabled(true);
        return isEnabled() === true &&
          ymd(new Date(2026, 0, 5)) === "2026-01-05" &&
          isoWeek(new Date(2026, 0, 1)) === "2026-W01" &&
          isoWeek(new Date(2026, 11, 8)) === "2026-W50";
      });
      check("04. isActiveWeek aplica umbral dias >= 2 o acciones >= 3", function () {
        return isActiveWeek({ days: ["2026-12-08"], actions: 2 }) === false &&
          isActiveWeek({ days: ["2026-12-07", "2026-12-08"], actions: 2 }) === true &&
          isActiveWeek({ days: ["2026-12-08"], actions: 3 }) === true;
      });
      check("05. recordApp incrementa apps y agrega semana ISO", function () {
        reset();
        var ok1 = recordApp("mg", new Date(2026, 11, 8));
        var ok2 = recordApp("mg", new Date(2026, 11, 8));
        var r = read();
        return ok1 && ok2 && r.apps.mg === 2 && r.weeks["2026-W50"].actions === 2 && r.weeks["2026-W50"].days.length === 1;
      });
      check("06. recordEvent valida lista blanca y rechaza categorias desconocidas", function () {
        var badCat = recordEvent("otro", "x", 1);
        var badField = recordEvent("scribe", "audio_raw", 1);
        var ok1 = recordEvent("scribe", "texto", 2, new Date(2026, 11, 9));
        var ok2 = recordEvent("receta", "emitidas", 1, new Date(2026, 11, 9));
        var r = read();
        return badCat === false && badField === false && ok1 && ok2 && r.scribe.texto === 2 && r.receta.emitidas === 1;
      });
      check("07. recordApp rechaza slugs invalidos o con espacios", function () {
        return recordApp("MG PACIENTE", new Date(2026, 11, 8)) === false &&
          recordApp("", new Date(2026, 11, 8)) === false;
      });
      check("08. recordFeedback guarda solo enteros acotados sin texto libre", function () {
        var ok = recordFeedback({ semana: "2026-W50", tiempo_min: 45, notas_sin_error: 12, bugs: 1, texto_libre: "Juan Perez CURP" });
        var fb = read().feedback;
        return ok && fb.length === 1 && fb[0].tiempo_min === 45 && fb[0].texto_libre === undefined;
      });
      check("09. buildSummary agrega dias_distintos y excluye fechas exactas de dias", function () {
        var sum = buildSummary(new Date(2026, 11, 9));
        var w = sum.semanas["2026-W50"];
        return sum.formato === "ra-piloto-resumen" &&
          sum.modo === "manual-offline-sin-red" &&
          sum.semanas_activas === 1 &&
          w.dias_distintos === 2 &&
          w.acciones === 4 &&
          w.activo === true &&
          w.days === undefined;
      });
      check("10. reset limpia ra_v1_metrics_v1 por completo", function () {
        var ok = reset();
        var sum = buildSummary(new Date(2026, 11, 9));
        return ok && sum.semanas_totales === 0 && Object.keys(sum.apps).length === 0;
      });
    } finally {
      if (st) {
        if (prevData === null) st.removeItem(KEY_DATA);
        else st.setItem(KEY_DATA, prevData);
        if (prevOpt === null) st.removeItem(KEY_OPTIN);
        else st.setItem(KEY_OPTIN, prevOpt);
      }
    }
    return results;
  }

  var api = {
    version: VERSION,
    KEY_DATA: KEY_DATA,
    KEY_OPTIN: KEY_OPTIN,
    ymd: ymd,
    isoWeek: isoWeek,
    isEnabled: isEnabled,
    setEnabled: setEnabled,
    emptyState: emptyState,
    read: read,
    recordApp: recordApp,
    recordEvent: recordEvent,
    recordFeedback: recordFeedback,
    isActiveWeek: isActiveWeek,
    buildSummary: buildSummary,
    reset: reset,
    selfTest: selfTest
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  } else {
    root.RAMetrics = api;
  }
})(typeof window !== "undefined" ? window : globalThis);
