# MI Assist v1.11 -> v1.12: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 57 -> 58 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("mi", "1.12", [
    ("<strong>MI Assist v1.11</strong>", "<strong>MI Assist v1.12</strong>"), ('MI Assist v1.11 · Tema "Base44"', 'MI Assist v1.12 · Tema "Base44"'),
    ("Ajustes · MI Assist v1.11", "Ajustes · MI Assist v1.12"), ('<span class="spec-pill">MI · v1.11</span>', '<span class="spec-pill">MI · v1.12</span>'),
    ('version: "1.11", prefix: "ra_v1_"', 'version: "1.12", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (57 pruebas)", "Autodiagnóstico determinístico (58 pruebas)"), ("Ejecutar pruebas (57)", "Ejecutar pruebas (58)"),
    ("& 57 PRUEBAS", "& 58 PRUEBAS"), ("// 57 Pruebas Determinísticas", "// 58 Pruebas Determinísticas"),
], [("MI Assist v1.11 (Núcleo", "MI Assist v1.12 (Núcleo"), ('const CACHE_NAME = "mi-assist-v1.11";', 'const CACHE_NAME = "mi-assist-v1.12";')], "a")
