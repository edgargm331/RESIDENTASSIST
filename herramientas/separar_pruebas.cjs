// Separa el autodiagnóstico de una app a apps/<id>/selftest.js (se carga solo al pulsar «Ejecutar pruebas»).
//
// Las pruebas no se reescriben: el archivo nuevo las envuelve en `with (__raAmbito) { … }`, y __raAmbito es un objeto
// puente (getters/setters) que index.html arma con raPruebasAmbito() y que expone SOLO las variables
// internas que las pruebas usan (calculado con eslint-scope). Si faltara alguna, la prueba falla en el
// autodiagnóstico (ReferenceError), así que el propio autodiagnóstico verifica la separación.
//
// Uso (herramientas de desarrollo en ~/.ra-tools, no van a las apps):
//   NODE_PATH=~/.ra-tools/node_modules node herramientas/separar_pruebas.cjs <id> [archivo]
// Plantilla A: el arreglo vive en `const tests = [ … ]` dentro del clic de #btn-run-selftest.
// Modo función (Urg, Anest, Recetario): `--funcion <nombre>` mueve el cuerpo completo de esa función
// (las pruebas con check()/t() viven dentro); index.html conserva la función, que ahora carga
// selftest.js y devuelve una promesa con el mismo resultado.
"use strict";
const fs = require("fs");
const path = require("path");
const acorn = require("acorn");
const eslintScope = require("eslint-scope");

const id = process.argv[2];
const fi = process.argv.indexOf("--funcion");
const FUNCION = fi > 0 ? process.argv[fi + 1] : null;
if (!id) { console.error("Uso: node herramientas/separar_pruebas.cjs <id>"); process.exit(2); }
const ROOT = process.env.RA_ROOT || path.join(__dirname, "..");
const file = path.join(ROOT, "apps", id, "index.html");
const html = fs.readFileSync(file, "utf8");
const nl = html.includes("\r\n") ? "\r\n" : "\n";

// 1) script principal (el <script> en línea más grande)
let best = null;
const re = /<script(\s[^>]*)?>([\s\S]*?)<\/script>/g;
let m;
while ((m = re.exec(html))) {
  if (m[1] && /\bsrc=/.test(m[1])) continue;
  if (!best || m[2].length > best.code.length) best = { code: m[2], off: m.index + m[0].indexOf(">") + 1 };
}
const code = best.code;
const ast = acorn.parse(code, { ecmaVersion: "latest", sourceType: "script", ranges: true });

// 2) el arreglo `const tests = [ … ]` más grande y la función que lo contiene
let decl = null, fnOwner = null;
(function walk(node, fnStack) {
  if (!node || typeof node.type !== "string") return;
  const isFn = /Function/.test(node.type);
  const stack = isFn ? fnStack.concat(node) : fnStack;
  if (node.type === "VariableDeclarator" && node.id.type === "Identifier" && node.id.name === "tests" &&
      node.init && node.init.type === "ArrayExpression") {
    if (!decl || node.init.range[1] - node.init.range[0] > decl.init.range[1] - decl.init.range[0]) {
      decl = node; fnOwner = stack[stack.length - 1];
    }
  }
  for (const k of Object.keys(node)) {
    const v = node[k];
    if (Array.isArray(v)) v.forEach((c) => c && typeof c.type === "string" && walk(c, stack));
    else if (v && typeof v.type === "string" && k !== "range") walk(v, stack);
  }
})(ast, []);
if (FUNCION) {
  decl = null; fnOwner = null;
  (function walk(node) {
    if (!node || typeof node.type !== "string") return;
    if (node.type === "FunctionDeclaration" && node.id && node.id.name === FUNCION &&
        (!fnOwner || node.range[1] - node.range[0] > fnOwner.range[1] - fnOwner.range[0])) fnOwner = node;
    for (const k of Object.keys(node)) {
      const v = node[k];
      if (Array.isArray(v)) v.forEach((c) => c && typeof c.type === "string" && walk(c));
      else if (v && typeof v.type === "string" && k !== "range") walk(v);
    }
  })(ast);
  if (!fnOwner) { console.error("No se encontró function " + FUNCION + " en " + file); process.exit(1); }
} else if (!decl) { console.error("No se encontró `const tests = [ … ]` en " + file); process.exit(1); }
// [a0, a1]: lo que se mueve (el arreglo, o la función entera sin su nombre)
const [a0, a1] = FUNCION ? [code.indexOf("(", fnOwner.id.range[1]) + 1, fnOwner.body.range[1]] : decl.init.range;
const dentroFn = FUNCION ? fnOwner.range : [a0, a1];

