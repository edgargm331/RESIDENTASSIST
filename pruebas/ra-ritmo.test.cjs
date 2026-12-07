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
  assert.strictEqual(RAR.version, "1.0.0");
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
