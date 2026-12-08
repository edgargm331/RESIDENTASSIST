# Pediatría — Alto Rendimiento ENARM

**Módulo:** pedi · **Estado:** Borrador · **Archivo:** `apps/enarm/data/pedi-alto-rendimiento.json` · **Casos:** 20 · **Reactivos:** 61 · **F/M/D:** 19/30/12 · **Inglés:** 0

[← Volver al índice](LEEME.md)

## 1. enarm_pedi_c001 — Gastroenterología · Diarrea aguda y deshidratación

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SSA-156-08: Prevención, diagnóstico y tratamiento de diarrea aguda en niños de 2 meses a 5 años en el primer y segundo nivel de atención (actualización GPC-SS-156-24: texto POR PRECISAR) · OMS Tratamiento de la diarrea (planes A, B, C) · **NOM:** NOM-031-SSA2-1999 (numeral 7.2.6.2.1, modificado DOF 26 sep 2006) · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Niño de 18 meses, 10 kg, con evacuaciones líquidas sin sangre (6 al día) desde hace 2 días y 2 vómitos. Está irritable, con ojos hundidos, mucosa oral seca; bebe con avidez cuando se le ofrece agua. El signo del pliegue regresa lentamente. Llenado capilar de 2 segundos, pulsos normales, consciente.

### enarm_pedi_c001_r1 (diagnostico · media)

**¿Cómo se clasifica su estado de hidratación?**

- **A)** Sin deshidratación (Plan A)
- **B)** Deshidratación grave con choque (Plan C)
- **C)** Disentería
- ✅ **D)** Con deshidratación (algún grado), candidato a Plan B

**Explicación:** Dos o más signos de deshidratación (irritable, ojos hundidos, bebe con avidez, pliegue que regresa lentamente) sin datos de choque corresponden a deshidratación (algún grado) y se trata con Plan B.

**Descarte de distractores:**
- **A):** Ya tiene varios signos de deshidratación; el Plan A es para el niño hidratado.
- **B):** No hay choque: está consciente, con llenado capilar y pulsos normales.
- **C):** La disentería se define por sangre visible en las heces, que no tiene.

### enarm_pedi_c001_r2 (tratamiento · media)

**¿Cuál es el manejo indicado?**

- ✅ **A)** Vida Suero Oral a 50–100 mL/kg en 4 horas, fraccionado cada 30 minutos (500–1,000 mL), y revalorar cada hora
- **B)** Carga de solución salina 20 mL/kg IV
- **C)** Loperamida y dieta astringente
- **D)** Ayuno de 24 horas

**Explicación:** El Plan B se da en la unidad de salud con Vida Suero Oral a 50–100 mL/kg en 4 horas, en tomas fraccionadas cada 30 minutos (NOM-031-SSA2-1999, numeral 7.2.6.2.1, modificado en 2006; la OMS calcula 75 mL/kg). Si vomita, se espera 10 minutos y se sigue más despacio. Al terminar se revalora y se pasa a Plan A.

**Descarte de distractores:**
- **B):** La vía IV se reserva para choque (Plan C) o falla de la vía oral.
- **C):** La loperamida está contraindicada en niños pequeños; no hay dieta astringente que trate la deshidratación.
- **D):** El ayuno empeora la nutrición; se debe continuar la alimentación.

### enarm_pedi_c001_r3 (prevencion · dificil)

**Al egresar, además de seguir alimentándolo, ¿qué suplemento reduce la duración del episodio y las recurrencias?**

- **A)** Vitamina A
- **B)** Hierro
- **C)** Probiótico obligatorio en todos los casos
- ✅ **D)** Zinc 20 mg al día por 10 a 14 días

**Explicación:** La OMS y las guías mexicanas recomiendan zinc (10 mg/día en menores de 6 meses y 20 mg/día en mayores) por 10–14 días: reduce la duración y la gravedad del episodio y las diarreas en los siguientes meses.

**Descarte de distractores:**
- **A):** La vitamina A se da en sarampión o deficiencia, no como tratamiento de la diarrea.
- **B):** El hierro no acorta la diarrea y se pospone en la fase aguda.
- **C):** Algunos probióticos pueden ayudar, pero no son obligatorios ni sustituyen al zinc.

## 2. enarm_pedi_c002 — Neumología · Crup (laringotraqueobronquitis)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS: Diagnóstico y tratamiento de la laringotraqueítis aguda en pacientes mayores de 3 meses hasta 15 años (año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias

> Niña de 2 años con rinorrea de 2 días; esta noche inicia tos «perruna», disfonía y estridor inspiratorio que persiste en reposo. Temperatura 38.0 °C, FR 38 rpm, tiraje supraesternal moderado, SpO2 94 % al aire ambiente. Está alerta, sin babeo, acepta líquidos.

### enarm_pedi_c002_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico más probable?**

- **A)** Epiglotitis
- ✅ **B)** Crup (laringotraqueobronquitis) moderado
- **C)** Aspiración de cuerpo extraño
- **D)** Absceso retrofaríngeo

**Explicación:** Pródromo viral, tos perruna, disfonía y estridor inspiratorio en un niño de 6 meses a 3 años son típicos de crup (parainfluenza). El estridor en reposo con tiraje lo clasifica como moderado (escala de Westley).

**Descarte de distractores:**
- **A):** La epiglotitis da fiebre alta, aspecto tóxico, babeo y posición en trípode, sin tos perruna.
- **C):** El cuerpo extraño es de inicio súbito con atragantamiento y sin pródromo febril.
- **D):** El absceso retrofaríngeo da fiebre alta, odinofagia, rigidez de cuello y babeo.

### enarm_pedi_c002_r2 (tratamiento · media)

**¿Cuál es el tratamiento indicado?**

- **A)** Salbutamol nebulizado
- **B)** Amoxicilina oral
- **C)** Intubación inmediata
- ✅ **D)** Dexametasona 0.6 mg/kg dosis única (máximo 16 mg) más epinefrina nebulizada

**Explicación:** Todo crup se trata con dexametasona dosis única (0.15–0.6 mg/kg VO o IM; en moderado o grave se usa 0.6 mg/kg, máximo 16 mg). Con estridor en reposo se agrega epinefrina nebulizada (L-epinefrina 1:1000, 0.5 mL/kg, máximo 5 mL).

**Descarte de distractores:**
- **A):** El crup es obstrucción alta; los broncodilatadores no actúan ahí.
- **B):** Es una infección viral: el antibiótico no está indicado.
- **C):** No hay datos de falla respiratoria inminente (letargia, cianosis, agotamiento).

### enarm_pedi_c002_r3 (complicacion · dificil)

**Media hora después de la epinefrina el estridor en reposo desaparece. ¿Cuál es la conducta?**

- ✅ **A)** Observar al menos 2–4 horas por posible efecto de rebote antes de decidir el egreso
- **B)** Egreso inmediato
- **C)** Repetir epinefrina cada hora en casa
- **D)** Radiografía de cuello obligatoria antes de egresar

**Explicación:** El efecto de la epinefrina dura ~2 horas; se observa al menos 2–4 h después de la última dosis. Si el estridor en reposo reaparece o requiere más dosis, se hospitaliza.

**Descarte de distractores:**
- **B):** Egresar sin observación arriesga el rebote de obstrucción en casa.
- **C):** La epinefrina nebulizada no se usa en domicilio.
- **D):** El diagnóstico es clínico; la radiografía (signo de la torre o aguja) no es necesaria en un cuadro típico.

## 3. enarm_pedi_c003 — Reumatología · Enfermedad de Kawasaki

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-395-10: Diagnóstico y tratamiento de la enfermedad de Kawasaki (síndrome mucocutáneo linfonodular) (año de actualización POR PRECISAR) · AHA 2024 (Jone, Circulation 2024;150:e481) · AHA 2017 · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** —

> Niño de 3 años con fiebre de 39–40 °C desde hace 6 días que no cede con antipiréticos. Presenta conjuntivitis bilateral sin secreción, labios rojos y fisurados, lengua «en fresa», exantema polimorfo en tronco, edema indurado de manos y pies, y una adenopatía cervical unilateral de 2 cm. Leucocitos 16,000, PCR elevada, plaquetas 480,000.

### enarm_pedi_c003_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico más probable?**

- **A)** Escarlatina
- **B)** Sarampión
- ✅ **C)** Enfermedad de Kawasaki
- **D)** Síndrome de Stevens-Johnson

**Explicación:** Fiebre ≥ 5 días más al menos 4 de 5 criterios (conjuntivitis no exudativa, cambios orales, exantema, cambios en extremidades, adenopatía cervical ≥ 1.5 cm) establece Kawasaki completo.

**Descarte de distractores:**
- **A):** La escarlatina da exantema en lija con faringitis estreptocócica y no conjuntivitis.
- **B):** El sarampión tiene pródromo con tos, coriza, conjuntivitis y manchas de Koplik; exantema cefalocaudal.
- **D):** El Stevens-Johnson se asocia a fármacos, con lesiones mucosas erosivas y desprendimiento epidérmico.

### enarm_pedi_c003_r2 (tratamiento · media)

**¿Cuál es el tratamiento de elección?**

- **A)** Prednisona oral sola
- ✅ **B)** Inmunoglobulina intravenosa 2 g/kg en infusión única más ácido acetilsalicílico
- **C)** Penicilina benzatínica
- **D)** Ibuprofeno a dosis antiinflamatoria

**Explicación:** La IGIV 2 g/kg en 10–12 h, idealmente en los primeros 10 días de fiebre, reduce los aneurismas coronarios. Se agrega AAS 80–100 mg/kg/día en 4 dosis hasta 48 h sin fiebre (GPC IMSS-395-10; la AHA 2024 acepta 30–50 mg/kg/día) y después 3–5 mg/kg/día en una dosis por 6–8 semanas si no hay daño coronario. Ni la GPC ni la AHA fijan un tope en mg para la dosis baja (en la práctica 81–100 mg/día: POR PRECISAR). Kawasaki es una de las pocas indicaciones de AAS en niños.

**Descarte de distractores:**
- **A):** Los esteroides solos no son primera línea; se consideran en alto riesgo o resistencia a IGIV.
- **C):** No es una infección estreptocócica.
- **D):** El ibuprofeno interfiere con el efecto antiplaquetario del AAS y no previene aneurismas.

### enarm_pedi_c003_r3 (complicacion · media)

**¿Qué complicación debe buscarse y con qué estudio?**

- ✅ **A)** Aneurismas de arterias coronarias, con ecocardiograma al diagnóstico y a las 1–2 y 4–6 semanas
- **B)** Glomerulonefritis, con examen general de orina semanal
- **C)** Hepatitis fulminante, con pruebas de función hepática diarias
- **D)** Artritis séptica, con artrocentesis

**Explicación:** Sin tratamiento, hasta 25 % desarrolla aneurismas coronarios (principal causa de cardiopatía adquirida en niños de países desarrollados). El ecocardiograma se hace al diagnóstico y se repite a las 1–2 y 4–6 semanas.

**Descarte de distractores:**
- **B):** La afectación renal no es la complicación característica.
- **C):** Puede haber elevación leve de transaminasas, pero la hepatitis fulminante no es la complicación clave.
- **D):** La artritis de Kawasaki es inflamatoria y autolimitada, no séptica.

## 4. enarm_pedi_c004 — Infectología · Enfermedades exantemáticas

