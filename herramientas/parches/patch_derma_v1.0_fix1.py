#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Derma Assist v1.0 (sin publicar), correcciones de la auditoria clinica (fix1).
Aplica los mismos reemplazos a apps/derma/index.html y a los fragmentos de herramientas/parches/derma_v10/
(calc.js, rx.js, tests_new.js) y a build_derma_v10.py (HTML), para que el build siga reproducible.
Cada rep() afirma su conteo; nada se escribe si alguno falla.
Uso: python patch_derma_v1.0_fix1.py [repo residentassist]
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
P = {
    "idx": root / "apps" / "derma" / "index.html",
    "calc": root / "herramientas" / "parches" / "derma_v10" / "calc.js",
    "rx": root / "herramientas" / "parches" / "derma_v10" / "rx.js",
    "tests": root / "herramientas" / "parches" / "derma_v10" / "tests_new.js",
    "build": root / "herramientas" / "parches" / "build_derma_v10.py",
}
T = {k: v.read_text(encoding="utf-8") for k, v in P.items()}
FR = ("calc", "rx", "tests")


def rep(old, new, n=1, frag=None, idx_only=False):
    """Reemplaza en index.html (n veces) y en los fragmentos (la suma debe ser frag, por defecto n)."""
    c = T["idx"].count(old)
    assert c == n, f"index.html: se esperaban {n} y hay {c}: {old[:90]!r}"
    T["idx"] = T["idx"].replace(old, new)
    if idx_only:
        return
    want = n if frag is None else frag
    tot = 0
    for k in FR:
        ck = T[k].count(old)
        tot += ck
        T[k] = T[k].replace(old, new)
    assert tot == want, f"fragmentos: se esperaban {want} y hay {tot}: {old[:90]!r}"


def repb(old, new, n=1):
    c = T["build"].count(old)
    assert c == n, f"build: se esperaban {n} y hay {c}: {old[:90]!r}"
    T["build"] = T["build"].replace(old, new)


# =====================================================================================
# 1. POTENCIA POR GRAVEDAD (GPC IMSS-706-14, 2014; NICE CG57) + FTU (5)
# =====================================================================================
rep(r"""      function ctMaxPot(zona, edad) {
        let max = zona === "cara_pliegues" ? 1 : 4;
        if (Number.isFinite(edad) && edad < 12) max = Math.min(max, 3);
        return max;
      }
      function ctDecide(zona, sev, edad) {
        const max = ctMaxPot(zona, edad);
        const want = sev === "leve" ? 1 : (sev === "grave" && (zona === "palmas_plantas" || zona === "cuero")) ? 4 : 3;
        return { pot: Math.min(want, max), max, want };
      }""", r"""      function ctMaxPot(zona, edad) {
        let max = zona === "cara_pliegues" ? 1 : 4;
        if (Number.isFinite(edad) && edad < 12) max = Math.min(max, 3);
        if (Number.isFinite(edad) && edad < 1) max = 1;
        return max;
      }
      // Gravedad → potencia (GPC IMSS-706-14, 2014; NICE CG57): leve = baja, moderada = media, grave = alta.
      // < 12 años: moderada = baja (media: POR PRECISAR). < 1 año: tope en baja. Muy alta: solo ≥ 12 años, palmas/plantas/cuero y grave.
      // La potencia media no tiene fármaco puro en el catálogo del Recetario: se propone el grupo bajo y decide el médico.
      function ctDecide(zona, sev, edad) {
        const max = ctMaxPot(zona, edad);
        const ped = Number.isFinite(edad) && edad < 12;
        const want = sev === "leve" ? 1 : sev === "grave" ? ((zona === "palmas_plantas" || zona === "cuero") && !ped ? 4 : 3) : 2;
        let pot = Math.min(want, max);
        const notas = [];
        if (pot === 2) { pot = 1; notas.push("Gravedad moderada = potencia media, que no tiene fármaco puro en el catálogo del Recetario; se propone baja (potencia media: POR PRECISAR (decisión del médico))."); }
        if (Number.isFinite(edad) && edad < 1 && want > 1) notas.push("Menor de 1 año: tope en baja potencia; más potente solo con dermatólogo (NICE CG57).");
        return { pot, max, want, notas };
      }""")

