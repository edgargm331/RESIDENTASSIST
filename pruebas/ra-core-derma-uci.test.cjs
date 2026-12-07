/* Pruebas del nucleo para Derma y UCI (PLAN-MAESTRO Fase 4: «agregar derma y uci con un fixture propio»).
   Derma y UCI ya nacieron delegando en RACore, asi que no se comparan contra codigo viejo: se comprueba que
   (1) sus envolturas de claves, tomadas del index.html vigente, den lo mismo que el nucleo y aislen sus datos;
   (2) sus respaldos fijos (pruebas/fixtures/derma-uci/) se abran con la clave correcta y no con otra;
   (3) al restaurar, cada dato va solo a su app o a lo compartido, nunca a la otra app ni a secretos.
   Correr: node --test pruebas/ra-core-derma-uci.test.cjs */
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = path.join(__dirname, "..");
const FIX = path.join(__dirname, "fixtures", "derma-uci");
const MAN = JSON.parse(fs.readFileSync(path.join(FIX, "manifest.json"), "utf8"));
const J = (x) => JSON.parse(JSON.stringify(x));
const sb = { crypto: globalThis.crypto, TextEncoder, TextDecoder, btoa, atob, console, Promise, Uint8Array };
sb.window = sb;
vm.runInContext(fs.readFileSync(path.join(ROOT, "core", "ra-core-1.2.js"), "utf8"), vm.createContext(sb));
const RAC = sb.RACore;

function grab(s, re) { const m = s.match(re); assert.ok(m, "no se encontro " + re); return m[0].trim(); }
/* Prelude y envolturas de claves de la app, tal como estan publicadas, con RAC = nucleo 1.2. */
function appCtx(id) {
  const s = fs.readFileSync(path.join(ROOT, "apps", id, "index.html"), "utf8").replace(/\r/g, "");
  const pre = [/^\s*const APP_META = .*$/m, /^\s*const APP_KEY = .*$/m, /^\s*const KA = .*$/m, /^\s*const RA_LEGACY_OWN = .*$/m]
    .map((re) => grab(s, re).replace(/^const /, "var ")).join("\n");
  const fns = ["raIsShared", "raIsOwn", "raBackupTarget"].map((n) => {
    const a = s.indexOf("function " + n + "(");
    assert.ok(a > 0, "falta " + n + " en " + id);
    return s.slice(a, s.indexOf("\n      }\n", a) + 8);
  }).join("\n");
  const ctx = vm.createContext({ RAC });
  vm.runInContext(pre + "\n" + fns, ctx);
  return ctx;
}
const KEYS = ["ra_v1_theme", "ra_v1_med_nombre", "ra_v1_rol", "ra_v1_proxy_token", "ra_v1_apikey", "ra_v1_derma_fichas", "ra_v1_uci_fichas", "ra_v1_mg_fichas",
  "ra_v1_fichas", "ra_v1_history", "ra_v1_active_ficha", "ra_v1_modules", "ra_v1_dermax_fichas", "ra_v1_", "theme", "tyo_x", "anest_x", "", null, undefined, 5];

["derma", "uci"].forEach((id) => {
  const otra = id === "derma" ? "uci" : "derma";
  test(id + ": envolturas de claves iguales al nucleo y aislamiento de " + otra, () => {
    const c = appCtx(id);
    assert.equal(c.APP_KEY, id);
    assert.equal(c.APP_META.id, id + "-assist");
    assert.equal(c.KA("fichas"), "ra_v1_" + id + "_fichas");
    const bo = { appKey: id, appId: c.APP_META.id, legacyOwn: c.RA_LEGACY_OWN };
    KEYS.forEach((k) => {
      assert.equal(c.raIsShared(k), RAC.keys.isShared(k), "isShared " + String(k));
      assert.equal(c.raIsOwn(k), RAC.keys.isOwn(k, id), "isOwn " + String(k));
      [c.APP_META.id, "otra-assist", undefined].forEach((app) => assert.equal(c.raBackupTarget(k, app), RAC.keys.backupTarget(k, app, bo), "backupTarget " + String(k) + " " + String(app)));
    });
    assert.equal(c.raIsOwn("ra_v1_" + id + "_x"), true);
    assert.equal(c.raIsOwn("ra_v1_" + otra + "_x"), false);
    assert.equal(c.raBackupTarget("ra_v1_" + otra + "_fichas", c.APP_META.id), null, "nunca pisa a " + otra);
    assert.equal(c.raBackupTarget("ra_v1_fichas", c.APP_META.id), "ra_v1_" + id + "_fichas", "clave vieja sin prefijo va a la propia");
    assert.equal(c.raBackupTarget("ra_v1_fichas", "otra-assist"), null, "clave vieja de otra app no se toca");
  });

  test(id + ": su respaldo fijo (a-v2, 600,000) se abre, rechaza otra clave y restaura solo lo suyo y lo compartido", async () => {
    const name = id + "-a-v2-600k";
    assert.ok(MAN.files[name], "falta " + name + " en el manifiesto");
    const env = JSON.parse(fs.readFileSync(path.join(FIX, name + ".json"), "utf8"));
    assert.equal(env.iter, 600000);
    assert.ok(!/token|apikey/i.test(JSON.stringify(env)), "el sobre no lleva tokens");
    const out = J(await RAC.backup.open("a-v2", env, MAN.password));
    assert.deepEqual(out, MAN.payloads[id]);
    await assert.rejects(RAC.backup.open("a-v2", env, "otra-clave-mala"));
    const c = appCtx(id), dest = {};
    Object.keys(out.data).forEach((k) => { const t = c.raBackupTarget(k, out.app); if (t) dest[t] = out.data[k]; });
    Object.keys(dest).forEach((k) => {
      assert.ok(RAC.keys.isShared(k) || RAC.keys.isOwn(k, id), "destino fuera de lugar: " + k);
      assert.ok(!RAC.keys.isOwn(k, otra), "piso a " + otra + ": " + k);
      assert.ok(!/token|apikey/.test(k), "secreto restaurado: " + k);
    });
    assert.ok(Object.keys(dest).some((k) => RAC.keys.isOwn(k, id)), "restaura al menos un dato propio");
  });
});

test("las dos apps cargan RACore 1.2 y lo cachean en la instalacion atomica del sw.js", () => {
  ["derma", "uci"].forEach((id) => {
    const h = fs.readFileSync(path.join(ROOT, "apps", id, "index.html"), "utf8"), w = fs.readFileSync(path.join(ROOT, "apps", id, "sw.js"), "utf8");
    assert.ok(h.includes('<script src="../../core/ra-core-1.2.js"></script>'), id + " index");
    assert.ok(/"\.\.\/\.\.\/core\/ra-core-1\.2\.js"/.test(w), id + " sw");
  });
});
