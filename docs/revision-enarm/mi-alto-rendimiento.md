# Medicina Interna — Alto Rendimiento ENARM

**Módulo:** mi · **Estado:** Borrador · **Archivo:** `apps/enarm/data/mi-alto-rendimiento.json` · **Casos:** 25 · **Reactivos:** 78 · **F/M/D:** 27/33/18 · **Inglés:** 0

[← Volver al índice](LEEME.md)

## 1. enarm_mi_c001 — Cardiología · Síndromes coronarios agudos

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS: Diagnóstico y tratamiento del infarto agudo de miocardio con elevación del segmento ST (año POR PRECISAR) · ESC 2023 Síndromes coronarios agudos · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Hombre de 58 años con diabetes tipo 2, hipertensión y tabaquismo activo. Acude a un hospital general sin sala de hemodinamia por dolor torácico opresivo de 2 horas de evolución, con diaforesis y náusea. TA 92/60 mmHg, FC 54 lpm, SpO2 95 %, campos pulmonares limpios e ingurgitación yugular. ECG: elevación del ST de 2 mm en DII, DIII y aVF, con elevación del ST en V4R. El traslado a un centro con angioplastia tardaría más de 120 minutos.

### enarm_mi_c001_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico más probable?**

- **A)** Angina inestable
- **B)** Pericarditis aguda
- ✅ **C)** Infarto con elevación del ST inferior con extensión a ventrículo derecho
- **D)** Disección aórtica tipo A

**Explicación:** Dolor isquémico con elevación del ST en derivaciones inferiores (DII, DIII, aVF) define un IAMCEST inferior; la elevación en V4R, la hipotensión con pulmones limpios e ingurgitación yugular sugieren infarto del ventrículo derecho (oclusión proximal de la coronaria derecha).

**Descarte de distractores:**
- **A):** La angina inestable no produce elevación persistente del ST.
- **B):** La pericarditis da elevación difusa y cóncava del ST con descenso del PR, no un patrón territorial inferior con imagen especular.
- **D):** La disección tipo A da dolor desgarrante irradiado a espalda y asimetría de pulsos; puede afectar la coronaria derecha, pero el cuadro descrito es típico de IAMCEST.

### enarm_mi_c001_r2 (tratamiento · media)

**Sin contraindicaciones, ¿cuál es la estrategia de reperfusión indicada en este hospital?**

- ✅ **A)** Fibrinólisis inmediata (meta: dentro de los 10 minutos del diagnóstico) y traslado posterior a un centro con angioplastia
- **B)** Esperar el traslado para angioplastia primaria aunque tarde más de 120 minutos
- **C)** Heparina sola y repetir troponinas en 6 horas
- **D)** Nitroglicerina y morfina intravenosas como tratamiento definitivo

**Explicación:** Cuando la angioplastia primaria no puede realizarse en menos de 120 minutos desde el diagnóstico, se indica fibrinólisis (p. ej., tenecteplasa) si no hay contraindicaciones y el dolor tiene menos de 12 h, seguida de traslado para coronariografía (estrategia farmacoinvasiva).

**Descarte de distractores:**
- **B):** Esperar más de 120 minutos para angioplastia pierde miocardio; en ese escenario la fibrinólisis es superior.
- **C):** En IAMCEST no se esperan troponinas: el diagnóstico es por clínica y ECG, y la heparina sola no reperfunde.
- **D):** Nitroglicerina y morfina son sintomáticos, no reperfunden; además los nitratos están contraindicados en infarto de VD.

### enarm_mi_c001_r3 (complicacion · dificil)

**Respecto a la hipotensión de este paciente, ¿cuál es la medida más adecuada?**

- **A)** Nitroglicerina sublingual para aliviar el dolor
- **B)** Furosemida intravenosa por la ingurgitación yugular
- **C)** Morfina a dosis altas
- ✅ **D)** Carga cuidadosa de cristaloide (p. ej., 250–500 mL de solución salina) evitando nitratos y diuréticos

**Explicación:** El infarto del VD es dependiente de precarga: se trata con volumen cauteloso y se evitan nitratos, diuréticos y opioides a dosis altas, que reducen la precarga y empeoran la hipotensión. La bradicardia puede requerir atropina o marcapaso si hay bloqueo AV.

**Descarte de distractores:**
- **A):** Los nitratos reducen la precarga y pueden causar hipotensión grave en infarto del VD.
- **B):** La ingurgitación yugular aquí refleja falla del VD, no sobrecarga de volumen; el diurético agrava la hipotensión.
- **C):** La morfina produce venodilatación e hipotensión; no corrige el problema de precarga.

## 2. enarm_mi_c002 — Endocrinología · Crisis hiperglucémicas

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS: Diagnóstico y tratamiento de la cetoacidosis diabética (año POR PRECISAR) · ADA 2009 Hyperglycemic Crises · Consenso ADA/EASD/JBDS 2024 · **NOM:** NOM-015-SSA2-2010 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Mujer de 24 años con diabetes tipo 1 que suspendió su insulina hace 3 días por vómito. Refiere poliuria, polidipsia y dolor abdominal difuso. Está somnolienta, con respiración profunda y rápida y aliento afrutado. TA 100/62 mmHg, FC 118 lpm. Glucosa 486 mg/dL, pH 7.12, HCO3 12 mEq/L, brecha aniónica 24, cetonas séricas positivas, Na 131 mEq/L, K 4.1 mEq/L, creatinina 1.3 mg/dL.

### enarm_mi_c002_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico?**

- **A)** Estado hiperglucémico hiperosmolar
- ✅ **B)** Cetoacidosis diabética moderada
- **C)** Acidosis láctica por metformina
- **D)** Cetoacidosis alcohólica

**Explicación:** Hiperglucemia, acidosis metabólica con brecha aniónica elevada y cetonemia definen cetoacidosis diabética. Con pH 7.00–7.24 y bicarbonato 10–15 se clasifica como moderada (grave: pH < 7.00, HCO3 < 10 o estupor/coma).

**Descarte de distractores:**
- **A):** El estado hiperosmolar cursa con glucosa habitualmente ≥ 600 mg/dL, osmolalidad efectiva > 300 mOsm/kg (total > 320) y sin acidosis ni cetosis importantes.
- **C):** No toma metformina (es DM1) y la cetonemia positiva orienta a cetoacidosis.
- **D):** La cetoacidosis alcohólica ocurre con glucosa normal o baja en contexto de consumo de alcohol.

### enarm_mi_c002_r2 (tratamiento · media)

**¿Cuál es la primera intervención terapéutica?**

- **A)** Bolo de insulina rápida antes de iniciar líquidos
- **B)** Bicarbonato de sodio intravenoso
- ✅ **C)** Solución salina 0.9 % a 15–20 mL/kg en la primera hora
- **D)** Solución glucosada al 5 % a 100 mL/h

**Explicación:** La prioridad es restituir el volumen con cristaloide isotónico: 15–20 mL/kg (≈ 1–1.5 L en el adulto) en la primera hora, con solución salina 0.9 % o cristaloide balanceado, ajustado al estado cardiovascular. La insulina en infusión se inicia después de confirmar potasio ≥ 3.5 mEq/L (consenso ADA/EASD/JBDS 2024).

**Descarte de distractores:**
- **A):** Iniciar insulina antes de líquidos puede causar hipotensión e hipopotasemia por desplazamiento intracelular de glucosa, agua y potasio.
- **B):** El bicarbonato solo se considera con pH < 7.0 (según guía) y no es la primera medida.
- **D):** La glucosa al 5 % se agrega cuando la glucemia baja a ~200–250 mg/dL, no al inicio.

### enarm_mi_c002_r3 (tratamiento · dificil)

**Antes de iniciar la infusión de insulina, ¿qué valor es indispensable confirmar?**

- ✅ **A)** Potasio sérico ≥ 3.5 mEq/L
- **B)** pH arterial mayor de 7.20
- **C)** Glucosa menor de 250 mg/dL
- **D)** Sodio sérico normal

**Explicación:** La insulina mete potasio a la célula; si el K es < 3.5 mEq/L se repone primero y se difiere la insulina para evitar arritmias graves; con K ≥ 3.5 se inicia la insulina y se agrega potasio a las soluciones mientras el K no esté alto (consenso ADA/EASD/JBDS 2024; límite superior POR PRECISAR). La guía ADA 2009 usaba 3.3 mEq/L; el corte a enseñar es 3.5.

**Descarte de distractores:**
- **B):** La insulina se inicia precisamente para corregir la acidosis; no se espera a que mejore el pH.
- **C):** La insulina se necesita con glucosa alta; esperar a que baje no tiene sentido.
- **D):** La hiponatremia aquí es dilucional por hiperglucemia (se corrige el sodio); no condiciona el inicio de insulina.

### enarm_mi_c002_r4 (complicacion · dificil)

**A las 6 horas: glucosa 230 mg/dL, pH 7.24, HCO3 14 mEq/L, brecha aniónica 16. ¿Cuál es el siguiente paso?**

- **A)** Suspender la infusión de insulina
- **B)** Cambiar de inmediato a insulina subcutánea y dar de alta de urgencias
- **C)** Administrar bicarbonato
- ✅ **D)** Agregar dextrosa al 5 % y continuar la infusión de insulina hasta resolver la cetoacidosis

**Explicación:** Cuando la glucosa baja a ~250 mg/dL se agrega dextrosa para evitar hipoglucemia y se mantiene la insulina hasta cerrar la brecha aniónica (resolución según el consenso 2024: cetonemia < 0.6 mmol/L y pH venoso ≥ 7.3 o HCO3 ≥ 18). La transición a subcutánea se hace con traslape de 1–2 h.

**Descarte de distractores:**
- **A):** Suspender la insulina con acidosis persistente reactiva la cetogénesis.
- **B):** Aún no hay criterios de resolución; cambiar sin traslape provoca recaída.
- **C):** Con pH 7.24 el bicarbonato no está indicado.

## 3. enarm_mi_c003 — Infectología · Tuberculosis pulmonar

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS: Diagnóstico y tratamiento de casos nuevos de tuberculosis pulmonar (año POR PRECISAR) · OMS Consolidated guidelines on tuberculosis · **NOM:** NOM-006-SSA2-2013 · NOM-017-SSA2-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom, salud_publica

> Hombre de 45 años, jornalero, con diabetes tipo 2 mal controlada. Refiere tos productiva de 5 semanas, expectoración con estrías de sangre, fiebre vespertina, sudoración nocturna y pérdida de 6 kg. Vive con su esposa y tres hijos, el menor de 3 años. Radiografía de tórax: infiltrado con cavitación en el lóbulo superior derecho.

### enarm_mi_c003_r1 (estudio_inicial · facil)

**¿Cuál es el estudio inicial indicado para confirmar el diagnóstico?**

- **A)** Prueba cutánea de tuberculina (PPD)
- ✅ **B)** Baciloscopia seriada de expectoración (tres muestras), con cultivo y prueba molecular cuando esté disponible
- **C)** Tomografía de tórax de alta resolución
- **D)** Broncoscopia con biopsia transbronquial

**Explicación:** En todo sintomático respiratorio (tos con flema ≥ 2 semanas) la NOM-006 indica baciloscopia en serie de tres muestras; el cultivo y las pruebas moleculares (p. ej., Xpert MTB/RIF) aumentan la sensibilidad y detectan resistencia a rifampicina, prioritarias en personas con diabetes.

**Descarte de distractores:**
- **A):** El PPD indica infección (incluida la latente), no enfermedad activa, y puede ser falso negativo en diabetes descompensada.
- **C):** La tomografía no confirma el diagnóstico microbiológico.
- **D):** La broncoscopia es invasiva y se reserva cuando las muestras de expectoración son negativas o no se obtienen.

### enarm_mi_c003_r2 (tratamiento · facil)

**La baciloscopia es positiva (sensible a rifampicina). ¿Cuál es el tratamiento indicado?**

- **A)** Isoniazida sola por 9 meses
- **B)** Isoniazida y rifampicina por 2 meses
- ✅ **C)** Tratamiento estrictamente supervisado: fase intensiva con isoniazida, rifampicina, pirazinamida y etambutol, seguida de fase de sostén con isoniazida y rifampicina (6 meses en total)
- **D)** Levofloxacino por 14 días

**Explicación:** El caso nuevo de TB pulmonar sensible se trata con el esquema primario acortado supervisado (TAES): 2 meses HRZE + 4 meses HR. El número exacto de dosis y la periodicidad de la fase de sostén siguen la NOM-006 vigente (POR PRECISAR la versión que use el médico).

**Descarte de distractores:**
- **A):** La monoterapia con isoniazida es para infección latente; en enfermedad activa genera resistencia.
- **B):** Dos fármacos por 2 meses es insuficiente en número de fármacos y en duración.
- **D):** Las fluoroquinolonas solas no tratan TB y favorecen resistencia; se reservan para esquemas de TB farmacorresistente.

### enarm_mi_c003_r3 (complicacion · dificil)

**En la semana 5 presenta náusea, ictericia y ALT 6 veces el límite superior normal. ¿Cuál es la conducta?**

- ✅ **A)** Suspender los fármacos hepatotóxicos (isoniazida, rifampicina, pirazinamida) y planear su reintroducción escalonada cuando normalicen las pruebas
- **B)** Continuar el esquema y agregar silimarina
- **C)** Duplicar la dosis de rifampicina
- **D)** Pasar de inmediato a la fase de sostén

**Explicación:** La hepatotoxicidad por antifímicos (ALT > 3 veces con síntomas o > 5 veces sin síntomas, o ictericia) obliga a suspender H, R y Z; al normalizarse se reintroducen uno por uno con vigilancia. Mientras tanto puede usarse un esquema no hepatotóxico si el paciente está grave (decisión del especialista).

**Descarte de distractores:**
- **B):** Continuar con hepatitis tóxica sintomática arriesga insuficiencia hepática; la silimarina no está respaldada.
- **C):** Aumentar rifampicina incrementa la toxicidad.
- **D):** Saltarse la fase intensiva compromete la curación y no resuelve la toxicidad (H y R siguen en la fase de sostén).

### enarm_mi_c003_r4 (salud_publica · media)

**¿Qué acción de salud pública corresponde con su familia?**

- **A)** Aislamiento domiciliario de toda la familia por 6 meses sin estudiarlos
- **B)** Aplicar BCG a los contactos adultos
- **C)** Dar isoniazida a todos los contactos sin evaluarlos
- ✅ **D)** Notificar el caso y estudiar a los contactos; descartar TB activa y dar terapia preventiva al menor de 5 años

**Explicación:** La NOM-006 y la NOM-017 obligan a notificar el caso y a estudiar a los contactos. A los contactos menores de 5 años, de 5 a 14 años sin BCG y a personas con VIH se les da terapia preventiva con isoniazida tras descartar enfermedad activa.