rep(r"""        { hasta: 0.5, t: { cabeza_cuello: 1, brazo: 1, pierna: 1.5, tronco_ant: 1, tronco_post: 1.5 } },""",
    r"""        { hasta: 1, t: { cabeza_cuello: 1, brazo: 1, pierna: 1.5, tronco_ant: 1, tronco_post: 1.5 } }, // 3–12 meses (fila de 3–6 meses)""")
rep(r"""      const ftuGramos = (ftu) => (Number.isFinite(ftu) ? r1(ftu * 0.5) : null);""",
    r"""      const ftuGramos = (ftu) => (Number.isFinite(ftu) ? r1(ftu * 0.5) : null);
      // 11–12 años: la tabla pediátrica llega a 10 años; se usa la de adulto como aproximación (POR PRECISAR)
      const ftuNota = (edad) => (Number.isFinite(edad) && edad >= 11 && edad < 13 ? "11–12 años: FTU con la tabla de adulto como aproximación (tabla pediátrica para esta edad: POR PRECISAR)." : "");""")

rep(r"""        if (Number.isFinite(edad) && edad < 12) msg += "<br>Menor de 12 años: sin muy alta potencia.";""",
    r"""        if (Number.isFinite(edad) && edad < 12) msg += "<br>Menor de 12 años: sin muy alta potencia.";
        dec.notas.forEach((x) => { msg += "<br>" + x; });
        if (ftuNota(edad)) msg += "<br>" + ftuNota(edad);""")
rep(r"""          if (edadA < 12) t += "• Menor de 12 años: sin muy alta potencia.\n";""",
    r"""          if (edadA < 12) t += "• Menor de 12 años: sin muy alta potencia.\n";
          dec.notas.forEach((x) => { t += "• " + x + "\n"; });
          if (ftuNota(edadA)) t += "• " + ftuNota(edadA) + "\n";""")

# =====================================================================================
# 2. ADRENALINA IM (WAO 2020) + 3. GLUCAGON + 4. BRADICININA
# =====================================================================================
rep(r"""      // Adrenalina IM copiada de Urg Assist: 0.01 mg/kg de 1 mg/mL (máx. 0.5 mg); adulto ≥ 50 kg 0.3–0.5 mg
      function epinefrinaDosis(peso) {
        const w = Math.max(3, Number.isFinite(peso) ? peso : 70);
        const ped = w < 50;
        const mg = ped ? Math.min(0.5, Math.round(w * 0.01 * 100) / 100) : 0.5;
        return { mg, ml: mg, minMg: ped ? mg : 0.3, ped };
      }""", r"""      // Adrenalina IM (WAO 2020): 0.01 mg/kg de 1 mg/mL; máx. 0.3 mg en < 12 años y 0.5 mg en ≥ 12 años o adultos. Sin edad: < 30 kg = tope 0.3 mg.
      const URT_ADR_NOTA = "Tope pediátrico 0.3 mg pendiente de confirmar por el médico; Urg usa 0.5.";
      const urtPed12 = (peso, edad) => (Number.isFinite(edad) ? edad < 12 : (Number.isFinite(peso) ? peso < 30 : false));
      function epinefrinaDosis(peso, edad) {
        const w = Math.max(3, Number.isFinite(peso) ? peso : 70);
        const ped12 = urtPed12(peso, edad), tope = ped12 ? 0.3 : 0.5;
        const ped = w < 50 || ped12;
        const mg = ped ? Math.min(tope, Math.round(w * 0.01 * 100) / 100) : tope;
        return { mg, ml: mg, minMg: ped ? mg : 0.3, ped, tope, ped12 };
      }
      // Glucagón en betabloqueo (WAO 2020): adulto 1–5 mg IV; niño 20–30 mcg/kg IV, máx. 1 mg
      function glucagonDosis(peso, edad) {
        if (!urtPed12(peso, edad)) return { ped: false, txt: "1–5 mg IV lento en 5 min" };
        if (!(Number.isFinite(peso) && peso > 0)) return { ped: true, txt: "20–30 mcg/kg IV, máx. 1 mg (captura el peso para calcular)" };
        const lo = Math.min(1000, Math.round(peso * 20)), hi = Math.min(1000, Math.round(peso * 30));
        return { ped: true, lo, hi, txt: "20–30 mcg/kg IV, máx. 1 mg = " + lo + "–" + hi + " mcg" };
      }""")

