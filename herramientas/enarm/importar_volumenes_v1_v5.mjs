#!/usr/bin/env node
/**
 * Importa y normaliza los Volúmenes 1–5 del Banco Maestro ENARM al esquema enarm-schema v1.1.
 * Conserva intactos los 6 bancos base existentes en apps/enarm/data/.
 * Uso: node herramientas/enarm/importar_volumenes_v1_v5.mjs
 */
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..", "..");
const DATA_DIR = path.join(ROOT, "apps", "enarm", "data");
const require = createRequire(import.meta.url);
const S = require(path.join(ROOT, "apps", "enarm", "enarm-schema-1.1.js"));

const ATT_DIR = "C:\\Users\\52445\\.t3\\userdata\\attachments";
const ATT_MANIFEST = path.join(
  ATT_DIR,
  "6af07481-209e-497f-aa89-70e1a78d6f4b-0b599e98-ba47-4e07-8c7f-6e4518cff6e7-json.json"
);

const AUTOR = "Dr. Edgar Leonardo Garduño Martínez";

const VOL_META = {
  V1: {
    archivo: "vol1-enarm.json",
    modulo: "voluno",
    titulo: "Volumen 1 — Troncal General y Urgencias ENARM",
  },
  V2: {
    archivo: "vol2-enarm.json",
    modulo: "voldos",
    titulo: "Volumen 2 — Subespecialidades, Salud Pública y Transversales",
  },
  V3: {
    archivo: "vol3-enarm.json",
    modulo: "voltres",
    titulo: "Volumen 3 — Alta Complejidad, Críticos y Cirugía",
  },
  V4: {
    archivo: "vol4-enarm.json",
    modulo: "volcuatro",
    titulo: "Volumen 4 — Especialidades Avanzadas y Normativa MX",
  },
  V5: {
    archivo: "vol5-enarm.json",
    modulo: "volcinco",
    titulo: "Volumen 5 — Integración Clínica y Urgencias ENARM",
  },
};

const DIFF_MAP = { baja: "facil", media: "media", alta: "dificil" };

const VALID_LINKS = new Set([
  "/apps/mi/", "/apps/gyo/", "/apps/pedi/", "/apps/cx/", "/apps/tyo/",
  "/apps/urg/", "/apps/mg/", "/apps/anest/", "/apps/psiq/", "/apps/geri/",
  "/apps/uci/", "/apps/orl/", "/apps/oftalmo/", "/apps/radio/", "/apps/derma/",
]);

const LINK_MAP = {
  "/apps/peds/": "/apps/pedi/",
  "/apps/cirugia/": "/apps/cx/",
  "/apps/cardio/": "/apps/mi/",
  "/apps/infecto/": "/apps/mi/",
  "/apps/nefro/": "/apps/mi/",
  "/apps/endocrino/": "/apps/mi/",
  "/apps/hemato/": "/apps/mi/",
  "/apps/reuma/": "/apps/mi/",
  "/apps/neumo/": "/apps/mi/",
  "/apps/gastro/": "/apps/mi/",
  "/apps/neuro/": "/apps/mi/",
  "/apps/receta/": "/apps/mg/",
  "/apps/enarm/": "",
};

function cleanText(str) {
  return String(str == null ? "" : str)
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .trim();
}

function normLink(enlace) {
  const raw = cleanText(enlace);
  if (!raw) return "";
  if (VALID_LINKS.has(raw)) return raw;
  if (raw in LINK_MAP) return LINK_MAP[raw];
  throw new Error(`enlace_assist no reconocido: ${raw}`);
}

function mapEnfoque(r) {
  if (r.enfoque !== "estudio") return r.enfoque;
  const txt = `${r.pregunta || ""} ${r.enfoque_detalle || ""}`;
  return /est[aá]ndar de oro|gold standard|confirmator|biopsia|m[aá]s preciso|mayor sensibilidad|definitiv/i.test(txt)
    ? "estandar_oro"
    : "estudio_inicial";
}

