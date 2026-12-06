# Oftalmo v1.6 -> v1.7: guía de protocolo legible en Tratamiento (RA_PV 1.0). Solo presentación.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import patch_a

patch_a("oftalmo", "Oftalmo Assist", "1.6", "1.7", 70, 71, [
    ("<strong>Oftalmo Assist v1.6</strong>", "<strong>Oftalmo Assist v1.7</strong>"),
    ('Oftalmo Assist v1.6 · Tema "Base44"', 'Oftalmo Assist v1.7 · Tema "Base44"'),
    ("Ajustes · Oftalmo Assist v1.6", "Ajustes · Oftalmo Assist v1.7"),
    ('<span class="spec-pill">v1.6</span>', '<span class="spec-pill">v1.7</span>'),
    ('version: "1.6", prefix: "ra_v1_"', 'version: "1.7", prefix: "ra_v1_"'),
    ('<h4 id="selftest-title">Autodiagnóstico determinístico (70 pruebas)</h4>', '<h4 id="selftest-title">Autodiagnóstico determinístico (71 pruebas)</h4>'),
    ("// Autodiagnóstico determinístico (70 pruebas reales)", "// Autodiagnóstico determinístico (71 pruebas reales)"),
    ("Ejecutar pruebas (70)", "Ejecutar pruebas (71)"),
    ("& 69 PRUEBAS", "& 71 PRUEBAS"),
    ('["Versión 1.6 y contador de pruebas coherente', '["Versión 1.7 y contador de pruebas coherente'),
    ('return APP_META.version === "1.6" && APP_META.id === "oftalmo-assist"', 'return APP_META.version === "1.7" && APP_META.id === "oftalmo-assist"'),
    ('$("cfg-title").textContent.indexOf("v1.6") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.6") !== -1',
     '$("cfg-title").textContent.indexOf("v1.7") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.7") !== -1'),
])
