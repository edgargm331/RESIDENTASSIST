# Propuesta clínica — MG Assist v1.7 · Salud mental y adicciones

> **Estado:** **Propuesta técnico-clínica para revisión del Dr. Edgar Leonardo Garduño Martínez (`CLAUDE.md` regla 3 y `docs/PLAN-MAESTRO.md` b). No se modifica `apps/mg/` ni se implementan algoritmos hasta aprobación escrita en `docs/DECISIONES-MEDICO.md`.**
> **Responsable clínico:** Dr. Edgar Leonardo Garduño Martínez.

---

## 1. Alcance de la versión `MG v1.7`
Incorporar un módulo determinístico 100 % offline de **Salud mental y adicciones en primer contacto** dentro de `apps/mg/`, integrado al paciente activo (`ra_v1_mg_*`) y con salida estructurada lista para la nota NOM-004 (sin enviar datos identificables a la IA y preservando las calculadoras y candados existentes).

---

## 2. Instrumentos propuestos (5 herramientas determinísticas)

### A. Depresión — PHQ-9 (*Patient Health Questionnaire-9*)
- **Fuente primaria:** Kroenke K, Spitzer RL, Williams JB. *The PHQ-9: validity of a brief depression severity measure*. J Gen Intern Med. 2001;16(9):606-613. (GPC CENETEC depresión en el adulto en primer nivel: **clave y año POR PRECISAR**.)
- **Rango y puntos de corte:** 9 ítems (0–3 c/u; total **0–27**):
  - `0–4`: mínimo / sin depresión significativa.
  - `5–9`: leve.
  - `10–14`: moderado (umbral clínico de tamizaje positivo habitual).
  - `15–19`: moderadamente grave.
  - `20–27`: grave.
- **Candado obligatorio:** si el **ítem 9 > 0** (*«Pensamientos de que estaría mejor muerto o de lastimarse de alguna manera»*), sin importar el puntaje total, la app muestra **alerta roja inmediata** y abre el enlace directo al **Tamizaje de riesgo suicida**.

### B. Ansiedad — GAD-7 (*Generalized Anxiety Disorder-7*)
- **Fuente primaria:** Spitzer RL, Kroenke K, Williams JB, Löwe B. *A brief measure for assessing generalized anxiety disorder: the GAD-7*. Arch Intern Med. 2006;166(10):1092-1097. (GPC CENETEC trastorno de ansiedad generalizada: **clave y año POR PRECISAR**.)
- **Rango y puntos de corte:** 7 ítems (0–3 c/u; total **0–21**):
  - `0–4`: mínimo.
  - `5–9`: leve.
  - `10–14`: moderado (umbral de tamizaje positivo habitual).
  - `15–21`: grave.

### C. Tamizaje de riesgo suicida (C-SSRS Screener + NOM-025-SSA2-2014)
- **Fuentes:** Posner K et al. *The Columbia–Suicide Severity Rating Scale: initial validity and internal consistency findings*. Am J Psychiatry. 2011;168(12):1266-1277. Marco nacional: **NOM-025-SSA2-2014** (para la prestación de servicios de salud en unidades de atención integral hospitalaria médico-psiquiátrica).
- **Criterios de estratificación en primer nivel (6 preguntas dicotómicas):**
  - **Riesgo bajo:** ideación pasiva sin método, intención ni plan y sin conducta suicida reciente → seguimiento estrecho, red de apoyo, plan de seguridad y valoración psiquiátrica/psicológica programada.
  - **Riesgo moderado:** ideación con método sin plan específico ni intención activa, o intento previo > 3 meses → valoración prioritaria en salud mental, involucrar red de apoyo (con consentimiento) y plan de seguridad por escrito.
  - **Riesgo alto (URGENCIA):** ideación con plan específico o intención activa, o conducta/intento suicida reciente (≤ 3 meses) → **⛔ CANDADO ROJO: no dejar solo al paciente, retiro de medios letales, referencia inmediata a Urgencias / Psiquiatría** y registro en nota NOM-004.
- **Candado anti-minimización (alineado con `Psiq Assist`):** la salida a nota nunca escribe «sin riesgo suicida» si faltó evaluar un ítem o si la respuesta fue negativa parcial; imprime explícitamente cada reactivo evaluado o `[No evaluado]`.
- **Recurso nacional visible:** **Línea de la Vida 800 911 2000** (atención gratuita 24 h en México).