**Troncal:** pedi · **Idioma:** es · **GPC:** SSA: Manual de procedimientos estandarizados para la vigilancia epidemiológica de las enfermedades prevenibles por vacunación (año POR PRECISAR) · OMS Sarampión: vitamina A · **NOM:** NOM-017-SSA2-2012 · NOM-036-SSA2-2012 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom, salud_publica

> Niña de 4 años sin vacunas registradas en su cartilla. Desde hace 4 días tiene fiebre de 39.5 °C, tos, rinorrea y ojos rojos con lagrimeo. Hoy aparece un exantema maculopapular que inició detrás de las orejas y en la cara y se extiende hacia el tronco. En la mucosa de las mejillas se ven puntos blanquecinos sobre fondo eritematoso.

### enarm_pedi_c004_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico más probable?**

- **A)** Rubéola
- **B)** Exantema súbito
- ✅ **C)** Sarampión
- **D)** Eritema infeccioso

**Explicación:** Pródromo con fiebre alta, tos, coriza y conjuntivitis («las tres C»), manchas de Koplik y exantema cefalocaudal que inicia retroauricular son característicos del sarampión.

**Descarte de distractores:**
- **A):** La rubéola es más leve, con adenopatías retroauriculares y occipitales y sin Koplik.
- **B):** En el exantema súbito el exantema aparece cuando cede la fiebre, en lactantes.
- **D):** El eritema infeccioso da mejillas «abofeteadas» y exantema reticulado, con poca fiebre.

### enarm_pedi_c004_r2 (salud_publica · media)

**¿Cuál es la acción de vigilancia epidemiológica correspondiente?**

- **A)** Notificación semanal en el informe de rutina
- ✅ **B)** Notificación inmediata como caso probable de enfermedad febril exantemática, con toma de muestras para confirmación
- **C)** Solo notificar si se confirma por laboratorio
- **D)** No requiere notificación en niños

**Explicación:** El sarampión es de notificación inmediata (dentro de las primeras 24 h) desde la sospecha; se toman muestras (suero y exudado faríngeo/orina, según el manual vigente) y se inicia el estudio de brote y bloqueo vacunal.

**Descarte de distractores:**
- **A):** La notificación semanal es para padecimientos de menor riesgo; el sarampión es inmediato.
- **C):** Esperar la confirmación retrasa el cerco epidemiológico.
- **D):** La obligación de notificar no depende de la edad.

### enarm_pedi_c004_r3 (tratamiento · dificil)

**Además del manejo de soporte, ¿qué tratamiento reduce la morbimortalidad?**

- ✅ **A)** Vitamina A 200,000 UI VO, dos dosis en días consecutivos
- **B)** Aciclovir oral
- **C)** Amoxicilina profiláctica
- **D)** Inmunoglobulina intravenosa

**Explicación:** La OMS recomienda vitamina A en todo niño con sarampión: < 6 meses 50,000 UI, 6–11 meses 100,000 UI y ≥ 12 meses 200,000 UI, dos dosis con 24 h de diferencia (tercera dosis a las 2–4 semanas si hay signos oculares de deficiencia).

**Descarte de distractores:**
- **B):** El aciclovir no tiene efecto sobre el virus del sarampión.
- **C):** Los antibióticos se usan si hay complicación bacteriana, no como profilaxis rutinaria.
- **D):** La inmunoglobulina se usa como profilaxis posexposición en susceptibles de alto riesgo, no como tratamiento.

### enarm_pedi_c004_r4 (complicacion · media)

**¿Cuál es la complicación que causa la mayoría de las muertes por sarampión en niños?**

- **A)** Otitis media aguda
- **B)** Encefalitis aguda
- **C)** Panencefalitis esclerosante subaguda
- ✅ **D)** Neumonía

**Explicación:** La neumonía (viral o bacteriana secundaria) es la principal causa de muerte por sarampión. La otitis media es la complicación más frecuente, pero rara vez mortal.

**Descarte de distractores:**
- **A):** La otitis media es la complicación más frecuente, no la más letal.
- **B):** La encefalitis aguda es grave pero mucho menos frecuente.
- **C):** La PEES es tardía (años después) y rara.

## 5. enarm_pedi_c005 — Neonatología · Tamiz neonatal

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC: Tamiz, diagnóstico y tratamiento del hipotiroidismo congénito en el primer nivel de atención (año POR PRECISAR) · Lineamiento técnico de tamiz neonatal SSA · **NOM:** NOM-034-SSA2-2013 · NOM-007-SSA2-2016 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Recién nacido de 6 días, de término, alimentado al seno materno, asintomático. El laboratorio estatal informa tamiz neonatal (sangre de talón tomada al tercer día) con TSH por arriba del punto de corte. La exploración muestra fontanela posterior amplia y hernia umbilical pequeña.

### enarm_pedi_c005_r1 (estudio_inicial · facil)

**¿Cuál es el siguiente paso diagnóstico?**

- **A)** Repetir el tamiz en un mes
- **B)** Gammagrama tiroideo antes de cualquier otra acción
- ✅ **C)** Perfil tiroideo sérico confirmatorio (TSH y T4 libre) de inmediato
- **D)** Ultrasonido de tiroides y esperar resultados para decidir

**Explicación:** Un tamiz sospechoso se confirma con TSH y T4 libre en suero lo antes posible. Si se confirma, el tratamiento no se retrasa por estudios de imagen (gammagrama o ultrasonido), que pueden hacerse después.

**Descarte de distractores:**
- **A):** Esperar un mes retrasa el tratamiento y daña el neurodesarrollo.
- **B):** El gammagrama ayuda a conocer la causa, pero no debe retrasar el inicio de levotiroxina.
- **D):** El ultrasonido es complementario y tampoco debe retrasar el tratamiento.

### enarm_pedi_c005_r2 (tratamiento · media)

**Se confirma TSH alta con T4 libre baja. ¿Cuál es el tratamiento?**

- ✅ **A)** Levotiroxina 10–15 µg/kg/día por vía oral, iniciada de inmediato
- **B)** Liotironina intravenosa
- **C)** Levotiroxina 1–2 µg/kg/día (dosis de adulto)
- **D)** Observación y nuevo perfil en 3 meses

**Explicación:** La levotiroxina a 10–15 µg/kg/día normaliza rápido la T4; la tableta se tritura y se da con poca agua o leche materna, sin mezclar con soya, hierro o calcio. Se vigila TSH y T4 libre a las 2 y 4 semanas.

**Descarte de distractores:**
- **B):** La liotironina IV no es el tratamiento de mantenimiento del hipotiroidismo congénito.
- **C):** 1–2 µg/kg/día es dosis de adulto, insuficiente en el neonato.
- **D):** Observar sin tratar produce daño neurológico irreversible.

### enarm_pedi_c005_r3 (pronostico · media)

**¿Qué factor determina principalmente el pronóstico neurológico?**

- **A)** El sexo del paciente
- ✅ **B)** La edad de inicio del tratamiento (idealmente antes de las 2 semanas de vida)
- **C)** El peso al nacer
- **D)** El tipo de alimentación

**Explicación:** Iniciar levotiroxina en las primeras 2 semanas con dosis adecuada se asocia a desarrollo intelectual normal; el retraso aumenta el riesgo de discapacidad intelectual. Por eso el tamiz se toma entre el 3.er y 5.º día.

**Descarte de distractores:**
- **A):** El sexo no modifica el pronóstico neurológico.
- **C):** El peso al nacer no es el determinante principal.
- **D):** El tipo de alimentación no cambia el pronóstico si el tratamiento es oportuno.

## 6. enarm_pedi_c006 — Neumología · Bronquiolitis aguda en lactante

**Troncal:** pedi · **Idioma:** es · **GPC:** AAP Clinical Practice Guideline: Diagnosis, Management, and Prevention of Bronchiolitis (2014) · GPC IMSS bronquiolitis en niños (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Lactante masculino de 4 meses, sin antecedentes perinatales de relevancia, con esquema de vacunación vigente. Inicia hace 3 días con rinorrea hialina y febrícula de 37.8 °C; hoy presenta tos, taquipnea y rechazo parcial a las tomas. FC 138 lpm, FR 54 rpm, SpO2 94 % al aire ambiente, tiraje intercostal leve, sibilancias espiratorias y estertores finos bilaterales.

### enarm_pedi_c006_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico clínico más probable?**

- **A)** Crisis asmática persistente grave
- **B)** Laringotraqueobronquitis (crup viral)
- ✅ **C)** Bronquiolitis aguda
- **D)** Neumonía bacteriana lobar

**Explicación:** El primer episodio agudo de infección respiratoria baja en menores de 2 años, precedido de pródromo viral superior seguido de taquipnea, sibilancias y estertores finos, corresponde clínicamente a bronquiolitis aguda (virus sincicial respiratorio como agente más común).

**Descarte de distractores:**
- **A):** En un lactante de 4 meses con primer episodio sibilante febril no se establece diagnóstico de asma.
- **B):** El crup se manifiesta con estridor inspiratorio y tos traqueal (perruna) por obstrucción de vía aérea superior.
- **D):** La fiebre discreta con sibilancias difusas y estertores bilaterales orienta a bronquiolitis viral, no a consolidación lobar.

### enarm_pedi_c006_r2 (tratamiento · media)

**¿Cuál es la base del tratamiento según la evidencia vigente (AAP 2014)?**

- ✅ **A)** Medidas de soporte: aspiración suave de secreciones nasales, asegurar hidratación y vigilar signos de alarma (oxígeno solo si SpO2 < 90 %)
- **B)** Salbutamol nebulizado de rutina y dexametasona oral por 5 días
- **C)** Amoxicilina empírica por 7 días para prevenir sobreinfección
- **D)** Adrenalina nebulizada en horario fijo cada 4 horas en domicilio

**Explicación:** La guía AAP 2014 establece que la piedra angular es el manejo de soporte (higiene nasal suave, hidratación y oxígeno suplementario si la saturación cae por debajo de 90 %); no se recomiendan broncodilatadores, corticoides sistémicos ni antibióticos de rutina.

**Descarte de distractores:**
- **B):** Ni el salbutamol ni los corticoides sistémicos reducen la estancia hospitalaria o mejoran desenlaces en bronquiolitis típica.
- **C):** La bronquiolitis es viral; los antibióticos profilácticos aumentan efectos adversos sin beneficio clínico.
- **D):** La adrenalina nebulizada no debe administrarse de rutina ni en horario ambulatorio en bronquiolitis.

### enarm_pedi_c006_r3 (estudio_inicial · media)

**Respecto a los estudios auxiliares en este lactante con cuadro clínico típico y SpO2 de 94 %, ¿cuál es la conducta adecuada?**

- **A)** Solicitar radiografía de tórax, biometría hemática y proteína C reactiva a todo lactante
- **B)** Realizar gasometría arterial de ingreso
- **C)** Tomar panel viral múltiple como requisito para decidir manejo
- ✅ **D)** El diagnóstico es clínico y no se requieren radiografía de tórax ni laboratorios de rutina

**Explicación:** Según AAP 2014, el diagnóstico y la gravedad de la bronquiolitis se evalúan mediante historia clínica y exploración física; no se solicitan radiografías ni estudios de laboratorio de rutina salvo duda diagnóstica o evolución grave/atípica.

