# Revisión de ENARM Assist · Banco completo

Hoja generada desde el contenido publicado con `node herramientas/enarm/revision.cjs`. No se edita a mano: si cambian los JSON, se vuelve a generar.

## Cómo aprobar
1. Abra cada banco en la tabla inferior y revise viñetas, opciones (la correcta lleva ✅), explicaciones, descarte de distractores y referencias.
2. Siga los criterios de `docs/GUIA-REVISORES.md` y `docs/PLAN-MAESTRO.md` (sección b). No apruebe ni oculte marcas `POR PRECISAR` sin fuente primaria verificable.
3. Responda en el chat indicando aprobación o cambios requeridos (por ejemplo: «Apruebo mi-alto-rendimiento» o «Cambiar reactivo X: …»). Solo el Dr. Garduño pasa un banco de «Borrador» / «En revisión» a «Aprobado» con fila en `docs/DECISIONES-MEDICO.md`.

## Resumen de bancos

| Archivo | Estado | Casos | Reactivos | Detalle (F/M/D o Perlas) | POR PRECISAR |
|---|---|---|---|---|---|
| `mi-alto-rendimiento.json` [Medicina Interna — Alto Rendimiento ENARM](mi-alto-rendimiento.md) | Borrador | 25 | 78 | F/M/D 27/33/18 | 25 |
| `pedi-alto-rendimiento.json` [Pediatría — Alto Rendimiento ENARM](pedi-alto-rendimiento.md) | Borrador | 20 | 61 | F/M/D 19/30/12 | 20 |
| `gyo-alto-rendimiento.json` [Ginecología y Obstetricia — Alto Rendimiento ENARM](gyo-alto-rendimiento.md) | Borrador | 19 | 59 | F/M/D 18/29/12 | 19 |
| `cx-alto-rendimiento.json` [Cirugía General — Alto Rendimiento ENARM](cx-alto-rendimiento.md) | Borrador | 16 | 50 | F/M/D 16/25/9 | 15 |
| `ingles-medico.json` [Inglés Médico — Casos seriados ENARM](ingles-medico.md) | Borrador | 14 | 32 | F/M/D 4/23/5 (32 inglés) | 13 |
| `vol1-enarm.json` [Volumen 1 — Troncal General y Urgencias ENARM](vol1-enarm.md) | Borrador | 91 | 289 | F/M/D 107/162/20 (18 inglés) | 0 |
| `vol2-enarm.json` [Volumen 2 — Subespecialidades, Salud Pública y Transversales](vol2-enarm.md) | Borrador | 91 | 283 | F/M/D 122/145/16 (18 inglés) | 0 |
| `vol3-enarm.json` [Volumen 3 — Alta Complejidad, Críticos y Cirugía](vol3-enarm.md) | Borrador | 91 | 280 | F/M/D 112/153/15 (18 inglés) | 0 |
| `vol4-enarm.json` [Volumen 4 — Especialidades Avanzadas y Normativa MX](vol4-enarm.md) | Borrador | 90 | 288 | F/M/D 30/156/102 (16 inglés) | 0 |
| `vol5-enarm.json` [Volumen 5 — Integración Clínica y Urgencias ENARM](vol5-enarm.md) | Borrador | 90 | 288 | F/M/D 51/147/90 (16 inglés) | 0 |
| `srs-perlas-mx.json` [Perlas ENARM México — mazos de repaso espaciado](srs-perlas-mx.md) | Borrador | 0 | 0 | 66 perlas (6 mazos) | 12 |
| `srs-perlas-vol1-5.json` [Perlas ENARM Volúmenes 1–5 — Repaso Espaciado](srs-perlas-vol1-5.md) | Borrador | 0 | 0 | 1080 perlas (6 mazos) | 0 |
| **Total** | — | **547** | **1708** | **F/M/D 506/903/299 · 118 inglés · 1146 perlas** | **104** |

## Todo lo marcado «POR PRECISAR» (104)

