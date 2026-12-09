# Plan maestro de Resident Assist (5 dic 2026)

> **Estado:** propuesta. Ninguna fase se ejecuta sin el visto bueno del médico, registrado en `docs/DECISIONES-MEDICO.md`.
> **Fuente de verdad:** el código de `main`. Si un documento dice otra cosa, se corrige el documento.
> **Quién lo sigue:** cualquier herramienta o sesión (Claude Code, Antigravity u otra) que toque este repo.

---

## a) Estado actual (verificado en el código, 5 dic 2026, después de `16382fb`)

> *Nota posterior (8 dic 2026): el detalle vivo más reciente está en `docs/TRASPASO.md` y `docs/DECISIONES-MEDICO.md` (hasta fila 105: `UCI v1.10` con `0 px` móvil en las 15/15 apps, HC NOM-004 completa **15/15**, `MG v1.12` 148 pruebas, hojas de revisión completas Fase 1-B [15/15 Study + ENARM + USMLE + MIR], diseño `docs/ARQUITECTURA-FASE2-E2E.md`, Hub `v0.20` `212/212` E2E y `194/194` unitarias).*

| Módulo | Versión | Pruebas | Caché | En el Hub | «POR PRECISAR» | Nota |
|---|---|---|---|---|---|---|
| Hub | v0.16 | e2e 164 | resident-assist-hub-v0.16 | — | — | 19 módulos activos |
| MG | v1.6.4 | 99 | mg-assist-v1.6.4 | sí | 38 | Pendiente: «Grado» → «Etapa» y amlodipino en embarazo |
| Cx | v1.10 | 52 | cx-assist-v1.10 | sí | 0 | Contenido anterior a la regla; **falta auditarlo** |
| GyO | v1.9 | 53 | gyo-assist-v1.9 | sí | 0 | Falta auditarlo |
| MI | v1.9 | 55 | mi-assist-v1.9 | sí | 0 | Falta auditarlo |
| Pedi | v1.9 | 57 | pedi-assist-v1.9 | sí | 0 | Falta auditarlo; no tiene la dosis IM de adrenalina en anafilaxia |
| Psiq | v1.9 | 53 | psiq-assist-v1.9 | sí | 3 | Zolpidem |
| Urg | v1.7 | 59 | urg-assist-v1.7 | sí | 1 | |
| Geri | v1.7 | 52 | geri-assist-v1.7 | sí | 0 | Falta auditarlo |
| Anest | v1.8 | 58 | anest-assist-v1.8 | sí | 0 | Falta auditarlo |
| ORL | v1.5 | 71 | orl-assist-v1.5 | sí | 48 | |
| Oftalmo | v1.5 | 69 | oftalmo-assist-v1.5 | sí | 72 | La de mayor carga |
| Radio | v1.4 | 54 | radio-assist-v1.4 | sí | 47 | |
| Derma | v1.1 | 77 | derma-assist-v1.1 | sí | 49 | |
| UCI | v1.1 | 76 | uci-assist-v1.1 | sí | 24 | |
| Recetario | v1.20 | 98 | receta-assist-v1.20 | sí | 15 + 68 del catálogo | Su catálogo contradice a MG en estatinas y metocarbamol |
| Ritmo | v1.0 | 12 | ritmo-v1.0 | sí | 0 | No es clínica |
| Resident Study | v0.4 | 44 | study-v0.4 | sí | 8 + 335 del contenido | 104 temas, **0 aprobados** |
| ENARM | v1.0 | 49 | enarm-v1.0 | sí (v0.16) | 3 + 47 del banco | 80 reactivos y 66 perlas en borrador; 4 opciones por reactivo |
| TyO | v65 | 80 | tyo-assist-v65 | sí | 6 | Se edita en `tyoassist`; tiene el tramadol en Grupo III |
| Puente | v33 desplegado | — | — | — | — | **v34 (7d09044) y v35 (c02eabc) sin desplegar en Cloudflare** |

### Contradicciones de dosis entre apps (encontradas el 5 dic 2026)

