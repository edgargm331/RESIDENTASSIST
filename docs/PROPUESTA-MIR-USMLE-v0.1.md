# Propuesta — MIR Assist y USMLE Assist v0.1 (5 dic 2026)

Estado: **aprobada con «USMLE primero»** (médico, 6 dic 2026). **USMLE Assist v1.0 construida** (ver `docs/USMLE-Assist-v1.0.md`). **MIR Assist v1.0 construida** el mismo día a pedido del médico (ver `docs/MIR-Assist-v1.0.md`).

Ajustes al construir la v1.0:
1. El descanso mínimo del Step 2 CK es **55 min** (usmle.org).
2. El reparto se hace por las **5 disciplinas oficiales** del Step 2 CK y el sistema queda como etiqueta, porque los pesos por sistema no se pudieron leer de forma confiable.
3. Los campos del banco conservan los nombres de ENARM (`reactivos`, `vineta`, `opciones`…) para poder portar arreglos entre apps.
4. El interruptor «Interface in English» pasa a la v1.1 (una versión = un cambio).

Origen: el 5 dic 2026 el médico preguntó si se puede hacer algo como ENARM Assist (v1.1, 50 pruebas) para el **MIR** (España) y el **USMLE** (Estados Unidos). Sí se puede: el motor de ENARM se reusa casi completo. El trabajo pesado es **redactar los bancos**, siempre en borrador y aprobados por el médico.

---

## 1. Inventario del motor de ENARM (`apps/enarm/`)

Archivos: `index.html` (125 KB, 1,345 líneas), `enarm-schema-1.0.js`, `scripts/validate-enarm.mjs`, `data/*.json` (6 bancos + `manifest-index.json`), `sw.js` (`enarm-v1.1`), `manifest.json`, `icon.svg`.

### 1.1 Genérico (se reusa tal cual)
| Pieza | Dónde | Nota |
|---|---|---|
| Almacenamiento `lsGet`/`lsSet`, `K()`/`KE()` con prefijo | `index.html:474-485` | Solo cambia `prefix` |
| Repaso espaciado SM-2 (idéntico a Resident Study), 15 perlas nuevas por día | `sm2()`, `index.html:510` | Sin cambios |
| Reparto por residuo mayor (`cuotas`) y `tomar()` que mantiene juntos los casos seriados | `index.html:614-652` | Sin cambios |
| Reloj que solo corre con la app visible, guardado cada 5 s, pausa persistida (`sim_activo`) | motor de simulacro | Sin cambios |
| Mapa de navegación, marcar pregunta, revisión al final, fatiga por cuartil | `calificar()` y vistas | Sin cambios |
| Semáforo rojo/ámbar/verde y «punto débil» (subtema con menor acierto y ≥ 3 intentos) | `index.html:588-594`, `1054` | Sin cambios |
| Filtros: errores, no resueltos, alto rendimiento | `filtrarCasos()` | Sin cambios |
| «Mis perlas» desde errores, mazos con descripción | `index.html:700`, `1003-1014` | Sin cambios |
| Respaldo cifrado (RACore 1.1, AES-GCM 256, PBKDF2 600,000) | RACore | Cambian formato y AAD |
| Validación de privacidad (sin CURP/NSS/correo/teléfono en viñetas) | `enarm-schema-1.0.js:21-26` | Se agregan patrones de cada país |
| Validador CLI sin dependencias y revisión de `sw.js` | `validate-enarm.mjs` | Se deriva por app |
| Autodiagnóstico con banco sintético y memoria temporal | `index.html:1210-1290` | Se adapta a cada formato |
| Interfaz Base44, 5 pestañas, hojas modales, sin `alert`/`confirm` | todo | Sin cambios |

