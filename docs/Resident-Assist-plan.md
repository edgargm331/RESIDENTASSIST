# Resident Assist — estado y decisiones (8 dic 2026, Hub v0.20)

> Plan vigente por fases: `docs/PLAN-MAESTRO.md`. Decisiones clínicas aprobadas: `docs/DECISIONES-MEDICO.md`.

## Publicado

| Pieza | Dónde | Versión |
|---|---|---|
| Hub | repo `edgargm331/residentassist` (GitHub Pages) → `https://residentassist.app/` | v0.20, 21 módulos activos (lanzador editorial Base44, logo Vara de Esculapio, biblioteca CIE-10 OMS offline con 14,259 códigos, barra lateral compartida en `ra-ds-1.0.css` y métricas locales de piloto Modo A `core/ra-metrics-1.0.js` sin red ni datos de pacientes) |
| MG | `residentassist.app/apps/mg/` | v1.12 (148 pruebas, Materno-infantil `NOM-007`/`NOM-031`/CENSIA, Documentos clínicos `NOM-004 §9` [certificado/constancia/incapacidad/referencia], Protocolos ambulatorios [Obesidad `NOM-008`, Adulto mayor STEADI/Beers 2023, Respiratorio ambulatorio], botón «Estudiar este tema» `RAStudyLink 1.0`, Prevención del adulto, Salud mental y adicciones, piloto Escriba 1.1 con audio + nota a Expediente, 65 plantillas, CIE-10 OMS, `ra-estricto` RACore 1.2, historia clínica NOM-004) |
| GyO | `residentassist.app/apps/gyo/` | v1.22 (85 pruebas, botón «Estudiar este tema» `RAStudyLink 1.0`, Historia Clínica NOM-004 `RAHCUi 1.0` gineco-obstétrica, ficha rápida obstétrica, Escriba 1.1 audio/consentimiento/AbortController, nota a Expediente, anonimizado `ra-estricto`) |
| MI | `residentassist.app/apps/mi/` | v1.22 (86 pruebas, Historia Clínica NOM-004 `RAHCUi 1.0`, botón «Estudiar este tema» `RAStudyLink 1.0`, ficha rápida, Escriba 1.1 audio/consentimiento/AbortController, nota a Expediente, anonimizado `ra-estricto`) |
| Pedi | `residentassist.app/apps/pedi/` | v1.25 (87 pruebas, botón «Estudiar este tema» `RAStudyLink 1.0`, Historia Clínica NOM-004 `RAHCUi 1.0` perinatal/desarrollo/CENSIA, ficha rápida pediátrica, Escriba 1.1 audio consentimiento tutor, nota a Expediente, adrenalina IM PALS, tope amoxicilina OMA) |
| Cx | `apps/cx/` | v1.22 (79 pruebas, Historia Clínica NOM-004 `RAHCUi 1.0`, botón «Estudiar este tema» `RAStudyLink 1.0`, ficha rápida, Escriba 1.1 audio/consentimiento/AbortController, nota a Expediente, anonimizado `ra-estricto`) |
| Psiq | `apps/psiq/` | v1.18 (74 pruebas, botón «Estudiar este tema» `RAStudyLink 1.0`, Historia Clínica NOM-004 `RAHCUi 1.0` examen mental con candado anti-invención suicida, Escriba 1.1 audio apagado por defecto + candado suicida, SW `arrayBuffer()`, nota a Expediente) |
| Urg | `apps/urg/` | v1.17 (81 pruebas ES5, botón «Estudiar este tema» `RAStudyLink 1.0`, Historia Clínica NOM-004 `RAHCUi 1.0` triage/ABCDE, Escriba 1.1 audio/consentimiento/AbortController, SW `arrayBuffer()`, nota a Expediente, Vision IA) |
| Anest | `apps/anest/` | v1.21 (90 pruebas, botón «Estudiar este tema» `RAStudyLink 1.0`, Historia Clínica NOM-004 `RAHCUi 1.0` NOM-006 en `anest_hc`, Base44 + SOS, Escriba 1.1 audio/consentimiento/AbortController, SW `arrayBuffer()`, nota a Expediente, Vision IA) |
| Geri | `apps/geri/` | v1.20 (79 pruebas, botón «Estudiar este tema» `RAStudyLink 1.0`, Historia Clínica NOM-004 `RAHCUi 1.0` VGI, Escriba 1.1 audio/consentimiento/AbortController, SW `arrayBuffer()`, nota a Expediente, Beers / STOPP) |
| ORL | `apps/orl/` | v1.16 (93 pruebas, botón «Estudiar este tema» `RAStudyLink 1.0`, Historia Clínica NOM-004 `RAHCUi 1.0` exploración ORL, ficha rápida, Escriba 1.1 audio/consentimiento/AbortController, nota a Expediente, dosis pediátricas canónicas) |
| Oftalmo | `apps/oftalmo/` | v1.16 (91 pruebas, botón «Estudiar este tema» `RAStudyLink 1.0`, Historia Clínica NOM-004 `RAHCUi 1.0` exploración oftalmológica, ficha rápida, Escriba 1.1 audio/consentimiento/AbortController, nota a Expediente) |
| Radio | `apps/radio/` | v1.13 (74 pruebas, botón «Estudiar este tema» `RAStudyLink 1.0` desde informe/lectura, Historia Clínica NOM-004 `RAHCUi 1.0` solicitud e indicación -> `#radio-informe-input`, ficha rápida, Escriba 1.1 audio/consentimiento/AbortController, informe radiológico a Expediente) |
| Derma | `apps/derma/` | v1.9 (96 pruebas, Historia Clínica NOM-004 `RAHCUi 1.0`, botón «Estudiar este tema» `RAStudyLink 1.0`, ficha rápida, Escriba 1.1 audio/consentimiento/AbortController, nota a Expediente) |
| UCI | `apps/uci/` | v1.10 (96 pruebas, ajuste móvil 390 px en `.tag-badge`, Historia Clínica NOM-004 `RAHCUi 1.0`, botón «Estudiar este tema» `RAStudyLink 1.0`, ficha rápida, Escriba 1.1 audio/consentimiento/AbortController, nota a Expediente sin puente de recetas) |
| Recetario | `apps/receta/` | v1.29 (131 pruebas, alertas penicilina R1/anafilaxia + nitrato+PDE5 + doble anticoagulante, Expediente Fase 1–4: HC `RAHC 1.0`, consentimiento, LAB cifrado, gráficas SVG, Resumen PDF, `#importar-nota` universal 15 esp., bóveda cifrada, 65 plantillas, 403 genéricos, sin IA) |
| Ritmo | `apps/ritmo/` | v1.1 (18 pruebas), diseño morado propio; planificador, Rol de guardias y escenas vía `core/ra-ritmo-1.0.js` |
| Resident Study | `apps/study/` | v1.0 (64 pruebas, caché `study-v1.0` con 145 recursos; audio offline del resumen `speechSynthesis` con velocidad persistida en `ra_v1_study_audio_rate`, enlace directo `#mod=&tema=` con «Volver a `<corto>`»; Plan 14 días + Ritmo, modo R1–R4 y especialista, tarjetas SM-2, cuestionarios, casos interactivos con `error_critico`, **15/15 especialidades activas y 120 temas** [10 TyO U1 en revisión, 110 en borrador], `ra_v1_study_*` + `core/ra-study-link-1.0.js`) |
| ENARM Assist | `apps/enarm/` | v1.11 (72 pruebas + integridad, tarjeta en Hub y caso en la E2E, caché `enarm-v1.11`): simulacros 280/140/50 y especiales (inglés, GPC/NOM, urgencias) con pausa persistida, Plan de estudio + Ritmo, filtro y desglose por dificultad (F/M/D 84/140/56), casos seriados con descarte de distractores, 66 perlas SM-2 en 6 mazos, diagnóstico de brecha por troncal; 94 casos / 280 reactivos en borrador. Notas: `docs/ENARM-Assist-v1.0.md` |
| USMLE Assist | `apps/usmle/` | v1.0 (54 pruebas, tarjeta en Hub v0.17 y caso en la E2E, caché `usmle-v1.0`; deriva de ENARM): Step 2 CK con formato 2026 (bloques de 30 min con candado, bolsa de descanso, 4–9 opciones), simulacros de 1, 8 y 16 bloques, ética y urgencias, perlas SM-2 en 6 mazos, diagnóstico por disciplina y sistema; 37 casos / 40 preguntas / 30 perlas en inglés, en borrador. Notas: `docs/USMLE-Assist-v1.0.md` |
| MIR Assist | `apps/mir/` | v1.1 (71 pruebas, tarjeta en Hub v0.19 y caso en la E2E, caché `mir-v1.1`; deriva de ENARM v1.4; escritorio con barra lateral y pantalla enfocada centrada): convocatoria 2026 (210 preguntas = 200 + 10 de reserva, 4 opciones, 270 min, +3/−1 con netas), «Dejar en blanco», «Duda» y «¿Te convino arriesgar?», simulacros completo/medio/mini, solo mis errores y preventiva, Plan de estudio 14 d + Ritmo, perlas SM-2 en 6 mazos, diagnóstico por área y asignatura; 30 casos / 31 preguntas / 24 perlas en español de España, en borrador. Notas: `docs/MIR-Assist-v1.0.md` |
| TyO | `apps/tyo/`, el Hub abre `./apps/tyo/`; datos migrados el 2 dic 2026 por el médico desde `tyoassistx.edgargm331.workers.dev` (se conserva solo como respaldo propio) | v75 (103 pruebas, tramadol en Grupo II, Escriba 1.1 audio/consentimiento/AbortController con contrato puente v31, nota a Expediente y botón «Estudiar este tema» `RAStudyLink 1.0`) |
| Escriba clínico | `core/ra-scribe-1.0.js` (inmutable `1.0.0` como legado en `pruebas/ra-scribe.test.cjs`) y `core/ra-scribe-1.1.js` + `.css` (completo en las **15/15 apps clínicas**: `MG v1.6.15`, `Cx v1.20`, `GyO v1.20`, `MI v1.20`, `Pedi v1.23`, `ORL v1.14`, `Oftalmo v1.14`, `Radio v1.11`, `Derma v1.7`, `UCI v1.7`, `Anest v1.19`, `Psiq v1.16` audio apagado por defecto, `Geri v1.18`, `Urg v1.15` y `TyO v74`) | 1.0.0 + `1.1.0` (consentimiento, IndexedDB TTL 24 h, candado Whisper y AbortController 45 s; filas 89–92). Con `Puente v36` (`560534f` + `cbf2ae6`) en `origin/main` de `tyoassist-v29`, pendiente despliegue Cloudflare. |
| Puente | repo `tyoassist-v29` | **v33 desplegado** (commit ae09d06; confirmado en Cloudflare el 3 dic 2026). **v34 (`7d09044`), v35 (`c02eabc`) y v36 (`560534f`, `task:"transcribir"` solo Whisper) en `main`; falta desplegar en Cloudflare** |

