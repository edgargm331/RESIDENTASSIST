# Geri v1.7 -> v1.8: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación. 52 -> 53 pruebas.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, add_pv, add_test, bump

H = os.path.join(ROOT, "apps", "geri", "index.html"); W = os.path.join(ROOT, "apps", "geri", "sw.js")
s = rd(H)
s = add_pv(s, ['"rx-proto-box", { title: true }'])
s = add_test(s, "      const tests = [\n",
             '        ["53. v1.8: guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, BLOQUEADO en rojo, POR PRECISAR resaltado; '
             'el texto original no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-proto-box")],\n')
s = bump(s, [
    ("Geri Assist v1.7 · Arquitectura Base44 (Resident Assist)", "Geri Assist v1.8 · Arquitectura Base44 (Resident Assist)"),
    ("GERI · v1.7</span>", "GERI · v1.8</span>"),
    ("Geri Assist v1.7 · Resident Assist (residentassist.app)", "Geri Assist v1.8 · Resident Assist (residentassist.app)"),
    ('const RA_APP_VERSION = "1.7";', 'const RA_APP_VERSION = "1.8";'),
    (eol(s, 'app: "geri-assist",\n        version: "1.7",'), eol(s, 'app: "geri-assist",\n        version: "1.8",')),
    ("Autodiagnóstico Clínico Determinístico (52 pruebas)", "Autodiagnóstico Clínico Determinístico (53 pruebas)"),
    ("Ejecutar 52 pruebas determinísticas", "Ejecutar 53 pruebas determinísticas"),
    ("// 14. SUITE DE 52 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 53 PRUEBAS DETERMINÍSTICAS OFFLINE"),
])
wr(H, s)
w = rd(W)
w = rep(w, "Geri Assist v1.7", "Geri Assist v1.8")
w = rep(w, 'const CACHE_NAME = "geri-assist-v1.7";', 'const CACHE_NAME = "geri-assist-v1.8";')
wr(W, w)
print("ok geri v1.8 (53 pruebas)")
