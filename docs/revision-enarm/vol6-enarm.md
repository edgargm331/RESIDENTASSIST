# Volumen 6 — Decisiones clínicas en consulta y urgencias

**Módulo:** volseis · **Estado:** Borrador · **Archivo:** `apps/enarm/data/vol6-enarm.json` · **Casos:** 32 · **Reactivos:** 96 · **F/M/D:** 26/53/17 · **Inglés:** 24

[← Volver al índice](LEEME.md)

## 1. enarm_volseis_c001 — Edema unilateral tras cirugía de rodilla

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-425-18, enfermedad tromboembólica venosa (2018) y NICE NG158 (2023), 1.1.3–1.1.7 · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

[www.imss.gob.mx](https://www.imss.gob.mx/sites/all/statics/guiasclinicas/425GER.pdf) · [www.nice.org.uk](https://www.nice.org.uk/guidance/NG158/chapter/recommendations) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK556698/)

> Mujer de 58 años, diez días después de una artroplastia de rodilla, presenta dolor en el trayecto venoso profundo y edema con fóvea limitado a la pierna operada. La pantorrilla mide 4 cm más que la contralateral. Tiene 4 puntos en la escala de Wells para trombosis venosa profunda. Niega disnea o dolor torácico.

### enarm_volseis_c001_r1 (diagnostico · facil)

**¿Cómo se interpreta este puntaje en el modelo de dos niveles?**

- ✅ **A)** Trombosis venosa profunda probable
- **B)** Trombosis confirmada
- **C)** Trombosis poco probable
- **D)** Embolia pulmonar de alto riesgo

**Explicación:** Con 2 puntos o más, la probabilidad clínica justifica iniciar el estudio por imagen. La cirugía y la asimetría de las pantorrillas contribuyen al puntaje.

**Descarte de distractores:**
- **B):** La escala estima probabilidad y requiere corroboración objetiva.
- **C):** Esta categoría corresponde a 1 punto o menos.
- **D):** El puntaje usado evalúa trombosis de la extremidad.

### enarm_volseis_c001_r2 (estudio_inicial · media)

**Hay acceso inmediato al laboratorio y a imagen. ¿Qué estudio se solicita primero?**

- **A)** Dímero D como única prueba
- ✅ **B)** Ultrasonido venoso proximal con compresión
- **C)** Índice tobillo-brazo
- **D)** Venografía convencional con contraste

**Explicación:** Se busca un segmento venoso que no colapse al comprimirlo. En esta categoría de Wells se prioriza la ecografía si está disponible de inmediato.

**Descarte de distractores:**
- **A):** La cirugía reciente puede elevarlo y el resultado aislado es insuficiente en esta vía.
- **C):** Estima la perfusión arterial de la extremidad.
- **D):** Es invasiva y se reserva para situaciones seleccionadas.

### enarm_volseis_c001_r3 (estudio_inicial · dificil)

**El ultrasonido proximal es negativo, el dímero D es positivo y la paciente sigue estable. Según NICE NG158, ¿cómo continúa el estudio?**

- **A)** Cerrar el estudio tras la primera imagen
- **B)** Confirmar trombosis por el dímero D
- ✅ **C)** Repetir el ultrasonido proximal en 6 a 8 días
- **D)** Repetir solo el dímero D en un mes

**Explicación:** Una trombosis distal puede extenderse al segmento proximal. La repetición permite detectarla. Ante disnea o empeoramiento se requiere reevaluación inmediata.

**Descarte de distractores:**
- **A):** Un solo estudio proximal negativo deja riesgo residual en esta combinación.
- **B):** Un valor alto también ocurre después de la cirugía.
- **D):** La tendencia del marcador no demuestra la extensión del trombo.

## 2. enarm_volseis_c002 — Pleuritic pain in an older adult

**Troncal:** mi · **Idioma:** en · **GPC:** NICE NG158 (2023), suspected pulmonary embolism and age-adjusted D-dimer. ACEP pulmonary embolism pathway · **NOM:** — · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias

[www.nice.org.uk](https://www.nice.org.uk/guidance/NG158/chapter/recommendations) · [www.acep.org](https://www.acep.org/siteassets/uploads/uploaded-files/acep/advocacy/federal-issues/equal/pe-pathway-ema-final.pdf) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK556698/)

> A 74-year-old woman presents with pleuritic chest pain. Her heart rate is 86/min, oxygen saturation is 97% on room air, and blood pressure is normal. She has no leg swelling or hemoptysis. Her two-level Wells score for pulmonary embolism is 0. The hospital uses a high-sensitivity D-dimer assay with a standard cutoff of 500 ng/mL FEU.

### enarm_volseis_c002_r1 (estudio_inicial · media)

**Which test is appropriate next in the two-level Wells pathway?**

- **A)** CT pulmonary angiography
- **B)** Transthoracic echocardiography
- **C)** Arterial blood gas analysis
- ✅ **D)** Plasma D-dimer

**Explicación:** A score of 4 or less places her in the PE-unlikely group. A sensitive negative D-dimer can end the workup for embolism.

**Descarte de distractores:**
- **A):** Immediate angiography is usually reserved for likely PE or a positive screening test.
- **B):** Normal right ventricular findings cannot exclude PE in a stable patient.
- **C):** Normal gas exchange can occur with pulmonary embolism.

### enarm_volseis_c002_r2 (diagnostico · dificil)

**Which age-adjusted threshold applies to this assay?**

- **A)** 370 ng/mL FEU
- **B)** 500 ng/mL FEU
- ✅ **C)** 740 ng/mL FEU
- **D)** 1,000 ng/mL FEU

**Explicación:** For adults over 50 using this FEU assay, multiply age in years by 10. At age 74 the cutoff is 740 ng/mL FEU.

**Descarte de distractores:**
- **A):** The age-times-five rule applies to assays reporting D-dimer units, a different scale.
- **B):** This is the laboratory's fixed threshold before age adjustment.
- **D):** That threshold belongs to other probability-based strategies.

### enarm_volseis_c002_r3 (diagnostico · media)

**The result is 620 ng/mL FEU. How should it guide management using the age-adjusted pathway?**

- **A)** Obtain angiography because the value exceeds 500
- **B)** Start therapeutic anticoagulation for proven PE
- **C)** Repeat the assay until it falls below 500
- ✅ **D)** End the PE workup and assess other causes of pain

**Explicación:** With low clinical probability, a result below 740 ng/mL FEU rules out PE in this pathway. Her chest pain still warrants evaluation and return precautions.

**Descarte de distractores:**
- **A):** This applies the fixed cutoff despite the selected age-adjusted protocol.
- **B):** D-dimer alone cannot establish the diagnosis.
- **C):** Serial testing adds no diagnostic value after this negative result.

## 3. enarm_volseis_c003 — Pie caliente con piel íntegra y neuropatía

**Troncal:** mi · **Idioma:** es · **GPC:** NICE NG19, Diabetic foot problems (2019), artropatía de Charcot · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

[www.nice.org.uk](https://www.nice.org.uk/guidance/ng19/chapter/recommendations) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK553608/)

> Hombre de 59 años con diabetes de larga evolución y pérdida de sensibilidad al monofilamento. Desde hace cinco días nota que el zapato izquierdo ya no le queda. El mediopié está rojo, caliente y edematoso, pero apenas duele. Tiene pulsos palpables, piel íntegra, temperatura corporal normal y ninguna herida previa.

### enarm_volseis_c003_r1 (diagnostico · media)

**¿Qué diagnóstico debe sospecharse de forma prioritaria?**

- ✅ **A)** Neuroartropatía de Charcot activa
- **B)** Isquemia arterial aguda
- **C)** Osteomielitis por extensión de una úlcera
- **D)** Fascitis plantar mecánica

**Explicación:** La neuropatía permite lesiones óseas y articulares con escaso dolor. El calor y el edema unilateral pueden preceder a la deformidad o al colapso del arco.

**Descarte de distractores:**
- **B):** La extremidad está caliente y conserva los pulsos.
- **C):** Falta el antecedente de una solución de continuidad sobre el hueso.
- **D):** Suele dar dolor en el talón al iniciar la marcha, sin esta inflamación difusa.

### enarm_volseis_c003_r2 (tratamiento · media)

**Mientras se organiza la valoración especializada urgente, ¿qué indicación protege mejor el pie?**

- **A)** Mantener caminatas breves según el dolor
- **B)** Usar solo una plantilla blanda al caminar
- ✅ **C)** Inmovilizar y evitar el apoyo en el pie afectado
- **D)** Iniciar ejercicios de impacto progresivo

**Explicación:** La carga repetida sobre articulaciones inflamadas favorece el colapso. Se indica descarga inmediata y referencia al equipo de pie diabético en un día hábil.

**Descarte de distractores:**
- **A):** La pérdida de sensibilidad impide usar el dolor como límite seguro.
- **B):** Una plantilla aislada permite carga y movimiento durante la fase activa.
- **D):** El impacto puede agravar las microfracturas.

### enarm_volseis_c003_r3 (estudio_inicial · media)

**Las radiografías iniciales de pie y tobillo son normales. Persiste la sospecha. ¿Qué estudio sigue?**

- ✅ **A)** Resonancia magnética de pie y tobillo
- **B)** Densitometría de columna lumbar
- **C)** Doppler arterial de la extremidad
- **D)** Electromiografía de ambas piernas

**Explicación:** Puede detectar edema medular y lesiones subcondrales antes de que se vean cambios en la radiografía simple.

**Descarte de distractores:**
- **B):** Mide densidad mineral sistémica y no localiza la lesión aguda.
- **C):** Estudia perfusión, sin caracterizar las lesiones óseas tempranas.
- **D):** Documenta alteración nerviosa, pero no la extensión del daño articular.

## 4. enarm_volseis_c004 — Vesículas faciales y fotofobia

**Troncal:** mi · **Idioma:** es · **GPC:** Manual MSD profesional, Herpes zoster ophthalmicus (2026). College of Optometrists, urgencia de referencia ocular · **NOM:** — · **Enlace Assist:** /apps/oftalmo/ · **Etiquetas:** urgencias

[www.msdmanuals.com](https://www.msdmanuals.com/professional/eye-disorders/corneal-disorders/herpes-zoster-ophthalmicus) · [www.college-optometrists.org](https://www.college-optometrists.org/clinical-guidance/guidance/guidance-annexes/annex-4-urgency-of-referrals-table)

> Mujer de 67 años con dolor urente en la frente derecha desde ayer. Hoy aparecen vesículas agrupadas en el cuero cabelludo frontal, párpado superior y punta nasal del mismo lado, sin cruzar la línea media. Refiere ojo rojo, fotofobia y visión borrosa. No hay lesiones en el oído ni debilidad facial.

### enarm_volseis_c004_r1 (diagnostico · facil)

**¿Qué territorio nervioso corresponde a esta distribución del herpes zóster?**

- **A)** Rama maxilar del trigémino
- ✅ **B)** Rama oftálmica del trigémino
- **C)** Rama mandibular del trigémino
- **D)** Rama temporal del facial

**Explicación:** La primera división del trigémino, V1, recoge la sensibilidad de la frente y del párpado superior. La erupción unilateral sigue su dermatoma.

**Descarte de distractores:**
- **A):** V2 aporta sensibilidad a la mejilla y al labio superior.
- **C):** V3 cubre el mentón y la región mandibular.
- **D):** Su función principal en la frente es motora.

### enarm_volseis_c004_r2 (complicacion · dificil)

**¿Qué indica la lesión en la punta de la nariz?**

- **A)** Parálisis facial periférica inminente
- ✅ **B)** Afectación nasociliar con mayor riesgo ocular
- **C)** Infección bacteriana de la órbita ya confirmada
- **D)** Lesión aislada del nervio infraorbitario

**Explicación:** El signo de Hutchinson sugiere compromiso de una rama que también inerva el ojo. Su ausencia tampoco excluye queratitis o uveítis.

**Descarte de distractores:**
- **A):** La distribución cutánea señala V1 y la movilidad facial está conservada.
- **C):** La distribución vesicular aporta información sobre el dermatoma, no sobre infección bacteriana profunda.
- **D):** El territorio infraorbitario corresponde sobre todo a V2.

### enarm_volseis_c004_r3 (tratamiento · facil)

**¿Qué conducta está indicada hoy ante la disminución visual?**

- **A)** Indicar antibiótico tópico y citar en una semana
- ✅ **B)** Iniciar antiviral sistémico y solicitar valoración oftalmológica urgente
- **C)** Usar esteroide ocular como monoterapia
- **D)** Esperar la formación de costras para tratar

**Explicación:** El tratamiento antiviral temprano reduce complicaciones. La fotofobia y la visión borrosa requieren buscar afectación corneal o intraocular el mismo día.