Los repos de origen de cada especialidad son `mgassist`, `CXASSIST`, `GYOASSIST`, `MIASSIST`, `PEDIA-ASSIST`, `PSYCHASSIST`, `URG-ASSIST`, `ANEST-ASSIST`, `GERIASSIST` y `tyoassist`. Siguen en v1.0 y en su `*.workers.dev`; lo vigente vive en `residentassist/apps/`.

## Decisiones

- **Un solo origen, datos separados.**
  - **Compartido (`ra_v1_`):** `theme`, `med_*` (nombre, título profesional, cédula, institución del título → `med_titulo`, unidad, domicilio, teléfono), `conn_mode`, `proxy_url`, `proxy_token`, `apikey`, `model`, `rol` y `hist_ttl`.
  - **Clínico de cada app:**
    - MG, Cx, GyO, MI y Pedi: `ra_v1_<app>_fichas`, `_active_ficha`, `_history` y `_modules`.
    - Psiq: `ra_v1_psiq_*` (más su copia en `ra_v1_doctor_profile` y `ra_v1_ai_bridge`).
    - Urg: `ra_v1_urg_*` (patients, active_patient, purge_hours, backup_meta, doctor, ai, history, labs, draft).
    - Geri: `ra_v1_geri_*` (px_list, px_active, hist, doc, ai).
    - Anest: `anest_*`. Ahora también lee y escribe `ra_v1_med_*`, `ra_v1_proxy_*` y `ra_v1_theme`.
    - TyO: `tyo_*`, para siempre. El Hub le escribe el perfil, el tema y el puente en `tyo_*`.
