# Resident Assist — instrucciones para Claude Code

## Qué es
Plataforma de apps de guardia **offline-first** para residentes y médicos en México: una PWA por especialidad, todas con la interfaz **Base44**.
- **Oscuro:** fondo `#0b0b0c`, tarjetas `#141314`, texto `#f3f1ee`, dorado `#d6a540`.
- **Claro:** papel `#f6f3ee`.
- Script anti-destello en `<head>`, encabezado fijo con desenfoque, 5 pestañas abajo y hojas modales.
- **Cero** `alert`/`confirm` nativos.

**Autor y responsable clínico:** Dr. Edgar Leonardo Garduño Martínez (Hospital Biomédica, Uriangato, Gto.). Él decide; tú construyes, pruebas y entregas.

**Al médico le respondes** en español de México, claro y sin jerga; el detalle técnico va en `docs/`.

## Mapa del repo (`edgargm331/residentassist` → GitHub Pages → https://residentassist.app)
- **Hub v0.36 (raíz `main`):** `index.html` (interfaz «Guardia primero»: barra inferior Inicio · Apps · CIE-10 · Estudio · Más en < 860 px; modo Consultorio elegible `ra_v1_hub_modo` con barra Agenda · Pacientes · (+) · Guardia · Más y hoja «¿Qué quieres hacer?» `#modal-accion` hacia Recetario `#accion=<id>` y Escriba `#dictar`, Plan Consultorio pasos 1–2 + bienvenida médica en 30 s `#hub-welcome-bar`/`#modal-welcome` en 3 pantallas cortas [nombre y modo · especialidad en botones · cédula, teléfono y unidad con «Así te verán tus pacientes»; Plan Consultorio paso 4] + Copiloto clínico sin identificadores `#modal-copiloto` [`core/ra-copiloto-1.0.js` + RACore 1.2 bajo demanda, vista previa obligatoria, nada se guarda; Plan Consultorio paso 5, `docs/PLAN-COPILOTO.md`] + accesos a la Caja del consultorio [«Caja del día» en Agenda y «Registrar cobro» en el (+) hacia Recetario `#accion=caja`; Plan Consultorio paso 6, fase 1], `pruebas/e2e_hub_v029.cjs`), `sw.js`, `inicio/index.html` (`v0.30`, ENARM + Guardia con `1,708` reactivos aprobados en español médico sin jerga técnica; Pase Temporada `$899` oculto hasta el abogado por fila 123, y `#sec-proximamente`), `diagnostico/index.html` (embudo gratuito de 5 preguntas aprobadas sin registro; invita a cuenta gratis, sin Pase Temporada), `acceso/index.html` (inicio de sesión y registro con entrega `HttpOnly` en lenguaje médico claro, sin tokens en navegador y aviso amable cuando el correo está en pausa), `core/ra-plans-1.0.js` (`seasonMxn: 899`, panel `#plan-session-bar` y `#sec-plan-workspace` + `#wedge-focus-bar`, filas 119–121), `citas/index.html` (agenda pública con DOM seguro y CSP estricta), CSP estricta cerrada en las 21 apps (`pruebas/csp-apps.test.cjs`), `fonts/` (Crimson Pro y Commissioner OFL locales), `manifest.json`, `404.html`, `CNAME`, `.nojekyll`, `img/`, biblioteca CIE-10 bajo demanda (`core/ra-cie10-1.0.js`), Catálogos DGIS offline (`core/ra-dgis-1.0.js`: CIE-9-MC, CLUES, CNIS en `#modal-dgis`), calendario/recordatorios (`core/ra-ritmo-1.0.js`), hojas modales cómodas en iPhone (`core/ra-sheet-1.0.js`: teclado, barra fija y deslizar para cerrar; Hub + 12 apps de plantilla, Bloque 2a fila 124), métricas locales Modo A + telemetría opt-in (`#piloto-cloud-optin`, filas 94 y 121), modal legal offline (`#modal-legal`, filas 115 y 121), núcleos E2EE Fase 2–3 (`core/ra-e2ee-1.0.js`, `core/ra-vault-idb-1.0.js` con bóveda IndexedDB AES-GCM-256 + WebAuthn PRF en `#cl-panel-vault` fila 122, `core/ra-cloud-1.0.js` con allowlist estricto y telemetría sin PII, `core/ra-sync-1.0.js`, `core/ra-clinic-1.0.js`, modal `#modal-cloud` con Pase Temporada y Clínica E2EE/ARCO/CFDI 4.0, filas 116–117 y 121–122), núcleos Fase 4 (`core/ra-fhir-r4-1.0.js`, `core/ra-nom151-1.0.js`, `core/ra-rag-search-1.0.js`, `core/ra-rag-calc-1.0.js`, modal `#modal-fase4`, fila 118), conector «Estudiar este tema» (`core/ra-study-link-1.0.js` + `.css`, completo en **15/15 apps clínicas**, filas 100–101), Escriba `1.0` (`core/ra-scribe-1.0.js` + `.css`, inmutable) Escriba `1.1` (`core/ra-scribe-1.1.js` + `.css`, inmutable) y Escriba `1.2` (`core/ra-scribe-1.2.js` + `.css`, **15/15 apps clínicas**: «Dictado del médico» sin consentimiento del paciente con paso directo a redactar si la limpieza local no encontró datos personales + «Escucha de consulta» con consentimiento verbal; Psiq solo dicta; con el puente configurado oculta el micrófono viejo `#rec-card`; abre solo con `#dictar` desde «Grabar consulta» del Hub). 21 módulos activos.
- **`apps/<id>/`:** cada app es un `index.html` autocontenido (CSS y JS vanilla, sin CDN), más `sw.js`, `manifest.json` e `icon.svg`.

