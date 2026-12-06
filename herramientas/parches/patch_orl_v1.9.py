# ORL v1.8 -> v1.9: parálisis de Bell en menores de 16 años.
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 41 (6 dic 2026).
# Decisión individual con los padres (AAO-HNSF 2013). Si se decide tratar en las primeras 72 h: prednisona 1 mg/kg/día,
# máx. 50 mg, × 10 días, sin reducción (dosis del ensayo BellPIC, Neurology 2022, no concluyente).
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "orl", "index.html"); W = os.path.join(ROOT, "apps", "orl", "sw.js")
s = rd(H)
# 1. Casilla y lectura
s = rep(s, '<label class="check-pill"><input type="checkbox" id="rx-bell-antiv" /> Agregar antiviral (con esteroide, inicio &le; 72 h)</label>',
           '<label class="check-pill"><input type="checkbox" id="rx-bell-antiv" /> Agregar antiviral (con esteroide, inicio &le; 72 h)</label>\n'
           '              <label class="check-pill"><input type="checkbox" id="rx-bell-ped" /> Menor de 16 años: se decidió con los padres dar esteroide</label>')
s = rep(s, 'bellAntiv: $("rx-bell-antiv").checked,', 'bellAntiv: $("rx-bell-antiv").checked, bellPed: $("rx-bell-ped").checked,')
s = rep(s, '"rx-bell-72", "rx-bell-antiv", "rx-bell-roja",', '"rx-bell-72", "rx-bell-antiv", "rx-bell-ped", "rx-bell-roja",')
# 2. Función pura y rama pediátrica
s = rep(s, "      function hsnDosis(peso) {\n",
  "      // v1.9 · Bell < 16 años si se decide tratar: prednisona 1 mg/kg/día, máx. 50 mg (BellPIC, Neurology 2022; DECISIONES-MEDICO fila 41). Múltiplos de 5 mg.\n"
  "      function bellPedDosis(peso) { if (!Number.isFinite(peso) || peso <= 0) return null; return Math.min(50, Math.max(5, Math.round(peso / 5) * 5)); }\n"
  "      function hsnDosis(peso) {\n")
s = rep(s, '            g += "• Menor de 16 años: la evidencia del esteroide es insuficiente en la guía; decisión individual con pediatría u ORL (dosis POR PRECISAR). Protección ocular y seguimiento.\\n";\n',
  '            g += "• Menor de 16 años: decisión individual con los padres (AAO-HNSF 2013); el único ensayo pediátrico grande (BellPIC, Neurology 2022) no fue concluyente. Protección ocular y seguimiento.\\n";\n'
  '            if (c.bellPed && c.bell72) {\n'
  '              const pd = bellPedDosis(c.peso);\n'
  '              if (pd === null) return stop("⛔ Captura el peso (kg): en menores de 16 años la prednisona es 1 mg/kg/día (máx. 50 mg).");\n'
  '              g += "• Se decidió tratar (primeras 72 h): prednisona 1 mg/kg/día VO en una toma = " + pd + " mg/día por 10 días (máx. 50 mg/día), sin reducción gradual, por la mañana con alimentos (dosis del ensayo BellPIC). Prednisolona en solución: disponibilidad en México POR PRECISAR.\\n";\n'
  '              d.items.push(it("prednisona", pd / 5, 24, 10, pd + " mg en una toma por la mañana, con alimentos"));\n'
  '            } else if (c.bellPed) g += "• Pasadas las 72 h no se indica esteroide en el menor.\\n";\n')
# 3. Prueba nueva
ancla = '          ["Bell: datos de no ser Bell típica bloquean el esteroide"'
s = rep(s, ancla,
  '          ["v1.9 Bell < 16 años (fila 41): sin casilla no se receta; con casilla y ≤ 72 h 1 mg/kg máx. 50 × 10 d; sin peso bloquea; fuera de 72 h no se receta", () => {\n'
  '            const n = buildProtocolData("bell", { edad: 10, peso: 30, bell72: true }), t = buildProtocolData("bell", { edad: 10, peso: 32, bell72: true, bellPed: true }), g = buildProtocolData("bell", { edad: 15, peso: 70, bell72: true, bellPed: true });\n'
  '            const sp = buildProtocolData("bell", { edad: 10, bell72: true, bellPed: true }), late = buildProtocolData("bell", { edad: 10, peso: 30, bellPed: true });\n'
  '            return !n.items.some((x) => x.key === "prednisona") && t.items[0].key === "prednisona" && t.items[0].cant * 5 === 30 && t.items[0].dias === 10 && g.items[0].cant * 5 === 50 && sp.blocked === true && !late.items.some((x) => x.key === "prednisona") && bellPedDosis(8) === 10 && /BellPIC/.test(t.guide);\n'
  '          }],\n' + ancla)
# 4. Versión y contador
for x, y in [('ORL Assist v1.8 · Tema "Base44"', 'ORL Assist v1.9 · Tema "Base44"'), ("ORL · v1.8</span>", "ORL · v1.9</span>"), ("<strong>ORL Assist v1.8</strong>", "<strong>ORL Assist v1.9</strong>"),
             ("Ajustes · ORL Assist v1.8", "Ajustes · ORL Assist v1.9"), ('version: "1.8", prefix', 'version: "1.9", prefix'),
             ("Autodiagnóstico determinístico (74 pruebas)", "Autodiagnóstico determinístico (75 pruebas)"), ("Ejecutar pruebas (74)", "Ejecutar pruebas (75)"),
             ("// 74 Pruebas Determinísticas Reales", "// 75 Pruebas Determinísticas Reales")]:
    s = rep(s, x, y)
wr(H, s)
w = rd(W)
w = rep(w, "ORL Assist v1.8 (Núcleo", "ORL Assist v1.9 (Núcleo")
w = rep(w, 'const CACHE_NAME = "orl-assist-v1.8";', 'const CACHE_NAME = "orl-assist-v1.9";')
wr(W, w)
print("ok orl v1.9")
