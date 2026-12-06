# -*- coding: utf-8 -*-
"""Unidad 3 (R2) de Ginecología y Obstetricia para Resident Study v0.7."""

UNIT_INFO = {
    "id": "u3",
    "titulo": "Hemorragia obstétrica, trastornos metabólicos y urgencias del parto",
    "anios": "R2",
}

TOPICS = [
  {
    "esquema": 1,
    "slug": "placenta-previa-desprendimiento-placenta",
    "titulo": "Hemorragia de la segunda mitad del embarazo (placenta previa y DPPNI)",
    "anio": "R2",
    "minutos": 25,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "ACOG Practice Bulletin: Management of Antepartum Stillbirth / Placenta Accreta Spectrum & Antepartum Hemorrhage", "anio": "POR PRECISAR"},
      {"nombre": "RCOG Green-top Guideline No. 27a: Placenta Praevia and Placenta Accreta", "anio": 2018},
      {"nombre": "RCOG Green-top Guideline No. 63: Antepartum Haemorrhage", "anio": 2011}
    ],
    "resumen": {
      "intro": "Todo sangrado transvaginal en la segunda mitad del embarazo (> 20–22 semanas) obliga a descartar placenta previa con ultrasonido ANTES de realizar tacto vaginal. La diferenciación clínica entre placenta previa, desprendimiento prematuro de placenta normoinserta (DPPNI / abruptio) y vasa previa define el riesgo de choque hipovolémico, coagulación intravascular diseminada y muerte fetal.",
      "secciones": [
        {
          "titulo": "Regla de oro diagnóstica y diferenciación clínica",
          "puntos": [
            "PROHIBIDO el tacto vaginal en hemorragia de la segunda mitad del embarazo hasta descartar placenta previa o vasa previa por ultrasonido abdominal/transperineal (o transvaginal suave solo por experto).",
            "Placenta previa: sangrado rojo brillante, INDOLORO, recurrente, con tono uterino normal y feto habitualmente sin sufrimiento agudo al inicio (salvo choque materno). Factores de riesgo: cesáreas previas, legrados, multiparidad y edad materna avanzada.",
            "Desprendimiento prematuro de placenta normoinserta (DPPNI): sangrado oscuro (a veces escaso u oculto), DOLOR abdominal intenso continuo, hipertonía o polisistolia uterina («útero leñoso») y desaceleraciones o muerte fetal temprana. Principales factores: preeclampsia/HTA, traumatismo abdominal, tabaquismo y consumo de cocaína."
          ]
        },
        {
          "titulo": "Espectro de placenta acreta y vasa previa",
          "puntos": [
            "En toda paciente con placenta previa y cesárea previa (riesgo exponencial con cada cesárea adicional) descartar espectro de placenta acreta mediante ultrasonido Doppler dirigido (lagunas placentarias, pérdida de zona hipoecoica retroplacentaria) +/- resonancia magnética para planear cesárea-histerectomía programada.",
            "Vasa previa: vasos fetales velamentosos sobre el orificio cervical interno; su ruptura durante amniorrexis produce hemorragia FETAL exsanguinante con bradicardia o patrón sinusoidal agudo (cesárea inmediata)."
          ]
        },
        {
          "titulo": "Estabilización materna, fibrinógeno y momento de resolución",
          "puntos": [
            "Estabilización inmediata: dos vías periféricas de grueso calibre, tipaje y cruce sanguíneo, biometría hemática, tiempos y FIBRINÓGENO sérico (en embarazo valores < 200 mg/dL predicen progresión a hemorragia obstétrica grave/CID), reanimación con cristaloides/hemoderivados y administración de inmunoglobulina anti-D si la madre es Rh negativa.",
            "DPPNI con inestabilidad materna, compromiso fetal o CID incipiente: resolución inmediata del embarazo (cesárea urgente o parto rápido si feto óbito y madre estable sin otra contraindicación), activando protocolo de transfusión masiva.",
            "Placenta previa con sangrado autolimitado y madre/feto estables antes de 34 semanas: maduración pulmonar fetal con corticoides y reposo/vigilancia; resolver por cesárea programada a las 36–37 semanas si no hay hemorragia activa."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Diagnóstico diferencial clínico de hemorragia obstétrica tardía",
        "columnas": ["Entidad", "Sangrado y dolor", "Útero y feto"],
        "filas": [
          ["Placenta previa", "Rojo brillante, indoloro", "Útero blando, no doloroso; FCF habitualmente normal al inicio"],
          ["DPPNI (Abruptio)", "Oscuro (o hematomas ocultos), dolor intenso", "Hipertonía / «útero leñoso», compromiso fetal rápido y riesgo de CID"],
          ["Vasa previa", "Súbito tras amniorrexis", "Útero blando; bradicardia o patrón sinusoidal fetal inmediato"]
        ]
      },
      "perlas": [
        "La pregunta básica en todo examen de hemorragia de tercer trimestre es el tacto vaginal: si aún no viste la inserción placentaria por ultrasonido, NO metas el dedo.",
        "En el DPPNI la gravedad clínica materna puede subestimar la pérdida real cuando queda un gran hematoma retroplacentario oculto: vigila el fibrinógeno (< 200 mg/dL = alarma).",
        "En una mujer Rh negativa con sangrado del 2.º o 3.er trimestre nunca olvides verificar si requiere inmunoglobulina anti-D."
      ],
      "banderas_rojas": [
        "Realizar tacto vaginal antes de localizar la placenta por ecografía: puede desencadenar hemorragia masiva mortal.",
        "Hipertonía uterina con fibrinógeno descendiendo (< 200 mg/dL): coagulación intravascular diseminada por DPPNI grave.",
        "Placenta previa sobre cicatriz de cesárea previa: altísimo riesgo de acretismo placentario (requiere equipo multidisciplinario y reserva sanguínea)."
      ]
    },
    "novedades": [
      {"anio": 2018, "texto": "RCOG Green-top Guideline No. 27a recomendó programar cesárea en placenta previa no complicada entre 36+0 y 37+0 semanas (y 34+0–35+6 si hay sospecha de acretismo)."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir GyO Assist", "href": "../gyo/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Contraindicación absoluta al explorar inicialmente una hemorragia > 20 semanas", "r": "Tacto vaginal digital antes de descartar placenta previa mediante ecografía."},
      {"id": "t2", "f": "Características clínicas típicas de la placenta previa vs DPPNI", "r": "Placenta previa: rojo rutilante e INDOLORO con útero blando. DPPNI: dolor continuo intenso, útero hipertónico («leñoso») y sufrimiento fetal temprano."},
      {"id": "t3", "f": "Nivel umbral crítico de fibrinógeno plasmático en embarazo con DPPNI", "r": "< 200 mg/dL (< 2 g/L); el embarazo normal tiene fibrinógeno alto (400–600 mg/dL), así que valores «normales» de no embarazada ya indican consumo."},
      {"id": "t4", "f": "Factor de riesgo más fuertemente asociado a espectro de placenta acreta", "r": "Placenta previa implantada sobre cicatriz de cesárea previa (el riesgo aumenta drásticamente con el número de cesáreas)."},
      {"id": "t5", "f": "Factor hipertensivo clásico más asociado a DPPNI", "r": "Preeclampsia / hipertensión arterial crónica descompensada (además de trauma abdominal y cocaína)."},
      {"id": "t6", "f": "¿Por qué la vasa previa es letal en pocos minutos tras ruptura de membranas?", "r": "La sangre perdida proviene de la circulación FETAL (volemia total ~80–100 mL/kg) provocando exsanguinación y muerte fetal rápida."},
      {"id": "t7", "f": "Prueba de laboratorio clásica para confirmar sangrado de origen fetal en sospecha de vasa previa (cuando da tiempo)", "r": "Prueba de Apt (resistencia de hemoglobina fetal a desnaturalización alcalina); en urgencia clínica con bradicardia, jamás retrasar la cesárea."},
      {"id": "t8", "f": "¿Qué es el útero de Couvelaire en DPPNI?", "r": "Infiltración hemorrágica extensa del miometrio y serosa por hematoma retroplacentario; aumenta el riesgo de atonía posparto (pero no siempre obliga a histerectomía si contrae)."},
      {"id": "t9", "f": "Medida inmunoprofiláctica en gestante Rh negativa con hemorragia anteparto", "r": "Aplicar inmunoglobulina anti-D (confirmando Coombs indirecto negativo)."},
      {"id": "t10", "f": "Edad gestacional habitual para cesárea electiva en placenta previa no complicada estable", "r": "36+0 a 37+0 semanas (RCOG 27a / ACOG)."},
      {"id": "t11", "f": "Tocolíticos en desprendimiento prematuro de placenta normoinserta con sangrado activo", "r": "Contraindicados en general ante DPPNI franco (especialmente en compromiso materno o fetal) por riesgo de enmascarar y empeorar hemorragia."},
      {"id": "t12", "f": "Definición de placenta previa vs placenta de inserción baja (RCOG 2018)", "r": "Placenta previa: cubre total o parcialmente el orificio cervical interno; inserción baja: borde placentario a < 20 mm del OCI sin cubrirlo."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Gestante de 33 semanas sin control ecográfico reciente acude con sangrado vaginal rojo brillante de 200 mL sin dolor abdominal ni contracciones; PA 112/70 mmHg, FC 92 lpm, FCF 144 lpm.",
        "pregunta": "¿Qué procedimiento debe evitarse estrictamente en la valoración inicial?",
        "opciones": [
          {"t": "Tacto vaginal bimanual antes de confirmar localización placentaria por ecografía.", "ok": True, "e": "Correcto: movilizar una placenta previa desencadena hemorragia catastrófica."},
          {"t": "Canalizar dos vías periféricas y cruzar paquetes globulares.", "ok": False, "e": "Es una medida de seguridad esencial."},
          {"t": "Realizar ultrasonido abdominal para localizar la placenta.", "ok": False, "e": "Es el primer estudio diagnóstico indicado."},
          {"t": "Aplicar esquema de maduración pulmonar si persiste estable sin resolver aún.", "ok": False, "e": "Indicado entre 24 y 34 semanas cuando se logra estabilizar."}
        ]
      },
      {
        "id": "p2",
        "caso": "Mujer de 36 semanas con preeclampsia acude por dolor abdominal súbito intenso, útero doloroso e hipertónico persistente, escaso sangrado vaginal oscuro, PA 84/52 mmHg y bradicardia fetal sostenida de 80 lpm.",
        "pregunta": "¿Cuál es el diagnóstico y conducta inmediata?",
        "opciones": [
          {"t": "Desprendimiento prematuro de placenta normoinserta (DPPNI); reanimación + activación de hemoderivados + cesárea de emergencia.", "ok": True, "e": "Correcto: hipertonía uterina con choque materno y compromiso fetal agudo exigen extracción urgente y vigilancia de CID."},
          {"t": "Placenta previa benigna; reposo absoluto e indometacina.", "ok": False, "e": "La hipertonía y bradicardia señalan DPPNI grave, no placenta previa indolora."},
          {"t": "Trabajo de parto normal; conducir con oxitocina y revalorar en 4 horas.", "ok": False, "e": "Demorar 4 h resulta en muerte fetal y CID materna grave."},
          {"t": "Tocolisis agresiva con nifedipino oral.", "ok": False, "e": "Contraindicada ante sufrimiento fetal y DPPNI inestable."}
        ]
      },
      {
        "id": "p3",
        "caso": "En una paciente con DPPNI moderado a grave, llegan resultados de laboratorio: Hb 8.9 g/dL, plaquetas 95,000/µL, TP prolongado y fibrinógeno de 145 mg/dL.",
        "pregunta": "¿Qué indica este valor de fibrinógeno en la gestante?",
        "opciones": [
          {"t": "Coagulopatía por consumo grave en curso (< 200 mg/dL es predictor de hemorragia masiva y requiere reposición temprana con crioprecipitados o concentrado de fibrinógeno).", "ok": True, "e": "Correcto: en embarazo el fibrinógeno normal es 400–600 mg/dL; caer bajo 200 mg/dL exige corrección activa."},
          {"t": "Valor completamente normal sin significado clínico porque es menor de 400 mg/dL.", "ok": False, "e": "Justo lo contrario: es un descenso crítico en gestantes."},
          {"t": "Diagnóstico de trombofilia hereditaria benigna.", "ok": False, "e": "Indica consumo por tromboplastina tisular liberada en DPPNI."},
          {"t": "Contraindica cualquier transfusión sanguínea.", "ok": False, "e": "Al contrario, exige hemoderivados y fibrinógeno."}
        ]
      },
      {
        "id": "p4",
        "caso": "Gestante de 35 años con antecedente de dos cesáreas previas tiene diagnóstico ecográfico a las 28 semanas de placenta previa total implantada en cara anterior sobre la cicatriz uterina.",
        "pregunta": "¿Qué complicación grave debe investigarse activamente para planear el parto?",
        "opciones": [
          {"t": "Espectro de placenta acreta (acretismo/percretismo), solicitando ecografía Doppler especializada +/- resonancia y planeando cesárea en centro con banco de sangre y equipo quirúrgico multidisciplinario.", "ok": True, "e": "Correcto: placenta previa + cesáreas previas conlleva altísimo riesgo de invasión miometrial y hemorragia exsanguinante al intentar alumbramiento."},
          {"t": "Parto vaginal espontáneo tras maduración con prostaglandinas.", "ok": False, "e": "Imposible y letal con placenta previa oclusiva total."},
          {"t": "Desprendimiento mecánico manual forzado de la placenta apenas nazca el bebé sin equipo de histerectomía.", "ok": False, "e": "Forzar el desprendimiento de una placenta acreta causa hemorragia masiva incontrolable."},
          {"t": "Esperar hasta las 41 semanas para inicio espontáneo de trabajo de parto.", "ok": False, "e": "Se programa antes (34–35+6 semanas si sospecha acretismo) para evitar inicio espontáneo no controlado."}
        ]
      },
      {
        "id": "p5",
        "caso": "Durante inducción de trabajo de parto, justo al romperse espontáneamente las membranas amnióticas aparece sangrado rojo fresco seguido en 2 minutos de bradicardia fetal súbita grave (60 lpm) con útero blando e indoloro.",
        "pregunta": "¿Qué emergencia obstétrica explica este cuadro?",
        "opciones": [
          {"t": "Ruptura de vasa previa; requiere cesárea inmediata de extrema urgencia (categoría 1) y reanimación neonatal eventual con volumen.", "ok": True, "e": "Correcto: hemorragia fetal tras amniorrexis con bradicardia aguda y útero sin hipertonía."},
          {"t": "DPPNI crónico de días de evolución.", "ok": False, "e": "El útero está blando y se desencadenó exactamente al romper membranas."},
          {"t": "Pólipo endocervical.", "ok": False, "e": "No produce bradicardia fetal fulminante."},
          {"t": "Expulsión fisiológica del tapón mucoso.", "ok": False, "e": "El tapón mucoso no genera sufrimiento fetal agudo."}
        ]
      },
      {
        "id": "p6",
        "caso": "¿Qué hallazgo en la cesárea por DPPNI recibe el nombre de útero de Couvelaire?",
        "pregunta": "Seleccione la respuesta correcta:",
        "opciones": [
          {"t": "Equimosis e infiltración hemática difusa del miometrio que adquiere aspecto violáceo tras extravasación del hematoma retroplacentario.", "ok": True, "e": "Correcto: suele responder a uterotónicos y suturas hemostáticas; solo requiere histerectomía si persiste atonía refractaria."},
          {"t": "Placenta bipartita no adherida.", "ok": False, "e": "Es una variante anatómica benigna."},
          {"t": "Perforación uterina por legrado previo.", "ok": False, "e": "Es otra entidad."},
          {"t": "Inversión uterina puerperal.", "ok": False, "e": "Protrusión del fondo por el cérvix."}
        ]
      },
      {
        "id": "p7",
        "caso": "Paciente con 30 semanas de gestación presenta un episodio leve autolimitado de sangrado por placenta previa marginal; madre estable, hemoglobina 11.4 g/dL, sin contracciones ni compromiso fetal.",
        "pregunta": "¿Qué intervención antenatal mejora el pronóstico neonatal si ocurre recurrencia temprana?",
        "opciones": [
          {"t": "Esquema de maduración pulmonar fetal con betametasona (o dexametasona) y vigilancia estrecha.", "ok": True, "e": "Correcto: entre 24 y 34 semanas reduce morbilidad respiratoria neonatal ante probable cesárea adelantada."},
          {"t": "Administración inmediata de misoprostol vaginal.", "ok": False, "e": "Prohibido en placenta previa."},
          {"t": "Cerclaje cervical de urgencia.", "ok": False, "e": "No es indicación de placenta previa."},
          {"t": "Operar cesárea ese mismo día pese a estabilidad y 30 semanas.", "ok": False, "e": "Si el sangrado cede y madre y feto están estables, el manejo expectante gana madurez fetal."}
        ]
      },
      {
        "id": "p8",
        "caso": "Mujer Rh negativa no sensibilizada presenta sangrado leve en semana 29 por placenta de inserción baja.",
        "pregunta": "¿Qué medida inmunológica corresponde?",
        "opciones": [
          {"t": "Administrar inmunoglobulina anti-D para prevenir aloinmunización materna.", "ok": True, "e": "Correcto: cualquier episodio de hemorragia anteparto en mujer Rh negativa requiere profilaxis anti-D."},
          {"t": "Omitir anti-D hasta que nazca el bebé.", "ok": False, "e": "El paso transplacentario de eritrocitos fetales puede sensibilizarla semanas antes del parto."},
          {"t": "Dar hierro IV en sustitución de anti-D.", "ok": False, "e": "El hierro no previene isoinmunización Rh."},
          {"t": "Indicar cesárea de urgencia solo por ser Rh negativa.", "ok": False, "e": "El grupo Rh por sí solo no indica interrupción urgente si madre y feto están estables."}
        ]
      }
    ],
    "caso": {
      "titulo": "Sangrado de tercer trimestre y decisión diagnóstica segura",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Gestante de 34+2 semanas con antecedente de una cesárea previa acude por sangrado vaginal rojo brillante de ~150 mL iniciado en reposo hace 1 hora, sin dolor abdominal ni contracciones. PA 110/68 mmHg, FC 94 lpm, útero blando, FCF 142 lpm.",
          "opciones": [
            {"t": "Omitir tacto vaginal, canalizar dos vías gruesas, solicitar BH/tiempos/fibrinógeno/cruce, aplicar monitoreo fetal continuo y realizar ultrasonido obstétrico en sala para ubicar la placenta.", "ir": "n2", "ok": True, "fb": "Correcto: protege a la madre evitando disrupción digital de la placenta y prepara hemoderivados."},
            {"t": "Realizar tacto vaginal inmediato para evaluar borramiento y dilatación antes de pedir ultrasonido.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: tocar el cérvix en una probable placenta previa puede abrir senos placentarios causando hemorragia torrencial."}
          ]
        },
        "e1": {
          "texto": "Durante la preparación con guantes estériles para el tacto, un adscrito detiene la exploración advirtiendo la cesárea previa y el sangrado indoloro antes de contactar el cuello.",
          "opciones": [
            {"t": "Corregir de inmediato: abandonar todo tacto vaginal, tomar ultrasonido transabdominal/transperineal en cama y preparar vías y cruce.", "ir": "n2", "ok": False, "fb": "Se evita la hemorragia iatrogénica, sin sumar acierto por la omisión inicial de la regla básica."},
            {"t": "Completar el tacto vaginal rápidamente de todas maneras.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Desencadena hemorragia catastrófica que lleva a choque hipovolémico agudo."}
          ]
        },
        "n2": {
          "texto": "El ultrasonido demuestra placenta previa oclusiva total en cara posterior sin signos de acretismo; el sangrado disminuyó a escaso manchado, Hb 10.8 g/dL, fibrinógeno 420 mg/dL, FCF reactiva sin desaceleraciones. Edad gestacional 34+2 semanas.",
          "opciones": [
            {"t": "Hospitalizar para vigilancia materna/fetal, aplicar esquema de maduración pulmonar (si no recibido) y profilaxis anti-D si es Rh negativa, planeando manejo expectante mientras siga estable.", "ir": "n3", "ok": True, "fb": "Correcto: madre estable con sangrado detenido permite madurez fetal hasta 36–37 semanas si no recurre."},
            {"t": "Inducir parto vaginal inmediato con oxitocina y misoprostol.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "La placenta previa oclusiva total imposibilita el parto vaginal y provoca hemorragia letal al dilatar."}
          ]
        },
        "n3": {
          "texto": "A las 36+3 semanas permanece hospitalizada y presenta nuevo episodio moderado de sangrado activo sin respuesta al reposo, con hemoderivados ya cruzados.",
          "opciones": [
            {"t": "Realizar cesárea programada/urgente oportuna bajo protocolo institucional con disponibilidad de uterotónicos y hemoderivados.", "ir": "fin_ok", "ok": True, "fb": "Correcto: interrupción segura antes de que aparezca choque hipovolémico."},
            {"t": "Esperar 2 semanas más sangrando activamente para llegar exactamente a 38 semanas.", "ir": "fin_mal", "ok": False, "fb": "El sangrado persistente compromete hemodinamia materna y oxigenación fetal."}
          ]
        },
        "fin_ok": {"texto": "Binomio madre-hijo en excelentes condiciones sin hemorragia masiva. Enseñanza: nunca realizar tacto vaginal antes de ubicar placenta en hemorragia tardía, estudiar acretismo en cesárea previa y vigilar fibrinógeno.", "fin": True},
        "fin_mal": {"texto": "Hemorragia obstétrica masiva con choque hipovolémico. Enseñanza: respetar la regla de cero tactos sin ecografía y la vía de resolución segura en placenta previa total.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "diabetes-gestacional-control-obstetrico",
    "titulo": "Diabetes gestacional y manejo obstétrico",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "ADA Standards of Care in Diabetes: Management of Diabetes in Pregnancy", "anio": 2024},
      {"nombre": "ACOG Practice Bulletin No. 190: Gestational Diabetes Mellitus", "anio": 2018},
      {"nombre": "Guía de Práctica Clínica IMSS sobre diagnóstico y tratamiento de la diabetes en el embarazo", "anio": "POR PRECISAR"}
    ],
    "resumen": {
      "intro": "La diabetes gestacional es la intolerancia a los carbohidratos diagnosticada durante el embarazo (habitualmente entre semanas 24 y 28) sin criterios previos de diabetes preexistente. Su control estricto con terapia nutricional, automonitoreo e insulina (cuando no se alcanzan metas) previene macrosomía, distocia de hombros, preeclampsia e hipoglucemia neonatal.",
      "secciones": [
        {
          "titulo": "Tamizaje temprano vs semanas 24–28 (criterios IADPSG / Carpenter-Coustan)",
          "puntos": [
            "En la primera visita prenatal identificar factores de riesgo alto (obesidad, DM2 previa en familiar 1.er grado, antecedente de DMG o feto macrosómico) para descartar diabetes preexistente no diagnosticada (glucosa ayuno >= 126 mg/dL o HbA1c >= 6.5 % = diabetes manifiesta, no simple DMG).",
            "Entre semanas 24 y 28 existen dos estrategias avaladas por ADA/ACOG: 1) Un paso (CTOG 75 g en ayuno: >= 92 basal, >= 180 a 1 h, >= 153 mg/dL a 2 h — basta 1 valor alterado); 2) Dos pasos (carga 50 g sin ayuno: si 1 h >= 130–140 mg/dL, pasar a CTOG 100 g con criterios de Carpenter-Coustan: ayuno >= 95, 1 h >= 180, 2 h >= 155, 3 h >= 140 mg/dL — requiere >= 2 valores alterados).",
            "Recordar que 1 valor alterado en 75 g confirma diabetes gestacional; no esperar a tener 2 valores alterados cuando se usa la estrategia de un paso."
          ]
        },
        {
          "titulo": "Metas glucémicas y tratamiento (dieta, ejercicio e insulina)",
          "puntos": [
            "Primera línea obligatoria durante 1–2 semanas (o todo el embarazo si se controlan metas): plan médico nutricional personalizado y actividad física moderada segura + automonitoreo capilar.",
            "Metas estrictas en embarazo (ADA/ACOG): ayuno < 95 mg/dL (< 5.3 mmol/L); 1 hora posprandial < 140 mg/dL O 2 horas posprandial < 120 mg/dL.",
            "Si tras 1–2 semanas de estilo de vida persisten valores arriba de meta (ej. > 20–30 % de tomas), la INSULINA es el fármaco de primera línea (no atraviesa la placenta; esquema NPH o detemir/rápida ajustado por peso y trimestre; ajuste individual POR PRECISAR). Metformina y glibenclamida cruzan la placenta y se reservan como segunda línea/alternativa informada cuando insulina no es factible (ADA 2024)."
          ]
        },
        {
          "titulo": "Resolución obstétrica y reclasificación posparto",
          "puntos": [
            "DMG bien controlada solo con dieta (clase A1): puede continuarse hasta 39–40+6 semanas sin inducción temprana obligatoria (vigilancia fetal si pasa 40 semanas).",
            "DMG que requiere insulina o mal controlada (clase A2): planear nacimiento entre 39+0 y 39+6 semanas (o 37–38+6 si mal control crónico o vasculopatía).",
            "Cuando el peso fetal estimado sea >= 4,500 g en gestante diabética, ofrecer cesárea electiva para prevenir lesión del plexo braquial y distocia de hombros (ACOG 190). En el posparto suspender insulina de DMG y realizar CTOG de 75 g a las 4–12 semanas para reclasificación."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Metas glucémicas y umbral de resolución en Diabetes Gestacional (ADA / ACOG)",
        "columnas": ["Parámetro", "Valor objetivo o corte", "Conducta asociada"],
        "filas": [
          ["Ayuno / 1 h posprandial / 2 h posprandial", "< 95 / < 140 / < 120 mg/dL", "Si falla dieta 1–2 semanas -> iniciar insulina"],
          ["CTOG 75 g (24–28 sem, 1 paso)", "Ayuno >=92 · 1h >=180 · 2h >=153", ">= 1 valor igual o superior diagnostica DMG"],
          ["Peso fetal estimado >= 4,500 g", ">= 4,500 g en madre diabética", "Ofrecer cesárea programada para prevenir distocia de hombros"]
        ]
      },
      "perlas": [
        "En DMG con metas incumplidas, la insulina es primera línea sobre metformina según ADA 2024 y ACOG porque no cruza la barrera placentaria.",
        "Las concentraciones de HbA1c tienden a subestimar la hiperglucemia posprandial en el embarazo por mayor recambio eritrocitario; el automonitoreo capilar en ayuno y posprandial guía el tratamiento.",
        "Toda mujer con DMG tiene riesgo acumulado alto de desarrollar DM2 en 5–10 años: la CTOG 75 g a las 4–12 semanas posparto (no solo HbA1c) es indispensable."
      ],
      "banderas_rojas": [
        "Glucosa en ayuno >= 126 mg/dL en primer trimestre: sugiere diabetes preexistente no diagnosticada (mayor riesgo de malformaciones congénitas y preeclampsia).",
        "Cetosis o cetoacidosis diabética en embarazo (ocurre con glucemias más bajas que fuera del embarazo, incluso < 200–250 mg/dL).",
        "Macrosomía fetal progresiva >= 4,500 g con intento de parto instrumental difícil: alto riesgo de distocia de hombros grave."
      ]
    },
    "novedades": [
      {"anio": 2024, "texto": "ADA Standards of Care 2024 reitera la insulina como agente farmacológico preferido para diabetes gestacional y desalienta metformina de rutina en preeclampsia/hipertensión o restricción de crecimiento fetal."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir GyO Assist", "href": "../gyo/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Metas capilares estándar en diabetes gestacional (ADA / ACOG)", "r": "Ayuno < 95 mg/dL; 1 hora posprandial < 140 mg/dL o 2 horas posprandial < 120 mg/dL."},
      {"id": "t2", "f": "Umbrales de diagnóstico de DMG con curva de 75 g en 1 paso (IADPSG/ADA)", "r": "Al menos 1 valor igual o mayor: Basal >= 92 mg/dL, 1 hora >= 180 mg/dL o 2 horas >= 153 mg/dL."},
      {"id": "t3", "f": "Fármaco de primera línea cuando falla la terapia nutricional en DMG", "r": "Insulina (NPH/rápida o análogos seguros), porque no atraviesa la placenta (ADA 2024 / ACOG)."},
      {"id": "t4", "f": "Peso fetal estimado a partir del cual ACOG recomienda ofrecer cesárea programada en madre diabética", "r": ">= 4,500 gramos (vs >= 5,000 g en gestante no diabética) para evitar distocia de hombros y lesión del plexo braquial."},
      {"id": "t5", "f": "Estudio obligatorio de reclasificación posparto y cuándo se realiza", "r": "Curva de tolerancia oral a la glucosa (CTOG) de 75 g a las 4–12 semanas posparto (usando criterios estándar de adulto no gestante)."},
      {"id": "t6", "f": "¿Qué indica una glucemia de ayuno >= 126 mg/dL o HbA1c >= 6.5 % en semana 9?", "r": "Diabetes preexistente (tipo 2/tipo 1 no diagnosticada antes de embarazarse), con necesidad de tamizaje de retina, función renal y ecocardiograma fetal."},
      {"id": "t7", "f": "Por qué se evita confiar solo en la HbA1c para ajustar tratamiento en DMG", "r": "Por aumento del recambio de glóbulos rojos en el embarazo (baja falsamente la HbA1c) y menor reflejo de picos posprandiales rápidos."},
      {"id": "t8", "f": "Complicación metabólica neonatal más frecuente al nacer un hijo de madre diabética mal controlada", "r": "Hipoglucemia neonatal transitoria por hiperinsulinismo fetal reactivo al cortarse el aporte materno de glucosa."},
      {"id": "t9", "f": "Momento recomendado de término en DMG controlada únicamente con dieta (A1GDM)", "r": "Manejo expectante hasta las 39+0 a 40+6 semanas (evitar inducción rutinaria antes de 39 semanas)."},
      {"id": "t10", "f": "Momento recomendado de resolución en DMG controlada con fármacos/insulina (A2GDM)", "r": "Entre las 39+0 y 39+6 semanas si está bien controlada (antes si descontrol grave o complicaciones)."},
      {"id": "t11", "f": "¿Qué anomalías congénitas se asocian característicamente con hiperglucemia pregestacional en primer trimestre?", "r": "Cardiopatías congénitas (p. ej. transposición, CIV), defectos del tubo neural y síndrome de regresión caudal."},
      {"id": "t12", "f": "Contraindicaciones relativas para continuar metformina si se usó en DMG", "r": "Hipertensión/preeclampsia, sospecha de restricción del crecimiento fetal o insuficiencia renal."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Mujer de 29 años en semana 26+3 se realiza curva de tolerancia oral a la glucosa con 75 g en un paso: basal 94 mg/dL, 1 hora 172 mg/dL, 2 horas 148 mg/dL.",
        "pregunta": "¿Cómo se interpreta el resultado?",
        "opciones": [
          {"t": "Normal; repetir en semana 36.", "ok": False, "e": "En el esquema de 75 g basta UN solo valor >= umbral (basal >= 92)."},
          {"t": "Diagnóstico de diabetes gestacional porque la glucemia en ayuno es >= 92 mg/dL.", "ok": True, "e": "Correcto: los criterios IADPSG (75 g) diagnostican DMG con >= 1 valor alterado (92 / 180 / 153)."},
          {"t": "Requiere otra carga de 100 g para confirmar porque solo salió 1 cifra alta.", "ok": False, "e": "La estrategia de un paso ya es definitiva con 75 g."},
          {"t": "Diabetes tipo 1 manifiesta.", "ok": False, "e": "El umbral de diabetes manifiesta en ayuno es >= 126 mg/dL."}
        ]
      },
      {
        "id": "p2",
        "caso": "Gestante con DMG diagnosticada hace 2 semanas mantuvo dieta y ejercicio estrictos. Su bitácora reporta ayunos entre 102 y 114 mg/dL y glucemias posprandiales a la hora de 154–168 mg/dL en más del 50 % de mediciones.",
        "pregunta": "¿Cuál es la conducta farmacológica de primera elección?",
        "opciones": [
          {"t": "Iniciar esquema de insulina (por no cruzar placenta) y mantener automonitoreo estrecho para metas (< 95 ayuno, < 140 1 h).", "ok": True, "e": "Correcto: ADA y ACOG recomiendan insulina como primera línea cuando fracasa dieta y ejercicio."},
          {"t": "Continuar 8 semanas más solo con dieta sin fármacos.", "ok": False, "e": "Mantiene exposición fetal sostenida a hiperglucemia e hiperinsulinismo."},
          {"t": "Iniciar sitagliptina + empagliflozina orales.", "ok": False, "e": "Inhibidores DPP-4 y SGLT2 no están aprobados ni seguros en embarazo."},
          {"t": "Administrar restricción calórica extrema (< 800 kcal/día) para provocar cetosis.", "ok": False, "e": "La cetonemia materna prolongada se asocia a desenlaces adversos fetales."}
        ]
      },
      {
        "id": "p3",
        "caso": "Paciente con DMG bien controlada con insulina llega a las 38+4 semanas; peso fetal estimado por ultrasonido es de 4,680 g y circunferencia abdominal fetal en percentil 98.",
        "pregunta": "¿Qué vía de nacimiento recomienda ofrecer ACOG Practice Bulletin 190?",
        "opciones": [
          {"t": "Cesárea electiva programada a término, explicando reducción del riesgo de distocia de hombros y lesión del plexo braquial.", "ok": True, "e": "Correcto: en gestante diabética el corte sugerido para ofrecer cesárea por macrosomía es >= 4,500 g."},
          {"t": "Prueba de trabajo de parto con fórceps alto programado.", "ok": False, "e": "Alto riesgo de distocia de hombros severa."},
          {"t": "Esperar parto espontáneo hasta las 42 semanas.", "ok": False, "e": "Aumenta aún más el peso fetal y riesgo de óbito."},
          {"t": "Inducción inmediata con dosis doble de oxitocina a las 35 semanas.", "ok": False, "e": "Prematurez innecesaria."}
        ]
      },
      {
        "id": "p4",
        "caso": "En una gestante con diabetes gestacional bajo automonitoreo capilar.",
        "pregunta": "¿Cuál meta posprandial a las 2 horas indica adecuado control?",
        "opciones": [
          {"t": "Menor de 120 mg/dL (< 140 mg/dL si se mide a la 1 hora).", "ok": True, "e": "Correcto: metas estrictas ADA/ACOG para evitar macrosomía."},
          {"t": "Menor de 180 mg/dL a las 2 horas.", "ok": False, "e": "Ese valor corresponde a adulto no embarazado; en gestación produce macrosomía."},
          {"t": "Menor de 160 mg/dL en ayuno.", "ok": False, "e": "En ayuno la meta es < 95 mg/dL."},
          {"t": "Entre 130 y 150 mg/dL a las 2 horas.", "ok": False, "e": "Por arriba del umbral gestacional."}
        ]
      },
      {
        "id": "p5",
        "caso": "Mujer con DMG controlada con 22 UI/día de insulina dio a luz hace 2 días a un recién nacido sano de 3,450 g. Sus glucemias en puerperio inmediato sin insulina han sido 86 y 92 mg/dL.",
        "pregunta": "¿Qué estudio y en qué momento debe indicarse antes de darle seguimiento anual?",
        "opciones": [
          {"t": "Curva de tolerancia oral a la glucosa con 75 g entre las 4 y 12 semanas posparto para reclasificar tolerancia a la glucosa.", "ok": True, "e": "Correcto: la resistencia placentaria desaparece al alumbrar, pero muchas mujeres persisten con prediabetes o DM2."},
          {"t": "Continuar las 22 UI de insulina de forma indefinida sin volver a medir glucosa.", "ok": False, "e": "Provoca hipoglucemias graves posparto."},
          {"t": "Solo repetir HbA1c dentro de 5 años.", "ok": False, "e": "Las guías indican tamizaje formal a las 4–12 semanas posparto y luego cada 1–3 años."},
          {"t": "Curva de 50 g sin ayuno al año.", "ok": False, "e": "El estudio posparto estándar es la CTOG de 75 g (basal y 2 h)."}
        ]
      },
      {
        "id": "p6",
        "caso": "Al nacer el hijo de una mujer con DMG mal controlada en las últimas semanas, ¿qué vigilancia es prioritaria en las primeras horas del recién nacido?",
        "pregunta": "Seleccione la opción correcta:",
        "opciones": [
          {"t": "Monitorizar glucemias seriadas y asegurar alimentación temprana por alto riesgo de hipoglucemia neonatal transitoria por hiperinsulinismo fetal.", "ok": True, "e": "Correcto: el páncreas fetal hipertrofiado sigue secretando insulina alta tras cortarse el cordón umbilical."},
          {"t": "Administrar insulina subcutánea preventiva al recién nacido.", "ok": False, "e": "Causaría hipoglucemia neonatal letal."},
          {"t": "Dejar al recién nacido en ayuno absoluto por 12 horas.", "ok": False, "e": "Precipitaría hipoglucemia grave."},
          {"t": "No medir glucemia salvo que el peso sea < 2,000 g.", "ok": False, "e": "Los macrosómicos de madre diabética tienen altísimo riesgo de hipoglucemia."}
        ]
      },
      {
        "id": "p7",
        "caso": "Embarazada de 10 semanas sin antecedente conocido de diabetes acude por primera vez; pesa 96 kg (IMC 36) y tiene glucosa sérica en ayuno de 134 mg/dL confirmada en segunda toma.",
        "pregunta": "¿Cuál es la interpretación correcta?",
        "opciones": [
          {"t": "Diabetes preexistente manifiesta detectada en el embarazo (no simple DMG); requiere evaluación de órgano blanco, metas estrictas desde primer trimestre y seguimiento de alto riesgo.", "ok": True, "e": "Correcto: glucosa en ayuno >= 126 mg/dL antes de semana 24 diagnostica diabetes manifiesta."},
          {"t": "Resultado normal hasta esperar semana 24–28.", "ok": False, "e": "Requiere manejo inmediato desde primer trimestre para reducir embriopatía diabética."},
          {"t": "Glucosa aislada fisiológica del primer trimestre.", "ok": False, "e": "La glucemia normal en ayuno en embarazo incluso tiende a ser más baja (~70–85 mg/dL)."},
          {"t": "Solo repetir CTOG en semana 32.", "ok": False, "e": "La hiperglucemia >= 126 mg/dL confirma el diagnóstico; no necesita curva."}
        ]
      },
      {
        "id": "p8",
        "caso": "Respecto a medicamentos hipoglucemiantes durante el embarazo en paciente con DMG e hipertensión gestacional incipiente más peso fetal en percentil 8 (riesgo de restricción).",
        "pregunta": "¿Por qué debe evitarse metformina en este escenario según ADA 2024?",
        "opciones": [
          {"t": "Porque la metformina cruza la placenta y las guías ADA 2024 evitan su uso ante hipertensión/preeclampsia o riesgo de restricción de crecimiento fetal, prefiriendo insulina.", "ok": True, "e": "Correcto: varios estudios mostraron mayor proporción de fetos pequeños para edad gestacional con metformina en esos contextos."},
          {"t": "Porque la metformina es un teratógeno absoluto mayor del tubo neural.", "ok": False, "e": "No es un teratógeno estructural mayor clásico, sino una reserva por paso placentario y RCF/preeclampsia."},
          {"t": "Porque eleva la presión arterial a > 200 mmHg.", "ok": False, "e": "No produce crisis hipertensiva directa."},
          {"t": "Porque solo se excreta por bilis.", "ok": False, "e": "Se excreta sin metabolizar por riñón."}
        ]
      }
    ],
    "caso": {
      "titulo": "Control y momento de resolución en diabetes gestacional",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Mujer de 31 años en semana 26+2 con IMC 31 acude con CTOG de 75 g: basal 98 mg/dL, 1 hora 192 mg/dL y 2 horas 161 mg/dL. Sin hipertensión previa.",
          "opciones": [
            {"t": "Establecer diagnóstico de diabetes gestacional, indicar plan médico nutricional + ejercicio moderado + bitácora de automonitoreo capilar (ayuno < 95, 1 h < 140 mg/dL) y revalorar en 1–2 semanas.", "ir": "n2", "ok": True, "fb": "Correcto: cumple criterios de un paso (tres valores altos); el manejo inicial higiénico-dietético logra control en > 70 % de los casos."},
            {"t": "Repetir la curva en semana 34 porque tiene menos de 40 años.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error: los tres valores superan el corte IADPSG; retrasar manejo 8 semanas expone al feto a hiperglucemia."}
          ]
        },
        "e1": {
          "texto": "A las 32 semanas vuelve sin haber llevado dieta ni monitoreo; el ultrasonido muestra feto con peso estimado en percentil 96, polihidramnios leve y glucosa en ayuno casual de 122 mg/dL.",
          "opciones": [
            {"t": "Corregir de inmediato: iniciar automonitoreo estricto + terapia nutricional e insulina ajustada para alcanzar metas sin demora.", "ir": "n2", "ok": False, "fb": "Retoma el control tarde, por lo que no se contabiliza como acierto inicial aunque frena el deterioro."},
            {"t": "Programar cesárea ese mismo día a las 32 semanas únicamente por la glucosa de 122 mg/dL.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Interrupción prematura injustificada con alta morbilidad respiratoria neonatal."}
          ]
        },
        "n2": {
          "texto": "Tras dos semanas de dieta estricta, registra persistentemente ayunos de 105–116 mg/dL y posprandiales a 1 h de 155–170 mg/dL. Sin hipertensión ni restricción de crecimiento.",
          "opciones": [
            {"t": "Iniciar insulina subcutánea (NPH y/o rápida según perfil horario de elevación) buscando metas < 95 ayuno y < 140 a la hora posprandial.", "ir": "n3", "ok": True, "fb": "Correcto: la insulina es el fármaco de primera línea en DMG sin cruce placentario."},
            {"t": "Indicar ayuno nocturno de 18 horas para forzar ayuno < 95 mg/dL.", "ir": "fin_mal", "ok": False, "fb": "Induce cetosis materna por inanición, nociva para el desarrollo fetal."}
          ]
        },
        "n3": {
          "texto": "Llega a término (39+1 semanas) con excelente control bajo insulina (DMG A2), peso fetal estimado de 3,620 g, prueba fetal sin estrés reactiva y cérvix favorable. Nace un recién nacido sano de 3,680 g; a las 48 h la madre mantiene glucemias normales sin insulina.",
          "opciones": [
            {"t": "Suspender insulina de DMG en puerperio vigilando glucemias, fomentar lactancia materna (mejora sensibilidad a insulina) y solicitar CTOG de 75 g a las 4–12 semanas posparto.", "ir": "fin_ok", "ok": True, "fb": "Correcto: completa la atención posparto y el tamizaje metabólico oportuno."},
            {"t": "Continuar dosis completa de insulina del tercer trimestre sin reducirla al alta.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Al salir la placenta cae bruscamente el requerimiento de insulina provocando hipoglucemia materna severa."}
          ]
        },
        "fin_ok": {"texto": "Nacimiento a término seguro y seguimiento metabólico completo. Enseñanza: diagnosticar DMG a las 24–28 semanas, metas estrictas (< 95 / < 140 / < 120), insulina como primera línea farmacológica, cesárea ofrecida si >= 4,500 g y CTOG a las 4–12 semanas posparto.", "fin": True},
        "fin_mal": {"texto": "Complicaciones materno-fetales por retraso diagnóstico, prematurez iatrogénica o hipoglucemia posparto. Enseñanza: controlar con metas estrictas y suspender insulina de DMG al resolverse la resistencia placentaria.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "aborto-espontaneo-enfermedad-trofoblastica",
    "titulo": "Pérdida gestacional del primer trimestre y enfermedad trofoblástica",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "ACOG Practice Bulletin No. 200: Early Pregnancy Loss", "anio": 2018},
      {"nombre": "FIGO Cancer Report: Diagnosis and Management of Gestational Trophoblastic Disease", "anio": 2021}
    ],
    "resumen": {
      "intro": "El sangrado en el primer trimestre requiere diferenciar entre embarazo intrauterino viable, pérdida gestacional temprana (en sus distintas formas clínicas), embarazo ectópico y enfermedad trofoblástica gestacional (mola hidatidiforme). Los criterios ecográficos estrictos evitan interrumpir por error un embarazo temprano deseado y guían el manejo expectante, médico o quirúrgico seguro.",
      "secciones": [
        {
          "titulo": "Clasificación clínica y criterios ecográficos estrictos de pérdida gestacional (ACOG 200)",
          "puntos": [
            "Amenaza de aborto: sangrado leve y dolor cólico mínimo con cérvix CERRADO y actividad cardíaca fetal presente o embarazo evolutivo. Aborto inevitable: cérvix DILATADO o ruptura de membranas sin expulsión de tejidos. Aborto incompleto: cérvix dilatado con retención parcial de restos ovulares. Aborto diferido (retenido): muerte embrionaria/fetal con cérvix cerrado.",
            "Criterios diagnósticos definitivos de embarazo no viable por ecografía transvaginal (ACOG 200 / SRU, especificidad cercana al 100 %): 1) Longitud cráneo-caudal (LCC) >= 7 mm SIN latido cardíaco; 2) Diámetro medio del saco gestacional (MSD) >= 25 mm SIN embrión; 3) Ausencia de embrión con latido >= 2 semanas después de una ecografía con saco gestacional sin saco vitelino; 4) Ausencia de embrión con latido >= 11 días después de saco gestacional CON saco vitelino.",
            "Si no alcanza esos umbrales, es «embarazo de viabilidad incierta»: repetir ecografía en 7–14 días en lugar de administrar misoprostol o realizar AMEU."
          ]
        },
        {
          "titulo": "Opciones de manejo: expectante, médico y evacuación uterina",
          "puntos": [
            "En paciente hemodinámicamente estable, sin infección intrauterina ni anemia grave, las tres opciones (expectante, médico o aspiración manual endouterina AMEU) son válidas tras consejería.",
            "Manejo médico con mejor eficacia según ACOG 200: pretratamiento con mifepristona 200 mg VO seguido en 24 h de misoprostol 800 mcg vaginal (o misoprostol 800 mcg vaginal/sublingual solo si no se dispone de mifepristona; dosis exactas locales POR PRECISAR).",
            "Ante hemorragia profusa, inestabilidad hemodinámica, signos de aborto séptico (fiebre, flujo fétido, dolor uterino) o sospecha de enfermedad trofoblástica: evacuación uterina urgente por AMEU/legrado por aspiración (antibióticos IV inmediatos si séptico) y profilaxis anti-D si es Rh negativa."
          ]
        },
        {
          "titulo": "Enfermedad trofoblástica gestacional (mola completa vs parcial)",
          "puntos": [
            "Sospechar mola hidatidiforme ante sangrado en el primer trimestre con útero mayor para la edad gestacional, beta-hCG exageradamente elevada (a menudo > 100,000 mUI/mL), hiperemesis severa, quistes tecaluteínicos ováricos bilaterales, preeclampsia < 20 semanas o imagen ecográfica en «tormenta de nieve» (mola completa: 46,XX o 46,XY puramente paterna, sin feto).",
            "Mola parcial: frecuentemente triploide (69,XXX o 69,XXY), puede coexistir tejido fetal con placenta hidrópica focal.",
            "Manejo de mola: evacuación por aspiración al vacío bajo ultrasonido (preferir AMEU/aspiración con oxitocina tras iniciar evacuación; NO usar histerotomía ni fármacos médicos aislados por riesgo de embolización trofoblástica), estudio histopatológico, radiografía de tórax basal y seguimiento estricto con beta-hCG seriada semanal hasta 3 determinaciones negativas y luego mensual (anticoncepción eficaz durante vigilancia —6 meses en completa tras negativización según FIGO 2021, confirmar intervalo local)."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Criterios ecográficos estrictos de pérdida gestacional y diferenciación molar",
        "columnas": ["Escenario", "Criterio definitivo / dato clave", "Conducta recomendada"],
        "filas": [
          ["Embrión sin latido", "LCC >= 7 mm sin actividad cardíaca por TV", "Confirmado no viable: ofrecer manejo expectante, médico o AMEU"],
          ["Saco vacío", "Diámetro medio del saco >= 25 mm sin embrión", "Confirmado no viable (si 16–24 mm, repetir ultrasonido en 7–14 días)"],
          ["Mola hidatidiforme", "Beta-hCG muy alta, «tormenta de nieve», quistes tecaluteínicos", "Aspiración uterina + Rx tórax + anticoncepción y seguimiento seriado de beta-hCG"]
        ]
      },
      "perlas": [
        "Antes de usar misoprostol o hacer un AMEU por embrión sin latido en ultrasonido, revisa la LCC: si mide 5 mm sin latido todavía no cumple el corte estricto (>= 7 mm) y debes repetir en 7–14 días.",
        "Toda preeclampsia o hipertiroidismo que aparezca antes de las 20 semanas de gestación obliga a buscar mola hidatidiforme en el ultrasonido.",
        "En el seguimiento posmola se prefiere anticoncepción hormonal combinada o de barrera (evitar DIU hasta normalizar beta-hCG por riesgo de perforación/sangrado) y vigilar meseta o ascenso de beta-hCG (criterios FIGO de neoplasia trofoblástica)."
      ],
      "banderas_rojas": [
        "Sangrado abundante con taquicardia/hipotensión o fiebre + sensibilidad uterina (aborto séptico): requiere estabilización, antibióticos IV y AMEU sin demora.",
        "Evacuación molar sin seguimiento posterior de beta-hCG: puede ocultar coriocarcinoma o mola invasora tratable con quimioterapia.",
        "Uso de misoprostol/oxitocina previo a descartar embarazo ectópico o en mola completa con cuello cerrado."
      ]
    },
    "novedades": [
      {"anio": 2021, "texto": "FIGO Cancer Report 2021 simplifica la vigilancia posmola: en mola completa tras alcanzar beta-hCG indetectable (3 semanas consecutivas), vigilar mensualmente 6 meses; en mola parcial basta confirmar 1 mes adicional negativo tras negativizarse."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir GyO Assist", "href": "../gyo/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Longitud cráneo-caudal (LCC) mínima sin latido para diagnosticar pérdida gestacional definitiva (ACOG)", "r": ">= 7 mm por ecografía transvaginal."},
      {"id": "t2", "f": "Diámetro medio del saco gestacional sin embrión para diagnóstico definitivo de saco anembriónico", "r": ">= 25 mm por ecografía transvaginal."},
      {"id": "t3", "f": "Conducta ante saco gestacional de 20 mm sin embrión ni saco vitelino y mujer asintomática", "r": "Viabilidad incierta: repetir ecografía transvaginal en >= 14 días antes de intervenir."},
      {"id": "t4", "f": "Diferencia clínica en tacto/especuloscopia entre amenaza de aborto vs aborto inevitable/incompleto", "r": "Amenaza: orificio cervical CERRADO. Inevitable / incompleto: orificio cervical DILATADO."},
      {"id": "t5", "f": "Combinación medicamentosa de mayor tasa de éxito en pérdida gestacional temprana (ACOG 200)", "r": "Mifepristona 200 mg VO seguida 24 h después de misoprostol 800 mcg vaginal."},
      {"id": "t6", "f": "Cariotipo genético clásico de mola hidatidiforme completa vs parcial", "r": "Completa: diploide (46,XX o 46,XY) de origen exclusivamente paterno sin feto. Parcial: triploide (69,XXX o 69,XXY) con tejido fetal."},
      {"id": "t7", "f": "Signos clínicos cardinales de mola hidatidiforme completa", "r": "Útero mayor que edad gestacional, beta-hCG > 100,000 mUI/mL, quistes tecaluteínicos, hiperemesis o preeclampsia < 20 semanas."},
      {"id": "t8", "f": "Método recomendado de evacuación en enfermedad trofoblástica gestacional", "r": "Aspiración eléctrica o manual endouterina (AMEU) bajo control ecográfico, evitando inducción médica previa."},
      {"id": "t9", "f": "Criterios FIGO de neoplasia trofoblástica gestacional (NTG) posmola en vigilancia de beta-hCG", "r": "Meseta en 4 mediciones en >= 3 semanas (días 1, 7, 14, 21) O aumento >= 10 % en 3 mediciones en >= 2 semanas O diagnóstico histológico de coriocarcinoma."},
      {"id": "t10", "f": "Cuidado obligatorio con grupo Rh tras pérdida gestacional o evacuación molar en paciente Rh negativa", "r": "Administrar inmunoglobulina anti-D para evitar sensibilización (en mola completa carece clásicamente de eritrocitos fetales, pero en parcial o duda se aplica anti-D de rutina)."},
      {"id": "t11", "f": "¿Qué método anticonceptivo NO debe insertarse inmediatamente tras evacuación molar mientras beta-hCG sea positiva?", "r": "Dispositivo intrauterino (DIU), por riesgo de perforación uterina y hemorragia; usar anticoncepción hormonal combinada o de barrera."},
      {"id": "t12", "f": "Signo de sospecha de aborto séptico que obliga a evacuación uterina pronta", "r": "Fiebre, escalofríos, flujo vaginal purulento o fétido, dolor a la movilización cervical/hipogastrio y leucocitosis tras aborto/manipulación."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Mujer de 26 años con embarazo deseado de 6.5 semanas por FUM refiere manchado café leve sin dolor. La ecografía transvaginal reporta saco gestacional de 19 mm de diámetro medio, sin embrión ni saco vitelino aún.",
        "pregunta": "¿Cuál es la conducta clínica correcta?",
        "opciones": [
          {"t": "Diagnóstico de viabilidad incierta (no cumple >= 25 mm); explicar tranquilamente y repetir ecografía transvaginal en 14 días (y confirmar localización/evolución).", "ok": True, "e": "Correcto: los criterios estrictos de ACOG/SRU exigen >= 25 mm para evitar interrumpir un embarazo viable temprano."},
          {"t": "Administrar misoprostol 800 mcg vaginal ese mismo día por embarazo anembriónico.", "ok": False, "e": "Un saco de 19 mm todavía puede evolucionar normalmente si la ovulación fue tardía."},
          {"t": "Realizar AMEU inmediato en consultorio.", "ok": False, "e": "Riesgo inadmisible de interrumpir un embarazo normal deseado."},
          {"t": "Aplicar metotrexato intramuscular único.", "ok": False, "e": "El metotrexato es para ectópico confirmado/persistente, nunca cuando hay embarazo intrauterino de viabilidad incierta."}
        ]
      },
      {
        "id": "p2",
        "caso": "En otra paciente con sangrado escaso en semana 8, la ecografía transvaginal muestra embrión con longitud cráneo-caudal de 9.5 mm sin actividad cardíaca visible.",
        "pregunta": "¿Cumple criterios definitivos de pérdida gestacional temprana?",
        "opciones": [
          {"t": "Sí, LCC >= 7 mm sin actividad cardíaca es diagnóstico definitivo de muerte embrionaria.", "ok": True, "e": "Correcto: supera el umbral estricto de 7 mm con especificidad del 100 %."},
          {"t": "No, requiere llegar a 20 mm.", "ok": False, "e": "El umbral estricto actual es 7 mm (antes era 5 mm)."},
          {"t": "No, solo importa el tamaño del saco aunque mida 9.5 mm el embrión.", "ok": False, "e": "Si hay embrión >= 7 mm sin latido ya es definitivo."},
          {"t": "Solo si tiene además beta-hCG > 50,000.", "ok": False, "e": "No depende del valor puntual de hCG."}
        ]
      },
      {
        "id": "p3",
        "caso": "Mujer de 22 años con 12 semanas por FUM ingresa con sangrado oscuro con vesículas en racimos de uvas, altura uterina equivalente a 18 semanas, PA 152/98 mmHg con proteinuria 2+ y beta-hCG de 240,000 mUI/mL. Ultrasonido muestra imagen en panal de abejas/tormenta de nieve sin feto y quistes ováricos bilaterales.",
        "pregunta": "¿Cuál es el manejo de elección?",
        "opciones": [
          {"t": "Estabilizar presión/volemia, solicitar Rx de tórax/BH/PFH/tiroides y realizar evacuación uterina por aspiración al vacío (AMEU) con envío a patología y seguimiento posterior con beta-hCG.", "ok": True, "e": "Correcto: la aspiración controlada es el estándar para mola completa; el control posterior de beta-hCG detecta neoplasia trofoblástica."},
          {"t": "Inducir expulsión exclusivamente con misoprostol a dosis altas en hospital.", "ok": False, "e": "La estimulación medicamentosa con cuello cerrado en mola aumenta el riesgo de sangrado masivo y embolización trofoblástica."},
          {"t": "Ooforectomía bilateral urgente por los quistes tecaluteínicos.", "ok": False, "e": "Los quistes tecaluteínicos son funcionales por estímulo de beta-hCG y regresan espontáneamente tras evacuar la mola."},
          {"t": "Esperar hasta semana 24 para ver si aparece un feto.", "ok": False, "e": "Mola completa no tiene feto y presenta preeclampsia grave temprana y riesgo de tirotoxicosis/embolia."}
        ]
      },
      {
        "id": "p4",
        "caso": "En el seguimiento de la paciente anterior tras evacuación molar, su beta-hCG bajó inicialmente pero permanece estable en meseta (450, 460, 445 y 458 mUI/mL en semanas 3, 4, 5 y 6).",
        "pregunta": "¿Qué diagnóstico FIGO cumple y cuál es la conducta?",
        "opciones": [
          {"t": "Neoplasia trofoblástica gestacional (meseta >= 3 semanas en 4 mediciones); estadificar y referir para quimioterapia (metotrexato o actinomicina D según puntuación FIGO).", "ok": True, "e": "Correcto: los criterios FIGO definen NTG por meseta en 4 valores consecutivos en >= 3 semanas o ascenso >= 10 % en 3 mediciones."},
          {"t": "Evolución normal posmola; suspender mediciones de beta-hCG.", "ok": False, "e": "Una meseta sostenida indica persistencia o invasión trofoblástica."},
          {"t": "Embarazo ectópico nuevo aunque no haya tenido coito ni anticoncepción fallida.", "ok": False, "e": "Debe vigilarse nueva gestación si no usó anticoncepción, pero con meseta posmola en semanas 3–6 corresponde a NTG hasta descartar."},
          {"t": "Histerectomía radical inmediata en mujer de 22 años sin estadificar.", "ok": False, "e": "La quimioterapia preserva fertilidad con tasas de curación > 95–99 % en bajo riesgo."}
        ]
      },
      {
        "id": "p5",
        "caso": "Mujer de 30 años estable con aborto diferido confirmado a las 9 semanas elige manejo medicamentoso ambulatorio.",
        "pregunta": "¿Qué régimen tiene mayor tasa de expulsión completa según ACOG 200?",
        "opciones": [
          {"t": "Mifepristona 200 mg VO seguida 24 horas después de misoprostol 800 mcg por vía vaginal.", "ok": True, "e": "Correcto: pretratar con mifepristona sube el éxito de expulsión completa frente a misoprostol solo."},
          {"t": "Ergometrina 0.2 mg VO c/8 h por 5 días.", "ok": False, "e": "Los uterotónicos ergotamínicos solos no maduran el cérvix ni evacuan el aborto diferido."},
          {"t": "Oxitocina IV ambulatoria.", "ok": False, "e": "No se administra ambulatoriamente y en primer trimestre el útero tiene pocos receptores de oxitocina."},
          {"t": "Metotrexato oral diario.", "ok": False, "e": "No es el esquema estándar para pérdida gestacional intrauterina."}
        ]
      },
      {
        "id": "p6",
        "caso": "Mujer llega a urgencias con antecedente de manipulación uterina clandestina hace 3 días, fiebre de 39.3 °C, dolor hipogástrico intenso, flujo fétido purulento y PA 92/58 mmHg.",
        "pregunta": "¿Cuál es la prioridad inmediata?",
        "opciones": [
          {"t": "Reanimación hídrica, toma de cultivos, antibióticos IV de amplio espectro (ej. clindamicina + gentamicina o esquema polimicrobiano amplio) y evacuación uterina urgente por aspiración (AMEU).", "ok": True, "e": "Correcto: aborto séptico exige control inmediato del foco infeccioso intrauterino además de antibióticos."},
          {"t": "Dar antibiótico oral y citar a AMEU en 5 días.", "ok": False, "e": "Sin evacuar el tejido necrótico infectado progresará a choque séptico y coagulopatía."},
          {"t": "Realizar ultrasonido solamente y no indicar antibióticos hasta el cultivo.", "ok": False, "e": "El retraso antibiótico eleva mortalidad."},
          {"t": "Administrar metotrexato intramuscular para resolver restos sépticos.", "ok": False, "e": "El metotrexato está contraindicado en sepsis e insuficiencia renal aguda potencial."}
        ]
      },
      {
        "id": "p7",
        "caso": "En una gestante con sangrado del primer trimestre se visualiza útero con saco gestacional intrauterino vacío de 12 mm y dolor en fosa ilíaca izquierda con masa anexial compleja.",
        "pregunta": "¿Por qué hay que tener precaución antes de asumir un embarazo intrauterino normal con cuerpo lúteo?",
        "opciones": [
          {"t": "Puede tratarse de un pseudosaco en embarazo ectópico (o embarazo heterotópico raro); evaluar signo del doble anillo decidual, saco vitelino y seguimiento estrecho de beta-hCG/ecografía.", "ok": True, "e": "Correcto: un saco sin saco vitelino ni polo embrionario asociado a masa anexial obliga a descartar ectópico."},
          {"t": "Porque el saco de 12 mm ya confirma mola invasora.", "ok": False, "e": "No es el aspecto típico de mola."},
          {"t": "Porque todo quiste ovárico de 3 cm es maligno.", "ok": False, "e": "Un quiste lúteo puede medir 3–4 cm, pero masa compleja + líquido libre requiere vigilar ectópico."},
          {"t": "Porque el doble anillo decidual descarta por completo patología anexial en todos los casos.", "ok": False, "e": "Aunque es muy raro, existe embarazo heterotópico especialmente tras reproducción asistida."}
        ]
      },
      {
        "id": "p8",
        "caso": "¿Qué método anticonceptivo debe recomendarse durante los meses de seguimiento de beta-hCG tras evacuación de una mola hidatidiforme?",
        "pregunta": "Seleccione la opción correcta:",
        "opciones": [
          {"t": "Anticonceptivos hormonales combinados (o de barrera/inyectables), evitando nuevo embarazo y evitando DIU mientras persista beta-hCG detectable.", "ok": True, "e": "Correcto: un nuevo embarazo elevaría beta-hCG dificultando detectar persistencia tumoral, y el DIU aumenta riesgo de perforación/sangrado temprano."},
          {"t": "Ningún anticonceptivo; estimular un nuevo embarazo al mes.", "ok": False, "e": "Impide distinguir embarazo normal de neoplasia trofoblástica persistente."},
          {"t": "Insertar DIU de cobre en el mismo momento de la aspiración molar.", "ok": False, "e": "No recomendado hasta negativización de beta-hCG."},
          {"t": "Aplicar únicamente duchas vaginales antisépticas diarias.", "ok": False, "e": "No confiere anticoncepción y aumenta riesgo infeccioso."}
        ]
      }
    ],
    "caso": {
      "titulo": "Sangrado de primer trimestre y diagnóstico de embarazo molar",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Mujer de 24 años con 11 semanas por fecha de última regla llega con sangrado rojo-oscuro escaso de 2 días, náusea y vómito incoercible. PA 144/92 mmHg, FC 104 lpm, fondo uterino palpable por arriba del pubis (tamaño de 16 semanas). Beta-hCG cuantitativa: 195,000 mUI/mL.",
          "opciones": [
            {"t": "Realizar ultrasonido pélvico urgente sospechando enfermedad trofoblástica gestacional, sin realizar evacuación aún sin diagnóstico de imagen, y solicitar BH, PFH, TSH/T4L, grupo/Rh y Rx de tórax.", "ir": "n2", "ok": True, "fb": "Correcto: útero mayor para EG, hiperemesis, HTA < 20 semanas y beta-hCG altísima orientan fuertemente a mola completa."},
            {"t": "Indicar misoprostol 800 mcg vaginal ambulatorio asumiendo aborto diferido sin hacer ultrasonido.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: usar misoprostol en mola completa aumenta sangrado severo y embolización trofoblástica y omite estudio histológico y vigilancia."}
          ]
        },
        "e1": {
          "texto": "Antes de administrar el medicamento en casa, la paciente acude por mareo y disnea leve tras iniciar sangrado abundante en urgencias.",
          "opciones": [
            {"t": "Corregir de inmediato: hospitalizar, tomar ultrasonido pélvico que confirme la lesión, cruzar sangre y estabilizar antes de evacuar por aspiración.", "ir": "n2", "ok": False, "fb": "Retoma el abordaje hospitalario seguro, sin sumar acierto inicial."},
            {"t": "Mandarla a domicilio solo con antiemético oral.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Alto riesgo de choque hipovolémico y crisis hipertensiva/tirotóxica."}
          ]
        },
        "n2": {
          "texto": "El ultrasonido confirma mola completa clásica («tormenta de nieve» sin tejido fetal) y quistes tecaluteínicos bilaterales de 5 cm; Rx de tórax sin metástasis, TSH suprimida leve sin tormenta clínica, grupo O Rh negativo.",
          "opciones": [
            {"t": "Realizar evacuación uterina por aspiración (AMEU/vacío) bajo control ecográfico con infusión de oxitocina al iniciar aspiración, enviar material a patología y aplicar inmunoglobulina anti-D (si duda/protocolo).", "ir": "n3", "ok": True, "fb": "Correcto: evacuación completa segura respetando los ovarios (los quistes tecaluteínicos involucionan solos)."},
            {"t": "Resecar ambos ovarios por laparotomía durante el procedimiento para quitar los quistes de 5 cm.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Castración quirúrgica innecesaria en mujer joven: los quistes tecaluteínicos regresan espontáneamente al bajar hCG."}
          ]
        },
        "n3": {
          "texto": "La anatomía patológica confirma mola hidatidiforme completa. Al día 1 posoperatorio se encuentra estable y con sangrado mínimo.",
          "opciones": [
            {"t": "Egresar con método anticonceptivo seguro (p. ej. hormonales combinados) y esquema estricto de beta-hCG sérica semanal hasta 3 mediciones negativas consecutivas y seguimiento mensual posterior (FIGO).", "ir": "fin_ok", "ok": True, "fb": "Correcto: el seguimiento bioquímico detecta oportunamente cualquier neoplasia trofoblástica persistente."},
            {"t": "Indicar que puede buscar embarazo de inmediato al mes siguiente sin medir más beta-hCG.", "ir": "fin_mal", "ok": False, "fb": "Impide diagnosticar persistencia trofoblástica o coriocarcinoma posmolar."}
          ]
        },
        "fin_ok": {"texto": "Manejo integral de mola hidatidiforme preservando fertilidad y seguridad oncológica. Enseñanza: sospechar mola ante preeclampsia < 20 semanas o útero grande con hCG > 100,000, evacuar por aspiración sin tocar quistes tecaluteínicos y dar seguimiento estricto de beta-hCG con anticoncepción.", "fin": True},
        "fin_mal": {"texto": "Complicación hemorrágica grave, castración innecesaria o pérdida de vigilancia oncológica. Enseñanza: seguir el protocolo FIGO/ACOG de evacuación por aspiración y vigilancia seriada.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "distocia-hombros-parto-instrumentado",
    "titulo": "Distocia de hombros y parto vaginal instrumentado",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "ACOG Practice Bulletin No. 178: Shoulder Dystocia", "anio": 2017},
      {"nombre": "RCOG Green-top Guideline No. 42: Shoulder Dystocia (2nd Edition)", "anio": 2012}
    ],
    "resumen": {
      "intro": "La distocia de hombros es una urgencia obstétrica impredecible que requiere maniobras ordenadas, cronometraje estricto y ausencia absoluta de tracción violenta sobre la cabeza fetal ni presión fúndica. Su manejo eficaz evita parálisis braquial permanente, fracturas evitables y encefalopatía hipóxica neonatal.",
      "secciones": [
        {
          "titulo": "Reconocimiento inmediato y lo que está PROHIBIDO hacer",
          "puntos": [
            "Definición: fracaso en la salida espontánea del hombro anterior tras el desprendimiento de la cabeza fetal (por impactación del hombro anterior detrás de la sínfisis del pubis o del posterior contra el promontorio sacro), requiriendo maniobras obstétricas adicionales a la tracción axial suave.",
            "Signo de la tortuga: la cabeza fetal sale y se retrae firmemente contra el periné materno sin rotación externa fácil.",
            "Prohibiciones absolutas (RCOG/ACOG): NUNCA aplicar presión fúndica (maniobra de Kristeller — empeora la impactación y rompe el útero), NUNCA traccionar lateralmente con fuerza excesiva el cuello fetal y NUNCA cortar el cordón umbilical antes de resolver el nacimiento."
          ]
        },
        {
          "titulo": "Secuencia ordenada de maniobras (mnemotecnia H-E-L-P-E-R-R)",
          "puntos": [
            "Primer paso inmediato: pedir ayuda (anestesiología, pediatría, enfermería extra), detener pujo breve mientras se posiciona, bajar cabecera de la cama y cronometrar tiempo cabeza-cuerpo (objetivo resolver idealmente < 5 minutos).",
            "Maniobras de primer nivel (resuelven ~50–60 % solas): McRoberts (hiperflexión aguda de muslos maternos sobre abdomen, aplana promontorio y rota sínfisis) MÁS presión suprapúbica dirigida posteroinferiormente sobre el hombro anterior para aducirlo y desimpactarlo.",
            "Maniobras de segundo nivel (internas, valorando episiotomía si falta espacio para la mano): extracción del brazo posterior (flexionar fosa cubital y deslizar antebrazo sobre tórax fetal) o maniobras rotacionales (Rubin II / tornillo de Woods / Gaskin en cuatro puntos si madre móvil). Último recurso si todo falla: fractura clavicular intencional, Zavanelli o sinfisiotomía."
          ]
        },
        {
          "titulo": "Requisitos de seguridad en parto instrumentado (fórceps o vacuum)",
          "puntos": [
            "Condiciones obligatorias antes de instrumentar (ACOG Operative Vaginal Birth): dilatación cervical completa (10 cm), membranas rotas, vértice encajado con conocimiento EXACTO de la variedad de posición, vejiga vacía, analgesia adecuada y consentimiento + respaldo quirúrgico.",
            "Recordar que el parto instrumentado en feto macrosómico de madre diabética o con descenso detenido a plano medio-bajo conlleva mayor riesgo de distocia de hombros: preparar el equipo antes de aplicar las ramas.",
            "Tras resolver distocia de hombros: examinar el canal de parto por desgarros graves (3.º–4.º grado), prevenir atonía/hemorragia posparto y documentar hora exacta, maniobras usadas, lado del hombro anterior y estado del recién nacido (fractura clavicular, parálisis de Erb)."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Secuencia práctica en Distocia de Hombros (ACOG PB 178 / RCOG 42)",
        "columnas": ["Nivel", "Maniobra", "Propósito mecánico"],
        "filas": [
          ["1° Externas", "McRoberts + presión suprapúbica", "Rota sínfisis púbica hacia arriba y aduce/desaloja hombro anterior"],
          ["2° Internas", "Extracción brazo posterior o Woods/Rubin II", "Reduce diámetro bisacromial o rota hombro al diámetro oblicuo"],
          ["Prohibidas", "Kristeller (presión fúndica) / tracción brusca", "Empotra aún más el hombro y estira raíces C5–C6 (Erb) o rompe útero"]
        ]
      },
      "perlas": [
        "La combinación de McRoberts + presión suprapúbica (nunca presión fúndica) resuelve la mayoría de distocias de hombros sin necesidad de maniobras invasivas.",
        "La episiotomía por sí sola NO libera un hombro atrapado detrás del pubis óseo; solo sirve para dar espacio si vas a introducir la mano para sacar el brazo posterior o rotar.",
        "En una distocia de hombros resuelta, documenta con claridad qué hombro estaba anterior (derecho o izquierdo): es dato clínico y médico-legal esencial ante cualquier paresia transitoria."
      ],
      "banderas_rojas": [
        "Aplicar presión fúndica (Kristeller) o tracción fuerte hacia abajo sobre la cabeza fetal: principal causa prevenible de lesión permanente del plexo braquial (C5–C6).",
        "Intentar fórceps o vacuum con cabeza no encajada o variedad de posición desconocida.",
        "Sangrado abundante tras liberar los hombros: buscar laceraciones vaginales profundas o atonía uterina inmediata."
      ]
    },
    "novedades": [],
    "enlaces_assist": [
      {"etiqueta": "Abrir GyO Assist", "href": "../gyo/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Definición clínica operativa de distocia de hombros", "r": "Retención del hombro anterior tras salir la cabeza fetal (fallo con tracción axial suave habitual), que requiere maniobras obstétricas adicionales."},
      {"id": "t2", "f": "¿Qué maniobra externa está ESTRICTAMENTE PROHIBIDA en distocia de hombros?", "r": "Presión fúndica (maniobra de Kristeller), porque empotra más el hombro contra el pubis y eleva el riesgo de ruptura uterina y lesión braquial."},
      {"id": "t3", "f": "Primera maniobra recomendada al reconocer el signo de la tortuga", "r": "Pedir ayuda, evitar tracción excesiva y realizar maniobra de McRoberts (hiperflexión de caderas sobre abdomen) más presión suprapúbica."},
      {"id": "t4", "f": "Efecto anatómico de la maniobra de McRoberts", "r": "Aplana el promontorio sacro y rota la sínfisis del pubis en sentido cefálico, aumentando el diámetro disponible sin incrementar fuerzas de tracción."},
      {"id": "t5", "f": "¿Cuál es la diferencia direccional entre presión suprapúbica y presión fúndica?", "r": "Suprapúbica: justo arriba del pubis, empujando hacia posterior y lateral para aducir el hombro anterior. Fúndica: sobre el fondo uterino (prohibida)."},
      {"id": "t6", "f": "¿Para qué sirve realmente la episiotomía en distocia de hombros?", "r": "No libera el bloqueo óseo por sí misma; únicamente crea espacio para introducir la mano en maniobras internas (brazo posterior / rotación)."},
      {"id": "t7", "f": "Maniobra interna de mayor tasa de éxito tras fallar McRoberts + suprapúbica", "r": "Extracción del brazo posterior (flexión en codo para deslizar la mano frente al tórax y sacarla, reduciendo el diámetro bisacromial) o rotación (Rubin II / Woods)."},
      {"id": "t8", "f": "Raíces nerviosas lesionadas en la parálisis obstétrica clásica de Erb-Duchenne («propina de mesero»)", "r": "Raíces cervicales C5 y C6 (con mayor frecuencia por tracción lateral excesiva; también puede ocurrir in útero sin tracción)."},
      {"id": "t9", "f": "Complicaciones maternas principales tras distocia de hombros", "r": "Hemorragia posparto por atonía y desgarros perineales/vaginales profundos de 3.º y 4.º grado."},
      {"id": "t10", "f": "Prerrequisitos indispensables para cualquier parto instrumentado (fórceps/vacuum)", "r": "Dilatación completa, membranas rotas, cabeza encajada, variedad de posición confirmada, vejiga vacía, anestesia adecuada y plan de emergencia."},
      {"id": "t11", "f": "Ventaja y precaución del vacuum (ventosa) respecto al fórceps en prematuros", "r": "El vacuum reduce trauma materno pero está CONTRAINDICADO por debajo de 34 semanas de gestación por riesgo de hemorragia intraventricular/subgaleal."},
      {"id": "t12", "f": "¿Qué hacer antes de retirar el cordón umbilical si hay una circular muy apretada al cuello durante distocia?", "r": "Deslizarlo suavemente si se puede; NO pinzar ni cortar antes de extraer los hombros porque suprimiría la única oxigenación placentaria residual si tarda el desprendimiento."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Durante la atención de un parto en una gestante de 39 semanas con producto de 4,100 g, sale la cabeza fetal pero se retrae firmemente contra el periné («signo de la tortuga») y no desciende con tracción suave.",
        "pregunta": "¿Cuál es la primera secuencia correcta de acciones?",
        "opciones": [
          {"t": "Pedir ayuda, solicitar a un asistente realizar presión fúndica vigorosa y traccionar fuerte de la cabeza fetal hacia el piso.", "ok": False, "e": "La presión fúndica (Kristeller) y la tracción brusca están proscritas por riesgo de ruptura uterina y parálisis braquial."},
          {"t": "Avisar de inmediato «distocia de hombros», pedir equipo de ayuda, cronometrar y aplicar maniobra de McRoberts + presión suprapúbica.", "ok": True, "e": "Correcto: resuelve > 50–60 % de los casos sin tracción traumática."},
          {"t": "Cortar el cordón umbilical de inmediato para evitar tironeo mientras nacen los hombros.", "ok": False, "e": "Priva al feto de perfusión placentaria antes de poder respirar."},
          {"t": "Realizar histerotomía de urgencia en la sala de expulsión sin intentar McRoberts.", "ok": False, "e": "Las maniobras externas ordenadas van primero."}
        ]
      },
      {
        "id": "p2",
        "caso": "Han pasado 60 segundos de McRoberts más presión suprapúbica bien ejecutada sin desimpactación del hombro anterior.",
        "pregunta": "¿Cuál es el siguiente paso indicado?",
        "opciones": [
          {"t": "Introducir la mano en la concavidad sacra para extraer el brazo posterior flexionando el codo (o realizar maniobras rotacionales internas de Rubin II / Woods), valorando episiotomía si falta espacio.", "ok": True, "e": "Correcto: son maniobras de segundo nivel efectivas para reducir el diámetro bisacromial o girar al diámetro oblicuo."},
          {"t": "Repetir tracción axial máxima con ambas manos de dos médicos sobre el cuello fetal.", "ok": False, "e": "Causa avulsión o estiramiento grave del plexo braquial."},
          {"t": "Aplicar presión fúndica con todo el peso corporal de un ayudante.", "ok": False, "e": "Contraindicado absolutamente."},
          {"t": "Esperar pasivamente 10 minutos más sin maniobras.", "ok": False, "e": "Incrementa riesgo de hipoxia neonatal grave."}
        ]
      },
      {
        "id": "p3",
        "caso": "Sobre la anatomía funcional de la maniobra de Rubin II y la maniobra en sacacorchos de Woods.",
        "pregunta": "¿Cuál es el objetivo mecánico de rotar los hombros fetales?",
        "opciones": [
          {"t": "Aducir los hombros y alinear el diámetro bisacromial en un plano oblicuo más amplio de la pelvis, desplazando el hombro anterior fuera del borde púbico.", "ok": True, "e": "Correcto: libera la impactación ósea contra el pubis."},
          {"t": "Empujar la cabeza fetal hacia arriba contra el fondo uterino desde el minuto uno.", "ok": False, "e": "Eso es la maniobra de Zavanelli (último recurso cuando todo fracasa)."},
          {"t": "Rotar solo el cuello fetal 180° manteniendo inmóviles los hombros.", "ok": False, "e": "Peligroso para la médula cervical; la presión se ejerce directamente sobre la escápula/cara anterior/posterior del hombro."},
          {"t": "Flexionar la columna lumbar materna lateralmente.", "ok": False, "e": "Incorrecto."}
        ]
      },
      {
        "id": "p4",
        "caso": "Un residente atiende un parto con distocia resuelta tras extracción del brazo posterior y nota posteriormente que el recién nacido tiene el brazo derecho pegado al cuerpo, rotación interna del hombro y pronación del antebrazo.",
        "pregunta": "¿Qué lesión nerviosa presenta el recién nacido y cuál es su pronóstico habitual?",
        "opciones": [
          {"t": "Parálisis del plexo braquial superior (Erb-Duchenne, C5–C6); la mayoría (~80–90 %) son neuropraxias transitorias que recuperan con fisioterapia temprana.", "ok": True, "e": "Correcto: postura clásica de «propina de mesero» por afectación de C5–C6."},
          {"t": "Parálisis de Klumpke aislada de C8–T1 por afectación de la mano exclusivamente.", "ok": False, "e": "Klumpke da mano en garra con afectación distal; Erb da hombro en aducción/rotación interna."},
          {"t": "Lesión medular torácica irreversible en el 100 % de casos.", "ok": False, "e": "La mayoría son neuroapraxias temporales."},
          {"t": "Parálisis del nervio ciático.", "ok": False, "e": "Afectaría miembro inferior."}
        ]
      },
      {
        "id": "p5",
        "caso": "Para aplicar un extractor por vacío (vacuum) por agotamiento materno en el expulsivo, el ultrasonido previo de control marca gestación de 32+4 semanas.",
        "pregunta": "¿Es seguro utilizar el vacuum en esta edad gestacional?",
        "opciones": [
          {"t": "No; el vacuum está contraindicado por debajo de las 34 semanas de gestación por riesgo elevado de hemorragia intracraneal y subgaleal neonatal.", "ok": True, "e": "Correcto: RCOG/ACOG contraindican vacuum < 34 semanas."},
          {"t": "Sí, el vacuum está especialmente diseñado para menores de 30 semanas.", "ok": False, "e": "Totalmente contraindicado en prematuros < 34 semanas."},
          {"t": "Solo si se aplica una presión de succión doble.", "ok": False, "e": "Aumenta riesgo fatal de hematoma subgaleal."},
          {"t": "Sí, si la cabeza está aún flotante arriba de las espinas.", "ok": False, "e": "Ningún instrumento debe aplicarse con cabeza no encajada."}
        ]
      },
      {
        "id": "p6",
        "caso": "Antes de colocar ramas de fórceps en expulsivo prolongado, ¿cuál condición es OBLIGATORIA confirmar primero?",
        "pregunta": "Seleccione la opción correcta:",
        "opciones": [
          {"t": "Dilatación cervical completa (10 cm), cabeza encajada y conocimiento certero de la variedad de posición fetal (fontanela posterior/suturas).", "ok": True, "e": "Correcto: sin variedad de posición precisa las ramas pueden causar trauma facial o intracraneal grave."},
          {"t": "Que la mujer esté en ayuno de 24 horas aunque tenga 7 cm de dilatación.", "ok": False, "e": "Aplicar fórceps con 7 cm de dilatación desgarra el cérvix y el segmento."},
          {"t": "Membranas íntegras para amortiguar las ramas.", "ok": False, "e": "Las membranas deben estar rotas."},
          {"t": "Vejiga llena para proteger la uretra.", "ok": False, "e": "Debe vaciarse la vejiga para reducir trauma vesical y facilitar descenso."}
        ]
      },
      {
        "id": "p7",
        "caso": "¿Qué maniobra corresponde al «último recurso» cuando han fallado McRoberts, suprapúbica, brazo posterior, rotación interna y cuatro puntos (Gaskin), antes o junto con cesárea?",
        "pregunta": "Seleccione la maniobra correcta:",
        "opciones": [
          {"t": "Maniobra de Zavanelli (reintroducir cabeza flexionada a vagina y realizar cesárea urgente), fractura clavicular intencional o sinfisiotomía.", "ok": True, "e": "Correcto: medidas heroicas reservadas exclusivamente para falla refractaria de maniobras de primero y segundo nivel."},
          {"t": "Presión fúndica con tres asistentes durante 15 minutos.", "ok": False, "e": "Prohibida en todos los niveles."},
          {"t": "Esperar 20 minutos a que dilate más.", "ok": False, "e": "La compresión del cordón umbilical causa muerte fetal asfíctica."},
          {"t": "Aplicar dosis alta de betamimético sin extraer el producto.", "ok": False, "e": "No resuelve la obstrucción mecánica ósea por sí solo."}
        ]
      },
      {
        "id": "p8",
        "caso": "Tras resolver exitosamente una distocia de hombros en 2 minutos con McRoberts y presión suprapúbica, sale placenta completa pero inicia sangrado rojo intenso con útero blando sobre el ombligo.",
        "pregunta": "¿Cuál es la causa más probable y conducta inmediata?",
        "opciones": [
          {"t": "Atonía uterina asociada a sobredistensión/trabajo de parto; iniciar masaje bimanual + uterotónicos (oxitocina) y revisar minuciosamente canal de parto por desgarros.", "ok": True, "e": "Correcto: tanto atonía como desgarros del canal acompañan frecuentemente la distocia de hombros."},
          {"t": "Dejar en reposo sin revisar vagina ni usar oxitocina.", "ok": False, "e": "Riesgo de hemorragia obstétrica grave."},
          {"t": "Administrar heparina IV profiláctica inmediata.", "ok": False, "e": "Empeoraría la hemorragia."},
          {"t": "Indicar baño de asiento frío sin evaluar la cavidad uterina.", "ok": False, "e": "No cohíbe la atonía uterina ni trata desgarros arteriales."}
        ]
      }
    ],
    "caso": {
      "titulo": "Resolución ordenada de distocia de hombros en sala de expulsión",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Durante parto vaginal de gestante de 39+4 semanas con diabetes gestacional controlada y producto grande, se desprende la cabeza fetal pero queda fuertemente retraída contra el periné («signo de la tortuga») y el hombro anterior no desciende con tracción axial suave.",
          "opciones": [
            {"t": "Solicitar ayuda de inmediato declarando distocia de hombros, cronometrar, colocar a la paciente en maniobra de McRoberts (caderas hiperflexionadas) y pedir presión suprapúbica dirigida sobre el hombro anterior (sin tracción fuerte).", "ir": "n2", "ok": True, "fb": "Correcto: sigue exactamente la primera línea ACOG/RCOG sin agravar la impactación."},
            {"t": "Pedir a la enfermera que haga presión fuerte sobre el fondo uterino (Kristeller) mientras usted tira firmemente de la cabeza hacia abajo.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: la presión fúndica más tracción lateral estira raíces C5–C6 y empotra más el hombro detrás del pubis."}
          ]
        },
        "e1": {
          "texto": "Al intentar presión fúndica no sale el hombro tras 45 segundos y aparece sufrimiento materno intenso. El supervisor interviene pidiendo detener el Kristeller de inmediato.",
          "opciones": [
            {"t": "Corregir de inmediato: suspender Kristeller, colocar caderas en hiperflexión (McRoberts), realizar presión suprapúbica suave y preparar maniobras internas si persiste.", "ir": "n2", "ok": False, "fb": "Retoma el protocolo seguro antes de lesión permanente o ruptura uterina, sin sumar acierto inicial."},
            {"t": "Aplicar más fuerza fúndica entre dos personas.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Ocasiona ruptura uterina o avulsión irreversible del plexo braquial."}
          ]
        },
        "n2": {
          "texto": "Han transcurrido 60 segundos con McRoberts y presión suprapúbica adecuadas pero el hombro anterior continúa impactado. El equipo completo (pediatría y anestesia) ya está presente en sala.",
          "opciones": [
            {"t": "Evaluar necesidad de episiotomía para ganar espacio e introducir la mano posteriormente para identificar la fosa cubital y extraer el brazo posterior flexionado (o rotar internamente con Rubin II / Woods).", "ir": "n3", "ok": True, "fb": "Correcto: las maniobras internas reducen el diámetro bisacromial permitiendo el nacimiento rápido."},
            {"t": "Pinzar y cortar el cordón umbilical ahora mismo y hacer tracción extrema sobre la cabeza.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Cortar el cordón suprime oxígeno residual mientras la cabeza sigue bloqueada."}
          ]
        },
        "n3": {
          "texto": "Al extraer el brazo posterior, el resto del feto nace suavemente a los 2 minutos 20 segundos con APGAR 8/9 y clavículas íntegras. Sale placenta completa.",
          "opciones": [
            {"t": "Administrar uterotónicos de prevención de hemorragia posparto, revisar canal vaginal y esfínter anal por desgarros y documentar en nota NOM-004 los tiempos, maniobras y lado del hombro anterior.", "ir": "fin_ok", "ok": True, "fb": "Correcto: previene hemorragia posparto y deja registro completo clínico y obstétrico."},
            {"t": "Omitir revisión de canal vaginal y no registrar en expediente qué maniobras ni qué hombro se liberó.", "ir": "fin_mal", "ok": False, "fb": "Riesgo de desgarro de 3.º/4.º grado desapercibido o atonía posparto tardía."}
          ]
        },
        "fin_ok": {"texto": "Parto resuelto en < 3 minutos con madre y recién nacido sanos. Enseñanza: ante el signo de la tortuga pedir ayuda, prohibir Kristeller y tracción excesiva, aplicar McRoberts + suprapúbica y pasar rápido a brazo posterior o rotación interna.", "fin": True},
        "fin_mal": {"texto": "Lesión grave del plexo braquial, asfixia perinatal o hemorragia no controlada. Enseñanza: respetar la secuencia ordenada ACOG/RCOG y la prohibición de presión fúndica.", "fin": True}
      }
    }
  }
]