rep(r"""        if ((f.angio && !f.ronchas) || f.ieca) return { nivel: "danger", etiqueta: "Bradicinina", tipo: "bradicinina" };""",
    r"""        // Bradicinina solo con angioedema sin ronchas (con o sin IECA); con ronchas es histamínica aunque tome IECA
        if (f.angio && !f.ronchas) return { nivel: "danger", etiqueta: "Bradicinina", tipo: "bradicinina" };""")

rep(r"""peso = numOf("urt-peso"), e = epinefrinaDosis(peso);""",
    r"""peso = numOf("urt-peso"), edad = numOf("urt-edad"), e = epinefrinaDosis(peso, edad);""")
rep(r"""repetir cada 5–15 min si no mejora (0.01 mg/kg; máx. 0.5 mg). Nunca""",
    r"""repetir cada 5–15 min si no mejora (0.01 mg/kg; máx. " + e.tope + " mg: 0.3 mg en &lt; 12 años y 0.5 mg en ≥ 12 años o adultos, WAO 2020; sin edad, &lt; 30 kg = tope 0.3 mg). " + URT_ADR_NOTA + " Nunca""")
rep(r"""glucagón 1–5 mg IV lento en 5 min (copiado de Urg Assist).";""",
    r"""glucagón " + glucagonDosis(peso, edad).txt + " (WAO 2020).";""")

rep("Angioedema sin ronchas o con IECA", "Angioedema sin ronchas (con o sin IECA)", 4, frag=2)
rep(r"""Angioedema sin ronchas (con o sin IECA): posible bradicinina; ni antihistamínico ni esteroide sirven.</p>""",
    r"""Angioedema sin ronchas (con o sin IECA): posible bradicinina; ni antihistamínico ni esteroide sirven. Con ronchas es histamínica aunque tome IECA.</p>""", idx_only=True)
rep(r"""        else if (r.tipo === "urticaria") msg = "<strong>Urticaria aguda sin datos sistémicos:</strong> antihistamínico H1 de 2.ª generación a dosis estándar (sin esteroide automático). Revisa signos de alarma de anafilaxia.";""",
    r"""        else if (r.tipo === "urticaria") msg = "<strong>Urticaria aguda sin datos sistémicos:</strong> antihistamínico H1 de 2.ª generación a dosis estándar (sin esteroide automático). Revisa signos de alarma de anafilaxia." + (f.ieca ? "<br>Con ronchas, el IECA no cambia la clasificación (histamínica); si queda angioedema sin ronchas, reevalúa como bradicinina." : "");""")

# campo de edad en el panel de urticaria (index y build)
rep(r"""id="urt-peso" class="urt-in" inputmode="decimal" step="0.5" min="3" max="250" placeholder="70" /></label>""",
    r"""id="urt-peso" class="urt-in" inputmode="decimal" step="0.5" min="3" max="250" placeholder="70" /></label><label class="field">Edad (años) para el tope de adrenalina<input type="number" id="urt-edad" class="urt-in" inputmode="decimal" step="0.5" min="0" max="120" placeholder="35" /></label>""", idx_only=True)
repb(r"""    inset(num("urt-peso", "Peso (kg) para la adrenalina", "70", "0.5", "3", "250", "urt-in"),""",
     r"""    inset(num("urt-peso", "Peso (kg) para la adrenalina", "70", "0.5", "3", "250", "urt-in"), num("urt-edad", "Edad (años) para el tope de adrenalina", "35", "0.5", "0", "120", "urt-in"),""")
repb("Angioedema sin ronchas o con IECA", "Angioedema sin ronchas (con o sin IECA)", 2)
repb(r"""ni antihistamínico ni esteroide sirven.",""", r"""ni antihistamínico ni esteroide sirven. Con ronchas es histamínica aunque tome IECA.",""")

# =====================================================================================
# 6. CETIRIZINA CON TFG BAJA (ficha tecnica UE)
# =====================================================================================
rep(r"""        cetirizina: { gen: "Cetirizina", pres: "tabletas de 10 mg", mg: 10, uni: "tableta", via: "oral", max: 10, ajusteTfg: 50, ajusteTxt: "cetirizina con TFG 10–50 mL/min: reducir 50 % (catálogo del Recetario)." },""",
    r"""        cetirizina: { gen: "Cetirizina", pres: "tabletas de 10 mg", mg: 10, uni: "tableta", via: "oral", max: 10, minTfg: 10, ajusteTfg: 50, ajusteTxt: "cetirizina con TFG 30–49 mL/min: 5 mg c/24 h; 10–29 mL/min: 5 mg c/48 h; < 10 mL/min: sin receta (ficha técnica UE)." },""")
