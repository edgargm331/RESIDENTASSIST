      /* =======================================================
         ESCALAS, CALCULADORAS Y GUÍAS DE DERMATOLOGÍA (SCORTEN, RegiSCAR, % SCT, PASI, SCORAD, EASI, ABCDE,
         corticoide tópico + FTU, función renal) + URGENCIAS (SJS/NET, DRESS, urticaria/anafilaxia, fascitis, zóster, eritrodermia)
         + FUENTES VISIBLES. Lo no verificado va como POR PRECISAR.
      ======================================================= */
      const calcSummaries = {};

      /* Fuente visible de cada tema (una sola verdad: se pinta en todos los .fuente-derma). El texto clínico lo aprueba el médico. */
      const DERMA_TOPICS = {
        scorten: { titulo: "SCORTEN y clasificación SJS/NET", fuente: "Bastuji-Garin et al., J Invest Dermatol 2000 (SCORTEN; calcular en las primeras 24 h y el día 3); clasificación por superficie desprendida: Bastuji-Garin et al., Arch Dermatol 1993. Urea: el criterio original es > 10 mmol/L = BUN > 28 mg/dL o urea > 60 mg/dL (urea = BUN × 2.14). Marco nacional: GPC IMSS-398-10 (SJS/NET)." },
        regiscar: { titulo: "RegiSCAR (DRESS)", fuente: "Kardaun et al., Br J Dermatol 2007 (puntaje de −4 a 9) y Br J Dermatol 2013. Marco nacional: GPC IMSS (clave POR PRECISAR)." },
        sct: { titulo: "% de superficie corporal (SCT)", fuente: "palma con dedos ≈ 1 % (convención); mano completa ≈ 0.8 % y palma sola ≈ 0.5 % (Rhodes, Br J Dermatol 2013); regla de los 9 del adulto: Wallace, Lancet 1951. Las tablas pediátricas (Lund-Browder) quedan para la v1.1." },
        pasi: { titulo: "PASI (psoriasis)", fuente: "Fredriksson y Pettersson, Dermatologica 1978; Finlay, Br J Dermatol 2005 (regla de los 10: PASI > 10 = moderada-grave). Pesos de adulto; los pesos pediátricos: POR PRECISAR. Marco nacional: GPC IMSS-696-13 (psoriasis)." },
        scorad: { titulo: "SCORAD / oSCORAD (dermatitis atópica)", fuente: "European Task Force on Atopic Dermatitis, Dermatology 1993 (SCORAD = A/5 + 7B/2 + C); Kunz et al., Dermatology 1997 (oSCORAD sin C: < 15 leve, 15–40 moderada, > 40 grave)." },
        easi: { titulo: "EASI (dermatitis atópica)", fuente: "Hanifin et al., Exp Dermatol 2001 (EASI); Leshem et al., Br J Dermatol 2015 (bandas de gravedad). Pesos de adulto (≥ 8 años) y de niño (0–7 años)." },
        abcde: { titulo: "ABCDE y «patito feo» (lesión pigmentada)", fuente: "Friedman, Rigel y Kopf, CA Cancer J Clin 1985 (ABCD, con E de evolución); E: Abbasi, JAMA 2004; Grob y Bonerandi, Arch Dermatol 1998 (signo del patito feo). Lista de cotejo: no diagnostica melanoma. Marco nacional: GPC IMSS-099-08 (melanoma cutáneo)." },
        ctop: { titulo: "Corticoide tópico por zona y FTU", fuente: "Long y Finlay, Clin Exp Dermatol 1991 (unidad de punta de dedo, 1 FTU = 0.5 g en el adulto); Long et al., Br J Dermatol 1998 (FTU pediátrica por edad; valores según la tabla del BNF 2025, POR PRECISAR verificar contra el original); potencia por gravedad según GPC IMSS-706-14 (2014) y NICE CG57 (leve baja, moderada media, grave alta; < 12 años: moderada baja; < 1 año: tope en baja; muy alta solo ≥ 12 años en palmas, plantas o cuero cabelludo con enfermedad grave); potencias en 4 grupos (la potencia media no tiene fármaco puro en el catálogo del Recetario: POR PRECISAR). Clobetasol: máx. 50 g/semana y 2 semanas continuas (tope del catálogo del Recetario)." },
        sjs: { titulo: "SJS/NET: urgencia", fuente: "Creamer et al., UK guidelines for SJS/TEN, Br J Dermatol 2016; Bastuji-Garin et al., J Invest Dermatol 2000. Sin dosis de inmunomoduladores (ciclosporina, IgIV, esteroide) en la v1.0: POR PRECISAR. Marco nacional: GPC IMSS-398-10 (SJS/NET)." },
        dress: { titulo: "DRESS: urgencia", fuente: "Kardaun et al., Br J Dermatol 2013; Kardaun et al., Br J Dermatol 2007. Dosis de esteroide sistémico: POR PRECISAR (en la v1.0 solo valoración por dermatología o medicina interna)." },
        urt: { titulo: "Urticaria, angioedema y anafilaxia", fuente: "Urticaria: EAACI/GA²LEN/EuroGuiDerm/APAAACI 2021, Zuberbier et al., Allergy 2022 (antihistamínico H1 de 2.ª generación a dosis estándar; niños: cetirizina 0.25 mg/kg/día desde los 6 meses, copiada de Pedi Assist). Anafilaxia: WAO Anaphylaxis Guidance 2020, Cardona et al., World Allergy Organ J 2020 (adrenalina IM 0.01 mg/kg de 1 mg/mL; máx. 0.3 mg en < 12 años y 0.5 mg en ≥ 12 años o adultos; tope pediátrico 0.3 mg pendiente de confirmar por el médico; Urg usa 0.5; en betabloqueo, glucagón: adulto 1–5 mg IV, niño 20–30 mcg/kg IV, máx. 1 mg). Marco nacional: GPC ISSSTE-661-13 (urticaria) y Guía Mexicana de Urticaria, Rev Alerg Mex 2014." },
        fasc: { titulo: "Infección grave de piel (fascitis necrosante)", fuente: "IDSA 2014, Stevens et al., Clin Infect Dis 2014 (infecciones de piel y tejidos blandos). Sin LRINEC: su sensibilidad es baja y no descarta." },
        zos: { titulo: "Herpes zóster de riesgo", fuente: "Dworkin et al., Clin Infect Dis 2007 (zóster y neuralgia posherpética). Aciclovir IV: dosis POR PRECISAR, sin receta automática. Marco nacional: GPC-SS-217-21 (herpes zóster)." },
        erit: { titulo: "Eritrodermia", fuente: "Sin guía de práctica verificada (2026): POR PRECISAR; manejo según criterio de dermatología. Definición: eritema en más del 90 % de la SCT." },
        cel: { titulo: "Celulitis / erisipela", fuente: "IDSA 2014, Stevens et al., Clin Infect Dis 2014. Dosis copiadas de MG Assist (adulto) y Pedi Assist (niño); duración de 5 días en niño y en adulto (IDSA 2014). Marco nacional: GPC de celulitis: POR PRECISAR." },
        imp: { titulo: "Impétigo", fuente: "IDSA 2014, Stevens et al., Clin Infect Dis 2014; NICE NG153 (2020). Mupirocina 2 % c/12 h por 5 días (alternativa: ácido fusídico, NICE 2020)." },
        zosrx: { titulo: "Herpes zóster: tratamiento", fuente: "Dworkin et al., Clin Infect Dis 2007 (valaciclovir 1 g c/8 h por 7 días, idealmente en ≤ 72 h); ajuste renal copiado de ORL Assist (ficha técnica de herpes zóster). Alternativa: aciclovir 800 mg 5 veces al día por 7 días. Marco nacional: GPC-SS-217-21 (herpes zóster)." },
        esc: { titulo: "Escabiosis", fuente: "IUSTI/EADV 2016, Salavastru et al., J Eur Acad Dermatol Venereol 2017; CDC 2024. Permetrina 5 %: desde los 2 meses; ivermectina 200 mcg/kg solo con ≥ 15 kg y sin embarazo ni lactancia. CDC 2021 repite la ivermectina a los 14 días (POR PRECISAR). Marco nacional: GPC IMSS-543-12 (escabiosis)." },
        tin: { titulo: "Tiña del cuerpo, inguinal y del pie", fuente: "BAD 2014, Fuller et al., Br J Dermatol 2014 (tiña de la cabeza: sin receta automática); IDSA/AAD (año POR PRECISAR). Clotrimazol 1 % c/12 h o terbinafina 1 % c/24 h. Marco nacional: GPC IMSS-086-08 (tiña)." },
        acne: { titulo: "Acné", fuente: "AAD 2024, Reynolds et al., J Am Acad Dermatol 2024. Isotretinoína: solo referencia, nunca receta automática. Marco nacional: GPC SS-224-09 (acné)." },
        da: { titulo: "Dermatitis atópica", fuente: "AAD 2023, Sidbury y Davis et al., J Am Acad Dermatol 2023. Tacrolimus 0.03 % de 2 a 15 años y 0.1 % desde los 16; emoliente diario (texto libre, no está en el catálogo). Marco nacional: GPC IMSS-706-14 (dermatitis atópica) e IMSS-033-08 (pediatría)." }
      };
      function renderFuentes() {
        document.querySelectorAll(".fuente-derma").forEach((el) => {
          const t = DERMA_TOPICS[el.dataset.topic];
          el.innerHTML = t ? "<strong>Fuente · " + escapeHtml(t.titulo) + ":</strong> " + escapeHtml(t.fuente) : "";
        });
      }

      const flagsOf = (sel) => { const o = {}; document.querySelectorAll(sel).forEach((e) => { o[e.dataset.flag] = e.checked; }); return o; };
      const plain = (h) => String(h).replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&le;/g, "≤").replace(/&ge;/g, "≥");
      const numOf = (id) => { const v = parseFloat($(id).value); return Number.isFinite(v) ? v : NaN; };
      const setTile = (id, text, cls) => { $(id).textContent = text; $(id).className = "tile-val" + (cls === "danger" ? " lvl-danger" : cls === "warn" ? " lvl-warn" : ""); };
      const setBadge = (id, text, cls) => { $(id).textContent = text; $(id).className = "badge" + (cls ? " " + cls : ""); };
      const setRes = (id, cls, html) => { $(id).className = "alert" + (cls ? " " + cls : ""); $(id).innerHTML = html; };
      const r1 = (x) => Math.round(x * 10) / 10;

      // FUNCIÓN RENAL (Adulto CG/CKD-EPI + Pediatría Schwartz)
