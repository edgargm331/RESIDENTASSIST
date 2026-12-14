/* Resident Assist - nucleo compartido RAPlans 1.0.0 (Planes MXN, capacidades y recomendaciones por plan)
   Sintaxis ES5 estricta (var/function, sin flechas ni sintaxis ES6).
   Cero red, cero URLs externas, cero dialogos nativos, cero escritura en almacenamiento. */
(function (root, factory) {
  "use strict";
  var api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.RAPlans = api;
})(typeof window !== "undefined" ? window : (typeof globalThis !== "undefined" ? globalThis : this), function () {
  "use strict";

  var VERSION = "1.0.0";
  var ACTIVE_STATUSES = { active: true, trialing: true };
  var STUDY_APP_IDS = { study: true, enarm: true, usmle: true, mir: true };

  var PLANS = [
    {
      id: "free",
      name: "Gratis Offline",
      tier: 0,
      currency: "MXN",
      monthlyMxn: 0,
      annualMxn: 0,
      badge: "100 % Local",
      tagline: "Todo el trabajo clinico y de estudio en tu dispositivo, sin conexion ni cuenta obligatoria.",
      features: [
        "21 modulos 100 % sin conexion",
        "Expediente local cifrado",
        "Respaldos cifrados descargables",
        "Buscador clinico con fuentes, calculadoras y exportacion estandar"
      ],
      entitlements: { syncStudy: false, syncClinical: false, consultorioLite: false },
      recommendedApps: ["mg", "tyo", "urg", "receta", "study", "ritmo"]
    },
    {
      id: "enarm",
      name: "ENARM Pro",
      tier: 1,
      currency: "MXN",
      monthlyMxn: 199,
      annualMxn: 1790,
      seasonMxn: 899,
      seasonDays: 180,
      badge: "Estudio y Examen",
      tagline: "Sincroniza tu avance de estudio, tarjetas SM-2 y simulacros entre telefono y computadora.",
      features: [
        "Resident ID + sincronizacion Study/ENARM/USMLE/MIR",
        "Tarjetas SM-2 entre dispositivos",
        "Todo lo incluido en Gratis Offline"
      ],
      entitlements: { syncStudy: true, syncClinical: false, consultorioLite: false },
      recommendedApps: ["enarm", "study", "usmle", "mir", "ritmo", "mg"]
    },
    {
      id: "residente",
      name: "Plan Residente",
      tier: 2,
      currency: "MXN",
      monthlyMxn: 299,
      annualMxn: 2690,
      badge: "Guardia Hospitalaria",
      tagline: "Sincronizacion privada (solo tu puedes leer tus datos) para tus 15 apps de guardia e Historia Clinica NOM-004.",
      features: [
        "Todo ENARM Pro",
        "Sincronizacion privada de las 15 apps clinicas e Historia Clinica NOM-004",
        "Respaldo donde solo tu abres tus expedientes y huella digital de notas"
      ],
      entitlements: { syncStudy: true, syncClinical: true, consultorioLite: false },
      recommendedApps: ["tyo", "mi", "cx", "gyo", "urg", "pedi", "uci", "anest"]
    },
    {
      id: "consultorio",
      name: "Consultorio Lite",
      tier: 3,
      currency: "MXN",
      monthlyMxn: 499,
      annualMxn: 4490,
      badge: "Practica Privada",
      tagline: "Agenda publica /citas/ sin datos clinicos del paciente, consultorio compartido privado, derechos ARCO y vista previa CFDI 4.0 (timbrado y WhatsApp en activacion).",
      features: [
        "Todo Plan Residente",
        "Agenda publica sin datos clinicos + calendario .ics e importacion cifrada",
        "Consultorio compartido privado y vista previa CFDI 4.0 (timbrado en activacion)"
      ],
      entitlements: { syncStudy: true, syncClinical: true, consultorioLite: true },
      recommendedApps: ["receta", "mg", "ritmo", "tyo", "gyo", "pedi"]
    }
  ];

  var CAPABILITIES = [
    {
      id: "apps_offline",
      minPlan: "free",
      entitlementKey: "",
      actionKind: "scroll_apps",
      title: "21 modulos clinicos y estudio offline",
      desc: "Calculadoras auditadas, escalas, CIE-10, DGIS y notas NOM-004 funcionando 100 % en el dispositivo."
    },
    {
      id: "rag_fhir_local",
      minPlan: "free",
      entitlementKey: "",
      actionKind: "open_fase4",
      title: "Buscador clinico, calculadoras y exportacion estandar",
      desc: "Busqueda con citas en 120 temas, calculadoras exactas, exportacion estandar local y huella digital de notas."
    },
    {
      id: "sync_study",
      minPlan: "enarm",
      entitlementKey: "syncStudy",
      actionKind: "open_vault",
      title: "Sincronizacion Estudio SM-2 (ENARM / USMLE / MIR)",
      desc: "Respalda y sincroniza tu progreso de Study, ENARM, USMLE y MIR con Resident ID entre dispositivos."
    },
    {
      id: "sync_clinical",
      minPlan: "residente",
      entitlementKey: "syncClinical",
      actionKind: "open_vault",
      title: "Sincronizacion Clinica Privada + Huella Digital",
      desc: "Respaldo cifrado que solo tu puedes abrir para las 15 apps clinicas, Historia Clinica NOM-004 y huella digital de notas (constancia oficial en preparacion)."
    },
    {
      id: "consultorio_lite",
      minPlan: "consultorio",
      entitlementKey: "consultorioLite",
      actionKind: "open_citas",
      title: "Agenda publica /citas/ (.ics) + Importacion",
      desc: "Enlace publico para pacientes sin datos clinicos, descarga de calendario .ics e importacion directa en Recetario."
    },
    {
      id: "clinica_cfdi_arco",
      minPlan: "consultorio",
      entitlementKey: "consultorioLite",
      actionKind: "open_fase3",
      title: "Consultorio Compartido + Derechos ARCO + Vista Previa CFDI",
      desc: "Accesos compartidos donde Recepcion no ve expedientes clinicos, bitacora NOM-024, ARCO y vista previa CFDI 4.0 (timbrado en activacion)."
    }
  ];

  var PLAN_MAP = {};
  var CAP_MAP = {};
  var i;
  for (i = 0; i < PLANS.length; i++) PLAN_MAP[PLANS[i].id] = PLANS[i];
  for (i = 0; i < CAPABILITIES.length; i++) CAP_MAP[CAPABILITIES[i].id] = CAPABILITIES[i];

  function cloneArray(arr) {
    var out = [];
    var k;
    for (k = 0; k < (arr || []).length; k++) out.push(arr[k]);
    return out;
  }

  function clonePlan(p) {
    var out = {
      id: p.id,
      name: p.name,
      tier: p.tier,
      currency: p.currency,
      monthlyMxn: p.monthlyMxn,
      annualMxn: p.annualMxn,
      badge: p.badge,
      tagline: p.tagline,
      features: cloneArray(p.features),
      entitlements: {
        syncStudy: !!p.entitlements.syncStudy,
        syncClinical: !!p.entitlements.syncClinical,
        consultorioLite: !!p.entitlements.consultorioLite
      },
      recommendedApps: cloneArray(p.recommendedApps)
    };
    if (p.seasonMxn) out.seasonMxn = p.seasonMxn;
    if (p.seasonDays) out.seasonDays = p.seasonDays;
    return out;
  }

  function resolveEffectivePlan(planId, planStatus) {
    if (planStatus !== undefined && planStatus !== null) {
      var st = String(planStatus).trim().toLowerCase();
      if (st && !ACTIVE_STATUSES[st]) return "free";
    }
    var key = String(planId || "free").trim().toLowerCase();
    return Object.prototype.hasOwnProperty.call(PLAN_MAP, key) ? key : "free";
  }

  function getPlan(planId, planStatus) {
    var eff = arguments.length >= 2 ? resolveEffectivePlan(planId, planStatus) : resolveEffectivePlan(planId);
    return clonePlan(PLAN_MAP[eff] || PLAN_MAP.free);
  }

  function listPlans() {
    var out = [];
    var k;
    for (k = 0; k < PLANS.length; k++) out.push(clonePlan(PLANS[k]));
    return out;
  }

  function getEntitlements(planId, planStatus) {
    return getPlan(planId, planStatus).entitlements;
  }

  function canUse(planId, capId, planStatus) {
    var cap = CAP_MAP[String(capId || "")];
    if (!cap) return false;
    var plan = getPlan(planId, planStatus);
    var reqPlan = PLAN_MAP[cap.minPlan] || PLAN_MAP.free;
    if (cap.entitlementKey) return !!plan.entitlements[cap.entitlementKey];
    return plan.tier >= reqPlan.tier;
  }

  function getCapabilities(planId, planStatus) {
    var eff = arguments.length >= 2 ? resolveEffectivePlan(planId, planStatus) : resolveEffectivePlan(planId);
    var out = [];
    var k;
    for (k = 0; k < CAPABILITIES.length; k++) {
      var c = CAPABILITIES[k];
      var reqPlan = PLAN_MAP[c.minPlan] || PLAN_MAP.free;
      out.push({
        id: c.id,
        minPlan: c.minPlan,
        entitlementKey: c.entitlementKey,
        actionKind: c.actionKind,
        title: c.title,
        desc: c.desc,
        unlocked: canUse(eff, c.id),
        requiredPlanId: reqPlan.id,
        requiredPlanName: reqPlan.name,
        requiredPlanMonthlyMxn: reqPlan.monthlyMxn
      });
    }
    return out;
  }

  function getRecommendedAppIds(planId, planStatus) {
    return getPlan(planId, planStatus).recommendedApps;
  }

  function isAppRecommended(planId, appId, planStatus) {
    var recs = getRecommendedAppIds(planId, planStatus);
    return recs.indexOf(String(appId || "")) !== -1;
  }

  function getAppSyncTier(appId) {
    var id = String(appId || "").trim().toLowerCase();
    if (STUDY_APP_IDS[id]) return "enarm";
    if (id === "receta") return "consultorio";
    return "residente";
  }

  function formatThousands(n) {
    var s = String(Math.round(Number(n) || 0));
    var out = "";
    var cnt = 0;
    var idx;
    for (idx = s.length - 1; idx >= 0; idx--) {
      if (cnt > 0 && cnt % 3 === 0) out = "," + out;
      out = s.charAt(idx) + out;
      cnt++;
    }
    return out;
  }

  function formatPrice(planId, interval) {
    var p = PLAN_MAP[resolveEffectivePlan(planId)] || PLAN_MAP.free;
    var mode = String(interval || "month").toLowerCase();
    if (mode === "season" && p.seasonMxn) {
      return "$" + formatThousands(p.seasonMxn) + " MXN (6 meses \u00b7 pago \u00fanico)";
    }
    var isYear = mode === "year";
    var amount = isYear ? p.annualMxn : p.monthlyMxn;
    if (!amount) return "$0 MXN";
    return "$" + formatThousands(amount) + " MXN/" + (isYear ? "a\u00f1o" : "mes");
  }

  function selfTest() {
    var checks = [];
    var plans = listPlans();
    checks.push({
      name: "cuatro_planes_oficiales",
      pass: plans.length === 4 && plans[0].id === "free" && plans[1].id === "enarm" && plans[2].id === "residente" && plans[3].id === "consultorio"
    });
    checks.push({
      name: "fallo_cerrado_estados_inactivos",
      pass: resolveEffectivePlan("consultorio", "past_due") === "free" &&
        resolveEffectivePlan("residente", "canceled") === "free" &&
        resolveEffectivePlan("enarm", "active") === "enarm" &&
        resolveEffectivePlan("consultorio", "trialing") === "consultorio"
    });
    var cFree = getCapabilities("free").filter(function (x) { return x.unlocked; }).length;
    var cEnarm = getCapabilities("enarm").filter(function (x) { return x.unlocked; }).length;
    var cRes = getCapabilities("residente").filter(function (x) { return x.unlocked; }).length;
    var cCons = getCapabilities("consultorio").filter(function (x) { return x.unlocked; }).length;
    checks.push({
      name: "matriz_capacidades_monotonica",
      pass: cFree === 2 && cEnarm === 3 && cRes === 4 && cCons === 6
    });
    checks.push({
      name: "precios_y_recomendaciones",
      pass: formatPrice("free", "month") === "$0 MXN" &&
        formatPrice("enarm", "month") === "$199 MXN/mes" &&
        formatPrice("consultorio", "year") === "$4,490 MXN/a\u00f1o" &&
        formatPrice("enarm", "season") === "$899 MXN (6 meses \u00b7 pago \u00fanico)" &&
        isAppRecommended("enarm", "enarm") &&
        getAppSyncTier("study") === "enarm" &&
        getAppSyncTier("receta") === "consultorio" &&
        getAppSyncTier("tyo") === "residente"
    });
    var failed = [];
    for (i = 0; i < checks.length; i++) if (!checks[i].pass) failed.push(checks[i].name);
    return { ok: failed.length === 0, checks: checks, failed: failed };
  }

  return {
    version: VERSION,
    PLANS: listPlans(),
    CAPABILITIES: getCapabilities("free"),
    resolveEffectivePlan: resolveEffectivePlan,
    getPlan: getPlan,
    listPlans: listPlans,
    getEntitlements: getEntitlements,
    canUse: canUse,
    getCapabilities: getCapabilities,
    getRecommendedAppIds: getRecommendedAppIds,
    isAppRecommended: isAppRecommended,
    getAppSyncTier: getAppSyncTier,
    formatPrice: formatPrice,
    selfTest: selfTest
  };
});
