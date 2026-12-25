/* La etiqueta del caso no regala la respuesta: antes de contestar solo se ve el área.  node --test pruebas/tema-no-revela.test.cjs
   Hasta el 24 dic 2026, «Las 5 de hoy» y los simulacros de ENARM y MIR decían «Abdomen agudo · Apendicitis aguda» arriba de «¿Cuál es el diagnóstico?». */
"use strict";
const test = require("node:test"), assert = require("node:assert/strict"), fs = require("fs"), path = require("path");
const lee = (f) => fs.readFileSync(path.join(__dirname, "..", f), "utf8"), esc = (s) => String(s);

for (const f of ["diagnostico/index.html", "apps/enarm/index.html", "apps/mir/index.html"]) {
  test(f + ": antes de contestar, «Abdomen agudo»; después, el tema completo", () => {
    const fn = /function temaTag\(c, abierto\) \{[\s\S]*?\n\s*\}\n/.exec(lee(f)); assert.ok(fn, "falta temaTag");
    const temaTag = new Function("esc", fn[0] + "return temaTag;")(esc), caso = { subtema: "Abdomen agudo · Apendicitis aguda" };
    assert.equal(temaTag(caso, false), '<span class="tag">Abdomen agudo</span>');
    assert.equal(temaTag(caso), '<span class="tag">Abdomen agudo</span>', "sin decir nada, cerrado");
    assert.equal(temaTag(caso, true), '<span class="tag">Abdomen agudo · Apendicitis aguda</span>');
    assert.equal(temaTag({ subtema: "Gas en la pared vesicular" }, false), "", "un tema sin área no se enseña hasta contestar");
  });
}

test("los simulacros nunca abren el tema, y el estudio lo abre solo al responder", () => {
  for (const a of ["enarm", "mir"]) {
    const h = lee("apps/" + a + "/index.html");
    assert.equal((h.match(/vinetaHtml\(c, "", resp\)/g) || []).length, 1, a + ": estudio");
    assert.equal((h.match(/vinetaHtml\(e\.c\)/g) || []).length, 1, a + ": simulacro");
    assert.ok(!/<span class="tag">' \+ esc\(c\.subtema\)/.test(h), a + ": el tema no se pinta directo");
  }
  assert.match(lee("diagnostico/index.html"), /temaTag\(item\.caso, answered\)/);
  const usmle = /function vinetaHtml\(c, extra\) \{[\s\S]*?\n    \}/.exec(lee("apps/usmle/index.html")); assert.ok(usmle && !/subtema/.test(usmle[0]), "USMLE enseña el sistema, no el tema");
});