**Descarte de distractores:**
- **A):** El aislamiento prolongado no sustituye al estudio de contactos; el contagio disminuye rápido con tratamiento efectivo.
- **B):** La BCG protege contra formas graves en niños; no está indicada en contactos adultos.
- **C):** Dar isoniazida sin descartar TB activa equivale a monoterapia y genera resistencia.

## 4. enarm_mi_c004 — Gastroenterología · Cirrosis y sus complicaciones

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS: Diagnóstico y tratamiento de la peritonitis bacteriana espontánea (año POR PRECISAR) · AASLD 2021 Ascites, SBP and HRS · EASL 2018 Decompensated cirrhosis · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Hombre de 52 años con cirrosis por alcohol, Child-Pugh C, con ascitis. Acude por fiebre de 38.2 °C, dolor abdominal difuso y confusión leve desde hace 2 días. TA 104/66 mmHg, FC 102 lpm. Abdomen con ascitis a tensión moderada, sin rebote franco. Creatinina 1.4 mg/dL, bilirrubina total 3.8 mg/dL.

### enarm_mi_c004_r1 (estudio_inicial · facil)

**¿Cuál es el estudio que debe realizarse de inmediato?**

- **A)** Ultrasonido abdominal
- **B)** Tomografía de abdomen contrastada
- ✅ **C)** Paracentesis diagnóstica con cuenta de neutrófilos (PMN) y cultivo en frascos de hemocultivo
- **D)** Solo hemocultivos y esperar respuesta

**Explicación:** Todo paciente cirrótico con ascitis que se hospitaliza o presenta fiebre, dolor, encefalopatía o falla renal requiere paracentesis diagnóstica inmediata. El diagnóstico se basa en PMN ≥ 250/mm³ en líquido de ascitis.

**Descarte de distractores:**
- **A):** El ultrasonido confirma ascitis pero no diagnostica infección.
- **B):** La tomografía no diagnostica PBE y el contraste es riesgoso con creatinina elevada.
- **D):** Los hemocultivos son complementarios; retrasar la paracentesis retrasa el tratamiento.

### enarm_mi_c004_r2 (diagnostico · media)

**El líquido de ascitis muestra 420 PMN/mm³, proteínas 0.9 g/dL y glucosa normal. ¿Cuál es el diagnóstico?**

- **A)** Peritonitis bacteriana secundaria por perforación
- ✅ **B)** Peritonitis bacteriana espontánea
- **C)** Síndrome hepatorrenal
- **D)** Ascitis de origen cardiaco

**Explicación:** PMN ≥ 250/mm³ sin fuente intraabdominal quirúrgica corresponde a PBE. La secundaria se sospecha con PMN muy altos, glucosa < 50 mg/dL, proteínas > 1 g/dL, DHL alta o flora polimicrobiana.

**Descarte de distractores:**
- **A):** La peritonitis secundaria tiene criterios de Runyon (glucosa baja, proteínas > 1 g/dL, DHL alta) que no se cumplen.
- **C):** El síndrome hepatorrenal es una falla renal funcional; no explica neutrófilos altos en ascitis y puede ser consecuencia de la PBE.
- **D):** La ascitis cardiaca tiene proteínas altas (> 2.5 g/dL) y no neutrofilia.

### enarm_mi_c004_r3 (tratamiento · media)

**¿Cuál es el tratamiento de elección?**

- **A)** Paracentesis evacuadora de gran volumen sin albúmina
- **B)** Neomicina oral
- **C)** Metronidazol intravenoso solo
- ✅ **D)** Cefalosporina de tercera generación IV (cefotaxima o ceftriaxona) más albúmina 1.5 g/kg el día 1 y 1 g/kg el día 3

**Explicación:** La cefalosporina de tercera generación cubre enterobacterias (causa habitual). La albúmina reduce el riesgo de síndrome hepatorrenal y la mortalidad, en especial si creatinina > 1 mg/dL o bilirrubina > 4 mg/dL (algunos protocolos limitan a 150 g el día 1 y 100 g el día 3: POR PRECISAR). En infección nosocomial o con resistencia local se amplía la cobertura.

**Descarte de distractores:**
- **A):** La paracentesis de gran volumen sin albúmina favorece disfunción circulatoria y falla renal; no trata la infección.
- **B):** La neomicina es para encefalopatía y no trata la PBE.
- **C):** El metronidazol no cubre enterobacterias gramnegativas aerobias, causa principal de PBE.

### enarm_mi_c004_r4 (prevencion · media)

**Tras resolverse el episodio, ¿qué medida reduce la recurrencia?**

- ✅ **A)** Profilaxis antibiótica secundaria a largo plazo (p. ej., norfloxacino, o ciprofloxacino o TMP-SMX según disponibilidad)
- **B)** Inhibidor de bomba de protones a largo plazo
- **C)** Restricción estricta de proteínas
- **D)** Lactulosa como única medida

**Explicación:** Después de un episodio de PBE la recurrencia anual es alta; se indica profilaxis secundaria continua y valorar trasplante hepático. Los IBP se usan solo con indicación precisa porque aumentan el riesgo de PBE.

**Descarte de distractores:**
- **B):** Los IBP crónicos se asocian a mayor riesgo de PBE.
- **C):** La restricción proteica estricta empeora la desnutrición y no previene infección.
- **D):** La lactulosa previene encefalopatía, no PBE.

## 5. enarm_mi_c005 — Endocrinología · Diabetes tipo 2

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS: Diagnóstico y tratamiento farmacológico de la diabetes mellitus tipo 2 en el primer nivel de atención (año POR PRECISAR) · ADA Standards of Care in Diabetes 2025 · **NOM:** NOM-015-SSA2-2010 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** gpc_nom

> Mujer de 46 años con obesidad (IMC 33 kg/m²) y madre con diabetes. Asintomática; acude a revisión laboral. Exploración: acantosis nigricans en cuello, TA 128/82 mmHg. Glucosa en ayuno 134 mg/dL; se repite otro día: 138 mg/dL. HbA1c 7.4 %. Creatinina normal, TFGe 85 mL/min/1.73 m².

### enarm_mi_c005_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico?**

- ✅ **A)** Diabetes mellitus tipo 2
- **B)** Prediabetes (glucosa anormal en ayuno)
- **C)** Diabetes autoinmune latente del adulto confirmada
- **D)** Intolerancia a la glucosa

**Explicación:** Dos glucemias en ayuno ≥ 126 mg/dL en días distintos (o HbA1c ≥ 6.5 %) confirman diabetes; el fenotipo (obesidad, acantosis, antecedente familiar) orienta a tipo 2.

**Descarte de distractores:**
- **B):** La glucosa anormal en ayuno es 100–125 mg/dL; aquí ambas cifras son ≥ 126.
- **C):** LADA requiere anticuerpos (anti-GAD) y suele presentarse en personas sin obesidad; no hay datos que la apoyen.
- **D):** La intolerancia a la glucosa se define con la curva de tolerancia (140–199 mg/dL a las 2 h), no con glucosa en ayuno.

### enarm_mi_c005_r2 (tratamiento · facil)

**¿Cuál es el tratamiento farmacológico inicial de elección, junto con cambios en el estilo de vida?**

- **A)** Insulina basal
- **B)** Glibenclamida
- ✅ **C)** Metformina, con titulación gradual de la dosis
- **D)** Pioglitazona

**Explicación:** La metformina es el fármaco inicial en DM2 sin contraindicación (TFGe ≥ 30; ajustar si 30–44). Se inicia a dosis baja con alimentos y se titula para mejorar la tolerancia. Con enfermedad cardiovascular, renal o insuficiencia cardiaca se agregan iSGLT2 o arGLP-1 por su beneficio cardiorrenal, independientemente de la HbA1c.

**Descarte de distractores:**
- **A):** La insulina de inicio se reserva para HbA1c muy alta (> 10 %), síntomas catabólicos o descompensación.
- **B):** Las sulfonilureas causan hipoglucemia y aumento de peso; no son primera elección.
- **D):** La pioglitazona causa retención de líquidos y aumento de peso; no es de primera línea.

### enarm_mi_c005_r3 (prevencion · media)

**¿Qué estudios de detección de complicaciones deben solicitarse desde el diagnóstico?**

- **A)** Ninguno: la retinopatía se busca hasta 5 años después del diagnóstico
- ✅ **B)** Revisión de fondo de ojo y relación albúmina/creatinina en orina, con exploración de pies
- **C)** Ecocardiograma anual
- **D)** Electromiografía anual de miembros inferiores

**Explicación:** En DM2 las complicaciones pueden existir al diagnóstico: se pide fondo de ojo, albuminuria (relación albúmina/creatinina) con TFGe y exploración de pies (monofilamento, pulsos) desde el inicio y luego al menos cada año.

**Descarte de distractores:**
- **A):** El margen de 5 años aplica a DM1; en DM2 la búsqueda es al diagnóstico.
- **C):** El ecocardiograma no es tamizaje rutinario en diabetes asintomática.
- **D):** La neuropatía se tamiza clínicamente (monofilamento, vibración); la electromiografía no es rutina.

## 6. enarm_mi_c006 — Cardiología · Fibrilación auricular y anticoagulación

**Troncal:** mi · **Idioma:** es · **GPC:** ESC Guidelines for the management of atrial fibrillation (2024) · GPC IMSS fibrilación auricular (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Mujer de 72 años con hipertensión arterial y diabetes tipo 2 en control, sin enfermedad valvular ni prótesis mecánica. Acude a consulta externa por palpitaciones intermitentes de 2 meses de evolución. TA 132/78 mmHg, FC 86 lpm irregular, creatinina 0.9 mg/dL (TFG 64 mL/min/1.73 m²). El electrocardiograma muestra ritmo irregular sin ondas P y complejos QRS estrechos.

### enarm_mi_c006_r1 (diagnostico · facil)

**Con los criterios vigentes (ESC 2024), ¿qué escala y puntaje guían la indicación de anticoagulación oral en esta paciente?**

- **A)** Escala de Wells para trombosis
- ✅ **B)** Escala CHA2DS2-VA (sin asignar punto por sexo femenino): 3 puntos
- **C)** Escala de CHA2DS2-VASc sumando 1 punto por sexo femenino: 5 puntos
- **D)** Escala HAS-BLED como criterio único para contraindicar anticoagulación

**Explicación:** La guía ESC 2024 adopta CHA2DS2-VA eliminando el sexo como factor de riesgo: edad 65–74 años (+1), hipertensión (+1) y diabetes (+1) suman 3 puntos; un puntaje ≥ 2 indica anticoagulación oral.

**Descarte de distractores:**
- **A):** La escala de Wells evalúa probabilidad clínica de tromboembolia venosa, no riesgo embólico en fibrilación auricular.
- **C):** La guía ESC 2024 retiró la categoría de sexo femenino (Sc) del puntaje de riesgo embólico.
- **D):** HAS-BLED identifica factores modificables de riesgo hemorrágico; un puntaje alto no prohíbe por sí solo anticoagular.

### enarm_mi_c006_r2 (tratamiento · media)

**Con indicación clara de anticoagulación oral y sin estenosis mitral ni prótesis mecánica, ¿qué fármaco es de primera elección?**

- **A)** Ácido acetilsalicílico 100 mg cada 24 h como monoterapia
- **B)** Clopidogrel 75 mg cada 24 h combinado con ácido acetilsalicílico
- ✅ **C)** Anticoagulante oral directo (por ejemplo, apixabán o rivaroxabán) sobre antagonista de vitamina K
- **D)** Enoxaparina profiláctica subcutánea a largo plazo

**Explicación:** En fibrilación auricular no valvular con indicación de tromboprofilaxis, los anticoagulantes orales directos (apixabán, rivaroxabán, dabigatrán o edoxabán) se prefieren sobre los antagonistas de vitamina K por menor riesgo de hemorragia intracraneal (ESC 2024).

**Descarte de distractores:**
- **A):** La antiagregación sola es insuficiente para prevenir evento vascular cerebral cardioembólico en fibrilación auricular.
- **B):** La doble antiagregación aumenta el sangrado con menor protección embólica que la anticoagulación oral.
- **D):** La heparina subcutánea profiláctica no sustituye la anticoagulación crónica en fibrilación auricular.

### enarm_mi_c006_r3 (complicacion · dificil)

**Si la paciente tuviera además estenosis mitral reumática moderada a grave, ¿qué anticoagulante estaría indicado?**

- **A)** Rivaroxabán en dosis ajustada a función renal
- **B)** Apixabán a dosis baja (2.5 mg cada 12 h)
- **C)** Ácido acetilsalicílico más clopidogrel
- ✅ **D)** Antagonista de vitamina K (warfarina o acenocumarol) con meta de INR 2.0–3.0

**Explicación:** Los anticoagulantes orales directos están contraindicados en fibrilación auricular asociada a estenosis mitral moderada a grave o prótesis valvular mecánica; en esos escenarios el tratamiento obligado es antagonista de vitamina K (ESC 2024).

**Descarte de distractores:**
- **A):** Rivaroxabán está contraindicado en estenosis mitral moderada a grave por mayor tasa de eventos embólicos y hemorrágicos.
- **B):** Apixabán tampoco está indicado en valvulopatía mitral reumática significativa ni en prótesis mecánicas.
- **C):** La terapia antiagregante no previene tromboembolia en estenosis mitral con fibrilación auricular.

## 7. enarm_mi_c007 — Neumología · Tromboembolia pulmonar aguda

**Troncal:** mi · **Idioma:** es · **GPC:** ESC Guidelines for the diagnosis and management of acute pulmonary embolism (2019) · GPC IMSS enfermedad tromboembólica venosa (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Hombre de 52 años, previamente sano, con cirugía ortopédica de rodilla hace 10 días. Acude por disnea súbita y dolor torácico pleurítico. TA 122/76 mmHg, FC 98 lpm, FR 22 rpm, temperatura 36.8 °C, SpO2 91 % al aire ambiente (puntaje sPESI = 0). Ecocardiograma en urgencias: dilatación y disfunción del ventrículo derecho; troponina I sérica elevada.

### enarm_mi_c007_r1 (diagnostico · facil)

**Con estabilidad hemodinámica y sPESI 0, pero con disfunción del ventrículo derecho y troponina elevada, ¿cómo se clasifica el riesgo de mortalidad temprana según ESC 2019?**

- ✅ **A)** Riesgo intermedio-alto (vigilancia estrecha y trombólisis de rescate si se deteriora)
- **B)** Riesgo bajo por tener puntaje sPESI igual a 0
- **C)** Riesgo alto por presentar disfunción ventricular derecha
- **D)** Riesgo intermedio-bajo con manejo ambulatorio inmediato

