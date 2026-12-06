# Resident Study v0.4 -> v0.5: estado «en revisión» (borrador → en_revision → aprobado). PLAN-MAESTRO Fase 3.
# Solo el médico mueve un tema a «aprobado» (con fecha). «en_revision» = ya pasó el auditor y espera al médico; lleva aprobado: null.
# Sin cambios de contenido clínico ni de claves de localStorage.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
A = os.path.join(ROOT, "apps", "study")
H = os.path.join(A, "index.html"); s = rd(H)
# 1. Validación dentro de la app
s = rep(s, '      if (["borrador", "aprobado"].indexOf(t.estado) < 0) e.push("estado inválido");\n',
           '      if (["borrador", "en_revision", "aprobado"].indexOf(t.estado) < 0) e.push("estado inválido");\n'
           '      else if (t.estado === "aprobado" ? !/^\\d{4}-\\d{2}-\\d{2}$/.test(t.aprobado || "") : t.aprobado != null) e.push(t.estado === "aprobado" ? "aprobado sin fecha" : "solo un tema aprobado lleva fecha");\n')
# 2. Etiqueta del estado
s = rep(s, "    function validarTema(t) {\n",
           '    // v0.5 · Estados del tema: borrador → en revisión (pasó el auditor, espera al médico) → aprobado (fecha; solo el médico).\n'
           '    function etiquetaEstado(t) { return t.estado === "aprobado" ? \'<span class="tag">Aprobado \' + esc(t.aprobado || "") + "</span>" : \'<span class="tag tag-gold">\' + (t.estado === "en_revision" ? "En revisión" : "Borrador") + "</span>"; }\n'
           "    function validarTema(t) {\n")
s = rep(s, '''(t.estado === "borrador" ? '<span class="tag tag-gold">Borrador</span>' : '<span class="tag">Aprobado ' + esc(t.aprobado || "") + "</span>");''',
           "etiquetaEstado(t);")
# 3. Prueba 24 ajustada y prueba nueva
s = rep(s, 'await t("24. Ningún tema se marca aprobado sin fecha", () => temasCargados().every((s) => S.temas[s].estado === "borrador" || /^\\d{4}-\\d{2}-\\d{2}$/.test(S.temas[s].aprobado || "")));',
           'await t("24. Ningún tema se marca aprobado sin fecha", () => temasCargados().every((s) => S.temas[s].estado !== "aprobado" || /^\\d{4}-\\d{2}-\\d{2}$/.test(S.temas[s].aprobado || "")));')
ancla = '        await t("38. Contador de pruebas igual en botón, título y configuración"'
s = rep(s, ancla,
  '        await t("45. Estado «en revisión» (v0.5): válido sin fecha, rechazado con fecha; aprobado exige fecha; etiquetas Borrador / En revisión / Aprobado", () => {\n'
  '          const b = temaPrueba(), r = Object.assign(temaPrueba(), { estado: "en_revision" }), rf = Object.assign(temaPrueba(), { estado: "en_revision", aprobado: "2026-12-06" });\n'
  '          const a = Object.assign(temaPrueba(), { estado: "aprobado", aprobado: "2026-12-06" }), an = Object.assign(temaPrueba(), { estado: "aprobado" }), x = Object.assign(temaPrueba(), { estado: "revisado" });\n'
  '          return validarTema(b).length === 0 && validarTema(r).length === 0 && validarTema(rf).length > 0 && validarTema(a).length === 0 && validarTema(an).length > 0 && validarTema(x).length > 0 &&\n'
  '            /tag-gold">Borrador</.test(etiquetaEstado(b)) && /tag-gold">En revisión</.test(etiquetaEstado(r)) && />Aprobado 2026-12-06</.test(etiquetaEstado(a));\n'
  '        });\n' + ancla)
# 4. Versión y contador
s = rep(s, "Resident Study v0.4", "Resident Study v0.5", 2)
s = rep(s, '<span class="spec-pill" id="ver-pill">v0.4</span>', '<span class="spec-pill" id="ver-pill">v0.5</span>')
s = rep(s, '<span id="about-ver">v0.4</span>', '<span id="about-ver">v0.5</span>')
s = rep(s, 'version: "0.4", cacheName: "study-v0.4", prefix: "ra_v1_study_", tests: 44,', 'version: "0.5", cacheName: "study-v0.5", prefix: "ra_v1_study_", tests: 45,')
s = rep(s, "Autodiagnóstico (44 pruebas)", "Autodiagnóstico (45 pruebas)")
s = rep(s, "Ejecutar pruebas (44)", "Ejecutar pruebas (45)")
wr(H, s)
W = os.path.join(A, "sw.js"); w = rd(W)
w = rep(w, 'const CACHE_NAME = "study-v0.4";', 'const CACHE_NAME = "study-v0.5";')
wr(W, w)
# 5. Validador de línea de comandos
V = os.path.join(A, "scripts", "validate-study.mjs"); v = rd(V)
v = rep(v, 'const VALID_STATES = new Set(["borrador", "aprobado"]);', 'const VALID_STATES = new Set(["borrador", "en_revision", "aprobado"]);')
v = rep(v, "estado inválido: '${t.estado}' (esperado borrador|aprobado).", "estado inválido: '${t.estado}' (esperado borrador|en_revision|aprobado).")
v = rep(v, '''  } else if (t.estado === "borrador") {
    if (t.aprobado !== null) addErr(errors, ctx, "Tema en borrador debe tener aprobado: null.");''',
           '''  } else if (t.estado === "borrador" || t.estado === "en_revision") {
    if (t.aprobado !== null) addErr(errors, ctx, `Tema en ${t.estado} debe tener aprobado: null.`);''')
wr(V, v)
# 6. Esquema documentado
E = os.path.join(A, "contenido", "ESQUEMA.md"); e = rd(E)
e = rep(e, '- `estado`: `"borrador"` hasta que el médico apruebe por escrito; entonces `"aprobado"` y `aprobado: "AAAA-MM-DD"`. Si es `"borrador"`, `aprobado` debe ser `null`.',
           '- `estado`: `"borrador"` al escribirse; `"en_revision"` cuando el auditor clínico ya lo revisó y espera al médico; `"aprobado"` y `aprobado: "AAAA-MM-DD"` solo cuando el médico lo aprueba por escrito (fila en `docs/DECISIONES-MEDICO.md`). En `"borrador"` y `"en_revision"`, `aprobado` debe ser `null`. (Estado «en revisión» desde Study v0.5.)')
wr(E, e)
print("ok study v0.5")