function deriveEtiquetas(c, enlace, bloqueTitulo) {
  const out = [];
  const ctx = `${c.subtema || ""} ${bloqueTitulo || ""}`;
  const isUrg =
    /^\/apps\/(urg|uci)\/$/.test(enlace) ||
    /urgencia|choque|shock|atls|trauma|c[oó]digo|intoxicaci[oó]n|toxicolog|paro|estatus|crisis|taponamiento|neumot[oó]rax|anafilax|hemorragia|sepsis|cad\b|dka\b|tormenta|apoplej|abdomen agudo|isquemia|disecci[oó]n|ec?lampsia/i.test(ctx);
  if (isUrg) out.push("urgencias");
  const nom = (c.nom_ref || "").trim();
  const hasSpecificNom =
    (nom && !/^NOM-004-SSA3-2012$/i.test(nom)) ||
    /nom-004|expediente cl[ií]nico/i.test(ctx);
  if (hasSpecificNom) out.push("gpc_nom");
  const isSp = /epidemiolog|bioestad[ií]stica|salud p[uú]blica|bio[eé]tica|normativa|nom-|vacunaci[oó]n|tamiz/i.test(ctx);
  if (isSp) out.push("salud_publica");
  return out;
}

function mapSrsMazo(s) {
  const m = String(s.mazo || "").toLowerCase().trim();
  if (m === "noms mx") return "noms";
  if (m === "vacunación censia") return "vacunacion";
  if (m === "candados embarazo/pedi") return "candados";
  if (m === "umbrales y escalas") return "umbrales";
  if (m === "tríadas clásicas") return "triadas";
  if (m === "inglés médico" || /english/.test(m)) return "ingles";
  const txt = `${s.frente || ""} ${s.reverso || ""} ${s.ref || ""}`.toLowerCase();
  if (/vacun|censia|\bsrp\b|\bbcg\b|hexavalente|pentavalente|tdpa|rotavirus|neumoc[oó]c|vph|palivizumab|nirsevimab/.test(txt)) return "vacunacion";
  if (/\bnom-\d{3}|\brpbi\b|expediente cl[ií]nico|certificado de defunci[oó]n|notificaci[oó]n inmediata|consentimiento informado|bio[eé]tica/.test(txt)) return "noms";
  if (/candado|contraindicad|embaraz|gestant|terat[oó]g|nunca dar|evitar|prohibid|veto|no iniciar|no dar|seguridad|ant[ií]doto|intoxicaci[oó]n/.test(txt)) return "candados";
  if (/tr[ií]ada|pentada|signo de |manchas de |patognom[oó]nic|s[ií]ndrome de |ep[oó]nimo|cl[aá]sic[ao]s?:|hallazgo/.test(txt)) return "triadas";
  return "umbrales";
}

// Rastreador estricto de las 5 armonizaciones clínicas
const clinApplied = new Set();