- **Rol compartido (cada N días desde una fecha):**
  - Todas escriben `cada` e `inicio`, y además sus propios nombres: `pattern`/`anchor` (Psiq, Urg) y `freq`/`start` (Geri).
  - Al leer, todas toman primero `cada` e `inicio`.
  - Anest marca el rol día por día (G/P/Q) en `anest_rol_v1`, y TyO usa `tyo_rol_v60`: los dos quedan aparte.
- **Migración v1.0 → v1.1:** solo fuera de `/apps/` (en `*.workers.dev`), una vez, copiando y borrando la clave vieja después de verificar.
- **Respaldo:** 600,000 iteraciones en todas. Cada una lee los suyos de 120,000; Urg y Anest ya usaban 600,000.
- **Puente v33** (sin publicar):
  - Agrega Geriatría.
  - Acepta el texto que manda Urg en `note`/`context`. Con el v32 la IA de Urg falla: llega sin contenido.
  - Acepta `imageMimeType` (Geri) y agrega una indicación corta por `action`/`task`.
  - Para TyO sigue idéntico al v31.
- **Correcciones clínicas y de privacidad:**
  - Cx v1.1: con alergia a betalactámicos ya no indica redosificar cefazolina; ahora indica clindamicina cada 6 h.
  - Urg v1.1: el nombre tras «Paciente:» con mayúscula no se anonimizaba antes de ir a la IA; ya se convierte en iniciales.
  - Cx v1.2 (2 dic 2026, decisión del médico): la clase ATLS sale de la tabla de signos (FC 128, PAS 85, FR 32, confuso = clase III). El índice de choque ≥ 1.4 ya no sube a clase IV: se muestra como aviso de transfusión masiva (Mutschler, Crit Care 2013).
  - Psiq v1.2: «Institución / Universidad» se comparte como `med_titulo`; en la v1.1 iba a `med_unidad`.