**Descarte de distractores:**
- **A):** La radiografía rutinaria con frecuencia muestra atelectasias subsegmentarias que inducen uso innecesario de antibióticos.
- **B):** La gasometría arterial es dolorosa y se reserva para dificultad respiratoria grave o sospecha de falla ventilatoria.
- **C):** Las pruebas virales de rutina no cambian la conducta terapéutica de soporte en el paciente típico.

## 7. enarm_pedi_c007 — Nefrología · Infección de vías urinarias en menor de 3 meses

**Troncal:** pedi · **Idioma:** es · **GPC:** AAP Clinical Practice Guideline: Urinary Tract Infection (2011, reafirmada 2016) · GPC IMSS infección de vías urinarias en pediatría (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias

> Lactante femenino de 6 semanas de vida, nacida de término sin complicaciones. Acude a urgencias por fiebre de 38.6 °C de 24 horas de evolución, irritabilidad y rechazo parcial al seno materno, sin foco respiratorio ni exantema. Peso 4.2 kg, FC 160 lpm, llenado capilar de 2 segundos. Examen general de orina preliminar sugestivo de infección urinaria (esterasa leucocitaria positiva y nitritos positivos).

### enarm_pedi_c007_r1 (estudio_inicial · facil)

**¿Cómo debe obtenerse la muestra de orina para el urocultivo confirmatorio antes de iniciar antibióticos?**

- **A)** Mediante bolsa recolectora adhesiva estéril por ser menos invasiva
- ✅ **B)** Por cateterismo vesical estéril o punción suprapúbica
- **C)** Esperar emisión espontánea en pañal para enviarla a cultivo
- **D)** Iniciar antibiótico y tomar el urocultivo 48 horas después

**Explicación:** Para diagnosticar con certeza infección urinaria en el lactante febril que no controla esfínteres, la muestra para urocultivo debe obtenerse por cateterismo vesical o punción suprapúbica antes de iniciar el antibiótico (AAP 2011/2016); en menores de 3 meses se toman además hemocultivo y reactantes.

**Descarte de distractores:**
- **A):** La bolsa recolectora tiene altísima tasa de contaminación y falsos positivos; solo sirve si el examen general es negativo.
- **C):** Exprimir o recolectar orina del pañal contamina la muestra con flora perineal.
- **D):** Iniciar antibiótico antes del cultivo esteriliza la orina e impide identificar el microorganismo y su sensibilidad.

### enarm_pedi_c007_r2 (tratamiento · media)

**Con sospecha fundada de infección de vías urinarias febril a las 6 semanas de edad, ¿cuál es la conducta terapéutica obligada?**

- **A)** Alta a domicilio con amoxicilina-clavulanato vía oral
- **B)** Alta con cefixima vía oral y cita en consulta externa en 72 horas
- **C)** Observación sin antibióticos hasta contar con el resultado del cultivo
- ✅ **D)** Hospitalización e inicio de antibioticoterapia parenteral empírica (prohibido manejo ambulatorio oral en < 3 meses)

**Explicación:** Todo lactante menor de 3 meses con infección urinaria febril requiere hospitalización y antibiótico intravenoso empírico por riesgo elevado de bacteriemia, urosepsis y lesión renal (criterio bloqueado para receta oral en Pedi Assist, fila 67; AAP 2011/2016).

**Descarte de distractores:**
- **A):** La vía oral ambulatoria está contraindicada en menores de 3 meses por absorción impredecible y riesgo de sepsis.
- **B):** Citar en 72 horas con manejo oral expone al lactante a sepsis grave o choque séptico.
- **C):** Retrasar el antibiótico en un menor de 3 meses febril con sospecha urinaria aumenta riesgo de daño renal y sepsis.

### enarm_pedi_c007_r3 (complicacion · dificil)

**Tras confirmar urocultivo positivo y lograr mejoría clínica inicial, ¿qué estudio de imagen está indicado en todo lactante tras su primera infección urinaria febril?**

- **A)** Tomografía abdominopélvica contrastada de rutina
- **B)** Pielografía intravenosa inmediata
- ✅ **C)** Ultrasonido renal y de vías urinarias (reservando cistouretrografía miccional para ultrasonido alterado, cuadro atípico o recurrencia)
- **D)** Ningún estudio de imagen en el primer episodio

**Explicación:** La guía AAP (2011/2016) indica ultrasonido renal y vesical tras la primera IVU febril para detectar anomalías obstructivas o hidronefrosis; la cistouretrografía miccional se indica si el ultrasonido muestra alteraciones, ante cuadros atípicos o infecciones recurrentes.

**Descarte de distractores:**
- **A):** La tomografía expone a radiación innecesaria y no es el estudio inicial de escrutinio anatómico.
- **B):** La pielografía intravenosa ha sido reemplazada por el ultrasonido y estudios de medicina nuclear cuando se requieren.
- **D):** En lactantes febriles con IVU confirmada sí se requiere valoración anatómica inicial mediante ultrasonido.

## 8. enarm_pedi_c008 — Urgencias pediátricas · Anafilaxia en pediatría

**Troncal:** pedi · **Idioma:** es · **GPC:** WAO Anaphylaxis Guidance (2020) · GPC IMSS diagnóstico y tratamiento de la anafilaxia (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias

> Niño de 5 años, peso 18 kg, sin antecedentes cardiovasculares. Diez minutos después de ingerir crema de cacahuate presenta urticaria generalizada, angioedema labial, disfonía, estridor inspiratorio y taquipnea. TA 82/50 mmHg, FC 146 lpm, FR 34 rpm, SpO2 91 % al aire ambiente.

### enarm_pedi_c008_r1 (tratamiento · facil)

**¿Cuál es la primera intervención farmacológica y la dosis correcta para este paciente de 18 kg?**

- ✅ **A)** Adrenalina intramuscular (1 mg/mL, 1:1,000) a 0.01 mg/kg = 0.18 mg (0.18 mL) en cara anterolateral del muslo
- **B)** Hidrocortisona intravenosa seguida de difenhidramina oral antes de considerar adrenalina
- **C)** Adrenalina intravenosa en bolo rápido de 1 mg de inicio
- **D)** Salbutamol inhalado como monoterapia inicial

**Explicación:** La adrenalina intramuscular en la cara anterolateral del muslo (músculo vasto lateral) es el tratamiento de primera línea e insustituible en anafilaxia: 0.01 mg/kg de solución 1:1,000 (18 kg → 0.18 mg = 0.18 mL) de inmediato (WAO 2020).

**Descarte de distractores:**
- **B):** Retrasar la adrenalina por aplicar primero corticoides o antihistamínicos aumenta la mortalidad en anafilaxia.
- **C):** La adrenalina en bolo intravenoso directo de 1 mg conlleva riesgo mortal de arritmias e hipertensión grave.
- **D):** Los broncodilatadores inhalados no revierten el edema laríngeo ni el choque distributivo de la anafilaxia.

### enarm_pedi_c008_r2 (tratamiento · media)

**¿Cuáles son los topes máximos por dosis de adrenalina intramuscular en anafilaxia según la edad (WAO 2020)?**

- **A)** Tope único de 0.15 mg en cualquier niño menor de 18 años
- **B)** Tope de 1 mg por dosis en todas las edades
- ✅ **C)** Tope de 0.3 mg por dosis en menores de 12 años y 0.5 mg por dosis en ≥ 12 años y adultos (repetible cada 5–15 min)
- **D)** No existe tope por dosis cuando se administra por vía intramuscular

**Explicación:** Conforme a la guía WAO 2020 (homologada en Urgencias, Dermatología y Pediatría de Resident Assist, fila 14), la dosis es 0.01 mg/kg IM con tope máximo de 0.3 mg por dosis en menores de 12 años y de 0.5 mg por dosis en ≥ 12 años y adultos; puede repetirse cada 5–15 min.

**Descarte de distractores:**
- **A):** Los autoinyectores de 0.15 mg son presentaciones fijas para niños pequeños, pero el tope clínico < 12 años es 0.3 mg.
- **B):** La dosis de 1 mg corresponde al paro cardiorrespiratorio intravenoso, no a la anafilaxia intramuscular.
- **D):** Sí existen topes estrictos por dosis (0.3 mg en < 12 años y 0.5 mg en ≥ 12 años) para evitar toxicidad.

### enarm_pedi_c008_r3 (complicacion · media)

**Tras 10 minutos, el estridor desapareció y la TA mejoró después de la adrenalina y oxígeno. ¿Cuál es el papel de los antihistamínicos y corticoides, y qué vigilancia se requiere?**

- **A)** Dar alta inmediata tras aplicar difenhidramina porque la anafilaxia ya se resolvió
- ✅ **B)** Antihistamínicos y corticoides son adyuvantes de segunda línea (alivian piel, no vía aérea ni choque); mantener observación por riesgo de reacción bifásica
- **C)** Sustituir la segunda dosis de adrenalina por metilprednisolona si reaparece hipotensión
- **D)** Dejar al niño en posición erguida forzada aunque presente hipotensión

**Explicación:** Los antihistamínicos H1 mejoran prurito y urticaria, pero nunca tratan edema laríngeo ni hipotensión; los corticoides tampoco actúan en agudo. Tras revertir el cuadro es obligado observar al paciente (varias horas según gravedad y acceso a atención) por riesgo de respuesta bifásica (WAO 2020).

**Descarte de distractores:**
- **A):** El alta inmediata omite el riesgo de reacción bifásica potencialmente mortal horas después del evento inicial.
- **C):** Si recurre compromiso respiratorio o hipotensión se repite adrenalina IM, nunca se sustituye por corticoides.
- **D):** En anafilaxia con inestabilidad se coloca en decúbito supino con piernas elevadas (no sentar o parar bruscamente).

## 9. enarm_pedi_c009 — Neonatología · Ictericia neonatal temprana (< 24 h)

**Troncal:** pedi · **Idioma:** es · **GPC:** AAP Clinical Practice Guideline: Management of Hyperbilirubinemia in the Newborn Infant ≥ 35 Weeks (2022) · GPC IMSS ictericia neonatal (clave y año POR PRECISAR) · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Recién nacido masculino de término (39 semanas de gestación, peso 3,200 g) producto de madre grupo O Rh positivo y padre A Rh positivo. A las 14 horas de vida presenta ictericia evidente en cara y tórax (zona II de Kramer), con adecuada succión y tono muscular normal.

### enarm_pedi_c009_r1 (diagnostico · facil)

**Por el momento de aparición (a las 14 horas de vida), ¿cómo se clasifica esta ictericia y cuál es la causa principal a descartar?**

- ✅ **A)** Ictericia patológica (< 24 h de vida), obligando a descartar enfermedad hemolítica (incompatibilidad ABO o Rh, déficit de G6PD) o sepsis
- **B)** Ictericia fisiológica normal del recién nacido
- **C)** Ictericia tardía asociada a leche materna
- **D)** Atresia de vías biliares extrahepáticas

**Explicación:** Toda ictericia visible en las primeras 24 horas de vida es patológica por definición (AAP 2022) y sugiere hemólisis (aquí madre O con padre A plantea riesgo de incompatibilidad ABO) o infección neonatal; la ictericia fisiológica aparece después de las 24 h.

**Descarte de distractores:**
- **B):** La ictericia fisiológica nunca inicia en las primeras 24 horas de vida.
- **C):** La ictericia por leche materna inicia después de los primeros días (pico entre el día 7 y 14).
- **D):** La atresia biliar causa colestasis (bilirrubina directa elevada y acolia) habitualmente después de las 2 semanas de vida.

