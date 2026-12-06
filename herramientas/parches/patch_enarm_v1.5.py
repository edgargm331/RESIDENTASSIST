# ENARM Assist v1.5: versión de escritorio (core/ra-ds-1.0.css, barra lateral >= 1080 px) con pantalla enfocada centrada.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _escritorio_en import aplicar
aplicar("enarm", "ENARM_CFG", "1.4", "1.5", 63, 64, "ENARM")
