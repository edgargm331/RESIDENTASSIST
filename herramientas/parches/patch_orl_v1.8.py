# ORL v1.7 -> v1.8: reducción de prednisona en hipoacusia súbita neurosensorial.
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 40 (6 dic 2026).
# 1 mg/kg/día (máx. 60 mg) días 1–10; después bajar 10 mg cada 2 días hasta suspender (AAO-HNSF 2019, esquema de ejemplo).
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "orl", "index.html"); W = os.path.join(ROOT, "apps", "orl", "sw.js")
s = rd(H)
# 1. Función pura de la reducción
s = rep(s, "      function hsnDosis(peso) {\n",
  "      // v1.8 · Reducción tras 10 días a dosis plena: bajar 10 mg cada 2 días hasta suspender (DECISIONES-MEDICO fila 40; AAO-HNSF 2019).\n"
  "      function hsnReduccion(dosis) { const out = []; if (!Number.isFinite(dosis)) return out; for (let m = dosis - 10; m > 0; m -= 10) out.push(m); return out; }\n"
  "      function hsnDosis(peso) {\n")
# 2. Guía, receta y tarjeta de referencia
s = rep(s, 'por 7–14 días (se usa 10) = " + dosis + " mg/día, más reducción gradual en un periodo similar (AAO-HNSF 2019); el esquema exacto de reducción queda POR PRECISAR para el médico.',
           'por 10 días = " + dosis + " mg/día; después bajar 10 mg cada 2 días hasta suspender (" + red.join(", ") + " mg), " + (10 + red.length * 2) + " días en total (AAO-HNSF 2019, esquema de ejemplo; IMSS-416-10 usa 10–20 días; DECISIONES-MEDICO fila 40).')
s = rep(s, '        let g = "PROTOCOLO: HIPOACUSIA SÚBITA NEUROSENSORIAL\\n";\n',
           '        const red = hsnReduccion(dosis);\n        let g = "PROTOCOLO: HIPOACUSIA SÚBITA NEUROSENSORIAL\\n";\n')
s = rep(s, '        d.items = [it("prednisona", dosis / 5, 24, 10, "dosis de " + dosis + " mg una vez al día por la mañana, con alimentos; 7–14 días y luego reducción gradual (esquema POR PRECISAR del médico)")];\n',
           '        d.items = [it("prednisona", dosis / 5, 24, 10, "días 1–10: " + dosis + " mg una vez al día por la mañana, con alimentos")]\n'
           '          .concat(red.map((m, i) => it("prednisona", m / 5, 24, 2, "reducción, días " + (11 + i * 2) + "–" + (12 + i * 2) + ": " + m + " mg al día por la mañana")));\n')
s = rep(s, "7–14 días (se usa 10 días en el protocolo), más reducción gradual en un periodo similar (AAO-HNSF 2019); el esquema exacto de reducción queda POR PRECISAR para el médico.",
           "10 días a dosis plena y después bajar 10 mg cada 2 días hasta suspender (con 60 mg: 50, 40, 30, 20 y 10; unos 20 días en total; AAO-HNSF 2019, esquema de ejemplo; IMSS-416-10 usa 10–20 días).")
# 3. Prueba existente reemplazada + prueba nueva
a = s.index('          ["Hipoacusia súbita: sin peso se bloquea la receta; con peso 1 mg/kg (máx. 60) y reducción gradual POR PRECISAR"')
b = s.index("          }],\n", a) + len("          }],\n")
s = s[:a] + (
  '          ["Hipoacusia súbita: sin peso se bloquea la receta; con peso 1 mg/kg (máx. 60) 10 días y reducción de 10 mg cada 2 días", () => {\n'
  '            const a = buildProtocolData("hsn", { edad: 50, hsnNs: true }), b = buildProtocolData("hsn", { edad: 50, peso: 50, hsnNs: true });\n'
  '            return a.blocked === true && a.items.length === 0 && hsnDosis(NaN) === null && !b.blocked && b.items[0].cant * 5 === 50 && b.items[0].dias === 10 && b.guide.indexOf("bajar 10 mg cada 2 días") !== -1 && b.guide.indexOf("esquema exacto de reducción queda POR PRECISAR") === -1;\n'
  '          }],\n'
  '          ["v1.8 Reducción (fila 40): 60 mg → 50, 40, 30, 20, 10 (2 días c/u, 20 días); 45 mg → 35, 25, 15, 5; tope 60 con 90 kg", () => {\n'
  '            const r = buildProtocolData("hsn", { edad: 50, peso: 90, hsnNs: true }), mg = r.items.map((x) => x.cant * 5), dias = r.items.map((x) => x.dias);\n'
  '            return mg.join() === "60,50,40,30,20,10" && dias.join() === "10,2,2,2,2,2" && /20 días en total/.test(r.guide) && hsnReduccion(45).join() === "35,25,15,5" && hsnReduccion(10).length === 0 && r.items[5].nota.indexOf("días 19–20") !== -1;\n'
  '          }],\n') + s[b:]
# 4. Versión y contador
for x, y in [('ORL Assist v1.7 · Tema "Base44"', 'ORL Assist v1.8 · Tema "Base44"'), ("ORL · v1.7</span>", "ORL · v1.8</span>"), ("<strong>ORL Assist v1.7</strong>", "<strong>ORL Assist v1.8</strong>"),
             ("Ajustes · ORL Assist v1.7", "Ajustes · ORL Assist v1.8"), ('version: "1.7", prefix', 'version: "1.8", prefix'),
             ("Autodiagnóstico determinístico (73 pruebas)", "Autodiagnóstico determinístico (74 pruebas)"), ("Ejecutar pruebas (73)", "Ejecutar pruebas (74)"),
             ("// 73 Pruebas Determinísticas Reales", "// 74 Pruebas Determinísticas Reales")]:
    s = rep(s, x, y)
wr(H, s)
w = rd(W)
w = rep(w, "ORL Assist v1.7 (Núcleo", "ORL Assist v1.8 (Núcleo")
w = rep(w, 'const CACHE_NAME = "orl-assist-v1.7";', 'const CACHE_NAME = "orl-assist-v1.8";')
wr(W, w)
print("ok orl v1.8")