// 3) variables de fuera del arreglo que las pruebas usan
const sm = eslintScope.analyze(ast, { ecmaVersion: 2022, sourceType: "script" });
const usadas = new Map(); // nombre -> { escribe, kind }
for (const sc of sm.scopes) {
  for (const ref of sc.references) {
    const r = ref.identifier.range;
    if (r[0] < a0 || r[1] > a1) continue;
    const v = ref.resolved;
    if (!v || v.scope.type === "global") continue;          // global (document, window, RAScribe…): sin puente
    const def = v.defs[0];
    const dentro = def && def.name && def.name.range[0] >= dentroFn[0] && def.name.range[1] <= dentroFn[1] && !(FUNCION && def.name === fnOwner.id);
    if (dentro) continue;                                    // declarada dentro de las pruebas
    if (!FUNCION && v.name === "tests" && v.scope.block === fnOwner) continue; // el propio arreglo: selftest.js lo declara
    if (!FUNCION && v.scope.block === fnOwner) { console.error("Las pruebas usan la variable local " + v.name + " del manejador"); process.exit(1); }
    const kind = def.type === "Variable" ? def.parent.kind : def.type;
    const prev = usadas.get(v.name) || { escribe: false, kind };
    if (ref.isWrite()) prev.escribe = true;
    usadas.set(v.name, prev);
  }
}
const nombres = [...usadas.keys()].sort();
for (const n of nombres) {
  const u = usadas.get(n);
  if (u.escribe && u.kind === "const") { console.error("Las pruebas escriben en const " + n); process.exit(1); }
}

// 4) textos nuevos
const ind = "      ";
const ent = nombres.map((n) => {
  const u = usadas.get(n);
  // nombres entre comillas: así el puente no parece una llamada `nombre(` para las pruebas que revisan el código
  return ind + "    get \"" + n + "\"() { return " + n + "; }" + (u.escribe ? ", set \"" + n + "\"(v) { " + n + " = v; }" : "");
});
const puente =
  ind + "/* Autodiagnóstico en ./selftest.js (se carga solo al pulsar «Ejecutar pruebas»). Este puente deja que las" + nl +
  ind + "   pruebas vean las " + nombres.length + " variables internas que usan; generado con herramientas/separar_pruebas.cjs. */" + nl +
  ind + "function raPruebasAmbito() {" + nl +
  ind + "  return {" + nl + ent.join("," + nl) + nl +
  ind + "  };" + nl +
  ind + "}" + nl +
  (FUNCION ?
  ind + "function raCargarPruebas() {" + nl +
  ind + "  return new Promise((listo, falla) => {" + nl +
  ind + "    if (raCargarPruebas.listo) { listo(); return; } /* solo lo que cargó este mismo onload */" + nl +
  ind + "    const s = document.createElement(\"script\");" + nl +
  ind + "    s.src = \"./selftest.js\";" + nl +
  ind + "    s.onload = () => { raCargarPruebas.listo = true; listo(); };" + nl +
  ind + "    s.onerror = () => {" + nl +
  ind + "      const msj = \"No se pudo cargar el autodiagnóstico (selftest.js). Abre la app con internet una vez para guardarlo sin conexión.\";" + nl +
  ind + "      const o = document.getElementById(\"selftest-output\");" + nl +
  ind + "      if (o) o.textContent = msj;" + nl +
  ind + "      falla(new Error(msj));" + nl +
  ind + "    };" + nl +
  ind + "    document.head.appendChild(s);" + nl +
  ind + "  });" + nl +
  ind + "}" + nl + nl + ind
  :
  ind + "function raCargarPruebas(listo) {" + nl +
  ind + "  if (raCargarPruebas.listo) { listo(); return; } /* solo lo que cargó este mismo onload */" + nl +
  ind + "  const s = document.createElement(\"script\");" + nl +
  ind + "  s.src = \"./selftest.js\";" + nl +
  ind + "  s.onload = () => { raCargarPruebas.listo = true; listo(); };" + nl +
  ind + "  s.onerror = () => { const o = $(\"selftest-output\"); if (o) o.innerHTML = '<div class=\"alert danger\"><strong>No se pudo cargar el autodiagnóstico (selftest.js).</strong> Abre la app con internet una vez para guardarlo sin conexión.</div>'; };" + nl +
  ind + "  document.head.appendChild(s);" + nl +
  ind + "}" + nl + nl + ind);