### [Medicina Interna — Alto Rendimiento ENARM](mi-alto-rendimiento.md)
- **enarm_mi_c001 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento del infarto agudo de miocardio con elevación del segmento ST (año POR PRECISAR) · ESC 2023 Síndromes coronarios agudos
- **enarm_mi_c002 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento de la cetoacidosis diabética (año POR PRECISAR) · ADA 2009 Hyperglycemic Crises · Consenso ADA/EASD/JBDS 2024
- **enarm_mi_c002_r3 · explicación:** La insulina mete potasio a la célula; si el K es < 3.5 mEq/L se repone primero y se difiere la insulina para evitar arritmias graves; con K ≥ 3.5 se inicia la insulina y se agrega potasio a las soluciones mientras el K no esté alto (consenso ADA/EASD/JBDS 2024; límite superior POR PRECISAR). La guía ADA 2009 usaba 3.3 mEq/L; el corte a enseñar es 3.5.
- **enarm_mi_c003 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento de casos nuevos de tuberculosis pulmonar (año POR PRECISAR) · OMS Consolidated guidelines on tuberculosis
- **enarm_mi_c003_r2 · explicación:** El caso nuevo de TB pulmonar sensible se trata con el esquema primario acortado supervisado (TAES): 2 meses HRZE + 4 meses HR. El número exacto de dosis y la periodicidad de la fase de sostén siguen la NOM-006 vigente (POR PRECISAR la versión que use el médico).
- **enarm_mi_c004 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento de la peritonitis bacteriana espontánea (año POR PRECISAR) · AASLD 2021 Ascites, SBP and HRS · EASL 2018 Decompensated cirrhosis
- **enarm_mi_c004_r3 · explicación:** La cefalosporina de tercera generación cubre enterobacterias (causa habitual). La albúmina reduce el riesgo de síndrome hepatorrenal y la mortalidad, en especial si creatinina > 1 mg/dL o bilirrubina > 4 mg/dL (algunos protocolos limitan a 150 g el día 1 y 100 g el día 3: POR PRECISAR). En infección nosocomial o con resistencia local se amplía la cobertura.
- **enarm_mi_c005 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento farmacológico de la diabetes mellitus tipo 2 en el primer nivel de atención (año POR PRECISAR) · ADA Standards of Care in Diabetes 2025
- **enarm_mi_c006 · gpc_ref:** ESC Guidelines for the management of atrial fibrillation (2024) · GPC IMSS fibrilación auricular (clave y año POR PRECISAR)
- **enarm_mi_c007 · gpc_ref:** ESC Guidelines for the diagnosis and management of acute pulmonary embolism (2019) · GPC IMSS enfermedad tromboembólica venosa (clave y año POR PRECISAR)
- **enarm_mi_c008 · gpc_ref:** UK Kidney Association Clinical Practice Guideline: Management of Hyperkalaemia in Adults (2023, act. jul 2026) · GPC IMSS lesión renal aguda (clave y año POR PRECISAR)
- **enarm_mi_c008_r2 · explicación:** Ante hiperkalemia con cambios electrocardiográficos se administra gluconato de calcio al 10 % 30 mL IV en 10 minutos para estabilizar la membrana miocárdica (en pacientes con digoxina se infunde más lento, velocidad POR PRECISAR), seguido de medidas de redistribución (insulina + glucosa, salbutamol) y eliminación (UK Kidney Association 2023).
- **enarm_mi_c009 · gpc_ref:** AHA/ASA Guidelines for the Early Management of Patients With Acute Ischemic Stroke (2019) · GPC IMSS enfermedad vascular cerebral isquémica (clave y año POR PRECISAR)
- **enarm_mi_c010 · gpc_ref:** European Society of Endocrinology Clinical Practice Guideline on diagnosis and treatment of hyponatraemia (2014) · GPC IMSS alteraciones del sodio (clave y año POR PRECISAR)
- **enarm_mi_c011 · gpc_ref:** ESC Guidelines for the diagnosis and treatment of acute and chronic heart failure (2021, act. 2023) · GPC IMSS insuficiencia cardiaca crónica (clave y año POR PRECISAR)
- **enarm_mi_c012 · gpc_ref:** ATA Guidelines for the Treatment of Hypothyroidism (2014) · GPC IMSS hipotiroidismo en el adulto (clave y año POR PRECISAR)
- **enarm_mi_c013 · gpc_ref:** ACR/EULAR Rheumatoid Arthritis Classification Criteria (2010) · EULAR 2022 · GPC IMSS artritis reumatoide (clave y año POR PRECISAR)
- **enarm_mi_c014 · gpc_ref:** GOLD Global Strategy for COPD (2024/2025) · GPC IMSS diagnóstico y tratamiento de EPOC (clave y año POR PRECISAR)
- **enarm_mi_c015 · gpc_ref:** ATA Guidelines for Diagnosis and Management of Hyperthyroidism (2016) · GPC IMSS hipertiroidismo (clave y año POR PRECISAR)
- **enarm_mi_c017 · gpc_ref:** BSH Guideline for diagnosis and treatment of cobalamin and folate disorders (2014/act.) · GPC IMSS anemia megaloblástica (clave y año POR PRECISAR)
- **enarm_mi_c018 · gpc_ref:** KDIGO Clinical Practice Guideline for CKD Evaluation and Management (2024) · GPC IMSS enfermedad renal crónica (clave y año POR PRECISAR)
- **enarm_mi_c019 · gpc_ref:** OMS/OPS Directrices para el diagnóstico clínico y el tratamiento del dengue (2022) · GPC SSA dengue (clave y año POR PRECISAR)
- **enarm_mi_c021 · gpc_ref:** American Epilepsy Society (AES) Evidence-Based Guideline for Status Epilepticus (2016) · GPC IMSS estado epiléptico (clave y año POR PRECISAR)
- **enarm_mi_c022 · gpc_ref:** APA Practice Guideline for Major Depressive Disorder · GPC SS/IMSS trastorno depresivo (clave y año POR PRECISAR)
- **enarm_mi_c024 · gpc_ref:** NIH/HIVMA/IDSA Opportunistic Infections Guidelines (2024) · GPC SSA/IMSS VIH/SIDA (clave y año POR PRECISAR)