**Explicación:** Según la guía ESC 2019 (nota de la tabla 8; estudio PEITHO), un paciente normotenso con sPESI 0 que presenta simultáneamente disfunción del ventrículo derecho y elevación de troponina se clasifica y maneja como riesgo intermedio-alto, no como riesgo bajo.

**Descarte de distractores:**
- **B):** Aunque el sPESI sea 0, la coexistencia de sobrecarga del ventrículo derecho y daño miocárdico por troponina eleva el riesgo.
- **C):** El riesgo alto se define por inestabilidad hemodinámica (choque, PAS < 90 mmHg o paro cardiorrespiratorio), ausente aquí.
- **D):** El riesgo intermedio-bajo ocurre cuando solo uno o ninguno de los dos marcadores (VD o troponina) es positivo.

### enarm_mi_c007_r2 (estandar_oro · media)

**Con probabilidad clínica intermedia-alta y paciente estable, ¿cuál es el estudio confirmatorio de elección?**

- **A)** Dímero D aislado para confirmar el diagnóstico
- **B)** Radiografía simple de tórax como prueba definitiva
- **C)** Gammagrafía pulmonar sin disponibilidad previa en paciente estable
- ✅ **D)** Angiotomografía pulmonar (angio-TC de tórax)

**Explicación:** En pacientes hemodinámicamente estables con sospecha clínica alta o dímero D positivo, la angiotomografía pulmonar es el estándar diagnóstico de primera línea porque visualiza directamente el trombo en arterias pulmonares (ESC 2019).

**Descarte de distractores:**
- **A):** El dímero D tiene alto valor predictivo negativo en probabilidad baja o intermedia, pero no confirma el diagnóstico.
- **B):** La radiografía de tórax suele ser normal o mostrar signos inespecíficos; sirve para descartar diagnósticos diferenciales.
- **C):** La gammagrafía V/Q se reserva principalmente cuando hay contraindicación a medio de contraste yodado o radiación.

### enarm_mi_c007_r3 (tratamiento · dificil)

**Confirmada la tromboembolia pulmonar de riesgo intermedio-alto, ¿cuál es la conducta terapéutica recomendada?**

- **A)** Alta hospitalaria temprana con anticoagulante oral en domicilio
- **B)** Trombólisis sistémica inmediata con alteplasa en todos los casos
- ✅ **C)** Anticoagulación parenteral o directa inmediata, monitorización estrecha y trombólisis de rescate solo ante deterioro hemodinámico
- **D)** Colocación rutinaria de filtro de vena cava inferior como tratamiento único

**Explicación:** En riesgo intermedio-alto se inicia anticoagulación inmediata con vigilancia hospitalaria estrecha; la trombólisis sistémica de rutina aumenta hemorragia intracraneal (estudio PEITHO), por lo que se reserva como rescate si aparece hipotensión o choque.

**Descarte de distractores:**
- **A):** El alta ambulatoria se restringe a pacientes de riesgo bajo sin disfunción ventricular derecha ni troponina positiva.
- **B):** La trombólisis de rutina en normotensos eleva el riesgo de sangrado mayor sin beneficio neto sobre mortalidad.
- **D):** El filtro de vena cava se indica ante contraindicación absoluta a anticoagulación o recurrencia a pesar de anticoagulación adecuada.

## 8. enarm_mi_c008 — Nefrología · Hiperkalemia y lesión renal aguda

**Troncal:** mi · **Idioma:** es · **GPC:** UK Kidney Association Clinical Practice Guideline: Management of Hyperkalaemia in Adults (2023, act. jul 2026) · GPC IMSS lesión renal aguda (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Hombre de 68 años con enfermedad renal crónica estadio 4, hipertensión en tratamiento con enalapril y espironolactona. Acude a urgencias por debilidad muscular progresiva en extremidades inferiores. TA 128/76 mmHg, FC 52 lpm. Potasio sérico 6.9 mEq/L, creatinina 3.8 mg/dL. El electrocardiograma muestra ondas T picudas y simétricas, prolongación del intervalo PR y ensanchamiento inicial del complejo QRS.

### enarm_mi_c008_r1 (diagnostico · facil)

**¿Cómo se clasifica esta alteración hidroelectrolítica?**

- **A)** Hiperkalemia leve sin repercusión clínica
- **B)** Pseudohiperkalemia por hemólisis de la muestra
- ✅ **C)** Hiperkalemia grave con cardiotoxicidad electrocardiográfica
- **D)** Hipokalemia relativa secundaria a acidosis

**Explicación:** Un potasio sérico ≥ 6.5 mEq/L o la presencia de alteraciones electrocardiográficas (ondas T picudas, PR largo, pérdida de onda P, QRS ancho) define hiperkalemia grave con riesgo inminente de arritmia ventricular.

**Descarte de distractores:**
- **A):** La hiperkalemia leve cursa con potasio entre 5.5 y 5.9 mEq/L sin cambios electrocardiográficos.
- **B):** La debilidad muscular y los cambios en el electrocardiograma confirman hiperkalemia verdadera.
- **D):** El potasio medido es 6.9 mEq/L y las alteraciones eléctricas son características de hiperkalemia.

### enarm_mi_c008_r2 (tratamiento · media)

**¿Cuál es la primera medida farmacológica indicada para proteger el miocardio de inmediato?**

- **A)** Poliestireno sulfonato por vía oral exclusivamente
- ✅ **B)** Gluconato de calcio al 10 % 30 mL IV en 10 minutos, seguido de insulina rápida con dextrosa para redistribuir potasio
- **C)** Bicarbonato de sodio IV como estabilizador único de membrana
- **D)** Observación y repetir electrolitos en 6 horas

**Explicación:** Ante hiperkalemia con cambios electrocardiográficos se administra gluconato de calcio al 10 % 30 mL IV en 10 minutos para estabilizar la membrana miocárdica (en pacientes con digoxina se infunde más lento, velocidad POR PRECISAR), seguido de medidas de redistribución (insulina + glucosa, salbutamol) y eliminación (UK Kidney Association 2023).

**Descarte de distractores:**
- **A):** Las resinas o quelantes orales tardan horas y no protegen la membrana cardiaca de forma inmediata.
- **C):** El bicarbonato no estabiliza el potencial de membrana miocárdico ni sustituye al calcio intravenoso.
- **D):** Diferir el tratamiento con QRS ensanchado expone a fibrilación ventricular o asistolia.

### enarm_mi_c008_r3 (complicacion · media)

**En un escenario distinto con potasio sérico de 6.6 mEq/L pero electrocardiograma completamente normal y sin digoxina, ¿cuál es la conducta respecto al calcio intravenoso según UK Kidney Association (act. jul 2026)?**

- ✅ **A)** No se indica gluconato de calcio sin cambios en el ECG; se inician de inmediato medidas de redistribución, eliminación y monitoreo continuo
- **B)** Aplicar gluconato de calcio al 10 % 30 mL en bolo rápido de 30 segundos
- **C)** Indicar calcio oral junto con dieta baja en potasio
- **D)** Administrar sulfato de magnesio como sustituto del calcio

**Explicación:** La guía UK Kidney Association (actualización julio 2026) reserva el gluconato de calcio IV exclusivamente para hiperkalemia con cambios electrocardiográficos; con K ≥ 6.5 mEq/L sin cambios en el ECG se mantienen medidas reductoras de potasio y vigilancia ECG estrecha.

**Descarte de distractores:**
- **B):** Sin cambios electrocardiográficos no se indica calcio intravenoso, y los bolos rápidos de calcio aumentan riesgo arrítmico.
- **C):** El calcio oral no tiene efecto agudo sobre el potencial de acción cardiaco.
- **D):** El sulfato de magnesio no sustituye la estabilización de membrana de la hiperkalemia.

## 9. enarm_mi_c009 — Neurología · Evento vascular cerebral isquémico agudo

**Troncal:** mi · **Idioma:** es · **GPC:** AHA/ASA Guidelines for the Early Management of Patients With Acute Ischemic Stroke (2019) · GPC IMSS enfermedad vascular cerebral isquémica (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias

> Hombre de 64 años, visto completamente sano hace 1 hora y 40 minutos. Inicia de forma súbita con hemiparesia derecha, desviación de la comisura labial y afasia de expresión. TA 168/92 mmHg, FC 84 lpm, glucosa capilar 118 mg/dL, SpO2 97 %. No toma anticoagulantes ni ha tenido cirugías o traumatismos craneales recientes.

### enarm_mi_c009_r1 (estudio_inicial · facil)

**Además de verificar glucemia capilar, ¿cuál es el estudio de imagen prioritario e inmediato al arribo a urgencias?**

- **A)** Resonancia magnética cerebral con espectroscopia
- **B)** Electroencefalograma de urgencia
- **C)** Doppler carotídeo antes de cualquier otra valoración
- ✅ **D)** Tomografía computarizada simple de cráneo sin contraste

**Explicación:** En todo déficit neurológico agudo compatible con evento vascular cerebral se realiza tomografía computarizada simple de cráneo de inmediato (meta puerta-imagen ≤ 20–25 min) para diferenciar isquemia de hemorragia intracraneal y no retrasar la trombólisis (AHA/ASA 2019).

**Descarte de distractores:**
- **A):** La resonancia magnética suele tardar más y no debe retrasar la fibrinólisis si la tomografía simple descarta sangrado.
- **B):** El electroencefalograma evalúa crisis epilépticas, pero no descarta hemorragia parenquimatosa.
- **C):** El Doppler carotídeo es útil para prevención secundaria, no en la decisión aguda de reperfusión.

### enarm_mi_c009_r2 (tratamiento · media)

**La tomografía simple descarta hemorragia intracraneal y el tiempo de evolución desde el último momento sano es de 2 horas. Sin contraindicaciones, ¿qué tratamiento está indicado?**

- **A)** Ácido acetilsalicílico 300 mg y diferir trombólisis hasta las 6 horas
- ✅ **B)** Trombólisis intravenosa con alteplasa (dentro de la ventana ≤ 4.5 horas), manteniendo TA < 185/110 mmHg
- **C)** Reducir la TA de inmediato por debajo de 120/70 mmHg con nitroprusiato
- **D)** Anticoagulación plena con heparina no fraccionada en bolo

**Explicación:** Dentro de las primeras 4.5 horas desde el inicio conocido de los síntomas (sin contraindicaciones y con TA < 185/110 mmHg), la trombólisis IV con alteplasa mejora el pronóstico funcional. El ácido acetilsalicílico se difiere 24 horas si se trombolisa (AHA/ASA 2019).

**Descarte de distractores:**
- **A):** Esperar 6 horas hace perder la ventana estándar de fibrinólisis intravenosa y empeora el desenlace.
- **C):** Descender bruscamente la TA en fase aguda compromete la perfusión de la penumbra isquémica.
- **D):** La heparina IV en fase aguda no sustituye a la fibrinólisis y aumenta el riesgo de transformación hemorrágica.

### enarm_mi_c009_r3 (tratamiento · dificil)

**La angiotomografía simultánea demuestra oclusión proximal del segmento M1 de la arteria cerebral media izquierda con puntaje NIHSS de 16 y ASPECTS de 9. ¿Qué procedimiento complementa al manejo en un centro capacitado?**

- **A)** Craniectomía descompresiva profiláctica inmediata sin reperfusión
- **B)** Repetir alteplasa a mitad de dosis a las 2 horas
- ✅ **C)** Trombectomía mecánica endovascular dentro de las ventanas vigentes (≤ 6 h estándar, hasta 24 h con selección por imagen)
- **D)** Suspender todo intervencionismo por haber recibido trombólisis intravenosa

**Explicación:** Los pacientes elegibles para trombólisis IV deben recibir alteplasa sin esperar, y si presentan oclusión de gran vaso en circulación anterior (ACI distal o M1) con ASPECTS ≥ 6 y NIHSS ≥ 6, se benefician además de trombectomía mecánica (AHA/ASA 2019).

**Descarte de distractores:**
- **A):** La craniectomía se considera ante infarto maligno con edema y deterioro, no como sustituto de la reperfusión.
- **B):** Repetir alteplasa fuera de protocolo conlleva riesgo prohibitivo de hemorragia intracraneal.
- **D):** Haber recibido trombólisis IV no contraindica la trombectomía mecánica; ambos tratamientos son complementarios.

## 10. enarm_mi_c010 — Nefrología · Hiponatremia aguda sintomática

**Troncal:** mi · **Idioma:** es · **GPC:** European Society of Endocrinology Clinical Practice Guideline on diagnosis and treatment of hyponatraemia (2014) · GPC IMSS alteraciones del sodio (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Mujer de 66 años que inició hidroclorotiazida hace 5 días y fue traída a urgencias por somnolencia progresiva, vómito en tres ocasiones y una crisis convulsiva tónico-clónica generalizada de 1 minuto. TA 126/74 mmHg, FC 88 lpm, glucosa 104 mg/dL, sodio sérico 114 mEq/L, potasio 3.6 mEq/L, osmolalidad plasmática 242 mOsm/kg.

### enarm_mi_c010_r1 (diagnostico · facil)

**¿Cómo se clasifica esta alteración del sodio sérico?**

- ✅ **A)** Hiponatremia hipotónica sintomática grave
- **B)** Pseudohiponatremia secundaria a hiperglucemia
- **C)** Hiponatremia hipertónica por tiazida
- **D)** Hiponatremia leve sin urgencia terapéutica

**Explicación:** La osmolalidad plasmática baja (< 275 mOsm/kg) define hiponatremia hipotónica verdadera; con sodio < 125 mEq/L y síntomas neurológicos graves (vómito, somnolencia y convulsiones) se clasifica como sintomática grave (ESE 2014).

**Descarte de distractores:**
- **B):** La glucemia es normal (104 mg/dL) y la osmolalidad plasmática está disminuida, lo que descarta pseudohiponatremia.
- **C):** Las tiazidas causan hiponatremia hipotónica por pérdida de sodio y alteración de dilución urinaria, no hipertónica.
- **D):** La presencia de convulsiones y Na 114 mEq/L constituye una urgencia médica con riesgo de edema cerebral y herniación.

### enarm_mi_c010_r2 (tratamiento · media)

**¿Cuál es la intervención intravenosa inmediata recomendada para revertir el edema cerebral (ESE 2014)?**

- **A)** Restricción hídrica sola sin soluciones intravenosas
- ✅ **B)** Solución salina hipertónica al 3 % 150 mL IV en 20 minutos, vigilando respuesta clínica y sodio sérico
- **C)** Solución glucosada al 5 % en infusión rápida
- **D)** Furosemida intravenosa en bolo único

