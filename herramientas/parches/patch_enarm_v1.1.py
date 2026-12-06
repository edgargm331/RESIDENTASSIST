# ENARM v1.0 -> v1.1: potasio mínimo para iniciar insulina en CAD = 3.5 mEq/L (consenso ADA/EASD/JBDS 2024).
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md fila 36 (5 dic 2026). Caso enarm_mi_c002 (reactivos r2 y r3).
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
A = os.path.join(ROOT, "apps", "enarm")
# 1. Banco de MI
J = os.path.join(A, "data", "mi-alto-rendimiento.json"); j = rd(J)
j = rep(j, "La insulina en infusión se inicia después de confirmar potasio ≥ 3.3 mEq/L.",
           "La insulina en infusión se inicia después de confirmar potasio ≥ 3.5 mEq/L (consenso ADA/EASD/JBDS 2024).")
j = rep(j, '"Potasio sérico ≥ 3.3 mEq/L"', '"Potasio sérico ≥ 3.5 mEq/L"')
j = rep(j, '"La insulina mete potasio a la célula; si el K es < 3.3 mEq/L se repone primero y se difiere la insulina para evitar arritmias graves; con K entre 3.3 y 5.2 se agrega potasio a las soluciones (cortes de ADA 2009 y GPC). El consenso 2024 usa K > 3.5 para iniciar insulina: corte a enseñar POR PRECISAR."',
           '"La insulina mete potasio a la célula; si el K es < 3.5 mEq/L se repone primero y se difiere la insulina para evitar arritmias graves; con K ≥ 3.5 se inicia la insulina y se agrega potasio a las soluciones mientras el K no esté alto (consenso ADA/EASD/JBDS 2024; límite superior POR PRECISAR). La guía ADA 2009 usaba 3.3 mEq/L; el corte a enseñar es 3.5."')
wr(J, j)
# 2. App
H = os.path.join(A, "index.html"); s = rd(H)
s = rep(s, "ENARM Assist v1.0", "ENARM Assist v1.1", 2)
s = rep(s, '<span class="spec-pill" id="ver-pill">v1.0</span>', '<span class="spec-pill" id="ver-pill">v1.1</span>')
s = rep(s, '<span id="about-ver">v1.0</span>', '<span id="about-ver">v1.1</span>')
s = rep(s, 'version: "1.0", cacheName: "enarm-v1.0", prefix: "ra_v1_enarm_", tests: 49,', 'version: "1.1", cacheName: "enarm-v1.1", prefix: "ra_v1_enarm_", tests: 50,')
s = rep(s, "Autodiagnóstico (49 pruebas)", "Autodiagnóstico (50 pruebas)")
s = rep(s, "Ejecutar pruebas (49)", "Ejecutar pruebas (50)")
ancla = '        await t("49. Sin diálogos nativos'
s = rep(s, ancla,
  '        await t("49. CAD (fila 36): el caso enseña K ≥ 3.5 mEq/L para iniciar insulina y ya no 3.3", () => {\n'
  '          const r2 = S.D && S.D.rx.enarm_mi_c002_r2, r3 = S.D && S.D.rx.enarm_mi_c002_r3;\n'
  '          return !!r2 && !!r3 && r3.r.opciones[r3.r.correcta] === "Potasio sérico ≥ 3.5 mEq/L" && /K es < 3\\.5 mEq\\/L/.test(r3.r.explicacion) && /≥ 3\\.5 mEq\\/L/.test(r2.r.explicacion) && !/≥ 3\\.3/.test(r2.r.explicacion + r3.r.opciones.join(" "));\n'
  '        });\n'
  '        await t("50. Sin diálogos nativos')
wr(H, s)
W = os.path.join(A, "sw.js"); w = rd(W)
w = rep(w, 'const CACHE_NAME = "enarm-v1.0";', 'const CACHE_NAME = "enarm-v1.1";')
wr(W, w)
# 3. E2E
E = os.path.join(ROOT, "pruebas", "e2e_ra.cjs"); e = rd(E)
e = rep(e, "  // ENARM Assist v1.0: tarjeta en Hub, abre sin errores, autodiagnóstico 49/49, caché enarm-v1.0", "  // ENARM Assist v1.1: tarjeta en Hub, abre sin errores, autodiagnóstico 50/50, caché enarm-v1.1")
e = rep(e, "ok('ENARM v1.0 abre en apps/enarm/'", "ok('ENARM v1.1 abre en apps/enarm/'")
e = rep(e, "ok('ENARM: autodiagnóstico 49/49 + integridad', enSelf === '50/50'", "ok('ENARM: autodiagnóstico 50/50 + integridad', enSelf === '51/51'")
e = rep(e, "caches.open('enarm-v1.0')", "caches.open('enarm-v1.1')")
e = rep(e, "ok('ENARM: caché enarm-v1.0 con", "ok('ENARM: caché enarm-v1.1 con")
wr(E, e)
print("ok enarm v1.1")
