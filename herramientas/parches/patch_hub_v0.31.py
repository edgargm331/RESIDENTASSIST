# -*- coding: utf-8 -*-
"""Hub v0.31 · Bloque 1 del Pulido Final (fila 124, 14 dic 2026).

1. Hub v0.31 (index.html + sw.js): bienvenida médica compacta en 30 s (#hub-welcome-bar + #modal-welcome)
   para configurar nombre, cédula, especialidad favorita (#1 en «Tus apps») y hospital sin escribir
   en localStorage ni abrir overlays en arranque frío, conservando altura <= 1100 px en 390 px.
2. inicio/index.html (v0.30), diagnostico/index.html, core/ra-plans-1.0.js y acceso/index.html:
   lenguaje médico claro sin jerga técnica (OTP, TOTP, Passkey, E2EE, zero-knowledge, AES-GCM, RAG, PII),
   cifras ENARM actualizadas a 1,708 reactivos aprobados (fila 124), Pase Temporada $899 aún oculto
   (fila 123 paso 2) y aviso amable en /acceso/ si el correo está en pausa (sin error técnico 503).
3. Pruebas E2E alineadas (e2e_hub_v029.cjs, e2e_ra.cjs, e2e_inicio_acceso_planes.cjs).

Uso:  python herramientas/parches/patch_hub_v0.31.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want

# ---------------------------------------------------------------- index.html
if want("index.html"):
    d = Doc("index.html")
    d.rep('<span class="ver-pill">v0.30</span></h1>', '<span class="ver-pill">v0.31</span></h1>', 1)
    d.rep('color:var(--gold-text)">v0.30</span></div>', 'color:var(--gold-text)">v0.31</span></div>', 1)

    d.rep(
        '    .ra-tab .cie-pill-dot, .hbtn#btn-cie10 .ic { display: none; }\n'
        '    @media (max-width: 859.98px) {',
        '    .ra-tab .cie-pill-dot, .hbtn#btn-cie10 .ic { display: none; }\n'
        '    .hub-welcome-bar {\n'
        '      display: flex; align-items: center; justify-content: space-between; gap: 10px;\n'
        '      padding: 8px 12px; margin: 0 0 12px; border-radius: 14px;\n'
        '      border: 1px solid var(--gold-line); background: var(--gold-soft);\n'
        '    }\n'
        '    .hub-welcome-bar.hidden { display: none; }\n'
        '    .hub-welcome-txt { font-size: 13px; color: var(--text); font-weight: 600; min-width: 0; }\n'
        '    .hub-welcome-txt small { display: block; font-size: 11.5px; font-weight: 400; color: var(--text-2); }\n'
        '    .hub-welcome-act { display: flex; align-items: center; gap: 6px; flex: none; }\n'
        '    @media (max-width: 859.98px) {\n'
        '      body.ra-tabs .ra-greet { margin-bottom: 10px; }\n'
        '      body.ra-tabs .hub-welcome-bar { padding: 7px 10px; margin: 0 0 10px; }\n'
        '      body.ra-tabs .hub-welcome-txt small { display: none; }\n'
        '      body.ra-tabs .hub-welcome-bar .btn { min-height: 32px; padding: 0 10px; font-size: 12px; }\n'
        '    }\n'
        '    @media (max-width: 859.98px) {',
        1,
    )

    d.rep(
        '      <div class="ra-greet" id="ra-greet">\n'
        '        <h2 class="ra-greet-h" id="ra-greet-h">Hola</h2>\n'
        '        <div class="ra-greet-sub"><span id="ra-greet-date"></span><span class="ra-dot-ok" aria-hidden="true"></span><span>Offline · datos solo en tu teléfono</span></div>\n'
        '      </div>',
        '      <div class="ra-greet" id="ra-greet">\n'
        '        <h2 class="ra-greet-h" id="ra-greet-h">Hola</h2>\n'
        '        <div class="ra-greet-sub"><span id="ra-greet-date"></span><span class="ra-dot-ok" aria-hidden="true"></span><span>Offline · datos solo en tu teléfono</span></div>\n'
        '      </div>\n'
        '      <div class="hub-welcome-bar hidden" id="hub-welcome-bar">\n'
        '        <div class="hub-welcome-txt">Perfil médico en 30 s<small>Guarda tu nombre, cédula y especialidad favorita solo en este dispositivo.</small></div>\n'
        '        <div class="hub-welcome-act">\n'
        '          <button type="button" class="btn btn-primary btn-sm" id="btn-welcome-open">Configurar</button>\n'
        '          <button type="button" class="btn btn-secondary btn-sm" id="btn-welcome-skip">Saltar</button>\n'
        '        </div>\n'
        '      </div>',
        1,
    )

    d.rep(
        '  <!-- MODAL AJUSTES GLOBALES COMPARTIDOS -->',
        '''  <!-- MODAL BIENVENIDA EN 30 SEGUNDOS (Hub v0.31) -->
  <div class="modal-backdrop" id="modal-welcome">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="welcome-title">
      <div class="modal-grab"></div>
      <div class="modal-head">
        <h3 id="welcome-title">Tu perfil para guardia (30 s)</h3>
        <button type="button" class="hbtn hbtn-round" id="btn-close-welcome" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="cfg-help">Se guarda solo en tu teléfono para llenar tus notas y recetas automáticamente.</p>
      <div class="modal-section" style="border-top:0;margin-top:0;padding-top:4px">
        <label class="field">Nombre completo<input type="text" id="w-med-nombre" placeholder="Dr(a). Nombre y Apellidos" autocomplete="name" /></label>
        <div class="grid-2">
          <label class="field">Cédula profesional (opcional)<input type="text" id="w-med-cedula" inputmode="numeric" placeholder="12345678" /></label>
          <label class="field">Especialidad favorita
            <select id="w-med-esp">
              <option value="mg">Medicina General</option>
              <option value="tyo">Traumatología y Ortopedia</option>
              <option value="urg">Urgencias</option>
              <option value="mi">Medicina Interna</option>
              <option value="cx">Cirugía General</option>
              <option value="gyo">Ginecología y Obstetricia</option>
              <option value="pedi">Pediatría</option>
              <option value="anest">Anestesiología</option>
              <option value="uci">Medicina Crítica / UCI</option>
              <option value="geri">Geriatría</option>
              <option value="psiq">Psiquiatría</option>
              <option value="orl">Otorrinolaringología</option>
              <option value="oftalmo">Oftalmología</option>
              <option value="derma">Dermatología</option>
              <option value="radio">Radiología</option>
              <option value="receta">Consultorio / Recetario</option>
              <option value="enarm">Preparación ENARM</option>
            </select>
          </label>
        </div>
        <label class="field">Hospital o unidad médica (opcional)<input type="text" id="w-med-unidad" placeholder="Hospital o consultorio" /></label>
        <div class="btn-row">
          <button type="button" class="btn btn-primary btn-sm" id="btn-welcome-save">Guardar y entrar a guardia</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-welcome-modal-skip">Saltar e ir directo a guardia</button>
        </div>
      </div>
    </div>
  </div>

  <!-- MODAL AJUSTES GLOBALES COMPARTIDOS -->''',
        1,
    )

    d.rep(
        '''      $("btn-save-med").addEventListener("click", () => {
        MED_SYNC.forEach(([id, raKey, tyoKey]) => {
          const val = $(id).value.trim();
          safeSetItem(K(raKey), val); safeSetItem(tyoKey, val);
        });
        updateProfileStat();
        showToast("Perfil médico guardado y sincronizado con todas las apps.");
      });''',
        '''      function refreshWelcomeBar() {
        const bar = $("hub-welcome-bar");
        if (!bar) return;
        let nom = "", skip = "";
        try {
          nom = (localStorage.getItem(K("med_nombre")) || localStorage.getItem("tyo_medico") || "").trim();
          skip = localStorage.getItem(K("hub_welcome_skip")) || "";
        } catch {}
        bar.classList.toggle("hidden", !!nom || skip === "1");
      }
      function openWelcomeModal() {
        const m = $("modal-welcome");
        if (!m) return;
        if ($("w-med-nombre")) $("w-med-nombre").value = localStorage.getItem(K("med_nombre")) || localStorage.getItem("tyo_medico") || "";
        if ($("w-med-cedula")) $("w-med-cedula").value = localStorage.getItem(K("med_cedula")) || localStorage.getItem("tyo_cedula") || "";
        if ($("w-med-unidad")) $("w-med-unidad").value = localStorage.getItem(K("med_unidad")) || localStorage.getItem("tyo_unidad") || "";
        const sel = $("w-med-esp");
        if (sel) {
          const favs = getFavs();
          const hit = favs.find((id) => Array.from(sel.options).some((o) => o.value === id));
          sel.value = hit || "mg";
        }
        m.classList.add("open");
        setTimeout(() => { try { $("w-med-nombre").focus(); } catch {} }, 60);
      }
      function skipWelcome() {
        safeSetItem(K("hub_welcome_skip"), "1");
        if ($("modal-welcome")) $("modal-welcome").classList.remove("open");
        refreshWelcomeBar();
      }
      if ($("btn-welcome-open")) $("btn-welcome-open").addEventListener("click", openWelcomeModal);
      if ($("btn-close-welcome")) $("btn-close-welcome").addEventListener("click", () => $("modal-welcome").classList.remove("open"));
      if ($("modal-welcome")) $("modal-welcome").addEventListener("click", (e) => { if (e.target === $("modal-welcome")) $("modal-welcome").classList.remove("open"); });
      if ($("btn-welcome-skip")) $("btn-welcome-skip").addEventListener("click", skipWelcome);
      if ($("btn-welcome-modal-skip")) $("btn-welcome-modal-skip").addEventListener("click", skipWelcome);
      if ($("btn-welcome-save")) {
        $("btn-welcome-save").addEventListener("click", () => {
          const nom = ($("w-med-nombre") && $("w-med-nombre").value.trim()) || "";
          if (!nom) {
            showToast("Escribe tu nombre o toca «Saltar e ir directo a guardia».");
            try { $("w-med-nombre").focus(); } catch {}
            return;
          }
          const ced = ($("w-med-cedula") && $("w-med-cedula").value.trim()) || "";
          const uni = ($("w-med-unidad") && $("w-med-unidad").value.trim()) || "";
          const sel = $("w-med-esp");
          const espId = (sel && sel.value) || "mg";
          const espLbl = sel && sel.selectedIndex >= 0 ? sel.options[sel.selectedIndex].textContent.trim() : "";
          safeSetItem(K("med_nombre"), nom); safeSetItem("tyo_medico", nom);
          if (ced) { safeSetItem(K("med_cedula"), ced); safeSetItem("tyo_cedula", ced); }
          if (espLbl) safeSetItem(K("med_especialidad"), espLbl);
          if (uni) { safeSetItem(K("med_unidad"), uni); safeSetItem("tyo_unidad", uni); }
          const nextFavs = [espId, ...getFavs().filter((x) => x !== espId)];
          safeSetItem(K("fav_specs"), JSON.stringify(nextFavs));
          safeSetItem(K("hub_welcome_skip"), "1");
          updateProfileStat();
          renderGrid();
          renderQuickStrip();
          refreshWelcomeBar();
          if (typeof window.raHubGreet === "function") window.raHubGreet();
          if ($("modal-welcome")) $("modal-welcome").classList.remove("open");
          showToast("Listo. Tu perfil y especialidad quedaron configurados.");
        });
      }

      $("btn-save-med").addEventListener("click", () => {
        MED_SYNC.forEach(([id, raKey, tyoKey]) => {
          const val = $(id).value.trim();
          safeSetItem(K(raKey), val); safeSetItem(tyoKey, val);
        });
        updateProfileStat();
        refreshWelcomeBar();
        if (typeof window.raHubGreet === "function") window.raHubGreet();
        showToast("Perfil médico guardado y sincronizado con todas las apps.");
      });''',
        1,
    )

    d.rep(
        "function bkRefreshUi() { renderGrid(); renderResume(); updateProfileStat(); }",
        "function bkRefreshUi() { renderGrid(); renderResume(); updateProfileStat(); refreshWelcomeBar(); if (typeof window.raHubGreet === \"function\") window.raHubGreet(); }",
        1,
    )
    d.rep(
        "      renderHubRitmo();\n      updateProfileStat();",
        "      renderHubRitmo();\n      updateProfileStat();\n      refreshWelcomeBar();",
        1,
    )
    d.rep(
        '      applyMode();\n      setView("inicio", false);\n      greet();',
        '      window.raHubGreet = greet;\n      applyMode();\n      setView("inicio", false);\n      greet();',
        1,
    )
    d.rep(
        'if (e.target.closest && e.target.closest("#btn-save-med")) setTimeout(greet, 50);',
        'if (e.target.closest && (e.target.closest("#btn-save-med") || e.target.closest("#btn-welcome-save"))) setTimeout(greet, 50);',
        1,
    )
    d.save()

# ---------------------------------------------------------------- sw.js
if want("sw.js"):
    d = Doc("sw.js")
    d.rep('const CACHE_NAME = "resident-assist-hub-v0.30";', 'const CACHE_NAME = "resident-assist-hub-v0.31";', 1)
    d.save()

# ---------------------------------------------------------------- inicio/index.html
if want("inicio/index.html"):
    d = Doc("inicio/index.html")
    d.rep(
        'content="Resident Assist — Plataforma clínica offline-first y ecosistema médico E2EE en México: 21 módulos gratuitos en dispositivo, sincronización estudio/guardia y Consultorio Lite."',
        'content="Resident Assist — Plataforma médica 100 % sin conexión en México: 21 módulos gratuitos en tu dispositivo, preparación ENARM, apps de guardia y Consultorio Lite."',
        1,
    )
    d.rep('<span class="ver-pill">v0.29</span>', '<span class="ver-pill">v0.30</span>', 1)
    d.rep("Resident Assist · v0.29 · Hecho en México", "Resident Assist · v0.30 · Hecho en México", 1)
    d.rep(
        '<span class="kicker">01 · Enfoque ENARM + Guardia Clínica · Offline-First</span>',
        '<span class="kicker">01 · ENARM + Guardia Clínica · 100 % sin conexión</span>',
        1,
    )
    d.rep(
        'Empieza gratis hoy con 21 módulos clínicos y de estudio funcionando al 100 % en tu dispositivo: <strong>120 temas Study aprobados</strong>, <strong>280 reactivos ENARM aprobados (banco base)</strong> y calculadoras de guardia en 15 especialidades. Activa tu cuenta Resident ID solo si deseas sincronización cifrada multi-dispositivo.',
        'Empieza gratis hoy con 21 módulos clínicos y de estudio funcionando en tu teléfono sin internet: <strong>120 temas de especialidad</strong>, <strong>1,708 reactivos ENARM aprobados</strong> y calculadoras de guardia en 15 especialidades. Crea tu cuenta médica solo si deseas respaldar tu avance entre dispositivos.',
        1,
    )
    d.rep(
        '''        <div class="proof-card" aria-label="Resumen de capacidades">
          <div class="proof-item"><b>120</b><span>Temas Study aprobados</span></div>
          <div class="proof-item"><b>280</b><span>Reactivos ENARM aprobados (banco base)</span></div>
          <div class="proof-item"><b>21</b><span>Módulos offline activos</span></div>
          <div class="proof-item"><b>AES-GCM</b><span>Bóveda E2EE zero-knowledge</span></div>
        </div>''',
        '''        <div class="proof-card" aria-label="Resumen de capacidades">
          <div class="proof-item"><b>120</b><span>Temas de especialidad en Study</span></div>
          <div class="proof-item"><b>1,708</b><span>Reactivos ENARM aprobados</span></div>
          <div class="proof-item"><b>21</b><span>Módulos activos sin internet</span></div>
          <div class="proof-item"><b>Privado</b><span>Solo tú abres tus expedientes</span></div>
        </div>''',
        1,
    )
    d.rep(
        '''          <p>120 temas de especialidad aprobados en Study con buscador RAG local y 280 reactivos ENARM aprobados (banco base, 94 casos) + 66 perlas SM-2 aprobadas.</p>
          <div class="pillar-tags"><span class="mini-tag">120 temas aprobados</span><span class="mini-tag">280 reactivos aprobados</span><span class="mini-tag">Vol. 1–5 en revisión</span></div>''',
        '''          <p>120 temas de especialidad en Study con buscador clínico con fuentes citadas y 1,708 reactivos ENARM aprobados (547 casos clínicos) + 1,146 perlas de repaso inteligente.</p>
          <div class="pillar-tags"><span class="mini-tag">120 temas Study</span><span class="mini-tag">1,708 reactivos aprobados</span><span class="mini-tag">1,146 perlas aprobadas</span></div>''',
        1,
    )
    d.rep(
        '''          <span class="pillar-num">PILAR 03 · RECETARIO Y NUBE E2EE</span>
          <h3>Cifrado local, /citas/ y .ics hoy</h3>
          <p>Recetario offline con 403 genéricos, 65 plantillas Art. 29–30 RIS, exportación HL7 FHIR R4 local, agenda pública en /citas/ con recordatorio .ics sin PII y clínica multiusuario E2EE.</p>
          <div class="pillar-tags"><span class="mini-tag">HL7 FHIR R4 local</span><span class="mini-tag">Bóveda E2EE</span><span class="mini-tag">ARCO LFPDPPP</span></div>''',
        '''          <span class="pillar-num">PILAR 03 · RECETARIO Y CONSULTORIO PRIVADO</span>
          <h3>Expediente cifrado y agenda en línea</h3>
          <p>Recetario sin internet con 403 genéricos, 65 plantillas Art. 29–30 RIS, exportación de notas estándar, agenda en /citas/ con recordatorio de calendario sin datos clínicos del paciente y consultorio compartido seguro.</p>
          <div class="pillar-tags"><span class="mini-tag">Expediente protegido</span><span class="mini-tag">Agenda sin datos clínicos</span><span class="mini-tag">Derechos ARCO</span></div>''',
        1,
    )
    d.rep(
        '''          <h3 style="font-family:var(--font-display);font-size:24px;font-weight:600">Arquitectura zero-knowledge</h3>
          <ul class="priv-list">
            <li><strong>Cero expedientes legibles en servidor:</strong> tu bóveda E2EE cifra todo en el navegador con AES-GCM 256 antes de sincronizar.</li>
            <li><strong>Rol de Recepción aislado:</strong> en clínicas multiusuario, recepción gestiona agenda operativa sin recibir llaves criptográficas ni diagnósticos.</li>
            <li><strong>Respeto a límites regulatorios:</strong> FHIR R4 es interoperabilidad técnica local; los sellos SHA-256 no sustituyen constancia NOM-151 ni certificación NOM-024 mientras no exista proveedor acreditado.</li>
          </ul>
          <div class="priv-box" id="sec-proximamente" style="margin-top:14px">
            <strong>Próximamente (en activación / revisión — no activo hoy en producción):</strong>
            <ul class="priv-list" style="margin-top:6px">
              <li>Timbrado CFDI 4.0 ante PAC autorizado (hoy solo vista previa local).</li>
              <li>Recordatorios automáticos por WhatsApp Cloud API (hoy descarga `.ics`).</li>
              <li>Constancia oficial con PSC acreditado NOM-151 (hoy sellado SHA-256 local).</li>
            </ul>
          </div>''',
        '''          <h3 style="font-family:var(--font-display);font-size:24px;font-weight:600">Privacidad clínica blindada</h3>
          <ul class="priv-list">
            <li><strong>Cero expedientes legibles en servidor:</strong> tus pacientes y notas se protegen con tu llave personal en tu dispositivo antes de respaldarse; ni siquiera el servidor puede leerlos.</li>
            <li><strong>Recepción sin acceso clínico:</strong> en consultorios compartidos, recepción administra horarios y citas sin ver diagnósticos, recetas ni notas médicas.</li>
            <li><strong>Transparencia normativa:</strong> la exportación estándar y la huella digital de tus notas operan en tu equipo y no sustituyen certificación NOM-024 ni constancia oficial ante autoridad mientras no se integre un tercero acreditado.</li>
          </ul>
          <div class="priv-box" id="sec-proximamente" style="margin-top:14px">
            <strong>Próximamente (en preparación — aún no activo):</strong>
            <ul class="priv-list" style="margin-top:6px">
              <li>Facturación CFDI 4.0 timbrada (hoy solo vista previa en tu equipo).</li>
              <li>Recordatorios automáticos por WhatsApp (hoy descarga calendario `.ics`).</li>
              <li>Constancia oficial con proveedor acreditado NOM-151 (hoy huella digital local).</li>
            </ul>
          </div>''',
        1,
    )
    d.save()

# ---------------------------------------------------------------- diagnostico/index.html
if want("diagnostico/index.html"):
    d = Doc("diagnostico/index.html")
    d.rep(
        "<div>Resident Assist · Banco base aprobado ENARM (280 reactivos en ENARM Assist) · Sin envío de red externo</div>",
        "<div>Resident Assist · Banco aprobado ENARM (1,708 reactivos en ENARM Assist) · Funciona en tu dispositivo sin enviar datos externos</div>",
        1,
    )
    d.save()

# ---------------------------------------------------------------- core/ra-plans-1.0.js (ES5 estricto!)
if want("core/ra-plans-1.0.js"):
    d = Doc("core/ra-plans-1.0.js")
    d.rep(
        '''      features: [
        "21 modulos 100 % offline",
        "Expediente local cifrado",
        "Respaldos manuales AES-GCM",
        "RAG aprobado, calculadoras y HL7 FHIR R4 local"
      ],''',
        '''      features: [
        "21 modulos 100 % sin conexion",
        "Expediente local cifrado",
        "Respaldos cifrados descargables",
        "Buscador clinico con fuentes, calculadoras y exportacion estandar"
      ],''',
        1,
    )
    d.rep(
        '      tagline: "Sincronizacion E2EE zero-knowledge para todas tus apps de guardia e Historia Clinica NOM-004.",\n'
        '      features: [\n'
        '        "Todo ENARM Pro",\n'
        '        "Sincronizacion E2EE de las 15 apps clinicas e Historia Clinica NOM-004",\n'
        '        "Boveda zero-knowledge y anclaje de hashes NOM-151"\n'
        '      ],',
        '      tagline: "Sincronizacion privada (solo tu puedes leer tus datos) para tus 15 apps de guardia e Historia Clinica NOM-004.",\n'
        '      features: [\n'
        '        "Todo ENARM Pro",\n'
        '        "Sincronizacion privada de las 15 apps clinicas e Historia Clinica NOM-004",\n'
        '        "Respaldo donde solo tu abres tus expedientes y huella digital de notas"\n'
        '      ],',
        1,
    )
    d.rep(
        '      tagline: "Agenda publica /citas/ sin datos clinicos, clinica multiusuario E2EE, ARCO LFPDPPP y vista previa CFDI 4.0 (timbrado PAC/WhatsApp en activacion).",\n'
        '      features: [\n'
        '        "Todo Plan Residente",\n'
        '        "Agenda publica sin PII clinica + archivo .ics e importacion cifrada",\n'
        '        "Clinica multiusuario E2EE y vista previa CFDI 4.0 (PAC en activacion)"\n'
        '      ],',
        '      tagline: "Agenda publica /citas/ sin datos clinicos del paciente, consultorio compartido privado, derechos ARCO y vista previa CFDI 4.0 (timbrado y WhatsApp en activacion).",\n'
        '      features: [\n'
        '        "Todo Plan Residente",\n'
        '        "Agenda publica sin datos clinicos + calendario .ics e importacion cifrada",\n'
        '        "Consultorio compartido privado y vista previa CFDI 4.0 (timbrado en activacion)"\n'
        '      ],',
        1,
    )
    d.rep(
        '      title: "RAG aprobado, calculadoras y HL7 FHIR R4",\n'
        '      desc: "Busqueda trazable en 120 temas aprobados, calculadoras deterministicas, FHIR R4 y sellos SHA-256."',
        '      title: "Buscador clinico, calculadoras y exportacion estandar",\n'
        '      desc: "Busqueda con citas en 120 temas, calculadoras exactas, exportacion estandar local y huella digital de notas."',
        1,
    )
    d.rep(
        '      title: "Sincronizacion Clinica E2EE + Sellos SHA-256",\n'
        '      desc: "Boveda AES-GCM zero-knowledge para las 15 apps clinicas, Historia Clinica NOM-004 y sellos locales SHA-256 (constancia PSC NOM-151 en preparacion)."',
        '      title: "Sincronizacion Clinica Privada + Huella Digital",\n'
        '      desc: "Respaldo cifrado que solo tu puedes abrir para las 15 apps clinicas, Historia Clinica NOM-004 y huella digital de notas (constancia oficial en preparacion)."',
        1,
    )
    d.rep(
        '      desc: "Enlace publico para pacientes sin PII clinica, descarga .ics e importacion directa en Recetario."',
        '      desc: "Enlace publico para pacientes sin datos clinicos, descarga de calendario .ics e importacion directa en Recetario."',
        1,
    )
    d.rep(
        '      title: "Clinica Multiusuario E2EE + ARCO + Vista Previa CFDI",\n'
        '      desc: "Llaves compartidas ECDH P-256 (sin llaves para Recepcion), bitacora NOM-024, ARCO y vista previa CFDI 4.0 (timbrado PAC en activacion)."',
        '      title: "Consultorio Compartido + Derechos ARCO + Vista Previa CFDI",\n'
        '      desc: "Accesos compartidos donde Recepcion no ve expedientes clinicos, bitacora NOM-024, ARCO y vista previa CFDI 4.0 (timbrado en activacion)."',
        1,
    )
    d.save()

# ---------------------------------------------------------------- acceso/index.html
if want("acceso/index.html"):
    d = Doc("acceso/index.html")
    d.rep(
        'content="Iniciar sesión o crear cuenta Resident ID — Acceso clínico E2EE y selección de plan para Resident Assist."',
        'content="Iniciar sesión o crear tu cuenta médica en Resident Assist — Privacidad protegida sin guardar contraseñas en el navegador."',
        1,
    )
    d.rep('<span class="brand-name">Resident Assist · Resident ID</span>', '<span class="brand-name">Resident Assist · Tu cuenta médica</span>', 1)
    d.rep('<span class="kicker">Acceso clínico · Zero-Knowledge E2EE</span>', '<span class="kicker">Cuenta médica · Privacidad protegida</span>', 1)
    d.rep(
        '<p class="muted">Conecta tu cuenta Resident ID con código OTP o Passkey para habilitar sincronización cifrada, estudio multi-dispositivo o Consultorio Lite. Los tokens de sesión nunca se guardan en almacenamiento local.</p>',
        '<p class="muted">Entra con un código enviado a tu correo o con Face ID / huella para respaldar tu avance entre teléfono y computadora o activar Consultorio Lite. Tu sesión queda protegida sin guardar contraseñas en el navegador.</p>',
        1,
    )
    d.rep(
        '<a class="btn" id="btn-auth-offline" href="../">Entrar gratis en modo offline (sin cuenta)</a>',
        '<a class="btn" id="btn-auth-offline" href="../">Entrar gratis sin cuenta (100 % sin internet)</a>',
        1,
    )
    d.rep('<button type="button" class="btn btn-primary btn-sm" id="btn-login-otp">Enviar código OTP</button>', '<button type="button" class="btn btn-primary btn-sm" id="btn-login-otp">Enviar código a mi correo</button>', 1)
    d.rep('<button type="button" class="btn btn-sm" id="btn-login-passkey">Entrar con Passkey</button>', '<button type="button" class="btn btn-sm" id="btn-login-passkey">Entrar con Face ID / huella</button>', 1)
    d.rep('<label class="field">Código OTP (6 dígitos)<input type="text" id="login-otp"', '<label class="field">Código de 6 dígitos (enviado a tu correo)<input type="text" id="login-otp"', 1)
    d.rep('<label class="field">TOTP 2FA (si está activo)<input type="text" id="login-totp"', '<label class="field">Código de seguridad adicional (opcional)<input type="text" id="login-totp"', 1)
    d.rep(
        '<span>Acepto el Aviso de Privacidad LFPDPPP y los Términos de uso (los expedientes clínicos cifrados permanecen bajo tu llave E2EE).</span>',
        '<span>Acepto el Aviso de Privacidad LFPDPPP y los Términos de uso (solo tú puedes abrir tus expedientes con tu clave personal).</span>',
        1,
    )
    d.rep('<button type="button" class="btn btn-primary btn-sm" id="btn-reg-otp">Enviar código de registro</button>', '<button type="button" class="btn btn-primary btn-sm" id="btn-reg-otp">Enviar código a mi correo</button>', 1)
    d.rep('<label class="field">Código de verificación OTP (6 dígitos)<input type="text" id="reg-otp"', '<label class="field">Código de 6 dígitos recibido en tu correo<input type="text" id="reg-otp"', 1)
    d.rep(
        '''      function setStatus(msg, kind) {
        var el = $("auth-status");
        if (!el) return;
        el.className = "alert" + (kind ? " " + kind : "");
        el.textContent = msg || "";
      }''',
        '''      function setStatus(msg, kind) {
        var el = $("auth-status");
        if (!el) return;
        el.className = "alert" + (kind ? " " + kind : "");
        el.textContent = msg || "";
      }

      function friendlyAuthError(err, fallbackMsg) {
        var raw = String((err && err.message) || "");
        var isPaused = (err && Number(err.status) === 503) || /\\b503\\b|disabled|deshabilitad|no configurado|EMAIL_MODE|STRIPE_MODE|servicio no disponible/i.test(raw);
        if (isPaused) {
          return {
            kind: "warn",
            msg: "El envío de códigos por correo está en pausa temporal durante el piloto por invitación. Puedes usar hoy mismo las 21 especialidades gratis tocando «Entrar gratis sin cuenta» arriba."
          };
        }
        return { kind: "danger", msg: raw || fallbackMsg || "No se pudo completar la operación." };
      }''',
        1,
    )
    d.rep(
        '''      $("btn-login-otp").addEventListener("click", function () {
        try {
          getCurrentBaseUrl();
          var email = $("login-email").value.trim();
          client.loginStart(email).then(function () {
            setStatus("Código OTP de entrada enviado a " + email + ".", "ok");
          }, function (e) {
            setStatus(e.message || "No se pudo enviar el código.", "danger");
          });
        } catch (e) {
          setStatus(e.message, "danger");
        }
      });

      $("btn-login-verify").addEventListener("click", function () {
        try {
          getCurrentBaseUrl();
          var email = $("login-email").value.trim();
          var code = $("login-otp").value.trim();
          var totp = $("login-totp").value.trim();
          client.loginVerify(email, code, totp).then(function (res) {
            completeAuthAndRedirect(res, "");
          }, function (e) {
            setStatus(e.message || "No se pudo verificar el código.", "danger");
          });
        } catch (e) {
          setStatus(e.message, "danger");
        }
      });''',
        '''      $("btn-login-otp").addEventListener("click", function () {
        try {
          getCurrentBaseUrl();
          var email = $("login-email").value.trim();
          client.loginStart(email).then(function () {
            setStatus("Código de entrada enviado a " + email + ". Revisa tu bandeja.", "ok");
          }, function (e) {
            var f = friendlyAuthError(e, "No se pudo enviar el código.");
            setStatus(f.msg, f.kind);
          });
        } catch (e) {
          setStatus(e.message, "danger");
        }
      });

      $("btn-login-verify").addEventListener("click", function () {
        try {
          getCurrentBaseUrl();
          var email = $("login-email").value.trim();
          var code = $("login-otp").value.trim();
          var totp = $("login-totp").value.trim();
          client.loginVerify(email, code, totp).then(function (res) {
            completeAuthAndRedirect(res, "");
          }, function (e) {
            var f = friendlyAuthError(e, "No se pudo verificar el código.");
            setStatus(f.msg, f.kind);
          });
        } catch (e) {
          setStatus(e.message, "danger");
        }
      });''',
        1,
    )
    d.rep(
        '''          if (!window.PublicKeyCredential) {
            setStatus("Passkeys WebAuthn no soportadas en este navegador.", "danger");
            return;
          }''',
        '''          if (!window.PublicKeyCredential) {
            setStatus("Face ID / huella no disponible en este navegador. Usa el código por correo.", "warn");
            return;
          }''',
        1,
    )
    d.rep(
        '''          }, function (e) {
            setStatus(e.message || "Error al iniciar sesión con Passkey.", "danger");
          });''',
        '''          }, function (e) {
            var f = friendlyAuthError(e, "No se pudo iniciar sesión con Face ID / huella. Usa el código por correo.");
            setStatus(f.msg, f.kind);
          });''',
        1,
    )
    d.rep(
        '''      $("btn-reg-otp").addEventListener("click", function () {
        try {
          getCurrentBaseUrl();
          var email = $("reg-email").value.trim();
          client.registerStart(email).then(function () {
            setStatus("Código OTP de registro enviado a " + email + ".", "ok");
          }, function (e) {
            setStatus(e.message || "No se pudo enviar el código de registro.", "danger");
          });
        } catch (e) {
          setStatus(e.message, "danger");
        }
      });

      $("btn-reg-verify").addEventListener("click", function () {
        try {
          if (!$("reg-consent").checked) {
            setStatus("Acepta primero el Aviso de Privacidad LFPDPPP y Términos de uso.", "danger");
            return;
          }
          getCurrentBaseUrl();
          var email = $("reg-email").value.trim();
          var code = $("reg-otp").value.trim();
          client.registerVerify(email, code).then(function (res) {
            completeAuthAndRedirect(res, selectedPlan);
          }, function (e) {
            setStatus(e.message || "No se pudo completar el registro.", "danger");
          });
        } catch (e) {
          setStatus(e.message, "danger");
        }
      });''',
        '''      $("btn-reg-otp").addEventListener("click", function () {
        try {
          getCurrentBaseUrl();
          var email = $("reg-email").value.trim();
          client.registerStart(email).then(function () {
            setStatus("Código de registro enviado a " + email + ". Revisa tu bandeja.", "ok");
          }, function (e) {
            var f = friendlyAuthError(e, "No se pudo enviar el código de registro.");
            setStatus(f.msg, f.kind);
          });
        } catch (e) {
          setStatus(e.message, "danger");
        }
      });

      $("btn-reg-verify").addEventListener("click", function () {
        try {
          if (!$("reg-consent").checked) {
            setStatus("Acepta primero el Aviso de Privacidad LFPDPPP y Términos de uso.", "danger");
            return;
          }
          getCurrentBaseUrl();
          var email = $("reg-email").value.trim();
          var code = $("reg-otp").value.trim();
          client.registerVerify(email, code).then(function (res) {
            completeAuthAndRedirect(res, selectedPlan);
          }, function (e) {
            var f = friendlyAuthError(e, "No se pudo completar el registro.");
            setStatus(f.msg, f.kind);
          });
        } catch (e) {
          setStatus(e.message, "danger");
        }
      });''',
        1,
    )
    d.save()

# ---------------------------------------------------------------- pruebas/e2e_hub_v029.cjs
if want("pruebas/e2e_hub_v029.cjs"):
    d = Doc("pruebas/e2e_hub_v029.cjs")
    d.rep(
        "ok('Hub v0.30 en 390 px arranca en Inicio con barra de 5 pestañas', boot.ver === 'v0.30'",
        "ok('Hub v0.31 en 390 px arranca en Inicio con barra de 5 pestañas', boot.ver === 'v0.31'",
        1,
    )
    d.rep(
        "ok('0 px de desbordamiento horizontal en 390 px (4 vistas × oscuro/claro)', over.length === 0, over.join(', '));\n    await ctx.close();",
        '''ok('0 px de desbordamiento horizontal en 390 px (4 vistas × oscuro/claro)', over.length === 0, over.join(', '));
    await ctx.close();

    // Bienvenida en 30 s: franja compacta visible sin perfil (0 claves nuevas), guarda nombre/cédula/esp favorita y «Saltar» oculta sin ruido
    const ctxW = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pW = await ctxW.newPage();
    await pW.goto(BASE + '/', { waitUntil: 'networkidle' });
    const wCold = await pW.evaluate(() => ({
      barVisible: !document.getElementById('hub-welcome-bar').classList.contains('hidden'),
      modalClosed: !document.getElementById('modal-welcome').classList.contains('open'),
      lsCount: Object.keys(localStorage).filter((k) => !/^(ra_v1_theme|tyo_theme_v2|tyo_dark)$/.test(k)).length
    }));
    await pW.click('#btn-welcome-open');
    await pW.waitForSelector('#modal-welcome.open', { timeout: 4000 });
    await pW.fill('#w-med-nombre', 'Dra. Sofía Márquez');
    await pW.fill('#w-med-cedula', '8765432');
    await pW.selectOption('#w-med-esp', 'pedi');
    await pW.fill('#w-med-unidad', 'Hospital General Uriangato');
    await pW.click('#btn-welcome-save');
    await pW.waitForFunction(() => !document.getElementById('modal-welcome').classList.contains('open'), null, { timeout: 4000 });
    const wSaved = await pW.evaluate(() => ({
      barHidden: document.getElementById('hub-welcome-bar').classList.contains('hidden'),
      nom: localStorage.getItem('ra_v1_med_nombre'),
      tyoNom: localStorage.getItem('tyo_medico'),
      esp: localStorage.getItem('ra_v1_med_especialidad'),
      fav0: (JSON.parse(localStorage.getItem('ra_v1_fav_specs') || '[]'))[0],
      quick0: (document.querySelector('#quick-strip [data-quick]') || {}).dataset && document.querySelector('#quick-strip [data-quick]').dataset.quick,
      greet: (document.getElementById('ra-greet-h') || {}).textContent || ''
    }));
    await ctxW.close();
    ok('Bienvenida en 30 s guarda perfil, fija especialidad favorita #1 y actualiza saludo', wCold.barVisible && wCold.modalClosed && wCold.lsCount === 0 && wSaved.barHidden && wSaved.nom === 'Dra. Sofía Márquez' && wSaved.tyoNom === 'Dra. Sofía Márquez' && /Pediatr/.test(wSaved.esp || '') && wSaved.fav0 === 'pedi' && wSaved.quick0 === 'pedi' && wSaved.greet.includes('Dra. Sofía Márquez'), JSON.stringify({ wCold, wSaved }));

    const ctxS = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pSkip = await ctxS.newPage();
    await pSkip.goto(BASE + '/', { waitUntil: 'networkidle' });
    await pSkip.click('#btn-welcome-skip');
    const wSkip = await pSkip.evaluate(() => ({
      barHidden: document.getElementById('hub-welcome-bar').classList.contains('hidden'),
      skipKey: localStorage.getItem('ra_v1_hub_welcome_skip')
    }));
    await ctxS.close();
    ok('Botón «Saltar» oculta la franja de bienvenida y guarda ra_v1_hub_welcome_skip=1', wSkip.barHidden && wSkip.skipKey === '1', JSON.stringify(wSkip));''',
        1,
    )
    d.save()

# ---------------------------------------------------------------- pruebas/e2e_ra.cjs
if want("pruebas/e2e_ra.cjs"):
    d = Doc("pruebas/e2e_ra.cjs")
    d.rep("ok('Hub v0.30 con 21 activas', info.live === '21' && /v0\\.30/.test(info.ver)", "ok('Hub v0.31 con 21 activas', info.live === '21' && /v0\\.31/.test(info.ver)", 1)
    d.rep("resident-assist-hub-v0.30", "resident-assist-hub-v0.31", 2)
    d.rep("ok('Hub: la caché v0.30 contiene", "ok('Hub: la caché v0.31 contiene", 1)
    d.save()

# ---------------------------------------------------------------- pruebas/e2e_inicio_acceso_planes.cjs
if want("pruebas/e2e_inicio_acceso_planes.cjs"):
    d = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
    d.rep('"/acceso/ offline entra a Hub v0.30', '"/acceso/ offline entra a Hub v0.31', 1)
    d.rep('"Hub v0.30 carga sin parsear RACIE10', '"Hub v0.31 carga sin parsear RACIE10', 1)
    d.rep('"Hub v0.30 RAVaultIDB 1.0', '"Hub v0.31 RAVaultIDB 1.0', 1)
    d.rep('"/inicio/, /acceso/, /diagnostico/ y / v0.30', '"/inicio/, /acceso/, /diagnostico/ y / v0.31', 1)
    d.rep(
        'await page.waitForFunction(() => /Código OTP de registro enviado/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 8000 });',
        'await page.waitForFunction(() => /Código (OTP )?de registro enviado/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 8000 });',
        1,
    )
    d.rep(
        'await page.waitForFunction(() => /Código OTP de entrada enviado/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 8000 });',
        'await page.waitForFunction(() => /Código (OTP )?de entrada enviado/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 8000 });',
        1,
    )
    d.rep(
        '''    ok("/inicio/, /acceso/, /diagnostico/ y / v0.31 sin desbordamiento (0 px) y fuentes cargadas en 390x844 y 1440x900 oscuro/claro", respOk, respDetails.join(" ; "));
    ok("Cero errores de JavaScript en E2E Inicio/Acceso/Planes", errs.length === 0, errs.join(" ; "));''',
        '''    ok("/inicio/, /acceso/, /diagnostico/ y / v0.31 sin desbordamiento (0 px) y fuentes cargadas en 390x844 y 1440x900 oscuro/claro", respOk, respDetails.join(" ; "));

    // 7. Bloque 1: /inicio/ y /acceso/ en español médico claro (0 jerga técnica) + aviso amable si 503
    const ctxJerga = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
    const pJ1 = await ctxJerga.newPage();
    pJ1.on("pageerror", (e) => errs.push("jergaInicio: " + e.message));
    await pJ1.goto(BASE + "/inicio/", { waitUntil: "networkidle" });
    const txtInicio = await pJ1.evaluate(() => document.body.innerText);
    const pJ2 = await ctxJerga.newPage();
    pJ2.on("pageerror", (e) => errs.push("jergaAcceso: " + e.message));
    await pJ2.route("**/v1/auth/register/start", (r) => r.fulfill({ status: 503, contentType: "application/json", body: JSON.stringify({ ok: false, error: "EMAIL_MODE disabled (503)" }) }));
    await pJ2.goto(BASE + "/acceso/?modo=registro", { waitUntil: "networkidle" });
    const txtAcceso = await pJ2.evaluate(() => document.body.innerText);
    await pJ2.fill("#reg-email", "colega.piloto@ejemplo.mx");
    await pJ2.click("#btn-reg-otp");
    await pJ2.waitForFunction(() => /pausa temporal/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 5000 });
    const status503 = await pJ2.textContent("#auth-status");
    await ctxJerga.close();
    const jargonRe = /\\bOTP\\b|\\bTOTP\\b|\\bPasskey\\b|zero-knowledge|\\bE2EE\\b|almacenamiento local|\\bAES-GCM\\b|\\bRAG\\b|\\bPII\\b/i;
    ok(
      "/inicio/ y /acceso/ usan lenguaje médico claro (0 jerga técnica) y muestran aviso amable sin exponer 503 cuando el correo está en pausa",
      !jargonRe.test(txtInicio) && !jargonRe.test(txtAcceso) && /1,708/.test(txtInicio) &&
        /pausa temporal/.test(status503) && !/503|EMAIL_MODE/i.test(status503),
      `status503=${status503}`
    );

    ok("Cero errores de JavaScript en E2E Inicio/Acceso/Planes", errs.length === 0, errs.join(" ; "));''',
        1,
    )
    d.save()
