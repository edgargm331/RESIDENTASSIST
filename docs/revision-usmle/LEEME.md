# Revisión de USMLE Assist · Banco completo

Hoja generada desde el contenido publicado con `node herramientas/bancos/revision_usmle_mir.cjs usmle`. No se edita a mano: si cambian los JSON, se vuelve a generar.

## Cómo aprobar
1. Abra cada banco en la tabla inferior y revise viñetas, opciones (la correcta lleva ✅), explicaciones, descarte de distractores y referencias.
2. Siga los criterios de `docs/GUIA-REVISORES.md` y `docs/PLAN-MAESTRO.md` (sección b). No apruebe ni oculte marcas `POR PRECISAR` sin fuente primaria verificable.
3. Responda en el chat indicando aprobación o cambios requeridos. Solo el Dr. Garduño pasa un banco de «Borrador» / «En revisión» a «Aprobado» con fila en `docs/DECISIONES-MEDICO.md`.

## Resumen de bancos

| Archivo | Estado | Casos | Preguntas | Perlas | POR PRECISAR |
|---|---|---|---|---|---|
| `med.json` [Step 2 CK · Medicine (incl. biostatistics and ethics)](med.md) | Borrador | 18 | 20 | — | 2 |
| `peds.json` [Step 2 CK · Pediatrics](peds.md) | Borrador | 7 | 8 | — | 2 |
| `obgyn.json` [Step 2 CK · Obstetrics and Gynecology](obgyn.md) | Borrador | 5 | 5 | — | 0 |
| `psych.json` [Step 2 CK · Psychiatry](psych.md) | Borrador | 4 | 4 | — | 1 |
| `surg.json` [Step 2 CK · Surgery](surg.md) | Borrador | 3 | 3 | — | 0 |
| `step1.json` [Step 1 · Foundational Sciences & Organ Systems](step1.md) | Borrador | 36 | 40 | — | 6 |
| `perlas-us.json` [USMLE high-yield pearls (US guidelines)](perlas-us.md) | Borrador | 0 | 0 | 50 perlas (6 mazos) | 6 |
| **Total** | — | **73** | **80** | **50** | **17** |

## Todo lo marcado «POR PRECISAR» (17)

### [Step 2 CK · Medicine (incl. biostatistics and ethics)](med.md)
- **usmle_med_c005 · guia_ref:** 2015 American Thyroid Association Management Guidelines for Adult Patients with Thyroid Nodules and Differentiated Thyroid Cancer (POR PRECISAR: la guía ATA 2025 excluye nódulos; confirmar si ya salió la guía de nódulos)
- **usmle_med_c010_r1 · descarte D:** Balanced crystalloids are first-line; adding albumin to crystalloids is not suggested (POR PRECISAR contra el texto completo de SSC 2026).

### [Step 2 CK · Pediatrics](peds.md)
- **usmle_peds_c002 · guia_ref:** ACR Appropriateness Criteria®: Vomiting in Infants / Intussusception (POR PRECISAR: año de la versión vigente)
- **usmle_peds_c005 · guia_ref:** CDC/ACIP General Best Practice Guidelines for Immunization: Contraindications and Precautions (POR PRECISAR: verificar calendario CDC vigente)

### [Step 2 CK · Psychiatry](psych.md)
- **usmle_psych_c001 · guia_ref:** Lithium carbonate FDA prescribing information, drug interactions section (POR PRECISAR: año de la etiqueta vigente)

### [Step 1 · Foundational Sciences & Organ Systems](step1.md)
- **usmle_stepone_c006 · guia_ref:** ATS/ERS Pulmonary Physiology Standards and Acid-Base Principles (POR PRECISAR: edición vigente)
- **usmle_stepone_c017 · guia_ref:** NCCN Clinical Practice Guidelines in Oncology: Chronic Myeloid Leukemia (POR PRECISAR: versión vigente)
- **usmle_stepone_c026 · guia_ref:** AANEM Practice Guidance on Lambert-Eaton Myasthenic Syndrome (2020, POR PRECISAR: año exacto)
- **usmle_stepone_c027 · guia_ref:** ACMT/WHO Clinical Toxicology Guidance for Organophosphorus Pesticide Poisoning (2019, POR PRECISAR: año)
- **usmle_stepone_c031 · guia_ref:** AAOS Clinical Practice Guidelines on Humeral Shaft Fractures (POR PRECISAR: documento AAOS vigente)
- **usmle_stepone_c032 · guia_ref:** AAD Clinical Guidance on Autoimmune Blistering Diseases (2020, POR PRECISAR: año)

### [USMLE high-yield pearls (US guidelines)](perlas-us.md)
- **usmle_p_immunization_001 · reverso:** Routine at 11–12 years (may start at 9). CDC 2026 schedule (Jan 2026): a single dose. AAP 2026 schedule: 2 doses if started before 15; 3 doses if started at ≥ 15 or immunocompromised. POR PRECISAR: confirm which schedule NBME follows.
- **usmle_p_immunization_002 · ref:** CDC/ACIP General Best Practice Guidelines for Immunization (POR PRECISAR: versión vigente)
- **usmle_p_immunization_003 · ref:** ACOG Committee Opinion No. 718 (2017, reaffirmed) and CDC/ACIP (POR PRECISAR: versión vigente)
- **usmle_p_immunization_005 · reverso:** A single dose of PCV20 or PCV21 (or PCV15 followed by PPSV23 ≥ 1 year later). POR PRECISAR: verificar calendario de adultos vigente.
- **usmle_p_immunization_005 · ref:** CDC/ACIP Adult Immunization Schedule (2025; POR PRECISAR: año vigente)
- **usmle_p_associations_002 · ref:** NCCN Clinical Practice Guidelines: Pancreatic Adenocarcinoma (POR PRECISAR: versión vigente)

