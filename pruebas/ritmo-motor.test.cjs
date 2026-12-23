// Pruebas de apps/ritmo/motor.js (Ritmo v2.0): captura rápida en español, huecos, empalmes, acomodo, semana, hábitos y enfoque.
// Correr: node --test pruebas/ritmo-motor.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const FILE = path.resolve(__dirname, "..", "apps", "ritmo", "motor.js");
const M = require(FILE);

// Martes 22 de diciembre de 2026, 10:00
const HOY = "2026-12-22", CTX = { hoy: HOY, ahora: 600 };
const p = (t, ctx) => M.parseRapido(t, ctx || CTX);

test("captura: lo que se dicta o se escribe queda en título, fecha, hora y duración", () => {
  const casos = [
    // texto, título, fecha, hora, duración
    ["Estudiar sepsis mañana 8pm 45 min", "Estudiar sepsis", "2026-12-23", "20:00", 45],
    ["Estudiar sepsis mañana a las 8 de la noche por 45 minutos", "Estudiar sepsis", "2026-12-23", "20:00", 45],
    ["gym hoy 18:30 1h", "Gym", HOY, "18:30", 60],
    ["Repasar vía aérea hoy a las 9 y media de la noche media hora", "Repasar vía aérea", HOY, "21:30", 30],
    ["Junta con el jefe el viernes de 8 a 10", "Junta con el jefe", "2026-12-25", "08:00", 120],
    ["Curso ATLS pasado mañana de 9 a 1", "Curso ATLS", "2026-12-24", "09:00", 240],
    ["Quirófano 7:00-15:00 el lunes", "Quirófano", "2026-12-28", "07:00", 480],
    ["Correr mañana en la mañana", "Correr", "2026-12-23", "08:00", 0],
    ["Correr mañana a las 6 30 min", "Correr", "2026-12-23", "06:00", 30],
    ["Pagar la luz el 28", "Pagar la luz", "2026-12-28", "", 0],
    ["Cita con el dentista 15 de enero 4 pm", "Cita con el dentista", "2027-01-15", "16:00", 0],
    ["Entregar tesis 05/01 a mediodía", "Entregar tesis", "2027-01-05", "12:00", 0],
    ["Cena viernes 25 a las 9 pm", "Cena", "2026-12-25", "21:00", 0],
    ["Llamar al banco en 3 días", "Llamar al banco", "2026-12-25", "", 0],
    ["Simulacro ENARM el próximo sábado 9:00 5 horas", "Simulacro ENARM", "2026-12-26", "09:00", 300],
    ["Leer artículo esta noche hora y media", "Leer artículo", HOY, "20:00", 90],
    ["Siesta 1 h 30 a las 3", "Siesta", "", "15:00", 90],
    ["Sesión clínica a las 7:15 am", "Sesión clínica", "", "07:15", 0],
    ["Turno de 22:00 a 6:00", "Turno", "", "22:00", 480],
    ["Cenar 20 h", "Cenar", "", "20:00", 0],
    ["Comprar 2 pares de guantes", "Comprar 2 pares de guantes", "", "", 0],
    ["30 preguntas de cardio 40'", "30 preguntas de cardio", "", "", 40],
    ["Entrega de guardia", "Entrega de guardia", "", "", 0],
    ["Preparar mochila de guardia", "Preparar mochila de guardia", "", "", 0],
    ["Comer con mamá", "Comer con mamá", "", "", 0],
    ["Ver la presentación de mañana", "Ver la presentación", "2026-12-23", "", 0],
    ["Rutina de mañana 6:30 30 min", "Rutina de mañana", "", "06:30", 30],
    ["", "", "", "", 0],
    // más frases como las dicta un residente
    ["Ver pacientes de hospitalización a las siete de la mañana", "Ver pacientes de hospitalización", "", "07:00", 0],
    ["Dormir 8 horas a las 10 de la noche", "Dormir", "", "22:00", 480],
    ["Recoger uniforme el jueves a las 5 y cuarto", "Recoger uniforme", "2026-12-24", "17:15", 0],
    ["Terminar capítulo 3 de Rockwood hoy a las 7 p. m. por 2 horas", "Terminar capítulo 3 de Rockwood", HOY, "19:00", 120],
    ["Cirugía de cadera miércoles 23 a las 11", "Cirugía de cadera", "2026-12-23", "11:00", 0],
    ["Comida con la familia este domingo de 2 a 5", "Comida con la familia", "2026-12-27", "14:00", 180],
    ["Examen de la maestría 14/01/27 10:30 hrs", "Examen de la maestría", "2027-01-14", "10:30", 0],
    ["Pedir laboratorios mañana temprano", "Pedir laboratorios temprano", "2026-12-23", "", 0],
    ["Curso de ultrasonido en dos semanas", "Curso de ultrasonido", "2027-01-05", "", 0],
    ["Revisar 3 artículos de choque séptico", "Revisar 3 artículos de choque séptico", "", "", 0],
    ["Plática sobre tiempo quirúrgico 1.5 h", "Plática sobre tiempo quirúrgico", "", "", 90],
    ["Clase de R1 a R4", "Clase de R1 a R4", "", "", 0],
    ["Caso de la cama 12", "Caso de la cama 12", "", "", 0]
  ];
  for (const [t, titulo, fecha, start, dur] of casos) {
    const r = p(t);
    assert.deepEqual([r.titulo, r.fecha, r.start, r.dur], [titulo, fecha, start, dur], `«${t}»`);
  }
});