function applyCaseHarmonization(c) {
  // 1. CAD / EHH potasio >= 3.5 mEq/L (Filas 36 y 37)
  if (c.id === "enarm_mi_t03_c02") {
    const r1 = c.reactivos.find((r) => r.id.endsWith("_r1"));
    const r2 = c.reactivos.find((r) => r.id.endsWith("_r2"));
    r1.descarte_distractores[1] =
      "La insulina nunca precede a la hidratación y en esta paciente está además temporalmente bloqueada por el potasio < 3.5 mEq/L.";
    r2.opciones[2] =
      "Posponer el inicio de la insulina IV y reponer primero potasio IV (20-40 mEq/h) hasta alcanzar K+ ≥ 3.5 mEq/L.";
    r2.explicacion =
      "Candado crítico de seguridad en CAD: si el potasio sérico es < 3.5 mEq/L, está estrictamente contraindicado iniciar insulina porque promueve entrada intracelular de K+ y puede causar arritmias ventriculares fatales o parálisis respiratoria. Se repone K+ primero hasta ≥ 3.5 mEq/L (consenso ADA/EASD/JBDS 2024; ADA 2009 usaba 3.3 mEq/L).";
    clinApplied.add("cad_enarm_mi_t03_c02");
  }
  if (c.id === "enarm_v4_18_c02") {
    const r1 = c.reactivos.find((r) => r.id.endsWith("_r01"));
    r1.opciones[3] =
      "HOLD insulin temporarily and begin intravenous potassium replacement first until serum potassium is ≥ 3.5 mEq/L, then start a continuous low-dose regular insulin infusion (0.05-0.1 U/kg/h) WITHOUT an IV insulin bolus";
    r1.explicacion =
      "In DKA with hypokalemia (K+ < 3.5 mEq/L), starting insulin before replenishing potassium drives potassium intracellularly and precipitates fatal ventricular arrhythmias. Potassium must be replaced first to ≥ 3.5 mEq/L (ADA/EASD/JBDS 2024 consensus; ADA 2009 previously used 3.3 mEq/L); furthermore, in pediatric DKA an IV insulin BOLUS is strictly avoided (and sodium bicarbonate is avoided) because both increase the risk of cerebral edema.";
    clinApplied.add("cad_enarm_v4_18_c02");
  }
  if (c.id === "enarm_v5_05_c01") {
    const r2 = c.reactivos.find((r) => r.id.endsWith("_r02"));
    r2.explicacion =
      "En el EHH la prioridad #1 absoluta es la expansión de volumen con cristaloides isotónicos (salina 0.9% inicialmente para restaurar volemia/TA; una vez estable hemodinámicamente, como el sodio corregido es alto, se cambia a salina al 0.45% para reponer el enorme déficit de agua libre vigilando no bajar la osmolaridad demasiado rápido). La insulina IV se inicia tras comenzar líquidos y verificar K+ ≥ 3.5 mEq/L (consenso ADA/EASD/JBDS 2024; ADA 2009 usaba 3.3 mEq/L).";
    clinApplied.add("cad_enarm_v5_05_c01");
  }

  // 2. Preeclampsia AAS 150 mg/día por la noche, semana 12 a 36 (Filas 46 y 47)
  if (c.id === "enarm_gyo_t13_c02") {
    const r4 = c.reactivos.find((r) => r.id.endsWith("_r4"));
    r4.opciones[1] =
      "Interrupción del embarazo (único tratamiento curativo de la preeclampsia/HELLP; en >=34 SDG con criterios de severidad o HELLP a cualquier edad gestacional tras estabilización materna); para un futuro embarazo indicar prevención con Ácido Acetilsalicílico 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36.";
    r4.explicacion =
      "La resolución del embarazo es el único tratamiento definitivo de la preeclampsia con criterios de severidad >=34 SDG y del Síndrome de HELLP (en <34 SDG con HELLP se interrumpe tras estabilizar; solo en preeclampsia severa estable <34 SDG sin HELLP/edema pulmonar/coagulopatía/sufrimiento fetal se valora diferir 48 h para maduración pulmonar). En embarazos futuros de alto riesgo, el AAS 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 reduce preeclampsia pretérmino en >60 % (GPC-IMSS-028-22 / ASPRE).";
    clinApplied.add("aas_enarm_gyo_t13_c02");
  }
  if (c.id === "enarm_v5_10_c05") {
    const r4 = c.reactivos.find((r) => r.id.endsWith("_r04"));
    r4.opciones[3] =
      "Ácido acetilsalicílico (aspirina) 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 (GPC-IMSS-028-22 / estudio ASPRE; más suplementación con calcio 1-1.5 g/día en mujeres con baja ingesta dietética)";
    r4.explicacion =
      "La aspirina 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 según GPC-IMSS-028-22, estudio ASPRE y FIGO (cuando ocurre la invasión trofoblástica de arterias espirales) reduce >60% el riesgo de preeclampsia pretérmino en mujeres de alto riesgo.";
    clinApplied.add("aas_enarm_v5_10_c05");
  }

  // 3. Plan B 50–100 mL/kg en 4 h (Fila 44)
  if (c.id === "enarm_pedi_t11_c03") {
    const r1 = c.reactivos.find((r) => r.id.endsWith("_r1"));
    r1.opciones[2] =
      "Deshidratación moderada (algún grado de deshidratación) — Plan B: administrar Vida Suero Oral (VSO) de baja osmolaridad a dosis de 50–100 mL/kg en 4 horas (NOM-031-SSA2-1999 numeral 7.2.6.2.1; guía OMS 75 mL/kg; total 500–1,000 mL para 10 kg en tomas cada 30 min) bajo supervisión médica.";
    r1.explicacion =
      "Inquietud/irritabilidad, sed ávida, ojos hundidos y retorno lento del pliegue cutáneo (<2 s) corresponden a deshidratación leve-moderada (Plan B NOM-031/OMS). Se rehidrata por vía oral en la unidad de salud con Vida Suero Oral a 50–100 mL/kg en 4 horas (NOM-031-SSA2-1999 numeral 7.2.6.2.1; guía OMS 75 mL/kg; en esta paciente de 10 kg: 500–1,000 mL en 4 horas) y se reevalúa al término.";
    clinApplied.add("planb_enarm_pedi_t11_c03");
  }
  if (c.id === "enarm_v5_08_c03") {
    const r1 = c.reactivos.find((r) => r.id.endsWith("_r01"));
    r1.opciones[2] =
      "Deshidratación leve a moderada / 'con algún grado de deshidratación' (Plan B); administrar Vida Suero Oral (SRO de osmolaridad reducida: 245 mOsm/L, Na 75 mEq/L, glucosa 75 mmol/L) a razón de 50–100 mL/kg en 4 horas (NOM-031-SSA2-1999 numeral 7.2.6.2.1; guía OMS 75 mL/kg; para 10 kg = 500–1,000 mL fraccionados cada 30 min) en sala de hidratación oral";
    r1.explicacion =
      "Inquietud/irritabilidad + ojos hundidos + boca seca + avidez por beber + pliegue lento (<2 s) con pulsos normales = Deshidratación moderada -> PLAN B: 50–100 mL/kg de Vida Suero Oral (NOM-031-SSA2-1999 numeral 7.2.6.2.1; guía OMS 75 mL/kg; osmolaridad reducida 245 mOsm/L, 75 mEq/L de Na+ y 75 mmol/L de glucosa) en 4 horas dividido en 8 tomas (cada 30 min). En Plan A (sin deshidratación): <1 año 75 mL (media taza) y ≥1 año 150 mL (una taza) tras cada evacuación/vómito + ABC del manejo en hogar (Alimentación continua, Bebidas abundantes, Consulta oportuna).";
    clinApplied.add("planb_enarm_v5_08_c03");
  }

  // 4. Hiperkalemia gluconato de calcio 10 % (Fila 71)
  if (c.id === "enarm_mi_t05_c02") {
    const r1 = c.reactivos.find((r) => r.id.endsWith("_r1"));
    r1.opciones[3] =
      "Gluconato de calcio al 10 % (30 mL IV en 10 minutos según UK Kidney Association 2023; esquema ACLS clásico: 10 mL = 1 g IV en 2–5 min bajo monitoreo cardíaco).";
    r1.explicacion =
      "Siempre que existan cambios electrocardiográficos de toxicidad miocárdica (ensanchamiento de QRS, pérdida de onda P o patrón sinusoidal) o K+ >=6.5 mEq/L con clínica, la prioridad absoluta es estabilizar la membrana del cardiomiocito con gluconato de calcio al 10 %: 30 mL IV en 10 minutos (UK Kidney Association 2023; esquema ACLS clásico: 10 mL = 1 g en 2–5 min; actúa en 1–3 min, dura 30–60 min y no baja el potasio sérico).";
    clinApplied.add("hk_enarm_mi_t05_c02");
  }
  if (c.id === "enarm_v4_02_c05") {
    const r1 = c.reactivos.find((r) => r.id.endsWith("_r01"));
    r1.opciones[0] =
      "Gluconato de calcio al 10% (30 mL IV en 10 minutos según UK Kidney Association 2023; esquema ACLS clásico: 1 g / 10 mL IV lento en 2–3 minutos)";
    r1.explicacion =
      "Cuando existen alteraciones electrocardiográficas (ensanchamiento del QRS, pérdida de onda P o patrón sinusoidal), la medida prioritaria #1 es estabilizar la membrana miocárdica con gluconato de calcio al 10%: 30 mL IV en 10 minutos (UK Kidney Association 2023; esquema ACLS clásico: 10 mL = 1 g IV en 2–5 min; inicia acción en 1–3 minutos, NO baja el potasio sérico, pero evita el paro en fibrilación ventricular/asistolia).";
    clinApplied.add("hk_enarm_v4_02_c05");
  }

  // 5. Kawasaki clave GPC verificada (Fila 45)
  if (c.id === "enarm_pedi_t11_c05") {
    c.gpc_ref = String(c.gpc_ref).replace(/IMSS-127-08/g, "IMSS-395-10");
    clinApplied.add("kaw_enarm_pedi_t11_c05");
  }
  if (c.id === "enarm_v4_08_c01") {
    c.gpc_ref = String(c.gpc_ref).replace(/IMSS-449-11/g, "IMSS-395-10");
    clinApplied.add("kaw_enarm_v4_08_c01");
  }
}

