# -*- coding: utf-8 -*-
"""Hub v0.29 · Interfaz minimalista «Guardia primero» (diseño Superdesign, Variante A).

Un solo cambio: en pantallas < 860 px el Hub pasa a 4 vistas con barra inferior de
5 pestañas (Inicio · Apps · CIE-10 · Estudio · Más). En computadora (>= 860 px) se
conserva el Hub de siempre. No se borra ni renombra ningún id, clave de localStorage
ni contenido clínico: solo se reubican y compactan secciones con CSS y un script
pequeño de vistas.

Uso:  python herramientas/parches/patch_hub_v0.29.py
"""
import io
import os
import sys

ROOT = os.environ.get("RA_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def load(rel):
    with io.open(os.path.join(ROOT, rel), "r", encoding="utf-8", newline="") as f:
        return f.read()


def save(rel, txt):
    with io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="") as f:
        f.write(txt)


class Doc:
    def __init__(self, rel):
        self.rel = rel
        self.txt = load(rel)
        self.eol = "\r\n" if "\r\n" in self.txt else "\n"

    def rep(self, viejo, nuevo, veces=1):
        viejo = viejo.replace("\n", self.eol)
        nuevo = nuevo.replace("\n", self.eol)
        n = self.txt.count(viejo)
        if n != veces:
            sys.exit("[%s] se esperaban %d coincidencias y hay %d:\n%s" % (self.rel, veces, n, viejo[:200]))
        self.txt = self.txt.replace(viejo, nuevo)

    def save(self):
        save(self.rel, self.txt)


# ---------------------------------------------------------------- index.html
h = Doc("index.html")
if "v0.29" in h.txt and "ra-tabbar" in h.txt:
    sys.exit("index.html ya está en v0.29")

# 1) Versión visible
h.rep('<span class="ver-pill">v0.28</span>', '<span class="ver-pill">v0.29</span>')
h.rep('Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.28</span>',
      'Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.29</span>')

# 2) Iconos nuevos en el sprite
h.rep('    <symbol id="i-activity" viewBox="0 0 24 24"><path d="M22 12h-2.5l-2.3 8.3L9.2 2.2 6.8 12H2"/></symbol>',
      '    <symbol id="i-activity" viewBox="0 0 24 24"><path d="M22 12h-2.5l-2.3 8.3L9.2 2.2 6.8 12H2"/></symbol>\n'
      '    <symbol id="i-home" viewBox="0 0 24 24"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></symbol>\n'
      '    <symbol id="i-grid" viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1.6"/><rect x="14" y="3" width="7" height="7" rx="1.6"/><rect x="3" y="14" width="7" height="7" rx="1.6"/><rect x="14" y="14" width="7" height="7" rx="1.6"/></symbol>\n'
      '    <symbol id="i-book" viewBox="0 0 24 24"><path d="M4 19.5V5a2 2 0 0 1 2-2h13v16H6.5A2.5 2.5 0 0 0 4 21.5"/><path d="M19 17v4H6.5"/><path d="M9 7h6"/></symbol>\n'
      '    <symbol id="i-cap" viewBox="0 0 24 24"><path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/></symbol>\n'
      '    <symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>\n'
      '    <symbol id="i-chevron" viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></symbol>')

# 3) El botón CIE-10 del encabezado pasa a ser la pestaña CIE-10 (mismo id #btn-cie10)
h.rep('        <button type="button" class="hbtn" id="btn-cie10" aria-label="Biblioteca CIE-10"><span class="cie-pill-dot" aria-hidden="true"></span><span>CIE-10</span></button>\n', '')

# 4) Inicio: saludo arriba, línea de plan bajo el buscador y «Editar» en Tus apps
h.rep('      <div class="plan-session-bar" id="plan-session-bar">',
      '      <div class="ra-greet" id="ra-greet">\n'
      '        <h2 class="ra-greet-h" id="ra-greet-h">Hola</h2>\n'
      '        <div class="ra-greet-sub"><span id="ra-greet-date"></span><span class="ra-dot-ok" aria-hidden="true"></span><span>Offline · datos solo en tu teléfono</span></div>\n'
      '      </div>\n'
      '      <div class="plan-session-bar" id="plan-session-bar">')
