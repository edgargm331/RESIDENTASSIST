# GyO Assist v1.11 -> v1.12: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 55 -> 56 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("gyo", "1.12", [
    ('GyO Assist v1.11 · Tema "Base44"', 'GyO Assist v1.12 · Tema "Base44"'), ('<span class="spec-pill">GyO · v1.11</span>', '<span class="spec-pill">GyO · v1.12</span>'),
    ("<strong>GyO Assist v1.11</strong>", "<strong>GyO Assist v1.12</strong>"), ("Ajustes · GyO Assist v1.11", "Ajustes · GyO Assist v1.12"),
    ('version: "1.11", prefix: "ra_v1_"', 'version: "1.12", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (55 pruebas)", "Autodiagnóstico determinístico (56 pruebas)"), ("Ejecutar pruebas (55)", "Ejecutar pruebas (56)"),
    ("// 55 Pruebas Determinísticas Obstétricas", "// 56 Pruebas Determinísticas Obstétricas"), ("& 55 PRUEBAS", "& 56 PRUEBAS"),
], [("GyO Assist v1.11 (Núcleo", "GyO Assist v1.12 (Núcleo"), ('const CACHE_NAME = "gyo-assist-v1.11";', 'const CACHE_NAME = "gyo-assist-v1.12";')], "a")