**Descarte de distractores:**
- **A):** No trata la reactivación viral y retrasa la evaluación ocular.
- **C):** Los corticoides oculares requieren indicación oftalmológica y cobertura antiviral cuando corresponda.
- **D):** La espera pierde la oportunidad de iniciar el antiviral temprano.

## 5. enarm_volseis_c005 — Parestesias y alteración de la marcha en un adulto joven

**Troncal:** mi · **Idioma:** es · **GPC:** NICE NG239, déficit de vitamina B12 por uso de óxido nitroso (2024) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

[www.nice.org.uk](https://www.nice.org.uk/guidance/ng239/chapter/recommendations) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK603366/)

> Joven de 23 años con parestesias simétricas en pies y manos, inestabilidad al cerrar los ojos y menor sensibilidad vibratoria en ambos tobillos. Refiere inhalar óxido nitroso de forma recreativa varias veces por semana. La hemoglobina, el volumen corpuscular medio, la creatinina y la concentración sérica total de vitamina B12 están dentro del intervalo de referencia.

### enarm_volseis_c005_r1 (fisiopatologia · dificil)

**¿Qué mecanismo concilia la exposición y los síntomas con la B12 total normal?**

- **A)** Bloqueo de la absorción de hierro
- **B)** Destrucción de las células parietales gástricas
- ✅ **C)** Inactivación funcional de la cobalamina
- **D)** Pérdida urinaria de proteínas plasmáticas

**Explicación:** El óxido nitroso inactiva la vitamina B12. La medición de la cantidad total puede resultar normal aunque fallen reacciones que dependen de la vitamina.

**Descarte de distractores:**
- **A):** La ferropenia no explica esta pérdida de propiocepción tras la exposición.
- **B):** Es un mecanismo autoinmunitario de malabsorción sin relación directa con el gas.
- **D):** No hay indicios de síndrome nefrótico que expliquen el patrón neurológico.

### enarm_volseis_c005_r2 (estudio_inicial · media)

**¿Qué prueba inicial puede detectar esta alteración metabólica?**

- **A)** Recuento aislado de reticulocitos
- **B)** Anticuerpos contra factor intrínseco
- ✅ **C)** Ácido metilmalónico sérico
- **D)** Repetición aislada de B12 total

**Explicación:** La elevación del ácido metilmalónico apoya deficiencia funcional de B12. También puede medirse homocisteína plasmática. Conviene tomar muestras antes de reponer, sin retrasar la atención neurológica.

**Descarte de distractores:**
- **A):** Refleja producción eritroide y puede ser normal pese al daño neurológico.
- **B):** Exploran una causa autoinmunitaria y no cuantifican la función celular de B12.
- **D):** Puede seguir normal pese a la inactivación de la vitamina.

### enarm_volseis_c005_r3 (tratamiento · facil)

**Se confirma la deficiencia funcional. ¿Cuál es la intervención causal indicada junto con el seguimiento neurológico?**

- **A)** Dar ácido fólico como único suplemento
- **B)** Indicar hierro oral hasta que aumente el volumen corpuscular
- ✅ **C)** Suspender la exposición y reponer vitamina B12
- **D)** Esperar a que aparezca anemia para iniciar reposición

**Explicación:** Interrumpir el consumo evita la inactivación persistente. La vía de reposición se elige según la gravedad clínica y las circunstancias del paciente.

**Descarte de distractores:**
- **A):** El folato aislado no corrige el defecto neurológico por cobalamina.
- **B):** No hay datos de ferropenia ni de microcitosis.
- **D):** La neuropatía puede progresar en ausencia de anemia.

## 6. enarm_volseis_c006 — Hipotensión tras suspender glucocorticoides

**Troncal:** mi · **Idioma:** es · **GPC:** ESE y Endocrine Society, Glucocorticoid-Induced Adrenal Insufficiency (2024), R2.2 y R3.1–3.2 · **NOM:** — · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias

[www.endocrine.org](https://www.endocrine.org/clinical-practice-guidelines/glucocorticoid-induced-adrenal-insufficiency)

> Mujer de 48 años que tomó prednisona a dosis altas durante cuatro meses por una enfermedad inflamatoria. La suspendió de golpe hace tres días. Tras iniciar con vómitos y diarrea presenta debilidad intensa, presión de 78/46 mmHg, glucosa de 54 mg/dL, sodio de 127 mmol/L y potasio de 4.2 mmol/L. Se inicia reanimación y corrección de la hipoglucemia.

### enarm_volseis_c006_r1 (diagnostico · media)

**Además de las pérdidas digestivas, ¿qué complicación explica mejor el deterioro?**

- **A)** Síndrome de secreción inadecuada de ADH
- **B)** Cetoacidosis por glucocorticoides
- **C)** Hiperaldosteronismo primario
- ✅ **D)** Crisis suprarrenal por retirada de glucocorticoides

**Explicación:** La exposición prolongada disminuye la producción endógena de cortisol. La suspensión brusca y el estrés intercurrente pueden precipitar hipotensión e hipoglucemia aun con potasio normal.

**Descarte de distractores:**
- **A):** La hiponatremia aislada por este mecanismo suele cursar con euvolemia clínica.
- **B):** La hipoglucemia y la retirada del fármaco no apoyan esta explicación.
- **C):** El exceso de aldosterona se manifiesta típicamente con hipertensión.

### enarm_volseis_c006_r2 (tratamiento · media)

**¿Qué tratamiento específico debe iniciarse sin esperar la confirmación hormonal?**

- ✅ **A)** Hidrocortisona parenteral y cristaloide isotónico
- **B)** Prednisona oral y observación de la tolerancia
- **C)** Fludrocortisona como único reemplazo
- **D)** Restricción hídrica y medición seriada de sodio

**Explicación:** Ante sospecha de crisis se administra glucocorticoide parenteral y se restaura el volumen circulante mientras se investiga y trata el desencadenante.

**Descarte de distractores:**
- **B):** Los vómitos y el choque vuelven insegura la absorción oral.
- **C):** El mineralocorticoide aislado no cubre la necesidad aguda de cortisol.
- **D):** Restringir líquidos agravaría la hipoperfusión.

### enarm_volseis_c006_r3 (prevencion · dificil)

**Una vez estable, ¿qué plan reduce el riesgo de recurrencia mientras se desconoce si el eje se recuperó?**

- **A)** Suspensión inmediata en cuanto se normalice el sodio
- **B)** Tomar solo mineralocorticoide durante los episodios febriles
- **C)** Mantener indefinidamente la dosis antiinflamatoria inicial
- ✅ **D)** Retiro supervisado y plan de cobertura para enfermedades intercurrentes

**Explicación:** El descenso se individualiza al controlar la enfermedad de base. Hasta demostrar recuperación debe conocer las medidas de estrés y buscar atención si vomita y no retiene el medicamento.

**Descarte de distractores:**
- **A):** La corrección del sodio no demuestra recuperación del eje.
- **B):** La necesidad principal durante el estrés es el aporte de glucocorticoide.
- **C):** La dosis original puede exceder por mucho las necesidades fisiológicas y prolongar la supresión.

## 7. enarm_volseis_c007 — Chronic diarrhea and iron deficiency

**Troncal:** mi · **Idioma:** en · **GPC:** NICE NG20, Coeliac disease (2015), sections 1.1–1.3 · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

[www.nice.org.uk](https://www.nice.org.uk/guidance/ng20/chapter/Recommendations) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK618156/)

> A 32-year-old woman has bloating, loose stools, weight loss and iron deficiency despite oral iron. Her sister has celiac disease. She eats wheat bread daily. A previous laboratory report lists a negative IgA anti-tissue transglutaminase test, but her total serum IgA is undetectable.

### enarm_volseis_c007_r1 (diagnostico · media)

**Why does the previous result fail to exclude celiac disease?**

- **A)** Eating wheat suppresses the antibody response
- **B)** Iron therapy eliminates gluten antibodies
- **C)** An affected sibling reduces pretest probability
- ✅ **D)** She may not produce measurable IgA antibodies

**Explicación:** Profound IgA deficiency can yield a negative IgA-based assay despite intestinal disease. Her symptoms and family history warrant further testing.

**Descarte de distractores:**
- **A):** Gluten exposure helps maintain the response needed for testing.
- **B):** Replacing iron does not treat the immune reaction to gluten.
- **C):** First-degree relatives have a higher likelihood of celiac disease.

### enarm_volseis_c007_r2 (estudio_inicial · media)

**Which serologic test is most appropriate in this setting?**

- **A)** IgA anti-endomysial antibodies
- ✅ **B)** IgG antibodies to deamidated gliadin peptides
- **C)** IgE antibodies to wheat
- **D)** Repeat IgA anti-tissue transglutaminase alone

**Explicación:** An IgG-based assay bypasses the IgA deficiency. IgG anti-tissue transglutaminase is another option in this setting.

**Descarte de distractores:**
- **A):** This assay also depends on the missing immunoglobulin class.
- **C):** This assesses immediate allergy rather than gluten-sensitive enteropathy.
- **D):** Repeating the same assay leaves the IgA deficiency unresolved.

### enarm_volseis_c007_r3 (tratamiento · media)

**The IgG test is positive. Under NICE NG20, what should she do next?**

- **A)** Stop gluten and cancel specialist evaluation
- ✅ **B)** Continue gluten pending assessment for biopsy
- **C)** Replace wheat with barley as definitive therapy
- **D)** Request a colonoscopy as the confirmatory test

**Explicación:** Removing gluten prematurely can reduce diagnostic yield. In adults with positive serology, the guideline recommends gastroenterology assessment for endoscopic biopsy.

**Descarte de distractores:**
- **A):** Symptomatic improvement on a diet alone does not confirm the diagnosis.
- **C):** Barley also contains gluten.
- **D):** Diagnostic samples for this disease come from the small bowel.

## 8. enarm_volseis_c008 — Estudio de un contacto domiciliario de tuberculosis

**Troncal:** mi · **Idioma:** es · **GPC:** CDC, BCG y pruebas de tuberculosis (2024) e infección tuberculosa inactiva (2025) · **NOM:** — · **Enlace Assist:** /apps/mg/ · **Etiquetas:** salud_publica

[www.cdc.gov](https://www.cdc.gov/tb/hcp/vaccines/index.html) · [www.cdc.gov](https://www.cdc.gov/tb/about/inactive-tuberculosis.html)

> Hombre de 35 años, vacunado con BCG al nacer, convivió con un familiar con tuberculosis pulmonar confirmada. La última exposición fue hace tres meses. No tiene tos, fiebre, sudoración nocturna ni pérdida de peso. Acude a la unidad de salud para completar el estudio de contactos. El centro dispone tanto de pruebas cutáneas como de pruebas en sangre.

### enarm_volseis_c008_r1 (estudio_inicial · facil)

**¿Qué prueba de infección es preferible para evitar interferencia por la BCG?**

- ✅ **A)** Ensayo de liberación de interferón gamma (IGRA)
- **B)** Prueba cutánea con tuberculina
- **C)** Baciloscopia de saliva
- **D)** Serología de anticuerpos contra micobacterias

**Explicación:** Los antígenos usados en el IGRA permiten evaluar infección sin que la vacunación previa con BCG cause positividad.

**Descarte de distractores:**
- **B):** Es útil en otros contextos, pero la BCG puede contribuir a una reacción positiva.
- **C):** Busca bacilos en una muestra inadecuada y no identifica infección latente.
- **D):** No es la prueba recomendada para estudiar infección tuberculosa.

### enarm_volseis_c008_r2 (diagnostico · media)

**El IGRA resulta positivo. ¿Qué conclusión permite ese dato por sí solo?**

- **A)** Hay tuberculosis pulmonar contagiosa confirmada
- **B)** La BCG explica el resultado positivo
- **C)** La infección es necesariamente latente
- ✅ **D)** Infección de actividad aún no determinada

**Explicación:** El ensayo detecta respuesta inmunitaria frente a antígenos de tuberculosis. Se requiere evaluación clínica, radiografía de tórax y estudios adicionales si están indicados.

**Descarte de distractores:**
- **A):** El IGRA no mide eliminación respiratoria de bacilos.
- **B):** La vacunación no induce esta respuesta específica del IGRA.
- **C):** Incluso sin síntomas debe completarse la evaluación para excluir enfermedad activa.

### enarm_volseis_c008_r3 (salud_publica · media)

**La radiografía es normal y la evaluación médica descarta tuberculosis activa. ¿Qué orientación corresponde?**

- ✅ **A)** Explicar que no contagia y valorar tratamiento preventivo
- **B)** Mantener aislamiento respiratorio hasta negativizar el IGRA
- **C)** Revacunar con BCG para eliminar la infección
- **D)** Repetir el IGRA cada semana como control de curación

