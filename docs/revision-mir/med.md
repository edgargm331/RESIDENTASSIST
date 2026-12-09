# MIR · Medicina (cardiología, neumología, digestivo, nefrología, endocrino, infecciosas, hematología, neurología, reumatología)

**Módulo:** med · **Estado:** Aprobado 2026-12-09 · **Archivo:** `apps/mir/data/med.json` · **Casos:** 12 · **Preguntas:** 13

[← Volver al índice](LEEME.md)

## 1. mir_med_c001 — SCACEST: estrategia de reperfusión

**Área:** med · **Asignatura:** cardiologia · **Guía:** ESC 2023 Guidelines for the management of acute coronary syndromes · **Etiquetas:** urgencias

> Varón de 58 años, fumador e hipertenso, que acude a urgencias de un hospital comarcal sin sala de hemodinámica por dolor torácico opresivo de 90 minutos de evolución. El ECG muestra elevación del ST de 3 mm en II, III y aVF. Está hemodinámicamente estable. El traslado al hospital de referencia con angioplastia disponible 24 horas se estima en 45 minutos.

### mir_med_c001_r1 (siguiente_paso)

**¿Cuál es la estrategia de reperfusión más adecuada?**

- ✅ **A)** Traslado inmediato para angioplastia primaria
- **B)** Fibrinólisis en el hospital comarcal y alta si se resuelve el dolor
- **C)** Esperar a la troponina para confirmar el infarto antes de decidir
- **D)** Ingreso en planta con doble antiagregación y coronariografía programada en 72 horas

**Explicación:** En el SCACEST de < 12 h la angioplastia primaria es la estrategia de elección si puede realizarse en ≤ 120 min desde el diagnóstico electrocardiográfico; si no, fibrinólisis en ≤ 10 min y traslado (ESC 2023).

**Descarte de distractores:**
- **B):** La fibrinólisis solo se prefiere si la angioplastia no puede hacerse en ≤ 120 min desde el diagnóstico; aquí sí es posible.
- **C):** En el SCACEST el diagnóstico es electrocardiográfico; esperar a la troponina retrasa la reperfusión.
- **D):** La coronariografía diferida no es reperfusión; el SCACEST de < 12 h requiere reperfusión inmediata.

### mir_med_c001_r2 (tratamiento)

**Tras la angioplastia con implante de stent farmacoactivo, sin alto riesgo hemorrágico, ¿qué tratamiento antiagregante corresponde por defecto?**

- **A)** AAS en monoterapia indefinida desde el alta
- ✅ **B)** AAS más prasugrel o ticagrelor durante 12 meses
- **C)** Clopidogrel más anticoagulante oral durante 1 mes
- **D)** AAS más clopidogrel durante 1 mes y después suspender ambos

**Explicación:** La ESC 2023 recomienda doble antiagregación con AAS y un inhibidor potente del P2Y12 (prasugrel o ticagrelor) durante 12 meses por defecto, salvo alto riesgo hemorrágico; el AAS se mantiene de forma indefinida.

**Descarte de distractores:**
- **A):** Tras un SCA con stent se indica doble antiagregación; la monoterapia desde el alta es insuficiente.
- **C):** La anticoagulación solo se añade si hay otra indicación (p. ej., fibrilación auricular).
- **D):** El AAS se mantiene de por vida y la doble antiagregación estándar dura 12 meses.

## 2. mir_med_c002 — Fibrilación auricular: anticoagulación

**Área:** med · **Asignatura:** cardiologia · **Guía:** ESC 2024 Guidelines for the management of atrial fibrillation (CHA2DS2-VA) · **Etiquetas:** —

> Varón de 72 años con hipertensión arterial bien controlada que consulta en atención primaria por palpitaciones. El ECG confirma fibrilación auricular. No tiene antecedentes hemorrágicos y su filtrado glomerular estimado es de 68 mL/min/1,73 m². No tiene valvulopatía mitral reumática ni prótesis mecánica.

### mir_med_c002_r1 (tratamiento)

**Respecto a la prevención de ictus, ¿qué es lo más adecuado?**

