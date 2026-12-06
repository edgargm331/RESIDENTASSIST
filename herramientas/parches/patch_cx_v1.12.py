# Cx Assist v1.11 -> v1.12: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 53 -> 54 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("cx", "1.12", [
    ("<strong>Cx Assist v1.11</strong>", "<strong>Cx Assist v1.12</strong>"), ('Cx Assist v1.11 · Tema "Base44"', 'Cx Assist v1.12 · Tema "Base44"'),
    ("Ajustes · Cx Assist v1.11", "Ajustes · Cx Assist v1.12"), ('<span class="spec-pill">CX · v1.11</span>', '<span class="spec-pill">CX · v1.12</span>'),
    ('version: "1.11", prefix: "ra_v1_"', 'version: "1.12", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (53 pruebas)", "Autodiagnóstico determinístico (54 pruebas)"), ("Ejecutar pruebas (53)", "Ejecutar pruebas (54)"),
    ("& 53 PRUEBAS", "& 54 PRUEBAS"), ("// 53 Pruebas Determinísticas", "// 54 Pruebas Determinísticas"),
], [("Cx Assist v1.11 (Núcleo", "Cx Assist v1.12 (Núcleo"), ('const CACHE_NAME = "cx-assist-v1.11";', 'const CACHE_NAME = "cx-assist-v1.12";')], "a")
