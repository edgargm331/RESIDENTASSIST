# Revisión de MIR Assist · Banco completo

Hoja generada desde el contenido publicado con `node herramientas/bancos/revision_usmle_mir.cjs mir`. No se edita a mano: si cambian los JSON, se vuelve a generar.

## Cómo aprobar
1. Abra cada banco en la tabla inferior y revise viñetas, opciones (la correcta lleva ✅), explicaciones, descarte de distractores y referencias.
2. Siga los criterios de `docs/GUIA-REVISORES.md` y `docs/PLAN-MAESTRO.md` (sección b). No apruebe ni oculte marcas `POR PRECISAR` sin fuente primaria verificable.
3. Responda en el chat indicando aprobación o cambios requeridos. Solo el Dr. Garduño pasa un banco de «Borrador» / «En revisión» a «Aprobado» con fila en `docs/DECISIONES-MEDICO.md`.

## Resumen de bancos

| Archivo | Estado | Casos | Preguntas | Perlas | POR PRECISAR |
|---|---|---|---|---|---|
| `med.json` [MIR · Medicina (cardiología, neumología, digestivo, nefrología, endocrino, infecciosas, hematología, neurología, reumatología)](med.md) | Borrador | 12 | 13 | — | 0 |
| `cx.json` [MIR · Cirugía general, traumatología, urología y urgencias quirúrgicas](cx.md) | Borrador | 4 | 4 | — | 1 |
| `pedi.json` [MIR · Pediatría](pedi.md) | Borrador | 4 | 4 | — | 1 |
| `gyo.json` [MIR · Ginecología y Obstetricia](gyo.md) | Borrador | 4 | 4 | — | 1 |
| `psiq.json` [MIR · Psiquiatría](psiq.md) | Borrador | 2 | 2 | — | 1 |
| `prev.json` [MIR · Preventiva, bioestadística, ética y legislación](prev.md) | Borrador | 4 | 4 | — | 1 |
| `perlas-es.json` [Perlas MIR (guías españolas y europeas)](perlas-es.md) | Borrador | 0 | 0 | 24 perlas (6 mazos) | 2 |
| **Total** | — | **30** | **31** | **24** | **7** |

## Todo lo marcado «POR PRECISAR» (7)

### [MIR · Cirugía general, traumatología, urología y urgencias quirúrgicas](cx.md)
- **mir_cx_c004 · guia_ref:** ATLS 11.ª ed. (American College of Surgeons, 2025) — POR PRECISAR texto literal del manual

### [MIR · Pediatría](pedi.md)
- **mir_pedi_c002_r1 · explicación:** Con Kawasaki completo se administra IGIV 2 g/kg en dosis única (en 8–12 h) más AAS a dosis moderadas (30–50 mg/kg/día) en la fase aguda, pasando después a dosis bajas (3–5 mg/kg/día) (AHA 2024; tope en adultos POR PRECISAR). Debe darse en los primeros 10 días de fiebre.

### [MIR · Ginecología y Obstetricia](gyo.md)
- **mir_gyo_c002 · guia_ref:** Protocolo SEGO: Embarazo ectópico (Prog Obstet Ginecol 2007); NICE NG126 Ectopic pregnancy and miscarriage (2019, actualizada 2023) — POR PRECISAR si existe una GAP SEGO posterior

### [MIR · Psiquiatría](psiq.md)
- **mir_psiq_c001 · guia_ref:** Ficha técnica de haloperidol (AEMPS/CIMA); NICE CKS: neuroleptic malignant syndrome — POR PRECISAR guía de referencia española

### [MIR · Preventiva, bioestadística, ética y legislación](prev.md)
- **mir_prev_c003 · guia_ref:** Cartera común de servicios del SNS: cribado poblacional de cáncer colorrectal (RD 1030/2006, actualizado por la Orden SND/356/2026, de 13 de abril) — POR PRECISAR n.º BOE-A

### [Perlas MIR (guías españolas y europeas)](perlas-es.md)
- **mir_p_guias_es_003 · ref:** ESGE: hemorragia por úlcera péptica (2026; actualiza NVUGIH 2021) — POR PRECISAR referencia primaria
- **mir_p_vacunas_cisns_003 · ref:** Recomendaciones de vacunación frente a gripe, Ministerio de Sanidad — POR PRECISAR temporada 2026–2027