function applySrsHarmonization(s) {
  if (s.id === "enarm_mi_t03_s03") {
    s.reverso =
      "Si K+ < 3.5 mEq/L: NO iniciar insulina IV; reponer primero potasio IV (20-40 mEq/h) hasta K+ ≥ 3.5 mEq/L para evitar arritmias letales (consenso ADA/EASD/JBDS 2024; ADA 2009 usaba 3.3 mEq/L).";
    clinApplied.add("cad_enarm_mi_t03_s03");
  }
  if (s.id === "enarm_v4_18_srs03") {
    s.reverso =
      "If serum K+ < 3.5 mEq/L, HOLD insulin and replace IV potassium first until K+ ≥ 3.5 mEq/L to prevent fatal arrhythmias (ADA/EASD/JBDS 2024 consensus; ADA 2009 used 3.3 mEq/L). Never give an IV insulin bolus in pediatric DKA.";
    clinApplied.add("cad_enarm_v4_18_srs03");
  }
  if (s.id === "enarm_gyo_t13_s07") {
    s.reverso =
      "Ácido acetilsalicílico (AAS) 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 (+ calcio 1-1.5 g/día si baja ingesta dietética; GPC-IMSS-028-22 / ASPRE).";
    s.ref = "GPC-IMSS-028-22 / FIGO";
    clinApplied.add("aas_enarm_gyo_t13_s07");
  }
  if (s.id === "enarm_v5_10_srs12") {
    s.reverso =
      "Ácido acetilsalicílico (aspirina) 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 (+ calcio 1-1.5 g/día si baja ingesta; GPC-IMSS-028-22 / ASPRE).";
    s.ref = "GPC-IMSS-028-22 / ASPRE";
    clinApplied.add("aas_enarm_v5_10_srs12");
  }
  if (s.id === "enarm_pedi_t11_s06") {
    s.reverso =
      "Plan A (sin deshidratación): VSO tras cada evacuación (75 mL <1 a; 150 mL >=1 a) + dieta + zinc. Plan B (moderada): VSO 50–100 mL/kg en 4 h (NOM-031 numeral 7.2.6.2.1; OMS 75 mL/kg). Plan C (grave/choque): Hartmann/NaCl 0.9 % IV 100 mL/kg (3 h en >=1 a; 6 h en <1 a).";
    clinApplied.add("planb_enarm_pedi_t11_s06");
  }
  if (s.id === "enarm_v5_08_srs05") {
    s.reverso =
      "Plan A (sin deshidratación): <1a 75 mL, ≥1a 150 mL tras evacuación + ABC hogar. Plan B (deshidratación moderada): VSO 50–100 mL/kg en 4 horas (c/30 min; NOM-031 numeral 7.2.6.2.1; OMS 75 mL/kg). Plan C (choque): Hartmann o salina 0.9% IV 50 mL/kg (1.ª h) + 25 mL/kg (2.ª h) + 25 mL/kg (3.ª h).";
    clinApplied.add("planb_enarm_v5_08_srs05");
  }
  if (s.id === "enarm_mi_t05_s03") {
    s.reverso =
      "1) Estabilizar membrana: Gluconato de calcio 10 % (30 mL IV en 10 min según UKKA 2023; ACLS: 10 mL = 1 g IV en 2-5 min). 2) Redistribuir: Insulina regular 10 U + Dextrosa 50 % (25 g) + salbutamol neb. 3) Eliminar: furosemida, quelantes o hemodiálisis.";
    clinApplied.add("hk_enarm_mi_t05_s03");
  }
  if (s.id === "enarm_pedi_t11_s12") {
    s.ref = String(s.ref).replace(/IMSS-127-08/g, "IMSS-395-10");
    clinApplied.add("kaw_enarm_pedi_t11_s12");
  }
}

