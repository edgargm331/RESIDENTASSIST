# Resident Study v0.5 -> v0.6: los 10 temas de TyO Unidad 1 (Trauma del adulto) pasan a «en revisión»
# tras la auditoría clínica y las correcciones aprobadas (docs/DECISIONES-MEDICO.md fila 48, 6 dic 2026).
# Las correcciones de contenido están en patch_study_v0.6_a.py y patch_study_v0.6_b.py; este script sube la versión y agrega la prueba.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
A = os.path.join(ROOT, "apps", "study")
H = os.path.join(A, "index.html"); s = rd(H)
ancla = '        await t("38. Contador de pruebas igual en botón, título y configuración"'
s = rep(s, ancla,
  '        await t("46. TyO Unidad 1 (10 temas) en «En revisión» sin fecha (fila 48); los otros 10 de TyO siguen en borrador", async () => {\n'
  '          const u1 = ["fractura-cadera", "fractura-radio-distal", "fracturas-expuestas", "sindrome-compartimental", "politrauma-control-danos", "luxacion-glenohumeral", "fracturas-pelvis", "fractura-diafisaria-femur", "fractura-meseta-tibial", "fractura-tobillo"];\n'
  '          const ts = await Promise.all(u1.map((sl) => fetch("./contenido/tyo/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));\n'
  '          const otro = await fetch("./contenido/tyo/lesion-lca.json", { cache: "no-store" }).then((r) => r.json());\n'
  '          return ts.every((t) => t.estado === "en_revision" && t.aprobado === null && validarTema(t).length === 0) && otro.estado === "borrador";\n'
  '        });\n' + ancla)
s = rep(s, "Resident Study v0.5", "Resident Study v0.6", 2)
s = rep(s, '<span class="spec-pill" id="ver-pill">v0.5</span>', '<span class="spec-pill" id="ver-pill">v0.6</span>')
s = rep(s, '<span id="about-ver">v0.5</span>', '<span id="about-ver">v0.6</span>')
s = rep(s, 'version: "0.5", cacheName: "study-v0.5", prefix: "ra_v1_study_", tests: 45,', 'version: "0.6", cacheName: "study-v0.6", prefix: "ra_v1_study_", tests: 46,')
s = rep(s, "Autodiagnóstico (45 pruebas)", "Autodiagnóstico (46 pruebas)")
s = rep(s, "Ejecutar pruebas (45)", "Ejecutar pruebas (46)")
wr(H, s)
W = os.path.join(A, "sw.js"); w = rd(W)
w = rep(w, 'const CACHE_NAME = "study-v0.5";', 'const CACHE_NAME = "study-v0.6";')
wr(W, w)
print("ok study v0.6")
