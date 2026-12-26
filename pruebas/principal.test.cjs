// Página principal del Recetario (docs/PLAN-PAGINA-PRINCIPAL.md), sin navegador: que lo que promete exista en las 15 apps.
// Si cambias el botón de una herramienta, el campo de la nota o las pestañas de una app, esta prueba dice qué ajustar en
// apps/receta/principal.js. Los recorridos completos van en e2e_principal.cjs. Correr: node --test pruebas/principal.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const RAIZ = path.resolve(__dirname, "..");
const lee = (f) => fs.readFileSync(path.join(RAIZ, f), "utf8").replace(/\r\n/g, "\n");
const codigo = lee("apps/receta/principal.js"), estilos = lee("apps/receta/principal.css"), receta = lee("apps/receta/index.html"), hub = lee("index.html");

const window = {};
vm.runInNewContext(codigo, { window, document: {}, navigator: {}, localStorage: { getItem: () => null } });
const P = window.RAPrincipal, { ES, ESTUDIO, CAMPO_NOTA, ROLES, K } = P.util;
const apps = Object.keys(ES);

test("las 15 especialidades son las mismas que ya sabe atender el Recetario", () => {
  const atender = receta.match(/const ATENDER_APPS = \{([^}]+)\}/)[1].match(/(\w+):/g).map((x) => x.slice(0, -1));
  assert.deepEqual([...apps].sort(), atender.sort());
});

