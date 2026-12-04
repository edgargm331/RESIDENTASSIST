# Recetario v1.7 fix1 (presentación): el aviso flotante sube cuando está la barra de emitir; la píldora de dosis usa la primera forma escrita en la presentación.
import io
p = r"C:\Users\52445\residentassist\apps\receta\index.html"
with io.open(p, encoding="utf-8", newline="") as f: H = f.read()
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "    .rx-dock-spacer { height: 64px; }\n", "    .rx-dock-spacer { height: 64px; }\n    body.has-rx-dock .toast { bottom: calc(142px + env(safe-area-inset-bottom)); }\n", 1)
H = rep(H, '''        $("rx-dock").classList.toggle("hidden", !show);
''', '''        $("rx-dock").classList.toggle("hidden", !show);
        document.body.classList.toggle("has-rx-dock", show);
''', 1)
H = rep(H, '''        const f = formas.find((x) => p.indexOf(x[0]) >= 0);
''', '''        const hay = formas.filter((x) => p.indexOf(x[0]) >= 0).sort((a, b) => p.indexOf(a[0]) - p.indexOf(b[0]));
        const f = hay[0];
''', 1)
H = rep(H, '''rxDosisOptions("Suspensión 250 mg/5 mL").length === 0''', '''rxDosisOptions("Suspensión 250 mg/5 mL").length === 0 && rxDosisOptions("Cápsulas/tabletas 500 mg")[0] === "1 cápsula"''', 1)
with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(H)
print("ok fix1")