**Explicación:** La infección latente puede progresar a enfermedad. Tras excluir actividad se valoran profilaxis, susceptibilidad del caso índice, interacciones y seguimiento en el programa de tuberculosis.

**Descarte de distractores:**
- **B):** La infección latente no se transmite y el IGRA puede permanecer positivo.
- **C):** La vacuna no erradica una infección ya establecida.
- **D):** La respuesta inmunitaria no es un marcador de curación.

## 9. enarm_volseis_c009 — Disfagia súbita junto a un control remoto

**Troncal:** pedi · **Idioma:** es · **GPC:** Royal Children’s Hospital, Foreign body ingestion (2024). National Capital Poison Center, guía de pilas de botón · **NOM:** — · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias

[www.rch.org.au](https://www.rch.org.au/clinicalguide/guideline_index/Foreign_body_ingestion/) · [www.poison.org](https://www.poison.org/battery/guideline)

> Lactante de 10 meses con babeo y rechazo a la alimentación desde hace 40 minutos. Su cuidadora lo encontró jugando con un control remoto abierto al que le falta la pila. Respira sin estridor. La radiografía frontal muestra un disco con doble contorno en el esófago superior. En la lateral se observa un escalón en el borde.

### enarm_volseis_c009_r1 (diagnostico · facil)

**¿Qué objeto sugieren los dos signos radiográficos?**

- **A)** Moneda única
- **B)** Fragmento de plástico
- ✅ **C)** Pila de botón
- **D)** Espina de pescado

**Explicación:** El halo en la proyección frontal y el desnivel lateral orientan a una pila de botón. El antecedente del control remoto refuerza la sospecha.

**Descarte de distractores:**
- **A):** Una moneda suele mostrar borde uniforme y grosor regular.
- **B):** El plástico habitual no produce un disco metálico de doble borde.
- **D):** Una espina tendría una morfología lineal o puntiaguda.

### enarm_volseis_c009_r2 (tratamiento · facil)

**¿Qué acción tiene prioridad tras evaluar la vía aérea?**

- **A)** Repetir la placa en seis horas para ver si avanza
- **B)** Esperar a que complete el ayuno preoperatorio habitual
- **C)** Vigilar en casa la expulsión en heces
- ✅ **D)** Activar extracción endoscópica de emergencia

**Explicación:** Una pila esofágica puede producir una quemadura profunda en pocas horas. Debe extraerse de inmediato, con meta de hacerlo dentro de las primeras dos horas de la ingesta.

**Descarte de distractores:**
- **A):** La lesión puede establecerse antes de la radiografía de control.
- **B):** El riesgo de lesión esofágica obliga a proceder como emergencia.
- **C):** La pila sigue impactada en el esófago.

### enarm_volseis_c009_r3 (prevencion · media)

**La familia pregunta si puede darle miel mientras se prepara la extracción. ¿Qué dato de este paciente lo impide por sí mismo?**

- ✅ **A)** Edad de 10 meses
- **B)** Han transcurrido menos de dos horas
- **C)** El objeto se encuentra en el esófago
- **D)** Respira sin estridor

**Explicación:** La miel se evita antes del año por riesgo de botulismo infantil. En niños mayores elegibles, ninguna medida de mitigación debe retrasar la extracción.

**Descarte de distractores:**
- **B):** Un intervalo corto desde la ingesta no excluye por sí mismo su uso en niños elegibles.
- **C):** La mitigación transitoria se plantea precisamente ante posible contacto esofágico.
- **D):** La ausencia de estridor no constituye una contraindicación para la miel.

## 10. enarm_volseis_c010 — Ingesta de piezas de un juego de construcción

**Troncal:** pedi · **Idioma:** es · **GPC:** Royal Children’s Hospital, Foreign body ingestion (2024). ESPGHAN, Pediatric Magnet Ingestion (2023) · **NOM:** — · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

[www.rch.org.au](https://www.rch.org.au/clinicalguide/guideline_index/Foreign_body_ingestion/) · [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/36947000/)

> Niña de 5 años que refiere haber tragado una esfera imantada antes de comer y otra al terminar. Faltan dos piezas del juego. No tiene dolor ni vómito y el abdomen está blando. En la radiografía frontal se ve una sola imagen metálica redondeada por debajo del diafragma.

### enarm_volseis_c010_r1 (diagnostico · media)

**¿Cómo debe interpretarse la diferencia entre la historia y la imagen?**

- ✅ **A)** Dos imanes superpuestos pueden aparentar uno solo
- **B)** La imagen frontal demuestra que ingirió una sola pieza
- **C)** La ausencia de dolor descarta más de un imán
- **D)** El segundo imán necesariamente fue expulsado

**Explicación:** Una única opacidad en una proyección no establece el número de piezas. Se conserva la sospecha de ingesta múltiple y se revisan proyecciones adicionales.

**Descarte de distractores:**
- **B):** La superposición puede ocultar el segundo objeto.
- **C):** Puede existir un intervalo asintomático antes de que aparezca lesión.
- **D):** El corto intervalo y la placa no permiten asegurar su eliminación.

### enarm_volseis_c010_r2 (fisiopatologia · media)

**¿Cuál es el mecanismo de la complicación intestinal más característica?**

- **A)** Liberación de álcali por una corriente eléctrica
- **B)** Toxicidad sistémica aguda por hierro disuelto
- **C)** Expansión por absorción de líquido intestinal
- ✅ **D)** Compresión de paredes de asas distintas entre los imanes

**Explicación:** La atracción a través de asas adyacentes puede cortar la perfusión local y originar necrosis, fístula o perforación.

**Descarte de distractores:**
- **A):** Es el mecanismo característico de una pila de botón en contacto con mucosa húmeda.
- **B):** El peligro inmediato de varios imanes es la fuerza que ejercen sobre la pared.
- **C):** Es propia de las esferas de polímero superabsorbente.

### enarm_volseis_c010_r3 (tratamiento · media)

**La proyección lateral confirma dos piezas. ¿Cuál es la conducta apropiada aunque esté asintomática?**

- **A)** Egresar con dieta alta en fibra y revisión semanal
- **B)** Pedir resonancia magnética para contar las piezas
- ✅ **C)** Pedir valoración especializada urgente
- **D)** Reservar la interconsulta para cuando aparezca peritonismo

**Explicación:** El número, la localización, el tiempo y la progresión en imágenes guían la extracción o vigilancia especializada. Varios imanes requieren evaluación urgente.

**Descarte de distractores:**
- **A):** Se perdería la oportunidad de detectar daño temprano por compresión.
- **B):** La presencia de imanes hace inseguro este estudio.
- **D):** Los signos peritoneales pueden indicar una perforación ya establecida.

## 11. enarm_volseis_c011 — Manchado fecal durante el entrenamiento para ir al baño

**Troncal:** pedi · **Idioma:** es · **GPC:** NICE CG99, estreñimiento en menores de 18 años (2017), tablas 1–3 y apartado 1.4 · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** —

[www.nice.org.uk](https://www.nice.org.uk/guidance/cg99/chapter/Recommendations) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK554924/)

> Niño de 4 años que desde una evacuación dolorosa retiene las heces, cruza las piernas y evacua bolos grandes y duros cada seis días. Ahora mancha la ropa interior con pequeñas cantidades de heces líquidas malolientes. Se palpa una masa fecal en fosa iliaca izquierda. Crece bien, expulsó meconio el primer día y no tiene fiebre ni vómito.

### enarm_volseis_c011_r1 (diagnostico · facil)

**¿Qué explica mejor las manchas líquidas?**

- **A)** Gastroenteritis viral aguda
- **B)** Diarrea secretora persistente
- ✅ **C)** Escape por rebosamiento alrededor de una impactación fecal
- **D)** Incontinencia fecal funcional no retentiva

**Explicación:** La retención prolongada permite que material blando se filtre alrededor de la masa endurecida. La frecuencia de las manchas puede confundirse con diarrea.

**Descarte de distractores:**
- **A):** La retención previa, las heces voluminosas y la masa fecal explican mejor la evolución.
- **B):** Esperaríamos mayor volumen de pérdidas y escasa relación con la retención voluntaria.
- **D):** La masa palpable demuestra que existe retención.

### enarm_volseis_c011_r2 (tratamiento · media)

**Sin signos de alarma, ¿qué estrategia farmacológica corresponde primero según NICE?**

- ✅ **A)** Desimpactar con polietilenglicol oral con electrolitos
- **B)** Iniciar un antidiarreico para evitar los escapes
- **C)** Usar un enema de fosfato como primera medida en casa
- **D)** Indicar únicamente fibra hasta que la masa desaparezca

**Explicación:** El macrogol con electrolitos en pauta ascendente es la primera opción de desimpactación. Al resolverse, se inicia mantenimiento y se refuerza una rutina de evacuación.

**Descarte de distractores:**
- **B):** Puede agravar la retención que causa el manchado.
- **C):** Se reserva para situaciones seleccionadas bajo supervisión especializada.
- **D):** Las medidas dietéticas aisladas son insuficientes ante una impactación establecida.

### enarm_volseis_c011_r3 (diagnostico · media)

**¿Qué antecedente cambiaría el abordaje y obligaría a investigar una causa orgánica?**

- **A)** Inicio durante el retiro del pañal
- ✅ **B)** Expulsión de meconio hasta las 72 horas en un recién nacido de término
- **C)** Posturas de retención durante el día
- **D)** Dolor que mejora después de evacuar

**Explicación:** Un retraso mayor de 48 horas en un neonato de término orienta a una alteración como la enfermedad de Hirschsprung y requiere evaluación dirigida.

**Descarte de distractores:**
- **A):** Es un desencadenante habitual del estreñimiento funcional.
- **C):** Cruzar las piernas y ponerse rígido son conductas retentivas comunes.
- **D):** Es compatible con distensión por acumulación de heces.

## 12. enarm_volseis_c012 — Bedwetting before a school trip

**Troncal:** pedi · **Idioma:** en · **GPC:** NICE CG111, Bedwetting in under 19s (2010), sections 1.8 and 1.10 · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** —

[www.nice.org.uk](https://www.nice.org.uk/guidance/cg111/chapter/Recommendations) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK610616/)

> An 8-year-old boy wets the bed five nights a week and has never been dry for six consecutive months. He has no daytime urgency, excessive thirst, constipation or dysuria. Regular daytime fluids, scheduled voiding and rewards for completing his bedtime routine have not helped. His family can help him wake at night and wants a lasting response.

### enarm_volseis_c012_r1 (tratamiento · facil)

**Which treatment best matches the family's long-term goal?**

- ✅ **A)** A bedwetting alarm
- **B)** Routine nightly antibiotics
- **C)** Oxybutynin alone
- **D)** Parent-initiated waking at fixed times indefinitely

**Explicación:** Frequent wetting and family support favor an alarm after basic measures fail. The child learns to respond to the alarm and finish voiding in the toilet.

**Descarte de distractores:**
- **B):** He has no symptoms suggesting a urinary tract infection.
- **C):** Anticholinergic monotherapy is unsuitable for isolated nighttime wetting without daytime symptoms.
- **D):** Scheduled lifting may keep a bed dry temporarily but does not promote sustained dryness.

### enarm_volseis_c012_r2 (tratamiento · media)

**He is leaving for camp in five days and asks for short-term control. Which medication fits this goal?**

- **A)** Oral furosemide at bedtime
- **B)** Oral imipramine as first-line treatment
- ✅ **C)** Oral desmopressin
- **D)** Oral amoxicillin before the trip

**Explicación:** Desmopressin can reduce nighttime urine production quickly in children over seven who need a rapid or short-term response and can follow fluid precautions.

**Descarte de distractores:**
- **A):** This increases urine production during the night.
- **B):** Tricyclics are reserved for selected refractory cases under specialist care.
- **D):** Antibiotics do not address isolated bedwetting.

### enarm_volseis_c012_r3 (prevencion · dificil)

**Which fluid restriction interval should the family follow when he uses desmopressin?**

- ✅ **A)** From 1 hour before until 8 hours after the dose
- **B)** Only for the first hour after the dose
- **C)** From breakfast until the evening meal
- **D)** Only for 30 minutes before the dose

**Explicación:** Restricting fluids during the antidiuretic effect reduces water retention and dilutional hyponatremia. Maintain normal daytime hydration.

**Descarte de distractores:**
- **B):** The antidiuretic effect lasts longer than an hour.
- **C):** Daytime restriction misses the relevant window and risks dehydration.
- **D):** This leaves the entire period of drug action unprotected.

## 13. enarm_volseis_c013 — Ictericia persistente y cambio de color de las heces