rep(r"""        cetirizina_ped: { cat: "cetirizina", gen: "Cetirizina", pres: "solución oral 1 mg/mL", mg: null, uni: "mL", uniPl: "mL", via: "oral", minEdad: 0.5, maxTxt:""",
    r"""        cetirizina_ped: { cat: "cetirizina", gen: "Cetirizina", pres: "solución oral 1 mg/mL", mg: null, uni: "mL", uniPl: "mL", via: "oral", minEdad: 0.5, minTfg: 10, ajusteTfg: 50, ajusteTxt: "cetirizina pediátrica con TFG < 50 mL/min: ajuste POR PRECISAR (sin receta automática).", maxTxt:""")
rep(r"""      function cetirizinaPed(peso) { const mg = Math.min(10, roundHalf(peso * 0.25)); return { mg, ml: mg }; }""",
    r"""      function cetirizinaPed(peso) { const mg = Math.min(10, roundHalf(peso * 0.25)); return { mg, ml: mg }; }
      // Cetirizina del adulto con TFG baja (ficha técnica UE): 30–49 → 5 mg c/24 h; 10–29 → 5 mg c/48 h; < 10 → sin receta
      function cetirizinaAdulto(tfg) {
        const t = Number.isFinite(tfg) ? tfg : 90;
        if (t < 10) return { bloquea: true, cant: 0, freq: 24 };
        if (t < 30) return { bloquea: false, cant: 0.5, freq: 48 };
        if (t < 50) return { bloquea: false, cant: 0.5, freq: 24 };
        return { bloquea: false, cant: 1, freq: 24 };
      }""")
rep(r"""          if (isPed && edad < 0.5) return stop("⛔ Menor de 6 meses: sin antihistamínico automático (POR PRECISAR).");""",
    r"""          if (isPed && edad < 0.5) return stop("⛔ Menor de 6 meses: sin antihistamínico automático (POR PRECISAR).");
          if (Number.isFinite(c.tfg) && c.tfg < 10) return stop("⛔ Cetirizina con TFG < 10 mL/min: sin receta (ficha técnica UE).");
          if (isPed && Number.isFinite(c.tfg) && c.tfg < 50) return stop("⛔ Niño con TFG < 50 mL/min: el ajuste renal de cetirizina queda POR PRECISAR; sin receta automática.");""")
rep(r"""          else { g += "• Adulto: cetirizina 10 mg VO c/24 h (máx. 10 mg/día). Alternativas: loratadina 10 mg, bilastina 20 mg, fexofenadina 180 mg o levocetirizina 5 mg c/24 h.\n"; d.items.push(it("cetirizina", 1, 24, 7, "suspender al ceder las ronchas")); }""",
    r"""          else {
            const ca = cetirizinaAdulto(c.tfg);
            if (ca.cant < 1) g += "• Adulto con TFG " + c.tfg + " mL/min: cetirizina 5 mg VO c/" + ca.freq + " h (ficha técnica UE: TFG 30–49 c/24 h; 10–29 c/48 h; < 10 sin receta).\n";
            else g += "• Adulto: cetirizina 10 mg VO c/24 h (máx. 10 mg/día). Alternativas: loratadina 10 mg, bilastina 20 mg, fexofenadina 180 mg o levocetirizina 5 mg c/24 h.\n";
            d.items.push(it("cetirizina", ca.cant, ca.freq, 7, ca.cant < 1 ? "ajuste renal; suspender al ceder las ronchas" : "suspender al ceder las ronchas"));
          }""")

# =====================================================================================
# 7. CEFALEXINA PEDIATRICA (IDSA 2014)
# =====================================================================================
rep(r"""      // Pedi Assist: cefalexina 50 mg/kg/día c/8 h; tope 2,000 mg/día (667 mg por toma); suspensión 250 mg/5 mL
      function cefalexinaPed(peso) { const mg = pediDose(peso, 50 / 3, 667); return { mg, ml: roundHalf(mg / 50) }; }""",
    r"""      // Cefalexina 50 mg/kg/día c/8 h; suspensión 250 mg/5 mL (50 mg/mL). El volumen se redondea hacia abajo a 0.5 mL y no pasa de 500 mg por toma (10 mL)
      const CEFALEXINA_SUSP = { mgMl: 50, topeMg: 500 };
      function cefalexinaPed(peso) {
        const mgCalc = pediDose(peso, 50 / 3, 667);
        const ml = Math.min(CEFALEXINA_SUSP.topeMg / CEFALEXINA_SUSP.mgMl, Math.floor((mgCalc / CEFALEXINA_SUSP.mgMl) * 2) / 2);
        return { mg: ml * CEFALEXINA_SUSP.mgMl, mgCalc, ml };
      }""")
