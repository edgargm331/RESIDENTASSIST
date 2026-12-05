# Fase 1 · correcciones de la revisión (arquitecto + auditor clínico, 5 dic 2026), sobre Recetario v1.21 y TyO v66 sin publicar.
# - Recetario: el tope de alerta de amoxicilina de 4 g/día aplica solo a < 18 años (fila 25 es pediátrica); adulto conserva 3 g/día.
# - Recetario: metocarbamol conserva «4,000–6,000 mg/día (POR PRECISAR)» (el tope general no tiene fila de aprobación).
# - Recetario: atribución del umbral de atorvastatina (KDIGO 2013 da 20 mg en G3a–G5; < 30 es criterio del médico, fila 17).
# - TyO: comentario del catálogo y prueba 81 menos frágil (en los dos repos).
# - Textos: 402 → 403 genéricos; comentario de MG sw.js.
import io, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TYO = os.path.join(os.path.dirname(ROOT), "tyoassist")
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
def edit(p, pares):
    s = rd(p)
    for a, b, *n in pares: s = rep(s, a, b, n[0] if n else 1)
    wr(p, s)
P = lambda *a: os.path.join(ROOT, *a)

edit(P("docs", "recetario-catalogo", "01-dolor-infecciones.md"), [
  ("| 4 g/día (OMA pediátrica: 2 g por toma; AAP 2013) |", "| 3 g/día en adulto (OMA pediátrica: 2 g por toma y 4 g/día; AAP 2013) |"),
  ("| 6,000 mg/día | Precaución si forma parenteral", "| 4,000–6,000 mg/día (POR PRECISAR) | Precaución si forma parenteral"),
])
edit(P("docs", "recetario-catalogo", "02-cardio-metabolico-hema.md"), [
  ("Máx. 20 mg/día con TFG < 30 mL/min (KDIGO 2013)", "Máx. 20 mg/día con TFG < 30 mL/min (KDIGO 2013; umbral por criterio del médico)"),
])
edit(P("docs", "recetario-catalogo", "README.md"), [
  ("`tapentadol` (`600–700 mg/d`), `bencilpenicilina_procainica`", "`tapentadol` (`600–700 mg/d`), `metocarbamol` (`4–6 g/d`), `bencilpenicilina_procainica`"),
])
subprocess.check_call([sys.executable, P("herramientas", "receta", "generar_catalogo.py")], cwd=ROOT)

edit(P("apps", "receta", "index.html"), [
  ("          const topeMg = parseTopeMg(cat.tope);\n",
   "          // v1.21: amoxicilina en < 18 años usa el tope pediátrico de 4 g/día (OMA, AAP 2013; DECISIONES-MEDICO fila 25); el adulto conserva el del catálogo.\n"
   "          const topeMg = (cat.id === \"amoxicilina\" && edad !== null && edad < 18) ? 4000 : parseTopeMg(cat.tope);\n"),
  ("máx. 20 mg/día (KDIGO 2013).`", "máx. 20 mg/día (KDIGO 2013; umbral por criterio del médico).`"),
  ("t(\"99. Catálogo alineado a dosis canónicas (v1.21): amoxicilina tope 4 g/día y renal de estatinas (KDIGO 2013)\"",
   "t(\"99. Catálogo alineado a dosis canónicas (v1.21): amoxicilina 4 g/día solo en < 18 años y renal de estatinas (KDIGO 2013)\""),
  ("          const am = (f) => evalRecetaAlerts([{ catId: \"amoxicilina\", gen: \"Amoxicilina\", mgToma: 2000, freqH: f }], null);\n",
   "          const am = (f, e) => evalRecetaAlerts([{ catId: \"amoxicilina\", gen: \"Amoxicilina\", mgToma: 2000, freqH: f }], normalizePaciente({ nombres: \"A\", apellidos: \"B\", edad: e }));\n"),
  ("return parseTopeMg(CAT_MAP.get(\"amoxicilina\").tope) === 4000 && !sob(am(12)) && sob(am(8)) &&",
   "return parseTopeMg(CAT_MAP.get(\"amoxicilina\").tope) === 3000 && !sob(am(12, 8)) && sob(am(8, 8)) && sob(am(12, 40)) &&"),
  ("catálogo de 402 genéricos", "catálogo de 403 genéricos", 0),
])

for base in (TYO, P("apps", "tyo")):
    edit(os.path.join(base, "index.html"), [
      ("// Controlado desde el 14 jul 2026 (art. 245 fr. III LGS): receta simple con cédula; la farmacia la sella y la registra (COFEPRIS).",
       "// Grupo II desde el 14 jul 2026 (art. 226 LGS; psicotrópico art. 245 fr. III, DOF 15 ene 2026): receta retenida, vigencia 30 días, máx. 2 presentaciones."),
      (" && !Object.keys(c81).some((k) => c81[k].controlado === \"Grupo III\");", ";"),
    ])

edit(P("index.html"), [("catálogo de 402 genéricos", "catálogo de 403 genéricos")])
edit(P("README.md"), [("402 genéricos", "403 genéricos")])
edit(P("pruebas", "e2e_ra.cjs"), [("caché receta-assist-v1.20", "caché receta-assist-v1.21"), ("TyO v65 abre", "TyO v66 abre")])
edit(P("apps", "mg", "sw.js"), [("MG Assist v1.6.3", "MG Assist v1.6.5")])
print("ok")