**Troncal:** pedi · **Idioma:** es · **GPC:** AAP, detección de atresia biliar entre las 2 y 4 semanas (2025). NICE CG98, ictericia neonatal (2023), 1.7 · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias

[publications.aap.org](https://publications.aap.org/pediatrics/article/doi/10.1542/peds.2024-070077/201020/Guidance-for-the-Primary-Care-Provider-in) · [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/39961332/) · [www.nice.org.uk](https://www.nice.org.uk/guidance/CG98/chapter/recommendations) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK553311/)

> Recién nacida de término de 23 días, alimentada al seno y con ganancia de peso adecuada. Las escleras siguen amarillas. Su madre muestra fotografías de evacuaciones cada vez más pálidas, casi blancas, y comenta que la orina deja una mancha oscura en el pañal. La niña está afebril y succiona bien.

### enarm_volseis_c013_r1 (estudio_inicial · facil)

**¿Qué medición permite distinguir una causa colestásica de una hiperbilirrubinemia indirecta?**

- **A)** Bilirrubina transcutánea exclusivamente
- ✅ **B)** Bilirrubina sérica total y directa
- **C)** Prueba de antiglobulina directa aislada
- **D)** Hemoglobina y recuento de reticulocitos

**Explicación:** La ictericia prolongada con heces claras exige fraccionar la bilirrubina. La fracción directa permite identificar colestasis aunque la lactante se vea sana.

**Descarte de distractores:**
- **A):** Estima bilirrubina total sin diferenciar sus fracciones.
- **C):** Evalúa hemólisis inmunitaria, sin establecer si hay colestasis.
- **D):** Sirven para investigar hemólisis, pero no miden la bilirrubina conjugada.

### enarm_volseis_c013_r2 (diagnostico · media)

**La bilirrubina total es 7.2 mg/dL y la directa 3.4 mg/dL. ¿Qué causa se debe descartar con urgencia?**

- **A)** Ictericia por leche materna
- ✅ **B)** Atresia de vías biliares
- **C)** Incompatibilidad ABO aislada
- **D)** Ictericia fisiológica del recién nacido

**Explicación:** La elevación de bilirrubina directa y la pérdida de pigmento fecal sugieren obstrucción del flujo biliar. La atresia es una causa dependiente del tiempo.

**Descarte de distractores:**
- **A):** En este cuadro predomina la fracción indirecta y se mantiene el pigmento fecal.
- **C):** La hemólisis eleva sobre todo la bilirrubina no conjugada.
- **D):** La magnitud de la fracción directa y la acolia son patológicas.

### enarm_volseis_c013_r3 (tratamiento · media)

**¿Cómo se procede ante estos resultados en el primer nivel de atención?**

- **A)** Repetir las fracciones al cumplir dos meses
- ✅ **B)** Referencia urgente a gastroenterología pediátrica
- **C)** Suspender la lactancia como prueba diagnóstica
- **D)** Iniciar fototerapia domiciliaria como único manejo

**Explicación:** A las 2 a 4 semanas, una bilirrubina directa de al menos 1 mg/dL amerita consulta urgente según la AAP. Demorar la evaluación puede reducir la oportunidad de tratamiento quirúrgico temprano.

**Descarte de distractores:**
- **A):** La demora puede perjudicar el resultado de una intervención temprana.
- **C):** El patrón colestásico requiere investigación aunque reciba leche materna.
- **D):** La fototerapia no restablece el flujo biliar.

## 14. enarm_volseis_c014 — Fiebre, odinofagia y exantema áspero

**Troncal:** pedi · **Idioma:** es · **GPC:** CDC, guía clínica de escarlatina (2026) y faringitis por estreptococo del grupo A (2025) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** salud_publica

[www.cdc.gov](https://www.cdc.gov/group-a-strep/hcp/clinical-guidance/scarlet-fever.html) · [www.cdc.gov](https://www.cdc.gov/group-a-strep/hcp/clinical-guidance/strep-throat.html)

> Escolar de 7 años con fiebre, dolor al deglutir y adenopatías cervicales anteriores dolorosas. Al segundo día aparece un exantema rojo que palidece al presionarlo, áspero al tacto, más intenso en pliegues y con palidez alrededor de la boca. Tiene lengua aframbuesada, sin tos ni conjuntivitis. No refiere alergias.

### enarm_volseis_c014_r1 (diagnostico · facil)

**¿Qué enfermedad explica mejor la combinación de faringitis y exantema?**

- **A)** Sarampión
- ✅ **B)** Escarlatina
- **C)** Eritema infeccioso
- **D)** Exantema súbito

**Explicación:** La faringitis por estreptococo del grupo A puede acompañarse de un exantema por exotoxinas. La textura de lija y el refuerzo en pliegues son característicos.

**Descarte de distractores:**
- **A):** Suele acompañarse de tos, coriza y conjuntivitis antes del exantema.
- **C):** Son más típicos el eritema intenso de las mejillas y el exantema reticulado.
- **D):** Predomina en lactantes y la erupción suele aparecer al ceder la fiebre.

### enarm_volseis_c014_r2 (estudio_inicial · media)

**La prueba rápida de antígeno estreptocócico es negativa. ¿Qué sigue en este escolar sintomático?**

- ✅ **A)** Obtener cultivo faríngeo de respaldo
- **B)** Excluir la infección por el resultado rápido
- **C)** Medir antiestreptolisinas para decidir hoy
- **D)** Solicitar coprocultivo para demostrar producción de toxina

**Explicación:** La sensibilidad de la prueba rápida es variable. En niños sintomáticos mayores de tres años se confirma un resultado negativo con cultivo y se asegura el contacto con la familia.

**Descarte de distractores:**
- **B):** Un resultado negativo puede ser falso en un escolar con clínica compatible.
- **C):** Los anticuerpos aumentan con retraso y reflejan exposición previa.
- **D):** El foco clínico que debe muestrearse es la faringe.

### enarm_volseis_c014_r3 (tratamiento · facil)

**El cultivo confirma Streptococcus pyogenes. ¿Qué antibiótico oral es de primera elección?**

- **A)** Azitromicina
- **B)** Ciprofloxacino
- ✅ **C)** Amoxicilina
- **D)** Trimetoprim con sulfametoxazol

**Explicación:** La penicilina o la amoxicilina son de elección en ausencia de alergia. El tratamiento adecuado de la faringitis estreptocócica disminuye el riesgo de fiebre reumática.

**Descarte de distractores:**
- **A):** Es una alternativa en determinados casos de alergia y puede haber resistencia.
- **B):** No es un esquema recomendado para faringitis estreptocócica.
- **D):** No consigue erradicación faríngea fiable del estreptococo del grupo A.

## 15. enarm_volseis_c015 — Sudden refusal to use an arm

**Troncal:** pedi · **Idioma:** en · **GPC:** Royal Children’s Hospital, Pulled elbow (2023) · **NOM:** — · **Enlace Assist:** /apps/tyo/ · **Etiquetas:** urgencias

[www.rch.org.au](https://www.rch.org.au/clinicalguide/guideline_index/Pulled_Elbow/)

> A 2-year-old girl stops using her right arm after her father catches her by the hand as she steps off a curb. She did not hit the ground. She holds her elbow extended and forearm pronated. Supination makes her cry. There is no swelling, bruising, deformity or focal bony tenderness. The hand is warm and well perfused.

### enarm_volseis_c015_r1 (diagnostico · facil)

**Which injury is most likely?**

- **A)** Supracondylar humeral fracture
- **B)** Clavicle fracture
- **C)** Posterior elbow dislocation
- ✅ **D)** Radial head subluxation

**Explicación:** Sudden traction on a young child's hand followed by refusal to supinate is typical of a pulled elbow. The lack of focal tenderness supports the clinical diagnosis.

**Descarte de distractores:**
- **A):** A fall onto the hand, swelling and distal humeral tenderness would be more typical.
- **B):** Pain would be more prominent over the clavicle or with shoulder motion.
- **C):** A traumatic dislocation usually causes marked swelling and deformity.

### enarm_volseis_c015_r2 (tratamiento · media)

**What is the next step after examining the entire limb in this typical presentation?**

- **A)** Obtain routine elbow MRI before treatment
- **B)** Apply a long arm cast for three weeks
- **C)** Refer directly for open reduction
- ✅ **D)** Attempt a gentle reduction by hyperpronation

**Explicación:** A trained clinician can reduce a classic pulled elbow without routine radiographs. Spontaneous use of the arm usually returns within minutes.

**Descarte de distractores:**
- **A):** MRI is unnecessary for this typical traction injury.
- **B):** Immobilization alone leaves the subluxation unreduced.
- **C):** Surgery is rarely needed for this clinical presentation.

### enarm_volseis_c015_r3 (estudio_inicial · media)

**She still refuses to move the arm after two appropriate attempts and reassessment. What should be considered next?**

- **A)** Repeated forceful manipulation
- **B)** Routine nerve conduction studies
- **C)** Discharge without further examination
- ✅ **D)** Plain radiographs of the elbow

**Explicación:** Failure to regain function after reduction attempts warrants reconsidering the diagnosis and looking for a bony injury.

**Descarte de distractores:**
- **A):** This may aggravate an unrecognized fracture.
- **B):** They do not address the main alternative diagnosis after an acute injury.
- **C):** Persistent nonuse leaves the diagnosis and safety of discharge unresolved.

## 16. enarm_volseis_c016 — Tos súbita y sibilancia localizada durante la comida

**Troncal:** pedi · **Idioma:** es · **GPC:** Royal Children’s Hospital, Foreign body inhalation (2026) · **NOM:** — · **Enlace Assist:** /apps/orl/ · **Etiquetas:** urgencias

[www.rch.org.au](https://www.rch.org.au/clinicalguide/guideline_index/Foreign_bodies_inhaled.aspx)

> Niño de 2 años previamente sano que empezó a toser bruscamente mientras comía cacahuates. Horas después sigue con tos y una sibilancia fija en el hemitórax derecho, donde se escucha menor entrada de aire. Está alerta, sin estridor ni dificultad respiratoria grave, con saturación de 97%. La radiografía inicial se informa normal.

### enarm_volseis_c016_r1 (diagnostico · media)

**¿Qué diagnóstico sigue siendo prioritario pese a la placa normal?**

- **A)** Bronquiolitis viral
- **B)** Laringotraqueítis viral
- **C)** Primer episodio de asma como causa más probable
- ✅ **D)** Aspiración de un cuerpo extraño bronquial

**Explicación:** El atragantamiento seguido de signos focales persistentes orienta a aspiración. Los alimentos suelen ser radiolúcidos y una radiografía normal no excluye el diagnóstico.

**Descarte de distractores:**
- **A):** Suele haber pródromo respiratorio y hallazgos bilaterales.
- **B):** Predominan tos perruna, disfonía y estridor inspiratorio.
- **C):** La obstrucción unilateral fija tras el atragantamiento orienta primero a una causa mecánica.

### enarm_volseis_c016_r2 (fisiopatologia · dificil)

**Una imagen en espiración muestra hiperinsuflación derecha. ¿Qué fenómeno la explica?**

- **A)** Oclusión completa con reabsorción del gas distal
- **B)** Acumulación de líquido en la pleura
- ✅ **C)** Entrada de aire en inspiración con salida limitada en espiración
- **D)** Llenado de los alvéolos por exudado

**Explicación:** La obstrucción parcial actúa como válvula y atrapa aire distalmente. El pulmón afectado conserva volumen durante la espiración.

**Descarte de distractores:**
- **A):** Esto favorece atelectasia y pérdida de volumen.
- **B):** Un derrame aumenta la opacidad y comprime el pulmón adyacente.
- **D):** La consolidación aumenta la densidad del parénquima.

### enarm_volseis_c016_r3 (tratamiento · media)

**Permanece estable pero persisten los signos focales. ¿Qué conducta evita retrasar el tratamiento definitivo?**

- **A)** Dar alta con salbutamol si mejora parcialmente
- ✅ **B)** Vigilancia y valoración urgente para broncoscopia
- **C)** Esperar a que aparezca fiebre para hacer referencia
- **D)** Realizar un barrido digital a ciegas

**Explicación:** La sospecha clínica alta justifica intervención del equipo de vía aérea. La broncoscopia permite localizar y extraer el objeto. Estudios adicionales no deben demorarla.

**Descarte de distractores:**
- **A):** La respuesta parcial a broncodilatador puede coexistir con un objeto retenido.
- **C):** La fiebre puede indicar una complicación infecciosa tardía.
- **D):** No alcanza el bronquio y puede desplazar el objeto o lesionar tejidos.

## 17. enarm_volseis_c017 — Prurito nocturno en el tercer trimestre

**Troncal:** gyo · **Idioma:** es · **GPC:** SMFM Consult Series 53, colestasis intrahepática del embarazo (2021), recomendaciones 1, 2 y 4 · **NOM:** — · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

