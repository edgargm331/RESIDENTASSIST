# Derma Assist v1.2 -> v1.3: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 78 -> 79 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("derma", "1.3", [
    ("<strong>Derma Assist v1.2</strong>", "<strong>Derma Assist v1.3</strong>"), ('Derma Assist v1.2 · Tema "Base44"', 'Derma Assist v1.3 · Tema "Base44"'),
    ("Ajustes · Derma Assist v1.2", "Ajustes · Derma Assist v1.3"), ('<span class="spec-pill">v1.2</span>', '<span class="spec-pill">v1.3</span>'),
    ('version: "1.2", prefix: "ra_v1_"', 'version: "1.3", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (78 pruebas)", "Autodiagnóstico determinístico (79 pruebas)"), ("Ejecutar pruebas (78)", "Ejecutar pruebas (79)"),
    ("& 78 PRUEBAS", "& 79 PRUEBAS"), ("// 78 Pruebas Determinísticas", "// 79 Pruebas Determinísticas"),
], [("Derma Assist v1.2 (Núcleo", "Derma Assist v1.3 (Núcleo"), ('const CACHE_NAME = "derma-assist-v1.2";', 'const CACHE_NAME = "derma-assist-v1.3";')], "a")
