# MIR Assist v1.1: versión de escritorio completa. Ya enlaza ra-ds-1.0.css (v1.0); se centra la pantalla enfocada
# (RA_FLOW) sin el margen de la barra lateral, igual que ENARM v1.5 y USMLE v1.3.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _escritorio_en import aplicar
aplicar("mir", "MIR_CFG", "1.0", "1.1", 70, 71, "MIR", ya_enlazado=True)
