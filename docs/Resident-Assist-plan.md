# Resident Assist — estado y decisiones (6 dic 2026, Hub v0.19)

> Plan vigente por fases: `docs/PLAN-MAESTRO.md`. Decisiones clínicas aprobadas: `docs/DECISIONES-MEDICO.md`.

## Publicado

| Pieza | Dónde | Versión |
|---|---|---|
| Hub | repo `edgargm331/residentassist` (GitHub Pages) → `https://residentassist.app/` | v0.19, 21 módulos activos (lanzador editorial Base44, logo Vara de Esculapio, biblioteca CIE-10 OMS offline con 14,259 códigos y barra lateral de escritorio compartida en `ra-ds-1.0.css`) |
| MG | `residentassist.app/apps/mg/` | v1.6.10 (105 pruebas, guía de protocolo legible en Recetas; alta de paciente nuevo en pocos toques: esenciales a la vista, «Más datos» plegable, «Guardar e ir a la nota» y la historia clínica abre en la sección que toca; aviso Beers 2023 de metocarbamol en ≥ 65 años, DM2, Lípidos ACC/AHA 2026 con PREVENT y seguimiento de HTA AHA/ACC 2025 en «Crónicos», autocompletado CIE-10 OMS, anonimizado estricto `ra-estricto` con RACore 1.1: vista previa «Esto es lo que va a la IA», sin «falso positivo» y falla cerrada; historia clínica NOM-004) |
| GyO | `residentassist.app/apps/gyo/` | v1.10 (54 pruebas, guía de protocolo legible en Recetas; anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA) |
| MI | `residentassist.app/apps/mi/` | v1.11 (57 pruebas, guía de protocolo legible en Recetas; anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA) |
| Pedi | `residentassist.app/apps/pedi/` | v1.12 (60 pruebas, guía de protocolo legible en Recetas; adrenalina IM en anafilaxia en la hoja PALS, tope de amoxicilina en OMA 2,000 mg por toma y 4,000 mg/día, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA) |
| Cx | `apps/cx/` | v1.11 (53 pruebas, guía de protocolo legible en Recetas; anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA) |
| Psiq | `apps/psiq/` | v1.10 (54 pruebas, guía de protocolo legible en Recetas; anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA) |
| Urg | `apps/urg/` | v1.10 (62 pruebas, protocolos de Recetas en 2 columnas con el cargado en dorado; anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA), Vision IA con recorte |
| Anest | `apps/anest/` | v1.9 (59 pruebas, protocolos en acordeón; anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA), Vision IA con recorte; Base44 completo, SOS conservado |
| Geri | `apps/geri/` | v1.8 (53 pruebas, guía de protocolo legible en Recetas; anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA) |
| ORL | `apps/orl/` | v1.7 (73 pruebas, guía de protocolo legible en Recetas; dosis pediátricas canónicas de amoxicilina en OMA y paracetamol, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA), derivada de MG |
| Oftalmo | `apps/oftalmo/` | v1.7 (71 pruebas, guía de protocolo legible en Tratamiento; anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA), derivada de MG |
| Radio | `apps/radio/` | v1.4 (54 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1), derivada de MG |
| Derma | `apps/derma/` | v1.2 (78 pruebas, guía de protocolo legible en Recetas; derivada de ORL; SCORTEN, DRESS, urticaria, escabiosis, acné, FTU, PASI, potencia de corticoides) |
| UCI | `apps/uci/` | v1.1 (76 pruebas, derivada de ORL, sin receta; ventilación PBW, APACHE II, SOFA, RASS/CPOT, sepsis, perfusiones con diluciones editables en `ra_v1_uci_diluciones`) |
| Recetario | `apps/receta/` | v1.22 (100 pruebas, hoja de plantilla legible: fármaco en tarjeta y datos en píldoras; catálogo alineado con las dosis canónicas y alerta renal de estatinas, inicio de sesión con PIN/Face ID, vista de escritorio 2 columnas, autocompletado CIE-10 OMS, recibe recetas de las especialidades, agenda de citas cifrada con aviso de empalme y comprobante PDF, solicitud de estudios y hoja de referencia NOM-004, controlados LGS art. 226, núcleo RACore 1.1, firma/logo/sello/marca cifrados, 403 genéricos y PDF local; sin IA) |
| Ritmo | `apps/ritmo/` | v1.0 (12 pruebas), diseño propio (no Base44); planificador del día + escenas de casa por webhook, sin datos clínicos |
| Resident Study | `apps/study/` | v0.4 (44 pruebas, tarjeta en Hub v0.15 y E2E, caché `study-v0.4` con 128 recursos; decisión del médico: corregir tras un error no cuenta como acierto): motor de estudio offline para residentes y especialistas, contenido por especialidad en `apps/study/contenido/<id>/` (esquema v1.1 retrocompatible en `ESQUEMA.md`). **15/15 especialidades activas** en `modulos.json`: 8 troncales Nivel 1 con ≥ 2 unidades (`tyo` 20 temas en 3 unidades; `mi`, `cx`, `gyo`, `pedi`, `urg`, `anest`, `mg` 8 temas en 2 unidades c/u) + 7 Nivel 2 (`psiq`, `geri`, `uci`, `oftalmo`, `orl`, `derma`, `radio` 4 temas c/u) = **104 temas en borrador**; resumen con `tabla_rapida`, `banderas_rojas` y `enlaces_assist`, tarjetas SM-2, preguntas de caso, casos interactivos con `error_critico`, selector rápido de especialidad agrupado por nivel, modo residente R1–R4 y especialista («Qué cambió», simulacro), respaldo cifrado propio `ra_v1_study_*`. Propuesta: `docs/PROPUESTA-Resident-Study-v0.1.md` |
| ENARM Assist | `apps/enarm/` | v1.0 (49 pruebas, tarjeta en Hub v0.16 y caso en la E2E, caché `enarm-v1.0`): simulacros 280/140/50 y especiales (inglés, GPC/NOM, urgencias) con pausa persistida, casos seriados con descarte de distractores, 66 perlas SM-2 en 6 mazos, diagnóstico de brecha por troncal; 24 casos / 80 reactivos en borrador. Notas: `docs/ENARM-Assist-v1.0.md` |
| USMLE Assist | `apps/usmle/` | v1.0 (54 pruebas, tarjeta en Hub v0.17 y caso en la E2E, caché `usmle-v1.0`; deriva de ENARM): Step 2 CK con formato 2026 (bloques de 30 min con candado, bolsa de descanso, 4–9 opciones), simulacros de 1, 8 y 16 bloques, ética y urgencias, perlas SM-2 en 6 mazos, diagnóstico por disciplina y sistema; 37 casos / 40 preguntas / 30 perlas en inglés, en borrador. Notas: `docs/USMLE-Assist-v1.0.md` |
| MIR Assist | `apps/mir/` | v1.1 (71 pruebas, tarjeta en Hub v0.19 y caso en la E2E, caché `mir-v1.1`; deriva de ENARM v1.4; escritorio con barra lateral y pantalla enfocada centrada): convocatoria 2026 (210 preguntas = 200 + 10 de reserva, 4 opciones, 270 min, +3/−1 con netas), «Dejar en blanco», «Duda» y «¿Te convino arriesgar?», simulacros completo/medio/mini, solo mis errores y preventiva, Plan de estudio 14 d + Ritmo, perlas SM-2 en 6 mazos, diagnóstico por área y asignatura; 30 casos / 31 preguntas / 24 perlas en español de España, en borrador. Notas: `docs/MIR-Assist-v1.0.md` |
| TyO | `apps/tyo/`, el Hub abre `./apps/tyo/`; datos migrados el 2 dic 2026 por el médico desde `tyoassistx.edgargm331.workers.dev` (se conserva solo como respaldo propio) | v66 (81 pruebas, tramadol en Grupo II) |
| Escriba clínico | `core/ra-scribe-1.0.js` + `.css` (núcleo; lo usa MG v1.6.13) | 1.0.0; fase E1 núcleo y fase E2 piloto en MG v1.6.13 (7 dic 2026; 12 pruebas internas + 14 en `pruebas/ra-scribe.test.cjs`): dictado o texto pegado → limpieza `prepareForAi` → vista previa → borrador NOM-004 y pendientes de guardia; sin audio, sin tocar el puente (filas 77–79). Siguiente: E3, una app por versión. `docs/PROPUESTA-ESCRIBA.md` |
| Puente | repo `tyoassist-v29` | **v33 desplegado** (commit ae09d06; confirmado en Cloudflare el 3 dic 2026). **v34 en `main` (commit 7d09044) con ORL, Oftalmología y Radiología; falta confirmar despliegue en Cloudflare**. **v35 en `main` (commit c02eabc) con Dermatología y Medicina Crítica; falta desplegar** |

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
    - **v1.7 · Salud mental y adicciones:** PHQ-9, GAD-7, tamizaje de riesgo suicida, AUDIT-C y tabaquismo (Fagerström y cesación).
    - **v1.8 · Prevención:**
      - Tamizajes por edad y sexo: mama (NOM-041), cervicouterino (NOM-014), colon y próstata.
      - Vacunación del adulto.
      - Planificación familiar con los criterios de elegibilidad de la OMS.
    - **v1.9 · Materno-infantil de primer nivel:** control prenatal (NOM-007) y niño sano (crecimiento OMS, hitos del desarrollo y cartilla de vacunación).
    - **v1.10 · Documentos:** certificado médico, constancia, incapacidad, y referencia y contrarreferencia con criterios.
    - **v1.11 · Más protocolos:**
      - IRA e influenza, y exacerbación de asma o EPOC ambulatoria.
      - Obesidad.
      - Adulto mayor: caídas y polifarmacia (Beers / STOPP-START).
      - Interacciones clave.