h.rep('            <div id="search-menu" class="search-menu hidden"></div>\n          </div>\n',
      '            <div id="search-menu" class="search-menu hidden"></div>\n          </div>\n'
      '          <button type="button" class="ra-plan-mini" id="ra-plan-mini" data-ra-tab="mas"><span class="ra-plan-dot" aria-hidden="true"></span><span class="ra-plan-txt">Plan: <b id="ra-plan-mini-name">Gratis Offline</b></span><span class="ra-plan-go">Ver planes</span></button>\n')
h.rep('            <div class="quick-lbl" id="quick-lbl">Acceso rápido</div>\n',
      '            <div class="quick-lbl" id="quick-lbl">Acceso rápido</div>\n'
      '            <button type="button" class="ra-quick-edit" data-ra-tab="apps">Editar</button>\n')

# 5) Vista «Más»: contenedor para la barra de sesión (se mueve con JS solo en móvil)
h.rep('    <section class="sec" id="sec-plan-workspace">',
      '    <section class="sec" id="sec-mas">\n'
      '      <h3 class="ra-view-title">Más</h3>\n'
      '      <div id="ra-mas-slot"></div>\n'
      '    </section>\n\n'
      '    <section class="sec" id="sec-plan-workspace">')

# 6) Vista «Estudio»
h.rep('    <section class="sec" id="sec-nucleo">',
      '    <section class="sec" id="sec-estudio">\n'
      '      <span class="sec-kicker">Estudio · offline</span>\n'
      '      <h3 class="ra-view-title">Estudio y exámenes</h3>\n'
      '      <div class="ra-list" id="ra-estudio-list">\n'
      '        <a class="ra-row" href="./apps/study/" data-ra-launch="study"><img src="./apps/study/icon.svg" alt="" /><span class="ra-row-txt"><b>Resident Study</b><small>Temas, audio y repaso SM-2</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>\n'
      '        <a class="ra-row" href="./apps/enarm/" data-ra-launch="enarm"><img src="./apps/enarm/icon.svg" alt="" /><span class="ra-row-txt"><b>ENARM</b><small>Casos seriados, simulacros y perlas</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>\n'
      '        <a class="ra-row" href="./apps/usmle/" data-ra-launch="usmle"><img src="./apps/usmle/icon.svg" alt="" /><span class="ra-row-txt"><b>USMLE</b><small>Step 1 y Step 2 CK</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>\n'
      '        <a class="ra-row" href="./apps/mir/" data-ra-launch="mir"><img src="./apps/mir/icon.svg" alt="" /><span class="ra-row-txt"><b>MIR</b><small>Convocatoria 2026</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>\n'
      '        <a class="ra-row" href="./apps/ritmo/" data-ra-launch="ritmo"><img src="./apps/ritmo/icon.svg" alt="" /><span class="ra-row-txt"><b>Ritmo · plan de estudio</b><small>Calendario, guardias y recordatorios</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>\n'
      '        <a class="ra-row" href="./diagnostico/" id="ra-estudio-diag"><span class="ra-row-ico"><svg class="ic"><use href="#i-check"/></svg></span><span class="ra-row-txt"><b>Mini-diagnóstico ENARM</b><small>5 preguntas, sin registro</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>\n'
      '      </div>\n'
      '    </section>\n\n'
      '    <section class="sec" id="sec-nucleo">')

# 7) Etiquetas de grupo para la vista «Más» (ocultas en computadora)
h.rep('          <div class="btn-row" style="margin-top:0">\n            <button type="button" class="btn btn-primary" id="btn-open-profile">',
      '          <span class="ra-group-lbl">Herramientas y cuenta</span>\n'
      '          <div class="btn-row" style="margin-top:0">\n            <button type="button" class="btn btn-primary" id="btn-open-profile">')
h.rep('        <div class="core-grid">',
      '        <span class="ra-group-lbl ra-arch-lbl">Arquitectura y seguridad</span>\n        <div class="core-grid">')

