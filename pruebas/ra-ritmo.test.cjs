// Pruebas unitarias de core/ra-ritmo-1.0.js (ES5 estricto, rol compartido, planes, .ics y recordatorios)
// Correr: node --test pruebas/ra-ritmo.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const FILE = path.resolve(__dirname, "..", "core", "ra-ritmo-1.0.js");
const SRC = fs.readFileSync(FILE, "utf8");

function memStorage(initial) {
  const data = Object.assign({}, initial || {});
  return {
    get length() { return Object.keys(data).length; },
    key(i) { return Object.keys(data)[i] || null; },
    getItem(k) { return Object.prototype.hasOwnProperty.call(data, k) ? data[k] : null; },
    setItem(k, v) { data[k] = String(v); },
    removeItem(k) { delete data[k]; },
    _dump() { return Object.assign({}, data); }
  };
}

function loadRitmo(initialStorage) {
  const storage = memStorage(initialStorage);
  const ctx = { window: null, localStorage: storage, console, Math, Date, JSON, Promise, setInterval: () => 0, clearInterval: () => {} };
  ctx.window = ctx;
  ctx.globalThis = ctx;
  vm.createContext(ctx);
  vm.runInContext(SRC, ctx);
  return { RAR: ctx.RARitmo, storage };
}

test("01. sintaxis ES5 pura y cero URLs o dominios externos", () => {
  const withoutStrings = SRC
    .replace(/\/\*[\s\S]*?\*\/|\/\/.*$/gm, "")
    .replace(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g, '""');
  assert.doesNotMatch(withoutStrings, /=>/, "sin arrow functions");
  assert.doesNotMatch(withoutStrings, /\b(let|const|class)\b/, "sin let/const/class");
  assert.doesNotMatch(withoutStrings, /`/, "sin template literals");
  assert.doesNotMatch(SRC, /fonts\.googleapis|cdn|unpkg|jsdelivr/i, "sin CDN");
});

test("02. cargar el módulo no escribe nada en localStorage", () => {
  const { RAR, storage } = loadRitmo({ ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2026-12-01" }) });
  assert.strictEqual(RAR.version, "1.0.1");
  assert.deepStrictEqual(Object.keys(storage._dump()), ["ra_v1_rol"]);
});

test("03. readRol y guardiaState calculan guardia, posguardia y próxima guardia", () => {
  const { RAR, storage } = loadRitmo({
    ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2026-12-02", nombre: "Guardia A", horario: "07:30 - 07:30" })
  });
  const rol = RAR.readRol(storage);
  assert.strictEqual(rol.cada, 4);
  assert.strictEqual(rol.startTime, "07:30");
  assert.strictEqual(RAR.guardiaState("2026-12-06", storage).status, "guardia");
  assert.strictEqual(RAR.guardiaState("2026-12-07", storage).status, "posguardia");
  const libre = RAR.guardiaState("2026-12-08", storage);
  assert.strictEqual(libre.status, "libre");
  assert.strictEqual(libre.daysUntil, 2);
  assert.strictEqual(libre.nextDate, "2026-12-10");
});

test("04. syncRolToRitmo es idempotente y respeta actividades manuales", () => {
  const { RAR, storage } = loadRitmo({
    ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2026-12-06", nombre: "ABCD" })
  });
  RAR.addEvent({ date: "2026-12-06", start: "18:00", dur: 30, title: "Manual propia" }, storage);
  const r1 = RAR.syncRolToRitmo(12, storage, "2026-12-06");
  const count1 = RAR.getActs(storage).length;
  const r2 = RAR.syncRolToRitmo(12, storage, "2026-12-06");
  const count2 = RAR.getActs(storage).length;
  assert.strictEqual(r1.ok, true);
  assert.strictEqual(r2.ok, true);
  assert.strictEqual(count1, count2);
  assert.ok(RAR.getActs(storage).some((a) => a.title === "Manual propia"));
  assert.ok(RAR.dayActs("2026-12-06", storage).some((a) => /Guardia/.test(a.title)));
});

test("05. syncStudyPlanToRitmo reemplaza solo su app de estudio de forma idempotente", () => {
  const { RAR, storage } = loadRitmo();
  RAR.syncStudyPlanToRitmo("study", [{ date: "2026-12-06", start: "20:00", dur: 45, title: "Fractura de cadera" }], { label: "Resident Study" }, storage, "2026-12-06");
  RAR.syncStudyPlanToRitmo("enarm", [{ date: "2026-12-06", start: "21:00", dur: 60, title: "Casos MI" }], { label: "ENARM Assist" }, storage, "2026-12-06");
  RAR.syncStudyPlanToRitmo("study", [{ date: "2026-12-06", start: "19:30", dur: 45, title: "Radio distal" }], { label: "Resident Study" }, storage, "2026-12-06");
  const acts = RAR.getActs(storage);
  assert.strictEqual(acts.length, 2);
  assert.ok(acts.some((a) => a.title === "Radio distal" && a.sourceApp === "study"));
  assert.ok(acts.some((a) => a.title === "Casos MI" && a.sourceApp === "enarm"));
  assert.strictEqual(RAR.getStudyMeta(storage).study.count, 1);
});

test("06. buildICS genera calendario RFC 5545 válido con VALARM", () => {
  const { RAR } = loadRitmo();
  const ics = RAR.buildICS([
    { date: "2026-12-06", start: "20:00", dur: 45, emoji: "📚", title: "Repaso Cadera", remindMin: 15, sourceLabel: "Resident Study", steps: ["Tarjetas", "Caso"] },
    { date: "2026-12-07", anytime: true, title: "Posguardia", dur: 60, remindMin: 0 }
  ], "Mi Plan");
  assert.match(ics, /^BEGIN:VCALENDAR\r\n/);
  assert.match(ics, /DTSTART:20261206T200000\r\nDTEND:20261206T204500/);
  assert.match(ics, /BEGIN:VALARM\r\nACTION:DISPLAY\r\nDESCRIPTION:Repaso Cadera\r\nTRIGGER:-PT15M\r\nEND:VALARM/);
  assert.match(ics, /DTSTART;VALUE=DATE:20261207\r\nDTEND;VALUE=DATE:20261208/);
  assert.match(ics, /END:VCALENDAR\r\n$/);
});

test("07. checkDueReminders dispara aviso anticipado y de inicio sin duplicar", () => {
  const { RAR, storage } = loadRitmo();
  RAR.addEvent({ date: "2026-12-06", start: "20:00", dur: 45, title: "Bloque Estudio", remindMin: 15 }, storage);
  const early = RAR.checkDueReminders(new Date(2026, 11, 6, 19, 30, 0), storage);
  assert.strictEqual(early.length, 0);
  const pre1 = RAR.checkDueReminders(new Date(2026, 11, 6, 19, 46, 0), storage);
  const pre2 = RAR.checkDueReminders(new Date(2026, 11, 6, 19, 50, 0), storage);
  assert.strictEqual(pre1.length, 1);
  assert.strictEqual(pre1[0].kind, "pre");
  assert.strictEqual(pre2.length, 0);
  const start1 = RAR.checkDueReminders(new Date(2026, 11, 6, 20, 0, 0), storage);
  assert.strictEqual(start1.length, 1);
  assert.strictEqual(start1[0].kind, "start");
});

test("08. Todas las claves escritas respetan el prefijo ra_v1_ritmo_", () => {
  const { RAR, storage } = loadRitmo({ ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2026-12-06" }) });
  RAR.syncRolToRitmo(7, storage, "2026-12-06");
  RAR.syncStudyPlanToRitmo("study", [{ date: "2026-12-06", start: "20:00", dur: 30, title: "Tema 1" }], {}, storage, "2026-12-06");
  RAR.checkDueReminders(new Date(2026, 11, 6, 19, 45, 0), storage);
  const nonShared = Object.keys(storage._dump()).filter((k) => k !== "ra_v1_rol");
  assert.ok(nonShared.length >= 2);
  assert.ok(nonShared.every((k) => k.startsWith("ra_v1_ritmo_")), "claves: " + nonShared.join(", "));
});

test("09. APP_CATALOG incluye MIR Assist (../mir/) y sincroniza su plan", () => {
  const { RAR, storage } = loadRitmo();
  const mir = RAR.APP_CATALOG.find((a) => a.id === "mir");
  assert.ok(mir && mir.href === "../mir/" && /MIR Assist/.test(mir.label));
  RAR.syncStudyPlanToRitmo("mir", [{ date: "2026-12-07", start: "20:00", dur: 45, title: "Mir Cardiología" }], { label: "MIR Assist" }, storage, "2026-12-07");
  assert.ok(RAR.getActs(storage).some((a) => a.sourceApp === "mir" && a.title === "Mir Cardiología"));
});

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

