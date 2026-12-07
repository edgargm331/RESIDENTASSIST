/* Genera los respaldos sinteticos de Derma y UCI (formato a-v2, 600,000 iteraciones) con el nucleo RACore 1.2.
   Derma y UCI nacieron despues del commit 4f497a8 (ya delegan en el nucleo), asi que no hay "codigo viejo" contra el cual comparar:
   el fixture fija el sobre para que un cambio futuro del nucleo no rompa los respaldos ya hechos por el medico.
   Datos inventados: sin pacientes reales, sin tokens ni apikey. Se corre una vez: node pruebas/fixtures/derma-uci/generar.cjs */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = path.join(__dirname, "..", "..", "..");
const sb = { crypto: globalThis.crypto, TextEncoder, TextDecoder, btoa, atob, console, Promise, Uint8Array };
sb.window = sb;
vm.runInContext(fs.readFileSync(path.join(ROOT, "core", "ra-core-1.2.js"), "utf8"), vm.createContext(sb));
const RAC = sb.RACore;

const PASS = "clave-de-prueba-123";
const payloads = {
  derma: { app: "derma-assist", schemaVersion: 1, specialty: "dermatologia", exportedAt: "2026-12-06T00:00:00.000Z",
    data: { ra_v1_theme: "light", ra_v1_med_nombre: "Dra. Prueba Sintetica", ra_v1_derma_fichas: "[{\"id\":\"d1\",\"nota\":\"placa eritematosa de prueba\"}]", ra_v1_fichas: "[{\"id\":\"vieja\"}]", ra_v1_uci_fichas: "[{\"id\":\"ajena\"}]", ra_v1_rol: "{\"cada\":4,\"inicio\":\"2026-01-01\"}" } },
  uci: { app: "uci-assist", schemaVersion: 1, specialty: "medicina_critica", exportedAt: "2026-12-06T00:00:00.000Z",
    data: { ra_v1_theme: "dark", ra_v1_med_cedula: "0000000", ra_v1_uci_history: "[{\"id\":\"u1\",\"txt\":\"SOFA de prueba áéíóú\"}]", ra_v1_history: "[{\"id\":\"vieja\"}]", ra_v1_derma_fichas: "[{\"id\":\"ajena\"}]" } }
};
(async () => {
  const manifest = { password: PASS, payloads, files: {} };
  for (const id of ["derma", "uci"]) {
    const env = await RAC.backup.seal("a-v2", payloads[id], PASS, { createdAt: "2026-12-06T00:00:00.000Z" }, { iter: 600000 });
    const name = id + "-a-v2-600k";
    fs.writeFileSync(path.join(__dirname, name + ".json"), JSON.stringify(JSON.parse(JSON.stringify(env)), null, 2) + "\n");
    manifest.files[name] = { app: id, format: "a-v2", iter: 600000 };
    console.log("escrito", name);
  }
  fs.writeFileSync(path.join(__dirname, "manifest.json"), JSON.stringify(manifest, null, 2) + "\n");
})();