| Fármaco | Apps y valores | Riesgo |
|---|---|---|
| Amoxicilina, OMA pediátrica | Pedi 1,000 mg por toma / 3,000 mg/día; ORL 1,500/3,000; Recetario v1.13 2,000/4,000 (aprobado por el médico); catálogo 3 g/día | Alto |
| Paracetamol pediátrico, tope por toma | Pedi 1,000 mg; ORL 500 mg | Medio |
| Metocarbamol | MG y Recetario 1,500 mg c/6 h (aprobado); TyO 500–750 mg c/8 h; MG sin aviso de Beers en el adulto mayor | Medio |
| Estatinas en ERC | MG v1.6.2 (KDIGO, aprobado) frente al catálogo del Recetario, que dice «atorvastatina sin ajuste» y solo limita la rosuvastatina con TFG < 30 | Medio |
| Tramadol | TyO en Grupo III (corregido en TyO v66); **Urg también en Grupo III** (pendiente); las demás apps en Grupo II | Medio (legal) |
| Adrenalina IM | Sin contradicción: Urg, Derma, Study y ENARM dan 0.3 mg en niños y 0.5 mg en adultos | — |

### Documentos desactualizados
- `docs/Resident-Assist-plan.md`: la tabla está atrasada en 14 apps; los pendientes 8 y 9 ya se resolvieron.
- `docs/TRASPASO.md`: llega solo hasta Hub v0.11. Faltan v0.12–v0.16, Recetario v1.18–v1.20, MG v1.6.2–v1.6.4, Study, ENARM y CIE-10.
- `CLAUDE.md`: no tiene la fila de ENARM ni los prefijos `ra_v1_study_*` y `ra_v1_enarm_*`.
- Memoria de Claude: «Stitch» ya se aplicó (f34731a) y ENARM ya existe como app aparte.
- 13 commits no tienen cuerpo ni Co-Authored-By. MG v1.6.4 y Study v0.2 salieron con un segundo de diferencia: dos sesiones escribían al mismo tiempo.
- `herramientas/parches/patch_study_v0.2.py` está sin commit; Study v0.3 y v0.4 no tienen script.

---

## b) Definición de terminado (obligatoria para todo material clínico o de estudio)

1. **Fuentes primarias:** nombre, organismo, año, sección o tabla y DOI o URL oficial. No se cita de memoria. Sin DOI ni URL verificable, la cita queda «POR PRECISAR». Nunca se enlaza `cenetec-difusion.com`.
2. **Jerarquía:** guía internacional vigente > GPC mexicana vigente (clave IMSS/SS/ISSSTE y año) > NOM. Si la GPC difiere de la internacional, se muestran las dos y decide el médico.
3. **Dosis completas:**
   - dosis por toma y por día;
   - máximo absoluto;
   - ajuste renal por TFG;
   - pediatría en mg/kg con tope adulto;
   - embarazo y lactancia («evitar», «precaución», «compatible» o «POR PRECISAR»);
   - adulto mayor (Beers 2023 / STOPP).

   Si el fármaco ya existe en otra app, la dosis se copia de `docs/DOSIS-CANONICAS.md`; no se reescribe.
4. **«POR PRECISAR» visible:** se ve en pantalla y se lista en la propuesta de la versión.
5. **Aprobación escrita del médico:** una fila en `docs/DECISIONES-MEDICO.md` con fecha, app, pregunta, decisión literal y versión. Sin fila no se cambia ninguna dosis ni criterio. Lo que afirme un agente no cuenta como aprobación.
6. **Auditor clínico dos veces:** antes de construir (propuesta) y después (diff). Cada hallazgo se corrige o se marca «POR PRECISAR».
7. **Pruebas mínimas por tipo de contenido:**
   - Calculadora o escala: un caso normal, dos casos límite y un dato vacío.
   - Dosis: tope adulto, tope pediátrico, ajuste renal y bloqueo en embarazo.
   - Texto o cita: que la cadena exista.
   - Tema de Study o reactivo de ENARM: validador estricto en verde (`validar_tema.py` / `validate-enarm.mjs --strict`).
