# Hub, CLAUDE.md, README y e2e tras la corrección de grupos de controlados (4 dic 2026).
import re, io
def load(p): return io.open(p, encoding="utf-8", newline="").read()
def save(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n):
    c = s.count(a); assert c == n, (a, c, n); return s.replace(a, b)

APPS = [  # id, ver vieja, ver nueva, pruebas viejas, nuevas
  ("mg","v1.5.4","v1.5.5",57,58), ("cx","v1.7","v1.8",48,49), ("gyo","v1.6","v1.7",49,50),
  ("mi","v1.6","v1.7",51,52), ("pedi","v1.6","v1.7",53,54), ("psiq","v1.5","v1.6",48,49),
  ("geri","v1.4","v1.5",48,49), ("anest","v1.5","v1.6",54,55)]

# Hub: cada tarjeta es un bloque desde id: "<id>" hasta el siguiente id:
hub = load("index.html")
for i, vo, vn, po, pn in APPS:
    m = re.search(r'id: "%s",(.*?)(?=\n\s*id: "|\n\s*\];)' % i, hub, re.S)
    blk = m.group(0)
    nb = rep(blk, 'version: "%s"' % vo, 'version: "%s"' % vn, 1)
    nb = rep(nb, '"%d pruebas"' % po, '"%d pruebas"' % pn, 1)
    hub = hub.replace(blk, nb, 1)
save("index.html", hub)

cl = load("CLAUDE.md")
for i, vo, vn, po, pn in APPS:
    m = re.search(r"^\| %s \| [^|]+ \| %s \| %d \|" % (i, re.escape(vo), po), cl, re.M)
    assert m, i
    cl = cl.replace(m.group(0), m.group(0).replace("| %s | %d |" % (vo, po), "| %s | %d |" % (vn, pn)), 1)
save("CLAUDE.md", cl)

rd = load("README.md")
for i, vo, vn, po, pn in APPS:
    m = re.search(r"^.*%s/ .*Assist %s .*\(%d pruebas" % (i, re.escape(vo), po), rd, re.M)
    assert m, i
    rd = rd.replace(m.group(0), m.group(0).replace(vo, vn).replace("(%d pruebas" % po, "(%d pruebas" % pn), 1)
save("README.md", rd)

e = load("pruebas/e2e_ra.cjs")
e = rep(e, "'mg-assist-v1.5.4'", "'mg-assist-v1.5.5'", 2)
e = rep(e, "la caché mg-assist-v1.5.4", "la caché mg-assist-v1.5.5", 1)
for i, vo, vn, po, pn in APPS[1:]:
    e = rep(e, "'%s-assist-%s'" % (i, vo), "'%s-assist-%s'" % (i, vn), e.count("'%s-assist-%s'" % (i, vo)) or 99)
save("pruebas/e2e_ra.cjs", e)
print("ok")