### 1.2 Propio del ENARM (hay que parametrizar o reemplazar)
| Pieza | Dónde | Qué cambia |
|---|---|---|
| `ENARM_CFG` (id, versión, caché, prefijo, pruebas, `segPorReactivo = 300·60/280`) | `index.html:474` | Un `EXAM_CFG` por app |
| `MODOS`: 280/140/50 y especiales inglés, GPC/NOM, urgencias | `index.html:625-632` | Formatos de cada examen (sección 2) |
| `DIST` 37/22/22/19 y 13 % inglés | `index.html:624`, `636` | Áreas del MIR y sistemas del USMLE |
| `BUCKETS`, `BNOM`, `BCORTO` (MI, Pedi, GyO, Cx, Inglés) | `index.html:499-501` | Áreas propias |
| `ESPECIALIDADES` mexicanas (perfil «a qué aspiras») | `index.html:503` | Especialidades MIR / *specialties* de EE. UU. |
| `ASSIST_NOM` y `enlace_assist` a las apps mexicanas | `index.html:502`, `821` | Se quita (las apps citan guías mexicanas) |
| Puntaje = % de aciertos, sin respuesta = incorrecta | `calificar()` | MIR penaliza; USMLE no |
| 4 opciones fijas (`LETRAS = A–D`) | `index.html:498`, esquema | USMLE usa de 4 a 9 opciones |
| Esquema: `TRONCALES`, `enarm_alto_rendimiento`, `gpc_ref`, `nom_ref`, `ENLACE_RE`, `MAZOS` (NOMs, vacunación CENSIA…), ids `enarm_*` | `enarm-schema-1.0.js:11-20` | Esquema propio por app |
| Casos seriados de 2–4 reactivos | esquema | MIR y USMLE son mayormente de **1** pregunta |
| Textos de la interfaz en español de México, aviso «No pertenece a la CIFRHS» | ~130 líneas | Textos y aviso de cada examen |
| Bancos `data/*` con citas GPC/NOM/CENSIA | `data/` | Bancos nuevos desde cero |

Conclusión: ~70 % del código se reusa; lo nuevo es **bloques con tiempo propio** (USMLE), **penalización y «dejar en blanco»** (MIR), **opciones variables** (USMLE), **imágenes** (ambos) y los bancos.

---

## 2. Formato de cada examen (verificado el 5 dic 2026)

### 2.1 MIR (Ministerio de Sanidad, España)
Fuente: Orden SND/854/2026, de 4 de agosto (BOE núm. 195, 10 ago 2026, BOE-A-2026-17429), convocatoria 2026 para acceso en 2027. Examen el **sábado 23 de enero de 2027**, 14:00 h peninsular.

| Punto | Dato oficial | En la app |
|---|---|---|
| Preguntas | **200 + 10 de reserva**, 4 opciones, una correcta | 210 preguntas; las 10 últimas se muestran como reserva y solo cuentan si se anula alguna de las 200 |
| Tiempo | **4 h 30 min** (270 min), un solo bloque | Reloj único de 270 min (~77 s por pregunta) |
| Puntaje | Acierto **+3**, error **−1**, blanco 0 (equivale a restar 1/3 de acierto por error) | Netas = aciertos − errores/3, y puntos sobre 600 |
| Nota final | Examen 90 % + méritos académicos 10 % (POR PRECISAR: confirmar el reparto en el texto del BOE) | Solo se calcula la parte del examen |
| Imágenes | Cuadernillo de imágenes con preguntas vinculadas (número por año: POR PRECISAR) | Campo `imagen` con imágenes propias |

Modos propuestos: **Completo MIR** (210 / 270 min), **Medio** (105 / 135 min), **Mini** (50 / 64 min), especiales **Solo imagen** y **Solo mis errores**.

Algo nuevo y útil por la penalización: botón **«Dejar en blanco»** y, al calificar, un análisis de **«¿te convino arriesgar?»**: cuántas netas sumaste o perdiste en las preguntas que marcaste como «duda».

### 2.2 USMLE (FSMB y NBME, Estados Unidos)
Fuente: usmle.org. **Cambio importante:** desde 2026 todos los Steps usan **bloques de 30 minutos** (Step 3 desde el 10 mar 2026, Step 2 CK desde el 7 may 2026, Step 1 desde el 14 may 2026). Mismo número total de preguntas y misma duración del día.

| Step | Bloques | Preguntas | Sesión | Descansos | Aprobatorio |
|---|---|---|---|---|---|
| Step 1 | **14 × 30 min**, ≤ 20 por bloque | hasta **280** | 8 h | ≥ 55 min + tutorial 5 min | Solo aprobado/no aprobado |
| Step 2 CK | **16 × 30 min**, 18–20 por bloque | ~**316** (usmle.org también dice «hasta 318») | 9 h | ≥ 55 min + tutorial 5 min | **218** (desde 1 jul 2025) |
| Step 3 Día 1 (FIP) | **12 × 30 min**, 18–20 por bloque | **232** | ~7 h | 55 min + tutorial 5 min | **200** (ratificado nov 2026) |
| Step 3 Día 2 (ACM) | **9 × 30 min**, 20 por bloque | **180** + **13–14 casos simulados (CCS)** de 10 o 20 min | ~9 h | ≥ 45 min | (mismo) |