- **A)** Antiagregar con AAS 100 mg al día
- **B)** No anticoagular hasta que tenga un segundo factor de riesgo
- ✅ **C)** Anticoagular con un anticoagulante oral de acción directa
- **D)** Anticoagular con acenocumarol como primera opción

**Explicación:** La ESC 2024 usa la escala CHA2DS2-VA (sin el sexo). Edad 65–74 (1) + HTA (1) = 2: se recomienda anticoagulación oral, preferiblemente con ACOD frente a antivitamina K.

**Descarte de distractores:**
- **A):** El AAS no previene el ictus de forma eficaz en la FA y no sustituye a la anticoagulación.
- **B):** Con CHA2DS2-VA ≥ 2 (edad ≥ 65 y HTA = 2) la anticoagulación está indicada.
- **D):** Los ACOD se prefieren a los antagonistas de la vitamina K salvo prótesis mecánica o estenosis mitral moderada-grave.

## 3. mir_med_c003 — EPOC: escalada con eosinófilos

**Área:** med · **Asignatura:** neumologia · **Guía:** GOLD 2026 Report; GesEPOC 2025 · **Etiquetas:** —

> Mujer de 67 años con EPOC (FEV1 posbroncodilatador 45 %) en tratamiento con LAMA más LABA y buena técnica inhalatoria. En el último año ha tenido dos agudizaciones moderadas que precisaron corticoide oral. En la analítica, los eosinófilos en sangre son 350 células/µL.

### mir_med_c003_r1 (tratamiento)

**¿Cuál es el siguiente paso terapéutico más adecuado?**

- **A)** Retirar el LAMA y dejar LABA más corticoide inhalado
- **B)** Añadir azitromicina como primera opción
- **C)** Pautar corticoide oral de mantenimiento a dosis bajas
- ✅ **D)** Añadir un corticoide inhalado (triple terapia)

**Explicación:** En pacientes con agudizaciones a pesar de LAMA+LABA, GOLD 2026 recomienda escalar a LABA+LAMA+CI si los eosinófilos son ≥ 100/µL (beneficio mayor con ≥ 300/µL); GesEPOC 2025 la indica en el agudizador eosinofílico.

**Descarte de distractores:**
- **A):** Se pierde broncodilatación; con agudizaciones a pesar de doble broncodilatación se escala a triple terapia.
- **B):** Con eosinófilos ≥ 300/µL la primera opción es el corticoide inhalado; la azitromicina se reserva para eosinófilos < 100 o si persisten las agudizaciones.
- **C):** El corticoide sistémico de mantenimiento no está indicado en la EPOC por sus efectos adversos.

## 4. mir_med_c004 — Hemorragia por varices esofágicas

**Área:** med · **Asignatura:** digestivo · **Guía:** Baveno VII Consensus (2022) · **Etiquetas:** urgencias

> Varón de 61 años con cirrosis enólica conocida que acude a urgencias por hematemesis de sangre roja. PA 95/60 mmHg, FC 112 lpm. Se canalizan dos vías periféricas y se inicia reposición de volumen. La hemoglobina es de 7,4 g/dL.

### mir_med_c004_r1 (manejo)

**Además de la reposición prudente, ¿qué medida debe iniciarse antes de la endoscopia?**

- ✅ **A)** Fármaco vasoactivo (somatostatina o terlipresina) y profilaxis antibiótica con ceftriaxona
- **B)** Omeprazol IV en bolo y endoscopia en 48 horas
- **C)** Transfundir hasta alcanzar una hemoglobina de 12 g/dL
- **D)** Propranolol IV para reducir la presión portal

**Explicación:** Ante sospecha de hemorragia varicosa se inicia un fármaco vasoactivo lo antes posible, profilaxis antibiótica (ceftriaxona 1 g/24 h) y endoscopia con ligadura en ≤ 12 h; la transfusión es restrictiva (Baveno VII).

**Descarte de distractores:**
- **B):** El IBP no trata la hemorragia varicosa y la endoscopia debe hacerse en las primeras 12 horas.
- **C):** La transfusión es restrictiva (umbral 7 g/dL, objetivo 7–8): la sobretransfusión aumenta la presión portal y el resangrado.
- **D):** Los betabloqueantes no selectivos se usan en profilaxis, no en la hemorragia aguda con hipotensión.

