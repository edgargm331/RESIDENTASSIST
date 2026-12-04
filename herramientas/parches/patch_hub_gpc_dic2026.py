# Hub, CLAUDE.md, README, plan y e2e tras ORL/Oftalmo/Radio v1.3 (citas GPC, 4 dic 2026).
import re, io
def load(p): return io.open(p, encoding="utf-8", newline="").read()
def save(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n):
    c = s.count(a); assert c == n, (a, c, n); return s.replace(a, b)
APPS = [("orl","v1.2","v1.3",67,68), ("oftalmo","v1.2","v1.3",65,66), ("radio","v1.2","v1.3",52,53)]
hub = load("index.html")
for i, vo, vn, po, pn in APPS:
    m = re.search(r'id: "%s",(.*?)(?=\n\s*id: "|\n\s*\];)' % i, hub, re.S); blk = m.group(0)
    nb = rep(blk, 'version: "%s"' % vo, 'version: "%s"' % vn, 1)
    nb = rep(nb, '"%d pruebas"' % po, '"%d pruebas"' % pn, 1)
    hub = hub.replace(blk, nb, 1)
save("index.html", hub)
cl = load("CLAUDE.md")
for i, vo, vn, po, pn in APPS:
    m = re.search(r"^\| %s \| [^|]+ \| %s \| %d \|" % (i, re.escape(vo), po), cl, re.M); assert m, i
    cl = cl.replace(m.group(0), m.group(0).replace("| %s | %d |" % (vo, po), "| %s | %d |" % (vn, pn)), 1)
save("CLAUDE.md", cl)
rd = load("README.md")
for i, vo, vn, po, pn in APPS:
    m = re.search(r"^.*%s/ .*Assist %s .*\(%d pruebas" % (i, re.escape(vo), po), rd, re.M); assert m, i
    rd = rd.replace(m.group(0), m.group(0).replace(vo, vn).replace("(%d pruebas" % po, "(%d pruebas" % pn), 1)
save("README.md", rd)
e = load("pruebas/e2e_ra.cjs")
for i, vo, vn, po, pn in APPS:
    a = "'%s-assist-%s'" % (i, vo); e = rep(e, a, "'%s-assist-%s'" % (i, vn), e.count(a))
save("pruebas/e2e_ra.cjs", e)
p = "docs/Resident-Assist-plan.md"; s = load(p)
for a, b in [("ORL 67/67 (v1.2","ORL 68/68 (v1.3"),("Oftalmo 65/65 (v1.2","Oftalmo 66/66 (v1.3"),("Radio 52/52 (v1.2","Radio 53/53 (v1.3")]:
    s = rep(s, a, b, 1)
s = rep(s, "   - **ORL, Oftalmo y Radio:** citar la GPC CENETEC que corresponda en cada protocolo.",
 "   - ~~**ORL, Oftalmo y Radio:** citar la GPC que corresponda~~ hecho (4 dic 2026, v1.3 de las tres; detalle en `docs/AUDITORIA-GPC-ORL-OFT-RADIO.md`). Las diferencias de dosis GPC frente a guía internacional (Bell, rinosinusitis, otitis externa, faringoamigdalitis) las decide el médico. No enlazar `cenetec-difusion.com` (ya no es del CENETEC; lo vigila `pruebas/dominios-prohibidos.test.cjs`).", 1)
save(p, s)
print("ok")
