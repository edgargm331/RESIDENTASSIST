#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recetario v1.2: correccion regulatoria de controlados conforme a la LGS (art. 226, 234, 245, 251, 252).
Catalogo: tramadol(+paracetamol) III->II, buprenorfina y metilfenidato II->I, fenobarbital II->III.
App: terminologia Grupo II/III, linea de surtido por grupo, mensaje de Grupo I (art. 234).
Pruebas: 39 -> 41. Uso: patch_receta_v1.2.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:100]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


# ---------------------------------------------------------------- Catalogo cap. 01
c1 = Doc("docs/recetario-catalogo/01-dolor-infecciones.md")
c1.rep("| oral, IM, IV | III | No | opioide | 400 mg/día |", "| oral, IM, IV | II | No | opioide | 400 mg/día |")
c1.rep("Psicotrópico Art. 245 fr. III LGS (COFEPRIS 14 jul 2026): hoja aparte, firma autógrafa; edad > 75",
       "Psicotrópico Art. 245 fr. III LGS (reforma DOF 15 ene 2026, vigente 14 jul 2026) → Grupo II art. 226 / art. 251: receta retenida, se surte una vez, hoja aparte, firma autógrafa; edad > 75")
c1.rep("| oral | III | No | opioide, paracetamol |", "| oral | II | No | opioide, paracetamol |")
c1.rep("Psicotrópico Art. 245 fr. III LGS: hoja aparte, firma autógrafa; contiene paracetamol",
       "Psicotrópico Art. 245 fr. III LGS (reforma DOF 15 ene 2026, vigente 14 jul 2026) → Grupo II art. 226 / art. 251: receta retenida, se surte una vez, hoja aparte, firma autógrafa; contiene paracetamol")
c1.rep("| sublingual, transdérmica, IM, IV | II | No | opioide |", "| sublingual, transdérmica, IM, IV | I | No | opioide |")
c1.rep("Controlado: hoja aparte, firma autógrafa, vigencia 30 días (máx. 2 presentaciones); POR PRECISAR si presentación parenteral hospitalaria exige Fracción I |",
       "Estupefaciente Art. 234 LGS: requiere recetario especial COFEPRIS con código de barras; bloqueado en la app |")
c1.rep("Estupefaciente Grupo I: Bloqueado en app: requiere Recetario Especial COFEPRIS; riesgo serotoninérgico |",
       "Estupefaciente Grupo I: Bloqueado en app: requiere Recetario Especial COFEPRIS; riesgo serotoninérgico; POR PRECISAR: fundamento de su clasificación como estupefaciente |")
c1.save()

# ---------------------------------------------------------------- Catalogo cap. 04
c4 = Doc("docs/recetario-catalogo/04-neuro-psiq-uro-gineco.md")
c4.rep("| oral | II | No | anticonvulsivante_aromatico | 300 mg/día", "| oral | III | No | anticonvulsivante_aromatico | 300 mg/día")
c4.rep("Controlado Art. 226 fr. II: receta retenida (30 días, máx. 2 presentaciones), hoja aparte, firma autógrafa; inductor CYP potente y sedación",
       "Psicotrópico Art. 245 fr. IV → Grupo III art. 226 / art. 252: receta que se surte hasta 3 veces, sellada y registrada; hoja aparte, firma autógrafa; inductor CYP potente y sedación")
c4.rep("Controlado Art. 226 fr. II: receta retenida (30 días, máx. 2 presentaciones), hoja aparte, firma autógrafa; parasomnias complejas |",
       "Controlado Art. 226 Grupo II: receta retenida (30 días, máx. 2 presentaciones), hoja aparte, firma autógrafa; parasomnias complejas; POR PRECISAR: clasificación de zolpidem por acuerdo COFEPRIS |")
c4.rep("| oral | II | No | — | 60–72 mg/día |", "| oral | I | No | — | 60–72 mg/día |")
c4.rep("Controlado Art. 226 fr. II: receta retenida, hoja aparte, firma autógrafa; vigilar PA, FC",
       "Estupefaciente Art. 234 LGS: requiere recetario especial COFEPRIS con código de barras; bloqueado en la app; vigilar PA, FC")