## Pendientes

0. ~~**Estilo «Suave» en todas las apps**~~ hecho (4 dic 2026, pedido del médico con referencias visuales, misma paleta y fuentes): Recetario v1.16, Hub v0.10, MG v1.5.10, GyO/MI/Pedi/Psiq v1.9, Cx v1.10, ORL/Oftalmo v1.5, Radio v1.4, Urg v1.6, Geri v1.7, Anest v1.8. CSS en `herramientas/parches/estilo_suave.css` (Recetario) y `estilo_suave_A.css` (plantilla A). Ritmo (diseño propio) y TyO (otro repo) no cambian.

1. ~~**Publicar el puente v33**~~ hecho (3 dic 2026). En `tyoassist-v29`, para que la IA de Urg funcione y Geri tenga su prompt.
2. ~~**Mudar TyO**~~ hecha (2 dic 2026): respaldo recuperado en `residentassist.app/apps/tyo/`, perfil/receta/rol/pacientes revisados por el médico, tarjeta del Hub en `./apps/tyo/`.
3. **Cx, resto del índice de choque:** un IC ≥ 1.0 todavía sube a clase III y uno ≥ 0.9 a clase II. Solo se aprobó quitarlo de la clase IV; si la tabla de signos debe mandar en todas las clases, es decisión del médico.
4. ~~**Anest, segunda parte de la homologación**~~ hecha en v1.2 (2 dic): íconos de línea, marca con `icon.svg`; el SOS se conserva como píldora roja con sirena (decisión del médico).
5. ~~**390 px del Hub**~~ y ~~**contrastes bajos del Hub (axe)**~~ hechas en Hub v0.5 (2 dic 2026).
6. ~~**Ya venía así:** el chip de paciente de las apps v1.x no se actualiza al abrirlas~~ corregido en la plantilla A (MG v1.3, Cx v1.4, GyO, MI y Pedi v1.3): `loadFichas()` llama a `updatePxIndicators()`. Revisado (4 dic 2026): Urg, Geri, Anest y Psiq ya actualizan el chip al abrir; Psiq v1.7 homologa el id `px-chip-lbl` y agrega aria-label.
7. **Confirmar el despliegue del puente v34 y v35** en Cloudflare (v34: ORL, Oftalmología y Radiología; v35: Dermatología y Medicina Crítica; hasta entonces la IA de esas 5 apps no tiene su prompt por especialidad).
7b. ~~**Derma Assist v1.0 y UCI Assist v1.0**~~ hechas (5 dic 2026, 75 pruebas cada una; Hub v0.11, 17 activas; propuestas en `docs/PROPUESTA-DERMA-v1.0.md` y `docs/PROPUESTA-CRITICA-v1.0.md`).
7c. **Resident Study v0.4** publicada (5 dic 2026) en `apps/study/` con 15/15 especialidades activas (8 troncales con ≥ 2 unidades + 7 Nivel 2) y 104 temas en borrador (esquema v1.1 retrocompatible). Pendientes:
   - Hoja de revisión: `docs/revision-study-tyo/LEEME.md` (se regenera con `node herramientas/study/revision.cjs tyo`). El médico revisa y aprueba los 104 temas (cada uno queda `"estado": "aprobado"` con fecha); los puntos «POR PRECISAR» de cada tema son la lista de revisión.
   - ~~Tarjeta de Study en el Hub y su caso en `pruebas/e2e_ra.cjs`~~ hecha (5 dic 2026, Hub v0.15).
   - v0.5: audio del resumen (`speechSynthesis`), algoritmos/diagramas, «Explícalo tú» con IA (requiere `specialty` de estudio en el puente) y botón «Estudiar este tema» desde cada app Assist (`apps/study/#tema=<slug>`).
   - ~~Decisiones del médico que dejó la auditoría clínica~~ resueltas (5 dic 2026, «Corazón y no cuenta»: extremidad a la altura del corazón; corregir tras un error no cuenta como acierto, v0.1.1). Texto original: posición de la extremidad en síndrome compartimental (la app enseña «a la altura del corazón»; el texto de BOAST 2025 dice «limb elevated»), y si las opciones de «rescate» de los casos interactivos (corregir tras un error) cuentan como acierto. La auditoría ya corrigió FLOW, WRIST, tiempos BOAST 2017, EAC a 36 h, enoxaparina tras neuroaxial (ASRA 2018) y los años de AAOS DDH 2022, BOAST compartimental 2025, ATLS 11.ª 2025, NICE CG124 2023 y AAOS/METRC 2022.
