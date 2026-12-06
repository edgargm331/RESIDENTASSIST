# MG v1.6.5 -> v1.6.6: la calculadora de PA dice «Etapa 1/2 (AHA/ACC 2025)» en lugar de «Grado 1/2».
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 32 (5 dic 2026). Sin cambio de cortes.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
VO, VN, PO, PN = "1.6.5", "1.6.6", 100, 101
H = os.path.join(ROOT, "apps", "mg", "index.html"); W = os.path.join(ROOT, "apps", "mg", "sw.js")
s = rd(H)
s = rep(s, 'est = "HTA Grado 2 (AHA) / HTA";', 'est = "HTA Etapa 2 (AHA/ACC 2025)";')
s = rep(s, 'est = "HTA Grado 1 (AHA) / Normal-alta";', 'est = "HTA Etapa 1 (AHA/ACC 2025)";')
for a, b in [("MG Assist v%s · Tema" % VO, "MG Assist v%s · Tema" % VN), ("MG · v%s</span>" % VO, "MG · v%s</span>" % VN),
             ("<strong>MG Assist v%s</strong>" % VO, "<strong>MG Assist v%s</strong>" % VN), ("Ajustes · MG Assist v%s" % VO, "Ajustes · MG Assist v%s" % VN),
             ('version: "%s", prefix' % VO, 'version: "%s", prefix' % VN),
             ("Autodiagnóstico determinístico (%d pruebas)" % PO, "Autodiagnóstico determinístico (%d pruebas)" % PN),
             ("Ejecutar pruebas (%d)" % PO, "Ejecutar pruebas (%d)" % PN), ("// %d Pruebas Determinísticas Reales" % PO, "// %d Pruebas Determinísticas Reales" % PN)]:
    s = rep(s, a, b)
ancla = '          ["v1.6.5 Beers 2023:'
s = rep(s, ancla,
  '          ["v1.6.6 PA: 135/85 = «HTA Etapa 1 (AHA/ACC 2025)», 150/95 = «Etapa 2» y ninguna dice «Grado»", () => {\n'
  '            const pas = $("hta-pas"), pad = $("hta-pad"), v0 = [pas.value, pad.value], leer = (a, b) => { pas.value = a; pad.value = b; calcHta(); return $("hta-badge").textContent; };\n'
  '            const e1 = leer(135, 85), e2 = leer(150, 95); pas.value = v0[0]; pad.value = v0[1]; calcHta();\n'
  '            return e1 === "HTA Etapa 1 (AHA/ACC 2025)" && e2 === "HTA Etapa 2 (AHA/ACC 2025)" && !/Grado/.test(e1 + e2);\n'
  '          }],\n' + ancla)
wr(H, s)
w = rd(W)
w = rep(w, "MG Assist v%s (Núcleo" % VO, "MG Assist v%s (Núcleo" % VN)
w = rep(w, 'const CACHE_NAME = "mg-assist-v%s";' % VO, 'const CACHE_NAME = "mg-assist-v%s";' % VN)
wr(W, w)
print("ok mg", VN)
