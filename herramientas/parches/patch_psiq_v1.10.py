# Psiq v1.9 -> v1.10: guía de protocolo legible en Recetas (RA_PV 1.0). Solo presentación. 53 -> 54 pruebas.
# Pedido del médico (5 dic 2026): «se ve muy tosca». Aprobó el diseño (pasos en tarjetas) el mismo día.
# Sin cambios de dosis, criterios, textos clínicos ni claves de localStorage.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, add_pv, add_test, bump

H = os.path.join(ROOT, "apps", "psiq", "index.html"); W = os.path.join(ROOT, "apps", "psiq", "sw.js")
s = rd(H)
s = add_pv(s, ['"rx-proto-out", { title: true }'])
s = add_test(s, "      const tests = [\n",
             '        ["54. v1.10: guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado; '
             'el texto original para Copiar no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-proto-out")],\n')
s = bump(s, [
    ("Psiq Assist v1.9 · Extensiones mínimas compatibles Base44", "Psiq Assist v1.10 · Extensiones mínimas compatibles Base44"),
    ("PSIQ · v1.9</span>", "PSIQ · v1.10</span>"),
    ("Psiq Assist v1.9 · Resident Assist Ecosystem", "Psiq Assist v1.10 · Resident Assist Ecosystem"),
    ('const RA_PSIQ_VERSION = "1.9";', 'const RA_PSIQ_VERSION = "1.10";'),
    (eol(s, 'app: "psiq-assist",\n          version: "1.9",'), eol(s, 'app: "psiq-assist",\n          version: "1.10",')),
    ("4. Suite de 53 Pruebas Determinísticas", "4. Suite de 54 Pruebas Determinísticas"),
    ("Ejecutar 53 pruebas determinísticas", "Ejecutar 54 pruebas determinísticas"),
    ("// 14. SUITE DE 53 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 54 PRUEBAS DETERMINÍSTICAS OFFLINE"),
])
wr(H, s)
w = rd(W)
w = rep(w, "Psiq Assist v1.9", "Psiq Assist v1.10")
w = rep(w, 'const CACHE_NAME = "psiq-assist-v1.9";', 'const CACHE_NAME = "psiq-assist-v1.10";')
wr(W, w)
print("ok psiq v1.10 (54 pruebas)")