[publications.smfm.org](https://publications.smfm.org/publications/374-society-for-maternal-fetal-medicine-consult-series-53/)

> Primigesta de 32 semanas con prurito intenso en palmas y plantas, peor por la noche, que interrumpe el sueño. Solo se observan excoriaciones por rascado. No hay lesiones primarias, dolor en hipocondrio derecho ni fiebre. Presión de 112/68 mmHg, plaquetas normales y movimientos fetales conservados. El embarazo es único.

### enarm_volseis_c017_r1 (estudio_inicial · facil)

**¿Qué estudios maternos orientan directamente la evaluación de la principal sospecha?**

- **A)** Fosfatasa alcalina aislada y calcio
- **B)** Amilasa y lipasa séricas
- **C)** IgE total y recuento de eosinófilos
- ✅ **D)** Ácidos biliares totales y transaminasas séricas

**Explicación:** El prurito palmoplantar sin erupción primaria obliga a buscar colestasis intrahepática del embarazo. Los ácidos biliares también sirven para estimar el riesgo fetal.

**Descarte de distractores:**
- **A):** La producción placentaria limita el valor de la fosfatasa alcalina aislada.
- **B):** Evalúan lesión pancreática y falta el dolor abdominal típico.
- **C):** No documentan retención de ácidos biliares.

### enarm_volseis_c017_r2 (tratamiento · media)

**Se confirma colestasis y se descartan otras hepatopatías. ¿Cuál es la primera opción para aliviar los síntomas maternos según SMFM?**

- **A)** Colestiramina
- ✅ **B)** Ácido ursodesoxicólico
- **C)** Dexametasona oral continua
- **D)** Hidroxicina como única terapia de la colestasis

**Explicación:** Es la primera opción recomendada por SMFM para tratar el prurito materno. El alivio sintomático no elimina la necesidad de planear la vigilancia y el nacimiento.

**Descarte de distractores:**
- **A):** Tiene eficacia limitada y puede alterar la absorción de vitaminas liposolubles.
- **C):** Los corticoides para maduración pulmonar tienen otra indicación obstétrica.
- **D):** Puede favorecer el sueño, pero no es el tratamiento de primera elección de la colestasis.

### enarm_volseis_c017_r3 (tratamiento · dificil)

**El valor máximo de ácidos biliares es 118 µmol/L. Si el embarazo sigue estable y no surge otra indicación, ¿cuándo propone SMFM ofrecer el nacimiento?**

- **A)** Inmediatamente a las 32 semanas
- **B)** Al cumplir 39 semanas
- ✅ **C)** A las 36 semanas exactas
- **D)** Después de las 40 semanas

**Explicación:** Con concentraciones de al menos 100 µmol/L aumenta el riesgo de muerte fetal alrededor de la semana 36. SMFM recomienda ofrecer el nacimiento a las 36 semanas cumplidas.

**Descarte de distractores:**
- **A):** Sin deterioro adicional, la cifra por sí sola no exige interrumpir a esta edad.
- **B):** Ese extremo del intervalo corresponde a concentraciones menores de 100 µmol/L.
- **D):** Prolongar el embarazo aumenta la exposición al riesgo fetal de la forma grave.

## 18. enarm_volseis_c018 — Positive prenatal screening test

**Troncal:** gyo · **Idioma:** en · **GPC:** CDC STI Treatment Guidelines, Chlamydial Infections (2021), pregnancy and follow-up · **NOM:** — · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** salud_publica

[www.cdc.gov](https://www.cdc.gov/std/treatment-guidelines/chlamydia.htm)

> A 21-year-old woman at 24 weeks of gestation has a positive vaginal nucleic acid amplification test for Chlamydia trachomatis. She has no pelvic pain, fever or discharge. Testing for gonorrhea is negative. She has no medication allergies. Her partner has not been evaluated yet.

### enarm_volseis_c018_r1 (tratamiento · facil)

**Which oral antibiotic is the CDC-recommended first choice in this pregnancy?**

- ✅ **A)** Azithromycin
- **B)** Doxycycline
- **C)** Metronidazole
- **D)** Amoxicillin

**Explicación:** Azithromycin is the recommended regimen for chlamydial infection in pregnancy. Asymptomatic infection also warrants treatment and partner management.

**Descarte de distractores:**
- **B):** It is contraindicated for this indication in the second and third trimesters.
- **C):** It treats conditions such as trichomoniasis but does not eradicate chlamydia.
- **D):** The CDC lists it as an alternative during pregnancy rather than the preferred regimen.

### enarm_volseis_c018_r2 (estudio_inicial · media)

**When should a nucleic acid test of cure be performed after treatment in this patient?**

- **A)** The next day
- ✅ **B)** About 4 weeks after treatment
- **C)** At 7 days
- **D)** Only if pelvic symptoms develop

**Explicación:** Pregnancy warrants a test of cure to document eradication. Testing too early can detect residual nucleic acids from nonviable organisms.

**Descarte de distractores:**
- **A):** Residual material makes immediate molecular testing unreliable.
- **C):** One week is still too early for a reliable molecular test of cure.
- **D):** Persistent infection may be asymptomatic and can affect the newborn.

### enarm_volseis_c018_r3 (prevencion · media)

**Her test of cure is negative and her partner has received treatment. When should she be retested to detect reinfection under the routine post-treatment schedule?**

- **A)** One week after the negative test
- **B)** At her next annual examination only
- **C)** Only during her next pregnancy
- ✅ **D)** About 3 months after treatment

**Explicación:** The separate three-month retest looks for reinfection. Pregnancy also warrants reassessment in the third trimester or at delivery according to risk and timing.

**Descarte de distractores:**
- **A):** Another immediate test adds little without a new exposure.
- **B):** Waiting a year misses the recommended early retest.
- **C):** A negative test of cure does not confer immunity.

## 19. enarm_volseis_c019 — Úlceras genitales dolorosas y planificación del parto

**Troncal:** gyo · **Idioma:** es · **GPC:** CDC, STI Treatment Guidelines, herpes genital en el embarazo (2021) · **NOM:** — · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

[www.cdc.gov](https://www.cdc.gov/std/treatment-guidelines/herpes.htm)

> Embarazada de 30 años y 33 semanas de gestación con ardor vulvar y pequeñas vesículas agrupadas que se ulceraron en las últimas 24 horas. Recuerda tres episodios similares desde antes del embarazo, nunca estudiados. No hay fiebre, contracciones ni pérdida de líquido. Se cuenta con diagnóstico molecular en la unidad.

### enarm_volseis_c019_r1 (estudio_inicial · media)

**¿Cómo se confirma mejor la etiología de las lesiones activas?**

- **A)** IgM sérica contra herpes simple
- **B)** PCR de sangre para herpes simple localizado
- ✅ **C)** PCR para VHS en la lesión
- **D)** Citología cervical convencional

**Explicación:** La muestra de una vesícula o úlcera reciente permite detectar y tipificar el virus del herpes simple con alta sensibilidad.

**Descarte de distractores:**
- **A):** Su especificidad para distinguir tipos y episodios es insuficiente.
- **B):** Se reserva para situaciones como sospecha de enfermedad diseminada.
- **D):** Carece de sensibilidad y especificidad adecuadas para confirmar herpes genital.

### enarm_volseis_c019_r2 (tratamiento · media)

**Se confirma herpes genital recurrente y se trata el episodio. ¿Desde cuándo se ofrece supresión antiviral para disminuir las recurrencias al parto según los CDC?**

- **A)** Desde el primer día del puerperio
- **B)** Solo al romperse las membranas
- **C)** Únicamente después de detectar viremia materna
- ✅ **D)** Desde la semana 36

**Explicación:** La supresión con aciclovir o valaciclovir desde las 36 semanas reduce recurrencias al término y cesáreas por lesiones activas. La evaluación al iniciar el trabajo de parto sigue siendo necesaria.

**Descarte de distractores:**
- **A):** Ya habría pasado el periodo de exposición intraparto.
- **B):** El objetivo es disminuir la probabilidad de recurrencia antes del trabajo de parto.
- **C):** La indicación de supresión se basa en la historia de herpes genital recurrente.

### enarm_volseis_c019_r3 (prevencion · facil)

**A las 39 semanas inicia trabajo de parto con vesículas genitales activas y membranas íntegras. ¿Qué vía de nacimiento reduce el riesgo de transmisión?**

- ✅ **A)** Cesárea
- **B)** Parto vaginal tras cubrir las lesiones
- **C)** Parto vaginal después de una dosis de antiviral
- **D)** Parto instrumentado para abreviar el expulsivo

**Explicación:** Ante lesiones genitales herpéticas al inicio del trabajo de parto se recomienda cesárea. Reduce la exposición neonatal aunque persiste cierto riesgo de transmisión.

**Descarte de distractores:**
- **B):** Cubrir lesiones genitales no evita la exposición al virus en el canal del parto.
- **C):** Una dosis intraparto no garantiza el cese de la excreción viral.
- **D):** La instrumentación puede lesionar la piel del recién nacido y no evita el contacto.

## 20. enarm_volseis_c020 — Consulta al cuarto día de una falla del preservativo

**Troncal:** gyo · **Idioma:** es · **GPC:** OMS, Anticoncepción de urgencia (2021), DIU de cobre y píldoras de urgencia · **NOM:** — · **Enlace Assist:** /apps/mg/ · **Etiquetas:** salud_publica

[www.who.int](https://www.who.int/es/news-room/fact-sheets/detail/emergency-contraception)

> Mujer de 26 años acude 96 horas después de la rotura del preservativo en la única relación sexual de este ciclo. Su última menstruación fue normal. No usa otro método ni tiene datos de infección pélvica o contraindicaciones para un dispositivo intrauterino. Desea evitar el embarazo y continuar con anticoncepción eficaz.

### enarm_volseis_c020_r1 (prevencion · facil)

**Según la OMS, ¿qué opción disponible hoy ofrece la mayor eficacia de urgencia y protección continua?**

- **A)** Acetato de ulipristal oral
- ✅ **B)** Inserción de DIU de cobre
- **C)** Levonorgestrel oral de urgencia
- **D)** Inicio de parche combinado convencional

**Explicación:** Dentro de las 120 horas posteriores al coito, el DIU de cobre tiene eficacia superior al 99% como anticoncepción de urgencia y puede mantenerse como método regular.

**Descarte de distractores:**
- **A):** Es eficaz por vía oral, pero no proporciona anticoncepción continua.
- **C):** Su eficacia disminuye con el tiempo y requiere un método posterior.
- **D):** El esquema habitual del parche no protege retroactivamente.

### enarm_volseis_c020_r2 (prevencion · media)

**Si rechaza el dispositivo, ¿qué píldora de urgencia tiene ventaja de eficacia a las 96 horas?**

- **A)** Levonorgestrel de urgencia
- **B)** Anticonceptivos combinados en pauta de Yuzpe
- ✅ **C)** Acetato de ulipristal
- **D)** Píldora diaria de progestágeno a dosis habitual

**Explicación:** Entre las 72 y las 120 horas el ulipristal es más eficaz que las otras pautas orales de urgencia recogidas por la OMS. Debe administrarse cuanto antes.

**Descarte de distractores:**
- **A):** En esta ventana tardía presenta menor eficacia relativa.
- **B):** La pauta combinada es menos eficaz y ocasiona más náuseas.
- **D):** La pauta diaria convencional no equivale al esquema de urgencia.

### enarm_volseis_c020_r3 (prevencion · dificil)

**Tras elegir ulipristal, quiere empezar una píldora diaria con progestágeno. ¿Cuándo debe iniciarla según la OMS?**

- **A)** Al mismo tiempo que el ulipristal
- **B)** Al cumplirse 48 horas
- ✅ **C)** El sexto día tras tomar ulipristal
- **D)** Hasta la siguiente menstruación en todos los casos

**Explicación:** Se dejan transcurrir cinco días completos para evitar que el progestágeno reduzca el efecto del ulipristal. Debe usar preservativo o abstenerse hasta que el método regular sea eficaz.

**Descarte de distractores:**
- **A):** La administración simultánea puede interferir con su acción sobre el receptor de progesterona.
- **B):** Dos días son insuficientes para evitar la interacción recomendada.
- **D):** Esperar a la menstruación puede prolongar innecesariamente el intervalo sin protección.

## 21. enarm_volseis_c021 — Elección anticonceptiva en una paciente con síntomas visuales

**Troncal:** gyo · **Idioma:** es · **GPC:** CDC, U.S. Medical Eligibility Criteria for Contraceptive Use (2024), apéndices D y K · **NOM:** — · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** salud_publica

