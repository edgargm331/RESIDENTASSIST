# ENARM Assist v1.3 -> v1.4 (63 pruebas): interacción más fluida y accesible (pedido del médico, 6 dic 2026).
# Detalle en _estudio_en.py y _ra_flow.py (RA_FLOW 1.0). La dificultad etiquetada (esquema 1.1) pasa a v1.5.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _estudio_en import aplicar

aplicar("enarm", "ENARM_CFG", "1.3", "1.4", 57, 63, "reactivo", "reactivos", "Reactivo", [
    ('''">REACTIVO ' + (R.i + 1) + " DE " + R.items.length + " · PREGUNTA " + (e.n + 1)''', '''">PREGUNTA ' + (e.n + 1)'''),
])
