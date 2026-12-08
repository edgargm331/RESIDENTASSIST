# Parche reproducible Recetario v1.29: 3 alertas farmacológicas Fase 5
# (alergia a penicilina con cadena lateral R1 / anafilaxia, nitrato + PDE5 y doble anticoagulante simultáneo).
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "apps", "receta", "index.html")


def rep(src, old, new, expected=1):
    n = src.count(old)
    assert n == expected, f"Se esperaba {expected} coincidencia(s) y hubo {n}: {old[:90]!r}"
    return src.replace(old, new)


with io.open(PATH, encoding="utf-8", newline="") as f:
    raw = f.read()

nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")

# 1. Subir versión visible y pruebas v1.28 -> v1.29 (127 -> 131)
s = rep(s, "Recetario v1.28 · Expediente", "Recetario v1.29 · Expediente", 1)
s = rep(s, '<h1>Recetario <span class="spec-pill">v1.28</span></h1>', '<h1>Recetario <span class="spec-pill">v1.29</span></h1>', 1)
s = rep(s, "<h3>Autodiagnóstico determinístico (127 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (131 pruebas)</h3>", 1)
s = rep(s, 'const VERSION = "1.28";', 'const VERSION = "1.29";', 1)

# 2. Agregar casilla #px-anafilaxia-bl al formulario del paciente
s = rep(
    s,
    '              <label><input type="checkbox" id="px-lactancia" /> Lactancia</label>\n            </div>',
    '              <label><input type="checkbox" id="px-lactancia" /> Lactancia</label>\n              <label><input type="checkbox" id="px-anafilaxia-bl" /> Anafilaxia / reacción grave (SJS/NET/DRESS) a betalactámico</label>\n            </div>',
    1,
)
s = rep(s, "          lactancia: !!r.lactancia,", "          lactancia: !!r.lactancia,\n          anafilaxiaBL: !!r.anafilaxiaBL,", 1)
s = rep(
    s,
    '        $("px-lactancia").checked = !!(px && px.lactancia);',
    '        $("px-lactancia").checked = !!(px && px.lactancia);\n        $("px-anafilaxia-bl").checked = !!(px && px.anafilaxiaBL);',
    1,
)
s = rep(
    s,
    '          embarazo: $("px-embarazo").checked, lactancia: $("px-lactancia").checked,',
    '          embarazo: $("px-embarazo").checked, lactancia: $("px-lactancia").checked, anafilaxiaBL: $("px-anafilaxia-bl").checked,',
    1,
)

# 3. Implementar las 3 alertas farmacológicas en evalRecetaAlerts
EVAL_OLD = r"""      function evalRecetaAlerts(items, px) {
        const red = [], yellow = [], info = [];
        let hasClassAllergy = false;
        let hasGrupoI = false;
        let ainesSys = 0;
        let totalParacetamolDia = 0;
        const freeTxtAllergy = String((px && px.alergiasTexto) || "").toLowerCase();
        const pxClasses = new Set((px && px.alergiasClases) || []);
        const tfg = px ? numOrNull(px.tfg) : null;
        const edad = px ? numOrNull(px.edad) : null;
        const peso = px ? numOrNull(px.peso) : null;
        const hepato = !!(px && px.hepatopatia);
        const emb = !!(px && px.embarazo);
        const lac = !!(px && px.lactancia);

        items.forEach((it) => {
          const cat = it.catId ? CAT_MAP.get(it.catId) : null;
          if (!cat) {
            yellow.push(`Medicamento libre «${it.gen || "sin nombre"}»: sin verificación de alertas.`);
            return;
          }
          if (cat.frac === "I") {
            hasGrupoI = true;
            red.push(`⛔ GRUPO I BLOQUEADO (${cat.gen}): estupefaciente (art. 234 LGS): recetario especial COFEPRIS con código de barras; la app no lo emite.`);
          } else if (cat.frac === "II" || cat.frac === "III") {
            info.push(`Controlado Grupo ${cat.frac} art. 226 LGS (${cat.gen}): se emitirá en hoja aparte con cantidad en número y letra y firma autógrafa.`);
          }
          if (cat.ab) {
            info.push(`Antibiótico (${cat.gen}): la farmacia retiene la receta; lleva firma autógrafa.`);
          }

          // Alergias
          const matchCls = (cat.al || []).filter((c) => pxClasses.has(c));
          if (matchCls.length) {
            hasClassAllergy = true;
            red.push(`⛔ ALERGIA POR CLASE (${cat.gen}): coincide con ${matchCls.join(", ")}. Escribe el motivo si decides continuar.`);
          } else if (freeTxtAllergy && freeTxtAllergy.split(/[\s,;]+/).some((w) => w.length >= 4 && cat.gen.toLowerCase().includes(w))) {
            yellow.push(`⚠️ Alergia posible en texto libre («${px.alergiasTexto}») relacionada con ${cat.gen}.`);
          }"""

