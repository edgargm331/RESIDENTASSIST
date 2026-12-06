# Psiq v1.10 -> v1.11: en teléfono (<= 430 px) la etiqueta del título muestra solo «v1.11»; el prefijo «PSIQ · » se oculta.
# Motivo: con el botón de Ritmo la versión se cortaba («v1.1»). Solo presentación; sin cambios clínicos ni de claves. 54 -> 55 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _pill_pre import patch, eol
from _rx_pv import ROOT, rd
s0 = rd(os.path.join(ROOT, "apps", "psiq", "index.html"))
patch("psiq", "ver-chip", "PSIQ", "1.10", "1.11", "      const tests = [\n", "        ",
      "55. v1.11: en teléfono la etiqueta del título muestra solo la versión y no se corta", [
    ("Psiq Assist v1.10 · Extensiones mínimas compatibles Base44", "Psiq Assist v1.11 · Extensiones mínimas compatibles Base44"),
    ("Psiq Assist v1.10 · Resident Assist Ecosystem", "Psiq Assist v1.11 · Resident Assist Ecosystem"),
    ('const RA_PSIQ_VERSION = "1.10";', 'const RA_PSIQ_VERSION = "1.11";'),
    (eol(s0, 'app: "psiq-assist",\n          version: "1.10",'), eol(s0, 'app: "psiq-assist",\n          version: "1.11",')),
    ("4. Suite de 54 Pruebas Determinísticas", "4. Suite de 55 Pruebas Determinísticas"),
    ("Ejecutar 54 pruebas determinísticas", "Ejecutar 55 pruebas determinísticas"),
    ("// 14. SUITE DE 54 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 55 PRUEBAS DETERMINÍSTICAS OFFLINE"),
], [("Psiq Assist v1.10", "Psiq Assist v1.11"), ('const CACHE_NAME = "psiq-assist-v1.10";', 'const CACHE_NAME = "psiq-assist-v1.11";')])