8. **Pantalla:** 390 px en oscuro y claro, sin desbordes ni errores de JS. La captura se mira, no solo se toma.
9. **Pruebas al 100 %:** autodiagnóstico en los dos temas y `pruebas/e2e_ra.cjs` en verde con el puente local. **Sin e2e no hay commit.**
10. **Redacción editorial clínica mexicana:**
    - impersonal o en «usted»;
    - sin muletillas de IA («es importante destacar», «en resumen», «cabe mencionar»);
    - unidades del SI con espacio («5 mg», «< 30 mL/min»);
    - coma de miles («1,500 mg»);
    - nombres genéricos, nunca marcas.
11. **Study y ENARM, además:**
    - viñeta clínica completa: edad, sexo, contexto y datos con unidades;
    - opciones únicas, del mismo largo y tipo, con **una sola correcta**; el número de opciones lo fija la guía del sustentante CIFRHS vigente (decisión F3-1);
    - distractores plausibles: errores reales de guardia, nunca absurdos;
    - explicación de **cada** opción y referencia con año;
    - revisión de sesgo: sexo, región y nivel socioeconómico, sin estereotipos ni nombres;
    - dificultad etiquetada (fácil, media o difícil), repartida en 30 / 50 / 20 % por bloque;
    - ningún dato identificable;
    - estado «borrador» → «en revisión» → «aprobado (fecha)». Solo el médico mueve a «aprobado».

---

## c) Reglas de proceso para no perder continuidad

1. **Una sola herramienta o sesión escribe a la vez.** Al empezar se corre `git status`. Si hay cambios sin commit de otra sesión, **no se tocan**: se pregunta al médico quién los termina, y la sesión nueva solo lee hasta que estén publicados.
2. **Al iniciar:** `git pull`, leer la sección superior de `docs/TRASPASO.md`, luego `docs/DECISIONES-MEDICO.md` y este plan.
3. **Al cerrar:** commit y push, actualizar la sección superior de `TRASPASO.md` (qué se publicó con su hash, qué quedó a medias y qué decisiones esperan) y la tabla a) de este plan.
4. **Una versión = un cambio.** Los documentos se publican en su propio commit «docs: …».
5. **Orden de agentes:**
   1. explorador (inventario);
   2. arquitecto (plan);
   3. auditor clínico (antes);
   4. programador (una app por llamada);
   5. probador;
   6. arquitecto (diff);
   7. auditor clínico (después);
   8. commit, push y traspaso.
6. **Scripts de parche:** todo cambio se hace con un script `herramientas/parches/patch_<id>_vX.Y.py` (`rep()` con conteos), y el script entra en el mismo commit que la versión que produce. El contenido de Study y ENARM entra ya validado.
7. **Decisiones del médico:** cada una es una fila nueva en `docs/DECISIONES-MEDICO.md`:

   `| fecha | app | pregunta | decisión literal | versión que la aplica |`

8. **Commits:** título `App vX.Y: cambio`; cuerpo con pruebas N/M, e2e N/N y la fuente de la decisión; trailer Co-Authored-By. Sin cuerpo no hay commit.
9. **Ramas viejas** (`cx-v1.2-atls`, `mg-v1.5-historia-clinica`): se borran solo si el médico lo autoriza.

---

## d) Fases

### Fase 0 · Saneamiento y continuidad (sin cambios clínicos)
- **Documentos** (un commit «docs: …»):
  - CLAUDE.md: fila de ENARM y prefijos `ra_v1_study_*` y `ra_v1_enarm_*`.
  - README: ENARM.
  - `Resident-Assist-plan.md`: tabla, pendientes y título.
  - `TRASPASO.md`: sección superior nueva.
  - `PROPUESTA-MG-v1.6.3-HTA.md`: anotar «implementada en v1.6.4».
  - Crear `docs/DECISIONES-MEDICO.md` con todas las decisiones del 3, 4 y 5 dic.
  - Actualizar la memoria de Claude.
