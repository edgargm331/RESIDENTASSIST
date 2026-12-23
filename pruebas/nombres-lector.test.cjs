// Nombres para lector de pantalla (VoiceOver) revisados en el CÓDIGO: campos, botones de ícono e imágenes (lote 3 de
// accesibilidad, 22 dic 2026). Corre sin navegador con las pruebas unitarias, también en GitHub, así que ve lo que las pruebas de
// navegador no alcanzan a abrir: pantallas que piden datos antes (a mitad de un simulacro, con pacientes guardados…).
// Complementa a accesibilidad.cjs (lo que está al abrir) y accesibilidad_tocar.cjs (lo que aparece al tocar). No ve los
// controles hechos con document.createElement: esos los revisa accesibilidad_tocar.cjs.
// Cómo corregir un hallazgo: aria-label="…" en el campo o el botón, <label for="id">, o el campo dentro de su <label>; en una
// imagen, alt="…" (alt="" si solo adorna). Si es un falso positivo, va en SIN_PROBLEMA con su motivo.
// Correr: node --test pruebas/nombres-lector.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const ROOT = path.resolve(__dirname, "..");
const APPS = fs.readdirSync(path.join(ROOT, "apps")).filter((a) => fs.existsSync(path.join(ROOT, "apps", a, "index.html"))).sort();
const ARCHIVOS = [
  "index.html", "404.html", "inicio/index.html", "diagnostico/index.html", "acceso/index.html", "citas/index.html",
  ...APPS.flatMap((a) => ["index.html", ...fs.readdirSync(path.join(ROOT, "apps", a)).filter((f) => f.endsWith(".js") && !/^(?:selftest|sw)\.js$|\.min\.js$/.test(f)).sort()].map((f) => `apps/${a}/${f}`)),
  ...fs.readdirSync(path.join(ROOT, "core")).filter((f) => f.endsWith(".js")).sort().map((f) => `core/${f}`)
];

// Pendientes conocidos: se corrigen en la próxima versión del Recetario y entonces se quitan de aquí.
const PENDIENTES = {
  "apps/receta/index.html": [
    "#bk-pass", "#bk-pass2", "#px-search", "#rx-tpl-q", "#rx-cat-q", "#rx-cat-cap", "#hist-search", "#est-free", "#caja-nota",
    'placeholder="Nota corta (opcional)"', "js-px-del", "btn-sm js-del"
  ]
};
// No son un problema: el nombre llega por otro lado que este barrido no puede ver.
const SIN_PROBLEMA = {
  "apps/mg/index.html": [
    ['<textarea " + a', 'hcCampo() lo mete en su <label class="field">'],
    ["<select ' + a", 'hcCampo() lo mete en su <label class="field">'],
    ['<input " + a', 'hcCampo() lo mete en su <label class="field">']
  ],
  "apps/ritmo/index.html": [
    ["#focusSceneBtn", "app.js le pone el texto antes de mostrarlo"],
    ["#focusToggle", "app.js le pone «Pausar» o «Reanudar»"]
  ],
  "apps/study/laboratorios.js": [['class="lab-next" hidden', "montarReto() le pone el texto antes de mostrarlo"]]
};