Reglas que la app reproduce: dentro de un bloque puedes ir y volver; **al cerrar un bloque ya no se regresa**; el tiempo de descanso es una bolsa común; el tiempo que sobra de un bloque no pasa al siguiente.

Modos propuestos: **Día completo** de cada Step, **Bloque suelto** (20 / 30 min, el más usado), **Medio día** (7 u 8 bloques) y especiales por sistema.

Fuera de la v1.0: los **CCS** del Step 3 Día 2 (son simuladores de manejo con su propio programa; se anotan para una versión posterior). La app **no predice** la calificación de 3 dígitos (el método es de NBME); da % de aciertos y semáforo.

---

## 3. Idioma
| App | Contenido | Interfaz |
|---|---|---|
| MIR Assist | **Español de España** («ordenador», «analítica», «ingreso», «urgencias hospitalarias», «AP»), decimales con coma | Español (mismo texto Base44, con el vocabulario de España en los avisos) |
| USMLE Assist | **Inglés estadounidense** (viñetas, opciones, explicaciones, perlas) | Por defecto **español de México** (el usuario es médico mexicano); un interruptor «Interface in English» en Ajustes, guardado en `ra_v1_usmle_lang` |

## 4. Guías de referencia y nombres de medicamentos
| | MIR (España) | USMLE (EE. UU.) |
|---|---|---|
| Guías | Sociedades españolas (SEC, semFYC, SEMI, SEEN, SEGO, AEP, SEPAR…) y europeas (ESC, ERC, ESMO, EASL, KDIGO); Plan Nacional y protocolos del Ministerio de Sanidad | ACC/AHA, ADA *Standards of Care*, USPSTF, CDC/ACIP, ACOG, AAP, IDSA, ATS, KDIGO, ASA |
| Medicamentos | DCI española y **ficha técnica AEMPS/CIMA** (paracetamol, metamizol, adrenalina, salbutamol, «AINE») | **USAN** y etiqueta FDA (*acetaminophen*, *epinephrine*, *albuterol*, *meperidine*, «NSAID») |
| Vacunas | Calendario del Consejo Interterritorial (CISNS) del año | Calendario CDC/ACIP del año |
| Salud pública | Ley 14/1986 General de Sanidad, Ley 41/2002 de autonomía del paciente, LOPDGDD | HIPAA, EMTALA, *informed consent*, *advance directives* |
| Valores de laboratorio | Unidades habituales en España (mg/dL y mmol/L según analito) | Unidades convencionales de EE. UU. con una **tabla de valores normales propia** (no se copia la de NBME) |

Cada pregunta cita **guía y año**; lo no verificado lleva «POR PRECISAR». Las dosis llevan máximo y ajuste renal o pediátrico cuando aplica.

## 5. Estructura de los bancos
Cada app con su **esquema versionado propio** derivado de `enarm-schema-1.0.js` (`mir-schema-1.0.js`, `usmle-schema-1.0.js`) y su validador (`apps/mir/scripts/validate-mir.mjs`, `apps/usmle/scripts/validate-usmle.mjs`), sin dependencias.

**Común a ambos** (igual que ENARM): `schema_version`, `modulo`, `titulo`, `autor_responsable`, `estado` (`borrador|aprobado` con fecha), `casos[]`, `explicacion`, `descarte_distractores` (uno por opción incorrecta), revisión de privacidad.

**MIR**
- Caso `mir_<area>_c001` con `area` (clasificación por asignatura: Cardiología, Digestivo, Infecciosas, Neumología, Neurología, Pediatría, Ginecología y Obstetricia, Psiquiatría, Bioestadística/Epidemiología, Preventiva, etc.; pesos tomados del análisis de convocatorias 2022–2027, POR PRECISAR), `guia_ref`, `ficha_tecnica` opcional, `imagen` opcional, `alto_rendimiento`.
- 1 a 4 preguntas por caso (la mayoría de 1; las vinculadas a imagen, 2).
- 4 opciones exactas.
- Privacidad: además DNI/NIE y número de la Seguridad Social española.
- Perlas: mazos `guias_es`, `farmacos_cima`, `vacunas_cisns`, `bioestadistica`, `imagen`, `legislacion`.