// 1. Emparejar 90 adjuntos por SHA-256
const attManifest = JSON.parse(fs.readFileSync(ATT_MANIFEST, "utf8"));
const shaMap = new Map();
for (const fname of fs.readdirSync(ATT_DIR)) {
  if (!fname.startsWith("6af07481-209e-497f-aa89-70e1a78d6f4b-") || !fname.endsWith(".json")) continue;
  const full = path.join(ATT_DIR, fname);
  const hash = crypto.createHash("sha256").update(fs.readFileSync(full)).digest("hex");
  shaMap.set(hash, full);
}

const byVol = { V1: [], V2: [], V3: [], V4: [], V5: [] };
for (const m of attManifest.modulos || []) {
  const full = shaMap.get(m.sha256);
  if (!full) throw new Error(`Falta adjunto por SHA-256: ${m.archivo} (${m.sha256})`);
  const d = JSON.parse(fs.readFileSync(full, "utf8"));
  const vKey = d.volumen || m.volumen;
  if (!byVol[vKey]) throw new Error(`Volumen desconocido: ${vKey} en ${m.archivo}`);
  byVol[vKey].push({ meta: m, d });
}
const matchedCount = Object.values(byVol).reduce((a, x) => a + x.length, 0);
if (matchedCount !== 90) throw new Error(`Se esperaban 90 módulos y se emparejaron ${matchedCount}`);
console.log(`Emparejados 90/90 módulos correctamente.`);

