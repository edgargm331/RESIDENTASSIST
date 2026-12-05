# Recetario v1.13: pendientes clínicos resueltos por el médico (4 dic 2026, por escrito).
# 1) OMA pediátrica: tope de amoxicilina 2,000 mg/toma y 4,000 mg/día (AAP 2013).
# 2) Asma: prednisolona con tope por edad GINA (20 mg/día < 2 años; 30 mg/día 2-5 años; 40 mg/día >= 6 años).
# 3) Faringo en niños: solo prueba positiva (sin cambio de código).
# 4) Lumbalgia adulto: metocarbamol 1,500 mg c/6 h x 3 días.
# Citas: IVU (AAP 2011; GPC SS-027-08, actualización 2021 POR PRECISAR) y piel (IDSA 2014). 85 -> 86 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.12 · Tema Base44", "/* Recetario v1.13 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.12</span>', '<span class="spec-pill">v1.13</span>', 1)
H = rep(H, 'const VERSION = "1.12";', 'const VERSION = "1.13";', 1)
H = rep(H, "Autodiagnóstico determinístico (85 pruebas)", "Autodiagnóstico determinístico (86 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (85)", "Ejecutar pruebas (86)", 1)
H = rep(H, "/* --------------------------------------------------- 85 Pruebas determinísticas */", "/* --------------------------------------------------- 86 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.12", "Recetario v1.13", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.12";', 'const CACHE_NAME = "receta-assist-v1.13";', 1)

# 1) OMA
H = rep(H, 'ped: { mgKgDay: 85, concMg: 500, concMl: 5, maxDoseMg: 1000, maxDayMg: 3000,', 'ped: { mgKgDay: 85, concMg: 500, concMl: 5, maxDoseMg: 2000, maxDayMg: 4000,', 1)
H = rep(H, 'fuente: "Pedi Assist · OMA (AAP 2013; dosis alta de amoxicilina de Pedi Assist)"',
           'fuente: "Pedi Assist · OMA (AAP 2013; dosis alta de amoxicilina de Pedi Assist; tope 2 g por toma, criterio del médico, 4 dic 2026)"', 1)
# 2) Asma
H = rep(H, 'ped: { mgKgDay: 1, concMg: 15, concMl: 5, maxDoseMg: 40, maxDayMg: 60 } }],',
           'ped: { mgKgDay: 1, concMg: 15, concMl: 5, maxDoseMg: 40, maxDayMg: 60, maxPorEdad: [[24, 20], [72, 30]] } }],', 1)
H = rep(H, 'fuente: "Pedi Assist · Asma (GINA 2024)"',
           'fuente: "Pedi Assist · Asma (GINA 2024; prednisolona máx. 20 mg/día < 2 años, 30 mg/día de 2 a 5 años, 40 mg/día desde 6 años)"', 1)
H = rep(H, '''          const d = pedDose(peso, spec);
          let mlToma, mg, dosis;''', '''          if (Array.isArray(p.maxPorEdad) && em !== null) { // v1.13 · tope por edad (GINA)
            const r = p.maxPorEdad.find((par) => em < par[0]);
            if (r) { spec.maxDoseMg = Math.min(spec.maxDoseMg || Infinity, r[1]); spec.maxDayMg = Math.min(spec.maxDayMg || Infinity, r[1]); }
          }
          const d = pedDose(peso, spec);
          let mlToma, mg, dosis;''', 1)
# Citas
H = rep(H, 'fuente: "Pedi Assist · IVU (guía POR PRECISAR)"', 'fuente: "Pedi Assist · IVU (AAP 2011; GPC SS-027-08, actualización 2021 POR PRECISAR)"', 1)
H = rep(H, 'fuente: "Pedi Assist · Piel y tejidos blandos (guía POR PRECISAR)"', 'fuente: "Pedi Assist · Piel y tejidos blandos (IDSA 2014)"', 1)
# 4) Metocarbamol
H = rep(H, 'dosis de metocarbamol POR PRECISAR)",', 'metocarbamol 1,500 mg c/6 h los primeros 3 días: criterio del médico, 4 dic 2026)",', 1)
H = rep(H, '{ catId: "metocarbamol", pres: "tabletas de 500 mg", via: "oral", dosis: "1 tableta (500 mg)", uni: 1, mgToma: 500, freqH: 8, dias: 3,',
           '{ catId: "metocarbamol", pres: "tabletas de 500 mg", via: "oral", dosis: "3 tabletas (1,500 mg)", uni: 3, mgToma: 1500, freqH: 6, dias: 3,', 1)

# Prueba 83 ajustada al nuevo tope y prueba 86
H = rep(H, 't("83. Pediatría: OMA con 40 kg topa a 1000 mg/toma;', 't("83. Pediatría: OMA con 60 kg topa a 2000 mg/toma (40 kg = 1700 mg);', 1)
H = rep(H, '          const o40 = tplPedMaterializar(O, 40, 36), o10 = tplPedMaterializar(O, 10, 12);',
           '          const o40 = tplPedMaterializar(O, 60, 36), o10 = tplPedMaterializar(O, 10, 12), o4 = tplPedMaterializar(O, 40, 36);', 1)
H = rep(H, '          return o40.items[0].mgToma === 1000 && /tope aplicado/.test(o40.items[0].ind) && o40.items[0].dias === 7 && o10.items[0].dias === 10 &&',
           '          return o40.items[0].mgToma === 2000 && /tope aplicado/.test(o40.items[0].ind) && o40.items[0].dias === 7 && o10.items[0].dias === 10 &&\n            o4.items[0].mgToma === 1700 && !/tope aplicado/.test(o4.items[0].ind) &&', 1)
H = rep(H, '''
        const passCount = res.filter((x) => x.pass).length;''', '''
        t("86. Pendientes del médico: prednisolona con tope GINA por edad, OMA tope 2 g, metocarbamol 1,500 mg c/6 h y citas de IVU/piel (v1.13)", () => {
          const A = RX_PLANTILLAS_PED.find((x) => x.id === "ped_asma"), P = (id) => RX_PLANTILLAS_PED.find((x) => x.id === id);
          const pred = (kg, m) => tplPedMaterializar(A, kg, m).items.find((i) => i.catId === "prednisolona").mgToma;
          const met = RX_PLANTILLAS.find((x) => x.id === "lumbalgia").items.find((i) => i.catId === "metocarbamol");
          return pred(35, 23) <= 20 && pred(35, 23) > 19 && pred(35, 24) <= 30 && pred(35, 24) > 29 && pred(35, 71) <= 30 && pred(35, 72) > 30 && pred(50, 96) <= 40 && pred(50, 96) > 30 && Math.abs(pred(10, 18) - 10) < 0.5 &&
            met.mgToma === 1500 && met.freqH === 6 && met.dias === 3 && tplCant(met) === 36 &&
            /AAP 2011/.test(P("ped_ivu").fuente) && /IDSA 2014/.test(P("ped_piel").fuente) && !/POR PRECISAR/.test(RX_PLANTILLAS.find((x) => x.id === "lumbalgia").fuente);
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.13")