### [Pediatría — Alto Rendimiento ENARM](pedi-alto-rendimiento.md)
- **enarm_pedi_c001 · gpc_ref:** GPC SSA-156-08: Prevención, diagnóstico y tratamiento de diarrea aguda en niños de 2 meses a 5 años en el primer y segundo nivel de atención (actualización GPC-SS-156-24: texto POR PRECISAR) · OMS Tratamiento de la diarrea (planes A, B, C)
- **enarm_pedi_c002 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento de la laringotraqueítis aguda en pacientes mayores de 3 meses hasta 15 años (año POR PRECISAR)
- **enarm_pedi_c003 · gpc_ref:** GPC IMSS-395-10: Diagnóstico y tratamiento de la enfermedad de Kawasaki (síndrome mucocutáneo linfonodular) (año de actualización POR PRECISAR) · AHA 2024 (Jone, Circulation 2024;150:e481) · AHA 2017
- **enarm_pedi_c003_r2 · explicación:** La IGIV 2 g/kg en 10–12 h, idealmente en los primeros 10 días de fiebre, reduce los aneurismas coronarios. Se agrega AAS 80–100 mg/kg/día en 4 dosis hasta 48 h sin fiebre (GPC IMSS-395-10; la AHA 2024 acepta 30–50 mg/kg/día) y después 3–5 mg/kg/día en una dosis por 6–8 semanas si no hay daño coronario. Ni la GPC ni la AHA fijan un tope en mg para la dosis baja (en la práctica 81–100 mg/día: POR PRECISAR). Kawasaki es una de las pocas indicaciones de AAS en niños.
- **enarm_pedi_c004 · gpc_ref:** SSA: Manual de procedimientos estandarizados para la vigilancia epidemiológica de las enfermedades prevenibles por vacunación (año POR PRECISAR) · OMS Sarampión: vitamina A
- **enarm_pedi_c005 · gpc_ref:** GPC: Tamiz, diagnóstico y tratamiento del hipotiroidismo congénito en el primer nivel de atención (año POR PRECISAR) · Lineamiento técnico de tamiz neonatal SSA
- **enarm_pedi_c006 · gpc_ref:** AAP Clinical Practice Guideline: Diagnosis, Management, and Prevention of Bronchiolitis (2014) · GPC IMSS bronquiolitis en niños (clave y año POR PRECISAR)
- **enarm_pedi_c007 · gpc_ref:** AAP Clinical Practice Guideline: Urinary Tract Infection (2011, reafirmada 2016) · GPC IMSS infección de vías urinarias en pediatría (clave y año POR PRECISAR)
- **enarm_pedi_c008 · gpc_ref:** WAO Anaphylaxis Guidance (2020) · GPC IMSS diagnóstico y tratamiento de la anafilaxia (clave y año POR PRECISAR)
- **enarm_pedi_c009 · gpc_ref:** AAP Clinical Practice Guideline: Management of Hyperbilirubinemia in the Newborn Infant ≥ 35 Weeks (2022) · GPC IMSS ictericia neonatal (clave y año POR PRECISAR)
- **enarm_pedi_c010 · gpc_ref:** GINA Global Strategy for Asthma Management and Prevention (2025) · GPC IMSS asma en menores de 18 años (clave y año POR PRECISAR)
- **enarm_pedi_c011 · gpc_ref:** AAP Red Book: Bacterial Meningitis (2024) · GPC IMSS meningitis bacteriana aguda en pediatría (clave y año POR PRECISAR)
- **enarm_pedi_c012 · gpc_ref:** AAP Clinical Practice Guideline: Febrile Seizures (2011, reafirmada) · GPC IMSS crisis convulsiva febril en pediatría (clave y año POR PRECISAR)
- **enarm_pedi_c013 · gpc_ref:** European Consensus Guidelines on Management of RDS (2022) · GPC IMSS dificultad respiratoria del recién nacido (clave y año POR PRECISAR)
- **enarm_pedi_c014 · gpc_ref:** GPC SS/IMSS Estenosis hipertrófica congénita del píloro (clave y año POR PRECISAR)
- **enarm_pedi_c015 · gpc_ref:** PIDS/IDSA Pediatric Community-Acquired Pneumonia Guideline (2011) · GPC IMSS neumonía adquirida en la comunidad en niños (clave y año POR PRECISAR)
- **enarm_pedi_c016 · gpc_ref:** KDIGO Clinical Practice Guideline for Glomerular Diseases (2021/2024) · GPC IMSS síndrome nefrótico en pediatría (clave y año POR PRECISAR)
- **enarm_pedi_c017 · gpc_ref:** ISPAD Clinical Practice Consensus Guidelines: DKA (2022) · DECISIONES-MEDICO filas 36–37 · GPC SSA/IMSS CAD pediátrica (clave y año POR PRECISAR)
- **enarm_pedi_c018 · gpc_ref:** CDC Pertussis Guidelines · GPC IMSS/SS Prevención, diagnóstico y tratamiento de tos ferina (clave y año POR PRECISAR)
- **enarm_pedi_c019 · gpc_ref:** SHARE Consensus Recommendations for IgA Vasculitis / HSP (2019) · GPC IMSS púrpura de Henoch-Schönlein (clave y año POR PRECISAR)

