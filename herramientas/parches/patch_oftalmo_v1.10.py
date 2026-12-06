# Oftalmo Assist v1.9 -> v1.10: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 73 -> 74 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("oftalmo", "1.10", [
    ('Oftalmo Assist v1.9 · Tema "Base44"', 'Oftalmo Assist v1.10 · Tema "Base44"'), ('<span class="spec-pill">v1.9</span>', '<span class="spec-pill">v1.10</span>'),
    ("<strong>Oftalmo Assist v1.9</strong>", "<strong>Oftalmo Assist v1.10</strong>"), ("Ajustes · Oftalmo Assist v1.9", "Ajustes · Oftalmo Assist v1.10"),
    ('version: "1.9", prefix: "ra_v1_"', 'version: "1.10", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (73 pruebas)</h4>", "Autodiagnóstico determinístico (74 pruebas)</h4>"),
    ("// Autodiagnóstico determinístico (73 pruebas reales)", "// Autodiagnóstico determinístico (74 pruebas reales)"),
    ("Ejecutar pruebas (73)", "Ejecutar pruebas (74)"), ("& 73 PRUEBAS", "& 74 PRUEBAS"),
    ('["Versión 1.9 y contador de pruebas coherente', '["Versión 1.10 y contador de pruebas coherente'),
    ('return APP_META.version === "1.9" && APP_META.id === "oftalmo-assist"', 'return APP_META.version === "1.10" && APP_META.id === "oftalmo-assist"'),
    ('$("cfg-title").textContent.indexOf("v1.9") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.9") !== -1',
     '$("cfg-title").textContent.indexOf("v1.10") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.10") !== -1'),
], [("Oftalmo Assist v1.9 (Núcleo", "Oftalmo Assist v1.10 (Núcleo"), ('const CACHE_NAME = "oftalmo-assist-v1.9";', 'const CACHE_NAME = "oftalmo-assist-v1.10";')], "a")
