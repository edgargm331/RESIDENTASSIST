# ORL v1.6 -> v1.7: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import patch_a

patch_a("orl", "ORL Assist", "1.6", "1.7", 72, 73, [
    ('<strong>ORL Assist v1.6</strong>', '<strong>ORL Assist v1.7</strong>'),
    ('ORL Assist v1.6 · Tema "Base44"', 'ORL Assist v1.7 · Tema "Base44"'),
    ('Ajustes · ORL Assist v1.6', 'Ajustes · ORL Assist v1.7'),
    ('<span class="spec-pill">ORL · v1.6</span>', '<span class="spec-pill">ORL · v1.7</span>'),
    ('version: "1.6", prefix: "ra_v1_"', 'version: "1.7", prefix: "ra_v1_"'),
    ('Autodiagnóstico determinístico (72 pruebas)', 'Autodiagnóstico determinístico (73 pruebas)'),
    ('Ejecutar pruebas (72)', 'Ejecutar pruebas (73)'),
    ('& 72 PRUEBAS', '& 73 PRUEBAS'),
    ('// 72 Pruebas Determinísticas', '// 73 Pruebas Determinísticas'),
])