### [Ginecología y Obstetricia — Alto Rendimiento ENARM](gyo-alto-rendimiento.md)
- **enarm_gyo_c002 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento del embarazo tubario (año POR PRECISAR) · ACOG Practice Bulletin 193 Tubal Ectopic Pregnancy (2018)
- **enarm_gyo_c003 · gpc_ref:** GPC IMSS: Prevención y manejo de la hemorragia posparto en el primer, segundo y tercer nivel de atención (año POR PRECISAR) · OMS 2017 ácido tranexámico en HPP
- **enarm_gyo_c003_r2 · explicación:** El manejo es simultáneo: pedir ayuda (código rojo), dos accesos venosos, cristaloides, masaje uterino y uterotónicos (oxitocina primera línea; luego ergonovina si no hay hipertensión, carbetocina o misoprostol). El ácido tranexámico 1 g IV en 10 minutos dentro de las 3 h reduce la mortalidad por sangrado; segunda dosis de 1 g si persiste a los 30 min o reaparece en 24 h. Dosis y máximo de oxitocina en infusión según la GPC vigente (POR PRECISAR).
- **enarm_gyo_c003_r3 · explicación:** El manejo activo del alumbramiento, con oxitocina como uterotónico de elección, es la principal medida preventiva de hemorragia posparto. Tras la oxitocina, la OMS recomienda vigilar el tono y dar masaje si hay atonía (no masaje sostenido rutinario; comparar con la GPC: POR PRECISAR).
- **enarm_gyo_c004 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento de la diabetes en el embarazo (año POR PRECISAR) · ADA Standards of Care 2025, sección 15
- **enarm_gyo_c005 · gpc_ref:** GPC: Prevención y detección oportuna del cáncer cervicouterino en el primer nivel de atención (año POR PRECISAR)
- **enarm_gyo_c005_r2 · explicación:** La NOM-014 (modificada) establece citología cervical de 25 a 64 años y la detección biomolecular de VPH en mujeres de 35 a 64 años, con intervalos según resultados. (Verificar con el médico si el programa estatal vigente cambió edades o intervalos: POR PRECISAR.)
- **enarm_gyo_c006 · gpc_ref:** WHO/FIGO/ICM Consolidated guidelines for postpartum haemorrhage (2025) · OMS 2012/2023 · FIGO 2022 · GPC IMSS hemorragia posparto (clave y año POR PRECISAR)
- **enarm_gyo_c007 · gpc_ref:** ACOG Practice Bulletin 193: Tubal Ectopic Pregnancy (2018) · GPC IMSS embarazo tubario (clave y año POR PRECISAR)
- **enarm_gyo_c008 · gpc_ref:** ACOG Committee Opinion 797: Prevention of Group B Streptococcal Early-Onset Disease in Newborns (2020) · GPC IMSS sepsis neonatal / RPM (clave y año POR PRECISAR)
- **enarm_gyo_c010 · gpc_ref:** ACOG Practice Bulletin 217: Prelabor Rupture of Membranes (2020) · GPC IMSS ruptura prematura de membranas (clave y año POR PRECISAR)
- **enarm_gyo_c011 · gpc_ref:** FIGO PALM-COEIN Classification (2018) · ACOG Practice Bulletin 136 · GPC IMSS hemorragia uterina anormal (clave y año POR PRECISAR)
- **enarm_gyo_c012 · gpc_ref:** CDC Sexually Transmitted Infections Treatment Guidelines: Pelvic Inflammatory Disease (2021) · GPC IMSS EPI (clave y año POR PRECISAR)
- **enarm_gyo_c013 · gpc_ref:** ACOG Practice Bulletin No. 234 (2021) · ACOG CO 652 / MgSO4 Neuroprotection · GPC IMSS parto pretérmino (clave y año POR PRECISAR)
- **enarm_gyo_c014 · gpc_ref:** ACOG / SMFM Obstetric Hemorrhage Guidelines · GPC IMSS hemorragia de la segunda mitad del embarazo (clave y año POR PRECISAR)
- **enarm_gyo_c015 · gpc_ref:** International Evidence-Based Guideline for Assessment and Management of PCOS (2023) · GPC IMSS SOP (clave y año POR PRECISAR)
- **enarm_gyo_c016 · gpc_ref:** GPC IMSS Diagnóstico y tratamiento del cáncer de mama (clave y año POR PRECISAR) · NCCN Breast Cancer
- **enarm_gyo_c017 · gpc_ref:** ACOG Practice Bulletin No. 181: Prevention of Rh D Alloimmunization (2017) · GPC IMSS isoinmunización Rh (clave y año POR PRECISAR)
- **enarm_gyo_c018 · gpc_ref:** CDC STI Treatment Guidelines (2021) · GPC IMSS vaginitis infecciosa en mujeres en edad reproductiva (clave y año POR PRECISAR)