# benzodiacepinas (8 filas): se quedan en Grupo II
c4.rep("Art. 226 fr. II:", "Art. 226 Grupo II (Art. 245 fr. III / art. 251):", 8)
c4.save()

# ---------------------------------------------------------------- README del catalogo
rd = Doc("docs/recetario-catalogo/README.md")
rd.rep("para consulta de **alertas clínicas y cumplimiento regulatorio** en `apps/receta/` (v1.0).",
       "para consulta de **alertas clínicas y cumplimiento regulatorio** en `apps/receta/` (v1.2: clasificación regulatoria corregida conforme a la LGS).")
rd.rep("- **Regulación mexicana (Art. 226 y 245 LGS · Acuerdo SSA de antibióticos · RIS art. 29–30):**",
       "- **Regulación mexicana (Art. 226, 234, 245, 251 y 252 LGS · Acuerdo SSA de antibióticos · RIS art. 29–30). La columna `frac` es el GRUPO del art. 226:**")
rd.rep("  - **Fracción I (Estupefacientes):** `morfina`, `fentanilo`, `oxicodona`, `hidromorfona`, `metadona`, `tapentadol`, `codeina` -> **bloqueados en la app**; remiten al Recetario Especial COFEPRIS con código de barras.",
       "  - **Grupo I (Estupefacientes, art. 234 LGS):** `morfina`, `fentanilo`, `oxicodona`, `hidromorfona`, `metadona`, `tapentadol` (`POR PRECISAR` su fundamento), `codeina`, `metilfenidato` y `buprenorfina` -> **bloqueados en la app**; remiten al recetario especial COFEPRIS con código de barras.")
rd.rep("  - **Fracción II (Controlados / psicotrópicos retenidos):** benzodiacepinas (`clonazepam`, `diazepam`, `alprazolam`, `lorazepam`, `bromazepam`, `clobazam`, `midazolam`, `triazolam`), `zolpidem`, `fenobarbital`, `metilfenidato` y `buprenorfina` -> **hoja aparte**, cantidad en número y letra, vigencia de 30 días, máximo 2 presentaciones y **firma autógrafa** (sin estampar imagen).",
       "  - **Grupo II (receta retenida por la farmacia, registrada en libros; art. 245 fr. III y art. 251 LGS):** benzodiacepinas (`clonazepam`, `diazepam`, `alprazolam`, `lorazepam`, `bromazepam`, `clobazam`, `midazolam`, `triazolam`), `tramadol` y `tramadol_paracetamol` (reforma DOF 15 ene 2026, vigente para venta desde 14 jul 2026) y `zolpidem` (`POR PRECISAR`: clasificación por acuerdo COFEPRIS; se deja en II por ser lo más estricto) -> **hoja aparte**, cantidad en número y letra, vigencia de 30 días, máximo 2 presentaciones, se surte una sola vez y **firma autógrafa** (sin estampar imagen).")
rd.rep("  - **Fracción III (Psicotrópicos en receta simple sellada):** `tramadol` y `tramadol_paracetamol` (Art. 245 fr. III LGS / disposición COFEPRIS del 14 jul 2026) -> **hoja aparte**, cantidad en número y letra y **firma autógrafa**.",
       "  - **Grupo III (receta que se surte hasta 3 veces, sellada y registrada cada vez; se retiene al tercer surtido; art. 245 fr. IV y art. 252 LGS):** `fenobarbital` -> **hoja aparte**, cantidad en número y letra y **firma autógrafa**.")
rd.rep("1. **`tramadol` y `tramadol_paracetamol`:** Anest lo marcaba como Grupo II y MG/TyO como Grupo III. Queda unificado en **Fracción III** conforme al Art. 245 fr. III LGS (COFEPRIS 14 jul 2026: receta simple sellada y registrada; en la app va en hoja aparte con cantidad en letra y firma autógrafa).",
       "1. **`tramadol` y `tramadol_paracetamol`:** Anest lo marcaba como Grupo II y MG/TyO como Grupo III. Queda unificado en **Grupo II** del art. 226: es psicotrópico del Art. 245 fr. III LGS (reforma DOF 15 ene 2026, vigente para venta desde 14 jul 2026) y el art. 251 pide receta con cédula que se surte una sola vez y se retiene. Corrige la errata de versiones anteriores que lo ponía como fracción III de surtido múltiple (esa corresponde al Grupo III del art. 226, p. ej. fenobarbital).")
