# GyO v1.9 -> v1.10: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import patch_a

patch_a("gyo", "GyO Assist", "1.9", "1.10", 53, 54, [
    ('<strong>GyO Assist v1.9</strong>', '<strong>GyO Assist v1.10</strong>'),
    ('GyO Assist v1.9 · Tema "Base44"', 'GyO Assist v1.10 · Tema "Base44"'),
    ('Ajustes · GyO Assist v1.9', 'Ajustes · GyO Assist v1.10'),
    ('<span class="spec-pill">GyO · v1.9</span>', '<span class="spec-pill">GyO · v1.10</span>'),
    ('version: "1.9", prefix: "ra_v1_"', 'version: "1.10", prefix: "ra_v1_"'),
    ('Autodiagnóstico determinístico (53 pruebas)', 'Autodiagnóstico determinístico (54 pruebas)'),
    ('Ejecutar pruebas (53)', 'Ejecutar pruebas (54)'),
    ('& 53 PRUEBAS', '& 54 PRUEBAS'),
    ('// 53 Pruebas Determinísticas', '// 54 Pruebas Determinísticas'),
])