### [Cirugía General — Alto Rendimiento ENARM](cx-alto-rendimiento.md)
- **enarm_cx_c001 · gpc_ref:** GPC IMSS: Diagnóstico de apendicitis aguda (año POR PRECISAR) · WSES Jerusalem Guidelines 2020
- **enarm_cx_c002 · gpc_ref:** Tokyo Guidelines 2018 (TG18) · GPC IMSS: Diagnóstico y tratamiento de colecistitis y coledocolitiasis (año POR PRECISAR)
- **enarm_cx_c003 · gpc_ref:** Clasificación de Atlanta revisada 2012 · ACG Guideline Acute Pancreatitis 2024 · GPC IMSS: Diagnóstico y tratamiento de pancreatitis aguda (año POR PRECISAR)
- **enarm_cx_c004 · gpc_ref:** ATLS 11.ª edición (American College of Surgeons, 2025; cotejar sitio de punción con el compendio oficial: POR PRECISAR) · GPC de atención inicial del trauma torácico (POR PRECISAR)
- **enarm_cx_c005 · gpc_ref:** ATLS 11.ª edición (2025; esquema de líquidos POR PRECISAR) · ABA · GPC IMSS: Manejo del paciente gran quemado (año POR PRECISAR)
- **enarm_cx_c006 · gpc_ref:** ATLS 10.ª ed. (2018) · Mutschler et al. Crit Care 2013 (índice de choque) · CRASH-2 (ácido tranexámico) · GPC IMSS choque hipovolémico (clave y año POR PRECISAR)
- **enarm_cx_c007 · gpc_ref:** WSES Bologna Guidelines for diagnosis and management of adhesive small bowel obstruction (2017) · GPC IMSS oclusión intestinal (clave y año POR PRECISAR)
- **enarm_cx_c008 · gpc_ref:** WSES Guidelines for the management of acute colonic diverticulitis (2020) · GPC IMSS enfermedad diverticular (clave y año POR PRECISAR)
- **enarm_cx_c009 · gpc_ref:** ACG Clinical Guideline: Upper Gastrointestinal and Ulcer Bleeding (2021) · MINT Trial NEJM 2023 (umbral en IAM) · GPC IMSS hemorragia digestiva alta (clave y año POR PRECISAR)
- **enarm_cx_c010 · gpc_ref:** BOAST Open Fractures (2017) · AAOS Clinical Practice Guideline · GPC IMSS fracturas expuestas (clave y año POR PRECISAR)
- **enarm_cx_c012 · gpc_ref:** NCCN Colon/Rectal Cancer Guidelines (2024) · GPC IMSS cáncer de colon y recto (clave y año POR PRECISAR)
- **enarm_cx_c013 · gpc_ref:** HerniaSurge World Guidelines for Groin Hernia Management (2018/2023) · GPC IMSS hernia inguinal (clave y año POR PRECISAR)
- **enarm_cx_c014 · gpc_ref:** ATLS 10.ª/11.ª ed. (ACS) · Brain Trauma Foundation Guidelines · GPC IMSS TCE (clave y año POR PRECISAR)
- **enarm_cx_c015 · gpc_ref:** NICE Clinical Guideline CG124 (act. 2023) · AAOS Hip Fractures Guideline · GPC IMSS fractura de cadera en adulto mayor (clave y año POR PRECISAR)
- **enarm_cx_c016 · gpc_ref:** EAU Paediatric Urology / Acute Scrotum Guidelines · AUA Acute Scrotum Guidance · GPC IMSS escroto agudo (clave y año POR PRECISAR)