### enarm_pedi_c009_r2 (estudio_inicial · media)

**¿Qué estudios iniciales de laboratorio deben solicitarse de inmediato ante ictericia en las primeras 24 horas (AAP 2022)?**

- **A)** Esperar 48 horas para repetir inspección visual clínica
- ✅ **B)** Bilirrubina sérica total y fraccionada urgente (o transcutánea con confirmación sérica), grupo y Rh neonatal, prueba de Coombs directa y biometría hemática con reticulocitos
- **C)** Ultrasonido abdominal exclusivamente para valorar vesícula
- **D)** Únicamente bilirrubina directa al egreso hospitalario

**Explicación:** La estimación visual es imprecisa. Con ictericia < 24 h, la guía AAP 2022 (fila 67) exige medir bilirrubina sérica total urgente junto con estudio inmunohematológico (grupo, Rh, Coombs directo) y frotis/reticulocitos para identificar hemólisis como factor de riesgo de neurotoxicidad.

**Descarte de distractores:**
- **A):** Esperar 48 horas con sospecha de hemólisis expone al recién nacido a hiperbilirrubinemia grave y kernícterus.
- **C):** El ultrasonido hepatobiliar evalúa ictericia colestásica prolongada, no hemólisis aguda en las primeras 24 horas.
- **D):** La bilirrubina en hemólisis es predominantemente indirecta (no conjugada), que es la que cruza la barrera hematoencefálica.

### enarm_pedi_c009_r3 (tratamiento · media)

**La bilirrubina sérica total reporta 13.5 mg/dL a las 16 horas de vida (por arriba del umbral para su edad gestacional con Coombs positivo). ¿Cuál es la conducta inmediata?**

- **A)** Exposición solar indirecta en domicilio y alta hospitalaria
- **B)** Suspender definitivamente la lactancia materna por 2 semanas
- ✅ **C)** Iniciar fototerapia intensiva inmediata según curvas de umbral por edad en horas y vigilar ascenso o signos de encefalopatía (AAP 2022)
- **D)** Administrar fenobarbital oral como primera línea

**Explicación:** Con bilirrubina por arriba del umbral horario (y presencia de factor de riesgo neurotóxico por hemólisis isoimmune/Coombs positivo), la guía AAP 2022 indica fototerapia intensiva inmediata, manteniendo la alimentación al seno materno o hidratación adecuada y vigilando velocidad de ascenso por si requiriera inmunoglobulina/exanguinotransfusión.

**Descarte de distractores:**
- **A):** La exposición solar es ineficaz, insegura (riesgo de quemadura/hipotermia) y contraindicada frente a fototerapia médica (AAP 2022).
- **B):** No debe suspenderse definitivamente la lactancia materna; el aporte frecuente ayuda a disminuir la circulación enterohepática.
- **D):** El fenobarbital no sustituye a la fototerapia en el manejo agudo de hiperbilirrubinemia neonatal.

## 10. enarm_pedi_c010 — Neumología · Crisis asmática pediátrica moderada-grave

**Troncal:** pedi · **Idioma:** es · **GPC:** GINA Global Strategy for Asthma Management and Prevention (2025) · GPC IMSS asma en menores de 18 años (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias

> Niño de 7 años, peso 24 kg, con diagnóstico previo de asma sin apego a tratamiento controlador. Acude a urgencias por dificultad respiratoria progresiva desde hace 6 horas. Habla en frases cortas, presenta sibilancias espiratorias e inspiratorias audibles, tiraje intercostal y supraesternal. FR 36 rpm, FC 128 lpm, SpO2 90 % al aire ambiente.

### enarm_pedi_c010_r1 (tratamiento · facil)

**¿Qué combinación broncodilatadora inicial y oxigenoterapia corresponde en esta crisis moderada-grave (GINA 2025)?**

- **A)** Oxígeno solo si SpO2 < 85 % y aminofilina IV de inicio
- **B)** Salbutamol en dosis única sin broncodilatador anticolinérgico
- **C)** Nebulización con solución salina hipertónica al 3 % sin broncodilatadores
- ✅ **D)** Oxígeno suplementario (meta SpO2 ≥ 94 % en niños), salbutamol inhalado repetido más bromuro de ipratropio 250 mcg cada 20 min por 3 dosis

**Explicación:** En crisis asmática moderada a grave en niños (GINA 2025, fila 67), se administra oxígeno suplementario para mantener SpO2 ≥ 94 % (94–98 % en niños), agonista beta-2 de acción corta (salbutamol) repetido cada 20 min la primera hora y bromuro de ipratropio (250 mcg c/20 min × 3 en crisis moderada-grave) porque reduce hospitalizaciones.

**Descarte de distractores:**
- **A):** En niños la meta de saturación en crisis asmática es ≥ 94 %, y las metilxantinas (aminofilina) tienen margen terapéutico estrecho y no son primera línea.
- **B):** En crisis moderada-grave una sola dosis de salbutamol es insuficiente y omitir ipratropio pierde beneficio sinérgico.
- **C):** La salina hipertónica sin broncodilatadores puede inducir broncoespasmo en el paciente asmático.

### enarm_pedi_c010_r2 (tratamiento · media)

**Además de los broncodilatadores, ¿qué corticoide sistémico y tope diario corresponden para su grupo de edad (7 años, 24 kg)?**

- **A)** Budesonida inhalada a dosis bajas en lugar de vía oral
- ✅ **B)** Prednisolona 1–2 mg/kg/día vía oral en la primera hora, respetando tope GINA de 40 mg/día para edad 6–11 años
- **C)** Dexametasona 2 mg/kg/día sin tope máximo
- **D)** Diferir el corticoide 24 horas hasta ver si requiere hospitalización

**Explicación:** Los corticoides sistémicos tempranos (en la primera hora) reducen recaídas y hospitalizaciones. Conforme al esquema GINA adoptado en Pedi Assist (fila 67): prednisolona 1–2 mg/kg/día con tope de 20 mg (< 2 años), 30 mg (2–5 años), 40 mg (6–11 años) y 50 mg (≥ 12 años); en 24 kg corresponde 24–40 mg/día (tope 40 mg).

**Descarte de distractores:**
- **A):** Los corticoides inhalados de mantenimiento no reemplazan al esteroide sistémico durante una exacerbación moderada-grave.
- **C):** La dexametasona tiene su propio esquema de dosis bajas y todo corticoide pediátrico respeta topes absolutos.
- **D):** Retrasar el corticoide disminuye la eficacia porque su acción antiinflamatoria genómica inicia en 4–6 horas.

### enarm_pedi_c010_r3 (complicacion · dificil)

**Si tras la primera hora presenta ausencia súbita de sibilancias («tórax silencioso»), somnolencia y cianosis, ¿qué indica y qué manejo debe considerarse?**

- ✅ **A)** Insuficiencia respiratoria inminente por obstrucción crítica y fatiga: valorar sulfato de magnesio IV, vía aérea avanzada y traslado a UCI pediátrica
- **B)** Resolución completa del broncoespasmo; reducir vigilancia
- **C)** Efecto esperado normal del bromuro de ipratropio
- **D)** Alta con inhalador de rescate a domicilio

**Explicación:** La desaparición de sibilancias acompañada de letargo, bradicardia, hipotensión o cianosis significa flujo aéreo críticamente bajo (tórax silencioso) y paro respiratorio inminente; requiere soporte inmediato en área crítica, sulfato de magnesio IV y preparación para manejo de vía aérea.

**Descarte de distractores:**
- **B):** Nunca debe interpretarse la pérdida de sibilancias con deterioro clínico como mejoría.
- **C):** El ipratropio mejora la broncodilatación, no causa letargo ni cianosis.
- **D):** El tórax silencioso es un signo de gravedad máxima que contraindica por completo el egreso.

## 11. enarm_pedi_c011 — Infectología · Meningitis bacteriana aguda en pediatría

**Troncal:** pedi · **Idioma:** es · **GPC:** AAP Red Book: Bacterial Meningitis (2024) · GPC IMSS meningitis bacteriana aguda en pediatría (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias

> Niña de 4 años, con esquema de vacunación incompleto. Inicia hace 18 horas con fiebre de 39.4 °C, cefalea intensa, vómito en proyectil y letargo progresivo. TA 88/54 mmHg, FC 136 lpm, rigidez de nuca franca, signos de Kernig y Brudzinski positivos y algunas petequias en tronco.

### enarm_pedi_c011_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico clínico prioritario y los principales agentes causales en esta edad fuera del periodo neonatal?**

- **A)** Encefalitis herpética exclusivamente por virus herpes simple tipo 2
- **B)** Gastroenteritis viral con deshidratación leve
- ✅ **C)** Meningitis bacteriana aguda (principales agentes: Streptococcus pneumoniae y Neisseria meningitidis)
- **D)** Meningitis tuberculosa subaguda de 18 horas

**Explicación:** Fiebre alta, deterioro del estado de alerta, signos meníngeos (rigidez de nuca, Kernig/Brudzinski) y petequias en una niña con vacunación incompleta integran el cuadro clásico de meningitis bacteriana aguda; los agentes predominantes tras el periodo neonatal son S. pneumoniae y N. meningitidis (y H. influenzae tipo b en no vacunados).

**Descarte de distractores:**
- **A):** La encefalitis cursa sobre todo con déficit focal/alteración conductual y convulsiones, y las petequias con rigidez franca orientan fuertemente a meningococcemia/bacteriana.
- **B):** La rigidez de nuca, Kernig/Brudzinski y petequias descartan un cuadro gastrointestinal simple.
- **D):** La meningitis tuberculosa suele tener evolución subaguda de semanas, no un cuadro fulminante de 18 horas.

### enarm_pedi_c011_r2 (tratamiento · media)

**Por el letargo e inestabilidad hemodinámica inicial se decide diferir la punción lumbar hasta estabilizar o realizar tomografía. ¿Cuál es la conducta respecto al tratamiento antibiótico?**

- **A)** Esperar a obtener líquido cefalorraquídeo y resultado de tomografía antes de iniciar antibióticos
- **B)** Administrar ampicilina sola como monoterapia empírica a los 4 años
- **C)** Indicar aciclovir oral y antipiréticos durante 24 horas
- ✅ **D)** Tomar hemocultivos e iniciar de inmediato antibiótico empírico IV (ceftriaxona o cefotaxima más vancomicina) sin retrasarlo

**Explicación:** Cuando hay contraindicación o demora para la punción lumbar (choque, coagulopatía, focalización, edema cerebral/hipertensión intracraneal), se toman hemocultivos y se inicia de inmediato antibioticoterapia empírica intravenosa a dosis meníngeas (cefalosporina de tercera generación más vancomicina para neumococo resistente; Red Book 2024).

**Descarte de distractores:**
- **A):** Retrasar los antibióticos en meningitis bacteriana incrementa de forma crítica la mortalidad y las secuelas neurológicas.
- **B):** La ampicilina se suma en menores de 1–3 meses (cobertura para Listeria), pero no cubre por sí sola neumococo resistente a los 4 años.
- **C):** El aciclovir oral no trata meningitis bacteriana y carece de indicación como monoterapia.

### enarm_pedi_c011_r3 (prevencion · dificil)

**Los hemocultivos confirman Neisseria meningitidis. Además de completar el esquema IV y mantener aislamiento por gotas las primeras 24 horas de antibiótico efectivo, ¿qué medida preventiva corresponde?**