**USMLE**
- Item `usmle_<step>_<system>_q001` con `step` (`1|2ck|3`), `system` y `discipline` según el *Content Outline* de usmle.org (pesos POR PRECISAR hasta copiarlos del documento oficial vigente), `competency`, `guideline_ref`, `imagen` opcional.
- Viñeta + *lead-in* + **4 a 9 opciones** (lo habitual son 5).
- Privacidad: además SSN y teléfono de EE. UU.
- Perlas: mazos `pharm`, `micro`, `biostat_ethics`, `immunization`, `guidelines_us`, `high_yield_associations`.

Meta del primer banco (borrador): **MIR 210 preguntas** (un simulacro completo real) + 60 perlas; **USMLE 140 preguntas** (7 bloques, foco Step 2 CK, el más cercano a la práctica clínica del médico) + 60 perlas. Se redacta por lotes de 20–30, revisados por `auditor-clinico` y aprobados por el médico.

## 6. Datos en el teléfono
- Solo claves nuevas: **`ra_v1_mir_*`** y **`ra_v1_usmle_*`** (`perfil`, `resp`, `diario`, `srs`, `misperlas`, `sims`, `sim_activo`, `sim_ultimo`; USMLE además `lang`). Leen `ra_v1_theme`.
- No se toca ninguna clave existente ni las de ENARM. Cada app lleva su propio progreso (un error en el MIR no aparece en ENARM).
- Respaldo cifrado propio: formatos `ra-mir-backup-v1` y `ra-usmle-backup-v1` (AAD `mir-assist-v1`, `usmle-assist-v1`), sin tokens ni `apikey`. El respaldo del Hub ya los incluye porque copia todo `ra_v1_*`.
- Sin IA en la v1.0 (igual que ENARM). Nada viaja a internet.
- Hay que agregar `mir` y `usmle` a la lista de prefijos de `CLAUDE.md` y a `pruebas/e2e_ra.cjs`.

## 7. Tarjetas en el Hub
Dos tarjetas nuevas en `SPECIALTIES` del `index.html` raíz, junto a ENARM (`group: "spec"`), en la siguiente versión del Hub:
- `{ id: "mir", name: "Preparación MIR (España)", appName: "MIR Assist", version: "v1.0", href: "./apps/mir/", tags: ["210 · 4 h 30 · −1/3", "Simulacros · SRS", "N pruebas"], desc: "… No pertenece al Ministerio de Sanidad · banco en borrador." }`
- `{ id: "usmle", name: "USMLE Step 1 · 2 CK · 3", appName: "USMLE Assist", version: "v1.0", href: "./apps/usmle/", tags: ["Bloques de 30 min", "Simulacros · SRS", "N pruebas"], desc: "… Not affiliated with FSMB/NBME · banco en borrador." }`
- Palabras de búsqueda: `mir, espana, sanidad, examen, netas` y `usmle, step, nbme, eeuu, ecfmg`.

## 8. Derechos de autor y marcas
| Riesgo | Decisión |
|---|---|
| **UWorld, AMBOSS, NBME** (bancos y autoevaluaciones), **Kaplan, First Aid, Pathoma**, academias MIR (**AMIR, CTO, Asclepio, Grupo CTO**) | **Nada se copia ni se parafrasea de cerca.** Cada pregunta se escribe desde la guía clínica citada, con viñeta y distractores propios. No se usan sus imágenes, tablas de valores ni su numeración |
| Muestras oficiales gratuitas de usmle.org | Solo como **referencia de formato**; no se incluyen en la app |
| **Exámenes MIR oficiales** | El aviso legal de la sede del Ministerio permite reusar su información citando la fuente, **pero** los cuadernillos llevan «Prohibida la reproducción total o parcial». **Por defecto no se copian.** La app solo los **cita** («Tema preguntado en el MIR 2025») y las preguntas son originales «estilo MIR». Si el médico quiere incluirlos textuales, primero se pide permiso por escrito al Ministerio (Dirección General de Ordenación Profesional) |
| Imágenes clínicas | Solo propias (SVG dibujadas), de dominio público o con licencia CC BY verificada y citada. Nunca imágenes de pacientes del médico sin anonimizar y consentimiento |
| Marcas USMLE® (FSMB/NBME) y MIR | Uso solo descriptivo con aviso «no afiliado». Si el médico prefiere evitar la marca, el nombre alterno es **«Step Assist»** |

