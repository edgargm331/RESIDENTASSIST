# Resident Study v0.1.1 — decisión del médico (5 dic 2026, «Corazón y no cuenta»):
# 1) Síndrome compartimental: se enseña la extremidad a la altura del corazón (ya estaba así; sin cambio de texto).
# 2) Casos interactivos: la opción que corrige después de un error NO cuenta como acierto (ok:false).
#    Se corrigen los nodos de error de artritis séptica y displasia de cadera, se agrega la prueba 39
#    y la regla en ESQUEMA.md. Sube versión y CACHE_NAME para que el contenido nuevo llegue al teléfono.
import io, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = lambda *a: os.path.join(ROOT, *a)

def rd(p): return io.open(p, encoding="utf-8").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="\n").write(s)

class Txt:
    def __init__(self, p): self.p = p; self.s = rd(p)
    def rep(self, viejo, nuevo, veces=1):
        c = self.s.count(viejo)
        assert c == veces, (self.p, viejo[:70], c)
        self.s = self.s.replace(viejo, nuevo)
    def save(self): wr(self.p, self.s)

# ---- 1. Contenido: rescates a ok:false ----
for slug, nodo, opcion, fb in [
    ("artritis-septica-osteomielitis", "n_err", "Volver a evaluar con Kocher y derrame",
     "Es lo indicado ahora, pero no cuenta como acierto: el drenaje ya se retrasó y eso empeora el pronóstico."),
    ("displasia-cadera", "n_err", "Revalorar con ultrasonido y referir a ortopedia pediátrica",
     "Es lo indicado ahora, pero no cuenta como acierto: el retraso ya aumentó el riesgo de cirugía mayor."),
]:
    p = P("apps", "study", "contenido", "tyo", slug + ".json")
    t = json.loads(rd(p))
    ops = [o for o in t["caso"]["nodos"][nodo]["opciones"] if o["t"] == opcion]
    assert len(ops) == 1 and ops[0]["ok"] is True, (slug, ops)
    ops[0]["ok"] = False
    ops[0]["fb"] = fb
    wr(p, json.dumps(t, ensure_ascii=False, indent=2) + "\n")

# ---- 2. Motor: versión, caché, prueba 39 ----
h = Txt(P("apps", "study", "index.html"))
h.rep('Resident Study v0.1 · Tema "Base44"', 'Resident Study v0.1.1 · Tema "Base44"')
h.rep('<span class="spec-pill" id="ver-pill">v0.1</span>', '<span class="spec-pill" id="ver-pill">v0.1.1</span>')
h.rep('<span id="about-ver">v0.1</span>', '<span id="about-ver">v0.1.1</span>')
h.rep('<div class="app-foot">Resident Study v0.1 ·', '<div class="app-foot">Resident Study v0.1.1 ·')
h.rep('version: "0.1", cacheName: "study-v0.1", prefix: "ra_v1_study_", tests: 38,',
      'version: "0.1.1", cacheName: "study-v0.1.1", prefix: "ra_v1_study_", tests: 39,')
h.rep('Autodiagnóstico (38 pruebas)', 'Autodiagnóstico (39 pruebas)')
h.rep('Ejecutar pruebas (38)', 'Ejecutar pruebas (39)')
h.rep('''    function validarTemario(tm) {''', '''    /* Decisión del autor (5 dic 2026): en un nodo al que solo se llega por un error, ninguna opción cuenta como acierto. */
    function rescatesConAcierto(caso) {
      const porOk = {}, porMal = {}, malos = [];
      Object.keys(caso.nodos).forEach((k) => (caso.nodos[k].opciones || []).forEach((o) => { if (o.ir !== k) (o.ok ? porOk : porMal)[o.ir] = 1; }));
      Object.keys(caso.nodos).forEach((k) => { const n = caso.nodos[k]; if (!n.fin && porMal[k] && !porOk[k] && k !== caso.inicio && (n.opciones || []).some((o) => o.ok)) malos.push(k); });
      return malos;
    }
    function validarTemario(tm) {''')
h.rep('''        await t("38. Contador''', '''        await t("39. Casos: corregir después de un error no cuenta como acierto", () => { const x = temaPrueba(); x.caso.nodos.n1.opciones[1].ir = "e1"; x.caso.nodos.e1 = { texto: "e", opciones: [{ t: "corrige", ir: "fin", ok: true, fb: "f" }, { t: "sigue", ir: "fin", ok: false, fb: "f" }] }; return rescatesConAcierto(x.caso).join() === "e1" && temasCargados().every((s) => rescatesConAcierto(S.temas[s].caso).length === 0); });
        await t("38. Contador''')
h.save()

sw = Txt(P("apps", "study", "sw.js"))
sw.rep('const CACHE_NAME = "study-v0.1";', 'const CACHE_NAME = "study-v0.1.1";')
sw.save()

# ---- 3. Regla en el esquema ----
e = Txt(P("apps", "study", "contenido", "ESQUEMA.md"))
e.rep("- `caso`: 4–8 nodos;", "- `caso`: en un nodo al que solo se llega por un error, **ninguna** opción lleva `ok: true`, ni siquiera la que corrige (decisión del autor, 5 dic 2026); su `fb` explica que es lo indicado pero no cuenta como acierto. 4–8 nodos;")
e.save()

# ---- 4. Hoja de revisión: decisiones resueltas ----
r = Txt(P("herramientas", "study", "revision.cjs"))
r.rep('I.push("## Decisiones que la auditoría clínica dejó al autor");', 'I.push("## Decisiones del autor (resueltas el 5 dic 2026)");')
r.rep('''I.push("1. **Síndrome compartimental:** la app enseña a dejar la extremidad a la altura del corazón; el texto de BOAST 2025 dice «limb elevated». ¿Cuál se enseña?");''',
      '''I.push("1. **Síndrome compartimental:** se enseña la extremidad **a la altura del corazón** (el texto de BOAST 2025 dice «limb elevated»; el autor eligió la enseñanza clásica).");''')
r.rep('''I.push("2. **Casos interactivos:** cuando el residente se equivoca y después elige la opción que corrige el error, hoy cuenta como **no** acertada. ¿Se queda así?");''',
      '''I.push("2. **Casos interactivos:** si el residente se equivoca y después corrige, la corrección **no cuenta como acierto** (Resident Study v0.1.1).");''')
r.save()
print("ok")
