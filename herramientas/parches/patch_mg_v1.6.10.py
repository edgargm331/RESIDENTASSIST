# MG v1.6.9 -> v1.6.10: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación. 104 -> 105 pruebas.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import patch_a

patch_a("mg", "MG Assist", "1.6.9", "1.6.10", 104, 105, [
    ("<strong>MG Assist v1.6.9</strong>", "<strong>MG Assist v1.6.10</strong>"),
    ('MG Assist v1.6.9 · Tema "Base44"', 'MG Assist v1.6.10 · Tema "Base44"'),
    ("Ajustes · MG Assist v1.6.9", "Ajustes · MG Assist v1.6.10"),
    ('<span class="spec-pill">MG · v1.6.9</span>', '<span class="spec-pill">MG · v1.6.10</span>'),
    ('version: "1.6.9", prefix: "ra_v1_"', 'version: "1.6.10", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (104 pruebas)", "Autodiagnóstico determinístico (105 pruebas)"),
    ("Ejecutar pruebas (104)", "Ejecutar pruebas (105)"),
    ("// 104 Pruebas Determinísticas", "// 105 Pruebas Determinísticas"),
])