# 8) Barra inferior de 5 pestañas
h.rep('  <footer class="site-foot">',
      '  <nav class="ra-tabbar" id="ra-tabbar" aria-label="Navegación principal">\n'
      '    <button type="button" class="ra-tab active" data-ra-tab="inicio" aria-current="page"><svg class="ic"><use href="#i-home"/></svg><span>Inicio</span></button>\n'
      '    <button type="button" class="ra-tab" data-ra-tab="apps"><svg class="ic"><use href="#i-grid"/></svg><span>Apps</span></button>\n'
      '    <button type="button" class="ra-tab" id="btn-cie10" aria-label="Biblioteca CIE-10"><span class="cie-pill-dot" aria-hidden="true"></span><svg class="ic"><use href="#i-book"/></svg><span>CIE-10</span></button>\n'
      '    <button type="button" class="ra-tab" data-ra-tab="estudio"><svg class="ic"><use href="#i-cap"/></svg><span>Estudio</span></button>\n'
      '    <button type="button" class="ra-tab" data-ra-tab="mas"><svg class="ic"><use href="#i-menu"/></svg><span>Más</span></button>\n'
      '  </nav>\n\n'
      '  <footer class="site-foot">')

# 9) Tus apps: 8 accesos (fijadas + última + base) y nombre corto
h.rep('        ["tyo", "mg", "urg", "receta", "pedi"].forEach((id) => { if (order.length < 5) addId(id); });',
      '        const raCompact = document.body.classList.contains("ra-tabs");\n        ["tyo", "mg", "urg", "receta", "pedi", "gyo", "study", "enarm"].forEach((id) => { if (order.length < (raCompact ? 8 : 5)) addId(id); });')
h.rep('            \'<span>\' + escapeHtml(s.appName) + \'</span>\' +\n            \'<small>\' + escapeHtml(s.version) + \'</small>\' +',
      '            \'<span title="\' + escapeHtml(s.appName) + \'">\' + escapeHtml(raCompact ? s.appName.replace(/ Assist$/, "").replace(/^Resident /, "") : s.appName) + \'</span>\' +\n            \'<small>\' + escapeHtml(s.version) + \'</small>\' +')
h.rep('        $("quick-lbl").textContent = favIds.length ? "Tus fijadas y recientes" : "Acceso rápido";',
      '        $("quick-lbl").textContent = raCompact ? "Tus apps" : (favIds.length ? "Tus fijadas y recientes" : "Acceso rápido");')

h.rep('      $("quick-strip").addEventListener("click", (e) => {',
      '      window.raHubRenderQuick = renderQuickStrip; // Hub v0.29: volver a pintar Tus apps al cambiar de modo\n'
      '      if ($("ra-estudio-list")) $("ra-estudio-list").addEventListener("click", (e) => {\n'
      '        const r = e.target.closest("[data-ra-launch]");\n'
      '        if (r) rememberLaunch(r.dataset.raLaunch);\n'
      '      });\n'
      '      $("quick-strip").addEventListener("click", (e) => {')

