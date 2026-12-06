# Psiq Assist v1.11 -> v1.12: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 55 -> 56 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
from _rx_pv import ROOT, rd, eol
s0 = rd(os.path.join(ROOT, "apps", "psiq", "index.html"))
migrate("psiq", "1.12", [
    ("Psiq Assist v1.11 · Extensiones mínimas compatibles Base44", "Psiq Assist v1.12 · Extensiones mínimas compatibles Base44"),
    ('<span class="pill-pre">PSIQ · </span>v1.11</span>', '<span class="pill-pre">PSIQ · </span>v1.12</span>'),
    ("Psiq Assist v1.11 · Resident Assist Ecosystem", "Psiq Assist v1.12 · Resident Assist Ecosystem"),
    ('const RA_PSIQ_VERSION = "1.11";', 'const RA_PSIQ_VERSION = "1.12";'),
    (eol(s0, 'app: "psiq-assist",\n          version: "1.11",'), eol(s0, 'app: "psiq-assist",\n          version: "1.12",')),
    ("4. Suite de 55 Pruebas Determinísticas", "4. Suite de 56 Pruebas Determinísticas"), ("Ejecutar 55 pruebas determinísticas", "Ejecutar 56 pruebas determinísticas"),
    ("// 14. SUITE DE 55 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 56 PRUEBAS DETERMINÍSTICAS OFFLINE"),
], [("Psiq Assist v1.11", "Psiq Assist v1.12"), ('const CACHE_NAME = "psiq-assist-v1.11";', 'const CACHE_NAME = "psiq-assist-v1.12";')], "b", 56)
