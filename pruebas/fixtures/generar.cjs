/* Genera los respaldos sinteticos de pruebas/fixtures/ con la logica VIEJA de cada plantilla (commit 4f497a8).
   Datos de prueba inventados: sin pacientes reales, sin tokens ni apikey. Se corre una vez: node pruebas/fixtures/generar.cjs */
"use strict";
const fs = require("fs");
const path = require("path");
const OLD = require("../ra-core-viejo-respaldos.cjs");

const PASS = "clave-de-prueba-123";
const payloads = {
  a: { app: "mg-assist", schemaVersion: 1, specialty: "mg", exportedAt: "2026-12-03T00:00:00.000Z", data: { ra_v1_theme: "dark", ra_v1_med_nombre: "Dra. Prueba Sintetica", ra_v1_mg_fichas: "[{\"id\":\"f1\",\"nota\":\"ficha de prueba\"}]", ra_v1_rol: "{\"cada\":4,\"inicio\":\"2026-01-01\"}" } },
  psiq: { app: "psiq-assist", version: "1.3", exportedAt: "2026-12-03T00:00:00.000Z", doctor: { name: "Dr. Prueba" }, rol: { pattern: 3, anchor: "2026-01-01" }, history: [{ id: "h1", txt: "nota sintética áéíóú" }], ttl: 24 },
  urg: { theme: "dark", doctor: { name: "Dr. Prueba" }, ai: { url: "https://ejemplo.invalid", model: "gemini-2.5-flash" }, patients: [{ id: "p1", ini: "A.B." }], activePx: "p1", history: [], rol: { cada: 4, inicio: "2026-01-01" }, purgeHours: 24 },
  geri: { app: "geri-assist", version: "1.2", exportedAt: "2026-12-03T00:00:00.000Z", theme: "light", doc: { nombre: "Dra. Prueba" }, rol: { cada: 4, inicio: "2026-01-01" } },
  anest: { anest_medico: "Dr. Prueba", anest_pt_1: "{\"ini\":\"X.Y.\"}", anest_nota: "texto ñandú áéíóú" }
};
const jobs = [
  ["a-v2-120k", "a", OLD.A, 120000], ["a-v2-600k", "a", OLD.A, 600000], ["a-v2-sin-iter", "a", OLD.A, 120000, { omitIter: true }],
  ["psiq-v1-120k", "psiq", OLD.PSIQ, 120000], ["psiq-v1-600k", "psiq", OLD.PSIQ, 600000], ["psiq-v1-sin-iter", "psiq", OLD.PSIQ, 120000, { omitIter: true }],
  ["urg-v1-120k", "urg", OLD.URG, 120000], ["urg-v1-600k", "urg", OLD.URG, 600000],
  ["geri-v1-120k", "geri", OLD.GERI, 120000], ["geri-v1-600k", "geri", OLD.GERI, 600000], ["geri-v1-sin-iter", "geri", OLD.GERI, 120000, { omitIter: true }],
  ["anest-v1-600k", "anest", OLD.ANEST, 600000]
];
(async () => {
  const manifest = { password: PASS, payloads, files: {} };
  for (const [name, fmt, impl, iter, opts] of jobs) {
    const env = await impl.encrypt(payloads[fmt], PASS, iter, opts);
    fs.writeFileSync(path.join(__dirname, name + ".json"), JSON.stringify(env, null, 2) + "\n");
    manifest.files[name] = { format: fmt, iter: opts && opts.omitIter ? "omitida (" + iter + ")" : iter };
    console.log("escrito", name);
  }
  /* Urg sin iterations: el codigo viejo usa 600,000 por defecto */
  const u = await OLD.URG.encrypt(payloads.urg, PASS, undefined);
  delete u.iterations;
  fs.writeFileSync(path.join(__dirname, "urg-v1-sin-iter.json"), JSON.stringify(u, null, 2) + "\n");
  manifest.files["urg-v1-sin-iter"] = { format: "urg", iter: "omitida (600000)" };
  fs.writeFileSync(path.join(__dirname, "manifest.json"), JSON.stringify(manifest, null, 2) + "\n");
  console.log("listo");
})().catch((e) => { console.error(e); process.exit(1); });