test("cada herramienta tiene su botón en su app (90 en total)", () => {
  const faltan = [];
  let n = 0;
  for (const app of apps) {
    const html = lee(`apps/${app}/index.html`);
    for (const [nombre, sel] of ES[app][2]) {
      n++;
      const atributo = sel.match(/\[(data-[a-z-]+="[^"]+")\]$/);
      if (!atributo || !html.includes(atributo[1])) faltan.push(`${app}: «${nombre}» → ${sel}`);
    }
  }
  assert.equal(n, 90);
  assert.deepEqual(faltan, []);
});

test("cada app recibe al paciente sin recargarse, y tiene las pestañas y el campo de nota que la página usa", () => {
  const faltan = [];
  for (const app of apps) {
    const html = lee(`apps/${app}/index.html`);
    if (!/addEventListener\("hashchange", *\w*[aA]tender\w*/.test(html)) faltan.push(`${app}: ya no escucha #atender con hashchange`);
    // Cada .tab-panel tiene su botón abajo, con «tab-x» o «x» en data-tab
    const botones = [...html.matchAll(/<button[^>]*class="nav-btn[^>]*>/g)].map((m) => (m[0].match(/data-tab="([^"]+)"/) || [])[1]);
    const paneles = [...html.matchAll(/<(?:section|div)[^>]*class="tab-panel[^>]*>/g)].map((m) => m[0].match(/id="([^"]+)"/)[1]);
    if (paneles.length < 5) faltan.push(`${app}: cambió .tab-panel`);
    if (botones.length < 5) faltan.push(`${app}: cambió .nav-btn[data-tab]`);
    for (const b of botones) if (!paneles.includes(b) && !paneles.includes("tab-" + b)) faltan.push(`${app}: el botón ${b} no tiene pestaña`);
    if (!/id="px-chip-(?:label|lbl)"|class="px-strip"/.test(html)) faltan.push(`${app}: ya no enseña las iniciales de su paciente (#px-chip-label): sin eso no se puede confirmar que es el de la consulta`);
    for (const id of CAMPO_NOTA[app] || ["nota-input"]) if (!html.includes(`id="${id}"`)) faltan.push(`${app}: sin #${id}`);
  }
  assert.deepEqual(faltan, []);
});

test("sin internet: el Recetario guarda la página principal y los íconos de todo lo que abre", () => {
  const sw = lee("apps/receta/sw.js"), íconos = sw.match(/const ICONOS = \[([^\]]+)\]/)[1].match(/[\w-]+/g);
  const usa = [...apps, ...Object.values(ESTUDIO).map((x) => x[3]).filter(Boolean)];
  assert.deepEqual([...new Set(usa)].filter((a) => !íconos.includes(a)), []);
  assert.match(sw.slice(0, sw.indexOf("const ICONOS")), /"\.\/principal\.js" \+ V,\n {2}"\.\/principal\.css" \+ V/);
});

test("nada sale del sitio y nada del paciente queda a la vista de otras páginas", () => {
  for (const [f, t] of [["principal.js", codigo], ["principal.css", estilos]]) assert.deepEqual(t.match(/https?:\/\/[^\s"'`)]+/g) || [], [], f);
  assert.doesNotMatch(codigo, /XMLHttpRequest|sendBeacon|\beval\(|new Function/);
  assert.deepEqual(codigo.match(/\bfetch\([^)]*\)/g), ['fetch(u, { method: "HEAD", cache: "no-store" })'], "solo pregunta si la app del mismo sitio contesta; no manda nada");
  assert.deepEqual(Object.keys(P).filter((k) => typeof P[k] !== "function"), ["version", "util"]);
  assert.doesNotMatch(codigo, /\b(?:alert|confirm|prompt)\(/, "sin avisos nativos");
  assert.doesNotMatch(codigo, /localStorage\.setItem\((?!k, v\))/, "solo pon() escribe en el teléfono, y solo las claves de K; lo del paciente pasa por la bóveda");
  assert.deepEqual(Object.values(K).sort(), ["ra_v1_perfil_rol", "ra_v1_principal", "ra_v1_principal_esp", "ra_v1_principal_guia", "ra_v1_principal_invitada"]);
});

test("Hub: sin cuenta bloquea el catálogo; con cuenta, ?apps lo deja; sin internet, quien ya lo tenía entra", () => {
  assert.deepEqual([...hub.matchAll(/apps\/receta\/#registro=(\w+)"/g)].map((m) => m[1]), Object.keys(ROLES));
  for (const prov of ["google", "apple", "microsoft"]) {
    assert.ok(hub.includes(`data-hub-oauth="${prov}"`), "Hub debe ofrecer " + prov);
  }
  const guion = hub.match(/<script>\n\s*\/\* v0\.46[\s\S]*?<\/script>/)[0].replace(/<\/?script>/g, "");
  const entra = ({ search = "", hash = "", principal = null, cuenta = null, nube = null, sesion = null, padre = null, red = true }) => {
    const memoria = { a: null }, w = { stop() { memoria.a = "se detuvo"; } }; w.parent = padre ? { RAPrincipal: { recibe: () => padre === "mia" } } : w;
    const s = { v: sesion };
    const ls = { ra_v1_principal: principal, ra_v1_receta_boveda: cuenta, ra_v1_cuenta_activa: nube };
    vm.runInNewContext(guion, { window: w, document: { documentElement: { style: {}, dataset: (memoria.d = {}) } }, setTimeout() {}, navigator: { onLine: red }, location: { search, hash, replace: (u) => { memoria.a = u; } },
      localStorage: { getItem: (k) => (ls[k] === undefined ? null : ls[k]) }, sessionStorage: { getItem: () => s.v, setItem: (k, v) => { s.v = v; } } });
    return memoria.a || (memoria.d.sinCuenta ? "bloqueado" : memoria.d.raDentro ? "catálogo adentro" : "Hub");
  };
  assert.equal(entra({}), "bloqueado", "visitante sin cuenta queda en la puerta de acceso");
  assert.equal(entra({ red: false }), "Hub", "sin internet no se puede crear la cuenta: el catálogo guardado abre");
  assert.equal(entra({ search: "?apps" }), "bloqueado", "?apps sin cuenta NO salta el acceso");
  assert.equal(entra({ hash: "#sec-especialidades" }), "bloqueado", "#hash sin cuenta NO salta el acceso");
  assert.equal(entra({ cuenta: "{}", principal: "1" }), "./apps/receta/");
  assert.equal(entra({ cuenta: "{}", principal: "1", search: "?de=ig" }), "./apps/receta/");
  assert.equal(entra({ cuenta: "{}", principal: "0" }), "Hub", "vista clásica con cuenta");
  assert.equal(entra({ nube: '{"email":"a@b.mx"}' }), "Hub", "sesión nube activa");
  assert.equal(entra({ cuenta: "{}", principal: "1", hash: "#sec-mas" }), "Hub", "un enlace a una sección con cuenta se respeta");
  assert.equal(entra({ cuenta: "{}", principal: "1", search: "?apps" }), "Hub");
  assert.equal(entra({ cuenta: "{}", principal: "1", sesion: "1" }), "Hub", "ya salió al catálogo en esta pestaña");
  assert.equal(entra({ cuenta: "{}", principal: "1", search: "?checkout=ok" }), "Hub");
  assert.equal(entra({ cuenta: "{}", principal: "1", padre: "mia" }), "se detuvo", "adentro, volver al Hub regresa a la página principal");
  assert.equal(entra({ cuenta: "{}", principal: "1", padre: "mia", search: "?apps" }), "catálogo adentro");
  assert.equal(entra({ cuenta: "{}", principal: "1", padre: "ajena" }), "catálogo adentro", "otra página del sitio que lo abra en un marco no lo rompe");
});

test("Recetario: una app que regresa adentro solo avisa; la vista clásica no se esconde", () => {
  const guion = receta.match(/<script>\n\s*\/\* v1\.68 · Dentro de la página principal[\s\S]*?<\/script>/)[0].replace(/<\/?script>/g, "").split("(function () {\n      try {\n        var t =")[0];
  const abre = ({ principal = null, cuenta = null, padre = null }) => {
    const m = { d: {} }, w = { stop() { m.a = "se detuvo"; }, addEventListener() { } }; w.parent = padre ? { RAPrincipal: { recibe: () => true } } : w;
    vm.runInNewContext(guion, { window: w, document: { documentElement: { dataset: m.d } }, location: { hash: "#importar-nota" }, localStorage: { getItem: (k) => (k === "ra_v1_principal" ? principal : cuenta) } });
    return m.a || (m.d.pr === "espera" ? "página principal" : "clásica");
  };
  assert.equal(abre({ padre: true, principal: "1" }), "se detuvo");
  assert.equal(abre({}), "página principal", "sin cuenta: registro");
  assert.equal(abre({ principal: "1", cuenta: "{}" }), "página principal");
  assert.equal(abre({ cuenta: "{}" }), "clásica", "cuentas de antes: se les ofrece al entrar");
  assert.equal(abre({ principal: "0" }), "clásica");
});

test("si la página principal no arranca, al terminar de cargar sale la vista clásica; mientras tanto no se asoma", () => {
  const guion = receta.match(/<script>\n\s*\/\* v1\.68 · Dentro de la página principal[\s\S]*?<\/script>/)[0].replace(/<\/?script>/g, "").split("(function () {\n      try {\n        var t =")[0];
  for (const [arranco, queda] of [[false, "falla"], [true, "lista"]]) {
    const d = {}; let alCargar = null, luego = null; const w = { addEventListener: (t, f) => { if (t === "load") alCargar = f; } }; w.parent = w;
    vm.runInNewContext(guion, { window: w, document: { documentElement: { dataset: d } }, location: { hash: "" }, localStorage: { getItem: () => null }, setTimeout: (f) => { luego = f; } });
    assert.equal(d.pr, "espera"); if (arranco) d.pr = "lista"; alCargar(); luego(); assert.equal(d.pr, queda);
  }
  assert.match(estilos, /html\[data-pr="espera"\] body > \* \{ visibility: hidden; animation: pr-asoma 0s 30s forwards; \}/);
});

test("la portada y el Recetario adelantan todos los archivos que piden al abrir, en orden y con la misma dirección (si no, bajarían dos veces)", () => {
  for (const [nombre, html] of [["portada", hub], ["Recetario", receta]]) {
    const pide = [...html.matchAll(/<script src="([^"]+)"><\/script>/g)].map((m) => m[1]), antes = [...html.matchAll(/<link rel="preload" as="script"[^>]* href="([^"]+)"/g)].map((m) => m[1]);
    assert.ok(pide.length >= 10, nombre); assert.deepEqual(antes, pide, nombre);
    assert.ok(html.indexOf('rel="preload"') > html.indexOf('http-equiv="Content-Security-Policy"'), nombre + ": después de la política de seguridad");
  }
});

test("la portada muestra acceso obligatorio (Google, Apple, Microsoft y perfiles) sin esperar archivos y sin puertas para entrar sin cuenta", () => {
  const i = hub.indexOf('id="hub-casa"'), g = hub.indexOf("document.documentElement.dataset.nuevo) (function (c)"), archivos = hub.indexOf('<script src="./core/');
  assert.ok(i > 0 && g > i && archivos > g);
  for (const r of Object.keys(ROLES)) assert.ok(hub.includes(`href="./apps/receta/#registro=${r}"`), r);
  for (const p of ["google", "apple", "microsoft"]) assert.ok(hub.includes(`data-hub-oauth="${p}"`), p);
  assert.ok(!hub.includes("Ahora no, solo quiero las apps"), "Hub no debe permitir saltar el acceso");
  assert.ok(!codigo.includes("Ver las apps sin registrarme"), "Recetario no debe permitir ver apps sin registrarse");
  assert.ok(!codigo.includes("Usar las apps sin entrar"), "Candado no debe permitir escapar sin PIN");
  const acceso = lee("acceso/index.html"), inicio = lee("inicio/index.html");
  assert.ok(!acceso.includes("Entrar gratis sin cuenta"), "/acceso/ no debe permitir entrar sin cuenta");
  assert.ok(!inicio.includes("Entrar sin cuenta"), "/inicio/ no debe ofrecer entrar sin cuenta");
  assert.ok(inicio.includes('id="cta-hero-register" href="../apps/receta/#registro"'), "/inicio/ Crear cuenta gratis debe llevar al registro nuevo");
  for (const [nom, html] of [["/inicio/", inicio], ["/acceso/", acceso], ["Hub", hub]]) {
    assert.doesNotMatch(html, /\$199|\$299|\$499|\$899|MXN\/mes|MXN\/año|Paga solo/i, nom + " no debe mostrar precios");
  }
  for (const p of ["google", "apple", "microsoft"]) {
    assert.ok(acceso.includes(`data-oauth="${p}"`), "/acceso/ debe ofrecer " + p);
    assert.match(codigo, new RegExp(`const PROVS = \\{[^}]*\\b${p}: "`), "principal.js debe ofrecer " + p); assert.ok(codigo.includes(`id="pr-i-${p}"`), "con su ícono: " + p);
  }
});

test("Google, Apple, Microsoft y correo nacen ocultos: solo salen si la nube confirma que funcionan", async () => {
  const acceso = lee("acceso/index.html");
  for (const p of ["google", "apple", "microsoft"]) {
    assert.match(hub, new RegExp(`class="casa-oauth-btn hidden" data-hub-oauth="${p}"`), "portada: " + p);
    assert.match(acceso, new RegExp(`class="oauth-btn hidden" id="btn-oauth-${p}"`), "/acceso/: " + p);
  }
  assert.match(hub, /class="hidden" id="casa-correo"/); assert.match(acceso, /<div class="hidden" id="auth-correo">/); assert.match(acceso, /<div class="hidden" id="auth-otras">/);
  assert.match(codigo, /filter\(\(p\) => a\[p\]\)/, "Recetario: solo los que confirmó la nube");
  // La regla, con el servidor de hoy (1.3.0), con el nuevo, sin red y si no contesta
  const w = {}; vm.runInNewContext(lee("core/ra-cloud-1.0.js"), { window: w, setTimeout, clearTimeout, Promise, Number });
  const nube = "https://residentassist-cloud.edgargm331.workers.dev", pide = [], con = (j, o) => w.RACloud.accesos(nube, Object.assign({ fetchImpl: (u, i) => { pide.push([u, i.method, i.credentials, i.body]); return Promise.resolve({ ok: true, json: () => Promise.resolve(j) }); } }, o)).then((a) => Object.keys(a).filter((k) => a[k]).join());
  assert.equal(await con({ version: "1.3.0", modes: { email: "disabled" } }), "", "hoy: ninguno");
  assert.equal(await con({ version: "1.6.0", providers: { google: true, apple: false, microsoft: true, emailOtp: false }, modes: { email: "resend" } }), "google,microsoft");
  assert.equal(await con({ version: "1.6.0", providers: { emailOtp: true }, modes: { email: "resend" } }), "correo");
  assert.equal(await con(null, { fetchImpl: () => Promise.reject(new Error("sin red")) }), "");
  assert.equal(await con(null, { timeoutMs: 20, fetchImpl: () => new Promise(() => {}) }), "", "si no contesta, no se queda esperando");
  assert.deepEqual(JSON.parse(JSON.stringify(pide[0])), [nube + "/v1/health", "GET", "omit", null], "pregunta sin mandar nada del médico");
});

test("la puerta de las 20 apps: con cuenta entra; sin cuenta manda a /acceso/; sin internet no deja a nadie fuera de sus pacientes", async () => {
  const guion = lee("apps/tyo/index.html").match(/<script>\n\s*\/\* Puerta de cuenta[\s\S]*?<\/script>/)[0].replace(/<\/?script>/g, "");
  const abre = async ({ cuenta = null, nube = null, red = true, contesta = true, adentro = false, espera = false }) => {
    const m = { va: null }, d = { style: {} }, w = {}; w.parent = adentro ? { RAPrincipal: { activa: () => true } } : w; let reloj = null;
    vm.runInNewContext(guion, { window: w, document: { documentElement: d }, navigator: { onLine: red }, location: { pathname: "/apps/tyo/", search: "", hash: "", replace: (u) => { m.va = u; } }, encodeURIComponent,
      localStorage: { getItem: (k) => (k === "ra_v1_receta_boveda" ? cuenta : k === "ra_v1_cuenta_activa" ? nube : null) }, setTimeout: (f) => { reloj = f; return 1; }, clearTimeout: () => {},
      fetch: () => (espera ? new Promise(() => {}) : contesta ? Promise.resolve({ ok: true }) : Promise.reject(new Error("sin red"))) });
    await new Promise((s) => setImmediate(s)); if (espera && reloj) reloj();
    return m.va || (d.style.visibility === "hidden" ? "en blanco" : "entra");
  };
  assert.equal(await abre({ cuenta: "{}" }), "entra"); assert.equal(await abre({ nube: "{}" }), "entra"); assert.equal(await abre({ adentro: true }), "entra", "dentro de la página principal");
  assert.equal(await abre({}), "../../acceso/?next=%2Fapps%2Ftyo%2F");
  assert.equal(await abre({ red: false }), "entra", "modo avión");
  assert.equal(await abre({ contesta: false }), "entra", "con Wi-Fi pero sin internet");
  assert.equal(await abre({ espera: true }), "entra", "si la red no contesta en 4 s");
});

test("las 20 apps fuera del Recetario tienen puerta de cuenta obligatoria en el <head>", () => {
  const todas = fs.readdirSync(path.join(RAIZ, "apps")).filter((d) => d !== "receta" && fs.existsSync(path.join(RAIZ, "apps", d, "index.html"))).sort();
  assert.equal(todas.length, 20);
  const faltan = [], guion = (h) => (h.match(/<script>\n\s*\/\* Puerta de cuenta[\s\S]*?<\/script>/) || [""])[0];
  for (const app of todas) {
    const html = lee(`apps/${app}/index.html`);
    assert.equal(guion(html), guion(lee("apps/tyo/index.html")), app + ": la misma puerta en todas");
    if (!html.includes("/* Puerta de cuenta (Hub v0.46 / Recetario v1.72)") || !html.includes('location.replace("../../acceso/?next=')) {
      faltan.push(app);
    }
  }
  assert.deepEqual(faltan, []);
});
