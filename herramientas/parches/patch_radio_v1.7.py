# Radio Assist v1.6 -> v1.7: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 56 -> 57 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("radio", "1.7", [
    ('Radio Assist v1.6 · Tema "Base44"', 'Radio Assist v1.7 · Tema "Base44"'), ("<strong>Radio Assist v1.6</strong>", "<strong>Radio Assist v1.7</strong>"),
    ("Ajustes · Radio Assist v1.6", "Ajustes · Radio Assist v1.7"), ('version: "1.6", prefix', 'version: "1.7", prefix'),
    ('<span class="pill-pre">RAD · </span>v1.6</span>', '<span class="pill-pre">RAD · </span>v1.7</span>'),
    ("Autodiagnóstico determinístico (56 pruebas)", "Autodiagnóstico determinístico (57 pruebas)"), ("Ejecutar pruebas (56)", "Ejecutar pruebas (57)"),
    ("// 56 Pruebas Determinísticas Reales", "// 57 Pruebas Determinísticas Reales"), ("& 56 PRUEBAS", "& 57 PRUEBAS"),
], [("Radio Assist v1.6 (Núcleo", "Radio Assist v1.7 (Núcleo"), ('const CACHE_NAME = "radio-assist-v1.6";', 'const CACHE_NAME = "radio-assist-v1.7";')], "a")
