# MI v1.10 -> v1.11: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import patch_a

patch_a("mi", "MI Assist", "1.10", "1.11", 56, 57, [
    ('<strong>MI Assist v1.10</strong>', '<strong>MI Assist v1.11</strong>'),
    ('MI Assist v1.10 · Tema "Base44"', 'MI Assist v1.11 · Tema "Base44"'),
    ('Ajustes · MI Assist v1.10', 'Ajustes · MI Assist v1.11'),
    ('<span class="spec-pill">MI · v1.10</span>', '<span class="spec-pill">MI · v1.11</span>'),
    ('version: "1.10", prefix: "ra_v1_"', 'version: "1.11", prefix: "ra_v1_"'),
    ('Autodiagnóstico determinístico (56 pruebas)', 'Autodiagnóstico determinístico (57 pruebas)'),
    ('Ejecutar pruebas (56)', 'Ejecutar pruebas (57)'),
    ('& 56 PRUEBAS', '& 57 PRUEBAS'),
    ('// 56 Pruebas Determinísticas', '// 57 Pruebas Determinísticas'),
])