- **`patch_study_v0.2.py`:** lo publica la sesión que lo creó.
- **`.gitattributes`:** `* text=auto eol=lf`, con excepciones para binarios. Se normaliza en un commit aparte, sin cambios de contenido.
- **Puente (lo hace el médico):** Cloudflare → Workers → tyoassist-v29 → Deployments. Confirmar v34 y v35 en «Success».
- **Agentes:** explorador y programador (docs); probador (e2e).
- **Aceptación:**
  - el código, CLAUDE.md, README y el Hub coinciden en las 19 apps;
  - la e2e está en verde;
  - `git ls-files --eol` no muestra `w/mixed`.
- **Decisión del médico:** ¿ya están v34 y v35 en «Success»?

### Fase 1 · Una sola dosis en todas las apps — ✅ hecha el 5 dic 2026
> Se publicó una versión por app, cada una con un solo cambio («alinear con la dosis canónica»): Pedi v1.10, ORL v1.6, Recetario v1.21, MG v1.6.5 y TyO v66. La adrenalina de Pedi pasó a la Fase 2. Pruebas: `dosis-cruzadas.test.cjs` 5/5.

- **Archivos nuevos:**
  - `docs/DOSIS-CANONICAS.md`: fármaco, indicación, mg/kg, tope por toma y por día, renal, embarazo, fuente y decisión.
  - `pruebas/dosis-cruzadas.test.cjs`: extrae los topes de cada app y del catálogo, y falla si difieren.
- **Versiones** (una por app):
  - ✅ Pedi v1.10: tope de amoxicilina en OMA.
  - ✅ ORL v1.6: tope de amoxicilina en OMA y paracetamol pediátrico por toma.
  - ✅ Recetario v1.21: catálogo de amoxicilina, metocarbamol y estatinas (alerta renal de MG).
  - ✅ MG v1.6.5: aviso de Beers para metocarbamol en mayores de 65 años.
  - ✅ TyO v66 (también en el repo `tyoassist`): tramadol en Grupo II.
  - Pedi v1.11: adrenalina IM en anafilaxia (copiada de Urg) → **pasa a la Fase 2**.
- **Agentes:** auditor clínico (tabla canónica); programadores en paralelo (las apps son independientes); probador; arquitecto.
- **Aceptación:** `dosis-cruzadas.test.cjs` en verde y cada app al 100 % con al menos una prueba nueva.
- **Decisiones del médico** (con su opción por defecto):
  1. Tope de amoxicilina en OMA pediátrica: **2,000 mg por toma y 4,000 mg/día** (AAP 2013; ya aprobado en Recetario v1.13).
  2. Tope de paracetamol pediátrico: **15 mg/kg por toma, máx. 1,000 mg por toma, 75 mg/kg/día, nunca > 4 g/día**.
  3. Metocarbamol en TyO: **conserva 500–750 mg c/8 h** (otra indicación) y se documenta.
  4. Metocarbamol en mayores de 65 años: **aviso de Beers 2023** (no bloqueo).
  5. El catálogo del Recetario adopta la regla renal de estatinas de MG: **sí**.
  6. Tramadol en TyO pasa a Grupo II: **sí**.

