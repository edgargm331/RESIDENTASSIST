# MG v1.6.6 -> v1.6.7: HTA en el embarazo sin amlodipino; labetalol primero y nifedipino de liberación prolongada como alternativa.
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 33 (5 dic 2026).
# MG no tiene labetalol ni nifedipino LP en su catálogo y sus dosis no están aprobadas: la app no los receta sola;
# los nombra, refiere a ginecoobstetricia y deja la dosis POR PRECISAR. En embarazo ya no propone amlodipino
# (ni en «Hipertensión» ni en «HTA · Seguimiento»).
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
VO, VN, PO, PN = "1.6.6", "1.6.7", 101, 102
EMB = "labetalol de primera línea; nifedipino de liberación prolongada como alternativa; amlodipino no (AHA/ACC 2025; criterio del médico). Dosis y esquema por ginecoobstetricia: POR PRECISAR en MG"
H = os.path.join(ROOT, "apps", "mg", "index.html"); W = os.path.join(ROOT, "apps", "mg", "sw.js")
s = rd(H)
# 1. Protocolo «hta»: en embarazo no se precarga ningún fármaco
s = rep(s, '          const items = [c.embarazo ? it("amlodipino", 1, 24, 30, "valorar esquema obstétrico formal") : it("losartan", 1, 24, 30)];\n',
           '          const items = c.embarazo ? [] : [it("losartan", 1, 24, 30)];\n')
s = rep(s, '• Registrar bitácora AMPA (mañana y noche por 7 días).";\n          return { title: "Hipertensión Arterial"',
           '• Registrar bitácora AMPA (mañana y noche por 7 días)." + (c.embarazo ? "\\n• ⛔ Embarazo: no se precarga fármaco. Referir a ginecoobstetricia: ' + EMB + '." : "");\n          return { title: "Hipertensión Arterial"')
# 2. «HTA · Seguimiento»: en embarazo también se quita el amlodipino
s = rep(s, '            const quita = plan.filter((p) => MG_DRUGS[p.key] && (MG_DRUGS[p.key].ieca || MG_DRUGS[p.key].ara || p.key === "espironolactona"));\n',
           '            const quita = plan.filter((p) => MG_DRUGS[p.key] && (MG_DRUGS[p.key].ieca || MG_DRUGS[p.key].ara || p.key === "espironolactona" || p.key === "amlodipino"));\n')
s = rep(s, '            guide += "• ⛔ Embarazo: IECA, ARA2 y espironolactona están contraindicados" + (quita.length ? " y se quitaron del esquema" : "") + ". Referir a ginecoobstetricia (AHA/ACC 2025 prefiere labetalol o nifedipino de liberación prolongada).\\n";\n',
           '            guide += "• ⛔ Embarazo: IECA, ARA2 y espironolactona están contraindicados y el amlodipino no se usa" + (quita.length ? "; se quitaron del esquema" : "") + ". Referir a ginecoobstetricia: ' + EMB + '.\\n";\n')
# 3. Escalón y alerta del panel
s = rep(s, 'Referir a ginecoobstetricia para el esquema (AHA/ACC 2025 prefiere labetalol o nifedipino de liberación prolongada).");',
           'Referir a ginecoobstetricia: ' + EMB + '.");')
s = rep(s, 'referir a ginecoobstetricia (AHA/ACC 2025 prefiere labetalol o nifedipino de liberación prolongada).");',
           'referir a ginecoobstetricia: ' + EMB + '.");')
# 4. Prueba existente de v1.6.4 (antes el embarazo dejaba solo amlodipino)
s = rep(s, 'z.items.length === 1 && z.items[0].key === "amlodipino" && /Embarazo/.test(z.guide)',
           'z.items.length === 0 && /Embarazo/.test(z.guide)')
# 5. Versión y contador
for a, b in [("MG Assist v%s · Tema" % VO, "MG Assist v%s · Tema" % VN), ("MG · v%s</span>" % VO, "MG · v%s</span>" % VN),
             ("<strong>MG Assist v%s</strong>" % VO, "<strong>MG Assist v%s</strong>" % VN), ("Ajustes · MG Assist v%s" % VO, "Ajustes · MG Assist v%s" % VN),
             ('version: "%s", prefix' % VO, 'version: "%s", prefix' % VN),
             ("Autodiagnóstico determinístico (%d pruebas)" % PO, "Autodiagnóstico determinístico (%d pruebas)" % PN),
             ("Ejecutar pruebas (%d)" % PO, "Ejecutar pruebas (%d)" % PN), ("// %d Pruebas Determinísticas Reales" % PO, "// %d Pruebas Determinísticas Reales" % PN)]:
    s = rep(s, a, b)
# 6. Prueba nueva
ancla = '          ["v1.6.6 PA:'
s = rep(s, ancla,
  '          ["v1.6.7 HTA en embarazo: sin amlodipino ni IECA/ARA2 en «Hipertensión» y «Seguimiento»; guía con labetalol primero y nifedipino LP; sin embarazo sigue losartán", () => {\n'
  '            const base = { edad: 30, peso: 70, tfg: 100, redflags: 0 }, h = buildProtocolData("hta", Object.assign({ embarazo: true }, base)), n = buildProtocolData("hta", base);\n'
  '            const z = buildProtocolData("htaseg", Object.assign({ embarazo: true, htaEsq: "losa_amlo" }, base));\n'
  '            return h.items.length === 0 && /labetalol de primera línea; nifedipino de liberación prolongada/.test(h.guide) && !h.items.some((x) => x.key === "amlodipino") &&\n'
  '              z.items.length === 0 && /amlodipino no/.test(z.guide) && n.items.length === 1 && n.items[0].key === "losartan";\n'
  '          }],\n' + ancla)
wr(H, s)
w = rd(W)
w = rep(w, "MG Assist v%s (Núcleo" % VO, "MG Assist v%s (Núcleo" % VN)
w = rep(w, 'const CACHE_NAME = "mg-assist-v%s";' % VO, 'const CACHE_NAME = "mg-assist-v%s";' % VN)
wr(W, w)
print("ok mg", VN)
