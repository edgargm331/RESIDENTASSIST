# Pedi v1.12 -> v1.13: en teléfono (<= 430 px) la etiqueta del título muestra solo «v1.13»; el prefijo «PEDI · » se oculta.
# Motivo: con el botón de Ritmo la versión se cortaba. Solo presentación; sin cambios clínicos ni de claves. 60 -> 61 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _pill_pre import patch
patch("pedi", "spec-pill", "PEDI", "1.12", "1.13", "        const tests = [\n", "          ",
      "v1.13 En teléfono la etiqueta del título muestra solo la versión y no se corta", [
    ('<strong>Pedi Assist v1.12</strong>', '<strong>Pedi Assist v1.13</strong>'), ('Pedi Assist v1.12 · Tema "Base44"', 'Pedi Assist v1.13 · Tema "Base44"'),
    ('Ajustes · Pedi Assist v1.12', 'Ajustes · Pedi Assist v1.13'), ('version: "1.12", prefix: "ra_v1_"', 'version: "1.13", prefix: "ra_v1_"'),
    ('Autodiagnóstico determinístico (60 pruebas)', 'Autodiagnóstico determinístico (61 pruebas)'), ('Ejecutar pruebas (60)', 'Ejecutar pruebas (61)'),
    ('// 60 Pruebas Determinísticas', '// 61 Pruebas Determinísticas'), ('& 60 PRUEBAS', '& 61 PRUEBAS'),
], [("Pedi Assist v1.12 (Núcleo", "Pedi Assist v1.13 (Núcleo"), ('const CACHE_NAME = "pedi-assist-v1.12";', 'const CACHE_NAME = "pedi-assist-v1.13";')])