**Explicación:** En hiponatremia con síntomas graves (convulsiones, coma, vómito grave), la guía europea ESE 2014 (implementada en MI Assist, fila 69) indica infundir 150 mL de solución salina al 3 % IV en 20 minutos (repetible según control de sodio y síntomas para lograr ascenso inicial rápido de ~5 mEq/L).

**Descarte de distractores:**
- **A):** La restricción hídrica sola es útil en hiponatremia leve o crónica asintomática, nunca ante convulsiones.
- **C):** La solución glucosada al 5 % aporta agua libre y empeora el edema cerebral.
- **D):** La furosemida sola sin solución hipertónica no garantiza el incremento controlado e inmediato del sodio.

### enarm_mi_c010_r3 (complicacion · dificil)

**¿Qué complicación neurológica grave se evita al respetar el límite de corrección (no superar 8–10 mEq/L en las primeras 24 horas)?**

- **A)** Hematoma subdural bilateral
- **B)** Hidrocefalia obstructiva aguda
- ✅ **C)** Síndrome de desmielinización osmótica (mielinólisis central pontina)
- **D)** Meningitis aséptica

**Explicación:** Una elevación demasiado rápida de la natremia (> 10 mEq/L en 24 h o > 8 mEq/L en alto riesgo) provoca deshidratación neuronal brusca y síndrome de desmielinización osmótica; una vez revertidos los síntomas graves, se frena la reposición hipertónica y se mide sodio cada 4–6 h.

**Descarte de distractores:**
- **A):** El hematoma subdural se asocia a trauma o atrofia cortical, no al ritmo de corrección del sodio.
- **B):** La hidrocefalia obstructiva no es consecuencia de la corrección osmótica rápida.
- **D):** La meningitis aséptica se relaciona con infecciones virales o fármacos, no con hipercorrección de sodio.

## 11. enarm_mi_c011 — Cardiología · Insuficiencia cardiaca con FEVI reducida

**Troncal:** mi · **Idioma:** es · **GPC:** ESC Guidelines for the diagnosis and treatment of acute and chronic heart failure (2021, act. 2023) · GPC IMSS insuficiencia cardiaca crónica (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Hombre de 61 años con antecedente de infarto anterior hace 2 años. Consulta por disnea de medianos esfuerzos (clase funcional NYHA II–III) y edema maleolar vespertino. TA 116/72 mmHg, FC 74 lpm, K 4.3 mEq/L, TFG 56 mL/min/1.73 m². Ecocardiograma transtorácico reciente: fracción de eyección del ventrículo izquierdo (FEVI) de 32 % sin valvulopatía primaria.

### enarm_mi_c011_r1 (diagnostico · facil)

**Con FEVI de 32 % y síntomas típicos, ¿en qué categoría se clasifica su insuficiencia cardiaca?**

- **A)** Insuficiencia cardiaca con FEVI preservada
- **B)** Insuficiencia cardiaca con FEVI ligeramente reducida
- **C)** Disfunción ventricular derecha aislada sin falla izquierda
- ✅ **D)** Insuficiencia cardiaca con fracción de eyección reducida (ICFEr, FEVI ≤ 40 %)

**Explicación:** La guía ESC 2021 define insuficiencia cardiaca con fracción de eyección reducida (ICFEr) cuando la FEVI es ≤ 40 % (ligeramente reducida: 41–49 %; preservada: ≥ 50 %).

**Descarte de distractores:**
- **A):** La FEVI preservada exige fracción de eyección ≥ 50 % con evidencia objetiva de disfunción diastólica o péptidos elevados.
- **B):** La categoría ligeramente reducida abarca FEVI entre 41 % y 49 %.
- **C):** El antecedente de infarto anterior y FEVI de 32 % demuestran disfunción sistólica grave del ventrículo izquierdo.

### enarm_mi_c011_r2 (tratamiento · media)

**¿Qué cuatro grupos farmacológicos constituyen la terapia fundamental modificadora de mortalidad en ICFEr (ESC 2021/2023)?**

- ✅ **A)** IECA o ARNI (sacubitrilo-valsartán), betabloqueador basado en evidencia, antagonista del receptor mineralocorticoide e inhibidor SGLT2
- **B)** Digoxina, furosemida, calcioantagonista no dihidropiridínico y ácido acetilsalicílico
- **C)** Bloqueador de canales de calcio, dinitrato de isosorbida solo, tiazida y amiodarona
- **D)** Ivabradina como monoterapia inicial con diurético de asa

**Explicación:** Los cuatro pilares que reducen hospitalizaciones y mortalidad cardiovascular en ICFEr son: IECA o ARNI, betabloqueador (bisoprolol, carvedilol, metoprolol succinato o nebivolol), antagonista mineralocorticoide (espironolactona/eplerenona) e inhibidor SGLT2 (dapagliflozina/empagliflozina), más diurético de asa solo si hay congestión.

**Descarte de distractores:**
- **B):** La digoxina y los diuréticos alivian síntomas, pero no sustituyen los cuatro pilares modificadores de pronóstico; el verapamilo/diltiazem empeoran ICFEr.
- **C):** La amiodarona y los calcioantagonistas no forman parte de la cuádruple terapia basal de ICFEr.
- **D):** La ivabradina se agrega solo si persiste ritmo sinusal con FC ≥ 70 lpm pese a dosis máximas toleradas de betabloqueador.

### enarm_mi_c011_r3 (prevencion · media)

**Si tras ≥ 3 meses con tratamiento médico óptimo persiste con FEVI ≤ 35 % y clase funcional NYHA II–III de etiología isquémica, ¿qué dispositivo reduce muerte súbita?**

- **A)** Marcapaso unicameral VVI de rutina
- ✅ **B)** Desfibrilador automático implantable (DAI) en prevención primaria
- **C)** Balón de contrapulsación aórtico permanente
- **D)** Ablación profiláctica del nodo auriculoventricular

**Explicación:** En pacientes con insuficiencia cardiaca sintomática (NYHA II–III), cardiopatía isquémica y FEVI ≤ 35 % pese a ≥ 3 meses de tratamiento médico óptimo (y expectativa de vida > 1 año), está indicado el desfibrilador automático implantable en prevención primaria de muerte súbita (ESC 2021).

**Descarte de distractores:**
- **A):** El marcapaso convencional no trata arritmias ventriculares malignas ni reduce muerte súbita en ICFEr sin bloqueo AV.
- **C):** El balón de contrapulsación es un soporte mecánico temporal en choque cardiogénico hospitalario.
- **D):** La ablación del nodo AV induce dependencia de marcapaso y se reserva para fibrilación auricular refractaria sin control de frecuencia.

## 12. enarm_mi_c012 — Endocrinología · Hipotiroidismo primario y coma mixedematoso

**Troncal:** mi · **Idioma:** es · **GPC:** ATA Guidelines for the Treatment of Hypothyroidism (2014) · GPC IMSS hipotiroidismo en el adulto (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Mujer de 74 años con hipotiroidismo diagnosticado hace 10 años, quien suspendió la levotiroxina hace 4 meses. Ingresa en invierno por letargo profundo progresivo hasta estupor tras una infección respiratoria. Temperatura 34.4 °C, TA 84/54 mmHg, FC 44 lpm, FR 10 rpm, piel seca y edema periorbitario sin fóvea. Sodio sérico 124 mEq/L, glucosa 64 mg/dL, PaCO2 56 mmHg.

### enarm_mi_c012_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico clínico de esta urgencia endocrina?**

- **A)** Tormenta tiroidea
- **B)** Cetoacidosis diabética hipotérmica
- ✅ **C)** Coma mixedematoso
- **D)** Síndrome de secreción inapropiada de vasopresina aislado

**Explicación:** La tríada clásica de alteración del estado mental, hipotermia y un evento precipitante (infección o suspensión de levotiroxina), junto con bradicardia, hipoventilación (hipercapnia), hiponatremia e hipoglucemia, define el coma mixedematoso.

**Descarte de distractores:**
- **A):** La tormenta tiroidea cursa con hipertiroidismo extremo: hipertermia, taquicardia marcada y agitación.
- **B):** La glucosa está baja (64 mg/dL), opuesto a las crisis hiperglucémicas.
- **D):** Aunque hay hiponatremia, la hipotermia, bradicardia e hipoventilación explican un cuadro sistémico por déficit tiroideo grave.

### enarm_mi_c012_r2 (estudio_inicial · media)

**Además de gasometría, electrolitos y hemocultivos, ¿qué perfil bioquímico se solicita al ingreso (sin esperar el resultado para iniciar tratamiento)?**

- **A)** Tiroglobulina y calcitonina séricas
- **B)** Únicamente T3 reversa
- **C)** Anticuerpos estimulantes del receptor de TSH
- ✅ **D)** TSH, T4 libre y cortisol sérico basal (para descartar insuficiencia suprarrenal asociada)

**Explicación:** En el coma mixedematoso por hipotiroidismo primario se encuentra TSH muy elevada y T4 libre baja (o ambas bajas si fuera central); siempre se toma muestra para cortisol antes de aplicar esteroide para documentar posible insuficiencia suprarrenal concomitante (ATA 2014).

**Descarte de distractores:**
- **A):** La tiroglobulina y calcitonina son marcadores de seguimiento oncológico tiroideo, no urgencias metabólicas.
- **B):** La T3 reversa no se utiliza para diagnosticar coma mixedematoso.
- **C):** Los anticuerpos estimulantes del receptor de TSH (TRAb) se usan en enfermedad de Graves (hipertiroidismo).

### enarm_mi_c012_r3 (tratamiento · dificil)

**¿Cuál es la conducta terapéutica inicial más adecuada (ATA 2014)?**

- ✅ **A)** Soporte ventilatorio/hemodinámico, recalentamiento pasivo, levotiroxina IV e hidrocortisona IV empírica desde el inicio
- **B)** Levotiroxina oral sola en dosis de 25 mcg esperando 48 horas
- **C)** Recalentamiento activo externo agresivo con mantas eléctricas calientes y esperar cortisol
- **D)** Metimazol intravenoso y propranolol

**Explicación:** La guía ATA 2014 indica iniciar de inmediato (sin esperar laboratorio): soporte de vía aérea/ventilación, líquidos y glucosa si hay hipoglucemia, recalentamiento pasivo (el activo rápido induce vasodilatación y colapso), levotiroxina IV e hidrocortisona IV empírica (para evitar crisis suprarrenal al acelerar el metabolismo del cortisol).

**Descarte de distractores:**
- **B):** En el coma mixedematoso la absorción gastrointestinal es impredecible y requiere terapia intravenosa e hidrocortisona.
- **C):** El recalentamiento activo rápido empeora el choque por vasodilatación periférica, y esperar al cortisol retrasa un tratamiento vital.
- **D):** El metimazol y propranolol tratan la tormenta tiroidea (hipertiroidismo), lo cual sería fatal aquí.

## 13. enarm_mi_c013 — Reumatología · Artritis reumatoide

**Troncal:** mi · **Idioma:** es · **GPC:** ACR/EULAR Rheumatoid Arthritis Classification Criteria (2010) · EULAR 2022 · GPC IMSS artritis reumatoide (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Mujer de 39 años con cuadro de 4 meses de evolución caracterizado por dolor e inflamación simétrica en ambas muñecas, segunda a cuarta articulaciones metacarpofalángicas e interfalángicas proximales, acompañado de rigidez articular matutina de 90 minutos y fatiga. En la exploración presenta sinovitis palpable bilateral con respeto de las interfalángicas distales.

### enarm_mi_c013_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico clínico más probable?**

- **A)** Osteoartrosis erosiva de manos
- ✅ **B)** Artritis reumatoide
- **C)** Artritis gotosa aguda
- **D)** Lupus eritematoso sistémico sin compromiso articular

**Explicación:** Poliartritis inflamatoria crónica (> 6 semanas), simétrica, de pequeñas articulaciones (muñecas, MCF, IFP) que respeta las interfalángicas distales y cursa con rigidez matutina prolongada (> 60 min) es la presentación típica de artritis reumatoide.

**Descarte de distractores:**
- **A):** La osteoartrosis afecta típicamente las articulaciones interfalángicas distales (nódulos de Heberden) con rigidez matutina breve (< 30 min).
- **C):** La gota suele iniciar como monoartritis aguda intensa de primera metatarsofalángica o rodilla.
- **D):** La artritis lúpica suele ser no erosiva y se acompaña de manifestaciones mucocutáneas, renales o hematológicas.

### enarm_mi_c013_r2 (estudio_inicial · media)

**¿Qué marcador serológico posee mayor especificidad para confirmar este diagnóstico dentro de los criterios ACR/EULAR 2010?**

- **A)** Anticuerpos antinucleares (ANA) en patrón homogéneo
- **B)** Ácido úrico sérico
- ✅ **C)** Anticuerpos antipéptido cíclico citrulinado (anti-CCP) junto con factor reumatoide y reactantes de fase aguda
- **D)** Anticuerpos anticitoplasma de neutrófilo (ANCA)

**Explicación:** Los criterios ACR/EULAR 2010 combinan articulaciones afectadas, serología (factor reumatoide y anti-CCP), reactantes de fase aguda (PCR/VSG) y duración ≥ 6 semanas. El anti-CCP tiene especificidad > 95 % y valor pronóstico de daño erosivo.

**Descarte de distractores:**
- **A):** Los ANA orientan a lupus u otras enfermedades del tejido conectivo, con baja especificidad para artritis reumatoide.
- **B):** El ácido úrico sirve para seguimiento de gota, no para artritis reumatoide.
- **D):** Los ANCA se emplean en el diagnóstico de vasculitis de pequeño vaso.

### enarm_mi_c013_r3 (tratamiento · media)

**Una vez establecido el diagnóstico (sin contraindicaciones hepáticas ni embarazo actual), ¿cuál es el tratamiento modificador de la enfermedad (FARME) de primera elección?**

- **A)** Ibuprofeno solo como tratamiento único a largo plazo
- **B)** Infliximab (anti-TNF) de entrada sin FARME sintético previo
- **C)** Prednisona indefinida en dosis altas como monoterapia
- ✅ **D)** Metotrexato semanal acompañado de suplementación con ácido fólico (pudiendo usar ciclo corto de glucocorticoide puente)

**Explicación:** Las guías EULAR 2022 y ACR recomiendan iniciar metotrexato de inmediato (fármaco ancla de primera línea) junto con ácido fólico para reducir toxicidad hematológica/mucosa y considerar puente corto de glucocorticoide mientras actúa (6–12 semanas); requiere anticoncepción estricta por ser teratógeno.

**Descarte de distractores:**
- **A):** Los AINE solo controlan dolor de forma sintomática, pero no detienen la erosión articular ni modifican la evolución.
- **B):** Los biológicos se reservan para falla o contraindicación a FARME convencionales sintéticos como el metotrexato.
- **C):** Los corticoides solos no sustituyen al FARME y en uso crónico producen alta toxicidad metabólica y ósea.