test("captura: repeticiones, tipo de día del rol y aviso", () => {
  const casos = [
    ["Gym lunes, miércoles y viernes 18:30", "Gym", "dias", [1, 3, 5], [], "2026-12-23"],
    ["Gym L, M y V 7 pm", "Gym", "dias", [1, 2, 5], [], HOY],
    ["Gym L-V 6 am", "Gym", "weekdays", [], [], HOY],
    ["Tomar vitaminas todos los días 8:00", "Tomar vitaminas", "daily", [], [], HOY],
    ["Leer cada noche 20 min", "Leer", "daily", [], [], HOY],
    ["Yoga los sábados 9 am", "Yoga", "weekly", [6], [], "2026-12-26"],
    ["Visitar a mis papás cada domingo", "Visitar a mis papás", "weekly", [0], [], "2026-12-27"],
    ["Pase de visita entre semana 7:00 2 h", "Pase de visita", "weekdays", [], [], HOY],
    ["Lavar ropa fines de semana", "Lavar ropa", "dias", [0, 6], [], "2026-12-26"],
    ["Pagar tarjeta cada mes", "Pagar tarjeta", "mensual", [], [], HOY],
    ["Preparar mochila en mis guardias 6 am", "Preparar mochila", "daily", [], ["guardia"], HOY],
    ["Siesta en posguardia 10:00 3 h", "Siesta", "daily", [], ["posguardia"], HOY],
    ["Correr días libres 7 am", "Correr", "daily", [], ["libre"], HOY],
    ["Gym lunes y jueves cuando no tenga guardia", "Gym", "dias", [1, 4], ["libre"], "2026-12-24"]
  ];
  for (const [t, titulo, repeat, dias, solo, fecha] of casos) {
    const r = p(t);
    assert.deepEqual([r.titulo, r.repeat, [...r.dias], [...r.solo], r.fecha], [titulo, repeat, dias, solo, fecha], `«${t}»`);
  }
  const a = p("Consulta mañana 4 pm avísame 30 min antes");
  assert.deepEqual([a.titulo, a.start, a.dur, a.remindMin], ["Consulta", "16:00", 0, 30]);
  assert.equal(p("Junta 10:00 1 hora antes").remindMin, 60);
});

test("captura: «a las 9» se entiende según la hora en que se dice", () => {
  assert.equal(p("Cenar a las 9", { hoy: HOY, ahora: 20 * 60 }).start, "21:00");
  assert.equal(p("Desayunar mañana a las 9", { hoy: HOY, ahora: 20 * 60 }).start, "09:00");
  assert.equal(p("Junta a las 9", { hoy: HOY, ahora: 7 * 60 }).start, "09:00");
  assert.equal(p("Junta a las 09:00", { hoy: HOY, ahora: 20 * 60 }).start, "09:00");
  assert.equal(p("Comer a las 2").start, "14:00");
  assert.equal(p("Cenar a las 12 de la noche").start, "00:00");
});

test("captura: fechas al cambiar de mes y de año", () => {
  const fin = { hoy: "2026-12-31", ahora: 600 };
  assert.equal(p("X mañana", fin).fecha, "2027-01-01");
  assert.equal(p("X el 2", fin).fecha, "2027-01-02");
  assert.equal(p("X 24 de diciembre", fin).fecha, "2027-12-24");
  assert.equal(p("X 31 de febrero", fin).fecha, "", "una fecha que no existe no se inventa");
  assert.equal(p("X 24/12/2026", { hoy: "2026-12-01" }).fecha, "2026-12-24");
});

