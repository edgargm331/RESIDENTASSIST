"""Integra los cuatro bancos por especialidad sobre ENARM v1.20 desde la raíz."""
from pathlib import Path

app = Path("apps/enarm")
cambios = {}


def abrir(ruta):
    global archivo, texto
    archivo = Path(ruta)
    texto = archivo.read_text(encoding="utf-8")


def rep(antes, despues, veces=1):
    global texto
    if texto.count(antes) != veces:
        raise ValueError(f"{archivo}: se esperaba {veces} vez/veces {antes[:80]!r}")
    texto = texto.replace(antes, despues)
    cambios[archivo] = texto


modulos = {7: "volsiete", 8: "volocho", 9: "volnueve", 10: "voldiez"}
abrir(app / "data/manifest-index.json")
perlas = '      "archivo": "srs-perlas-mx.json",'
rep(perlas, "".join(
    f'      "archivo": "vol{n}-enarm.json",\n      "modulo": "{m}",\n'
    '      "tipo": "casos"\n    },\n    {\n' for n, m in modulos.items()
) + perlas)

abrir(app / "sw.js")
rep("enarm-v1.20", "enarm-v1.21")
rep('  "./data/vol6-enarm.json",', '\n'.join(f'  "./data/vol{n}-enarm.json",' for n in range(6, 11)))

abrir(app / "index.html")
rep("v1.20", "v1.21", 3)
rep('version: "1.20"', 'version: "1.21"')
rep('tests: 80', 'tests: 81')
rep('(80 pruebas)', '(81 pruebas)')
rep('Ejecutar pruebas (80)', 'Ejecutar pruebas (81)')
rep('579 casos · 1,804 reactivos (96 en revisión)', '779 casos · 2,204 reactivos (496 en revisión)')
rep('volseis: "vol6"', 'volseis: "vol6", ' + ", ".join(f'{m}: "vol{n}"' for n, m in modulos.items()))
rep("Vol. 6 en revisión", "Volúmenes 6–10 en revisión")
# El permiso anterior solo cubría los 32 casos del volumen 6.
rep('KE("incluir_beta_vol6")', 'KE("incluir_beta_vol6_10")', 2)

abrir(app / "selftest.js")
rep("1,804 reactivos", "2,204 reactivos", 2)
rep("532/956/316", "605/1254/345")
rep("d.total === 1804", "d.total === 2204")
rep("d.facil === 532 && d.media === 956 && d.dificil === 316", "d.facil === 605 && d.media === 1254 && d.dificil === 345")
rep("=== 579", "=== 779", 2)
rep("Volúmenes 1–6 integrados", "Volúmenes 1–10 integrados")
rep('S.D.bancos.length === 11 && ["vol1", "vol2", "vol3", "vol4", "vol5", "vol6"]',
    'S.D.bancos.length === 15 && Array.from({ length: 10 }, (_, i) => "vol" + (i + 1))')
rep("=== 485", "=== 685")
rep(r"/v1\.20/", r"/v1\.21/")
rep("/579 casos/", "/779 casos/")
rep(r"\(96 en revisión", r"\(496 en revisión")
rep("del volumen 6 opcional", "de los volúmenes 6–10 opcionales")
rep("/32 casos y 96 reactivos/", "/232 casos y 496 reactivos/")
rep('"ingles", 200, mulberry32(6)', '"ingles", 300, mulberry32(6)')
rep('KE("incluir_beta_vol6")', 'KE("incluir_beta_vol6_10")', 2)
rep('        await t("80. Sin diálogos', '''        await t("80. Volúmenes 7–10 con 50 casos por troncal, 10 en inglés y participación opcional", () => {
          if (casosActivosHoy(S.D).length !== 547) return false;
          const troncales = ["mi", "pedi", "gyo", "cx"];
          const completos = troncales.every((troncal, i) => {
            const cs = filtrarCasos(S.D, { vol: "vol" + (7 + i) }, {});
            return cs.length === 50 && cs.filter((c) => c.idioma === "en").length === 10 &&
              cs.every((c) => c.troncal === troncal && esBorradorBeta(S.D, c) && c.reactivos.length === 2);
          });
          lsSet(KE("incluir_beta_vol6_10"), true);
          try {
            const items = armarSimulacro(S.D, "ingles", 300, mulberry32(10));
            return completos && items.length === 222 &&
              troncales.every((_, i) => items.filter((it) => S.D.volDe[it.c] === "vol" + (7 + i)).length === 20);
          } finally { store.removeItem(KE("incluir_beta_vol6_10")); }
        });
        await t("81. Sin diálogos''')

abrir("index.html")
rep('appName: "ENARM Assist",\n          version: "v1.20"', 'appName: "ENARM Assist",\n          version: "v1.21"')
rep('Vol. 6 con 32 casos adicionales en revisión.', 'Volúmenes 6–10 con 232 casos adicionales en revisión.')
rep('"Plan · Simulacros · SRS", "80 pruebas"', '"Plan · Simulacros · SRS", "81 pruebas"')

for ruta, contenido in cambios.items():
    ruta.write_text(contenido, encoding="utf-8", newline="\n")