## 14. enarm_mi_c014 — Neumología · EPOC estable y exacerbación aguda

**Troncal:** mi · **Idioma:** es · **GPC:** GOLD Global Strategy for COPD (2024/2025) · GPC IMSS diagnóstico y tratamiento de EPOC (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom, urgencias

> Hombre de 67 años con antecedente de tabaquismo de 45 paquetes-año, disnea progresiva mMRC 2 y tos productiva crónica. Acude por aumento de disnea, mayor volumen y purulencia del esputo desde hace 48 horas. Espirometría previa posbroncodilatador: VEF1/CVF 0.58, VEF1 46 % del predicho. Saturación al aire ambiente 86 %, FR 26 rpm, sibilancias espiratorias bilaterales sin consolidación en radiografía.

### enarm_mi_c014_r1 (diagnostico · facil)

**¿Qué hallazgo espirométrico posbroncodilatador confirma el diagnóstico de enfermedad pulmonar obstructiva crónica (GOLD 2024/2025)?**

- ✅ **A)** Relación VEF1/CVF posbroncodilatador < 0.70 persistente
- **B)** VEF1 basal < 80 % que normaliza a > 0.75 tras salbutamol
- **C)** Disminución aislada de capacidad vital forzada con relación VEF1/CVF > 0.85
- **D)** Reversibilidad del VEF1 > 12 % y > 200 mL como criterio único excluyente

**Explicación:** La guía GOLD define limitación crónica al flujo aéreo compatible con EPOC cuando la relación VEF1/CVF posbroncodilatador permanece < 0.70 en un contexto clínico y de exposición compatible.

**Descarte de distractores:**
- **B):** La normalización de la relación VEF1/CVF por encima de 0.70 tras broncodilatador orienta a asma, no a EPOC.
- **C):** Una CVF reducida con relación VEF1/CVF normal/alta corresponde a patrón restrictivo.
- **D):** La respuesta parcial a broncodilatador no descarta EPOC ni sustituye la relación VEF1/CVF < 0.70.

### enarm_mi_c014_r2 (tratamiento · media)

**Durante esta exacerbación moderada-grave con esputo purulento e hipoxemia, ¿qué esquema sistémico está indicado además de broncodilatadores de acción corta y oxígeno titulado (SpO2 88–92 %)?**

- **A)** Azitromicina profiláctica indefinida sin esteroide sistémico
- ✅ **B)** Prednisona 40 mg VO al día durante 5 días más antibiótico dirigido (p. ej., amoxicilina-clavulanato o equivalente) por los 3 criterios cardinales de Anthonisen
- **C)** Metilprednisolona en megadosis por 21 días y ventilación mecánica invasiva inmediata
- **D)** Teofilina intravenosa en infusión como monoterapia

**Explicación:** GOLD recomienda prednisona 40 mg/día durante 5 días en exacerbaciones de EPOC (no más de 5–7 días), junto con antibiótico por 5 días cuando concurren los 3 síntomas cardinales (aumento de disnea, volumen y purulencia del esputo) y oxigenoterapia controlada buscando SpO2 88–92 %.

**Descarte de distractores:**
- **A):** Omitir el corticoide sistémico y los broncodilatadores empeora la recuperación y aumenta recaídas.
- **C):** Los cursos prolongados de 21 días de esteroide incrementan efectos adversos sin beneficio clínico frente a 5 días.
- **D):** Las metilxantinas IV tienen estrecho margen terapéutico y no son terapia de primera línea en exacerbación.

### enarm_mi_c014_r3 (prevencion · dificil)

**Una vez estabilizado en fase estable (respirando aire ambiente), ¿qué umbral gasométrico indica oxigenoterapia domiciliaria continua (≥ 15 h/día) para prolongar la supervivencia en EPOC?**

- **A)** PaO2 de 64 mmHg sin poliglobulia ni cor pulmonale
- **B)** SpO2 de 93 % en reposo únicamente durante ejercicio intenso
- ✅ **C)** PaO2 ≤ 55 mmHg (o SaO2 ≤ 88 %), o bien PaO2 56–59 mmHg si existe cor pulmonale, hipertensión pulmonar o hematocrito > 55 %
- **D)** PaCO2 > 45 mmHg aislada con PaO2 de 72 mmHg

**Explicación:** La oxigenoterapia domiciliaria ≥ 15 horas/día reduce mortalidad en pacientes estables con hipoxemia crónica grave: PaO2 ≤ 55 mmHg (o SaO2 ≤ 88 %) confirmada en reposo, o PaO2 56–59 mmHg asociada a insuficiencia cardiaca derecha o policitemia.

**Descarte de distractores:**
- **A):** Una PaO2 de 64 mmHg sin datos de sobrecarga derecha no cumple criterios de oxígeno continuo.
- **B):** La SpO2 de 93 % está por encima del umbral hipoxémico que ha demostrado beneficio en supervivencia.
- **D):** La hipercapnia aislada sin hipoxemia grave orienta a valorar ventilación no invasiva, no oxígeno aislado.

## 15. enarm_mi_c015 — Endocrinología · Hipertiroidismo (Graves) y tormenta tiroidea

**Troncal:** mi · **Idioma:** es · **GPC:** ATA Guidelines for Diagnosis and Management of Hyperthyroidism (2016) · GPC IMSS hipertiroidismo (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Mujer de 32 años con antecedente de bocio difuso, pérdida de 8 kg, palpitaciones y exoftalmos bilateral desde hace 6 meses, sin apego terapéutico. Ingresa a urgencias tras infección respiratoria con temperatura 39.8 °C, FC 156 lpm irregular (fibrilación auricular), TA 142/68 mmHg, agitación psicomotriz marcada y TSH < 0.01 mUI/L con T4 libre muy elevada.

### enarm_mi_c015_r1 (diagnostico · facil)

**Por la combinación de fiebre alta, taquicardia > 140 lpm con fibrilación auricular y alteración del estado mental en una paciente hipertiroidea, ¿cuál es el diagnóstico sindromático inmediato?**

- **A)** Hipotiroidismo subclínico descompensado
- **B)** Tiroiditis subaguda indolora sin repercusión sistémica
- ✅ **C)** Crisis tirotóxica (tormenta tiroidea, puntaje Burch-Wartofsky ≥ 45)
- **D)** Feocromocitoma puro con TSH suprimida secundaria

**Explicación:** La tormenta tiroidea es una emergencia endocrina potencialmente mortal caracterizada por descompensación multisistémica (hipertermia, taquicardia extrema/FA, delirio o agitación e insuficiencia cardiaca o disfunción GI/hepática), evaluada con la escala de Burch-Wartofsky (≥ 45 puntos alta probabilidad).

**Descarte de distractores:**
- **A):** La TSH suprimida con T4 libre muy elevada descarta hipotiroidismo.
- **B):** La disfunción neurológica, fiebre de 39.8 °C y FA rápida exceden por mucho una tiroiditis indolora.
- **D):** El cuadro con exoftalmos, bocio difuso y perfil tiroideo clásico corresponde a enfermedad de Graves descompensada.

### enarm_mi_c015_r2 (tratamiento · dificil)

**¿Cuál es la secuencia terapéutica correcta en tormenta tiroidea (ATA 2016)?**

- **A)** Administrar solución yodada de Lugol primero y esperar 24 horas para iniciar antitiroideo
- **B)** Suspender todo betabloqueador y administrar solo paracetamol y diazepam
- **C)** Levotiroxina intravenosa en bolo más furosemida
- ✅ **D)** Betabloqueador (propranolol), tionamida (propiltiouracilo o metimazol) e hidrocortisona IV de inicio, y administrar yodo (Lugol/yoduro) solo hasta 1 hora DESPUÉS de la tionamida

**Explicación:** La secuencia crítica bloquea primero la respuesta adrenérgica (propranolol), la síntesis hormonal (propiltiouracilo —preferido en tormenta por frenar además conversión periférica T4→T3— o metimazol) y la inflamación/conversión periférica (hidrocortisona); el yodo (efecto Wolff-Chaikoff) debe esperarse ~1 h tras la tionamida para no servir de sustrato a más hormona.

**Descarte de distractores:**
- **A):** Dar yodo antes de bloquear la organificación con tionamida alimenta la síntesis de más hormona tiroidea (efecto Jod-Basedow).
- **B):** Los betabloqueadores son clave para controlar respuesta adrenérgica y conversión T4→T3 (si no hay choque cardiogénico grave).
- **C):** La levotiroxina está completamente contraindicada en tirotoxicosis.

### enarm_mi_c015_r3 (tratamiento · media)

**En una paciente con enfermedad de Graves sin tormenta tiroidea que se encuentra en el primer trimestre del embarazo, ¿qué antitiroideo se prefiere durante las primeras 16 semanas?**

- ✅ **A)** Propiltiouracilo (PTU) en el primer trimestre por menor riesgo de embriopatía comparado con metimazol
- **B)** Yodo radiactivo (I-131) en dosis ablativa
- **C)** Metimazol en dosis altas continuas durante todo el primer trimestre sin valoración de cambio
- **D)** Litio como monoterapia crónica en el primer trimestre

**Explicación:** En embarazo, ATA recomienda propiltiouracilo durante el primer trimestre (menor asociación con aplasia cutis y atresia esofágica/coanal por metimazol) y valorar cambio a metimazol en el segundo trimestre por hepatotoxicidad del PTU. Fuera del 1T y sin tormenta, el metimazol es de elección.

**Descarte de distractores:**
- **B):** El yodo radiactivo I-131 está absolutamente contraindicado en el embarazo por destrucción tiroidea fetal.
- **C):** El metimazol en organogénesis temprana se asocia a embriopatía específica.
- **D):** El litio en el primer trimestre implica riesgo teratogénico (anomalía de Ebstein) y no es primera línea antitiroidea.

## 16. enarm_mi_c016 — Infectología · Endocarditis infecciosa

**Troncal:** mi · **Idioma:** es · **GPC:** ESC Guidelines for the management of endocarditis (2023) · Duke-ISCVID Criteria (2023) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Hombre de 49 años con fiebre de 38.9 °C de 2 semanas de evolución, malestar general y antecedente de válvulas protésicas biológicas previas no documentadas negado; refiere uso reciente de drogas intravenosas. A la exploración presenta soplo holosistólico nuevo en foco tricuspídeo, nódulos eritematosos dolorosos en pulpejos digitales y petequias conjuntivales.

### enarm_mi_c016_r1 (estudio_inicial · facil)

**Antes de iniciar antibioticoterapia empírica en un paciente hemodinámicamente estable con sospecha de endocarditis infecciosa, ¿cuál es el paso diagnóstico prioritario?**

- **A)** Iniciar ceftriaxona inmediatamente y tomar un solo hemocultivo 48 horas después
- ✅ **B)** Obtener al menos 3 pares de hemocultivos (aerobio y anaerobio) de sitios de venopunción distintos antes del antibiótico y realizar ecocardiograma
- **C)** Realizar biopsia de nódulo de Osler como prueba diagnóstica definitiva
- **D)** Solicitar únicamente procalcitonina y dímero D

**Explicación:** La toma de ≥ 3 sets de hemocultivos de venopunciones separadas antes de iniciar antimicrobianos maximiza la identificación microbiológica y sensibilidad dirigida (criterios mayores de Duke junto con el hallazgo ecocardiográfico de vegetación/absceso).

**Descarte de distractores:**
- **A):** Iniciar antibióticos antes de hemocultivar reduce drásticamente el rendimiento y genera endocarditis con cultivo negativo.
- **C):** Los nódulos de Osler son fenómenos inmunológicos de apoyo clínico (criterio menor), no requieren biopsia como primer paso.
- **D):** Los marcadores inflamatorios son inespecíficos y no confirman endocarditis ni identifican el germen.

### enarm_mi_c016_r2 (diagnostico · media)

**En usuarios de drogas intravenosas con endocarditis de válvula tricúspide, ¿qué microorganismo es el agente etiológico más frecuente?**

- **A)** Streptococcus bovis (gallolyticus)
- **B)** Enterococcus faecium en válvulas nativas sanas
- ✅ **C)** Staphylococcus aureus
- **D)** Pseudomonas aeruginosa en > 80 % de los casos

**Explicación:** Staphylococcus aureus es el agente predominante de endocarditis derecha (tricuspídea) asociada al uso de drogas intravenosas y se relaciona con embolismos sépticos pulmonares frecuentes.

**Descarte de distractores:**
- **A):** Streptococcus gallolyticus se asocia clásicamente a endocarditis izquierda en pacientes con neoplasia colorrectal.
- **B):** Enterococcus suele afectar adultos mayores tras instrumentación urinaria o gastrointestinal.
- **D):** Pseudomonas puede aparecer ocasionalmente, pero con frecuencia mucho menor que S. aureus.

### enarm_mi_c016_r3 (tratamiento · dificil)

**¿Cuál de las siguientes situaciones constituye indicación absoluta de cirugía valvular temprana en endocarditis infecciosa (ESC 2023)?**

- **A)** Fiebre persistente en las primeras 24 horas tras iniciar vancomicina con paciente estable
- **B)** Presencia aislada de manchas de Roth en fondo de ojo
- **C)** Vegetación tricuspídea pequeña de 4 mm en paciente respondedor al tratamiento médico
- ✅ **D)** Insuficiencia valvular aguda grave con insuficiencia cardiaca refractaria / edema agudo pulmonar, absceso perivalvular o infección fúngica/no controlada

**Explicación:** Las tres indicaciones principales de cirugía temprana (emergente o urgente) son: falla cardiaca por disfunción valvular aguda, infección localmente incontrolada (absceso, fístula, pseudoaneurisma, endocarditis fúngica o bacteriemia persistente) y prevención de embolismos en vegetaciones grandes (> 10 mm) con eventos previos o alto riesgo.

**Descarte de distractores:**
- **A):** La defervescencia puede tardar varios días con antibiótico adecuado sin indicar fracaso terapéutico.
- **B):** Las manchas de Roth son un fenómeno inmunológico que no indica cirugía por sí solo.
- **C):** Las vegetaciones pequeñas del lado derecho con buena respuesta clínica suelen resolverse con terapia antimicrobiana.

## 17. enarm_mi_c017 — Hematología · Anemia megaloblástica por deficiencia de vitamina B12

