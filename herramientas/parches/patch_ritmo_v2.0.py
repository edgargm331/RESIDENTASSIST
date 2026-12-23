# -*- coding: utf-8 -*-
"""Ritmo v2.0 · El planificador de guardia (pedido del médico, 22 dic 2026: «Ritmo está muy básico, hay que mejorar eso»).

Un solo cambio: rediseño completo de Ritmo, con la misma estética Base44, sin IA, sin red y sin datos de pacientes.
- 5 pestañas: Hoy (ahora, quedó pendiente, lo que sigue con ratos libres y empalmes), Semana (mapa de horas), Guardias (rol,
  vacaciones, cambios de un día, compartir, .ics), Rutinas (editables y automáticas por tipo de día) y Avances (rachas, 12
  semanas, horas y enfoque). «Casa» pasa a Ajustes como atajos del iPhone: sus webhooks no podían funcionar desde que la CSP
  quedó en connect-src 'self' (9 dic 2026). Enlace de regreso al Hub, que no había.
- Lee el rol de TyO (núcleo RARitmo 1.0.1, patch_ritmo_core_rol.py: va antes que este).
- Archivos nuevos que van completos en el repo: apps/ritmo/motor.js, vistas.js y selftest.js; pruebas/ritmo-motor.test.cjs,
  pruebas/ritmo-sw.test.cjs y pruebas/e2e_ritmo_v20.cjs. Aquí van los cambios a los archivos que ya existían.
- Claves nuevas: ra_v1_ritmo_guardias, _ajustes, _enfoque y _rol_fuente. Ninguna se borra ni se renombra; los campos nuevos de
  las actividades son opcionales y lo guardado en v1.4 se lee igual.
Autodiagnóstico 48 (eran 21), caché ritmo-v2.0, tarjeta del Hub, e2e, README, plan y CLAUDE.md.

Los bloques salen de comparar v1.4 con v2.0 línea por línea; cada uno debe aparecer una sola vez o el parche se detiene.
Uso:  python herramientas/parches/patch_ritmo_v2.0.py
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

d = Doc("apps/ritmo/index.html")
d.rep(r'''<title>Ritmo</title>
''', r'''<title>Ritmo</title>
<script>(function () { try { var t = localStorage.getItem("ra_v1_theme"); document.documentElement.classList.toggle("dark", t ? t === "dark" : matchMedia("(prefers-color-scheme: dark)").matches); } catch (e) {} })();</script>
''', 1)
d.rep(r'''<link rel="stylesheet" href="styles.css">
''', r'''<link rel="stylesheet" href="styles.css?v=2.0">
''', 1)
d.rep(r'''      <div class="header-row">
''', r'''      <div class="header-row">
        <a id="hubLink" class="icon-circle" href="../../" aria-label="Volver a Resident Assist" title="Volver a Resident Assist">
          <svg viewBox="0 0 24 24" class="ic"><path d="M15 18l-6-6 6-6"/></svg>
        </a>
''', 1)
d.rep(r'''            <button id="todayBtn" class="today-pill hidden" type="button">Volver a hoy</button>
          </div>
          <p id="headerSubtitle" class="header-subtitle hidden"></p>
''', r'''          </div>
''', 1)
d.rep(r'''          <button id="themeBtn" class="icon-circle" type="button" aria-label="Cambiar tema" title="Cambiar tema"></button>
        </div>
      </div>

      <!-- Tira semanal (visible en Mi día) -->
''', r'''          <button id="ajustesBtn" class="icon-circle" type="button" aria-label="Ajustes" title="Ajustes">
            <svg viewBox="0 0 24 24" class="ic"><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2.2"/><circle cx="8" cy="17" r="2.2"/></svg>
          </button>
          <button id="themeBtn" class="icon-circle" type="button" aria-label="Cambiar tema" title="Cambiar tema"></button>
        </div>
      </div>
      <p id="headerSubtitle" class="header-subtitle hidden"></p>

      <!-- Tira semanal (visible en Hoy) -->
''', 1)
d.rep(r'''        <div id="weekStrip" class="week-strip" role="tablist" aria-label="Días de la semana"></div>
        <button id="nextWeek" class="week-chevron" type="button" aria-label="Semana siguiente">
          <svg viewBox="0 0 24 24" class="ic"><path d="M9 18l6-6-6-6"/></svg>
        </button>
        <button id="monthCalBtn" class="month-cal-btn" type="button" aria-label="Calendario mensual">
          <svg viewBox="0 0 24 24" class="ic"><rect x="3" y="4" width="18" height="18" rx="3"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
          <span>Mes</span>
        </button>
''', r'''        <div id="weekStrip" class="week-strip" role="group" aria-label="Días de la semana"></div>
        <button id="nextWeek" class="week-chevron" type="button" aria-label="Semana siguiente">
          <svg viewBox="0 0 24 24" class="ic"><path d="M9 18l6-6-6-6"/></svg>
        </button>
        <button id="todayBtn" class="today-pill hidden" type="button" aria-label="Volver a hoy">Hoy</button>
''', 1)
d.rep(r'''    <!-- TAB 1: MI DÍA -->
''', r'''    <!-- TAB 1: HOY -->
''', 1)
d.rep(r'''        <h2>Tu día está en blanco</h2>
        <p>Toca <b>+</b> para crear una actividad o aplica una rutina desde la pestaña <b>Rutinas</b>.</p>
        <div class="empty-actions">
          <button id="emptyAddBtn" class="btn-primary sm" type="button">Nueva actividad</button>
          <button id="emptyTplBtn" class="btn-soft sm" type="button">Ver rutinas</button>
''', r'''        <h2 id="emptyTitle">Tu día está en blanco</h2>
        <p id="emptyText">Toca <b>+</b> y escribe o dicta: «Estudiar sepsis 8 pm 45 min».</p>
        <div class="empty-actions">
          <button id="emptyBienvBtn" class="btn-primary sm hidden" type="button">Armar mi semana</button>
          <button id="emptyAddBtn" class="btn-primary sm" type="button">Nueva actividad</button>
          <button id="emptyTplBtn" class="btn-soft sm" type="button">Ver rutinas</button>
          <button id="emptyDemoBtn" class="btn-soft sm hidden" type="button">Ver un ejemplo</button>
''', 1)
d.rep(r'''    <!-- TAB 2: RUTINAS -->
''', r'''    <!-- TAB 2: SEMANA -->
    <section id="viewSemana" class="view">
      <div class="sem-nav">
        <button id="semPrev" class="week-chevron" type="button" aria-label="Semana anterior">
          <svg viewBox="0 0 24 24" class="ic"><path d="M15 18l-6-6 6-6"/></svg>
        </button>
        <div class="sem-centro">
          <div id="semTitulo" class="month-title" aria-live="polite">--</div>
          <button id="semHoy" class="today-pill hidden" type="button">Esta semana</button>
        </div>
        <button id="semNext" class="week-chevron" type="button" aria-label="Semana siguiente">
          <svg viewBox="0 0 24 24" class="ic"><path d="M9 18l6-6-6-6"/></svg>
        </button>
      </div>
      <div id="semDias" class="sem-dias"></div>
      <div id="semResumen" class="surface horas-card"></div>
    </section>

    <!-- TAB 3: GUARDIAS -->
    <section id="viewGuardias" class="view">
      <div id="rolProxima"></div>
      <div class="surface mes-card">
        <div class="month-nav">
          <button type="button" id="prevMonthBtn" class="week-chevron" aria-label="Mes anterior">
            <svg viewBox="0 0 24 24" class="ic"><path d="M15 18l-6-6 6-6"/></svg>
          </button>
          <div id="monthTitle" class="month-title" aria-live="polite">--</div>
          <button type="button" id="nextMonthBtn" class="week-chevron" aria-label="Mes siguiente">
            <svg viewBox="0 0 24 24" class="ic"><path d="M9 18l6-6-6-6"/></svg>
          </button>
        </div>
        <div class="month-grid-head" aria-hidden="true"><span>L</span><span>M</span><span>X</span><span>J</span><span>V</span><span>S</span><span>D</span></div>
        <div id="monthGrid" class="month-grid"></div>
        <div id="monthLegend" class="mes-leyenda" aria-hidden="true">
          <span><i class="ley-g"></i>Guardia</span><span><i class="ley-p"></i>Posguardia</span><span><i class="ley-v"></i>Vacaciones</span><span><i class="ley-a"></i>Actividades</span>
        </div>
        <p id="monthCuenta" class="mes-cuenta"></p>
      </div>
      <div id="rolLista" class="rol-lista"></div>
    </section>

    <!-- TAB 4: RUTINAS -->
''', 1)
d.rep(r'''      <button id="saveDayRoutineBtn" class="dashed-btn" type="button">
        <svg viewBox="0 0 24 24" class="ic"><path d="M12 5v14M5 12h14"/></svg>
        <span>Guardar día actual como rutina</span>
      </button>
''', r'''      <div class="rutina-altas">
        <button id="newRoutineBtn" class="dashed-btn" type="button">
          <svg viewBox="0 0 24 24" class="ic"><path d="M12 5v14M5 12h14"/></svg>
          <span>Nueva rutina</span>
        </button>
        <button id="saveDayRoutineBtn" class="dashed-btn" type="button">
          <svg viewBox="0 0 24 24" class="ic"><path d="M19 21l-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
          <span>Guardar este día</span>
        </button>
      </div>
''', 1)
d.rep(r'''    <!-- TAB 3: HISTORIAL -->
''', r'''    <!-- TAB 5: AVANCES -->
''', 1)
d.rep(r'''      <div class="surface chart-card">
''', r'''      <div class="surface chart-card">
        <div class="eyebrow">Lo que se repite · 4 semanas</div>
        <div id="habitosList" class="habitos-list"></div>
      </div>

      <div class="surface chart-card">
        <div class="eyebrow">12 semanas</div>
        <div id="calorTooltip" class="chart-tooltip" aria-live="polite">Toca un día para ver el detalle</div>
        <div id="calorMapa" class="calor-mapa" role="group" aria-label="Lo cumplido cada día en las últimas 12 semanas"></div>
        <div class="calor-leyenda" aria-hidden="true"><span>Menos</span><i class="n0"></i><i class="n1"></i><i class="n2"></i><i class="n3"></i><i class="n4"></i><span>Más</span><span class="cal-gua"><i></i>Guardia</span></div>
      </div>

      <div id="horasHechas" class="surface chart-card horas-card"></div>

      <details class="surface chart-card detalle-dias">
        <summary>Detalle por día</summary>
''', 1)
d.rep(r'''        <div id="historyChart" class="history-chart" role="img" aria-label="Gráfica de constancia de los últimos 14 días"></div>
      </div>

      <div class="surface recent-card">
        <div class="eyebrow" style="margin-bottom:8px;">Última semana</div>
        <div id="recentList" class="recent-list"></div>
      </div>
    </section>

    <!-- TAB 4: CASA -->
    <section id="viewCasa" class="view">
      <div id="scenesList" class="scenes-list"></div>
      <p id="scenesHint" class="scenes-hint hidden">Toca una escena para activarla o enlázala al crear una actividad.</p>

      <div class="casa-block">
        <div class="eyebrow">Avisos y respaldo</div>
        <div id="selftest-output" class="selftest-output"></div>
        <div class="surface settings-list">
          <div class="settings-row">
            <div class="settings-copy">
              <b>Ritmo v1.4</b>
              <small id="selftestCount">Autodiagnóstico (21 pruebas)</small>
            </div>
            <button id="btn-run-selftest" class="btn-soft sm" type="button">Ejecutar</button>
          </div>
          <div class="settings-row">
            <div class="settings-copy">
              <b>Notificaciones del navegador</b>
              <small id="notifStatusText">Te avisa antes y al iniciar cada bloque</small>
            </div>
            <div class="backup-btns">
              <button id="notifBtn" class="btn-soft sm" type="button">Activar</button>
              <button id="notifTestBtn" class="btn-soft sm" type="button">Probar aviso</button>
            </div>
          </div>
          <div class="settings-row">
            <div class="settings-copy">
              <b>Calendario Resident Assist y Guardias</b>
              <small id="raBridgeMeta">Sincroniza tu Rol de guardias, planes de estudio o exporta a Apple/Google Calendar (.ics).</small>
            </div>
            <div class="backup-btns">
              <button id="syncRolBtn" class="btn-soft sm" type="button">Sincronizar Rol (30 d)</button>
              <button id="exportIcsBtn" class="btn-soft sm" type="button">Exportar .ics</button>
            </div>
          </div>
          <div class="settings-row">
            <div class="settings-copy">
              <b>Respaldo local (JSON)</b>
              <small>Exporta tus actividades, rutinas y escenas o restaura un archivo. No incluye las URLs de los webhooks: reconéctalas en Casa.</small>
            </div>
            <div class="backup-btns">
              <button id="exportBtn" class="btn-soft sm" type="button">
                <svg viewBox="0 0 24 24" class="ic"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
                Exportar
              </button>
              <label class="btn-soft sm file-btn">
                <svg viewBox="0 0 24 24" class="ic"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
                Importar
                <input id="importFile" type="file" accept="application/json" hidden>
              </label>
            </div>
          </div>
        </div>
      </div>
''', r'''        <div id="historyChart" class="history-chart" role="group" aria-label="Constancia de los últimos 14 días"></div>
        <div class="eyebrow" style="margin:16px 0 4px;">Última semana</div>
        <div id="recentList" class="recent-list"></div>
      </details>
''', 1)
d.rep(r'''  <!-- Floating Pill Bottom Navigation (4 tabs exactas de Base44) -->
''', r'''  <!-- Navegación inferior: 5 pestañas, como las demás apps -->
''', 1)
d.rep(r'''        <span>Mi día</span>
''', r'''        <span>Hoy</span>
      </button>
      <button data-view="viewSemana" class="dock-tab" type="button">
        <svg viewBox="0 0 24 24" class="ic"><path d="M4 5h16M4 5v0"/><rect x="3" y="4" width="18" height="4" rx="1.6"/><rect x="3" y="10" width="12" height="4" rx="1.6"/><rect x="3" y="16" width="16" height="4" rx="1.6"/></svg>
        <span>Semana</span>
      </button>
      <button data-view="viewGuardias" class="dock-tab" type="button">
        <svg viewBox="0 0 24 24" class="ic"><path d="M7 17v-5a5 5 0 0 1 10 0v5"/><rect x="4" y="17" width="16" height="4" rx="1.4"/><path d="M12 2.5v1.8M4.6 5.6l1.2 1.2M19.4 5.6l-1.2 1.2"/></svg>
        <span>Guardias</span>
''', 1)
d.rep(r'''        <span>Historial</span>
      </button>
      <button data-view="viewCasa" class="dock-tab" type="button">
        <svg viewBox="0 0 24 24" class="ic"><path d="M3 10.5L12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>
        <span>Casa</span>
''', r'''        <span>Avances</span>
''', 1)
d.rep(r'''<!-- Dialog: Actividad -->
''', r'''<!-- Hoja: Actividad -->
''', 1)
d.rep(r'''      <input id="fTitle" aria-label="Nombre de la actividad" class="input-field" placeholder="¿Qué vas a hacer?" required autocomplete="off">
    </div>
    <div id="emojiQuick" class="emoji-quick" aria-label="Emojis rápidos"></div>
''', r'''      <input id="fTitle" aria-label="Nombre de la actividad" class="input-field" placeholder="Estudiar mañana 8 pm 45 min" required autocomplete="off" enterkeyhint="done">
    </div>
    <p id="fEntendi" class="entendi" aria-live="polite"></p>

    <div id="fCats" class="chips-row cats" role="group" aria-label="Categoría"></div>

    <div class="field-row">
      <label class="field sin-rutina">
        <span>Día</span>
        <input id="fDate" class="input-field" type="date" required>
      </label>
      <label id="startWrap" class="field">
        <span>Inicio</span>
        <input id="fStart" class="input-field" type="time" required>
      </label>
    </div>

    <div class="field-row">
      <label class="field">
        <span>Duración (min)</span>
        <input id="fDur" class="input-field" type="number" inputmode="numeric" min="5" step="5" value="30" required>
      </label>
      <label class="field sin-rutina">
        <span>Repetir</span>
        <select id="fRepeat" class="input-field">
          <option value="none">Solo este día</option>
          <option value="daily">Todos los días</option>
          <option value="weekdays">Lunes a viernes</option>
          <option value="dias">Elegir días</option>
          <option value="weekly">Cada semana</option>
          <option value="mensual">Cada mes</option>
        </select>
      </label>
    </div>

    <div id="durChips" class="chips-row" role="group" aria-label="Duraciones comunes">
      <button type="button" class="chip-btn" data-dur="15">15m</button>
      <button type="button" class="chip-btn" data-dur="30">30m</button>
      <button type="button" class="chip-btn" data-dur="45">45m</button>
      <button type="button" class="chip-btn" data-dur="60">1h</button>
      <button type="button" class="chip-btn" data-dur="90">1.5h</button>
      <button type="button" class="chip-btn" data-dur="120">2h</button>
    </div>

    <div id="fDiasWrap" class="field hidden sin-rutina">
      <span id="fDiasLbl">Días de la semana</span>
      <div id="fDias" class="dias-row" role="group" aria-labelledby="fDiasLbl"></div>
    </div>
    <div id="fSoloWrap" class="field hidden sin-rutina">
      <span id="fSoloLbl">Según tu rol, aparece</span>
      <div id="fSolo" class="chips-row" role="group" aria-labelledby="fSoloLbl">
        <button type="button" class="chip-btn" data-solo="guardia">En guardia</button>
        <button type="button" class="chip-btn" data-solo="posguardia">En posguardia</button>
        <button type="button" class="chip-btn" data-solo="libre">Sin guardia</button>
      </div>
    </div>
''', 1)
d.rep(r'''    <div class="field-row">
      <label id="startWrap" class="field">
        <span>Inicio</span>
        <input id="fStart" class="input-field" type="time" required>
      </label>
      <label class="field">
        <span>Duración (min)</span>
        <input id="fDur" class="input-field" type="number" min="5" step="5" value="30" required>
      </label>
    </div>

    <div id="durChips" class="chips-row">
      <button type="button" class="chip-btn" data-dur="15">15m</button>
      <button type="button" class="chip-btn" data-dur="30">30m</button>
      <button type="button" class="chip-btn" data-dur="45">45m</button>
      <button type="button" class="chip-btn" data-dur="60">1h</button>
      <button type="button" class="chip-btn" data-dur="90">1.5h</button>
      <button type="button" class="chip-btn" data-dur="120">2h</button>
    </div>

    <div class="field">
      <span>Color</span>
      <div id="fColors" class="palette-row"></div>
    </div>

    <div class="field-row">
      <label class="field">
        <span>Repetir</span>
        <select id="fRepeat" class="input-field">
          <option value="none">Solo este día</option>
          <option value="daily">Todos los días</option>
          <option value="weekdays">Lunes a viernes</option>
          <option value="weekly">Cada semana</option>
        </select>
      </label>
      <label class="field">
        <span>Recordatorio</span>
        <select id="fRemind" class="input-field">
          <option value="0">Al iniciar</option>
          <option value="5">5 min antes</option>
          <option value="15" selected>15 min antes</option>
          <option value="30">30 min antes</option>
          <option value="60">1 hora antes</option>
        </select>
      </label>
    </div>
    <div class="field-row">
      <label class="field">
        <span>Escena al empezar</span>
        <select id="fScene" class="input-field"><option value="">Ninguna</option></select>
      </label>
      <label class="field">
        <span>Abrir app al tocar</span>
        <select id="fAppLink" class="input-field">
          <option value="">Ninguna</option>
          <option value="study">Resident Study</option>
          <option value="enarm">ENARM Assist</option>
          <option value="usmle">USMLE Assist</option>
          <option value="tyo">TyO Assist</option>
          <option value="mg">MG Assist</option>
          <option value="urg">Urg Assist</option>
          <option value="receta">Recetario</option>
          <option value="hub">Resident Assist (Hub)</option>
        </select>
      </label>
    </div>

    <label class="field">
      <span>Pasos (uno por línea)</span>
      <textarea id="fSteps" class="input-field" rows="3" placeholder="Agua&#10;Ducha&#10;Desayunar"></textarea>
    </label>
''', r'''    <details id="fMas" class="mas-opciones">
      <summary>Más opciones <small id="fMasResumen"></small></summary>
      <div class="mas-cuerpo">
        <label class="field">
          <span>Pasos (uno por línea)</span>
          <textarea id="fSteps" class="input-field" rows="3" placeholder="Agua&#10;Ducha&#10;Desayunar"></textarea>
        </label>
        <div class="field-row">
          <label class="field">
            <span>Recordatorio</span>
            <select id="fRemind" class="input-field">
              <option value="0">Al iniciar</option>
              <option value="5">5 min antes</option>
              <option value="15" selected>15 min antes</option>
              <option value="30">30 min antes</option>
              <option value="60">1 hora antes</option>
            </select>
          </label>
          <label id="fHastaWrap" class="field hidden sin-rutina">
            <span>Se repite hasta (opcional)</span>
            <input id="fHasta" class="input-field" type="date">
          </label>
        </div>
        <div class="field-row">
          <label class="field sin-rutina">
            <span>Abrir app al tocar</span>
            <select id="fAppLink" class="input-field"><option value="">Ninguna</option></select>
          </label>
          <label class="field">
            <span>Atajo del iPhone</span>
            <select id="fScene" class="input-field"><option value="">Ninguno</option></select>
          </label>
        </div>
        <div class="field">
          <span id="fColorLbl">Color</span>
          <div id="fColors" class="palette-row" role="group" aria-labelledby="fColorLbl"></div>
        </div>
        <div id="emojiQuick" class="emoji-quick" role="group" aria-label="Emojis rápidos"></div>
      </div>
    </details>
''', 1)
d.rep(r'''<!-- Dialog: Guardar rutina -->
''', r'''<!-- Hoja: Mover una actividad de hoy -->
<dialog id="moverDialog" class="modal" aria-labelledby="moverDialogTitle">
  <div class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="moverDialogTitle">Mover</h3>
      <button type="button" class="icon-circle sm" data-cerrar aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <div id="moverOpciones" class="opciones-lista"></div>
  </div>
</dialog>

<!-- Hoja: Acomodar lo que se pasó -->
<dialog id="acomodarDialog" class="modal" aria-labelledby="acomodarDialogTitle">
  <div class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="acomodarDialogTitle">Acomodar mi día</h3>
      <button type="button" class="icon-circle sm" data-cerrar aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <p id="acomodarDesc" class="modal-desc"></p>
    <div id="acomodarLista" class="acomodar-lista"></div>
    <div class="modal-foot">
      <span class="spacer"></span>
      <button type="button" class="btn-ghost" data-cerrar>Cancelar</button>
      <button type="button" id="acomodarOk" class="btn-primary">Acomodar</button>
    </div>
  </div>
</dialog>

<!-- Hoja: Rol de guardias -->
<dialog id="rolDialog" class="modal" aria-labelledby="rolDialogTitle">
  <form id="rolForm" method="dialog" class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="rolDialogTitle">Tu rol de guardias</h3>
      <button type="button" class="icon-circle sm" data-cerrar aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <p id="rolDesc" class="modal-desc"></p>
    <div class="field">
      <span id="rolCadaLbl">¿Cada cuánto te toca?</span>
      <div id="rolCadaChips" class="chips-row" role="group" aria-labelledby="rolCadaLbl">
        <button type="button" class="chip-btn" data-cada="2">AB</button>
        <button type="button" class="chip-btn" data-cada="3">ABC</button>
        <button type="button" class="chip-btn" data-cada="4">ABCD</button>
        <button type="button" class="chip-btn" data-cada="5">A–E</button>
        <button type="button" class="chip-btn" data-cada="6">A–F</button>
        <button type="button" class="chip-btn" data-cada="7">Una por semana</button>
      </div>
    </div>
    <div class="field-row">
      <label class="field">
        <span>Cada (días)</span>
        <input id="rolCada" class="input-field" type="number" inputmode="numeric" min="2" max="30" value="4" required>
      </label>
      <label class="field">
        <span>Próxima guardia de tu rol</span>
        <input id="rolInicio" class="input-field" type="date" required>
      </label>
    </div>
    <div class="field">
      <span id="rolHorLbl">Horario</span>
      <div id="rolHorarios" class="chips-row" role="group" aria-labelledby="rolHorLbl">
        <button type="button" class="chip-btn" data-ent="07:00" data-sal="07:00" data-sig="1">24 h</button>
        <button type="button" class="chip-btn" data-ent="07:00" data-sal="15:00" data-sig="1">32 h</button>
        <button type="button" class="chip-btn" data-ent="07:00" data-sal="15:00" data-sig="0">Matutina</button>
        <button type="button" class="chip-btn" data-ent="14:00" data-sal="21:00" data-sig="0">Vespertina</button>
        <button type="button" class="chip-btn" data-ent="19:00" data-sal="07:00" data-sig="1">Nocturna</button>
      </div>
    </div>
    <div class="field-row">
      <label class="field"><span>Entrada</span><input id="rolEnt" class="input-field" type="time" value="07:00" required></label>
      <label class="field"><span>Salida</span><input id="rolSal" class="input-field" type="time" value="07:00" required></label>
    </div>
    <label id="rolSigWrap" class="switch-row hidden">
      <span><span class="switch-title">Salgo al día siguiente</span><span id="rolSigSub" class="switch-sub"></span></span>
      <span class="switch"><input id="rolSig" type="checkbox"><span class="switch-track"></span></span>
    </label>
    <label class="field">
      <span>Nombre (opcional)</span>
      <input id="rolNombre" class="input-field" maxlength="60" autocomplete="off" placeholder="Guardia ABCD">
    </label>
    <p id="rolVista" class="entendi" aria-live="polite"></p>
    <div class="modal-foot">
      <button type="button" id="rolQuitar" class="btn-danger-ghost hidden">Quitar</button>
      <span class="spacer"></span>
      <button type="button" class="btn-ghost" data-cerrar>Cancelar</button>
      <button type="submit" class="btn-primary">Guardar rol</button>
    </div>
  </form>
</dialog>

<!-- Hoja: Un día del calendario de guardias -->
<dialog id="diaDialog" class="modal" aria-labelledby="diaDialogTitle">
  <div class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="diaDialogTitle">Día</h3>
      <button type="button" class="icon-circle sm" data-cerrar aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <p id="diaDesc" class="modal-desc"></p>
    <div id="diaOpciones" class="opciones-lista"></div>
  </div>
</dialog>

<!-- Hoja: Vacaciones -->
<dialog id="vacDialog" class="modal" aria-labelledby="vacDialogTitle">
  <form id="vacForm" method="dialog" class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="vacDialogTitle">Vacaciones o permiso</h3>
      <button type="button" class="icon-circle sm" data-cerrar aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <p class="modal-desc">Esos días no cuentan guardias ni aparecen tus actividades de hospital que se repiten.</p>
    <div class="field-row">
      <label class="field"><span>Desde</span><input id="vacDesde" class="input-field" type="date" required></label>
      <label class="field"><span>Hasta</span><input id="vacHasta" class="input-field" type="date" required></label>
    </div>
    <label class="field"><span>Nota (opcional)</span><input id="vacNota" class="input-field" maxlength="80" autocomplete="off" placeholder="Vacaciones de verano"></label>
    <div class="modal-foot">
      <span class="spacer"></span>
      <button type="button" class="btn-ghost" data-cerrar>Cancelar</button>
      <button type="submit" class="btn-primary">Guardar</button>
    </div>
  </form>
</dialog>

<!-- Hoja: Guardar el día como rutina -->
''', 1)
d.rep(r'''<!-- Dialog: Escena -->
''', r'''<!-- Hoja: Crear o editar una rutina -->
<dialog id="rutinaDialog" class="modal" aria-labelledby="rutinaDialogTitle">
  <form id="rutinaForm" method="dialog" class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="rutinaDialogTitle">Editar rutina</h3>
      <button type="button" class="icon-circle sm" data-cerrar aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <div class="title-row">
      <input id="tEmoji" class="emoji-box" maxlength="4" value="📌" aria-label="Emoji de la rutina">
      <input id="tName" aria-label="Nombre de la rutina" class="input-field" placeholder="Ej. Día de consulta" required autocomplete="off">
    </div>
    <div class="field">
      <span id="tAutoLbl">¿Cuándo se pone?</span>
      <div id="tAuto" class="chips-row" role="group" aria-labelledby="tAutoLbl">
        <button type="button" class="chip-btn" data-auto="">Yo la aplico</button>
        <button type="button" class="chip-btn" data-auto="guardia">Sola en mis guardias</button>
        <button type="button" class="chip-btn" data-auto="posguardia">Sola en posguardia</button>
        <button type="button" class="chip-btn" data-auto="libre">Sola sin guardia</button>
      </div>
    </div>
    <div id="tItems" class="rut-items"></div>
    <button type="button" id="tAdd" class="dashed-btn">
      <svg viewBox="0 0 24 24" class="ic"><path d="M12 5v14M5 12h14"/></svg>
      <span>Agregar actividad</span>
    </button>
    <div class="modal-foot">
      <button type="button" id="tBorrar" class="btn-danger-ghost hidden">Borrar</button>
      <span class="spacer"></span>
      <button type="button" class="btn-ghost" data-cerrar>Cancelar</button>
      <button type="submit" class="btn-primary">Guardar</button>
    </div>
  </form>
</dialog>

<!-- Hoja: Armar mi semana (bienvenida en 3 pasos) -->
<dialog id="bienvDialog" class="modal" aria-labelledby="bienvDialogTitle">
  <div class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="bienvDialogTitle">Armar mi semana</h3>
      <button type="button" class="icon-circle sm" data-cerrar aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <div id="bienvPasos" class="bienv-pasos" aria-hidden="true"><i></i><i></i><i></i></div>
    <div id="bienvCuerpo" class="bienv-cuerpo"></div>
    <div class="modal-foot">
      <button type="button" id="bienvAtras" class="btn-ghost">Atrás</button>
      <span class="spacer"></span>
      <button type="button" id="bienvSig" class="btn-primary">Siguiente</button>
    </div>
  </div>
</dialog>

<!-- Hoja: Ajustes -->
<dialog id="ajustesDialog" class="modal" aria-labelledby="ajustesDialogTitle">
  <div class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="ajustesDialogTitle">Ajustes de Ritmo</h3>
      <button type="button" class="icon-circle sm" data-cerrar aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>

    <div class="settings-list ajustes-lista">
      <div class="settings-row">
        <div class="settings-copy">
          <b>Mi día va de</b>
          <small>Para calcular tus ratos libres y acomodar pendientes</small>
        </div>
        <div class="horario-dia">
          <input id="ajDespertar" class="date-pill-input" type="time" aria-label="Hora en que empieza mi día">
          <span aria-hidden="true">a</span>
          <input id="ajDormir" class="date-pill-input" type="time" aria-label="Hora en que termina mi día">
        </div>
      </div>
      <div class="settings-row">
        <div class="settings-copy">
          <b>Armar mi semana</b>
          <small>Rol, hospital, estudio, ejercicio y descanso en 3 pasos</small>
        </div>
        <button id="ajBienvBtn" class="btn-soft sm" type="button">Empezar</button>
      </div>
      <div class="settings-row">
        <div class="settings-copy">
          <b>Avisos</b>
          <small id="notifStatusText">Te avisa antes y al iniciar cada bloque</small>
        </div>
        <div class="backup-btns">
          <button id="notifBtn" class="btn-soft sm" type="button">Activar</button>
          <button id="notifTestBtn" class="btn-soft sm" type="button">Probar aviso</button>
        </div>
      </div>
      <div class="settings-row">
        <div class="settings-copy">
          <b>Pasar a mi calendario (.ics)</b>
          <small>Los avisos de Ritmo suenan con la app abierta. Para que tu teléfono te avise siempre, pásalo a Apple o Google Calendar.</small>
          <small id="raBridgeMeta" class="aj-meta"></small>
        </div>
        <button id="exportIcsBtn" class="btn-soft sm" type="button">Exportar</button>
      </div>
      <div class="settings-row">
        <div class="settings-copy">
          <b>Respaldo de Ritmo</b>
          <small>Actividades, rutinas, guardias y avances en un archivo de este teléfono</small>
        </div>
        <div class="backup-btns">
          <button id="exportBtn" class="btn-soft sm" type="button">
            <svg viewBox="0 0 24 24" class="ic"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
            Exportar
          </button>
          <label class="btn-soft sm file-btn">
            <svg viewBox="0 0 24 24" class="ic"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
            Importar
            <input id="importFile" type="file" accept="application/json" hidden>
          </label>
        </div>
      </div>
    </div>

    <div class="ajustes-grupo">
      <div class="section-head"><h4 class="eyebrow">Atajos del iPhone</h4><button id="newSceneBtn" class="btn-soft sm" type="button">Nuevo</button></div>
      <p class="modal-desc">Un toque corre un atajo tuyo de la app Atajos: No molestar, luces, playlist… También puedes ligarlo a una actividad.</p>
      <div id="scenesList" class="scenes-list"></div>
    </div>

    <div class="settings-list ajustes-lista">
      <div class="settings-row">
        <div class="settings-copy">
          <b>Ritmo v2.0</b>
          <small id="selftestCount">Autodiagnóstico (48 pruebas)</small>
        </div>
        <button id="btn-run-selftest" class="btn-soft sm" type="button">Ejecutar</button>
      </div>
    </div>
    <div id="selftest-output" class="selftest-output" role="status"></div>
  </div>
</dialog>

<!-- Hoja: Atajo del iPhone (escena) -->
''', 1)
d.rep(r'''      <h3 id="sceneDialogTitle">Nueva escena</h3>
''', r'''      <h3 id="sceneDialogTitle">Nuevo atajo</h3>
''', 1)
d.rep(r'''      <span>URL del webhook (HTTPS)</span>
      <input id="sUrl" class="input-field" type="url" placeholder="https://tu-casa.ui.nabu.casa/api/webhook/modo_estudio">
    </label>
    <label class="field">
      <span>Payload JSON (opcional)</span>
      <textarea id="sBody" class="input-field mono" rows="2" placeholder='{"brillo": 80}'></textarea>
    </label>
''', r'''      <span>Nombre exacto en la app Atajos</span>
      <input id="sAtajo" class="input-field" maxlength="80" autocomplete="off" placeholder="Modo estudio">
    </label>
    <p id="sNota" class="modal-desc">Créalo antes en la app Atajos del iPhone y escribe aquí el mismo nombre.</p>
''', 1)
d.rep(r'''
    <div id="focusSteps" class="focus-steps"></div>
''', r'''
    <div id="focusModos" class="chips-row focus-modos" role="group" aria-label="Ciclos de enfoque y descanso">
      <button type="button" class="chip-btn" data-modo="continuo">Continuo</button>
      <button type="button" class="chip-btn" data-modo="25/5">25 y 5</button>
      <button type="button" class="chip-btn" data-modo="50/10">50 y 10</button>
    </div>

    <div id="focusSteps" class="focus-steps"></div>
''', 1)
d.rep(r'''<div id="toast" class="toast" role="status" aria-live="polite"></div>

<!-- Dialog: Calendario mensual (v1.1) -->
<dialog id="monthDialog" class="modal" aria-labelledby="monthDialogTitle">
  <div class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3 id="monthDialogTitle">Calendario mensual</h3>
      <button type="button" id="closeMonth" class="icon-circle sm" aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <div class="month-nav">
      <button type="button" id="prevMonthBtn" class="btn-soft sm">&larr; Ant.</button>
      <div id="monthTitle" class="month-title">--</div>
      <button type="button" id="nextMonthBtn" class="btn-soft sm">Sig. &rarr;</button>
    </div>
    <div class="month-grid-head"><span>L</span><span>M</span><span>X</span><span>J</span><span>V</span><span>S</span><span>D</span></div>
    <div id="monthGrid" class="month-grid"></div>
    <p id="monthLegend" class="switch-sub">G = Guardia (rol compartido) · punto morado = bloques del día.</p>
    <div class="modal-foot">
      <button type="button" id="monthSyncRolBtn" class="btn-soft sm">Sincronizar Rol</button>
      <button type="button" id="monthIcsBtn" class="btn-primary sm">Exportar mes (.ics)</button>
    </div>
  </div>
</dialog>

<script src="../../core/ra-ritmo-1.0.js"></script>
<script src="app.js"></script>
''', r'''<div id="toast" class="toast" role="status" aria-live="polite"><span id="toastTxt"></span><button id="toastBtn" type="button" class="toast-btn hidden">Deshacer</button></div>

<script src="../../core/ra-ritmo-1.0.js?v=1.0.1"></script>
<script src="motor.js?v=2.0"></script>
<script src="app.js?v=2.0"></script>
<script src="vistas.js?v=2.0"></script>
''', 1)
d.save()

d = Doc("apps/ritmo/app.js")
d.rep(r'''// Ritmo v1.4 — integrado a Resident Assist (residentassist.app/apps/ritmo/), diseño propio
const $ = s => document.querySelector(s);

const RITMO_CFG = { version: '1.4', cacheName: 'ritmo-v1.4' };
const RAR = (window.RARitmo && /^1\./.test(window.RARitmo.version)) ? window.RARitmo : null;
''', r'''// Ritmo v2.0 — el planificador de guardia de Resident Assist (residentassist.app/apps/ritmo/)
// motor.js: la lógica sin pantalla · app.js: estado, Hoy, Rutinas y Enfoque · vistas.js: Semana, Guardias, Avances, Ajustes y hojas.
// app.js pinta Hoy en cuanto llega; vistas.js entra después y termina el arranque (así la primera visita se ve antes).
const $ = s => document.querySelector(s);

const RITMO_CFG = { version: '2.0', cacheName: 'ritmo-v2.0' };
const RAR = (window.RARitmo && typeof window.RARitmo.actsDelDia === 'function') ? window.RARitmo : null;
const M = window.RitmoMotor;
''', 1)
d.rep(r'''  trash: '<svg viewBox="0 0 24 24" class="ic"><polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6M14 11v6"/></svg>',
''', r'''  trash: '<svg viewBox="0 0 24 24" class="ic"><polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6M14 11v6"/></svg>',
  plus: '<svg viewBox="0 0 24 24" class="ic"><path d="M12 5v14M5 12h14"/></svg>',
  right: '<svg viewBox="0 0 24 24" class="ic"><path d="M9 18l6-6-6-6"/></svg>',
''', 1)
d.rep(r'''const dayTitle = ymd => {
  const diff = Math.round((parseYmd(ymd) - parseYmd(todayYmd())) / 86400000);
  if (diff === 0) return 'Hoy';
  if (diff === 1) return 'Mañana';
  if (diff === -1) return 'Ayer';
  return parseYmd(ymd).toLocaleDateString('es', { weekday: 'long' });
};
const weekdayName = ymd => parseYmd(ymd).toLocaleDateString('es', { weekday: 'long' });
const longDate = ymd => parseYmd(ymd).toLocaleDateString('es', { day: 'numeric', month: 'short' });
const fullDate = ymd => parseYmd(ymd).toLocaleDateString('es', { day: 'numeric', month: 'long' });
const dowLetter = ymd => ['D', 'L', 'M', 'X', 'J', 'V', 'S'][parseYmd(ymd).getDay()];
const minutesFromTime = t => { if (!t) return null; const [h, m] = t.split(':').map(Number); return h * 60 + m; };
const clockFromMinutes = min => { min = ((min % 1440) + 1440) % 1440; return `${pad(Math.floor(min / 60))}:${pad(min % 60)}`; };
const formatDuration = min => {
  min = Number(min) || 0;
  if (min < 60) return `${min} min`;
  const h = Math.floor(min / 60), m = min % 60;
  return m ? `${h} h ${m} min` : `${h} h`;
};
''', r'''const mayus = s => s.charAt(0).toUpperCase() + s.slice(1);
const diasEntre = (a, b) => Math.round((parseYmd(b) - parseYmd(a)) / 86400000);
const dayTitle = ymd => {
  const diff = diasEntre(todayYmd(), ymd);
  if (diff === 0) return 'Hoy';
  if (diff === 1) return 'Mañana';
  if (diff === -1) return 'Ayer';
  return mayus(weekdayName(ymd));
};
// Los nombres van escritos aquí: pedirlos al navegador (toLocaleDateString) en cada día de la semana y del mes trababa la primera pantalla
const NOMBRES_DIA = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
const NOMBRES_MES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
const weekdayName = ymd => NOMBRES_DIA[parseYmd(ymd).getDay()];
const monthName = ymd => NOMBRES_MES[Number(ymd.slice(5, 7)) - 1];
const longDate = ymd => `${Number(ymd.slice(8))} ${monthName(ymd).slice(0, 3)}`;
const fullDate = ymd => `${Number(ymd.slice(8))} de ${monthName(ymd)}`;
const cuando = ymd => { const n = diasEntre(todayYmd(), ymd); return n === 0 ? 'hoy' : n === 1 ? 'mañana' : n === -1 ? 'ayer' : n > 0 ? `en ${n} días` : `hace ${-n} días`; };
const dowLetter = ymd => ['D', 'L', 'M', 'X', 'J', 'V', 'S'][parseYmd(ymd).getDay()];
const minutesFromTime = t => { if (!t) return null; const [h, m] = t.split(':').map(Number); return h * 60 + m; };
const clockFromMinutes = min => { min = ((min % 1440) + 1440) % 1440; return `${pad(Math.floor(min / 60))}:${pad(min % 60)}`; };
const formatDuration = min => M.duracion(min);
''', 1)
d.rep(r'''const markKey = (a, ds, i) => `${a.id}|${ds}` + (i !== undefined ? `|${i}` : '');
''', r'''// Solo enlaces a páginas de esta misma plataforma (un respaldo alterado podría traer otra cosa)
const enlaceSeguro = h => (/^(?:\.\.?\/|#)[\w/?=&.%#-]*$/i.test(String(h || '')) ? h : '');
const markKey = (a, ds, i) => `${a.id}|${ds}` + (i !== undefined ? `|${i}` : '');
const plural = (n, uno, varios) => `${n} ${n === 1 ? uno : varios}`;
// Repinta solo si cambió: Hoy se revisa cada 15 segundos y el lector de pantalla no debe perder su lugar.
const pintado = new WeakMap();
const pintar = (el, html) => { if (pintado.get(el) !== html) { el.innerHTML = html; pintado.set(el, html); } };
''', 1)
d.rep(r'''      dlg.removeEventListener('cancel', onCancelEvt);
''', r'''      dlg.removeEventListener('cancel', onCancelEvt);
      dlg.removeEventListener('close', onCancelEvt);
''', 1)
d.rep(r'''    dlg.addEventListener('cancel', onCancelEvt);
''', r'''    dlg.addEventListener('cancel', onCancelEvt);
    dlg.addEventListener('close', onCancelEvt); // al tocar fuera
''', 1)
d.rep(r'''let acts = store.get('acts', null);
let scenes = store.get('scenes', [
  { id: 's1', emoji: '🌅', name: 'Buenos días', url: '', body: '' },
  { id: 's2', emoji: '🌙', name: 'Modo descanso', url: '', body: '' },
  { id: 's3', emoji: '📚', name: 'Modo estudio', url: '', body: '' }
]);
let templates = store.get('templates', [
''', r'''const ESCENAS = [
  { id: 's1', emoji: '🌅', name: 'Buenos días', url: '', body: '' },
  { id: 's2', emoji: '🌙', name: 'Modo descanso', url: '', body: '' },
  { id: 's3', emoji: '📚', name: 'Modo estudio', url: '', body: '' }
];
const RUTINAS = [
''', 1)
d.rep(r''']);
let marks = store.get('marks', {});
let fired = store.get('fired', {});
let soundOn = store.get('soundOn', true);
''', r'''];
let acts, scenes, templates, marks, fired, soundOn, ajustes, guardias, enfoque;
let esNuevo = false; // nunca se ha usado Ritmo en este teléfono: no se escribe nada hasta que el médico haga algo

// Lo que depende del rol o ya terminó se guarda como «x-daily», «x-weekly»…: las apps que todavía tengan en su caché el núcleo
// viejo no conocen esas reglas y así no lo enseñan, en vez de avisar todos los días. Aquí se trabaja sin la marca.
const leerActs = lista => (Array.isArray(lista) ? lista : []).filter(a => a && typeof a === 'object').map(a => ({ ...a, repeat: String(a.repeat || 'none').replace(/^x-/, ''), cat: a.cat || M.catDe(a) }));
const paraGuardar = lista => lista.map(a => (a.repeat !== 'none' && ((a.solo || []).length || a.hasta) ? { ...a, repeat: `x-${a.repeat}` } : a));

function leerEstado() {
  soltarDeshacer();
  const guardadas = store.get('acts', null);
  esNuevo = guardadas === null;
  acts = leerActs(guardadas);
  scenes = store.get('scenes', ESCENAS);
  templates = store.get('templates', RUTINAS);
  marks = store.get('marks', {});
  fired = Object.fromEntries(Object.entries(store.get('fired', {})).filter(([k]) => k.includes(todayYmd())));
  soundOn = store.get('soundOn', true);
  ajustes = { despertar: '06:00', dormir: '22:30', modoEnfoque: 'continuo', sinRol: false, ...store.get('ajustes', {}) };
  guardias = { v: 1, guardias: [], vacaciones: [], cambios: [], ...store.get('guardias', {}) };
  enfoque = store.get('enfoque', {});
}
leerEstado();
''', 1)
d.rep(r'''
// Estado FocusOverlay
let focusActId = null;
''', r'''let hechasAbiertas = false;

// Estado FocusOverlay
let focusActId = null;
let focusDay = null;
''', 1)
d.rep(r'''
function save() {
  store.set('acts', acts);
''', r'''let focusFases = [];
let focusFase = 0;
let focusContado = 0; // segundos de enfoque ya sumados a Avances

function save() {
  esNuevo = false;
  soltarDeshacer(); // hubo otro cambio: «Deshacer» ya no puede regresar solo lo suyo
  store.set('acts', paraGuardar(acts));
''', 1)
d.rep(r'''
// Migración suave y datos iniciales
if (acts === null) {
  const t = todayYmd();
  acts = [
    { id: uid(), date: t, emoji: '💧', title: 'Tomar 2L de agua', start: '', dur: 15, color: '#4FB3BF', repeat: 'daily', anytime: true, steps: ['Vaso al despertar', 'Botella llena en la tarde'], scene: '' },
    { id: uid(), date: t, emoji: '☀️', title: 'Rutina de mañana', start: '06:30', dur: 30, color: '#F2A93B', repeat: 'daily', anytime: false, steps: ['Agua', 'Ducha', 'Desayunar'], scene: 's1' },
    { id: uid(), date: t, emoji: '🏥', title: 'Pase de visita', start: '07:30', dur: 120, color: '#4FB3BF', repeat: 'weekdays', anytime: false, steps: [], scene: '' },
    { id: uid(), date: t, emoji: '💪', title: 'Gym', start: '18:30', dur: 60, color: '#3FBFA0', repeat: 'none', anytime: false, steps: [], scene: '' },
    { id: uid(), date: t, emoji: '📚', title: 'Estudiar', start: '20:00', dur: 60, color: '#7C6FF0', repeat: 'weekdays', anytime: false, steps: ['Repasar tema', 'Preguntas'], scene: 's3' },
    { id: uid(), date: t, emoji: '🌙', title: 'Desconectar', start: '22:00', dur: 30, color: '#8A94A6', repeat: 'daily', anytime: false, steps: ['Teléfono a cargar lejos', 'Leer 10 min'], scene: 's2' }
  ];
  save();
}

fired = Object.fromEntries(Object.entries(fired).filter(([k]) => k.includes(todayYmd())));
''', r'''const guardarAjustes = () => { soltarDeshacer(); store.set('ajustes', ajustes); };
const guardarGuardias = () => store.set('guardias', guardias);

// Las hojas se cierran antes de hacer el cambio: el aviso con «Deshacer» sale sobre la pantalla, no dentro de una hoja que se va.
const alEnviar = (form, dlg, fn) => $(form).addEventListener('submit', e => { e.preventDefault(); $(dlg).close(); fn(); });

// ---------- Deshacer ----------
// Hace el cambio, lo guarda, repinta y deja 7 segundos para arrepentirse. El rol que comparten las apps solo se regresa si este
// cambio lo tocó.
function conDeshacer(msg, fn) {
  const antes = JSON.stringify({ acts, marks, templates, guardias, ajustes, scenes, enfoque }), rol = localStorage.getItem('ra_v1_rol');
  fn();
  save();
  const tocoRol = localStorage.getItem('ra_v1_rol') !== rol;
  renderActiveView();
  toast(msg, () => {
    ({ acts, marks, templates, guardias, ajustes, scenes, enfoque } = JSON.parse(antes));
    save(); guardarGuardias(); guardarAjustes(); store.set('enfoque', enfoque);
    if (tocoRol) { if (rol === null) localStorage.removeItem('ra_v1_rol'); else localStorage.setItem('ra_v1_rol', rol); }
    renderActiveView();
    toast('Quedó como estaba');
  });
}
''', 1)
d.rep(r'''// ---------- Lógica de ocurrencias ----------
function occursOn(a, ymd) {
''', r'''// ---------- Lógica de ocurrencias (la regla vive en core/ra-ritmo-1.0.js, para que todas las apps vean lo mismo) ----------
function occursOn(a, ymd) {
  if (RAR) return RAR.occursOn(a, ymd);
''', 1)
d.rep(r'''function dayActs(ymd) {
''', r'''function dayActs(ymd) {
  if (RAR) return RAR.actsDelDia(acts, ymd);
''', 1)
d.rep(r'''// ---------- Header & WeekStrip ----------
function renderHeader(doneCount, totalCount) {
  const isDay = activeView === 'viewDay';
  const eyebrow = $('#headerEyebrow');
  const title = $('#headerTitle');
  const subtitle = $('#headerSubtitle');

  if (isDay) {
    eyebrow.textContent = `${weekdayName(currentDay)} · ${fullDate(currentDay)}`;
    title.textContent = dayTitle(currentDay);
    subtitle.classList.add('hidden');
  } else if (activeView === 'viewRutinas') {
    eyebrow.textContent = 'Ritmo';
    title.textContent = 'Rutinas';
    subtitle.textContent = 'Aplica un bloque completo de actividades a un día o guarda el día actual como plantilla.';
    subtitle.classList.remove('hidden');
  } else if (activeView === 'viewHistorial') {
    eyebrow.textContent = 'Ritmo';
    title.textContent = 'Historial';
    subtitle.textContent = 'Cómo van tus últimas 4 semanas de ritmo.';
    subtitle.classList.remove('hidden');
  } else {
    eyebrow.textContent = 'Ritmo';
    title.textContent = 'Casa';
    subtitle.textContent = 'Escenas con un toque o enlazadas a tus actividades mediante webhook (Home Assistant, IFTTT...).';
    subtitle.classList.remove('hidden');
  }

  $('#todayBtn').classList.toggle('hidden', !isDay || isToday(currentDay));
  $('#progressWrap').classList.toggle('hidden', !isDay);
  $('#weekBar').classList.toggle('hidden', !isDay);
  $('#fab').classList.toggle('hidden', activeView === 'viewRutinas' || activeView === 'viewHistorial');
  $('#fab').setAttribute('aria-label', activeView === 'viewCasa' ? 'Agregar escena' : 'Agregar actividad');
''', r'''function getGuardiaStatus(ds) {
  return RAR ? RAR.guardiaState(ds) : { status: 'libre', rol: null, nextDate: '', daysUntil: null, vacaciones: null, guardias: [] };
}
const rolModelo = () => (RAR ? RAR.rolModelo() : { guardias: [], vacaciones: [], cambios: [], fuente: '', hayRa: false, hayTyo: false });
const guardiasDe = ds => (RAR ? RAR.guardiasDe(ds) : []);
const tipoDia = ds => (RAR ? RAR.tipoDia(ds) : 'libre');
const tramosDe = ds => { const t = g => ({ ent: minutesFromTime(g.ent), dur: RAR.durGuardia(g) }); return RAR ? M.tramosGuardia(guardiasDe(ds).map(t), guardiasDe(addDays(ds, -1)).map(t)) : []; };
// La guardia en curso, si la hay: { g, resta (min), sale: 'hoy' | 'mañana', avance 0–1 }
function guardiaEnCurso() {
  if (!RAR) return null;
  const nm = minutesNow(), hoy = todayYmd();
  const de = (ds, corre) => guardiasDe(ds).map(g => { const ini = minutesFromTime(g.ent) - corre, dur = RAR.durGuardia(g), fin = ini + dur; return { g, resta: fin - nm, sale: fin > 1440 ? 'mañana' : 'hoy', avance: (nm - ini) / dur, corre: nm >= ini && nm < fin }; }).find(x => x.corre);
  return de(hoy, 0) || de(addDays(hoy, -1), 1440) || null;
}

// ---------- Header & WeekStrip ----------
const TITULOS = {
  viewSemana: ['Semana', 'Cómo se reparten tus horas. Toca un día para abrirlo.'],
  viewGuardias: ['Guardias', 'Tu rol, tus vacaciones y los cambios de un día.'],
  viewRutinas: ['Rutinas', 'Un día completo con un toque, o solo, según tu rol.'],
  viewHistorial: ['Avances', 'Cómo van tus últimas semanas.']
};
function renderHeader(doneCount, totalCount) {
  const isDay = activeView === 'viewDay';
  const subtitle = $('#headerSubtitle');

  if (isDay) {
    const cerca = Math.abs(diasEntre(todayYmd(), currentDay)) <= 1;
    $('#headerEyebrow').textContent = cerca ? `${weekdayName(currentDay)} · ${longDate(currentDay)}` : fullDate(currentDay);
    $('#headerTitle').textContent = dayTitle(currentDay);
  } else {
    $('#headerEyebrow').textContent = 'Ritmo';
    [$('#headerTitle').textContent, subtitle.textContent] = TITULOS[activeView];
  }
  subtitle.classList.toggle('hidden', isDay);
  $('#todayBtn').classList.toggle('hidden', !isDay || isToday(currentDay));
  $('#progressWrap').classList.toggle('hidden', !isDay);
  $('#weekBar').classList.toggle('hidden', !isDay);
  $('#fab').classList.toggle('hidden', !['viewDay', 'viewSemana'].includes(activeView));
''', 1)
d.rep(r'''function getGuardiaStatus(ds) {
  return RAR ? RAR.guardiaState(ds) : { status: 'libre', rol: null, nextDate: '', daysUntil: null };
}

function renderGuardiaBanner() {
  const el = $('#guardiaBanner');
  if (!el) return;
  const gs = getGuardiaStatus(currentDay);
  if (!gs.rol) { el.classList.add('hidden'); return; }
  el.classList.remove('hidden', 'is-guardia', 'is-posguardia');
  if (gs.status === 'guardia') {
    el.classList.add('is-guardia');
    el.innerHTML = `<div class="guardia-banner-copy"><b>🏥 Hoy guardia · ${esc(gs.rol.nombre)} (${esc(gs.rol.horario)})</b><small>Rol compartido cada ${gs.rol.cada} días · aplica tu plantilla rápida si aún no cargas bloques.</small></div><button type="button" class="btn-soft sm" data-apply-guardia="tpl-guardia">Aplicar rutina</button>`;
  } else if (gs.status === 'posguardia') {
    el.classList.add('is-posguardia');
    el.innerHTML = `<div class="guardia-banner-copy"><b>😴 Día de posguardia · recuperación</b><small>Próxima guardia: ${esc(longDate(gs.nextDate))} (en ${gs.daysUntil} d).</small></div><button type="button" class="btn-soft sm" data-apply-guardia="tpl-posguardia">Rutina posguardia</button>`;
  } else {
    el.innerHTML = `<div class="guardia-banner-copy"><b>Rol: ${esc(gs.rol.nombre)}</b><small>Próxima guardia el ${esc(longDate(gs.nextDate))} (${gs.daysUntil === 1 ? 'mañana' : 'en ' + gs.daysUntil + ' d'}).</small></div><button type="button" class="btn-soft sm" id="quickSyncRolBtn">Sincronizar 30 d</button>`;
  }
''', r'''function renderGuardiaBanner() {
  const el = $('#guardiaBanner'), hoy = isToday(currentDay), gs = getGuardiaStatus(currentDay);
  el.className = 'guardia-banner';
  const pinta = (titulo, sub, botones) => pintar(el, `<div class="guardia-banner-copy"><b>${titulo}</b><small>${sub}</small></div>${botones ? `<div class="guardia-banner-btns">${botones}</div>` : ''}`);
  const irRol = '<button type="button" class="btn-soft sm" data-ver-rol>Ver rol</button>';
  if (gs.vacaciones && gs.status !== 'guardia') {
    el.classList.add('is-vacaciones');
    pinta('🌴 Vacaciones', `Hasta el ${esc(fullDate(gs.vacaciones.hasta))}${gs.vacaciones.nota ? ` · ${esc(gs.vacaciones.nota)}` : ''}.`, irRol);
    return;
  }
  if (!gs.rol) {
    if (ajustes.sinRol || !hoy || !RAR || esNuevo) { el.classList.add('hidden'); return; }
    pinta('¿Haces guardias?', 'Pon tu rol: tu día, tu semana y tus rutinas se acomodan solos.', '<button type="button" class="btn-primary sm" data-poner-rol>Poner mi rol</button><button type="button" class="btn-soft sm" data-sin-rol>No hago</button>');
    return;
  }
  // Rutina de guardia o posguardia: se ofrece si no se pone sola y no está ya en el día
  const tpl = templates.find(t => t.id === `tpl-${gs.status}`);
  const rutina = tpl && !tpl.auto && currentDay >= todayYmd() && !yaAplicada(tpl, currentDay) ? `<button type="button" class="btn-soft sm" data-apply-guardia="${esc(tpl.id)}">Aplicar rutina</button>` : '';
  const curso = hoy ? guardiaEnCurso() : null;
  const prox = gs.nextDate && gs.daysUntil > 0 ? `Próxima guardia: ${esc(RAR.fechaCorta(gs.nextDate))}${hoy ? ` (${cuando(gs.nextDate)})` : ''}.` : '';
  if (curso) {
    el.classList.add('is-guardia');
    pinta('🏥 Estás de guardia', `${esc(curso.g.nombre)} · sales ${curso.sale} a las ${curso.g.sal}, en ${formatDuration(curso.resta)}.`, rutina || irRol);
  } else if (gs.status === 'guardia') {
    const g = gs.guardias[0];
    el.classList.add('is-guardia');
    pinta(hoy ? '🏥 Hoy te toca guardia' : '🏥 Día de guardia', `${esc(g.nombre)} · ${g.ent} a ${g.sal}.`, rutina || irRol);
  } else if (gs.status === 'posguardia') {
    el.classList.add('is-posguardia');
    pinta('😴 Posguardia', prox || 'Día de recuperación.', rutina || irRol);
  } else if (prox) {
    pinta('Sin guardia', prox, irRol);
  } else el.classList.add('hidden');
}

function etiquetaDia(ds, n) {
  const v = RAR && RAR.vacacionDe(ds), t = tipoDia(ds);
  return `${weekdayName(ds)} ${fullDate(ds)}${isToday(ds) ? ', hoy' : ''}${t !== 'libre' ? `, ${t}` : ''}${v ? ', vacaciones' : ''}${n ? `, ${plural(n, 'actividad', 'actividades')}` : ''}`;
''', 1)
d.rep(r'''    const gs = getGuardiaStatus(ds);
    const rolTag = gs.status === 'guardia' ? '<span class="wd-rol g">G</span>' : gs.status === 'posguardia' ? '<span class="wd-rol p">P</span>' : '';
    const dots = items.slice(0, 3).map(a => `<i style="background:${a.color || DEFAULT_COLOR}"></i>`).join('');
    html += `<button type="button" class="wday ${active ? 'active' : ''} ${today ? 'today' : ''}" data-day="${ds}" aria-current="${active ? 'date' : 'false'}">
''', r'''    const tipo = tipoDia(ds);
    const rolTag = tipo === 'guardia' ? '<span class="wd-rol g">G</span>' : tipo === 'posguardia' ? '<span class="wd-rol p">P</span>' : RAR && RAR.vacacionDe(ds) ? '<span class="wd-rol v">V</span>' : '';
    const dots = items.slice(0, 3).map(a => `<i style="background:${esc(a.color || DEFAULT_COLOR)}"></i>`).join('');
    html += `<button type="button" class="wday ${active ? 'active' : ''} ${today ? 'today' : ''}" data-day="${ds}" aria-label="${esc(etiquetaDia(ds, items.length))}"${active ? ' aria-current="date"' : ''}>
''', 1)
d.rep(r'''  $('#weekStrip').innerHTML = html;
}

// ---------- TAB 1: MI DÍA (exact Base44 grouping) ----------
''', r'''  pintar($('#weekStrip'), html);
}

// ---------- TAB 1: HOY ----------
''', 1)
d.rep(r'''  el.innerHTML = `
''', r'''  pintar(el, `
''', 1)
d.rep(r'''        <span class="now-time">${currentAct.start} – ${clockFromMinutes(end)}</span>
      </div>
      <div class="now-main">
        <button type="button" class="now-left" data-edit="${currentAct.id}">
''', r'''        <span class="now-time">${esc(currentAct.start)} – ${clockFromMinutes(end)}</span>
      </div>
      <div class="now-main">
        <button type="button" class="now-left" data-edit="${esc(currentAct.id)}">
''', 1)
d.rep(r'''            ${formatDuration(dur)}${steps.length ? ` · ${steps.length} pasos` : ''}${running ? ` · quedan ${formatDuration(end - nm)}` : ` · en ${formatDuration(start - nm)}`}
          </div>
        </button>
        <div class="now-btns">
          <button type="button" class="now-check-btn" data-toggle="${currentAct.id}" aria-label="Marcar como hecha">${ICONS.check}</button>
          <button type="button" class="now-play-btn" data-focus="${currentAct.id}" aria-label="Enfocar ${esc(currentAct.title)}">${ICONS.play}</button>
''', r'''            ${formatDuration(dur)}${steps.length ? ` · ${plural(steps.length, 'paso', 'pasos')}` : ''}${running ? ` · quedan ${formatDuration(end - nm)}` : ` · en ${formatDuration(start - nm)}`}
          </div>
        </button>
        <div class="now-btns">
          <button type="button" class="now-check-btn" data-toggle="${esc(currentAct.id)}" aria-label="Marcar como hecha">${ICONS.check}</button>
          <button type="button" class="now-play-btn" data-focus="${esc(currentAct.id)}" aria-label="Enfocar ${esc(currentAct.title)}">${ICONS.play}</button>
''', 1)
d.rep(r'''  `;
}

function activityRowHTML(a) {
''', r'''  `);
}

function activityRowHTML(a, opts) {
  opts = opts || {};
''', 1)
d.rep(r'''  const doneSteps = steps.filter((_, i) => marks[markKey(a, currentDay, i)]).length;
  const sc = scenes.find(x => x.id === a.scene);
''', r'''  const doneSteps = steps.filter((_, i) => marks[markKey(a, currentDay, i)]).length;
  const sc = scenes.find(x => x.id === a.scene && x.atajo);
  const punto = '<span class="meta-dot"></span>';
''', 1)
d.rep(r'''          <input type="checkbox" data-step="${a.id}|${i}" ${marks[markKey(a, currentDay, i)] ? 'checked' : ''}>
''', r'''          <input type="checkbox" data-step="${esc(a.id)}|${i}" ${marks[markKey(a, currentDay, i)] ? 'checked' : ''}>
''', 1)
d.rep(r'''  return `<div class="surface tap act-card ${done ? 'done' : ''}" style="--c:${color}">
    <div class="act-main">
      <button type="button" class="act-open" data-edit="${a.id}">
''', r'''  return `<div class="surface tap act-card ${done ? 'done' : ''}" style="--c:${esc(color)}">
    <div class="act-main">
      <button type="button" class="act-open" data-edit="${esc(a.id)}">
''', 1)
d.rep(r'''            <span class="act-meta-item">${ICONS.clock}${isAny ? 'Sin hora' : a.start}</span>
            <span class="meta-dot"></span>
            <span class="act-meta-item">${formatDuration(a.dur)}</span>
            ${steps.length ? `<span class="meta-dot"></span><span class="act-meta-item">${doneSteps}/${steps.length} pasos</span>` : ''}
            ${Number(a.remindMin) > 0 ? `<span class="meta-dot"></span><span class="act-rem-pill">🔔 -${Number(a.remindMin)}m</span>` : ''}
            ${sc ? `<span class="meta-dot"></span><span class="act-meta-item">${esc(sc.emoji)} ${esc(sc.name)}</span>` : ''}
          </span>
          ${a.sourceHref ? `<a class="act-app-link" href="${esc(a.sourceHref)}" data-app-href="${esc(a.sourceHref)}">Abrir en ${esc(a.sourceLabel || a.sourceApp || 'App')} →</a>` : ''}
        </span>
      </button>
      <div class="act-right">
        ${!done ? `<button type="button" class="act-focus-btn" data-focus="${a.id}" aria-label="Modo enfoque" title="Modo enfoque">${ICONS.play}</button>` : ''}
        <button type="button" class="act-check" data-toggle="${a.id}" aria-label="${done ? 'Marcar como pendiente' : 'Marcar como hecha'}" aria-pressed="${done}">${ICONS.check}</button>
''', r'''            <span class="act-meta-item">${ICONS.clock}${isAny ? 'Sin hora' : esc(a.start)}${a.movida ? ' (movida hoy)' : ''}</span>
            ${punto}<span class="act-meta-item">${formatDuration(a.dur)}</span>
            ${steps.length ? `${punto}<span class="act-meta-item">${doneSteps}/${steps.length} pasos</span>` : ''}
            ${Number(a.remindMin) > 0 && !done && !isAny ? `${punto}<span class="act-rem-pill">🔔 -${Number(a.remindMin)}m</span>` : ''}
            ${sc ? `${punto}<span class="act-meta-item">${esc(sc.emoji)} ${esc(sc.name)}</span>` : ''}
          </span>
          ${opts.empalme ? `<span class="act-empalme">Se empalma con ${esc(opts.empalme)}</span>` : ''}
          ${enlaceSeguro(a.sourceHref) ? `<a class="act-app-link" href="${esc(a.sourceHref)}" data-app-href="${esc(a.sourceHref)}">Abrir en ${esc(a.sourceLabel || a.sourceApp || 'App')} →</a>` : ''}
        </span>
      </button>
      <div class="act-right">
        ${opts.tarde ? `<button type="button" class="chip-btn act-mover" data-mover="${esc(a.id)}" aria-label="Mover ${esc(a.title)}">Mover</button>` :
          !done ? `<button type="button" class="act-focus-btn" data-focus="${esc(a.id)}" aria-label="Enfocar ${esc(a.title)}" title="Modo enfoque">${ICONS.play}</button>` : ''}
        <button type="button" class="act-check" data-toggle="${esc(a.id)}" aria-label="${done ? 'Marcar como pendiente' : 'Marcar como hecha'}: ${esc(a.title)}" aria-pressed="${done}">${ICONS.check}</button>
''', 1)
d.rep(r'''function sectionHTML(title, items) {
  if (!items.length) return '';
  return `<section class="day-section">
    <div class="section-head">
      <h2 class="eyebrow">${title}</h2>
      <span class="section-count">${items.length}</span>
    </div>
    <div class="rows-stack">${items.map(activityRowHTML).join('')}</div>
  </section>`;
}

function renderDay() {
  const rows = dayActs(currentDay);
  const doneRows = rows.filter(a => !!marks[markKey(a, currentDay)]);
  const pendingRows = rows.filter(a => !marks[markKey(a, currentDay)]);
  const timedPending = pendingRows
    .filter(a => !a.anytime && a.start)
    .sort((x, y) => (minutesFromTime(x.start) || 0) - (minutesFromTime(y.start) || 0));

  const nm = minutesNow();
  const running = isToday(currentDay)
    ? timedPending.find(a => {
        const s = minutesFromTime(a.start) || 0;
        return nm >= s && nm < s + (Number(a.dur) || 30);
      })
    : null;
  const nextTimed = isToday(currentDay)
    ? timedPending.find(a => (minutesFromTime(a.start) || 0) > nm)
    : null;
  const head = isToday(currentDay) ? (running || nextTimed || timedPending[0] || null) : null;

  const upcoming = timedPending.filter(a => a !== head);
  const anytime = pendingRows.filter(a => !!a.anytime || !a.start);

  renderHeader(doneRows.length, rows.length);
  renderWeekStrip();
  renderGuardiaBanner();
  renderNowCard(head, nm);

  $('#dayEmpty').classList.toggle('hidden', rows.length > 0);
  $('#daySections').innerHTML = [
    sectionHTML('Programadas', upcoming),
    sectionHTML('En cualquier momento', anytime),
    sectionHTML('Completadas', doneRows)
  ].join('');
}

// ---------- TAB 2: RUTINAS ----------
function renderRutinas() {
  renderHeader(0, 0);
  $('#rutinaTargetTitle').textContent = dayTitle(routineTargetDay);
  $('#rutinaTargetDate').textContent = `${weekdayName(routineTargetDay)} · ${fullDate(routineTargetDay)}`;
''', r'''function sectionHTML(title, filas, n, extra) {
  if (!filas.length) return '';
  return `<section class="day-section">
    <div class="section-head">
      <h2 class="eyebrow">${title}</h2>
      ${extra || `<span class="section-count">${n}</span>`}
    </div>
    <div class="rows-stack">${filas.join('')}</div>
  </section>`;
}
const huecoHTML = ([ini, fin]) => `<button type="button" class="hueco" data-hueco="${clockFromMinutes(ini)}" data-min="${fin - ini}" aria-label="Agregar algo en tu rato libre de ${clockFromMinutes(ini)} a ${clockFromMinutes(fin)}"><span>Libre ${formatDuration(fin - ini)}</span><small>${clockFromMinutes(ini)} a ${clockFromMinutes(fin)}</small>${ICONS.plus}</button>`;

// Ocupado del día en minutos, sin lo ya hecho ni la guardia de fondo.
const ocupadoDe = (rows, hecha) => rows.filter(a => !M.esRol(a) && !hecha(a)).map(M.intervalo).filter(Boolean);
const limitesDia = () => { const d = minutesFromTime(ajustes.despertar) ?? 360, f = minutesFromTime(ajustes.dormir) ?? 1350; return [d, f > d ? f : f + 1440]; };

function renderDay() {
  const rows = dayActs(currentDay), hoy = isToday(currentDay), nm = minutesNow();
  const hecha = a => !!marks[markKey(a, currentDay)];
  const g = M.clasificar(rows, { hecha, ahora: nm, esHoy: hoy });
  const emp = M.empalmes(rows.filter(a => !hecha(a)));
  const cabeza = g.ahora || g.siguiente;
  const [desde, hasta] = limitesDia();

  renderHeader(g.hechas.length, rows.length);
  renderWeekStrip();
  renderGuardiaBanner();
  renderNowCard(cabeza, nm);

  // Lo que sigue, con los ratos libres de 45 min o más entre una cosa y otra (en guardia no hay ratos libres que ofrecer)
  const conHuecos = currentDay >= todayYmd() && tipoDia(currentDay) !== 'guardia' && rows.length > 0;
  const ocupado = ocupadoDe(rows, hecha), ini = hoy ? Math.max(desde, Math.ceil(nm / 15) * 15) : desde;
  const libres = conHuecos ? M.huecos(ocupado, ini, hasta, 45).filter(([a]) => a < 1440 && (!hoy || !g.siguiente || a > minutesFromTime(g.siguiente.start))) : [];
  const linea = g.siguientes.map(a => ({ t: minutesFromTime(a.start), html: activityRowHTML(a, { empalme: emp[a.id] }) }))
    .concat(libres.map(h => ({ t: h[0], html: huecoHTML(h) }))).sort((a, b) => a.t - b.t).map(x => x.html);
  const total = M.unirIntervalos(rows.filter(a => !M.esRol(a)).map(M.intervalo).filter(Boolean)).reduce((s, [a, b]) => s + b - a, 0) + rows.filter(a => !M.intervalo(a)).reduce((s, a) => s + (Number(a.dur) || 0), 0);
  const libre = conHuecos ? M.huecos(ocupado, ini, hasta, 15).reduce((s, [a, b]) => s + b - a, 0) : 0;

  $('#dayEmpty').classList.toggle('hidden', rows.length > 0);
  $('#emptyBienvBtn').classList.toggle('hidden', !esNuevo);
  $('#emptyDemoBtn').classList.toggle('hidden', !esNuevo);
  $('#emptyTplBtn').classList.toggle('hidden', esNuevo);
  $('#emptyAddBtn').className = `${esNuevo ? 'btn-soft' : 'btn-primary'} sm`;
  $('#emptyTitle').textContent = esNuevo ? 'Bienvenido a Ritmo' : 'Tu día está en blanco';
  $('#emptyText').innerHTML = esNuevo ? 'Arma tu semana en un minuto: rol de guardias, hospital, estudio y descanso.' : 'Toca <b>+</b> y escribe o dicta: «Estudiar sepsis 8 pm 45 min».';

  pintar($('#daySections'), [
    sectionHTML('Quedó pendiente', g.vencidas.map(a => activityRowHTML(a, { tarde: !M.esRol(a) })), g.vencidas.length, `<span class="section-btns">${g.vencidas.length > 1 ? '<button type="button" class="btn-soft sm" data-ya-lo-hice>Ya lo hice</button>' : ''}<button type="button" class="btn-soft sm" data-acomodar>Acomodar</button></span>`),
    sectionHTML(hoy ? 'Lo que sigue' : currentDay < todayYmd() ? 'Sin marcar' : 'Programadas', linea, g.siguientes.length, currentDay < todayYmd() && g.siguientes.length > 1 ? '<span class="section-btns"><button type="button" class="btn-soft sm" data-ya-lo-hice>Ya lo hice</button></span>' : ''),
    sectionHTML('En cualquier momento', g.sinHora.map(a => activityRowHTML(a)), g.sinHora.length),
    g.hechas.length ? `<details class="day-section hechas" ${hechasAbiertas ? 'open' : ''}><summary class="section-head"><span class="eyebrow">Hechas</span><span class="section-count">${g.hechas.length}</span></summary><div class="rows-stack">${g.hechas.map(a => activityRowHTML(a)).join('')}</div></details>` : '',
    rows.length ? `<p class="day-pie">Planeado ${formatDuration(total)}${libre ? ` · Libre ${formatDuration(libre)}${hoy ? ` hasta las ${clockFromMinutes(hasta)}` : ''}` : ''}</p>` : ''
  ].join(''));
}

// ---------- TAB 4: RUTINAS ----------
const TEXTO_AUTO = { guardia: 'Sola en tus guardias', posguardia: 'Sola en posguardia', libre: 'Sola en días sin guardia' };
function renderRutinas() {
  renderHeader(0, 0);
  $('#rutinaTargetTitle').textContent = dayTitle(routineTargetDay);
  $('#rutinaTargetDate').textContent = mayus(`${weekdayName(routineTargetDay)} · ${fullDate(routineTargetDay)}`);
''', 1)
d.rep(r'''      <p>Arma un día en <b>Mi día</b> y guárdalo aquí para reutilizarlo cuando quieras.</p>
''', r'''      <p>Crea una, o arma un día en <b>Hoy</b> y guárdalo aquí para reutilizarlo.</p>
''', 1)
d.rep(r'''    const mins = (r.items || []).reduce((s, it) => s + (Number(it.dur) || 0), 0);
''', r'''    const items = r.items || [], mins = items.reduce((s, it) => s + (Number(it.dur) || 0), 0);
''', 1)
d.rep(r'''          <div class="routine-meta">${r.items.length} actividades · ${formatDuration(mins)}</div>
        </div>
        <div class="routine-btns">
          <button type="button" class="apply-pill" data-apply-routine="${r.id}">${ICONS.play}Aplicar</button>
          <button type="button" class="trash-btn" data-del-routine="${r.id}" aria-label="Borrar ${esc(r.name)}">${ICONS.trash}</button>
        </div>
      </div>
      <div class="routine-chips">
        ${r.items.slice(0, 5).map(it => `<span class="r-chip"><i style="background:${it.color || DEFAULT_COLOR}"></i>${esc(it.emoji)} ${esc(it.title)}</span>`).join('')}
        ${r.items.length > 5 ? `<span class="r-chip">+${r.items.length - 5} más</span>` : ''}
''', r'''          <div class="routine-meta">${plural(items.length, 'actividad', 'actividades')} · ${formatDuration(mins)}</div>
        </div>
      </div>
      <div class="routine-chips">
        ${items.slice(0, 5).map(it => `<span class="r-chip"><i style="background:${esc(it.color || DEFAULT_COLOR)}"></i>${esc(it.emoji)} ${esc(it.title)}</span>`).join('')}
        ${items.length > 5 ? `<span class="r-chip">+${items.length - 5} más</span>` : ''}
      </div>
      <div class="routine-btns">
        ${r.auto ? `<span class="routine-auto">${ICONS.repeat}${TEXTO_AUTO[r.auto] || ''}</span>` : ''}
        <button type="button" class="btn-soft sm" data-edit-routine="${esc(r.id)}" aria-label="Editar ${esc(r.name)}">Editar</button>
        ${r.auto ? '' : `<button type="button" class="apply-pill" data-apply-routine="${esc(r.id)}" aria-label="Aplicar ${esc(r.name)} a ${esc(dayTitle(routineTargetDay).toLowerCase())}">${ICONS.play}Aplicar a ${esc(dayTitle(routineTargetDay).toLowerCase())}</button>`}
''', 1)
d.rep(r'''// ---------- TAB 3: HISTORIAL (28 días exact Base44) ----------
function renderHistorial() {
  renderHeader(0, 0);
  const today = todayYmd();
  const WINDOW_DAYS = 28;
  const byDay = new Map();

  let total = 0, done = 0;
  for (let i = 0; i < WINDOW_DAYS; i++) {
    const ds = addDays(today, -i);
    const list = dayActs(ds);
    const dCount = list.filter(a => !!marks[markKey(a, ds)]).length;
    byDay.set(ds, { total: list.length, done: dCount });
    total += list.length;
    done += dCount;
  }

  let streak = 0;
  for (let i = 0; i < WINDOW_DAYS; i++) {
    const ds = addDays(today, -i);
    const entry = byDay.get(ds);
    const perfect = entry && entry.total > 0 && entry.done === entry.total;
    if (perfect) streak += 1;
    else if (i === 0) continue; // Hoy aún está en curso
    else break;
  }

  const rate = total ? Math.round((done / total) * 100) : 0;

  $('#statsGrid').innerHTML = [
    { label: 'Constancia', value: `${rate}%` },
    { label: 'Completadas', value: `${done}` },
    { label: 'Racha', value: `${streak} d` }
  ].map(s => `<div class="surface stat-card">
    <div class="stat-value">${s.value}</div>
    <div class="stat-label">${s.label}</div>
  </div>`).join('');

  // Últimos 14 días (de más antiguo a hoy)
  const chartData = [];
  let maxDone = 1;
  for (let i = 13; i >= 0; i--) {
    const ds = addDays(today, -i);
    const entry = byDay.get(ds) || { total: 0, done: 0 };
    if (entry.done > maxDone) maxDone = entry.done;
    chartData.push({ date: ds, label: dowLetter(ds), ...entry });
  }

  if (!selectedChartDate || !chartData.some(c => c.date === selectedChartDate)) {
    selectedChartDate = today;
  }

  const paintTooltip = ds => {
    const c = chartData.find(x => x.date === ds);
    if (!c) return;
    const pct = c.total ? Math.round((c.done / c.total) * 100) : 0;
    $('#chartTooltip').textContent = `${weekdayName(c.date)} ${longDate(c.date)} · ${c.done}/${c.total} completadas (${pct}%)`;
  };
  paintTooltip(selectedChartDate);

  $('#historyChart').innerHTML = chartData.map(c => {
    const h = c.done > 0 ? Math.max(12, Math.round((c.done / maxDone) * 100)) : 0;
    const perfect = c.total > 0 && c.done === c.total;
    return `<button type="button" class="bar-col ${c.date === selectedChartDate ? 'selected' : ''} ${c.date === today ? 'is-today' : ''}" data-chart-day="${c.date}" title="${longDate(c.date)}: ${c.done}/${c.total}">
      <span class="bar-track"><span class="bar-fill ${perfect ? 'perfect' : ''}" style="height:${h}%"></span></span>
      <span class="bar-dow">${c.label}</span>
    </button>`;
  }).join('');

  // Últimos 7 días
  const recent = [];
  for (let i = 0; i < 7; i++) {
    const ds = addDays(today, -i);
    recent.push({ date: ds, ...(byDay.get(ds) || { total: 0, done: 0 }) });
  }

  $('#recentList').innerHTML = recent.map(r => {
    const pct = r.total ? Math.round((r.done / r.total) * 100) : 0;
    const perfect = r.total > 0 && r.done === r.total;
    return `<div class="recent-row">
      <span class="recent-date">${longDate(r.date)}</span>
      <span class="recent-track"><span class="recent-fill ${perfect ? 'perfect' : ''}" style="width:${pct}%"></span></span>
      <span class="recent-val">${r.done}/${r.total}</span>
    </div>`;
  }).join('');
}

// ---------- TAB 4: CASA ----------
function renderCasa() {
  renderHeader(0, 0);
  if (!scenes.length) {
    $('#scenesList').innerHTML = `<div class="empty-card">
      <h2>Sin escenas todavía</h2>
      <p>Toca <b>+</b> para crear una escena con webhook de Home Assistant o IFTTT.</p>
    </div>`;
    $('#scenesHint').classList.add('hidden');
  } else {
    $('#scenesList').innerHTML = scenes.map(s => `
      <div class="surface tap scene-card" data-scene-card="${s.id}">
        <button type="button" class="scene-trigger" data-run-scene="${s.id}">
          <span class="scene-icon">${esc(s.emoji || '💡')}</span>
          <span class="scene-info">
            <span class="scene-name">${esc(s.name)}</span>
            <span class="scene-status ${s.url ? 'connected' : ''}"><i></i>${s.url ? 'Webhook conectado' : 'Sin webhook'}</span>
          </span>
        </button>
        <button type="button" class="scene-edit-pill" data-edit-scene="${s.id}">Editar</button>
      </div>`).join('');
    $('#scenesHint').classList.remove('hidden');
  }
  updateNotifUI();
  const metaEl = $('#raBridgeMeta');
  if (metaEl && RAR) {
    const gs = getGuardiaStatus(todayYmd());
    const sm = RAR.getStudyMeta();
    const apps = Object.keys(sm).map(k => sm[k].label + ' (' + sm[k].count + ')');
    metaEl.textContent = (gs.rol ? 'Rol activo: ' + gs.rol.nombre + ' c/' + gs.rol.cada + 'd' : 'Sin rol guardado') +
      (apps.length ? ' · Planes: ' + apps.join(', ') : ' · Sin planes sincronizados aún');
  }
}

function updateNotifUI() {
  const btn = $('#notifBtn');
  const txt = $('#notifStatusText');
  if (!('Notification' in window)) {
    txt.textContent = 'No disponible en este navegador';
    btn.disabled = true;
    btn.textContent = 'No disponible';
  } else if (Notification.permission === 'granted') {
    txt.textContent = 'Activadas mientras la app esté abierta';
    btn.disabled = true;
    btn.textContent = 'Activas';
  } else if (Notification.permission === 'denied') {
    txt.textContent = 'Bloqueadas en ajustes del navegador';
    btn.disabled = true;
    btn.textContent = 'Bloqueadas';
  } else {
    txt.textContent = 'Te avisa cuando comienza un bloque';
    btn.disabled = false;
    btn.textContent = 'Activar';
  }
''', r'''const claveTpl = (tpl, ds) => `tpl:${tpl.id}:${ds}`;
const yaAplicada = (tpl, ds) => acts.some(a => String(a.sourceKey || '').startsWith(`${claveTpl(tpl, ds)}:`));
async function aplicarRutina(tpl, ds) {
  if (!tpl) return;
  if (yaAplicada(tpl, ds) && !await confirmSheet(`«${tpl.name}» ya está en ${dayTitle(ds).toLowerCase()}. ¿La agrego otra vez?`, { title: 'Rutina repetida', confirmLabel: 'Agregar' })) return;
  currentDay = ds;
  switchView('viewDay');
  conDeshacer(`«${tpl.name}» en ${dayTitle(ds).toLowerCase()}`, () => {
    (tpl.items || []).forEach(({ iid, ...it }) => acts.push({ remindMin: 15, ...it, id: uid(), date: ds, repeat: 'none', steps: [...(it.steps || [])], cat: M.catDe(it), sourceKey: `${claveTpl(tpl, ds)}:${uid()}` })); // clave propia: el calendario del teléfono las distingue
  });
}

// Rutinas que se ponen solas: cada actividad se repite solo en ese tipo de día. Al cambiar la rutina se actualizan; al quitarla
// terminan ayer, para no perder lo que ya se hizo.
function sincronizarAutomaticas() {
  const hoy = todayYmd(), vivas = new Set();
  let cambio = false;
  templates.forEach(t => {
    if (!t.auto) return;
    (t.items || []).forEach(it => {
      if (!it.iid) { it.iid = uid(); cambio = true; }
      const k = `rut:${t.id}:${it.iid}`, a = acts.find(x => x.sourceKey === k);
      const datos = { emoji: it.emoji || '✨', title: it.title, start: it.start || '', dur: Number(it.dur) || 30, color: it.color || DEFAULT_COLOR, anytime: !!it.anytime || !it.start, steps: [...(it.steps || [])], scene: it.scene || '', remindMin: it.remindMin ?? 15, cat: M.catDe(it), repeat: 'daily', solo: [t.auto] };
      vivas.add(k);
      if (!a) { acts.push({ id: uid(), date: hoy, ...datos, sourceKey: k }); cambio = true; }
      else if (Object.keys(datos).some(p => JSON.stringify(a[p]) !== JSON.stringify(datos[p]))) { Object.assign(a, datos); cambio = true; }
    });
  });
  acts = acts.filter(a => {
    if (!/^rut:/.test(a.sourceKey || '') || vivas.has(a.sourceKey)) return true;
    cambio = true;
    if (a.date >= hoy) return false;
    a.hasta = addDays(hoy, -1);
    a.sourceKey = 'rutx:' + a.sourceKey.slice(4);
    return true;
  });
  if (cambio) save();
}
// Las guardias como actividad del día (con aviso 1 h antes), 60 días adelante. Se rehace cuando cambia el rol o el día.
function sincronizarGuardiasEnDia() {
  if (!RAR) return;
  const hoy = todayYmd(), esDeRol = a => /^rol:/.test(a.sourceKey || '') && a.date >= hoy, hay = acts.some(esDeRol);
  if (ajustes.guardiasEnDia === undefined) return; // las que se enviaron con v1.4 se quedan como estaban hasta que toque su rol
  if (!ajustes.guardiasEnDia) {
    if (hay) { acts = acts.filter(a => !esDeRol(a)); save(); }
    return;
  }
  const m = rolModelo(), huella = JSON.stringify([hoy, m.guardias, m.vacaciones, m.cambios]);
  if (ajustes.rolSync === huella && (hay || !m.guardias.length)) return;
  save();
  if (!RAR.syncRolToRitmo(60).ok) { acts = acts.filter(a => !esDeRol(a)); save(); }
  acts = leerActs(store.get('acts', acts));
  ajustes.rolSync = huella;
  guardarAjustes();
''', 1)
d.rep(r'''function toast(msg) {
  const el = $('#toast');
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 2300);
}

function celebrate() {
''', r'''// Quita el botón «Deshacer» vigente: ya venció o hubo otro cambio después
function soltarDeshacer() {
  const el = $('#toast'), btn = $('#toastBtn');
  if (!btn.onclick) return;
  btn.onclick = null;
  btn.classList.add('hidden');
  el.classList.remove('con-boton', 'show');
}
function toast(msg, deshacer, ms) {
  const el = $('#toast'), btn = $('#toastBtn');
  // Sobre una hoja abierta, el aviso va dentro de ella: si no, queda detrás del fondo
  const abiertas = document.querySelectorAll('dialog[open]');
  (abiertas[abiertas.length - 1] || document.body).appendChild(el);
  $('#toastTxt').textContent = msg;
  btn.classList.toggle('hidden', !deshacer);
  btn.onclick = deshacer || null;
  el.classList.toggle('con-boton', !!deshacer);
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { el.classList.remove('show'); soltarDeshacer(); }, ms || (deshacer ? 7000 : 2300));
}

function celebrate() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
''', 1)
d.rep(r'''function playChime() {
  if (!soundOn) return;
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
''', r'''// En el iPhone el sonido solo se puede preparar con un toque: se prepara al empezar a enfocar y se usa al terminar.
let audioCtx = null;
function prepararSonido() {
  try {
    audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === 'suspended') audioCtx.resume();
  } catch {}
}
function playChime() {
  if (!soundOn) return;
  prepararSonido();
  const ctx = audioCtx;
  if (!ctx) return;
  try {
''', 1)
d.rep(r'''  if (!('Notification' in window) || Notification.permission !== 'granted') { toast(title); return; }
''', r'''  if (!('Notification' in window) || Notification.permission !== 'granted') { toast(body ? `${title} · ${body}` : title, null, 8000); return; }
''', 1)
d.rep(r'''async function triggerScene(s, cardEl) {
  if (!s.url) { toast(`Configura el webhook de "${s.name}"`); openSceneDialog(s); return; }
  if (cardEl) { cardEl.classList.add('firing'); setTimeout(() => cardEl.classList.remove('firing'), 650); }
  try {
    await fetch(s.url, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain' }, body: s.body || '' });
    if (navigator.vibrate) navigator.vibrate(20);
    toast(`${s.emoji} ${s.name} activada`);
  } catch {
    toast('No se pudo activar la escena');
  }
''', r'''// Escena = un atajo de la app Atajos del iPhone. (Los webhooks de versiones anteriores ya no corren: la página no permite
// conexiones a otros sitios desde el cierre de seguridad de dic 2026. Su dirección guardada no se borra.)
const urlAtajo = nombre => `shortcuts://run-shortcut?name=${encodeURIComponent(nombre)}`;
function triggerScene(s) {
  if (!s.atajo) { openSceneDialog(s); toast('Escribe el nombre de tu atajo'); return; }
  if (!/iPhone|iPad|iPod|Mac OS X/.test(navigator.userAgent)) { toast('Los atajos funcionan en iPhone, iPad y Mac'); return; }
  window.location.href = urlAtajo(s.atajo);
''', 1)
d.rep(r'''}

function openFocus(id) {
  const a = acts.find(x => x.id === id);
  if (!a) return;
  focusActId = a.id;
''', r'''  $('#focusSoundBtn').setAttribute('aria-pressed', soundOn);
}
let candadoPantalla = null;
async function pantallaEncendida(si) {
  try {
    if (si && !candadoPantalla && navigator.wakeLock && !document.hidden) {
      candadoPantalla = await navigator.wakeLock.request('screen');
      candadoPantalla.addEventListener('release', () => { candadoPantalla = null; });
    } else if (!si && candadoPantalla) { const c = candadoPantalla; candadoPantalla = null; await c.release(); }
  } catch { candadoPantalla = null; }
}

function armarFases(segTrabajo) {
  focusFases = M.fases(segTrabajo, ajustes.modoEnfoque);
  focusTotal = M.totalFases(focusFases);
  focusRemaining = focusTotal;
  focusFase = 0;
  focusContado = 0;
  focusEndAt = Date.now() + focusRemaining * 1000;
}
const focusPasado = () => Math.max(0, focusTotal - focusRemaining);

// Suma a Avances los segundos de enfoque de verdad (sin descansos ni pausas) que faltan de contar.
function contarEnfoque() {
  const a = acts.find(x => x.id === focusActId);
  if (!a || !focusFases.length) return;
  const seg = Math.round(M.trabajoHasta(focusFases, focusPasado())), extra = seg - focusContado;
  if (extra < 5) return;
  const dia = todayYmd(), c = M.catDe(a);
  enfoque[dia] = enfoque[dia] || {};
  enfoque[dia][c] = (enfoque[dia][c] || 0) + extra;
  focusContado = seg;
  store.set('enfoque', enfoque);
}

function openFocus(id) {
  const a = dayActs(currentDay).find(x => x.id === id) || acts.find(x => x.id === id);
  if (!a) return;
  prepararSonido();
  focusActId = a.id;
  focusDay = currentDay;
''', 1)
d.rep(r'''  const isLive = !isAny && isToday(currentDay) && nSec >= sSec && nSec < eSec;

  focusTotal = durSec;
  focusRemaining = isLive ? (eSec - nSec) : durSec;
  focusRunning = true;
  focusEndAt = Date.now() + focusRemaining * 1000;
''', r'''  const isLive = !isAny && isToday(currentDay) && nSec >= sSec && nSec < eSec && !M.esRol(a);

  armarFases(isLive ? (eSec - nSec) : durSec);
  focusRunning = true;
''', 1)
d.rep(r'''  const sc = scenes.find(x => x.id === a.scene);
''', r'''  const sc = scenes.find(x => x.id === a.scene && x.atajo);
''', 1)
d.rep(r'''    <label class="step-row" style="--c:${a.color || DEFAULT_COLOR}">
      <input type="checkbox" data-fstep="${a.id}|${i}" ${marks[markKey(a, currentDay, i)] ? 'checked' : ''}>
''', r'''    <label class="step-row" style="--c:${esc(a.color || DEFAULT_COLOR)}">
      <input type="checkbox" data-fstep="${esc(a.id)}|${i}" ${marks[markKey(a, currentDay, i)] ? 'checked' : ''}>
''', 1)
d.rep(r'''  focusTimer = setInterval(tickFocus, 250);
}
''', r'''  focusTimer = setInterval(tickFocus, 250);
  pantallaEncendida(true);
  $('#focusToggle').focus();
}
''', 1)
d.rep(r'''  const ratio = focusTotal > 0 ? Math.max(0, Math.min(1, focusRemaining / focusTotal)) : 0;
  $('#focusRing').style.strokeDashoffset = (C * (1 - ratio)).toFixed(2);
  $('#focusPie').style.setProperty('--pie', `${(ratio * 100).toFixed(2)}%`);
  $('#focusClock').textContent = fmtClockSec(focusRemaining);
  $('#focusState').textContent = focusRemaining <= 0 ? 'Tiempo cumplido' : focusRunning ? 'En curso' : 'En pausa';
  $('#focusToggle').innerHTML = focusRunning ? `${ICONS.pause}<span>Pausar</span>` : `${ICONS.play}<span>Reanudar</span>`;
''', r'''  const f = M.faseEn(focusFases, focusPasado());
  const ciclos = focusFases.filter(x => x.tipo === 'enfoque').length;
  const ratio = f.seg > 0 ? Math.max(0, Math.min(1, f.resta / f.seg)) : 0;
  $('#focusRing').style.strokeDashoffset = (C * (1 - ratio)).toFixed(2);
  $('#focusPie').style.setProperty('--pie', `${(ratio * 100).toFixed(2)}%`);
  $('#focusClock').textContent = fmtClockSec(f.resta);
  $('#focusState').textContent = f.fin ? 'Tiempo cumplido' : (f.tipo === 'descanso' ? 'Descanso' : ciclos > 1 ? `Enfoque ${f.n} de ${ciclos}` : focusRunning ? 'En curso' : 'En pausa') + (ciclos > 1 && !focusRunning ? ' · en pausa' : '');
  $('#focusOverlay').classList.toggle('en-descanso', f.tipo === 'descanso' && !f.fin);
  $('#focusToggle').innerHTML = focusRunning ? `${ICONS.pause}<span>Pausar</span>` : `${ICONS.play}<span>Reanudar</span>`;
  document.querySelectorAll('#focusModos [data-modo]').forEach(b => { const on = b.dataset.modo === ajustes.modoEnfoque; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
''', 1)
d.rep(r'''  if (focusRemaining <= 0) {
    focusRunning = false;
    clearInterval(focusTimer);
    playChime();
    if (navigator.vibrate) navigator.vibrate([100, 60, 100]);
    toast('¡Bloque terminado!');
''', r'''  const f = M.faseEn(focusFases, focusPasado());
  if (f.fin) {
    focusRunning = false;
    clearInterval(focusTimer);
    contarEnfoque();
    updateFocusUI();
    pantallaEncendida(false);
    playChime();
    if (navigator.vibrate) navigator.vibrate([100, 60, 100]);
    toast('¡Bloque terminado!');
  } else if (f.i !== focusFase) {
    focusFase = f.i;
    contarEnfoque();
    playChime();
    if (navigator.vibrate) navigator.vibrate([80, 50, 80]);
    toast(f.tipo === 'descanso' ? `Descansa ${formatDuration(f.seg / 60)}` : 'De vuelta al enfoque');
''', 1)
d.rep(r'''  focusRunning = false;
  focusActId = null;
''', r'''  contarEnfoque();
  focusRunning = false;
  focusActId = null;
  pantallaEncendida(false);
''', 1)
d.rep(r'''  if (focusRemaining <= 0) focusRemaining = focusTotal;
''', r'''  prepararSonido();
  if (focusRemaining <= 0) armarFases(M.trabajoHasta(focusFases, focusTotal));
''', 1)
d.rep(r'''  }
  updateFocusUI();
};
$('#focusAdd5').onclick = () => {
  focusRemaining += 300;
  focusTotal = Math.max(focusTotal, focusRemaining);
  if (focusRunning) focusEndAt = Date.now() + focusRemaining * 1000;
''', r'''    contarEnfoque();
  }
  pantallaEncendida(focusRunning);
  updateFocusUI();
};
$('#focusModos').addEventListener('click', e => {
  const b = e.target.closest('[data-modo]');
  if (!b || b.dataset.modo === ajustes.modoEnfoque) return;
  contarEnfoque();
  const resta = M.trabajoHasta(focusFases, focusTotal) - M.trabajoHasta(focusFases, focusPasado());
  ajustes.modoEnfoque = b.dataset.modo;
  guardarAjustes();
  armarFases(Math.max(60, resta));
  updateFocusUI();
});
$('#focusAdd5').onclick = () => {
  const f = M.faseEn(focusFases, focusPasado());
  if (f.fin) { armarFases(300); }
  else {
    const i = focusFases[f.i].tipo === 'enfoque' ? f.i : f.i + 1; // en el descanso, los 5 min van al siguiente ciclo
    focusFases[i].seg += 300;
    focusRemaining += 300;
    focusTotal += 300;
    if (focusRunning) focusEndAt = Date.now() + focusRemaining * 1000;
  }
''', 1)
d.rep(r'''    marks[markKey(a, currentDay)] = 1;
''', r'''    marks[markKey(a, focusDay)] = 1;
''', 1)
d.rep(r'''  const s = e.target.dataset.fstep;
  if (!s) return;
  const [id, i] = s.split('|');
  const k = `${id}|${currentDay}|${i}`;
  if (e.target.checked) marks[k] = 1; else delete marks[k];
  save();
''', r'''  const s = e.target.dataset.fstep;
  if (!s) return;
  const [id, i] = s.split('|');
  const k = `${id}|${focusDay}|${i}`;
  if (e.target.checked) marks[k] = 1; else delete marks[k];
  save();
''', 1)
d.rep(r'''  if (!isToday(currentDay)) return '09:00';
''', r'''  if (!isToday(currentDay)) {
    const [desde, hasta] = limitesDia(), h = M.huecos(ocupadoDe(dayActs(currentDay), () => false), Math.max(desde, 540), hasta, 30)[0];
    return clockFromMinutes(h ? h[0] : 540);
  }
''', 1)
d.rep(r'''function paintPalette() {
  $('#fColors').innerHTML = PALETTE.map(p =>
    `<button type="button" class="swatch ${p.hex.toLowerCase() === pickedColor.toLowerCase() ? 'on' : ''}" data-color="${p.hex}" style="background:${p.hex}" aria-label="${p.name}" title="${p.name}"></button>`
  ).join('');
''', r'''let pickedCat = 'personal', pickedDias = [], pickedSolo = [];
let defecto = null;           // lo que lleva la hoja si el texto no dice otra cosa (solo al crear)
let captura = null;           // lo que se entendió del texto
const tocados = new Set();    // campos que el médico ya puso a mano: la captura no los pisa

function paintPalette() {
  $('#fColors').innerHTML = PALETTE.map(p =>
    `<button type="button" class="swatch ${p.hex.toLowerCase() === pickedColor.toLowerCase() ? 'on' : ''}" data-color="${p.hex}" style="background:${p.hex}" aria-label="${p.name}" aria-pressed="${p.hex.toLowerCase() === pickedColor.toLowerCase()}" title="${p.name}"></button>`
  ).join('');
}
const marcarChips = (sel, dato, vals) => document.querySelectorAll(`${sel} [data-${dato}]`).forEach(b => { const on = vals.includes(b.dataset[dato]); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
const pintarCats = () => marcarChips('#fCats', 'cat', [pickedCat]);
function ponerCat(id) {
  const c = M.categoria(id);
  pickedCat = id;
  if (!tocados.has('emoji')) $('#fEmoji').value = (captura && captura.emoji) || c.emoji;
  if (!tocados.has('color')) { pickedColor = c.color; paintPalette(); }
  pintarCats();
''', 1)
d.rep(r'''
function syncDurChips() {
  const val = Number($('#fDur').value);
  document.querySelectorAll('#durChips .chip-btn').forEach(b => b.classList.toggle('on', Number(b.dataset.dur) === val));
}

$('#emojiQuick').innerHTML = QUICK_EMOJIS.map(e => `<button type="button" class="eq-btn" data-em="${e}">${e}</button>`).join('');
$('#emojiQuick').addEventListener('click', e => {
  const b = e.target.closest('[data-em]');
  if (b) $('#fEmoji').value = b.dataset.em;
''', r'''function syncRepeatUI() {
  const rep = $('#fRepeat').value, repite = rep !== 'none', hayRol = rolModelo().guardias.length > 0;
  $('#fDiasWrap').classList.toggle('hidden', rep !== 'dias');
  $('#fSoloWrap').classList.toggle('hidden', !repite || !(hayRol || pickedSolo.length));
  $('#fHastaWrap').classList.toggle('hidden', !repite);
  $('#fDate').previousElementSibling.textContent = repite ? 'Desde el día' : 'Día';
  marcarChips('#fDias', 'dia', pickedDias.map(String));
  marcarChips('#fSolo', 'solo', pickedSolo.length ? pickedSolo : ['guardia', 'posguardia', 'libre']);
}
function syncDurChips() {
  const val = Number($('#fDur').value);
  document.querySelectorAll('#durChips .chip-btn').forEach(b => { const on = Number(b.dataset.dur) === val; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
}
function ponerAviso(min) {
  const s = $('#fRemind');
  if (![...s.options].some(o => Number(o.value) === min)) s.add(new Option(`${formatDuration(min)} antes`, String(min)));
  s.value = String(min);
}
function resumenMas() {
  const n = $('#fSteps').value.split('\n').filter(x => x.trim()).length;
  $('#fMasResumen').textContent = [n ? plural(n, 'paso', 'pasos') : '', Number($('#fRemind').value) ? `aviso ${formatDuration($('#fRemind').value)} antes` : 'aviso al iniciar', $('#fAppLink').selectedOptions[0] && $('#fAppLink').value ? $('#fAppLink').selectedOptions[0].textContent : ''].filter(Boolean).join(' · ');
}

$('#fCats').innerHTML = M.CATEGORIAS.map(c => `<button type="button" class="chip-btn cat-chip" data-cat="${c.id}" style="--c:${c.color}">${c.emoji} ${c.nombre}</button>`).join('');
$('#fDias').innerHTML = [1, 2, 3, 4, 5, 6, 0].map(d => `<button type="button" class="dia-btn" data-dia="${d}" aria-label="${['Domingo', 'Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado'][d]}">${M.DIAS_LETRA[d]}</button>`).join('');
$('#fAppLink').innerHTML = '<option value="">Ninguna</option>' + (RAR ? RAR.APP_CATALOG : []).map(x => `<option value="${esc(x.id)}">${esc(x.id === 'hub' ? 'Resident Assist (Hub)' : x.label)}</option>`).join('');
$('#emojiQuick').innerHTML = QUICK_EMOJIS.map(e => `<button type="button" class="eq-btn" data-em="${e}">${e}</button>`).join('');

$('#fCats').addEventListener('click', e => { const b = e.target.closest('[data-cat]'); if (b) { tocados.add('cat'); ponerCat(b.dataset.cat); } });
$('#fDias').addEventListener('click', e => {
  const b = e.target.closest('[data-dia]');
  if (!b) return;
  const d = Number(b.dataset.dia);
  pickedDias = pickedDias.includes(d) ? pickedDias.filter(x => x !== d) : [...pickedDias, d];
  tocados.add('repeat');
  syncRepeatUI();
});
$('#fSolo').addEventListener('click', e => {
  const b = e.target.closest('[data-solo]');
  if (!b) return;
  const todos = ['guardia', 'posguardia', 'libre'], cur = pickedSolo.length ? pickedSolo : todos;
  const next = cur.includes(b.dataset.solo) ? cur.filter(x => x !== b.dataset.solo) : [...cur, b.dataset.solo];
  pickedSolo = next.length === 3 ? [] : next.length ? todos.filter(x => next.includes(x)) : [b.dataset.solo];
  tocados.add('repeat');
  syncRepeatUI();
});
$('#emojiQuick').addEventListener('click', e => {
  const b = e.target.closest('[data-em]');
  if (b) { $('#fEmoji').value = b.dataset.em; tocados.add('emoji'); }
''', 1)
d.rep(r'''  syncDurChips();
});
$('#fDur').addEventListener('input', syncDurChips);
$('#fAnytime').addEventListener('change', syncAnytimeUI);
$('#fColors').addEventListener('click', e => {
  const b = e.target.closest('[data-color]');
  if (b) { pickedColor = b.dataset.color; paintPalette(); }
});

function openActDialog(a) {
  editingActId = a ? a.id : null;
  $('#actDialogTitle').textContent = a ? 'Editar actividad' : 'Nueva actividad';
  $('#fEmoji').value = a ? (a.emoji || '✨') : '✨';
  $('#fTitle').value = a ? a.title : '';
  $('#fAnytime').checked = a ? !!a.anytime : false;
  $('#fStart').value = (a && a.start) ? a.start : nextSlot();
  $('#fDur').value = a ? (a.dur || 30) : 30;
  $('#fRepeat').value = a ? (a.repeat || 'none') : 'none';
  if ($('#fRemind')) $('#fRemind').value = String(a && a.remindMin != null ? a.remindMin : 15);
  if ($('#fAppLink')) $('#fAppLink').value = (a && a.sourceApp) ? a.sourceApp : '';
  $('#fSteps').value = a ? (a.steps || []).join('\n') : '';
  pickedColor = a ? (a.color || DEFAULT_COLOR) : DEFAULT_COLOR;
  paintPalette();
  syncAnytimeUI();
  syncDurChips();

  $('#fScene').innerHTML = '<option value="">Ninguna</option>' +
    scenes.map(s => `<option value="${s.id}">${esc(s.emoji)} ${esc(s.name)}</option>`).join('');
  $('#fScene').value = a ? (a.scene || '') : '';

  $('#delAct').classList.toggle('hidden', !a);
  $('#editQuickBar').classList.toggle('hidden', !a);
  $('#skipToday').classList.toggle('hidden', !(a && a.repeat && a.repeat !== 'none'));
  $('#postponeAct').classList.toggle('hidden', !(a && (!a.repeat || a.repeat === 'none')));
  $('#actDialog').showModal();
}

$('#actForm').addEventListener('submit', () => {
  const anytime = $('#fAnytime').checked;
  const data = {
    emoji: $('#fEmoji').value.trim() || '✨',
    title: $('#fTitle').value.trim(),
    anytime,
    start: anytime ? '' : $('#fStart').value,
    dur: Math.max(5, Number($('#fDur').value) || 30),
    color: pickedColor,
    repeat: $('#fRepeat').value,
    remindMin: $('#fRemind') ? Number($('#fRemind').value) || 0 : 0,
    steps: $('#fSteps').value.split('\n').map(s => s.trim()).filter(Boolean),
    scene: $('#fScene').value
  };
  const appId = $('#fAppLink') ? $('#fAppLink').value : '';
  const appInfo = (RAR && RAR.APP_CATALOG.find(x => x.id === appId)) || null;
  if (appInfo) {
    data.sourceApp = appInfo.id;
    data.sourceLabel = appInfo.label;
    data.sourceHref = appInfo.href;
  } else {
    data.sourceApp = '';
    data.sourceLabel = '';
    data.sourceHref = '';
  }
  if (editingActId) {
    Object.assign(acts.find(x => x.id === editingActId), data);
    toast('Actividad actualizada');
  } else {
    acts.push({ id: uid(), date: currentDay, ...data });
    toast('Actividad creada');
  }
  save();
  renderActiveView();
''', r'''  tocados.add('dur');
  syncDurChips();
});
[['#fEmoji', 'emoji'], ['#fDate', 'fecha'], ['#fStart', 'start'], ['#fDur', 'dur'], ['#fRepeat', 'repeat'], ['#fRemind', 'remind']].forEach(([s, k]) => $(s).addEventListener('input', () => tocados.add(k)));
$('#fDur').addEventListener('input', syncDurChips);
$('#fRemind').addEventListener('change', resumenMas);
$('#fSteps').addEventListener('input', resumenMas);
$('#fAppLink').addEventListener('change', resumenMas);
$('#fRepeat').addEventListener('change', () => {
  if ($('#fRepeat').value === 'dias' && !pickedDias.length) pickedDias = [parseYmd($('#fDate').value || currentDay).getDay()];
  syncRepeatUI();
});
$('#fAnytime').addEventListener('change', () => { tocados.add('start'); syncAnytimeUI(); });
$('#fColors').addEventListener('click', e => {
  const b = e.target.closest('[data-color]');
  if (b) { pickedColor = b.dataset.color; tocados.add('color'); paintPalette(); }
});

// Captura rápida: lo que se escribe o se dicta llena la hoja, y la línea de abajo dice qué se entendió.
const fechaDicha = ymd => { const n = diasEntre(todayYmd(), ymd); return n >= 0 && n <= 1 ? cuando(ymd) : `${weekdayName(ymd)} ${longDate(ymd)}`; };
function leerCaptura() {
  if (editingActId || !defecto) return;
  const txt = $('#fTitle').value, p = M.parseRapido(txt, { hoy: todayYmd(), ahora: minutesNow() });
  captura = p.algo ? p : null;
  if (!tocados.has('fecha')) $('#fDate').value = p.fecha || defecto.fecha;
  if (!tocados.has('start')) {
    $('#fAnytime').checked = !!(!p.start && p.fecha && !defecto.fijo); // «Pagar la luz el 28» no trae hora: va sin hora
    $('#fStart').value = p.start || defecto.start;
    syncAnytimeUI();
  }
  if (!tocados.has('dur')) { $('#fDur').value = p.dur || defecto.dur; syncDurChips(); }
  if (!tocados.has('repeat')) { $('#fRepeat').value = p.repeat || 'none'; pickedDias = [...p.dias]; pickedSolo = [...p.solo]; syncRepeatUI(); }
  if (!tocados.has('remind')) ponerAviso(p.remindMin ?? 15);
  if (!tocados.has('cat')) ponerCat(p.cat || M.categoriaDeTexto(txt) || 'personal');
  else if (!tocados.has('emoji') && p.emoji) $('#fEmoji').value = p.emoji;
  resumenMas();
  const partes = captura ? [p.fecha && !p.repeat ? fechaDicha(p.fecha) : '', p.repeat ? M.textoRepite(p).toLowerCase().replace(/\b[dlmxjvs]\b/g, x => x.toUpperCase()) : '', p.start, p.dur ? formatDuration(p.dur) : '', p.remindMin ? `aviso ${formatDuration(p.remindMin)} antes` : ''].filter(Boolean) : [];
  $('#fEntendi').innerHTML = partes.length ? `Entendí: <b>${esc(p.titulo || '…')}</b> · ${esc(partes.join(' · '))}` : txt.trim() ? '' : 'Escribe o dicta con día, hora y duración: Ritmo lo acomoda. Sin datos de pacientes.';
}
$('#fTitle').addEventListener('input', leerCaptura);

// `a` = editar; sin `a` = crear, con `pre` { fecha, start, dur, texto } si viene de un rato libre, de otro día o de un enlace.
function openActDialog(a, pre) {
  pre = pre || {};
  const orig = a ? acts.find(x => x.id === a.id) || a : null;
  a = orig;
  editingActId = a ? a.id : null;
  tocados.clear();
  captura = null;
  defecto = a ? null : { fecha: pre.fecha || currentDay, start: pre.start || nextSlot(), dur: pre.dur || 30, fijo: !!pre.start };
  $('#actDialogTitle').textContent = a ? 'Editar actividad' : 'Nueva actividad';
  $('#fEmoji').value = a ? (a.emoji || '✨') : '✨';
  $('#fTitle').value = a ? a.title : (pre.texto || '');
  $('#fDate').value = a ? a.date : defecto.fecha;
  $('#fAnytime').checked = a ? !!a.anytime : false;
  $('#fStart').value = a ? (a.start || nextSlot()) : defecto.start;
  $('#fDur').value = a ? (a.dur || 30) : defecto.dur;
  $('#fRepeat').value = a ? (a.repeat || 'none') : 'none';
  $('#fHasta').value = a && a.hasta ? a.hasta : '';
  pickedDias = a && a.dias ? [...a.dias] : [];
  pickedSolo = a && a.solo ? [...a.solo] : [];
  pickedCat = a ? M.catDe(a) : 'personal';
  ponerAviso(Number(a && a.remindMin != null ? a.remindMin : 15) || 0);
  $('#fAppLink').value = (a && a.sourceApp) || '';
  if ($('#fAppLink').selectedIndex < 0) $('#fAppLink').value = '';
  $('#fSteps').value = a ? (a.steps || []).join('\n') : '';
  pickedColor = a ? (a.color || DEFAULT_COLOR) : M.categoria('personal').color;
  paintPalette();
  pintarCats();
  syncAnytimeUI();
  syncRepeatUI();
  syncDurChips();

  const conAtajo = scenes.filter(s => s.atajo || (a && a.scene === s.id));
  $('#fScene').innerHTML = '<option value="">Ninguno</option>' + conAtajo.map(s => `<option value="${esc(s.id)}">${esc(s.emoji)} ${esc(s.name)}</option>`).join('');
  $('#fScene').value = a ? (a.scene || '') : '';
  resumenMas();

  const rut = a && rutinaDe(a);
  $('#fEntendi').textContent = rut ? `Viene de tu rutina «${rut.tpl.name}» (${TEXTO_AUTO[rut.tpl.auto].toLowerCase()}): lo que cambies aquí cambia en la rutina.` : a && a.repeat && a.repeat !== 'none' ? M.textoRepite(a) : '';
  $('#actForm').classList.toggle('de-rutina', !!rut);
  $('#fMas').open = false;
  $('#delAct').classList.toggle('hidden', !a);
  $('#editQuickBar').classList.toggle('hidden', !a);
  const repite = !!(a && a.repeat && a.repeat !== 'none');
  $('#skipToday').classList.toggle('hidden', !repite);
  $('#skipToday').textContent = isToday(currentDay) ? 'Omitir solo hoy' : 'Omitir solo ese día';
  $('#postponeAct').classList.toggle('hidden', !a || repite);
  $('#actDialog').showModal();
  $('#actDialog').scrollTop = 0;
  if (!a) { leerCaptura(); $('#fTitle').focus(); }
}

// La rutina automática de la que viene una actividad: { tpl, item }
function rutinaDe(a) {
  const [, t, i] = /^rut:(.+):([^:]+)$/.exec(a.sourceKey || '') || [];
  const tpl = t && templates.find(x => x.id === t), item = tpl && (tpl.items || []).find(x => x.iid === i);
  return item ? { tpl, item } : null;
}
const borrarAviso = (id, ds) => { delete fired[`${id}|${ds}`]; delete fired[`pre|${id}|${ds}`]; };

alEnviar('#actForm', '#actDialog', () => {
  const anytime = $('#fAnytime').checked, repeat = $('#fRepeat').value, repite = repeat !== 'none';
  const data = {
    emoji: $('#fEmoji').value.trim() || '✨',
    title: (captura && captura.titulo) || $('#fTitle').value.trim(),
    cat: pickedCat,
    anytime,
    start: anytime ? '' : $('#fStart').value,
    dur: Math.min(1440, Math.max(5, Number($('#fDur').value) || 30)),
    color: pickedColor,
    repeat: repeat === 'dias' && !pickedDias.length ? 'weekly' : repeat,
    remindMin: Number($('#fRemind').value) || 0,
    steps: $('#fSteps').value.split('\n').map(s => s.trim()).filter(Boolean),
    scene: $('#fScene').value
  };
  const appInfo = (RAR && RAR.APP_CATALOG.find(x => x.id === $('#fAppLink').value)) || null;
  const extra = {
    date: $('#fDate').value || currentDay,
    dias: data.repeat === 'dias' ? [...pickedDias].sort() : undefined,
    solo: repite && pickedSolo.length ? [...pickedSolo] : undefined,
    hasta: repite && $('#fHasta').value ? $('#fHasta').value : undefined
  };
  const poner = a => {
    if (a.mov && (a.start !== data.start || !!a.anytime !== anytime)) delete a.mov;
    Object.assign(a, data, extra);
    ['dias', 'solo', 'hasta'].forEach(k => { if (a[k] === undefined) delete a[k]; });
    if (!repite) { delete a.skipped; delete a.mov; }
    if (appInfo && a.sourceApp === appInfo.id && a.sourceHref) { /* misma app: conserva su enlace al tema */ }
    else if (appInfo) { a.sourceApp = appInfo.id; a.sourceLabel = appInfo.label; a.sourceHref = appInfo.href; }
    else if (!M.esRol(a)) { a.sourceApp = ''; a.sourceLabel = ''; a.sourceHref = ''; }
    borrarAviso(a.id, todayYmd());
  };
  const previa = editingActId && acts.find(x => x.id === editingActId), rut = previa && rutinaDe(previa);
  if (rut) {
    conDeshacer('Rutina actualizada', () => { Object.assign(rut.item, { emoji: data.emoji, title: data.title, start: data.start, dur: data.dur, color: data.color, anytime, steps: data.steps, scene: data.scene, cat: data.cat, remindMin: data.remindMin }); sincronizarAutomaticas(); });
  } else if (previa) {
    conDeshacer('Actividad actualizada', () => poner(previa));
  } else {
    conDeshacer(extra.date === currentDay ? 'Actividad creada' : `Creada para ${fechaDicha(extra.date)}`, () => { const a = { id: uid() }; poner(a); acts.push(a); });
  }
''', 1)
d.rep(r'''$('#postponeAct').onclick = () => {
  const a = acts.find(x => x.id === editingActId);
  if (!a) return;
  a.date = addDays(currentDay, 1);
  save();
  renderActiveView();
  $('#actDialog').close();
  toast('Movida a mañana');
};

$('#skipToday').onclick = () => {
  const a = acts.find(x => x.id === editingActId);
  if (!a) return;
  a.skipped = a.skipped || [];
  if (!a.skipped.includes(currentDay)) a.skipped.push(currentDay);
  save();
  renderActiveView();
  $('#actDialog').close();
  toast('Omitida solo por hoy');
};
''', r'''$('#postponeAct').onclick = () => { $('#actDialog').close(); mover(editingActId, currentDay, 'manana'); };
$('#skipToday').onclick = () => { $('#actDialog').close(); mover(editingActId, currentDay, 'omitir'); };
''', 1)
d.rep(r'''  const copy = { ...a, id: uid(), date: currentDay, repeat: 'none', steps: [...(a.steps || [])] };
  delete copy.skipped;
  if (!copy.anytime && copy.start) copy.start = clockFromMinutes((minutesFromTime(copy.start) || 0) + (Number(copy.dur) || 30));
  acts.push(copy);
  save();
  renderActiveView();
  $('#actDialog').close();
  toast('Actividad duplicada');
};

$('#delAct').onclick = async () => {
  if (!await confirmSheet('¿Borrar esta actividad?', { title: 'Borrar actividad', confirmLabel: 'Borrar' })) return;
  acts = acts.filter(x => x.id !== editingActId);
  save();
  renderActiveView();
  $('#actDialog').close();
  toast('Actividad borrada');
};
''', r'''  $('#actDialog').close();
  conDeshacer('Actividad duplicada', () => {
    const copy = { ...a, id: uid(), date: currentDay, repeat: 'none', steps: [...(a.steps || [])] };
    ['skipped', 'mov', 'dias', 'solo', 'hasta', 'sourceKey'].forEach(k => delete copy[k]);
    if (!copy.anytime && copy.start) copy.start = clockFromMinutes((minutesFromTime(copy.start) || 0) + (Number(copy.dur) || 30));
    acts.push(copy);
  });
};

$('#delAct').onclick = async () => {
  const a = acts.find(x => x.id === editingActId), rut = a && rutinaDe(a);
  if (!a) return;
  const hoy = todayYmd(), repite = a.repeat && a.repeat !== 'none' && !(a.hasta && a.hasta < hoy), terminada = !!(a.hasta && a.hasta < hoy);
  if (terminada) {
    if (!await confirmSheet(`«${a.title}» terminó el ${fullDate(a.hasta)}. ¿Borrarla también de Avances?`, { title: 'Borrar del historial', confirmLabel: 'Borrar' })) return;
  } else if (rut) {
    if (!await confirmSheet(`¿Quitar «${a.title}» de la rutina «${rut.tpl.name}»?`, { title: 'Quitar de la rutina', confirmLabel: 'Quitar' })) return;
  } else if (repite && !await confirmSheet(`¿Quitar «${a.title}» de hoy en adelante? Lo que ya hiciste se queda en Avances.`, { title: 'Borrar actividad', confirmLabel: 'Quitar' })) return;
  $('#actDialog').close();
  conDeshacer(repite && !rut ? `«${a.title}» ya no aparecerá` : 'Actividad borrada', () => {
    const viva = acts.find(x => x.id === a.id), r = viva && rutinaDe(viva); // se busca otra vez: con la pregunta abierta pudo releerse todo
    if (!viva) return;
    if (r) { r.tpl.items = r.tpl.items.filter(x => x !== r.item); sincronizarAutomaticas(); }
    else if (repite && viva.date < hoy) viva.hasta = addDays(hoy, -1);
    else acts = acts.filter(x => x.id !== a.id);
  });
};

// Mueve una actividad de un día: 'HH:MM', 'manana', 'omitir' o 'sinhora'. Lo que se repite solo cambia ese día.
function mover(id, ds, a_donde) {
  const a = acts.find(x => x.id === id);
  if (!a) return;
  const repite = a.repeat && a.repeat !== 'none', omitir = () => { a.skipped = [...new Set([...(a.skipped || []), ds])]; };
  if (a_donde === 'omitir') return conDeshacer(`«${a.title}» omitida solo ${cuando(ds) === 'hoy' ? 'hoy' : 'ese día'}`, omitir);
  if (a_donde === 'sinhora') return conDeshacer('Queda sin hora', () => { a.anytime = true; a.start = ''; });
  if (a_donde === 'manana') {
    const sig = addDays(ds, 1), texto = cuando(sig) === 'mañana' ? 'mañana' : `el ${weekdayName(sig)}`;
    return conDeshacer(!repite ? `Movida a ${texto}` : occursOn(a, sig) ? `Ya te toca ${texto}: quité la de este día` : `Movida a ${texto}, solo esta vez`, () => pasarAManana(a, ds));
  }
  conDeshacer(`«${a.title}» a las ${a_donde}`, () => ponerHora(a, ds, a_donde));
}
// Lo de un solo día cambia de fecha; lo que se repite se omite ese día y deja una copia para el siguiente, si no tocaba ya.
function pasarAManana(a, ds) {
  const sig = addDays(ds, 1);
  if (!a.repeat || a.repeat === 'none') { a.date = sig; return; }
  if (!occursOn(a, sig)) {
    const c = { ...a, id: uid(), date: sig, repeat: 'none', steps: [...(a.steps || [])] };
    ['skipped', 'mov', 'dias', 'solo', 'hasta', 'sourceKey'].forEach(k => delete c[k]);
    acts.push(c);
  }
  a.skipped = [...new Set([...(a.skipped || []), ds])];
}
function ponerHora(a, ds, hora) {
  if (a.repeat && a.repeat !== 'none') a.mov = { ...(a.mov || {}), [ds]: hora };
  else { a.start = hora; a.anytime = false; }
  borrarAviso(a.id, ds);
}
''', 1)
d.rep(r'''  const list = dayActs(routineTargetDay);
  if (!list.length) { toast('Este día no tiene actividades'); return; }
  $('#routineDialogDesc').textContent = `Se guardarán las ${list.length} actividades de ${dayTitle(routineTargetDay).toLowerCase()} (${longDate(routineTargetDay)}) para aplicarlas en cualquier fecha futura.`;
''', r'''  const list = dayActs(routineTargetDay).filter(a => !M.esRol(a));
  if (!list.length) { toast('Este día no tiene actividades'); return; }
  $('#routineDialogDesc').textContent = `Se ${list.length === 1 ? 'guarda la actividad' : `guardan las ${list.length} actividades`} de ${dayTitle(routineTargetDay).toLowerCase()} (${longDate(routineTargetDay)}) para ponerlas en cualquier otro día.`;
''', 1)
d.rep(r'''$('#routineForm').addEventListener('submit', () => {
  const items = dayActs(routineTargetDay).map(({ emoji, title, start, dur, color, anytime, steps, scene }) => ({
    emoji, title, start, dur, color: color || DEFAULT_COLOR, anytime: !!anytime, steps: [...(steps || [])], scene: scene || ''
  }));
  templates.unshift({
    id: uid(),
    emoji: $('#rEmoji').value.trim() || '📌',
    name: $('#rName').value.trim(),
    items
  });
  save();
  renderRutinas();
  toast('Rutina guardada');
''', r'''const comoItem = ({ emoji, title, start, dur, color, anytime, steps, scene, cat, remindMin }) => ({
  iid: uid(), emoji, title, start, dur, color: color || DEFAULT_COLOR, anytime: !!anytime, steps: [...(steps || [])], scene: scene || '', cat, remindMin: remindMin ?? 15
});
alEnviar('#routineForm', '#routineDialog', () => {
  const items = dayActs(routineTargetDay).filter(a => !M.esRol(a)).map(comoItem);
  conDeshacer('Rutina guardada', () => { templates.unshift({ id: uid(), emoji: $('#rEmoji').value.trim() || '📌', name: $('#rName').value.trim(), items }); });
''', 1)
d.rep(r'''  if (app) {
    const r = templates.find(x => x.id === app.dataset.applyRoutine);
    if (!r) return;
    r.items.forEach(it => {
      acts.push({ id: uid(), date: routineTargetDay, repeat: 'none', ...it, steps: [...(it.steps || [])] });
    });
    save();
    currentDay = routineTargetDay;
    switchView('viewDay');
    toast(`Rutina "${r.name}" aplicada`);
    return;
  }
  const del = e.target.closest('[data-del-routine]');
  if (del) {
    const r = templates.find(x => x.id === del.dataset.delRoutine);
    if (!r) return;
    confirmSheet(`¿Borrar la rutina "${r.name}"?`, { title: 'Borrar rutina', confirmLabel: 'Borrar' }).then(okDel => {
      if (!okDel) return;
      templates = templates.filter(x => x.id !== r.id);
      save();
      renderRutinas();
      toast('Rutina borrada');
    });
  }
});

// ---------- SceneDialog & Casa ----------
function openSceneDialog(s) {
  editingSceneId = s ? s.id : null;
  $('#sceneDialogTitle').textContent = s ? 'Editar escena' : 'Nueva escena';
  $('#sEmoji').value = s ? (s.emoji || '💡') : '💡';
  $('#sName').value = s ? s.name : '';
  $('#sUrl').value = s ? (s.url || '') : '';
  $('#sBody').value = s ? (s.body || '') : '';
  $('#delScene').classList.toggle('hidden', !s);
  $('#sceneDialog').showModal();
}

$('#sceneForm').addEventListener('submit', () => {
  const data = {
    emoji: $('#sEmoji').value.trim() || '💡',
    name: $('#sName').value.trim(),
    url: $('#sUrl').value.trim(),
    body: $('#sBody').value
  };
  if (editingSceneId) Object.assign(scenes.find(x => x.id === editingSceneId), data);
  else scenes.push({ id: uid(), ...data });
  save();
  renderActiveView();
  toast('Escena guardada');
});
$('#cancelScene').onclick = $('#cancelScene2').onclick = () => $('#sceneDialog').close();
$('#delScene').onclick = async () => {
  const s = scenes.find(x => x.id === editingSceneId);
  if (!s || !await confirmSheet(`¿Borrar la escena "${s.name}"?`, { title: 'Borrar escena', confirmLabel: 'Borrar' })) return;
  scenes = scenes.filter(x => x.id !== s.id);
  acts.forEach(a => { if (a.scene === s.id) a.scene = ''; });
  save();
  renderActiveView();
  $('#sceneDialog').close();
  toast('Escena borrada');
};

$('#scenesList').addEventListener('click', e => {
  const ed = e.target.closest('[data-edit-scene]');
  if (ed) { openSceneDialog(scenes.find(x => x.id === ed.dataset.editScene)); return; }
  const run = e.target.closest('[data-run-scene]');
  if (run) {
    const s = scenes.find(x => x.id === run.dataset.runScene);
    const card = run.closest('[data-scene-card]');
    if (s) triggerScene(s, card);
  }
});

$('#notifBtn').onclick = async () => {
  if (!('Notification' in window)) return;
  await Notification.requestPermission();
  updateNotifUI();
  if (Notification.permission === 'granted') toast('Notificaciones activadas');
};

// Quita la URL del webhook de cada escena: es un secreto (igual que un token de IA),
// no debe quedar en un archivo de respaldo. body/payload no identifica nada y se conserva.
function buildExportPayload() {
  return {
    acts,
    scenes: scenes.map(s => ({ ...s, url: '' })),
    templates,
    marks
  };
}

// Al importar, si el dispositivo ya tenia una URL guardada para una escena con el
// mismo id, se conserva esa URL (el respaldo nunca trae la propia por el punto anterior).
function mergeImportedScenes(deviceScenes, importedScenes) {
  const byId = new Map((deviceScenes || []).map(s => [s.id, s]));
  return (importedScenes || []).map(s => {
    const existing = byId.get(s.id);
    return (existing && existing.url) ? { ...s, url: existing.url } : s;
  });
}

$('#exportBtn').onclick = () => {
  const blob = new Blob([JSON.stringify(buildExportPayload(), null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `ritmo-respaldo-${todayYmd()}.json`;
  a.click();
  toast('Respaldo descargado · sin URLs de webhook (reconéctalas en Casa)');
};

$('#importFile').onchange = async e => {
  const f = e.target.files[0];
  if (!f) return;
  try {
    const d = JSON.parse(await f.text());
    acts = d.acts || d.activities || [];
    if (d.scenes) scenes = mergeImportedScenes(scenes, d.scenes);
    if (d.templates || d.routines) templates = d.templates || d.routines;
    if (d.marks) marks = d.marks;
    save();
    renderActiveView();
    toast('Respaldo restaurado');
  } catch {
    toast('Archivo JSON no válido');
  }
  e.target.value = '';
};

// ---------- Delegación de eventos en Mi día & Historial ----------
''', r'''  if (app) { aplicarRutina(templates.find(x => x.id === app.dataset.applyRoutine), routineTargetDay); return; }
  const ed = e.target.closest('[data-edit-routine]');
  if (ed) abrirRutina(templates.find(x => x.id === ed.dataset.editRoutine));
});
$('#newRoutineBtn').onclick = () => abrirRutina(null);

// ---------- Delegación de eventos en Hoy ----------
''', 1)
d.rep(r'''  renderDay();
}

''', r'''  renderDay();
}
// Una guardia puesta en el día no se edita como actividad (el rol la vuelve a poner): se abren las opciones de ese día
const editar = id => { const a = acts.find(x => x.id === id); if (a) M.esRol(a) ? abrirDia(a.date) : openActDialog(a); };

''', 1)
d.rep(r'''  if (t) { toggleActivity(t.dataset.toggle); return; }
  const ed = e.target.closest('[data-edit]');
  if (ed) openActDialog(acts.find(x => x.id === ed.dataset.edit));
});
''', r'''  if (t) { toggleActivity(t.dataset.toggle); return; }
  const ed = e.target.closest('[data-edit]');
  if (ed) editar(ed.dataset.edit);
});
''', 1)
d.rep(r'''  if (e.target.closest('.act-app-link')) return;
''', r'''  if (e.target.closest('.act-app-link')) return;
  if (e.target.closest('[data-acomodar]')) { abrirAcomodar(); return; }
  if (e.target.closest('[data-ya-lo-hice]')) {
    const ds = currentDay, faltan = M.clasificar(dayActs(ds), { hecha: a => !!marks[markKey(a, ds)], ahora: isToday(ds) ? minutesNow() : 1440, esHoy: true }).vencidas;
    conDeshacer(`${plural(faltan.length, 'marcada como hecha', 'marcadas como hechas')}`, () => faltan.forEach(a => { marks[markKey(a, ds)] = 1; }));
    return;
  }
  const h = e.target.closest('[data-hueco]');
  if (h) { openActDialog(null, { fecha: currentDay, start: h.dataset.hueco, dur: Math.min(60, Number(h.dataset.min)) }); return; }
  const mv = e.target.closest('[data-mover]');
  if (mv) { abrirMover(mv.dataset.mover); return; }
''', 1)
d.rep(r'''  if (ed) openActDialog(acts.find(x => x.id === ed.dataset.edit));
});
''', r'''  if (ed) editar(ed.dataset.edit);
});
$('#daySections').addEventListener('toggle', e => { if (e.target.matches && e.target.matches('.hechas')) hechasAbiertas = e.target.open; }, true);
''', 1)
d.rep(r'''$('#historyChart').addEventListener('click', e => {
  const b = e.target.closest('[data-chart-day]');
  if (!b) return;
  selectedChartDate = b.dataset.chartDay;
  renderHistorial();
''', r'''$('#guardiaBanner').addEventListener('click', e => {
  const tplBtn = e.target.closest('[data-apply-guardia]');
  if (tplBtn) { aplicarRutina(templates.find(x => x.id === tplBtn.dataset.applyGuardia), currentDay); return; }
  if (e.target.closest('[data-poner-rol]')) { abrirRol(); return; }
  if (e.target.closest('[data-ver-rol]')) { switchView('viewGuardias'); return; }
  if (e.target.closest('[data-sin-rol]')) conDeshacer('Sin guardias. Si cambia, está en Guardias', () => { ajustes.sinRol = true; guardarAjustes(); });
''', 1)
d.rep(r'''$('#emptyTplBtn').onclick = () => switchView('viewRutinas');
''', r'''$('#emptyTplBtn').onclick = () => switchView('viewRutinas');
$('#emptyBienvBtn').onclick = () => abrirBienvenida();
$('#emptyDemoBtn').onclick = () => conDeshacer('Un ejemplo de día: edítalo a tu gusto', () => {
  const t = todayYmd(), x = (emoji, title, start, dur, cat, repeat, steps) => ({ id: uid(), date: t, emoji, title, start, dur, cat, color: M.categoria(cat).color, repeat, anytime: !start, steps, scene: '', remindMin: 15 });
  acts.push(
    x('💧', 'Tomar 2 L de agua', '', 15, 'comida', 'daily', ['Vaso al despertar', 'Botella llena en la tarde']),
    x('☀️', 'Rutina de mañana', '06:30', 30, 'personal', 'daily', ['Agua', 'Ducha', 'Desayunar']),
    x('🏥', 'Pase de visita', '07:30', 120, 'hospital', 'weekdays', []),
    x('💪', 'Gym', '18:30', 60, 'ejercicio', 'none', []),
    x('📚', 'Estudiar', '20:00', 60, 'estudio', 'weekdays', ['Repasar tema', 'Preguntas']),
    x('🌙', 'Desconectar', '22:00', 30, 'descanso', 'daily', ['Teléfono a cargar lejos', 'Leer 10 min'])
  );
});
''', 1)
d.rep(r'''  else if (activeView === 'viewRutinas') renderRutinas();
  else if (activeView === 'viewHistorial') renderHistorial();
  else renderCasa();
}

function switchView(next) {
  activeView = next;
  if (next === 'viewRutinas') routineTargetDay = currentDay;
  document.querySelectorAll('.dock-tab').forEach(b => b.classList.toggle('active', b.dataset.view === next));
''', r'''  else if (activeView === 'viewSemana') renderSemana();
  else if (activeView === 'viewGuardias') renderGuardias();
  else if (activeView === 'viewRutinas') renderRutinas();
  else renderHistorial();
}

function switchView(next) {
  if (typeof iniciarVistas !== 'function') return; // vistas.js todavía no llega (primera visita con mala señal)
  if (next === 'viewSemana' && activeView !== next) semanaLunes = startOfWeek(currentDay);
  if (next === 'viewRutinas' && activeView !== next) routineTargetDay = currentDay < todayYmd() ? todayYmd() : currentDay;
  activeView = next;
  document.querySelectorAll('.dock-tab').forEach(b => { const on = b.dataset.view === next; b.classList.toggle('active', on); if (on) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });
''', 1)
d.rep(r'''  btn.onclick = () => switchView(btn.dataset.view);
''', r'''  btn.onclick = () => {
    if (btn.dataset.view === 'viewDay' && activeView === 'viewDay') currentDay = todayYmd(); // tocar Hoy estando en otro día regresa a hoy
    switchView(btn.dataset.view);
  };
''', 1)
d.rep(r'''$('#fab').onclick = () => {
  if (activeView === 'viewCasa') openSceneDialog(null);
  else openActDialog(null);
};

// Cerrar diálogos tocando fuera
document.querySelectorAll('dialog').forEach(dlg => {
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
''', r'''$('#fab').onclick = () => openActDialog(null, activeView === 'viewSemana' ? { fecha: semanaLunes > todayYmd() ? semanaLunes : todayYmd() } : {});

// Cerrar diálogos tocando fuera o con sus botones
document.querySelectorAll('dialog').forEach(dlg => {
  dlg.addEventListener('click', e => { if (e.target === dlg || e.target.closest('[data-cerrar]')) dlg.close(); });
''', 1)
d.rep(r'''// ---------- Calendario mensual interactivo + Guardia actions (v1.1) ----------
let monthCursor = todayYmd().slice(0, 7); // YYYY-MM

function renderMonthCalendar(ym) {
  ym = ym || monthCursor;
  monthCursor = ym;
  const [yr, mo] = ym.split('-').map(Number);
  const first = new Date(yr, mo - 1, 1);
  const lastDay = new Date(yr, mo, 0).getDate();
  const lead = (first.getDay() + 6) % 7;
  if ($('#monthTitle')) $('#monthTitle').textContent = first.toLocaleDateString('es', { month: 'long', year: 'numeric' });
  const t = todayYmd();
  let cells = '';
  for (let b = 0; b < lead; b++) cells += '<div class="m-cell blank"></div>';
  for (let d = 1; d <= lastDay; d++) {
    const ds = `${yr}-${pad(mo)}-${pad(d)}`;
    const list = dayActs(ds);
    const gs = getGuardiaStatus(ds);
    const gMark = gs.status === 'guardia' ? '<span class="m-g">G</span>' : gs.status === 'posguardia' ? '<span class="m-g">P</span>' : '';
    const dot = list.length ? `<span class="m-dot" title="${list.length} bloques"></span>` : '';
    cells += `<button type="button" class="m-cell ${ds === t ? 'is-today' : ''} ${ds === currentDay ? 'is-sel' : ''} ${gs.status === 'guardia' ? 'is-guardia' : ''}" data-pick-day="${ds}"><span>${d}</span><span class="m-tags">${gMark}${dot}</span></button>`;
  }
  if ($('#monthGrid')) $('#monthGrid').innerHTML = cells;
}

if ($('#monthCalBtn')) {
  $('#monthCalBtn').onclick = () => {
    monthCursor = currentDay.slice(0, 7);
    renderMonthCalendar(monthCursor);
    $('#monthDialog').showModal();
  };
}
if ($('#closeMonth')) $('#closeMonth').onclick = () => $('#monthDialog').close();
if ($('#prevMonthBtn')) $('#prevMonthBtn').onclick = () => {
  const [yr, mo] = monthCursor.split('-').map(Number);
  const d = new Date(yr, mo - 2, 1);
  renderMonthCalendar(`${d.getFullYear()}-${pad(d.getMonth() + 1)}`);
};
if ($('#nextMonthBtn')) $('#nextMonthBtn').onclick = () => {
  const [yr, mo] = monthCursor.split('-').map(Number);
  const d = new Date(yr, mo, 1);
  renderMonthCalendar(`${d.getFullYear()}-${pad(d.getMonth() + 1)}`);
};
if ($('#monthGrid')) $('#monthGrid').addEventListener('click', e => {
  const btn = e.target.closest('[data-pick-day]');
  if (!btn) return;
  currentDay = btn.dataset.pickDay;
  $('#monthDialog').close();
  renderDay();
});
if ($('#monthSyncRolBtn')) $('#monthSyncRolBtn').onclick = () => {
  if (!RAR) return;
  const r = RAR.syncRolToRitmo(30);
  if (!r.ok) { toast('Configura tu Rol de guardias en un Assist primero'); return; }
  acts = store.get('acts', acts);
  renderMonthCalendar(monthCursor);
  renderDay();
  toast(`Rol sincronizado (${r.count} bloques en 30 d)`);
};
if ($('#monthIcsBtn')) $('#monthIcsBtn').onclick = () => {
  if (!RAR) return;
  const monthPrefix = monthCursor + '-';
  const [yr, mo] = monthCursor.split('-').map(Number);
  const lastDay = new Date(yr, mo, 0).getDate();
  const evs = [];
  for (let d = 1; d <= lastDay; d++) {
    const ds = `${monthPrefix}${pad(d)}`;
    dayActs(ds).forEach(a => evs.push({ ...a, date: ds }));
  }
  if (!evs.length) { toast('No hay actividades en este mes'); return; }
  RAR.downloadICS(evs, `ritmo-${monthCursor}.ics`, `Ritmo ${monthCursor}`);
  toast(`Calendario ${monthCursor}.ics descargado`);
};

if ($('#guardiaBanner')) $('#guardiaBanner').addEventListener('click', e => {
  const tplBtn = e.target.closest('[data-apply-guardia]');
  if (tplBtn) {
    const tpl = templates.find(x => x.id === tplBtn.dataset.applyGuardia);
    if (!tpl) return;
    tpl.items.forEach(it => acts.push({ id: uid(), date: currentDay, repeat: 'none', remindMin: 15, ...it, steps: [...(it.steps || [])] }));
    save();
    renderDay();
    toast(`Rutina "${tpl.name}" aplicada a ${longDate(currentDay)}`);
    return;
  }
  if (e.target.closest('#quickSyncRolBtn') && RAR) {
    const r = RAR.syncRolToRitmo(30);
    if (r.ok) { acts = store.get('acts', acts); renderDay(); toast(`Rol sincronizado (${r.count} bloques)`); }
  }
});

if ($('#syncRolBtn')) $('#syncRolBtn').onclick = () => {
  if (!RAR) return;
  const r = RAR.syncRolToRitmo(30);
  if (!r.ok) { toast('Guarda tu Rol de guardias en un Assist primero'); return; }
  acts = store.get('acts', acts);
  renderCasa();
  toast(`Rol sincronizado a Ritmo (${r.count} bloques)`);
};
if ($('#exportIcsBtn')) $('#exportIcsBtn').onclick = () => {
  if (!RAR) return;
  const t = todayYmd();
  const evs = acts.filter(a => a && (a.date >= t || (a.repeat && a.repeat !== 'none')));
  if (!evs.length) { toast('No hay bloques para exportar'); return; }
  RAR.downloadICS(evs, `ritmo-${t}.ics`, 'Ritmo · Resident Assist');
  toast(`Exportado .ics (${evs.length} bloques)`);
};
if ($('#notifTestBtn')) $('#notifTestBtn').onclick = () => {
  notify('🔔 Prueba de aviso · Ritmo', 'Así se verán tus recordatorios anticipados.', './');
};
''', r'''// Enlaces directos: #semana, #guardias, #rutinas, #avances, #dia=2026-12-25 y #nueva=texto (llena la hoja; guardar siempre lo decide el médico)
function abrirEnlace() {
  let h = '';
  try { h = decodeURIComponent(location.hash.slice(1)); } catch { return; }
  if (!h) return;
  history.replaceState(null, '', location.pathname + location.search);
  const vista = { semana: 'viewSemana', guardias: 'viewGuardias', rutinas: 'viewRutinas', avances: 'viewHistorial' }[h];
  if (vista) switchView(vista);
  else if (/^dia=\d{4}-\d{2}-\d{2}$/.test(h)) { currentDay = h.slice(4); switchView('viewDay'); }
  else if (/^nueva(=|$)/.test(h) && !document.querySelector('dialog[open]')) openActDialog(null, { texto: h.slice(6, 206) });
}
window.addEventListener('hashchange', abrirEnlace);
''', 1)
d.rep(r'''function tick() {
  checkRemindersFor(new Date()).forEach(ev => {
    notify(ev.title, ev.body, ev.act.sourceHref || './');
    if (ev.kind === 'start') {
      const sc = scenes.find(x => x.id === ev.act.scene);
      if (sc && sc.url) triggerScene(sc);
    }
  });
  if (activeView === 'viewDay' && isToday(currentDay) && !document.querySelector('dialog[open]') && !focusActId) {
''', r'''let diaVisto = todayYmd();
function tick() {
  checkRemindersFor(new Date()).forEach(ev => notify(ev.title, ev.body, ev.act.sourceHref || './'));
  const libre = !document.querySelector('dialog[open]') && !focusActId;
  if (diaVisto !== todayYmd() && libre) { // pasó la medianoche con Ritmo abierto
    if (currentDay === diaVisto) currentDay = todayYmd();
    diaVisto = todayYmd();
    sincronizarGuardiasEnDia();
    renderActiveView();
  } else if (activeView === 'viewDay' && isToday(currentDay) && libre) {
''', 1)
d.rep(r'''// ---------- Autodiagnóstico determinístico (21 pruebas) ----------
async function runSelfTests() {
  const tests = [];
  const t = (name, fn) => tests.push([name, fn]);

  t('01. RITMO_CFG.cacheName === "ritmo-v1.4"', () => RITMO_CFG.cacheName === 'ritmo-v1.4' && RITMO_CFG.version === '1.4');

  t('02. store usa el prefijo compartido ra_v1_ritmo_', () => {
    const probe = '__selftest_' + Date.now();
    store.set(probe, { x: 1 });
    const raw = localStorage.getItem('ra_v1_ritmo_' + probe);
    localStorage.removeItem('ra_v1_ritmo_' + probe);
    return raw === JSON.stringify({ x: 1 });
  });

  t('03. El tema usa la clave compartida ra_v1_theme', () => {
    const prev = localStorage.getItem('ra_v1_theme');
    localStorage.setItem('ra_v1_theme', 'light');
    const readsLight = localStorage.getItem('ra_v1_theme') === 'light';
    if (prev === null) localStorage.removeItem('ra_v1_theme'); else localStorage.setItem('ra_v1_theme', prev);
    return readsLight;
  });

  t('04. No se escriben las claves viejas de otro origen (ritmo.* / ritmo-theme)', () => {
    const before = Object.keys(localStorage);
    store.set('__selftest_legacy_probe', 1);
    const after = Object.keys(localStorage);
    const wroteLegacy = after.some(k => (k.startsWith('ritmo.') || k === 'ritmo-theme') && !before.includes(k));
    localStorage.removeItem('ra_v1_ritmo___selftest_legacy_probe');
    return !wroteLegacy;
  });

  t('05. Sin confirm/alert/prompt nativos en el código fuente servido', async () => {
    const [js, html] = await Promise.all([
      fetch('./app.js').then(r => r.text()).catch(() => ''),
      fetch('./index.html').then(r => r.text()).catch(() => '')
    ]);
    const stripJs = js.replace(/\/\/.*$/gm, '');
    const stripHtml = html.replace(/<!--[\s\S]*?-->/g, '');
    const bad = /[^.\w]confirm\(|[^.\w]alert\(|[^.\w]prompt\(/;
    return !bad.test(stripJs) && !bad.test(stripHtml);
  });

  t('06. Sin hojas de estilo ni fuentes externas (sin CDN)', async () => {
    const html = await fetch('./index.html').then(r => r.text()).catch(() => '');
    return !/<link[^>]+href=["\']https?:\/\//i.test(html) && !html.includes('fonts.googleapis.com') && !html.includes('fonts.gstatic.com');
  });

  t('07. El respaldo exportado no lleva URLs de webhook', () => {
    const payload = buildExportPayload();
    return payload.scenes.length > 0 && payload.scenes.every(s => s.url === '');
  });

  t('08. El import conserva la URL ya guardada en el dispositivo', () => {
    const device = [{ id: 'sX', emoji: '💡', name: 'Luz', url: 'https://casa.example/api/webhook/luz', body: '' }];
    const imported = [{ id: 'sX', emoji: '💡', name: 'Luz', url: '', body: '' }];
    const merged = mergeImportedScenes(device, imported);
    return merged[0].url === 'https://casa.example/api/webhook/luz';
  });

  t('09. Recurrencia diaria/entre semana/semanal sobre fechas fijas', () => {
    const base = { id: 'a1', date: '2026-12-01' }; // martes
    const daily = occursOn({ ...base, repeat: 'daily' }, '2026-12-10');
    const weekdaysOnWeekend = occursOn({ ...base, repeat: 'weekdays' }, '2026-12-06'); // domingo
    const weekdaysOnTuesday = occursOn({ ...base, repeat: 'weekdays' }, '2026-12-08'); // martes
    const weeklySameDow = occursOn({ ...base, repeat: 'weekly' }, '2026-12-15'); // martes
    const weeklyOtherDow = occursOn({ ...base, repeat: 'weekly' }, '2026-12-16'); // miércoles
    const before = occursOn({ ...base, repeat: 'daily' }, '2026-11-30');
    return daily === true && weekdaysOnWeekend === false && weekdaysOnTuesday === true &&
      weeklySameDow === true && weeklyOtherDow === false && before === false;
  });

  t('10. "Omitir solo hoy" excluye la ocurrencia de ese día', () => {
    const a = { id: 'a2', date: '2026-12-01', repeat: 'daily', skipped: ['2026-12-05'] };
    return occursOn(a, '2026-12-05') === false && occursOn(a, '2026-12-06') === true;
  });

  t('11. Selección de "Ahora/Siguiente" por hora sobre una lista fija', () => {
    const acts2 = [
      { id: 'x1', start: '07:00', dur: 30 },
      { id: 'x2', start: '09:00', dur: 30 },
      { id: 'x3', start: '09:30', dur: 15 }
    ];
    const nm = minutesFromTime('09:10'); // 09:10, dentro de x2 (09:00-09:30)
    const running = acts2.find(a => { const s = minutesFromTime(a.start); return nm >= s && nm < s + a.dur; });
    const next = acts2.find(a => minutesFromTime(a.start) > nm);
    return running.id === 'x2' && next.id === 'x3';
  });

  t('12. Progreso de checklist (pasos hechos / totales)', () => {
    const a = { id: 'a3', steps: ['uno', 'dos', 'tres'] };
    const ds = '2026-12-01';
    const localMarks = {};
    localMarks[markKey(a, ds, 0)] = 1;
    localMarks[markKey(a, ds, 2)] = 1;
    const doneSteps = a.steps.filter((_, i) => localMarks[markKey(a, ds, i)]).length;
    return doneSteps === 2 && a.steps.length === 3;
  });

  t('13. Núcleo compartido RARitmo disponible (v1.x)', () => !!RAR && /^1\./.test(RAR.version));

  t('14. Detecta guardia y posguardia desde ra_v1_rol', () => {
    const prev = localStorage.getItem('ra_v1_rol');
    localStorage.setItem('ra_v1_rol', JSON.stringify({ cada: 4, inicio: '2026-12-02', nombre: 'Test' }));
    const g = getGuardiaStatus('2026-12-06').status;
    const p = getGuardiaStatus('2026-12-07').status;
    const l = getGuardiaStatus('2026-12-08').status;
    if (prev === null) localStorage.removeItem('ra_v1_rol'); else localStorage.setItem('ra_v1_rol', prev);
    return g === 'guardia' && p === 'posguardia' && l === 'libre';
  });

  t('15. Recordatorio anticipado (remindMin) dispara una sola vez sin duplicar', () => {
    const snapshot = { acts, fired };
    acts = [{ id: '__pre_test', date: '2026-12-06', emoji: '📚', title: 'Prueba', start: '20:00', dur: 30, repeat: 'none', remindMin: 15 }];
    fired = {};
    const r1 = checkRemindersFor(new Date(2026, 11, 6, 19, 46, 0));
    const r2 = checkRemindersFor(new Date(2026, 11, 6, 19, 50, 0));
    acts = snapshot.acts; fired = snapshot.fired; save();
    return r1.length === 1 && r1[0].kind === 'pre' && r2.length === 0;
  });

  t('16. Calendario mensual renderiza celdas en #monthGrid y marca guardia', () => {
    const prev = localStorage.getItem('ra_v1_rol');
    localStorage.setItem('ra_v1_rol', JSON.stringify({ cada: 4, inicio: '2026-12-06', nombre: 'Mes' }));
    renderMonthCalendar('2026-12');
    const html = $('#monthGrid') ? $('#monthGrid').innerHTML : '';
    if (prev === null) localStorage.removeItem('ra_v1_rol'); else localStorage.setItem('ra_v1_rol', prev);
    return /data-pick-day="2026-12-06"/.test(html) && /is-guardia/.test(html);
  });

  t('17. Exportación .ics válida con VALARM para recordatorios', () => {
    const ics = RAR ? RAR.buildICS([{ date: '2026-12-06', start: '20:00', dur: 45, title: 'Repaso', remindMin: 15 }], 'Test') : '';
    return /BEGIN:VCALENDAR/.test(ics) && /TRIGGER:-PT15M/.test(ics) && /END:VCALENDAR/.test(ics);
  });

  t('18. Enlace cruzado sourceHref se renderiza seguro y sin claves legacy', () => {
    const cardHtml = activityRowHTML({ id: '__lnk', date: currentDay, emoji: '📚', title: 'Tema', start: '20:00', dur: 30, repeat: 'none', remindMin: 15, sourceLabel: 'Resident Study', sourceHref: '../study/' });
    const badKeys = Object.keys(localStorage).filter(k => k.startsWith('ritmo.') || k === 'ritmo-theme');
    return /href="\.\.\/study\/"/.test(cardHtml) && /🔔 -15m/.test(cardHtml) && badKeys.length === 0;
  });

  t('19. v1.2 Accesibilidad: las 5 hojas (dialog) tienen nombre para lector de pantalla (aria-labelledby a su título)', () =>
    ['actDialog', 'routineDialog', 'sceneDialog', 'confirmDialog', 'monthDialog'].every((id) => {
      const d = document.getElementById(id);
      const h = d && document.getElementById(d.getAttribute('aria-labelledby') || '');
      return !!h && d.contains(h) && h.textContent.trim().length > 0;
    }));

  t("20. v1.3 Accesibilidad: los campos de nombre de sus hojas (actividad, rutina y escena) tienen nombre para lector de pantalla (no se ven al abrir)", () => {
    const esperado = {"fTitle": "Nombre de la actividad", "rName": "Nombre de la rutina", "sName": "Nombre de la escena"};
    return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute('aria-label') === esperado[id]; });
  });

  t("21. v1.4 Accesibilidad: el interruptor «En cualquier momento» de la actividad dice su nombre al lector de pantalla", () => {
    const el = document.getElementById('fAnytime');
    return !!el && el.type === 'checkbox' && el.getAttribute('aria-label') === 'En cualquier momento';
  });

  const results = [];
  for (const [name, fn] of tests) {
    try { results.push({ name, pass: !!(await fn()) }); }
    catch (e) { results.push({ name: name + ' (' + e.message + ')', pass: false }); }
  }
  return results;
}

window.RITMO_SELF_TEST = runSelfTests;

const selftestBtn = document.getElementById('btn-run-selftest');
if (selftestBtn) {
  selftestBtn.addEventListener('click', async () => {
    const results = await runSelfTests();
    const ok = results.filter(r => r.pass).length;
    const fails = results.filter(r => !r.pass).map(r => r.name);
    $('#selftest-output').innerHTML = fails.length === 0
      ? '<div class="alert ok"><strong>✅ ' + ok + '/' + results.length + ' pruebas aprobadas.</strong> Autodiagnóstico de Ritmo íntegro.</div>'
      : '<div class="alert danger"><strong>' + ok + '/' + results.length + ' aprobadas.</strong> Fallos: ' + esc(fails.join('; ')) + '</div>';
  });
}

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
initTheme();
renderActiveView();
tick();
setInterval(tick, 15000);
document.addEventListener('visibilitychange', () => { if (!document.hidden) tick(); });
''', r'''// Otra pestaña o app cambió los datos (un recordatorio desde MG, el rol desde TyO): se leen de nuevo, para no pisarlos al guardar.
function recargar() {
  leerEstado();
  sincronizarGuardiasEnDia();
  initTheme();
  if (!document.querySelector('dialog[open]') && !focusActId) renderActiveView();
}
window.addEventListener('storage', e => { if (!e.key || /^(ra_v1_ritmo_|ra_v1_rol$|tyo_rol_v60$|ra_v1_theme$)/.test(e.key)) recargar(); });
window.addEventListener('pageshow', e => { if (e.persisted) recargar(); });

// ---------- Autodiagnóstico (aparte en selftest.js: se carga al pulsar «Ejecutar») ----------
window.RITMO_SELF_TEST = async () => {
  if (!window.RITMO_PRUEBAS) await new Promise((ok, mal) => { const s = document.createElement('script'); s.src = `selftest.js?v=${RITMO_CFG.version}`; s.onload = ok; s.onerror = () => mal(new Error('No se pudo cargar selftest.js')); document.head.appendChild(s); });
  return window.RITMO_PRUEBAS();
};
$('#btn-run-selftest').addEventListener('click', async () => {
  const out = $('#selftest-output');
  out.innerHTML = '<div class="alert">Ejecutando…</div>';
  let results;
  try { results = await window.RITMO_SELF_TEST(); } catch (e) { out.innerHTML = `<div class="alert danger">${esc(e.message)}</div>`; return; }
  const ok = results.filter(r => r.pass).length;
  const fails = results.filter(r => !r.pass).map(r => r.name);
  out.innerHTML = fails.length === 0
    ? '<div class="alert ok"><strong>✅ ' + ok + '/' + results.length + ' pruebas aprobadas.</strong> Autodiagnóstico de Ritmo íntegro.</div>'
    : '<div class="alert danger"><strong>' + ok + '/' + results.length + ' aprobadas.</strong> Fallos: ' + esc(fails.join('; ')) + '</div>';
});

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
initTheme();
sincronizarAutomaticas();
sincronizarGuardiasEnDia();
renderActiveView();

// Lo que falta del arranque; lo llama vistas.js al final
function terminarArranque() {
  iniciarVistas();
  abrirEnlace();
  tick();
  setInterval(tick, 15000);
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { contarEnfoque(); return; }
    if (focusRunning) pantallaEncendida(true);
    recargar(); // mientras tanto otra app pudo guardar algo
    tick();
  });
}
''', 1)
d.save()

d = Doc("apps/ritmo/styles.css")
d.rep(r'''.m-g { font-size: 9px; font-weight: 800; color: var(--destructive); }
''', r'''.m-g { font-size: 9px; font-weight: 800; color: var(--destructive); }

/* =====================================================================
   v2.0 · Planificador de guardia (Semana, Guardias, Avances, hojas)
   Misma estética Base44: superficies, dorado, Crimson Pro + Commissioner
   ===================================================================== */
:root { --aviso: #8a5208; --vac: #176b4c; --vac-soft: rgba(35, 148, 106, 0.12); --guardia-txt: #a52424; }
:root.dark { --aviso: #f2a93b; --vac: #5ad0a4; --vac-soft: rgba(79, 199, 154, 0.14); --guardia-txt: #f58a8d; }

/* Tinta oscura sobre dorado, como en las demás apps (el blanco casi no se leía) */
.btn-primary, .apply-pill, .chip-btn.on, .dock-tab.active, .fab, .act-card.done .act-check { color: var(--primary-fg); }
.btn-primary:disabled { opacity: 0.5; cursor: default; }
a.icon-circle, a.btn-soft { text-decoration: none; }
.header-row { align-items: center; gap: 10px; }
.header-actions { gap: 6px; padding-top: 0; }
#hubLink { flex: none; }
.heading-row { margin-top: 2px; }
.heading-row h1, .target-title, .target-sub, .recent-date, .month-title { text-transform: none; }
.week-bar .today-pill { padding: 7px 11px; }
.wday { min-width: 0; }
.wd-rol.v { background: var(--vac-soft); color: var(--vac); }
/* Etiquetas chicas con contraste suficiente en los dos temas */
.wd-rol.g, .chip-dia.g, .m-g { color: var(--guardia-txt); }
.wd-rol.p, .act-rem-pill, .bar-col.is-today .bar-dow, .wday.today:not(.active) .wd-num { color: var(--accent-fg); }
.wd-dow { opacity: 1; }
.act-card.done { opacity: 0.82; }
.wd-dots { margin-top: auto; }
.section-btns { display: flex; gap: 6px; }
.solo-lector { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0; }
:focus-visible { outline: 2px solid var(--primary); outline-offset: 2px; }

/* Hoy */
.guardia-banner.is-vacaciones { border-color: color-mix(in srgb, var(--vac) 42%, transparent); background: var(--vac-soft); }
.guardia-banner-copy { flex: 1 1 200px; min-width: 0; }
.guardia-banner-btns { display: flex; gap: 6px; flex-wrap: wrap; }
.act-empalme { display: inline-block; margin-top: 5px; font-size: 11.5px; font-weight: 700; color: var(--aviso); }
.act-mover { padding: 7px 12px; }
.hueco {
  display: flex;
  align-items: center;
  gap: 8px;
  width: 100%;
  min-height: 40px;
  padding: 7px 14px;
  border: 1.5px dashed var(--border);
  border-radius: 16px;
  background: transparent;
  color: var(--muted-fg);
  font: inherit;
  font-size: 12.5px;
  font-weight: 600;
  text-align: left;
  cursor: pointer;
}
.hueco small { font-size: 11.5px; font-weight: 500; }
.hueco .ic { margin-left: auto; width: 15px; height: 15px; }
.hueco:active { border-color: var(--primary); color: var(--accent-fg); }
.day-pie { text-align: center; font-size: 12px; color: var(--muted-fg); }
details.hechas > summary { list-style: none; cursor: pointer; margin-bottom: 0; }
details.hechas > summary::-webkit-details-marker { display: none; }
details.hechas[open] > summary { margin-bottom: 10px; }
details.hechas > summary .section-count::after { content: "  ▾"; }
details.hechas[open] > summary .section-count::after { content: "  ▴"; }

/* Semana */
.sem-nav { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 10px; }
.sem-centro { display: flex; align-items: center; justify-content: center; flex-wrap: wrap; gap: 4px 10px; }
.sem-dias { display: grid; gap: 8px; }
.sem-eje { position: relative; height: 12px; margin: 0 70px 0 60px; font-size: 9.5px; font-weight: 600; color: var(--muted-fg); font-variant-numeric: tabular-nums; }
.sem-eje span { position: absolute; transform: translateX(-50%); }
.sem-dia {
  display: grid;
  grid-template-columns: 34px minmax(0, 1fr) 46px;
  align-items: center;
  gap: 12px;
  width: 100%;
  padding: 11px 12px;
  border-radius: 18px;
  color: var(--fg);
  font: inherit;
  text-align: left;
  cursor: pointer;
}
.sem-dia.hoy { border-color: var(--primary); }
.sem-fecha { display: grid; justify-items: center; line-height: 1.15; }
.sem-fecha b { font-size: 10px; font-weight: 700; color: var(--muted-fg); }
.sem-fecha span { font-family: var(--font-display); font-size: 19px; font-weight: 700; font-variant-numeric: tabular-nums; }
.sem-dia.hoy .sem-fecha span { color: var(--accent-fg); }
.sem-cuerpo { min-width: 0; display: grid; gap: 7px; }
.sem-tira { position: relative; display: block; height: 12px; border-radius: 6px; background: var(--muted); overflow: hidden; }
.sem-tira i { position: absolute; top: 2px; bottom: 2px; border-radius: 4px; }
.sem-tira i.ya { opacity: 0.38; }
.sem-tira i.t-guardia { top: 0; bottom: 0; border-radius: 0; background: color-mix(in srgb, var(--destructive) 26%, transparent); }
.sem-tira i.t-ahora { top: 0; bottom: 0; width: 2px; border-radius: 0; background: var(--fg); }
.sem-lista { font-size: 11.5px; color: var(--muted-fg); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.sem-total { text-align: right; line-height: 1.2; }
.sem-total b { display: block; font-size: 12.5px; font-weight: 700; font-variant-numeric: tabular-nums; }
.sem-total small { font-size: 11px; color: var(--muted-fg); font-variant-numeric: tabular-nums; }
.chip-dia { display: inline-block; margin-right: 6px; padding: 1px 7px; border-radius: 999px; font-style: normal; font-size: 10.5px; font-weight: 700; }
.chip-dia.g { background: var(--destructive-soft); color: var(--guardia-txt); }
.chip-dia.p { background: var(--accent); color: var(--accent-fg); }
.chip-dia.v { background: var(--vac-soft); color: var(--vac); }

/* Horas por categoría */
#semResumen { margin-top: 12px; padding: 16px 18px; }
.horas-barra { display: flex; gap: 2px; height: 12px; margin-top: 12px; border-radius: 6px; overflow: hidden; }
.horas-barra i { display: block; min-width: 3px; }
.horas-lista { list-style: none; margin: 12px 0 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px 18px; }
.horas-lista li { display: flex; align-items: center; gap: 7px; font-size: 12.5px; }
.horas-lista i { width: 9px; height: 9px; border-radius: 3px; flex: none; }
.horas-lista span { min-width: 0; overflow: hidden; text-overflow: ellipsis; color: var(--muted-fg); }
.horas-lista b { margin-left: auto; font-variant-numeric: tabular-nums; }
.horas-vacio { margin-top: 10px; font-size: 12.5px; line-height: 1.5; color: var(--muted-fg); }

/* Guardias */
.rol-hero { --nc: #b7862c; margin-bottom: 14px; }
.rol-hero.curso { --nc: #c8474b; }
.rol-hero-t { margin-top: 12px; font-family: var(--font-display); font-size: 23px; font-weight: 700; line-height: 1.15; letter-spacing: -0.02em; }
.rol-vacio { margin: 0 0 14px; padding: 28px 22px; }
.rol-vacio h2 { margin-top: 0; }
.mes-card { padding: 14px; }
.mes-card .month-grid-head { margin-top: 8px; }
.m-cell { min-height: 48px; font: inherit; font-size: 13px; font-weight: 700; font-variant-numeric: tabular-nums; background: transparent; }
.m-cell.is-guardia { background: var(--destructive-soft); border-color: color-mix(in srgb, var(--destructive) 55%, transparent); }
.m-cell.is-posguardia { background: var(--accent); }
.m-cell.is-vacaciones { background: var(--vac-soft); }
.m-cell.is-today { border-color: var(--primary); box-shadow: inset 0 0 0 1px var(--primary); }
.m-cell.is-posguardia .m-g { color: var(--accent-fg); }
.m-cell .m-dot { background: var(--muted-fg); }
.mes-leyenda { display: flex; flex-wrap: wrap; gap: 6px 14px; margin-top: 12px; font-size: 11px; color: var(--muted-fg); }
.mes-leyenda span { display: inline-flex; align-items: center; gap: 5px; }
.mes-leyenda i { width: 10px; height: 10px; border-radius: 4px; border: 1px solid var(--border); }
.mes-leyenda .ley-g { background: var(--destructive-soft); border-color: color-mix(in srgb, var(--destructive) 55%, transparent); }
.mes-leyenda .ley-p { background: var(--accent); }
.mes-leyenda .ley-v { background: var(--vac-soft); }
.mes-leyenda .ley-a { width: 5px; height: 5px; border: none; border-radius: 50%; background: var(--muted-fg); }
.mes-cuenta { margin-top: 10px; font-size: 12.5px; color: var(--muted-fg); }
.mes-cuenta b { color: var(--fg); }
.rol-lista { display: grid; gap: 12px; margin-top: 12px; }
.rol-card { padding: 14px 16px; }
.rol-card .section-head { margin-bottom: 4px; }
.rol-fila {
  display: flex;
  align-items: center;
  gap: 11px;
  width: 100%;
  min-height: 48px;
  padding: 8px 0;
  border: none;
  background: none;
  color: var(--fg);
  font: inherit;
  text-align: left;
}
button.rol-fila { cursor: pointer; }
.rol-fila + .rol-fila { border-top: 1px solid color-mix(in srgb, var(--border) 65%, transparent); }
.rol-fila > .ic { width: 16px; height: 16px; color: var(--muted-fg); }
.rol-fila-t { flex: 1; min-width: 0; display: block; }
.rol-fila-t b { display: block; font-size: 13.5px; font-weight: 600; }
.rol-fila-t small { display: block; margin-top: 1px; font-size: 11.5px; line-height: 1.4; color: var(--muted-fg); }
.rol-ico { width: 26px; flex: none; text-align: center; font-size: 17px; }
.rol-nota { font-size: 12px; line-height: 1.5; color: var(--muted-fg); }
.rol-btns { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.rol-acciones { justify-content: center; margin-top: 2px; }
.rol-switch { margin-top: 12px; }
.switch-row > span:first-child { min-width: 0; }
.switch-row .switch-title, .switch-row .switch-sub { display: block; }
label.switch-row { cursor: pointer; }
.opciones-lista { display: grid; gap: 8px; }
.opcion {
  display: flex;
  align-items: center;
  gap: 11px;
  width: 100%;
  min-height: 54px;
  padding: 9px 13px;
  border: 1px solid var(--border);
  border-radius: 16px;
  background: var(--bg);
  color: var(--fg);
  font: inherit;
  text-align: left;
  cursor: pointer;
}
.opcion:active { border-color: var(--primary); }

/* Hojas */
.entendi { min-height: 18px; margin-top: -5px; font-size: 12.5px; line-height: 1.45; color: var(--muted-fg); }
.entendi b { color: var(--accent-fg); font-weight: 700; }
.entendi:empty { display: none; }
.de-rutina .sin-rutina { display: none; }
.chips-row.cats { gap: 6px 5px; }
.cat-chip { padding: 6px 9px; font-size: 11.5px; }
.cat-chip.on { background: color-mix(in srgb, var(--c) 24%, var(--card)); border-color: var(--c); color: var(--fg); }
.dias-row { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 6px; }
.dia-btn { height: 40px; border: 1px solid var(--border); border-radius: 12px; background: var(--bg); color: var(--muted-fg); font: inherit; font-size: 13px; font-weight: 700; cursor: pointer; }
.dia-btn.on { background: var(--primary); border-color: var(--primary); color: var(--primary-fg); }
.mas-opciones { border: 1px solid var(--border); border-radius: 15px; background: var(--bg); }
.mas-opciones > summary { padding: 12px 13px; font-size: 13.5px; font-weight: 600; cursor: pointer; }
.mas-opciones > summary small { margin-left: 4px; font-size: 11.5px; font-weight: 500; color: var(--muted-fg); }
.mas-cuerpo { display: grid; gap: 14px; padding: 2px 13px 14px; }
.mas-opciones .input-field, .mas-opciones .eq-btn { background: var(--card); }
.modal-foot { position: sticky; bottom: calc(-22px - env(safe-area-inset-bottom)); z-index: 2; margin: 0 -20px; padding: 12px 20px calc(14px + env(safe-area-inset-bottom)); background: var(--card); border-top: 1px solid color-mix(in srgb, var(--border) 60%, transparent); }
.modal-form { padding-bottom: calc(22px + env(safe-area-inset-bottom)); }
.modal-form > .modal-foot:last-child { margin-bottom: calc(-22px - env(safe-area-inset-bottom)); bottom: 0; }
.acomodar-lista { display: grid; gap: 2px; }
.acomodar-fila { display: flex; align-items: center; gap: 12px; min-height: 50px; padding: 6px 0; cursor: pointer; }
.acomodar-fila + .acomodar-fila { border-top: 1px solid color-mix(in srgb, var(--border) 65%, transparent); }
.acomodar-fila input { width: 20px; height: 20px; flex: none; accent-color: var(--primary); }
.rutina-altas { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; margin-top: 12px; }
.rutina-altas .dashed-btn { margin-top: 0; padding: 12px 8px; }
.routine-btns { justify-content: flex-end; }
.routine-auto { display: inline-flex; align-items: center; gap: 5px; margin-right: auto; font-size: 11.5px; font-weight: 600; color: var(--accent-fg); }
.routine-auto .ic { width: 12px; height: 12px; color: inherit; }
.rut-items { display: grid; gap: 10px; }
.rut-item { margin: 0; padding: 10px; border: 1px solid var(--border); border-radius: 16px; display: grid; gap: 8px; min-width: 0; }
.rut-item .title-row { align-items: center; gap: 8px; }
.rut-item .emoji-box { width: 48px; }
.rut-item .trash-btn { flex: none; }
.rut-item-h { display: flex; gap: 10px; }
.rut-item-h label { flex: 1; min-width: 0; display: grid; gap: 4px; font-size: 12px; font-weight: 600; color: var(--muted-fg); }
.rut-item-h .input-field { flex: 1; min-width: 0; padding: 8px 10px; }

/* Bienvenida */
.bienv-pasos { display: flex; gap: 6px; }
.bienv-pasos i { flex: 1; height: 4px; border-radius: 2px; background: var(--border); }
.bienv-pasos i.on { background: var(--primary); }
.bienv-cuerpo { display: grid; gap: 14px; min-height: 190px; align-content: start; }
.chips-row.grandes .chip-btn { padding: 11px 16px; font-size: 13.5px; }
.bienv-ya { padding: 16px; border-radius: 16px; background: var(--accent); }
.bienv-ya b, .bienv-ya small { display: block; }
.bienv-ya small { margin-top: 3px; font-size: 12.5px; color: var(--muted-fg); }
.cuidar-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
.cuidar { display: grid; gap: 1px; padding: 12px; border: 1px solid var(--border); border-radius: 16px; background: var(--bg); color: var(--fg); font: inherit; text-align: left; cursor: pointer; }
.cuidar span { font-size: 20px; }
.cuidar b { margin-top: 4px; font-size: 13.5px; }
.cuidar small { font-size: 11.5px; line-height: 1.35; color: var(--muted-fg); }
.cuidar.on { border-color: var(--primary); background: var(--accent); }

/* Ajustes */
.ajustes-lista { border: 1px solid var(--border); border-radius: 18px; }
.ajustes-lista .settings-copy { flex: 1 1 180px; min-width: 0; }
.ajustes-lista .settings-copy small { line-height: 1.45; }
.ajustes-lista .aj-meta:empty { display: none; }
.horario-dia { display: flex; align-items: center; gap: 8px; font-size: 12px; color: var(--muted-fg); }
.ajustes-grupo { display: grid; gap: 10px; }
.ajustes-grupo .section-head { margin-bottom: 0; }
.ajustes-grupo .modal-desc { margin-top: 0; }
.scene-name { display: block; }
.selftest-output { margin-top: 0; }
.selftest-output:empty { display: none; }

/* Avances */
.stat-nota { margin-top: 1px; font-size: 10.5px; color: var(--muted-fg); }
.stat-label { letter-spacing: 0.04em; }
.habitos-list { display: grid; margin-top: 6px; }
.habito { display: flex; align-items: center; gap: 11px; width: 100%; padding: 10px 0; border: none; background: none; color: var(--fg); font: inherit; text-align: left; cursor: pointer; }
.habito + .habito { border-top: 1px solid color-mix(in srgb, var(--border) 65%, transparent); }
.habito-ico { width: 34px; height: 34px; flex: none; display: grid; place-items: center; border-radius: 11px; background: color-mix(in srgb, var(--c) 18%, transparent); font-size: 16px; }
.habito-c { flex: 1; min-width: 0; }
.habito-c b { display: block; font-size: 13.5px; font-weight: 600; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.habito-c small { display: block; font-size: 11px; color: var(--muted-fg); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.habito-puntos { display: flex; gap: 4px; margin-top: 6px; }
.habito-puntos i { width: 9px; height: 9px; border-radius: 50%; background: var(--muted); box-shadow: inset 0 0 0 1px var(--border); }
.habito-puntos i.si { background: var(--c); box-shadow: none; }
.habito-puntos i.hoy { background: transparent; box-shadow: inset 0 0 0 1.5px var(--c); }
.habito-n { flex: none; text-align: right; }
.habito-n b { display: block; font-family: var(--font-display); font-size: 17px; font-variant-numeric: tabular-nums; }
.habito-n small { font-size: 11px; color: var(--muted-fg); }
.calor-mapa { display: flex; gap: 4px; margin-top: 8px; }
.calor-dias, .calor-sem { display: grid; grid-template-rows: repeat(7, 1fr); gap: 4px; }
.calor-sem { flex: 1; min-width: 0; }
.calor-dias { width: 12px; font-size: 9.5px; font-weight: 600; color: var(--muted-fg); align-items: center; }
.calor-d { display: block; width: 100%; aspect-ratio: 1; max-height: 34px; padding: 0; border: none; border-radius: 6px; background: var(--muted); cursor: pointer; }
.calor-d.futuro { background: transparent; box-shadow: inset 0 0 0 1px var(--border); opacity: 0.5; cursor: default; }
.calor-d.n1, .calor-leyenda .n1 { background: color-mix(in srgb, var(--primary) 26%, var(--muted)); }
.calor-d.n2, .calor-leyenda .n2 { background: color-mix(in srgb, var(--primary) 50%, var(--muted)); }
.calor-d.n3, .calor-leyenda .n3 { background: color-mix(in srgb, var(--primary) 76%, var(--muted)); }
.calor-d.n4, .calor-leyenda .n4 { background: var(--primary); }
.calor-d.g { box-shadow: inset 0 0 0 2px color-mix(in srgb, var(--destructive) 70%, transparent); }
.calor-d.hoy { outline: 1.5px solid var(--fg); outline-offset: 1px; }
.calor-d.sel { transform: scale(1.12); outline: 2px solid var(--primary); outline-offset: 1px; }
.calor-leyenda { display: flex; align-items: center; gap: 4px; margin-top: 10px; font-size: 10.5px; color: var(--muted-fg); }
.calor-leyenda > i { width: 11px; height: 11px; border-radius: 3px; background: var(--muted); }
.calor-leyenda span:first-child { margin-right: 3px; }
.cal-gua { display: inline-flex; align-items: center; gap: 5px; margin-left: auto; }
.cal-gua i { width: 11px; height: 11px; border-radius: 3px; box-shadow: inset 0 0 0 2px color-mix(in srgb, var(--destructive) 70%, transparent); }
.detalle-dias > summary { font-size: 13px; font-weight: 600; cursor: pointer; }
.detalle-dias[open] > summary { margin-bottom: 14px; }

/* Enfoque */
.focus-modos { justify-content: center; margin-top: 16px; }
.focus-overlay.en-descanso { --fc: #3FBFA0; }
.btn-focus-main { min-width: 0; }

/* Aviso con «Deshacer» */
.toast { display: flex; align-items: center; gap: 12px; max-width: calc(100vw - 32px); white-space: normal; text-align: left; line-height: 1.35; }
.toast.show.con-boton { pointer-events: auto; padding-right: 8px; }
.toast-btn { flex: none; border: none; border-radius: 999px; padding: 7px 13px; background: var(--primary); color: var(--primary-fg); font: inherit; font-weight: 700; cursor: pointer; }

/* iPhone: con letra menor de 16 px, Safari acerca la pantalla al tocar un campo */
@media (pointer: coarse) {
  .input-field, .emoji-box, .date-pill-input, .rut-item-h .input-field { font-size: 16px; }
}
input[type="date"].input-field, input[type="time"].input-field { -webkit-appearance: none; appearance: none; min-width: 0; min-height: 45px; text-align: left; }
input[type="date"]::-webkit-date-and-time-value, input[type="time"]::-webkit-date-and-time-value { text-align: left; }

@media (max-width: 359.98px) {
  .heading-row h1 { font-size: 24px; }
  .sem-dia { grid-template-columns: 30px minmax(0, 1fr) 42px; gap: 9px; }
  .sem-eje { margin: 0 63px 0 51px; }
}
/* En pantallas táctiles el «hover» se queda pegado después de tocar: una ficha apagada parecía encendida */
@media (hover: none) {
  .chip-btn:not(.on):hover { color: var(--muted-fg); border-color: var(--border); }
  .dock-tab:not(.active):hover, .week-chevron:hover { color: var(--muted-fg); background: transparent; }
  .btn-soft:hover { background: var(--muted); color: var(--fg); }
  .btn-ghost:hover { background: transparent; color: var(--muted-fg); }
  .dashed-btn:hover { border-color: var(--border); background: color-mix(in srgb, var(--muted) 42%, transparent); color: var(--fg); }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
''', 1)
d.save()

d = Doc("apps/ritmo/sw.js")
d.rep(r'''const CACHE = 'ritmo-v1.4';
const ASSETS = ['./', 'index.html', 'styles.css', 'app.js', 'manifest.json', 'icon.svg', 'icon-192.png', 'icon-512.png', '../../core/ra-ds-1.0.css', '../../fonts/crimson-pro.woff2', '../../fonts/commissioner.woff2', '../../core/ra-ritmo-1.0.js'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)));
''', r'''// sw.js — Service Worker de Ritmo v2.0 (residentassist.app/apps/ritmo/)
// Ritmo son varios archivos y nunca debe mezclar uno nuevo con uno viejo: la instalación baja el juego completo (con ?v=<versión>)
// y lo propio ya no cambia dentro de esa caché. Lo que se ve sin internet es siempre ese juego completo.
const CACHE = 'ritmo-v2.0';
const V = '?v=2.0';
const ASSETS = ['./', 'index.html', 'styles.css' + V, 'motor.js' + V, 'app.js' + V, 'vistas.js' + V, 'selftest.js' + V, 'manifest.json', 'icon.svg', 'icon-192.png', 'icon-512.png', '../../core/ra-ds-1.0.css', '../../fonts/crimson-pro.woff2', '../../fonts/commissioner.woff2', '../../core/ra-ritmo-1.0.js?v=1.0.1'];

self.addEventListener('install', e => {
  // cache: 'reload' = directo del servidor, sin lo que el navegador tenga guardado de la versión anterior
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS.map(a => new Request(a, { cache: 'reload' })))));
''', 1)
d.rep(r'''
self.addEventListener('fetch', e => {
''', r'''
const conLimite = (req, ms) => {
  const c = new AbortController(), t = setTimeout(() => c.abort(), ms);
  return fetch(req, { signal: c.signal }).finally(() => clearTimeout(t));
};

self.addEventListener('fetch', e => {
''', 1)
d.rep(r'''  e.respondWith(
    fetch(e.request)
      .then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(e.request, copy));
        }
        return res;
      })
      .catch(() => caches.match(e.request))
  );
''', r'''  e.respondWith(caches.open(CACHE).then(async cache => {
    if (e.request.mode === 'navigate') {
      // La página: primero la red, pero con mala señal (sótanos, elevadores) no espera más de 2.5 s. No se guarda: si la red se
      // corta antes de bajar los demás archivos de una versión nueva, sin internet abre el juego completo anterior.
      try { return await conLimite(e.request, 2500); }
      catch { return (await cache.match('./')) || Response.error(); }
    }
    const guardado = await cache.match(e.request);
    if (!guardado) return fetch(e.request);
    // Lo compartido (/core/ y /fonts/) sale de la caché y se refresca detrás, como en las demás apps; lo propio no se refresca
    if (!url.pathname.includes('/apps/ritmo/')) {
      e.waitUntil(fetch(e.request).then(r => (r && r.ok && r.type === 'basic' ? cache.put(e.request, r) : null)).catch(() => null));
    }
    return guardado;
  }));
''', 1)
d.save()

d = Doc("apps/ritmo/manifest.json")
d.rep(r'''  "description": "Mi día visual y mi casa en un solo lugar",
''', r'''  "description": "El planificador de guardia: tu día, tu semana y tu rol en un solo lugar",
''', 1)
d.rep(r'''    { "src": "icon.svg", "sizes": "any", "type": "image/svg+xml" }
''', r'''    { "src": "icon.svg", "sizes": "any", "type": "image/svg+xml" }
  ],
  "shortcuts": [
    { "name": "Nueva actividad", "url": "./#nueva" },
    { "name": "Mis guardias", "url": "./#guardias" },
    { "name": "Mi semana", "url": "./#semana" }
''', 1)
d.save()

d = Doc("apps/ritmo/README.md")
d.rep(r'''# 🟣 Ritmo v1.0

Planificador visual del día (estilo Tiimo) + control de escenas de casa inteligente.
Vive en `residentassist.app/apps/ritmo/` (parte de Resident Assist); sin datos clínicos, diseño propio de Ritmo (no Base44).

## Qué incluye
- Línea de tiempo del día con colores, emojis y una tarjeta de "Ahora / Siguiente".
- Barra de progreso en la actividad en curso.
- Actividades que se repiten: diario, lunes a viernes o semanal.
- Pasos (checklist) dentro de cada actividad.
- Pestaña **Casa**: escenas que llaman a un webhook (Home Assistant, IFTTT…).
- Una escena se puede **enlazar a una actividad** y se activa sola cuando empieza (con la app abierta).
- Aviso cuando empieza una actividad (con la app abierta o en segundo plano reciente).
- Modo oscuro automático, funciona sin internet y se puede instalar en el teléfono.
- Exportar e importar respaldo en JSON.

## Probar en tu computadora
```bash
cd residentassist
python -m http.server 8111
# abre http://localhost:8111/apps/ritmo/
```

## Dónde vive
Publicado junto con las demás apps de Resident Assist: `https://residentassist.app/apps/ritmo/`.
Abre esa URL en Chrome (Android) o Safari (iPhone) → "Agregar a pantalla de inicio".

## Conectar Home Assistant
1. En Home Assistant: Configuración → Automatizaciones → Nueva.
2. Disparador: **Webhook**. Copia el ID (por ejemplo `modo_estudio`).
   En las opciones del webhook, activa POST y desactiva "Solo red local" si vas a usarlo fuera de casa.
3. Acción: lo que quieras (encender luces al 80 %, apagar la TV, etc.).
4. En Ritmo → Casa → ✎ en la escena → pega la URL:
   `https://TU-DIRECCION/api/webhook/modo_estudio`

⚠️ Como Ritmo vive en HTTPS, la URL de Home Assistant también debe ser **HTTPS**
(Nabu Casa o un Cloudflare Tunnel). Una dirección `http://192.168...` será bloqueada por el navegador.

## Próximas fases
2. Temporizador visual en anillo y modo enfoque
3. Notificaciones aunque la app esté cerrada (Push con Cloudflare Worker)
4. Plantillas de guardia y posguardia
5. Planificador con IA (Gemini vía Worker)
6. Estado en vivo de los dispositivos (sensores, luces) dentro de la app
''', r'''# Ritmo v2.0

El planificador de guardia de Resident Assist: tu día, tu semana, tu rol, tus rutinas y tus avances. Funciona sin internet, no usa IA ni manda datos a ningún lado, y no guarda datos de pacientes.
Vive en `residentassist.app/apps/ritmo/`.

## Qué hace
- **Hoy:** lo que va ahora, lo que quedó pendiente, lo que sigue con tus ratos libres y empalmes, lo que no tiene hora y lo hecho. «Acomodar» reparte los pendientes en tus ratos libres; «Mover» cambia solo ese día.
- **Captura rápida:** escribe o dicta «Estudiar sepsis mañana 8 pm 45 min» o «Gym lunes, miércoles y viernes 18:30 cuando no tenga guardia» y la hoja se llena sola.
- **Semana:** mapa de 5 a 24 h por día, con la guardia de fondo, y en qué se van tus horas.
- **Guardias:** tu rol (el que comparten las especialidades en `ra_v1_rol`, o el de TyO, que se lee tal cual), otra guardia, vacaciones, cambios de un día, conteo del mes, compartir y `.ics`.
- **Rutinas:** se crean y se editan; pueden ponerse solas en guardia, posguardia o días sin guardia.
- **Avances:** lo que se repite con su racha, 12 semanas, horas cumplidas por tema y tiempo de enfoque.
- **Enfoque:** continuo o en ciclos de 25/5 y 50/10, con la pantalla encendida.
- Todo cambio importante deja 7 segundos para «Deshacer».

## Archivos
| Archivo | Qué es |
|---|---|
| `motor.js` | La lógica sin pantalla (captura en español, huecos, acomodo, hábitos, ciclos). Pruebas: `node --test pruebas/ritmo-motor.test.cjs` |
| `vistas.js` | Semana, Guardias, Avances, Ajustes y las hojas |
| `app.js` | Estado, Hoy, Rutinas, Enfoque, avisos y arranque |
| `selftest.js` | Autodiagnóstico (se carga al pulsar «Ejecutar» en Ajustes) |
| `../../core/ra-ritmo-1.0.js` | Rol, qué toca cada día, avisos e `.ics`, compartido con el Hub y las 21 apps. Pruebas: `pruebas/ra-ritmo.test.cjs` |

Los archivos propios se piden con `?v=<versión>`; al subir versión se cambia en `index.html`, en `sw.js` y en `RITMO_CFG`.

## Datos en el teléfono (`ra_v1_ritmo_*`)
- `acts`: actividades. Campos nuevos en v2.0, todos opcionales: `cat` (hospital, estudio, ejercicio, comida, descanso, pendiente, personal), `repeat: "dias"` con `dias` (0 = domingo) y `"mensual"`, `hasta`, `solo` (guardia, posguardia, libre) y `mov` (hora de un solo día).
- `marks`, `templates` (con `auto`), `scenes`, `fired`, `soundOn`: como en v1.
- `guardias`: `{ guardias, vacaciones, cambios }` con la misma forma que el rol de TyO. `rol_fuente`: `"tyo"` si el médico eligió ese rol. `ajustes`. `enfoque`: segundos por día y categoría.
- El rol principal se guarda en `ra_v1_rol`, que comparten las especialidades. `tyo_rol_v60` nunca se escribe desde aquí.

## Enlaces directos
`#semana`, `#guardias`, `#rutinas`, `#avances`, `#dia=2026-12-25` y `#nueva=Estudiar sepsis mañana 8 pm` (llena la hoja; guardar lo decide el médico). Con este último, un atajo del iPhone con «Dictar texto» → «Abrir URL» agrega actividades por voz.

## Atajos del iPhone
En Ajustes, cada atajo guarda el nombre de uno de la app Atajos y lo corre con un toque (`shortcuts://run-shortcut`). Sustituyen a las escenas por webhook de v1, que dejaron de funcionar con el cierre de seguridad de diciembre de 2026 (la página no se conecta a otros sitios); la dirección guardada no se borra.

## Avisos
Suenan con la app abierta. Para que el teléfono avise siempre, «Pasar a mi calendario» exporta un `.ics` para Apple o Google Calendar.
''', 1)
d.save()

# ---------- Hub: tarjeta de Ritmo ----------
h = Doc("index.html")
h.rep('''          version: "v1.4",
          status: "live",
          group: "spec",
          href: "./apps/ritmo/",
          icon: "./apps/ritmo/icon.svg",
          desc: "Planificador visual del día, calendario mensual, rol de guardias, recordatorios con enlace a apps, exportación .ics y escenas de casa inteligente; sin datos clínicos.",
          tags: ["Calendario · .ics", "Guardias · Recordatorios", "21 pruebas"],
          keywords: ["ritmo", "planificador", "rutina", "calendario", "ics", "recordatorio", "notificacion", "guardia", "escenas", "casa inteligente", "home assistant", "webhook", "checklist"]
''', '''          version: "v2.0",
          status: "live",
          group: "spec",
          href: "./apps/ritmo/",
          icon: "./apps/ritmo/icon.svg",
          desc: "El planificador de guardia: tu día escrito o dictado, tu semana, tu rol con vacaciones y cambios (también el de TyO), rutinas que se ponen solas, avances y enfoque; sin datos clínicos.",
          tags: ["Guardias · Semana", "Rutinas · Avances", "48 pruebas"],
          keywords: ["ritmo", "planificador", "agenda", "semana", "rutina", "habitos", "calendario", "ics", "recordatorio", "notificacion", "guardia", "rol", "vacaciones", "cambio de guardia", "enfoque", "pomodoro", "atajos", "checklist"]
''', 1)
h.save()

# ---------- Pruebas ----------
e = Doc("pruebas/e2e_ra.cjs")
e.rep("  // Ritmo v1.1: calendario mensual, badge guardia desde ra_v1_rol, enlace a MG y 18/18 pruebas\n",
      "  // Ritmo v2.0: rol compartido, enlace a MG, calendario de Guardias y 48/48 pruebas (lo demás, en e2e_ritmo_v20.cjs)\n", 1)
e.rep('''  await ritmo.click('#monthCalBtn');
  await ritmo.waitForSelector('#monthDialog[open] [data-pick-day]', { timeout: 4000 });
  await ritmo.click('#closeMonth');
  ok('Ritmo v1.4 abre con caches ritmo-v1.4, lee MG/Rol y pasa 21/21 pruebas', /Ritmo/.test(r.title) && r.cacheName === 'ritmo-v1.4' && r.self === '21/21' && /Repasar/.test(r.actsTxt), JSON.stringify(r));
''', '''  await ritmo.click('.dock-tab[data-view="viewGuardias"]');
  await ritmo.waitForSelector('#viewGuardias.active #monthGrid [data-pick-day]', { timeout: 4000 });
  await ritmo.click('.dock-tab[data-view="viewDay"]');
  ok('Ritmo v2.0 abre con caches ritmo-v2.0, lee MG/Rol y pasa 48/48 pruebas', /Ritmo/.test(r.title) && r.cacheName === 'ritmo-v2.0' && r.self === '48/48' && /Repasar/.test(r.actsTxt), JSON.stringify(r));
''', 1)
e.rep("'tyo-assist-v83', 'ritmo-v1.4']", "'tyo-assist-v83', 'ritmo-v2.0']", 1)
e.save()

l = Doc("pruebas/LEEME.md")
ANCLA_L = "- `e2e_receta_fecha_hc.cjs` (22 dic 2026)"
l.rep(ANCLA_L, "- `ritmo-motor.test.cjs`, `ritmo-sw.test.cjs` y `e2e_ritmo_v20.cjs` (22 dic 2026): Ritmo v2.0. El primero prueba sin navegador la captura rápida en español (unas 60 frases), los ratos libres, el acomodo del día, los hábitos y los ciclos de enfoque; el segundo vigila que sus archivos nunca se mezclen entre versiones ni falte uno sin internet; el tercero lo usa como el médico a 390 px con reloj simulado: armar la semana, rol de TyO, captura, pendientes, guardias, rutinas, enfoque, datos de v1.4, sin internet y pantallas de 320 px (menos de 1 min; también con `RA_BROWSER=webkit`).\n" + ANCLA_L, 1)
l.save()

p = Doc("pruebas/fixtures/rendimiento-presupuesto.json")
i = p.txt.rindex('    "ritmo": {\n')
assert p.txt.count('    "ritmo": {\n      "kb": 335,\n') == 1 and p.txt.index('    "ritmo": {\n      "kb": 335,\n') == i
p.rep('    "ritmo": {\n      "kb": 335,\n', '    "ritmo": {\n      "kb": 503,\n', 1)  # 402 KB + 25 %: v2.0 hace mucho más; los límites de LCP y bloqueo no cambian
p.save()

# ---------- Documentos ----------
r = Doc("README.md")
i, j = r.txt.index("    ├── ritmo/ Ritmo v1.1 ("), 0
j = r.txt.index("\n", i)
r.txt = r.txt[:i] + "    ├── ritmo/ Ritmo v2.0 (48 pruebas; el planificador de guardia: Hoy con captura escrita o dictada, Semana, Guardias con vacaciones y cambios, Rutinas automáticas, Avances y enfoque; `motor.js`, `app.js`, `vistas.js` y `core/ra-ritmo-1.0.js`)" + r.txt[j:]
r.save()

c = Doc("CLAUDE.md")
i = c.txt.index("| ritmo | Ritmo | v1.4 | 21 | F (")
j = c.txt.index("\n", i)
c.txt = c.txt[:i] + "| ritmo | Ritmo | v2.0 | 48 | F (propia; el planificador de guardia, con 5 pestañas [Hoy, Semana, Guardias, Rutinas, Avances] y Ajustes; autodiagnóstico aparte en `selftest.js`; `motor.js` = lógica sin pantalla con pruebas propias [captura rápida en español «Estudiar sepsis mañana 8 pm 45 min», ratos libres, empalmes, acomodar pendientes, rachas, ciclos de enfoque], `app.js` pinta Hoy y `vistas.js` lo demás; los archivos se piden con `?v=<versión>`; rol de `ra_v1_rol` o el de TyO `tyo_rol_v60` [solo lectura] con vacaciones, cambios de un día y otra guardia vía `core/ra-ritmo-1.0.js` [RARitmo 1.0.1]; actividades y rutinas que siguen al rol [`solo`, `auto`]; «Deshacer»; `.ics`; enlaces `#guardias`, `#semana`, `#nueva=texto`; atajos del iPhone en lugar de webhooks; no clínica; con nombre para lector de pantalla) |" + c.txt[j:]
c.rep("Los alias (`pattern`/`anchor`, `freq`/`start`) se escriben además.\n", "Los alias (`pattern`/`anchor`, `freq`/`start`) se escriben además. Vacaciones, cambios de un día y otras guardias van en `ra_v1_ritmo_guardias` (Ritmo) o dentro de `tyo_rol_v60` (TyO); quien lea el rol usa `RARitmo.guardiaState`, que ya los toma en cuenta.\n", 1)
c.rep("Ritmo no maneja datos clínicos (planificador + escenas de casa).", "Ritmo no maneja datos clínicos (planificador).", 1)
c.save()

g = Doc(".claude/rules/apps.md")
ANCLA_G = "  - **tyo:** la fuente vigente es"
g.rep(ANCLA_G, "  - **ritmo:** varios archivos: `motor.js` (lógica pura), `app.js` (estado, Hoy, Rutinas, Enfoque), `vistas.js` (lo demás), `selftest.js` (`window.RITMO_PRUEBAS`, con `aislado(datos, fn)` para no tocar lo del médico). `RITMO_CFG`; al subir versión cambia también el `?v=` en `index.html` y en `sw.js`. Lo que se ve en otras apps (qué toca cada día, rol, avisos, `.ics`) vive en `core/ra-ritmo-1.0.js`.\n" + ANCLA_G, 1)
g.save()

# El plan tiene renglones con saltos distintos: se edita por bytes
f = os.path.join(ROOT, "docs/Resident-Assist-plan.md")
b = io.open(f, "rb").read()
i = b.index("| Ritmo | `apps/ritmo/` | v1.1 (18 pruebas)".encode("utf-8"))
j = b.index(b"\r\n", i)
b = b[:i] + "| Ritmo | `apps/ritmo/` | v2.0 (48 pruebas, caché `ritmo-v2.0`): el planificador de guardia. Hoy, Semana, Guardias, Rutinas y Avances; captura escrita o dictada, rol propio o el de TyO con vacaciones y cambios, rutinas que siguen al rol y enfoque por ciclos. Núcleo `core/ra-ritmo-1.0.js` (RARitmo 1.0.1) |".encode("utf-8") + b[j:]
io.open(f, "wb").write(b)
print("ok docs/Resident-Assist-plan.md")