EVAL_NEW = r"""      const CEFA_R1_PENI = new Set(["cefalexina", "cefadroxilo"]);
      const NITRATO_IDS = new Set(["isosorbida_dinitrato", "isosorbida_mononitrato"]);
      const PDE5_IDS = new Set(["sildenafil", "tadalafil"]);
      const ANTICOAG_IDS = new Set(["enoxaparina", "heparina", "rivaroxaban", "apixaban", "dabigatran", "acenocumarol", "warfarina"]);

      function evalRecetaAlerts(items, px) {
        const red = [], yellow = [], info = [];
        let hasClassAllergy = false;
        let hasGrupoI = false;
        let ainesSys = 0;
        let totalParacetamolDia = 0;
        const nitratos = [];
        const pde5s = [];
        const anticoagulantes = [];
        const freeTxtAllergy = String((px && px.alergiasTexto) || "").toLowerCase();
        const pxClasses = new Set((px && px.alergiasClases) || []);
        const hasAnafilaxiaBL = !!(px && px.anafilaxiaBL) || /anafilax|choque\s+anafil|stevens|sjs|dress|edema\s+(de\s+)?glotis/i.test(freeTxtAllergy);
        const tfg = px ? numOrNull(px.tfg) : null;
        const edad = px ? numOrNull(px.edad) : null;
        const peso = px ? numOrNull(px.peso) : null;
        const hepato = !!(px && px.hepatopatia);
        const emb = !!(px && px.embarazo);
        const lac = !!(px && px.lactancia);

        items.forEach((it) => {
          const cat = it.catId ? CAT_MAP.get(it.catId) : null;
          if (!cat) {
            yellow.push(`Medicamento libre «${it.gen || "sin nombre"}»: sin verificación de alertas.`);
            return;
          }
          const idAndGen = `${cat.id} ${cat.gen}`.toLowerCase();
          if (NITRATO_IDS.has(cat.id) || /nitroglicerina|trinitrato|isosorbida/i.test(idAndGen)) nitratos.push(cat.gen);
          if (PDE5_IDS.has(cat.id) || /sildenafil|tadalafil|vardenafil|avanafil/i.test(idAndGen)) pde5s.push(cat.gen);
          if (ANTICOAG_IDS.has(cat.id) || /enoxaparina|heparina|rivaroxab|apixab|dabigatr|acenocumar|warfarina|edoxab|fondaparin/i.test(idAndGen)) {
            if (!anticoagulantes.includes(cat.gen)) anticoagulantes.push(cat.gen);
          }

          if (cat.frac === "I") {
            hasGrupoI = true;
            red.push(`⛔ GRUPO I BLOQUEADO (${cat.gen}): estupefaciente (art. 234 LGS): recetario especial COFEPRIS con código de barras; la app no lo emite.`);
          } else if (cat.frac === "II" || cat.frac === "III") {
            info.push(`Controlado Grupo ${cat.frac} art. 226 LGS (${cat.gen}): se emitirá en hoja aparte con cantidad en número y letra y firma autógrafa.`);
          }
          if (cat.ab) {
            info.push(`Antibiótico (${cat.gen}): la farmacia retiene la receta; lleva firma autógrafa.`);
          }

          // Alergias y cadena lateral R1 en alergia a penicilinas (v1.29)
          const matchCls = (cat.al || []).filter((c) => pxClasses.has(c));
          if (matchCls.length) {
            hasClassAllergy = true;
            red.push(`⛔ ALERGIA POR CLASE (${cat.gen}): coincide con ${matchCls.join(", ")}. Escribe el motivo si decides continuar.`);
          } else if (pxClasses.has("betalactamico_penicilina") && (cat.al || []).includes("betalactamico_cefalosporina")) {
            if (CEFA_R1_PENI.has(cat.id) || hasAnafilaxiaBL) {
              hasClassAllergy = true;
              red.push(`⛔ ALERGIA CRUZADA R1 / ANAFILAXIA (${cat.gen}): paciente alérgico a penicilinas con ${CEFA_R1_PENI.has(cat.id) ? "cefalosporina de cadena lateral R1 similar" : "antecedente de anafilaxia/reacción grave"} (AAAAI/ACAAI 2022). Escribe el motivo si decides continuar.`);
            } else {
              yellow.push(`⚠️ Alergia a penicilina + ${cat.gen} (cadena lateral R1 distinta): bajo riesgo de reactividad cruzada sin anafilaxia ni reacción cutánea grave (AAAAI/ACAAI 2022); confirmar historia clínica.`);
            }
          } else if (freeTxtAllergy && freeTxtAllergy.split(/[\s,;]+/).some((w) => w.length >= 4 && cat.gen.toLowerCase().includes(w))) {
            yellow.push(`⚠️ Alergia posible en texto libre («${px.alergiasTexto}») relacionada con ${cat.gen}.`);
          }"""

