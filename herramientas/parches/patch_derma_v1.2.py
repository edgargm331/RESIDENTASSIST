# Derma v1.1 -> v1.2: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import patch_a

patch_a("derma", "Derma Assist", "1.1", "1.2", 77, 78, [
    ('<strong>Derma Assist v1.1</strong>', '<strong>Derma Assist v1.2</strong>'),
    ('Derma Assist v1.1 · Tema "Base44"', 'Derma Assist v1.2 · Tema "Base44"'),
    ('Ajustes · Derma Assist v1.1', 'Ajustes · Derma Assist v1.2'),
    ('<span class="spec-pill">v1.1</span>', '<span class="spec-pill">v1.2</span>'),
    ('version: "1.1", prefix: "ra_v1_"', 'version: "1.2", prefix: "ra_v1_"'),
    ('Autodiagnóstico determinístico (77 pruebas)', 'Autodiagnóstico determinístico (78 pruebas)'),
    ('Ejecutar pruebas (77)', 'Ejecutar pruebas (78)'),
    ('& 77 PRUEBAS', '& 78 PRUEBAS'),
    ('// 77 Pruebas Determinísticas', '// 78 Pruebas Determinísticas'),
])
