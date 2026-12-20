"""Amplía Step 1 sobre USMLE Assist v1.8. Ejecutar desde la raíz."""
from pathlib import Path

app = Path("apps/usmle")
modulos = ["stepvascular", "stepdigestion", "stepimmunity", "stepbrain",
           "stepstructure", "stepgrowth", "stepcommunity"]
cambios = {}


def abrir(ruta):
    global archivo, texto
    archivo = Path(ruta)
    texto = archivo.read_text(encoding="utf-8")


def rep(antes, despues, veces=1):
    global texto
    if texto.count(antes) != veces:
        raise ValueError(f"{archivo}: se esperaban {veces} coincidencias de {antes[:80]!r}")
    texto = texto.replace(antes, despues)
    cambios[archivo] = texto


abrir(app / "data/manifest-index.json")
perlas = '    { "archivo": "perlas-us.json"'
rep(perlas, "".join(
    '    { "archivo": "' + m + '.json", "modulo": "' + m + '", "tipo": "casos" },\n'
    for m in modulos
) + perlas)

abrir(app / "sw.js")
rep("usmle-v1.8", "usmle-v1.9")
ultimo = '  "./data/stepfoundations.json",'
rep(ultimo, ultimo + "".join('\n  "./data/' + m + '.json",' for m in modulos))

abrir(app / "index.html")
rep("v1.8", "v1.9", 4)
rep('version: "1.8"', 'version: "1.9"')
rep("tests: 77", "tests: 79")
rep("(77 pruebas)", "(79 pruebas)")
rep("Ejecutar pruebas (77)", "Ejecutar pruebas (79)")
rep("Step 1 · 156 casos y 280 preguntas en revisión clínica.", "Step 1 · 296 casos y 560 preguntas en revisión clínica.")
rep("        if (f.step && c.step !== f.step) return false;", """        if (f.step && c.step !== f.step) return false;
        // Los bancos de Step 1 anteriores a v1.9 forman el examen A.
        if (f.formulario && (c.formulario || "A") !== f.formulario) return false;""")
rep('      s1_completo: { titulo: "Step 1 completo",', '''      s1_a: { titulo: "Step 1 · Simulacro A", step: "1", n: 280, bloques: 14, descanso: 55, f: { step: "1", formulario: "A" } },
      s1_b: { titulo: "Step 1 · Simulacro B", step: "1", n: 280, bloques: 14, descanso: 55, f: { step: "1", formulario: "B" } },
      s1_completo: { titulo: "Step 1 · Simulacro mixto",''')
rep(' + card("s1_completo", "14 bloques de 30 min · 280 preguntas · descanso 55 min");', ''';
        h += '<div class="mini-label">Simulacros completos</div>' +
          '<p class="ref-text">A y B no comparten preguntas. Cada uno tiene 14 bloques de 30 min y 55 min de descanso.</p>' +
          card("s1_a", "156 casos del banco inicial") +
          card("s1_b", "140 casos nuevos con dos preguntas cada uno") +
          card("s1_completo", "Selección de ambos bancos. Puede repetir preguntas de A y B.");''')

abrir(app / "selftest.js")
rep("156 casos, 280 preguntas", "296 casos, 560 preguntas")
rep("c1.length === 156 && q1 === 280", "c1.length === 296 && q1 === 560")
rep('["s1_bloque", "s1_medio", "s1_completo", "s1_etica", "s1_mecanismo"]',
    '["s1_bloque", "s1_medio", "s1_a", "s1_b", "s1_completo", "s1_etica", "s1_mecanismo"]')
rep('        await t("77. Sin diálogos', '''        await t("77. Los exámenes A y B cubren Step 1 sin compartir preguntas", () => {
          const a = armarSimulacro(S.D, "s1_a", 280, mulberry32(12));
          const b = armarSimulacro(S.D, "s1_b", 280, mulberry32(13));
          const ids = new Set(a.concat(b).map((it) => it.rid));
          return a.length === 280 && b.length === 280 && ids.size === 560 &&
            a.every((it) => S.D.rx[it.rid].c.formulario == null) &&
            b.every((it) => S.D.rx[it.rid].c.formulario === "B") &&
            S.D.casos.filter((c) => c.step === "1").every((c) => c.reactivos.every((r) => ids.has(r.id)));
        });
        await t("78. El examen mixto usa las dos fuentes y mantiene los 18 sistemas disponibles", () => {
          const items = armarSimulacro(S.D, "s1_completo", 280, mulberry32(19));
          return disponibles(S.D, "s1_completo") === 560 && disponibles(S.D, "s1_a") === 280 &&
            disponibles(S.D, "s1_b") === 280 && new Set(items.map((it) => S.D.rx[it.rid].c.formulario || "A")).size === 2 &&
            new Set(S.D.casos.filter((c) => c.formulario === "B").map((c) => c.sistema)).size === 18;
        });
        await t("79. Sin diálogos''')

abrir("index.html")
rep('appName: "USMLE Assist",\n          version: "v1.8"', 'appName: "USMLE Assist",\n          version: "v1.9"')
rep("Step 1 (156 casos, 280 preguntas, 14 bloques de 30 min)",
    "Step 1 (296 casos, 560 preguntas, dos simulacros completos sin preguntas en común)")
rep('"Step 1 · Step 2 CK", "Bloques 30 min · SRS", "77 pruebas"', '"Step 1 · Step 2 CK", "Bloques 30 min · SRS", "79 pruebas"')

for ruta, contenido in cambios.items():
    ruta.write_text(contenido, encoding="utf-8", newline="\n")