7d. **ENARM Assist v1.0** publicada (5 dic 2026) y enlazada en el Hub v0.16. Banco en borrador (24 casos, 80 reactivos, 66 perlas).
   - Decisiones del médico (POR PRECISAR): potasio 3.3 vs 3.5 en CAD, AAS 81 vs 150 mg, volumen del Plan B, edades CENSIA, códigos y años de GPC.
   - `pruebas/e2e_ra.cjs` con ENARM: 164/164 (5 dic 2026, puente local).
   - v1.1: ampliar el banco (meta ≥ 280 reactivos para un simulacro completo real) y aprobar casos.
7e. **MIR Assist y USMLE Assist:** propuesta v0.1 en `docs/PROPUESTA-MIR-USMLE-v0.1.md` (5 dic 2026), aprobada con «USMLE primero» (6 dic 2026).
   - **USMLE Assist v1.0** publicada (6 dic 2026) en `apps/usmle/`, enlazada en el Hub v0.17: formato Step 2 CK 2026 (bloques de 30 min con candado, bolsa de descanso de 55 min, 4–9 opciones), reparto por disciplina, banco en inglés en borrador (37 casos, 40 preguntas, 30 perlas) auditado por `auditor-clinico`. Notas: `docs/USMLE-Assist-v1.0.md`.
   - v1.1: interruptor «Interface in English» y ampliar el banco a 140 preguntas (7 bloques) por lotes aprobados. Después: Step 1 y Step 3 Día 1.
   - **MIR Assist v1.0** publicada (6 dic 2026, pedido del médico) en `apps/mir/`, enlazada en el Hub v0.19: deriva de ENARM v1.4 por script (`patch_mir_v1.0.py`); banco por `build_mir_banco_v1.0.py`, auditado por `auditor-clinico` (1 crítico corregido: cribado colorrectal 50–74, Orden SND/356/2026). **MIR v1.1** (mismo día): pantalla enfocada centrada en escritorio, igual que ENARM v1.5 y USMLE v1.3 (`patch_mir_v1.1.py`). v1.2: ampliar a 210 preguntas por lotes aprobados, imágenes y pesos por asignatura.
8. **Pendientes clínicos del médico (POR PRECISAR):**
   - **ORL:** reducción de prednisona en hipoacusia súbita; esteroide en parálisis de Bell en menores de 16 años.
   - **Oftalmo:** tope de acetazolamida en el día 2; dosis inicial de manitol; tope de prednisona en arteritis de células gigantes (60 u 80 mg); antibiótico del Cuadro Básico para conjuntivitis.
   - **Radio:** premedicación IV pediátrica.
   - ~~**Derma:** tope pediátrico de adrenalina; potencia media del corticoide~~ resueltos (5 dic 2026: 0.3 mg < 12 años en Urg v1.7 y Derma v1.1; mometasona 0.1 % en Recetario v1.18).
   - ~~**UCI:** rangos de midazolam y fentanilo~~ resueltos (UCI v1.1: iguales a Urg).
   - ~~**MG:** regla renal de estatinas; metas de glucosa del adulto mayor~~ resueltas (MG v1.6.2: KDIGO 2013 y ADA 2026).
   - **MG:** «Grado» → «Etapa» en `calcHta()`; amlodipino en embarazo.
   - Lista completa y vigente: `docs/DECISIONES-MEDICO.md` → «Pendientes de decisión».
   - ~~**ORL, Oftalmo y Radio:** citar la GPC que corresponda~~ hecho (4 dic 2026, v1.3 de las tres; detalle en `docs/AUDITORIA-GPC-ORL-OFT-RADIO.md`). Las diferencias de dosis GPC frente a guía internacional (Bell, rinosinusitis, otitis externa, faringoamigdalitis) las decide el médico. No enlazar `cenetec-difusion.com` (ya no es del CENETEC; lo vigila `pruebas/dominios-prohibidos.test.cjs`).