## 9. ¿Una app o dos?
**Decisión por defecto: dos apps derivadas de ENARM** (`apps/mir/` y `apps/usmle/`), cada una autocontenida, como ORL, Oftalmo y Radio se derivaron de MG.

| Opción | A favor | En contra |
|---|---|---|
| **Dos apps derivadas (recomendada)** | Sigue el método probado del repo; ENARM (publicada) no se toca; cada app tiene su idioma, su ícono, su caché y su tarjeta; un fallo en una no afecta a las otras | El motor queda en 3 copias: un arreglo del SM-2 o del reloj se aplica 3 veces |
| Un motor compartido (`core/ra-exam-1.0.js`) para ENARM, MIR y USMLE | Un solo código | Obliga a reescribir ENARM y volver a probarla; el MIR (penalización, bloque único) y el USMLE (bloques con candado, 5+ opciones) divergen mucho; rompe «una versión = un cambio» |
| Una sola app «MIR + USMLE» | Una tarjeta | Mezcla dos idiomas, dos sistemas de salud y dos formas de calificar; confunde al usuario |

Mitigación del riesgo de copias: una **prueba cruzada** en `pruebas/e2e_ra.cjs` que compara las salidas de `sm2()` y `cuotas()` en las tres apps (como la prueba cruzada del candado de K). Cuando las tres estén estables se puede evaluar extraer el motor a `core/`.

## 10. Plan de versiones (después de la aprobación)
1. **MIR Assist v1.0** — derivar de ENARM por script (`herramientas/parches/patch_mir_v1.0.py`), formato 210/270 min con penalización y «dejar en blanco», esquema y validador, primer lote de 30 preguntas + 20 perlas en borrador, ≥ 50 pruebas, tarjeta en el Hub, caso en la E2E.
2. **USMLE Assist v1.0** — bloques de 30 min con candado, 4–9 opciones, bolsa de descanso, interruptor de idioma de la interfaz, primer lote de 40 preguntas Step 2 CK + 20 perlas, ≥ 50 pruebas, tarjeta y E2E.
3. v1.1 de cada una: completar bancos (MIR 210; USMLE 140) por lotes aprobados.
4. Después: imágenes, Step 1, Step 3 Día 1; CCS al final, si se justifica.

## 11. Pendientes (POR PRECISAR)
- MIR: reparto exacto 90/10 de la nota y número de preguntas con imagen por año (leer el BOE de la convocatoria).
- MIR: pesos por asignatura (análisis de las convocatorias recientes).
- USMLE: pesos por sistema del *Content Outline* vigente (el descanso mínimo del Step 2 CK ya se verificó: 55 min).
- Permiso del Ministerio de Sanidad, solo si se quisieran preguntas MIR textuales.

## Fuentes consultadas (5 dic 2026)
- Orden SND/854/2026, BOE núm. 195, 10 ago 2026: https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-17429
- Convocatoria MIR 2026 (Orden SND/928/2025) y resumen de formato: https://isanidad.com/340763/sanidad-publica-en-el-boe-la-convocatoria-del-examen-mir-2026/
- Aviso legal, sede del Ministerio: https://sede.mscbs.gob.es/avisoLegal/home.htm
- USMLE, cambio a bloques de 30 min: https://www.usmle.org/test-delivery-software-updates-step-2-ck-and-step-1-coming-may-2026
- USMLE Step 3, formato: https://www.usmle.org/step-exams/step-3/step-3-exam-content
- USMLE Step 2 CK: https://www.usmle.org/step-exams/step-2-ck
- Aprobatorio Step 2 CK 218: https://www.usmle.org/change-step-2-ck-passing-standard-begins-july-1-2025
- Aprobatorio Step 3 200: https://www.usmle.org/no-change-step-3-minimum-passing-standard
