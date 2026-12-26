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
      badge: "Para empezar",
      tagline: "Las 21 apps completas en tu teléfono, gratis y sin internet al entrar.",
      features: [
        "21 apps que funcionan sin internet",
        "Expediente local cifrado",
        "Respaldos cifrados descargables",
        "Buscador clínico con fuentes, calculadoras y exportación estándar"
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
      badge: "Para tu examen",
      tagline: "Tu avance, tus tarjetas de repaso y tus simulacros, iguales en el teléfono y la computadora.",
      features: [
        "Tu cuenta y sincronización de Study, ENARM, USMLE y MIR",
        "Tarjetas de repaso en todos tus equipos",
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
      badge: "Para tu residencia",
      tagline: "Sincronización privada de tus 15 apps de guardia y tus historias clínicas NOM-004. Solo tú puedes leerlas.",
      features: [
        "Todo ENARM Pro",
        "Sincronización privada de las 15 apps clínicas y la Historia Clínica NOM-004",
        "Respaldo donde solo tú abres tus expedientes y huella digital de notas"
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
      badge: "Para tu consulta",
      tagline: "Citas en línea, consultorio compartido y derechos ARCO. CFDI 4.0 en vista previa: el timbrado y WhatsApp aún no están activos.",
      features: [
        "Todo Plan Residente",
        "Citas en línea sin datos clínicos, con calendario e importación cifrada",
        "Consultorio compartido privado y vista previa CFDI 4.0 (timbrado aún no activo)"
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
      title: "Las 21 apps clínicas y de estudio, sin internet",
      desc: "Calculadoras, escalas, CIE-10, catálogos DGIS y notas NOM-004 dentro de tu equipo."
    },
    {
      id: "rag_fhir_local",
      minPlan: "free",
      entitlementKey: "",
      actionKind: "open_fase4",
      title: "Buscador clínico, calculadoras y exportación",
      desc: "Búsqueda con fuentes en 120 temas, exportación estándar y huella digital de tus notas."
    },
    {
      id: "sync_study",
      minPlan: "enarm",
      entitlementKey: "syncStudy",
      actionKind: "open_vault",
      title: "Sincronización de estudio (ENARM, USMLE y MIR)",
      desc: "Respalda y lleva tu avance de Study, ENARM, USMLE y MIR a todos tus equipos."
    },
    {
      id: "sync_clinical",
      minPlan: "residente",
      entitlementKey: "syncClinical",
      actionKind: "open_vault",
      title: "Sincronización clínica privada",
      desc: "Respaldo cifrado que solo tú puedes abrir, para las 15 apps clínicas y la Historia Clínica NOM-004, con huella digital de notas (constancia oficial en preparación)."
    },
    {
      id: "consultorio_lite",
      minPlan: "consultorio",
      entitlementKey: "consultorioLite",
      actionKind: "open_citas",
      title: "Citas en línea para tus pacientes",
      desc: "Un enlace para que reserven sin dar datos clínicos, con calendario y entrada directa al Recetario."
    },
    {
      id: "clinica_cfdi_arco",
      minPlan: "consultorio",
      entitlementKey: "consultorioLite",
      actionKind: "open_fase3",
      title: "Consultorio compartido, derechos ARCO y vista previa CFDI",
      desc: "Recepción trabaja sin ver expedientes. Bitácora NOM-024, ARCO y vista previa CFDI 4.0 (el timbrado aún no está activo)."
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