**Troncal:** mi · **Idioma:** es · **GPC:** BSH Guideline for diagnosis and treatment of cobalamin and folate disorders (2014/act.) · GPC IMSS anemia megaloblástica (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Mujer de 58 años con antecedente de vitíligo e hipotiroidismo autoinmune. Consulta por fatiga progresiva, glositis dolorosa y parestesias simétricas en pies de 4 meses de evolución, acompañadas de marcha inestable. Exploración: pérdida de sensibilidad vibratoria y propioceptiva en miembros inferiores con signo de Romberg positivo. Biometría hemática: Hb 8.4 g/dL, VCM 114 fL, reticulocitos bajos; frotis con neutrófilos hipersegmentados.

### enarm_mi_c017_r1 (diagnostico · facil)

**Ante anemia macrocítica (VCM 114 fL), neutrófilos hipersegmentados y alteración de cordones posteriores (sensibilidad vibratoria/propiocepción), ¿qué deficiencia explica el cuadro completo?**

- **A)** Deficiencia aislada de ácido fólico sin alteración de B12
- **B)** Anemia por deficiencia de hierro incipiente
- **C)** Talasemia beta menor
- ✅ **D)** Deficiencia de vitamina B12 (cobalamina), compatible con anemia perniciosa autoinmune

**Explicación:** Tanto el déficit de B12 como el de folato producen anemia megaloblástica (macrocitosis + neutrófilos hipersegmentados), pero SOLO la deficiencia de vitamina B12 causa degeneración combinada subaguda de la médula espinal (ataxia sensitiva, abolición de palestesia/propiocepción y signo de Romberg). El contexto de vitíligo e hipotiroidismo sugiere anemia perniciosa.

**Descarte de distractores:**
- **A):** La deficiencia aislada de ácido fólico produce megaloblastosis hematológica, pero NO provoca neuropatía ni desmielinización cordonal.
- **B):** La ferropenia cursa típicamente con microcitosis e hipocromía (VCM bajo).
- **C):** Las talasemias producen microcitosis marcada con recuento eritrocitario relativamente preservado.

### enarm_mi_c017_r2 (estudio_inicial · media)

**En casos limítrofes donde la vitamina B12 sérica está en límite bajo-normal, ¿qué metabolito se eleva de forma característica en déficit de B12 pero permanece normal en déficit aislado de folato?**

- **A)** Ferritina sérica
- ✅ **B)** Ácido metilmalónico sérico o urinario (elevado junto con homocisteína)
- **C)** Ácido úrico sérico como único marcador diferencial
- **D)** Haptoglobina elevada

**Explicación:** La cobalamina es cofactor tanto de la metionina sintasa (su déficit eleva homocisteína) como de la metilmalonil-CoA mutasa (su déficit eleva ácido metilmalónico). En cambio, en déficit de ácido fólico sube la homocisteína pero el ácido metilmalónico permanece normal.

**Descarte de distractores:**
- **A):** La ferritina evalúa depósitos de hierro y reactantes de fase aguda, no metabolismo de cobalamina.
- **C):** El ácido úrico puede aumentar por eritropoyesis ineficaz en ambos trastornos, sin distinguir B12 de folato.
- **D):** En anemia megaloblástica hay hemólisis intramedular con consumo (disminución) de haptoglobina, no elevación.

### enarm_mi_c017_r3 (tratamiento · media)

**¿Por qué es un error crítico administrar únicamente ácido fólico antes de corregir o descartar deficiencia de vitamina B12?**

- **A)** Porque el ácido fólico provoca aplasia medular irreversible en 24 horas
- **B)** Porque bloquea de inmediato la absorción intestinal de hierro
- ✅ **C)** Porque puede corregir parcialmente la anemia hematológica y enmascarar el diagnóstico mientras empeora la degeneración neurológica
- **D)** Porque induce crisis hemolítica intravascular fulminante

**Explicación:** La suplementación con ácido fólico solo puede mejorar los parámetros hematológicos en un paciente con déficit de B12, retrasando el diagnóstico y permitiendo la progresión potencialmente irreversible del daño neurológico (cordones posteriores y haces corticoespinales). Por ello debe reponerse hidroxocobalamina/cianocobalamina parenteral o en dosis terapéuticas.

**Descarte de distractores:**
- **A):** El folato no causa aplasia medular.
- **B):** El folato no bloquea la absorción de hierro en el duodeno.
- **D):** No desencadena hemólisis aguda; al contrario, corrige transitoriamente la eritropoyesis ineficaz.

## 18. enarm_mi_c018 — Nefrología · Enfermedad renal crónica y nefroprotección

**Troncal:** mi · **Idioma:** es · **GPC:** KDIGO Clinical Practice Guideline for CKD Evaluation and Management (2024) · GPC IMSS enfermedad renal crónica (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Hombre de 63 años con diabetes tipo 2 e hipertensión arterial crónica. En dos mediciones separadas por más de 3 meses presenta tasa de filtración glomerular estimada (CKD-EPI) de 26 mL/min/1.73 m² y relación albúmina/creatinina urinaria (RAC) de 420 mg/g. Toma actualmente metformina 850 mg cada 12 horas, losartán 50 mg al día y atorvastatina 40 mg al día.

### enarm_mi_c018_r1 (diagnostico · facil)

**De acuerdo con la clasificación KDIGO 2024 por tasa de filtración glomerular y albuminuria, ¿cómo se estadifica este paciente?**

- ✅ **A)** Estadio G4 A3 (riesgo muy alto de progresión y cardiovascular)
- **B)** Estadio G2 A1 (función renal normal con albuminuria fisiológica)
- **C)** Estadio G3a A2 (descenso leve a moderado con albuminuria moderada)
- **D)** Lesión renal aguda reversible por falta de criterios de cronicidad

**Explicación:** Una TFGe de 15–29 mL/min/1.73 m² durante > 3 meses corresponde a estadio G4, y una RAC > 300 mg/g corresponde a albuminuria gravemente aumentada A3 (KDIGO 2024).

**Descarte de distractores:**
- **B):** G2 A1 exige TFGe 60–89 y RAC < 30 mg/g.
- **C):** G3a A2 equivale a TFGe 45–59 y RAC 30–300 mg/g.
- **D):** La persistencia documentada por > 3 meses confirma enfermedad renal crónica, no lesión aguda.

### enarm_mi_c018_r2 (tratamiento · media)

**¿Qué ajuste inmediato de su tratamiento antidiabético y nefroprotector está indicado con TFGe de 26 mL/min/1.73 m² (KDIGO 2024)?**

- **A)** Duplicar la dosis de metformina a 3,000 mg/día y suspender el losartán
- ✅ **B)** Suspender metformina por TFGe < 30 mL/min/1.73 m² (riesgo de acidosis láctica), mantener ARA-II (losartán) si potasio y Cr estables y añadir iSGLT2 si fue iniciado antes o valorar esquema renal seguro
- **C)** Suspender tanto metformina como ARA-II y reemplazar con glibenclamida
- **D)** Iniciar AINE horario para disminuir la proteinuria

**Explicación:** La metformina está contraindicada cuando la TFGe cae por debajo de 30 mL/min/1.73 m² por riesgo de acidosis láctica (y se limita a ≤ 1,000 mg/día entre 30–44 mL/min). El bloqueo del SRA (IECA o ARA-II) e iSGLT2 reducen la progresión renal y albuminuria A3 vigilando K+ y elevación aceptable < 30 % de creatinina.

**Descarte de distractores:**
- **A):** Incrementar metformina en estadio G4 expone a acidosis láctica grave y suspender el ARA-II quita nefroprotección.
- **C):** La glibenclamida tiene metabolitos activos de eliminación renal que causan hipoglucemia grave prolongada en ERC G4.
- **D):** Los AINE son nefrotóxicos y aceleran la caída de la TFG.

### enarm_mi_c018_r3 (tratamiento · dificil)

**Respecto al ajuste renal de estatinas en prevención cardiovascular con TFGe de 26 mL/min/1.73 m² (< 30 mL/min), ¿qué ajuste es correcto según ficha técnica y consenso (DECISIONES-MEDICO filas 17 y 29)?**

- **A)** Subir atorvastatina a 80 mg/día obligatoriamente
- **B)** Cambiar a rosuvastatina 40 mg/día porque casi no requiere ajuste renal
- ✅ **C)** Ajustar atorvastatina a tope de 20 mg/día con TFGe < 30 mL/min (o si fuera rosuvastatina, tope 10 mg/día con TFGe < 60 y contraindicación con TFGe < 30)
- **D)** Suspender cualquier estatina en pacientes con TFGe < 45

**Explicación:** Conforme a los candados de seguridad renal en MG/MI Assist (filas 17 y 29): con TFGe < 30 mL/min, atorvastatina debe ajustarse (referencia 20 mg/día) y rosuvastatina tiene tope de 10 mg/día con TFGe < 60 y está contraindicada/evitada con TFGe < 30 por acumulación y miotoxicidad.

**Descarte de distractores:**
- **A):** Atorvastatina 80 mg/día sin ajuste en TFGe < 30 incrementa riesgo de toxicidad muscular enERC avanzada no dializada.
- **B):** Rosuvastatina 40 mg en TFGe < 30 está contraindicada por alto riesgo de rabdomiólisis e insuficiencia renal agravada.
- **D):** KDIGO recomienda mantener estatinas ajustadas en ERC ≥ 50 años no dializada por alto riesgo cardiovascular.

## 19. enarm_mi_c019 — Infectología · Dengue con signos de alarma y dengue grave

**Troncal:** mi · **Idioma:** es · **GPC:** OMS/OPS Directrices para el diagnóstico clínico y el tratamiento del dengue (2022) · GPC SSA dengue (clave y año POR PRECISAR) · **NOM:** NOM-032-SSA2-2014 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Mujer de 28 años residente de zona endémica en temporada de lluvias. Inició hace 5 días con fiebre de 39 °C, cefalea retroocular y mialgias intensas. Al ceder la fiebre hoy acude por dolor abdominal intenso y continuo, vómitos persistentes en cuatro ocasiones, epistaxis leve y letargo. Exploración: TA 102/70 mmHg, FC 108 lpm, hematocrito 49 % (previo 39 %) y plaquetas 38,000/mm³.

### enarm_mi_c019_r1 (diagnostico · facil)

**Por presentar defervescencia acompañada de dolor abdominal intenso, vómitos persistentes, sangrado de mucosas, letargo y hemoconcentración (> 20 %), ¿cómo se clasifica este caso según OMS/OPS?**

- **A)** Dengue sin signos de alarma para manejo ambulatorio en casa
- **B)** Chikungunya crónica no complicada
- **C)** Fiebre tifoidea en fase de convalecencia
- ✅ **D)** Dengue con signos de alarma (fase crítica de fuga plasmática)

**Explicación:** La fase crítica del dengue suele iniciar justo al caer la fiebre (días 3–7); dolor abdominal intenso/continuo, vómitos persistentes, acumulación de líquidos, sangrado de mucosas, letargo/irritabilidad y aumento del hematocrito con caída rápida de plaquetas definen dengue con signos de alarma y exigen hospitalización.

**Descarte de distractores:**
- **A):** Los signos de alarma y hemoconcentración contraindican el egreso a domicilio por riesgo inminente de choque.
- **B):** Chikungunya predomina por poliartralgias simétricas incapacitantes sin este patrón típico de hemoconcentración y fuga capilar al defervescer.
- **C):** La fiebre tifoidea cursa con fiebre escalonada continua y bradicardia relativa, sin defervescencia crítica con caída plaquetaria brusca.

### enarm_mi_c019_r2 (tratamiento · media)

**¿Qué esquema de hidratación intravenosa y qué fármaco analgésico-antipirético están indicados al hospitalizar a esta paciente?**

- ✅ **A)** Cristaloides isotónicos IV titulados (Ringer lactato o NaCl 0.9 % en cargas vigilando hematocrito y diuresis) y paracetamol como único analgésico; evitar estrictamente AINE y ácido acetilsalicílico
- **B)** Metamizol + ketorolaco + diclofenaco IM para controlar el dolor abdominal y mialgias
- **C)** Transfusión profiláctica urgente de concentrados plaquetarios aunque no tenga hemorragia grave
- **D)** Soluciones hipotónicas glucosadas sin NaCl más prednisona IV

**Explicación:** En dengue con signos de alarma, la base del tratamiento es reposición juiciosa con cristaloides isotónicos (p. ej., 10 mL/kg en 1 h según respuesta/hematocrito, luego descenso gradual) y paracetamol; los AINE/AAS están contraindicados por riesgo de hemorragia grave y lesión hepática/gástrica.

**Descarte de distractores:**
- **B):** Los AINE y la aspirina agravan disfunción plaquetaria y riesgo de sangrado digestivo masivo en dengue.
- **C):** La transfusión profiláctica de plaquetas sin sangrado activo mayor aumenta sobrecarga hídrica y no reduce el sangrado.
- **D):** Las soluciones hipotónicas empeoran la fuga intravascular y los corticoides no tienen beneficio en choque por dengue.

### enarm_mi_c019_r3 (diagnostico · dificil)

**Si la paciente se encontraba en el día 5 desde el inicio de los síntomas al momento de acudir, ¿qué prueba de laboratorio confirma específicamente el diagnóstico en fase ≥ 5–6 días frente a la fase aguda temprana (días 1–5)?**

- **A)** Únicamente antígeno NS1 después del día 10 de enfermedad
- ✅ **B)** Serología IgM específica contra dengue (ELISA), que suele hacerse detectable a partir del día 5–6 (en los días 1–5 se prefiere NS1 o RT-PCR)
- **C)** Hemocultivo en agar sangre después de 7 días
- **D)** Prueba de Rosa de Bengala

**Explicación:** Durante los primeros 5 días de viremia (días 1–5) el diagnóstico directo se realiza mediante RT-PCR o antígeno NS1; a partir del día 5–6 desciende NS1/viremia y aparece la IgM por ELISA (alcanzando pico hacia las 2 semanas).

**Descarte de distractores:**
- **A):** Después del día 5–7 la sensibilidad de NS1 cae drásticamente, siendo negativo hacia el día 10.
- **C):** El dengue es un flavivirus y no crece en hemocultivos bacterianos convencionales.
- **D):** Rosa de Bengala es prueba de tamizaje para brucelosis.

## 20. enarm_mi_c020 — Reumatología · Lupus eritematoso sistémico y nefritis lúpica

**Troncal:** mi · **Idioma:** es · **GPC:** EULAR/ACR Classification Criteria for SLE (2019) · KDIGO Lupus Nephritis Guideline (2024) · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Mujer de 25 años con cuadro de 4 meses de poliartralgias simétricas en manos y muñecas, úlceras orales indoloras, alopecia no cicatricial, eritema malar fotosensible que respeta surcos nasogenianos y edema palpebral reciente. Laboratorios: Hb 10.6 g/dL, linfocitos 780/mm³, C3 y C4 disminuidos, creatinina 1.3 mg/dL, EGO con proteinuria 2.4 g/24 h y cilindros eritrocitarios.

### enarm_mi_c020_r1 (estudio_inicial · facil)