- **A)** No se requiere ninguna medida en convivientes si están asintomáticos
- ✅ **B)** Indicar quimioprofilaxis oportuna (por ejemplo, rifampicina o esquema autorizado) a contactos estrechos intradomiciliarios y personal con exposición de riesgo
- **C)** Aplicar vacuna antirrábica a la familia
- **D)** Aislar únicamente las sábanas sin profilaxis a contactos

**Explicación:** En infección invasiva por Neisseria meningitidis (o H. influenzae tipo b en contactos susceptibles), los contactos estrechos (hogar, guardería o exposición directa a secreciones respiratorias sin protección) requieren quimioprofilaxis temprana idealmente dentro de las 24 horas del diagnóstico del caso índice (Red Book 2024).

**Descarte de distractores:**
- **A):** Los convivientes cercanos de un caso de enfermedad meningocócica tienen riesgo elevado de infección secundaria grave aunque estén asintomáticos.
- **C):** La vacuna antirrábica no tiene relación con patógenos bacterianos respiratorios.
- **D):** El manejo ambiental sin quimioprofilaxis deja desprotegidos a los contactos estrechos colonizados en nasofaringe.

## 12. enarm_pedi_c012 — Urgencias pediátricas · Crisis convulsivas febriles

**Troncal:** pedi · **Idioma:** es · **GPC:** AAP Clinical Practice Guideline: Febrile Seizures (2011, reafirmada) · GPC IMSS crisis convulsiva febril en pediatría (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Preescolar de 22 meses (12 kg) traído a urgencias tras presentar en casa una crisis tónico-clónica generalizada simétrica de 3 minutos de duración asociada a fiebre de 39.2 °C y rinofaringitis aguda de 24 horas. A su ingreso está alerta, reactivo, interactúa con su madre, sin rigidez de nuca ni déficit focal; esquema de vacunación completo para su edad y desarrollo psicomotor normal.

### enarm_pedi_c012_r1 (diagnostico · facil)

**Por su edad (6 a 60 meses), duración (< 15 min), carácter generalizado y ausencia de recurrencia en 24 horas, ¿cómo se clasifica el episodio?**

- ✅ **A)** Crisis convulsiva febril simple
- **B)** Estatus epiléptico febril
- **C)** Crisis convulsiva febril compleja
- **D)** Epilepsia genética confirmada

**Explicación:** La crisis febril simple ocurre entre los 6 meses y 5 años, con fiebre en ausencia de infección del SNC ni alteración metabólica, es generalizada, dura menos de 15 minutos y no recurre dentro de las siguientes 24 horas.

**Descarte de distractores:**
- **B):** El estatus epiléptico implica crisis continua ≥ 5 minutos (o clásicamente ≥ 30 min en definiciones antiguas de estatus febril).
- **C):** Sería compleja si fuera focal, durara ≥ 15 minutos o se repitiera en las mismas 24 horas.
- **D):** Una única crisis febril simple no constituye epilepsia.

### enarm_pedi_c012_r2 (estudio_inicial · media)

**En este paciente neurológicamente íntegro, con estado de alerta recuperado y vacunación completa (incluido Hib y neumococo), ¿qué estudios paraclínicos neurológicos recomienda de rutina la AAP?**

- **A)** Tomografía simple de cráneo y electroencefalograma urgentes en todos los casos
- **B)** Punción lumbar obligatoria en todo niño mayor de 18 meses con crisis febril simple
- **C)** Resonancia magnética cerebral antes del alta
- ✅ **D)** Ningún estudio de neuroimagen ni electroencefalograma de rutina; enfocarse en identificar la causa de la fiebre

**Explicación:** La AAP señala que en crisis febriles simples con exploración neurológica normal y recuperación completa NO están indicados de rutina EEG, TC/RM ni laboratorios extensos; la punción lumbar se valora solo si hay signos meníngeos, en menores de 6–12 meses no inmunizados o tras tratamiento antibiótico previo.

**Descarte de distractores:**
- **A):** La TC y el EEG de rutina en crisis febril simple tienen rendimiento muy bajo y no predicen epilepsia ni recurrencia.
- **B):** A los 22 meses con exploración normal y vacunas completas no está indicada la punción lumbar sistemática.
- **C):** La RM no se requiere en una crisis febril simple típica.

### enarm_pedi_c012_r3 (tratamiento · dificil)

**¿Qué orientación basada en evidencia debe darse a los padres respecto a prevención medicamentosa de futuras crisis febriles?**

- **A)** Iniciar ácido valproico diario por 2 años
- **B)** Indicar fenobarbital continuo de mantenimiento
- ✅ **C)** No se recomienda terapia anticonvulsivante continua ni antipiréticos como supuestos preventivos de recurrencia; educar en signos de alarma
- **D)** Administrar diazepam cada 8 horas siempre que tenga febrícula ≥ 37.5 °C

**Explicación:** Aunque los antipiréticos brindan confort sintomático, NO previenen la recurrencia de crisis febriles; tampoco se justifican anticonvulsivantes diarios (fenobarbital, valproato) en crisis febriles simples porque sus riesgos tóxicos superan el curso benigno.

**Descarte de distractores:**
- **A):** El ácido valproico conlleva riesgo de hepatotoxicidad grave en menores de 2 años y no está indicado.
- **B):** El fenobarbital afecta cognición y conducta sin cambiar el pronóstico neurológico a largo plazo.
- **D):** El diazepam programado ante cualquier febrícula causa sedación y enmascaramiento clínico innecesarios.

## 13. enarm_pedi_c013 — Neonatología · Síndrome de dificultad respiratoria neonatal (déficit de surfactante)

**Troncal:** pedi · **Idioma:** es · **GPC:** European Consensus Guidelines on Management of RDS (2022) · GPC IMSS dificultad respiratoria del recién nacido (clave y año POR PRECISAR) · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Recién nacido pretérmino de 30 semanas de gestación (1,350 g) nacido por cesárea de urgencia sin esquema previo de maduración pulmonar fetal. A los 15 minutos de vida presenta quejido espiratorio audible, tiraje intercostal marcado, aleteo nasal y cianosis que mejora con oxígeno suplementario. Radiografía de tórax: bajo volumen pulmonar con patrón reticular fino en «vidrio despulido» y broncograma aéreo bilateral.

### enarm_pedi_c013_r1 (fisiopatologia · facil)

**¿Cuál es la causa fisiopatológica primaria de este cuadro clínico-radiográfico?**

- ✅ **A)** Déficit cuantitativo y cualitativo de surfactante pulmonar por inmadurez de neumocitos tipo II
- **B)** Retraso en la reabsorción de líquido pulmonar fetal en recién nacido a término
- **C)** Obstrucción de vía aérea por aspiración de meconio espeso
- **D)** Fístula traqueoesofágica distal congénita

**Explicación:** En el recién nacido prematuro (< 34 SDG, especialmente < 32 SDG), la insuficiencia de surfactante alveolar aumenta la tensión superficial y causa atelectasia progresiva (membrana hialina / SDR neonatal), dando el patrón radiográfico en vidrio despulido con broncograma aéreo.

**Descarte de distractores:**
- **B):** La taquipnea transitoria por líquido pulmonar ocurre típicamente en término/cercano a término con cisuritis e hiperinsuflación, no bajo volumen en vidrio despulido a 30 SDG.
- **C):** La aspiración de meconio suele verse en postérmino/estrés hipóxico con atrapamiento aéreo e infiltrados gruesos irregulares.
- **D):** La fístula traqueoesofágica produce sialorrea y sonda detenida en esófago, no patrón difuso de vidrio despulido.

### enarm_pedi_c013_r2 (tratamiento · dificil)

**¿Cuál es el manejo respiratorio y específico inicial de elección en sala de parto/UCIN para este prematuro con respiración espontánea?**

- **A)** Oxígeno al 100 % en cámara cefálica sin presión positiva
- ✅ **B)** Inicio temprano de CPAP nasal (presión positiva continua) más administración de surfactante exógeno intratraqueal si requiere FiO2 > 0.30
- **C)** Furosemida intravenosa para secar el intersticio pulmonar como medida principal
- **D)** Ventilación con FiO2 fija de 1.0 sin medir saturación objetivo

**Explicación:** Las guías europeas de SDR recomiendan estabilizar de entrada con CPAP nasal en todo prematuro con esfuerzo espontáneo para evitar barotrauma/intubación innecesaria, administrando surfactante exógeno precoz de rescate si empeora o requiere FiO2 > 0.30 en CPAP ≥ 6 cmH2O (y titulando SpO2 entre 90–94 %).

**Descarte de distractores:**
- **A):** El oxígeno libre sin presión positiva no mantiene reclutados los alvéolos colapsados por falta de surfactante.
- **C):** Los diuréticos no corrigen el déficit de surfactante y pueden causar hipovolemia.
- **D):** La hiperoxia sin meta de SpO2 aumenta el riesgo de retinopatía del prematuro y displasia broncopulmonar.

### enarm_pedi_c013_r3 (prevencion · media)

**¿Qué intervención prenatal en madres con amenaza de parto pretérmino entre 24 y 34 semanas reduce significativamente la incidencia y mortalidad de este síndrome?**

- **A)** Dosis única materna de ambroxol oral
- **B)** Sulfato de magnesio como único inductor de surfactante
- ✅ **C)** Esquema de corticosteroides antenatales (betametasona o dexametasona)
- **D)** Administración materna de vitamina K al ingreso

**Explicación:** La administración materna de betametasona (12 mg IM c/24 h × 2 dosis) o dexametasona (6 mg IM c/12 h × 4 dosis) acelera la maduración de neumocitos tipo II, producción de surfactante y reduce SDR, hemorragia intraventricular y mortalidad neonatal.

**Descarte de distractores:**
- **A):** El ambroxol prenatal no sustituye a los corticoides antenatales en evidencia ni guías.
- **B):** El sulfato de magnesio protege contra parálisis cerebral (< 32 SDG), pero no induce síntesis de surfactante.
- **D):** La vitamina K previene enfermedad hemorrágica del recién nacido, no madura el pulmón fetal.

## 14. enarm_pedi_c014 — Gastroenterología pediátrica · Estenosis hipertrófica del píloro

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS/IMSS Estenosis hipertrófica congénita del píloro (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Lactante masculino de 4 semanas de vida, primogénito, alimentado con fórmula. Presenta desde hace 6 días vómitos posprandiales inmediatos de contenido lácteo (no bilioso), progresivamente más intensos y «en proyectil», tras los cuales pide alimento con avidez. Exploración: mucosas secas, ondas peristálticas visibles en epigastrio y masa pequeña firme palpable en cuadrante superior derecho. Electrolitos: Na 133 mEq/L, K 2.9 mEq/L, Cl 84 mEq/L, HCO3 34 mEq/L, pH 7.51.

### enarm_pedi_c014_r1 (diagnostico · facil)

**¿Qué patrón ácido-base y electrolítico clásico presenta este lactante?**

- **A)** Acidosis metabólica con brecha aniónica elevada
- **B)** Alcalosis respiratoria crónica por taquipnea compensatoria
- **C)** Hiponatremia hiperkalémica con acidosis metabólica
- ✅ **D)** Alcalosis metabólica hipoclorémica e hipokalémica por pérdida gástrica de HCl

**Explicación:** La pérdida repetida de jugo gástrico rico en ácido clorhídrico sin contenido biliar genera alcalosis metabólica hipoclorémica e hipokalémica (por pérdida gástrica y activación de aldosterona por contracción de volumen).

