# USMLE Assist v1.1 -> v1.2 (66 pruebas): interacción más fluida y accesible (pedido del médico, 6 dic 2026).
# Misma capa que ENARM v1.4: detalle en _estudio_en.py y _ra_flow.py (RA_FLOW 1.0).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _estudio_en import aplicar

aplicar("usmle", "USMLE_CFG", "1.1", "1.2", 60, 66, "pregunta", "preguntas", "Pregunta", [
    ('''      h += '<div class="q-meta" style="margin:6px 0 8px">PREGUNTA ' + (R.i + 1) + " DE " + R.items.length + (c.reactivos.length > 1 ? " · PARTE " + (e.n + 1) + " DE " + c.reactivos.length + " DEL CASO" : "") + "</div>";''',
     '''      if (c.reactivos.length > 1) h += '<div class="q-meta" style="margin:6px 0 8px">PARTE ' + (e.n + 1) + " DE " + c.reactivos.length + " DEL CASO</div>";'''),
])