### Fase 2 · «POR PRECISAR» de mayor riesgo (dosis y criterios urgentes primero)
- **Versiones:**
  - ✅ Pedi v1.11: adrenalina IM en anafilaxia (copiada de Urg; dosis ya aprobada en la fila 14).
  - ✅ Urg v1.8: tramadol en Grupo II (fila 31).
  - ✅ MG v1.6.6: «Grado» → «Etapa» (AHA/ACC 2025; fila 32).
  - ✅ MG v1.6.7: embarazo sin amlodipino; labetalol primero y nifedipino LP como alternativa, con dosis POR PRECISAR en MG (fila 33).
  - ✅ MG v1.6.8: dosis de labetalol (100–200 mg c/12 h, máx. 2,400) y nifedipino LP (30–60 mg c/24 h, máx. 120); precarga labetalol 100 mg c/12 h en embarazo (fila 34).
  - ✅ Oftalmo v1.6: prednisona en arteritis de células gigantes 1 mg/kg/día, máx. 60 mg (fila 35).
  - ✅ Oftalmo v1.8: acetazolamida (fila 42). ✅ Oftalmo v1.9: manitol 20 % (fila 43). (v1.7 fue el rediseño de Recetas.)
  - ✅ ORL v1.8: reducción de prednisona en hipoacusia súbita (fila 40). ✅ ORL v1.9: Bell en menores de 16 años (fila 41).
  - ✅ Radio v1.5: premedicación IV pediátrica según el ACR 2024 (fila 38).
  - ✅ UCI v1.2: SOFA-2 (JAMA 2025) junto al SOFA original; GPC IMSS-084-08 e IMSS-818-17 (fila 39).
  - ✅ ENARM v1.1: potasio ≥ 3.5 mEq/L para iniciar insulina en CAD (fila 36).
  - ✅ ENARM v1.2: Plan B 50–100 mL/kg (fila 44), AAS en Kawasaki (fila 45) y AAS 150 mg en preeclampsia (fila 46).
  - ✅ MI v1.10 y Urg v1.9: candado de potasio de 3.3 → 3.5 mEq/L (fila 37).
- **Agentes:** auditor clínico antes y después; programador; probador.
- **Aceptación:** el conteo de «POR PRECISAR» baja en cada app, y cada cierre tiene su fila en `DECISIONES-MEDICO.md`.
- **Decisiones del médico** (con su opción por defecto):
  1. «Etapa 1/2 (AHA/ACC 2025)»: **sí**.
  2. Embarazo: **labetalol primero; nifedipino LP como alternativa**.
  3. Arteritis de células gigantes: **prednisona 1 mg/kg, máx. 60 mg** (EULAR 2018).
  4. Potasio mínimo para iniciar insulina en CAD: **3.5 mEq/L** (consenso ADA 2024).
  5. Aspirina en Kawasaki: ✅ GPC IMSS-395-10 (fila 45).

### Fase 3 · Study y ENARM con el estándar b)
- **Versiones:**
  - ✅ Study v0.5: estado «en revisión» (borrador → en_revision → aprobado), en la app y en el validador, con su prueba.
  - ✅ Study v0.6: 10 temas de TyO U1 en revisión tras la auditoría (063cf79, fila 48). Falta la aprobación del médico tema por tema.
  - ✅ Study v0.7: MI, Cx, GyO y Pedi a 12 temas (120 temas). ✅ Study v0.8: Plan de estudio sincronizable con Ritmo (3e73cd1). ✅ Study v0.9: interacción fluida (RA_FLOW 1.0: «Estudiar ahora», pantalla enfocada, tarjetas grandes con deslizar, continuar donde me quedé, meta del día, 5 pestañas).
  - Lotes siguientes: 8 temas por troncal.
  - ✅ ENARM v1.3: Plan de estudio de 14 días con Ritmo (3e73cd1).
  - ✅ ENARM v1.4 y USMLE v1.2: la misma interacción fluida que Study v0.9 (pedido del médico, 6 dic 2026). El simulacro no cambia.
  - ✅ ENARM v1.5 y USMLE v1.3: versión de escritorio (barra lateral de `core/ra-ds-1.0.css` desde 1080 px, como Study y las apps clínicas; pantalla enfocada centrada).
  - ✅ ENARM v1.6: esquema 1.1 (`enarm-schema-1.1.js`) con dificultad calibrada (`facil`/`media`/`dificil`: 24/40/16 en los 80 reactivos), filtros `#f-dif`, insignias y desglose por dificultad (fila 82).
  - ENARM v1.7 en adelante: banco hasta 280 reactivos. (La v1.2 fue Plan B, Kawasaki y preeclampsia de la Fase 2.)
- **Agentes:** redactor de contenido; auditor clínico; médico (aprueba tema por tema); programador (validador); probador.
- **Aceptación:**
  - cada tema aprobado tiene su fecha y su fila en Notion;
  - el validador estricto pasa;
  - ningún reactivo queda sin referencia ni sin explicación por opción.
