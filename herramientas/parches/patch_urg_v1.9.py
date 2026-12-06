# Urg v1.8 -> v1.9: candado de potasio para insulina en CAD de 3.3 a 3.5 mEq/L (consenso ADA/EASD/JBDS 2024).
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md filas 36 y 37 (5 dic 2026, «Sí, MI y Urg»). ES5.
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "urg", "index.html"); W = os.path.join(ROOT, "apps", "urg", "sw.js")
s = rd(H)
s = rep(s, "Candado estricto: NO insulina si K+ &lt; 3.3 mEq/L.", "Candado estricto: NO insulina si K+ &lt; 3.5 mEq/L.")
s = rep(s, "    var kLock = k < 3.3;\n", "    var kLock = k < 3.5;\n")
s = rep(s, '"CANDADO CRÍTICO (K+ < 3.3 mEq/L): DETENER / NO INICIAR INSULINA. Reponer KCl 20–40 mEq/h hasta K+ ≥ 3.3 mEq/L."',
           '"CANDADO CRÍTICO (K+ < 3.5 mEq/L): DETENER / NO INICIAR INSULINA. Reponer KCl 20–40 mEq/h hasta K+ ≥ 3.5 mEq/L."')
s = rep(s, '"K+ 3.3–5.2 mEq/L: Agregar 20–30 mEq', '"K+ 3.5–5.2 mEq/L: Agregar 20–30 mEq')
s = rep(s, '"BLOQUEADA por K+ < 3.3"', '"BLOQUEADA por K+ < 3.5"')
# versión
s = rep(s, "<strong>Urg Assist v1.8 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.9 · Motor determinístico offline</strong>")
s = rep(s, "<div><strong>Urg Assist v1.8</strong> · Resident Assist", "<div><strong>Urg Assist v1.9</strong> · Resident Assist")
s = rep(s, '<span class="ver-chip">Urg v1.8</span>', '<span class="ver-chip">Urg v1.9</span>')
s = rep(s, 'var APP_VERSION = "1.8.0";', 'var APP_VERSION = "1.9.0";')
s = rep(s, "<!-- Suite de 60 pruebas determinísticas -->", "<!-- Suite de 61 pruebas determinísticas -->")
s = rep(s, "Autodiagnóstico Clínico Determinístico (60 pruebas)", "Autodiagnóstico Clínico Determinístico (61 pruebas)")
ancla = "    var passed = results.filter(function (r) { return r.pass; }).length;\n"
nueva = ('    /* 61: v1.9 · candado de K+ en 3.5 mEq/L (ADA/EASD/JBDS 2024; DECISIONES-MEDICO filas 36 y 37) (ES5) */\n'
         '    var c61a = calcCadEhhPure(70, 500, 130, 3.4, 7.15, 10), c61b = calcCadEhhPure(70, 500, 130, 3.5, 7.15, 10);\n'
         '    check("61. v1.9: CAD con K+ 3.4 bloquea insulina y con K+ 3.5 la libera (candado ADA/EASD/JBDS 2024)", c61a.kLock === true && c61b.kLock === false && c61b.kPlan.indexOf("3.5–5.2") !== -1, "3.4: " + c61a.kLock + " · 3.5: " + c61b.kLock);\n\n')
s = rep(s, ancla, nueva + ancla)
wr(H, s)
w = rd(W)
w = rep(w, "Urg Assist v1.8 — Service Worker", "Urg Assist v1.9 — Service Worker")
w = rep(w, 'const CACHE_NAME = "urg-assist-v1.8";', 'const CACHE_NAME = "urg-assist-v1.9";')
wr(W, w)
print("ok urg v1.9")
