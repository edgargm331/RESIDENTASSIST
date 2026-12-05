# Recetario v1.21 — catalogo alineado con las dosis canonicas aprobadas (DECISIONES-MEDICO filas 9b, 17, 25 y 29; 5 dic 2026).
import io, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = lambda *a: os.path.join(ROOT, *a)

class Txt:
    def __init__(self, p):
        self.p = p
        with io.open(p, encoding="utf-8", newline="") as f: self.s = f.read()
    def rep(self, viejo, nuevo, veces=1):
        c = self.s.count(viejo)
        assert c == veces, (self.p, viejo[:70], c)
        self.s = self.s.replace(viejo, nuevo)
    def save(self):
        with io.open(self.p, "w", encoding="utf-8", newline="") as f: f.write(self.s)

# ---- 1. Fuente del catalogo
d1 = Txt(P("docs", "recetario-catalogo", "01-dolor-infecciones.md"))
d1.rep("| betalactamico_penicilina | 3 g/día | Ajustar intervalo con TFG < 30 mL/min |",
       "| betalactamico_penicilina | 4 g/día (OMA pediátrica: 2 g por toma; AAP 2013) | Ajustar intervalo con TFG < 30 mL/min |")
d1.rep("| 4,000–6,000 mg/día (POR PRECISAR) | Precaución si forma parenteral", "| 6,000 mg/día | Precaución si forma parenteral")
d1.save()
d2 = Txt(P("docs", "recetario-catalogo", "02-cardio-metabolico-hema.md"))
d2.rep("| estatina | 80 mg/día | No requiere ajuste renal | evitar | evitar | Contraindicada en embarazo y hepatopatía activa; vigilar mialgias y CK |",
       "| estatina | 80 mg/día | Máx. 20 mg/día con TFG < 30 mL/min (KDIGO 2013) | evitar | evitar | Contraindicada en embarazo y hepatopatía activa; vigilar mialgias y CK |")
d2.rep("| estatina | 40 mg/día | Máx. 10 mg/d si TFG < 30 mL/min |",
       "| estatina | 40 mg/día | Máx. 10 mg/día con TFG < 60 mL/min (KDIGO 2013) |")
d2.save()
rd = Txt(P("docs", "recetario-catalogo", "README.md"))
rd.rep("`metocarbamol` (`4–6 g/d`), ", "")
rd.save()

# ---- 2. Regenerar catalogo.js
subprocess.check_call([sys.executable, P("herramientas", "receta", "generar_catalogo.py")], cwd=ROOT)

# ---- 3. App
h = Txt(P("apps", "receta", "index.html"))
h.rep("/* Recetario v1.20 ·", "/* Recetario v1.21 ·")
h.rep('<span class="spec-pill">v1.20</span>', '<span class="spec-pill">v1.21</span>')
h.rep('const VERSION = "1.20";', 'const VERSION = "1.21";')
h.rep("Autodiagnóstico determinístico (98 pruebas)", "Autodiagnóstico determinístico (99 pruebas)")
h.rep("Ejecutar pruebas (98)</button>", "Ejecutar pruebas (99)</button>")
h.rep("/* --------------------------------------------------- 98 Pruebas determinísticas */",
      "/* --------------------------------------------------- 99 Pruebas determinísticas */")
h.rep("""          red.push(`⛔ RENAL (${cat.gen}): contraindicado con TFG ${tfg} (< 30 mL/min).`);
          }
""", """          red.push(`⛔ RENAL (${cat.gen}): contraindicado con TFG ${tfg} (< 30 mL/min).`);
          }
""", 1)
h.rep("""          if (topeMg && mgDia > topeMg && cat.id !== "paracetamol") {""",
"""          if (cat.id === "atorvastatina" && tfg !== null && tfg < 30 && mgDia > 20) {
            red.push(`⛔ RENAL (Atorvastatina): con TFG ${tfg} (< 30 mL/min) máx. 20 mg/día (KDIGO 2013).`);
          }
          if (cat.id === "rosuvastatina" && tfg !== null && tfg < 60 && mgDia > 10) {
            red.push(`⛔ RENAL (Rosuvastatina): con TFG ${tfg} (< 60 mL/min) máx. 10 mg/día (KDIGO 2013).`);
          }
          if (topeMg && mgDia > topeMg && cat.id !== "paracetamol") {""")
h.rep("""        const passCount = res.filter((x) => x.pass).length;""",
"""        t("99. Catálogo alineado a dosis canónicas (v1.21): amoxicilina tope 4 g/día y renal de estatinas (KDIGO 2013)", () => {
          const sob = (r) => r.red.some((x) => /SOBREDOSIS/.test(x));
          const ren = (r, g) => r.red.some((x) => x.indexOf("RENAL (" + g + ")") >= 0);
          const pxT = (n) => normalizePaciente({ nombres: "A", apellidos: "B", tfg: n });
          const am = (f) => evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", mgToma: 2000, freqH: f }], null);
          const at = (n) => evalRecetaAlerts([{ catId: "atorvastatina", gen: "Atorvastatina", mgToma: 40, freqH: 24 }], pxT(n));
          const ro = (n) => evalRecetaAlerts([{ catId: "rosuvastatina", gen: "Rosuvastatina", mgToma: 20, freqH: 24 }], pxT(n));
          return parseTopeMg(CAT_MAP.get("amoxicilina").tope) === 4000 && !sob(am(12)) && sob(am(8)) &&
            ren(at(25), "Atorvastatina") && !ren(at(45), "Atorvastatina") && ren(ro(45), "Rosuvastatina") && !ren(ro(75), "Rosuvastatina");
        });

        const passCount = res.filter((x) => x.pass).length;""")
h.save()

s = Txt(P("apps", "receta", "sw.js"))
s.rep("Recetario v1.20 (", "Recetario v1.21 (")
s.rep('"receta-assist-v1.20"', '"receta-assist-v1.21"')
s.save()
print("OK")