### D. Consumo de alcohol — AUDIT-C
- **Fuentes:** Bush K et al. *The AUDIT alcohol consumption questions (AUDIT-C): an effective brief screening test for problem drinking*. Arch Intern Med. 1998;158(16):1789-1795; OMS *AUDIT: Guidelines for Use in Primary Care*, 2.ª ed. (GPC CENETEC consumo perjudicial de alcohol: **clave y año POR PRECISAR**.)
- **Rango y puntos de corte:** 3 ítems (0–4 c/u; total **0–12**):
  - **Tamizaje positivo:** `≥ 4` en hombres, `≥ 3` en mujeres (o `≥ 5` puntos en cualquier sexo sugiere mayor especificidad según protocolo local: **POR PRECISAR** si se muestra doble umbral).
  - **Candado clínico:** en embarazo, cualquier consumo (`> 0`) genera aviso de abstinencia total.
- **Conducta orientativa:** intervención breve (consejería estructurada 5–15 min) y derivación a UNEME-CAPA / clínica de adicciones si sospecha de dependencia.

### E. Tabaquismo — Prueba de Fagerström (FTND) + Consejería 5A
- **Fuentes:** Heatherton TF et al. *The Fagerström Test for Nicotine Dependence*. Br J Addict. 1991;86(9):1119-1127. (GPC CENETEC prevención, diagnóstico y tratamiento del consumo de tabaco: **clave y año POR PRECISAR**.)
- **Rango y puntos de corte (6 ítems; total 0–10):**
  - `0–2`: dependencia muy baja.
  - `3–4`: dependencia baja.
  - `5`: dependencia media.
  - `6–7`: dependencia alta.
  - `8–10`: dependencia muy alta.
- **Apoyo a cesación (consejería 5A: Averiguar, Aconsejar, Apreciar, Ayudar, Acordar):**
  - Mención orientativa de apoyo conductual y derivación a clínica de tabaquismo.
  - **Cualquier esquema farmacológico de cesación** (terapia de reemplazo de nicotina, bupropión, vareniclina o citisiniclina, con dosis, topes, ajuste renal/embarazo y disponibilidad en el Compendio Nacional) queda marcado **`POR PRECISAR`** hasta verificación en fuente primaria y aprobación explícita en `DECISIONES-MEDICO.md`.

---

## 3. Reglas de arquitectura, privacidad y compatibilidad
- **Cero nuevas claves sin prefijo:** los registros opcionales del paciente activo o del historial de escalas usan únicamente el esquema existente `ra_v1_mg_*` (nunca se tocan claves de `Psiq Assist` ni `Recetario`).
- **Privacidad LFPDPPP:** los textos exportados a nota usan el filtro estricto `RACore.pii.prepareForAi` antes de cualquier envío opcional a IA; ninguna respuesta de PHQ-9/C-SSRS se envía automáticamente fuera del teléfono.
- **Diseño Base44 y móvil 390 px:** sin `alert`/`confirm`, sin CDN, con botón único de envío a la nota NOM-004 («Agregar a Nota clínica»).

---

## 4. Lista explícita de «POR PRECISAR»
1. Claves y años vigentes de GPC CENETEC para depresión en primer nivel, trastorno de ansiedad, consumo de alcohol y tabaquismo.
2. Si el bloque de cesación tabáquica incluye solo consejería 5A + Fagerström en `v1.7`, o también esquemas farmacológicos con dosis/candados (pendiente de revisión de fichas técnicas).
3. Si en `MG v1.7` se incorpora prescripción orientativa de ISRS de primera línea (con sus topes, ajuste renal/hepático, embarazo/lactancia y alerta Beers en adulto mayor) o se mantiene únicamente tamizaje + criterios de referencia a Psiquiatría.
4. Umbral de AUDIT-C mostrado en hombres/mujeres (`≥ 4 / ≥ 3` vs mención del punto de corte `≥ 5`).

---

## 5. Decisiones para el médico (con valor por defecto)
1. ¿Aprobar el alcance de `MG v1.7` como **tamizaje determinístico + intervención breve + criterios de referencia** (sin prescripción farmacológica psiquiátrica todavía, dejando fármacos para `v1.7.1` o `v1.8` tras verificación completa de fichas)? **Por defecto: sí (acelera entrega segura sin riesgos farmacológicos no verificados).**
2. ¿Incluir el **candado rojo automático en ítem 9 de PHQ-9 > 0** enlazado al tamizaje C-SSRS + Línea de la Vida `800 911 2000`? **Por defecto: sí.**
3. ¿Usar puntos de corte estándar de AUDIT-C (**`≥ 4` hombres, `≥ 3` mujeres**, más aviso de abstinencia en embarazo)? **Por defecto: sí.**
4. ¿Aprobar redacción de `MG v1.7` bajo estos parámetros? **Responda «Aprobado MG v1.7» (o indique ajustes).**
