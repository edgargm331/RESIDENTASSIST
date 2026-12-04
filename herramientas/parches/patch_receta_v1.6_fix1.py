# Recetario v1.6 fix1 (solo presentación): botón «Usar plantilla» a todo el ancho cuando no hay receta en curso; punto tras la fuente.
import io
p = r"C:\Users\52445\residentassist\apps\receta\index.html"
with io.open(p, encoding="utf-8", newline="") as f: H = f.read()
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, '''"Fuente: " + esc(t.fuente)} Se carga editable''', '''"Fuente: " + esc(t.fuente) + "."} Se carga editable''', 1)
H = rep(H, '''        $("btn-tpl-add").classList.toggle("hidden", !hay);
''', '''        $("btn-tpl-add").classList.toggle("hidden", !hay);
        $("btn-tpl-use").parentElement.style.gridTemplateColumns = hay ? "" : "1fr";
''', 1)
with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(H)
print("ok fix1")
