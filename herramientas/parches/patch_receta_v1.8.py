# Recetario v1.8: al importar de una especialidad, reconoce el genérico aunque el nombre traiga dosis y forma
# («Ciprofloxacino 500 mg tabletas», «Amoxicilina / Ácido clavulánico 875/125 mg», «… (Vida Suero Oral) sobres»).
# Solo se acepta una coincidencia única; si hay dos (p. ej. clindamicina sistémica y vaginal) desempata por la forma
# escrita (cápsulas → la que se presenta en cápsulas). Si no, queda libre como antes. No toca dosis. 77 -> 78 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.7.1 · Tema Base44", "/* Recetario v1.8 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.7.1</span>', '<span class="spec-pill">v1.8</span>', 1)
H = rep(H, 'const VERSION = "1.7.1";', 'const VERSION = "1.8";', 1)
H = rep(H, "Autodiagnóstico determinístico (77 pruebas)", "Autodiagnóstico determinístico (78 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (77)", "Ejecutar pruebas (78)", 1)
H = rep(H, "/* --------------------------------------------------- 77 Pruebas determinísticas */", "/* --------------------------------------------------- 78 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.7.1", "Recetario v1.8", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.7.1";', 'const CACHE_NAME = "receta-assist-v1.8";', 1)

H = rep(H, '''        const exact = new Map(), loose = new Map();
''', '''        const exact = new Map(), loose = new Map(), flex = new Map();
''', 1)
H = rep(H, '''          if (par) add(loose, foldGen(par[1]), c.id);
        });
        catNameIdx = { exact, loose };''', '''          if (par) add(loose, foldGen(par[1]), c.id);
          add(flex, nomFlex(String(c.gen).replace(/\([^)]*\)/g, " ")), c.id);
          if (par) add(flex, nomFlex(par[1]), c.id);
        });
        catNameIdx = { exact, loose, flex };''', 1)
H = rep(H, '''        const l = ix.loose.get(f);
        return l && l.size === 1 ? CAT_MAP.get(Array.from(l)[0]) || null : null;
      }''', '''        const l = ix.loose.get(f);
        if (l && l.size === 1) return CAT_MAP.get(Array.from(l)[0]) || null;
        return catPorNombreFlex(gen);
      }
      /* v1.8 · nombre sin dosis ni forma: «ciprofloxacino 500 mg tabletas» → «ciprofloxacino»; «con»/«y» no cuentan. */
      const NOM_FORMAS = ["tabletas", "tableta", "capsulas", "capsula", "grageas", "gragea", "comprimidos", "comprimido", "sobres", "sobre", "ovulos", "ovulo",
        "aerosol", "inhalador", "suspension", "jarabe", "crema", "gel", "gotas", "solucion", "ampolletas", "ampolleta", "supositorios", "parches", "liberacion", "prolongada"];
      function nomFlex(s) {
        const w = foldGen(s).replace(/(^|\s)\d.*$/, "").split(" ").filter((x) => x && x !== "con" && x !== "y");
        while (w.length > 1 && NOM_FORMAS.indexOf(w[w.length - 1]) >= 0) w.pop();
        return w.join(" ");
      }
      function catPorNombreFlex(gen) {
        const raw = String(gen == null ? "" : gen);
        const par = raw.match(/\(([^)]*)\)/);
        const cands = [nomFlex(raw.replace(/\([^)]*\)/g, " ")), nomFlex(raw)].concat(par ? [nomFlex(par[1])] : []);
        const formas = foldGen(raw).split(" ").filter((x) => NOM_FORMAS.indexOf(x) >= 0 && x !== "liberacion" && x !== "prolongada");
        const ix = catNameIndex();
        for (const c of cands) {
          if (!c) continue;
          const s = ix.flex.get(c);
          if (!s) continue;
          let ids = Array.from(s);
          if (ids.length > 1 && formas.length) ids = ids.filter((id) => { const p = foldGen((CAT_MAP.get(id) || {}).pres); return formas.some((fm) => p.indexOf(fm.replace(/s$/, "")) >= 0); });
          if (ids.length === 1) return CAT_MAP.get(ids[0]) || null;
          return null;
        }
        return null;
      }''', 1)
T = r'''        t("78. Importar por nombre con dosis y forma: ciprofloxacino, amoxicilina/clavulánico, VSO, clindamicina en cápsulas; ambiguo o inexistente queda libre (v1.8)", () => {
          const id = (g) => { const c = catPorNombre(g); return c ? c.id : null; };
          return id("Ciprofloxacino 500 mg tabletas") === "ciprofloxacino" && id("Amoxicilina / Ácido Clavulánico 875/125 mg tabletas") === "amoxiclav" &&
            id("Amoxicilina/Ácido clavulánico 875/125 mg") === "amoxiclav" && id("Sales de Rehidratación Oral (Vida Suero Oral) sobres") === "vso" &&
            id("Clindamicina 300 mg cápsulas (alternativa MRSA/alergia)") === "clindamicina" && id("Paracetamol 500 mg tabletas") === "paracetamol" &&
            id("Tramadol 50 mg cápsulas") === "tramadol" && id("Budesonida / Formoterol 160/4.5 mcg inhalador") === "budesonida_formoterol" &&
            id("Clindamicina") === null && id("Fármaco inventado 10 mg") === null && id("") === null && id("Amoxicilina") === "amoxicilina";
        });

        const passCount = res.filter((x) => x.pass).length;'''
H = rep(H, "\n        const passCount = res.filter((x) => x.pass).length;", "\n" + T, 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.8")