### [Inglés Médico — Casos seriados ENARM](ingles-medico.md)
- **enarm_ingles_c001 · gpc_ref:** GPC IMSS: Prevención, diagnóstico y tratamiento de la anemia por deficiencia de hierro en adultos (año POR PRECISAR)
- **enarm_ingles_c002 · gpc_ref:** AAP Clinical Practice Guideline: Diagnosis and Management of Acute Otitis Media (2013) · GPC IMSS otitis media aguda en pediatría (POR PRECISAR)
- **enarm_ingles_c003 · gpc_ref:** GPC IMSS: Diagnóstico y tratamiento de la infección del tracto urinario en el embarazo (año POR PRECISAR) · USPSTF 2019 Asymptomatic Bacteriuria
- **enarm_ingles_c004 · gpc_ref:** WSES Guidelines on perforated and bleeding peptic ulcer (2020) · GPC IMSS úlcera péptica complicada (POR PRECISAR)
- **enarm_ingles_c005 · gpc_ref:** ATS/IDSA Clinical Practice Guideline: Diagnosis and Treatment of Adults with Community-acquired Pneumonia (2019) · GPC IMSS neumonía adquirida en la comunidad (clave y año POR PRECISAR)
- **enarm_ingles_c006 · gpc_ref:** BOAST: Diagnosis and Management of Compartment Syndrome of the Limbs (2025) · AAOS Management of Acute Compartment Syndrome (clave y año POR PRECISAR)
- **enarm_ingles_c007 · gpc_ref:** ACOG Practice Bulletin 222: Gestational Hypertension and Preeclampsia (2020) · GPC IMSS preeclampsia (clave y año POR PRECISAR)
- **enarm_ingles_c008 · gpc_ref:** AAP Red Book: Giardiasis & Amebiasis (2024) · GPC IMSS infecciones intestinales parasitarias (clave y año POR PRECISAR)
- **enarm_ingles_c010 · gpc_ref:** APS/AAP Pediatric Surgery Guidelines: Intussusception · GPC IMSS invaginación intestinal en pediatría (clave y año POR PRECISAR)
- **enarm_ingles_c011 · gpc_ref:** ACR Guideline for the Management of Gout (2020) · GPC IMSS artritis gotosa aguda (clave y año POR PRECISAR)
- **enarm_ingles_c012 · gpc_ref:** ACOG Postpartum Infection Guidance · GPC IMSS infección puerperal (clave y año POR PRECISAR)
- **enarm_ingles_c013 · gpc_ref:** WHO / Clinical Toxicology Guidelines for Organophosphorus Pesticide Poisoning · GPC SS intoxicación por plaguicidas (clave y año POR PRECISAR)
- **enarm_ingles_c014 · gpc_ref:** Tokyo Guidelines 2018 (TG18) for Acute Cholangitis · GPC IMSS colangitis aguda (clave y año POR PRECISAR)