// 2. Transformar volúmenes y tarjetas SRS
const volBancos = [];
const rawPerlas = [];

for (const vKey of ["V1", "V2", "V3", "V4", "V5"]) {
  const vm = VOL_META[vKey];
  const casosOut = [];
  let cNum = 1;

  for (const { d } of byVol[vKey]) {
    for (const srcCaso of d.casos_seriados || []) {
      const c = JSON.parse(JSON.stringify(srcCaso));
      applyCaseHarmonization(c);

      const newCaseId = `enarm_${vm.modulo}_c${String(cNum++).padStart(3, "0")}`;
      const enlace = normLink(c.enlace_assist);
      const nomRef = cleanText(c.nom_ref);

      const reactivosOut = (c.reactivos || []).map((r, rIdx) => {
        const dif = DIFF_MAP[r.dificultad];
        if (!dif) throw new Error(`Dificultad inválida en ${c.id}/${r.id}: ${r.dificultad}`);
        return {
          id: `${newCaseId}_r${rIdx + 1}`,
          enfoque: mapEnfoque(r),
          dificultad: dif,
          pregunta: cleanText(r.pregunta),
          opciones: (r.opciones || []).map(cleanText),
          correcta: r.correcta,
          explicacion: cleanText(r.explicacion),
          descarte_distractores: (r.descarte_distractores || []).map(cleanText),
        };
      });

      casosOut.push({
        id: newCaseId,
        troncal: c.troncal,
        subtema: cleanText(c.subtema),
        idioma: c.idioma || "es",
        enarm_alto_rendimiento: Boolean(c.enarm_alto_rendimiento),
        gpc_ref: cleanText(c.gpc_ref),
        nom_ref: nomRef,
        enlace_assist: enlace,
        etiquetas: deriveEtiquetas(c, enlace, d.titulo),
        vineta: cleanText(c.vineta),
        reactivos: reactivosOut,
      });
    }

    for (const srcSrs of d.tarjetas_srs || []) {
      const s = JSON.parse(JSON.stringify(srcSrs));
      applySrsHarmonization(s);
      rawPerlas.push({
        mazo: mapSrsMazo(s),
        f: cleanText(s.frente),
        r: cleanText(s.reverso),
        ref: cleanText(s.ref),
      });
    }
  }

  volBancos.push({
    archivo: vm.archivo,
    data: {
      schema_version: "1.1",
      modulo: vm.modulo,
      titulo: vm.titulo,
      autor_responsable: AUTOR,
      estado: "borrador",
      aprobado: null,
      casos_seriados: casosOut,
    },
  });
}

