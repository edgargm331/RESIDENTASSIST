# Volumen 1 — Troncal General y Urgencias ENARM

**Módulo:** voluno · **Estado:** Aprobado 2026-12-09 · **Archivo:** `apps/enarm/data/vol1-enarm.json` · **Casos:** 91 · **Reactivos:** 289 · **F/M/D:** 107/162/20 · **Inglés:** 18

[← Volver al índice](LEEME.md)

## 1. enarm_voluno_c001 — Cardiología · IAM con Elevación del ST (IAMCEST)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-357-18 Diagnóstico y Tratamiento del Infarto Agudo de Miocardio con Elevación del ST · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 58 años con diabetes mellitus tipo 2 de 10 años, hipertensión arterial y tabaquismo (30 paquetes-año). Acude a urgencias de un hospital rural de segundo nivel (sin sala de hemodinámica; el centro con intervención coronaria percutánea más cercano se encuentra a 160 minutos por carretera) por dolor torácico retroesternal opresivo intensidad 9/10 de 2 horas de evolución, irradiado a mandíbula y brazo izquierdo, con diaforesis y náusea. TA 132/84 mmHg, FC 96 lpm, FR 20 rpm, SpO2 95 %, Temp 36.6 °C. Campos pulmonares limpios sin S3. ECG: elevación convexa del ST de 3 mm en V1-V4 con imagen en espejo en DII, DIII y aVF.

### enarm_voluno_c001_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y el territorio coronario más probablemente comprometido?**

- **A)** Infarto agudo de miocardio con elevación del ST lateral alto — arteria circunfleja.
- ✅ **B)** Infarto agudo de miocardio con elevación del ST anterior — arteria descendente anterior.
- **C)** Infarto agudo de miocardio sin elevación del ST — arteria coronaria derecha.
- **D)** Pericarditis aguda idiopática con lesión subepicárdica difusa.

**Explicación:** La elevación del ST >=2 mm en dos o más derivaciones precordiales contiguas V1-V4 en un hombre >40 años define IAMCEST de cara anteroseptal/anterior, irrigada por la arteria descendente anterior izquierda.

**Descarte de distractores:**
- **A):** Lateral alto se expresa en DI y aVL (territorio de la arteria circunfleja).
- **C):** Existe elevación franca del ST con cambios recíprocos (IAMCEST) y la coronaria derecha irriga cara inferior.
- **D):** La pericarditis produce elevación cóncava difusa del ST sin imagen en espejo y depresión del PR.

### enarm_voluno_c001_r2 (estudio_inicial · facil)

**¿Cuál es el tiempo meta máximo para obtener e interpretar el ECG de 12 derivaciones desde el primer contacto médico?**

- **A)** 30 minutos, previa toma de troponina I basal.
- **B)** 20 minutos, tras administrar analgesia opioide.
- ✅ **C)** 10 minutos, sin esperar resultados de biomarcadores para decidir reperfusión.
- **D)** 60 minutos, una vez descartada disección aórtica por radiografía de tórax.

**Explicación:** La GPC de IAMCEST y el protocolo Código Infarto fijan un tiempo puerta-ECG <=10 minutos desde el primer contacto médico; en IAMCEST nunca se espera troponina para iniciar reperfusión.

**Descarte de distractores:**
- **A):** Esperar troponina retrasa la reperfusión e incrementa la necrosis miocárdica.
- **B):** El límite estándar de primer contacto a ECG es 10 minutos, no 20.
- **D):** La radiografía de tórax no precede al ECG ni descarta disección aórtica.

### enarm_voluno_c001_r3 (tratamiento · media)

**Sin contraindicaciones para trombólisis y con un traslado de 160 minutos a hemodinámica, ¿cuál es la estrategia de reperfusión de elección?**

- ✅ **A)** Fibrinólisis inmediata (estrategia fármaco-invasiva) con tenecteplasa ajustada al peso más AAS, clopidogrel y enoxaparina, seguida de traslado para angiografía en 2-24 h.
- **B)** Traslado inmediato para ICP primaria sin fibrinólisis previa, ya que siempre supera a la trombólisis sin importar el tiempo.
- **C)** Manejo conservador con enoxaparina y estatina durante 48 horas y prueba de esfuerzo diferida.
- **D)** Fibrinólisis con alteplasa asociada a prasugrel 60 mg de carga y warfarina oral.

**Explicación:** Cuando el tiempo estimado desde diagnóstico ECG hasta paso de guía en ICP primaria excede 120 minutos, se indica estrategia fármaco-invasiva: fibrinólisis inmediata (puerta-aguja <=30 min, ideal <=10 min) con tenecteplasa + AAS + clopidogrel 300 mg (<75 años) + enoxaparina y traslado para coronariografía sistemática en 2-24 h.

**Descarte de distractores:**
- **B):** La ventaja de la ICP primaria se pierde si el retraso supera 120 minutos.
- **C):** El manejo conservador sin reperfusión en IAMCEST <12 h eleva significativamente la mortalidad.
- **D):** Prasugrel y ticagrelor no se administran como carga junto con fibrinólisis, y warfarina no es el anticoagulante agudo.

### enarm_voluno_c001_r4 (complicacion · dificil)

**Al cuarto día el paciente desarrolla hipotensión súbita (TA 78/46 mmHg, FC 124 lpm), disnea intensa y un soplo holosistólico áspero IV/VI en borde esternal izquierdo bajo con frémito palpable; el cateterismo derecho revela salto oximétrico en el ventrículo derecho. ¿Cuál es la complicación más probable?**

- **A)** Ruptura de pared libre del ventrículo izquierdo.
- **B)** Aneurisma ventricular izquierdo.
- **C)** Pericarditis postinfarto tardía (síndrome de Dressler).
- ✅ **D)** Ruptura del tabique interventricular.

**Explicación:** La ruptura septal post-IAMCEST anterior ocurre típicamente entre los días 3 y 7, causando cortocircuito izquierda-derecha, choque cardiogénico, soplo holosistólico paraesternal izquierdo bajo con frémito y salto oximétrico (>5-7 %) entre AD y VD.

**Descarte de distractores:**
- **A):** La ruptura de pared libre produce taponamiento cardíaco y actividad eléctrica sin pulso, sin soplo holosistólico ni salto oximétrico.
- **B):** El aneurisma ventricular es tardío y se asocia a elevación persistente del ST >2 semanas.
- **C):** El síndrome de Dressler es inmunomediado y aparece semanas después con fiebre y frote pericárdico.

## 2. enarm_voluno_c002 — Cardiología · Infarto de Ventrículo Derecho y Clasificación Universal

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-357-18 Diagnóstico y Tratamiento del IAMCEST / 4a Definición Universal del IAM · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 66 años con hipertensión arterial acude a urgencias por dolor epigástrico intenso, náusea, vómito y mareo de 90 minutos. TA 84/52 mmHg, FC 52 lpm, FR 18 rpm, SpO2 96 %. Destaca ingurgitación yugular marcada con signo de Kussmaul positivo y campos pulmonares limpios a la auscultación. ECG de 12 derivaciones: elevación del ST de 2.5 mm en DII, DIII (mayor que en DII) y aVF.

### enarm_voluno_c002_r1 (estudio_inicial · facil)

**¿Qué estudio inmediato debe realizarse antes de administrar vasodilatadores?**

- ✅ **A)** Derivaciones precordiales derechas (V3R y V4R) y posteriores (V7-V9).
- **B)** Ecocardiograma transesofágico urgente.
- **C)** Dímero D cuantitativo por ELISA.
- **D)** Perfil hepático y lipasa sérica antes de cualquier otra intervención.

**Explicación:** La tríada de hipotensión, ingurgitación yugular y pulmones limpios en un IAM inferior (ST DIII > DII) orienta a infarto con extensión a ventrículo derecho; debe confirmarse inmediatamente con derivaciones derechas (elevación del ST >=0.5-1 mm en V4R).

**Descarte de distractores:**
- **B):** El ETE retrasa el diagnóstico cuando bastan derivaciones derechas inmediatas.
- **C):** El dímero D no tiene utilidad en un IAMCEST ya evidente en el ECG.
- **D):** El dolor epigástrico es una presentación clásica de IAM inferior ya confirmado en ECG.

### enarm_voluno_c002_r2 (tratamiento · media)

**¿Cuál de los siguientes fármacos está estrictamente contraindicado en el manejo inicial de esta paciente?**

- **A)** Ácido acetilsalicílico masticado 300 mg.
- **B)** Heparina no fraccionada intravenosa.
- **C)** Atorvastatina 80 mg vía oral.
- ✅ **D)** Nitroglicerina sublingual o intravenosa.

**Explicación:** El gasto cardíaco en el infarto de ventrículo derecho depende estrechamente de la precarga; los nitratos, diuréticos y opioides colapsan la precarga y desencadenan choque cardiogénico refractario.

**Descarte de distractores:**
- **A):** El AAS reduce mortalidad en todo SCA y no afecta la precarga.
- **B):** La anticoagulación parenteral es coadyuvante obligatoria de la reperfusión.
- **C):** La estatina de alta intensidad no produce venodilatación ni hipotensión.

### enarm_voluno_c002_r3 (tratamiento · media)

**Mientras se prepara la sala de hemodinámica (<60 min), ¿cuál es la medida hemodinámica inicial más apropiada?**

- **A)** Furosemida 40 mg IV en bolo para aliviar la ingurgitación yugular.
- ✅ **B)** Cargas cautelosas de solución salina isotónica al 0.9 % (250-500 mL) vigilando campos pulmonares.
- **C)** Metoprolol 5 mg IV repetido cada 5 minutos.
- **D)** Infusión inmediata de nitroprusiato de sodio.

**Explicación:** La optimización inicial de la precarga con bolos cuidadosos de cristaloides isotónicos (250-500 mL) mejora el llenado del VD y el gasto cardíaco mientras se logra la reperfusión urgente.

**Descarte de distractores:**
- **A):** La furosemida vacía la precarga y empeora el choque en infarto de VD.
- **C):** Los betabloqueadores IV están contraindicados ante bradicardia e hipotensión.
- **D):** El nitroprusiato causa vasodilatación severa y colapso hemodinámico.

### enarm_voluno_c002_r4 (fisiopatologia · media)

**En la cama contigua ingresa un masculino de 74 años con hemorragia digestiva alta activa, Hb 6.1 g/dL, FC 128 lpm, angina, infradesnivel del ST de 2 mm en V3-V6 y curva ascendente de troponina I ultrasensible. Según la 4a Definición Universal del IAM, ¿a qué tipo corresponde?**

- **A)** IAM Tipo 1.
- **B)** IAM Tipo 3.
- ✅ **C)** IAM Tipo 2.
- **D)** IAM Tipo 4b.

**Explicación:** El IAM Tipo 2 se origina por un desequilibrio entre el aporte y la demanda de oxígeno miocárdico (anemia severa, taquicardia, choque, hipoxemia) sin ruptura aguda de placa aterosclerótica.

**Descarte de distractores:**
- **A):** El Tipo 1 resulta de ruptura o erosión de placa aterosclerótica con trombosis coronaria.
- **B):** El Tipo 3 corresponde a muerte cardíaca súbita con evidencia isquémica antes de disponer de biomarcadores.
- **D):** El Tipo 4b es el infarto secundario a trombosis documentada de stent.

## 3. enarm_voluno_c003 — Cardiología · SCASEST / IAMSEST y Estratificación GRACE

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-191-18 Diagnóstico y Tratamiento del Síndrome Coronario Agudo sin Elevación del Segmento ST · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 64 años con diabetes mellitus tipo 2, ERC estadio 3a (TFG 52 mL/min/1.73 m2) y dislipidemia. Acude por dolor opresivo retroesternal en reposo de 40 minutos que cedió parcialmente. TA 146/88 mmHg, FC 98 lpm, FR 18 rpm, SpO2 97 %. ECG: infradesnivel horizontal del ST de 1.5 mm en V4-V6 con inversión simétrica de ondas T. Troponina I ultrasensible basal 42 ng/L (p99 = 14 ng/L); a la hora asciende a 138 ng/L. Puntaje GRACE: 148 puntos.

### enarm_voluno_c003_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico preciso de este paciente?**

- **A)** Angina inestable de bajo riesgo.
- **B)** Infarto agudo de miocardio con elevación del ST equivalente.
- ✅ **C)** Infarto agudo de miocardio sin elevación del segmento ST (IAMSEST).
- **D)** Lesión miocárdica crónica secundaria a enfermedad renal.

**Explicación:** Dolor anginoso en reposo + infradesnivel del ST + troponina ultrasensible >p99 con ascenso dinámico confirmado establece el diagnóstico de IAMSEST.

**Descarte de distractores:**
- **A):** La angina inestable cursa con troponinas persistentemente normales.
- **B):** No cumple criterios de IAMCEST ni de equivalente (elevación aVR con depresión difusa o patrón De Winter).
- **D):** La lesión miocárdica crónica por ERC mantiene troponina en meseta estable sin curva aguda.

### enarm_voluno_c003_r2 (tratamiento · media)

**¿Cuál de las siguientes intervenciones está formalmente contraindicada en este escenario?**

- **A)** Ácido acetilsalicílico 300 mg dosis de carga.
- ✅ **B)** Fibrinólisis intravenosa con tenecteplasa.
- **C)** Anticoagulación parenteral con enoxaparina o heparina no fraccionada.
- **D)** Estatina de alta intensidad (atorvastatina 80 mg).

**Explicación:** En el SCASEST (angina inestable e IAMSEST) la fibrinólisis está contraindicada porque el trombo suele ser rico en plaquetas y no oclusivo total; aumenta hemorragia intracraneal y reinfarto sin reducir mortalidad.

**Descarte de distractores:**
- **A):** El AAS es tratamiento de primera línea en todo SCA.
- **C):** La anticoagulación parenteral está indicada para prevenir progresión trombótica.
- **D):** La estatina de alta intensidad estabiliza placa y mejora desenlaces tempranos.

### enarm_voluno_c003_r3 (tratamiento · dificil)

**Con GRACE de 148 puntos e IAMSEST confirmado, ¿cuál es el momento óptimo para la coronariografía?**

- ✅ **A)** Estrategia invasiva temprana (dentro de las primeras 24 horas).
- **B)** Estrategia invasiva inmediata (<2 horas) por inestabilidad hemodinámica.
- **C)** Manejo conservador exclusivo y gammagrama ambulatorio en 4 semanas.
- **D)** Esperar 7 días hasta normalización completa de la troponina.

**Explicación:** Un puntaje GRACE >140, cambios dinámicos del ST y diagnóstico confirmado de IAMSEST definen riesgo alto con indicación de coronariografía invasiva temprana (<24 h).

**Descarte de distractores:**
- **B):** La estrategia inmediata (<2 h) se reserva para riesgo muy alto (choque, angina refractaria, arritmia maligna, falla cardíaca aguda).
- **C):** El manejo conservador no es apropiado en riesgo alto (GRACE >140).
- **D):** No se difiere el cateterismo esperando normalización de troponinas.

## 4. enarm_voluno_c004 — Cardiología · Disección Aórtica Aguda (Emergencia Hipertensiva)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-155-08 / Diagnóstico y Tratamiento de Crisis Hipertensivas y Síndrome Aórtico Agudo · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 59 años con hipertensión arterial de 15 años sin apego al tratamiento. Ingresa por dolor torácico de inicio súbito, intensidad máxima desde el primer segundo, carácter desgarrante, irradiado a región interescapular. TA brazo derecho 206/114 mmHg, TA brazo izquierdo 174/96 mmHg, FC 108 lpm, FR 22 rpm, SpO2 97 %. Auscultación: soplo diastólico temprano en foco aórtico accesorio. ECG: hipertrofia ventricular izquierda sin elevación del ST. Radiografía portátil: ensanchamiento mediastinal.

### enarm_voluno_c004_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico clínico más probable?**

- **A)** Tromboembolia pulmonar masiva.
- **B)** Infarto agudo de miocardio anterolateral.
- **C)** Ruptura esofágica espontánea (síndrome de Boerhaave).
- ✅ **D)** Disección aórtica aguda proximal (Stanford tipo A).

**Explicación:** Dolor súbito desgarrante interescapular + asimetría de TA sistólica >20 mmHg entre brazos + insuficiencia aórtica aguda + ensanchamiento mediastinal es la presentación clásica de disección aórtica proximal (Stanford A).

**Descarte de distractores:**
- **A):** La TEP cursa con disnea, hipoxemia y dolor pleurítico sin diferencia de TA ni soplo aórtico.
- **B):** No hay elevación del ST ni patrón típico de SCA; la asimetría de pulsos y el soplo diastólico apuntan a aorta ascendente.
- **C):** El síndrome de Boerhaave ocurre tras vómitos intensos con neumomediastino y enfisema subcutáneo.

### enarm_voluno_c004_r2 (estandar_oro · media)

**Estando el paciente hemodinámicamente estable, ¿cuál es el estudio confirmatorio de primera elección?**

- **A)** Cateterismo cardíaco con ventriculografía.
- ✅ **B)** Angiotomografía computarizada (Angio-TC) de tórax y abdomen con contraste IV.
- **C)** Resonancia magnética cardíaca con gadolinio.
- **D)** Radiografía de tórax en proyección lateral.

**Explicación:** En el paciente estable la Angio-TC toracoabdominal tiene sensibilidad y especificidad >95 %, es rápida y delimita el colgajo intimal y extensión a ramas; en inestables se prefiere ecocardiograma transesofágico a pie de cama.

**Descarte de distractores:**
- **A):** El cateterismo es invasivo, lento y conlleva riesgo de canular la luz falsa.
- **C):** La RM es demasiado prolongada en una emergencia vital.
- **D):** La radiografía carece de sensibilidad suficiente para confirmar o descartar disección.

### enarm_voluno_c004_r3 (tratamiento · dificil)

**¿Cuál es la secuencia farmacológica inicial correcta para frenar la progresión de la disección?**

- ✅ **A)** Betabloqueador IV primero (esmolol o labetalol) para FC <60 lpm, y luego vasodilatador IV (nicardipino o nitroprusiato) si falta alcanzar PAS 100-120 mmHg.
- **B)** Nitroprusiato de sodio IV en monoterapia inicial para normalizar TA rápidamente.
- **C)** Enoxaparina terapéutica y doble antiagregación mientras se realiza la TC.
- **D)** Nifedipino sublingual 10 mg seguido de captopril 25 mg vía oral.

**Explicación:** La terapia anti-impulso exige bloquear primero la frecuencia cardíaca y contractilidad (dP/dt) con betabloqueador IV (<60 lpm) antes de añadir vasodilatador para meta de PAS 100-120 mmHg.

**Descarte de distractores:**
- **B):** Un vasodilatador puro inicial provoca taquicardia refleja, eleva el estrés de cizallamiento y propaga la disección.
- **C):** Anticoagular o antiagregar en disección aórtica puede desencadenar hemorragia fatal.
- **D):** El nifedipino sublingual está proscrito y causa taquicardia refleja peligrosa.

### enarm_voluno_c004_r4 (tratamiento · media)

**Confirmada una disección Stanford tipo A (aorta ascendente), ¿cuál es el tratamiento definitivo?**

- **A)** Manejo médico conservador en UCI con nueva TC en 7 días.
- **B)** Colocación ambulatoria de endoprótesis en 2 semanas.
- ✅ **C)** Reparación quirúrgica abierta de urgencia por cirugía cardiotorácica.
- **D)** Trombólisis dirigida por catéter de la luz falsa.

**Explicación:** La disección Stanford tipo A constituye una emergencia quirúrgica absoluta por riesgo inmediato de ruptura libre, taponamiento cardíaco, insuficiencia aórtica aguda o isquemia coronaria.

**Descarte de distractores:**
- **A):** El manejo médico exclusivo aplica a Stanford tipo B no complicada.
- **B):** Diferir cirugía aumenta la mortalidad ~1-2 % por cada hora transcurrida.
- **D):** La trombólisis está absolutamente contraindicada.

## 5. enarm_voluno_c005 — Cardiología · Hipertensión Arterial y Urgencia vs Emergencia Hipertensiva

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-076-08 / IMSS-155-08 Hipertensión Arterial Sistémica y Crisis Hipertensivas · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 54 años con diabetes mellitus tipo 2 de 7 años tratada con metformina. En consulta externa asintomática presenta TA promedio estandarizada de 152/96 mmHg en dos visitas separadas. IMC 29 kg/m2, exploración sin alteraciones. Laboratorios: creatinina 0.9 mg/dL, K+ 4.3 mEq/L, HbA1c 6.8 %, relación albúmina/creatinina urinaria (RAC) de 125 mg/g.

### enarm_voluno_c005_r1 (tratamiento · facil)

**Además de cambios en el estilo de vida, ¿qué fármaco antihipertensivo de primera línea está especialmente indicado?**

- **A)** Metoprolol succinato en monoterapia.
- **B)** Combinación simultánea de enalapril + losartán para doble bloqueo SRAA.
- ✅ **C)** IECA (enalapril) o ARA-II (losartán/telmisartán).
- **D)** Hidralazina vía oral cada 8 horas.

**Explicación:** En pacientes con HTA + DM2 + albuminuria (RAC >=30 mg/g), la GPC y NOM-030 indican IECA o ARA-II como primera elección por su efecto nefroprotector y antiproteinúrico.

**Descarte de distractores:**
- **A):** Los betabloqueadores no son primera línea en HTA sin cardiopatía isquémica, IC o arritmia.
- **B):** Combinar IECA + ARA-II está contraindicado por riesgo de hiperkalemia, LRA e hipotensión sin beneficio adicional.
- **D):** La hidralazina no es terapia crónica ambulatoria de primera línea.

### enarm_voluno_c005_r2 (diagnostico · facil)

**Seis meses después, tras abandonar el tratamiento por 3 semanas, acude a urgencias con TA 190/114 mmHg, cefalea occipital leve, exploración neurológica normal, fondo de ojo sin papiledema ni exudados, ECG, creatinina y troponina normales. ¿Cómo se clasifica y maneja?**

- ✅ **A)** Urgencia hipertensiva — reinicio/ajuste de antihipertensivo oral con reducción gradual en 24-48 horas.
- **B)** Emergencia hipertensiva — infusión IV inmediata de nitroprusiato.
- **C)** Urgencia hipertensiva — nifedipino 10 mg sublingual para normalizar TA en 30 minutos.
- **D)** Seudohipertensión — alta sin tratamiento y cita en 6 meses.

**Explicación:** La ausencia de daño agudo a órgano blanco define una urgencia hipertensiva, cuyo manejo consiste en reiniciar o ajustar fármacos vía oral buscando descenso gradual en 24-48 horas.

**Descarte de distractores:**
- **B):** Sin daño agudo a órgano blanco no está indicada terapia IV ni hospitalización en choque.
- **C):** El nifedipino sublingual está proscrito por riesgo de hipotensión brusca e isquemia cerebral/coronaria.
- **D):** Requiere reajuste inmediato de terapia oral y revaloración en 24-72 h.

### enarm_voluno_c005_r3 (tratamiento · media)

**Si la paciente presentara encefalopatía hipertensiva (confusión, crisis convulsiva, papiledema y TC sin hemorragia), ¿cuál es la meta correcta de descenso tensional en la primera hora?**

- **A)** Normalizar TA por debajo de 120/80 mmHg en 15 minutos.
- **B)** No disminuir la TA en las primeras 24 horas en ningún cuadro neurológico.
- **C)** Reducir la TA sistólica 50 % inmediatamente con furosemida IV.
- ✅ **D)** Reducir la presión arterial media (TAM) no más del 20-25 % en la primera hora con fármacos IV titulables.

**Explicación:** En la emergencia hipertensiva general (como encefalopatía hipertensiva) se reduce la TAM máximo 20-25 % en la primera hora mediante fármacos IV titulables (labetalol o nicardipino) para preservar la autorregulación cerebral.

**Descarte de distractores:**
- **A):** Normalizar bruscamente la TA en hipertensos crónicos provoca hipoperfusión e infarto en zona limítrofe.
- **B):** La hipertensión permisiva aplica al EVC isquémico no trombolizado, no a la encefalopatía hipertensiva.
- **C):** Bajar 50 % es peligroso y la furosemida no es primera línea sin edema pulmonar.

## 6. enarm_voluno_c006 — Cardiología · Insuficiencia Cardíaca con FEVI Reducida (ICFEr)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-219-10 / Guía ESC-AHA Insuficiencia Cardíaca Aguda y Crónica · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Masculino de 67 años con antecedente de infarto anterior hace 2 años acude por disnea de medianos esfuerzos, ortopnea de 3 almohadas y edema maleolar progresivo de 3 semanas. TA 124/76 mmHg, FC 84 lpm, FR 20 rpm, SpO2 94 %. A la exploración destaca ingurgitación yugular, tercer ruido cardíaco (S3) y estertores crepitantes bibasales. Laboratorios: NT-proBNP 2,450 pg/mL, creatinina 1.1 mg/dL, TFG 68 mL/min, K+ 4.4 mEq/L. Ecocardiograma transtorácico reporta FEVI de 32 % con acinesia anteroseptal.

### enarm_voluno_c006_r1 (tratamiento · media)

**Una vez controlada la congestión con furosemida, ¿qué combinación farmacológica fundacional ha demostrado reducir la mortalidad y hospitalizaciones en este paciente con ICFEr?**

- **A)** Digoxina + furosemida + amlodipino + dinitrato de isosorbide.
- ✅ **B)** ARNI (sacubitril/valsartán) o IECA + betabloqueador cardioselectivo (bisoprolol/carvedilol/metoprolol succinato) + espironolactona + iSGLT2 (dapagliflozina/empagliflozina).
- **C)** Verapamilo + furosemida + losartán + ácido acetilsalicílico.
- **D)** Ivabradina + hidroclorotiazida + amiodarona + atorvastatina.

**Explicación:** La cuádruple terapia fundacional de la IC con FEVI reducida (<=40 %) que reduce mortalidad cardiovascular y por todas las causas comprende: IECA o ARNI + betabloqueador con evidencia (bisoprolol, carvedilol, metoprolol succinato) + antagonista de receptor mineralocorticoide (espironolactona/eplerenona) + iSGLT2 (dapagliflozina/empagliflozina).

**Descarte de distractores:**
- **A):** La digoxina y la furosemida mejoran síntomas pero no reducen mortalidad; el amlodipino no es pilar modificador de mortalidad en ICFEr.
- **C):** El verapamilo es un calcioantagonista no dihidropiridínico con efecto inotrópico negativo contraindicado en ICFEr.
- **D):** Amiodarona e hidroclorotiazida no constituyen terapia fundacional reductora de mortalidad en ICFEr.

### enarm_voluno_c006_r2 (tratamiento · media)

**¿Cuál de los siguientes medicamentos debe evitarse estrictamente en este paciente por riesgo de descompensación aguda y deterioro hemodinámico?**

- **A)** Empagliflozina 10 mg vía oral cada 24 horas.
- **B)** Carvedilol iniciado a dosis bajas con titulación progresiva.
- ✅ **C)** Diltiazem y antiinflamatorios no esteroideos (AINE).
- **D)** Espironolactona 25 mg vía oral vigilando potasio y creatinina.

**Explicación:** Los calcioantagonistas no dihidropiridínicos (verapamilo, diltiazem) deprimen la contractilidad miocárdica en ICFEr, y los AINE inhiben prostaglandinas renales causando retención hidrosalina, resistencia a diuréticos y lesión renal aguda.

**Descarte de distractores:**
- **A):** Los iSGLT2 reducen hospitalizaciones y mortalidad incluso en pacientes sin diabetes.
- **B):** El carvedilol titulado desde dosis bajas en paciente euvolémico reduce mortalidad ~34 %.
- **D):** La espironolactona mejora sobrevida siempre que K+ <5.0 mEq/L y TFG >30 mL/min.

### enarm_voluno_c006_r3 (complicacion · media)

**Tres meses después ingresa a urgencias por edema agudo pulmonar hipertensivo: TA 186/108 mmHg, FC 118 lpm, FR 32 rpm, SpO2 84 %, estertores hasta ápices y diaforesis. ¿Cuál es el manejo inicial prioritario?**

- ✅ **A)** Ventilación mecánica no invasiva (CPAP/BiPAP) + nitroglicerina IV + furosemida IV en posición sedente.
- **B)** Bolo de solución salina 1,000 mL + metoprolol 5 mg IV inmediato.
- **C)** Digitalización rápida con digoxina IV como única medida inicial.
- **D)** Observación con oxígeno a 2 L/min por puntas nasales y furosemida oral.

**Explicación:** El edema agudo pulmonar hipertensivo requiere disminución rápida de precarga y poscarga con vasodilatador IV (nitroglicerina), diurético de asa IV (furosemida) y soporte respiratorio con presión positiva no invasiva (CPAP/BiPAP), la cual reduce el trabajo respiratorio y la necesidad de intubación.

**Descarte de distractores:**
- **B):** Administrar cristaloides empeora el edema pulmonar y el betabloqueador IV agudo puede precipitar choque cardiogénico.
- **C):** La digoxina tiene inicio lento y no resuelve la crisis hipertensiva ni la congestión pulmonar aguda.
- **D):** El paciente presenta hipoxemia grave e insuficiencia respiratoria que exige presión positiva y terapia IV inmediata.

## 7. enarm_voluno_c007 — Cardiología · Fibrilación Auricular y Anticoagulación

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-014-08 / Guía ESC-AHA Fibrilación Auricular · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** gpc_nom

> Femenina de 72 años con hipertensión arterial controlada y diabetes mellitus tipo 2 acude a consulta por palpitaciones irregulares y fatiga leve de 10 días de evolución. TA 134/82 mmHg, FC 106 lpm irregular, FR 16 rpm, SpO2 97 %. ECG: ritmo irregularmente irregular sin ondas P identificables y complejos QRS estrechos. Ecocardiograma sin valvulopatía mitral reumática ni prótesis mecánica; creatinina 0.9 mg/dL (TFG 64 mL/min).

### enarm_voluno_c007_r1 (diagnostico · facil)

**¿Cuál es el puntaje CHA2DS2-VASc de esta paciente y su conducta respecto a anticoagulación oral?**

- **A)** CHA2DS2-VASc de 2 puntos — suficiente con ácido acetilsalicílico 100 mg/día.
- ✅ **B)** CHA2DS2-VASc de 4 puntos — anticoagulación oral obligatoria preferentemente con anticoagulante oral directo (apixabán, rivaroxabán o dabigatrán).
- **C)** CHA2DS2-VASc de 1 punto — no requiere anticoagulación.
- **D)** CHA2DS2-VASc de 6 puntos — anticoagulación únicamente con warfarina por ser mujer.

**Explicación:** La paciente suma 4 puntos en CHA2DS2-VASc: edad 65-74 años (+1), sexo femenino (+1), hipertensión (+1) y diabetes (+1). Con puntaje >=3 en mujeres (>=2 en hombres) sin estenosis mitral moderada-severa ni prótesis mecánica, está indicada la anticoagulación oral crónica, prefiriendo ACOD sobre antagonistas de vitamina K por menor riesgo de hemorragia intracraneal.

**Descarte de distractores:**
- **A):** El puntaje real es 4 y el AAS ya no se recomienda para prevención de EVC en fibrilación auricular.
- **C):** Subestima el riesgo tromboembólico al omitir edad, HTA, DM2 y sexo.
- **D):** No suma 6 puntos ni requiere warfarina obligatoria (la warfarina es obligatoria solo en prótesis valvular mecánica o estenosis mitral moderada-grave).

### enarm_voluno_c007_r2 (tratamiento · media)

**Como la fibrilación auricular lleva 10 días (>48 horas) y se contempla cardioversión eléctrica electiva, ¿qué requisito es indispensable antes de cardiovertir?**

- **A)** Cardiovertir inmediatamente sin anticoagulación porque la paciente está estable.
- ✅ **B)** Anticoagulación terapéutica durante al menos 3 semanas previas (o descartar trombo en orejuela izquierda mediante ecocardiograma transesofágico) y continuar anticoagulación mínimo 4 semanas después.
- **C)** Administrar un bolo único de enoxaparina 30 minutos antes y suspender al egresar.
- **D)** Realizar prueba de esfuerzo en banda antes de la cardioversión.

**Explicación:** En FA de >=48 horas o duración desconocida existe riesgo alto de trombo en orejuela auricular izquierda; se requieren >=3 semanas de anticoagulación efectiva previa (o ETE que descarte trombo) más al menos 4 semanas posteriores (y en esta paciente, de forma indefinida por su CHA2DS2-VASc).

**Descarte de distractores:**
- **A):** Cardiovertir sin anticoagulación ni ETE en FA >48 h conlleva alto riesgo de EVC embólico.
- **C):** Una dosis aislada de enoxaparina no disuelve un trombo ya formado ni cubre el aturdimiento auricular post-cardioversión.
- **D):** La prueba de esfuerzo no evalúa trombos intracavitarios.

### enarm_voluno_c007_r3 (tratamiento · facil)

**Si la paciente llegara a urgencias en FA con respuesta ventricular de 168 lpm, TA 74/46 mmHg, confusión y dolor torácico isquémico agudo, ¿cuál sería la intervención inmediata?**

- **A)** Amiodarona oral 200 mg cada 8 horas.
- **B)** Digoxina 0.25 mg vía oral y esperar 2 horas.
- ✅ **C)** Cardioversión eléctrica sincronizada inmediata (previa sedación breve si es posible).
- **D)** Metoprolol oral 50 mg y ecocardiograma transesofágico diferido.

**Explicación:** De acuerdo con ACLS, toda taquiarritmia con inestabilidad hemodinámica (hipotensión, alteración del estado mental, choque, angina isquémica o edema pulmonar agudo) se trata con cardioversión eléctrica sincronizada inmediata, independientemente del tiempo de evolución.

**Descarte de distractores:**
- **A):** Los antiarrítmicos orales son demasiado lentos ante choque cardiogénico.
- **B):** La digoxina no revierte de inmediato una taquiarritmia inestable.
- **D):** Esperar fármacos orales o ETE en un paciente inestable pone en riesgo vital inmediato.

## 8. enarm_voluno_c008 — Cardiología · Taquicardia Supraventricular y Síndrome de Wolff-Parkinson-White

**Troncal:** mi · **Idioma:** es · **GPC:** Manual ACLS AHA / GPC Diagnóstico y Tratamiento de Taquiarritmias Supraventriculares · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 26 años sin comorbilidades acude a urgencias por palpitaciones rápidas de inicio súbito hace 45 minutos y sensación de golpeteo en cuello. TA 116/74 mmHg, FC 188 lpm regular, FR 18 rpm, SpO2 99 %, consciente y sin dolor torácico. ECG: taquicardia regular de complejo QRS estrecho (85 ms) sin ondas P visibles antes del QRS.

### enarm_voluno_c008_r1 (tratamiento · facil)

**Las maniobras vagales (Valsalva modificada) no revierten la arritmia. ¿Cuál es el fármaco de primera línea en esta paciente estable?**

- ✅ **A)** Adenosina 6 mg IV en bolo ultrarrápido seguido de lavado con 20 mL de solución salina (segunda dosis de 12 mg si persiste).
- **B)** Lidocaína 1.5 mg/kg IV en bolo lento.
- **C)** Atropina 1 mg IV cada 3 minutos.
- **D)** Desfibrilación no sincronizada a 200 J bifásicos.

**Explicación:** En una taquicardia regular de QRS estrecho estable (clásicamente reentrada nodal AV) refractaria a maniobras vagales, la adenosina 6 mg IV rápida (+12 mg si no revierte) es el fármaco de primera elección según ACLS.

**Descarte de distractores:**
- **B):** La lidocaína es antiarrítmico ventricular, no primera línea en TSV de QRS estrecho.
- **C):** La atropina acelera la conducción AV y se usa en bradicardia sintomática, no en taquicardia.
- **D):** La paciente está estable y en todo caso la cardioversión sería sincronizada, nunca desfibrilación no sincronizada.

### enarm_voluno_c008_r2 (diagnostico · media)

**Tras revertir a ritmo sinusal, el ECG basal muestra intervalo PR corto (<120 ms), empastamiento inicial del QRS (onda delta) y QRS prolongado. ¿Cuál es el diagnóstico de base?**

- **A)** Síndrome de Brugada tipo 1.
- **B)** Bloqueo auriculoventricular de segundo grado Mobitz I.
- ✅ **C)** Síndrome de Wolff-Parkinson-White (preexcitación por vía accesoria).
- **D)** Síndrome de QT largo congénito.

**Explicación:** La combinación de PR corto (<120 ms), onda delta y antecedentes de taquiarritmias paroxísticas define el síndrome de Wolff-Parkinson-White (conducción anterógrada rápida por haz accesorio de Kent).

**Descarte de distractores:**
- **A):** El síndrome de Brugada muestra elevación del ST en aleta de tiburón en V1-V2 con bloqueo incompleto de rama derecha.
- **B):** El Mobitz I prolonga progresivamente el PR hasta que una onda P no conduce.
- **D):** El QT largo prolonga la repolarización ventricular (QTc >460 ms) y predispone a Torsades de Pointes, sin onda delta.

### enarm_voluno_c008_r3 (tratamiento · dificil)

**Si un paciente con Wolff-Parkinson-White ingresa con fibrilación auricular preexcitada (taquicardia irregularmente irregular de QRS ancho y polimorfo), ¿qué grupo de fármacos está estrictamente contraindicado por riesgo de fibrilación ventricular?**

- **A)** Procainamida IV o ibutilida.
- ✅ **B)** Bloqueadores del nodo AV (adenosina, verapamilo, diltiazem, digoxina, betabloqueadores y amiodarona).
- **C)** Cardioversión eléctrica sincronizada.
- **D)** Ablación electiva por radiofrecuencia de la vía accesoria tras estabilizar.

**Explicación:** Bloquear el nodo AV en una FA preexcitada desvía todos los impulsos auriculares hacia la vía accesoria (de periodo refractario muy corto), acelerando la respuesta ventricular y precipitando fibrilación ventricular. Se maneja con cardioversión eléctrica o procainamida IV.

**Descarte de distractores:**
- **A):** La procainamida IV prolonga el periodo refractario de la vía accesoria y es el fármaco de elección en paciente estable.
- **C):** La cardioversión eléctrica sincronizada es siempre segura y prioritaria ante inestabilidad.
- **D):** La ablación con catéter es el tratamiento curativo definitivo del síndrome de WPW sintomático.

## 9. enarm_voluno_c009 — Cardiología · Valvulopatías (Estenosis Aórtica Severa)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-505-11 / Guía ESC-AHA Enfermedad Valvular Cardíaca · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Masculino de 75 años sin diabetes ni cardiopatía coronaria conocida acude por dos episodios de síncope al subir escaleras, disnea de esfuerzos progresiva y angina típica en los últimos 4 meses. TA 118/78 mmHg, FC 74 lpm. A la exploración: pulso carotídeo de ascenso lento y amplitud disminuida (parvus et tardus), segundo ruido disminuido y soplo mesosistólico rudo grado IV/VI en segundo espacio intercostal derecho irradiado a ambas carótidas.

### enarm_voluno_c009_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y la etiología más frecuente en este grupo de edad?**

- ✅ **A)** Estenosis aórtica severa — degenerativa calcificada senil.
- **B)** Insuficiencia aórtica crónica — cardiopatía reumática.
- **C)** Estenosis mitral severa — endocarditis bacteriana previa.
- **D)** Miocardiopatía hipertrófica obstructiva — mutación de cadena pesada de miosina.

**Explicación:** La tríada clásica de angina, síncope de esfuerzo y disnea junto con pulso parvus et tardus y soplo mesosistólico eyectivo irradiado a carótidas define estenosis aórtica; en mayores de 70 años la causa principal es la calcificación degenerativa (en <65 años suele ser válvula bicúspide).

**Descarte de distractores:**
- **B):** La insuficiencia aórtica produce pulso saltón (Corrigan), presión de pulso amplia y soplo diastólico aspirativo.
- **C):** La estenosis mitral genera retumbo diastólico en ápex con chasquido de apertura, sin irradiación carotídea.
- **D):** La miocardiopatía hipertrófica se presenta en jóvenes/adultos con pulso bífido y soplo que aumenta con Valsalva sin irradiación clásica a carótidas.

### enarm_voluno_c009_r2 (estudio_inicial · media)

**¿Qué criterios ecocardiográficos Doppler definen una estenosis aórtica severa clásica de alto gradiente?**

- **A)** Área valvular >2.0 cm2 y gradiente medio <15 mmHg.
- ✅ **B)** Área valvular <=1.0 cm2, gradiente medio >=40 mmHg y velocidad pico del chorro >=4.0 m/s.
- **C)** Área valvular 1.5 cm2 y fracción regurgitante >50 %.
- **D)** Gradiente pico 20 mmHg y engrosamiento pericárdico >4 mm.

**Explicación:** El ecocardiograma transtorácico Doppler confirma estenosis aórtica severa con área valvular <=1.0 cm2 (o indexada <=0.6 cm2/m2), gradiente transvalvular medio >=40 mmHg y velocidad máxima >=4.0 m/s.

**Descarte de distractores:**
- **A):** Esos valores corresponden a una válvula normal o esclerosis sin estenosis significativa.
- **C):** Un área de 1.5 cm2 es estenosis leve-moderada y la fracción regurgitante mide insuficiencia, no estenosis.
- **D):** El engrosamiento pericárdico evalúa pericarditis constrictiva.

### enarm_voluno_c009_r3 (tratamiento · media)

**Confirmada estenosis aórtica severa sintomática, ¿cuál es la única intervención que modifica la supervivencia a largo plazo?**

- **A)** Tratamiento médico definitivo con vasodilatadores potentes (hidralazina y nitratos).
- ✅ **B)** Reemplazo valvular aórtico (quirúrgico o implante transcatéter TAVI según evaluación del Heart Team y riesgo quirúrgico).
- **C)** Valvuloplastia mitral percutánea con balón.
- **D)** Anticoagulación crónica con warfarina para disolver el calcio valvular.

**Explicación:** Una vez aparecen síntomas (angina, síncope o falla cardíaca), la supervivencia mediana sin intervención es de 2-5 años; el reemplazo valvular aórtico (SAVR o TAVI en >=75 años o riesgo alto/intermedio) es la única terapia que mejora la sobrevida.

**Descarte de distractores:**
- **A):** Los vasodilatadores potentes pueden provocar hipotensión severa y síncope ante una poscarga fija, sin modificar la historia natural.
- **C):** La valvuloplastia mitral con balón trata la estenosis mitral reumática, no la válvula aórtica calcificada.
- **D):** La anticoagulación no revierte la calcificación valvular.

## 10. enarm_voluno_c010 — Cardiología · Endocarditis Infecciosa (Criterios de Duke)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-404-10 Diagnóstico y Tratamiento de la Endocarditis Infecciosa · **NOM:** NOM-045-SSA2-2005 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Masculino de 34 años con antecedente de uso de drogas intravenosas acude por fiebre persistente de 39.2 °C, escalofríos, tos productiva y dolor pleurítico de 6 días. TA 108/66 mmHg, FC 114 lpm, FR 24 rpm, SpO2 91 %. Exploración: soplo holosistólico que aumenta con la inspiración profunda (signo de Rivero-Carvallo) en foco tricuspídeo y lesiones maculares eritematosas indoloras en palmas. Radiografía de tórax: múltiples nódulos pulmonares bilaterales cavitados.

### enarm_voluno_c010_r1 (diagnostico · facil)

**¿Cuál es el agente etiológico más probable y el hallazgo dermatológico descrito?**

- **A)** Streptococcus bovis — nódulos de Osler.
- ✅ **B)** Staphylococcus aureus — lesiones de Janeway (émbolos sépticos pulmonares desde endocarditis tricuspídea).
- **C)** Enterococcus faecalis — manchas de Roth.
- **D)** Grupo HACEK — eritema marginado de Jones.

**Explicación:** En usuarios de drogas IV la endocarditis afecta típicamente la válvula tricúspide (soplo que aumenta con la inspiración + émbolos sépticos pulmonares cavitados) y el agente causal más frecuente es Staphylococcus aureus. Las lesiones maculares indoloras palmoplantares son lesiones de Janeway (microémbolos sépticos).

**Descarte de distractores:**
- **A):** S. bovis (S. gallolyticus) se asocia a neoplasia colorrectal y los nódulos de Osler son dolorosos en pulpejos.
- **C):** Las manchas de Roth son hemorragias retinianas con centro pálido vistas en fondo de ojo, no en palmas.
- **D):** El eritema marginado es un criterio mayor de fiebre reumática, no de endocarditis aguda.

### enarm_voluno_c010_r2 (estudio_inicial · facil)

**¿Cuál es la conducta diagnóstica inicial obligatoria antes de iniciar antibióticos intravenosos?**

- **A)** Iniciar vancomicina inmediata y tomar un solo hemocultivo a las 24 horas.
- ✅ **B)** Tomar 3 sets de hemocultivos (aerobio y anaerobio) de sitios de venopunción distintos antes del antibiótico y solicitar ecocardiograma transtorácico.
- **C)** Realizar biopsia de las lesiones palmares para cultivo micótico.
- **D)** Solicitar antiestreptolisinas O (ASLO) y cultivo faríngeo.

**Explicación:** Los dos criterios mayores de Duke son hemocultivos positivos para microorganismos típicos y evidencia de compromiso endocárdico (vegetación/absceso/nueva regurgitación) en ecocardiograma. Siempre deben tomarse al menos 3 sets de hemocultivos antes de iniciar antibióticos empíricos (salvo choque séptico donde se toman en minutos sin retrasar >1 h).

**Descarte de distractores:**
- **A):** Dar antibióticos antes de los hemocultivos negativiza el cultivo y dificulta la terapia dirigida.
- **C):** La biopsia palmar no sustituye los hemocultivos ni el ecocardiograma.
- **D):** ASLO y exudado faríngeo son para fiebre reumática, no para endocarditis infecciosa.

### enarm_voluno_c010_r3 (tratamiento · media)

**Mientras se reciben resultados de hemocultivos y antibiograma en un paciente con sospecha aguda de endocarditis en válvula nativa con riesgo de S. aureus resistente a meticilina (SARM), ¿qué esquema empírico inicial está indicado?**

- **A)** Amoxicilina vía oral 500 mg cada 8 horas por 10 días.
- ✅ **B)** Vancomicina IV (cubriendo SARM) asociada a ceftriaxona o cefepime/gentamicina según contexto clínico, ajustando al aislamiento.
- **C)** Azitromicina IV monoterapia durante 5 días.
- **D)** Fluconazol oral y observación ambulatoria.

**Explicación:** La terapia empírica en endocarditis aguda en válvula nativa con riesgo de SARM requiere cobertura bactericida IV inmediata con vancomicina (y desescalar a dicloxacilina/cefalosporina de 1a generación si resulta S. aureus sensible a meticilina, pues los betalactámicos son superiores en SASM).

**Descarte de distractores:**
- **A):** Los esquemas orales ambulatorios son inadecuados en endocarditis bacteriana aguda.
- **C):** Los macrólidos son bacteriostáticos y no tienen eficacia en endocarditis estafilocócica.
- **D):** La endocarditis por Candida es rara como primera hipótesis empírica y requiere manejo IV/quirúrgico, no fluconazol oral ambulatorio.

### enarm_voluno_c010_r4 (prevencion · media)

**¿En cuál de los siguientes pacientes SÍ está indicada profilaxis antibiótica (amoxicilina 2 g VO 30-60 min antes) previa a una extracción dental con sangrado gingival?**

- **A)** Prolapso de válvula mitral leve sin antecedentes.
- ✅ **B)** Portador de prótesis valvular cardíaca o antecedente de endocarditis infecciosa previa.
- **C)** Comunicación interventricular reparada hace 5 años sin defectos residuales.
- **D)** Hipertensión arterial crónica con soplo funcional inocente.

**Explicación:** La profilaxis de endocarditis antes de procedimientos dentales con manipulación gingival/periapical se limita estrictamente a pacientes de alto riesgo: prótesis valvular o material protésico, endocarditis previa, cardiopatía congénita cianógena no reparada (o reparada con material protésico <6 meses / defecto residual) y trasplante cardíaco con valvulopatía.

**Descarte de distractores:**
- **A):** El prolapso mitral ya no tiene indicación de profilaxis antibiótica.
- **C):** Las cardiopatías congénitas reparadas completamente hace >6 meses sin defectos residuales no requieren profilaxis.
- **D):** Los soplos funcionales no conllevan riesgo alto de endocarditis.

## 11. enarm_voluno_c011 — Endocrinología · Diabetes Mellitus Tipo 2 y Nefroprotección

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-718-18 Diagnóstico y Tratamiento Farmacológico de la Diabetes Mellitus Tipo 2 · **NOM:** NOM-015-SSA2-2010 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 52 años con IMC 31.4 kg/m2, antecedente de infarto agudo de miocardio hace 1 año e hipertensión arterial. Acude a control de rutina asintomático. Laboratorios: glucosa plasmática en ayuno 142 mg/dL, HbA1c 7.9 % (repetida y confirmada en 7.8 %), creatinina 1.2 mg/dL (TFG 64 mL/min/1.73 m2), relación albúmina/creatinina urinaria (RAC) 90 mg/g, LDL 112 mg/dL.

### enarm_voluno_c011_r1 (diagnostico · facil)

**¿Cuál de los siguientes umbrales confirma el diagnóstico de diabetes mellitus tipo 2 según NOM-015 y criterios ADA vigentes?**

- **A)** Glucosa en ayuno >=110 mg/dL en una sola determinación.
- **B)** HbA1c >=6.0 % sin síntomas.
- ✅ **C)** Glucosa plasmática en ayuno >=126 mg/dL, HbA1c >=6.5 %, glucosa a las 2 h de CTOG (75 g) >=200 mg/dL, o glucosa al azar >=200 mg/dL con síntomas clásicos.
- **D)** Glucosa postprandial de 165 mg/dL junto con IMC >30 kg/m2.

**Explicación:** El diagnóstico de DM2 se establece con glucosa en ayuno >=126 mg/dL, HbA1c >=6.5 %, CTOG 2 h >=200 mg/dL (confirmados en dos pruebas salvo hiperglucemia sintomática clara) o glucosa aleatoria >=200 mg/dL con poliuria, polidipsia y pérdida de peso.

**Descarte de distractores:**
- **A):** Glucosa en ayuno entre 100 y 125 mg/dL corresponde a glucosa alterada en ayuno (prediabetes), no diabetes.
- **B):** HbA1c de 5.7 a 6.4 % define prediabetes.
- **D):** Glucosa a las 2 h de 140-199 mg/dL es intolerancia a la glucosa, no diabetes manifiesta.

### enarm_voluno_c011_r2 (tratamiento · media)

**Además de cambios en estilo de vida y metformina, considerando su antecedente de enfermedad cardiovascular aterosclerótica y albuminuria, ¿qué clase farmacológica debe añadirse prioritariamente?**

- **A)** Glibenclamida 5 mg antes de cada comida.
- **B)** Acarbosa 50 mg con alimentos.
- **C)** Pioglitazona 30 mg cada 24 horas.
- ✅ **D)** Inhibidor de SGLT2 (empagliflozina/dapagliflozina) o agonista de receptor GLP-1 con beneficio cardiovascular demostrado.

**Explicación:** En DM2 con enfermedad cardiovascular aterosclerótica establecida y/o enfermedad renal diabética (albuminuria), los iSGLT2 y los arGLP-1 reducen eventos cardiovasculares mayores, hospitalización por IC y progresión renal independientemente de la HbA1c basal.

**Descarte de distractores:**
- **A):** Las sulfonilureas como glibenclamida aumentan riesgo de hipoglucemia y ganancia ponderal sin protección cardiorrenal.
- **B):** La acarbosa solo reduce picos postprandiales con alta intolerancia gastrointestinal y sin reducción de mortalidad cardiovascular.
- **C):** Las tiazolidinedionas provocan retención hídrica y están contraindicadas ante riesgo o presencia de insuficiencia cardíaca.

### enarm_voluno_c011_r3 (tratamiento · media)

**¿Por debajo de qué tasa de filtrado glomerular (TFG) está estrictamente contraindicada la metformina por riesgo de acidosis láctica?**

- ✅ **A)** TFG <30 mL/min/1.73 m2.
- **B)** TFG <60 mL/min/1.73 m2.
- **C)** TFG <75 mL/min/1.73 m2.
- **D)** TFG <90 mL/min/1.73 m2.

**Explicación:** La metformina es segura hasta TFG >=45 mL/min; entre 30 y 44 mL/min se reduce la dosis al 50 % (máx. 1,000 mg/día) sin iniciarla de novo, y con TFG <30 mL/min/1.73 m2 está estrictamente contraindicada.

**Descarte de distractores:**
- **B):** Con TFG entre 45 y 59 mL/min se puede continuar metformina a dosis habitual con vigilancia renal periódica.
- **C):** TFG de 75 mL/min no representa restricción alguna para metformina.
- **D):** TFG <90 mL/min no contraindica metformina.

## 12. enarm_voluno_c012 — Endocrinología · Cetoacidosis Diabética (CAD) y Candado del Potasio

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-227-10 Diagnóstico y Tratamiento de la Cetoacidosis Diabética en Niños y Adultos · **NOM:** NOM-015-SSA2-2010 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 23 años con diabetes mellitus tipo 1 abandona insulina por infección urinaria. Ingresa a urgencias con dolor abdominal difuso, vómito, deshidratación severa y respiración profunda y rápida (Kussmaul). TA 92/58 mmHg, FC 122 lpm, FR 28 rpm, Temp 37.9 °C. Laboratorios: glucosa 430 mg/dL, pH venoso 7.12, HCO3 9 mEq/L, Na+ 131 mEq/L, K+ sérico 3.0 mEq/L, Cl- 98 mEq/L, beta-hidroxibutirato 6.2 mmol/L.

### enarm_voluno_c012_r1 (tratamiento · facil)

**¿Cuál es la primera intervención prioritaria al ingreso de esta paciente en urgencias?**

- ✅ **A)** Reanimación hídrica inmediata con solución salina isotónica al 0.9 % (15-20 mL/kg o 1,000 mL en la primera hora).
- **B)** Bolo inmediato de bicarbonato de sodio 100 mEq IV.
- **C)** Infusión inmediata de insulina regular a 0.2 U/kg/h antes de hidratar.
- **D)** Administración de solución glucosada al 5 % para evitar hipoglucemia.

**Explicación:** La expansión del volumen intravascular con solución salina isotónica 0.9 % es siempre el paso inicial prioritario en CAD para restaurar perfusión tisular, mejorar el filtrado glomerular y disminuir hormonas contrarreguladoras.

**Descarte de distractores:**
- **B):** El bicarbonato solo se considera en acidosis extrema con pH <6.9; su uso rutinario empeora la hipokalemia y acidosis paradójica del SNC.
- **C):** La insulina nunca precede a la hidratación y en esta paciente está además temporalmente bloqueada por el potasio < 3.5 mEq/L.
- **D):** La dextrosa al 5 % se agrega únicamente cuando la glucemia desciende a 200-250 mg/dL.

### enarm_voluno_c012_r2 (tratamiento · dificil)

**Considerando que el potasio sérico inicial reportado es de 3.0 mEq/L, ¿cuál es la conducta obligatoria respecto a la infusión de insulina regular IV?**

- **A)** Iniciar insulina en bolo de 0.15 U/kg + infusión inmediata y repetir potasio en 4 horas.
- **B)** Usar insulina glargina subcutánea porque no desplaza potasio.
- ✅ **C)** Posponer el inicio de la insulina IV y reponer primero potasio IV (20-40 mEq/h) hasta alcanzar K+ ≥ 3.5 mEq/L.
- **D)** Administrar gluconato de calcio y suspender líquidos intravenosos.

**Explicación:** Candado crítico de seguridad en CAD: si el potasio sérico es < 3.5 mEq/L, está estrictamente contraindicado iniciar insulina porque promueve entrada intracelular de K+ y puede causar arritmias ventriculares fatales o parálisis respiratoria. Se repone K+ primero hasta ≥ 3.5 mEq/L (consenso ADA/EASD/JBDS 2024; ADA 2009 usaba 3.3 mEq/L).

**Descarte de distractores:**
- **A):** Iniciar insulina con K+ de 3.0 mEq/L precipita hipokalemia grave y paro cardíaco.
- **B):** Toda insulina activa la bomba Na+/K+-ATPasa e induce entrada de potasio a la célula; además en CAD aguda se usa insulina regular IV.
- **D):** El gluconato de calcio estabiliza membrana en hiperkalemia, no corrige hipokalemia.

### enarm_voluno_c012_r3 (tratamiento · media)

**Horas después la glucemia desciende a 220 mg/dL, pero el pH sigue en 7.22, HCO3 en 13 mEq/L y la brecha aniónica continúa elevada (18 mEq/L). ¿Qué ajuste debe hacerse?**

- **A)** Suspender de inmediato la infusión de insulina para evitar hipoglucemia.
- ✅ **B)** Mantener la infusión de insulina (ajustada a 0.02-0.05 U/kg/h) y cambiar/añadir soluciones con dextrosa al 5 % para mantener glucemia entre 150 y 200 mg/dL hasta cerrar la brecha aniónica.
- **C)** Cambiar a metformina oral y egresar a piso.
- **D)** Administrar glucagón IM y suspender soluciones IV.

**Explicación:** La cetoacidosis se resuelve más lento que la hiperglucemia. Al llegar a 200-250 mg/dL se agrega dextrosa al 5 % y se continúa la insulina IV para suprimir la cetogénesis hasta cumplir criterios de resolución (glucosa <200, pH >7.3, HCO3 >=15-18 y brecha aniónica <=12).

**Descarte de distractores:**
- **A):** Suspender la insulina antes de cerrar la brecha aniónica provoca rebote inmediato de cetoacidosis.
- **C):** La transición a insulina subcutánea (traslapando 1-2 h con la infusión IV) se hace solo tras resolver la CAD, nunca con metformina.
- **D):** El glucagón estimula lipólisis y cetogénesis, empeorando la CAD.

## 13. enarm_voluno_c013 — Endocrinología · Estado Hiperosmolar Hiperglucémico (EHH)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-227-10 / Consenso ADA Crisis Hiperglucémicas en Adultos · **NOM:** NOM-015-SSA2-2010 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 76 años con diabetes mellitus tipo 2 y neumonía adquirida en la comunidad presenta somnolencia progresiva y mucosas extremadamente secas tras 5 días de baja ingesta hídrica. TA 88/54 mmHg, FC 116 lpm. Laboratorios: glucosa 840 mg/dL, Na+ medido 134 mEq/L, K+ 4.2 mEq/L, BUN 58 mg/dL, creatinina 2.4 mg/dL, pH arterial 7.36, HCO3 21 mEq/L, cetonas séricas negativas.

### enarm_voluno_c013_r1 (diagnostico · media)

**¿Cuál es el diagnóstico y el valor aproximado de la osmolaridad sérica efectiva (2xNa + Glucosa/18)?**

- **A)** Cetoacidosis diabética severa — osmolaridad efectiva 290 mOsm/kg.
- **B)** Hiponatremia dilucional aislada — osmolaridad efectiva 268 mOsm/kg.
- ✅ **C)** Estado hiperosmolar hiperglucémico — osmolaridad efectiva ~315 a >320 mOsm/kg (con Na+ corregido ~146 mEq/L).
- **D)** Acidosis láctica asociada a metformina — osmolaridad efectiva 280 mOsm/kg.

**Explicación:** Glucemia >600 mg/dL, hiperosmolaridad severa (2x134 + 840/18 = 268 + 46.7 = 314.7 mOsm/kg con Na+ medido, y Na+ real corregido = 134 + 1.6x7.4 = ~146 mEq/L que evidencia déficit severo de agua libre), pH >7.3, HCO3 >18 y ausencia de cetosis confirman EHH.

**Descarte de distractores:**
- **A):** En CAD hay acidosis metabólica (pH <7.3, HCO3 <18) y cetonemia significativa.
- **B):** Es una pseudohiponatremia por arrastre osmótico de la glucosa; el sodio corregido es en realidad hipernatrémico.
- **D):** El pH arterial de 7.36 y HCO3 de 21 descartan acidosis láctica severa.

### enarm_voluno_c013_r2 (tratamiento · media)

**Una vez estabilizada la hemodinamia inicial con solución salina 0.9 %, y confirmado un sodio corregido de 146 mEq/L, ¿qué solución intravenosa de mantenimiento corresponde y cuál es el pilar terapéutico principal del EHH?**

- ✅ **A)** Solución salina al 0.45 % (hipotónica) — el pilar del EHH es la reposición intensiva de volumen (déficit típico de 8-12 litros).
- **B)** Solución hipertónica al 3 % — para elevar aún más la osmolaridad.
- **C)** Restricción hídrica estricta a 500 mL/24 h.
- **D)** Dextrosa al 10 % en infusión continua desde el ingreso.

**Explicación:** Tras la reanimación inicial con NaCl 0.9 %, cuando el sodio corregido es normal o elevado (>=135-145 mEq/L) se cambia a solución salina al 0.45 % para reponer el enorme déficit de agua libre característico del EHH (mayor mortalidad que CAD).

**Descarte de distractores:**
- **B):** La solución hipertónica al 3 % empeoraría la hiperosmolaridad y el deterioro neurológico.
- **C):** La restricción hídrica en EHH es letal por choque hipovolémico y trombosis.
- **D):** La dextrosa solo se añade cuando la glucosa baja a ~250-300 mg/dL en EHH.

### enarm_voluno_c013_r3 (complicacion · media)

**¿Por qué es fundamental vigilar la velocidad de descenso de la osmolaridad y administrar tromboprofilaxis en el EHH?**

- **A)** Porque el EHH tiene alto riesgo de hemorragia digestiva y alcalosis respiratoria.
- ✅ **B)** Porque el descenso excesivamente rápido de la osmolaridad causa edema cerebral y el estado hiperosmolar confiere alto riesgo tromboembólico (EVC, TVP/TEP).
- **C)** Porque el EHH siempre evoluciona a hipotiroidismo central.
- **D)** Porque la solución salina al 0.45 % induce hiperkalemia inmediata.

**Explicación:** La deshidratación extrema y la hiperviscosidad del EHH aumentan eventos trombóticos (requiere tromboprofilaxis con heparina), mientras que bajar la osmolaridad >3 mOsm/kg/h o la glucosa demasiado rápido puede precipitar edema cerebral o mielinólisis.

**Descarte de distractores:**
- **A):** La complicación vascular dominante en EHH es trombótica, no hemorrágica.
- **C):** El EHH no tiene relación directa con hipotiroidismo central.
- **D):** Las soluciones sin potasio y la insulina descienden el potasio sérico, no lo elevan.

## 14. enarm_voluno_c014 — Endocrinología · Hipotiroidismo Primario, Embarazo y Coma Mixedematoso

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-265-16 Diagnóstico y Tratamiento de Hipotiroidismo Primario y Subclínico en el Adulto · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 31 años acude por astenia progresiva, aumento de 4 kg, estreñimiento, intolerancia al frío y piel seca de 6 meses. Bocio difuso firme no doloroso. Laboratorios: TSH 18.4 mUI/L (normal 0.4-4.0), T4 libre 0.5 ng/dL (baja), anticuerpos anti-peroxidasa tiroidea (anti-TPO) marcadamente positivos.

### enarm_voluno_c014_r1 (diagnostico · facil)

**¿Cuál es la causa más frecuente de hipotiroidismo primario en zonas con aporte suficiente de yodo como México?**

- **A)** Tiroiditis subaguda granulomatosa de De Quervain.
- **B)** Adenoma hipofisario no funcionante.
- ✅ **C)** Tiroiditis linfocítica crónica autoinmune (tiroiditis de Hashimoto).
- **D)** Carcinoma anaplásico de tiroides.

**Explicación:** La tiroiditis de Hashimoto (mediada por anticuerpos anti-TPO y anti-tiroglobulina) es la primera causa de hipotiroidismo primario en poblaciones yodo-suficientes.

**Descarte de distractores:**
- **A):** La tiroiditis de De Quervain cursa clásicamente con dolor cervical intenso postviral y tirotoxicosis transitoria inicial.
- **B):** Un adenoma hipofisario causa hipotiroidismo secundario (TSH baja o inapropiadamente normal con T4L baja).
- **D):** El carcinoma anaplásico se presenta en ancianos como masa cervical de crecimiento rápido y pétrea.

### enarm_voluno_c014_r2 (tratamiento · media)

**La paciente inicia levotiroxina en ayuno y meses después confirma embarazo de 6 semanas. ¿Qué ajuste inmediato debe realizarse a su dosis de levotiroxina?**

- **A)** Suspender levotiroxina durante el primer trimestre por riesgo de teratogenicidad.
- **B)** Disminuir la dosis al 50 % hasta el parto.
- **C)** Mantener exactamente la misma dosis sin repetir TSH hasta el puerperio.
- ✅ **D)** Incrementar la dosis aproximadamente 25-30 % de inmediato (p. ej. 2 dosis extra por semana) y vigilar TSH cada 4 semanas buscando TSH <2.5 mUI/L en 1er trimestre.

**Explicación:** En el embarazo aumentan la globulina fijadora de tiroxina (TBG) y los requerimientos fetales de hormona tiroidea; debe incrementarse la levotiroxina ~25-30 % desde la confirmación del embarazo para prevenir aborto, preeclampsia y déficit neurocognitivo fetal.

**Descarte de distractores:**
- **A):** La levotiroxina es totalmente segura en el embarazo; suspenderla pone en alto riesgo el neurodesarrollo fetal.
- **B):** Reducir la dosis profundiza el hipotiroidismo materno-fetal.
- **C):** Se requiere ajuste inmediato y monitoreo seriado de TSH cada 4 semanas durante la primera mitad del embarazo.

### enarm_voluno_c014_r3 (complicacion · dificil)

**En un adulto mayor con hipotiroidismo no tratado que ingresa en coma mixedematoso (hipotermia 33.8 °C, hiponatremia, bradicardia, hipoventilación e hipotensión), ¿qué fármaco debe administrarse ANTES o simultáneamente con la levotiroxina IV?**

- ✅ **A)** Hidrocortisona IV (100 mg cada 8 horas) hasta descartar insuficiencia suprarrenal concomitante.
- **B)** Metimazol 20 mg por sonda nasogástrica.
- **C)** Propranolol 5 mg IV para control de frecuencia cardíaca.
- **D)** Yodo radioactivo I-131 urgente.

**Explicación:** La administración aislada de levotiroxina acelera el metabolismo del cortisol endógeno y puede desencadenar una crisis suprarrenal letal si coexiste insuficiencia adrenal (autoinmune o hipopituitarismo). Siempre se inicia hidrocortisona IV en dosis de estrés junto con levotiroxina IV.

**Descarte de distractores:**
- **B):** El metimazol bloquea la síntesis tiroidea y agravaría mortalmente el coma mixedematoso.
- **C):** El paciente ya presenta bradicardia e hipotensión; el propranolol es letal en coma mixedematoso.
- **D):** El I-131 destruye tejido tiroideo y se usa en hipertiroidismo/cáncer diferenciado.

## 15. enarm_voluno_c015 — Endocrinología · Enfermedad de Graves y Tormenta Tiroidea

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-514-12 Diagnóstico y Tratamiento de la Enfermedad de Graves en Mayores de 18 Años · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias

> Femenina de 38 años con diagnóstico previo de enfermedad de Graves (exoftalmos bilateral y bocio difuso con soplo tiroideo) sin apego a tratamiento ingresa tras cirugía de apendicectomía de urgencia con agitación psicomotriz que progresa a estupor, fiebre de 40.3 °C, vómito, diarrea e ictericia leve. TA 104/58 mmHg, FC 156 lpm en fibrilación auricular. TSH <0.01 mUI/L, T4 libre 5.8 ng/dL. Puntaje de Burch-Wartofsky: 75 puntos.

### enarm_voluno_c015_r1 (diagnostico · facil)

**Con un puntaje de Burch-Wartofsky >=45 puntos, fiebre extrema, alteración del SNC y taquiarritmia, ¿cuál es el diagnóstico?**

- **A)** Tiroiditis silente postparto.
- ✅ **B)** Tormenta tiroidea (crisis tirotóxica).
- **C)** Feocromocitoma suprarrenal bilateral.
- **D)** Hipotiroidismo subclínico descompensado.

**Explicación:** Un puntaje >=45 en la escala de Burch-Wartofsky (disfunción termorreguladora, SNC, GI/hepática, cardiovascular y evento precipitante como cirugía o infección) confirma tormenta tiroidea, emergencia endocrina de alta mortalidad.

**Descarte de distractores:**
- **A):** La tiroiditis silente causa tirotoxicosis leve y transitoria sin falla orgánica ni Burch-Wartofsky elevado.
- **C):** El feocromocitoma cursa con paroxismos hipertensivos severos y TSH normal.
- **D):** La TSH suprimida con T4L muy alta indica tirotoxicosis severa, lo opuesto a hipotiroidismo.

### enarm_voluno_c015_r2 (tratamiento · dificil)

**¿Cuál es la secuencia farmacológica correcta y el candado de tiempo al administrar solución de yodo (Lugol o yoduro de potasio) en tormenta tiroidea?**

- **A)** Administrar solución de Lugol primero y esperar 24 horas para iniciar tionamidas.
- ✅ **B)** Iniciar propranolol + propiltiouracilo (o metimazol) + hidrocortisona IV, y administrar la solución de yodo (Lugol) AL MENOS 1 HORA DESPUÉS de la tionamida.
- **C)** Indicar únicamente ácido acetilsalicílico para la fiebre y cirugía tiroidea inmediata.
- **D)** Administrar yodo radioactivo I-131 de urgencia en sala de choque.

**Explicación:** El manejo múltiple ataca todos los ejes: propranolol (bloqueo beta y conversión T4->T3), propiltiouracilo (bloquea síntesis y conversión periférica T4->T3), hidrocortisona (bloquea conversión T4->T3 y cubre insuficiencia adrenal relativa) y Lugol (efecto Wolff-Chaikoff que inhibe liberación) SIEMPRE >=1 hora después de la tionamida para impedir que el yodo sirva de sustrato para sintetizar más hormona (efecto Jod-Basedow).

**Descarte de distractores:**
- **A):** Dar yodo antes de bloquear la peroxidasa con tionamida dispara nueva síntesis hormonal y agrava la tormenta.
- **C):** El AAS está contraindicado porque desplaza T4/T3 de las proteínas plasmáticas aumentando hormona libre (usar paracetamol y medios físicos).
- **D):** El I-131 puede liberar masivamente hormona preformada por tiroiditis actínica y empeorar fatalmente la tormenta.

### enarm_voluno_c015_r3 (tratamiento · media)

**Si esta paciente se encontrara en la semana 8 de embarazo con enfermedad de Graves compensada, ¿qué antitiroideo se elige en el primer trimestre y cuál en el segundo-tercer trimestre?**

- **A)** Metimazol todo el embarazo sin cambios.
- **B)** Yodo radioactivo I-131 en la semana 12.
- ✅ **C)** Propiltiouracilo (PTU) en el primer trimestre y cambio a metimazol en segundo y tercer trimestre.
- **D)** Levotiroxina a dosis supresoras.

**Explicación:** El metimazol se asocia a embriopatía (aplasia cutis, atresia de coanas/esofágica) durante la organogénesis (1er trimestre), por lo que se elige PTU en el 1er trimestre y se cambia a metimazol en el 2o y 3er trimestre por el mayor riesgo de hepatotoxicidad materna del PTU.

**Descarte de distractores:**
- **A):** El metimazol debe evitarse en el primer trimestre por riesgo teratogénico.
- **B):** El yodo radioactivo está absolutamente contraindicado en el embarazo (destruye la tiroides fetal).
- **D):** La levotiroxina agrava el hipertiroidismo.

### enarm_voluno_c015_r4 (complicacion · media)

**Tres semanas después de iniciar metimazol ambulatorio, la paciente acude por fiebre de 38.8 °C y odinofagia intensa. ¿Cuál es la conducta inmediata obligatoria?**

- **A)** Continuar metimazol y prescribir paracetamol por faringitis viral.
- ✅ **B)** Suspender de inmediato la tionamida y solicitar biometría hemática urgente con diferencial para descartar agranulocitosis.
- **C)** Duplicar la dosis de metimazol por sospecha de recaída.
- **D)** Solicitar perfil tiroideo en 4 semanas sin suspender el fármaco.

**Explicación:** La agranulocitosis (neutrófilos <500/mm3) es una reacción adversa idiosincrática potencialmente mortal de las tionamidas (0.2-0.5 %); ante fiebre u odinofagia se debe suspender el fármaco de inmediato y tomar biometría hemática urgente.

**Descarte de distractores:**
- **A):** Ignorar fiebre/odinofagia bajo tionamidas puede evolucionar rápidamente a sepsis neutropénica mortal.
- **C):** Duplicar la dosis profundizaría la mielotoxicidad.
- **D):** No puede esperarse 4 semanas ni continuar la exposición al agente causal.

## 16. enarm_voluno_c016 — Neumología · Neumonía Adquirida en la Comunidad (CURB-65) y Derrame Paraneumónico

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-234-09 Prevención, Diagnóstico y Tratamiento de la Neumonía Adquirida en la Comunidad en Adultos · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** gpc_nom, salud_publica

> Masculino de 69 años con antecedente de hipertensión arterial controlada acude a urgencias por fiebre de 39.1 °C, tos con expectoración herrumbrosa, dolor torácico pleurítico derecho y confusión reciente de 48 horas. TA 88/54 mmHg, FC 114 lpm, FR 32 rpm, SpO2 87 %. A la exploración se ausculta síndrome de condensación en base pulmonar derecha con estertores crepitantes y egofonía. Laboratorios: leucocitos 17,800/mm3 con neutrofilia, urea 54 mg/dL (BUN 25 mg/dL). Radiografía de tórax: consolidación lobar inferior derecha con broncograma aéreo.

### enarm_voluno_c016_r1 (diagnostico · facil)

**¿Cuál es el puntaje CURB-65 de este paciente y el nivel de atención indicado?**

- **A)** CURB-65 de 2 puntos — manejo ambulatorio estrecho con amoxicilina oral.
- **B)** CURB-65 de 1 punto — alta inmediata con azitromicina por 5 días.
- **C)** CURB-65 de 3 puntos — hospitalización en sala general únicamente.
- ✅ **D)** CURB-65 de 5 puntos — neumonía grave con indicación de manejo hospitalario intensivo (valorar UCI).

**Explicación:** El paciente cumple los 5 criterios de CURB-65: Confusión (+1), Urea >42 mg/dL o BUN >19 mg/dL (+1), frecuencia Respiratoria >=30 rpm (+1), tensión arterial sistólica <90 o diastólica <=60 mmHg (+1) y edad >=65 años (+1). Un puntaje >=3 define neumonía grave con alta mortalidad que requiere hospitalización y valoración en UCI.

**Descarte de distractores:**
- **A):** Tiene 5 criterios positivos, no 2; además el manejo ambulatorio se reserva para CURB-65 de 0-1.
- **B):** Subestima gravemente la inestabilidad hemodinámica, confusión, taquipnea y azotemia.
- **C):** Cumple todos los criterios (5 puntos) y presenta hipotensión e hipoxemia severa que ameritan valoración de UCI.

### enarm_voluno_c016_r2 (tratamiento · media)

**Sin factores de riesgo para Pseudomonas aeruginosa ni S. aureus resistente a meticilina, ¿cuál es el esquema antibiótico empírico intravenoso de primera elección?**

- ✅ **A)** Cefotaxima o ceftriaxona IV asociada a un macrólido (claritromicina o azitromicina) o bien una fluoroquinolona respiratoria (levofloxacino/moxifloxacino).
- **B)** Amoxicilina sola vía oral 500 mg cada 8 horas.
- **C)** Ciprofloxacino IV en monoterapia.
- **D)** Vancomicina + metronidazol IV como esquema estándar de toda NAC.

**Explicación:** En la NAC hospitalizada sin factores de riesgo para Pseudomonas ni SARM, la primera línea es un betalactámico antineumocócico IV (ceftriaxona, cefotaxima o ampicilina/sulbactam) más un macrólido (o una fluoroquinolona respiratoria; en UCI siempre terapia combinada con betalactámico + macrólido o fluoroquinolona).

**Descarte de distractores:**
- **B):** La amoxicilina oral en monoterapia es únicamente para NAC leve ambulatoria sin comorbilidades.
- **C):** Ciprofloxacino carece de actividad adecuada contra Streptococcus pneumoniae (principal agente de NAC).
- **D):** Vancomicina y metronidazol no cubren neumococo ni atípicos de forma estándar y se reservan para sospecha específica de SARM o absceso/aspiración.

### enarm_voluno_c016_r3 (complicacion · dificil)

**A las 72 horas persiste fiebre y en el ultrasonido torácico aparece un derrame pleural derecho moderado. La toracocentesis reporta líquido turbio con pH 7.12, glucosa 38 mg/dL, DHL 1,280 U/L (relación DHL líquido/suero 1.8) y tinción de Gram con diplococos Gram positivos. ¿Cuál es la conducta terapéutica obligatoria?**

- **A)** Mantener únicamente el mismo antibiótico y repetir radiografía en 7 días.
- **B)** Administrar furosemida 40 mg IV cada 12 horas por sospecha de trasudado.
- ✅ **C)** Colocación inmediata de sonda endopleural (drenaje torácico) además de continuar antibioticoterapia IV.
- **D)** Iniciar corticosteroides sistémicos a dosis altas y suspender antibióticos.

**Explicación:** Se trata de un derrame paraneumónico complicado / empiema (exudado por criterios de Light con pH <7.20, glucosa <40-60 mg/dL, DHL >1,000 U/L y Gram positivo). Todo derrame paraneumónico complicado o empiema exige drenaje pleural urgente con sonda endopleural además de antibióticos.

**Descarte de distractores:**
- **A):** La observación sin drenaje permite organización fibrosa, sepsis persistente y atrapamiento pulmonar.
- **B):** Por criterios de Light es un exudado complicado, nunca un trasudado manejable con diuréticos.
- **D):** Suspender antibióticos y dar esteroides agravaría mortalmente la infección pleural.

## 17. enarm_voluno_c017 — Neumología · Tuberculosis Pulmonar (NOM-006-SSA2-2013)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-070-08 Diagnóstico y Tratamiento de Casos Nuevos de Tuberculosis Pulmonar · **NOM:** NOM-006-SSA2-2013 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom, salud_publica

> Masculino de 44 años con diabetes mellitus tipo 2 descontrolada acude a consulta por tos con expectoración mucopurulenta de 4 semanas de evolución, hemoptisis leve, fiebre vespertina, sudoración nocturna y pérdida de 6 kg de peso. A la exploración se auscultan estertores subcrepitantes en ápice pulmonar derecho. Radiografía de tórax: infiltrado apical derecho con imagen cavitada de 3 cm.

### enarm_voluno_c017_r1 (estandar_oro · facil)

**De acuerdo con la NOM-006-SSA2-2013, ¿cuál es el estudio inicial de tamizaje en un sintomático respiratorio y cuál es el estándar de oro diagnóstico?**

- **A)** Prueba cutánea de tuberculina (PPD) como estudio confirmatorio único.
- **B)** Serología IgM/IgG sérica para Mycobacterium tuberculosis.
- ✅ **C)** Baciloscopía seriada en expectoración (3 muestras: al momento, matutina y tercera al entregar la segunda) o prueba molecular rápida (Xpert MTB/RIF), siendo el cultivo (Löwenstein-Jensen/MGIT) el estándar de oro.
- **D)** Broncoscopía con biopsia transbronquial obligatoria antes de cualquier estudio de esputo.

**Explicación:** La NOM-006 define sintomático respiratorio a toda persona con tos con expectoración o hemoptisis >=2 semanas (15 días); el abordaje inicial es baciloscopía seriada de 3 muestras (Ziehl-Neelsen) y/o prueba molecular rápida Xpert MTB/RIF (que además detecta resistencia a rifampicina), mientras que el cultivo constituye el estándar de oro.

**Descarte de distractores:**
- **A):** El PPD únicamente detecta infección tuberculosa latente o exposición previa/BCG, no confirma enfermedad pulmonar activa.
- **B):** Las pruebas serológicas para tuberculosis están desaconsejadas por la OMS por su baja precisión.
- **D):** La broncoscopía se reserva para casos con baciloscopías negativas y alta sospecha clínica o incapacidad para expectorar.

### enarm_voluno_c017_r2 (tratamiento · facil)

**Confirmada tuberculosis pulmonar sensible en un caso nuevo, ¿cuál es el esquema primario acortado estrictamente supervisado (TAES) indicado por la NOM-006?**

- ✅ **A)** Fase intensiva de 2 meses (60 dosis, lunes a sábado) con Isoniazida, Rifampicina, Pirazinamida y Etambutol (HRZE), seguida de fase de sostén de 4 meses (45 dosis, 3 veces/semana) con Isoniazida y Rifampicina (HR).
- **B)** Isoniazida en monoterapia diaria durante 6 meses.
- **C)** Rifampicina + levofloxacino por 3 meses exclusivamente.
- **D)** Estreptomicina intramuscular diaria por 6 meses sin fármacos orales.

**Explicación:** El esquema primario acortado TAES en México (NOM-006) consiste en 105 dosis totales en 6 meses: fase intensiva con HRZE (60 dosis, lunes a sábado por 2 meses) y fase de sostén con HR (45 dosis, lunes, miércoles y viernes por 4 meses).

**Descarte de distractores:**
- **B):** La monoterapia con isoniazida (6-9 meses) se utiliza únicamente para tuberculosis latente, nunca para enfermedad activa por riesgo de farmacorresistencia.
- **C):** Las fluoroquinolonas se reservan para esquemas de farmacorresistencia o intolerancia mayor.
- **D):** La estreptomicina no es monoterapia ni primera línea en casos nuevos.

### enarm_voluno_c017_r3 (complicacion · media)

**Al mes de tratamiento el paciente refiere parestesias en guante y calcetín en pies y manos, y su esposa (también en tratamiento) refiere dificultad para distinguir los colores rojo y verde. ¿A qué fármacos corresponden respectivamente estos efectos adversos?**

- **A)** Rifampicina (neuropatía) y Pirazinamida (discromatopsia).
- **B)** Etambutol (neuropatía) y Rifampicina (discromatopsia).
- **C)** Pirazinamida (neuropatía) e Isoniazida (neuritis óptica).
- ✅ **D)** Isoniazida (neuropatía periférica prevenible con piridoxina/vitamina B6) y Etambutol (neuritis óptica retrobulbar con pérdida de discriminación rojo-verde).

**Explicación:** La isoniazida depleta piridoxina (vitamina B6) produciendo neuropatía periférica (particularmente en diabéticos, embarazadas, desnutridos y VIH+, en quienes debe suplementarse piridoxina profiláctica); el etambutol causa neuritis óptica retrobulbar manifestada por disminución de agudeza visual y discromatopsia rojo-verde.

**Descarte de distractores:**
- **A):** La rifampicina tiñe secreciones de naranja e induce enzimas CYP450; la pirazinamida causa hiperuricemia/gota y hepatotoxicidad.
- **B):** Invierte los perfiles clásicos de toxicidad entre etambutol e isoniazida.
- **C):** La pirazinamida no produce neuropatía periférica típica ni la isoniazida es la causa clásica de discromatopsia rojo-verde.

### enarm_voluno_c017_r4 (prevencion · media)

**En el domicilio vive su hijo de 3 años asintomático, vacunado con BCG al nacer, con radiografía de tórax normal y PPD positivo (12 mm). Según la NOM-006, ¿cuál es la conducta indicada para el menor?**

- **A)** No requiere ninguna intervención porque ya recibió vacuna BCG.
- **B)** Iniciar esquema completo TAES de 4 fármacos durante 6 meses.
- ✅ **C)** Indicar quimioprofilaxis secundaria con Isoniazida (10 mg/kg/día, máx. 300 mg/día) durante 6 meses tras descartar tuberculosis activa.
- **D)** Aplicar una dosis de refuerzo de vacuna BCG inmediatamente.

**Explicación:** La NOM-006 indica terapia preventiva (quimioprofilaxis) con isoniazida durante 6 meses en contactos menores de 5 años (con o sin BCG) y en contactos de 5-14 años no vacunados con BCG o personas con VIH/inmunosupresión, una vez descartada enfermedad tuberculosa activa.

**Descarte de distractores:**
- **A):** La BCG protege contra formas graves (meníngea/miliar) pero no exime de quimioprofilaxis en menores de 5 años contactos domiciliarios.
- **B):** El esquema de 4 fármacos es solo para tuberculosis activa confirmada o probable, no para infección latente.
- **D):** No existe indicación de revacunación con BCG en contactos domiciliarios.

## 18. enarm_voluno_c018 — Neumología · EPOC Estable y Exacerbación Hipercápnica

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-037-08 Diagnóstico y Tratamiento de la Enfermedad Pulmonar Obstructiva Crónica / GOLD · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom, salud_publica

> Masculino de 66 años con índice tabáquico de 45 paquetes-año y diagnóstico previo de EPOC (espirometría con relación FEV1/FVC post-broncodilatador de 0.56 y FEV1 de 48 % del predicho). Acude a urgencias por aumento de disnea, incremento del volumen y purulencia del esputo de 3 días. TA 136/82 mmHg, FC 106 lpm, FR 28 rpm, SpO2 83 % al aire ambiente, uso de músculos accesorios, consciente y cooperador. Gasometría arterial: pH 7.28, PaCO2 64 mmHg, PaO2 52 mmHg, HCO3 29 mEq/L.

### enarm_voluno_c018_r1 (diagnostico · facil)

**¿Cuál es el criterio espirométrico indispensable para confirmar el diagnóstico de EPOC?**

- ✅ **A)** FEV1/FVC post-broncodilatador <0.70 (70 %) que demuestra limitación persistente al flujo aéreo.
- **B)** Prueba de broncodilatador positiva con aumento del FEV1 >12 % y >200 mL normalizando la relación.
- **C)** Capacidad vital forzada (FVC) disminuida con relación FEV1/FVC >0.85.
- **D)** Radiografía de tórax con abatimiento de hemidiafragmas sin necesidad de espirometría.

**Explicación:** La confirmación diagnóstica de EPOC exige espirometría forzada que demuestre obstrucción persistente al flujo aéreo con relación FEV1/FVC <0.70 posterior a la administración de broncodilatador.

**Descarte de distractores:**
- **B):** La reversibilidad completa con normalización es característica del asma bronquial.
- **C):** FVC baja con FEV1/FVC normal o alta (>0.80) sugiere patrón restrictivo, no obstructivo.
- **D):** La radiografía no confirma EPOC; la espirometría es obligatoria.

### enarm_voluno_c018_r2 (tratamiento · media)

**Al iniciar oxigenoterapia controlada en este paciente con exacerbación aguda de EPOC, ¿cuál es la meta de saturación de oxígeno (SpO2) y qué soporte ventilatorio está indicado por su gasometría?**

- **A)** Meta SpO2 98-100 % con mascarilla reservorio a 15 L/min sin soporte ventilatorio.
- ✅ **B)** Meta SpO2 88-92 % y ventilación mecánica no invasiva (BiPAP) inmediata por acidosis respiratoria aguda hipercápnica (pH <=7.35 y PaCO2 >=45 mmHg).
- **C)** No administrar oxígeno bajo ninguna circunstancia para no inhibir el impulso hipóxico.
- **D)** Intubación orotraqueal inmediata pese a estar consciente y cooperador.

**Explicación:** En exacerbación de EPOC la oxigenoterapia se titula a una meta de SpO2 de 88-92 % para corregir hipoxemia evitando hiperoxia (que empeora el desequilibrio V/Q y el efecto Haldane elevando PaCO2). Además, con pH 7.28 (<=7.35) y PaCO2 64 mmHg en paciente cooperador, la ventilación mecánica no invasiva (VMNI/BiPAP) es indicación de primera línea porque reduce intubación y mortalidad.

**Descarte de distractores:**
- **A):** La hiperoxia (SpO2 >92-95 %) en EPOC hipercápnico empeora la retención de CO2 y la narcosis hipercápnica.
- **C):** Privar de oxígeno a un paciente con PaO2 52 mmHg y SpO2 83 % produce hipoxia tisular grave.
- **D):** La VMNI debe intentarse primero en pacientes conscientes, estables y capaces de proteger la vía aérea.

### enarm_voluno_c018_r3 (tratamiento · media)

**Además de broncodilatadores de acción corta (salbutamol + ipratropio) y prednisona oral 40 mg/día por 5 días, ¿tiene indicación de antibioticoterapia empírica este paciente?**

- **A)** No, los antibióticos están contraindicados en todas las exacerbaciones de EPOC.
- **B)** Sí, únicamente si aparece consolidación lobar en la tomografía de tórax.
- ✅ **C)** Sí, porque cumple los 3 criterios cardinales de Anthonisen (aumento de disnea, aumento de volumen de esputo y purulencia del esputo) y requiere ventilación no invasiva.
- **D)** Sí, exclusivamente con vancomicina IV durante 14 días.

**Explicación:** Los antibióticos están indicados en exacerbación de EPOC cuando se presentan los 3 síntomas cardinales de Anthonisen, o 2 de ellos siendo uno el incremento de la purulencia del esputo, o cuando el paciente requiere ventilación mecánica (invasiva o no invasiva).

**Descarte de distractores:**
- **A):** Reducen mortalidad y fracaso terapéutico cuando hay criterios de Anthonisen o requerimiento de VMNI.
- **B):** No se requiere neumonía radiológica para indicar antibióticos en exacerbación purulenta de EPOC.
- **D):** Los gérmenes habituales son H. influenzae, S. pneumoniae y M. catarrhalis (amoxicilina/clavulanato, macrólido o doxiciclina por 5-7 días), no SARM.

## 19. enarm_voluno_c019 — Neumología · Crisis Asmática Severa y Manejo Escalonado (GINA)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC SS-009-08 / Guía GINA Diagnóstico y Tratamiento del Asma · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Femenina de 29 años con asma persistente tratada únicamente con salbutamol inhalado a demanda (usa 2 inhaladores al mes) ingresa a urgencias por disnea progresiva de 12 horas. Habla solo en palabras sueltas, sentada inclinada hacia adelante, diaforética. TA 130/80 mmHg, FC 128 lpm, FR 34 rpm, SpO2 88 %. A la auscultación se detecta disminución extrema del murmullo vesicular con silencio auscultatorio bilateral. Flujo espiratorio pico (PEF): 32 % del predicho. Gasometría arterial: pH 7.36, PaCO2 43 mmHg, PaO2 58 mmHg.

### enarm_voluno_c019_r1 (diagnostico · dificil)

**¿Qué significado pronóstico tiene encontrar una PaCO2 normal (43 mmHg) junto con silencio auscultatorio en esta paciente taquipneica?**

- **A)** Indica ventilación alveolar normal y resolución inminente de la crisis.
- ✅ **B)** Es un signo de alarma grave de fatiga muscular respiratoria y falla ventilatoria inminente (crisis asmática casi fatal).
- **C)** Descarta asma bronquial y confirma trastorno de ansiedad con hiperventilación.
- **D)** Sugiere alcalosis metabólica compensada por uso de salbutamol.

**Explicación:** En una crisis asmática con taquipnea intensa se espera hipocapnia (PaCO2 <35 mmHg) con alcalosis respiratoria. Una PaCO2 'normal' o en ascenso (>=42 mmHg) acompañada de tórax silencioso traduce fatiga de los músculos respiratorios y riesgo inminente de paro respiratorio.

**Descarte de distractores:**
- **A):** Lejos de ser tranquilizadora, la normocapnia en un asmático con FR 34 rpm es un signo ominoso de agotamiento ventilatorio.
- **C):** La hiperventilación por ansiedad cursa con hipocapnia marcada (PaCO2 <25-30 mmHg) y SpO2 normal.
- **D):** No explica la PaCO2 elevada para el grado de taquipnea ni el silencio auscultatorio.

### enarm_voluno_c019_r2 (tratamiento · media)

**Además de oxígeno suplementario (meta SpO2 93-95 %), nebulizaciones continuas/seriadas con salbutamol + bromuro de ipratropio y corticosteroide sistémico temprano, ¿qué fármaco IV adyuvante reduce hospitalización y broncoespasmo refractario en crisis asmática grave?**

- **A)** Propranolol 1 mg IV en bolo lento.
- ✅ **B)** Sulfato de magnesio 2 g IV infundido en 20 minutos.
- **C)** Morfina 5 mg IV para disminuir la frecuencia respiratoria.
- **D)** Acetilcisteína nebulizada como monoterapia.

**Explicación:** El sulfato de magnesio IV (2 g en 20 min en adultos) ejerce efecto broncodilatador por antagonismo de calcio en músculo liso bronquial y está recomendado como adyuvante en crisis asmática grave o con pobre respuesta inicial a SABA + ipratropio + esteroide sistémico.

**Descarte de distractores:**
- **A):** Los betabloqueadores no selectivos (propranolol) desencadenan broncoespasmo severo y están contraindicados.
- **C):** Los sedantes y opioides deprimen el centro respiratorio y precipitan paro respiratorio.
- **D):** Los mucolíticos nebulizados pueden irritar la vía aérea e inducir broncoespasmo paradójico.

### enarm_voluno_c019_r3 (prevencion · media)

**Al estabilizarse y egresar, considerando que usaba solo salbutamol a demanda (SABA) y sufrió una exacerbación grave, ¿qué cambio fundamental establece la guía GINA actual para su tratamiento controlador?**

- **A)** Mantener salbutamol solo a demanda aumentando la dosis máxima diaria.
- **B)** Iniciar monoterapia con LABA (salmeterol o formoterol) sin corticosteroide inhalado.
- ✅ **C)** Iniciar un corticosteroide inhalado combinado con formoterol (ICS-formoterol) como controlador y rescatador (vía preferida GINA), abandonando el uso de SABA en monoterapia.
- **D)** Prescribir montelukast en monoterapia y suspender todos los inhaladores.

**Explicación:** GINA desaconseja el tratamiento del asma con SABA en monoterapia en adultos y adolescentes por mayor riesgo de exacerbaciones graves y muerte; la vía preferida desde el Paso 1 en adelante es un corticosteroide inhalado combinado con formoterol (ICS-formoterol) a dosis bajas como rescate y/o mantenimiento (terapia MART).

**Descarte de distractores:**
- **A):** El sobreuso de SABA solo (>3 inhaladores/año) se asocia a inflamación no controlada y mayor mortalidad.
- **B):** Los LABA en monoterapia sin ICS están contraindicados en asma por incrementar la mortalidad relacionada con asma.
- **D):** Montelukast es menos eficaz que los ICS y no sustituye la terapia inhalada antiinflamatoria tras una crisis grave.

## 20. enarm_voluno_c020 — Neumología · Tromboembolia Pulmonar (TEP) Aguda

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-437-11 Diagnóstico y Tratamiento de la Enfermedad Tromboembólica Venosa · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, salud_publica

> Femenina de 56 años en día 10 postoperatorio de artroplastia total de rodilla izquierda (suspendió tromboprofilaxis al egresar) acude por disnea de inicio súbito, dolor torácico pleurítico y hemoptisis escasa. Exploración: TA 112/70 mmHg, FC 116 lpm, FR 26 rpm, SpO2 89 % al aire ambiente, aumento de volumen y dolor a la dorsiflexión en pantorrilla izquierda. Puntaje de Wells para TEP: 7.5 puntos (probabilidad alta). ECG: taquicardia sinusal y patrón S1Q3T3.

### enarm_voluno_c020_r1 (estudio_inicial · media)

**Con una probabilidad clínica alta (Wells 7.5 puntos) y paciente hemodinámicamente estable sin contraindicación para contraste, ¿cuál es el paso diagnóstico correcto?**

- **A)** Solicitar únicamente Dímero D y descartar TEP si sale en rango limítrofe.
- ✅ **B)** Solicitar directamente Angiotomografía pulmonar (Angio-TC de tórax) sin esperar ni depender de Dímero D, e iniciar anticoagulación empírica mientras se confirma.
- **C)** Solicitar gammagrama de ventilación/perfusión únicamente tras 48 horas de observación.
- **D)** Realizar radiografía simple de tórax y si es normal descartar TEP.

**Explicación:** El Dímero D solo es útil para descartar TEP en probabilidad clínica baja o intermedia (Wells <=4). En probabilidad alta (Wells >4 o >6) el valor predictivo negativo es insuficiente: debe realizarse directamente Angio-TC pulmonar (estándar diagnóstico de elección) e iniciar anticoagulación parenteral inmediata salvo contraindicación mayor.

**Descarte de distractores:**
- **A):** En probabilidad clínica alta el Dímero D no descarta TEP y retrasa el estudio definitivo.
- **C):** El gammagrama V/Q se reserva para contraindicación de contraste yodado (alergia grave, ERC severa) o embarazo con Rx normal.
- **D):** La radiografía de tórax suele ser normal en TEP; una placa normal nunca descarta el diagnóstico.

### enarm_voluno_c020_r2 (diagnostico · facil)

**¿Cuál es la alteración electrocardiográfica MÁS FRECUENTE en la tromboembolia pulmonar aguda?**

- **A)** Patrón de McGinn-White (S1Q3T3).
- **B)** Bloqueo auriculoventricular completo.
- **C)** Elevación difusa del segmento ST en todas las derivaciones.
- ✅ **D)** Taquicardia sinusal.

**Explicación:** Aunque el patrón S1Q3T3 es clásico en preguntas de examen (sugiere sobrecarga aguda del VD), es poco sensible; el hallazgo electrocardiográfico más frecuente en TEP es la taquicardia sinusal (seguida de cambios inespecíficos del ST-T o inversión de T en V1-V4).

**Descarte de distractores:**
- **A):** El patrón S1Q3T3 es específico de sobrecarga de VD pero solo aparece en ~10-20 % de los casos.
- **B):** El BAV completo no es manifestación típica de TEP.
- **C):** La elevación difusa del ST es característica de pericarditis aguda.

### enarm_voluno_c020_r3 (tratamiento · dificil)

**Si 30 minutos después la paciente desarrolla choque obstructivo sostenido (TA 76/44 mmHg >15 min) con ecocardiograma a pie de cama mostrando dilatación severa del ventrículo derecho (TEP de riesgo alto / masiva), ¿cuál es el tratamiento de reperfusión de primera línea en ausencia de contraindicaciones hemorrágicas absolutas?**

- ✅ **A)** Trombólisis sistémica intravenosa (alteplasa 100 mg en 2 horas) más anticoagulación.
- **B)** Rivaroxabán vía oral 15 mg cada 12 horas en monoterapia.
- **C)** Colocación aislada de filtro de vena cava inferior sin anticoagulación.
- **D)** Cargas masivas de solución salina (3,000 mL en 1 hora) como único tratamiento.

**Explicación:** La TEP de riesgo alto (inestabilidad hemodinámica/choque obstructivo) tiene mortalidad >25-50 % y requiere reperfusión urgente mediante trombólisis sistémica IV (alteplasa), a menos que exista contraindicación absoluta (como cirugía intracraneal o sangrado activo mayor; en postoperatorio reciente de rodilla se evalúa riesgo/beneficio o trombectomía mecánica dirigida por catéter/embolectomía quirúrgica).

**Descarte de distractores:**
- **B):** Los ACOD orales están indicados en TEP de riesgo bajo o intermedio estable, no como terapia de rescate en choque obstructivo.
- **C):** El filtro de vena cava no disuelve el trombo pulmonar ni revierte el choque obstructivo.
- **D):** Las cargas masivas de líquido sobredistienden el VD, desplazan el septum hacia el VI y empeoran el choque obstructivo.

## 21. enarm_voluno_c021 — Nefrología · Lesión Renal Aguda (KDIGO, FENa y Hemodiálisis Urgente)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-436-11 / Guías KDIGO Lesión Renal Aguda · **NOM:** NOM-003-SSA3-2010 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Masculino de 68 años hospitalizado por sepsis urinaria tratada con gentamicina y episodios de hipotensión sostenida hace 48 horas. Su creatinina sérica aumentó de 0.9 mg/dL basal a 3.4 mg/dL en 48 horas y su diuresis cayó a 15 mL/h durante las últimas 12 horas (peso 70 kg). Laboratorios urinarios: sodio urinario 58 mEq/L, fracción excretada de sodio (FENa) 3.4 %, osmolaridad urinaria 290 mOsm/kg. Sedimento urinario: abundantes cilindros granulosos pigmentados de color café lodoso y células epiteliales tubulares.

### enarm_voluno_c021_r1 (diagnostico · facil)

**Con base en los índices urinarios, el sedimento y el contexto clínico, ¿cuál es el diagnóstico fisiopatológico y estadio KDIGO más exacto?**

- **A)** Lesión renal aguda prerrenal por deshidratación — KDIGO estadio 1.
- **B)** Glomerulonefritis rápidamente progresiva — KDIGO estadio 2.
- **C)** Nefritis intersticial aguda alérgica — KDIGO estadio 1.
- ✅ **D)** Lesión renal aguda intrínseca por necrosis tubular aguda (NTA isquémica/nefrotóxica) — KDIGO estadio 3.

**Explicación:** Una creatinina >=3 veces el valor basal (0.9 -> 3.4 mg/dL) o diuresis <0.3 mL/kg/h por >=24 h define KDIGO estadio 3. El Na+ urinario >40 mEq/L, FENa >2 % (sin diuréticos), osmolaridad urinaria <350 mOsm/kg y cilindros granulosos café lodoso son patognomónicos de necrosis tubular aguda (NTA).

**Descarte de distractores:**
- **A):** En la LRA prerrenal el túbulo conserva su función: Na+ urinario <20 mEq/L, FENa <1 %, osmolaridad >500 mOsm/kg y sedimento blando/cilindros hialinos.
- **B):** La glomerulonefritis cursa con eritrocitos dismórficos y cilindros hemáticos, no cilindros granulosos café lodoso.
- **C):** La nefritis intersticial aguda suele presentar fiebre, exantema, eosinofilia y cilindros leucocitarios.

### enarm_voluno_c021_r2 (tratamiento · media)

**¿Cuál de los siguientes hallazgos constituye una indicación absoluta de terapia de sustitución renal (hemodiálisis) de urgencia en este paciente?**

- **A)** Creatinina sérica de 3.4 mg/dL en un paciente estable sin sobrecarga ni alteraciones electrolíticas.
- ✅ **B)** Acidosis metabólica refractaria (pH <7.1), hiperkalemia refractaria, edema agudo pulmonar refractario a diuréticos o uremia sintomática (pericarditis/encefalopatía urémica).
- **C)** Presencia aislada de cilindros granulosos en el examen general de orina.
- **D)** Nitrógeno ureico (BUN) de 52 mg/dL sin síntomas.

**Explicación:** Las indicaciones absolutas de diálisis urgente se resumen en la mnemotecnia AEIOU: Acidosis metabólica refractaria, alteraciones Electrolíticas graves (hiperkalemia refractaria), Intoxicaciones dializables (metanol, etilenglicol, litio, salicilatos), sobrecarga hídrica (Overload/edema pulmonar refractario) y Uremia clínica (pericarditis, encefalopatía o sangrado urémico).

**Descarte de distractores:**
- **A):** Un valor aislado de creatinina sin complicaciones refractarias no es indicación de diálisis urgente.
- **C):** Los cilindros granulosos confirman NTA pero no determinan necesidad inmediata de hemodiálisis.
- **D):** Un BUN de 52 mg/dL sin clínica urémica ni acidosis/hiperkalemia refractaria se maneja de forma conservadora.

### enarm_voluno_c021_r3 (tratamiento · media)

**¿Cuál es el error terapéutico más frecuente que debe evitarse en un paciente con NTA oligúrica sin evidencia de sobrecarga hídrica?**

- **A)** Suspender nefrotóxicos (aminoglucósidos, AINE, contraste) y ajustar dosis de fármacos a la TFG.
- ✅ **B)** Administrar furosemida o dopamina a 'dosis renal' con la intención de prevenir o acelerar la recuperación de la NTA.
- **C)** Mantener normovolemia y presión arterial media >=65 mmHg.
- **D)** Vigilar potasio sérico, estado ácido-base y balance hídrico estricto.

**Explicación:** Tanto la guía KDIGO como las GPC establecen que los diuréticos de asa NO previenen ni acortan la NTA (solo se usan para manejar sobrecarga de volumen sintomática) y la dopamina a dosis bajas está contraindicada por carecer de beneficio renal y causar arritmias/isquemia.

**Descarte de distractores:**
- **A):** Retirar nefrotóxicos y ajustar dosis es una medida fundamental y obligatoria.
- **C):** Preservar perfusión renal adecuada con TAM >=65 mmHg y euvolemia es pilar del soporte.
- **D):** El monitoreo electrolítico y de balance hídrico previene complicaciones fatales.

## 22. enarm_voluno_c022 — Medio Interno · Hiperkalemia Grave con Repercusión Electrocardiográfica

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-335-10 / Algoritmo ACLS-KDIGO Manejo de Hiperkalemia Aguda · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Masculino de 62 años con enfermedad renal crónica estadio 5 en hemodiálisis faltó a sus últimas dos sesiones. Acude a urgencias por debilidad muscular ascendente y malestar general. TA 148/84 mmHg, FC 56 lpm. Potasio sérico reportado en 7.1 mEq/L, pH 7.31, HCO3 17 mEq/L, glucosa 118 mg/dL. El ECG muestra ondas T picudas de base estrecha, prolongación del PR y ensanchamiento del complejo QRS a 140 ms.

### enarm_voluno_c022_r1 (tratamiento · facil)

**Ante el ensanchamiento del QRS y K+ de 7.1 mEq/L, ¿cuál es el PRIMER fármaco que debe administrarse en los siguientes 2 minutos?**

- **A)** Poliestireno sulfonato de sodio vía oral.
- **B)** Furosemida 80 mg IV en bolo.
- **C)** Bicarbonato de sodio oral.
- ✅ **D)** Gluconato de calcio al 10 % (30 mL IV en 10 minutos según UK Kidney Association 2023; esquema ACLS clásico: 10 mL = 1 g IV en 2–5 min bajo monitoreo cardíaco).

**Explicación:** Siempre que existan cambios electrocardiográficos de toxicidad miocárdica (ensanchamiento de QRS, pérdida de onda P o patrón sinusoidal) o K+ >=6.5 mEq/L con clínica, la prioridad absoluta es estabilizar la membrana del cardiomiocito con gluconato de calcio al 10 %: 30 mL IV en 10 minutos (UK Kidney Association 2023; esquema ACLS clásico: 10 mL = 1 g en 2–5 min; actúa en 1–3 min, dura 30–60 min y no baja el potasio sérico).

**Descarte de distractores:**
- **A):** Las resinas de intercambio tardan horas en actuar y no protegen contra paro cardíaco inmediato.
- **B):** El paciente está en ERC estadio 5 en hemodiálisis (anúrico/oligúrico) y la furosemida no protege la membrana cardíaca de inmediato.
- **C):** El bicarbonato oral no tiene efecto agudo ni estabiliza la membrana miocárdica.

### enarm_voluno_c022_r2 (tratamiento · media)

**Inmediatamente después de estabilizar la membrana cardíaca, ¿qué intervención logra el descenso MÁS RÁPIDO Y CONFIABLE del potasio sérico mediante redistribución intracelular?**

- ✅ **A)** Insulina regular 10 UI IV acompañada de solución glucosada al 50 % (25 g de dextrosa) para prevenir hipoglucemia, complementada con salbutamol nebulizado.
- **B)** Restricción dietética de potasio y repetir laboratorios en 12 horas.
- **C)** Espironolactona 25 mg vía oral.
- **D)** Enalapril 10 mg sublingual.

**Explicación:** La insulina regular IV (5-10 UI) junto con dextrosa (si glucemia <250 mg/dL) activa la bomba Na+/K+-ATPasa reduciendo el K+ en 0.5-1.2 mEq/L en 15-30 minutos; el salbutamol nebulizado (10-20 mg) tiene efecto sinérgico adicional.

**Descarte de distractores:**
- **B):** La dieta sola no corrige una hiperkalemia letal de 7.1 mEq/L.
- **C):** La espironolactona es un ahorrador de potasio que agrava la hiperkalemia.
- **D):** Los IECA inhiben la aldosterona y elevan aún más el potasio sérico.

### enarm_voluno_c022_r3 (tratamiento · facil)

**En este paciente con ERC estadio 5 y K+ de 7.1 mEq/L, ¿cuál es el método definitivo para eliminar el exceso corporal total de potasio?**

- **A)** Infusión de solución salina 0.9 % a 250 mL/h por 24 horas.
- **B)** Repetir gluconato de calcio cada 6 horas por 3 días.
- ✅ **C)** Hemodiálisis urgente.
- **D)** Administración de propranolol IV.

**Explicación:** El gluconato de calcio protege la membrana y la insulina/salbutamol solo desplazan temporalmente el potasio al espacio intracelular; en un paciente con ERC estadio 5, la hemodiálisis urgente es la vía más rápida y definitiva para extraer el potasio corporal total.

**Descarte de distractores:**
- **A):** Sobrecargar con volumen a un paciente en hemodiálisis precipita edema agudo pulmonar.
- **B):** El calcio no reduce el potasio sérico ni corporal total.
- **D):** Los betabloqueadores inhiben la entrada celular de K+ y empeoran la hiperkalemia.

## 23. enarm_voluno_c023 — Medio Interno · Hiponatremia Grave Sintomática y Síndrome de Desmielinización Osmótica

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-666-13 Diagnóstico y Tratamiento de la Hiponatremia en Adultos · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Femenina de 69 años con antecedente de carcinoma pulmonar de células pequeñas e inicio reciente de hidroclorotiazida ingresa a urgencias por somnolencia progresiva seguida de una crisis convulsiva tónico-clónica generalizada. TA 128/78 mmHg, FC 86 lpm, sin edemas ni datos de deshidratación (clínicamente euvolémica). Laboratorios: Na+ sérico 114 mEq/L, osmolaridad plasmática 242 mOsm/kg, osmolaridad urinaria 480 mOsm/kg, Na+ urinario 64 mEq/L, TSH y cortisol matutino normales.

### enarm_voluno_c023_r1 (diagnostico · media)

**¿Cuál es la clasificación exacta y la causa subyacente más probable de este trastorno electrolítico?**

- **A)** Hiponatremia hipertónica secundaria a hiperglucemia.
- **B)** Hiponatremia hipotónica hipervolémica por insuficiencia cardíaca.
- **C)** Hiponatremia hipotónica hipovolémica por diarrea secretora.
- ✅ **D)** Hiponatremia hipotónica euvolémica grave por SIADH paraneoplásico (agravada por tiazida).

**Explicación:** Osmolaridad plasmática baja (<275 mOsm/kg), estado clínico euvolémico, orina inapropiadamente concentrada (Osm urinaria >100 mOsm/kg), natriuresis elevada (Na+ urinario >40 mEq/L) y función tiroidea/suprarrenal normal confirman SIADH, clásicamente paraneoplásico del cáncer pulmonar de células pequeñas.

**Descarte de distractores:**
- **A):** La osmolaridad plasmática está baja (242 mOsm/kg), lo que confirma hiponatremia hipotónica verdadera.
- **B):** La paciente no presenta edemas ni sobrecarga hídrica (es euvolémica).
- **C):** En pérdidas extrarrenales hipovolémicas el Na+ urinario sería bajo (<20 mEq/L) y habría signos de deshidratación.

### enarm_voluno_c023_r2 (tratamiento · dificil)

**Dado que la paciente presenta síntomas neurológicos graves (crisis convulsiva), ¿cuál es el tratamiento inmediato indicado en urgencias?**

- **A)** Restricción hídrica aislada y vigilar en 24 horas.
- ✅ **B)** Solución salina hipertónica al 3 % en bolo de 100-150 mL IV en 10-20 minutos (repetible hasta elevar Na+ 4-6 mEq/L y ceder los síntomas graves).
- **C)** Solución salina al 0.9 % a 2,000 mL en 2 horas.
- **D)** Elevar el sodio sérico 20 mEq/L en las primeras 6 horas para normalizarlo a 134 mEq/L de inmediato.

**Explicación:** Toda hiponatremia con síntomas neurológicos graves (convulsiones, coma, deterioro rostrocaudal) es una emergencia por edema cerebral y requiere bolos controlados de solución salina hipertónica al 3 % (100-150 mL IV en 10-20 min) para lograr un incremento rápido inicial de 4-6 mEq/L que abate la hipertensión intracraneal.

**Descarte de distractores:**
- **A):** La restricción hídrica sola es útil en SIADH crónico asintomático, nunca ante convulsiones por edema cerebral.
- **C):** En SIADH la solución salina al 0.9 % (308 mOsm/kg) es más diluida que la orina del paciente (480 mOsm/kg) y puede empeorar la hiponatremia (fenómeno de desalación).
- **D):** Subir 20 mEq/L en 6 horas conlleva altísimo riesgo de desmielinización osmótica catastrófica.

### enarm_voluno_c023_r3 (complicacion · media)

**¿Cuál es el límite máximo de corrección del sodio sérico en 24 horas para prevenir el síndrome de desmielinización osmótica (mielinólisis central pontina)?**

- ✅ **A)** No exceder 8 mEq/L en 24 horas (idealmente meta de 4-6 mEq/L en alto riesgo; tope absoluto 8-10 mEq/L).
- **B)** No exceder 18 mEq/L en 24 horas.
- **C)** No exceder 24 mEq/L en 24 horas.
- **D)** No existe límite en pacientes con SIADH paraneoplásico.

**Explicación:** Para evitar el síndrome de desmielinización osmótica (cuadriparesia espástica, disartria, disfagia, síndrome de enclaustramiento que aparece 2-6 días después), la corrección de hiponatremia crónica o de duración desconocida no debe superar 8 mEq/L en 24 horas (y <=6-8 mEq/L en pacientes con desnutrición, alcoholismo, hepatopatía o hipokalemia).

**Descarte de distractores:**
- **B):** Una corrección de 18 mEq/L en 24 horas produce daño desmielinizante osmótico severo.
- **C):** 24 mEq/L en 24 h es extremadamente peligroso e iatrogénico.
- **D):** El riesgo de desmielinización osmótica aplica a toda hiponatremia crónica independientemente de la etiología.

## 24. enarm_voluno_c024 — Medio Interno · Gasometría Arterial, Fórmula de Winter y Brecha Aniónica

**Troncal:** mi · **Idioma:** es · **GPC:** Manual de Gasometría Clínica / GPC Equilibrio Ácido-Base e Intoxicaciones · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Masculino de 41 años con antecedente de alcoholismo es traído a urgencias tras ingerir una bebida alcohólica adulterada hace 10 horas. Refiere cefalea intensa, dolor abdominal y visión borrosa descrita como 'ver a través de una tormenta de nieve'. TA 112/70 mmHg, FC 104 lpm, FR 28 rpm. Gasometría arterial y electrolitos: pH 7.16, PaCO2 23 mmHg, HCO3 8 mEq/L, Na+ 140 mEq/L, Cl- 102 mEq/L, albúmina 4.0 g/dL, glucosa 96 mg/dL, BUN 14 mg/dL, etanol sérico indetectable, osmolaridad medida 332 mOsm/kg.

### enarm_voluno_c024_r1 (diagnostico · media)

**Calcule la brecha aniónica (Anion Gap) y verifique la compensación respiratoria esperada mediante la fórmula de Winter (PaCO2 = 1.5 x HCO3 + 8 +/- 2). ¿Cuál es el diagnóstico gasométrico?**

- **A)** Acidosis metabólica con brecha aniónica normal (hiperclorémica) no compensada.
- **B)** Alcalosis respiratoria primaria con compensación renal crónica.
- **C)** Acidosis respiratoria aguda sin componente metabólico.
- ✅ **D)** Acidosis metabólica con brecha aniónica elevada (AG = 30 mEq/L) adecuadamente compensada (PaCO2 esperada 18-22 mmHg; medida 23 mmHg).

**Explicación:** pH <7.35 y HCO3 8 mEq/L indican acidosis metabólica. AG = Na - (Cl + HCO3) = 140 - (102 + 8) = 30 mEq/L (normal 8-12). Fórmula de Winter: (1.5 x 8) + 8 = 20 +/- 2 mmHg (18-22 mmHg; medida 23 mmHg, prácticamente compensada o mínima limitación). Además, la osmolaridad calculada es 2(140) + 96/18 + 14/2.8 = 290.3 mOsm/kg, dejando una brecha osmolar enorme de ~42 mOsm/kg (>10).

**Descarte de distractores:**
- **A):** La brecha aniónica es de 30 mEq/L (claramente elevada, no normal) y el cloro es normal.
- **B):** El pH es acidémico (7.16), no alcalémico.
- **C):** La PaCO2 está baja (23 mmHg) como respuesta compensatoria, no elevada.

### enarm_voluno_c024_r2 (diagnostico · media)

**Integrando la acidosis metabólica con brecha aniónica elevada + brecha osmolar >10 mOsm/kg + alteraciones visuales ('tormenta de nieve'), ¿cuál es el tóxico responsable?**

- ✅ **A)** Metanol (metabolizado a ácido fórmico, tóxico para el nervio óptico).
- **B)** Etilenglicol (anticongelante con cristales de oxalato de calcio).
- **C)** Alcohol isopropílico (cetosis sin acidosis metabólica).
- **D)** Paracetamol (hepatotoxicidad por NAPQI).

**Explicación:** La ingesta de alcohol adulterado con acidosis metabólica de brecha aniónica y osmolar elevadas más toxicidad retiniana/del nervio óptico ('tormenta de nieve', hiperemia papilar, ceguera) es clásica de intoxicación por metanol (la alcohol deshidrogenasa lo convierte en formaldehído y ácido fórmico).

**Descarte de distractores:**
- **B):** El etilenglicol también da brecha aniónica y osmolar elevadas pero causa lesión renal aguda con cristales de oxalato de calcio e hipocalcemia, sin toxicidad visual típica.
- **C):** El isopropanol produce brecha osmolar alta y cetonemia/cetonuria, pero NO acidosis metabólica.
- **D):** El paracetamol causa necrosis hepatocelular sin brecha osmolar elevada ni ceguera.

### enarm_voluno_c024_r3 (tratamiento · media)

**¿Cuál es el antídoto específico que bloquea la enzima alcohol deshidrogenasa e impide la formación de ácido fórmico en esta intoxicación?**

- **A)** N-acetilcisteína IV.
- **B)** Flumazenil IV.
- ✅ **C)** Fomepizol IV (o etanol IV/oral como alternativa disponible en México), más ácido folínico y hemodiálisis por acidosis grave/síntomas visuales.
- **D)** Naloxona IV.

**Explicación:** El fomepizol (inhibidor competitivo de alta afinidad de la alcohol deshidrogenasa) o, en su ausencia, el etanol IV/oral bloquean la conversión de metanol a ácido fórmico; el ácido folínico acelera el metabolismo del ácido fórmico y la presencia de alteraciones visuales o pH <7.25 obliga además a hemodiálisis urgente.

**Descarte de distractores:**
- **A):** La N-acetilcisteína es el antídoto específico de la intoxicación por paracetamol.
- **B):** El flumazenil antagoniza benzodiacepinas.
- **D):** La naloxona antagoniza opioides.

## 25. enarm_voluno_c025 — Nefrología · Enfermedad Renal Crónica (KDIGO) y Síndrome Nefrótico vs Nefrítico

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-335-10 Prevención, Diagnóstico y Tratamiento de la Enfermedad Renal Crónica Temprana / KDIGO · **NOM:** NOM-015-SSA2-2010 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Femenina de 58 años con diabetes mellitus tipo 2 de 16 años de evolución y retinopatía diabética proliferativa acude a control. En los últimos 6 meses presenta TFG estimada (CKD-EPI) persistente de 24 mL/min/1.73 m2 y relación albúmina/creatinina urinaria (RAC) de 620 mg/g. Laboratorios: Hb 9.4 g/dL normocítica normocrómica, ferritina 240 ng/mL, saturación de transferrina 28 %, Ca2+ 8.1 mg/dL, fósforo 5.9 mg/dL, PTH intacta 260 pg/mL.

### enarm_voluno_c025_r1 (diagnostico · facil)

**De acuerdo con la clasificación KDIGO (TFG + albuminuria), ¿en qué categoría de ERC se encuentra esta paciente?**

- **A)** ERC G3a A2.
- **B)** ERC G3b A1.
- ✅ **C)** ERC G4 A3 (riesgo muy alto de progresión; requiere referencia obligatoria a nefrología).
- **D)** ERC G5 A2.

**Explicación:** La TFG entre 15 y 29 mL/min/1.73 m2 corresponde al estadio G4, y una albuminuria >300 mg/g corresponde a A3 (severamente aumentada). Todo paciente con TFG <30 mL/min (G4-G5) o albuminuria >=300 mg/g debe ser referido a nefrología.

**Descarte de distractores:**
- **A):** G3a es TFG 45-59 y A2 es albuminuria 30-300 mg/g.
- **B):** G3b es TFG 30-44 y A1 es albuminuria <30 mg/g.
- **D):** G5 requiere TFG <15 mL/min/1.73 m2.

### enarm_voluno_c025_r2 (tratamiento · media)

**Con hemoglobina de 9.4 g/dL, depósitos de hierro adecuados (ferritina >100-200 ng/mL y TSAT >20 %) e índice normocítico normocrómico en ERC G4, ¿cuál es la conducta correcta respecto a la anemia?**

- ✅ **A)** Iniciar agente estimulante de la eritropoyesis (eritropoyetina) buscando meta de Hb entre 10 y 11.5 g/dL (nunca >13 g/dL).
- **B)** Transfundir inmediatamente 2 concentrados eritrocitarios para llevar Hb a 14 g/dL.
- **C)** Administrar eritropoyetina con meta de Hb de 14.5 g/dL para mejorar calidad de vida.
- **D)** Indicar vitamina B12 intramuscular como causa principal de anemia en ERC.

**Explicación:** Descartada ferropenia (ferritina y TSAT adecuadas) y otras causas, la anemia por déficit de eritropoyetina en ERC con Hb <10 g/dL se trata con AEE buscando una meta conservadora de 10-11.5 g/dL; normalizar la Hb >13 g/dL incrementa eventos trombóticos, EVC y mortalidad.

**Descarte de distractores:**
- **B):** Se evita transfundir en ERC estable para no sensibilizar al paciente (anticuerpos anti-HLA) ante un eventual trasplante renal.
- **C):** Llevar Hb >13 g/dL con eritropoyetina se asocia a mayor mortalidad cardiovascular y trombosis.
- **D):** La causa principal de anemia en ERC es la deficiencia de síntesis renal de eritropoyetina, no deficiencia de B12.

### enarm_voluno_c025_r3 (fisiopatologia · media)

**¿Qué complicación óseo-mineral reflejan el fósforo elevado (5.9 mg/dL), el calcio bajo (8.1 mg/dL) y la PTH elevada (260 pg/mL)?**

- **A)** Hiperparatiroidismo primario por adenoma paratiroideo.
- ✅ **B)** Hiperparatiroidismo secundario por retención de fósforo y déficit de activación renal de vitamina D (calcitriol).
- **C)** Intoxicación aguda por vitamina D.
- **D)** Hipoparatiroidismo postquirúrgico.

**Explicación:** En la ERC avanzada disminuyen la excreción renal de fósforo y la 1-alfa-hidroxilación renal de vitamina D (menor calcitriol -> menor absorción intestinal de calcio), generando hiperfosfatemia e hipocalcemia que estimulan crónicamente la secreción de PTH (hiperparatiroidismo secundario / osteodistrofia renal).

**Descarte de distractores:**
- **A):** El hiperparatiroidismo primario cursa con hipercalcemia e hipofosfatemia.
- **C):** La intoxicación por vitamina D produce hipercalcemia con PTH suprimida.
- **D):** El hipoparatiroidismo cursa con hipocalcemia, hiperfosfatemia y PTH baja/indetectable.

### enarm_voluno_c025_r4 (diagnostico · media)

**En un adulto no diabético que acude con edema generalizado (anasarca), proteinuria en 24 horas de 5.2 g, hipoalbuminemia de 2.1 g/dL, hipercolesterolemia y lipiduria (cuerpos ovales grasos), sin hematuria ni hipertensión grave, ¿cuál es el síndrome renal y su causa primaria más frecuente en adultos?**

- **A)** Síndrome nefrítico — glomerulonefritis postestreptocócica.
- ✅ **B)** Síndrome nefrótico — nefropatía membranosa / glomeruloesclerosis focal y segmentaria (en niños: enfermedad de cambios mínimos).
- **C)** Síndrome urémico hemolítico — Escherichia coli O157:H7.
- **D)** Pielonefritis xantogranulomatosa — Proteus mirabilis.

**Explicación:** Proteinuria >3.5 g/24 h (>40 mg/m2/h en niños), hipoalbuminemia <3.0 g/dL, edema, hiperlipidemia y lipiduria definen síndrome nefrótico (cuyas causas primarias más frecuentes en adultos son nefropatía membranosa y GEFS; en población general la causa secundaria #1 es nefropatía diabética, y en niños es cambios mínimos).

**Descarte de distractores:**
- **A):** El síndrome nefrítico se caracteriza por hematuria con eritrocitos dismórficos/cilindros hemáticos, hipertensión arterial, oliguria y proteinuria subnefrótica (<3.5 g/día).
- **C):** El SUH produce anemia hemolítica microangiopática, trombocitopenia y LRA.
- **D):** La pielonefritis xantogranulomatosa es una infección destructiva crónica asociada a litiasis coraliforme.

## 26. enarm_voluno_c026 — Hepatología · Cirrosis Hepática, Ascitis y Peritonitis Bacteriana Espontánea (PBE)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-038-08 Diagnóstico y Tratamiento de la Insuficiencia Hepática Crónica / AASLD · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Masculino de 56 años con cirrosis hepática alcohólica Child-Pugh C y ascitis refractaria ingresa por dolor abdominal difuso leve, fiebre de 38.4 °C y deterioro leve del estado de alerta de 24 horas. TA 102/64 mmHg, FC 102 lpm. Exploración: abdomen globoso con matidez cambiante y ligera sensibilidad difusa sin rigidez en madera. Laboratorios: albúmina sérica 2.6 g/dL, bilirrubina total 4.8 mg/dL, creatinina 1.4 mg/dL. Paracentesis diagnóstica: albúmina en líquido ascítico 0.9 g/dL, leucocitos 820/mm3 con 65 % de polimorfonucleares (PMN = 533/mm3).

### enarm_voluno_c026_r1 (diagnostico · facil)

**Con un gradiente albúmina suero-ascitis (GASA) de 1.7 g/dL y 533 PMN/mm3 en líquido ascítico, ¿cuál es la interpretación exacta?**

- **A)** Ascitis por carcinomatosis peritoneal sin infección.
- **B)** Tuberculosis peritoneal con ascitis exudativa.
- **C)** Pancreatitis aguda hemorrágica sin hipertensión portal.
- ✅ **D)** Ascitis secundaria a hipertensión portal (GASA >=1.1 g/dL) complicada con Peritonitis Bacteriana Espontánea (PMN >=250/mm3).

**Explicación:** Un GASA >=1.1 g/dL (2.6 - 0.9 = 1.7 g/dL) confirma con ~97 % de precisión ascitis por hipertensión portal. Un conteo absoluto de polimorfonucleares (PMN) >=250 células/mm3 establece diagnóstico de Peritonitis Bacteriana Espontánea (PBE) y obliga a iniciar antibióticos empíricos de inmediato sin esperar el cultivo.

**Descarte de distractores:**
- **A):** La carcinomatosis peritoneal produce un GASA <1.1 g/dL (no portal).
- **B):** La tuberculosis peritoneal cursa con GASA <1.1 g/dL y predominio linfocitario con ADA elevada.
- **C):** La ascitis pancreática tiene GASA <1.1 g/dL y amilasa muy elevada en el líquido.

### enarm_voluno_c026_r2 (tratamiento · media)

**¿Cuál es el esquema empírico intravenoso de primera elección y la medida coadyuvante que reduce el riesgo de síndrome hepatorrenal y mortalidad en la PBE?**

- ✅ **A)** Cefotaxima 2 g IV cada 8 horas (o ceftriaxona 2 g IV cada 24 h) por 5 días + albúmina humana IV (1.5 g/kg el día 1 y 1 g/kg el día 3).
- **B)** Vancomicina + gentamicina IV por 14 días sin albúmina.
- **C)** Metronidazol oral en monoterapia y furosemida 80 mg IV.
- **D)** Laparotomía exploradora inmediata para lavado peritoneal.

**Explicación:** Los agentes más frecuentes de PBE son bacilos Gram negativos entéricos (E. coli, Klebsiella pneumoniae); las cefalosporinas de tercera generación (cefotaxima/ceftriaxona) por 5 días son primera elección. Añadir albúmina IV (1.5 g/kg día 1 y 1 g/kg día 3) en pacientes con bilirrubina >4 mg/dL o creatinina >1.0 mg/dL reduce significativamente el síndrome hepatorrenal y la mortalidad.

**Descarte de distractores:**
- **B):** Los aminoglucósidos (gentamicina) están contraindicados en cirrosis por altísimo riesgo de nefrotoxicidad y síndrome hepatorrenal.
- **C):** Metronidazol no cubre E. coli ni Klebsiella (los anaerobios son raros en PBE) y la furosemida empeora la perfusión renal.
- **D):** La cirugía solo se indica en peritonitis bacteriana secundaria (perforación visceral), no en PBE.

### enarm_voluno_c026_r3 (prevencion · media)

**Tras resolver este episodio de PBE, ¿qué medida de profilaxis secundaria está indicada al egreso?**

- **A)** No requiere profilaxis porque la recurrencia es excepcional.
- **B)** Vacuna neumocócica única sin antibióticos.
- ✅ **C)** Profilaxis antibiótica oral indefinida (p. ej. norfloxacino 400 mg/día o ciprofloxacino/TMP-SMX) hasta trasplante hepático o resolución de la ascitis.
- **D)** Cefotaxima intramuscular mensual.

**Explicación:** La recurrencia de PBE al año supera el 60-70 % sin profilaxis; todo paciente que sobrevive a un episodio de PBE requiere profilaxis secundaria oral crónica (norfloxacino o alternativa disponible como ciprofloxacino o trimetoprim-sulfametoxazol) y valoración para trasplante hepático.

**Descarte de distractores:**
- **A):** Sin profilaxis secundaria la recurrencia es sumamente alta (>60 % al año).
- **B):** La vacunación no previene translocación bacteriana intestinal por Gram negativos.
- **D):** No existe esquema de cefotaxima mensual para profilaxis de PBE.

## 27. enarm_voluno_c027 — Gastroenterología · Hemorragia de Tubo Digestivo Alto (Variceal vs Úlcera Péptica)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-133-08 / Diagnóstico y Tratamiento de la Hemorragia de Tubo Digestivo Alto Variceal y No Variceal · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

> Masculino de 54 años con cirrosis hepática por virus C ingresa a urgencias tras presentar dos episodios de hematemesis franca abundante y melena. TA 86/54 mmHg, FC 118 lpm, palidez generalizada, despierto y orientado. Laboratorios: Hb 7.6 g/dL, plaquetas 74,000/mm3, INR 1.7.

### enarm_voluno_c027_r1 (tratamiento · media)

**Además de asegurar dos accesos venosos gruesos, reanimación cautelosa y estrategia transfusional restrictiva (umbral Hb <7 g/dL, meta 7-9 g/dL), ¿qué combinación farmacológica IV debe iniciarse DE INMEDIATO antes de la endoscopía ante sospecha de sangrado variceal?**

- **A)** Propranolol oral 40 mg + vitamina K intramuscular exclusivamente.
- ✅ **B)** Fármaco vasoactivo esplácnico IV (terlipresina u octreótide) + profilaxis antibiótica IV (ceftriaxona 1 g cada 24 h por 5-7 días).
- **C)** Ácido tranexámico en bolo + nitroprusiato IV.
- **D)** Omeprazol oral únicamente y diferir endoscopía 72 horas.

**Explicación:** En sospecha de HTDA variceal se inicia de inmediato (incluso antes de la endoscopía): 1) vasoactivo esplácnico IV (terlipresina u octreótide) para reducir la presión portal, y 2) antibiótico profiláctico (ceftriaxona IV en cirrosis avanzada) que reduce infecciones (PBE), resangrado y mortalidad. La endoscopía con ligadura elástica debe realizarse en las primeras 12 horas.

**Descarte de distractores:**
- **A):** Los betabloqueadores no selectivos (propranolol/carvedilol) se usan para profilaxis primaria/secundaria en paciente estable, NUNCA en sangrado agudo con hipotensión.
- **C):** El ácido tranexámico no mejora mortalidad en sangrado GI y aumenta trombosis; el nitroprusiato agrava el choque.
- **D):** La endoscopía en sangrado variceal debe hacerse <12 horas, no diferirse 72 horas.

### enarm_voluno_c027_r2 (tratamiento · media)

**¿Por qué se evita transfundir concentrados eritrocitarios en exceso (manteniendo estrategia restrictiva con umbral <7 g/dL y meta 7-9 g/dL) en un paciente cirrótico con sangrado variceal estabilizado?**

- **A)** Porque los concentrados eritrocitarios inactivan el octreótide.
- **B)** Porque el cirrótico nunca tolera hemoglobina mayor a 8 g/dL.
- ✅ **C)** Porque la sobretransfusión eleva la presión venosa portal de rebote y aumenta el riesgo de resangrado y mortalidad.
- **D)** Porque causa inmediatamente síndrome de abstinencia alcohólica.

**Explicación:** La sobreexpansión de volumen y la transfusión liberal (Hb >9-10 g/dL) incrementan la presión portal por aumento del retorno venoso esplácnico, favoreciendo la ruptura del coágulo recién formado y el resangrado variceal.

**Descarte de distractores:**
- **A):** No existe interacción farmacológica entre sangre y octreótide.
- **B):** El límite restrictivo responde a hemodinamia portal durante la hemorragia activa, no a intolerancia crónica.
- **D):** La transfusión no tiene relación con abstinencia alcohólica.

### enarm_voluno_c027_r3 (tratamiento · media)

**En otro paciente (no cirrótico, consumidor crónico de naproxeno) la endoscopía por HTDA revela una úlcera duodenal con un vaso visible no sangrante (Forrest IIa). ¿Cuál es el manejo correcto?**

- **A)** Alta inmediata con sucralfato oral sin terapia endoscópica.
- **B)** Cirugía de gastrectomía subtotal de primera intención.
- **C)** Suspender IBP y administrar antiácidos locales.
- ✅ **D)** Terapia endoscópica hemostática combinada (adrenalina + clip térmico o mecánico) más IBP IV en dosis alta durante 72 horas y erradicación de H. pylori si positivo.

**Explicación:** Las úlceras de alto riesgo de resangrado (Forrest Ia sangrado en chorro, Ib en capa, y IIa vaso visible no sangrante) requieren terapia endoscópica dual más IBP IV por 72 horas (bolo 80 mg + infusión o dosis intermitentes altas), seguido de IBP oral y suspensión de AINE/erradicación de H. pylori.

**Descarte de distractores:**
- **A):** El alta temprana sin hemostasia endoscópica corresponde a Forrest IIc (base hematínica plana) o III (base limpia de fibrina).
- **B):** La cirugía o embolización angiográfica se reservan para fracaso de la hemostasia endoscópica.
- **C):** El IBP en dosis altas es esencial para elevar el pH gástrico >6 y estabilizar el coágulo plaquetario.

## 28. enarm_voluno_c028 — Hepatología · Encefalopatía Hepática y Síndrome Hepatorrenal

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-685-13 Diagnóstico y Tratamiento de la Encefalopatía Hepática en el Adulto · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Femenina de 61 años con cirrosis por esteatohepatitis metabólica (MASH) ingresa por inversión del ciclo sueño-vigilia, desorientación en tiempo y espacio, somnolencia y temblor aleteante al extender las muñecas (asterixis) tras 4 días de estreñimiento severo y aumento de dosis de furosemida. TA 108/66 mmHg, FC 88 lpm, afebril. Laboratorios: K+ 3.0 mEq/L, Na+ 131 mEq/L, creatinina 1.1 mg/dL, bilirrubina total 3.2 mg/dL.

### enarm_voluno_c028_r1 (diagnostico · facil)

**Según los criterios de West Haven, ¿en qué grado de encefalopatía hepática se encuentra la paciente y cuáles son sus factores precipitantes más evidentes?**

- **A)** Grado 4 (coma profundo) — precipitada por ingesta proteica normal.
- ✅ **B)** Grado 2 (letargo, desorientación temporal/espacial y asterixis franca) — precipitada por estreñimiento e hipokalemia/alcalosis por diuréticos.
- **C)** Encefalopatía mínima — no presenta alteraciones clínicas.
- **D)** Grado 1 — precipitada únicamente por hipercalcemia.

**Explicación:** La desorientación, letargo/somnolencia y asterixis franca corresponden a West Haven Grado 2. Los precipitantes clásicos son infecciones (PBE/IVU), sangrado GI, estreñimiento, deshidratación/hipokalemia por diuréticos y sedantes (la hipokalemia favorece alcalosis metabólica y mayor paso de NH3 no ionizado al cerebro).

**Descarte de distractores:**
- **A):** El Grado 4 es coma sin respuesta al dolor; además ya no se recomienda restricción proteica severa por riesgo de sarcopenia.
- **C):** La encefalopatía mínima solo se detecta con pruebas psicométricas y carece de asterixis o desorientación.
- **D):** El Grado 1 cursa solo con euforia/ansiedad o leve déficit de atención sin desorientación franca ni asterixis marcada.

### enarm_voluno_c028_r2 (tratamiento · facil)

**Además de corregir la hipokalemia y suspender temporalmente la furosemida, ¿cuál es el tratamiento farmacológico de primera línea y su meta clínica?**

- **A)** Restricción proteica estricta (<0.4 g/kg/día) + lorazepam para agitación.
- ✅ **B)** Lactulosa (vía oral o enema) titulada para lograr 2 a 3 evacuaciones blandas al día, agregando rifaximina para prevenir recurrencias.
- **C)** Metronidazol IV indefinido y neomicina oral por 6 meses.
- **D)** Medir amonio arterial cada 4 horas y no tratar hasta que supere 300 mcg/dL.

**Explicación:** La lactulosa (disacárido no absorbible) acidifica la luz colónica atrapando NH3 en forma de NH4+ no absorbible y ejerce efecto catártico; se titula a 2-3 evacuaciones blandas/día. La rifaximina (550 mg c/12 h) se añade para prevenir recurrencias. El aporte proteico debe mantenerse normal (1.2-1.5 g/kg/día).

**Descarte de distractores:**
- **A):** La restricción proteica severa agrava la desnutrición/sarcopenia (y el músculo metaboliza amonio) y las benzodiacepinas empeoran gravemente la encefalopatía.
- **C):** Neomicina y metronidazol crónicos causan ototoxicidad/nefrotoxicidad y neuropatía periférica respectivamente.
- **D):** El diagnóstico de encefalopatía hepática es clínico; el amonio no dicta el inicio ni la titulación del tratamiento.

### enarm_voluno_c028_r3 (complicacion · dificil)

**Si la paciente evolucionara posteriormente a Síndrome Hepatorrenal-LRA (creatinina en ascenso progresivo que NO mejora tras suspender diuréticos y administrar albúmina IV 1 g/kg/día por 48 horas, sin choque ni daño estructural renal), ¿cuál es el tratamiento farmacológico puente de elección mientras se evalúa trasplante hepático?**

- **A)** Furosemida en infusión continua a dosis máxima.
- **B)** Naproxeno IV para reducir inflamación renal.
- **C)** Dopamina a dosis bajas en monoterapia.
- ✅ **D)** Vasoconstrictor esplácnico (terlipresina IV, o noradrenalina en UCI) combinado con albúmina humana IV.

**Explicación:** El síndrome hepatorrenal (SHR-LRA) se debe a vasodilatación esplácnica extrema con vasoconstricción renal secundaria; la terapia de elección es vasoconstrictor (terlipresina IV + albúmina IV; alternativa noradrenalina en UCI o midodrina + octreótide) mientras el tratamiento curativo definitivo es el trasplante hepático.

**Descarte de distractores:**
- **A):** Los diuréticos empeoran la hipoperfusión renal en el SHR.
- **B):** Los AINE inhiben prostaglandinas vasodilatadoras renales y precipitan o empeoran el SHR.
- **C):** La dopamina no revierte la vasodilatación esplácnica ni mejora el SHR.

## 29. enarm_voluno_c029 — Gastroenterología · ERGE, Esófago de Barrett y Helicobacter pylori

**Troncal:** mi · **Idioma:** es · **GPC:** GPC SS-012-08 ERGE / Consenso Mexicano de Helicobacter pylori y Dispepsia · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** —

> Masculino de 57 años con obesidad y tabaquismo crónico refiere pirosis y regurgitación ácida desde hace 8 años automedicadas con bicarbonato. En los últimos 3 meses agrega disfagia progresiva a sólidos, pérdida no intencional de 7 kg y anemia microcítica (Hb 10.6 g/dL).

### enarm_voluno_c029_r1 (estudio_inicial · facil)

**Ante los hallazgos de disfagia, pérdida de peso, anemia y edad >50 años en un paciente con ERGE crónica, ¿cuál es el paso inmediato obligatorio?**

- **A)** Prueba terapéutica empírica con omeprazol por 12 semanas antes de cualquier estudio.
- **B)** pH-metría esofágica ambulatoria de 24 horas como primer paso.
- ✅ **C)** Endoscopía digestiva alta (panendoscopía) con toma de biopsias de forma prioritaria.
- **D)** Serología IgG sérica para Helicobacter pylori.

**Explicación:** La presencia de signos de alarma (disfagia, odinofagia, pérdida de peso, sangrado/anemia, vómito persistente o inicio >50-55 años) contraindica la prueba terapéutica empírica sola y obliga a realizar endoscopía digestiva alta con biopsias para descartar esófago de Barrett, estenosis péptica o adenocarcinoma esofágico/gástrico.

**Descarte de distractores:**
- **A):** La prueba empírica con IBP se reserva únicamente para síntomas típicos de ERGE SIN datos de alarma.
- **B):** La pH-metría confirma reflujo en pacientes con endoscopía normal refractarios a IBP, no evalúa neoplasias ni estenosis.
- **D):** La serología para H. pylori no descarta patología estructural ni adenocarcinoma esofágico.

### enarm_voluno_c029_r2 (diagnostico · media)

**La biopsia del esófago distal reporta sustitución del epitelio escamoso estratificado normal por epitelio columnar con metaplasia intestinal y células caliciformes, sin displasia. ¿Qué diagnóstico establece y hacia qué neoplasia predispone?**

- ✅ **A)** Esófago de Barrett — predispone a adenocarcinoma de esófago distal.
- **B)** Esofagitis eosinofílica — predispone a linfoma MALT.
- **C)** Acalasia esofágica — predispone únicamente a tumor del estroma gastrointestinal (GIST).
- **D)** Síndrome de Plummer-Vinson — predispone a adenocarcinoma gástrico.

**Explicación:** El esófago de Barrett se define histológicamente por metaplasia intestinal (epitelio columnar con células caliciformes) en el esófago distal secundario a ERGE crónica, y es el principal factor de riesgo para adenocarcinoma de esófago (a diferencia del alcohol/tabaco solos que predisponen a carcinoma epidermoide de tercio medio).

**Descarte de distractores:**
- **B):** La esofagitis eosinofílica muestra >=15 eosinófilos/campo de alto poder, no metaplasia intestinal con células caliciformes.
- **C):** La acalasia predispone a carcinoma epidermoide esofágico, no a GIST.
- **D):** El síndrome de Plummer-Vinson (anemia ferropénica + membranas esofágicas + glositis) predispone a carcinoma epidermoide de hipofaringe/esófago proximal.

### enarm_voluno_c029_r3 (tratamiento · media)

**En un paciente de 36 años con dispepsia sin signos de alarma y prueba de aliento con urea C-13 positiva para Helicobacter pylori en México (área con alta resistencia a claritromicina >15 %), ¿cuál es el esquema de erradicación de primera línea preferido actualmente y cómo se confirma erradicación?**

- **A)** Amoxicilina en monoterapia por 7 días — confirmar con serología IgG a las 2 semanas.
- **B)** Omeprazol solo durante 14 días — no requiere confirmación.
- **C)** Claritromicina + ciprofloxacino por 5 días — confirmar con endoscopía obligatoria.
- ✅ **D)** Terapia cuádruple con bismuto (IBP + subsalicilato de bismuto + tetraciclina + metronidazol) durante 14 días — confirmar erradicación con prueba de aliento o antígeno fecal >=4 semanas tras terminar antibióticos y >=2 semanas sin IBP.

**Explicación:** En regiones con resistencia a claritromicina >15 % (como México), el Consenso de Maastricht VI y el Consenso Mexicano recomiendan terapia cuádruple con bismuto por 14 días (o terapia cuádruple concomitante sin bismuto si no hay bismuto). La erradicación se confirma >=4 semanas post-antibióticos y >=2 semanas sin IBP mediante prueba de aliento con urea o antígeno en heces.

**Descarte de distractores:**
- **A):** La serología IgG permanece positiva meses o años tras la erradicación y nunca sirve para confirmar curación.
- **B):** El IBP solo no erradica H. pylori.
- **C):** Los esquemas de 5 días son subóptimos y la endoscopía no es necesaria solo para confirmar erradicación en dispepsia no complicada.

## 30. enarm_voluno_c030 — Hepatología · Hepatitis Viral B (Serología y Transmisión Vertical) y Hepatitis C

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-419-11 Hepatitis Viral B y C / Guía OMS Eliminación de Hepatitis Virales · **NOM:** NOM-036-SSA2-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Se evalúan resultados serológicos del virus de la hepatitis B (VHB) de un trabajador de la salud que sufrió exposición percutánea hace 4 meses y acude con ictericia, fatiga y elevación de ALT 1,180 U/L y AST 940 U/L. Su panel serológico reporta: HBsAg POSITIVO, Anti-HBs NEGATIVO, Anti-HBc IgM POSITIVO, HBeAg POSITIVO.

### enarm_voluno_c030_r1 (diagnostico · facil)

**¿Cómo se interpreta exactamente este perfil serológico del virus de la hepatitis B?**

- **A)** Inmunidad adquirida exclusivamente por vacunación previa.
- **B)** Infección crónica inactiva de más de 5 años sin replicación viral.
- ✅ **C)** Infección aguda por VHB con alta replicación viral e infectividad.
- **D)** Infección pasada y resuelta con inmunidad natural permanente.

**Explicación:** HBsAg positivo confirma infección activa; Anti-HBc IgM positivo distingue infección aguda reciente (<6 meses); HBeAg positivo indica alta replicación viral y elevada transmisibilidad.

**Descarte de distractores:**
- **A):** La inmunidad por vacuna muestra ÚNICAMENTE Anti-HBs positivo (con HBsAg negativo y Anti-HBc negativo).
- **B):** En la infección crónica (>6 meses) el Anti-HBc es IgG (no IgM) y en el portador inactivo el HBeAg es negativo.
- **D):** La infección resuelta presenta HBsAg negativo, Anti-HBs positivo y Anti-HBc IgG positivo.

### enarm_voluno_c030_r2 (diagnostico · media)

**Durante el 'periodo de ventana' de una hepatitis B aguda (cuando el HBsAg ya se negativizó pero el Anti-HBs todavía no aparece), ¿cuál es el ÚNICO marcador serológico que permite hacer el diagnóstico?**

- **A)** Anti-HBs.
- **B)** HBeAg.
- **C)** Anticuerpo anti-VHC.
- ✅ **D)** Anti-HBc IgM (anticuerpo contra el antígeno core tipo IgM).

**Explicación:** Durante el periodo de ventana inmunológica tanto HBsAg como Anti-HBs son negativos; el marcador diagnóstico clave que permanece positivo es Anti-HBc IgM.

**Descarte de distractores:**
- **A):** El Anti-HBs aún no alcanza títulos detectables en el periodo de ventana.
- **B):** El HBeAg suele desaparecer antes o junto con el HBsAg.
- **C):** El anti-VHC corresponde al virus de la hepatitis C, no al VHB.

### enarm_voluno_c030_r3 (prevencion · media)

**Si una mujer embarazada resulta HBsAg positiva al momento del parto, ¿cuál es la medida obligatoria para prevenir la transmisión vertical al recién nacido (eficacia >90 %)?**

- ✅ **A)** Administrar inmunoglobulina específica contra hepatitis B (HBIG) MÁS la primera dosis de vacuna anti-VHB en sitios anatómicos distintos dentro de las primeras 12 horas de vida (y completar esquema vacunal).
- **B)** Realizar cesárea electiva obligatoria y prohibir la lactancia materna de forma absoluta.
- **C)** Esperar a los 2 meses de edad para iniciar únicamente la vacuna pentavalente.
- **D)** Administrar interferón pegilado al recién nacido al nacer.

**Explicación:** La inmunoprofilaxis pasiva-activa inmediata (HBIG + primera dosis de vacuna contra VHB en muslos diferentes dentro de las primeras 12 horas de vida) previene >90-95 % de la transmisión perinatal. Una vez administrada, la lactancia materna NO está contraindicada (salvo grietas sangrantes no resueltas o coinfección VIH).

**Descarte de distractores:**
- **B):** La infección por VHB por sí sola no obliga a cesárea ni contraindica lactancia si el RN recibe HBIG + vacuna.
- **C):** Retrasar la vacuna a los 2 meses permite la cronificación en hasta 90 % de los neonatos infectados.
- **D):** El interferón no se usa como profilaxis neonatal.

### enarm_voluno_c030_r4 (tratamiento · media)

**En un paciente de 48 años con infección crónica confirmada por virus de la hepatitis C (Anti-VHC positivo y carga viral ARN-VHC detectable), ¿cuál es el tratamiento curativo actual de primera elección?**

- **A)** Interferón alfa pegilado + ribavirina por 48 semanas en todos los casos.
- **B)** Tenofovir en monoterapia de por vida.
- ✅ **C)** Antivirales de acción directa pangenotípicos vía oral (ej. sofosbuvir/velpatasvir o glecaprevir/pibrentasvir) durante 8-12 semanas, con tasas de curación (RVS) >95 %.
- **D)** Solo vigilancia sin tratamiento a menos que desarrolle cirrosis descompensada.

**Explicación:** Los antivirales de acción directa (AAD) pangenotípicos orales (sofosbuvir/velpatasvir 12 semanas o glecaprevir/pibrentasvir 8 semanas) están indicados en prácticamente todo paciente con ARN-VHC positivo (programa nacional de eliminación en México), logrando respuesta viral sostenida (curación) >95 % con excelente tolerancia.

**Descarte de distractores:**
- **A):** El esquema interferón + ribavirina quedó obsoleto por alta toxicidad y baja tasa de respuesta.
- **B):** Tenofovir y entecavir son tratamientos de primera línea para hepatitis B crónica (suprimen replicación), no para VHC.
- **D):** Debe tratarse tempranamente antes de progresar a fibrosis avanzada, cirrosis o hepatocarcinoma.

## 31. enarm_voluno_c031 — Infectología · VIH e Infecciones Oportunistas (PCP, Toxoplasmosis y Criptococosis)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-245-12 / Guía de Manejo Antirretroviral de las Personas con VIH (CENSIDA) · **NOM:** NOM-010-SSA2-2010 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 34 años con diagnóstico reciente de infección por VIH sin tratamiento antirretroviral y conteo de linfocitos T CD4+ de 82 células/mm3 acude por disnea de esfuerzo progresiva de 3 semanas, tos seca no productiva y febrícula. TA 114/72 mmHg, FC 108 lpm, FR 26 rpm, SpO2 87 % al aire ambiente que desciende a 81 % al caminar. Auscultación pulmonar casi limpia. Laboratorios: DHL sérica 610 U/L. Gasometría arterial: PaO2 58 mmHg, gradiente alveolo-arterial (A-a) de 44 mmHg. Radiografía de tórax: infiltrado intersticial bilateral difuso en alas de mariposa.

### enarm_voluno_c031_r1 (diagnostico · facil)

**¿Cuál es el agente etiológico más probable de esta neumonía oportunista?**

- ✅ **A)** Pneumocystis jirovecii.
- **B)** Legionella pneumophila.
- **C)** Mycoplasma pneumoniae.
- **D)** Histoplasma capsulatum.

**Explicación:** En pacientes con VIH y CD4+ <200 células/mm3, el cuadro subagudo de tos seca, hipoxemia desproporcionada al ejercicio, DHL elevada e infiltrado intersticial bilateral en vidrio despulido/alas de mariposa es clásico de neumonía por Pneumocystis jirovecii (PCP).

**Descarte de distractores:**
- **B):** Legionella suele causar neumonía aguda lobar con hiponatremia, diarrea y fiebre alta sin predilección clásica por CD4 <200.
- **C):** Mycoplasma causa neumonía atípica leve ambulatoria en adultos jóvenes inmunocompetentes.
- **D):** La histoplasmosis diseminada en VIH (CD4 <150) cursa con pancitopenia, hepatoesplenomegalia, lesiones cutáneas y antecedente de exposición a guano de murciélago/aves.

### enarm_voluno_c031_r2 (tratamiento · media)

**Considerando la PaO2 de 58 mmHg (<70 mmHg) y el gradiente A-a de 44 mmHg (>=35 mmHg), ¿cuál es el tratamiento de primera elección?**

- **A)** Ceftriaxona + azitromicina IV por 7 días.
- **B)** Anfotericina B desoxicolato en monoterapia por 14 días.
- **C)** Fluconazol oral 400 mg diarios sin esteroides.
- ✅ **D)** Trimetoprim-sulfametoxazol (TMP-SMX, 15-20 mg/kg/día de TMP) por 21 días MÁS prednisona adyuvante (iniciada idealmente 15-30 min antes o junto al antibiótico).

**Explicación:** TMP-SMX durante 21 días es el tratamiento de elección para PCP. Cuando existe hipoxemia moderada a grave (PaO2 <70 mmHg o gradiente A-a >=35 mmHg), añadir corticosteroide sistémico (prednisona 40 mg c/12 h por 5 días con descenso escalonado) disminuye la respuesta inflamatoria por lisis fúngica, reduciendo falla respiratoria y mortalidad.

**Descarte de distractores:**
- **A):** Los betalactámicos y macrólidos no tienen actividad contra Pneumocystis jirovecii.
- **B):** Aunque P. jirovecii es un hongo atípico, carece de ergosterol en su membrana y NO responde a anfotericina B ni a azoles.
- **C):** Fluconazol es inactivo contra P. jirovecii y omitir esteroides con PaO2 <70 mmHg empeora la supervivencia.

### enarm_voluno_c031_r3 (diagnostico · media)

**En un paciente con VIH y CD4+ de 45 células/mm3 que ingresa con hemiparesia derecha, cefalea y crisis convulsiva focal, cuya RM cerebral con contraste muestra múltiples lesiones en ganglios basales con realce en anillo y edema perilesional, ¿cuál es el diagnóstico más probable y su manejo inicial?**

- **A)** Neurocisticercosis activa — albendazol en monoterapia.
- **B)** Linfoma primario del SNC — biopsia estereotáxica antes de cualquier prueba terapéutica.
- **C)** Meningitis por Cryptococcus neoformans — punción lumbar inmediata sin neuroimagen previa.
- ✅ **D)** Toxoplasmosis cerebral (Toxoplasma gondii) — prueba terapéutica empírica con pirimetamina + sulfadiazina (o TMP-SMX a dosis altas si no hay disponibilidad) y control radiológico a los 14 días.

**Explicación:** En VIH con CD4 <100 células/mm3, múltiples lesiones cerebrales con realce en anillo en ganglios basales o unión cortico-subcortical orientan a toxoplasmosis cerebral (especialmente con IgG anti-Toxoplasma positiva). Se indica tratamiento empírico (pirimetamina + sulfadiazina + ácido folínico, o TMP-SMX) y solo si no hay respuesta clínica/radiológica en 10-14 días se realiza biopsia para descartar linfoma primario del SNC (asociado a VEB).

**Descarte de distractores:**
- **A):** La neurocisticercosis presenta quistes con escólex o calcificaciones sin relación típica con CD4 <100.
- **B):** La biopsia estereotáxica se reserva para fracaso terapéutico a las 2 semanas de manejo anti-Toxoplasma o lesión única con IgG negativa.
- **C):** La criptococosis meníngea causa hipertensión intracraneal con cefalea sin lesiones en anillo típicas, y ante focalización siempre precede neuroimagen a la punción lumbar.

### enarm_voluno_c031_r4 (prevencion · media)

**De acuerdo con la guía CENSIDA en México, ¿cuándo está indicada la terapia antirretroviral (TAR) en personas con VIH y cuál es el régimen de primera línea preferido en adultos?**

- ✅ **A)** Iniciar TAR en TODAS las personas con diagnóstico de VIH sin importar la cifra de CD4; esquema preferido de tableta única basada en inhibidor de integrasa (bictegravir/emtricitabina/tenofovir alafenamida [BIC/FTC/TAF] o TDF/FTC + dolutegravir).
- **B)** Esperar a que los CD4 desciendan por debajo de 350 células/mm3 para iniciar zidovudina + lopinavir.
- **C)** Iniciar TAR solo si la carga viral supera 100,000 copias/mL con efavirenz obligatorio.
- **D)** Iniciar inmediatamente en las primeras 24 horas incluso en meningitis tuberculosa o criptocócica activa.

**Explicación:** La TAR está indicada en el 100 % de los pacientes con VIH independientemente del conteo de CD4, prefiriendo regímenes basados en inhibidores de integrasa de 2a generación (BIC/FTC/TAF o DTG + TDF/FTC). La gran excepción para diferir ligeramente el inicio (4-6 semanas en criptococosis y 2-8 semanas en TB meníngea) es evitar el síndrome inflamatorio de reconstitución inmune (SIRI) fatal en SNC.

**Descarte de distractores:**
- **B):** El umbral antiguo de CD4 <350 quedó obsoleto y zidovudina/lopinavir ya no son primera línea.
- **C):** No se espera carga viral >100,000 copias/mL ni efavirenz es ya la opción preferida frente a inhibidores de integrasa.
- **D):** En meningitis criptocócica o tuberculosa iniciar TAR en las primeras 24 h aumenta la mortalidad por SIRI intracraneal.

## 32. enarm_voluno_c032 — Infectología MX · Dengue con Signos de Alarma y Dengue Grave (OMS / CENETEC)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC SS-151-08 / Guía OPS-OMS Manejo Clínico del Dengue · **NOM:** NOM-032-SSA2-2014 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 24 años residente de Veracruz acude al día 5 de un cuadro febril caracterizado por fiebre de 39.5 °C, cefalea retroocular, mialgias, artralgias y exantema maculopapular. Hoy la fiebre cedió bruscamente (defervescencia), pero inició con dolor abdominal intenso y continuo, 4 episodios de vómito persistente, sangrado gingival espontáneo y letargo. TA 102/78 mmHg (presión de pulso 24 mmHg), FC 112 lpm, extremidades frías. Laboratorios: hematocrito 50 % (basal hace 2 días: 40 %), plaquetas 38,000/mm3, prueba rápida NS1 positiva tomada al día 2.

### enarm_voluno_c032_r1 (diagnostico · facil)

**De acuerdo con la clasificación clínica de la OMS/OPS vigente en México, ¿en qué fase y categoría se encuentra la paciente?**

- **A)** Fase febril — Dengue sin signos de alarma (Grupo A).
- **B)** Fase de recuperación — Dengue no grave ambulatorio.
- ✅ **C)** Fase crítica (defervescencia con fuga plasmática) — Dengue con signos de alarma (Grupo B2) con riesgo inminente de choque por dengue.
- **D)** Fiebre chikungunya crónica no complicada.

**Explicación:** La defervescencia (días 3-7) marca el inicio de la fase crítica de extravasación plasmática. El dolor abdominal intenso y continuo, vómito persistente, sangrado de mucosas, letargo, estrechamiento de la presión de pulso y aumento del hematocrito (>20 %) con caída rápida de plaquetas son signos de alarma clásicos que exigen hospitalización y líquidos IV inmediatos (Grupo B2).

**Descarte de distractores:**
- **A):** El Grupo A carece de signos de alarma, comorbilidades o riesgo social y tolera vía oral.
- **B):** La fase de recuperación ocurre después de las 48-72 h de fase crítica con reabsorción de líquidos y descenso del hematocrito.
- **D):** Chikungunya se caracteriza por poliartralgias incapacitantes simétricas sin hemoconcentración ni fuga plasmática severa.

### enarm_voluno_c032_r2 (estudio_inicial · facil)

**¿En qué días desde el inicio de la fiebre tiene máxima utilidad diagnóstica el antígeno NS1 / RT-PCR frente a la serología IgM anti-dengue?**

- ✅ **A)** NS1 y RT-PCR en los días 1 a 5 de evolución (fase virémica); IgM a partir del día 5-6 en adelante.
- **B)** IgM en las primeras 24 horas y NS1 después del día 10.
- **C)** Prueba del torniquete como método confirmatorio virológico definitivo.
- **D)** Hemocultivo bacteriano seriado en los días 1 a 3.

**Explicación:** Durante los primeros 5 días de síntomas el virus circula en sangre, por lo que los métodos directos (RT-PCR o detección de antígeno no estructural NS1) tienen alta sensibilidad; a partir del día 5-6 desciende la viremia y se elevan los anticuerpos IgM.

**Descarte de distractores:**
- **B):** En las primeras 24-72 h la IgM suele ser falsamente negativa, y después del día 7-10 el NS1 ya suele estar negativo.
- **C):** La prueba del torniquete solo evalúa fragilidad capilar y no confirma etiología viral.
- **D):** El dengue es un arbovirus (Flavivirus transmitido por Aedes aegypti), no crece en hemocultivos bacterianos.

### enarm_voluno_c032_r3 (tratamiento · media)

**¿Cuál es la conducta terapéutica correcta y qué intervenciones deben EVITARSE en esta paciente?**

- **A)** Transfundir profilácticamente 6 concentrados plaquetarios por plaquetas de 38,000/mm3 y administrar ketorolaco IM.
- ✅ **B)** Iniciar cristaloides isotónicos IV (solución salina 0.9 % o Hartmann a 10 mL/kg en 1 hora con reevaluación seriada de hematocrito y gasto urinario), usar paracetamol para dolor/fiebre y EVITAR AINE, AAS, esteroides e inyecciones IM.
- **C)** Administrar metamizol + diclofenaco IM y dexametasona 8 mg IV.
- **D)** Indicar únicamente vida suero oral en domicilio y citar en 72 horas.

**Explicación:** El pilar del manejo del dengue con signos de alarma es la reposición oportuna y monitorizada con cristaloides isotónicos IV (Hartmann o NaCl 0.9 %, 10 mL/kg/h inicial ajustando según evolución clínica y hematocrito). Están contraindicados AINE, AAS, esteroides, vía IM y la transfusión profiláctica de plaquetas sin sangrado mayor activo.

**Descarte de distractores:**
- **A):** La transfusión profiláctica de plaquetas en dengue no previene hemorragias, sobrecarga de volumen y aumenta complicaciones; los AINE e inyecciones IM elevan el riesgo hemorrágico.
- **C):** Los AINE/esteroides no están recomendados y aumentan sangrado gastrointestinal y acidosis.
- **D):** Con signos de alarma (vómito persistente, dolor abdominal, hemoconcentración) el manejo domiciliario tiene alto riesgo de choque y muerte.

## 33. enarm_voluno_c033 — Infectología MX · Rickettsiosis (Fiebre Manchada de las Montañas Rocosas)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC SS-595-13 Prevención, Diagnóstico y Tratamiento de la Fiebre Manchada de las Montañas Rocosas · **NOM:** NOM-032-SSA2-2014 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 19 años originario de Mexicali, Baja California, convive con perros callejeros infestados de garrapatas. Ingresa al día 4 de fiebre de 39.8 °C, cefalea frontal intensa, mialgias y malestar general; hoy aparece exantema maculopapular que comenzó en muñecas y tobillos extendiéndose de forma centrípeta al tronco y afectando claramente palmas y plantas, con algunas petequias. Laboratorios: plaquetas 68,000/mm3, Na+ 128 mEq/L, AST 135 U/L, ALT 122 U/L.

### enarm_voluno_c033_r1 (diagnostico · facil)

**¿Cuál es el agente causal, el vector principal en el norte de México y la tríada bioquímica característica?**

- **A)** Borrelia burgdorferi — mosquito Anopheles — leucocitosis con hipernatremia.
- **B)** Leptospira interrogans — roedores — ictericia con eosinofilia marcada.
- ✅ **C)** Rickettsia rickettsii — garrapata café del perro (Rhipicephalus sanguineus) — trombocitopenia, hiponatremia y elevación de transaminasas.
- **D)** Salmonella enterica serovar Typhi — agua contaminada — trombocitosis e hiperkalemia.

**Explicación:** La Fiebre Manchada de las Montañas Rocosas (endémica en estados del norte de México como Baja California, Sonora, Chihuahua y Coahuila) es causada por Rickettsia rickettsii, transmitida principalmente en zonas urbanas mexicanas por la garrapata café del perro (Rhipicephalus sanguineus). Produce exantema centrípeto con afección palmoplantar, trombocitopenia, hiponatremia y transaminasemia.

**Descarte de distractores:**
- **A):** Borrelia burgdorferi causa enfermedad de Lyme (eritema migratorio por garrapata Ixodes), no transmitida por Anopheles.
- **B):** La leptospirosis se asocia a inundaciones/orina de roedores y cursa con inyección conjuntival y síndrome de Weil (ictericia + LRA), sin exantema centrípeto palmoplantar.
- **D):** La fiebre tifoidea produce fiebre en escalera, bradicardia relativa y roséola tífica en tronco que respeta palmas y plantas.

### enarm_voluno_c033_r2 (tratamiento · media)

**¿Cuál es el tratamiento de primera elección y la regla de oro respecto al momento de iniciarlo?**

- ✅ **A)** Doxiciclina (100 mg cada 12 h en adultos; 2.2 mg/kg c/12 h en niños de cualquier edad) iniciada DE INMEDIATO por sospecha clínica antes del día 5, sin esperar confirmación serológica.
- **B)** Ceftriaxona IV mientras llegan los anticuerpos por inmunofluorescencia indirecta a las 2 semanas.
- **C)** Amoxicilina/clavulanato oral por 10 días y evitar doxiciclina en menores de 18 años.
- **D)** Trimetoprim-sulfametoxazol por 7 días por ser de amplio espectro.

**Explicación:** La doxiciclina es el fármaco de elección en TODAS las edades (incluyendo niños <8 años y embarazadas cuando el riesgo vital supera riesgos, según GPC y CDC) porque la mortalidad se dispara dramáticamente si se retrasa más allá del día 5. Los anticuerpos por IFI tardan 7-14 días en ser positivos, por lo que JAMÁS se espera confirmación para tratar.

**Descarte de distractores:**
- **B):** Los betalactámicos (ceftriaxona, amoxicilina) son completamente ineficaces contra Rickettsia (bacteria intracelular obligada).
- **C):** La doxiciclina en cursos cortos (<21 días) no mancha dientes permanentes y es primera línea incluso en niños <8 años.
- **D):** Las sulfonamidas (TMP-SMX) están contraindicadas porque empeoran el curso clínico y aumentan la mortalidad en rickettsiosis.

### enarm_voluno_c033_r3 (estandar_oro · media)

**¿Cuál es el estándar de oro diagnóstico confirmatorio de la Fiebre Manchada de las Montañas Rocosas?**

- **A)** Reacción febril de Weil-Felix (Proteus OX-19).
- ✅ **B)** Inmunofluorescencia indirecta (IFI) en muestras pareadas (fase aguda y convaleciente con incremento >=4 veces en títulos de IgG) o PCR en sangre/biopsia cutánea.
- **C)** Hemocultivo automatizado convencional en agar sangre.
- **D)** Prueba rápida de antígeno NS1.

**Explicación:** El estándar de oro serológico es la inmunofluorescencia indirecta (IFI) pareada (aumento >=4 veces de IgG entre fase aguda y convaleciente), complementada por PCR en sangre total o biopsia de lesión cutánea durante los primeros días de enfermedad.

**Descarte de distractores:**
- **A):** La prueba de Weil-Felix tiene muy baja sensibilidad y especificidad; está en desuso según las GPC y CDC.
- **C):** Rickettsia es intracelular obligada y no crece en medios de hemocultivo estándar.
- **D):** El antígeno NS1 es específico del virus del dengue.

## 34. enarm_voluno_c034 — Infectología MX · Paludismo (Malaria) en México

**Troncal:** mi · **Idioma:** es · **GPC:** GPC SS-056-08 / Manual para el Diagnóstico y Tratamiento del Paludismo en México · **NOM:** NOM-032-SSA2-2014 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 32 años, agricultor originario de Chiapas, acude por episodios febriles paroxísticos de 39.6 °C cada 48 horas (fiebre terciana), precedidos de escalofríos intensos y seguidos de diaforesis profusa, con cefalea y astenia de 8 días. Exploración: palidez leve y esplenomegalia palpable 2 cm debajo del borde costal. Laboratorios: Hb 11.2 g/dL, plaquetas 108,000/mm3, bilirrubina indirecta 2.1 mg/dL. Frotis de gota gruesa y extendido fino: trofozoítos ameboides en eritrocitos agrandados con granulaciones de Schüffner.

### enarm_voluno_c034_r1 (diagnostico · facil)

**¿Cuál es la especie de Plasmodium más frecuente en México y compatible con estos hallazgos, y cuál es el estudio diagnóstico de elección?**

- **A)** Plasmodium falciparum — serología ELISA IgG.
- **B)** Plasmodium malariae — hemocultivo en medio de Sabouraud.
- **C)** Plasmodium knowlesi — radiografía abdominal.
- ✅ **D)** Plasmodium vivax (transmitido por la hembra del mosquito Anopheles) — frotis de gota gruesa (sensibilidad/detección) y extendido fino (identificación de especie).

**Explicación:** En México >98 % de los casos autóctonos de paludismo son por Plasmodium vivax (fiebre terciana cada 48 h, eritrocitos agrandados con puntos de Schüffner), transmitido por mosquitos Anopheles. El estándar diagnóstico es la microscopía de gota gruesa (mayor sensibilidad y cuantificación parasitaria) junto con extendido fino (identificación de especie).

**Descarte de distractores:**
- **A):** P. falciparum es raro como autóctono en México (más común en casos importados), produce trofozoítos en anillo múltiples/gametocitos en plátano y no tiene puntos de Schüffner.
- **B):** P. malariae produce fiebre cuartana cada 72 horas y no crece en Sabouraud.
- **C):** P. knowlesi es propio del sudeste asiático (fiebre cada 24 h).

### enarm_voluno_c034_r2 (tratamiento · media)

**¿Cuál es el tratamiento curativo radical de elección para paludismo no complicado por Plasmodium vivax en México y qué fase parasitaria erradica cada fármaco?**

- ✅ **A)** Cloroquina (esquizonticida sanguíneo por 3 días) MÁS Primaquina (erradica hipnozoítos hepáticos durante 14 días para evitar recaídas).
- **B)** Cloroquina en monoterapia por 3 días, pues P. vivax no forma reservorios hepáticos.
- **C)** Metronidazol + nitazoxanida por 7 días.
- **D)** Artesunato intravenoso en todos los casos leves ambulatorios.

**Explicación:** P. vivax (al igual que P. ovale) forma hipnozoítos latentes en el hígado responsables de recaídas meses después. El esquema curativo en México combina cloroquina (elimina formas eritrocíticas asexuales) + primaquina (esquizonticida tisular contra hipnozoítos y gametocitos), siempre descartando embarazo y vigilando riesgo de hemólisis en deficiencia de G6PD.

**Descarte de distractores:**
- **B):** Sin primaquina las recaídas por hipnozoítos hepáticos son frecuentes.
- **C):** Metronidazol y nitazoxanida son antiparasitarios intestinales sin utilidad en paludismo.
- **D):** El artesunato IV es el tratamiento de primera línea para paludismo GRAVE (clásicamente por P. falciparum importado o falla orgánica), no para P. vivax no complicado.

### enarm_voluno_c034_r3 (complicacion · dificil)

**¿En qué situaciones clínicas está contraindicada la primaquina por riesgo de toxicidad grave?**

- **A)** En adultos mayores de 50 años con hipertensión controlada.
- ✅ **B)** En embarazo, lactancia de menores de 6 meses y deficiencia grave de glucosa-6-fosfato deshidrogenasa (G6PD), por riesgo de crisis hemolítica intravascular aguda.
- **C)** En pacientes con anemia ferropénica leve.
- **D)** En cualquier paciente que haya tenido dengue previamente.

**Explicación:** La primaquina induce estrés oxidativo eritrocitario que precipita hemólisis aguda severa en personas con deficiencia de G6PD; además está contraindicada en el embarazo porque se desconoce el estatus G6PD del feto (a la embarazada se le da cloroquina y se pospone primaquina hasta después del parto/lactancia segura).

**Descarte de distractores:**
- **A):** La edad >50 años y la hipertensión no contraindican primaquina.
- **C):** La anemia ferropénica leve no es contraindicación absoluta.
- **D):** El antecedente de dengue no interfiere con primaquina.

## 35. enarm_voluno_c035 — Infectología / UCI · Sepsis y Choque Séptico (Sepsis-3 y Surviving Sepsis)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-084-08 / Campaña Sobreviviendo a la Sepsis (Surviving Sepsis Campaign) · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/uci/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 71 años con pielonefritis enfisematosa ingresa a urgencias confusa, febril (39.1 °C) y con moteado en rodillas. TA 76/44 mmHg (TAM 55 mmHg), FC 124 lpm, FR 28 rpm, SpO2 93 %. Laboratorios: lactato arterial 4.6 mmol/L, leucocitos 21,400/mm3, plaquetas 94,000/mm3, creatinina 2.3 mg/dL, bilirrubina total 2.4 mg/dL. Peso: 60 kg.

### enarm_voluno_c035_r1 (diagnostico · facil)

**Según el consenso Sepsis-3, ¿cuáles son los criterios diagnósticos de Sepsis y de Choque Séptico?**

- **A)** Sepsis = >=2 criterios de SIRS únicamente; Choque séptico = fiebre >39 °C con leucocitosis.
- ✅ **B)** Sepsis = disfunción orgánica amenazante para la vida (incremento agudo >=2 puntos en SOFA) por respuesta desregulada a infección; Choque séptico = sepsis con necesidad de vasopresores para mantener TAM >=65 mmHg Y lactato >2 mmol/L pese a reanimación hídrica adecuada.
- **C)** Sepsis = hemocultivo positivo obligatorio; Choque séptico = cualquier TA <100/60 mmHg.
- **D)** Sepsis = lactato >1 mmol/L aislado; Choque séptico = fiebre con taquicardia >100 lpm.

**Explicación:** Sepsis-3 abandonó los criterios SIRS como definición y definió Sepsis como infección + disfunción orgánica (aumento >=2 puntos en puntaje SOFA), y Choque Séptico como el subgrupo con hipotensión refractaria que requiere vasopresores para TAM >=65 mmHg MÁS lactato sérico >2 mmol/L.

**Descarte de distractores:**
- **A):** SIRS ya no define sepsis en Sepsis-3 por su baja especificidad.
- **C):** No se requiere hemocultivo positivo (hasta 30-50 % de las sepsis tienen cultivos negativos).
- **D):** Un lactato >1 mmol/L o taquicardia aislada no cumplen criterios de sepsis ni choque séptico.

### enarm_voluno_c035_r2 (tratamiento · media)

**Dentro del paquete de la primera hora (Hour-1 Bundle) de Surviving Sepsis para esta paciente de 60 kg en choque séptico, ¿qué combinación de medidas es obligatoria?**

- **A)** Esperar resultados de urocultivo 24 h antes de antibióticos y restringir líquidos a 500 mL.
- ✅ **B)** Medir lactato, tomar hemocultivos previos sin retrasar antibióticos, administrar antibióticos IV de amplio espectro en la primera hora, iniciar reanimación con cristaloides balanceados (30 mL/kg = 1,800 mL en las primeras 3 h) e iniciar vasopresor si persiste hipotensión.
- **C)** Administrar coloides sintéticos (almidones) 30 mL/kg + dopamina de primera línea.
- **D)** Iniciar antibiótico oral de espectro reducido + albúmina al 25 % exclusivamente.

**Explicación:** El paquete de la 1a hora incluye: 1) medir lactato, 2) obtener hemocultivos antes del antibiótico sin demorarlo >45-60 min, 3) antibiótico empírico IV de amplio espectro dentro de la 1a hora (cada hora de retraso en choque séptico aumenta mortalidad), 4) cristaloides balanceados (Hartmann/Ringer) 30 mL/kg en las primeras 3 h, y 5) vasopresor para TAM >=65 mmHg.

**Descarte de distractores:**
- **A):** Retrasar antibióticos esperando cultivos en choque séptico es un error crítico mortal.
- **C):** Los almidones sintéticos están contraindicados por causar lesión renal aguda y mortalidad; la dopamina ya no es vasopresor de primera línea.
- **D):** En choque séptico se requieren antibióticos IV de amplio espectro y cristaloides isotónicos, no terapia oral.

### enarm_voluno_c035_r3 (tratamiento · facil)

**Tras iniciar la carga de cristaloides la TAM permanece en 54 mmHg. ¿Cuál es el vasopresor de primera elección y la meta de presión arterial media (TAM)?**

- ✅ **A)** Noradrenalina (norepinefrina) en infusión IV continua — meta inicial de TAM >=65 mmHg.
- **B)** Dopamina IV — meta de TAM >=95 mmHg.
- **C)** Fenilefrina en bolos — meta de TAM >=50 mmHg.
- **D)** Dobutamina en monoterapia — meta de TAM >=85 mmHg.

**Explicación:** La noradrenalina es el vasopresor de primera elección en el choque séptico (puede iniciarse temporalmente por vía periférica proximal mientras se coloca acceso central para no retrasar perfusión), buscando una meta inicial de TAM >=65 mmHg. Si se requieren dosis altas, se añade vasopresina (hasta 0.03 U/min) e hidrocortisona IV (200 mg/día) en choque refractario.

**Descarte de distractores:**
- **B):** La dopamina produce mayor incidencia de arritmias y mayor mortalidad que noradrenalina.
- **C):** Fenilefrina no es primera línea y una TAM de 50 mmHg perpetúa la hipoperfusión orgánica.
- **D):** La dobutamina es un inotrópico vasodilatador (se agrega solo si persiste hipoperfusión por disfunción miocárdica pese a volumen y noradrenalina).

## 36. enarm_voluno_c036 — Neurología · Evento Vascular Cerebral Isquémico Agudo (Código Ictus)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-102-08 / Guía AHA-ASA Manejo Temprano del EVC Isquémico Agudo · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 66 años con fibrilación auricular sin anticoagulación es traído a urgencias por su familia tras iniciar de forma súbita hace 1 hora y 40 minutos con hemiplejía derecha de predominio faciobraquial, afasia motora (Broca) y desviación conjugada de la mirada hacia la izquierda. TA 174/96 mmHg, FC 98 lpm irregular, glucosa capilar 124 mg/dL, SpO2 97 %. Puntaje NIHSS: 15 puntos. La tomografía axial computarizada (TC) de cráneo simple de urgencia no muestra hemorragia intracraneal ni signos de infarto extenso.

### enarm_voluno_c036_r1 (diagnostico · facil)

**¿Qué arteria cerebral está más probablemente ocluida y cuál es el propósito principal de la TC simple de cráneo inicial?**

- **A)** Arteria cerebral posterior derecha — confirmar infarto agudo por hiperdensidad parenquimatosa.
- **B)** Arteria cerebral anterior izquierda — medir la presión intracraneal.
- **C)** Arteria basilar — descartar meningitis bacteriana.
- ✅ **D)** Arteria cerebral media izquierda — descartar hemorragia intracraneal de forma inmediata para decidir trombólisis.

**Explicación:** La hemiparesia contralateral de predominio faciobraquial + afasia motora (hemisferio dominante izquierdo) + desviación de la mirada hacia la lesión (izquierda) es clásica de oclusión de la arteria cerebral media izquierda. La TC simple inicial suele ser normal en las primeras horas; su función primordial es descartar hemorragia intracraneal antes de trombolizar.

**Descarte de distractores:**
- **A):** La arteria cerebral posterior produce hemianopsia homónima contralateral, no hemiplejía faciobraquial con afasia motora.
- **B):** La arteria cerebral anterior causa debilidad de predominio crural (pierna) y abulia.
- **C):** La oclusión basilar produce compromiso de tallo cerebral (síndromes alternos, coma, oftalmoplejía).

### enarm_voluno_c036_r2 (tratamiento · media)

**Sin contraindicaciones hemorrágicas, con 1 h 40 min de evolución (<4.5 horas) y TA de 174/96 mmHg (<185/110 mmHg), ¿cuál es el tratamiento de reperfusión de primera línea?**

- ✅ **A)** Trombólisis intravenosa inmediata con alteplasa (0.9 mg/kg, máx. 90 mg; 10 % en bolo y 90 % en 60 min) o tenecteplasa, y valorar angio-TC para trombectomía mecánica por oclusión de gran vaso.
- **B)** Administrar ácido acetilsalicílico 300 mg + enoxaparina a dosis plena en la primera hora.
- **C)** Reducir primero la TA a 120/70 mmHg con nitroprusiato y esperar RM a las 12 horas.
- **D)** Administrar manitol IV y nimodipino oral durante 21 días.

**Explicación:** Dentro de las primeras 4.5 horas desde el último momento visto normal, sin hemorragia en TC ni contraindicaciones y con TA <185/110 mmHg, la trombólisis IV (alteplasa/tenecteplasa) es estándar de cuidado (además de angio-TC para trombectomía mecánica hasta 6-24 h si hay oclusión de gran vaso). El AAS se inicia hasta 24 h después tras TC de control sin sangrado.

**Descarte de distractores:**
- **B):** No debe administrarse AAS ni anticoagulación terapéutica durante las primeras 24 horas posteriores a trombólisis por riesgo de transformación hemorrágica.
- **C):** Bajar la TA agresivamente a 120/70 compromete el área de penumbra isquémica y esperar RM retrasa la ventana terapéutica.
- **D):** Nimodipino se utiliza para prevenir vasoespasmo en hemorragia subaracnoidea aneurismática, no en EVC isquémico.

### enarm_voluno_c036_r3 (tratamiento · media)

**¿Cuál es el umbral máximo de tensión arterial para iniciar trombólisis IV frente al umbral de hipertensión permisiva en un paciente con EVC isquémico NO candidato a trombólisis?**

- **A)** Trombólisis: <140/90 mmHg; No trombólisis: <160/90 mmHg.
- ✅ **B)** Trombólisis: <185/110 mmHg (manteniendo <180/105 tras el fármaco); No trombólisis: hipertensión permisiva sin tratar salvo que supere >=220/120 mmHg.
- **C)** Trombólisis: <220/120 mmHg; No trombólisis: <130/80 mmHg.
- **D)** En ambos escenarios se debe bajar inmediatamente por debajo de 120/80 mmHg.

**Explicación:** Antes de administrar trombólisis IV la TA debe ser <185/110 mmHg (con labetalol o nicardipino IV si la supera) y mantenerse <180/105 mmHg por 24 h. Si el paciente NO recibe trombólisis ni trombectomía, se mantiene hipertensión permisiva para perfundir la penumbra y solo se trata si alcanza >=220/120 mmHg (bajando solo 15 % en 24 h).

**Descarte de distractores:**
- **A):** Esos umbrales son demasiado bajos y comprometerían la perfusión cerebral colateral.
- **C):** Invierte los umbrales de ambos escenarios clínicos.
- **D):** Bajar la TA a 120/80 en fase aguda extiende el área de infarto.

## 37. enarm_voluno_c037 — Neurología / Infectología · Meningitis Bacteriana Aguda

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-310-10 Diagnóstico, Tratamiento y Prevención de la Meningitis Aguda Bacteriana · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 58 años con antecedente de alcoholismo acude a urgencias por 18 horas de fiebre de 39.6 °C, cefalea holocraneana intensa, fotofobia y desorientación progresiva. Exploración: rigidez de nuca franca, signos de Kernig y Brudzinski positivos, sin focalización motora ni papiledema. La punción lumbar revela presión de apertura 32 cmH2O, líquido turbio, 1,850 leucocitos/mm3 (92 % polimorfonucleares), proteínas 220 mg/dL y glucosa en LCR 24 mg/dL (glucosa sérica simultánea 112 mg/dL).

### enarm_voluno_c037_r1 (tratamiento · media)

**Considerando la edad del paciente (>50 años) y el patrón bacteriano típico del LCR, ¿cuál es el esquema empírico intravenoso de primera elección?**

- ✅ **A)** Ceftriaxona + vancomicina + ampicilina (para cubrir Listeria monocytogenes) MÁS dexametasona IV administrada antes o junto con la primera dosis de antibiótico.
- **B)** Ceftriaxona en monoterapia y aciclovir oral.
- **C)** Penicilina G benzatínica intramuscular dosis única.
- **D)** Meropenem únicamente, evitando esteroides en todos los adultos.

**Explicación:** En mayores de 50 años, alcohólicos, embarazadas o inmunocomprometidos, además de S. pneumoniae y N. meningitidis (cubiertos por ceftriaxona + vancomicina por cepas resistentes), debe agregarse AMPICILINA para cubrir Listeria monocytogenes (resistente a cefalosporinas). La dexametasona IV administrada 15-20 min antes o simultáneamente con la primera dosis antibiótica reduce mortalidad y secuelas neurológicas (sobre todo en neumococo).

**Descarte de distractores:**
- **B):** Ceftriaxona sola no cubre Listeria monocytogenes ni neumococos resistentes a cefalosporinas.
- **C):** La penicilina benzatínica no penetra adecuadamente el LCR ni cubre bacilos o cepas resistentes.
- **D):** La dexametasona temprana está formalmente recomendada en meningitis bacteriana aguda del adulto.

### enarm_voluno_c037_r2 (estudio_inicial · media)

**¿En cuál de los siguientes pacientes es OBLIGATORIO realizar una TC de cráneo ANTES de efectuar la punción lumbar (iniciando antibióticos y dexametasona empíricos inmediatamente tras tomar hemocultivos para no retrasar el tratamiento)?**

- **A)** Joven de 20 años con fiebre, cefalea y rigidez de nuca, Glasgow 15 y exploración neurológica focal normal.
- ✅ **B)** Paciente con déficit neurológico focal, papiledema, crisis convulsivas de inicio reciente, inmunocompromiso grave o deterioro marcado del estado de alerta (Glasgow <10-12).
- **C)** Todo paciente con sospecha de meningitis sin excepción, retrasando antibióticos hasta obtener el resultado.
- **D)** Únicamente pacientes con antecedente de migraña crónica.

**Explicación:** Para prevenir herniación cerebral transtentorial, la TC previa a punción lumbar se indica ante: inmunocompromiso, antecedente de lesión ocupativa del SNC, crisis convulsivas recientes, papiledema, alteración moderada-grave de la conciencia o déficit neurológico focal. En estos casos JAMÁS se retrasan los antibióticos ni la dexametasona esperando la TC.

**Descarte de distractores:**
- **A):** Un joven inmunocompetente sin focalización, sin convulsiones ni papiledema puede someterse directamente a punción lumbar.
- **C):** Retrasar antibióticos por hacer TC de rutina en todos los pacientes aumenta la mortalidad.
- **D):** La migraña crónica no es indicación de TC previa a PL.

### enarm_voluno_c037_r3 (diagnostico · facil)

**En comparación con este LCR bacteriano, ¿qué perfil de LCR orienta clásicamente a meningitis tuberculosa?**

- **A)** Líquido claro, <5 células, proteínas y glucosa completamente normales.
- **B)** Pleocitosis neutrofílica >5,000 células con glucosa normal y Gram positivo.
- ✅ **C)** Líquido xantocrómico/opalescente con pleocitosis de predominio linfocitario (100-500 células), hiperproteinorraquia marcada (>100-500 mg/dL), hipoglucorraquia y ADA elevada.
- **D)** Eritrocitos >100,000/mm3 constantes en los 3 tubos con xantocromía y presión normal.

**Explicación:** La meningitis tuberculosa produce un patrón subagudo característico: predominio mononuclear/linfocítico, proteínas muy elevadas, glucosa baja (hipoglucorraquia) y elevación de adenosina desaminasa (ADA), frecuentemente acompañada de afección de pares craneales (VI, III, IV) e hidrocefalia.

**Descarte de distractores:**
- **A):** Un LCR acelular con proteínas y glucosa normales descarta meningitis tuberculosa.
- **B):** La pleocitosis masiva de neutrófilos con Gram positivo es típica de meningitis bacteriana piógena.
- **D):** Eritrocitos persistentes en los 3 tubos con xantocromía orientan a hemorragia subaracnoidea.

## 38. enarm_voluno_c038 — Hematología · Anemias: Ferropénica vs Megaloblástica (Vitamina B12 / Ácido Fólico)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-415-10 / Diagnóstico y Tratamiento de la Anemia por Deficiencia de Hierro y Megaloblástica · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Femenina de 63 años con antecedente de hipotiroidismo autoinmune (Hashimoto) acude por fatiga progresiva de 6 meses, glositis atrófica dolorosa, parestesias simétricas en pies y marcha inestable que empeora al cerrar los ojos (signo de Romberg positivo y pérdida de sensibilidad vibratoria). Biometría hemática: Hb 8.2 g/dL, VCM 118 fL, leucocitos 3,200/mm3, plaquetas 115,000/mm3, reticulocitos corregidos 0.4 %. Frotis de sangre periférica: macroovalocitos y neutrófilos hipersegmentados (>=6 lóbulos). DHL 890 U/L y bilirrubina indirecta 2.2 mg/dL.

### enarm_voluno_c038_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico hematológico más probable y el metabolito que se eleva específicamente en esta deficiencia (a diferencia de la deficiencia de folato)?**

- **A)** Anemia por deficiencia de ácido fólico — elevación exclusiva de ferritina.
- **B)** Anemia hemolítica autoinmune por anticuerpos fríos — Coombs directo positivo.
- **C)** Anemia ferropénica crónica — elevación de capacidad total de fijación de hierro (TIBC).
- ✅ **D)** Anemia megaloblástica por deficiencia de vitamina B12 (probable anemia perniciosa con degeneración combinada subaguda de cordones posteriores) — elevación de ácido metilmalónico y homocisteína.

**Explicación:** Macrocitosis marcada (VCM >100 fL), pancitopenia con reticulocitos bajos (eritropoyesis ineficaz que eleva DHL y bilirrubina indirecta), neutrófilos hipersegmentados y síntomas neurológicos de cordones posteriores/laterales (ataxia sensitiva, Romberg +, hipopalestesia) en una paciente con otra enfermedad autoinmune (Hashimoto) son clásicos de anemia perniciosa (deficiencia de B12 por anticuerpos anti-factor intrínseco). Tanto B12 como folato elevan homocisteína, pero SOLO la deficiencia de B12 eleva el ácido metilmalónico.

**Descarte de distractores:**
- **A):** La deficiencia de ácido fólico NO produce degeneración combinada subaguda medular ni eleva el ácido metilmalónico.
- **B):** La anemia hemolítica cursa con reticulocitosis elevada (anemia regenerativa), no con reticulocitos de 0.4 % ni neutrófilos hipersegmentados.
- **C):** La anemia ferropénica es microcítica hipocrómica (VCM <80 fL).

### enarm_voluno_c038_r2 (tratamiento · media)

**¿Cuál es el error terapéutico clásico que debe evitarse en esta paciente?**

- ✅ **A)** Administrar ácido fólico en monoterapia sin reponer vitamina B12, ya que puede corregir parcialmente la anemia pero acelerar/empeorar de forma irreversible el daño neurológico.
- **B)** Administrar cianocobalamina/hidroxocobalamina parenteral (IM).
- **C)** Vigilar potasio sérico al iniciar reposición por riesgo de hipokalemia durante la recuperación eritropoyética.
- **D)** Investigar anticuerpos anti-factor intrínseco.

**Explicación:** Dar ácido fólico solo ante un déficit de B12 no diagnosticado enmascara los cambios hematológicos (mejora la Hb/VCM) pero permite que la desmielinización de cordones posteriores y corticoespinales progrese de forma irreversible.

**Descarte de distractores:**
- **B):** La vitamina B12 intramuscular es el tratamiento de primera línea cuando hay malabsorción (anemia perniciosa) o afección neurológica.
- **C):** Durante la rápida proliferación celular tras reponer B12 puede ocurrir hipokalemia real que conviene vigilar.
- **D):** Los anticuerpos anti-factor intrínseco tienen alta especificidad (>95 %) para confirmar anemia perniciosa.

### enarm_voluno_c038_r3 (diagnostico · facil)

**En contraste, en una mujer de 34 años con sangrado uterino abundante que presenta Hb 9.1 g/dL, VCM 69 fL, HCM 22 pg y ADE (RDW) 19 %, ¿cuál es el marcador de laboratorio MÁS SENSIBLE Y ESPECÍFICO para confirmar ferropenia en ausencia de inflamación aguda?**

- **A)** Hierro sérico aislado.
- ✅ **B)** Ferritina sérica baja (<15-30 ng/mL).
- **C)** Electroforesis de hemoglobina.
- **D)** Nivel sérico de eritropoyetina.

**Explicación:** La ferritina sérica refleja directamente los depósitos corporales de hierro y es el parámetro más sensible y específico para diagnosticar anemia ferropénica (junto con saturación de transferrina baja y TIBC elevado; si existe inflamación crónica la ferritina actúa como reactante de fase aguda).

**Descarte de distractores:**
- **A):** El hierro sérico fluctúa mucho durante el día y puede bajar también en anemia de enfermedad crónica.
- **C):** La electroforesis de hemoglobina se solicita cuando hay microcitosis con hierro/ferritina normales y RDW normal (sospecha de rasgo talasémico).
- **D):** La eritropoyetina no diagnostica deficiencia de hierro.

## 39. enarm_voluno_c039 — Reumatología · Lupus Eritematoso Sistémico (LES) y Nefritis Lúpica

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-533-11 / Criterios EULAR-ACR Lupus Eritematoso Sistémico · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Femenina de 26 años acude por poliartralgias simétricas en manos, úlceras orales indoloras, caída de cabello, eritema malar en alas de mariposa que respeta surcos nasolabiales tras exposición solar y edema bipalpebral reciente. TA 148/94 mmHg. Laboratorios: Hb 10.1 g/dL (Coombs directo positivo), linfocitos 900/mm3, plaquetas 92,000/mm3, creatinina 1.6 mg/dL, C3 y C4 marcadamente consumidos (bajos), ANA positivos 1:640 (patrón homogéneo). EGO: proteinuria 3+, eritrocitos dismórficos y cilindros hemáticos.

### enarm_voluno_c039_r1 (estudio_inicial · media)

**¿Qué autoanticuerpo tiene la MAYOR ESPECIFICIDAD para LES y cuál se correlaciona estrechamente con actividad de la enfermedad y nefritis lúpica?**

- **A)** Anti-Ro/SSA (mayor especificidad) y factor reumatoide (actividad renal).
- **B)** Anti-histona (mayor especificidad para LES idiopático) y c-ANCA (actividad renal).
- **C)** Anti-centrómero (mayor especificidad) y anti-Jo-1 (actividad renal).
- ✅ **D)** Anti-Smith [anti-Sm] (mayor especificidad para LES) y Anti-DNA de doble cadena [anti-dsDNA] (alta especificidad y correlación directa con actividad y nefritis lúpica).

**Explicación:** Los ANA son el criterio de entrada (mayor sensibilidad, >95 %). El anticuerpo más específico para LES es el anti-Sm (no refleja actividad), mientras que el anti-dsDNA se asocia a actividad lúpica y nefritis (junto con consumo de C3 y C4).

**Descarte de distractores:**
- **A):** Anti-Ro/SSA se asocia a síndrome de Sjögren, lupus cutáneo subagudo y lupus neonatal (bloqueo AV congénito).
- **B):** Anti-histona es característico del lupus inducido por fármacos (hidralazina, procainamida, isoniazida); c-ANCA es de granulomatosis con poliangitis.
- **C):** Anti-centrómero es propio de esclerosis sistémica limitada (CREST) y anti-Jo-1 de miopatía inflamatoria con síndrome antisintetasa.

### enarm_voluno_c039_r2 (estudio_inicial · media)

**Ante el sedimento urinario activo (eritrocitos dismórficos, cilindros hemáticos), proteinuria significativa y elevación de creatinina, ¿qué procedimiento es indispensable para clasificar la clase histológica de la nefritis lúpica y definir la intensidad de la inmunosupresión?**

- ✅ **A)** Biopsia renal percutánea guiada por ultrasonido.
- **B)** Urografía excretora con contraste IV.
- **C)** Cistoscopía diagnóstica.
- **D)** Gammagrama óseo corporal total.

**Explicación:** La biopsia renal es obligatoria para establecer la clase histológica ISN/RPS (siendo la Clase IV proliferativa difusa la más frecuente y de peor pronóstico), evaluar índices de actividad vs cronicidad y dirigir la terapia de inducción (pulsos de metilprednisolona + micofenolato mofetilo o ciclofosfamida).

**Descarte de distractores:**
- **B):** La urografía contrastada es nefrotóxica y no determina histología glomerular.
- **C):** La cistoscopía evalúa urotelio vesical, no glomerulonefritis.
- **D):** El gammagrama óseo no tiene relación con nefritis lúpica.

### enarm_voluno_c039_r3 (tratamiento · facil)

**Además de fotoprotección y la inmunosupresión dirigida a la nefritis lúpica, ¿qué fármaco base debe indicarse en TODOS los pacientes con LES salvo contraindicación ocular, por reducir brotes, daño orgánico, trombosis y mortalidad?**

- **A)** Alopurinol 300 mg diarios.
- **B)** Colchicina 1 mg cada 12 horas.
- ✅ **C)** Hidroxicloroquina (antipalúdico, con vigilancia oftalmológica periódica por riesgo de retinopatía en ojo de buey).
- **D)** Naproxeno continuo en dosis máxima.

**Explicación:** La hidroxicloroquina es el fármaco ancla universal en LES (incluso segura y recomendada durante el embarazo) porque disminuye recaídas, protege contra trombosis, mejora perfil lipídico y aumenta la supervivencia global.

**Descarte de distractores:**
- **A):** El alopurinol trata hiperuricemia y gota crónica.
- **B):** La colchicina se usa en gota, pericarditis y fiebre mediterránea familiar, no como base universal de LES.
- **D):** Los AINE están contraindicados ante nefritis lúpica activa y elevación de creatinina.

## 40. enarm_voluno_c040 — Reumatología · Artritis Reumatoide (Diagnóstico Temprano y FARME)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-195-10 Diagnóstico y Tratamiento de Artritis Reumatoide del Adulto · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Femenina de 42 años acude por dolor e inflamación simétrica en ambas muñecas, 2a y 3a metacarpofalángicas e interfalángicas proximales de 4 meses de evolución, acompañada de rigidez matutina de 90 minutos que mejora con el movimiento. Las articulaciones interfalángicas distales están respetadas. Laboratorios: VSG 52 mm/h, PCR 34 mg/L, factor reumatoide positivo y anticuerpos anti-péptido cíclico citrulinado (anti-CCP) en títulos muy altos. Radiografía de manos: osteopenia yuxtaarticular y erosiones marginales incipientes.

### enarm_voluno_c040_r1 (diagnostico · facil)

**¿Qué hallazgos clínicos y serológicos distinguen de forma más específica a la artritis reumatoide frente a la osteoartritis?**

- **A)** Afección de interfalángicas distales con nódulos de Heberden y rigidez matutina <15 minutos.
- ✅ **B)** Poliartritis inflamatoria simétrica de MCF/IFP/carpos que respeta interfalángicas distales, rigidez matutina >60 minutos y anticuerpos anti-CCP positivos (especificidad >95 %).
- **C)** Monoartritis aguda de primera metatarsofalángica con cristales con birrefringencia negativa.
- **D)** Dolor lumbar mecánico exclusivo con HLA-B27 negativo y reactantes normales.

**Explicación:** La AR produce sinovitis simétrica de pequeñas articulaciones (MCF, IFP, muñecas) respetando típicamente las IFD, rigidez matutina prolongada (>30-60 min), reactantes elevados y anti-CCP altamente específico (>95 %, mejor valor predictivo de enfermedad erosiva que el factor reumatoide).

**Descarte de distractores:**
- **A):** Nódulos de Heberden (IFD), rigidez matutina breve (<30 min) y dolor que empeora con el uso son típicos de osteoartritis.
- **C):** Podagra con cristales de urato monosódico (birrefringencia fuertemente negativa) corresponde a gota aguda.
- **D):** El dolor mecánico con reactantes normales no corresponde a artritis inflamatoria.

### enarm_voluno_c040_r2 (tratamiento · facil)

**Una vez establecido el diagnóstico de artritis reumatoide, ¿cuál es el fármaco modificador de la enfermedad (FARME) de primera elección para iniciar de inmediato y qué suplemento debe acompañarlo siempre?**

- ✅ **A)** Metotrexato semanal (vía oral o subcutánea) acompañado de ácido fólico para reducir toxicidad mucocutánea, hematológica y hepática.
- **B)** Celecoxib en monoterapia por 2 años hasta que aparezcan deformidades severas.
- **C)** Prednisona 60 mg/día de por vida como único fármaco.
- **D)** Infliximab (anti-TNF) de primera intención antes de probar FARME sintéticos y sin tamizaje de tuberculosis.

**Explicación:** El metotrexato es el FARME ancla de primera línea en AR (iniciado en cuanto se confirma el diagnóstico para frenar erosiones articulares), siempre suplementado con ácido fólico (p. ej. 5 mg/semana separado del día del MTX). Puede usarse esteroide a dosis baja como terapia puente temporal mientras actúa el MTX (6-12 semanas).

**Descarte de distractores:**
- **B):** Los AINE solo dan alivio sintomático pero NO detienen el daño estructural articular.
- **C):** Los esteroides en dosis altas crónicas causan toxicidad grave y no sustituyen a los FARME.
- **D):** Los biológicos anti-TNF se reservan para respuesta insuficiente a FARME sintéticos y SIEMPRE exigen tamizaje previo de tuberculosis latente (PPD/IGRA + Rx tórax) y hepatitis B.

### enarm_voluno_c040_r3 (complicacion · media)

**Si la paciente no responde tras 3-6 meses a metotrexato y se decide escalar a un fármaco biológico inhibidor de TNF-alfa (adalimumab/etanercept), ¿qué estudio de tamizaje es OBLIGATORIO realizar antes de la primera dosis en México?**

- **A)** Determinación de anticuerpos anti-tiroideos.
- **B)** Endoscopía digestiva alta.
- ✅ **C)** Tamizaje de tuberculosis latente (PPD o IGRA + radiografía de tórax) y serología de hepatitis B (HBsAg/Anti-HBc) y C.
- **D)** Electroencefalograma basal.

**Explicación:** El TNF-alfa es esencial para mantener la integridad del granuloma tuberculoso; bloquearlo sin descartar y tratar TB latente conlleva alto riesgo de reactivación de tuberculosis diseminada grave, así como reactivación fulminante de hepatitis B.

**Descarte de distractores:**
- **A):** Los anticuerpos antitiroideos no son requisito previo a anti-TNF.
- **B):** No se solicita endoscopía de rutina para iniciar terapia biológica.
- **D):** El EEG no guarda relación con la seguridad de los anti-TNF.

## 41. enarm_voluno_c041 — Neonatología · Reanimación Neonatal (Manual RENEO / NRP 8a ed.)

**Troncal:** pedi · **Idioma:** es · **GPC:** Manual de Reanimación Neonatal (AAP/AHA 8a ed.) / GPC IMSS-226-13 · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Recién nacido de término (39 SDG) obtenido por parto vaginal tras desaceleraciones variables persistentes y líquido amniótico claro. Al nacimiento se observa flácido y en apnea (no respira ni llora). Se realizan pasos iniciales en la cuna de calor radiante (calentar, secar, estimular, posicionar cabeza y despejar secreciones si es necesario). Al completar 30 segundos, el recién nacido continúa en apnea y la frecuencia cardíaca por auscultación es de 76 lpm.

### enarm_voluno_c041_r1 (tratamiento · facil)

**De acuerdo con el algoritmo de Reanimación Neonatal (8a ed.), ¿cuál es la intervención inmediata prioritaria dentro del 'Minuto de Oro'?**

- **A)** Iniciar compresiones torácicas inmediatas 3:1.
- **B)** Administrar adrenalina endotraqueal inmediatamente.
- ✅ **C)** Iniciar ventilación con presión positiva (VPP) a 40-60 ventilaciones/min con oxígeno al 21 % (aire ambiente) en este RN >=35 SDG y colocar monitor de SpO2 preductal (mano derecha) y ECG.
- **D)** Aspirar vigorosamente la tráquea con laringoscopio antes de ventilar.

**Explicación:** La ventilación pulmonar efectiva es el paso más importante y eficaz de la reanimación neonatal. Si tras pasos iniciales existe apnea, boqueo o FC <100 lpm, debe iniciarse VPP dentro de los primeros 60 segundos (Minuto de Oro) con FiO2 al 21 % en RN >=35 SDG (21-30 % en <35 SDG) y sensor de SpO2 en extremidad superior derecha (preductal).

**Descarte de distractores:**
- **A):** Las compresiones torácicas solo se inician si la FC permanece <60 lpm DESPUÉS de al menos 30 segundos de VPP efectiva (idealmente tras intubación y pasos MR SOPA).
- **B):** La adrenalina se reserva para FC <60 lpm tras 60 segundos de compresiones coordinadas con VPP efectiva.
- **D):** No hay líquido meconial ni obstrucción confirmada; incluso con líquido meconial ya NO se recomienda intubación/aspiración traqueal rutinaria en RN no vigorosos.

### enarm_voluno_c041_r2 (tratamiento · media)

**A los 15 segundos de iniciada la VPP la frecuencia cardíaca no aumenta y el tórax no se expande. ¿Cuál es la secuencia correcta de pasos correctivos de ventilación (MR SOPA)?**

- ✅ **A)** Ajustar Máscara, Reubicar vía aérea -> Succión boca/nariz, Abrir boca -> aumentar Presión -> considerar vía Aérea alternativa (tubo endotraqueal o mascarilla laríngea).
- **B)** Aumentar FiO2 al 100 % y esperar 2 minutos sin mover la mascarilla.
- **C)** Administrar bolo de solución salina 20 mL/kg por vena umbilical.
- **D)** Iniciar compresiones torácicas inmediatamente sin revisar sellado de mascarilla.

**Explicación:** Ante falta de elevación torácica y ausencia de incremento en la FC durante VPP, se ejecutan los 6 pasos correctivos MR SOPA (M: ajuste de Mascarilla, R: Reubicación cabeza/cuello, S: Succión boca y nariz, O: boca abierta [Open], P: incremento de Presión hasta máx. 40 cmH2O, A: vía Aérea alternativa).

**Descarte de distractores:**
- **B):** Subir el oxígeno al 100 % no sirve de nada si el gas no está entrando a los pulmones por fuga o mala posición.
- **C):** Los expansores de volumen solo se indican ante choque hipovolémico/pérdida sanguínea aguda que no responde a reanimación.
- **D):** Iniciar compresiones sin haber logrado ventilación pulmonar efectiva es el error más común y peligroso en RENEO.

### enarm_voluno_c041_r3 (tratamiento · media)

**Pese a 30 segundos de VPP efectiva con tubo endotraqueal y buena elevación torácica, la frecuencia cardíaca cae a 48 lpm. ¿Qué conducta corresponde ahora?**

- **A)** Continuar únicamente con VPP al 21 % otros 2 minutos.
- **B)** Administrar atropina IV 0.02 mg/kg.
- **C)** Administrar bicarbonato de sodio IV en bolo rápido.
- ✅ **D)** Iniciar compresiones torácicas coordinadas con VPP en relación 3:1 (90 compresiones y 30 ventilaciones/min, técnica de dos pulgares rodeando el tórax) e incrementar FiO2 al 100 %.

**Explicación:** Si la FC sigue <60 lpm después de 30 s de VPP que insufla los pulmones (vía aérea asegurada), se inician compresiones torácicas coordinadas 3:1 (3 compresiones por 1 ventilación cada 2 segundos = 120 eventos/min) aumentando FiO2 a 100 %, reevaluando FC a los 60 segundos; si persiste <60 lpm se administra adrenalina IV/IO (0.02 mg/kg = 0.2 mL/kg de 0.1 mg/mL).

**Descarte de distractores:**
- **A):** Con FC <60 lpm pese a ventilación efectiva existe hipoperfusión coronaria severa y se requieren compresiones.
- **B):** La atropina no forma parte del algoritmo de reanimación neonatal (la bradicardia neonatal es hipóxica, no vagal primaria).
- **C):** El bicarbonato de sodio ya no se recomienda rutinariamente en reanimación neonatal.

## 42. enarm_voluno_c042 — Neonatología · Ictericia Neonatal Patológica vs Fisiológica y Atresia de Vías Biliares

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-262-10 Diagnóstico y Tratamiento de la Ictericia Neonatal / AAP 2022 · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Recién nacido de término (38.5 SDG), peso 3,200 g, hijo de madre primigesta grupo sanguíneo O positivo y padre A positivo. A las 14 horas de vida presenta ictericia visible en cara, tórax y abdomen (Kramer zona 3). Biometría y perfil: grupo del RN A positivo, prueba de Coombs directo POSITIVO, bilirrubina total 13.8 mg/dL (directa 0.6 mg/dL, indirecta 13.2 mg/dL), reticulocitos 9 %, microesferocitos en frotis.

### enarm_voluno_c042_r1 (diagnostico · facil)

**¿Qué dato clínico hace que esta ictericia sea indiscutiblemente PATOLÓGICA y cuál es la etiología confirmada?**

- ✅ **A)** Aparición en las primeras 24 horas de vida (14 h) — enfermedad hemolítica del recién nacido por incompatibilidad ABO (puede ocurrir desde el primer embarazo).
- **B)** Predominio de bilirrubina indirecta — ictericia fisiológica normal.
- **C)** Grupo materno O positivo — ictericia por leche materna.
- **D)** Kramer zona 3 — atresia congénita de vías biliares.

**Explicación:** Toda ictericia que aparece en las PRIMERAS 24 HORAS de vida es siempre patológica (al igual que ascenso >5 mg/dL/día, bilirrubina directa >1-2 mg/dL o persistencia >2 semanas en término). La incompatibilidad ABO (madre O, hijo A o B) es la causa más frecuente de hemólisis neonatal y, a diferencia de la isoinmunización Rh, puede afectar al PRIMER hijo porque la madre tiene anticuerpos IgG anti-A/B naturales preformados.

**Descarte de distractores:**
- **B):** La ictericia fisiológica aparece después de las 24-36 h (pico día 3-5) y nunca tiene hemólisis ni Coombs positivo.
- **C):** La ictericia por leche materna aparece de forma tardía (>5-7 días) y sin anemia ni hemólisis.
- **D):** La atresia de vías biliares produce ictericia colestásica (bilirrubina DIRECTA elevada) con acolia y coluria después de las 2 semanas de vida.

### enarm_voluno_c042_r2 (tratamiento · media)

**¿Cuál es el tratamiento inicial de elección para reducir rápidamente la bilirrubina indirecta y prevenir encefalopatía bilirrubínica aguda (kernícterus)?**

- **A)** Suspender definitivamente la lactancia materna y administrar fenobarbital oral.
- ✅ **B)** Fototerapia intensiva inmediata (luz azul 460-490 nm que fotoisomeriza la bilirrubina a lumirrubina hidrosoluble excretable sin conjugación), hidratación/alimentación adecuada y vigilar criterios de inmunoglobulina IV o exanguinotransfusión según nomograma por horas de vida.
- **C)** Exposición solar indirecta a través de una ventana durante 15 minutos diarios.
- **D)** Administrar vitamina K intramuscular adicional y observar 48 horas.

**Explicación:** La fototerapia intensiva es el tratamiento de primera línea al convertir la bilirrubina no conjugada en isómeros hidrosolubles (principalmente lumirrubina) eliminables por bilis y orina. En enfermedad hemolítica isoinmune con ascenso rápido cercano a umbral de exanguinotransfusión se considera inmunoglobulina IV, y si alcanza umbral o hay signos de encefalopatía aguda se realiza exanguinotransfusión.

**Descarte de distractores:**
- **A):** No se debe suspender la lactancia materna (la alimentación frecuente favorece la eliminación fecal de bilirrubina).
- **C):** Los baños de sol están contraindicados por riesgo de quemaduras, deshidratación, hipotermia y falta de eficacia controlada.
- **D):** La vitamina K previene hemorragia neonatal, no reduce bilirrubina.

### enarm_voluno_c042_r3 (diagnostico · media)

**En un lactante de 4 semanas de vida que persiste ictérico con evacuaciones blanquecinas (acolia), orina oscura (coluria), hepatomegalia y bilirrubina total de 11.4 mg/dL con bilirrubina directa de 7.8 mg/dL, ¿qué diagnóstico debe descartarse urgentemente y cuál es la cirugía oportuna antes de los 60 días de vida?**

- **A)** Síndrome de Gilbert — no requiere tratamiento.
- **B)** Ictericia asociada a lactancia materna — fototerapia simple.
- **C)** Enfermedad de Crigler-Najjar tipo I — trasplante de médula ósea.
- ✅ **D)** Atresia de vías biliares — portoenterostomía de Kasai (ideamente antes de los 45-60 días de vida para evitar cirrosis biliar temprana).

**Explicación:** Toda ictericia >2 semanas con hiperbilirrubinemia conjugada/directa (>1 mg/dL o >20 % de la total), acolia y coluria obliga a descartar atresia de vías biliares (primera causa de trasplante hepático pediátrico). El éxito del drenaje biliar con la cirugía de Kasai cae drásticamente si se opera después de los 60 días de vida.

**Descarte de distractores:**
- **A):** El síndrome de Gilbert produce hiperbilirrubinemia indirecta leve en adolescentes/adultos sin acolia.
- **B):** La ictericia por leche materna es exclusivamente a expensas de bilirrubina indirecta y sin acolia.
- **C):** Crigler-Najjar cursa con hiperbilirrubinemia indirecta severa por déficit de glucuroniltransferasa.

## 43. enarm_voluno_c043 — Neonatología · Síndrome de Dificultad Respiratoria (EMH) vs Taquipnea Transitoria (TTRN)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-137-08 Diagnóstico y Tratamiento del Síndrome de Dificultad Respiratoria en el Recién Nacido · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Recién nacido pretérmino de 30 semanas de gestación (peso 1,350 g), hijo de madre con ruptura prematura de membranas que NO recibió esquema de corticosteroides antenatales. Desde los primeros minutos de vida presenta quejido espiratorio audible, aleteo nasal, tiraje intercostal marcado, disociación toracoabdominal y retracción xifoidea (Silverman-Andersen de 7 puntos) con requerimiento progresivo de oxígeno. Radiografía de tórax: volúmenes pulmonares disminuidos, infiltrado reticular fino difuso en 'vidrio esmerilado' y broncograma aéreo periférico.

### enarm_voluno_c043_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y su mecanismo fisiopatológico primario?**

- ✅ **A)** Síndrome de dificultad respiratoria del RN (Enfermedad de Membrana Hialina) — deficiencia cuantitativa y cualitativa de surfactante pulmonar producido por neumocitos tipo II, con aumento de tensión superficial y atelectasia alveolar difusa.
- **B)** Taquipnea transitoria del recién nacido — retraso en la absorción del líquido pulmonar fetal por cesárea electiva.
- **C)** Síndrome de aspiración de meconio — obstrucción valvular e inactivación química del surfactante en RN postérmino.
- **D)** Hernia diafragmática congénita — hipoplasia pulmonar por asas intestinales en hemitórax izquierdo.

**Explicación:** Prematurez (<34 SDG sin maduración pulmonar), dificultad respiratoria progresiva desde el nacimiento y radiografía con volumen pulmonar bajo, infiltrado reticulogranular en vidrio despulido y broncograma aéreo son clásicos de SDR / Enfermedad de Membrana Hialina por déficit de surfactante (dipalmitoilfosfatidilcolina).

**Descarte de distractores:**
- **B):** La TTRN ocurre típicamente en RN de término o pretérmino tardío nacidos por cesárea sin trabajo de parto y muestra hiperinsuflación, cisuritis y congestión parahiliar con resolución en 48-72 h.
- **C):** El SAM se presenta en RN de término o postérmino con meconio espeso e hiperinsuflación con infiltrados algodonosos parcheados.
- **D):** La hernia diafragmática muestra abdomen excavado y asas con niveles hidroaéreos desplazando el mediastino.

### enarm_voluno_c043_r2 (tratamiento · media)

**¿Cuál es la estrategia terapéutica estándar actual de primera línea en este prematuro?**

- **A)** Oxígeno al 100 % por casco cefálico sin presión positiva ni surfactante.
- ✅ **B)** Estabilización temprana con CPAP nasal (5-6 cmH2O) para reclutar alvéolos y administración oportuna de surfactante exógeno intratraqueal (técnica INSURE o LISA) con meta de SpO2 de 90-94 %.
- **C)** Salbutamol nebulizado cada 20 minutos + dexametasona IV desde la primera hora.
- **D)** Furosemida IV en bolos repetidos para eliminar el líquido alveolar.

**Explicación:** El manejo moderno del SDR combina CPAP nasal temprano desde la sala de partos + administración de rescate temprano de surfactante exógeno intratraqueal (preferentemente por técnicas mínimamente invasivas como LISA o INSURE) evitando hiperoxia (meta SpO2 90-94 % para reducir retinopatía del prematuro y displasia broncopulmonar).

**Descarte de distractores:**
- **A):** El oxígeno al 100 % sin presión positiva al final de la espiración no revierte las atelectasias y produce toxicidad retiniana y pulmonar.
- **C):** Los broncodilatadores no resuelven el déficit de surfactante y la dexametasona postnatal precoz se asocia a parálisis cerebral.
- **D):** Los diuréticos no corrigen el déficit de surfactante.

### enarm_voluno_c043_r3 (prevencion · facil)

**¿Qué intervención antenatal en la madre con amenaza de parto pretérmino entre las semanas 24 y 34 reduce más eficazmente la incidencia y mortalidad de este síndrome?**

- ✅ **A)** Betametasona 12 mg IM cada 24 horas (2 dosis) o dexametasona 6 mg IM cada 12 horas (4 dosis).
- **B)** Hidrocortisona oral 20 mg dosis única.
- **C)** Surfactante intravenoso administrado a la madre.
- **D)** Ampicilina oral profiláctica durante todo el tercer trimestre.

**Explicación:** Los corticosteroides fluorados que cruzan la placenta (betametasona 12 mg IM c/24 h x 2 dosis o dexametasona 6 mg IM c/12 h x 4 dosis) entre las 24 y 34 SDG inducen maduración de neumocitos tipo II y síntesis de surfactante, reduciendo SDR, hemorragia intraventricular, enterocolitis necrosante y mortalidad neonatal.

**Descarte de distractores:**
- **B):** La hidrocortisona y la prednisona son inactivadas por la 11-beta-hidroxiesteroide deshidrogenasa placentaria y no maduran el pulmón fetal.
- **C):** El surfactante no se administra a la madre ni cruza la placenta.
- **D):** Los antibióticos no inducen maduración pulmonar fetal.

## 44. enarm_voluno_c044 — Neonatología · Tamiz Neonatal en México (Metabólico, Auditivo, Cardíaco y Oftalmológico)

**Troncal:** pedi · **Idioma:** es · **GPC:** Lineamiento Técnico de Tamiz Neonatal (CNEGSR) / GPC Hipotiroidismo Congénito · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Acude a consulta de niño sano un recién nacido de término aparentemente sano, egresado del hospital a las 24 horas de vida, para orientación sobre los tamices neonatales obligatorios en México conforme a la NOM-034-SSA2-2013 y NOM-007-SSA2-2016.

### enarm_voluno_c044_r1 (prevencion · facil)

**¿Cuál es la ventana ideal para tomar la gota de sangre del talón para el Tamiz Metabólico Neonatal y cuál es la enfermedad endocrina congénita prevenible de discapacidad intelectual más frecuentemente detectada?**

- **A)** En las primeras 6 horas de vida — diabetes mellitus neonatal.
- ✅ **B)** Entre el día 3 y el día 5 de vida (idealmente después de las 48-72 horas de haber iniciado alimentación láctea) — hipotiroidismo congénito primario (principal causa: disgenesia tiroidea).
- **C)** A los 2 meses junto con la primera vacuna hexavalente — hiperplasia suprarrenal tardía.
- **D)** Únicamente a los 15 días si el bebé presenta ictericia — enfermedad de Gaucher.

**Explicación:** El tamiz metabólico ampliado en México se toma del talón entre el 3er y 5o día de vida (tras >=48 h de vida para evitar falsos positivos por el pico fisiológico inicial de TSH y asegurar ingesta proteica para detectar fenilcetonuria/galactosemia). El hipotiroidismo congénito (TSH elevada) es la causa prevenible más frecuente de discapacidad intelectual; su causa #1 es la disgenesia tiroidea (ectopia/agenesia).

**Descarte de distractores:**
- **A):** Tomar el tamiz antes de las 24-48 horas produce falsos positivos de TSH por el pico fisiológico post-nacimiento y falsos negativos en aminoacidopatías.
- **C):** Esperar hasta los 2 meses causa daño neurológico irreversible en hipotiroidismo congénito (debe tratarse idealmente antes de los 14-15 días).
- **D):** El tamiz es universal en todo recién nacido asintomático.

### enarm_voluno_c044_r2 (estudio_inicial · media)

**¿En qué consiste y cuándo se realiza el Tamiz Cardíaco Neonatal para detección oportuna de cardiopatías congénitas críticas (conducto-dependientes)?**

- **A)** Electrocardiograma de 12 derivaciones a los 30 días de vida.
- **B)** Radiografía de tórax de rutina a las 6 horas de vida.
- ✅ **C)** Oximetría de pulso preductal (mano derecha) y postductal (cualquier pie) después de las 24 horas de vida (antes del egreso); es sospechoso si SpO2 <90 %, o 90-94 % persistente, o diferencia >=4 % entre mano derecha y pie.
- **D)** Ecocardiograma fetal solo en madres mayores de 40 años.

**Explicación:** El tamiz cardíaco neonatal se efectúa mediante oximetría de pulso comparando mano derecha (preductal) vs cualquiera de los pies (postductal) entre las 24 y 48 horas de vida (antes del alta). Un resultado positivo (SpO2 <90 % en cualquier sitio, o <95 % en ambos sitios o gradiente >=4 % confirmado en repeticiones) obliga a valoración cardiológica y ecocardiograma urgente antes del cierre del conducto arterioso.

**Descarte de distractores:**
- **A):** El ECG a los 30 días llega demasiado tarde (el conducto arterioso suele cerrarse en la primera semana causando choque cardiogénico).
- **B):** La radiografía de rutina irradia innecesariamente y tiene baja sensibilidad.
- **D):** El tamiz cardíaco es universal postnatal, no exclusivo de madres >40 años.

### enarm_voluno_c044_r3 (prevencion · media)

**Si el tamiz metabólico reporta elevación marcada de 17-hidroxiprogesterona (17-OHP) en un neonato de 10 días que acude a urgencias con vómito, deshidratación, hiponatremia de 124 mEq/L, hiperkalemia de 6.8 mEq/L e hipoglucemia, ¿qué entidad clínica presenta?**

- **A)** Fenilcetonuria clásica (deficiencia de fenilalanina hidroxilasa).
- **B)** Fibrosis quística con íleo meconial.
- **C)** Galactosemia clásica por deficiencia de GALT.
- ✅ **D)** Hiperplasia suprarrenal congénita perdedora de sal por deficiencia de 21-hidroxilasa (causa >90 % de los casos).

**Explicación:** La deficiencia de 21-hidroxilasa (>90 % de las hiperplasias suprarrenales congénitas) acumula 17-OHP y andrógenos (produciendo virilización en niñas 46,XX) y bloquea síntesis de aldosterona y cortisol, desencadenando en las primeras 2-3 semanas una crisis adrenal perdedora de sal letal con hiponatremia, hiperkalemia, acidosis e hipoglucemia (manejo: NaCl 0.9 %, dextrosa e hidrocortisona IV).

**Descarte de distractores:**
- **A):** La fenilcetonuria se tamiza con fenilalanina elevada y produce discapacidad intelectual, hipopigmentación y olor a humedad/ratón sin crisis perdedora de sal.
- **B):** La fibrosis quística se tamiza con tripsinógeno inmunorreactivo (TIR).
- **C):** La galactosemia cursa con ictericia colestásica, hepatomegalia, cataratas y sepsis por E. coli tras iniciar lactancia.

## 45. enarm_voluno_c045 — Neonatología · Sepsis Neonatal Temprana vs Tardía

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-283-12 Prevención, Diagnóstico y Tratamiento de Sepsis y Choque Séptico del Recién Nacido · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Recién nacido de 36 semanas de gestación, producto de madre con ruptura prematura de membranas de 24 horas de evolución y corioamnionitis clínica (fiebre materna de 38.6 °C y taquicardia fetal). A las 18 horas de vida el neonato desarrolla inestabilidad térmica (Temp 35.6 °C), rechazo a la vía oral, letargia, pausas de apnea, llenado capilar de 4 segundos y dificultad respiratoria leve.

### enarm_voluno_c045_r1 (diagnostico · facil)

**¿Cómo se clasifica esta sepsis neonatal según el tiempo de inicio y cuáles son los agentes etiológicos más frecuentes?**

- ✅ **A)** Sepsis neonatal TEMPRANA (<72 horas de vida, transmisión vertical) — principales agentes: Streptococcus agalactiae (Estreptococo grupo B), Escherichia coli y Listeria monocytogenes.
- **B)** Sepsis neonatal TARDÍA (>72 horas de vida) — principal agente: Staphylococcus epidermidis.
- **C)** Sepsis nosocomial por catéter — principal agente: Candida albicans.
- **D)** Infección congénita por citomegalovirus exclusiva.

**Explicación:** La sepsis neonatal temprana inicia en las primeras 72 horas de vida por transmisión vertical ascendente o en canal de parto (factores de riesgo: RPM >=18 h, corioamnionitis, prematurez, colonización por SGB). Los agentes clásicos son Estreptococo del grupo B (S. agalactiae), E. coli (muy relevante en México y en pretérmino) y Listeria monocytogenes.

**Descarte de distractores:**
- **B):** La sepsis tardía ocurre >72 horas de vida (adquirida en UCIN o comunidad) y su agente principal intrahospitalario es Staphylococcus coagulasa negativo (S. epidermidis) seguido de S. aureus y Gram negativos.
- **C):** Candida es agente de sepsis tardía en prematuros extremos con catéteres y antibióticos prolongados.
- **D):** El cuadro agudo con RPM de 24 h y corioamnionitis es sepsis bacteriana temprana, no CMV congénito.

### enarm_voluno_c045_r2 (tratamiento · facil)

**Tras tomar hemocultivo (y evaluar punción lumbar si el estado clínico lo permite), ¿cuál es el esquema antibiótico empírico intravenoso de primera elección en sepsis neonatal temprana?**

- **A)** Ceftriaxona IV en monoterapia.
- **B)** Vancomicina + meropenem en todos los casos tempranos.
- **C)** Cloranfenicol IV por 10 días.
- ✅ **D)** Ampicilina + aminoglucósido (gentamicina o amikacina) IV; sustituyendo/añadiendo cefotaxima si existe sospecha de meningitis neonatal.

**Explicación:** La combinación Ampicilina (cubre SGB y Listeria monocytogenes) + Gentamicina/Amikacina (sinergia contra SGB y cobertura de E. coli/Gram negativos) es el esquema empírico estándar de sepsis neonatal temprana. Si se sospecha meningitis se añade/emplea cefotaxima (NUNCA ceftriaxona en neonatos).

**Descarte de distractores:**
- **A):** La ceftriaxona está contraindicada en recién nacidos porque desplaza la bilirrubina de la albúmina (riesgo de kernícterus) y precipita con calcio IV (riesgo de microembolias pulmonares/renales fatales).
- **B):** Vancomicina + meropenem se reservan para sepsis tardía nosocomial o resistencia documentada.
- **C):** El cloranfenicol está contraindicado en neonatos por causar el síndrome del niño gris.

### enarm_voluno_c045_r3 (complicacion · media)

**¿Por qué está formalmente contraindicada la ceftriaxona en recién nacidos menores de 28 días?**

- **A)** Porque causa agranulocitosis en el 50 % de los neonatos.
- ✅ **B)** Porque desplaza a la bilirrubina de su unión a la albúmina (riesgo de kernícterus) y forma precipitados insolubles potencialmente fatales con soluciones que contienen calcio.
- **C)** Porque produce exclusivamente ototoxicidad irreversible.
- **D)** Porque no atraviesa la barrera hematoencefálica.

**Explicación:** La ceftriaxona tiene altísima afinidad por la albúmina desplazando a la bilirrubina libre hacia el SNC (kernícterus), y forma sales insolubles de ceftriaxona-calcio en pulmones y riñones cuando se coadministra calcio parenteral. Por ello la cefalosporina de 3a generación segura en el periodo neonatal es CEFOTAXIMA.

**Descarte de distractores:**
- **A):** La agranulocitosis no es el mecanismo de contraindicación neonatal de la ceftriaxona.
- **C):** La ototoxicidad es efecto adverso típico de los aminoglucósidos, no el candado de la ceftriaxona.
- **D):** La ceftriaxona sí penetra el LCR en niños mayores y adultos; su prohibición en <28 días es por bilirrubina y calcio.

## 46. enarm_voluno_c046 — Pediatría · Esquema Nacional de Vacunación en México (CENSIA / NOM-036)

**Troncal:** pedi · **Idioma:** es · **GPC:** Lineamientos Generales del Programa de Vacunación Universal (CENSIA) · **NOM:** NOM-036-SSA2-2012 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom, salud_publica

> Acude a consulta de control de niño sano un lactante masculino de 18 meses de edad nacido en 2025, sano, con esquema previo completo al día (BCG y Hepatitis B al nacer; Hexavalente a los 2, 4 y 6 meses; Rotavirus a los 2 y 4 meses; Neumocócica conjugada a los 2, 4 y 12 meses; primera dosis de SRP a los 12 meses). Su madre pregunta qué vacunas le corresponden hoy y también trae a su hermano recién nacido de 36 SDG con peso de 1,850 g para saber si puede recibir BCG hoy mismo.

### enarm_voluno_c046_r1 (prevencion · media)

**De acuerdo con el Esquema Nacional de Vacunación vigente del CENSIA para nacidos a partir de julio de 2020, ¿qué vacunas corresponden al lactante de 18 meses en esta visita?**

- **A)** Únicamente refuerzo de DPT y vacuna contra VPH.
- **B)** Tercera dosis de Rotavirus oral y refuerzo de BCG.
- ✅ **C)** Refuerzo de vacuna Hexavalente acelular (4a dosis) y segunda dosis de Triple Viral (SRP).
- **D)** Solo refuerzo de Neumococo y esperar hasta los 6 años para la segunda dosis de SRP.

**Explicación:** En el esquema vigente del CENSIA, a los 18 meses corresponde el refuerzo (4a dosis) de Hexavalente acelular (DPaT + VIP + Hib + HB) y la 2a dosis de Triple Viral (SRP) para todas las cohortes nacidas a partir de julio de 2020 (anteriormente se aplicaba a los 6 años).

**Descarte de distractores:**
- **A):** DPT se aplica como refuerzo a los 4 años y VPH a los 11 años / 5o grado de primaria.
- **B):** Rotavirus se completa antes de los 8 meses de edad (2 y 4 meses con RV1) y BCG es dosis única al nacer.
- **D):** La 3a dosis de neumococo se aplica a los 12 meses y la 2a dosis de SRP se adelantó a los 18 meses en las cohortes recientes.

### enarm_voluno_c046_r2 (prevencion · facil)

**Respecto al hermano recién nacido con peso actual de 1,850 g, ¿cuál es la conducta correcta para aplicar la vacuna BCG?**

- **A)** Aplicarla de inmediato por vía intramuscular en muslo izquierdo.
- **B)** Aplicar media dosis intradérmica hoy y el resto a los 2 meses.
- **C)** No aplicarla nunca por el antecedente de prematurez.
- ✅ **D)** Posponer la aplicación de BCG hasta que el recién nacido alcance un peso >=2,000 g (aplicación intradérmica en región deltoidea derecha).

**Explicación:** La vacuna BCG (bacilo vivo atenuado de Calmette-Guérin, protege contra formas graves como tuberculosis meníngea y miliar) se aplica 0.1 mL vía intradérmica en deltoides derecho únicamente cuando el recién nacido alcanza >=2,000 g de peso y está clínicamente estable.

**Descarte de distractores:**
- **A):** BCG nunca se aplica intramuscular ni en el muslo; la vía intramuscular en muslo izquierdo al nacer corresponde a Hepatitis B.
- **B):** No se fracciona la dosis de BCG.
- **C):** La prematurez no contraindica definitivamente la BCG; basta esperar a que alcance los 2,000 g.

### enarm_voluno_c046_r3 (prevencion · media)

**¿Cuál de las siguientes situaciones constituye una contraindicación ABSOLUTA para la vacuna contra Rotavirus (virus vivos atenuados)?**

- **A)** Resfriado común leve sin fiebre.
- **B)** Lactancia materna exclusiva.
- ✅ **C)** Antecedente de invaginación intestinal (intususcepción), malformación congénita gastrointestinal no corregida o inmunodeficiencia combinada grave (IDCG).
- **D)** Uso de antibióticos orales por otitis media hace 3 semanas.

**Explicación:** La vacuna contra rotavirus está absolutamente contraindicada en antecedentes de invaginación intestinal, malformaciones congénitas intestinales que predispongan a invaginación (como divertículo de Meckel no corregido) e inmunodeficiencia combinada grave, además de no aplicarse fuera de la edad límite (7 meses 29 días).

**Descarte de distractores:**
- **A):** Las infecciones respiratorias leves afebriles son una falsa contraindicación vacunal.
- **B):** La lactancia materna no contraindica ni interfiere con la vacuna oral contra rotavirus.
- **D):** El uso previo de antibióticos no contraindica la vacunación contra rotavirus.

### enarm_voluno_c046_r4 (prevencion · media)

**Si la madre estuviera embarazada de 29 semanas de gestación, ¿qué vacunas están indicadas durante el embarazo y cuál está estrictamente contraindicada?**

- ✅ **A)** Indicadas: Tdpa (en cada embarazo, preferentemente 27-36 SDG) e Influenza estacional (en cualquier trimestre); Contraindicada: Triple/Doble viral (SRP/SR) por contener virus vivos atenuados.
- **B)** Indicadas: SRP y Varicela en el tercer trimestre; Contraindicada: Influenza inactivada.
- **C)** Indicadas: BCG y Fiebre Amarilla; Contraindicada: Tdpa.
- **D)** Ninguna vacuna debe aplicarse durante el embarazo.

**Explicación:** En México el CENSIA indica Tdpa en cada embarazo a partir de la semana 20 (óptimo entre 27 y 36 SDG para transferencia transplacentaria de anticuerpos anti-pertussis al recién nacido) e Influenza inactivada en cualquier trimestre (más VSR 32-36 SDG según lineamiento vigente). Las vacunas de virus vivos atenuados (SRP, SR, varicela) están contraindicadas en el embarazo.

**Descarte de distractores:**
- **B):** SRP y varicela son virus vivos atenuados contraindicados en la gestación; influenza inactivada es altamente recomendada.
- **C):** BCG no está indicada en el embarazo y Tdpa es fundamental para prevenir tos ferina neonatal grave.
- **D):** Vacunar a la embarazada con biológicos inactivados/toxoides protege tanto a la madre como al lactante.

## 47. enarm_voluno_c047 — Pediatría · Desnutrición Grave (Kwashiorkor vs Marasmo) y Síndrome de Realimentación

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-119-08 Diagnóstico y Tratamiento de la Desnutrición en Menores de Cinco Años · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom, salud_publica

> Preescolar femenino de 2 años procedente de comunidad rural con alimentación casi exclusiva a base de atole de maíz y tortilla tras el destete hace 5 meses. Acude por irritabilidad, hiporexia, edema blando simétrico en ambos pies y piernas (fóvea ++), abdomen distendido con hepatomegalia, lesiones cutáneas descamativas hiperpigmentadas ('en pintura descascarada') y cabello quebradizo con bandas despigmentadas (signo de la bandera). Peso actual 8.6 kg (peso esperado para edad 12 kg), talla 84 cm. Albúmina sérica 1.9 g/dL.

### enarm_voluno_c047_r1 (diagnostico · facil)

**¿Cuál es la forma clínica de desnutrición grave que presenta la paciente y cuál es el criterio diagnóstico que la define automáticamente como grave según la OMS?**

- **A)** Marasmo nutricional — déficit calórico-proteico extremo con cara de anciano y ausencia de edema.
- **B)** Desnutrición leve grado I de Gómez — peso/edad entre 75 y 89 %.
- ✅ **C)** Kwashiorkor (desnutrición edematosa proteico-energética) — la presencia de edema nutricional bilateral clasifica automáticamente el cuadro como desnutrición aguda grave sin importar el peso.
- **D)** Síndrome nefrótico congénito — proteinuria masiva sin alteración dietética.

**Explicación:** El edema bilateral con hipoalbuminemia, hepatomegalia (esteatosis hepática), dermatitis en pintura descascarada y signo de la bandera en un niño con dieta rica en carbohidratos y pobre en proteínas son clásicos de Kwashiorkor. Según la OMS, el edema bilateral nutricional define por sí solo desnutrición aguda grave (al igual que P/T < -3 DE o perímetro braquial <11.5 cm).

**Descarte de distractores:**
- **A):** El marasmo cursa con emaciación severa (pérdida de grasa subcutánea y músculo), facies senil y SIN edema.
- **B):** El edema enmascara el peso real y nunca debe clasificarse como desnutrición leve.
- **D):** El cuadro cutáneo, capilar y dietético corresponde a Kwashiorkor; en el síndrome nefrótico hay proteinuria >40 mg/m2/h.

### enarm_voluno_c047_r2 (tratamiento · dificil)

**Durante la fase inicial de estabilización intrahospitalaria (primeros días) de la desnutrición aguda grave (10 pasos de la OMS), ¿qué intervención está CONTRAINDICADA inicialmente?**

- **A)** Tratar y prevenir hipoglucemia e hipotermia de inmediato.
- **B)** Iniciar alimentación cautelosa con fórmula terapéutica F-75 (75 kcal y 0.9 g de proteína/100 mL) y corregir desequilibrios electrolíticos con suplementación de potasio y magnesio.
- **C)** Administrar antibióticos empíricos de amplio espectro incluso en ausencia de fiebre franca.
- ✅ **D)** Administrar suplementación inmediata de HIERRO y cargas agresivas de líquidos IV o diuréticos para eliminar el edema.

**Explicación:** En la fase de estabilización de la desnutrición grave (OMS): 1) NO se administra hierro inicial porque favorece el crecimiento bacteriano y el estrés oxidativo por radicales libres (se inicia hasta la fase de rehabilitación, semana 2); 2) NO se dan diuréticos para el edema nutricional (causan choque hipovolémico); y 3) se evitan líquidos IV salvo choque franco (preferir ReSoMal oral).

**Descarte de distractores:**
- **A):** Prevenir/tratar hipoglucemia (<54 mg/dL) e hipotermia (<35.5 °C) son los pasos 1 y 2 obligatorios de la OMS.
- **B):** La fórmula F-75 hipoproteica/hiposódica más potasio y magnesio evita sobrecarga metabólica durante la estabilización.
- **C):** Todo niño con desnutrición grave se asume infectado aunque no monte respuesta febril y requiere antibiótico empírico.

### enarm_voluno_c047_r3 (complicacion · media)

**Si se inicia un aporte calórico excesivamente alto y rápido con carbohidratos en esta paciente desnutrida grave, ¿cuál es la alteración electrolítica sello del Síndrome de Realimentación que puede provocar insuficiencia cardíaca y muerte súbita?**

- **A)** Hipercalcemia e hipernatremia aislada.
- ✅ **B)** Hipofosfatemia severa (acompañada de hipokalemia, hipomagnesemia y deficiencia aguda de tiamina).
- **C)** Hiperfosfatemia e hiperkalemia por lisis tumoral.
- **D)** Alcalosis respiratoria compensada con fósforo normal.

**Explicación:** El aumento súbito de insulina por realimentación rápida desplaza masivamente fósforo, potasio y magnesio al espacio intracelular; la hipofosfatemia severa depleta el ATP produciendo falla cardíaca, rabdomiólisis, debilidad diafragmática y arritmias fatales.

**Descarte de distractores:**
- **A):** El síndrome de realimentación se caracteriza por descenso de electrolitos intracelulares, no hipercalcemia.
- **C):** Hiperfosfatemia e hiperkalemia corresponden al síndrome de lisis tumoral, lo opuesto a la realimentación.
- **D):** El fósforo cae drásticamente, nunca se mantiene normal.

## 48. enarm_voluno_c048 — Pediatría · Neurodesarrollo (Hitos y Prueba EDI / NOM-031)

**Troncal:** pedi · **Idioma:** es · **GPC:** Manual de Aplicación de la Prueba Evaluación del Desarrollo Infantil (EDI) / GPC Control del Niño Sano · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom, salud_publica

> Durante la consulta de vigilancia del desarrollo en un centro de salud se evalúan cuatro lactantes y preescolares sanos mediante la prueba EDI (Evaluación del Desarrollo Infantil) recomendada en México para menores de 5 años.

### enarm_voluno_c048_r1 (diagnostico · facil)

**¿Qué conjunto de hitos motores y sociales corresponde típicamente a un lactante sano de 6 MESES de edad?**

- **A)** Camina solo con buena estabilidad y dice al menos 6 palabras claras.
- **B)** Hace pinza fina dedo índice-pulgar, dice 'mamá/papá' específico y se para sin apoyo.
- **C)** Sube escaleras alternando pies y construye torres de 6 cubos.
- ✅ **D)** Se sienta brevemente con apoyo/trípode, rueda de prono a supino (y viceversa), transfiere objetos de una mano a otra y balbucea.

**Explicación:** A los 6 meses el lactante ya logró sostén cefálico completo (3-4 meses), rueda sobre sí mismo, inicia sedestación con apoyo (sin apoyo a los 7-8 meses), transfiere objetos de una mano a otra y balbucea (monosílabos/bisílabos inespecíficos).

**Descarte de distractores:**
- **A):** Caminar solo y decir varias palabras corresponde a los 12-15 meses.
- **B):** La pinza fina madura y bipedestación con apoyo/sola corresponden a los 9-12 meses.
- **C):** Subir escaleras alternando pies y torres de 6-8 cubos corresponden a los 2-3 años.

### enarm_voluno_c048_r2 (diagnostico · media)

**¿Cuál de los siguientes hallazgos constituye una BANDERA ROJA (señal de alarma) que obliga a referencia prioritaria por retraso del desarrollo?**

- **A)** Lactante de 10 meses que aún no camina solo.
- **B)** Lactante de 6 meses que todavía no dice palabras con significado específico.
- ✅ **C)** Lactante de 18 meses que no dice ninguna palabra, no señala objetos con el dedo índice para compartir interés (atención conjunta), no responde a su nombre y perdió habilidades sociales previas.
- **D)** Preescolar de 2 años que todavía no dibuja un círculo completo ni recorta con tijeras.

**Explicación:** La ausencia de palabras a los 16-18 meses, ausencia de señalamiento protodeclarativo/atención conjunta, falta de respuesta al nombre y cualquier REGRESIÓN o pérdida de habilidades a cualquier edad son banderas rojas mayores (tamizaje obligatorio para Trastorno del Espectro Autista con M-CHAT-R/F y valoración auditiva/neurológica).

**Descarte de distractores:**
- **A):** La marcha independiente normal ocurre entre los 12 y 15 meses (alarma si no camina a los 18 meses).
- **B):** Las primeras palabras específicas aparecen alrededor de los 12 meses.
- **D):** Copiar un círculo y usar tijeras son hitos de los 3 años.

### enarm_voluno_c048_r3 (diagnostico · facil)

**En la exploración neurológica del lactante, ¿a qué edad suele desaparecer normalmente el reflejo de Moro y qué indica su persistencia marcada o asimetría?**

- ✅ **A)** Desaparece hacia los 4-6 meses; su asimetría al nacimiento orienta a fractura de clavícula o lesión del plexo braquial (parálisis de Erb-Duchenne), y su persistencia >6 meses sugiere lesión del SNC.
- **B)** Desaparece al mes de vida y su ausencia al nacer es completamente normal.
- **C)** Persiste normalmente hasta los 2 años de edad.
- **D)** Desaparece hasta los 12 meses y su asimetría siempre indica displasia del desarrollo de la cadera.

**Explicación:** El reflejo de Moro (abducción y extensión de brazos seguido de aducción/abrazo ante sensación de caída) está presente desde el nacimiento y se integra/desaparece entre los 4 y 6 meses. Un Moro asimétrico neonatal es signo clásico de fractura clavicular o parálisis braquial obstétrica (C5-C6 Erb-Duchenne).

**Descarte de distractores:**
- **B):** Su ausencia bilateral al nacer indica depresión grave del SNC o lesión medular.
- **C):** La persistencia de reflejos primitivos más allá de los 6 meses interfiere con el desarrollo motor y sugiere parálisis cerebral/daño neurológico.
- **D):** La displasia de cadera se evalúa con maniobras de Barlow y Ortolani (y USG en <4-6 meses), no con reflejo de Moro.

## 49. enarm_voluno_c049 — Pediatría · Lactancia Materna, Alimentación Complementaria y Anemia Ferropénica

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-415-10 / GPC Alimentación Complementaria y Lactancia Materna · **NOM:** NOM-043-SSA2-2012 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom, salud_publica

> Lactante masculino de 14 meses acude por palidez mucocutánea progresiva e irritabilidad. Como antecedente dietético, la madre suspendió la lactancia materna a los 7 meses y desde los 8 meses le ofrece 1 litro diario de leche entera de vaca con baja ingesta de carnes rojas y leguminosas. Biometría hemática: Hb 8.4 g/dL, VCM 64 fL, HCM 21 pg, RDW (ADE) 18.5 %, plaquetas 490,000/mm3, ferritina sérica 6 ng/mL.

### enarm_voluno_c049_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y el mecanismo principal por el cual la leche entera de vaca temprana causó este cuadro?**

- **A)** Rasgo beta-talasémico — defecto genético en síntesis de cadenas beta.
- **B)** Anemia megaloblástica — exceso de ácido fólico en la leche de vaca.
- ✅ **C)** Anemia ferropénica (microcítica, hipocrómica, RDW elevado, ferritina baja y trombocitosis reactiva) — la leche entera de vaca contiene poco hierro de baja biodisponibilidad, su calcio/caseína inhibe la absorción y provoca microhemorragias intestinales ocultas en menores de 12 meses.
- **D)** Anemia hemolítica autoinmune — anticuerpos contra caseína.

**Explicación:** La leche entera de vaca está contraindicada antes de los 12 meses (y después debe limitarse a <=500 mL/día) porque es pobre en hierro biodisponible e induce microsangrado intestinal por enteropatía inducida por proteínas lácteas. El perfil típico es microcítico-hipocrómico con RDW alto, ferritina baja y trombocitosis reactiva frecuente.

**Descarte de distractores:**
- **A):** En la talasemia menor el RDW suele ser normal (<14-15 %) y la ferritina es normal o elevada.
- **B):** La anemia megaloblástica es macrocítica (VCM >100 fL), no microcítica.
- **D):** No hay signos de hemólisis ni reticulocitosis en el cuadro presentado.

### enarm_voluno_c049_r2 (tratamiento · media)

**Además de limitar la leche de vaca (<500 mL/día) y mejorar la dieta, ¿cuál es la dosis terapéutica de hierro elemental oral y cuánto tiempo debe continuarse tras normalizar la hemoglobina?**

- **A)** Hierro elemental 0.5 mg/kg/día por 15 días únicamente.
- **B)** Transfusión urgente de concentrado eritrocitario a 15 mL/kg.
- ✅ **C)** Hierro elemental 3 a 6 mg/kg/día vía oral (idealmente con vitamina C y alejado de lácteos), esperando pico reticulocitario en 7-10 días, aumento de Hb >=1 g/dL en 4 semanas y continuando 2 a 3 meses DESPUÉS de normalizar la Hb para reponer depósitos de ferritina.
- **D)** Hierro dextrán intramuscular diario durante 3 semanas.

**Explicación:** El tratamiento de elección de la anemia ferropénica pediátrica es sulfato ferroso/hierro elemental oral a 3-6 mg/kg/día (dividido en 1-2 tomas). Debe continuarse 2-3 meses posteriores a normalizar la hemoglobina (total ~3-6 meses) para rellenar los depósitos tisulares de ferritina y prevenir recaídas.

**Descarte de distractores:**
- **A):** 1-2 mg/kg/día es dosis profiláctica, no terapéutica, y 15 días es insuficiente.
- **B):** En un lactante estable con Hb 8.4 g/dL por ferropenia crónica nunca se transfunde (se reserva para descompensación hemodinámica o Hb <4-5 g/dL).
- **D):** El hierro parenteral se reserva para malabsorción grave o intolerancia oral refractaria.

### enarm_voluno_c049_r3 (prevencion · facil)

**De acuerdo con la NOM-043 y OMS/AAP, ¿cuál es la recomendación actual de lactancia materna exclusiva y el momento ideal para iniciar la alimentación complementaria (incluyendo alimentos ricos en hierro como carnes/leguminosas)?**

- **A)** Lactancia materna exclusiva los primeros 4 meses y miel de abeja natural a los 6 meses.
- ✅ **B)** Lactancia materna exclusiva durante los primeros 6 meses de vida, iniciando alimentación complementaria variada y rica en hierro a partir de los 6 meses (evitando miel de abeja en menores de 12 meses por riesgo de botulismo infantil).
- **C)** Iniciar jugo de frutas y cereal a los 3 meses y retrasar huevo/pescado hasta los 3 años.
- **D)** Suspender obligatoriamente la lactancia materna al cumplir 12 meses.

**Explicación:** La OMS y la NOM-043 recomiendan lactancia materna exclusiva los primeros 6 meses y complementaria a partir de los 6 meses (introduciendo tempranamente carnes, leguminosas, verduras, frutas y potenciales alérgenos sin retrasos innecesarios), manteniendo la lactancia hasta los 2 años o más. La miel de abeja está estrictamente prohibida en <1 año por esporas de Clostridium botulinum.

**Descarte de distractores:**
- **A):** La lactancia exclusiva es hasta los 6 meses y la miel de abeja está prohibida en menores de 12 meses.
- **C):** Los jugos no se recomiendan en menores de 1 año y retrasar alérgenos hasta los 3 años aumenta el riesgo de alergia alimentaria.
- **D):** La lactancia materna se recomienda continuar hasta los 2 años o más junto con sólidos.

## 50. enarm_voluno_c050 — Pediatría · Estenosis Hipertrófica del Píloro y Raquitismo Carencial

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-330-10 Diagnóstico y Tratamiento de la Estenosis Hipertrófica Congénita de Píloro · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom, salud_publica

> Lactante masculino de 4 semanas de vida, primogénito de término, con antecedente de exposición neonatal a eritromicina oral, acude por vómitos de contenido gástrico NO biliosos, postprandiales inmediatos y 'en proyectil' desde hace 7 días; inmediatamente después de vomitar el bebé llora hambriento buscando nuevamente alimento. A la exploración se observa pérdida de peso, ondas peristálticas gástricas visibles y a la palpación profunda en cuadrante superior derecho se identifica una masa firme móvil de ~2 cm ('oliva pilórica').

### enarm_voluno_c050_r1 (diagnostico · facil)

**¿Cuál es el trastorno ácido-base y electrolítico clásico que se espera encontrar en la gasometría y electrolitos de este lactante?**

- **A)** Acidosis metabólica hiperclorémica con hiperkalemia.
- **B)** Acidosis respiratoria crónica compensada.
- ✅ **C)** Alcalosis metabólica hipoclorémica e hipokalémica (con aciduria paradójica en casos evolucionados).
- **D)** Alcalosis respiratoria con hipernatremia extrema.

**Explicación:** Los vómitos gástricos persistentes de contenido no bilioso ocasionan pérdida masiva de HCl (hidrogeniones y cloro) y contracción de volumen que activa la aldosterona, produciendo pérdida renal de K+ e H+: alcalosis metabólica hipoclorémica e hipokalémica.

**Descarte de distractores:**
- **A):** La acidosis metabólica hiperclorémica ocurre en pérdidas intestinales bajas (diarrea con pérdida de bicarbonato), no en vómito gástrico pilórico.
- **B):** El trastorno primario es metabólico por pérdida de ácido clorhídrico gástrico, no respiratorio.
- **D):** No hay hiperventilación primaria ni alcalosis respiratoria.

### enarm_voluno_c050_r2 (estudio_inicial · media)

**¿Cuál es el estudio diagnóstico de primera elección y cuáles son los criterios ecográficos diagnósticos de estenosis hipertrófica del píloro?**

- **A)** Serie esofagogastroduodenal con bario como primera opción obligatoria.
- **B)** Tomografía abdominal contrastada.
- **C)** Radiografía simple de abdomen buscando signo de la doble burbuja.
- ✅ **D)** Ultrasonido abdominal (sensibilidad y especificidad >95 %): grosor de la capa muscular pilórica >=3-4 mm y longitud del canal pilórico >=15-17 mm.

**Explicación:** El ultrasonido abdominal es el estudio confirmatorio de elección (no irradia y evalúa en tiempo real el paso gástrico); los criterios clásicos son grosor muscular >=3 mm (3-4 mm), longitud del canal >=15-17 mm y diámetro pilórico >=14 mm.

**Descarte de distractores:**
- **A):** La serie esofagogastroduodenal ('signo de la cuerda') solo se usa si el ultrasonido es no concluyente o se sospecha reflujo/malrotación.
- **B):** La TC irradia innecesariamente al lactante y no es estudio de primera línea.
- **C):** El signo de la doble burbuja corresponde a atresia duodenal (asociada a síndrome de Down y vómito BILIOSO desde el día 1).

### enarm_voluno_c050_r3 (tratamiento · media)

**Confirmado el diagnóstico por ultrasonido, ¿cuál es la secuencia terapéutica correcta?**

- **A)** Llevar al quirófano de urgencia inmediata en la primera hora antes de corregir los electrolitos.
- ✅ **B)** La estenosis hipertrófica del píloro es una urgencia MÉDICA, no quirúrgica inmediata: primero corregir deshidratación, hipocloremia, hipokalemia y alcalosis metabólica con soluciones IV (hasta Cl- >100 y HCO3 <28-30) y después realizar piloromiotomía extramucosa de Ramstedt.
- **C)** Manejo conservador definitivo con metoclopramida oral por 6 meses.
- **D)** Gastrostomía definitiva y alimentación parenteral por 1 año.

**Explicación:** Nunca se opera una estenosis hipertrófica del píloro sin haber corregido primero la deshidratación y la alcalosis metabólica hipoclorémica/hipokalémica (riesgo de apnea postoperatoria y arritmias). Una vez estabilizado en 24-48 h, el tratamiento definitivo curativo es la piloromiotomía longitudinal extramucosa de Fredet-Ramstedt.

**Descarte de distractores:**
- **A):** Operar con alcalosis metabólica e hipokalemia no corregidas conlleva alto riesgo anestésico y depresión respiratoria postoperatoria.
- **C):** Los procinéticos no resuelven la hipertrofia muscular pilórica.
- **D):** La piloromiotomía de Ramstedt es resolutiva y permite reiniciar vía oral pocas horas después.

## 51. enarm_voluno_c051 — Pediatría · Laringotraqueítis Aguda (Crup / Westley) vs Epiglotitis Aguda

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-258-10 Diagnóstico y Manejo de la Laringotraqueítis Aguda en Pacientes Mayores de 3 Meses · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Preescolar masculino de 2 años acude a urgencias a las 2:00 AM tras 2 días de rinorrea y febrícula (37.9 °C); desde hace 3 horas presenta tos metálica 'perruna' (traqueal), disfonía marcada y estridor inspiratorio audible en reposo con tiraje intercostal moderado. SpO2 94 %, alerta y sin sialorrea ni aspecto tóxico. Puntaje en la escala de Westley: 5 puntos (moderado).

### enarm_voluno_c051_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico clínico y el agente etiológico más frecuente?**

- **A)** Epiglotitis aguda — Haemophilus influenzae tipo b.
- **B)** Cuerpo extraño bronquial — aspiración de semilla.
- ✅ **C)** Laringotraqueítis aguda (Crup viral) — virus Parainfluenza tipos 1 y 3.
- **D)** Bronquiolitis obliterante — Adenovirus serotipo 7.

**Explicación:** La tríada clásica de tos perruna/metálica, disfonía y estridor inspiratorio de inicio nocturno precedido de pródromo catarral en niños de 6 meses a 3 años define laringotraqueítis aguda (crup), causada en ~75 % de los casos por virus Parainfluenza (principalmente tipo 1).

**Descarte de distractores:**
- **A):** La epiglotitis tiene inicio súbito fulminante con fiebre alta, aspecto tóxico, disfagia, sialorrea y posición en trípode, SIN tos perruna.
- **B):** La aspiración de cuerpo extraño tiene inicio súbito durante la ingesta/juego sin pródromo viral y suele dar sibilancias o hipoventilación unilateral.
- **D):** La bronquiolitis afecta vías respiratorias inferiores con sibilancias y crepitantes finos, no estridor inspiratorio ni tos metálica.

### enarm_voluno_c051_r2 (tratamiento · media)

**Con un cuadro moderado (estridor en reposo y tiraje, Westley 5), ¿cuál es el tratamiento farmacológico de primera elección según la GPC mexicana?**

- **A)** Amoxicilina/clavulanato oral + salbutamol nebulizado.
- **B)** Observación únicamente con vapor caliente en baño cerrado.
- **C)** Intubación orotraqueal inmediata antes de administrar medicamentos.
- ✅ **D)** Dexametasona dosis única (0.6 mg/kg vía oral o IM/IV) MÁS adrenalina (epinefrina) nebulizada (racémica o L-adrenalina), manteniendo observación mínimo 3-4 horas tras la nebulización por riesgo de efecto rebote.

**Explicación:** La dexametasona (0.6 mg/kg dosis única; alternativa budesonida nebulizada) es el pilar en TODOS los grados de crup (leve, moderado y grave). En crup moderado-grave con estridor en reposo y dificultad respiratoria se añade epinefrina nebulizada (efecto vasoconstrictor rápido que dura ~2 h, por lo que debe observarse al niño 3-4 h para descartar rebote).

**Descarte de distractores:**
- **A):** El crup es de etiología viral (no requiere antibióticos) y el salbutamol no actúa sobre el edema subglótico.
- **B):** El aire humidificado/vapor no ha demostrado eficacia clínica superior al manejo farmacológico y puede causar quemaduras.
- **C):** La intubación solo se indica en falla respiratoria inminente o falta de respuesta a adrenalina y dexametasona.

### enarm_voluno_c051_r3 (tratamiento · media)

**Si en cambio llegara un niño de 4 años no vacunado con fiebre de 39.8 °C de inicio brusco, aspecto tóxico, voz apagada en 'papa caliente', babeo constante (sialorrea) y postura en trípode con cuello hiperextendido (sospecha de epiglotitis aguda), ¿cuál es la regla de oro de manejo inicial?**

- **A)** Deprimir la lengua enérgicamente con abatelenguas para confirmar el edema de la epiglotis antes de llamar a anestesia.
- **B)** Tomar primero radiografía lateral de cuello buscando el signo del pulgar dejando al niño solo en rayos X.
- ✅ **C)** NO explorar la cavidad oral con abatelenguas ni agitar al niño (mantenerlo en brazos de los padres con oxígeno no invasivo) y asegurar la vía aérea en quirófano con equipo experto (anestesia/ORL) antes de iniciar ceftriaxona/cefotaxima IV.
- **D)** Administrar dexametasona oral forzada y enviarlo a domicilio.

**Explicación:** En sospecha clínica de epiglotitis aguda la prioridad absoluta es asegurar la vía aérea de forma controlada (quirófano/UCI con intubación bajo sedación inhalatoria sin relajante). Explorar la faringe con abatelenguas o agitar al paciente puede desencadenar laringoespasmo agudo y obstrucción total letal.

**Descarte de distractores:**
- **A):** Explorar la garganta con abatelenguas está estrictamente contraindicado por riesgo de paro respiratorio súbito.
- **B):** Nunca se retrasa el control de vía aérea ni se traslada a un paciente inestable a radiología solo para ver el 'signo del pulgar'.
- **D):** La epiglotitis es una emergencia vital bacteriana que nunca se maneja de forma ambulatoria.

## 52. enarm_voluno_c052 — Pediatría · Bronquiolitis Aguda (VSR) y Tos Ferina (Bordetella pertussis)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-032-08 Diagnóstico y Tratamiento de Bronquiolitis Aguda en Niñas/Niños / GPC Tos Ferina · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Lactante masculino de 4 meses previamente sano acude en enero por 3 días de rinorrea hialina y tos, agregándose hoy taquipnea (FR 58 rpm), tiraje subcostal, aleteo nasal leve y dificultad para alimentarse. Temp 37.6 °C, SpO2 90 % al aire ambiente. A la auscultación pulmonar se escuchan sibilancias espiratorias diseminadas y estertores crepitantes finos bilaterales (primer episodio en su vida).

### enarm_voluno_c052_r1 (tratamiento · media)

**Con el diagnóstico clínico de bronquiolitis aguda (agente principal: Virus Sincitial Respiratorio), ¿cuál es el tratamiento basado en evidencia recomendado por la GPC y AAP?**

- **A)** Salbutamol nebulizado programado cada 4 horas + prednisona oral 2 mg/kg/día por 5 días.
- **B)** Amoxicilina/clavulanato + fisioterapia torácica de percusión vigorosa.
- ✅ **C)** Medidas de soporte exclusivamente: aspiración suave de secreciones nasales con solución salina, hidratación adecuada (tomas fraccionadas o sonda/IV si fatiga) y oxígeno suplementario húmedo para mantener SpO2 >=90-92 %.
- **D)** Ribavirina inhalada de rutina y montelukast oral.

**Explicación:** La bronquiolitis es un diagnóstico clínico en menores de 2 años (primer episodio de sibilancias tras pródromo viral, causado principalmente por VSR). El manejo es estrictamente de SOPORTE: permeabilidad nasal, hidratación y oxígeno cuando SpO2 <90-92 %. NO se recomiendan de rutina broncodilatadores (salbutamol), corticosteroides sistémicos/inhalados, antibióticos ni radiografía de tórax.

**Descarte de distractores:**
- **A):** Tanto salbutamol como corticosteroides han demostrado no reducir hospitalizaciones ni estancia en bronquiolitis aguda típica.
- **B):** Los antibióticos no están indicados sin coinfección bacteriana y la fisioterapia torácica vigorosa no aporta beneficio e incrementa el distrés.
- **D):** Ribavirina y montelukast no están indicados en bronquiolitis aguda en lactantes inmunocompetentes.

### enarm_voluno_c052_r2 (prevencion · media)

**¿Qué pacientes pediátricos de alto riesgo tienen indicación de inmunoprofilaxis pasiva contra Virus Sincitial Respiratorio (anticuerpo monoclonal palivizumab o nirsevimab según disponibilidad)?**

- ✅ **A)** Prematuros extremos (<29-32 SDG), lactantes con displasia broncopulmonar que requieren oxígeno y cardiopatías congénitas hemodinámicamente significativas.
- **B)** Únicamente escolares mayores de 6 años con rinitis alérgica.
- **C)** Todos los recién nacidos de término sanos mediante 5 dosis mensuales de palivizumab.
- **D)** Solamente niños con antecedente de fractura de clavícula al nacer.

**Explicación:** La profilaxis con palivizumab (mensual durante temporada de VSR, hasta 5 dosis) se dirige a grupos de alto riesgo de bronquiolitis grave: prematuros <29 SDG (o <32 SDG con displasia broncopulmonar) y lactantes <1 año con cardiopatía congénita hemodinámicamente significativa (y actualmente existen opciones de acción prolongada como nirsevimab y vacuna materna 32-36 SDG).

**Descarte de distractores:**
- **B):** La bronquiolitis grave afecta a lactantes pequeños, no a escolares con rinitis alérgica.
- **C):** Palivizumab no se indica de forma universal en neonatos sanos de término por su alto costo y perfil riesgo/beneficio.
- **D):** La fractura de clavícula neonatal no predispone a infección grave por VSR.

### enarm_voluno_c052_r3 (tratamiento · media)

**En un lactante de 3 meses sin esquema de vacunación que presenta accesos paroxísticos de tos en quintas seguidos de estridor inspiratorio ('gallo'), rubicundez/cianosis facial y vómito postusígeno, con biometría hemática mostrando 38,000 leucocitos/mm3 con 82 % de linfocitos (reacción leucemoide linfocítica), ¿cuál es el diagnóstico y tratamiento de primera elección?**

- **A)** Neumonía atípica por Mycoplasma — doxiciclina por 14 días.
- **B)** Leucemia linfoblástica aguda — iniciar quimioterapia de inducción de inmediato.
- **C)** Asma del lactante — budesonida inhalada.
- ✅ **D)** Tos ferina (Bordetella pertussis) — hospitalización (por riesgo de apneas en <6 meses), aislamiento por gotas y macrólido de elección (azitromicina por 5 días; alternativa claritromicina/eritromicina) más quimioprofilaxis a contactos estrechos.

**Explicación:** La tos paroxística cianozante/emetizante con estridor inspiratorio y marcada linfocitosis absoluta en un lactante no vacunado es patognomónica de tos ferina (B. pertussis). El tratamiento de elección es azitromicina (preferida en <1-6 meses por menor riesgo de estenosis pilórica frente a eritromicina) junto con profilaxis a todos los contactos domiciliarios.

**Descarte de distractores:**
- **A):** Mycoplasma es propio de escolares/adolescentes y no produce tos en quintas con linfocitosis masiva en un lactante de 3 meses.
- **B):** La linfocitosis marcada en tos ferina es una reacción leucemoide inducida por la toxina pertussis, no una leucemia (sin blastos ni citopenias).
- **C):** El cuadro clínico y la linfocitosis extrema corresponden a tos ferina infecciosa, no a asma.

## 53. enarm_voluno_c053 — Pediatría · Gastroenteritis Aguda (GEPI), Planes OMS (A/B/C) y Síndrome Urémico Hemolítico

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS-156-08 Prevención, Diagnóstico y Tratamiento de la Diarrea Aguda en Niños de 2 Meses a 5 Años · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Lactante femenino de 15 meses, peso 10 kg, acude a urgencias por 48 horas de evacuaciones líquidas abundantes sin sangre (8 al día) y 3 vómitos. A la exploración se encuentra inquieta e irritable, bebe líquidos ávidamente con sed intensa, ojos moderadamente hundidos, mucosas secas, lágrimas escasas, signo del pliegue cutáneo que regresa lentamente (<2 segundos) y llenado capilar de 2 segundos.

### enarm_voluno_c053_r1 (tratamiento · facil)

**¿Qué grado de deshidratación presenta la paciente y cuál es el Plan de Hidratación de la OMS indicado?**

- **A)** Sin deshidratación — Plan A domiciliario.
- **B)** Deshidratación grave con estado de choque — Plan C intravenoso inmediato.
- ✅ **C)** Deshidratación moderada (algún grado de deshidratación) — Plan B: administrar Vida Suero Oral (VSO) de baja osmolaridad a dosis de 50–100 mL/kg en 4 horas (NOM-031-SSA2-1999 numeral 7.2.6.2.1; guía OMS 75 mL/kg; total 500–1,000 mL para 10 kg en tomas cada 30 min) bajo supervisión médica.
- **D)** Deshidratación hipernatrémica — restricción total de líquidos orales por 24 horas.

**Explicación:** Inquietud/irritabilidad, sed ávida, ojos hundidos y retorno lento del pliegue cutáneo (<2 s) corresponden a deshidratación leve-moderada (Plan B NOM-031/OMS). Se rehidrata por vía oral en la unidad de salud con Vida Suero Oral a 50–100 mL/kg en 4 horas (NOM-031-SSA2-1999 numeral 7.2.6.2.1; guía OMS 75 mL/kg; en esta paciente de 10 kg: 500–1,000 mL en 4 horas) y se reevalúa al término.

**Descarte de distractores:**
- **A):** El Plan A es para niños SIN signos de deshidratación (alerta, bebe normal, ojos y pliegue normales).
- **B):** El Plan C se reserva para deshidratación grave o choque (letargia/inconsciencia, incapacidad para beber, ojos muy hundidos, pliegue >2 s, llenado capilar >3 s).
- **D):** No debe suspenderse la hidratación oral en deshidratación moderada.

### enarm_voluno_c053_r2 (tratamiento · media)

**¿Cuál es la osmolaridad total y concentración de sodio de la fórmula vigente de Vida Suero Oral (VSO) de baja osmolaridad de la OMS/México, y qué micronutriente adyuvante reduce la duración y recurrencia de la diarrea?**

- **A)** Osmolaridad 311 mOsm/L y Na+ 90 mEq/L — suplementación con hierro.
- ✅ **B)** Osmolaridad 245 mOsm/L (Na+ 75 mEq/L, glucosa 75 mmol/L, K+ 20 mEq/L, Cl- 65 mEq/L, citrato 10 mmol/L) — suplementación con ZINC oral (10 mg/día en <6 meses; 20 mg/día en >=6 meses) por 10-14 días.
- **C)** Osmolaridad 150 mOsm/L y Na+ 30 mEq/L — suplementación con calcio.
- **D)** Bebida deportiva isotónica comercial — suplementación con loperamida.

**Explicación:** La fórmula actual de VSO de osmolaridad reducida (245 mOsm/L; Na+ 75 y glucosa 75 mmol/L) disminuye vómitos, volumen fecal y necesidad de terapia IV respecto a la fórmula antigua de 311 mOsm/L. El zinc oral por 10-14 días acorta la duración y severidad del episodio y previene nuevos episodios en los siguientes 2-3 meses.

**Descarte de distractores:**
- **A):** 311 mOsm/L y 90 mEq/L de sodio corresponden a la fórmula antigua ya sustituida; el hierro no trata diarrea aguda.
- **C):** 150 mOsm/L y 30 mEq/L no corresponden a VSO (riesgo de hiponatremia).
- **D):** Las bebidas deportivas tienen exceso de azúcar y poco sodio, y la loperamida está contraindicada en niños por riesgo de íleo paralítico y depresión del SNC.

### enarm_voluno_c053_r3 (tratamiento · media)

**Si la paciente evolucionara a deshidratación GRAVE con estado de choque (letárgica, no bebe, llenado capilar 4 segundos, pliegue >2 segundos), ¿cuál es el esquema correcto del Plan C (solución Hartmann o NaCl 0.9 % IV) en un niño >=1 año (NOM-031 / OMS)?**

- **A)** Solución glucosada al 5 % a 10 mL/kg en 6 horas.
- ✅ **B)** 30 mL/kg en 30 minutos (1a fase rápida) seguido de 70 mL/kg en 2.5 horas (total 100 mL/kg en 3 horas); o esquema NOM-031 clásico: 50 mL/kg en 1a hora, 25 mL/kg en 2a hora y 25 mL/kg en 3a hora.
- **C)** 100 mL/kg en bolo único en 10 minutos.
- **D)** Mantener únicamente vía oral forzada con jeringa.

**Explicación:** En niños >=1 año en Plan C se administran 100 mL/kg de cristaloide isotónico (Hartmann/salina 0.9 %) en 3 horas (OMS: 30 mL/kg en 30 min + 70 mL/kg en 2.5 h; NOM-031 clásica: 50-25-25 mL/kg en horas 1, 2 y 3). En <1 año se espacia a 6 horas (30 mL/kg en 1 h + 70 mL/kg en 5 h).

**Descarte de distractores:**
- **A):** Las soluciones glucosadas hipotónicas no expanden el espacio intravascular y causan hiponatremia grave en choque.
- **C):** Infundir 100 mL/kg en 10 minutos provoca sobrecarga cardíaca y edema agudo pulmonar.
- **D):** Un paciente letárgico en choque no puede proteger la vía aérea para rehidratación oral y requiere líquidos IV/IO inmediatos.

### enarm_voluno_c053_r4 (complicacion · dificil)

**Un niño de 3 años presenta diarrea mucosanguinolenta afebril tras comer carne molida mal cocida; 5 días después desarrolla palidez súbita, petequias y oliguria. Laboratorios: Hb 7.2 g/dL con esquistocitos en frotis (Coombs negativo), plaquetas 42,000/mm3 y creatinina 2.8 mg/dL. ¿Cuál es el diagnóstico y qué fármacos están CONTRAINDICADOS en la fase diarreica por aumentar este riesgo?**

- **A)** Púrpura trombocitopénica inmune — contraindicada la inmunoglobulina IV.
- **B)** Síndrome de Henoch-Schönlein — contraindicada la hidratación oral.
- ✅ **C)** Síndrome Urémico Hemolítico (SUH) secundario a Escherichia coli productora de toxina Shiga (O157:H7) — están contraindicados los ANTIBIÓTICOS y antidiarreicos en la fase diarreica porque lisan la bacteria y aumentan la liberación de toxina Shiga.
- **D)** Sepsis por Shigella dysenteriae — iniciar loperamida + cefalexina.

**Explicación:** La tríada de anemia hemolítica microangiopática (esquistocitos, Coombs negativo), trombocitopenia y lesión renal aguda tras diarrea sanguinolenta define Síndrome Urémico Hemolítico (SUH), cuya causa #1 en pediatría es E. coli enterohemorrágica O157:H7 (toxina Shiga). Dar antibióticos o antimotilidad durante la diarrea por STEC aumenta la liberación de toxina y multiplica el riesgo de SUH.

**Descarte de distractores:**
- **A):** La PTI produce trombocitopenia aislada sin anemia hemolítica con esquistocitos ni lesión renal aguda.
- **B):** La vasculitis por IgA (Henoch-Schönlein) cursa con púrpura palpable en glúteos/piernas, artralgias, dolor abdominal y plaquetas normales o elevadas.
- **D):** La loperamida está contraindicada en toda disentería pediátrica y el cuadro clásico afebril con carne mal cocida corresponde a E. coli O157:H7.

## 54. enarm_voluno_c054 — Pediatría · Enfermedades Exantemáticas I (Sarampión, Rubéola y Exantema Súbito)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS-109-08 Prevención, Diagnóstico y Tratamiento del Paciente Pediátrico con Sarampión / Exantemáticas · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Preescolar masculino de 4 años sin esquema de vacunación acude por 4 días de fiebre elevada (39.7 °C), tos seca intensa, coriza abundante y conjuntivitis bilateral con fotofobia. Hoy inició con un exantema maculopapular eritematoso confluente que comenzó detrás de las orejas y línea de implantación del cabello extendiéndose en sentido cefalocaudal. En la mucosa yugal frente al segundo molar superior se observan pápulas blanquecinas pequeñas sobre base eritematosa.

### enarm_voluno_c054_r1 (diagnostico · facil)

**¿Qué signo patognomónico se describe en la mucosa oral y cuál es el diagnóstico?**

- **A)** Manchas de Forchheimer — Rubéola.
- **B)** Manchas de Nagayama — Exantema súbito.
- ✅ **C)** Manchas de Koplik — Sarampión (Paramyxovirus, Morbillivirus).
- **D)** Vesículas en paladar posterior — Herpangina por Coxsackie A.

**Explicación:** Fiebre alta + las 3 Cs (Conjuntivitis, Coriza, Tos/Cough) + exantema maculopapular cefalocaudal confluente que inicia retroauricular + manchas de Koplik (enantema blanquecino-azulado frente al 2o molar superior) son patognomónicos de Sarampión (notificación epidemiológica inmediata obligatoria según NOM-017).

**Descarte de distractores:**
- **A):** Las manchas de Forchheimer son petequias en paladar blando asociadas a rubéola (que cursa con fiebre baja y adenopatías retroauriculares/suboccipitales dolorosas).
- **B):** Las manchas de Nagayama aparecen en la úvula/paladar blando en el exantema súbito (roséola).
- **D):** La herpangina produce úlceras dolorosas en pilares amigdalinos posteriores sin exantema cefalocaudal ni 3 Cs.

### enarm_voluno_c054_r2 (tratamiento · media)

**Además de aislamiento respiratorio aéreo, notificación epidemiológica inmediata y medidas de soporte, ¿qué suplemento específico ha demostrado reducir la mortalidad, ceguera y complicaciones en niños con sarampión?**

- **A)** Aciclovir IV durante 10 días.
- **B)** Ácido acetilsalicílico para control estricto de la fiebre.
- ✅ **C)** Vitamina A vía oral en 2 dosis (día 1 y día 2: 200,000 UI en >=12 meses; 100,000 UI en 6-11 meses; 50,000 UI en <6 meses).
- **D)** Dexametasona intramuscular en dosis única.

**Explicación:** La OMS y la GPC recomiendan administrar Vitamina A oral (2 dosis separadas por 24 horas: 200,000 UI en >=1 año) a TODOS los niños diagnosticados con sarampión, porque la infección depleta reservas hepáticas de vitamina A y su reposición reduce significativamente mortalidad, neumonía grave y xeroftalmía/ceguera.

**Descarte de distractores:**
- **A):** El aciclovir no tiene actividad contra el virus del sarampión (es para herpesvirus como varicela/VHS).
- **B):** El AAS está contraindicado en infecciones virales febriles pediátricas por riesgo de síndrome de Reye.
- **D):** Los corticosteroides sistémicos no están indicados en sarampión y pueden empeorar la inmunosupresión transitoria.

### enarm_voluno_c054_r3 (diagnostico · facil)

**A diferencia del sarampión, un lactante de 11 meses presenta 3 días de fiebre elevada (39.8 °C) con excelente estado general; al 4o día la fiebre DESAPARECE SÚBITAMENTE y al mismo tiempo brota un exantema maculopapular rosado en tronco que respeta cara. ¿Cuál es el diagnóstico y su agente causal?**

- **A)** Eritema infeccioso (5a enfermedad) — Parvovirus B19.
- **B)** Varicela — Virus varicela-zóster.
- **C)** Rubéola postnatal — Togavirus.
- ✅ **D)** Exantema súbito (Roséola infantil / 6a enfermedad) — Virus del Herpes Humano tipo 6 (VHH-6).

**Explicación:** Fiebre alta 3-5 días en lactante de 6-24 meses con buen estado general que cae bruscamente (en crisis) dando paso al brote de exantema maculopapular rosado en tronco es el sello clásico del Exantema Súbito / Roséola infantil por VHH-6 (causa frecuente de crisis convulsivas febriles).

**Descarte de distractores:**
- **A):** El eritema infeccioso por Parvovirus B19 produce 'signo de la mejilla abofeteada' seguido de exantema reticular en encaje en extremidades.
- **B):** La varicela presenta lesiones polimorfas en 'cielo estrellado' (máculas, pápulas, vesículas en gota de rocío y costras simultáneas).
- **C):** En la rubéola la fiebre es leve y coincide con el exantema cefalocaudal y linfadenopatía retroauricular.

## 55. enarm_voluno_c055 — Pediatría · Enfermedad de Kawasaki y Escarlatina

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-395-10 Diagnóstico y Tratamiento de la Enfermedad de Kawasaki / GPC Escarlatina · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Preescolar masculino de 3 años acude por fiebre persistente de 39.2 °C desde hace 6 días que no responde a amoxicilina. A la exploración destaca hiperemia conjuntival bilateral NO exudativa (sin secreción), labios fisurados eritematosos con lengua en fresa, exantema polimorfo en tronco, eritema y edema indurado en palmas y plantas, y una adenopatía cervical anterior izquierda única de 2 cm. Laboratorios: leucocitos 18,400/mm3, PCR 112 mg/L, VSG 88 mm/h, plaquetas 580,000/mm3.

### enarm_voluno_c055_r1 (diagnostico · facil)

**Cumpliendo fiebre >=5 días y los 5 criterios clínicos principales, ¿cuál es el diagnóstico y la complicación cardiovascular más temida que debe buscarse por ecocardiograma?**

- **A)** Escarlatina complicada — fiebre reumática aguda.
- **B)** Síndrome de Stevens-Johnson — estenosis traqueal.
- ✅ **C)** Enfermedad de Kawasaki (vasculitis sistémica de medianos vasos) — aneurismas de las arterias coronarias (causa #1 de cardiopatía adquirida infantil en países desarrollados).
- **D)** Mononucleosis infecciosa — ruptura esplénica espontánea.

**Explicación:** La Enfermedad de Kawasaki se diagnostica clínicamente con fiebre >=5 días + al menos 4 de 5 criterios (conjuntivitis bilateral no purulenta, cambios orales/lengua en fresa, exantema polimorfo, cambios en extremidades/edema-descamación periungueal y adenopatía cervical >=1.5 cm usualmente unilateral). Su complicación cardinal son los aneurismas coronarios (hasta 25 % sin tratamiento; <5 % con tratamiento oportuno).

**Descarte de distractores:**
- **A):** La escarlatina responde en 24-48 h a penicilina/amoxicilina, tiene exantema en 'papel de lija' con líneas de Pastia y triángulo de Filatov, y NO produce conjuntivitis bilateral.
- **B):** El SJS presenta necrosis epidérmica, signo de Nikolsky y afección exudativa severa de mucosas.
- **D):** La mononucleosis cursa con faringitis exudativa, hepatoesplenomegalia y linfocitos atípicos sin conjuntivitis no purulenta ni edema palmoplantar.

### enarm_voluno_c055_r2 (tratamiento · media)

**¿Cuál es el tratamiento de primera elección que debe iniciarse idealmente dentro de los primeros 10 días del inicio de la fiebre para prevenir aneurismas coronarios?**

- **A)** Penicilina G benzatínica dosis única IM.
- ✅ **B)** Inmunoglobulina intravenosa (IGIV) 2 g/kg en infusión única (8-12 h) MÁS Ácido Acetilsalicílico (AAS) a dosis antiinflamatoria inicialmente y luego dosis antiagregante (3-5 mg/kg/día) durante 6-8 semanas (una de las pocas indicaciones pediátricas de AAS).
- **C)** Prednisona oral en monoterapia sin inmunoglobulina.
- **D)** Vancomicina + clindamicina IV por 14 días.

**Explicación:** El estándar de oro terapéutico en Kawasaki es IGIV 2 g/kg dosis única IV + AAS (una excepción clásica al veto pediátrico de AAS; se reduce a dosis antiagregante 3-5 mg/kg/día tras 48-72 h afebril y se mantiene 6-8 semanas si el ecocardiograma es normal). Debe posponerse vacunación con virus vivos (SRP/varicela) 11 meses tras recibir IGIV.

**Descarte de distractores:**
- **A):** La penicilina trata escarlatina (S. pyogenes), no tiene efecto en Kawasaki.
- **C):** Los corticosteroides solos no sustituyen a la IGIV (se añaden solo en casos de alto riesgo o refractarios a IGIV).
- **D):** Los antibióticos no modifican la vasculitis de Kawasaki.

### enarm_voluno_c055_r3 (diagnostico · facil)

**En contraste, un escolar de 7 años acude por 2 días de fiebre, odinofagia con exudado amigdalino, exantema micropapular áspero al tacto ('piel de lija') que acentúa en pliegues antecubitales (líneas de Pastia) y palidez peribucal (triángulo de Filatov). ¿Cuál es el agente etiológico y el tratamiento de primera elección?**

- ✅ **A)** Streptococcus pyogenes (EBHGA productor de toxina eritrogénica) — Penicilina V oral / Amoxicilina por 10 días o Penicilina G benzatínica IM dosis única.
- **B)** Staphylococcus aureus — dicloxacilina tópica.
- **C)** Parvovirus B19 — tratamiento exclusivamente sintomático.
- **D)** Virus de Epstein-Barr — amoxicilina por 10 días.

**Explicación:** La escarlatina es causada por cepas de S. pyogenes (estreptococo beta-hemolítico grupo A) productoras de exotoxina pirogénica; presenta exantema en papel de lija, líneas de Pastia, facies de Filatov y lengua en fresa. El tratamiento de elección es penicilina o amoxicilina por 10 días (o penicilina benzatínica IM) para erradicar el agente y prevenir fiebre reumática.

**Descarte de distractores:**
- **B):** S. aureus causa síndrome de piel escaldada estafilocócica (exfoliatina) o síndrome de choque tóxico, no escarlatina clásica con exudado amigdalino.
- **C):** Parvovirus B19 produce eritema infeccioso sin exudado amigdalino ni líneas de Pastia.
- **D):** Dar amoxicilina en mononucleosis por VEB desencadena un exantema maculopapular medicamentoso generalizado.

## 56. enarm_voluno_c056 — Pediatría · Fiebre sin Foco en el Lactante Menor e Infección de Vías Urinarias

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-350-10 Diagnóstico y Tratamiento de la Fiebre sin Signos de Focalización en Niños de 3 Meses a 5 Años / AAP Lactante Febril · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Recién nacido masculino de 19 días de vida, producto de término sano, es traído a urgencias por temperatura rectal de 38.4 °C de 4 horas de evolución e irritabilidad leve. A la exploración física luce alerta, con buen tono y sin foco infeccioso aparente en oídos, faringe, pulmones o piel.

### enarm_voluno_c056_r1 (tratamiento · media)

**Por tratarse de un neonato (<28 días) con fiebre >=38.0 °C sin foco aparente, ¿cuál es la conducta obligatoria independientemente de su buen aspecto clínico?**

- **A)** Indicar paracetamol oral y citar a revaloración en 24 horas en consulta externa.
- **B)** Tomar únicamente examen general de orina por bolsa recolectora y egresar con amoxicilina.
- **C)** Solicitar únicamente prueba rápida de influenza y observar 2 horas.
- ✅ **D)** Hospitalización inmediata, protocolo completo de sepsis (biometría hemática, marcadores inflamatorios, hemocultivo, urocultivo por cateterismo/punción suprapúbica y punción lumbar) e inicio de antibióticos empíricos IV (ampicilina + gentamicina o cefotaxima).

**Explicación:** Todo recién nacido febril (<=21-28 días de vida con Temp >=38.0 °C) tiene alto riesgo (~10-15 %) de infección bacteriana invasiva (bacteriemia, meningitis, IVU) sin que la apariencia clínica normal lo descarte. Requiere ingreso hospitalario, estudio completo de sepsis incluyendo punción lumbar y antibióticos IV empíricos de inmediato.

**Descarte de distractores:**
- **A):** El manejo ambulatorio expectante está estrictamente contraindicado en neonatos febriles <28 días.
- **B):** La bolsa recolectora tiene altísima tasa de contaminación (falsos positivos) y no sirve para urocultivo diagnóstico.
- **C):** Una prueba viral positiva no exime de descartar sepsis/IVU en un neonato febril de 19 días.

### enarm_voluno_c056_r2 (estudio_inicial · media)

**En un lactante de 7 meses con fiebre de 39.0 °C durante 48 horas sin foco respiratorio, ¿cuál es la infección bacteriana oculta más frecuente y cuál es el método correcto para obtener el urocultivo en un niño que aún usa pañal?**

- ✅ **A)** Infección de vías urinarias (principal agente: E. coli) — obtención por cateterismo vesical estéril o punción suprapúbica (nunca urocultivo de bolsa recolectora).
- **B)** Osteomielitis aguda — punción ósea directa.
- **C)** Endocarditis bacteriana — bolsa adhesiva perineal para urocultivo.
- **D)** Artritis séptica — cultivo de exudado faríngeo.

**Explicación:** La IVU (predominantemente por E. coli) es la infección bacteriana grave más frecuente en lactantes con fiebre sin foco. La bolsa recolectora solo sirve para descartar si el EGO es completamente negativo; para confirmar y cultivar en niños sin control de esfínteres se exige cateterismo vesical estéril (>=50,000 UFC/mL) o punción suprapúbica (cualquier crecimiento).

**Descarte de distractores:**
- **B):** La osteomielitis es mucho menos frecuente que la IVU y cursa con dolor óseo localizado o pseudoparálisis.
- **C):** La bolsa perineal no es válida para confirmar IVU ni urocultivo por contaminación fecal/perineal.
- **D):** El exudado faríngeo no evalúa infección urinaria ni artritis séptica.

### enarm_voluno_c056_r3 (estudio_inicial · media)

**En un lactante de 8 meses tras su PRIMER episodio confirmado de infección de vías urinarias febril, ¿qué estudio de imagen está indicado en TODOS los casos y cuándo se agrega cistouretrografía miccional (CUGM)?**

- **A)** Cistouretrografía miccional (CUGM) obligatoria en todos los niños desde el primer episodio sin ultrasonido previo.
- **B)** Ningún estudio de imagen hasta completar 4 infecciones urinarias.
- ✅ **C)** Ultrasonido renal y vesical (USRV) en todos los lactantes de 2-24 meses tras la primera IVU febril; reservar la CUGM si el ultrasonido muestra hidronefrosis/cicatrices/anomalías, ante IVU atípica o tras una segunda IVU febril recurrente.
- **D)** Tomografía abdominal con contraste IV a las 24 horas.

**Explicación:** La guía AAP y GPC indican realizar ultrasonido renal y vesical (no invasivo, sin radiación) a todo niño de 2-24 meses después de su primera IVU febril para descartar anomalías estructurales/hidronefrosis; la CUGM (que evalúa reflujo vesicoureteral) ya no es rutinaria en el 1er episodio simple con ultrasonido normal, sino ante alteraciones ecográficas, IVU atípica (germen distinto a E. coli, sepsis, masa) o recurrencia.

**Descarte de distractores:**
- **A):** La CUGM implica radiación ionizante y cateterismo, por lo que dejó de indicarse sistemáticamente si el primer episodio es típico con USRV normal.
- **B):** Esperar 4 episodios retrasa el diagnóstico de uropatías obstructivas y aumenta riesgo de cicatrices renales.
- **D):** La TC contrastada no es el estudio de elección para evaluar reflujo vesicoureteral ni anatomía renal inicial en lactantes.

## 57. enarm_voluno_c057 — Pediatría · Crisis Convulsivas Febriles (Simples vs Complejas) y Estatus Epiléptico

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS-051-08 Diagnóstico y Tratamiento de la Primera Crisis Convulsiva en Niñas, Niños y Adolescentes · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Lactante masculino de 18 meses previamente sano, neurodesarrollo normal y esquema vacunal completo, acude a urgencias tras presentar en casa un episodio único de movimientos tónico-clónicos generalizados de 3 minutos de duración coincidiendo con un pico febril de 39.2 °C en el contexto de una faringitis viral. A su llegada se encuentra completamente despierto, reactivo, jugando con su madre, sin rigidez de nuca ni déficit neurológico focal.

### enarm_voluno_c057_r1 (diagnostico · facil)

**¿Cómo se clasifica esta crisis y cuáles son los criterios exactos que la definen?**

- **A)** Crisis febril COMPLEJA — por ocurrir en un menor de 2 años.
- **B)** Epilepsia generalizada idiopática — requiere ácido valproico crónico inmediato.
- **C)** Estatus epiléptico febril — por haber durado 3 minutos.
- ✅ **D)** Crisis convulsiva febril SIMPLE — ocurre entre los 6 meses y 5 años de edad, es generalizada, dura <15 minutos, NO se repite en las siguientes 24 horas y carece de infección del SNC o anomalía neurológica previa.

**Explicación:** Las crisis febriles simples ocurren entre los 6 y 60 meses de edad, son generalizadas, breves (<15 min), episodio único en 24 horas y con recuperación neurológica completa sin infección del SNC. Cualquier dato focal, duración >=15 min o recurrencia en <24 h la clasifica como compleja.

**Descarte de distractores:**
- **A):** La edad pico de las crisis febriles simples es justamente 12-18 meses (rango 6 meses a 5 años).
- **B):** Una crisis febril simple aislada NO es epilepsia ni requiere antiepilépticos de mantenimiento (el riesgo de epilepsia futura es cercano al de la población general, ~1-2 %).
- **C):** El estatus epiléptico se define operativamente como crisis continua >=5 minutos (o crisis repetidas sin recuperación entre ellas).

### enarm_voluno_c057_r2 (estudio_inicial · media)

**En este lactante de 18 meses con crisis febril SIMPLE, esquema vacunal completo (Hib y neumococo) y exploración neurológica completamente normal, ¿qué estudios complementarios y profilaxis antiepiléptica están indicados?**

- **A)** Electroencefalograma urgente, resonancia magnética cerebral y fenobarbital por 2 años.
- **B)** Punción lumbar obligatoria y diazepam diario de mantenimiento.
- ✅ **C)** NO requiere EEG, neuroimagen ni punción lumbar de rutina, ni profilaxis antiepiléptica continua; únicamente identificar/tratar el foco febril y orientar a los padres (ni siquiera los antipiréticos profilácticos evitan recurrencia, solo dan confort).
- **D)** Tomografía simple de cráneo y levetiracetam profiláctico en cada cuadro febril.

**Explicación:** En una crisis febril simple típica en un niño bien vacunado y sin signos meníngeos ni uso previo de antibióticos que enmascaren meningitis, la AAP y la GPC contraindican EEG, neuroimagen, laboratorios extensos y antiepilépticos profilácticos por tener más toxicidad que beneficio.

**Descarte de distractores:**
- **A):** EEG, RM y fenobarbital carecen de indicación en crisis febriles simples.
- **B):** La punción lumbar se indica ante signos meníngeos, lactantes <12 meses sin esquema completo contra Hib/neumococo o pretratados con antibióticos.
- **D):** La TC irradia innecesariamente y los antiepilépticos profilácticos no se recomiendan.

### enarm_voluno_c057_r3 (tratamiento · media)

**Si en lugar de ceder a los 3 minutos el niño llegara convulsionando activamente desde hace 7 minutos (estatus epiléptico convulsivo) y aún no cuenta con acceso venoso periférico, ¿cuál es el fármaco de primera línea inmediato?**

- **A)** Fenitoína intramuscular en glúteo.
- ✅ **B)** Benzodiacepina de acción rápida por vía alternativa (midazolam intramuscular 0.2 mg/kg o intranasal/bucal, o diazepam rectal 0.5 mg/kg) sin retrasar el tratamiento por buscar vía IV; si ya hay vía IV, lorazepam o diazepam IV.
- **C)** Fenobarbital vía oral por sonda nasogástrica.
- **D)** Esperar a completar 15 minutos antes de administrar medicamentos.

**Explicación:** A los 5 minutos de actividad convulsiva continua (t1 de estatus epiléptico) se debe administrar de inmediato una benzodiacepina de primera línea; sin acceso IV, el midazolam IM (o intranasal/bucal) o el diazepam rectal son tan rápidos y eficaces como la vía IV. Si persiste tras 2 dosis de benzodiacepina, se pasa a segunda línea IV (levetiracetam, fosfenitoína/fenitoína o valproato).

**Descarte de distractores:**
- **A):** La fenitoína IM se absorbe de forma errática, cristaliza y causa necrosis tisular (nunca se da IM).
- **C):** La vía oral está contraindicada durante una convulsión activa y es demasiado lenta.
- **D):** Esperar 15 minutos aumenta daño neuronal y farmacorresistencia por internalización de receptores GABA.

## 58. enarm_voluno_c058 — Toxicología MX · Intoxicación por Picadura de Alacrán (Centruroides / NOM-033)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS-148-08 Prevención, Diagnóstico, Tratamiento y Referencia de la Intoxicación por Picadura de Alacrán · **NOM:** NOM-033-SSA2-2011 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Preescolar masculino de 4 años residente de Morelos es picado en el pie derecho por un alacrán del género Centruroides hace 40 minutos. A su llegada a urgencias presenta llanto intenso, dolor y parestesias locales, además de prurito nasal y faríngeo intenso, sensación de cuerpo extraño en garganta, sialorrea abundante, lagrimeo, estornudos y taquicardia leve (sin nistagmo, convulsiones ni edema pulmonar).

### enarm_voluno_c058_r1 (diagnostico · facil)

**De acuerdo con la NOM-033-SSA2-2011 y la GPC mexicana, ¿qué grado de intoxicación por picadura de alacrán presenta este niño?**

- **A)** Grado 1 (Leve) — únicamente dolor y parestesias en el sitio de picadura.
- ✅ **B)** Grado 2 (Moderado) — síntomas locales más manifestaciones sistémicas menores (prurito nasal/faríngeo, sensación de cuerpo extraño en garganta, sialorrea, estornudos, lagrimeo, irritabilidad).
- **C)** Grado 3 (Grave) — nistagmo, ceguera transitoria, convulsiones, priapismo y edema agudo pulmonar.
- **D)** Reacción anafiláctica alimentaria sin intoxicación por veneno.

**Explicación:** La clasificación mexicana de alacranismo distingue: Grado 1 (leve): dolor/parestesia local e inquietud leve; Grado 2 (moderado): prurito nasal/faríngeo, sensación de cabello/cuerpo extraño en garganta, sialorrea, disfagia leve, estornudos, lagrimeo, taquicardia; Grado 3 (grave): nistagmo, diplopía/ceguera transitoria, marcha atáxica, dificultad respiratoria, priapismo, convulsiones, edema pulmonar o choque.

**Descarte de distractores:**
- **A):** El Grado 1 se limita estrictamente a síntomas locales sin sialorrea ni sensación de cuerpo extraño faríngeo.
- **C):** El paciente no presenta aún signos neurológicos mayores (nistagmo/convulsiones) ni falla cardiorrespiratoria propios del Grado 3.
- **D):** El cuadro es característico de la neurotoxina de Centruroides (bloqueo/apertura prolongada de canales de Na+ con descarga autonómica masiva).

### enarm_voluno_c058_r2 (tratamiento · media)

**Al tratarse de un niño menor de 5 años (grupo de alto riesgo) con intoxicación Grado 2, ¿cuál es el tratamiento específico de elección según la NOM-033?**

- **A)** Observación por 4 horas sin antídoto y aplicar hielo local únicamente.
- **B)** Hidrocortisona 100 mg IV + clorfenamina IV + gluconato de calcio IV.
- ✅ **C)** Administración intravenosa inmediata de Faboterápico polivalente antialacrán (2 frascos IV iniciales en <5 años con Grado 2; revalorando cada 20-30 minutos y repitiendo si persisten síntomas).
- **D)** Aplicar un torniquete apretado en la pierna y succionar la herida.

**Explicación:** El ÚNICO tratamiento específico que neutraliza las neurotoxinas circulantes de Centruroides es el faboterápico polivalente antialacrán por vía intravenosa (dosis estándar en <5 años: Grado 1 = 1 frasco, Grado 2 = 2 frascos, Grado 3 = 3 frascos IV, revalorando a los 20-30 min y administrando dosis adicionales hasta remisión clínica).

**Descarte de distractores:**
- **A):** En menores de 5 años la progresión a Grado 3 (edema pulmonar/paro respiratorio) puede ser fulminante en minutos; nunca se retrasa el faboterápico.
- **B):** Esteroides, antihistamínicos y gluconato de calcio NO neutralizan el veneno y están explícitamente desaconsejados por la GPC.
- **D):** Los torniquetes, incisiones y succión están proscritos porque aumentan necrosis e infección sin extraer el veneno.

### enarm_voluno_c058_r3 (tratamiento · media)

**¿Cuál de los siguientes medicamentos está formalmente CONTRAINDICADO en la intoxicación por picadura de alacrán por potenciar la toxicidad neuromuscular o carecer de beneficio?**

- **A)** Faboterápico polivalente antialacrán por vía intravenosa.
- **B)** Oxígeno suplementario si existe hipoxemia.
- **C)** Paracetamol para analgesia local si es necesario.
- ✅ **D)** Gluconato de calcio, esteroides de rutina, antihistamínicos (clorfenamina) y opioides/depresores respiratorios (meperidina/morfina).

**Explicación:** La GPC mexicana contraindica el uso rutinario de antihistamínicos, esteroides y gluconato de calcio (no neutralizan el veneno y retrasan el faboterápico), así como opioides/benzodiacepinas sedantes que pueden agravar la depresión respiratoria o enmascarar deterioro neurológico.

**Descarte de distractores:**
- **A):** El faboterápico IV es el tratamiento específico curativo.
- **B):** El soporte respiratorio con oxígeno está indicado si desatura.
- **C):** El paracetamol es un analgésico seguro si persiste dolor local.

### enarm_voluno_c058_r4 (fisiopatologia · media)

**¿Cuál es el mecanismo de acción fisiopatológico principal del veneno de los alacranes de importancia médica en México (Centruroides)?**

- **A)** Bloqueo irreversible de receptores muscarínicos de acetilcolina.
- ✅ **B)** Alteración de canales de sodio dependientes de voltaje en terminaciones nerviosas presinápticas, causando despolarización repetitiva y liberación masiva de acetilcolina y catecolaminas ('tormenta autonómica').
- **C)** Necrosis proteolítica local directa mediada por esfingomielinasa D.
- **D)** Inhibición de la síntesis hepática de factores de coagulación dependientes de vitamina K.

**Explicación:** Las neurotoxinas de Centruroides actúan sobre canales de Na+ (y K+) voltaje-dependientes provocando descargas neuronales repetitivas con liberación masiva simultánea de catecolaminas (simpático: HTA, taquicardia, edema pulmonar) y acetilcolina (parasimpático: sialorrea, lagrimeo, priapismo).

**Descarte de distractores:**
- **A):** El bloqueo muscarínico corresponde al síndrome anticolinérgico (atropina/toloache), lo opuesto a la sialorrea del alacranismo.
- **C):** La esfingomielinasa D es la toxina característica de la araña violinista (Loxosceles).
- **D):** La inhibición de vitamina K corresponde a rodenticidas cumarínicos, no a veneno de alacrán.

## 59. enarm_voluno_c059 — Toxicología MX · Aracnidismo: Loxoscelismo (Araña Violinista) vs Latrodectismo (Viuda Negra)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS-523-11 Diagnóstico y Tratamiento de Mordeduras por Arañas Venenosas (Latrodectus y Loxosceles) · **NOM:** NOM-033-SSA2-2011 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Escolar masculino de 8 años refiere haber sentido una picadura indolora al ponerse una camisa guardada en un clóset hace 30 horas. Acude por dolor ardoroso progresivo en antebrazo izquierdo donde presenta una placa violácea irregular rodeada de un halo pálido isquémico y un halo externo eritematoso ('signo de la bandera francesa' o placa livedoide) con una ampolla hemorrágica central. Además refiere fiebre de 38.7 °C, malestar general y orina de color rojo oscuro (coluria/hemoglobinuria). Laboratorios: Hb 8.8 g/dL, DHL 1,150 U/L, bilirrubina indirecta 3.4 mg/dL, creatinina 1.9 mg/dL.

### enarm_voluno_c059_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico, la araña responsable y la enzima principal de su veneno?**

- **A)** Latrodectismo — Latrodectus mactans (viuda negra) — alfa-latrotoxina.
- **B)** Mordedura por tarántula — histamina y pelos urticantes.
- ✅ **C)** Loxoscelismo cutáneo-visceral (sistémico) — araña violinista/reclusa (Loxosceles spp.) — esfingomielinasa D (causa dermonecrosis, vasculitis trombótica, hemólisis intravascular masiva y lesión renal aguda).
- **D)** Erisipela ampollosa — Streptococcus pyogenes.

**Explicación:** La mordedura inicialmente poco dolorosa en ropa guardada que evoluciona en 24-48 h a placa livedoide ('bandera francesa': centro violáceo-isquémico pálido-eritema externo) acompañada de hemólisis intravascular, hemoglobinuria y LRA define loxoscelismo cutáneo-visceral por araña violinista (Loxosceles), mediado principalmente por esfingomielinasa D.

**Descarte de distractores:**
- **A):** La viuda negra (Latrodectus) produce dolor intenso inmediato, espasmos musculares severos, diaforesis y abdomen en madera (simula abdomen agudo), SIN necrosis cutánea ni hemólisis.
- **B):** Las tarántulas no causan placa livedoide ni hemólisis intravascular.
- **D):** La erisipela cursa con placa eritematosa bien delimitada y linfangitis sin placa livedoide necrótica con hemólisis intravascular.

### enarm_voluno_c059_r2 (tratamiento · media)

**¿Cuál es el tratamiento específico indicado en este paciente con loxoscelismo sistémico y qué intervención quirúrgica debe EVITARSE en la fase aguda?**

- **A)** Desbridamiento quirúrgico inmediato y amplio de la placa en las primeras 24 horas.
- ✅ **B)** Faboterápico polivalente anti-Loxosceles (Reclusmyn) vía IV (dosis pediátrica sistémica: 4 frascos IV iniciales, reevaluando), hidratación intensiva/alcalinización urinaria para proteger el riñón contra hemoglobinuria, y EVITAR desbridamiento quirúrgico precoz (esperar delimitación de la escara en semanas).
- **C)** Aplicar compresas calientes sobre la lesión para acelerar circulación.
- **D)** Administrar faboterápico antialacrán porque tiene reactividad cruzada.

**Explicación:** El manejo específico del loxoscelismo (especialmente cutáneo-visceral) es el faboterápico específico anti-Loxosceles IV más soporte hemodinámico/renal (prevenir NTA por hemoglobina libre) y frío local (el calor activa la esfingomielinasa D). El desbridamiento quirúrgico temprano está contraindicado porque extiende el área necrótica.

**Descarte de distractores:**
- **A):** Escindir quirúrgicamente una placa de loxoscelismo en fase aguda empeora la necrosis y retrasa la cicatrización.
- **C):** El calor local aumenta la actividad enzimática de la esfingomielinasa D y empeora la dermonecrosis (se usa frío local).
- **D):** Cada faboterápico es específico de género; el antialacrán no neutraliza veneno de Loxosceles.

### enarm_voluno_c059_r3 (diagnostico · facil)

**En contraste, si un niño mordido en el jardín por una araña negra con reloj de arena rojo en el abdomen llega en 1 hora con dolor lumbar y abdominal intenso, rigidez abdominal en tabla ('abdomen en madera' sin peritonitis real), diaforesis profusa, hipertensión y facies latrodectísmica, ¿cuál es el diagnóstico y su antídoto específico?**

- **A)** Apendicitis aguda perforada — apendicectomía urgente.
- **B)** Loxoscelismo cutáneo puro — dapsona oral.
- **C)** Tétanos generalizado — metronidazol únicamente.
- ✅ **D)** Latrodectismo (Latrodectus mactans / viuda negra, mediado por alfa-latrotoxina que vacía vesículas presinápticas de acetilcolina y catecolaminas) — Faboterápico polivalente anti-Latrodectus (Aracmyn) vía IV.

**Explicación:** La viuda negra (Latrodectus mactans) inyecta alfa-latrotoxina provocando contracturas musculares dolorosas intensas, rigidez abdominal que simula abdomen agudo quirúrgico, diaforesis y crisis hipertensiva sin necrosis cutánea. El antídoto específico es el faboterápico anti-Latrodectus (Aracmyn) IV, que resuelve el dolor en 30-60 minutos.

**Descarte de distractores:**
- **A):** El antecedente de mordedura, diaforesis profusa y contractura generalizada distinguen latrodectismo de apendicitis (evita una laparotomía innecesaria).
- **B):** Loxosceles causa lesión dermonecrótica lenta, no abdomen en madera agudo.
- **C):** El tétanos tiene periodo de incubación de días a semanas, no 1 hora tras mordedura de araña.

## 60. enarm_voluno_c060 — Toxicología Pediátrica · Intoxicación por Paracetamol y Organofosforados

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS-652-13 Prevención, Diagnóstico y Tratamiento de la Intoxicación Aguda por Paracetamol / Organofosforados · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Preescolar femenino de 3 años (peso 14 kg) ingirió accidentalmente hace 1 hora y 30 minutos aproximadamente 30 mL de solución pediátrica de paracetamol de 100 mg/mL (total ~3,000 mg = 214 mg/kg). Al llegar a urgencias se encuentra despierta, estable, únicamente con náusea leve.

### enarm_voluno_c060_r1 (tratamiento · media)

**Con una dosis ingerida >150-200 mg/kg en dosis aguda única hace 90 minutos, ¿cuál es el manejo inicial de descontaminación y en qué momento exacto debe medirse el nivel sérico de paracetamol para graficar en el nomograma de Rumack-Matthew?**

- **A)** Inducir vómito con jarabe de ipecacuana y medir paracetamol sérico de inmediato a los 90 minutos.
- ✅ **B)** Administrar carbón activado (1 g/kg VO, útil dentro de las primeras 2-4 horas con vía aérea protegida) y medir concentración sérica de paracetamol EXACTAMENTE a las 4 HORAS post-ingesta para evaluar indicación de N-acetilcisteína en el nomograma de Rumack-Matthew.
- **C)** No requiere ningún estudio porque la paciente está asintomática.
- **D)** Realizar hemodiálisis urgente y administrar naloxona.

**Explicación:** La fase I de intoxicación por paracetamol (0-24 h) suele ser asintomática o con náusea leve, pero una ingesta >=150-200 mg/kg es potencialmente hepatotóxica (por acumulación del metabolito tóxico NAPQI al agotarse el glutatión). El carbón activado es útil en las primeras 2-4 h, y el nivel sérico se interpreta en el nomograma de Rumack-Matthew ÚNICAMENTE a partir de las 4 horas post-ingesta (antes la absorción aún no concluye).

**Descarte de distractores:**
- **A):** El jarabe de ipecacuana está proscrito y los niveles antes de las 4 horas NO son interpretables en el nomograma de Rumack-Matthew.
- **C):** La ausencia de síntomas en las primeras 24 horas nunca descarta necrosis hepática fulminante (fases II-III aparecen a las 24-72 h).
- **D):** El paracetamol tiene antídoto específico (N-acetilcisteína) y naloxona es para opioides.

### enarm_voluno_c060_r2 (tratamiento · facil)

**Si el nivel sérico a las 4 horas resulta de 185 mcg/mL (por encima de la línea de tratamiento de 150 mcg/mL a las 4 horas), ¿cuál es el antídoto específico, su mecanismo de acción y su ventana de máxima eficacia?**

- **A)** Flumazenil — antagonista competitivo del receptor GABA.
- **B)** Vitamina K — cofactor de carboxilación hepática.
- ✅ **C)** N-acetilcisteína (NAC) IV o VO — repone las reservas hepáticas de glutatión para detoxificar el metabolito tóxico NAPQI; eficacia cercana al 100 % si se inicia dentro de las primeras 8 horas post-ingesta.
- **D)** Azul de metileno — reduce metahemoglobina a hemoglobina.

**Explicación:** La N-acetilcisteína aporta cisteína para regenerar glutatión hepático y neutralizar al NAPQI (N-acetil-p-benzoquinona-imina). Administrada dentro de las primeras 8 horas post-ingesta previene prácticamente por completo la hepatotoxicidad grave, aunque sigue siendo beneficiosa incluso en presentaciones tardías.

**Descarte de distractores:**
- **A):** Flumazenil revierte benzodiacepinas.
- **B):** La vitamina K revierte anticoagulantes cumarínicos (warfarina).
- **D):** El azul de metileno es el antídoto de la metahemoglobinemia.

### enarm_voluno_c060_r3 (tratamiento · media)

**En la cama contigua llega un niño de 6 años de zona agrícola con miosis puntiforme, broncorrea abundante, sibilancias, bradicardia, diaforesis, sialorrea, incontinencia y fasciculaciones musculares tras contacto con insecticida organofosforado. ¿Cuál es la combinación de antídotos específica y la meta clínica de titulación del primero?**

- **A)** Fisostigmina IV — hasta provocar miosis.
- **B)** Naloxona IV — hasta normalizar la frecuencia cardíaca.
- ✅ **C)** Atropina IV (antimuscarínico titulado en bolos crecientes hasta secar secreciones bronquiales y revertir broncoespasmo/bradicardia — NO guiarse por las pupilas) MÁS Pralidoxima [2-PAM] (reactivador de la acetilcolinesterasa que revierte los efectos nicotínicos/fasciculaciones y debilidad muscular), previa descontaminación cutánea con EPP.
- **D)** Bicarbonato de sodio IV en monoterapia.

**Explicación:** Los organofosforados inhiben irreversiblemente la acetilcolinesterasa produciendo un síndrome colinérgico muscarínico (DUMBELS: diarrea, diuresis, miosis, broncorrea/bradicardia, emesis, lagrimeo, sialorrea) y nicotínico (fasciculaciones, parálisis). Tras retirar ropa/lavar piel protegiendo al personal, se titula ATROPINA IV hasta secar el árbol bronquial (la broncorrea mata por asfixia) y se administra PRALIDOXIMA para reactivar la enzima antes del 'envejecimiento' y revertir los efectos nicotínicos.

**Descarte de distractores:**
- **A):** La fisostigmina es un inhibidor de acetilcolinesterasa (usado en intoxicación anticolinérgica) y agravaría mortalmente el cuadro colinérgico.
- **B):** La naloxona solo antagoniza opioides (tríada: depresión respiratoria, miosis y coma sin broncorrea ni fasciculaciones).
- **D):** El bicarbonato de sodio IV es el tratamiento de toxicidad cardíaca (QRS ancho) por antidepresivos tricíclicos.

## 61. enarm_voluno_c061 — Obstetricia · Control Prenatal (NOM-007-SSA2-2016) e Isoinmunización Rh

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-028-08 Control Prenatal con Atención Centrada en la Paciente · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Femenina de 25 años, gesta 1, acude a su primera consulta prenatal a las 9 semanas de gestación por FUM confiable. Sin enfermedades crónicas, refiere antecedente familiar de un hermano nacido con mielomeningocele. Grupo sanguíneo materno O negativo, padre O positivo, prueba de Coombs indirecto basal negativa. Exploración física sin alteraciones, IMC 23.4 kg/m2, TA 110/70 mmHg.

### enarm_voluno_c061_r1 (prevencion · facil)

**De acuerdo con la NOM-007-SSA2-2016, ¿cuál es el número mínimo de consultas prenatales en un embarazo de bajo riesgo y qué dosis diaria de ácido fólico se indica en esta paciente con antecedente de defecto del tubo neural en familiar/previo?**

- ✅ **A)** Mínimo 5 consultas prenatales — ácido fólico 4 mg/día (4,000 mcg) en alto riesgo de defectos del tubo neural (vs 0.4 mg/día = 400 mcg en población general de bajo riesgo).
- **B)** Mínimo 2 consultas prenatales — ácido fólico 0.1 mg/día únicamente en el tercer trimestre.
- **C)** Mínimo 12 consultas obligatorias — suspender ácido fólico en la semana 10 por riesgo teratogénico.
- **D)** Mínimo 3 consultas prenatales — vitamina A 25,000 UI diarias en lugar de ácido fólico.

**Explicación:** La NOM-007-SSA2-2016 establece un mínimo de 5 consultas prenatales (idealmente 8 contactos según OMS) iniciando en el primer trimestre. La suplementación estándar de ácido fólico es 0.4 mg/día (400 mcg) desde 3 meses preconcepcionales hasta la semana 12, pero en alto riesgo de defectos del tubo neural (antecedente personal/familiar directo, uso de valproato/carbamazepina) se indica dosis alta de 4 mg/día (4,000 mcg).

**Descarte de distractores:**
- **B):** Dos consultas es insuficiente y el tubo neural se cierra en los primeros 28 días postconcepción (el tercer trimestre es demasiado tarde).
- **C):** No se requieren 12 consultas obligatorias en bajo riesgo ni el ácido fólico es teratogénico.
- **D):** Dosis altas de vitamina A (>10,000 UI/día) son teratogénicas y están contraindicadas en el embarazo.

### enarm_voluno_c061_r2 (estudio_inicial · facil)

**¿Cuál es la medición ecográfica MÁS EXACTA para establecer o corroborar la edad gestacional durante el primer trimestre (hasta las 13.6 SDG)?**

- **A)** Diámetro biparietal (DBP).
- **B)** Longitud femoral (LF).
- **C)** Circunferencia abdominal fetal.
- ✅ **D)** Longitud cráneo-caudal (LCC) entre las semanas 7 y 13.6 (margen de error de +/- 5 a 7 días).

**Explicación:** La longitud cráneo-caudal (LCC) en el primer trimestre es el parámetro biométrico más preciso para datar el embarazo (error de +/- 5-7 días), superando al DBP, LF y FUM incierta. Además entre las 11 y 13.6 SDG se evalúa translucencia nucal y hueso nasal.

**Descarte de distractores:**
- **A):** El diámetro biparietal se utiliza a partir del segundo trimestre (>=14 SDG).
- **B):** La longitud femoral cobra precisión en el segundo trimestre, no en el primero.
- **C):** La circunferencia abdominal refleja crecimiento/nutrición fetal y es la menos precisa para datar edad gestacional.

### enarm_voluno_c061_r3 (prevencion · media)

**Por ser madre Rh negativa no sensibilizada (Coombs indirecto negativo) con pareja Rh positiva, ¿cuándo debe administrarse la inmunoglobulina humana anti-D (300 mcg IM) para prevenir la isoinmunización materno-fetal?**

- **A)** Únicamente después del nacimiento del segundo hijo.
- ✅ **B)** A las 28 semanas de gestación (previo Coombs indirecto negativo), dentro de las primeras 72 horas postparto si el recién nacido es Rh positivo, y ante cualquier evento sensibilizante (aborto, ectópico, amniocentesis, sangrado o trauma abdominal).
- **C)** Solo a la semana 12 de gestación sin dosis postparto.
- **D)** En el momento en que el Coombs indirecto se vuelva positivo en títulos >1:16.

**Explicación:** La profilaxis con Ig anti-D (300 mcg IM) en toda embarazada Rh negativa con Coombs indirecto negativo se aplica de rutina a la semana 28 SDG, nuevamente en las primeras 72 horas tras el parto (si el RN resulta Rh+) y tras cualquier evento potencialmente sensibilizante.

**Descarte de distractores:**
- **A):** Sin profilaxis en el primer embarazo la madre se sensibiliza y los embarazos posteriores sufren enfermedad hemolítica severa / hidrops fetal.
- **C):** La dosis rutinaria es a la semana 28 SDG y postparto (<72 h), no a la semana 12 de forma aislada.
- **D):** Una vez que la madre ya está sensibilizada (Coombs indirecto positivo), la inmunoglobulina anti-D ya NO sirve; se debe monitorizar anemia fetal con Doppler de arteria cerebral media.

## 62. enarm_voluno_c062 — Obstetricia · Preeclampsia con Criterios de Severidad, Eclampsia y Síndrome de HELLP

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-020-08 / IMSS-058-08 Prevención, Diagnóstico y Tratamiento de la Preeclampsia en Segundo y Tercer Nivel · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Femenina de 22 años, primigesta con embarazo de 34.4 semanas, acude a urgencias de tococirugía por cefalea frontal pulsátil intensa refractaria a paracetamol, fosfenos, acúfenos y dolor opresivo en epigastrio de 4 horas de evolución. TA 168/112 mmHg (confirmada a los 15 minutos en 170/114 mmHg), FC 94 lpm, reflejos osteotendinosos hiperactivos (+++/++++), FCF 142 lpm. Laboratorios urgentes: plaquetas 78,000/mm3, AST 148 U/L, ALT 136 U/L, DHL 740 U/L, creatinina 1.2 mg/dL, esquistocitos en frotis, relación proteína/creatinina urinaria 0.6 mg/mg.

### enarm_voluno_c062_r1 (diagnostico · facil)

**Con los hallazgos clínicos y bioquímicos descritos, ¿cuál es el diagnóstico más preciso?**

- **A)** Hipertensión gestacional leve sin criterios de gravedad.
- **B)** Preeclampsia sin criterios de severidad — manejo expectante ambulatorio hasta la semana 37.
- **C)** Hipertensión arterial crónica esencial compensada.
- ✅ **D)** Preeclampsia con criterios de severidad complicada con Síndrome de HELLP completo (hemólisis, elevación de enzimas hepáticas y plaquetopenia <100,000/mm3).

**Explicación:** La paciente presenta criterios múltiples de preeclampsia con datos de severidad (TA >=160/110 mmHg, datos de vasoespasmo/SNC, epigastralgia, creatinina >1.1 mg/dL) y cumple la tríada completa de Síndrome de HELLP (Hemólisis: DHL >600 U/L + esquistocitos; Enzimas hepáticas elevadas >=2x LSN / AST >70 U/L; Plaquetas <100,000/mm3).

**Descarte de distractores:**
- **A):** La hipertensión gestacional carece de proteinuria y de daño a órgano blanco.
- **B):** Con TA >=160/110, síntomas neurológicos/epigastralgia y HELLP está estrictamente prohibido el manejo expectante ambulatorio.
- **C):** No hay antecedente de hipertensión antes de las 20 SDG y cursa con daño endotelial multiorgánico agudo.

### enarm_voluno_c062_r2 (tratamiento · media)

**¿Cuál es el esquema farmacológico de primera elección para prevención de crisis convulsivas eclámpticas y su antídoto en caso de intoxicación (pérdida de reflejo patelar o depresión respiratoria)?**

- ✅ **A)** Sulfato de magnesio IV (esquema Zuspan: impregnación de 4 g IV en 15-20 min seguida de mantenimiento a 1 g/h IV) — antídoto: Gluconato de calcio al 10 % (1 g = 10 mL IV lento en 3-5 min).
- **B)** Fenitoína IV 15 mg/kg — antídoto: flumazenil.
- **C)** Diazepam IV en infusión continua — antídoto: naloxona.
- **D)** Levetiracetam oral 500 mg cada 12 horas — no requiere vigilancia clínica.

**Explicación:** El sulfato de magnesio (esquema Zuspan: 4 g IV bolo lento + 1 g/h IV mantenimiento hasta 24 h postparto o última convulsión) es superior a fenitoína y diazepam tanto para profilaxis en preeclampsia severa como para tratamiento de eclampsia. El primer signo clínico de toxicidad es la pérdida de reflejos osteotendinosos profundos (arreflexia patelar), seguido de bradipnea (<12-14 rpm) y paro cardíaco; su antídoto específico es gluconato de calcio al 10 % (1 g IV).

**Descarte de distractores:**
- **B):** La fenitoína es inferior al sulfato de magnesio para prevenir eclampsia y flumazenil es antídoto de benzodiacepinas.
- **C):** Las benzodiacepinas causan depresión respiratoria materna/neonatal y mayor recurrencia convulsiva que MgSO4.
- **D):** El levetiracetam no sustituye al sulfato de magnesio en eclampsia/preeclampsia severa.

### enarm_voluno_c062_r3 (tratamiento · media)

**Para controlar de forma urgente la crisis hipertensiva severa (TA 170/114 mmHg, meta PAS 140-150 y PAD 90-100 mmHg), ¿qué antihipertensivos son primera línea en obstetricia y cuáles están estrictamente contraindicados?**

- **A)** Primera línea: Enalapril IV o losartán oral; Contraindicado: labetalol.
- ✅ **B)** Primera línea: Nifedipino oral de liberación inmediata (10 mg VO), Labetalol IV o Hidralazina IV; Contraindicados: IECA, ARA-II y nitroprusiato de rutina (riesgo de malformaciones/oligohidramnios y toxicidad fetal por cianuro).
- **C)** Primera línea: Espironolactona + furosemida IV; Contraindicado: metildopa.
- **D)** Primera línea: Atenolol IV + nitroprusiato de sodio como primera opción.

**Explicación:** En crisis hipertensiva del embarazo (>=160/110 mmHg persistente >15 min), la primera línea son labetalol IV, nifedipino de acción rápida VÍA ORAL (nunca sublingual) o hidralazina IV, buscando descenso controlado sin hipoperfundir la placenta. IECA y ARA-II están contraindicados en todo el embarazo (disgenesia renal fetal, oligohidramnios, hipoplasia pulmonar).

**Descarte de distractores:**
- **A):** IECA y ARA-II son teratogénicos/fetotóxicos y están prohibidos en el embarazo.
- **C):** La espironolactona es antiandrogénica y los diuréticos empeoran la hemoconcentración/hipoperfusión placentaria de la preeclampsia.
- **D):** Atenolol se asocia a RCIU y nitroprusiato se reserva solo para crisis refractarias extremas justo antes del parto por riesgo de toxicidad fetal por cianuro.

### enarm_voluno_c062_r4 (tratamiento · media)

**Una vez iniciada la estabilización materna (MgSO4 y control hipertensivo) en esta paciente de 34.4 SDG con Síndrome de HELLP, ¿cuál es la conducta obstétrica definitiva y la prevención recomendada para un embarazo futuro?**

- **A)** Mantener manejo expectante hasta alcanzar las 39 semanas de gestación.
- ✅ **B)** Interrupción del embarazo (único tratamiento curativo de la preeclampsia/HELLP; en >=34 SDG con criterios de severidad o HELLP a cualquier edad gestacional tras estabilización materna); para un futuro embarazo indicar prevención con Ácido Acetilsalicílico 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36.
- **C)** Administrar plasmaféresis por 14 días y egresar a casa.
- **D)** Indicar vitamina C + E como prevención demostrada para el próximo embarazo.

**Explicación:** La resolución del embarazo es el único tratamiento definitivo de la preeclampsia con criterios de severidad >=34 SDG y del Síndrome de HELLP (en <34 SDG con HELLP se interrumpe tras estabilizar; solo en preeclampsia severa estable <34 SDG sin HELLP/edema pulmonar/coagulopatía/sufrimiento fetal se valora diferir 48 h para maduración pulmonar). En embarazos futuros de alto riesgo, el AAS 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 reduce preeclampsia pretérmino en >60 % (GPC-IMSS-028-22 / ASPRE).

**Descarte de distractores:**
- **A):** Diferir hasta la semana 39 con HELLP conlleva altísimo riesgo de ruptura hepática subcapsular, EVC hemorrágico y muerte materno-fetal.
- **C):** La plasmaféresis no cura el HELLP ni sustituye la interrupción del embarazo.
- **D):** Las vitaminas C y E no previenen la preeclampsia en ensayos clínicos aleatorizados.

## 63. enarm_voluno_c063 — Obstetricia · Diabetes Mellitus Gestacional (CTOG 75 g y Metas Glucémicas)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-320-10 Diagnóstico y Tratamiento de la Diabetes en el Embarazo · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Femenina de 31 años, gesta 2 para 1 (antecedente de producto macrosómico previo de 4,250 g), IMC pregestacional 31 kg/m2, cursa embarazo de 26 semanas de gestación. Su glucosa en ayuno del primer trimestre fue de 88 mg/dL. Hoy se realiza curva de tolerancia oral a la glucosa (CTOG) en un paso con carga de 75 g de glucosa anhidra con los siguientes resultados: ayuno 96 mg/dL, 1 hora 186 mg/dL y 2 horas 148 mg/dL.

### enarm_voluno_c063_r1 (diagnostico · facil)

**De acuerdo con los criterios IADPSG / ADA y GPC mexicana para la CTOG de 75 g (estrategia de un paso entre semanas 24 y 28), ¿cuál es la interpretación de estos resultados?**

- **A)** Curva normal, pues se requieren al menos 3 valores alterados.
- **B)** Diabetes pregestacional manifiesta (franca).
- ✅ **C)** Diabetes Mellitus Gestacional confirmada, porque basta con UN SOLO valor igual o mayor a los puntos de corte (Ayuno >=92 mg/dL, 1 hora >=180 mg/dL, 2 horas >=153 mg/dL).
- **D)** Intolerancia transitoria sin relevancia clínica; repetir hasta la semana 36.

**Explicación:** En la CTOG de 1 paso con 75 g (realizada entre las 24 y 28 SDG), basta UN SOLO valor alterado para diagnosticar DMG: Ayuno >=92 mg/dL, 1 h >=180 mg/dL o 2 h >=153 mg/dL. Esta paciente tiene dos valores alterados (ayuno 96 y 1 h 186 mg/dL).

**Descarte de distractores:**
- **A):** En la estrategia de 1 paso (75 g) basta 1 valor alterado (requerir >=2 valores aplica únicamente a la curva confirmatoria de 100 g en 2 pasos).
- **B):** La diabetes pregestacional manifiesta se diagnostica habitualmente en el 1er trimestre con ayuno >=126 mg/dL, HbA1c >=6.5 % o glucosa aleatoria >=200 mg/dL.
- **D):** Los resultados confirman DMG hoy y requieren inicio inmediato de terapia nutricional y automonitoreo.

### enarm_voluno_c063_r2 (tratamiento · media)

**¿Cuál es el tratamiento inicial y cuáles son las metas de automonitoreo glucémico capilar en la diabetes gestacional (ADA / GPC CENETEC)?**

- ✅ **A)** Terapia médica nutricional + ejercicio aeróbico moderado durante 1-2 semanas; metas: ayuno <95 mg/dL, 1 hora postprandial <140 mg/dL o 2 horas postprandial <120 mg/dL. Si no alcanza metas, iniciar INSULINA como fármaco de primera elección.
- **B)** Iniciar glibenclamida 10 mg al día de inmediato buscando ayuno <130 mg/dL.
- **C)** Iniciar empagliflozina (iSGLT2) + dieta cetogénica estricta.
- **D)** Ayuno <126 mg/dL y 2 horas postprandial <180 mg/dL sin cambios dietéticos.

**Explicación:** El manejo inicial en 70-80 % de los casos es dieta + ejercicio (30 min/día). Las metas estrictas son: ayuno <95 mg/dL, 1 h postprandial <140 mg/dL y 2 h postprandial <120 mg/dL. Cuando no se logran metas en 1-2 semanas, la INSULINA es el fármaco de elección (no cruza la placenta; metformina es segunda alternativa si se rechaza/no hay insulina, informando paso placentario).

**Descarte de distractores:**
- **B):** Glibenclamida cruza la placenta y aumenta hipoglucemia neonatal y macrosomía; además ayuno de 130 mg/dL está muy fuera de meta.
- **C):** Los iSGLT2 y las dietas cetogénicas están contraindicados en el embarazo.
- **D):** Esas metas corresponden a adultos no embarazados; en embarazo conllevan alta morbilidad fetal (macrosomía, polihidramnios, hipoglucemia neonatal).

### enarm_voluno_c063_r3 (prevencion · media)

**Tras la resolución del embarazo, ¿qué estudio de reclasificación metabólica debe realizarse a la madre y en qué momento del puerperio?**

- **A)** Hemoglobina glucosilada (HbA1c) a las 48 horas postparto.
- **B)** Ningún estudio porque la diabetes gestacional desaparece definitivamente al alumbrar la placenta.
- ✅ **C)** Curva de tolerancia oral a la glucosa (CTOG) con 75 g entre las 4 y 12 semanas postparto (y tamizaje periódico cada 1-3 años de por vida por alto riesgo de desarrollar DM2).
- **D)** Péptido C sérico a los 6 meses exclusivamente.

**Explicación:** Las mujeres con antecedente de DMG tienen un riesgo 7 a 10 veces mayor de desarrollar DM2 en la vida; se debe realizar reclasificación con CTOG de 75 g (criterios de adulto no embarazado) entre las 4 y 12 semanas postparto (no HbA1c por el recambio eritrocitario alterado del embarazo/sangrado).

**Descarte de distractores:**
- **A):** La HbA1c a las 48 h refleja glucemias del embarazo y se falsea por pérdidas hemáticas del parto.
- **B):** Aunque la resistencia placentaria cede tras el parto, hasta 50 % desarrollará DM2 en los siguientes 10 años.
- **D):** El péptido C no es el estudio de reclasificación postparto.

## 64. enarm_voluno_c064 — Obstetricia · Hemorragia de la 1a Mitad: Embarazo Ectópico Roto vs No Roto

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-182-09 Diagnóstico y Tratamiento de Embarazo Ectópico en Mujeres de Edad Reproductiva · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Femenina de 27 años con antecedente de enfermedad pélvica inflamatoria hace 2 años y amenorrea de 7 semanas acude a urgencias por dolor súbito e intenso en fosa ilíaca derecha, mareo al ponerse de pie y sangrado transvaginal escaso oscuro. TA 86/52 mmHg, FC 118 lpm, palidez de tegumentos, abdomen con dolor a la descompresión en hipogastrio y dolor intenso a la movilización cervical. Prueba inmunológica de embarazo positiva, beta-hCG cuantitativa 4,800 mUI/mL. Ultrasonido transvaginal: útero vacío con endometrio trilaminar, masa anexial derecha de 4.2 cm y abundante líquido libre en fondo de saco de Douglas y espacio de Morrison.

### enarm_voluno_c064_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y la localización anatómica más frecuente de esta patología?**

- ✅ **A)** Embarazo ectópico roto con hemoperitoneo (inestabilidad hemodinámica) — localización más frecuente: trompa de Falopio, porción AMPULAR (~70-80 %).
- **B)** Amenaza de aborto — cavidad endometrial fúndica.
- **C)** Cuerpo lúteo fisiológico — ovario izquierdo.
- **D)** Embarazo heterotópico — porción intersticial/cornual (>90 %).

**Explicación:** La tríada clásica de amenorrea + dolor pélvico/abdominal + sangrado transvaginal, junto con inestabilidad hemodinámica, beta-hCG por encima de la zona discriminatoria (>1,500-3,500 mUI/mL) con útero vacío y líquido libre en Morrison/Douglas confirma embarazo ectópico roto. La localización #1 es tubárica ampular (la más grave por ruptura tardía y sangrado cataclísmico es la intersticial/cornual).

**Descarte de distractores:**
- **B):** En la amenaza de aborto existe saco gestacional intrauterino con embrión vivo y no hay hemoperitoneo ni choque.
- **C):** Un cuerpo lúteo fisiológico no produce beta-hCG de 4,800 mUI/mL con útero vacío y choque hipovolémico.
- **D):** La porción intersticial representa solo ~2-4 % de los embarazos ectópicos, no >90 %.

### enarm_voluno_c064_r2 (tratamiento · media)

**Dada la inestabilidad hemodinámica (TA 86/52 mmHg, FC 118 lpm) y hemoperitoneo abundante, ¿cuál es el tratamiento inmediato obligatorio?**

- **A)** Metotrexato 50 mg/m2 intramuscular dosis única y cita de control en 4 días.
- **B)** Manejo expectante con cuantificación seriada de beta-hCG en 48 horas.
- **C)** Legrado uterino instrumental urgente.
- ✅ **D)** Reanimación hemodinámica + tratamiento QUIRÚRGICO DE URGENCIA (laparotomía exploradora o laparoscopía inmediata según disponibilidad y estabilidad, con salpingectomía derecha).

**Explicación:** La inestabilidad hemodinámica, signos de ruptura o hemoperitoneo son contraindicaciones absolutas de metotrexato y exigen cirugía de urgencia para control del sangrado (salpingectomía si la trompa está rota/dañada y la contralateral es sana; laparotomía inmediata ante choque hipovolémico).

**Descarte de distractores:**
- **A):** El metotrexato solo se indica en pacientes hemodinámicamente ESTABLES, sin ruptura, masa <3.5-4 cm, sin latido cardíaco embrionario y beta-hCG idealmente <5,000 mUI/mL.
- **B):** El manejo expectante en choque hipovolémico provoca muerte materna por exanguinación.
- **C):** El útero está vacío; un legrado no detiene el sangrado tubárico.

### enarm_voluno_c064_r3 (tratamiento · media)

**¿Cuál de las siguientes pacientes con embarazo ectópico NO roto SÍ es candidata ideal para manejo médico con Metotrexato IM (esquema de dosis única)?**

- ✅ **A)** Paciente estable, masa anexial de 2.4 cm, sin actividad cardíaca embrionaria, beta-hCG de 1,900 mUI/mL, función hepática/renal/hematológica normal y con apego a seguimiento (verificando descenso >=15 % de beta-hCG entre el día 4 y el día 7).
- **B)** Paciente estable con masa de 5.5 cm, embrión con latido cardíaco presente y beta-hCG de 14,000 mUI/mL.
- **C)** Paciente con lactancia materna activa e insuficiencia renal crónica.
- **D)** Paciente con líquido libre abundante hasta espacio hepatorrenal y dolor abdominal severo.

**Explicación:** Los criterios de selección para metotrexato (antagonista de folato que inhibe la dihidrofolato reductasa y detiene el trofoblasto) son: estabilidad hemodinámica, ausencia de ruptura, masa <3.5-4 cm, ausencia de actividad cardíaca fetal, beta-hCG baja (<5,000 mUI/mL), laboratorios basales normales y posibilidad de vigilancia estrecha (descenso >=15 % entre los días 4 y 7).

**Descarte de distractores:**
- **B):** Masa >4 cm, latido cardíaco presente y beta-hCG muy alta son contraindicaciones relativas/fuertes con alta tasa de fracaso.
- **C):** Lactancia materna, insuficiencia renal/hepática, discrasias sanguíneas, úlcera péptica activa o inmunodeficiencia contraindican metotrexato.
- **D):** Hemoperitoneo y dolor severo indican ruptura inminente o franca (manejo quirúrgico).

## 65. enarm_voluno_c065 — Obstetricia · Enfermedad Trofoblástica Gestacional (Mola Hidatiforme) y Tipos de Aborto

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-228-09 Diagnóstico y Tratamiento de la Enfermedad Trofoblástica Gestacional / GPC Aborto · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Femenina de 19 años, gesta 1 con 11 semanas de amenorrea, acude por sangrado transvaginal rojo oscuro acompañado de expulsión ocasional de vesículas claras 'en racimo de uvas', náusea y vómito incoercible (hiperémesis gravídica) y TA de 148/94 mmHg. A la exploración el fondo uterino se palpa a nivel de la cicatriz umbilical (mayor al esperado para 11 SDG) y no se ausculta frecuencia cardíaca fetal. Beta-hCG sérica: 215,000 mUI/mL. Ultrasonido pélvico: cavidad uterina ocupada por múltiples imágenes anecoicas en 'tormenta de nieve' / 'queso suizo' sin embrión, y quistes tecaluteínicos bilaterales en ovarios.

### enarm_voluno_c065_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y el cariotipo clásico más frecuente de esta entidad?**

- **A)** Mola hidatiforme parcial — cariotipo triploide 69,XXY con presencia de tejido fetal.
- **B)** Miomatosis uterina degenerada — cariotipo 46,XX materno.
- ✅ **C)** Mola hidatiforme completa — cariotipo diploide 46,XX (90 %) de origen exclusivamente PATERNO (fecundación de un óvulo vacío por un espermatozoide que se duplica), sin tejido embrionario y con mayor riesgo de neoplasia trofoblástica gestacional (~15-20 %).
- **D)** Coriocarcinoma metastásico primario — cariotipo haploide 23,X.

**Explicación:** Útero mayor para la edad gestacional, sangrado con vesículas, hiperémesis/hipertiroidismo/preeclampsia temprana (<20 SDG), beta-hCG >100,000 mUI/mL, patrón ecográfico en 'tormenta de nieve' sin feto y quistes tecaluteínicos bilaterales definen mola hidatiforme COMPLETA (diploidía 46,XX 100 % paterna).

**Descarte de distractores:**
- **A):** La mola parcial es triploide (69,XXY o 69,XXX), SÍ contiene tejido embrionario/fetal anormal y rara vez supera 100,000 mUI/mL o forma quistes tecaluteínicos grandes.
- **B):** Los miomas no producen beta-hCG >200,000 mUI/mL ni patrón en tormenta de nieve.
- **D):** El coriocarcinoma es una neoplasia trofoblástica maligna que se diagnostica tras evaluación de persistencia/metástasis o histopatología, no tiene cariotipo haploide.

### enarm_voluno_c065_r2 (tratamiento · media)

**¿Cuál es el tratamiento de evacuación de primera elección en esta paciente con deseo genésico futuro y qué seguimiento post-evacuación es OBLIGATORIO?**

- **A)** Histerectomía total abdominal obligatoria con ooforectomía bilateral por los quistes tecaluteínicos.
- ✅ **B)** Aspiración manual endouterina (AMEU) o aspiración por vacío (previa radiografía de tórax basal y laboratorios) + envío a histopatología + seguimiento seriado con beta-hCG cuantitativa semanal hasta negativizar (3 determinaciones negativas consecutivas) y luego mensual por 6 meses con ANTICONCEPCIÓN hormonal estricta durante ese periodo.
- **C)** Inducción médica con misoprostol solo sin seguimiento de beta-hCG.
- **D)** Quimioterapia profiláctica con metotrexato + etopósido en todas las molas completas.

**Explicación:** La evacuación por aspiración endouterina (AMEU/vacío) es el método de elección en mujeres con deseo reproductivo (los quistes tecaluteínicos involucionan espontáneamente al bajar la hCG y NO se operan salvo torsión/ruptura). Es obligatoria la anticoncepción eficaz durante el seguimiento de beta-hCG (6 meses tras negativizar) para no confundir un nuevo embarazo con neoplasia trofoblástica gestacional (NTG) persistente.

**Descarte de distractores:**
- **A):** La histerectomía se reserva para mujeres >=40 años con paridad satisfecha, y nunca se extirpan los ovarios por quistes tecaluteínicos funcionales.
- **C):** El misoprostol/oxitócicos previos aumentan riesgo de embolización trofoblástica; el seguimiento de beta-hCG es irrenunciable.
- **D):** La quimioterapia (metotrexato en bajo riesgo FIGO <7; EMA-CO en alto riesgo >=7) se indica solo si se diagnostica NTG (meseta en >=4 mediciones en 3 sem o ascenso >=10 % en >=3 mediciones en 2 sem).

### enarm_voluno_c065_r3 (diagnostico · facil)

**En otra paciente con embarazo de 10 SDG, sangrado transvaginal moderado, dolor cólico hipogástrico, orificio cervical interno abierto (dilatado) y membranas íntegras sin expulsión de tejido, ¿qué variedad clínica de aborto presenta?**

- **A)** Amenaza de aborto.
- **B)** Aborto diferido (huevo muerto retenido).
- **C)** Aborto completo.
- ✅ **D)** Aborto en evolución / inevitable (orificio cervical interno dilatado con membranas íntegras o rotas sin expulsión del producto).

**Explicación:** La apertura/dilatación del orificio cervical interno distingue el aborto inevitable/en evolución (no puede detenerse) de la amenaza de aborto (donde el orificio cervical interno permanece CERRADO y el embrión está vivo).

**Descarte de distractores:**
- **A):** En la amenaza de aborto el cuello uterino está CERRADO y el pronóstico suele ser favorable.
- **B):** En el aborto diferido el cuello está cerrado y el embrión está sin actividad cardíaca en el ultrasonido.
- **C):** En el aborto completo ya se expulsó todo el tejido gestacional, el útero involuciona y el cuello tiende a cerrarse.

## 66. enarm_voluno_c066 — Obstetricia · Hemorragia de la 2a Mitad: Placenta Previa vs DPPNI vs Acretismo Placentario

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-589-12 / GPC Diagnóstico y Manejo de Anomalías en la Inserción Placentaria y Vasos Sanguíneos Fetales · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 33 años, gesta 3 cesáreas 2, cursa embarazo de 33.2 semanas de gestación. Acude a urgencias de tococirugía por sangrado transvaginal rojo brillante abundante de inicio súbito mientras dormía, completamente INDOLORO. TA 114/72 mmHg, FC 90 lpm, útero blando, no doloroso y SIN actividad uterina palpable; FCF 144 lpm con variabilidad normal.

### enarm_voluno_c066_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico clínico más probable y la maniobra exploratoria estrictamente CONTRAINDICADA antes de realizar ultrasonido?**

- ✅ **A)** Placenta previa (factor de riesgo principal: cesáreas previas) — está estrictamente CONTRAINDICADO realizar tacto vaginal antes de localizar la placenta por ultrasonido.
- **B)** Desprendimiento prematuro de placenta normoinserta (DPPNI) — contraindicada la auscultación fetal.
- **C)** Ruptura uterina inminente — contraindicada la canalización venosa.
- **D)** Vasa previa — realizar amniotomía digital inmediata para valorar el color del líquido.

**Explicación:** Sangrado rojo rutilante, súbito, INDOLORO, con útero blando (sin hipertonía) y bienestar fetal conservado en una paciente con cesáreas previas es la presentación clásica de placenta previa. El tacto vaginal está absolutamente prohibido hasta descartar inserción placentaria baja por ultrasonido, por riesgo de hemorragia cataclísmica.

**Descarte de distractores:**
- **B):** El DPPNI (abruptio placentae) se caracteriza por dolor abdominal intenso continuo, hipertonía uterina ('útero de Couvelaire/leñoso'), sangrado oscuro escaso o ausente (oculto) y sufrimiento fetal agudo.
- **C):** La ruptura uterina ocurre típicamente durante trabajo de parto con cicatriz uterina, pérdida de presentación fetal y dolor agudo con choque.
- **D):** La amniotomía en vasa previa rompe vasos fetales causando exanguinación fetal fulminante.

### enarm_voluno_c066_r2 (estudio_inicial · media)

**Por el antecedente de 2 cesáreas previas MÁS placenta previa anterior confirmada en el ultrasonido, ¿qué complicación de altísima morbilidad materna debe buscarse dirigidamente con ultrasonido Doppler color (y RM pélvica si es dudoso)?**

- **A)** Síndrome de transfusión feto-fetal.
- **B)** Mola invasora recurrente.
- **C)** Embarazo abdominal secundario.
- ✅ **D)** Espectro de placenta acreta (acretismo/increta/percreta: pérdida de la zona hipoecoica retroplacentaria, lagunas vasculares turbulentas e hipervascularidad uterovesical).

**Explicación:** La combinación de cesáreas previas + placenta previa anterior multiplica dramáticamente el riesgo de espectro de placenta acreta (invasióndel trofoblasto al miometrio sin decidua basal: acreta, increta o percreta). Su diagnóstico prenatal con Doppler (y RM en invasión posterior/vesical) permite planear cesárea-histerectomía programada (34-35.6 SDG) con equipo multidisciplinario SIN intentar alumbramiento manual.

**Descarte de distractores:**
- **A):** La transfusión feto-fetal ocurre en embarazos gemelares monocoriales biamnióticos.
- **B):** La mola invasora corresponde a enfermedad trofoblástica gestacional, no a inserción placentaria sobre cicatriz de cesárea.
- **C):** El embarazo abdominal es un tipo raro de embarazo ectópico.

### enarm_voluno_c066_r3 (diagnostico · media)

**En contraste, llega una paciente de 36 SDG con hipertensión arterial crónica mal controlada y consumo de cocaína, presentando dolor abdominal súbito intenso y continuo, útero hipertónico pétreo ('en madera'), sangrado oscuro moderado, TA 90/60 mmHg y bradicardia fetal persistente (80 lpm). ¿Cuál es el diagnóstico y su principal complicación hematológica?**

- **A)** Placenta previa marginal — trombocitosis reactiva.
- **B)** Vasa previa no rota — poliglobulia materna.
- **C)** Trabajo de parto en fase latente normal — anemia ferropénica leve.
- ✅ **D)** Desprendimiento Prematuro de Placenta Normoinserta (DPPNI / Abruptio placentae) — coagulación intravascular diseminada (CID) por liberación de tromboplastina tisular, choque hipovolémico y muerte fetal.

**Explicación:** Dolor intenso constante + útero hipertónico doloroso + sangrado oscuro + sufrimiento fetal agudo en paciente hipertensa o con trauma/cocaína es diagnóstico clínico de DPPNI. Exige interrupción inmediata del embarazo (cesárea urgente si feto vivo y parto no inminente) y vigilancia estrecha de CID (consumo de fibrinógeno y plaquetas).

**Descarte de distractores:**
- **A):** La placenta previa es indolora y cursa con útero blando.
- **B):** La vasa previa produce sangrado indoloro tras amniorrexis con bradicardia fetal brusca sin hipertonía uterina.
- **C):** El trabajo de parto normal tiene contracciones intermitentes con relajación uterina entre ellas, nunca hipertonía sostenida con bradicardia fetal.

## 67. enarm_voluno_c067 — Obstetricia · Hemorragia Postparto (HPP), Código Mater y Regla de las 4 Ts

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC SS-103-08 / IMSS-162-09 Prevención y Manejo de la Hemorragia Postparto en los Tres Niveles de Atención · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 29 años, gesta 4 para 4, tras parto vaginal prolongado de un producto macrosómico de 4,300 g (conducción con oxitocina por 10 horas), presenta en los primeros 15 minutos posteriores al alumbramiento completo de la placenta sangrado transvaginal rojo abundante estimado en 1,100 mL. TA 88/54 mmHg, FC 118 lpm (índice de choque = 1.34). A la palpación abdominal se encuentra el útero blando, aumentado de tamaño y por encima de la cicatriz umbilical.

### enarm_voluno_c067_r1 (diagnostico · facil)

**¿Cuál es la causa más frecuente de hemorragia postparto primaria (presente en esta paciente) y cuál es la medida preventiva estándar en TODOS los partos para reducirla >60 %?**

- ✅ **A)** Atonía uterina (Tono, ~70-80 % de los casos) — prevención universal: Manejo Activo del Tercer Periodo del Trabajo de Parto (MATEP: oxitocina 10 UI IM o IV inmediatamente al nacimiento del hombro anterior/producto + tracción controlada del cordón + vigilancia del tono uterino).
- **B)** Inversión uterina aguda — prevención: maniobra de Kristeller vigorosa.
- **C)** Coagulopatía congénita — prevención: transfusión profiláctica de plasma fresco.
- **D)** Laceración cervical — prevención: episiotomía mediolateral sistemática en el 100 % de los partos.

**Explicación:** La causa #1 de HPP es la atonía uterina (regla de las 4 Ts: Tono 70 %, Trauma 20 %, Tejido 10 %, Trombina <1 %). El manejo activo del tercer periodo (MATEP), cuyo componente más importante es la administración de oxitocina 10 UI tras el nacimiento, reduce el riesgo de HPP en >60 %.

**Descarte de distractores:**
- **B):** La maniobra de Kristeller está proscrita por la OMS y la NOM-007 por riesgo de ruptura uterina y trauma fetal.
- **C):** Las coagulopatías representan <1 % de las HPP y no justifican plasma profiláctico.
- **D):** La episiotomía rutinaria está desaconsejada; aumenta desgarros de 3er-4o grado y sangrado.

### enarm_voluno_c067_r2 (tratamiento · media)

**Activado el Código Mater / Equipo de Respuesta Inmediata Obstétrica (ERIO) y con índice de choque >0.9, además de masaje uterino bimanual, dos vías venosas gruesas y cristaloides balanceados, ¿cuál es el manejo farmacológico escalonado correcto?**

- **A)** Administrar ergonovina sin revisar la presión arterial y evitar ácido tranexámico.
- ✅ **B)** Oxitocina IV en infusión de primera línea + ÁCIDO TRANEXÁMICO 1 g IV en los primeros 10 min (útil dentro de las primeras 3 horas postparto) + uterotónicos de segunda línea (ergometrina 0.2 mg IM si NO hay hipertensión/preeclampsia, carbetocina o misoprostol 800 mcg sublingual/rectal).
- **C)** Iniciar únicamente vitamina K intramuscular y observación 2 horas.
- **D)** Realizar histerectomía obstétrica inmediata antes de probar uterotónicos ni balón hidrostático.

**Explicación:** El protocolo Código Mater combina: masaje uterino bimanual + oxitocina IV + ácido tranexámico 1 g IV temprano (<3 h postparto, reduce mortalidad por sangrado según estudio WOMAN) + uterotónicos de 2a línea (ergonovina/metilergonovina contraindicada en hipertensión/preeclampsia; misoprostol 800 mcg SL). Si fracasan fármacos: taponamiento intrauterino con balón de Bakri, suturas compresivas (B-Lynch), ligaduras vasculares y, como último recurso, histerectomía obstétrica.

**Descarte de distractores:**
- **A):** La ergometrina está estrictamente contraindicada en hipertensión/preeclampsia por riesgo de crisis hipertensiva y EVC; el ácido tranexámico temprano salva vidas.
- **C):** La vitamina K tarda horas y no contrae el útero atónico.
- **D):** La histerectomía es el último escalón cuando fallan uterotónicos, balón intrauterino y cirugía conservadora (o en inestabilidad refractaria/acretismo).

### enarm_voluno_c067_r3 (tratamiento · dificil)

**Si la hemorragia por atonía persiste tras oxitocina, ergometrina, misoprostol y ácido tranexámico (habiendo descartado laceraciones del canal y restos placentarios), ¿cuál es la siguiente medida conservadora de primera línea antes de pasar a laparotomía?**

- **A)** Empaquetamiento vaginal exclusivo con gasas secas sin compresión intrauterina.
- **B)** Legrado instrumental cortante repetido.
- ✅ **C)** Colocación de balón de taponamiento intrauterino (balón de Bakri o balón artesanal de condón-sonda Foley llenado con solución salina tibia) + traje antichoque no neumático (TANN) si requiere estabilización/traslado.
- **D)** Infusión de sulfato de magnesio para relajar el útero.

**Explicación:** Ante atonía refractaria a uterotónicos con cavidad vacía y canal íntegro, el taponamiento hidrostático intrauterino con balón de Bakri (éxito >80-85 %) evita la cirugía mayor y la histerectomía, mientras el TANN ayuda a contener el choque hipovolémico.

**Descarte de distractores:**
- **A):** El taponamiento vaginal solo oculta el sangrado intrauterino sin comprimir el lecho placentario.
- **B):** Un legrado cortante en un útero atónico vacío conlleva alto riesgo de perforación y síndrome de Asherman sin resolver la atonía.
- **D):** El sulfato de magnesio es tocolítico/relajante muscular y empeoraría la atonía uterina.

### enarm_voluno_c067_r4 (diagnostico · media)

**¿Qué parámetro hemodinámico temprano (incluso antes de que caiga la presión sistólica) alerta sobre choque hipovolémico obstétrico inminente y necesidad de activar protocolo de transfusión masiva?**

- ✅ **A)** Índice de Choque (FC / PAS) >= 0.9 (normal en embarazo 0.7-0.9; >=1.0-1.1 indica pérdida severa y alta probabilidad de requerir hemoderivados).
- **B)** Temperatura axilar de 37.2 °C.
- **C)** Hemoglobina tomada a los 5 minutos de iniciado el sangrado agudo.
- **D)** Frecuencia cardíaca de 78 lpm.

**Explicación:** Debido a la hipervolemia fisiológica del embarazo, la tensión arterial puede mantenerse normal hasta perder 25-30 % de la volemia; el Índice de Choque (FC/PAS) >=0.9 es el marcador clínico más sensible y temprano de inestabilidad hemodinámica obstétrica.

**Descarte de distractores:**
- **B):** La temperatura no refleja estado de volemia aguda.
- **C):** La hemoglobina/hematocrito inicial tarda horas en equilibrarse y puede parecer falsamente normal durante una hemorragia masiva aguda.
- **D):** Una FC de 78 lpm no sugiere choque hipovolémico.

## 68. enarm_voluno_c068 — Obstetricia · Amenaza de Parto Pretérmino (Tocolíticos, Esteroides y Neuroprotección)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-063-08 Prevención, Diagnóstico y Tratamiento del Parto Pretérmino · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 24 años, gesta 2 para 1 (parto previo a las 34 SDG), cursa embarazo único de 29.5 semanas de gestación. Acude por contracciones uterinas regulares y dolorosas (4 en 20 minutos) de 3 horas de evolución. Sin fiebre, membranas íntegras, FCF 140 lpm reactiva. Al tacto vaginal: dilatación cervical de 3 cm y borramiento del 80 %. Longitud cervical por ultrasonido transvaginal: 16 mm.

### enarm_voluno_c068_r1 (tratamiento · media)

**Con diagnóstico de amenaza de parto pretérmino (29.5 SDG, membranas íntegras, sin infección ni sufrimiento fetal), ¿cuál es el propósito de la tocólisis (48 h) y cuáles son los tocolíticos de primera elección (junto con el candado de la indometacina)?**

- **A)** Prolongar el embarazo indefinidamente hasta la semana 40 — usar terbutalina IV continua por 4 semanas.
- ✅ **B)** Retrasar el parto 48 horas para completar el esquema de maduración pulmonar fetal (betametasona/dexametasona) y permitir traslado in utero — 1a línea: Nifedipino VO o Atosiban (antagonista de oxitocina); Indometacina solo se permite en <32 SDG (en >=32 SDG está contraindicada por cierre prematuro del conducto arterioso fetal y oligohidramnios).
- **C)** Evitar el uso de corticosteroides — usar sulfato de magnesio como tocolítico de primera elección por 7 días.
- **D)** Realizar cerclaje de emergencia inmediato a las 29.5 SDG con actividad uterina activa.

**Explicación:** La tocólisis NO detiene el parto pretérmino a largo plazo, su meta es ganar 48 horas para administrar corticosteroides antenatales (24-34 SDG) y trasladar a un centro con UCIN. Nifedipino y atosiban son primera línea; la indometacina es eficaz <32 SDG pero está PROSCRITA >=32 SDG por cierre precoz del conducto arterioso fetal y oligohidramnios.

**Descarte de distractores:**
- **A):** Los betamiméticos (terbutalina/ritodrina) causan edema pulmonar, taquicardia e hiperglucemia materna y no se usan en mantenimiento prolongado.
- **C):** El sulfato de magnesio NO es un tocolítico eficaz de elección; su indicación en <32 SDG es NEUROPROTECCIÓN fetal.
- **D):** El cerclaje está contraindicado en presencia de contracciones activas y edad gestacional >=24-26 SDG.

### enarm_voluno_c068_r2 (tratamiento · media)

**Si el trabajo de parto progresa y se estima nacimiento inminente a las 29.5 semanas de gestación (<32 SDG), ¿qué intervención farmacológica materna está indicada específicamente para NEUROPROTECCIÓN fetal (reducir riesgo de parálisis cerebral)?**

- ✅ **A)** Sulfato de magnesio IV (bolo de 4 g IV seguido de 1 g/h hasta el parto o máximo 24 horas) en embarazos <32 SDG con parto inminente.
- **B)** Dexametasona 24 mg IV en bolo único.
- **C)** Vitamina K intramuscular a la madre.
- **D)** Progesterona vaginal 200 mg durante el periodo expulsivo.

**Explicación:** El sulfato de magnesio administrado a la madre ante parto pretérmino inminente antes de las 32 semanas de gestación (GPC IMSS-063-08 / OMS / ACOG) reduce significativamente la incidencia de parálisis cerebral y disfunción motora gruesa en el prematuro.

**Descarte de distractores:**
- **B):** La dexametasona es para maduración pulmonar fetal (6 mg IM c/12 h x 4 dosis), no el agente de neuroprotección aguda intraparto.
- **C):** La vitamina K se aplica al recién nacido tras el nacimiento para prevenir enfermedad hemorrágica neonatal.
- **D):** La progesterona vaginal previene parto pretérmino en pacientes asintomáticas con cérvix corto (<=25 mm) o antecedente previo, no sirve durante parto inminente.

### enarm_voluno_c068_r3 (prevencion · media)

**En una paciente asintomática en su segundo embarazo con antecedente de parto pretérmino espontáneo previo y longitud cervical de 20 mm a las 20 SDG, ¿cuál es la estrategia preventiva demostrada más eficaz?**

- **A)** Reposo absoluto en cama hospitalario desde la semana 20 hasta la 37.
- ✅ **B)** Progesterona vaginal micronizada (200 mg/noche desde las 16-20 SDG hasta la semana 36) y valorar cerclaje cervical si antecedente de incompetencia ístmico-cervical / cérvix <25 mm.
- **C)** Nifedipino profiláctico diario durante 16 semanas.
- **D)** Antibióticos profilácticos mensuales aunque no haya infección.

**Explicación:** La progesterona vaginal micronizada reduce significativamente el parto pretérmino recurrente y en pacientes con cérvix corto (<=25 mm en el segundo trimestre), y el cerclaje se considera cuando coexiste antecedente de parto pretérmino y cérvix <25 mm antes de la semana 24.

**Descarte de distractores:**
- **A):** El reposo absoluto en cama NO reduce el parto pretérmino y aumenta el riesgo de tromboembolia venosa materna.
- **C):** La tocólisis de mantenimiento con nifedipino no mejora resultados neonatales.
- **D):** Los antibióticos profilácticos con membranas íntegras sin infección no previenen parto pretérmino.

## 69. enarm_voluno_c069 — Obstetricia · Ruptura Prematura de Membranas (RPM) y Corioamnionitis (Triple I)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-446-11 Diagnóstico y Tratamiento de la Ruptura Prematura de Membranas Pretérmino · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 26 años con embarazo de 31.0 semanas acude por salida transvaginal súbita de líquido claro abundante que empapó su ropa hace 4 horas, sin contracciones dolorosas. Afebril (36.8 °C), FC materna 82 lpm, FCF 144 lpm, útero no doloroso. Al colocar espejo vaginal estéril se observa salida franca de líquido amniótico a través del orificio cervical (signo de Tarnier/Valsalva positivo), prueba de nitrazina azul (pH alcalino >6.5) y cristalografía en hojas de helecho positiva.

### enarm_voluno_c069_r1 (tratamiento · media)

**Con diagnóstico confirmado de RPM pretérmino a las 31.0 SDG SIN datos de infección ni compromiso fetal, ¿cuál es el manejo correcto?**

- **A)** Realizar tactos vaginales digitales cada 2 horas y cesárea inmediata a las 31 SDG.
- ✅ **B)** Evitar tactos vaginales innecesarios, hospitalizar para manejo expectante vigilado hasta las 34 SDG, administrar esquema de maduración pulmonar (betametasona/dexametasona) Y antibióticos de latencia (ampicilina + eritromicina/azitromicina por 7 días; evitar amoxicilina/clavulanato por riesgo de enterocolitis necrosante neonatal).
- **C)** Egresar a domicilio con reposo y sin antibióticos.
- **D)** Inducir parto inmediatamente con misoprostol sin esteroides.

**Explicación:** En RPM pretérmino sin infección entre las 24 y 33.6 SDG, el manejo expectante hospitalario con esteroides antenatales + antibióticos de latencia (ampicilina IV 48 h -> amoxicilina VO 5 d + eritromicina/azitromicina) prolonga la latencia y reduce sepsis neonatal y corioamnionitis. Se evita el tacto vaginal digital (aumenta infección ascendente) y la amoxicilina/clavulanato (asociada a enterocolitis necrosante en estudio ORACLE).

**Descarte de distractores:**
- **A):** Los tactos digitales repetidos introducen flora vaginal y acortan el periodo de latencia por infección; sin infección ni sufrimiento fetal no se interrumpe a las 31 SDG.
- **C):** La RPM pretérmino requiere vigilancia hospitalaria y antibióticos de latencia, nunca egreso sin antibióticos.
- **D):** A partir de las >=34 SDG (o >=37 SDG en RPM de término) sí se prefiere interrupción sobre manejo expectante prolongado, pero a las 31 SDG se busca maduración pulmonar y ganar semanas.

### enarm_voluno_c069_r2 (complicacion · media)

**Tres días después la paciente presenta fiebre materna de 38.8 °C, taquicardia materna (116 lpm), taquicardia fetal sostenida (172 lpm), hipersensibilidad uterina y líquido amniótico fétido. ¿Cuál es el diagnóstico y la conducta obstétrica obligatoria?**

- **A)** Infección de vías urinarias baja — administrar nitrofurantoína oral y continuar manejo expectante hasta las 34 SDG.
- ✅ **B)** Corioamnionitis clínica (infección intraamniótica / Triple I) — iniciar antibióticos IV de amplio espectro de inmediato (ampicilina + gentamicina; añadir clindamicina o metronidazol si termina en cesárea) e INTERRUMPIR EL EMBARAZO sin importar la edad gestacional (preferentemente vía vaginal si no hay otra contraindicación obstétrica).
- **C)** Corioamnionitis clínica — aplicar tocolíticos para retrasar el parto 7 días mientras actúan los antibióticos.
- **D)** Preeclampsia atípica — iniciar únicamente hidralazina.

**Explicación:** Fiebre materna >=38 °C + taquicardia materna/fetal, dolor uterino o líquido purulento/fétido (criterios de Gibbs/Triple I) diagnostican corioamnionitis. Es contraindicación absoluta de manejo expectante y de tocólisis: se inician antibióticos IV inmediatos (ampicilina + gentamicina) y se resuelve el embarazo (la corioamnionitis por sí sola NO es indicación absoluta de cesárea; se prefiere vía vaginal salvo otra indicación obstétrica).

**Descarte de distractores:**
- **A):** La taquicardia fetal, hipersensibilidad uterina y líquido fétido confirman infección intraamniótica, no cistitis simple.
- **C):** La tocólisis está absolutamente contraindicada en corioamnionitis por riesgo de choque séptico materno y muerte fetal.
- **D):** No hay hipertensión ni proteinuria que expliquen el cuadro séptico.

### enarm_voluno_c069_r3 (diagnostico · facil)

**¿Qué complicación neonatal asociada específicamente a la administración materna de amoxicilina con ácido clavulánico en la RPM pretérmino hace que este fármaco esté contraindicado en los esquemas de latencia?**

- **A)** Estenosis hipertrófica del píloro.
- **B)** Displasia del desarrollo de la cadera.
- **C)** Kernícterus inmediato.
- ✅ **D)** Enterocolitis necrosante (ECN) neonatal.

**Explicación:** El ensayo clínico ORACLE I demostró un incremento significativo en la incidencia de enterocolitis necrosante neonatal cuando se utilizó amoxicilina/clavulanato en RPM pretérmino; por ello las guías indican ampicilina/amoxicilina SIN ácido clavulánico + macrólido (eritromicina o azitromicina).

**Descarte de distractores:**
- **A):** La estenosis pilórica se ha asociado a exposición neonatal directa a eritromicina oral, no a amoxicilina/clavulanato antenatal.
- **B):** La displasia de cadera es mecánica/genética (presentación pélvica, oligohidramnios), no farmacológica.
- **C):** El kernícterus se asocia a desplazamiento de bilirrubina por ceftriaxona o sulfonamidas.

## 70. enarm_voluno_c070 — Obstetricia · Registro Cardiotocográfico (RCTG), Inducción (Bishop) y Distocia de Hombros

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-052-08 Vigilancia y Manejo del Trabajo de Parto en Embarazo de Bajo Riesgo / ACOG RCTG · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 30 años con embarazo de 40.2 semanas y diabetes gestacional se encuentra en fase activa de trabajo de parto con conducción de oxitocina (7 cm de dilatación). El monitor de registro cardiotocográfico (RCTG) muestra línea de base de 145 lpm, variabilidad AUSENTE (<2 lpm) durante 25 minutos y desaceleraciones TARDÍAS recurrentes (inician después del acmé de la contracción y recuperan después de terminar ésta) tras >50 % de las contracciones.

### enarm_voluno_c070_r1 (diagnostico · media)

**¿A qué categoría del sistema NICHD/ACOG corresponde este trazo de RCTG y qué mecanismo fisiopatológico producen las desaceleraciones tardías?**

- **A)** Categoría I (normal) — compresión de la cabeza fetal en el canal de parto.
- **B)** Categoría II (indeterminada) — compresión transitoria del cordón umbilical.
- ✅ **C)** Categoría III (anormal, predictiva de hipoxemia y acidemia fetal) — las desaceleraciones tardías reflejan insuficiencia útero-placentaria con hipoxia fetal.
- **D)** Categoría I — respuesta vagal fisiológica benigna.

**Explicación:** La variabilidad AUSENTE acompañada de desaceleraciones tardías recurrentes, desaceleraciones variables recurrentes o bradicardia sostenida (o un patrón sinusoidal) define RCTG Categoría III (anormal/patológico). Por mecanismo: tempranas = compresión cefálica (benignas); variables = compresión de cordón; tardías = insuficiencia útero-placentaria.

**Descarte de distractores:**
- **A):** La compresión cefálica origina desaceleraciones TEMPRANAS (en espejo con la contracción) y el trazo Categoría I exige variabilidad moderada (6-25 lpm).
- **B):** La compresión del cordón umbilical causa desaceleraciones VARIABLES (caída abrupta en V/W sin relación fija con la contracción).
- **D):** La variabilidad ausente con desaceleraciones tardías recurrentes nunca es un hallazgo benigno.

### enarm_voluno_c070_r2 (tratamiento · media)

**Ante este trazo Categoría III, ¿cuál es la conducta inmediata obligatoria mientras se prepara la interrupción expedita del embarazo?**

- **A)** Aumentar la velocidad de infusión de oxitocina para acelerar el parto.
- ✅ **B)** Reanimación intrauterina inmediata (suspender oxitocina, decúbito lateral izquierdo para descomprimir vena cava, bolo de cristaloide IV, oxígeno suplementario si hipoxemia materna y valorar tocolítico si hay taquisistolia) Y resolución expedita del embarazo (cesárea de urgencia si el parto vaginal no es inminente).
- **C)** Repetir el registro en 4 horas sin modificar la oxitocina.
- **D)** Administrar misoprostol vaginal 50 mcg para completar dilatación.

**Explicación:** El trazo Categoría III exige medidas inmediatas de reanimación fetal intrauterina (suspender oxitocina de inmediato, lateralización izquierda, líquidos IV) y extracción expedita del feto (cesárea urgente si no está en expulsivo instrumentable) para prevenir encefalopatía hipóxico-isquémica.

**Descarte de distractores:**
- **A):** Aumentar oxitocina empeora la hipoperfusión intervellosa y profundiza la acidosis fetal.
- **C):** Observar 4 horas un trazo Categoría III conlleva alto riesgo de óbito fetal o parálisis cerebral.
- **D):** El misoprostol provoca taquisistolia y agrava gravemente la hipoxia fetal.

### enarm_voluno_c070_r3 (tratamiento · media)

**En otro parto de una madre diabética con feto macrosómico, inmediatamente tras salir la cabeza fetal ésta se retrae firmemente contra el periné ('signo de la tortuga') impidiendo la salida del hombro anterior (distocia de hombros). ¿Cuál es la PRIMERA maniobra que debe ejecutarse y cuál está estrictamente PROHIBIDA?**

- ✅ **A)** Primera maniobra: Maniobra de McRoberts (hiperflexión y abducción extrema de los muslos maternos sobre el abdomen) combinada con presión SUPRAPÚBICA (Mazzanti); PROHIBIDA: presión fúndica (maniobra de Kristeller) y tracción cefálica excesiva.
- **B)** Primera maniobra: presión fúndica intensa de Kristeller con dos ayudantes; PROHIBIDA: flexión de piernas.
- **C)** Primera maniobra: fractura inmediata de clavícula bilateral; PROHIBIDA: presión suprapúbica.
- **D)** Primera maniobra: maniobra de Zavanelli (reintroducción cefálica); PROHIBIDA: McRoberts.

**Explicación:** La maniobra de McRoberts (aplana el promontorio sacro y rota la sínfisis púbica liberando el hombro anterior en >40-90 % al combinarse con presión suprapúbica de Mazzanti) es siempre el paso #1 en distocia de hombros (mnemotecnia HELPERR). La presión fúndica (Kristeller) impacta aún más el hombro contra el pubis y puede causar ruptura uterina y lesión del plexo braquial (parálisis de Erb-Duchenne).

**Descarte de distractores:**
- **B):** La presión fúndica está estrictamente prohibida porque enclava más el hombro anterior.
- **C):** La cleidotomía/fractura clavicular es un recurso de último extremo tras fallar maniobras internas (Rubin II, Woods, extracción del brazo posterior).
- **D):** Zavanelli (reintroducir cabeza para cesárea) es la maniobra heroica final cuando todas las demás fracasan.

## 71. enarm_voluno_c071 — Ginecología Oncológica · Cáncer Cervicouterino, VPH y Tamizaje (NOM-014)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-146-08 Prevención y Detección Oportuna del Cáncer Cérvico Uterino / GPC CaCu Invasor · **NOM:** NOM-014-SSA2-1994 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom, salud_publica

> Femenina de 38 años, gesta 3 para 3, inicio de vida sexual a los 17 años, tabaquismo positivo, sin citologías en los últimos 6 años. Acude por sangrado postcoital (sinusorragia) de 4 meses de evolución. A la especuloscopía se observa una lesión exofítica friable de 2.5 cm en labio anterior del cérvix que sangra fácilmente al contacto; el tacto rectovaginal muestra parametrios completamente libres y tercio superior vaginal sin invasión.

### enarm_voluno_c071_r1 (diagnostico · facil)

**¿Qué serotipos de VPH de alto riesgo ocasionan ~70 % de los cánceres cervicouterinos invasores y cuál es la estirpe histológica más frecuente?**

- **A)** VPH 6 y 11 — adenocarcinoma de células claras.
- ✅ **B)** VPH 16 y 18 (siendo el 16 el más frecuente en carcinoma epidermoide y el 18 el más asociado a adenocarcinoma) — estirpe #1: Carcinoma epidermoide (escamoso, ~75-80 %).
- **C)** VPH 1 y 2 — sarcoma botrioides.
- **D)** VPH 31 y 33 únicamente — coriocarcinoma cervical.

**Explicación:** Los genotipos oncogénicos VPH 16 y 18 (cuyas oncoproteínas E6 y E7 inactivan p53 y pRb respectivamente) causan ~70 % de los cánceres cervicouterinos. El carcinoma epidermoide/escamoso representa 75-80 % y el adenocarcinoma 15-20 %.

**Descarte de distractores:**
- **A):** VPH 6 y 11 son de bajo riesgo y causan ~90 % de los condilomas acuminados (verrugas anogenitales) y papilomatosis laríngea.
- **C):** VPH 1 y 2 provocan verrugas cutáneas comunes/plantares.
- **D):** VPH 31/33 son de alto riesgo pero de menor frecuencia que 16 y 18; el coriocarcinoma es trofoblástico.

### enarm_voluno_c071_r2 (estudio_inicial · media)

**Ante una lesión macroscópica cervical visible y sospechosa de cáncer invasor como en esta paciente, ¿cuál es la conducta diagnóstica correcta (y cuál es el esquema de tamizaje poblacional en mujeres sanas en México según la NOM-014)?**

- ✅ **A)** Tomar biopsia directa de la lesión visible (NO conformarse con Papanicolaou que puede dar falso negativo por sangrado/necrosis) para confirmar histología; en mujeres sanas la NOM-014 indica citología de 25 a 64 años (tras 2 anuales negativas, cada 3 años) y prueba molecular de VPH de 35 a 64 años cada 5 años.
- **B)** Tomar solo Papanicolaou y si sale inflamatorio citar en 3 años.
- **C)** Realizar histerectomía total inmediata sin biopsia previa.
- **D)** Solicitar únicamente antígeno CA-125 y ultrasonido pélvico.

**Explicación:** Una lesión cervical macroscópicamente sospechosa SIEMPRE requiere biopsia dirigida inmediata (el Papanicolaou es prueba de tamizaje, no diagnóstica, y tiene falsos negativos ante necrosis/sangrado). En población sana asintomática en México (NOM-014 / programa nacional), se tamiza con citología a los 25-34 años (cada 3 años tras 2 anuales negativas) y prueba de VPH-AR cada 5 años de los 35 a 64 años.

**Descarte de distractores:**
- **B):** Confiar en un Papanicolaou negativo ante un tumor visible retrasa mortalmente el diagnóstico de cáncer invasor.
- **C):** Nunca se practica histerectomía oncológica sin confirmación histopatológica ni estadificación FIGO previa.
- **D):** CA-125 se asocia a cáncer epitelial de ovario, no a CaCu.

### enarm_voluno_c071_r3 (tratamiento · dificil)

**Si la biopsia confirma carcinoma epidermoide invasor de 2.5 cm confinado al cérvix (FIGO IB2) con parametrios libres, ¿cuál es el tratamiento curativo estándar frente a un estadio localmente avanzado con invasión parametrial (FIGO IIB)?**

- **A)** En ambos estadios basta con crioterapia ambulatoria.
- **B)** En estadio temprano (IB2) se administra quimioterapia paliativa solamente; en IIB se realiza conización.
- ✅ **C)** En estadio temprano (IB1-IB2 sin afección ganglionar/parametrial): histerectomía radical (Piver III / Querleu-Morrow tipo C) con linfadenectomía pélvica bilateral; en estadio localmente avanzado (IIB a IVA): quimiorradioterapia concomitante con cisplatino + braquiterapia (NO cirugía).
- **D)** En estadio IIB se realiza siempre histerectomía simple sin radioterapia.

**Explicación:** El punto de quiebre quirúrgico en CaCu es el compromiso parametrial (estadio IIB): en estadios tempranos confinados al cérvix (<4 cm, IB1-IB2) la histerectomía radical + linfadenectomía es estándar (o traquelectomía radical si desea preservar fertilidad en <=2 cm); a partir de IIB (invasión a parametrios) o tumores voluminosos >=4 cm (IB3), la cirugía se descarta y el tratamiento de elección es quimiorradioterapia concomitante (cisplatino semanal) + braquiterapia.

**Descarte de distractores:**
- **A):** La crioterapia solo trata lesiones intraepiteliales (NIC) seleccionadas, nunca cáncer invasor.
- **B):** Invierte los conceptos terapéuticos de estadios tempranos vs avanzados.
- **D):** La histerectomía simple en estadio IIB deja enfermedad residual en parametrios y empeora gravemente el pronóstico.

## 72. enarm_voluno_c072 — Ginecología Oncológica · Cáncer de Mama (NOM-041-SSA2-2011 y BI-RADS)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-232-09 / IMSS-001-08 Prevención, Tamizaje y Referencia Oportuna de Casos Sospechosos de Cáncer de Mama · **NOM:** NOM-041-SSA2-2011 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom, salud_publica

> Femenina de 52 años, menarca a los 11 años, nuligesta, obesa, sin antecedentes familiares de cáncer. Acude a revisión tras detectar un nódulo duro, indoloro, de bordes irregulares y fijo en el cuadrante superior externo de la mama derecha, con discreta retracción cutánea y una adenopatía axilar ipsilateral móvil. La mastografía bilateral reporta un nódulo espiculado de alta densidad de 2.2 cm con microcalcificaciones pleomórficas agrupadas, clasificado como BI-RADS 5.

### enarm_voluno_c072_r1 (estandar_oro · facil)

**¿Qué probabilidad de malignidad implica una categoría BI-RADS 5 y cuál es el método diagnóstico confirmatorio de elección?**

- ✅ **A)** Probabilidad de malignidad >95 % — biopsia con aguja de corte grueso (Tru-Cut / biopsia core guiada por imagen) que permite histología definitiva e inmunohistoquímica (RE, RP, HER2 y Ki-67).
- **B)** Hallazgo probablemente benigno (<2 %) — repetir mastografía en 6 meses.
- **C)** Estudio incompleto — repetir únicamente con ultrasonido sin biopsia.
- **D)** Hallazgo benigno (0 %) — continuar tamizaje habitual cada 2 años.

**Explicación:** BI-RADS 5 indica hallazgo altamente sugestivo de malignidad (>95 %). El estándar diagnóstico es la biopsia con aguja de corte (Tru-Cut), superior a la BAAF porque aporta arquitectura tisular (distingue carcinoma in situ vs invasor) y permite determinar receptores de estrógeno (RE), progesterona (RP), HER2 y Ki-67 antes de decidir cirugía o quimioterapia neoadyuvante.

**Descarte de distractores:**
- **B):** Probablemente benigno (<2 %) con control a 6 meses corresponde a BI-RADS 3.
- **C):** Estudio incompleto que requiere proyecciones adicionales o ultrasonido es BI-RADS 0.
- **D):** Hallazgo definitivamente benigno es BI-RADS 2.

### enarm_voluno_c072_r2 (prevencion · facil)

**De acuerdo con la NOM-041-SSA2-2011 vigente en México para mujeres de riesgo promedio asintomáticas, ¿a qué edades y con qué periodicidad se recomiendan la autoexploración, el examen clínico mamario y la mastografía de tamizaje?**

- **A)** Mastografía anual obligatoria desde los 25 años en todas las mujeres.
- ✅ **B)** Autoexploración mensual a partir de los 20 años, examen clínico mamario anual a partir de los 25 años y mastografía de tamizaje cada 2 años de los 40 a los 69 años.
- **C)** Únicamente ultrasonido mamario cada 5 años a partir de los 50 años.
- **D)** Mastografía cada 5 años únicamente entre los 55 y 65 años.

**Explicación:** La NOM-041-SSA2-2011 establece tres pilares en población de riesgo promedio: 1) autoexploración mensual desde los 20 años, 2) exploración clínica anual por personal de salud desde los 25 años, y 3) mastografía de tamizaje bienal (cada 2 años) en mujeres de 40 a 69 años (en <35-40 años con lesión palpable el estudio inicial es ultrasonido por alta densidad mamaria).

**Descarte de distractores:**
- **A):** La mastografía de rutina a los 25 años tiene baja sensibilidad por tejido denso e irradiación innecesaria.
- **C):** El ultrasonido no sustituye a la mastografía como prueba poblacional de tamizaje en >=40 años porque no detecta adecuadamente microcalcificaciones.
- **D):** En México el tamizaje inicia a los 40 años cada 2 años hasta los 69 años.

### enarm_voluno_c072_r3 (tratamiento · media)

**La biopsia Tru-Cut confirma carcinoma ductal invasor (subtipo histológico más frecuente, ~75-80 %) con inmunohistoquímica RE positivo (90 %), RP positivo (80 %), HER2 negativo y Ki-67 bajo (subtipo molecular Luminal A). Si en cambio resultara HER2 positivo (+++), ¿qué terapia biológica dirigida ha revolucionado su pronóstico?**

- **A)** Tamoxifeno en monoterapia sin terapia anti-HER2.
- **B)** Rituximab (anti-CD20).
- **C)** Imatinib (inhibidor de tirosina cinasa BCR-ABL).
- ✅ **D)** Trastuzumab (anticuerpo monoclonal anti-HER2, vigilando periódicamente la FEVI por riesgo de cardiotoxicidad reversible); mientras que en Luminal A posmenopáusica la terapia endocrina adyuvante de elección son los inhibidores de aromatasa (anastrozol/letrozol) o tamoxifeno.

**Explicación:** El subtipo Luminal A (RE+/RP+/HER2-/Ki-67 bajo) tiene el mejor pronóstico y responde excelentemente a hormonoterapia (tamoxifeno en premenopáusicas; inhibidores de aromatasa en posmenopáusicas). Los tumores HER2+ se benefician enormemente de anticuerpos anti-HER2 (trastuzumab +/- pertuzumab), recordando vigilar la función ventricular izquierda (ecocardiograma).

**Descarte de distractores:**
- **A):** Omitir terapia dirigida anti-HER2 en un tumor HER2+ aumenta significativamente la recurrencia y mortalidad.
- **B):** Rituximab se usa en linfomas B y leucemia linfocítica crónica (CD20+).
- **C):** Imatinib se usa en leucemia mieloide crónica y tumores GIST.

## 73. enarm_voluno_c073 — Ginecología · Sangrado Uterino Anormal (PALM-COEIN), Cáncer de Endometrio y Ovario

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-322-10 Sangrado Uterino Anormal / GPC Cáncer de Endometrio y Cáncer de Ovario Epitelial · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** salud_publica

> Femenina de 61 años, posmenopáusica desde hace 9 años (sin terapia hormonal de reemplazo), con diabetes mellitus tipo 2, hipertensión arterial, IMC 34 kg/m2 y nuligesta. Acude por sangrado transvaginal escaso intermitente desde hace 6 semanas. El ultrasonido transvaginal reporta útero de tamaño normal con línea endometrial engrosada e irregular de 11 mm.

### enarm_voluno_c073_r1 (estudio_inicial · facil)

**Ante sangrado uterino posmenopáusico con grosor endometrial de 11 mm (>4-5 mm) y múltiples factores de exposición estrogénica sin oposición, ¿cuál es el paso diagnóstico OBLIGATORIO?**

- ✅ **A)** Biopsia de endometrio (cánula de Pipelle en consultorio o histeroscopía con biopsia dirigida, que es el estándar de oro) para descartar hiperplasia endometrial con atipias o adenocarcinoma de endometrio.
- **B)** Iniciar progestágenos cíclicos por 6 meses y revalorar sin biopsia.
- **C)** Tranquilizar a la paciente porque la causa #1 de sangrado posmenopáusico es atrofia y no amerita estudio.
- **D)** Solicitar prueba de embarazo y perfil tiroideo exclusivamente.

**Explicación:** Aunque la causa más frecuente de sangrado posmenopáusico es la atrofia endometrial (grosor <=4 mm), TODO sangrado posmenopáusico con endometrio >4-5 mm (o persistente) obliga a tomar biopsia endometrial (Pipelle o histeroscopía diagnóstica) para descartar cáncer de endometrio (~10-15 % de los sangrados posmenopáusicos; el tipo histológico #1 es adenocarcinoma endometrioide, estrógeno-dependiente).

**Descarte de distractores:**
- **B):** Tratar empíricamente sin biopsia en una posmenopáusica con endometrio de 11 mm retrasa el diagnóstico de cáncer de endometrio.
- **C):** Un endometrio de 11 mm descarta atrofia simple (que mide <=4 mm) y obliga a muestreo histológico.
- **D):** En una mujer de 61 años con 9 años de menopausia, la prioridad absoluta es descartar malignidad endometrial.

### enarm_voluno_c073_r2 (diagnostico · media)

**En la clasificación FIGO PALM-COEIN del Sangrado Uterino Anormal en edad reproductiva, ¿qué significan las siglas estructurales PALM frente a las no estructurales COEIN?**

- **A)** PALM = Prolapso, Amenorrea, Linfoma, Menopausia.
- ✅ **B)** PALM (estructurales): Pólipo, Adenomiosis, Leiomioma, Malignidad/hiperplasia; COEIN (no estructurales): Coagulopatía, disfunción Ovulatoria, Endometrial, Iatrogénica y No clasificada.
- **C)** COEIN = Cáncer, Ovario, Endometriosis, Infección, Neoplasia.
- **D)** PALM aplica únicamente a mujeres embarazadas del primer trimestre.

**Explicación:** El sistema PALM-COEIN (FIGO) ordena las causas de SUA no gestacional: causas estructurales evaluables por imagen/histología (Pólipo, Adenomiosis, Leiomioma, Malignidad e hiperplasia) y no estructurales (Coagulopatía, disfunción Ovulatoria, Endometrial, Iatrogénica y No clasificada).

**Descarte de distractores:**
- **A):** Esas palabras no corresponden al acrónimo oficial FIGO PALM.
- **C):** COEIN corresponde a causas no estructurales (coagulopatía, ovulatoria, endometrial, iatrogénica, no clasificada).
- **D):** PALM-COEIN aplica exclusivamente a mujeres NO embarazadas en edad reproductiva (siempre se descarta embarazo primero).

### enarm_voluno_c073_r3 (diagnostico · media)

**En otra paciente posmenopáusica de 64 años con distensión abdominal progresiva, saciedad temprana, ascitis y una masa anexial compleja bilateral multilocular con papilas sólidas en ultrasonido y CA-125 de 640 U/mL (Índice de Riesgo de Malignidad [RMI] >200), ¿qué neoplasia se sospecha y cuál es su factor protector epidemiológico mejor demostrado?**

- **A)** Teratoma quístico maduro benigno — el tabaquismo es protector.
- ✅ **B)** Cáncer epitelial de ovario (subtipo #1: cistoadenocarcinoma seroso de alto grado) — factores protectores: uso de anticonceptivos orales combinados (reduce riesgo hasta 40-50 %), multiparidad, lactancia materna y salpingectomía bilateral.
- **C)** Tumor de células de la granulosa — la nuliparidad es protectora.
- **D)** Quiste folicular simple funcional — requiere únicamente anticonceptivos por 3 meses.

**Explicación:** Masa anexial sólida/multilocular con ascitis y CA-125 elevado (RMI = U x M x CA-125 >200) en una mujer posmenopáusica sugiere fuertemente cáncer epitelial de ovario (requiere referencia a ginecología oncológica para laparotomía estadificadora/citorreducción + quimioterapia carboplatino/paclitaxel). Todo lo que reduce ovulaciones incesantes (ACO, paridad, lactancia) y la salpingectomía protegen contra el cáncer de ovario.

**Descarte de distractores:**
- **A):** El teratoma maduro (quiste dermoide) es típico de mujeres jóvenes y el tabaquismo no protege contra cáncer de ovario.
- **C):** La nuliparidad es factor de RIESGO (no protector) por mayor número de ciclos ovulatorios.
- **D):** Un quiste folicular funcional ocurre en mujeres premenopáusicas, es unilocular simple sin ascitis ni CA-125 de 640.

## 74. enarm_voluno_c074 — Ginecología Endocrina · Síndrome de Ovario Poliquístico (Rotterdam) y Endometriosis

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-000 / Consenso Internacional SOP (Rotterdam) y GPC Endometriosis · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** salud_publica

> Femenina de 23 años acude por ciclos menstruales irregulares cada 60 a 90 días (oligomenorrea) desde la adolescencia, acné inflamatorio severo en mandíbula y espalda, e hirsutismo en mentón y línea alba (escala Ferriman-Gallwey de 14 puntos). IMC 29.5 kg/m2, acantosis nigricans en cuello. Pruebas previas: prueba de embarazo negativa, TSH normal, prolactina normal y 17-hidroxiprogesterona matutina normal. Sin deseo de embarazo actual.

### enarm_voluno_c074_r1 (diagnostico · facil)

**Descartadas otras causas de hiperandrogenismo/anovulación (hiperplasia suprarrenal no clásica, hiperprolactinemia, hipotiroidismo, Cushing), ¿cuáles son los criterios de Rotterdam para diagnosticar Síndrome de Ovario Poliquístico (SOP)?**

- ✅ **A)** Presencia de al menos 2 de 3 criterios: 1) Oligo/anovulación, 2) Hiperandrogenismo clínico y/o bioquímico, 3) Morfología de ovario poliquístico en ultrasonido (>=20 folículos de 2-9 mm por ovario o volumen ovárico >=10 mL).
- **B)** Únicamente relación LH/FSH >3:1 obligatoria sin síntomas clínicos.
- **C)** Presencia obligatoria de quistes ováricos >5 cm en ambos ovarios más amenorrea.
- **D)** Resistencia a la insulina como único criterio diagnóstico suficiente.

**Explicación:** Los criterios de Rotterdam requieren >=2 de 3 hallazgos (oligoanovulación, hiperandrogenismo clínico/bioquímico y ovarios poliquísticos en USG) tras excluir otros trastornos. Esta paciente ya cumple 2 criterios clínicos claros (oligomenorrea + hirsutismo/acné), por lo que ni siquiera es indispensable el ultrasonido para confirmar el diagnóstico en una mujer adulta.

**Descarte de distractores:**
- **B):** La relación LH/FSH elevada ocurre con frecuencia pero NO forma parte de los criterios diagnósticos de Rotterdam.
- **C):** Los folículos del SOP son pequeños (2-9 mm) y periféricos, nunca quistes funcionales gigantes >5 cm.
- **D):** La resistencia a la insulina es frecuente en SOP (y exige tamizaje metabólico con CTOG/lípidos) pero no es criterio diagnóstico.

### enarm_voluno_c074_r2 (tratamiento · media)

**Como la paciente NO busca embarazo actualmente, ¿cuál es el tratamiento de primera línea para regular el ciclo, proteger el endometrio contra hiperplasia/cáncer y mejorar el hiperandrogenismo (y cuál es el inductor de ovulación de primera elección si en el futuro busca embarazo)?**

- ✅ **A)** Sin deseo de embarazo: cambios en estilo de vida (pérdida 5-10 % peso) + anticonceptivos orales combinados (suprimen LH/andrógenos, elevan SHBG y protegen el endometrio); Con deseo de embarazo: LETROZOL (inhibidor de aromatasa) como inductor de ovulación de 1a elección (superior a clomifeno).
- **B)** Sin deseo de embarazo: ooforectomía bilateral; Con deseo de embarazo: anticonceptivos combinados.
- **C)** Sin deseo de embarazo: letrozol continuo; Con deseo de embarazo: espironolactona 200 mg/día.
- **D)** Únicamente metformina para el acné y citrato de clomifeno aunque no busque embarazo.

**Explicación:** En SOP sin deseo gestacional la primera línea son modificaciones al estilo de vida + anticonceptivos orales combinados (puede añadirse metformina para perfil metabólico/resistencia a insulina y espironolactona si persiste hirsutismo tras 6 meses con ACO). Cuando busca embarazo, las guías internacionales actuales posicionan al LETROZOL como primera línea de inducción ovulatoria (mayor tasa de nacidos vivos y menor embarazo múltiple que el citrato de clomifeno).

**Descarte de distractores:**
- **B):** La ooforectomía no tiene ningún lugar en el manejo del SOP.
- **C):** La espironolactona es teratogénica (feminización de fetos masculinos) y está contraindicada si se busca embarazo.
- **D):** La metformina es inferior a los ACO para controlar hiperandrogenismo/ciclo y el clomifeno no se da sin deseo de embarazo.

### enarm_voluno_c074_r3 (diagnostico · media)

**En otra paciente de 29 años que consulta por dismenorrea secundaria progresiva incapacitante, dispareunia profunda, disquecia menstrual e infertilidad, con palpación de nódulos dolorosos en ligamentos uterosacros y un quiste ovárico unilocular con ecos internos homogéneos en 'vidrio esmerilado' (endometrioma), ¿cuál es el diagnóstico y el estándar de oro diagnóstico definitivo?**

- **A)** Enfermedad pélvica inflamatoria aguda — cultivo endocervical.
- **B)** Adenomiosis aislada — histerosalpingografía.
- ✅ **C)** Endometriosis pélvica — el estándar de oro definitivo es la visualización directa por laparoscopía con confirmación histopatológica (aunque actualmente se puede iniciar tratamiento médico empírico con AINE + hormonales/progestágenos o ACO continuos sin laparoscopía obligatoria previa).
- **D)** Síndrome de Asherman — radiografía simple de pelvis.

**Explicación:** Dismenorrea secundaria progresiva + dispareunia profunda + infertilidad + nódulos en ligamentos uterosacros + endometrioma en vidrio esmerilado ('quiste de chocolate') son clásicos de endometriosis. La laparoscopía con biopsia sigue siendo el estándar confirmatorio (lesiones en 'quemadura de pólvora'), pero las guías actuales permiten diagnóstico clínico/ecográfico e inicio empírico de AINE + terapia hormonal supresora (ACO continuos o dienogest/DIU-LNG).

**Descarte de distractores:**
- **A):** La EPI cursa con fiebre, secreción purulenta y dolor agudo a la movilización cervical, no endometrioma crónico en vidrio esmerilado.
- **B):** La adenomiosis causa útero globoso agrandado doloroso con sangrado abundante, sin nódulos uterosacros ni endometriomas ováricos típicos.
- **D):** El síndrome de Asherman consiste en sinequias intrauterinas post-legrado que causan amenorrea secundaria.

## 75. enarm_voluno_c075 — Ginecología · Infecciones de Transmisión Sexual (EPI / Sífilis / Vaginitis) y NOM-046 Violencia Sexual

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-072-08 Enfermedad Inflamatoria Pélvica / Guía OMS-CDC ITS · **NOM:** NOM-046-SSA2-2005 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom, salud_publica

> Femenina de 20 años acude al servicio de urgencias 14 horas después de haber sido víctima de violación sexual. Se encuentra consciente, estable hemodinámicamente, sin lesiones traumáticas que pongan en riesgo la vida y con prueba rápida de embarazo basal negativa. Solicita atención médica integral y pregunta si debe presentar primero una denuncia ante el Ministerio Público para recibir profilaxis.

### enarm_voluno_c075_r1 (prevencion · facil)

**De acuerdo con la NOM-046-SSA2-2005 (Violencia familiar, sexual y contra las mujeres) en México, ¿cuál es el paquete obligatorio de atención de urgencia que debe ofrecerse DE INMEDIATO sin condicionarla a denuncia penal previa?**

- **A)** Exigir denuncia formal ante el Ministerio Público antes de entregar cualquier medicamento.
- **B)** Otorgar únicamente analgésicos y referirla a medicina legal en 7 días.
- ✅ **C)** Brindar atención médica/psicológica sin exigir denuncia previa: anticoncepción de emergencia (levonorgestrel dentro de las primeras 72-120 h o DIU de cobre <=5 días), profilaxis postexposición para VIH (dentro de las primeras 72 horas por 28 días), profilaxis antibiótica para ITS (ceftriaxona + azitromicina/doxiciclina + metronidazol), vacunación contra Hepatitis B/tétanos si procede y notificación al Ministerio Público por parte de la unidad (aviso, nunca condicionando atención).
- **D)** Administrar profilaxis para VIH únicamente si han transcurrido más de 7 días desde la agresión.

**Explicación:** La NOM-046-SSA2-2005 obliga a todas las instituciones de salud en México a tratar la violación sexual como URGENCIA MÉDICA sin condicionar la atención a denuncia previa: anticoncepción de emergencia (<=120 h), PPE contra VIH (idealmente <72 h durante 28 días), profilaxis para gonorrea/clamidia/tricomonas, prevención de VHB y acceso a interrupción voluntaria del embarazo si resultara gestante (sin requerir denuncia previa mediante escrito bajo protesta de decir verdad).

**Descarte de distractores:**
- **A):** Condicionar la atención médica de urgencia o profilaxis a presentar denuncia penal viola explícitamente la NOM-046.
- **B):** Esperar 7 días hace perder las ventanas críticas de 72 h para PPE-VIH y 120 h para anticoncepción de emergencia.
- **D):** La profilaxis postexposición contra VIH pierde eficacia después de las 72 horas de exposición.

### enarm_voluno_c075_r2 (tratamiento · media)

**En otra paciente de 24 años que acude con dolor pélvico bilateral, fiebre leve, secreción cervical mucopurulenta y dolor intenso a la movilización cervical y palpación anexial (Enfermedad Pélvica Inflamatoria leve-moderada sin absceso tuboovárico), ¿cuál es el esquema antibiótico ambulatorio estándar de primera línea (CDC / GPC) para cubrir Neisseria gonorrhoeae, Chlamydia trachomatis y anaerobios?**

- ✅ **A)** Ceftriaxona 500 mg IM dosis única + Doxiciclina 100 mg VO cada 12 horas por 14 días + Metronidazol 500 mg VO cada 12 horas por 14 días (y tratar a las parejas sexuales de los últimos 60 días).
- **B)** Fluconazol 150 mg dosis única vía oral.
- **C)** Penicilina G benzatínica 2.4 millones UI dosis única IM.
- **D)** Ciprofloxacino 500 mg dosis única por resistencia nula de gonococo.

**Explicación:** El esquema ambulatorio estándar actual para EPI (CDC 2021 / GPC) es Ceftriaxona 500 mg IM dosis única (cubre N. gonorrhoeae) + Doxiciclina 100 mg VO c/12 h x 14 días (cubre C. trachomatis) + Metronidazol 500 mg VO c/12 h x 14 días (cubre anaerobios/vaginosis bacteriana asociada). En casos graves, embarazo, absceso tuboovárico o intolerancia oral se hospitaliza con esquema IV (cefotetan/cefoxitina o clindamicina + gentamicina / ceftriaxona + doxiciclina + metronidazol).

**Descarte de distractores:**
- **B):** Fluconazol solo trata candidiasis vulvovaginal.
- **C):** La penicilina benzatínica 2.4 M UI IM dosis única es el tratamiento de primera elección para SÍFILIS primaria/secundaria/latente temprana (Treponema pallidum), no para EPI.
- **D):** Las fluoroquinolonas dejaron de recomendarse para gonorrea por altas tasas de resistencia.

### enarm_voluno_c075_r3 (diagnostico · facil)

**Para diferenciar rápidamente las 3 causas más frecuentes de vaginitis/vaginosis en primer contacto, ¿qué combinación de hallazgos corresponde a Vaginosis Bacteriana (criterios de Amsel)?**

- **A)** Flujo blanco grumoso 'requesón', prurito intenso, pH vaginal normal (<4.5) y pseudohifas con KOH.
- **B)** Flujo amarillo-verdoso espumoso maloliente, cérvix en 'fresa', pH >4.5 y protozoarios flagelados móviles.
- **C)** Úlcera genital única indurada e indolora de bordes limpios (chancro duro) con adenopatía inguinal indolora.
- ✅ **D)** Flujo blanco-grisáceo homogéneo adherente, pH vaginal >4.5, prueba de aminas (KOH 10 %) positiva con olor a pescado y >=20 % de células clave (clue cells) en frotis; tratamiento de elección: metronidazol (o clindamicina).

**Explicación:** Al menos 3 de 4 criterios de Amsel confirman Vaginosis Bacteriana (disbiosis con predominio de Gardnerella vaginalis y anaerobios): flujo grisáceo homogéneo, pH >4.5, prueba de olor a aminas/pescado positiva con KOH y células clave (células epiteliales tapizadas de cocobacilos). Se trata con metronidazol VO/gel o clindamicina (NO requiere tratar a la pareja masculina).

**Descarte de distractores:**
- **A):** Flujo grumoso en requesón, prurito intenso y pH normal (<4.5) con hifas corresponde a Candidiasis vulvovaginal.
- **B):** Flujo espumoso amarillo-verdoso, cérvix en fresa y flagelados móviles define Tricomoniasis (ITS que SÍ requiere tratar a la pareja con metronidazol).
- **C):** Úlcera indurada indolora (chancro duro) es sífilis primaria por Treponema pallidum.

## 76. enarm_voluno_c076 — Cirugía General · Apendicitis Aguda (Escala de Alvarado y Manejo en Embarazo)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-031-08 / IMSS-049-08 Diagnóstico y Tratamiento de la Apendicitis Aguda · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

> Masculino de 24 años previamente sano acude a urgencias por dolor abdominal de 16 horas de evolución que inició en región periumbilical con anorexia y náusea, y posteriormente migró y se localizó en fosa ilíaca derecha. TA 118/74 mmHg, FC 98 lpm, Temp 38.1 °C. A la exploración física: dolor intenso en punto de McBurney, signo de rebote positivo (Blumberg), signo de Rovsing y signo del psoas positivos. Laboratorios: leucocitos 14,600/mm3 con 84 % de neutrófilos.

### enarm_voluno_c076_r1 (diagnostico · facil)

**¿Cuál es el puntaje en la escala de Alvarado de este paciente y la conducta clínica recomendada?**

- **A)** Alvarado de 4 puntos — alta a domicilio con analgésicos y cita abierta.
- **B)** Alvarado de 6 puntos — observación exclusivamente sin valoración quirúrgica.
- **C)** Alvarado de 7 puntos — realizar colonoscopía diagnóstica de urgencia.
- ✅ **D)** Alvarado de 10 puntos (migración +1, anorexia +1, náusea +1, dolor en FID +2, rebote +1, fiebre +1, leucocitosis +2, neutrofilia/desviación a la izquierda +1) — probabilidad alta de apendicitis aguda; valoración quirúrgica inmediata para apendicectomía.

**Explicación:** La escala de Alvarado (MANTRELS, máximo 10 puntos) otorga 2 puntos al dolor en FID y 2 puntos a leucocitosis >10,000, y 1 punto a cada uno de los otros 6 criterios. Un puntaje >=7-8 en un varón joven con cuadro clásico establece alta probabilidad diagnóstica e indicación de apendicectomía (preferentemente laparoscópica) previa profilaxis antibiótica.

**Descarte de distractores:**
- **A):** Un puntaje de 0-4 se considera bajo riesgo; este paciente reúne los 10 puntos completos.
- **B):** Un puntaje de 5-6 es riesgo intermedio que amerita estudio de imagen y observación hospitalaria.
- **C):** La colonoscopía está contraindicada en sospecha de apendicitis aguda por riesgo de perforación.

### enarm_voluno_c076_r2 (estandar_oro · media)

**En caso de duda diagnóstica, ¿cuál es el estudio de imagen con mayor sensibilidad y especificidad en el adulto no embarazado, frente al estudio inicial de elección en embarazadas y niños?**

- **A)** Radiografía simple de abdomen en todos los grupos de edad.
- ✅ **B)** Adulto no embarazado: Tomografía computarizada (TC) de abdomen y pelvis con contraste (diámetro apendicular >6 mm, pared engrosada, apendicolito, estriación grasa); Niños y embarazadas: Ultrasonido abdominal como primera línea (seguido de Resonancia Magnética sin gadolinio en embarazadas si el USG es no concluyente).
- **C)** Gammagrama con leucocitos marcados en embarazadas.
- **D)** Tomografía con doble contraste como primer estudio obligatorio en el primer trimestre del embarazo.

**Explicación:** La TC contrastada tiene la mayor precisión (>95 %) en adultos no gestantes. En pediatría y embarazo se inicia SIEMPRE con ultrasonido por ausencia de radiación ionizante; si el USG en una embarazada no visualiza el apéndice, el segundo escalón seguro es la RM abdominal sin gadolinio.

**Descarte de distractores:**
- **A):** La radiografía simple de abdomen tiene muy baja sensibilidad y rara vez muestra un apendicolito (<10 %).
- **C):** El gammagrama conlleva radiación nuclear contraindicada en el embarazo y demora el diagnóstico.
- **D):** La TC abdominopélvica irradia al feto y solo se contempla si no existe RM y el beneficio vital supera el riesgo.

### enarm_voluno_c076_r3 (tratamiento · media)

**Respecto a la profilaxis antibiótica y duración del antibiótico en una apendicitis aguda NO perforada (flegmonosa) sometida a apendicectomía laparoscópica, ¿cuál es la conducta correcta?**

- ✅ **A)** Administrar una dosis única de antibiótico profiláctico IV 30-60 minutos antes de la incisión (ej. cefazolina + metronidazol o cefoxitina) y NO continuar antibióticos postoperatorios si se confirma apendicitis no complicada.
- **B)** No administrar antibiótico preoperatorio y prescribir 14 días de carbapenémico al egreso.
- **C)** Iniciar antibiótico IV solo después de cerrar la piel.
- **D)** Dejar siempre drenaje tipo Penrose y doble esquema IV durante 10 días en toda apendicitis simple.

**Explicación:** Una dosis profiláctica IV preincisional (30-60 min antes) cubriendo bacilos Gram negativos y anaerobios reduce significativamente la infección de sitio quirúrgico. En apendicitis no perforada no se requieren antibióticos postoperatorios ni drenajes (en perforada con control de foco adecuado bastan 3-5 días).

**Descarte de distractores:**
- **B):** Omitir la dosis preincisional incrementa la tasa de infección de herida quirúrgica y 14 días de carbapenémico genera resistencia innecesaria.
- **C):** La profilaxis quirúrgica pierde eficacia si se administra después de la incisión/cierre.
- **D):** Los drenajes rutinarios y esquemas prolongados no mejoran desenlaces en apendicitis no perforada.

## 77. enarm_voluno_c077 — Cirugía General · Colecistitis Aguda y Colangitis Aguda (Guías de Tokio TG18)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-237-09 Diagnóstico y Tratamiento de Colecistitis y Colelitiasis / Guías de Tokio TG18 · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

> Femenina de 51 años con obesidad y colelitiasis conocida acude a urgencias por dolor continuo en hipocondrio derecho de 24 horas tras ingesta de alimentos grasosos, fiebre de 38.6 °C y escalofríos. En las últimas 6 horas agrega ictericia conjuntival progresiva, confusión mental y TA de 82/50 mmHg, FC 122 lpm. Exploración: dolor a la palpación en hipocondrio derecho con signo de Murphy dudoso por alteración del estado de alerta. Laboratorios: leucocitos 19,200/mm3, bilirrubina total 6.4 mg/dL (directa 5.1 mg/dL), fosfatasa alcalina 410 U/L, GGT 380 U/L, creatinina 2.1 mg/dL, plaquetas 92,000/mm3. Ultrasonido: dilatación del colédoco de 11 mm con lito impactado distal.

### enarm_voluno_c077_r1 (diagnostico · facil)

**¿Qué síndrome clínico completo presenta esta paciente y qué grado de gravedad le corresponde según las Guías de Tokio (TG18)?**

- **A)** Cólico biliar simple — manejo ambulatorio con antiespasmódicos.
- **B)** Colecistitis aguda Grado I (leve) — sin compromiso de vía biliar principal.
- **C)** Hepatitis viral aguda fulminante — sin obstrucción biliar.
- ✅ **D)** Colangitis aguda grave Grado III (TG18) manifestada con la PÉNTADA DE REYNOLDS completa (fiebre, ictericia, dolor en HD [tríada de Charcot] + hipotensión/choque + alteración del estado mental) y disfunción orgánica múltiple.

**Explicación:** La tríada de Charcot (fiebre + ictericia + dolor en CSD) más hipotensión y alteración neurológica conforma la péntada de Reynolds, diagnóstica de colangitis aguda supurativa grave (Grado III TG18 por disfunción cardiovascular, neurológica, renal y hematológica con obstrucción demostrada del colédoco).

**Descarte de distractores:**
- **A):** El cólico biliar es transitorio (<6 h), sin fiebre, sin leucocitosis y sin ictericia ni choque.
- **B):** La colecistitis aguda pura no obstruye el colédoco ni produce hiperbilirrubinemia directa severa con dilatación de colédoco de 11 mm.
- **C):** El patrón bioquímico es claramente colestásico (FA/GGT/BD muy elevadas) con dilatación ductal y lito en colédoco.

### enarm_voluno_c077_r2 (tratamiento · media)

**Además de reanimación hemodinámica inmediata con cristaloides, vasopresores y antibióticos IV de amplio espectro (ej. piperacilina/tazobactam o cefepime + metronidazol), ¿cuál es el procedimiento terapéutico URGENTE de primera elección que salva la vida de esta paciente?**

- ✅ **A)** Descompresión y drenaje biliar URGENTE mediante Colangiopancreatografía Retrógrada Endoscópica (CPRE) con esfinterotomía y extracción de lito/colocación de prótesis biliar.
- **B)** Colecistectomía abierta de urgencia sin descomprimir la vía biliar principal.
- **C)** Ácido ursodesoxicólico vía oral por 6 meses para disolver el lito.
- **D)** Observación médica por 7 días antes de considerar drenaje biliar.

**Explicación:** En colangitis aguda Grado III (TG18), los antibióticos solos no penetran adecuadamente en una vía biliar obstruida a alta presión; el drenaje biliar urgente por CPRE (o drenaje biliar transhepático percutáneo si la CPRE falla o no está disponible) es obligatorio tras la estabilización hemodinámica inicial.

**Descarte de distractores:**
- **B):** Operar de urgencia una colangitis en choque séptico conlleva altísima mortalidad y la colecistectomía sola no destapa el colédoco.
- **C):** El ácido ursodesoxicólico tarda meses y es completamente inútil en colangitis aguda séptica.
- **D):** Retrasar el drenaje biliar en colangitis Grado III dispara la mortalidad por choque séptico.

### enarm_voluno_c077_r3 (diagnostico · facil)

**En contraste, en una paciente estable con sospecha de colecistitis aguda litiásica no complicada (sin ictericia ni colédoco dilatado), ¿cuál es el estudio inicial de elección, sus hallazgos ecográficos clásicos y el momento ideal de la colecistectomía laparoscópica?**

- **A)** Gammagrama HIDA como primer estudio en todos los casos — cirugía diferida 6 meses.
- ✅ **B)** Ultrasonido de hígado y vías biliares (signo de Murphy ecográfico positivo, pared vesicular engrosada >=4-5 mm, líquido perivesicular, litos y distensión vesicular) — colecistectomía laparoscópica TEMPRANA (idealmente dentro de las primeras 72 horas a 7 días del inicio del cuadro).
- **C)** Colangiorresonancia obligatoria antes del ultrasonido — manejo solo con antibióticos orales.
- **D)** Radiografía simple de abdomen — el 90 % de los litos biliares son radiopacos.

**Explicación:** El ultrasonido abdominal es el estudio inicial de elección en colecistitis aguda (el HIDA es el estándar de oro más sensible si el USG es dudoso). En Grado I y II (TG18) la colecistectomía laparoscópica temprana (<72 h / en el mismo ingreso) reduce estancia hospitalaria, costos y recurrencias frente a la diferida.

**Descarte de distractores:**
- **A):** El HIDA se reserva para casos equívocos cuando el ultrasonido no es concluyente.
- **C):** La colangiorresonancia se indica ante sospecha intermedia de coledocolitiasis, no como primer estudio de colecistitis simple.
- **D):** Solo ~10-15 % de los litos biliares son radiopacos en radiografía simple (la mayoría son de colesterol radiolúcidos).

## 78. enarm_voluno_c078 — Cirugía General · Pancreatitis Aguda Biliar (Atlanta, BISAP y Manejo Temprano)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC SS-239-09 Diagnóstico y Tratamiento de Pancreatitis Aguda / Criterios Revisados de Atlanta · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

> Femenina de 47 años con colelitiasis previa acude por dolor epigástrico terebrante intenso irradiado en cinturón hacia la espalda, acompañado de náusea y vómito incoercible de 10 horas de evolución. TA 114/70 mmHg, FC 106 lpm, FR 22 rpm, Temp 37.5 °C, SpO2 96 %. Exploración: dolor intenso a la palpación en epigastrio sin equimosis periumbilical ni en flancos. Laboratorios: lipasa sérica 1,840 U/L (LSN 60 U/L), ALT 210 U/L, leucocitos 14,200/mm3, BUN 18 mg/dL, creatinina 0.9 mg/dL, hematocrito 43 %.

### enarm_voluno_c078_r1 (diagnostico · facil)

**Con el cuadro clínico y el nivel de lipasa (>3 veces el límite superior normal), ¿necesita esta paciente una tomografía abdominal contrastada HOY (a las 10 horas de inicio) para confirmar el diagnóstico de pancreatitis aguda?**

- **A)** Sí, la TC contrastada en las primeras 12 horas es obligatoria para hacer el diagnóstico.
- **B)** Sí, porque la lipasa no tiene validez diagnóstica y debe esperarse amilasa urinaria.
- ✅ **C)** No, el diagnóstico ya está confirmado con 2 de 3 criterios de Atlanta (dolor típico + lipasa >=3x LSN); la TC contrastada (índice de Balthazar/CTSI) se reserva para duda diagnóstica o falta de mejoría/deterioro clínico después de las 72-96 horas (cuando la necrosis pancreática ya es delimitable).
- **D)** No, pero debe realizarse CPRE urgente en las primeras 6 horas aunque no tenga colangitis ni ictericia.

**Explicación:** La pancreatitis aguda requiere >=2 de 3 criterios de Atlanta: 1) dolor abdominal típico, 2) lipasa o amilasa >=3x LSN (lipasa es más sensible y específica y permanece elevada más tiempo), 3) imagen compatible. Hacer TC antes de 48-72 h subestima la necrosis pancreática y expone innecesariamente a contraste/radiación.

**Descarte de distractores:**
- **A):** La TC precoz (<48-72 h) NO se indica en pancreatitis clara y empeora la eficiencia diagnóstica de necrosis.
- **B):** La lipasa es el marcador bioquímico de elección, superior a la amilasa.
- **D):** La CPRE urgente (<24 h) en pancreatitis biliar se indica SOLO si coexiste colangitis aguda u obstrucción biliar persistente demostrada.

### enarm_voluno_c078_r2 (tratamiento · media)

**¿Cuál es el manejo médico inicial basado en evidencia actual (ensayo WATERFALL / guías ACG-GPC) respecto a líquidos IV, antibióticos y nutrición en esta pancreatitis aguda leve?**

- ✅ **A)** Reanimación hídrica MODERADA guiada por metas con cristaloide balanceado (Ringer Lactato / Hartmann; 1.5 mL/kg/h, bolo de 10 mL/kg solo si hipovolemia), analgesia adecuada, SIN antibióticos profilácticos y reinicio temprano de la vía oral (dieta blanda baja en grasas) en cuanto ceda el dolor/vómito (24-48 h).
- **B)** Reanimación ultramasiva fija de 8 litros de solución salina 0.9 % en 24 h + imipenem profiláctico + ayuno estricto por 10 días.
- **C)** Nutrición parenteral total desde el día 1 en toda pancreatitis leve.
- **D)** Evitar completamente opioides porque el espasmo del esfínter de Oddi empeora la mortalidad demostrada.

**Explicación:** El ensayo WATERFALL demostró que la hidratación agresiva excesiva incrementa la sobrecarga de volumen sin mejorar resultados; se prefiere Ringer Lactato/Hartmann a tasa moderada guiada por metas. NO se indican antibióticos profilácticos en pancreatitis aguda (ni siquiera en necrosis estéril; solo en infección demostrada/sospechada). La nutrición oral/enteral temprana protege la barrera mucosa intestinal y reduce infecciones frente al ayuno prolongado o NPT.

**Descarte de distractores:**
- **B):** La sobrecarga hídrica con NaCl 0.9 % causa acidosis hiperclorémica y edema pulmonar, y los antibióticos profilácticos no reducen mortalidad.
- **C):** La nutrición enteral/oral siempre es superior a la parenteral total salvo íleo paralítico severo o intolerancia absoluta.
- **D):** No existe evidencia clínica de que morfina u otros opioides empeoren el pronóstico de la pancreatitis aguda.

### enarm_voluno_c078_r3 (prevencion · media)

**Confirmada la etiología biliar (ultrasonido con colelitiasis y ALT elevada >3x LSN) y habiendo resuelto su pancreatitis aguda LEVE al día 4, ¿cuándo debe realizarse la colecistectomía laparoscópica?**

- **A)** Diferirla 6 meses en consulta externa.
- **B)** No operarla a menos que presente 3 episodios de pancreatitis.
- **C)** Realizar únicamente esfinterotomía endoscópica y dejar la vesícula con litos.
- ✅ **D)** Durante el MISMO internamiento índice antes del egreso hospitalario (reduce drásticamente la recurrencia de pancreatitis biliar y complicaciones biliares).

**Explicación:** En pancreatitis aguda biliar LEVE, la colecistectomía laparoscópica en la misma hospitalización índice (ensayo PONCHO y guías actuales) previene recaídas frecuentes (hasta 25-30 % en las siguientes semanas) sin aumentar complicaciones quirúrgicas. En pancreatitis necrotizante grave se difiere (~6 semanas) hasta que resuelva la inflamación o se organicen colecciones.

**Descarte de distractores:**
- **A):** Diferirla semanas o meses se asocia a alta tasa de reingresos por pancreatitis biliar recurrente potencialmente grave.
- **B):** Un solo episodio de pancreatitis biliar ya es indicación absoluta de colecistectomía.
- **C):** La esfinterotomía sola sin colecistectomía se reserva únicamente para pacientes inoperables con altísimo riesgo quirúrgico.

### enarm_voluno_c078_r4 (complicacion · dificil)

**¿Qué diferencia define una pancreatitis aguda GRAVE según los criterios revisados de Atlanta y qué signos cutáneos clásicos indican hemorragia retroperitoneal?**

- **A)** Amilasa >1,000 U/L únicamente — signo de Murphy y signo de Rovsing.
- ✅ **B)** Falla orgánica PERSISTENTE (>48 horas en sistema cardiovascular, respiratorio o renal, puntaje Marshall >=2) — signos hemorrágicos retroperitoneales: equimosis periumbilical (signo de CULLEN) y equimosis en flancos (signo de GREY TURNER).
- **C)** Dolor mayor a 24 horas — signo de Courvoisier-Terrier.
- **D)** Leucocitosis >12,000/mm3 — signo de Blumberg.

**Explicación:** Según Atlanta revisado: Leve = sin falla orgánica ni complicaciones; Moderadamente grave = falla orgánica transitoria (<48 h) o complicaciones locales; Grave = falla orgánica PERSISTENTE (>48 h). Los signos de Cullen (periumbilical) y Grey Turner (flancos) traducen pancreatitis necrohemorrágica con disección hemática retroperitoneal (mal pronóstico).

**Descarte de distractores:**
- **A):** Las cifras absolutas de amilasa o lipasa NO se correlacionan con la gravedad ni el pronóstico de la pancreatitis.
- **C):** Courvoisier-Terrier (vesícula palpable indolora + ictericia progresiva) sugiere neoplasia periampular / cabeza de páncreas.
- **D):** La leucocitosis leve o el rebote no definen por sí solos pancreatitis grave de Atlanta.

## 79. enarm_voluno_c079 — Cirugía General · Diverticulitis Aguda (Hinchey) y Obstrucción Intestinal (Bologna)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-212-09 Enfermedad Diverticular del Colon / Guías de Bolonia Obstrucción Intestinal por Adherencias · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

> Masculino de 64 años con dieta baja en fibra y estreñimiento crónico acude a urgencias por 48 horas de dolor constante en fosa ilíaca izquierda ('apendicitis del lado izquierdo'), fiebre de 38.4 °C y náusea. TA 124/76 mmHg, FC 94 lpm. Abdomen con dolor localizado y defensa muscular leve en cuadrante inferior izquierdo, sin irritación peritoneal difusa. Laboratorios: leucocitos 15,100/mm3. La tomografía abdominal contrastada muestra divertículos en colon sigmoides con engrosamiento parietal, estriación de la grasa pericólica y un absceso pericólico confinado de 2.5 cm sin aire libre ni líquido libre pélvico.

### enarm_voluno_c079_r1 (diagnostico · media)

**De acuerdo con la clasificación de Hinchey modificada, ¿en qué estadio se encuentra el paciente y cuál es la conducta terapéutica inicial?**

- **A)** Hinchey IV (peritonitis fecal generalizada) — cirugía de Hartmann urgente.
- **B)** Hinchey III (peritonitis purulenta difusa) — laparotomía inmediata.
- ✅ **C)** Hinchey Ib (absceso pericólico pequeño <3-4 cm) — manejo conservador hospitalario con antibióticos IV cubriendo Gram negativos y anaerobios (ej. ceftriaxona + metronidazol o piperacilina/tazobactam), líquidos IV y reposo intestinal (drenaje percutáneo guiado por TC si el absceso mide >=3-4 cm).
- **D)** Hinchey II (absceso pélvico distante) — colonoscopía urgente hoy mismo para drenar el absceso.

**Explicación:** Hinchey I corresponde a flemón (Ia) o absceso pericólico confinado (Ib). Los abscesos pericólicos pequeños (<3-4 cm) suelen responder a antibioticoterapia IV sola, mientras los >=4 cm (o Hinchey II pélvico/retroperitoneal) se manejan con drenaje percutáneo guiado por TC + antibióticos IV. Hinchey III (peritonitis purulenta) y IV (fecal) requieren cirugía de urgencia.

**Descarte de distractores:**
- **A):** No hay perforación libre, aire libre ni peritonitis fecal generalizada (Hinchey IV).
- **B):** No existe líquido purulento difuso en cavidad peritoneal (Hinchey III).
- **D):** La colonoscopía está CONTRAINDICADA durante el episodio agudo de diverticulitis por alto riesgo de perforación iatrogénica.

### enarm_voluno_c079_r2 (estudio_inicial · media)

**Una vez resuelto completamente el episodio agudo de diverticulitis complicada, ¿qué estudio endoscópico debe programarse y en qué plazo para descartar cáncer colorrectal oculto?**

- ✅ **A)** Colonoscopía total diferida a las 6 a 8 semanas posteriores a la resolución del cuadro agudo (si no se ha realizado una reciente de calidad).
- **B)** Colonoscopía inmediata a las 24 horas del ingreso.
- **C)** Colon por enema con bario durante la fase febril aguda.
- **D)** No requiere ningún seguimiento endoscópico después de un episodio de diverticulitis complicada.

**Explicación:** Hasta un 8-11 % de los pacientes con diverticulitis complicada (absceso/perforación) pueden tener un adenocarcinoma colorrectal subyacente en el segmento afectado; por ello se programa colonoscopía diagnóstica diferida 6 a 8 semanas después de desinflamar el colon.

**Descarte de distractores:**
- **B):** Insuflar aire durante la inflamación aguda puede perforar un divertículo o romper un absceso contenido.
- **C):** El enema de bario está proscrito en diverticulitis aguda por riesgo de peritonitis química por bario.
- **D):** Omitir la colonoscopía diferida tras diverticulitis complicada deja pasar neoplasias de colon.

### enarm_voluno_c079_r3 (diagnostico · facil)

**En otro paciente de 55 años con antecedente de apendicectomía hace 10 años que acude con dolor abdominal cólico, vómito fecaloide, distensión abdominal, ausencia de canalización de gases y niveles hidroaéreos centrales en 'pila de monedas' en radiografía, ¿cuál es la causa #1 de obstrucción de intestino delgado en adultos (y la causa #1 en pacientes SIN cirugías previas)?**

- ✅ **A)** Causa #1 global: bridas/adherencias postquirúrgicas (~60-70 %); Causa #1 en abdomen virgen (sin cirugías previas): hernias de la pared abdominal encarceladas/estranguladas.
- **B)** Causa #1 global: vólvulo de sigmoides; Sin cirugías previas: bezoares.
- **C)** Causa #1 global: invaginación intestinal; Sin cirugías previas: divertículo de Meckel.
- **D)** Causa #1 global: cáncer de colon; Sin cirugías previas: íleo biliar.

**Explicación:** En el adulto las adherencias/bridas postquirúrgicas ocasionan 60-70 % de las obstrucciones de intestino delgado; cuando el paciente no tiene cirugías previas (abdomen virgen), la causa más frecuente son las hernias encarceladas (siempre explorar regiones inguinocrurales y umbilical). En intestino GRUESO la causa #1 en adultos es el cáncer colorrectal.

**Descarte de distractores:**
- **B):** El vólvulo de sigmoides produce obstrucción de intestino GRUESO ('signo del grano de café'), no de delgado.
- **C):** La invaginación intestinal es la causa clásica de obstrucción en lactantes de 6 a 24 meses, no en adultos.
- **D):** El cáncer colorrectal es la causa #1 de obstrucción de intestino grueso, no de delgado.

## 80. enarm_voluno_c080 — Cirugía General · Hernias de la Región Inguinocrural y Úlcera Péptica Perforada

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-015-08 Diagnóstico y Tratamiento de Hernias Inguinales y Femorales / GPC Abdomen Agudo · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

> Femenina de 68 años multípara acude a urgencias por aumento de volumen doloroso, irreductible, indurado y con eritema cutáneo debajo del ligamento inguinal derecho de 8 horas de evolución, acompañado de náusea, vómito biliar, fiebre de 38.3 °C y taquicardia de 112 lpm. Laboratorios: leucocitos 16,400/mm3 y lactato sérico de 3.4 mmol/L.

### enarm_voluno_c080_r1 (diagnostico · media)

**Por su localización por DEBAJO del ligamento inguinal en una mujer mayor y los datos de eritema, fiebre, leucocitosis y lactato elevado, ¿cuál es el diagnóstico preciso y qué maniobra está estrictamente CONTRAINDICADA?**

- **A)** Hernia inguinal directa reductible — indicar faja de soporte y alta.
- ✅ **B)** Hernia femoral (crural) ESTRANGULADA (es la hernia con MAYOR riesgo de incarceración y estrangulación por su anillo rígido) — está estrictamente CONTRAINDICADA la taxis (reducción manual forzada) por riesgo de reintroducir un asa necrótica/perforada a la cavidad abdominal; requiere cirugía de urgencia.
- **C)** Adenopatía inguinal reactiva — drenaje con aguja fina en consultorio.
- **D)** Hernia inguinal indirecta no complicada — reducción manual forzada bajo sedación y alta.

**Explicación:** Las hernias femorales (crurales) protruyen por el anillo femoral por debajo del ligamento inguinal y mediales a la vena femoral; aunque la hernia más frecuente en ambos sexos sigue siendo la inguinal indirecta, la femoral es proporcionalmente más común en mujeres y tiene la mayor tasa de estrangulación. Ante signos de estrangulación (dolor intenso, eritema, fiebre, taquicardia, leucocitosis, lactato alto) la reducción manual (taxis) está PROHIBIDA y se opera de urgencia.

**Descarte de distractores:**
- **A):** Las hernias inguinales directas salen por el triángulo de Hesselbach (medial a vasos epigástricos inferiores) por encima del ligamento inguinal y rara vez se estrangulan.
- **C):** Puncionar una hernia femoral estrangulada perforaría el intestino contenido.
- **D):** Reintroducir manualmente un asa isquémica/necrótica causa peritonitis fecal mortal.

### enarm_voluno_c080_r2 (tratamiento · facil)

**En una hernia inguinal primaria unilateral NO complicada en un adulto (reparación electiva abierta), ¿cuál es la técnica quirúrgica estándar de oro con menor tasa de recurrencia?**

- **A)** Técnica de Bassini con tensión sin malla.
- **B)** Técnica de Shouldice exclusivamente en todos los hospitales.
- ✅ **C)** Técnica de Lichtenstein (hernioplastia libre de tensión con colocación de malla protésica de polipropileno); o abordaje laparoscópico (TAPP/TEP) especialmente preferido en hernias bilaterales o recidivantes.
- **D)** Cierre simple del anillo externo con sutura absorbible.

**Explicación:** La plastia libre de tensión con malla (técnica de Lichtenstein en abordaje abierto, o TAPP/TEP laparoscópico en hernias bilaterales, recidivantes o en mujeres por mayor riesgo de hernia femoral oculta) constituye el estándar de oro por reducir recurrencia a <1-2 %.

**Descarte de distractores:**
- **A):** Las técnicas con tensión (Bassini, McVay) tienen mayores tasas de recurrencia y dolor postoperatorio (solo se consideran si hay contaminación fecal severa donde no se coloca malla sintética).
- **B):** Shouldice es una técnica anatómica compleja de centro especializado, no el estándar universal con malla.
- **D):** El cierre simple sin plastia de pared ni malla tiene recurrencia inaceptablemente alta.

### enarm_voluno_c080_r3 (diagnostico · facil)

**En otro paciente de 49 años consumidor crónico de ketorolaco que acude por dolor epigástrico súbito 'en puñalada', abdomen en madera (rigidez difusa involuntaria) y pérdida de la matidez hepática a la percusión (signo de Jobert), con radiografía de tórax de pie mostrando aire libre subdiafragmático bilateral (neumoperitoneo), ¿cuál es el diagnóstico y tratamiento quirúrgico clásico?**

- **A)** Pancreatitis aguda leve — manejo médico conservador.
- **B)** Cólico renal bilateral — litotricia extracorpórea.
- **C)** Colecistitis crónica litiásica — antibiótico oral y consulta externa.
- ✅ **D)** Perforación de víscera hueca por úlcera péptica perforada — reanimación, IBP IV, antibióticos de amplio espectro y cirugía de urgencia con cierre primario y parche de epiplón (parche de Graham) + lavado peritoneal y erradicación posterior de H. pylori.

**Explicación:** Dolor súbito transfictivo + abdomen en tabla + signo de Jobert (timpanismo sobre área hepática) + neumoperitoneo en Rx de tórax en bipedestación confirman perforación de víscera hueca (clásicamente úlcera duodenal/gástrica por AINE/H. pylori). El tratamiento de urgencia es cierre quirúrgico con parche de epiplón de Graham (laparoscópico o abierto), lavado y terapia antiulcerosa/antibiótica.

**Descarte de distractores:**
- **A):** La pancreatitis no produce neumoperitoneo libre subdiafragmático.
- **B):** La nefrolitiasis causa dolor cólico en flanco irradiado a ingle sin abdomen en madera ni aire libre.
- **C):** La colecistitis crónica no causa peritonitis generalizada con neumoperitoneo.

## 81. enarm_voluno_c081 — Trauma ATLS · Neumotórax a Tensión, Hemotórax Masivo y Choque Hemorrágico

**Troncal:** cx · **Idioma:** es · **GPC:** Manual ATLS 10a edición (ACS) / GPC IMSS-447-11 Trauma de Tórax · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 27 años tras accidente en motocicleta de alta velocidad ingresa a sala de choque con disnea severa, agitación y cianosis. TA 76/48 mmHg, FC 134 lpm, FR 34 rpm, SpO2 82 %. A la exploración física presenta ingurgitación yugular marcada, desviación de la tráquea hacia la izquierda, abolición completa del murmullo vesicular e hipertimpanismo a la percusión en el hemitórax derecho.

### enarm_voluno_c081_r1 (tratamiento · facil)

**Con el diagnóstico clínico de neumotórax a tensión derecho, ¿cuál es la conducta INMEDIATA obligatoria y el sitio anatómico actualizado en adultos según ATLS 10a edición?**

- **A)** Solicitar primero radiografía portátil de tórax para confirmar colapso pulmonar antes de intervenir.
- **B)** Realizar pericardiocentesis subxifoidea de emergencia.
- **C)** Intubar inmediatamente con presión positiva alta sin descomprimir el tórax.
- ✅ **D)** Descompresión torácica inmediata (NO esperar radiografía) con aguja/catéter grueso o toracostomía digital en el 4o o 5o espacio intercostal justo anterior a la línea axilar media en adultos (en niños se mantiene 2o EIC línea medioclavicular), seguida de colocación de sonda endopleural.

**Explicación:** El neumotórax a tensión es un diagnóstico 100 % CLÍNICO que mata por choque obstructivo (desplazamiento mediastinal que colapsa venas cavas); jamás debe retrasarse por una radiografía. ATLS 10a ed. actualizó el sitio preferido de descompresión en adultos al 4o-5o EIC ligeramente anterior a la línea axilar media (menor espesor de pared torácica y menor tasa de falla que el 2o EIC medioclavicular).

**Descarte de distractores:**
- **A):** Esperar una radiografía en un paciente con choque obstructivo por neumotórax a tensión provoca paro cardíaco.
- **B):** La pericardiocentesis es para taponamiento cardíaco (tríada de Beck: hipotensión, ingurgitación yugular y ruidos velados, pero CON murmullo vesicular bilateral presente).
- **C):** La ventilación con presión positiva sin descomprimir el neumotórax a tensión empeora inmediatamente el colapso mediastinal.

### enarm_voluno_c081_r2 (tratamiento · media)

**Si en lugar de hipertimpanismo presentara matidez basal derecha y al colocar la sonda endopleural drenan 1,650 mL de sangre fresca de inmediato (o persiste un gasto >200 mL/hora durante 2-4 horas con inestabilidad), ¿cuál es el diagnóstico y la conducta definitiva?**

- **A)** Hemotórax simple — pinzar la sonda endopleural para que no siga sangrando.
- **B)** Contusión pulmonar leve — únicamente fisioterapia respiratoria.
- ✅ **C)** Hemotórax masivo — restitución balanceada de volumen/hemoderivados (1:1:1) y TORACOTOMÍA URGENTE para control quirúrgico de la hemorragia.
- **D)** Quilotórax traumático — ayuno y octreótide IV.

**Explicación:** Se define hemotórax masivo por drenaje inicial >=1,500 mL de sangre al colocar el tubo torácico, o gasto continuo >=200 mL/h durante 2 a 4 horas, o necesidad persistente de transfusiones para mantener estabilidad. Constituye indicación absoluta de toracotomía urgente (y nunca debe pinzarse la sonda porque genera hemotórax a tensión/coagulado).

**Descarte de distractores:**
- **A):** Pinzar la sonda no detiene el sangrado vascular intratorácico y favorece taponamiento hemorrágico/choque.
- **B):** Una contusión pulmonar no produce 1,650 mL de sangrado libre en cavidad pleural.
- **D):** El quilotórax drena líquido lechoso rico en triglicéridos tras lesión del conducto torácico.

### enarm_voluno_c081_r3 (tratamiento · media)

**En un paciente politraumatizado con choque hemorrágico severo (ATLS 10a ed.), ¿cuál es el volumen inicial máximo de cristaloides tibios recomendado antes de escalar a hemoderivados (1:1:1) y la ventana terapéutica del Ácido Tranexámico (CRASH-2)?**

- ✅ **A)** Bolo inicial de 1 litro (1,000 mL) de cristaloide isotónico tibio (evitando sobrecarga que produce coagulopatía dilucional) + protocolo de transfusión masiva balanceada (1:1:1 CE:PFC:plaquetas) + Ácido tranexámico 1 g IV en 10 min seguido de 1 g en 8 horas SIEMPRE dentro de las primeras 3 HORAS post-trauma.
- **B)** Infundir 4 litros de solución salina fría antes de pedir sangre y administrar ácido tranexámico solo después de las 6 horas.
- **C)** Administrar 2 litros de dextrosa al 5 % y evitar hemoderivados hasta que Hb caiga <5 g/dL.
- **D)** Restringir totalmente cristaloides y hemoderivados usando únicamente noradrenalina en dosis máxima.

**Explicación:** ATLS 10a ed. redujo la carga inicial de cristaloides de 2 L a 1 L tibio (reanimación hemostática/hipotensión permisiva en trauma penetrante sin TCE) para evitar dilución de factores de coagulación y desprendimiento de coágulos. El estudio CRASH-2 demostró que el ácido tranexámico reduce mortalidad solo si se administra dentro de las primeras 3 horas del trauma (después de 3 h aumenta mortalidad por sangrado).

**Descarte de distractores:**
- **B):** 4 L de solución fría precipitan hipotermia y coagulopatía dilucional; dar tranexámico >3 h post-trauma es perjudicial.
- **C):** La dextrosa al 5 % no expande volumen intravascular y la Hb inicial en hemorragia aguda no refleja la pérdida real.
- **D):** Los vasopresores sin reponer volemia en choque hemorrágico agravan la isquemia tisular.

## 82. enarm_voluno_c082 — Trauma ATLS · Trauma Abdominal Cerrado, eFAST y Cirugía de Control de Daños

**Troncal:** cx · **Idioma:** es · **GPC:** Manual ATLS 10a edición / GPC IMSS-289-10 Diagnóstico y Tratamiento del Trauma de Abdomen · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 35 años conductor de automóvil con impacto lateral izquierdo ingresa tras choque vehicular. Presenta dolor en hipocondrio izquierdo irradiado al hombro izquierdo (signo de Kehr), marca del cinturón de seguridad en abdomen y taquicardia persistente de 128 lpm con TA de 80/50 mmHg que NO responde al bolo inicial de 1 L de Ringer Lactato ni a la primera unidad de sangre. El ultrasonido FAST a pie de cama muestra abundante líquido libre en el espacio esplenorrenal y en la bolsa de Morrison.

### enarm_voluno_c082_r1 (tratamiento · facil)

**Con paciente hemodinámicamente INESTABLE y ultrasonido FAST positivo para líquido libre intraperitoneal (probable lesión esplénica — órgano sólido más lesionado en trauma abdominal cerrado), ¿cuál es la conducta inmediata?**

- **A)** Trasladar al paciente al tomógrafo para realizar TC trifásica de abdomen y graduar la lesión esplénica.
- **B)** Solicitar resonancia magnética abdominal urgente.
- **C)** Mantener en observación en urgencias con transfusiones seriadas por 24 horas.
- ✅ **D)** Paso INMEDIATO a quirófano para LAPAROTOMÍA EXPLORADORA de urgencia (la TC está contraindicada en pacientes hemodinámicamente inestables).

**Explicación:** La regla de oro del trauma abdominal en ATLS es contundente: paciente INESTABLE + FAST positivo (o lavado peritoneal diagnóstico positivo) = LAPAROTOMÍA EXPLORADORA INMEDIATA. La tomografía abdominal ('el túnel de la muerte' en inestables) se reserva exclusivamente para pacientes hemodinámicamente ESTABLES (en quienes suele ser posible el manejo no operatorio/embolización de lesiones esplénicas o hepáticas).

**Descarte de distractores:**
- **A):** Llevar un paciente en choque hemorrágico no respondedor al tomógrafo retrasa el control quirúrgico y causa paro en la sala de TC.
- **B):** La RM es demasiado lenta y está contraindicada en el trauma inestable.
- **C):** El manejo no operatorio de trauma esplénico exige estabilidad hemodinámica sostenida.

### enarm_voluno_c082_r2 (fisiopatologia · facil)

**Durante la cirugía prolongada el paciente desarrolla temperatura central de 34.1 °C, pH arterial de 7.16 (déficit de base -14) y sangrado en capa difuso no quirúrgico (INR 2.2). ¿Qué tríada fisiopatológica se ha establecido y cuál es la estrategia quirúrgica indicada?**

- **A)** Tríada de Cushing — craniectomía descompresiva.
- **B)** Tríada de Virchow — anticoagulación plena con heparina.
- ✅ **C)** Tríada letal (o de la muerte) del trauma: HIPOTERMIA, ACIDOSIS METABÓLICA y COAGULOPATÍA — ejecutar Cirugía de Control de Daños (control rápido de hemorragia y contaminación con empaquetamiento y cierre abdominal temporal, reanimación en UCI para corregir la tríada y reintervención definitiva en 24-48 h).
- **D)** Tríada de Beck — ventana pericárdica subxifoidea.

**Explicación:** La hipotermia (<35 °C), acidosis metabólica (pH <7.2) y coagulopatía conforman un círculo vicioso mortal ('tríada letal del trauma'). Continuar reconstrucciones anatómicas largas en ese estado mata al paciente; la Cirugía de Control de Daños abrevia la cirugía (<60-90 min) para controlar sangrado/contaminación, deja abdomen abierto temporalmente y corrige fisiología en UCI antes de la reparación definitiva.

**Descarte de distractores:**
- **A):** La tríada de Cushing (hipertensión, bradicardia, respiración irregular) indica hipertensión intracraneal severa/herniación.
- **B):** La tríada de Virchow (estasis, lesión endotelial, hipercoagulabilidad) explica la trombosis venosa.
- **D):** La tríada de Beck corresponde a taponamiento cardíaco agudo.

### enarm_voluno_c082_r3 (prevencion · media)

**Si se realizó esplenectomía total de urgencia por estallamiento esplénico grado V, ¿contra qué bacterias encapsuladas debe vacunarse obligatoriamente el paciente (idealmente 14 días después de la esplenectomía de urgencia) para prevenir la sepsis fulminante post-esplenectomía?**

- ✅ **A)** Streptococcus pneumoniae, Neisseria meningitidis y Haemophilus influenzae tipo b (además de influenza anual).
- **B)** Mycobacterium tuberculosis y Salmonella Typhi únicamente.
- **C)** Clostridium tetani y virus de hepatitis A exclusivamente.
- **D)** No requiere vacunación porque el hígado sustituye completamente la opsonización esplénica.

**Explicación:** El bazo es esencial para depurar bacterias encapsuladas; tras esplenectomía de urgencia se vacuna a los ~14 días postoperatorios (mejor respuesta inmunológica que el día 1) contra los 3 encapsulados clásicos: Neumococo (S. pneumoniae), Meningococo (N. meningitidis) y Haemophilus influenzae tipo b (en esplenectomía electiva se aplican 14 días ANTES de la cirugía).

**Descarte de distractores:**
- **B):** TB y Salmonella no son las bacterias encapsuladas clásicas causantes de sepsis fulminante post-esplenectomía.
- **C):** El esquema obligatorio post-esplenectomía cubre específicamente bacterias encapsuladas.
- **D):** Sin vacunación y educación de alarma febril, el riesgo de sepsis fulminante letal persiste de por vida.

## 83. enarm_voluno_c083 — Trauma ATLS · TCE (Hematoma Epidural vs Subdural) y Gran Quemado (Parkland / ATLS 10a)

**Troncal:** cx · **Idioma:** es · **GPC:** Manual ATLS 10a ed. / GPC SS-040-08 TCE Grave y GPC SS-096-08 Gran Quemado · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 22 años sufre golpe directo en región temporal derecha con un bate de béisbol; presentó pérdida transitoria de la conciencia de 2 minutos seguida de recuperación completa ('intervalo lúcido'). Tres horas después deteriora rápidamente con cefalea intensa, vómito, somnolencia (Glasgow cae de 15 a 7: O1 V2 M4), pupila derecha midriática arrefléctica y hemiparesia izquierda. TA 178/98 mmHg, FC 48 lpm y patrón respiratorio irregular.

### enarm_voluno_c083_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico neurológico más probable, el vaso lesionado clásico y la morfología esperada en la TC simple de cráneo?**

- **A)** Hematoma subdural agudo — ruptura de venas puente corticales — imagen en semiluna (cóncavo-convexa) que cruza suturas.
- **B)** Hemorragia subaracnoidea aneurismática — arteria comunicante anterior — sangre en cisternas basales.
- ✅ **C)** Hematoma epidural (extradural) agudo con herniación uncal derecha y tríada de Cushing — ruptura de la ARTERIA MENÍNGEA MEDIA (asociada a fractura del hueso temporal/pterion) — imagen hiperdensa LENTIFORME (biconvexa) que NO cruza las líneas de sutura.
- **D)** Lesión axonal difusa aislada — TC completamente normal sin efecto de masa.

**Explicación:** Trauma temporal + intervalo lúcido clásico + deterioro rápido con anisocoria ipsilateral (compresión del III par derecho por herniación uncal) + hemiparesia contralateral + tríada de Cushing (HTA, bradicardia, respiración irregular) es el cuadro prototípico del hematoma epidural agudo por ruptura de la arteria meníngea media (forma de lente biconvexo en TC que respeta suturas por adherencia dural). Exige intubación inmediata (Glasgow <=8) y craneotomía evacuadora urgente.

**Descarte de distractores:**
- **A):** El hematoma subdural proviene de venas puente, tiene forma de semiluna (cruza suturas) y es más común en ancianos/alcohólicos con atrofia cerebral o trauma de desaceleración.
- **B):** La HSA aneurismática cursa con cefalea en trueno atraumática y rigidez de nuca sin fractura temporal ni lente biconvexo.
- **D):** La lesión axonal difusa causa coma inmediato desde el impacto sin intervalo lúcido ni masa biconvexa.

### enarm_voluno_c083_r2 (tratamiento · media)

**En otro ingreso de urgencias, un masculino de 80 kg sufre quemaduras térmicas por flama de 2o y 3er grado en toda la extremidad superior derecha (9 %), cara anterior del tronco (18 %) y toda la extremidad inferior derecha (18 %) hace 1 hora (total 45 % SCTQ). Aplicando la fórmula actualizada del ATLS 10a edición para quemaduras térmicas en adultos (2 mL x kg x %SCTQ de Ringer Lactato en las primeras 24 horas; nota: Parkland clásico usa 4 mL), ¿qué volumen corresponde y cómo se distribuye?**

- ✅ **A)** ATLS 10a ed. (2 mL x 80 x 45 = 7,200 mL en 24 h; vs Parkland clásico 4 mL = 14,400 mL): administrar la MITAD (3,600 mL) en las primeras 8 horas CONTADAS DESDE EL MOMENTO DE LA QUEMADURA (quedan 7 horas -> ~514 mL/h) y la otra mitad en las siguientes 16 horas, ajustando la velocidad para mantener gasto urinario de 0.5 mL/kg/h (40 mL/h).
- **B)** Administrar todo el volumen calculado en bolo rápido en 2 horas buscando gasto urinario de 3 mL/kg/h.
- **C)** Calcular las 8 horas a partir del momento de llegada al hospital usando solución glucosada al 5 %.
- **D)** No iniciar líquidos IV hasta confirmar elevación de creatinina sérica.

**Explicación:** ATLS 10a ed. adoptó 2 mL x kg x %SCTQ de Ringer Lactato en adultos con quemaduras térmicas (3 mL en niños <14 años y 4 mL en quemaduras eléctricas) para prevenir 'fluid creep' (edema masivo/síndrome compartimental), manteniendo la regla clásica de pasar el 50 % en las primeras 8 horas desde la HORA DEL ACCIDENTE y el 50 % en las siguientes 16 h, titulando al gasto urinario objetivo de 0.5 mL/kg/h en adultos (1 mL/kg/h en niños).

**Descarte de distractores:**
- **B):** Sobrecargar líquidos en 2 h o buscar 3 mL/kg/h genera edema pulmonar y síndrome compartimental abdominal.
- **C):** El reloj de las primeras 8 horas siempre corre desde la hora del accidente (no del ingreso) y jamás se reanima un quemado con dextrosa al 5 %.
- **D):** Esperar elevación de creatinina conlleva choque hipovolémico por quemadura y NTA irreversible.

### enarm_voluno_c083_r3 (tratamiento · media)

**¿Qué hallazgos clínicos en este paciente quemado por incendio en espacio cerrado obligan a INTUBACIÓN OROTRAQUEAL TEMPRANA antes de que el edema obstruya la vía aérea?**

- **A)** Únicamente eritema solar de 1er grado en antebrazos.
- ✅ **B)** Quemaduras faciales con vibrisas nasales chamuscadas, hollín en orofaringe/esputo carbonáceo, disfonía/estridor o quemaduras circunferenciales profundas en cuello.
- **C)** Dolor leve en extremidad inferior con SpO2 de 99 % y voz normal.
- **D)** Esperar siempre hasta que el paciente desature por debajo de 80 % para intubar.

**Explicación:** La lesión térmica/inhalatoria de vía aérea superior progresa rápidamente en las primeras horas durante la reanimación hídrica haciendo imposible la intubación posterior; ante vibrisas quemadas, hollín en boca/esputo, disfonía, estridor o quemadura facial extensa en espacio cerrado debe asegurarse tempranamente la vía aérea (y vigilar intoxicación por monóxido de carbono con oxígeno al 100 %).

**Descarte de distractores:**
- **A):** El eritema de 1er grado ni siquiera se incluye en el cálculo del %SCTQ ni indica lesión inhalatoria.
- **C):** Sin signos faciales/laríngeos y con voz normal no se intuba preventivamente de rutina.
- **D):** Esperar hipoxemia <80 % en edema térmico de glotis suele terminar en vía aérea imposible y necesidad de cricotiroidotomía de rescate.

## 84. enarm_voluno_c084 — Traumatología y Ortopedia · Fracturas Expuestas (Clasificación Gustilo-Anderson y Profilaxis)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-231-09 Diagnóstico y Tratamiento de Fracturas Expuestas de Tibia / Guías AAOS-OTA · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/tyo/ · **Etiquetas:** urgencias

> Masculino de 31 años sufre accidente en motocicleta en una carretera rural de terracería resultando con fractura conminuta de diáfisis de tibia izquierda acompañada de una herida cutánea desgarrada de 12 cm con abundante contaminación de tierra de granja, despegamiento perióstico severo y pérdida de cobertura cutánea que impide el cierre primario (requerirá colgajo), conservando pulsos pedio y tibial posterior presentes y llenado capilar de 2 segundos.

### enarm_voluno_c084_r1 (diagnostico · media)

**De acuerdo con la clasificación de Gustilo y Anderson, ¿en qué grado exacto se clasifica esta fractura expuesta de tibia?**

- **A)** Gustilo I (herida <1 cm limpia, baja energía).
- **B)** Gustilo II (herida 1-10 cm sin daño extenso de partes blandas).
- **C)** Gustilo IIIA (herida >10 cm de alta energía con cobertura adecuada de partes blandas).
- ✅ **D)** Gustilo IIIB (herida de alta energía con despegamiento perióstico extenso, exposición ósea y pérdida de partes blandas que requiere procedimiento reconstructivo/colgajo para cobertura, SIN lesión vascular que requiera reparación).

**Explicación:** La clasificación definitiva de Gustilo-Anderson (confirmada en quirófano tras el desbridamiento) divide el grado III en: IIIA (alta energía/contaminación/herida >10 cm pero con cobertura de partes blandas adecuada), IIIB (pérdida extensa de partes blandas con despegamiento perióstico que exige colgajo de cobertura) y IIIC (cualquier fractura expuesta con lesión arterial mayor que requiere reparación vascular para salvar la extremidad).

**Descarte de distractores:**
- **A):** Gustilo I corresponde a herida puntiforme <1 cm, limpia y de baja energía.
- **B):** Gustilo II es herida de 1 a 10 cm sin conminución grave ni gran daño de tejidos blandos.
- **C):** En IIIA el hueso puede cubrirse adecuadamente con las partes blandas locales sin necesidad de colgajo reconstructivo.

### enarm_voluno_c084_r2 (tratamiento · media)

**¿Cuál es la medida MÁS IMPORTANTE para prevenir infección en una fractura expuesta en urgencias y qué esquema antibiótico IV empírico corresponde a esta fractura Gustilo IIIB contaminada con tierra agrícola?**

- ✅ **A)** Administración TEMPRANA de antibióticos IV (<1-3 horas desde la lesión): Cefalosporina de 1a generación (cefazolina) + Aminoglucósido (gentamicina/amikacina para Gram negativos en Grado III) + Penicilina G sódica o Metronidazol (cobertura obligatoria contra anaerobios/Clostridium por contaminación con tierra de granja) + profilaxis antitetánica.
- **B)** Cefalexina vía oral por 5 días y diferir antibióticos IV hasta tener cultivo de la herida en 48 horas.
- **C)** Cefazolina en monoterapia durante 24 horas exclusivamente.
- **D)** Aplicar antibiótico en polvo dentro de la herida y suturar herméticamente en sala de urgencias.

**Explicación:** El factor individual que más reduce la tasa de osteomielitis/infección profunda es iniciar antibióticos IV de forma inmediata (<1-3 horas). Esquema clásico ENARM/GPC: Grado I-II -> Cefazolina (1a gen); Grado III -> Cefazolina + Aminoglucósido (Gram negativos); Contaminación con tierra/heces/granja o lesión vascular -> agregar Penicilina G sódica (o metronidazol/piperacilina-tazobactam) contra Clostridium spp., además de verificar esquema antitetánico (Td + gammaglobulina si incompleto/desconocido).

**Descarte de distractores:**
- **B):** Nunca se espera cultivo ni se usan esquemas orales en fracturas expuestas agudas.
- **C):** La cefazolina sola es suficiente en Gustilo I-II limpias, pero insuficiente en grado III contaminada con tierra.
- **D):** Nunca se cierra primariamente en urgencias una fractura expuesta grado III contaminada; requiere irrigación abundante y desbridamiento quirúrgico en quirófano.

### enarm_voluno_c084_r3 (tratamiento · media)

**Para la estabilización esquelética inicial en quirófano tras el lavado mecánico abundante con solución salina (6-9 L en grado III) y desbridamiento de tejido desvitalizado en esta fractura tibia Gustilo IIIB contaminada, ¿cuál es el método de fijación inicial más seguro?**

- **A)** Colocación exclusiva de vendaje elástico de algodón sin inmovilización ósea.
- ✅ **B)** Fijación externa (fijador externo modular) temporal como control de daños ortopédico (permite vigilancia de tejidos blandos, lavados seriados y cobertura con colgajo antes de valorar fijación definitiva).
- **C)** Placa y tornillos abiertos con cierre forzado a tensión de la piel.
- **D)** Amputación supracondílea primaria inmediata aunque los pulsos y la sensibilidad plantar estén intactos.

**Explicación:** En fracturas expuestas de tibia grado IIIB/IIIC con contaminación severa y defecto de cobertura de tejidos blandos, el fijador externo brinda estabilidad ósea rápida fuera de la zona lesionada, facilita curaciones/lavados secuenciales y preparación para cobertura definitiva con colgajo.

**Descarte de distractores:**
- **A):** Sin estabilización esquelética el movimiento de fragmentos perpetúa lesión vascular/tisular e infección.
- **C):** Las placas abiertas con cierre a tensión sobre tejido contaminado conllevan altísima necrosis de bordes e infección de implante.
- **D):** La amputación primaria no se indica en extremidad bien perfundida y viable (puntaje MESS bajo y nervio tibial íntegro).

## 85. enarm_voluno_c085 — Traumatología y Ortopedia · Síndrome Compartimental Agudo y Fractura de Cadera

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-236-09 Fractura de Cadera en el Adulto Mayor / GPC Síndrome Compartimental Agudo · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/tyo/ · **Etiquetas:** urgencias

> Masculino de 29 años con fractura cerrada de diáfisis tibial derecha inmovilizada con yeso circular muslopodálico hace 6 horas refiere dolor intenso, progresivo y desproporcionado (EVA 10/10) en la pierna derecha que NO cede pese a morfina intravenosa. Al explorar los dedos del pie, el estiramiento pasivo (dorsiflexión y flexión plantar de los ortejos) desencadena un dolor intolerable y refiere parestesias en el primer espacio interdigital dorsal. La pierna se palpa tensa y dura bajo el yeso, aunque el pulso pedio todavía es palpable.

### enarm_voluno_c085_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y el hallazgo clínico MÁS TEMPRANO Y SENSIBLE de esta emergencia ortopédica?**

- **A)** Trombosis venosa profunda — ausencia de pulso pedio como primer signo.
- ✅ **B)** Síndrome compartimental agudo (el sitio más frecuente es el compartimento anterior de la pierna) — el signo clínico más temprano y fiable es el DOLOR DESPROPORCIONADO que no cede con opioides y se exacerba dramáticamente con el ESTIRAMIENTO PASIVO de los músculos del compartimento (la ausencia de pulsos es un signo TARDÍO e irreversible; su presencia NO descarta el diagnóstico).
- **C)** Celulitis post-traumática — fiebre alta y eritema.
- **D)** Lesión aislada de tendón de Aquiles — signo de Thompson positivo.

**Explicación:** El síndrome compartimental agudo ocurre cuando la presión intracompartimental supera la perfusión capilar causando isquemia muscular y nerviosa (irreversible a las 6-8 h). El dolor desproporcionado refractario a opioides y agravado al estiramiento pasivo es el dato cardinal precoz; esperar la desaparición de pulsos (una de las 5 Ps tardías) implica necrosis muscular y contractura isquémica de Volkmann o amputación.

**Descarte de distractores:**
- **A):** La ausencia de pulso es tardía y ocurre en oclusión arterial mayor o compartimental ya avanzado e irreversible.
- **C):** A las 6 horas de una fractura cerrada el cuadro no corresponde a celulitis infecciosa.
- **D):** El signo de Thompson evalúa ruptura del tendón de Aquiles, no síndrome compartimental agudo.

### enarm_voluno_c085_r2 (tratamiento · media)

**¿Cuál es la conducta inmediata en urgencias y el tratamiento quirúrgico definitivo (así como el umbral manométrico diagnóstico Delta-P si el paciente estuviera intubado/sedado)?**

- **A)** Elevar la extremidad muy por encima del nivel del corazón y aplicar hielo continuo por 12 horas.
- ✅ **B)** Retirar/abrir DE INMEDIATO todo vendaje y yeso circular hasta la piel (bivalvar hasta algodón), colocar la extremidad a NIVEL DEL CORAZÓN (NO elevar demasiado porque reduce presión arterial de perfusión) y realizar FASCIOTOMÍA DESCOMPRESIVA DE URGENCIA de los 4 compartimentos; en pacientes inconscientes se confirma si Delta-P (PAD - Presión compartimental) <=30 mmHg.
- **C)** Administrar manitol IV y anticoagulación plena con enoxaparina esperando 24 horas.
- **D)** Cambiar el yeso circular por otro más ajustado para evitar edema.

**Explicación:** La apertura completa del yeso y vendaje subyacente hasta la piel puede reducir hasta 60-85 % de la presión externa; si los síntomas persisten, la FASCIOTOMÍA descompresiva de emergencia es el único tratamiento definitivo. Se coloca la extremidad a nivel cardíaco (elevarla reduce la presión hidrostática arterial agravando la isquemia). Criterio objetivo (Whitesides/McQueen): Delta-P (TA diastólica - presión intracompartimental) <=30 mmHg.

**Descarte de distractores:**
- **A):** Elevar en exceso la extremidad y aplicar hielo causan vasoconstricción y disminuyen el gradiente de perfusión.
- **C):** El manitol y la enoxaparina no descomprimen la fascia inextensible y retrasar 24 h provoca necrosis y rabdomiólisis/LRA.
- **D):** Un nuevo yeso circular agravaría inmediatamente la presión compartimental.

### enarm_voluno_c085_r3 (diagnostico · media)

**En la cama contigua, una femenina de 78 años sufre caída desde su propia altura y presenta incapacidad para la marcha, dolor en ingle derecha, acortamiento y rotación externa de la extremidad inferior derecha. La radiografía AP de pelvis muestra una fractura desplazada del cuello femoral (intracapsular Garden IV). ¿Cuál es el riesgo vascular principal de esta fractura y el tratamiento quirúrgico preferido en esta adulta mayor (idealmente <48 h)?**

- ✅ **A)** Riesgo de necrosis avascular de la cabeza femoral (lesión de vasos retinaculares de la arteria circunfleja femoral medial) y pseudoartrosis — tratamiento preferido en adulto mayor con fractura intracapsular desplazada (Garden III-IV): ARTROPLASTÍA DE CADERA (hemiartroplastía o artroplastía total según funcionalidad basal), idealmente en las primeras 24-48 horas.
- **B)** Riesgo mínimo de necrosis avascular — manejo conservador con reposo en cama por 3 meses.
- **C)** Luxación posterior pura — reducción cerrada únicamente (en la luxación posterior la pierna está en aducción, flexión y rotación INTERNA).
- **D)** Fractura pertrocantérica extracapsular — yeso pelvipédico bilateral por 12 semanas.

**Explicación:** Acortamiento + rotación externa tras caída de baja energía es clásico de fractura de cadera. En fracturas INTRACAPSULARES desplazadas (Garden III-IV) se rompen las ramas retinaculares de la arteria circunfleja femoral medial, produciendo altísima necrosis avascular y no unión; por ello en mayores de 65-70 años se prefiere reemplazo protésico (artroplastía) en <48 h (reduce mortalidad, TVP y neumonía). En jóvenes (<60-65 años) se intenta reducción anatómica urgente y osteosíntesis con tornillos canulados para preservar la cabeza nativa.

**Descarte de distractores:**
- **B):** El reposo en cama prolongado en fractura de cadera del adulto mayor conlleva mortalidad altísima por TEP, neumonía y úlceras por presión.
- **C):** La luxación posterior traumática de cadera presenta la actitud clásica de 'bañista sorprendida': flexión, aducción y rotación INTERNA (opuesta a la rotación externa de la fractura de cuello femoral).
- **D):** Las fracturas extracapsulares/intertrocantéricas se tratan con osteosíntesis (clavo cefalomedular o DHS con TAD <25 mm), nunca con yeso pelvipédico en adultos mayores.

### enarm_voluno_c085_r4 (tratamiento · media)

**¿Qué diferencia biomecánica y clínica clave distingue una fractura de cadera INTRACAPSULAR (cuello femoral) de una EXTRACAPSULAR (intertrocantérica) respecto al tratamiento quirúrgico en el adulto mayor?**

- **A)** Las extracapsulares tienen mayor riesgo de necrosis avascular que las intracapsulares.
- ✅ **B)** En las intracapsulares desplazadas del adulto mayor se prefiere artroplastía por alto riesgo de necrosis avascular, mientras que las extracapsulares (intertrocantéricas) tienen excelente irrigación metafisaria y consolidan bien, por lo que su tratamiento estándar es OSTEOSÍNTESIS (clavo cefalomedular o tornillo deslizante DHS con distancia punta-ápice [TAD] <25 mm).
- **C)** Ambas se manejan exclusivamente con tracción esquelética por 8 semanas.
- **D)** Las extracapsulares nunca sangran ni requieren tromboprofilaxis.

**Explicación:** La región intertrocantérica es hueso esponjoso extracapsular muy vascularizado (sangra más hacia el muslo pero casi nunca hace necrosis avascular), por lo que se resuelve mediante reducción cerrada y osteosíntesis estable (DHS en estables o clavo cefalomedular en inestables/trazo inverso, cuidando TAD <25 mm para evitar cut-out), junto con tromboprofilaxis (HBPM por 28-35 días).

**Descarte de distractores:**
- **A):** El riesgo elevado de necrosis avascular es propio de las fracturas intracapsulares desplazadas (Garden III-IV), no de las extracapsulares.
- **C):** La tracción prolongada es obsoleta en pacientes operables por alta mortalidad.
- **D):** Las fracturas extracapsulares sangran más (pueden bajar 2-3 g/dL de Hb) y toda fractura de cadera exige tromboprofilaxis prolongada.

## 86. enarm_voluno_c086 — Medical English · Acute Pericarditis & Cardiac Tamponade

**Troncal:** mi · **Idioma:** en · **GPC:** GPC IMSS-463-11 Diagnóstico y Tratamiento de la Pericarditis en el Adulto / ESC Pericardial Diseases · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> A 32-year-old previously healthy man presents to the emergency department with sharp, retrosternal pleuritic chest pain that began 24 hours ago following a mild upper respiratory tract infection last week. The pain worsens when lying supine and improves noticeably when sitting upright and leaning forward. Vital signs: BP 122/76 mmHg, HR 96 bpm, RR 18/min, Temp 37.8 °C, SpO2 99%. Cardiac auscultation reveals a high-pitched scratchy sound best heard at the left lower sternal border during expiration. A 12-lead ECG shows diffuse concave-upward ST-segment elevations across most leads and PR-segment depression (with ST depression and PR elevation in aVR).

### enarm_voluno_c086_r1 (diagnostico · facil)

**Which of the following is the most likely diagnosis?**

- **A)** Anterior ST-elevation myocardial infarction (STEMI).
- **B)** Acute pulmonary embolism.
- **C)** Type A acute aortic dissection.
- ✅ **D)** Acute viral/idiopathic pericarditis.

**Explicación:** Dolor torácico pleurítico que empeora en decúbito supino y mejora al inclinarse hacia adelante + frote pericárdico + elevación difusa cóncava del ST con depresión del PR (e imagen opuesta en aVR) tras un cuadro viral son criterios diagnósticos clásicos de pericarditis aguda (requiere >=2 de 4 criterios: dolor típico, frote, cambios ECG típicos o derrame pericárdico).

**Descarte de distractores:**
- **A):** El IAMCEST produce elevación convexa localizada a un territorio vascular específico con cambios recíprocos, sin depresión del PR ni alivio postural.
- **B):** La TEP cursa con disnea e hipoxemia súbita con taquicardia sinusal, sin elevación difusa del ST ni frote pericárdico.
- **C):** La disección aórtica produce dolor desgarrante de intensidad máxima súbita irradiado a espalda y asimetría tensional.

### enarm_voluno_c086_r2 (tratamiento · media)

**In this uncomplicated patient without high-risk features (no fever >38 °C, no large pericardial effusion, no tamponade, normal troponin), what is the first-line pharmacologic therapy?**

- ✅ **A)** High-dose NSAIDs (e.g., ibuprofen or aspirin) PLUS colchicine for 3 months to reduce recurrence.
- **B)** Systemic oral prednisone 1 mg/kg/day as monotherapy.
- **C)** Dual antiplatelet therapy with clopidogrel and therapeutic enoxaparin.
- **D)** Emergent systemic thrombolysis with tenecteplase.

**Explicación:** El tratamiento de primera línea en pericarditis aguda viral/idiopática no complicada es un AINE a dosis antiinflamatoria (ibuprofeno o AAS) con descenso gradual MÁS colchicina durante 3 meses (la colchicina reduce en >50 % la tasa de recurrencia).

**Descarte de distractores:**
- **B):** Los corticosteroides sistémicos NO son primera línea porque aumentan la tasa de recurrencias (se reservan para intolerancia/contraindicación a AINE o etiología autoinmune).
- **C):** La anticoagulación terapéutica aumenta el riesgo de hemopericardio y taponamiento cardíaco.
- **D):** La trombólisis está absolutamente contraindicada en pericarditis aguda por riesgo de hemopericardio fatal.

### enarm_voluno_c086_r3 (complicacion · dificil)

**If the patient later developed cardiac tamponade, which physical examination finding describes an exaggerated drop (>10 mmHg) in systolic blood pressure during normal inspiration?**

- **A)** Kussmaul sign.
- **B)** Pulsus parvus et tardus.
- ✅ **C)** Pulsus paradoxus.
- **D)** Corrigan water-hammer pulse.

**Explicación:** El pulso paradójico (caída >10 mmHg en la presión arterial sistólica durante la inspiración por interdependencia ventricular y abombamiento del septum hacia el VI dentro de un pericardio rígido lleno de líquido) es un signo clásico de taponamiento cardíaco (junto con la tríada de Beck y alternancia eléctrica en el ECG).

**Descarte de distractores:**
- **A):** El signo de Kussmaul (aumento paradójico de la presión venosa yugular en inspiración) es típico de pericarditis constrictiva e infarto de VD.
- **B):** El pulso parvus et tardus es característico de la estenosis aórtica severa.
- **D):** El pulso en martillo de agua (Corrigan) corresponde a insuficiencia aórtica crónica.

## 87. enarm_voluno_c087 — Medical English · Primary Adrenal Insufficiency (Addison Disease) & Adrenal Crisis

**Troncal:** mi · **Idioma:** en · **GPC:** GPC IMSS / Endocrine Society Clinical Practice Guideline: Primary Adrenal Insufficiency · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> A 38-year-old woman with a 6-month history of progressive fatigue, 7-kg weight loss, salt craving, and darkening of the palmar creases and buccal mucosa presents to the emergency room after 2 days of viral gastroenteritis. She is confused and severely hypotensive (BP 72/44 mmHg, HR 124 bpm) with poor response to 2 liters of IV crystalloids. Laboratory tests show: Na+ 124 mEq/L, K+ 6.2 mEq/L, glucose 54 mg/dL, HCO3 15 mEq/L, and mild eosinophilia.

### enarm_voluno_c087_r1 (diagnostico · facil)

**What is the most likely diagnosis explaining the hyperpigmentation, hyponatremia, hyperkalemia, hypoglycemia, and refractory shock?**

- **A)** Syndrome of inappropriate antidiuretic hormone secretion (SIADH).
- **B)** Secondary adrenal insufficiency due to exogenous steroid withdrawal.
- **C)** Pheochromocytoma crisis.
- ✅ **D)** Acute adrenal crisis in primary adrenal insufficiency (Addison disease).

**Explicación:** La insuficiencia suprarrenal PRIMARIA (enfermedad de Addison; causa #1 autoinmune, y tuberculosis en áreas endémicas) cursa con déficit de cortisol (hipotensión refractaria, hipoglucemia), déficit de aldosterona (hiponatremia + HIPERKALEMIA + acidosis metabólica) y elevación compensatoria de ACTH/POMC que estimula melanocitos produciendo hiperpigmentación de pliegues y mucosas.

**Descarte de distractores:**
- **A):** El SIADH produce hiponatremia euvolémica con potasio y tensión arterial normales, sin hiperpigmentación ni hipoglucemia.
- **B):** La insuficiencia suprarrenal secundaria (hipofisaria o por retiro de esteroides) NO presenta hiperpigmentación (ACTH baja) ni hiperkalemia (la aldosterona depende del eje SRAA, no de ACTH).
- **C):** El feocromocitoma provoca crisis hipertensivas graves e hiperglucemia, no choque hipotensivo con hiperkalemia.

### enarm_voluno_c087_r2 (tratamiento · media)

**What is the most appropriate IMMEDIATE next step in management?**

- **A)** Delay corticosteroids for 24 hours until a standard cosyntropin (ACTH) stimulation test confirms the diagnosis.
- **B)** Administer oral fludrocortisone alone without intravenous fluids.
- ✅ **C)** Administer immediate intravenous hydrocortisone (100 mg IV bolus followed by 50 mg IV every 6 hours or 200 mg/24 h) along with aggressive IV normal saline and dextrose (drawing baseline cortisol/ACTH beforehand ONLY if it does not delay treatment).
- **D)** Start high-dose norepinephrine alone and restrict sodium intake.

**Explicación:** En una crisis suprarrenal aguda JAMÁS se retrasa el tratamiento esperando pruebas diagnósticas confirmatorias: se administra de inmediato hidrocortisona 100 mg IV en bolo (a dosis altas ejerce tanto efecto glucocorticoide como mineralocorticoide) + solución salina isotónica al 0.9 % + dextrosa para corregir hipoglucemia.

**Descarte de distractores:**
- **A):** Retrasar los esteroides IV para realizar una prueba de estimulación con ACTH conlleva muerte por choque refractario.
- **B):** La fludrocortisona oral es terapia crónica de mantenimiento, inútil en choque agudo con vómitos.
- **D):** Sin cortisol exógeno los vasos no responden a catecolaminas (falta efecto permisivo en receptores alfa-1) y restringir sodio empeora el colapso.

### enarm_voluno_c087_r3 (estandar_oro · media)

**Once stabilized in an outpatient setting, which diagnostic test is the gold standard to confirm primary adrenal insufficiency?**

- **A)** Low-dose overnight dexamethasone suppression test.
- **B)** 24-hour urinary fractionated metanephrines.
- **C)** Plasma aldosterone-to-renin ratio.
- ✅ **D)** Cosyntropin (ACTH 250 mcg) stimulation test showing inadequate cortisol rise (<18 mcg/dL at 30-60 min) combined with markedly elevated baseline plasma ACTH.

**Explicación:** El estándar de oro diagnóstico para insuficiencia suprarrenal primaria es la prueba de estimulación con cosintropina (ACTH sintética 250 mcg) demostrando falta de respuesta del cortisol (<18 mcg/dL) junto con ACTH basal elevada (y anticuerpos anti-21-hidroxilasa positivos en etiología autoinmune).

**Descarte de distractores:**
- **A):** La prueba de supresión con dexametasona a dosis bajas se emplea para tamizar síndrome de Cushing (exceso de cortisol).
- **B):** Las metanefrinas urinarias/plasmáticas diagnostican feocromocitoma.
- **C):** La relación aldosterona/renina tamiza hiperaldosteronismo primario (síndrome de Conn).

## 88. enarm_voluno_c088 — Medical English · Pediatric Intussusception (Invaginación Intestinal)

**Troncal:** pedi · **Idioma:** en · **GPC:** GPC IMSS-243-09 Diagnóstico y Tratamiento de la Invaginación Intestinal en Niños · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> An 8-month-old previously healthy boy is brought to the emergency department for intermittent episodes of severe inconsolable crying lasting 2–3 minutes during which he draws his knees up to his chest, occurring every 20 minutes over the past 10 hours. Between episodes, he appears markedly lethargic. Two hours ago, he had non-bilious vomiting and passed a dark red mucoid stool resembling 'currant jelly'. Physical examination reveals a palpable, tender, sausage-shaped mass in the right upper quadrant with an empty right lower quadrant (Dance sign) and no signs of diffuse peritonitis.

### enarm_voluno_c088_r1 (diagnostico · facil)

**What is the most likely diagnosis and the most common anatomic site involved?**

- ✅ **A)** Intussusception — ileocolic junction (most commonly idiopathic/secondary to Peyer patch lymphoid hypertrophy after a viral infection in infants 6–36 months).
- **B)** Hypertrophic pyloric stenosis — gastric pylorus.
- **C)** Hirschsprung disease — rectosigmoid aganglionic segment.
- **D)** Midgut volvulus — third portion of the duodenum.

**Explicación:** Lactante de 6 a 24-36 meses con dolor cólico paroxístico con flexión de piernas, letargia intercrisis, masa en salchicha en CSD (signo de Dance en FID vacía) y evacuaciones en 'jalea de grosella' (signo tardío de isquemia mucosa) es la presentación clásica de invaginación intestinal ileocólica (en >90 % idiopática/hiperplasia de placas de Peyer; en mayores de 2-3 años buscar punto guía patológico como divertículo de Meckel o linfoma).

**Descarte de distractores:**
- **B):** La estenosis pilórica ocurre a las 3-6 semanas de vida con vómito en proyectil y hambre constante, sin jalea de grosella.
- **C):** Hirschsprung debuta con retraso en la expulsión de meconio (>48 h) y estreñimiento crónico severo.
- **D):** El vólvulo de intestino medio suele debutar en neonatos/lactantes menores con vómito BILIOSO súbito sin masa en salchicha ileocólica.

### enarm_voluno_c088_r2 (estudio_inicial · facil)

**Which initial imaging modality has the highest accuracy (sensitivity and specificity ~98–100%) to confirm this diagnosis without radiation exposure?**

- **A)** Abdominal CT scan with oral and IV contrast.
- ✅ **B)** Abdominal ultrasonography showing the classic 'target' or 'donut' sign (and 'pseudokidney' sign in longitudinal view).
- **C)** Upper gastrointestinal barium series.
- **D)** Meckel scan with technetium-99m pertechnetate.

**Explicación:** El ultrasonido abdominal es el estudio diagnóstico de primera elección (sensibilidad y especificidad cercanas al 100 %, sin radiación), mostrando el signo de la diana o dona ('target/donut sign') en corte transversal y el signo del pseudorriñón en corte longitudinal.

**Descarte de distractores:**
- **A):** La TC abdominal expone innecesariamente a radiación al lactante.
- **C):** La serie esofagogastroduodenal evalúa malrotación/vólvulo o reflujo, no invaginación ileocólica.
- **D):** El gammagrama con Tc-99m detecta mucosa gástrica ectópica en divertículo de Meckel (sangrado rectal indoloro).

### enarm_voluno_c088_r3 (tratamiento · media)

**After IV fluid resuscitation, given that the infant is hemodynamically stable and has no signs of bowel perforation or peritonitis, what is the first-line definitive treatment?**

- **A)** Immediate exploratory laparotomy with right hemicolectomy in all cases.
- **B)** Observation and oral rehydration therapy for 48 hours.
- ✅ **C)** Non-operative reduction via pneumatic (air) or hydrostatic (saline/water-soluble contrast) enema under fluoroscopic or ultrasound guidance.
- **D)** Systemic corticosteroids to shrink Peyer patches.

**Explicación:** En el niño estable SIN signos de perforación (neumoperitoneo) ni peritonitis, la reducción no operatoria mediante enema neumático (aire) o hidrostático guiado por fluoroscopía/ultrasonido es tanto diagnóstica como curativa en >80-90 % de los casos. La cirugía se reserva para inestabilidad, peritonitis, perforación o fracaso del enema.

**Descarte de distractores:**
- **A):** La cirugía de entrada se indica únicamente ante perforación, peritonitis, choque refractario o falla de la reducción por enema.
- **B):** La observación expectante permite progresión a isquemia transmural, necrosis y perforación intestinal.
- **D):** Los corticosteroides no reducen mecánicamente una invaginación establecida.

## 89. enarm_voluno_c089 — Medical English · Postpartum Endometritis & Lactational Mastitis

**Troncal:** gyo · **Idioma:** en · **GPC:** GPC IMSS-272-10 Prevención, Diagnóstico y Tratamiento de la Infección Puerperal / Mastitis · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> A 28-year-old woman is on postoperative day 3 following an emergency cesarean delivery for prolonged labor after 20 hours of ruptured membranes. She develops a fever of 39.1 °C, lower abdominal pain, and foul-smelling lochia. Vital signs: BP 112/70 mmHg, HR 110 bpm. On examination, her lungs are clear, her breasts are soft and non-tender, the Pfannenstiel incision is clean without erythema or drainage, and the uterine fundus is boggy and markedly tender to palpation.

### enarm_voluno_c089_r1 (diagnostico · facil)

**What is the most likely diagnosis and the single most important risk factor for this condition?**

- ✅ **A)** Postpartum endometritis (polymicrobial ascending infection) — single greatest risk factor: CESAREAN DELIVERY (especially emergent after prolonged labor/ruptured membranes).
- **B)** Surgical site wound cellulitis — obesity.
- **C)** Septic pelvic thrombophlebitis — spinal anesthesia.
- **D)** Urinary tract infection — Foley catheter placement.

**Explicación:** Fiebre puerperal (>38 °C tras las primeras 24 h) + dolor a la palpación del fondo uterino + subinvolución uterina + loquios fétidos con herida limpia y pulmones/mamas sanas diagnostican endometritis puerperal (infección polimicrobiana ascendente). El principal factor de riesgo individual es la cesárea (reduce riesgo con profilaxis antibiótica preincisional).

**Descarte de distractores:**
- **B):** La herida quirúrgica está limpia, sin eritema ni secreción purulenta.
- **C):** La tromboflebitis pélvica séptica se sospecha como diagnóstico de exclusión cuando persiste fiebre en picos tras 48-72 h de antibióticos adecuados para endometritis.
- **D):** No hay síntomas urinarios ni dolor costovertebral y sí franca hipersensibilidad uterina y loquios fétidos.

### enarm_voluno_c089_r2 (tratamiento · media)

**What is the gold-standard first-line intravenous empiric antibiotic regimen for postpartum endometritis?**

- **A)** Oral amoxicillin 500 mg three times daily for 5 days.
- ✅ **B)** Intravenous clindamycin PLUS gentamicin (covering Gram-positive, Gram-negative, and anaerobic organisms; adding ampicillin if enterococcal coverage is needed after no improvement at 48 hours), continued until afebrile for 24–48 hours.
- **C)** Intravenous vancomycin monotherapy.
- **D)** Oral nitrofurantoin plus topical mupirocin.

**Explicación:** El estándar de oro terapéutico en endometritis puerperal es Clindamicina IV (cubre anaerobios/Gram positivos) + Gentamicina IV (cubre bacilos Gram negativos), mantenido hasta que la paciente permanezca afebril y asintomática por 24-48 h (sin necesidad de antibióticos orales posteriores al alta). Si no mejora en 48 h, se agrega ampicilina para cubrir Enterococcus.

**Descarte de distractores:**
- **A):** La endometritis post-cesárea requiere cobertura IV polimicrobiana de amplio espectro, no amoxicilina oral.
- **C):** Vancomicina sola carece de actividad contra Gram negativos y anaerobios pélvicos.
- **D):** Nitrofurantoína solo alcanza concentraciones terapéuticas en vías urinarias bajas.

### enarm_voluno_c089_r3 (tratamiento · facil)

**Three weeks later, the same patient returns with fever (38.6 °C), myalgias, and a painful, warm, wedge-shaped erythematous area on the outer quadrant of her left breast without fluctuation (acute lactational mastitis, most commonly caused by Staphylococcus aureus). What is the correct management regarding breastfeeding and antibiotics?**

- **A)** Immediately discontinue breastfeeding permanently and prescribe bromocriptine.
- **B)** Perform emergent surgical incision and drainage despite absence of a fluctuant abscess.
- **C)** Avoid antibiotics completely and apply tight breast binding.
- ✅ **D)** CONTINUE frequent breastfeeding/milk emptying from the affected breast (essential to resolve milk stasis and prevent abscess) PLUS oral anti-staphylococcal antibiotics (dicloxacillin or cephalexin; or clindamycin/TMP-SMX if MRSA suspected) and analgesics.

**Explicación:** En la mastitis puerperal aguda (agente #1: S. aureus) es FUNDAMENTAL continuar la lactancia materna y el vaciamiento efectivo de la mama afectada (la leche es segura para el lactante y suspenderla provoca estasis severa y absceso mamario), añadiendo antibiótico oral antiestafilocócico (dicloxacilina o cefalexina). Solo si se forma un absceso fluctuante se realiza drenaje (aspiración guiada por USG o incisión).

**Descarte de distractores:**
- **A):** Suspender la lactancia empeora la ingurgitación y favorece la formación de absceso; bromocriptina no está indicada.
- **B):** Sin colección fluctuante ni absceso en ultrasonido no se incide quirúrgicamente la mama.
- **C):** La mastitis infecciosa con fiebre y eritema en cuña requiere antibiótico antiestafilocócico y el vendaje apretado empeora la obstrucción ductal.

## 90. enarm_voluno_c090 — Medical English · Acute Ovarian Torsion (Torsión Ovárica)

**Troncal:** gyo · **Idioma:** en · **GPC:** GPC IMSS / ACOG Practice Bulletin: Adnexal Torsion in Adolescents and Adults · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

> A 21-year-old nulliparous woman presents to the emergency department with sudden-onset, severe right lower quadrant abdominal pain that began 3 hours ago during exercise, accompanied by three episodes of nausea and vomiting. She is afebrile (36.9 °C), BP 118/74 mmHg, HR 102 bpm. Urine beta-hCG is negative. Pelvic examination demonstrates a tender, palpable right adnexal mass. Transvaginal Doppler ultrasound reveals an enlarged, edematous right ovary containing a 7-cm dermoid cyst (mature cystic teratoma) with severely diminished/absent arterial and venous Doppler flow.

### enarm_voluno_c090_r1 (diagnostico · facil)

**Which is the most likely diagnosis and the key ultrasound caveat to remember in emergency practice?**

- **A)** Ruptured ectopic pregnancy — normal Doppler flow confirms the diagnosis.
- **B)** Pelvic inflammatory disease — Doppler flow is always absent.
- ✅ **C)** Acute ovarian (adnexal) torsion — although absent/diminished Doppler flow strongly supports the diagnosis, NORMAL Doppler flow does NOT rule out ovarian torsion (due to dual ovarian blood supply and intermittent torsion), so diagnosis remains clinical/surgical.
- **D)** Ruptured follicular cyst — requires immediate hysterectomy.

**Explicación:** Dolor súbito unilateral severo en fosa ilíaca + náusea/vómito + prueba de embarazo negativa + masa anexial >=5 cm (los teratomas maduros / quistes dermoides son causa clásica por su peso) definen torsión ovárica aguda. Candado clave: el ovario tiene doble irrigación (arteria ovárica y rama ovárica de la uterina), por lo que un Doppler normal NO descarta torsión si la sospecha clínica es alta.

**Descarte de distractores:**
- **A):** La prueba de embarazo (beta-hCG) es negativa, descartando embarazo ectópico.
- **B):** La paciente está afebril, sin flujo purulento y con inicio súbito durante ejercicio asociado a teratoma de 7 cm.
- **D):** Un quiste folicular roto produce líquido libre y dolor autolimitado sin ovario edematoso sin flujo ni teratoma de 7 cm.

### enarm_voluno_c090_r2 (tratamiento · media)

**What is the definitive surgical management of choice in this 21-year-old premenopausal woman?**

- ✅ **A)** Emergent laparoscopy with DETORSION (untwisting of the ovary to salvage ovarian function, even if the ovary initially appears dark/edematous) and ovarian cystectomy of the dermoid cyst (avoiding unnecessary oophorectomy).
- **B)** Mandatory salpingo-oophorectomy in all cases due to risk of thromboembolism upon untwisting.
- **C)** Outpatient observation with oral ibuprofen and repeat ultrasound in 6 weeks.
- **D)** Empiric IV ceftriaxone and doxycycline without surgery.

**Explicación:** La emergencia exige laparoscopía inmediata con destorsión conservadora y quistectomía; el mito antiguo de resecar el ovario oscuro por miedo a embolismo está descartado (la mayoría de los ovarios violáceos/edematosos recuperan función folicular y hormonal tras destorcerlos). Solo se realiza ooforectomía si hay necrosis franca/tejido desintegrado o sospecha de malignidad en posmenopáusicas.

**Descarte de distractores:**
- **B):** No existe aumento demostrado de tromboembolismo al destorcer el pedículo ovárico; resecar el ovario rutinariamente en una joven de 21 años compromete innecesariamente su reserva ovárica.
- **C):** La observación por 6 semanas ocasiona necrosis ovárica irreversible y pérdida del órgano.
- **D):** Los antibióticos no resuelven la estrangulación mecánica del pedículo vascular.

### enarm_voluno_c090_r3 (diagnostico · media)

**Regarding mature cystic teratomas (dermoid cysts), which statement is true?**

- **A)** They are malignant epithelial tumors occurring predominantly after age 70.
- ✅ **B)** They are the most common benign germ cell ovarian tumors in young women of reproductive age, containing tissues from all three germ layers (ectoderm, mesoderm, endoderm — e.g., hair, teeth, sebum) and carry a high risk of ovarian torsion.
- **C)** They exclusively secrete beta-hCG >100,000 mUI/mL.
- **D)** They resolve spontaneously within one menstrual cycle like simple functional cysts.

**Explicación:** El teratoma quístico maduro (quiste dermoide) es el tumor benigno de células germinales más frecuente en mujeres jóvenes; deriva de las 3 capas germinales (pelo, dientes/calcificaciones visibles en Rx/USG, grasa/sebo), es bilateral en 10-15 % y su complicación más común es la torsión ovárica.

**Descarte de distractores:**
- **A):** Son tumores BENIGNOS de células germinales en mujeres jóvenes (transformación maligna <1-2 % en mayores).
- **C):** La elevación masiva de beta-hCG es propia de mola/coriocarcinoma, no de teratoma maduro benigno.
- **D):** A diferencia de los quistes foliculares/cuerpo lúteo, los teratomas no desaparecen solos y requieren quistectomía electiva (o urgente si se tuercen).

## 91. enarm_voluno_c091 — Medical English · Acute Mesenteric Ischemia (Isquemia Mesentérica Aguda)

**Troncal:** cx · **Idioma:** en · **GPC:** GPC IMSS-358-10 Diagnóstico y Tratamiento de la Isquemia Intestinal Aguda / WSES Guidelines · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias, gpc_nom

> A 74-year-old man with chronic atrial fibrillation (non-adherent to anticoagulation) and coronary artery disease presents with sudden-onset, excruciating, diffuse periumbilical abdominal pain for the past 4 hours accompanied by forceful bowel emptying and vomiting. Vital signs: BP 138/84 mmHg, HR 114 bpm irregularly irregular, Temp 37.1 °C. Remarkably, despite the patient writhing in agony (pain 10/10), his abdomen is soft, non-distended, and minimally tender without guarding or rebound. Laboratory results show leukocytosis of 19,500/mm3 and an elevated serum lactate of 4.8 mmol/L with high-anion-gap metabolic acidosis.

### enarm_voluno_c091_r1 (diagnostico · facil)

**The classic clinical hallmark of 'severe abdominal pain out of proportion to physical examination findings' in a patient with atrial fibrillation and lactic acidosis points most strongly to which diagnosis?**

- **A)** Acute uncomplicated appendicitis.
- **B)** Irritable bowel syndrome exacerbation.
- **C)** Biliary colic.
- ✅ **D)** Acute mesenteric ischemia due to arterial embolism (most commonly occluding the superior mesenteric artery [SMA]).

**Explicación:** Dolor abdominal súbito intensísimo DESPROPORCIONADO a una exploración física abdominal inicialmente blanda y casi inocente ('pain out of proportion to physical exam') en un adulto mayor con fibrilación auricular no anticoagulada + leucocitosis + acidosis metabólica láctica es la presentación clásica de isquemia mesentérica aguda por embolia de la arteria mesentérica superior (causa #1, ~50 %).

**Descarte de distractores:**
- **A):** La apendicitis presenta dolor progresivo migratorio con signos peritoneales localizados en FID, sin acidosis láctica precoz de 4.8 mmol/L.
- **B):** El síndrome de intestino irritable es un trastorno funcional crónico sin acidosis láctica ni leucocitosis de 19,500.
- **C):** El cólico biliar se localiza en hipocondrio derecho sin acidosis metabólica láctica severa.

### enarm_voluno_c091_r2 (estudio_inicial · media)

**What is the gold-standard, first-line diagnostic imaging study to confirm acute mesenteric ischemia rapidly?**

- **A)** Plain abdominal radiograph.
- **B)** Abdominal ultrasonography.
- ✅ **C)** Biphasic CT angiography (CTA) of the abdomen and pelvis with IV contrast (arterial and portal venous phases).
- **D)** Upper gastrointestinal endoscopy.

**Explicación:** La Angiotomografía computarizada (Angio-TC) abdominal con fases arterial y venosa portal es el estudio diagnóstico de elección (sensibilidad y especificidad >95 %) para identificar la oclusión de la arteria mesentérica superior y valorar signos de isquemia transmural (neumatosis intestinal, gas en vena porta).

**Descarte de distractores:**
- **A):** La radiografía simple es normal en fases tempranas y solo muestra signos tardíos catastróficos (neumatosis/aire libre) cuando ya hay necrosis extensa.
- **B):** El ultrasonido Doppler se ve limitado por gas intestinal y dolor agudo.
- **D):** La endoscopía alta no visualiza el intestino delgado distal ni las arterias mesentéricas.

### enarm_voluno_c091_r3 (tratamiento · dificil)

**Which immediate medical and definitive interventions are required once acute embolic mesenteric ischemia is confirmed?**

- **A)** Oral laxatives and observation until rebound tenderness appears.
- ✅ **B)** Immediate IV fluid resuscitation, broad-spectrum IV antibiotics, systemic anticoagulation with IV UNFRACTIONATED HEPARIN, and urgent surgical/endovascular revascularization (embolectomy/thrombolysis) with assessment of bowel viability and resection of necrotic segments (often with planned second-look laparotomy).
- **C)** High-dose vasopressin infusion to raise blood pressure.
- **D)** Oral aspirin alone with outpatient vascular follow-up.

**Explicación:** La isquemia mesentérica aguda tiene altísima mortalidad (>50-70 %) si se retrasa; exige reanimación IV inmediata, antibióticos de amplio espectro (translocación bacteriana), anticoagulación inmediata con HEPARINA NO FRACCIONADA IV (frena propagación del trombo) y revascularización urgente (embolectomía quirúrgica o endovascular + resección de asas necróticas con 'second-look' a las 24-48 h).

**Descarte de distractores:**
- **A):** Esperar a que aparezca irritación peritoneal significa esperar necrosis transmural y perforación intestinal irreversible.
- **C):** Los vasoconstrictores esplácnicos como la vasopresina empeoran gravemente la isquemia mesentérica.
- **D):** Es una emergencia vascular-quirúrgica absoluta, nunca de manejo ambulatorio.

[← Volver al índice](LEEME.md)