**Según los criterios de clasificación EULAR/ACR 2019 para lupus eritematoso sistémico, ¿qué prueba inmunológica constituye el criterio obligatorio de entrada (tamizaje inicial)?**

- **A)** Factor reumatoide positivo en título ≥ 1:40
- **B)** Anticuerpos anticitoplasma de neutrófilos (c-ANCA / PR3)
- ✅ **C)** Anticuerpos antinucleares (ANA) positivos a título ≥ 1:80 (inmunofluorescencia en células HEp-2)
- **D)** Crioglobulinas séricas totales

**Explicación:** Los criterios EULAR/ACR 2019 requieren ANA ≥ 1:80 en al menos una ocasión como criterio obligatorio de entrada (sensibilidad ~98 %), antes de sumar dominios clínicos e inmunológicos (anti-dsDNA, anti-Sm, hipocomplementemia).

**Descarte de distractores:**
- **A):** El factor reumatoide puede ser positivo de forma inespecífica en LES pero no es el criterio de entrada.
- **B):** Los ANCA caracterizan vasculitis de pequeño vaso (granulomatosis con poliangeítis, poliangeítis microscópica).
- **D):** Las crioglobulinas no son criterio de entrada ni tamizaje de LES.

### enarm_mi_c020_r2 (estandar_oro · media)

**En esta paciente con proteinuria de 2.4 g/24 h, creatinina elevada y sedimento activo (cilindros eritrocitarios), ¿qué procedimiento es indispensable para definir la clase histológica y guiar la inmunosupresión?**

- **A)** Ultrasonido renal Doppler como único estudio suficiente
- **B)** Cistoscopia diagnóstica con biopsia vesical
- **C)** Medición seriada de ácido úrico en orina de 24 h
- ✅ **D)** Biopsia renal percutánea guiada por ultrasonido para clasificar nefritis lúpica (ISN/RPS)

**Explicación:** Ante sospecha de nefritis lúpica activa (proteinuria ≥ 0.5 g/día o sedimento activo con deterioro renal), la biopsia renal es el estándar de oro para determinar clase histológica (especialmente clases proliferativas III/IV frente a V membranosa), índices de actividad/cronicidad y elegir esquema de inducción.

**Descarte de distractores:**
- **A):** El ultrasonido evalúa anatomía y descarta obstrucción previa a biopsia, pero no distingue clases III, IV o V.
- **B):** La cistoscopia evalúa vejiga, no glomérulos.
- **C):** La uricosuria no tiene relación diagnóstica con nefritis lúpica.

### enarm_mi_c020_r3 (tratamiento · dificil)

**Salvo contraindicación retiniana o toxicidad, ¿qué fármaco modificador debe indicarse como tratamiento de base a largo plazo en TODO paciente con LES (incluida nefritis lúpica) para reducir brotes y daño orgánico (EULAR 2023 / KDIGO 2024)?**

- ✅ **A)** Hidroxicloroquina (máx. 5 mg/kg/día por peso real, con vigilancia oftalmológica periódica)
- **B)** Prednisona a dosis ≥ 40 mg/día de manera indefinida toda la vida
- **C)** AINE continuos en nefritis lúpica clase IV
- **D)** Metotrexato como monoterapia en nefritis proliferativa grave

**Explicación:** La hidroxicloroquina es piedra angular en todo paciente con LES (disminuye brotes, trombosis, progresión de daño renal y mortalidad; dosis ≤ 5 mg/kg peso real para minimizar retinopatía). En nefritis proliferativa activa se combina además inducción con glucocorticoide + micofenolato mofetilo o ciclofosfamida.

**Descarte de distractores:**
- **B):** Las dosis altas crónicas de prednisona causan daño acumulativo grave y se busca reducirlas rápido tras la inducción.
- **C):** Los AINE deterioran la perfusión renal en glomerulonefritis activa.
- **D):** El metotrexato es útil en manifestaciones articulares/cutáneas leves, insuficiente para nefritis proliferativa grave.

## 21. enarm_mi_c021 — Neurología · Estatus epiléptico convulsivo en adultos

**Troncal:** mi · **Idioma:** es · **GPC:** American Epilepsy Society (AES) Evidence-Based Guideline for Status Epilepticus (2016) · GPC IMSS estado epiléptico (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Hombre de 39 años sin antecedentes médicos conocidos que es ingresado por ambulancia tras presentar tres crisis convulsivas tónico-clónicas generalizadas continuas durante los últimos 12 minutos sin recuperar el estado de alerta entre ellas. TA 154/92 mmHg, FC 124 lpm, SpO2 90 % con puntas nasales, glucometría capilar urgente en 96 mg/dL.

### enarm_mi_c021_r1 (diagnostico · facil)

**¿Qué umbral de tiempo define operacionalmente el estatus epiléptico convulsivo generalizado para iniciar tratamiento anticonvulsivante de emergencia?**

- **A)** Crisis única autolimitada de 90 segundos con recuperación inmediata
- ✅ **B)** Actividad convulsiva continua ≥ 5 minutos, o dos o más crisis sin recuperación completa de conciencia entre ellas
- **C)** Únicamente después de completar 60 minutos continuos de convulsiones
- **D)** Solo tras obtener electroencefalograma de 24 horas

**Explicación:** La ILAE y AES definen operativamente el estatus epiléptico convulsivo a los ≥ 5 minutos de crisis continua (o crisis repetidas sin recuperación interictal de conciencia), momento en el que el cese espontáneo es improbable y se exige terapia farmacológica inmediata.

**Descarte de distractores:**
- **A):** Una crisis aislada de 90 segundos con recuperación neurológica completa no es estatus epiléptico.
- **C):** Esperar 60 minutos permite daño excitotóxico irreversible y refractariedad farmacológica.
- **D):** Nunca se debe retrasar el manejo agudo esperando EEG en estatus convulsivo clínicamente evidente.

### enarm_mi_c021_r2 (tratamiento · media)

**Asegurada la vía aérea, oxigenación y confirmada normoglucemia (96 mg/dL), ¿cuál es el tratamiento farmacológico de PRIMERA LÍNEA en la fase inicial (min 5–20)?**

- **A)** Fenitoína intravenosa en bolo rápido sin benzodiacepina previa
- **B)** Carbamazepina por sonda nasogástrica
- ✅ **C)** Benzodiacepina parenteral a dosis adecuada (lorazepam IV, diazepam IV o midazolam IM si no hay acceso venoso)
- **D)** Manitol al 20 % en bolo único

**Explicación:** Las benzodiacepinas son la primera línea obligatoria (midazolam 10 mg IM en > 40 kg si no hay vía venosa, lorazepam 0.1 mg/kg hasta 4 mg IV, o diazepam 0.15–0.2 mg/kg hasta 10 mg IV, repetibles una vez si persiste).

**Descarte de distractores:**
- **A):** La fenitoína/levetiracetam/valproato corresponden a segunda línea si la crisis persiste tras benzodiacepinas (además requieren tiempo de infusión).
- **B):** La vía enteral no es apropiada en estatus convulsivo agudo.
- **D):** El manitol trata edema cerebral/herniación, no detiene descargas epileptiformes.

### enarm_mi_c021_r3 (tratamiento · media)

**Si tras dos dosis adecuadas de benzodiacepina el paciente continúa convulsionando en el minuto 22 (estatus establecido), ¿qué opciones son válidas y equivalentes de SEGUNDA LÍNEA según el estudio ESETT / guías AES?**

- **A)** Esperar 30 minutos adicionales antes de escalar medicación
- **B)** Administrar otra serie de cuatro dosis consecutivas de diazepam hasta apnea
- **C)** Suspender fármacos antiepilépticos y realizar punción lumbar antes de controlar la crisis
- ✅ **D)** Levetiracetam IV, ácido valproico IV o fosfenitoína/fenitoína IV (eficacia similar ~45–47 %)

**Explicación:** El ensayo clínico ESETT demostró eficacia equivalente (~45–47 %) entre levetiracetam (60 mg/kg, máx. 4,500 mg IV), valproato (40 mg/kg, máx. 3,000 mg IV) y fosfenitoína (20 mg PE/kg, máx. 1,500 mg IV); fenitoína IV suele usarse cuando no hay fosfenitoína en México. Si persiste > 40 min (refractario), se procede a infusión anestésica (midazolam, propofol o ketamina) con intubación.

**Descarte de distractores:**
- **A):** Demorar la segunda línea consolida la pérdida de receptores GABA y resistencia al tratamiento.
- **B):** Acumular > 2 dosis de benzodiacepina incrementa depresión respiratoria e hipotensión sin mejorar control.
- **C):** Controlar la actividad convulsiva y estabilizar vía aérea precede siempre a la punción lumbar.

## 22. enarm_mi_c022 — Psiquiatría / MI · Episodio depresivo mayor y riesgo suicida

**Troncal:** mi · **Idioma:** es · **GPC:** APA Practice Guideline for Major Depressive Disorder · GPC SS/IMSS trastorno depresivo (clave y año POR PRECISAR) · **NOM:** NOM-025-SSA2-2014 · **Enlace Assist:** /apps/psiq/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Mujer de 29 años que consulta en primer nivel por tristeza persistente casi todo el día, anhedonia, insomnio de despertar precoz, hiporexia con pérdida de 4 kg, fatiga y dificultad para concentrarse durante las últimas 5 semanas, lo que afecta su desempeño laboral. TSH y biometría hemática normales; niega episodios previos de manía o hipomanía.

### enarm_mi_c022_r1 (diagnostico · facil)

**¿Cuántos síntomas y duración mínima exige el DSM-5-TR para integrar un episodio depresivo mayor?**

- ✅ **A)** Al menos 5 síntomas durante ≥ 2 semanas (incluyendo obligatoriamente ánimo deprimido O anhedonia) con deterioro funcional significativo
- **B)** Solo 2 síntomas durante 4 días después de un duelo reciente
- **C)** Cualquier síntoma somático durante 6 meses aunque no afecte el funcionamiento ni haya tristeza/anhedonia
- **D)** Presencia obligatoria de alucinaciones auditivas congruentes con el ánimo

**Explicación:** El episodio depresivo mayor requiere ≥ 5 de los 9 criterios SIGECAPS durante al menos 2 semanas continuas, siendo obligatorio al menos uno entre estado de ánimo deprimido o pérdida de interés/placer (anhedonia), excluyendo episodio maníaco previo y causa orgánica/sustancias.

**Descarte de distractores:**
- **B):** Un cuadro breve de 4 días con 2 síntomas no cumple duración ni umbral mínimo.
- **C):** Se exige deterioro clínico-funcional significativo y al menos ánimo deprimido o anhedonia.
- **D):** Las características psicóticas pueden acompañar formas graves, pero no son requisito diagnóstico.

### enarm_mi_c022_r2 (estudio_inicial · media)

**Durante la entrevista clínica en todo paciente con sospecha de depresión, ¿qué evaluación es prioritaria y nunca debe omitirse ni inferirse como negativa (NOM-025 / candado Psiq Assist)?**

- **A)** Aplicar únicamente electrocardiograma basal antes de hablar de emociones
- ✅ **B)** Evaluación directa y explícita del riesgo suicida (ideación, plan estructurado, intención, letalidad, acceso a medios y factores protectores)
- **C)** Evitar preguntar sobre autolesiones para no «inducir ideas» en la consulta
- **D)** Indicar resonancia magnética cerebral previa al tamizaje afectivo

**Explicación:** La valoración estructurada del riesgo suicida (NOM-025-SSA2-2014 y escalas SAD PERSONS / C-SSRS) es obligatoria en todo paciente con síntomas depresivos: preguntar directamente por ideación/plan NO induce suicidio y define urgencia, plan de seguridad y criterio de internamiento.

**Descarte de distractores:**
- **A):** El ECG es útil antes de ciertos fármacos (p. ej., tricíclicos/citalopram en riesgo), pero jamás sustituye la entrevista de seguridad/suicidio.
- **C):** Está demostrado que indagar abiertamente sobre suicidio no induce ideas suicidas sino que permite salvar vidas.
- **D):** La RM no es tamizaje psiquiátrico inicial sin déficit neurológico focal.

### enarm_mi_c022_r3 (tratamiento · dificil)

**Descartado riesgo suicida inminente y trastorno bipolar, ¿qué manejo farmacológico de PRIMERA LÍNEA se recomienda junto con psicoterapia (TCC) en episodio depresivo mayor moderado?**

- **A)** Monoterapia crónica con alprazolam durante 6 meses
- **B)** Antidepresivo tricíclico (amitriptilina) en dosis plena como fármaco más seguro en primer contacto
- ✅ **C)** Inhibidor selectivo de la recaptura de serotonina (ISRS: sertralina, fluoxetina o escitalopram), explicando latencia de 2–4 semanas y riesgo inicial de inquietud
- **D)** Haloperidol oral en dosis bajas

**Explicación:** Los ISRS (sertralina, fluoxetina, escitalopram) son la primera línea farmacológica por su perfil favorable de eficacia, tolerabilidad y seguridad en sobredosis respecto a tricíclicos. Se vigila adherencia e ideación en las primeras semanas.

**Descarte de distractores:**
- **A):** Las benzodiacepinas no tratan la depresión de fondo y conllevan riesgo de dependencia y desinhibición.
- **B):** Los tricíclicos tienen alta cardiotoxicidad letal en sobredosis y efectos anticolinérgicos marcados.
- **D):** Los antipsicóticos típicos no son monoterapia de primera línea en depresión unipolar sin psicosis.

## 23. enarm_mi_c023 — Geriatría · Delirium en el adulto mayor y candado de Parkinson

**Troncal:** mi · **Idioma:** es · **GPC:** NICE Delirium Guideline (CG103, act. 2023) · AGS Beers Criteria (2023) · DECISIONES-MEDICO fila 71 · **NOM:** — · **Enlace Assist:** /apps/geri/ · **Etiquetas:** urgencias, gpc_nom

> Hombre de 79 años con antecedente de enfermedad de Parkinson en manejo con levodopa/carbidopa, hospitalizado hace 48 horas por infección de vías urinarias. Su familia refiere que desde esta tarde presenta confusión de inicio agudo, fluctuación del estado de alerta, incapacidad para mantener la atención durante la conversación y alucinaciones visuales nocturnas con agitación moderada.

### enarm_mi_c023_r1 (diagnostico · facil)

**Por el inicio agudo, curso fluctuante, inatención y alteración de la conciencia/pensamiento desorganizado desencadenados por infección aguda, ¿qué síndrome geriátrico integra (CAM / 4AT)?**

