# Pedi v1.11 -> v1.12: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import patch_a

patch_a("pedi", "Pedi Assist", "1.11", "1.12", 59, 60, [
    ('<strong>Pedi Assist v1.11</strong>', '<strong>Pedi Assist v1.12</strong>'),
    ('Pedi Assist v1.11 · Tema "Base44"', 'Pedi Assist v1.12 · Tema "Base44"'),
    ('Ajustes · Pedi Assist v1.11', 'Ajustes · Pedi Assist v1.12'),
    ('<span class="spec-pill">PEDI · v1.11</span>', '<span class="spec-pill">PEDI · v1.12</span>'),
    ('version: "1.11", prefix: "ra_v1_"', 'version: "1.12", prefix: "ra_v1_"'),
    ('Autodiagnóstico determinístico (59 pruebas)', 'Autodiagnóstico determinístico (60 pruebas)'),
    ('Ejecutar pruebas (59)', 'Ejecutar pruebas (60)'),
    ('// 59 Pruebas Determinísticas', '// 60 Pruebas Determinísticas'),
    ('& 58 PRUEBAS', '& 60 PRUEBAS'),
])
