import io
base = "C:/Users/52445/residentassist/apps/uci/"
def edit(fn, reps):
    s = io.open(base + fn, encoding="utf-8").read()
    for viejo, nuevo, veces in reps:
        assert s.count(viejo) == veces, (fn, viejo[:50], s.count(viejo))
        s = s.replace(viejo, nuevo)
    io.open(base + fn, "w", encoding="utf-8", newline="").write(s)

TEST = '''          ["Midazolam y fentanilo: rangos de Urg (0.02–0.15 mg/kg/h; 0.5–3 mcg/kg/h) y sin POR PRECISAR", () => {
            const m = UCI_INFUSIONES.midaz, f = UCI_INFUSIONES.fenta, fu = UCI_TOPICS.inf.fuente;
            return m.min === 0.02 && m.max === 0.15 && f.min === 0.5 && f.max === 3.0 && m.nota.indexOf("POR PRECISAR") === -1 && f.nota.indexOf("POR PRECISAR") === -1 && fu.indexOf("midazolam y fentanilo en UCI: POR PRECISAR") === -1 && fu.indexOf("5 dic 2026") !== -1 && fu.indexOf("0.02–0.1 y 0.7–10") !== -1;
          }],
        ];
        let ok = 0; const fails = [];'''

edit("index.html", [
  ("UCI Assist v1.0 · Tema", "UCI Assist v1.1 · Tema", 1),
  ('UCI · v1.0</span>', 'UCI · v1.1</span>', 1),
  ("<strong>UCI Assist v1.0</strong>", "<strong>UCI Assist v1.1</strong>", 1),
  ("Ajustes · UCI Assist v1.0", "Ajustes · UCI Assist v1.1", 1),
  ('version: "1.0", prefix', 'version: "1.1", prefix', 1),
  ("(75 pruebas)", "(76 pruebas)", 1),
  ("Ejecutar pruebas (75)", "Ejecutar pruebas (76)", 1),
  ("& 75 PRUEBAS", "& 76 PRUEBAS", 1),
  ("// 75 pruebas determinísticas", "// 76 pruebas determinísticas", 1),
  ("rango de midazolam y fentanilo en UCI: POR PRECISAR.", "rangos de midazolam (0.02–0.15 mg/kg/h) y fentanilo (0.5–3 mcg/kg/h): rangos de Urg Assist; criterio del médico, 5 dic 2026 (PAD 2013 usa 0.02–0.1 y 0.7–10).", 1),
  (" Rango en UCI: POR PRECISAR.", " Rango de Urg Assist (criterio del médico, 5 dic 2026).", 2),
  ("]\n        ];\n        let ok = 0; const fails = [];", "],\n" + TEST, 1),
])
edit("sw.js", [
  ("UCI Assist v1.0", "UCI Assist v1.1", 1),
  ('"uci-assist-v1.0"', '"uci-assist-v1.1"', 1),
])
