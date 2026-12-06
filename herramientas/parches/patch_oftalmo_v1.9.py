# Oftalmo v1.8 -> v1.9: manitol 20 % sin «POR PRECISAR» (cierre angular agudo).
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 43 (6 dic 2026).
# Adulto 1.5 g/kg en >= 30 min (ficha FDA: 1.5–2 g/kg), tope 2 g/kg; niños 1–2 g/kg en 30–60 min;
# se conservan los bloqueos propios (TFG < 30, IC) y se agrega sangrado intracraneal activo (ficha FDA).
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "oftalmo", "index.html"); W = os.path.join(ROOT, "apps", "oftalmo", "sw.js")
s = rd(H)
# 1. Catálogo
a = s.index('        manitol: { gen: "Manitol 20 %",'); b = s.index("\n", a) + 1
s = s[:a] + ('        manitol: { gen: "Manitol 20 %", pres: "solución IV (frasco de 250 mL = 50 g)", '
             'dosis: "Adulto: 1.5 g/kg IV en 30 min o más como dosis inicial (ficha FDA: 1.5–2 g/kg); manitol 20 %: 5 mL por g", '
             'max: "2 g/kg por dosis (10 mL/kg)", maxMg: null, '
             'ped: "1–2 g/kg IV en 30–60 min, tope 2 g/kg; en menores de 2 años hay más riesgo de alteraciones de líquidos y electrolitos (ficha FDA)", '
             'renal: "Bloqueado con TFG < 30 mL/min o anuria (regla de la app; la ficha FDA no da corte de TFG), insuficiencia cardiaca, edema pulmonar, deshidratación o sangrado intracraneal activo", rx: false },\n') + s[b:]
# 2. Casilla nueva, lectura y escucha
s = rep(s, '<label class="check-pill danger-pill"><input type="checkbox" id="rx-deshid" /> Deshidratación o anuria</label>\n',
           '<label class="check-pill danger-pill"><input type="checkbox" id="rx-deshid" /> Deshidratación o anuria</label>\n'
           '              <label class="check-pill danger-pill"><input type="checkbox" id="rx-hic" /> Sangrado intracraneal activo</label>\n')
s = rep(s, 'deshid: $("rx-deshid").checked,', 'deshid: $("rx-deshid").checked, hic: $("rx-hic").checked,')
s = rep(s, '"rx-ic", "rx-deshid", "rx-hipok",', '"rx-ic", "rx-deshid", "rx-hic", "rx-hipok",')
# 3. Avisos
s = rep(s, '          if (tfg < 30) w.push("⛔ RENAL: manitol contraindicado con TFG < 30 mL/min.");\n',
           '          if (ctx.hic) w.push("⛔ NEURO: manitol contraindicado con sangrado intracraneal activo (ficha FDA).");\n'
           '          if (tfg < 30) w.push("⛔ RENAL: manitol bloqueado con TFG < 30 mL/min (regla de la app; vigilar función renal y suspender si empeora).");\n')
# 4. Cálculo con el peso
s = rep(s, '          const m1 = manitolMl(c.peso, 1), m2 = manitolMl(c.peso, 2);\n'
           '          lines.push("• Manitol 20 % para " + c.peso + " kg: 1 g/kg = " + m1.g + " g (" + m1.ml + " mL); 2 g/kg = " + m2.g + " g (" + m2.ml + " mL), en 30–45 min (dosis inicial POR PRECISAR).");\n',
           '          const m1 = manitolMl(c.peso, 1), m15 = manitolMl(c.peso, 1.5), m2 = manitolMl(c.peso, 2);\n'
           '          if (isPed) lines.push("• Manitol 20 % para " + c.peso + " kg (pediátrico): 1 g/kg = " + m1.g + " g (" + m1.ml + " mL) a 2 g/kg = " + m2.g + " g (" + m2.ml + " mL), en 30–60 min; tope 2 g/kg.");\n'
           '          else lines.push("• Manitol 20 % para " + c.peso + " kg: dosis inicial 1.5 g/kg = " + m15.g + " g (" + m15.ml + " mL) en 30 min o más; tope 2 g/kg = " + m2.g + " g (" + m2.ml + " mL).");\n')
