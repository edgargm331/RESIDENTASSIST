# Geri v1.8 -> v1.9: en teléfono (<= 430 px) la etiqueta del título muestra solo «v1.9»; el prefijo «GERI · » se oculta.
# Motivo: con el botón de Ritmo la versión se cortaba. Solo presentación; sin cambios clínicos ni de claves. 53 -> 54 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _pill_pre import patch, eol
from _rx_pv import ROOT, rd
s0 = rd(os.path.join(ROOT, "apps", "geri", "index.html"))
patch("geri", "ver-chip", "GERI", "1.8", "1.9", "      const tests = [\n", "        ",
      "54. v1.9: en teléfono la etiqueta del título muestra solo la versión y no se corta", [
    ("Geri Assist v1.8 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.9 · Arquitectura Base44 (Resident Assist)"),
    ("Geri Assist v1.8 · Resident Assist (residentassist.app)", "Geri Assist v1.9 · Resident Assist (residentassist.app)"),
    ('const RA_APP_VERSION = "1.8";', 'const RA_APP_VERSION = "1.9";'),
    (eol(s0, 'app: "geri-assist",\n        version: "1.8",'), eol(s0, 'app: "geri-assist",\n        version: "1.9",')),
    ("Autodiagnóstico Clínico Determinístico (53 pruebas)", "Autodiagnóstico Clínico Determinístico (54 pruebas)"),
    ("Ejecutar 53 pruebas determinísticas", "Ejecutar 54 pruebas determinísticas"),
    ("// 14. SUITE DE 53 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 54 PRUEBAS DETERMINÍSTICAS OFFLINE"),
], [("Geri Assist v1.8", "Geri Assist v1.9"), ('const CACHE_NAME = "geri-assist-v1.8";', 'const CACHE_NAME = "geri-assist-v1.9";')])
