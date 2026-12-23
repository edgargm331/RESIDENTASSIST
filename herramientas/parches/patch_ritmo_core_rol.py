# -*- coding: utf-8 -*-
"""RARitmo 1.0.1 (core/ra-ritmo-1.0.js) · El rol de guardias de verdad, para Ritmo v2.0 y para todas las apps que lo leen.

Aditivo: sin datos nuevos se comporta igual que 1.0.0 (las 11 pruebas anteriores no cambian). El Hub y 17 apps guardan este archivo
en su caché con «sirve y refresca»: les llega solo. ENARM, USMLE, MIR y Study no refrescan: les llega con su siguiente versión.
Mientras tanto su núcleo viejo no avisa mal: lo que depende del rol o ya terminó se guarda con `repeat: "x-…"`, que no conoce.
1) Lee el rol completo de TyO (`tyo_rol_v60`: varias guardias, vacaciones y cambios de un día). 1.0.0 buscaba `cada`/`inicio` en
   la raíz, que TyO nunca escribe: el médico con su rol en TyO veía «Sin rol» en Ritmo, el Hub y los planes de estudio.
2) Vacaciones, cambios de un día y otras guardias propias de Ritmo en la clave nueva `ra_v1_ritmo_guardias`; si hay dos roles,
   manda `ra_v1_rol` salvo que se elija TyO (`ra_v1_ritmo_rol_fuente`).
3) Guardias de más de 24 h (7:00 a 15:00 del día siguiente): `sig`; en `ra_v1_rol`, el campo nuevo `ritmo_turno` ("07:00 - 15:00 +0" si
   sale el mismo día; `turno` a secas ya es la etiqueta de Psiq). Sin decirlo se entiende que sale al otro día, que es lo que 1.0.0 hacía con la posguardia. Guardias con `hasta`: al
   cambiar de rotación, las pasadas se conservan.
4) Repeticiones nuevas: días elegidos (`dias`), mensual, hasta una fecha (`hasta`), solo en guardia / posguardia / libres (`solo`) y
   la hora movida un solo día (`mov`). Lo de hospital que se repite no aparece en vacaciones.
5) Fallas corregidas: «+10 min» recorría para siempre la hora de lo que se repite y el aviso de inicio ya no volvía a sonar;
   volver a sincronizar el rol o un plan de estudio borraba lo marcado como hecho; en el .ics la guardia duraba 4 h y los días
   omitidos sí aparecían.

Uso:  python herramientas/parches/patch_ritmo_core_rol.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("core/ra-ritmo-1.0.js")
d.rep('   Solo escribe bajo el prefijo ra_v1_ritmo_*. Lee ra_v1_rol (y tyo_rol_v60 en solo lectura).\n',
      '   Solo escribe bajo el prefijo ra_v1_ritmo_*. Lee ra_v1_rol y tyo_rol_v60 (el rol completo de TyO) en solo lectura.\n', 1)
d.rep('var VERSION = "1.0.0";', 'var VERSION = "1.0.1";', 1)
d.rep('''    { id: "urg", label: "Urg Assist", href: "../urg/" },
    { id: "receta", label: "Recetario", href: "../receta/" },
''', '''    { id: "urg", label: "Urg Assist", href: "../urg/" },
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
''', 1)

# 1) Rol: leer, combinar y calcular.
i = d.txt.index("  /* ================= Rol de guardias compartido ================= */")
j = d.txt.index("  /* ================= Actividades, marcas y sincronización ================= */")
assert d.txt.count("  /* ================= Rol de guardias compartido ================= */") == 1
d.txt = d.txt[:i] + '''  /* ================= Rol de guardias (1.0.1: varias guardias, vacaciones y cambios) =================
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
    return typeof s === "string" && /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && toYmd(parseYmd(s)) === s;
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
    if (!/^\\d{4}-\\d{2}-\\d{2}$/.test(inicio)) return null;
    if (!(cada >= 2 && cada <= 30)) cada = 4;
    var horario = sanitizeText(raw.horario || "08:00 - 08:00", 40) || "08:00 - 08:00";
    var horas = horario.match(/\\b\\d{1,2}:\\d{2}\\b/g) || [];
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
      try { clave += "\\u0001" + (st ? st.getItem(k) : ""); } catch (_) {}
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

  function tituloGuardia(nombre) { return /^\\s*guardia/i.test(nombre) ? nombre : "Guardia · " + nombre; }

  var DIAS_CORTOS = ["dom", "lun", "mar", "mié", "jue", "vie", "sáb"];
  var MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"];
  function fechaCorta(ymd) {
    var f = parseYmd(ymd);
    return DIAS_CORTOS[f.getDay()] + " " + f.getDate() + " " + MESES_CORTOS[f.getMonth()];
  }

''' + d.txt[j:]

# 2) Qué toca cada día: repeticiones nuevas, filtro por tipo de día y hora movida un solo día.
i = d.txt.index("  function occursOn(a, ymd) {")
j = d.txt.index("  function normalizeEvent(ev, fallbackDate) {")
d.txt = d.txt[:i] + '''  /* Cómo se repite. Ritmo guarda con «x-» delante lo que depende del rol o ya terminó: una copia vieja de este archivo (en la caché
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

''' + d.txt[j:]

d.rep('''      repeat: /^(none|daily|weekdays|weekly)$/.test(String(ev.repeat || "")) ? ev.repeat : "none",''',
      '''      repeat: /^(none|daily|weekdays|weekly|dias|mensual)$/.test(reglaDe(ev)) ? reglaDe(ev) : "none",''', 1)
d.rep("dur: Math.max(5, Math.min(1440, Number(ev.dur) || 30)),", "dur: Math.max(5, Math.min(2880, Number(ev.dur) || 30)),", 1)
d.rep('''    if (ev.sourceApp) out.sourceApp = sanitizeText(ev.sourceApp, 24);
''', '''    if (out.repeat === "dias") {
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
''', 1)

# 3) Volver a sincronizar ya no borra lo marcado como hecho.
d.rep('''    // Conserva historial pasado, reemplaza bloques rol: desde startDay en adelante
    var kept = [], i;
    for (i = 0; i < list.length; i++) {
      var a = list[i];
      if (a && typeof a.sourceKey === "string" && a.sourceKey.indexOf("rol:") === 0 && a.date >= startDay) {
        continue;
      }
''', '''    // Conserva historial pasado, reemplaza bloques rol: desde startDay en adelante (con su mismo id: no se pierde lo marcado como hecho)
    var kept = [], ids = {}, i;
    for (i = 0; i < list.length; i++) {
      var a = list[i];
      if (a && typeof a.sourceKey === "string" && a.sourceKey.indexOf("rol:") === 0 && a.date >= startDay) {
        ids[a.sourceKey] = a.id;
        continue;
      }
''', 1)
d.rep('''      if (gs.status === "guardia") {
        kept.push(normalizeEvent({
          date: ymd,
          emoji: "🏥",
          title: "Guardia · " + rol.nombre,
          anytime: false,
          start: rol.startTime,
          dur: 240,
          color: "#EC6A8C",
          repeat: "none",
          remindMin: 60,
          steps: ["Pase de visita y pendientes", "Revisar ingresos y signos de alarma"],
          sourceApp: "rol",
          sourceLabel: "Rol de guardias",
          sourceKey: "rol:" + ymd + ":guardia"
        }, ymd));
        added++;
      } else''', '''      if (gs.status === "guardia") {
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
      } else''', 1)
d.rep('''        kept.push(normalizeEvent({
          date: ymd,
          emoji: "😴",
          title: "Posguardia · recuperación",
''', '''        kept.push(normalizeEvent({
          id: ids["rol:" + ymd + ":posguardia"],
          date: ymd,
          emoji: "😴",
          cat: "descanso",
          title: "Posguardia · recuperación",
''', 1)
d.rep('''    var list = getActs(storage);
    var kept = [];
    for (i = 0; i < list.length; i++) {
      var a = list[i];
      if (a && typeof a.sourceKey === "string" && a.sourceKey.indexOf(pfx) === 0 && a.date >= startDay) {
        continue;
      }
''', '''    var list = getActs(storage);
    var kept = [], ids = {};
    for (i = 0; i < list.length; i++) {
      var a = list[i];
      if (a && typeof a.sourceKey === "string" && a.sourceKey.indexOf(pfx) === 0 && a.date >= startDay) {
        ids[a.date + "|" + a.title] = a.id; // el mismo tema el mismo día conserva su marca de hecho
        continue;
      }
''', 1)
d.rep('''        sourceKey: pfx + (b.date || startDay) + ":" + i
      }, startDay);
      kept.push(ev);
''', '''        sourceKey: pfx + (b.date || startDay) + ":" + i
      }, startDay);
      var mismo = ev.date + "|" + ev.title;
      if (ids[mismo]) { ev.id = ids[mismo]; delete ids[mismo]; }
      kept.push(ev);
''', 1)

# 4) .ics: días elegidos, mensual, hasta, omitidos; el primer evento cae en un día de la regla.
d.rep('''      var ev = normalizeEvent(list[i]);
      lines.push("BEGIN:VEVENT");
      lines.push("UID:" + icsEscape((ev.sourceKey || ev.id) + "-" + ev.date + "@residentassist.app"));
      lines.push("DTSTAMP:" + stamp);
      if (ev.anytime || !ev.start) {
        lines.push("DTSTART;VALUE=DATE:" + ev.date.replace(/-/g, ""));
        lines.push("DTEND;VALUE=DATE:" + addDays(ev.date, 1).replace(/-/g, ""));
      } else {
        lines.push("DTSTART:" + fmtIcsDateTime(ev.date, ev.start));
        lines.push("DTEND:" + addMinutesIcs(ev.date, ev.start, ev.dur));
      }
      if (ev.repeat === "daily") lines.push("RRULE:FREQ=DAILY");
      else if (ev.repeat === "weekdays") lines.push("RRULE:FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR");
      else if (ev.repeat === "weekly") lines.push("RRULE:FREQ=WEEKLY");
''', '''      var ev = normalizeEvent(list[i]), diaEntero = ev.anytime || !ev.start, ini = ev.date, k;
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
''', 1)
d.rep('''  function downloadICS(events, filename, calName) {''', '''  /* Lo que se manda al calendario del teléfono desde `desde`: lo que se repite va como regla; lo que depende del rol o de las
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

  function downloadICS(events, filename, calName) {''', 1)

# 5) «+10 min» del aviso: solo la de hoy, y vuelve a avisar.
d.rep('''  /* ================= Banner in-app y Bucle de recordatorios ================= */
''', '''  /* «+10 min» del aviso: mueve solo la de ese día y vuelve a avisar a la nueva hora. Devuelve la hora nueva. */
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
''', 1)
d.rep('''        var acts = getActs();
        var cur = clockFromMinutes((minutesFromTime(item.act.start) || (new Date().getHours() * 60 + new Date().getMinutes())) + 10);
        var i;
        for (i = 0; i < acts.length; i++) {
          if (acts[i] && acts[i].id === item.act.id) { acts[i].start = cur; acts[i].remindMin = 0; }
        }
        saveActs(acts);
''', '''        posponer(item.act.id, todayYmd(), 10);
''', 1)

# 6) Textos y duración real de la guardia en la hoja rápida y en el panel de Rol de las apps.
d.rep('''      if (gs.status === "guardia") gTxt = "Hoy guardia · " + gs.rol.nombre + " (" + gs.rol.horario + ")";
      else if (gs.status === "posguardia") gTxt = "Hoy posguardia · recuperación";
      else gTxt = "Próx. guardia: " + gs.nextDate + " (" + (gs.daysUntil === 0 ? "hoy" : "en " + gs.daysUntil + " d") + ")";
''', '''      if (gs.status === "guardia") gTxt = "Hoy guardia · " + gs.rol.nombre + " (" + gs.rol.horario + ")";
      else if (gs.vacaciones) gTxt = "Vacaciones hasta el " + fechaCorta(gs.vacaciones.hasta);
      else if (gs.status === "posguardia") gTxt = "Hoy posguardia · recuperación";
      else if (gs.nextDate) gTxt = "Próx. guardia: " + fechaCorta(gs.nextDate) + " (" + (gs.daysUntil === 1 ? "mañana" : "en " + gs.daysUntil + " d") + ")";
      else gTxt = "Sin guardias próximas";
''', 1)
d.rep('''          if (guardiaState(d).status === "guardia") {
            evs.push({ date: d, start: rol.startTime, dur: 240, emoji: "🏥", title: "Guardia · " + rol.nombre, remindMin: 60, sourceLabel: "Rol de guardias" });
          }
''', '''          guardiasDe(d).forEach(function (g) {
            evs.push({ date: d, start: g.ent, dur: durGuardia(g), emoji: "🏥", title: tituloGuardia(g.nombre), remindMin: 60, sourceLabel: "Rol de guardias", sourceKey: "rolics:" + g.id });
          });
''', 1)

d.rep('''      var upcoming = getActs().filter(function (a) { return a && a.date >= today; });
''', '''      var upcoming = paraIcs(getActs(), today, 60);
''', 1)

# 7) Lo nuevo, a la vista de Ritmo y de las pruebas.
d.rep('''    readRol: readRol,
    guardiaState: guardiaState,
''', '''    readRol: readRol,
    rolModelo: rolModelo,
    guardiasDe: guardiasDe,
    vacacionDe: vacacionDe,
    tipoDia: tipoDia,
    durGuardia: durGuardia,
    tituloGuardia: tituloGuardia,
    fechaCorta: fechaCorta,
    guardiaState: guardiaState,
''', 1)
d.rep('''    occursOn: occursOn,
    dayActs: dayActs,
''', '''    occursOn: occursOn,
    ocurrencia: ocurrencia,
    actsDelDia: actsDelDia,
    dayActs: dayActs,
''', 1)
d.rep('''    buildICS: buildICS,
''', '''    paraIcs: paraIcs,
    buildICS: buildICS,
''', 1)
d.rep('''    checkDueReminders: checkDueReminders,
    startReminderLoop: startReminderLoop,
''', '''    checkDueReminders: checkDueReminders,
    posponer: posponer,
    startReminderLoop: startReminderLoop,
''', 1)
d.save()

t = Doc("pruebas/ra-ritmo.test.cjs")
t.rep('assert.strictEqual(RAR.version, "1.0.0");', 'assert.strictEqual(RAR.version, "1.0.1");', 1)
t.txt = t.txt.rstrip("\n") + r'''

/* ================= 1.0.1 · Rol completo, repeticiones nuevas y fallas corregidas ================= */
const TYO = (x) => JSON.stringify(Object.assign({ v: 1, guardias: [{ id: "g1", nombre: "Guardia A-D", nombreAuto: true, n: 4, inicio: "2026-12-22", ent: "07:00", sal: "07:00", color: "oro", icono: "joint" }], vacaciones: [], cambios: [], notas: [{ id: "n1", titulo: "Privada", fecha: "2026-12-22", texto: "x" }], ajustes: { primerDia: 1 } }, x));

test("10. lee el rol completo de TyO (formato real de tyo_rol_v60) sin escribirlo", () => {
  const { RAR, storage } = loadRitmo({ tyo_rol_v60: TYO() });
  const antes = storage.getItem("tyo_rol_v60");
  const rol = RAR.readRol(storage);
  assert.deepStrictEqual([rol.cada, rol.inicio, rol.nombre, rol.startTime, rol.source], [4, "2026-12-22", "Guardia A-D", "07:00", "tyo_rol_v60"]);
  assert.deepStrictEqual(["2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-26"].map((d) => RAR.guardiaState(d, storage).status), ["libre", "guardia", "posguardia", "libre", "guardia"]);
  assert.strictEqual(RAR.syncRolToRitmo(7, storage, "2026-12-22").ok, true);
  assert.strictEqual(storage.getItem("tyo_rol_v60"), antes);
});

test("11. vacaciones y cambios de un día (TyO): se quitan, se cubren y corrigen la próxima guardia", () => {
  const { RAR, storage } = loadRitmo({ tyo_rol_v60: TYO({
    vacaciones: [{ id: "v1", desde: "2026-12-30", hasta: "2027-01-05", nota: "Playa" }],
    cambios: [{ id: "c1", fecha: "2026-12-26", gid: "g1", tipo: "quitar" }, { id: "c2", fecha: "2026-12-27", gid: "g1", tipo: "agregar" }]
  }) });
  const st = (d) => RAR.guardiaState(d, storage);
  assert.strictEqual(st("2026-12-26").status, "libre", "la cambió");
  assert.strictEqual(st("2026-12-27").status, "guardia", "la cubre");
  assert.strictEqual(st("2026-12-28").status, "posguardia");
  assert.strictEqual(st("2026-12-30").status, "libre", "vacaciones");
  assert.strictEqual(st("2026-12-30").vacaciones.nota, "Playa");
  assert.strictEqual(st("2026-12-28").nextDate, "2027-01-07", "se salta las del 30 y del 3 por vacaciones");
  assert.strictEqual(st("2026-12-28").daysUntil, 10);
});

test("12. si hay dos roles manda ra_v1_rol, salvo que se elija TyO; Ritmo le suma vacaciones, cambios y otra guardia", () => {
  const { RAR, storage } = loadRitmo({ tyo_rol_v60: TYO(), ra_v1_rol: JSON.stringify({ cada: 3, inicio: "2026-12-23", nombre: "ABC", horario: "08:00 – 14:00" }) });
  assert.strictEqual(RAR.rolModelo(storage).fuente, "ra");
  assert.strictEqual(RAR.guardiaState("2026-12-23", storage).status, "guardia");
  assert.strictEqual(RAR.guardiaState("2026-12-24", storage).status, "posguardia", "como en 1.0.0: sin decir otra cosa, se sale al día siguiente");
  storage.setItem("ra_v1_ritmo_rol_fuente", JSON.stringify("tyo"));
  assert.strictEqual(RAR.rolModelo(storage).fuente, "tyo", "el recuerdo del rol se renueva al cambiar lo guardado");
  assert.strictEqual(RAR.guardiaState("2026-12-23", storage).status, "posguardia");
  storage.setItem("ra_v1_ritmo_rol_fuente", JSON.stringify("ra"));
  storage.setItem("ra_v1_ritmo_guardias", JSON.stringify({ v: 1, guardias: [{ id: "o1", nombre: "Domingos IMSS", n: 7, inicio: "2026-12-27", ent: "07:00", sal: "07:00" }], vacaciones: [], cambios: [{ id: "c", fecha: "2026-12-26", gid: "ra", tipo: "quitar" }] }));
  assert.strictEqual(RAR.guardiaState("2026-12-26", storage).status, "libre");
  const dom = RAR.guardiaState("2026-12-27", storage);
  assert.strictEqual(dom.status, "guardia");
  assert.strictEqual(dom.rol.nombre, "Domingos IMSS");
  assert.strictEqual(RAR.guardiaState("2026-12-28", storage).status, "posguardia");
});

test("13. un rol dañado no rompe nada", () => {
  for (const mal of ["{", "[]", "null", '"x"', JSON.stringify({ guardias: [{ n: 0, inicio: "2026-12-22" }, null, { n: 4, inicio: "2026-02-31" }], vacaciones: [{ desde: "2027-01-05", hasta: "2026-12-30" }], cambios: [{}] })]) {
    const { RAR, storage } = loadRitmo({ tyo_rol_v60: mal, ra_v1_ritmo_guardias: mal, ra_v1_rol: mal === "{" ? mal : "null" });
    const st = RAR.guardiaState("2026-12-22", storage);
    assert.deepStrictEqual([st.status, st.rol, st.nextDate, st.daysUntil], ["libre", null, "", null], mal);
    assert.strictEqual(RAR.readRol(storage), null);
  }
});

test("14. sin nada nuevo guardado, guardiaState da lo mismo que 1.0.0 (cada 2 a 30 días, dos meses)", () => {
  const viejo = (rol, day, dif) => { // copia de la regla de 1.0.0
    const delta = dif(rol.inicio, day), mod = ((delta % rol.cada) + rol.cada) % rol.cada;
    return [delta >= 0 && mod === 0 ? "guardia" : delta >= 0 && mod === 1 ? "posguardia" : "libre", delta <= 0 ? Math.abs(delta) : mod === 0 ? 0 : rol.cada - mod];
  };
  const horarios = [undefined, "07:00 – 07:00", "07:00 – 15:00", "19:00 a 07:00", "24 horas", ""];
  for (const cada of [2, 3, 4, 5, 7, 14, 30]) for (const horario of horarios) {
    const rol = { cada, inicio: "2026-12-10", nombre: "R", horario };
    const { RAR, storage } = loadRitmo({ ra_v1_rol: JSON.stringify(rol) });
    for (let i = 0; i < 62; i++) {
      const d = RAR.addDays("2026-12-01", i), n = RAR.guardiaState(d, storage), [status, faltan] = viejo(rol, d, RAR.diffDays);
      assert.deepStrictEqual([n.status, n.daysUntil, n.nextDate], [status, faltan, RAR.addDays(d, faltan)], cada + " · " + horario + " · " + d);
    }
  }
});

test("15. repeticiones nuevas: días elegidos, mensual (31 en meses cortos) y hasta una fecha", () => {
  const { RAR } = loadRitmo();
  const cae = (a, dias) => dias.filter((d) => RAR.occursOn(a, d));
  const lmv = { id: "a", date: "2026-12-01", repeat: "dias", dias: [1, 3, 5], hasta: "2026-12-11" };
  assert.deepStrictEqual(cae(lmv, ["2026-11-30", "2026-12-01", "2026-12-02", "2026-12-04", "2026-12-05", "2026-12-07", "2026-12-11", "2026-12-14"]), ["2026-12-02", "2026-12-04", "2026-12-07", "2026-12-11"]);
  const mes = { id: "b", date: "2026-12-31", repeat: "mensual" };
  assert.deepStrictEqual(cae(mes, ["2026-12-31", "2027-01-31", "2027-02-27", "2027-02-28", "2027-03-31", "2027-04-30", "2027-05-30"]), ["2026-12-31", "2027-01-31", "2027-02-28", "2027-03-31", "2027-04-30"]);
});

test("16. actividades que siguen al rol: solo guardia, posguardia o libres; lo de hospital descansa en vacaciones", () => {
  const { RAR, storage } = loadRitmo({ ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2026-12-22", nombre: "R", horario: "07:00 - 07:00" }),
    ra_v1_ritmo_guardias: JSON.stringify({ vacaciones: [{ desde: "2026-12-29", hasta: "2026-12-31" }] }) });
  const semana = Array.from({ length: 10 }, (_, i) => RAR.addDays("2026-12-22", i));
  const cae = (x) => semana.filter((d) => RAR.occursOn(Object.assign({ id: "a", date: "2026-12-01", repeat: "daily" }, x), d, storage)).map((d) => d.slice(8)).join(",");
  assert.strictEqual(cae({ solo: ["guardia"] }), "22,26");
  assert.strictEqual(cae({ solo: ["posguardia"] }), "23,27");
  assert.strictEqual(cae({ solo: ["libre"] }), "24,25,28,29,30,31");
  assert.strictEqual(cae({ solo: ["libre", "posguardia"] }), "23,24,25,27,28,29,30,31");
  assert.strictEqual(cae({ cat: "hospital" }), "22,23,24,25,26,27,28");
  assert.ok(RAR.occursOn({ id: "u", date: "2026-12-30", repeat: "none", cat: "hospital", solo: ["guardia"] }, "2026-12-30", storage), "lo de un solo día siempre aparece");
});

test("17. la hora movida un solo día no cambia la actividad guardada", () => {
  const { RAR, storage } = loadRitmo();
  RAR.saveActs([{ id: "gym", date: "2026-12-01", repeat: "daily", start: "18:30", dur: 60, title: "Gym", mov: { "2026-12-22": "20:15" } }, { id: "agua", date: "2026-12-01", repeat: "daily", anytime: true, start: "", dur: 5, title: "Agua", mov: { "2026-12-22": "07:00" } }], storage);
  assert.deepStrictEqual([...RAR.dayActs("2026-12-22", storage)].map((a) => a.id + a.start + a.anytime), ["agua07:00false", "gym20:15false"]);
  assert.deepStrictEqual([...RAR.dayActs("2026-12-23", storage)].map((a) => a.id + a.start), ["gym18:30", "agua"]);
  assert.strictEqual(RAR.getActs(storage)[0].start, "18:30");
});

test("18. volver a sincronizar conserva lo marcado como hecho (rol y plan de estudio)", () => {
  const { RAR, storage } = loadRitmo({ ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2026-12-22", nombre: "R", horario: "07:00 - 07:00" }) });
  const plan = [{ date: "2026-12-22", start: "20:00", dur: 45, title: "Sepsis" }, { date: "2026-12-23", start: "20:00", dur: 45, title: "Choque" }];
  RAR.syncRolToRitmo(7, storage, "2026-12-22");
  RAR.syncStudyPlanToRitmo("study", plan, {}, storage, "2026-12-22");
  RAR.dayActs("2026-12-22", storage).forEach((a) => RAR.toggleDone(a.id, "2026-12-22", storage));
  RAR.syncRolToRitmo(7, storage, "2026-12-22");
  RAR.syncStudyPlanToRitmo("study", plan.concat({ date: "2026-12-22", start: "21:00", dur: 15, title: "Otro tema" }), {}, storage, "2026-12-22");
  const hoy = [...RAR.dayActs("2026-12-22", storage)].map((a) => [a.title, RAR.isDone(a, "2026-12-22", storage)]);
  assert.deepStrictEqual(hoy, [["Guardia · R", true], ["Sepsis", true], ["Otro tema", false]]);
  assert.strictEqual(RAR.getActs(storage).find((a) => a.title === "Guardia · R").dur, 1440, "la guardia dura lo que dura (24 h), no 4 h");
});

test("19. «+10 min»: solo mueve la de hoy y vuelve a avisar", () => {
  const { RAR, storage } = loadRitmo();
  RAR.saveActs([{ id: "diaria", date: "2026-12-01", repeat: "daily", start: "20:00", dur: 30, title: "Estudiar", remindMin: 15 }], storage);
  const a = (h, m) => new Date(2026, 11, 22, h, m, 0);
  assert.strictEqual(RAR.checkDueReminders(a(20, 0), storage).length, 1);
  assert.strictEqual(RAR.posponer("diaria", "2026-12-22", 10, storage, a(20, 1)), "20:11");
  assert.strictEqual(RAR.checkDueReminders(a(20, 5), storage).length, 0);
  assert.strictEqual(RAR.checkDueReminders(a(20, 11), storage)[0].kind, "start");
  assert.strictEqual(RAR.dayActs("2026-12-23", storage)[0].start, "20:00", "mañana sigue a su hora");
  assert.strictEqual(RAR.posponer("no-existe", "2026-12-22", 10, storage), "");
});

test("20. .ics: días elegidos, mensual, hasta, omitidos, y día por día lo que depende del rol", () => {
  const { RAR, storage } = loadRitmo({ ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2026-12-22", nombre: "R", horario: "07:00 - 07:00" }) });
  const base = { title: "X", start: "18:30", dur: 60 };
  const ics = RAR.buildICS([
    Object.assign({}, base, { id: "d", date: "2026-12-22", repeat: "dias", dias: [1, 3], hasta: "2027-01-31", skipped: ["2026-12-28"] }),
    Object.assign({}, base, { id: "m", date: "2026-12-30", repeat: "mensual" }),
    Object.assign({}, base, { id: "s", date: "2026-12-26", repeat: "weekdays" }),
    { id: "t", title: "Agua", anytime: true, date: "2026-12-22", repeat: "daily", hasta: "2026-12-31" }
  ]);
  assert.match(ics, /DTSTART:20261223T183000\r\nDTEND:20261223T193000\r\nRRULE:FREQ=WEEKLY;BYDAY=MO,WE;UNTIL=20270131T235959\r\nEXDATE:20261228T183000/, "empieza el miércoles 23, no el martes 22");
  assert.match(ics, /RRULE:FREQ=MONTHLY;BYMONTHDAY=28,29,30;BYSETPOS=-1/);
  assert.match(ics, /UID:s-2026-12-26@residentassist\.app[\s\S]*?DTSTART:20261228T183000/, "entre semana no empieza en sábado");
  assert.match(ics, /DTSTART;VALUE=DATE:20261222\r\nDTEND;VALUE=DATE:20261223\r\nRRULE:FREQ=DAILY;UNTIL=20261231\r\n/);
  const lista = RAR.paraIcs([
    { id: "g", date: "2026-12-01", repeat: "daily", solo: ["guardia"], start: "06:00", dur: 30, title: "Mochila" },
    { id: "f", date: "2026-12-01", repeat: "daily", start: "22:00", dur: 30, title: "Dormir" },
    { id: "v", date: "2026-12-01", repeat: "none", start: "09:00", dur: 30, title: "Ya pasó" },
    { id: "z", date: "2026-11-01", repeat: "daily", hasta: "2026-12-10", start: "09:00", dur: 30, title: "Terminó" }
  ], "2026-12-22", 9, storage);
  assert.deepStrictEqual([...lista].map((a) => a.title + a.date.slice(5) + a.repeat), ["Mochila12-22none", "Mochila12-26none", "Mochila12-30none", "Dormir12-01daily"]);
});

test("21. guardia de 32 h (7:00 a 15:00 del día siguiente), turno de 8 h y dos guardias el mismo día", () => {
  const rol = { cada: 4, inicio: "2026-12-22", nombre: "R", horario: "07:00 - 15:00" };
  const con = (x, mas) => loadRitmo(Object.assign({ ra_v1_rol: JSON.stringify(Object.assign({}, rol, x)) }, mas));
  const larga = con({ turno: "G" }), corta = con({ turno: "G", ritmo_turno: "07:00 - 15:00 +0" }), otro = con({ ritmo_turno: "07:00 - 15:00 +0", horario: "08:00 - 20:00" }); // «turno» es la etiqueta de Psiq
  assert.deepStrictEqual([larga, corta, otro].map(({ RAR, storage }) => [RAR.durGuardia(RAR.guardiasDe("2026-12-22", storage)[0]) / 60, RAR.tipoDia("2026-12-23", storage)]),
    [[32, "posguardia"], [8, "libre"], [36, "posguardia"]], "si otra app cambia el horario, lo dicho para el anterior ya no cuenta");
  const { RAR, storage } = con({}, { ra_v1_ritmo_guardias: JSON.stringify({ guardias: [{ id: "o1", nombre: "Clínica", n: 4, inicio: "2026-12-22", ent: "16:00", sal: "20:00" }] }) });
  RAR.syncRolToRitmo(7, storage, "2026-12-22");
  const hoy = [...RAR.dayActs("2026-12-22", storage)];
  assert.deepStrictEqual(hoy.map((a) => [a.title, a.start, a.dur, a.sourceKey]), [["Guardia · R", "07:00", 1920, "rol:2026-12-22:guardia"], ["Guardia · Clínica", "16:00", 240, "rol:2026-12-22:guardia:o1"]]);
  RAR.toggleDone(hoy[1].id, "2026-12-22", storage);
  RAR.syncRolToRitmo(7, storage, "2026-12-22");
  assert.ok(RAR.isDone([...RAR.dayActs("2026-12-22", storage)][1], "2026-12-22", storage));
});

test("22. al cambiar de rotación, las guardias pasadas se conservan y no cuentan como rol vigente", () => {
  const { RAR, storage } = loadRitmo({ ra_v1_ritmo_guardias: JSON.stringify({ guardias: [{ id: "h1", nombre: "Rotación anterior", n: 3, inicio: "2020-01-01", ent: "07:00", sal: "07:00", hasta: "2020-01-31" }] }) });
  assert.strictEqual(RAR.readRol(storage), null);
  assert.deepStrictEqual(["2020-01-04", "2020-01-05", "2020-01-31", "2020-02-03"].map((d) => RAR.guardiaState(d, storage).status), ["guardia", "posguardia", "guardia", "libre"]);
  storage.setItem("ra_v1_rol", JSON.stringify({ cada: 4, inicio: "2020-02-02", nombre: "Nueva" }));
  assert.strictEqual(RAR.readRol(storage).nombre, "Nueva");
  assert.deepStrictEqual(["2020-01-31", "2020-02-01", "2020-02-02", "2020-02-03"].map((d) => RAR.guardiaState(d, storage).status), ["guardia", "posguardia", "guardia", "posguardia"]);
});

test("23. «x-»: el núcleo nuevo lo lee normal; uno viejo no lo enseña en vez de avisar de más", () => {
  const { RAR, storage } = loadRitmo({ ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2026-12-22", nombre: "R" }) });
  const a = { id: "m", date: "2026-12-01", repeat: "x-daily", solo: ["guardia"], start: "06:00", dur: 15, title: "Mochila" };
  assert.deepStrictEqual(["2026-12-22", "2026-12-23", "2026-12-26"].map((d) => RAR.occursOn(a, d, storage)), [true, false, true]);
  assert.match(RAR.buildICS([Object.assign({}, a, { solo: [] })]), /RRULE:FREQ=DAILY/);
  const viejo = (x, ymd) => (!x.repeat || x.repeat === "none" ? x.date === ymd : ymd >= x.date && x.repeat === "daily"); // regla de 1.0.0
  assert.strictEqual(viejo(a, "2026-12-23"), false);
});
''' + "\n"
t.save()