test("categoría y emoji: del nombre, del origen o del emoji de versiones anteriores", () => {
  assert.deepEqual(["Pase de visita", "Estudiar cardio", "Gym", "Dormir", "Desayunar", "Pagar la luz", "Ver a Ana"].map((t) => p(t).cat), ["hospital", "estudio", "ejercicio", "descanso", "comida", "pendiente", ""]);
  assert.equal(p("Correr 5 km").emoji, "🏃");
  assert.equal(M.catDe({ title: "Algo", emoji: "📚" }), "estudio");
  assert.equal(M.catDe({ title: "Fractura de cadera", sourceApp: "study" }), "estudio");
  assert.equal(M.catDe({ title: "Guardia · R", sourceKey: "rol:2026-12-22:guardia" }), "hospital");
  assert.equal(M.catDe({ title: "Posguardia", sourceKey: "rol:2026-12-23:posguardia" }), "descanso");
  assert.equal(M.catDe({ title: "Gym", cat: "personal" }), "personal", "manda la que eligió el médico");
  assert.equal(M.catDe(null), "personal");
});

const act = (id, start, dur, x) => Object.assign({ id, title: id, start, dur, anytime: !start }, x);

test("huecos y empalmes", () => {
  assert.deepEqual(M.huecos([[480, 540], [530, 600], [900, 960]], 420, 1320, 30), [[420, 480], [600, 900], [960, 1320]]);
  assert.deepEqual(M.huecos([], 600, 620, 30), []);
  assert.deepEqual(M.huecos([[300, 700]], 420, 600, 15), []);
  const e = M.empalmes([act("a", "08:00", 120), act("b", "09:00", 30), act("c", "10:00", 30), act("d", "", 30), act("g", "07:00", 1440, { sourceKey: "rol:x:guardia" })]);
  assert.deepEqual(e, { a: "b", b: "a" }, "10:00 empieza justo al terminar: no se empalma; la guardia es el fondo del día");
});

test("el día se reparte en ahora, se te pasó, sigue, sin hora y hechas", () => {
  const acts = [act("visita", "07:00", 120), act("estudio", "10:30", 60), act("gym", "18:30", 60), act("agua", "", 5), act("junta", "09:00", 30), act("lab", "11:00", 30)];
  const g = M.clasificar(acts, { hecha: (a) => a.id === "visita", ahora: 645, esHoy: true });
  assert.equal(g.ahora.id, "estudio");
  assert.deepEqual([g.vencidas, g.siguientes, g.sinHora, g.hechas].map((l) => l.map((a) => a.id)), [["junta"], ["lab", "gym"], ["agua"], ["visita"]]);
  const sin = M.clasificar(acts, { hecha: () => false, ahora: 600, esHoy: true });
  assert.equal(sin.ahora, null);
  assert.equal(sin.siguiente.id, "estudio");
  assert.deepEqual(sin.siguientes.map((a) => a.id), ["lab", "gym"]);
  const guardia = M.clasificar([act("g", "07:00", 1440, { sourceKey: "rol:x:guardia" }), act("comer", "10:00", 60)], { hecha: () => false, ahora: 610, esHoy: true });
  assert.equal(guardia.ahora.id, "comer", "lo que haces ahora gana a la guardia de fondo");
  const otro = M.clasificar(acts, { hecha: () => false, ahora: 1400, esHoy: false });
  assert.equal(otro.vencidas.length, 0, "otro día no «se te pasó»");
});

test("acomodar: llena ratos libres en orden, sin mover lo que ya tiene hora", () => {
  const r = M.acomodar({ pendientes: [{ id: "a", dur: 60 }, { id: "b", dur: 45 }, { id: "c", dur: 180 }], ocupados: [[1110, 1170]], desde: 1003, hasta: 1320 });
  assert.deepEqual(r, { plan: [{ id: "a", start: "16:45" }, { id: "b", start: "19:30" }], fuera: ["c"] });
  const lleno = M.acomodar({ pendientes: [{ id: "a", dur: 30 }], ocupados: [[600, 1320]], desde: 610, hasta: 1320 });
  assert.deepEqual(lleno, { plan: [], fuera: ["a"] });
  // Se duerme a la 1:00: a las 23:00 cabe uno; el otro empezaría a las 00:05, que ya es mañana
  assert.deepEqual(M.acomodar({ pendientes: [{ id: "a", dur: 60 }, { id: "b", dur: 30 }], ocupados: [], desde: 1380, hasta: 1500 }), { plan: [{ id: "a", start: "23:00" }], fuera: ["b"] });
});

test("semana: la guardia cruza la medianoche y no se cuenta doble con el pase de visita", () => {
  const g = { ent: 420, dur: 1440 };
  assert.deepEqual(M.tramosGuardia([g], []), [[420, 1440]]);
  assert.deepEqual(M.tramosGuardia([], [g]), [[0, 420]]);
  assert.deepEqual(M.tramosGuardia([], [{ ent: 420, dur: 480 }]), []);
  const acts = [act("Pase de visita", "07:30", 120), act("Estudiar", "20:00", 60), act("Leer", "20:30", 60), act("Tomar agua", "", 10), act("Guardia", "07:00", 1440, { sourceKey: "rol:x:guardia" })];
  assert.deepEqual(M.minutosPorCategoria(acts, [[420, 1440]]), { hospital: 1020, estudio: 90, comida: 10 });
  assert.deepEqual(M.minutosPorCategoria(acts, []), { hospital: 120, estudio: 90, comida: 10 });
});

