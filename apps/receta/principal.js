/* Recetario · Página principal (docs/PLAN-PAGINA-PRINCIPAL.md)
   Un solo registro (médico general, residente o estudiante), el Expediente a la mano y la app de tu especialidad abierta aquí mismo.
   - Las 15 especialidades, Study, ENARM, Las 5 y Ritmo se abren dentro de esta página (marcos del mismo sitio): la sesión no se cierra
     y no se vuelve a pedir el PIN. Cuando una de ellas «regresa al Recetario», el <head> avisa aquí con RAPrincipal.recibe().
   - El paciente viaja con el contrato ra-atender y la nota regresa con ra-nota-borrador, los de siempre: no hubo que cambiar esas apps.
   - La consulta que se está escribiendo se guarda sola y cifrada (sección «consulta» de la bóveda): el bloqueo no la pierde.
   index.html entrega sus funciones una sola vez en iniciar(base); nada del paciente queda en window. */
(function () {
  "use strict";
  const VERSION = "1.0.0";
  const K = { activa: "ra_v1_principal", rol: "ra_v1_perfil_rol", esp: "ra_v1_principal_esp", guia: "ra_v1_principal_guia", invitada: "ra_v1_principal_invitada" };
  const MAX_MARCOS = 3, MAX_BORRADORES = 20;

  const ROLES = {
    general: ["Médico general", "Consulta, expediente y recetas. También si ya eres especialista."],
    residente: ["Residente", "Guardia, pacientes y estudio"],
    estudiante: ["Estudiante", "ENARM, clases y casos de práctica"]
  };
  /* id: [especialidad, app, seis herramientas: nombre, botón de la app que la abre y para qué sirve (lo que dice su título adentro)]. Lo vigila pruebas/principal.test.cjs */
  const Q = (x) => '[data-qact="' + x + '"]', C = (x) => '[data-calc="' + x + '"]', J = (x) => '.quick-chip[data-jump="' + x + '"]', U = (x) => '.quick-chip[data-jump-sub="' + x + '"]', G = (x) => '[data-panel="' + x + '"]';
  const ES = {
    mg: ["Medicina General", "MG Assist", [["NEWS2", Q("urg-news2"), "Deterioro clínico"], ["Función renal", C("renal"), "Filtrado y ajuste de dosis"], ["Centor / McIsaac", C("centor"), "Faringoamigdalitis"], ["FINDRISC", C("findrisc"), "Riesgo de diabetes a 10 años"], ["Presión arterial y metas", C("hta"), "Estadio de hipertensión"], ["Nota de consulta", Q("nota-ce"), "Para el expediente"]]],
    pedi: ["Pediatría", "Pedi Assist", [["mg/kg → mL", Q("calc-dosis"), "Dosis por peso en mL"], ["Vitales por edad", Q("calc-vitales"), "Qué es normal a su edad"], ["Líquidos IV", Q("calc-liq"), "Holliday-Segar y déficit"], ["Crecimiento", C("crec"), "Peso esperado e IMC"], ["Vacunación MX", Q("calc-vac"), "Esquema nacional por edad"], ["Nota pediátrica", Q("nota-pedi"), "Para el expediente"]]],
    gyo: ["Ginecología", "GyO Assist", [["SDG y FPP", Q("calc-sdg"), "Semanas y fecha de parto"], ["Preeclampsia", Q("urg-pree"), "Criterios de severidad"], ["Índice de Bishop", C("bishop"), "Inducción del parto"], ["Código Mater", Q("urg-hpp"), "Hemorragia obstétrica"], ["Diabetes gestacional", C("dmg"), "Curva de 75 g"], ["Nota de parto", Q("nota-parto"), "Para el expediente"]]],
    mi: ["Medicina Interna", "MI Assist", [["Gasometría", Q("calc-gaso"), "Trastorno ácido-base"], ["Sodio y osmolaridad", Q("calc-sodio"), "Corrección del sodio"], ["Insulina en piso", Q("calc-insulina"), "Basal-bolo por peso"], ["CHA₂DS₂-VASc", C("fa"), "Anticoagulación en FA"], ["Child · MELD", C("hepato"), "Gravedad de la cirrosis"], ["Nota SOAP", Q("nota-soap"), "Para el expediente"]]],
    cx: ["Cirugía", "Cx Assist", [["Alvarado", Q("urg-alvarado"), "Apendicitis"], ["Tokio TG18", Q("urg-tg18"), "Colecistitis aguda"], ["BISAP", Q("urg-bisap"), "Pancreatitis aguda"], ["Caprini", C("caprini"), "Riesgo de trombosis"], ["Clavien-Dindo", C("clavien"), "Complicaciones postoperatorias"], ["Nota postquirúrgica", Q("nota-postqx"), "Para el expediente"]]],
    tyo: ["Traumatología", "TyO Assist", [["Clasificación de fracturas", Q("calc-clasif"), "Atlas con láminas"], ["Fractura expuesta", Q("rx-expuesta"), "Protocolo y antibiótico"], ["Caprini", C("caprini"), "Riesgo de trombosis"], ["Compartimental", Q("calc-compart"), "Vigilancia del síndrome"], ["Función renal", Q("calc-renal"), "Filtrado y ajuste de dosis"], ["Evolución rápida", Q("nota-evol"), "Nota del día"]]],
    urg: ["Urgencias", "Urg Assist", [["Vasoactivos", U("calc-bombas"), "mL/h de cada infusión"], ["ACLS", U("crit-acls"), "Paro cardiaco en adulto"], ["Sepsis 1 h", U("crit-sepsis"), "Paquete de la primera hora"], ["Código EVC", U("calc-evc"), "NIHSS y trombólisis"], ["Secuencia rápida", U("calc-sri"), "Intubación: dosis por peso"], ["Nota NOM-004", '.quick-chip[data-jump-tab="tab-notas"]', "Para el expediente"]]],
    anest: ["Anestesiología", "Anest Assist", [["Vía aérea difícil", C("c-va"), "Predictores y STOP-BANG"], ["ASA · Lee · Apfel", C("c-riesgo"), "Riesgo antes de operar"], ["Bombas TIVA", C("c-tiva"), "mL/h de cada infusión"], ["Anestésicos locales", C("c-al"), "Dosis máxima y LAST"], ["Ventilación protectora", C("c-vent"), "Volumen por peso predicho"], ["Pesos e inducción", C("c-pesos"), "Dosis de inducción"]]],
    uci: ["Terapia Intensiva", "UCI Assist", [["SOFA", Q("sofa"), "Disfunción de órganos"], ["P/F", Q("pf"), "Gravedad del SDRA"], ["VT 6 mL/kg", Q("vt"), "Volumen por peso predicho"], ["Noradrenalina", Q("norad"), "mL/h de la infusión"], ["APACHE II", C("apache"), "Gravedad en 24 h"], ["RASS · CAM-ICU", Q("rass"), "Sedación y delirium"]]],
    psiq: ["Psiquiatría", "Psiq Assist", [["PHQ-9", '[data-scale="phq9"]', "Depresión"], ["GAD-7", '[data-scale="gad7"]', "Ansiedad generalizada"], ["C-SSRS", J("scale:suicida"), "Riesgo suicida"], ["CIWA-Ar", J("urg:ciwa"), "Abstinencia alcohólica"], ["QTc", J("scale:qtc"), "QT corregido"], ["Nota NOM-004", J("tab:notas"), "Para el expediente"]]],
    geri: ["Geriatría", "Geri Assist", [["4AT", J("agudos:ag-delirium"), "Delirium"], ["Barthel", J("vgi:vgi-barthel"), "Actividades básicas"], ["Lawton y Katz", G("vgi-lawton"), "Independencia diaria"], ["ACB · Beers", J("vgi:vgi-acb"), "Fármacos de riesgo"], ["Renal geriátrico", G("vgi-renal"), "Filtrado en mayores"], ["Nota VGI", J("notas:"), "Para el expediente"]]],
    orl: ["Otorrino", "ORL Assist", [["HINTS", Q("urg-hints"), "Vértigo agudo"], ["Centor", Q("calc-centor"), "Faringoamigdalitis"], ["Epistaxis", Q("urg-epi"), "Conducta y banderas rojas"], ["House-Brackmann", Q("calc-bell"), "Parálisis facial"], ["Audiometría", Q("more-audio"), "Estudio de la audición"], ["Nota de consulta", Q("nota-ce"), "Para el expediente"]]],
    oftalmo: ["Oftalmología", "Oftalmo Assist", [["Ojo rojo", Q("rojo"), "Banderas rojas"], ["Trauma · OTS", Q("ots"), "Pronóstico visual"], ["Glaucoma agudo", Q("acg"), "Ángulo cerrado"], ["Pérdida visual", Q("pvs"), "Pérdida súbita"], ["Agudeza visual", Q("av"), "Registro por ojo"], ["Nota de consulta", Q("nota"), "Para el expediente"]]],
    derma: ["Dermatología", "Derma Assist", [["SCORTEN", Q("calc-scorten"), "Necrólisis epidérmica"], ["PASI", C("pasi"), "Psoriasis"], ["SCORAD", C("scorad"), "Dermatitis atópica"], ["ABCDE", C("abcde"), "Lesión pigmentada"], ["Corticoide y FTU", Q("calc-ctop"), "Potencia y cantidad"], ["Nota", Q("nota-ce"), "Para el expediente"]]],
    radio: ["Radiología", "Radio Assist", [["TI-RADS", Q("tirads"), "Nódulo tiroideo"], ["BI-RADS", Q("birads"), "Mama"], ["Lung-RADS", Q("lung"), "Tamizaje de pulmón"], ["Fleischner", Q("fleischner"), "Nódulo pulmonar incidental"], ["TFG y contraste", Q("tfg"), "Contraste yodado y riñón"], ["Rx de tórax", Q("rxtor"), "Lectura paso a paso"]]]
  };
  /* Dónde escribe cada app lo que mandas con «Enviar a nota»; en las demás es #nota-input */
  const CAMPO_NOTA = { psiq: ["nota-raw"], urg: ["note-hpi", "note-exam", "note-results", "note-plan"], anest: ["nota-editor"], radio: ["radio-informe-input"] };
  const ESTUDIO = {
    las5: ["Las 5 de hoy", "Cinco preguntas tipo ENARM", "../../diagnostico/", "enarm"],
    enarm: ["ENARM Assist", "Bloques de 10 y simulacros", "../enarm/", "enarm"],
    study: ["Resident Study", "Temas y videoclases", "../study/", "study"],
    ritmo: ["Ritmo", "Tus guardias y tu semana", "../ritmo/", "ritmo"],
    apps: ["Todas las apps", "Las 21, por especialidad", "../../?apps#sec-especialidades", ""]
  };
  /* Casos ficticios del Expediente de práctica (estudiantes) */
  const PRACTICA = [
    { practica: true, nombres: "Mateo", apellidos: "Caso de práctica 1", edad: 4, sexo: "M", peso: 16.5, talla: 102, alergiasClases: ["betalactamico_penicilina"] },
    { practica: true, nombres: "Karla", apellidos: "Caso de práctica 2", edad: 34, sexo: "F", peso: 71, talla: 160, embarazo: true },
    { practica: true, nombres: "Elena", apellidos: "Caso de práctica 3", edad: 78, sexo: "F", peso: 58, talla: 152 }
  ];

  const S = { base: null, abierta: false, pausa: false, armada: false, capas: [], escalones: 0, ignoraPop: 0, turno: Promise.resolve(), reg: { paso: 0, pintado: -1 }, oauth: null, accesos: null, abrirRespaldo: false, borradores: {}, consulta: null, ingreso: null, marcos: {}, orden: [], panel: null, firma: "", invitado: false, retomar: null, vuelve: null, auto: false, tGuarda: 0 };
  const PROVS = { google: "Google", apple: "Apple", microsoft: "Microsoft" };
  const $ = (id) => document.getElementById(id);
  const lee = (k) => { try { return localStorage.getItem(k); } catch (_) { return null; } };
  const pon = (k, v) => { try { localStorage.setItem(k, v); return true; } catch (_) { return false; } };
  const esc = (s) => S.base.esc(s);
  const ic = (id) => '<svg class="ic" aria-hidden="true"><use href="#' + id + '"/></svg>';
  const SIMBOLO = '<svg viewBox="0 0 245.05 328" aria-hidden="true"><path d="M55 118L55 22A22 22 0 0 1 99 22L99 118ZM55 188L55 298A22 22 0 0 0 99 298L99 188Z"/><path d="M112 19L150 19A78 78 0 0 1 150 175L42 175L42 231.28A50.5 50.5 0 0 1 50.5 131L150 131A34 34 0 0 0 150 63L112 63ZM112 189.29A126 126 0 0 1 190.52 233.01L239.9 291.86A22 22 0 0 1 206.2 320.14L156.82 261.29A82 82 0 0 0 112 234Z"/></svg>';
  const MARCA = '<div class="pr-marca">' + SIMBOLO + "Resident Assist</div>";
  const icono = (app) => '<img src="../' + app + '/icon.svg" alt="" width="40" height="40">';
  const norm = (s) => String(s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/\s+/g, " ").trim();

  /* ---------- Quién eres y qué especialidad usas ---------- */
  const activa = () => lee(K.activa) === "1";
  const rol = () => (ROLES[lee(K.rol)] ? lee(K.rol) : "general");
  const esEstudiante = () => rol() === "estudiante";
  const esp = () => { const e = lee(K.esp); if (ES[e]) return e; const p = S.base ? S.base.appPreferida() : "mg"; return ES[p] ? p : "mg"; };

  /* ---------- Textos ---------- */
  function saludo(h) { return h >= 5 && h < 12 ? "Buenos días" : h >= 12 && h < 19 ? "Buenas tardes" : "Buenas noches"; }
  /* «Dra. Sofía Márquez Ruiz» → «Dra. Márquez» · «Sofía Márquez» → «Sofía» */
  function nombreCorto(nombre) {
    const t = String(nombre || "").trim().replace(/\s+/g, " ");
    if (!t) return "";
    const m = /^(dra?|mtr[oa]|lic|m\.?\s?c)\b\.?\s*/i.exec(t), resto = (m ? t.slice(m[0].length) : t).split(" ").filter(Boolean);
    if (!resto.length) return t;
    if (!m) return resto[0];
    const titulo = /^dra/i.test(m[1]) ? "Dra." : /^dr/i.test(m[1]) ? "Dr." : m[0].trim();
    const i = resto.length >= 3 ? resto.length - 2 : resto.length - 1;
    let ini = i;
    while (ini > 1 && /^(de|del|la|las|los|san|santa)$/i.test(resto[ini - 1])) ini--;
    return titulo + " " + resto.slice(ini, i + 1).join(" ");
  }
  const iniciales = (p) => ((String(p.nombres || "").trim()[0] || "") + (String(p.apellidos || "").trim()[0] || "")).toUpperCase();
  const nombrePx = (p) => (String(p.nombres || "") + " " + String(p.apellidos || "")).trim();
  function edadPx(p) {
    const a = p.fechaNac ? 0 : Number(p.edad), m = p.fechaNac ? 0 : Number(p.edadMeses);
    if (a > 0) return a + (a === 1 ? " año" : " años");
    if (m > 0) return m + (m === 1 ? " mes" : " meses");
    const x = S.base ? S.base.edadMeses(p) : null;
    if (x === null || x === undefined || !Number.isFinite(x)) return "";
    return x >= 24 ? Math.floor(x / 12) + " años" : x + (x === 1 ? " mes" : " meses");
  }
  const tieneAlergia = (p) => (p.alergiasClases || []).length > 0 || !!String(p.alergiasTexto || "").trim();
  const alergiaPx = (p) => (tieneAlergia(p) ? "Alergia: " + S.base.alergiasTxt(p) : "");
  const datosPx = (p) => [edadPx(p), p.peso ? p.peso + " kg" : "", p.embarazo ? "embarazo" : "", p.practica && !esEstudiante() ? "práctica" : ""].filter(Boolean).join(" · ");
  /* Un caso ficticio lleva su marca en la ficha: aunque cambies de perfil, nunca se confunde con un paciente real */
  const tituloExp = () => (esEstudiante() && S.base.pacientes().every((p) => p.practica) ? "Expediente de práctica" : "Expediente");
  const dePractica = (id) => { const p = S.base.pacientes().find((x) => x.id === id); return !!(p && p.practica); };
  /* Lo que la app agregó a su nota desde que se abrió */
  function agregado(antes, ahora) {
    const a = String(antes || "").trim(), b = String(ahora || "").trim();
    if (!b || a === b) return "";
    return a && b.indexOf(a) === 0 ? b.slice(a.length).trim() : b;
  }
  const juntar = (a, b) => [String(a || "").trim(), String(b || "").trim()].filter(Boolean).join("\n");

  /* ¿Dónde está abierta? En iPhone, Safari y el ícono de inicio NO comparten datos (y Safari puede borrarlos si pasa una semana sin usarse);
     el navegador interno de Instagram, Facebook o TikTok también guarda aparte. Se avisa antes de registrarse, no después */
  function dondeEsta(ua, toques, instalada) {
    const red = /Instagram/i.test(ua) ? "Instagram" : /FBAN|FBAV|FB_IAB/.test(ua) ? "Facebook" : /musical_ly|Bytedance|TikTok/i.test(ua) ? "TikTok" : "";
    if (red) return red;
    return (/iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && toques > 1)) && !instalada ? "safari" : "";
  }
  const aqui = () => dondeEsta(navigator.userAgent, navigator.maxTouchPoints || 0, navigator.standalone === true || window.matchMedia("(display-mode: standalone)").matches);

  /* ---------- Guardia (Ritmo o TyO, vía RARitmo) ---------- */
  function guardiaTxt() {
    const R = window.RARitmo, B = S.base;
    if (!R || !R.guardiasDe) return "";
    try {
      const hoy = B.hoy();
      for (let i = 0; i < 15; i++) {
        const d = B.sumaDias(hoy, i), g = R.guardiasDe(d)[0];
        if (!g) continue;
        const hora = /^\d\d?:\d\d$/.test(g.ent || "") ? " a las " + g.ent.replace(/^0/, "") : "";
        return i === 0 ? "Hoy estás de guardia" : i === 1 ? "Guardia mañana" + hora : "Próxima guardia: " + B.fechaCorta(d);
      }
    } catch (_) {}
    return "";
  }

  /* ==================================================== Armado (una sola vez) */
  function arma() {
    if (S.armada) return;
    S.armada = true;
    const crea = (html) => { const t = document.createElement("template"); t.innerHTML = html.trim(); return t.content.firstChild; };
    document.body.prepend(crea('<svg class="hidden" aria-hidden="true"><symbol id="pr-i-lupa" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></symbol><symbol id="pr-i-libro" viewBox="0 0 24 24"><path d="M12 6c-2-1.6-5-2-8-2v14c3 0 6 .4 8 2 2-1.6 5-2 8-2V4c-3 0-6 .4-8 2zM12 6v14"/></symbol><symbol id="pr-i-mas" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol><symbol id="pr-i-chev" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></symbol><symbol id="pr-i-down" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></symbol><symbol id="pr-i-google" viewBox="0 0 24 24"><path fill="#4285F4" d="M23.49 12.27c0-.79-.07-1.54-.19-2.27H12v4.51h6.47a5.53 5.53 0 0 1-2.4 3.63v3.02h3.88c2.27-2.09 3.54-5.17 3.54-8.89Z"/><path fill="#34A853" d="M12 24c3.24 0 5.95-1.07 7.94-2.91l-3.88-3.02c-1.08.72-2.45 1.15-4.06 1.15-3.12 0-5.77-2.11-6.72-4.95H1.27v3.12A12 12 0 0 0 12 24Z"/><path fill="#FBBC05" d="M5.28 14.27A7.2 7.2 0 0 1 4.9 12c0-.79.14-1.56.38-2.27V6.61H1.27A12 12 0 0 0 0 12c0 1.94.46 3.77 1.27 5.39l4.01-3.12Z"/><path fill="#EA4335" d="M12 4.78c1.76 0 3.34.61 4.58 1.79l3.44-3.44C17.95 1.19 15.24 0 12 0 7.31 0 3.25 2.69 1.27 6.61l4.01 3.12C6.23 6.89 8.88 4.78 12 4.78Z"/></symbol><symbol id="pr-i-apple" viewBox="0 0 24 24"><path fill="currentColor" d="M16.37 12.64c-.02-2.28 1.86-3.38 1.94-3.43-1.06-1.55-2.71-1.76-3.29-1.78-1.4-.14-2.74.83-3.45.83-.72 0-1.82-.81-3-.79-1.54.02-2.96.9-3.75 2.28-1.6 2.78-.41 6.9 1.15 9.15.76 1.1 1.67 2.34 2.86 2.3 1.15-.05 1.59-.74 2.98-.74 1.39 0 1.79.74 3 .71 1.24-.02 2.02-1.12 2.77-2.22.88-1.28 1.24-2.52 1.26-2.58-.03-.01-2.44-.94-2.47-3.73ZM14.12 5.95c.63-.77 1.06-1.84.94-2.91-.91.04-2.02.61-2.67 1.37-.58.67-1.1 1.76-.96 2.81 1.02.08 2.06-.51 2.69-1.27Z"/></symbol><symbol id="pr-i-microsoft" viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="9.8" height="9.8" fill="#F25022"/><rect x="12.7" y="1.5" width="9.8" height="9.8" fill="#7FBA00"/><rect x="1.5" y="12.7" width="9.8" height="9.8" fill="#00A4EF"/><rect x="12.7" y="12.7" width="9.8" height="9.8" fill="#FFB900"/></symbol></svg>'));
    document.querySelector(".app-header-in").prepend(crea('<div class="pr-cab" id="pr-cab"></div>'));
    const inicio = $("tab-inicio");
    inicio.prepend(crea('<div class="pr-ini" id="pr-inicio"></div>'));
    inicio.prepend(crea('<div class="pr-registro" id="pr-registro"></div>'));
    const main = document.querySelector("main");
    main.append(crea('<section class="tab-pane" id="tab-estudio" aria-label="Estudio"><div class="pr-pane" id="pr-estudio"></div></section>'));
    main.append(crea('<section class="tab-pane" id="tab-mas" aria-label="Más"><div class="pr-pane" id="pr-mas"></div></section>'));
    const nav = crea('<nav class="nav-bar pr-nav" id="pr-nav" aria-label="Navegación principal"></nav>');
    document.querySelector(".nav-bar").after(nav);
    document.body.append(
      crea('<button type="button" class="pr-fab no-print" id="pr-fab-ingreso" data-pr="ingreso" aria-label="Nuevo ingreso" title="Nuevo ingreso" aria-haspopup="dialog" aria-controls="pr-ingreso"><svg class="ic" aria-hidden="true"><use href="#i-plus"/></svg></button>'),
      crea('<div class="pr-capa" id="pr-consulta" role="dialog" aria-modal="true" aria-label="Consulta"></div>'),
      crea('<div class="pr-capa" id="pr-ingreso" role="dialog" aria-modal="true" aria-label="Nuevo ingreso"></div>'),
      crea('<div class="pr-capa" id="pr-panel" role="dialog" aria-modal="true" aria-label="App de tu especialidad"><div class="pr-tira" id="pr-p-tira"></div><div class="pr-marcos" id="pr-marcos"></div></div>'),
      crea('<div class="pr-velo" id="pr-velo"><div class="pr-hoja" id="pr-hoja" role="dialog" aria-modal="true" aria-label="Opciones" tabindex="-1"></div></div>')
    );
    $("pr-velo").addEventListener("click", (e) => { if (e.target === $("pr-velo")) cierra("hoja"); });
    document.addEventListener("click", alToque);
    document.addEventListener("keydown", (e) => {
      if (e.key !== "Escape" || !S.capas.length || document.querySelector(".modal-backdrop.open")) return;
      e.preventDefault(); cierra(S.capas[S.capas.length - 1].n);
    });
    window.addEventListener("popstate", () => {
      if (S.ignoraPop > 0) { S.ignoraPop--; return; }
      if (S.escalones > 0) S.escalones--;
      if (S.capas.length) cierra(S.capas[S.capas.length - 1].n);
    });
    /* El Expediente de siempre también se cierra con «atrás» */
    const ex = $("modal-expediente");
    new MutationObserver(() => {
      const o = ex.classList.contains("open");
      if (o && activa() && !enCapa("exp")) { S.capas.push({ n: "exp", foco: null }); capasListas(); } else if (!o && enCapa("exp")) cierra("exp");
    }).observe(ex, { attributes: true, attributeFilter: ["class"] });
    window.addEventListener("load", () => { S.firma = ""; pinta(); }); /* RARitmo llega con defer: ya se puede decir la guardia */
    document.addEventListener("visibilitychange", () => { if (document.hidden) guardaYa(); });
    window.addEventListener("pagehide", guardaYa);
    window.addEventListener("online", reintenta);
    setInterval(() => { if (S.abierta && Object.keys(S.marcos).some((k) => enUso(S.marcos[k]))) S.base.actividad(); }, 20000);
    if (window.visualViewport) window.visualViewport.addEventListener("resize", () => { clearTimeout(S.tTeclado); S.tTeclado = setTimeout(() => { Object.keys(S.marcos).forEach((k) => { if (S.marcos[k].listo) muesca(S.marcos[k]); }); campoALaVista(); }, 120); });
  }
  /* El consultorio completo de siempre se acomoda en Pacientes y en «Más»; ningún id cambia */
  function acomoda() {
    if ($("pr-px-completo")) return;
    const d = document.createElement("details");
    d.id = "pr-px-completo"; d.innerHTML = "<summary>Alta completa, edición y documentos</summary>";
    $("px-workspace").before(d); d.append($("px-workspace"));
    $("btn-px-new").addEventListener("click", () => { if (!d.open) { d.open = true; setTimeout(() => d.scrollIntoView({ block: "start" }), 0); } }); /* «Nuevo paciente» desde el Hub */
    const p = document.createElement("div"); p.className = "pr-pane"; p.id = "pr-pacientes";
    $("tab-pacientes").prepend(p);
    const m = document.createElement("details");
    m.id = "pr-mas-todo"; m.innerHTML = "<summary></summary>";
    $("tab-mas").append(m); m.append($("vault-open-dash"));
    const b = document.createElement("button");
    b.type = "button"; b.className = "btn btn-secondary btn-sm"; b.id = "pr-exp-editar"; b.textContent = "Editar datos";
    b.addEventListener("click", () => { S.base.cerrarExpediente(); S.base.editarPaciente(S.base.expediente()); ve("pacientes"); d.open = true; d.scrollIntoView({ block: "start" }); });
    $("btn-exp-atender").after(b);
  }

  /* Si la agregas a tu pantalla de inicio, queda como «Resident Assist» con su símbolo; en la vista clásica, como Recetario */
  function deCasa(si) {
    if (S.casa === si) return;
    S.casa = si;
    [['link[rel="manifest"]', "href", "../../manifest.json"], ['link[rel="apple-touch-icon"]', "href", "../../icon-180.png"], ['meta[name="apple-mobile-web-app-title"]', "content", "Resident Assist"]].forEach((x) => {
      const e = document.querySelector(x[0]);
      if (!e) return;
      if (!e.dataset.pr0) e.dataset.pr0 = e.getAttribute(x[1]);
      e.setAttribute(x[1], si ? x[2] : e.dataset.pr0);
    });
    if (!S.titulo) S.titulo = document.title;
    document.title = si ? "Resident Assist" : S.titulo;
  }

  /* ==================================================== Pintado: lo llama renderAll() */
  function pinta() {
    const B = S.base;
    if (!B || S.pausa) return;
    const cuenta = B.hayCuenta(), ab = B.abierta(), on = activa() && cuenta, reg = !cuenta && lee(K.activa) !== "0", cl = document.body.classList;
    cl.toggle("pr-reg", reg); cl.toggle("pr-on", on); cl.toggle("pr-abierta", on && ab); cl.toggle("pr-estudiante", on && esEstudiante());
    document.documentElement.dataset.pr = "lista";
    deCasa(reg || on);
    if (reg) { $("pr-cab").innerHTML = MARCA; pintaRegistro(); return; }
    if (!on) {
      if (ab && lee(K.activa) === null && lee(K.invitada) !== "1" && !S.invitado && !B.hayPendiente()) { S.invitado = true; setTimeout(invita, 500); }
      if (cuenta && !$("pr-activar")) {
        const d = document.createElement("div");
        d.className = "card"; d.id = "pr-activar";
        d.innerHTML = '<div class="sec-head"><h3>Página principal</h3></div><p class="muted">Tu expediente y la app de tu especialidad en una sola pantalla.</p><button type="button" class="btn btn-secondary" data-pr="activar">Activarla</button>';
        $("tab-perfil").append(d);
      }
      return;
    }
    acomoda();
    const at = $("btn-exp-atender");
    if (at) { at.classList.add("btn-primary"); at.classList.remove("btn-secondary"); }
    if (ab !== S.abierta) { S.abierta = ab; if (ab) alAbrir(); else alCerrar(); }
    if (!ab) { $("pr-cab").innerHTML = MARCA; return; }
    pintaCab(); pintaNav(); pintaInicio(); pintaPacientes(); pintaEstudio(); pintaMas();
    if (S.consulta && enCapa("consulta")) pintaTira();
  }
  function pintaCab() {
    const e = ES[esp()], m = S.base.medico(), n = String(m.nombre || "").replace(/^(dra?|mtr[oa]|lic)\b\.?\s*/i, "").split(/\s+/).filter(Boolean);
    const av = ((n[0] || "")[0] || "") + ((n.length > 2 ? n[n.length - 2] : n[1] || "")[0] || "");
    $("pr-cab").innerHTML = chipEsp(esp(), esEstudiante() ? "Tu rotación · Cambiar" : "Cambiar especialidad", "Cambiar de especialidad. Ahora: " + e[0]) +
      '<button type="button" class="pr-ava" data-pr="perfil" aria-label="Tu perfil">' + (av ? esc(av.toUpperCase()) : ic("i-user")) + "</button>";
  }
  const chipEsp = (id, sub, etiqueta) => '<button type="button" class="pr-esp" data-pr="cambiar" aria-label="' + esc(etiqueta) + '">' + icono(id) + "<span><b>" + ES[id][0] + "</b>" + (sub ? "<small>" + sub + "</small>" : "") + '</span><span class="pr-esp-dn" aria-hidden="true">' + ic("pr-i-down") + "</span></button>";
  function pintaNav() {
    const f = esp(), corto = ES[f][1].replace(" Assist", "");
    if ($("pr-nav").dataset.f === f) return;
    $("pr-nav").dataset.f = f;
    const act = (document.querySelector(".tab-pane.active") || {}).id || "tab-inicio";
    const b = (tab, icn, txt) => '<button type="button" class="nav-btn' + (act === "tab-" + tab ? " active" : "") + '" data-tab="' + tab + '" data-pr="tab">' + icn + txt + "</button>";
    $("pr-nav").innerHTML = '<div class="pr-nav-brand" aria-hidden="true">' + SIMBOLO + '<span><b>Resident Assist</b><small>Tu página principal</small></span></div>' +
      b("inicio", ic("i-home"), "Inicio") + b("pacientes", ic("i-users"), "Pacientes") +
      '<button type="button" class="nav-btn" data-pr="app">' + icono(f) + esc(corto) + "</button>" + b("estudio", ic("pr-i-libro"), "Estudio") + b("mas", ic("pr-i-mas"), "Más") +
      '<div class="pr-nav-foot" aria-hidden="true">Cifrado local · Sin internet</div>';
  }
  function ve(tab) {
    S.base.setTab(tab);
    window.scrollTo(0, 0);
    if (/^(receta|historial|perfil)$/.test(tab)) { const m = document.querySelector('#pr-nav [data-tab="mas"]'); if (m) m.classList.add("active"); }
  }

  /* ---------- Inicio ---------- */
  const herrHtml = (id, chica) => '<div class="pr-herr' + (chica ? " pr-herr-sm" : "") + '">' + ES[id][2].map((h, i) => '<button type="button" data-pr="herr" data-i="' + i + '"><span>' + h[0] + (chica ? "" : "<small>" + h[2] + "</small>") + '</span><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>").join("") + "</div>";
  function appCardHtml(id) {
    const sub = esEstudiante() ? "Tu rotación · escalas y notas de práctica" : "Escalas, protocolos y notas de " + ES[id][0];
    return '<button type="button" class="pr-app-card" data-pr="app">' + icono(id) + "<div><b>Abrir " + ES[id][1] + '</b><span class="pr-l2">' + sub + '</span></div><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>";
  }
  function guiaInicioHtml(id) {
    if (lee(K.guia) === "1") return "";
    if (!esEstudiante() && S.base.pacientes().some((p) => !p.practica)) return "";
    const pasos = esEstudiante()
      ? ["<b>Haz las 5 de hoy.</b> Cinco preguntas tipo ENARM.", "<b>Practica con un caso.</b> Toca a Mateo, Karla o Elena: son ficticios.", "<b>Abre " + ES[id][1] + ".</b> Ahí están las escalas de tu rotación; arriba la cambias."]
      : ["<b>Abre " + ES[id][1] + ".</b> Ahí están tus escalas y protocolos. Arriba cambias de especialidad.", "<b>Toca «Nueva consulta».</b> Registra al paciente: su edad, su peso y sus alergias pasan solos a " + ES[id][1] + ".", "<b>Guarda tu nota.</b> Queda en su expediente y desde ahí puedes recetar."];
    return '<div class="pr-guia" id="pr-guia"><div class="pr-guia-top"><b>Primeros pasos</b><button type="button" class="btn btn-secondary btn-sm" data-pr="guia-ok">Entendido</button></div><ol class="pr-guia-lista">' + pasos.map((p, i) => '<li><span class="pr-num" aria-hidden="true">' + (i + 1) + "</span><span>" + p + "</span></li>").join("") + "</ol>" + (esEstudiante() ? "" : '<button type="button" class="btn btn-secondary" data-pr="probar">Probar con un paciente ficticio</button>') + "</div>";
  }
  /* Un caso ficticio para conocer la consulta sin capturar a nadie: va marcado en su ficha, en su nota y en sus PDF */
  async function probar() {
    const B = S.base, i = esp() === "pedi" ? 0 : esp() === "gyo" ? 1 : 2;
    try { if (!B.pacientes().some((p) => p.practica)) await B.sembrar([PRACTICA[i]]); } catch (e) { B.toast((e && e.message) || "No se pudo abrir."); return; }
    const p = B.pacientes().find((x) => x.practica);
    if (p && atender(p.id)) B.toast("Paciente ficticio: prueba lo que quieras.");
  }
  function hojaGuia() {
    const e = ES[esp()];
    hoja('<h2 class="pr-h2">Cómo funciona esta página</h2><p class="pr-mut">Todo lo que usas en guardia y consultorio, en un solo lugar y sin internet.</p><ol class="pr-guia-lista pr-guia-hoja">' +
      '<li><span class="pr-num" aria-hidden="true">1</span><span><b>Tu especialidad:</b> toca «Abrir ' + e[1] + '» en Inicio, o su ícono al centro de la barra de abajo. Arriba cambias de especialidad cuando quieras.</span></li>' +
      '<li><span class="pr-num" aria-hidden="true">2</span><span><b>Tus pacientes:</b> con «Nueva consulta» registras a uno o eliges a otro. Sus datos pasan solos a ' + e[1] + ', y lo que ahí mandes «a nota» regresa a su consulta.</span></li>' +
      '<li><span class="pr-num" aria-hidden="true">3</span><span><b>¿No encuentras algo?</b> Búscalo por el problema, por ejemplo «trombosis» o «apendicitis». Lo demás está en «Más».</span></li>' +
      '<li><span class="pr-num" aria-hidden="true">4</span><span><b>Tu información:</b> queda cifrada en este teléfono, con tu PIN. Para pasarla a otro, guarda tu respaldo en «Más» → «Todo el Recetario».</span></li></ol>' +
      '<button type="button" class="btn btn-primary pr-cta" data-pr="hoja-cerrar" style="margin-top:6px">Listo</button>');
  }
  function filaPx(p, hora, l2) {
    const al = alergiaPx(p), seg = al || l2 || "Sin consultas todavía", dt = datosPx(p);
    return '<button type="button" class="pr-fila" data-pr="px" data-id="' + esc(p.id) + '">' + (hora ? '<span class="pr-hora">' + esc(hora) + "</span>" : '<span class="pr-ini-px" aria-hidden="true">' + esc(iniciales(p)) + "</span>") +
      "<div><b>" + esc(nombrePx(p)) + "</b>" + (dt ? " <span>" + esc(dt) + "</span>" : "") + '<span class="pr-l2' + (al ? " pr-alerta" : "") + '">' + esc(seg) + '</span></div><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>";
  }
  function listaPx(n) {
    const L = S.base.recientes(n);
    return L.length ? '<div class="pr-lista">' + L.map((x) => filaPx(x.p, "", x.dx)).join("") + "</div>" : "";
  }
  function pendientesHtml() {
    const B = S.base, sinPin = B.sinPin() ? '<div class="pr-aviso"><div><b>Crea tu PIN</b><span class="pr-l2 pr-mut pr-chico">Para entrar rápido en este teléfono</span></div><button type="button" class="btn btn-secondary btn-sm" data-pr="pin">Crear</button></div>' : "", L = Object.keys(S.borradores).map((id) => B.pacientes().find((p) => p.id === id)).filter(Boolean);
    const llego = B.pendiente() ? '<div class="pr-aviso"><div><b>Llegó algo de tu especialidad</b><span class="pr-l2 pr-mut pr-chico">Revísalo antes de 10 minutos y guárdalo</span></div><button type="button" class="btn btn-secondary btn-sm" data-pr="recibir">Abrir</button></div>' : "";
    return llego + sinPin + L.map((p) => '<div class="pr-aviso"><div><b>Consulta sin guardar</b><span class="pr-l2 pr-mut pr-chico">' + esc(nombrePx(p)) + '</span></div><button type="button" class="btn btn-secondary btn-sm" data-pr="seguir" data-id="' + esc(p.id) + '">Continuar</button></div>').join("");
  }
  function pintaInicio() {
    const B = S.base, r = rol(), e = esp(), nom = nombreCorto(B.medico().nombre), h = new Date().getHours(), guia = guiaInicioHtml(e);
    let top = "", izq = "", der = "";
    if (r === "estudiante") {
      const pila = String(B.medico().nombre || "").replace(/^(dra?|lic)\b\.?\s*/i, "").split(" ")[0];
      top = '<div class="pr-ini-top"><div class="pr-greet"><h2 class="pr-h2">Hola' + (pila ? ", " + esc(pila) : "") + ".</h2></div></div>";
      izq = '<div class="pr-hero-act"><button type="button" class="btn btn-primary pr-cta" data-pr="pag" data-k="las5">Haz las 5 de hoy</button>' + appCardHtml(e) + "</div>" + guia + pendientesHtml() +
        '<div class="pr-sec"><h3 class="pr-h3">' + tituloExp() + '</h3><button type="button" class="pr-liga" data-pr="tab" data-tab="pacientes">Ver todos</button></div>' + (listaPx(3) || vacio()) +
        '<p class="pr-mut pr-chico">Casos ficticios para practicar tu historia clínica y tu nota. No captures pacientes reales.</p>';
      der = '<div class="pr-side-box"><div class="pr-sec"><h3 class="pr-h3">Para estudiar ' + ES[e][0] + '</h3></div><div class="pr-herr"><button type="button" data-pr="pag" data-k="enarm"><span>ENARM: bloque de 10</span><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + '</span></button><button type="button" data-pr="pag" data-k="study"><span>Temas y videoclases</span><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button></div></div>";
    } else {
      const citas = r === "general" ? B.citasHoy() : [], g = r === "residente" ? guardiaTxt() : "", hayPx = B.pacientes().length > 0;
      top = '<div class="pr-ini-top"><div class="pr-greet"><h2 class="pr-h2">' + saludo(h) + (nom ? ", " + esc(nom) : "") + "</h2>" +
        (r === "residente" ? '<button type="button" class="pr-guardia-pill" data-pr="pag" data-k="ritmo">' + ic("i-cal") + "<span>" + esc(g || "Agrega tus guardias") + '</span><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>" : "") +
        '</div><button type="button" class="pr-busca" data-pr="buscar">' + ic("pr-i-lupa") + "Paciente, problema o medicamento</button></div>";
      izq = '<div class="pr-hero-act"><button type="button" class="btn btn-primary pr-cta" data-pr="nueva">Nueva consulta</button>' + appCardHtml(e) + "</div>" + guia + pendientesHtml();
      if (r === "general") izq += '<div class="pr-sec"><h3 class="pr-h3">Hoy</h3><button type="button" class="pr-liga" data-pr="agenda">Ver agenda</button></div>';
      if (r === "general" && citas.length) izq += '<div class="pr-lista">' + citas.slice(0, 8).map((c) => {
        const p = B.pacientes().find((y) => y.id === c.pacienteId);
        return p ? filaPx(p, c.hora, c.motivo || "Consulta") : '<button type="button" class="pr-fila" data-pr="cita" data-id="' + esc(c.id) + '"><span class="pr-hora">' + esc(c.hora) + "</span><div><b>" + esc(B.nombreCita(c)) + '</b><span class="pr-l2">' + esc(c.motivo || "Consulta") + "</span></div></button>";
      }).join("") + "</div>";
      else if (r === "general") izq += '<p class="pr-mut">No tienes citas para hoy.</p>';
      if ((r === "residente" || !citas.length) && (hayPx || !guia)) izq += '<div class="pr-sec"><h3 class="pr-h3">' + (r === "residente" ? "Tus pacientes" : "Pacientes recientes") + "</h3>" + (hayPx ? '<button type="button" class="pr-liga" data-pr="tab" data-tab="pacientes">Ver todos</button>' : "") + "</div>" + (listaPx(r === "residente" ? 6 : 4) || vacio());
    }
    der += '<div class="pr-side-box"><div class="pr-sec"><h3 class="pr-h3">En ' + ES[e][1] + '</h3><button type="button" class="pr-liga" data-pr="app">Abrir completa</button></div>' + herrHtml(e) + "</div>";
    const x = top + '<div class="pr-ini-grid"><div class="pr-ini-main">' + izq + '</div><div class="pr-ini-side">' + der + "</div></div>";
    if (x !== S.firma) { S.firma = x; $("pr-inicio").innerHTML = x; }
  }
  const vacio = () => '<div class="pr-lista"><p class="pr-vacio pr-mut">' + (esEstudiante() ? "Aquí van tus casos de práctica." : "Aquí van a aparecer tus pacientes. Toca «Nueva consulta» para registrar al primero.") + "</p></div>";

  function pintaPacientes() {
    const host = $("pr-pacientes"), B = S.base;
    if (!host) return;
    if (!host.firstChild) {
      host.innerHTML = '<div class="pr-px-bar"><div class="pr-sec" style="margin-top:0"><h2 class="pr-h2" id="pr-px-t"></h2><button type="button" class="btn btn-secondary btn-sm" data-pr="nuevo">' + ic("i-plus") + ' Paciente</button></div><div class="pr-search-wrap">' + ic("pr-i-lupa") + '<input type="text" id="pr-px-q" placeholder="Buscar paciente" aria-label="Buscar paciente" autocomplete="off"></div></div><div id="pr-px-l"></div>';
      $("pr-px-q").addEventListener("input", pintaPacientes);
    }
    $("pr-px-t").textContent = tituloExp();
    const t = norm($("pr-px-q").value), L = B.recientes(9999).filter((x) => !t || norm(nombrePx(x.p)).includes(t));
    $("pr-px-l").innerHTML = L.length ? '<div class="pr-lista">' + L.slice(0, 200).map((x) => filaPx(x.p, "", x.dx)).join("") + "</div>" : t ? '<p class="pr-mut">Nadie coincide con «' + esc($("pr-px-q").value.trim()) + "».</p>" : vacio();
  }
  function pintaEstudio() {
    const h = $("pr-estudio");
    if (h.dataset.f === esp()) return;
    h.dataset.f = esp();
    const fila = (k, sub) => '<button type="button" class="pr-fila" data-pr="pag" data-k="' + k + '">' + icono(ESTUDIO[k][3]) + "<div><b>" + ESTUDIO[k][0] + '</b><span class="pr-l2">' + sub + '</span></div><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>";
    h.innerHTML = '<h2 class="pr-h2">Estudio</h2><div class="pr-est-grid"><div class="pr-est-hero"><h3 class="pr-h3">Las 5 de hoy</h3><p class="pr-mut">Cinco preguntas tipo ENARM con explicación inmediata, listas en menos de 3 minutos.</p><button type="button" class="btn btn-primary pr-cta" data-pr="pag" data-k="las5">Haz las 5 de hoy</button></div><div class="pr-lista">' +
      fila("enarm", ESTUDIO.enarm[1]) + fila("study", "Temas y videoclases de " + ES[esp()][0]) + fila("ritmo", ESTUDIO.ritmo[1]) + "</div></div>";
  }
  function pintaMas() {
    const r = rol(), claro = !document.body.classList.contains("dark"), cn = S.base.cuentaNube ? S.base.cuentaNube() : null, f = r + claro + (cn ? cn.email : ""), h = $("pr-mas");
    if (h.dataset.f === f) return;
    h.dataset.f = f;
    $("pr-mas-todo").firstChild.textContent = r === "estudiante" ? "Historia clínica, respaldo y seguridad" : "Todo el Recetario: documentos, respaldo y seguridad";
    const fila = (a, icn, t, s) => '<button type="button" class="pr-fila" ' + a + '><span class="pr-ini-px">' + ic(icn) + "</span><div><b>" + t + "</b>" + (s ? '<span class="pr-l2">' + s + "</span>" : "") + '</div><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>";
    const nubeSub = cn ? ((PROVS[cn.provider] || "Correo") + " · " + esc(cn.email)) : "";
    h.innerHTML = '<h2 class="pr-h2">Más</h2><div class="pr-mas-grid"><div class="pr-lista">' +
      (r === "estudiante" ? "" : fila('data-pr="tab" data-tab="receta"', "i-rx", "Nueva receta", "Catálogo, plantillas y PDF") + fila('data-pr="tab" data-tab="historial"', "i-hist", "Recetas y documentos", "Todo lo que has emitido") + fila('data-pr="agenda"', "i-cal", "Agenda", "") + fila('data-pr="caja"', "i-pdf", "Caja del consultorio", "")) +
      fila('data-pr="pag" data-k="apps"', "i-home", "Todas las apps", "Las 21, por especialidad") + '</div><div class="pr-lista">' +
      fila('data-pr="perfil"', "i-user", "Mi perfil", nubeSub || (r === "estudiante" ? "Nombre y cédula" : "Datos, firma, papel y pruebas")) + fila('data-pr="quien-soy"', "i-users", "Quién soy", ROLES[r][0]) +
      fila('data-pr="guia"', "pr-i-libro", "Cómo funciona esta página", "Guía rápida en 3 pasos") +
      fila('data-pr="tema"', "i-sun", claro ? "Usar tema oscuro" : "Usar tema claro", "") + fila('data-pr="cerrar"', "i-lock", "Cerrar sesión", "") + "</div></div>";
  }

  /* ==================================================== Capas y botón «atrás» del teléfono */
  const EL = { consulta: "pr-consulta", ingreso: "pr-ingreso", panel: "pr-panel", hoja: "pr-velo", exp: "modal-expediente" };
  const enCapa = (n) => S.capas.some((c) => c.n === n);
  function abre(n) {
    if (enCapa(n)) return;
    S.capas.push({ n, foco: document.activeElement });
    $(EL[n]).classList.add("abierta");
    capasListas();
    const b = n === "hoja" ? null : $(EL[n]).querySelector("button");
    if (b) b.focus({ preventScroll: true });
  }
  function cierra(n) {
    const i = S.capas.findIndex((c) => c.n === n);
    if (i < 0) return;
    if (n === "panel") cerrandoPanel();
    if (n === "consulta") guardaYa();
    if (n === "ingreso" && $("pr-ni-form")) S.ingreso = leeIngreso();
    const c = S.capas.splice(i, 1)[0];
    $(EL[n]).classList.remove(n === "exp" ? "open" : "abierta");
    if (n === "hoja") $("pr-hoja").innerHTML = "";
    if (n === "consulta") S.consulta = null;
    capasListas();
    if (c.foco && c.foco.isConnected) { try { c.foco.focus({ preventScroll: true }); } catch (_) {} }
    if (n !== "hoja") { S.firma = ""; pinta(); }
  }
  function capasListas() {
    const hay = S.capas.length > 0, alta = hay ? S.capas[S.capas.length - 1].n : "";
    document.body.classList.toggle("pr-con-capa", hay);
    document.querySelectorAll(".app-header, main, .nav-bar, #pr-fab-ingreso").forEach((e) => { e.inert = hay; });
    ["consulta", "ingreso", "panel"].forEach((n) => { $(EL[n]).inert = enCapa(n) ? alta !== n : true; });
    document.body.style.overflow = S.capas.some((c) => c.n !== "exp") ? "hidden" : "";
    clearTimeout(S.tHist); S.tHist = setTimeout(ajustaAtras, 0);
  }
  /* Tantos escalones en el historial como capas abiertas. Si una app adentro agregó los suyos, no se retrocede sobre ellos */
  function ajustaAtras() {
    let falta = S.capas.length - S.escalones;
    try {
      if (falta > 0) { while (falta-- > 0) { S.escalones++; history.pushState({ pr: S.escalones }, ""); } S.largo = history.length; }
      else if (falta < 0) { S.escalones = S.capas.length; if (history.length === S.largo && history.state && history.state.pr) { S.ignoraPop++; history.go(falta); } }
    } catch (_) {}
  }
  function hoja(html, alMontar) {
    $("pr-hoja").innerHTML = html;
    const h2 = $("pr-hoja").querySelector(".pr-h2");
    if (h2 && !h2.parentElement.classList.contains("pr-hoja-head")) {
      const head = document.createElement("div");
      head.className = "pr-hoja-head";
      h2.before(head);
      head.append(h2);
      const x = document.createElement("button");
      x.type = "button"; x.className = "pr-hoja-x"; x.dataset.pr = "hoja-cerrar"; x.setAttribute("aria-label", "Cerrar");
      x.innerHTML = ic("i-x");
      head.append(x);
    }
    $("pr-hoja").setAttribute("aria-label", h2 ? h2.textContent : "Opciones");
    abre("hoja");
    $("pr-hoja").scrollTop = 0;
    if (alMontar) alMontar($("pr-hoja"));
    const f = $("pr-hoja").querySelector("[data-foco]");
    if (f) f.focus({ preventScroll: true }); else $("pr-hoja").focus({ preventScroll: true });
  }

  /* ==================================================== Registro */
  const rejilla = (id, sel) => '<div class="pr-rej">' + Object.keys(ES).map((e) => '<button type="button" data-pr="' + id + '" data-e="' + e + '" aria-pressed="' + (e === sel) + '">' + icono(e) + ES[e][0] + "</button>").join("") + "</div>";
  const rolesHtml = (sel) => Object.keys(ROLES).map((r) => '<button type="button" class="pr-rol" data-pr="rol" data-r="' + r + '" aria-pressed="' + (r === sel) + '"><div><b>' + ROLES[r][0] + '</b><span class="pr-mut">' + ROLES[r][1] + '</span></div><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>").join("");
  function avisoLugar() {
    const l = aqui();
    if (!l) return "";
    return '<div class="pr-extra pr-lugar">' + (l === "safari" ? "<b>En iPhone, primero ponla en tu pantalla de inicio</b>\nToca Compartir y luego «Agregar a inicio». Ábrela desde el ícono y regístrate ahí: lo que guardas en Safari no pasa al ícono."
      : "<b>Ábrela en tu navegador</b>\nEstás dentro de " + l + " y lo que registres aquí se puede perder. Toca los tres puntos y elige abrir en el navegador.") + "</div>";
  }
  function oauthHtml() {
    const cn = S.base.cuentaNube ? S.base.cuentaNube() : null;
    const av = S.oauth && S.oauth.msg ? '<div class="pr-oauth-msg ' + esc(S.oauth.kind || "") + '" role="status">' + esc(S.oauth.msg) + "</div>" : "";
    if (cn && cn.email) {
      return av + '<div class="pr-oauth-msg ok" role="status">Conectado con ' + esc(PROVS[cn.provider] || "tu cuenta") + " · " + esc(cn.email) + ". Elige tu perfil para terminar.</div>";
    }
    return av;
  }
  /* v1.73 · Google, Apple, Microsoft y correo salen solo si la nube confirma que funcionan (RACloud.accesos): antes llevaban a una pantalla en blanco */
  function otrosAccesosHtml() {
    const a = S.accesos || {}, cn = S.base.cuentaNube ? S.base.cuentaNube() : null, L = cn && cn.email ? [] : Object.keys(PROVS).filter((p) => a[p]);
    const b = (p) => '<button type="button" class="pr-oauth-btn" data-pr="oauth" data-prov="' + p + '"><svg aria-hidden="true"><use href="#pr-i-' + p + '"/></svg><span>Continuar con ' + PROVS[p] + "</span></button>";
    return L.length ? '<div class="pr-sep">o entra con</div><div class="pr-oauth" aria-label="Entrar con ' + L.map((p) => PROVS[p]).join(", ") + '">' + L.map(b).join("") + "</div>" : "";
  }
  /* v1.73 · La app que se pidió antes de tener cuenta (la puerta de cada app y /acceso/ la dejan anotada en esta pestaña) */
  function destino(quitar) {
    let d = "";
    try { d = sessionStorage.getItem("ra_v1_post_auth_next") || ""; if (quitar) sessionStorage.removeItem("ra_v1_post_auth_next"); } catch (_) {}
    return destinoValido(d) ? d : "";
  }
  function destinoValido(d) { return /^\/apps\/[a-z0-9]{2,12}\/(?:[?#][A-Za-z0-9_=&%.\/-]{0,120})?$/.test(d) && !/^\/apps\/receta\//.test(d); }
  const espDestino = () => { const m = /^\/apps\/([a-z0-9]+)\//.exec(destino()); return m && ES[m[1]] ? m[1] : ""; };
  function pintaRegistro() {
    const p = S.reg.paso, h = $("pr-registro"), cn = S.base.cuentaNube ? S.base.cuentaNube() : null;
    const ac = S.accesos || {}, claveP = String(p) + "|" + (S.oauth ? S.oauth.msg : "") + "|" + (cn ? cn.email : "") + "|" + (p ? "" : Object.keys(ac).filter((k) => ac[k]).join());
    if (S.reg.pintado === claveP) return;
    S.reg.pintado = claveP;
    const pasos = '<div class="pr-pasos" role="img" aria-label="Paso ' + (p + 1) + ' de 3">' + [0, 1, 2].map((i) => '<i class="' + (i <= p ? "ya" : "") + '"></i>').join("") + "</div>";
    const atras = p ? '<button type="button" class="btn btn-secondary btn-sm pr-atras" data-pr="reg-atras">' + ic("i-back") + " Atrás</button>" : "";
    if (p === 0) h.innerHTML = "<div>" + pasos + '<h2 class="pr-h2">¿Quién eres?</h2><p class="pr-mut" style="margin-top:8px">Con esto armamos tu página principal. La puedes cambiar después.</p>' + avisoLugar() + oauthHtml() + rolesHtml("") + otrosAccesosHtml() + '<div class="pr-ligas"><button type="button" class="pr-liga" data-pr="respaldo">Ya tengo cuenta: recuperarla con mi respaldo</button>' + (ac.correo ? '<a class="pr-liga" href="../../acceso/?modo=login">Entrar con mi correo</a>' : "") + "</div></div>";
    else if (p === 1) h.innerHTML = "<div>" + pasos + atras + '<h2 class="pr-h2" style="margin-top:16px">' + (rol() === "estudiante" ? "¿Qué estás rotando?" : rol() === "residente" ? "¿Cuál es tu especialidad?" : "¿Con qué especialidad empiezas?") + '</h2><p class="pr-mut" style="margin-top:8px">Es la app que abrirás desde tu inicio. Puedes cambiar cuando quieras.</p>' + rejilla("reg-esp", lee(K.esp)) + "</div>";
    else {
      const m = S.base.medico(), nomIni = m.nombre || (cn && cn.name) || "";
      const subPin = cn && cn.email ? ("Conectado con " + (PROVS[cn.provider] || "tu cuenta") + " (" + cn.email + "). Crea un PIN de 6 dígitos para cifrar tu expediente en este equipo.") : "Tu expediente queda cifrado solo en este equipo con tu PIN de 6 dígitos.";
      h.innerHTML = "<div>" + pasos + atras + '<h2 class="pr-h2" style="margin-top:16px">Tu nombre y tu PIN</h2><p class="pr-mut" style="margin-top:8px">' + esc(subPin) + '</p><form id="pr-alta" autocomplete="off">' +
        '<label class="pr-campo"><span>Tu nombre</span><input type="text" id="pr-r-nombre" autocomplete="name" placeholder="' + (rol() === "estudiante" ? "Sofía Márquez" : "Dra. Sofía Márquez") + '" value="' + esc(nomIni) + '"></label>' +
        (rol() === "estudiante" ? '<p class="pr-mut pr-chico" style="margin-top:14px">Tendrás un expediente de práctica. Las recetas se activan cuando registres tu cédula.</p>' : '<label class="pr-campo"><span>Cédula profesional (opcional)</span><input type="text" id="pr-r-cedula" inputmode="numeric" maxlength="12" placeholder="Puedes ponerla después en Perfil" value="' + esc(m.cedula || "") + '"></label>') +
        '<label class="pr-campo"><span>PIN de 6 dígitos</span><input type="password" id="pr-r-pin" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="new-password"></label><label class="pr-campo"><span>Repite tu PIN</span><input type="password" id="pr-r-pin2" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="new-password"></label>' +
        '<p class="pr-error" id="pr-r-error" role="alert" hidden></p><button type="submit" class="btn btn-primary pr-cta" id="pr-r-ok" style="margin-top:20px">Entrar a mi página</button></form><p class="pr-mut pr-chico" style="margin-top:14px">Al entrar te daremos un código de respaldo por si algún día olvidas tu PIN.</p></div>';
      $("pr-alta").addEventListener("submit", (e) => { e.preventDefault(); alta(); });
    }
    window.scrollTo(0, 0);
  }
  async function alta() {
    const B = S.base, v = (id) => ($(id) ? $(id).value.trim() : ""), dice = (t) => { $("pr-r-error").textContent = t; $("pr-r-error").hidden = !t; };
    const nombre = v("pr-r-nombre"), pin = v("pr-r-pin");
    if (!nombre) { dice("Escribe tu nombre."); $("pr-r-nombre").focus(); return; }
    const mal = B.pinError(pin);
    if (mal) { dice(mal); $("pr-r-pin").focus(); return; }
    if (pin !== v("pr-r-pin2")) { dice("Los dos PIN no coinciden."); $("pr-r-pin2").focus(); return; }
    dice("");
    const ok = $("pr-r-ok"); ok.disabled = true; ok.textContent = "Creando tu página…";
    try {
      B.guardarMedico({ nombre, cedula: v("pr-r-cedula") });
      pon(K.rol, rol()); pon(K.esp, esp()); pon(K.activa, "1");
      await B.crearCuenta(pin);
      const va = destino(true);
      if (va && B.alCerrarCodigo) B.alCerrarCodigo(() => { window.location.href = "../.." + va; }); /* primero anota su código; luego, a donde iba */
      S.reg = { paso: 0, pintado: -1 };
      if (esEstudiante() && !B.pacientes().length) await B.sembrar(PRACTICA);
      B.renderAll();
    } catch (e) { dice((e && e.message) || "No se pudo crear tu página. Intenta otra vez."); ok.disabled = false; ok.textContent = "Entrar a mi página"; }
  }
  /* Teléfono nuevo, o de Safari al ícono de inicio: la cuenta vuelve con el respaldo cifrado de siempre */
  function recuperar() {
    hoja('<h2 class="pr-h2">Recupera tu cuenta</h2><p class="pr-mut">Elige el archivo de respaldo que exportaste y escribe su contraseña. Después entras con tu código de recuperación o tu frase.</p><form id="pr-resp" autocomplete="off"><label class="pr-campo" style="margin-top:0"><span>Archivo de respaldo</span><input type="file" id="pr-resp-f" accept=".json,application/json"></label><label class="pr-campo"><span>Contraseña del respaldo</span><input type="password" id="pr-resp-c" autocomplete="off"></label><p class="pr-error" id="pr-resp-e" role="alert" hidden></p><button type="submit" class="btn btn-primary pr-cta" style="margin-top:18px">Recuperar mi cuenta</button></form>', () => {
      $("pr-resp").addEventListener("submit", async (e) => {
        e.preventDefault();
        const f = $("pr-resp-f").files[0], dice = (t) => { $("pr-resp-e").textContent = t; $("pr-resp-e").hidden = !t; };
        if (!f) { dice("Elige tu archivo de respaldo."); return; }
        dice("");
        try { await S.base.recuperar(await f.text(), $("pr-resp-c").value); cierra("hoja"); S.base.toast("Listo. Entra con tu código de recuperación o tu frase."); }
        catch (x) { dice(x instanceof SyntaxError ? "Ese archivo no es un respaldo de Resident Assist." : (x && x.message) || "No se pudo recuperar. Revisa la contraseña."); }
      });
    });
  }
  /* Cuentas que ya existían: se les ofrece una vez; todo lo suyo queda igual */
  function invita() {
    if (activa() || !S.base.abierta() || S.capas.length || document.querySelector(".modal-backdrop.open")) { S.invitado = false; return; }
    hoja('<h2 class="pr-h2">Estrena tu página principal</h2><p class="pr-mut">Tu expediente y la app de tu especialidad en una sola pantalla. Tus pacientes y tus recetas quedan igual. ¿Quién eres?</p>' + rolesHtml(lee(K.rol) || "") + '<button type="button" class="pr-liga" data-pr="ahora-no">Ahora no. La puedo activar después en Perfil</button>');
    pon(K.invitada, "1"); /* si la cierran sin elegir, no vuelve a salir: queda «Activarla» en Perfil */
    S.trasRol = () => cambiarEsp((e) => { pon(K.esp, e); pon(K.activa, "1"); S.abierta = false; S.base.renderAll(); ve("inicio"); S.base.toast("Tu página principal está lista."); }, "¿Con qué especialidad empiezas?", "Es la app que verás al entrar.");
  }

  /* ==================================================== Cambiar de especialidad */
  function cambiarEsp(alElegir, titulo, sub) {
    const act = S.panel && S.panel.app ? S.panel.app : S.consulta ? S.consulta.esp : esp();
    S.alElegir = alElegir || null;
    hoja('<h2 class="pr-h2">' + (titulo || "¿Qué especialidad usas ahora?") + '</h2><p class="pr-mut">' + (sub || (S.consulta ? "El paciente y tu nota se quedan." : "Tus pacientes y tu trabajo se quedan igual.")) + "</p>" + rejilla("elegir-esp", act));
  }
  function elegida(e) {
    const f = S.alElegir; S.alElegir = null;
    cierra("hoja");
    if (f) { f(e); return; }
    if (S.panel && S.panel.app) {
      if (S.consulta) S.consulta.esp = e; else pon(K.esp, e);
      abrirApp(e); if (S.consulta) { pintaConsulta(true); marcaCambio(); }
    } else if (S.consulta) { S.consulta.esp = e; pintaConsulta(true); marcaCambio(); prepara(e, S.consulta.pxId); }
    else { pon(K.esp, e); S.firma = ""; pinta(); S.base.toast("Ahora ves " + ES[e][1] + "."); prepara(e); }
  }

  /* ==================================================== Nueva consulta: ¿a quién? */
  function quien(directoNuevo) {
    const B = S.base, nino = esp() === "pedi", alBtn = (a) => '<button type="button" class="pill" data-pr="q-al" data-al="' + a[0] + '" aria-pressed="false">' + esc(a[1]) + "</button>";
    const alTop = B.alergias.slice(0, 4), alMas = B.alergias.slice(4);
    hoja('<h2 class="pr-h2">' + (esEstudiante() ? "¿Qué caso practicas?" : "¿A quién vas a atender?") + '</h2><div id="pr-q-lista"><div class="pr-search-wrap">' + ic("pr-i-lupa") + '<input type="text" id="pr-q-b" placeholder="Buscar por nombre" aria-label="Buscar paciente por nombre" autocomplete="off"></div><div id="pr-q-r" style="margin-top:12px"></div><button type="button" class="btn btn-secondary" style="width:100%;margin-top:12px" data-pr="q-nuevo">' + ic("i-plus") + (esEstudiante() ? " Caso nuevo" : " Paciente nuevo") + '</button></div>' +
      '<form id="pr-q-form" hidden autocomplete="off"><div class="pr-pill2"><label class="pr-campo"><span>Nombre(s)</span><input type="text" id="pr-q-nom"></label><label class="pr-campo"><span>Apellidos</span><input type="text" id="pr-q-ape"></label></div>' +
      '<div class="pr-pill2">' + (nino ? '<label class="pr-campo"><span>Fecha de nacimiento</span><input type="date" id="pr-q-fnac"></label>' : '<label class="pr-campo"><span>Edad (años)</span><input type="number" id="pr-q-edad" inputmode="numeric" min="0" max="125"></label>') + '<label class="pr-campo"><span>Peso (kg)</span><input type="number" id="pr-q-peso" inputmode="decimal" step="0.1" min="0" max="350"></label></div>' +
      '<div class="pr-campo"><span id="pr-q-sx">Sexo</span><div class="pill-wrap" role="group" aria-labelledby="pr-q-sx"><button type="button" class="pill" data-pr="q-sexo" data-s="F" aria-pressed="false">Femenino</button><button type="button" class="pill" data-pr="q-sexo" data-s="M" aria-pressed="false">Masculino</button></div></div>' +
      '<div class="pr-campo"><span id="pr-q-al">Alergias frecuentes (te avisa al recetar)</span><div class="pill-wrap" role="group" aria-labelledby="pr-q-al">' + alTop.map(alBtn).join("") + '</div></div>' +
      '<details class="pr-mas-al"><summary>Otras ' + alMas.length + ' alergias (metamizol, macrólidos, látex…)</summary><div class="pill-wrap" style="margin-top:8px">' + alMas.map(alBtn).join("") + '</div><label class="pr-campo"><span>Otra alergia</span><input type="text" id="pr-q-alt" placeholder="Ej. látex, mariscos"></label></details>' +
      '<p class="pr-error" id="pr-q-error" role="alert" hidden></p><button type="submit" class="btn btn-primary pr-cta" style="margin-top:18px">' + (esEstudiante() ? "Guardar y practicar" : "Guardar y atender") + "</button></form>", () => {
      const pinta2 = () => { const t = norm($("pr-q-b").value), L = B.recientes(9999).filter((x) => !t || norm(nombrePx(x.p)).includes(t)).slice(0, 25); $("pr-q-r").innerHTML = L.length ? '<div class="pr-lista">' + L.map((x) => filaPx(x.p, "", x.dx).replace('data-pr="px"', 'data-pr="q-px"')).join("") + "</div>" : '<p class="pr-mut">' + (t ? "Nadie coincide. Regístralo como paciente nuevo." : "Todavía no hay pacientes.") + "</p>"; };
      $("pr-q-b").addEventListener("input", pinta2); pinta2();
      $("pr-q-form").addEventListener("submit", (e) => { e.preventDefault(); altaRapida(); });
      if (directoNuevo || !B.pacientes().length) formNuevo();
    });
  }
  function formNuevo() {
    const t = $("pr-q-b") ? $("pr-q-b").value.trim().split(/\s+/) : [];
    $("pr-q-lista").hidden = true; $("pr-q-form").hidden = false;
    $("pr-hoja").querySelector(".pr-h2").textContent = esEstudiante() ? "Caso nuevo" : "Paciente nuevo";
    if (t[0]) { $("pr-q-nom").value = t[0]; $("pr-q-ape").value = t.slice(1).join(" "); }
    $("pr-q-nom").focus({ preventScroll: true });
  }
  async function altaRapida() {
    const B = S.base, v = (id) => ($(id) ? $(id).value.trim() : ""), dice = (t) => { $("pr-q-error").textContent = t; $("pr-q-error").hidden = !t; };
    const nom = v("pr-q-nom"), ape = v("pr-q-ape");
    if (!nom || !ape) { dice("Escribe nombre y apellidos."); (nom ? $("pr-q-ape") : $("pr-q-nom")).focus(); return; }
    const clases = [...document.querySelectorAll('#pr-q-form [data-pr="q-al"][aria-pressed="true"]')].map((x) => x.dataset.al), sx = document.querySelector('#pr-q-form [data-pr="q-sexo"][aria-pressed="true"]');
    /* Las apps buscan a su paciente por nombre: dos expedientes con el nombre idéntico compartirían peso, alergias y nota */
    const igual = B.pacientes().find((p) => norm(nombrePx(p)) === norm(nom + " " + ape));
    if (igual) {
      if (await B.confirmar("Ya tienes a " + nombrePx(igual), "Confirma para usar el que ya tienes. Si es otra persona, cancela y agrega su segundo apellido o algo que la distinga (por ejemplo, «Cama 4»).")) { cierra("hoja"); atender(igual.id); return; }
      dice("Ese nombre ya existe. Agrega su segundo apellido o algo que lo distinga."); $("pr-q-ape").focus(); return;
    }
    if (S.guardando) return;
    S.guardando = true;
    try {
      const p = await B.guardarPaciente({ nombres: nom, apellidos: ape, edad: v("pr-q-edad"), fechaNac: v("pr-q-fnac"), peso: v("pr-q-peso"), sexo: sx ? sx.dataset.s : "", alergiasClases: clases, alergiasTexto: v("pr-q-alt"), practica: esEstudiante() });
      cierra("hoja"); atender(p.id);
    } catch (e) { dice((e && e.message) || "No se pudo guardar."); } finally { S.guardando = false; }
  }

  /* ==================================================== Consulta */
  function atender(pxId, idEsp) {
    const B = S.base, p = B.pacientes().find((x) => x.id === pxId);
    if (!p) return false;
    if (S.consulta) guardaYa();
    B.cerrarExpediente(); B.fijarActivo(pxId);
    const b = S.borradores[pxId];
    S.consulta = Object.assign({ pxId, esp: esp(), nota: "", dx: "", cie10: "", plan: "", extra: null }, b || {}, idEsp ? { esp: idEsp } : {});
    if (!ES[S.consulta.esp]) S.consulta.esp = esp();
    abre("consulta");
    pintaConsulta();
    prepara(S.consulta.esp, pxId);
    return true;
  }
  function pintaTira() {
    const p = S.base.pacientes().find((x) => x.id === S.consulta.pxId);
    if (!p || !$("pr-c-tira")) return;
    $("pr-consulta").setAttribute("aria-label", "Consulta de " + nombrePx(p));
    $("pr-c-tira").innerHTML = '<button type="button" class="pr-volver" data-pr="c-atras" aria-label="Volver">' + ic("i-back") + "<span>Volver</span></button>" + tiraPx(p, "pr-c-px");
  }
  /* Dentro de una app hay menos lugar: el nombre completo arriba y abajo la alergia o, si no tiene, edad y peso */
  const tiraPx = (p, id, corta, duda, difiere) => "<div><b id=\"" + id + '">' + esc(nombrePx(p)) + (!corta && datosPx(p) ? " <span>" + esc(datosPx(p)) + "</span>" : "") + '</b><span class="pr-chico ' + (duda || difiere || tieneAlergia(p) ? "pr-alerta" : "pr-mut") + '">' + (duda ? "La app no tiene a este paciente" : difiere ? esc("Corrige adentro: " + difiere) : esc(alergiaPx(p) || (corta && datosPx(p)) || "Sin alergias registradas")) + "</span></div>";
  function pintaConsulta(soloEsp) {
    const c = S.consulta, el = $("pr-consulta");
    if (!c) return;
    if (soloEsp && $("pr-c-esp")) { $("pr-c-esp").innerHTML = consultaEsp(); return; }
    el.innerHTML = '<div class="pr-tira" id="pr-c-tira"></div><div class="pr-cuerpo"><div class="pr-c-grid"><div id="pr-c-esp" class="pr-pane">' + consultaEsp() + '</div><div class="pr-c-main"><div class="pr-sec" style="margin-top:0"><h3 class="pr-h3">Nota de hoy</h3><button type="button" class="pr-liga" data-pr="completa">Nota completa (signos, SOAP)</button></div>' +
      '<textarea id="pr-nota" aria-label="Nota de hoy" placeholder="Motivo de consulta, evolución y exploración"></textarea><div id="pr-c-extra"></div>' +
      '<label class="pr-campo" style="margin-top:0"><span>Diagnóstico</span><input type="text" id="pr-dx" placeholder="Escribe para buscar código CIE-10" autocomplete="off"></label><input type="hidden" id="pr-cie10"><label class="pr-campo" style="margin-top:0"><span>Plan</span><textarea id="pr-plan" placeholder="Indicaciones, tratamiento y datos de alarma" style="min-height:76px"></textarea></label>' +
      '<p class="pr-error" id="pr-c-error" role="alert" hidden></p><div class="pr-c-actions"><button type="button" class="btn btn-primary pr-cta" data-pr="guardar">Guardar en el expediente</button>' + (dePractica(c.pxId) ? '<p class="pr-mut pr-chico">Es un caso de práctica: la nota queda marcada así.</p>' : '<button type="button" class="btn btn-secondary" data-pr="guardar-rx">Guardar y recetar</button>') + "</div></div></div></div>";
    pintaTira();
    $("pr-nota").value = c.nota; $("pr-dx").value = c.dx; $("pr-cie10").value = c.cie10; $("pr-plan").value = c.plan;
    pintaExtra();
    ["pr-nota", "pr-dx", "pr-plan"].forEach((id) => $(id).addEventListener("input", marcaCambio));
    $("pr-dx").addEventListener("change", marcaCambio);
    $("pr-dx").addEventListener("focus", () => S.base.cie10($("pr-dx"), $("pr-cie10")), { once: true });
  }
  const consultaEsp = () => '<div class="pr-c-esp-card"><div class="pr-c-esp-top"><button type="button" class="pr-c-app-go" data-pr="app">' + icono(S.consulta.esp) + "<span><b>" + ES[S.consulta.esp][1] + "</b><small>Abrir completa con este paciente</small></span></button>" +
    '<button type="button" class="pr-esp pr-esp-sm" data-pr="cambiar" aria-label="Cambiar de especialidad. Ahora: ' + ES[S.consulta.esp][0] + '"><span><b>Cambiar</b></span></button></div>' + herrHtml(S.consulta.esp, true) + "</div>";
  /* Lo que regresó de una especialidad (signos, exploración, pronóstico) se ve aquí antes de guardar */
  function extraTxt(x) {
    if (!x) return "";
    const s = x.signos || {}, sg = [s.ta && "TA " + s.ta, s.fc && "FC " + s.fc, s.fr && "FR " + s.fr, s.temp && "T " + s.temp, s.sat && "SatO₂ " + s.sat, s.glu && "Glu " + s.glu, s.peso && s.peso + " kg", s.talla && s.talla + " cm"].filter(Boolean).join(" · ");
    return [x.motivo && "Motivo: " + x.motivo, sg && "Signos: " + sg, x.exploracion && "Exploración: " + x.exploracion, x.pronostico && "Pronóstico: " + x.pronostico].filter(Boolean).join("\n");
  }
  function pintaExtra() {
    const c = S.consulta, t = extraTxt(c.extra);
    $("pr-c-extra").innerHTML = t ? '<div class="pr-extra"><b>De ' + esc(c.extra.de) + "</b>\n" + esc(t) + '\n<button type="button" class="pr-liga" data-pr="quita-extra">Quitar</button></div>' : "";
  }
  const hayAlgo = (c) => !!(c && (c.nota.trim() || c.dx.trim() || c.plan.trim() || c.extra));
  function leeConsulta() {
    const c = S.consulta;
    if (!c || !$("pr-nota")) return c;
    c.nota = $("pr-nota").value; c.dx = $("pr-dx").value; c.cie10 = $("pr-cie10").value; c.plan = $("pr-plan").value;
    return c;
  }
  function marcaCambio() { leeConsulta(); clearTimeout(S.tGuarda); S.tGuarda = setTimeout(guardaYa, 700); }
  function guardaYa() {
    clearTimeout(S.tGuarda);
    const c = leeConsulta();
    if (!c || !S.base || !S.base.abierta()) return;
    const antes = JSON.stringify(S.borradores);
    if (hayAlgo(c)) S.borradores[c.pxId] = Object.assign({}, c, { ts: Date.now() }); else delete S.borradores[c.pxId];
    persiste(antes);
  }
  function persiste(antes) {
    const ids = Object.keys(S.borradores).sort((a, b) => (S.borradores[b].ts || 0) - (S.borradores[a].ts || 0));
    ids.slice(MAX_BORRADORES).forEach((id) => delete S.borradores[id]);
    if (antes === JSON.stringify(S.borradores)) return Promise.resolve();
    return S.base.guardarBorradores(S.borradores).catch((e) => S.base.toast((e && e.message) || "No se pudo guardar tu consulta."));
  }
  async function guardar(recetar) {
    const B = S.base, c = leeConsulta(), dice = (t) => { $("pr-c-error").textContent = t; $("pr-c-error").hidden = !t; };
    if (!c || S.guardando) return;
    clearTimeout(S.tGuarda);
    dice("");
    if (!c.nota.trim() && !c.plan.trim() && !(c.extra && c.extra.exploracion)) { dice("Escribe tu nota antes de guardar."); $("pr-nota").focus(); return; }
    if (!c.dx.trim()) { dice("Falta el diagnóstico."); $("pr-dx").focus(); return; }
    const m = B.medico();
    if (!m.nombre || (!m.cedula && !dePractica(c.pxId))) { pideCedula(() => guardar(recetar)); return; }
    const x = c.extra || {};
    /* La receta es una sola para todo el Recetario: si quedó otra sin emitir, no se junta con este paciente sin preguntar (9) */
    if (recetar && B.recetaEnCurso()) {
      const p = B.pacientes().find((y) => y.id === c.pxId);
      if (await B.confirmar("Hay una receta sin emitir", "Tiene " + B.recetaEnCurso() + " medicamento(s) que agregaste antes. Confirma para empezar en blanco la de " + (p ? nombrePx(p) : "este paciente") + ", o cancela para conservarlos.")) B.recetaEnBlanco();
      if (S.consulta !== c) return;
    }
    S.guardando = true;
    try {
      const r = await B.guardarNota({ pxId: c.pxId, tipo: x.tipo || (rol() === "residente" ? "Evolución" : "Consulta externa"), motivo: x.motivo || "", nota: c.nota, exploracion: x.exploracion || "", signos: x.signos || {}, dx: c.dx, cie10: c.cie10, plan: c.plan, pronostico: x.pronostico || "" });
      if (!r.ok) { dice("Falta: " + r.faltan.join(", ") + "."); return; }
      const px = c.pxId, de = x.app || "";
      delete S.borradores[px]; await persiste("");
      S.consulta = null; cierra("consulta");
      if (recetar) { B.receta(c.dx, c.cie10); ve("receta"); B.toast("Nota " + r.folio + " guardada. Sigue la receta."); return; }
      B.toast("Guardado en el expediente.");
      if (!B.siguePendiente(de, px)) B.abrirExpediente(px);
    } catch (e) { dice((e && e.message) || "No se pudo guardar. Tu nota sigue aquí."); } finally { S.guardando = false; }
  }
  function pideCedula(sigue) {
    const m = S.base.medico();
    hoja('<h2 class="pr-h2">Tus datos para firmar la nota</h2><p class="pr-mut">Solo se piden una vez. La NOM-004 exige nombre y cédula de quien la hace.</p><form id="pr-ced"><label class="pr-campo" style="margin-top:0"><span>Nombre</span><input type="text" id="pr-ced-n" value="' + esc(m.nombre || "") + '"></label><label class="pr-campo"><span>Cédula profesional</span><input type="text" id="pr-ced-c" inputmode="numeric" maxlength="12" value="' + esc(m.cedula || "") + '" data-foco></label><button type="submit" class="btn btn-primary pr-cta" style="margin-top:18px">Guardar y seguir</button></form>', () => {
      $("pr-ced").addEventListener("submit", (e) => { e.preventDefault(); const n = $("pr-ced-n").value.trim(), c = $("pr-ced-c").value.trim(); if (!n || !c) { S.base.toast("Escribe tu nombre y tu cédula."); return; } S.base.guardarMedico({ nombre: n, cedula: c }); cierra("hoja"); sigue(); });
    });
  }

  /* ==================================================== Apps dentro de la página */
  function marco(clave, url, titulo) {
    let m = S.marcos[clave];
    if (m) { S.orden = S.orden.filter((x) => x !== clave).concat(clave); return m; }
    const f = document.createElement("iframe");
    f.title = titulo; f.setAttribute("allow", "microphone; camera; clipboard-write; fullscreen; web-share; autoplay");
    m = S.marcos[clave] = { clave, url, el: f, listo: false, cola: [], px: "", nota0: [] };
    S.orden.push(clave);
    while (S.orden.length > MAX_MARCOS) {
      const libres = S.orden.filter((x) => x !== clave && !(S.panel && S.panel.clave === x)), viejo = libres.find((x) => !ocupado(S.marcos[x])) || libres.find((x) => !enUso(S.marcos[x])) || libres[0];
      if (!viejo) break;
      quitaMarco(viejo);
    }
    f.addEventListener("load", () => alCargar(m));
    return m;
  }
  /* Una clase que se reproduce o una consulta que se graba también es estar usando la página: no se bloquea a la mitad */
  function enUso(m) {
    try {
      const w = m.el.contentWindow;
      return (!!m.mic && m.mic.getTracks().some((t) => t.readyState === "live")) || (!!w.speechSynthesis && w.speechSynthesis.speaking && S.panel && S.panel.clave === m.clave) ||
        [...w.document.querySelectorAll("video, audio")].some((v) => !v.paused && !v.ended);
    } catch (_) { return false; }
  }
  const ocupado = (m) => enUso(m) || (/^app:/.test(m.clave) && leeNota(m, m.clave.slice(4)).some((x) => x.trim()));
  function quitaMarco(clave) { const m = S.marcos[clave]; if (m) { m.el.remove(); delete S.marcos[clave]; } S.orden = S.orden.filter((x) => x !== clave); }
  function carga(m) {
    if (m.el.isConnected) { if (!m.fallo) { sigueAhi(m); return; } m.el.remove(); }
    m.fallo = false; m.listo = false;
    m.el.src = m.url;
    $("pr-marcos").append(m.el);
    clearTimeout(m.t); m.t = setTimeout(() => { if (!m.listo) fallo(m); }, 20000);
    if (navigator.onLine === false) sigueAhi(m); else setTimeout(() => sigueAhi(m), 4000);
  }
  /* Safari no avisa cuando un marco no carga. Si tarda, se revisa: ¿está guardada en el teléfono o el sitio contesta? Si ninguna de las dos, se dice de una vez */
  function sigueAhi(m) {
    if (m.listo || m.fallo || m.revisa || !m.el.isConnected) return;
    m.revisa = true;
    const u = new URL(m.url, window.location.href).href.split("#")[0], fin = (hay) => { m.revisa = false; if (!hay && !m.listo && m.el.isConnected) fallo(m); };
    (window.caches ? window.caches.match(u, { ignoreSearch: true }).catch(() => null) : Promise.resolve(null)).then((r) => r || fetch(u, { method: "HEAD", cache: "no-store" })).then(() => fin(true), () => fin(false));
  }
  function alCargar(m) {
    let d = null, w = null;
    try { d = m.el.contentDocument; w = m.el.contentWindow; if (!d || !d.body || w.location.href === "about:blank") d = null; } catch (_) { d = null; }
    if (!d || !d.body.childElementCount) { if (m.el.isConnected && !m.paso) fallo(m); return; }
    m.paso = false;
    if (/\/apps\/receta\/$/.test(w.location.pathname)) return; /* va de paso: recibe() ya la regresa a su app */
    clearTimeout(m.t); m.listo = true; m.fallo = false;
    ["click", "keydown", "input", "pointerdown"].forEach((ev) => d.addEventListener(ev, S.base.actividad, { passive: true, capture: true }));
    muesca(m);
    if (/^app:/.test(m.clave)) w.addEventListener("pagehide", () => { if (S.panel && S.panel.clave === m.clave && S.consulta && !S.base.leerNota()) traeNota(true); });
    m.mic = null;
    try { const md = w.navigator.mediaDevices, pide = md && md.getUserMedia && md.getUserMedia.bind(md); if (pide) md.getUserMedia = (c) => pide(c).then((s) => { m.mic = s; return s; }); } catch (_) {}
    m.cola.splice(0).forEach((fn) => { try { fn(); } catch (_) {} });
    pintaEspera();
  }
  /* iPhone con muesca: la tira de arriba ya deja ese margen. Si la app de adentro también lo suma en su encabezado, se sube lo que sobra; abajo, cada app usa el suyo */
  function muesca(m) {
    try {
      const w = m.el.contentWindow, d = w.document, q = d.createElement("div"), relleno = (x, lado) => parseFloat(w.getComputedStyle(x)["padding" + lado]) || 0;
      q.style.cssText = "position:fixed;visibility:hidden;padding:env(safe-area-inset-top) 0 env(safe-area-inset-bottom)";
      d.body.append(q);
      const arriba = relleno(q, "Top"), abajo = relleno(q, "Bottom"), cab = d.querySelector("header");
      q.remove();
      const sobra = arriba && cab && cab.offsetHeight && [cab, cab.firstElementChild].some((x) => x && relleno(x, "Top") >= arriba) ? arriba : 0;
      m.el.style.top = -sobra + "px";
      m.el.style.height = "calc(100% + " + sobra + "px" + (abajo ? ")" : " - env(safe-area-inset-bottom))");
    } catch (_) {}
  }
  function fallo(m) { m.fallo = true; m.listo = false; pintaEspera(); }
  function reintenta() { const m = S.panel && S.marcos[S.panel.clave]; if (m && m.fallo) { carga(m); pintaEspera(); } }
  const cuandoListo = (m, fn) => { if (m.listo) fn(); else m.cola.push(fn); };
  function pintaEspera() {
    const p = S.panel, viejo = $("pr-espera");
    if (viejo) viejo.remove();
    if (!p) return;
    const m = S.marcos[p.clave];
    if (!m || (m.listo && !m.fallo && !m.enviando)) return;
    const d = document.createElement("div");
    d.className = "pr-espera"; d.id = "pr-espera"; d.setAttribute("role", "status");
    d.innerHTML = (p.icono ? icono(p.icono) : "") + (m.fallo ? "<p>" + esc(p.titulo) + ' no pudo abrir. La primera vez necesita internet; después ya funciona sin señal.</p><button type="button" class="btn btn-secondary" data-pr="reintentar">Intentar otra vez</button>' : "<p>Abriendo " + esc(p.titulo) + "…</p>");
    $("pr-marcos").append(d);
  }
  /* El paciente de la app y el de la consulta tienen que ser el mismo: nunca una dosis con el peso de otro. Las 15 apps enseñan las iniciales
     de su paciente activo (una por palabra; TyO, solo dos): se comparan al mandarlo y cada vez que vuelves a abrir la app */
  const letras = (s) => String(s || "").normalize("NFC").replace(/[^\p{L}]/gu, "").toUpperCase();
  const mismasIniciales = (chip, nombre) => { const c = letras(String(chip || "").split("·")[0]); return !!c && letras(String(nombre || "").trim().split(/\s+/).map((x) => x.charAt(0)).join("")).indexOf(c) === 0; };
  /* Dónde guarda cada app a sus pacientes y al que tiene activo (medido en las 15; mismo sitio, mismo localStorage) */
  const FICHAS = { tyo: ["tyo_fichas_v2"], urg: ["ra_v1_urg_patients", "ra_v1_urg_active_patient"], anest: ["anest_fichas_v1", "anest_ficha_active_id"], geri: ["ra_v1_geri_px_list", "ra_v1_geri_px_active"] };
  function fichaDe(app) {
    try {
      const k = FICHAS[app] || ["ra_v1_" + app + "_fichas", "ra_v1_" + app + "_active_ficha"], o = JSON.parse(lee(k[0]) || "null"), L = Array.isArray(o) ? o : (o && o.items) || [];
      const act = k[1] ? String(lee(k[1]) || "").replace(/^"|"$/g, "") : o && o.activeId, x = L.find((f) => f && f.id === act);
      if (!x) return null;
      const d = x.data || x, anios = !/^m/.test(d.edadUnidad || d.euni || "a");
      return { rx: String(x.rxPacienteId || ""), peso: Number(d.peso || d.weight) || 0, edad: anios ? Number(d.edad || d.age) || 0 : 0, alergias: String(d.alergias || d.allergies || ""), bl: !!(d.alergiaBL || d.alergiaBetalact) };
    } catch (_) { return null; }
  }
  /* Mismo expediente y mismas iniciales a la vista: dos «J. P.» ya no se confunden */
  function tieneA(m, p) {
    try {
      const d = m.el.contentDocument, e = d.querySelector("#px-chip-label, #px-chip-lbl") || d.querySelector(".px-strip"), f = p && fichaDe(m.clave.slice(4));
      return !!e && !!p && mismasIniciales(e.textContent, nombrePx(p)) && !!f && f.rx === String(p.id);
    } catch (_) { return false; }
  }
  /* Lo que la app tiene distinto del expediente. Las apps solo llenan lo vacío: si corriges un peso o agregas una alergia aquí, adentro sigue el dato anterior */
  function distinto(f, b, homonimo, etiqueta) {
    const r = [], t = norm(f.alergias), corta = (x) => norm(x).replace("betalactamico_", "").slice(0, 4), con = (x) => (/^betalactamico/.test(x) && f.bl) || t.includes(corta(x)) || (!!etiqueta && t.includes(corta(etiqueta(x))));
    if (b.pesoKg && f.peso && Math.abs(b.pesoKg - f.peso) > 0.05) r.push("peso " + f.peso + " kg (aquí " + b.pesoKg + " kg)");
    if (b.edad && f.edad && Math.abs(b.edad - f.edad) >= 1) r.push("edad " + f.edad + " años (aquí " + b.edad + ")");
    const a = b.alergias || {}, faltan = (a.clases || []).filter((x) => !con(x)).length > 0 || String(a.texto || "").split(/[,;]/).some((x) => norm(x).length > 2 && !t.includes(corta(x)));
    if (faltan) r.push(t && !/^(niega|sin |ninguna)/.test(t) ? "sus alergias no están completas" : "no tiene su alergia");
    if (homonimo && ((f.peso && !b.pesoKg) || (t && !(a.clases || []).length && !a.texto && !/^(niega|sin |ninguna)/.test(t)))) r.push("puede tener datos de otro paciente con el mismo nombre");
    return r;
  }
  function avisosDe(m, p) {
    const app = m.clave.slice(4), f = fichaDe(app), b = p && S.base.payload(p, app);
    if (!f || !b || f.rx !== String(p.id)) return [];
    return distinto(f, b.paciente, S.base.pacientes().some((x) => x.id !== p.id && norm(nombrePx(x)) === norm(nombrePx(p))), (c) => (S.base.alergias.find((x) => x[0] === c) || [c, c])[1]);
  }
  function mandaPaciente(m, app, pxId) {
    const B = S.base, px = () => B.pacientes().find((x) => x.id === pxId);
    if (m.px === pxId && (m.enviando || (m.listo && tieneA(m, px())))) return;
    m.px = pxId; m.enviando = true; m.duda = false;
    cuandoListo(m, () => {
      S.turno = S.turno.then(() => new Promise((sigue) => {
        if (m.px !== pxId) { sigue(); return; } /* ya pidieron a otro: ese turno manda y mantiene «Abriendo…» */
        const p = B.abierta() ? px() : null, b = p ? B.payload(p, app) : null, t0 = Date.now(), pendiente = () => { try { return sessionStorage.getItem(B.atenderKey) !== null; } catch (_) { return false; } };
        const fin = (entro) => {
          m.enviando = false; m.nota0 = leeNota(m, app);
          if (p && !entro) { m.px = ""; m.duda = true; try { sessionStorage.removeItem(B.atenderKey); } catch (_) {} }
          if (S.panel && S.panel.clave === m.clave) { muestraPanel(); if (m.duda) B.toast(ES[app][1] + " no recibió a " + p.nombres + ". Revisa quién aparece adentro antes de calcular."); else avisaDistinto(m, p); }
          sigue();
        };
        if (!b) { fin(false); return; }
        try { sessionStorage.setItem(B.atenderKey, JSON.stringify(b)); m.el.contentWindow.location.replace(m.url + "#atender"); } catch (_) { fin(false); return; }
        (function mira() {
          if (!pendiente() && tieneA(m, p)) setTimeout(() => fin(true), 50);
          else if (Date.now() - t0 > 4000 || !m.el.isConnected) fin(false);
          else setTimeout(mira, 40);
        })();
      }));
    });
  }
  /* Si desde adentro se fue a otra página (Study, otra app), al volver a abrirla regresa a la suya */
  function enCasa(m) {
    if (!m.listo) return;
    try { if (m.el.contentWindow.location.pathname === new URL(m.url, window.location.href).pathname) return; } catch (_) {}
    m.listo = false; m.px = ""; m.enviando = false; m.nota0 = [];
    try { m.el.contentWindow.location.replace(m.url); } catch (_) {}
  }
  /* Deja lista la app antes de que la toques: con el paciente puesto si hay consulta */
  function prepara(app, pxId) {
    clearTimeout(S.tPrepara);
    S.tPrepara = setTimeout(() => {
      if (!S.base.abierta() || S.panel) return;
      const m = marco("app:" + app, "../" + app + "/", ES[app][1]);
      carga(m);
      enCasa(m);
      if (pxId && !ocupado(m)) mandaPaciente(m, app, pxId); /* si adentro se graba o hay una nota sin enviar, se cambia al abrirla y preguntando */
    }, pxId ? 350 : 2600);
  }
  function abrirApp(app, sel, texto, seguro) {
    const px = S.consulta ? S.consulta.pxId : "", m = marco("app:" + app, "../" + app + "/", ES[app][1]), quienEs = px && S.base.pacientes().find((x) => x.id === px);
    if (quienEs && !seguro && enUso(m) && !tieneA(m, quienEs)) {
      const otro = S.base.pacientes().find((x) => x.id === m.px);
      S.base.confirmar("Hay una grabación en curso", "En " + ES[app][1] + " se está grabando" + (otro ? " la consulta de " + nombrePx(otro) : " otra consulta") + ". Si abres a " + nombrePx(quienEs) + ", esa grabación se borra. Confirma solo si ya no la necesitas.").then((si) => { if (si && S.consulta && S.consulta.pxId === px) abrirApp(app, sel, texto, true); });
      return;
    }
    traeNota();
    carga(m);
    enCasa(m);
    if (px) mandaPaciente(m, app, px);
    S.panel = { clave: m.clave, app, titulo: ES[app][1], icono: app, px };
    muestraPanel();
    cuandoListo(m, () => { S.turno = S.turno.then(() => {
      if (!S.panel || S.panel.clave !== m.clave) return;
      m.nota0 = leeNota(m, app);
      if (sel) toca(m, sel);
      if (texto) buscaEn(m, texto);
    }); });
  }
  function abrirPag(k) {
    const e = ESTUDIO[k], url = e[2] + (k === "study" ? "#mod=" + encodeURIComponent(esp()) : ""), m = marco("pag:" + k, url, e[0]);
    carga(m);
    enCasa(m);
    S.panel = { clave: m.clave, app: "", titulo: e[0], icono: e[3], px: "" };
    muestraPanel();
  }
  function muestraPanel() {
    const p = S.panel, px = p.px ? S.base.pacientes().find((x) => x.id === p.px) : null;
    $("pr-p-tira").innerHTML = '<button type="button" class="pr-volver" data-pr="p-atras" aria-label="' + (px ? "Volver a la consulta" : "Volver a tu página principal") + '">' + ic("i-back") + "<span>" + (px ? "Consulta" : "Inicio") + "</span></button>" +
      (px ? tiraPx(px, "pr-p-t", true, S.marcos[p.clave].duda, avisosDe(S.marcos[p.clave], px).join("; ")) : '<div><b id="pr-p-t">' + esc(p.titulo) + "</b></div>") +
      (p.app ? '<button type="button" class="pr-esp" data-pr="cambiar" aria-label="Cambiar de especialidad. Ahora: ' + ES[p.app][0] + '">' + icono(p.app) + "<span><small>Cambiar</small></span></button>" : "");
    Object.keys(S.marcos).forEach((k) => { const v = k === p.clave, f = S.marcos[k].el; f.classList.toggle("visible", v); f.inert = !v; f.setAttribute("aria-hidden", String(!v)); });
    $("pr-panel").setAttribute("aria-label", p.titulo + (px ? " con " + nombrePx(px) : ""));
    abre("panel");
    pintaEspera();
  }
  function avisaDistinto(m, p) {
    const d = p ? avisosDe(m, p) : [];
    if (d.length) S.base.toast("Ojo: en " + ES[m.clave.slice(4)][1] + " " + p.nombres + " tiene " + d.join("; ") + ". Corrígelo ahí antes de calcular.");
  }
  /* Va a la pestaña donde vive el botón de la herramienta, lo toca y deja la herramienta arriba de la pantalla */
  function toca(m, sel) {
    try {
      const d = m.el.contentDocument, b = d.querySelector(sel);
      if (!b) return false;
      const pes = b.closest(".tab-panel"), nav = pes && !pes.classList.contains("active") && [pes.id, pes.id.replace("tab-", "")].map((t) => d.querySelector('.nav-btn[data-tab="' + t + '"]')).find(Boolean); /* Psiq y Geri escriben la pestaña sin «tab-» */
      if (nav) nav.click();
      b.click();
      arriba(m);
      return true;
    } catch (_) { return false; }
  }
  /* La herramienta abierta: .calc-panel (13 apps), .subpanel (Urg) o #motor-stage (Anest). Sin ninguna (notas, recetas) la app ya se acomodó sola */
  function abierto(d) {
    return [...d.querySelectorAll(".tab-panel.active .calc-panel.active, .tab-panel.active .subpanel.active, .tab-panel.active #motor-stage")].find((x) => x.offsetParent) || null;
  }
  function arriba(m) {
    const w = m.el.contentWindow, d = m.el.contentDocument;
    let suelta = false;
    const sube = () => {
      const h = !suelta && abierto(d), cab = d.querySelector("header");
      if (h) w.scrollTo({ top: Math.max(0, h.getBoundingClientRect().top + w.scrollY - (cab ? cab.offsetHeight : 0) - 10), behavior: "instant" });
    };
    sube();
    /* Varias apps se mueven con animación al cambiar de pestaña: se corrige al terminar, salvo que ya la estés usando */
    ["pointerdown", "wheel", "keydown"].forEach((e) => d.addEventListener(e, () => { suelta = true; }, { once: true, passive: true, capture: true }));
    [120, 450].forEach((t) => setTimeout(() => { try { sube(); } catch (_) {} }, t));
  }
  function buscaEn(m, t) {
    try { const d = m.el.contentDocument, i = d.getElementById("quick-jump-input"), casa = d.querySelector(".nav-btn"); if (!i) return; if (!i.offsetParent && casa) casa.click(); i.value = t; i.focus(); i.dispatchEvent(new m.el.contentWindow.Event("input", { bubbles: true })); } catch (_) {}
  }
  function leeNota(m, app) {
    try { const d = m.el.contentDocument; return (CAMPO_NOTA[app] || ["nota-input"]).map((id) => (d.getElementById(id) || {}).value || ""); } catch (_) { return []; }
  }
  /* «Enviar a nota» en la app: al volver, ese texto ya está en la nota de la consulta */
  function traeNota(callada) {
    const p = S.panel, c = S.consulta;
    if (!p || !p.app || !c || p.px !== c.pxId) return;
    const m = S.marcos[p.clave];
    if (!m || !m.listo || m.enviando || !tieneA(m, S.base.pacientes().find((x) => x.id === c.pxId))) return; /* si adentro cambiaste a otro paciente, esa nota no es de esta consulta */
    const ahora = leeNota(m, p.app), t = ahora.map((x, i) => agregado(m.nota0[i], x)).filter(Boolean).join("\n");
    m.nota0 = ahora;
    if (!t) return;
    c.nota = juntar($("pr-nota").value, t); $("pr-nota").value = c.nota;
    marcaCambio();
    if (!callada) S.base.toast("Se agregó a tu nota lo que enviaste desde " + ES[p.app][1] + ".");
  }
  function escondeMarcos() { Object.keys(S.marcos).forEach((k) => { const f = S.marcos[k].el; f.classList.remove("visible"); f.inert = true; f.setAttribute("aria-hidden", "true"); }); const e = $("pr-espera"); if (e) e.remove(); }
  function cerrandoPanel() {
    traeNota();
    const m = S.marcos[S.panel.clave];
    S.panel = null;
    escondeMarcos();
    /* Una clase no sigue sonando cuando sales de ella; una grabación de consulta sí continúa */
    if (m && /^pag:/.test(m.clave)) try { m.el.contentDocument.querySelectorAll("video, audio").forEach((v) => v.pause()); if (m.el.contentWindow.speechSynthesis) m.el.contentWindow.speechSynthesis.cancel(); } catch (_) {}
  }
  /* Con el teclado abierto la página se encoge: el campo en el que escribes sigue a la vista, aquí y dentro de una app */
  function campoALaVista() {
    try {
      const m = S.panel && S.marcos[S.panel.clave], d = m ? m.el.contentDocument : document, e = d.activeElement;
      if (!S.capas.length || !e || !/^(INPUT|TEXTAREA|SELECT)$/.test(e.tagName)) return;
      const r = e.getBoundingClientRect();
      if (r.top < 64 || r.bottom > d.defaultView.innerHeight - 8) e.scrollIntoView({ block: "center" });
    } catch (_) {}
  }

  /* Una app «regresó al Recetario» (o al Hub) dentro de su marco: se atiende aquí y el marco vuelve a su app */
  function recibe(hash, win) {
    if (!S.base || !activa()) return false;
    const m = Object.keys(S.marcos).map((k) => S.marcos[k]).find((x) => x.el.contentWindow === win);
    if (!m) return false;
    m.listo = false; m.paso = true; m.px = ""; m.enviando = false; m.nota0 = [];
    setTimeout(() => {
      const B = S.base, visible = S.panel && S.panel.clave === m.clave;
      try { win.location.replace(m.url); } catch (_) { quitaMarco(m.clave); }
      if (!visible) return;
      const nb = /^#importar-nota/.test(hash) ? B.leerNota() : null, px = S.consulta && B.pacientes().find((x) => x.id === S.consulta.pxId);
      if (nb && px && esDe(nb.paciente, px)) { fundeNota(nb); cierra("panel"); return; }
      if (nb && px) B.toast("Esa nota es de otro paciente: no entró a la consulta de " + px.nombres + ". Elige de quién es.");
      cierra("panel");
      if (/^#(importar|accion=)/.test(hash)) { if (S.consulta) cierra("consulta"); B.importar(hash); }
    }, 0);
    return true;
  }
  /* Sin número de expediente, o con otro nombre (adentro se capturó a alguien más), la nota no es de esta consulta: el médico elige de quién es */
  const esDe = (de, p) => !!de && String(de.pacienteId || "") === String(p.id) && (!norm(de.nombre) || norm(de.nombre) === norm(nombrePx(p)) || mismasIniciales(de.nombre, nombrePx(p)));
  function fundeNota(nb) {
    const c = S.consulta, n = nb.nota || {};
    leeConsulta();
    c.nota = juntar(c.nota, n.subjetivo); c.plan = juntar(c.plan, n.plan);
    if (!c.dx.trim()) { c.dx = n.diagnostico || ""; c.cie10 = n.cie10 || ""; }
    const a = c.extra || {}, de = ES[nb.origen.app] ? ES[nb.origen.app][1] : "tu especialidad", sin = (x) => Object.fromEntries(Object.entries(x || {}).filter((y) => y[1] !== "" && y[1] !== null && y[1] !== undefined));
    c.extra = { de: a.de && a.de !== de && !a.de.includes(de) ? a.de + " y " + de : de, app: nb.origen.app, tipo: n.tipo || a.tipo || "", motivo: a.motivo && a.motivo !== n.motivo ? juntar(a.motivo, n.motivo) : n.motivo || "", exploracion: juntar(a.exploracion, n.exploracion), signos: Object.assign({}, a.signos, sin(n.signos)), pronostico: n.pronostico || a.pronostico || "" };
    if (!extraTxt(c.extra)) c.extra = Object.assign(c.extra, { motivo: "Nota de " + c.extra.de });
    S.base.notaRecibida();
    pintaConsulta(); marcaCambio();
    S.base.toast("Tu nota de " + c.extra.de + " ya está aquí. Revísala y guarda.");
  }

  /* ==================================================== Buscar */
  function buscar() {
    const B = S.base;
    hoja('<h2 class="pr-h2">Buscar</h2><div class="pr-search-wrap">' + ic("pr-i-lupa") + '<input type="text" id="pr-b-q" placeholder="Paciente, problema o medicamento" aria-label="Buscar paciente, problema, escala o medicamento" autocomplete="off" data-foco></div><div id="pr-b-r" class="pr-pane"></div>', () => {
      const act = () => {
        const crudo = $("pr-b-q").value.trim(), t = norm(crudo), sec = (x, h) => (h ? '<div class="pr-sec"><h3 class="pr-h3" style="font-size:17px">' + x + '</h3></div><div class="pr-lista">' + h + "</div>" : "");
        if (t.length < 2) { $("pr-b-r").innerHTML = '<p class="pr-mut">Escribe al menos dos letras.</p>'; return; }
        const px = B.recientes(9999).filter((x) => norm(nombrePx(x.p)).includes(t)).slice(0, 6).map((x) => filaPx(x.p, "", x.dx).replace('data-pr="px"', 'data-pr="b-px"')).join("");
        const orden = [esp()].concat(Object.keys(ES).filter((e) => e !== esp())), vistas = [];
        orden.forEach((e) => ES[e][2].forEach((h, i) => { if (norm(h[0]).includes(t) || norm(h[2]).includes(t) || (norm(ES[e][0]).includes(t) && i === 0)) vistas.push([e, i, norm(h[0]).includes(t) || norm(h[2]).includes(t) ? h[0] : ES[e][0]]); }));
        const he = vistas.slice(0, 7).map((x) => '<button type="button" class="pr-fila" data-pr="b-herr" data-e="' + x[0] + '" data-i="' + (x[2] === ES[x[0]][0] ? -1 : x[1]) + '">' + icono(x[0]) + "<div><b>" + x[2] + '</b><span class="pr-l2">' + (x[2] === ES[x[0]][0] ? "" : ES[x[0]][2][x[1]][2] + " · ") + ES[x[0]][1] + '</span></div><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>").join("");
        const md = esEstudiante() ? "" : B.medicamentos(t, 5).map((x) => '<button type="button" class="pr-fila" data-pr="b-med" data-m="' + esc(x) + '"><span class="pr-ini-px">' + ic("i-rx") + "</span><div><b>" + esc(x) + '</b><span class="pr-l2">Recetar</span></div><span class="pr-chev" aria-hidden="true">' + ic("pr-i-chev") + "</span></button>").join("");
        $("pr-b-r").innerHTML = sec("Pacientes", px) + sec("Herramientas", he) + sec("Medicamentos", md) + (esp() === "anest" ? (px || he || md ? "" : '<p class="pr-mut">Nada coincide con «' + esc(crudo.slice(0, 40)) + "».</p>") : '<button type="button" class="btn btn-secondary" data-pr="b-app">Buscar «' + esc(crudo.slice(0, 40)) + "» en " + ES[esp()][1] + "</button>"); /* Anest no tiene buscador */
      };
      $("pr-b-q").addEventListener("input", act); act();
    });
  }

  /* ==================================================== v1.74 · Nuevo ingreso con (+) en la página principal */
  const NI_CHIPS = {
    pa: ["Inicio súbito", "Inicio insidioso", "Evolución progresiva", "Sin tratamientos previos", "Automedicación previa"],
    qx: ["Niega quirúrgicos", "Niega traumáticos", "Niega transfusiones"],
    ahf: ["Interrogados y negados", "DM2", "HAS", "Cardiopatía", "Cáncer"],
    ef: ["Alerta, orientado", "Cardiopulmonar sin compromiso", "Abdomen blando, depresible", "Sin datos de irritación peritoneal", "Neurovascular distal íntegro"],
    pron: ["Bueno para la vida y la función", "Bueno para la vida, reservado para la función", "Reservado a evolución", "Malo para la vida y la función"]
  };
  const NI_CRON = ["Niega", "DM2", "HAS", "Dislipidemia", "Asma / EPOC", "Cardiopatía", "ERC"];
  const NI_EJ = {
    pedi: "Mateo Ruiz 3 años 14.5 kg niega alergias crup leve",
    gyo: "María López 28 años 38.4 SDG G2 P1 cama 3 niega alergias trabajo de parto",
    tyo: "Rosa Pérez López 61 F 58 kg cama 4 alergia penicilina fractura de cadera derecha"
  };
  function mapAlergiasIngreso(r) {
    const clases = [], extras = [];
    if (!r || !r.alergias || r.alergias === "Negadas") return { estado: r && r.alergias === "Negadas" ? "niega" : "", clases, texto: "" };
    const reglas = [
      [/penicil|amoxic|ampicil|diclox|piperacil|betalact/, "betalactamico_penicilina"],
      [/cefalosp|ceftriax|cefalex|cefotax|cefepim|cefazol/, "betalactamico_cefalosporina"],
      [/sulfa|trimetoprim|\btmp\b|bactrim/, "sulfonamida"],
      [/\baine|ibuprof|ketorol|naprox|diclofen|meloxic|celecox|indomet/, "aine"],
      [/aspirin|\baas\b|salicil/, "salicilato"],
      [/metamiz|dipiron|pirazol/, "pirazolona"],
      [/tramad|morfin|opioid|codein|fentanil|bupren/, "opioide"],
      [/macrol|azitrom|claritrom|eritrom/, "macrolido"],
      [/ciprofl|levofl|moxifl|quinol/, "fluoroquinolona"],
      [/tetracic|doxicic/, "tetraciclina"],
      [/gentam|amikac|aminogluc/, "aminoglucosido"],
      [/clindam|lincom/, "lincosamida"],
      [/paracetam|acetamin/, "paracetamol"],
      [/benzodiac|diazep|clonazep|lorazep|alprazol|midazol/, "benzodiacepina"],
      [/estatin|atorvast|rosuvast|simvast/, "estatina"],
      [/cortic|dexamet|prednis|hidrocort/, "corticoide"],
      [/lidocain|bupivac|ropivac|mepivac/, "anestesico_amida"],
      [/heparin|enoxap/, "heparina"]
    ];
    String(r.alergias).split(/[,;]+|\s+y\s+/i).map((x) => x.trim()).filter(Boolean).forEach((t) => {
      const k = norm(t);
      let peg = false;
      reglas.forEach(([re, c]) => { if (re.test(k)) { if (!clases.includes(c)) clases.push(c); peg = true; } });
      if (!peg) extras.push(t);
    });
    if (r.betalactamico && !clases.includes("betalactamico_penicilina")) clases.push("betalactamico_penicilina");
    return { estado: "si", clases, texto: extras.join(", ") };
  }
  function validarIngreso(f) {
    const err = [];
    const nom = String(f.nombres || "").trim(), ape = String(f.apellidos || "").trim();
    if (!nom || !ape) err.push({ campo: nom ? "pr-ni-ape" : "pr-ni-nom", msg: "Escribe nombre y apellidos del paciente." });
    const rango = (val, min, max, id, nomC) => {
      const s = String(val === undefined || val === null ? "" : val).trim();
      if (!s) return;
      const n = Number(s);
      if (!Number.isFinite(n) || n < min || n > max) err.push({ campo: id, msg: nomC + " fuera de rango (" + min + "–" + max + ")." });
    };
    rango(f.edad, 0, f.edadUnidad === "m" ? 240 : 125, "pr-ni-edad", "Edad");
    rango(f.peso, 0.3, 350, "pr-ni-peso", "Peso (kg)");
    rango(f.talla, 25, 250, "pr-ni-talla", "Talla (cm)");
    rango(f.fc, 20, 260, "pr-ni-fc", "FC");
    rango(f.fr, 4, 90, "pr-ni-fr", "FR");
    rango(f.temp, 30, 44, "pr-ni-temp", "Temperatura");
    rango(f.spo2, 40, 100, "pr-ni-spo2", "SatO₂");
    rango(f.glu, 15, 1500, "pr-ni-glu", "Glucosa");
    if (String(f.ta || "").trim() && !/^\d{2,3}\s*\/\s*\d{2,3}$/.test(String(f.ta).trim())) err.push({ campo: "pr-ni-ta", msg: "Escribe la TA como 120/80." });
    if (f.alergiaEstado === "si" && !(f.alergiasClases || []).length && !String(f.alergiasTexto || "").trim()) err.push({ campo: "pr-ni-al-txt", msg: "Marca o escribe a qué es alérgico." });
    return err;
  }
  function armarHcIngreso(f, hoy, appId, alLista) {
    const n = (v) => { const s = String(v === undefined || v === null ? "" : v).trim(); if (!s) return null; const x = Number(s); return Number.isFinite(x) ? x : null; };
    const neg = !!f.negResto;
    const est = (tiene, niega) => (tiene ? "positivo" : (niega || neg ? "negado" : "no interrogado"));
    const alNombres = (f.alergiasClases || []).map((c) => { const x = (alLista || []).find((a) => a[0] === c); return x ? x[1] : c; });
    if (String(f.alergiasTexto || "").trim()) alNombres.push(String(f.alergiasTexto).trim());
    const alStr = alNombres.join(", ");
    const alEst = f.alergiaEstado === "si" && alStr ? "positivo" : f.alergiaEstado === "niega" ? "negadas" : (neg ? "negadas" : "no interrogado");
    const cron = (f.cronicas || []).filter((x) => x !== "Niega");
    const cronNiega = (f.cronicas || []).includes("Niega") && !cron.length && !String(f.enfOtras || "").trim();
    const enfTxt = cron.concat(String(f.enfOtras || "").trim() ? [String(f.enfOtras).trim()] : []).join("; ");
    const qxTxt = String(f.qx || "").trim(), medsTxt = String(f.meds || "").trim(), ahfTxt = String(f.ahf || "").trim();
    const tabTxt = String(f.tabaco || "").trim(), alcTxt = String(f.alcohol || "").trim();
    const tabPos = !!tabTxt && !/^negad/i.test(tabTxt), alcPos = !!alcTxt && !/^negad/i.test(alcTxt);
    const apnpTiene = tabPos || alcPos, apnpNiega = (!apnpTiene) && (/^negad/i.test(tabTxt) || /^negad/i.test(alcTxt));
    const appTiene = !!(enfTxt || qxTxt || medsTxt || alEst === "positivo");
    const appNiega = !appTiene && (cronNiega || alEst === "negadas");
    const g = n(f.g), p = n(f.p), c = n(f.c), a = n(f.a);
    const embTxt = f.sexo === "F" && f.embarazo && f.embarazo !== "no" ? (f.embarazo === "embarazo" ? "Embarazo actual" + (f.sdg ? " (" + f.sdg + " SDG)" : "") : "Lactancia") : "";
    const agoTiene = f.sexo === "F" && (g !== null || p !== null || c !== null || a !== null || !!embTxt);
    const agoEst = f.sexo === "M" ? "no aplica" : (agoTiene ? "positivo" : (f.embarazo === "no" || neg ? "negado" : "no interrogado"));
    const paTexto = [f.pa, f.tratPrevios ? "Tratamientos previos: " + f.tratPrevios : ""].filter((x) => String(x || "").trim()).join("\n");
    const paCompleto = [f.motivo, paTexto].filter((x) => String(x || "").trim()).join("\n");
    const taRaw = String(f.ta || "").trim(), taM = taRaw.match(/^(\d{2,3})\s*\/\s*(\d{2,3})$/);
    const pesoKg = n(f.peso), tallaCm = n(f.talla);
    const imc = pesoKg && tallaCm && tallaCm >= 40 ? Math.round((pesoKg / ((tallaCm / 100) * (tallaCm / 100))) * 10) / 10 : null;
    const exReg = [f.ef, f.efOk ? "Resto de exploración física sin alteraciones." : ""].filter((x) => String(x || "").trim()).join("\n");
    const exTiene = !!(taRaw || n(f.fc) || n(f.fr) || n(f.temp) || n(f.spo2) || n(f.glu) || pesoKg || tallaCm || String(f.mental || "").trim() || exReg);
    const sisEst = neg ? "negado" : "no interrogado", sis = {};
    ["cardiovascular", "respiratorio", "digestivo", "genitourinario", "endocrino", "hematologico", "musculoesqueletico", "nervioso", "piel", "psiquico", "sentidos"].forEach((k) => { sis[k] = { estado: sisEst, texto: "" }; });
    const dxTxt = String(f.dx || "").trim(), estTxt = String(f.estudios || "").trim(), planTxt = String(f.plan || "").trim(), pronTxt = String(f.pron || "").trim();
    const edadVal = n(f.edad);
    return {
      identificacion: {
        fnac: String(f.fechaNac || "").trim(),
        edad: { valor: edadVal, unidad: f.edadUnidad === "m" ? "m" : "a" },
        sexo: String(f.sexo || ""),
        interrogatorio: String(f.interrogatorio || "directo"),
        ocupacion: String(f.ocupacion || "").trim(),
        extendida: null
      },
      ahf: { estado: /^interrogados y negados$/i.test(ahfTxt) ? "negado" : est(!!ahfTxt, false), items: [], texto: ahfTxt },
      apnp: {
        estado: est(apnpTiene, apnpNiega),
        tabaquismo: { estado: tabTxt, cigDia: null, anios: null, it: null },
        alcohol: { estado: alcPos ? "positivo" : (/^negad/i.test(alcTxt) ? "negado" : ""), texto: alcTxt },
        sustancias: { estado: "", texto: "" },
        vivienda: "", alimentacion: "", actividadFisica: "", inmunizaciones: "", zoonosis: "", texto: ""
      },
      app: {
        estado: est(appTiene, appNiega),
        cronicos: enfTxt ? [{ texto: enfTxt, cie10: { codigo: "", texto: "" }, desde: "", tratamiento: "" }] : [],
        quirurgicos: qxTxt ? [{ texto: qxTxt, fecha: "", detalle: "" }] : [],
        traumaticos: [], transfusionales: [], hospitalizaciones: [],
        alergias: { estado: alEst, items: alEst === "positivo" ? alNombres.map((ag) => ({ agente: ag, reaccion: "", gravedad: "" })) : [] },
        medicamentos: medsTxt ? [{ nombre: medsTxt, dosis: "", via: "", frecuencia: "" }] : [],
        texto: ""
      },
      ago: { estado: agoEst, menarca: null, ritmo: "", fum: "", ivsa: null, g, p, c, a, e: null, mpf: "", citologia: "", mastografia: "", menopausia: null, texto: embTxt },
      padecimientoActual: { inicio: "", texto: paCompleto },
      sistemas: sis,
      exploracion: {
        signos: { taS: taM ? Number(taM[1]) : null, taD: taM ? Number(taM[2]) : null, fc: n(f.fc), fr: n(f.fr), temp_c: n(f.temp), spo2: n(f.spo2), glucosa_mgdl: n(f.glu), peso_kg: pesoKg, talla_cm: tallaCm, imc },
        habitus: String(f.mental || "").trim(), cabeza: "", cuello: "", torax: "", abdomen: "", genitales: "", extremidades: "", neurologico: "", piel: ""
      },
      resultadosPrevios: estTxt ? [{ fecha: hoy, estudio: "Estudios de ingreso", resultado: estTxt }] : [],
      diagnosticos: dxTxt ? [{ texto: dxTxt, cie10: { codigo: String(f.cie10 || "").trim(), texto: dxTxt }, tipo: "principal", certeza: "presuntivo" }] : [],
      plan: { texto: planTxt, estudios: "", interconsultas: "", tratamiento: "" },
      pronostico: { vida: "", funcion: "", texto: pronTxt },
      estadoSecciones: {
        padecimientoActual: paCompleto ? "positivo" : "no interrogado",
        exploracion: exTiene ? "positivo" : "no interrogado",
        resultadosPrevios: estTxt ? "positivo" : "no interrogado",
        diagnosticos: dxTxt ? "positivo" : "no interrogado",
        plan: planTxt ? "positivo" : "no interrogado",
        pronostico: pronTxt ? "positivo" : "no interrogado"
      },
      extensiones: {
        contacto: { fechaNac: String(f.fechaNac || "").trim(), ocupacion: String(f.ocupacion || "").trim() },
        pa: { motivo: String(f.motivo || "").trim(), evolucion: "", texto: paTexto },
        sistemasEstado: sisEst, sistemasNota: "", taTexto: taRaw, exRegional: exReg, dxRazonamiento: "",
        ingreso: { cama: String(f.cama || "").trim(), servicio: String(f.servicio || "").trim(), especialidad: appId || "" }
      }
    };
  }
  function niChipsHtml(clave, destinoId) {
    return '<div class="pr-ni-chips">' + NI_CHIPS[clave].map((txt) => '<button type="button" class="pr-ni-chip" data-pr="ni-chip" data-dst="' + destinoId + '" data-txt="' + esc(txt) + '" aria-pressed="false">' + esc(txt) + "</button>").join("") + "</div>";
  }
  function abrirIngreso() {
    const B = S.base, e = esp(), el = $("pr-ingreso");
    if (!B || !B.abierta() || !el) return;
    const alBtn = (a) => '<button type="button" class="pill" data-pr="ni-al" data-al="' + a[0] + '" aria-pressed="false">' + esc(a[1]) + "</button>";
    const alTop = B.alergias.slice(0, 4), alMas = B.alergias.slice(4);
    const ej = NI_EJ[e] || "Rosa Pérez López 61 F 58 kg 155 cm cama 4 alergia penicilina neumonía";
    const sub = (esEstudiante() ? "Caso de práctica · " : "") + "Historia clínica NOM-004 · " + ES[e][0];
    el.innerHTML =
      '<div class="pr-tira" id="pr-ni-tira">' +
        '<button type="button" class="pr-volver" data-pr="ni-atras" aria-label="Volver">' + ic("i-back") + "<span>Volver</span></button>" +
        '<div><b>Nuevo ingreso</b><span class="pr-chico pr-mut">' + esc(sub) + "</span></div>" +
        '<button type="button" class="btn btn-secondary btn-sm" data-pr="ni-limpiar">Limpiar hoja</button>' +
      "</div>" +
      '<div class="pr-cuerpo"><form id="pr-ni-form" class="pr-ni-wrap" autocomplete="off" novalidate>' +
        '<p class="pr-ni-intro">Captura al paciente nuevo y su <strong>Historia clínica NOM-004</strong> en una sola hoja. Queda <strong>cifrada solo en este equipo</strong>; nada va a la IA.</p>' +
        '<div class="pr-ni-cap"><label for="pr-ni-cap-t">Escríbelo todo junto</label><textarea id="pr-ni-cap-t" rows="2" autocomplete="off" autocapitalize="sentences" spellcheck="false" enterkeyhint="done" placeholder="' + esc(ej) + '"></textarea><p class="pr-ni-cap-r" id="pr-ni-cap-r" role="status" aria-live="polite">Escribe o dicta con el micrófono de tu teclado: abajo se llena solo. Revísalo y guarda.</p></div>' +

        '<section class="pr-ni-sec"><h4>1. Paciente</h4>' +
          '<div class="pr-ni-g2"><label class="pr-campo"><span>Nombre(s)</span><input type="text" id="pr-ni-nom" maxlength="80" placeholder="Rosa María"></label><label class="pr-campo"><span>Apellidos</span><input type="text" id="pr-ni-ape" maxlength="80" placeholder="Pérez López"></label></div>' +
          '<div class="pr-ni-g2"><label class="pr-campo"><span>Edad</span><input type="number" id="pr-ni-edad" inputmode="numeric" min="0" max="240" step="1" placeholder="45"></label><label class="pr-campo"><span>Unidad</span><select id="pr-ni-euni"><option value="a">años</option><option value="m">meses</option></select></label></div>' +
          '<div class="pr-ni-g2"><label class="pr-campo"><span>Sexo</span><select id="pr-ni-sexo"><option value="">Sin capturar</option><option value="F">Femenino</option><option value="M">Masculino</option></select></label><label class="pr-campo"><span>Cama / Exp.</span><input type="text" id="pr-ni-cama" maxlength="40" placeholder="Cama 14 / Exp. 004521"></label></div>' +
          '<div class="pr-ni-g2"><label class="pr-campo"><span>Servicio</span><input type="text" id="pr-ni-serv" maxlength="60" placeholder="' + esc("Urgencias / Piso de " + ES[e][0]) + '"></label><label class="pr-campo"><span>Interrogatorio</span><select id="pr-ni-interr"><option value="directo">Directo</option><option value="indirecto">Indirecto</option><option value="mixto">Mixto</option></select></label></div>' +
          '<div class="pr-ni-g2"><label class="pr-campo"><span>Fecha de nacimiento (opcional)</span><input type="date" id="pr-ni-fnac"></label><label class="pr-campo"><span>Ocupación</span><input type="text" id="pr-ni-ocup" maxlength="60" placeholder="Estudiante, comerciante…"></label></div>' +
        "</section>" +

        '<section class="pr-ni-sec"><h4>2. Motivo y padecimiento actual</h4>' +
          '<label class="pr-campo"><span>Motivo de ingreso</span><input type="text" id="pr-ni-motivo" placeholder="Dolor abdominal, disnea, traumatismo…"></label>' +
          '<div class="pr-campo"><label for="pr-ni-pa" style="display:block;margin-bottom:6px;font-size:13.5px;font-weight:550;color:var(--muted)">Padecimiento actual</label>' + niChipsHtml("pa", "pr-ni-pa") + '<textarea id="pr-ni-pa" placeholder="Inicio, evolución, síntomas acompañantes…"></textarea></div>' +
          '<label class="pr-campo"><span>Tratamientos previos</span><input type="text" id="pr-ni-trat" placeholder="Automedicación o manejo previo al ingreso"></label>' +
        "</section>" +

        '<section class="pr-ni-sec"><h4>3. Antecedentes</h4>' +
          '<label class="pr-campo"><span>Alergias (avisa al recetar)</span><select id="pr-ni-al-est"><option value="">Sin preguntar</option><option value="niega">Niega alergias</option><option value="si">Sí, es alérgico</option></select></label>' +
          '<div id="pr-ni-al-det" class="hidden" style="display:flex;flex-direction:column;gap:10px">' +
            '<div class="pr-campo"><span id="pr-ni-al-lbl">Alergias frecuentes</span><div class="pill-wrap" role="group" aria-labelledby="pr-ni-al-lbl">' + alTop.map(alBtn).join("") + "</div></div>" +
            '<details class="pr-mas-al" style="margin-top:0"><summary>Otras ' + alMas.length + ' alergias (metamizol, macrólidos, látex…)</summary><div class="pill-wrap" style="margin-top:8px">' + alMas.map(alBtn).join("") + "</div></details>" +
            '<label class="pr-campo"><span>¿A qué otra sustancia?</span><input type="text" id="pr-ni-al-txt" maxlength="120" placeholder="Ej. látex, mariscos, contraste"></label>' +
          "</div>" +
          '<div class="pr-campo"><span id="pr-ni-cron-lbl">Enfermedades crónicas</span><div class="pr-ni-chips" role="group" aria-labelledby="pr-ni-cron-lbl">' + NI_CRON.map((c) => '<button type="button" class="pr-ni-chip" data-pr="ni-cron" data-v="' + esc(c) + '" aria-pressed="false">' + esc(c) + "</button>").join("") + "</div></div>" +
          '<label class="pr-campo"><span>Otras enfermedades</span><input type="text" id="pr-ni-enf-otras" maxlength="120" placeholder="Ej. hipotiroidismo, epilepsia"></label>' +
          '<label class="pr-campo"><span>Medicamentos actuales</span><input type="text" id="pr-ni-meds" maxlength="200" placeholder="Ninguno / metformina 850 mg c/12 h"></label>' +
          '<div class="pr-campo"><label for="pr-ni-qx" style="display:block;margin-bottom:6px;font-size:13.5px;font-weight:550;color:var(--muted)">Quirúrgicos, traumáticos y transfusiones</label>' + niChipsHtml("qx", "pr-ni-qx") + '<input type="text" id="pr-ni-qx" placeholder="Apendicectomía, fracturas previas…"></div>' +
          '<div class="pr-campo"><label for="pr-ni-ahf" style="display:block;margin-bottom:6px;font-size:13.5px;font-weight:550;color:var(--muted)">Heredofamiliares</label>' + niChipsHtml("ahf", "pr-ni-ahf") + '<input type="text" id="pr-ni-ahf" placeholder="Madre con DM2, padre con HAS…"></div>' +
          '<div class="pr-ni-g2"><label class="pr-campo"><span>Tabaquismo</span><select id="pr-ni-tab"><option value="">Sin preguntar</option><option value="Negado">Negado</option><option value="Activo">Activo</option><option value="Exfumador">Exfumador</option></select></label><label class="pr-campo"><span>Alcoholismo</span><select id="pr-ni-alc"><option value="">Sin preguntar</option><option value="Negado">Negado</option><option value="Ocasional">Ocasional</option><option value="Frecuente">Frecuente</option></select></label></div>' +
          '<div id="pr-ni-emb-wrap" class="hidden" style="display:flex;flex-direction:column;gap:10px">' +
            '<div class="pr-ni-g2"><label class="pr-campo"><span>Embarazo / lactancia</span><select id="pr-ni-emb"><option value="">Sin preguntar</option><option value="no">No</option><option value="embarazo">Embarazo</option><option value="lactancia">Lactancia</option></select></label><label class="pr-campo"><span>SDG (si aplica)</span><input type="text" id="pr-ni-sdg" maxlength="12" placeholder="38.4"></label></div>' +
            '<div class="pr-ni-g4"><label class="pr-campo"><span>Gestas</span><input type="number" id="pr-ni-g" inputmode="numeric" min="0" max="25"></label><label class="pr-campo"><span>Partos</span><input type="number" id="pr-ni-p" inputmode="numeric" min="0" max="25"></label><label class="pr-campo"><span>Cesáreas</span><input type="number" id="pr-ni-c" inputmode="numeric" min="0" max="25"></label><label class="pr-campo"><span>Abortos</span><input type="number" id="pr-ni-a" inputmode="numeric" min="0" max="25"></label></div>' +
          "</div>" +
          '<label class="pr-ni-chk"><input type="checkbox" id="pr-ni-neg"><span>Lo que no anoté del interrogatorio: interrogado y negado</span></label>' +
        "</section>" +

        '<section class="pr-ni-sec"><h4>4. Signos vitales y somatometría</h4>' +
          '<div class="pr-ni-g4">' +
            '<label class="pr-campo"><span>TA (mmHg)</span><input type="text" id="pr-ni-ta" placeholder="120/80"></label>' +
            '<label class="pr-campo"><span>FC (lpm)</span><input type="number" id="pr-ni-fc" inputmode="numeric" placeholder="78"></label>' +
            '<label class="pr-campo"><span>FR (rpm)</span><input type="number" id="pr-ni-fr" inputmode="numeric" placeholder="18"></label>' +
            '<label class="pr-campo"><span>Temp (°C)</span><input type="number" id="pr-ni-temp" inputmode="decimal" step="0.1" placeholder="36.6"></label>' +
            '<label class="pr-campo"><span>SatO₂ (%)</span><input type="number" id="pr-ni-spo2" inputmode="numeric" placeholder="96"></label>' +
            '<label class="pr-campo"><span>Glucosa (mg/dL)</span><input type="number" id="pr-ni-glu" inputmode="numeric" placeholder="102"></label>' +
            '<label class="pr-campo"><span>Peso (kg)</span><input type="number" id="pr-ni-peso" inputmode="decimal" step="0.1" placeholder="70"></label>' +
            '<label class="pr-campo"><span>Talla (cm)</span><input type="number" id="pr-ni-talla" inputmode="numeric" step="1" placeholder="170"></label>' +
          "</div>" +
          '<p class="pr-ni-imc" id="pr-ni-imc" hidden></p>' +
          '<label class="pr-campo"><span>Estado de alerta / Glasgow</span><input type="text" id="pr-ni-mental" placeholder="Alerta, orientado, Glasgow 15/15"></label>' +
        "</section>" +

        '<section class="pr-ni-sec"><h4>5. Exploración física</h4>' +
          '<div class="pr-campo"><label for="pr-ni-ef" style="display:block;margin-bottom:6px;font-size:13.5px;font-weight:550;color:var(--muted)">Hallazgos de exploración física</label>' + niChipsHtml("ef", "pr-ni-ef") + '<textarea id="pr-ni-ef" placeholder="Hallazgos relevantes de la exploración…"></textarea></div>' +
          '<label class="pr-ni-chk"><input type="checkbox" id="pr-ni-ef-ok"><span>Resto de exploración física sin alteraciones</span></label>' +
        "</section>" +

        '<section class="pr-ni-sec"><h4>6. Estudios, diagnóstico y plan</h4>' +
          '<label class="pr-campo"><span>Estudios de laboratorio y gabinete</span><textarea id="pr-ni-estudios" placeholder="Biometría, química, radiografía, ECG…"></textarea></label>' +
          '<label class="pr-campo"><span>Diagnóstico de ingreso</span><input type="text" id="pr-ni-dx" placeholder="Escribe para buscar código CIE-10"></label><input type="hidden" id="pr-ni-cie10">' +
          '<label class="pr-campo"><span>Plan e indicaciones</span><textarea id="pr-ni-plan" placeholder="Ayuno, soluciones, analgesia, estudios, interconsultas…"></textarea></label>' +
          '<div class="pr-campo"><label for="pr-ni-pron" style="display:block;margin-bottom:6px;font-size:13.5px;font-weight:550;color:var(--muted)">Pronóstico</label>' + niChipsHtml("pron", "pr-ni-pron") + '<input type="text" id="pr-ni-pron" placeholder="Bueno para la vida, reservado para la función"></div>' +
        "</section>" +
      "</form></div>" +
      '<div class="pr-ni-foot"><div class="pr-ni-foot-in">' +
        '<p class="pr-error" id="pr-ni-error" role="alert" hidden></p>' +
        '<div class="pr-ni-btns">' +
          '<button type="button" class="btn btn-primary" id="pr-ni-save" data-pr="ni-guardar">Guardar ingreso</button>' +
          '<button type="button" class="btn btn-secondary" id="pr-ni-save-app" data-pr="ni-guardar-app">Guardar y abrir ' + esc(ES[e][1]) + "</button>" +
        "</div>" +
      "</div></div>";

    const limpiaErr = () => { const er = $("pr-ni-error"); if (er) { er.textContent = ""; er.hidden = true; } };
    const syncCond = () => {
      const esAl = $("pr-ni-al-est").value === "si";
      $("pr-ni-al-det").classList.toggle("hidden", !esAl);
      const esF = $("pr-ni-sexo").value === "F";
      $("pr-ni-emb-wrap").classList.toggle("hidden", !esF);
      const p = Number($("pr-ni-peso").value), t = Number($("pr-ni-talla").value), im = $("pr-ni-imc");
      if (Number.isFinite(p) && p > 0 && Number.isFinite(t) && t >= 40 && t <= 250) {
        const v = (p / ((t / 100) * (t / 100))).toFixed(1);
        im.textContent = "IMC calculado: " + v + " kg/m²"; im.hidden = false;
      } else { im.textContent = ""; im.hidden = true; }
    };
    let poniendoCap = false, tCap = 0;
    const ponCap = (id, val) => {
      const c = $(id); if (!c || c.dataset.niMano === "1") return;
      if (val === "" && c.dataset.niAuto !== "1") return;
      if (c.value !== val) { poniendoCap = true; try { c.value = val; } finally { poniendoCap = false; } }
      if (val === "") delete c.dataset.niAuto; else c.dataset.niAuto = "1";
    };
    const aplicaCap = () => {
      const C = window.RACaptura, txt = $("pr-ni-cap-t").value, res = $("pr-ni-cap-r"), AYUDA = "Escribe o dicta con el micrófono de tu teclado: abajo se llena solo. Revísalo y guarda.";
      if (!C || !txt.trim()) { res.textContent = AYUDA; res.className = "pr-ni-cap-r"; return; }
      const r = C.leer(txt, { pedi: e === "pedi", gyo: e === "gyo" }), L = C.resumen(r);
      if (r.nombre) { const sp = C.separaNombre(r.nombre); ponCap("pr-ni-nom", sp.nombres); ponCap("pr-ni-ape", sp.apellidos); }
      if (r.fnac) ponCap("pr-ni-fnac", r.fnac);
      if (r.edad !== null) {
        const u = r.unidad === "d" ? "m" : r.unidad, n = r.unidad === "d" ? Math.floor(r.edad / 30.4375) : r.edad;
        ponCap("pr-ni-edad", String(n)); ponCap("pr-ni-euni", u);
      }
      if (r.sexo) ponCap("pr-ni-sexo", r.sexo);
      if (r.peso !== null) ponCap("pr-ni-peso", String(r.peso));
      if (r.talla !== null) ponCap("pr-ni-talla", String(r.talla));
      if (r.cama || r.expediente) ponCap("pr-ni-cama", [r.cama, r.expediente ? "Exp. " + r.expediente : ""].filter(Boolean).join(" / "));
      if (r.sdg) { ponCap("pr-ni-sexo", "F"); ponCap("pr-ni-emb", "embarazo"); ponCap("pr-ni-sdg", r.sdg); }
      [["g", "pr-ni-g"], ["p", "pr-ni-p"], ["c", "pr-ni-c"], ["a", "pr-ni-a"]].forEach(([k, id]) => { if (r[k] !== null) ponCap(id, String(r[k])); });
      if (r.alergias) {
        const al = mapAlergiasIngreso(r);
        ponCap("pr-ni-al-est", al.estado);
        if (al.estado === "si") {
          document.querySelectorAll('#pr-ni-form [data-pr="ni-al"]').forEach((b) => {
            if (b.dataset.niMano === "1") return;
            const on = al.clases.includes(b.dataset.al);
            b.setAttribute("aria-pressed", String(on)); b.classList.toggle("active", on);
          });
          ponCap("pr-ni-al-txt", al.texto);
        }
      }
      if (r.dx) ponCap("pr-ni-dx", r.dx);
      syncCond(); limpiaErr();
      res.textContent = L.length ? L.join(" · ") : AYUDA;
      res.className = "pr-ni-cap-r" + (L.length ? " ya" : "");
      if (r.resto && r.resto.length) { const sp = document.createElement("span"); sp.className = "pr-ni-cap-no"; sp.textContent = "Esto no se llenó solo: " + r.resto.join(" · "); res.appendChild(sp); }
    };
    $("pr-ni-cap-t").addEventListener("input", () => { clearTimeout(tCap); tCap = setTimeout(aplicaCap, 180); });
    $("pr-ni-cap-t").addEventListener("keydown", (ev) => { if (ev.key === "Enter" && !ev.shiftKey && !ev.isComposing) { ev.preventDefault(); clearTimeout(tCap); aplicaCap(); $("pr-ni-cap-t").blur(); } });
    $("pr-ni-form").addEventListener("input", (ev) => {
      const c = ev.target;
      if (!poniendoCap && c && c.id && c.id !== "pr-ni-cap-t") { delete c.dataset.niAuto; if (c.value) c.dataset.niMano = "1"; else delete c.dataset.niMano; }
      syncCond(); limpiaErr();
    });
    $("pr-ni-form").addEventListener("change", () => { syncCond(); limpiaErr(); });
    $("pr-ni-dx").addEventListener("focus", () => B.cie10($("pr-ni-dx"), $("pr-ni-cie10")), { once: true });
    if (S.ingreso) restauraIngreso(S.ingreso);
    syncCond();
    abre("ingreso");
    $("pr-ni-cap-t").focus({ preventScroll: true });
  }
  function leeIngreso() {
    const v = (id) => ($(id) ? $(id).value : "");
    return {
      cap: v("pr-ni-cap-t"),
      nombres: v("pr-ni-nom").trim(), apellidos: v("pr-ni-ape").trim(),
      edad: v("pr-ni-edad").trim(), edadUnidad: v("pr-ni-euni") || "a", fechaNac: v("pr-ni-fnac").trim(),
      sexo: v("pr-ni-sexo"), cama: v("pr-ni-cama").trim(), servicio: v("pr-ni-serv").trim(),
      interrogatorio: v("pr-ni-interr") || "directo", ocupacion: v("pr-ni-ocup").trim(),
      motivo: v("pr-ni-motivo").trim(), pa: v("pr-ni-pa").trim(), tratPrevios: v("pr-ni-trat").trim(),
      alergiaEstado: v("pr-ni-al-est"),
      alergiasClases: [...document.querySelectorAll('#pr-ni-form [data-pr="ni-al"][aria-pressed="true"]')].map((x) => x.dataset.al),
      alergiasTexto: v("pr-ni-al-txt").trim(),
      cronicas: [...document.querySelectorAll('#pr-ni-form [data-pr="ni-cron"][aria-pressed="true"]')].map((x) => x.dataset.v),
      enfOtras: v("pr-ni-enf-otras").trim(), meds: v("pr-ni-meds").trim(), qx: v("pr-ni-qx").trim(), ahf: v("pr-ni-ahf").trim(),
      tabaco: v("pr-ni-tab"), alcohol: v("pr-ni-alc"),
      embarazo: v("pr-ni-emb"), sdg: v("pr-ni-sdg").trim(), g: v("pr-ni-g").trim(), p: v("pr-ni-p").trim(), c: v("pr-ni-c").trim(), a: v("pr-ni-a").trim(),
      negResto: !!($("pr-ni-neg") && $("pr-ni-neg").checked),
      ta: v("pr-ni-ta").trim(), fc: v("pr-ni-fc").trim(), fr: v("pr-ni-fr").trim(), temp: v("pr-ni-temp").trim(),
      spo2: v("pr-ni-spo2").trim(), glu: v("pr-ni-glu").trim(), peso: v("pr-ni-peso").trim(), talla: v("pr-ni-talla").trim(),
      mental: v("pr-ni-mental").trim(), ef: v("pr-ni-ef").trim(), efOk: !!($("pr-ni-ef-ok") && $("pr-ni-ef-ok").checked),
      estudios: v("pr-ni-estudios").trim(), dx: v("pr-ni-dx").trim(), cie10: v("pr-ni-cie10").trim(),
      plan: v("pr-ni-plan").trim(), pron: v("pr-ni-pron").trim()
    };
  }
  function restauraIngreso(d) {
    const ponV = (id, val) => { const c = $(id); if (c && val !== undefined && val !== null) c.value = String(val); };
    [["pr-ni-cap-t", d.cap], ["pr-ni-nom", d.nombres], ["pr-ni-ape", d.apellidos], ["pr-ni-edad", d.edad], ["pr-ni-euni", d.edadUnidad || "a"],
      ["pr-ni-fnac", d.fechaNac], ["pr-ni-sexo", d.sexo], ["pr-ni-cama", d.cama], ["pr-ni-serv", d.servicio], ["pr-ni-interr", d.interrogatorio || "directo"],
      ["pr-ni-ocup", d.ocupacion], ["pr-ni-motivo", d.motivo], ["pr-ni-pa", d.pa], ["pr-ni-trat", d.tratPrevios], ["pr-ni-al-est", d.alergiaEstado],
      ["pr-ni-al-txt", d.alergiasTexto], ["pr-ni-enf-otras", d.enfOtras], ["pr-ni-meds", d.meds], ["pr-ni-qx", d.qx], ["pr-ni-ahf", d.ahf],
      ["pr-ni-tab", d.tabaco], ["pr-ni-alc", d.alcohol], ["pr-ni-emb", d.embarazo], ["pr-ni-sdg", d.sdg], ["pr-ni-g", d.g], ["pr-ni-p", d.p],
      ["pr-ni-c", d.c], ["pr-ni-a", d.a], ["pr-ni-ta", d.ta], ["pr-ni-fc", d.fc], ["pr-ni-fr", d.fr], ["pr-ni-temp", d.temp], ["pr-ni-spo2", d.spo2],
      ["pr-ni-glu", d.glu], ["pr-ni-peso", d.peso], ["pr-ni-talla", d.talla], ["pr-ni-mental", d.mental], ["pr-ni-ef", d.ef], ["pr-ni-estudios", d.estudios],
      ["pr-ni-dx", d.dx], ["pr-ni-cie10", d.cie10], ["pr-ni-plan", d.plan], ["pr-ni-pron", d.pron]].forEach(([id, v]) => ponV(id, v));
    if ($("pr-ni-neg")) $("pr-ni-neg").checked = !!d.negResto;
    if ($("pr-ni-ef-ok")) $("pr-ni-ef-ok").checked = !!d.efOk;
    document.querySelectorAll('#pr-ni-form [data-pr="ni-al"]').forEach((b) => { const on = (d.alergiasClases || []).includes(b.dataset.al); b.setAttribute("aria-pressed", String(on)); b.classList.toggle("active", on); });
    document.querySelectorAll('#pr-ni-form [data-pr="ni-cron"]').forEach((b) => { const on = (d.cronicas || []).includes(b.dataset.v); b.setAttribute("aria-pressed", String(on)); });
  }
  function limpiarIngreso() {
    S.ingreso = null;
    if (!enCapa("ingreso")) return;
    $("pr-ni-form").reset();
    document.querySelectorAll('#pr-ni-form [aria-pressed="true"]').forEach((b) => { b.setAttribute("aria-pressed", "false"); b.classList.remove("active"); });
    document.querySelectorAll("#pr-ni-form [data-ni-auto], #pr-ni-form [data-ni-mano]").forEach((e) => { delete e.dataset.niAuto; delete e.dataset.niMano; });
    $("pr-ni-al-det").classList.add("hidden");
    $("pr-ni-emb-wrap").classList.add("hidden");
    $("pr-ni-imc").hidden = true;
    $("pr-ni-cap-r").textContent = "Escribe o dicta con el micrófono de tu teclado: abajo se llena solo. Revísalo y guarda.";
    $("pr-ni-cap-r").className = "pr-ni-cap-r";
    $("pr-ni-error").textContent = ""; $("pr-ni-error").hidden = true;
    $("pr-ni-cap-t").focus({ preventScroll: true });
  }
  async function guardarIngreso(abrirEsp) {
    const B = S.base, dice = (t) => { $("pr-ni-error").textContent = t; $("pr-ni-error").hidden = !t; };
    if (!B || !B.abierta() || S.guardando) return;
    const f = leeIngreso();
    /* Si escribió nombre completo en un solo campo, se separa antes de validar */
    if (f.nombres && !f.apellidos && /\s/.test(f.nombres) && window.RACaptura) {
      const sp = window.RACaptura.separaNombre(f.nombres);
      if (sp.nombres && sp.apellidos) { f.nombres = sp.nombres; f.apellidos = sp.apellidos; $("pr-ni-nom").value = sp.nombres; $("pr-ni-ape").value = sp.apellidos; }
    }
    const errs = validarIngreso(f);
    if (errs.length) {
      dice(errs[0].msg);
      const tgt = $(errs[0].campo); if (tgt) { tgt.scrollIntoView({ block: "center" }); tgt.focus(); }
      return;
    }
    dice("");
    let px = null;
    const igual = B.pacientes().find((p) => norm(nombrePx(p)) === norm(f.nombres + " " + f.apellidos));
    if (igual) {
      const usar = await B.confirmar("Ya tienes a " + nombrePx(igual), "Confirma para guardar este ingreso en su expediente. Si es otra persona, cancela y agrega su segundo apellido o su cama.");
      if (!usar) { dice("Ese nombre ya existe. Agrega su segundo apellido o algo que lo distinga."); $("pr-ni-ape").focus(); return; }
      px = igual;
    }
    S.guardando = true;
    const btn1 = $("pr-ni-save"), btn2 = $("pr-ni-save-app");
    if (btn1) btn1.disabled = true; if (btn2) btn2.disabled = true;
    try {
      if (!px) {
        px = await B.guardarPaciente({
          nombres: f.nombres, apellidos: f.apellidos,
          edad: f.edadUnidad === "m" ? "" : f.edad,
          edadMeses: f.edadUnidad === "m" ? f.edad : "",
          fechaNac: f.fechaNac, sexo: f.sexo, peso: f.peso, talla: f.talla,
          embarazo: f.sexo === "F" && f.embarazo === "embarazo",
          lactancia: f.sexo === "F" && f.embarazo === "lactancia",
          alergiasClases: f.alergiaEstado === "si" ? f.alergiasClases : [],
          alergiasTexto: f.alergiaEstado === "si" ? f.alergiasTexto : "",
          practica: esEstudiante()
        });
      }
      const hcDoc = armarHcIngreso(f, B.hoy(), esp(), B.alergias);
      const savedHc = await B.guardarHc(px.id, hcDoc);
      S.ingreso = null;
      $("pr-ingreso").innerHTML = "";
      cierra("ingreso");
      if (abrirEsp) {
        atender(px.id, esp());
        if (S.consulta && (f.dx || f.plan || f.motivo || f.ef)) {
          if (f.dx && !S.consulta.dx) { S.consulta.dx = f.dx; S.consulta.cie10 = f.cie10; }
          if (f.plan && !S.consulta.plan) S.consulta.plan = f.plan;
          if (!S.consulta.nota && (f.motivo || f.pa)) S.consulta.nota = [f.motivo, f.pa].filter(Boolean).join("\n");
          pintaConsulta(); marcaCambio();
        }
        abrirApp(esp());
        B.toast("Ingreso guardado (" + savedHc.folio + "). Abriendo " + ES[esp()][1] + "…");
      } else {
        prepara(esp());
        B.abrirExpediente(px.id);
        B.toast("Ingreso guardado (" + savedHc.folio + ") en el expediente de " + nombrePx(px) + ".");
      }
    } catch (e) {
      dice((e && e.message) || "No se pudo guardar el ingreso. Tus datos siguen aquí.");
      if (btn1) btn1.disabled = false; if (btn2) btn2.disabled = false;
    } finally {
      S.guardando = false;
    }
  }

  /* ==================================================== Toques */
  function alToque(ev) {
    const b = ev.target.closest ? ev.target.closest("[data-pr]") : null;
    if (!b || !S.base || b === document.documentElement) return;
    const a = b.dataset.pr, B = S.base;
    if (a === "tab") ve(b.dataset.tab);
    else if (a === "rol") { pon(K.rol, b.dataset.r); if (!B.hayCuenta()) { const e = espDestino(); if (e) pon(K.esp, e); S.reg.paso = e ? 2 : 1; pinta(); } else { const f = S.trasRol; S.trasRol = null; cierra("hoja"); if (f) f(); else { S.firma = ""; ["pr-mas", "pr-estudio"].forEach((x) => { $(x).dataset.f = ""; }); B.renderAll(); B.toast("Listo: " + ROLES[rol()][0] + "."); } } }
    else if (a === "reg-esp") { pon(K.esp, b.dataset.e); S.reg.paso = 2; pinta(); }
    else if (a === "reg-atras") { S.reg.paso = Math.max(0, S.reg.paso - 1); pinta(); }
    else if (a === "activar") { if (!B.abierta()) { B.setTab("inicio"); B.toast("Entra con tu PIN para activarla."); try { localStorage.removeItem(K.activa); } catch (_) {} S.invitado = false; } else window.RAPrincipal.invitar(); }
    else if (a === "clasica") { pon(K.activa, "0"); window.location.reload(); }
    else if (a === "oauth") {
      const u = S.base.oauthUrl ? S.base.oauthUrl(b.dataset.prov, { rol: lee(K.rol) || "", esp: lee(K.esp) || "", modo: "registro" }) : "";
      if (u) window.location.href = u;
      else B.toast("No se pudo iniciar el acceso con " + (PROVS[b.dataset.prov] || "ese proveedor") + ".");
    }
    else if (a === "respaldo") recuperar();
    else if (a === "pin") B.crearPin();
    else if (a === "ahora-no") { pon(K.activa, "0"); cierra("hoja"); }
    else if (a === "cambiar") cambiarEsp();
    else if (a === "elegir-esp") elegida(b.dataset.e);
    else if (a === "app") abrirApp(S.consulta ? S.consulta.esp : esp());
    else if (a === "herr") { const e = S.consulta ? S.consulta.esp : esp(); abrirApp(e, ES[e][2][+b.dataset.i][1]); }
    else if (a === "pag") abrirPag(b.dataset.k);
    else if (a === "p-atras") cierra("panel");
    else if (a === "reintentar") reintenta();
    else if (a === "px") B.abrirExpediente(b.dataset.id);
    else if (a === "seguir") atender(b.dataset.id);
    else if (a === "recibir") B.abrirPendiente();
    else if (a === "probar") probar();
    else if (a === "cita") B.abrirCita(b.dataset.id);
    else if (a === "nueva") quien();
    else if (a === "nuevo") quien(true);
    else if (a === "ingreso") abrirIngreso();
    else if (a === "ni-atras") cierra("ingreso");
    else if (a === "ni-limpiar") limpiarIngreso();
    else if (a === "ni-guardar") guardarIngreso(false);
    else if (a === "ni-guardar-app") guardarIngreso(true);
    else if (a === "ni-al") { const on = b.getAttribute("aria-pressed") !== "true"; b.setAttribute("aria-pressed", String(on)); b.classList.toggle("active", on); b.dataset.niMano = "1"; const er = $("pr-ni-error"); if (er) { er.textContent = ""; er.hidden = true; } }
    else if (a === "ni-cron") {
      const on = b.getAttribute("aria-pressed") !== "true";
      if (b.dataset.v === "Niega" && on) document.querySelectorAll('#pr-ni-form [data-pr="ni-cron"]').forEach((x) => { if (x !== b) x.setAttribute("aria-pressed", "false"); });
      else if (on) { const n = document.querySelector('#pr-ni-form [data-pr="ni-cron"][data-v="Niega"]'); if (n) n.setAttribute("aria-pressed", "false"); }
      b.setAttribute("aria-pressed", String(on));
    }
    else if (a === "ni-chip") {
      const dst = $(b.dataset.dst), txt = b.dataset.txt || "";
      if (dst && txt) {
        const cur = dst.value.trim(), ya = norm(cur).includes(norm(txt));
        if (!ya) { dst.value = cur ? cur + (/[.;:]$/.test(cur) ? " " : "; ") + txt : txt; b.setAttribute("aria-pressed", "true"); }
        else b.setAttribute("aria-pressed", "false");
        dst.dataset.niMano = "1";
      }
    }
    else if (a === "q-nuevo") formNuevo();
    else if (a === "q-px") { cierra("hoja"); atender(b.dataset.id); }
    else if (a === "q-al" || a === "q-sexo") { const on = b.getAttribute("aria-pressed") !== "true"; if (a === "q-sexo") document.querySelectorAll('[data-pr="q-sexo"]').forEach((x) => { x.setAttribute("aria-pressed", "false"); x.classList.remove("active"); }); b.setAttribute("aria-pressed", String(on)); b.classList.toggle("active", on); }
    else if (a === "c-atras") cierra("consulta");
    else if (a === "guardar") guardar(false);
    else if (a === "guardar-rx") guardar(true);
    else if (a === "quita-extra") { S.consulta.extra = null; pintaExtra(); marcaCambio(); }
    else if (a === "completa") { const c = leeConsulta(), x = c.extra || {}; guardaYa(); S.deCompleta = c.pxId; B.notaCompleta({ tipo: x.tipo, motivo: x.motivo, signos: x.signos, exploracion: x.exploracion, pronostico: x.pronostico, subjetivo: c.nota, diagnostico: c.dx, cie10: c.cie10, plan: c.plan }, c.pxId); }
    else if (a === "buscar") buscar();
    else if (a === "b-px") { cierra("hoja"); B.abrirExpediente(b.dataset.id); }
    else if (a === "b-herr") { cierra("hoja"); const h = ES[b.dataset.e][2][+b.dataset.i]; abrirApp(b.dataset.e, h ? h[1] : ""); }
    else if (a === "b-med") { cierra("hoja"); B.buscarMedicamento(b.dataset.m); ve("receta"); }
    else if (a === "b-app") { const t = $("pr-b-q").value.trim(); cierra("hoja"); abrirApp(esp(), "", t); }
    else if (a === "agenda") B.abrirAgenda();
    else if (a === "caja") B.abrirCaja();
    else if (a === "perfil") ve("perfil");
    else if (a === "guia-ok") { pon(K.guia, "1"); S.firma = ""; pinta(); }
    else if (a === "guia") hojaGuia();
    else if (a === "hoja-cerrar") cierra("hoja");
    else if (a === "quien-soy") hoja('<h2 class="pr-h2">¿Quién eres?</h2><p class="pr-mut">Cambia lo que ves primero. Tus datos no se tocan.</p>' + rolesHtml(rol()) + '<button type="button" class="pr-liga" data-pr="clasica">Usar la vista clásica del Recetario</button>');
    else if (a === "tema") { B.tema(); $("pr-mas").dataset.f = ""; pinta(); temaEnMarcos(); }
    else if (a === "cerrar") B.bloquear();
  }
  function temaEnMarcos() { const o = document.body.classList.contains("dark"); Object.keys(S.marcos).forEach((k) => { try { S.marcos[k].el.contentDocument.body.classList.toggle("dark", o); } catch (_) {} }); }

  /* ==================================================== Sesión */
  function alAbrir() {
    S.base.leerBorradores().then((x) => {
      S.borradores = x && typeof x === "object" ? x : {};
      const r = S.retomar, v = S.vuelve;
      S.retomar = S.vuelve = null;
      if (r && S.base.pacientes().some((p) => p.id === r)) atender(r); else { S.firma = ""; pinta(); }
      /* Se bloqueó sola con una app abierta: regresa a la app, tal como estaba */
      if (v && S.marcos[v.clave] && !S.panel && v.px === (S.consulta ? S.consulta.pxId : "")) { S.panel = v; muestraPanel(); }
    }).catch(() => { S.borradores = {}; });
    prepara(esp());
  }
  /* Al bloquear nada del paciente queda a la vista; la consulta abierta se retoma con el PIN */
  function antesDeBloquear(razon) {
    if (!S.base || S.pausa || !activa()) return;
    S.auto = /sin uso|segundo plano/.test(String(razon || ""));
    if (S.panel) traeNota(true);
    if (S.consulta) S.retomar = S.consulta.pxId;
    S.vuelve = S.auto && S.panel && S.panel.app ? S.panel : null;
    guardaYa();
  }
  /* Si se bloqueó sola (5 min sin uso o 60 s en segundo plano), las apps siguen vivas pero ocultas y regresan tal cual: no se pierde una grabación
     ni lo que ibas llenando. Una clase o Las 5 no tienen datos de pacientes: siguen a la vista. Si cierras tú la sesión, se cierra todo */
  function alCerrar() {
    clearTimeout(S.tGuarda); clearTimeout(S.tPrepara);
    const queda = S.auto && S.panel && !S.panel.app && S.panel.clave !== "pag:apps";
    S.consulta = null; S.ingreso = null; S.borradores = {}; S.firma = "";
    S.capas = S.capas.filter((c) => { if (queda && c.n === "panel") return true; $(EL[c.n]).classList.remove(c.n === "exp" ? "open" : "abierta"); return false; });
    if (!queda) { S.panel = null; escondeMarcos(); }
    if (!S.auto) Object.keys(S.marcos).forEach(quitaMarco);
    capasListas();
    ["pr-inicio", "pr-pacientes", "pr-consulta", "pr-ingreso", "pr-hoja"].concat(queda ? [] : "pr-p-tira").forEach((id) => { if ($(id)) $(id).innerHTML = ""; });
    $("pr-consulta").setAttribute("aria-label", "Consulta"); $("pr-ingreso").setAttribute("aria-label", "Nuevo ingreso"); if (!queda) $("pr-panel").setAttribute("aria-label", "App de tu especialidad");
    S.base.setTab("inicio");
  }

  window.RAPrincipal = {
    version: VERSION,
    activa,
    estudiante: () => activa() && esEstudiante(),
    abrir(app) { if (!activa() || !S.abierta || !ES[app]) return false; abrirApp(app); return true; },
    recibe,
    atender,
    antesDeBloquear,
    pinta,
    notaEmitida(pxId, aReceta) {
      if (!activa() || S.pausa || S.deCompleta !== pxId || (!S.borradores[pxId] && !(S.consulta && S.consulta.pxId === pxId))) return; /* solo si salió de «Nota completa»: otra nota del mismo paciente no se lleva la que estás escribiendo */
      S.deCompleta = "";
      delete S.borradores[pxId]; persiste("");
      if (S.consulta && S.consulta.pxId === pxId) { S.consulta = null; cierra("consulta"); if (!aReceta) S.base.abrirExpediente(pxId); }
    },
    pausa(x) { S.pausa = !!x; if (!x) S.firma = ""; },
    /* #registro, #registro=residente, #respaldo o retorno #oauth=... desde Google/Apple/Microsoft */
    registro(h) {
      const s = String(h || "");
      if (s === "#respaldo") {
        if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} }
        S.abrirRespaldo = true;
        try { window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search); } catch (_) {}
        return true;
      }
      if (/^#oauth(?:_error)?=/.test(s)) {
        const q = new URLSearchParams(s.slice(1)), prov = q.get("provider") || "", err = q.get("oauth_error") || "", ok = q.get("oauth") === "ok", r = q.get("rol") || "", e = q.get("esp") || "";
        if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} }
        if (r && ROLES[r] && !lee("ra_v1_receta_boveda")) pon(K.rol, r);
        if (e && ES[e] && !lee("ra_v1_receta_boveda")) pon(K.esp, e);
        if (err) {
          const nom = PROVS[prov] || "ese proveedor";
          S.oauth = {
            kind: err === "email_unverified" ? "danger" : "warn",
            msg: err === "provider_disabled" || err === "server_not_ready"
              ? "El acceso con " + nom + " todavía no está activo. Crea tu cuenta aquí abajo: tarda un minuto."
              : err === "cancelled"
              ? "Cancelaste el acceso con " + nom + ". Puedes intentarlo otra vez o crear tu cuenta aquí abajo."
              : "No se pudo completar el acceso con " + nom + ". Intenta de nuevo o crea tu cuenta aquí abajo."
          };
        } else if (ok) {
          S.oauth = { pending: true, prov, msg: "Confirmando tu sesión con " + (PROVS[prov] || "tu cuenta") + "…" };
        }
        try { window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search); } catch (_) {}
        return true;
      }
      const m = /^#registro(?:=(general|residente|estudiante))?$/.exec(s);
      if (!m) return false;
      if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} }
      if (m[1] && !lee("ra_v1_receta_boveda")) { pon(K.rol, m[1]); const e = espDestino(); if (e) pon(K.esp, e); S.reg.paso = aqui() ? 0 : Math.max(S.reg.paso, e ? 2 : 1); }
      try { window.history.replaceState(window.history.state, "", window.location.pathname + window.location.search); } catch (_) {}
      return true;
    },
    invitar() { S.invitado = true; if (lee(K.activa) === "0") { try { localStorage.removeItem(K.activa); } catch (_) {} } invita(); },
    iniciar(base) {
      S.base = base; arma(); pinta();
      if (!base.hayCuenta() && base.accesos) base.accesos().then((a) => { S.accesos = a; pinta(); }).catch(() => {});
      if (S.abrirRespaldo && !base.hayCuenta()) { S.abrirRespaldo = false; setTimeout(recuperar, 60); }
      if (S.oauth && S.oauth.pending && base.completarOauth) {
        const prov = S.oauth.prov;
        base.completarOauth(prov).then((u) => {
          S.oauth = { kind: "ok", msg: "" };
          S.reg.pintado = -1;
          pinta();
          if (u && u.email) base.toast("Conectado con " + (PROVS[prov] || "tu cuenta") + " (" + u.email + ").");
        }).catch(() => {
          S.oauth = { kind: "danger", msg: "No pudimos confirmar tu sesión con " + (PROVS[prov] || "tu cuenta") + ". Revisa que las cookies estén permitidas e intenta de nuevo." };
          S.reg.pintado = -1;
          pinta();
        });
      }
    },
    /* Puras, para el autodiagnóstico */
    util: { saludo, nombreCorto, agregado, juntar, extraTxt, dondeEsta, mismasIniciales, distinto, esDe, destinoValido, mapAlergiasIngreso, validarIngreso, armarHcIngreso, FICHAS, ES, ESTUDIO, CAMPO_NOTA, ROLES, PRACTICA, K }
  };
})();