rep(r"""g += "• Cefalexina 50 mg/kg/día c/8 h (máx. 2,000 mg/día): " + cf.mg + " mg por toma = " + cf.ml + " mL de suspensión 250 mg/5 mL por " + dias + " días.\n";""",
    r"""g += "• Cefalexina 50 mg/kg/día c/8 h (máx. 500 mg por toma): " + cf.mg + " mg por toma = " + cf.ml + " mL de suspensión 250 mg/5 mL por " + dias + " días (mL redondeado hacia abajo a 0.5).\n";""")
rep(r"""maxTxt: "50 mg/kg/día en 3 tomas; tope 2,000 mg/día" },""", r"""maxTxt: "50 mg/kg/día en 3 tomas; máx. 500 mg por toma" },""")
rep(r"""          const r = abxOral(isPed ? 7 : 5, !!c.celPur);""", r"""          const r = abxOral(5, !!c.celPur); // IDSA 2014: 5 días en niño y en adulto""")

# =====================================================================================
# 8. CORTICOIDE A SURTIR: tubos = ceil(g totales / g del tubo)
# =====================================================================================
rep(r"""      /* Pura: lo que se imprime y lo que viaja al Recetario salen de la misma fuente */
      function formatRxItem(item) {""",
    r"""      // Tubos a surtir = ceil(g totales / g del tubo). El catálogo del Recetario no trae gramos por tubo: 1 tubo y POR PRECISAR
      function ctTubos(gTotal, gTubo) {
        const gt = Number(gTotal), gp = Number(gTubo);
        if (gt > 0 && gp > 0) return { n: Math.max(1, Math.ceil(gt / gp)), conocido: true };
        return { n: 1, conocido: false };
      }
      /* Pura: lo que se imprime y lo que viaja al Recetario salen de la misma fuente */
      function formatRxItem(item) {""")
rep(r"""          total = "Surtir: 1 " + (d.surtirUni || "tubo") + (gt ? " (se necesitan aprox. " + gt + " g en total)" : "") + ".";
          n = 1; unidad = d.surtirUni || "tubo"; dosis = g ? g + " g (capa fina)" : "capa fina";""",
    r"""          const tb = ctTubos(gt, d.gTubo), uTubo = d.surtirUni || "tubo";
          total = !gt ? "Surtir: 1 " + uTubo + "."
            : tb.conocido ? "Surtir: " + tb.n + " " + (tb.n === 1 ? uTubo : uTubo + "s") + " de " + d.gTubo + " g (se necesitan aprox. " + gt + " g en total)."
              : "Surtir: 1 " + uTubo + " (" + gt + " g en total; tubos según presentación: POR PRECISAR).";
          n = tb.n; unidad = tb.n === 1 ? uTubo : uTubo + "s"; dosis = g ? g + " g (capa fina)" : "capa fina";""")

# =====================================================================================
# 9. TEXTOS Y 10. GPC MEXICANAS
# =====================================================================================
rep(r"""Rhodes et al., Br J Dermatol 2013 (la palma con dedos ≈ 1 % de la SCT; la palma sola ≈ 0.8 %); regla""",
    r"""palma con dedos ≈ 1 % (convención); mano completa ≈ 0.8 % y palma sola ≈ 0.5 % (Rhodes, Br J Dermatol 2013); regla""")
rep(r"""(ABCD, con E de evolución); Grob""", r"""(ABCD, con E de evolución); E: Abbasi, JAMA 2004; Grob""")
rep(r"""solo con ≥ 15 kg y sin embarazo ni lactancia." },""",
    r"""solo con ≥ 15 kg y sin embarazo ni lactancia. CDC 2021 repite la ivermectina a los 14 días (POR PRECISAR). Marco nacional: GPC IMSS-543-12 (escabiosis)." },""")