- **Decisiones del médico** (con su opción por defecto):
  1. ¿4 o 5 opciones? **Lo que diga la guía del sustentante CIFRHS vigente; mientras tanto, 4.**
  2. Ritmo de revisión: **10 temas por semana**.
  3. Meta del banco de ENARM: **280 reactivos** antes de anunciar el simulacro completo.

### Fase 4 · Núcleo y deuda técnica
- ✅ **RACore 1.2** (`core/ra-core-1.2.js`, 6 dic 2026, fila 49) en las 14 apps que mandan notas a la IA (MG v1.6.11; Cx, GyO y MI v1.12, Pedi v1.14, ORL y Oftalmo v1.10, Radio v1.7, Derma y UCI v1.3, Psiq v1.12, Geri v1.10, Urg v1.11, Anest v1.10).
  - ✅ oculta «cama N» antes de enviar a la IA; migrada app por app, una versión cada una.
  - ❎ «−» solo para detectar sin alterar el texto: **no se hace** (6 dic 2026). Desde la 1.1, `normalizeInput` ya convierte «−» y otros guiones en «-» antes de detectar, así que ningún dato se escapa por ese signo; lo único que cambia en lo enviado es «−» por «-», que la IA lee igual. Conservar el signo original obligaría a mapear posiciones dentro del anonimizador (riesgo de privacidad sin beneficio clínico).
- ✅ **Pruebas del núcleo de Derma y UCI** (6 dic 2026): `pruebas/ra-core-derma-uci.test.cjs` con respaldos fijos propios en `pruebas/fixtures/derma-uci/` (a-v2, 600,000). Van en archivo aparte porque las dos apps nacieron después del commit 4f497a8 y no hay código viejo contra el cual comparar.
- ✅ **Auditoría clínica completa** de Cx, GyO, MI, Pedi, Anest y Geri (6 dic 2026): `docs/AUDITORIA-FASE4.md`. 12 puntos de prioridad alta, a la espera de que el médico apruebe cada uno como fila de `DECISIONES-MEDICO.md`.
- **Aceptación:** pruebas del núcleo en verde con las 19 apps y vista previa de la IA sin «cama N».
- **Decisión del médico:** ¿se oculta el número de cama antes de la IA? **Sí** (por defecto).

### Fase 5 · Lo siguiente de cada especialidad
- ✅ MG v1.7: salud mental (`23b4025`, fila 95: PHQ-9, GAD-7, C-SSRS + NOM-025, AUDIT-C y Fagerström + 5A; fármacos siguen `POR PRECISAR`).
- ✅ MG v1.8: prevención del adulto (`acd1bce`, fila 97: tamizajes NOM-041/NOM-014/colon/próstata, vacunación adulto y OMS MEC / NOM-005).
- ✅ Historia clínica NOM-004 extensible completa (9/9 apps en `core/ra-hc-ui-1.0.js` + `.css`, filas 98–99): Tanda 1 Plantilla A `GyO v1.21` (`a3160bd`, 82 pruebas), `Pedi v1.24` (`25adb33`, 84), `ORL v1.15` (`cc206e7`, 90), `Oftalmo v1.15` (`7d0721a`, 88), `Radio v1.12` (`aa3a83c`, 71); y Tanda 2 (`0335cb4`) `Psiq v1.17` (`9ad156b`, 71), `Geri v1.19` (`dcc4fa1`, 76), `Anest v1.20` (`4fa9cf8`, 87) y `Urg v1.16` (`30792a4`, 78).
- ✅ Study v1.0 (`d41693f`, 64 pruebas, fila 100: audio offline `speechSynthesis` + deep-link multi-especialidad `#mod=&tema=`) y conector `RAStudyLink 1.0` (`56bfb8f`, «Estudiar este tema») completo en **15/15 apps clínicas** (filas 100–101): `TyO v75` (`18cea0c`, 103 pruebas), `MG v1.9` (`47c7303`, 134), `MI v1.21` (`1ab5b5d`, 83), `Cx v1.21` (`3ffebe9`, 76), `GyO v1.22` (`cafa6b6`, 85), `Pedi v1.25` (`253dd37`, 87), `ORL v1.16` (`3d5c6df`, 93), `Oftalmo v1.16` (`f6ca35c`, 91), `Radio v1.13` (`7e62d1d`, 74), `Derma v1.8` (`579aacd`, 93), `UCI v1.8` (`a29bf1a`, 92), `Psiq v1.18` (`8a2bcfa`, 74), `Geri v1.20` (`840d34f`, 79), `Anest v1.21` (`a0f18c1`, 90) y `Urg v1.17` (`3307eb9`, 81 ES5).
- ✅ Recetario v1.29 (`1bd00d4`, fila 96):
  - ✅ alerta R1 de penicilina / anafilaxia;
  - ✅ interacción nitrato + inhibidor de PDE5;
  - ✅ doble anticoagulante simultáneo.
