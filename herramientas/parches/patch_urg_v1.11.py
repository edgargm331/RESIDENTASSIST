# Urg Assist v1.10 -> v1.11: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 62 -> 63 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("urg", "1.11", [
    ("<strong>Urg Assist v1.10 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.11 · Motor determinístico offline</strong>"),
    ("<div><strong>Urg Assist v1.10</strong> · Resident Assist", "<div><strong>Urg Assist v1.11</strong> · Resident Assist"),
    ('<span class="ver-chip">Urg v1.10</span>', '<span class="ver-chip">Urg v1.11</span>'),
    ("<!-- Suite de 62 pruebas determinísticas -->", "<!-- Suite de 63 pruebas determinísticas -->"),
    ("Autodiagnóstico Clínico Determinístico (62 pruebas)", "Autodiagnóstico Clínico Determinístico (63 pruebas)"),
], [("Urg Assist v1.10", "Urg Assist v1.11"), ('const CACHE_NAME = "urg-assist-v1.10";', 'const CACHE_NAME = "urg-assist-v1.11";')], "urg", 63)