| id | App | Versión | Pruebas | Plantilla |
|---|---|---|---|---|
| mg | MG Assist | v1.19 | 155 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + `APP_META`, `K()` / `KA()`, Inicio minimalista en teléfono con 6 grupos plegables `ra_v1_mg_home_fold`, «Estudiar este tema» `RAStudyLink 1.0`, Materno-infantil NOM-007/NOM-031, Documentos clínicos NOM-004, Protocolos ambulatorios [Obesidad NOM-008, Adulto mayor STEADI/Beers, Respiratorio], Prevención, Salud mental, piloto Escriba 1.2 con audio [Dictado del médico + Escucha de consulta] + nota a Expediente, cita FDA/UE rosuvastatina TFG < 30) |
| gyo | GyO Assist | v1.28 | 91 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + ficha rápida obstétrica + HC NOM-004 `RAHCUi 1.0` gineco-obstétrica + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| mi | MI Assist | v1.28 | 92 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + HC NOM-004 `RAHCUi 1.0` + ficha rápida + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| pedi | Pedi Assist | v1.32 | 94 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + ficha rápida pediátrica + HC NOM-004 `RAHCUi 1.0` perinatal/CENSIA + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] tutor + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0` + `amoxiclav_oma` 14:1 2,000/4,000 mg) |
| cx | Cx Assist | v1.28 | 85 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + HC NOM-004 `RAHCUi 1.0` + ficha rápida + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| psiq | Psiq Assist | v1.24 | 80 | B (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + Inicio minimalista en teléfono + `STORAGE_KEYS`, `LS`, candado suicida + HC NOM-004 `RAHCUi 1.0` sin autollenar riesgo suicida + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] apagado por defecto + SW drain + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| urg | Urg Assist | v1.23 | 87 | C (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + Inicio minimalista en teléfono + `KEYS`, ES5 + HC NOM-004 `RAHCUi 1.0` ABCDE/triage + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + SW drain + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| geri | Geri Assist | v1.25 | 84 | D (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + Inicio minimalista en teléfono + `KEYS`, `GERI.*` + HC NOM-004 `RAHCUi 1.0` VGI + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + SW drain + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| orl | ORL Assist | v1.23 | 100 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + derivada de MG, ficha rápida + HC NOM-004 `RAHCUi 1.0` exploración ORL + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0` + `amoxiclav_susp` 14:1 2,000/4,000 mg) |
| oftalmo | Oftalmo Assist | v1.22 | 97 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + derivada de MG, ficha rápida + HC NOM-004 `RAHCUi 1.0` exploración ocular + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| radio | Radio Assist | v1.18 | 79 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + derivada de MG, ficha rápida + nota segura del informe: al cambiar de paciente se limpia y se puede recuperar + HC NOM-004 `RAHCUi 1.0` solicitud estudio -> informe + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + informe a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| derma | Derma Assist | v1.15 | 102 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + derivada de ORL, HC NOM-004 `RAHCUi 1.0` + ficha rápida + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| uci | UCI Assist | v1.16 | 102 | A (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + nota segura: nada de la ficha ni de la receta entra a la nota sin verse + ficha del Inicio nunca recortada + Inicio minimalista en teléfono + derivada de ORL, ajuste móvil 390 px + HC NOM-004 `RAHCUi 1.0` + ficha rápida + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + nota a Expediente, sin receta + «Estudiar este tema» `RAStudyLink 1.0`) |
| receta | Recetario | v1.46 | 154 | Propia offline-first (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + Inicio minimalista en teléfono + acciones directas `#accion=<id>` desde el Hub [12, tras el PIN] + ficha del paciente con alergias y medicamentos activos arriba [`medsActivosPx`: recetas emitidas vigentes por duración] + Caja del consultorio cifrada en `ra_v1_receta_caja` [cobros del día por forma de pago, precio de consulta, anular sin borrar, CSV del mes solo con iniciales; sin CFDI] + PDF con la hoja «Compartir» del teléfono [WhatsApp, AirPrint, Archivos; preferencia `ra_v1_receta_pdf_entrega`, en computadora se descarga] + Expediente a pantalla completa [encabezado fijo, línea de tiempo sin tope, «Nueva consulta»] + cita con «Pasar a consulta», «Cobrar» y recordatorio por WhatsApp [solo fecha, hora y lugar] + tamaño del papel en Perfil [receta en Carta, Media carta horizontal o 2 por hoja con copia sin firma; estudios, referencia y nota también en Media carta; `ra_v1_receta_pdf_formato`; encabezado sin recortes en todos los PDF y hojas de continuación] + fecha local de México en recetas y documentos (no UTC) + configurador de citas en línea [días, horario, duración y pausa del enlace `/citas/`; especialidad del Perfil] + «Próxima cita» en la receta ordinaria [`proximaCita` guardada al emitir] + `ra_v1_receta_*` cifrada, exportación local HL7 FHIR R4 `Bundle/document` vía `core/ra-fhir-r4-1.0.js`, Consultorio Lite citas en línea con `citaRef` opaco hacia agenda cifrada, alertas RIS + penicilina R1/anafilaxia + nitrato+PDE5 + doble anticoagulante + paracetamol pediátrico `< 18 a`, amoxiclav 3,000/4,000 mg, amoxicilina/amoxiclav TFG < 30, metocarbamol Beers `≥ 65 a`, Expediente clínico Fase 1–4: vista por paciente, línea de tiempo, gráficas SVG de vitales TA/IMC/glucosa, notas SOAP NOM-004 con adenda, Historia clínica completa `RAHC 1.0` en `ra_v1_receta_hc`, Consentimiento informado NOM-004 §10.1 en `ra_v1_receta_consent`, Resultados cifrados `LAB-000001` en `ra_v1_receta_resultados`, Resumen clínico PDF, inbox de notas para 15 especialidades `#importar-nota` + `#modal-nota-import` en `sessionStorage["ra_v1_receta_nota_inbox"]`; 65 plantillas en 11 especialidades vía `plantillas.js` + «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda, CIE-10 OMS y recepción desde especialidades por `sessionStorage["ra_v1_receta_inbox"]`, RACore 1.1, RACIE10 1.0, RAHC 1.0, RACloud 1.0, jsPDF; sin IA) |
| anest | Anest Assist | v1.26 | 95 | E (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + deriva de TyO; `ANEST_CFG`, `lsGet` + carga diferida `jsPDF` `ensureJsPdfLoaded()` + nota segura: al cambiar de paciente la nota se limpia y se puede recuperar + HC NOM-004 `RAHCUi 1.0` en `anest_hc` + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + SW drain + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |
| ritmo | Ritmo | v1.1 | 18 | F (propia, diseño morado; calendario mensual, Rol de guardias `ra_v1_rol`, `.ics`, recordatorios y enlace a apps vía `core/ra-ritmo-1.0.js`; no clínica) |
| study | Resident Study | v1.16 | 65 | Propia offline (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + compendio ilustrado R1–R4 y 20 lecciones educativas offline en `galeria/` + `ra_v1_study_*` incluido `ra_v1_study_audio_rate`, buscador RAG local trazable `RARagSearch 1.0.1` sobre `120` temas aprobados, audio offline `speechSynthesis`, deep-link `#mod=&tema=` + «Volver a `<corto>`», motor de estudio SM-2 + Plan de estudio sincronizable con Ritmo + esquema v1.1 + 15 especialidades activas con **120/120 temas aprobados** [0 `POR PRECISAR`], `RACore` 1.1, `RARitmo` 1.0; sin IA) |
| enarm | ENARM Assist | v1.19 | 79 | Propia offline (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + `ENARM_CFG`, `ra_v1_enarm_*`; pestaña Plan de estudio 14 d + Ritmo, simulacros 280/140/50, casos seriados, búsqueda `#f-q`, filtro por volumen `#f-vol`, banco completo **100 % aprobado** [547 casos / 1,708 reactivos + 1,146 perlas SM-2, filas 113 y 124], `0 POR PRECISAR`; esquema `enarm-schema-1.1.js`; sin IA) |
| usmle | USMLE Assist | v1.7 | 75 | Deriva de ENARM (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + `USMLE_CFG`, `ra_v1_usmle_*`; selector Step 1 Pass/Fail [14 bloques × 30 min, 280 q] y Step 2 CK [16 bloques × 30 min], bolsa de descanso, 4–9 opciones, pestaña Plan de estudio 14 d + Ritmo, 73 casos / 80 preguntas + 50 perlas SM-2 **aprobados** fila 118, 0 `POR PRECISAR`; sin IA) |
| mir | MIR Assist | v1.4 | 73 | Deriva de ENARM v1.4 (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + `MIR_CFG`, `ra_v1_mir_*`; convocatoria 2026: 210 preguntas [200 + 10 de reserva], 4 opciones, 270 min, +3/−1 con netas, «Dejar en blanco» y «¿Te convino arriesgar?»; Plan de estudio 14 d + Ritmo; esquema `mir-schema-1.0.js` + validador `scripts/validate-mir.mjs`; 30 casos / 31 preguntas + 24 perlas en español de España **aprobados** fila 118, 0 `POR PRECISAR`; sin IA) |
| tyo | TyO Assist | v78 | 108 | TyO (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + 5 pestañas abajo [Estudios, Historial y Rol dentro de «Más»] + Inicio minimalista en teléfono + `apps/tyo/`, puente v31 + Escriba 1.2 audio [Dictado del médico + Escucha de consulta] + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |

**Fuera de este repo:**
- **Nube E2EE (Fase 2–4):** `C:\Users\52445\residentassist-cloud` (`edgargm331/residentassist-cloud`), Worker Cloudflare `v1.3.0` (`7b64ab9`) desplegado en `https://residentassist-cloud.edgargm331.workers.dev` sobre D1 (`residentassist-cloud-db`, migraciones `0001`–`0004`: E2EE, clínica/ARCO/CFDI, `nom151_anchors`, telemetría opt-in `telemetry_events` y Pase Temporada ENARM `$899`). Ver [`docs/GUIA-ACTIVACION-PILOTO.md`](docs/GUIA-ACTIVACION-PILOTO.md).
- **Wrapper nativo iOS/Android (Capacitor Fase 3):** `C:\Users\52445\residentassist-mobile` (`edgargm331/residentassist-mobile`), con puente `RANative` y sincronizador de activos desde `..\residentassist`.
- **Puente de IA:** Worker de Cloudflare en `edgargm331/tyoassist-v29` (**v36** desplegado al 100 % en Cloudflare el 9 dic 2026: `808f48f3-314f-4262-a989-30da0f0a3367`, `130/130` pruebas, `task:"transcribir"` solo Whisper, `GEMINI_ACTIVO = no`). Traspaso de la última sesión: `docs/TRASPASO.md`.
- **TyO original:** `tyoassistx.edgargm331.workers.dev`, se conserva solo como respaldo propio del médico (sus datos ya se migraron a `apps/tyo/`; el Hub abre `./apps/tyo/`).
- **Repos v1.0 de cada especialidad** (`mgassist`, `CXASSIST`, `GYOASSIST`, `MIASSIST`, `PEDIA-ASSIST`, `PSYCHASSIST`, `URG-ASSIST`, `ANEST-ASSIST`, `GERIASSIST`): son históricos. La fuente vigente es `apps/`.

**Historia y decisiones:** `docs/Resident-Assist-plan.md`. Léelo antes de proponer. **Rumbo (fases hasta NOM-024):** `docs/ROADMAP.md`.
**Plan vigente y reglas de calidad:** `docs/PLAN-MAESTRO.md`. **Decisiones clínicas aprobadas:** `docs/DECISIONES-MEDICO.md` (sin fila ahí no se cambia ninguna dosis ni criterio).

## Datos en el teléfono (un solo origen → `localStorage` compartido)
- **Compartido (`ra_v1_`):**
  - `theme`, `hub_welcome_skip` (salto opcional de la bienvenida rápida de 30 s en Hub `v0.31`), `hub_modo` (`guardia` | `consultorio`, Hub `v0.33`; sin clave = guardia) y `hub_escriba_app` (especialidad donde «Grabar consulta» abre el Escriba)
  - `med_nombre`, `med_titulo_prof`, `med_cedula`, `med_titulo` (institución del título), `med_especialidad`, `med_cedula_esp`, `med_unidad`, `med_domicilio`, `med_tel`
  - `conn_mode`, `proxy_url`, `proxy_token`, `apikey`, `model`
  - `hist_ttl`
  - `metrics_v1`, `metrics_optin` (Fase 1-E Modo A en `core/ra-metrics-1.0.js`: contadores agregados locales sin datos de pacientes, apagado por defecto)
  - `rol`, el rol cíclico. Los campos canónicos son `cada` e `inicio`: todos los escriben y todos los leen primero. Los alias (`pattern`/`anchor`, `freq`/`start`) se escriben además.
- **Propio de cada app:** `ra_v1_<app>_*` (incluye `ra_v1_<app>_hc` de Historia Clínica NOM-004 `RAHCUi 1.0` en `mg`, `mi`, `cx`, `gyo`, `pedi`, `orl`, `oftalmo`, `radio`, `derma`, `uci`, `psiq`, `geri`, `urg`; `ra_v1_study_*` incluida velocidad `ra_v1_study_audio_rate`; `mg`, `cx`, `gyo`, `mi`, `pedi`, `psiq`, `urg`, `geri`, `orl`, `oftalmo`, `radio`, `derma`, `uci`, `study`, `enarm`, `usmle`, `mir`, `ritmo` con `ra_v1_ritmo_*`), `anest_*` (incluye `anest_hc`) y `tyo_*`. TyO conserva `tyo_` para siempre. Ritmo no maneja datos clínicos (planificador + escenas de casa).
- **Nunca borres ni renombres una clave existente**; lo nuevo va en claves nuevas.
- **Migraciones:** solo fuera de `/apps/`. Copiar, verificar y después retirar la copia vieja.
- **Respaldo cifrado:** AES-GCM 256 con PBKDF2-SHA256 de 600,000 iteraciones. Lee los viejos de 120,000. Nunca lleva tokens ni `apikey`. El de cada app no pisa a las demás.

## Contrato con el puente (no se cambia)
- **TyO, sin especialidad:** manda `{contents, generationConfig, systemInstruction}`. El puente debe comportarse idéntico al v31.
- **Apps de Resident Assist:** agregan `specialty` (o `X-RA-Specialty`).
- **Token:** `X-TyO-Token`, `X-RA-Token` o `Authorization: Bearer`.
- **Respuesta:** `candidates[0].content.parts[0].text`. Con especialidad, además `ok`, `text` y `specialty`.
- **Ningún dato que identifique al paciente** (nombre, expediente, CURP, NSS, RFC, fecha de nacimiento, teléfono, correo) viaja a la IA.

## Reglas que no se rompen
1. Archivos del puente (`wrangler.toml`, el `index.js` del Worker, `package.json`, `worker.js`) **nunca** van en este repo.
2. Tokens y claves van solo como secretos de Cloudflare: nunca en código, mensajes ni commits. No leas `.env` ni `.dev.vars`. La firma del médico nunca va en un repo.
3. **Contenido clínico:**
   - Guía vigente citada (nombre y año). Dosis con máximo y ajuste renal o pediátrico.
   - Lo no verificado se marca «POR PRECISAR».
   - No cambies dosis ni criterios sin aprobación escrita del médico.
   - Marco: NOM-004-SSA3-2012, NOM-007, NOM-006, NOM-025, LFPDPPP y RIS art. 29–30.
4. **Una versión = un cambio.** Sin frameworks, sin CDN y sin dependencias al abrir la app. No cambies la estética Base44 ni abrevies código si no te lo pide.
5. **Trabaja con lo real:** antes de usar una función, id o clave, confírmala con Grep.
6. **Commit y `git push` a `main` siempre** (instrucción del médico, 2 dic 2026), después de pruebas en verde y revisión del diff. `main` es lo publicado en residentassist.app.

## Cómo se cambia una app (método probado)
- **Cambios por script:** escribe un script por app (`herramientas/parches/patch_<id>_vX.Y.py`). Cada reemplazo es `rep(viejo, nuevo, veces)` y falla si el conteo no coincide. Nada de reescribir bloques grandes a mano.
- **Cada versión:**
  - Sube la versión visible.
  - Sube `CACHE_NAME` en `sw.js` (`<id>-assist-vX.Y`); su limpieza solo borra cachés de su propio prefijo.
  - Actualiza el contador de pruebas en todos sus textos.
  - Agrega al menos una prueba al autodiagnóstico.
  - Actualiza la tarjeta en `SPECIALTIES` del Hub.
- **Antes del commit:**
  - Autodiagnóstico al 100 % en tema oscuro y claro.
  - `pruebas/e2e_ra.cjs` en verde: un solo origen, sin claves clínicas sin prefijo y sin errores de JS.
  - Pantalla de 390 px.

## Orquestación de modelos (eficiencia)
Tú coordinas: entiendes el pedido, decides, delegas y revisas resúmenes. No metas archivos de 300 KB al contexto principal: pídele al **explorador** solo las líneas que importan. Las tareas triviales (un texto, un número) hazlas directo.

| Subagente | Modelo | Para qué |
|---|---|---|
| `explorador` | haiku | Buscar e inventariar (claves, versiones, ids, conteos, dónde vive algo). Solo lectura; devuelve líneas exactas. |
| `probador` | haiku | Levantar servidores, correr pruebas y reportar N/M con las fallas exactas. No edita. |
| `programador` | sonnet | Escribir y aplicar el parche de **una** app según el plan, y correr su autodiagnóstico. |
| `arquitecto` | opus | Planear lo que toca más de una app, datos compartidos, puente o migraciones, y revisar el diff antes del commit. |
| `auditor-clinico` | opus | Revisar contenido clínico, dosis y privacidad (LFPDPPP). Solo lectura: señala, no cambia. |

**Flujo:**
1. `explorador` hace el inventario.
2. `arquitecto` hace el plan si el cambio toca más de una app, datos, el puente o dosis.
3. `programador` aplica el parche, una app por llamada. Si las apps son independientes, en paralelo.
4. `probador` corre las pruebas.
5. `arquitecto` revisa el diff. Si cambió contenido clínico, también `auditor-clinico`.
6. Commit, push a `main` y resumen al médico.

## Forma de trabajo con el médico
- **«¿Qué sigue?»:** revisa lo publicado y `docs/Resident-Assist-plan.md`, y propone la siguiente versión con decisiones por defecto. Una pregunta como máximo.
- **«Adelante» / «siguiente paso»:** construye, prueba y haz commit. Push a `main` siempre.
- **Trabaja desde el iPhone** con la web de GitHub: dale instrucciones de 1-2-3, sin terminal.
- **Cierre:** qué hace la versión, qué probar en guardia y qué sigue. Actualiza `docs/Resident-Assist-plan.md`.
