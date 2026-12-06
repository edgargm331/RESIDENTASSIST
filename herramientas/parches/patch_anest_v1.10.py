# Anest Assist v1.9 -> v1.10: usa RACore 1.2 (core/ra-core-1.2.js): el número de cama no viaja a la IA («cama 12» -> «cama [CAMA]»).
# PLAN-MAESTRO Fase 4; DECISIONES-MEDICO fila 49 («Sí, empieza» y «Sí, sigue», 6 dic 2026). Sin cambios de dosis, criterios ni claves. 59 -> 60 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _core12 import migrate
migrate("anest", "1.10", [
    ("<title>Anest Assist v1.9 —", "<title>Anest Assist v1.10 —"), ('/* Anest Assist v1.9 · Tema "Base44"', '/* Anest Assist v1.10 · Tema "Base44"'),
    ('<span class="badge accent">v1.9</span>', '<span class="badge accent">v1.10</span>'),
    ("Autodiagnóstico (59 pruebas).</p>", "Autodiagnóstico (60 pruebas).</p>"), ('data-gview="tests">Pruebas (59)</button>', 'data-gview="tests">Pruebas (60)</button>'),
    ("Anest Assist v1.9 · Anestesiología (México) · Caché <code>anest-assist-v1.9</code>", "Anest Assist v1.10 · Anestesiología (México) · Caché <code>anest-assist-v1.10</code>"),
    ('    version: "1.9",', '    version: "1.10",'), ('cacheName: "anest-assist-v1.9",', 'cacheName: "anest-assist-v1.10",'),
    ("· ROL · 59 PRUEBAS", "· ROL · 60 PRUEBAS"), ("PRODID:-//Anest Assist v1.9//ES-MX//EN", "PRODID:-//Anest Assist v1.10//ES-MX//EN"),
    ("DETERMINÍSTICO (59 PRUEBAS)", "DETERMINÍSTICO (60 PRUEBAS)"),
    ("t(\"01. CACHE_NAME === 'anest-assist-v1.9'\", ANEST_CFG.cacheName === \"anest-assist-v1.9\");", "t(\"01. CACHE_NAME === 'anest-assist-v1.10'\", ANEST_CFG.cacheName === \"anest-assist-v1.10\");"),
    ('ANEST_CFG.version === "1.9");', 'ANEST_CFG.version === "1.10");'),
], [("Anest Assist v1.9", "Anest Assist v1.10"), ('const CACHE_NAME = "anest-assist-v1.9";', 'const CACHE_NAME = "anest-assist-v1.10";')], "anest", 60)