- **A)** Progresión acelerada irreversible de demencia tipo Alzheimer pura
- **B)** Esquizofrenia de inicio tardío sin causa orgánica
- **C)** Trastorno depresivo mayor melancólico sin deterioro cognitivo
- ✅ **D)** Delirium (síndrome confusional agudo), manifestación frecuentemente mixta o hiperactiva secundaria a infección/fármacos

**Explicación:** La herramienta CAM diagnostica delirium cuando existe (1) inicio agudo y curso fluctuante + (2) inatención + (3) pensamiento desorganizado O (4) nivel de conciencia alterado. Es potencialmente reversible tratando precipitantes (infección, retención urinaria, hipoxia, electrolitos, polifarmacia).

**Descarte de distractores:**
- **A):** La demencia cursa de manera insidiosa y crónica durante meses o años con atención relativamente preservada en etapas iniciales.
- **B):** El debut agudo con alucinaciones visuales en un anciano enfermo hospitalizado es delirium hasta demostrar lo contrario.
- **C):** La depresión carece de inicio agudo en horas con inatención fluctuante marcada.

### enarm_mi_c023_r2 (tratamiento · media)

**Como pilar inicial del manejo del delirium (antes de indicar cualquier psicofármaco sedante), ¿qué intervención es de PRIMERA ELECCIÓN?**

- ✅ **A)** Identificar y tratar precipitantes reversibles (infección urinaria, hidratación, dolor, electrolitos, suspender anticolinérgicos) + medidas no farmacológicas (reorientación, lentes/audífonos, iluminación, acompañante)
- **B)** Sujeción mecánica inmediata las 24 horas con sonda vesical a permanencia
- **C)** Diazepam intravenoso programado cada 8 horas
- **D)** Suspender bruscamente su levodopa/carbidopa hospitalaria

**Explicación:** Las medidas no farmacológicas multicomponente y la resolución de factores desencadenantes (infección, fármacos con alta carga anticolinérgica Beers, dolor, hipoxia, estreñimiento) son la primera línea y el tratamiento definitivo; la sujeción y las sondas innecesarias empeoran el delirium.

**Descarte de distractores:**
- **B):** La sujeción física e inmovilización prolongan el delirium y aumentan riesgo de caídas, úlceras y tromboembolia.
- **C):** Las benzodiacepinas (salvo abstinencia alcohólica o por BZD) precipitan y agravan el delirium en el adulto mayor.
- **D):** Suspender bruscamente levodopa desencadena síndrome neuroléptico-like/acinesia rígida aguda.

### enarm_mi_c023_r3 (tratamiento · dificil)

**Si persistiera agitación intensa con peligro físico pese a medidas no farmacológicas en este paciente con enfermedad de Parkinson (o en demencia por cuerpos de Lewy), ¿qué conducta farmacológica es correcta y qué está CONTRAINDICADO (Beers 2023 / Geri Assist)?**

- **A)** Indicar haloperidol IM 5 mg c/6 h como fármaco de elección por su mínima afinidad extrapiramidal en Parkinson y cuerpos de Lewy
- ✅ **B)** Evitar haloperidol y antipsicóticos típicos por bloqueo dopaminérgico D2 grave que desencadena rigidez extrema/parkinsonismo grave; de requerirse rescate excepcional, quetiapina en dosis baja es preferida (vigilando riesgo QTc/cerebrovascular)
- **C)** Administrar metoclopramida IV para controlar la agitación motora por ser inocua en ganglios basales
- **D)** Indicar difenhidramina IV como sedante anticolinérgico seguro en adultos mayores con delirium

**Explicación:** En enfermedad de Parkinson y demencia por cuerpos de Lewy existe hipersensibilidad grave al bloqueo dopaminérgico D2: los criterios de Beers 2023 y el algoritmo geriátrico indican evitar haloperidol y antipsicóticos típicos (riesgo de rigidez extrema y acinesia). Solo si fallan las medidas no farmacológicas y existe peligro físico inminente se considera rescate mínimo con quetiapina en dosis baja, vigilando riesgo QTc y cerebrovascular.

**Descarte de distractores:**
- **A):** El haloperidol y los antipsicóticos típicos tienen potente bloqueo D2 y precipitan rigidez extrema y parkinsonismo grave en Parkinson y demencia por cuerpos de Lewy.
- **C):** La metoclopramida cruza la barrera hematoencefálica, bloquea receptores D2 centrales y empeora drásticamente el parkinsonismo.
- **D):** La difenhidramina tiene carga anticolinérgica elevada (criterios de Beers 2023) y empeora el delirium.

## 24. enarm_mi_c024 — Infectología · VIH y neumonía por Pneumocystis jirovecii

**Troncal:** mi · **Idioma:** es · **GPC:** NIH/HIVMA/IDSA Opportunistic Infections Guidelines (2024) · GPC SSA/IMSS VIH/SIDA (clave y año POR PRECISAR) · **NOM:** NOM-010-SSA2-2023 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Hombre de 34 años con diagnóstico reciente de VIH sin tratamiento antirretroviral y recuento de linfocitos T CD4+ de 68 células/mm³. Consulta por disnea progresiva de 3 semanas de evolución, tos seca no productiva y febrícula. Exploración: FR 28 rpm, SpO2 84 % aire ambiente que cae a 78 % con deambulación, auscultación casi limpia; LDH sérica de 640 U/L. Radiografía de tórax con infiltrados intersticiales reticulares bilaterales simétricos «en alas de mariposa».

### enarm_mi_c024_r1 (diagnostico · facil)

**Con CD4 < 200 células/mm³, disnea subaguda, tos seca, desaturación con el esfuerzo, LDH muy elevada e infiltrado intersticial bilateral, ¿cuál es el diagnóstico etiológico más probable?**

- **A)** Neumonía neumocócica lobar aguda clásica únicamente
- **B)** Aspergiloma pulmonar simple sin inmunocompromiso
- ✅ **C)** Neumonía por Pneumocystis jirovecii (PCP)
- **D)** Bronquiolitis obliterante por reflujo

**Explicación:** Pneumocystis jirovecii es una infección oportunista clásica con CD4 < 200 células/mm³ que produce neumonía intersticial subaguda (disnea progresiva, tos seca, hipoxemia desproporcionada al examen pulmonar, LDH elevada e infiltrados perihiliares bilaterales en vidrio despulido en TC).

**Descarte de distractores:**
- **A):** El neumococo suele dar inicio agudo con tos purulenta, fiebre alta, dolor pleurítico y consolidación lobar focal.
- **B):** El aspergiloma aparece dentro de cavernas pulmonares previas con imagen en media luna móvil.
- **D):** La bronquiolitis por reflujo no explica cuadro oportunista típico con CD4 68 y LDH 640.

### enarm_mi_c024_r2 (tratamiento · media)

**Gasometría arterial aire ambiente: PaO2 56 mmHg (gradiente alvéolo-arterial de 46 mmHg). Además de trimetoprima-sulfametoxazol (TMP-SMX) a dosis terapéutica alta por 21 días, ¿qué fármaco coadyuvante reduce significativamente insuficiencia respiratoria y mortalidad?**

- **A)** Azitromicina intravenosa en dosis única
- **B)** Fluconazol oral 200 mg cada 24 h
- **C)** Anfotericina B desoxicolato porque es un hongo atípico
- ✅ **D)** Corticosteroide sistémico temprano (prednisona 40 mg c/12 h × 5 d, luego descenso hasta día 21), indicado siempre que PaO2 < 70 mmHg o gradiente A-a ≥ 35 mmHg

**Explicación:** TMP-SMX (15–20 mg/kg/día del componente TMP en 3–4 dosis × 21 días) es el fármaco de elección independientemente de la gravedad. Cuando existe hipoxemia moderada-grave (PaO2 < 70 mmHg o gradiente A-a ≥ 35 mmHg), agregar prednisona dentro de las primeras 72 h frena el daño inflamatorio alveolar tras la lisis del microorganismo y disminuye mortalidad e intubación.

**Descarte de distractores:**
- **A):** La azitromicina no trata Pneumocystis jirovecii.
- **B):** Aunque P. jirovecii se clasifica taxonómicamente como hongo atípico, carece de ergosterol en membrana y NO responde a azoles ni anfotericina B.
- **C):** Anfotericina B no tiene actividad frente a P. jirovecii.

### enarm_mi_c024_r3 (prevencion · dificil)

**¿En qué umbral de linfocitos T CD4+ se indica profilaxis primaria contra neumonía por Pneumocystis jirovecii con TMP-SMX?**

- ✅ **A)** CD4 < 200 células/mm³ (o < 14 %, o antecedente de candidiasis orofaríngea / infección definitoria de SIDA)
- **B)** CD4 < 500 células/mm³ en todos los pacientes con VIH
- **C)** Solo cuando los CD4 caen por debajo de 50 células/mm³ (ese es el umbral para complejo MAC si no inicia TAR)
- **D)** Nunca se indica profilaxis primaria antes de presentar un primer episodio

**Explicación:** La profilaxis primaria frente a PCP con TMP-SMX (1 tableta doble 160/800 mg diaria o 3 veces/semana) inicia con CD4 < 200 células/mm³ (< 14 % o candidiasis oral) y se mantiene hasta lograr CD4 > 200/mm³ sostenidos por ≥ 3 meses con terapia antirretroviral.

**Descarte de distractores:**
- **B):** Entre 200 y 500 CD4 el riesgo de PCP es muy bajo y no requiere profilaxis primaria.
- **C):** El umbral < 50 células/mm³ corresponde históricamente a profilaxis frente a Mycobacterium avium complex (MAC) si no se suprime carga viral con TAR.
- **D):** Esperar el primer episodio expone al paciente a falla respiratoria potencialmente mortal evitable.

## 25. enarm_mi_c025 — Reumatología · Arteritis de células gigantes (temporal)

**Troncal:** mi · **Idioma:** es · **GPC:** EULAR Recommendations for Large Vessel Vasculitis (2018/2023) · ACR Giant Cell Arteritis Guideline (2021) · DECISIONES-MEDICO fila 35 · **NOM:** — · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Mujer de 72 años con dolor progresivo de cintura escapular y pélvica matutino de 2 meses. Consulta ahora por cefalea hemicraneal temporal derecha nueva de 10 días de evolución, dolor en músculos masticatorios al comer carne (claudicación mandibular) y dos episodios breves de pérdida visual monocular indolora transitoria (amaurosis fugaz) hoy. A la exploración: arteria temporal derecha engrosada, tortuosa y dolorosa; VSG 98 mm/h.

### enarm_mi_c025_r1 (diagnostico · facil)

**En una paciente mayor de 50 años con polimialgia reumática, cefalea temporal nueva, claudicación mandibular, amaurosis fugaz y VSG muy elevada, ¿qué entidad sospecha?**

- **A)** Migraña con aura típica de debut tardío sin riesgo isquémico
- ✅ **B)** Arteritis de células gigantes (arteritis de la temporal)
- **C)** Neuralgia esencial del trigémino
- **D)** Sinusitis frontal crónica no complicada

**Explicación:** La arteritis de células gigantes es una vasculitis granulomatosa de grandes vasos casi exclusiva de > 50 años (asociada en ~40–50 % a polimialgia reumática). La claudicación mandibular es muy específica y la amaurosis fugaz anuncia riesgo inminente de neuritis óptica isquémica anterior y ceguera irreversible.

**Descarte de distractores:**
- **A):** Una cefalea nueva en > 50 años con VSG de 98, claudicación mandibular y pérdida visual exige descartar vasculitis antes que atribuirla a migraña.
- **C):** La neuralgia trigeminal produce paroxismos lancinantes breves sin signos inflamatorios sistémicos ni amaurosis.
- **D):** La sinusitis no explica claudicación mandibular, arteria temporal dolorosa ni VSG ~100 mm/h.

### enarm_mi_c025_r2 (tratamiento · media)

**¿Cuál es la conducta inmediata PRIORITARIA para prevenir ceguera permanente (DECISIONES-MEDICO fila 35)?**

- **A)** Esperar el resultado de la biopsia de arteria temporal (7–14 días) antes de iniciar esteroide para no alterar la histología
- **B)** Administrar sumatriptán oral y citar con neurología en 1 mes
- ✅ **C)** Iniciar DE INMEDIATO corticosteroide en dosis alta: prednisona 1 mg/kg/día (máx. 60 mg/día) —o pulsos de metilprednisolona IV si hay pérdida visual aguda/amaurosis fugaz— y programar la biopsia/ultrasonido después sin retrasar el tratamiento
- **D)** Indicar únicamente ácido acetilsalicílico 100 mg sin esteroides

**Explicación:** Regla de oro clínica (fila 35; EULAR/ACR): NUNCA se espera la biopsia para iniciar el esteroide por el altísimo riesgo de ceguera bilateral irreversible. Se indica prednisona oral 1 mg/kg/día con tope de 60 mg/día (y ante síntomas visuales agudos como amaurosis fugaz o pérdida visual, pulsos iniciales de metilprednisolona IV por 3 días antes de bajar a prednisona máx. 60 mg/día); los cambios histológicos persisten positivos ≥ 1–2 semanas tras iniciar corticoides.

**Descarte de distractores:**
- **A):** Demorar el esteroide hasta obtener biopsia conlleva riesgo altísimo de neuropatía óptica isquémica irreversible en días u horas.
- **B):** Los triptanes son vasoconstrictores contraindicados en riesgo isquémico vascular y sin acción antiinflamatoria.
- **D):** El AAS solo no detiene la arteritis granulomatosa ni previene la oclusión de arterias ciliares posteriores.

### enarm_mi_c025_r3 (estandar_oro · media)

**Una vez iniciado el tratamiento con corticosteroides de inmediato, ¿qué estudio ofrece la confirmación diagnóstica definitiva (estándar de oro) o evaluación vascular temprana recomendada?**

- **A)** Tomografía simple de cráneo sin medio de contraste
- **B)** Electroencefalograma de superficie
- **C)** Determinación aislada de factor reumatoide
- ✅ **D)** Biopsia de arteria temporal unilateral de longitud suficiente (≥ 1–2 cm, evaluando panarteritis granulomatosa con células gigantes) y/o ecografía Doppler temporal con «signo del halo»

**Explicación:** La biopsia de segmento adecuado (≥ 1–2 cm por lesión parcheada / «skip lesions») muestra infiltrado linfocitario transmural y células gigantes multinucleadas (mantiene positividad ~1–2 semanas tras iniciar esteroides); la ecografía Doppler de alta resolución es también herramienta temprana validada (signo del halo hipoecoico por edema de pared).

**Descarte de distractores:**
- **A):** La TC simple no evalúa inflamación de pared de arteria temporal ni sustituye biopsia/Doppler.
- **B):** El EEG no tiene relación con vasculitis de grandes vasos.
- **C):** El factor reumatoide es típicamente negativo en arteritis de células gigantes.

[← Volver al índice](LEEME.md)
