# Pedi Assist v1.13 -> v1.14: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 61 -> 62 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("pedi", "1.14", [
    ("<strong>Pedi Assist v1.13</strong>", "<strong>Pedi Assist v1.14</strong>"), ('Pedi Assist v1.13 · Tema "Base44"', 'Pedi Assist v1.14 · Tema "Base44"'),
    ("Ajustes · Pedi Assist v1.13", "Ajustes · Pedi Assist v1.14"), ('<span class="pill-pre">PEDI · </span>v1.13</span>', '<span class="pill-pre">PEDI · </span>v1.14</span>'),
    ('version: "1.13", prefix: "ra_v1_"', 'version: "1.14", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (61 pruebas)", "Autodiagnóstico determinístico (62 pruebas)"), ("Ejecutar pruebas (61)", "Ejecutar pruebas (62)"),
    ("// 61 Pruebas Determinísticas", "// 62 Pruebas Determinísticas"), ("& 61 PRUEBAS", "& 62 PRUEBAS"),
], [("Pedi Assist v1.13 (Núcleo", "Pedi Assist v1.14 (Núcleo"), ('const CACHE_NAME = "pedi-assist-v1.13";', 'const CACHE_NAME = "pedi-assist-v1.14";')], "a")
