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

test("Hub: pregunta quién eres con los tres perfiles, y ?apps siempre deja el catálogo", () => {
  assert.deepEqual([...hub.matchAll(/apps\/receta\/#registro=(\w+)"/g)].map((m) => m[1]), Object.keys(ROLES));
  const guion = hub.match(/<script>\n\s*\/\* v0\.42[\s\S]*?<\/script>/)[0].replace(/<\/?script>/g, "");
  const entra = ({ search = "", hash = "", principal = null, sesion = null, padre = null }) => {
    const memoria = { a: null }, w = { stop() { memoria.a = "se detuvo"; } }; w.parent = padre ? { RAPrincipal: { recibe: () => padre === "mia" } } : w;
    const s = { v: sesion };
    vm.runInNewContext(guion, { window: w, document: { documentElement: { style: {}, dataset: (memoria.d = {}) } }, setTimeout() {}, location: { search, hash, replace: (u) => { memoria.a = u; } },
      localStorage: { getItem: () => principal }, sessionStorage: { getItem: () => s.v, setItem: (k, v) => { s.v = v; } } });
    return memoria.a || (memoria.d.raDentro ? "catálogo adentro" : "Hub");
  };
  assert.equal(entra({}), "Hub", "visitante nuevo");
  assert.equal(entra({ principal: "1" }), "./apps/receta/");
  assert.equal(entra({ principal: "1", search: "?de=ig" }), "./apps/receta/");
  assert.equal(entra({ principal: "0" }), "Hub", "vista clásica");
  assert.equal(entra({ principal: "1", hash: "#sec-mas" }), "Hub", "un enlace a una sección se respeta");
  assert.equal(entra({ principal: "1", search: "?apps" }), "Hub");
  assert.equal(entra({ principal: "1", sesion: "1" }), "Hub", "ya salió al catálogo en esta pestaña");
  assert.equal(entra({ principal: "1", search: "?checkout=ok" }), "Hub");
  assert.equal(entra({ principal: "1", padre: "mia" }), "se detuvo", "adentro, volver al Hub regresa a la página principal");
  assert.equal(entra({ principal: "1", padre: "mia", search: "?apps" }), "catálogo adentro");
  assert.equal(entra({ principal: "1", padre: "ajena" }), "catálogo adentro", "otra página del sitio que lo abra en un marco no lo rompe");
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

test("la portada pregunta «¿Quién eres?» sin esperar a ningún archivo: su guion va pegado a la pregunta y sus opciones son enlaces", () => {
  const i = hub.indexOf('id="hub-casa"'), g = hub.indexOf("document.documentElement.dataset.nuevo) (function (c)"), archivos = hub.indexOf('<script src="./core/');
  assert.ok(i > 0 && g > i && archivos > g);
  for (const r of Object.keys(ROLES)) assert.ok(hub.includes(`href="./apps/receta/#registro=${r}"`), r);
  assert.ok(hub.includes('<a class="casa-no" href="./?apps" data-casa-no>'));
});