## 5. mir_med_c005 — Hiperpotasemia grave

**Área:** med · **Asignatura:** nefrologia · **Guía:** UK Kidney Association: Treatment of Acute Hyperkalaemia in Adults (actualización 2026); ERC Guidelines 2025 (circunstancias especiales) · **Etiquetas:** urgencias

> Mujer de 74 años con enfermedad renal crónica estadio 4 en tratamiento con enalapril y espironolactona que acude por debilidad. La analítica muestra K 7,2 mmol/L. En el ECG se observan ondas T picudas y ensanchamiento del QRS.

### mir_med_c005_r1 (siguiente_paso)

**¿Cuál es la primera medida terapéutica?**

- **A)** Resinas o quelantes de potasio (patirómero, ciclosilicato de sodio y zirconio) por vía oral
- ✅ **B)** Gluconato cálcico intravenoso
- **C)** Furosemida intravenosa
- **D)** Bicarbonato sódico como único tratamiento

**Explicación:** Con cambios electrocardiográficos, lo primero es estabilizar la membrana miocárdica con calcio IV (gluconato cálcico al 10 %, 30 mL en 10 min, o cloruro cálcico al 10 %, 10 mL; repetible según ECG); después, redistribuir (insulina con glucosa, salbutamol) y eliminar potasio.

**Descarte de distractores:**
- **A):** Eliminan potasio en horas; no protegen el miocardio ante cambios en el ECG.
- **C):** La eliminación renal es lenta y poco fiable en ERC avanzada; no es la primera medida.
- **D):** El bicarbonato solo tiene papel con acidosis metabólica y no estabiliza la membrana.

## 6. mir_med_c006 — Cetoacidosis diabética con potasio bajo

**Área:** med · **Asignatura:** endocrinologia · **Guía:** Consenso ADA/EASD/JBDS/AACE/DTS: Hyperglycemic crises in adults with diabetes (2024) · **Etiquetas:** urgencias

> Mujer de 22 años con diabetes tipo 1 que acude por vómitos y dolor abdominal. Glucemia 480 mg/dL, pH 7,10, bicarbonato 9 mmol/L, cetonemia 5,2 mmol/L y potasio 3,0 mmol/L. Se ha iniciado suero salino fisiológico.

### mir_med_c006_r1 (manejo)

**¿Qué debe hacerse a continuación?**

- **A)** Iniciar insulina IV en perfusión de inmediato
- **B)** Administrar bicarbonato para corregir el pH
- ✅ **C)** Reponer potasio y no iniciar la insulina hasta que el potasio supere 3,5 mmol/L
- **D)** Cambiar a suero glucosado al 5 %

**Explicación:** En la CAD, con potasio < 3,5 mmol/L se repone potasio antes de iniciar la insulina (consenso 2024, que subió el umbral de 3,3 a 3,5).

**Descarte de distractores:**
- **A):** La insulina introduce potasio en la célula y puede causar hipopotasemia grave y arritmias.
- **B):** El bicarbonato solo se considera con pH < 7,0 y empeora la hipopotasemia.
- **D):** El suero glucosado se añade cuando la glucemia baja a ~250 mg/dL, no al inicio.

## 7. mir_med_c007 — Meningitis bacteriana en mayores de 50 años

**Área:** med · **Asignatura:** infecciosas · **Guía:** ESCMID Guideline: diagnosis and treatment of acute bacterial meningitis (2016) · **Etiquetas:** urgencias

> Varón de 68 años, diabético, traído a urgencias por fiebre de 39,5 °C, cefalea intensa, rigidez de nuca y somnolencia de 12 horas de evolución. No tiene focalidad neurológica ni papiledema. Se extraen hemocultivos.

### mir_med_c007_r1 (tratamiento)

**¿Cuál es el tratamiento empírico más adecuado?**

- **A)** Ceftriaxona en monoterapia
- **B)** Aciclovir en monoterapia
- **C)** Esperar al resultado de la punción lumbar para iniciar antibióticos
- ✅ **D)** Dexametasona más cefotaxima o ceftriaxona, vancomicina y ampicilina

