#!/usr/bin/env python3
"""
Parche reproducible: integra ../../core/ra-ritmo-1.0.js en las 16 apps clínicas Assist.
- Inserta <script defer src="../../core/ra-ritmo-1.0.js" data-ra-app="..." data-ra-label="..." data-ra-href="..."></script> antes de </body>.
- Añade "../../core/ra-ritmo-1.0.js" a OPTIONAL_ASSETS en sw.js (sin modificar CORE_ASSETS ni CACHE_NAME).
Idempotente: comprueba si ya existe antes de reemplazar.
"""
from pathlib import Path

APPS_DIR = Path(r"C:\Users\52445\residentassist\apps")
CLINICAL_APPS = [
    ("mg", "MG Assist"),
    ("cx", "Cx Assist"),
    ("gyo", "GyO Assist"),
    ("mi", "MI Assist"),
    ("pedi", "Pedi Assist"),
    ("orl", "ORL Assist"),
    ("oftalmo", "Oftalmo Assist"),
    ("radio", "Radio Assist"),
    ("derma", "Derma Assist"),
    ("uci", "UCI Assist"),
    ("psiq", "Psiq Assist"),
    ("urg", "Urg Assist"),
    ("geri", "Geri Assist"),
    ("anest", "Anest Assist"),
    ("receta", "Recetario"),
    ("tyo", "TyO Assist"),
]


def main():
    for app_id, label in CLINICAL_APPS:
        html_path = APPS_DIR / app_id / "index.html"
        sw_path = APPS_DIR / app_id / "sw.js"

        html = html_path.read_text(encoding="utf-8")
        tag = f'  <script defer src="../../core/ra-ritmo-1.0.js" data-ra-app="{app_id}" data-ra-label="{label}" data-ra-href="../{app_id}/"></script>'
        if "ra-ritmo-1.0.js" not in html:
            assert html.count("</body>") == 1, f"[{app_id}] </body> count != 1"
            html = html.replace("</body>", tag + "\n</body>", 1)
            html_path.write_text(html, encoding="utf-8")

        sw = sw_path.read_text(encoding="utf-8")
        if "ra-ritmo-1.0.js" not in sw:
            anchor = '"../../core/ra-ds-1.0.css"'
            if anchor not in sw:
                anchor = '"../../fonts/commissioner.woff2"'
            assert sw.count(anchor) == 1, f"[{app_id}] sw.js anchor count != 1"
            sw = sw.replace(anchor, anchor + ', "../../core/ra-ritmo-1.0.js"', 1)
            sw_path.write_text(sw, encoding="utf-8")

        print(f"OK: {app_id} ({label})")


if __name__ == "__main__":
    main()
