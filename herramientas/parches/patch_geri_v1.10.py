# Geri Assist v1.9 -> v1.10: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 54 -> 55 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
from _rx_pv import ROOT, rd, eol
s0 = rd(os.path.join(ROOT, "apps", "geri", "index.html"))
migrate("geri", "1.10", [
    ("Geri Assist v1.9 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.10 · Arquitectura Base44 (Resident Assist)"),
    ('<span class="pill-pre">GERI · </span>v1.9</span>', '<span class="pill-pre">GERI · </span>v1.10</span>'),
    ("Geri Assist v1.9 · Resident Assist (residentassist.app)", "Geri Assist v1.10 · Resident Assist (residentassist.app)"),
    ('const RA_APP_VERSION = "1.9";', 'const RA_APP_VERSION = "1.10";'),
    (eol(s0, 'app: "geri-assist",\n        version: "1.9",'), eol(s0, 'app: "geri-assist",\n        version: "1.10",')),
    ("Autodiagnóstico Clínico Determinístico (54 pruebas)", "Autodiagnóstico Clínico Determinístico (55 pruebas)"),
    ("Ejecutar 54 pruebas determinísticas", "Ejecutar 55 pruebas determinísticas"),
    ("// 14. SUITE DE 54 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 55 PRUEBAS DETERMINÍSTICAS OFFLINE"),
], [("Geri Assist v1.9", "Geri Assist v1.10"), ('const CACHE_NAME = "geri-assist-v1.9";', 'const CACHE_NAME = "geri-assist-v1.10";')], "b", 55)