[www.cdc.gov](https://www.cdc.gov/contraception/hcp/usmec/summary-contraceptive.html) · [www.cdc.gov](https://www.cdc.gov/contraception/hcp/usmec/combined-hormonal-contraceptives.html)

> Mujer de 27 años con diagnóstico neurológico de migraña con aura visual. Antes de cada crisis percibe líneas brillantes que se expanden durante 20 minutos y desaparecen por completo. No fuma, tiene presión normal y no desea embarazo en los próximos tres años. Pregunta por la píldora, el parche y otras opciones reversibles.

### enarm_volseis_c021_r1 (diagnostico · media)

**Según los criterios de elegibilidad de los CDC, ¿qué categoría corresponde a un anticonceptivo hormonal combinado en esta paciente?**

- ✅ **A)** Categoría 4
- **B)** Categoría 1
- **C)** Categoría 2
- **D)** Categoría 3

**Explicación:** La migraña con aura implica un riesgo inaceptable para el uso de anticonceptivos hormonales combinados, incluso en mujeres jóvenes que no fuman.

**Descarte de distractores:**
- **B):** Significaría ausencia de restricción para este método.
- **C):** Se aplica a la migraña sin aura en ausencia de otros factores de riesgo de evento vascular cerebral.
- **D):** Indicaría que los riesgos suelen superar los beneficios, una clasificación menos restrictiva que la aplicable.

### enarm_volseis_c021_r2 (prevencion · facil)

**¿Cuál de estas opciones reversibles es de categoría 1 para su migraña?**

- **A)** Parche combinado semanal
- **B)** Anillo vaginal combinado
- **C)** Píldora combinada de baja dosis
- ✅ **D)** Dispositivo intrauterino con levonorgestrel

**Explicación:** La migraña con aura no restringe el uso del DIU con levonorgestrel. El dispositivo permite anticoncepción prolongada sin estrógeno.

**Descarte de distractores:**
- **A):** La vía transdérmica mantiene la exposición a estrógeno del método combinado.
- **B):** Comparte la restricción de los demás combinados.
- **C):** Reducir el contenido estrogénico no modifica la categoría de elegibilidad.

### enarm_volseis_c021_r3 (complicacion · media)

**¿Qué desenlace vascular fundamenta especialmente esta restricción en presencia de aura?**

- **A)** Hemorragia subaracnoidea aneurismática
- ✅ **B)** Evento vascular cerebral isquémico
- **C)** Insuficiencia venosa superficial
- **D)** Disección espontánea de aorta

**Explicación:** La migraña con aura se asocia con mayor riesgo de isquemia cerebral. Ese riesgo se considera al valorar la exposición a anticonceptivos combinados.

**Descarte de distractores:**
- **A):** La categoría por aura se fundamenta principalmente en el riesgo isquémico.
- **C):** Las várices simples no explican esta contraindicación.
- **D):** No es el desenlace que fundamenta la clasificación por migraña.

## 22. enarm_volseis_c022 — Manchado temprano con ultrasonido transvaginal no concluyente

**Troncal:** gyo · **Idioma:** es · **GPC:** NICE NG126, embarazo ectópico y aborto (actualización 2026), embarazo de localización desconocida · **NOM:** — · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias

[www.nice.org.uk](https://www.nice.org.uk/guidance/ng126/resources/ectopic-pregnancy-and-miscarriage-diagnosis-and-initial-management-pdf-66141662244037) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK544906/)

> Mujer de 29 años con cinco semanas de amenorrea, prueba de embarazo positiva y manchado escaso. Está estable, sin dolor abdominal ni signos peritoneales. La ecografía transvaginal no identifica saco intrauterino ni masa anexial y no hay líquido libre. La concentración inicial de β-hCG es de 800 UI/L. Desea continuar el embarazo.

### enarm_volseis_c022_r1 (diagnostico · facil)

**¿Qué denominación describe con precisión la situación actual?**

- ✅ **A)** Embarazo de localización desconocida
- **B)** Embarazo ectópico confirmado
- **C)** Aborto completo confirmado
- **D)** Embarazo anembriónico

**Explicación:** Existe evidencia bioquímica de embarazo y la ecografía aún no establece su localización. Puede tratarse de una gestación intrauterina temprana, una pérdida o un ectópico.

**Descarte de distractores:**
- **B):** Una cavidad uterina vacía en esta etapa no demuestra implantación extrauterina.
- **C):** No hay documentación previa de gestación intrauterina ni evolución que confirme la pérdida.
- **D):** Para aplicar criterios de saco vacío se necesita identificar un saco intrauterino.

### enarm_volseis_c022_r2 (estudio_inicial · media)

**Además de explicar los signos de alarma, ¿qué medición orienta el siguiente paso si sigue estable?**

- **A)** Progesterona sérica aislada al día siguiente
- **B)** Nueva β-hCG a las dos horas
- **C)** Prueba cualitativa de orina en cuatro semanas como único control
- ✅ **D)** Nueva β-hCG sérica a las 48 horas

**Explicación:** NICE utiliza dos determinaciones separadas unas 48 horas para orientar el seguimiento. Ningún valor aislado establece la localización.

**Descarte de distractores:**
- **A):** No permite distinguir de forma fiable una gestación intrauterina de una ectópica.
- **B):** Ese intervalo es demasiado corto para aplicar el algoritmo de variación seriada.
- **C):** Pospone la evaluación de un posible embarazo ectópico.

### enarm_volseis_c022_r3 (tratamiento · dificil)

**A las 48 horas la β-hCG es de 1,040 UI/L y sigue sin dolor. Según NICE NG126, ¿qué corresponde?**

- ✅ **A)** Revisión especializada en las próximas 24 horas
- **B)** Dar por confirmada la viabilidad al observar cualquier ascenso
- **C)** Administrar metotrexato solo por la variación de la hormona
- **D)** Posponer la siguiente valoración hasta el ultrasonido del segundo trimestre

**Explicación:** El aumento es del 30%, inferior al 63% del algoritmo NICE. Requiere nueva valoración sin presumir la localización. Dolor nuevo, síncope o deterioro exigen atención inmediata.

**Descarte de distractores:**
- **B):** Una curva ascendente también puede presentarse en un ectópico.
- **C):** La curva por sí sola no confirma ectópico ni excluye una gestación intrauterina viable.
- **D):** La localización sigue sin definirse y el riesgo persiste.

## 23. enarm_volseis_c023 — Menstruaciones abundantes desde la menarquia y epistaxis

**Troncal:** gyo · **Idioma:** es · **GPC:** NICE NG88, sangrado menstrual abundante (2021), 1.2.6–1.2.10. CDC, diagnóstico de enfermedad de von Willebrand (2024) · **NOM:** — · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

[www.nice.org.uk](https://www.nice.org.uk/guidance/ng88/chapter/recommendations) · [www.cdc.gov](https://www.cdc.gov/von-willebrand/diagnosis/index.html) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK493300/)

> Mujer de 19 años con menstruaciones regulares de ocho a nueve días desde la menarquia, con cambios de toalla cada hora en los primeros días. Refiere epistaxis recurrente y sangrado prolongado tras una extracción dental. Su madre tuvo hemorragia posparto y menstruaciones muy abundantes. Está estable, con prueba de embarazo negativa y sin dolor pélvico.

### enarm_volseis_c023_r1 (diagnostico · media)

**¿Qué diagnóstico unifica mejor el patrón personal y familiar de sangrado?**

- **A)** Mioma submucoso
- **B)** Síndrome de ovario poliquístico
- ✅ **C)** Enfermedad de von Willebrand
- **D)** Adenomiosis

**Explicación:** El sangrado mucocutáneo desde edades tempranas, la hemorragia tras procedimientos y los antecedentes familiares orientan a un defecto hereditario de la hemostasia primaria.

**Descarte de distractores:**
- **A):** Puede causar sangrado uterino, pero no explica epistaxis ni hemorragia dental.
- **B):** Suele acompañarse de disfunción ovulatoria y no explica el sangrado en otros sitios.
- **D):** Es más sugerente con dismenorrea y alteraciones uterinas, sin el patrón mucocutáneo.

### enarm_volseis_c023_r2 (estudio_inicial · facil)

**Además del estudio de coagulación dirigido, ¿qué prueba se indica en toda paciente con sangrado menstrual abundante para valorar su repercusión?**

- ✅ **A)** Biometría hemática completa
- **B)** Perfil de gonadotropinas
- **C)** TSH y tiroxina libre
- **D)** CA-125 sérico

**Explicación:** La biometría cuantifica la anemia y el número de plaquetas. Se solicita en paralelo al abordaje de la causa y al tratamiento.

**Descarte de distractores:**
- **B):** No se recomienda de rutina en el sangrado menstrual abundante aislado.
- **C):** Se solicitan si existen manifestaciones que sugieran enfermedad tiroidea.
- **D):** No mide la repercusión hematológica del sangrado.

### enarm_volseis_c023_r3 (estudio_inicial · dificil)

**Las plaquetas, el tiempo de protrombina y el tiempo parcial de tromboplastina son normales. ¿Qué panel investiga la sospecha principal?**

- **A)** Proteínas C y S y actividad de antitrombina
- **B)** Anticardiolipina y anticoagulante lúpico
- **C)** Dímero D y productos de degradación de fibrina
- ✅ **D)** Antígeno y actividad del factor de von Willebrand y actividad del factor VIII

**Explicación:** Las pruebas globales pueden ser normales en formas leves. Se cuantifica el factor de von Willebrand, se estudia su función y se mide el factor VIII, al que estabiliza.

**Descarte de distractores:**
- **A):** Evalúan deficiencias asociadas principalmente a trombosis.
- **B):** Se usan para investigar síndrome antifosfolípido en el contexto apropiado.
- **C):** Reflejan formación y degradación de fibrina, sin caracterizar el defecto hereditario sospechado.

## 24. enarm_volseis_c024 — Urinary leakage on the way to the bathroom

**Troncal:** gyo · **Idioma:** en · **GPC:** IMSS-056-08, Incontinencia urinaria en la mujer. NICE NG123 (2019), initial assessment and bladder training · **NOM:** — · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

[imss.gob.mx](https://imss.gob.mx/sites/all/statics/guiasclinicas/056GRR.pdf) · [www.nice.org.uk](https://www.nice.org.uk/guidance/ng123/chapter/recommendations) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK542416/)

> A 55-year-old woman reports sudden compelling urges to void followed by leakage before reaching the bathroom. She has no leakage with coughing or exercise, no weak stream and no sensation of incomplete emptying. Urine dipstick testing is negative for blood, glucose, nitrites and leukocytes. She drinks six cups of coffee a day.

### enarm_volseis_c024_r1 (diagnostico · facil)

**Which pattern of urinary incontinence best fits her symptoms?**

- **A)** Stress urinary incontinence
- **B)** Overflow incontinence
- ✅ **C)** Urgency urinary incontinence
- **D)** Continuous leakage from a urinary fistula

**Explicación:** Leakage immediately after an intense urge is characteristic. The absence of exertional leakage makes a mixed pattern less likely.

**Descarte de distractores:**
- **A):** Stress leakage occurs with coughing, lifting or exertion.
- **B):** Poor emptying and persistent dribbling would support retention.
- **D):** Fistula-related leakage is often continuous and unrelated to urgency.

### enarm_volseis_c024_r2 (estudio_inicial · media)

**What should she record to establish a baseline before treatment according to NICE?**

- **A)** A single fasting urine specimen each week
- ✅ **B)** A bladder diary for at least three days
- **C)** A one-hour pad weight test as the only baseline
- **D)** A list limited to nighttime awakenings

**Explicación:** Recording voids, intake and leakage across days with different activities helps identify triggers and assess response to treatment.

**Descarte de distractores:**
- **A):** Spot samples do not show the timing of urgency and leaks.
- **C):** Routine pad testing is unnecessary and misses typical daily triggers.
- **D):** This misses daytime voids and the relationship to fluid intake.

### enarm_volseis_c024_r3 (tratamiento · media)

**Along with a trial of caffeine reduction, which first-line intervention is appropriate?**

- **A)** Immediate midurethral sling placement
- ✅ **B)** Bladder training for at least six weeks
- **C)** Routine intermittent catheterization
- **D)** Long-term antibiotic prophylaxis

**Explicación:** Bladder training helps her gradually extend voiding intervals and manage urgency. A minimum six-week trial is recommended before assessing the response.

**Descarte de distractores:**
- **A):** A sling targets stress leakage, which she denies.
- **C):** There is no evidence of clinically important retention.
- **D):** She has no history suggesting recurrent bacterial infection.

## 25. enarm_volseis_c025 — Hematuria visible y fractura del anillo pélvico

**Troncal:** cx · **Idioma:** es · **GPC:** EAU, Guidelines on Urological Trauma (2026), traumatismo vesical · **NOM:** — · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