# 5. Prueba existente actualizada + prueba nueva
a = s.index('          ["Manitol 20 %: 5 mL por g con el peso'); b = s.index("\n", a) + 1
s = s[:a] + (
  '          ["Manitol 20 %: 5 mL por g con el peso (70 kg: 1.5 g/kg = 105 g = 525 mL; 2 g/kg = 140 g = 700 mL), ⛔ con IC, deshidratación o TFG < 30", () => manitolMl(70, 1).ml === 350 && manitolMl(70, 2).g === 140 && manitolMl(70, 2).ml === 700 && manitolMl(0, 1) === null && buildProtocolData("glaucoma", { peso: 70 }).guide.indexOf("525 mL") !== -1 && validateDoses(["manitol"], { ic: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { deshid: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { tfg: 20 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { tfg: 90 }).length === 0],\n'
  '          ["v1.9 Manitol (fila 43): adulto 1.5 g/kg en ≥ 30 min sin «POR PRECISAR»; niños 1–2 g/kg en 30–60 min; ⛔ con sangrado intracraneal activo", () => { const d = OFT_DRUGS.manitol, ad = buildProtocolData("glaucoma", { peso: 70, edad: 40 }).guide, pd = buildProtocolData("glaucoma", { peso: 20, edad: 8 }).guide;\n'
  '            return d.dosis.indexOf("POR PRECISAR") === -1 && d.ped.indexOf("POR PRECISAR") === -1 && /1\\.5 g\\/kg/.test(d.dosis) && /1–2 g\\/kg/.test(d.ped) && manitolMl(70, 1.5).g === 105 && manitolMl(70, 1.5).ml === 525 && ad.indexOf("105 g (525 mL)") !== -1 && ad.indexOf("dosis inicial POR PRECISAR") === -1 && pd.indexOf("20 g (100 mL) a 2 g/kg = 40 g (200 mL), en 30–60 min") !== -1 && validateDoses(["manitol"], { hic: true }).some((w) => w.indexOf("⛔ NEURO") === 0) && !!$("rx-hic"); }],\n') + s[b:]
# 6. Versión y contador
for x, y in [('Oftalmo Assist v1.8 · Tema "Base44"', 'Oftalmo Assist v1.9 · Tema "Base44"'), ('<span class="spec-pill">v1.8</span>', '<span class="spec-pill">v1.9</span>'),
             ("<strong>Oftalmo Assist v1.8</strong>", "<strong>Oftalmo Assist v1.9</strong>"), ("Ajustes · Oftalmo Assist v1.8", "Ajustes · Oftalmo Assist v1.9"),
             ('version: "1.8", prefix: "ra_v1_"', 'version: "1.9", prefix: "ra_v1_"'),
             ("Autodiagnóstico determinístico (72 pruebas)</h4>", "Autodiagnóstico determinístico (73 pruebas)</h4>"), ("// Autodiagnóstico determinístico (72 pruebas reales)", "// Autodiagnóstico determinístico (73 pruebas reales)"),
             ("Ejecutar pruebas (72)", "Ejecutar pruebas (73)"), ("& 72 PRUEBAS", "& 73 PRUEBAS"),
             ('["Versión 1.8 y contador de pruebas coherente', '["Versión 1.9 y contador de pruebas coherente'),
             ('return APP_META.version === "1.8" && APP_META.id === "oftalmo-assist"', 'return APP_META.version === "1.9" && APP_META.id === "oftalmo-assist"'),
             ('$("cfg-title").textContent.indexOf("v1.8") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.8") !== -1',
              '$("cfg-title").textContent.indexOf("v1.9") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.9") !== -1')]:
    s = rep(s, x, y)
wr(H, s)
w = rd(W)
w = rep(w, "Oftalmo Assist v1.8 (Núcleo", "Oftalmo Assist v1.9 (Núcleo")
w = rep(w, 'const CACHE_NAME = "oftalmo-assist-v1.8";', 'const CACHE_NAME = "oftalmo-assist-v1.9";')
wr(W, w)
print("ok oftalmo v1.9")
