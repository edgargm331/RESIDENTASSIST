#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera apps/receta/catalogo.js a partir de los 5 capítulos en docs/recetario-catalogo/."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
CAT_DIR = ROOT / "docs" / "recetario-catalogo"
OUT_JS = ROOT / "apps" / "receta" / "catalogo.js"

CHAPTERS = [
    ("01-dolor-infecciones.md", "Dolor, inflamación e infecciones"),
    ("02-cardio-metabolico-hema.md", "Cardiometabólico, hematología y electrolitos"),
    ("03-gastro-respiratorio-alergia.md", "Gastroenterología, respiratorio y alergia"),
    ("04-neuro-psiq-uro-gineco.md", "Neurología, psiquiatría, urología y gineco-obstetricia"),
    ("05-derma-oftalmo-orl-otros.md", "Dermatología, oftalmología, ORL, reumatología y otros"),
]


def main():
    items = []
    seen_ids = set()
    for fname, cap_name in CHAPTERS:
        path = CAT_DIR / fname
        lines = path.read_text(encoding="utf-8").splitlines()
        for line in lines:
            if not line.startswith("|"):
                continue
            if line.startswith("| id ") or line.startswith("|---"):
                continue
            cols = [c.strip() for c in line.strip("|").split("|")]
            assert len(cols) == 12, f"{fname}: se esperaban 12 columnas y hay {len(cols)}"
            rid, gen, pres, vias, frac, ab, al, tope, ren, emb, lac, notas = cols
            assert rid not in seen_ids, f"ID duplicado: {rid}"
            seen_ids.add(rid)
            alergias = [] if al == "—" else [x.strip() for x in al.split(",") if x.strip() and x.strip() != "—"]
            items.append({
                "id": rid,
                "cap": cap_name,
                "gen": gen,
                "pres": pres,
                "vias": vias,
                "frac": frac,
                "ab": ab == "Sí",
                "al": alergias,
                "tope": tope,
                "ren": ren,
                "emb": emb,
                "lac": lac,
                "notas": notas,
            })

    OUT_JS.parent.mkdir(parents=True, exist_ok=True)
    header = (
        "/* Catalogo del Recetario Resident Assist (generado desde docs/recetario-catalogo/).\n"
        "   Sin dosis sugeridas ni marcas comerciales: solo presentaciones y topes maximos de alerta.\n"
        "   No editar a mano: ejecutar python herramientas/receta/generar_catalogo.py */\n"
        "(function (root) {\n"
        '  "use strict";\n'
        f"  var CATALOGO = {json.dumps(items, ensure_ascii=False, separators=(',', ':'))};\n"
        f'  var META = {{ version: "1.0.0", count: {len(items)}, chapters: {len(CHAPTERS)} }};\n'
        "  if (root) {\n"
        "    root.RECETA_CATALOGO = CATALOGO;\n"
        "    root.RECETA_CATALOGO_META = META;\n"
        "  }\n"
        '  if (typeof module !== "undefined" && module.exports) module.exports = { CATALOGO: CATALOGO, META: META };\n'
        '})(typeof window !== "undefined" ? window : (typeof globalThis !== "undefined" ? globalThis : null));\n'
    )
    OUT_JS.write_text(header, encoding="utf-8", newline="\n")
    print(f"Generado {OUT_JS.relative_to(ROOT)} con {len(items)} genericos en {len(CHAPTERS)} capitulos.")
    if not (390 <= len(items) <= 420):
        sys.exit(1)


if __name__ == "__main__":
    main()