rep(r""" (ficha técnica de herpes zóster, POR PRECISAR confirmar)""", r""" (ficha técnica de herpes zóster)""", 3)
rep(r"""(se usan 14 días); seguir""", r"""(se usan 14 días; pie: 4 semanas (BAD)); seguir""")

rep("GPC IMSS de SJS/NET (clave POR PRECISAR)", "GPC IMSS-398-10 (SJS/NET)", 2)
rep("GPC IMSS de melanoma cutáneo (clave POR PRECISAR)", "GPC IMSS-099-08 (melanoma cutáneo)")
rep("GPC IMSS de herpes zóster (clave POR PRECISAR)", "GPC-SS-217-21 (herpes zóster)", 2)
rep(r"""Marco nacional: GUIMA, Rev Alerg Mex (año POR PRECISAR).""",
    r"""Marco nacional: GPC ISSSTE-661-13 (urticaria) y Guía Mexicana de Urticaria, Rev Alerg Mex 2014.""")
rep(r"""(adrenalina IM 0.01 mg/kg de 1 mg/mL, copiada de Urg Assist)""",
    r"""(adrenalina IM 0.01 mg/kg de 1 mg/mL; máx. 0.3 mg en < 12 años y 0.5 mg en ≥ 12 años o adultos; tope pediátrico 0.3 mg pendiente de confirmar por el médico; Urg usa 0.5; en betabloqueo, glucagón: adulto 1–5 mg IV, niño 20–30 mcg/kg IV, máx. 1 mg)""")
rep(r"""Clotrimazol 1 % c/12 h o terbinafina 1 % c/24 h." },""",
    r"""Clotrimazol 1 % c/12 h o terbinafina 1 % c/24 h. Marco nacional: GPC IMSS-086-08 (tiña)." },""")
rep(r"""Isotretinoína: solo referencia, nunca receta automática." },""",
    r"""Isotretinoína: solo referencia, nunca receta automática. Marco nacional: GPC SS-224-09 (acné)." },""")
rep(r"""emoliente diario (texto libre, no está en el catálogo)." }""",
    r"""emoliente diario (texto libre, no está en el catálogo). Marco nacional: GPC IMSS-706-14 (dermatitis atópica) e IMSS-033-08 (pediatría)." }""")
rep(r"""los pesos pediátricos: POR PRECISAR." },""",
    r"""los pesos pediátricos: POR PRECISAR. Marco nacional: GPC IMSS-696-13 (psoriasis)." },""")
rep(r"""Dosis copiadas de MG Assist (adulto) y Pedi Assist (niño)." },""",
    r"""Dosis copiadas de MG Assist (adulto) y Pedi Assist (niño); duración de 5 días en niño y en adulto (IDSA 2014). Marco nacional: GPC de celulitis: POR PRECISAR." },""")
rep(r"""potencias en 4 grupos (la potencia media""",
    r"""potencia por gravedad según GPC IMSS-706-14 (2014) y NICE CG57 (leve baja, moderada media, grave alta; < 12 años: moderada baja; < 1 año: tope en baja; muy alta solo ≥ 12 años en palmas, plantas o cuero cabelludo con enfermedad grave); potencias en 4 grupos (la potencia media""")

# =====================================================================================
# PRUEBAS: ajustes y nuevas (70 -> 75)
# =====================================================================================
rep(r"""["SCORTEN: 0 puntos = 3.2 %; 3 puntos = 35.3 %; 7 puntos = > 90 %", () => {""",
    r"""["SCORTEN: 0 puntos = 3.2 %; 2 = 12.1 %; 3 = 35.3 %; 7 = > 90 %", () => {""")
rep(r"""          ["Celulitis pediátrica: cefalexina 50 mg/kg/día c/8 h (20 kg = 333 mg = 6.5 mL; tope 2 g/día)", () => {
            const i = buildProtocolData("cel", { edad: 6, peso: 20, tfg: 90 }).items[0], t = cefalexinaPed(80);
            return i.key === "cefalexina_ped" && i.cant === 6.5 && i.freq === 8 && i.dias === 7 && t.mg === 667 && buildProtocolData("cel", { edad: 6 }).blocked === true;""",
    r"""          ["Celulitis pediátrica: cefalexina 50 mg/kg/día c/8 h × 5 días (20 kg = 6.5 mL; mL hacia abajo a 0.5; tope 500 mg por toma)", () => {
            const i = buildProtocolData("cel", { edad: 6, peso: 20, tfg: 90 }).items[0], t = cefalexinaPed(80), u = cefalexinaPed(10);
            return i.key === "cefalexina_ped" && i.cant === 6.5 && i.freq === 8 && i.dias === 5 && cefalexinaPed(20).ml === 6.5 && cefalexinaPed(20).mg === 325 && t.mg === 500 && t.ml === 10 && u.ml === 3 && buildProtocolData("cel", { edad: 6 }).blocked === true;""")