**Descarte de distractores:**
- **A):** La diarrea profusa o cetoacidosis causan acidosis metabólica, no los vómitos pospilóricos/gástricos altos.
- **B):** La compensación ante alcalosis metabólica es hipoventilación (retención ligera de CO2), no alcalosis respiratoria.
- **C):** La hiponatremia hiperkalémica con acidosis orienta a hiperplasia suprarrenal congénita perdedora de sal.

### enarm_pedi_c014_r2 (estudio_inicial · media)

**¿Cuál es el estudio de imagen de primera elección para confirmar la estenosis hipertrófica del píloro?**

- **A)** Endoscopia digestiva alta urgente bajo sedación profunda
- **B)** Tomografía computarizada abdominal con doble contraste
- ✅ **C)** Ultrasonido abdominal (grosor muscular pilórico ≥ 3–4 mm y longitud del canal ≥ 14–16 mm)
- **D)** Tránsito esofagogastroduodenal con bario como primera prueba obligada

**Explicación:** El ultrasonido abdominal es inocuo, sin radiación y con sensibilidad/especificidad > 95 %: confirma estenosis hipertrófica cuando el grosor del músculo pilórico es ≥ 3–4 mm y la longitud del canal pilórico ≥ 14–16 mm (signo de la diana/dona).

**Descarte de distractores:**
- **A):** La endoscopia es invasiva, requiere anestesia y no mide el grosor muscular del píloro.
- **B):** La TC expone al lactante a radiación innecesaria.
- **D):** La serie con contraste oral solo se usa de forma excepcional si el ultrasonido es no concluyente por el riesgo de broncoaspiración.

### enarm_pedi_c014_r3 (tratamiento · media)

**¿Cuál es la conducta terapéutica correcta antes de llevar al paciente a piloromiotomía extramucosa de Fredet-Ramstedt?**

- **A)** Pasar a quirófano de inmediato sin esperar reposición porque el cuadro es una emergencia quirúrgica minuto a minuto
- ✅ **B)** Suspender vía oral, descomprimir si precisa y corregir primero la deshidratación, hipocloremia, hipokalemia y alcalosis metabólica IV antes de operar
- **C)** Administrar bicarbonato de sodio IV para acelerar el ingreso quirúrgico
- **D)** Iniciar omeprazol oral y observar 4 semanas más

**Explicación:** La estenosis hipertrófica del píloro es una urgencia MÉDICA antes que quirúrgica: operar con alcalosis hipoclorémica e hipokalemia eleva el riesgo de apnea posanestésica. Debe reponerse hidratación y electrolitos IV (llevando Cl ≥ 100 mEq/L, K normalizado y bicarbonato < 28–30 mEq/L) previo a la piloromiotomía.

**Descarte de distractores:**
- **A):** Operar sin corregir alcalosis ni electrolitos aumenta morbilidad anestésica y depresión respiratoria posoperatoria.
- **C):** El bicarbonato empeoraría gravemente la alcalosis metabólica.
- **D):** La obstrucción mecánica por hipertrofia muscular requiere tratamiento quirúrgico definitivo.

## 15. enarm_pedi_c015 — Infectología pediátrica · Neumonía adquirida en la comunidad (NAC)

**Troncal:** pedi · **Idioma:** es · **GPC:** PIDS/IDSA Pediatric Community-Acquired Pneumonia Guideline (2011) · GPC IMSS neumonía adquirida en la comunidad en niños (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom, urgencias

> Preescolar de 4 años (16 kg) con esquema de vacunación completo que consulta por fiebre de 39 °C de 3 días de evolución, tos húmeda y taquipnea leve. A la exploración: FC 118 lpm, FR 44 rpm (taquipnea para su edad ≥ 40 rpm), SpO2 94 % aire ambiente, sin tiraje intercostal grave ni cianosis; estertores crepitantes y disminución del murmullo vesicular en base pulmonar derecha; tolera adecuadamente la vía oral.

### enarm_pedi_c015_r1 (tratamiento · facil)

**En un preescolar inmunizado con sospecha de NAC bacteriana no complicada apto para manejo ambulatorio, ¿cuál es el agente bacteriano típico más frecuente y el antibiótico oral de primera elección (PIDS/IDSA)?**

- ✅ **A)** Streptococcus pneumoniae; amoxicilina VO a dosis alta de 90 mg/kg/día (en dos o tres tomas) durante 5–7 días
- **B)** Staphylococcus aureus resistente a meticilina; linezolid oral de inicio ambulatorio
- **C)** Pseudomonas aeruginosa; ciprofloxacino VO como primera línea
- **D)** Mycoplasma pneumoniae; amikacina IM ambulatoria en todos los menores de 5 años

**Explicación:** S. pneumoniae continúa siendo el patógeno bacteriano típico predominante en NAC infantil > 3 meses. La dosis alta de amoxicilina (90 mg/kg/día, tope habitual adulto según peso) supera resistencias relativas de neumococo y es primera línea ambulatoria.

**Descarte de distractores:**
- **B):** SARM es causa infrecuente de NAC ambulatoria simple; se sospecha en neumonía necrosante/empiema grave.
- **C):** Pseudomonas no causa NAC habitual en niños inmunocompetentes y ciprofloxacino no es primera línea.
- **D):** En < 5 años predominan virus y neumococo, no Mycoplasma (que aumenta en escolares/adolescentes) y la amikacina es nefrotóxica/ototóxica sin cobertura adecuada para neumococo.

### enarm_pedi_c015_r2 (estudio_inicial · media)

**En este niño con cuadro clínico claro y manejo ambulatorio estable (SpO2 94 % y sin dificultad respiratoria grave), ¿qué conducta respecto a radiografía de tórax y hemocultivos recomienda IDSA/GPC?**

- **A)** Tomar hemocultivo y tomografía contrastada de tórax en todos los casos ambulatorios
- ✅ **B)** No se requieren radiografía de tórax ni hemocultivos de rutina en NAC no complicada de manejo ambulatorio (reservar radiografía para duda diagnóstica, hipoxemia, falla terapéutica o ingreso)
- **C)** Solicitar aspirado traqueal invasivo obligatorio antes de iniciar amoxicilina
- **D)** Realizar broncoscopia diagnóstica previa al tratamiento

**Explicación:** En niños previamente sanos con NAC leve manejada ambulatoriamente y buena respuesta clínica, la radiografía de tórax y los hemocultivos no modifican el desenlace ni son obligatorios de rutina; se reservan para casos graves, hospitalizados, hipoxemia o falta de mejoría en 48–72 h.

**Descarte de distractores:**
- **A):** La TC y hemocultivos rutinarios en cuadros leves añaden radiación y costos con mínimo rendimiento (< 2 % bacteriemia ambulatoria).
- **C):** Los procedimientos invasivos de vía aérea se reservan para UCI o huéspedes inmunocomprometidos graves.
- **D):** La broncoscopia no tiene cabida en NAC ambulatoria típica.

### enarm_pedi_c015_r3 (diagnostico · dificil)

**Si 48 horas después el paciente regresa con SpO2 < 90 %, tiraje grave, rechazo a la vía oral y matidez extensa en hemitórax derecho con radiografía que muestra derrame pleural paraneumónico, ¿qué criterio y acción proceden?**

- **A)** Agregar jarabe antitusígeno con codeína y citar en 1 semana
- **B)** Suspender antibióticos por considerar probable etiología viral tardía
- ✅ **C)** Hospitalización inmediata, oxígeno suplementario, antibiótico IV (ampicilina/ceftriaxona; añadir cobertura antiestafilocócica si sospecha de empiema grave) y ultrasonido pleural para valorar drenaje
- **D)** Indicar nebulizaciones con esteroide inhalado en casa únicamente

**Explicación:** La presencia de hipoxemia (< 90–92 %), dificultad respiratoria moderada-grave, intolerancia oral o derrame pleural/empiema indica hospitalización inmediata, antibióticos IV y evaluación ecográfica del derrame para toracocentesis/tubo pleural si está tabicado o es empiema.

**Descarte de distractores:**
- **A):** Los opioides antitusígenos están contraindicados en pediatría y agravan hipoventilación.
- **B):** El derrame paraneumónico con empeoramiento clínico orienta a infección bacteriana complicada o empiema, nunca a suspender antibióticos.
- **D):** Los esteroides inhalados no tratan neumonía bacteriana ni derrame pleural.

## 16. enarm_pedi_c016 — Nefrología pediátrica · Síndrome nefrótico idiopático (enfermedad por cambios mínimos)

**Troncal:** pedi · **Idioma:** es · **GPC:** KDIGO Clinical Practice Guideline for Glomerular Diseases (2021/2024) · GPC IMSS síndrome nefrótico en pediatría (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Escolar de 5 años (18 kg) llevado a consulta por edema palpebral matutino desde hace 10 días que progresó a edema escrotal, ascitis y edema blando en miembros inferiores. TA 98/62 mmHg (percentil 50), sin hematuria macroscópica ni exantema. Laboratorios: albúmina sérica 1.8 g/dL, colesterol total 340 mg/dL, creatinina normal 0.4 mg/dL, C3/C4 normales, EGO con proteínas 4+ (índice proteína/creatinina 5.2 mg/mg) sin cilindros hemáticos.

### enarm_pedi_c016_r1 (diagnostico · facil)

**Por la edad (1–10 años), proteinuria en rango nefrótico, hipoalbuminemia (< 2.5–3 g/dL), hiperlipidemia y ausencia de hipertensión, hematuria o consumo de complemento, ¿cuál es la causa histológica más probable?**

- **A)** Glomerulonefritis rápidamente progresiva por ANCA
- **B)** Nefropatía membranosa secundaria a hepatitis B siempre
- **C)** Glomerulonefritis posestreptocócica clásica
- ✅ **D)** Enfermedad por cambios mínimos (síndrome nefrótico idiopático córticosensible en ~85–90 %)

**Explicación:** Entre 1 y 10 años, ~85–90 % de los síndromes nefróticos idiopáticos puros (normotensos, sin hematuria macroscópica, función renal y C3 normales) corresponden a enfermedad por cambios mínimos y responden al tratamiento empírico con corticosteroides sin requerir biopsia inicial.

**Descarte de distractores:**
- **A):** Las glomerulonefritis rápidamente progresivas cursan con deterioro rápido de creatinina, hematuria dismórfica y cilindros hemáticos.
- **B):** La nefropatía membranosa es mucho menos frecuente en preescolares y suele vincularse a causas secundarias o adolescentes.
- **C):** La posestreptocócica da síndrome nefrítico (hematuria, HTA, oliguria y C3 bajo).

### enarm_pedi_c016_r2 (tratamiento · media)

**¿Cuál es la conducta diagnóstica y terapéutica inicial de primera elección en este debut típico (KDIGO)?**

- ✅ **A)** Iniciar prednisona o prednisolona VO (2 mg/kg/día o 60 mg/m²/día, máx. 60 mg/día, por 4–6 semanas seguido de reducción en días alternos) sin realizar biopsia renal inicial
- **B)** Realizar biopsia renal obligatoria antes de iniciar cualquier medicamento
- **C)** Administrar ciclofosfamida intravenosa como primer fármaco de elección
- **D)** Indicar restricción severa de proteínas de la dieta y furosemida sola sin corticoides

