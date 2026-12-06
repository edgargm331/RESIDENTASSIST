# Oftalmo v1.7 -> v1.8: acetazolamida sin «POR PRECISAR» (cierre angular agudo).
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 42 (6 dic 2026).
# Adulto sin cambio (ficha FDA 2026); renal PDR/Aronoff; pediatría BNFc 2024-25 (máx. 750 mg/día); embarazo: evitar en el 1.er trimestre.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "oftalmo", "index.html"); W = os.path.join(ROOT, "apps", "oftalmo", "sw.js")
s = rd(H)
# 1. Catálogo
a = s.index('        acetazolamida: { gen: "Acetazolamida",'); b = s.index("\n", a) + 1
s = s[:a] + ('        acetazolamida: { gen: "Acetazolamida", pres: "tabletas de 250 mg (VO, vía principal) / frasco ámpula de 500 mg IV (disponibilidad en México por confirmar)", '
             'dosis: "500 mg VO (o IV) una vez; después 250 mg VO c/6 h. El día 1 suma hasta 1,250 mg; desde el día 2, tope 1,000 mg/24 h (ficha FDA 2026: más de 1 g/24 h no da mayor efecto)", '
             'max: "1,250 mg el día 1; 1,000 mg/24 h desde el día 2", maxMg: 1000, '
             'ped: "2.5 mg/kg 2–3 veces al día al inicio; luego 5–7 mg/kg 2–3 veces al día; máx. 750 mg/día. De 12 a 17 años: 250 mg 2–4 veces al día (BNFc 2024-25; texto original POR PRECISAR)", '
             'renal: "TFG 10–50 mL/min: c/12 h; TFG < 10: evitar (PDR; Aronoff). Contraindicada con alergia a sulfonamidas, hepatopatía grave, hipopotasemia o acidosis hiperclorémica", rx: false },\n') + s[b:]
# 2. Avisos por paciente
s = rep(s, 'w.push("⚠️ RENAL: con TFG de 10 a 50 mL/min espaciar la acetazolamida a c/12 h (POR PRECISAR).");',
           'w.push("⚠️ RENAL: con TFG de 10 a 50 mL/min espaciar la acetazolamida a c/12 h (PDR; Aronoff).");')
s = rep(s, 'if (ctx.embarazo) w.push("⚠️ EMBARAZO: acetazolamida con cautela; valorar riesgo-beneficio (POR PRECISAR).");',
           'if (ctx.embarazo) w.push("⚠️ EMBARAZO: evitar la acetazolamida en el 1.er trimestre salvo beneficio claro (teratógena en animales; ficha FDA).");')
# 3. Prueba existente actualizada + prueba nueva
a = s.index('          ["Acetazolamida: día 1 hasta 1,250 mg y tope 1,000 mg/24 h;'); b = s.index("\n", a) + 1
s = s[:a] + (
  '          ["Acetazolamida: día 1 hasta 1,250 mg y tope 1,000 mg/24 h; ⛔ con hepatopatía grave, hipopotasemia o acidosis; pediatría máx. 750 mg/día", () => OFT_DRUGS.acetazolamida.dosis.indexOf("1,250 mg") !== -1 && OFT_DRUGS.acetazolamida.dosis.indexOf("1,000 mg/24 h") !== -1 && OFT_DRUGS.acetazolamida.ped.indexOf("máx. 750 mg/día") !== -1 && ["hepato", "hipok", "acidosis"].every((k) => { const c = {}; c[k] = true; return validateDoses(["acetazolamida"], c).some((w) => w.indexOf("⛔") === 0); })],\n'
  '          ["v1.8 Acetazolamida (fila 42): adulto y renal sin «POR PRECISAR» con cita; niños 2.5 → 5–7 mg/kg 2–3 veces al día (máx. 750; ya no 20–40 mg/kg); embarazo: evitar en el 1.er trimestre", () => { const d = OFT_DRUGS.acetazolamida, r = validateDoses(["acetazolamida"], { tfg: 30 }).join(" "), e = validateDoses(["acetazolamida"], { embarazo: true }).join(" ");\n'
  '            return d.dosis.indexOf("POR PRECISAR") === -1 && d.max.indexOf("POR PRECISAR") === -1 && /ficha FDA 2026/.test(d.dosis) && d.renal.indexOf("POR PRECISAR") === -1 && /Aronoff/.test(d.renal) && d.ped.indexOf("20–40") === -1 && d.ped.indexOf("2.5 mg/kg") !== -1 && d.ped.indexOf("5–7 mg/kg") !== -1 && d.maxMg === 1000 && /Aronoff/.test(r) && r.indexOf("POR PRECISAR") === -1 && /1\\.er trimestre/.test(e) && e.indexOf("POR PRECISAR") === -1 && /vía principal/.test(d.pres); }],\n') + s[b:]
# 4. Versión y contador
for x, y in [('Oftalmo Assist v1.7 · Tema "Base44"', 'Oftalmo Assist v1.8 · Tema "Base44"'), ('<span class="spec-pill">v1.7</span>', '<span class="spec-pill">v1.8</span>'),
             ("<strong>Oftalmo Assist v1.7</strong>", "<strong>Oftalmo Assist v1.8</strong>"), ("Ajustes · Oftalmo Assist v1.7", "Ajustes · Oftalmo Assist v1.8"),
             ('version: "1.7", prefix: "ra_v1_"', 'version: "1.8", prefix: "ra_v1_"'),
             ("Autodiagnóstico determinístico (71 pruebas)</h4>", "Autodiagnóstico determinístico (72 pruebas)</h4>"), ("// Autodiagnóstico determinístico (71 pruebas reales)", "// Autodiagnóstico determinístico (72 pruebas reales)"),
             ("Ejecutar pruebas (71)", "Ejecutar pruebas (72)"), ("& 71 PRUEBAS", "& 72 PRUEBAS"),
             ('["Versión 1.7 y contador de pruebas coherente', '["Versión 1.8 y contador de pruebas coherente'),
             ('return APP_META.version === "1.7" && APP_META.id === "oftalmo-assist"', 'return APP_META.version === "1.8" && APP_META.id === "oftalmo-assist"'),
             ('$("cfg-title").textContent.indexOf("v1.7") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.7") !== -1',
              '$("cfg-title").textContent.indexOf("v1.8") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.8") !== -1')]:
    s = rep(s, x, y)
wr(H, s)
w = rd(W)
w = rep(w, "Oftalmo Assist v1.7 (Núcleo", "Oftalmo Assist v1.8 (Núcleo")
w = rep(w, 'const CACHE_NAME = "oftalmo-assist-v1.7";', 'const CACHE_NAME = "oftalmo-assist-v1.8";')
wr(W, w)
print("ok oftalmo v1.8")