@@RENAL_JS@@

      // 1. SCORTEN + clasificación SJS/NET (puros + pantalla)
      const ureaDeBun = (bun) => bun * 2.14;
      function scortenMortalidad(p) { return p <= 1 ? "3.2 %" : p === 2 ? "12.1 %" : p === 3 ? "35.3 %" : p === 4 ? "58.3 %" : "> 90 %"; }
      // o = { edad, cancer, fc, desp (% SCT desprendida), nit (valor), unidad ("bun"|"urea"), glu (mg/dL), hco3 (mEq/L) }
      function computeScorten(o) {
        o = o || {};
        const n = (v) => (Number.isFinite(v) ? v : null);
        const edad = n(o.edad), fc = n(o.fc), desp = n(o.desp), nit = n(o.nit), glu = n(o.glu), hco3 = n(o.hco3);
        const crit = {
          "edad ≥ 40": edad !== null && edad >= 40,
          "cáncer o neoplasia": !!o.cancer,
          "FC ≥ 120": fc !== null && fc >= 120,
          "desprendimiento > 10 % SCT": desp !== null && desp > 10,
          "urea elevada (BUN > 28 o urea > 60 mg/dL)": nit !== null && (o.unidad === "urea" ? nit > 60 : nit > 28),
          "glucosa > 252 mg/dL": glu !== null && glu > 252,
          "HCO₃ < 20 mEq/L": hco3 !== null && hco3 < 20
        };
        const faltan = [];
        if (edad === null) faltan.push("edad"); if (fc === null) faltan.push("FC"); if (desp === null) faltan.push("% desprendido");
        if (nit === null) faltan.push("urea/BUN"); if (glu === null) faltan.push("glucosa"); if (hco3 === null) faltan.push("HCO₃");
        const lista = Object.keys(crit).filter((k) => crit[k]);
        return { puntos: lista.length, criterios: lista, faltan, mortalidad: scortenMortalidad(lista.length) };
      }
      // Bastuji-Garin 1993: < 10 % SJS; 10–30 % superposición; > 30 % NET
      function clasificaSjsNet(pct) {
        if (!Number.isFinite(pct) || pct < 0 || pct > 100) return null;
        return pct < 10 ? "SJS" : pct <= 30 ? "SJS/NET (superposición)" : "NET";
      }
      function calcScorten() {
        const r = computeScorten({ edad: numOf("sco-edad"), cancer: $("sco-cancer").checked, fc: numOf("sco-fc"), desp: numOf("sco-desp"), nit: numOf("sco-n"), unidad: $("sco-nunit").value, glu: numOf("sco-glu"), hco3: numOf("sco-hco3") });
        const cl = clasificaSjsNet(numOf("sco-desp"));
        const cls = r.puntos >= 3 ? "danger" : r.puntos === 2 ? "warn" : "ok";
        let msg = "<strong>SCORTEN " + r.puntos + "/7 · mortalidad estimada " + r.mortalidad + "</strong>" + (r.criterios.length ? "<br>Criterios: " + escapeHtml(r.criterios.join("; ")) + "." : "");
        if (cl) msg += "<br><strong>Clasificación por superficie desprendida:</strong> " + cl + ".";
        if (r.puntos >= 2 || (Number.isFinite(numOf("sco-desp")) && numOf("sco-desp") > 10)) msg += "<br><strong>Valorar UCI o unidad de quemados</strong> (más de 10 % de SCT o SCORTEN ≥ 2; decisión del médico).";
        if (r.faltan.length) msg += "<br><em>Faltan datos (cuentan como 0): " + escapeHtml(r.faltan.join(", ")) + ".</em>";
        msg += "<br>Calcular en las primeras 24 h y repetir el día 3.";
        setBadge("sco-badge", r.puntos + "/7", cls); setTile("tile-sco-val", r.puntos + "/7", cls); setRes("sco-res", cls, msg);
        calcSummaries.scorten = "SCORTEN " + r.puntos + "/7 (mortalidad " + r.mortalidad + ")" + (cl ? "; clasificación " + cl : "") + ". " + (r.criterios.length ? "Criterios: " + r.criterios.join("; ") + "." : "") + (r.faltan.length ? " Faltan: " + r.faltan.join(", ") + "." : "");
      }

      // 2. REGISCAR (DRESS)
      // o = { fiebre, ganglios, eos (células/µL), atipicos, ext (> 50 % SCT), rash ("si"|"no"|"desc"), bx ("si"|"no"|"desc"), organos (n), res15, excl3 }
      function computeRegiscar(o) {
        o = o || {};
        let p = 0;
        p += o.fiebre ? 0 : -1;
        p += o.ganglios ? 1 : 0;
        const e = Number(o.eos); p += e >= 1500 ? 2 : e >= 700 ? 1 : 0;
        p += o.atipicos ? 1 : 0;
        p += o.ext ? 1 : 0;
        p += o.rash === "si" ? 1 : o.rash === "no" ? -1 : 0;
        p += o.bx === "no" ? -1 : 0;
        const org = Number(o.organos) || 0; p += org >= 2 ? 2 : org === 1 ? 1 : 0;
        p += o.res15 ? 0 : -1;
        p += o.excl3 ? 1 : 0;
        const cat = p < 2 ? "No es caso" : p <= 3 ? "Caso posible" : p <= 5 ? "Caso probable" : "Caso definitivo";
        return { puntos: p, categoria: cat };
      }
      function calcRegiscar() {
        const r = computeRegiscar({ fiebre: $("reg-fiebre").checked, ganglios: $("reg-gang").checked, eos: numOf("reg-eos"), atipicos: $("reg-atip").checked, ext: $("reg-ext").checked, rash: $("reg-rash").value, bx: $("reg-bx").value, organos: document.querySelectorAll(".reg-org:checked").length, res15: $("reg-res").checked, excl3: $("reg-excl").checked });
        const cls = r.puntos > 5 ? "danger" : r.puntos >= 4 ? "warn" : "ok";
        const msg = "<strong>RegiSCAR " + r.puntos + " puntos: " + r.categoria + ".</strong><br>Rango −4 a 9: &lt; 2 no es caso; 2–3 posible; 4–5 probable; &gt; 5 definitivo. Con DRESS probable o definitivo: suspender el fármaco sospechoso y valoración urgente (dermatología o medicina interna); dosis de esteroide: POR PRECISAR.";
        setBadge("reg-badge", r.puntos + " pts", cls); setTile("tile-reg-val", r.puntos + " pts", cls); setRes("reg-res-out", cls, msg);
        calcSummaries.regiscar = "RegiSCAR (DRESS): " + r.puntos + " puntos, " + r.categoria + ".";
      }

      // 3. % DE SCT (palma y regla de los 9)
      const NUEVES = { cabeza: 9, brazo_der: 9, brazo_izq: 9, tronco_ant: 18, tronco_post: 18, pierna_der: 18, pierna_izq: 18, genitales: 1 };
      function sctPalmas(n) { return Number.isFinite(n) && n >= 0 ? r1(n * 1) : null; }
      function sctNueves(fr) {
        let t = 0;
        Object.keys(NUEVES).forEach((k) => { const f = Number(fr && fr[k]); if (Number.isFinite(f) && f > 0) t += NUEVES[k] * Math.min(100, f) / 100; });
        return r1(t);
      }
      function calcSct() {
        const fr = {}; document.querySelectorAll(".sct-reg").forEach((s) => { fr[s.dataset.reg] = parseFloat(s.value) || 0; });
        const nu = sctNueves(fr), pa = sctPalmas(numOf("sct-palmas"));
        const val = nu > 0 ? nu : pa;
        let msg = "";
        if (pa !== null && pa > 0) msg += "<strong>Por palmas:</strong> " + pa + " % de la SCT (cada palma del paciente con dedos ≈ 1 %).<br>";
        if (nu > 0) msg += "<strong>Regla de los 9 (adulto):</strong> " + nu + " % de la SCT.<br>";
        msg += val ? "Con este dato puedes clasificar SJS/NET (&lt; 10 %, 10–30 %, &gt; 30 %) o calcular el área del PASI/EASI." : "Captura palmas o regiones afectadas.";
        const cls = val && val > 30 ? "danger" : val && val > 10 ? "warn" : "";
        setBadge("sct-badge", val ? val + " %" : "--", cls); setTile("tile-sct-val", val ? val + " %" : "--", cls); setRes("sct-res", cls, msg);
        calcSummaries.sct = val ? "Superficie corporal afectada: " + val + " % (" + (nu > 0 ? "regla de los 9" : "palmas") + ")." : "";
      }

      // 4. PASI
      const PASI_PESO = { h: 0.1, a: 0.2, t: 0.3, l: 0.4 };
      // reg = { h:{e,i,d,a}, a:{...}, t:{...}, l:{...} }; e,i,d 0–4; a 0–6
      function computePasi(reg) {
        let s = 0;
        Object.keys(PASI_PESO).forEach((k) => {
          const r = (reg && reg[k]) || {};
          const q = (v, m) => Math.max(0, Math.min(m, Number(v) || 0));
          s += (q(r.e, 4) + q(r.i, 4) + q(r.d, 4)) * q(r.a, 6) * PASI_PESO[k];
        });
        s = Math.round(s * 10) / 10;
        return { puntos: s, grado: s > 10 ? "moderada a grave (PASI > 10)" : s > 0 ? "leve (PASI ≤ 10)" : "sin actividad" };
      }
      function calcPasi() {
        const reg = {}; Object.keys(PASI_PESO).forEach((k) => { reg[k] = { e: numOf("pasi-" + k + "-e"), i: numOf("pasi-" + k + "-i"), d: numOf("pasi-" + k + "-d"), a: numOf("pasi-" + k + "-a") }; });
        const r = computePasi(reg);
        const cls = r.puntos > 10 ? "danger" : r.puntos > 0 ? "warn" : "ok";
        setBadge("pasi-badge", r.puntos, cls); setTile("tile-pasi-val", String(r.puntos), cls);
        setRes("pasi-res", cls, "<strong>PASI " + r.puntos + " / 72: " + r.grado + ".</strong><br>Regla de los 10: PASI &gt; 10 = enfermedad moderada a grave (candidata a valoración por dermatología). Pesos de adulto: cabeza 0.1, brazos 0.2, tronco 0.3, piernas 0.4.");
        calcSummaries.pasi = "PASI " + r.puntos + "/72 (" + r.grado + ").";
      }

      // 5. SCORAD / oSCORAD
      // a = % de superficie (0–100); items = 6 intensidades (0–3); prur, sueno = EVA 0–10
      function computeScorad(a, items, prur, sueno) {
        const A = Math.max(0, Math.min(100, Number(a) || 0));
        const B = (items || []).slice(0, 6).reduce((s, v) => s + Math.max(0, Math.min(3, Number(v) || 0)), 0);
        const C = Math.max(0, Math.min(10, Number(prur) || 0)) + Math.max(0, Math.min(10, Number(sueno) || 0));
        const score = r1(A / 5 + (7 * B) / 2 + C), oscorad = r1(A / 5 + (7 * B) / 2);
        return { A, B, C, score, oscorad, grado: score < 25 ? "leve" : score <= 50 ? "moderada" : "grave", gradoO: oscorad < 15 ? "leve" : oscorad <= 40 ? "moderada" : "grave" };
      }
      function calcScorad() {
        const items = [1, 2, 3, 4, 5, 6].map((i) => numOf("sd-i" + i));
        const r = computeScorad(numOf("sd-a"), items, numOf("sd-prur"), numOf("sd-sueno"));
        const cls = r.grado === "grave" ? "danger" : r.grado === "moderada" ? "warn" : "ok";
        setBadge("sd-badge", r.score, cls); setTile("tile-sd-val", String(r.score), cls);
        setRes("sd-res", cls, "<strong>SCORAD " + r.score + " / 103: " + r.grado + "</strong> (A/5 + 7B/2 + C = " + r1(r.A / 5) + " + " + r1(7 * r.B / 2) + " + " + r.C + ").<br>oSCORAD (sin síntomas subjetivos) " + r.oscorad + ": " + r.gradoO + ". Cortes: SCORAD &lt; 25 leve, 25–50 moderada, &gt; 50 grave; oSCORAD &lt; 15, 15–40, &gt; 40.");
        calcSummaries.scorad = "SCORAD " + r.score + "/103 (" + r.grado + "); oSCORAD " + r.oscorad + " (" + r.gradoO + ").";
      }

      // 6. EASI
      const EASI_PESO = { adulto: { h: 0.1, u: 0.2, t: 0.3, l: 0.4 }, nino: { h: 0.2, u: 0.2, t: 0.3, l: 0.3 } };
      // reg = { h:{s:[4 signos 0–3], a:0–6}, u, t, l }; grupo "adulto" (≥ 8 años) o "nino" (0–7 años)
      function computeEasi(reg, grupo) {
        const w = EASI_PESO[grupo === "nino" ? "nino" : "adulto"];
        let s = 0;
        Object.keys(w).forEach((k) => {
          const r = (reg && reg[k]) || {};
          const sig = (r.s || []).slice(0, 4).reduce((t, v) => t + Math.max(0, Math.min(3, Number(v) || 0)), 0);
          s += sig * Math.max(0, Math.min(6, Number(r.a) || 0)) * w[k];
        });
        s = r1(s);
        const banda = s === 0 ? "sin enfermedad" : s <= 1 ? "casi limpia" : s <= 7 ? "leve" : s <= 21 ? "moderada" : s <= 50 ? "grave" : "muy grave";
        return { puntos: s, banda };
      }
      function calcEasi() {
        const reg = {}; ["h", "u", "t", "l"].forEach((k) => { reg[k] = { s: [1, 2, 3, 4].map((i) => numOf("easi-" + k + "-s" + i)), a: numOf("easi-" + k + "-a") }; });
        const r = computeEasi(reg, $("easi-grupo").value);
        const cls = r.puntos > 21 ? "danger" : r.puntos > 7 ? "warn" : "ok";
        setBadge("easi-badge", r.puntos, cls); setTile("tile-easi-val", String(r.puntos), cls);
        setRes("easi-res", cls, "<strong>EASI " + r.puntos + " / 72: " + r.banda + ".</strong><br>Bandas: 0.1–1 casi limpia, 1.1–7 leve, 7.1–21 moderada, 21.1–50 grave, &gt; 50 muy grave.");
        calcSummaries.easi = "EASI " + r.puntos + "/72 (" + r.banda + ", pesos de " + ($("easi-grupo").value === "nino" ? "niño 0–7 años" : "adulto ≥ 8 años") + ").";
      }

      // 7. ABCDE + patito feo (lista de cotejo; NO diagnostica)
      function computeAbcde(f) {
        f = f || {};
        const n = ["a", "b", "c", "d", "e"].filter((k) => f[k]).length;
        const feo = !!f.feo;
        const refer = !!f.e || feo || n >= 1;
        return { n, feo, refer, nivel: f.e || feo || n >= 2 ? "danger" : n === 1 ? "warn" : "ok" };
      }
      function calcAbcde() {
        const f = flagsOf(".abc-in"), r = computeAbcde(f);
        const msg = r.refer
          ? "<strong>" + r.n + " criterio(s) de ABCDE" + (r.feo ? " y signo del patito feo" : "") + ":</strong> referir a dermatología o dermatoscopia. <strong>Esta lista no diagnostica melanoma.</strong>"
          : "<strong>Sin criterios ABCDE ni patito feo.</strong> Vigilar y explicar signos de cambio (evolución). No descarta malignidad.";
        setBadge("abc-badge", r.n + "/5", r.nivel); setTile("tile-abc-val", r.n + "/5", r.nivel); setRes("abc-res", r.nivel, msg);
        calcSummaries.abcde = "Lesión pigmentada: " + r.n + "/5 criterios ABCDE" + (r.feo ? " y patito feo" : "") + (r.refer ? "; se refiere a dermatología/dermatoscopia." : "; sin criterios.");
      }

      // 8. CORTICOIDE TÓPICO por zona + FTU (puros + pantalla)
      // Potencia: 1 baja, 2 media (POR PRECISAR: sin fármaco puro en el catálogo), 3 alta, 4 muy alta
      const CT_POT_NOMBRE = { 1: "baja", 2: "media", 3: "alta", 4: "muy alta" };
      const CT_FARMACO = { 1: "hidrocortisona_topica", 3: "betametasona_topica", 4: "clobetasol" };
      const CT_POT_DE = { hidrocortisona_topica: 1, betametasona_topica: 3, mometasona_topica: 3, clobetasol: 4 };
      // Zona: cara_pliegues (cara, párpados, pliegues, genitales, área del pañal) | tronco_ext | palmas_plantas | cuero
      function ctMaxPot(zona, edad) {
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
      }
      // FTU por región (1 FTU = 0.5 g): adulto (Long y Finlay 1991) y pediátrico por edad (BNF 2025 / Long 1998)
      const FTU_ADULTO = { cabeza_cuello: 2.5, brazo: 4, pierna: 8, tronco_ant: 7, tronco_post: 7 };
      const FTU_PED = [
        { hasta: 1, t: { cabeza_cuello: 1, brazo: 1, pierna: 1.5, tronco_ant: 1, tronco_post: 1.5 } }, // 3–12 meses (fila de 3–6 meses)
        { hasta: 3, t: { cabeza_cuello: 1.5, brazo: 1.5, pierna: 2, tronco_ant: 2, tronco_post: 3 } },
        { hasta: 6, t: { cabeza_cuello: 1.5, brazo: 2, pierna: 3, tronco_ant: 3, tronco_post: 3.5 } },
        { hasta: 11, t: { cabeza_cuello: 2, brazo: 2.5, pierna: 4.5, tronco_ant: 3.5, tronco_post: 5 } }
      ];
      // regs = lista de regiones (se repiten: dos brazos = ["brazo","brazo"]); null si < 3 meses
      function ftuTotal(edad, regs) {
        const ed = Number.isFinite(edad) ? edad : 30;
        if (ed < 0.25) return null;
        let tabla = FTU_ADULTO;
        if (ed < 11) tabla = FTU_PED.find((b) => ed < b.hasta).t;
        return (regs || []).reduce((s, k) => s + (tabla[k] || 0), 0);
      }
      const ftuGramos = (ftu) => (Number.isFinite(ftu) ? r1(ftu * 0.5) : null);
      // 11–12 años: la tabla pediátrica llega a 10 años; se usa la de adulto como aproximación (POR PRECISAR)
      const ftuNota = (edad) => (Number.isFinite(edad) && edad >= 11 && edad < 13 ? "11–12 años: FTU con la tabla de adulto como aproximación (tabla pediátrica para esta edad: POR PRECISAR)." : "");
      // Clobetasol: máx. 50 g/semana y 14 días continuos
      function ctSemanaG(gAplic, aplicDia) { return r1((Number(gAplic) || 0) * (Number(aplicDia) || 0) * 7); }
      function ctClobetasolOk(gAplic, aplicDia, dias) {
        const sem = ctSemanaG(gAplic, aplicDia);
        return { ok: sem <= 50 && Number(dias) <= 14, semanaG: sem, motivo: sem > 50 ? "excede 50 g/semana" : Number(dias) > 14 ? "excede 2 semanas continuas" : "" };
      }
      function ctRegs() {
        const out = []; document.querySelectorAll(".ct-reg:checked").forEach((e) => out.push(e.dataset.reg)); return out;
      }
      function calcCtop() {
        const edad = numOf("ct-edad"), zona = $("ct-zona").value, sev = $("ct-sev").value, regs = ctRegs();
        const dec = ctDecide(zona, sev, edad), ft = ftuTotal(edad, regs), g = ftuGramos(ft);
        const farm = CT_FARMACO[dec.pot];
        let msg = "<strong>Potencia sugerida: " + CT_POT_NOMBRE[dec.pot] + " (" + escapeHtml(DERMA_DRUGS[farm].gen) + ").</strong> Máxima permitida en esta zona y edad: " + CT_POT_NOMBRE[dec.max] + ".";
        if (zona === "cara_pliegues") msg += "<br>Cara, párpados, pliegues, genitales y pañal: solo baja potencia (media ≤ 2 semanas: POR PRECISAR).";
        if (Number.isFinite(edad) && edad < 12) msg += "<br>Menor de 12 años: sin muy alta potencia.";
        dec.notas.forEach((x) => { msg += "<br>" + x; });
        if (ftuNota(edad)) msg += "<br>" + ftuNota(edad);
        if (ft === null) msg += "<br><strong>Menor de 3 meses:</strong> sin cálculo de FTU (POR PRECISAR); valoración por pediatría o dermatología.";
        else if (regs.length) {
          const aplic = dec.pot === 1 ? 2 : 1;
          msg += "<br><strong>" + ft + " FTU = " + g + " g por aplicación</strong> (1 FTU = 0.5 g).";
          msg += "<br>" + ctSemanaG(g, aplic) + " g por semana con " + aplic + " aplicación(es) al día.";
          if (dec.pot === 4) msg += ctClobetasolOk(g, aplic, 7).semanaG > 50 ? "<br><strong>Clobetasol: excede 50 g/semana; reduce la superficie.</strong>" : "<br>Clobetasol: máx. 50 g/semana y 2 semanas continuas.";
        } else msg += "<br>Marca las regiones afectadas para calcular las unidades de punta de dedo (FTU).";
        const cls = ft === null ? "warn" : "ok";
        setBadge("ct-badge", g ? g + " g" : CT_POT_NOMBRE[dec.pot], cls); setTile("tile-ct-val", g ? g + " g" : "--", "");
        setRes("ct-res", cls, msg);
        calcSummaries.ctop = "Corticoide tópico: potencia " + CT_POT_NOMBRE[dec.pot] + " (" + DERMA_DRUGS[farm].gen + "); zona " + $("ct-zona").selectedOptions[0].textContent + (g ? "; " + ft + " FTU = " + g + " g por aplicación" : "") + ".";
      }

      // 9. FUNCIÓN RENAL: ver arriba. Aviso de ajuste para valaciclovir y antibióticos