10. **Hoja de ruta de MG «al más alto nivel» (3 dic 2026).** Se hace una versión por bloque; cada bloque clínico pasa por el auditor clínico y por la aprobación escrita del médico.
    - ~~**v1.5 · Historia clínica completa NOM-004:**~~ hecha (3 dic 2026, MG v1.5, clave `ra_v1_mg_hc`).
      Esquema común para las 14 apps, compatible con el futuro expediente. Se guarda solo en el teléfono, no va a la IA y se puede imprimir o exportar a PDF.
    - **v1.6 · Crónicos:**
      - ~~DM2: metas, metformina según TFG, inicio y titulación de insulina basal.~~ hecha (4 dic 2026, MG v1.6, 74 pruebas).
      - ~~Dislipidemia: riesgo ASCVD (PCE 2013), indicación de estatina (ACC/AHA 2018), metas de LDL (ESC/EAS 2019) y receta de estatina.~~ hecha (4 dic 2026, MG v1.6.1, 80 pruebas); migrada a ACC/AHA 2026 con PREVENT el 5 dic 2026 (misma versión, 85 pruebas).
      - ~~Seguimiento de HTA: etapa AHA/ACC 2025, tomas en casa, meta, escalones, K/TFG y recetas.~~ hecho (5 dic 2026, MG v1.6.4; la v1.6.3 fue la biblioteca CIE-10). Pendientes: «Grado» → «etapa» en `calcHta()` y amlodipino en embarazo (ver `docs/PROPUESTA-MG-v1.6.3-HTA.md`).
      - ~~Metas de glucosa del adulto mayor por estrato~~ aprobadas (MG v1.6.2, ADA 2026 Tabla 13.1: 80–130 / 90–150 / 100–180).
    - ✅ **v1.7 · Salud mental y adicciones:** PHQ-9, GAD-7, tamizaje de riesgo suicida C-SSRS + NOM-025, AUDIT-C y tabaquismo (Fagerström + Consejería 5A), hecha el 8 dic 2026 (fila 95; fármacos siguen `POR PRECISAR`).
    - ✅ **v1.8 · Prevención:**
      - Tamizajes por edad y sexo: mama (NOM-041), cervicouterino (NOM-014), colon y próstata (NOM-048).
      - Vacunación del adulto (CENSIA / ACIP, candado vacunas vivas en embarazo/inmunocompromiso).
      - Planificación familiar con los criterios médicos de elegibilidad de la OMS (OMS MEC / NOM-005). Hecha el 8 dic 2026 (fila 97).
    - ✅ **v1.9 · Botón «Estudiar este tema» (`RAStudyLink 1.0`):** conexión contextual hacia `Resident Study v1.0` (fila 100).
    - ✅ **v1.10 · Materno-infantil de primer nivel (`2342b7c`, 139 pruebas):** control prenatal (`NOM-007`, AAS 150 mg/noche, Rh− anti-D, candados hipertensión/Coombs+/alarma) y niño sano (`NOM-031`, vacunación CENSIA, hitos del desarrollo, candado miel `< 12 m`).
    - ✅ **v1.11 · Documentos clínicos (`6df54b5`, 143 pruebas):** certificado médico (candado exploración presencial), constancia, propuesta de incapacidad (cláusula IMSS/ISSSTE) y hoja de referencia y contrarreferencia (`NOM-004 §9`).
    - ✅ **v1.12 · Protocolos ambulatorios clave (`2ce9309`, 148 pruebas):**
      - IRA, influenza, asma y EPOC ambulatorio con candado `SpO2 < 92 %` (EPOC `< 88 %`) / `FR ≥ 30` (abasto `POR PRECISAR`).
      - Obesidad (`NOM-008`, estatura baja, cintura IDF, fármacos `POR PRECISAR`).
      - Adulto mayor: caídas (`STEADI`), polifarmacia y Beers 2023.
      - Interacciones críticas (`Triple Whammy`, `nitrato+PDE5`, `doble anticoagulación`).
11. ✅ **Historia clínica NOM-004 en las 15/15 apps clínicas** (`MG` y `TyO` nativas + 13 vía `core/ra-hc-ui-1.0.js`, filas 98, 99 y 104):
    - Tanda 1 (`GyO v1.21`, `Pedi v1.24`, `ORL v1.15`, `Oftalmo v1.15`, `Radio v1.12`); Tanda 2 (`Psiq v1.17`, `Geri v1.19`, `Anest v1.20`, `Urg v1.16`); y Tanda 3 (`MI v1.22`, `Cx v1.22`, `Derma v1.9`, `UCI v1.10` / `v1.9`).