# 10) Estilos v0.29 (solo < 860 px; en computadora se ocultan las piezas nuevas)
CSS = r'''
    /* =======================================================
       Hub v0.29 · «Guardia primero»: vistas con barra inferior en < 860 px
    ======================================================= */
    .ra-greet, .ra-plan-mini, .ra-quick-edit, .ra-tabbar, .ra-group-lbl, .ra-view-title, #sec-mas, #sec-estudio { display: none; }
    .ra-tab .cie-pill-dot, .hbtn#btn-cie10 .ic { display: none; }
    @media (max-width: 859.98px) {
      body.ra-tabs { padding-bottom: calc(76px + env(safe-area-inset-bottom)); }
      body.ra-tabs main { display: flex; flex-direction: column; }
      body.ra-tabs main > section, body.ra-tabs .site-foot { display: none; }
      body.ra-tabs[data-ra-view="inicio"] .hero,
      body.ra-tabs[data-ra-view="inicio"] #sec-ritmo-hoy,
      body.ra-tabs[data-ra-view="apps"] #sec-especialidades,
      body.ra-tabs[data-ra-view="estudio"] #sec-estudio,
      body.ra-tabs[data-ra-view="mas"] #sec-mas,
      body.ra-tabs[data-ra-view="mas"] #sec-nucleo,
      body.ra-tabs[data-ra-view="mas"] #sec-plan-workspace,
      body.ra-tabs[data-ra-view="mas"] .site-foot { display: block; }
      body.ra-tabs #sec-mas { order: 1; }
      body.ra-tabs #sec-nucleo { order: 2; }
      body.ra-tabs #sec-plan-workspace { order: 3; }

      /* Encabezado: solo marca + acciones */
      body.ra-tabs .domain-lbl { display: none; }
      body.ra-tabs .hbtn#btn-settings span { display: none; }
      body.ra-tabs .hbtn#btn-settings { width: 34px; padding: 0; justify-content: center; }

      /* Barra inferior */
      body.ra-tabs .toast { bottom: calc(90px + env(safe-area-inset-bottom)); }
      body.ra-tabs .ra-tabbar {
        display: flex; position: fixed; left: 0; right: 0; bottom: 0; z-index: 60;
        justify-content: space-around; align-items: stretch;
        padding: 6px 6px calc(6px + env(safe-area-inset-bottom));
        background: var(--header-bg); -webkit-backdrop-filter: blur(18px) saturate(170%); backdrop-filter: blur(18px) saturate(170%);
        border-top: 1px solid var(--line);
      }
      .ra-tab {
        flex: 1 1 0; min-width: 0; min-height: 52px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px;
        background: none; border: none; border-radius: 14px; color: var(--muted); font: inherit; font-size: 10.5px; font-weight: 600; cursor: pointer;
        transition: color 0.18s var(--ease), background 0.18s var(--ease);
      }
      .ra-tab .ic { width: 22px; height: 22px; }
      .ra-tab:active { transform: scale(0.94); }
      .ra-tab.active { color: var(--gold-text); background: var(--gold-soft); }

      /* Inicio: saludo, buscador, plan y Tus apps */
      body.ra-tabs .hero { padding-top: 18px; padding-bottom: 4px; }
      body.ra-tabs .hero-rail, body.ra-tabs .hero-mast, body.ra-tabs .hero-sub, body.ra-tabs .meta-strip { display: none; }
      body.ra-tabs .ra-greet { display: block; margin-bottom: 14px; }
      .ra-greet-h { font-family: var(--font-display); font-size: 27px; font-weight: 600; letter-spacing: -0.015em; line-height: 1.1; }
      .ra-greet-sub { display: flex; align-items: center; gap: 7px; margin-top: 6px; font-size: 12.5px; color: var(--text-2); flex-wrap: wrap; }
      #ra-greet-date { font-family: var(--mono); font-size: 10.5px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
      .ra-dot-ok { width: 6px; height: 6px; border-radius: 50%; background: var(--ok-ink); flex: none; }
      body.ra-tabs .split-band { display: flex; flex-direction: column; gap: 16px; border-bottom: 0; }
      body.ra-tabs .band-cell, body.ra-tabs .band-cell:first-child, body.ra-tabs .band-cell:last-child { padding: 0; border: 0; gap: 16px; }
      body.ra-tabs .band-cell:first-child { order: 2; }
      body.ra-tabs .band-cell:first-child:has(> .resume-bar.hidden) { display: none; }
      body.ra-tabs .ra-plan-mini {
        display: flex; align-items: center; gap: 10px; width: 100%; min-height: 46px; padding: 0 16px;
        background: var(--card); border: 1px solid var(--line); border-radius: 16px; color: var(--text); font: inherit; font-size: 13.5px; cursor: pointer; text-align: left;
      }
      .ra-plan-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--gold); flex: none; }
      .ra-plan-txt { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
      .ra-plan-go { color: var(--gold-text); font-weight: 700; font-size: 13px; flex: none; }
      body.ra-tabs .quick-wrap { display: grid; grid-template-columns: 1fr auto; align-items: baseline; row-gap: 12px; }
      body.ra-tabs .quick-lbl { font-family: var(--font-display); font-size: 20px; font-weight: 600; letter-spacing: -0.01em; text-transform: none; color: var(--text); margin: 0; }
      body.ra-tabs .ra-quick-edit { display: inline-block; background: none; border: none; color: var(--gold-text); font: inherit; font-size: 13px; font-weight: 700; cursor: pointer; padding: 6px 0; }
      body.ra-tabs .quick-strip { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px 8px; overflow: visible; padding: 0; }
      body.ra-tabs .quick-chip {
        flex-direction: column; justify-content: flex-start; gap: 7px; min-width: 0; min-height: 0; padding: 0;
        background: none; border: 0; box-shadow: none; font-size: 12px; font-weight: 600; color: var(--text); text-align: center;
      }
      body.ra-tabs .quick-chip:hover { background: none; transform: none; }
      body.ra-tabs .quick-chip img { width: 58px; height: 58px; border-radius: 18px; border: 1px solid var(--line-2); background: var(--card); }
      body.ra-tabs .quick-chip span { max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
      body.ra-tabs .quick-chip small { display: none; }

      /* Hoy · Ritmo en una sola tarjeta */
      body.ra-tabs #sec-ritmo-hoy { padding-top: 14px; }
      body.ra-tabs #hub-ritmo-bar { padding: 14px 16px; }
      body.ra-tabs #hub-ritmo-sub { display: none; }
      body.ra-tabs #hub-ritmo-bar > div:last-child { flex-wrap: nowrap !important; width: 100%; }
      body.ra-tabs #hub-ritmo-bar > div:last-child > a { margin-left: auto; }

      /* Apps: lista compacta */
      body.ra-tabs #sec-especialidades { padding-top: 18px; }
      body.ra-tabs #sec-especialidades .sec-head { border-bottom: 0; margin-bottom: 12px; padding-bottom: 0; }
      body.ra-tabs #filter-pills, body.ra-tabs #wedge-focus-bar {
        flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none; margin-left: calc(-1 * var(--gutter)); margin-right: calc(-1 * var(--gutter)); padding: 0 var(--gutter) 2px; max-width: none;
      }
      body.ra-tabs #filter-pills::-webkit-scrollbar, body.ra-tabs #wedge-focus-bar::-webkit-scrollbar { display: none; }
      body.ra-tabs #filter-pills .pill, body.ra-tabs #wedge-focus-bar .pill { flex: none; }
      body.ra-tabs #wedge-focus-bar .pill { min-height: 32px; font-size: 12px; background: none; }
      body.ra-tabs #wedge-focus-bar .pill.active { background: var(--gold-soft); color: var(--gold-text); border-color: var(--gold-line); }
      body.ra-tabs .wedge-lbl { flex: none; }
      body.ra-tabs .spec-grid { gap: 0; }
      body.ra-tabs .spec-card, body.ra-tabs .spec-card.is-live, body.ra-tabs .spec-card.is-soon {
        flex-direction: row; align-items: center; gap: 0; padding: 10px 2px; border: 0; border-bottom: 1px solid var(--line);
        border-radius: 0; background: transparent; box-shadow: none; animation: none;
      }
      body.ra-tabs .spec-card.is-live:hover { transform: none; box-shadow: none; }
      body.ra-tabs .spec-card .sc-top { flex: 1; min-width: 0; }
      body.ra-tabs .sc-num, body.ra-tabs .sc-desc, body.ra-tabs .sc-tags, body.ra-tabs .sc-foot { display: none; }
      body.ra-tabs .sc-ico { width: 42px; height: 42px; border-radius: 12px; }
      body.ra-tabs .sc-brand { gap: 12px; }
      body.ra-tabs .sc-brand > div:last-child { display: flex; flex-direction: column-reverse; gap: 2px; }
      body.ra-tabs .sc-title { font-family: var(--font); font-size: 15px; font-weight: 600; letter-spacing: 0; line-height: 1.25; margin: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
      body.ra-tabs .sc-sub { color: var(--muted); text-transform: none; letter-spacing: 0.02em; font-size: 11px; }
      body.ra-tabs .pin-btn { background: none; border-color: transparent; }

      /* Títulos de vista y listas (Estudio y Más) */
      body.ra-tabs .ra-view-title { display: block; font-family: var(--font-display); font-size: 30px; font-weight: 600; letter-spacing: -0.015em; line-height: 1.1; margin: 2px 0 14px; }
      body.ra-tabs #sec-estudio, body.ra-tabs #sec-mas { padding-top: 18px; }
      .ra-list { background: var(--card); border: 1px solid var(--line); border-radius: 22px; overflow: hidden; }
      .ra-row { display: flex; align-items: center; gap: 12px; min-height: 60px; padding: 8px 14px; border-bottom: 1px solid var(--line); color: var(--text); text-decoration: none; }
      .ra-row:last-child { border-bottom: 0; }
      .ra-row:active { background: var(--tint-2); }
      .ra-row img, .ra-row-ico { width: 40px; height: 40px; border-radius: 12px; flex: none; border: 1px solid var(--line); object-fit: cover; }
      .ra-row-ico { display: flex; align-items: center; justify-content: center; color: var(--gold-text); background: var(--tint-2); }
      .ra-row-txt { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px; }
      .ra-row-txt b { font-size: 15px; font-weight: 600; }
      .ra-row-txt small { font-size: 12px; color: var(--muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
      .ra-row > .ic { width: 16px; height: 16px; color: var(--muted); flex: none; }

      /* Más: sesión, herramientas, arquitectura, plan y legal */
      body.ra-tabs #sec-mas .plan-session-bar { margin: 0; }
      body.ra-tabs .ra-group-lbl { display: block; font-family: var(--mono); font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); margin: 4px 6px 8px; }
      body.ra-tabs #sec-nucleo { padding-top: 10px; }
      body.ra-tabs .core-card { display: block; background: none; border: 0; box-shadow: none; overflow: visible; }
      body.ra-tabs .core-lead { padding: 0; border: 0; gap: 0; }
      body.ra-tabs .core-lead > div:first-child { display: none; }
      body.ra-tabs .core-lead .btn-row { flex-direction: column; flex-wrap: nowrap; gap: 0; background: var(--card); border: 1px solid var(--line); border-radius: 22px; overflow: hidden; }
      body.ra-tabs .core-lead .btn-row .btn {
        width: 100%; justify-content: flex-start; gap: 12px; min-height: 52px; padding: 0 16px; border: 0; border-bottom: 1px solid var(--line); border-radius: 0;
        background: transparent; color: var(--text); box-shadow: none; font-weight: 500; font-size: 14.5px; transform: none;
      }
      body.ra-tabs .core-lead .btn-row .btn:last-child { border-bottom: 0; }
      body.ra-tabs .core-lead .btn-row .btn .ic { color: var(--gold-text); }
      body.ra-tabs .core-lead .btn-row .btn::after { content: "›"; margin-left: auto; color: var(--muted); font-size: 20px; line-height: 1; }
      body.ra-tabs .ra-arch-lbl { margin-top: 22px; }
      body.ra-tabs .core-grid { background: var(--card); border: 1px solid var(--line); border-radius: 22px; overflow: hidden; }
      body.ra-tabs .core-cell { padding: 14px 16px; gap: 3px; }
      body.ra-tabs .core-cell-num { display: none; }
      body.ra-tabs #sec-plan-workspace .sec-head { border-bottom: 0; }
      body.ra-tabs .site-foot { padding-top: 6px; }
      body.ra-tabs .foot-watermark, body.ra-tabs .foot-seal,
      body.ra-tabs #foot-open-dgis, body.ra-tabs #foot-open-fase4, body.ra-tabs #foot-open-settings, body.ra-tabs #foot-open-cloud,
      body.ra-tabs .foot-links a[href="#sec-especialidades"], body.ra-tabs .foot-links a[href="#sec-nucleo"], body.ra-tabs .foot-links a[href="./acceso/"] { display: none; }
    }
'''
h.rep('  </style>\n</head>', CSS.rstrip("\n") + '\n  </style>\n</head>')