const arrText = code.slice(a0, a1);
const selftest =
  "/* " + id.toUpperCase() + " · autodiagnóstico determinístico de Resident Assist (apps/" + id + "/selftest.js)." + nl +
  "   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:" + nl +
  "   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html." + nl +
  (FUNCION ? "   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */"
           : "   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */") + nl +
  "window.RA_SELFTEST = window.RA_SELFTEST || {};" + nl +
  "window.RA_SELFTEST[\"" + id + "\"] = function (__raAmbito) {" + nl +
  "  with (__raAmbito) {" + nl +
  (FUNCION
    ? "    return " + (fnOwner.async ? "async " : "") + "function (" + arrText + ";" + nl
    : "        const tests = " + arrText + ";" + nl +
      "        return tests;" + nl) +
  "  }" + nl +
  "};" + nl;

// 5) ediciones en index.html (de atrás hacia adelante)
const body = fnOwner.body; // BlockStatement del clic
if (!body || body.type !== "BlockStatement") { console.error("El arreglo no está en una función con bloque"); process.exit(1); }
// la sentencia (addEventListener…) que contiene la función, para insertar el puente antes
let stmt = null;
(function find(node, parents) {
  if (!node || typeof node.type !== "string") return;
  if (node === fnOwner) {
    // la sentencia más interna (la propia función o un ancestro) que vive directo en un bloque
    const cadena = parents.concat(node);
    for (let i = cadena.length - 1; i > 0; i--) {
      const padre = cadena[i - 1];
      if ((padre.type === "BlockStatement" || padre.type === "Program") && padre.body.includes(cadena[i])) { stmt = cadena[i]; break; }
    }
    return;
  }
  for (const k of Object.keys(node)) {
    const v = node[k];
    if (Array.isArray(v)) v.forEach((c) => c && typeof c.type === "string" && find(c, parents.concat(node)));
    else if (v && typeof v.type === "string") find(v, parents.concat(node));
  }
})(ast, []);
if (!stmt) { console.error("No se encontró la sentencia que contiene el autodiagnóstico"); process.exit(1); }

const llamada = "window.RA_SELFTEST[\"" + id + "\"](raPruebasAmbito()).apply(this, arguments)";
const edits = FUNCION ? [
  [a0, a1, ") {" + nl + ind + "  " + (fnOwner.async ? "await raCargarPruebas();" + nl + ind + "  return " + llamada + ";"
    : "const yo = this, args = arguments;" + nl + ind + "  return raCargarPruebas().then(() => " + llamada.replace("this, arguments", "yo, args") + ");") + nl + ind + "}"],
  [stmt.range[0], stmt.range[0], puente.replace(/^ {6}/, "")],
] : [
  [body.range[1] - 1, body.range[1] - 1, nl + ind + "  });" + nl + ind],                 // cierre del envoltorio
  [a0, a1, "window.RA_SELFTEST[\"" + id + "\"](raPruebasAmbito())"],                   // el arreglo
  [body.range[0] + 1, body.range[0] + 1, " raCargarPruebas(() => {"],                   // apertura del envoltorio
  [stmt.range[0], stmt.range[0], puente.replace(/^ {6}/, "")],                          // puente antes del addEventListener
];
let out = code;
for (const [s, e, t] of edits.sort((x, y) => y[0] - x[0])) out = out.slice(0, s) + t + out.slice(e);
const newHtml = html.slice(0, best.off) + out + html.slice(best.off + code.length);

// verificación: el nuevo script y el selftest se analizan sin errores
acorn.parse(out, { ecmaVersion: "latest", sourceType: "script" });
acorn.parse(selftest, { ecmaVersion: "latest", sourceType: "script", allowReturnOutsideFunction: false });

fs.writeFileSync(file, newHtml);
fs.writeFileSync(path.join(ROOT, "apps", id, "selftest.js"), selftest);
const kb = (s) => Math.round(Buffer.byteLength(s) / 1024);
console.log(id + ": index.html " + kb(html) + " → " + kb(newHtml) + " KB; selftest.js " + kb(selftest) + " KB; puente " + nombres.length + " variables (" + nombres.filter((n) => usadas.get(n).escribe).length + " con escritura)");