**Explicación:** En adultos > 50 años o inmunodeprimidos se añade ampicilina para cubrir Listeria. La dexametasona se administra antes o con la primera dosis del antibiótico (ESCMID 2016).

**Descarte de distractores:**
- **A):** A los 68 años debe cubrirse Listeria (ampicilina) y neumococo resistente (vancomicina, según resistencias locales).
- **B):** Se añade si se sospecha encefalitis herpética, pero no cubre la meningitis bacteriana.
- **C):** El tratamiento no debe retrasarse; si la punción se demora, se inicia antes tras los hemocultivos.

## 8. mir_med_c008 — Púrpura trombótica trombocitopénica

**Área:** med · **Asignatura:** hematologia · **Guía:** ISTH Guidelines for the treatment of thrombotic thrombocytopenic purpura (2020) y focused update 2025 · **Etiquetas:** urgencias

> Mujer de 34 años con astenia, petequias y confusión fluctuante. Analítica: hemoglobina 8,1 g/dL con esquistocitos en el frotis, plaquetas 18 000/µL, LDH elevada, haptoglobina indetectable y creatinina 1,3 mg/dL. Coagulación normal.

### mir_med_c008_r1 (tratamiento)

**¿Cuál es el tratamiento de elección inmediato?**

- ✅ **A)** Recambio plasmático urgente con corticoides
- **B)** Transfusión de plaquetas
- **C)** Heparina de bajo peso molecular a dosis plenas
- **D)** Esperar al resultado de ADAMTS13 antes de tratar

**Explicación:** La PTT es una urgencia: se inicia recambio plasmático y corticoides ante la sospecha (anemia hemolítica microangiopática + trombopenia), sin esperar a ADAMTS13; la ISTH 2020 sugiere además caplacizumab en la PTT inmune.

**Descarte de distractores:**
- **B):** En la PTT la transfusión de plaquetas puede empeorar la trombosis; solo con sangrado grave.
- **C):** No es una trombosis por coagulación y la heparina no trata la PTT.
- **D):** Ante sospecha clínica se inicia el recambio plasmático sin esperar el resultado.

## 9. mir_med_c009 — Ictus isquémico: presión arterial y trombólisis

**Área:** med · **Asignatura:** neurologia · **Guía:** ESO Guidelines on intravenous thrombolysis for acute ischaemic stroke (2021); AHA/ASA 2026 · **Etiquetas:** urgencias

> Mujer de 70 años con hemiparesia derecha y afasia de inicio hace 2 horas (NIHSS 12). La TC craneal no muestra hemorragia. Su presión arterial es de 200/110 mmHg y la glucemia, 130 mg/dL.

### mir_med_c009_r1 (manejo)

**Antes de la trombólisis intravenosa, ¿qué debe hacerse con la presión arterial?**

- **A)** No tratarla: la hipertensión es protectora en el ictus
- ✅ **B)** Reducirla por debajo de 185/110 mmHg y mantenerla < 180/105 mmHg durante 24 h
- **C)** Bajarla a menos de 120/80 mmHg antes de trombolizar
- **D)** Descartar la trombólisis por la cifra tensional

**Explicación:** Para la trombólisis se requiere PA < 185/110 mmHg antes del bolo y < 180/105 mmHg en las 24 h siguientes (labetalol, urapidilo o nicardipino IV según disponibilidad).

**Descarte de distractores:**
- **A):** Sin trombólisis se toleran cifras altas, pero para trombolizar debe bajar a < 185/110.
- **C):** Un descenso brusco puede reducir la perfusión de la penumbra isquémica.
- **D):** La HTA controlable no contraindica la trombólisis; se trata y se tromboliza.

## 10. mir_med_c010 — Arteritis de células gigantes

**Área:** med · **Asignatura:** reumatologia · **Guía:** 2025 EULAR recommendations for the management of polymyalgia rheumatica and primary large vessel vasculitis · **Etiquetas:** urgencias

> Mujer de 76 años con cefalea temporal de 3 semanas, claudicación mandibular y un episodio de visión borrosa transitoria en el ojo derecho hace 24 horas. VSG 92 mm/h y PCR elevada. La arteria temporal está engrosada y dolorosa.

