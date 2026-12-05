      /* =======================================================
         RECETAS, PROTOCOLOS DERMA & ART. 29-30 RIS
         (dosis con máximo y ajuste pediátrico/renal; lo no verificado va como POR PRECISAR).
         Las claves de DERMA_DRUGS son ids del catálogo del Recetario (apps/receta/catalogo.js);
         las presentaciones pediátricas llevan sufijo _ped y apuntan al id con «cat».
      ======================================================= */
      const DERMA_CAT_IDS = ["hidrocortisona_topica", "betametasona_topica", "mometasona_topica", "clobetasol", "tacrolimus_topico", "mupirocina", "acido_fusidico", "ketoconazol_topico", "clotrimazol_topico", "terbinafina_topica", "terbinafina", "permetrina", "ivermectina", "tretinoina_topica", "peroxido_benzoilo", "doxiciclina", "aciclovir", "valaciclovir", "cefalexina", "dicloxacilina", "tmpsmx", "clindamicina", "cetirizina", "loratadina", "bilastina", "fexofenadina", "levocetirizina", "prednisona", "epinefrina", "calamina"];
      /* Fuera del catálogo (se recetarían como medicamento libre; en la v1.0 solo aparecen en texto) */
      const DERMA_LIBRES = ["adapaleno", "pimecrolimus", "griseofulvina", "famciclovir", "emoliente"];
      const DERMA_DRUGS = {
        hidrocortisona_topica: { gen: "Hidrocortisona (tópica)", pres: "crema 1 %", uni: "aplicación", via: "tópica", tipo: "top", pot: 1, maxTxt: "capa fina; sin pasar la cantidad calculada por FTU", surtirUni: "tubo" },
        betametasona_topica: { gen: "Betametasona (tópica)", pres: "crema 0.05 % (dipropionato)", uni: "aplicación", via: "tópica", tipo: "top", pot: 3, maxGSem: 50, maxTxt: "máx. 50 g/semana (catálogo del Recetario)", surtirUni: "tubo" },
        mometasona_topica: { gen: "Furoato de mometasona (tópico)", pres: "crema 0.1 %", uni: "aplicación", via: "tópica", tipo: "top", pot: 3, maxTxt: "capa fina; duración limitada (POR PRECISAR)", surtirUni: "tubo" },
        clobetasol: { gen: "Propionato de clobetasol", pres: "crema 0.05 %", uni: "aplicación", via: "tópica", tipo: "top", pot: 4, maxGSem: 50, maxDias: 14, maxTxt: "máx. 50 g/semana y 2 semanas continuas", surtirUni: "tubo" },
        tacrolimus_topico: { gen: "Tacrolimus (tópico)", pres: "ungüento 0.03 %", uni: "aplicación", via: "tópica", tipo: "top", minEdad: 2, maxTxt: "capa fina en las áreas afectadas, sin oclusión; fotoprotección", surtirUni: "tubo" },
        tacrolimus_topico_01: { cat: "tacrolimus_topico", gen: "Tacrolimus (tópico)", pres: "ungüento 0.1 %", uni: "aplicación", via: "tópica", tipo: "top", minEdad: 16, maxTxt: "capa fina en las áreas afectadas, sin oclusión; fotoprotección", surtirUni: "tubo" },
        mupirocina: { gen: "Mupirocina", pres: "ungüento 2 %", uni: "aplicación", via: "tópica", tipo: "top", maxTxt: "capa fina en las lesiones; 5 días", surtirUni: "tubo" },
        clotrimazol_topico: { gen: "Clotrimazol (tópico)", pres: "crema 1 %", uni: "aplicación", via: "tópica", tipo: "top", maxTxt: "capa fina en la lesión y 2 cm alrededor", surtirUni: "tubo" },
        terbinafina_topica: { gen: "Terbinafina (tópica)", pres: "crema 1 %", uni: "aplicación", via: "tópica", tipo: "top", maxTxt: "capa fina en la lesión y 2 cm alrededor", surtirUni: "tubo" },
        tretinoina_topica: { gen: "Tretinoína (tópica)", pres: "crema 0.025 %", uni: "aplicación", via: "tópica", tipo: "top", momento: "por la noche", pregAvoid: true, maxTxt: "capa fina por la noche; fotoprotección obligatoria", surtirUni: "tubo" },
        peroxido_benzoilo: { gen: "Peróxido de benzoilo", pres: "gel 2.5 %", uni: "aplicación", via: "tópica", tipo: "top", momento: "por la mañana", maxTxt: "capa fina por la mañana; no combinar al mismo tiempo con tretinoína", surtirUni: "tubo" },
        permetrina: {
          gen: "Permetrina", pres: "crema 5 %", uni: "aplicación", via: "tópica", tipo: "top", minEdadMeses: 2, maxTxt: "2 aplicaciones separadas por 7 días; desde los 2 meses",
          fmt: () => ({
            line: "Aplicar permetrina 5 % en todo el cuerpo, del cuello a los pies (en menores de 2 años y adultos mayores, también cabeza y cara; evitar mucosas), dejar actuar de 8 a 12 horas y enjuagar. Repetir la aplicación a los 7 días.",
            total: "Surtir: 2 tubos (una aplicación por semana; tamaño de envase según superficie: POR PRECISAR).", n: 2, unidad: "tubos", dosis: "1 aplicación; repetir a los 7 días"
          })
        },
        ivermectina: {
          gen: "Ivermectina", pres: "tabletas de 6 mg", mg: 6, uni: "tableta", via: "oral", minPeso: 15, pregAvoid: true, maxTxt: "200 mcg/kg por toma; 2 tomas (día 1 y día 8)",
          fmt: (item) => {
            const c = Number(item.cant || 1), tot = Math.ceil(c * 2);
            return {
              line: "Tomar " + c + (c === 1 ? " tableta" : " tabletas") + " (" + (6 * c) + " mg) por vía oral, con alimento, en una sola toma; repetir la misma dosis a los 7 días.",
              total: "Surtir: " + tot + (tot === 1 ? " tableta" : " tabletas") + ".", n: tot, unidad: tot === 1 ? "tableta" : "tabletas", dosis: c + (c === 1 ? " tableta" : " tabletas") + " (" + (6 * c) + " mg)"
            };
          }
        },
        doxiciclina: { gen: "Doxiciclina", pres: "cápsulas de 100 mg", mg: 100, uni: "cápsula", via: "oral", max: 200, pregAvoid: true, minEdad: 8, maxDias: 84, maxTxt: "100 mg/día; hasta 12 semanas" },
        valaciclovir: { gen: "Valaciclovir", pres: "tabletas de 500 mg", mg: 500, uni: "tableta", via: "oral", max: 3000, ajusteTfg: 50, ajusteTxt: "valaciclovir con TFG < 50 mL/min: 30–49 mL/min 1 g c/12 h; 10–29 mL/min 1 g c/24 h; < 10 mL/min 500 mg c/24 h (ficha técnica de herpes zóster)." },
        cefalexina: { gen: "Cefalexina", pres: "cápsulas de 500 mg", mg: 500, uni: "cápsula", via: "oral", max: 4000, bl: true, ajusteTfg: 50, ajusteTxt: "cefalexina con TFG < 50 mL/min: espaciar el intervalo (catálogo del Recetario)." },
        cefalexina_ped: { cat: "cefalexina", gen: "Cefalexina", pres: "suspensión 250 mg/5 mL", mg: null, uni: "mL", uniPl: "mL", via: "oral", bl: true, maxTxt: "50 mg/kg/día en 3 tomas; máx. 500 mg por toma" },
        tmpsmx: { gen: "Trimetoprima con sulfametoxazol", pres: "tabletas de 160/800 mg", mg: 160, uni: "tableta", via: "oral", max: 320, pregAvoid: true, minTfg: 15, ajusteTfg: 30, ajusteTxt: "TMP-SMX con TFG 15–30 mL/min: reducir 50 %; evitar con TFG < 15 (catálogo del Recetario)." },
        clindamicina: { gen: "Clindamicina (sistémica)", pres: "cápsulas de 300 mg", mg: 300, uni: "cápsula", via: "oral", max: 1800 },
        cetirizina: { gen: "Cetirizina", pres: "tabletas de 10 mg", mg: 10, uni: "tableta", via: "oral", max: 10, minTfg: 10, ajusteTfg: 50, ajusteTxt: "cetirizina con TFG 30–49 mL/min: 5 mg c/24 h; 10–29 mL/min: 5 mg c/48 h; < 10 mL/min: sin receta (ficha técnica UE)." },
        cetirizina_ped: { cat: "cetirizina", gen: "Cetirizina", pres: "solución oral 1 mg/mL", mg: null, uni: "mL", uniPl: "mL", via: "oral", minEdad: 0.5, minTfg: 10, ajusteTfg: 50, ajusteTxt: "cetirizina pediátrica con TFG < 50 mL/min: ajuste POR PRECISAR (sin receta automática).", maxTxt: "0.25 mg/kg/día en una toma; máx. 10 mg/día" }
      };
      const catIdDe = (key) => (DERMA_DRUGS[key] ? (DERMA_DRUGS[key].cat || key) : "");

      const RX_PROTOS = ["ctop", "urt", "cel", "imp", "zos", "esc", "tin", "acne", "da"];
      let activeProto = "ctop";
      const rxState = { items: [], diag: "", indic: "", edited: false, blocked: false };

      function pediDose(peso, mgKg, maxAdulto) {
        return Math.min(Math.round(peso * mgKg), maxAdulto);
      }
      const roundHalf = (x) => Math.round(x * 2) / 2;
      /* Puras: decisiones de la guía */
      // Pedi Assist: cetirizina 0.25 mg/kg/día, máx. 10 mg, solución de 1 mg/mL (mL = mg), desde 6 meses
      function cetirizinaPed(peso) { const mg = Math.min(10, roundHalf(peso * 0.25)); return { mg, ml: mg }; }
      // Cetirizina del adulto con TFG baja (ficha técnica UE): 30–49 → 5 mg c/24 h; 10–29 → 5 mg c/48 h; < 10 → sin receta
      function cetirizinaAdulto(tfg) {
        const t = Number.isFinite(tfg) ? tfg : 90;
        if (t < 10) return { bloquea: true, cant: 0, freq: 24 };
        if (t < 30) return { bloquea: false, cant: 0.5, freq: 48 };
        if (t < 50) return { bloquea: false, cant: 0.5, freq: 24 };
        return { bloquea: false, cant: 1, freq: 24 };
      }
      // Cefalexina 50 mg/kg/día c/8 h; suspensión 250 mg/5 mL (50 mg/mL). El volumen se redondea hacia abajo a 0.5 mL y no pasa de 500 mg por toma (10 mL)
      const CEFALEXINA_SUSP = { mgMl: 50, topeMg: 500 };
      function cefalexinaPed(peso) {
        const mgCalc = pediDose(peso, 50 / 3, 667);
        const ml = Math.min(CEFALEXINA_SUSP.topeMg / CEFALEXINA_SUSP.mgMl, Math.floor((mgCalc / CEFALEXINA_SUSP.mgMl) * 2) / 2);
        return { mg: ml * CEFALEXINA_SUSP.mgMl, mgCalc, ml };
      }
      // Escabiosis: ivermectina 200 mcg/kg con tabletas de 6 mg; ≥ 15 kg
      function ivermectinaTabs(peso) {
        if (!Number.isFinite(peso) || peso < 15) return null;
        const tabla = peso < 25 ? 3 : peso < 36 ? 6 : peso < 51 ? 9 : peso < 66 ? 12 : peso < 80 ? 15 : Math.round((peso * 0.2) / 3) * 3;
        return { mg: tabla, tabs: tabla / 6 };
      }
      // Valaciclovir en zóster con ajuste renal (ficha técnica; copiado de ORL Assist)
      function valaciclovirZoster(tfg) {
        const t = Number.isFinite(tfg) ? tfg : 90;
        if (t >= 50) return { cant: 2, freq: 8 };
        if (t >= 30) return { cant: 2, freq: 12 };
        if (t >= 10) return { cant: 2, freq: 24 };
        return { cant: 1, freq: 24 };
      }

      function getRxCtx() {
        const daCara = $("rx-da-cara").checked;
        return {
          peso: parseFloat($("rx-peso").value),
          edad: parseFloat($("rx-edad").value),
          tfg: parseFloat($("rx-tfg").value),
          alergiaBL: $("rx-alergia").checked,
          embarazo: $("rx-embarazo").checked,
          gastritis: $("rx-gastritis").checked,
          hepato: $("rx-hepato").checked,
          ct: { zona: $("ct-zona").value, sev: $("ct-sev").value, regs: ctRegs() },
          ctZona: activeProto === "da" && daCara ? "cara_pliegues" : $("ct-zona").value,
          urtAngio: $("rx-urt-angio").checked, urtAna: $("rx-urt-ana").checked,
          celPur: $("rx-cel-pur").checked, impExt: $("rx-imp-ext").checked,
          zosRiesgo: $("rx-zos-riesgo").checked, zos72: $("rx-zos-72").checked,
          escMetodo: $("rx-esc-metodo").value, escCostrosa: $("rx-esc-costrosa").checked,
          tinCabeza: $("rx-tin-cabeza").checked, tinAg: $("rx-tin-ag").value,
          acneSev: $("rx-acn-sev").value,
          daCara, daSev: $("rx-da-sev").value
        };
      }

      function buildProtocolData(proto, c) {
        const edad = Number.isFinite(c.edad) ? c.edad : NaN;
        const isPed = Number.isFinite(edad) && edad > 0 && edad < 18;
        const pesoOk = Number.isFinite(c.peso) && c.peso > 0;
        const edadA = Number.isFinite(edad) ? edad : 30;
        const it = (key, cant, freq, dias, nota = "", g = null) => (g ? { key, cant, freq, dias, nota, g } : { key, cant, freq, dias, nota });
        const T = DERMA_TOPICS[proto === "zos" ? "zosrx" : proto];
        const d = { title: T.titulo, diag: T.titulo, fuente: T.fuente, topic: proto === "zos" ? "zosrx" : proto, guide: "", items: [], indic: "" };
        const stop = (msg) => { d.blocked = true; d.items = []; d.guide = msg; return d; };
        const needPeso = () => isPed && !pesoOk;
        const ALARMA_PIEL = "\nAcudir a Urgencias si: la lesión avanza rápido, aparecen ampollas, dolor intenso desproporcionado, fiebre alta, afectación de ojos o mucosas, dificultad para respirar o hinchazón de labios o lengua.";
        // Antibiótico oral para piel (celulitis y casos extensos de impétigo): MG Assist (adulto) y Pedi Assist (niño)
        const abxOral = (dias, purulenta) => {
          let g = "";
          const out = [];
          if (isPed) {
            if (purulenta) { g += "• Purulenta en niño: drenaje y referencia; el esquema oral pediátrico queda POR PRECISAR (sin receta automática).\n"; }
            else if (c.alergiaBL) { const cl = pediDose(c.peso, 10, 600); g += "• Alergia a betalactámicos: clindamicina 30 mg/kg/día c/8 h = " + cl + " mg por toma (máx. 1,800 mg/día VO). Agrégala desde el catálogo con la presentación pediátrica.\n"; }
            else { const cf = cefalexinaPed(c.peso); g += "• Cefalexina 50 mg/kg/día c/8 h (máx. 500 mg por toma): " + cf.mg + " mg por toma = " + cf.ml + " mL de suspensión 250 mg/5 mL por " + dias + " días (mL redondeado hacia abajo a 0.5).\n"; out.push(it("cefalexina_ped", cf.ml, 8, dias, "= " + cf.mg + " mg por toma (50 mg/kg/día)")); }
          } else if (purulenta) {
            if (c.alergiaBL || c.embarazo) { g += "• Purulenta con alergia a betalactámicos o embarazo: drenaje si hay absceso + clindamicina 300 mg VO c/8 h por 7 días (máx. 1,800 mg/día).\n"; out.push(it("clindamicina", 1, 8, 7)); }
            else { g += "• Purulenta o sospecha de SARM: drenaje si hay absceso + TMP-SMX 160/800 mg VO c/12 h por 7 días (máx. 320 mg de TMP/día; TFG 15–30 reducir 50 %, < 15 evitar).\n"; out.push(it("tmpsmx", 1, 12, 7)); }
          } else if (c.alergiaBL) { g += "• No purulenta con alergia a betalactámicos: clindamicina 300 mg VO c/8 h por 7 días (máx. 1,800 mg/día).\n"; out.push(it("clindamicina", 1, 8, 7)); }
          else { g += "• No purulenta: cefalexina 500 mg VO c/6 h por " + dias + " días (máx. 4,000 mg/día; extender si no mejora).\n"; out.push(it("cefalexina", 1, 6, dias)); }
          return { g, items: out };
        };
        // Corticoide tópico por zona y FTU
        const ctop = (zona, sev, regs, titulo) => {
          const dec = ctDecide(zona, sev, edadA), farm = CT_FARMACO[dec.pot];
          const ft = ftuTotal(edadA, regs), g = ftuGramos(ft);
          let t = "";
          if (ft === null) return { g: "• Menor de 3 meses: sin cálculo de FTU ni corticoide automático (POR PRECISAR); valoración por pediatría o dermatología.\n", items: [], blocked: true };
          t += "• " + titulo + ": potencia " + CT_POT_NOMBRE[dec.pot] + " (" + DERMA_DRUGS[farm].gen + ") según zona, gravedad y edad; la máxima permitida aquí es " + CT_POT_NOMBRE[dec.max] + ".\n";
          if (zona === "cara_pliegues") t += "• Cara, párpados, pliegues, genitales y área del pañal: solo baja potencia.\n";
          if (edadA < 12) t += "• Menor de 12 años: sin muy alta potencia.\n";
          dec.notas.forEach((x) => { t += "• " + x + "\n"; });
          if (ftuNota(edadA)) t += "• " + ftuNota(edadA) + "\n";
          const freq = dec.pot === 1 ? 12 : 24, dias = 7;
          if (g) t += "• " + ft + " FTU = " + g + " g por aplicación (1 FTU = 0.5 g); " + ctSemanaG(g, 24 / freq) + " g por semana.\n";
          else t += "• Marca las regiones afectadas en la calculadora de Inicio para calcular los gramos por FTU.\n";
          if (dec.pot === 4) t += "• Clobetasol: máx. 50 g/semana y 2 semanas continuas.\n";
          t += "• Duración inicial " + dias + " días; reevaluar (duración definitiva: POR PRECISAR). No usar en infecciones cutáneas no tratadas.\n";
          return { g: t, items: [it(farm, 1, freq, dias, "", g)] };
        };

        if (proto === "ctop") {
          d.diag = "Dermatosis inflamatoria: corticoide tópico";
          const r = ctop(c.ct && c.ct.zona ? c.ct.zona : "tronco_ext", c.ct && c.ct.sev ? c.ct.sev : "moderada", (c.ct && c.ct.regs) || [], "Corticoide tópico");
          if (r.blocked) return stop("PROTOCOLO: CORTICOIDE TÓPICO\n" + r.g);
          d.guide = "PROTOCOLO: CORTICOIDE TÓPICO POR ZONA Y POTENCIA\n" + r.g;
          d.items = r.items;
          d.indic = "Aplicar capa fina solo en las lesiones, después de hidratar la piel; lavarse las manos tras aplicar.\nNo usar en la cara ni en pliegues salvo indicación médica. Acudir al médico si no mejora en 1–2 semanas, si hay infección, estrías o adelgazamiento de la piel.";
          return d;
        }

        if (proto === "urt") {
          d.diag = "Urticaria aguda";
          if (c.urtAna) return stop("⛔ Datos de anafilaxia: adrenalina IM primero (Urgencias → Urticaria/anafilaxia). Sin receta automática.");
          if (c.urtAngio) return stop("⛔ Angioedema sin ronchas (con o sin IECA): posible angioedema por bradicinina. El antihistamínico y el esteroide no sirven; referir. Sin receta automática.");
          if (needPeso()) return stop("⛔ Captura el peso (kg) del paciente pediátrico para calcular la dosis por kg.");
          let g = "PROTOCOLO: URTICARIA AGUDA\n• Antihistamínico H1 de 2.ª generación a dosis estándar; sin esteroide automático y sin hidroxizina de rutina.\n";
          if (isPed && edad < 0.5) return stop("⛔ Menor de 6 meses: sin antihistamínico automático (POR PRECISAR).");
          if (Number.isFinite(c.tfg) && c.tfg < 10) return stop("⛔ Cetirizina con TFG < 10 mL/min: sin receta (ficha técnica UE).");
          if (isPed && Number.isFinite(c.tfg) && c.tfg < 50) return stop("⛔ Niño con TFG < 50 mL/min: el ajuste renal de cetirizina queda POR PRECISAR; sin receta automática.");
          if (isPed) { const p = cetirizinaPed(c.peso); g += "• Niño: cetirizina 0.25 mg/kg/día en una toma desde los 6 meses (máx. 10 mg/día) = " + p.mg + " mg = " + p.ml + " mL de solución 1 mg/mL c/24 h.\n"; d.items.push(it("cetirizina_ped", p.ml, 24, 7, "= " + p.mg + " mg una vez al día")); }
          else {
            const ca = cetirizinaAdulto(c.tfg);
            if (ca.cant < 1) g += "• Adulto con TFG " + c.tfg + " mL/min: cetirizina 5 mg VO c/" + ca.freq + " h (ficha técnica UE: TFG 30–49 c/24 h; 10–29 c/48 h; < 10 sin receta).\n";
            else g += "• Adulto: cetirizina 10 mg VO c/24 h (máx. 10 mg/día). Alternativas: loratadina 10 mg, bilastina 20 mg, fexofenadina 180 mg o levocetirizina 5 mg c/24 h.\n";
            d.items.push(it("cetirizina", ca.cant, ca.freq, 7, ca.cant < 1 ? "ajuste renal; suspender al ceder las ronchas" : "suspender al ceder las ronchas"));
          }
          g += "• No aumentar la dosis hasta 4× de forma automática: a criterio del especialista en urticaria crónica.\n• Esteroide corto: POR PRECISAR; sin receta automática.\n";
          d.guide = g;
          d.indic = "Evitar el desencadenante sospechoso (fármaco, alimento, calor, roce).\nAcudir a Urgencias si: dificultad para respirar o tragar, hinchazón de labios, lengua o cara, mareo, desmayo o vómito persistente.";
          return d;
        }

        if (proto === "cel") {
          d.diag = c.celPur ? "Celulitis purulenta / absceso" : "Celulitis / erisipela";
          if (needPeso()) return stop("⛔ Captura el peso (kg) del paciente pediátrico para calcular la dosis por kg.");
          const r = abxOral(5, !!c.celPur); // IDSA 2014: 5 días en niño y en adulto
          d.guide = "PROTOCOLO: CELULITIS / ERISIPELA (IDSA 2014)\n• Marcar el borde del eritema, elevar la extremidad y tratar la causa (tiña interdigital, edema).\n" + r.g;
          d.items = r.items;
          d.indic = "Marcar con pluma el borde del enrojecimiento para vigilar el avance; elevar la extremidad; completar el esquema." + ALARMA_PIEL;
          return d;
        }

        if (proto === "imp") {
          d.diag = c.impExt ? "Impétigo extenso o bulloso" : "Impétigo localizado";
          if (c.impExt) {
            if (needPeso()) return stop("⛔ Captura el peso (kg) del paciente pediátrico para calcular la dosis por kg.");
            const r = abxOral(7, false);
            d.guide = "PROTOCOLO: IMPÉTIGO EXTENSO O BULLOSO\n• Antibiótico oral por 7 días (esquema de celulitis no purulenta).\n" + r.g;
            d.items = r.items;
          } else {
            d.guide = "PROTOCOLO: IMPÉTIGO LOCALIZADO\n• Mupirocina 2 % c/12 h por 5 días (IDSA 2014). Alternativa: ácido fusídico 2 % c/8 h por 5–7 días (NICE NG153, 2020).\n• Retirar costras con agua tibia y jabón; lavado de manos; no compartir toallas.\n";
            d.items = [it("mupirocina", 1, 12, 5, "en las lesiones, capa fina")];
          }
          d.indic = "Lavar las lesiones con agua y jabón, no rascar ni compartir toallas; cubrir las lesiones." + ALARMA_PIEL;
          return d;
        }

        if (proto === "zos") {
          d.diag = "Herpes zóster";
          if (c.zosRiesgo) return stop("⛔ Zóster oftálmico, diseminado o en inmunocomprometido: sin receta automática. Oftalmología el mismo día u hospitalizar (aciclovir IV: dosis POR PRECISAR).");
          if (isPed) return stop("⛔ Niños: sin receta automática de antiviral para zóster (POR PRECISAR).");
          const v = valaciclovirZoster(c.tfg);
          let g = "PROTOCOLO: HERPES ZÓSTER (Dworkin 2007)\n• Valaciclovir 1 g VO c/8 h por 7 días, idealmente en las primeras 72 h (máx. 3,000 mg/día).\n";
          if (Number.isFinite(c.tfg) && c.tfg < 50) g += "• Ajuste renal (TFG " + c.tfg + " mL/min): " + (v.freq === 12 ? "1 g c/12 h" : v.freq === 24 && v.cant === 2 ? "1 g c/24 h" : "500 mg c/24 h") + " (ficha técnica de herpes zóster).\n";
          if (!c.zos72) g += "• Inicio después de 72 h: el beneficio es menor; decisión del médico (POR PRECISAR).\n";
          g += "• Alternativa: aciclovir 800 mg 5 veces al día por 7 días (máx. 4,000 mg/día).\n";
          d.guide = g;
          d.items = [it("valaciclovir", v.cant, v.freq, 7, c.zos72 ? "" : "inicio después de 72 h")];
          d.indic = "Cubrir las lesiones y evitar el contacto con embarazadas, recién nacidos y personas inmunodeprimidas sin varicela previa hasta que se formen costras.\nAcudir a Urgencias si: lesiones cerca del ojo o en la punta de la nariz, pérdida de visión, fiebre alta o lesiones que se extienden a otras zonas.";
          return d;
        }

        if (proto === "esc") {
          d.diag = "Escabiosis";
          if (c.escCostrosa) return stop("⛔ Escabiosis costrosa: referir; sin receta automática.");
          let g = "PROTOCOLO: ESCABIOSIS (IUSTI/EADV 2016; CDC 2024)\n";
          if (c.escMetodo === "ivermectina") {
            if (!pesoOk) return stop("⛔ Captura el peso (kg): la ivermectina solo se calcula con peso (≥ 15 kg).");
            if (c.peso < 15) return stop("⛔ Ivermectina: no con menos de 15 kg. Usa permetrina 5 % (desde los 2 meses).");
            if (c.embarazo) return stop("⛔ Ivermectina: no en embarazo ni lactancia. Usa permetrina 5 %.");
            const iv = ivermectinaTabs(c.peso);
            g += "• Ivermectina 200 mcg/kg VO con alimento, repetir a los 7 días: " + iv.mg + " mg (" + iv.tabs + " tableta(s) de 6 mg) por toma. Solo con ≥ 15 kg y sin embarazo ni lactancia.\n";
            d.items = [it("ivermectina", iv.tabs, 168, 8)];
          } else {
            if (Number.isFinite(edad) && edad * 12 < 2) return stop("⛔ Permetrina: no en menores de 2 meses; referir a pediatría.");
            g += "• Permetrina 5 % del cuello a los pies (incluida la cabeza en menores de 2 años y adultos mayores), 8–12 h; repetir a los 7 días. Desde los 2 meses.\n";
            d.items = [it("permetrina", 1, 168, 8)];
          }
          g += "• Tratar a los contactos al mismo tiempo; lavar la ropa y la ropa de cama a 60 °C o guardarla en bolsa cerrada 72 h.\n• El prurito puede persistir semanas tras el tratamiento. Escabiosis costrosa: referir.\n";
          d.guide = g;
          d.indic = "Aplicar o tomar el medicamento exactamente como se indica y repetirlo a los 7 días. Tratar a los convivientes el mismo día; lavar ropa y sábanas a 60 °C o sellarlas 72 h.\nAcudir al médico si el prurito empeora, hay pus o costras gruesas o no mejora en 4 semanas.";
          return d;
        }

        if (proto === "tin") {
          d.diag = "Tiña";
          if (c.tinCabeza) return stop("⛔ Tiña de la cabeza: requiere tratamiento oral; sin receta automática en esta versión (POR PRECISAR). Referir a dermatología/pediatría (BAD 2014).");
          let g = "PROTOCOLO: TIÑA DEL CUERPO, INGUINAL Y DEL PIE\n";
          if (c.tinAg === "terbinafina") { g += "• Terbinafina 1 % c/24 h por 1–2 semanas (se usan 7 días).\n"; d.items = [it("terbinafina_topica", 1, 24, 7, "en la lesión y 2 cm alrededor")]; }
          else { g += "• Clotrimazol 1 % c/12 h por 2–4 semanas (se usan 14 días; pie: 4 semanas (BAD)); seguir 1–2 semanas tras la curación.\n"; d.items = [it("clotrimazol_topico", 1, 12, 14, "en la lesión y 2 cm alrededor")]; }
          g += "• Tiña de la cabeza: oral, no se receta aquí. Uñas y piel extensa: referir.\n";
          d.guide = g;
          d.indic = "Mantener la piel seca y limpia; no compartir toallas ni calzado. Seguir el tratamiento aunque desaparezca la lesión.\nAcudir al médico si no mejora en 2 semanas o hay pus, fiebre o lesiones en el cuero cabelludo.";
          return d;
        }

        if (proto === "acne") {
          d.diag = "Acné";
          if (c.acneSev === "grave") return stop("⛔ Acné grave o noduloquístico: isotretinoína solo con referencia a dermatología; nunca receta automática.");
          let g = "PROTOCOLO: ACNÉ (AAD 2024)\n";
          if (c.embarazo) g += "• Embarazo o lactancia: sin tretinoína ni doxiciclina; referir.\n";
          else { g += "• Tretinoína 0.025–0.05 % por la noche (se usa 0.025 %); fotoprotección obligatoria.\n"; d.items.push(it("tretinoina_topica", 1, 24, 84, "en el rostro limpio y seco")); }
          g += "• Peróxido de benzoilo 2.5–5 % por la mañana (se usa 2.5 %).\n";
          d.items.push(it("peroxido_benzoilo", 1, 24, 84, "en el rostro limpio y seco"));
          if (c.acneSev === "moderado") {
            if (c.embarazo || (Number.isFinite(edad) && edad < 8)) g += "• Moderado inflamatorio: doxiciclina no se receta en embarazo ni en menores de 8 años; referir.\n";
            else { g += "• Moderado inflamatorio: además doxiciclina 100 mg VO c/24 h hasta 12 semanas (máx. 200 mg/día); nunca en menores de 8 años ni en embarazo.\n"; d.items.push(it("doxiciclina", 1, 24, 84, "con agua, sin acostarse")); }
          }
          g += "• Isotretinoína: solo con referencia, nunca receta automática.\n";
          d.guide = g;
          d.indic = "Usar protector solar a diario. Tretinoína solo por la noche; peróxido de benzoilo por la mañana (puede decolorar la ropa). Mejoría en 6–8 semanas.\nAcudir al médico si hay quistes dolorosos, cicatrices, irritación intensa o embarazo.";
          return d;
        }

        if (proto === "da") {
          d.diag = "Dermatitis atópica";
          let g = "PROTOCOLO: DERMATITIS ATÓPICA (AAD 2023)\n• Emoliente diario abundante (texto libre; no está en el catálogo).\n• Sin antihistamínico oral para el eccema.\n";
          if (c.daCara) {
            if (Number.isFinite(edad) && edad < 2) return stop("⛔ Menor de 2 años con eccema de cara o pliegues: tacrolimus sin receta automática (POR PRECISAR).");
            const alto = !Number.isFinite(edad) || edad >= 16;
            g += "• Cara y pliegues: tacrolimus " + (alto ? "0.1 % (desde los 16 años)" : "0.03 % (2 a 15 años)") + " c/12 h; fotoprotección. Sin corticoide de potencia alta en estas zonas.\n";
            d.items = [it(alto ? "tacrolimus_topico_01" : "tacrolimus_topico", 1, 12, 14, "en cara o pliegues, capa fina")];
          } else {
            const r = ctop("tronco_ext", c.daSev === "leve" ? "leve" : "moderada", (c.ct && c.ct.regs) || [], "Brote en tronco y extremidades");
            if (r.blocked) return stop("PROTOCOLO: DERMATITIS ATÓPICA\n" + r.g);
            g += r.g; d.items = r.items;
          }
          d.guide = g;
          d.indic = "Emoliente al menos 2 veces al día, baños cortos con agua tibia y jabón suave; evitar desencadenantes.\nAcudir al médico si hay costras con pus, fiebre, dolor o no mejora en 1–2 semanas.";
          return d;
        }
        return stop("Protocolo no reconocido.");
      }

      // Tubos a surtir = ceil(g totales / g del tubo). El catálogo del Recetario no trae gramos por tubo: 1 tubo y POR PRECISAR
      function ctTubos(gTotal, gTubo) {
        const gt = Number(gTotal), gp = Number(gTubo);
        if (gt > 0 && gp > 0) return { n: Math.max(1, Math.ceil(gt / gp)), conocido: true };
        return { n: 1, conocido: false };
      }
      /* Pura: lo que se imprime y lo que viaja al Recetario salen de la misma fuente */
      function formatRxItem(item) {
        const d = DERMA_DRUGS[item.key];
        if (!d) return { title: "", line: "", total: "", controlado: "", max: "", dosis: "", n: 0, unidad: "", dailyMg: 0 };
        const freq = Number(item.freq || 24), tpd = 24 / freq;
        const cant = Number(item.cant || 1), dias = Number(item.dias || 1);
        const uniPl = d.uniPl || d.uni + "s";
        let line, total, n, unidad, dosis;
        if (d.fmt) {
          const f = d.fmt(item);
          line = f.line; total = f.total; n = f.n; unidad = f.unidad; dosis = f.dosis;
        } else if (d.tipo === "top") {
          const g = Number(item.g) > 0 ? Number(item.g) : null;
          line = "Aplicar una capa fina" + (g ? " (aprox. " + g + " g por aplicación)" : "") + " sobre la zona afectada, " + (d.momento || "cada " + freq + " horas") + ", durante " + dias + (dias === 1 ? " día" : " días") + (item.nota ? ", " + item.nota : "") + ".";
          const gt = g ? Math.ceil(g * tpd * dias) : null;
          const tb = ctTubos(gt, d.gTubo), uTubo = d.surtirUni || "tubo";
          total = !gt ? "Surtir: 1 " + uTubo + "."
            : tb.conocido ? "Surtir: " + tb.n + " " + (tb.n === 1 ? uTubo : uTubo + "s") + " de " + d.gTubo + " g (se necesitan aprox. " + gt + " g en total)."
              : "Surtir: 1 " + uTubo + " (" + gt + " g en total; tubos según presentación: POR PRECISAR).";
          n = tb.n; unidad = tb.n === 1 ? uTubo : uTubo + "s"; dosis = g ? g + " g (capa fina)" : "capa fina";
        } else {
          const tot = Math.ceil(cant * tpd * dias);
          const uni = cant === 1 ? d.uni : uniPl, uniTot = tot === 1 ? d.uni : uniPl;
          const dosisMg = d.mg ? " (" + (d.mg * cant) + " mg)" : "";
          line = "Tomar " + cant + " " + uni + dosisMg + " por vía " + d.via + " cada " + item.freq + " horas durante " + dias + (dias === 1 ? " día" : " días") + (item.nota ? ", " + item.nota : "") + ".";
          total = "Surtir: " + tot + " " + uniTot + ".";
          n = tot; unidad = uniTot; dosis = cant + " " + uni + dosisMg;
        }
        const max = d.max ? d.max + " mg/día" : (d.maxTxt || "").replace(/^máx\. /, "");
        return { title: d.gen.toUpperCase() + " — " + d.pres, line, total, max, controlado: "", gen: d.gen, dailyMg: d.mg ? d.mg * cant * tpd : 0, n, unidad, dosis };
      }

      function validateReceta(items, ctx) {
        const warns = [];
        let cortis = 0;
        items.forEach((it) => {
          const d = DERMA_DRUGS[it.key]; if (!d) return;
          const fx = formatRxItem(it);
          const freq = Number(it.freq || 24), tpd = 24 / freq, cant = Number(it.cant || 1), dias = Number(it.dias || 1);
          if (d.max && fx.dailyMg > d.max) warns.push("⛔ Dosis diaria de " + d.gen + " (" + fx.dailyMg + " mg/d) excede el máximo (" + d.max + " mg/d).");
          if (d.bl && ctx.alergiaBL) warns.push("⛔ ALERGIA: " + d.gen + " es betalactámico y el paciente tiene alergia registrada.");
          if (d.pregAvoid && ctx.embarazo) warns.push("⛔ EMBARAZO: evitar " + d.gen + " en embarazo/lactancia.");
          if (d.minEdad && Number.isFinite(ctx.edad) && ctx.edad < d.minEdad) warns.push("⛔ EDAD: evitar " + d.gen + " (" + d.pres + ") en menores de " + d.minEdad + " años.");
          if (d.minEdadMeses && Number.isFinite(ctx.edad) && ctx.edad * 12 < d.minEdadMeses) warns.push("⛔ EDAD: " + d.gen + " no se usa en menores de " + d.minEdadMeses + " meses.");
          if (d.minPeso && !(Number.isFinite(ctx.peso) && ctx.peso >= d.minPeso)) warns.push("⛔ PESO: " + d.gen + " solo con peso ≥ " + d.minPeso + " kg (captura el peso).");
          if (d.minTfg && Number.isFinite(ctx.tfg) && ctx.tfg < d.minTfg) warns.push("⛔ RENAL: " + d.gen + " contraindicado con TFG < " + d.minTfg + " mL/min.");
          if (d.ajusteTfg && Number.isFinite(ctx.tfg) && ctx.tfg < d.ajusteTfg) warns.push("⚠️ AJUSTE RENAL: " + d.ajusteTxt);
          if (d.maxDias && dias > d.maxDias) warns.push("⛔ DURACIÓN: " + d.gen + " no debe pasar de " + d.maxDias + " días (" + d.maxTxt + ").");
          if (it.key === "ivermectina" && Number.isFinite(ctx.peso) && d.mg * cant > 0.2 * ctx.peso + 3) warns.push("⛔ Dosis de ivermectina por encima de 200 mcg/kg para " + ctx.peso + " kg.");
          if (d.pot) {
            cortis++;
            const g = Number(it.g) || 0;
            if (d.maxGSem && g > 0 && g * tpd * 7 > d.maxGSem + 1e-9) warns.push("⛔ " + d.gen + ": " + r1(g * tpd * 7) + " g/semana excede el máximo de " + d.maxGSem + " g/semana.");
            if (d.pot > ctMaxPot(ctx.ctZona || "tronco_ext", ctx.edad)) warns.push("⛔ POTENCIA: " + d.gen + " (potencia " + CT_POT_NOMBRE[d.pot] + ") no se usa en esta zona o edad (cara, pliegues, genitales y pañal solo baja; sin muy alta potencia en menores de 12 años).");
          }
        });
        if (cortis > 1) warns.push("⚠️ Duplicidad terapéutica: hay más de un corticoide tópico en la receta.");
        return warns;
      }

