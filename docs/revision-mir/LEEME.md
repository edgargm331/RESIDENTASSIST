# Revisión de MIR Assist · Banco completo

Hoja generada desde el contenido publicado con `node herramientas/bancos/revision_usmle_mir.cjs mir`. No se edita a mano: si cambian los JSON, se vuelve a generar.

## Cómo aprobar
1. Abra cada banco en la tabla inferior y revise viñetas, opciones (la correcta lleva ✅), explicaciones, descarte de distractores y referencias.
2. Siga los criterios de `docs/GUIA-REVISORES.md` y `docs/PLAN-MAESTRO.md` (sección b). No apruebe ni oculte marcas `POR PRECISAR` sin fuente primaria verificable.
3. Responda en el chat indicando aprobación o cambios requeridos. Solo el Dr. Garduño pasa un banco de «Borrador» / «En revisión» a «Aprobado» con fila en `docs/DECISIONES-MEDICO.md`.

## Resumen de bancos

| Archivo | Estado | Casos | Preguntas | Perlas | POR PRECISAR |
|---|---|---|---|---|---|
| `med.json` [MIR · Medicina (cardiología, neumología, digestivo, nefrología, endocrino, infecciosas, hematología, neurología, reumatología)](med.md) | Aprobado 2026-12-22 | 12 | 13 | — | 0 |
| `cx.json` [MIR · Cirugía general, traumatología, urología y urgencias quirúrgicas](cx.md) | Aprobado 2026-12-22 | 4 | 4 | — | 0 |
| `pedi.json` [MIR · Pediatría](pedi.md) | Aprobado 2026-12-22 | 4 | 4 | — | 0 |
| `gyo.json` [MIR · Ginecología y Obstetricia](gyo.md) | Aprobado 2026-12-22 | 4 | 4 | — | 0 |
| `psiq.json` [MIR · Psiquiatría](psiq.md) | Aprobado 2026-12-22 | 2 | 2 | — | 0 |
| `prev.json` [MIR · Preventiva, bioestadística, ética y legislación](prev.md) | Aprobado 2026-12-22 | 4 | 4 | — | 0 |
| `cardiopulmonar.json` [MIR · Cardiología, neumología y urgencias](cardiopulmonar.md) | Aprobado 2026-12-22 | 21 | 21 | — | 0 |
| `digestivometabolico.json` [MIR · Digestivo, nefrología y endocrinología](digestivometabolico.md) | Aprobado 2026-12-22 | 21 | 21 | — | 0 |
| `sistemicas.json` [MIR · Infecciosas, hematología, reumatología e inmunología](sistemicas.md) | Aprobado 2026-12-22 | 21 | 21 | — | 0 |
| `clinicamedica.json` [MIR · Neurología, oncología, piel, geriatría, fármacos y genética](clinicamedica.md) | Aprobado 2026-12-22 | 21 | 21 | — | 0 |
| `quirurgicas.json` [MIR · Cirugía general, traumatología y vascular](quirurgicas.md) | Aprobado 2026-12-22 | 15 | 15 | — | 0 |
| `especialidades.json` [MIR · Urología, oftalmología y otorrinolaringología](especialidades.md) | Aprobado 2026-12-22 | 15 | 15 | — | 0 |
| `infancia.json` [MIR · Pediatría y adolescencia](infancia.md) | Aprobado 2026-12-22 | 18 | 18 | — | 0 |
| `mujer.json` [MIR · Obstetricia y ginecología](mujer.md) | Aprobado 2026-12-22 | 18 | 18 | — | 0 |
| `saludmental.json` [MIR · Psiquiatría clínica](saludmental.md) | Aprobado 2026-12-22 | 12 | 12 | — | 0 |
| `epidemiologia.json` [MIR · Epidemiología y bioestadística](epidemiologia.md) | Aprobado 2026-12-22 | 24 | 24 | — | 0 |
| `saludpublica.json` [MIR · Prevención, legislación y gestión sanitaria](saludpublica.md) | Aprobado 2026-12-22 | 24 | 24 | — | 0 |
| `ritmos.json` [MIR · Electrocardiografía y función pulmonar](ritmos.md) | Aprobado 2026-12-22 | 12 | 12 | — | 0 |
| `analitica.json` [MIR · Serología, equilibrio ácido-base y tiroides](analitica.md) | Aprobado 2026-12-22 | 18 | 18 | — | 0 |
| `consultas.json` [MIR · Infecciones, hematología y autoinmunidad](consultas.md) | Aprobado 2026-12-22 | 18 | 18 | — | 0 |
| `exploracion.json` [MIR · Neurología, oncología y piel](exploracion.md) | Aprobado 2026-12-22 | 18 | 18 | — | 0 |
| `guardiamedica.json` [MIR · Geriatría, shock y toxicología](guardiamedica.md) | Aprobado 2026-12-22 | 18 | 18 | — | 0 |
| `bases.json` [MIR · Inmunología y genética](bases.md) | Aprobado 2026-12-22 | 10 | 10 | — | 0 |
| `cirugia.json` [MIR · Cirugía digestiva, traumatología y urología](cirugia.md) | Aprobado 2026-12-22 | 15 | 15 | — | 0 |
| `sentidos.json` [MIR · Vascular, oftalmología y otorrinolaringología](sentidos.md) | Aprobado 2026-12-22 | 15 | 15 | — | 0 |
| `crecimiento.json` [MIR · Evaluación clínica en pediatría](crecimiento.md) | Aprobado 2026-12-22 | 20 | 20 | — | 0 |
| `reproductiva.json` [MIR · Gestación y salud ginecológica](reproductiva.md) | Aprobado 2026-12-22 | 20 | 20 | — | 0 |
| `conducta.json` [MIR · Patrones de personalidad](conducta.md) | Aprobado 2026-12-22 | 6 | 6 | — | 0 |
| `metodos.json` [MIR · Derechos del paciente y lectura crítica](metodos.md) | Aprobado 2026-12-22 | 10 | 10 | — | 0 |
| `perlas-es.json` [Perlas MIR (guías españolas y europeas)](perlas-es.md) | Aprobado 2026-12-22 | 0 | 0 | 24 perlas (6 mazos) | 0 |
| **Total** | — | **420** | **421** | **24** | **0** |

## Todo lo marcado «POR PRECISAR» (0)