12. **Recetario independiente (`apps/receta/`, plan en `docs/PLAN-RECETARIO.md`):**
    - ~~**Fase 0 y v1.0**~~ hechas (4 dic 2026): `apps/receta/` v1.0 con bóveda cifrada AES-GCM por frase + código de recuperación de 24 caracteres, firma dibujada cifrada (solo ordinarias; controlados II/III y antibióticos con firma autógrafa), 402 genéricos en `catalogo.js`, alertas RIS art. 29–30/COFEPRIS, PDF `jsPDF`, 34 pruebas y Hub v0.7. ~~**v1.1**~~ hecha (4 dic 2026: logo, sello y marca de agua cifrados en `ra_v1_receta_imgs` <= 60 KB c/u en PDF y copia impresa, 39 pruebas). ~~**v1.2**~~ hecha (4 dic 2026: corrección regulatoria de controlados según la LGS: tramadol y benzodiacepinas Grupo II, fenobarbital Grupo III, metilfenidato y buprenorfina Grupo I bloqueados; 41 pruebas). ~~**v1.3**~~ hecha (4 dic 2026: solicitud de estudios `E-000001` y hoja de referencia `REF-000001` (NOM-004 7.3) cifradas en `ra_v1_receta_estudios` y `ra_v1_receta_referencias`, PDF con membrete, firma y sello, Historial por tipo; 48 pruebas). ~~**v1.3.1**~~ hecha (4 dic 2026: el autodiagnóstico toma instantánea de memoria y de `ra_v1_*` y la restaura siempre; pruebas 32 y 37 corregidas; 49 pruebas). ~~**Hub v0.8**~~ hecho (4 dic 2026: restaurar respaldo pide revisión antes de escribir, avisa de bóveda distinta del Recetario, revierte si falla `setItem` y ofrece «Deshacer» en memoria). ~~**v1.4**~~ hecha (4 dic 2026: agenda de citas cifrada en `ra_v1_receta_agenda`, «Agenda de hoy» en Inicio, vista por día y semana, aviso de empalme y comprobante de cita en PDF; 57 pruebas). ~~**v1.5**~~ hecha (4 dic 2026: importar recetas de las especialidades por `sessionStorage["ra_v1_receta_inbox"]` con TTL de 10 min, validación con lista blanca, mapeo al catálogo (`RX_ALIAS`), grupo más restrictivo, unión de datos del paciente en las alertas, registro de receta 1.1.0 con `origen` y «Volver a <app>»; 66 pruebas). Siguiente: emisores en las especialidades (MG v1.5.6 primero). Pendiente afinar los puntos `POR PRECISAR` del catálogo en consulta.
13. ~~**Grupos de controlados conforme a la LGS**~~ hecho (4 dic 2026): Recetario v1.2, MG v1.5.5, Cx v1.8, GyO/MI/Pedi v1.7, Psiq v1.6, Geri v1.5 y Anest v1.6. Art. 226: Grupo I = estupefacientes del art. 234 (metilfenidato, buprenorfina, morfina, etc.; recetario especial); Grupo II = arts. 245-III y 251 (benzodiacepinas y tramadol desde la reforma DOF 15 ene 2026, vigente 14 jul 2026; receta retenida, 30 días, máx. 2 presentaciones); Grupo III = arts. 245-IV y 252 (fenobarbital, hasta 3 surtidos). **POR PRECISAR:** zolpidem (se maneja como II) y fundamento de tapentadol (bloqueado como I). **Falta TyO** (se corrige en `edgargm331/tyoassist`: tramadol sigue en Grupo III).
9. **Idea en refinamiento: tipografía clásica (diseño del médico en Google Stitch, 3 dic 2026).** El proyecto «Resident Assist Base44» en Stitch del médico propone:
   - Crimson Pro (serifa editorial) en títulos y encabezados, y Commissioner en texto y controles, sobre la paleta negra y dorada Base44.
   - Pantallas ya diseñadas: Hub v0.6 y Perfil del Médico, cada una en móvil y en escritorio.
   - Al implementarla:
     - Las fuentes se guardan dentro del repo (licencia OFL) y no se cargan de Google Fonts, porque la regla es sin CDN.
     - El cambio se hace una app por versión.
     - El código de Stitch sirve solo como referencia visual y se reescribe en HTML y CSS sin dependencias.
   - Estado: **el médico la sigue refinando; no implementar hasta que lo pida.**

## Pruebas (5 dic 2026)

