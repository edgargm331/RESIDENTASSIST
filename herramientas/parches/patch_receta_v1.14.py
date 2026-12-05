# Recetario v1.14: la cantidad a surtir se imprime con su unidad («Surtir: 150 mL (ciento cincuenta)»,
# «Surtir: 36 tabletas (treinta y seis)»). Solo presentación: sin cambio de dosis ni de reglas. 86 -> 87 pruebas.
# La unidad sale de la presentación (formas contables) o, en líquidos, del campo «unidad» (mL) de las plantillas pediátricas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.13 · Tema Base44", "/* Recetario v1.14 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.13</span>', '<span class="spec-pill">v1.14</span>', 1)
H = rep(H, 'const VERSION = "1.13";', 'const VERSION = "1.14";', 1)
H = rep(H, "Autodiagnóstico determinístico (86 pruebas)", "Autodiagnóstico determinístico (87 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (86)", "Ejecutar pruebas (87)", 1)
H = rep(H, "/* --------------------------------------------------- 86 Pruebas determinísticas */", "/* --------------------------------------------------- 87 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.13", "Recetario v1.14", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.13";', 'const CACHE_NAME = "receta-assist-v1.14";', 1)

# Función de unidad (antes de numeroEnLetras)
H = rep(H, "      function numeroEnLetras(n) {", '''      /* v1.14 · Unidad de la cantidad a surtir: formas contables por la presentación; líquidos solo si traen «mL». */
      const RX_UNIDADES = { tableta: ["tableta", "tabletas"], capsula: ["cápsula", "cápsulas"], comprimido: ["comprimido", "comprimidos"], gragea: ["gragea", "grageas"],
        sobre: ["sobre", "sobres"], ovulo: ["óvulo", "óvulos"], supositorio: ["supositorio", "supositorios"], parche: ["parche", "parches"] };
      function rxUnidad(it) {
        const p = String((it && it.pres) || "").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "");
        const n = Number(it && it.cant) || 0;
        const m = p.match(/^\\s*(tableta|capsula|comprimido|gragea|sobre|ovulo|supositorio|parche)s?\\b/);
        if (m) return RX_UNIDADES[m[1]][n === 1 ? 0 : 1];
        const u = String((it && it.unidad) || "").trim();
        if (/^ml$/i.test(u) && /(ml|suspension|solucion|jarabe|gotas)/.test(p)) return "mL";
        return "";
      }
      function numeroEnLetras(n) {''', 1)
# Registro: guarda la unidad al emitir
H = rep(H, "items: items.map((it) => Object.assign({}, it, { cantLetra: numeroEnLetras(it.cant) })),",
           "items: items.map((it) => Object.assign({}, it, { cantLetra: numeroEnLetras(it.cant), cantUnidad: rxUnidad(it) })),", 1)
# PDF y copia impresa
H = rep(H, 'const surt = `Surtir: ${it.cant} (${it.cantLetra || numeroEnLetras(it.cant)})',
           'const surt = `Surtir: ${it.cant}${it.cantUnidad ? " " + it.cantUnidad : ""} (${it.cantLetra || numeroEnLetras(it.cant)})', 1)
H = rep(H, '<strong>Surtir: ${esc(it.cant)} (${esc(it.cantLetra)})</strong>',
           '<strong>Surtir: ${esc(it.cant)}${it.cantUnidad ? " " + esc(it.cantUnidad) : ""} (${esc(it.cantLetra)})</strong>', 1)
# Editor de la receta
H = rep(H, 'Surtir ${esc(nz(it.cant))}${Number(it.cant) > 0 ? " (" + esc(numeroEnLetras(it.cant)) + ")" : ""}',
           'Surtir ${esc(nz(it.cant))}${Number(it.cant) > 0 && rxUnidad(it) ? " " + esc(rxUnidad(it)) : ""}${Number(it.cant) > 0 ? " (" + esc(numeroEnLetras(it.cant)) + ")" : ""}', 1)
# La unidad viaja en plantillas, «Mis plantillas» e importación
H = rep(H, '            cant: tplCant(x), ind: String(x.ind || ""), frac, ab: cat ? !!cat.ab : !!x.ab, libre: !cat\n',
           '            cant: tplCant(x), ind: String(x.ind || ""), frac, ab: cat ? !!cat.ab : !!x.ab, libre: !cat, unidad: String(x.unidad || "").slice(0, 20)\n', 1)
H = rep(H, '          ind: tplClip(it.ind), frac: TPL_FRAC_RANK[it.frac] ? it.frac : "IV", ab: !!it.ab\n        }));',
           '          ind: tplClip(it.ind), frac: TPL_FRAC_RANK[it.frac] ? it.frac : "IV", ab: !!it.ab, unidad: tplClip(it.unidad, 20)\n        }));', 1)
H = rep(H, '          mgToma: it.mgToma, freqH: it.freqH, dias: it.dias, cant: it.cant, ind: it.ind,\n          frac, ab: !!(cat && cat.ab), libre: !cat\n        };',
           '          mgToma: it.mgToma, freqH: it.freqH, dias: it.dias, cant: it.cant, ind: it.ind,\n          frac, ab: !!(cat && cat.ab), libre: !cat, unidad: it.unidad || ""\n        };', 1)
# Prueba 87
H = rep(H, '''
        const passCount = res.filter((x) => x.pass).length;''', '''
        t("87. Surtir con unidad: tabletas/cápsulas/sobre por presentación, mL en líquidos pediátricos y en el registro emitido (v1.14)", () => {
          const P = RX_PLANTILLAS_PED.find((x) => x.id === "ped_faringo");
          const ped = tplItems(tplPedMaterializar(P, 15, 48)).items[0];
          const rec = buildRecetaRecord({ folioNum: 1, px: { id: "x", nombres: "A", apellidos: "B" }, medico: {}, items: [ped, { pres: "tabletas de 500 mg", cant: 36 }] });
          return rxUnidad({ pres: "tabletas de 500 mg", cant: 36 }) === "tabletas" && rxUnidad({ pres: "cápsulas de 500 mg", cant: 1 }) === "cápsula" &&
            rxUnidad({ pres: "sobre de 3 g", cant: 1 }) === "sobre" && rxUnidad({ pres: "suspensión 250 mg/5 mL", cant: 150, unidad: "mL" }) === "mL" &&
            rxUnidad({ pres: "suspensión 250 mg/5 mL", cant: 2 }) === "" && rxUnidad({ pres: "tabletas de 50 mg", cant: 30, unidad: "mL" }) === "tabletas" &&
            ped.unidad === "mL" && rec.items[0].cantUnidad === "mL" && rec.items[1].cantUnidad === "tabletas";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.14")
