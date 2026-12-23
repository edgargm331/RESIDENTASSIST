/* ra-ritmo-1.0.js — Núcleo compartido de calendario, recordatorios, notificaciones e .ics (offline · ES5 puro)
   Solo escribe bajo el prefijo ra_v1_ritmo_*. Lee ra_v1_rol y tyo_rol_v60 (el rol completo de TyO) en solo lectura.
   No escribe nada al cargar el módulo. Cero PII: nunca almacena nombres de pacientes ni expedientes. */
(function (root) {
  "use strict";

  var VERSION = "1.0.1";
  var PREFIX = "ra_v1_ritmo_";
  var ALLOWED_URL_PROTO = /^https?:\/\//i;
  var APP_CATALOG = [
    { id: "study", label: "Resident Study", href: "../study/" },
    { id: "enarm", label: "ENARM Assist", href: "../enarm/" },
    { id: "usmle", label: "USMLE Assist", href: "../usmle/" },
    { id: "mir", label: "MIR Assist", href: "../mir/" },
    { id: "tyo", label: "TyO Assist", href: "../tyo/" },
    { id: "mg", label: "MG Assist", href: "../mg/" },
    { id: "urg", label: "Urg Assist", href: "../urg/" },
    { id: "mi", label: "MI Assist", href: "../mi/" },
    { id: "cx", label: "Cx Assist", href: "../cx/" },
    { id: "gyo", label: "GyO Assist", href: "../gyo/" },
    { id: "pedi", label: "Pedi Assist", href: "../pedi/" },
    { id: "psiq", label: "Psiq Assist", href: "../psiq/" },
    { id: "geri", label: "Geri Assist", href: "../geri/" },
    { id: "orl", label: "ORL Assist", href: "../orl/" },
    { id: "oftalmo", label: "Oftalmo Assist", href: "../oftalmo/" },
    { id: "radio", label: "Radio Assist", href: "../radio/" },
    { id: "derma", label: "Derma Assist", href: "../derma/" },
    { id: "uci", label: "UCI Assist", href: "../uci/" },
    { id: "anest", label: "Anest Assist", href: "../anest/" },
    { id: "receta", label: "Recetario", href: "../receta/" },
    { id: "hub", label: "Resident Assist", href: "../../" }
  ];

  function getStorage(storage) {
    if (storage && typeof storage.getItem === "function" && typeof storage.setItem === "function") {
      return storage;
    }
    try { return root.localStorage || null; } catch (_) { return null; }
  }

  function lsRead(key, def, storage) {
    var st = getStorage(storage);
    if (!st) return def;
    try {
      var raw = st.getItem(key);
      if (raw == null || raw === "") return def;
      var parsed = JSON.parse(raw);
      return parsed == null ? def : parsed;
    } catch (_) {
      return def;
    }
  }

  function lsWrite(key, val, storage) {
    if (String(key).indexOf(PREFIX) !== 0) return false;
    var st = getStorage(storage);
    if (!st) return false;
    try {
      st.setItem(key, JSON.stringify(val));
      return true;
    } catch (_) {
      return false;
    }
  }

  function pad(n) {
    var s = String(Math.floor(Math.abs(Number(n) || 0)));
    return s.length < 2 ? "0" + s : s;
  }

  function toYmd(d) {
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
  }

  function todayYmd(d) {
    return toYmd(d || new Date());
  }

  function parseYmd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || ""));
    if (!m) return new Date();
    return new Date(Number(m[1]), Number(m[2]) - 1, Number(m[3]));
  }

  function addDays(ymd, delta) {
    var d = parseYmd(ymd);
    d.setDate(d.getDate() + (Number(delta) || 0));
    return toYmd(d);
  }

  function diffDays(a, b) {
    var pa = parseYmd(a), pb = parseYmd(b);
    return Math.round((Date.UTC(pb.getFullYear(), pb.getMonth(), pb.getDate()) -
      Date.UTC(pa.getFullYear(), pa.getMonth(), pa.getDate())) / 86400000);
  }

  function minutesFromTime(hhmm) {
    var m = /^(\d{1,2}):(\d{2})$/.exec(String(hhmm || "").trim());
    if (!m) return null;
    var h = Number(m[1]), mn = Number(m[2]);
    if (h < 0 || h > 23 || mn < 0 || mn > 59) return null;
    return h * 60 + mn;
  }

  function clockFromMinutes(min) {
    var m = ((Math.floor(Number(min) || 0) % 1440) + 1440) % 1440;
    return pad(Math.floor(m / 60)) + ":" + pad(m % 60);
  }

  function uid() {
    return "rr_" + Math.random().toString(36).slice(2, 9);
  }

  function sanitizeText(s, maxLen) {
    var txt = String(s == null ? "" : s)
      .replace(/[<>]/g, "")
      .replace(/[\u0000-\u001f\u007f]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
    var lim = maxLen || 120;
    return txt.length > lim ? txt.slice(0, lim) : txt;
  }

  function escHtml(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function safeHref(h) {
    if (typeof h !== "string") return "";
    var s = h.trim();
    if (/^(\.\.\/|\.\/|\/apps\/|#)[a-z0-9_/?=&.%-]*$/i.test(s)) return s;
    return "";
  }

  /* ================= Rol de guardias (1.0.1: varias guardias, vacaciones y cambios) =================
     Dos lugares: ra_v1_rol (lo guardan las especialidades y Ritmo) y tyo_rol_v60 (el rol completo de TyO, solo lectura).
     Lo que agrega Ritmo (otras guardias, vacaciones y cambios de un día) va en ra_v1_ritmo_guardias, con la misma forma que en TyO.
     Si están los dos manda ra_v1_rol, salvo que el médico elija TyO (ra_v1_ritmo_rol_fuente = "tyo"). */
  function lista(x) { return Array.isArray(x) ? x : []; }

  function copiar(o) {
    var c = {}, k;
    for (k in o) { if (Object.prototype.hasOwnProperty.call(o, k)) c[k] = o[k]; }
    return c;
  }

  function esYmd(s) {
    return typeof s === "string" && /^\d{4}-\d{2}-\d{2}$/.test(s) && toYmd(parseYmd(s)) === s;
  }

  function horaOk(s, def) {
    var m = minutesFromTime(s);
    return m === null ? def : clockFromMinutes(m);
  }

  function rolCompartido(storage) {
    var raw = lsRead("ra_v1_rol", null, storage);
    if (!raw || typeof raw !== "object") return null;
    var cada = Number(raw.cada || raw.pattern || raw.freq || 0);
    var inicio = String(raw.inicio || raw.anchor || raw.start || "").trim();
    if (!/^\d{4}-\d{2}-\d{2}$/.test(inicio)) return null;
    if (!(cada >= 2 && cada <= 30)) cada = 4;
    var horario = sanitizeText(raw.horario || "08:00 - 08:00", 40) || "08:00 - 08:00";
    var horas = horario.match(/\b\d{1,2}:\d{2}\b/g) || [];
    var ent = horaOk(horas[0], "08:00"), sal = horaOk(horas[1], ent);
    return {
      id: "ra", nombre: sanitizeText(raw.nombre || raw.name || "Guardia", 60) || "Guardia",
      n: cada, inicio: inicio, ent: ent, sal: sal, horario: horario,
      sig: saleAntes(ent, sal) || raw.ritmo_turno !== horario + " +0" // «07:00 – 15:00» es del día siguiente, salvo que se haya dicho que no
    };
  }

  function saleAntes(ent, sal) { return minutesFromTime(sal) <= minutesFromTime(ent); }

  // Limpia un rol con la forma de TyO: { guardias: [{n, inicio, ent, sal…}], vacaciones: [{desde, hasta}], cambios: [{fecha, gid, tipo}] }
  function limpiarRol(raw) {
    var out = { guardias: [], vacaciones: [], cambios: [] };
    raw = raw && typeof raw === "object" ? raw : {};
    lista(raw.guardias).forEach(function (g) {
      var n = Number(g && g.n);
      if (!(n >= 1 && n <= 30 && Math.floor(n) === n) || !esYmd(g.inicio)) return;
      out.guardias.push({
        id: sanitizeText(g.id, 24) || "g" + (out.guardias.length + 1), nombre: sanitizeText(g.nombre, 60) || "Guardia",
        n: n, inicio: g.inicio, ent: horaOk(g.ent, "07:00"), sal: horaOk(g.sal, "07:00")
      });
      var u = out.guardias[out.guardias.length - 1];
      u.sig = saleAntes(u.ent, u.sal) || g.sig === true;
      if (esYmd(g.hasta)) u.hasta = g.hasta; // guardia de una rotación que ya terminó
    });
    lista(raw.vacaciones).forEach(function (v) {
      if (!v || !esYmd(v.desde) || !esYmd(v.hasta) || v.hasta < v.desde) return;
      out.vacaciones.push({ id: sanitizeText(v.id, 24) || "v" + (out.vacaciones.length + 1), desde: v.desde, hasta: v.hasta, nota: sanitizeText(v.nota, 80) });
    });
    lista(raw.cambios).forEach(function (c) {
      if (!c || !esYmd(c.fecha) || (c.tipo !== "quitar" && c.tipo !== "agregar")) return;
      out.cambios.push({ id: sanitizeText(c.id, 24) || "c" + (out.cambios.length + 1), fecha: c.fecha, gid: sanitizeText(c.gid, 24), tipo: c.tipo });
    });
    return out;
  }

  // El rol que manda, ya limpio. Se recuerda mientras no cambie lo guardado: el mes y la semana lo consultan muchas veces.
  var rolMemo = { clave: null, modelo: null };
  function rolModelo(storage) {
    var st = getStorage(storage), hoy = todayYmd(), clave = hoy, modelo;
    ["ra_v1_rol", "tyo_rol_v60", PREFIX + "guardias", PREFIX + "rol_fuente"].forEach(function (k) {
      try { clave += "\u0001" + (st ? st.getItem(k) : ""); } catch (_) {}
    });
    if (rolMemo.clave === clave) return rolMemo.modelo;
    var ra = rolCompartido(storage);
    var propio = limpiarRol(lsRead(PREFIX + "guardias", null, storage));
    var tyo = limpiarRol(lsRead("tyo_rol_v60", null, storage));
    var vigente = function (g) { return !g.hasta || g.hasta >= hoy; };
    var deRitmo = (ra ? [ra] : []).concat(propio.guardias.filter(vigente));
    var elige = lsRead(PREFIX + "rol_fuente", "", storage);
    var fuente = elige === "tyo" && tyo.guardias.length ? "tyo" : deRitmo.length ? "ra" : tyo.guardias.length ? "tyo" : "";
    modelo = fuente === "tyo" ? tyo : { guardias: deRitmo, vacaciones: propio.vacaciones, cambios: propio.cambios };
    modelo.fuente = fuente;
    modelo.pasadas = fuente === "tyo" ? [] : propio.guardias.filter(function (g) { return !vigente(g); }); // de rotaciones anteriores
    modelo.hayRa = deRitmo.length > 0;
    modelo.hayTyo = tyo.guardias.length > 0;
    rolMemo = { clave: clave, modelo: modelo };
    return modelo;
  }

  function vacacionDe(ymd, storage) {
    var hit = rolModelo(storage).vacaciones.filter(function (v) { return ymd >= v.desde && ymd <= v.hasta; });
    return hit.length ? hit[0] : null;
  }

  // Las guardias que sí tocan ese día: las del rol, menos las cambiadas y las de vacaciones, más las que se cubren.
  function guardiasDe(ymd, storage) {
    var m = rolModelo(storage), vac = vacacionDe(ymd, storage);
    return m.guardias.concat(m.pasadas).filter(function (g) {
      if (g.hasta && ymd > g.hasta) return false;
      var rota = ymd >= g.inicio && diffDays(g.inicio, ymd) % g.n === 0, cambio = "";
      m.cambios.forEach(function (c) { if (!cambio && c.fecha === ymd && c.gid === g.id) cambio = c.tipo; });
      if (!rota) return cambio === "agregar";
      return cambio !== "quitar" && !vac;
    }).sort(function (a, b) { return minutesFromTime(a.ent) - minutesFromTime(b.ent); });
  }

  // Minutos que dura: 7:00 a 7:00 = 24 h; 7:00 a 15:00 del día siguiente (`sig`) = 32 h; el mismo día = 8 h
  function durGuardia(g) {
    return minutesFromTime(g.sal) - minutesFromTime(g.ent) + (g.sig ? 1440 : 0);
  }

  // "guardia" | "posguardia" (salió hoy de una guardia de ayer) | "libre"
  function tipoDia(ymd, storage) {
    if (guardiasDe(ymd, storage).length) return "guardia";
    return guardiasDe(addDays(ymd, -1), storage).some(function (g) { return g.sig; }) ? "posguardia" : "libre";
  }

  function rolPublico(g, fuente) {
    return {
      cada: g.n, inicio: g.inicio, nombre: g.nombre, horario: g.horario || g.ent + " - " + g.sal,
      startTime: g.ent, endTime: g.sal, durMin: durGuardia(g), source: fuente === "tyo" ? "tyo_rol_v60" : "ra_v1_rol"
    };
  }

  function readRol(storage) {
    var m = rolModelo(storage);
    return m.guardias.length ? rolPublico(m.guardias[0], m.fuente) : null;
  }

  function guardiaState(ymd, storage) {
    var day = ymd || todayYmd(), m = rolModelo(storage), vac = vacacionDe(day, storage), hoy = guardiasDe(day, storage);
    if (!m.guardias.length) { // sin rol vigente (los días pasados conservan lo suyo)
      return { status: tipoDia(day, storage), rol: null, nextDate: "", daysUntil: null, vacaciones: vac, guardias: hoy };
    }
    var sig = hoy, nextDate = "", daysUntil = null, i, d;
    for (i = 0; i <= 400 && !nextDate; i++) {
      d = addDays(day, i);
      sig = guardiasDe(d, storage);
      if (sig.length) { nextDate = d; daysUntil = i; }
    }
    if (!nextDate) { // el rol empieza dentro de más de un año
      m.guardias.forEach(function (g) { if (g.inicio > day && (!nextDate || g.inicio < nextDate)) nextDate = g.inicio; });
      if (nextDate) daysUntil = diffDays(day, nextDate);
    }
    return {
      status: tipoDia(day, storage),
      rol: rolPublico(sig[0] || m.guardias[0], m.fuente),
      nextDate: nextDate,
      daysUntil: daysUntil,
      vacaciones: vac,
      guardias: hoy
    };
  }

  function tituloGuardia(nombre) { return /^\s*guardia/i.test(nombre) ? nombre : "Guardia · " + nombre; }

  var DIAS_CORTOS = ["dom", "lun", "mar", "mié", "jue", "vie", "sáb"];
  var MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"];
  function fechaCorta(ymd) {
    var f = parseYmd(ymd);
    return DIAS_CORTOS[f.getDay()] + " " + f.getDate() + " " + MESES_CORTOS[f.getMonth()];
  }

  /* ================= Actividades, marcas y sincronización ================= */
  function getActs(storage) {
    var list = lsRead(PREFIX + "acts", [], storage);
    return Array.isArray(list) ? list : [];
  }

  function saveActs(list, storage) {
    return lsWrite(PREFIX + "acts", Array.isArray(list) ? list : [], storage);
  }

  function getMarks(storage) {
    var m = lsRead(PREFIX + "marks", {}, storage);
    return m && typeof m === "object" && !Array.isArray(m) ? m : {};
  }

  function markKey(a, ymd, stepIdx) {
    return a.id + "|" + ymd + (stepIdx !== undefined ? "|" + stepIdx : "");
  }

  function isDone(a, ymd, storage) {
    var m = getMarks(storage);
    return !!m[markKey(a, ymd)];
  }

  function toggleDone(actId, ymd, storage) {
    var m = getMarks(storage);
    var k = actId + "|" + (ymd || todayYmd());
    if (m[k]) delete m[k];
    else m[k] = 1;
    lsWrite(PREFIX + "marks", m, storage);
    return !!m[k];
  }

  /* Cómo se repite. Ritmo guarda con «x-» delante lo que depende del rol o ya terminó: una copia vieja de este archivo (en la caché
     de una app) no conoce esa palabra y no lo enseña, en vez de avisar de más. */
  function reglaDe(a) { return String(a.repeat || "none").replace(/^x-/, ""); }

  // ¿La regla cae en ese día? (sin contar omitidos, rol ni vacaciones)
  function caeEnRegla(a, ymd) {
    if (!a.date || ymd < a.date || (a.hasta && ymd > a.hasta)) return false;
    var f = parseYmd(ymd), wd = f.getDay(), regla = reglaDe(a);
    if (regla === "daily") return true;
    if (regla === "weekdays") return wd >= 1 && wd <= 5;
    if (regla === "weekly") return parseYmd(a.date).getDay() === wd;
    if (regla === "dias") return lista(a.dias).indexOf(wd) !== -1;
    if (regla === "mensual") { // el 31 cae en el último día de los meses cortos
      var ultimo = new Date(f.getFullYear(), f.getMonth() + 1, 0).getDate();
      return f.getDate() === Math.min(parseYmd(a.date).getDate(), ultimo);
    }
    return false;
  }

  function occursOn(a, ymd, storage) {
    if (!a || typeof a !== "object") return false;
    if (a.skipped && Array.isArray(a.skipped) && a.skipped.indexOf(ymd) !== -1) return false;
    if (reglaDe(a) === "none") return a.date === ymd;
    if (!caeEnRegla(a, ymd)) return false;
    if (a.cat === "hospital" && vacacionDe(ymd, storage)) return false; // de vacaciones no hay pase de visita
    var solo = lista(a.solo);
    return !solo.length || solo.indexOf(tipoDia(ymd, storage)) !== -1;
  }

  // La actividad como toca ese día: si se movió solo por hoy, con su hora de hoy (copia; no cambia la guardada).
  function ocurrencia(a, ymd) {
    var m = a.mov && typeof a.mov === "object" ? minutesFromTime(a.mov[ymd]) : null;
    if (m === null) return a;
    var c = copiar(a);
    c.start = clockFromMinutes(m);
    c.anytime = false;
    c.movida = true;
    return c;
  }

  function actsDelDia(list, ymd, storage) {
    var out = [], i;
    list = lista(list);
    for (i = 0; i < list.length; i++) {
      if (occursOn(list[i], ymd, storage)) out.push(ocurrencia(list[i], ymd));
    }
    out.sort(function (x, y) {
      var xa = !!x.anytime || !x.start;
      var ya = !!y.anytime || !y.start;
      if (xa !== ya) return xa ? 1 : -1;
      return (minutesFromTime(x.start) || 0) - (minutesFromTime(y.start) || 0);
    });
    return out;
  }

  function dayActs(ymd, storage) { return actsDelDia(getActs(storage), ymd, storage); }

  function normalizeEvent(ev, fallbackDate) {
    ev = ev || {};
    var anytime = !!ev.anytime || !ev.start;
    var rm = Number(ev.remindMin);
    if (!(rm >= 0 && rm <= 180)) rm = 0;
    var steps = Array.isArray(ev.steps)
      ? ev.steps.map(function (s) { return sanitizeText(s, 90); }).filter(Boolean).slice(0, 8)
      : [];
    var out = {
      id: sanitizeText(ev.id || "", 40) || uid(),
      date: /^\d{4}-\d{2}-\d{2}$/.test(String(ev.date || "")) ? ev.date : (fallbackDate || todayYmd()),
      emoji: sanitizeText(ev.emoji || "✨", 8) || "✨",
      title: sanitizeText(ev.title || "Actividad", 90) || "Actividad",
      anytime: anytime,
      start: anytime ? "" : (clockFromMinutes(minutesFromTime(ev.start) || 480)),
      dur: Math.max(5, Math.min(2880, Number(ev.dur) || 30)),
      color: /^#[0-9a-f]{6}$/i.test(String(ev.color || "")) ? ev.color : "#7C6FF0",
      repeat: /^(none|daily|weekdays|weekly|dias|mensual)$/.test(reglaDe(ev)) ? reglaDe(ev) : "none",
      remindMin: rm,
      steps: steps,
      scene: sanitizeText(ev.scene || "", 32)
    };
    if (out.repeat === "dias") {
      out.dias = lista(ev.dias).map(Number).filter(function (x, i, v) { return x >= 0 && x <= 6 && Math.floor(x) === x && v.indexOf(x) === i; }).sort();
      if (!out.dias.length) { out.repeat = "weekly"; delete out.dias; }
    }
    if (out.repeat !== "none") {
      var solo = lista(ev.solo).filter(function (x, i, v) { return /^(guardia|posguardia|libre)$/.test(String(x)) && v.indexOf(x) === i; });
      if (solo.length && solo.length < 3) out.solo = solo;
      if (esYmd(ev.hasta)) out.hasta = ev.hasta;
      var fuera = lista(ev.skipped).filter(esYmd);
      if (fuera.length) out.skipped = fuera;
    }
    if (/^[a-z]{3,16}$/.test(String(ev.cat || ""))) out.cat = ev.cat;
    if (ev.sourceApp) out.sourceApp = sanitizeText(ev.sourceApp, 24);
    if (ev.sourceLabel) out.sourceLabel = sanitizeText(ev.sourceLabel, 40);
    if (ev.sourceHref && safeHref(ev.sourceHref)) out.sourceHref = safeHref(ev.sourceHref);
    if (ev.sourceKey) out.sourceKey = sanitizeText(ev.sourceKey, 80);
    return out;
  }

  function addEvent(ev, storage) {
    var list = getActs(storage);
    var norm = normalizeEvent(ev);
    list.push(norm);
    saveActs(list, storage);
    return norm;
  }

  function upsertBySource(sourceKey, ev, storage) {
    var sk = sanitizeText(sourceKey, 80);
    var list = getActs(storage);
    var norm = normalizeEvent(ev);
    norm.sourceKey = sk;
    var idx = -1, i;
    for (i = 0; i < list.length; i++) {
      if (list[i] && list[i].sourceKey === sk) {
        idx = i;
        break;
      }
    }
    if (idx >= 0) {
      norm.id = list[idx].id || norm.id;
      list[idx] = norm;
    } else {
      list.push(norm);
    }
    saveActs(list, storage);
    return norm;
  }

  function syncRolToRitmo(daysAhead, storage, fromDate) {
    var rol = readRol(storage);
    if (!rol) return { ok: false, count: 0, reason: "no_rol" };
    var span = Math.max(7, Math.min(90, Number(daysAhead) || 30));
    var startDay = fromDate || todayYmd();
    var list = getActs(storage);
    // Conserva historial pasado, reemplaza bloques rol: desde startDay en adelante (con su mismo id: no se pierde lo marcado como hecho)
    var kept = [], ids = {}, i;
    for (i = 0; i < list.length; i++) {
      var a = list[i];
      if (a && typeof a.sourceKey === "string" && a.sourceKey.indexOf("rol:") === 0 && a.date >= startDay) {
        ids[a.sourceKey] = a.id;
        continue;
      }
      kept.push(a);
    }
    var added = 0;
    for (i = 0; i < span; i++) {
      var ymd = addDays(startDay, i);
      var gs = guardiaState(ymd, storage);
      if (gs.status === "guardia") {
        gs.guardias.forEach(function (g, k) { // una por cada guardia de ese día
          var clave = "rol:" + ymd + ":guardia" + (k ? ":" + g.id : "");
          kept.push(normalizeEvent({
            id: ids[clave],
            date: ymd,
            emoji: "🏥",
            title: tituloGuardia(g.nombre),
            anytime: false,
            start: g.ent,
            dur: durGuardia(g),
            cat: "hospital",
            color: "#EC6A8C",
            repeat: "none",
            remindMin: 60,
            steps: ["Pase de visita y pendientes", "Revisar ingresos y signos de alarma"],
            sourceApp: "rol",
            sourceLabel: "Rol de guardias",
            sourceKey: clave
          }, ymd));
          added++;
        });
      } else if (gs.status === "posguardia") {
        kept.push(normalizeEvent({
          id: ids["rol:" + ymd + ":posguardia"],
          date: ymd,
          emoji: "😴",
          cat: "descanso",
          title: "Posguardia · recuperación",
          anytime: true,
          start: "",
          dur: 90,
          color: "#7C6FF0",
          repeat: "none",
          remindMin: 0,
          steps: ["Descanso reparador", "Repaso ligero opcional"],
          sourceApp: "rol",
          sourceLabel: "Rol de guardias",
          sourceKey: "rol:" + ymd + ":posguardia"
        }, ymd));
        added++;
      }
    }
    saveActs(kept, storage);
    return { ok: true, count: added, rol: rol };
  }

  function syncStudyPlanToRitmo(appId, blocks, meta, storage, fromDate) {
    var cleanApp = sanitizeText(appId, 24).toLowerCase();
    if (!cleanApp) return { ok: false, count: 0 };
    var arr = Array.isArray(blocks) ? blocks : [];
    var startDay = fromDate || todayYmd();
    var pfx = "plan:" + cleanApp + ":";
    var i;
    for (i = 0; i < arr.length; i++) {
      if (arr[i] && /^\d{4}-\d{2}-\d{2}$/.test(String(arr[i].date || "")) && arr[i].date < startDay) {
        startDay = arr[i].date;
      }
    }
    var list = getActs(storage);
    var kept = [], ids = {};
    for (i = 0; i < list.length; i++) {
      var a = list[i];
      if (a && typeof a.sourceKey === "string" && a.sourceKey.indexOf(pfx) === 0 && a.date >= startDay) {
        ids[a.date + "|" + a.title] = a.id; // el mismo tema el mismo día conserva su marca de hecho
        continue;
      }
      kept.push(a);
    }
    var added = 0;
    for (i = 0; i < arr.length; i++) {
      var b = arr[i];
      if (!b) continue;
      var ev = normalizeEvent({
        date: b.date,
        emoji: b.emoji || "📚",
        title: b.title,
        anytime: !!b.anytime,
        start: b.start || "20:00",
        dur: b.dur || 45,
        color: b.color || "#7C6FF0",
        repeat: "none",
        remindMin: b.remindMin != null ? b.remindMin : 15,
        steps: b.steps || [],
        sourceApp: cleanApp,
        sourceLabel: b.sourceLabel || (meta && meta.label) || cleanApp,
        sourceHref: b.sourceHref || (meta && meta.href) || ("../" + cleanApp + "/"),
        sourceKey: pfx + (b.date || startDay) + ":" + i
      }, startDay);
      var mismo = ev.date + "|" + ev.title;
      if (ids[mismo]) { ev.id = ids[mismo]; delete ids[mismo]; }
      kept.push(ev);
      added++;
    }
    saveActs(kept, storage);
    var sm = lsRead(PREFIX + "study_meta", {}, storage);
    if (!sm || typeof sm !== "object" || Array.isArray(sm)) sm = {};
    sm[cleanApp] = {
      appId: cleanApp,
      label: sanitizeText((meta && meta.label) || cleanApp, 40),
      href: safeHref((meta && meta.href) || ("../" + cleanApp + "/")),
      count: added,
      syncedAt: startDay
    };
    lsWrite(PREFIX + "study_meta", sm, storage);
    return { ok: true, count: added };
  }

  function getStudyMeta(storage) {
    var m = lsRead(PREFIX + "study_meta", {}, storage);
    return m && typeof m === "object" && !Array.isArray(m) ? m : {};
  }

  /* ================= Exportación .ics (RFC 5545 100% offline) ================= */
  function icsEscape(s) {
    return String(s == null ? "" : s)
      .replace(/\\/g, "\\\\")
      .replace(/;/g, "\\;")
      .replace(/,/g, "\\,")
      .replace(/\r?\n/g, "\\n");
  }

  function fmtIcsDateTime(ymd, hhmm) {
    var y = String(ymd || todayYmd()).replace(/-/g, "");
    var m = minutesFromTime(hhmm);
    if (m == null) return y + "T090000";
    return y + "T" + pad(Math.floor(m / 60)) + pad(m % 60) + "00";
  }

  function addMinutesIcs(ymd, hhmm, durMin) {
    var baseMin = minutesFromTime(hhmm);
    if (baseMin == null) baseMin = 540;
    var total = baseMin + Math.max(5, Number(durMin) || 30);
    var extraDays = Math.floor(total / 1440);
    var remMin = total % 1440;
    return fmtIcsDateTime(addDays(ymd, extraDays), clockFromMinutes(remMin));
  }

  function buildICS(events, calName) {
    var lines = [
      "BEGIN:VCALENDAR",
      "VERSION:2.0",
      "PRODID:-//Resident Assist//Ritmo 1.0//ES",
      "CALSCALE:GREGORIAN",
      "X-WR-CALNAME:" + icsEscape(calName || "Resident Assist · Ritmo")
    ];
    var list = Array.isArray(events) ? events : [];
    var now = new Date();
    var stamp = now.getUTCFullYear() + pad(now.getUTCMonth() + 1) + pad(now.getUTCDate()) +
      "T" + pad(now.getUTCHours()) + pad(now.getUTCMinutes()) + pad(now.getUTCSeconds()) + "Z";
    var i;
    for (i = 0; i < list.length; i++) {
      var ev = normalizeEvent(list[i]), diaEntero = ev.anytime || !ev.start, ini = ev.date, k;
      for (k = 0; ev.repeat !== "none" && k < 7 && !caeEnRegla(ev, ini); k++) ini = addDays(ini, 1); // el primero cae en un día de la regla
      lines.push("BEGIN:VEVENT");
      lines.push("UID:" + icsEscape((ev.sourceKey || ev.id) + "-" + ev.date + "@residentassist.app"));
      lines.push("DTSTAMP:" + stamp);
      if (diaEntero) {
        lines.push("DTSTART;VALUE=DATE:" + ini.replace(/-/g, ""));
        lines.push("DTEND;VALUE=DATE:" + addDays(ini, 1).replace(/-/g, ""));
      } else {
        lines.push("DTSTART:" + fmtIcsDateTime(ini, ev.start));
        lines.push("DTEND:" + addMinutesIcs(ini, ev.start, ev.dur));
      }
      if (ev.repeat !== "none") {
        var diaMes = parseYmd(ev.date).getDate(), regla = "FREQ=WEEKLY";
        if (ev.repeat === "daily") regla = "FREQ=DAILY";
        else if (ev.repeat === "weekdays") regla = "FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR";
        else if (ev.repeat === "dias") regla = "FREQ=WEEKLY;BYDAY=" + ev.dias.map(function (x) { return ["SU", "MO", "TU", "WE", "TH", "FR", "SA"][x]; }).join(",");
        else if (ev.repeat === "mensual") regla = "FREQ=MONTHLY" + (diaMes > 28 ? ";BYMONTHDAY=" + [28, 29, 30, 31].slice(0, diaMes - 27).join(",") + ";BYSETPOS=-1" : "");
        if (ev.hasta) regla += ";UNTIL=" + ev.hasta.replace(/-/g, "") + (diaEntero ? "" : "T235959");
        lines.push("RRULE:" + regla);
        lista(ev.skipped).forEach(function (f) {
          lines.push(diaEntero ? "EXDATE;VALUE=DATE:" + f.replace(/-/g, "") : "EXDATE:" + fmtIcsDateTime(f, ev.start));
        });
      }
      lines.push("SUMMARY:" + icsEscape((ev.emoji ? ev.emoji + " " : "") + ev.title));
      var desc = [];
      if (ev.sourceLabel) desc.push("Origen: " + ev.sourceLabel);
      if (ev.steps && ev.steps.length) desc.push("Pasos: " + ev.steps.join(" | "));
      if (desc.length) lines.push("DESCRIPTION:" + icsEscape(desc.join(" — ")));
      if (ev.remindMin > 0) {
        lines.push("BEGIN:VALARM");
        lines.push("ACTION:DISPLAY");
        lines.push("DESCRIPTION:" + icsEscape(ev.title));
        lines.push("TRIGGER:-PT" + Math.floor(ev.remindMin) + "M");
        lines.push("END:VALARM");
      }
      lines.push("END:VEVENT");
    }
    lines.push("END:VCALENDAR");
    return lines.join("\r\n") + "\r\n";
  }

  /* Lo que se manda al calendario del teléfono desde `desde`: lo que se repite va como regla; lo que depende del rol o de las
     vacaciones, o cambió de hora un día, va día por día hasta `dias` adelante. */
  function paraIcs(list, desde, dias, storage) {
    var out = [];
    lista(list).forEach(function (a) {
      if (!a) return;
      if (reglaDe(a) === "none") { if (a.date >= desde) out.push(ocurrencia(a, a.date)); return; }
      if (a.hasta && a.hasta < desde) return;
      var movidas = a.mov && Object.keys(a.mov).some(function (f) { return f >= desde; });
      if (!lista(a.solo).length && !movidas && !(a.cat === "hospital" && rolModelo(storage).vacaciones.length)) { out.push(a); return; }
      for (var i = 0; i < dias; i++) {
        var d = addDays(desde, i);
        if (!occursOn(a, d, storage)) continue;
        var o = copiar(ocurrencia(a, d));
        o.date = d;
        o.repeat = "none";
        out.push(o);
      }
    });
    return out;
  }

  function downloadICS(events, filename, calName) {
    var content = buildICS(events, calName);
    if (!root.document || typeof Blob === "undefined" || !root.URL || !root.URL.createObjectURL) {
      return content;
    }
    var blob = new Blob([content], { type: "text/calendar;charset=utf-8" });
    var url = root.URL.createObjectURL(blob);
    var a = root.document.createElement("a");
    a.href = url;
    a.download = sanitizeText(filename || "resident-assist-ritmo.ics", 64) || "resident-assist-ritmo.ics";
    root.document.body.appendChild(a);
    a.click();
    root.document.body.removeChild(a);
    setTimeout(function () { try { root.URL.revokeObjectURL(url); } catch (_) {} }, 1000);
    return content;
  }

  /* ================= Notificaciones y recordatorios ================= */
  function notifPermission() {
    if (!root.Notification) return "unsupported";
    return root.Notification.permission || "default";
  }

  function requestNotifPermission(cb) {
    if (!root.Notification || typeof root.Notification.requestPermission !== "function") {
      if (cb) cb("unsupported");
      return Promise.resolve("unsupported");
    }
    try {
      return root.Notification.requestPermission().then(function (p) {
        if (cb) cb(p);
        return p;
      });
    } catch (_) {
      if (cb) cb("default");
      return Promise.resolve("default");
    }
  }

  function showNotification(title, body, opts) {
    if (!root.Notification || root.Notification.permission !== "granted") return false;
    opts = opts || {};
    var payload = { body: body || "", data: { url: safeHref(opts.url || "") || "./" } };
    try {
      if (root.navigator && root.navigator.serviceWorker && typeof root.navigator.serviceWorker.getRegistration === "function") {
        root.navigator.serviceWorker.getRegistration().then(function (reg) {
          if (reg && typeof reg.showNotification === "function") {
            reg.showNotification(title, payload);
          } else {
            new root.Notification(title, { body: payload.body });
          }
        });
        return true;
      }
      new root.Notification(title, { body: payload.body });
      return true;
    } catch (_) {
      return false;
    }
  }

  function checkDueReminders(nowDate, storage) {
    var now = nowDate instanceof Date ? nowDate : new Date();
    var ymd = toYmd(now);
    var nm = now.getHours() * 60 + now.getMinutes();
    var list = dayActs(ymd, storage);
    var marks = getMarks(storage);
    var fired = lsRead(PREFIX + "fired", {}, storage);
    if (!fired || typeof fired !== "object" || Array.isArray(fired)) fired = {};
    var due = [], i, changed = false;

    for (i = 0; i < list.length; i++) {
      var a = list[i];
      if (!a || a.anytime || !a.start) continue;
      if (marks[markKey(a, ymd)]) continue;
      var st = minutesFromTime(a.start);
      if (st === null) continue;
      var rm = Number(a.remindMin) || 0;
      if (rm > 0) {
        var preKey = "pre|" + a.id + "|" + ymd;
        if (nm >= st - rm && nm < st && !fired[preKey]) {
          fired[preKey] = 1;
          changed = true;
          due.push({
            kind: "pre",
            key: preKey,
            act: a,
            title: (a.emoji ? a.emoji + " " : "") + a.title,
            body: "En " + Math.max(1, st - nm) + " min (" + a.start + ")"
          });
        }
      }
      var startKey = a.id + "|" + ymd;
      if (nm >= st && nm - st <= 2 && !fired[startKey]) {
        fired[startKey] = 1;
        changed = true;
        due.push({
          kind: "start",
          key: startKey,
          act: a,
          title: (a.emoji ? a.emoji + " " : "") + a.title,
          body: "Comienza ahora (" + a.start + ")"
        });
      }
    }

    if (changed) {
      // Depura entradas de días anteriores solo cuando ya hubo una escritura real
      var clean = {}, keys = Object.keys(fired);
      for (i = 0; i < keys.length; i++) {
        if (keys[i].indexOf(ymd) !== -1) clean[keys[i]] = fired[keys[i]];
      }
      lsWrite(PREFIX + "fired", clean, storage);
    }
    return due;
  }

  /* «+10 min» del aviso: mueve solo la de ese día y vuelve a avisar a la nueva hora. Devuelve la hora nueva. */
  function posponer(actId, ymd, min, storage, nowDate) {
    var list = getActs(storage), fired = lsRead(PREFIX + "fired", {}, storage), a = null, i;
    for (i = 0; i < list.length; i++) { if (list[i] && list[i].id === actId) a = list[i]; }
    if (!a) return "";
    var now = nowDate instanceof Date ? nowDate : new Date();
    var ahora = toYmd(now) === ymd ? now.getHours() * 60 + now.getMinutes() : 0;
    var nueva = clockFromMinutes(Math.min(Math.max(minutesFromTime(ocurrencia(a, ymd).start) || 0, ahora) + (Number(min) || 10), 1435));
    if (reglaDe(a) !== "none") {
      if (!a.mov || typeof a.mov !== "object" || Array.isArray(a.mov)) a.mov = {};
      a.mov[ymd] = nueva;
    } else {
      a.start = nueva;
      a.anytime = false;
    }
    saveActs(list, storage);
    if (!fired || typeof fired !== "object" || Array.isArray(fired)) fired = {};
    delete fired[actId + "|" + ymd];
    fired["pre|" + actId + "|" + ymd] = 1; // ya se avisó antes; falta el de la hora nueva
    lsWrite(PREFIX + "fired", fired, storage);
    return nueva;
  }

  /* ================= Banner in-app y Bucle de recordatorios ================= */
  var styleInjected = false;
  var loopTimer = null;

  function injectStyles() {
    if (styleInjected || !root.document) return;
    if (root.document.getElementById("ra-ritmo-style")) { styleInjected = true; return; }
    styleInjected = true;
    var css = [
      ".ra-r-banner{position:fixed;left:50%;bottom:calc(74px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:135;width:min(92vw,440px);padding:12px 14px;border-radius:16px;background:var(--modal-bg,#161518);color:var(--text,#f3f1ee);border:1px solid var(--gold-line,rgba(214,165,64,.42));box-shadow:0 16px 38px rgba(0,0,0,.38);display:flex;align-items:center;justify-content:space-between;gap:10px;font-family:var(--font,system-ui,sans-serif)}",
      ".ra-r-btxt{min-width:0;flex:1}.ra-r-btitle{font-size:13.5px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ra-r-bsub{font-size:12px;color:var(--muted,#9a948c)}",
      ".ra-r-bacts{display:flex;gap:6px;flex:none;align-items:center}",
      ".ra-r-btn{border:1px solid var(--line-2,rgba(255,255,255,.16));background:var(--inset,#1c1b1d);color:var(--text,#f3f1ee);border-radius:999px;padding:6px 11px;font-size:12px;font-weight:700;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:4px}",
      ".ra-r-btn.gold{background:var(--gold,#d6a540);color:var(--gold-ink,#1a1408);border-color:transparent}",
      ".ra-r-btn.sm{padding:4px 9px;font-size:11.5px}",
      ".ra-r-dot{position:relative}.ra-r-dot::after{content:'';position:absolute;top:5px;right:5px;width:7px;height:7px;border-radius:50%;background:var(--gold,#d6a540)}",
      ".ra-r-backdrop{position:fixed;inset:0;z-index:130;display:none;align-items:flex-end;justify-content:center;background:rgba(0,0,0,.58);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);font-family:var(--font,system-ui,sans-serif)}",
      ".ra-r-backdrop.open{display:flex}",
      "@media(min-width:720px){.ra-r-backdrop{align-items:center}}",
      ".ra-r-modal{width:100%;max-width:520px;max-height:88vh;overflow-y:auto;background:var(--modal-bg,#141314);color:var(--text,#f3f1ee);border:1px solid var(--line-2,rgba(255,255,255,.14));border-radius:24px 24px 0 0;padding:12px 18px calc(22px + env(safe-area-inset-bottom))}",
      "@media(min-width:720px){.ra-r-modal{border-radius:24px}}",
      ".ra-r-grab{width:38px;height:4px;border-radius:2px;background:var(--tint-3,rgba(255,255,255,.18));margin:0 auto 10px}",
      ".ra-r-mhead{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px}",
      ".ra-r-mhead h3{margin:0;font-size:18px;font-weight:800}",
      ".ra-r-sec{margin-top:12px;padding-top:12px;border-top:1px solid var(--line,rgba(255,255,255,.08))}",
      ".ra-r-sec h4{margin:0 0 8px;font-size:13.5px;font-weight:750;color:var(--gold-text,#d6a540);text-transform:uppercase;letter-spacing:.04em}",
      ".ra-r-row{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}",
      ".ra-r-field{display:flex;flex-direction:column;gap:4px;font-size:12px;font-weight:600;color:var(--muted,#9a948c)}",
      ".ra-r-in{width:100%;box-sizing:border-box;padding:9px 11px;border-radius:12px;border:1px solid var(--line-2,rgba(255,255,255,.15));background:var(--inset,#1b1a1b);color:var(--text,#f3f1ee);font-size:13.5px;font-family:inherit}",
      ".ra-r-pill{display:inline-flex;align-items:center;gap:6px;padding:4px 10px;border-radius:999px;font-size:11.5px;font-weight:700;background:var(--tint-1,rgba(255,255,255,.05));border:1px solid var(--line-2,rgba(255,255,255,.12))}",
      ".ra-r-pill.guardia{background:var(--danger-bg,rgba(229,72,77,.12));color:var(--danger-ink,#f2a199);border-color:var(--danger-line,rgba(229,72,77,.3))}",
      ".ra-r-pill.posguardia{background:var(--gold-soft,rgba(214,165,64,.12));color:var(--gold-text,#d6a540);border-color:var(--gold-line,rgba(214,165,64,.35))}",
      ".ra-r-list{display:flex;flex-direction:column;gap:6px;margin-top:8px}",
      ".ra-r-item{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 10px;border-radius:12px;background:var(--inset,#1b1a1b);border:1px solid var(--line,rgba(255,255,255,.08));font-size:13px}",
      ".ra-r-note{font-size:11.5px;color:var(--muted,#9a948c);margin-top:6px;line-height:1.4}",
      ".ra-r-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}",
      "@media(max-width:430px){.ra-r-hdr{gap:6px!important}.ra-r-hrow{gap:4px!important}.ra-r-hrow>.ra-r-sq{width:32px!important;height:32px!important;min-width:32px!important;padding:0!important}.ra-r-hrow>.ra-r-sq svg{width:18px;height:18px}.ra-r-hrow>button:not(.ra-r-sq){padding-left:8px!important;padding-right:8px!important}}"
    ].join("\n");
    var st = root.document.createElement("style");
    st.id = "ra-ritmo-style";
    st.textContent = css;
    (root.document.head || root.document.documentElement).appendChild(st);
  }

  function showInAppBanner(item, baseHref) {
    if (!root.document || !root.document.body) return;
    injectStyles();
    var old = root.document.getElementById("ra-ritmo-banner");
    if (old && old.parentNode) old.parentNode.removeChild(old);
    var div = root.document.createElement("div");
    div.id = "ra-ritmo-banner";
    div.className = "ra-r-banner";
    div.setAttribute("role", "status");
    var href = safeHref((item.act && item.act.sourceHref) || baseHref || "../ritmo/") || "../ritmo/";
    div.innerHTML =
      '<div class="ra-r-btxt"><div class="ra-r-btitle">' + escHtml(item.title) + '</div>' +
      '<div class="ra-r-bsub">' + escHtml(item.body) + '</div></div>' +
      '<div class="ra-r-bacts">' +
        '<a class="ra-r-btn gold sm" href="' + escHtml(href) + '">Abrir</a>' +
        '<button type="button" class="ra-r-btn sm" id="ra-r-snooze">+10m</button>' +
        '<button type="button" class="ra-r-btn sm" id="ra-r-close" aria-label="Cerrar">✕</button>' +
      '</div>';
    root.document.body.appendChild(div);
    var closeBtn = root.document.getElementById("ra-r-close");
    if (closeBtn) closeBtn.onclick = function () { if (div.parentNode) div.parentNode.removeChild(div); };
    var snz = root.document.getElementById("ra-r-snooze");
    if (snz && item.act) {
      snz.onclick = function () {
        posponer(item.act.id, todayYmd(), 10);
        if (div.parentNode) div.parentNode.removeChild(div);
      };
    }
  }

  function startReminderLoop(opts) {
    opts = opts || {};
    var baseHref = opts.baseHref || "../ritmo/";
    function runCheck() {
      var due = checkDueReminders(new Date(), opts.storage);
      var i;
      for (i = 0; i < due.length; i++) {
        showNotification(due[i].title, due[i].body, {
          url: (due[i].act && due[i].act.sourceHref) || baseHref
        });
        showInAppBanner(due[i], baseHref);
        if (typeof opts.onDue === "function") opts.onDue(due[i]);
      }
    }
    if (loopTimer) clearInterval(loopTimer);
    if (typeof root.setInterval === "function") {
      loopTimer = root.setInterval(runCheck, 30000);
    }
    if (root.document && typeof root.document.addEventListener === "function") {
      root.document.addEventListener("visibilitychange", function () {
        if (!root.document.hidden) runCheck();
      });
    }
    return runCheck;
  }

  /* ================= Modal ligero Base44 para apps Assist / Hub ================= */
  function renderAssistSheetBody(opts) {
    var doc = root.document;
    var body = doc.getElementById("ra-ritmo-sheet-body");
    if (!body) return;
    var today = todayYmd();
    var gs = guardiaState(today);
    var items = dayActs(today).filter(function (a) { return !isDone(a, today); });
    var perm = notifPermission();
    var gCls = gs.status === "guardia" ? "guardia" : gs.status === "posguardia" ? "posguardia" : "";
    var gTxt = "Sin rol configurado";
    if (gs.rol) {
      if (gs.status === "guardia") gTxt = "Hoy guardia · " + gs.rol.nombre + " (" + gs.rol.horario + ")";
      else if (gs.vacaciones) gTxt = "Vacaciones hasta el " + fechaCorta(gs.vacaciones.hasta);
      else if (gs.status === "posguardia") gTxt = "Hoy posguardia · recuperación";
      else if (gs.nextDate) gTxt = "Próx. guardia: " + fechaCorta(gs.nextDate) + " (" + (gs.daysUntil === 1 ? "mañana" : "en " + gs.daysUntil + " d") + ")";
      else gTxt = "Sin guardias próximas";
    }
    var listHtml = items.length
      ? items.slice(0, 4).map(function (a) {
          return '<div class="ra-r-item"><span>' + escHtml((a.emoji || "✨") + " " + a.title) + '</span>' +
            '<span class="ra-r-bsub">' + escHtml(a.anytime || !a.start ? "Sin hora" : a.start) + '</span></div>';
        }).join("")
      : '<div class="ra-r-note">Sin bloques pendientes para hoy en Ritmo.</div>';
    var ritmoHref = safeHref(opts.ritmoHref || "../ritmo/") || "../ritmo/";

    body.innerHTML =
      '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap">' +
        '<span class="ra-r-pill ' + gCls + '">' + escHtml(gTxt) + '</span>' +
        '<a class="ra-r-btn gold sm" href="' + escHtml(ritmoHref) + '">Abrir Ritmo →</a>' +
      '</div>' +
      '<div class="ra-r-list">' + listHtml + '</div>' +
      '<div class="ra-r-sec">' +
        '<h4>Agregar recordatorio a Ritmo</h4>' +
        '<label class="ra-r-field">Título genérico (sin datos de pacientes)' +
          '<input id="ra-r-f-title" class="ra-r-in" type="text" maxlength="80" placeholder="Ej. Revisar pendiente clínico / Repasar guía" value="' + escHtml(opts.defaultTitle || ("Pendiente · " + (opts.label || "Guardia"))) + '">' +
        '</label>' +
        '<div class="ra-r-row">' +
          '<label class="ra-r-field">Fecha<input id="ra-r-f-date" class="ra-r-in" type="date" value="' + today + '"></label>' +
          '<label class="ra-r-field">Hora<input id="ra-r-f-time" class="ra-r-in" type="time" value="20:00"></label>' +
        '</div>' +
        '<div class="ra-r-row">' +
          '<label class="ra-r-field">Duración<select id="ra-r-f-dur" class="ra-r-in"><option value="15">15 min</option><option value="30" selected>30 min</option><option value="45">45 min</option><option value="60">60 min</option></select></label>' +
          '<label class="ra-r-field">Aviso previo<select id="ra-r-f-rem" class="ra-r-in"><option value="0">Al iniciar</option><option value="5">5 min antes</option><option value="15" selected>15 min antes</option><option value="30">30 min antes</option><option value="60">60 min antes</option></select></label>' +
        '</div>' +
        '<p class="ra-r-note">Candado LFPDPPP: no escribas nombres de pacientes, camas ni expedientes. Se guarda enlace directo para volver a ' + escHtml(opts.label || "esta app") + '.</p>' +
        '<div class="ra-r-actions">' +
          '<button type="button" class="ra-r-btn gold" id="ra-r-save-btn">Guardar en Ritmo</button>' +
          '<button type="button" class="ra-r-btn" id="ra-r-sync-rol">Sincronizar Rol (30 d)</button>' +
          '<button type="button" class="ra-r-btn" id="ra-r-ics">Exportar .ics</button>' +
          '<button type="button" class="ra-r-btn" id="ra-r-notif">' + (perm === "granted" ? "Notif. activas" : "Activar notificaciones") + '</button>' +
        '</div>' +
        '<div class="ra-r-note" id="ra-r-feedback" aria-live="polite"></div>' +
      '</div>';

    function msg(t) { var f = doc.getElementById("ra-r-feedback"); if (f) f.textContent = t; }
    doc.getElementById("ra-r-save-btn").onclick = function () {
      var ttl = sanitizeText((doc.getElementById("ra-r-f-title") || {}).value, 80);
      if (!ttl) { msg("Escribe un título breve."); return; }
      addEvent({
        date: (doc.getElementById("ra-r-f-date") || {}).value || today,
        start: (doc.getElementById("ra-r-f-time") || {}).value || "20:00",
        dur: Number((doc.getElementById("ra-r-f-dur") || {}).value) || 30,
        remindMin: Number((doc.getElementById("ra-r-f-rem") || {}).value) || 0,
        emoji: "📌",
        color: "#7C6FF0",
        title: ttl,
        sourceApp: opts.appId || "assist",
        sourceLabel: opts.label || "Resident Assist",
        sourceHref: opts.appHref || ("../" + (opts.appId || "") + "/")
      });
      renderAssistSheetBody(opts);
      msg("Guardado en Ritmo correctamente.");
      refreshHeaderDot(opts.btnEl);
    };
    doc.getElementById("ra-r-sync-rol").onclick = function () {
      var res = syncRolToRitmo(30);
      if (!res.ok) { msg("Configura primero tu Rol de guardias para sincronizarlo."); return; }
      renderAssistSheetBody(opts);
      msg("Rol sincronizado a Ritmo (" + res.count + " bloques en 30 días).");
      refreshHeaderDot(opts.btnEl);
    };
    doc.getElementById("ra-r-ics").onclick = function () {
      var upcoming = paraIcs(getActs(), today, 60);
      if (!upcoming.length) { msg("No hay bloques próximos para exportar."); return; }
      downloadICS(upcoming, "resident-assist-agenda.ics", "Resident Assist · Ritmo");
      msg("Calendario .ics descargado (" + upcoming.length + " eventos).");
    };
    doc.getElementById("ra-r-notif").onclick = function () {
      requestNotifPermission(function (p) {
        renderAssistSheetBody(opts);
        msg(p === "granted" ? "Notificaciones activadas." : "Permiso actual: " + p + ".");
      });
    };
  }

  function openQuickModal(opts) {
    if (!root.document || !root.document.body) return;
    injectStyles();
    opts = opts || {};
    var doc = root.document;
    var wrap = doc.getElementById("ra-ritmo-sheet");
    if (!wrap) {
      wrap = doc.createElement("div");
      wrap.id = "ra-ritmo-sheet";
      wrap.className = "ra-r-backdrop";
      wrap.setAttribute("role", "dialog");
      wrap.setAttribute("aria-modal", "true");
      wrap.setAttribute("aria-labelledby", "ra-r-sheet-title");
      wrap.innerHTML =
        '<div class="ra-r-modal">' +
          '<div class="ra-r-grab" aria-hidden="true"></div>' +
          '<div class="ra-r-mhead">' +
            '<h3 id="ra-r-sheet-title">Ritmo · Agenda y recordatorios</h3>' +
            '<button type="button" class="ra-r-btn sm" id="ra-r-sheet-x" aria-label="Cerrar">Cerrar</button>' +
          '</div>' +
          '<div id="ra-ritmo-sheet-body"></div>' +
        '</div>';
      doc.body.appendChild(wrap);
      doc.getElementById("ra-r-sheet-x").onclick = function () { wrap.classList.remove("open"); };
      wrap.addEventListener("click", function (e) { if (e.target === wrap) wrap.classList.remove("open"); });
    }
    renderAssistSheetBody(opts);
    wrap.classList.add("open");
  }

  function refreshHeaderDot(btn) {
    if (!btn) return;
    var t = todayYmd();
    var gs = guardiaState(t);
    var pending = dayActs(t).some(function (a) { return !isDone(a, t); });
    btn.classList.toggle("ra-r-dot", pending || gs.status !== "libre");
  }

  function mountAssistWidget(opts) {
    if (!root.document) return;
    opts = opts || {};
    var doc = root.document;
    var themeBtn = doc.getElementById("btn-theme");
    if (themeBtn && themeBtn.parentNode && !doc.getElementById("btn-ra-ritmo")) {
      injectStyles();
      var b = doc.createElement("button");
      b.type = "button";
      b.id = "btn-ra-ritmo";
      b.className = themeBtn.className || "hbtn hbtn-round";
      b.title = "Ritmo · Agenda y recordatorios";
      b.setAttribute("aria-label", "Abrir Ritmo y recordatorios");
      b.innerHTML = '<svg class="ic" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="3"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line><path d="M12 14v3"></path><path d="M12 19h.01"></path></svg>';
      refreshHeaderDot(b);
      b.addEventListener("click", function () {
        opts.btnEl = b;
        openQuickModal(opts);
      });
      themeBtn.parentNode.insertBefore(b, themeBtn);
      // Encabezado compacto en teléfono (<= 430 px): la fila y su encabezado reciben clases; el CSS vive en injectStyles.
      var row = themeBtn.parentNode, kids = row.children, cls = themeBtn.className;
      row.className += " ra-r-hrow";
      if (row.parentNode && row.parentNode.classList) row.parentNode.classList.add("ra-r-hdr");
      for (var i = 0; i < kids.length; i++) { if (kids[i].tagName === "BUTTON" && kids[i].className === cls) kids[i].className += " ra-r-sq"; }
    }

    // Botones no intrusivos en el panel de Rol de guardias si existe en la app
    var rolSave = doc.getElementById("btn-rol-save");
    var rolAnchor = rolSave ? rolSave.parentNode : doc.getElementById("rol-cal");
    if (rolAnchor && !doc.getElementById("btn-rol-sync-ritmo")) {
      injectStyles();
      var bar = doc.createElement("div");
      bar.className = "ra-r-actions";
      bar.style.marginTop = "8px";
      bar.innerHTML =
        '<button type="button" class="ra-r-btn sm gold" id="btn-rol-sync-ritmo">Enviar rol a Ritmo (30 d)</button>' +
        '<button type="button" class="ra-r-btn sm" id="btn-rol-export-ics">Exportar .ics</button>' +
        '<span class="ra-r-note" id="rol-ritmo-msg" style="margin:0;align-self:center"></span>';
      if (rolSave) rolAnchor.insertAdjacentElement("afterend", bar);
      else rolAnchor.insertAdjacentElement("beforebegin", bar);
      doc.getElementById("btn-rol-sync-ritmo").addEventListener("click", function () {
        var r = syncRolToRitmo(30);
        var m = doc.getElementById("rol-ritmo-msg");
        if (m) m.textContent = r.ok ? "Enviado (" + r.count + " bloques)." : "Guarda un rol primero.";
        refreshHeaderDot(doc.getElementById("btn-ra-ritmo"));
      });
      doc.getElementById("btn-rol-export-ics").addEventListener("click", function () {
        var rol = readRol();
        var msgEl = doc.getElementById("rol-ritmo-msg");
        if (!rol) { if (msgEl) msgEl.textContent = "Guarda un rol primero."; return; }
        var evs = [], base = todayYmd(), i;
        for (i = 0; i < 30; i++) {
          var d = addDays(base, i);
          guardiasDe(d).forEach(function (g) {
            evs.push({ date: d, start: g.ent, dur: durGuardia(g), emoji: "🏥", title: tituloGuardia(g.nombre), remindMin: 60, sourceLabel: "Rol de guardias", sourceKey: "rolics:" + g.id });
          });
        }
        downloadICS(evs, "rol-guardias.ics", "Rol de guardias");
        if (msgEl) msgEl.textContent = "Descargado .ics (" + evs.length + " guardias).";
      });
    }

    startReminderLoop({ baseHref: opts.ritmoHref || "../ritmo/" });
  }

  function autoInit() {
    if (!root.document) return;
    var s = root.document.currentScript || root.document.querySelector("script[data-ra-app]");
    if (!s || !s.getAttribute("data-ra-app")) return;
    var cfg = {
      appId: s.getAttribute("data-ra-app"),
      label: s.getAttribute("data-ra-label") || s.getAttribute("data-ra-app"),
      appHref: s.getAttribute("data-ra-href") || ("../" + s.getAttribute("data-ra-app") + "/"),
      ritmoHref: s.getAttribute("data-ra-ritmo") || "../ritmo/"
    };
    var run = function () { mountAssistWidget(cfg); };
    if (root.document.readyState === "loading") root.document.addEventListener("DOMContentLoaded", run);
    else run();
  }

  root.RARitmo = {
    version: VERSION,
    PREFIX: PREFIX,
    APP_CATALOG: APP_CATALOG,
    todayYmd: todayYmd,
    addDays: addDays,
    diffDays: diffDays,
    minutesFromTime: minutesFromTime,
    clockFromMinutes: clockFromMinutes,
    sanitizeText: sanitizeText,
    readRol: readRol,
    rolModelo: rolModelo,
    guardiasDe: guardiasDe,
    vacacionDe: vacacionDe,
    tipoDia: tipoDia,
    durGuardia: durGuardia,
    tituloGuardia: tituloGuardia,
    fechaCorta: fechaCorta,
    guardiaState: guardiaState,
    getActs: getActs,
    saveActs: saveActs,
    getMarks: getMarks,
    isDone: isDone,
    toggleDone: toggleDone,
    occursOn: occursOn,
    ocurrencia: ocurrencia,
    actsDelDia: actsDelDia,
    dayActs: dayActs,
    addEvent: addEvent,
    upsertBySource: upsertBySource,
    syncRolToRitmo: syncRolToRitmo,
    syncStudyPlanToRitmo: syncStudyPlanToRitmo,
    getStudyMeta: getStudyMeta,
    paraIcs: paraIcs,
    buildICS: buildICS,
    downloadICS: downloadICS,
    notifPermission: notifPermission,
    requestNotifPermission: requestNotifPermission,
    showNotification: showNotification,
    checkDueReminders: checkDueReminders,
    posponer: posponer,
    startReminderLoop: startReminderLoop,
    openQuickModal: openQuickModal,
    mountAssistWidget: mountAssistWidget
  };

  autoInit();
})(typeof window !== "undefined" ? window : globalThis);