**Explicación:** En el debut típico pediátrico (1–12 años, sin datos atípicos de síndrome nefrítico o hipocomplementemia), KDIGO indica iniciar corticoterapia oral empírica directa (prednisona 60 mg/m²/día o 2 mg/kg/día, máx. 60 mg/día × 4–6 sem, luego 40 mg/m² días alternos) y reservar biopsia para corticoresistencia (falta de remisión en 4–8 sem) o presentación atípica.

**Descarte de distractores:**
- **B):** La biopsia inicial no está indicada en debut típico por altísima probabilidad de respuesta a esteroide.
- **C):** La ciclofosfamida es ahorradora de esteroide en recaídas frecuentes/corticorresistencia, nunca primera línea al debut.
- **D):** Los diuréticos solos empeoran la depleción intravascular en anasarca y no inducen remisión glomerular.

### enarm_pedi_c016_r3 (complicacion · dificil)

**Durante una recaída con ascitis importante, el niño inicia súbitamente con fiebre de 39.3 °C, dolor abdominal difuso y signo de rebote. ¿Qué complicación infecciosa grave debe sospecharse primero y qué germen predomina?**

- **A)** Apendicitis parasitaria por Enterobius como causa predominante
- ✅ **B)** Peritonitis bacteriana espontánea (PBE), siendo Streptococcus pneumoniae el patógeno aislado con mayor frecuencia (seguido de bacilos gramnegativos como E. coli)
- **C)** Colitis pseudomembranosa adquirida en comunidad sin antibióticos previos
- **D)** Trombosis mesentérica por trombocitopenia severa

**Explicación:** Los niños nefróticos pierden inmunoglobulinas (IgG) y factores del complemento (factor B/D) por la orina, presentando riesgo alto de infecciones por bacterias encapsuladas, destacando la peritonitis bacteriana espontánea por S. pneumoniae (requiere paracentesis diagnóstica y cobertura empírica IV p. ej. cefotaxima/ceftriaxona).

**Descarte de distractores:**
- **A):** Aunque siempre se valora abdomen quirúrgico, en un nefrótico con ascitis y fiebre la PBE neumocócica es una complicación clásica prioritaria.
- **C):** Clostridioides difficile no explica peritonitis en ascitis sin exposición previa.
- **D):** El síndrome nefrótico cursa con estado protrombótico (pérdida de antitrombina III), no trombocitopenia.

## 17. enarm_pedi_c017 — Endocrinología pediátrica · Cetoacidosis diabética (CAD) pediátrica

**Troncal:** pedi · **Idioma:** es · **GPC:** ISPAD Clinical Practice Consensus Guidelines: DKA (2022) · DECISIONES-MEDICO filas 36–37 · GPC SSA/IMSS CAD pediátrica (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Escolar de 10 años (32 kg) con poliuria, polidipsia y pérdida de peso de 3 semanas que llega a urgencias por vómito, dolor abdominal y respiración profunda de Kussmaul. TA 96/60 mmHg, FC 128 lpm, llenado capilar 2 s, consciente pero somnoliento. Laboratorios: glucosa 460 mg/dL, pH venoso 7.12, HCO3 9 mEq/L, cetonas séricas elevadas, sodio 133 mEq/L, potasio sérico inicial 3.1 mEq/L.

### enarm_pedi_c017_r1 (diagnostico · facil)

**Con pH venoso de 7.12 y bicarbonato de 9 mEq/L en presencia de hiperglucemia y cetonemia, ¿cómo se clasifica la gravedad de esta cetoacidosis diabética?**

- **A)** CAD leve
- **B)** CAD moderada
- ✅ **C)** CAD moderada-grave en límite superior (pH 7.10–7.19 corresponde a moderada según ISPAD; < 7.10 es grave)
- **D)** Estado hiperosmolar hiperglucémico puro sin acidosis

**Explicación:** ISPAD 2022 clasifica la CAD pediátrica como: leve (pH 7.20–7.29 o HCO3 10–14), moderada (pH 7.10–7.19 o HCO3 5–9) y grave (pH < 7.10 o HCO3 < 5). Este escolar con pH 7.12 y HCO3 9 mEq/L entra en CAD moderada (cerca del umbral grave).

**Descarte de distractores:**
- **A):** CAD leve corresponde a pH ≥ 7.20 y bicarbonato ≥ 10 mEq/L.
- **B):** Aunque es moderada, la opción C precisa exactamente los puntos de corte ISPAD frente a la gravedad (< 7.10 / < 5).
- **D):** La presencia de cetonas positivas con acidosis pH 7.12 descarta EHH puro.

### enarm_pedi_c017_r2 (tratamiento · media)

**Dado que el potasio sérico inicial es de 3.1 mEq/L (< 3.5 mEq/L), ¿cuál es la regla de seguridad OBLIGATORIA antes de iniciar la infusión de insulina regular IV (ISPAD / MI & Urg Assist filas 36–37)?**

- **A)** Administrar un bolo IV de insulina de 0.1 U/kg de inmediato seguido de infusión sin potasio
- **B)** Administrar bicarbonato de sodio en bolo para subir primero el pH
- **C)** Agregar potasio de golpe por catéter periférico sin diluir en 5 minutos
- ✅ **D)** Bloquear/diferir el inicio de insulina hasta reponer potasio IV (una vez verificada diuresis) y elevar K+ a ≥ 3.5 mEq/L

**Explicación:** Candado crítico en MI, Urg y ENARM (filas 36 y 37; ISPAD 2022): iniciar insulina con K+ < 3.5 mEq/L empuja potasio al compartimiento intracelular y precipita hipokalemia mortal y arritmias ventriculares. Se debe expandir volumen con NaCl 0.9 %, confirmar diuresis, reponer KCl IV y esperar K+ ≥ 3.5 mEq/L antes de encender la insulina (y en pediatría NUNCA se da bolo inicial de insulina IV).

**Descarte de distractores:**
- **A):** Dar insulina con K 3.1 mEq/L desencadena hipokalemia severa fatal; además el bolo inicial de insulina está contraindicado en pediatría por riesgo de edema cerebral.
- **B):** El bicarbonato en CAD agrava hipokalemia, acidosis paradójica del SNC y riesgo de edema cerebral.
- **C):** El potasio IV rápido en bolo sin dilución causa paro cardiaco por hiperkalemia aguda.

### enarm_pedi_c017_r3 (complicacion · media)

**Al iniciar la insulina (cuando K+ ya sea ≥ 3.5 mEq/L), ¿qué dosis se usa en pediatría y qué complicación neurológica devastadora se previene evitando cargas excesivas de volumen, bolo de insulina, bicarbonato y descenso osmolar rápido?**

- ✅ **A)** Infusión continua de insulina regular a 0.05–0.1 U/kg/h SIN bolo inicial; se previene el edema cerebral agudo
- **B)** Bolo de 0.2 U/kg seguido de 0.5 U/kg/h para prevenir necrosis tubular aguda
- **C)** Insulina glargina SC única al ingreso para prevenir hipofosfatemia
- **D)** Bicarbonato en infusión por 12 h para prevenir síndrome de Reye

**Explicación:** En pediatría la insulina se administra en infusión continua sin bolo inicial (0.05–0.1 U/kg/h tras 1–2 h de hidratación inicial). La complicación más letal de la CAD infantil es el edema cerebral (signos de alarma: cefalea intensa, bradicardia relativa, ascenso de TA, letargo/irritabilidad), tratado de urgencia con manitol o NaCl 3 % y reducción del aporte hídrico.

**Descarte de distractores:**
- **B):** El bolo y dosis de 0.5 U/kg/h elevan el riesgo de edema cerebral e hipoglucemia grave.
- **C):** Glargina subcutánea inicial no sustituye la insulina regular IV continua en cetoacidosis descompensada.
- **D):** El bicarbonato se asocia estadísticamente a mayor incidencia de edema cerebral en niños con CAD.

## 18. enarm_pedi_c018 — Infectología · Tos ferina (Bordetella pertussis)

**Troncal:** pedi · **Idioma:** es · **GPC:** CDC Pertussis Guidelines · GPC IMSS/SS Prevención, diagnóstico y tratamiento de tos ferina (clave y año POR PRECISAR) · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Lactante de 2 meses de vida (4.8 kg) que aún no inicia su esquema hexavalente de vacunación, madre sin vacunación Tdap durante el embarazo. Presentó rinorrea leve hace 10 días y desde hace 48 horas evoluciona con accesos de tos paroxística en «salvas» quintosas seguidos de estridor inspiratorio agudo («gallo»), cianosis facial transitoria y vómito emetizante posaccesos; afebril entre episodios. Biometría: leucocitos 36,000/mm³ con 78 % de linfocitos.

### enarm_pedi_c018_r1 (diagnostico · facil)

**Por la edad no inmunizada, fase catarral seguida de paroxismos de tos quintosa con cianosis/vómito y linfocitosis marcada («reacción leucemoide linfocítica») sin fiebre elevada, ¿qué patógeno causa el cuadro?**

- ✅ **A)** Bordetella pertussis (tos ferina / coqueluche)
- **B)** Virus parainfluenza tipo 1 exclusivamente como laringotraqueítis simple
- **C)** Haemophilus influenzae tipo b con epiglotitis fulminante
- **D)** Virus sincitial respiratorio como única causa de linfocitosis > 30,000/mm³

**Explicación:** Bordetella pertussis causa tos ferina clásica (fase catarral contagiosa 1–2 sem → fase paroxística con accesos quintosos, estridor inspiratorio «gallo», vómito posaccesos y en lactantes < 3 meses apneas sin fiebre). La toxina pertussis impide migración linfocitaria provocando leucocitosis marcada con linfocitosis absoluta.

**Descarte de distractores:**
- **B):** El crup cursa con estridor inspiratorio basal en reposo/llanto y tos traqueal perruna, no salvas paroxísticas prolongadas con linfocitosis de 36,000.
- **C):** La epiglotitis cursa con fiebre alta, estridor rápido, disfagia/sialorrea y aspecto tóxico en horas.
- **D):** El VSR causa sibilancias en bronquiolitis sin la típica reacción leucemoide linfocítica de pertussis.

### enarm_pedi_c018_r2 (tratamiento · media)

**Además de vigilancia hospitalaria por alto riesgo de apneas/hipertensión pulmonar en menores de 3 meses y notificación epidemiológica (NOM-017), ¿cuál es el tratamiento antibiótico de primera elección (y también para quimioprofilaxis de contactos estrechos)?**

- **A)** Amoxicilina oral por 7 días exclusivamente
- ✅ **B)** Macrólido: azitromicina VO (10 mg/kg/día por 5 días en < 6 meses para reducir riesgo de estenosis pilórica frente a eritromicina)
- **C)** Cloranfenicol intravenoso por 14 días
- **D)** Oseltamivir oral por 5 días

**Explicación:** La azitromicina (10 mg/kg/día dosis única diaria × 5 días) es el antibiótico de primera línea en lactantes < 1–6 meses porque evita la asociación de eritromicina oral con estenosis hipertrófica del píloro en recién nacidos/lactantes pequeños (en mayores de 1 mes también es válida claritromicina o TMP-SMX si intolerancia). Se da quimioprofilaxis con azitromicina a todos los contactos intradomiciliarios/de alto riesgo y la prevención clave es Tdap materna entre las 27–36 SDG en cada embarazo.

