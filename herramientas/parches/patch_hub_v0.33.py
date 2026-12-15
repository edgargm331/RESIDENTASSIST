# -*- coding: utf-8 -*-
"""Hub v0.33 · Plan Consultorio (docs/PLAN-CONSULTORIO.md), pasos 1 y 2: modo Consultorio elegible.

Un solo cambio: un modo de inicio elegible que se recuerda en la clave nueva ra_v1_hub_modo
("guardia" por defecto; nada se escribe al abrir). En modo Consultorio, en teléfono (< 860 px):
  - Barra inferior Agenda · Pacientes · (+) · Guardia · Más (Guardia = las 21 apps + CIE-10; Más = Estudio y ajustes).
  - Agenda: semana en tira y accesos a la agenda cifrada del Recetario, nueva cita, citas en línea y Ritmo.
  - Pacientes: accesos al Recetario (pacientes, nuevo paciente, expediente, historia clínica, consentimiento).
  - Botón (+) con la hoja «¿Qué quieres hacer?»: Orden de estudios, Receta, Grabar consulta (Escriba 1.2 con
    #dictar en la especialidad elegida, clave nueva ra_v1_hub_escriba_app), Cita, Nota, Informe y Paciente.
    Cada opción abre la función que ya existe (Recetario v1.36 #accion=<id>, tras PIN o Face ID).
En computadora el modo Consultorio agrega las secciones Agenda y Pacientes y el botón «¿Qué quieres hacer?».
Selector de modo en «Más» (y en computadora, sección «Modo de inicio»). Sin datos de pacientes en el Hub.

Uso:  python herramientas/parches/patch_hub_v0.33.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("index.html")

# ------------------------------------------------------------------ versión
d.rep('<span class="ver-pill">v0.32</span>', '<span class="ver-pill">v0.33</span>', 1)
d.rep('font-size:13px;color:var(--gold-text)">v0.32</span>', 'font-size:13px;color:var(--gold-text)">v0.33</span>', 1)

# ------------------------------------------------------------------ íconos
d.rep('''    <symbol id="i-chevron" viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></symbol>
''', '''    <symbol id="i-chevron" viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></symbol>
    <symbol id="i-cal" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></symbol>
    <symbol id="i-users" viewBox="0 0 24 24"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></symbol>
    <symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
    <symbol id="i-mic" viewBox="0 0 24 24"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M19 10v1a7 7 0 0 1-14 0v-1M12 18v4M8 22h8"/></symbol>
    <symbol id="i-file" viewBox="0 0 24 24"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7z"/><path d="M14 2v5h5M9 13h6M9 17h6"/></symbol>
    <symbol id="i-flask" viewBox="0 0 24 24"><path d="M9 2h6M10 2v6.3L4.6 18.1A2 2 0 0 0 6.4 21h11.2a2 2 0 0 0 1.8-2.9L14 8.3V2"/><path d="M7.5 15h9"/></symbol>
    <symbol id="i-pill" viewBox="0 0 24 24"><path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z"/><path d="m8.5 8.5 7 7"/></symbol>
    <symbol id="i-user-plus" viewBox="0 0 24 24"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6M22 11h-6"/></symbol>
    <symbol id="i-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></symbol>
''', 1)

# ------------------------------------------------------------------ estilos
CSS = '''
    /* =======================================================
       Hub v0.33 · Plan Consultorio (docs/PLAN-CONSULTORIO.md, pasos 1 y 2): modo elegible ra_v1_hub_modo
    ======================================================= */
    #sec-agenda, #sec-pacientes, .ra-tabbar-cons, .cons-cie-slot { display: none; }
    @media (min-width: 860px) {
      body.ra-modo-consultorio #sec-agenda, body.ra-modo-consultorio #sec-pacientes { display: block; }
    }
    .cons-list { background: var(--card); border: 1px solid var(--line); border-radius: 22px; overflow: hidden; }
    .cons-row { display: flex; align-items: center; gap: 12px; min-height: 58px; padding: 8px 14px; border-bottom: 1px solid var(--line); color: var(--text); text-decoration: none; }
    .cons-row:last-child { border-bottom: 0; }
    .cons-row:active { background: var(--tint-2); }
    .cons-ico { width: 40px; height: 40px; border-radius: 12px; flex: none; display: flex; align-items: center; justify-content: center; color: var(--gold-text); background: var(--tint-2); border: 1px solid var(--line); }
    .cons-ico .ic { width: 20px; height: 20px; }
    .cons-txt { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px; }
    .cons-txt b { font-size: 15px; font-weight: 600; }
    .cons-txt small { font-size: 12px; color: var(--muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .cons-row > .ic { width: 16px; height: 16px; color: var(--muted); flex: none; }
    .cons-title { font-family: var(--font-display); font-size: 28px; font-weight: 600; letter-spacing: -0.015em; line-height: 1.1; margin: 2px 0 12px; }
    .cons-note { font-size: 13px; color: var(--text-2); margin: 0 0 12px; }
    .cons-days { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 6px; margin: 0 0 14px; }
    .cons-day { display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 8px 0; border-radius: 14px; border: 1px solid var(--line); background: var(--card); color: var(--text-2); font-size: 11px; text-decoration: none; text-transform: capitalize; }
    .cons-day b { font-size: 17px; color: var(--text); font-weight: 650; }
    .cons-day.hoy { border-color: var(--gold-line); background: var(--gold-soft); color: var(--gold-text); }
    .cons-day.hoy b { color: var(--gold-text); }
    .cons-mode { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; padding: 14px 16px; border-radius: 20px; background: var(--card); border: 1px solid var(--line); }
    .cons-mode-txt { min-width: 0; flex: 1 1 220px; display: flex; flex-direction: column; gap: 3px; }
    .cons-mode-txt b { font-size: 15px; }
    .cons-mode-txt small { font-size: 12.5px; color: var(--text-2); }
    .cons-grupo { margin-top: 14px; }
    .cons-grupo-lbl { display: block; font-family: var(--mono); font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); margin: 0 6px 8px; }
    .cons-esc-app { margin-top: 10px; }
    .cons-desk-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
    @media (max-width: 859.98px) {
      body.ra-tabs.ra-modo-consultorio #ra-tabbar { display: none; }
      body.ra-tabs.ra-modo-consultorio .ra-tabbar-cons { display: flex; }
      body.ra-tabs:not(.ra-modo-consultorio) .ra-tabbar-cons { display: none; }
      body.ra-tabs[data-ra-view="agenda"] #sec-agenda,
      body.ra-tabs[data-ra-view="agenda"] #sec-ritmo-hoy,
      body.ra-tabs[data-ra-view="pacientes"] #sec-pacientes,
      body.ra-tabs.ra-modo-consultorio[data-ra-view="mas"] #sec-estudio,
      body.ra-tabs[data-ra-view="mas"] #sec-modo { display: block; }
      body.ra-tabs #sec-agenda, body.ra-tabs #sec-pacientes, body.ra-tabs #sec-modo { padding-top: 18px; }
      body.ra-tabs[data-ra-view="agenda"] #sec-ritmo-hoy { order: 2; }
      body.ra-tabs #sec-modo { order: 2; }
      body.ra-tabs.ra-modo-consultorio #sec-estudio { order: 3; }
      body.ra-tabs #sec-nucleo { order: 4; }
      body.ra-tabs #sec-plan-workspace { order: 5; }
      body.ra-tabs.ra-modo-consultorio .cons-cie-slot { display: block; margin: 0 0 12px; }
      body.ra-tabs .cons-desk-actions { display: none; }
      .ra-tab-plus { flex: 0 0 64px; }
      .ra-plus-bubble { width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; background: var(--gold); color: var(--gold-ink, #0b0b0c); box-shadow: 0 6px 18px rgba(214, 165, 64, 0.35); margin-top: -18px; }
      .ra-plus-bubble .ic { width: 26px; height: 26px; stroke-width: 2.4; }
      .ra-tab-plus.active { background: none; }
    }
'''
d.rep("    }\n  </style>\n</head>", "    }\n" + CSS + "  </style>\n</head>", 1)

# ------------------------------------------------------------------ secciones nuevas (después de Ritmo hoy)
SECS = '''
    <!-- Hub v0.33 · Plan Consultorio (docs/PLAN-CONSULTORIO.md): sin datos de pacientes en el Hub; todo abre el Recetario cifrado -->
    <section class="sec" id="sec-agenda" aria-label="Agenda del consultorio">
      <h3 class="cons-title">Agenda</h3>
      <div class="cons-desk-actions"><button type="button" class="btn btn-primary btn-sm" id="btn-accion-desk"><svg class="ic"><use href="#i-plus"/></svg>¿Qué quieres hacer?</button></div>
      <div class="cons-days" id="cons-days" aria-label="Esta semana"></div>
      <div class="cons-list">
        <a class="cons-row" href="./apps/receta/#accion=agenda"><span class="cons-ico"><svg class="ic"><use href="#i-cal"/></svg></span><span class="cons-txt"><b>Agenda del consultorio</b><small>Tus citas, protegidas con tu PIN o Face ID</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        <a class="cons-row" href="./apps/receta/#accion=cita"><span class="cons-ico"><svg class="ic"><use href="#i-plus"/></svg></span><span class="cons-txt"><b>Nueva cita</b><small>Agenda a un paciente</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        <a class="cons-row" href="./citas/"><span class="cons-ico"><svg class="ic"><use href="#i-globe"/></svg></span><span class="cons-txt"><b>Citas en línea</b><small>La página donde tus pacientes reservan</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        <a class="cons-row" href="./apps/ritmo/"><span class="cons-ico"><svg class="ic"><use href="#i-clock"/></svg></span><span class="cons-txt"><b>Guardias y recordatorios</b><small>Rol, calendario y avisos (Ritmo)</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
      </div>
    </section>

    <section class="sec" id="sec-pacientes" aria-label="Pacientes del consultorio">
      <h3 class="cons-title">Pacientes</h3>
      <p class="cons-note">Los expedientes viven cifrados en el Recetario y se abren con tu PIN o Face ID.</p>
      <div class="cons-list">
        <a class="cons-row" href="./apps/receta/#accion=pacientes"><span class="cons-ico"><svg class="ic"><use href="#i-users"/></svg></span><span class="cons-txt"><b>Mis pacientes</b><small>Buscar, ver y editar fichas</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        <a class="cons-row" href="./apps/receta/#accion=paciente"><span class="cons-ico"><svg class="ic"><use href="#i-user-plus"/></svg></span><span class="cons-txt"><b>Nuevo paciente</b><small>Alta con alergias y antecedentes</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        <a class="cons-row" href="./apps/receta/#accion=expediente"><span class="cons-ico"><svg class="ic"><use href="#i-file"/></svg></span><span class="cons-txt"><b>Expediente clínico</b><small>Línea de tiempo, notas, estudios y gráficas</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        <a class="cons-row" href="./apps/receta/#accion=hc"><span class="cons-ico"><svg class="ic"><use href="#i-book"/></svg></span><span class="cons-txt"><b>Historia clínica</b><small>NOM-004 completa</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        <a class="cons-row" href="./apps/receta/#accion=consentimiento"><span class="cons-ico"><svg class="ic"><use href="#i-shield"/></svg></span><span class="cons-txt"><b>Consentimiento informado</b><small>NOM-004 §10.1</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
      </div>
    </section>

    <section class="sec" id="sec-modo" aria-label="Modo de inicio">
      <div class="cons-mode" id="hub-modo-card">
        <div class="cons-mode-txt"><b>¿Cómo usas Resident Assist?</b><small>Guardia: tus 21 apps primero. Consultorio: agenda, pacientes y el botón (+). Se guarda solo en este teléfono.</small></div>
        <div class="pills" id="hub-modo-pills" role="radiogroup" aria-label="Modo de inicio">
          <button type="button" class="pill" data-hub-modo="guardia" role="radio" aria-checked="true">Guardia</button>
          <button type="button" class="pill" data-hub-modo="consultorio" role="radio" aria-checked="false">Consultorio</button>
        </div>
      </div>
    </section>

    <section class="sec" id="sec-mas">'''
d.rep('''
    <section class="sec" id="sec-mas">''', SECS, 1)

# CIE-10 dentro de «Guardia» en modo Consultorio (teléfono)
d.rep('''          <span class="sec-kicker">02 · Directorio clínico</span>''', '''          <div class="cons-cie-slot" id="ra-cie-slot"></div>
          <span class="sec-kicker">02 · Directorio clínico</span>''', 1)

# ------------------------------------------------------------------ barra del consultorio y hoja (+)
BARRA = '''
  <nav class="ra-tabbar ra-tabbar-cons" id="ra-tabbar-cons" aria-label="Navegación del consultorio">
    <button type="button" class="ra-tab" data-ra-tab-cons="agenda"><svg class="ic"><use href="#i-cal"/></svg><span>Agenda</span></button>
    <button type="button" class="ra-tab" data-ra-tab-cons="pacientes"><svg class="ic"><use href="#i-users"/></svg><span>Pacientes</span></button>
    <button type="button" class="ra-tab ra-tab-plus" id="btn-accion-plus" aria-label="¿Qué quieres hacer?"><span class="ra-plus-bubble"><svg class="ic"><use href="#i-plus"/></svg></span></button>
    <button type="button" class="ra-tab" data-ra-tab-cons="apps"><svg class="ic"><use href="#i-grid"/></svg><span>Guardia</span></button>
    <button type="button" class="ra-tab" data-ra-tab-cons="mas"><svg class="ic"><use href="#i-menu"/></svg><span>Más</span></button>
  </nav>

  <footer class="site-foot">'''
d.rep('''
  <footer class="site-foot">''', BARRA, 1)

FILA = '<a class="cons-row" href="%s" data-accion="%s"><span class="cons-ico"><svg class="ic"><use href="#%s"/></svg></span><span class="cons-txt"><b>%s</b><small%s>%s</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>'
def fila(href, acc, ico, titulo, sub, sub_id=""):
    return FILA % (href, acc, ico, titulo, (' id="%s"' % sub_id) if sub_id else "", sub)

HOJA = '''  <!-- HOJA «¿QUÉ QUIERES HACER?» (Hub v0.33 · Plan Consultorio paso 2) -->
  <div class="modal-backdrop" id="modal-accion">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="accion-title">
      <div class="modal-grab"></div>
      <div class="modal-head">
        <h3 id="accion-title">¿Qué quieres hacer?</h3>
        <button type="button" class="hbtn hbtn-round" id="btn-close-accion" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="cfg-help">Cada opción abre la herramienta que ya usas. El paciente se elige dentro del Recetario, con tu PIN o Face ID.</p>
      <div class="cons-grupo"><span class="cons-grupo-lbl">Ordenar</span>
        <div class="cons-list">
          %s
          %s
        </div>
      </div>
      <div class="cons-grupo"><span class="cons-grupo-lbl">Atender</span>
        <div class="cons-list">
          <a class="cons-row" href="./apps/mg/#dictar" id="accion-dictar" data-accion="dictar"><span class="cons-ico"><svg class="ic"><use href="#i-mic"/></svg></span><span class="cons-txt"><b>Grabar consulta</b><small id="accion-dictar-sub">Escriba en Medicina General: dictado del médico o escucha con consentimiento</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
          %s
        </div>
        <label class="field cons-esc-app">Grabar en
          <select id="accion-escriba-app">
            <option value="mg">Medicina General</option>
            <option value="mi">Medicina Interna</option>
            <option value="cx">Cirugía General</option>
            <option value="gyo">Ginecología y Obstetricia</option>
            <option value="pedi">Pediatría</option>
            <option value="urg">Urgencias</option>
            <option value="tyo">Traumatología y Ortopedia</option>
            <option value="anest">Anestesiología</option>
            <option value="uci">Medicina Crítica / UCI</option>
            <option value="geri">Geriatría</option>
            <option value="psiq">Psiquiatría</option>
            <option value="orl">Otorrinolaringología</option>
            <option value="oftalmo">Oftalmología</option>
            <option value="derma">Dermatología</option>
            <option value="radio">Radiología</option>
          </select>
        </label>
      </div>
      <div class="cons-grupo"><span class="cons-grupo-lbl">Documentar</span>
        <div class="cons-list">
          %s
          %s
        </div>
      </div>
      <div class="cons-grupo"><span class="cons-grupo-lbl">Pacientes</span>
        <div class="cons-list">
          %s
        </div>
      </div>
    </div>
  </div>

  <!-- MODAL BIENVENIDA EN 30 SEGUNDOS (Hub v0.31) -->''' % (
    fila("./apps/receta/#accion=estudios", "estudios", "i-flask", "Orden de estudios", "Laboratorio e imagen"),
    fila("./apps/receta/#accion=receta", "receta", "i-pill", "Nueva receta", "Con alertas de alergias, renal y embarazo"),
    fila("./apps/receta/#accion=cita", "cita", "i-cal", "Nueva cita", "Agenda a un paciente"),
    fila("./apps/receta/#accion=nota", "nota", "i-file", "Nueva nota", "SOAP NOM-004 con adenda"),
    fila("./apps/receta/#accion=informe", "informe", "i-book", "Nuevo informe", "Resumen clínico en PDF del expediente"),
    fila("./apps/receta/#accion=paciente", "paciente", "i-user-plus", "Nuevo paciente", "Alta con alergias y antecedentes"),
)
d.rep("  <!-- MODAL BIENVENIDA EN 30 SEGUNDOS (Hub v0.31) -->", HOJA, 1)

# ------------------------------------------------------------------ lógica de vistas y modo (IIFE de vistas, ES5)
d.rep('''      var VIEWS = ["inicio", "apps", "estudio", "mas"];''', '''      var VIEWS = ["inicio", "apps", "estudio", "mas", "agenda", "pacientes"];
      /* Hub v0.33 · Plan Consultorio: modo elegible (clave nueva ra_v1_hub_modo; "guardia" si no existe, sin escribir al abrir) */
      var MODO_KEY = "ra_v1_hub_modo", ESC_KEY = "ra_v1_hub_escriba_app";
      var MODO_VISTAS = { guardia: ["inicio", "apps", "estudio", "mas"], consultorio: ["agenda", "pacientes", "apps", "mas"] };
      var CLINICAS = { mg: "Medicina General", mi: "Medicina Interna", cx: "Cirugía General", gyo: "Ginecología y Obstetricia", pedi: "Pediatría", urg: "Urgencias", tyo: "Traumatología y Ortopedia", anest: "Anestesiología", uci: "Medicina Crítica / UCI", geri: "Geriatría", psiq: "Psiquiatría", orl: "Otorrinolaringología", oftalmo: "Oftalmología", derma: "Dermatología", radio: "Radiología" };
      function hubModo() { try { return localStorage.getItem(MODO_KEY) === "consultorio" ? "consultorio" : "guardia"; } catch (_) { return "guardia"; } }''', 1)

d.rep('''      function placeCie() {
        if (!cie || !tabbar || !themeBtn) return;
        if (mq.matches) {''', '''      function placeCie() {
        if (!cie || !tabbar || !themeBtn) return;
        var cieSlot = document.getElementById("ra-cie-slot");
        if (mq.matches && hubModo() === "consultorio" && cieSlot) {
          if (cie.parentNode !== cieSlot) cieSlot.appendChild(cie);
          cie.className = "btn btn-secondary btn-sm";
        } else if (mq.matches) {''', 1)

d.rep('''      function setView(v, scroll) {
        if (VIEWS.indexOf(v) === -1) v = "inicio";''', '''      function setView(v, scroll) {
        if (VIEWS.indexOf(v) === -1) v = MODO_VISTAS[hubModo()][0];''', 1)

d.rep('''      function applyMode() {
        body.classList.toggle("ra-tabs", mq.matches);''', '''      function escribaApp() {
        var id = "";
        try { id = localStorage.getItem(ESC_KEY) || ""; } catch (_) {}
        if (!CLINICAS[id]) {
          var favs = [];
          try { favs = JSON.parse(localStorage.getItem("ra_v1_fav_specs") || "[]"); } catch (_) { favs = []; }
          id = (Array.isArray(favs) ? favs : []).filter(function (x) { return !!CLINICAS[x]; })[0] || "mg";
        }
        return id;
      }
      function syncEscriba() {
        var id = escribaApp(), a = document.getElementById("accion-dictar"), sub = document.getElementById("accion-dictar-sub"), sel = document.getElementById("accion-escriba-app");
        if (a) a.setAttribute("href", "./apps/" + id + "/#dictar");
        if (sub) sub.textContent = "Escriba en " + CLINICAS[id] + (id === "psiq" ? ": dictado del médico" : ": dictado del médico o escucha con consentimiento");
        if (sel) sel.value = id;
      }
      function renderDias() {
        var box = document.getElementById("cons-days");
        if (!box) return;
        box.textContent = "";
        var hoy = new Date(), i;
        for (i = 0; i < 7; i++) {
          var dd = new Date(hoy.getFullYear(), hoy.getMonth(), hoy.getDate() + i);
          var a = document.createElement("a");
          a.className = "cons-day" + (i === 0 ? " hoy" : "");
          a.href = "./apps/receta/#accion=agenda";
          var s = document.createElement("span");
          try { s.textContent = dd.toLocaleDateString("es-MX", { weekday: "short" }).replace(".", ""); } catch (_) { s.textContent = ""; }
          var b = document.createElement("b");
          b.textContent = String(dd.getDate());
          a.appendChild(s); a.appendChild(b);
          if (i === 0) a.setAttribute("aria-current", "date");
          box.appendChild(a);
        }
      }
      function applyHubModo(cambio) {
        var m = hubModo();
        body.classList.toggle("ra-modo-consultorio", m === "consultorio");
        Array.prototype.forEach.call(document.querySelectorAll("[data-hub-modo]"), function (p) {
          var on = p.getAttribute("data-hub-modo") === m;
          p.classList.toggle("active", on);
          p.setAttribute("aria-checked", on ? "true" : "false");
        });
        placeCie();
        if (cambio) setView(m === "consultorio" ? "agenda" : "inicio");
        else if (MODO_VISTAS[m].indexOf(body.getAttribute("data-ra-view") || "") === -1) setView(MODO_VISTAS[m][0], false);
      }
      function abrirAccion() {
        syncEscriba();
        var mm = document.getElementById("modal-accion");
        if (mm) mm.classList.add("open");
      }
      function cerrarAccion() {
        var mm = document.getElementById("modal-accion");
        if (mm) mm.classList.remove("open");
      }
      function aviso(msg) {
        var t = document.getElementById("toast");
        if (!t) return;
        t.textContent = msg; t.classList.remove("act"); t.classList.add("show");
        clearTimeout(aviso._t); aviso._t = setTimeout(function () { t.classList.remove("show"); }, 2600);
      }
      function applyMode() {
        body.classList.toggle("ra-tabs", mq.matches);''', 1)

d.rep('''      document.addEventListener("click", function (e) {
        var t = e.target.closest ? e.target.closest("[data-ra-tab]") : null;
        if (t) { e.preventDefault(); setView(t.getAttribute("data-ra-tab")); return; }''', '''      document.addEventListener("click", function (e) {
        var t = e.target.closest ? e.target.closest("[data-ra-tab]") : null;
        if (t) { e.preventDefault(); setView(t.getAttribute("data-ra-tab")); return; }
        var hm = e.target.closest ? e.target.closest("[data-hub-modo]") : null;
        if (hm) {
          var nuevo = hm.getAttribute("data-hub-modo") === "consultorio" ? "consultorio" : "guardia";
          try { localStorage.setItem(MODO_KEY, nuevo); } catch (_) {}
          applyHubModo(true);
          aviso(nuevo === "consultorio" ? "Modo Consultorio: agenda, pacientes y el botón (+) abajo." : "Modo Guardia: tus apps primero.");
          return;
        }
        if (e.target.closest && (e.target.closest("#btn-accion-plus") || e.target.closest("#btn-accion-desk"))) { abrirAccion(); return; }
        if (e.target.closest && e.target.closest("#btn-close-accion")) { cerrarAccion(); return; }
        if (e.target.id === "modal-accion") { cerrarAccion(); return; }''', 1)

d.rep('''      window.raHubGreet = greet;
      applyMode();
      setView("inicio", false);''', '''      var escSel = document.getElementById("accion-escriba-app");
      if (escSel) escSel.addEventListener("change", function () {
        if (!CLINICAS[escSel.value]) return;
        try { localStorage.setItem(ESC_KEY, escSel.value); } catch (_) {}
        syncEscriba();
      });

      window.raHubGreet = greet;
      applyMode();
      renderDias();
      syncEscriba();
      setView(MODO_VISTAS[hubModo()][0], false);
      applyHubModo(false);''', 1)
d.save()

# Las dos barras no repiten data-ra-tab (las pruebas y los enlaces viejos buscan un solo botón por vista)
d = Doc("index.html")
d.rep('      var tabs = Array.prototype.slice.call(document.querySelectorAll(".ra-tab[data-ra-tab]"));', '      var tabs = Array.prototype.slice.call(document.querySelectorAll(".ra-tab[data-ra-tab], .ra-tab[data-ra-tab-cons]")); /* v0.33: la barra del consultorio usa data-ra-tab-cons */', 1)
d.rep('          var on = t.getAttribute("data-ra-tab") === v;', '          var on = (t.getAttribute("data-ra-tab") || t.getAttribute("data-ra-tab-cons")) === v;', 1)
d.rep('''        var t = e.target.closest ? e.target.closest("[data-ra-tab]") : null;
        if (t) { e.preventDefault(); setView(t.getAttribute("data-ra-tab")); return; }''', '''        var t = e.target.closest ? e.target.closest("[data-ra-tab], [data-ra-tab-cons]") : null;
        if (t) { e.preventDefault(); setView(t.getAttribute("data-ra-tab") || t.getAttribute("data-ra-tab-cons")); return; }''', 1)
d.save()

# ------------------------------------------------------------------ service worker
w = Doc("sw.js")
w.rep('const CACHE_NAME = "resident-assist-hub-v0.32";', 'const CACHE_NAME = "resident-assist-hub-v0.33";', 1)
w.save()

# ------------------------------------------------------------------ pruebas y documentos con la versión
e = Doc("pruebas/e2e_ra.cjs")
e.txt = e.txt.replace("resident-assist-hub-v0.32", "resident-assist-hub-v0.33").replace("Hub v0.32", "Hub v0.33").replace("v0\\.32", "v0\\.33").replace("caché v0.32", "caché v0.33")
e.save()
h = Doc("pruebas/e2e_hub_v029.cjs")
h.txt = h.txt.replace("Hub v0.32", "Hub v0.33").replace("'v0.32'", "'v0.33'")
h.save()
i = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
i.txt = i.txt.replace("Hub v0.32", "Hub v0.33").replace("/ v0.32 sin", "/ v0.33 sin")
i.save()
r = Doc("README.md")
r.txt = r.txt.replace("— v0.32", "— v0.33", 1).replace("Hub v0.32 («Guardia primero»", "Hub v0.33 («Guardia primero»", 1)
r.save()
c = Doc("CLAUDE.md")
c.rep("- **Hub v0.32 (raíz `main`):** `index.html` (interfaz «Guardia primero»: barra inferior Inicio · Apps · CIE-10 · Estudio · Más en < 860 px",
      "- **Hub v0.33 (raíz `main`):** `index.html` (interfaz «Guardia primero»: barra inferior Inicio · Apps · CIE-10 · Estudio · Más en < 860 px; modo Consultorio elegible `ra_v1_hub_modo` con barra Agenda · Pacientes · (+) · Guardia · Más y hoja «¿Qué quieres hacer?» `#modal-accion` hacia Recetario `#accion=<id>` y Escriba `#dictar`, Plan Consultorio pasos 1–2", 1)
c.rep("  - `theme`, `hub_welcome_skip` (salto opcional de la bienvenida rápida de 30 s en Hub `v0.31`)",
      "  - `theme`, `hub_welcome_skip` (salto opcional de la bienvenida rápida de 30 s en Hub `v0.31`), `hub_modo` (`guardia` | `consultorio`, Hub `v0.33`; sin clave = guardia) y `hub_escriba_app` (especialidad donde «Grabar consulta» abre el Escriba)", 1)
c.save()