### [Perlas ENARM México — mazos de repaso espaciado](srs-perlas-mx.md)
- **enarm_p_vacunacion_001 · ref:** CENSIA · Esquema de vacunación vigente (año POR PRECISAR)
- **enarm_p_vacunacion_002 · ref:** CENSIA · Esquema de vacunación vigente (año POR PRECISAR)
- **enarm_p_vacunacion_003 · ref:** CENSIA · Esquema de vacunación vigente (año POR PRECISAR)
- **enarm_p_vacunacion_004 · ref:** CENSIA · Esquema de vacunación vigente (año POR PRECISAR)
- **enarm_p_vacunacion_005 · reverso:** 12 y 18 meses (la segunda dosis se adelantó de los 6 años a los 18 meses; confirmar año del cambio: POR PRECISAR).
- **enarm_p_vacunacion_006 · ref:** CENSIA · Esquema de vacunación vigente (año POR PRECISAR)
- **enarm_p_vacunacion_007 · reverso:** Tdpa en cada embarazo a partir de la semana 20 (ventana exacta POR PRECISAR); influenza estacional en cualquier trimestre; COVID-19 según el lineamiento vigente. Contraindicadas las de virus vivos (SRP, varicela).
- **enarm_p_vacunacion_007 · ref:** CENSIA · Lineamientos de vacunación en el embarazo (año POR PRECISAR)
- **enarm_p_vacunacion_008 · reverso:** Neumocócica (polisacárida 23-valente o conjugada según disponibilidad) e influenza anual; Td de refuerzo cada 10 años; COVID-19 según el lineamiento vigente (POR PRECISAR).
- **enarm_p_vacunacion_008 · ref:** CENSIA · Esquema del adulto mayor (año POR PRECISAR)
- **enarm_p_vacunacion_010 · reverso:** Primera dosis a los 2 meses; no iniciar después de las 14 semanas 6 días ni aplicar dosis después de los 8 meses de edad. Número de dosis según el biológico (POR PRECISAR el vigente).
- **enarm_p_umbrales_008 · ref:** ATLS 11.ª ed. (2025; POR PRECISAR) · Parkland