const ATRIBUTOS = `((?:[^>"']|"[^"]*"|'[^']*')*)`;
const CON_NOMBRE = /\b(?:aria-label(?:ledby)?|title)\s*=\s*(?!\\?(["'])\\?\1)/; // con algo adentro: aria-label="" no cuenta
// Con al menos una letra, un número o un emoji (VoiceOver dice su nombre), ya sin marcas ni campos: una etiqueta vacía o «◀» no.
const seOye = (x) => /[\p{L}\p{N}\p{Emoji_Presentation}\uFE0F]/u.test(x.replace(/<(select|textarea)\b[\s\S]*?<\/\1>/g, "").replace(/<[^>]*>/g, "").replace(/&#?\w+;/g, ""));
const escapar = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const corto = (s) => s.replace(/\s+/g, " ").slice(0, 150);
const idDe = (a) => (a.match(/(?<![\w-])id\s*=\s*\\?(["'])(.*?)\\?\1/s) || [])[2] || "";
// Quita lo que el código calcula (`${…}` y ' + … + ') para quedarse con el texto fijo.
const sinExpresiones = (x) => x.replace(/\$\{(?:[^{}]|\{[^{}]*\})*\}/g, "")
  .replace(/'\s*\+[\s\S]*?\+\s*'/g, "").replace(/"\s*\+[\s\S]*?\+\s*"/g, "").replace(/'\s*\+[\s\S]*?\+\s*"/g, "");

function hallazgos(t) {
  const out = [];
  const agregar = (que, m, id) => {
    const inicio = t.slice(t.lastIndexOf("\n", m.index) + 1, m.index);
    if (/^\s*(?:\/\/|\/\*|\*)/.test(inicio) || inicio.lastIndexOf("<!--") > inicio.lastIndexOf("-->")) return; // comentario
    out.push({ que, linea: t.slice(0, m.index).split("\n").length, trozo: (id ? "#" + id + " · " : "") + corto(m[0]) });
  };
  // 1) Campos
  for (const m of t.matchAll(new RegExp(`<(input|select|textarea)\\b${ATRIBUTOS}>`, "g"))) {
    const a = m[2], tipo = (a.match(/\btype\s*=\s*\\?["']([a-z-]+)/) || [])[1] || "";
    if (tipo === "button" || tipo === "submit") { if (!CON_NOMBRE.test(a) && !/\bvalue\s*=/.test(a)) agregar("botón", m, idDe(a)); continue; }
    if (tipo === "hidden" || tipo === "reset" || CON_NOMBRE.test(a) || /aria-hidden\s*=\s*\\?["']true/.test(a)) continue;
    if (tipo === "file" && /\bhidden\b|display:\s*none/.test(a)) continue; // se abre con su botón visible
    const id = idDe(a);
    const suya = id && t.match(new RegExp(`<label\\b[^>]*\\bfor\\s*=\\s*\\\\?["']${escapar(id)}\\\\?["'][^>]*>([\\s\\S]*?)</label>`));
    if (suya && seOye(suya[1])) continue;
    const desde = t.lastIndexOf("<label", m.index), hasta = t.indexOf("</label>", m.index); // ¿va dentro de su <label>, y con texto?
    if (desde > t.lastIndexOf("</label>", m.index) && m.index - desde < 900 && hasta > 0 && seOye(t.slice(desde, hasta))) continue;
    agregar("campo", m, id);
  }
  // 2) Botones y enlaces sin texto fijo
  for (const m of t.matchAll(new RegExp(`<(button|a)\\b${ATRIBUTOS}>([\\s\\S]*?)</\\1>`, "g"))) {
    const a = m[2], dentro = m[3];
    if (dentro.length > 2500 || CON_NOMBRE.test(a)) continue;
    if (/<svg[^>]*\baria-label\s*=|<title>|<img[^>]*\balt\s*=\s*\\?["'][^"'\\]/.test(dentro)) continue;
    if (seOye(sinExpresiones(dentro))) continue;
    const calculado = /\$\{|["'`]\s*\+/.test(dentro.replace(/<[^>]*>/g, ""));
    const aVecesSoloIcono = /[?:]\s*(["'`])\s*<svg(?:(?!\1)[\s\S])*<\/svg>\s*\1/.test(dentro); // cond ? "Terminar" : '<svg…>'
    if (calculado && !aVecesSoloIcono) continue;
    agregar(m[1] === "a" ? "enlace" : "botón", m, idDe(a));
  }
  // 3) Imágenes
  for (const m of t.matchAll(new RegExp(`<img\\b${ATRIBUTOS}>`, "g"))) if (!/\balt\b/.test(m[1])) agregar("imagen", m, idDe(m[1]));
  return out;
}

test("el barrido encuentra lo que no tiene nombre y no marca lo que sí", () => {
  const malos = [
    '<input id="a" placeholder="Buscar">', '<label>Modalidad</label><select id="b"><option>x</option></select>', "<textarea></textarea>",
    '<button type="button" id="c"><svg class="ic"><use href="#i-x"/></svg></button>', '<a href="#x"><svg><path/></svg></a>',
    `'<button type="button" data-sx="prev"' + (i <= 0 ? " disabled" : "") + '><svg class="ic"><use href="#i-left"/></svg></button>'`,
    `'<button type="button" data-sx="next">' + (fin ? "Terminar" : '<svg class="ic"><use href="#i-right"/></svg>') + "</button>"`,
    '<img src="x.webp">', '<input type="button" id="d">', '<label class="switch"><input id="e" type="checkbox"><span></span></label>',
    '<label for="f"></label><input id="f">', '<button type="button" id="g">◀</button>', '<button type="button" aria-label=""><svg></svg></button>'
  ];
  for (const x of malos) assert.equal(hallazgos(x).length, 1, "debió marcarse: " + x);
  const buenos = [
    '<label for="a">Edad</label><input id="a">', '<label class="field">Peso (kg)<input id="b" type="number"></label>', '<select id="c" aria-label="Turno"></select>',
    '<input type="hidden" id="d">', '<input type="file" id="e" class="hidden">', '<select tabindex="-1" aria-hidden="true"></select>',
    '<button type="button" aria-label="Cerrar"><svg><path/></svg></button>', '<button type="button"><svg><path/></svg>Guardar</button>',
    "<button type=\"button\">${esc(x.nombre)}</button>", `'<button type="button"><svg><path/></svg>' + (on ? "Dudoso" : "Marcar") + '</button>'`,
    `'<button type="button" data-sx="next"' + (fin ? ">Terminar" : ' aria-label="Siguiente"><svg><path/></svg>') + "</button>"`,
    '<img src="x.webp" alt="">', '<input type="submit" value="Entrar">', '// <input id="comentario">', '<!-- <input id="comentario"> -->',
    '<label class="check"><input type="checkbox" id="f"> Confirmo</label>', '<button type="button" aria-label="Mes anterior">◀</button>', '<button type="button" class="eq-btn">💊</button>', '<button type="button">☀️</button>', "<label for=\"g\">${esc(x.t)}</label><input id=\"g\">"
  ];
  for (const x of buenos) assert.deepEqual(hallazgos(x), [], "no debió marcarse: " + x);
});

test("ningún campo, botón de ícono o imagen se queda sin nombre para lector de pantalla", () => {
  assert.ok(APPS.length >= 21, `se esperaban 21 apps y hay ${APPS.length}`);
  const nuevos = [];
  for (const f of ARCHIVOS) {
    const conocidos = [...(PENDIENTES[f] || []), ...(SIN_PROBLEMA[f] || []).map((x) => x[0])];
    const coincide = (h, c) => (c[0] === "#" ? h.trozo.startsWith(c + " · ") : h.trozo.includes(c));
    for (const h of hallazgos(fs.readFileSync(path.join(ROOT, f), "utf8"))) if (!conocidos.some((c) => coincide(h, c))) nuevos.push(`${f}:${h.linea} · ${h.que} sin nombre · ${h.trozo}`);
  }
  assert.deepEqual(nuevos, [], "\n" + nuevos.join("\n") + "\nPonles aria-label, <label for> o alt (ver el encabezado de esta prueba).\n");
});

test("las listas de pendientes y excepciones están al día (cada una sigue haciendo falta)", () => {
  const sobran = [];
  for (const [lista, nombre] of [[PENDIENTES, "PENDIENTES"], [SIN_PROBLEMA, "SIN_PROBLEMA"]]) {
    for (const [f, entradas] of Object.entries(lista)) {
      const hs = hallazgos(fs.readFileSync(path.join(ROOT, f), "utf8"));
      for (const e of entradas) {
        const c = Array.isArray(e) ? e[0] : e;
        if (!hs.some((h) => (c[0] === "#" ? h.trozo.startsWith(c + " · ") : h.trozo.includes(c)))) sobran.push(`${nombre} · ${f} · ${c}`);
      }
    }
  }
  assert.deepEqual(sobran, [], "\nYa tienen nombre; quítalos de la lista:\n" + sobran.join("\n") + "\n");
});