- **Autodiagnóstico, en tema oscuro y claro (8 dic 2026):** MG 148/148 (v1.12, Materno-infantil + Documentos clínicos NOM-004 + Protocolos ambulatorios Obesidad/Adulto mayor/Respiratorio + botón «Estudiar este tema» `RAStudyLink 1.0` + Prevención 3 + Salud mental 5 + Escriba 1.1 + nota a Expediente, RACore 1.2, CIE-10 offline, HC NOM-004), Cx 79/79 (v1.22, HC NOM-004 `RAHCUi 1.0` + `RAStudyLink 1.0` + Escriba 1.1 + ficha rápida + nota a Expediente), GyO 85/85 (v1.22, `RAStudyLink 1.0` + HC NOM-004 + Escriba 1.1 + ficha rápida + nota a Expediente), MI 86/86 (v1.22, HC NOM-004 `RAHCUi 1.0` + `RAStudyLink 1.0` + Escriba 1.1 + ficha rápida + nota a Expediente), Pedi 87/87 (v1.25, `RAStudyLink 1.0` + HC NOM-004 + Escriba 1.1 tutor + ficha rápida + nota a Expediente), ORL 93/93 (v1.16, `RAStudyLink 1.0` + HC NOM-004 + Escriba 1.1 + ficha rápida + nota a Expediente), Oftalmo 91/91 (v1.16, `RAStudyLink 1.0` + HC NOM-004 + Escriba 1.1 + ficha rápida + nota a Expediente), Radio 74/74 (v1.13, `RAStudyLink 1.0` + HC NOM-004 + Escriba 1.1 + ficha rápida + informe a Expediente), Derma 96/96 (v1.9, HC NOM-004 `RAHCUi 1.0` + `RAStudyLink 1.0` + Escriba 1.1 + ficha rápida + nota a Expediente), UCI 96/96 (v1.10, ajuste móvil 390 px + HC NOM-004 `RAHCUi 1.0` + `RAStudyLink 1.0` + Escriba 1.1 + ficha rápida + nota a Expediente), Psiq 74/74 (v1.18, `RAStudyLink 1.0` + HC NOM-004 + Escriba 1.1 audio apagado por defecto + SW drain + nota a Expediente), Urg 81/81 (v1.17, ES5 + `RAStudyLink 1.0` + HC NOM-004 + Escriba 1.1 + SW drain + nota a Expediente), Geri 79/79 (v1.20, `RAStudyLink 1.0` + HC NOM-004 + Escriba 1.1 + SW drain + nota a Expediente), Anest 90/90 (v1.21, `RAStudyLink 1.0` + HC NOM-004 en `anest_hc` + Escriba 1.1 + SW drain + nota a Expediente), Recetario 131/131 (v1.29, alertas penicilina R1/anafilaxia + nitrato+PDE5 + doble anticoagulante, Expediente Fase 1–4 + inbox de notas para 15 especialidades y `#modal-nota-import`), Ritmo 18/18 (v1.1, `APP_CATALOG` incluye MIR), Resident Study 65/65 (v1.0, audio offline + deep-link `#mod=&tema=`), ENARM 75/75 (v1.12, esquema 1.1, 1,708 reactivos / 547 casos en borrador F/M/D 506/903/299), USMLE 73/73 (v1.4), MIR 71/71 (v1.1) y TyO 103/103 (v75, dentro de `apps/tyo/`, `RAStudyLink 1.0` + Escriba 1.1 + contrato puente v31 + nota a Expediente). Todas las **15/15 apps clínicas** integran `Escriba 1.1` (Psiq con audio apagado por defecto), envían notas clínicas al Expediente del Recetario (fila 87), conectan hacia **`Resident Study v1.0`** mediante `RAStudyLink 1.0` (filas 100–101) e integran **Historia Clínica NOM-004** (2 nativas MG/TyO + 13 `RAHCUi 1.0`, filas 98, 99 y 104).
- **Punta a punta (`pruebas/e2e_ra.cjs`), Hub y 21 módulos en un solo origen con el puente local:** 212/212 (8 dic 2026, Hub v0.20 con `RAMetrics 1.0` Modo A; incluye HC NOM-004 completa **15/15**, `MG v1.12` [Materno-infantil, Docs NOM-004 y Protocolos ambulatorios], `Resident Study v1.0` audio/deep-link, `RAStudyLink 1.0` completo en **15/15 apps clínicas**, `Recetario v1.29`, `ENARM v1.12` [1,708 reactivos en borrador], caché/offline y Escriba `1.1` completo en **15/15 apps clínicas**). Auditoría visual (`pruebas/visual_all_apps.cjs`): 88/88 (Hub + 21 apps); pruebas unitarias (`node --test pruebas/*.test.cjs herramientas/hc/ra-hc.test.cjs`): 194/194. Cubre:
  - Perfil, puente y rol compartidos.
  - IA por especialidad.
  - Ninguna clave clínica sin prefijo.
  - Pacientes que no se mezclan.
  - Cachés separados.
- **2 dic, con el puente v33:** puente 93/93 y punta a punta 28/28.
- **Puente v33:** 93/93. Para TyO, las respuestas son idénticas a las del v31.