# 11) Script de vistas (independiente; solo usa ids existentes)
JS = r'''
  <script>
    /* Hub v0.29 · vistas Inicio/Apps/Estudio/Más con barra inferior (< 860 px). Sin claves nuevas. */
    (function () {
      var mq = window.matchMedia("(max-width: 859.98px)");
      var body = document.body;
      var VIEWS = ["inicio", "apps", "estudio", "mas"];
      var HASH_VIEW = { "#sec-especialidades": "apps", "#spec-grid": "apps", "#sec-estudio": "estudio", "#sec-mas": "mas", "#sec-plan-workspace": "mas", "#sec-nucleo": "mas", "#sec-ritmo-hoy": "inicio" };
      var bar = document.getElementById("plan-session-bar");
      var slot = document.getElementById("ra-mas-slot");
      var anchor = document.querySelector(".hero .hero-mast");
      var tabs = Array.prototype.slice.call(document.querySelectorAll(".ra-tab[data-ra-tab]"));

      function placeSessionBar() {
        if (!bar || !slot || !anchor) return;
        if (mq.matches) { if (bar.parentNode !== slot) slot.appendChild(bar); }
        else if (bar.parentNode !== anchor.parentNode) { anchor.parentNode.insertBefore(bar, anchor); }
      }
      /* #btn-cie10 es uno solo: pestaña en móvil, botón del encabezado en computadora */
      var cie = document.getElementById("btn-cie10");
      var tabbar = document.getElementById("ra-tabbar");
      var themeBtn = document.getElementById("btn-theme");
      var cieTabSpot = cie ? cie.nextElementSibling : null;
      function placeCie() {
        if (!cie || !tabbar || !themeBtn) return;
        if (mq.matches) {
          if (cie.parentNode !== tabbar) tabbar.insertBefore(cie, cieTabSpot);
          cie.className = "ra-tab";
        } else {
          if (cie.parentNode !== themeBtn.parentNode) themeBtn.parentNode.insertBefore(cie, themeBtn);
          cie.className = "hbtn";
        }
      }
      function setView(v, scroll) {
        if (VIEWS.indexOf(v) === -1) v = "inicio";
        body.setAttribute("data-ra-view", v);
        tabs.forEach(function (t) {
          var on = t.getAttribute("data-ra-tab") === v;
          t.classList.toggle("active", on);
          if (on) t.setAttribute("aria-current", "page"); else t.removeAttribute("aria-current");
        });
        if (scroll !== false) window.scrollTo(0, 0);
      }
      function greet() {
        var hEl = document.getElementById("ra-greet-h"), dEl = document.getElementById("ra-greet-date");
        if (!hEl) return;
        var now = new Date(), hr = now.getHours();
        var saludo = hr < 12 ? "Buenos días" : (hr < 19 ? "Buenas tardes" : "Buenas noches");
        var nom = "";
        try { nom = (localStorage.getItem("ra_v1_med_nombre") || "").trim(); } catch (_) {}
        hEl.textContent = saludo + (nom ? ", " + nom : "");
        if (dEl) { try { dEl.textContent = now.toLocaleDateString("es-MX", { weekday: "short", day: "numeric", month: "short" }); } catch (_) { dEl.textContent = ""; } }
      }
      function syncPlanMini() {
        var pill = document.getElementById("hub-plan-pill"), out = document.getElementById("ra-plan-mini-name");
        if (pill && out) out.textContent = (pill.textContent || "").trim() || "Gratis Offline";
      }
      function fromHash() {
        var v = HASH_VIEW[location.hash];
        if (!v) return;
        setView(v, false);
        var el = document.querySelector(location.hash);
        if (el) setTimeout(function () { el.scrollIntoView(); }, 0);
      }
      function applyMode() {
        body.classList.toggle("ra-tabs", mq.matches);
        placeSessionBar();
        placeCie();
        if (typeof window.raHubRenderQuick === "function") window.raHubRenderQuick();
      }

      document.addEventListener("click", function (e) {
        var t = e.target.closest ? e.target.closest("[data-ra-tab]") : null;
        if (t) { e.preventDefault(); setView(t.getAttribute("data-ra-tab")); return; }
        if (e.target.closest && e.target.closest("#btn-save-med")) setTimeout(greet, 50);
      });
      if (mq.addEventListener) mq.addEventListener("change", applyMode); else if (mq.addListener) mq.addListener(applyMode);
      window.addEventListener("hashchange", fromHash);
      document.addEventListener("visibilitychange", function () { if (!document.hidden) greet(); });
      var pill = document.getElementById("hub-plan-pill");
      if (pill && window.MutationObserver) new MutationObserver(syncPlanMini).observe(pill, { childList: true, characterData: true, subtree: true });

      applyMode();
      setView("inicio", false);
      greet();
      syncPlanMini();
      fromHash();
    })();
  </script>
</body>'''
h.rep('</body>', JS.lstrip("\n"))
h.save()

# ---------------------------------------------------------------- sw.js
s = Doc("sw.js")
s.rep('const CACHE_NAME = "resident-assist-hub-v0.28";', 'const CACHE_NAME = "resident-assist-hub-v0.29";')
s.save()

print("Hub v0.29 aplicado: index.html + sw.js")
