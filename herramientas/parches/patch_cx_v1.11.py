# Cx v1.10 -> v1.11: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import patch_a

patch_a("cx", "Cx Assist", "1.10", "1.11", 52, 53, [
    ("<strong>Cx Assist v1.10</strong>", "<strong>Cx Assist v1.11</strong>"),
    ('Cx Assist v1.10 · Tema "Base44"', 'Cx Assist v1.11 · Tema "Base44"'),
    ("Ajustes · Cx Assist v1.10", "Ajustes · Cx Assist v1.11"),
    ('<span class="spec-pill">CX · v1.10</span>', '<span class="spec-pill">CX · v1.11</span>'),
    ('version: "1.10", prefix: "ra_v1_"', 'version: "1.11", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (52 pruebas)", "Autodiagnóstico determinístico (53 pruebas)"),
    ("Ejecutar pruebas (52)", "Ejecutar pruebas (53)"),
    ("& 52 PRUEBAS", "& 53 PRUEBAS"),
    ("// 52 Pruebas Determinísticas", "// 53 Pruebas Determinísticas"),
])
