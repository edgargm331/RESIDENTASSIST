# MI v1.9 -> v1.10: candado de potasio para insulina en CAD de 3.3 a 3.5 mEq/L (consenso ADA/EASD/JBDS 2024).
# Decisión escrita del médico: docs/DECISIONES-MEDICO.md filas 36 y 37 (5 dic 2026, «Sí, MI y Urg»).
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "mi", "index.html"); W = os.path.join(ROOT, "apps", "mi", "sw.js")
s = rd(H)
s = rep(s, "ADA/EASD/JBDS Consensus 2024: K⁺ &lt;3.3 mEq/L BLOQUEA inicio de insulina", "ADA/EASD/JBDS Consensus 2024: K⁺ &lt;3.5 mEq/L BLOQUEA inicio de insulina")
s = rep(s, "const blockIns = Number.isFinite(k) && k < 3.3;", "const blockIns = Number.isFinite(k) && k < 3.5;")
s = rep(s, 'r.blockIns ? "K<3.3!"', 'r.blockIns ? "K<3.5!"')
s = rep(s, '"<strong>⛔ CANDADO K⁺ &lt;3.3 mEq/L (" + r.k + "): NO INICIAR INSULINA AÚN.</strong> Reponer KCl 20–40 mEq/h hasta K⁺ &ge;3.3 mEq/L para evitar arritmia mortal."',
           '"<strong>⛔ CANDADO K⁺ &lt;3.5 mEq/L (" + r.k + "): NO INICIAR INSULINA AÚN.</strong> Reponer KCl 20–40 mEq/h hasta K⁺ &ge;3.5 mEq/L para evitar arritmia mortal."')
s = rep(s, '" — INSULINA DETENIDA por K⁺ <3.3."', '" — INSULINA DETENIDA por K⁺ <3.5."')
s = rep(s, "2. Potasio ANTES de insulina: si K⁺ <3.3 mEq/L DETENER insulina y reponer KCl 20–40 mEq/h. Si K⁺ 3.3–5.2 añadir 20–30 mEq/L.",
           "2. Potasio ANTES de insulina: si K⁺ <3.5 mEq/L DETENER insulina y reponer KCl 20–40 mEq/h. Si K⁺ 3.5–5.2 añadir 20–30 mEq/L.")
s = rep(s, '["CAD BLOQUEA insulina si K⁺ <3.3", () => computeCad(420, 7.15, 10, 3.0, 132, 70, true, false).blockIns === true],\n',
           '["CAD BLOQUEA insulina si K⁺ <3.5", () => computeCad(420, 7.15, 10, 3.0, 132, 70, true, false).blockIns === true],\n'
           '          ["v1.10 Candado de K⁺ en 3.5 mEq/L (ADA/EASD/JBDS 2024; filas 36 y 37): K 3.4 bloquea, K 3.5 y 4.2 liberan; K vacío no bloquea", () => computeCad(420, 7.15, 10, 3.4, 132, 70, true, false).blockIns === true && computeCad(420, 7.15, 10, 3.5, 132, 70, true, false).blockIns === false && computeCad(420, 7.15, 10, 4.2, 132, 70, true, false).blockIns === false && computeCad(420, 7.15, 10, NaN, 132, 70, true, false).blockIns === false],\n')
for a, b in [('MI Assist v1.9 · Tema "Base44"', 'MI Assist v1.10 · Tema "Base44"'), ("MI · v1.9", "MI · v1.10"), ("<strong>MI Assist v1.9</strong>", "<strong>MI Assist v1.10</strong>"),
             ("Ajustes · MI Assist v1.9", "Ajustes · MI Assist v1.10"), ('version: "1.9", prefix: "ra_v1_"', 'version: "1.10", prefix: "ra_v1_"'),
             ("Autodiagnóstico determinístico (55 pruebas)", "Autodiagnóstico determinístico (56 pruebas)"), ("Ejecutar pruebas (55)", "Ejecutar pruebas (56)"),
             ("// 55 Pruebas Determinísticas de Medicina Interna", "// 56 Pruebas Determinísticas de Medicina Interna"), ("& 55 PRUEBAS", "& 56 PRUEBAS")]:
    s = rep(s, a, b)
wr(H, s)
w = rd(W)
w = rep(w, "Service Worker Offline-First para MI Assist v1.9", "Service Worker Offline-First para MI Assist v1.10")
w = rep(w, 'const CACHE_NAME = "mi-assist-v1.9";', 'const CACHE_NAME = "mi-assist-v1.10";')
wr(W, w)
print("ok mi v1.10")
