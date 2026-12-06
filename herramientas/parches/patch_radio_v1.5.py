# Radio v1.4 -> v1.5: premedicación IV acelerada pediátrica según la tabla pediátrica urgente del ACR Manual on Contrast Media 2024.
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 38 (5 dic 2026, «APROBADO TODO»).
# Hidrocortisona 2 mg/kg IV (máx. 200 mg) 5 h y 1 h antes; difenhidramina 1 mg/kg IV (máx. 50 mg) 1 h antes; sin metilprednisolona IV en < 18 años.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "radio", "index.html"); W = os.path.join(ROOT, "apps", "radio", "sw.js")
s = rd(H)
# 1. Rama pediátrica del esquema C
i = s.index('            L("Metilprednisolona succinato", "IV", "POR PRECISAR (mg/kg)"')
j = s.index('          } else {\n            L("Metilprednisolona succinato", "IV", "40 mg"', i)
s = s[:i] + ('            L("Hidrocortisona succinato", "IV", kg(2, 2, 200, "2 mg/kg"), "200 mg por toma", "5 h y 1 h antes", [5, 1]);\n'
             '            avisos.push("Esquema pediátrico urgente del ACR (Manual on Contrast Media 2024, «Contrast Media in Children»): hidrocortisona y difenhidramina IV. La metilprednisolona IV no está en esa tabla de premedicación: no se usa en menores de 18 años.");\n') + s[j:]
s = rep(s, '          }\n          dif("IV");\n        }\n        return { nombre: PREMED_ESQ[esq], ped, lines, avisos };',
           '          }\n          if (ped) L("Difenhidramina", "IV", kg(1, 1, 50, "1 mg/kg"), "50 mg por toma", "1 h antes", [1]);\n          else dif("IV");\n        }\n        return { nombre: PREMED_ESQ[esq], ped, lines, avisos };')
# 2. Prueba existente reemplazada
a = s.index('          ["Premedicación IV pediátrica no inventa dosis del corticoide"'); b = s.index("\n", a) + 1
s = s[:a] + ('          ["Premedicación IV pediátrica (ACR 2024): hidrocortisona 2 mg/kg máx. 200 mg a las 5 y 1 h; difenhidramina 1 mg/kg máx. 50 mg; sin metilprednisolona; adulto sin cambio", () => {\n'
             '            const p = premedPlan("iv", 10, 30), q = premedPlan("iv", 15, 120), ad = premedPlan("iv", 40, 70);\n'
             '            return p.lines.length === 2 && p.lines[0].f === "Hidrocortisona succinato" && p.lines[0].dosis.indexOf("60 mg") === 0 && p.lines[0].offs.join() === "5,1" && p.lines[1].dosis.indexOf("30 mg") === 0 &&\n'
             '              q.lines[0].dosis.indexOf("200 mg") === 0 && q.lines[1].dosis.indexOf("50 mg") === 0 && !p.lines.some((l) => /Metilpred/.test(l.f)) && ad.lines[0].dosis === "40 mg" && ad.lines[1].dosis === "200 mg" && ad.lines[2].dosis === "50 mg";\n'
             '          }],\n'
             '          ["v1.5 Esquema IV pediátrico sin «POR PRECISAR» y difenhidramina IV 1 mg/kg distinta de la VO electiva 1.25 mg/kg (fila 38)", () => !/POR PRECISAR/.test(JSON.stringify(premedPlan("iv", 10, 30).lines)) && premedPlan("iv", 10, 30).lines[1].dosis.indexOf("30 mg") === 0 && premedPlan("pred", 10, 30).lines[1].dosis.indexOf("37.5 mg") === 0],\n') + s[b:]
# 3. Versión y contador
for x, y in [('Radio Assist v1.4 · Tema "Base44"', 'Radio Assist v1.5 · Tema "Base44"'), ("RAD · v1.4", "RAD · v1.5"), ("<strong>Radio Assist v1.4</strong>", "<strong>Radio Assist v1.5</strong>"),
             ("Ajustes · Radio Assist v1.4", "Ajustes · Radio Assist v1.5"), ('version: "1.4", prefix', 'version: "1.5", prefix'),
             ("Autodiagnóstico determinístico (54 pruebas)", "Autodiagnóstico determinístico (55 pruebas)"), ("Ejecutar pruebas (54)", "Ejecutar pruebas (55)"),
             ("// 54 Pruebas Determinísticas Reales", "// 55 Pruebas Determinísticas Reales")]:
    s = rep(s, x, y)
wr(H, s)
w = rd(W)
w = rep(w, "Radio Assist v1.4 (Núcleo", "Radio Assist v1.5 (Núcleo")
w = rep(w, 'const CACHE_NAME = "radio-assist-v1.4";', 'const CACHE_NAME = "radio-assist-v1.5";')
wr(W, w)
print("ok radio v1.5")
