#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ORL Assist v1.0 (correcciones de la auditoria clinica). Se aplica DESPUES de build_orl_v10.py sobre apps/orl/index.html.
Cada reemplazo es rep(viejo, nuevo, veces) y falla si el conteo no coincide. Sigue en v1.0; recalcula el contador de pruebas.
Uso: patch_orl_v10_audit.py [repo residentassist]
"""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "orl" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"orl audit: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


# ---------- 1. Privacidad: stripForAi (la nota local queda completa) ----------
rep(r'''      $("btn-format-ai").addEventListener("click", async () => {''',
    r'''      /* Pura: texto que SÍ puede ir al puente. Quita la línea «Elabora:» y el folio (expediente/cama). Folios cortos (< 4) solo se quitan del segmento de «Identificación». */
      function stripForAi(text, folio) {
        const f = String(folio || "").trim();
        const lines = String(text || "").split("\n").filter((l) => l.indexOf("Elabora:") !== 0);
        const re = f.length >= 4 ? new RegExp("\\b" + f.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b", "g") : null;
        return lines.map((l) => {
          if (l.indexOf("Identificación:") === 0) return f ? l.split(" | " + f).join("") : l;
          return re ? l.replace(re, "") : l;
        }).join("\n");
      }
      let aiElabora = "";
      $("btn-format-ai").addEventListener("click", async () => {''')
rep(r'''        const base = $("nota-output").value.trim() || buildNom004Note();
        const pii = detectPii(base);''',
    r'''        const base = $("nota-output").value.trim() || buildNom004Note();
        const aiText = stripForAi(base, $("nota-folio").value);
        aiElabora = base.split("\n").filter((l) => l.indexOf("Elabora:") === 0).join("\n");
        const pii = detectPii(aiText);''')
rep("            prompt: base\n", "            prompt: aiText\n")
rep('''$("nota-output").value = $("ai-diff-proposed").value;''',
    '''$("nota-output").value = $("ai-diff-proposed").value.replace(/\\s+$/, "") + (aiElabora ? "\\n" + aiElabora : "");''')

# ---------- 2. detectPii: número de expediente ----------
rep(r'''        if (/\S+@\S+\.\S+/.test(text)) hits.push("correo electrónico");''',
    r'''        if (/\S+@\S+\.\S+/.test(text)) hits.push("correo electrónico");
        if (/\b(exp(ediente)?\.?|no\.?\s*exp\.?)\s*[:#]?\s*\d{3,}/i.test(text)) hits.push("número de expediente");''')

# ---------- 3. Entrega de guardia sin folio ni alergias ----------
rep('''(f.folio ? "[" + f.folio + "] " : "") + ''', "")
rep(''' + (f.alergias ? " | Alergias: " + f.alergias : ""));''', ");")

# ---------- 4. Paracetamol pediátrico: suspensión 32 mg/mL, mL = mg / 32 ----------
rep('pres: "solución oral 100 mg/mL o suspensión 3.2 g/100 mL", mg: null, uni: "toma", uniPl: "tomas",',
    'pres: "suspensión oral 32 mg/mL", mg: null, uni: "mL", uniPl: "mL",')
rep('maxTxt: "máx. 75 mg/kg/día, sin pasar de 4,000 mg/día" }', 'maxTxt: "15 mg/kg por toma (máx. 500 mg); máx. 75 mg/kg/día, sin pasar de 4,000 mg/día" }')
rep("      const roundHalf = (x) => Math.round(x * 2) / 2;",
    "      const roundHalf = (x) => Math.round(x * 2) / 2;\n"
    "      /* Pura: paracetamol pediátrico 15 mg/kg por toma (máx. 500 mg) en suspensión de 32 mg/mL */\n"
    "      function paraPedMl(peso) { const mg = pediDose(peso, 15, 500); return { mg, ml: Math.round(mg / 32 * 10) / 10 }; }")
rep('''if (isPed) return [it("paracetamol_ped", 1, 8, dias || 3, "dosis " + pediDose(c.peso, 15, 500) + " mg por toma si hay dolor o fiebre")];''',
    '''if (isPed) { const pp = paraPedMl(c.peso); return [it("paracetamol_ped", pp.ml, 8, dias || 3, "= " + pp.mg + " mg por toma (15 mg/kg; suspensión 32 mg/mL) si hay dolor o fiebre")]; }''')

# ---------- 5. House-Brackmann: electrodiagnóstico solo con grado VI ----------
rep("      function bellCentral(frente, boca) {",
    "      function hbElectro(grade) { return grade === 6; }\n      function bellCentral(frente, boca) {")
rep('''        if (r.grade >= 5) msg += "<br>Parálisis severa o completa: el electrodiagnóstico es una opción (AAO-HNSF 2013); pronóstico de recuperación menos favorable.";''',
    '''        if (hbElectro(r.grade)) msg += "<br>Parálisis completa (grado VI): el electrodiagnóstico es una opción (AAO-HNSF 2013); pronóstico de recuperación menos favorable.";
        else if (r.grade === 5) msg += "<br>Parálisis severa: pronóstico de recuperación menos favorable.";''')

# ---------- 6. Hipoacusia súbita: reducción gradual, sin peso se bloquea ----------
rep("        if (!Number.isFinite(peso) || peso <= 0) return 50;", "        if (!Number.isFinite(peso) || peso <= 0) return null;")
rep("        const dosis = hsnDosis(c.peso);\n",
    '        const dosis = hsnDosis(c.peso);\n        if (dosis === null) return stop("⛔ Captura el peso (kg): la prednisona es 1 mg/kg/día (máx. 60 mg) y no se receta sin peso.");\n')
rep('''(se usa 10) = " + dosis + " mg/día" + (pesoOk ? "" : " (captura el peso para ajustar a 1 mg/kg; máx. 60 mg)") + ". Sin ajuste renal.''',
    '''(se usa 10) = " + dosis + " mg/día, más reducción gradual en un periodo similar (AAO-HNSF 2019); el esquema exacto de reducción queda POR PRECISAR para el médico. Sin ajuste renal.''')
rep('con alimentos; 7–14 días")]', 'con alimentos; 7–14 días y luego reducción gradual (esquema POR PRECISAR del médico)")]')
rep("<li><strong>4. Esteroide sistémico:</strong> prednisona 1 mg/kg/día VO en una toma; máx. 60 mg/día; 7–14 días (se usa 10 días en el protocolo).",
    "<li><strong>4. Esteroide sistémico:</strong> prednisona 1 mg/kg/día VO en una toma; máx. 60 mg/día; 7–14 días (se usa 10 días en el protocolo), más reducción gradual en un periodo similar (AAO-HNSF 2019); el esquema exacto de reducción queda POR PRECISAR para el médico.")
# 10. Oxígeno hiperbárico
rep("Oxígeno hiperbárico: opción con esteroide en las primeras 2 semanas, a cargo de ORL.",
    "Oxígeno hiperbárico: dentro de 2 semanas; de rescate hasta 1 mes, a cargo de ORL.")

# ---------- 7. McIsaac: < 3 años y cultivo confirmatorio ----------
rep('<option value="1">3 a 14 años (+1)</option>',
    '<option value="u3">&lt; 3 años: no se recomienda prueba de rutina (IDSA 2012)</option><option value="1">3 a 14 años (+1)</option>')
rep('''      function computeCentor(ageSel, nCriterios) {
        const pts = (Number(ageSel) || 0) + (Number(nCriterios) || 0);
        const nivel = pts >= 4 ? "alto" : pts >= 2 ? "intermedio" : "bajo";
        return { pts, nivel };
      }''',
    '''      function computeCentor(ageSel, nCriterios) {
        if (ageSel === "u3") return { pts: 0, nivel: "menor3", confirmarCultivo: false };
        const pts = (Number(ageSel) || 0) + (Number(nCriterios) || 0);
        const nivel = pts >= 4 ? "alto" : pts >= 2 ? "intermedio" : "bajo";
        return { pts, nivel, confirmarCultivo: String(ageSel) === "1" && nivel !== "bajo" };
      }''')
rep('''        $("cen-badge").textContent = r.pts + " pts"; $("cen-badge").className = "badge " + cls;''',
    '''        if (r.nivel === "menor3") { cls = "warn"; rec = "<strong>Menor de 3 años:</strong> no se recomienda prueba de rutina (IDSA 2012); la faringitis estreptocócica y la fiebre reumática son raras. Valoración clínica individual."; }
        else if (r.confirmarCultivo) rec += " Si la prueba rápida es negativa en niños y adolescentes, <strong>confirmar con cultivo</strong> (IDSA 2012).";
        $("cen-badge").textContent = r.pts + " pts"; $("cen-badge").className = "badge " + cls;''')
rep(r'''g += "• Sin confirmación: no antibiótico. Marca «prueba positiva» si se confirma el estreptococo del grupo A.\n";''',
    r'''g += "• Sin confirmación: no antibiótico. Marca «prueba positiva» si se confirma el estreptococo del grupo A.\n";
            if (isPed) g += "• Niños y adolescentes con prueba rápida negativa: confirmar con cultivo (IDSA 2012). Menores de 3 años: no se recomienda prueba de rutina.\n";''')

# ---------- 8. Epistaxis ----------
rep("Persiste tras 15 min de presión continua", "Persiste tras la presión continua (≥ 5 min; habitual 10–15)")
rep("de forma continua 15 minutos sin soltar para revisar.", "de forma continua, mínimo 5 minutos (habitual 10–15), sin soltar para revisar.")
rep("reevaluar en un máximo de 72 h para retirarlo.", "reevaluar a las 72 h para retirarlo (POR PRECISAR).")
rep("evitar manipulación nasal y AINE esa semana.", "evitar manipulación nasal y AINE esa semana (POR PRECISAR).")
rep("controlar la presión arterial. Sin TC de rutina.", "controlar la presión arterial. No suspender de rutina anticoagulante ni antiagregante (AAO-HNSF 2020). Sin TC de rutina.")
rep("repetir compresión firme 15 min con vasoconstrictor tópico", "repetir compresión firme (≥ 5 min; habitual 10–15) con vasoconstrictor tópico")
rep("reevaluar a las 72 h máximo si el tapón es no absorbible; valoración por ORL.",
    "reevaluar a las 72 h si el tapón es no absorbible (POR PRECISAR); no suspender de rutina anticoagulante ni antiagregante (AAO-HNSF 2020); valoración por ORL.")
rep("sentado e inclinado al frente, compresión continua 15 min, vasoconstrictor", "sentado e inclinado al frente, compresión continua (≥ 5 min; habitual 10–15), vasoconstrictor")

# ---------- 9. Azitromicina en faringo de adulto ----------
rep("Azitromicina es alternativa: esquema de adulto POR PRECISAR.", "Azitromicina: 12 mg/kg c/24 h (máx. 500 mg/día) por 5 días (IDSA 2012).")

# ---------- Pruebas ----------
rep("hsnDosis(40) === 40 && hsnDosis(NaN) === 50]", "hsnDosis(40) === 40 && hsnDosis(NaN) === null]")
NEW_TESTS = r'''          ["IA: stripForAi quita «Elabora» y el folio; un folio corto no altera «FC 83»", () => {
            const base = "Identificación: Femenino, 42 años | 001234 | Alergias: ninguna\nCama 001234 estable, FC 83\nElabora: Dr. Prueba · Céd. Prof. 1234567";
            const s = stripForAi(base, "001234"), c = stripForAi("FC 83 y SatO2 93\nIdentificación: M | 3", "3");
            return s.indexOf("Elabora") === -1 && s.indexOf("001234") === -1 && s.indexOf("Alergias: ninguna") !== -1 && s.indexOf("FC 83") !== -1 && c.indexOf("FC 83 y SatO2 93") === 0 && c.indexOf("| 3") === -1;
          }],
          ["PII detecta número de expediente y no confunde «FC 83»", () => detectPii("Exp. 123456").indexOf("número de expediente") !== -1 && detectPii("expediente: 889900").indexOf("número de expediente") !== -1 && detectPii("No. exp 4567").indexOf("número de expediente") !== -1 && detectPii("FC 83 y PA 120").indexOf("número de expediente") === -1],
          ["Entrega de guardia: solo iniciales, edad, sexo y Dx (sin folio ni alergias)", () => {
            const sF = fichas, sA = activeFichaId, mod = $("modal-entrega"), had = mod.classList.contains("open"), prev = $("entrega-output").textContent;
            try {
              fichas = [{ id: "t-ent", nombre: "Juan Pérez López", folio: "EXP-998877", edad: 30, sexo: "M", dx: "OMA", alergias: "penicilina" }];
              $("btn-open-entrega").click();
              const o = $("entrega-output").textContent;
              return o.indexOf("JPL") !== -1 && o.indexOf("30a") !== -1 && o.indexOf("OMA") !== -1 && o.indexOf("998877") === -1 && o.indexOf("penicilina") === -1 && o.indexOf("Juan") === -1;
            } finally { fichas = sF; activeFichaId = sA; mod.classList.toggle("open", had); $("entrega-output").textContent = prev; }
          }],
          ["Paracetamol pediátrico: suspensión 32 mg/mL y mL = mg ÷ 32 impreso en la receta", () => {
            const p = paraPedMl(16), it = buildProtocolData("oma", { edad: 5, peso: 16, tfg: 90 }).items.find((x) => x.key === "paracetamol_ped");
            const fx = it ? formatRxItem(it) : { line: "" };
            return p.mg === 240 && p.ml === 7.5 && ORL_DRUGS.paracetamol_ped.pres.indexOf("32 mg/mL") !== -1 && !!it && it.cant === 7.5 && fx.line.indexOf("7.5 mL") !== -1 && fx.line.indexOf("1 toma") === -1 && paraPedMl(40).ml === 15.6;
          }],
          ["House-Brackmann: el electrodiagnóstico es opción solo con grado VI", () => hbElectro(6) === true && hbElectro(5) === false && hbElectro(4) === false],
          ["Hipoacusia súbita: sin peso se bloquea la receta; con peso 1 mg/kg (máx. 60) y reducción gradual POR PRECISAR", () => {
            const a = buildProtocolData("hsn", { edad: 50, hsnNs: true }), b = buildProtocolData("hsn", { edad: 50, peso: 50, hsnNs: true });
            return a.blocked === true && a.items.length === 0 && hsnDosis(NaN) === null && !b.blocked && b.items[0].cant * 5 === 50 && b.guide.indexOf("reducción gradual") !== -1 && b.guide.indexOf("POR PRECISAR") !== -1;
          }],
          ["McIsaac: < 3 años sin prueba de rutina; en niños confirmar con cultivo si la rápida es negativa", () => computeCentor("u3", 4).nivel === "menor3" && computeCentor("1", 3).confirmarCultivo === true && computeCentor("0", 3).confirmarCultivo === false && computeCentor("1", 0).confirmarCultivo === false && $("cen-edad").innerHTML.indexOf("u3") !== -1 && buildProtocolData("faringo", { edad: 8, peso: 30, tfg: 90 }).guide.indexOf("cultivo") !== -1],
'''
rep('          ["Claves con prefijo: propias ra_v1_orl_', NEW_TESTS + '          ["Claves con prefijo: propias ra_v1_orl_')

# ---------- Contador de pruebas ----------
i0 = h.index("const tests = [")
i1 = h.index("let ok = 0; const fails = [];")
n = len(re.findall(r'^          \["', h[i0:i1], flags=re.M))
m = re.search(r"\((\d+) pruebas\)", h)
old_n = m.group(1)
assert h.count(f"({old_n} pruebas)") == 1 and h.count(f"Ejecutar pruebas ({old_n})") == 1
h = h.replace(f"({old_n} pruebas)", f"({n} pruebas)").replace(f"Ejecutar pruebas ({old_n})", f"Ejecutar pruebas ({n})")
assert h.count(f"& {old_n} PRUEBAS") == 1 and h.count(f"// {old_n} Pruebas") == 1
h = h.replace(f"& {old_n} PRUEBAS", f"& {n} PRUEBAS").replace(f"// {old_n} Pruebas", f"// {n} Pruebas")

p.write_text(h, encoding="utf-8")
print("ORL audit aplicado · pruebas:", old_n, "->", n)