rd.rep("3. **`buprenorfina`:** Queda en **Fracción II** (parche/SL ambulatorio habitual en recetario de controlados), marcado `POR PRECISAR` si la presentación parenteral hospitalaria requiere Fracción I (estupefaciente).",
       "3. **`buprenorfina` y `metilfenidato`:** son estupefacientes del Art. 234 LGS -> **Grupo I** (bloqueados en la app; recetario especial COFEPRIS con código de barras).\n4. **`fenobarbital`:** psicotrópico del Art. 245 fr. IV -> **Grupo III** del art. 226 (art. 252: receta que se surte hasta 3 veces, sellada y registrada).\n5. **`zolpidem` y `tapentadol`:** no se localizó su fundamento en las listas consultadas; se dejan en el grupo más estricto (II e I) y quedan `POR PRECISAR`.")
rd.rep("   - `buprenorfina`: confirmar Fracción `II` vs `I` según presentación parenteral/transdérmica y tope SL (`1.6–2 mg/día`).",
       "   - `buprenorfina`: confirmar el tope SL (`1.6–2 mg/día`) según presentación; su grupo ya es I (Art. 234).\n   - `zolpidem`: clasificación por acuerdo COFEPRIS. `tapentadol`: fundamento de su clasificación como estupefaciente.")
rd.save()

# ---------------------------------------------------------------- Prueba del catalogo
tc = Doc("pruebas/recetario-catalogo.test.cjs")
tc.rep('''  // Controlados Fraccion II y III
  for (const id of ["diazepam", "clonazepam", "alprazolam", "lorazepam", "bromazepam", "clobazam", "midazolam", "triazolam", "zolpidem", "fenobarbital", "metilfenidato", "buprenorfina"]) {
    assert.equal(byId.get(id).frac, "II", `${id} debe ser fraccion II`);
  }
  assert.equal(byId.get("tramadol").frac, "III");
  assert.match(byId.get("tramadol").notas, /300 mg\\/d/i);
  assert.equal(byId.get("tramadol_paracetamol").frac, "III");''',
'''  // Estupefacientes del art. 234 LGS (Grupo I): metilfenidato y buprenorfina
  for (const id of ["metilfenidato", "buprenorfina"]) {
    assert.equal(byId.get(id).frac, "I", `${id} debe ser Grupo I (art. 234)`);
    assert.match(byId.get(id).notas, /Art\\. 234/i, `${id} debe citar art. 234`);
  }

  // Controlados Grupo II (art. 245 fr. III + art. 251) y Grupo III (art. 245 fr. IV + art. 252)
  for (const id of ["diazepam", "clonazepam", "alprazolam", "lorazepam", "bromazepam", "clobazam", "midazolam", "triazolam", "zolpidem", "tramadol", "tramadol_paracetamol"]) {
    assert.equal(byId.get(id).frac, "II", `${id} debe ser Grupo II`);
  }
  assert.equal(byId.get("fenobarbital").frac, "III");
  assert.match(byId.get("fenobarbital").notas, /art\\. 252/i);
  assert.match(byId.get("zolpidem").notas, /POR PRECISAR/);
  assert.match(byId.get("tapentadol").notas, /POR PRECISAR/);
  assert.match(byId.get("tramadol").notas, /300 mg\\/d/i);''')
tc.save()

# ---------------------------------------------------------------- App
a = Doc("apps/receta/index.html")
rep = a.rep
rep("/* Recetario v1.1 · Tema Base44", "/* Recetario v1.2 · Tema Base44")
rep('<h1>Recetario <span class="spec-pill">v1.1</span></h1>', '<h1>Recetario <span class="spec-pill">v1.2</span></h1>')
rep("<h3>Autodiagnóstico determinístico (39 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (41 pruebas)</h3>")
rep("Ejecutar pruebas (39)</button>", "Ejecutar pruebas (41)</button>")
rep('const VERSION = "1.1.0";', 'const VERSION = "1.2.0";')