test("hábitos: la racha cuenta las veces que tocaba; hoy sin marcar no la rompe", () => {
  const gym = { id: "gym", title: "Gym", repeat: "dias", dias: [1, 3, 5], date: "2026-12-01" };
  const toca = (a, d) => a.dias.includes(M.dow(d));
  const hechas = new Set(["2026-12-21", "2026-12-18", "2026-12-16", "2026-12-11"]);
  const [h] = M.habitos([gym, { id: "x", repeat: "none", date: HOY }, { id: "nuevo", repeat: "dias", dias: [1], date: "2026-12-30" }], { toca, hecha: (a, d) => hechas.has(d), hoy: HOY });
  assert.deepEqual([h.racha, h.hechas, h.total, h.pct], [3, 4, 9, 44]);
  assert.equal(h.ultimas[h.ultimas.length - 1].ymd, "2026-12-21");
  const [m] = M.habitos([gym], { toca, hecha: (a, d) => hechas.has(d), hoy: "2026-12-23" });
  assert.deepEqual([m.racha, m.total], [3, 9], "miércoles 23 sin marcar todavía no cuenta en contra");
});

test("12 semanas y días seguidos: guardia, posguardia y días sin nada no rompen la racha", () => {
  const datos = { "2026-12-22": [4, 0], "2026-12-21": [4, 4], "2026-12-20": [0, 0], "2026-12-19": [5, 1, "posguardia"], "2026-12-18": [5, 0, "guardia"], "2026-12-17": [5, 3], "2026-12-16": [4, 1] };
  const dia = (d) => { const x = datos[d] || [0, 0]; return { total: x[0], hechas: x[1], tipo: x[2] || "libre" }; };
  assert.equal(M.diasSeguidos(dia, HOY), 2);
  const c = M.calor(dia, HOY);
  assert.equal(c.length, 12);
  assert.ok(c.every((s) => s.length === 7 && M.dow(s[0].ymd) === 1));
  const ult = c[11];
  assert.deepEqual(ult.map((x) => x.ymd.slice(8) + x.nivel + (x.futuro ? "f" : "")), ["214", "220", "230f", "240f", "250f", "260f", "270f"]);
  assert.equal(c[10][3].nivel, 2, "3 de 5 = 60 %");
});

test("enfoque: 25/5 y 50/10 con descansos en medio, nunca al final", () => {
  const min = (f) => f.map((x) => (x.tipo === "enfoque" ? "E" : "D") + x.seg / 60).join(" ");
  assert.equal(min(M.fases(90 * 60, "25/5")), "E25 D5 E25 D5 E25 D5 E15");
  assert.equal(min(M.fases(100 * 60, "50/10")), "E50 D10 E50");
  assert.equal(min(M.fases(52 * 60, "50/10")), "E52", "un resto de 2 min se queda en el mismo ciclo");
  assert.equal(min(M.fases(20 * 60, "25/5")), "E20");
  assert.equal(min(M.fases(90 * 60, "continuo")), "E90");
  const f = M.fases(60 * 60, "25/5"); // E25 D5 E25 D5 E10
  assert.equal(M.totalFases(f), 70 * 60);
  assert.deepEqual([M.faseEn(f, 0).tipo, M.faseEn(f, 26 * 60).tipo, M.faseEn(f, 26 * 60).resta, M.faseEn(f, 30 * 60).n, M.faseEn(f, 70 * 60).fin], ["enfoque", "descanso", 240, 2, true]);
  assert.deepEqual([10, 27, 40, 90].map((m) => M.trabajoHasta(f, m * 60) / 60), [10, 25, 35, 60]);
});

test("textos cortos", () => {
  assert.equal(M.textoRepite({ repeat: "dias", dias: [0, 1, 5] }), "L, V y D");
  assert.equal(M.textoRepite({ repeat: "daily", solo: ["libre", "posguardia"] }), "Todos los días · sin guardia y en posguardia");
  assert.equal(M.textoRepite({ repeat: "none" }), "");
  assert.deepEqual([M.duracion(45), M.duracion(60), M.duracion(150), M.horas(90), M.horas(1440)], ["45 min", "1 h", "2 h 30 min", "1.5 h", "24 h"]);
});

test("el motor no usa la pantalla, la memoria del teléfono ni la red", () => {
  const src = fs.readFileSync(FILE, "utf8").replace(/\/\*[\s\S]*?\*\/|\/\/.*$/gm, "");
  assert.doesNotMatch(src, /\b(document|localStorage|sessionStorage|fetch|XMLHttpRequest|navigator|window)\b/);
});
