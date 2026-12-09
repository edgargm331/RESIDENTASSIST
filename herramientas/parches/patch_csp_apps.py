"""Parche idempotente para endurecer CSP connect-src en las apps de Resident Assist:
- apps/ritmo/index.html: inserta CSP estricta con connect-src 'self'
- apps/receta/index.html: restringe connect-src a nube oficial Resident Assist y localhost
- 15 apps clinicas: sustituye connect-src abierto ('self' https: ...) por nube oficial, *.workers.dev, generativelanguage.googleapis.com y localhost
Uso: python herramientas/parches/patch_csp_apps.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
CLINICAL_APPS = [
    "mg", "cx", "gyo", "mi", "pedi", "psiq", "urg", "anest",
    "geri", "orl", "oftalmo", "radio", "derma", "uci", "tyo"
]

OPEN_CONNECT = "connect-src 'self' https: http://localhost:* http://127.0.0.1:*"
RECETA_CONNECT = "connect-src 'self' https://residentassist-cloud.edgargm331.workers.dev https://*.residentassist.app http://localhost:* http://127.0.0.1:*"
CLINICAL_CONNECT = "connect-src 'self' https://residentassist-cloud.edgargm331.workers.dev https://*.residentassist.app https://*.workers.dev https://generativelanguage.googleapis.com http://localhost:* http://127.0.0.1:*"

RITMO_VP = '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
RITMO_CSP = RITMO_VP + '\n<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\' \'unsafe-inline\'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data: blob:; font-src \'self\' data:; connect-src \'self\'; worker-src \'self\'; manifest-src \'self\'; object-src \'none\'; base-uri \'self\'; form-action \'self\'; frame-src \'none\'">'


def main() -> int:
    changed = 0

    ritmo_path = ROOT / "apps" / "ritmo" / "index.html"
    ritmo_txt = ritmo_path.read_text(encoding="utf-8")
    if "Content-Security-Policy" not in ritmo_txt:
        if RITMO_VP not in ritmo_txt:
            raise AssertionError("No se encontro viewport en apps/ritmo/index.html")
        ritmo_path.write_text(ritmo_txt.replace(RITMO_VP, RITMO_CSP, 1), encoding="utf-8")
        changed += 1

    receta_path = ROOT / "apps" / "receta" / "index.html"
    receta_txt = receta_path.read_text(encoding="utf-8")
    if OPEN_CONNECT in receta_txt:
        receta_path.write_text(receta_txt.replace(OPEN_CONNECT, RECETA_CONNECT, 1), encoding="utf-8")
        changed += 1

    for app in CLINICAL_APPS:
        p = ROOT / "apps" / app / "index.html"
        txt = p.read_text(encoding="utf-8")
        if OPEN_CONNECT in txt:
            p.write_text(txt.replace(OPEN_CONNECT, CLINICAL_CONNECT, 1), encoding="utf-8")
            changed += 1

    print(f"OK: CSP verificada/endurecida (archivos actualizados: {changed})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
