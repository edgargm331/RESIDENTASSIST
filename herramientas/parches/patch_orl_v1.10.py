# ORL Assist v1.9 -> v1.10: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 75 -> 76 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("orl", "1.10", [
    ('ORL Assist v1.9 · Tema "Base44"', 'ORL Assist v1.10 · Tema "Base44"'), ("ORL · v1.9</span>", "ORL · v1.10</span>"),
    ("<strong>ORL Assist v1.9</strong>", "<strong>ORL Assist v1.10</strong>"), ("Ajustes · ORL Assist v1.9", "Ajustes · ORL Assist v1.10"),
    ('version: "1.9", prefix', 'version: "1.10", prefix'),
    ("Autodiagnóstico determinístico (75 pruebas)", "Autodiagnóstico determinístico (76 pruebas)"), ("Ejecutar pruebas (75)", "Ejecutar pruebas (76)"),
    ("// 75 Pruebas Determinísticas Reales", "// 76 Pruebas Determinísticas Reales"),
], [("ORL Assist v1.9 (Núcleo", "ORL Assist v1.10 (Núcleo"), ('const CACHE_NAME = "orl-assist-v1.9";', 'const CACHE_NAME = "orl-assist-v1.10";')], "a")