rep('<option value="IV">Ordinario (Fracción IV/V)</option><option value="III">Psicotrópico Fracción III (hoja aparte, autógrafa)</option><option value="II">Psicotrópico Fracción II (hoja aparte, autógrafa)</option>',
    '<option value="IV">Ordinario (Grupo IV/V)</option><option value="II">Controlado Grupo II (receta retenida, hoja aparte, autógrafa)</option><option value="III">Controlado Grupo III (surtir hasta 3 veces, hoja aparte, autógrafa)</option>')

rep("red.push(`⛔ GRUPO I BLOQUEADO (${cat.gen}): la app no emite estupefacientes; requiere Recetario Especial COFEPRIS con código de barras.`);",
    "red.push(`⛔ GRUPO I BLOQUEADO (${cat.gen}): estupefaciente (art. 234 LGS): recetario especial COFEPRIS con código de barras; la app no lo emite.`);")
rep("info.push(`Controlado Fracción ${cat.frac} (${cat.gen}): se emitirá en hoja aparte con cantidad en número y letra y firma autógrafa.`);",
    "info.push(`Controlado Grupo ${cat.frac} art. 226 LGS (${cat.gen}): se emitirá en hoja aparte con cantidad en número y letra y firma autógrafa.`);")

rep("      function classifyRecetaSheets(rec) {",
    """      function surtidoControladoTxt(frac) {
        if (frac === "III") return "Grupo III art. 226: surtir hasta 3 veces, sellar y registrar cada surtido";
        return "Grupo II art. 226: receta retenida · vigencia 30 días · máx. 2 presentaciones";
      }

      function classifyRecetaSheets(rec) {""")
rep("title: `RECETA INDIVIDUAL — PSICOTRÓPICO FRACCIÓN ${c.frac}` });",
    "title: `RECETA INDIVIDUAL — CONTROLADO GRUPO ${c.frac} (ART. 226 LGS)` });")
rep('''" · Receta individual Fracción " + gr.frac + " (vigencia 30 días, máx. 2 presentaciones)" : ""}`;''',
    '''" · " + surtidoControladoTxt(gr.frac) : ""}`;''')

rep('`<span class="badge warn">Fr. ${m.frac}</span>` : `<span class="badge">Fr. ${m.frac}</span>`',
    '`<span class="badge warn">Grupo ${m.frac}</span>` : `<span class="badge">Grupo ${m.frac}</span>`')
rep('showToast("Grupo I (estupefaciente) bloqueado: requiere Recetario Especial COFEPRIS.");',
    'showToast("Grupo I: estupefaciente (art. 234 LGS), recetario especial COFEPRIS con código de barras; bloqueado en la app.");')

rep('t("08. Tramadol en Fracción III y benzodiacepinas en Fracción II", () => CAT_MAP.get("tramadol").frac === "III" && CAT_MAP.get("tramadol_paracetamol").frac === "III" && CAT_MAP.get("diazepam").frac === "II" && CAT_MAP.get("clonazepam").frac === "II");',
    't("08. Tramadol y benzodiacepinas en Grupo II; fenobarbital en Grupo III; metilfenidato y buprenorfina en Grupo I (bloqueados)", () => CAT_MAP.get("tramadol").frac === "II" && CAT_MAP.get("tramadol_paracetamol").frac === "II" && CAT_MAP.get("diazepam").frac === "II" && CAT_MAP.get("clonazepam").frac === "II" && CAT_MAP.get("fenobarbital").frac === "III" && CAT_MAP.get("metilfenidato").frac === "I" && CAT_MAP.get("buprenorfina").frac === "I");')
rep('{ catId: "tramadol", gen: "Tramadol", pres: "cap 50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "III", ab: false }',
    '{ catId: "tramadol", gen: "Tramadol", pres: "cap 50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "II", ab: false }')