### mir_med_c010_r1 (siguiente_paso)

**¿Cuál es la actitud más adecuada?**

- **A)** Esperar el resultado de la biopsia para iniciar el tratamiento
- **B)** Pautar AINE y revisar en 2 semanas
- ✅ **C)** Iniciar glucocorticoides a dosis altas de inmediato y solicitar biopsia o ecografía temporal
- **D)** Iniciar metotrexato en monoterapia

**Explicación:** Ante sospecha de ACG se inician glucocorticoides sin demora (con síntomas visuales se considera metilprednisolona IV en pulsos) y se confirma con ecografía o biopsia (EULAR 2025).

**Descarte de distractores:**
- **A):** La clínica visual obliga a tratar ya; la biopsia sigue siendo útil hasta 1–2 semanas después de iniciar el corticoide.
- **B):** Los AINE no previenen la ceguera en la arteritis de células gigantes.
- **D):** El metotrexato es ahorrador de corticoides, no tratamiento inicial en monoterapia.

## 11. mir_med_c011 — Enfermedad de Graves

**Área:** med · **Asignatura:** endocrinologia · **Guía:** European Thyroid Association Guideline for the management of Graves' hyperthyroidism (2018) · **Etiquetas:** —

> Mujer de 31 años con nerviosismo, pérdida de 5 kg, temblor y palpitaciones. Presenta bocio difuso y exoftalmos leve. TSH < 0,01 mU/L, T4 libre elevada y anticuerpos antirreceptor de TSH positivos. No está embarazada ni desea gestación próxima.

### mir_med_c011_r1 (tratamiento)

**¿Cuál es el tratamiento inicial de elección en Europa?**

- **A)** Yodo radiactivo como primera opción
- **B)** Tiroidectomía total urgente
- **C)** Propiltiouracilo como fármaco de primera línea
- ✅ **D)** Tiamazol (metimazol) con betabloqueante para los síntomas

**Explicación:** La ETA 2018 recomienda como primera línea un curso de 12–18 meses de tiamazol; el betabloqueante controla los síntomas adrenérgicos.

**Descarte de distractores:**
- **A):** En Europa se prefieren los antitiroideos de inicio; el radioyodo puede empeorar la orbitopatía.
- **B):** La cirugía se reserva para bocio grande, nódulo sospechoso, orbitopatía activa grave o fracaso del tratamiento.
- **C):** El propiltiouracilo se reserva para el primer trimestre del embarazo y la tormenta tiroidea por su hepatotoxicidad.

## 12. mir_med_c012 — Insuficiencia cardiaca con FEVI reducida

**Área:** med · **Asignatura:** cardiologia · **Guía:** 2026 ESC Guidelines for the management of heart failure · **Etiquetas:** —

> Varón de 64 años con insuficiencia cardiaca y FEVI del 30 % en tratamiento con sacubitrilo-valsartán, bisoprolol y eplerenona a dosis optimizadas. Sigue en clase funcional II de la NYHA. FGe 55 mL/min/1,73 m², K 4,6 mmol/L, PA 115/70 mmHg.

### mir_med_c012_r1 (tratamiento)

**¿Qué fármaco debe añadirse para reducir la mortalidad y los ingresos?**

- ✅ **A)** Dapagliflozina o empagliflozina
- **B)** Digoxina
- **C)** Diltiazem
- **D)** Ivabradina como cuarto fármaco obligatorio

**Explicación:** Los cuatro fármacos de la terapia médica fundamental en la IC-FEr son IECA/ARA-II o ARNI, betabloqueante, antagonista mineralocorticoide e iSGLT2 (dapagliflozina o empagliflozina), que reducen mortalidad y hospitalizaciones (ESC 2026).

**Descarte de distractores:**
- **B):** La digoxina reduce ingresos en algunos pacientes, pero no la mortalidad, y no es un pilar del tratamiento.
- **C):** Los antagonistas del calcio no dihidropiridínicos están contraindicados con FEVI reducida.
- **D):** Solo se considera en ritmo sinusal con FC ≥ 70 lpm a pesar del betabloqueante; no es uno de los cuatro pilares.

[← Volver al índice](LEEME.md)