[uroweb.org](https://uroweb.org/guidelines/urological-trauma/chapter/urogenital-trauma-guidelines)

> Mujer de 42 años tras colisión vehicular. Después de la evaluación primaria está hemodinámicamente estable. Tiene fractura del anillo pélvico, dolor suprapúbico y hematuria macroscópica. No se identificaron datos de lesión uretral. La tomografía abdominal con contraste intravenoso muestra líquido pélvico, pero la vejiga estaba poco distendida.

### enarm_volseis_c025_r1 (estudio_inicial · media)

**¿Qué estudio permite evaluar específicamente la integridad de la vejiga?**

- **A)** Otra fase tardía tras contraste intravenoso sin llenado retrógrado
- **B)** Ultrasonido FAST repetido
- ✅ **C)** Cistografía por tomografía con llenado retrógrado
- **D)** Urografía excretora como prueba única

**Explicación:** La hematuria visible asociada a fractura pélvica obliga a buscar rotura vesical. La distensión retrógrada con contraste permite identificar fugas que el llenado pasivo puede pasar por alto.

**Descarte de distractores:**
- **A):** La distensión pasiva puede ser insuficiente para demostrar una rotura.
- **B):** Detecta líquido libre sin identificar con precisión el sitio de fuga urinaria.
- **D):** Está dirigida a la vía urinaria superior y no garantiza distensión adecuada de la vejiga.

### enarm_volseis_c025_r2 (diagnostico · dificil)

**El contraste se distribuye por el abdomen y dibuja los contornos de asas intestinales. ¿Qué lesión demuestra?**

- ✅ **A)** Rotura vesical intraperitoneal
- **B)** Rotura vesical extraperitoneal aislada
- **C)** Contusión vesical sin rotura
- **D)** Lesión uretral anterior aislada

**Explicación:** El contraste alrededor de asas implica comunicación de la vejiga con la cavidad peritoneal. La localización de la fuga determina el manejo.

**Descarte de distractores:**
- **B):** El contraste se limitaría a tejidos perivesicales y espacios extraperitoneales.
- **C):** Una contusión aislada no permite salida de contraste.
- **D):** No genera opacificación de la cavidad peritoneal durante el llenado vesical.

### enarm_volseis_c025_r3 (tratamiento · media)

**Tras este traumatismo cerrado, ¿qué tratamiento requiere la lesión demostrada?**

- ✅ **A)** Reparación quirúrgica vesical y drenaje urinario
- **B)** Sonda vesical como único tratamiento
- **C)** Catéter ureteral unilateral
- **D)** Observación hasta que desaparezca la hematuria

**Explicación:** La fuga intraperitoneal traumática requiere reparación por el riesgo de peritonitis y sepsis. El drenaje mantiene la vejiga descomprimida durante la cicatrización.

**Descarte de distractores:**
- **B):** Suele bastar en roturas extraperitoneales no complicadas.
- **C):** No cierra la comunicación entre la vejiga y el peritoneo.
- **D):** El color de la orina no establece si se cerró la rotura.

## 26. enarm_volseis_c026 — Retención urinaria y sangrado por el meato tras un accidente

**Troncal:** cx · **Idioma:** es · **GPC:** EAU, Guidelines on Urological Trauma (2026), lesión uretral. AUA, Urotrauma Guideline (2020), enunciados 19–23 · **NOM:** — · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

[uroweb.org](https://uroweb.org/guidelines/urological-trauma/chapter/urogenital-trauma-guidelines) · [www.auanet.org](https://www.auanet.org/Documents/education/clinical-guidance/Urotrauma.pdf)

> Hombre de 34 años con fractura pélvica después de un accidente en motocicleta. Ya está estable y se descartaron lesiones que requieren intervención vital inmediata. No logra orinar, tiene distensión suprapúbica y se observa sangre en el meato uretral. No se ha intentado colocar una sonda.

### enarm_volseis_c026_r1 (estudio_inicial · facil)

**¿Cuál es el estudio inicial indicado antes de intentar un sondaje uretral a ciegas?**

- **A)** Cistografía miccional de inicio
- ✅ **B)** Uretrografía retrógrada
- **C)** Ecografía renal bilateral
- **D)** Tomografía simple de abdomen

**Explicación:** La sangre en el meato tras un traumatismo pélvico obliga a sospechar lesión uretral. La uretrografía retrógrada permite valorar la continuidad en el varón estable.

**Descarte de distractores:**
- **A):** Requiere llenar la vejiga y no es la primera prueba para evaluar esta lesión aguda.
- **C):** No muestra adecuadamente la continuidad uretral.
- **D):** Puede mostrar la fractura sin delinear la luz uretral.

### enarm_volseis_c026_r2 (diagnostico · media)

**¿Qué hallazgo en el estudio confirma lesión de la uretra?**

- **A)** Desplazamiento de la vejiga por un hematoma
- **B)** Globo vesical sin fuga visible
- **C)** Dilatación aislada de la pelvis renal
- ✅ **D)** Extravasación del contraste fuera de la luz uretral

**Explicación:** La salida de contraste a tejidos vecinos demuestra pérdida de integridad. Distinguir una rotura parcial de una completa puede requerir evaluación adicional.

**Descarte de distractores:**
- **A):** Indica efecto de masa pélvico sin demostrar rotura de la uretra.
- **B):** La retención tiene múltiples causas y no localiza el defecto.
- **C):** Es un hallazgo de la vía urinaria superior.

### enarm_volseis_c026_r3 (complicacion · media)

**Se establece drenaje urinario y seguimiento urológico. Meses después desarrolla chorro cada vez más delgado. ¿Qué secuela debe investigarse?**

- **A)** Fístula arteriovenosa renal
- ✅ **B)** Estenosis uretral postraumática
- **C)** Hidrocele comunicante
- **D)** Insuficiencia del esfínter urinario

**Explicación:** La cicatrización puede estrechar la luz y producir obstrucción progresiva. La AUA aconseja vigilar las complicaciones al menos un año después de la lesión.

**Descarte de distractores:**
- **A):** Se relaciona con lesión vascular renal y puede causar hematuria, sin obstrucción uretral progresiva.
- **C):** Produce aumento de volumen escrotal, no una reducción progresiva del calibre del chorro.
- **D):** Suele manifestarse por escapes de orina más que por obstrucción progresiva.

## 27. enarm_volseis_c027 — Flank trauma after rapid deceleration

**Troncal:** cx · **Idioma:** en · **GPC:** EAU, Guidelines on Urological Trauma (2026), renal injury and follow-up · **NOM:** — · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

[uroweb.org](https://uroweb.org/guidelines/urological-trauma/chapter/urogenital-trauma-guidelines)

> A 28-year-old man develops gross hematuria and left flank pain after a high-speed collision. He has extensive flank bruising and lower rib fractures. He remains hemodynamically stable after initial assessment. There are no peritoneal signs, and no other injury requires emergency surgery. Interventional radiology is available.

### enarm_volseis_c027_r1 (estudio_inicial · media)

**Which study is best for staging the suspected renal injury?**

- **A)** Noncontrast stone-protocol CT
- **B)** Bedside FAST examination alone
- ✅ **C)** Multiphase contrast-enhanced CT
- **D)** Standard retrograde cystography

**Explicación:** Arterial and nephrographic images assess vascular and parenchymal injury. Delayed images help detect urinary leakage from the collecting system.

**Descarte de distractores:**
- **A):** It cannot reliably show active contrast extravasation or collecting system injury.
- **B):** A negative FAST examination can miss significant retroperitoneal injury.
- **D):** It evaluates the bladder instead of the renal parenchyma.

### enarm_volseis_c027_r2 (tratamiento · dificil)

**CT shows a deep renal laceration with active segmental arterial bleeding. He remains stable. Which intervention best controls hemorrhage while preserving renal tissue?**

- **A)** Immediate total nephrectomy
- ✅ **B)** Selective renal angioembolization
- **C)** Ureteral stent placement alone
- **D)** Percutaneous drainage of the hematoma alone

**Explicación:** Selective embolization can control active arterial bleeding in stable patients without another indication for immediate exploration. It limits loss of functional parenchyma.

**Descarte de distractores:**
- **A):** Removing the kidney is disproportionate when selective hemostasis is feasible.
- **C):** A stent may address urine leakage but cannot occlude an injured artery.
- **D):** Drainage does not control the source of active bleeding.

### enarm_volseis_c027_r3 (prevencion · dificil)

**After recovery and initial follow-up for this major injury, which annual measurement screens for a delayed renovascular complication?**

- **A)** Serum prostate-specific antigen
- **B)** Postvoid residual volume
- ✅ **C)** Blood pressure
- **D)** Urinary calcium excretion

**Explicación:** Renal vascular injury or compression can lead to secondary hypertension. The EAU recommends annual blood pressure monitoring after major renal trauma.

**Descarte de distractores:**
- **A):** This is a prostate marker and does not detect renovascular hypertension.
- **B):** This assesses bladder emptying rather than renal vascular consequences.
- **D):** This is relevant to selected stone evaluations, not post-traumatic hypertension.

## 28. enarm_volseis_c028 — Úlcera plantar profunda y sospecha de infección ósea

**Troncal:** cx · **Idioma:** es · **GPC:** IWGDF/IDSA, infecciones del pie relacionadas con diabetes (2023), recomendaciones 7, 8 y 10 · **NOM:** — · **Enlace Assist:** /apps/cx/ · **Etiquetas:** —

[www.idsociety.org](https://www.idsociety.org/practice-guideline/diabetic-foot-infections/)

> Mujer de 63 años con diabetes, neuropatía y una úlcera plantar bajo el primer metatarsiano que persiste desde hace ocho semanas a pesar de la descarga. El lecho es profundo y se observa secreción purulenta con eritema circundante. Está estable y sin datos de sepsis, isquemia grave ni absceso profundo. Se inicia atención de la infección y se investiga extensión al hueso.

### enarm_volseis_c028_r1 (estudio_inicial · media)

**¿Qué combinación se recomienda para la evaluación inicial de osteomielitis según IWGDF/IDSA?**

- ✅ **A)** Sondeo a hueso, placa simple y VSG
- **B)** Hisopo superficial, glucosa capilar y hemoglobina glucosilada
- **C)** Índice tobillo-brazo, presión digital y Doppler arterial
- **D)** Monofilamento, diapasón y reflejo aquíleo

**Explicación:** La exploración con sonda estéril, las radiografías y la velocidad de sedimentación globular (VSG) se interpretan en conjunto. Ninguna de estas pruebas aislada excluye todas las infecciones óseas.

**Descarte de distractores:**
- **B):** La glucemia y la flora superficial no determinan la profundidad de la infección.
- **C):** Son útiles para evaluar perfusión, pero no establecen infección ósea.
- **D):** Evalúan neuropatía sin identificar extensión al hueso.

### enarm_volseis_c028_r2 (estudio_inicial · media)

**El examen inicial y la radiografía dejan dudas sobre la extensión. ¿Qué imagen se recomienda a continuación si está disponible?**

- **A)** Radiografía simple repetida al día siguiente
- ✅ **B)** Resonancia magnética del pie
- **C)** Densitometría ósea periférica
- **D)** Ultrasonido Doppler venoso

**Explicación:** La resonancia permite valorar médula ósea, partes blandas y posibles colecciones cuando persiste incertidumbre tras la evaluación inicial.

**Descarte de distractores:**
- **A):** Los cambios óseos radiográficos pueden tardar semanas en aparecer.
- **C):** La densidad mineral no delimita la infección ni las colecciones.
- **D):** Evalúa permeabilidad venosa y no caracteriza la médula ósea.

### enarm_volseis_c028_r3 (estandar_oro · dificil)

**Si se busca identificar con precisión el microorganismo responsable de la osteomielitis, ¿qué muestra se prefiere para cultivo?**

- **A)** Exudado recogido del apósito usado
- ✅ **B)** Biopsia ósea obtenida de forma aséptica
- **C)** Hisopo de la piel junto a la úlcera
- **D)** Tejido blando del lecho como sustituto sistemático del hueso

**Explicación:** El cultivo óseo identifica directamente el agente de la infección del hueso. Puede diferir de los microorganismos recuperados en la superficie de la úlcera.

**Descarte de distractores:**
- **A):** El apósito acumula microorganismos ambientales y de la superficie.
- **C):** Refleja colonización cutánea y tiene escasa correlación con el patógeno óseo.
- **D):** Es útil en la infección de tejidos blandos, pero su cultivo puede discrepar del óseo.

## 29. enarm_volseis_c029 — Quemadura por escaldadura en un adulto

**Troncal:** cx · **Idioma:** es · **GPC:** American Burn Association, Guidelines for Burn Patient Referral (2022), profundidad y regla de los nueves · **NOM:** — · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias

