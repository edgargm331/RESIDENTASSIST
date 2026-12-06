# MG v1.6.7 -> v1.6.8: dosis de labetalol y nifedipino LP en HTA del embarazo.
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 34 (5 dic 2026; ACOG Practice Bulletin 203, 2019).
# Labetalol 100–200 mg c/12 h (máx. 2,400 mg/día); nifedipino LP 30–60 mg c/24 h (máx. 120 mg/día).
# En embarazo MG precarga labetalol 100 mg c/12 h en «Hipertensión» y, si el esquema queda vacío, en «HTA · Seguimiento».
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
VO, VN, PO, PN = "1.6.7", "1.6.8", 102, 103
OLD = "amlodipino no (AHA/ACC 2025; criterio del médico). Dosis y esquema por ginecoobstetricia: POR PRECISAR en MG"
NEW = ("amlodipino no (AHA/ACC 2025). Dosis (ACOG Practice Bulletin 203, 2019): labetalol 100–200 mg c/12 h, máx. 2,400 mg/día; "
       "nifedipino LP 30–60 mg c/24 h, máx. 120 mg/día, sin partir ni masticar la tableta. Labetalol: no usar en asma, bradicardia, bloqueo AV de 2.º o 3.er grado ni insuficiencia cardiaca descompensada. "
       "Control conjunto con ginecoobstetricia (GPC mexicana de preeclampsia: año y versión POR PRECISAR)")
LAB_NOTA = "primera línea en embarazo; verificar que no haya asma, bradicardia ni bloqueo AV; ajustar con ginecoobstetricia hasta 200 mg c/12 h"
H = os.path.join(ROOT, "apps", "mg", "index.html"); W = os.path.join(ROOT, "apps", "mg", "sw.js")
s = rd(H)
# 1. Catálogo
s = rep(s, '        amlodipino: { gen: "Amlodipino", pres: "tabletas de 5 mg", mg: 5, pm: [5, 10], uni: "tableta", via: "oral", max: 10, media: true },\n',
           '        amlodipino: { gen: "Amlodipino", pres: "tabletas de 5 mg", mg: 5, pm: [5, 10], uni: "tableta", via: "oral", max: 10, media: true },\n'
           '        labetalol: { gen: "Labetalol", pres: "tabletas de 100 mg", mg: 100, pm: [100, 200], uni: "tableta", via: "oral", max: 2400 },\n'
           '        nifedipino_lp: { gen: "Nifedipino de liberación prolongada", pres: "tabletas de liberación prolongada de 30 mg", mg: 30, pm: [30, 60], uni: "tableta", via: "oral", max: 120 },\n')
# 2. Textos (guía de «Hipertensión», guía de «Seguimiento», escalón y alerta del panel)
s = rep(s, OLD, NEW, 4)
s = rep(s, "Embarazo: no se precarga fármaco. Referir a ginecoobstetricia: ", "Embarazo: se precarga labetalol 100 mg c/12 h. Referir a ginecoobstetricia: ")
# 3. Protocolo «hta»
s = rep(s, '          const items = c.embarazo ? [] : [it("losartan", 1, 24, 30)];\n',
           '          const items = c.embarazo ? [it("labetalol", 1, 12, 30, "' + LAB_NOTA + '")] : [it("losartan", 1, 24, 30)];\n')
# 4. «HTA · Seguimiento»: si el embarazo deja el esquema vacío, labetalol
s = rep(s, '          const items = plan.map((p) => htaRxItem(p.key, p.mgDia));\n',
           '          const items = plan.map((p) => htaRxItem(p.key, p.mgDia));\n'
           '          if (c.embarazo && !items.length) items.push({ key: "labetalol", cant: 1, freq: 12, dias: 30, nota: "' + LAB_NOTA + '" });\n')
# 5. Pruebas previas (v1.6.4 y v1.6.7) que esperaban esquema vacío en embarazo
s = rep(s, 'z.items.length === 0 && /Embarazo/.test(z.guide)', 'z.items.length === 1 && z.items[0].key === "labetalol" && /Embarazo/.test(z.guide)')
s = rep(s, '            return h.items.length === 0 && /labetalol de primera línea; nifedipino de liberación prolongada/.test(h.guide) && !h.items.some((x) => x.key === "amlodipino") &&\n'
           '              z.items.length === 0 && /amlodipino no/.test(z.guide) && n.items.length === 1 && n.items[0].key === "losartan";\n',
           '            return h.items.length === 1 && h.items[0].key === "labetalol" && /labetalol de primera línea; nifedipino de liberación prolongada/.test(h.guide) && !h.items.some((x) => x.key === "amlodipino") &&\n'
           '              z.items.length === 1 && z.items[0].key === "labetalol" && /amlodipino no/.test(z.guide) && n.items.length === 1 && n.items[0].key === "losartan";\n')
# 6. Versión y contador
for a, b in [("MG Assist v%s · Tema" % VO, "MG Assist v%s · Tema" % VN), ("MG · v%s</span>" % VO, "MG · v%s</span>" % VN),
             ("<strong>MG Assist v%s</strong>" % VO, "<strong>MG Assist v%s</strong>" % VN), ("Ajustes · MG Assist v%s" % VO, "Ajustes · MG Assist v%s" % VN),
             ('version: "%s", prefix' % VO, 'version: "%s", prefix' % VN),
             ("Autodiagnóstico determinístico (%d pruebas)" % PO, "Autodiagnóstico determinístico (%d pruebas)" % PN),
             ("Ejecutar pruebas (%d)" % PO, "Ejecutar pruebas (%d)" % PN), ("// %d Pruebas Determinísticas Reales" % PO, "// %d Pruebas Determinísticas Reales" % PN)]:
    s = rep(s, a, b)
# 7. Prueba nueva
ancla = '          ["v1.6.7 HTA en embarazo:'
s = rep(s, ancla,
  '          ["v1.6.8 Embarazo (ACOG PB 203): labetalol 100 mg c/12 h = 200 mg/día sin alerta; tope 2,400 mg/día; nifedipino LP tope 120 mg/día sin partir; guía con dosis", () => {\n'
  '            const h = buildProtocolData("hta", { edad: 30, peso: 70, tfg: 100, redflags: 0, embarazo: true }), x = h.items[0];\n'
  '            const ok = validateReceta([x], { embarazo: true, edad: 30 }), alto = validateReceta([{ key: "labetalol", cant: 5, freq: 8, dias: 30, mgTab: 200 }], { edad: 30 }), nif = validateReceta([{ key: "nifedipino_lp", cant: 1, freq: 8, dias: 30, mgTab: 60 }], { edad: 30 });\n'
  '            return x.key === "labetalol" && x.cant === 1 && x.freq === 12 && formatRxItem(x).dailyMg === 200 && ok.length === 0 &&\n'
  '              alto.some((w) => w.includes("Labetalol") && w.includes("2400")) && nif.some((w) => w.includes("120")) && !MG_DRUGS.nifedipino_lp.media &&\n'
  '              /100–200 mg c\\/12 h, máx\\. 2,400 mg\\/día/.test(h.guide) && /30–60 mg c\\/24 h, máx\\. 120 mg\\/día/.test(h.guide);\n'
  '          }],\n' + ancla)
wr(H, s)
w = rd(W)
w = rep(w, "MG Assist v%s (Núcleo" % VO, "MG Assist v%s (Núcleo" % VN)
w = rep(w, 'const CACHE_NAME = "mg-assist-v%s";' % VO, 'const CACHE_NAME = "mg-assist-v%s";' % VN)
wr(W, w)
print("ok mg", VN)
