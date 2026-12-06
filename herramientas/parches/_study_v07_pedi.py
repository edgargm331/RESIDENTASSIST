# -*- coding: utf-8 -*-
"""Unidad 3 (R2) de Pediatría para Resident Study v0.7."""

UNIT_INFO = {
    "id": "u3",
    "titulo": "Infecciones graves, inflamación sistémica y abdomen quirúrgico pediátrico",
    "anios": "R2",
}

TOPICS = [
  {
    "esquema": 1,
    "slug": "enfermedad-kawasaki-pediatrica",
    "titulo": "Enfermedad de Kawasaki y prevención de aneurismas coronarios",
    "anio": "R2",
    "minutos": 25,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "AHA Scientific Statement (McCrindle et al.): Diagnosis, Treatment, and Long-Term Management of Kawasaki Disease", "anio": 2017},
      {"nombre": "AHA Scientific Statement Update on Diagnosis and Management of Kawasaki Disease", "anio": 2024},
      {"nombre": "Guía de Práctica Clínica IMSS-395-10: Diagnóstico y Tratamiento de la Enfermedad de Kawasaki", "anio": 2010}
    ],
    "resumen": {
      "intro": "La enfermedad de Kawasaki es una vasculitis aguda de vasos de mediano calibre y la principal causa de cardiopatía adquirida en la infancia. El diagnóstico oportuno dentro de los primeros 10 días de fiebre y el inicio inmediato de inmunoglobulina intravenosa (IGIV) más ácido acetilsalicílico reducen el riesgo de aneurismas coronarios del ~25 % a menos del 4 %.",
      "secciones": [
        {
          "titulo": "Criterios diagnósticos clásicos y forma incompleta",
          "puntos": [
            "Kawasaki clásico: FIEBRE persistente >= 5 días (generalmente > 38.5–39 °C) MÁS al menos 4 de 5 criterios clínicos principales: 1) Inyección conjuntival bilateral NO exudativa; 2) Cambios en mucosa oral (labios eritematosos/agrietados, lengua en fresa); 3) Exantema polimorfo; 4) Cambios en extremidades (eritema/edema agudo palmar y plantar, descamación periungueal tardía); 5) Linfadenopatía cervical unilateral >= 1.5 cm.",
            "Kawasaki incompleto (atípico): particularmente frecuente en lactantes menores de 6 meses (mayor riesgo coronario). Considerarlo cuando haya fiebre >= 5 días con 2 o 3 criterios + elevación de PCR >= 3 mg/dL o VSG >= 40 mm/h y datos suplementarios de laboratorio (anemia, trombocitosis tras día 7, albúmina <= 3.0 g/dL, ALT elevada, leucocitos >= 15,000, piuria estéril >= 10 leucos/campo) o ecocardiograma anormal.",
            "Nota diagnóstica importante (AHA 2017/2024): un lactante puede diagnosticarse incluso desde el día 4 de fiebre si cumple >= 4 signos clínicos principales con cambios clásicos."
          ]
        },
        {
          "titulo": "Tratamiento agudo: IGIV y Ácido Acetilsalicílico (según decisión aprobada IMSS-395-10)",
          "puntos": [
            "Inmunoglobulina intravenosa (IGIV): dosis única de 2 g/kg IV en infusión continua de 10–12 horas, idealmente dentro de los primeros 10 días desde el inicio de la fiebre (incluso después si persiste fiebre o inflamación sistémica activa).",
            "Ácido acetilsalicílico (AAS, alineado a GPC IMSS-395-10 y DOSIS-CANONICAS): iniciar fase antiinflamatoria a 80–100 mg/kg/día dividido cada 6 horas hasta completar 48 horas afebril (nota académica: AHA 2024 también acepta 30–50 mg/kg/día en la fase febril). Después pasar a dosis antiagregante de 3–5 mg/kg/día en una toma por 6 a 8 semanas si no hay anomalías coronarias (tope absoluto en mg de la dosis baja POR PRECISAR).",
            "Resistente a IGIV (persistencia o reaparición de fiebre >= 36 horas tras finalizar primera dosis de IGIV): administrar segunda dosis de IGIV 2 g/kg IV o considerar corticoesteroides IV/infliximab según protocolo cardiológico."
          ]
        },
        {
          "titulo": "Ecocardiografía, vacunas vivas y síndrome de choque / PIMS",
          "puntos": [
            "Realizar ecocardiograma transtorácico al diagnóstico, a las 2 semanas y a las 6–8 semanas (antes y más frecuente si hay dilatación coronaria > Z-score +2.0 o aneurismas).",
            "Diferir vacunas de virus vivos atenuados (SRP / triple viral y varicela) durante 11 MESES después de recibir dosis altas de IGIV (2 g/kg) porque los anticuerpos transferidos neutralizan la vacuna.",
            "En niños que toman AAS crónica o prolongada, administrar vacuna anual de influenza inactivada y vigilar ante exposición a influenza o varicela por riesgo de síndrome de Reye."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Fases terapéuticas en Enfermedad de Kawasaki (GPC IMSS-395-10 / AHA)",
        "columnas": ["Fase", "Fármaco y pauta", "Duración / criterio de cambio"],
        "filas": [
          ["Aguda (ideal <= día 10)", "IGIV 2 g/kg IV en 10–12 h + AAS 80–100 mg/kg/día c/6 h", "Mantener AAS alta hasta completar 48 h afebril (AHA acepta 30–50 mg/kg/día)"],
          ["Subaguda / mantenimiento", "AAS 3–5 mg/kg/día en 1 dosis/día", "6–8 semanas (si eco normal); indefinida si persiste aneurisma coronario"],
          ["Refractaria (>= 36 h pos-IGIV)", "Segunda dosis IGIV 2 g/kg +/- metilprednisolona o infliximab", "Valorar ecocardiograma seriado y cardiología pediátrica"]
        ]
      },
      "perlas": [
        "La tríada mnemotécnica «Fiebre >= 5 días + CRASH (Conjuntivitis sin pus, Rash, Adenopatía cervical >= 1.5 cm, Strawberry tongue/labios, Hands/feet)» facilita memorizar los 5 criterios.",
        "La trombocitosis marcada (plaquetas > 450,000 hasta > 1,000,000) aparece típicamente en la segunda semana (fase subaguda), NO esperes encontrarla el día 3 para diagnosticar.",
        "Jamás olvides diferir 11 meses la vacuna triple viral (SRP) y varicela tras aplicar IGIV 2 g/kg."
      ],
      "banderas_rojas": [
        "Lactante < 6 meses con fiebre prolongada sin foco: altísima incidencia de Kawasaki incompleto y aneurismas coronarios.",
        "Hipotensión o choque en paciente con sospecha de Kawasaki (descartar síndrome de choque de Kawasaki o MIS-C/PIMS).",
        "Fiebre persistente >= 36 horas después de concluir la infusión de IGIV: riesgo alto de lesión coronaria si no se da terapia de rescate."
      ]
    },
    "novedades": [
      {"anio": 2024, "texto": "La declaración científica AHA 2024 actualiza criterios de estratificación por Z-score coronario y avala terapia adyuvante temprana con corticoides o infliximab en pacientes de muy alto riesgo basal."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir Pedi Assist", "href": "../pedi/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Cinco criterios clínicos clásicos de enfermedad de Kawasaki (junto con fiebre >= 5 días)", "r": "1) Inyección conjuntival bilateral NO purulenta; 2) Cambios orales (labios fisurados, lengua en fresa); 3) Exantema polimorfo; 4) Eritema/edema de manos y pies; 5) Adenopatía cervical >= 1.5 cm (generalmente unilateral)."},
      {"id": "t2", "f": "Ventana de tiempo ideal para aplicar IGIV y cuánto reduce el riesgo coronario", "r": "Dentro de los primeros 10 días de fiebre; reduce aneurismas coronarios de ~25 % a < 4 %."},
      {"id": "t3", "f": "Dosis única estándar de Inmunoglobulina Intravenosa (IGIV) en Kawasaki", "r": "2 g/kg IV en infusión continua durante 10 a 12 horas."},
      {"id": "t4", "f": "Dosis de Ácido Acetilsalicílico en fase aguda vs mantenimiento (IMSS-395-10)", "r": "Aguda: 80–100 mg/kg/día en 4 dosis hasta 48 h sin fiebre (AHA 2024 acepta 30–50 mg/kg/día); luego 3–5 mg/kg/día en 1 dosis durante 6–8 semanas."},
      {"id": "t5", "f": "Criterio que define enfermedad de Kawasaki resistente a IGIV", "r": "Fiebre persistente o recurrente >= 36 horas (hasta 2 semanas) tras finalizar la primera infusión de IGIV."},
      {"id": "t6", "f": "Tiempo que deben diferirse las vacunas de virus vivos (SRP, varicela) tras recibir IGIV 2 g/kg", "r": "11 meses (por interferencia con anticuerpos pasivos administrados en la inmunoglobulina)."},
      {"id": "t7", "f": "¿Qué grupo etario tiene mayor proporción de Kawasaki incompleto y peor pronóstico coronario?", "r": "Lactantes menores de 6 meses (y niños mayores con diagnóstico tardío > 10 días)."},
      {"id": "t8", "f": "Hallazgo clásico en examen general de orina en enfermedad de Kawasaki", "r": "Piuria estéril (>= 10 leucocitos por campo) por uretritis inflamatoria, con urocultivo negativo."},
      {"id": "t9", "f": "¿En qué semana del cuadro aparece típicamente la trombocitosis reactiva (> 450,000) y descamación en dedos?", "r": "En la fase subaguda (habitualmente semanas 2 a 3, después del día 7–10)."},
      {"id": "t10", "f": "Precaución al vacunar o exponer a un niño que toma aspirina crónica tras Kawasaki", "r": "Aplicar vacuna inactivada contra influenza anual y suspender/cambiar AAS en caso de infección por varicela o influenza por riesgo de síndrome de Reye."},
      {"id": "t11", "f": "Característica clínica que distingue la conjuntivitis de Kawasaki frente a la adenoviral o bacteriana", "r": "Es bilateral, respeta típicamente la zona perilímbica («limbic sparing») y NO produce exudado purulento."},
      {"id": "t12", "f": "Estudio cardiológico indispensable desde el ingreso y en seguimiento de todo paciente con Kawasaki", "r": "Ecocardiograma transtorácico basal al diagnóstico, a las 2 semanas y a las 6–8 semanas."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Preescolar de 3 años presenta 6 días de fiebre de 39.2 °C irritable, ojos rojos bilaterales sin secreción purulenta, labios agrietados rojos, lengua en fresa, exantema maculopapular en tronco y edema en dorso de manos y pies.",
        "pregunta": "¿Cuál es el tratamiento inicial de primera línea?",
        "opciones": [
          {"t": "Inmunoglobulina IV 2 g/kg en infusión de 10–12 h más ácido acetilsalicílico 80–100 mg/kg/día dividido en 4 dosis y ecocardiograma basal.", "ok": True, "e": "Correcto: cumple fiebre >= 5 días y 4 criterios clásicos; el tratamiento dentro de 10 días protege arterias coronarias según IMSS-395-10 / AHA."},
          {"t": "Amoxicilina-clavulanato oral por sospecha de escarlatina sin pedir ecocardiograma.", "ok": False, "e": "La escarlatina no suele causar inyección conjuntival ni edema acral marcado, y responde en 24–48 h a penicilina."},
          {"t": "Únicamente ibuprofeno a dosis estándar hasta que ceda la fiebre espontáneamente.", "ok": False, "e": "El ibuprofeno no reemplaza a la IGIV y compite con la acción antiplaquetaria de la aspirina."},
          {"t": "Aplicar vacuna triple viral (SRP) inmediata para estimular inmunidad.", "ok": False, "e": "Error grave; tras IGIV se debe diferir 11 meses."}
        ]
      },
      {
        "id": "p2",
        "caso": "Al niño anterior se le aplicó IGIV 2 g/kg y completó 48 horas afebril con buena evolución.",
        "pregunta": "¿Cómo se ajusta ahora la dosis de ácido acetilsalicílico?",
        "opciones": [
          {"t": "Disminuir a dosis antiagregante de 3–5 mg/kg/día en una sola dosis al día durante 6 a 8 semanas (sujeta a control ecocardiográfico).", "ok": True, "e": "Correcto: transición estándar una vez controlada la fase inflamatoria febril."},
          {"t": "Mantener 100 mg/kg/día durante 12 meses continuos.", "ok": False, "e": "Eleva gravemente toxicidad gástrica y riesgo de salicilismo/Reye."},
          {"t": "Suspender aspirina el mismo día en que cede la fiebre aunque no tenga ecocardiograma de seguimiento.", "ok": False, "e": "La trombocitosis subaguda de las semanas 2–3 incrementa riesgo de trombosis coronaria si se suspende precozmente."},
          {"t": "Cambiar a enoxaparina subcutánea en todos los casos con coronarias normales.", "ok": False, "e": "La anticoagulación se reserva solo para aneurismas gigantes."}
        ]
      },
      {
        "id": "p3",
        "caso": "Lactante de 4 meses tiene fiebre de 38.9 °C desde hace 6 días sin foco claro en exploración, solo leve enrojecimiento conjuntival y labios secos. PCR 8.5 mg/dL, VSG 72 mm/h, albúmina 2.6 g/dL, Hb 9.4 g/dL, 35 leucocitos/campo en EGO con urocultivo negativo.",
        "pregunta": "¿Cuál es el enfoque diagnóstico correcto?",
        "opciones": [
          {"t": "Sospechar enfermedad de Kawasaki incompleta y realizar ecocardiograma urgente + tratamiento con IGIV 2 g/kg si cumple algoritmo.", "ok": True, "e": "Correcto: en menores de 6 meses la presentación incompleta es común y los datos suplementarios confirman indicación urgente."},
          {"t": "Descartar Kawasaki porque solo reúne 2 de los 5 criterios clínicos clásicos.", "ok": False, "e": "Esperar 4–5 criterios en lactantes pequeños produce aneurismas coronarios irreversibles."},
          {"t": "Tratar como infección urinaria bacteriana 14 días pese a urocultivo negativo.", "ok": False, "e": "La piuria estéril con urocultivo estéril es hallazgo típico del Kawasaki."},
          {"t": "Repetir PCR en dos semanas antes de consultar cardiología.", "ok": False, "e": "Sobrepasaría la ventana crítica de los 10 días."}
        ]
      },
      {
        "id": "p4",
        "caso": "Un niño de 4 años recibió IGIV 2 g/kg para Kawasaki hace 2 semanas y le toca su refuerzo de vacuna SRP (sarampión-rubéola-parotiditis).",
        "pregunta": "¿Cuándo debe programarse la aplicación de SRP o vacuna contra varicela?",
        "opciones": [
          {"t": "Diferir 11 meses desde la aplicación de la IGIV 2 g/kg.", "ok": True, "e": "Correcto: la alta carga de anticuerpos de la IGIV neutraliza las vacunas vivas atenuadas."},
          {"t": "Aplicar al día siguiente del egreso hospitalario.", "ok": False, "e": "Resultará ineficaz por bloqueo inmunitario pasivo."},
          {"t": "Diferir únicamente 2 semanas.", "ok": False, "e": "La vida media de la IgG en dosis altas interfiere mucho más tiempo (11 meses para 2 g/kg)."},
          {"t": "Quedan contraindicadas de por vida.", "ok": False, "e": "Solo se posponen 11 meses."}
        ]
      },
      {
        "id": "p5",
        "caso": "Tras completar 10 horas de infusión de IGIV 2 g/kg hace 48 horas, un paciente con Kawasaki persiste con picos febriles de 38.8 °C y reaparece eritema labial.",
        "pregunta": "¿Cómo se cataloga y maneja este cuadro?",
        "opciones": [
          {"t": "Kawasaki resistente a IGIV; administrar segunda dosis de IGIV 2 g/kg IV (o valorar esteroide sistémico / infliximab junto con cardiología pediátrica).", "ok": True, "e": "Correcto: la fiebre >= 36 h después de terminar IGIV indica resistencia y mayor riesgo de lesión coronaria."},
          {"t": "Evolución normal que solo necesita paracetamol 7 días.", "ok": False, "e": "La inflamación persistente daña activamente la pared coronaria."},
          {"t": "Suspender aspirina inmediatamente por alergia a IGIV.", "ok": False, "e": "No indica alergia sino falla terapéutica inicial."},
          {"t": "Cambiar a ceftriaxona en monoterapia.", "ok": False, "e": "No trata la vasculitis refractaria."}
        ]
      },
      {
        "id": "p6",
        "caso": "Un niño de 5 años que recibe AAS a 4 mg/kg/día tras Kawasaki presenta un brote clínico agudo de varicela en su escuela y desarrolla vesículas típicas.",
        "pregunta": "¿Qué riesgo debe prevenirse ajustando su esquema antiagregante con cardiología?",
        "opciones": [
          {"t": "Síndrome de Reye; sustituir temporalmente el ácido acetilsalicílico (ej. por otro antiagregante si tiene aneurismas según cardiólogo) hasta resolver varicela.", "ok": True, "e": "Correcto: la asociación de AAS con varicela o influenza eleva el riesgo de síndrome de Reye."},
          {"t": "Subir la aspirina a 100 mg/kg/día durante la varicela.", "ok": False, "e": "Incrementaría drásticamente el riesgo de síndrome de Reye."},
          {"t": "Administrar IGIV 2 g/kg nuevamente de rutina en todos los casos con varicela.", "ok": False, "e": "No es el manejo estándar de la exposición a varicela salvo casos específicos."},
          {"t": "Agregar ketorolaco IV por 10 días como antiagregante sustituto.", "ok": False, "e": "Los AINEs tradicionales interfieren con antiagregación segura y elevan toxicidad."}
        ]
      },
      {
        "id": "p7",
        "caso": "En un paciente con Kawasaki diagnosticado en el día 13 de enfermedad que todavía presenta fiebre de 38.7 °C, PCR elevada y dilatación coronaria en ecocardiograma.",
        "pregunta": "¿Todavía está indicado aplicar IGIV aunque hayan pasado los primeros 10 días?",
        "opciones": [
          {"t": "Sí; mientras persista fiebre, marcadores inflamatorios altos o enfermedad coronaria en evolución debe administrarse IGIV.", "ok": True, "e": "Correcto: las guías AHA indican tratar también después del día 10 si la inflamación sistémica sigue activa."},
          {"t": "No; pasado el día 10 queda contraindicada la IGIV.", "ok": False, "e": "Nunca está contraindicada si persiste actividad inflamatoria."},
          {"t": "Solo administrar ácido acetilsalicílico a dosis bajas.", "ok": False, "e": "Insuficiente frente a inflamación activa."},
          {"t": "Indicar diurético de asa IV en lugar de IGIV.", "ok": False, "e": "No detiene la vasculitis coronaria activa."}
        ]
      },
      {
        "id": "p8",
        "caso": "¿Qué hallazgo en la exploración ocular apoya el diagnóstico de enfermedad de Kawasaki frente a una conjuntivitis viral o bacteriana?",
        "pregunta": "Seleccione la respuesta correcta:",
        "opciones": [
          {"t": "Inyección conjuntival bilateral bulbar sin exudado purulento y con respeto característico del limbo corneal.", "ok": True, "e": "Correcto: este patrón seco y no purulento es muy típico de Kawasaki."},
          {"t": "Secreción mucopurulenta abundante que pega los párpados.", "ok": False, "e": "Orienta más a infección bacteriana."},
          {"t": "Úlcera dendrítica corneal unilateral.", "ok": False, "e": "Orientaría a queratitis herpética."},
          {"t": "Hifema traumático espontáneo bilateral.", "ok": False, "e": "No es una manifestación clínica característica de enfermedad de Kawasaki."}
        ]
      }
    ],
    "caso": {
      "titulo": "Fiebre prolongada y criterios de Kawasaki en lactante mayor",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Lactante de 11 meses acude por fiebre continua de 39 °C de 7 días de evolución sin respuesta a 3 días de amoxicilina ambulatoria. Irritable, inyección conjuntival bilateral seca sin pus, labios muy rojos fisurados, lengua en fresa, exantema polimorfo y eritema en palmas y plantas.",
          "opciones": [
            {"t": "Diagnosticar enfermedad de Kawasaki clásica, suspender amoxicilina innecesaria, solicitar ecocardiograma basal/laboratorios e iniciar IGIV 2 g/kg IV en 10–12 h + AAS 80–100 mg/kg/día c/6 h.", "ir": "n2", "ok": True, "fb": "Correcto: dentro de la ventana de 10 días se aplica tratamiento completo alineado a GPC IMSS-395-10 y AHA."},
            {"t": "Cambiar antibiótico a azitromicina por sospecha de infección respiratoria atípica y citar en 5 días con cardiología.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: cruzaría el día 12 sin IGIV, disparando riesgo de aneurismas coronarios."}
          ]
        },
        "e1": {
          "texto": "Al día 10 regresa aún febril, más irritable, con PCR en 14 mg/dL, plaquetas subiendo a 640,000/µL y descamación incipiente en puntas de dedos.",
          "opciones": [
            {"t": "Corregir de inmediato: hospitalizar hoy mismo, realizar ecocardiograma urgente y administrar IGIV 2 g/kg + AAS 80–100 mg/kg/día.", "ir": "n2", "ok": False, "fb": "El tratamiento aún previene progresión coronaria si queda en ventana límite, aunque la demora impide sumar acierto."},
            {"t": "Suspender antibióticos y mandar solo con paracetamol porque ya empezó a descamar.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Mientras haya fiebre e inflamación sin IGIV persiste riesgo de aneurisma coronario o trombosis."}
          ]
        },
        "n2": {
          "texto": "El ecocardiograma inicial reporta arterias coronarias con diámetro normal (Z-score +1.1) sin derrame pericárdico. A las 48 horas tras la infusión de IGIV el lactante está afebril y de mejor ánimo.",
          "opciones": [
            {"t": "Reducir AAS a dosis antiagregante de 3–5 mg/kg/día en una toma diaria, programar ecocardiograma de control en 2 y 6–8 semanas y vacunar contra influenza en temporada.", "ir": "n3", "ok": True, "fb": "Correcto: cumple esquema posfebril y seguimiento ecocardiográfico estándar."},
            {"t": "Suspender el AAS el mismo día por ausencia de aneurismas basales.", "ir": "fin_mal", "ok": False, "fb": "Los aneurismas pueden desarrollarse en fase subaguda (semanas 2–3) cuando suben las plaquetas."}
          ]
        },
        "n3": {
          "texto": "Al cumplir 12 meses de edad en el centro de salud preguntan si deben aplicarle su vacuna triple viral (SRP) y varicela ahora, a un mes de haber recibido IGIV 2 g/kg.",
          "opciones": [
            {"t": "Indicar diferir SRP y varicela hasta completar 11 meses desde la infusión de IGIV, manteniendo el esquema de vacunas inactivadas sin retraso.", "ir": "fin_ok", "ok": True, "fb": "Correcto: protege inmunogenicidad vacunal evitando neutralización por IgG exógena."},
            {"t": "Aplicar SRP inmediatamente sin importar la inmunoglobulina.", "ir": "fin_mal", "ok": False, "fb": "La vacuna quedará bloqueada y el niño desprotegido frente al sarampión."}
          ]
        },
        "fin_ok": {"texto": "Recuperación completa con coronarias normales a las 8 semanas. Enseñanza: reconocer fiebre >= 5 días + criterios clásicos/incompletos, dar IGIV 2 g/kg + AAS 80–100 → 3–5 mg/kg/día oportunamente y diferir vacunas vivas 11 meses.", "fin": True},
        "fin_mal": {"texto": "Ectasia o aneurismas coronarios evitables o falla de protección vacunal. Enseñanza: nunca diferir IGIV ante diagnóstico de Kawasaki ni olvidar la espera de 11 meses para SRP/varicela.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "meningitis-bacteriana-pediatrica",
    "titulo": "Meningitis bacteriana en pediatría",
    "anio": "R2",
    "minutos": 25,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "IDSA Practice Guidelines for the Management of Bacterial Meningitis", "anio": 2004},
      {"nombre": "NICE Guideline NG240: Meningitis (bacterial) and meningococcal disease: recognition, diagnosis and management", "anio": 2024},
      {"nombre": "Guía de Práctica Clínica IMSS sobre meningitis bacteriana en pediatría", "anio": "POR PRECISAR"}
    ],
    "resumen": {
      "intro": "La etiología y el esquema antimicrobiano de la meningitis bacteriana pediátrica dependen críticamente de la edad del paciente: en neonatos predominan estreptococos del grupo B, E. coli y Listeria monocytogenes, mientras que desde el mes a tres meses en adelante lideran S. pneumoniae y N. meningitidis. Reconocer signos inespecíficos en lactantes y actuar sin retrasar antibióticos salva vidas y audición.",
      "secciones": [
        {
          "titulo": "Etiología por edad y signos tempranos en lactantes",
          "puntos": [
            "En recién nacidos y lactantes < 1–3 meses raramente existe rigidez de nuca o signos de Kernig/Brudzinski; sospechar ante fiebre o hipotermia, letargia, irritabilidad paradójica al cargar, rechazo al alimento, apneas o fontanela anterior abombada.",
            "< 1 mes (neonato): Streptococcus agalactiae (grupo B), Escherichia coli y Listeria monocytogenes.",
            "1 a 3 meses: transición; cubrir tanto patógenos neonatales como neumococo y meningococo. > 3 meses a 18 años: Streptococcus pneumoniae y Neisseria meningitidis (Haemophilus influenzae b solo en no vacunados o inmunocomprometidos)."
          ]
        },
        {
          "titulo": "Punción lumbar vs contraindicaciones y antibiótico inmediato",
          "puntos": [
            "Realizar punción lumbar salvo contraindicación: inestabilidad cardiovascular/respiratoria, focalización neurológica, bradicardia con hipertensión (triada de Cushing), pupilas anisocóricas, papiledema o sospecha de coagulopatía/trombocitopenia grave.",
            "SI SE DIFIERE la punción lumbar por inestabilidad o tomografía previa, tomar hemocultivo e INICIAR ANTIBIÓTICOS IV DE INMEDIATO sin demora (NICE NG240 2024).",
            "Púrpura petequial no blanqueable que se extiende rápidamente: sospecha máxima de sepsis meningocócica; antibiótico IV inmediato + aislamiento de gotas + reanimación cuidadosa de choque."
          ]
        },
        {
          "titulo": "Esquemas empíricos por edad y dexametasona",
          "puntos": [
            "Neonato (< 1 mes): ampicilina (cubre Listeria y enterococos) MÁS cefotaxima IV (evitar ceftriaxona en neonato con hiperbilirrubinemia o calcio IV por riesgo de precipitación biliar/pulmonar) o ampicilina + gentamicina según protocolo neonatal (dosis por peso y edad posnatal POR PRECISAR).",
            "1–3 meses: ceftriaxona o cefotaxima + vancomicina + ampicilina (para cubrir Listeria en ventana gris).",
            "> 3 meses: ceftriaxona (100 mg/kg/día dividido c/12 h, máx. 4,000 mg/día) o cefotaxima MÁS vancomicina (60 mg/kg/día dividido c/6 h; máx. POR PRECISAR) para cubrir neumococo resistente. Dexametasona 0.15 mg/kg IV c/6 h × 2–4 días antes/junto a la primera dosis antibiótica especialmente si se sospecha H. influenzae b o neumococo en > 6 semanas (no en neonatos)."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Antibioticoterapia empírica en meningitis pediátrica por grupo etario",
        "columnas": ["Edad", "Microorganismos clave", "Esquema IV empírico inicial"],
        "filas": [
          ["< 1 mes (neonato)", "S. agalactiae, E. coli, Listeria", "Ampicilina + Cefotaxima IV (evitar ceftriaxona en neonato ictérico o con calcio)"],
          ["1–3 meses", "Transición neonatal + neumococo", "Cefotaxima/Ceftriaxona + Vancomicina + Ampicilina IV"],
          ["> 3 meses – 18 años", "S. pneumoniae, N. meningitidis", "Ceftriaxona (100 mg/kg/día, máx. 4 g/día) + Vancomicina 60 mg/kg/día (+ Dexametasona selectiva)"]
        ]
      },
      "perlas": [
        "En el neonato con meningitis SIEMPRE elige cefotaxima en lugar de ceftriaxona porque la ceftriaxona desplaza bilirrubina de la albúmina y precipita con sales de calcio IV.",
        "La fontanela tensa/abombada o la irritabilidad extrema al consolar («irritabilidad paradójica») sustituyen a la rigidez de nuca en el lactante menor.",
        "Toda meningitis bacteriana pediátrica recuperada necesita evaluación audiológica (potenciales o audiometría) antes o pronto tras el alta para detectar hipoacusia neurosensorial temprana."
      ],
      "banderas_rojas": [
        "Bradicardia + hipertensión + respiración irregular (triada de Cushing): hipertensión intracraneal con riesgo inminente de enclavamiento (NUNCA hacer punción lumbar).",
        "Púrpura equimótica progresiva con llenado capilar lento: meningococemia fulminante (antibiótico en minutos).",
        "Presencia de sodio < 130 mmol/L durante las primeras 48 horas (SIADH): restringir solo sobrecarga libre excesiva vigilando no provocar hipovolemia."
      ]
    },
    "novedades": [
      {"anio": 2024, "texto": "NICE NG240 (2024) reitera iniciar antibióticos parenterales en la primera hora ante sospecha de meningitis bacteriana o sepsis meningocócica sin retrasos por imagen ni punción lumbar en niños inestables."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir Pedi Assist", "href": "../pedi/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Tres agentes bacterianos principales en meningitis neonatal (< 28 días)", "r": "Streptococcus agalactiae (grupo B), Escherichia coli y Listeria monocytogenes."},
      {"id": "t2", "f": "¿Por qué se prefiere cefotaxima sobre ceftriaxona en neonatos?", "r": "La ceftriaxona compite por albúmina desplazando bilirrubina (riesgo de kernícterus) y puede formar precipitados insolubles con soluciones con calcio."},
      {"id": "t3", "f": "Dosis diaria total de ceftriaxona en meningitis en mayores de 1–3 meses", "r": "100 mg/kg/día dividida cada 12 horas (máximo absoluto 4,000 mg/día)."},
      {"id": "t4", "f": "Razón por la cual se añade vancomicina en > 1–3 meses en esquema empírico", "r": "Cubrir cepas de Streptococcus pneumoniae resistentes a penicilina y cefalosporinas hasta tener antibiograma."},
      {"id": "t5", "f": "Signo físico específico del lactante que equivale a hipertensión intracraneal antes de cerrar suturas", "r": "Fontanela anterior tensa y abombada en reposo (sin llanto) e incremento rápido del perímetro cefálico."},
      {"id": "t6", "f": "Contraindicaciones claras de punción lumbar inmediata en urgencias pediátricas", "r": "Choque o compromiso respiratorio, déficit focal, signos de herniación (triada de Cushing, anisocoria), Glasgow muy bajo o coagulopatía/trombocitopenia grave."},
      {"id": "t7", "f": "Dosis pediátrica de dexametasona coadyuvante en > 6 semanas (no neonatos)", "r": "0.15 mg/kg/dosis IV cada 6 horas durante 2–4 días, aplicada antes o junto con la primera dosis antibiótica."},
      {"id": "t8", "f": "Patógeno principal en quien se demostró reducción de hipoacusia grave con dexametasona temprana en niños", "r": "Haemophilus influenzae tipo b (y beneficio discutido en neumococo)."},
      {"id": "t9", "f": "Evaluación obligatoria posterior a cualquier meningitis bacteriana infantil", "r": "Tamizaje o evaluación formal de la audición (hasta ~10–30 % según agente pueden desarrollar hipoacusia neurosensorial)."},
      {"id": "t10", "f": "Complicación endocrino-electrolítica común en las primeras 48 h de meningitis bacteriana", "r": "Síndrome de secreción inapropiada de hormona antidiurética (SIADH) con hiponatremia."},
      {"id": "t11", "f": "Manejo ante sospecha de meningococemia con lesiones purpúricas que no desaparecen a la vitropresión", "r": "Antibiótico IV inmediato (ceftriaxona), reanimación hemodinámica sin demora, precauciones de gotas y quimioprofilaxis a contactos."},
      {"id": "t12", "f": "¿Qué estudio detecta rápidamente derrame o empiema subdural ante fiebre persistente > 48–72 h pese a tratamiento?", "r": "Ultrasonido transfontanelar (si fontanela permeable) o tomografía/resonancia cerebral con contraste."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Recién nacido de 9 días de vida consulta por rechazo al seno materno, letargia, T 35.8 °C y apneas breves; fontanela levemente llena, sin rigidez de nuca.",
        "pregunta": "¿Qué esquema antibiótico empírico IV es el más adecuado al ingreso tras cultivos/PL (si estable)?",
        "opciones": [
          {"t": "Ampicilina + cefotaxima IV (ajustadas a edad posnatal y peso).", "ok": True, "e": "Correcto: cubre S. agalactiae, Listeria (con ampicilina) y bacilos G(-) evitando toxicidad de ceftriaxona en neonato."},
          {"t": "Ceftriaxona + clindamicina IV.", "ok": False, "e": "No cubre Listeria y la ceftriaxona está contraindicada en hiperbilirrubinemia neonatal/calcio."},
          {"t": "Amoxicilina oral más paracetamol en casa.", "ok": False, "e": "La sepsis/meningitis neonatal es rápidamente letal sin tratamiento IV."},
          {"t": "Vancomicina + aciclovir exclusivamente sin cobertura gramnegativa.", "ok": False, "e": "Deja sin cubrir E. coli."}
        ]
      },
      {
        "id": "p2",
        "caso": "Niño de 4 años llega con fiebre de 39.6 °C, somnolencia, FC 52 lpm, PA 136/88 mmHg y anisocoria derecha de reciente aparición.",
        "pregunta": "¿Cuál es la prioridad inmediata respecto a la punción lumbar?",
        "opciones": [
          {"t": "NO realizar punción lumbar; tomar hemocultivos, dar ceftriaxona + vancomicina IV de inmediato, manejar hipertensión intracraneal (vía aérea, cabecera 30°, osmoterapia si indicada) y hacer TC craneal.", "ok": True, "e": "Correcto: signos claros de herniación (triada de Cushing + anisocoria); puncionar es letal."},
          {"t": "Realizar punción lumbar urgente primero para confirmar pleocitosis antes de dar antibióticos.", "ok": False, "e": "Precipitaría enclavamiento transtentorial/amigdalino."},
          {"t": "Dar dexametasona oral y mandar a domicilio con alarma.", "ok": False, "e": "Emergencia crítica de PIC."},
          {"t": "Esperar 3 horas a la tomografía sin tomar hemocultivos ni iniciar antibióticos.", "ok": False, "e": "Nunca demorar el inicio antimicrobiano."}
        ]
      },
      {
        "id": "p3",
        "caso": "Preescolar de 5 años (20 kg) con vacunación incompleta presenta meningitis bacteriana aguda por diplococos gramnegativos en LCR (meningococo), estable.",
        "pregunta": "¿Cuál es la dosis diaria correcta de ceftriaxona IV en este niño?",
        "opciones": [
          {"t": "2,000 mg/día (100 mg/kg/día dividido en 1,000 mg IV cada 12 horas).", "ok": True, "e": "Correcto: dosis meníngea pediátrica estándar de 100 mg/kg/día (tope adulto 4,000 mg/día)."},
          {"t": "500 mg cada 24 horas.", "ok": False, "e": "Dosis insuficiente que no logra esterilizar adecuadamente el LCR."},
          {"t": "6,000 mg/día.", "ok": False, "e": "Supera el tope máximo absoluto adulto de 4,000 mg/día."},
          {"t": "200 mg VO cada 12 horas.", "ok": False, "e": "Requiere vía intravenosa."}
        ]
      },
      {
        "id": "p4",
        "caso": "Un lactante de 7 semanas de vida acude por fiebre, irritabilidad inconsolable al cargarlo y LCR con 1,800 leucocitos/µL (85 % neutrófilos).",
        "pregunta": "¿Por qué conviene mantener ampicilina junto con cefotaxima/ceftriaxona + vancomicina entre 1 y 3 meses de edad?",
        "opciones": [
          {"t": "Porque entre 1 y 3 meses persiste riesgo superpuesto de Listeria monocytogenes y Streptococcus agalactiae junto con gérmenes comunitarios.", "ok": True, "e": "Correcto: los betalactámicos cefalosporínicos no cubren Listeria."},
          {"t": "Porque la ampicilina trata virus herpes simple.", "ok": False, "e": "No tiene acción antiviral."},
          {"t": "Para neutralizar la vancomicina.", "ok": False, "e": "Incorrecto."},
          {"t": "Porque en esa edad el neumococo es sensible exclusivamente a ampicilina.", "ok": False, "e": "Falso; la resistencia neumocócica motiva agregar vancomicina."}
        ]
      },
      {
        "id": "p5",
        "caso": "Niño de 3 años internado por meningitis por H. influenzae tipo b o S. pneumoniae completa exitosamente 10 días de tratamiento IV y se recupera sin parálisis motora.",
        "pregunta": "¿Qué estudio de tamizaje secuencial es obligatorio realizar por protocolo antes o poco después del egreso?",
        "opciones": [
          {"t": "Evaluación audiológica formal (audiometría o emisiones/potenciales según edad).", "ok": True, "e": "Correcto: la hipoacusia neurosensorial es la secuela neurológica más común y su detección temprana permite rehabilitación oportuna."},
          {"t": "Endoscopia digestiva alta.", "ok": False, "e": "Sin relación."},
          {"t": "Electrocardiograma de esfuerzo anual.", "ok": False, "e": "Corresponde a enfermedad coronaria/Kawasaki, no meningitis."},
          {"t": "Radiografía de huesos largos.", "ok": False, "e": "No está indicada."}
        ]
      },
      {
        "id": "p6",
        "caso": "Al tercer día de tratamiento en un niño con meningitis bacteriana, la madre refiere mejoría pero se observa sodio sérico en 127 mmol/L con osmolaridad urinaria alta, sin datos de deshidratación.",
        "pregunta": "¿Cuál es la causa más probable?",
        "opciones": [
          {"t": "Síndrome de secreción inapropiada de hormona antidiurética (SIADH) secundario a inflamación del SNC.", "ok": True, "e": "Correcto: requiere vigilancia cuidadosa de balance hídrico para evitar edema cerebral por hipoosmolaridad sin deshidratar al niño."},
          {"t": "Diabetes insípida central.", "ok": False, "e": "La diabetes insípida causa hipernatremia con poliuria e hipoosmolaridad urinaria."},
          {"t": "Reacción adversa directa de la vancomicina.", "ok": False, "e": "Vancomicina causa síndrome de infusión o nefrotoxicidad, no SIADH clásico."},
          {"t": "Error obligatorio del laboratorio por bilirrubina.", "ok": False, "e": "No aplica en hipernatremia/hiponatremia real."}
        ]
      },
      {
        "id": "p7",
        "caso": "Lactante de 8 meses en tratamiento por meningitis por S. pneumoniae presenta al día 5 reaparición de fiebre de 38.5 °C, abombamiento nuevo de fontanela y crisis convulsiva focal tras haber mejorado inicialmente.",
        "pregunta": "¿Qué complicación neuroquirúrgica o parenquimatosa debe descartarse con neuroimagen contrastada?",
        "opciones": [
          {"t": "Derrame o empiema subdural, absceso cerebral o hidrocefalia aguda.", "ok": True, "e": "Correcto: la persistencia o recurrencia de fiebre + focalización tras 72 h obliga a buscar colecciones subdurales o absceso."},
          {"t": "Faringitis viral coincidente como única explicación sin revisar el cráneo.", "ok": False, "e": "Peligroso ignorar fiebre recurrente y crisis focal durante meningitis."},
          {"t": "Crisis febril simple benigna sin trascendencia.", "ok": False, "e": "Una crisis focal durante meningitis es sintomática complicada, nunca crisis febril simple."},
          {"t": "Suspender antibióticos porque ya cumplió 5 días totales.", "ok": False, "e": "La meningitis bacteriana exige mínimo 10–14 días (o 14–21 en gramnegativos)."}
        ]
      },
      {
        "id": "p8",
        "caso": "Niño de 6 años llega con fiebre de 40 °C y 12 petequias en tronco y muslos que no palidecen al presionar con un vaso de vidrio; extremidades frías y llenado capilar de 4 segundos.",
        "pregunta": "¿Cuál es la acción inmediata más salvadora?",
        "opciones": [
          {"t": "Obtener acceso vascular/intraóseo, administrar ceftriaxona IV inmediata + expansión hídrica controlada y vigilancia estrecha de vía aérea/vasopresores.", "ok": True, "e": "Correcto: cuadro clínico clásico de sepsis meningocócica que mata en horas si se esperan exámenes."},
          {"t": "Esperar 4 horas el resultado del perfil de coagulación antes del primer antibiótico.", "ok": False, "e": "Demora letal."},
          {"t": "Aplicar compresas tibias y dar alta con ibuprofeno.", "ok": False, "e": "Mortalidad extrema sin manejo hospitalario urgente."},
          {"t": "Solicitar pruebas cutáneas de alergia antes del antibiótico.", "ok": False, "e": "El retraso es fatal y no existe alergia que justifique demorar manejo crítico sin alternativa."}
        ]
      }
    ],
    "caso": {
      "titulo": "Meningitis aguda pediátrica con signos de hipertensión intracraneal",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Escolar de 7 años (24 kg) traído por fiebre de 39.4 °C, cefalea intensa, vómitos en proyectil y letargia desde hace 12 horas. Al ingreso tiene Glasgow 10, PA 132/86 mmHg, FC 56 lpm (bradicardia relativa), rigidez de nuca y papiledema dudoso.",
          "opciones": [
            {"t": "NO realizar punción lumbar; tomar hemocultivos, iniciar dexametasona (0.15 mg/kg IV) + ceftriaxona 100 mg/kg/día (c/12 h, máx. 4 g/día) + vancomicina 60 mg/kg/día IV, elevar cabecera 30° y realizar TC craneal.", "ir": "n2", "ok": True, "fb": "Correcto: bradicardia + hipertensión + letargia alertan contra punción lumbar por riesgo de herniación; se inicia esquema empírico inmediato."},
            {"t": "Hacer punción lumbar de inmediato para confirmar el diagnóstico antes de iniciar antibióticos.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: puncionar con signos de hipertensión intracraneal conlleva altísimo riesgo de herniación transtentorial o amigdalina."}
          ]
        },
        "e1": {
          "texto": "Mientras posicionan al niño en decúbito lateral para la punción, la FC cae a 46 lpm y la pupila derecha se dilata brevemente; el médico adscrito aborta la punción antes de insertar la aguja.",
          "opciones": [
            {"t": "Corregir de inmediato: recostar con cabecera a 30°, asegurar vía aérea/O2, dar manitol o salina hipertónica según protocolo PIC, tomar hemocultivos e iniciar dexametasona + ceftriaxona + vancomicina IV ya.", "ir": "n2", "ok": False, "fb": "Abandonar la punción y dar tratamiento urgente rescata al niño, sin contar acierto inicial."},
            {"t": "Insertar de todas formas la aguja espinal para sacar 10 mL de LCR rápido.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Desencadena enclavamiento amigdalino fatal."}
          ]
        },
        "n2": {
          "texto": "La TC muestra edema cerebral difuso sin masas ni herniación irreversible; tras control inicial de PIC, en el hemocultivo crece a las 24 h Streptococcus pneumoniae sensible a ceftriaxona (pero pendiente CMI final).",
          "opciones": [
            {"t": "Mantener ceftriaxona + vancomicina hasta confirmar sensibilidad plena a betalactámicos en antibiograma y continuar vigilancia neurológica y de sodio sérico.", "ir": "n3", "ok": True, "fb": "Correcto: protege ante resistencia parcial mientras se completa antibiograma y vigila SIADH."},
            {"t": "Suspender ceftriaxona y pasar a penicilina oral el día 2.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Fracaso terapéutico grave con recaída meníngea."}
          ]
        },
        "n3": {
          "texto": "Con antibiograma confirmando sensibilidad plena se suspende vancomicina y completa 10 días de ceftriaxona IV con recuperación neurológica completa.",
          "opciones": [
            {"t": "Solicitar evaluación audiológica formal antes del egreso o pronto seguimiento y verificar esquema de vacunación antineumocócica.", "ir": "fin_ok", "ok": True, "fb": "Correcto: detecta precozmente posible hipoacusia neurosensorial posmeningítica."},
            {"t": "Egresar sin pruebas auditivas ni cita de seguimiento neurológico.", "ir": "fin_mal", "ok": False, "fb": "Puede pasar inadvertida hipoacusia afectando lenguaje y desempeño escolar."}
          ]
        },
        "fin_ok": {"texto": "Recuperación neurológica sin secuelas mayores. Enseñanza: ante sospecha clínica con datos de hipertensión intracraneal se omite PL inicial pero NUNCA se retrasan antibióticos empíricos IV ni se olvida el tamizaje auditivo.", "fin": True},
        "fin_mal": {"texto": "Enclavamiento cerebral o secuela grave prevenible. Enseñanza: priorizar signos de herniación antes de puncionar y aplicar antibiótico IV en la primera hora.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "invaginacion-intestinal-estenosis-pilorica",
    "titulo": "Invaginación intestinal y estenosis hipertrófica del píloro",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "WSES / Pediatric Surgical Reference: Intussusception & Hypertrophic Pyloric Stenosis Principles", "anio": "POR PRECISAR"},
      {"nombre": "Guía de Práctica Clínica IMSS sobre invaginación intestinal / estenosis hipertrófica del píloro", "anio": "POR PRECISAR"}
    ],
    "resumen": {
      "intro": "La estenosis hipertrófica del píloro y la invaginación intestinal representan las dos urgencias obstructivas gastrointestinales clásicas del lactante fuera del periodo neonatal inmediato. Aunque ambas requieren confirmación ecográfica rápida y reanimación hidroelectrolítica previa, difieren radicalmente en edad de presentación, tipo de vómito, trastorno ácido-base y resolución (piloroplastia de Ramstedt tras corregir alcalosis vs reducción neumática/hidrostática en invaginación).",
      "secciones": [
        {
          "titulo": "Estenosis hipertrófica del píloro (2 a 8 semanas de vida)",
          "puntos": [
            "Cuadro típico: lactante de 3 a 6 semanas (más común en primogénitos varones o exposición temprana a eritromicina) con vómitos progresivos NO biliosos, en proyectil inmediatamente posprandiales, con apetito voraz («vómito con hambre») y pérdida de peso.",
            "Hallazgo clínico-ecográfico: oliva pilórica palpable en cuadrante superior derecho tras vaciar estómago; en ultrasonido muscular pilórico con grosor >= 3–4 mm y longitud del canal pilórico >= 15–17 mm.",
            "Trastorno metabólico clásico: alcalosis metabólica hipoclorémica e hipokalémica (con aciduria paradójica tardía). Regla de oro quirúrgica: NO es emergencia de quirófano a la media noche; PRIMERO rehidratar y corregir cloruro/potasio/bicarbonato hasta tener cloro >= 100 mEq/L, potasio normal y bicarbonato < 28–30 mEq/L antes de la piloromiotomía de Fredet-Ramstedt (evita apnea posanestésica por alcalosis)."
          ]
        },
        {
          "titulo": "Invaginación intestinal (5 meses a 3 años; pico 5–10 meses)",
          "puntos": [
            "Fisiopatología más frecuente: invaginación ileocólica por hipertrofia de placas de Peyer tras infección viral (o punto guía patológico como divertículo de Meckel o linfoma en niños mayores de 2–3 años).",
            "Cuadro clínico: episodios súbitos e intermitentes de dolor cólico intenso con flexión de piernas sobre abdomen seguidos de periodos de letargia o calma, masa en «morcilla» en cuadrante superior derecho y evacución tardía en «jalea de grosella» (moco con sangre = isquemia mucosa).",
            "Diagnóstico por ultrasonido abdominal con sensibilidad ~98–100 %: imagen en «diana» o «tiro al blanco» (donut) en corte transversal y «pseudorriñón» en longitudinal."
          ]
        },
        {
          "titulo": "Reducción en invaginación intestinal: enema vs cirugía",
          "puntos": [
            "En paciente estable SIN signos de peritonitis ni neumoperitoneo (perforación): tratamiento de elección es la reducción no quirúrgica guiada por imagen (enema neumático con aire u hidroestático con solución salina/ultrasonido), previa hidratación y valoración por cirugía pediátrica.",
            "Contraindicaciones absolutas de enema: signos de irritación peritoneal, aire libre en placa, inestabilidad hemodinámica/choque séptico.",
            "En caso de perforación, choque, fracaso de enema o sospecha de punto guía patológico recurrente: laparoscopia o laparotomía para reducción manual suave (exprimiendo retrógradamente, no halando) o resección si necrosis."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Comparativa clave: Estenosis pilórica vs Invaginación intestinal",
        "columnas": ["Característica", "Estenosis hipertrófica del píloro", "Invaginación intestinal"],
        "filas": [
          ["Edad clásica y clínica", "3–6 semanas; vómito NO bilioso en proyectil con hambre", "5–18 meses; llanto cólico episódico, letargo y jalea de grosella"],
          ["Signo ecográfico", "Músculo pilórico >= 3–4 mm, canal >= 15–17 mm", "Imagen en «diana / donut» o «pseudorriñón»"],
          ["Urgencia quirúrgica", "Diferida hasta corregir hidratación y alcalosis hipoclorémica", "Reducción inmediata (aire/salina si estable sin peritonitis; cirugía si alarma)"]
        ]
      },
      "perlas": [
        "En estenosis hipertrófica del píloro la cirugía NUNCA va antes de corregir el cloro y la alcalosis metabólica: operar con alcalosis causa depresión respiratoria posanestésica prolongada.",
        "La evacuación en «jalea de grosella» en la invaginación intestinal es un signo TARDÍO de isquemia mucosa; no esperes a verla si el lactante ya tiene cólicos paroxísticos + letargo + signo en diana.",
        "Si un niño de 5 años presenta invaginación intestinal o recurre > 2 veces en un lactante, sospecha siempre un punto guía anatómico (divertículo de Meckel, pólipo o linfoma de Burkitt)."
      ],
      "banderas_rojas": [
        "Vómito francamente BILIOSO en neonato o lactante pequeño: hasta demostrar lo contrario pensar en vólvulo por malrotación intestinal (urgencia quirúrgica inmediata, NO estenosis pilórica).",
        "Intentar enema hidrostático o neumático cuando existe peritonitis, choque o neumoperitoneo.",
        "Llevar a piloromiotomía a un lactante con bicarbonato de 36 mEq/L y cloro de 82 mEq/L antes de rehidratar con solución salina + KCl."
      ]
    },
    "novedades": [],
    "enlaces_assist": [
      {"etiqueta": "Abrir Pedi Assist", "href": "../pedi/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Alteración hidroelectrolítica y ácido-base clásica de estenosis hipertrófica del píloro", "r": "Alcalosis metabólica hipoclorémica e hipokalémica (con aciduria paradójica en fases graves)."},
      {"id": "t2", "f": "Medidas ecográficas diagnósticas habituales de estenosis hipertrófica del píloro", "r": "Grosor muscular >= 3–4 mm y longitud del canal pilórico >= 15–17 mm."},
      {"id": "t3", "f": "Conducta preoperatoria obligatoria en estenosis pilórica antes de entrar a quirófano", "r": "Rehidratar con solución salina 0.9 % (con KCl una vez confirmada diuresis) hasta normalizar cloro (>= 100 mEq/L) y bicarbonato (< 28–30 mEq/L)."},
      {"id": "t4", "f": "Técnica quirúrgica estándar para estenosis hipertrófica del píloro", "r": "Piloromiotomía extramucosa de Fredet-Ramstedt (abierta o laparoscópica)."},
      {"id": "t5", "f": "¿Qué patología letal debes sospechar ante vómito BILIOSO en las primeras semanas de vida?", "r": "Malrotación intestinal con vólvulo de intestino medio (o atresia duodenal/intestinal), NUNCA estenosis pilórica."},
      {"id": "t6", "f": "Imagen ecográfica patognomónica de invaginación intestinal", "r": "Signo de la «diana / donut» en corte transversal y «pseudorriñón» en corte longitudinal."},
      {"id": "t7", "f": "Tratamiento de primera línea de invaginación intestinal sin peritonitis ni perforación", "r": "Reducción con enema neumático (aire) o hidrostático guiado por fluoroscopia o ultrasonido."},
      {"id": "t8", "f": "Contraindicaciones absolutas para intentar reducción por enema en invaginación", "r": "Peritonitis, neumoperitoneo (perforación) o choque/inestabilidad hemodinámica persistente."},
      {"id": "t9", "f": "Ubicación anatómica de la mayoría de invaginaciones en lactantes", "r": "Ileocólica (íleon terminal introducido en el ciego/colon ascendente)."},
      {"id": "t10", "f": "Significado de heces en «jalea de grosella» en invaginación", "r": "Descamación mucosa isquémica mezclada con moco y sangre; signo relativamente tardío."},
      {"id": "t11", "f": "Puntos guía anatómicos frecuentes cuando la invaginación ocurre fuera de edad típica (> 3–4 años)", "r": "Divertículo de Meckel, pólipos juveniles, púrpura de Henoch-Schönlein o linfoma intestinal."},
      {"id": "t12", "f": "Dato sobre alimentación de prueba tras piloromiotomía exitosa", "r": "Puede presentarse algún vómito aislado leve por edema residual en primeras 24 horas sin significar miotomía incompleta."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Lactante varón de 4 semanas presenta vómitos no biliosos progresivos después de cada toma desde hace 8 días y llora buscando pecho de inmediato. Ultrasonido muestra píloro de 4.5 mm de grosor y 18 mm de longitud. Electrolitos: Na 136, K 3.1, Cl 84, HCO3 35 mEq/L.",
        "pregunta": "¿Cuál es la conducta inmediata más segura?",
        "opciones": [
          {"t": "Ingresar a quirófano de inmediato esa misma noche antes de canalizar electrolitos.", "ok": False, "e": "Operar con alcalosis hipoclorémica grave provoca apnea posanestésica y morbilidad respiratoria."},
          {"t": "Ayuno, hidratación con solución salina al 0.9 % (agregando KCl tras comprobar diuresis) para corregir cloro y alcalosis metabólica, y programar piloromiotomía de Ramstedt una vez estabilizado metabólicamente.", "ok": True, "e": "Correcto: la corrección hidroelectrolítica es la prioridad absoluta preoperatoria."},
          {"t": "Administrar solución bicarbonatada IV para amortiguar el estómago.", "ok": False, "e": "Agrava fatalmente la alcalosis metabólica."},
          {"t": "Dar omeprazol oral y alta a domicilio.", "ok": False, "e": "Es una obstrucción mecánica que requiere piloromiotomía."}
        ]
      },
      {
        "id": "p2",
        "caso": "Lactante de 8 meses previamente sano inicia hace 6 horas con episodios súbitos de llanto agudo cada 15 minutos encogiendo las rodillas al pecho, intercalados con periodos marcados de somnolencia y 1 vómito. Ultrasonido demuestra imagen en «diana» de 3.2 cm en flanco derecho; abdomen blando sin defensa ni aire libre.",
        "pregunta": "¿Cuál es el tratamiento inicial de elección tras hidratación?",
        "opciones": [
          {"t": "Reducción con enema neumático (aire) o hidrostático guiado por imagen con cirujano pediatra avisado.", "ok": True, "e": "Correcto: en niño estable sin peritonitis ni perforación logra éxito en > 80–90 % evitando cirugía abierta."},
          {"t": "Laparotomía inmediata con resección obligatoria del íleon terminal.", "ok": False, "e": "Solo se reseca en cirugía si fracasa enema y hay necrosis o perforación."},
          {"t": "Antibióticos y alta con dieta líquida esperando expulsión espontánea.", "ok": False, "e": "Progresará a necrosis intestinal y perforación."},
          {"t": "Colonoscopia evacuante.", "ok": False, "e": "No es el método terapéutico estándar y eleva perforación."}
        ]
      },
      {
        "id": "p3",
        "caso": "Recién nacido de 6 días presenta inicio agudo de vómitos francamente verdes (biliosos) y distensión epigástrica.",
        "pregunta": "¿Cuál diagnóstico es prioritario descartar DE EMERGENCIA antes de pensar en estenosis pilórica?",
        "opciones": [
          {"t": "Malrotación intestinal con vólvulo del intestino medio (estudio contrastado alto urgente si estable / cirugía inmediata).", "ok": True, "e": "Correcto: el vómito bilioso neonatal es malrotación con vólvulo hasta probar lo contrario, con riesgo de necrosis de todo el intestino delgado en horas."},
          {"t": "Estenosis hipertrófica del píloro.", "ok": False, "e": "El píloro está antes de la ampolla de Vater, por lo que sus vómitos son NO biliosos y rara vez ocurren antes de la 2.ª semana."},
          {"t": "Alergia a proteína de leche de vaca leve.", "ok": False, "e": "Nunca justifica retrasar descarte de vólvulo ante vómito bilioso neonatal."},
          {"t": "Reflujo gastroesofágico fisiológico del lactante.", "ok": False, "e": "Las regurgitaciones fisiológicas nunca contienen bilis verde intensa."}
        ]
      },
      {
        "id": "p4",
        "caso": "Niño de 9 meses con invaginación intestinal de 36 horas de evolución llega pálido, taquicárdico (FC 176 lpm), PA 66/38 mmHg, abdomen distendido doloroso al mínimo tacto con resistencia muscular difusa y evacuación en jalea de grosella.",
        "pregunta": "¿Está indicado realizar enema neumático o hidrostático en radiología?",
        "opciones": [
          {"t": "No; la peritonitis e inestabilidad hemodinámica son contraindicaciones absolutas de enema: requiere reanimación urgente, antibióticos y laparotomía.", "ok": True, "e": "Correcto: el enema sobre asa necrótica o perforada provoca ruptura explosiva y peritonitis masiva."},
          {"t": "Sí, intentar enema con el doble de presión para desinvaginar rápido.", "ok": False, "e": "Altísimo riesgo de perforación iatrogénica."},
          {"t": "Sí, pero solo usando bario hiperosmolar.", "ok": False, "e": "Contraindicado absolutamente."},
          {"t": "Aplicar metoclopramida IV para deshacer la invaginación.", "ok": False, "e": "Procinéticos están contraindicados en obstrucción intestinal mecánica."}
        ]
      },
      {
        "id": "p5",
        "caso": "En la fisiopatología metabólica de la estenosis pilórica prolongada, ¿qué ocurre con el potasio y por qué la orina puede volverse ácida («aciduria paradójica»)?",
        "pregunta": "Seleccione la explicación correcta:",
        "opciones": [
          {"t": "La hipovolemia activa aldosterona y, al agotarse el potasio/cloro en túbulo renal para reabsorber sodio, la célula tubular excreta H+ en lugar de K+, acidificando la orina pese a la alcalosis.", "ok": True, "e": "Correcto: demuestra depleción severa de volumen, cloro y potasio."},
          {"t": "Por insuficiencia suprarrenal primaria.", "ok": False, "e": "Se produce hiperaldosteronismo secundario a hipovolemia."},
          {"t": "Por exceso de ingesta de cloro en la leche.", "ok": False, "e": "El paciente vomita ácido clorhídrico constantemente."},
          {"t": "Por secreción pancreática exagerada de ácido clorhídrico.", "ok": False, "e": "El páncreas secreta bicarbonato y las células parietales gástricas secretan HCl que se pierde por vómito."}
        ]
      },
      {
        "id": "p6",
        "caso": "Niño de 7 años presenta cuadro agudo de invaginación ileocólica confirmada por ultrasonido.",
        "pregunta": "¿Qué particularidad clínica obliga a mayor escrutinio en esta edad frente a un lactante de 7 meses?",
        "opciones": [
          {"t": "Alta probabilidad de un punto guía anatómico patológico (p. ej. linfoma intestinal, divertículo de Meckel o pólipo), por lo que suele vigilarse estrechamente o valorarse exploración/resección.", "ok": True, "e": "Correcto: en < 2 años > 90 % son idiopáticas; en escolares la mayoría tienen lesión subyacente."},
          {"t": "Confirmación automática de estenosis pilórica tardía.", "ok": False, "e": "Incorrecto."},
          {"t": "Que la causa es siempre fibrosis quística sin requerir estudio.", "ok": False, "e": "Aunque FQ puede predisponer, en edad escolar hay que descartar Meckel o linfoma."},
          {"t": "Alergia alimentaria leve como única causa.", "ok": False, "e": "En edad escolar obliga a buscar tumor o anomalía anatómica."}
        ]
      },
      {
        "id": "p7",
        "caso": "Durante una laparotomía por invaginación intestinal no reductible por enema se encuentra invaginación ileocólica viable sin necrosis.",
        "pregunta": "¿Cuál es la maniobra quirúrgica manual correcta para desinvaginar?",
        "opciones": [
          {"t": "Ordenar/exprimir retrógradamente el ápice desde la porción distal hacia proximal (taxis retrógrada suave), evitando halar directamente el íleon.", "ok": True, "e": "Correcto: traccionar el íleon proximal desgarra la serosa edematosa."},
          {"t": "Jalar con fuerza del íleon terminal hacia afuera del ciego.", "ok": False, "e": "Causa desgarro intestinal y contaminación."},
          {"t": "Fijar el ciego dejando invaginado el intestino.", "ok": False, "e": "Mantiene obstrucción y progresará a necrosis."},
          {"t": "Aplicar adrenalina tópica en el ciego antes de cerrar.", "ok": False, "e": "Agrava isquemia intestinal sin resolver invaginación."}
        ]
      },
      {
        "id": "p8",
        "caso": "¿Qué antecedente neonatal farmacológico materno o del recién nacido se ha asociado epidemiológicamente con mayor riesgo de estenosis hipertrófica del píloro?",
        "pregunta": "Seleccione el fármaco correcto:",
        "opciones": [
          {"t": "Exposición temprana a macrólidos orales (especialmente eritromicina en las primeras 2 semanas de vida).", "ok": True, "e": "Correcto: los macrólidos estimulan motilina y aumentan riesgo de hipertrofia pilórica en neonatos."},
          {"t": "Vitamina K intramuscular al nacer.", "ok": False, "e": "No tiene ninguna relación."},
          {"t": "Paracetamol materno en tercer trimestre.", "ok": False, "e": "No está asociado."},
          {"t": "Vacuna BCG aplicada al nacimiento.", "ok": False, "e": "No guarda relación epidemiológica con estenosis pilórica."}
        ]
      }
    ],
    "caso": {
      "titulo": "Estabilización preoperatoria en estenosis hipertrófica del píloro",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Lactante varón de 5 semanas llevado por 10 días de vómito no bilioso explosivo tras casi todas las tomas y hambre persistente. Somnoliento, fontanela deprimida, mucosa seca. Gasometría/electrolitos: pH 7.53, HCO3 34 mEq/L, Na 134, Cl 83, K 3.0 mEq/L. Ultrasonido confirma estenosis hipertrófica de píloro (músculo 4.2 mm).",
          "opciones": [
            {"t": "Ayuno, hidratación IV con solución isotónica (NaCl 0.9 %) hasta normalizar perfusión y diuresis, luego añadir cloruro de potasio y corregir cloro >= 100 y bicarbonato antes de programar piloromiotomía.", "ir": "n2", "ok": True, "fb": "Correcto: corrige deshidratación, hipocloremia e hipokalemia antes de someter al lactante a anestesia general."},
            {"t": "Solicitar turno quirúrgico urgente inmediato con esos electrolitos para no esperar más horas.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: inducir anestesia en alcalosis metabólica grave con hipokalemia provoca apnea posoperatoria y arritmias."}
          ]
        },
        "e1": {
          "texto": "Durante valoración preanestésica, el anestesiólogo pediátrico pospone la entrada a quirófano señalando pH 7.53, cloro 83 y potasio 3.0 mEq/L.",
          "opciones": [
            {"t": "Corregir de inmediato: iniciar hidratación IV con solución salina al 0.9 %, esperar micción para aportar KCl y repetir electrolitos cada 4–6 h hasta compensación.", "ir": "n2", "ok": False, "fb": "La corrección metabólica evita apnea posanestésica, sin contabilizar acierto por la decisión inicial."},
            {"t": "Administrar bicarbonato de sodio IV para «estabilizar el pH» antes de operar.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Agrava letalmente la alcalosis metabólica e hipokalemia."}
          ]
        },
        "n2": {
          "texto": "A las 18 horas de reanimación hídrica controlada el lactante está activo, con buen gasto urinario, Cl 103 mEq/L, K 4.1 mEq/L y HCO3 26 mEq/L.",
          "opciones": [
            {"t": "Realizar piloromiotomía extramucosa de Fredet-Ramstedt manteniendo integridad mucosa (verificando fuga de aire/líquido antes de cerrar).", "ir": "n3", "ok": True, "fb": "Correcto: entra a quirófano en condiciones metabólicas óptimas y sin riesgo innecesario de apnea."},
            {"t": "Realizar resección gástrica subtotal en Y de Roux.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Procedimiento mutilante completamente innecesario en estenosis pilórica benigna."}
          ]
        },
        "n3": {
          "texto": "Piloromiotomía sin incidentes ni perforación mucosa. A las 6–8 horas posoperatorias está despierto y buscando alimentarse.",
          "opciones": [
            {"t": "Iniciar realimentación gradual con leche materna/fórmula según protocolo institucional (informando que algún vómito leve aislado en primeras horas no indica falla) y egreso al tolerar tomas.", "ir": "fin_ok", "ok": True, "fb": "Correcto: recuperación rápida y segura con alta temprana."},
            {"t": "Dejarlo 7 días en ayuno absoluto por norma fija aunque la mucosa esté íntegra.", "ir": "fin_mal", "ok": False, "fb": "Prolonga estancia e incomodidad sin beneficio cuando no hubo perforación mucosa."}
          ]
        },
        "fin_ok": {"texto": "Egreso exitoso a las 24–36 horas posoperatorias sin apnea ni desequilibrio. Enseñanza: en estenosis hipertrófica del píloro primero reanimar electrolitos/alcalosis (Cl y K) y después operar; recordar descartar malrotación/vólvulo si el vómito es bilioso.", "fin": True},
        "fin_mal": {"texto": "Complicación respiratoria posanestésica o cirugía inadecuada. Enseñanza: el equilibrio ácido-base preoperatorio es la regla de oro en estenosis pilórica.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "neumonia-adquirida-comunidad-pediatrica",
    "titulo": "Neumonía adquirida en la comunidad en pediatría",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "PIDS/IDSA Clinical Practice Guideline: Management of Community-Acquired Pneumonia in Infants and Children Older Than 3 Months", "anio": 2011},
      {"nombre": "British Thoracic Society (BTS) Guidelines for the Management of Community Acquired Pneumonia in Children", "anio": 2011},
      {"nombre": "Guía de Práctica Clínica IMSS sobre neumonía adquirida en la comunidad en pediatría", "anio": "POR PRECISAR"}
    ],
    "resumen": {
      "intro": "La neumonía adquirida en la comunidad sigue siendo una causa principal de hospitalización infantil. Su abordaje racional evita radiografías y antibióticos innecesarios en cuadros virales leves, utiliza amoxicilina oral en dosis altas como primera línea ambulatoria frente a etiología bacteriana y detecta oportunamente taquipnea OMS, hipoxemia y derrame paraneumónico.",
      "secciones": [
        {
          "titulo": "Reconocimiento clínico, taquipnea por edad (OMS) y criterios de hospitalización",
          "puntos": [
            "Umbrales de taquipnea según edad (OMS): < 2 meses >= 60 rpm; 2 a 11 meses >= 50 rpm; 1 a 5 años >= 40 rpm; > 5 años >= 20–25 rpm (medida en reposo durante 60 segundos completos).",
            "Hospitalizar cuando existe hipoxemia (SatO2 < 90–92 % a nivel del mar; valorar ajuste por altitud local), dificultad respiratoria moderada/grave (tiraje intercostal/subcostal marcado, quejido, aleteo nasal, apneas), incapacidad para tolerar vía oral/hidratación, edad < 3–6 meses con sospecha bacteriana, aspecto tóxico o complicación (derrame pleural).",
            "En cuadros leves ambulatorios bien vacunados sin signos de alarma, las guías PIDS/IDSA y BTS NO recomiendan radiografía de tórax ni hemocultivos de rutina; reservar placa para ingreso hospitalario, duda diagnóstica, fiebre prolongada sin respuesta en 48–72 h o sospecha de derrame."
          ]
        },
        {
          "titulo": "Antibioticoterapia empírica por edad y gravedad (alineada con dosis canónicas)",
          "puntos": [
            "Ambulatorio con sospecha bacteriana típica (ej. S. pneumoniae) en > 3 meses: AMOXICILINA oral en dosis altas a 80–90 mg/kg/día dividida c/12 h (o c/8 h), sin exceder tope de 2,000 mg por toma ni 4,000 mg/día (dosis alineada con DOSIS-CANONICAS y Pedi/ORL; usar dosis alta para cubrir neumococo de sensibilidad intermedia).",
            "Niños en edad escolar (>= 5 años) o sospecha clínica de atípicos (Mycoplasma / Chlamydophila: tos seca persistente, patrón intersticial, inicio subagudo): valorar agregar o usar macrólido (azitromicina) solo cuando haya sospecha clínica real.",
            "Hospitalizado vacunado sin complicación ni alergia grave: ampicilina IV (150–200 mg/kg/día c/6 h) o penicilina G. Si falta vacunación contra Hib/neumococo, cuadro grave de UCI o sospecha de S. aureus (cavitación, neumatoceles o influenza previa): ceftriaxona/cefotaxima MÁS vancomicina o clindamicina según patrón local de SARM."
          ]
        },
        {
          "titulo": "Fiebre sin respuesta a las 48–72 horas y derrame paraneumónico / empiema",
          "puntos": [
            "Si un niño tratado adecuadamente no mejora tras 48–72 horas (o desarrolla dolor pleurítico, abolición de murmullo vesicular y matidez), buscar derrame pleural paraneumónico / empiema mediante radiografía y ultrasonido torácico (este último diferencia fácilmente derrame simple de tabicado).",
            "El manejo del empiema requiere antibióticos IV dirigidos + drenaje pleural (sonda pleural con fibrinolíticos intrapleurales o videotoracoscopia VATS según protocolo pediátrico).",
            "Antipirético de soporte (paracetamol 15 mg/kg/toma c/6–8 h; máx. 1,000 mg/toma y 75 mg/kg/día, nunca > 4,000 mg/día), hidratación adecuada y evitar antitusivos sedantes."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Puntos de corte de taquipnea OMS y manejo empírico en pediatría (> 3 meses)",
        "columnas": ["Escenario", "Criterio / umbral clave", "Conducta inicial"],
        "filas": [
          ["Taquipnea OMS", "<2m >=60 · 2–11m >=50 · 1–5a >=40 rpm", "Evaluar dificultad respiratoria y oximetría de pulso en todo lactante"],
          ["Ambulatorio bacteriana", "Tolerancia oral, SatO2 >= 92 %, sin tiraje grave", "Amoxicilina VO 80–90 mg/kg/día c/12 h (máx. 2,000 mg/toma; 4,000 mg/día)"],
          ["Hospitalizado grave / derrame", "Hipoxemia, tiraje severo o derrame tabicado", "O2 + ampicilina IV (o ceftriaxona + vanco/clinda si grave/SARM) + USG torácico"]
        ]
      },
      "perlas": [
        "En menores de 2–3 años con rinorrea, sibilancias difusas e hiperinsuflación sin fiebre alta ni foco alveolar, la causa más probable es VIRAL (no necesita amoxicilina).",
        "Cuando sí sospechas neumonía bacteriana ambulatoria en > 3 meses, recuerda que la amoxicilina sola a dosis alta (80–90 mg/kg/día, máx. 4,000 mg/día) es preferible sobre cefalosporinas orales o azitromicina por mejor actividad antineumocócica.",
        "El dolor abdominal referido en cuadrante inferior derecho con fiebre alta puede deberse a una neumonía basal derecha que irrita el diafragma."
      ],
      "banderas_rojas": [
        "Hipoxemia (SatO2 < 90–92 %), quejido espiratorio, aleteo nasal marcado o rechazo total a la vía oral.",
        "Falta de mejoría a las 48–72 horas de antibiótico o abolición unilateral de murmullo vesicular (descartar empiema o neumotórax).",
        "Neumatoceles rápidos o choque tóxico tras infección por influenza (sospechar coinfección por S. aureus necrosante)."
      ]
    },
    "novedades": [],
    "enlaces_assist": [
      {"etiqueta": "Abrir Pedi Assist", "href": "../pedi/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Umbrales de taquipnea de la OMS para neumonía en menores de 5 años", "r": "< 2 meses: >= 60 rpm; 2–11 meses: >= 50 rpm; 1–5 años: >= 40 rpm (contados en 60 segundos en reposo)."},
      {"id": "t2", "f": "Antibiótico ambulatorio de primera línea y dosis en neumonía bacteriana > 3 meses (PIDS/IDSA)", "r": "Amoxicilina VO 80–90 mg/kg/día (dividida c/12 h o c/8 h), tope 2,000 mg/toma y 4,000 mg/día."},
      {"id": "t3", "f": "Por qué se prefiere amoxicilina sobre azitromicina como monoterapia en preescolar con consolidación lobar", "r": "Alta tasa de resistencia de Streptococcus pneumoniae a macrólidos (~25–40 %); la dosis alta de amoxicilina supera resistencia intermedia."},
      {"id": "t4", "f": "Dosis de paracetamol pediátrico para fiebre asociada (DOSIS-CANONICAS)", "r": "15 mg/kg por toma c/6–8 h, máx. 1,000 mg por toma y 75 mg/kg/día (nunca > 4,000 mg/día)."},
      {"id": "t5", "f": "¿Cuándo NO es necesario solicitar radiografía de tórax rutinaria en neumonía pediátrica?", "r": "En cuadros leves manejados ambulatoriamente sin signos de alarma ni duda diagnóstica."},
      {"id": "t6", "f": "Antibiótico IV de primera elección en niño bien vacunado hospitalizado sin complicaciones ni choque", "r": "Ampicilina IV (150–200 mg/kg/día c/6 h) o penicilina G sódica cristalina."},
      {"id": "t7", "f": "Mejor estudio inicial junto a la cama para caracterizar un derrame pleural (simple vs tabicado)", "r": "Ultrasonido torácico (detecta septos y guía toracocentesis o colocación de sonda sin radiación)."},
      {"id": "t8", "f": "Patógeno a cubrir con vancomicina o clindamicina en neumonía necrosante, empiema grave o post-influenza", "r": "Staphylococcus aureus (incluyendo cepas meticilino-resistentes SARM adquiridas en la comunidad)."},
      {"id": "t9", "f": "Criterios principales de ingreso hospitalario por neumonía infantil", "r": "Hipoxemia (SatO2 < 90–92 %), tiraje moderado/grave o apneas, intolerancia oral/deshidratación, lactante < 3–6 meses febril o derrame pleural."},
      {"id": "t10", "f": "Presentación atípica extrapulmonar de neumonía basal derecha en escolares", "r": "Dolor abdominal intenso en fosa ilíaca derecha que simula apendicitis aguda (conviene auscultar tórax y ver oximetría)."},
      {"id": "t11", "f": "Duración habitual del tratamiento antibiótico en neumonía infantil no complicada ambulatoria", "r": "5 a 7 días si la evolución clínica es rápidamente favorable (estudios recientes respaldan cursos cortos de 5 días en no graves)."},
      {"id": "t12", "f": "¿Qué agente causal predomina en neumonía de lactante afebril de 4–12 semanas con tos en estacato y eosinofilia?", "r": "Chlamydia trachomatis (adquirida en el canal del parto), tratada con macrólido (azitromicina o eritromicina vigilando riesgo pilórico en < 2–4 sem)."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Preescolar de 3 años (15 kg) con vacunación completa consulta por fiebre de 38.9 °C de 48 horas y tos productiva. Está hidratado, tolera líquidos, FR 44 rpm, SatO2 95 %, estertores crepitantes finos en base derecha sin tiraje.",
        "pregunta": "¿Cuál es la conducta diagnóstica y terapéutica ambulatoria estándar?",
        "opciones": [
          {"t": "Amoxicilina oral a 85–90 mg/kg/día dividida c/12 h (aprox. 640–675 mg c/12 h), paracetamol 15 mg/kg PRN, hidratación y datos de alarma (sin requerir radiografía obligatoria).", "ok": True, "e": "Correcto: cumple criterio de taquipnea (>= 40 rpm en 1–5 años) con foco focal y sin gravedad; dosis alta de amoxicilina es primera línea."},
          {"t": "Azitromicina 5 días como única opción porque cubre mejor neumococo.", "ok": False, "e": "La resistencia neumocócica a macrólidos es alta."},
          {"t": "Hospitalizar para vancomicina + meropenem IV.", "ok": False, "e": "Saturación normal, buena tolerancia oral y cuadro leve no justifican hospitalizar ni carbapenémico."},
          {"t": "Jarabe antitusivo con codeína cada 8 horas.", "ok": False, "e": "Los antitusivos opioides están contraindicados en pediatría."}
        ]
      },
      {
        "id": "p2",
        "caso": "Lactante de 7 meses febril con FR de 56 rpm, tiraje subcostal marcado, aleteo nasal, SatO2 87 % al aire ambiente y rechazo al biberón en las últimas 6 horas.",
        "pregunta": "¿Cuál es el manejo correcto?",
        "opciones": [
          {"t": "Ingresar al hospital, administrar oxígeno suplementario, hidratación IV según requerimientos y ampicilina IV (o ceftriaxona si esquema vacunal incompleto/gravedad).", "ok": True, "e": "Correcto: presenta hipoxemia (< 90–92 %), dificultad respiratoria e intolerancia oral."},
          {"t": "Alta con amoxicilina oral y revalorar en 72 horas.", "ok": False, "e": "Riesgo grave de claudicación respiratoria en domicilio."},
          {"t": "Solo lavados nasales sin oxígeno suplementario.", "ok": False, "e": "La SatO2 de 87 % exige oxígeno inmediato."},
          {"t": "Aplicar dexametasona IV de rutina en reemplazo de antibióticos.", "ok": False, "e": "Incorrecto."}
        ]
      },
      {
        "id": "p3",
        "caso": "Un niño de 4 años bajo amoxicilina oral correcta regresa a las 72 horas con fiebre persistente de 39.3 °C, dolor costal derecho al respirar y abolición del murmullo vesicular con matidez a la percusión en hemitórax derecho.",
        "pregunta": "¿Qué sospecha clínica obliga a confirmar con placa y ultrasonido torácico?",
        "opciones": [
          {"t": "Derrame pleural paraneumónico o empiema.", "ok": True, "e": "Correcto: la falta de mejoría a las 48–72 h + matidez e hipoventilación señalan complicación pleural."},
          {"t": "Asma bronquial leve de inicio súbito.", "ok": False, "e": "El asma causa sibilancias bilaterales y timpanismo por atrapamiento aéreo, no matidez ni fiebre de 39.3 °C."},
          {"t": "Resistencia exclusiva por no darle azitromicina al inicio.", "ok": False, "e": "Antes de asumir falla microbiana simple hay que buscar colección pleural que requiere drenaje."},
          {"t": "Tos ferina no complicada.", "ok": False, "e": "No produce matidez basal ni abolición focal del murmullo vesicular."}
        ]
      },
      {
        "id": "p4",
        "caso": "Adolescente de 13 años (52 kg) bien vacunado presenta diagnóstico clínico de neumonía bacteriana ambulatoria y se calcula amoxicilina a 90 mg/kg/día.",
        "pregunta": "¿Cuál es el tope máximo absoluto que NO debe superarse en esta prescripción según DOSIS-CANONICAS?",
        "opciones": [
          {"t": "Máximo 2,000 mg por toma y máximo 4,000 mg/día.", "ok": True, "e": "Correcto: en 52 kg, 90 mg/kg = 4,680 mg/día supera el tope, por lo que se topa en 2,000 mg c/12 h (4,000 mg/día máx.)."},
          {"t": "Máximo 500 mg/día.", "ok": False, "e": "Subdosificación extrema."},
          {"t": "Sin tope alguno (administrar 5,000 mg/día).", "ok": False, "e": "Supera el límite máximo permitido."},
          {"t": "Máximo 1,000 mg/día en total.", "ok": False, "e": "Demasiado bajo para cobertura neumocócica adecuada."}
        ]
      },
      {
        "id": "p5",
        "caso": "Niño de 6 años previamente sano desarrolla neumonía rápidamente progresiva con hemoptisis, neumatoceles múltiples y derrame masivo 4 días después de cuadro confirmado de influenza.",
        "pregunta": "¿Qué patógeno exige agregar cobertura antiestafilocócica (vancomicina o clindamicina) a la cefalosporina IV?",
        "opciones": [
          {"t": "Staphylococcus aureus (incluyendo SARM productor de toxina necrosante post-influenza).", "ok": True, "e": "Correcto: la sobreinfección post-influenza con neumatoceles y necrosis rápida es clásica de S. aureus."},
          {"t": "Mycoplasma pneumoniae únicamente.", "ok": False, "e": "Causa cuadros subagudos atípicos, rara vez necrosis masiva con neumatoceles."},
          {"t": "Bordetella pertussis.", "ok": False, "e": "Produce tos paroxística con leucocitosis linfocítica, no empiema necrosante post-influenza."},
          {"t": "Rhinovirus común.", "ok": False, "e": "No causa neumonía necrosante con neumatoceles."}
        ]
      },
      {
        "id": "p6",
        "caso": "Escolar de 8 años llega con fiebre de 38.8 °C y dolor intenso en fosa ilíaca derecha, pero el abdomen es depresible sin rebote consistente mientras tiene FR 32 rpm, tos seca y SatO2 91 %.",
        "pregunta": "¿Qué examen físico e imagen básica evitan una apendicectomía blanca innecesaria?",
        "opciones": [
          {"t": "Auscultar campos pulmonares y solicitar radiografía de tórax buscando consolidación basal derecha.", "ok": True, "e": "Correcto: la irritación pleural diafragmática basal derecha refiere dolor al cuadrante inferior derecho."},
          {"t": "Operar de inmediato apendicectomía sin auscultar pulmones ni medir saturación.", "ok": False, "e": "Causa clásica de laparotomía/laparoscopia blanca en pediatría."},
          {"t": "Dar laxante oral.", "ok": False, "e": "No resuelve neumonía ni descarta apendicitis."},
          {"t": "Solicitar urografía excretora.", "ok": False, "e": "No evalúa foco pulmonar ni cuadro respiratorio febril."}
        ]
      },
      {
        "id": "p7",
        "caso": "Lactante de 14 meses ingresa con rinorrea hialina, fiebre de 37.8 °C, sibilancias espiratorias difusas y FR 42 rpm, SatO2 94 % en época invernal.",
        "pregunta": "¿Requiere antibioticoterapia empírica de entrada?",
        "opciones": [
          {"t": "No; en menores de 2 años con rinorrea, sibilancias difusas y fiebre baja la gran mayoría son infecciones virales (bronquiolitis/neumonía viral); solo dar soporte e hidratación.", "ok": True, "e": "Correcto: PIDS/IDSA y BTS desaconsejan antibióticos rutinarios en cuadros claramente virales."},
          {"t": "Sí, iniciar amoxicilina + azitromicina obligatoriamente.", "ok": False, "e": "Aumenta efectos adversos y resistencia bacteriana sin beneficio."},
          {"t": "Sí, ceftriaxona IM por 7 días.", "ok": False, "e": "Innecesaria en infección viral."},
          {"t": "Sí, ciprofloxacina oral.", "ok": False, "e": "Fluoroquinolonas no son primera línea en infección viral ni neumonía pediátrica estándar."}
        ]
      },
      {
        "id": "p8",
        "caso": "Un escolar de 9 años consulta por 10 días de febrícula (37.8 °C), cefalea, tos seca persistente en accesos y radiografía con infiltrado intersticial bilateral tenue, manteniendo excelente estado general.",
        "pregunta": "¿Qué etiología sospechas y qué fármaco cubres si decides tratar?",
        "opciones": [
          {"t": "Mycoplasma pneumoniae; un macrólido (ej. azitromicina ajustada por peso).", "ok": True, "e": "Correcto: en mayores de 5 años con curso subagudo, tos seca y patrón intersticial predomina Mycoplasma."},
          {"t": "Estreptococo del grupo B; ampicilina IV.", "ok": False, "e": "Patógeno del neonato, no escolar ambulatorio."},
          {"t": "Pneumocystis jirovecii en niño sano inmunocompetente.", "ok": False, "e": "Ocurre en inmunocompromiso grave."},
          {"t": "Klebsiella pneumoniae multirresistente comunitaria.", "ok": False, "e": "Causa neumonía necrosante grave con abombamiento cisural, no cuadro ambulatorio leve subagudo."}
        ]
      }
    ],
    "caso": {
      "titulo": "Neumonía pediátrica y derrame paraneumónico tras falla ambulatoria",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Niño de 4 años (16 kg) previamente sano con cartilla completa consulta por fiebre de 39.1 °C, tos productiva y respiración rápida desde hace 36 horas. Despierto, tolera líquidos orales, FR 46 rpm (taquipnea OMS >= 40), SatO2 95 %, estertores crepitantes focales en base izquierda sin tiraje severo.",
          "opciones": [
            {"t": "Diagnosticar neumonía adquirida en comunidad ambulatoria sin signos de alarma e iniciar amoxicilina VO a dosis alta (80–90 mg/kg/día c/12 h, sin exceder topes) + paracetamol 15 mg/kg/toma PRN y cita/alarma en 48 h.", "ir": "n2", "ok": True, "fb": "Correcto: niño > 3 meses con cuadro leve bien oxigenado y tolerancia oral responde excelentemente a amoxicilina en dosis alta."},
            {"t": "Administrar dosis única de paracetamol únicamente y citar hasta dentro de 15 días sin antibiótico.", "ir": "e1", "ok": False, "fb": "Error: tiene fiebre alta, taquipnea OMS y foco crepitante claro sospechoso de etiología bacteriana."}
          ]
        },
        "e1": {
          "texto": "A las 72 horas regresa más decaído, con fiebre persistente de 39.4 °C, quejido leve, dolor en hemitórax izquierdo y SatO2 89 % al aire ambiente.",
          "opciones": [
            {"t": "Corregir de inmediato: hospitalizar, administrar O2 suplementario, tomar radiografía/USG de tórax y empezar antibiótico IV amplio.", "ir": "n2", "ok": False, "fb": "Hospitalizarlo con oxígeno rescata la evolución, aunque la demora permitió progresión."},
            {"t": "Mandar jarabe antitusivo con dextrometorfano y esperar otros 4 días en casa.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Progresa a insuficiencia respiratoria y sepsis por empiema no drenado."}
          ]
        },
        "n2": {
          "texto": "A las 60 horas persiste febril con dolor costal izquierdo, matidez basal e hipoventilación marcada en base izquierda; SatO2 90 %. La placa y ultrasonido torácico confirman derrame paraneumónico izquierdo de 25 mm con algunos tabiques finos (empiema temprano).",
          "opciones": [
            {"t": "Hospitalizar, administrar oxígeno, cambiar a antibiótico IV (ampicilina o ceftriaxona + clindamicina/vancomicina si gravedad o sospecha SARM) y valorar drenaje pleural con fibrinolíticos / VATS con cirugía pediátrica.", "ir": "n3", "ok": True, "fb": "Correcto: un derrame paraneumónico significativo o tabicado no resuelve solo con amoxicilina oral y exige manejo hospitalario IV + drenaje."},
            {"t": "Continuar en domicilio solo aumentando amoxicilina oral al doble del tope adulto.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "El empiema tabicado sin drenaje evoluciona a paquipleuritis o sepsis."}
          ]
        },
        "n3": {
          "texto": "Se coloca sonda pleural con fibrinolítico intrapleural obteniendo drenaje claro seropurulento de 220 mL; a las 48 horas desaparece la fiebre y mejora completamente la oxigenación (SatO2 96 % aire ambiente).",
          "opciones": [
            {"t": "Retirar sonda al cesar gasto y reexpandir pulmón, completar ciclo antimicrobiano transicionando a vía oral una vez estable/afebril por pauta y seguimiento pediátrico.", "ir": "fin_ok", "ok": True, "fb": "Correcto: resolución integral sin secuelas pulmonares restrictivas."},
            {"t": "Suspender todos los antibióticos el día 3 total por haber bajado la fiebre.", "ir": "fin_mal", "ok": False, "fb": "Riesgo alto de recaída del foco pleural."}
          ]
        },
        "fin_ok": {"texto": "Recuperación pulmonar completa. Enseñanza: dosificar amoxicilina alta (80–90 mg/kg/día, topes 2,000/4,000 mg) en ambulatorios, reconocer taquipnea OMS y reevaluar con placa/USG torácico ante falta de mejoría a las 48–72 h para detectar empiema.", "fin": True},
        "fin_mal": {"texto": "Insuficiencia respiratoria aguda o secuela pleural grave. Enseñanza: nunca ignorar hipoxemia ni retrasar el estudio de derrame pleural ante fiebre persistente.", "fin": True}
      }
    }
  }
]