s = rep(s, EVAL_OLD, EVAL_NEW, 1)

EVAL_TAIL_OLD = r"""        if (ainesSys > 1) yellow.push("⚠️ Duplicidad AINE: hay más de un AINE sistémico en la misma receta.");
        if (totalParacetamolDia > ((hepato || (peso !== null && peso < 50)) ? 2000 : 4000)) {
          red.push(`⛔ ACUMULADO PARACETAMOL (${Math.round(totalParacetamolDia)} mg/día considerando combinaciones) excede el tope seguro.`);
        }
        return { red, yellow, info, hasClassAllergy, hasGrupoI };"""

EVAL_TAIL_NEW = r"""        if (ainesSys > 1) yellow.push("⚠️ Duplicidad AINE: hay más de un AINE sistémico en la misma receta.");
        if (nitratos.length > 0 && pde5s.length > 0) {
          red.push(`⛔ INTERACCIÓN GRAVE (Nitrato + inhibidor PDE5: ${nitratos.join(", ")} + ${pde5s.join(", ")}): combinación contraindicada por riesgo de hipotensión severa y síncope potencialmente letal.`);
        }
        if (anticoagulantes.length >= 2) {
          red.push(`⛔ DOBLE ANTICOAGULANTE (${anticoagulantes.join(" + ")}): riesgo grave de hemorragia; solo válido en puenteo intrahospitalario documentado (p. ej., HBPM + AVK hasta INR terapéutico).`);
        }
        if (totalParacetamolDia > ((hepato || (peso !== null && peso < 50)) ? 2000 : 4000)) {
          red.push(`⛔ ACUMULADO PARACETAMOL (${Math.round(totalParacetamolDia)} mg/día considerando combinaciones) excede el tope seguro.`);
        }
        return { red, yellow, info, hasClassAllergy, hasGrupoI };"""

s = rep(s, EVAL_TAIL_OLD, EVAL_TAIL_NEW, 1)

