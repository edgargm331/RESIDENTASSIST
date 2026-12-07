# Uso: python herramientas/parches/bump_docs.py <id> <ver_vieja> <ver_nueva> <pruebas_viejas> <pruebas_nuevas>
# Actualiza la tarjeta del Hub (SPECIALTIES), CLAUDE.md, README.md, el CACHE_NAME en pruebas/e2e_ra.cjs
# y la línea de autodiagnóstico de docs/Resident-Assist-plan.md. Falla si algún conteo no coincide.
import io, re, sys
def L(p): return io.open(p, encoding="utf-8", newline="").read()
def S(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n):
    c = s.count(a); assert c == n, (a, c, n); return s.replace(a, b)
i, vo, vn, po, pn = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
h = L("index.html"); m = re.search(r'id: "%s",(.*?)(?=\n\s*id: "|\n\s*\];)' % re.escape(i), h, re.S); b = m.group(0)
pv = "v" if ('version: "v%s"' % vo) in b else ""  # Hub v0.9 escribe la versión con «v»
S("index.html", h.replace(b, rep(rep(b, 'version: "%s%s"' % (pv, vo), 'version: "%s%s"' % (pv, vn), 1), '"%d pruebas"' % po, '"%d pruebas"' % pn, 1), 1))
c = L("CLAUDE.md"); m = re.search(r"^\| %s \| [^|]+ \| v?%s \| %d \|" % (re.escape(i), re.escape(vo), po), c, re.M); assert m, "CLAUDE.md"
S("CLAUDE.md", c.replace(m.group(0), re.sub(r"\| (v?)%s \| %d \|" % (re.escape(vo), po), lambda k: "| %s%s | %d |" % (k.group(1), vn, pn), m.group(0)), 1))
r = L("README.md"); m = re.search(r"^.*%s/ .*%s .*\(%d pruebas" % (re.escape(i), re.escape(vo), po), r, re.M); assert m, "README"
S("README.md", r.replace(m.group(0), m.group(0).replace(vo, vn).replace("(%d pruebas" % po, "(%d pruebas" % pn), 1))
e = L("pruebas/e2e_ra.cjs"); n = 0
for pv in ("", "v"):
    a = "'%s-assist-%s%s'" % (i, pv, vo); k = e.count(a)
    if k: e = e.replace(a, "'%s-assist-%s%s'" % (i, pv, vn)); n += k
if n: S("pruebas/e2e_ra.cjs", e)
# Anclado al nombre de la app: antes la búsqueda podía cambiar otra app con el mismo conteo y versión.
NOMBRES = {"mg": "MG", "cx": "Cx", "gyo": "GyO", "mi": "MI", "pedi": "Pedi", "psiq": "Psiq", "urg": "Urg", "geri": "Geri", "anest": "Anest",
           "orl": "ORL", "oftalmo": "Oftalmo", "radio": "Radio", "derma": "Derma", "uci": "UCI", "receta": "Recetario", "tyo": "TyO"}
p = "docs/Resident-Assist-plan.md"; s = L(p); m = re.search(r"\b%s %d/%d \(v?%s\b" % (re.escape(NOMBRES.get(i, i)), po, po, re.escape(vo)), s)
if m: S(p, s.replace(m.group(0), m.group(0).replace("%d/%d" % (po, po), "%d/%d" % (pn, pn)).replace(vo, vn), 1))
print("ok", i, vn, "e2e:", n, "plan:", bool(m))
