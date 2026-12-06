# Radio v1.5 -> v1.6: en teléfono (<= 430 px) la etiqueta del título muestra solo «v1.6»; el prefijo «RAD · » se oculta.
# Motivo: con el botón de Ritmo la versión se cortaba. Solo presentación; sin cambios clínicos ni de claves. 55 -> 56 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _pill_pre import patch
patch("radio", "spec-pill", "RAD", "1.5", "1.6", "        const tests = [\n", "          ",
      "v1.6 En teléfono la etiqueta del título muestra solo la versión y no se corta", [
    ('Radio Assist v1.5 · Tema "Base44"', 'Radio Assist v1.6 · Tema "Base44"'), ("<strong>Radio Assist v1.5</strong>", "<strong>Radio Assist v1.6</strong>"),
    ("Ajustes · Radio Assist v1.5", "Ajustes · Radio Assist v1.6"), ('version: "1.5", prefix', 'version: "1.6", prefix'),
    ("Autodiagnóstico determinístico (55 pruebas)", "Autodiagnóstico determinístico (56 pruebas)"), ("Ejecutar pruebas (55)", "Ejecutar pruebas (56)"),
    ("// 55 Pruebas Determinísticas Reales", "// 56 Pruebas Determinísticas Reales"), ("& 54 PRUEBAS", "& 56 PRUEBAS"),
], [("Radio Assist v1.5 (Núcleo", "Radio Assist v1.6 (Núcleo"), ('const CACHE_NAME = "radio-assist-v1.5";', 'const CACHE_NAME = "radio-assist-v1.6";')])