# 4. Agregar 4 pruebas determinísticas (128..131) al final de runSelfTests
NEW_TESTS = r"""          return hasVolver && cleared;
        }));

        /* v1.29 · Alertas farmacológicas Fase 5: R1/anafilaxia, nitrato+PDE5 y doble anticoagulante */
        t("128. v1.29 Alergia penicilina + cefalosporina R1 similar (cefalexina) = roja con hasClassAllergy; R1 distinta (ceftriaxona) = aviso amarillo", () => {
          const px = normalizePaciente({ nombres: "A", apellidos: "B", alergiasClases: ["betalactamico_penicilina"] });
          const r1Sim = evalRecetaAlerts([{ catId: "cefalexina", gen: "Cefalexina", freqH: 8, mgToma: 500 }], px);
          const r1Dist = evalRecetaAlerts([{ catId: "ceftriaxona", gen: "Ceftriaxona", freqH: 24, mgToma: 1000 }], px);
          return r1Sim.hasClassAllergy === true && r1Sim.red.some((x) => /R1/.test(x)) &&
            r1Dist.hasClassAllergy === false && r1Dist.red.length === 0 && r1Dist.yellow.some((x) => /cadena lateral R1 distinta/.test(x));
        });

        t("129. v1.29 Alergia penicilina + ceftriaxona con antecedente de anafilaxia (casilla o texto) = alerta roja con hasClassAllergy", () => {
          const pxFlag = normalizePaciente({ nombres: "A", apellidos: "B", alergiasClases: ["betalactamico_penicilina"], anafilaxiaBL: true });
          const pxTxt = normalizePaciente({ nombres: "A", apellidos: "B", alergiasClases: ["betalactamico_penicilina"], alergiasTexto: "choque anafiláctico con penicilina" });
          const evFlag = evalRecetaAlerts([{ catId: "ceftriaxona", gen: "Ceftriaxona", freqH: 24, mgToma: 1000 }], pxFlag);
          const evTxt = evalRecetaAlerts([{ catId: "ceftriaxona", gen: "Ceftriaxona", freqH: 24, mgToma: 1000 }], pxTxt);
          return !!$("px-anafilaxia-bl") && evFlag.hasClassAllergy === true && evFlag.red.some((x) => /ANAFILAXIA/.test(x)) &&
            evTxt.hasClassAllergy === true && evTxt.red.some((x) => /ANAFILAXIA/.test(x));
        });

        t("130. v1.29 Interacción grave nitrato + inhibidor PDE5 dispara alerta roja", () => {
          const ev1 = evalRecetaAlerts([{ catId: "isosorbida_dinitrato", gen: "Dinitrato de isosorbida" }, { catId: "sildenafil", gen: "Sildenafil" }], null);
          const ev2 = evalRecetaAlerts([{ catId: "isosorbida_mononitrato", gen: "Mononitrato de isosorbida" }, { catId: "tadalafil", gen: "Tadalafil" }], null);
          const evSolo = evalRecetaAlerts([{ catId: "sildenafil", gen: "Sildenafil" }], null);
          return ev1.red.some((x) => /INTERACCIÓN GRAVE.*Nitrato \+ inhibidor PDE5/.test(x)) &&
            ev2.red.some((x) => /INTERACCIÓN GRAVE.*Nitrato \+ inhibidor PDE5/.test(x)) &&
            evSolo.red.length === 0;
        });

        t("131. v1.29 Doble anticoagulante simultáneo dispara alerta roja; anticoagulante único sin falsa alerta", () => {
          const ev1 = evalRecetaAlerts([{ catId: "enoxaparina", gen: "Enoxaparina" }, { catId: "apixaban", gen: "Apixabán" }], null);
          const ev2 = evalRecetaAlerts([{ catId: "warfarina", gen: "Warfarina" }, { catId: "rivaroxaban", gen: "Rivaroxabán" }], null);
          const evUno = evalRecetaAlerts([{ catId: "apixaban", gen: "Apixabán" }], null);
          return ev1.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x)) &&
            ev2.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x)) &&
            !evUno.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x));
        });"""

s = rep(s, "          return hasVolver && cleared;\n        }));", NEW_TESTS, 1)

out = s.replace("\n", nl)
with io.open(PATH, "w", encoding="utf-8", newline="") as f:
    f.write(out)
print("OK Recetario v1.29 parcheado.")
