/* core/ra-prepara-1.0.js: preparar las apps para usarlas sin señal desde /sin-senal/.  node --test pruebas/ra-prepara-1.0.test.cjs */
"use strict";
const test = require("node:test"), assert = require("node:assert/strict"), fs = require("fs"), path = require("path"), vm = require("vm");
const FUENTE = fs.readFileSync(path.join(__dirname, "../core/ra-prepara-1.0.js"), "utf8");
const UA = {
  safari: "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
  chromeIos: "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/130.0 Mobile/15E148 Safari/604.1",
  android: "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36",
  instagram: "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/22B83 Instagram 334.0.0.42.95",
  facebook: "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/126.0 Mobile Safari/537.36 [FB_IAB/FB4A;FBAV/470.0;]",
  tiktok: "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/126.0 Mobile Safari/537.36 trill_340 BytedanceWebview/d8a21c6",
  ipad: "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15",
};
/** Un navegador de mentira: `guion[id]` dice cómo termina la instalación de esa app. */
function navegador({ guion = {}, previas = [], cache = [] } = {}) {
  const guardado = new Set(cache), regs = new Map(), pedidas = [];
  const trabajador = (estado) => { const o = { state: estado, oyentes: new Set(), addEventListener: (_, f) => o.oyentes.add(f), removeEventListener: (_, f) => o.oyentes.delete(f), pasa: (e) => { o.state = e; [...o.oyentes].forEach((f) => f()); } }; return o; };
  const reg = (scope, w) => ({ scope: "https://residentassist.app" + scope, installing: null, waiting: null, active: null, ...w });
  previas.forEach((s) => regs.set(s, reg(s, { active: trabajador("activated") })));
  const serviceWorker = {
    register: async (url, op) => { pedidas.push(url); const id = url.split("/")[2], g = guion[id] || "bien"; if (g === "sin-red") throw new TypeError("Failed to register"); const w = trabajador("installing"), r = reg(op.scope, { installing: w }); regs.set(op.scope, r); setTimeout(() => { if (g === "interrumpida") return w.pasa("redundant"); if (g !== "vacia") guardado.add("/apps/" + id + "/"); w.pasa("installed"); r.installing = null; r.active = w; w.pasa("activated"); }, 4); return r; },
    getRegistration: async (u) => { let m = null; for (const [s, r] of regs) if (u.startsWith(s) && (!m || s.length > m[0].length)) m = [s, r]; return m ? m[1] : undefined; },
  };
  const s = { navigator: { userAgent: UA.android, serviceWorker, storage: { persist: async () => true } }, caches: { match: async (u) => (guardado.has(u) ? {} : undefined) }, URL, Promise, setTimeout, clearTimeout, String, Error };
  s.self = s; vm.createContext(s); vm.runInContext(FUENTE, s); return { P: s.RAPrepara, pedidas, guardado };
}

test("reconoce dónde está: Safari del iPhone, el ícono, Android y los navegadores que no guardan", () => {
  const { P } = navegador(), sw = { serviceWorker: {} }, e = (ua, pantalla, extra) => P.entorno({ userAgent: ua, ...sw, ...extra }, pantalla);
  assert.equal(e(UA.safari, false).tipo, "iphone-safari"); assert.equal(e(UA.chromeIos, false).tipo, "iphone-safari"); assert.equal(e(UA.safari, true).tipo, "iphone-icono");
  assert.equal(e(UA.ipad, false, { platform: "MacIntel", maxTouchPoints: 5 }).tipo, "iphone-safari"); assert.equal(e(UA.ipad, false, { platform: "MacIntel", maxTouchPoints: 0 }).tipo, "listo");
  assert.equal(e(UA.android, false).tipo, "listo");
  for (const [k, n] of [["instagram", "Instagram"], ["facebook", "Facebook"], ["tiktok", "TikTok"]]) { const r = e(UA[k], false); assert.equal(r.tipo, "interno", k); assert.equal(r.app, n); }
  assert.equal(P.entorno({ userAgent: UA.android }, false).tipo, "sin-soporte");
});

test("prepara una por una, en orden, con el sw.js y el alcance de cada app", async () => {
  const { P, pedidas } = navegador(), pasos = [];
  const r = await P.preparaVarias(["mg", "pedi"], (id, que) => pasos.push(id + ":" + que));
  assert.deepEqual([...r.listas], ["mg", "pedi"]); assert.equal(r.fallas.length, 0); assert.deepEqual(pedidas, ["/apps/mg/sw.js", "/apps/pedi/sw.js"]);
  assert.deepEqual(pasos, ["mg:espera", "pedi:espera", "mg:guardando", "mg:lista", "pedi:guardando", "pedi:lista"]);
  assert.equal(await P.estaLista("mg"), true);
});

test("nunca dice «lista» si no quedó guardada: sin red, interrumpida o con la caché vacía; y las demás siguen", async () => {
  const { P } = navegador({ guion: { gyo: "sin-red", urg: "interrumpida", cx: "vacia" } }), motivos = {};
  const r = await P.preparaVarias(["gyo", "urg", "cx", "mg"], (id, que, m) => { if (que === "fallo") motivos[id] = m; });
  assert.deepEqual([...r.fallas], ["gyo", "urg", "cx"]); assert.deepEqual([...r.listas], ["mg"]); assert.equal(motivos.urg, "interrumpida"); assert.equal(motivos.cx, "no-quedo-guardada"); assert.match(motivos.gyo, /Failed/);
});

test("el sw.js del Hub cubre todo el sitio, pero no cuenta como la app preparada", async () => {
  const { P } = navegador({ previas: ["/"], cache: ["/apps/mg/"] }); assert.equal(await P.estaLista("mg"), false);
  const b = navegador({ previas: ["/", "/apps/mg/"], cache: ["/apps/mg/"] }); assert.equal(await b.P.estaLista("mg"), true); await b.P.preparaVarias(["mg"]); assert.deepEqual(b.pedidas, [], "la que ya está lista no se vuelve a bajar");
});

test("no acepta nombres raros ni manda nada a ningún lado", async () => {
  const { P } = navegador(); await assert.rejects(P.prepara("../x")); await assert.rejects(P.prepara("")); assert.equal(await P.estaLista("a/b"), false);
  assert.doesNotMatch(FUENTE, /fetch\(|XMLHttpRequest|sendBeacon|localStorage|sessionStorage|https?:\/\//);
});
