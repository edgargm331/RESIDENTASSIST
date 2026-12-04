import io
P = "apps/receta/index.html"
S = "apps/receta/sw.js"
h = io.open(P, encoding="utf-8", newline="").read()
s = io.open(S, encoding="utf-8", newline="").read()
def rep(txt, a, b, n):
    assert txt.count(a) == n, (a[:60], txt.count(a), n)
    return txt.replace(a, b)

h = rep(h, "Recetario v1.5 · Tema Base44", "Recetario v1.5.1 · Tema Base44", 1)
h = rep(h, '<span class="spec-pill">v1.5</span>', '<span class="spec-pill">v1.5.1</span>', 1)
h = rep(h, 'const VERSION = "1.5.0";', 'const VERSION = "1.5.1";', 1)
h = rep(h, "Autodiagnóstico determinístico (66 pruebas)", "Autodiagnóstico determinístico (68 pruebas)", 1)
h = rep(h, "Ejecutar pruebas (66)", "Ejecutar pruebas (68)", 1)
h = rep(h, "/* --------------------------------------------------- 66 Pruebas determinísticas */", "/* --------------------------------------------------- 68 Pruebas determinísticas */", 1)

# helper
h = rep(h, "      function normalizePaciente(raw) {\n",
"""      /* v1.5.1 · dato numérico del paciente: null/undefined/""/espacios/NaN → null; si no, el número (nunca 0 por vacío) */
      function numOrNull(v) {
        if (v === null || v === undefined) return null;
        if (typeof v === "string" && v.trim() === "") return null;
        const n = Number(v);
        return Number.isFinite(n) ? n : null;
      }

      function normalizePaciente(raw) {
""", 1)
h = rep(h, 'edad: r.edad === "" || r.edad == null ? null : Number(r.edad),', 'edad: numOrNull(r.edad),', 1)
h = rep(h, 'pesoKg: r.peso === "" || r.peso == null ? null : Number(r.peso),', 'pesoKg: numOrNull(r.peso),', 1)
h = rep(h, 'tallaCm: r.talla === "" || r.talla == null ? null : Number(r.talla),', 'tallaCm: numOrNull(r.talla),', 1)
h = rep(h, 'tfg: r.tfg === "" || r.tfg == null ? null : Number(r.tfg),', 'tfg: numOrNull(r.tfg),', 1)
h = rep(h, "const tfg = px && Number.isFinite(Number(px.tfg)) ? Number(px.tfg) : null;", "const tfg = px ? numOrNull(px.tfg) : null;", 1)
h = rep(h, "const edad = px && Number.isFinite(Number(px.edad)) ? Number(px.edad) : null;", "const edad = px ? numOrNull(px.edad) : null;", 1)
h = rep(h, "const peso = px && Number.isFinite(Number(px.peso)) ? Number(px.peso) : null;", "const peso = px ? numOrNull(px.peso) : null;", 1)
h = rep(h, 'const pT = p.tfg !== null && p.tfg !== undefined && p.tfg !== "" && Number.isFinite(Number(p.tfg)) ? Number(p.tfg) : null;', "const pT = numOrNull(p.tfg);", 1)

tests = '''
        t("67. Alertas: paciente sin TFG (null, vacío o espacios) no dispara la alerta renal; con TFG 25 sí (v1.5.1)", () => {
          const ibu = [{ catId: "ibuprofeno", gen: "Ibuprofeno" }];
          const renal = (px) => evalRecetaAlerts(ibu, px).red.some((x) => /RENAL/.test(x));
          return numOrNull(null) === null && numOrNull(undefined) === null && numOrNull("") === null && numOrNull("  ") === null && numOrNull("abc") === null && numOrNull(0) === 0 && numOrNull("25") === 25 &&
            !renal({ tfg: null }) && !renal({ tfg: "" }) && !renal({ tfg: "  " }) && !renal({}) && !renal(null) &&
            renal({ tfg: 25 }) && renal({ tfg: "25" }) && !renal({ tfg: 60 }) &&
            normalizePaciente({ nombres: "A", apellidos: "B", tfg: "  " }).tfg === null && normalizePaciente({ nombres: "A", apellidos: "B", tfg: "30" }).tfg === 30;
        });

        t("68. Alertas: peso o edad vacíos no cuentan como 0 (tope de paracetamol 4000 mg/día; tramadol sin tope por edad); peso real < 50 kg sí baja el tope (v1.5.1)", () => {
          const para = [{ catId: "paracetamol", gen: "Paracetamol", freqH: 8, mgToma: 1000 }];
          const sobre = (px) => evalRecetaAlerts([{ catId: "paracetamol", gen: "Paracetamol", freqH: 6, mgToma: 750 }], px).red.some((x) => /SOBREDOSIS Paracetamol/.test(x));
          const sinDato = sobre({ peso: null });
          const topeVacio = evalRecetaAlerts(para, { peso: "" }).red.length === 0 && evalRecetaAlerts(para, { peso: "  " }).red.length === 0;
          const tram = (px) => evalRecetaAlerts([{ catId: "tramadol", gen: "Tramadol", freqH: 6, mgToma: 100 }], px).red.some((x) => /TOPE EDAD/.test(x));
          return sinDato === false && sobre({ peso: "" }) === sinDato && sobre({ peso: "   " }) === sinDato && sobre({}) === sinDato && sobre(null) === sinDato &&
            sobre({ peso: "40" }) === true && sobre({ peso: 40 }) === true && sobre({ peso: "70" }) === false && topeVacio &&
            tram({ edad: "" }) === false && tram({ edad: null }) === false && tram({ edad: 80 }) === true;
        });
'''
h = rep(h, "recetaVersionOk({ version: \"1.0.0\" }) && recetaVersionOk({ version: \"1.1.0\" }) && !recetaVersionOk({ version: \"2.0.0\" }) && !recetaVersionOk(null);\n        });\n",
 "recetaVersionOk({ version: \"1.0.0\" }) && recetaVersionOk({ version: \"1.1.0\" }) && !recetaVersionOk({ version: \"2.0.0\" }) && !recetaVersionOk(null);\n        });\n" + tests, 1)

s = rep(s, "Recetario v1.5 (", "Recetario v1.5.1 (", 1)
s = rep(s, 'const CACHE_NAME = "receta-assist-v1.5";', 'const CACHE_NAME = "receta-assist-v1.5.1";', 1)
io.open(P, "w", encoding="utf-8", newline="").write(h)
io.open(S, "w", encoding="utf-8", newline="").write(s)
print("ok")