// Verificar todas las armonizaciones aplicadas
const expectedHarmonizations = [
  "cad_enarm_mi_t03_c02", "cad_enarm_v4_18_c02", "cad_enarm_v5_05_c01",
  "cad_enarm_mi_t03_s03", "cad_enarm_v4_18_srs03",
  "aas_enarm_gyo_t13_c02", "aas_enarm_v5_10_c05",
  "aas_enarm_gyo_t13_s07", "aas_enarm_v5_10_srs12",
  "planb_enarm_pedi_t11_c03", "planb_enarm_v5_08_c03",
  "planb_enarm_pedi_t11_s06", "planb_enarm_v5_08_srs05",
  "hk_enarm_mi_t05_c02", "hk_enarm_v4_02_c05", "hk_enarm_mi_t05_s03",
  "kaw_enarm_pedi_t11_c05", "kaw_enarm_v4_08_c01", "kaw_enarm_pedi_t11_s12",
];
for (const key of expectedHarmonizations) {
  if (!clinApplied.has(key)) throw new Error(`No se aplicó armonización clínica esperada: ${key}`);
}

// 3. Numerar las 1,080 tarjetas SRS en srs-perlas-vol1-5.json (IDs 101+ por mazo, sin colisión con 001..012)
const baseSrs = JSON.parse(fs.readFileSync(path.join(DATA_DIR, "srs-perlas-mx.json"), "utf8"));
const perlaCounter = {};
const perlasOut = rawPerlas.map((p) => {
  perlaCounter[p.mazo] = (perlaCounter[p.mazo] || 100) + 1;
  if (perlaCounter[p.mazo] > 999) throw new Error(`ID de perla excede 3 dígitos para ${p.mazo}`);
  return {
    id: `enarm_p_${p.mazo}_${String(perlaCounter[p.mazo]).padStart(3, "0")}`,
    mazo: p.mazo,
    f: p.f,
    r: p.r,
    ref: p.ref.length >= 4 ? p.ref : `${p.ref} MX`,
  };
});

const srsVolFile = {
  schema_version: "1.1",
  modulo: "srsvol",
  titulo: "Perlas ENARM Volúmenes 1–5 — Repaso Espaciado",
  autor_responsable: AUTOR,
  estado: "borrador",
  aprobado: null,
  mazos: baseSrs.mazos,
  perlas: perlasOut,
};

// 4. Verificación editorial previa en los 6 archivos generados (0 `**`, 0 PII/cenetec)
for (const obj of [...volBancos.map((x) => ({ name: x.archivo, j: x.data })), { name: "srs-perlas-vol1-5.json", j: srsVolFile }]) {
  const dump = JSON.stringify(obj.j);
  if (dump.includes("**")) throw new Error(`${obj.name} aún contiene negritas Markdown **`);
  if (/cenetec-difusion\.com/i.test(dump)) throw new Error(`${obj.name} contiene dominio prohibido`);
}