rep('{ catId: "tramadol", gen: "Tramadol", pres: "50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "III", ab: false }',
    '{ catId: "tramadol", gen: "Tramadol", pres: "50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "II", ab: false }')
rep('''        const passCount = res.filter((x) => x.pass).length;''',
    '''        t("40. Metilfenidato y buprenorfina (art. 234) quedan bloqueados como Grupo I en evalRecetaAlerts", () =>
          ["metilfenidato", "buprenorfina"].every((id) => { const c = CAT_MAP.get(id); const r = evalRecetaAlerts([{ catId: id, gen: c.gen, frac: c.frac }], null); return r.hasGrupoI === true && r.red.join(" ").includes("art. 234"); }));
        t("41. Surtido: Grupo II dice retenida y Grupo III dice hasta 3 veces", () =>
          /retenida/.test(surtidoControladoTxt("II")) && /30 días/.test(surtidoControladoTxt("II")) && /hasta 3 veces/.test(surtidoControladoTxt("III")) && !/retenida/.test(surtidoControladoTxt("III")));

        const passCount = res.filter((x) => x.pass).length;''')
a.save()

# ---------------------------------------------------------------- sw.js
sw = Doc("apps/receta/sw.js")
sw.rep("Recetario v1.1", "Recetario v1.2")
sw.rep('const CACHE_NAME = "receta-assist-v1.1";', 'const CACHE_NAME = "receta-assist-v1.2";')
sw.save()

# ---------------------------------------------------------------- Hub
hub = Doc("index.html")
hub.rep('''          appName: "Recetario",
          version: "v1.1",''', '''          appName: "Recetario",
          version: "v1.2",''')
hub.rep('"Logo · Sello · PDF", "39 pruebas"]', '"Logo · Sello · PDF", "41 pruebas"]')
hub.save()

# ---------------------------------------------------------------- e2e
e = Doc("pruebas/e2e_ra.cjs")
e.rep("Recetario v1.1", "Recetario v1.2", 3)
e.rep("receta-assist-v1.1", "receta-assist-v1.2", 3)
e.save()

# ---------------------------------------------------------------- Docs
cl = Doc("CLAUDE.md")
cl.rep("| receta | Recetario | v1.1 | 39 |", "| receta | Recetario | v1.2 | 41 |")
cl.save()
rm = Doc("README.md")
rm.rep("Recetario v1.1   (39 pruebas,", "Recetario v1.2   (41 pruebas,")
rm.save()
pr = Doc("docs/PLAN-RECETARIO.md")
pr.rep("- **v1.2:** estudios y referencia.\n- **v1.3:** agenda.",
       "- **v1.2:** ~~hecha~~ (4 dic 2026: corrección regulatoria de controlados conforme a la LGS: Grupo I art. 234 (metilfenidato, buprenorfina), Grupo II art. 245 fr. III/251 (tramadol, benzodiacepinas), Grupo III art. 245 fr. IV/252 (fenobarbital); `receta-assist-v1.2`, 41 pruebas).\n- **v1.3:** estudios y referencia.\n- **v1.4:** agenda.")
pr.save()
pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("| Recetario | `apps/receta/` | v1.1 (39 pruebas,", "| Recetario | `apps/receta/` | v1.2 (41 pruebas, clasificación regulatoria de controlados corregida (LGS art. 226),")
pl.rep("39 pruebas). Pendiente v1.2 (estudios y referencia) y afinar",
       "39 pruebas). ~~**v1.2**~~ hecha (4 dic 2026: corrección regulatoria de controlados según la LGS: tramadol y benzodiacepinas Grupo II, fenobarbital Grupo III, metilfenidato y buprenorfina Grupo I bloqueados; 41 pruebas). Pendiente v1.3 (estudios y referencia), v1.4 (agenda) y afinar")
pl.rep("Anest 54/54 (v1.5, RACore 1.1), Ritmo 12/12", "Anest 54/54 (v1.5, RACore 1.1), Recetario 41/41 (v1.2), Ritmo 12/12")
pl.save()
print("Recetario v1.2 aplicado (41 pruebas).")
