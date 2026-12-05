# MG Assist v1.6.4 -> v1.6.5: aviso Beers 2023 para metocarbamol >= 65 anios (DECISIONES-MEDICO fila 28)
import io
BASE = r"C:\Users\52445\residentassist\apps\mg"
def patch(path, reps):
    with io.open(path, "r", encoding="utf-8", newline="") as f: s = f.read()
    for viejo, nuevo, veces in reps:
        n = s.count(viejo)
        assert n == veces, (path, viejo[:60], n, veces)
        s = s.replace(viejo, nuevo)
    with io.open(path, "w", encoding="utf-8", newline="") as f: f.write(s)

H = [
 ('MG Assist v1.6.4 · Tema "Base44"', 'MG Assist v1.6.5 · Tema "Base44"', 1),
 ('MG · v1.6.4</span>', 'MG · v1.6.5</span>', 1),
 ('<strong>MG Assist v1.6.4</strong>', '<strong>MG Assist v1.6.5</strong>', 1),
 ('Ajustes · MG Assist v1.6.4', 'Ajustes · MG Assist v1.6.5', 1),
 ('version: "1.6.4"', 'version: "1.6.5"', 1),
 ('(99 pruebas)', '(100 pruebas)', 1),
 ('Ejecutar pruebas (99)', 'Ejecutar pruebas (100)', 1),
 ('& 99 PRUEBAS', '& 100 PRUEBAS', 1),
 ('// 99 Pruebas Determinísticas', '// 100 Pruebas Determinísticas', 1),
 ('via: "oral", max: 6000 },\n'.replace("\n",""), 'via: "oral", max: 6000, beers: "relajante muscular con efecto anticolinérgico y sedante, riesgo de caídas y fracturas; evitar si es posible (AGS Beers 2023)" },', 0),
]
# metocarbamol: ancla exacta
H[-1] = ('metocarbamol: { gen: "Metocarbamol", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 6000 }',
         'metocarbamol: { gen: "Metocarbamol", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 6000, beers: "relajante muscular con efecto anticolinérgico y sedante, riesgo de caídas y fracturas; evitar si es posible (AGS Beers 2023)" }', 1)
H += [
 ('fx.dailyMg > d.tfgAviso.max) warns.push("⚠️ " + d.gen + ": " + d.tfgAviso.txt + ".");',
  'fx.dailyMg > d.tfgAviso.max) warns.push("⚠️ " + d.gen + ": " + d.tfgAviso.txt + ".");\n          if (d.beers && Number.isFinite(ctx.edad) && ctx.edad >= 65) warns.push("⚠️ BEERS 2023 (≥ 65 años): " + d.gen + ": " + d.beers + ".");', 1),
 ('          ["Controlado (tramadol) usa cantidad en letra"',
  '          ["v1.6.5 Beers 2023: metocarbamol a ≥ 65 años avisa («⚠️ BEERS», sin «⛔») y a 40 años no", () => { const it = [{ key: "metocarbamol", cant: 3, freq: 6, dias: 3 }]; const a = validateReceta(it, { edad: 70 }), b = validateReceta(it, { edad: 40 }); return a.some((w) => w.includes("BEERS")) && !a.some((w) => w.startsWith("⛔")) && !b.some((w) => w.includes("BEERS")); }],\n          ["Controlado (tramadol) usa cantidad en letra"', 1),
]
patch(BASE + r"\index.html", H)
patch(BASE + r"\sw.js", [('"mg-assist-v1.6.4"', '"mg-assist-v1.6.5"', 1)])
print("OK")
