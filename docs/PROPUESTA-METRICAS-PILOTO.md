# Propuesta: Métricas locales sin datos de pacientes y Piloto cerrado (Fase 1-E)

> **Estado:** **Propuesta técnica-operativa para revisión del Dr. Edgar Leonardo Garduño Martínez (`docs/ROADMAP.md` Fase 1-E). No se implementa en código hasta aprobación escrita y cierre previo de la puerta legal (`docs/LEGAL-BORRADOR.md`).**
> **Responsable clínico:** Dr. Edgar Leonardo Garduño Martínez.

---

## 1. Objetivo y criterio de salida de la Fase 1
De acuerdo con `docs/ROADMAP.md`, antes de cobrar en Fase 2 la plataforma debe validar uso real sin comprometer la privacidad LFPDPPP:
- **Meta de piloto:** **10–20 colegas** activos durante **4 semanas consecutivas**.
- **Criterio de salida medible:** ≥ 10 usuarios activos 4 semanas seguidas, 0 errores clínicos abiertos, troncales de Study + 1 simulacro ENARM aprobados, y opinión legal por escrito.
- **Regla de privacidad inquebrantable:** la medición ocurre **sin datos de pacientes**, sin texto clínico, sin audio, sin nombres y sin identificadores de dispositivo rastreables.

---

## 2. Arquitectura propuesta: contador local primero (`ra_v1_metrics_*`)
Las apps ya operan offline en un solo origen (`residentassist.app`). Se propone un módulo opcional y ligero (`core/ra-metrics-1.0.js`, ES5 puro, sin dependencias ni red por defecto):

### Qué se mide (solo contadores numéricos y marcas de semana ISO)
| Métrica | Clave / campo | Qué cuenta | Qué NUNCA guarda |
|---|---|---|---|
| Actividad semanal | `weeks["YYYY-Www"]` | Días distintos con uso activo (`>= 1` interacción clínica o de estudio) | Horas exactas de pacientes, ubicación ni IP |
| Apps usadas | `apps[appId]` | Conteo por módulo (`mg`, `cx`, `gyo`, `mi`, `pedi`, `enarm`, `study`, etc.) | Contenido de calculadoras ni pesos/diagnósticos |
| Uso de Escriba | `scribe: { texto, audio_whisper, insertado }` | Notas armadas por texto vs audio Whisper (1.1), y confirmaciones de inserción | Texto dictado, audio, transcripción ni vitales |
| Recetario / Expediente | `receta: { emitidas, notas_importadas }` | Documentos generados e importaciones desde especialidades | Nombres, cédulas, medicamentos ni diagnósticos |
| Estudio | `estudio: { temas_vistos, reactivos, simulacros }` | Sesiones de Study/ENARM/USMLE/MIR completadas | — |
| Autopercepción (voluntaria) | `feedback: [{ semana, tiempo_min, notas_sin_error, bugs }]` | Estimación semanal de tiempo ahorrado e incidentes reportados por el colega | Datos identificables de terceros |

### Reglas estrictas de almacenamiento y respaldo
- Prefijo exclusivo compartido de métricas: `ra_v1_metrics_v1` (y preferencia `ra_v1_metrics_optin`).
- **Exclusión explícita:** nunca se incluyen tokens (`proxy_token`, `apikey`), nombres de pacientes, texto de notas ni `ra_v1_scribe_audio`.
- Botón **«Reiniciar mis contadores»** disponible en Ajustes del Hub en cualquier momento.

---

## 3. Cómo se entregan los datos del piloto (2 modos; manual por defecto)
1. **Modo A — Exportación manual por el usuario (por defecto, cero red):**
   - Al terminar cada semana (o al cierre de las 4 semanas), el colega abre **Ajustes → Piloto → Exportar resumen sin datos clínicos**.
   - Se genera un archivo JSON ligero (o texto copiable) de ~1 KB con contadores agregados y se muestra **vista previa completa** antes de copiar o descargar.
2. **Modo B — Envío anónimo opcional (*opt-in* explícito, apagado por defecto):**
   - Solo si el médico participante activa expresamente «Compartir estadísticas agregadas semanales (sin datos clínicos)», un envío semanal POST hacia un endpoint sin cookies ni IP almacenada reporta únicamente el resumen numérico semanal.
   - **POR PRECISAR con abogado (`docs/LEGAL-BORRADOR.md`):** confirmar si el envío agregado con *opt-in* requiere texto específico adicional en el Aviso de Privacidad bajo la nueva LFPDPPP 2025.

---

## 4. Protocolo operativo del piloto cerrado (4 semanas)
1. **Puertas previas obligatorias:**
   - Puente v36 desplegado en Cloudflare y verificado en guardia (si el piloto incluye Escriba 1.1 con audio).
   - Revisión legal de `docs/LEGAL-BORRADOR.md` completada y avisos visibles en el Hub (Fase 1-D).
   - Al menos las 5 troncales de Escriba 1.1 (`MG`, `Cx`, `GyO`, `MI`, `Pedi`) y el primer lote de Study/ENARM aprobados por el Dr. Garduño.
2. **Cohorte piloto (10–20 colegas):** residentes y médicos de primer contacto invitados directamente con guía de 1 página (uso offline, qué no enviar a la IA, cómo exportar resumen semanal).
3. **Canal de errores clínicos y técnicos:** reporte estructurado con versión (`APP_META.version`), pantalla/módulo y pasos sin capturas con datos de pacientes; cualquier error clínico bloquea el paso a Fase 2 hasta corregirse.
4. **Cierre y registro:** los totales agregados (usuarios activos ≥ 4 semanas, notas Escriba, tiempo ahorrado estimado y fallas resueltas) se anotan en `docs/Resident-Assist-plan.md` y `docs/DECISIONES-MEDICO.md`.

---

## 5. Puntos «POR PRECISAR»
1. Texto exacto de consentimiento en Aviso de Privacidad para métricas agregadas opcionales (LFPDPPP 2025, abogado).
2. Criterio mínimo de «usuario activo semanal» para validar retención (por defecto: ≥ 2 días distintos o ≥ 3 acciones útiles por semana).
3. Mecanismo preferido de recolección durante las 4 semanas del piloto cerrado (exportación JSON manual por WhatsApp/correo vs endpoint *opt-in*).

---

## 6. Decisiones para el médico (con valor por defecto)
1. ¿Empezar solo con **Modo A (exportación manual con vista previa, cero telemetría de red)** durante el piloto cerrado? **Por defecto: sí (reduce carga legal y mantiene cero envíos en red).**
2. ¿Definir usuario activo semanal como **≥ 2 días distintos o ≥ 3 acciones útiles en la semana**? **Por defecto: sí.**
3. ¿Incluir campo voluntario semanal de **tiempo ahorrado estimado** y **reporte de errores** dentro del mismo resumen exportable? **Por defecto: sí.**