// 5. Escribir los 6 archivos nuevos en apps/enarm/data/
for (const b of volBancos) {
  fs.writeFileSync(path.join(DATA_DIR, b.archivo), JSON.stringify(b.data, null, 2) + "\n", "utf8");
}
fs.writeFileSync(path.join(DATA_DIR, "srs-perlas-vol1-5.json"), JSON.stringify(srsVolFile, null, 2) + "\n", "utf8");

// 6. Actualizar apps/enarm/data/manifest-index.json preservando los 6 bancos base
const ixPath = path.join(DATA_DIR, "manifest-index.json");
const oldIx = JSON.parse(fs.readFileSync(ixPath, "utf8"));
const baseArchivoSet = new Set([
  "mi-alto-rendimiento.json",
  "pedi-alto-rendimiento.json",
  "gyo-alto-rendimiento.json",
  "cx-alto-rendimiento.json",
  "ingles-medico.json",
  "srs-perlas-mx.json",
]);
const baseBancos = oldIx.bancos.filter((b) => baseArchivoSet.has(b.archivo));
if (baseBancos.length !== 6) throw new Error(`Se esperaban 6 bancos base en manifest-index.json, se hallaron ${baseBancos.length}`);

const newIx = {
  schema_version: "1.1",
  app: "enarm",
  bancos: [
    ...baseBancos.filter((b) => b.tipo === "casos"),
    ...volBancos.map((b) => ({ archivo: b.archivo, modulo: b.data.modulo, tipo: "casos" })),
    baseBancos.find((b) => b.archivo === "srs-perlas-mx.json"),
    { archivo: "srs-perlas-vol1-5.json", modulo: "srsvol", tipo: "perlas" },
  ],
};
fs.writeFileSync(ixPath, JSON.stringify(newIx, null, 2) + "\n", "utf8");

// 7. Validar los 12 archivos con enarm-schema-1.1.js
const errs = [...S.validarIndice(newIx)];
const allCasosBancos = [];
const allPerlasFiles = [];
for (const b of newIx.bancos) {
  const j = JSON.parse(fs.readFileSync(path.join(DATA_DIR, b.archivo), "utf8"));
  if (b.tipo === "casos") {
    errs.push(...S.validarBanco(j).map((e) => `${b.archivo}: ${e}`));
    allCasosBancos.push(j);
  } else {
    errs.push(...S.validarPerlas(j).map((e) => `${b.archivo}: ${e}`));
    allPerlasFiles.push(j);
  }
}
errs.push(...S.validarConjunto(allCasosBancos));
errs.push(...S.validarConjuntoPerlas(allPerlasFiles));

if (errs.length) {
  console.error("ERRORES DE ESQUEMA:\n" + errs.join("\n"));
  process.exit(1);
}

const dif = S.distribucionDificultad(allCasosBancos);
const sg = S.sesgoCorrectas(allCasosBancos);
const totalCasos = allCasosBancos.reduce((a, b) => a + b.casos_seriados.length, 0);
const totalIngles = allCasosBancos.reduce((a, b) => a + b.casos_seriados.filter((c) => c.idioma === "en").reduce((x, c) => x + c.reactivos.length, 0), 0);
const totalPerlas = allPerlasFiles.reduce((a, p) => a + p.perlas.length, 0);

console.log(`✓ Importación completa: ${newIx.bancos.length} archivos · ${totalCasos} casos · ${dif.total} reactivos (${totalIngles} inglés) · ${totalPerlas} perlas`);
console.log(`  F/M/D = ${dif.facil}/${dif.media}/${dif.dificil} (sin etiqueta: ${dif.sin_etiqueta}) · A/B/C/D = ${sg.conteo.join("/")} (sesgo: ${sg.sesgo})`);
if (sg.sesgo) process.exit(1);
