# Volumen 3 — Alta Complejidad, Críticos y Cirugía

**Módulo:** voltres · **Estado:** Aprobado 2026-12-09 · **Archivo:** `apps/enarm/data/vol3-enarm.json` · **Casos:** 91 · **Reactivos:** 280 · **F/M/D:** 112/153/15 · **Inglés:** 18

[← Volver al índice](LEEME.md)

## 1. enarm_voltres_c001 — Cardiología · Bloqueos Auriculoventriculares y Algoritmo ACLS de Bradicardia Sintomática

**Troncal:** mi · **Idioma:** es · **GPC:** Manual ACLS AHA / Guía ESC-AHA Bradiarritmias y Estimulación Cardíaca · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 74 años con hipertensión arterial ingresa a urgencias tras sufrir dos episodios de síncope súbito sin pródromos (crisis de Stokes-Adams) y mareo persistente. Signos vitales: TA 78/46 mmHg, FC 34 lpm, FR 22 rpm, SpO2 93 %, piel fría y diaforética, confusión leve. El trazo electrocardiográfico de 12 derivaciones muestra ondas P regulares a 82 lpm y complejos QRS anchos (140 ms) regulares a 34 lpm completamente independientes entre sí (disociación auriculoventricular completa, con intervalos PR totalmente variables).

### enarm_voltres_c001_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico electrocardiográfico exacto y la localización anatómica más probable del bloqueo considerando la morfología ancha del ritmo de escape ventricular?**

- **A)** Bloqueo AV de primer grado (PR >200 ms constante).
- **B)** Bloqueo AV de segundo grado Mobitz I (fenómeno de Wenckebach).
- ✅ **C)** Bloqueo AV de tercer grado (completo) de localización INFRANODAL (sistema His-Purkinje, manifestado por ritmo de escape ventricular lento <40 lpm con QRS ancho).
- **D)** Disfunción sinusal pura con pausa sinusal aislada.

**Explicación:** La disociación AV completa con frecuencia auricular (P) > frecuencia ventricular (QRS) independiente define el Bloqueo AV de 3er grado. Un escape lento (<40 lpm) de QRS ancho indica bloqueo infranodal/infra-Hisiano (alto riesgo de asistolia y mala respuesta a atropina).

**Descarte de distractores:**
- **A):** En el BAV de 1er grado todas las ondas P conducen un QRS con un PR prolongado fijo (>200 ms).
- **B):** En el Mobitz I el intervalo PR se alarga progresivamente en cada latido hasta que una onda P no conduce.
- **D):** En la disfunción sinusal fallan las ondas P (ausencia o bradicardia sinusal), mientras que aquí hay ondas P regulares a 82 lpm.

### enarm_voltres_c001_r2 (tratamiento · dificil)

**Ante la inestabilidad hemodinámica (TA 78/46, confusión) y bloqueo AV completo infranodal con QRS ancho, ¿cuál es la conducta inmediata más apropiada según ACLS?**

- ✅ **A)** Aplicar parches y activar MARCAPASOS TRANSCUTÁNEO de inmediato (sin retrasarlo esperando respuesta a atropina, pues los bloqueos infranodales tipo Mobitz II y BAV completo de QRS ancho suelen NO responder a atropina; como puente adicional se puede usar infusión de dopamina o adrenalina; atropina 1 mg IV es primera línea en bradicardias nodales pero nunca debe demorar el marcapasos).
- **B)** Administrar adenosina 6 mg IV en bolo rápido.
- **C)** Administrar dosis acumuladas de atropina hasta 10 mg esperando 45 minutos antes de considerar marcapasos.
- **D)** Iniciar metoprolol IV y programar consulta de cardiología en 2 semanas.

**Explicación:** Según ACLS, en bradicardia sintomática la dosis de atropina es 1 mg IV c/3-5 min (máx. 3 mg), pero en BAV de 2o grado Mobitz II y BAV de 3er grado de QRS ancho (infranodal) el vago casi no inerva el sistema His-Purkinje, por lo que la atropina suele fallar (e incluso puede paradójicamente empeorar el bloqueo) y el MARCAPASOS TRANSCUTÁNEO inmediato (seguido de transvenoso y definitivo) es la intervención salvavidas.

**Descarte de distractores:**
- **B):** La adenosina bloquea el nodo AV y se usa en TSV, agravaría la bradiarritmia.
- **C):** La dosis máxima de atropina es 3 mg totales y retrasar 45 min en choque precipita asistolia.
- **D):** Los betabloqueadores empeoran letalmente el bloqueo AV.

### enarm_voltres_c001_r3 (tratamiento · media)

**Una vez descartadas causas reversibles (hiperkalemia, intoxicación por digoxina/betabloqueadores o isquemia aguda inferior), ¿cuál de los siguientes bloqueos AV requiere implante de MARCAPASOS DEFINITIVO incluso si el paciente se encuentra asintomático?**

- **A)** Bloqueo AV de primer grado con PR de 220 ms en un atleta joven.
- **B)** Bloqueo AV de segundo grado Mobitz I (Wenckebach) nocturno benigno.
- ✅ **C)** Bloqueo AV de segundo grado MOBITZ II (PR constante con ondas P bloqueadas súbitamente) y Bloqueo AV de TERCER GRADO adquirido persistente (por alto riesgo de progresión súbita a asistolia y muerte súbita).
- **D)** Bloqueo incompleto de rama derecha aislado.

**Explicación:** Los bloqueos infranodales —Mobitz II (PR fijo que súbitamente deja de conducir) y BAV de 3er grado adquirido no reversible— constituyen indicación Clase I de marcapasos definitivo aun sin síntomas por su impredecible evolución a asistolia.

**Descarte de distractores:**
- **A):** El BAV de 1er grado asintomático leve en atletas refleja alto tono vagal y no requiere marcapasos.
- **B):** El Mobitz I (suprahisiano/nodal) asintomático es benigno y no requiere marcapasos.
- **D):** El bloqueo incompleto de rama derecha aislado no es indicación de marcapasos.

## 2. enarm_voltres_c002 — Cardiología · Torsades de Pointes (QT Largo) y Taquicardia Ventricular

**Troncal:** mi · **Idioma:** es · **GPC:** Manual ACLS AHA / Guía ESC Arritmias Ventriculares y Muerte Súbita · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 59 años hospitalizada por neumonía tratada con levofloxacino IV más haloperidol por agitación y furosemida IV presenta súbitamente síncope con convulsión hipóxica breve. Al conectar el monitor cardíaco se observan salvas recurrentes de taquicardia de complejo QRS ancho, polimorfa, con oscilación sinusoidal de la amplitud y polaridad de los complejos alrededor de la línea isoeléctrica ('torsión de puntas'). El ECG basal de hace 1 hora mostraba intervalo QTc prolongado de 580 ms. Laboratorios: K+ 2.8 mEq/L, Mg2+ 1.2 mg/dL. Actualmente tiene pulso palpable entre salvas.

### enarm_voltres_c002_r1 (tratamiento · facil)

**Con el diagnóstico de Torsades de Pointes (TV polimórfica asociada a QT largo adquirido por fármacos + hipokalemia/hipomagnesemia), ¿cuál es el fármaco de PRIMERA ELECCIÓN inmediato en paciente con pulso (y qué intervención corresponde si degenera en TV sin pulso)?**

- **A)** Amiodarona 300 mg IV en bolo para estabilizar la repolarización.
- ✅ **B)** SULFATO DE MAGNESIO IV (2 g en bolo lento en 2-15 min seguido de infusión si recurre, incluso si el magnesio sérico fuera normal) + suspender todos los fármacos prolongadores del QT + reponer potasio a >4.0-4.5 mEq/L; si pierde el pulso o está sostenida inestable: DESFIBRILACIÓN no sincronizada inmediata.
- **C)** Procainamida IV a dosis de carga.
- **D)** Adenosina 12 mg IV rápido.

**Explicación:** El Sulfato de Magnesio IV (2 g) es el tratamiento específico de primera elección en Torsades de Pointes porque suprime las posdespolarizaciones tempranas (sin acortar el QT). Si es refractaria a magnesio y está desencadenada por bradicardia ('pausa-dependiente'), se acelera la FC a 90-110 lpm con marcapasos temporal o isoproterenol (si es QT adquirido). Si el paciente pierde el pulso -> desfibrilación inmediata.

**Descarte de distractores:**
- **A):** La amiodarona (antiarrítmico clase III) PROLONGA aún más el intervalo QT y está CONTRAINDICADA en Torsades de Pointes.
- **C):** La procainamida (clase IA) también prolonga el QT y empeora la arritmia.
- **D):** La adenosina solo bloquea el nodo AV y no tiene efecto sobre taquicardias ventriculares polimórficas.

### enarm_voltres_c002_r2 (fisiopatologia · media)

**¿Qué grupos de fármacos de uso hospitalario frecuente son los principales responsables del Síndrome de QT Largo ADQUIRIDO?**

- ✅ **A)** Antiarrítmicos clase IA y III (amiodarona, sotalol, procainamida), antipsicóticos (haloperidol, ziprasidona), macrólidos (azitromicina, claritromicina), fluoroquinolonas (levofloxacino, moxifloxacino), antieméticos (ondansetrón) y antidepresivos tricíclicos/citalopram.
- **B)** Betabloqueadores cardioselectivos, IECA y metformina.
- **C)** Paracetamol, ácido fólico y omeprazol en dosis única.
- **D)** Penicilina G, cefazolina y gentamicina.

**Explicación:** Estos fármacos bloquean los canales rectificadores tardíos de potasio (IKr / hERG), prolongando la fase 3 del potencial de acción (intervalo QT) y favoreciendo posdespolarizaciones tempranas especialmente en presencia de hipokalemia, hipomagnesemia, hipocalcemia y bradicardia.

**Descarte de distractores:**
- **B):** Los betabloqueadores (como nadolol o propranolol) son de hecho el tratamiento protector de elección en el síndrome de QT largo CONGÉNITO.
- **C):** Paracetamol y ácido fólico no prolongan el intervalo QT.
- **D):** Los betalactámicos no prolongan el intervalo QT.

### enarm_voltres_c002_r3 (tratamiento · media)

**En contraste, si un masculino de 65 años con antecedente de infarto antiguo ingresa consciente, TA 116/74 mmHg, sin dolor torácico ni edema pulmonar, con Taquicardia Ventricular MONOMÓRFICA regular sostenida con pulso (QRS ancho 160 ms, FC 164 lpm, QT basal normal), ¿cuál es el manejo farmacológico inicial de elección (ACLS) antes de cardioversión eléctrica electiva si no revierte?**

- **A)** Desfibrilación no sincronizada sin sedación.
- ✅ **B)** Antiarrítmico IV: PROCAINAMIDA (primera elección si FEVI preservada sin IC) o AMIODARONA (150 mg IV en 10 min, preferida si cardiopatía estructural/ICFEr); si desarrolla hipotensión, angina, confusión o falla cardíaca -> CARDIOVERSIÓN ELÉCTRICA SINCRONIZADA inmediata (100 J bifásicos).
- **C)** Verapamilo IV en bolo rápido.
- **D)** Atropina 1 mg IV.

**Explicación:** En toda taquicardia regular de QRS ancho en paciente con cardiopatía isquémica previa se asume TV hasta demostrar lo contrario. Si está ESTABLE: amiodarona 150 mg IV en 10 min o procainamida (o cardioversión sincronizada bajo sedación). Si está INESTABLE con pulso: cardioversión sincronizada inmediata. Si SIN pulso: desfibrilación no sincronizada + RCP.

**Descarte de distractores:**
- **A):** En paciente consciente con pulso estable nunca se da desfibrilación no sincronizada (debe ser sincronizada si se cardioverte, previa sedación).
- **C):** El verapamilo IV en una TV puede precipitar hipotensión catastrófica y fibrilación ventricular.
- **D):** La atropina acelera la frecuencia cardíaca y está contraindicada en taquiarritmias.

## 3. enarm_voltres_c003 — Cardiología · Pericarditis Constrictiva vs Miocardiopatía Restrictiva

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-463-11 Pericarditis en el Adulto / Guía ESC Enfermedades del Pericardio · **NOM:** NOM-006-SSA2-2013 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 54 años originario de zona rural de México con antecedente de tuberculosis pleural tratada incompletamente hace 4 años acude por 8 meses de aumento progresivo del perímetro abdominal (ascitis refractaria desproporcionada a los edemas maleolares), disnea de esfuerzo, fatiga y hepatomegalia congestiva. A la exploración destaca ingurgitación yugular intensa que AUMENTA durante la inspiración profunda (signo de Kussmaul positivo), colapso 'y' prominente en el pulso venoso yugular y un ruido diastólico temprano de alta frecuencia tras S2 ('golpe o knock pericárdico'). La radiografía lateral de tórax y TC muestran un anillo denso de calcificación pericárdica.

### enarm_voltres_c003_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y la etiología MÁS FRECUENTE a nivel mundial y en países en vías de desarrollo como México?**

- **A)** Cirrosis hepática alcohólica descompensada — abuso de alcohol.
- ✅ **B)** Pericarditis constrictiva crónica (frecuentemente confundida con cirrosis hepática por la ascitis refractaria y hepatomegalia — la clave es la ingurgitación yugular masiva con signo de Kussmaul) — etiología #1 en países en vías de desarrollo: TUBERCULOSIS (en países desarrollados: idiopática/postviral y post-cirugía cardíaca/radioterapia).
- **C)** Taponamiento cardíaco agudo — disección aórtica.
- **D)** Estenosis tricuspídea reumática — fiebre reumática.

**Explicación:** La pericarditis constrictiva crea una coraza fibrosa/calcificada inextensible que impide el llenado diastólico medio-tardío (insuficiencia cardíaca derecha severa con ascitis precoz y signo de Kussmaul + knock pericárdico + calcificación en Rx/TC). En México y países endémicos, la tuberculosis pericárdica es causa primordial.

**Descarte de distractores:**
- **A):** En la cirrosis hepática las venas yugulares están planas/normales, nunca con ingurgitación masiva y signo de Kussmaul.
- **C):** El taponamiento cardíaco es agudo/subagudo con derrame líquido masivo, pulso paradójico y ausencia de colapso 'y', sin calcificación pericárdica.
- **D):** La estenosis tricuspídea produce retumbo diastólico que aumenta con la inspiración (Rivero-Carvallo), sin calcificación pericárdica.

### enarm_voltres_c003_r2 (estudio_inicial · dificil)

**¿Qué hallazgo hemodinámico característico en el cateterismo cardíaco confirma la restricción pericárdica constrictiva (y la diferencia de la miocardiopatía restrictiva como la amiloidosis cardíaca)?**

- ✅ **A)** Patrón ventricular en 'dip and plateau' (signo de la RAÍZ CUADRADA) con IGUALACIÓN de las presiones telediastólicas de las 4 cavidades cardíacas e interdependencia ventricular discordante durante la respiración (en ecocardiograma Doppler tisular el anillo mitral medial e' es NORMAL o AUMENTADO ['annulus reversus'], mientras en miocardiopatía restrictiva está severamente disminuido).
- **B)** Gradiente sistólico transaórtico >60 mmHg.
- **C)** Salto oximétrico >10 % entre aurícula derecha y ventrículo derecho.
- **D)** Presión venosa central de 2 mmHg.

**Explicación:** En la pericarditis constrictiva el llenado rápido inicial es normal seguido de un frenado brusco contra el pericardio rígido ('dip-plateau' o signo de la raíz cuadrada) e igualación de presiones diastólicas (<5 mmHg de diferencia entre VI y VD) con interdependencia ventricular acentuada (al inspirar sube la presión sistólica del VD y baja la del VI = discordancia, frente a concordancia en miocardiopatía restrictiva).

**Descarte de distractores:**
- **B):** El gradiente sistólico transaórtico corresponde a estenosis aórtica.
- **C):** El salto oximétrico en VD indica comunicación interventricular (CIV).
- **D):** La presión venosa central está marcadamente ELEVADA (>15-20 mmHg), no en 2 mmHg.

### enarm_voltres_c003_r3 (tratamiento · media)

**Ante una pericarditis constrictiva CRÓNICA con calcificación establecida y falla cardíaca derecha avanzada, ¿cuál es el ÚNICO tratamiento definitivo curativo?**

- **A)** Colchicina oral por 3 meses únicamente.
- **B)** Pericardiocentesis evacuadora con aguja.
- ✅ **C)** Pericardiectomía quirúrgica completa (decorticación pericárdica), manteniendo diuréticos suaves solo como alivio sintomático previo.
- **D)** Anticoagulación con warfarina de por vida.

**Explicación:** Solo en fases inflamatorias subagudas transitorias (<3 meses sin calcificación, con realce pericárdico en RM) puede revertir con AINE + colchicina o esteroides. Cuando ya hay fibrosis/calcificación crónica establecida, la PERICARDIECTOMÍA quirúrgica es el único tratamiento definitivo.

**Descarte de distractores:**
- **A):** La colchicina no disuelve una coraza pericárdica calcificada crónica.
- **B):** En la pericarditis constrictiva pura el problema es la fibrosis/calcificación del saco, no líquido drenable con aguja.
- **D):** La warfarina no modifica la constricción pericárdica.

## 4. enarm_voltres_c004 — Cardiología · Miocarditis Viral Aguda y Miocardiopatía por Estrés (Takotsubo)

**Troncal:** mi · **Idioma:** es · **GPC:** Guía ESC-AHA Miocarditis Aguda y Miocardiopatía de Takotsubo · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Masculino de 24 años previamente sano sin factores de riesgo cardiovascular acude a urgencias por disnea progresiva, palpitaciones y dolor precordial atípico 10 días después de un cuadro viral febril con mialgias y diarrea. TA 102/66 mmHg, FC 118 lpm, galope por S3 y estertores bibasales. ECG: taquicardia sinusal con cambios difusos inespecíficos del ST-T y extrasístoles ventriculares frecuentes. Laboratorios: troponina I ultrasensible 4,200 ng/L, BNP 1,800 pg/mL. Angio-TC coronaria: arterias coronarias epicárdicas completamente SANAS sin estenosis. Ecocardiograma: hipocinesia global biventricular con FEVI de 36 %.

### enarm_voltres_c004_r1 (estudio_inicial · media)

**Con alta sospecha clínica de Miocarditis Viral Aguda (agentes frecuentes: enterovirus/Coxsackie B, parvovirus B19, VHH-6, adenovirus, SARS-CoV-2), ¿cuál es el estudio de imagen NO INVASIVO de elección para confirmar inflamación y edema miocárdico (criterios de Lake Louise)?**

- ✅ **A)** Resonancia Magnética Cardíaca con gadolinio (evalúa edema en T2 y realce tardío con gadolinio de patrón NO isquémico — subepicárdico o intramiocárdico — cumpliendo criterios de Lake Louise; la biopsia endomiocárdica es estándar de oro solo en choque cardiogénico fulminante, arritmias malignas o sospecha de miocarditis de células gigantes/eosinofílica).
- **B)** Prueba de esfuerzo en banda sin fin hoy mismo.
- **C)** Radiografía simple de tórax en proyección oblicua.
- **D)** Serología viral pareada como método diagnóstico definitivo de primera línea.

**Explicación:** La Resonancia Magnética Cardíaca es el estudio no invasivo estándar de oro en miocarditis aguda (muestra patrón de realce tardío no isquémico subepicárdico/mesocárdico, a diferencia del infarto que es subendocárdico/transmural). La biopsia endomiocárdica se reserva para formas fulminantes, BAV/arritmias ventriculares refractarias o sospecha de miocarditis de células gigantes.

**Descarte de distractores:**
- **B):** La prueba de esfuerzo está ESTRICTAMENTE CONTRAINDICADA en miocarditis aguda por altísimo riesgo de arritmias ventriculares letales y muerte súbita.
- **C):** La radiografía no visualiza edema ni necrosis miocárdica.
- **D):** Las serologías virales rutinarias tienen muy bajo rendimiento diagnóstico y ya no se recomiendan de rutina.

### enarm_voltres_c004_r2 (tratamiento · media)

**En el manejo de la miocarditis viral aguda con disfunción ventricular (FEVI 36 %), ¿qué recomendación de actividad física es OBLIGATORIA y qué familia de medicamentos analgésicos debe EVITARSE?**

- **A)** Recomendar ejercicio aeróbico vigoroso diario para fortalecer el miocardio e ibuprofeno a dosis máximas.
- ✅ **B)** Tratamiento médico estándar de insuficiencia cardíaca (IECA/ARNI, betabloqueador al estabilizar, ARM, iSGLT2) + RESTRICCIÓN ESTRICTA DE EJERCICIO FÍSICO Y DEPORTE durante al menos 3 a 6 meses (hasta normalización de troponina, FEVI y ausencia de arritmias/edema) + EVITAR AINE (ibuprofeno/indometacina empeoran la inflamación y mortalidad en modelos de miocarditis viral).
- **C)** Iniciar inmunosupresión con ciclofosfamida en toda miocarditis viral leve sin biopsia.
- **D)** Indicar únicamente antibióticos de amplio espectro durante 14 días.

**Explicación:** Dos candados clave de miocarditis aguda: 1) Restricción deportiva por 3-6 meses (es causa mayor de muerte súbita en deportistas jóvenes por arritmias durante esfuerzo); 2) Evitar AINE (a diferencia de la pericarditis pura, en miocarditis con daño miocárdico los AINE aumentan necrosis y remodelado adverso).

**Descarte de distractores:**
- **A):** El ejercicio intenso y los AINE están formalmente contraindicados en miocarditis viral aguda.
- **C):** La inmunosupresión se reserva para miocarditis autoinmune, eosinofílica o de células gigantes confirmada por biopsia (descartando genoma viral activo).
- **D):** La etiología es predominantemente viral, no bacteriana.

### enarm_voltres_c004_r3 (diagnostico · facil)

**En contraste, una mujer posmenopáusica de 66 años acude a urgencias 2 horas después de recibir la noticia del fallecimiento súbito de su esposo con dolor torácico intenso, elevación del ST en V2-V5, troponina discretamente elevada, coronariografía completamente normal sin lesiones obstructivas y ventriculografía/ecocardiograma mostrando acinesia/abombamiento apical ('balonamiento apical') con hipercontractilidad de segmentos basales (que recupera por completo la FEVI en 4-8 semanas). ¿Cuál es el diagnóstico?**

- **A)** Miocardiopatía hipertrófica apical.
- ✅ **B)** Miocardiopatía por Estrés o Síndrome de Takotsubo ('síndrome del corazón roto', mediado por descarga masiva de catecolaminas; predominio >90 % en mujeres posmenopáusicas).
- **C)** Infarto transmural por ruptura de placa de descendente anterior.
- **D)** Pericarditis tuberculosa constrictiva.

**Explicación:** Mujer posmenopáusica + detonante emocional/físico agudo + cuadro clínico-ECG indistinguible de IAMCEST anterior + coronarias limpias + abombamiento apical transitorio en forma de vasija japonesa para pulpos ('takotsubo') definen la Miocardiopatía por Estrés (manejo de soporte de IC, vigilancia de obstrucción del TSVI/trombo apical, recuperación total usual en semanas).

**Descarte de distractores:**
- **A):** La MHO apical es una enfermedad genética crónica con hipertrofia del ápex ('en as de picas') y ondas T gigantes invertidas, no acinesia transitoria.
- **C):** La coronariografía descartó enfermedad coronaria obstructiva y ruptura de placa.
- **D):** No hay signos de constricción ni calcificación pericárdica.

## 5. enarm_voltres_c005 — Cardiología / UCI · Choque Cardiogénico, Perfiles de Swan-Ganz y Vasoactivos

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-357-18 / Consenso SCAI-AHA Manejo del Choque Cardiogénico · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/uci/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 63 años ingresa con IAMCEST anterior extenso evolucionado de 8 horas en estado de choque: TA 74/48 mmHg (TAM 56 mmHg), FC 124 lpm, extremidades frías con llenado capilar de 5 segundos, oliguria (10 mL/h), lactato arterial 5.2 mmol/L y estertores crepitantes bilaterales hasta campos medios (perfil clínico 'frío y húmedo' / Forrester IV / Killip IV).

### enarm_voltres_c005_r1 (diagnostico · media)

**¿Qué perfil hemodinámico invasivo (catéter de arteria pulmonar / Swan-Ganz) corresponde a un Choque Cardiogénico clásico (frente al Choque Séptico distributivo y al Choque Hipovolémico)?**

- **A)** Presión en Cuña Pulmonar (PCP) BAJA (<8 mmHg), Índice Cardíaco (IC) BAJO (<2.2 L/min/m2) y Resistencias Vasculares Sistémicas (RVS) ALTAS.
- **B)** PCP NORMAL/BAJA, Índice Cardíaco ALTO (>3.5 L/min/m2) y RVS BAJAS (<800 dinas).
- ✅ **C)** PCP ELEVADA (>18 mmHg, congestión pulmonar), Índice Cardíaco BAJO (<2.2 L/min/m2), Resistencias Vasculares Sistémicas (RVS) ELEVADAS (>1,200 dinas por vasoconstricción compensatoria) y Saturación Venosa Mixta de O2 (SvO2) BAJA (<60 % por alta extracción tisular).
- **D)** PCP ELEVADA, Índice Cardíaco ALTO y RVS BAJAS.

**Explicación:** Mapa hemodinámico esencial ENARM: 1) Cardiogénico: PCP ALTA, IC BAJO, RVS ALTAS, SvO2 BAJA; 2) Hipovolémico: PCP BAJA, IC BAJO, RVS ALTAS, SvO2 BAJA; 3) Séptico/Distributivo temprano: PCP BAJA/normal, IC ALTO (hiperdinámico), RVS BAJAS, SvO2 normal/ALTA; 4) Obstructivo (TEP/taponamiento): PVC alta, IC bajo, RVS altas.

**Descarte de distractores:**
- **A):** PCP baja + IC bajo + RVS altas corresponde al choque HIPOVOLÉMICO.
- **B):** IC alto + RVS bajas + PCP baja/normal corresponde al choque SÉPTICO (distributivo).
- **D):** En choque cardiogénico el índice cardíaco está severamente DEPRIMIDO (<2.2), nunca alto.

### enarm_voltres_c005_r2 (tratamiento · dificil)

**Además de la ÚNICA intervención demostrada para reducir drásticamente la mortalidad en choque cardiogénico por IAMCEST (REVASCULARIZACIÓN coronaria temprana urgente del vaso culpable, ensayo SHOCK/CULPRIT-SHOCK), ¿cuál es el vasopresor de PRIMERA ELECCIÓN para restaurar TAM >=65 mmHg?**

- **A)** Dopamina en dosis altas (estudio SOAP II demostró superioridad frente a noradrenalina).
- ✅ **B)** NORADRENALINA (norepinefrina) como vasopresor de primera línea (el ensayo SOAP II demostró MENOR mortalidad y MENOS arritmias frente a dopamina en choque cardiogénico), pudiendo asociar un inotrópico como DOBUTAMINA (o milrinona/levosimendán) una vez corregida la hipotensión crítica para mejorar el índice cardíaco.
- **C)** Adrenalina en infusión como primera elección en choque cardiogénico post-IAM.
- **D)** Fenilefrina pura en monoterapia a dosis máxima.

**Explicación:** Tanto en choque séptico como en choque cardiogénico, la NORADRENALINA es el vasopresor de primera elección (menos taquiarritmias y menor mortalidad que dopamina [SOAP II] y menos choque refractario/acidosis láctica que adrenalina [OptimaCC]). La dobutamina se añade como soporte inotrópico para elevar el gasto cardíaco.

**Descarte de distractores:**
- **A):** El estudio SOAP II demostró exactamente lo contrario: la dopamina causó MAYOR mortalidad y más arritmias en choque cardiogénico.
- **C):** El estudio OptimaCC mostró mayor choque refractario y acidosis láctica con adrenalina vs noradrenalina en choque cardiogénico.
- **D):** La fenilefrina (agonista alfa-1 puro) dispara la poscarga del VI sin apoyo inotrópico y desploma aún más el gasto cardíaco.

### enarm_voltres_c005_r3 (diagnostico · facil)

**En la clasificación clínica de Killip y Kimball para pronóstico intrahospitalario del Infarto Agudo de Miocardio, ¿qué define exactamente a cada clase (I a IV)?**

- ✅ **A)** Killip I: sin falla cardíaca (pulmones limpios, sin S3); Killip II: insuficiencia cardíaca leve-moderada (estertores en <50 % de campos pulmonares, S3 o ingurgitación yugular); Killip III: edema agudo pulmonar franco (estertores >50 % de campos); Killip IV: CHOQUE CARDIOGÉNICO (mortalidad más alta).
- **B)** Killip I: choque cardiogénico; Killip IV: sin síntomas.
- **C)** Killip evalúa únicamente el porcentaje de estenosis coronaria en la angiografía.
- **D)** Killip III se define exclusivamente por elevación del ST >5 mm.

**Explicación:** La clasificación de Killip-Kimball estratifica el riesgo clínico a pie de cama en IAM: I (sin falla, mortalidad ~5 %), II (estertores basales <50 % o S3), III (edema agudo pulmonar >50 %) y IV (choque cardiogénico, mortalidad intrahospitalaria ~40-50 % incluso con ICP).

**Descarte de distractores:**
- **B):** Invierte el orden de gravedad (I es la más leve y IV es choque cardiogénico).
- **C):** La clasificación de flujo coronario angiográfico es TIMI (0 a 3), no Killip.
- **D):** Killip es una clasificación 100 % clínica de falla cardíaca, no electrocardiográfica.

### enarm_voltres_c005_r4 (tratamiento · media)

**En este paciente con IAMCEST y enfermedad coronaria multivaso en choque cardiogénico (ensayo CULPRIT-SHOCK), ¿cuál estrategia de intervención coronaria percutánea (ICP) en el procedimiento índice demostró MENOR mortalidad y menor necesidad de diálisis a 30 días?**

- **A)** Revascularizar inmediatamente TODAS las lesiones coronarias significativas (multivaso) en el mismo procedimiento índice aunque el paciente esté en choque.
- ✅ **B)** Revascularizar ÚNICAMENTE la ARTERIA CULPABLE del infarto durante el procedimiento índice de emergencia (con opción de revascularización escalonada posterior de las lesiones no culpables una vez estabilizado).
- **C)** No realizar coronariografía y administrar estreptoquinasa IV.
- **D)** Colocar balón de contrapulsación intraaórtico de rutina como única medida sin cateterismo (demostró reducir mortalidad en IABP-SHOCK II).

**Explicación:** El ensayo CULPRIT-SHOCK demostró que en choque cardiogénico con enfermedad multivaso, tratar SOLO la lesión culpable en la emergencia (menos tiempo de procedimiento, menos contraste y menos LRA) reduce mortalidad a 30 días frente a ICP multivaso inmediata. Asimismo, el ensayo IABP-SHOCK II demostró que el balón intraaórtico de rutina NO reduce la mortalidad en choque cardiogénico post-IAM.

**Descarte de distractores:**
- **A):** La ICP multivaso inmediata en choque cardiogénico incrementó mortalidad e insuficiencia renal aguda en CULPRIT-SHOCK.
- **C):** La ICP primaria es muy superior a la fibrinólisis en choque cardiogénico.
- **D):** El estudio IABP-SHOCK II demostró que el uso rutinario del balón intraaórtico NO reduce la mortalidad.

## 6. enarm_voltres_c006 — Endocrinología · Hipoglucemia en No Diabético, Insulinoma (Tríada de Whipple) y Péptido C

**Troncal:** mi · **Idioma:** es · **GPC:** Guía Endocrine Society Evaluación y Manejo de Hipoglucemia en Adultos / GPC Endocrinología · **NOM:** NOM-015-SSA2-2010 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Femenina de 43 años sin diagnóstico de diabetes mellitus ni consumo de medicamentos hipoglucemiantes acude por episodios recurrentes matutinos en ayuno de sudoración fría, palpitaciones, confusión mental y visión borrosa que ceden en 10 minutos tras beber jugo azucarado, acompañados de ganancia de 6 kg en los últimos 6 meses. Durante una prueba de ayuno supervisado de 72 horas desarrolla confusión con glucosa plasmática venosa de 41 mg/dL; en la muestra tomada en ese instante se reporta: insulina sérica 18 mcU/mL (inapropiadamente alta), péptido C elevado (4.2 ng/mL), proinsulina elevada, beta-hidroxibutirato bajo (<2.7 mmol/L) y tamizaje toxicológico negativo para sulfonilureas.

### enarm_voltres_c006_r1 (diagnostico · facil)

**¿Cómo se denomina la tríada diagnóstica que confirma hipoglucemia clínicamente significativa y qué diagnóstico diferencial clave descarta el nivel ELEVADO de Péptido C?**

- **A)** Tríada de Virchow — descarta feocromocitoma.
- ✅ **B)** Tríada de Whipple (1. Síntomas neuroglucopénicos/autonómicos compatibles, 2. Glucosa plasmática baja documentada <55 mg/dL, 3. Resolución de síntomas al elevar la glucemia) — el PÉPTIDO C ELEVADO confirma producción ENDÓGENA de insulina (descarta hipoglucemia facticia por inyección de insulina EXÓGENA, donde la insulina está alta pero el péptido C está SUPRIMIDO/bajo); con sulfonilureas negativas confirma INSULINOMA.
- **C)** Tríada de Cushing — descarta diabetes tipo 1.
- **D)** Tríada de Charcot — confirma sobredosis de metformina.

**Explicación:** La proinsulina endógena se escinde en cantidades equimolares de insulina y péptido C. Por eso: 1) Insulinoma = insulina alta + péptido C alto + sulfonilureas negativas; 2) Uso de sulfonilureas = insulina alta + péptido C alto + tamizaje de sulfonilureas POSITIVO; 3) Inyección de insulina exógena = insulina alta + péptido C SUPRIMIDO/bajo.

**Descarte de distractores:**
- **A):** La tríada de Virchow corresponde a trombosis venosa.
- **C):** La tríada de Cushing corresponde a hipertensión intracraneal severa.
- **D):** La metformina en monoterapia casi nunca produce hipoglucemia severa porque no estimula secreción de insulina.

### enarm_voltres_c006_r2 (tratamiento · media)

**Confirmado bioquímicamente el insulinoma (>90 % solitarios, benignos e intrapancreáticos; recordar descartar MEN 1 si es múltiple), ¿cuál es el tratamiento curativo definitivo y el fármaco puente que inhibe la secreción de insulina si requiere control previo a cirugía?**

- ✅ **A)** Enucleación o resección quirúrgica del insulinoma (previa localización por TC/RM pancreática o ultrasonido endoscópico); fármaco médico puente: DIAZÓXIDO (abre canales K-ATP de la célula beta inhibiendo liberación de insulina) u octreótide.
- **B)** Administración crónica de glibenclamida oral.
- **C)** Quimioterapia citotóxica sistémica sin cirugía.
- **D)** Pancreatectomía total profiláctica obligatoria en todos los insulinomas de 1 cm.

**Explicación:** La resección/enucleación quirúrgica cura >90 % de los insulinomas esporádicos benignos. Mientras se localiza o en pacientes inoperables, el diazóxido (junto con comidas frecuentes ricas en carbohidratos complejos) suprime la liberación de insulina.

**Descarte de distractores:**
- **B):** La glibenclamida cierra canales K-ATP estimulando aún más la secreción de insulina y provocaría coma hipoglucémico mortal.
- **C):** La quimioterapia se reserva para el <10 % de insulinomas malignos metastásicos.
- **D):** En un insulinoma único pequeño basta la enucleación o resección parcial preservando parénquima pancreático.

### enarm_voltres_c006_r3 (tratamiento · facil)

**En un paciente diabético que ingresa a urgencias en coma hipoglucémico (glucosa capilar de 28 mg/dL, incapaz de proteger vía aérea) y cuenta con acceso venoso periférico, ¿cuál es la regla terapéutica inmediata (frente a un paciente despierto que tolera vía oral)?**

- **A)** Forzar ingesta oral de jugo de naranja aunque esté inconsciente.
- ✅ **B)** Paciente inconsciente con vía IV: administrar 25 g de DEXTROSA IV (50 mL de solución glucosada al 50 %, o 250 mL al 10 %) en bolo lento (si no hay vía IV: GLUCAGÓN 1 mg IM o intranasal); Paciente consciente: 'Regla del 15' (15 g de carbohidratos de absorción rápida VO, reevaluar glucosa capilar en 15 min y repetir si <70 mg/dL).
- **C)** Administrar insulina regular 5 UI IV para equilibrar metabolismo.
- **D)** Administrar solución salina 0.9 % pura sin glucosa y repetir glucemia en 2 horas.

**Explicación:** La hipoglucemia grave con alteración del estado mental (Nivel 3) nunca se trata por vía oral por riesgo de broncoaspiración; se corrige de inmediato con dextrosa IV (25 g) o glucagón IM/intranasal si no hay acceso IV (en sobredosis de sulfonilureas observar >=24 h y usar octreótide SC si hipoglucemia refractaria por rebote insulínico).

**Descarte de distractores:**
- **A):** Dar líquidos orales a un paciente en coma provoca broncoaspiración severa.
- **C):** La insulina profundiza el coma hipoglucémico y causa daño cerebral irreversible.
- **D):** La solución salina sin dextrosa no corrige la neuroglucopenia.

## 7. enarm_voltres_c007 — Endocrinología · Hiperaldosteronismo Primario (Síndrome de Conn)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-076-08 Hipertensión Secundaria / Endocrine Society Primary Aldosteronism · **NOM:** NOM-030-SSA2-2009 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Femenina de 42 años con hipertensión arterial resistente (TA 164/102 mmHg pese a amlodipino, losartán y metoprolol) acude por debilidad muscular leve y calambres nocturnos. Niega consumo de diuréticos o laxantes. Exploración sin edemas periféricos ni estigmas de Cushing. Laboratorios: K+ sérico 2.9 mEq/L, Na+ 144 mEq/L, HCO3 31 mEq/L (alcalosis metabólica), creatinina 0.8 mg/dL.

### enarm_voltres_c007_r1 (estudio_inicial · facil)

**Ante hipertensión resistente + hipokalemia espontánea + alcalosis metabólica (sospecha de Hiperaldosteronismo Primario — causa endocrina #1 de HTA secundaria), ¿cuál es la prueba de TAMIZAJE inicial de primera elección?**

- ✅ **A)** Relación Aldosterona Plasmática / Actividad de Renina Plasmática (ARR: aldosterona ELEVADA con renina SUPRIMIDA -> relación ARR >20-30), seguida de prueba confirmatoria (ej. sobrecarga oral o IV de sodio) y TC de glándulas suprarrenales.
- **B)** Metanefrinas urinarias de 24 horas exclusivamente.
- **C)** Biopsia renal percutánea.
- **D)** Prueba de tolerancia a la glucosa con 75 g.

**Explicación:** El exceso autónomo de aldosterona reabsorbe Na+ (HTA sin edema por fenómeno de escape de aldosterona) y excreta K+ e H+ (hipokalemia + alcalosis metabólica) suprimiendo por retroalimentación la renina. La prueba de tamizaje es la relación Aldosterona/Renina (ARR elevada con renina suprimida).

**Descarte de distractores:**
- **B):** Las metanefrinas estudian feocromocitoma (crisis paroxísticas adrenérgicas).
- **C):** La biopsia renal no diagnostica adenomas ni hiperplasia suprarrenal.
- **D):** La CTOG 75 g diagnostica diabetes mellitus.

### enarm_voltres_c007_r2 (tratamiento · media)

**Para definir el tratamiento curativo, ¿cómo se maneja un adenoma suprarrenal unilateral productor de aldosterona (Síndrome de Conn clásico) frente a una hiperplasia suprarrenal bilateral idiopática (causa más frecuente de hiperaldosteronismo primario)?**

- **A)** En ambos casos se realiza adrenalectomía bilateral total inmediata.
- ✅ **B)** Adenoma unilateral (confirmado en >35 años con muestreo venoso suprarrenal para lateralización): ADRENALECTOMÍA LAPAROSCÓPICA unilateral (curativa); Hiperplasia suprarrenal bilateral (o pacientes no candidatos a cirugía): tratamiento médico con antagonista de receptor mineralocorticoide (ESPIRONOLACTONA o eplerenona).
- **C)** En ambos casos el tratamiento definitivo es hidroclorotiazida a dosis máxima.
- **D)** En el adenoma unilateral se indica únicamente quimioterapia con mitotano.

**Explicación:** Distinguir enfermedad unilateral (adenoma de Conn -> cirugía laparoscópica) de hiperplasia bilateral (~60 % -> espironolactona o eplerenona, siendo eplerenona preferida si aparece ginecomastia dolorosa por espironolactona) es clave, apoyándose en el muestreo venoso suprarrenal en mayores de 35 años porque los incidentalomas no funcionantes son muy frecuentes.

**Descarte de distractores:**
- **A):** La adrenalectomía bilateral produciría insuficiencia suprarrenal crónica innecesaria cuando la hiperplasia bilateral se controla perfectamente con espironolactona.
- **C):** Las tiazidas empeoran peligrosamente la hipokalemia.
- **D):** El mitotano se emplea únicamente en carcinoma corticosuprarrenal maligno.

### enarm_voltres_c007_r3 (diagnostico · media)

**Si en una paciente joven con HTA severa e hipokalemia tanto la aldosterona como la RENINA están ELEVADAS (hiperaldosteronismo secundario) y se ausculta un soplo sistolo-diastólico en flanco/periumbilical, ¿cuál es la causa vascular más probable (en mujer joven vs hombre anciano fumador)?**

- ✅ **A)** Estenosis de la arteria renal — en mujer joven (<40 años): DISPLASIA FIBROMUSCULAR ('signo en collar de perlas' en angio-TC -> angioplastia con balón); en adulto mayor fumador: ATEROSCLEROSIS ostial renal.
- **B)** Síndrome de Liddle — renina y aldosterona suprimidas.
- **C)** Síndrome de Conn — renina suprimida.
- **D)** Feocromocitoma — causa estenosis bilateral de venas renales.

**Explicación:** La hipertensión renovascular produce hipoperfusión renal que dispara la RENINA y secundariamente la aldosterona (hiperaldosteronismo secundario). En mujeres jóvenes la etiología #1 es displasia fibromuscular (responde excelentemente a angioplastia transluminal sin stent); en mayores ateroscleróticos es placa proximal (vigilar empeoramiento de creatinina >30 % al iniciar IECA/ARA-II en estenosis bilateral).

**Descarte de distractores:**
- **B):** El síndrome de Liddle (mutación activadora del canal ENaC) cursa con HTA e hipokalemia pero con renina Y aldosterona SUPRIMIDAS.
- **C):** El síndrome de Conn tiene renina suprimida, no elevada.
- **D):** El feocromocitoma no causa soplo arterial renal en collar de perlas.

## 8. enarm_voltres_c008 — Endocrinología · Patología Hipofisaria: Prolactinoma y Acromegalia

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-668-13 Diagnóstico y Tratamiento de Hiperprolactinemia / GPC Acromegalia · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Femenina de 29 años acude por amenorrea secundaria de 7 meses, secreción láctea bilateral espontánea por ambos pezones (galactorrea), cefalea frontal leve y dificultad reciente para ver los vehículos que se acercan por los lados al cruzar la calle (hemianopsia bitemporal por compresión del quiasma óptico). Prueba de embarazo negativa, TSH normal, sin consumo de antipsicóticos ni metoclopramida. Prolactina sérica: 310 ng/mL (normal <25 ng/mL). RM de silla turca con gadolinio: macroadenoma hipofisario de 1.6 cm con extensión supraselar.

### enarm_voltres_c008_r1 (tratamiento · facil)

**A diferencia de casi todos los demás macroadenomas hipofisarios con compresión quiasmática, ¿cuál es el tratamiento de PRIMERA ELECCIÓN para este macroprolactinoma (adenoma hipofisario funcionante más frecuente)?**

- **A)** Resección quirúrgica transesfenoidal de urgencia como primera línea obligatoria en todos los prolactinomas.
- ✅ **B)** Terapia médica con AGONISTA DOPAMINÉRGICO: CABERGOLINA (primera elección por mayor eficacia, vida media larga 1-2 veces/semana y mejor tolerancia; alternativa: bromocriptina, preferida si se busca embarazo inmediato) — reduce rápidamente la prolactina y ENCOGE el tamaño tumoral descomprimiendo el quiasma óptico sin necesidad de cirugía en >80-90 %.
- **C)** Radioterapia estereotáxica holocraneana de primera intención.
- **D)** Haloperidol oral para bloquear secreción hipofisaria.

**Explicación:** La dopamina hipotalámica inhibe tónicamente la secreción de prolactina. El prolactinoma es el ÚNICO tumor hipofisario cuyo tratamiento de primera línea —incluso siendo macroadenoma con hemianopsia bitemporal— es MÉDICO con agonistas dopaminérgicos (cabergolina > bromocriptina). La cirugía transesfenoidal se reserva solo para resistencia/intolerancia al fármaco o apoplejía hipofisaria con pérdida visual progresiva.

**Descarte de distractores:**
- **A):** La cirugía transesfenoidal es primera línea para acromegalia, enfermedad de Cushing y macroadenomas no funcionantes con compresión quiasmática, pero NO para prolactinomas.
- **C):** La radioterapia es último recurso por riesgo de hipopituitarismo.
- **D):** El haloperidol es un antagonista dopaminérgico que ELEVA la prolactina.

### enarm_voltres_c008_r2 (estandar_oro · media)

**En otro paciente masculino de 44 años que nota crecimiento progresivo de manos y pies (tuvo que cambiar 2 tallas de zapato y cortar su anillo), prognatismo mandibular, macroglosia, hipertensión, diabetes y síndrome del túnel del carpo bilateral (sospecha de ACROMEGALIA), ¿cuál es la prueba de TAMIZAJE inicial y la prueba CONFIRMATORIA estándar de oro?**

- **A)** Tamizaje: medición aislada de hormona de crecimiento (GH) matutina — Confirmatoria: prueba de restricción hídrica.
- ✅ **B)** Tamizaje: nivel sérico de FACTOR DE CRECIMIENTO SIMILAR A LA INSULINA TIPO 1 (IGF-1 / somatomedina C, refleja secreción integrada de GH sin picos pulsátiles); Confirmatoria: Prueba de Supresión de GH con CARGA ORAL DE 75 g DE GLUCOSA (en sujetos sanos la hiperglucemia suprime GH <0.4-1.0 ng/mL; en acromegalia NO suprime), seguida de RM hipofisaria.
- **C)** Tamizaje: cortisol libre urinario — Confirmatoria: ACTH plasmática.
- **D)** Tamizaje: prolactina sérica — Confirmatoria: radiografía de cráneo.

**Explicación:** La GH basal aleatoria NO sirve para diagnosticar acromegalia porque se secreta en pulsos; el tamizaje ideal es IGF-1 (ajustado a edad/sexo) y la confirmación es falta de supresión de GH tras CTOG 75 g. El tratamiento de primera línea en acromegalia es cirugía transesfenoidal (análogos de somatostatina como octreótide/lanreótide o pegvisomant si persiste activa; causa #1 de muerte: enfermedad cardiovascular + tamizaje obligado de pólipos/cáncer de colon).

**Descarte de distractores:**
- **A):** La GH aislada puede salir normal entre pulsos o falsamente alta por estrés/ejercicio.
- **C):** Cortisol y ACTH evalúan síndrome de Cushing.
- **D):** La prolactina no diagnostica acromegalia (aunque puede co-secretarse ligeramente en tumores mixtos).

### enarm_voltres_c008_r3 (complicacion · media)

**En un paciente con macroadenoma hipofisario conocido que acude súbitamente a urgencias por cefalea explosiva retroorbitaria, pérdida visual aguda, oftalmoplejía (parálisis del III par) e hipotensión refractaria (Apoplejía Hipofisaria por hemorragia/infarto agudo intratumoral), ¿cuál es el fármaco IV INMEDIATO salvavidas antes de la RM y neurocirugía?**

- ✅ **A)** Hidrocortisona IV inmediata en dosis de estrés (100 mg IV bolo seguido de 50-100 mg c/6-8 h) para tratar la insuficiencia suprarrenal secundaria aguda potencialmente fatal + reanimación con cristaloides y valoración neuroquirúrgica urgente para descompresión transesfenoidal.
- **B)** Cabergolina oral únicamente.
- **C)** Levotiroxina IV sin esteroides.
- **D)** Trombólisis sistémica con alteplasa.

**Explicación:** La apoplejía hipofisaria provoca panhipopituitarismo agudo cuya amenaza mortal inmediata es el déficit súbito de ACTH/cortisol (choque adrenal refractario). Administrar HIDROCORTISONA IV empírica inmediata salva la vida mientras se coordina RM de silla turca y descompresión quirúrgica por déficit neuro-oftalmológico.

**Descarte de distractores:**
- **B):** La cabergolina no corrige el choque por insuficiencia adrenal ni evacúa una hemorragia hipofisaria compresiva.
- **C):** Dar levotiroxina sin hidrocortisona agrava la crisis adrenal.
- **D):** La trombólisis en una hemorragia hipofisaria es letal.

## 9. enarm_voltres_c009 — Endocrinología · Diabetes Insípida Central vs Nefrogénica (Prueba de Deshidratación / Desmopresina)

**Troncal:** mi · **Idioma:** es · **GPC:** Manual de Endocrinología Clínica / Abordaje del Síndrome Poliúrico-Polidípsico · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Masculino de 34 años en día 3 postoperatorio de resección transesfenoidal de un craneofaringioma desarrolla poliuria masiva (6.5 litros de orina clara en 24 horas) y sed intensa. Laboratorios: glucosa sérica 92 mg/dL, calcio sérico 9.1 mg/dL, Na+ sérico 152 mEq/L, osmolaridad plasmática 312 mOsm/kg y osmolaridad urinaria de 125 mOsm/kg (densidad urinaria 1.003). Al administrar 2 mcg de desmopresina (DDAVP) IV, la osmolaridad urinaria aumenta bruscamente de 125 a 460 mOsm/kg (>50-100 % de incremento) y el gasto urinario cae de inmediato.

### enarm_voltres_c009_r1 (diagnostico · facil)

**Con hipernatremia (152 mEq/L), orina marcadamente diluida (<300 mOsm/kg) y excelente respuesta concentradora (>50 % de aumento de osmolaridad urinaria) tras desmopresina, ¿cuál es el diagnóstico exacto y su tratamiento de elección?**

- **A)** Polidipsia primaria psicógena — restricción hídrica estricta.
- **B)** Diabetes Insípida NEFROGÉNICA — hidroclorotiazida y amilorida.
- ✅ **C)** Diabetes Insípida CENTRAL (deficiencia de secreción neurohipofisaria de vasopresina/ADH tras cirugía selar, TCE o tumor) — tratamiento de elección: DESMOPRESINA (DDAVP análogo sintético selectivo V2, vía intranasal, oral o parenteral) y reposición controlada de agua libre.
- **D)** SIADH postoperatorio — solución salina hipertónica al 3 %.

**Explicación:** La respuesta >50 % en la osmolaridad urinaria tras administrar desmopresina demuestra que el túbulo colector renal SÍ responde a ADH y que el defecto era la falta de hormona hipofisaria (Diabetes Insípida Central). En la polidipsia primaria el Na+ basal suele ser normal-bajo y la orina SÍ concentra al restringir agua.

**Descarte de distractores:**
- **A):** En polidipsia primaria el Na+ sérico tiende a estar normal-bajo (<135-138) y el paciente concentra la orina al privarlo de agua.
- **B):** En diabetes insípida nefrogénica el riñón es resistente a ADH y NO responde (<10 % cambio) tras desmopresina.
- **D):** El SIADH produce hiponatremia con orina concentrada, exactamente lo opuesto a la diabetes insípida.

### enarm_voltres_c009_r2 (tratamiento · media)

**Si en lugar de responder a la desmopresina la osmolaridad urinaria hubiera permanecido en 130 mOsm/kg en un paciente usuario crónico de LITIO (o con hipercalcemia / hipokalemia severa), ¿qué diagnóstico y qué terapia paradójica de primera línea corresponden?**

- ✅ **A)** Diabetes Insípida NEFROGÉNICA — además de corregir causa (retirar litio si es posible, corregir Ca2+/K+) y dieta baja en sodio/proteínas: DIURÉTICOS TIAZÍDICOS (hidroclorotiazida -> depleción leve de volumen que aumenta reabsorción proximal de agua y sodio reduciendo el volumen entregado al colector) + AMILORIDA (especialmente en toxicidad por litio porque bloquea la entrada de litio a la célula principal por canales ENaC) o AINE (indometacina).
- **B)** Diabetes Insípida Central parcial — desmopresina a dosis triple.
- **C)** Diabetes mellitus tipo 2 — insulina glargina.
- **D)** Insuficiencia adrenal — hidrocortisona.

**Explicación:** La Diabetes Insípida Nefrogénica (causas adquiridas #1: litio, hipercalcemia, hipokalemia) NO responde a desmopresina. Paradójicamente, las TIAZIDAS + dieta hiposódica reducen la poliuria en ~50 %, y la amilorida bloquea específicamente la captación tubular de litio.

**Descarte de distractores:**
- **B):** La ausencia de respuesta a DDAVP confirma resistencia renal (nefrogénica), no déficit central.
- **C):** La glucosa sérica es normal (92 mg/dL).
- **D):** La insuficiencia adrenal cursa con hiponatremia, no poliuria hipernatrémica.

### enarm_voltres_c009_r3 (complicacion · media)

**Al corregir la hipernatremia crónica (>48 horas) en un paciente sin acceso libre a agua, ¿cuál es la velocidad máxima segura de descenso del sodio sérico en 24 horas y la complicación neurológica que ocurre si se corrige demasiado rápido con agua libre/dextrosa?**

- ✅ **A)** Bajar el Na+ máximo 8 a 10 mEq/L en 24 horas (~0.5 mEq/L/h) para evitar EDEMA CEREBRAL y herniación (por entrada súbita de agua a neuronas que habían acumulado osmoles idiogénicos).
- **B)** Bajar el Na+ 25 mEq/L en las primeras 4 horas para normalizar rápido.
- **C)** La corrección rápida de hipernatremia causa mielinólisis central pontina.
- **D)** No existe límite de velocidad al corregir hipernatremia crónica.

**Explicación:** Espejo crítico de disnatremias ENARM: Corregir HIPONATREMIA crónica muy rápido (>8-10 mEq/L/24 h) -> Desmielinización osmótica (mielinólisis pontina). Corregir HIPERNATREMIA crónica muy rápido (>10 mEq/L/24 h) -> EDEMA CEREBRAL y convulsiones.

**Descarte de distractores:**
- **B):** Descender 25 mEq/L en 4 horas provoca edema cerebral severo y herniación.
- **C):** La mielinólisis pontina ocurre por corrección demasiado rápida de HIPONATREMIA crónica, no de hipernatremia.
- **D):** Ambas disnatremias crónicas requieren corrección gradual estrictamente monitorizada (<=8-10 mEq/L/24 h).

## 10. enarm_voltres_c010 — Metabolismo · Dislipidemias, Estatinas de Alta Intensidad e Hipertrigliceridemia Severa

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-233-09 Diagnóstico y Tratamiento de Dislipidemias (Hipercolesterolemia) / Guías AHA-ACC-ESC · **NOM:** NOM-037-SSA2-2012 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** gpc_nom

> Masculino de 48 años con obesidad abdominal, diabetes mellitus tipo 2 descontrolada (HbA1c 9.8 %) y consumo frecuente de alcohol acude a consulta con perfil lipídico en ayuno reportando: colesterol total 310 mg/dL, triglicéridos 1,180 mg/dL, HDL 28 mg/dL, y xantomas eruptivos amarillentos en glúteos y superficies extensoras.

### enarm_voltres_c010_r1 (tratamiento · facil)

**Con triglicéridos >500 mg/dL (especialmente >=1,000 mg/dL), ¿cuál es el riesgo agudo prioritario que obliga a iniciar farmacoterapia inmediata y cuál es el grupo farmacológico de PRIMERA ELECCIÓN para bajar rápidamente los triglicéridos?**

- ✅ **A)** Riesgo agudo prioritario: PANCREATITIS AGUDA hipertrigliceridémica — primera línea farmacológica: FIBRATOS (fenofibrato o bezafibrato, activadores PPAR-alfa que reducen TG en 30-50 %; preferir FENOFIBRATO sobre gemfibrozilo si se combinará con estatina por menor riesgo de rabdomiólisis) + ácidos grasos omega-3 (icosapento de etilo), restricción estricta de grasas/azúcares/alcohol y control intensivo de DM2.
- **B)** Riesgo agudo: hemorragia cerebral — primera línea: colestiramina (resina secuestradora de ácidos biliares).
- **C)** Riesgo agudo: síndrome nefrótico — primera línea: ezetimiba en monoterapia.
- **D)** Con triglicéridos de 1,180 mg/dL basta únicamente con dieta sin medicamentos.

**Explicación:** Cuando los triglicéridos superan 500 mg/dL (y dramáticamente >1,000 mg/dL por quilomicronemia), la prioridad clínica inmediata es prevenir PANCREATITIS AGUDA mediante fibratos (fenofibrato preferido si requiere estatina concomitante), omega-3, suspensión de alcohol y control glucémico. En pancreatitis aguda ya establecida con TG >1,000 mg/dL se utiliza infusión de INSULINA regular IV (activa la lipoproteína lipasa degradando quilomicrones) o plasmaféresis.

**Descarte de distractores:**
- **B):** Las resinas secuestradoras de ácidos biliares (colestiramina) ELEVAN los triglicéridos y están contraindicadas en hipertrigliceridemia.
- **C):** Ezetimiba reduce colesterol LDL (~18-20 %) pero tiene efecto mínimo sobre triglicéridos muy altos.
- **D):** Por encima de 500-1,000 mg/dL siempre se inicia tratamiento farmacológico inmediato junto con cambios dietéticos.

### enarm_voltres_c010_r2 (tratamiento · media)

**En otro paciente con enfermedad cardiovascular aterosclerótica establecida (IAM previo) o con LDL basal >=190 mg/dL (sospecha de hipercolesterolemia familiar), ¿qué dosis exacta define una ESTATINA DE ALTA INTENSIDAD (reduce LDL >=50 %) y cuál es la meta de LDL actual en muy alto riesgo cardiovascular (ESC)?**

- **A)** Pravastatina 10 mg o simvastatina 10 mg — meta LDL <160 mg/dL.
- ✅ **B)** ATORVASTATINA 40 a 80 mg/día o ROSUVASTATINA 20 a 40 mg/día — meta en muy alto riesgo (IAM/EVC previo): LDL <55 mg/dL (y reducción >=50 % del basal; añadir ezetimiba y luego inhibidor de PCSK9 [evolocumab/alirocumab] si no alcanza meta).
- **C)** Gemfibrozilo 600 mg cada 12 horas combinado con simvastatina 80 mg.
- **D)** Atorvastatina 10 mg cada 48 horas — meta LDL <130 mg/dL.

**Explicación:** Los únicos dos esquemas de estatinas de alta intensidad (descenso de LDL >=50 %) son Atorvastatina 40-80 mg y Rosuvastatina 20-40 mg. En prevención secundaria de muy alto riesgo las guías ESC fijan meta estricta de LDL <55 mg/dL (AHA <70 mg/dL), escalando secuencialmente con ezetimiba e inhibidores de PCSK9.

**Descarte de distractores:**
- **A):** Pravastatina 10 mg y simvastatina 10 mg son dosis de baja intensidad (<30 % reducción) y LDL <160 es totalmente inadecuado en alto riesgo.
- **C):** La combinación GEMFIBROZILO + estatina (y especialmente simvastatina 80 mg) conlleva altísimo riesgo de MIOPATÍA GRAVE / RABDOMIÓLISIS y está contraindicada.
- **D):** Atorvastatina 10 mg es intensidad moderada y meta <130 no aplica a prevención secundaria.

### enarm_voltres_c010_r3 (diagnostico · media)

**En un varón de 31 años que ingresa por infarto agudo de miocardio prematuro, LDL de 295 mg/dL, xantomas tendinosos en ambos tendones de Aquiles, arco corneal prematuro (<45 años) y padre fallecido por infarto a los 42 años, ¿cuál es el diagnóstico genético y su mecanismo molecular principal?**

- ✅ **A)** Hipercolesterolemia Familiar heterocigota (autosómica dominante) — mutación con pérdida de función en el RECEPTOR DE LDL (LDLR, >85 % de los casos; otras: ApoB o ganancia de función de PCSK9).
- **B)** Deficiencia de lipoproteína lipasa (hiperquilomicronemia tipo I) — triglicéridos >2,000 con LDL normal.
- **C)** Abetalipoproteinemia — deficiencia de proteína de transferencia microsomal con acantocitos y LDL indetectable.
- **D)** Enfermedad de Tangier — ausencia de HDL con amígdalas anaranjadas.

**Explicación:** LDL >190-250 mg/dL + enfermedad coronaria prematura personal/familiar + xantomas tendinosos (Aquiles/extensores de manos) + arco corneal <45 años (criterios Dutch Lipid Clinic Network) diagnostican Hipercolesterolemia Familiar autosómica dominante (mutación LDLR #1). Requiere estatina de alta intensidad + ezetimiba + inhibidor de PCSK9 y tamizaje en cascada familiar.

**Descarte de distractores:**
- **B):** La deficiencia de LPL (autosómica recesiva) causa hipertrigliceridemia masiva y pancreatitis infantil sin xantomas tendinosos ni LDL de 295.
- **C):** La abetalipoproteinemia cursa con hipolipidemia extrema, malabsorción de vitaminas liposolubles, ataxia y acantocitosis.
- **D):** La enfermedad de Tangier (mutación ABCA1) produce HDL casi en 0 y amígdalas hipertróficas amarillas/naranjas.

### enarm_voltres_c010_r4 (fisiopatologia · facil)

**¿Por qué la fórmula de Friedewald (LDL = Colesterol Total - HDL - TG/5) NO puede utilizarse para calcular el LDL en el paciente inicial de esta viñeta (triglicéridos de 1,180 mg/dL)?**

- ✅ **A)** Porque la fórmula de Friedewald pierde validez y subestima gravemente el LDL cuando los triglicéridos superan los 400 mg/dL (debiendo utilizarse LDL directo o colesterol No-HDL = CT - HDL).
- **B)** Porque solo aplica a niños menores de 10 años.
- **C)** Porque requiere que el paciente no esté en ayuno.
- **D)** Porque solo es válida cuando el HDL es mayor a 100 mg/dL.

**Explicación:** La ecuación de Friedewald asume una proporción fija TG/5 para estimar el colesterol VLDL, lo cual falla cuando los triglicéridos son >=400 mg/dL (por acumulación de quilomicrones y remanentes ricos en TG). En esos casos se evalúa LDL medido directamente, ApoB o colesterol No-HDL (CT - HDL).

**Descarte de distractores:**
- **B):** Friedewald se usa habitualmente en adultos siempre que TG <400 mg/dL.
- **C):** Originalmente requiere ayuno precisamente para evitar elevación postprandial de triglicéridos.
- **D):** No requiere HDL >100 mg/dL.

## 11. enarm_voltres_c011 — Nefrología · Nefropatía por IgA (Enfermedad de Berger) vs Glomerulonefritis Postestreptocócica

**Troncal:** mi · **Idioma:** es · **GPC:** Guías KDIGO Enfermedades Glomerulares / GPC Nefrología · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Masculino de 23 años previamente sano acude a urgencias alarmado por emitir orina de color rojo oscuro ('agua de lavado de carne') desde esta mañana, coincidiendo con el SEGUNDO DÍA de una faringitis viral febril actual. Niega fiebre hace 3 semanas ni lesiones cutáneas. TA 136/86 mmHg, sin edemas. EGO: eritrocitos incontables (>70 % dismórficos/acantocitos), cilindros hemáticos y proteinuria de 0.9 g/día. Laboratorios: creatinina 1.0 mg/dL, complemento sérico C3 y C4 COMPLETAMENTE NORMALES, ASLO negativos.

### enarm_voltres_c011_r1 (diagnostico · facil)

**Considerando la hematuria macroscópica SINCRÓNICA (1 a 3 días tras inicio de infección respiratoria superior) y niveles de complemento C3/C4 NORMALES, ¿cuál es el diagnóstico más probable (glomerulonefritis primaria más frecuente a nivel mundial)?**

- **A)** Glomerulonefritis aguda postestreptocócica.
- **B)** Nefritis lúpica proliferativa difusa Clase IV.
- **C)** Glomerulonefritis membranoproliferativa asociada a Hepatitis C.
- ✅ **D)** Nefropatía por IgA (Enfermedad de Berger — depósito mesangial predominante de IgA con complemento sérico C3/C4 NORMAL; la hematuria aparece SINCRÓNICA en 1-5 días con la infección respiratoria o GI).

**Explicación:** Contraste dorado ENARM: Nefropatía por IgA (Berger, GN primaria #1 mundial) = hematuria macroscópica SINCRÓNICA (1-5 días de infección de mucosas) + complemento C3/C4 NORMAL. Glomerulonefritis Postestreptocócica = latencia TARDÍA de 1-3 semanas tras faringitis (o 3-6 semanas tras impétigo) + C3 BAJO (con C4 normal, activación vía alterna) + ASLO/anti-DNasa B positivos + 'jorobas' subepiteliales en microscopía electrónica.

**Descarte de distractores:**
- **A):** La GN postestreptocócica aparece 1-3 semanas DESPUÉS de la faringitis y cursa clásicamente con C3 CONSUMIDO (bajo) y ASLO positivos.
- **B):** La nefritis lúpica cursa con C3 y C4 intensamente disminuidos (vía clásica) y ANA/anti-dsDNA positivos.
- **C):** La GN membranoproliferativa consume C3/C4 y se asocia a VHC/crioglobulinemia.

### enarm_voltres_c011_r2 (tratamiento · media)

**En este paciente con Nefropatía por IgA, función renal normal y proteinuria moderada (0.9 g/día), ¿cuál es el tratamiento nefroprotector de PRIMERA LÍNEA según las guías KDIGO?**

- **A)** Amigdalectomía bilateral de urgencia + ciclofosfamida IV.
- **B)** Penicilina G benzatínica mensual durante 10 años.
- ✅ **C)** Bloqueo optimizado del sistema renina-angiotensina-aldosterona con IECA o ARA-II (meta TA <120-130/80 mmHg y reducir proteinuria <0.5 g/día) + iSGLT2 según riesgo de progresión; reservar corticosteroides sistémicos solo si persiste proteinuria >0.75-1 g/día pese a 3-6 meses de terapia de soporte optimizada.
- **D)** Plasmaféresis urgente en todos los casos con hematuria.

**Explicación:** La piedra angular de la nefropatía por IgA sin progresión rápida es el control estricto de la presión arterial y la proteinuria con IECA/ARA-II (y actualmente iSGLT2). Los esteroides/inmunosupresores se reservan para proteinuria persistente >1 g/día tras optimizar soporte o deterioro rápido/semilunas.

**Descarte de distractores:**
- **A):** Ciclofosfamida solo se reserva para formas rápidamente progresivas con semilunas (GNRP).
- **B):** La penicilina mensual previene fiebre reumática, no nefropatía por IgA.
- **D):** La plasmaféresis se indica en enfermedad anti-MBG (Goodpasture) o vasculitis ANCA grave con hemorragia alveolar.

### enarm_voltres_c011_r3 (diagnostico · media)

**Si en cambio se trata de un escolar de 8 años que desarrolla edema facial matutino, hipertensión (140/90 mmHg) y hematuria 'en Coca-Cola' 3 semanas después de un impétigo costroso en piernas, con C3 muy bajo, C4 normal y anti-DNasa B positiva, ¿qué hallazgo patognomónico se vería en la microscopía electrónica y cuál es su pronóstico habitual en niños?**

- **A)** Borramiento difuso de podocitos sin depósitos inmunes — recaídas frecuentes.
- **B)** Engrosamiento difuso de membrana basal con espigas ('spikes') — progresión a ERC en 50 %.
- ✅ **C)** Depósitos subepiteliales electrodensos en forma de JOROBAS ('humps') e inmunofluorescencia granular ('cielo estrellado') de IgG y C3 — pronóstico EXCELENTE en niños (>95 % recuperación completa solo con soporte: restricción hidrosalina, furosemida y antihipertensivos; el C3 se normaliza en 6-8 semanas).
- **D)** División de la membrana basal glomerular en 'cesta de mimbre' — sordera neurosensorial asociada.

**Explicación:** La GN postestreptocócica pediátrica (impétigo -> pedir anti-DNasa B porque ASLO suele salir normal tras infección cutánea) tiene excelente pronóstico con manejo conservador; si el C3 NO se normaliza a las 8 semanas obliga a biopsia renal para descartar glomerulonefritis C3 o membranoproliferativa.

**Descarte de distractores:**
- **A):** El borramiento de podocitos aislado sin depósitos corresponde a enfermedad de cambios mínimos (síndrome nefrótico infantil).
- **B):** Las espigas subepiteliales son características de nefropatía membranosa (anti-PLA2R).
- **D):** La membrana basal en 'cesta de mimbre' con hematuria, sordera neurosensorial y lenticono anterior define el Síndrome de Alport (mutación colágeno tipo IV).

## 12. enarm_voltres_c012 — Nefrología · Acidosis Tubular Renal (Tipos 1 Distal, 2 Proximal y 4 Hipoaldosteronismo)

**Troncal:** mi · **Idioma:** es · **GPC:** Manual de Nefrología Clínica / Abordaje de Acidosis Metabólica Hiperclorémica · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Femenina de 39 años con Síndrome de Sjögren primario (sequedad ocular/bucal intensa, anti-Ro/SSA positivo) acude por debilidad muscular progresiva y episodios repetidos de litiasis renal de fosfato de calcio (nefrocalcinosis bilateral en ultrasonido). Laboratorios: Na+ 139 mEq/L, K+ 2.7 mEq/L, Cl- 114 mEq/L, HCO3 14 mEq/L (Anion Gap sérico = 11 mEq/L, normal), pH arterial 7.26. Examen de orina: pH urinario de 6.8 (inapropiadamente alcalino pese a acidemia severa) y brecha aniónica urinaria POSITIVA (+22 mEq/L).

### enarm_voltres_c012_r1 (diagnostico · dificil)

**Con acidosis metabólica de brecha aniónica NORMAL (hiperclorémica), brecha aniónica urinaria POSITIVA (defecto de excreción renal de NH4+), hipokalemia, pH urinario persistentemente >5.5 y nefrolitiasis/nefrocalcinosis en una paciente con Sjögren, ¿qué tipo de Acidosis Tubular Renal presenta?**

- **A)** ATR Tipo 2 (Proximal) — asociada a síndrome de Fanconi y glucosuria normoglucémica.
- **B)** ATR Tipo 4 (Hipoaldosteronismo hiporreninémico) — caracterizada por HIPERKALEMIA en diabéticos.
- **C)** Diarrea secretora oculta — brecha aniónica urinaria negativa.
- ✅ **D)** ATR Tipo 1 (Distal — incapacidad de las células intercaladas alfa del túbulo colector para secretar H+, por lo que el pH urinario NUNCA baja de 5.5; cursa con hipokalemia, hipercalciuria, hipocitraturia y litiasis de fosfato cálcico/nefrocalcinosis; causas: Sjögren, LES, anfotericina B, litio).

**Explicación:** Las 3 ATR dan acidosis metabólica hiperclorémica (Anion Gap sérico normal) y brecha aniónica urinaria POSITIVA (a diferencia de la diarrea, que da brecha aniónica urinaria NEGATIVA porque el riñón sano excreta mucho NH4Cl). ATR Tipo 1 (Distal): pH urinario SIEMPRE >5.5, hipokalemia, nefrocalcinosis/litiasis (Sjögren/LES/anfotericina) -> tratar con CITRATO DE POTASIO oral.

**Descarte de distractores:**
- **A):** En ATR Tipo 2 (proximal, asociada a mieloma múltiple/tenofovir/Fanconi) el túbulo distal sí logra acidificar la orina a pH <5.5 cuando el bicarbonato sérico cae debajo del umbral, y cursa con osteomalacia/raquitismo más que nefrocalcinosis.
- **B):** La ATR Tipo 4 cursa SIEMPRE con HIPERKALEMIA (no hipokalemia de 2.7 mEq/L) y pH urinario <5.5.
- **C):** En diarrea el riñón funciona bien y aumenta excreción de NH4+, generando una brecha aniónica urinaria NEGATIVA (mnemotecnia neGUTive).

### enarm_voltres_c012_r2 (diagnostico · media)

**En contraste, un masculino de 64 años con diabetes mellitus tipo 2 de 18 años de evolución, nefropatía diabética leve (TFG 48 mL/min) y uso de losartán presenta HCO3 18 mEq/L, Cl- 112 mEq/L (Anion Gap normal), K+ sérico crónicamente elevado en 5.8 mEq/L y pH urinario de 5.1. ¿Cuál es el tipo de ATR más frecuente en la práctica clínica que explica este perfil?**

- **A)** ATR Tipo 1 distal clásica.
- **B)** ATR Tipo 2 proximal por mieloma.
- ✅ **C)** ATR Tipo 4 (por hipoaldosteronismo hiporreninémico típico de la nefropatía diabética o resistencia a aldosterona por fármacos como IECA/ARA-II/espironolactona/TMP-SMX/AINE) — ÚNICA ATR que cursa con HIPERKALEMIA.
- **D)** Síndrome de Bartter.

**Explicación:** La ATR Tipo 4 es la más frecuente en adultos (clásicamente diabéticos con daño del aparato yuxtaglomerular -> hipoaldosteronismo hiporreninémico) y es inconfundible por ser la ÚNICA que cursa con HIPERKALEMIA (la hiperkalemia suprime la amoniogénesis renal agravando la acidosis; manejo: dieta baja en K+, suspender fármacos causantes, furosemida o fludrocortisona si no hay HTA/edema).

**Descarte de distractores:**
- **A):** La ATR Tipo 1 cursa con hipokalemia y pH urinario >5.5.
- **B):** La ATR Tipo 2 cursa con hipokalemia y glucosuria/fosfaturia (Fanconi).
- **D):** Bartter y Gitelman causan ALCALOSIS metabólica hipokalémica (simulan diuréticos de asa y tiazidas respectivamente).

### enarm_voltres_c012_r3 (tratamiento · media)

**¿Cuál es el tratamiento oral de elección para la ATR Tipo 1 (distal) de nuestra paciente con Sjögren y litiasis cálcica recurrente?**

- **A)** Restricción total de potasio y bicarbonato.
- **B)** Fludrocortisona en dosis altas.
- ✅ **C)** Citrato de potasio (o bicarbonato de potasio, 1-2 mEq/kg/día) — corrige simultáneamente la acidosis metabólica, la hipokalemia y la hipocitraturia, previniendo nuevos cálculos renales y nefrocalcinosis.
- **D)** Acetazolamida oral diaria.

**Explicación:** En la ATR Tipo 1 distal basta una reposición alcalina modesta (1-2 mEq/kg/día) en forma de CITRATO DE POTASIO (preferido sobre bicarbonato de sodio porque el sodio aumenta la calciuria, mientras que el citrato de potasio repone K+ e inhibe la cristalización de calcio en orina).

**Descarte de distractores:**
- **A):** La paciente tiene hipokalemia severa de 2.7 mEq/L y acidosis; restringir K+ y álcali sería mortal.
- **B):** La fludrocortisona empeoraría gravemente la hipokalemia (se usa en ATR Tipo 4 sin HTA).
- **D):** La acetazolamida inhibe la anhidrasa carbónica provocando ATR Tipo 2 iatrogénica y empeora la acidosis y la litiasis.

## 13. enarm_voltres_c013 — Nefrología · Enfermedad Poliquística Renal Autosómica Dominante (PQRAD)

**Troncal:** mi · **Idioma:** es · **GPC:** Guías KDIGO Enfermedad Poliquística Renal Autosómica Dominante · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Masculino de 37 años cuyo padre inició hemodiálisis a los 55 años y falleció por hemorragia cerebral acude por hipertensión arterial de reciente diagnóstico (TA 156/98 mmHg), dolor sordo bilateral en flancos y un episodio de hematuria macroscópica tras ejercicio leve. A la exploración se palpan ambos riñones aumentados de tamaño y nodulares. El ultrasonido abdominal muestra riñones muy agrandados con múltiples quistes bilaterales (>=4 en cada riñón) y varios quistes simples en el hígado.

### enarm_voltres_c013_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico (enfermedad renal hereditaria más frecuente) y cuáles son las dos manifestaciones EXTRARRENALES clásicas más importantes a recordar?**

- **A)** Enfermedad Poliquística Renal Autosómica Recesiva — fibrosis pulmonar idiopática.
- **B)** Síndrome de Alport — cataratas congénitas.
- **C)** Esclerosis tuberosa — angiomiolipomas hepáticos exclusivamente.
- ✅ **D)** Enfermedad Poliquística Renal Autosómica Dominante (PQRAD, mutaciones PKD1 [~85 %, cromosoma 16, progresión más rápida] y PKD2 [~15 %, cromosoma 4]) — manifestaciones extrarrenales clave: 1) QUISTES HEPÁTICOS (#1 más frecuente) y 2) ANEURISMAS INTRACRANEALES SACULARES (en polígono de Willis -> riesgo de hemorragia subaracnoidea fatal; además prolapso de válvula mitral y diverticulosis colónica).

**Explicación:** La PQRAD es la nefropatía hereditaria más frecuente y representa ~5-10 % de los pacientes en diálisis. Sus manifestaciones extrarrenales más preguntadas en el ENARM son los quistes hepáticos (la más frecuente), los aneurismas cerebrales saculares (la más letal -> tamizar con Angio-RM cerebral si existe antecedente familiar de aneurisma/HSA o profesión de alto riesgo) y el prolapso de válvula mitral.

**Descarte de distractores:**
- **A):** La forma autosómica RECESIVA (PKHD1) debuta en periodo neonatal/infantil con riñones esponjosos grandes, secuencia de Potter (oligohidramnios/hipoplasia pulmonar) y fibrosis hepática congénita.
- **B):** Alport cursa con hematuria, sordera neurosensorial y alteraciones oculares sin riñones poliquísticos.
- **C):** La esclerosis tuberosa produce angiomiolipomas renales, rabdomiomas cardíacos y angiofibromas faciales.

### enarm_voltres_c013_r2 (tratamiento · media)

**Además del control estricto de la presión arterial con IECA o ARA-II (meta <110/75 mmHg en jóvenes con función renal conservada) y alta ingesta hídrica, ¿qué fármaco específico (antagonista del receptor V2 de vasopresina) ha demostrado enlentecer el crecimiento de los quistes y la caída de la TFG en PQRAD rápidamente progresiva?**

- **A)** Ciclofosfamida oral diaria.
- **B)** Drenaje quirúrgico abierto de todos los quistes renales.
- ✅ **C)** TOLVAPTÁN (antagonista selectivo V2 -> reduce AMPc intracelular frenando la proliferación epitelial y secreción de líquido en quistes; vigilar acuaresis/poliuria y hepatotoxicidad mediante pruebas hepáticas periódicas).
- **D)** Desmopresina intranasal diaria.

**Explicación:** La vasopresina eleva el AMPc en células tubulares estimulando el crecimiento quístico en PQRAD. El tolvaptán bloquea los receptores V2 frenando el crecimiento renal total y la progresión a diálisis (ensayos TEMPO 3:4 y REPRISE), requiriendo vigilancia de transaminasas.

**Descarte de distractores:**
- **A):** La PQRAD es genética/estructural, no inmunomediada; los inmunosupresores no tienen indicación.
- **B):** Los quistes son cientos y sustituyen el parénquima; la aspiración solo alivia dolor de un quiste gigante puntual o infectado.
- **D):** La desmopresina es un agonista V2 que estimularía aún más el crecimiento de los quistes.

### enarm_voltres_c013_r3 (estudio_inicial · media)

**Dado que el padre de este paciente falleció por hemorragia cerebral (probable ruptura de aneurisma intracraneal), ¿qué estudio de tamizaje está formalmente indicado realizar en este paciente?**

- **A)** Punción lumbar anual profiláctica.
- **B)** Electroencefalograma basal.
- **C)** Radiografía simple de cráneo en proyección de Towne.
- ✅ **D)** Angiorresonancia magnética (Angio-RM) cerebral sin contraste (el antecedente familiar de aneurisma o HSA en familiar de 1er grado con PQRAD es indicación formal de tamizaje de aneurismas intracraneales).

**Explicación:** El riesgo de aneurismas intracraneales en PQRAD es ~10 % (sube a >20 % cuando hay historia familiar positiva de HSA/aneurisma). La Angio-RM cerebral sin gadolinio (no nefrotóxica y sin radiación) es el estudio de tamizaje recomendado.

**Descarte de distractores:**
- **A):** La punción lumbar detecta sangrado ya ocurrido, no tamiza aneurismas no rotos.
- **B):** El EEG evalúa actividad epiléptica, no vasos cerebrales.
- **C):** La radiografía simple de cráneo no visualiza aneurismas arteriales del polígono de Willis.

## 14. enarm_voltres_c014 — Nefrología · Síndrome Nefrótico Complicado (Nefropatía Membranosa y Trombosis de Vena Renal)

**Troncal:** mi · **Idioma:** es · **GPC:** Guías KDIGO Enfermedades Glomerulares / Nefropatía Membranosa · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Masculino de 54 años con diagnóstico reciente de Nefropatía Membranosa primaria (autoanticuerpos séricos anti-receptor de fosfolipasa A2 [anti-PLA2R] positivos, proteinuria 8.4 g/24 h y albúmina sérica de 1.7 g/dL) acude a urgencias por aparición súbita de dolor intenso en el flanco izquierdo, hematuria macroscópica, deterioro agudo de creatinina (subió de 1.0 a 2.1 mg/dL), aparición de varicocele izquierdo agudo y disnea súbita con dolor pleurítico.

### enarm_voltres_c014_r1 (complicacion · media)

**¿Qué complicación vascular clásica del Síndrome Nefrótico (particularmente frecuente en Nefropatía Membranosa con albúmina <2.0-2.5 g/dL) explica este deterioro agudo y cuál es su mecanismo fisiopatológico?**

- **A)** Ruptura espontánea de aneurisma aórtico — déficit de vitamina K.
- **B)** Pielonefritis enfisematosa — infección por E. coli.
- ✅ **C)** TROMBOSIS AGUDA DE LA VENA RENAL IZQUIERDA complicada con TROMBOEMBOLIA PULMONAR — causada por estado de HIPERCOAGULABILIDAD severo secundario a la pérdida urinaria masiva de ANTITROMBINA III (y proteínas C/S) junto con aumento hepático compensatorio de fibrinógeno y factores V/VIII.
- **D)** Síndrome hemolítico urémico — toxina Shiga.

**Explicación:** La nefropatía membranosa con hipoalbuminemia severa (<2.0-2.5 g/dL) conlleva el riesgo tromboembólico más alto de todas las glomerulopatías (~25-35 %). La pérdida urinaria de Antitrombina III (junto con síntesis hepática elevada de procoagulantes) origina trombosis de la vena renal (dolor flanco + hematuria macroscópica + ascenso de Cr + varicocele izq agudo) y embolia pulmonar.

**Descarte de distractores:**
- **A):** El síndrome nefrótico produce hipercoagulabilidad trombótica, no deficiencia hemorrágica de vitamina K.
- **B):** No hay fiebre, piuria ni gas intrarrenal que sugieran pielonefritis enfisematosa.
- **D):** No hay diarrea sanguinolenta ni anemia hemolítica microangiopática.

### enarm_voltres_c014_r2 (diagnostico · media)

**Además de la forma primaria (anti-PLA2R+, ~70-80 %), ¿qué causas SECUNDARIAS importantes obligan a tamizaje dirigido en un adulto mayor con diagnóstico de Nefropatía Membranosa (especialmente si anti-PLA2R es negativo)?**

- ✅ **A)** Neoplasias sólidas ocultas (cáncer de pulmón, colon, próstata, mama — tamizaje oncológico por edad), infecciones virales (Hepatitis B y C, sífilis), enfermedades autoinmunes (LES clase V) y fármacos (AINE, sales de oro, penicilamina).
- **B)** Únicamente faringitis estreptocócica reciente.
- **C)** Exclusivamente deficiencia de vitamina B12.
- **D)** Solo uso de paracetamol.

**Explicación:** En adultos mayores con nefropatía membranosa (especialmente anti-PLA2R negativa), hasta 10-20 % es paraneoplásica (tumores sólidos), por lo que se realiza tamizaje de cáncer apropiado para la edad/sexo, serologías de VHB/VHC/sífilis y ANA (LES).

**Descarte de distractores:**
- **B):** La faringitis estreptocócica causa síndrome nefrítico postestreptocócico, no nefropatía membranosa.
- **C):** La deficiencia de B12 no causa nefropatía membranosa.
- **D):** El paracetamol no induce nefropatía membranosa.

### enarm_voltres_c014_r3 (complicacion · media)

**¿Por qué los pacientes con Síndrome Nefrótico (especialmente niños con enfermedad de cambios mínimos) tienen además riesgo aumentado de infecciones graves como Peritonitis Bacteriana Espontánea por Streptococcus pneumoniae?**

- ✅ **A)** Por pérdida urinaria de inmunoglobulinas (IgG) y factores del complemento (factor B/properdina de la vía alterna) necesarios para la opsonización de bacterias encapsuladas (requieren vacuna antineumocócica).
- **B)** Porque la hipercolesterolemia destruye directamente los neutrófilos.
- **C)** Porque los IECA causan agranulocitosis severa.
- **D)** Porque la albúmina sérica baja impide la absorción intestinal de antibióticos.

**Explicación:** En el síndrome nefrótico se pierden por orina proteínas de peso molecular intermedio: albúmina (edema), antitrombina III (trombosis), transferrina/proteína fijadora de vitamina D (anemia/hipocalcemia) e IgG/factor B del complemento (predisponiendo a peritonitis y sepsis por bacterias encapsuladas, sobre todo S. pneumoniae).

**Descarte de distractores:**
- **B):** La hiperlipidemia no destruye neutrófilos.
- **C):** Los IECA no causan agranulocitosis como mecanismo del síndrome nefrótico.
- **D):** La hipoalbuminemia afecta la unión proteica de fármacos, no es la causa de la vulnerabilidad al neumococo.

## 15. enarm_voltres_c015 — Nefrología / Urgencias · Rabdomiólisis y Lesión Renal Aguda por Mioglobinuria

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-436-11 Lesión Renal Aguda / Manejo de Rabdomiólisis en Urgencias y Trauma · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 30 años rescatado tras permanecer atrapado 8 horas debajo de una estructura colapsada en un sismo (síndrome de aplastamiento en ambos muslos) ingresa a urgencias con dolor muscular intenso, tumefacción tensa en muslos y emisión de orina escasa color café oscuro ('té cargado / refresco de cola'). Laboratorios: CPK sérica 42,000 U/L, K+ 6.1 mEq/L, fósforo 6.8 mg/dL, calcio 7.5 mg/dL, ácido úrico 10.4 mg/dL, creatinina 2.6 mg/dL. Examen general de orina: tira reactiva intensamente POSITIVA (3+) para sangre/hemoglobina, pero el sedimento microscópico muestra AUSENCIA DE ERITROCITOS (0-1 por campo).

### enarm_voltres_c015_r1 (diagnostico · facil)

**¿Qué explica la disociación clásica en el EGO de tira reactiva fuertemente positiva para sangre (3+) CON ausencia de eritrocitos en el microscopio (junto con CPK >5 veces el LSN)?**

- **A)** Hematuria glomerular por nefropatía por IgA.
- **B)** Contaminación menstrual de la muestra.
- **C)** Infección urinaria por Pseudomonas.
- ✅ **D)** MIOGLOBINURIA por RABDOMIÓLISIS (la tira reactiva detecta la actividad pseudoperoxidasa del grupo HEMO presente tanto en la hemoglobina como en la mioglobina; al no haber eritrocitos intactos en el sedimento se confirma pigmenturia [mioglobinuria o hemólisis intravascular]).

**Explicación:** La disociación 'tira reactiva sangre +++ / sedimento sin eritrocitos' es el sello urinario de la rabdomiólisis (con suero claro, a diferencia de la hemólisis intravascular donde el suero es rosado y la CPK normal). Al igual que la lisis tumoral, la lisis muscular libera K+, fósforo, ácido úrico y mioglobina, causando HIPERKALEMIA, HIPERFOSFATEMIA, HIPERURICEMIA e HIPOCALCEMIA temprana (por depósito de calcio en músculo necrótico).

**Descarte de distractores:**
- **A):** En nefropatía por IgA el microscopio está lleno de eritrocitos dismórficos y cilindros hemáticos.
- **B):** Se trata de un varón tras trauma por aplastamiento con CPK de 42,000 U/L.
- **C):** La IVU no produce CPK de 42,000 U/L ni mioglobinuria.

### enarm_voltres_c015_r2 (tratamiento · media)

**¿Cuál es la intervención terapéutica MÁS IMPORTANTE y demostrada para prevenir o limitar la necrosis tubular aguda por mioglobinuria en rabdomiólisis?**

- **A)** Restricción estricta de líquidos y furosemida en bolo sin hidratación.
- **B)** Administrar calcio IV de inmediato aunque la hipocalcemia (7.5 mg/dL) sea asintomática.
- ✅ **C)** Reanimación hídrica TEMPRANA y VIGOROSA con cristaloides isotónicos IV (solución salina 0.9 % o balanceada SIN potasio si hay hiperkalemia, iniciando ~10-15 mL/kg/h y ajustando para lograr gasto urinario objetivo de 200 a 300 mL/hora [~3 mL/kg/h]) + manejo urgente de la hiperkalemia (6.1 mEq/L) y vigilancia de síndrome compartimental en muslos.
- **D)** Administrar únicamente bicarbonato de sodio oral y egresar.

**Explicación:** La hidratación IV agresiva temprana (meta diuresis 200-300 mL/h) diluye la mioglobina, lava los cilindros pigmentados intratubulares y restaura el flujo renal —es la única medida con eficacia universal demostrada. El bicarbonato IV (para alcalinizar orina >6.5) y manitol son opcionales/controvertidos y NUNCA sustituyen el volumen. No se corrige la hipocalcemia asintomática porque el calcio precipita en el músculo dañado y luego produce hipercalcemia de rebote al recuperarse.

**Descarte de distractores:**
- **A):** La restricción hídrica y diuréticos sin volumen concentran la mioglobina y garantizan necrosis tubular aguda severa.
- **B):** El calcio IV solo se administra en rabdomiólisis si hay hiperkalemia con toxicidad ECG (protección de membrana) o hipocalcemia sintomática grave (tetania/convulsiones).
- **D):** Con CPK 42,000, K+ 6.1 y Cr 2.6 el paciente tiene alto riesgo de paro cardíaco y requiere hospitalización inmediata.

### enarm_voltres_c015_r3 (complicacion · media)

**¿Cuál es la amenaza vital INMEDIATA en las primeras horas tras liberar una extremidad atrapada (síndrome de aplastamiento / reperfusión) que debe monitorearse con ECG continuo desde el rescate?**

- ✅ **A)** Paro cardíaco por HIPERKALEMIA aguda masiva liberada súbitamente al torrente sanguíneo tras la reperfusión muscular (junto con hipovolemia por tercer espacio masivo y acidosis metabólica).
- **B)** Alcalosis respiratoria crónica.
- **C)** Hipokalemia severa aislada.
- **D)** Hipercalcemia aguda en la primera hora.

**Explicación:** Al liberar la compresión de grandes masas musculares ('smiling death' / síndrome de aplastamiento), el potasio intracelular y el ácido láctico ingresan masivamente a la circulación mientras el plasma se secuestra en los muslos lesionados, causando choque hipovolémico y paro cardíaco hiperkalémico en minutos si no se inicia NaCl 0.9 % IV antes o durante la extracción.

**Descarte de distractores:**
- **B):** Produce acidosis metabólica láctica severa, no alcalosis respiratoria.
- **C):** La rabdomiólisis provoca HIPERkalemia masiva, nunca hipokalemia.
- **D):** En la fase inicial ocurre HIPOCALCEMIA (la hipercalcemia de rebote aparece semanas después durante la fase poliúrica de recuperación).

## 16. enarm_voltres_c016 — Gastroenterología · Enfermedad Celíaca (Sprue Celíaco)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS / Guía ACG Diagnóstico y Manejo de la Enfermedad Celíaca · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Femenina de 29 años con antecedente de diabetes mellitus tipo 1 acude por 1 año de diarrea crónica esteatorreica (evacuaciones pálidas, voluminosas y flotantes), distensión abdominal postprandial, pérdida de 6 kg y anemia ferropénica refractaria a sulfato ferroso oral (Hb 9.6 g/dL, VCM 70 fL, ferritina 7 ng/mL), además de osteopenia temprana en densitometría. En codos y rodillas refiere brotes intermitentes de vesículas muy pruriginosas agrupadas. Sus niveles séricos de IgA total son normales.

### enarm_voltres_c016_r1 (estandar_oro · facil)

**Con alta sospecha de Enfermedad Celíaca (asociada a HLA-DQ2/DQ8 y otras autoinmunes como DM1 y tiroiditis), ¿cuál es la prueba serológica inicial de elección (mientras el paciente SIGUE consumiendo gluten) y cuál es el estándar de oro confirmatorio?**

- **A)** Prueba de hidrógeno espirado con lactosa — colonoscopía con biopsia de recto.
- **B)** Coprocultivo seriado — prueba de sangre oculta en heces.
- **C)** Anticuerpos anti-Saccharomyces cerevisiae (ASCA) — tomografía abdominal.
- ✅ **D)** Anticuerpos IgA anti-transglutaminasa tisular (anti-tTG IgA) junto con medición de IgA sérica total (para descartar deficiencia selectiva de IgA, donde se solicitarían anti-péptido deamidado de gliadina IgG); estándar de oro confirmatorio: ENDOSCOPÍA ALTA CON BIOPSIAS DE DUODENO (atrofia vellositaria, hiperplasia de criptas y linfocitosis intraepitelial — clasificación de Marsh).

**Explicación:** Los anticuerpos anti-tTG IgA tienen sensibilidad y especificidad >95 % mientras el paciente mantiene dieta CON gluten (retirar el gluten antes de las pruebas produce falsos negativos). Siempre se mide IgA total porque hasta 2-3 % de los celíacos presentan déficit selectivo de IgA. La biopsia duodenal (2a porción y bulbo) es el estándar de oro confirmatorio en adultos.

**Descarte de distractores:**
- **A):** El hidrógeno espirado diagnostica intolerancia a la lactosa o sobrecrecimiento bacteriano (SIBO), sin explicar ferropenia severa ni dermatitis herpetiforme.
- **B):** La enfermedad celíaca es autoinmune, no infecciosa.
- **C):** Los anticuerpos ASCA se asocian a Enfermedad de Crohn.

### enarm_voltres_c016_r2 (tratamiento · facil)

**¿Cuál es el único tratamiento curativo definitivo de la Enfermedad Celíaca y qué cereales están estrictamente prohibidos de por vida?**

- **A)** Dieta libre de lácteos durante 6 meses únicamente.
- **B)** Corticosteroides orales diarios por tiempo indefinido sin cambios en la dieta.
- ✅ **C)** Dieta ESTRICTA LIBRE DE GLUTEN DE POR VIDA (eliminando trigo, cebada y centeno — y avena contaminada; permitiendo maíz, arroz, papa y quinoa) + reposición de micronutrientes deficientes (hierro, folato, calcio, vitamina D).
- **D)** Erradicación empírica con rifaximina cada 3 meses.

**Explicación:** La exclusión absoluta y permanente del gluten (trigo, cebada y centeno) logra normalización histológica, resolución de síntomas, corrección de la anemia/osteopenia y reducción del riesgo neoplásico.

**Descarte de distractores:**
- **A):** Aunque puede existir intolerancia secundaria transitoria a la lactosa por atrofia vellositaria, el disparador causal es el gluten, no los lácteos.
- **B):** Los esteroides solo se emplean en enfermedad celíaca refractaria grave documentada pese a dieta estricta.
- **D):** Rifaximina trata SIBO o encefalopatía hepática, no enfermedad celíaca.

### enarm_voltres_c016_r3 (complicacion · media)

**Si un paciente adulto con enfermedad celíaca no mantiene el apego estricto a la dieta libre de gluten y después de años presenta recaída severa con pérdida de peso, fiebre, dolor abdominal y obstrucción intestinal, ¿hacia qué neoplasia maligna específica predispone la enfermedad celíaca no controlada?**

- **A)** Carcinoma hepatocelular.
- **B)** Tumor neuroendocrino apendicular.
- ✅ **C)** Linfoma de células T asociado a enteropatía (EATL) en intestino delgado (así como adenocarcinoma de intestino delgado).
- **D)** Linfoma MALT gástrico asociado a H. pylori.

**Explicación:** La estimulación antigénica crónica de linfocitos intraepiteliales por gluten en la enfermedad celíaca no tratada o refractaria tipo II predispone característicamente al Linfoma de Células T Asociado a Enteropatía (EATL), de mal pronóstico.

**Descarte de distractores:**
- **A):** El hepatocarcinoma complica la cirrosis hepática crónica.
- **B):** El tumor carcinoide apendicular no se asocia a enfermedad celíaca.
- **D):** El linfoma MALT gástrico es un linfoma de células B asociado a H. pylori.

## 17. enarm_voltres_c017 — Gastroenterología · Hemorragia de Tubo Digestivo Bajo (STDB: Diverticular vs Angiodisplasia vs Isquemia)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-634-13 Diagnóstico y Tratamiento de la Hemorragia de Tubo Digestivo Bajo / Guías ACG · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

> Masculino de 73 años con antecedente de estreñimiento crónico y uso diario de ácido acetilsalicílico acude a urgencias por evacuaciones abundantes de sangre rojo brillante con coágulos (hematoquecia) de inicio súbito, completamente INDOLORAS, en las últimas 6 horas. Signos vitales al ingreso: TA 92/58 mmHg, FC 116 lpm, afebril, abdomen blando e indoloro. Laboratorios: Hb 8.9 g/dL, BUN 16 mg/dL, creatinina 1.0 mg/dL.

### enarm_voltres_c017_r1 (diagnostico · facil)

**¿Cuál es la causa MÁS FRECUENTE de hemorragia de tubo digestivo bajo (distal al ángulo de Treitz) aguda y abundante en adultos mayores (frente a la segunda causa vascular ligada a estenosis aórtica en el síndrome de Heyde)?**

- ✅ **A)** Hemorragia DIVERTICULAR (causa #1 de STDB aguda severa indolora, ~30-50 %, de origen ARTERIAL por erosión de los vasa recta en el cuello diverticular — frecuentemente en colon DERECHO aunque los divertículos sean más comunes en sigmoides; cede espontáneamente en ~75-80 %); segunda causa vascular en ancianos: ANGIODISPLASIAS colónicas (ectasias venosas en ciego/colon derecho, asociadas a estenosis aórtica = Síndrome de Heyde).
- **B)** Fisura anal aguda — causa principal de choque hipovolémico en ancianos.
- **C)** Divertículo de Meckel — causa #1 en mayores de 70 años.
- **D)** Colitis ulcerosa idiopática — primera causa en mayores de 70 años.

**Explicación:** La hemorragia diverticular es la primera causa de STDB masiva indolora en adultos mayores (nótese que la hemorragia diverticular y la diverticulitis rara vez coexisten). Las angiodisplasias son malformaciones arteriovenosas en colon derecho que producen sangrado recurrente indoloro (en Síndrome de Heyde la estenosis aórtica severa degrada multímeros grandes de von Willebrand por estrés de cizallamiento causando sangrado por angiodisplasias).

**Descarte de distractores:**
- **B):** La fisura anal causa dolor lacerante intenso al evacuar con escaso manchado rojo brillante en el papel, nunca choque hipovolémico.
- **C):** El divertículo de Meckel es la causa clásica de STDB indolora en NIÑOS/LACTANTES ('regla de los 2s'), no en ancianos.
- **D):** La CUCI debuta principalmente en adultos jóvenes con diarrea crónica mucosanguinolenta y dolor.

### enarm_voltres_c017_r2 (estudio_inicial · media)

**Tras iniciar reanimación hemodinámica, considerando que hasta un 10-15 % de las hematoquecias con inestabilidad hemodinámica provienen en realidad de un sangrado DIGESTIVO ALTO masivo, ¿cuál es la secuencia diagnóstica correcta si el paciente permanece inestable con sangrado activo vs si se estabiliza?**

- **A)** Realizar colon por enema con bario de urgencia en todos los casos.
- ✅ **B)** Si el paciente logra estabilizarse: realizar COLONOSCOPÍA con preparación intestinal adecuada (estándar diagnóstico-terapéutico que permite colocar clips/hemostasia); si persiste HEMODINÁMICAMENTE INESTABLE con sangrado activo masivo: descartar origen alto (endoscopía alta) y realizar ANGIOTOMOGRAFÍA (Angio-TC abdominal, detecta sangrados >=0.3-0.5 mL/min) para localizar rápidamente el vaso y pasar a ANGIOGRAFÍA CON EMBOLIZACIÓN TRANSCATÉTER.
- **C)** Realizar laparotomía exploradora ciega con colectomía total inmediata sin localizar el sitio de sangrado.
- **D)** Solicitar únicamente cápsula endoscópica en sala de choque.

**Explicación:** En STDB estabilizada la colonoscopía con preparación permite identificar el origen y aplicar terapia hemostática (clips, adrenalina, bandas). En hemorragia masiva persistente con inestabilidad hemodinámica, la Angio-TC localiza en minutos el sitio exacto y guía la embolización arterial selectiva por radiología intervencionista (evitando colectomías ciegas de altísima mortalidad).

**Descarte de distractores:**
- **A):** El bario está absolutamente contraindicado porque impide realizar colonoscopía o angiografía posteriores.
- **C):** La cirugía de urgencia se reserva para sangrado refractario tras falla endoscópica y angiográfica, intentando siempre localizar el segmento culpable.
- **D):** La cápsula endoscópica evalúa hemorragia oculta de intestino delgado en pacientes estables con endoscopía alta y colonoscopía previas negativas.

### enarm_voltres_c017_r3 (diagnostico · media)

**En un paciente de 71 años con insuficiencia cardíaca y episodios de hipotensión que acude por dolor cólico súbito en cuadrante inferior izquierdo seguido de diarrea sanguinolenta leve, y la TC muestra engrosamiento de la pared en el ángulo esplénico del colon ('impresiones digitales / thumbprinting') respetando el recto, ¿cuál es el diagnóstico?**

- ✅ **A)** Colitis isquémica (la zona de mayor vulnerabilidad hipoperfusiva es el ÁNGULO ESPLÉNICO — punto de Griffith — y la unión rectosigmoidea — punto de Sudeck; en >80 % es no gangrenosa y resuelve con manejo conservador: reposo intestinal, líquidos IV y antibióticos).
- **B)** Hemorragia diverticular indolora.
- **C)** Enfermedad hemorroidal interna grado I.
- **D)** Poliposis adenomatosa familiar.

**Explicación:** La colitis isquémica afecta clásicamente las zonas limítrofes ('watershed areas': ángulo esplénico de Griffith y unión rectosigmoidea de Sudeck), respetando el recto (que tiene doble irrigación). A diferencia de la isquemia mesentérica aguda de intestino delgado, suele deberse a bajo flujo no oclusivo y mejora con manejo conservador en la mayoría de los casos (cirugía solo si gangrena/peritonitis).

**Descarte de distractores:**
- **B):** El sangrado diverticular es indoloro y no produce engrosamiento isquémico segmentario en el ángulo esplénico.
- **C):** Las hemorroides internas producen sangrado rojo rutilante al final de la defecación sin dolor abdominal ni edema parietal colónico.
- **D):** La PAF se presenta en jóvenes con cientos de pólipos.

## 18. enarm_voltres_c018 — Gastroenterología / Infectología MX · Absceso Hepático Amebiano vs Absceso Hepático Piógeno

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-432-10 Diagnóstico y Tratamiento del Absceso Hepático Amebiano No Complicado · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 34 años sin comorbilidades, residente de zona rural con consumo de agua no potable y antecedente de episodio diarreico leve hace 3 semanas, acude por 7 días de fiebre diaria de 39.1 °C, escalofríos, diaforesis y dolor continuo en hipocondrio derecho irradiado al hombro derecho con tos seca. Exploración: hepatomegalia dolorosa con puñopercusión hepática positiva, sin ictericia. Laboratorios: leucocitos 16,800/mm3, fosfatasa alcalina 240 U/L, bilirrubina total 1.1 mg/dL. Ultrasonido hepático: lesión única, redondeada, bien delimitada, hipoecoica de 6.5 cm en el lóbulo hepático DERECHO (segmento VII), sin dilatación de vía biliar.

### enarm_voltres_c018_r1 (diagnostico · facil)

**Por tratarse de un varón adulto joven en México con lesión hepática ÚNICA en el lóbulo derecho, fiebre y dolor en hipocondrio derecho sin ictericia ni patología biliar, ¿cuál es el diagnóstico más probable y su confirmación serológica (frente al absceso piógeno)?**

- **A)** Quiste hidatídico por Echinococcus granulosus — punción diagnóstica inmediata obligatoria.
- **B)** Absceso hepático piógeno por colangitis — siempre lesión única en varón sano de 34 años.
- **C)** Hepatocarcinoma fibrolamelar — alfa-fetoproteína >10,000 ng/mL.
- ✅ **D)** Absceso Hepático AMEBIANO (Entamoeba histolytica — afecta varones jóvenes 10:1, lesión única en lóbulo DERECHO en ~80 %, rara vez ictericia; confirmar con serología IgG anti-E. histolytica por ELISA [sensibilidad >95 %], pues el coproparasitoscópico suele ser negativo).

**Explicación:** En México el Absceso Hepático Amebiano predomina en hombres de 20-45 años como una lesión ÚNICA en el lóbulo derecho (drenaje preferencial de la vena mesentérica superior). En contraste, el Absceso Hepático PIÓGENO afecta a mayores de 50-60 años con patología biliar/DM2/diverticulitis, suele producir lesiones MÚLTIPLES, ictericia y hemocultivos positivos (E. coli, Klebsiella pneumoniae, anaerobios).

**Descarte de distractores:**
- **A):** El quiste hidatídico tiene vesículas hijas y pared calcificada, y su punción no controlada puede provocar choque anafiláctico letal.
- **B):** El absceso piógeno predomina en mayores con enfermedad biliar/diabetes y frecuentemente tiene lesiones múltiples y requiere drenaje + antibióticos IV.
- **C):** El cuadro febril agudo de 7 días con leucocitosis y lesión líquida hipoecoica corresponde a absceso, no a carcinoma.

### enarm_voltres_c018_r2 (tratamiento · media)

**¿Cuál es el tratamiento farmacológico de PRIMERA ELECCIÓN para este Absceso Hepático Amebiano no complicado (incluyendo el agente luminal obligatorio para erradicar quistes intestinales)?**

- **A)** Drenaje quirúrgico abierto de urgencia en el 100 % de los abscesos amebianos.
- ✅ **B)** METRONIDAZOL (500-750 mg VO o IV cada 8 horas por 10 días; alternativa tinidazol) para erradicar trofozoítos tisulares SEGUIDO de un AMEBICIDA LUMINAL (paromomicina o diyodohidroxiquinoleína/yodoquinol) para eliminar quistes intraluminales y evitar recaídas — el drenaje percutáneo NO es rutinario salvo indicaciones específicas.
- **C)** Ceftriaxona + vancomicina IV durante 6 semanas sin metronidazol.
- **D)** Albendazol 400 mg dosis única.

**Explicación:** A diferencia del absceso piógeno (donde el drenaje percutáneo + antibióticos IV es regla), >90 % de los abscesos amebianos curan ÚNICAMENTE con tratamiento médico (metronidazol 10 días + agente luminal como paromomicina o yodoquinol). Si se punciona por indicación especial, el aspirado típico es estéril de color 'pasta de anchoas' o chocolate sin olor fétido.

**Descarte de distractores:**
- **A):** La cirugía abierta está obsoleta en absceso amebiano no complicado.
- **C):** Ceftriaxona y vancomicina no tienen actividad amebicida contra Entamoeba histolytica.
- **D):** Albendazol es antihelmíntico, inactivo frente a E. histolytica.

### enarm_voltres_c018_r3 (tratamiento · media)

**¿En cuál de las siguientes situaciones SÍ está indicado realizar punción-drenaje percutáneo guiado por ultrasonido en un Absceso Hepático Amebiano?**

- **A)** En todo absceso del lóbulo derecho de 4 cm que ya está afebril a las 48 horas de metronidazol.
- ✅ **B)** Falta de respuesta clínica tras 72 horas de metronidazol, absceso en el LÓBULO IZQUIERDO (alto riesgo de ruptura al PERICARDIO con taponamiento fatal), absceso gigante con riesgo inminente de ruptura (>5-10 cm con borde hepático delgado <1 cm), o duda diagnóstica con absceso piógeno.
- **C)** Únicamente cuando el paciente presenta tos seca leve sin derrame.
- **D)** Nunca debe drenarse bajo ninguna circunstancia.

**Explicación:** Indicaciones claras de drenaje percutáneo en absceso amebiano (GPC IMSS-432-10): 1) Persistencia de fiebre/dolor >72 h de metronidazol, 2) Localización en LÓBULO IZQUIERDO (riesgo de ruptura pericárdica mortal), 3) Alto riesgo de ruptura (tamaño >5-10 cm con escaso parénquima residual <1 cm) y 4) Sospecha de sobreinfección bacteriana/absceso piógeno.

**Descarte de distractores:**
- **A):** Un absceso derecho de 4 cm que responde a metronidazol se maneja 100 % médicamente sin puncionar.
- **C):** La irritación diafragmática leve con tos seca no es indicación aislada de drenaje.
- **D):** No drenar un absceso izquierdo inminente de ruptura o refractario expone a taponamiento cardíaco o peritonitis.

## 19. enarm_voltres_c019 — Hepatología · Hepatopatías Metabólicas Hereditarias: Enfermedad de Wilson vs Hemocromatosis Hereditaria

**Troncal:** mi · **Idioma:** es · **GPC:** Guías AASLD-EASL Enfermedad de Wilson y Hemocromatosis Hereditaria · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias

> Masculino de 21 años sin consumo de alcohol ni fármacos hepatotóxicos acude por ictericia progresiva, temblor postural asimétrico en 'aleteo de alas' (wing-beating tremor), disartria y cambios conductuales irritables de 6 meses. Laboratorios: AST 185 U/L, ALT 130 U/L, fosfatasa alcalina marcadamente BAJA (32 U/L), Hb 9.5 g/dL con anemia hemolítica Coombs negativa y ceruloplasmina sérica baja (<10 mg/dL) con cobre urinario de 24 horas elevado (>100 mcg/día). Al examen con lámpara de hendidura se observan anillos pigmentados café-dorados en la periferia corneal.

### enarm_voltres_c019_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico, el defecto genético y el epónimo del hallazgo corneal patognomónico descrito?**

- **A)** Hemocromatosis hereditaria — mutación HFE C282Y — arco senil.
- **B)** Deficiencia de alfa-1-antitripsina — mutación SERPINA1 — manchas de Brushfield.
- ✅ **C)** Enfermedad de Wilson (degeneración hepatolenticular autosómica recesiva por mutación del transportador de cobre ATP7B en cromosoma 13 -> acumulación tóxica de cobre en hígado, ganglios basales y córnea) — ANILLOS DE KAYSER-FLEISCHER en la membrana de Descemet.
- **D)** Colangitis biliar primaria — anticuerpos antimitocondriales — xantelasma palpebral.

**Explicación:** Joven (<40 años) con hepatopatía inexplicada (o falla hepática fulminante con hemólisis Coombs negativa y relación FA/bilirrubina <4) + síntomas extrapiramidales/psiquiátricos + ceruloplasmina baja + cobre urinario alto + anillos de Kayser-Fleischer (presentes en >95 % con clínica neurológica) confirma Enfermedad de Wilson (mutación ATP7B).

**Descarte de distractores:**
- **A):** La hemocromatosis afecta adultos mayores de 40-50 años por sobrecarga de HIERRO (mutación HFE C282Y), sin anillos de Kayser-Fleischer ni clínica extrapiramidal.
- **B):** El déficit de alfa-1-antitripsina causa enfisema panacinar basal precoz y cirrosis con glóbulos PAS+ en hígado.
- **D):** La colangitis biliar primaria afecta mujeres de mediana edad con prurito, FA muy alta y AMA+.

### enarm_voltres_c019_r2 (tratamiento · media)

**¿Cuál es el tratamiento farmacológico quelante de primera línea en Enfermedad de Wilson (frente al tratamiento estándar de la Hemocromatosis Hereditaria)?**

- ✅ **A)** Wilson: quelantes de cobre de por vida (D-PENICILAMINA + piridoxina o TRIENTINA [preferida por menor empeoramiento neurológico inicial]) y sales de ZINC (bloquean absorción intestinal de cobre mediante metalotioneína; trasplante hepático si falla fulminante); Hemocromatosis Hereditaria: FLEBOTOMÍAS TERAPÉUTICAS periódicas (meta ferritina 50-100 ng/mL).
- **B)** Wilson: flebotomías semanales; Hemocromatosis: trientina oral.
- **C)** Ambos se curan con ácido ursodesoxicólico por 6 meses.
- **D)** Wilson: suplementos de hierro IV; Hemocromatosis: suplementos de cobre.

**Explicación:** En Wilson se elimina el cobre con quelantes (trientina o D-penicilamina) y se frena absorción intestinal con zinc. En la Hemocromatosis Hereditaria (mutación HFE C282Y -> tríada clásica de 'diabetes bronceada': cirrosis + hiperpigmentación cutánea + diabetes mellitus, más artropatía de 2a-3a MCF y miocardiopatía; tamizaje con SATURACIÓN DE TRANSFERRINA >45 % y ferritina elevada), el tratamiento de elección son las flebotomías periódicas.

**Descarte de distractores:**
- **B):** Invierte los tratamientos específicos de Wilson (quelantes/zinc) y Hemocromatosis (flebotomías).
- **C):** El ácido ursodesoxicólico es primera línea para Colangitis Biliar Primaria (AMA+), no para Wilson ni hemocromatosis.
- **D):** Administrar hierro en hemocromatosis o cobre en Wilson sería catastróficamente tóxico.

### enarm_voltres_c019_r3 (diagnostico · media)

**En un varón de 53 años con cirrosis, hiperpigmentación cutánea grisáceo-bronceada, diabetes mellitus de reciente inicio y artritis de la 2a y 3a metacarpofalángicas ('diabetes bronceada' por Hemocromatosis Hereditaria), ¿cuál es la prueba bioquímica de TAMIZAJE MÁS SENSIBLE y qué bacteria oportunista letal se asocia clásicamente a la sobrecarga de hierro?**

- **A)** Tamizaje: ceruloplasmina baja — bacteria: Streptococcus pyogenes.
- ✅ **B)** Tamizaje: SATURACIÓN DE TRANSFERRINA >45 % (y ferritina sérica elevada, confirmando con prueba genética HFE C282Y/H63D) — bacterias siderófilas graves: VIBRIO VULNIFICUS (mariscos/ostiones crudos), Yersinia enterocolitica y Listeria monocytogenes.
- **C)** Tamizaje: anticuerpos antimitocondriales — bacteria: Helicobacter pylori.
- **D)** Tamizaje: alfa-fetoproteína aislada — bacteria: Mycoplasma pneumoniae.

**Explicación:** La saturación de transferrina (>45 %) es el marcador más sensible y temprano de hemocromatosis hereditaria (antes incluso de que la ferritina supere 1,000 ng/mL). Los pacientes con sobrecarga de hierro deben evitar estrictamente mariscos crudos y agua de mar por altísimo riesgo de sepsis fulminante por Vibrio vulnificus.

**Descarte de distractores:**
- **A):** La ceruloplasmina evalúa metabolismo del cobre (Wilson), no del hierro.
- **C):** Los AMA diagnostican colangitis biliar primaria.
- **D):** La AFP vigila hepatocarcinoma (riesgo muy aumentado en cirrosis por hemocromatosis), pero no es la prueba de tamizaje de sobrecarga de hierro.

## 20. enarm_voltres_c020 — Gastroenterología · Acalasia Esofágica (Manometría de Alta Resolución y Pseudoacalasia)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-782-15 Diagnóstico y Tratamiento de la Acalasia en Adultos / Clasificación de Chicago · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** urgencias

> Femenina de 38 años acude por 2 años de evolución de disfagia progresiva simultánea tanto a SÓLIDOS como a LÍQUIDOS desde el inicio, acompañada de regurgitación nocturna de alimentos NO digeridos (sin sabor ácido), halitosis, dolor torácico retroesternal ocasional y pérdida de 5 kg. El esofagograma baritado muestra dilatación del cuerpo esofágico con estrechamiento distal simétrico y liso en forma de 'pico de pájaro' o 'cola de ratón'.

### enarm_voltres_c020_r1 (estandar_oro · facil)

**Con la sospecha de Acalasia (degeneración de las neuronas inhibitorias productoras de óxido nítrico del plexo mientérico de Auerbach), ¿cuál es el estudio ESTÁNDAR DE ORO confirmatorio y qué estudio previo es obligatorio para descartar pseudoacalasia neoplásica?**

- ✅ **A)** Estándar de oro confirmatorio: MANOMETRÍA ESOFÁGICA DE ALTA RESOLUCIÓN (demuestra relajación incompleta del esfínter esofágico inferior [EEI, IRP elevado] + aperistalsis del cuerpo esofágico); estudio obligatorio para descartar pseudoacalasia (adenocarcinoma de la unión gastroesofágica) en especial en mayores de 50-60 años con evolución rápida: ENDOSCOPÍA DIGESTIVA ALTA.
- **B)** Estándar de oro: pH-metría esofágica de 24 horas exclusivamente.
- **C)** Estándar de oro: esofagograma con bario sin requerir endoscopía ni manometría.
- **D)** Estándar de oro: tomografía simple de tórax.

**Explicación:** La disfagia simultánea a sólidos Y líquidos desde el inicio señala un trastorno MOTOR (a diferencia de la obstrucción mecánica tumoral/estenosis, que comienza con sólidos y luego progresa a líquidos). La endoscopía descarta pseudoacalasia (cáncer de cardias o Chagas) y la MANOMETRÍA ESOFÁGICA DE ALTA RESOLUCIÓN es el estándar de oro diagnóstico que además clasifica en Chicago tipos I, II (mejor respuesta) y III.

**Descarte de distractores:**
- **B):** La pH-metría evalúa ERGE, no acalasia.
- **C):** El signo del 'pico de pájaro' en esofagograma orienta fuertemente, pero no sustituye a la manometría ni descarta cáncer por endoscopía.
- **D):** La TC de tórax no mide presiones ni peristalsis esofágica.

### enarm_voltres_c020_r2 (tratamiento · media)

**Confirmada una acalasia idiopática en esta paciente joven con bajo riesgo quirúrgico, ¿cuáles son los tratamientos definitivos de PRIMERA ELECCIÓN más eficaces y duraderos (y a qué se reserva la toxina botulínica)?**

- **A)** Omeprazol 40 mg cada 12 horas de por vida como tratamiento definitivo.
- ✅ **B)** Miotomía laparoscópica de HELLER acompañada de funduplicatura parcial antirreflujo (Dor o Toupet), Miotomía Endoscópica Peroral (POEM) o Dilatación Neumática graduada; la inyección endoscópica de TOXINA BOTULÍNICA (y nifedipino/nitratos) se reserva exclusivamente para adultos mayores frágiles o alto riesgo quirúrgico (efecto transitorio de 6-12 meses).
- **C)** Esofagectomía total de primera intención en todos los pacientes.
- **D)** Nissen completa de 360° sin miotomía previa.

**Explicación:** El tratamiento definitivo en pacientes operables de acalasia (tipos I y II) es la miotomía laparoscópica de Heller + funduplicatura parcial (evita ERGE post-miotomía sin re-obstruir), la POEM (de elección en tipo III espástica) o la dilatación neumática. La toxina botulínica solo dura unos meses y se reserva para alto riesgo quirúrgico.

**Descarte de distractores:**
- **A):** El IBP no relaja el esfínter esofágico inferior hipertónico.
- **C):** La esofagectomía se reserva únicamente para megaesófago sigmoideo terminal refractario a terapias previas.
- **D):** Una funduplicatura de 360° (Nissen) empeoraría gravemente la disfagia en un esófago aperistáltico.

### enarm_voltres_c020_r3 (complicacion · media)

**Por la estasis alimentaria crónica y fermentación bacteriana en el esófago dilatado, ¿hacia qué tipo histológico de cáncer de esófago predispone específicamente la acalasia de larga evolución (a diferencia del Esófago de Barrett)?**

- ✅ **A)** Carcinoma EPIDERMOIDE (escamoso) de esófago (a diferencia del Esófago de Barrett por ERGE, que predispone a ADENOCARCINOMA de esófago distal).
- **B)** GIST esofágico exclusivo.
- **C)** Linfoma de Hodgkin primario de esófago.
- **D)** La acalasia protege contra cualquier neoplasia esofágica.

**Explicación:** La irritación mucosa crónica por retención alimentaria en la acalasia (al igual que tabaco, alcohol, bebidas muy calientes, estenosis por cáusticos y síndrome de Plummer-Vinson) incrementa significativamente el riesgo de CARCINOMA EPIDERMOIDE esofágico.

**Descarte de distractores:**
- **B):** Los GIST son tumores mesenquimales raros en esófago sin asociación clásica a acalasia.
- **C):** El linfoma de Hodgkin no es complicación de acalasia.
- **D):** La acalasia de larga evolución aumenta ~10-16 veces el riesgo de cáncer escamoso esofágico.

## 21. enarm_voltres_c021 — Infectología MX · Fiebre Tifoidea (Salmonella enterica serovar Typhi)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC SS-259-10 Prevención, Diagnóstico y Tratamiento de la Fiebre Tifoidea · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom, salud_publica

> Masculino de 26 años con antecedente de consumo frecuente de alimentos en puestos ambulantes acude al día 9 de enfermedad con fiebre progresiva en escalera que alcanza 39.6 °C acompañada de cefalea frontal, estreñimiento inicial seguido de dolor abdominal difuso, lengua saburral y malestar general. Signos vitales: TA 112/70 mmHg, FC 74 lpm pese a fiebre de 39.6 °C (disociación pulso-temperatura / signo de Faget). Exploración: hepatoesplenomegalia discreta y máculas rosadas evanescentes de 2-4 mm en abdomen superior y tórax anterior que blanquean a la digitopresión ('roséola tífica'). Biometría hemática: leucopenia leve (3,800/mm3) con aneosinofilia (0 % eosinófilos).

### enarm_voltres_c021_r1 (estandar_oro · media)

**Con alta sospecha de Fiebre Tifoidea (Salmonella Typhi) en el día 9 de evolución, ¿cuál es el estudio diagnóstico ESTÁNDAR DE ORO (mayor sensibilidad incluso si ya recibió antibióticos previos) y qué limitación tienen las 'reacciones febriles' (Widal)?**

- **A)** Las reacciones febriles de Widal en una sola muestra con título 1:80 confirman definitivamente la enfermedad en zonas endémicas como México.
- **B)** El coprocultivo es el estudio más sensible durante las primeras 48 horas de fiebre.
- ✅ **C)** El hemocultivo tiene máxima sensibilidad en la 1a semana (~60-80 %), mientras que el MIELOCULTIVO (cultivo de médula ósea) es el ESTÁNDAR DE ORO absoluto (sensibilidad >80-95 % incluso tras antibióticos previos; el coprocultivo cobra utilidad a partir de la 2a-3a semana); las reacciones febriles (Widal) tienen baja sensibilidad/especificidad y en México requieren títulos >=1:160 o cuadruplicación pareada únicamente como apoyo si no hay cultivo.
- **D)** La prueba de Rosa de Bengala es el estándar de oro para Salmonella Typhi.

**Explicación:** Regla temporal de cultivos en Fiebre Tifoidea: 1a semana -> Hemocultivo (práctico de elección); 2a-3a semana -> Coprocultivo y Urocultivo; Cualquier semana (y tras antibióticos) -> MIELOCULTIVO (estándar de oro de mayor sensibilidad). Las reacciones febriles (Widal) generan numerosos falsos positivos en áreas endémicas y nunca deben interpretarse aisladas sin cuadro clínico.

**Descarte de distractores:**
- **A):** Un título único de Widal 1:80 en México carece de valor confirmatorio por alta exposición poblacional.
- **B):** En la primera semana el coprocultivo suele ser negativo (la excreción fecal pico ocurre en la 2a-3a semana).
- **D):** Rosa de Bengala es el tamizaje serológico de Brucelosis, no de tifoidea.

### enarm_voltres_c021_r2 (tratamiento · media)

**Ante el diagnóstico clínico/microbiológico de fiebre tifoidea, ¿cuál es el tratamiento antibiótico empírico de primera elección en formas no complicadas ambulatorias y en formas graves hospitalizadas (así como el fármaco de elección en mujeres embarazadas)?**

- ✅ **A)** Ambulatoria no complicada: AZITROMICINA (500 mg/día o 1 g inicial seguido de 500 mg/día x 7 días) o fluoroquinolona (ciprofloxacino, solo si susceptibilidad confirmada); Grave/hospitalizada o EMBARAZO: CEFTRIAXONA IV (2 g/día por 10-14 días; añadir dexametasona IV si hay choque séptico, delirio o coma).
- **B)** Vancomicina IV en monoterapia por 14 días.
- **C)** Metronidazol oral + albendazol por 5 días.
- **D)** Cloranfenicol a dosis altas como primera elección en embarazadas.

**Explicación:** La resistencia a ampicilina, TMP-SMX, cloranfenicol y crecientemente a fluoroquinolonas posiciona a AZITROMICINA VO (no grave) y CEFTRIAXONA IV (grave/hospitalaria/embarazo) como esquemas de primera línea. En la tifoidea grave con alteración del estado mental o choque, la dexametasona IV reduce significativamente la mortalidad.

**Descarte de distractores:**
- **B):** Vancomicina solo cubre Gram positivos; Salmonella Typhi es un bacilo Gram negativo.
- **C):** Metronidazol y albendazol carecen de actividad frente a Salmonella.
- **D):** El cloranfenicol causa aplasia medular idiosincrática y síndrome del niño gris en embarazo/neonatos.

### enarm_voltres_c021_r3 (complicacion · media)

**Durante la 3a semana de una fiebre tifoidea no tratada, ¿cuáles son las dos complicaciones abdominales quirúrgicas más temidas (y en qué órgano persiste el estado de portador crónico asintomático por >1 año)?**

- **A)** Invaginación y vólvulo sigmoideo — portador crónico en el bazo.
- **B)** Absceso pancreático y fístula broncopleural — portador crónico en el estómago.
- ✅ **C)** Hemorragia digestiva baja y PERFORACIÓN INTESTINAL en el ÍLEON TERMINAL (necrosis de las placas de Peyer hipertrofiadas); el reservorio clásico del estado de portador crónico asintomático es la VESÍCULA BILIAR (asociada a colelitiasis -> predispone a cáncer vesicular; erradicación con ciprofloxacino/amoxicilina prolongada o colecistectomía).
- **D)** Estenosis pilórica y cirrosis biliar — portador crónico en riñón.

**Explicación:** La hiperplasia y ulceración de las placas de Peyer del íleon terminal ocasiona hemorragia o perforación intestinal típicamente en la 3a semana de evolución. El 1-5 % se convierte en portador crónico fecal al colonizar biopelículas sobre cálculos en la vesícula biliar.

**Descarte de distractores:**
- **A):** El sitio anatómico clásico de perforación tífica son las placas de Peyer del íleon terminal, no vólvulo sigmoideo.
- **B):** No produce fístula broncopleural ni portación crónica gástrica.
- **D):** La vesícula biliar con colelitiasis es el reservorio clásico del portador crónico (ej. 'Typhoid Mary').

## 22. enarm_voltres_c022 — Infectología MX · Arbovirosis Comparadas: Zika y Chikungunya (Aedes aegypti)

**Troncal:** mi · **Idioma:** es · **GPC:** Lineamientos Estandarizados de Vigilancia Epidemiológica de Enfermedades Transmitidas por Vector (DGE México) · **NOM:** NOM-032-SSA2-2014 · **Enlace Assist:** /apps/mg/ · **Etiquetas:** gpc_nom, salud_publica

> En una clínica de Yucatán acuden dos pacientes el mismo día picados por mosquito Aedes aegypti. Paciente A (femenina de 25 años con embarazo de 11 semanas): presenta febrícula (37.6 °C), exantema maculopapular pruriginoso difuso y conjuntivitis bilateral NO purulenta de 2 días, con plaquetas normales (240,000/mm3). Paciente B (masculino de 45 años): acude con fiebre súbita de 39.5 °C y poliartritis/poliartralgias simétricas intensamente incapacitantes en muñecas, dedos, rodillas y tobillos ('postura encorvada'), sin fuga plasmática ni hemoconcentración.

### enarm_voltres_c022_r1 (diagnostico · facil)

**¿Cuál es la arbovirosis más probable en el Paciente A (embarazada) y en el Paciente B respectivamente?**

- **A)** Paciente A: Dengue grave; Paciente B: Paludismo.
- ✅ **B)** Paciente A: Infección por Virus ZIKA (febrícula/afebril, exantema pruriginoso prominente y conjuntivitis NO purulenta); Paciente B: Fiebre CHIKUNGUNYA (fiebre alta + poliartralgias simétricas severas incapacitantes con riesgo de artritis crónica durante meses/años).
- **C)** Paciente A: Fiebre amarilla; Paciente B: Virus Zika.
- **D)** Paciente A: Chikungunya; Paciente B: Rickettsiosis.

**Explicación:** Tríada diferencial de arbovirosis de Aedes aegypti en México: 1) Dengue = fiebre alta, cefalea retroocular, leucopenia/plaquetopenia y FUGA PLASMÁTICA/hemoconcentración; 2) Zika = cuadro leve con exantema pruriginoso + conjuntivitis NO purulenta; 3) Chikungunya = fiebre alta + poliartralgia simétrica distal severa que puede cronificar.

**Descarte de distractores:**
- **A):** El dengue cursa con fiebre alta y trombocitopenia/fuga plasmática, sin conjuntivitis no purulenta predominante.
- **C):** La fiebre amarilla produce ictericia severa, falla hepatorrenal y hemorragia ('vómito negro'), no existe transmisión autóctona actual en México.
- **D):** Invierte los cuadros clínicos clásicos de Zika y Chikungunya.

### enarm_voltres_c022_r2 (complicacion · facil)

**En la Paciente A (embarazada de 11 SDG con sospecha de Zika), ¿cuáles son las dos complicaciones neurológicas/congénitas mayores asociadas al virus Zika y qué otra vía de transmisión no vectorial debe prevenirse mediante uso de condón?**

- ✅ **A)** Síndrome Congénito por Zika (MICROCEFALIA severa, calcificaciones cerebrales subcorticales, ventriculomegalia, artrogriposis y anomalías oculares — mayor riesgo en 1er trimestre) + Síndrome de GUILLAIN-BARRÉ en adultos; además de Aedes, el Zika se transmite por vía SEXUAL (el virus persiste meses en semen -> usar condón o abstinencia durante todo el embarazo si la pareja estuvo expuesta).
- **B)** Atresia esofágica fetal y endocarditis — transmisión exclusiva por agua contaminada.
- **C)** Enfermedad hemolítica fetal y síndrome nefrótico — transmisión aérea.
- **D)** El virus Zika no cruza la barrera placentaria.

**Explicación:** El virus Zika (Flavivirus) es altamente neurotrópico para progenitores neuronales fetales causando Síndrome Congénito por Zika (seguimiento ecográfico seriado de perímetro cefálico) y dispara Guillain-Barré en adultos. Es la única de estas arbovirosis con transmisión SEXUAL bien documentada.

**Descarte de distractores:**
- **B):** No se transmite por agua contaminada ni su sello es atresia esofágica.
- **C):** No tiene transmisión aérea ni produce isoinmunización hemolítica.
- **D):** Cruza activamente la placenta con altísimo tropismo por el SNC fetal.

### enarm_voltres_c022_r3 (tratamiento · media)

**En el Paciente B con sospecha de Chikungunya agudo (días 1 a 5 de fiebre en zona endémica de dengue), ¿qué analgésico está indicado en la fase AGUDA y por qué deben evitarse AINE/AAS hasta descartar dengue?**

- **A)** Administrar AAS 500 mg cada 6 horas + prednisona 60 mg/día desde el día 1.
- ✅ **B)** Administrar únicamente PARACETAMOL + hidratación en la fase aguda hasta descartar dengue (evitar AINE, AAS y corticosteroides en fase aguda por riesgo hemorrágico fatal si resultara ser dengue); si persiste artritis crónica (>3 meses) tras confirmar Chikungunya, se manejan AINE, esteroides en cursos cortos o metotrexato/FARME.
- **C)** Iniciar oseltamivir 75 mg cada 12 horas por 5 días.
- **D)** Indicar ribavirina IV por 10 días.

**Explicación:** En zonas endémicas donde cocirculan dengue, Zika y Chikungunya, la fase febril inicial es indistinguible clínicamente; por seguridad se usa EXCLUSIVAMENTE paracetamol hasta descartar dengue (evitando hemorragias por AINE/AAS). En la fase subaguda/crónica de Chikungunya (>3 meses) el cuadro se asemeja a artritis reumatoide y responde a AINE/FARME.

**Descarte de distractores:**
- **A):** Dar AAS y esteroides el día 1 en zona endémica sin descartar dengue pone en grave riesgo de dengue hemorrágico.
- **C):** Oseltamivir solo actúa contra virus de Influenza.
- **D):** No existe antiviral específico aprobado para Chikungunya ni Zika.

## 23. enarm_voltres_c023 — Infectología MX · Leishmaniasis Cutánea ('Úlcera de los Chicleros') vs Visceral (Kala-Azar)

**Troncal:** mi · **Idioma:** es · **GPC:** Manual de Diagnóstico y Tratamiento de las Leishmaniasis en México (CENAPRECE) · **NOM:** NOM-032-SSA2-2014 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom, salud_publica

> Masculino de 31 años, trabajador forestal en la selva de Campeche, acude por una lesión cutánea de 3 meses de evolución en el hélix del pabellón auricular derecho que inició como una pápula pruriginosa tras picadura de insecto y evolucionó a una úlcera única redondeada, INDOLORA, de fondo limpio rojizo y bordes elevados indurados ('en cráter / marco de cuadro') que no respondió a dicloxacilina ni ciprofloxacino. Sin fiebre ni síntomas sistémicos.

### enarm_voltres_c023_r1 (diagnostico · facil)

**¿Cuál es el agente etiológico principal de esta entidad en el sureste de México ('úlcera de los chicleros'), su vector y la forma parasitaria intracelular observada en el frotis de raspado de borde?**

- **A)** Sporothrix schenckii — rosal/espinas — levaduras en cigarro.
- **B)** Mycobacterium ulcerans — agua estancada — bacilos ácido-alcohol resistentes.
- **C)** Trypanosoma cruzi — chinche besucona — tripomastigotes extracelulares.
- ✅ **D)** Leishmania mexicana (Leishmaniasis cutánea localizada — forma #1 en México) — vector: mosca de la arena / papalotilla (Lutzomyia spp.) — forma diagnóstica en impronta/biopsia (tinción de Giemsa): AMASTIGOTES intracelulares dentro de macrófagos (con núcleo y cinetoplasto característico).

**Explicación:** La 'úlcera de los chicleros' en el sureste mexicano (Campeche, Quintana Roo, Tabasco, Chiapas, Veracruz) es causada clásicamente por Leishmania mexicana (transmitida por Lutzomyia), produciendo una úlcera indolora de bordes elevados indurados en sitios expuestos (clásicamente pabellón auricular, con riesgo de destrucción cartilaginosa). El diagnóstico se confirma observando amastigotes intracelulares en frotis/impronta de bordes o PCR.

**Descarte de distractores:**
- **A):** La esporotricosis produce nódulos ulcerados siguiendo un trayecto linfangítico ascendente en extremidades (tratamiento: itraconazol).
- **B):** M. ulcerans causa úlcera de Buruli (África/Australia), no úlcera de los chicleros mexicana.
- **C):** T. cruzi produce chagoma/signo de Romaña y cardiopatía, no úlcera crónica indolora en cráter en pabellón auricular.

### enarm_voltres_c023_r2 (tratamiento · media)

**De acuerdo con el manual nacional de CENAPRECE en México, ¿cuál es el tratamiento de PRIMERA ELECCIÓN para la Leishmaniasis cutánea localizada (y cuál se prefiere en Leishmaniasis VISCERAL / Kala-Azar)?**

- **A)** Dicloxacilina + metronidazol oral por 14 días.
- **B)** Ivermectina dosis única oral.
- ✅ **C)** Antimoniales pentavalentes: ANTIMONIATO DE MEGLUMINA (Glucantime, vía intralesional en lesión única pequeña no auricular, o vía IM/IV sistémica a 20 mg Sb5+/kg/día por 20 días — especialmente obligatoria vía sistémica cuando afecta pabellón auricular/cartílago, cara o lesiones múltiples, vigilando ECG/QT y lipasa/hígado); en Leishmaniasis VISCERAL (L. infantum/chagasi: fiebre prolongada, esplenomegalia masiva, pancitopenia e hipergammaglobulinemia): ANFOTERICINA B LIPOSOMAL IV.
- **D)** Penicilina G benzatínica dosis única IM.

**Explicación:** Los antimoniales pentavalentes (antimoniato de meglumina / estibogluconato de sodio) son primera línea en México para leishmaniasis cutánea (vigilar toxicidad cardíaca con prolongación del QT y pancreatitis). Para la forma visceral (Kala-Azar, mortal sin tratamiento) la Anfotericina B liposomal IV es el estándar de oro actual (alternativa: miltefosina oral o antimoniales).

**Descarte de distractores:**
- **A):** Los antibacterianos convencionales no tienen efecto contra protozoarios del género Leishmania.
- **B):** La ivermectina trata helmintos/ectoparásitos (escabiosis, estrongiloidiasis), no Leishmania.
- **D):** La penicilina trata sífilis, no leishmaniasis.

### enarm_voltres_c023_r3 (diagnostico · media)

**¿Qué utilidad tiene la intradermorreacción de Montenegro (prueba de leishmanina) en el abordaje de la Leishmaniasis?**

- ✅ **A)** Evalúa hipersensibilidad celular retardada tipo IV: es POSITIVA en leishmaniasis cutánea localizada y mucocutánea (indica exposición/inmunidad celular intacta), pero es característicamente NEGATIVA en las formas anérgicas graves (Leishmaniasis cutánea difusa y Leishmaniasis visceral activa / Kala-Azar).
- **B)** Es el método directo que visualiza los parásitos vivos en la piel.
- **C)** Confirma únicamente leishmaniasis visceral activa al ser siempre hiperpositiva (>30 mm).
- **D)** Sirve para evaluar curación a las 48 horas de tratamiento.

**Explicación:** Al igual que el PPD en tuberculosis o lepromina en lepra, la prueba de Montenegro mide inmunidad celular (Th1): positiva en formas localizadas con buena respuesta inmune y NEGATIVA en anergia celular (visceral activa y cutánea difusa).

**Descarte de distractores:**
- **B):** Es una prueba intradérmica inmunológica, no un examen parasitológico directo.
- **C):** En la leishmaniasis visceral activa existe anergia celular y la prueba de Montenegro es clásicamente NEGATIVA (se positiviza tras curación).
- **D):** Permanece positiva años después de la exposición, por lo que no distingue infección pasada de activa ni evalúa curación a 48 h.

## 24. enarm_voltres_c024 — Infectología MX · Profilaxis Antirrábica (NOM-011-SSA2-2011) y Tétanos

**Troncal:** mi · **Idioma:** es · **GPC:** Guía para la Atención Médica y Antirrábica de la Persona Expuesta al Virus de la Rabia / NOM-011-SSA2-2011 · **NOM:** NOM-011-SSA2-2011 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom, salud_publica

> Masculino de 28 años acude a urgencias 2 horas después de haber sido mordido sin provocación en la cara (mejilla izquierda) y la mano derecha por un perro callejero desconocido que huyó y NO puede ser localizado para observación. Las heridas son profundas y sangrantes. Niega vacunación antirrábica previa y su última vacuna antitetánica (Td) fue hace 14 años.

### enarm_voltres_c024_r1 (prevencion · facil)

**De acuerdo con la NOM-011-SSA2-2011 para la Prevención y Control de la Rabia Humana en México, ¿cómo se clasifica esta exposición y cuál es el esquema de profilaxis postexposición (PPE) antirrábica OBLIGATORIO?**

- **A)** Exposición SIN riesgo — solo lavado con agua y jabón.
- **B)** Exposición LEVE — aplicar únicamente vacuna antirrábica sin inmunoglobulina.
- ✅ **C)** Exposición GRAVE (mordedura en cara/cabeza/cuello/manos/genitales, heridas múltiples profundas o animal silvestre/desconocido no observable) — 1) Lavado inmediato profuso con agua y jabón/detergente >=15 minutos + antiséptico (evitar sutura primaria salvo afrontamiento mínimo tras infiltrar Ig), 2) INMUNOGLOBULINA ANTIRRÁBICA HUMANA (20 UI/kg, infiltrando la mayor cantidad posible alrededor y dentro de las heridas y el resto IM en sitio distinto a la vacuna) MÁS 3) VACUNA ANTIRRÁBICA humana (esquema Essen: días 0, 3, 7 y 14 [5a dosis día 28 en inmunocomprometidos] en deltoides; NUNCA en glúteo).
- **D)** Esperar 10 días para ver si el paciente presenta hidrofobia antes de vacunar.

**Explicación:** La rabia humana tiene letalidad ~100 % una vez iniciados los síntomas, pero es 100 % prevenible con PPE oportuna. Toda mordedura en cara/cuello/manos, profunda o por animal silvestre (murciélago, zorrillo, zorro) o perro no localizable es EXPOSICIÓN GRAVE y exige SIEMPRE lavado inmediato >=15 min + Inmunoglobulina antirrábica (20 UI/kg infiltrada localmente en las heridas; solo dentro de los primeros 7 días de iniciada la vacuna) + Vacuna antirrábica en deltoides (nunca glúteo porque la grasa reduce inmunogenicidad).

**Descarte de distractores:**
- **A):** El lavado solo es insuficiente ante mordedura sangrante en cara y mano por perro no observable.
- **B):** En exposición grave en paciente no vacunado previamente, omitir la inmunoglobulina antirrábica deja una ventana desprotegida de 7-14 días antes de generar anticuerpos vacunales.
- **D):** Esperar síntomas neurológicos (hidrofobia, aerofobia, espasmos) equivale a sentencia de muerte.

### enarm_voltres_c024_r2 (prevencion · media)

**En relación con la profilaxis ANTITETÁNICA para estas heridas sucias/profundas por mordedura en un paciente cuya última dosis de Td fue hace 14 años (>5 años, con esquema primario infantil completo), ¿qué corresponde administrar?**

- ✅ **A)** Únicamente refuerzo de toxoide tetánico (Td o Tdpa) — NO requiere inmunoglobulina antitetánica (TIG) si tiene antecedente documentado de esquema primario completo (>=3 dosis), solo refuerzo cuando pasaron >=5 años en herida sucia (o >=10 años en herida limpia); si el esquema previo es INCOMPLETO (<3 dosis) o DESCONOCIDO en herida sucia -> aplicar Td + TIG (250 UI IM en sitio distinto).
- **B)** No requiere nada porque el toxoide tetánico dura 20 años.
- **C)** Aplicar únicamente inmunoglobulina antitetánica sin vacuna.
- **D)** Administrar penicilina benzatínica para sustituir la vacuna antitetánica.

**Explicación:** Regla exacta de profilaxis antitetánica (CDC / GPC): 1) >=3 dosis previas: herida limpia -> refuerzo Td solo si >=10 años; herida sucia/mordedura/fractura expuesta -> refuerzo Td si >=5 años (NO requiere TIG). 2) <3 dosis o desconocido: herida limpia -> Td; herida sucia -> Td + Inmunoglobulina Antitetánica (TIG) en sitios separados.

**Descarte de distractores:**
- **B):** En herida sucia el umbral para refuerzo es >=5 años (aquí pasaron 14 años).
- **C):** La TIG sola da protección pasiva temporal y no genera inmunidad activa.
- **D):** Los antibióticos no sustituyen la inmunización contra la toxina tetánica (tetanospasmina).

### enarm_voltres_c024_r3 (tratamiento · media)

**Además de la profilaxis contra rabia y tétanos, ¿qué antibiótico oral es de primera elección para cubrir la flora polimicrobiana de mordedura de perro (especialmente Pasteurella multocida, Capnocytophaga canimorsus, Staphylococcus y anaerobios) y cuál es el manejo de elección si un paciente ya presenta TÉTANOS generalizado (trismo, risa sardónica, opistótonos)?**

- **A)** Mordedura de perro: cefalexina sola; Tétanos establecido: ciprofloxacino.
- ✅ **B)** Mordedura de perro: AMOXICILINA / ÁCIDO CLAVULÁNICO (cubre Pasteurella, S. aureus y anaerobios; clindamicina + fluoroquinolona/doxiciclina si alergia a penicilina); Tétanos establecido: asegurar vía aérea + Inmunoglobulina antitetánica humana (TIG 500-3,000 UI IM) + METRONIDAZOL IV (elección sobre penicilina porque la penicilina es antagonista GABA y puede aumentar espasmos) + benzodiacepinas IV (diazepam/midazolam) + sulfato de magnesio en cuarto oscuro/silencioso.
- **C)** Mordedura de perro: eritromicina en monoterapia; Tétanos: atropina IV.
- **D)** Las mordeduras en cara y mano nunca requieren profilaxis antibiótica.

**Explicación:** Amoxicilina/clavulanato es primera línea en mordeduras animales y humanas de alto riesgo (cara, manos, profundas, punzantes). En tétanos clínico (bloqueo presináptico de liberación de GABA y glicina por tetanospasmina), el antibiótico preferido contra Clostridium tetani es METRONIDAZOL IV, junto con TIG para neutralizar toxina libre, benzodiacepinas para controlar espasmos y vacuna Td (la enfermedad no deja inmunidad).

**Descarte de distractores:**
- **A):** Las cefalosporinas de 1a generación (cefalexina), dicloxacilina y clindamicina sola tienen mala cobertura contra Pasteurella multocida.
- **C):** La eritromicina tiene alta resistencia contra Pasteurella y la atropina no controla el tétanos.
- **D):** Las mordeduras en manos y cara tienen alto riesgo de infección y SÍ tienen indicación formal de profilaxis antibiótica.

## 25. enarm_voltres_c025 — Infectología MX · Micosis Endémicas de México: Coccidioidomicosis e Histoplasmosis

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS / Guía IDSA Coccidioidomicosis e Histoplasmosis en México · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom, salud_publica

> Masculino de 36 años residente de Hermosillo, Sonora, trabajador de la construcción expuesto a tormentas de polvo desértico, acude por 3 semanas de fiebre, tos seca, dolor torácico pleurítico, artralgias difusas ('reumatismo del desierto') y aparición de nódulos eritematosos dolorosos en caras anteriores de ambas piernas (eritema nodoso). Biometría hemática: eosinofilia periférica del 14 %. Radiografía de tórax: infiltrado pulmonar basal derecho con adenopatía hiliar ipsilateral. El examen directo de esputo con KOH muestra esférulas grandes de pared gruesa repletas de endosporas.

### enarm_voltres_c025_r1 (diagnostico · facil)

**¿Cuál es el agente etiológico y la enfermedad endémica del norte árido de México descrita en este paciente?**

- **A)** Histoplasma capsulatum — blastomicosis.
- **B)** Paracoccidioides brasiliensis — levaduras en 'timón de barco'.
- **C)** Aspergillus fumigatus — hifas septadas dicotómicas a 45°.
- ✅ **D)** Coccidioides immitis / Coccidioides posadasii — COCCIDIOIDOMICOSIS ('fiebre del valle de San Joaquín', endémica en Sonora, Chihuahua, Baja California, Coahuila, Nuevo León y Sinaloa; hongo dimórfico térmico inhalado como artroconidios del polvo desértico que en tejido forma ESFÉRULAS CON ENDOSPORAS).

**Explicación:** Polvo desértico del norte de México + neumonía subaguda + eosinofilia + eritema nodoso/artralgias ('reumatismo del desierto') + esférulas rellenas de endosporas son patognomónicos de Coccidioidomicosis (el eritema nodoso paradójicamente indica buena respuesta inmune celular y mejor pronóstico).

**Descarte de distractores:**
- **A):** Histoplasma capsulatum se asocia a cuevas/guano de murciélagos o gallineros y muestra pequeñas levaduras INTRACELULARES dentro de macrófagos (sin esférulas gigantes).
- **B):** Paracoccidioides (timón de barco) es propio de zonas tropicales húmedas de Sudamérica/sur de México con úlceras mucosas orales.
- **C):** Aspergillus forma hifas hialinas septadas con ramificación en ángulo agudo de 45°, no esférulas con endosporas.

### enarm_voltres_c025_r2 (tratamiento · media)

**Si este paciente inmunocompetente evolucionara a una forma grave diseminada (ej. meningitis coccidioidal o neumonía difusa severa), ¿qué antifúngicos constituyen la primera elección (y qué fármaco es el estándar en la forma pulmonar crónica o meníngea de mantenimiento de por vida)?**

- ✅ **A)** Casos leves en inmunocompetente: suelen autolimitarse; Neumonía moderada-severa o crónica: FLUCONAZOL o itraconazol oral (en meningitis coccidioidal FLUCONAZOL a dosis altas DE POR VIDA por excelente penetración al LCR); Enfermedad grave rápidamente progresiva o EMBARAZO (1er trimestre, donde los azoles son teratogénicos): ANFOTERICINA B LIPOSOMAL IV.
- **B)** Caspofungina en monoterapia por ser altamente activa contra Coccidioides.
- **C)** Terbinafina oral por 14 días.
- **D)** Griseofulvina oral durante 4 semanas.

**Explicación:** Los azoles (fluconazol 400-800 mg/día o itraconazol) son el pilar en coccidioidomicosis que requiere terapia (en meningitis el fluconazol se mantiene DE POR VIDA porque suspenderlo produce recaída casi segura). En formas graves fulminantes o durante el primer trimestre del embarazo (azoles contraindicados por teratogenicidad), el fármaco de elección es ANFOTERICINA B IV.

**Descarte de distractores:**
- **B):** Las equinocandinas (caspofungina) NO tienen actividad clínica adecuada contra hongos dimórficos endémicos como Coccidioides ni contra Cryptococcus.
- **C):** La terbinafina solo trata dermatofitosis superficiales (tiñas y onicomicosis), sin utilidad en coccidioidomicosis pulmonar o meníngea.
- **D):** La griseofulvina actúa únicamente contra dermatofitos superficiales y carece de eficacia frente a micosis sistémicas endémicas.

### enarm_voltres_c025_r3 (diagnostico · media)

**En contraste, un paciente con VIH (CD4 60/mm3) que exploró una cueva con murciélagos en Guerrero/Morelos ingresa con fiebre, pancitopenia, hepatoesplenomegalia, lesiones papulonecróticas umbilicales en piel, ferritina >5,000, DHL muy elevada y un frotis de médula ósea lleno de pequeñas levaduras ovaladas INTRACELULARES dentro de los macrófagos. ¿Cuál es el diagnóstico y su manejo inicial?**

- ✅ **A)** Histoplasmosis diseminada (Histoplasma capsulatum — confirmación rápida con antígeno urinario de Histoplasma + cultivo/biopsia) — manejo inicial en forma moderada-grave: ANFOTERICINA B LIPOSOMAL IV por 1-2 semanas seguida de consolidación con ITRACONAZOL oral (al menos 12 meses).
- **B)** Criptococosis pulmonar — fluconazol tópico.
- **C)** Candidiasis invasiva — penicilina G IV.
- **D)** Mucormicosis rinocerebral — fluconazol oral.

**Explicación:** Exposición a guano de murciélagos/aves + VIH avanzado + pancitopenia + hepatoesplenomegalia + lesiones cutáneas + levaduras pequeñas intracelulares en macrófagos confirman Histoplasmosis diseminada (tratamiento: Anfotericina B liposomal IV -> Itraconazol VO; notar que a diferencia de Coccidioides donde se prefiere fluconazol, en Histoplasma se prefiere ITRACONAZOL).

**Descarte de distractores:**
- **B):** Cryptococcus presenta levaduras encapsuladas grandes extracelulares teñidas con tinta china.
- **C):** Candida forma pseudohifas y jamás se trata con penicilina.
- **D):** La mucormicosis (hifas anchas NO septadas en ángulo de 90° en diabéticos con CAD) es resistente a fluconazol y voriconazol (se trata con desbridamiento + anfotericina B liposomal).

## 26. enarm_voltres_c026 — Neurología · Esclerosis Múltiple (Criterios de McDonald, Neuritis Óptica y Brotes)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-172-09 Diagnóstico y Tratamiento de la Esclerosis Múltiple / Criterios Revisados de McDonald · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Femenina de 27 años previamente sana acude por disminución subaguda de la agudeza visual en el ojo derecho acompañada de dolor ocular que empeora con los movimientos oculares, alteración de la visión de colores (discromatopsia rojo-verde) y defecto pupilar aferente relativo (Marcus Gunn). Refiere que hace 8 meses presentó parestesias en pierna izquierda y sensación de descarga eléctrica descendente por la espalda al flexionar el cuello (signo de Lhermitte) que cedieron espontáneamente en 3 semanas, y nota que sus síntomas empeoran temporalmente al tomar baños con agua muy caliente (fenómeno de Uhthoff). La RM cerebral con gadolinio muestra múltiples lesiones hiperintensas ovoides periventriculares perpendiculares al cuerpo calloso ('dedos de Dawson'), yuxtacorticales e infratentoriales, algunas captantes de gadolinio y otras no captantes.

### enarm_voltres_c026_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y los dos principios fundamentales de los criterios de McDonald cumplidos en esta paciente (junto con el hallazgo más sensible en LCR)?**

- **A)** Neuromielitis óptica (enfermedad de Devic) — anticuerpos anti-acuaporina 4 positivos con lesiones longitudinales >=3 segmentos vertebrales.
- **B)** Encefalomielitis aguda diseminada (ADEM) — siempre monofásica en niños post-vacuna.
- **C)** Enfermedad de Lyme del SNC — eritema migratorio.
- ✅ **D)** Esclerosis Múltiple remitente-recurrente (EMRR, forma más frecuente ~85 %) — demuestra DISEMINACIÓN EN ESPACIO (lesiones en >=2 sitios típicos: periventricular, cortical/yuxtacortical, infratentorial o medular) y DISEMINACIÓN EN TIEMPO (lesiones captantes y no captantes simultáneas en RM, brotes separados o presencia de BANDAS OLIGOCLONALES de IgG exclusivas en LCR).

**Explicación:** Mujer joven (20-40 años) con neuritis óptica dolorosa + oftalmoplejía internuclear o signo de Lhermitte + fenómeno de Uhthoff + lesiones periventriculares ('dedos de Dawson') con diseminación en espacio y tiempo (McDonald 2017 permite usar bandas oligoclonales de IgG en LCR como sustituto de diseminación en tiempo) confirma Esclerosis Múltiple.

**Descarte de distractores:**
- **A):** La neuromielitis óptica (NMO, anti-AQP4) causa neuritis óptica severa (a menudo bilateral) y mielitis transversa longitudinalmente extensa (>=3 cuerpos vertebrales) respetando inicialmente el encéfalo típico de EM.
- **B):** ADEM es un cuadro polifocal agudo monofásico con encefalopatía (fiebre/confusión) típico de niños tras infección viral o vacunación.
- **C):** No hay antecedente de garrapata ni eritema migratorio.

### enarm_voltres_c026_r2 (tratamiento · media)

**¿Cuál es el tratamiento de PRIMERA ELECCIÓN para este BROTE AGUDO incapacitante de neuritis óptica (y qué tratamiento reduce la tasa de brotes y discapacidad a largo plazo)?**

- **A)** Prednisona oral a dosis bajas (20 mg/día) en monoterapia por 10 días.
- **B)** Plasmaféresis obligatoria como primer paso antes de probar esteroides.
- **C)** Antibióticos IV de amplio espectro.
- ✅ **D)** Brote agudo: pulsos de METILPREDNISOLONA IV a dosis altas (1,000 mg/día durante 3 a 5 días — acelera la recuperación neurológica; reservar plasmaféresis si no responde); Mantenimiento a largo plazo: Terapias Modificadoras de la Enfermedad (interferón beta, glatiramer, dimetilfumarato, fingolimod o anticuerpos de alta eficacia como ocrelizumab/natalizumab).

**Explicación:** En brotes agudos de EM (especialmente neuritis óptica), la metilprednisolona IV en pulsos (1 g/día x 3-5 d) acelera la recuperación (nunca dar prednisona oral a dosis bajas en neuritis óptica porque el ensayo ONTT demostró que AUMENTA recurrencias). Las terapias modificadoras reducen nuevos brotes y progresión.

**Descarte de distractores:**
- **A):** La prednisona oral a dosis bajas está contraindicada en neuritis óptica por aumentar el riesgo de recaídas.
- **B):** La plasmaféresis es segunda línea para brotes graves refractarios a pulsos de metilprednisolona.
- **C):** La EM es una enfermedad desmielinizante autoinmune del SNC, no bacteriana.

### enarm_voltres_c026_r3 (diagnostico · media)

**Si la paciente presentara además incapacidad para ADUCIR el ojo derecho al mirar hacia la izquierda acompañada de nistagmo del ojo izquierdo en abducción, con convergencia conservada (Oftalmoplejía Internuclear derecha), ¿qué estructura anatómica del tallo cerebral está lesionada?**

- ✅ **A)** Fascículo longitudinal medial (FLM) derecho (vía que conecta el núcleo del VI par contralateral con el subnúcleo del recto medial del III par ipsilateral — la OIN bilateral en adultos jóvenes es prácticamente patognomónica de Esclerosis Múltiple).
- **B)** Nervio óptico izquierdo.
- **C)** Nervio abducens (VI par) izquierdo.
- **D)** Quiasma óptico central.

**Explicación:** La oftalmoplejía internuclear (falla de aducción ipsilateral + nistagmo del ojo abductor contralateral, con convergencia intacta porque la convergencia no usa el FLM) localiza la placa desmielinizante exactamente en el Fascículo Longitudinal Medial (FLM) del mismo lado del ojo que no aduce.

**Descarte de distractores:**
- **B):** El nervio óptico es puramente sensitivo visual, no altera la motilidad ocular conjugada.
- **C):** Una parálisis del VI par impide la ABDUCCIÓN del ojo afectado, no la aducción.
- **D):** El quiasma óptico produce hemianopsia bitemporal.

## 27. enarm_voltres_c027 — Neurología · Epilepsia (Crisis de Ausencia vs Focales/Generalizadas) y Candados en Embarazo

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-210-09 Diagnóstico y Tratamiento de la Epilepsia en el Adulto y Niño · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** urgencias, gpc_nom

> Se presentan dos pacientes en la consulta de neurología. Paciente 1: niña de 7 años con episodios múltiples diarios de 10 segundos en los que se queda con la mirada fija, detiene lo que escribe, parpadea suavemente y retoma inmediatamente su actividad SIN confusión postictal; al pedirle que hiperventile 2 minutos en consultorio se reproduce un episodio y el EEG muestra descargas generalizadas sincrónicas de punta-onda lenta a 3 Hz. Paciente 2: mujer de 24 años con epilepsia generalizada que desea embarazarse próximamente y actualmente toma ácido valproico.

### enarm_voltres_c027_r1 (tratamiento · facil)

**Para la Paciente 1 (Epilepsia de Ausencias de la Infancia con EEG punta-onda a 3 Hz), ¿cuál es el antiepiléptico de PRIMERA ELECCIÓN y qué fármaco debe EVITARSE porque empeora las crisis de ausencia?**

- **A)** Primera elección: carbamazepina; Evitar: etosuximida.
- **B)** Primera elección: fenitoína IV continua.
- ✅ **C)** Primera elección: ETOSUXIMIDA (bloqueador de canales de calcio tipo T talámicos; si coexisten crisis tónico-clónicas generalizadas usar ácido valproico o lamotrigina); EVITAR CARBAMAZEPINA, fenitoína y oxcarbazepina porque agravan las crisis de ausencia y mioclónicas.
- **D)** No requiere tratamiento porque todas las crisis de ausencia son trastornos de conducta.

**Explicación:** La etosuximida es la primera línea absoluta en crisis de ausencia típicas puras (punta-onda 3 Hz inducida por hiperventilación, sin periodo postictal). Los bloqueadores de canales de sodio (carbamazepina, fenitoína, gabapentina) paradójicamente empeoran las ausencias y mioclonías.

**Descarte de distractores:**
- **A):** Invierte el fármaco de elección (etosuximida) con el contraindicado (carbamazepina).
- **B):** La fenitoína agrava las crisis de ausencia.
- **D):** Son crisis epilépticas generalizadas verdaderas que afectan el rendimiento escolar y requieren tratamiento.

### enarm_voltres_c027_r2 (tratamiento · media)

**Respecto a la Paciente 2 (mujer de 24 años con epilepsia que planea embarazarse y toma Ácido Valproico), ¿qué riesgo teratogénico obliga a sustituir el valproato ANTES de la concepción y cuáles son los antiepilépticos MÁS SEGUROS en el embarazo?**

- **A)** Mantener ácido valproico a dosis altas porque es el antiepiléptico más seguro del embarazo.
- ✅ **B)** El ÁCIDO VALPROICO tiene la tasa MÁS ALTA de teratogenicidad mayor (~10 %, especialmente DEFECTOS DEL TUBO NEURAL/espina bífida y deterioro neurocognitivo/autismo) y debe evitarse en mujeres en edad fértil -> transicionar preconcepcionalmente a monoterapia con LAMOTRIGINA o LEVETIRACETAM (los más seguros en embarazo) + suplementar ÁCIDO FÓLICO a dosis altas (4 mg/día).
- **C)** Suspender abruptamente todos los antiepilépticos al quedar embarazada aunque convulsione.
- **D)** Cambiar a fenobarbital + topiramato en combinación.

**Explicación:** Candado neurológico-obstétrico esencial ENARM: el ácido valproico es el antiepiléptico más teratogénico (defectos del tubo neural, malformaciones cardíacas y menor CI fetal). En mujeres en edad fértil con deseo de embarazo se prefiere monoterapia con LAMOTRIGINA o LEVETIRACETAM a la dosis mínima eficaz + ácido fólico 4 mg/día preconcepcional.

**Descarte de distractores:**
- **A):** El valproato es precisamente el antiepiléptico de MAYOR riesgo teratogénico.
- **C):** Suspender abruptamente el tratamiento provoca estatus epiléptico e hipoxia fetal grave.
- **D):** Fenobarbital y topiramato (labio/paladar hendido) tienen mayor riesgo teratogénico que lamotrigina/levetiracetam, y la politerapia siempre incrementa el riesgo.

### enarm_voltres_c027_r3 (diagnostico · media)

**En un adolescente de 16 años que presenta sacudidas bruscas bilaterales de brazos al despertar por la mañana ('se le cae el cepillo de dientes o la taza de café') desencadenadas por desvelo o consumo de alcohol, seguidas ocasionalmente de una crisis tónico-clónica generalizada, con EEG de polipunta-onda a 4-6 Hz, ¿cuál es el síndrome epiléptico clásico?**

- **A)** Síndrome de West (espasmos infantiles e hipsarritmia).
- **B)** Epilepsia rolándica benigna de la infancia.
- **C)** Síndrome de Lennox-Gastaut.
- ✅ **D)** Epilepsia Mioclónica Juvenil (Síndrome de Janz — requiere tratamiento crónico usualmente de por vida con levetiracetam, lamotrigina o valproato [en varones], evitando carbamazepina/fenitoína que empeoran mioclonías).

**Explicación:** Adolescente con mioclonías matutinas al despertar + desencadenante de privación de sueño/alcohol + polipunta-onda 4-6 Hz = Epilepsia Mioclónica Juvenil (síndrome de Janz, excelente respuesta a tratamiento pero altísima recaída al suspenderlo).

**Descarte de distractores:**
- **A):** El síndrome de West ocurre en lactantes de 3-12 meses con espasmos en flexión, regresión psicomotora e hipsarritmia (tratamiento: ACTH/vigabatrina en esclerosis tuberosa).
- **B):** La epilepsia rolándica produce crisis focales nocturnas faciales en escolares y remite en la pubertad.
- **C):** Lennox-Gastaut es una encefalopatía epiléptica severa infantil con múltiples tipos de crisis refractarias, discapacidad intelectual y punta-onda lenta <2.5 Hz.

## 28. enarm_voltres_c028 — Neurología · Esclerosis Lateral Amiotrófica (ELA) vs Mielopatía Cervical

**Troncal:** mi · **Idioma:** es · **GPC:** Guía AAN-EFNS Esclerosis Lateral Amiotrófica / Neurología Clínica · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Masculino de 59 años acude por 9 meses de debilidad progresiva e indolora que inició en la mano derecha (dificultad para girar llaves) extendiéndose a ambas piernas y acompañándose recientemente de disartria y disfagia. Exploración neurológica: atrofia severa de músculos interóseos y fasciculaciones visibles en lengua y brazos (signos de motoneurona inferior) combinadas simultáneamente con espasticidad, hiperreflexia generalizada (++++), clonus aquíleo y signo de Babinski bilateral (signos de motoneurona superior). La sensibilidad superficial/profunda, los movimientos oculares y el control de esfínteres están COMPLETAMENTE CONSERVADOS. RM cervicocraneal normal.

### enarm_voltres_c028_r1 (diagnostico · facil)

**La combinación simultánea de signos de motoneurona SUPERIOR e INFERIOR en múltiples segmentos (bulbar, cervical, lumbosacro) CON respeto total de sensibilidad, oculomotores y esfínteres (confirmado por electromiografía con denervación activa y reinervación crónica) es diagnóstica de:**

- **A)** Síndrome de Guillain-Barré crónico.
- **B)** Miastenia gravis bulbar.
- **C)** Deficiencia de vitamina B12.
- ✅ **D)** Esclerosis Lateral Amiotrófica (ELA / enfermedad de Lou Gehrig — enfermedad neurodegenerativa progresiva de motoneuronas corticales, bulbares y del asta anterior medular).

**Explicación:** La ELA es el prototipo de afectación pura y combinada de motoneurona superior (espasticidad, hiperreflexia, Babinski) + motoneurona inferior (atrofia, debilidad flácida, fasciculaciones linguales/extremidades), respetando clásicamente la sensibilidad, los músculos extraoculares y los esfínteres (núcleo de Onuf).

**Descarte de distractores:**
- **A):** Guillain-Barré/CIDP presenta arreflexia (solo motoneurona inferior/periférica) y síntomas sensitivos, nunca Babinski ni espasticidad.
- **B):** La miastenia gravis tiene reflejos normales, sin atrofia muscular marcada, sin fasciculaciones y SÍ afecta músculos extraoculares (ptosis/diplopía).
- **C):** La deficiencia de B12 (degeneración combinada subaguda) compromete profundamente los cordones posteriores (pérdida sensitiva vibratoria/propioceptiva y Romberg +).

### enarm_voltres_c028_r2 (tratamiento · media)

**¿Cuál es la causa más frecuente de muerte en la ELA y qué fármaco antiglutamatérgico (junto con ventilación no invasiva BiPAP y gastrostomía oportuna) ha demostrado prolongar modestamente la supervivencia?**

- **A)** Infarto agudo de miocardio — aspirina y atorvastatina.
- ✅ **B)** Insuficiencia respiratoria restrictiva por debilidad diafragmática (y neumonía aspirativa) — RILUZOL (inhibidor presináptico de la liberación de glutamato; también edaravone) + manejo multidisciplinario con VMNI (BiPAP) temprana y gastrostomía (PEG) antes de que la CVF caiga <50 %.
- **C)** Falla renal terminal — hemodiálisis crónica.
- **D)** Hemorragia cerebral — nimodipino oral.

**Explicación:** La falla ventilatoria neuromuscular progresiva es la causa principal de mortalidad en ELA (mediana de sobrevida 3-5 años). El riluzol (50 mg c/12 h, reduce excitotoxicidad por glutamato) y la ventilación mecánica no invasiva (BiPAP) son las intervenciones mejor demostradas para prolongar la supervivencia y calidad de vida.

**Descarte de distractores:**
- **A):** La muerte en ELA se debe a falla ventilatoria neuromuscular progresiva o aspiración, no a cardiopatía isquémica.
- **C):** La ELA afecta exclusivamente motoneuronas del SNC sin producir falla renal terminal.
- **D):** La ELA no provoca hemorragia intracraneal ni se trata con nimodipino.

### enarm_voltres_c028_r3 (diagnostico · media)

**¿Por qué es obligatorio realizar una Resonancia Magnética de columna cervical antes de confirmar el diagnóstico definitivo de ELA?**

- **A)** Para confirmar presencia de placas de esclerosis múltiple en el lóbulo occipital.
- ✅ **B)** Para descartar un simulador tratable quirúrgicamente: la MIELOPATÍA CERVICAL ESPONDILÓTICA (compresión medular cervical que produce signos de motoneurona inferior en brazos por compresión radicular y motoneurona superior en piernas por compresión medular, pero SIN fasciculaciones linguales/bulbares).
- **C)** Porque la RM cervical siempre muestra atrofia aislada del cerebelo en ELA.
- **D)** Para medir los niveles de glutamato en LCR.

**Explicación:** La mielopatía cervical compresiva (estenosis cervical severa) imita la combinación de motoneurona inferior en brazos + motoneurona superior en piernas; la RM cervical descarta compresión estructural operable (además en la mielopatía cervical no hay compromiso bulbar/lingual).

**Descarte de distractores:**
- **A):** Las placas occipitales no explican el cuadro motor puro combinado.
- **C):** La ELA no cursa con atrofia cerebelosa característica.
- **D):** La RM es un estudio anatómico que no mide concentraciones bioquímicas de glutamato.

## 29. enarm_voltres_c029 — Hematología · Anemias Hemolíticas Congénitas (Drepanocitosis, Esferocitosis Hereditaria y Déficit de G6PD)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS / Guías ASH Anemia de Células Falciformes y Anemias Hemolíticas · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Se presentan tres pacientes jóvenes con anemia regenerativa (reticulocitos altos >3 %, DHL elevada, bilirrubina indirecta elevada y haptoglobina sérica disminuida/indetectable). Paciente A (varón de 19 años con paludismo tratado hace 3 días con primaquina): presenta orina oscura (hemoglobinuria), caída súbita de Hb y frotis con cuerpos de Heinz y células mordidas ('bite cells'). Paciente B (niño de 8 años con esplenomegalia, litiasis biliar pigmentaria precoz y antecedente paterno de esplenectomía): presenta microesferocitos, CHCM elevada (>36 g/dL), Coombs directo negativo y prueba de fragilidad osmótica / EMA positiva. Paciente C (adolescente con HbSS): ingresa con fiebre, dolor torácico, hipoxemia e infiltrado pulmonar nuevo.

### enarm_voltres_c029_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico exacto de los Pacientes A y B respectivamente?**

- **A)** Paciente A: Talasemia mayor; Paciente B: Anemia hemolítica autoinmune por IgG.
- **B)** Paciente A: Anemia ferropénica; Paciente B: Mielofibrosis.
- ✅ **C)** Paciente A: Deficiencia de GLUCOSA-6-FOSFATO DESHIDROGENASA [G6PD] (herencia recesiva ligada al X -> crisis hemolítica intravascular aguda ante estrés oxidativo por primaquina, sulfonamidas, dapsona, nitrofurantoína, habas [favismo] o infecciones; medir actividad enzimática 2-3 meses DESPUÉS de la crisis porque los reticulocitos nuevos tienen niveles falsamente normales); Paciente B: ESFEROCITOSIS HEREDITARIA (autosómica dominante, defecto de espectrina/ankirina -> CHCM alta, Coombs negativo, tratamiento definitivo en formas moderadas-graves: esplenectomía tras vacunar encapsulados).
- **D)** Paciente A: Esferocitosis hereditaria; Paciente B: Deficiencia de G6PD.

**Explicación:** Claves hematológicas infalibles: 1) G6PD (ligada a X): desencadenante oxidativo (primaquina, TMP-SMX, dapsona, habas, infección) + cuerpos de Heinz + células mordidas; 2) Esferocitosis hereditaria (AD): esferocitos + CHCM ALTA (>36) + Coombs NEGATIVO (lo diferencia de anemia hemolítica autoinmune, que tiene Coombs POSITIVO) + litiasis biliar temprana + esplenomegalia.

**Descarte de distractores:**
- **A):** La anemia hemolítica autoinmune también tiene esferocitos, pero el Coombs directo es POSITIVO (aquí el Paciente B es Coombs negativo con historia familiar AD).
- **B):** Ambas tienen reticulocitos altos y haptoglobina baja (hemólisis), descartando ferropenia.
- **D):** Invierte exactamente ambos cuadros.

### enarm_voltres_c029_r2 (complicacion · media)

**En el Paciente C (Anemia de Células Falciformes / Drepanocitosis HbSS: sustitución de glutamato por valina en posición 6 de la cadena beta-globina), ¿cómo se denomina la complicación aguda con fiebre, dolor torácico, hipoxemia e infiltrado pulmonar nuevo (CAUSA #1 DE MUERTE en adultos con drepanocitosis) y cuál es su manejo urgente?**

- ✅ **A)** Síndrome Torácico Agudo (vasooclusión pulmonar + infección/embolia grasa) — manejo urgente: oxígeno suplementario, hidratación cuidadosa, analgesia opioide adecuada, antibióticos IV empíricos cubriendo neumococo y atípicos (ceftriaxona + azitromicina) y TRANSFUSIÓN simple o EXANGUINOTRANSFUSIÓN (meta bajar HbS <30 %); prevención crónica de crisis: HIDROXIUREA (aumenta HbF).
- **B)** Crisis aplásica por Parvovirus B19 — caracterizada por reticulocitos muy elevados.
- **C)** Secuestro esplénico agudo — típico en adultos mayores de 40 años.
- **D)** Embolia pulmonar benigna — tratar únicamente con aspirina oral.

**Explicación:** El Síndrome Torácico Agudo es la emergencia más mortal de la drepanocitosis (fiebre + dolor torácico + hipoxemia + infiltrado radiológico nuevo). Requiere soporte agresivo (O2, líquidos cautelosos, analgesia, antibióticos antineumococo/atípicos y transfusión/recambio eritrocitario para llevar HbS <30 %). A largo plazo la HIDROXIUREA induce Hemoglobina Fetal (HbF) reduciendo drásticamente crisis vasooclusivas y mortalidad.

**Descarte de distractores:**
- **B):** La crisis aplásica por Parvovirus B19 produce caída abrupta de Hb con RETICULOCITOPENIA extrema (<1 %), no infiltrado pulmonar.
- **C):** El secuestro esplénico agudo ocurre en niños pequeños (<5 años), pues los adultos con HbSS sufren autoesplenectomía por infartos repetidos (cuerpos de Howell-Jolly -> riesgo de sepsis por encapsulados y osteomielitis por Salmonella).
- **D):** Es una emergencia hospitalaria de alta mortalidad, nunca manejo con aspirina.

### enarm_voltres_c029_r3 (diagnostico · media)

**¿Qué patógeno bacteriano es el agente clásicamente asociado a OSTEOMIELITIS en pacientes con Anemia de Células Falciformes (HbSS) —aunque S. aureus sigue siendo muy frecuente— y qué hallazgo en el frotis periférico confirma la autoesplenectomía funcional?**

- **A)** Pseudomonas aeruginosa — cuerpos de Auer.
- ✅ **B)** Salmonella spp. (por microinfartos intestinales y asplenia funcional) — CUERPOS DE HOWELL-JOLLY (remanentes nucleares basofílicos dentro de los eritrocitos que un bazo sano normalmente depuraría).
- **C)** Borrelia burgdorferi — neutrófilos hipersegmentados.
- **D)** Streptococcus viridans — células en diana exclusivamente.

**Explicación:** En drepanocitosis, S. aureus y Salmonella spp. son los dos grandes agentes de osteomielitis (siendo Salmonella la asociación clásica de examen), por lo que el esquema empírico cubre ambos (ej. vancomicina + ceftriaxona). Los cuerpos de Howell-Jolly en sangre periférica son el sello de hipoesplenismo/asplenia.

**Descarte de distractores:**
- **A):** Los cuerpos de Auer son propios de mieloblastos en LMA y Pseudomonas se asocia a herida punzante a través de tenis.
- **C):** Los neutrófilos hipersegmentados pertenecen a anemia megaloblástica.
- **D):** Los cuerpos de Howell-Jolly, no las células en diana aisladas, confirman ausencia de función esplénica.

## 30. enarm_voltres_c030 — Hematología / Reumatología · Síndrome Antifosfolípido (SAF) y Coagulación Intravascular Diseminada (CID)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-665-13 Diagnóstico y Tratamiento del Síndrome Antifosfolípido / ISTH CID · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Femenina de 31 años acude por antecedente de dos pérdidas fetales inexplicadas en el segundo trimestre (16 y 19 SDG) y un episodio reciente de trombosis venosa profunda (TVP) en pierna derecha sin factores provocadores. Exploración: livedo reticularis en muslos. Laboratorios basales: plaquetas 112,000/mm3, TP normal, TTPa paradójicamente PROLONGADO (54 s) que NO CORRIGE al mezclarlo 1:1 con plasma normal (presencia de inhibidor / anticoagulante lúpico). Anticardiolipina IgG y anti-beta-2-glucoproteína I positivos (confirmados nuevamente 12 semanas después).

### enarm_voltres_c030_r1 (diagnostico · media)

**¿Qué explica la paradoja del TTPa prolongado in vitro que NO corrige con plasma normal en una paciente con TROMBOSIS clínica in vivo (Síndrome Antifosfolípido — criterios de Sapporo/ACR-EULAR)?**

- **A)** Hemofilia A adquirida con sangrado masivo.
- ✅ **B)** El ANTICOAGULANTE LÚPICO es un autoanticuerpo antifosfolípido que interfiere con los fosfolípidos del reactivo de laboratorio prolongando el TTPa in vitro (por ser un inhibidor, NO corrige en la prueba de mezclas), pero IN VIVO activa endotelio y plaquetas causando un estado PROTOMBÓTICO grave (TVP/TEP, EVC en jóvenes y morbilidad obstétrica); exige confirmación serológica en >=2 ocasiones separadas por >=12 SEMANAS.
- **C)** Deficiencia congénita de factor XII que produce hemorragias graves.
- **D)** Sobredosis inadvertida de warfarina.

**Explicación:** El SAF requiere >=1 criterio clínico (trombosis arterial/venosa o morbilidad obstétrica: >=1 muerte fetal >=10 SDG, parto prematuro <34 SDG por preeclampsia/insuficiencia placentaria, o >=3 abortos consecutivos <10 SDG) + >=1 criterio de laboratorio (anticoagulante lúpico, anticardiolipina o anti-beta2-GPI) confirmado en 2 mediciones separadas por >=12 semanas (y recordar falso positivo frecuente de VDRL en sífilis).

**Descarte de distractores:**
- **A):** La hemofilia adquirida (inhibidor anti-Factor VIII) causa hemorragias graves cutáneas/musculares, no trombosis venosa ni pérdidas fetales.
- **C):** La deficiencia de factor XII prolonga el TTPa (corrigiendo con plasma normal) y es clínicamente asintomática sin trombosis ni sangrado.
- **D):** La warfarina prolonga principalmente el TP/INR y corrige al mezclar con plasma normal.

### enarm_voltres_c030_r2 (tratamiento · dificil)

**¿Cuál es el anticoagulante de PRIMERA ELECCIÓN para prevención secundaria tras trombosis en SAF (especialmente en pacientes de alto riesgo / triple positivo) y cuál es el esquema obligatorio durante un FUTURO EMBARAZO?**

- **A)** Rivaroxabán o apixabán en todos los pacientes con SAF triple positivo por ser superiores a warfarina.
- ✅ **B)** Fuera del embarazo (SAF trombótico): Antagonista de la Vitamina K (WARFARINA meta INR 2.0-3.0; los ACOD como rivaroxabán están CONTRAINDICADOS en SAF triple positivo/arterial por mayor tasa de trombosis recurrente en ensayos TRAPS/ASTRO-APS); Durante el EMBARAZO: suspender warfarina (teratogénica) y administrar HEPARINA DE BAJO PESO MOLECULAR (enoxaparina SC) + ÁCIDO ACETILSALICÍLICO en dosis baja (100 mg/día).
- **C)** Únicamente ácido acetilsalicílico en monoterapia de por vida tras TVP.
- **D)** Warfarina continua durante todo el primer trimestre del embarazo.

**Explicación:** Dos candados de oro ENARM en SAF: 1) Fuera del embarazo con SAF trombótico (sobre todo triple positivo o arterial), usar WARFARINA (INR 2-3), EVITAR ACOD (ensayo TRAPS demostró exceso de eventos arteriales con rivaroxabán); 2) En el EMBARAZO (SAF obstétrico o trombótico): HBPM (enoxaparina, no cruza placenta) + AAS dosis baja (100 mg/d), logrando >70-80 % de nacidos vivos.

**Descarte de distractores:**
- **A):** Los ensayos clínicos detuvieron prematuramente rivaroxabán en SAF triple positivo por exceso de EVC e infartos.
- **C):** El AAS solo es insuficiente tras un evento trombótico venoso/arterial documentado.
- **D):** La warfarina cruza la placenta y causa embriopatía warfarínica (hipoplasia nasal, condrodisplasia punctata) y hemorragia fetal.

### enarm_voltres_c030_r3 (diagnostico · facil)

**En contraste con el SAF, si un paciente en choque séptico o tras DPPNI sangra por todos los sitios de venopunción y presenta plaquetas bajas (42,000), TP y TTPa PROLONGADOS, fibrinógeno BAJO (<100 mg/dL), Dímero D muy elevado y esquistocitos en frotis, ¿cuál es el diagnóstico y el pilar terapéutico #1?**

- **A)** Púrpura trombótica trombocitopénica (PTT) — fibrinógeno normal y TP/TTPa normales.
- **B)** Enfermedad hepática crónica pura — Dímero D normal y factor VIII elevado.
- **C)** Hemofilia A congénita — plaquetas y TP normales.
- ✅ **D)** Coagulación Intravascular Diseminada (CID — coagulopatía de consumo masivo de plaquetas y factores de coagulación) — pilar #1: TRATAR INMEDIATAMENTE LA CAUSA SUBYACENTE (sepsis, DPPNI, trauma, LMA promielocítica M3) + soporte dirigido con hemoderivados si hay sangrado activo (crioprecipitado si fibrinógeno <100-150 mg/dL, plaquetas si <50k con sangrado, PFC si TP/TTPa >1.5x).

**Explicación:** La CID es el único gran trastorno que altera simultáneamente TODOS los parámetros de coagulación: plaquetas bajas, TP prolongado, TTPa prolongado, fibrinógeno bajo, Dímero D altísimo y esquistocitos. Ninguna transfusión resuelve la CID si no se corrige el detonante subyacente.

**Descarte de distractores:**
- **A):** La PTT (déficit de ADAMTS13) y el SUH producen anemia hemolítica microangiopática y plaquetopenia, pero con TP, TTPa y fibrinógeno NORMALES.
- **B):** En hepatopatía crónica el factor VIII está normal/elevado (se sintetiza en endotelio) y no hay consumo masivo agudo con esquistocitos y Dímero D explosivo.
- **C):** En la hemofilia A solo se prolonga el TTPa.

## 31. enarm_voltres_c031 — Cirugía Pediátrica · Atresia Esofágica y Fístula Traqueoesofágica (Asociación VACTERL)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-178-09 Diagnóstico y Tratamiento de Atresia Esofágica en el Recién Nacido · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Recién nacido de término con antecedente prenatal de polihidramnios materno presenta desde las primeras horas de vida salivación espumosa abundante y constante por la boca ('sialorrea'), seguida de episodios súbitos de tos, cianosis y ahogamiento al intentar su primera toma de leche materna. Al intentar pasar una sonda orogástrica calibre 8-10 Fr en la sala de cunero se encuentra tope firme a los 10 cm de la arcada dental. La radiografía toracoabdominal simple muestra la sonda enrollada en el bolsón esofágico superior a nivel de T3 y presencia de abundante aire en el estómago y asas intestinales.

### enarm_voltres_c031_r1 (diagnostico · facil)

**De acuerdo con la clasificación anatómica de Gross/Vogt, ¿qué variante de Atresia Esofágica corresponde a estos hallazgos radiológicos (la MÁS FRECUENTE, ~85-87 % de los casos)?**

- **A)** Tipo A (atresia esofágica pura sin fístula — abdomen completamente sin gas en radiografía).
- **B)** Tipo B (atresia esofágica con fístula traqueoesofágica proximal únicamente).
- **C)** Tipo E o en 'H' (fístula traqueoesofágica aislada sin atresia — diagnóstico tardío en lactantes con neumonías recurrentes).
- ✅ **D)** Tipo C (atresia esofágica con bolsón proximal ciego MÁS fístula traqueoesofágica DISTAL — explica el tope de la sonda enrollada arriba y el paso de aire al estómago desde la tráquea a través de la fístula inferior).

**Explicación:** La variante Tipo C (bolsón proximal ciego + fístula distal entre tráquea y esófago inferior) representa el ~85 % de todas las atresias esofágicas: el polihidramnios se debe a la incapacidad fetal de deglutir líquido amniótico, la sonda se enrolla en el bolsón superior y la fístula distal llena de aire el estómago.

**Descarte de distractores:**
- **A):** En el Tipo A (~7-8 %, atresia pura sin fístula distal) el abdomen aparece completamente radioopaco SIN aire en el estómago ni intestino.
- **B):** En el Tipo B (<1 %) la fístula es proximal y el abdomen tampoco tiene aire.
- **C):** En el Tipo E (en 'H', ~4 %) no existe atresia, por lo que la sonda pasa al estómago sin obstáculo y se presenta más tarde con tos al deglutir y neumonías de repetición.

### enarm_voltres_c031_r2 (tratamiento · media)

**Antes de llevar al recién nacido a corrección quirúrgica definitiva (cierre de fístula y anastomosis esofágica término-terminal), ¿qué maniobras preoperatorias son OBLIGATORIAS y qué estudio de imagen está CONTRAINDICADO de rutina?**

- **A)** Realizar inmediatamente un esofagograma con bario líquido por vía oral para confirmar la altura exacta.
- **B)** Mantener en decúbito prono plano y alimentar con fórmula espesada por cucharita.
- ✅ **C)** Ayuno absoluto + líquidos IV + posición semisentada (30-45°) + sonda de doble lumen (Replogle) en bolsón superior con aspiración continua suave para prevenir broncoaspiración + descartar malformaciones de la asociación VACTERL (Vertebrales, Anorrectales, Cardíacas [ecocardiograma OBLIGATORIO preoperatorio], Traqueo-Esofágicas, Renales [USG renal] y Extremidades/Limb); está CONTRAINDICADO administrar bario oral (riesgo de neumonitis química mortal).
- **D)** Colocar ventilación con bolsa-mascarilla a presiones altas durante 24 horas.

**Explicación:** La radiografía simple con sonda radiopaca enrollada confirma el diagnóstico SIN necesidad de contraste baritado (el bario aspirado causa neumonitis severa). Siempre se busca asociación VACTERL (especialmente ecocardiograma para ver arco aórtico derecho y cardiopatías antes de decidir el lado de la toracotomía).

**Descarte de distractores:**
- **A):** El contraste baritado está contraindicado por riesgo altísimo de aspiración pulmonar química.
- **B):** Alimentar oralmente a un neonato con atresia esofágica provoca aspiración inmediata y paro hipóxico.
- **D):** La ventilación con presión positiva sin control puede distender masivamente el estómago a través de la fístula distal empeorando la ventilación y causando perforación gástrica.

### enarm_voltres_c031_r3 (complicacion · media)

**¿Cuál es la complicación a largo plazo MÁS FRECUENTE tras la reparación quirúrgica exitosa de una atresia esofágica?**

- ✅ **A)** Enfermedad por reflujo gastroesofágico (ERGE) crónica y dismotilidad esofágica (junto con traqueomalacia con 'tos perruna' y estenosis de la anastomosis).
- **B)** Enfermedad celíaca secundaria.
- **C)** Hipertensión portal prehepática.
- **D)** Divertículo de Meckel adquirido.

**Explicación:** La dismotilidad del segmento esofágico distal y el acortamiento tras la anastomosis producen ERGE crónica en hasta 40-60 % de los operados (requiriendo IBP profiláctico y vigilancia de estenosis anastomótica), además de traqueomalacia por compresión prenatal.

**Descarte de distractores:**
- **B):** La enfermedad celíaca es autoinmune (HLA-DQ2/DQ8), sin relación con atresia esofágica.
- **C):** No produce trombosis portal ni hipertensión portal.
- **D):** El divertículo de Meckel es una anomalía congénita del conducto onfalomesentérico.

## 32. enarm_voltres_c032 — Cirugía Pediátrica · Hernia Diafragmática Congénita (Bochdalek) y Defectos de Pared (Onfalocele vs Gastrosquisis)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-450-11 Diagnóstico y Tratamiento de la Hernia Diafragmática Congénita / GPC Gastrosquisis y Onfalocele · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Recién nacido de término presenta al nacer dificultad respiratoria severa inmediata, cianosis refractaria, abdomen excavado ('en batea'), tórax en tonel asimétrico, ausencia de murmullo vesicular con ruidos hidroaéreos audibles en el hemitórax izquierdo y desplazamiento de los ruidos cardíacos hacia la derecha. La radiografía de tórax muestra múltiples imágenes radiolúcidas tubulares (asas intestinales) ocupando el hemitórax izquierdo con desplazamiento mediastinal contralateral.

### enarm_voltres_c032_r1 (tratamiento · facil)

**Con el diagnóstico de Hernia Diafragmática Congénita posterolateral izquierda (Hernia de Bochdalek, ~85-90 %), ¿cuál es la maniobra de reanimación INMEDIATA en sala de partos y qué maniobra está ESTRICTAMENTE CONTRAINDICADA?**

- **A)** Ventilar vigorosamente con bolsa-mascarilla a alta presión durante 10 minutos antes de intubar.
- **B)** Colocar sonda pleural izquierda pensando en neumotórax a tensión.
- ✅ **C)** INTUBACIÓN ENDOTRAQUEAL INMEDIATA (evitando presiones pico altas por barotrauma) + colocación de SONDA OROGÁSTRICA de grueso calibre con aspiración continua para descomprimir el estómago e intestinos herniados; está ESTRICTAMENTE CONTRAINDICADA la ventilación con BOLSA Y MASCARILLA porque insufla aire al intestino intratorácico colapsando aún más el pulmón y agravando la hipoplasia/hipertensión pulmonar.
- **D)** Pasar de inmediato a quirófano en los primeros 30 minutos de vida sin estabilización previa.

**Explicación:** Candado clásico de neonatología y cirugía pediátrica: ante sospecha prenatal o clínica de hernia diafragmática congénita (abdomen excavado + ruidos intestinales en tórax), NUNCA ventilar con bolsa-mascarilla -> intubar inmediatamente y colocar sonda orogástrica. La cirugía NO es una emergencia de sala de partos; primero se estabilizan la hipertensión pulmonar persistente y la oxigenación en UCIN durante 24-72+ horas.

**Descarte de distractores:**
- **A):** La bolsa-mascarilla distiende de gas las asas intestinales herniadas dentro del tórax causando compresión mediastinal fatal.
- **B):** Insertar un tubo de tórax perforaría las asas intestinales herniadas en el hemitórax izquierdo.
- **D):** La reparación quirúrgica temprana en un neonato inestable con hipertensión pulmonar severa incrementa dramáticamente la mortalidad.

### enarm_voltres_c032_r2 (fisiopatologia · media)

**¿Cuál es el principal factor determinante de la mortalidad y el pronóstico en un recién nacido con Hernia Diafragmática Congénita de Bochdalek?**

- ✅ **A)** El grado de HIPOPLASIA PULMONAR bilateral y de HIPERTENSIÓN PULMONAR PERSISTENTE del recién nacido (secundarias a la compresión intrauterina del parénquima y lecho vascular pulmonar).
- **B)** La obstrucción intestinal mecánica simple.
- **C)** El riesgo de infección de herida quirúrgica.
- **D)** La presencia de reflujo gastroesofágico tardío.

**Explicación:** La hernia en sí se repara quirúrgicamente de forma relativamente directa, pero la mortalidad (~20-40 %) depende del grado de hipoplasia pulmonar e hipertensión pulmonar persistente secundaria (pudiendo requerir óxido nítrico inhalado, ventilación de alta frecuencia o ECMO).

**Descarte de distractores:**
- **B):** El problema mortal crítico es cardiorrespiratorio (hipoplasia/HTP), no obstructivo intestinal.
- **C):** Las infecciones de herida no son el determinante primario de mortalidad neonatal en Bochdalek.
- **D):** El ERGE es una secuela tardía manejable en sobrevivientes.

### enarm_voltres_c032_r3 (diagnostico · facil)

**Respecto a los defectos congénitos de la pared abdominal anterior, ¿qué diferencia clave distingue a la GASTROSQUISIS frente al ONFALOCELE?**

- **A)** Gastrosquisis: defecto en la línea media cubierto por membrana peritoneal con alta asociación a trisomías 13, 18 y 21; Onfalocele: defecto lateral sin membrana.
- **B)** Ambos presentan el mismo 50 % de asociación a cardiopatías y anomalías cromosómicas.
- ✅ **C)** Gastrosquisis: defecto PARAUMBILICAL DERECHO pequeño (<4 cm) SIN saco/membrana protectora (intestino flotando libre en líquido amniótico, asociado a madres muy jóvenes <20 años y tabaquismo/vasoconstrictores, RARA vez asociado a cromosomopatías); Onfalocele: defecto en LÍNEA MEDIA (a través del cordón umbilical) CUBIERTO por saco amnioperitoneal, con ALTÍSIMA asociación (>50-70 %) a anomalías cromosómicas (trisomías 13, 18, 21), cardiopatías y síndrome de Beckwith-Wiedemann.
- **D)** El onfalocele nunca contiene hígado y no requiere estudio genético ni ecocardiograma.

**Explicación:** Comparación dorada ENARM: Gastrosquisis = derecha del ombligo, SIN saco (riesgo de pérdida hídrica/hipotermia/atresia intestinal -> cubrir con bolsa estéril/silo y reponer líquidos IV), madre joven, raramente síndromes genéticos. Onfalocele = línea media, CON saco (cordón inserto en el ápice del saco), puede incluir hígado, >50 % anomalías cromosómicas/cardíacas (estudiar cariotipo y ecocardiograma).

**Descarte de distractores:**
- **A):** Invierte exactamente las definiciones anatómicas y genéticas de gastrosquisis y onfalocele.
- **B):** La gastrosquisis tiene baja asociación a cromosomopatías (<5 %) a diferencia del onfalocele (>50 %).
- **D):** El onfalocele gigante frecuentemente contiene hígado y exige siempre búsqueda de malformaciones asociadas y cariotipo.

## 33. enarm_voltres_c033 — Cirugía Pediátrica · Enfermedad de Hirschsprung (Megacolon Agangliónico Congénito)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-666-13 Diagnóstico y Tratamiento de la Enfermedad de Hirschsprung en la Edad Pediátrica · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Recién nacido masculino de término con síndrome de Down (trisomía 21) de 4 días de vida acude por ausencia de evacuación de meconio desde el nacimiento (>48 horas), distensión abdominal progresiva y vómitos biliosos verdosos. Al realizar la exploración rectal con el dedo meñique enguantado se palpa una ámpula rectal estrecha y vacía, y al retirar el dedo se produce una salida explosiva de gas y heces líquidas fétidas ('signo del chorro' o signo de la explosión).

### enarm_voltres_c033_r1 (fisiopatologia · facil)

**¿Cuál es el mecanismo embriológico y el defecto histopatológico de la Enfermedad de Hirschsprung (fuertemente asociada a Síndrome de Down y mutaciones del protooncogén RET)?**

- **A)** Hipertrofia muscular congénita de la válvula ileocecal.
- ✅ **B)** Falla en la migración cráneo-caudal de las células de la cresta neural hacia el intestino distal -> AUSENCIA DE CÉLULAS GANGLIONARES en los plexos submucoso de Meissner y mientérico de Auerbach del segmento distal afectado (siempre incluye el recto-sigmoides en ~75-80 %; ese segmento agangliónico permanece espástico/estrecho mientras el colon sano proximal se dilata secundariamente).
- **C)** Obstrucción por meconio espeso por mutación CFTR exclusivamente.
- **D)** Atresia vascular isquémica del colon transverso.

**Explicación:** La ausencia de células ganglionares (aganglionosis) impide la relajación peristáltica del segmento distal (rectosigmoides #1), provocando obstrucción funcional y megacolon proximal sano. El retraso en la expulsión de meconio >48 horas en un recién nacido de término obliga SIEMPRE a descartar Hirschsprung (y fibrosis quística / íleo meconial).

**Descarte de distractores:**
- **A):** No es un problema de la válvula ileocecal.
- **C):** La mutación CFTR causa íleo meconial en fibrosis quística, pero no aganglionosis ni signo explosivo típico de Hirschsprung con trisomía 21.
- **D):** Las atresias intestinales son isquémicas sin relación con células de la cresta neural ni signo del chorro.

### enarm_voltres_c033_r2 (estandar_oro · media)

**Además del enema baritado con contraste hidrosoluble sin preparación previa (que muestra la zona de transición entre el recto estrecho y el colon dilatado proximal) y la manometría anorrectal (ausencia del reflejo inhibitorio rectoanal), ¿cuál es el estudio ESTÁNDAR DE ORO definitivo confirmatorio?**

- **A)** Radiografía simple de abdomen en bipedestación únicamente.
- **B)** Colonoscopía total con toma de cultivo fecal.
- **C)** Ultrasonido Doppler mesentérico.
- ✅ **D)** BIOPSIA RECTAL POR SUCCIÓN (o espesor total, tomada >1.5-2 cm arriba de la línea dentada) demostrando AUSENCIA de células ganglionares e hipertrofia de fibras nerviosas colinérgicas (tinción positiva para acetilcolinesterasa / ausencia de calretinina).

**Explicación:** Aunque el enema contrastado (sin preparación para no borrar la zona de transición) y la manometría orientan fuertemente, la BIOPSIA RECTAL es el único estándar de oro diagnóstico antes de realizar el descenso quirúrgico definitivo (procedimientos de Soave, Swenson o Duhamel).

**Descarte de distractores:**
- **A):** La placa simple solo muestra distensión de asas con niveles hidroaéreos inespecíficos.
- **B):** La colonoscopía no obtiene submucosa/muscular adecuada y conlleva alto riesgo de perforación en el neonato.
- **C):** El Doppler mesentérico evalúa malrotación/vólvulo, no aganglionosis.

### enarm_voltres_c033_r3 (complicacion · dificil)

**¿Cuál es la complicación MÁS GRAVE y principal causa de mortalidad en la Enfermedad de Hirschsprung (tanto antes como después de la cirugía), manifestada por fiebre alta, distensión abdominal rápida, diarrea explosiva fétida/sanguinolenta y choque séptico?**

- **A)** Estenosis pilórica secundaria.
- **B)** Síndrome nefrótico congénito.
- ✅ **C)** Enterocolitis asociada a Hirschsprung (megacolon tóxico) — requiere descompresión rectal inmediata mediante irrigaciones rectales suaves con solución salina tibia, ayuno, reanimación IV y antibióticos IV de amplio espectro (incluyendo cobertura anaerobia con metronidazol).
- **D)** Hernia inguinal incarcerada.

**Explicación:** La enterocolitis de Hirschsprung por estasis fecal, sobrecrecimiento bacteriano y translocación transmural (Clostridioides/anaerobios/Gram negativos) puede llevar rápidamente a perforación y muerte; el manejo urgente combina irrigaciones rectales descompresivas + metronidazol + cefalosporina/piperacilina-tazobactam IV y reposición hídrica.

**Descarte de distractores:**
- **A):** No tiene relación con estenosis pilórica.
- **B):** No causa síndrome nefrótico.
- **D):** La hernia inguinal no explica fiebre séptica ni diarrea explosiva sanguinolenta.

## 34. enarm_voltres_c034 — Cirugía Pediátrica · Malrotación con Vólvulo de Intestino Medio y Divertículo de Meckel

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS / Cirugía Pediátrica: Malrotación Intestinal con Vólvulo y Divertículo de Meckel · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Neonato masculino de 12 días de vida previamente sano acude a urgencias por inicio súbito hace 6 horas de vómitos intensos de color VERDE OSCURO (biliosos), llanto inconsolable con encogimiento de piernas, taquicardia (FC 176 lpm) y abdomen discretamente distendido y doloroso. La radiografía simple de abdomen muestra escaso gas distal con signo de 'doble burbuja' parcial.

### enarm_voltres_c034_r1 (estudio_inicial · media)

**Bajo la regla de oro de cirugía pediátrica de que todo vómito bilioso en un neonato es MALROTACIÓN INTESTINAL CON VÓLVULO DE INTESTINO MEDIO hasta demostrar lo contrario, ¿cuál es el estudio diagnóstico de elección si está estable (y qué conducta se toma si ya hay peritonitis/inestabilidad)?**

- **A)** Endoscopía digestiva alta en 48 horas.
- **B)** Colon por enema con bario exclusivamente.
- **C)** Observación en casa con fórmula antirreflujo.
- ✅ **D)** Serie esofagogastroduodenal (tránsito digestivo superior con contraste hidrosoluble) DE URGENCIA (estándar de oro: demuestra unión duodenoyeyunal [ligamento de Treitz] desplazada a la derecha y signo del 'SACACORCHOS' o 'pico de ave'; si el paciente ya presenta choque, hematoquecia o peritonitis -> LAPAROTOMÍA DE EMERGENCIA inmediata sin perder tiempo en imagen para realizar procedimiento de LADD y evitar necrosis intestinal total).

**Explicación:** El vólvulo de intestino medio tuerce la arteria mesentérica superior pudiendo necrosar todo el intestino delgado en cuestión de horas ('síndrome de intestino corto'). En el neonato estable el estudio urgente es la serie gastroduodenal superior ('signo del sacacorchos'); en el inestable se pasa directo a quirófano (procedimiento de Ladd: destorsión antihoraria, sección de bandas de Ladd, ensanchamiento del mesenterio y apendicectomía incidental).

**Descarte de distractores:**
- **A):** Esperar 48 horas garantiza gangrena masiva irreversible de todo el intestino medio.
- **B):** El colon por enema puede ser normal en hasta 20 % de las malrotaciones y no visualiza el duodeno ni el vólvulo.
- **C):** Jamás se egresa a un neonato con vómito bilioso verde.

### enarm_voltres_c034_r2 (diagnostico · facil)

**En otro escenario clásico de cirugía pediátrica: un preescolar de 2 años sano acude por hematoquecia abundante (sangre rojo vino / grosella oscura) completamente INDOLORA con caída de hemoglobina a 8.0 g/dL, sin fiebre ni diarrea infecciosa. ¿Cuál es el diagnóstico más probable y su 'Regla de los 2s'?**

- **A)** Invaginación intestinal — dolor cólico extremo en crisis con masa en salchicha.
- **B)** Estenosis hipertrófica del píloro — vómito en proyectil NO bilioso.
- ✅ **C)** Divertículo de Meckel (remanente embriológico del conducto onfalomesentérico/vitelino — anomalía congénita gastrointestinal más frecuente) — Regla de los 2s: 2 % de la población, a ~2 pies (60 cm) de la válvula ileocecal, ~2 pulgadas de longitud, 2 tipos de tejido ectópico (GÁSTRICO #1 productor de ácido que ulcera el íleon adyacente y pancreático), suele manifestarse antes de los 2 años y relación 2:1 varones.
- **D)** Atresia duodenal — asociada a trisomía 21 con signo de doble burbuja al nacimiento.

**Explicación:** Sangrado digestivo bajo abundante e INDOLORO en un niño menor de 2-5 años es Divertículo de Meckel hasta demostrar lo contrario (la mucosa gástrica ectópica secreta HCl que ulcera la mucosa ileal vecina desprotegida).

**Descarte de distractores:**
- **A):** La invaginación intestinal (6-24 meses) se caracteriza por crisis de dolor abdominal cólico paroxístico severo con letargo entre episodios, no sangrado indoloro puro.
- **B):** La EHP ocurre a las 3-6 semanas con vómito lácteo no bilioso y alcalosis hipoclorémica.
- **D):** La atresia duodenal se manifiesta desde el primer día de vida con vómitos biliosos y doble burbuja sin gas distal.

### enarm_voltres_c034_r3 (estudio_inicial · media)

**¿Cuál es el estudio de imagen de PRIMERA ELECCIÓN para confirmar un Divertículo de Meckel sangrante con mucosa gástrica ectópica en un niño hemodinámicamente estable?**

- ✅ **A)** Gammagrama de Meckel con Pertecnetato de Tecnecio-99m (Tc-99m) — el isótopo es captado selectivamente por las células mucosas de la mucosa gástrica ectópica en el divertículo (sensibilidad ~85-90 %, mejorada con ranitidina/famotidina previa); tratamiento definitivo: resección quirúrgica.
- **B)** Colonoscopía diagnóstica de rutina.
- **C)** Radiografía simple de abdomen.
- **D)** Prueba de sangre oculta en heces exclusivamente.

**Explicación:** El gammagrama con Tc-99m pertecnetato ('Meckel scan') es no invasivo, rápido y específico porque el tecnecio se acumula en las células mucosas gástricas ectópicas del divertículo ileal. El tratamiento definitivo es la diverticulectomía o resección ileal segmentaria.

**Descarte de distractores:**
- **B):** La colonoscopía solo evalúa el colon y rara vez alcanza 60 cm proximales en el íleon.
- **C):** La radiografía simple de abdomen no detecta el divertículo de Meckel.
- **D):** El niño ya tiene hematoquecia macroscópica franca; el estudio debe localizar la causa.

## 35. enarm_voltres_c035 — Neonatología / Cirugía Pediátrica · Enterocolitis Necrosante (ECN — Estadios de Bell)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS-123-08 Diagnóstico y Tratamiento de la Enterocolitis Necrosante del Recién Nacido · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Recién nacido pretérmino de 30 semanas de gestación (peso 1,250 g), alimentado con fórmula láctea artificial por ausencia de leche materna, desarrolla al día 11 de vida letargia, episodios de apnea, inestabilidad térmica, intolerancia a las tomas con residuos gástricos biliosos, distensión abdominal con eritema en la pared y evacuaciones con sangre macroscópica. Laboratorios: plaquetas 78,000/mm3, acidosis metabólica leve. La radiografía abdominal muestra asas dilatadas fijas y presencia de burbujas de gas dentro de la pared intestinal (neumatosis intestinal), SIN aire libre subdiafragmático.

### enarm_voltres_c035_r1 (diagnostico · facil)

**¿Cuál es el principal factor de riesgo para Enterocolitis Necrosante (ECN), el hallazgo radiográfico PATOGNOMÓNICO descrito y el estadio de Bell que confirma la enfermedad (Estadio II)?**

- **A)** Factor de riesgo #1: postmadurez >42 SDG — hallazgo patognomónico: signo de la doble burbuja.
- **B)** Factor de riesgo #1: lactancia materna exclusiva — estadio I de Bell.
- ✅ **C)** Factor de riesgo #1: PREMATUREZ (junto con alimentación enteral con fórmula artificial; la LECHE MATERNA es el factor PROTECTOR #1 demostrado) — hallazgo radiográfico patognomónico: NEUMATOSIS INTESTINAL (gas submucoso/subseroso producido por fermentación bacteriana en la pared necrótica, que define Estadio II de Bell; gas en vena porta = IIB; NEUMOPERITONEO = Estadio IIIB).
- **D)** Factor de riesgo #1: cesárea electiva a las 39 SDG — hallazgo: calcificaciones hepáticas.

**Explicación:** La prematurez (<32 SDG / <1,500 g) y la alimentación con fórmula (vs leche materna humana, que contiene IgA secretora, oligosacáridos y factores de crecimiento protectores) son los factores clave de ECN. En la clasificación de Bell: Estadio I (sospecha, placa inespecífica), Estadio II (confirmada: NEUMATOSIS INTESTINAL +/- gas en vena porta), Estadio III (avanzada: choque/CID [IIIA] o PERFORACIÓN/NEUMOPERITONEO [IIIB]).

**Descarte de distractores:**
- **A):** La ECN es la emergencia gastrointestinal más frecuente de los PREMATUROS, no de postérmino, y la doble burbuja corresponde a atresia duodenal.
- **B):** La leche materna es precisamente la medida preventiva más potente contra la ECN.
- **D):** No es típica del neonato de término sano por cesárea.

### enarm_voltres_c035_r2 (tratamiento · media)

**En este recién nacido con ECN confirmada Estadio IIA/IIB (neumatosis intestinal SIN neumoperitoneo ni deterioro refractario), ¿cuál es el manejo médico inicial de primera elección?**

- **A)** Continuar fórmula diluida por sonda para evitar hipoglucemia y dar amoxicilina oral.
- **B)** Laparotomía exploradora inmediata en el 100 % de los Estadios I y II.
- **C)** Indometacina IV profiláctica para mejorar perfusión intestinal.
- ✅ **D)** AYUNO ABSOLUTO (reposo intestinal por 7-14 días) + descompresión gástrica con sonda orogástrica abierta + nutrición parenteral total (NPT) y reanimación hidroelectrolítica + ANTIBIÓTICOS IV de amplio espectro (ej. ampicilina + gentamicina + cobertura anaerobia con METRONIDAZOL o clindamicina) + radiografías seriadas cada 6-8 horas vigilando perforación.

**Explicación:** El manejo conservador médico agresivo (reposo intestinal + descompresión SNG + NPT + antibióticos IV de amplio espectro incluyendo anaerobios + radiografías seriadas con rayo horizontal/decúbito lateral izquierdo) resuelve exitosamente ~70 % de los casos de ECN Estadio II.

**Descarte de distractores:**
- **A):** Mantener alimentación enteral durante ECN activa precipita necrosis transmural y perforación.
- **B):** La cirugía se reserva para perforación confirmada o fracaso médico.
- **C):** Los AINE (indometacina) causan vasoconstricción mesentérica y son factor de riesgo de ECN/perforación intestinal.

### enarm_voltres_c035_r3 (tratamiento · facil)

**¿Cuál es la ÚNICA indicación ABSOLUTA de intervención quirúrgica urgente (laparotomía con resección de intestino necrótico o drenaje peritoneal primario en <1,000 g inestables) en la Enterocolitis Necrosante?**

- **A)** Presencia de residuo gástrico aislado.
- ✅ **B)** NEUMOPERITONEO en la radiografía abdominal (signo de perforación intestinal libre — Estadio IIIB de Bell; indicaciones relativas: deterioro clínico progresivo refractario a manejo médico, eritema/celulitis de pared abdominal, asa fija persistente o masa palpable).
- **C)** Presencia aislada de sangre oculta en heces (guayaco positivo).
- **D)** Edad gestacional de 30 semanas al diagnóstico.

**Explicación:** El neumoperitoneo (aire libre intraperitoneal visible en placa en decúbito lateral izquierdo o signo del balón de fútbol americano en supino) es la indicación quirúrgica absoluta clásica de ECN (Estadio IIIB).

**Descarte de distractores:**
- **A):** Un residuo gástrico aislado corresponde a Estadio I (sospecha) de manejo médico.
- **C):** La sangre oculta en heces corresponde a Estadio I (sospecha).
- **D):** La prematurez por sí sola no indica cirugía sin perforación ni necrosis transmural refractaria.

## 36. enarm_voltres_c036 — Nefrología Pediátrica · Síndrome Nefrótico Idiopático (Enfermedad de Cambios Mínimos)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-274-10 Diagnóstico y Tratamiento del Síndrome Nefrótico Primario en Niños / KDIGO · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Preescolar masculino de 4 años previamente sano acude por edema palpebral matutino que progresó en 10 días a edema escrotal, ascitis moderada y edema maleolar blando con fóvea (anasarca) tras un catarro viral leve. TA 92/58 mmHg (normal para edad). Laboratorios: albúmina sérica 1.8 g/dL, colesterol total 365 mg/dL, creatinina 0.4 mg/dL, complemento sérico C3 y C4 NORMALES. Examen de orina: proteínas 4+ (relación proteína/creatinina urinaria >2 mg/mg o >40 mg/m2/h), sin hematuria macroscópica ni cilindros hemáticos.

### enarm_voltres_c036_r1 (tratamiento · facil)

**Por tratarse de un niño de 1 a 10 años con Síndrome Nefrótico típico puro (sin hipertensión, sin hematuria macroscópica, con creatinina y C3 normales), ¿cuál es la estirpe histológica más probable (>80-85 %) y la conducta INICIAL correcta?**

- **A)** Glomerulonefritis membranoproliferativa — realizar biopsia renal obligatoria antes de iniciar cualquier medicamento.
- **B)** Glomeruloesclerosis focal y segmentaria — iniciar ciclofosfamida IV de primera línea.
- **C)** Nefropatía membranosa — esperar remisión espontánea sin esteroides durante 6 meses.
- ✅ **D)** Enfermedad de Cambios Mínimos (borramiento difuso de podocitos en microscopía electrónica, microscopía óptica normal) — iniciar directamente prueba terapéutica con PREDNISONA oral (60 mg/m2/día o 2 mg/kg/día por 4-6 semanas seguido de esquema en días alternos) SIN requerir biopsia renal inicial.

**Explicación:** Más del 85 % de los síndromes nefróticos en preescolares corresponden a Enfermedad de Cambios Mínimos y >90 % responden completamente a corticosteroides (corticosensibles). Por ello NO se hace biopsia renal de entrada en un cuadro típico infantil; se inicia prednisona oral directamente.

**Descarte de distractores:**
- **A):** La GN membranoproliferativa cursa con síndrome nefrítico/nefrótico mixto, hipertensión y C3 bajo; la biopsia inicial en un niño típico de 4 años no está indicada.
- **B):** La GEFS es la segunda causa (causa #1 en adultos afroamericanos/adolescentes corticorresistentes), no la causa #1 de preescolares.
- **C):** La nefropatía membranosa es típica de adultos mayores, no de niños de 4 años.

### enarm_voltres_c036_r2 (estandar_oro · media)

**¿En cuál de las siguientes situaciones SÍ está formalmente indicada la BIOPSIA RENAL en un paciente pediátrico con síndrome nefrótico?**

- **A)** Cualquier recaída sensible a esteroides tras un resfriado común.
- ✅ **B)** Corticorresistencia (falta de remisión tras 4 a 8 semanas de prednisona a dosis plenas), edad <1 año (síndrome nefrótico congénito) o >10-12 años, presencia de hematuria macroscópica persistente, hipertensión arterial sostenida, falla renal no atribuible a hipovolemia o hipocomplementemia (C3 bajo).
- **C)** Presencia aislada de hipercolesterolemia >300 mg/dL.
- **D)** Edema palpebral matutino durante la primera semana de tratamiento.

**Explicación:** Los datos atípicos (edad <1 o >10-12 años, C3 bajo, HTA sostenida, hematuria franca, azoemia intrínseca) y la falla de respuesta al esteroide (corticorresistencia -> descartar GEFS) son las indicaciones clásicas de biopsia renal en nefrología pediátrica.

**Descarte de distractores:**
- **A):** Las recaídas desencadenadas por infecciones virales que responden de nuevo a prednisona son muy frecuentes en cambios mínimos y no indican biopsia.
- **C):** La hipercolesterolemia es un componente fisiopatológico universal de todo síndrome nefrótico.
- **D):** La respuesta clínica (diuresis y negativización de proteinuria) suele ocurrir entre la 1a y 3a semana de prednisona.

### enarm_voltres_c036_r3 (prevencion · media)

**Durante el tratamiento con dosis altas de prednisona en este niño con síndrome nefrótico, ¿qué tipo de vacunas están CONTRAINDICADAS temporalmente y qué vacuna inactivada es altamente prioritaria por el riesgo de peritonitis primaria?**

- **A)** Están contraindicadas las vacunas inactivadas; aplicar triple viral (SRP) y varicela de inmediato.
- **B)** No existe ninguna contraindicación vacunal durante prednisona a 2 mg/kg/día.
- ✅ **C)** Están CONTRAINDICADAS las vacunas de VIRUS VIVOS ATENUADOS (SRP, varicela, rotavirus, BCG) mientras reciba prednisona >=2 mg/kg/día (o >=20 mg/día) por >=14 días; son prioritarias las vacunas INACTIVADAS, especialmente ANTINEUMOCÓCICA (conjugada PCV + polisacárida PPSV23) e influenza anual (por pérdida urinaria de IgG y factor B que predispone a peritonitis por Streptococcus pneumoniae).
- **D)** Suspender permanentemente todo el esquema de vacunación infantil.

**Explicación:** La inmunosupresión con esteroides a dosis altas contraindica vacunas vivas atenuadas hasta al menos 1 mes después de suspender la dosis inmunosupresora (y vigilar exposición a varicela -> dar aciclovir/IgVZ). La vacuna antineumocócica es esencial por riesgo de peritonitis espontánea neumocócica.

**Descarte de distractores:**
- **A):** Invierte el principio de seguridad vacunal: las inactivadas son seguras y las vivas están contraindicadas.
- **B):** Administrar vacunas vivas con 2 mg/kg/día de prednisona conlleva riesgo de infección diseminada por la cepa vacunal.
- **D):** Solo se difieren temporalmente las vacunas vivas durante la inmunosupresión activa.

## 37. enarm_voltres_c037 — Endocrinología Pediátrica · Hiperplasia Suprarrenal Congénita (21-Hidroxilasa) y Pubertad Precoz

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC SS-715-14 Diagnóstico y Tratamiento de la Hiperplasia Suprarrenal Congénita por Deficiencia de 21-Hidroxilasa · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Neonato de 14 días de vida con cariotipo 46,XX y antecedente de genitales externos ambiguos al nacer (hipertrofia de clítoris y fusión parcial de labios mayores sin gónadas palpables en pliegues labioescrotales) ingresa a urgencias por rechazo al alimento, vómitos repetidos, deshidratación severa, letargo y choque (TA 54/30 mmHg). Laboratorios urgentes: Na+ sérico 119 mEq/L (hiponatremia severa), K+ sérico 7.1 mEq/L (hiperkalemia crítica), glucosa 46 mg/dL y acidosis metabólica (HCO3 13 mEq/L).

### enarm_voltres_c037_r1 (diagnostico · facil)

**¿Cuál es el defecto enzimático MÁS FRECUENTE (>90-95 %) responsable de esta Crisis Adrenal Perdedora de Sal con virilización en un recién nacido 46,XX y qué metabolito elevado en el Tamiz Neonatal Metabólico confirma el diagnóstico?**

- **A)** Deficiencia de 11-beta-hidroxilasa — cursa con hipertensión arterial severa e hipokalemia.
- **B)** Deficiencia de 17-alfa-hidroxilasa — cursa con infantilismo sexual e hipertensión.
- ✅ **C)** Deficiencia de 21-HIDROXILASA (autosómica recesiva, gen CYP21A2 -> bloquea síntesis de cortisol y aldosterona desviando precursores hacia ANDRÓGENOS suprarrenales -> virilización 46,XX + crisis perdedora de sal con hiponatremia, hiperkalemia e hipoglucemia a las 2 semanas de vida) — marcador elevado en tamiz neonatal y confirmatorio: 17-HIDROXIPROGESTERONA (17-OHP).
- **D)** Estenosis hipertrófica del píloro — produce alcalosis metabólica hipokalémica.

**Explicación:** La deficiencia de 21-hidroxilasa es causa >90 % de Hiperplasia Suprarrenal Congénita (incluida en el tamiz neonatal ampliado en México mediante 17-OH progesterona). En niñas 46,XX causa genitales ambiguos; en niños 46,XY los genitales son normales al nacer y debutan dramáticamente a los 7-21 días en choque perdedor de sal (Na+ bajo, K+ alto, glucosa baja).

**Descarte de distractores:**
- **A):** La deficiencia de 11-beta-hidroxilasa acumula 11-desoxicorticosterona (mineralocorticoide potente) causando HIPERTENSIÓN e HIPOKALEMIA (no choque perdedor de sal).
- **B):** La deficiencia de 17-alfa-hidroxilasa bloquea andrógenos y estrógenos causando hipertensión e hipokalemia SIN virilización.
- **D):** La estenosis pilórica produce alcalosis metabólica hipoclorémica e hipokalémica, nunca hiperkalemia de 7.1 ni genitales ambiguos.

### enarm_voltres_c037_r2 (tratamiento · media)

**¿Cuál es el tratamiento de URGENCIA inmediato para rescatar a este neonato en crisis adrenal perdedora de sal (y su tratamiento de mantenimiento crónico)?**

- **A)** Solo solución glucosada al 5 % sin sodio ni esteroides.
- ✅ **B)** Reanimación IV con SOLUCIÓN SALINA 0.9 % (con dextrosa para hipoglucemia) + HIDROCORTISONA IV inmediata en dosis de estrés (25-50 mg bolo seguido de dosis c/6 h) + manejo urgente de hiperkalemia (7.1 mEq/L: gluconato de calcio IV si cambios ECG, insulina+glucosa); Mantenimiento de por vida: HIDROCORTISONA oral (suprime ACTH/andrógenos) + FLUDROCORTISONA (reemplazo mineralocorticoide) + suplemento de NaCl en lactantes.
- **C)** Espironolactona IV + furosemida en bolo.
- **D)** Prednisona a dosis máxima única y dieta sin sal.

**Explicación:** La crisis adrenal neonatal es mortal en horas sin volumen isotónico (NaCl 0.9 % + glucosa) + hidrocortisona IV en dosis de estrés (que además a dosis altas posee efecto mineralocorticoide) y corrección de hiperkalemia. A largo plazo se usan hidrocortisona (menor supresión del crecimiento que dexametasona) + fludrocortisona.

**Descarte de distractores:**
- **A):** La solución hipotónica sin sodio agrava la hiponatremia severa (119 mEq/L) y sin esteroides persiste el choque refractario.
- **C):** La espironolactona bloquea aún más el receptor mineralocorticoide empeorando mortalmente la hiperkalemia e hiponatremia.
- **D):** La dieta sin sal es fatal en un lactante perdedor de sal.

### enarm_voltres_c037_r3 (diagnostico · media)

**En otro escenario de endocrinología pediátrica: una niña de 6 años acude por desarrollo mamario bilateral (telarquia Tanner III) y aceleración de la velocidad de crecimiento con edad ósea adelantada (+2.5 años), niveles elevados de LH basal y pico de LH elevado tras estímulo con GnRH. ¿Cómo se clasifica esta Pubertad Precoz y cuál es su tratamiento de primera elección?**

- **A)** Pubertad normal fisiológica (la pubertad precoz en niñas inicia antes de los 4 años).
- **B)** Pubertad precoz PERIFÉRICA (independiente de gonadotropinas) — resección ovárica bilateral.
- ✅ **C)** Pubertad Precoz CENTRAL (dependiente de GnRH; definida en NIÑAS <8 años y NIÑOS <9 años; en niñas >80-90 % es idiopática, mientras que en NIÑOS >50 % es orgánica del SNC -> RM cerebral obligatoria en varones y niñas <6 años) — tratamiento de elección: ANÁLOGOS DE GnRH de depósito (ej. LEUPROLIDA/triptorelina mensual o trimestral, que desensibilizan la hipófisis frenando el cierre epifisario precoz y preservando la talla final adulta).
- **D)** Telarquia precoz aislada benigna — edad ósea adelantada con LH elevada.

**Explicación:** Umbrales oficiales de Pubertad Precoz: <8 años en niñas y <9 años en niños. Si LH/FSH están elevadas (respuesta puberal a GnRH) es CENTRAL (dependiente de GnRH -> análogos continuos de GnRH como leuprolida para desensibilizar receptores y evitar talla baja final). Si LH/FSH están SUPRIMIDAS con estrógenos/andrógenos altos es PERIFÉRICA (quiste ovárico, McCune-Albright, HSC no clásica, tumor gonadal/suprarrenal).

**Descarte de distractores:**
- **A):** El límite de pubertad precoz en niñas es <8 años (aquí tiene 6 años con telarquia Tanner III y edad ósea adelantada).
- **B):** En pubertad precoz periférica las gonadotropinas (LH/FSH) están SUPRIMIDAS por retroalimentación negativa, no elevadas.
- **D):** La telarquia aislada benigna (<2 años) cursa con velocidad de crecimiento normal, edad ósea normal y LH prepuberal.

## 38. enarm_voltres_c038 — Endocrinología Pediátrica / Urgencias · Cetoacidosis Diabética Pediátrica y Edema Cerebral

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-227-09 Diagnóstico y Tratamiento de la Cetoacidosis Diabética en Niños y Adultos / ISPAD 2022 · **NOM:** NOM-015-SSA2-2010 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Escolar femenino de 9 años con historia de 3 semanas de poliuria, polidipsia, enuresis secundaria y pérdida de 4 kg debuta con DM1 ingresando a urgencias por vómito, dolor abdominal intenso y respiración profunda rápida (Kussmaul). TA 98/62 mmHg, FC 128 lpm, despierto irritable (Glasgow 14). Laboratorios: glucosa 480 mg/dL, pH venoso 7.09, HCO3 7 mEq/L, cetonemia elevada, Na+ medido 132 mEq/L, K+ 4.4 mEq/L.

### enarm_voltres_c038_r1 (tratamiento · dificil)

**De acuerdo con las guías ISPAD/GPC para Cetoacidosis Diabética PEDIÁTRICA (con diferencias críticas respecto a adultos para prevenir EDEMA CEREBRAL — causa #1 de muerte en CAD infantil), ¿qué regla es OBLIGATORIA sobre el inicio de la insulina IV y el uso de bicarbonato?**

- **A)** Administrar un bolo rápido de insulina regular 0.1 UI/kg IV al minuto cero simultáneo con bicarbonato de sodio IV para subir el pH rápido.
- ✅ **B)** Iniciar infusión de insulina regular IV a 0.05-0.1 UI/kg/h SIN BOLO INICIAL y ÚNICAMENTE DESPUÉS de completar al menos la PRIMERA HORA de reposición hídrica con solución isotónica (NaCl 0.9 %, 10-20 mL/kg en 1-2 h, reponiendo el déficit lentamente en 24-48 horas); EVITAR BICARBONATO DE SODIO (solo considerar si pH <6.9 con choque refractario o hiperkalemia letal, pues el bicarbonato aumenta drásticamente el riesgo de edema cerebral e hipokalemia).
- **C)** Bajar la glucosa en 300 mg/dL durante la primera hora usando solución hipotónica al 0.25 %.
- **D)** No agregar potasio a las soluciones hasta que el K+ sérico caiga por debajo de 2.5 mEq/L.

**Explicación:** Candados críticos de CAD pediátrica (ISPAD): 1) NUNCA dar bolo IV de insulina (el bolo aumenta edema cerebral); 2) Iniciar la infusión continua (0.05-0.1 UI/kg/h) DESPUÉS de 1 hora de hidratación isotónica; 3) Reponer líquidos gradualmente en 24-48 h evitando caídas bruscas de osmolaridad; 4) EVITAR bicarbonato de sodio; 5) Agregar dextrosa cuando glucosa <250-300 mg/dL manteniendo insulina hasta cerrar la acidosis/brecha aniónica.

**Descarte de distractores:**
- **A):** Tanto el bolo IV de insulina como el bicarbonato de sodio son factores de riesgo demostrados para desencadenar EDEMA CEREBRAL fatal en niños.
- **C):** Las soluciones hipotónicas y el descenso ultrarrápido de glucemia desploman la osmolaridad plasmática causando herniación cerebral.
- **D):** Con K+ de 4.4 mEq/L y diuresis presente se agrega K+ (20-40 mEq/L) al iniciar insulina porque la insulina introduce K+ a la célula y causa hipokalemia letal.

### enarm_voltres_c038_r2 (complicacion · dificil)

**A las 6 horas de tratamiento la niña desarrolla bruscamente cefalea intensa, vómito, bradicardia inapropiada (FC cae de 122 a 62 lpm), hipertensión arterial (tríada de Cushing) y deterioro del Glasgow de 14 a 9. ¿Cuál es la complicación y el tratamiento INMEDIATO salvavidas (SIN esperar TC de cráneo)?**

- **A)** Hipoglucemia leve — administrar jugo oral.
- **B)** Sepsis nosocomial — cambiar antibióticos.
- ✅ **C)** EDEMA CEREBRAL agudo asociado a CAD — reducir la velocidad de líquidos IV en un tercio, elevar cabecera a 30° y administrar de INMEDIATO terapia hiperosmolar: MANITOL IV (0.5 a 1 g/kg en 10-15 min) o SOLUCIÓN SALINA HIPERTÓNICA AL 3 % (2.5-5 mL/kg en 10-15 min) SIN retrasar el tratamiento por una tomografía cerebral.
- **D)** Acidosis hiperclorémica benigna — aumentar la velocidad de cristaloides al doble.

**Explicación:** El edema cerebral ocurre en ~0.5-1 % de las CAD pediátricas (especialmente debutantes, <5 años, acidosis severa y urea alta), típicamente entre las 4 y 12 horas del inicio del tratamiento, con mortalidad de 20-25 %. Su diagnóstico es CLÍNICO (cefalea, bradicardia/HTA, cambio neurológico, parálisis de pares craneales) y el tratamiento con manitol o NaCl 3 % es INMEDIATO antes de realizar TC.

**Descarte de distractores:**
- **A):** La tríada de Cushing (bradicardia + HTA) y caída de Glasgow traducen hipertensión intracraneal aguda por edema cerebral.
- **B):** No corresponde a sepsis nosocomial en 6 horas.
- **D):** Aumentar los cristaloides al doble empeoraría letalmente el edema cerebral.

### enarm_voltres_c038_r3 (diagnostico · media)

**¿Cuál es el criterio clínico-bioquímico que define la RESOLUCIÓN de la cetoacidosis diabética para poder hacer la transición segura de insulina IV a insulina subcutánea?**

- **A)** Alcanzar glucosa capilar <250 mg/dL aunque el pH siga en 7.18.
- ✅ **B)** Resolución de la ACIDOSIS metabólica y cierre de la brecha aniónica: pH >7.30, bicarbonato >=15-18 mEq/L, brecha aniónica normalizada y paciente alerta tolerando vía oral (traslapando la insulina basal SC 1-2 horas ANTES de suspender la infusión IV para evitar rebote cetoacidótico).
- **C)** Desaparición completa de la cetonuria en la tira reactiva de orina (que mide acetoacetato y tarda horas/días en negativizarse).
- **D)** Alcanzar exactamente 4 horas de infusión IV.

**Explicación:** La glucosa normaliza mucho antes que la cetoacidosis; si se suspende la insulina al llegar a 250 mg/dL la cetoacidosis empeora. Se debe agregar dextrosa a los líquidos y continuar insulina hasta cerrar el anion gap (pH >7.30, HCO3 >=15-18), superponiendo insulina SC antes de apagar la bomba IV.

**Descarte de distractores:**
- **A):** Con pH 7.18 la cetoacidosis sigue activa (agregar glucosa IV y continuar insulina).
- **C):** Durante la recuperación, el beta-hidroxibutirato se convierte en acetoacetato, por lo que la tira urinaria de cetonas puede seguir falsamente positiva durante horas pese a haber resuelto la acidosis.
- **D):** No existe un tiempo fijo arbitrario de 4 horas.

## 39. enarm_voltres_c039 — Neumología / Genética Pediátrica · Fibrosis Quística (CFTR)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-664-13 Diagnóstico y Tratamiento de la Fibrosis Quística en Pacientes Pediátricos · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Lactante masculino de 9 meses con antecedente neonatal de íleo meconial (obstrucción intestinal por meconio espeso en las primeras 48 h de vida) acude por falla de medro severa, evacuaciones grasosas fétidas abundantes (esteatorrea), prolapso rectal reciente y tres cuadros previos de neumonía/bronquiolitis recurrentes. Su madre refiere que al besarle la frente nota un sabor 'muy salado'. Radiografía de tórax: hiperinsuflación y engrosamiento peribronquial incipiente.

### enarm_voltres_c039_r1 (estandar_oro · facil)

**Con alta sospecha de Fibrosis Quística (enfermedad autosómica recesiva por mutación del canal de cloro CFTR en el cromosoma 7q31, siendo la mutación más frecuente delta-F508), ¿cuál es la prueba diagnóstica ESTÁNDAR DE ORO confirmatoria y su punto de corte positivo?**

- **A)** Biopsia pulmonar abierta obligatoria.
- **B)** Radiografía de senos paranasales exclusivamente.
- **C)** Medición aislada de amilasa sérica.
- ✅ **D)** Prueba de CLORURO EN SUDOR mediante iontoforesis con pilocarpina (estándar de oro): POSITIVA con cloro >=60 mmol/L (mEq/L) en dos determinaciones separadas (limítrofe 30-59 -> secuenciación genética de CFTR; el tamiz neonatal usa tripsinógeno inmunorreactivo [TIR] elevado).

**Explicación:** Íleo meconial neonatal (presente en ~15-20 % de los casos y casi patognomónico de FQ) + esteatorrea por insuficiencia pancreática exocrina + prolapso rectal + infecciones pulmonares recurrentes + sudor salado exigen Prueba de Cloruro en Sudor (>=60 mEq/L en 2 mediciones) y genotipificación CFTR.

**Descarte de distractores:**
- **A):** Nunca se requiere biopsia pulmonar para diagnosticar fibrosis quística.
- **B):** Aunque suelen presentar sinusitis crónica y pólipos nasales en niños, la Rx de senos no es confirmatoria.
- **C):** La amilasa no confirma fibrosis quística (para insuficiencia pancreática exocrina se mide elastasa-1 fecal baja).

### enarm_voltres_c039_r2 (diagnostico · media)

**¿Qué dos bacterias respiratorias colonizan e infectan clásicamente las vías aéreas en la Fibrosis Quística (la #1 en la infancia temprana vs la #1 en adolescentes/adultos que acelera la caída del FEV1 y formación de bronquiectasias)?**

- ✅ **A)** Infancia temprana: Staphylococcus aureus (y Haemophilus influenzae); Adolescentes y adultos (peor pronóstico pulmonar): PSEUDOMONAS AERUGINOSA (cepas mucoides productoras de biopelícula; también Burkholderia cepacia compleja de altísimo riesgo).
- **B)** Infancia temprana: Treponema pallidum; Adultos: Brucella melitensis.
- **C)** Infancia temprana: Mycoplasma pneumoniae exclusivo; Adultos: Streptococcus pyogenes.
- **D)** Los pacientes con fibrosis quística solo sufren infecciones virales.

**Explicación:** La colonización crónica inicial por S. aureus da paso posteriormente a Pseudomonas aeruginosa (productora de alginato/mucoide), cuya erradicación temprana (tobramicina inhalada + ciprofloxacino o terapia IV antipseudomónica en exacerbaciones) es crucial para frenar el deterioro pulmonar.

**Descarte de distractores:**
- **B):** Treponema y Brucella no son patógenos pulmonares de fibrosis quística.
- **C):** No corresponden al espectro microbiológico clásico de FQ.
- **D):** La colonización bacteriana crónica purulenta es precisamente el motor de las bronquiectasias y falla respiratoria.

### enarm_voltres_c039_r3 (tratamiento · media)

**Además de la fisioterapia respiratoria diaria, dornasa alfa (DNasa recombinante inhalada que fluidifica el moco), solución salina hipertónica inhalada y moduladores CFTR (ej. elexacaftor/tezacaftor/ivacaftor en F508del), ¿qué soporte digestivo-nutricional es OBLIGATORIO en la mayoría (>85 %) de los pacientes con FQ?**

- **A)** Dieta hipocalórica baja en grasas sin suplementos.
- ✅ **B)** Reemplazo de ENZIMAS PANCREÁTICAS (pancrelipasa oral con cada comida y colación) + dieta hipercalórica/hiperproteica + suplementación diaria de VITAMINAS LIPOSOLUBLES (A, D, E y K).
- **C)** Dieta libre de gluten de por vida.
- **D)** Suspender toda ingesta de sodio en la dieta.

**Explicación:** El moco espeso obstruye los conductos pancreáticos provocando insuficiencia pancreática exocrina (>85 %), malabsorción de grasas y déficit de vitaminas liposolubles ADEK (además de diabetes relacionada con FQ en la adolescencia e infertilidad masculina en >95 % por ausencia congénita bilateral de conductos deferentes).

**Descarte de distractores:**
- **A):** Los pacientes con FQ tienen altísimo gasto energético y malabsorción; requieren dieta HIPERCALÓRICA rica en grasas y proteínas junto con enzimas pancreáticas.
- **C):** La dieta sin gluten corresponde a enfermedad celíaca, no a FQ.
- **D):** Por pérdida excesiva de sal en sudor tienen riesgo de alcalosis hipoclorémica hiponatrémica (síndrome de pseudo-Bartter) y requieren suplemento de sal en climas cálidos.

## 40. enarm_voltres_c040 — Inmunología Pediátrica · Inmunodeficiencias Primarias (Bruton, Déficit de IgA, EGC, Wiskott-Aldrich y SCID)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-669-13 Diagnóstico y Tratamiento de Inmunodeficiencias Primarias / IUIS · **NOM:** NOM-036-SSA2-2012 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Se evalúan tres niños en la clínica de inmunología pediátrica. Niño 1 (varón de 10 meses): inicia a partir de los 6 meses de edad (al agotarse la IgG materna transplacentaria) con otitis medias supurativas recurrentes, sinusitis y neumonías por Streptococcus pneumoniae y Haemophilus influenzae; a la exploración llama la atención ausencia total de amígdalas palatinas y ganglios linfáticos; citometría de flujo muestra linfocitos B CD19+ ausentes (<1 %) y panhipogammaglobulinemia severa. Niño 2 (varón de 3 años): presenta abscesos hepáticos, linfadenitis supurativa y osteomielitis recurrentes por bacterias CATALASA-POSITIVAS (S. aureus, Serratia, Burkholderia, Aspergillus), con prueba de oxidación de dihidrorrodamina (DHR) anormal. Niño 3 (lactante de 4 meses): diarrea crónica, candidiasis oral persistente, neumonía por P. jirovecii, linfopenia T profunda y ausencia de sombra tímica.

### enarm_voltres_c040_r1 (diagnostico · media)

**¿Cuáles son los diagnósticos exactos de los Niños 1, 2 y 3 respectivamente?**

- **A)** Niño 1: Déficit selectivo de IgA; Niño 2: Síndrome de DiGeorge; Niño 3: Síndrome de Wiskott-Aldrich.
- ✅ **B)** Niño 1: Agammaglobulinemia ligada al X (Enfermedad de BRUTON — mutación del gen BTK, impide maduración de células B -> infecciones sinopulmonares por encapsulados después de los 6 meses, ausencia de amígdalas/CD19+); Niño 2: Enfermedad Granulomatosa Crónica (defecto de NADPH oxidasa -> falla del estallido respiratorio fagocítico -> infecciones por microorganismos CATALASA-POSITIVOS); Niño 3: Inmunodeficiencia Combinada Grave (SCID — 'niño burbuja', emergencia pediátrica -> requiere trasplante de médula ósea).
- **C)** Niño 1: Enfermedad Granulomatosa Crónica; Niño 2: Enfermedad de Bruton; Niño 3: Ataxia-telangiectasia.
- **D)** Niño 1: SCID; Niño 2: Deficiencia de complemento C5-C9; Niño 3: Enfermedad de Bruton.

**Explicación:** Mapa clásico de Inmunodeficiencias Primarias ENARM: 1) Bruton (ligada X, gen BTK): >6 meses, bacterias encapsuladas, SIN amígdalas, linfocitos B CD19+ ausentes -> IGIV de por vida; 2) EGC (NADPH oxidasa): DHR/NBT anormal, abscesos/granulomas por catalasa-positivos (S. aureus, Serratia, Nocardia, Aspergillus) -> TMP-SMX + itraconazol profilácticos + IFN-gamma; 3) SCID: <6 meses, infecciones virales/fúngicas/oportunistas (PCP, Candida, diarrea), linfopenia T severa, sin timo -> trasplante de células hematopoyéticas (PROHIBIDAS vacunas vivas como BCG/rotavirus).

**Descarte de distractores:**
- **A):** El déficit selectivo de IgA es la inmunodeficiencia primaria MÁS FRECUENTE, suele ser asintomática o con giardiasis/infecciones mucosas leves y riesgo de anafilaxia a transfusiones, con CD19+ y amígdalas normales.
- **C):** Invierte exactamente Bruton y EGC y la ataxia-telangiectasia cursa con telangiectasias oculocutáneas, ataxia cerebelosa y AFP elevada.
- **D):** La deficiencia del complejo de ataque a membrana (C5-C9) predispone específicamente a infecciones recurrentes por NEISSERIA (meningococo/gonococo).

### enarm_voltres_c040_r2 (diagnostico · media)

**¿Cuál es la Inmunodeficiencia Primaria MÁS FRECUENTE en la población general y qué reacción grave puede ocurrir al transfundirle hemoderivados sin lavar?**

- **A)** Síndrome de Hiper-IgM — hemólisis tardía.
- **B)** Síndrome de Chédiak-Higashi — albinismo oculocutáneo parcial.
- ✅ **C)** Deficiencia Selectiva de IgA (generalmente asintomática o infecciones sinopulmonares/GI recurrentes por Giardia lamblia, asociada a enfermedad celíaca) — riesgo de ANAFILAXIA GRAVE tras transfusión de sangre/plasma o IGIV estándar por anticuerpos anti-IgA preformados (requiere productos sanguíneos lavados o deficientes en IgA).
- **D)** Inmunodeficiencia Combinada Grave (SCID) — enfermedad injerto contra huésped.

**Explicación:** La deficiencia selectiva de IgA (prevalencia ~1 en 500-700) es la inmunodeficiencia primaria #1. Recordar dos asociaciones ENARM: 1) Falso negativo en anti-tTG IgA para enfermedad celíaca; 2) Anafilaxia severa ante productos sanguíneos que contienen IgA.

**Descarte de distractores:**
- **A):** Hiper-IgM (defecto CD40L) es mucho más rara y cursa con IgM alta e IgG/IgA/IgE muy bajas.
- **B):** Chédiak-Higashi (defecto LYST) es muy rara y produce albinismo parcial, gránulos gigantes en neutrófilos y neuropatía.
- **D):** En SCID el riesgo transfusional es enfermedad injerto contra huésped transfusional (exige sangre IRRADIADA), pero SCID no es la más frecuente.

### enarm_voltres_c040_r3 (diagnostico · media)

**En otro varón de 14 meses que presenta la tríada clásica de trombocitopenia con PLAQUETAS PEQUEÑAS (microtrombocitopenia), eccema atópico severo refractario e infecciones piógenas/virales recurrentes (herencia recesiva ligada al X, gen WAS), ¿cuál es el diagnóstico?**

- **A)** Síndrome de Job (Hiper-IgE — abscesos fríos estafilocócicos sin eritema, retención de dientes primarios, facies tosca e IgE >2,000).
- **B)** Síndrome de DiGeorge (hipocalcemia + Fallot + aplasia tímica).
- **C)** Enfermedad de Bruton.
- ✅ **D)** Síndrome de Wiskott-Aldrich (mnemotecnia WATER / TIE: Trombocitopenia con plaquetas pequeñas, Infecciones recurrentes y Eccema; IgM baja con IgA/IgE elevadas).

**Explicación:** El Síndrome de Wiskott-Aldrich (mutación WAS ligado al X) se identifica de inmediato por la tríada Trombocitopenia (petequias/sangrado con volumen plaquetario medio BAJO — plaquetas pequeñas) + Infecciones recurrentes + Eccema severo.

**Descarte de distractores:**
- **A):** El síndrome de Job (mutación STAT3, Hiper-IgE) cursa con abscesos cutáneos fríos, neumatoceles pulmonares, retención de dientes de leche y plaquetas normales.
- **B):** DiGeorge no causa eccema ni microtrombocitopenia.
- **C):** Bruton tiene recuento y tamaño plaquetario normales y no causa eccema severo.

## 41. enarm_voltres_c041 — Infectología Pediátrica · Infecciones Congénitas TORCH (CMV, Toxoplasmosis, Rubéola y Sífilis Congénita)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS / AAP Red Book: Infecciones Congénitas TORCH y Sífilis Congénita · **NOM:** NOM-039-SSA2-2014 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Se evalúan dos recién nacidos con restricción del crecimiento intrauterino, hepatoesplenomegalia, ictericia colestásica y petequias ('blueberry muffin'). RN-1: presenta microcefalia, calcificaciones cerebrales PERIVENTRICULARES en la TC y falla en el tamiz auditivo neonatal (hipoacusia neurosensorial). RN-2: presenta hidrocefalia, coriorretinitis bilateral y calcificaciones cerebrales DIFUSAS en todo el parénquima (madre con gato doméstico que limpiaba el arenero durante el embarazo).

### enarm_voltres_c041_r1 (diagnostico · facil)

**¿Qué infección congénita TORCH corresponde respectivamente a RN-1 (infección congénita MÁS FRECUENTE y causa infecciosa #1 de sordera neurosensorial) y a RN-2 (tétrada de Sabin)?**

- **A)** RN-1: Rubéola congénita; RN-2: Herpes simple tipo 2.
- **B)** RN-1: Toxoplasmosis congénita; RN-2: Citomegalovirus congénito.
- **C)** RN-1: Sífilis congénita; RN-2: Parvovirus B19.
- ✅ **D)** RN-1: CITOMEGALOVIRUS (CMV) congénito (microcefalia + calcificaciones PERIVENTRICULARES + hipoacusia neurosensorial progresiva; confirmar con PCR de CMV en orina o saliva en los primeros 21 días de vida; tratar sintomáticos con VALGANCICLOVIR oral 6 meses); RN-2: TOXOPLASMOSIS congénita (tétrada de Sabin: hidrocefalia + coriorretinitis + calcificaciones DIFUSAS + convulsiones -> tratar con pirimetamina + sulfadiazina + ácido folínico por 1 año).

**Explicación:** Contraste clásico TORCH ENARM: CMV congénito = microcefalia + calcificaciones PERIVENTRICULARES + causa infecciosa #1 de sordera neurosensorial (confirmar con PCR urinaria/salival <21 días). Toxoplasmosis congénita = hidrocefalia + coriorretinitis + calcificaciones DIFUSAS (mayor tasa de transmisión en 3er trimestre, pero mayor gravedad fetal si ocurre en 1er trimestre).

**Descarte de distractores:**
- **A):** La rubéola congénita cursa con la tríada de Gregg: cataratas congénitas, sordera neurosensorial y cardiopatía (PCA o estenosis pulmonar).
- **B):** Invierte el patrón de calcificaciones: periventriculares son de CMV y difusas de Toxoplasma.
- **C):** El Parvovirus B19 causa anemia aplásica fetal severa con hidrops fetalis no inmune.

### enarm_voltres_c041_r2 (diagnostico · facil)

**En un tercer recién nacido cuya madre tuvo VDRL positivo NO tratado en el embarazo, se observa rinorrea serohemática persistente ('snuffles'), exantema maculopapular descamativo que afecta PALMAS Y PLANTAS, hepatoesplenomegalia y radiografías de huesos largos con osteocondritis/periostitis ('pseudoparálisis de Parrot'). ¿Cuál es el diagnóstico y su tratamiento de elección?**

- **A)** Rubéola congénita — aciclovir IV por 14 días.
- **B)** Toxoplasmosis congénita — espiramicina oral al neonato.
- ✅ **C)** Sífilis Congénita Temprana (Treponema pallidum — si no se trata evoluciona a estigmas tardíos: tríada de Hutchinson [dientes en tonel, queratitis intersticial, sordera], nariz en silla de montar y tibias en sable) — tratamiento de elección: PENICILINA G SÓDICA CRISTALINA IV (50,000 UI/kg c/12 h los primeros 7 d, luego c/8 h) durante 10 días (o penicilina procaínica IM 10 d).
- **D)** Infección por VHS-2 — ceftriaxona dosis única.

**Explicación:** La rinorrea mucosanguinolenta ('snuffles'), el pénfigo/exantema palmoplantar, la hepatosplenomegalia y la periostitis dolorosa (pseudoparálisis de Parrot) son patognomónicos de Sífilis Congénita Temprana (<2 años). El único antibiótico curativo confiable es la Penicilina G parenteral por 10 días (y en la madre embarazada SIEMPRE penicilina benzatínica, desensibilizando si es alérgica).

**Descarte de distractores:**
- **A):** Aciclovir trata virus herpes (VHS), no Treponema ni rubéola.
- **B):** La espiramicina se usa en la embarazada para prevenir transmisión placentaria de Toxoplasma en 1er trimestre, no trata sífilis.
- **D):** Ceftriaxona no es el estándar de sífilis congénita y VHS-2 se trata con aciclovir IV.

### enarm_voltres_c041_r3 (diagnostico · facil)

**¿Qué tríada clásica ('Tríada de Gregg') caracteriza al Síndrome de Rubéola Congénita cuando la madre padece infección primaria en el primer trimestre del embarazo?**

- **A)** Hidrocefalia + coriorretinitis + calcificaciones difusas.
- ✅ **B)** Cataratas congénitas (leucocoria) + Sordera neurosensorial + Cardiopatía congénita (clásicamente Persistencia del Conducto Arterioso [PCA] o estenosis de arteria pulmonar).
- **C)** Dientes de Hutchinson + queratitis intersticial + tibias en sable.
- **D)** Microcefalia + artrogriposis + calcificaciones subcorticales por Aedes aegypti.

**Explicación:** La Tríada de Gregg (Cataratas + Sordera + Cardiopatía [PCA/estenosis pulmonar]) + lesiones en 'muffin de arándano' (hematopoyesis extramedular dérmica) es el sello de la Rubéola Congénita (100 % prevenible vacunando con SRP antes del embarazo; contraindicada la vacuna viva durante el embarazo).

**Descarte de distractores:**
- **A):** Corresponde a la tríada/tétrada de Sabin de Toxoplasmosis congénita.
- **C):** Corresponde a Sífilis Congénita Tardía (>2 años).
- **D):** Corresponde al Síndrome Congénito por Virus Zika.

## 42. enarm_voltres_c042 — Infectología / Oftalmología Pediátrica · Celulitis Preseptal vs Celulitis Orbitaria (Chandler)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-533-12 Diagnóstico y Tratamiento de Celulitis Periorbitaria y Orbitaria en Pediatría · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Escolar masculino de 7 años con antecedente de rinosinusitis etmoidal aguda desde hace 5 días acude a urgencias por fiebre de 39.1 °C, cefalea, edema y eritema palpebral derecho intensos de 24 horas. A la exploración oftalmológica presenta proptosis evidente del globo ocular derecho, quemosis conjuntival, dolor intenso al mover el ojo con limitación franca a la abducción y elevación (oftalmoplejía), diplopía y disminución incipiente de la agudeza visual.

### enarm_voltres_c042_r1 (diagnostico · facil)

**¿Qué hallazgos clínicos confirman que la infección cruzó el tabique (septum) orbitario causando Celulitis ORBITARIA (postseptal, emergencia oftalmológica) en lugar de una celulitis preseptal simple?**

- **A)** Únicamente eritema y edema del párpado superior con visión y movimientos oculares completamente normales.
- **B)** Presencia de secreción purulenta leve matutina sin proptosis.
- ✅ **C)** PROPTOSIS, DOLOR O LIMITACIÓN A LOS MOVIMIENTOS OCULARES (oftalmoplejía), diplopía, quemosis marcada o disminución de la agudeza visual / defecto pupilar aferente (siendo la causa predisponente #1 la SINUSITIS ETMOIDAL aguda a través de la lámina papirácea).
- **D)** Ausencia de fiebre y prurito palpebral bilateral.

**Explicación:** La celulitis preseptal (anterior al tabique orbitario) cursa SOLO con eritema/edema palpebral conservando agudeza visual, pupilas y motilidad ocular 100 % normales (manejo ambulatorio con amoxicilina/clavulanato si >1 año estable). La presencia de proptosis, oftalmoplejía, dolor al movimiento ocular o baja visual confirma afección POSTSEPTAL (Celulitis Orbitaria — emergencia por riesgo de ceguera y trombosis del seno cavernoso).

**Descarte de distractores:**
- **A):** Eritema y edema palpebral con motilidad y visión intactas definen celulitis PRESEPTAL.
- **B):** Secreción purulenta aislada sin proptosis ni oftalmoplejía corresponde a conjuntivitis bacteriana.
- **D):** Prurito bilateral afebril sugiere dermatitis/conjuntivitis alérgica.

### enarm_voltres_c042_r2 (estudio_inicial · facil)

**¿Cuál es el estudio de imagen de urgencia de PRIMERA ELECCIÓN para estadificar la celulitis orbitaria (clasificación de Chandler I a V) y descartar absceso subperióstico, absceso orbitario o trombosis del seno cavernoso?**

- **A)** Radiografía simple de senos paranasales en proyección de Waters.
- **B)** Ultrasonido Doppler de arteria oftálmica exclusivamente.
- **C)** Gammagrama óseo facial.
- ✅ **D)** Tomografía Computarizada (TC) de órbitas y senos paranasales CON CONTRASTE IV (permite visualizar directamente los senos etmoidales, la grasa retroorbitaria y colecciones subperiósticas drenables quirúrgicamente).

**Explicación:** La TC contrastada de órbitas y senos paranasales es el estudio estándar de oro urgente para clasificar Chandler (I: preseptal; II: celulitis orbitaria; III: absceso subperióstico; IV: absceso orbitario; V: trombosis del seno cavernoso) y definir necesidad de drenaje quirúrgico junto con oftalmología/ORL.

**Descarte de distractores:**
- **A):** La radiografía simple no visualiza abscesos orbitarios ni compromiso del nervio óptico.
- **B):** El ultrasonido no evalúa adecuadamente el ápex orbitario ni el seno cavernoso.
- **C):** El gammagrama óseo no tiene utilidad en infecciones orbitarias agudas.

### enarm_voltres_c042_r3 (tratamiento · media)

**¿Cuál es el esquema antibiótico empírico INTRAVENOSO hospitalario adecuado para cubrir los patógenos habituales de la celulitis orbitaria secundaria a sinusitis (S. aureus/SARM, S. pneumoniae, estreptococos y anaerobios)?**

- **A)** Amoxicilina oral ambulatoria + gotas oftálmicas de tobramicina.
- **B)** Gentamicina tópica en ungüento únicamente.
- ✅ **C)** Hospitalización inmediata + cobertura IV de amplio espectro: VANCOMICINA (cubre SARM) MÁS CEFTRIAXONA (o ampicilina-sulbactam) MÁS METRONIDAZOL (o clindamicina) para cobertura anaerobia y sinusal + valoración conjunta por oftalmología y ORL (drenaje quirúrgico urgente si hay absceso grande, deterioro visual o falta de mejoría en 24-48 h).
- **D)** Azitromicina oral por 3 días y revaloración en una semana.

**Explicación:** La celulitis orbitaria exige SIEMPRE hospitalización y antibióticos IV que cubran SARM (vancomicina), Gram positivos/negativos sinusales (ceftriaxona o ampicilina-sulbactam) y anaerobios (metronidazol o clindamicina), reservando cirugía inmediata si compromete la agudeza visual o existe absceso subperióstico/orbitario significativo.

**Descarte de distractores:**
- **A):** Nunca se maneja ambulatoriamente con fármacos orales o gotas tópicas una celulitis orbitaria.
- **B):** Los ungüentos tópicos no penetran detrás del septum orbitario.
- **D):** Diferir una semana conlleva altísimo riesgo de ceguera irreversible, meningitis y trombosis del seno cavernoso.

## 43. enarm_voltres_c043 — Infectología / Ortopedia Pediátrica · Osteomielitis Hematógena Aguda Pediátrica

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS / Guía PIDS-IDSA Diagnóstico y Manejo de Osteomielitis Hematógena Aguda en Pediatría · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Escolar masculino de 7 años previamente sano acude a urgencias por 4 días de fiebre de 38.9 °C y dolor localizado cada vez más intenso en la parte distal del muslo derecho (metáfisis femoral distal) con rechazo a caminar y cojera progresiva. Exploración: dolor exquisito puntual a la palpación ósea metafisaria con calor local leve, mientras que el arco de movilidad pasivo suave de la rodilla se conserva sin derrame articular franco. Laboratorios: leucocitos 14,800/mm3, VSG 58 mm/h, PCR 84 mg/L. La radiografía simple de fémur derecho del día 4 se reporta NORMAL (sin lesiones líticas ni reacción perióstica).

### enarm_voltres_c043_r1 (estandar_oro · facil)

**¿Por qué la radiografía simple inicial resultó normal al día 4 y cuál es el estudio de imagen ESTÁNDAR DE ORO más sensible y específico para diagnosticar Osteomielitis Aguda en las primeras 24-72 horas?**

- **A)** Una radiografía normal al día 4 descarta definitivamente osteomielitis aguda.
- ✅ **B)** La radiografía simple tarda 10 a 14 días en mostrar osteólisis (>30-50 % de pérdida mineral) o elevación perióstica (aunque se pide inicialmente para descartar fractura o tumor); el estudio ESTÁNDAR DE ORO temprano es la RESONANCIA MAGNÉTICA CON GADOLINIO (sensibilidad >95 % desde las primeras 24-48 horas mostrando edema medular óseo y abscesos subperiósticos).
- **C)** El estudio estándar de oro temprano es el ultrasonido de partes blandas exclusivamente.
- **D)** La tomografía simple de fémur es superior a la resonancia magnética en fase hiperaguda.

**Explicación:** Candado clásico de ortopedia e infectología pediátrica: la placa simple es NORMAL en las primeras 1-2 semanas de osteomielitis aguda (sirve solo para excluir fracturas/tumores). La RM con contraste detecta edema de médula ósea y colecciones subperiósticas desde el día 1-2 sin radiación ionizante.

**Descarte de distractores:**
- **A):** Descartar osteomielitis por una placa normal al día 4 conduce a cronicidad, secuestros óseos y sepsis.
- **C):** El ultrasonido puede detectar absceso subperióstico pero no evalúa el interior de la médula ósea.
- **D):** La TC evalúa mejor secuestros crónicos/hueso cortical, mientras que la RM es muy superior para el edema medular temprano agudo.

### enarm_voltres_c043_r2 (diagnostico · facil)

**¿Cuál es la localización anatómica más frecuente de la osteomielitis hematógena infantil y cuál es el agente etiológico #1 en todas las edades (además del patógeno emergente clave en niños de 6 meses a 4 años)?**

- **A)** Diáfisis de huesos planos — agente #1: Pseudomonas aeruginosa.
- **B)** Epífisis de falanges — agente #1: Escherichia coli.
- ✅ **C)** METÁFISIS de huesos largos (fémur distal y tibia proximal, por las asas capilares lentas sin anastomosis junto a la placa fisaria) — agente #1 absoluto en TODAS las edades: STAPHYLOCOCCUS AUREUS (en niños de 6 meses a 4 años recordar también KINGELLA KINGAE, cocobacilo Gram negativo de curso subagudo; en anemia de células falciformes: Salmonella spp. y S. aureus; en herida punzante a través de zapato tenis: Pseudomonas aeruginosa).
- **D)** Cuerpos vertebrales cervicales — agente #1: Candida albicans.

**Explicación:** La arquitectura vascular metafisaria (capilares en horquilla con flujo lento y escasos macrófagos) convierte a la metáfisis de fémur/tibia/húmero en el blanco #1 de siembra hematógena pediátrica. S. aureus es el agente #1 universal.

**Descarte de distractores:**
- **A):** Pseudomonas se asocia específicamente a heridas punzantes plantares a través de calzado deportivo de goma (tenis).
- **B):** E. coli es relevante en neonatos junto con Streptococcus agalactiae (SGB) y S. aureus, no #1 en escolares.
- **D):** La espondilodiscitis lumbar predomina en adultos mayores, no en niños sanos.

### enarm_voltres_c043_r3 (tratamiento · media)

**Tras tomar hemocultivos (positivos en ~40-50 %), ¿cuál es el tratamiento antibiótico empírico IV inicial y la duración total recomendada en osteomielitis hematógena aguda pediátrica no complicada?**

- **A)** Amoxicilina oral durante 5 días en domicilio.
- ✅ **B)** Dicloxacilina/oxacilina o CEFAZOLINA IV (cubriendo SAMS; añadir o sustituir por VANCOMICINA o CLINDAMICINA IV si prevalencia local de SARM >10-15 % o gravedad clínica; en <4 años asegurar cobertura de Kingella kingae con cefazolina/ceftriaxona, pues Kingella es resistente a vancomicina y clindamicina) con transición a vía oral al mejorar fiebre y PCR, completando un total de 3 a 4 semanas (desbridamiento quirúrgico si existe absceso subperióstico/intraóseo o artritis séptica concomitante).
- **C)** Gentamicina intramuscular por 7 días únicamente.
- **D)** Cirugía abierta radical con amputación preventiva.

**Explicación:** Las guías PIDS/IDSA recomiendan terapia IV inicial anti-S. aureus (cefazolina/nafcilina; vancomicina/clindamicina si riesgo de SARM) seguida de cambio temprano a vía oral al caer la PCR y resolver la fiebre, completando 3-4 semanas totales. Un detalle de alto rendimiento: Kingella kingae (<4 años) es intrínsecamente resistente a vancomicina y clindamicina (requiere betalactámico como cefazolina/ceftriaxona).

**Descarte de distractores:**
- **A):** Amoxicilina no cubre S. aureus productor de betalactamasa y 5 días son totalmente insuficientes.
- **C):** La gentamicina sola no trata infecciones estafilocócicas óseas.
- **D):** La gran mayoría de osteomielitis agudas pediátricas sin absceso grande curan con antibióticos sin amputación.

## 44. enarm_voltres_c044 — Neurología / Toxicología Pediátrica · Botulismo del Lactante y Síndrome de Reye

**Troncal:** pedi · **Idioma:** es · **GPC:** AAP Red Book: Botulismo Infantil / GPC Pediatría Síndrome de Reye · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Lactante masculino de 4 meses previamente sano (sin antecedentes perinatales) acude a urgencias porque desde hace 5 días no ha evacuado (estreñimiento súbito), seguido en las últimas 48 horas de succión débil, llanto apagado, ptosis palpebral bilateral, pupilas midriáticas lentamente reactivas e hipotonía generalizada severa simétrica DESCENDENTE ('bebé de trapo' con pérdida total del sostén cefálico e hiporreflexia), permaneciendo afebril y con sensorio despierto. Su madre refiere que le untó miel de abeja natural en el chupón hace 2 semanas.

### enarm_voltres_c044_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico, el mecanismo fisiopatológico exacto y por qué está ESTRICTAMENTE PROHIBIDO dar miel de abeja a menores de 1 año?**

- **A)** Síndrome de Guillain-Barré — desmielinización ascendente post-Campylobacter.
- **B)** Atrofia muscular espinal tipo 1 — fasciculaciones linguales sin midriasis.
- **C)** Meningitis bacteriana — fiebre alta y fontanela abombada.
- ✅ **D)** BOTULISMO DEL LACTANTE (ingestión de ESPORAS de Clostridium botulinum presentes en miel de abeja o polvo/tierra que germinan en el intestino inmaduro del lactante <1 año y producen toxina botulínica, la cual bloquea la liberación presináptica de ACETILCOLINA [proteínas SNARE] causando estreñimiento inicial seguido de PARÁLISIS FLÁCIDA SIMÉTRICA DESCENDENTE con parálisis bulbar/midriasis).

**Explicación:** Estreñimiento agudo + parálisis flácida simétrica DESCENDENTE (ptosis, oftalmoplejía, midriasis, succión débil -> 'floppy baby') + bebé afebril + exposición a miel de abeja (<1 año) o tierra en obra es patognomónico de Botulismo del Lactante (a diferencia del botulismo alimentario del adulto, que ocurre por ingerir toxina PREFORMADA en latas mal esterilizadas).

**Descarte de distractores:**
- **A):** Guillain-Barré produce parálisis ASCENDENTE (piernas primero) y casi nunca ocurre a los 4 meses ni produce midriasis fija precoz.
- **B):** La atrofia muscular espinal (AME-1, gen SMN1) es crónica progresiva desde los primeros meses, respeta músculos oculares/pupilas y muestra fasciculaciones linguales.
- **C):** El lactante está afebril, alerta y sin signos meníngeos.

### enarm_voltres_c044_r2 (tratamiento · dificil)

**Además de soporte ventilatorio/UCI (principal causa de muerte: falla respiratoria) y nutrición por sonda, ¿cuál es el tratamiento ESPECÍFICO de primera elección en Botulismo del Lactante y qué antibióticos están ESTRICTAMENTE CONTRAINDICADOS?**

- **A)** Administrar gentamicina + ampicilina IV para erradicar rápidamente a Clostridium botulinum del intestino.
- **B)** Iniciar piridostigmina IV y plasmaféresis.
- ✅ **C)** INMUNOGLOBULINA ANTIBOTULÍNICA HUMANA IV (BIG-IV / BabyBIG) administrada lo antes posible SIN esperar resultados del cultivo/toxina en heces; están CONTRAINDICADOS los antibióticos sistémicos (especialmente AMINOGLUCÓSIDOS como gentamicina/amikacina, pues además de bloquear la unión neuromuscular, la lisis bacteriana en el intestino libera MÁS toxina botulínica agravando letalmente la parálisis).
- **D)** Administrar atropina IV para revertir la midriasis.

**Explicación:** La inmunoglobulina humana BIG-IV neutraliza la toxina circulante reduciendo drásticamente los días de ventilación mecánica y hospitalización. Los antibióticos orales/IV están contraindicados (salvo infección bacteriana secundaria no intestinal) porque lisan bacterias liberando mayor carga de toxina y los aminoglucósidos potencian el bloqueo neuromuscular.

**Descarte de distractores:**
- **A):** Los aminoglucósidos están absolutamente prohibidos porque agravan el bloqueo presináptico y la lisis bacteriana dispara la liberación de toxina.
- **B):** Piridostigmina y plasmaféresis no neutralizan la toxina botulínica (la recuperación requiere regeneración de proteínas SNARE en terminales nerviosas).
- **D):** La atropina empeoraría el íleo, la midriasis y el bloqueo colinérgico.

### enarm_voltres_c044_r3 (diagnostico · media)

**En otro escenario pediátrico de candado farmacológico: un niño de 6 años que recibió ácido acetilsalicílico (aspirina) para controlar la fiebre durante un cuadro de varicela (o influenza) desarrolla a los 5 días vómitos incoercibles, letargia progresiva que evoluciona a coma y edema cerebral severo, con hiperamonemia marcada, transaminasas muy elevadas (>3x), hipoglucemia, tiempo de protrombina prolongado y bilirrubina NORMAL (SIN ictericia). ¿Qué entidad presenta y qué hallazgo define la biopsia hepática?**

- **A)** Hepatitis viral aguda A — necrosis masiva con ictericia intensa.
- ✅ **B)** Síndrome de REYE (disfunción mitocondrial hepática aguda desencadenada por salicilatos tras infección viral por varicela o influenza — razón por la que el AAS está CONTRAINDICADO como antipirético en niños <16-18 años, salvo excepciones como Kawasaki o fiebre reumática) — hallazgo histológico hepático: ESTEATOSIS HEPÁTICA MICROVESICULAR sin inflamación significativa.
- **C)** Enfermedad de Wilson fulminante — anillos de Kayser-Fleischer.
- **D)** Intoxicación por paracetamol — necrosis centrolobulillar zona 3.

**Explicación:** El Síndrome de Reye combina encefalopatía aguda no inflamatoria (edema cerebral, LCR normal) + falla hepática anictérica (hiperamonemia, AST/ALT altas, hipoglucemia, TP prolongado, bilirrubina normal) con esteatosis microvesicular mitocondrial tras exposición a salicilatos en infección viral (varicela/influenza). Manejo en UCI: glucosa IV, control agresivo de presión intracraneal/manitol y vitamina K/PFC.

**Descarte de distractores:**
- **A):** La hepatitis A cursa con ictericia franca e inflamación portal, sin relación causal con aspirina.
- **C):** Wilson no se precipita a los 5 días por aspirina en varicela.
- **D):** El paracetamol causa necrosis centrolobulillar (zona 3), no esteatosis microvesicular mitocondrial asociada a AAS.

## 45. enarm_voltres_c045 — Infectología Pediátrica · Exantemáticas II (Varicela, Parvovirus B19, Mano-Pie-Boca) y Parotiditis

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-129-08 Diagnóstico Diferencial de los Exantemas Infecciosos en la Infancia · **NOM:** NOM-036-SSA2-2012 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** urgencias, gpc_nom

> Se presentan tres escolares en la consulta pediátrica. Escolar 1 (6 años, no vacunado): fiebre leve y exantema intensamente pruriginoso de distribución cefalocaudal/centrípeta (tronco y piel cabelluda) con coexistencia simultánea de máculas, pápulas, vesículas en 'gota de rocío sobre pétalo de rosa', pústulas y costras ('cielo estrellado'). Escolar 2 (8 años): afebril con intenso eritema brillante bilateral en ambas mejillas ('signo de la bofetada') seguido de exantema reticulado en encaje en brazos y tronco que reaparece con el sol o el calor. Escolar 3 (3 años): fiebre leve, úlceras dolorosas en paladar/lengua y vesículas grisáceas ovaladas en palmas, plantas y glúteos.

### enarm_voltres_c045_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y agente etiológico exacto de los Escolares 1, 2 y 3 respectivamente?**

- **A)** 1) Sarampión (Paramyxovirus); 2) Escarlatina (S. pyogenes); 3) Herpangina pura.
- ✅ **B)** 1) VARICELA (Virus Varicela-Zóster, herpesvirus humano 3 — contagiosa desde 1-2 días antes del exantema hasta que TODAS las lesiones estén en fase de COSTRA); 2) ERITEMA INFECCIOSO / Quinta Enfermedad (PARVOVIRUS B19 — cuando aparece el exantema el niño YA NO es contagioso; puede causar crisis aplásica en anemia falciforme e hidrops fetalis en embarazadas); 3) ENFERMEDAD MANO-PIE-BOCA (COXSACKIEVIRUS A16 / Enterovirus 71).
- **C)** 1) Viruela símica; 2) Rubéola; 3) Exantema súbito (VHH-6).
- **D)** 1) Molusco contagioso; 2) Enfermedad de Kawasaki; 3) Varicela atípica.

**Explicación:** Las tres presentaciones son clásicas de examen: Varicela = polimorfismo lesional en 'cielo estrellado' (contagiosa hasta que 100 % son costras). Eritema infeccioso (Parvovirus B19) = 'bofetada' + encaje reticulado (ya NO contagioso al salir el rash). Mano-pie-boca (Coxsackie A16) = vesículas dolorosas en boca, palmas y plantas.

**Descarte de distractores:**
- **A):** Sarampión produce exantema maculopapular confluente no vesicular + tos/coriza/conjuntivitis + manchas de Koplik; escarlatina da piel en lija y lengua en fresa.
- **C):** En viruela/mpox todas las lesiones se encuentran en el MISMO estadio evolutivo (monomorfas), opuesto al polimorfismo de varicela.
- **D):** El molusco contagioso produce pápulas perladas umbilicadas crónicas afebriles.

### enarm_voltres_c045_r2 (complicacion · media)

**En el Escolar 1 con Varicela, ¿cuál es la complicación MÁS FRECUENTE en niños inmunocompetentes (frente a la complicación neurológica más común y la más mortal en adultos/embarazadas) y en qué grupos está indicado ACICLOVIR?**

- ✅ **A)** Complicación #1 en niños: SOBREINFECCIÓN BACTERIANA CUTÁNEA (impétigo/celulitis por S. pyogenes o S. aureus); Neurológica #1 en niños: ATAXIA CEREBELOSA AGUDA benigna; Mortal en adultos/embarazadas: NEUMONÍA por varicela; Aciclovir indicado en: >=12 años, enfermedades cutáneas/pulmonares crónicas, uso crónico de salicilatos/esteroides, casos secundarios intradomiciliarios, embarazadas e inmunocomprometidos (IV en inmunocomprometidos o neumonía/encefalitis).
- **B)** Complicación #1 en niños: neumonía necrosante en >60 % — dar aspirina para la fiebre.
- **C)** Complicación #1 en niños: orquitis bilateral — requiere penicilina G.
- **D)** Aciclovir está contraindicado en embarazadas e inmunocomprometidos con varicela grave.

**Explicación:** La sobreinfección bacteriana por rascado es la complicación #1 en niños sanos (recordar que el ibuprofeno/AINE en varicela se asocia a mayor riesgo de fascitis necrosante por S. pyogenes -> usar SOLO PARACETAMOL, nunca AAS ni AINE). La ataxia cerebelosa postvaricela es benigna y autolimitada. En adultos y embarazadas la neumonía varicelosa es la complicación grave principal (tratar con aciclovir).

**Descarte de distractores:**
- **B):** La neumonía es típica de adultos/embarazadas/inmunocomprometidos, y la aspirina causa Síndrome de Reye.
- **C):** La orquitis es la complicación clásica de la PAROTIDITIS en adolescentes/adultos, no de la varicela.
- **D):** En embarazadas con neumonía varicelosa e inmunocomprometidos, el aciclovir IV salva vidas.

### enarm_voltres_c045_r3 (complicacion · media)

**Respecto a la PAROTIDITIS viral (Paramyxovirus — prevenible con vacuna SRP, inflamación parotídea que borra el ángulo mandibular y eleva el lóbulo de la oreja), ¿cuáles son las dos complicaciones extraglandulares clásicas más preguntadas en adolescentes/adultos y en niños respectivamente?**

- **A)** Estenosis mitral y nefropatía por IgA.
- ✅ **B)** En adolescentes/varones pospúberes: ORQUIEPIDIDIMITIS (20-30 %, usualmente unilateral; la esterilidad es rara salvo atrofia bilateral severa); en niños/ambas edades: MENINGITIS ASÉPTICA (complicación neurológica #1, LCR con linfocitosis y glucosa normal-baja) y PANCREATITIS AGUDA (dolor epigástrico y elevación de LIPASA, ya que la amilasa ya está alta por la parótida).
- **C)** Encefalitis panencefalítica esclerosante subaguda (PEES) y trombosis venosa.
- **D)** Artritis reumatoide juvenil y púrpura trombocitopénica.

**Explicación:** Claves de Parotiditis (paperas): borramiento del ángulo mandibular + elevación del lóbulo auricular + amilasa sérica elevada (salival). Complicaciones mayores: meningitis aséptica (#1 neurológica), orquitis/ooforitis en pospúberes y pancreatitis aguda (confirmar con LIPASA sérica porque la amilasa está elevada por la inflamación parotídea).

**Descarte de distractores:**
- **A):** No produce estenosis mitral ni nefropatía por IgA.
- **C):** La panencefalitis esclerosante subaguda (PEES) es la complicación neurodegenerativa fatal tardía del SARAMPIÓN, no de la parotiditis.
- **D):** No desencadena artritis reumatoide juvenil.

## 46. enarm_voltres_c046 — Obstetricia · Embarazo Múltiple Monocorial y Síndrome de Transfusión Feto-Fetal (STFF / Quintero)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-628-13 Diagnóstico y Manejo del Embarazo Múltiple / Guías ISUOG-SMFM · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> Femenina de 28 años cursando embarazo gemelar de 21 semanas de gestación acude a ultrasonido de seguimiento. En el primer trimestre (12 SDG) el ultrasonido demostró una sola placenta con membrana divisoria delgada insertándose en ángulo recto ('signo de la T' = embarazo monocorial-biamniótico). En el estudio actual se observa una discordancia marcada de líquido amniótico: el Feto A (donador) presenta oligohidramnios severo (bolsillo vertical máximo [BVM] de 1.2 cm) con vejiga urinaria NO visible ('feto pegado / stuck twin'), mientras el Feto B (receptor) presenta polihidramnios severo (BVM de 10.5 cm), vejiga muy distendida y cardiomegalia incipiente, con Doppler de arteria umbilical aún normal en ambos.

### enarm_voltres_c046_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico, el mecanismo fisiopatológico subyacente y el estadio exacto según la clasificación de Quintero?**

- **A)** Embarazo bicorial-biamniótico con discordancia fisiológica — estadio Quintero 0.
- ✅ **B)** Síndrome de Transfusión Feto-Fetal (STFF, complicación exclusiva de embarazos MONOCORIALES causada por anastomosis vasculares placentarias arteriovenosas desequilibradas) — Estadio QUINTERO II (secuencia oligohidramnios BVM <2 cm / polihidramnios BVM >8 cm MÁS vejiga NO visible en el feto donador, con Doppler todavía normal).
- **C)** Secuencia TRAP (gemelo acárdico) — Estadio Quintero V.
- **D)** RCIU selectivo aislado sin alteración del líquido amniótico.

**Explicación:** La corionicidad se determina óptimamente entre las 11 y 14 SDG: signo de la T = monocorial (1 placenta, alto riesgo de STFF); signo de Lambda (pico gemelar) = bicorial (2 placentas). Estadios de Quintero del STFF: I (oligo <2 cm / poli >8 cm con vejiga visible), II (vejiga NO visible en donador), III (Doppler críticamente anormal en arteria umbilical/ductus venoso), IV (hidrops fetal) y V (óbito de uno o ambos fetos).

**Descarte de distractores:**
- **A):** El signo de la T define un embarazo monocorial (NO bicorial) y la secuencia oligo/polihidramnios con vejiga ausente es patológica.
- **C):** El estadio V implica muerte intrauterina de al menos un gemelo; la secuencia TRAP corresponde a un feto acárdico perfundido retrógradamente.
- **D):** Aquí existe la secuencia clásica de oligohidramnios severo + polihidramnios severo propia del STFF.

### enarm_voltres_c046_r2 (tratamiento · media)

**Con el diagnóstico de STFF Estadio II de Quintero a las 21 semanas de gestación (entre 16 y 26 SDG), ¿cuál es el tratamiento curativo ESTÁNDAR DE ORO de primera elección?**

- **A)** Amniorreducción seriada paliativa como superior a la terapia láser.
- **B)** Cesárea de urgencia a las 21 semanas de gestación.
- ✅ **C)** Fotocoagulación LÁSER FETOSCÓPICA selectiva de las anastomosis vasculares placentarias (técnica de Solomon), pues interrumpe directamente la causa hemodinámica y ofrece la mayor sobrevida intacta para ambos fetos.
- **D)** Administración materna de indometacina durante 8 semanas.

**Explicación:** En STFF estadios II, III y IV entre las 16 y 26 SDG, la fotocoagulación láser fetoscópica de las anastomosis arteriovenosas placentarias (ensayo Eurofetus) es el estándar de oro, superando ampliamente a la amniorreducción seriada en sobrevida y reducción de daño neurológico.

**Descarte de distractores:**
- **A):** La amniorreducción seriada es solo paliativa y tiene mayor mortalidad y parálisis cerebral que el láser.
- **B):** A las 21 SDG los fetos son previables; interrumpir a esa edad causa mortalidad neonatal del 100 %.
- **D):** La indometacina no corrige anastomosis vasculares placentarias y puede cerrar prematuramente el conducto arterioso fetal.

### enarm_voltres_c046_r3 (diagnostico · media)

**En relación con la división del cigoto en embarazos gemelares monocigóticos, ¿en qué día postfecundación ocurre la división que origina un embarazo monocorial-monoamniótico (mayor riesgo de entrelazamiento de cordón -> cesárea programada a las 32-34 SDG) y en cuál origina gemelos siameses?**

- ✅ **A)** Días 1-3: bicorial-biamniótico; Días 4-8: monocorial-biamniótico; Días 8-12: MONOCORIAL-MONOAMNIÓTICO; Después del día 13: GEMELOS SIAMESES (unidos).
- **B)** Días 1-3: siameses; Después del día 13: bicorial-biamniótico.
- **C)** Todos los gemelos monocigóticos son siempre monocoriales-monoamnióticos.
- **D)** Los gemelos dicigóticos (fraternos) frecuentemente son monocoriales.

**Explicación:** Cronología clásica de gemelaridad monocigótica: días 1-3 (mórula) -> bicorial-biamniótico; días 4-8 (blastocisto) -> monocorial-biamniótico (más frecuente ~70 %); días 8-12 -> monocorial-monoamniótico; >13 días (división incompleta del disco embrionario) -> gemelos siameses. Todos los dicigóticos son bicoriales-biamnióticos.

**Descarte de distractores:**
- **B):** Invierte exactamente la cronología embriológica (cuanto más tardía la división, más estructuras comparten).
- **C):** Solo ~1 % de los monocigóticos son monoamnióticos.
- **D):** Los gemelos dicigóticos (2 óvulos fecundados) SIEMPRE son bicoriales-biamnióticos.

## 47. enarm_voltres_c047 — Obstetricia · Restricción del Crecimiento Intrauterino (RCIU) y Flujometría Doppler Fetal

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-500-11 Diagnóstico y Tratamiento de la Restricción del Crecimiento Intrauterino / Guías SMFM-ISUOG · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> Femenina de 34 años con hipertensión arterial crónica cursa embarazo de 33 semanas de gestación. En el ultrasonido obstétrico se calcula un peso fetal estimado en el percentil 2 (<percentil 3) con circunferencia abdominal disminuida y relación cabeza/abdomen elevada (RCIU asimétrico por insuficiencia placentaria). La flujometría Doppler muestra: índice de pulsatilidad de arteria umbilical muy elevado con FLUJO DIASTÓLICO REVERSO en la arteria umbilical y vasodilatación compensatoria de la arteria cerebral media ('redistribución cerebral / brain-sparing'). El ductus venoso aún conserva onda 'a' anterógrada positiva.

### enarm_voltres_c047_r1 (fisiopatologia · facil)

**¿Qué diferencia etiológica y cronológica distingue clásicamente una RCIU ASIMÉTRICA (tardía, >70-80 %) de una RCIU SIMÉTRICA (temprana)?**

- ✅ **A)** RCIU ASIMÉTRICA: causada por INSUFICIENCIA ÚTERO-PLACENTARIA en el 2o-3er trimestre (HTA, preeclampsia, vasculopatía, tabaquismo) donde se prioriza flujo al cerebro ('efecto protector cerebral' -> cabeza normal y abdomen pequeño); RCIU SIMÉTRICA: inicio temprano (1er trimestre) por ANEUPLOIDÍAS (trisomías 13/18), infecciones congénitas TORCH o malformaciones genéticas (todas las medidas —cabeza, fémur y abdomen— reducidas proporcionalmente).
- **B)** RCIU ASIMÉTRICA: causada siempre por trisomía 18; RCIU SIMÉTRICA: causada siempre por preeclampsia al término.
- **C)** Un feto en percentil 8 con Doppler y crecimiento longitudinal completamente normales siempre tiene insuficiencia placentaria grave.
- **D)** En la RCIU asimétrica el perímetro abdominal es mucho mayor que el cefálico.

**Explicación:** La insuficiencia placentaria tardía reduce el glucógeno hepático fetal (disminuyendo la circunferencia abdominal) mientras la redistribución hemodinámica (vasodilatación de la arteria cerebral media) preserva el crecimiento cerebral = RCIU asimétrica. Un daño precoz de 1er trimestre (cromosomopatías/TORCH) frena la hiperplasia celular global = RCIU simétrica. Feto percentil 3-10 con Doppler normal suele ser Pequeño para Edad Gestacional (PEG) constitucional.

**Descarte de distractores:**
- **B):** Invierte exactamente las causas de RCIU simétrica y asimétrica.
- **C):** Entre percentil 3 y 10 con Doppler y líquido normales usualmente es un feto PEG constitucional sano que llega a término.
- **D):** En la RCIU asimétrica el abdomen es PEQUEÑO y la cabeza relativamente grande.

### enarm_voltres_c047_r2 (tratamiento · dificil)

**Ante el hallazgo de flujo diastólico REVERSO en la arteria umbilical a las 33 semanas de gestación (RCIU Estadio III de Gratacós, altísimo riesgo de muerte fetal intrauterina en días), ¿cuál es la conducta obstétrica indicada (tras completar maduración pulmonar si no se había dado)?**

- **A)** Continuar vigilancia ambulatoria cada 2 semanas hasta las 39 semanas de gestación.
- **B)** Inducir trabajo de parto vaginal prolongado con oxitocina a dosis máximas sin monitoreo.
- ✅ **C)** Hospitalización, completar esquema de maduración pulmonar con corticosteroides (betametasona/dexametasona) y FINALIZACIÓN DEL EMBARAZO POR CESÁREA (umbral recomendado SMFM/Gratacós: flujo diastólico AUSENTE en arteria umbilical -> interrumpir a las 33-34 SDG; flujo diastólico REVERSO -> interrumpir a las 30-32 SDG o al diagnóstico si ya superó 32 SDG; onda 'a' reversa en DUCTUS VENOSO -> interrupción INMEDIATA por acidemia fetal severa inminente).
- **D)** Administrar sildenafil oral y reposo absoluto en cama por 4 semanas.

**Explicación:** Cronograma de interrupción en RCIU guiado por Doppler (SMFM/Gratacós): 1) Doppler umbilical normal / PI elevado aislado -> 37-39 SDG (37 si PI >p95); 2) Flujo diastólico AUSENTE en arteria umbilical -> 33-34 SDG; 3) Flujo diastólico REVERSO en arteria umbilical -> 30-32 SDG (esta paciente ya tiene 33 SDG -> cesárea tras maduración/estabilización); 4) Ductus venoso con onda 'a' reversa o RCTG patológico -> interrupción urgente independientemente de las SDG (si viable, >=26 SDG).

**Descarte de distractores:**
- **A):** Esperar hasta las 39 SDG con flujo reverso umbilical conlleva altísimo riesgo de óbito fetal.
- **B):** Los fetos con flujo diastólico ausente o reverso tienen mínima reserva placentaria y no toleran las contracciones uterinas del trabajo de parto (requieren cesárea).
- **D):** El sildenafil no demostró beneficio y el ensayo STRIDER se suspendió por mayor hipertensión pulmonar neonatal.

### enarm_voltres_c047_r3 (prevencion · media)

**¿Qué vaso Doppler fetal es el MEJOR predictor de acidemia fetal grave y muerte intrauterina inminente en las próximas 24-48 horas (último vaso en alterarse en la cascada hipóxica de la RCIU temprana)?**

- **A)** Arteria uterina materna izquierda.
- ✅ **B)** Ductus venoso (aparición de onda 'a' ausente o REVERSA durante la sístole auricular, traduciendo falla cardíaca derecha y acidemia metabólica severa).
- **C)** Arteria radial fetal.
- **D)** Vena safena fetal.

**Explicación:** La secuencia clásica de deterioro Doppler en RCIU precoz es: 1) Aumento de resistencia en arteria umbilical -> 2) Redistribución cerebral (baja IP de ACM) -> 3) Flujo ausente/reverso en arteria umbilical -> 4) Alteración venosa (onda 'a' ausente/reversa en DUCTUS VENOSO y pulsatilidad de vena umbilical = falla cardíaca y acidemia inminente).

**Descarte de distractores:**
- **A):** Las arterias uterinas evalúan la invasión trofoblástica materna y el riesgo temprano de preeclampsia/RCIU, no la acidemia fetal aguda.
- **C):** La arteria radial fetal no forma parte del protocolo de flujometría Doppler obstétrica para evaluar bienestar fetal.
- **D):** La vena safena fetal no se utiliza para vigilar hipoxia ni acidemia en la restricción del crecimiento intrauterino.

## 48. enarm_voltres_c048 — Obstetricia · Alteraciones del Líquido Amniótico: Polihidramnios y Oligohidramnios (Secuencia de Potter)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS / Guías ACOG-SMFM Polihidramnios y Oligohidramnios · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> Se evalúan dos embarazadas en consulta de medicina materno-fetal. Paciente A (32 SDG, con diabetes mellitus gestacional mal controlada): acude por disnea materna, altura de fondo uterino de 39 cm (mayor a lo esperado para la edad gestacional) y dificultad para palpar partes fetales; ultrasonido reporta Índice de Líquido Amniótico (ILA) de 29 cm y Bolsillo Vertical Máximo (BVM) de 10.2 cm. Paciente B (28 SDG): presenta altura uterina muy por debajo de la esperada y ultrasonido con BVM de 1.1 cm (ILA 3.2 cm), ausencia bilateral de riñones fetales y vejiga vacía.

### enarm_voltres_c048_r1 (diagnostico · facil)

**¿Cuáles son los criterios ecográficos exactos (ILA y BVM) que definen POLIHIDRAMNIOS (Paciente A) y OLIGOHIDRAMNIOS (Paciente B), y cuál es la causa identificada MÁS FRECUENTE de polihidramnios?**

- ✅ **A)** Polihidramnios: ILA >=24-25 cm o BVM >=8 cm (causa global #1: idiopático ~50-60 %; causa MATERNA identificada #1: DIABETES MELLITUS mal controlada [poliuria osmótica fetal]; causas FETALES: obstrucción GI alta [atresia esofágica/duodenal] o defectos del tubo neural/anencefalia que impiden deglución); Oligohidramnios: ILA <=5 cm o BVM <2 cm.
- **B)** Polihidramnios: ILA >15 cm o BVM >4 cm; Oligohidramnios: ILA <10 cm.
- **C)** La causa fetal más frecuente de polihidramnios es la agenesia renal bilateral.
- **D)** El oligohidramnios nunca se asocia a ruptura prematura de membranas.

**Explicación:** Fisiología clave del líquido amniótico en la 2a mitad del embarazo: Producción = ORINA fetal (y líquido pulmonar); Eliminación = DEGLUCIÓN fetal. Por tanto: falla renal fetal o RPM -> OLIGOHIDRAMNIOS (BVM <2 cm o ILA <=5 cm); hiperglucemia materna (poliuria fetal) o falla de deglución (anencefalia, atresia esofágica/duodenal) -> POLIHIDRAMNIOS (BVM >=8 cm o ILA >=24 cm).

**Descarte de distractores:**
- **B):** Un ILA de 15 cm y BVM de 4 cm se encuentran completamente dentro de lo normal (ILA normal 5-24 cm; BVM normal 2-8 cm).
- **C):** La agenesia renal bilateral impide producir orina y produce ANHIDRAMNIOS/OLIGOHIDRAMNIOS severo, nunca polihidramnios.
- **D):** La RPM es precisamente la causa más frecuente de oligohidramnios agudo en el 3er trimestre.

### enarm_voltres_c048_r2 (complicacion · media)

**En la Paciente B (anhidramnios/oligohidramnios severo temprano por agenesia renal bilateral), ¿cómo se denomina el conjunto de deformidades fetales secundarias a la compresión intrauterina y cuál es la causa letal neonatal inmediata de esta secuencia?**

- **A)** Síndrome de Meigs — derrame pleural benigno.
- ✅ **B)** Secuencia de POTTER (facies aplanada con nariz en pico, implantación baja de orejas, micrognatia, deformidades de extremidades como pie equino varo y contracturas) — causa inmediata de MUERTE NEONATAL: HIPOPLASIA PULMONAR SEVERA (el líquido amniótico es indispensable para la expansión y maduración canalicular de los pulmones fetales).
- **C)** Síndrome de Sheehan — hemorragia hipofisaria.
- **D)** Secuencia de Pierre Robin — hiperplasia pulmonar.

**Explicación:** La secuencia de Potter ocurre ante cualquier causa de oligohidramnios severo prolongado en el 2o trimestre (agenesia renal bilateral, riñones poliquísticos autosómicos recesivos, valvas uretrales posteriores o RPM prolongada muy temprana). La falta de volumen amniótico impide el desarrollo alveolar normal causando HIPOPLASIA PULMONAR letal.

**Descarte de distractores:**
- **A):** Meigs es una tríada ginecológica benigna de la mujer adulta.
- **C):** Sheehan es necrosis hipofisaria materna tras hemorragia obstétrica.
- **D):** Pierre Robin es micrognatia + glosoptosis + paladar hendido sin hipoplasia pulmonar por anhidramnios.

### enarm_voltres_c048_r3 (complicacion · media)

**¿Qué dos emergencias obstétricas intraparto/postparto ocurren con frecuencia aumentada en la Paciente A con POLIHIDRAMNIOS severo (y qué fármaco está CONTRAINDICADO después de las 32 SDG si se considerara reducir el líquido)?**

- ✅ **A)** Al romperse membranas: PROLAPSO DE CORDÓN UMBILICAL y DESPRENDIMIENTO PREMATURO DE PLACENTA (por descompresión uterina súbita), y en el postparto: HEMORRAGIA POSTPARTO POR ATONÍA UTERINA (sobredistensión miometrial); fármaco contraindicado >=32 SDG: INDOMETACINA (riesgo de cierre prematuro del conducto arterioso fetal; usar amniorreducción si disnea materna severa).
- **B)** Acretismo placentario exclusivo e inversión uterina — contraindicada la insulina.
- **C)** Hipoplasia pulmonar fetal — se trata con hidratación oral materna.
- **D)** El polihidramnios severo reduce el riesgo de parto pretérmino y de atonía uterina.

**Explicación:** La sobredistensión uterina del polihidramnios predispone a parto pretérmino, distocias de presentación, prolapso de cordón/DPPNI al romperse las membranas y atonía uterina postparto. La indometacina disminuye la diuresis fetal pero está proscrita >=32 SDG por constricción/cierre del ductus arterioso.

**Descarte de distractores:**
- **B):** La insulina es precisamente el tratamiento de elección para controlar la diabetes materna que causó el polihidramnios.
- **C):** La hipoplasia pulmonar ocurre en OLIGOHIDRAMNIOS, no en polihidramnios.
- **D):** El polihidramnios AUMENTA marcadamente el riesgo de parto pretérmino y de atonía uterina.

## 49. enarm_voltres_c049 — Obstetricia · Aloinmunización Materno-Fetal Rh Sensibilizada y Doppler de Arteria Cerebral Media

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-307-10 Diagnóstico y Tratamiento de la Enfermedad Hemolítica por Isoinmunización a Rh en el Recién Nacido / ACOG · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> Femenina de 31 años, gesta 3 para 2, grupo O Rh NEGATIVO (pareja O Rh positivo), no recibió inmunoglobulina anti-D tras su segundo parto hace 3 años. Actualmente cursa embarazo de 26 semanas de gestación y su prueba de Coombs indirecto resulta POSITIVA con títulos de anticuerpos anti-D de 1:64 (por encima del título crítico >=1:16).

### enarm_voltres_c049_r1 (tratamiento · media)

**Con Coombs indirecto POSITIVO (1:64, paciente YA SENSIBILIZADA) y feto en riesgo de anemia hemolítica severa, ¿sirve administrar ahora inmunoglobulina anti-D (RhoGAM) y cuál es el método NO INVASIVO estándar de oro actual para vigilar anemia fetal moderada-grave?**

- **A)** Aplicar RhoGAM 300 mcg IM de inmediato porque revierte los anticuerpos maternos — vigilar con amniocentesis seriadas (curva de Liley) cada semana.
- ✅ **B)** La inmunoglobulina anti-D (RhoGAM) YA NO SIRVE una vez que la madre está sensibilizada (Coombs indirecto positivo; solo previene la sensibilización en Rh negativas NO sensibilizadas); el estándar de oro NO INVASIVO para detectar anemia fetal moderada-grave es la medición seriada de la VELOCIDAD PICO SISTÓLICA DE LA ARTERIA CEREBRAL MEDIA (VPS-ACM) por Doppler (anormal / sugestiva de anemia fetal moderada-severa cuando supera >1.5 MoM [múltiplos de la mediana] para la edad gestacional).
- **C)** Interrumpir el embarazo por cesárea de inmediato a las 26 semanas sin realizar Doppler.
- **D)** Administrar prednisona oral materna para eliminar los anticuerpos IgG anti-D.

**Explicación:** Doble candado clásico ENARM: 1) Una mujer Rh(-) con Coombs indirecto POSITIVO ya tiene células B de memoria produciendo IgG anti-D que cruza la placenta -> RhoGAM ya es completamente INÚTIL; 2) El Doppler de la Velocidad Pico Sistólica de la Arteria Cerebral Media (VPS-ACM >1.5 MoM: la anemia disminuye la viscosidad sanguínea y aumenta el gasto cardíaco acelerando el flujo cerebral) desplazó casi por completo a la amniocentesis (curva de Liley).

**Descarte de distractores:**
- **A):** RhoGAM solo actúa destruyendo eritrocitos fetales antes de que el sistema inmune materno se sensibilice; no sirve si el Coombs indirecto ya es positivo.
- **C):** No se interrumpe prematuramente a las 26 SDG sin confirmar anemia severa ni intentar tratamiento intrauterino.
- **D):** Los corticosteroides maternos no eliminan la hemólisis fetal mediada por IgG anti-D.

### enarm_voltres_c049_r2 (tratamiento · dificil)

**Dos semanas después (28 SDG), el Doppler fetal reporta VPS-ACM de 1.72 MoM (>1.5 MoM) con ascitis fetal incipiente (riesgo de hidrops fetalis inmune). ¿Cuál es el procedimiento diagnóstico-terapéutico indicado a esta edad gestacional (<35 SDG)?**

- ✅ **A)** Cordocentesis (muestreo percutáneo de sangre de vena umbilical) para medir hematocrito fetal y realizar TRANSFUSIÓN SANGUÍNEA INTRAUTERINA con concentrado eritrocitario O Rh NEGATIVO, desleucocitado, irradiado, CMV negativo y de alto hematocrito (~75-80 %) si el hematocrito fetal es <30 %.
- **B)** Transfusión intrauterina con sangre AB Rh positivo.
- **C)** Transfusión a la madre de sangre O negativo para que pase por la placenta.
- **D)** Conducta expectante hasta las 40 semanas.

**Explicación:** Ante VPS-ACM >1.5 MoM antes de las 34-35 SDG, se confirma la anemia mediante cordocentesis y en el mismo acto se realiza transfusión intrauterina en vena umbilical con concentrado eritrocitario O Rh NEGATIVO irradiado/desleucocitado (que no es destruido por los anticuerpos maternos anti-D), previniendo hidrops y óbito hasta alcanzar madurez (>=35-37 SDG).

**Descarte de distractores:**
- **B):** Transfundir sangre Rh positivo desencadenaría hemólisis fetal fulminante inmediata por los anti-D maternos.
- **C):** Los eritrocitos transfundidos a la madre NO cruzan la barrera placentaria hacia el feto.
- **D):** Esperar hasta las 40 semanas con VPS-ACM de 1.72 MoM y ascitis lleva a hidrops severo y muerte intrauterina.

### enarm_voltres_c049_r3 (estudio_inicial · media)

**Para prevenir la sensibilización en futuras pacientes Rh negativas NO sensibilizadas que sufren trauma abdominal, DPPNI o parto con hemorragia fetomaterna masiva (>30 mL de sangre fetal total = dosis cubierta por 1 ámpula de 300 mcg de RhoGAM), ¿qué prueba de laboratorio cuantifica el volumen de eritrocitos fetales en circulación materna para calcular dosis adicionales de inmunoglobulina anti-D?**

- ✅ **A)** Prueba de Kleihauer-Betke (elución ácida: los eritrocitos fetales con HbF resisten el ácido y se tiñen de rosa brillante, permitiendo cuantificar la hemorragia fetomaterna y ajustar dosis extra de RhoGAM).
- **B)** Prueba de Apt-Downey.
- **C)** Prueba de Coombs directo en sangre materna.
- **D)** Prueba de cristalización en helecho.

**Explicación:** Una dosis estándar de 300 mcg de inmunoglobulina anti-D neutraliza hasta 30 mL de sangre fetal total (15 mL de eritrocitos fetales). Ante sospecha de hemorragia fetomaterna mayor (trauma, DPPNI, versión externa, óbito), la prueba de Kleihauer-Betke (o citometría de flujo) cuantifica la sangre fetal en sangre materna para calcular viales adicionales.

**Descarte de distractores:**
- **B):** La prueba de Apt distingue si un sangrado vaginal/gástrico neonatal contiene sangre fetal (HbF resistente a álcali) vs sangre materna deglutida (ej. en vasa previa).
- **C):** El Coombs directo se realiza en los eritrocitos del recién nacido; en la madre se busca Coombs indirecto (anticuerpos en suero).
- **D):** La cristalización en helecho diagnostica ruptura prematura de membranas.

## 50. enarm_voltres_c050 — Obstetricia Urgencias · Prolapso de Cordón Umbilical, Vasa Previa y Ruptura Uterina

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS / Guías ACOG Emergencias Intraparto (Prolapso de Cordón, Vasa Previa y Ruptura Uterina) · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 29 años en trabajo de parto activo (39 SDG, dilatación 6 cm, presentación cefálica aún alta/móvil -2 y polihidramnios leve) presenta ruptura espontánea de membranas seguida inmediatamente de una bradicardia fetal súbita y sostenida de 65 lpm. Al realizar tacto vaginal urgente se palpa un asa de cordón umbilical pulsátil delante de la cabeza fetal dentro de la vagina (prolapso franco de cordón umbilical).

### enarm_voltres_c050_r1 (tratamiento · facil)

**¿Cuál es la maniobra INMEDIATA obligatoria mientras se traslada a la paciente a quirófano para CESÁREA DE EMERGENCIA (y qué maniobra está CONTRAINDICADA)?**

- **A)** Intentar reintroducir manualmente el cordón umbilical dentro del útero y esperar parto vaginal.
- ✅ **B)** Mantener la mano enguantada dentro de la vagina ELEVANDO CONTINUAMENTE LA PRESENTACIÓN FETAL (alejando la cabeza del cordón para descomprimirlo) sin retirar la mano hasta que el feto sea extraído por CESÁREA DE EMERGENCIA, colocando a la madre en posición genupectoral o Trendelenburg (y/o llenado vesical retrógrado con 500 mL de NaCl 0.9 % y suspender oxitocina); NUNCA manipular ni intentar reintroducir el cordón (provoca vasoespasmo umbilical mortal).
- **C)** Traccionar suavemente el cordón hacia afuera y aplicar oxitocina a dosis máxima.
- **D)** Solicitar ultrasonido Doppler formal para confirmar ausencia de latido antes de activar quirófano.

**Explicación:** El prolapso de cordón umbilical produce asfixia fetal aguda por compresión mecánica y vasoespasmo. El médico que lo palpa NO retira su mano de la vagina: empuja firmemente hacia arriba la presentación fetal descomprimiendo el cordón (más posición genupectoral/Trendelenburg y tocólisis de rescate si hipertonía) hasta la extracción inmediata por cesárea emergente (salvo dilatación completa de 10 cm en estación baja donde un parto instrumentado sea aún más rápido).

**Descarte de distractores:**
- **A):** Intentar empujar el cordón de vuelta dentro del útero desencadena vasoespasmo severo de los vasos umbilicales.
- **C):** Traccionar el cordón y dar oxitocina acelera la muerte fetal por hipoxia.
- **D):** El diagnóstico es clínico al tacto; perder minutos en ultrasonido resulta en muerte o parálisis cerebral severa.

### enarm_voltres_c050_r2 (diagnostico · media)

**En otra paciente con inserción velamentosa de cordón que inmediatamente al romperse las membranas (amniotomía o espontánea) presenta sangrado transvaginal rojo brillante INDOLORO acompañado de BRADIACARDIA FETAL SÚBITA o patrón sinusoidal (exanguinación fetal aguda en minutos), ¿cuál es el diagnóstico y la conducta inmediata?**

- **A)** Placenta previa marginal — conducta expectante con reposo.
- ✅ **B)** VASA PREVIA ROTA (vasos sanguíneos FETALES desprotegidos cruzando las membranas sobre el orificio cervical interno -> al romperse membranas el feto se desangra rápidamente; sangre de origen FETAL demostrable por prueba de Apt si hubiera tiempo, aunque en emergencia clínica NUNCA se espera laboratorio) -> CESÁREA DE EMERGENCIA INMEDIATA y reanimación neonatal con volumen/sangre (cuando se diagnostica prenatalmente por USG Doppler color -> cesárea programada a las 34-37 SDG antes del trabajo de parto).
- **C)** Desprendimiento prematuro de placenta — útero leñoso hipertónico con dolor intenso.
- **D)** Desgarro cervical benigno — observación y sutura en consultorio.

**Explicación:** Tríada patognomónica de Vasa Previa rota: 1) Ruptura de membranas + 2) Sangrado vaginal INDOLORO + 3) Bradicardia fetal/trazo sinusoidal súbito (mortalidad fetal >60 % si no se opera en minutos porque el volumen sanguíneo total de un feto de término es de apenas ~250-300 mL).

**Descarte de distractores:**
- **A):** En placenta previa el sangrado es MATERNO y rara vez produce bradicardia/patrón sinusoidal instantáneo justo al romper membranas.
- **C):** En DPPNI hay dolor abdominal intenso e hipertonía uterina ('útero de Couvelaire/leñoso'), no sangrado indoloro tras amniotomía.
- **D):** Un desgarro cervical no explica sangrado sincronizado con amniotomía y exanguinación fetal súbita.

### enarm_voltres_c050_r3 (diagnostico · media)

**En una paciente con antecedente de cesárea previa en prueba de trabajo de parto (TOLAC) que recibió misoprostol indebidamente y presenta súbitamente dolor abdominal desgarrador, cese abrupto de las contracciones uterinas, pérdida de la estación de la presentación fetal (la cabeza asciende al tacto), palpación fácil de partes fetales bajo la piel abdominal, bradicardia fetal severa e hipotensión materna, ¿cuál es el diagnóstico y el factor de riesgo iatrogénico clave?**

- **A)** Trabajo de parto precipitado normal.
- **B)** Distocia de hombros — signo de la tortuga.
- ✅ **C)** RUPTURA UTERINA (emergencia quirúrgica absoluta -> LAPAROTOMÍA DE EMERGENCIA inmediata para extracción fetal y reparación uterina o histerectomía) — el MISOPROSTOL (prostaglandina E1) está ESTRICTAMENTE CONTRAINDICADO para maduración cervical/inducción en mujeres con CESÁREA PREVIA o cirugía uterina transmural por multiplicar el riesgo de ruptura uterina.
- **D)** Embolia de líquido amniótico — ausencia de dolor abdominal y CID pura.

**Explicación:** La pérdida súbita de la estación fetal (ascenso de la presentación) + desaparición de la dinámica uterina + bradicardia fetal aguda + choque materno en una paciente con cicatriz uterina confirman RUPTURA UTERINA. Candado obstétrico absoluto: NUNCA usar misoprostol en pacientes con cesárea previa (y una cesárea clásica/corporal vertical previa contraindica por completo el intento de parto vaginal TOLAC).

**Descarte de distractores:**
- **A):** Las contracciones cesan abruptamente y el feto se extruye a cavidad abdominal, opuesto a un parto precipitado.
- **B):** La distocia de hombros ocurre tras la salida de la cabeza fetal en el expulsivo ('signo de la tortuga').
- **D):** La embolia de líquido amniótico cursa con colapso cardiorrespiratorio súbito, hipoxia severa y CID, sin ascenso de la presentación ni partes fetales extrauterinas.

## 51. enarm_voltres_c051 — Ginecología Endocrina · Amenorrea Primaria (Rokitansky vs Síndrome de Morris vs Turner vs Himen Imperforado)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS / Guía ACOG-ASRM Diagnóstico y Manejo de la Amenorrea Primaria · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

> Se evalúan dos adolescentes de 17 años por ausencia completa de menarca (amenorrea primaria), ambas con desarrollo mamario normal (Tanner V) y vagina corta en fondo de saco ciego con ausencia de útero en ultrasonido pélvico. Paciente 1: presenta vello púbico y axilar normales, ovarios bilaterales normales, niveles femeninos normales de testosterona y cariotipo 46,XX. Paciente 2: presenta ausencia completa de vello púbico y axilar, masas inguinales bilaterales (testículos no descendidos), testosterona sérica en rango masculino adulto y cariotipo 46,XY.

### enarm_voltres_c051_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico exacto de la Paciente 1 (46,XX) y de la Paciente 2 (46,XY) respectivamente?**

- **A)** Paciente 1: Síndrome de Turner (45,X); Paciente 2: Síndrome de Kallmann.
- **B)** Paciente 1: Himen imperforado; Paciente 2: Hiperplasia suprarrenal congénita.
- ✅ **C)** Paciente 1: Síndrome de MAYER-ROKITANSKY-KÜSTER-HAUSER [MRKH] (agenesia mülleriana congénita — 46,XX, ovarios funcionantes, vello normal, SIN útero ni 2/3 superiores de vagina; buscar malformaciones renales y vertebrales asociadas); Paciente 2: Síndrome de INSENSIBILIDAD COMPLETA A ANDRÓGENOS [Síndrome de Morris] (46,XY, mutación recesiva ligada al X del receptor de andrógenos -> los testículos producen testosterona que aromatiza a estrógenos desarrollando mamas, y producen hormona antimülleriana [AMH] que elimina el útero, pero sin vello sexual por insensibilidad androgénica).
- **D)** Paciente 1: Síndrome de Morris; Paciente 2: Síndrome de Rokitansky.

**Explicación:** Comparación dorada ENARM de Amenorrea Primaria CON mamas desarrolladas y SIN útero: 1) Rokitansky (MRKH) = 46,XX, vello púbico/axilar NORMAL, testosterona femenina normal, ovarios normales (asociado a agenesia renal unilateral/riñón pélvico); 2) Morris (Insensibilidad Completa a Andrógenos) = 46,XY, SIN vello púbico/axilar, testosterona en rango masculino, testículos inguinales/abdominales.

**Descarte de distractores:**
- **A):** Tanto Turner (disgenesia gonadal 45,X -> FSH alta) como Kallmann (hipogonadismo hipogonadotrópico con anosmia -> FSH baja) cursan SIN desarrollo mamario (infantilismo sexual) y SÍ tienen útero.
- **B):** El himen imperforado tiene útero normal distendido por sangre retenida (hematocolpos/hematómetra) y dolor pélvico cíclico mensual con membrana himeneal azulada abombada.
- **D):** Invierte exactamente ambos síndromes.

### enarm_voltres_c051_r2 (tratamiento · media)

**En la Paciente 2 con Síndrome de Insensibilidad Completa a Andrógenos (Morris, 46,XY), ¿qué procedimiento quirúrgico oncopreventivo está indicado y en qué MOMENTO debe realizarse?**

- ✅ **A)** Gonadectomía (orquiectomía) profiláctica bilateral DESPUÉS de completar la pubertad (para permitir el desarrollo puberal natural y ganancia ósea por aromatización de andrógenos a estrógenos, previniendo posteriormente el riesgo de degeneración maligna a gonadoblastoma/disgerminoma en testículos criptorquídicos), seguida de terapia hormonal de reemplazo con ESTRÓGENOS SOLOS (no requiere progestágeno porque carece de útero).
- **B)** Gonadectomía neonatal obligatoria a los 7 días de vida seguida de estrógeno + progestágeno.
- **C)** Administración de testosterona IM para inducir menstruaciones.
- **D)** No requiere vigilancia ni cirugía gonadal porque los testículos intraabdominales nunca malignizan.

**Explicación:** En el síndrome de Morris el riesgo de tumor de células germinales antes de la pubertad es muy bajo (<1 %), por lo que se dejan las gónadas hasta completar el desarrollo mamario y talla puberal, y luego se realiza gonadectomía bilateral seguida de estrógenos solos (sin progestágeno al no haber útero).

**Descarte de distractores:**
- **B):** Retirar las gónadas al nacer priva a la paciente del desarrollo puberal espontáneo, y dar progestágeno es innecesario sin útero.
- **C):** La paciente tiene insensibilidad total al receptor de andrógenos y carece de útero, por lo que jamás menstruará.
- **D):** Los testículos retenidos intrabdominales tienen riesgo acumulado significativo de tumor germinal en la adultez.

### enarm_voltres_c051_r3 (diagnostico · facil)

**¿Cuál es la causa MÁS FRECUENTE global de Amenorrea Primaria en una adolescente que se presenta SIN desarrollo mamario (Tanner I), talla baja, cuello alado, útero presente pequeño y FSH marcadamente elevada (>40 mUI/mL) (hipogonadismo hipergonadotrópico)?**

- **A)** Síndrome de Kallmann (FSH baja + anosmia).
- ✅ **B)** Disgenesia gonadal — específicamente SÍNDROME DE TURNER (cariotipo 45,X o mosaicismo, causa #1 global de amenorrea primaria ~40-50 %; ovarios en cintilla fibrosa; siempre solicitar ecocardiograma por coartación de aorta/válvula bicúspide y USG renal por riñón en herradura).
- **C)** Síndrome de Asherman.
- **D)** Prolactinoma hipofisario.

**Explicación:** La disgenesia gonadal (principalmente Síndrome de Turner 45,X) representa la causa #1 de amenorrea primaria: ausencia de folículos -> estrógenos muy bajos -> sin mamas -> FSH/LH altísimas por falta de retroalimentación negativa.

**Descarte de distractores:**
- **A):** El síndrome de Kallmann (falla de migración de neuronas GnRH + bulbos olfatorios) cursa con FSH/LH BAJAS (hipogonadismo hipogonadotrópico) y anosmia.
- **C):** Asherman es causa adquirida de amenorrea SECUNDARIA por sinequias intrauterinas.
- **D):** Un prolactinoma suprime GnRH y FSH/LH (hipogonadotrópico).

## 52. enarm_voltres_c052 — Ginecología Endocrina · Amenorrea Secundaria (Síndrome de Asherman, Síndrome de Sheehan y Pruebas Hormonales)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS / Guía ASRM Evaluación de la Amenorrea Secundaria · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

> Femenina de 30 años acude por ausencia de menstruación de 8 meses de evolución que inició inmediatamente después de un legrado uterino instrumental vigoroso realizado por retención de restos placentarios con endometritis postparto. Refiere haber dado lactancia normalmente sin síntomas de hipotiroidismo ni bochornos. Prueba de embarazo (beta-hCG) negativa, TSH normal, prolactina normal, FSH y estradiol en rangos normales. Se realiza prueba de reto con progestágeno (medroxiprogesterona 10 mg x 10 días) resultando NEGATIVA (sin sangrado), seguida de prueba secuencial de estrógeno + progestágeno que también resulta NEGATIVA (sin sangrado).

### enarm_voltres_c052_r1 (diagnostico · facil)

**Ante el antecedente de legrado uterino vigoroso + falla de sangrado incluso tras administrar estrógeno + progestágeno exógenos (prueba estrógeno-progestágeno NEGATIVA), ¿cuál es el diagnóstico, el estudio estándar de oro confirmatorio y el tratamiento?**

- **A)** Síndrome de ovario poliquístico — metformina oral.
- ✅ **B)** Síndrome de ASHERMAN (adherencias/sinequias intrauterinas por lesión de la capa basal del endometrio) — estándar de oro diagnóstico y terapéutico: HISTEROSCOPÍA con lisis de sinequias (seguida de balón intrauterino/DIU temporal y estrógenos a dosis altas para regenerar endometrio).
- **C)** Insuficiencia ovárica prematura — FSH siempre >40 mUI/mL.
- **D)** Síndrome de Sheehan — RM hipofisaria.

**Explicación:** Algoritmo clásico de Amenorrea Secundaria: 1) SIEMPRE descartar EMBARAZO primero (causa #1 global) -> 2) Medir TSH, Prolactina y FSH -> 3) Prueba de reto con progestágeno: si sangra = anovulación con estrógenos normales (SOP); si NO sangra -> dar estrógeno + progestágeno: si sangra = falta de estrógenos (hipogonadismo central u ovárico); si NO sangra pese a estrógeno+progestágeno = defecto anatómico del tracto de salida/endometrio (Síndrome de Asherman).

**Descarte de distractores:**
- **A):** En el SOP la prueba con progestágeno solo resulta POSITIVA (sangra al retirar la progestina) porque el endometrio está estrogenizado.
- **C):** En falla ovárica prematura la FSH está >25-40 mUI/mL y SÍ hay sangrado al administrar estrógeno + progestágeno exógenos.
- **D):** En el síndrome de Sheehan hay agalactia (incapacidad de lactar) y panhipopituitarismo; además el útero sano SÍ sangra con estrógeno + progestágeno.

### enarm_voltres_c052_r2 (diagnostico · facil)

**En contraste, una mujer de 29 años que sufrió una hemorragia postparto masiva con choque hipovolémico severo hace 5 meses acude porque fue incapaz de producir leche materna desde el parto (agalactia), presenta amenorrea secundaria persistente, astenia extrema, intolerancia al frío, pérdida del vello axilar/púbico e hipotensión ortostática (FSH, LH, TSH, ACTH y prolactina BAJAS). ¿Cuál es el diagnóstico y en qué ORDEN se reemplazan sus hormonas?**

- **A)** Síndrome de Asherman — histeroscopía.
- ✅ **B)** Síndrome de SHEEHAN (necrosis isquémica de la adenohipófisis hipertrofiada del embarazo por hipotensión severa postparto -> panhipopituitarismo; signo más temprano: AGALACTIA) — orden obligatorio de reposición: 1o GLUCOCORTICOIDES (hidrocortisona) ANTES de iniciar 2o LEVOTIROXINA (para no precipitar crisis adrenal fatal) + posteriormente estrógeno/progestágeno.
- **C)** Tiroiditis subaguda de De Quervain — AINE únicamente.
- **D)** Tumor hipofisario productor de prolactina — cabergolina.

**Explicación:** La glándula hipófisis aumenta casi al doble durante la gestación y se vuelve sumamente vulnerable al infarto isquémico ante hemorragia postparto grave (Síndrome de Sheehan). Su primer signo es la incapacidad para lactar (prolactina baja), seguido de amenorrea, hipotiroidismo e insuficiencia adrenal secundaria. SIEMPRE se inicia hidrocortisona ANTES de levotiroxina.

**Descarte de distractores:**
- **A):** En Asherman la hipófisis funciona normalmente (lactancia normal, prolactina/TSH/ACTH normales).
- **C):** La tiroiditis subaguda produce dolor cervical y tirotoxicosis inicial, no agalactia ni panhipopituitarismo.
- **D):** En el prolactinoma la prolactina está muy ALTA con galactorrea, opuesto a la agalactia con prolactina indetectable de Sheehan.

### enarm_voltres_c052_r3 (diagnostico · media)

**En una atleta corredora de maratón de 22 años con IMC de 17.4 kg/m2, amenorrea secundaria de 9 meses, prueba de embarazo negativa, TSH y prolactina normales, FSH/LH BAJAS y estradiol bajo ('Tríada de la Atleta Femenina': baja disponibilidad energética + disfunción menstrual + baja densidad mineral ósea), ¿cuál es el diagnóstico fisiopatológico y el tratamiento fundamental?**

- ✅ **A)** Amenorrea Hipotalámica Funcional (supresión de la secreción pulsátil de GnRH por déficit calórico/estrés/ejercicio excesivo) — pilar terapéutico: restaurar balance energético (aumentar aporte calórico y disminuir intensidad del ejercicio para recuperar peso normal), soporte nutricional con calcio/vitamina D y considerar estrógeno transdérmico + progestina cíclica si no recupera menstruación para proteger masa ósea.
- **B)** Insuficiencia ovárica prematura autoinmune — FSH >60 mUI/mL.
- **C)** Síndrome de ovario poliquístico — FSH/LH altas con obesidad.
- **D)** Tratamiento definitivo con cirugía transesfenoidal.

**Explicación:** El déficit energético crónico (atletas, anorexia, estrés intenso) suprime la leptina y la pulsatilidad hipotalámica de GnRH causando hipogonadismo hipogonadotrópico (FSH/LH bajas) y pérdida acelerada de masa ósea (fracturas por estrés). La restauración calórica y ganancia ponderal es la intervención primordial.

**Descarte de distractores:**
- **B):** La insuficiencia ovárica prematura tiene FSH muy ELEVADA, no baja.
- **C):** En el SOP no hay déficit calórico con IMC 17.4 ni hipogonadismo hipogonadotrópico.
- **D):** Es un trastorno funcional reversible sin tumor hipofisario.

## 53. enarm_voltres_c053 — Ginecología · Miomatosis Uterina (Clasificación FIGO 0-8, Degeneración Roja) vs Adenomiosis

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-082-08 Diagnóstico y Tratamiento de Miomatosis Uterina / Clasificación FIGO PALM-COEIN · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

> Se evalúan dos pacientes en consulta de ginecología por sangrado menstrual abundante (hipermenorrea) y anemia ferropénica. Paciente A (36 años, nulípara con deseo de fertilidad): ultrasonido transvaginal muestra un útero con un nódulo bien delimitado de 3.2 cm que protruye >80 % hacia el interior de la cavidad endometrial deformándola (FIGO tipo 1). Paciente B (44 años, gesta 4 para 4, paridad satisfecha): refiere dismenorrea intensa progresiva y sangrado abundante; a la exploración se palpa un útero aumentado de tamaño de forma DIFUSA, GLOBOSA, simétrica y blando-doloroso ('útero en balón' equivalente a 11 SDG) sin nódulos focales delimitados, con zona de unión miometrial engrosada >12 mm en RM.

### enarm_voltres_c053_r1 (tratamiento · media)

**En la Paciente A (mioma SUBMUCOSO FIGO tipo 1 de 3.2 cm con deseo de fertilidad — localización de miomas que MÁS produce sangrado uterino abundante e infertilidad), ¿cuál es el tratamiento quirúrgico conservador de PRIMERA ELECCIÓN?**

- **A)** Histerectomía total abdominal inmediata.
- ✅ **B)** Miomectomía HISTEROSCÓPICA (resección transcervical por histeroscopía — estándar de oro para miomas submucosos FIGO 0, 1 y selectos tipo 2 <4-5 cm, preservando útero y fertilidad con mínima morbilidad).
- **C)** Embolización de arterias uterinas como primera línea absoluta en nulíparas que desean embarazo inmediato.
- **D)** Biopsia de ovario bilateral.

**Explicación:** Los miomas (leiomiomas) son los tumores pélvicos benignos más frecuentes de la mujer; los INTRAMURALES son los más comunes en frecuencia, pero los SUBMUCOSOS (FIGO 0, 1, 2) son los que MÁS causan sangrado abundante, anemia e infertilidad. Su tratamiento conservador estándar en mujeres con deseo reproductivo es la miomectomía histeroscópica.

**Descarte de distractores:**
- **A):** La histerectomía es el tratamiento definitivo únicamente en pacientes con paridad satisfecha y síntomas refractarios.
- **C):** La embolización de arterias uterinas se reserva habitualmente para pacientes sin deseo de fertilidad futura (riesgo de insuficiencia ovárica, anomalías placentarias y aborto).
- **D):** Los ovarios no son la fuente del sangrado estructural.

### enarm_voltres_c053_r2 (diagnostico · facil)

**¿Cuál es el diagnóstico de la Paciente B (multípara >40 años, dismenorrea severa + sangrado abundante + útero difusamente aumentado, globoso y doloroso, zona de unión >12 mm en RM) y su tratamiento definitivo en paridad satisfecha?**

- ✅ **A)** Adenomiosis (presencia ectópica de glándulas y estroma endometriales dentro del MIOMETRIO — tratamiento médico conservador inicial: DIU liberador de levonorgestrel [DIU-LNG, 1a línea médica], AINE o progestinas; tratamiento DEFINITIVO curativo en paridad satisfecha refractaria: HISTERECTOMÍA).
- **B)** Endometrioma ovárico aislado — ooforectomía bilateral.
- **C)** Pólipo endocervical simple — polipectomía en consultorio.
- **D)** Sarcoma uterino en el 100 % de los úteros globosos.

**Explicación:** La adenomiosis ('endometriosis interna') se diferencia clásicamente de los miomas porque produce un útero SIMÉTRICAMENTE agrandado, globoso y blando-doloroso (frente al útero irregular, nodular y firme de la miomatosis). El DIU-LNG es excelente opción médica conservadora y la histerectomía es curativa en paridad satisfecha.

**Descarte de distractores:**
- **B):** El endometrioma es una masa anexial quística ('quiste de chocolate'), no un agrandamiento uterino globoso difuso.
- **C):** Un pólipo endocervical no agranda difusamente el cuerpo uterino a 11 SDG ni engrosa la zona de unión miometrial.
- **D):** El leiomiosarcoma (<0.5 %) se sospecha ante crecimiento RÁPIDO de una masa uterina en una mujer POSMENOPÁUSICA.

### enarm_voltres_c053_r3 (complicacion · media)

**Si una embarazada de 22 semanas con un mioma intramural conocido de 7 cm acude a urgencias por dolor abdominal focal agudo intenso sobre el mioma, febrícula (37.8 °C) y leucocitosis leve, con bienestar fetal normal y sin datos de abdomen agudo quirúrgico (Degeneración Roja o Carnosa del mioma por infarto hemorrágico rápido durante el embarazo), ¿cuál es el manejo de primera elección?**

- **A)** Miomectomía quirúrgica inmediata durante el embarazo (riesgo mínimo de sangrado).
- ✅ **B)** Manejo CONSERVADOR hospitalario: reposo, hidratación y ANALGESIA (paracetamol y/o cursos breves de AINE por <48 h solo si <32 SDG, u opioides cortos si es severo) — EVITAR MIOMECTOMÍA DURANTE EL EMBARAZO por altísimo riesgo de hemorragia incoercible y pérdida fetal (el cuadro resuelve espontáneamente en 1-2 semanas).
- **C)** Interrupción inmediata del embarazo por cesárea a las 22 SDG.
- **D)** Embolización arterial uterina urgente durante la gestación.

**Explicación:** La degeneración roja (infarto venoso hemorrágico por crecimiento rápido dependiente de estrógenos) es la complicación típica de los miomas en el embarazo (la degeneración más frecuente fuera del embarazo es la hialina). Su manejo es estrictamente CONSERVADOR con analgesia y reposo; operar un mioma en un útero gestante hipervascularizado conlleva riesgo catastrófico de hemorragia e histerectomía obstétrica.

**Descarte de distractores:**
- **A):** La miomectomía intraparto o durante el embarazo está contraindicada salvo torsión de mioma pediculado subseroso con necrosis.
- **C):** No existe indicación de interrumpir un embarazo de 22 SDG por degeneración roja benigna.
- **D):** La embolización arterial uterina está absolutamente contraindicada durante el embarazo (isquemia placentaria fatal).

## 54. enarm_voltres_c054 — Ginecología · Abordaje Integral de la Pareja Infértil

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-621-13 Diagnóstico de la Pareja Infértil y Tratamiento con Técnicas de Baja Complejidad / OMS 2021 · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

> Pareja acude a consulta de biología de la reproducción por imposibilidad para lograr embarazo tras 14 meses de relaciones sexuales regulares (2-3 veces/semana) sin método anticonceptivo. Ella tiene 31 años con ciclos regulares de 28 días; él tiene 33 años sin cirugías previas.

### enarm_voltres_c054_r1 (diagnostico · facil)

**¿A partir de cuántos meses de relaciones sin protección se define infertilidad y se inicia el estudio diagnóstico en mujeres <35 años frente a mujeres >=35 años (y cuáles son los 3 estudios iniciales básicos obligatorios de la pareja)?**

- **A)** Se esperan siempre 36 meses sin importar la edad de la mujer.
- ✅ **B)** <35 años: tras 12 meses; >=35 años: tras 6 meses (y de inmediato en >40 años o con factores obvios como oligoamenorrea/enfermedad tubaria); 3 pilares diagnósticos iniciales básicos: 1) ESPERMATOBIOSCOPÍA en el varón (tras 2-7 días de abstinencia — factor masculino presente en ~30-40 %), 2) Confirmación de OVULACIÓN (progesterona sérica en fase lútea media día 21 >3-10 ng/mL) y reserva ovárica (AMH/recuento folículos antrales) y 3) Permeabilidad tubaria mediante HISTEROSALPINGOGRAFÍA (HSG).
- **C)** El estudio se inicia únicamente en la mujer durante 2 años antes de evaluar al hombre.
- **D)** El primer estudio obligatorio en toda pareja infértil es la laparoscopía diagnóstica.

**Explicación:** La infertilidad se aborda SIEMPRE en pareja (factor masculino ~30-40 %, ovulatorio ~25 %, tuboperitoneal ~20-30 %, inexplicada ~15 %). Por declive acelerado de la reserva ovárica, en mujeres >=35 años se inicia evaluación a los 6 meses. Los tres pilares iniciales no invasivos son espermatobioscopía, evaluación ovulatoria/reserva ovárica (AMH) y HSG.

**Descarte de distractores:**
- **A):** Esperar 36 meses desperdicia tiempo reproductivo crítico.
- **C):** Evaluar al varón desde el inicio con espermatobioscopía (estudio sencillo, barato y no invasivo) evita procedimientos innecesarios en la mujer.
- **D):** La laparoscopía es invasiva y se reserva para sospecha de endometriosis severa o patología tubaria documentada.

### enarm_voltres_c054_r2 (estudio_inicial · media)

**Según los criterios de referencia de la OMS para la espermatobioscopía normal, ¿cuáles son los valores mínimos normales aproximados de concentración espermática, movilidad total y morfología normal (criterios estrictos de Kruger)?**

- ✅ **A)** Volumen >=1.4-1.5 mL, concentración >=15-16 millones/mL, movilidad total >=40-42 % (progresiva >=30-32 %) y morfología normal >=4 % (si resulta anormal, repetir una segunda muestra en 4-12 semanas antes de emitir diagnóstico definitivo).
- **B)** Concentración >=100 millones/mL y morfología normal >=80 %.
- **C)** Volumen >=10 mL y movilidad progresiva >=90 %.
- **D)** Una sola muestra alterada confirma azoospermia irreversible.

**Explicación:** Valores OMS (5a/6a ed.): volumen >=1.4-1.5 mL, concentración >=15-16 millones/mL, movilidad total >=40-42 % (progresiva >=30-32 %), morfología estricta >=4 %. Porque la espermatogénesis tarda ~72 días y factores agudos (fiebre) alteran transitoriamente la muestra, toda anomalía se confirma con una 2a espermatobioscopía.

**Descarte de distractores:**
- **B):** Esos valores superan por mucho el percentil 5 de referencia de varones fértiles (morfología estricta normal es >=4 %, no 80 %).
- **C):** El volumen seminal normal promedio es 1.5 a 5 mL, no >=10 mL.
- **D):** Siempre debe repetirse una espermatobioscopía anormal (tras 4-12 semanas) antes de establecer infertilidad masculina definitiva.

### enarm_voltres_c054_r3 (tratamiento · media)

**Si la histerosalpingografía demuestra obstrucción tubaria bilateral proximal/distal severa (hidrosálpinx bilateral) en esta paciente con antecedente de EPI previa, ¿cuál es la técnica de reproducción asistida indicada de elección (y qué se recomienda hacer con un hidrosálpinx visible por ultrasonido antes de la transferencia)?**

- **A)** Inducción de ovulación con citrato de clomifeno e inseminación intrauterina (IIU).
- ✅ **B)** Fertilización In Vitro (FIV) — es el tratamiento de elección ante factor tubario bilateral severo (o factor masculino severo); si existe HIDROSÁLPINX visible en ultrasonido se indica SALPINGECTOMÍA laparoscópica previa a la FIV porque el líquido tóxico del hidrosálpinx reduce en un 50 % la implantación embrionaria.
- **C)** Coito programado con letrozol durante 12 ciclos.
- **D)** Administración crónica de metotrexato.

**Explicación:** La inseminación intrauterina (IIU) requiere al menos UNA trompa de Falopio permeable y un recuento móvil adecuado. Ante obstrucción tubaria bilateral severa, la FIV sortea completamente las trompas, y la salpingectomía previa en caso de hidrosálpinx duplica las tasas de embarazo vivo.

**Descarte de distractores:**
- **A):** Sin trompas permeables, la IIU y el coito programado tienen tasa de éxito cercana a 0 % y alto riesgo de ectópico.
- **C):** El letrozol induce ovulación (1a línea en SOP), pero no destapa trompas obstruidas.
- **D):** El metotrexato es antimetabolito/teratogénico usado en embarazo ectópico, no en infertilidad.

## 55. enarm_voltres_c055 — Ginecología · Patología Vulvar (Absceso de Bartholin, Liquen Escleroso, Cáncer de Vulva) y Teratoma Ovárico

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-581-12 Diagnóstico y Tratamiento de Quiste y Absceso de la Glándula de Bartholin / GPC Patología Vulvar · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** —

> Se presentan dos pacientes en la consulta de ginecología. Paciente 1 (femenina de 26 años): acude por dolor vulvar agudo pulsátil incapacitante al caminar y sentarse de 3 días; a la exploración se observa una tumoración de 4 cm eritematosa, caliente, tensa y fluctuante en la región posterolateral del vestíbulo vaginal (a las 5 horas del reloj) compatible con absceso de glándula de Bartholin. Paciente 2 (femenina posmenopáusica de 68 años): consulta por prurito vulvar crónico intenso de 2 años; presenta piel vulvar blanquecina, fina y arrugada ('papel de cigarrillo') en distribución en 'reloj de arena / figura en 8' alrededor de vulva y ano, con borramiento de labios menores.

### enarm_voltres_c055_r1 (tratamiento · facil)

**¿Cuál es el tratamiento definitivo de primera elección en la Paciente 1 (absceso de Bartholin sintomático de 4 cm) para drenar y evitar recurrencias (y qué precaución oncológica aplica si fuera una mujer >=40 años)?**

- **A)** Aspiración simple con aguja fina únicamente (tasa de recurrencia mínima).
- ✅ **B)** Incisión y drenaje seguido de colocación de CATÉTER DE WORD (por 4-6 semanas para crear un nuevo conducto epitelizado) o MARSUPIALIZACIÓN quirúrgica (la incisión simple sin drenaje/marsupialización tiene altísima recurrencia); en mujeres >=40 años con masa en glándula de Bartholin es OBLIGATORIA la BIOPSIA/ESCISIÓN para descartar ADENOCARCINOMA de glándula de Bartholin.
- **C)** Antibióticos orales en monoterapia sin drenar el absceso fluctuante.
- **D)** Vulvectomía radical inmediata a los 26 años.

**Explicación:** Un absceso de Bartholin sintomático requiere drenaje efectivo con creación de tracto fistuloso epitelizado mediante catéter de Word o marsupialización (los antibióticos solos no curan un absceso cerrado y solo se agregan si hay celulitis circundante, fiebre o sospecha de SARM/ITS). Candado oncológico: en >=40 años siempre biopsiar/excluir carcinoma de Bartholin.

**Descarte de distractores:**
- **A):** La punción-aspiración simple y la incisión sin catéter/marsupialización cierran en días provocando recurrencia masiva.
- **C):** Un absceso fluctuante de 4 cm requiere drenaje físico obligatorio.
- **D):** La vulvectomía radical se reserva exclusivamente para cáncer invasor de vulva confirmado.

### enarm_voltres_c055_r2 (tratamiento · media)

**En la Paciente 2 (posmenopáusica de 68 años con piel en 'papel de cigarrillo' en figura en 8 y prurito crónico = Liquen Escleroso Vulvar), ¿cuál es el tratamiento médico de PRIMERA ELECCIÓN y hacia qué neoplasia maligna predispone si no se controla (haciendo obligatoria la biopsia de toda zona indurada, ulcerada o refractaria)?**

- **A)** Antimicóticos tópicos (clotrimazol) de por vida — sin riesgo maligno.
- ✅ **B)** CORTICOSTEROIDE TÓPICO DE ULTRA-ALTA POTENCIA (PROPIONATO DE CLOBETASOL al 0.05 % en ungüento, pauta descendente y mantenimiento) + vigilancia periódica — el liquen escleroso conlleva riesgo (~4-5 %) de progresión a CARCINOMA EPIDERMOIDE (ESCAMOSO) DE VULVA (estirpe #1 del cáncer vulvar, ~90 %; vía independiente de VPH).
- **C)** Estrógenos conjugados tópicos en monoterapia como tratamiento curativo principal.
- **D)** Resección quirúrgica profiláctica de toda la vulva al diagnóstico.

**Explicación:** El Liquen Escleroso Vulvar es una dermatosis inflamatoria crónica autoinmune típica de mujeres posmenopáusicas (piel blanquecina atrófica en 'papel de cigarrillo' y fusión labial). El ungüento de CLOBETASOL al 0.05 % es primera línea (reduce síntomas, cicatrización y riesgo de malignización a carcinoma escamoso de vulva). Toda lesión ulcerada, nodular o hiperqueratósica exige biopsia en sacabocados (punch).

**Descarte de distractores:**
- **A):** No es una candidiasis vulvovaginal y SÍ tiene potencial premaligno hacia carcinoma escamoso.
- **C):** Los estrógenos tópicos tratan atrofia urogenital, pero NO controlan el liquen escleroso.
- **D):** La cirugía no cura el liquen escleroso y tiene altísima recurrencia sobre cicatriz.

### enarm_voltres_c055_r3 (diagnostico · facil)

**En una joven de 23 años asintomática cuyo ultrasonido pélvico muestra una masa anexial unilateral de 5 cm con calcificaciones dentales, contenido graso-sebáceo y líneas ecogénicas ('signo de la punta del iceberg' / nódulo de Rokitansky), ¿cuál es el tumor ovárico BENIGNO más frecuente en mujeres jóvenes y su principal complicación aguda?**

- **A)** Cistoadenocarcinoma seroso de alto grado — ascitis maligna.
- ✅ **B)** Teratoma quístico maduro (quiste dermoide — tumor de células germinales benigno más frecuente en mujeres en edad reproductiva, contiene tejidos de las 3 capas germinales: pelo, sebo, dientes) — principal complicación aguda: TORSIÓN OVÁRICA (debido a su peso/densidad grasa que hace flotar el ovario; manejo quirúrgico electivo: quistectomía laparoscópica preservando ovario).
- **C)** Quiste del cuerpo lúteo simple — siempre maligno.
- **D)** Tumor de Brenner — típico de recién nacidas.

**Explicación:** El teratoma quístico maduro (quiste dermoide) es el tumor ovárico neoplásico más frecuente en jóvenes (<30-40 años). Por su contenido graso y peso es el tumor benigno que con MAYOR frecuencia desencadena torsión anexial aguda (cuando mide >=5 cm se indica quistectomía laparoscópica electiva evitando derrame de contenido sebáceo por riesgo de peritonitis química).

**Descarte de distractores:**
- **A):** El cistoadenocarcinoma seroso es maligno y predomina en posmenopáusicas con elevación de CA-125 y ascitis.
- **C):** Los quistes funcionales (folicular/cuerpo lúteo) son benignos, anecoicos sin calcificaciones ni grasa y resuelven en 1-3 ciclos.
- **D):** El tumor de Brenner es epitelial sólido raro de mujeres mayores.

## 56. enarm_voltres_c056 — Obstetricia / Infectología MX · VIH en el Embarazo y Prevención de Transmisión Vertical (CENSIDA)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-246-09 Prevención, Diagnóstico y Tratamiento en el Binomio Madre-Hijo con Infección por VIH / Guía CENSIDA · **NOM:** NOM-010-SSA2-2010 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> Femenina de 26 años acude tarde a su primer control prenatal a las 34 semanas de gestación. Se realiza tamizaje rápido de VIH con resultado reactivo confirmado por carga viral de VIH-1 en 4,800 copias/mL y linfocitos CD4 en 410 células/mm3. Se inicia terapia antirretroviral (TARV) de inmediato, pero a las 37 semanas su carga viral persiste en 1,850 copias/mL.

### enarm_voltres_c056_r1 (tratamiento · media)

**Con una carga viral materna de VIH >1,000 copias/mL cerca del término (1,850 copias/mL), ¿cuál es la vía de nacimiento, edad gestacional óptima y medicación IV intraparto obligatoria según las guías CENSIDA / ACOG?**

- **A)** Parto vaginal espontáneo a las 40 SDG con amniotomía temprana.
- **B)** Cesárea electiva a las 34 SDG sin antirretrovirales.
- **C)** Inducción con oxitocina a las 39 SDG únicamente con nevirapina oral.
- ✅ **D)** CESÁREA ELECTIVA programada a las 38 semanas de gestación (antes del inicio de trabajo de parto y con membranas íntegras) acompañada de infusión intravenosa de ZIDOVUDINA (AZT) IV iniciada al menos 3 horas antes de la cesárea (si la carga viral fuera <1,000 copias/mL bajo TARV estable, SÍ puede tener parto vaginal a término sin requerir AZT IV intraparto).

**Explicación:** Umbral crítico de transmisión vertical de VIH: Carga viral >1,000 copias/mL (o desconocida) -> Cesárea electiva a las 38 SDG + Zidovudina IV (iniciada 3 h antes) + continuar TARV oral + evitar amniotomía/episiotomía/fórceps. Carga viral <=1,000 copias/mL (idealmente indetectable <50) bajo TARV -> parto vaginal permitido a término y NO se requiere AZT IV intraparto.

**Descarte de distractores:**
- **A):** El parto vaginal y la amniotomía con carga viral >1,000 copias/mL disparan la transmisión vertical intraparto.
- **B):** Programar cesárea a las 34 SDG provoca prematurez iatrogénica innecesaria; la edad establecida es 38 SDG.
- **C):** La nevirapina sola ya no sustituye el esquema triple TARV + AZT IV intraparto en carga viral >1,000.

### enarm_voltres_c056_r2 (prevencion · facil)

**Tras el nacimiento de este recién nacido de alto riesgo de transmisión vertical, ¿qué indicación aplica en México respecto a la LACTANCIA MATERNA y la profilaxis antirretroviral neonatal?**

- **A)** Recomendar lactancia materna mixta alternada con fórmula.
- **B)** Permitir lactancia materna exclusiva sin profilaxis neonatal.
- ✅ **C)** CONTRAINDICACIÓN de la lactancia materna en México (donde se garantiza sustitución segura con fórmula láctea gratuita por el sector salud + inhibición de la lactancia materna con cabergolina) + iniciar profilaxis antirretroviral neonatal combinada dentro de las primeras 6 horas de vida (zidovudina + lamivudina + nevirapina/raltegravir por alto riesgo, o AZT 4-6 semanas en bajo riesgo) y diagnosticar al bebé con PCR DNA/RNA viral (NO con ELISA serológico antes de los 18 meses por paso transplacentario de IgG materna).
- **D)** Confirmar infección neonatal mediante prueba rápida ELISA al 3er día de vida.

**Explicación:** En México (NOM-010 / CENSIDA) toda mujer con VIH recibe fórmula sustituta gratuita y se contraindica la lactancia materna (la lactancia mixta conlleva el mayor riesgo de transmisión por inflamación intestinal). El diagnóstico en <18 meses se hace SIEMPRE por pruebas virológicas (PCR de VIH), nunca por anticuerpos ELISA porque la IgG materna persiste hasta los 18 meses.

**Descarte de distractores:**
- **A):** La lactancia mixta (leche materna + fórmula) tiene una tasa de transmisión vertical incluso MAYOR que la exclusiva por microlesiones de la mucosa intestinal.
- **B):** Omitir profilaxis neonatal y lactar sin supresión viral conlleva un riesgo de transmisión de 25-40 %.
- **D):** Una prueba de anticuerpos ELISA al nacer saldrá falsamente positiva en el 100 % de los hijos de madres con VIH por IgG transplacentaria.

### enarm_voltres_c056_r3 (tratamiento · media)

**¿Cuándo debe iniciarse la terapia antirretroviral (TARV) en una mujer embarazada recién diagnosticada con VIH y qué fármaco inhibidor de la integrasa es actualmente primera línea segura en embarazo (junto con tenofovir/emtricitabina)?**

- **A)** Esperar hasta después de la semana 28 de gestación para evitar cualquier exposición fetal.
- **B)** Esperar hasta que los CD4 bajen de 200 células/mm3.
- ✅ **C)** Iniciar TARV DE INMEDIATO al confirmar el diagnóstico independientemente de la edad gestacional y del conteo de CD4 — esquema preferido actual (OMS/CENSIDA): DOLUTEGRAVIR + tenofovir (TDF) + emtricitabina (FTC) o lamivudina (3TC), logrando supresión viral rápida y reduciendo la transmisión vertical a <1-2 %.
- **D)** Monoterapia con zidovudina oral durante los 9 meses.

**Explicación:** La TARV triple combinada (esquema basado en Dolutegravir + TDF/FTC) se inicia INMEDIATAMENTE al diagnóstico sin importar la semana ni los CD4, porque la supresión viral precoz es el factor #1 para reducir la transmisión vertical a <1 %.

**Descarte de distractores:**
- **A):** Retrasar el inicio de TARV hasta el 3er trimestre aumenta el riesgo de transmisión intrauterina e impide llegar indetectable al parto.
- **B):** El inicio de TARV es universal e independiente del conteo de CD4.
- **D):** La monoterapia con AZT genera resistencia rápida y es muy inferior a la terapia triple.

## 57. enarm_voltres_c057 — Obstetricia / Infectología · Herpes Genital (VHS-2) al Término y Estreptococo del Grupo B (SGB)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS / Guías ACOG Manejo de Herpes Simple en Embarazo y Prevención de SGB Neonatal · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> Se presentan dos gestantes de 38 semanas en labor de parto. Paciente A (antecedente de herpes genital recurrente por VHS-2 que NO tomó profilaxis): refiere sensación de ardor vulvar de 24 horas y a la exploración presenta vesículas y úlceras herpéticas activas dolorosas en labios menores. Paciente B (sin lesiones herpéticas): presenta cultivo vaginorrectal tomado a las 36.4 SDG POSITIVO para Streptococcus agalactiae (Estreptococo del Grupo B), sin alergia a penicilina.

### enarm_voltres_c057_r1 (tratamiento · facil)

**Para la Paciente A (lesiones genitales herpéticas activas o síntomas prodrómicos en trabajo de parto), ¿cuál es la vía de nacimiento obligatoria y qué profilaxis oral debió iniciarse desde la semana 36 para prevenir este brote?**

- **A)** Parto vaginal normal aplicando aciclovir tópico en crema en los labios menores.
- **B)** Cesárea únicamente si la paciente tiene fiebre >39 °C.
- **C)** Parto vaginal con fórceps para acortar el expulsivo.
- ✅ **D)** CESÁREA de inmediato (para evitar exposición del recién nacido al canal del parto infectado y prevenir herpes neonatal diseminado/encefalitis por VHS); en embarazadas con antecedente de herpes genital se indica terapia supresora profiláctica con ACICLOVIR oral (400 mg c/8 h) o valaciclovir a partir de las 36 SDG hasta el parto para reducir recurrencias y cesáreas.

**Explicación:** La presencia de lesiones genitales herpéticas activas o pródromo (ardor/dolor vulvar) al momento del trabajo de parto es indicación absoluta de CESÁREA (sin importar si las lesiones están en vulva o cuello; lesiones en muslo/glúteo lejos del canal pueden cubrirse con apósito oclusivo permitiendo parto vaginal). La terapia supresora desde las 36 SDG con aciclovir oral reduce drásticamente las recurrencias al término.

**Descarte de distractores:**
- **A):** El aciclovir tópico NO impide la transmisión viral neonatal durante el parto vaginal.
- **B):** Las lesiones activas locales por sí solas —incluso sin fiebre— indican cesárea obligatoria.
- **C):** El uso de fórceps o electrodos de piel cabelluda está contraindicado porque rompe la barrera cutánea fetal facilitando inoculación viral.

### enarm_voltres_c057_r2 (prevencion · facil)

**Para la Paciente B (tamizaje universal de SGB realizado entre las 36 0/7 y 37 6/7 SDG positivo, sin alergia a penicilina), ¿cuál es la profilaxis antibiótica INTRAPARTO de primera elección (y el tiempo mínimo ideal antes del nacimiento)?**

- **A)** Amoxicilina oral durante 7 días a las 36 semanas para erradicar el SGB antes del parto.
- **B)** No requiere antibióticos intraparto si no tiene fiebre.
- ✅ **C)** PENICILINA G cristalina IV (dosis inicial 5 millones UI IV seguida de 2.5-3 millones UI IV cada 4 horas hasta el nacimiento; alternativa equivalente: AMPICILINA IV 2 g inicial luego 1 g c/4 h), administrada idealmente al menos >=4 horas antes del parto (en alergia leve a penicilina: cefazolina IV; en anafilaxia severa a penicilina: clindamicina si sensible o VANCOMICINA IV).
- **D)** Cesárea programada obligatoria a todas las portadoras de SGB.

**Explicación:** La profilaxis antibiótica intraparto con Penicilina G IV (al menos 4 h antes del parto) reduce >80 % la sepsis neonatal temprana por Estreptococo del Grupo B (S. agalactiae). En una cesárea electiva con membranas íntegras y SIN trabajo de parto, NO se requiere profilaxis para SGB aunque el cultivo sea positivo.

**Descarte de distractores:**
- **A):** Tratar por vía oral semanas antes del parto NO funciona porque el tracto genital se recoloniza rápidamente desde el intestino antes del parto.
- **B):** La colonización asintomática positiva exige profilaxis intraparto aunque la madre esté afebril.
- **D):** Ser portadora de SGB NO es indicación de cesárea.

### enarm_voltres_c057_r3 (prevencion · media)

**¿Qué dos antecedentes obstétricos confieren indicación AUTOMÁTICA de profilaxis antibiótica intraparto contra SGB SIN siquiera necesitar cultivo vaginorrectal a las 36-37 SDG?**

- ✅ **A)** 1) Antecedente de un hijo previo con enfermedad invasiva neonatal por SGB, o 2) Bacteriuria por SGB (en cualquier conteo de UFC) documentada durante el embarazo actual (traduce colonización genital masiva); también si el estado SGB es desconocido y hay parto <37 SDG, RPM >=18 horas o fiebre intraparto >=38 °C.
- **B)** Antecedente de candidiasis vaginal y edad materna >35 años.
- **C)** Antecedente de cesárea previa sin complicaciones.
- **D)** Presencia de estreñimiento crónico en el tercer trimestre.

**Explicación:** Bacteriuria por SGB durante el embarazo actual o antecedente de neonato previo con sepsis/meningitis por SGB indican profilaxis intraparto automática (también RPM >=18 h, fiebre >=38 °C o trabajo de parto pretérmino <37 SDG cuando se desconoce el resultado del cultivo).

**Descarte de distractores:**
- **B):** La candidiasis y la edad materna no son indicaciones de profilaxis anti-SGB.
- **C):** Una cesárea previa no se relaciona con colonización por SGB.
- **D):** El estreñimiento gestacional no indica antibióticos intraparto.

## 58. enarm_voltres_c058 — Obstetricia · Infecciones de Vías Urinarias en el Embarazo (Bacteriuria Asintomática, Cistitis y Pielonefritis)

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS-078-08 Prevención, Diagnóstico y Tratamiento de la Infección del Tracto Urinario Bajo Durante el Embarazo · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> Se presentan dos embarazadas. Paciente 1 (14 SDG, completamente asintomática): urocultivo de tamizaje prenatal de rutina reporta >=100,000 UFC/mL de Escherichia coli sensible a nitrofurantoína, fosfomicina, amoxicilina/clavulanato y cefalexina. Paciente 2 (28 SDG): ingresa a urgencias con fiebre de 39.2 °C, escalofríos, náusea, vómito, disuria y puñopercusión renal derecha francamente positiva (Giordano +), con contracciones uterinas irregulares.

### enarm_voltres_c058_r1 (tratamiento · facil)

**En la Paciente 1 (Bacteriuria Asintomática en el embarazo — ÚNICA población adulta junto con procedimientos urológicos invasivos donde SIEMPRE se tamiza y se trata, pues sin tratamiento 20-40 % progresa a pielonefritis y parto pretérmino), ¿qué antibióticos orales son seguros y de elección (y qué dos candados por TRIMESTRE deben vigilarse)?**

- **A)** No dar antibióticos porque está asintomática.
- **B)** Ciprofloxacino 500 mg cada 12 horas por 7 días.
- ✅ **C)** Elección oral segura (4-7 días): NITROFURANTOÍNA (100 mg c/12 h x 5-7 d), AMOXICILINA/CLAVULANATO, CEFALEXINA o FOSFOMICINA (3 g dosis única) + urocultivo de control post-tratamiento; CANDADOS: evitar TMP-SMX en 1er trimestre (antagonista de folato -> defectos del tubo neural) y al término (>38 SDG -> kernícterus), y evitar NITROFURANTOÍNA al término (>=38 SDG / trabajo de parto) por riesgo de anemia hemolítica neonatal en déficit de G6PD (y en 1er trimestre solo si no hay mejor alternativa); PROHIBIDAS fluoroquinolonas y tetraciclinas todo el embarazo.
- **D)** Doxiciclina 100 mg cada 12 horas por 10 días.

**Explicación:** La bacteriuria asintomática (>=100,000 UFC/mL de un solo uropatógeno) es obligatoria de tamizar por urocultivo en la primera consulta (12-16 SDG) y SIEMPRE se trata en el embarazo (y se confirma curación con urocultivo posterior) porque reduce en 75-80 % el riesgo de pielonefritis aguda y parto pretérmino. Recordar los vetos trimestrales de nitrofurantoína (término/parto) y TMP-SMX (1er trim y término).

**Descarte de distractores:**
- **A):** No tratar bacteriuria asintomática en embarazadas eleva a 20-40 % la progresión a pielonefritis aguda y sepsis/parto pretérmino.
- **B):** Las fluoroquinolonas (ciprofloxacino) están contraindicadas en el embarazo (artropatía cartilaginosa fetal).
- **D):** Las tetraciclinas (doxiciclina) están contraindicadas en embarazo (tinción dental, hipoplasia ósea y hepatotoxicidad materna).

### enarm_voltres_c058_r2 (tratamiento · media)

**Para la Paciente 2 (Pielonefritis Aguda en el Embarazo a las 28 SDG), ¿cuál es el manejo obligatorio inicial (incluyendo antibiótico IV de primera elección y por qué NO se usa nitrofurantoína en pielonefritis)?**

- **A)** Manejo ambulatorio con nitrofurantoína oral por 5 días.
- **B)** Manejo ambulatorio con fosfomicina dosis única.
- ✅ **C)** HOSPITALIZACIÓN OBLIGATORIA + hidratación IV cuidadosa + antipiréticos + antibiótico INTRAVENOSO empírico seguro: CEFTRIAXONA IV (1-2 g c/24 h; o cefepime/ampicilina + gentamicina) hasta permanecer afebril 24-48 horas y completar 10-14 días vía oral según urocultivo (NUNCA usar nitrofurantoína ni fosfomicina en pielonefritis porque NO alcanzan concentraciones terapéuticas en el parénquima renal).
- **D)** Indometacina IV + cesárea de urgencia a las 28 SDG.

**Explicación:** Toda pielonefritis aguda en el embarazo requiere HOSPITALIZACIÓN y antibiótico parenteral (Ceftriaxona IV 1a elección) por el alto riesgo de sepsis materna, choque séptico, trabajo de parto pretérmino y SDRA. Nitrofurantoína y fosfomicina solo sirven para cistitis/bacteriuria baja porque no penetran tejido renal.

**Descarte de distractores:**
- **A):** La nitrofurantoína no alcanza niveles tisulares renales ni séricos y el manejo ambulatorio en pielonefritis gestacional es inseguro.
- **B):** La fosfomicina dosis única solo cubre infecciones vesicales bajas, no pielonefritis.
- **D):** Las contracciones suelen ceder al tratar la infección e hidratar; no es indicación de cesárea a las 28 SDG.

### enarm_voltres_c058_r3 (complicacion · media)

**Durante el segundo día de hospitalización de la Paciente 2 con pielonefritis aguda por E. coli, desarrolla súbitamente taquipnea (FR 32 rpm), hipoxemia (SpO2 86 %) e infiltrados algodonosos bilaterales en la radiografía de tórax con corazón normal. ¿Cuál es esta complicación pulmonar clásica de la pielonefritis en el embarazo?**

- **A)** Asma bronquial de nueva aparición.
- **B)** Neumotórax espontáneo bilateral.
- ✅ **C)** Edema Pulmonar Agudo NO Cardiogénico / Síndrome de Dificultad Respiratoria Aguda (SDRA) por lesión endotelial capilar pulmonar mediada por ENDOTOXINAS bacterianas (hasta 2-8 % de las pielonefritis gestacionales; agravado por sobrehidratación o tocolíticos beta-agonistas).
- **D)** Tuberculosis miliar aguda de 24 horas.

**Explicación:** El edema pulmonar no cardiogénico / SDRA inducido por endotoxina de E. coli (lipopolisacárido que aumenta la permeabilidad alveolocapilar) es una complicación temida y clásica de la pielonefritis aguda gestacional (exige balance hídrico cuidadoso, evitar beta-agonistas y soporte ventilatorio/oxígeno).

**Descarte de distractores:**
- **A):** Los infiltrados alveolares bilaterales agudos con hipoxemia severa en pielonefritis séptica corresponden a SDRA, no a asma.
- **B):** La radiografía muestra infiltrados bilaterales, no colapso pleural aéreo.
- **D):** La TB miliar no aparece de forma súbita en 24 horas tras iniciar ceftriaxona por pielonefritis.

## 59. enarm_voltres_c059 — Obstetricia Urgencias · Embolia de Líquido Amniótico, Inversión Uterina Aguda y Tromboflebitis Pélvica Séptica

**Troncal:** gyo · **Idioma:** es · **GPC:** Guías SMFM-ACOG Embolia de Líquido Amniótico e Inversión Uterina / GPC Hemorragia Obstétrica · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** urgencias, gpc_nom

> Se presentan dos emergencias obstétricas en tococirugía. Emergencia 1: durante el periodo expulsivo de un parto con dinámica vigorosa, una paciente de 35 años presenta de manera súbita y catastrófica disnea intensa con cianosis profunda (SpO2 72 %), colapso cardiovascular con choque refractario, convulsiones e inicio inmediato de sangrado incoercible por venopunciones y vagina (CID fulminante). Emergencia 2: inmediatamente tras una tracción excesiva del cordón umbilical sobre una placenta fúndica aún adherida en el alumbramiento, una puérpera presenta dolor pélvico agudo, choque desproporcionado al sangrado inicial, ausencia del fondo uterino a la palpación abdominal y una masa carnosa rojiza protruyendo por el introito vaginal.

### enarm_voltres_c059_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico clínico exacto de la Emergencia 1 (tétrada de colapso cardiorrespiratorio súbito + hipoxemia severa + CID fulminante durante el parto/cesárea) y su tratamiento inmediato?**

- **A)** Preeclampsia leve — nifedipino oral.
- **B)** Atonía uterina simple — masaje uterino exclusivo.
- **C)** Ruptura de membranas no complicada — antibióticos orales.
- ✅ **D)** EMBOLIA DE LÍQUIDO AMNIÓTICO (reacción anafilactoide grave del embarazo con vasoespasmo pulmonar agudo, falla ventricular derecha, colapso hemodinámico y CID masiva — diagnóstico 100 % CLÍNICO de exclusión) — manejo inmediato: SOPORTE VITAL MULTIDISCIPLINARIO EN UCI (intubación/O2 100 %, RCP + desplazamiento uterino izquierdo + cesárea perimortem <4-5 min si paro cardíaco en gestante, vasopresores/inotrópicos y protocolo de TRANSFUSIÓN MASIVA 1:1:1 + crioprecipitado/ácido tranexámico para la CID).

**Explicación:** La Embolia de Líquido Amniótico (mortalidad histórica 20-60 %) se caracteriza por aparición fulminante intraparto o <30 min postparto de: 1) Hipoxemia/disnea aguda, 2) Hipotensión/paro cardiorrespiratorio y 3) CID grave con hemorragia masiva. No existe prueba diagnóstica confirmatoria rápida; el manejo es soporte cardiorrespiratorio agresivo y corrección masiva de la CID.

**Descarte de distractores:**
- **A):** La preeclampsia cursa con hipertensión, no colapso cardiopulmonar súbito con cianosis de 72 % y CID instantánea.
- **B):** La atonía uterina produce hemorragia progresiva sin colapso hipóxico primario súbito previo al sangrado.
- **C):** No corresponde a una RPM simple.

### enarm_voltres_c059_r2 (tratamiento · media)

**En la Emergencia 2 (Inversión Uterina Aguda con la placenta aún adherida al fondo invertido), ¿cuál es la maniobra inmediata salvavidas y la regla de oro respecto a la placenta y los uterotónicos?**

- **A)** Desprender inmediatamente la placenta del útero invertido y administrar dosis altas de oxitocina antes de intentar reintroducirlo.
- **B)** Realizar histerectomía abdominal inmediata sin intentar reposición manual.
- ✅ **C)** REPOSICIÓN MANUAL INMEDIATA DEL ÚTERO (Maniobra de JOHNSON): empujar el fondo uterino invertido con la palma hacia arriba a través del anillo cervical hacia el ombligo, SIN DESPRENDER LA PLACENTA ANTES DE REPONERLO (quitarla antes desencadena hemorragia catastrófica), suspender uterotónicos y administrar un RELAJANTE UTERINO (nitroglicerina IV, terbutalina o anestesia general con halogenados) si el anillo cervical está contraído; ÚNICAMENTE DESPUÉS de recolocar el útero en su sitio se extrae la placenta y se inician uterotónicos (oxitocina).
- **D)** Aplicar compresas heladas sobre la masa vaginal y observar 6 horas.

**Explicación:** Secuencia infalible de Inversión Uterina Aguda (factor #1: tracción excesiva del cordón con útero relajado): 1) Pedir ayuda + cristaloides/sangre; 2) NO quitar la placenta aún; 3) Suspender oxitocina y relajar útero si hace falta (nitroglicerina IV/terbutalina); 4) Maniobra de Johnson (reponer fondo hacia arriba); 5) SOLO tras reposición completa -> retirar placenta y dar oxitocina/uterotónicos para contraer y evitar reinversión.

**Descarte de distractores:**
- **A):** Arrancar la placenta antes de reponer el útero causa hemorragia masiva mortal, y la oxitocina cierra el anillo cervical impidiendo la reposición.
- **B):** La cirugía (Huntington/Haultain) o histerectomía se reserva únicamente si fracasa la reposición manual bajo relajación uterina/anestesia.
- **D):** La observación provoca choque neurogénico/hemorrágico fatal y necrosis uterina.

### enarm_voltres_c059_r3 (diagnostico · media)

**En otro escenario puerperal: una mujer en día 6 post-cesárea diagnosticada con endometritis puerperal recibe adecuadamente clindamicina + gentamicina IV (y ampicilina) durante 5 días, pero persiste con picos febriles diarios en aguja (>39 °C) pese a lucir clínicamente estable entre los picos, con exploración pélvica sin absceso en TC/USG y hemocultivos negativos. ¿Qué complicación puerperal debe sospecharse (diagnóstico de exclusión que responde en 48-72 h a anticoagulación)?**

- **A)** Mastitis lactacional congestiva simple.
- **B)** Retención fisiológica de loquios serosos.
- ✅ **C)** TROMBOFLEBITIS PÉLVICA SÉPTICA (afecta más frecuentemente la vena ovárica DERECHA por dextrorrotación uterina y flujo anterógrado derecho) — manejo: continuar antibióticos IV de amplio espectro y agregar ANTICOAGULACIÓN TERAPÉUTICA (heparina/HBPM), con defervescencia clásica en 48-72 horas.
- **D)** Síndrome de Sheehan agudo.

**Explicación:** Fiebre persistente en agujas (>5 días) en una puérpera con endometritis tratada con triple esquema antibiótico adecuado (clindamicina + gentamicina + ampicilina) tras descartar absceso pélvico/hematoma infectado orienta clásicamente a Tromboflebitis Pélvica Séptica (predominio vena ovárica derecha ~80-90 %), cuya prueba terapéutica y manejo consiste en añadir anticoagulación terapéutica.

**Descarte de distractores:**
- **A):** La mastitis presenta eritema triangular doloroso en la mama y responde rápido a dicloxacilina.
- **B):** Los loquios fisiológicos nunca producen picos febriles de 39 °C por 5 días.
- **D):** El síndrome de Sheehan cursa con agalactia e hipotensión, no con fiebre persistente refractaria a antibióticos.

## 60. enarm_voltres_c060 — Obstetricia / Psiquiatría Perinatal · Trastornos del Ánimo Postparto (Baby Blues vs Depresión vs Psicosis) e Hiperémesis Gravídica

**Troncal:** gyo · **Idioma:** es · **GPC:** GPC IMSS / Guía ACOG Salud Mental Perinatal (Escala de Edimburgo) e Hiperémesis Gravídica · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/psiq/ · **Etiquetas:** gpc_nom

> Se presentan tres pacientes en la consulta obstétrica. Paciente 1 (día 4 postparto): llanto fácil, irritabilidad, labilidad emocional e insomnio leve, manteniendo pleno apego y cuidado de su recién nacido, que resuelve por completo al día 11. Paciente 2 (semana 5 postparto): tristeza profunda continua, anhedonia, culpa excesiva e incapacidad para cuidar al bebé con puntaje en la Escala de Depresión Postnatal de Edimburgo (EPDS) de 17 puntos. Paciente 3 (día 9 postparto, antecedente de trastorno bipolar): desorientación fluctuante, insomnio total y delirios paranoides con alucinaciones auditivas que le ordenan dañar a su recién nacido.

### enarm_voltres_c060_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico y manejo correcto de las Pacientes 1, 2 y 3 respectivamente?**

- **A)** 1) Psicosis postparto; 2) Baby blues; 3) Depresión mayor leve.
- **B)** Las tres requieren hospitalización psiquiátrica involuntaria y suspensión inmediata de la lactancia.
- ✅ **C)** 1) TRISTEZA POSTPARTO ('Baby Blues' — ocurre en 50-80 %, pico días 3-5, AUTOLIMITADA en <=14 días -> solo apoyo emocional/familiar, NO requiere psicofármacos); 2) DEPRESIÓN POSTPARTO (>2 semanas, EPDS >=12-13 -> psicoterapia + ISRS compatible con lactancia, 1a elección: SERTRALINA [mínima excreción en leche materna]); 3) PSICOSIS POSTPARTO (emergencia psiquiátrica absoluta por altísimo riesgo de infanticidio y suicidio -> HOSPITALIZACIÓN PSIQUIÁTRICA INMEDIATA, protección del bebé, antipsicótico + estabilizador del ánimo / TEC).
- **D)** 1) Depresión mayor; 2) Psicosis postparto; 3) Delirium por mastitis.

**Explicación:** Tríada diagnóstica perinatal ENARM: 1) Baby Blues (<2 semanas, leve, sin pérdida funcional -> apoyo/tranquilizar); 2) Depresión Postparto (>=2 semanas, tamizaje con EPDS -> TCC + SERTRALINA, compatible con lactancia materna); 3) Psicosis Postparto (usualmente 1as 2-4 semanas, ligada a Trastorno Bipolar, delirios/alucinaciones sobre el bebé -> EMERGENCIA con hospitalización inmediata).

**Descarte de distractores:**
- **A):** Invierte gravemente las tres entidades y su nivel de urgencia.
- **B):** El baby blues NO requiere fármacos ni hospitalización, y la depresión postparto leve-moderada se trata ambulatoriamente con sertralina manteniendo lactancia.
- **D):** Las alucinaciones de comando y delirios sobre el bebé en una paciente bipolar definen psicosis postparto, no mastitis.

### enarm_voltres_c060_r2 (diagnostico · facil)

**En una embarazada de 10 semanas con náuseas y vómitos incoercibles persistentes, ¿qué criterios clínicos y bioquímicos definen Hiperémesis Gravídica (frente a la náusea/vómito fisiológico del 1er trimestre) y qué dos causas obstétricas de beta-hCG muy elevada deben descartarse por ultrasonido?**

- **A)** Vómito ocasional matutino con peso estable y EGO normal.
- ✅ **B)** Pérdida de peso >5 % del peso pregestacional + deshidratación + cetonuria (+ alcalosis metabólica hipoclorémica/hipokalémica y elevación discreta de transaminasas/tirotoxicosis gestacional transitoria por similitud hCG-TSH); descartar por ultrasonido: EMBARAZO MÚLTIPLE y ENFERMEDAD TROFOBLÁSTICA GESTACIONAL (mola hidatiforme).
- **C)** Presencia de diarrea sanguinolenta y fiebre de 39.5 °C.
- **D)** Inicio exclusivo después de las 36 semanas de gestación con hipertensión severa.

**Explicación:** La tríada definitoria de Hiperémesis Gravídica es pérdida ponderal >5 %, deshidratación y cetonuria (con alteraciones hidroelectrolíticas). Siempre se realiza ultrasonido obstétrico para descartar mola hidatiforme y gestación múltiple (ambas producen picos masivos de beta-hCG).

**Descarte de distractores:**
- **A):** Vómitos leves sin pérdida de peso ni cetonuria corresponden a emesis gravídica benigna.
- **C):** Fiebre alta y diarrea sanguinolenta indican gastroenteritis invasiva, no hiperémesis.
- **D):** Hipertensión y vómito después de las 36 SDG obligan a descartar preeclampsia severa / HELLP / hígado graso agudo.

### enarm_voltres_c060_r3 (tratamiento · media)

**En el manejo escalonado de la náusea/vómito e hiperémesis gravídica, ¿cuál es el tratamiento farmacológico oral de PRIMERA LÍNEA y qué vitamina IV es OBLIGATORIA antes de infundir soluciones glucosadas en una paciente hospitalizada con semanas de vómitos incoercibles?**

- **A)** Primera línea: misoprostol oral; Vitamina obligatoria: vitamina A a dosis altas.
- **B)** Primera línea: metotrexato semanal; Vitamina obligatoria: vitamina K.
- ✅ **C)** Primera línea: PIRIDOXINA (Vitamina B6) + DOXILAMINA (escalando a prometazina/dimenhidrinato -> metoclopramida/ondansetrón si persiste); Vitamina IV OBLIGATORIA en hospitalizadas con vómito prolongado ANTES de glucosa IV: TIAMINA (Vitamina B1) para prevenir ENCEFALOPATÍA DE WERNICKE gestacional.
- **D)** No existe ningún antiemético seguro en el embarazo y se indica ayuno prolongado sin vitaminas.

**Explicación:** La combinación Piridoxina (B6) + Doxilamina (antihistamínico H1) es primera línea absoluta por su altísima seguridad fetal (Categoría A clásica). En toda paciente hospitalizada por hiperémesis gravídica severa con depleción nutricional prolongada es OBLIGATORIO administrar TIAMINA IV antes de soluciones dextrosadas para evitar Encefalopatía de Wernicke (confusión, ataxia, oftalmoplejía).

**Descarte de distractores:**
- **A):** Misoprostol es abortivo y la vitamina A en exceso (>10,000 UI/d) es teratogénica.
- **B):** El metotrexato es teratogénico y abortivo.
- **D):** Existen antieméticos muy seguros (B6/doxilamina, metoclopramida) y omitir tiamina con dextrosa IV puede provocar Wernicke.

## 61. enarm_voltres_c061 — Cirugía General · Patología Anorrectal Benigna (Hemorroides, Fisura Anal, Absceso y Fístula Anal)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-003-08 Diagnóstico y Tratamiento de la Enfermedad Hemorroidal / GPC Fisura y Fístula Anal · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** —

> Se presentan dos pacientes en la consulta de coloproctología. Paciente 1 (femenina de 31 años con estreñimiento crónico): refiere dolor anal agudo lacerante ('como evacuar vidrios rotos') durante y hasta 2 horas después de defecar acompañado de escaso manchado de sangre roja brillante en el papel higiénico desde hace 8 semanas; a la inspección anal se observa un desgarro lineal en la línea media POSTERIOR (a las 6 horas), un colgajo cutáneo centinela y espasmo severo del esfínter interno (tríada de Brodie). Paciente 2 (masculino de 42 años): acude por dolor perianal pulsátil intenso, fiebre de 38.5 °C y tumoración fluctuante eritematosa en el margen anal.

### enarm_voltres_c061_r1 (tratamiento · facil)

**Para la Paciente 1 (Fisura Anal Crónica >6-8 semanas en línea media posterior; recordar que si una fisura es LATERAL o múltiple obliga a descartar Crohn, VIH, sífilis o cáncer anal), ¿cuál es el manejo médico inicial de primera línea y cuál es el estándar quirúrgico si resulta refractaria?**

- **A)** Dilatación anal forzada con 4 dedos bajo anestesia local.
- ✅ **B)** Manejo médico 1a línea: fibra (25-35 g/día) + abundantes líquidos + baños de asiento tibios + relajantes tópicos del esfínter interno (ungüento de NITROGLICERINA al 0.2-0.4 % o DILTIAZEM / NIFEDIPINO al 2 % para mejorar irrigación e inhibir el espasmo); estándar quirúrgico si falla manejo médico (tasa de curación >95 %): ESFINTEROTOMÍA LATERAL INTERNA (ELI).
- **C)** Antibióticos IV durante 14 días y ligadura con banda elástica.
- **D)** Resección abdominoperineal (cirugía de Miles).

**Explicación:** La línea media posterior (~90 %) es la zona con menor perfusión del canal anal; la hipertonía del esfínter anal interno perpetúa la isquemia impidiendo la cicatrización. Los calcioantagonistas tópicos (diltiazem/nifedipino, menos cefalea que nitroglicerina) y baños de asiento son primera línea; si falla, la esfinterotomía lateral interna (ELI) es el estándar quirúrgico.

**Descarte de distractores:**
- **A):** La dilatación anal forzada (procedimiento de Lord) está proscrita por producir desgarro incontrolado e incontinencia fecal.
- **C):** La ligadura con banda elástica trata hemorroides internas grados I-III, nunca fisuras anales.
- **D):** La resección abdominoperineal es una cirugía oncológica mayor para cáncer de recto muy bajo o cáncer anal persistente.

### enarm_voltres_c061_r2 (tratamiento · facil)

**Para el Paciente 2 (Absceso Perianal agudo fluctuante por infección de glándulas criptoglandulares), ¿cuál es el tratamiento OBLIGATORIO de urgencia y cómo se predice el trayecto si evoluciona a Fístula Anal (Regla de Goodsall)?**

- **A)** Antibióticos orales solos durante 10 días esperando que reabsorba espontáneamente.
- ✅ **B)** INCISIÓN Y DRENAJE QUIRÚRGICO URGENTE (los antibióticos NO sustituyen al drenaje y solo se añaden en inmunocomprometidos, diabéticos, celulitis extensa o valvulopatía/sepsis); Regla de Goodsall: orificios externos ANTERIORES a la línea transversa anal tienen trayecto RECTO/RADIAL hacia la cripta más cercana, mientras que orificios POSTERIORES siguen un trayecto CURVO desembocando en la línea media posterior (a las 6 h).
- **C)** Colocación de banda elástica de Barron sobre el absceso.
- **D)** Regla de Goodsall: los anteriores son curvos y los posteriores siempre son rectos.

**Explicación:** Todo absceso anorrectal requiere incisión y drenaje oportuno (incluso antes de notar fluctuación franca si el dolor es severo profundo) para evitar progresión a gangrena de Fournier. Hasta 30-50 % evolucionan a fístula anal (Regla de Goodsall: anteriores = rectos [salvo >3 cm del margen]; posteriores = curvos a la línea media posterior).

**Descarte de distractores:**
- **A):** Dar antibióticos sin drenar un absceso perianal favorece sepsis y fascitis necrosante perineal.
- **C):** La banda elástica jamás se coloca por debajo de la línea dentada ni en abscesos.
- **D):** Invierte exactamente la Regla de Goodsall.

### enarm_voltres_c061_r3 (tratamiento · media)

**Respecto a la Enfermedad Hemorroidal, ¿qué diferencia el tratamiento de una hemorroide interna grado II-III (por arriba de la línea dentada, indolora) frente a una hemorroide externa TROMBOSADA aguda que acude dentro de las primeras 72 horas con dolor intenso?**

- ✅ **A)** Hemorroide interna grado II-III refractaria a fibra: LIGADURA CON BANDA ELÁSTICA en consultorio (grado IV irreductible -> hemorroidectomía quirúrgica); Hemorroide externa trombosada aguda <=72 horas: ESCISIÓN ELÍPTICA completa del paquete trombosado bajo anestesia local en urgencias (NO hacer incisión simple por alto riesgo de retrombosis; si >72 h y el dolor ya cede -> manejo conservador con baños de asiento y analgesia).
- **B)** Hemorroide externa trombosada <=72 h: ligadura con banda elástica debajo de la línea dentada.
- **C)** Hemorroide interna grado II: hemorroidectomía abierta inmediata en todos los casos.
- **D)** Las hemorroides internas siempre producen dolor agudo insoportable por inervación somática.

**Explicación:** La línea dentada divide inervación visceral (arriba = hemorroides internas -> sangrado rojo indoloro -> ligadura con banda elástica en grados I-III, hemorroidectomía en grado IV) de inervación somática por nervio pudendo (abajo = hemorroides externas -> MUY DOLOROSAS al trombosarse -> escisión completa si <72 h).

**Descarte de distractores:**
- **B):** Colocar una banda elástica debajo de la línea dentada (epitelio somático) produce dolor intolerable y necrosis séptica.
- **C):** Los grados I y II se manejan inicialmente con medidas higienicodietéticas (fibra/líquidos) y luego ligadura en consultorio, no cirugía mayor.
- **D):** Las hemorroides internas tienen inervación autónoma visceral y clásicamente NO duelen (salvo estrangulación/trombosis).

## 62. enarm_voltres_c062 — Cirugía General · Obstrucciones Especiales: Vólvulo Sigmoideo e Íleo Biliar (Tríada de Rigler)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS / Guías WSES Vólvulo Colónico e Íleo Biliar · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** —

> Masculino de 79 años residente de asilo con antecedente de enfermedad de Parkinson, estreñimiento crónico severo y uso de psicofármacos acude a urgencias por 48 horas de distensión abdominal masiva asimétrica, dolor cólico moderado e imposibilidad total para canalizar gases ni evacuar. Signos vitales estables (TA 124/76 mmHg, FC 90 lpm, Temp 36.8 °C), abdomen muy timpanizado SIN signos de irritación peritoneal ni fiebre. La radiografía simple de abdomen muestra una gran asa colónica dilatada en U invertida que nace de la pelvis hacia el cuadrante superior derecho con morfología clásica de 'grano de café' o 'neumático doblado'.

### enarm_voltres_c062_r1 (tratamiento · facil)

**Con el diagnóstico de Vólvulo Sigmoideo (causa más frecuente de vólvulo colónico, ~60-75 %) en un paciente SIN signos de isquemia, necrosis ni peritonitis, ¿cuál es el tratamiento INICIAL de primera elección (y qué debe planearse posteriormente para evitar la altísima recurrencia)?**

- **A)** Laparotomía exploradora con colectomía total inmediata sin intentar descompresión.
- **B)** Administración de laxantes osmóticos orales (polietilenglicol) y observación.
- ✅ **C)** DESCOMPRESIÓN Y DETORSIÓN ENDOSCÓPICA (sigmoidoscopía flexible) con colocación de sonda rectal descompresiva (éxito >75-85 % y permite inspeccionar viabilidad de la mucosa); posteriormente durante el mismo internamiento (o electiva temprana) realizar SIGMOIDECTOMÍA con anastomosis primaria para evitar recurrencia (~50-70 %). (Si hay peritonitis, necrosis mucosa o perforación -> cirugía urgente tipo Hartmann).
- **D)** Enema de bario terapéutico a presión en todos los casos.

**Explicación:** En vólvulo sigmoideo NO complicado (sin fiebre, sin peritonitis, sin neumoperitoneo), la sigmoidoscopía flexible descomprime el asa en ~80 % y transforma una cirugía de urgencia de alta mortalidad en una sigmoidectomía electiva segura (mientras que el vólvulo CECAL —menos frecuente, en pacientes más jóvenes— casi siempre requiere cirugía directa con hemicolectomía derecha por alto fracaso/perforación endoscópica).

**Descarte de distractores:**
- **A):** Operar de urgencia a un anciano frágil sin peritonitis tiene mortalidad mucho mayor que descomprimir por endoscopía y preparar resección electiva.
- **B):** Los laxantes orales están absolutamente contraindicados en obstrucción intestinal completa.
- **D):** El enema baritado no visualiza la viabilidad mucosa (necrosis) y si perfora provoca peritonitis química mortal.

### enarm_voltres_c062_r2 (diagnostico · media)

**En otra paciente anciana de 76 años con historia de cólicos biliares nunca operados que ingresa con obstrucción intestinal mecánica de intestino delgado, y la radiografía/TC abdominal demuestra 1) Neumobilia (aire en la vía biliar), 2) Dilatación de asas intestinales con niveles hidroaéreos y 3) Cálculo biliar ectópico radiopaco en fosa ilíaca derecha, ¿qué epónimo recibe esta tríada y cuál es el sitio anatómico más frecuente de impactación del cálculo?**

- **A)** Tríada de Charcot — impactación en el ángulo esplénico del colon.
- ✅ **B)** Tríada de RIGLER (Íleo Biliar causado por una fístula colecistoduodenal que permite el paso de un cálculo gigante >=2.5 cm al intestino) — sitio más frecuente de impactación: ÍLEON TERMINAL / VÁLVULA ILEOCECAL (~60-75 %; cuando se impacta en el duodeno/píloro causando obstrucción gástrica se denomina Síndrome de Bouveret).
- **C)** Tríada de Whipple — impactación en el yeyuno proximal.
- **D)** Tríada de Virchow — impactación en el apéndice cecal.

**Explicación:** La Tríada de Rigler (neumobilia + obstrucción intestinal + lito biliar ectópico) es patognomónica de Íleo Biliar (fístula bilioentérica colecistoduodenal). El punto más estrecho del intestino delgado donde se atora el cálculo es el íleon distal a pocos cm de la válvula ileocecal.

**Descarte de distractores:**
- **A):** La tríada de Charcot corresponde a colangitis aguda (fiebre, ictericia, dolor CSD).
- **C):** La tríada de Whipple corresponde a hipoglucemia/insulinoma.
- **D):** La tríada de Virchow corresponde a trombosis venosa.

### enarm_voltres_c062_r3 (tratamiento · media)

**En la paciente anciana con comorbilidades intervenida de urgencia por Íleo Biliar, ¿cuál es el procedimiento quirúrgico de elección más seguro (menor mortalidad operatoria)?**

- ✅ **A)** ENTEROLITOTOMÍA SIMPLE (ordeñar el cálculo proximalmente hacia intestino sano y extraerlo mediante enterotomía longitudinal cerrada transversalmente, revisando todo el intestino buscando litos adicionales) — diferir la colecistectomía y cierre de la fístula colecistoduodenal en ancianos de alto riesgo (la cirugía en un solo tiempo aumenta severamente la morbimortalidad).
- **B)** Duodenopancreatectomía cefálica (Whipple) urgente.
- **C)** Colocación de catéter doble J.
- **D)** Únicamente antibióticos orales y esperar que el cálculo de 4 cm se disuelva.

**Explicación:** En pacientes ancianas y frágiles con íleo biliar, resolver únicamente la obstrucción mediante enterolitotomía simple tiene la menor mortalidad (<10-12 %) y la mayoría de las fístulas cierran o permanecen asintomáticas; el procedimiento combinado en 1 tiempo (enterolitotomía + colecistectomía + cierre de fístula) se reserva solo para pacientes jóvenes de muy bajo riesgo quirúrgico.

**Descarte de distractores:**
- **B):** La cirugía de Whipple es para tumores periampulares/cabeza de páncreas, no íleo biliar.
- **C):** El catéter doble J es un dispositivo urológico ureteral.
- **D):** Un cálculo impactado de 4 cm no se disuelve con antibióticos y producirá necrosis y perforación intestinal.

## 63. enarm_voltres_c063 — Cirugía Oncológica · Adenocarcinoma de Páncreas (Courvoisier-Terrier / Whipple) y Pancreatitis Crónica

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-324-10 Diagnóstico y Tratamiento del Adenocarcinoma de Páncreas / NCCN · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** —

> Masculino de 66 años con tabaquismo intenso (40 paquetes-año) y diabetes mellitus de reciente aparición hace 6 meses acude por 5 semanas de ictericia obstructiva progresiva INDOLORA, acolia, coluria, prurito intenso y pérdida involuntaria de 10 kg. A la exploración abdominal se palpa una vesícula biliar distendida, lisa e INDOLORA en el hipocondrio derecho (signo de Courvoisier-Terrier positivo). Laboratorios: bilirrubina total 11.4 mg/dL (directa 9.6 mg/dL), fosfatasa alcalina 480 U/L y CA 19-9 en 920 U/mL.

### enarm_voltres_c063_r1 (estandar_oro · facil)

**Con alta sospecha de Adenocarcinoma Ductal de Cabeza de Páncreas (sitio #1, ~70 %; factor de riesgo modificable #1: TABAQUISMO; recordar también tromboflebitis migratoria / signo de Trousseau), ¿cuál es el estudio de imagen ESTÁNDAR DE ORO para diagnóstico y estadificación de RESECABILIDAD vascular?**

- **A)** Radiografía simple de abdomen buscando calcificaciones.
- ✅ **B)** Tomografía Computarizada trifásica con contraste IV (TC helicoidal con protocolo de páncreas: fases arterial y venosa portal — evalúa relación exacta con arteria mesentérica superior, tronco celíaco y vena porta para definir resecabilidad), complementada con ultrasonido endoscópico (USE) con BAAF si requiere biopsia o dudas locales.
- **C)** CPRE diagnóstica de rutina como primer estudio antes de realizar TC.
- **D)** Medición seriada exclusiva de CA 19-9 (útil como tamizaje poblacional).

**Explicación:** La TC contrastada con protocolo pancreático (cortes finos en fase arterial pancreática y venosa portal) es el estudio estándar de oro para detectar el tumor y evaluar invasión vascular (criterios de irresecabilidad: encapsulamiento >180° de arteria mesentérica superior o tronco celíaco, o metástasis hepáticas/peritoneales). El CA 19-9 sirve para pronóstico y seguimiento, NO para tamizaje (falsos negativos en grupo sanguíneo Lewis negativo y falsos positivos en ictericia obstructiva benigna).

**Descarte de distractores:**
- **A):** Las calcificaciones en placa simple corresponden a pancreatitis CRÓNICA, no estadifican cáncer de páncreas.
- **C):** La CPRE se usa terapéuticamente para colocar stent biliar en colangitis/prurito severo o neoadyuvancia, pero la TC siempre va primero para no generar artefactos inflamatorios.
- **D):** El CA 19-9 carece de valor como prueba de tamizaje poblacional.

### enarm_voltres_c063_r2 (tratamiento · facil)

**Si la TC confirma un tumor localizado y RESECABLE de 2.4 cm en la cabeza del páncreas sin metástasis ni invasión arterial, ¿cuál es la única cirugía potencialmente curativa?**

- **A)** Pancreatectomía distal con esplenectomía.
- **B)** Colecistectomía laparoscópica simple.
- ✅ **C)** Duodenopancreatectomía cefálica (Cirugía de WHIPPLE): resección en bloque de cabeza de páncreas, duodeno, vía biliar distal/vesícula y antro gástrico (o preservadora de píloro) + quimioterapia adyuvante (mFOLFIRINOX).
- **D)** Derivación biliodigestiva paliativa exclusivamente.

**Explicación:** Solo el ~15-20 % de los cánceres de páncreas se diagnostican en etapa resecable. Los de cabeza/proceso uncinado requieren cirugía de Whipple (complicación postoperatoria frecuente: retardo del vaciamiento gástrico y fístula pancreática); los de cuerpo y cola requieren pancreatectomía distal + esplenectomía.

**Descarte de distractores:**
- **A):** La pancreatectomía distal con esplenectomía se indica en tumores del CUERPO o COLA del páncreas, no de la cabeza.
- **B):** La colecistectomía sola deja intacto el tumor pancreático.
- **D):** Las derivaciones paliativas son para enfermedad irresecable, no para un tumor localizado resecable.

### enarm_voltres_c063_r3 (diagnostico · media)

**En contraste, un varón de 50 años con alcoholismo crónico severo acude por dolor epigástrico crónico postprandial irradiado a espalda, evacuaciones grasosas flotantes (esteatorrea), diabetes mellitus secundaria y TC abdominal mostrando calcificaciones difusas en el parénquima pancreático y dilatación en 'cadena de lagos' del conducto de Wirsung (Pancreatitis Crónica). ¿Cuál es una clave de laboratorio frecuente en pancreatitis crónica avanzada y la terapia pilar?**

- ✅ **A)** Amilasa y lipasa séricas pueden ser NORMALES (por agotamiento/fibrosis del parénquima acinar; se confirma insuficiencia exocrina con elastasa-1 fecal baja) — manejo pilar: cese ABSOLUTO de alcohol y tabaco + reemplazo de ENZIMAS PANCREÁTICAS con las comidas + analgesia escalonada (drenaje quirúrgico tipo Puestow/Frey si conducto muy dilatado con dolor refractario).
- **B)** Amilasa y lipasa siempre >5,000 U/L de forma permanente.
- **C)** Cura completamente con un ciclo de 14 días de antibióticos.
- **D)** La causa #1 en adultos de pancreatitis crónica es la litiasis vesicular.

**Explicación:** La tríada clásica tardía de Pancreatitis Crónica es calcificaciones pancreáticas + esteatorrea + diabetes (causa #1 en adultos: ALCOHOLISMO crónico, a diferencia de pancreatitis aguda donde la #1 es biliar). Conforme el páncreas se fibrosa, la amilasa/lipasa suelen normalizarse y el diagnóstico funcional se apoya en elastasa fecal baja y TC/MRCP.

**Descarte de distractores:**
- **B):** En pancreatitis crónica avanzada la pérdida de células acinares hace que amilasa y lipasa sean normales o bajas.
- **C):** No es una infección bacteriana curable con antibióticos.
- **D):** La litiasis biliar es la causa #1 de pancreatitis AGUDA, mientras que el alcoholismo es la causa #1 de pancreatitis CRÓNICA en adultos.

## 64. enarm_voltres_c064 — Cirugía de Esófago · Perforación Esofágica (Síndrome de Boerhaave) vs Mallory-Weiss y Hernia Hiatal

**Troncal:** cx · **Idioma:** es · **GPC:** Guías WSES Perforación Esofágica / GPC Cirugía General · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** gpc_nom

> Masculino de 48 años con antecedente de ingesta copiosa de alcohol presenta múltiples episodios violentos de arcadas y vómitos intensos, tras lo cual refiere de manera súbita un dolor torácico retroesternal y epigástrico desgarrador, disnea y fiebre de 38.5 °C. Exploración física: TA 96/60 mmHg, FC 124 lpm, enfisema subcutáneo palpable (crepitación) en cuello y región supraclavicular y crujido sincrónico con el latido cardíaco a la auscultación (signo de Hamman). Radiografía de tórax: neumomediastino y derrame pleural IZQUIERDO.

### enarm_voltres_c064_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico (Tríada de Mackler: vómitos violentos + dolor torácico súbito + enfisema subcutáneo cervical) y la diferencia anatómica fundamental frente al Desgarro de Mallory-Weiss?**

- **A)** Desgarro de Mallory-Weiss — perforación transmural completa del esófago con mediastinitis.
- ✅ **B)** Síndrome de BOERHAAVE (ruptura ESPONTÁNEA TRANSMURAL completa del esófago — clásicamente en la pared posterolateral IZQUIERDA del tercio distal supradiafragmático — que produce mediastinitis química/séptica de altísima mortalidad); en cambio el Desgarro de Mallory-Weiss es una laceración SUPERFICIAL limitada a la mucosa/submucosa que produce hematemesis autolimitada SIN neumomediastino ni enfisema subcutáneo.
- **C)** Disección aórtica tipo B — siempre produce enfisema subcutáneo y derrame con amilasa alta.
- **D)** Neumotórax espontáneo primario — sin relación con vómitos.

**Explicación:** La tríada de Mackler + neumomediastino + derrame pleural izquierdo (líquido pleural con AMILASA SALIVAL muy elevada, pH <6 y restos alimentarios) confirman Síndrome de Boerhaave (perforación esofágica espontánea transmural — recordar que la causa #1 global de perforación esofágica hoy en día es IATROGÉNICA por endoscopía/dilatación).

**Descarte de distractores:**
- **A):** Invierte ambos conceptos: Mallory-Weiss es mucoso no perforado (sangrado leve autolimitado), Boerhaave es perforación transmural mortal.
- **C):** La disección aórtica no produce enfisema subcutáneo ni neumomediastino.
- **D):** El neumotórax primario no produce neumomediastino con derrame pleural izquierdo post-vómito.

### enarm_voltres_c064_r2 (estudio_inicial · media)

**¿Qué medio de contraste debe utilizarse INICIALMENTE en el esofagograma (o TC con contraste oral) para confirmar la fuga esofágica sin agravar la mediastinitis (y qué contraste está CONTRAINDICADO de entrada)?**

- ✅ **A)** Contraste HIDROSOLUBLE (Gastrografin / diatrizoato) inicialmente (o TC torácica con contraste hidrosoluble oral) — CONTRAINDICADO iniciar con BARIO porque el bario extravasado en el mediastino produce una mediastinitis granulomatosa severa y persistente (solo se considera bario diluido si el hidrosoluble es negativo y persiste altísima sospecha, evitando en riesgo de aspiración pulmonar).
- **B)** Sulfato de bario espeso como primera elección absoluta.
- **C)** Realizar únicamente endoscopía con insuflación máxima de aire sin estudios de imagen.
- **D)** Prueba de aliento con urea.

**Explicación:** Candado clásico de cirugía torácica: sospecha de perforación esofágica -> SIEMPRE contraste HIDROSOLUBLE primero (TC contrastada con trago hidrosoluble o esofagograma hidrosoluble), nunca bario de entrada. El manejo urgente es ayuno, reanimación IV, antibióticos IV amplio espectro + antifúngico, drenaje pleural y REPARACIÓN QUIRÚRGICA primaria temprana (<24 h) o stent esofágico según estabilidad.

**Descarte de distractores:**
- **B):** El bario en el mediastino causa inflamación fibrosante severa e interfiere con estudios posteriores.
- **C):** La insuflación endoscópica sin preparación puede ampliar la ruptura y empeorar el neumomediastino/neumotórax.
- **D):** La prueba de urea no tiene ningún papel en perforación esofágica.

### enarm_voltres_c064_r3 (tratamiento · media)

**Respecto a las Hernias Hiatales, ¿qué diferencia clave de conducta separa la Hernia Hiatal por Deslizamiento (Tipo I, ~90-95 %) de la Hernia Hiatal Paraesofágica (Tipos II, III y IV)?**

- ✅ **A)** Tipo I (deslizamiento: la unión GE asciende al tórax): manejo MÉDICO con IBP si hay ERGE (cirugía solo si ERGE refractaria); Paraesofágica (Tipos II-IV: el fondo gástrico y/u otros órganos se hernian junto al esófago hacia el tórax): alto riesgo de VÓLVULO GÁSTRICO, estrangulación, necrosis y perforación -> indicación de REPARACIÓN QUIRÚRGICA en toda hernia paraesofágica SINTOMÁTICA (tríada de Borchardt en vólvulo gástrico agudo: dolor epigástrico severo + arcadas improductivas sin vómito + imposibilidad de pasar sonda nasogástrica).
- **B)** Tipo I requiere cirugía de urgencia en el 100 % de los casos asintomáticos.
- **C)** Las hernias paraesofágicas nunca se estrangulan ni se operan.
- **D)** En el vólvulo gástrico la sonda nasogástrica pasa siempre con total facilidad.

**Explicación:** La hernia por deslizamiento (Tipo I) es muy común y solo se trata médicamente (IBP) si produce ERGE. Las hernias paraesofágicas (II-IV) conllevan riesgo de vólvulo gástrico agudo (Tríada de Borchardt: dolor epigástrico + arcadas sin vómito + imposibilidad de pasar SNG -> emergencia quirúrgica) y requieren reparación quirúrgica cuando son sintomáticas.

**Descarte de distractores:**
- **B):** Las hernias tipo I asintomáticas no requieren tratamiento alguno.
- **C):** Las paraesofágicas son precisamente las que tienen riesgo catastrófico de vólvulo y estrangulación.
- **D):** La imposibilidad de avanzar una sonda nasogástrica es uno de los 3 pilares de la Tríada de Borchardt del vólvulo gástrico.

## 65. enarm_voltres_c065 — Cirugía General · Fiebre Postoperatoria (5 Ws), Lesión de Vía Biliar (Strasberg) y Síndrome de Mirizzi / Klatskin

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-237-09 Colecistitis y Colelitiasis / Clasificación de Strasberg y Bismuth-Corlette · **NOM:** NOM-045-SSA2-2005 · **Enlace Assist:** /apps/cx/ · **Etiquetas:** gpc_nom

> Femenina de 47 años fue sometida a colecistectomía laparoscópica 'difícil' por colecistitis crónica agudizada hace 5 días. Acude a urgencias con fiebre de 38.7 °C, dolor abdominal difuso progresivo, distensión e ictericia escleral nueva. Laboratorios: bilirrubina total 5.8 mg/dL (directa 4.9 mg/dL), fosfatasa alcalina 390 U/L, leucocitos 15,600/mm3. El ultrasonido abdominal muestra líquido libre subhepático abundante (biloma) y dilatación de la vía biliar intrahepática.

### enarm_voltres_c065_r1 (estudio_inicial · media)

**Ante sospecha de Lesión Iatrogénica de la Vía Biliar (Clasificación de Strasberg A a E) o fuga biliar post-colecistectomía, ¿cuál es el estudio NO INVASIVO anatómico de elección para mapear la integridad del árbol biliar (y qué lesión se repara con derivación biliodigestiva en Y de Roux)?**

- **A)** Radiografía simple de abdomen en decúbito.
- ✅ **B)** Colangiorresonancia magnética (Colangio-RM / MRCP) (mapea con precisión anatómica el árbol biliar proximal y distal para clasificar Strasberg; en fugas menores del conducto cístico [Strasberg A] la CPRE con esfinterotomía y prótesis/stent es curativa; en sección completa/estenosis del hepático común o colédoco [Strasberg E] el tratamiento definitivo es reconstrucción por cirujano hepatobiliar mediante HEPATICOYEYUNOANASTOMOSIS en Y de Roux).
- **C)** Reoperación inmediata por cirujano general realizando anastomosis término-terminal sin drenaje ni mapeo.
- **D)** Solo administrar omeprazol y esperar 3 semanas.

**Explicación:** La clasificación de Strasberg guía la conducta: A (fuga de muñón cístico o conducto de Luschka -> drenaje del biloma + CPRE con stent, cura >90 %), E (lesión circunferencial/sección del hepático común/colédoco -> drenaje de sepsis/biloma + Colangio-RM + derivación hepatoyeyunal en Y de Roux por equipo experto hepatobiliar). La técnica preventiva clave en quirófano es lograr la Visión Crítica de Seguridad de Strasberg antes de cortar cualquier estructura.

**Descarte de distractores:**
- **A):** La placa simple no visualiza la anatomía de los conductos biliares.
- **C):** Las anastomosis término-terminales directas del colédoco seccionado tienen altísima tasa de estenosis isquémica y falla; requieren Y de Roux.
- **D):** Un biloma infectado con ictericia obstructiva progresa a peritonitis biliar y sepsis si no se drena y estudia.

### enarm_voltres_c065_r2 (diagnostico · facil)

**Según la regla clínica clásica de la Fiebre Postoperatoria (5 Ws en inglés), ¿cuál es la causa más frecuente según el día postoperatorio (días 1-2, días 3-5, días 5-7 y >7 días)?**

- ✅ **A)** Días 1-2 ('Wind'): atelectasia / neumonía temprana (si fiebre en las primeras 24-48 h con herida eritematosa muy dolorosa/crepitación descartar infección necrosante por S. pyogenes o Clostridium); Días 3-5 ('Water'): infección de vías urinarias (sonda Foley); Días 5-7 ('Wound' / 'Walking'): infección de sitio quirúrgico (ISQ) y TVP/TEP; >7 días ('Wonder drugs'): fiebre medicamentosa / absceso profundo.
- **B)** Días 1-2: siempre es infección de sitio quirúrgico por S. aureus.
- **C)** Días 3-5: hipertermia maligna anestésica tardía.
- **D)** Las 5 Ws no incluyen tromboembolismo venoso (TVP/TEP).

**Explicación:** La regla temporal orienta el estudio racional de fiebre postoperatoria: Wind (pulmón/atelectasia-neumonía, 24-48 h), Water (IVU por catéter, día 3-5), Walking (TVP/TEP, día 4-7), Wound (ISQ, día 5-7 — EXCEPCIÓN crítica: celulitis/fascitis en <24-48 h sugiere S. pyogenes o Clostridium perfringens), Wonder drugs (fármacos/abscesos, >7 días).

**Descarte de distractores:**
- **B):** La ISQ típica por S. aureus se manifiesta clásicamente entre los días 5 y 7 postoperatorios (salvo S. pyogenes/Clostridium que son hiperagudas en <24-48 h).
- **C):** La hipertermia maligna ocurre en el transoperatorio o primeras horas tras succinilcolina/halogenados (tratamiento: dantroleno IV).
- **D):** Walking representa precisamente TVP/TEP por inmovilización postoperatoria.

### enarm_voltres_c065_r3 (diagnostico · media)

**¿Qué dos entidades biliares obstructivas se definen respectivamente como: 1) compresión extrínseca (o fístula) del conducto hepático común causada por un cálculo impactado en el cuello vesicular/bolsa de Hartmann; y 2) colangiocarcinoma localizado exactamente en la bifurcación de los conductos hepáticos derecho e izquierdo?**

- **A)** 1) Síndrome de Budd-Chiari; 2) Tumor de Krukenberg.
- ✅ **B)** 1) Síndrome de MIRIZZI (clasificación de Csendes I-IV, alto riesgo de lesión de vía biliar durante colecistectomía); 2) Tumor de KLATSKIN (colangiocarcinoma hiliar perihiliar — clasificación de Bismuth-Corlette, asociado a colangitis esclerosante primaria y quistes de colédoco).
- **C)** 1) Síndrome de Bouveret; 2) Tumor de Pancoast.
- **D)** 1) Enfermedad de Caroli; 2) Tumor de GIST.

**Explicación:** Dos epónimos quirúrgicos hepatobiliares muy preguntados en el ENARM: Síndrome de Mirizzi (cálculo impactado en bolsa de Hartmann/cístico que comprime o fistuliza el hepático común -> ictericia obstructiva benigna) y Tumor de Klatskin (colangiocarcinoma hiliar en la confluencia de hepáticos derecho e izquierdo -> dilatación intrahepática con vesícula colapsada).

**Descarte de distractores:**
- **A):** Budd-Chiari es trombosis de venas suprahepáticas y Krukenberg es metástasis ovárica de cáncer gástrico.
- **C):** Bouveret es íleo biliar duodenal y Pancoast es cáncer del ápice pulmonar.
- **D):** Caroli es dilatación quística congénita de conductos intrahepáticos.

## 66. enarm_voltres_c066 — Traumatología y Ortopedia · Luxación Glenohumeral (Anterior vs Posterior) y Lesión del Manguito Rotador

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-596-12 Diagnóstico y Tratamiento de Luxación Glenohumeral / GPC Síndrome de Hombro Doloroso · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/tyo/ · **Etiquetas:** urgencias

> Masculino de 24 años sufre caída practicando baloncesto con el brazo derecho en abducción y rotación externa forzadas. Acude a urgencias sujetándose el brazo con el antebrazo contralateral, manteniendo el hombro en discreta abducción y rotación externa fija, con pérdida del contorno redondeado del deltoides ('signo de la charretera'). Antes de intentar la reducción se documenta hipoestesia en la cara lateral del hombro ('parche del deltoides'). Las radiografías AP y axilar confirman una luxación glenohumeral ANTERIOR (subcoracoidea) sin fractura desplazada.

### enarm_voltres_c066_r1 (diagnostico · facil)

**¿Qué nervio periférico está lesionado (el MÁS FRECUENTEMENTE afectado en la luxación anterior de hombro — >95 % de todas las luxaciones de hombro) y qué dos lesiones osteocartilaginosas clásicas predisponen a inestabilidad recurrente?**

- **A)** Nervio radial — lesión de Holstein-Lewis y de Monteggia.
- **B)** Nervio cubital — lesión de Bennett y de Rolando.
- ✅ **C)** Nervio AXILAR (circunflejo) (sensibilidad en cara lateral del deltoides y función motora de deltoides/redondo menor — obligatoria su exploración pre y post-reducción); lesiones clásicas asociadas: lesión de BANKART (avulsión del labrum glenoideo anteroinferior) y lesión de HILL-SACHS (fractura por impactación posterolateral de la cabeza humeral contra el borde glenoideo).
- **D)** Nervio musculocutáneo — lesión de Stener.

**Explicación:** La luxación anterior glenohumeral (>95 %) ocurre por abducción + rotación externa, produce el signo de la charretera y lesiona con mayor frecuencia el NERVIO AXILAR (evaluar siempre sensibilidad del deltoides antes y después de reducir con maniobra de tracción-contratracción, Kocher modificada o Milch). Las lesiones de Bankart (labrum anteroinferior) y Hill-Sachs (impactación posterolateral de cabeza humeral) explican la alta recurrencia en jóvenes.

**Descarte de distractores:**
- **A):** El nervio radial se lesiona en fracturas de la diáfisis humeral (fractura de Holstein-Lewis en tercio distal).
- **B):** Bennett y Rolando son fracturas intraarticulares de la base del primer metacarpiano.
- **D):** La lesión de Stener ocurre en la ruptura del ligamento colateral cubital del pulgar ('pulgar del esquiador').

### enarm_voltres_c066_r2 (diagnostico · media)

**En contraste, ¿qué dos mecanismos traumáticos clásicos causan una Luxación Glenohumeral POSTERIOR (brazo fijo en aducción y rotación INTERNA, incapaz de rotar externamente) y qué signo radiográfico típico suele pasar desapercibido en la proyección AP simple si no se pide proyección axilar o en 'Y' escapular?**

- ✅ **A)** Mecanismos clásicos: CRISIS CONVULSIVAS TÓNICO-CLÓNICAS y DESCARGAS ELÉCTRICAS (contracción violenta de rotadores internos potentes como subescapular/pectoral/dorsal ancho) — signo en Rx AP: 'SIGNO DE LA BOMBILLA' (lightbulb sign) por rotación interna fija de la cabeza humeral.
- **B)** Mecanismo: caída con mano extendida — signo de la gaviota.
- **C)** Mecanismo: carga de pesas en abducción — signo de la doble burbuja.
- **D)** Mecanismo: trauma directo en codo — signo del peldaño clavicular.

**Explicación:** Hasta el 50 % de las luxaciones posteriores de hombro pasan inadvertidas en la placa AP inicial si no se buscan el 'signo de la bombilla' (pérdida de la asimetría normal de las tuberosidades) y el bloqueo total a la rotación externa pasiva; por ello la proyección axilar o en 'Y' escapular es indispensable tras convulsiones o electrocución.

**Descarte de distractores:**
- **B):** La caída sobre mano extendida suele causar fractura de Colles, escafoides o luxación anterior de hombro.
- **C):** La doble burbuja es un signo radiológico abdominal de atresia duodenal.
- **D):** El signo de la tecla/peldaño clavicular corresponde a luxación acromioclavicular.

### enarm_voltres_c066_r3 (diagnostico · facil)

**En un adulto de 58 años que acude por hombro doloroso crónico nocturno que le impide dormir sobre el lado afectado y dificultad para elevar el brazo por encima de la cabeza (arco doloroso entre 60° y 120°), con maniobras de Neer, Hawkins-Kennedy y prueba de la 'lata vacía' (Jobe) positivas, ¿cuál es el tendón del manguito rotador MÁS FRECUENTEMENTE lesionado?**

- **A)** Tendón del músculo subescapular (evaluado con prueba de Gerber / lift-off).
- **B)** Tendón del músculo redondo menor.
- ✅ **C)** Tendón del músculo SUPRAESPINOSO (abductor inicial del hombro en los primeros 15-30°, pinzado bajo el arco acromioclavicular; estudio de imagen inicial: ultrasonido de hombro o RM en sospecha de ruptura completa; 1a línea en tendinopatía/pinzamiento: rehabilitación + AINE).
- **D)** Tendón del músculo pectoral mayor.

**Explicación:** El supraespinoso es el tendón más frecuentemente afectado en el síndrome de pinzamiento subacromial y rupturas del manguito rotador (prueba de Jobe / lata vacía). El subescapular (rotador interno) se evalúa con la prueba de Gerber (lift-off) y Belly-press.

**Descarte de distractores:**
- **A):** El subescapular es el único rotador interno del manguito y se evalúa con la prueba de Gerber, no con Jobe.
- **B):** El redondo menor es rotador externo y rara vez se rompe de forma aislada.
- **D):** El pectoral mayor no forma parte del manguito rotador (SITS: Supraespinoso, Infraespinoso, Teres/redondo menor y Subescapular).

## 67. enarm_voltres_c067 — Traumatología y Ortopedia · Trauma de Rodilla (LCA, Meniscos y Luxación de Rodilla / Arteria Poplítea)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-663-13 Diagnóstico y Tratamiento de las Lesiones de Ligamento Cruzado Anterior / GPC Meniscos · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/tyo/ · **Etiquetas:** urgencias

> Femenina de 22 años, jugadora de fútbol soccer, realiza un giro brusco (pivoteo) sobre la rodilla derecha fija en el césped sin contacto directo; siente y escucha un chasquido audible ('pop'), cae al suelo con dolor agudo e incapacidad para seguir jugando y desarrolla derrame articular tenso (hemartrosis) en las primeras 2 horas. En la exploración física, con la rodilla en flexión de 20-30°, presenta marcada traslación anterior de la tibia sin tope firme (prueba de Lachman positiva).

### enarm_voltres_c067_r1 (diagnostico · facil)

**¿Cuál es la estructura lesionada (causa #1 de hemartrosis traumática aguda rápida <2-4 h en rodilla), la prueba física MÁS SENSIBLE para diagnosticarla y los 3 componentes de la 'Tríada Infeliz de O'Donoghue'?**

- **A)** Ligamento cruzado posterior — prueba del cajón posterior exclusivamente.
- ✅ **B)** Ligamento CRUZADO ANTERIOR (LCA) — prueba exploratoria MÁS SENSIBLE: PRUEBA DE LACHMAN (a 20-30° de flexión, superior al cajón anterior; estudio de imagen confirmatorio estándar de oro: Resonancia Magnética); Tríada infeliz de O'Donoghue (mecanismo en valgo + rotación externa): LCA + Ligamento Colateral Medial (LCM) + Menisco Medial (aunque en lesiones agudas por RM el menisco lateral también se lesiona frecuentemente).
- **C)** Tendón rotuliano — signo del témpano sin inestabilidad.
- **D)** Menisco medial aislado — derrame siempre inmediato en 15 minutos con Lachman positivo.

**Explicación:** Pivoteo sin contacto + 'pop' + hemartrosis rápida (<2-4 h) + Lachman positivo confirman ruptura del LCA (el ligamento que impide la traslación anterior de la tibia y controla la estabilidad rotacional). La prueba de Lachman es la más sensible (~85-95 %) y el pivot-shift es la más específica.

**Descarte de distractores:**
- **A):** El LCP se lesiona por trauma directo anterior contra la tibia flexionada ('lesión del tablero de automóvil') y produce cajón posterior positivo.
- **C):** La ruptura del tendón rotuliano produce incapacidad para extender activamente la rodilla y rótula alta en radiografía lateral.
- **D):** Las lesiones meniscales aisladas producen derrame TARDÍO (12-24 horas), bloqueo articular y pruebas de McMurray/Apley positivas con Lachman negativo.

### enarm_voltres_c067_r2 (diagnostico · facil)

**En otro paciente que acude tras una torsión de rodilla con dolor en la interlínea medial, episodios de bloqueo articular verdadero (rodilla atascada sin poder extender por completo — lesión en 'asa de balde'), derrame moderado aparecido a las 24 horas y chasquido doloroso al rotar externamente la tibia mientras se extiende la rodilla flexionada (maniobra de McMurray positiva), ¿qué estructura está lesionada?**

- **A)** Ligamento colateral lateral únicamente.
- **B)** Bursa prerrotuliana.
- ✅ **C)** MENISCO MEDIAL (las lesiones en zona roja-roja periférica vascularizada son candidatas a sutura/reparación meniscal artroscópica; las lesiones en zona blanca-blanca avascular irreductibles con bloqueo se manejan con meniscectomía parcial artroscópica conservando la mayor cantidad de menisco posible para prevenir artrosis).
- **D)** Nervio peroneo común.

**Explicación:** El menisco medial (en forma de C, menos móvil por su fijación al LCM) se lesiona más que el lateral en traumas crónicos/degenerativos, manifestándose con dolor en interlínea articular, derrame tardío (12-24 h), bloqueo mecánico (desgarro en asa de balde) y pruebas de McMurray, Thessaly y Apley positivas.

**Descarte de distractores:**
- **A):** El ligamento colateral lateral se evalúa mediante bostezo en varo, no con McMurray ni bloqueo articular.
- **B):** La bursitis prerrotuliana ('rodilla de criada') produce inflamación superficial anterior a la rótula sin bloqueo intraarticular.
- **D):** El nervio peroneo común (cuello del peroné) produce pie caído (incapacidad de dorsiflexión), no bloqueo meniscal.

### enarm_voltres_c067_r3 (complicacion · dificil)

**En un motociclista de 30 años que sufre una LUXACIÓN COMPLETA DE RODILLA (lesión multiligamentaria grave, incluso si llegó ya reducida espontáneamente a urgencias), ¿qué lesión vascular potencialmente catastrófica (hasta 20-40 % de incidencia, riesgo de amputación >80 % si no se repara en <6-8 h) es OBLIGATORIO descartar de inmediato?**

- **A)** Trombosis de la vena safena menor.
- **B)** Lesión de la arteria pedia exclusivamente.
- ✅ **C)** LESIÓN DE LA ARTERIA POPLÍTEA (evaluar pulsos distales + Índice Tobillo-Brazo [ITB] de inmediato: si hay signos duros de isquemia -> exploración vascular urgente en quirófano; si pulsos presentes pero ITB <0.90 -> Angio-TC de extremidad inferior urgente; vigilar también lesión del nervio peroneo común).
- **D)** Aneurisma de la arteria femoral profunda.

**Explicación:** Candado ortopédico-vascular clásico ENARM: toda luxación de rodilla (tibiofemoral, NO confundir con luxación de rótula) conlleva altísimo riesgo de lesión/disección intimal de la ARTERIA POPLÍTEA (anclada proximalmente en el hiato aductor y distalmente en el arco del sóleo). Incluso con pulsos palpables iniciales, se debe medir ITB seriado (<0.90 -> Angio-TC) y vigilar 24-48 horas.

**Descarte de distractores:**
- **A):** La vena safena menor es superficial y su lesión no amenaza la viabilidad de la extremidad.
- **B):** La arteria pedia está en el dorso del pie, lejos del pivote tibiofemoral.
- **D):** La arteria femoral profunda irriga el muslo proximal, no cruza la fosa poplítea.

## 68. enarm_voltres_c068 — Traumatología y Ortopedia · Fractura Inestable de Pelvis y Síndrome de Embolia Grasa (Criterios de Gurd)

**Troncal:** cx · **Idioma:** es · **GPC:** Manual ATLS 10a ed. Trauma Pélvico / GPC Fractura Diafisaria de Fémur y Embolia Grasa · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/tyo/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 29 años sufre colisión frontal en motocicleta resultando con fractura diafisaria cerrada de fémur derecho y fractura inestable de anillo pélvico en 'libro abierto' (diástasis de sínfisis púbica >3 cm). Ingresa en choque hemorrágico (TA 78/48 mmHg, FC 130 lpm, eFAST abdominal NEGATIVO para líquido libre intraperitoneal). A las 36 horas de su ingreso, mientras esperaba osteosíntesis femoral definitiva, desarrolla de forma aguda hipoxemia severa (SpO2 83 %, PaO2/FiO2 160), taquipnea, confusión/somnolencia fluctuante sin lesión craneal en TC, fiebre de 38.7 °C, trombocitopenia y un EXANTEMA PETEQUIAL en conjuntivas, axilas, cuello y tórax superior.

### enarm_voltres_c068_r1 (tratamiento · media)

**Durante la reanimación inicial en urgencias ante la fractura inestable de pelvis en 'libro abierto' con choque hemorrágico y eFAST negativo, ¿cuál es el origen anatómico MÁS FRECUENTE del sangrado pélvico (~80-85 %) y la maniobra mecánica inmediata OBLIGATORIA en sala de choque?**

- **A)** Origen: ruptura de la aorta abdominal — laparotomía media inmediata.
- ✅ **B)** Origen: PLEXO VENOSO PRESACRO / RETROPERITONEAL y superficies óseas esponjosas fracturadas (~80-85 %; solo ~10-15 % es arterial) — maniobra inmediata salvavidas: CIERRE Y ESTABILIZACIÓN CIRCUNFERENCIAL DE LA PELVIS con faja/sábana pélvica centrada a nivel de los TROCÁNTERES MAYORES (reduce el volumen pélvico y genera efecto tampón; NO repetir la maniobra de compresión/distracción pélvica porque rompe el coágulo; si persiste inestable -> empaquetamiento pélvico preperitoneal y/o angioembolización).
- **C)** Origen: arteria femoral superficial — colocar sábana apretada sobre las crestas ilíacas superiores.
- **D)** Realizar sondaje uretral forzado inmediato incluso si existe sangre en el meato uretral.

**Explicación:** Reglas ATLS de trauma pélvico inestable: 1) El 80-85 % del sangrado es venoso presacro/óseo; 2) Colocar faja/sábana pélvica centrada exactamente sobre los TROCÁNTERES MAYORES (y rotar internamente ambos pies/rodillas) para cerrar el volumen pélvico; 3) Jamás re-examinar repetidamente la inestabilidad mecánica; 4) Ante uretrorragia, hematoma escrotal/perineal o próstata ascendida, NO sondar -> realizar uretrografía retrógrada primero.

**Descarte de distractores:**
- **A):** Con eFAST negativo en una fractura de pelvis abierta, abrir el peritoneo con laparotomía media descomprime el hematoma retroperitoneal causando exanguinación mortal.
- **C):** Colocar la faja sobre las crestas ilíacas (muy arriba) NO cierra el anillo pélvico y empeora la diástasis.
- **D):** Sondar a ciegas ante sospecha de lesión uretral convierte una ruptura parcial en sección uretral completa.

### enarm_voltres_c068_r2 (diagnostico · facil)

**¿Cuál es el diagnóstico del cuadro desarrollado a las 36 horas de evolución (tríada clásica de insuficiencia respiratoria/hipoxemia + deterioro neurológico + petequias en conjuntivas/axilas/tórax superior = Criterios Mayores de Gurd)?**

- **A)** Tromboembolia pulmonar séptica por estafilococo.
- **B)** Sepsis urinaria por sonda Foley.
- ✅ **C)** SÍNDROME DE EMBOLIA GRASA (aparición clásica a las 24-72 horas tras fracturas de huesos largos [fémur/tibia] o pelvis; cumple los 3 Criterios Mayores de Gurd: insuficiencia respiratoria, alteración neurológica central no explicada por TCE y rash petequial característico; más criterios menores: fiebre, taquicardia, trombocitopenia y anemia súbita).
- **D)** Hematoma epidural tardío.

**Explicación:** La tríada clínica de Gurd (hipoxemia/SDRA + alteración del SNC + petequias en tórax anterior/cuello/axilas/conjuntivas) a las 24-72 horas de una fractura de fémur o pelvis es patognomónica de Síndrome de Embolia Grasa (las gotas de grasa medular embolizan a capilares pulmonares y sistémicos liberando ácidos grasos libres inflamatorios).

**Descarte de distractores:**
- **A):** La TEP no produce el clásico exantema petequial en conjuntivas/axilas/tórax superior ni confusión fluctuante con microembolias cerebrales en 'campo estrellado' en RM.
- **B):** No hay síntomas urinarios ni fiebre séptica aislada que explique el exantema petequial característico.
- **D):** La TC de cráneo descartó hematoma epidural o lesión traumática.

### enarm_voltres_c068_r3 (tratamiento · media)

**¿Cuál es la medida PREVENTIVA MÁS EFICAZ para reducir la incidencia del Síndrome de Embolia Grasa y cuál es el tratamiento de elección una vez establecido?**

- ✅ **A)** Prevención #1: ESTABILIZACIÓN Y FIJACIÓN QUIRÚRGICA TEMPRANA (<24 horas) de las fracturas de huesos largos (clavo intramedular o fijador externo en control de daños ortopédico); Tratamiento establecido: SOPORTE RESPIRATORIO Y HEMODINÁMICO EN UCI (oxígeno, ventilación protectora si SDRA, volumen adecuado — NO existe fármaco específico: ni heparina, ni alcohol IV ni corticosteroides de rutina han demostrado eficacia concluyente en tratamiento establecido).
- **B)** Tratamiento específico curativo: anticoagulación trombolítica sistémica con alteplasa IV.
- **C)** Prevención: mantener la fractura de fémur en tracción sin fijar durante 3 semanas.
- **D)** Tratamiento específico: infusión IV de etanol al 10 %.

**Explicación:** La inmovilización y fijación precoz (<24 h) de fracturas de fémur/tibia reduce drásticamente el paso continuo de médula grasa al torrente venoso. Una vez instaurado, el síndrome de embolia grasa suele ser autolimitado y su manejo es 100 % de soporte respiratorio/hemodinámico en UCI.

**Descarte de distractores:**
- **B):** La trombólisis está absolutamente contraindicada en politrauma/fractura de pelvis (hemorragia mortal) y no disuelve glóbulos de grasa.
- **C):** Retrasar la estabilización del fémur incrementa notablemente la incidencia de embolia grasa y SDRA.
- **D):** El etanol IV es una medida histórica obsoleta sin eficacia clínica.

## 69. enarm_voltres_c069 — Traumatología y Ortopedia · Tobillo (Reglas de Ottawa, Clasificación de Danis-Weber) y Ruptura del Tendón de Aquiles

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-034-08 Diagnóstico y Manejo del Esguince de Tobillo / GPC Fracturas de Tobillo · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/tyo/ · **Etiquetas:** urgencias

> Se presentan dos adultos en urgencias de traumatología. Paciente 1 (masculino de 30 años): sufre mecanismo de inversión forzada del tobillo derecho jugando basquetbol; acude con dolor y edema lateral, logra dar 4 pasos cojeando con apoyo, NO tiene dolor óseo en el borde posterior de los últimos 6 cm de ambos maléolos ni en el navicular ni en la base del 5o metatarsiano. Paciente 2 (masculino de 41 años, usuario reciente de levofloxacino): durante un partido de tenis sintió un golpe seco en la pantorrilla ('como si le hubieran pateado atrás del tobillo') con chasquido audible; al comprimir el tríceps sural con el paciente en decúbito prono NO se produce flexión plantar del pie (signo de Thompson positivo).

### enarm_voltres_c069_r1 (estudio_inicial · facil)

**Aplicando las Reglas de Ottawa del Tobillo en el Paciente 1 (sensibilidad ~98-99 % para descartar fractura sin radiación innecesaria), ¿requiere radiografías de tobillo y cuál es el ligamento lesionado #1 en esguinces por inversión?**

- **A)** Sí requiere radiografías urgentes de tobillo, pie y rodilla en todos los esguinces.
- ✅ **B)** NO requiere radiografías (Ottawa negativo: puede dar 4 pasos y NO tiene dolor óseo en borde posterior/punta de los 6 cm distales de maléolo lateral/medial, navicular ni base del 5o metatarsiano); ligamento lesionado #1 en esguince lateral por inversión: LIGAMENTO PERONEOASTRAGALINO ANTERIOR (LPAA) -> manejo funcional PRICE/PEACE&LOVE (vendaje/tobilleras, hielo, elevación, AINE corto y rehabilitación temprana; evitar inmovilización rígida prolongada con yeso en grados I-II).
- **C)** Ligamento lesionado #1: ligamento deltoideo medial -> requiere cirugía urgente.
- **D)** Las reglas de Ottawa solo aplican a fracturas de columna cervical.

**Explicación:** Las Reglas de Ottawa indican radiografía de tobillo SOLO si hay dolor en zona maleolar + incapacidad para dar 4 pasos (en el momento o en urgencias) O dolor óseo a la palpación del borde posterior/punta de los 6 cm distales de maléolo lateral o medial (y Rx de pie si dolor en hueso navicular o base del 5o metatarsiano). El LPAA es el ligamento más débil y más frecuentemente lesionado en esguince lateral.

**Descarte de distractores:**
- **A):** El propósito de las reglas de Ottawa es precisamente evitar radiografías innecesarias cuando la probabilidad de fractura es <1-2 %.
- **C):** El ligamento deltoideo (medial) es sumamente fuerte y se lesiona por eversión forzada, no por inversión.
- **D):** Las reglas cervicales son NEXUS y Canadian C-Spine; Ottawa aplica a tobillo/pie y rodilla.

### enarm_voltres_c069_r2 (diagnostico · media)

**Si otro paciente con trauma de tobillo presenta fractura del peroné POR ENCIMA DE LA SINDESMOSIS tibioperonea distal (clasificación de Danis-Weber), ¿a qué tipo corresponde, cómo afecta la estabilidad articular y qué lesión proximal del peroné debe descartarse siempre que hay dolor medial del tobillo con placa de tobillo aparentemente sin fractura lateral?**

- **A)** Weber tipo A (infrasindesmal, estable, manejo conservador).
- **B)** Weber tipo B (transindesmal, estabilidad variable).
- ✅ **C)** Danis-Weber tipo C (suprasindesmal — SIEMPRE implica ruptura de la sindesmosis/membrana interósea e INESTABILIDAD de la mortaja -> tratamiento QUIRÚRGICO con reducción abierta + placa y fijación transindesmal); ante dolor/lesión medial de tobillo (ligamento deltoideo/maléolo medial) sin fractura lateral de tobillo, palpar y radiografiar el TERCIO PROXIMAL DEL PERONÉ para descartar FRACTURA DE MAISONNEUVE.
- **D)** Fractura de Jones (base del 5o metatarsiano en unión metafisodiafisaria).

**Explicación:** Clasificación de Danis-Weber (referencia: la sindesmosis): A = debajo de la sindesmosis (infrasindesmal, estable); B = a nivel de la sindesmosis (transindesmal); C = arriba de la sindesmosis (suprasindesmal, inestable -> cirugía). La fractura de Maisonneuve es un equivalente de Weber C muy alto (fractura del cuello/tercio proximal del peroné + ruptura completa de membrana interósea/sindesmosis + lesión medial de tobillo).

**Descarte de distractores:**
- **A):** Weber A es infrasindesmal (debajo de la sindesmosis) y suele ser estable.
- **B):** Weber B ocurre exactamente al nivel de la sindesmosis, no por encima.
- **D):** La fractura de Jones ocurre en la base del 5o metatarsiano (zona 2 de pobre vascularidad con alto riesgo de pseudoartrosis).

### enarm_voltres_c069_r3 (diagnostico · facil)

**En el Paciente 2 (signo de Thompson positivo + antecedente de fluoroquinolona + 'pedrada' en pantorrilla), ¿cuál es el diagnóstico exacto y la conducta inicial en urgencias?**

- **A)** Trombosis venosa profunda — iniciar warfarina sin inmovilizar.
- **B)** Esguince de tobillo grado I — caminar con apoyo completo de inmediato.
- ✅ **C)** RUPTURA COMPLETA DEL TENDÓN DE AQUILES (factor de riesgo farmacológico clásico: FLUOROQUINOLONAS [levofloxacino/ciprofloxacino] y esteroides; diagnóstico clínico con brecha palpable + prueba de Thompson positiva [ausencia de flexión plantar al exprimir pantorrilla]) — conducta inicial: inmovilización con férula en EQUINO (flexión plantar ~20°), descarga de apoyo y referencia a traumatología para manejo funcional acelerado vs reparación quirúrgica (menor tasa de rerruptura en deportistas activos).
- **D)** Fascitis plantar aguda — infiltración inmediata de esteroide en el tendón de Aquiles.

**Explicación:** El signo de Thompson positivo (al comprimir los gemelos el pie NO hace flexión plantar) es altamente sensible y específico (>95 %) para ruptura completa del tendón de Aquiles (fuertemente asociada a fluoroquinolonas). La inmovilización inicial en equino aproxima los cabos tendinosos.

**Descarte de distractores:**
- **A):** La TVP no produce signo de Thompson positivo ni brecha tendinosa palpable tras chasquido jugando tenis.
- **B):** Permitir apoyo y dorsiflexión completa separa aún más los cabos rotos del tendón.
- **D):** Está ESTRICTAMENTE PROHIBIDO infiltrar corticosteroides dentro del tendón de Aquiles porque precipitan su necrosis y ruptura.

## 70. enarm_voltres_c070 — Ortopedia Oncológica · Tumores Óseos Primarios (Osteosarcoma, Sarcoma de Ewing, Células Gigantes y Osteoma Osteoide)

**Troncal:** cx · **Idioma:** es · **GPC:** GPC IMSS-197-09 Diagnóstico y Tratamiento del Osteosarcoma en Niños y Adolescentes / GPC Sarcoma de Ewing · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/tyo/ · **Etiquetas:** urgencias

> Se presentan tres pacientes jóvenes en consulta de ortopedia oncológica. Paciente 1 (masculino de 15 años): dolor óseo progresivo de 3 meses en rodilla derecha (metáfisis femoral distal) con aumento de volumen y fosfatasa alcalina muy elevada; radiografía muestra lesión mixta lítico-blástica agresiva metafisaria con reacción perióstica en 'rayos de sol naciente' y triángulo de Codman. Paciente 2 (niño de 11 años): fiebre, VSG elevada y dolor en DIÁFISIS femoral con reacción perióstica laminar en 'capas de cebolla' (simulando osteomielitis) y translocación t(11;22). Paciente 3 (joven de 20 años): dolor nocturno muy focal en tibia que lo despierta y desaparece espectacularmente en 30 minutos tras tomar aspirina o ibuprofeno, con nidus radiolúcido <1.5 cm rodeado de esclerosis intensa en TC.

### enarm_voltres_c070_r1 (diagnostico · facil)

**¿Cuál es el diagnóstico exacto de los Pacientes 1, 2 y 3 respectivamente?**

- **A)** 1) Condrosarcoma; 2) Mieloma múltiple; 3) Osteocondroma.
- ✅ **B)** 1) OSTEOSARCOMA (tumor óseo maligno primario #1 en niños/adolescentes; localización #1: metáfisis alrededor de la rodilla [fémur distal/tibia proximal], asociado a radiación, enfermedad de Paget en ancianos y retinoblastoma RB1; 'sol naciente' + triángulo de Codman); 2) SARCOMA DE EWING (2o tumor óseo maligno en niños/adolescentes; localización DIAFISARIA de huesos largos/pelvis; 'capas de cebolla' + células pequeñas redondas azules + translocación t(11;22) [EWSR1-FLI1]); 3) OSTEOMA OSTEOIDE (tumor benigno productor de prostaglandinas -> dolor nocturno que cede dramáticamente con AAS/AINE; nidus <1.5-2 cm).
- **C)** 1) Sarcoma de Ewing; 2) Osteosarcoma; 3) Tumor de células gigantes.
- **D)** 1) Osteocondroma; 2) Osteoma osteoide; 3) Osteosarcoma.

**Explicación:** Tríada radiológica obligatoria de tumores óseos ENARM: 1) Osteosarcoma = metáfisis rodilla + sol naciente + triángulo de Codman (tratamiento: quimioterapia neoadyuvante + cirugía preservadora de extremidad + quimioterapia adyuvante; metástasis #1 a PULMÓN); 2) Sarcoma de Ewing = diáfisis + fiebre/imita osteomielitis + capas de cebolla + t(11;22) (muy radiosensible y quimiosensible); 3) Osteoma Osteoide = dolor nocturno que alivia con AINE + nidus <1.5 cm (tratamiento definitivo si refractario a AINE: ablación por radiofrecuencia guiada por TC).

**Descarte de distractores:**
- **A):** El condrosarcoma afecta adultos mayores (pelvis/fémur proximal) con calcificaciones en 'palomitas de maíz' y es resistente a quimio/radioterapia.
- **C):** Invierte osteosarcoma (metafisario/sol naciente) y Ewing (diafisario/capas de cebolla).
- **D):** El osteocondroma es el tumor óseo BENIGNO más frecuente (exostosis sésil o pediculada con capuchón cartilaginoso orientada lejos de la articulación).

### enarm_voltres_c070_r2 (diagnostico · media)

**En un adulto joven de 28 años (fisis ya cerradas) cuya radiografía de rodilla muestra una lesión puramente EPIFISARIA (excéntrica, subcondral, lítica y multiloculada con aspecto clásico en 'pompas / burbujas de jabón'), ¿cuál es el tumor óseo característico?**

- **A)** Sarcoma de Ewing.
- **B)** Osteoma osteoide.
- ✅ **C)** TUMOR DE CÉLULAS GIGANTES (Osteoclastoma) — localización patognomónica EPIFISARIA en adultos jóvenes de 20-40 años (rodilla #1); histológicamente benigno pero localmente AGRESIVO con alta recurrencia local tras curetaje simple (curetaje ampliado + cemento/adyuvantes o denosumab en irresecables).
- **D)** Quiste óseo simple unicameral.

**Explicación:** Regla de oro por localización ósea ENARM: Epífisis en adulto joven ('burbujas de jabón') = Tumor de Células Gigantes (en niño con fisis abierta = condroblastoma). Metáfisis = Osteosarcoma, osteocondroma, quiste óseo. Diáfisis = Sarcoma de Ewing, osteoma osteoide, granuloma eosinófilo, displasia fibrosa.

**Descarte de distractores:**
- **A):** El sarcoma de Ewing es típicamente DIAFISARIO en menores de 20 años.
- **B):** El osteoma osteoide es cortical diafisario con nidus pequeño y esclerosis.
- **D):** El quiste óseo simple es metafisario central en niños ('signo del fragmento caído').

### enarm_voltres_c070_r3 (estandar_oro · media)

**¿Cuál es la regla de oro de ortopedia oncológica respecto a la BIOPSIA de un tumor óseo sospechoso de Osteosarcoma o Sarcoma de Ewing (y cuál es el tumor óseo maligno MÁS FRECUENTE global en adultos >50 años)?**

- **A)** Realizar biopsia incisional transversal amplia en cualquier hospital general antes de referir.
- ✅ **B)** La biopsia (idealmente con aguja gruesa o incisional LONGITUDINAL) debe ser planeada y ejecutada por el MISMO CIRUJANO ORTOPEDISTA ONCOLÓGICO que hará la resección definitiva (para que el trayecto contaminado pueda resecarse en bloque sin arruinar el salvamento de la extremidad); el tumor óseo maligno #1 global en adultos >50 años son las METÁSTASIS ÓSEAS (mama, próstata, pulmón, riñón, tiroides) seguidas del Mieloma Múltiple.
- **C)** Nunca se requiere biopsia ni TC de tórax antes de amputar la extremidad.
- **D)** El osteosarcoma es el tumor óseo maligno más frecuente en mayores de 70 años.

**Explicación:** Una biopsia mal colocada (ej. incisión transversal o contaminación de compartimentos neurovasculares) puede obligar a amputar una extremidad que habría sido salvable; siempre se refiere primero al centro oncológico tras RM de la extremidad y TC de tórax (pulmón es sitio #1 de metástasis de osteosarcoma).

**Descarte de distractores:**
- **A):** Las incisiones transversales contaminan múltiples compartimentos y están estrictamente prohibidas en tumores musculoesqueléticos.
- **C):** La confirmación histológica por biopsia y estadificación pulmonar son obligatorias antes de quimioterapia neoadyuvante y cirugía.
- **D):** En >50 años las metástasis óseas y el mieloma superan por muchísimo a todos los tumores óseos primarios juntos.

## 71. enarm_voltres_c071 — Toxicología · Sobredosis de Antidepresivos Tricíclicos (Amitriptilina — QRS Ancho y Bicarbonato IV)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS / Guías AACT-EAPCCT Intoxicación por Antidepresivos Tricíclicos · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Femenina de 29 años con antecedente de depresión e insomnio es traída a urgencias por sus familiares 90 minutos después de haber ingerido un frasco entero de amitriptilina (~2.5 g) en intento autolítico. A la exploración presenta agitación que progresa rápidamente a somnolencia, piel seca, caliente y enrojecida, midriasis bilateral, retención urinaria, ausencia de ruidos peristálticos, TA 84/52 mmHg y FC 134 lpm. El electrocardiograma de 12 derivaciones demuestra taquicardia sinusal con ensanchamiento del complejo QRS a 132 ms (>100 ms) y una onda R terminal prominente en aVR (>3 mm).

### enarm_voltres_c071_r1 (tratamiento · facil)

**Ante la toxicidad cardiovascular grave por antidepresivos tricíclicos (bloqueo de canales rápidos de sodio cardíacos: QRS >100 ms, R >3 mm en aVR e hipotensión), ¿cuál es el antídoto específico de PRIMERA ELECCIÓN inmediato?**

- **A)** Fisostigmina IV en bolo rápido (revierte el síndrome anticolinérgico sin riesgo cardíaco).
- **B)** Amiodarona o procainamida IV para estrechar el QRS.
- **C)** Flumazenil IV para despertar a la paciente.
- ✅ **D)** BICARBONATO DE SODIO INTRAVENOSO (bolo inicial de 1 a 2 mEq/kg IV repetible hasta estrechar el QRS <100 ms y lograr pH sérico objetivo de 7.45 a 7.55, seguido de infusión — actúa por doble mecanismo: la sobrecarga de sodio vence competitivamente el bloqueo de canales de Na+ y la alcalemia aumenta la unión del tricíclico a proteínas plasmáticas reduciendo la fracción libre tóxica).

**Explicación:** En la sobredosis de antidepresivos tricíclicos (amitriptilina, imipramina, nortriptilina), un QRS >=100 ms predice alto riesgo de convulsiones y un QRS >=160 ms predice arritmias ventriculares letales. El Bicarbonato de Sodio IV (meta pH 7.45-7.55) es el antídoto específico salvavidas. El carbón activado (1 g/kg) es útil en la 1a-2a hora SOLO tras asegurar la vía aérea.

**Descarte de distractores:**
- **A):** La FISOSTIGMINA está ESTRICTAMENTE CONTRAINDICADA en sobredosis de antidepresivos tricíclicos porque precipita bradicardia severa, asistolia y convulsiones refractarias.
- **B):** Los antiarrítmicos clase IA (procainamida), IC y III (amiodarona) bloquean aún más los canales de Na+/K+ y están proscritos (si arritmia refractaria a bicarbonato usar lidocaína o emulsión lipídica).
- **C):** El flumazenil está contraindicado en ingestas mixtas o tricíclicos porque desencadena estatus epiléptico intratable.

### enarm_voltres_c071_r2 (tratamiento · media)

**Si la paciente presenta una crisis convulsiva tónico-clónica generalizada secundaria a la toxicidad del antidepresivo tricíclico, ¿cuál es el fármaco anticonvulsivante de primera elección y qué antiepiléptico clásico está CONTRAINDICADO?**

- ✅ **A)** Primera elección: BENZODIACEPINAS IV (diazepam, lorazepam o midazolam; 2a línea: fenobarbital/propofol); CONTRAINDICADA: FENITOÍNA (bloqueador de canales de sodio que sinergiza la cardiotoxicidad de los tricíclicos y empeora las arritmias).
- **B)** Primera elección: fenitoína IV a dosis de carga de 20 mg/kg.
- **C)** Primera elección: carbamazepina oral.
- **D)** Primera elección: fisostigmina IV.

**Explicación:** Las crisis convulsivas en toxicidad por tricíclicos generan acidosis láctica que desploma el pH y agrava catastróficamente la cardiotoxicidad; deben yugularse rápido con benzodiacepinas IV (y bicarbonato) evitando fenitoína porque también bloquea canales de sodio cardíacos.

**Descarte de distractores:**
- **B):** La fenitoína está formalmente contraindicada en convulsiones por tricíclicos por potenciar el bloqueo de canales de Na+ miocárdicos.
- **C):** La carbamazepina es estructuralmente similar a los tricíclicos y bloquea canales de sodio.
- **D):** La fisostigmina provoca asistolia y empeora las convulsiones en sobredosis de tricíclicos.

### enarm_voltres_c071_r3 (diagnostico · facil)

**¿Cuál toxíndrome explica la combinación de piel seca roja y caliente, midriasis, hipertermia, íleo, globo vesical, taquicardia y delirio ('rojo como betabel, seco como hueso, ciego como murciélago, caliente como liebre, loco como sombrerero')?**

- **A)** Toxíndrome colinérgico (organofosforados).
- **B)** Toxíndrome opioide.
- ✅ **C)** Toxíndrome ANTICOLINÉRGICO (causado por atropina, escopolamina/toloache, difenhidramina y antidepresivos tricíclicos; diferenciar del simpaticomimético porque en el anticolinérgico la piel está completamente SECA [anhidrosis] y hay retención urinaria/íleo, mientras en el simpaticomimético hay DIAFORESIS profusa).
- **D)** Toxíndrome hipnótico-sedante.

**Explicación:** La piel SECA (sin sudoración), ruidos intestinales abolidos y globo vesical distinguen al instante el toxíndrome anticolinérgico del simpaticomimético (cocaína/anfetaminas, donde el paciente suda profusamente y tiene peristalsis normal/aumentada).

**Descarte de distractores:**
- **A):** El colinérgico produce miosis puntiforme, diaforesis, broncorrea, bradicardia y diarrea (DUMBELS).
- **B):** El opioide produce miosis, depresión respiratoria y bradicardia/hipotermia.
- **D):** El hipnótico-sedante (benzodiacepinas/etanol) cursa con somnolencia, hiporreflexia y signos vitales normales/bajos sin midriasis seca.

## 72. enarm_voltres_c072 — Toxicología · Intoxicación por Salicilatos (AAS) y Alcoholes Tóxicos (Metanol y Etilenglicol)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC Toxicología Clínica / Guías EXTRIP Salicilatos y Alcoholes Tóxicos · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Se atienden dos urgencias toxicológicas con acidosis metabólica de brecha aniónica (Anion Gap) elevada. Paciente 1 (adolescente de 17 años tras ingesta intencional de tabletas de ácido acetilsalicílico): presenta tinnitus (acúfenos), hiperventilación marcada (FR 32 rpm), fiebre de 38.4 °C, diaforesis y gasometría arterial con pH 7.46, PaCO2 19 mmHg, HCO3 13 mEq/L, Anion Gap 24 mEq/L (trastorno ácido-base mixto). Paciente 2 (masculino de 44 años tras beber licor adulterado clandestino hace 14 horas): ingresa con cefalea intensa, visión borrosa descrita como 'ver a través de una tormenta de nieve' (edema de papila óptica), pH 7.12, HCO3 8 mEq/L, Anion Gap 29 mEq/L y Brecha Osmolar elevada de 32 mOsm/kg.

### enarm_voltres_c072_r1 (tratamiento · media)

**En el Paciente 1 (Intoxicación por Salicilatos — patrón clásico de alcalosis respiratoria primaria por estímulo bulbar directo MÁS acidosis metabólica con Anion Gap alto por desacoplamiento de la fosforilación oxidativa), ¿cuál es el tratamiento específico clave y qué maniobra de vía aérea conlleva riesgo mortal si no se mantiene la hiperventilación?**

- **A)** Intubar precozmente y programar frecuencia respiratoria baja de 10 rpm para normalizar la PaCO2 a 40 mmHg.
- ✅ **B)** ALCALINIZACIÓN URINARIA con Bicarbonato de Sodio IV (meta pH urinario 7.5 a 8.0, reponiendo primero potasio — atrapamiento iónico que multiplica la excreción renal de salicilato) + carbón activado (múltiples dosis si tabletas con capa entérica) + HEMODIÁLISIS urgente si alteración del estado mental, edema pulmonar, LRA, pH <7.20 o salicilato >90-100 mg/dL; EVITAR intubación innecesaria (y si es obligatoria, igualar la hiperventilación alta del paciente porque permitir retención de CO2/acidemia facilita la entrada masiva de salicilato no ionizado al cerebro causando paro cardíaco).
- **C)** Administrar N-acetilcisteína IV como antídoto específico.
- **D)** Acidificar la orina con cloruro de amonio.

**Explicación:** Los salicilatos son ácidos débiles: al alcalinizar la orina (pH 7.5-8.0) se ionizan quedando 'atrapados' en el túbulo renal sin reabsorberse (atrapamiento iónico). Candado de UCI en salicilatos: si el paciente se intuba y se ventila con parámetros normales (subiendo PaCO2 y bajando el pH sanguíneo), el salicilato pasa a su forma no ionizada liposoluble inundando el SNC con muerte súbita.

**Descarte de distractores:**
- **A):** Normalizar la PaCO2 a 40 mmHg en una intoxicación grave por salicilatos precipita acidemia aguda, neurotoxicidad masiva y paro cardíaco.
- **C):** La N-acetilcisteína es el antídoto del paracetamol, no de los salicilatos.
- **D):** Acidificar la orina aumenta la reabsorción tubular y la entrada cerebral del salicilato (mortal).

### enarm_voltres_c072_r2 (tratamiento · media)

**En el Paciente 2 (Intoxicación por METANOL — licor adulterado, metabolizado por la alcohol deshidrogenasa a ÁCIDO FÓRMICO tóxico para el nervio óptico y putamen), ¿cuál es el antídoto de PRIMERA ELECCIÓN y la terapia definitiva ante alteración visual y pH 7.12?**

- **A)** Bicarbonato oral únicamente y observación 6 horas.
- ✅ **B)** FOMEPIZOL IV (inhibidor competitivo potente de la alcohol deshidrogenasa; alternativa si no disponible en México: ETANOL IV o enteral manteniendo alcoholemia 100-150 mg/dL) para bloquear la formación de ácido fórmico + ÁCIDO FOLÍNICO (leucovorina) o ácido fólico IV (acelera degradación de formato a CO2) + HEMODIÁLISIS URGENTE (indicada de inmediato ante síntomas visuales, acidosis severa pH <7.25 o niveles >50 mg/dL).
- **C)** Azul de metileno IV + naloxona.
- **D)** Carbón activado a dosis repetidas (absorbe 100 % de los alcoholes).

**Explicación:** Tanto el metanol (metabolito tóxico: ácido fórmico -> ceguera) como el etilenglicol (anticongelante; metabolitos: ácido glicólico/oxálico -> hipocalcemia, cristales de oxalato de calcio en orina y lesión renal aguda) se bloquean con FOMEPIZOL (o etanol IV si no hay fomepizol) y se depuran rápidamente con HEMODIÁLISIS ante daño orgánico/acidosis grave.

**Descarte de distractores:**
- **A):** Sin bloquear la alcohol deshidrogenasa ni dializar el ácido fórmico el paciente queda permanentemente ciego y fallece.
- **C):** El azul de metileno trata metahemoglobinemia y naloxona trata opioides.
- **D):** El carbón activado NO adsorbe alcoholes (metanol, etanol, etilenglicol), metales (hierro, litio) ni cáusticos.

### enarm_voltres_c072_r3 (diagnostico · media)

**¿Qué hallazgo en el sedimento urinario, qué alteración electrolítica y qué cofactores vitamínicos diferencian a la intoxicación por ETILENGLICOL (anticongelante dulce) de la intoxicación por metanol?**

- ✅ **A)** Etilenglicol: cristales de OXALATO DE CALCIO (en forma de sobres/envelopes o agujas) en orina + LESIÓN RENAL AGUDA + HIPOCALCEMIA (con QT largo) — cofactores adyuvantes: TIAMINA (B1) y PIRIDOXINA (B6) (en metanol: ceguera + ácido fólico/folínico).
- **B)** Etilenglicol: ceguera súbita sin daño renal — cofactor: vitamina K.
- **C)** Etilenglicol: alcalosis metabólica sin brecha aniónica — cofactor: vitamina C.
- **D)** Etilenglicol: ausencia completa de brecha osmolar en las primeras horas.

**Explicación:** Contraste dorado de alcoholes tóxicos: Metanol = licor adulterado -> ácido fórmico -> CEGUERA ('tormenta de nieve') + folato/ácido folínico. Etilenglicol = anticongelante -> ácido oxálico -> cristales de oxalato de calcio + LRA + HIPOCALCEMIA + tiamina/piridoxina. Ambos elevan la brecha osmolar al inicio y la brecha aniónica conforme se metabolizan, y ambos se tratan con Fomepizol/Etanol + Hemodiálisis.

**Descarte de distractores:**
- **B):** La toxicidad retiniana/ceguera es propia del METANOL, no del etilenglicol.
- **C):** Produce acidosis metabólica severa con Anion Gap alto, no alcalosis.
- **D):** Al inicio (antes de metabolizarse) eleva marcadamente la brecha osmolar (>10 mOsm/kg).

## 73. enarm_voltres_c073 — Toxicología · Intoxicación por Monóxido de Carbono (CO) y Metahemoglobinemia

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS / Guías Urgencias Intoxicación por Monóxido de Carbono y Metahemoglobinemia · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Se reciben en urgencias dos casos de hipoxia tisular por dishemoglobinemias. Caso 1: una familia de 3 personas (incluyendo una mujer embarazada de 28 SDG) que usó un anafre de carbón dentro de un cuarto cerrado en invierno ingresa con cefalea pulsátil intensa, náusea, mareo y confusión; el esposo presentó síncope transitorio. El oxímetro de pulso marca SpO2 de 99 % en los tres, pero la co-oximetría arterial reporta carboxihemoglobina (COHb) del 28 %. Caso 2: un lactante al que le aplicaron benzocaína tópica en encías presenta cianosis central gris-azulada intensa con SpO2 fija en 85 % que NO mejora con oxígeno al 100 %, PaO2 arterial normal alta (260 mmHg) y sangre arterial de color café chocolate.

### enarm_voltres_c073_r1 (tratamiento · facil)

**En el Caso 1 (Intoxicación por Monóxido de Carbono — el CO tiene afinidad ~200-240 veces mayor por la hemoglobina que el O2 y desvía la curva de disociación a la IZQUIERDA), ¿por qué el oxímetro de pulso marcó falsamente 99 %, cuál es el tratamiento INMEDIATO y qué pacientes requieren OXÍGENO HIPERBÁRICO?**

- ✅ **A)** El oxímetro estándar NO distingue oxihemoglobina de carboxihemoglobina (y la PaO2 arterial también sale normal; exige CO-OXIMETRÍA); tratamiento inmediato: OXÍGENO AL 100 % NORMOBÁRICO por mascarilla reservorio (reduce la vida media de la COHb de ~4-5 horas a ~60-90 minutos); indicaciones de CÁMARA HIPERBÁRICA (reduce vida media a ~20-30 min y previene secuelas neuropsiquiátricas tardías): EMBARAZO (COHb >15-20 %, porque la HbF tiene aún mayor afinidad por CO), pérdida de conciencia/síncope, déficit neurológico, isquemia cardíaca, acidosis severa o COHb >25 %.
- **B)** Con SpO2 de 99 % se descarta hipoxia por CO y se egresan con paracetamol.
- **C)** Administrar azul de metileno IV para desplazar el monóxido de carbono.
- **D)** Administrar oxígeno al 24 % únicamente para no provocar hiperoxia.

**Explicación:** El oxímetro de pulso de 2 longitudes de onda lee la carboxihemoglobina igual que la oxihemoglobina (SpO2 falsamente normal de 98-100 %!). El tratamiento inmediato es O2 al 100 % (reduce vida media de ~300 min a ~80 min) y referir a cámara hiperbárica a embarazadas (>15-20 %), síncope/coma, isquemia miocárdica o COHb >25 %.

**Descarte de distractores:**
- **B):** Confiar en la SpO2 estándar en intoxicación por CO es una trampa mortal clásica.
- **C):** El azul de metileno trata metahemoglobinemia, NO intoxicación por monóxido de carbono.
- **D):** Se requiere FiO2 del 100 % para desplazar competitivamente el CO de la hemoglobina y de la citocromo oxidasa.

### enarm_voltres_c073_r2 (tratamiento · facil)

**En el Caso 2 (Metahemoglobinemia inducida por benzocaína — también causada por dapsona, nitritos/nitratos y fenazopiridina: oxidación del hierro hemo de ferroso Fe2+ a férrico Fe3+ incapaz de transportar O2, dando sangre color chocolate y brecha de saturación con SpO2 fija ~85 % y PaO2 alta), ¿cuál es el antídoto específico de primera elección y en qué condición genética está CONTRAINDICADO?**

- **A)** Hidroxocobalamina IV — contraindicada en insuficiencia renal.
- ✅ **B)** AZUL DE METILENO IV (1 a 2 mg/kg en 5 min, reduce Fe3+ de vuelta a Fe2+ vía NADPH-metahemoglobina reductasa; indicado en sintomáticos o MetHb >20-30 %) — CONTRAINDICADO (ineficaz y provoca hemólisis severa) en pacientes con DEFICIENCIA DE G6PD (en quienes falta NADPH -> usar ÁCIDO ASCÓRBICO / Vitamina C IV a dosis altas o exanguinotransfusión).
- **C)** Deferoxamina IV — contraindicada en niños.
- **D)** N-acetilcisteína IV — contraindicada en asma.

**Explicación:** Sangre color chocolate + cianosis refractaria a O2 + SpO2 fija en ~85 % con PaO2 normal/alta ('saturation gap') = Metahemoglobinemia (confirmar por co-oximetría). Antídoto: Azul de Metileno IV (1-2 mg/kg), salvo en déficit de G6PD (donde se usa Vitamina C IV). Recordar que el azul de metileno también es IMAO y puede precipitar síndrome serotoninérgico si toma ISRS.

**Descarte de distractores:**
- **A):** La hidroxocobalamina (vitamina B12a) es el antídoto de elección para intoxicación por CIANURO (incendios en espacios cerrados con acidosis láctica severa >8-10 mmol/L).
- **C):** La deferoxamina es el quelante específico en intoxicación por HIERRO.
- **D):** La N-acetilcisteína es el antídoto del paracetamol.

### enarm_voltres_c073_r3 (tratamiento · media)

**Si una víctima de incendio doméstico en espacio cerrado ingresa con hollín en nariz/boca, coma súbito, hipotensión severa y acidosis láctica extrema (lactato >10 mmol/L) con sangre venosa anormalmente ROJA brillante (incapacidad celular de extraer O2 por bloqueo de la citocromo c oxidasa mitocondrial = Intoxicación por CIANURO), ¿cuál es el antídoto empírico más seguro y de primera elección?**

- ✅ **A)** HIDROXOCOBALAMINA IV (5 g IV en 15 min — se une directamente al cianuro formando cianocobalamina no tóxica eliminada por orina, SIN inducir metahemoglobinemia ni hipotensión; preferida especialmente cuando coexiste intoxicación por CO en incendios; alternativa/adyuvante: tiosulfato de sodio).
- **B)** Azul de metileno IV en bolo rápido.
- **C)** Bicarbonato de sodio solo sin antídoto.
- **D)** Nitrito de amilo a dosis masivas en paciente con COHb de 35 %.

**Explicación:** La intoxicación por cianuro (incendios con quema de plásticos/espuma, nitroprusiato prolongado) bloquea el complejo IV mitocondrial provocando acidosis láctica fulminante (>8-10 mmol/L) y venas arterializadas (SvO2 altísima). La hidroxocobalamina (Cyanokit) es primera línea por su eficacia y seguridad incluso con intoxicación concomitante por CO.

**Descarte de distractores:**
- **B):** El azul de metileno no neutraliza el cianuro.
- **C):** Sin quelar el cianuro el bloqueo mitocondrial es rápidamente mortal.
- **D):** Los nitritos (antídoto antiguo) inducen metahemoglobinemia para atrapar cianuro, lo cual resulta LETAL si la víctima de incendio además tiene carboxihemoglobina elevada.

## 74. enarm_voltres_c074 — Toxicología Cardiovascular · Intoxicación por Betabloqueadores, Calcioantagonistas y Digoxina

**Troncal:** mi · **Idioma:** es · **GPC:** Guías AHA-ACLS Toxicología Cardiovascular Crítica (BB, BCC y Digoxina) · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Se reciben dos pacientes en sala de choque con bradicardia severa (FC 36 lpm) e hipotensión refractaria (TA 68/42 mmHg) tras sobredosis voluntaria de medicamentos antihipertensivos. Paciente A (ingirió 30 tabletas de propranolol): presenta glucosa capilar de 52 mg/dL (hipoglucemia), broncoespasmo y confusión. Paciente B (ingirió 25 tabletas de verapamilo de liberación prolongada): presenta sensorio relativamente preservado inicialmente, bloqueo AV completo y glucosa capilar de 298 mg/dL (hiperglucemia marcada sin antecedente de diabetes).

### enarm_voltres_c074_r1 (diagnostico · media)

**¿Por qué la glucosa capilar ayuda a diferenciar rápidamente una sobredosis de Calcioantagonistas (Paciente B) frente a una de Betabloqueadores (Paciente A), y cuál es el antídoto inicial clásico de los Betabloqueadores vs el soporte metabólico más potente para ambos en choque refractario?**

- ✅ **A)** Los calcioantagonistas bloquean canales de calcio tipo L en las células beta pancreáticas impidiendo la liberación de insulina -> producen HIPERGLUCEMIA (marcador de gravedad en sobredosis por BCC), mientras los betabloqueadores inhiben glucogenólisis produciendo HIPOGLUCEMIA; tratamiento específico: en Betabloqueadores = GLUCAGÓN IV (bolo 3-5 mg + infusión; eleva AMPc independiente del receptor beta); en Calcioantagonistas = CLORURO/GLUCONATO DE CALCIO IV + en choque refractario de ambos (especialmente BCC): TERAPIA DE INSULINA-EUGLUCEMIA A DOSIS ALTAS (HIET: 1 UI/kg bolo + 0.5-1 UI/kg/h + dextrosa/K+) + vasopresores (noradrenalina/adrenalina).
- **B)** Los calcioantagonistas causan hipoglucemia severa y se tratan únicamente con atropina.
- **C)** En ambos casos el antídoto único es flumazenil IV.
- **D)** La insulina a dosis altas está contraindicada en intoxicación por verapamilo.

**Explicación:** Perla toxicológica de altísimo rendimiento: Bradicardia + hipotensión + HIPERGLUCEMIA en no diabético = Sobredosis por Bloqueador de Canales de Calcio (verapamilo/diltiazem/amlodipino -> Calcio IV + HIET [Insulina a dosis altas que mejora el metabolismo energético miocárdico e inotropismo] + noradrenalina + emulsión lipídica si refractario). En Betabloqueadores (hipoglucemia/broncoespasmo) -> Glucagón IV + HIET + vasopresores.

**Descarte de distractores:**
- **B):** Invierte el efecto glucémico: los BCC causan HIPERglucemia y la atropina rara vez revierte una sobredosis masiva.
- **C):** El flumazenil no actúa sobre receptores beta ni canales de calcio.
- **D):** La terapia con insulina a dosis altas (HIET) es actualmente uno de los pilares inotrópicos más efectivos en choque por BCC y BB.

### enarm_voltres_c074_r2 (diagnostico · media)

**En un tercer paciente (anciano de 78 años con ERC agudizada por deshidratación que toma DIGOXINA y furosemida), aparecen náusea, anorexia, visión amarillento-verdosa con halos (xantopsia), K+ sérico de 6.3 mEq/L y ECG mostrando taquicardia auricular con bloqueo AV 2:1 y extrasístoles ventriculares bigeminadas (más 'cubeta digitálica' en ST). ¿Qué electrolito es el mejor marcador pronóstico de gravedad en intoxicación aguda por digoxina y qué arritmia se considera casi patognomónica?**

- **A)** Hipokalemia — fibrilación auricular de respuesta normal.
- ✅ **B)** En intoxicación AGUDA por digoxina (inhibición masiva de la bomba Na+/K+ ATPasa), la HIPERKALEMIA (>5.0-5.5 mEq/L) es el mejor predictor de mortalidad (en intoxicación CRÓNICA, la hipokalemia e hipomagnesemia por diuréticos PRECIPITAN la toxicidad porque K+ compite con digoxina en la bomba); arritmia clásica muy específica: Taquicardia Ventricular BIDIRECCIONAL o Taquicardia Auricular con Bloqueo AV (combinación de aumento de automatismo + bloqueo de conducción).
- **C)** Hipernatremia — bloqueo incompleto de rama derecha.
- **D)** La presencia de 'cubeta digitálica' (infradesnivel cóncavo del ST) por sí sola siempre significa intoxicación letal.

**Explicación:** La digoxina inhibe la Na+/K+ ATPasa aumentando el calcio intracelular (aumento de automatismo) y eleva el tono vagal (bloqueo AV). La 'cubeta digitálica' solo indica EFECTO terapéutico del fármaco, NO necesariamente toxicidad. La toxicidad se manifiesta por clínica GI, xantopsia, hiperkalemia (en sobredosis aguda -> K+ >5.5 es indicación directa de antídoto) y arritmias mixtas (extrasístoles ventriculares #1, TV bidireccional, TA con bloqueo AV).

**Descarte de distractores:**
- **A):** La hipokalemia predispone a toxicidad crónica, pero la HIPERKALEMIA (>5.0-5.5) en intoxicación aguda es el principal marcador de gravedad mortal.
- **C):** El bloqueo incompleto de rama derecha no es la arritmia digitálica característica.
- **D):** La cubeta digitálica es un signo de impregnación terapéutica, no confirma intoxicación por sí sola.

### enarm_voltres_c074_r3 (tratamiento · media)

**¿Cuál es el antídoto ESPECÍFICO de elección para la intoxicación grave por Digoxina (arritmias ventriculares, bradicardia inestable, inestabilidad hemodinámica o K+ >5.0-5.5 mEq/L en sobredosis aguda) y por qué la cardioversión eléctrica suele reservarse como último recurso?**

- ✅ **A)** FRAGMENTOS ANTICUERPO Fab ANTI-DIGOXINA (Digibind / DigiFab IV) (se unen a la digoxina libre neutralizándola en 30-60 minutos); la hemodiálisis NO elimina la digoxina (gran volumen de distribución) y la cardioversión eléctrica conlleva alto riesgo de precipitar fibrilación ventricular refractaria (si es indispensable, usar baja energía tras administrar Fab).
- **B)** Hemodiálisis urgente de 4 horas como terapia de primera elección.
- **C)** Administrar calcio IV a dosis altas como primera medida obligatoria.
- **D)** Verapamilo IV en bolo.

**Explicación:** Los anticuerpos Fab específicos anti-digoxina son el único antídoto definitivo (indicaciones: arritmias amenazantes, choque, K+ >5.0-5.5 en aguda, ingesta >10 mg adulto / >4 mg niño o digoxinemia >10-15 ng/mL). Por su enorme volumen de distribución (~6-7 L/kg), la digoxina NO es dializable.

**Descarte de distractores:**
- **B):** La hemodiálisis es ineficaz para depurar digoxina debido a su enorme volumen de distribución tisular.
- **C):** Tradicionalmente se evita el calcio IV por el riesgo teórico de 'corazón de piedra' (tetania miocárdica por sobrecarga intracelular de Ca2+), priorizando los Fab anti-digoxina e insulina/glucosa.
- **D):** El verapamilo empeora el bloqueo AV e incrementa los niveles séricos de digoxina.

## 75. enarm_voltres_c075 — Toxicología MX · Mordedura de Serpiente Venenosa (Ofidismo: Vipéridos vs Coralillo / Christopher-Rodning)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC SS-298-10 Diagnóstico y Tratamiento de las Mordeduras por Serpientes Venenosas / Christopher-Rodning · **NOM:** NOM-017-SSA2-2012 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 33 años, agricultor en Veracruz, ingresa a urgencias 2 horas después de sufrir una mordedura en el tobillo derecho por una serpiente con cabeza triangular, fosetas loreales y cascabel/patrón de rombos (familia Viperidae: Bothrops asper ['nauyaca'] o Crotalus ['víbora de cascabel']). A la exploración presenta dos huellas de colmillos sangrantes, dolor local intenso, edema progresivo de 25 cm que asciende hasta la rodilla (2 segmentos afectados), equimosis, flictenas serohemáticas incipientes y gingivorragia leve. Laboratorios: plaquetas 86,000/mm3, TP y TTPa prolongados y fibrinógeno disminuido (coagulopatía de consumo). Signos vitales estables.

### enarm_voltres_c075_r1 (tratamiento · facil)

**Con el diagnóstico de envenenamiento por Vipérido (nauyaca/cascabel, veneno predominantemente hemotóxico/necrotizante/proteolítico — Clasificación de Christopher-Rodning Grado II moderado: edema >15 cm con equimosis/alteraciones de coagulación), ¿cuál es el tratamiento ESPECÍFICO de elección en México?**

- **A)** Colocar torniquete apretado en muslo, realizar incisión en cruz y succionar la herida.
- ✅ **B)** FABOTERÁPICO POLIVALENTE ANTIVIPERINO (Antivipmyn) por vía INTRAVENOSA diluido en solución salina (dosis inicial en Grado II adultos: 5 frascos IV [Grado I leve: 4 frascos; Grado III grave: 6-8 frascos; Grado IV muy grave: >=25 frascos; en niños la dosis es IGUAL O MAYOR porque reciben la misma carga de veneno en menor volumen corporal], repitiendo dosis de sostén cada 4-6 h si progresa el edema o la coagulopatía) + inmovilización neutra, profilaxis antitetánica y analgesia (paracetamol/opioide; evitar AINE).
- **C)** Administrar plasma fresco congelado y heparina IV sin faboterápico.
- **D)** Aplicar hielo directo sobre la extremidad y fasciotomía profiláctica inmediata en todos los grados.

**Explicación:** En México, los vipéridos (Bothrops/'nauyaca' #1 en gravedad y frecuencia en zonas tropicales y Crotalus/'cascabel') causan >95 % de los ofidismos. El único tratamiento específico neutralizante es el Faboterápico polivalente antiviperino IV ajustado según gravedad (Christopher-Rodning I-IV; recordar que los NIÑOS requieren dosis iguales o mayores que los adultos, nunca menos). Las alteraciones de coagulación corrigen al neutralizar el veneno con el faboterápico.

**Descarte de distractores:**
- **A):** El torniquete, las incisiones en cruz, la succión bucal y la cauterización están ESTRICTAMENTE PROHIBIDOS porque agravan la necrosis tisular, hemorragia e infección.
- **C):** La heparina está contraindicada y los factores de coagulación sin faboterápico son consumidos inmediatamente por el veneno circulante.
- **D):** El hielo aumenta la necrosis isquémica y la fasciotomía solo se indica excepcionalmente si persiste presión intracompartimental >30-40 mmHg comprobada PESE a dosis adecuadas de faboterápico.

### enarm_voltres_c075_r2 (diagnostico · media)

**En contraste, si un campesino es mordido por una serpiente CORALILLO VERDADERA (Micrurus spp., familia Elapidae) —anillos completos de colores rojo-amarillo-negro con el patrón mnemotécnico donde el ROJO toca al AMARILLO ('RANA': Rojo-Amarillo-Negro-Amarillo), cabeza pequeña sin cuello diferenciado y sin foseta loreal— ¿cuál es el cuadro clínico predominante y su tratamiento específico en México?**

- **A)** Necrosis muscular masiva y hemorragia profusa — Antivipmyn.
- ✅ **B)** Cuadro predominantemente NEUROTÓXICO (bloqueo neuromuscular postsináptico de receptores nicotínicos) con mínimos o nulos signos locales en la mordedura, seguido en horas por parestesias locales, PTOSIS PALPEBRAL (signo neurológico temprano #1), oftalmoplejía, diplopía, disartria, disfagia, sialorrea y PARÁLISIS RESPIRATORIA FLÁCIDA -> asegurar vía aérea + FABOTERÁPICO ANTICORALILLO (Coralmyn) vía IV (dosis inicial moderada: 5 frascos IV; leve: 2 frascos; grave: 8+ frascos).
- **C)** Choque anafiláctico puro sin compromiso respiratorio — adrenalina únicamente.
- **D)** Fiebre hemorrágica tardía a los 14 días — ceftriaxona.

**Explicación:** Contraste obligatorio de ofidismo mexicano ENARM: 1) Vipéridos (cascabel/nauyaca): veneno hemotóxico/miolítico/necrotizante -> gran edema, flictenas, necrosis, coagulopatía -> Antivipmyn IV; 2) Elápidos (Coralillo Micrurus): herida casi limpia SIN edema ni necrosis -> neurotoxicidad progresiva (ptosis -> disfagia -> paro respiratorio) -> Coralmyn IV + vigilancia respiratoria estrecha >=24 horas.

**Descarte de distractores:**
- **A):** El veneno de coralillo casi no tiene efecto proteolítico local y Antivipmyn NO neutraliza veneno de Micrurus.
- **C):** El peligro mortal del coralillo es la parálisis diafragmática neurotóxica, no anafilaxia pura.
- **D):** Los síntomas neurológicos aparecen dentro de las primeras 1 a 12-24 horas, no a los 14 días.

### enarm_voltres_c075_r3 (prevencion · facil)

**¿Cuál de las siguientes medidas de primeros auxilios prehospitalarios está ESTRICTAMENTE PROHIBIDA ante una mordedura de serpiente venenosa?**

- **A)** Mantener la calma, retirar anillos/pulseras/relojes de la extremidad afectada y trasladar de inmediato al hospital.
- **B)** Inmovilizar suavemente la extremidad afectada en posición neutra y marcar con pluma el borde proximal del edema con la hora exacta.
- ✅ **C)** Aplicar torniquete arterial, realizar cortes/incisiones en el sitio de la mordedura, succionar con la boca, aplicar hielo local o administrar alcohol/remedios herbales.
- **D)** Evaluar vía aérea, respiración y circulación (ABC) y obtener acceso venoso periférico en la extremidad contralateral.

**Explicación:** Torniquetes, incisiones, succión bucal y crioterapia/hielo están formalmente proscritos por todas las guías (GPC SS-298-10 / OMS) porque concentran el veneno localmente multiplicando la necrosis, causan isquemia, introducen bacterias y retrasan el único tratamiento salvavidas: el faboterápico IV.

**Descarte de distractores:**
- **A):** Retirar anillos y prendas constrictivas antes de que avance el edema es una medida correcta y esencial.
- **B):** Inmovilizar en posición neutra y marcar el avance del edema cada 15-30 min con hora es estándar de buena práctica clínica.
- **D):** Estabilizar el ABC y canalizar en el miembro sano contralateral es obligatorio.

## 76. enarm_voltres_c076 — UCI · Síndrome de Dificultad Respiratoria Aguda (SDRA — Berlín) y Ventilación Mecánica Protectora

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS / Guías ESICM-ATS-ARDSNet Manejo del SDRA en el Adulto · **NOM:** NOM-025-SSA3-2013 · **Enlace Assist:** /apps/uci/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 51 años (talla 1.75 m, peso real 98 kg, peso predicho ideal 70.5 kg) hospitalizado por pancreatitis aguda grave desarrolla al 3er día disnea intensa, taquipnea e hipoxemia refractaria. La radiografía y TC de tórax muestran opacidades alveolares bilaterales difusas con ecocardiograma normal (FEVI 62 %, sin sobrecarga cardíaca ni falla izquierda). Es intubado y conectado a ventilación mecánica con PEEP de 10 cmH2O y FiO2 de 0.80; la gasometría reporta PaO2 de 72 mmHg (índice PaO2/FiO2 = 90 mmHg).

### enarm_voltres_c076_r1 (diagnostico · facil)

**De acuerdo con la Definición de Berlín para SDRA (inicio <=7 días del insulto, opacidades bilaterales no explicadas por falla cardíaca/sobrecarga y PEEP >=5 cmH2O), ¿cómo se clasifica la gravedad de este paciente con PaO2/FiO2 de 90 mmHg?**

- **A)** SDRA leve (PaO2/FiO2 entre 200 y 300 mmHg).
- **B)** SDRA moderado (PaO2/FiO2 entre 100 y 200 mmHg).
- **C)** Edema agudo pulmonar cardiogénico puro.
- ✅ **D)** SDRA GRAVE (definido por índice PaO2/FiO2 <=100 mmHg con PEEP o CPAP >=5 cmH2O; moderado: >100 a <=200; leve: >200 a <=300).

**Explicación:** La definición de Berlín clasifica la severidad del SDRA según PaO2/FiO2 con PEEP >=5 cmH2O: Leve (201-300), Moderado (101-200) y Grave (<=100 mmHg). La causa extrapulmonar #1 de SDRA es la sepsis (y pulmonar #1: neumonía).

**Descarte de distractores:**
- **A):** PaO2/FiO2 de 90 mmHg está muy por debajo del rango leve (201-300).
- **B):** El rango moderado es 101 a 200 mmHg; <=100 mmHg es grave.
- **C):** El ecocardiograma normal con FEVI 62 % descarta edema pulmonar cardiogénico primario.

### enarm_voltres_c076_r2 (tratamiento · dificil)

**De acuerdo con la estrategia de Ventilación Mecánica Protectora (protocolo ARDSNet) demostrada para reducir mortalidad en SDRA, ¿qué volumen corriente (Vt), sobre qué peso y qué presión meseta (plateau) límite deben programarse en este paciente de 98 kg reales y 70.5 kg de peso predicho?**

- **A)** Volumen corriente de 10 a 12 mL/kg de peso REAL (1,000 mL) para evitar hipercapnia.
- **B)** PEEP de 0 cmH2O y FiO2 al 100 % continua.
- **C)** Volumen corriente de 8 mL/kg de peso real sin medir presión meseta.
- ✅ **D)** Volumen corriente bajo de 4 a 6 mL/kg de PESO CORPORAL PREDICHO (ideal por talla/sexo: ~420 mL, NO por peso real obeso) + mantener Presión Meseta (Plateau) <=30 cmH2O (y presión de conducción / driving pressure <=15 cmH2O) + titulación adecuada de PEEP (tolerando hipercapnia permisiva con pH >=7.20-7.25).

**Explicación:** Los pulmones crecen según la TALLA y el sexo (peso predicho), NO según la grasa corporal del paciente obeso. El ensayo ARDSNet demostró una reducción absoluta de mortalidad ~9 % al ventilar con 6 mL/kg de peso predicho y Pplat <=30 cmH2O (evitando volutrauma y barotrauma).

**Descarte de distractores:**
- **A):** Usar 10-12 mL/kg o calcular sobre el peso real de 98 kg provoca lesión pulmonar inducida por ventilador (VILI) y aumenta la mortalidad.
- **B):** PEEP de 0 provoca atelectrauma (colapso/reapertura cíclica) y FiO2 100 % prolongada genera toxicidad por oxígeno.
- **C):** Medir la presión meseta (<=30 cmH2O) y calcular el Vt por peso predicho son obligatorios en SDRA.

### enarm_voltres_c076_r3 (tratamiento · media)

**Por presentar SDRA moderado-grave persistente con PaO2/FiO2 <150 mmHg pese a ventilación protectora y PEEP óptimo, ¿qué intervención postural ha demostrado una marcada REDUCCIÓN DE LA MORTALIDAD (ensayo PROSEVA)?**

- **A)** Mantener al paciente en decúbito supino plano absoluto por 14 días.
- **B)** Administrar surfactante exógeno intratraqueal de rutina en adultos.
- **C)** Infusión continua de óxido nítrico inhalado (demostrado que reduce mortalidad en adultos).
- ✅ **D)** VENTILACIÓN EN DECÚBITO PRONO temprana durante sesiones prolongadas de 12 a 16 horas al día (recluta alvéolos dorsales colapsados, homogeneiza la distribución de presiones transpulmonares y mejora la relación V/Q; el ensayo PROSEVA redujo la mortalidad a 28 días casi a la mitad).

**Explicación:** Las únicas dos estrategias con evidencia robusta de reducción de mortalidad en SDRA grave son la ventilación protectora con Vt bajo (ARDSNet) y el DECÚBITO PRONO temprano por 12-16 h/día cuando PaO2/FiO2 <150 mmHg (PROSEVA), junto con manejo conservador de líquidos (FACTT) y ECMO venovenoso de rescate en hipoxemia refractaria.

**Descarte de distractores:**
- **A):** El decúbito supino empeora el colapso gravitacional de las zonas pulmonares dorsales.
- **B):** El surfactante exógeno es eficaz en prematuros con EMH, pero NO redujo mortalidad en SDRA de adultos.
- **C):** El óxido nítrico inhalado mejora transitoriamente la oxigenación pero NO ha demostrado reducir mortalidad en SDRA de adultos y aumenta riesgo de LRA.

### enarm_voltres_c076_r4 (tratamiento · media)

**En relación con el manejo de líquidos intravenosos una vez resuelto el estado de choque en un paciente con SDRA establecido (estudio FACTT), ¿qué estrategia hídrica reduce los días de ventilación mecánica y estancia en UCI?**

- **A)** Balance hídrico fuertemente positivo (+3 litros diarios) para mantener PVC >18 mmHg.
- **B)** Albúmina al 25 % en bolos horarios de rutina en todos los pacientes.
- **C)** Restricción absoluta de líquidos incluso en choque séptico hipotenso activo.
- ✅ **D)** Estrategia CONSERVADORA de líquidos (balance neutro o discretamente negativo usando furosemida si hemodinámicamente estable sin vasopresores, evitando sobrecarga extravascular pulmonar — reduce significativamente los días en ventilador mecánico).

**Explicación:** El ensayo FACTT demostró que una estrategia hídrica conservadora en SDRA (una vez superada la fase de choque) disminuye el agua extravascular pulmonar, mejora la oxigenación y acorta los días de ventilación mecánica y UCI sin aumentar falla renal.

**Descarte de distractores:**
- **A):** Un balance hídrico muy positivo empeora el edema alveolar no cardiogénico y prolonga la ventilación mecánica.
- **B):** La albúmina rutinaria no demostró reducir mortalidad frente a cristaloides balanceados.
- **C):** Durante la fase de choque activo la prioridad es restaurar la perfusión; la estrategia conservadora aplica tras estabilizar la hemodinamia.

## 77. enarm_voltres_c077 — Medicina Transfusional · Reacciones Transfusionales Agudas (Hemolítica ABO, TRALI vs TACO y Anafiláctica)

**Troncal:** mi · **Idioma:** es · **GPC:** NOM-253-SSA1-2012 Disposición de Sangre Humana / Guías AABB Hemovigilancia · **NOM:** NOM-253-SSA1-2012 · **Enlace Assist:** /apps/uci/ · **Etiquetas:** urgencias, gpc_nom

> Se presentan tres pacientes hospitalizados que desarrollan deterioro agudo durante o poco después de una transfusión de hemoderivados. Paciente 1 (15 min tras iniciar concentrado eritrocitario): fiebre súbita, escalofríos intensos, dolor lumbar urente, hipotensión (TA 78/46), sangrado por sitios de punción (CID) y orina rojiza oscura (hemoglobinuria) por error de identificación de muestra. Paciente 2 (2 horas tras recibir plasma fresco congelado): disnea aguda severa, hipoxemia (SpO2 82 %), infiltrados pulmonares bilaterales nuevos, fiebre, hipotensión, BNP normal/bajo y sin ingurgitación yugular. Paciente 3 (anciana con ICFEr tras 3 concentrados eritrocitarios rápidos): disnea, ortopnea, estertores bilaterales, hipertensión (176/98), ingurgitación yugular intensa y BNP de 2,400 pg/mL.

### enarm_voltres_c077_r1 (tratamiento · facil)

**En el Paciente 1 (Reacción Hemolítica Transfusional Aguda por incompatibilidad ABO — hipersensibilidad tipo II mediada por IgM y complemento -> hemólisis intravascular masiva), ¿cuál es el PRIMER PASO INMEDIATO y las acciones obligatorias subsecuentes?**

- **A)** Disminuir el goteo a la mitad y administrar paracetamol oral para terminar la unidad.
- **B)** Administrar furosemida IV sola sin detener la transfusión.
- **C)** Esperar a que termine la bolsa y solicitar Coombs directo mañana.
- ✅ **D)** DETENER INMEDIATAMENTE LA TRANSFUSIÓN (desconectar el equipo manteniendo acceso venoso permeable con solución salina 0.9 % nueva), verificar etiquetas/identidad del paciente, notificar al banco de sangre enviando la bolsa y muestra nueva (Coombs directo positivo + hemoglobina libre/haptoglobina baja) e iniciar reanimación vigorosa con NaCl 0.9 % IV (mantener diuresis >100 mL/h para prevenir necrosis tubular aguda por hemoglobinuria) y soporte hemodinámico/CID.

**Explicación:** Ante CUALQUIER sospecha de reacción transfusional aguda grave, el paso #1 absoluto es DETENER DE INMEDIATO LA TRANSFUSIÓN manteniendo la vena con solución salina nueva. La reacción hemolítica aguda ABO (error clerical humano #1) causa choque, CID y LRA por hemólisis intravascular masiva.

**Descarte de distractores:**
- **A):** Continuar la transfusión incompatible incluso a goteo lento es mortal.
- **B):** Nunca se administra diurético sin suspender antes el hemoderivado incompatible y reponer volumen.
- **C):** El retraso garantiza coagulación intravascular diseminada fulminante y paro cardíaco.

### enarm_voltres_c077_r2 (diagnostico · media)

**¿Qué diagnósticos diferenciales pulmonares corresponden respectivamente al Paciente 2 y al Paciente 3 (y cómo difiere su manejo respecto al uso de DIURÉTICOS)?**

- **A)** Paciente 2: TACO (tratar con albúmina); Paciente 3: TRALI (tratar con transfusión extra).
- **B)** Ambos tienen reacción alérgica urticarial leve que se trata con difenhidramina y reanudando la transfusión.
- ✅ **C)** Paciente 2: TRALI (Lesión Pulmonar Aguda Relacionada con la Transfusión — edema pulmonar NO cardiogénico en <6 h por anticuerpos anti-HLA/anti-neutrófilos del donante [especialmente plasma de mujeres multíparas] -> hipoxemia + infiltrados bilaterales SIN sobrecarga hídrica / BNP normal / hipotensión -> manejo de SOPORTE RESPIRATORIO/O2, EVITAR DIURÉTICOS); Paciente 3: TACO (Sobrecarga Circulatoria Asociada a Transfusión — edema pulmonar CARDIOGÉNICO con HTA, IY y BNP muy elevado -> manejo con DIURÉTICOS DE ASA [furosemida IV], O2 y transfusiones futuras lentas).
- **D)** Paciente 2: contaminación bacteriana de plaquetas exclusivamente; Paciente 3: reacción hemolítica tardía.

**Explicación:** Contraste dorado de hemovigilancia ENARM: TRALI (edema NO cardiogénico/permeabilidad en <6 h, hipotensión, fiebre, BNP normal, PVC baja -> soporte ventilatorio, NO diuréticos) vs TACO (edema CARDIOGÉNICO por volumen en ancianos/IC/ERC en <6-12 h, hipertensión, ingurgitación yugular, BNP altísimo -> FUROSEMIDA IV + O2).

**Descarte de distractores:**
- **A):** Invierte exactamente TRALI y TACO.
- **B):** La única reacción leve donde podría pausarse, dar antihistamínico y valorar reanudar es la urticaria aislada sin fiebre ni compromiso respiratorio/hemodinámico.
- **D):** La contaminación bacteriana (más frecuente en concentrados PLAQUETARIOS porque se almacenan a 20-24 °C) causa fiebre muy alta y choque séptico con hemocultivo positivo.

### enarm_voltres_c077_r3 (diagnostico · media)

**¿Cuál es la reacción transfusional aguda MÁS FRECUENTE global (benigna, mediada por citocinas leucocitarias o anticuerpos anti-HLA; se previene con hemoderivados LEUCORREDUCIDOS) y qué hemoderivado conlleva el MAYOR riesgo de contaminación bacteriana?**

- **A)** Más frecuente: reacción hemolítica aguda ABO; Mayor contaminación bacteriana: plasma congelado a -30 °C.
- ✅ **B)** Más frecuente: REACCIÓN FEBRIL NO HEMOLÍTICA (aumento de temperatura >=1 °C con escalofríos, sin hemólisis ni hipotensión -> detener para descartar hemólisis/sepsis y dar antipirético; se previene con leucorreducción); Mayor riesgo de contaminación bacteriana: CONCENTRADOS PLAQUETARIOS (porque se almacenan a temperatura ambiente de 20 a 24 °C en agitación constante).
- **C)** Más frecuente: enfermedad injerto contra huésped; Mayor contaminación: crioprecipitado.
- **D)** Más frecuente: choque anafiláctico por déficit de IgA; Mayor contaminación: albúmina al 25 %.

**Explicación:** La reacción febril no hemolítica es la más común y ha disminuido drásticamente con la leucorreducción universal. Las plaquetas almacenadas a 20-24 °C representan el componente sanguíneo con mayor riesgo de proliferación bacteriana y sepsis transfusional (S. epidermidis, S. aureus, Gram negativos).

**Descarte de distractores:**
- **A):** El plasma congelado a -30 °C rara vez sufre proliferación bacteriana y la hemólisis ABO es infrecuente pero mortal.
- **C):** La EICH transfusional es rarísima pero casi 100 % mortal (se previene con sangre IRRADIADA en inmunocomprometidos severos/SCID/trasplantados).
- **D):** La anafilaxia por déficit de IgA es rara y la albúmina comercial es pasteurizada.

### enarm_voltres_c077_r4 (tratamiento · media)

**De acuerdo con las guías actuales de transfusión restrictiva (AABB / ensayo TRICC), ¿cuál es el umbral estándar de hemoglobina para indicar transfusión de concentrado eritrocitario en un paciente adulto hospitalizado HEMODINÁMICAMENTE ESTABLE sin sangrado activo masivo ni síndrome coronario agudo?**

- **A)** Hemoglobina <10.0 g/dL en todos los pacientes hospitalizados.
- **B)** Hemoglobina <11.5 g/dL en adultos mayores asintomáticos.
- **C)** Hemoglobina <9.0 g/dL en pacientes con anemia ferropénica crónica.
- ✅ **D)** Hemoglobina <7.0 g/dL (estrategia restrictiva estándar — igual o menor mortalidad y menos complicaciones/TACO/TRALI que la estrategia liberal de 9-10 g/dL; en cardiopatía isquémica aguda/cirugía cardíaca u ortopédica mayor suele considerarse un umbral de <7.5 a 8.0 g/dL).

**Explicación:** La estrategia transfusional restrictiva (umbral <7 g/dL en pacientes estables, incluyendo UCI y sangrado digestivo controlado) es el estándar internacional actual, elevándose a ~8 g/dL en enfermedad coronaria aguda o cirugía cardiovascular/ortopédica mayor.

**Descarte de distractores:**
- **A):** El umbral histórico de 10 g/dL ('regla 10/30') está obsoleto y aumenta morbimortalidad por sobrecarga e inmunomodulación.
- **B):** 11.5 g/dL es prácticamente normal y no justifica riesgos transfusionales.
- **C):** La anemia ferropénica crónica estable se corrige con hierro (oral o IV), no con transfusiones salvo inestabilidad o Hb crítica sintomática.

## 78. enarm_voltres_c078 — Oncología Urgencias · Neutropenia Febril de Alto Riesgo y Compresión Medular Maligna

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-598-13 Diagnóstico y Tratamiento de la Neutropenia Febril / Guías IDSA-ASCO · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 58 años en día 10 post-quimioterapia citotóxica por linfoma no Hodgkin ingresa a urgencias por una toma única de fiebre de 38.6 °C y escalofríos sin foco infeccioso claro en la exploración física (piel, pulmones y catéter venoso central sin eritema). Signos vitales: TA 108/68 mmHg, FC 112 lpm. Biometría hemática urgente: leucocitos 600/mm3 con cuenta absoluta de neutrófilos (CAN) de 180 células/mm3.

### enarm_voltres_c078_r1 (tratamiento · facil)

**Con los criterios exactos de Neutropenia Febril (temperatura oral única >=38.3 °C o >=38.0 °C sostenida por >=1 hora MÁS CAN <500/mm3 o <1,000 con caída esperada <500), ¿cuál es la acción OBLIGATORIA dentro de la PRIMERA HORA del ingreso y el antibiótico empírico IV de primera línea (cobertura obligada contra Pseudomonas aeruginosa)?**

- **A)** Esperar 24-48 horas el resultado de los hemocultivos antes de administrar cualquier antibiótico.
- **B)** Iniciar amoxicilina/clavulanato oral y egresar sin calcular índice MASCC.
- **C)** Realizar tacto rectal de rutina para descartar absceso y dar ceftriaxona IV en monoterapia.
- ✅ **D)** Tomar 2 juegos de hemocultivos (periférico y de catéter si tiene) + estudios básicos e iniciar EN <60 MINUTOS monoterapia IV empírica con betalactámico ANTIPSEUDOMÓNICO: CEFEPIME, PIPERACILINA-TAZOBACTAM o MEROPENEM (NO añadir vancomicina de rutina salvo sospecha de infección de catéter, SARM conocido, neumonía, celulitis/mucositis severa o choque; EVITAR tacto rectal en neutropenia profunda por riesgo de translocación bacteriana).

**Explicación:** La neutropenia febril es una emergencia oncológica con mortalidad rápidamente creciente por cada hora de retraso antibiótico. Regla IDSA: tomar hemocultivos y pasar betalactámico antipseudomónico IV (Cefepime, Pip-Tazo o Meropenem/Imipenem) dentro de la PRIMERA HORA. La ceftriaxona NO cubre Pseudomonas aeruginosa y jamás es monoterapia válida aquí.

**Descarte de distractores:**
- **A):** Esperar cultivos sin antibióticos en un paciente con 180 neutrófilos lleva rápidamente a choque séptico mortal.
- **B):** Solo pacientes de bajo riesgo estrictamente seleccionados (MASCC >=21, neutropenia breve <7 d, estables) pueden manejarse VO (ciprofloxacino + amoxi/clav), nunca sin estratificar ni con amoxi/clav sola (no cubre Pseudomonas).
- **C):** El tacto rectal está contraindicado en neutropenia severa y la ceftriaxona NO tiene actividad antipseudomónica.

### enarm_voltres_c078_r2 (tratamiento · media)

**Si tras 4 a 7 días de antibióticos antibacterianos de amplio espectro el paciente persiste con fiebre continua y neutropenia profunda (<100/mm3) sin foco bacteriano identificado, ¿qué terapia empírica debe agregarse?**

- **A)** Suspender todos los antibióticos y administrar antipiréticos solos.
- ✅ **B)** TERAPIA ANTIFÚNGICA EMPÍRICA IV (equinocandina como caspofungina, anfotericina B liposomal o voriconazol si se detectan nódulos pulmonares con signo del halo / galactomanano positivo sugestivos de Aspergillus invasor) junto con TC de tórax de alta resolución.
- **C)** Añadir metronidazol oral exclusivamente.
- **D)** Administrar vacuna antineumocócica de emergencia.

**Explicación:** Fiebre persistente >4-7 días en neutropenia prolongada/profunda obliga a descartar infección fúngica invasiva (Candida o Aspergillus — buscar signo del halo en TC tórax y antígeno galactomanano) e iniciar antifúngico empírico (caspofungina, voriconazol o anfotericina B liposomal).

**Descarte de distractores:**
- **A):** Suspender antibióticos en un neutropénico febril conlleva choque séptico fulminante.
- **C):** El metronidazol no tiene actividad antifúngica.
- **D):** La vacunación no trata infecciones agudas invasivas.

### enarm_voltres_c078_r3 (tratamiento · media)

**En otra emergencia oncológica clásica: un paciente con cáncer de próstata metastásico acude por dolor dorsal progresivo de 2 semanas que empeora al acostarse (decúbito), seguido hoy de debilidad bilateral en piernas, nivel sensitivo en T8, hiperreflexia y retención urinaria (Compresión Medular Epidural Maligna). ¿Cuál es el fármaco INMEDIATO antes incluso de completar la Resonancia Magnética urgente de columna completa?**

- **A)** Morfina oral y cita programada a radioterapia en 3 semanas.
- **B)** Heparina terapéutica IV.
- **C)** Esperar el resultado de la RM antes de administrar cualquier medicamento.
- ✅ **D)** DEXAMETASONA INTRAVENOSA INMEDIATA (bolo de 10 mg IV seguido de 4 mg IV cada 6 horas — reduce el edema vasogénico medular y preserva la función motora) + RESONANCIA MAGNÉTICA URGENTE DE TODA LA COLUMNA VERTEBRAL (porque hasta 30 % tienen compresión en múltiples niveles) + valoración urgente por neurocirugía/ortopedia (descompresión quirúrgica + radioterapia).

**Explicación:** En sospecha clínica de compresión medular maligna (cáncer de mama, próstata, pulmón, mieloma, riñón; columna torácica sitio #1 ~60-70 %), el pronóstico neurológico depende críticamente del estado ambulatorio al iniciar tratamiento -> dar DEXAMETASONA IV DE INMEDIATO sin esperar la RM, seguida de RM urgente de columna completa y descompresión quirúrgica + radioterapia.

**Descarte de distractores:**
- **A):** Diferir 3 semanas provoca paraplejía e incontinencia permanentes irreversibles.
- **B):** La anticoagulación conlleva riesgo de hematoma epidural espinal empeorando la compresión.
- **C):** Nunca se retrasa la dexametasona IV esperando disponibilidad de resonador ante déficit neurológico agudo.

### enarm_voltres_c078_r4 (prevencion · media)

**¿Cuál es la indicación principal del factor estimulante de colonias de granulocitos (Filgrastim / G-CSF) en oncología respecto a la neutropenia febril?**

- ✅ **A)** Profilaxis PRIMARIA en esquemas de quimioterapia con riesgo esperado de neutropenia febril >=20 % (o profilaxis secundaria tras un episodio previo de neutropenia febril, reduciendo hospitalizaciones e infecciones graves; NO se recomienda de rutina una vez ya instalada la neutropenia febril no complicada salvo alto riesgo de complicaciones).
- **B)** Sustituir por completo a los antibióticos IV antipseudomónicos en urgencias.
- **C)** Administrar de rutina en todos los pacientes con leucemia mieloide crónica en crisis blástica.
- **D)** Tratar la trombocitopenia severa aislada.

**Explicación:** El G-CSF (filgrastim/pegfilgrastim) se indica como profilaxis primaria cuando el régimen de quimioterapia conlleva un riesgo >=20 % de neutropenia febril (o 10-20 % con factores de riesgo como >65 años), acortando la duración de la neutropenia severa.

**Descarte de distractores:**
- **B):** Nunca sustituye el inicio inmediato de antibióticos antipseudomónicos IV en <60 minutos.
- **C):** No se administra en crisis blástica mieloide porque estimula la proliferación de blastos mieloides.
- **D):** El G-CSF estimula la serie granulocítica (neutrófilos), no la producción de plaquetas.

## 79. enarm_voltres_c079 — Urgencias Ambientales · Golpe de Calor vs Agotamiento por Calor e Hipotermia Severa (Onda J de Osborn)

**Troncal:** mi · **Idioma:** es · **GPC:** GPC SS / Guías Wilderness Medical Society Golpe de Calor e Hipotermia Accidental · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Se reciben dos urgencias por extremos térmicos. Paciente 1 (jornalero agrícola de 34 años en Mexicali a 46 °C): ingresa inconsciente con delirio/convulsiones, temperatura rectal central de 41.6 °C, TA 86/52 mmHg, FC 142 lpm, piel caliente, CPK 14,000 U/L y elevación de transaminasas. Paciente 2 (excursionista de 40 años rescatado de montaña nevada): ingresa obnubilado con temperatura central esofágica de 29.2 °C, bradicardia de 42 lpm, bradipnea y un ECG que muestra temblor basal, QT prolongado y una deflexión positiva convexa prominente exactamente en el punto J al final del QRS (onda J de Osborn).

### enarm_voltres_c079_r1 (tratamiento · facil)

**En el Paciente 1 (Golpe de Calor — diferenciado del agotamiento por calor por la tríada de temperatura central >=40 °C + DISFUNCIÓN DEL SISTEMA NERVIOSO CENTRAL [delirio/coma/convulsiones] + daño multiorgánico), ¿cuál es el tratamiento INMEDIATO salvavidas y qué fármacos son COMPLETAMENTE INÚTILES?**

- **A)** Administrar paracetamol IV + ketorolaco IV + dantroleno como tratamiento principal.
- **B)** Esperar resultados de hemocultivos antes de bajar la temperatura.
- **C)** Bajar la temperatura lentamente en 12 horas solo con líquidos tibios.
- ✅ **D)** ENFRIAMIENTO RÁPIDO ACTIVO INMEDIATO (inmersión en agua fría/con hielo —estándar más rápido en golpe de calor por esfuerzo— o enfriamiento evaporativo con rocío de agua tibia + ventiladores potentes y bolsas de hielo en ingles/axilas/cuello, meta bajar temperatura <38.5-39 °C en <30-60 min) + reanimación con cristaloides IV; los ANTIPIRÉTICOS (paracetamol, AINE) y el DANTROLENO NO SIRVEN porque el punto de ajuste hipotalámico NO está elevado por pirógenos (y los AINE/paracetamol agravan la LRA y falla hepática).

**Explicación:** La diferencia definitiva entre agotamiento por calor (SNC intacto, temp <40 °C) y GOLPE DE CALOR (temp >=40 °C + alteración del SNC) dicta la urgencia: 'enfriar primero, transportar/estudiar después'. Los antipiréticos (paracetamol/ibuprofeno) carecen de eficacia en hipertermia ambiental y son hepatotóxicos/nefrotóxicos en este contexto.

**Descarte de distractores:**
- **A):** Paracetamol, AINE y dantroleno son ineficaces en golpe de calor (dantroleno es para hipertermia maligna anestésica).
- **B):** Cada minuto por encima de 40.5 °C multiplica la necrosis celular, CID y mortalidad.
- **C):** El enfriamiento debe ser agresivo y rápido en los primeros 30-60 minutos, nunca en 12 horas.

### enarm_voltres_c079_r2 (tratamiento · media)

**En el Paciente 2 (Hipotermia Moderada-Severa con temperatura de 29.2 °C y Onda J de Osborn — aparece clásicamente <32 °C), ¿qué precaución crítica de manipulación y reanimación aplica (principio de 'ningún paciente hipotérmico está muerto hasta que esté TIBIO y muerto')?**

- **A)** Frotar vigorosamente las extremidades heladas y administrar 5 descargas seguidas de desfibrilación a 29 °C.
- **B)** Declarar defunción tras 10 minutos de RCP si sigue a 28 °C.
- **C)** Administrar atropina a dosis máximas para acelerar la bradicardia fisiológica hipotérmica.
- ✅ **D)** MANIPULACIÓN SUAVE DEL PACIENTE (los movimientos bruscos o catéteres intracardíacos desencadenan fibrilación ventricular refractaria en un miocardio irritable <30-32 °C) + RECALENTAMIENTO ACTIVO EXTERNO E INTERNO (mantas de aire caliente, cristaloides IV tibios a 40-42 °C, O2 humidificado tibio; en paro cardíaco hipotérmico <30 °C: continuar RCP hasta recalentar >32-35 °C [ECMO/bypass cardiopulmonar ideal], limitando desfibrilación y fármacos vasoactivos hasta superar 30 °C porque el corazón helado no responde).

**Explicación:** Claves de hipotermia (Leve 32-35 °C, Moderada 28-32 °C, Severa <28 °C): la onda J de Osborn aparece <32 °C; por debajo de 30 °C el miocardio es extremadamente irritable (riesgo de FV por manipulación ruda) y refractario a desfibrilación/fármacos ACLS. Se han documentado recuperaciones neurológicas completas tras horas de RCP una vez recalentados ('not dead until warm and dead').

**Descarte de distractores:**
- **A):** Frotar extremidades moviliza sangre fría acidótica al núcleo ('afterdrop') precipitando FV, y el corazón <30 °C no suele responder a descargas repetidas.
- **B):** Nunca se suspende la reanimación antes de recalentar al paciente >32-35 °C (salvo signos claros de lesión letal o K+ >12 mEq/L).
- **C):** La bradicardia en hipotermia es fisiológica por metabolismo bajo y es resistente a atropina.

### enarm_voltres_c079_r3 (diagnostico · facil)

**¿Qué alteración clínica clásica diferencia a la hipotermia LEVE (32-35 °C) frente a la hipotermia MODERADA-SEVERA (<32 °C) en la exploración física a pie de cama?**

- ✅ **A)** En hipotermia leve (<35 °C) el paciente presenta ESCALOFRÍOS (tiritona) intensos y taquicardia compensatoria; por debajo de 30 a 32 °C (moderada-severa) los escalofríos DESAPARECEN progresivamente, predominando bradicardia, estupor/coma, dilatación pupilar y aparición de ondas J de Osborn.
- **B)** Los escalofríos aumentan al máximo cuando el paciente llega a 26 °C.
- **C)** La hipotermia leve siempre cursa con asistolia inmediata.
- **D)** La onda J de Osborn aparece únicamente en hipertermia >41 °C.

**Explicación:** La pérdida del reflejo termogénico de tiritona/escalofríos ocurre alrededor de los 30-32 °C y marca la transición crítica hacia hipotermia moderada-severa donde el cuerpo ya no puede generar calor por sí mismo y exige recalentamiento activo.

**Descarte de distractores:**
- **B):** A 26 °C los escalofríos están completamente abolidos y existe coma/riesgo extremo de FV/asistolia.
- **C):** La hipotermia leve cursa inicialmente con taquicardia e hiperventilación compensatorias.
- **D):** La onda J de Osborn es característica de hipotermia (<32 °C), no de hipertermia.

## 80. enarm_voltres_c080 — Urgencias Trauma · Quemadura Eléctrica de Alto Voltaje y Lesión por Inhalación de Humo

**Troncal:** cx · **Idioma:** es · **GPC:** Manual ATLS 10a ed. Lesiones Térmicas y Eléctricas / GPC Gran Quemado · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Se reciben dos pacientes quemados en urgencias. Paciente A (electricista de 31 años): sufrió contacto con cable de alto voltaje (>1,000 voltios) presentando una pequeña herida de entrada carbonizada de 2 cm en mano derecha y una herida de salida en pie izquierdo (superficie corporal quemada cutánea visible <3 %), pero refiere dolor tenso intenso en antebrazo derecho y emite orina color café oscuro (mioglobinuria). Paciente B (víctima de incendio en habitación cerrada): presenta quemaduras faciales, vibrisas nasales chamuscadas, esputo carbonáceo, disfonía (voz ronca) y estridor inspiratorio incipiente.

### enarm_voltres_c080_r1 (tratamiento · media)

**En el Paciente A (Quemadura Eléctrica de Alto Voltaje >1,000 V — fenómeno 'punta del iceberg' donde la lesión cutánea es mínima pero existe destrucción muscular/ósea profunda masiva), ¿qué fórmula de líquidos ATLS, meta de gasto urinario y complicaciones agudas mandan el manejo?**

- **A)** Calcular líquidos según la pequeña herida cutánea (<3 % SCTQ) y dar de alta con analgésico oral.
- **B)** Usar fórmula de Parkland estándar con meta de diuresis de 0.3 mL/kg/h sin monitoreo ECG.
- **C)** Administrar manitol solo sin cristaloides IV.
- ✅ **D)** ATLS 10a ed.: iniciar reanimación vigorosa con Ringer Lactato (4 mL/kg/% SCTQ — superior a los 2 mL/kg de quemadura térmica adulta) ajustada para lograr un gasto urinario objetivo de 100 mL/hora en adultos (1-1.5 mL/kg/h) hasta que la orina aclare completamente la mioglobinuria + MONITOREO ECG CONTINUO (riesgo de arritmias/FV) + vigilancia estricta de SÍNDROME COMPARTIMENTAL en el antebrazo (fasciotomía urgente si se desarrolla) y descartar fracturas por contracción tetánica (luxación posterior de hombro/vértebras).

**Explicación:** La quemadura eléctrica de alto voltaje (>1,000 V) oculta necrosis muscular masiva bajo piel intacta: 1) Exige reanimación a 4 mL/kg/% con meta urinaria alta (100 mL/h o 1-1.5 mL/kg/h) por rabdomiólisis/mioglobinuria; 2) Monitoreo cardíaco continuo (24 h si alto voltaje, síncope o ECG anormal); 3) Alto índice de sospecha de síndrome compartimental -> fasciotomía temprana.

**Descarte de distractores:**
- **A):** Confiar en la escasa extensión cutánea (<3 %) en una quemadura eléctrica de alto voltaje provoca falla renal por mioglobinuria, síndrome compartimental y pérdida de la extremidad.
- **B):** Una diuresis de 0.3 mL/kg/h es insuficiente (incluso para quemados térmicos es 0.5 mL/kg/h; en eléctricos con pigmenturia se exige 1-1.5 mL/kg/h / 100 mL/h).
- **C):** Nunca se administra manitol sin reanimación intensiva previa con cristaloides.

### enarm_voltres_c080_r2 (tratamiento · facil)

**En el Paciente B (incendio en espacio cerrado + quemaduras faciales/vibrisas chamuscadas + esputo carbonáceo + disfonía y estridor inspiratorio), ¿cuál es la conducta PRIORITARIA INMEDIATA?**

- **A)** Esperar a que la SpO2 caiga debajo de 85 % para evitar intubar innecesariamente.
- **B)** Administrar nebulización con salbutamol y observar 6 horas en sala de espera.
- **C)** Realizar traqueostomía electiva en 24 horas.
- ✅ **D)** INTUBACIÓN OROTRAQUEAL TEMPRANA INMEDIATA (antes de que el edema supraglótico masivo por lesión térmica e hidratación cierre completamente la vía aérea haciéndola imposible de intubar) + oxígeno al 100 % (descartando intoxicación por CO y cianuro).

**Explicación:** La disfonía, el estridor, las quemaduras orofaríngeas y el compromiso respiratorio tras exposición en espacio cerrado son indicaciones absolutas de INTUBACIÓN OROTRAQUEAL TEMPRANA (el edema laríngeo progresa exponencialmente en las primeras horas y puede impedir el paso de cualquier tubo endotraqueal).

**Descarte de distractores:**
- **A):** Esperar hipoxemia severa o cianosis significa esperar a que la glotis esté completamente cerrada por edema.
- **B):** El salbutamol no detiene el edema supraglótico térmico.
- **C):** La vía aérea debe asegurarse DE INMEDIATO mediante intubación orotraqueal.

### enarm_voltres_c080_r3 (diagnostico · media)

**En el Paciente B ya intubado con sospecha de lesión por inhalación de humo, ¿cuál es el estudio ESTÁNDAR DE ORO confirmatorio para evaluar directamente el daño de la mucosa traqueobronquial (eritema, edema, hollín y ulceración)?**

- **A)** Radiografía simple de tórax al ingreso (sensibilidad >95 % en la primera hora).
- ✅ **B)** FIBROBRONCOSCOPÍA (visualización directa de hollín debajo de las cuerdas vocales, eritema, edema y necrosis mucosa; la radiografía de tórax inicial suele ser NORMAL en las primeras 24-48 horas y NO descarta lesión por inhalación).
- **C)** Espirometría simple forzada.
- **D)** Tomografía simple de senos paranasales.

**Explicación:** La fibrobroncoscopía es el estándar de oro para confirmar lesión por inhalación infraglótica (hollín, carbonización, edema mucoso), ya que la radiografía de tórax al ingreso suele ser normal y tarda 24-48 horas en mostrar infiltrados/SDRA.

**Descarte de distractores:**
- **A):** La radiografía de tórax inicial es normal en la mayoría de lesiones por inhalación temprana y jamás la descarta.
- **C):** La espirometría no puede realizarse en un paciente intubado en urgencias.
- **D):** La TC de senos no evalúa el árbol traqueobronquial.

## 81. enarm_voltres_c081 — Dermatología Infecciosa · Erisipela vs Celulitis, Impétigo y Síndrome de Piel Escaldada Estafilocócica

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-517-11 Diagnóstico y Tratamiento del Impétigo / GPC Erisipela y Celulitis / IDSA · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Se evalúan tres pacientes con infecciones bacterianas cutáneas. Paciente 1 (femenina de 56 años): presenta inicio agudo de fiebre de 39 °C y una placa intensamente eritematosa, brillante, indurada ('piel de naranja') con bordes sobreelevados y perfectamente bien delimitados en la mejilla derecha. Paciente 2 (preescolar de 4 años): presenta costras gruesas amarillento-doradas ('costras melicéricas') peribucales y perinasales sin fiebre. Paciente 3 (lactante de 10 meses): inicia con fiebre, irritabilidad, eritema difuso doloroso y despegamiento epidérmico superficial al frotar suavemente la piel sana (signo de Nikolsky positivo) SIN afección de la mucosa oral.

### enarm_voltres_c081_r1 (diagnostico · facil)

**¿Qué diagnóstico, profundidad cutánea y agente causal #1 corresponden al Paciente 1 (frente a la celulitis)?**

- **A)** Celulitis profunda — agente #1: Pseudomonas aeruginosa.
- **B)** Dermatitis de contacto alérgica — hipersensibilidad tipo IV.
- **C)** Herpes zóster facial — virus varicela-zóster.
- ✅ **D)** ERISIPELA (infección superficial de la dermis superior y linfáticos -> placa roja brillante de BORDES ELEVADOS Y BIEN DELIMITADOS; agente #1: Streptococcus pyogenes -> tratamiento: penicilina/amoxicilina o cefalexina/dicloxacilina); en cambio la CELULITIS afecta dermis profunda y tejido subcutáneo produciendo bordes MAL definidos (S. pyogenes y S. aureus; añadir cobertura para SARM [TMP-SMX, doxiciclina o clindamicina] si es celulitis PURULENTA o abscedada).

**Explicación:** La delimitación nítida con borde elevado diferencia clínicamente la ERISIPELA (dermis superficial/linfáticos, clásicamente cara o pierna, S. pyogenes #1) de la CELULITIS (dermis profunda/subcutáneo, bordes difusos mal definidos). En celulitis NO purulenta basta cubrir estreptococo/SAMS (cefalexina/dicloxacilina); en celulitis PURULENTA o con absceso cubrir SARM + drenaje.

**Descarte de distractores:**
- **A):** La celulitis tiene bordes difusos mal delimitados y sus agentes principales son S. pyogenes y S. aureus, no Pseudomonas.
- **B):** La dermatitis de contacto cursa afebril con intenso prurito y antecedente de alérgeno local.
- **C):** El herpes zóster presenta vesículas agrupadas sobre base eritematosa siguiendo un dermatoma unilateral.

### enarm_voltres_c081_r2 (tratamiento · facil)

**En el Paciente 2 (Impétigo No Ampolloso con costras melicéricas — infección cutánea bacteriana #1 en niños; agente #1 global: S. aureus, seguido de S. pyogenes), ¿cuál es el tratamiento de primera elección cuando las lesiones son localizadas vs extensas?**

- **A)** Ketoconazol en crema durante 4 semanas.
- ✅ **B)** Lesiones localizadas (pocas placas): antibiótico TÓPICO (MUPIROCINA al 2 % cada 8 horas por 5-7 días o ácido fusídico/retapamulina); Lesiones extensas o brote: antibiótico ORAL antiestafilocócico/antiestreptocócico (DICLOXACILINA o CEFALEXINA por 7 días; clindamicina/TMP-SMX si SARM); además recordar riesgo de glomerulonefritis postestreptocócica (que NO se previene con antibióticos, a diferencia de la fiebre reumática).
- **C)** Prednisona oral 1 mg/kg/día por 10 días.
- **D)** Aciclovir oral 5 veces al día.

**Explicación:** El impétigo localizado se trata eficazmente con mupirocina tópica (evitar neomicina por alta alergia y resistencia); las formas extensas o ampollosas generalizadas requieren cefalexina o dicloxacilina oral.

**Descarte de distractores:**
- **A):** El ketoconazol es antifúngico y no actúa sobre bacterias productoras de impétigo.
- **C):** Los esteroides sistémicos empeoran las infecciones bacterianas cutáneas.
- **D):** El aciclovir es antiviral sin utilidad en impétigo bacteriano.

### enarm_voltres_c081_r3 (diagnostico · media)

**En el Paciente 3 (Síndrome de Piel Escaldada Estafilocócica / Enfermedad de Ritter — causado por exotoxinas exfoliativas A y B de S. aureus que rompen la desmogleína-1 en la capa granulosa superficial), ¿qué hallazgo clínico fundamental lo diferencia del Síndrome de Stevens-Johnson / NET (ambos con signo de Nikolsky positivo)?**

- ✅ **A)** El Síndrome de Piel Escaldada Estafilocócica RESPETA COMPLETAMENTE LAS MUCOSAS (oral, conjuntival y genital intactas, porque las mucosas expresan abundante desmogleína-3 que compensa el daño a la desmogleína-1; además el cultivo de la ampolla suele ser ESTÉRIL porque el daño es mediado por toxina hematógena desde un foco nasal/umbilical -> tratar con antibiótico IV antiestafilocócico [dicloxacilina/nafcilina o vancomicina si SARM] + líquidos, evitando esteroides); en cambio SJS/NET SIEMPRE afecta severamente >=2 mucosas.
- **B)** La piel escaldada estafilocócica afecta siempre los ojos y la boca con úlceras hemorrágicas severas.
- **C)** La piel escaldada estafilocócica se trata con dosis altas de metilprednisolona IV sin antibióticos.
- **D)** En SJS/NET el signo de Nikolsky es siempre negativo.

**Explicación:** Clínicamente en un lactante febril con Nikolsky positivo: MUCOSAS INTACTAS + eritema periorificial/pliegues -> Síndrome de Piel Escaldada Estafilocócica (desmogleína-1, antibiótico IV anti-S. aureus). MUCOSAS SEVERAMENTE ULCERADAS + fármaco reciente -> SJS/NET (necrosis epidérmica de espesor total).

**Descarte de distractores:**
- **B):** El respeto absoluto de las mucosas es la clave diagnóstica frente a SJS/NET.
- **C):** Los esteroides están contraindicados en el síndrome de piel escaldada estafilocócica; el tratamiento curativo es antibiótico antiestafilocócico IV y soporte hidroelectrolítico.
- **D):** En SJS/NET el signo de Nikolsky es clásicamente positivo.

### enarm_voltres_c081_r4 (diagnostico · facil)

**En un paciente con Molusco Contagioso (infección viral cutánea frecuente en niños por Poxvirus, transmitida por contacto directo piel-piel o vía sexual en adultos), ¿cuál es la lesión elemental patognomónica y su manejo habitual en niños inmunocompetentes?**

- **A)** Vesículas dolorosas agrupadas en racimo sobre base eritematosa — aciclovir IV.
- ✅ **B)** Pápulas firmes, cupuliformes, de color piel o perladas con UMBILICACIÓN CENTRAL (en biopsia: cuerpos de inclusión intracitoplasmáticos eosinofílicos = cuerpos de Henderson-Paterson) — en niños inmunocompetentes suele ser autolimitada en 6-12 meses (conducta expectante, o curetaje/crioterapia/hidróxido de potasio si molesta o se disemina; lesiones gigantes diseminadas en adultos obligan a descartar VIH).
- **C)** Placas eritematosas con escama plateada en codos y rodillas — metotrexato.
- **D)** Úlcera indolora de base indurada única en glande — penicilina benzatínica.

**Explicación:** Las pápulas perladas cupuliformes con umbilicación central son patognomónicas del Molusco Contagioso (Poxvirus). Es benigno y autolimitado en niños sanos; en adultos con lesiones extensas faciales o diseminadas obliga a solicitar serología de VIH.

**Descarte de distractores:**
- **A):** Las vesículas agrupadas dolorosas sobre base eritematosa corresponden a Herpes Simple (VHS).
- **C):** Las placas con escama plateada en superficies extensoras definen Psoriasis.
- **D):** La úlcera indolora indurada única corresponde a chancro sifilítico primario.

## 82. enarm_voltres_c082 — Dermatología · Micosis Superficiales (Tiña de la Cabeza / Querion, Pitiriasis Versicolor) y Pitiriasis Rosada

**Troncal:** mi · **Idioma:** es · **GPC:** GPC IMSS-150-08 Diagnóstico y Tratamiento de las Micosis Superficiales / Dermatología Pediátrica · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> Se presentan tres pacientes en consulta externa de dermatología. Paciente A (escolar de 6 años que juega con un gato callejero): presenta una placa alopécica inflamatoria elevada, dolorosa, con pústulas supurativas y adenopatía occipital (Querion de Celso / tiña capitis inflamatoria). Paciente B (joven de 22 años en clima caluroso): máculas hipopigmentadas con descamación fina ('signo del uñazo') en pecho y espalda; KOH muestra hifas cortas y levaduras en racimo ('espagueti con albóndigas'). Paciente C (mujer de 24 años): inició hace 10 días con una placa ovalada única de 4 cm con collarete escamoso periférico en abdomen ('placa heraldo') seguida de múltiples placas ovales menores en la espalda siguiendo las líneas de tensión cutánea en patrón de 'árbol de Navidad'.

### enarm_voltres_c082_r1 (tratamiento · facil)

**Para el Paciente A (Tiña de la Cabeza / Tinea capitis — agentes en México: Microsporum canis y Trichophyton tonsurans — complicada con Querion de Celso), ¿por qué los antifúngicos tópicos solos FRACASAN y cuál es el tratamiento OBLIGATORIO?**

- **A)** Ketoconazol crema tópica durante 7 días es el tratamiento curativo estándar.
- **B)** Incisión y drenaje quirúrgico del Querion + cefalexina oral (es un absceso bacteriano puro).
- **C)** Afeitar la cabeza y aplicar betametasona tópica sola.
- ✅ **D)** La tiña de la cabeza (y onicomicosis) exige SIEMPRE ANTIFÚNGICO SISTÉMICO ORAL (los tópicos no penetran el tallo del folículo piloso): TERBINAFINA oral (especialmente eficaz en Trichophyton, 4 semanas) o GRISEOFULVINA oral (clásica de elección en Microsporum canis, 6-8 semanas con alimentos grasos) + champú de ketoconazol/sulfuro de selenio como adyuvante para reducir contagio (en Querion inflamatorio severo añadir ciclo corto de prednisona oral para evitar alopecia cicatricial permanente, NUNCA drenar quirúrgicamente).

**Explicación:** Candado dermatológico ENARM: Tiña capitis = SIEMPRE antifúngico ORAL (griseofulvina 6-8 sem o terbinafina 4 sem). El Querion de Celso es una reacción de hipersensibilidad inflamatoria intensa al hongo (NO un absceso bacteriano -> NO drenar con bisturí; tratar con antifúngico oral + ciclo corto de prednisona para prevenir alopecia cicatricial).

**Descarte de distractores:**
- **A):** Los antifúngicos tópicos solos no alcanzan la raíz del folículo piloso y siempre fracasan en tiña capitis.
- **B):** Incisionar y drenar un Querion de Celso agrava la destrucción folicular y deja cicatriz alopécica irreversible.
- **C):** Aplicar esteroides solos sin antifúngico empeora masivamente la infección micótica ('tiña incógnita').

### enarm_voltres_c082_r2 (diagnostico · facil)

**En el Paciente B (máculas hipopigmentadas descamativas en tronco + KOH en 'espagueti con albóndigas'), ¿cuál es el diagnóstico, el agente causal y el tratamiento de primera línea?**

- **A)** Vitíligo — destrucción autoinmune de melanocitos — tacrolimus tópico.
- **B)** Lepra tuberculoide — Mycobacterium leprae — rifampicina + dapsona.
- **C)** Tiña del cuerpo por Trichophyton rubrum — griseofulvina oral.
- ✅ **D)** PITIRIASIS VERSICOLOR — causada por la levadura lipofílica comensal MALASSEZIA FURFUR (M. globosa) (fluorescencia amarillo-verdosa con lámpara de Wood) — tratamiento 1a línea: antifúngicos tópicos (champú/loción de KETOCONAZOL al 2 % o SULFURO DE SELENIO al 2.5 % durante 1-2 semanas; advertir al paciente que la repigmentación cutánea tarda meses tras erradicar el hongo).

**Explicación:** La imagen microscópica de 'espagueti con albóndigas' (hifas cortas + esporas redondas) en KOH es patognomónica de Malassezia furfur (Pitiriasis Versicolor, cuyo ácido azelaico inhibe la tirosinasa generando hipopigmentación). Responde a ketoconazol o sulfuro de selenio tópico (fluconazol/itraconazol VO solo en casos muy extensos/refractarios; la terbinafina oral NO sirve en Malassezia).

**Descarte de distractores:**
- **A):** El vitíligo produce máculas acrómicas blancas tiza sin descamación y KOH completamente negativo.
- **B):** La lepra produce placas hipopigmentadas ANESTÉSICAS (pérdida de sensibilidad térmica/dolorosa) con baciloscopia/biopsia.
- **C):** La tiña corporis da placas anulares de borde activo eritematoso con hifas largas septadas (sin albóndigas).

### enarm_voltres_c082_r3 (diagnostico · facil)

**En la Paciente C ('placa heraldo' + erupción en 'árbol de Navidad' en espalda = Pitiriasis Rosada de Gibert, asociada a reactivación de VHH-6/VHH-7), ¿cuál es la evolución natural esperada y qué gran simuladora infecciosa debe descartarse siempre que haya afectación de palmas y plantas?**

- ✅ **A)** Enfermedad BENIGNA Y AUTOLIMITADA que resuelve espontáneamente en 6 a 8 semanas sin dejar cicatriz (manejo solo sintomático con emolientes/antihistamínicos si hay prurito); si involucra PALMAS Y PLANTAS (la pitiriasis rosada respeta palmas/plantas) o existe conducta sexual de riesgo, es OBLIGATORIO solicitar VDRL/RPR para descartar SÍFILIS SECUNDARIA.
- **B)** Enfermedad premaligna crónica que evoluciona a linfoma cutáneo T en 50 %.
- **C)** Requiere obligatoriamente 12 semanas de terbinafina oral.
- **D)** Siempre requiere hospitalización y pulsos de metilprednisolona IV.

**Explicación:** La pitiriasis rosada (placa heraldo -> erupción ovalada en árbol de Navidad respetando cara, palmas y plantas) es benigna y autolimitada en 6-8 semanas. La sífilis secundaria (exantema papuloescamoso que SÍ afecta palmas y plantas + adenopatías) es su principal diagnóstico diferencial obligatorio.

**Descarte de distractores:**
- **B):** No es una enfermedad premaligna ni tiene relación con micosis fungoide.
- **C):** Es un cuadro reactivo viral (VHH-6/7), NO una tiña, por lo que los antifúngicos son inútiles.
- **D):** Nunca requiere hospitalización ni esteroides IV.

## 83. enarm_voltres_c083 — Alergología / Inmunología · Angioedema Hereditario (C1-Inhibidor / Bradicinina) vs Angioedema por IECA y Urticaria

**Troncal:** mi · **Idioma:** es · **GPC:** Guía WAO-EAACI Angioedema Hereditario y Urticaria Crónica / GPC Alergología · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> Masculino de 23 años acude a urgencias por edema facial asimétrico severo en labios, párpados y progresivamente en lengua y laringe (disfonía incipiente) desencadenado 12 horas después de una extracción dental, COMPLETAMENTE SIN URTICARIA (sin habones) Y SIN PRURITO. Refiere episodios previos recurrentes de dolor abdominal cólico severo autolimitado y antecedentes similares en su padre. En urgencias recibió adrenalina IM, difenhidramina IV e hidrocortisona IV SIN PRESENTAR NINGUNA MEJORÍA. Laboratorios previos de estudio familiar muestran complemento C4 marcadamente BAJO, C1-inhibidor antigénico y funcional muy disminuidos y C1q normal.

### enarm_voltres_c083_r1 (fisiopatologia · media)

**¿Cuál es el diagnóstico exacto, el mediador bioquímico responsable del edema y por qué NO respondió a adrenalina, antihistamínicos ni esteroides?**

- **A)** Anafilaxia alérgica mediada por IgE — histamina masiva.
- **B)** Urticaria crónica espontánea — serotonina plaquetaria.
- **C)** Síndrome de vena cava superior — compresión mecánica.
- ✅ **D)** ANGIOEDEMA HEREDITARIO Tipo I (autosómico dominante, deficiencia del Inhibidor de la C1-esterasa [C1-INH] -> activación descontrolada del sistema calicreína-cinina con acumulación masiva de BRADICININA que aumenta la permeabilidad vascular) — por ser mediado por BRADICININA (NO por histamina ni mastocitos), cursa SIN habones/prurito y NO RESPONDE a adrenalina, antihistamínicos ni glucocorticoides.

**Explicación:** Claves de Angioedema Hereditario (AEH): edema recurrente NO pruriginoso SIN urticaria (cara, laringe mortal, pared intestinal simulando abdomen agudo) desencadenado por trauma/procedimientos dentales/estrés/estrógenos/IECA + historia familiar AD + C4 BAJO (prueba de tamizaje #1, baja incluso entre crisis) + C1-INH bajo + nula respuesta a adrenalina/esteroides.

**Descarte de distractores:**
- **A):** La anafilaxia mediada por IgE/histamina suele cursar con urticaria/prurito, hipotensión rápida y responde dramáticamente a adrenalina IM.
- **B):** La urticaria crónica cursa con habones pruriginosos evanescentes (<24 h) mediados por histamina.
- **C):** El paciente tiene 23 años con crisis episódicas post-extracción dental, historia familiar y C4/C1-INH bajos.

### enarm_voltres_c083_r2 (tratamiento · dificil)

**Ante este ataque agudo de Angioedema Hereditario con compromiso laríngeo incipiente (además de asegurar vía aérea si progresa), ¿cuáles son los tratamientos ESPECÍFICOS de primera elección para abortar la crisis (y qué fármacos están estrictamente CONTRAINDICADOS de por vida)?**

- **A)** Repetir 6 dosis de adrenalina IM y prednisona oral.
- **B)** Administrar enalapril oral y estrógenos combinados.
- ✅ **C)** Tratamiento específico agudo: CONCENTRADO DE C1-INHIBIDOR IV (derivado plasmático o recombinante), ICATIBANT SC (antagonista del receptor B2 de bradicinina) o ECALLANTIDE (inhibidor de calicreína; si no hay disponibles en urgencias: plasma fresco congelado); CONTRAINDICADOS DE POR VIDA: IECA (enalapril/captopril, bloquean la degradación de bradicinina) y ESTRÓGENOS (anticonceptivos combinados/THM).
- **D)** Diuréticos de asa IV en infusión continua.

**Explicación:** Los ataques agudos de AEH se yugulan específicamente reponiendo C1-INH IV o bloqueando la vía de la bradicinina (Icatibant SC, antagonista B2; Ecallantide). Los IECA y los estrógenos exógenos disparan crisis potencialmente letales por acumulación de bradicinina y están proscritos.

**Descarte de distractores:**
- **A):** La adrenalina y esteroides no detienen el angioedema mediado por bradicinina.
- **B):** Enalapril y estrógenos son precisamente los dos grupos farmacológicos CONTRAINDICADOS en AEH.
- **D):** Los diuréticos no tienen ningún papel en angioedema laríngeo por bradicinina.

### enarm_voltres_c083_r3 (tratamiento · facil)

**En un adulto mayor hipertenso sin historia familiar que toma enalapril desde hace 2 años y llega a urgencias con edema labial y lingual aislado SIN habones ni prurito (y con niveles de C4 y C1-INH NORMALES = Angioedema inducido por IECA), ¿cuál es la conducta obligatoria?**

- ✅ **A)** Asegurar vía aérea (prioridad #1), SUSPENDER DEFINITIVAMENTE EL IECA de por vida (reemplazándolo por un calcioantagonista o tiazida; precaución con ARA-II aunque el riesgo cruzado es mucho menor <10 %) y observación estrecha (recordar que el angioedema por IECA puede aparecer incluso AÑOS después de haber iniciado el medicamento y también es mediado por bradicinina).
- **B)** Continuar enalapril porque si ya lo tomó 2 años no puede ser la causa.
- **C)** Cambiar enalapril por captopril o lisinopril (otro IECA).
- **D)** Administrar únicamente ketoconazol oral.

**Explicación:** Los IECA (enalapril, captopril, lisinopril, ramipril) inhiben la enzima convertidora de angiotensina (cininasa II), responsable de degradar la bradicinina; por ello causan tos seca persistente y angioedema bradicinérgico que puede ocurrir días, meses o AÑOS tras su inicio. Exige suspender TODA la clase IECA de por vida.

**Descarte de distractores:**
- **B):** Es un error frecuente creer que el angioedema por IECA solo ocurre la primera semana; puede aparecer años después del inicio.
- **C):** Es un efecto de clase mediado por bradicinina: cambiar a otro IECA reproducirá el angioedema laríngeo.
- **D):** El ketoconazol no tiene relación con angioedema.

## 84. enarm_voltres_c084 — Genética Clínica I · Aneuploidías Clásicas (Síndrome de Down T21, Edwards T18, Patau T13 y Klinefelter 47,XXY)

**Troncal:** pedi · **Idioma:** es · **GPC:** GPC IMSS-667-13 Atención Integral de la Persona con Síndrome de Down / Genética Médica · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> Se evalúan tres pacientes en consulta de genética médica. Paciente 1 (recién nacido de madre de 41 años): presenta hipotonía marcada, fisuras palpebrales oblicuas hacia arriba, epicanto, puente nasal plano, manchas de Brushfield en iris, pliegue palmar transverso único y soplo cardíaco por canal auriculoventricular. Paciente 2 (recién nacido): presenta occipucio prominente, micrognatia, orejas de implantación baja, manos empuñadas con superposición del 2o y 5o dedos sobre el 3o y 4o y pies en mecedora ('rocker-bottom feet'). Paciente 3 (varón de 19 años que consulta por infertilidad y ginecomastia): talla alta con extremidades largas (hábito eunucoide), testículos muy pequeños y firmes (<4 mL), azoospermia, testosterona baja y FSH/LH muy elevadas.

### enarm_voltres_c084_r1 (diagnostico · facil)

**¿Cuál es el cariotipo exacto de los Pacientes 1, 2 y 3 respectivamente?**

- **A)** 1) Trisomía 13 (Patau); 2) Trisomía 21 (Down); 3) Síndrome de Turner (45,X).
- ✅ **B)** 1) Síndrome de DOWN (Trisomía 21 — 95 % por NO DISYUNCIÓN MEIÓTICA materna relacionada con edad materna avanzada; ~4 % por translocación robertsoniana t(14;21)); 2) Síndrome de EDWARDS (Trisomía 18 — 2a trisomía autosómica más frecuente; manos con dedos superpuestos + pies en mecedora + micrognatia + cardiopatía grave); 3) Síndrome de KLINEFELTER (47,XXY — causa genética #1 de hipogonadismo masculino primario e infertilidad -> testículos pequeños/firmes por fibrosis de túbulos seminíferos, ginecomastia, riesgo aumentado de cáncer de mama masculino).
- **C)** 1) Síndrome de Edwards; 2) Síndrome de Patau; 3) Síndrome X frágil.
- **D)** 1) Síndrome de Down; 2) Síndrome de Marfan; 3) Síndrome de Kallmann.

**Explicación:** Tríada genética esencial ENARM: 1) Down (T21): canal AV, atresia duodenal, Hirschsprung, LLA/LMA-M7, hipotiroidismo, inestabilidad atlantoaxoidea, Alzheimer precoz; 2) Edwards (T18): manos empuñadas con dedos superpuestos + occipucio prominente + pies en mecedora; 3) Patau (T13): holoprosencefalia, labio/paladar hendido, microftalmia, polidactilia y aplasia cutis; 4) Klinefelter (47,XXY): varón alto, testículos muy pequeños/duros, ginecomastia, FSH/LH ALTAS (hipergonadotrópico).

**Descarte de distractores:**
- **A):** Patau (T13) presenta defectos de línea media (holoprosencefalia, labio/paladar hendido) y polidactilia, no el fenotipo de Down ni Turner.
- **C):** El síndrome X frágil (expansión CGG en FMR1) produce varón con discapacidad intelectual, orejas grandes y MACROORQUIDISMO (testículos GRANDES, opuesto a Klinefelter).
- **D):** El síndrome de Kallmann cursa con anosmia y FSH/LH BAJAS (hipogonadotrópico).

### enarm_voltres_c084_r2 (estudio_inicial · media)

**En el tamizaje prenatal de cromosomopatías del 1er trimestre (11 a 13.6 SDG) y 2o trimestre (cuádruple marcador), ¿cuál es el patrón bioquímico-ecográfico clásico del Síndrome de Down (Trisomía 21) frente a la Trisomía 18 (Edwards)?**

- ✅ **A)** Trisomía 21: Translucencia Nucal (TN) AUMENTADA (>=3 mm) + hueso nasal ausente + PAPP-A BAJA + beta-hCG libre ALTA (en 2o trimestre: AFP baja, estriol no conjugado bajo, beta-hCG ALTA e inhibina A ALTA — mnemotecnia 'HI' para hCG e Inhibina); Trisomía 18 (Edwards): TODOS los marcadores bioquímicos están BAJOS (PAPP-A baja, beta-hCG baja, AFP baja, estriol bajo) + TN aumentada.
- **B)** Trisomía 21: AFP muy elevada y beta-hCG indetectable.
- **C)** Trisomía 18: todos los marcadores bioquímicos están marcadamente elevados.
- **D)** El ADN fetal libre en sangre materna (NIPT) sustituye definitivamente al cariotipo invasivo como prueba diagnóstica confirmatoria sin requerir amniocentesis.

**Explicación:** Regla mnemotécnica infalible del tamizaje prenatal: en Down (T21) suben beta-hCG e Inhibina A ('HI') mientras bajan AFP, Estriol y PAPP-A (y sube la TN). En Edwards (T18) bajan TODOS los marcadores. Recordar siempre que el NIPT (ADN fetal libre) es una prueba de TAMIZAJE de altísima sensibilidad (>99 %), pero el diagnóstico confirmatorio definitivo exige prueba invasiva (biopsia de vellosidades coriales 10-13 SDG o amniocentesis >=15 SDG).

**Descarte de distractores:**
- **B):** La AFP materna elevada se asocia a defectos abiertos del tubo neural (espina bífida/anencefalia) y defectos de pared abdominal (gastrosquisis/onfalocele), no a Down.
- **C):** En Trisomía 18 todos los marcadores séricos (PAPP-A, beta-hCG, AFP, estriol) están DISMINUIDOS.
- **D):** El NIPT es prueba de tamizaje; todo NIPT positivo debe confirmarse mediante cariotipo por amniocentesis o BVC.

### enarm_voltres_c084_r3 (prevencion · media)

**En el seguimiento de salud del Paciente 1 con Síndrome de Down, ¿qué anomalía ortopédica cervical potencialmente catastrófica (riesgo de compresión medular aguda durante intubación o deportes de contacto) y qué patología endocrina frecuente deben vigilarse periódicamente?**

- **A)** Esciosis dorsal benigna y feocromocitoma.
- **B)** Displasia fibrosa craneal y acromegalia.
- ✅ **C)** INESTABILIDAD ATLANTOAXOIDEA (C1-C2) (por hiperlaxitud del ligamento transverso -> vigilar signos de mielopatía y realizar Rx cervical lateral en flexión/extensión ante síntomas o antes de deportes de riesgo/anestesia) e HIPOTIROIDISMO (tamizaje anual con TSH), además de vigilancia de leucemia, enfermedad celíaca y apnea obstructiva del sueño.
- **D)** Osteopetrosis y diabetes insípida central.

**Explicación:** La laxitud ligamentaria generalizada en el Síndrome de Down condiciona inestabilidad atlantoaxoidea (10-30 % radiográfica, 1-2 % sintomática con riesgo de tetraplejía aguda si se hiperextiende el cuello). El hipotiroidismo y la enfermedad celíaca son significativamente más prevalentes y requieren tamizaje periódico.

**Descarte de distractores:**
- **A):** El feocromocitoma no es manifestación clásica de Down.
- **B):** La displasia fibrosa craneal se asocia a síndrome de McCune-Albright.
- **D):** Osteopetrosis y diabetes insípida no pertenecen a la vigilancia estándar del Síndrome de Down.

## 85. enarm_voltres_c085 — Genética Clínica II · Conectivopatías y Facomatosis (Síndrome de Marfan, Neurofibromatosis Tipo 1 y Esclerosis Tuberosa)

**Troncal:** mi · **Idioma:** es · **GPC:** Criterios Revisados de Ghent (Síndrome de Marfan) / Criterios NIH Neurofibromatosis Tipo 1 · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** gpc_nom

> Se evalúan dos pacientes jóvenes en consulta de genética y medicina interna. Paciente A (masculino de 21 años): talla muy alta con envergadura de brazos mayor que la talla (>1.05), dedos muy largos y delgados (aracnodactilia, signos de muñeca y pulgar positivos), pectus excavatum, paladar ojival, hiperlaxitud articular, subluxación bilateral del cristalino hacia arriba y afuera (ectopia lentis) y dilatación de la raíz aórtica de 46 mm en ecocardiograma. Paciente B (escolar de 9 años): presenta 8 manchas hipercrómicas planas color 'café con leche' >5 mm en tronco, pecas en axilas e ingles (signo de Crowe), nódulos cutáneos blandos (neurofibromas) y hamartomas pigmentados del iris (nódulos de Lisch) en lámpara de hendidura.

### enarm_voltres_c085_r1 (tratamiento · facil)

**En el Paciente A (Síndrome de MARFAN — autosómico dominante por mutación de la FIBRILINA-1 [gen FBN1] en cromosoma 15), ¿cuál es la causa #1 de muerte prematura y qué fármacos se indican de primera línea para frenar la dilatación progresiva de la raíz aórtica?**

- **A)** Causa #1 de muerte: falla renal crónica — tratamiento: furosemida.
- **B)** Causa #1 de muerte: neumotórax espontáneo — tratamiento: teofilina.
- **C)** Causa #1 de muerte: embolia cerebral por homocistinuria — tratamiento: vitamina B6.
- ✅ **D)** Causa #1 de muerte: DISECCIÓN O RUPTURA AÓRTICA (dilatación progresiva de la raíz aórtica / aneurisma de aorta ascendente) — fármacos de 1a línea demostrados para enlentecer la dilatación aórtica: BETABLOQUEADORES (atenolol/propranolol) y/o ARA-II (LOSARTÁN — bloquea la vía de señalización TGF-beta hiperactivada en Marfan) + restricción de deportes de contacto/levantamiento isométrico pesado y cirugía profiláctica de raíz aórtica cuando alcanza >=50 mm (>=45 mm si historia familiar de disección o crecimiento rápido).

**Explicación:** La mutación de Fibrilina-1 debilita el tejido elástico (aorta, zónula del cristalino -> ectopia lentis superotemporal) y libera TGF-beta en exceso. Tanto los betabloqueadores (reducen el estrés de pared dP/dt) como el losartán (inhibe señalización TGF-beta) enlentecen la dilatación de la raíz aórtica, previniendo la disección aórtica mortal.

**Descarte de distractores:**
- **A):** El Síndrome de Marfan no produce falla renal terminal.
- **B):** Aunque tienen mayor riesgo de neumotórax espontáneo por bullas apicales, la causa #1 de mortalidad es la disección/ruptura aórtica.
- **C):** La homocistinuria (autosómica recesiva, discapacidad intelectual, trombosis, luxación del cristalino hacia ABAJO y ADENTRO) es el diagnóstico diferencial clásico de Marfan (donde la luxación es hacia ARRIBA y AFUERA e inteligencia normal).

### enarm_voltres_c085_r2 (diagnostico · facil)

**En el Paciente B (Neurofibromatosis Tipo 1 / Enfermedad de von Recklinghausen — autosómica dominante, gen NF1 en cromosoma 17q que codifica neurofibromina), ¿qué tumor del sistema nervioso central/óptico es característico en niños con NF1 (y qué diferencia a la NF2)?**

- ✅ **A)** NF1: GLIOMA DE LA VÍA ÓPTICA (astrocitoma pilocítico del nervio/quiasma óptico, además de mayor riesgo de feocromocitoma, hipertensión renovascular y tumores malignos de la vaina nerviosa periférica); en cambio la NF2 (cromosoma 22, gen merlina) se caracteriza por SCHWANNOMAS VESTIBULARES BILATERALES (pérdida auditiva/acúfenos/vértigo), meningiomas múltiples y ependimomas.
- **B)** NF1: schwannomas vestibulares bilaterales en el 95 % de los niños; NF2: manchas café con leche y nódulos de Lisch.
- **C)** Ambos tipos se heredan de forma recesiva ligada al cromosoma X.
- **D)** La NF1 se caracteriza por manchas hipopigmentadas en 'hoja de fresno' y rabdomiomas cardíacos.

**Explicación:** Asociaciones genéticas infalibles (autosómicas dominantes): NF1 (cromosoma 17, 17 letras en 'von Recklinghausen') = >=6 manchas café con leche, efélides axilares/inguinales (Crowe), neurofibromas, nódulos de Lisch y glioma óptico. NF2 (cromosoma 22) = schwannomas vestibulares BILATERALES + meningiomas + cataratas subcapsulares.

**Descarte de distractores:**
- **B):** Invierte exactamente NF1 y NF2.
- **C):** Tanto NF1 como NF2 (y Marfan y Esclerosis Tuberosa) tienen herencia AUTOSÓMICA DOMINANTE.
- **D):** Las manchas hipopigmentadas en hoja de fresno y rabdomiomas cardíacos son propios de la ESCLEROSIS TUBEROSA.

### enarm_voltres_c085_r3 (diagnostico · media)

**¿Qué otra facomatosis autosómica dominante (mutaciones TSC1/hamartina o TSC2/tuberina) cursa clásicamente con máculas hipopigmentadas en 'hoja de fresno', angiofibromas faciales (en alas nasales/mejillas), espasmos infantiles (Síndrome de West -> fármaco de elección: VIGABATRINA), rabdomiomas cardíacos en el neonato y angiomiolipomas renales?**

- **A)** Síndrome de Sturge-Weber (mancha en vino de Oporto en dermatoma V1/V2 + angioma leptomeníngeo + glaucoma).
- **B)** Enfermedad de von Hippel-Lindau (hemangioblastomas cerebelosos/retinianos + cáncer renal células claras + feocromocitoma).
- **C)** Síndrome de Peutz-Jeghers.
- ✅ **D)** ESCLEROSIS TUBEROSA (enfermedad de Bourneville — recordar también los nódulos subependimarios calcificados y astrocitoma subependimario de células gigantes [SEGA] tratados con inhibidores de mTOR como everolimus).

**Explicación:** La Esclerosis Tuberosa (TSC1/TSC2 -> hiperactivación de mTOR) reúne el patrón inolvidable de manchas en hoja de fresno + angiofibromas faciales + placa en piel de zapa (shagreen) + síndrome de West (responde específicamente a VIGABATRINA) + rabdomiomas cardíacos + angiomiolipomas renales.

**Descarte de distractores:**
- **A):** Sturge-Weber es un trastorno esporádico (mutación somática GNAQ) con hemangioma plano facial en distribución trigeminal V1, calcificaciones corticales en 'vía de tren' y glaucoma.
- **B):** Von Hippel-Lindau (gen VHL, cromosoma 3p) asocia hemangioblastomas retinianos/cerebelosos, carcinoma renal bilateral y feocromocitoma.
- **C):** Peutz-Jeghers asocia lentiginosis mucocutánea labial y pólipos intestinales hamartomatosos.

### enarm_voltres_c085_r4 (diagnostico · facil)

**En el diagnóstico diferencial oftalmológico y metabólico del hábito marfanoide, ¿qué diferencia clave distingue al Síndrome de Marfan de la Homocistinuria (déficit autosómico recesivo de cistationina beta-sintasa)?**

- **A)** Marfan tiene discapacidad intelectual severa y trombosis venosas recurrentes.
- **B)** Homocistinuria tiene herencia autosómica dominante e inteligencia siempre normal.
- **C)** Ambos presentan luxación del cristalino en la misma dirección y misma herencia.
- ✅ **D)** En Marfan (AD): inteligencia normal y luxación del cristalino hacia ARRIBA Y AFUERA (superotemporal); en Homocistinuria (AR): discapacidad intelectual, alto riesgo de TROMBOEMBOLISMO arterial/venoso prematuro y luxación del cristalino hacia ABAJO Y ADENTRO (inferonasal).

**Explicación:** Contraste clásico de genética médica ENARM: Marfan (AD, inteligencia normal, ectopia lentis ARRIBA/AFUERA, disección aórtica) vs Homocistinuria (AR, discapacidad intelectual, trombosis, ectopia lentis ABAJO/ADENTRO, mejora en algunos casos con piridoxina/vitamina B6).

**Descarte de distractores:**
- **A):** Los pacientes con Marfan tienen inteligencia completamente normal y su peligro vascular es la disección aórtica, no trombosis venosas.
- **B):** La homocistinuria es autosómica RECESIVA y suele cursar con discapacidad intelectual.
- **C):** La dirección de la subluxación del cristalino es exactamente opuesta (arriba-afuera en Marfan vs abajo-adentro en homocistinuria).

## 86. enarm_voltres_c086 — Medical English · Acute Intermittent Porphyria (AIP)

**Troncal:** mi · **Idioma:** en · **GPC:** AGA Clinical Practice Update: Acute Hepatic Porphyrias · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> A 27-year-old woman presents to the emergency department with 3 days of severe, diffuse colicky abdominal pain, nausea, constipation, progressive symmetrical proximal motor weakness, acute agitation/hallucinations, and tachycardia (HR 122 bpm, BP 156/94 mmHg) that began shortly after starting a crash low-carbohydrate diet and taking trimethoprim-sulfamethoxazole for a urinary tract infection. Abdominal examination is remarkably benign (soft, non-tender, without guarding) and abdominal CT is completely normal. Labs show hyponatremia (Na+ 121 mEq/L, SIADH). Notably, a urine sample left standing on the counter under sunlight turns dark reddish-brown ('port-wine urine'), and she has NO photosensitive skin blisters.

### enarm_voltres_c086_r1 (estudio_inicial · media)

**With strong clinical suspicion of Acute Intermittent Porphyria (autosomal dominant deficiency of porphobilinogen deaminase / HMBS, causing neurovisceral attacks WITHOUT cutaneous photosensitivity), what is the SINGLE best initial diagnostic test during an acute attack?**

- **A)** Exploratory laparotomy to exclude appendicitis.
- **B)** Skin biopsy of the dorsal hands.
- **C)** Serum lead level as the definitive test for AIP.
- ✅ **D)** Spot (random) URINE PORPHOBILINOGEN (PBG) (and delta-aminolevulinic acid [ALA]) protected from light during the acute attack (markedly elevated >5x normal; normal urinary PBG during an acute attack essentially rules out AIP).

**Explicación:** Dolor abdominal severo con exploración y TC normales ('5 Ps': Painful abdomen, Port-wine urine, Polyneuropathy, Psychological symptoms, Precipitated by CYP450-inducing drugs/fasting) + hiponatremia por SIADH SIN lesiones cutáneas fotosensibles (a diferencia de Porfiria Cutánea Tarda por déficit de UROD que causa ampollas en dorso de manos asociada a VHC/alcohol) = Porfiria Aguda Intermitente. Prueba inicial confirmatoria: PBG en orina al azar durante la crisis.

**Descarte de distractores:**
- **A):** La laparotomía blanca es una trampa clásica que empeora la crisis por el ayuno y los fármacos anestésicos inductores de CYP450.
- **B):** La Porfiria Aguda Intermitente NO produce ampollas ni fotosensibilidad cutánea (a diferencia de la porfiria cutánea tarda).
- **C):** El saturnismo (plomo) también eleva ALA pero NO eleva significativamente el porfobilinógeno (PBG) urinario y cursa con punteado basófilo.

### enarm_voltres_c086_r2 (tratamiento · media)

**Which specific intravenous therapy directly suppresses hepatic ALA synthase-1 (ALAS1) via negative feedback and represents the treatment of choice for moderate-to-severe acute attacks of AIP?**

- **A)** High-dose intravenous phenobarbital and carbamazepine.
- ✅ **B)** Intravenous HEMIN (hematin / heme arginate) for 3–4 days (plus high-dose IV DEXTROSE / glucose loading at 300–400 g/day as immediate bridge/mild attacks, safe analgesia with opioids, correction of hyponatremia, and immediate discontinuation of all precipitating drugs).
- **C)** Oral sulfonamides and prolonged fasting.
- **D)** Therapeutic phlebotomy alone (first-line for AIP).

**Explicación:** Tanto la hemina IV (fármaco de elección en crisis moderadas-graves/neuropatía) como la glucosa a dosis altas inhiben directamente la enzima limitante ALAS1 hepática frenando la acumulación neurotóxica de ALA y PBG (y givosirán SC en prevención de crisis recurrentes).

**Descarte de distractores:**
- **A):** Barbitúricos, fenitoína, carbamazepina, sulfonamidas, rifampicina y alcohol son inductores de CYP450/ALAS1 que PRECIPITAN crisis mortales de porfiria.
- **C):** El ayuno hipocalórico y las sulfonamidas fueron precisamente los detonantes de esta crisis.
- **D):** Las flebotomías terapéuticas (o hidroxicloroquina) son el tratamiento de elección de la Porfiria Cutánea Tarda (sobrecarga de hierro), NO de la Porfiria Aguda Intermitente.

### enarm_voltres_c086_r3 (diagnostico · media)

**How does Porphyria Cutanea Tarda (PCT) — the most common porphyria overall — differ clinically and etiologically from Acute Intermittent Porphyria?**

- **A)** PCT causes fatal abdominal pain and respiratory paralysis without skin lesions.
- ✅ **B)** PCT is caused by deficiency of uroporphyrinogen decarboxylase (UROD) and presents with chronic, painless, fragile BLISTERS/vesicles, hypertrichosis, and hyperpigmentation on sun-exposed dorsal hands and forearms (triggered by Hepatitis C, alcohol, iron overload/hemochromatosis, or estrogens) WITHOUT acute neurovisceral abdominal crises.
- **C)** PCT is treated strictly with intravenous hemin and glucose.
- **D)** PCT occurs exclusively in newborns.

**Explicación:** Contraste obligatorio ENARM: AIP (PBGD) = crisis neuroviscerales abdominales/psiquiátricas/neuropatía SIN piel -> hemina + dextrosa. PCT (UROD, #1 en frecuencia) = ampollas en dorso de manos fotosensibles + VHC/alcohol/hierro SIN crisis abdominales -> flebotomías + hidroxicloroquina y tratar VHC.

**Descarte de distractores:**
- **A):** Esa descripción corresponde exactamente a la Porfiria Aguda Intermitente, no a PCT.
- **C):** La PCT se trata con flebotomías (para reducir hierro hepático), fotoprotección e hidroxicloroquina baja dosis, no con hemina IV.
- **D):** La PCT se presenta clásicamente en adultos de mediana edad expuestos a alcohol/VHC/estrógenos.

## 87. enarm_voltres_c087 — Medical English · Heparin-Induced Thrombocytopenia (HIT Type II)

**Troncal:** mi · **Idioma:** en · **GPC:** ASH Clinical Practice Guidelines: Heparin-Induced Thrombocytopenia (HIT) · **NOM:** NOM-004-SSA3-2012 · **Enlace Assist:** /apps/mi/ · **Etiquetas:** —

> A 64-year-old man hospitalized after total knee arthroplasty has been receiving prophylactic unfractionated heparin (UFH) for 7 days. On hospital day 7, his platelet count drops acutely from a baseline of 260,000/mm3 to 98,000/mm3 (>50% drop), and he simultaneously develops acute swelling and tenderness of his left calf with ultrasound confirming a new deep vein thrombosis (DVT) plus a necrotic skin plaque at a heparin injection site. His calculated 4Ts score is 7 points (high probability).

### enarm_voltres_c087_r1 (tratamiento · media)

**With a high-probability 4Ts score (6–8 points) for HIT Type II (immune-mediated IgG antibodies against platelet factor 4 [PF4]-heparin complexes activating platelets and causing paradoxical VENOUS/ARTERIAL THROMBOSIS), what is the IMMEDIATE mandatory management even BEFORE confirmatory ELISA/SRA lab results return?**

- **A)** Switch from unfractionated heparin to low-molecular-weight heparin (enoxaparin) at therapeutic doses.
- **B)** Transfuse 2 units of platelets immediately to raise the count above 150,000/mm3.
- **C)** Stop heparin and start high-dose oral warfarin alone today.
- ✅ **D)** IMMEDIATELY DISCONTINUE ALL HEPARIN PRODUCTS (including LMWH/enoxaparin, heparin flushes, and heparin-coated catheters) AND INITIATE A THERAPEUTIC NON-HEPARIN ANTICOAGULANT immediately (e.g., ARGATROBAN IV [preferred in renal failure], BIVALIRUDIN IV, FONDAPARINUX, or a DOAC like apixaban/rivaroxaban in stable patients) while awaiting anti-PF4 ELISA / serotonin release assay (SRA).

**Explicación:** La TIH Tipo II (días 5-10 post-heparina, caída >50 % de plaquetas, riesgo trombótico >30-50 % sin tratamiento) exige DOS acciones inmediatas simultáneas ante puntaje 4Ts intermedio/alto: 1) Suspender TODA exposición a heparina (incluyendo enoxaparina y lavados de catéter) y 2) Iniciar anticoagulación terapéutica con un agente NO heparínico (argatrobán, bivalirudina, fondaparinux o ACOD).

**Descarte de distractores:**
- **A):** La enoxaparina (HBPM) presenta reactividad cruzada con los anticuerpos anti-PF4/heparina y está estrictamente CONTRAINDICADA en HIT.
- **B):** Transfundir plaquetas en HIT está contraindicado (salvo sangrado masivo letal) porque 'echa gasolina al fuego' agravando la trombosis.
- **C):** Iniciar warfarina sola en fase trombocitopénica aguda está PROHIBIDO porque desploma la proteína C primero y precipita gangrena venosa de extremidades.

### enarm_voltres_c087_r2 (tratamiento · dificil)

**Why is initiating WARFARIN strictly contraindicated during the acute thrombocytopenic phase of HIT, and at what platelet threshold may warfarin be safely introduced (overlapped with the non-heparin anticoagulant)?**

- **A)** Because warfarin causes immediate severe anaphylaxis in HIT patients.
- ✅ **B)** Because warfarin rapidly depletes the short-half-life natural anticoagulant PROTEIN C before reducing procoagulant factors (II/X), causing a transient hypercoagulable surge that precipitates WARFARIN-INDUCED SKIN NECROSIS AND VENOUS LIMB GANGRENE; warfarin must be withheld (and reversed with vitamin K if already taking it) until platelets recover to >=150,000/mm3 and then overlapped >=5 days with argatroban/bivalirudina.
- **C)** Because warfarin is completely neutralized by PF4 antibodies.
- **D)** Warfarin can be started safely at a platelet count of 30,000/mm3 without overlap.

**Explicación:** Candado clásico de hematología/UCI: iniciar warfarina en plena trombocitopenia por HIT agota rápidamente la Proteína C (vida media 6-8 h) sobre un lecho ya protrombótico, desencadenando gangrena venosa de la extremidad con TVP. Esperar recuperación plaquetaria >=150,000/mm3 antes de iniciar warfarina a dosis bajas con traslape.

**Descarte de distractores:**
- **A):** No es una reacción anafiláctica sino un desequilibrio trombótico por caída precoz de Proteína C.
- **C):** Los anticuerpos anti-PF4 no neutralizan la warfarina.
- **D):** Iniciar warfarina con 30,000 plaquetas conlleva riesgo gravísimo de necrosis cutánea y gangrena venosa.

### enarm_voltres_c087_r3 (estandar_oro · media)

**What is the laboratory GOLD STANDARD functional assay to confirm HIT Type II (after a sensitive anti-PF4/heparin ELISA screening test)?**

- ✅ **A)** Serotonin Release Assay (SRA) (functional test demonstrating heparin-dependent platelet activation; highest specificity >95%, whereas anti-PF4 ELISA has high sensitivity ~99% but frequent false positives).
- **B)** Bleeding time (Ivy method).
- **C)** D-dimer level alone.
- **D)** Bone marrow biopsy showing megakaryocyte aplasia.

**Explicación:** El inmunoensayo anti-PF4/heparina (ELISA) sirve como tamizaje por su altísima sensibilidad (un ELISA negativo prácticamente descarta HIT), pero tiene muchos falsos positivos; la prueba funcional confirmatoria estándar de oro es el Ensayo de Liberación de Serotonina (SRA).

**Descarte de distractores:**
- **B):** El tiempo de sangrado es obsoleto e inespecífico.
- **C):** El dímero D está elevado inespecíficamente tras cirugía de rodilla y TVP.
- **D):** La médula ósea en HIT tiene megacariocitos normales/aumentados (destrucción/activación periférica) y no se requiere biopsia.

## 88. enarm_voltres_c088 — Medical English · Pediatric Foreign Body Aspiration (Aspiración de Cuerpo Extraño)

**Troncal:** pedi · **Idioma:** en · **GPC:** GPC IMSS-661-13 Diagnóstico y Tratamiento de la Aspiración de Cuerpo Extraño en la Vía Aérea en Niños · **NOM:** NOM-031-SSA2-1999 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> A previously healthy 2-year-old toddler was eating peanuts while running when he had a sudden, witnessed choking and coughing episode lasting 2 minutes. On arrival to the emergency department 3 hours later, he is afebrile, mildly tachypneic, and stable (SpO2 95%), but lung auscultation reveals focal, UNILATERAL expiratory wheezing and markedly decreased breath sounds over the RIGHT hemithorax. A plain chest radiograph shows unilateral hyperlucency (air trapping / hyperinflation) of the RIGHT lung with subtle mediastinal shift toward the left on expiration, and NO radiopaque foreign body visible.

### enarm_voltres_c088_r1 (tratamiento · facil)

**Given the witnessed choking event, unilateral wheezing, and unilateral hyperinflation (ball-valve air trapping) in the right mainstem bronchus (most common site because it is wider, shorter, and more vertical), what is the definitive DIAGNOSTIC AND THERAPEUTIC procedure of choice?**

- **A)** Discharge home with inhaled salbutamol because no radiopaque object was seen on the X-ray.
- **B)** Perform blind finger sweeps in the oropharynx and vigorous abdominal thrusts in a breathing child.
- **C)** Wait 1 week and repeat chest X-ray after a course of amoxicillin.
- ✅ **D)** RIGID BRONCHOSCOPY under general anesthesia (gold standard for both confirming and safely extracting radiolucent organic foreign bodies such as peanuts — note that most aspirated food objects are RADIOLUCENT and a normal chest X-ray NEVER rules out foreign body aspiration).

**Explicación:** Tríada clásica de aspiración de cuerpo extraño en niños de 1-3 años (objeto #1: cacahuates/semillas, RADIOLÚCIDOS en placa): evento súbito de atragantamiento/tos + sibilancias/hipoventilación UNILATERALES + atrapamiento aéreo unilateral en la radiografía (efecto valvular en bronquio principal derecho). El estándar de oro diagnóstico y terapéutico es la BRONCOSCOPÍA RÍGIDA.

**Descarte de distractores:**
- **A):** Los cacahuates y alimentos son radiolúcidos y ~20-30 % de las radiografías son normales; dar de alta conlleva riesgo de obstrucción completa, neumonía postobstructiva y bronquiectasias.
- **B):** Jamás se realizan barridos digitales a ciegas (empujan el objeto más profundo) ni compresiones abdominales/Heimlich en un niño que tose, respira y habla (solo en obstrucción completa con incapacidad para toser/emitir sonido).
- **C):** Los antibióticos no extraen el cuerpo extraño mecánico.

### enarm_voltres_c088_r2 (fisiopatologia · media)

**Why did the chest radiograph of this child show HYPERLUCENCY (hyperinflation) of the affected right lung rather than collapse (atelectasis)?**

- ✅ **A)** Because the foreign body acts as a one-way check-valve (ball-valve effect): during inspiration the bronchus physiologically dilates allowing air to enter past the peanut, while during expiration the bronchus narrows around the peanut trapping air distally (unilateral air trapping, best accentuated on an expiratory or bilateral lateral decubitus CXR where the affected dependent lung fails to deflate).
- **B)** Because peanuts release nitrogen gas directly into the alveoli.
- **C)** Because foreign body aspiration always causes a tension pneumothorax.
- **D)** Because the left lung is congenitally hypoplastic.

**Explicación:** La obstrucción bronquial parcial genera efecto de válvula unidireccional (entra aire en inspiración pero no sale en espiración -> hiperinsuflación/hiperclaridad unilateral; en niños pequeños que no cooperan con placa espiratoria se piden placas en decúbito lateral bilateral: el pulmón sano abajo colapsa normalmente, mientras el obstruido abajo permanece hiperinsuflado). Cuando la obstrucción se vuelve total por edema/aceites del cacahuate, aparece atelectasia.

**Descarte de distractores:**
- **B):** Los cacahuates liberan aceites irritantes que causan bronquitis química/edema, no gas nitrógeno.
- **C):** La hiperclaridad aquí conserva trama vascular distal (atrapamiento aéreo), a diferencia de un neumotórax.
- **D):** Se trata de un niño previamente sano tras un episodio agudo presenciado.

### enarm_voltres_c088_r3 (tratamiento · facil)

**If an infant <1 year of age develops COMPLETE airway obstruction from choking (silent cough, unable to cry/breathe, cyanotic, still conscious), what is the correct AHA emergency rescue maneuver?**

- **A)** Perform standard standing Heimlich abdominal thrusts immediately.
- ✅ **B)** Alternate 5 BACK BLOWS (between the scapulae, head lower than trunk) and 5 CHEST THRUSTS (2 fingers over the lower sternum) until the object is expelled or the infant becomes unresponsive (abdominal thrusts are CONTRAINDICATED in <1 year due to high risk of liver/spleen injury; if unresponsive -> start pediatric CPR).
- **C)** Hold the infant upside down by the ankles and shake vigorously.
- **D)** Insert a blind finger sweep deeply into the hypopharynx.

**Explicación:** Algoritmo AHA de obstrucción grave de vía aérea en lactante consciente (<1 año): alternar 5 golpes interescapulares + 5 compresiones torácicas (NUNCA maniobra de Heimlich abdominal en <1 año por riesgo de ruptura hepática). En niños >=1 año y adultos conscientes -> compresiones abdominales (Heimlich).

**Descarte de distractores:**
- **A):** Las compresiones abdominales (Heimlich) están contraindicadas en menores de 1 año por el gran tamaño hepático desprotegido.
- **C):** Sacudir al lactante provoca trauma craneal severo y no desobstruye efectivamente.
- **D):** El barrido digital a ciegas está estrictamente prohibido en todas las edades (solo retirar si el objeto es claramente visible en la boca).

## 89. enarm_voltres_c089 — Medical English · Congenital Hypothyroidism & Phenylketonuria (Newborn Screening)

**Troncal:** pedi · **Idioma:** en · **GPC:** GPC SSA-135-08 Prevención, Detección y Diagnóstico de Hipotiroidismo Congénito / NOM-034-SSA2-2013 · **NOM:** NOM-034-SSA2-2013 · **Enlace Assist:** /apps/pedi/ · **Etiquetas:** gpc_nom

> A 4-week-old term infant born at home (missed newborn metabolic heel-prick screening) is brought to the clinic because of prolonged indirect hyperbilirubinemia, lethargy, poor feeding, hoarse cry, constipation, and cool mottled skin. Physical examination reveals large anterior and posterior fontanelles, coarse puffy facies, macroglossia, generalized hypotonia, and a prominent umbilical hernia. Confirmatory serum testing reveals TSH 145 mIU/L and free T4 0.3 ng/dL.

### enarm_voltres_c089_r1 (tratamiento · facil)

**What is the most common etiology of Congenital Hypothyroidism worldwide (in iodine-sufficient areas like Mexico) and the single MOST CRITICAL factor to prevent irreversible intellectual disability (cretinism)?**

- **A)** Maternal Graves disease — wait until 6 months of age to repeat TSH before treating.
- **B)** Pituitary adenoma — surgical resection.
- **C)** Start iodine drops only without thyroid hormone.
- ✅ **D)** THYROID DYSGENESIS (ectopic thyroid, aplasia, or hypoplasia, ~80–85%; ~15% dyshormonogenesis) — immediate initiation of oral LEVOTHYROXINE (10–15 mcg/kg/day) ideally within the first 2 weeks of life (NEVER delay starting levothyroxine while awaiting thyroid ultrasound or scintigraphy, because every week of delay causes irreversible IQ loss).

**Explicación:** El Hipotiroidismo Congénito es la causa prevenible MÁS FRECUENTE de discapacidad intelectual (detectado por el tamiz neonatal entre el 3er y 5o día de vida midiendo TSH en gota de sangre de talón según NOM-034). La causa #1 es disgenesia tiroidea (~85 %). Se inicia LEVOTIROXINA (10-15 mcg/kg/día) de inmediato al confirmar (nunca retrasarla por estudios de imagen).

**Descarte de distractores:**
- **A):** Esperar hasta los 6 meses garantiza discapacidad intelectual irreversible (cretinismo).
- **B):** El adenoma hipofisario no causa hipotiroidismo primario con TSH de 145 mUI/L.
- **C):** Las gotas de yodo no corrigen una disgenesia tiroidea.

### enarm_voltres_c089_r2 (diagnostico · media)

**In another infant who missed newborn screening and presents at 5 months of age with progressive developmental delay, seizures, fair skin/blonde hair (hypopigmentation compared to dark-haired parents), eczema, and a distinctive 'musty' or 'mousy' body and urine odor, what autosomal recessive metabolic disorder is present and what is its lifelong treatment?**

- **A)** Maple syrup urine disease (branched-chain ketoacid dehydrogenase deficiency — burnt-sugar odor).
- ✅ **B)** PHENYLKETONURIA (PKU) — deficiency of phenylalanine hydroxylase (inability to convert phenylalanine to tyrosine, making tyrosine an essential amino acid) -> lifelong PHENYLALANINE-RESTRICTED, TYROSINE-SUPPLEMENTED DIET (strictly avoiding high-protein foods and the artificial sweetener aspartame; also critical in pregnant women with PKU to prevent maternal PKU syndrome with fetal microcephaly and congenital heart defects).
- **C)** Classic galactosemia (GALT deficiency — E. coli neonatal sepsis, jaundice, cataracts after breast milk).
- **D)** Alkaptonuria (homogentisate oxidase deficiency — black urine on standing).

**Explicación:** Olor a 'ratón / moho' (musty odor) + hipopigmentación (falta de tirosina -> poca melanina) + eccema + retraso psicomotor = Fenilcetonuria (PKU, déficit de fenilalanina hidroxilasa o cofactor BH4). Prevenible al 100 % con tamiz neonatal y dieta baja en fenilalanina (prohibido aspartame) + suplemento de tirosina.

**Descarte de distractores:**
- **A):** La enfermedad de jarabe de arce presenta olor a azúcar quemada/jarabe de arce con cetoacidosis neonatal severa y distonía.
- **C):** La galactosemia clásica debuta en los primeros días de lactancia con ictericia colestásica, hepatomegalia, sustancias reductoras en orina, cataratas y sepsis por E. coli -> suspender leche materna y dar fórmula de soya.
- **D):** La alcaptonuria causa orina que se torna negra al exponerse al aire y ocronosis articular en adultos.

### enarm_voltres_c089_r3 (tratamiento · media)

**In a 6-day-old newborn who develops vomiting, jaundice, hepatomegaly, hypoglycemia, cataracts, positive urine reducing substances (negative glucose oxidase), and Escherichia coli neonatal sepsis shortly after initiating breast milk (Classic Galactosemia — GALT deficiency), what is the immediate life-saving dietary intervention?**

- **A)** Continue exclusive breastfeeding plus oral lactase drops.
- **B)** Switch to cow's milk-based standard infant formula.
- ✅ **C)** IMMEDIATELY STOP BREAST MILK AND ALL LACTOSE/GALACTOSE-CONTAINING FORMULAS and switch permanently to a SOY-BASED (galactose-free) FORMULA (one of the VERY FEW absolute infantile contraindications to breastfeeding).
- **D)** Administer oral levothyroxine.

**Explicación:** La Galactosemia clásica (déficit de galactosa-1-fosfato uridiltransferasa [GALT]) es la contraindicación infantil ABSOLUTA clásica de la lactancia materna (junto con el VIH materno en países como México). Suspender lactosa/galactosa y cambiar a fórmula de soya revierte la falla hepática y previene sepsis mortal por E. coli y cataratas.

**Descarte de distractores:**
- **A):** La leche materna es rica en lactosa (glucosa + galactosa) y perpetúa la toxicidad hepática y sepsis letal.
- **B):** La fórmula estándar de leche de vaca contiene lactosa/galactosa y está igualmente contraindicada.
- **D):** La levothyroxina trata hipotiroidismo congénito, no galactosemia.

## 90. enarm_voltres_c090 — Medical English · Cervical Insufficiency (Incompetencia Istmicocervical) & Cerclage

**Troncal:** gyo · **Idioma:** en · **GPC:** GPC IMSS / ACOG Practice Bulletin: Cerclage for the Management of Cervical Insufficiency · **NOM:** NOM-007-SSA2-2016 · **Enlace Assist:** /apps/gyo/ · **Etiquetas:** gpc_nom

> A 30-year-old woman (G3P0, history of two prior painless spontaneous second-trimester pregnancy losses at 19 and 20 weeks of gestation) presents at 18 weeks of her current singleton pregnancy reporting mild pelvic pressure and increased clear mucoid vaginal discharge, with NO painful uterine contractions and NO vaginal bleeding. Sterile speculum examination reveals painless cervical dilation to 3 cm with intact amniotic membranes visible/bulging slightly at the external os; fetal heart rate is 148 bpm and there are no signs of chorioamnionitis.

### enarm_voltres_c090_r1 (diagnostico · facil)

**What is the clinical diagnosis (risk factors include prior cervical conization/LEEP, Mullerian anomalies, and collagen disorders), and when should a prophylactic history-indicated cervical cerclage ideally be placed in future pregnancies?**

- **A)** Placenta previa central — cesárea a las 20 semanas.
- **B)** Active preterm labor — indomethacin for 10 weeks.
- **C)** Threatened abortion — bed rest alone at home.
- ✅ **D)** CERVICAL INSUFFICIENCY (incompetencia istmicocervical) — characterized by painless 2nd-trimester cervical dilation and membrane prolapse without labor; in women with >=1-2 classic painless 2nd-trimester losses, a prophylactic history-indicated cerclage (McDonald or Shirodkar) is placed electively at 12 to 14 weeks of gestation (and removed electively around 36 to 37 weeks to allow vaginal delivery).

**Explicación:** Dilatación cervical indolora en el 2o trimestre SIN contracciones dolorosas ni sangrado + antecedente de pérdidas indoloras en 2o trimestre definen Incompetencia Istmicocervical. El cerclaje profiláctico por historia se coloca entre las 12 y 14 SDG y se retira a las 36-37 SDG (o de inmediato si inicia trabajo de parto activo, RPM con infección/corioamnionitis o sangrado severo).

**Descarte de distractores:**
- **A):** La placenta previa produce sangrado vaginal rojo indoloro en la 2a mitad del embarazo, no dilatación cervical silenciosa con membranas protruyendo.
- **B):** La ausencia total de contracciones uterinas diferencia la incompetencia cervical del trabajo de parto pretérmino verdadero.
- **C):** El reposo absoluto en cama NO ha demostrado prevenir el parto pretérmino en insuficiencia cervical y aumenta el riesgo de trombosis venosa.

### enarm_voltres_c090_r2 (tratamiento · media)

**In an asymptomatic pregnant woman with a singleton pregnancy and NO prior history of spontaneous preterm birth, who is incidentally found on a routine 20-week anatomy ultrasound to have a short transvaginal cervical length <=20–25 mm (without cervical dilation), what is the FIRST-LINE evidence-based intervention to reduce preterm delivery?**

- ✅ **A)** Daily VAGINAL PROGESTERONE (micronized progesterone 200 mg vaginally nightly from diagnosis until 36 weeks of gestation — ACOG/SMFM first-line for asymptomatic short cervix <=20-25 mm without prior preterm birth; ultrasound-indicated cerclage is added if cervical length <25 mm AND history of prior spontaneous preterm birth <34 weeks).
- **B)** Immediate emergent cesarean section at 20 weeks.
- **C)** Strict hospital bed rest in Trendelenburg position until 38 weeks.
- **D)** Oral nifedipine maintenance therapy until 37 weeks.

**Explicación:** Algoritmo ACOG/SMFM de cuello corto (<25 mm en USG transvaginal <24 SDG): 1) SIN antecedente de parto pretérmino -> Progesterona vaginal nocturna hasta las 36 SDG; 2) CON antecedente de parto pretérmino previo <34 SDG y cérvix <25 mm -> considerar cerclaje indicado por ultrasonido (+ progesterona); 3) Dilatación indolora al examen físico <24 SDG sin infección/sangrado/labor (como nuestra viñeta) -> considerar cerclaje de rescate (exam-indicated).

**Descarte de distractores:**
- **B):** A las 20 SDG el feto es previable.
- **C):** El reposo en cama en Trendelenburg no previene el parto pretérmino y aumenta TVP/TEP.
- **D):** Los tocolíticos de mantenimiento crónico (nifedipino) no previenen el parto pretérmino.

### enarm_voltres_c090_r3 (tratamiento · media)

**Which of the following clinical findings is an ABSOLUTE CONTRAINDICATION to placing (or maintaining) a cervical cerclage?**

- **A)** Gestational age of 13 weeks with intact membranes and closed cervix.
- **B)** History of prior LEEP conization.
- ✅ **C)** Intrauterine infection (CHORIOAMNIONITIS), active preterm labor, active unexplained vaginal bleeding, premature rupture of membranes (PPROM), or fetal demise/lethal anomaly.
- **D)** Singleton fetus with normal heart rate.

**Explicación:** Nunca se coloca un cerclaje en presencia de corioamnionitis (riesgo de sepsis materna fulminante), trabajo de parto activo (riesgo de desgarro cervical), sangrado activo, RPM o anomalía fetal letal.

**Descarte de distractores:**
- **A):** Las 12-14 semanas con membranas íntegras es precisamente la ventana ideal para el cerclaje profiláctico.
- **B):** La conización previa es un factor de riesgo clásico que puede motivar vigilancia/cerclaje, no una contraindicación.
- **D):** Un feto único sano con frecuencia cardíaca normal es requisito favorable para el procedimiento.

## 91. enarm_voltres_c091 — Medical English · Blunt Thoracic Aortic Injury (Lesión Traumática de Aorta Torácica)

**Troncal:** cx · **Idioma:** en · **GPC:** Manual ATLS 10a ed. Trauma Torácico / SVS Clinical Practice Guidelines: Traumatic Thoracic Aortic Injury · **NOM:** NOM-027-SSA3-2013 · **Enlace Assist:** /apps/urg/ · **Etiquetas:** urgencias, gpc_nom

> A 36-year-old restrained driver is brought to the trauma bay after a high-speed head-on motor vehicle collision (rapid deceleration from 110 km/h). Primary survey is intact (airway patent, breath sounds equal, eFAST negative for intraperitoneal fluid). Vital signs: BP 164/96 mmHg, HR 114 bpm, SpO2 97%. Portable supine anteroposterior chest radiograph shows a widened mediastinum (>8 cm), obliteration of the aortic knob, deviation of the trachea and nasogastric tube to the right, depression of the left mainstem bronchus, a left apical pleural cap, and fractures of the 1st and 2nd ribs.

### enarm_voltres_c091_r1 (diagnostico · facil)

**What is the most likely life-threatening vascular injury, its MOST COMMON anatomic location (>80–90%), and the definitive diagnostic imaging modality in this hemodynamically stable trauma patient?**

- **A)** Superior vena cava laceration — diagnosed with plain lateral chest X-ray.
- **B)** Pulmonary artery aneurysm — diagnosed with V/Q lung scan.
- **C)** Diaphragmatic rupture — diagnosed with barium swallow.
- ✅ **D)** BLUNT THORACIC AORTIC INJURY (BTAI) — classic location: AORTIC ISTHMUS (distal to the origin of the left subclavian artery at the attachment of the ligamentum arteriosum, where the mobile aortic arch meets the fixed descending aorta during rapid deceleration) — gold-standard diagnostic study: CT ANGIOGRAPHY (CTA) OF THE CHEST (sensitivity and specificity >98%).

**Explicación:** Mecanismo de desaceleración rápida + mediastino ensanchado (>8 cm) + borramiento del botón aórtico + desviación de tráquea/SNG a la derecha + casquete apical izquierdo + fractura de 1a/2a costilla = Lesión Traumática de Aorta Torácica en el ISTMO AÓRTICO (ligamento arterioso). Estudio confirmatorio estándar de oro: Angio-TC de tórax.

**Descarte de distractores:**
- **A):** El patrón radiológico descrito corresponde clásicamente a hematoma mediastinal por ruptura contenida de aorta torácica, no vena cava.
- **B):** El gammagrama V/Q evalúa embolia pulmonar crónica/aguda, no trauma aórtico.
- **C):** La ruptura diafragmática muestra vísceras abdominales/SNG enrollada en hemitórax izquierdo.

### enarm_voltres_c091_r2 (tratamiento · media)

**Once CTA confirms a Grade III aortic pseudoaneurysm at the isthmus, what is the IMMEDIATE medical anti-impulse therapy (exact drug order and hemodynamic targets) to prevent fatal free aortic rupture prior to repair, and what is the preferred definitive repair modality?**

- **A)** Administer nitroprusside FIRST without beta-blockers to lower BP rapidly.
- **B)** Fluid bolus of 4 liters of Ringer lactate to raise systolic BP >160 mmHg.
- ✅ **C)** ANTI-IMPULSE THERAPY: start a short-acting IV BETA-BLOCKER FIRST (ESMOLOL or labetalol IV) to target HR <80–100 bpm (ideally 60–80) and SBP <100–120 mmHg (reducing shear stress dP/dt; add nicardipine ONLY AFTER heart rate is controlled to avoid reflex tachycardia); preferred definitive repair: THORACIC ENDOVASCULAR AORTIC REPAIR (TEVAR) (lower mortality and paraplegia risk than open thoracotomy).
- **D)** Immediate systemic heparinization and alteplase thrombolysis.

**Explicación:** Igual que en la disección aórtica aguda, en la lesión traumática de aorta contenida el control anti-impulso SIEMPRE inicia con un BETABLOQUEADOR IV (esmolol) ANTES de vasodilatadores (evitando taquicardia refleja que dispararía el estrés de cizallamiento dP/dt rompiendo el pseudoaneurisma). La reparación endovascular (TEVAR) es el estándar actual por menor mortalidad y menor riesgo de isquemia medular/paraplejía frente a cirugía abierta.

**Descarte de distractores:**
- **A):** Dar un vasodilatador puro (nitroprusiato/nicardipino) antes del betabloqueador provoca taquicardia refleja que aumenta el dP/dt y rompe la aorta.
- **B):** Subir la PAS >160 mmHg precipita la ruptura libre aórtica hacia cavidad pleural (exanguinación instantánea).
- **D):** La trombólisis y anticoagulación agresiva en un politraumatizado con lesión aórtica son mortales.

### enarm_voltres_c091_r3 (complicacion · media)

**Which spinal cord artery (originating typically between T9 and T12 on the left) is at risk of occlusion during extensive descending thoracic aortic repair, potentially causing Anterior Spinal Artery Syndrome (bilateral paraplegia and loss of pain/temperature below the lesion with preserved vibration/proprioception)?**

- ✅ **A)** Artery of Adamkiewicz (arteria radicularis magna — supplies the anterior two-thirds of the thoracolumbar spinal cord via the anterior spinal artery; ischemia spares the dorsal columns).
- **B)** Left internal mammary artery.
- **C)** Superior mesenteric artery.
- **D)** Right coronary artery.

**Explicación:** La arteria de Adamkiewicz (rama segmentaria aórtica, habitualmente izquierda entre T8-T12) es la principal irrigación de la arteria espinal anterior toracolumbar; su oclusión durante cirugía/TEVAR de aorta torácica descendente produce Síndrome Medular Anterior (paraplejía + pérdida de dolor/temperatura con preservación de tacto fino/vibración/propiocepción de cordones posteriores).

**Descarte de distractores:**
- **B):** La mamaria interna irriga pared torácica anterior y se usa en bypass coronario.
- **C):** La mesentérica superior irriga intestino medio (desde duodeno distal hasta 2/3 proximales de colon transverso).
- **D):** La coronaria derecha irriga ventrículo derecho y cara inferior cardíaca.

[← Volver al índice](LEEME.md)
