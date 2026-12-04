import io, sys
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old)
    assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70])
    return s.replace(old, new)

H = rep(H, "/* Recetario v1.5.1 · Tema Base44", "/* Recetario v1.5.2 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.5.1</span>', '<span class="spec-pill">v1.5.2</span>', 1)
H = rep(H, 'const VERSION = "1.5.1";', 'const VERSION = "1.5.2";', 1)
H = rep(H, "Autodiagnóstico determinístico (68 pruebas)", "Autodiagnóstico determinístico (69 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (68)", "Ejecutar pruebas (69)", 1)
H = rep(H, "/* --------------------------------------------------- 68 Pruebas determinísticas */", "/* --------------------------------------------------- 69 Pruebas determinísticas */", 1)

fn = r'''      /* v1.5.2 · solo presentación: no repite en texto libre lo que ya sale como clase (Sulfas / sulfas, AINEs / aines…). No toca alertas ni datos guardados. */
      const ALLERGY_SYN = {
        betalactamico_penicilina: ["penicilina", "betalactamico", "betalactamicos"],
        betalactamico_cefalosporina: ["cefalosporina"],
        sulfonamida: ["sulfa", "sulfonamida"],
        aine: ["aine", "antiinflamatorio", "antiinflamatorio no esteroideo", "antiinflamatorios no esteroideos"],
        salicilato: ["salicilato", "aspirina", "acido acetilsalicilico"],
        pirazolona: ["pirazolona", "metamizol", "dipirona"],
        opioide: ["opioide"], macrolido: ["macrolido"], fluoroquinolona: ["fluoroquinolona", "quinolona"],
        tetraciclina: ["tetraciclina"], aminoglucosido: ["aminoglucosido", "aminoglicosido"],
        lincosamida: ["clindamicina", "lincosamida"], paracetamol: ["paracetamol", "acetaminofen"], benzodiacepina: ["benzodiacepina"]
      };
      function allergyNorm(s) {
        return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/\s+/g, " ").trim();
      }
      function allergyForms(s) {
        const n = allergyNorm(s), f = [n];
        if (/es$/.test(n)) f.push(n.slice(0, -2));
        if (/s$/.test(n)) f.push(n.slice(0, -1));
        return f;
      }
      function allergyDisplay(clases, texto) {
        const lbl = (c) => (ALLERGY_CLASSES.find((x) => x[0] === c) || [c, c])[1];
        const known = [];
        (clases || []).forEach((c) => {
          known.push(lbl(c).replace(/\s*\(.*\)\s*/g, ""));
          const m = /\(([^)]*)\)/.exec(lbl(c)); if (m) known.push(m[1]);
          (ALLERGY_SYN[c] || []).forEach((x) => known.push(x));
        });
        const kf = known.reduce((a, k) => a.concat(allergyForms(k)), []);
        const resto = String(texto || "").split(/[,;]/).map((x) => x.trim()).filter((x) => x && !allergyForms(x).some((f) => kf.indexOf(f) >= 0));
        return (clases || []).map(lbl).concat(resto);
      }
'''
H = rep(H, "      function effectivePx(px) {\n", fn + "      function effectivePx(px) {\n", 1)
H = rep(H, 'const alg = bp.alergias.clases.map(lbl).concat(bp.alergias.texto ? [bp.alergias.texto] : []).join(", ");',
        'const alg = allergyDisplay(bp.alergias.clases, bp.alergias.texto).join(", ");', 1)

test = '''        t("69. Presentación: clase sulfonamida + texto «sulfas» se muestran una sola vez; texto distinto («látex») sí se muestra (v1.5.2)", () => {
          const a = allergyDisplay(["sulfonamida"], "sulfas");
          const b = allergyDisplay(["sulfonamida"], "látex");
          const c = allergyDisplay(["aine", "betalactamico_penicilina"], "AINEs, Penicilina, Látex");
          return a.length === 1 && a[0] === "Sulfas" && b.length === 2 && b[1] === "látex" &&
            c.length === 3 && c[2] === "Látex" && allergyDisplay([], "sulfas").join("|") === "sulfas" && allergyDisplay(["sulfonamida"], "").length === 1;
        });

        const passCount = res.filter((x) => x.pass).length;'''
H = rep(H, "        const passCount = res.filter((x) => x.pass).length;", test, 1)

S = rep(S, "Recetario v1.5.1", "Recetario v1.5.2", 1)
S = rep(S, "receta-assist-v1.5.1", "receta-assist-v1.5.2", 1)
for p, s in ((base + r"\index.html", H), (base + r"\sw.js", S)):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
print("OK")
