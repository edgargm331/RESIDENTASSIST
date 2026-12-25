"""Integra el volumen 11 sobre ENARM v1.25 desde la raíz del repositorio."""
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
        raise ValueError(f"{archivo}: se esperaba {veces} vez/veces {antes!r}")
    texto = texto.replace(antes, despues)
    cambios[archivo] = texto


if not (app / "data/vol11-enarm.json").is_file():
    raise FileNotFoundError("Falta el banco del volumen 11")

abrir(app / "data/manifest-index.json")
rep('      "archivo": "srs-perlas-mx.json",', '''      "archivo": "vol11-enarm.json",
      "modulo": "volonce",
      "tipo": "casos"
    },
    {
      "archivo": "srs-perlas-mx.json",''')

abrir(app / "sw.js")
rep("enarm-v1.25", "enarm-v1.26")
rep('  "./data/vol10-enarm.json",', '  "./data/vol10-enarm.json",\n  "./data/vol11-enarm.json",')

abrir(app / "index.html")
rep("v1.25", "v1.26", 4)
rep('version: "1.25"', 'version: "1.26"')
rep("tests: 85", "tests: 86")
rep("(85 pruebas)", "(86 pruebas)")
rep("Ejecutar pruebas (85)", "Ejecutar pruebas (86)")
rep("779 casos · 2,204 reactivos (496 en revisión)", "859 casos · 2,364 reactivos (656 en revisión)")
rep('voldiez: "vol10"', 'voldiez: "vol10", volonce: "vol11"')
rep("Volúmenes 6–10 en revisión", "Volúmenes 6–11 en revisión")
# La selección previa solo cubría los volúmenes 6 a 10.
rep('KE("incluir_beta_vol6_10")', 'KE("incluir_beta_vol6_11")', 2)

abrir(app / "selftest.js")
rep("2,204 reactivos", "2,364 reactivos", 2)
rep("605/1254/345", "653/1334/377")
rep("d.total === 2204", "d.total === 2364")
rep("d.facil === 605 && d.media === 1254 && d.dificil === 345",
    "d.facil === 653 && d.media === 1334 && d.dificil === 377")
rep("=== 779", "=== 859", 2)
rep("Volúmenes 1–10 integrados", "Volúmenes 1–11 integrados")
rep("S.D.bancos.length === 15 && Array.from({ length: 10 }",
    "S.D.bancos.length === 16 && Array.from({ length: 11 }")
rep("=== 685", "=== 765")
rep(r"/v1\.25/", r"/v1\.26/")
rep("/779 casos/", "/859 casos/")
rep(r"\(496 en revisión", r"\(656 en revisión")
rep("volúmenes 6–10 opcionales", "volúmenes 6–11 opcionales")
rep("/232 casos y 496 reactivos/", "/312 casos y 656 reactivos/")
rep('KE("incluir_beta_vol6_10")', 'KE("incluir_beta_vol6_11")', 4)
rep("items.length === 222", "items.length === 246")
rep('        await t("85. Sin diálogos', '''        await t("85. Volumen 11 con 20 casos por troncal y 24 reactivos en inglés solo tras aceptar el nuevo conjunto", () => {
          const cs = filtrarCasos(S.D, { vol: "vol11" }, {});
          if (cs.length !== 80 || !cs.every((c) => esBorradorBeta(S.D, c) && c.reactivos.length === 2)) return false;
          if (!["mi", "pedi", "gyo", "cx"].every((t) => cs.filter((c) => c.troncal === t).length === 20)) return false;
          const en = () => armarSimulacro(S.D, "ingles", 300, mulberry32(11)).filter((it) => S.D.volDe[it.c] === "vol11");
          lsSet(KE("incluir_beta_vol6_10"), true);
          try {
            if (casosActivosHoy(S.D).length !== 547 || en().length !== 0) return false;
            lsSet(KE("incluir_beta_vol6_11"), true);
            return en().length === 24;
          } finally {
            store.removeItem(KE("incluir_beta_vol6_10"));
            store.removeItem(KE("incluir_beta_vol6_11"));
          }
        });
        await t("86. Sin diálogos''')

abrir("index.html")
rep('appName: "ENARM Assist",\n          version: "v1.25"', 'appName: "ENARM Assist",\n          version: "v1.26"')
rep("Volúmenes 6–10 con 232 casos adicionales en revisión.", "Volúmenes 6–11 con 312 casos adicionales en revisión.")
rep('"1,708 reactivos aprobados", "Plan · Simulacros · SRS", "85 pruebas"',
    '"1,708 reactivos aprobados", "Plan · Simulacros · SRS", "86 pruebas"')

for ruta, contenido in cambios.items():
    ruta.write_text(contenido, encoding="utf-8", newline="\n")
