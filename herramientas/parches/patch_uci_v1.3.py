# UCI Assist v1.2 -> v1.3: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 77 -> 78 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("uci", "1.3", [
    ('UCI Assist v1.2 · Tema "Base44"', 'UCI Assist v1.3 · Tema "Base44"'), ("UCI · v1.2</span>", "UCI · v1.3</span>"),
    ("<strong>UCI Assist v1.2</strong>", "<strong>UCI Assist v1.3</strong>"), ("Ajustes · UCI Assist v1.2</h3>", "Ajustes · UCI Assist v1.3</h3>"), ('version: "1.2", prefix', 'version: "1.3", prefix'),
    ("Autodiagnóstico determinístico (77 pruebas)", "Autodiagnóstico determinístico (78 pruebas)"), ("Ejecutar pruebas (77)", "Ejecutar pruebas (78)"),
    ("// 77 pruebas determinísticas reales", "// 78 pruebas determinísticas reales"),
], [("UCI Assist v1.2 (Núcleo", "UCI Assist v1.3 (Núcleo"), ('const CACHE_NAME = "uci-assist-v1.2";', 'const CACHE_NAME = "uci-assist-v1.3";')], "a")