[www.ameriburn.org](https://www.ameriburn.org/storyblok-asset/x/b7f8f5d4e8/one-page-guidelines-for-burn-patient-referral-1.pdf) · [www.ameriburn.org](https://www.ameriburn.org/burn-care-team/resources/guidelines-for-burn-patient-referral)

> Hombre de 36 años valorado tras una escaldadura. Toda la superficie anterior del tronco y la totalidad de la extremidad superior derecha presentan ampollas, lecho húmedo rosado que blanquea a la presión y dolor intenso. En la espalda solo hay eritema seco sin ampollas. No hay lesión por inhalación. Se ha iniciado la atención primaria del trauma.

### enarm_volseis_c029_r1 (diagnostico · facil)

**¿Qué profundidad predomina en las zonas con ampollas?**

- **A)** Superficial limitada a epidermis
- **B)** Espesor parcial profundo
- **C)** Espesor total
- ✅ **D)** Espesor parcial superficial

**Explicación:** La humedad, el dolor marcado y el blanqueamiento conservado indican dermis superficial viable. La presencia de ampollas distingue estas áreas del eritema epidérmico.

**Descarte de distractores:**
- **A):** Corresponde mejor al eritema seco de la espalda.
- **B):** Suele presentar menor blanqueamiento y menor sensibilidad.
- **C):** Es más característica la superficie seca y coriácea con pérdida de sensibilidad.

### enarm_volseis_c029_r2 (diagnostico · media)

**¿Qué porcentaje de superficie corporal quemada se contabiliza con la regla de los nueves del adulto?**

- **A)** 18%
- **B)** 22.5%
- **C)** 45%
- ✅ **D)** 27%

**Explicación:** Se suman 18% del tronco anterior y 9% de toda la extremidad superior derecha. El eritema exclusivamente superficial de la espalda se excluye.

**Descarte de distractores:**
- **A):** Omite toda la extremidad superior afectada.
- **B):** Solo contabiliza una cara de la extremidad superior.
- **C):** Incluye incorrectamente el eritema superficial de la espalda.

### enarm_volseis_c029_r3 (tratamiento · media)

**Según la American Burn Association, ¿qué nivel de atención se debe gestionar desde el hospital inicial?**

- **A)** Curaciones ambulatorias y revisión en siete días
- **B)** Interconsulta solo si aparece infección de la herida
- ✅ **C)** Consulta inmediata a quemados para valorar traslado
- **D)** Referencia únicamente si se demuestra espesor total

**Explicación:** Las quemaduras de espesor parcial que afectan al menos 10% de la superficie corporal cumplen criterio de consulta inmediata y consideración de traslado, en paralelo con la estabilización.

**Descarte de distractores:**
- **A):** La extensión de la lesión supera el umbral de atención especializada inmediata.
- **B):** El criterio de extensión se cumple desde la valoración inicial.
- **D):** El espesor parcial extenso también requiere consulta inmediata.

## 30. enarm_volseis_c030 — A small wound over the knuckle after a fight

**Troncal:** cx · **Idioma:** en · **GPC:** NICE NG184, Human and animal bites (2020), sections 1.1 and 1.2 · **NOM:** — · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

[www.nice.org.uk](https://www.nice.org.uk/guidance/ng184/chapter/Recommendations) · [www.covwarkformulary.nhs.uk](https://www.covwarkformulary.nhs.uk/docs/chapter05/CG005-CW%20Primary%20Care%20Adult%20Antibiotic%20Guidelines.pdf)

> A healthy 24-year-old man punched another person in the mouth two hours ago. A tooth broke the skin over his third metacarpophalangeal joint and the wound bled. He is afebrile with no cellulitis or purulent drainage. His tetanus vaccination is current, he can take oral medication and he has no drug allergies.

### enarm_volseis_c030_r1 (prevencion · media)

**Beyond irrigation, wound exploration and exposure assessment, what is indicated for this human bite?**

- ✅ **A)** Offer antibiotic prophylaxis
- **B)** Wait for fever before prescribing antibiotics
- **C)** Use a topical antibiotic as the only prophylaxis
- **D)** Withhold prophylaxis because the injury is recent

**Explicación:** A human bite that penetrates skin and draws blood warrants prophylaxis even before infection develops. A small opening over a knuckle may conceal a deeper injury.

**Descarte de distractores:**
- **B):** This misses the opportunity for prophylaxis after a blood-drawing human bite.
- **C):** Topical treatment does not provide adequate coverage for deep inoculation.
- **D):** Early presentation is an opportunity to prevent infection.

### enarm_volseis_c030_r2 (tratamiento · media)

**If careful evaluation excludes a deep injury, which oral agent is first choice for this adult under NICE NG184?**

- **A)** Metronidazole alone
- **B)** Doxycycline alone
- ✅ **C)** Amoxicillin with clavulanate
- **D)** Flucloxacillin alone

**Explicación:** This combination covers the mixed aerobic and anaerobic flora expected after a human bite. It is the preferred oral choice in adults without penicillin allergy.

**Descarte de distractores:**
- **A):** It lacks adequate coverage of aerobic oral bacteria.
- **B):** NICE pairs doxycycline with anaerobic coverage when the first choice is unsuitable.
- **D):** Coverage aimed mainly at staphylococci is too narrow for human oral flora.

### enarm_volseis_c030_r3 (complicacion · facil)

**Which finding on exploration requires hospital referral for specialist management?**

- ✅ **A)** Penetration of the joint capsule
- **B)** A superficial abrasion on an adjacent finger
- **C)** A history of brief bleeding that stopped
- **D)** Mild skin tenderness confined to the wound edge

**Explicación:** Joint inoculation risks septic arthritis and loss of function. Penetrating joint injuries require urgent hospital assessment even if the wound looks clean.

**Descarte de distractores:**
- **B):** An isolated abrasion does not establish deep penetration.
- **C):** Bleeding supports prophylaxis but alone does not establish joint injury.
- **D):** Local tenderness immediately after injury is less specific than direct evidence of joint penetration.

## 31. enarm_volseis_c031 — Várices y herida persistente en el tobillo

**Troncal:** cx · **Idioma:** es · **GPC:** NICE CG168, Varicose veins (2013), 1.2–1.3, referencia y tratamiento del reflujo troncular · **NOM:** — · **Enlace Assist:** /apps/cx/ · **Etiquetas:** —

[www.nice.org.uk](https://www.nice.org.uk/guidance/cg168/resources/varicose-veins-diagnosis-and-management-35109698485957) · [www.ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/books/NBK612076/)

> Mujer de 57 años que trabaja de pie, con várices, edema vespertino e hiperpigmentación alrededor del maléolo medial. Tiene una úlcera superficial de bordes irregulares en esa zona, sin cicatrizar desde hace cuatro semanas. El índice tobillo-brazo es 1.03. No hay fiebre, celulitis, hemorragia activa ni dolor de reposo.

### enarm_volseis_c031_r1 (tratamiento · media)

**Además de los cuidados locales y el manejo compresivo apropiado, ¿qué conducta corresponde según NICE?**

- **A)** Esperar seis meses de curaciones antes de referir
- **B)** Diferir la valoración hasta que cierre la herida
- ✅ **C)** Referir ahora al servicio vascular por la úlcera venosa
- **D)** Indicar antibiótico sistémico como requisito de referencia

**Explicación:** Una úlcera venosa por debajo de la rodilla que no cicatriza en dos semanas ya amerita evaluación vascular. La paciente lleva cuatro semanas de evolución.

**Descarte de distractores:**
- **A):** La persistencia actual ya cumple el criterio de referencia.
- **B):** La presencia de una úlcera activa justifica estudiar el reflujo.
- **D):** Sin signos de infección no se requiere ese tratamiento para solicitar valoración.

### enarm_volseis_c031_r2 (estudio_inicial · facil)

**¿Qué estudio confirma y cartografía el reflujo antes de intervenir?**

- **A)** Angiotomografía arterial
- **B)** Nueva medición aislada del índice tobillo-brazo
- **C)** Linfogammagrafía
- ✅ **D)** Ultrasonido dúplex venoso

**Explicación:** El dúplex permite documentar el sentido del flujo, localizar segmentos incompetentes y planear la intervención en el sistema superficial.

**Descarte de distractores:**
- **A):** Define anatomía arterial y no caracteriza el reflujo valvular venoso.
- **B):** Ayuda a evaluar perfusión arterial, sin identificar la vena incompetente.
- **C):** Estudia drenaje linfático y se reserva para preguntas diagnósticas diferentes.

### enarm_volseis_c031_r3 (tratamiento · dificil)

**Se demuestra reflujo troncular de la safena mayor y la anatomía admite todas las opciones. ¿Qué intervención prioriza NICE CG168?**

- **A)** Escleroterapia con espuma guiada por ultrasonido
- **B)** Ligadura y extracción quirúrgica de la safena
- **C)** Compresión indefinida como única intervención
- ✅ **D)** Ablación endotérmica endovenosa

**Explicación:** El algoritmo ofrece primero ablación por radiofrecuencia o láser endovenoso. La selección depende también de la anatomía, los recursos y las preferencias de la paciente.

**Descarte de distractores:**
- **A):** Es la siguiente opción si la ablación endotérmica resulta inadecuada.
- **B):** Se plantea si las alternativas endovenosas anteriores son inadecuadas.
- **C):** La compresión ayuda a tratar la úlcera, pero aquí es factible tratar también el reflujo.

## 32. enarm_volseis_c032 — Herida punzante contaminada durante trabajo de campo

**Troncal:** cx · **Idioma:** es · **GPC:** CDC, Clinical Guidance for Wound Management to Prevent Tetanus (2026) · **NOM:** — · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, salud_publica

[www.cdc.gov](https://www.cdc.gov/tetanus/hcp/clinical-guidance/)

> Trabajador agrícola de 41 años con herida profunda por un clavo cubierto de tierra. Desconoce su historial de vacunación antitetánica y no hay registros disponibles. Está estable, sin fiebre ni datos de infección. Se irriga la herida, se retiran los restos de tierra y se valora la necesidad de desbridamiento.

### enarm_volseis_c032_r1 (prevencion · facil)

**¿Qué profilaxis antitetánica corresponde hoy según los CDC?**

- **A)** Vacuna con toxoide tetánico únicamente
- ✅ **B)** Vacuna con toxoide tetánico e inmunoglobulina antitetánica
- **C)** Inmunoglobulina antitetánica únicamente
- **D)** Antibiótico oral como única profilaxis antitetánica

**Explicación:** La punción con tierra es una herida de riesgo. Con esquema desconocido se aporta protección pasiva inmediata y se inicia o completa la vacunación para protección duradera.

**Descarte de distractores:**
- **A):** El historial desconocido y la contaminación también justifican inmunoglobulina.
- **C):** Proporciona protección transitoria sin inducir memoria inmunitaria.
- **D):** Los antibióticos no se indican para prevenir tétanos tras una herida.

### enarm_volseis_c032_r2 (fisiopatologia · media)

**¿Qué función cumple la inmunoglobulina en esta situación?**

- ✅ **A)** Neutralizar la toxina libre en circulación
- **B)** Eliminar las esporas presentes en la herida
- **C)** Inducir memoria inmunitaria durante años
- **D)** Desplazar la toxina ya fijada al tejido nervioso

**Explicación:** Los anticuerpos administrados proporcionan defensa pasiva frente a toxina libre. Una vez unida a las terminaciones nerviosas, la toxina ya no puede ser neutralizada por la inmunoglobulina.

**Descarte de distractores:**
- **B):** La limpieza y el desbridamiento reducen material contaminante y tejido desvitalizado.
- **C):** La memoria depende de la vacunación activa con toxoide.
- **D):** La inmunoglobulina no revierte la fijación neuronal.

### enarm_volseis_c032_r3 (prevencion · dificil)

**En otro trabajador inmunocompetente con una herida idéntica, se documenta esquema primario completo y última dosis hace seis años. ¿Qué requiere?**

- **A)** Ninguna intervención hasta cumplir diez años
- **B)** Inmunoglobulina sin refuerzo vacunal
- **C)** Reiniciar toda la serie y dar inmunoglobulina
- ✅ **D)** Solo refuerzo con toxoide

**Explicación:** En una herida sucia se indica refuerzo si han pasado cinco años o más desde la última dosis. El esquema completo y la inmunocompetencia hacen innecesaria la inmunoglobulina.

**Descarte de distractores:**
- **A):** El umbral de diez años corresponde a heridas limpias y menores.
- **B):** El esquema completo evita la indicación habitual de inmunoglobulina, pero ya corresponde el refuerzo.
- **C):** Se conserva la validez de las dosis documentadas.

[← Volver al índice](LEEME.md)