11. **Llevar la historia clínica a las demás apps**, cada una con su sección propia:
    - GyO: gineco-obstétricos.
    - Pedi: perinatales, desarrollo y vacunas.
    - Psiq: examen mental.
    - Geri: valoración geriátrica integral.
    - Anest: valoración preanestésica.
    - ORL y Oftalmo: exploración dirigida.
    - Radio: solicitud e indicación del estudio.
    - Urg: triaje.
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

- **Autodiagnóstico, en tema oscuro y claro:** MG 116/116 (v1.6.14, Escriba clínico piloto + envío de nota a Expediente, núcleo RACore 1.2, CIE-10 offline, historia clínica NOM-004), Cx 68/68 (v1.18, ficha rápida + nota a Expediente), GyO 75/75 (v1.19, ficha rápida + nota a Expediente), MI 76/76 (v1.19, ficha rápida + nota a Expediente), Pedi 76/76 (v1.21, ficha rápida + nota a Expediente), ORL 83/83 (v1.13, ficha rápida + nota a Expediente), Oftalmo 81/81 (v1.13, ficha rápida + nota a Expediente), Radio 64/64 (v1.10, ficha rápida + informe a Expediente), Derma 86/86 (v1.6, ficha rápida + nota a Expediente), UCI 85/85 (v1.6, ficha rápida + nota a Expediente), Psiq 62/62 (v1.14, nota a Expediente), Urg 69/69 (v1.13, ES5 + nota a Expediente), Geri 67/67 (v1.16, nota a Expediente), Anest 78/78 (v1.17, nota a Expediente), Recetario 127/127 (v1.28, Expediente Fase 1–4 + inbox de notas para 15 especialidades y `#modal-nota-import`), Ritmo 18/18 (v1.1, `APP_CATALOG` incluye MIR), Resident Study 59/59 (v0.9), ENARM 67/67 (v1.6, esquema 1.1 con dificultad), USMLE 67/67 (v1.3), MIR 71/71 (v1.1) y TyO 94/94 (v72, dentro de `apps/tyo/`, nota a Expediente). Todas las 15 apps clínicas integran Escriba clínico (Fases E1–E3 completas) y envían notas clínicas al Expediente del Recetario (fila 87).
- **Punta a punta (`pruebas/e2e_ra.cjs`), Hub y 21 módulos en un solo origen con el puente local:** 191/191 (7 dic 2026, Hub v0.19 con las 15 apps clínicas integradas con Escriba clínico). Cubre:
  - Perfil, puente y rol compartidos.
  - IA por especialidad.
  - Ninguna clave clínica sin prefijo.
  - Pacientes que no se mezclan.
  - Cachés separados.
- **2 dic, con el puente v33:** puente 93/93 y punta a punta 28/28.
- **Puente v33:** 93/93. Para TyO, las respuestas son idénticas a las del v31.