rep(r"""          ["Urticaria/anafilaxia: adrenalina 0.01 mg/kg (máx. 0.5 mg) copiada de Urg; con ronchas y compromiso respiratorio o hipotensión = anafilaxia", () =>
            epinefrinaDosis(20).mg === 0.2 && epinefrinaDosis(70).mg === 0.5 && epinefrinaDosis(49).mg === 0.49 && epinefrinaDosis(70).minMg === 0.3 &&
            computeUrt({ ronchas: true, resp: true }).tipo === "anafilaxia" && computeUrt({ angio: true, hipot: true }).tipo === "anafilaxia" && computeUrt({ angio: true }).tipo === "bradicinina" && computeUrt({ ronchas: true, ieca: true }).tipo === "bradicinina" && computeUrt({ ronchas: true }).tipo === "urticaria"],""",
    r"""          ["Urticaria/anafilaxia: adrenalina 0.01 mg/kg (máx. 0.3 mg < 12 años, 0.5 mg ≥ 12 años; WAO 2020); bradicinina solo con angioedema sin ronchas", () =>
            epinefrinaDosis(20).mg === 0.2 && epinefrinaDosis(70).mg === 0.5 && epinefrinaDosis(49).mg === 0.49 && epinefrinaDosis(70).minMg === 0.3 &&
            epinefrinaDosis(40, 8).mg === 0.3 && epinefrinaDosis(70, 8).mg === 0.3 && epinefrinaDosis(40, 14).mg === 0.4 && epinefrinaDosis(70, 30).mg === 0.5 && epinefrinaDosis(29).tope === 0.3 && epinefrinaDosis(35).tope === 0.5 && /pendiente de confirmar por el médico; Urg usa 0\.5/.test(URT_ADR_NOTA) &&
            computeUrt({ ronchas: true, resp: true }).tipo === "anafilaxia" && computeUrt({ angio: true, hipot: true }).tipo === "anafilaxia" && computeUrt({ angio: true }).tipo === "bradicinina" && computeUrt({ angio: true, ieca: true }).tipo === "bradicinina" &&
            computeUrt({ ronchas: true, ieca: true }).tipo === "urticaria" && computeUrt({ ronchas: true, angio: true, ieca: true }).tipo === "urticaria" && computeUrt({ ieca: true }).tipo === "nada" && computeUrt({ ronchas: true }).tipo === "urticaria"],
          ["Glucagón en betabloqueo: adulto 1–5 mg IV; niño 20–30 mcg/kg IV, máx. 1 mg (WAO 2020)", () => {
            const n = glucagonDosis(20, 5), g = glucagonDosis(60, 10);
            return glucagonDosis(70, 30).ped === false && glucagonDosis(70, 30).txt.indexOf("1–5 mg IV") === 0 && n.ped === true && n.lo === 400 && n.hi === 600 && g.lo === 1000 && g.hi === 1000 && glucagonDosis(NaN, 5).txt.indexOf("captura el peso") !== -1;
          }],
          ["Cetirizina con TFG baja: 30–49 → 5 mg c/24 h; 10–29 → 5 mg c/48 h; < 10 sin receta (ficha técnica UE)", () => {
            const a = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 40 }), b = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 20 }), c = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 8 }), n = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 90 });
            return a.items[0].cant === 0.5 && a.items[0].freq === 24 && b.items[0].cant === 0.5 && b.items[0].freq === 48 && c.blocked === true && n.items[0].cant === 1 && n.items[0].freq === 24 &&
              cetirizinaAdulto(30).freq === 24 && cetirizinaAdulto(29).freq === 48 && cetirizinaAdulto(9).bloquea === true && buildProtocolData("urt", { edad: 6, peso: 20, tfg: 40 }).blocked === true &&
              validateReceta([{ key: "cetirizina", cant: 1, freq: 24, dias: 7 }], { tfg: 8 }).some((x) => x.indexOf("RENAL") !== -1);
          }],
          ["Corticoide por gravedad (IMSS-706-14, NICE CG57): leve baja, moderada media (sin fármaco puro: se propone baja), grave alta; < 12 años moderada baja; < 1 año tope baja", () => {
            const l = ctDecide("tronco_ext", "leve", 30), m = ctDecide("tronco_ext", "moderada", 30), g = ctDecide("tronco_ext", "grave", 30), mp = ctDecide("tronco_ext", "moderada", 8), b = ctDecide("tronco_ext", "grave", 0.5);
            return l.pot === 1 && g.pot === 3 && m.want === 2 && m.pot === 1 && m.notas.some((x) => x.indexOf("potencia media: POR PRECISAR (decisión del médico)") !== -1) && mp.pot === 1 && mp.notas.length >= 1 &&
              b.pot === 1 && b.notas.some((x) => x.indexOf("NICE CG57") !== -1) && ctDecide("palmas_plantas", "grave", 30).pot === 4 && ctDecide("palmas_plantas", "grave", 8).pot === 3 && ctMaxPot("tronco_ext", 0.5) === 1 &&
              ftuTotal(0.5, ["cabeza_cuello"]) === 1 && ftuTotal(0.9, ["tronco_ant"]) === 1 && ftuNota(11.5) !== "" && ftuNota(8) === "" && ftuNota(30) === "";
          }],
          ["Corticoide a surtir: tubos = ceil(g totales / g del tubo); sin gramos en el catálogo, 1 tubo y POR PRECISAR", () => {
            const it = { key: "betametasona_topica", cant: 1, freq: 24, dias: 7, g: 6 }, d = DERMA_DRUGS.betametasona_topica;
            const sin = formatRxItem(it);
            let con;
            try { d.gTubo = 15; con = formatRxItem(it); } finally { delete d.gTubo; }
            return ctTubos(42, 15).n === 3 && ctTubos(30, 15).n === 2 && ctTubos(42, null).n === 1 && ctTubos(42, null).conocido === false && sin.n === 1 && /42 g en total; tubos según presentación: POR PRECISAR/.test(sin.total) && con.n === 3 && /Surtir: 3 tubos de 15 g/.test(con.total) && d.gTubo === undefined;
          }],
          ["Fuentes: marco nacional con clave de GPC mexicana, celulitis POR PRECISAR y sin enlaces cenetec", () => {
            const f = (k) => DERMA_TOPICS[k].fuente;
            return f("da").indexOf("IMSS-706-14") !== -1 && f("da").indexOf("IMSS-033-08") !== -1 && f("esc").indexOf("IMSS-543-12") !== -1 && f("tin").indexOf("IMSS-086-08") !== -1 && f("sjs").indexOf("IMSS-398-10") !== -1 && f("scorten").indexOf("IMSS-398-10") !== -1 &&
              f("abcde").indexOf("IMSS-099-08") !== -1 && f("pasi").indexOf("IMSS-696-13") !== -1 && f("acne").indexOf("SS-224-09") !== -1 && f("zos").indexOf("GPC-SS-217-21") !== -1 && f("zosrx").indexOf("GPC-SS-217-21") !== -1 &&
              f("urt").indexOf("ISSSTE-661-13") !== -1 && f("urt").indexOf("Rev Alerg Mex 2014") !== -1 && f("ctop").indexOf("IMSS-706-14") !== -1 && /celulitis: POR PRECISAR/.test(f("cel")) && f("abcde").indexOf("Abbasi, JAMA 2004") !== -1 && f("zosrx").indexOf("POR PRECISAR confirmar") === -1 &&
              Object.keys(DERMA_TOPICS).every((k) => f(k).toLowerCase().indexOf("cenetec") === -1);
          }],""")

# contador de pruebas (solo index: el build calcula N solo)
rep("Autodiagnóstico determinístico (70 pruebas)", "Autodiagnóstico determinístico (75 pruebas)", idx_only=True)
rep("Ejecutar pruebas (70)", "Ejecutar pruebas (75)", idx_only=True)
rep("RESPALDO CIFRADO AES-GCM & 70 PRUEBAS", "RESPALDO CIFRADO AES-GCM & 75 PRUEBAS", idx_only=True)
rep("// 70 Pruebas Determinísticas Reales", "// 75 Pruebas Determinísticas Reales", idx_only=True)

for k, v in P.items():
    v.write_text(T[k], encoding="utf-8", newline="")
print("Derma v1.0 fix1 aplicado.")
