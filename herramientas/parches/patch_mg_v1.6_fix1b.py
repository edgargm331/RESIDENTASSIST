# Complemento de fix1: con el cebado y el mínimo por 28 días, el borrador trae 2 frascos y 2 plumas (unidad en plural).
import io
p = r"C:\Users\52445\residentassist\apps\mg\index.html"
with io.open(p, encoding="utf-8", newline="") as f: H = f.read()
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, 'b.items[0].unidad === "frasco" && b.items[1].unidad === "pluma"', 'b.items[0].unidad === "frascos" && b.items[1].unidad === "plumas"', 1)
with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(H)
print("OK")