**Descarte de distractores:**
- **A):** Los betalactámicos como amoxicilina no eliminan Bordetella pertussis de la nasofaringe.
- **C):** El cloranfenicol conlleva toxicidad grave (síndrome gris y aplasia) y no es indicación.
- **D):** El oseltamivir solo tiene acción antiviral contra influenza.

### enarm_pedi_c018_r3 (estudio_inicial · dificil)

**Para confirmar microbiológicamente el caso en estas primeras 2–3 semanas de tos sin esperar demoras prolongadas, ¿qué prueba diagnóstica ofrece la mayor sensibilidad y rapidez?**

- **A)** Coprocultivo para bacilos gramnegativos
- **B)** Tinción de Ziehl-Neelsen en lavado gástrico
- ✅ **C)** Reacción en cadena de la polimerasa (PCR) de hisopado o aspirado nasofaríngeo (complementado con cultivo si < 2 semanas)
- **D)** Serología IgG única al día 1 en menores de 3 meses

**Explicación:** El hisopado/aspirado nasofaríngeo con dacron o rayón para PCR de Bordetella pertussis (máxima sensibilidad en semanas 0–3) junto con cultivo en medio Bordet-Gengou/Regan-Lowe (estándar de especificidad en las primeras 2 semanas) confirma el diagnóstico; no requiere retrasar inicio del macrólido.

**Descarte de distractores:**
- **A):** B. pertussis coloniza epitelio respiratorio ciliado nasofaríngeo, no intestino.
- **B):** Ziehl-Neelsen busca micobacterias ácido-alcohol resistentes (tuberculosis).
- **D):** La serología temprana tiene baja sensibilidad en lactantes pequeños con inmunidad pasiva materna.

## 19. enarm_pedi_c019 — Hematología / Reumatología pediátrica · Vasculitis por IgA (Henoch-Schönlein)

**Troncal:** pedi · **Idioma:** es · **GPC:** SHARE Consensus Recommendations for IgA Vasculitis / HSP (2019) · GPC IMSS púrpura de Henoch-Schönlein (clave y año POR PRECISAR) · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Escolar masculino de 6 años que presentó cuadro catarral de vías respiratorias altas hace 10 días. Acude por aparición simétrica de lesiones purpúricas palpables no dolorosas en glúteos y caras posteriores de miembros pélvicos (no desaparecen a la vitropresión), artralgias con edema en tobillos y rodillas y dolor abdominal cólico leve. Biometría hemática: plaquetas 310,000/mm³, TP y TTP normales.

### enarm_pedi_c019_r1 (diagnostico · facil)

**Con púrpura palpable simétrica predominante en glúteos y extremidades inferiores acompañada de artritis/artralgias y dolor abdominal, CON recuento plaquetario y coagulación normales, ¿cuál es el diagnóstico clínico?**

- **A)** Trombocitopenia inmune primaria (PTI)
- **B)** Meningococcemia aguda por coagulación intravascular diseminada
- **C)** Leucemia linfoblástica aguda de debut típico sin citopenias
- ✅ **D)** Vasculitis por inmunoglobulina A (antes púrpura de Henoch-Schönlein)

**Explicación:** La vasculitis por IgA (púrpura de Henoch-Schönlein) es la vasculitis sistémica de pequeño vaso más frecuente en la infancia. Cursa típicamente tras infección respiratoria con la tétrada clásica: púrpura palpable no trombocitopénica gravitacional (glúteos y piernas), artralgias/artritis, dolor abdominal cólico (riesgo de invaginación ileoileal) y glomerulonefritis por IgA.

**Descarte de distractores:**
- **A):** La PTI presenta púrpura húmeda/petequias NO palpables con trombocitopenia marcada (< 100,000/mm³).
- **B):** La meningococcemia con CID da púrpura fulminante febril con choque séptico, trombocitopenia y tiempos prolongados.
- **C):** Una plaquetopenia ni coagulopatía ni blastos no apoyan leucemia frente al cuadro típico postcatarral en glúteos/tobillos.

### enarm_pedi_c019_r2 (tratamiento · media)

**En ausencia de afectación renal grave o dolor abdominal intenso, ¿qué manejo requiere inicialmente (y qué complicación quirúrgica pediátrica vigilar si el dolor abdominal empeora)?**

- ✅ **A)** Hidratación, reposo relativo y analgésico simple (evitando AINE si hay riesgo renal o hemorragia GI); vigilar invaginación intestinal (usualmente ileoileal); reservar corticoides sistémicos para dolor abdominal intenso, sangrado GI o nefritis grave
- **B)** Transfusión profiláctica de plaquetas y plasma fresco congelado
- **C)** Ciclofosfamida intravenosa desde el primer día en todos los casos leves
- **D)** Esplenectomía programada al mes del diagnóstico

**Explicación:** La mayoría de los casos leves son autolimitados y requieren solo soporte e hidratación; los corticosteroides NO previenen la aparición de nefritis a largo plazo, por lo que se reservan para dolor abdominal intenso/orquiepididimitis grave o glomerulonefritis proliferativa. Si empeora dolor abdominal con vómitos/sangre se descarta invaginación intestinal mediante ultrasonido.

**Descarte de distractores:**
- **B):** Las plaquetas y factores de coagulación están normales; transfundir es inútil y riesgoso.
- **C):** Los inmunosupresores citotóxicos se reservan para nefritis semilunar grave que no responde a corticoides.
- **D):** La esplenectomía no tiene papel alguno en vasculitis por IgA.

### enarm_pedi_c019_r3 (pronostico · dificil)

**Aunque el exantema y las artralgias suelen resolverse en semanas, ¿qué seguimiento obligatorio durante al menos 6 meses determina el pronóstico a largo plazo?**

- **A)** Tomografía torácica cada 2 meses por riesgo de fibrosis pulmonar
- ✅ **B)** Toma periódica de presión arterial y examen general de orina (proteinuria/hematuria) durante al menos 6 meses para detectar nefritis por IgA tardía
- **C)** Electrocardiograma semanal por arteritis coronaria clásica (propia de Kawasaki)
- **D)** Biometría hemática semanal indefinida

**Explicación:** El pronóstico a largo plazo depende de la afectación renal (nefritis por IgA), la cual puede aparecer de forma tardía semanas o meses tras desaparecer la púrpura. Por ello se vigilan EGO, relación proteína/creatinina y presión arterial regularmente durante al menos 6 meses.

**Descarte de distractores:**
- **A):** La enfermedad pulmonar intersticial crónica no es la complicación pronóstica característica en niños.
- **C):** Los aneurismas coronarios son característicos de la enfermedad de Kawasaki, no de vasculitis IgA.
- **D):** El recuento sanguíneo es normal en la vasculitis por IgA.

## 20. enarm_pedi_c020 — Toxicología pediátrica · Intoxicación aguda por paracetamol

**Troncal:** pedi · **Idioma:** es · **GPC:** AAP / AACT Acetaminophen Toxicity Guidelines · DECISIONES-MEDICO fila 26 · **NOM:** — · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Preescolar de 3 años (15 kg) que hace 4 horas ingirió accidentalmente el contenido de un frasco de paracetamol en gotas/solución infantil (~3.2 g totales, equivalentes a > 200 mg/kg en dosis única). A su llegada a urgencias se encuentra asintomático con signos vitales normales, sin vómito ni ictericia.

### enarm_pedi_c020_r1 (estudio_inicial · media)

**Dado que el paciente está en las primeras horas (asintomático) tras una ingestión única > 150–200 mg/kg, ¿qué medición y herramienta determinan objetivamente el riesgo de hepatotoxicidad y necesidad de antídoto?**

- **A)** Esperar 48 horas a que aparezca ictericia y encefalopatía antes de tomar laboratorios
- **B)** Medir exclusivamente niveles de bilirrubina indirecta al minuto 30
- ✅ **C)** Concentración sérica de paracetamol medida exactamente a las 4 horas o más posingestión (y transaminasas), interpretada en el nomograma de Rumack-Matthew
- **D)** Solicitar examen general de orina por tiras reactivas de cetonas

**Explicación:** La fase I de intoxicación por paracetamol (0–24 h) suele ser asintomática o con náusea leve. El nomograma de Rumack-Matthew requiere la concentración sérica de paracetamol tomada ≥ 4 horas desde una ingestión aguda única (nunca antes de las 4 h porque la absorción es incompleta): por encima de la línea de tratamiento (150 mcg/mL a las 4 h) indica antídoto.

**Descarte de distractores:**
- **A):** Esperar falla hepática clínica pierde la ventana de oro (< 8 h) donde el antídoto previene casi el 100 % de necrosis hepática.
- **B):** Las bilirrubinas aún no se elevan en las primeras horas y no sustituyen el nivel sérico de paracetamol.
- **D):** Las cetonas urinarias no detectan ni cuantifican hepatotoxicidad por paracetamol.

### enarm_pedi_c020_r2 (tratamiento · facil)

**El paracetamol sérico a las 4 horas es de 210 mcg/mL (por arriba de la línea de tratamiento en el nomograma). ¿Cuál es el antídoto específico que repone glutatión hepático para neutralizar el metabolito tóxico NAPQI?**

- **A)** Flumazenil intravenoso en bolo
- **B)** Atropina intravenosa hasta midriasis
- **C)** Vitamina K intramuscular
- ✅ **D)** N-acetilcisteína (NAC) IV u oral de inmediato (máxima eficacia dentro de las primeras 8 horas posingestión)

**Explicación:** Cuando se saturan glucuronidación y sulfatación, CYP2E1 forma el metabolito tóxico N-acetil-p-benzoquinona imina (NAPQI), que depleta el glutatión provocando necrosis centrolobulillar (zona 3). La N-acetilcisteína aporta cisteína para regenerar glutatión y detoxificar NAPQI.

**Descarte de distractores:**
- **A):** Flumazenil revierte benzodiacepinas (además puede causar convulsiones).
- **B):** La atropina revierte intoxicación colinérgica (organofosforados).
- **C):** La vitamina K revierte anticoagulantes antivitamina K, no toxicidad por NAPQI.

### enarm_pedi_c020_r3 (prevencion · media)

**Para prevenir sobredosificaciones terapéuticas en consulta pediátrica, ¿cuál es la dosis terapéutica canónica por toma y tope máximo por toma de paracetamol en niños (DECISIONES-MEDICO fila 26)?**

- ✅ **A)** 15 mg/kg por toma (cada 4–6 h), con tope máximo de 1,000 mg por toma (y máx. diario habitual sin superar 60–75 mg/kg/día ni tope adulto)
- **B)** 50 mg/kg por toma cada 4 horas sin tope
- **C)** 100 mg/kg en dosis única diaria como pauta estándar antipirética
- **D)** 500 mg fijos por toma desde los 6 kg de peso

**Explicación:** Conforme a Pedi Assist y DECISIONES-MEDICO fila 26: la dosis terapéutica pediátrica segura de paracetamol es 15 mg/kg por toma, con tope estricto de 1,000 mg por toma (evitando superar el límite diario para prevenir toxicidad acumulativa hepática).

**Descarte de distractores:**
- **B):** 50 mg/kg por toma alcanza rangos altamente hepatotóxicos rápidamente en dosis repetidas.
- **C):** 100 mg/kg en una dosis puede provocar lesión hepática aguda en niños susceptibles.
- **D):** Las dosis fijas de adulto (500 mg) en un lactante de 6 kg exceden 80 mg/kg/toma.

[← Volver al índice](LEEME.md)
