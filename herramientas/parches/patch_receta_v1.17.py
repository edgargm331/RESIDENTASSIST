# Recetario v1.17: acepta los borradores de receta de Derma Assist (origen.app "derma"). Sin cambio de dosis ni de catalogo.
# Los catId de Derma (30) ya existen en catalogo.js. UCI no receta y no se agrega. 94 -> 95 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.16 · Tema Base44", "/* Recetario v1.17 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.16</span>', '<span class="spec-pill">v1.17</span>', 1)
H = rep(H, 'const VERSION = "1.16";', 'const VERSION = "1.17";', 1)
H = rep(H, "Autodiagnóstico determinístico (94 pruebas)", "Autodiagnóstico determinístico (95 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (94)", "Ejecutar pruebas (95)", 1)
H = rep(H, "/* --------------------------------------------------- 94 Pruebas determinísticas */", "/* --------------------------------------------------- 95 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.16", "Recetario v1.17", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.16";', 'const CACHE_NAME = "receta-assist-v1.17";', 1)
H = rep(H, 'geri: "Geri Assist", anest: "Anest Assist" };', 'geri: "Geri Assist", anest: "Anest Assist", derma: "Derma Assist" };', 1)
H = rep(H, 'Object.keys(BORR_APPS).join() === "mg,cx,gyo,mi,pedi,orl,oftalmo,radio,psiq,urg,geri,anest"',
           'Object.keys(BORR_APPS).join() === "mg,cx,gyo,mi,pedi,orl,oftalmo,radio,psiq,urg,geri,anest,derma"', 1)
H = rep(H, '''
        const passCount = res.filter((x) => x.pass).length;''', '''
        t("95. Borrador de Derma Assist: origen.app «derma» con catId real se acepta con la etiqueta «Derma Assist»; origen desconocido (uci) se rechaza (v1.17)", () => {
          const it = Object.assign({}, mkBorr().items[0], { origenKey: "cetirizina", catId: "cetirizina", gen: "Cetirizina", pres: "tabletas de 10 mg", dosis: "1 tableta (10 mg)", mgToma: 10, freqH: 24, dias: 5, cant: 5, unidad: "tabletas" });
          const v = validateBorrador(mkBorr({ origen: { app: "derma", nombre: "Derma Assist", version: "1.0", protocolo: "urt" }, items: [it] }));
          const prep = v.ok ? prepararImportacion(v.b) : null;
          return v.ok === true && BORR_APPS.derma === "Derma Assist" && volverUrl("derma") === "../derma/" && !!prep && prep.ctx.appNombre === "Derma Assist" &&
            prep.listos.length === 1 && prep.listos[0].via === "catalogo" && !validateBorrador(mkBorr({ origen: { app: "uci" } })).ok && !validateBorrador(mkBorr({ origen: { app: "dermaX" } })).ok;
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.17")
