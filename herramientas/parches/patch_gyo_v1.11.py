# GyO v1.10 -> v1.11: AAS para prevenir preeclampsia alineado con la fila 46 (150 mg/día por la noche, semana 12 a 36; GPC-IMSS-028-22).
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 47 («Sí, alinea GyO», 6 dic 2026). El catálogo de receta (aas, tope 150 mg) no cambia.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "gyo", "index.html"); W = os.path.join(ROOT, "apps", "gyo", "sw.js")
s = rd(H)
# 1. Textos de la calculadora
s = rep(s, '<div class="ref-text">ACOG / USPSTF / FIGO (ASPRE): Ácido acetilsalicílico 100–150 mg VO por la noche desde 12–16 SDG hasta la semana 36.</div>',
           '<div class="ref-text">GPC-IMSS-028-22 (2022), igual que FIGO e ISSHP: ácido acetilsalicílico 150 mg VO por la noche desde la semana 12 (antes de la 16) hasta la 36. La GPC IMSS-020-08 (2017) indica 100 mg/día; ACOG y USPSTF usan 81 mg.</div>')
s = rep(s, '"<strong>RIESGO ELEVADO DE PREECLAMPSIA:</strong> indicar <strong>Ácido acetilsalicílico (AAS) 100–150 mg VO por la noche</strong> desde la semana 12–16 hasta la semana 36 (+ Calcio 1–1.5 g/día si baja ingesta)."',
           '"<strong>RIESGO ELEVADO DE PREECLAMPSIA:</strong> indicar <strong>Ácido acetilsalicílico (AAS) 150 mg VO por la noche</strong> desde la semana 12 (antes de la 16) hasta la semana 36 (GPC-IMSS-028-22) (+ Calcio 1–1.5 g/día si baja ingesta)."')
s = rep(s, '"ALTO RIESGO (indicar AAS 100–150 mg/noche desde 12–16 SDG)"', '"ALTO RIESGO (indicar AAS 150 mg por la noche de la semana 12 a la 36; GPC-IMSS-028-22)"')
# 2. Prueba nueva
s = rep(s, "        const tests = [\n",
  "        const tests = [\n"
  '          ["v1.11 AAS en preeclampsia (fila 47): 150 mg por la noche de la semana 12 a la 36 (GPC-IMSS-028-22); ya no 100–150 mg", () => {\n'
  '            const cb = document.querySelector(".aas-hi"); if (!cb) return false; const prev = cb.checked; cb.checked = true; calcAas();\n'
  '            const t = $("aas-res").textContent, sm = calcSummaries.aas; cb.checked = prev; calcAas();\n'
  '            return /AAS\\) 150 mg VO por la noche/.test(t) && /semana 12 \\(antes de la 16\\) hasta la semana 36/.test(t) && /150 mg por la noche de la semana 12 a la 36/.test(sm) && !/100–150/.test(t + sm + document.querySelector("#calc-aas .ref-text").textContent);\n'
  '          }],\n')
# 3. Versión y contador
for x, y in [('GyO Assist v1.10 · Tema "Base44"', 'GyO Assist v1.11 · Tema "Base44"'), ('<span class="spec-pill">GyO · v1.10</span>', '<span class="spec-pill">GyO · v1.11</span>'),
             ("<strong>GyO Assist v1.10</strong>", "<strong>GyO Assist v1.11</strong>"), ("Ajustes · GyO Assist v1.10", "Ajustes · GyO Assist v1.11"),
             ('version: "1.10", prefix: "ra_v1_"', 'version: "1.11", prefix: "ra_v1_"'),
             ("Autodiagnóstico determinístico (54 pruebas)", "Autodiagnóstico determinístico (55 pruebas)"), ("Ejecutar pruebas (54)", "Ejecutar pruebas (55)"),
             ("// 54 Pruebas Determinísticas Obstétricas", "// 55 Pruebas Determinísticas Obstétricas"), ("& 54 PRUEBAS", "& 55 PRUEBAS")]:
    s = rep(s, x, y)
wr(H, s)
w = rd(W)
w = rep(w, "GyO Assist v1.10 (Núcleo", "GyO Assist v1.11 (Núcleo")
w = rep(w, 'const CACHE_NAME = "gyo-assist-v1.10";', 'const CACHE_NAME = "gyo-assist-v1.11";')
wr(W, w)
print("ok gyo v1.11")
