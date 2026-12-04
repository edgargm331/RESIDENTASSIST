# Recetario v1.7.1 (solo presentación): la lista de Pacientes muestra las alergias con su nombre legible (allergyDisplay)
# en lugar de los códigos internos (p. ej. «betalactamico_penicilina»). No cambia datos ni alertas. 76 -> 77 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.7 · Tema Base44", "/* Recetario v1.7.1 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.7</span>', '<span class="spec-pill">v1.7.1</span>', 1)
H = rep(H, 'const VERSION = "1.7";', 'const VERSION = "1.7.1";', 1)
H = rep(H, "Autodiagnóstico determinístico (76 pruebas)", "Autodiagnóstico determinístico (77 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (76)", "Ejecutar pruebas (77)", 1)
H = rep(H, "/* --------------------------------------------------- 76 Pruebas determinísticas */", "/* --------------------------------------------------- 77 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.7", "Recetario v1.7.1", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.7";', 'const CACHE_NAME = "receta-assist-v1.7.1";', 1)
H = rep(H, '''            <div class="muted">Alergias: ${esc((p.alergiasClases || []).concat(p.alergiasTexto ? [p.alergiasTexto] : []).join(", ") || "Ninguna")}</div>''',
           '''            <div class="muted">Alergias: ${esc(pxAlergiasTxt(p))}</div>''', 1)
H = rep(H, "      function effectivePx(px) {", '''      /* v1.7.1 · texto legible de alergias para la lista de Pacientes (no toca datos ni alertas). */
      function pxAlergiasTxt(p) { return allergyDisplay((p && p.alergiasClases) || [], (p && p.alergiasTexto) || "").join(", ") || "Ninguna"; }
      function effectivePx(px) {''', 1)
T = r'''        t("77. Lista de Pacientes: alergias con nombre legible, sin códigos internos ni duplicados (v1.7.1)", () => {
          const a = pxAlergiasTxt({ alergiasClases: ["betalactamico_penicilina", "sulfonamida"], alergiasTexto: "sulfas, látex" });
          return a.indexOf("_") < 0 && /Penicilina/i.test(a) && /látex/.test(a) && a.split(",").length === 3 && pxAlergiasTxt({}) === "Ninguna" && pxAlergiasTxt(null) === "Ninguna";
        });

        const passCount = res.filter((x) => x.pass).length;'''
H = rep(H, "\n        const passCount = res.filter((x) => x.pass).length;", "\n" + T, 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.7.1")