- **Decisión del médico:** prioridad. **MG v1.7** (por defecto).

---

## e) Plantillas de instrucciones para los agentes

**Programador**
> App `<id>` de vX.Y a vX.Z. Cambio único: <...>. Plan aprobado: <ruta>. Decisión: `DECISIONES-MEDICO.md` <fecha>.
> 1. `git pull` y `git status`. Si hay cambios ajenos, no los toques.
> 2. Confirma con Grep cada id, función y clave antes de usarla.
> 3. Escribe `herramientas/parches/patch_<id>_vX.Z.py` con `rep(viejo, nuevo, veces)`; respeta LF/CRLF.
> 4. Sube la versión visible, `CACHE_NAME`, el contador de pruebas y la tarjeta del Hub (con `bump_docs.py`).
> 5. Agrega al menos una prueba que cubra el cambio.
> 6. Corre el autodiagnóstico en oscuro y claro; toma la captura a 390 px y mírala.
> 7. No toques otras apps ni claves. Sin commit. Entrega el resumen del diff, N/M y los textos clínicos que hayas escrito por tu cuenta.

**Auditor clínico**
> Revisa <propuesta o diff> de `<id>`. Por cada dosis o criterio verifica:
> - fuente primaria con año, sección o tabla y DOI;
> - jerarquía internacional > GPC > NOM;
> - tope, ajuste renal, dosis pediátrica, embarazo y adulto mayor;
> - que coincida con `DOSIS-CANONICAS.md`;
> - privacidad (LFPDPPP): nada identificable hacia la IA.
>
> Devuelve una lista numerada con archivo:línea, gravedad (alta, media o baja) y la corrección propuesta o «POR PRECISAR». No edites.

**Probador**
> 1. Levanta `python -m http.server 8111` y `PUENTE_JS=file:///C:/Users/52445/tyoassist-v29/index.js node pruebas/puente_local.mjs`.
> 2. Corre el selftest de `<ids>` en oscuro y claro, `node pruebas/e2e_ra.cjs` y `node --test pruebas/`.
> 3. Reporta N/M por app y las fallas literales.
> 4. Cierra los servidores por PID. No edites.

**Arquitecto**
> Planea <cambio> (si toca varias apps, datos compartidos o el puente) o revisa el `git diff`. Verifica todo con Grep. Revisa:
> - claves `ra_v1_*`;
> - contrato con el puente;
> - privacidad;
> - versión, caché, contador y tarjeta;
> - estética Base44;
> - un cambio por versión.
>
> Responde «Aprobado» o una lista con archivo:línea y la corrección exacta.

**Redactor de contenido (Study y ENARM)**
> Escribe <n> temas o reactivos de `<módulo>` según `ESQUEMA.md` o el esquema de ENARM. Cumple la sección b):
> - fuentes con DOI;
> - una sola correcta;
> - distractores plausibles;
> - explicación de cada opción;
> - dificultad etiquetada;
> - sin sesgo ni datos identificables.
>
> Las dosis salen de `DOSIS-CANONICAS.md`; lo no verificado va como «POR PRECISAR». Estado: «borrador». Corre el validador estricto y entrega la lista de «POR PRECISAR» para el médico.