@@RENAL_PANEL_JS@@

      // U1. SJS/NET (urgencia)
      function computeSjsUrg(f) {
        f = f || {};
        const pct = Number.isFinite(f.pct) ? f.pct : null, sco = Number.isFinite(f.scorten) ? f.scorten : null;
        const uci = (pct !== null && pct > 10) || (sco !== null && sco >= 2);
        const hay = !!(f.mucosas || f.nikolsky || f.farmaco || f.ampollas);
        if (uci) return { nivel: "danger", etiqueta: "UCI / quemados", msg: "<strong>Más de 10 % de SCT desprendida o SCORTEN ≥ 2:</strong> suspender el fármaco sospechoso, traslado a UCI o unidad de quemados (decisión del médico), cuidados de soporte y valoración urgente por dermatología. Sin dosis de inmunomoduladores en esta versión (POR PRECISAR)." };
        if (hay) return { nivel: "warn", etiqueta: "Vigilar", msg: "<strong>Datos compatibles con SJS/NET incipiente:</strong> suspender el fármaco sospechoso, medir el % de SCT desprendida, calcular SCORTEN y repetir a las 24 h; valoración urgente por dermatología." };
        return { nivel: "ok", etiqueta: "Sin datos", msg: "Sin datos de SJS/NET. Si aparece dolor cutáneo, ampollas, erosiones de mucosas o signo de Nikolsky, reevalúa." };
      }
      function calcSjs() {
        const f = flagsOf(".sjs-in"); f.pct = numOf("sjs-pct"); f.scorten = numOf("sjs-sco");
        const r = computeSjsUrg(f);
        setBadge("sjs-badge", r.etiqueta, r.nivel); setTile("tile-sjs-val", r.etiqueta, r.nivel); setRes("sjs-res", r.nivel, r.msg);
        calcSummaries.sjs = "SJS/NET: " + r.etiqueta + ". " + plain(r.msg);
        updateUrgDot();
      }

      // U2. DRESS (urgencia)
      function computeDress(f) {
        f = f || {};
        const organo = !!(f.higado || f.rinon || f.pulmon || f.corazon);
        const sospecha = !!(f.exantema && (f.eos || f.fiebre || f.ganglios));
        if (organo && sospecha) return { nivel: "danger", etiqueta: "Órgano afectado", msg: "<strong>Sospecha de DRESS con órgano afectado:</strong> suspender el fármaco sospechoso, laboratorio (transaminasas, creatinina, eosinófilos), calcular RegiSCAR y valoración hospitalaria por dermatología o medicina interna. Dosis de esteroide sistémico: POR PRECISAR." };
        if (sospecha) return { nivel: "warn", etiqueta: "Sospecha", msg: "<strong>Exantema con eosinofilia, fiebre o adenopatías:</strong> suspender el fármaco sospechoso, laboratorio (transaminasas, creatinina, eosinófilos) y calcular RegiSCAR. El DRESS puede aparecer 2–8 semanas tras iniciar el fármaco." };
        return { nivel: "ok", etiqueta: "Sin datos", msg: "Sin datos suficientes de DRESS. Reevalúa si hay exantema con fiebre y eosinofilia." };
      }
      function calcDress() {
        const r = computeDress(flagsOf(".dress-in"));
        setBadge("dress-badge", r.etiqueta, r.nivel); setTile("tile-dress-val", r.etiqueta, r.nivel); setRes("dress-res", r.nivel, r.msg);
        calcSummaries.dress = "DRESS: " + r.etiqueta + ". " + plain(r.msg);
        updateUrgDot();
      }

      // U3. URTICARIA / ANGIOEDEMA / ANAFILAXIA (puros + pantalla)
      // Adrenalina IM (WAO 2020): 0.01 mg/kg de 1 mg/mL; máx. 0.3 mg en < 12 años y 0.5 mg en ≥ 12 años o adultos. Sin edad: < 30 kg = tope 0.3 mg.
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
      }
      function computeUrt(f) {
        f = f || {};
        const piel = !!(f.ronchas || f.angio);
        const sistemico = !!(f.resp || f.hipot || f.gi);
        if ((piel && sistemico) || ((f.resp || f.hipot) && f.alergeno)) return { nivel: "danger", etiqueta: "ANAFILAXIA", tipo: "anafilaxia" };
        // Bradicinina solo con angioedema sin ronchas (con o sin IECA); con ronchas es histamínica aunque tome IECA
        if (f.angio && !f.ronchas) return { nivel: "danger", etiqueta: "Bradicinina", tipo: "bradicinina" };
        if (f.ronchas || f.angio) return { nivel: "warn", etiqueta: "Urticaria", tipo: "urticaria" };
        return { nivel: "ok", etiqueta: "Sin datos", tipo: "nada" };
      }
      function calcUrt() {
        const f = flagsOf(".urt-in"), r = computeUrt(f), peso = numOf("urt-peso"), edad = numOf("urt-edad"), e = epinefrinaDosis(peso, edad);
        let msg = "";
        if (r.tipo === "anafilaxia") {
          msg = "<strong>Anafilaxia: adrenalina IM ya.</strong> Adrenalina 1 mg/mL (1:1,000) <strong>" + (e.ped ? e.mg + " mg (" + e.ml + " mL)" : e.minMg + "–" + e.mg + " mg (0.3–0.5 mL)") + "</strong> IM en la cara anterolateral del muslo; repetir cada 5–15 min si no mejora (0.01 mg/kg; máx. " + e.tope + " mg: 0.3 mg en &lt; 12 años y 0.5 mg en ≥ 12 años o adultos, WAO 2020; sin edad, &lt; 30 kg = tope 0.3 mg). " + URT_ADR_NOTA + " Nunca retrases la adrenalina por antihistamínicos o esteroides. Supino con piernas elevadas, oxígeno y vía venosa; si hay estridor, prepara la vía aérea.";
          if (f.bb) msg += "<br><strong>Paciente con betabloqueador:</strong> si la hipotensión es refractaria, glucagón " + glucagonDosis(peso, edad).txt + " (WAO 2020).";
          msg += "<br>Observación y tiempo de vigilancia tras la mejoría: POR PRECISAR.";
        } else if (r.tipo === "bradicinina") msg = "<strong>Angioedema sin ronchas (con o sin IECA):</strong> posible angioedema por bradicinina. El antihistamínico y el esteroide no sirven. Suspender el IECA, vigilar la vía aérea y referir a valoración urgente.";
        else if (r.tipo === "urticaria") msg = "<strong>Urticaria aguda sin datos sistémicos:</strong> antihistamínico H1 de 2.ª generación a dosis estándar (sin esteroide automático). Revisa signos de alarma de anafilaxia." + (f.ieca ? "<br>Con ronchas, el IECA no cambia la clasificación (histamínica); si queda angioedema sin ronchas, reevalúa como bradicinina." : "");
        else msg = "Marca los datos clínicos para clasificar.";
        setBadge("urt-badge", r.etiqueta, r.nivel); setTile("tile-urt-val", r.etiqueta, r.nivel); setRes("urt-res", r.nivel, msg);
        calcSummaries.urt = "Urticaria/angioedema/anafilaxia: " + r.etiqueta + ". " + plain(msg);
        updateUrgDot();
      }

      // U4. INFECCIÓN GRAVE DE PIEL (fascitis necrosante)
      function computeFasc(f) {
        f = f || {};
        const n = ["dolor", "crepitacion", "bulas", "toxicidad", "progresion"].filter((k) => f[k]).length;
        if (n >= 1) return { nivel: "danger", etiqueta: "Cirugía urgente", n, msg: "<strong>Bandera roja de fascitis necrosante (" + n + "):</strong> valoración quirúrgica urgente, antibiótico IV de amplio espectro y reanimación. No esperes estudios. La ausencia de LRINEC alto no la descarta." };
        return { nivel: "ok", etiqueta: "Sin banderas", n, msg: "Sin banderas rojas de fascitis. Si hay celulitis o erisipela, usa el protocolo de Recetas y reevalúa en 24–48 h." };
      }
      function calcFasc() {
        const r = computeFasc(flagsOf(".fasc-in"));
        setBadge("fasc-badge", r.etiqueta, r.nivel); setTile("tile-fasc-val", r.etiqueta, r.nivel); setRes("fasc-res", r.nivel, r.msg);
        calcSummaries.fasc = "Infección de piel: " + r.etiqueta + ". " + plain(r.msg);
        updateUrgDot();
      }

      // U5. ZÓSTER DE RIESGO
      function computeZos(f) {
        f = f || {};
        if (f.diseminado || f.inmuno) return { nivel: "danger", etiqueta: "Hospitalizar", msg: "<strong>Zóster diseminado o en inmunocomprometido:</strong> hospitalizar; aciclovir IV (dosis POR PRECISAR, sin receta automática) y valoración por infectología o dermatología." };
        if (f.oftalmico) return { nivel: "danger", etiqueta: "Oftalmología hoy", msg: "<strong>Zóster oftálmico (signo de Hutchinson: lesiones en la punta o el lado de la nariz):</strong> oftalmología el mismo día y antiviral sistémico." };
        return { nivel: "ok", etiqueta: "Sin riesgo", msg: "Sin datos de zóster de riesgo. Usa el protocolo de Recetas (valaciclovir, idealmente en ≤ 72 h)." };
      }
      function calcZos() {
        const r = computeZos(flagsOf(".zos-in"));
        setBadge("zos-badge", r.etiqueta, r.nivel); setTile("tile-zos-val", r.etiqueta, r.nivel); setRes("zos-res", r.nivel, r.msg);
        calcSummaries.zos = "Zóster: " + r.etiqueta + ". " + plain(r.msg);
        updateUrgDot();
      }

      // U6. ERITRODERMIA
      function computeErit(pct) {
        if (!Number.isFinite(pct)) return { nivel: "", etiqueta: "--", msg: "" };
        if (pct >= 90) return { nivel: "danger", etiqueta: "Hospitalizar", msg: "<strong>Eritrodermia (≥ 90 % de la SCT):</strong> hospitalizar; líquidos, control de temperatura y búsqueda de la causa (fármacos, psoriasis, dermatitis, linfoma cutáneo). Dosis y esquema: POR PRECISAR." };
        return { nivel: "warn", etiqueta: "No eritrodermia", msg: "Menos de 90 % de SCT: no cumple definición de eritrodermia. Reevalúa si progresa." };
      }
      function calcErit() {
        const r = computeErit(numOf("erit-pct"));
        setBadge("erit-badge", r.etiqueta, r.nivel); setTile("tile-erit-val", r.etiqueta, r.nivel); setRes("erit-res", r.nivel, r.msg);
        calcSummaries.erit = r.msg ? "Eritrodermia: " + r.etiqueta + ". " + plain(r.msg) : "";
        updateUrgDot();
      }

      function updateUrgDot() {
        const hasRed = document.querySelectorAll("#urg-subnav .tile-val.lvl-danger").length > 0;
        $("urg-nav-dot").classList.toggle("hidden", !hasRed);
      }

      // Bindings de las calculadoras
      ["ren-edad", "ren-peso", "ren-talla", "ren-cr", "ren-sexo"].forEach((id) => { $(id).addEventListener("input", calcRenal); $(id).addEventListener("change", calcRenal); });
      const bindAll = (sel, fn) => document.querySelectorAll(sel).forEach((e) => { e.addEventListener("input", fn); e.addEventListener("change", fn); });
      bindAll(".sco-in", calcScorten); bindAll(".reg-in", calcRegiscar); bindAll(".sct-in", calcSct); bindAll(".pasi-in", calcPasi);
      bindAll(".sd-in", calcScorad); bindAll(".easi-in", calcEasi); bindAll(".abc-in", calcAbcde); bindAll(".ct-in", calcCtop);
      bindAll(".sjs-in", calcSjs); bindAll(".dress-in", calcDress); bindAll(".urt-in", calcUrt); bindAll(".fasc-in", calcFasc); bindAll(".zos-in", calcZos); bindAll(".erit-in", calcErit);

      // Botones "Copiar a Nota" y cruces
      const noteMap = {
        "btn-ren-note": "renal", "btn-sco-note": "scorten", "btn-reg-note": "regiscar", "btn-sct-note": "sct", "btn-pasi-note": "pasi",
        "btn-sd-note": "scorad", "btn-easi-note": "easi", "btn-abc-note": "abcde", "btn-ct-note": "ctop",
        "btn-sjs-note": "sjs", "btn-dress-note": "dress", "btn-urt-note": "urt", "btn-fasc-note": "fasc", "btn-zos-note": "zos", "btn-erit-note": "erit"
      };
      Object.entries(noteMap).forEach(([btnId, key]) => {
        $(btnId).addEventListener("click", () => {
          if (!calcSummaries[key]) { showToast("Captura primero los datos."); return; }
          appendToNota(calcSummaries[key]);
        });
      });
      $("btn-calc-all-note").addEventListener("click", () => {
        const act = document.querySelector("#tab-calc .calc-panel.active");
        const key = act ? act.id.replace("calc-", "") : "";
        const k = { sd: "scorad", abc: "abcde", ct: "ctop" }[key] || key;
        if (calcSummaries[k]) appendToNota(calcSummaries[k]);
        else showToast("Captura datos en la calculadora abierta.");
      });
      $("btn-urg-note").addEventListener("click", () => {
        const act = document.querySelector("#tab-urg .calc-panel.active");
        const key = act ? act.id.replace("calc-", "") : "";
        if (calcSummaries[key]) appendToNota(calcSummaries[key]);
        else showToast("Captura datos en la guía abierta.");
      });
      $("btn-sct-to-sco").addEventListener("click", () => {
        const fr = {}; document.querySelectorAll(".sct-reg").forEach((s) => { fr[s.dataset.reg] = parseFloat(s.value) || 0; });
        const nu = sctNueves(fr), pa = sctPalmas(numOf("sct-palmas")), v = nu > 0 ? nu : pa;
        if (!v) { showToast("Captura primero la superficie."); return; }
        $("sco-desp").value = v; calcScorten(); switchTab("tab-calc"); switchCalcPanel("scorten");
        showToast("% de SCT enviado al SCORTEN.");
      });
      $("btn-ct-rx").addEventListener("click", () => {
        if (Number.isFinite(numOf("ct-edad")) && !Number.isFinite(numOf("rx-edad"))) $("rx-edad").value = numOf("ct-edad");
        selectProtocol("ctop"); switchTab("tab-rx");
      });
      $("btn-rx-ct-open").addEventListener("click", () => { switchTab("tab-calc"); switchCalcPanel("ctop"); });
      $("btn-sjs-from-sco").addEventListener("click", () => {
        const r = computeScorten({ edad: numOf("sco-edad"), cancer: $("sco-cancer").checked, fc: numOf("sco-fc"), desp: numOf("sco-desp"), nit: numOf("sco-n"), unidad: $("sco-nunit").value, glu: numOf("sco-glu"), hco3: numOf("sco-hco3") });
        $("sjs-sco").value = String(r.puntos); if (Number.isFinite(numOf("sco-desp"))) $("sjs-pct").value = numOf("sco-desp");
        calcSjs(); showToast("SCORTEN y % de SCT traídos.");
      });
      $("btn-dress-reg").addEventListener("click", () => { switchTab("tab-calc"); switchCalcPanel("regiscar"); });
      $("btn-urt-rx").addEventListener("click", () => { selectProtocol("urt"); switchTab("tab-rx"); });
      $("btn-fasc-rx").addEventListener("click", () => { selectProtocol("cel"); switchTab("tab-rx"); });
      $("btn-zos-rx").addEventListener("click", () => { selectProtocol("zos"); switchTab("tab-rx"); });
      $("btn-ren-apply").addEventListener("click", () => {
        if (!renalState.valid) { showToast("Captura datos válidos de Función Renal."); return; }
        $("rx-edad").value = Math.round(renalState.age);
        if (renalState.weight) $("rx-peso").value = renalState.weight;
        $("rx-tfg").value = Math.round(renalState.crcl);
        renderProtocol(); switchTab("tab-rx");
        showToast("Datos renales aplicados a Recetas.");
      });

