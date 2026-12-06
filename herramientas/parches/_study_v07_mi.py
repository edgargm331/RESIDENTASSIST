# -*- coding: utf-8 -*-
"""Unidad 3 (R2) de Medicina Interna para Resident Study v0.7."""

UNIT_INFO = {
    "id": "u3",
    "titulo": "Tromboembolia, neuroinfección y urgencias endocrinas",
    "anios": "R2",
}

TOPICS = [
  {
    "esquema": 1,
    "slug": "tromboembolia-pulmonar-aguda",
    "titulo": "Tromboembolia pulmonar aguda",
    "anio": "R2",
    "minutos": 25,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "ESC/ERS Guidelines for the Diagnosis and Management of Acute Pulmonary Embolism", "anio": 2019},
      {"nombre": "CHEST Guideline: Antithrombotic Therapy for VTE Disease (2nd Update)", "anio": 2021},
      {"nombre": "Guía de Práctica Clínica IMSS sobre enfermedad tromboembólica venosa", "anio": "POR PRECISAR"}
    ],
    "resumen": {
      "intro": "La tromboembolia pulmonar aguda es la tercera urgencia cardiovascular más frecuente y una causa prevenible mayor de mortalidad hospitalaria. Su abordaje inmediato exige evaluar estabilidad hemodinámica antes de elegir imagen, confirmar la sospecha según probabilidad pretest y estratificar disfunción del ventrículo derecho para decidir entre anticoagulación sola o reperfusión urgente.",
      "secciones": [
        {
          "titulo": "Probabilidad clínica, dímero D y confirmación diagnóstica",
          "puntos": [
            "Si el paciente está hemodinámicamente estable, estimar probabilidad clínica con escalas validadas (Wells o Ginebra revisada). Con probabilidad baja o intermedia, el dímero D ajustado por edad (> 50 años: edad × 10 ng/mL, según ESC 2019 y años de cohorte) descarta embolia con alto valor predictivo negativo.",
            "Con probabilidad clínica alta o dímero D positivo, la angiotomografía pulmonar multicorte es el estudio de elección; omitir el dímero D cuando la probabilidad pretest es alta.",
            "En paciente inestable (choque o hipotensión), no retrasar la reanimación para llevarlo a tomografía: un ecocardiograma transtorácico al pie de la cama que muestre sobrecarga aguda del ventrículo derecho y signo de McConnell respalda trombólisis de rescate si no es posible confirmar de inmediato por angiotomografía."
          ]
        },
        {
          "titulo": "Estratificación de riesgo (ESC 2019)",
          "puntos": [
            "Riesgo alto (antes masiva): hipotensión sistólica < 90 mmHg o caída >= 40 mmHg por > 15 min, necesidad de vasopresores o paro cardiorrespiratorio.",
            "Riesgo intermedio-alto: paciente normotenso con PESI clase III–V (o sPESI >= 1) MÁS disfunción del ventrículo derecho por ecocardiograma o tomografía (relación VD/VI > 1.0) MÁS troponina elevada.",
            "Riesgo intermedio-bajo: normotenso con sPESI >= 1 y solo uno (o ninguno) de los marcadores VD o troponina positivos. Riesgo bajo: sPESI = 0 y sin disfunción del ventrículo derecho."
          ]
        },
        {
          "titulo": "Anticoagulación, trombólisis y contraindicaciones",
          "puntos": [
            "Si la sospecha es intermedia o alta y no hay sangrado activo, iniciar anticoagulación parenteral empírica mientras llega el estudio diagnóstico (enoxaparina 1 mg/kg SC c/12 h o 1.5 mg/kg/día con TFG >= 30 mL/min; ajustar en obesidad extrema y con TFG < 30 mL/min preferir heparina no fraccionada IV ajustada por TTPa; dosis exacta institucional POR PRECISAR).",
            "En riesgo alto sin contraindicación absoluta de sangrado, administrar trombólisis sistémica urgente (ej. alteplasa 100 mg IV en 2 h o régimen acelerado en paro; valorar contraindicaciones intracraneales).",
            "En riesgo intermedio-alto NO se recomienda trombólisis sistémica de rutina por riesgo de hemorragia intracraneal; vigilar en terapia y reservar reperfusión (trombólisis o embolectomía/catéter) ante descompensación hemodinámica."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Estratificación ESC 2019 y conducta inicial",
        "columnas": ["Categoría", "Criterios clave", "Conducta inicial"],
        "filas": [
          ["Riesgo alto", "PAS < 90 mmHg, choque o vasopresores", "HNF IV + trombólisis sistémica urgente (o embolectomía si contraindicada)"],
          ["Intermedio-alto", "Normotenso, sPESI >= 1, disfunción VD + troponina (+)", "Anticoagulación parenteral (HBPM/HNF) + vigilancia estrecha en unidad monitorizada"],
          ["Bajo", "Normotenso, sPESI = 0, sin disfunción VD ni troponina", "Anticoagulación oral directa (apixabán o rivaroxabán) o HBPM y valorar egreso temprano"]
        ]
      },
      "perlas": [
        "Con probabilidad clínica alta por Wells (> 6 puntos) NO pidas dímero D: pasa directo a angiotomografía pulmonar.",
        "La taquicardia sinusal inexplicable y el patrón S1Q3T3 son útiles en el electrocardiograma, pero su ausencia nunca descarta embolia pulmonar.",
        "Evita sobrecargas agresivas de líquidos (> 500 mL) en embolia pulmonar con disfunción del ventrículo derecho: distienden más el VD y desplazan el tabique hacia el VI reduciendo el gasto cardíaco."
      ],
      "banderas_rojas": [
        "Hipotensión sostenida (< 90 mmHg), síncope con hipoxemia o lactato elevado por bajo gasto ventricular derecho.",
        "Elevación combinada de troponina + disfunción ecocardiográfica del ventrículo derecho en paciente normotenso (riesgo de deterioro súbito en las primeras 48 horas).",
        "Sangrado intracraneal o cirugía mayor reciente en paciente con riesgo alto: requiere valoración inmediata para trombectomía mecánica o filtro de vena cava según protocolo."
      ]
    },
    "novedades": [
      {"anio": 2021, "texto": "Las guías CHEST 2021 consolidaron los anticoagulantes orales directos (apixabán, rivaroxabán) sobre antagonistas de vitamina K para la mayoría de casos sin síndrome antifosfolípido triple positivo."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir MI Assist", "href": "../mi/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Umbral de dímero D ajustado por edad en mayores de 50 años (ESC 2019)", "r": "Edad × 10 ng/mL (en unidades equivalentes de fibrinógeno) cuando la probabilidad clínica es baja o intermedia."},
      {"id": "t2", "f": "¿Cuándo NO se solicita dímero D ante sospecha de embolia pulmonar?", "r": "Cuando la probabilidad clínica es alta (> 6 puntos en Wells o alta en Ginebra revisada) o cuando el paciente está inestable."},
      {"id": "t3", "f": "Definición hemodinámica de tromboembolia pulmonar de riesgo alto", "r": "Paro cardiorrespiratorio, choque obstructivo o hipotensión persistente (PAS < 90 mmHg o descenso >= 40 mmHg > 15 min sin otra causa)."},
      {"id": "t4", "f": "Criterios completos de riesgo intermedio-alto (ESC 2019)", "r": "Normotensión + sPESI >= 1 + disfunción del ventrículo derecho (eco o angio-TC) + elevación de troponina."},
      {"id": "t5", "f": "Hallazgo ecocardiográfico clásico de sobrecarga aguda del ventrículo derecho", "r": "Signo de McConnell: acinesia de la pared libre media del ventrículo derecho con contractilidad apical preservada."},
      {"id": "t6", "f": "Conducta ante paciente inestable sin posibilidad de traslado seguro a angiotomografía", "r": "Ecocardiograma transtorácico al pie de cama para buscar disfunción aguda del VD; si es positivo y no hay otra causa, considerar reperfusión de urgencia."},
      {"id": "t7", "f": "Anticoagulación preferida inicialmente en inestabilidad grave o TFG < 30 mL/min", "r": "Heparina no fraccionada intravenosa por vida media corta y reversibilidad rápida con protamina."},
      {"id": "t8", "f": "Efecto de administrar bolos grandes de solución salina (> 1 L) en el VD dilatado", "r": "Sobredistiende el ventrículo derecho, desplaza el tabique interventricular hacia la izquierda y empeora el gasto cardíaco."},
      {"id": "t9", "f": "Indicación de trombólisis sistémica en riesgo intermedio-alto normotenso", "r": "No se recomienda de rutina por el riesgo de hemorragia intracraneal; se reserva como rescate ante deterioro hemodinámico."},
      {"id": "t10", "f": "Contraindicación clásica de DOACs en tromboembolia venosa según ESC/CHEST", "r": "Síndrome antifosfolípido confirmado (especialmente triple positivo), embarazo/lactancia o aclaramiento renal severamente reducido."},
      {"id": "t11", "f": "Relación VD/VI considerada anormal en angiotomografía pulmonar", "r": "Cociente diámetro VD/VI > 1.0 en corte axial de cuatro cámaras."},
      {"id": "t12", "f": "Indicación principal de filtro de vena cava inferior en embolia pulmonar aguda", "r": "Contraindicación absoluta para anticoagulación terapéutica o recurrencia documentada pese a anticoagulación óptima."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Mujer de 62 años con inmovilización reciente por fractura de tibia presenta disnea súbita, FC 118 lpm, saturación 86 %, edema asimétrico de pierna derecha y PA 116/74 mmHg. Puntaje de Wells 7.5.",
        "pregunta": "¿Cuál es la conducta diagnóstica y terapéutica inicial más adecuada?",
        "opciones": [
          {"t": "Solicitar dímero D y esperar resultado antes de decidir anticoagulación o tomografía.", "ok": False, "e": "Con probabilidad clínica alta (Wells > 6), un dímero D negativo no excluye embolia y solo retrasa el diagnóstico."},
          {"t": "Iniciar anticoagulación parenteral empírica (tras descartar sangrado activo) y solicitar angiotomografía pulmonar directa.", "ok": True, "e": "Correcto: la probabilidad clínica alta obliga a ir directo a angiotomografía pulmonar e iniciar anticoagulación sin demora si no hay contraindicación."},
          {"t": "Administrar alteplasa 100 mg IV de inmediato antes de cualquier estudio de imagen.", "ok": False, "e": "La paciente está normotensa; la trombólisis sistémica de entrada se reserva para riesgo alto (hipotensión/choque)."},
          {"t": "Indicar únicamente radiografía de tórax y citar a consulta externa de neumología.", "ok": False, "e": "Una radiografía normal no descarta embolia pulmonar y requiere abordaje urgente."}
        ]
      },
      {
        "id": "p2",
        "caso": "Varón de 58 años ingresado con tromboembolia pulmonar confirmada. PA 108/68 mmHg, sPESI 2, troponina I elevada y relación VD/VI 1.25 en angiotomografía.",
        "pregunta": "¿Cómo se clasifica su riesgo temprano y qué conducta procede?",
        "opciones": [
          {"t": "Riesgo bajo; alta inmediata con seguimiento ambulatorio.", "ok": False, "e": "Tiene sPESI >= 1, disfunción ventricular derecha y troponina positiva."},
          {"t": "Riesgo intermedio-alto; anticoagulación terapéutica y monitorización estrecha por riesgo de descompensación.", "ok": True, "e": "Correcto: normotenso con sPESI >= 1 + disfunción VD + troponina positiva define riesgo intermedio-alto; requiere monitoreo continuo para trombólisis de rescate solo si se inestabiliza."},
          {"t": "Riesgo alto; fibrinólisis sistémica obligatoria inmediata pese a normotensión.", "ok": False, "e": "La evidencia (PEITHO) mostró mayor sangrado intracraneal sin beneficio neto en mortalidad usando trombólisis rutinaria en normotensos."},
          {"t": "Riesgo intermedio-bajo; suspender anticoagulación y vigilar con troponina seriada.", "ok": False, "e": "Ambos marcadores (imagen y laboratorio) están positivos y suspender anticoagulación es peligroso."}
        ]
      },
      {
        "id": "p3",
        "caso": "Paciente de 66 años acude con disnea leve, sin antecedentes de trombosis, frecuencia cardíaca 84 lpm, sin hemoptisis ni edema asimétrico (Wells 1.5, probabilidad baja).",
        "pregunta": "¿Qué valor de dímero D ajustado por edad permite descartar embolia pulmonar?",
        "opciones": [
          {"t": "Menor de 500 ng/mL estrictamente en cualquier edad.", "ok": False, "e": "En > 50 años el umbral tradicional de 500 aumenta falsos positivos; las guías validan ajustar por edad."},
          {"t": "Menor de 660 ng/mL (edad × 10 ng/mL).", "ok": True, "e": "Correcto: en mayores de 50 años con probabilidad baja o intermedia, el límite ajustado es edad × 10 ng/mL (66 × 10 = 660)."},
          {"t": "Menor de 1,320 ng/mL.", "ok": False, "e": "Equivaldría a edad × 20, lo cual reduce sensibilidad diagnóstica."},
          {"t": "El dímero D nunca puede descartar embolia pulmonar aunque sea negativo.", "ok": False, "e": "Con probabilidad baja/intermedia, su valor predictivo negativo supera el 99 %."}
        ]
      },
      {
        "id": "p4",
        "caso": "Mujer de 70 años en posoperatorio de artroplastia de rodilla hace 10 días presenta síncope súbito, PA 76/48 mmHg, SatO2 80 % y dilatación aguda del ventrículo derecho en ecocardiograma al pie de cama.",
        "pregunta": "¿Qué parámetro hemodinámico requiere cuidado inmediato durante la reanimación?",
        "opciones": [
          {"t": "Administrar cargas repetidas de 2,000 mL de solución salina para subir la precarga.", "ok": False, "e": "El volumen excesivo empeora la dilatación del VD y reduce el llenado del VI por interdependencia ventricular."},
          {"t": "Evitar sobrecarga excesiva de líquidos (limitar bolo inicial a <= 500 mL si hay hipovolemia), iniciar vasopresor (norepinefrina) y valorar reperfusión urgente.", "ok": True, "e": "Correcto: en choque obstructivo por embolia pulmonar de alto riesgo, la norepinefrina mantiene perfusión coronaria derecha y se evalúa trombólisis o intervención."},
          {"t": "Administrar furosemida IV en bolo de 80 mg para descongestionar el ventrículo derecho.", "ok": False, "e": "Los diuréticos de asa empeoran el choque obstructivo en un VD dependiente de precarga moderada."},
          {"t": "Esperar 24 horas con enoxaparina subcutánea antes de valorar reperfusión.", "ok": False, "e": "El choque obstructivo conlleva mortalidad inmediata y requiere estrategia de reperfusión pronta."}
        ]
      },
      {
        "id": "p5",
        "caso": "Varón de 54 años con enfermedad renal crónica etapa 4 (TFG estimada 22 mL/min) tiene confirmación de tromboembolia pulmonar segmentaria y está normotenso.",
        "pregunta": "¿Qué anticoagulante parenteral inicial es más seguro administrar?",
        "opciones": [
          {"t": "Enoxaparina 1 mg/kg SC c/12 h a dosis plena sin vigilancia.", "ok": False, "e": "La enoxaparina se acumula significativamente con TFG < 30 mL/min aumentando riesgo de sangrado grave."},
          {"t": "Heparina no fraccionada IV en infusión continua monitorizada con TTPa.", "ok": True, "e": "Correcto: no depende de depuración renal significativa y su efecto es fácilmente ajustable y reversible."},
          {"t": "Dabigatrán 150 mg VO cada 12 h desde la primera hora.", "ok": False, "e": "El dabigatrán tiene alta eliminación renal y está contraindicado con depuración < 30 mL/min; además requiere 5–10 días de terapia parenteral previa."},
          {"t": "Ácido acetilsalicílico 300 mg VO diarios como monoterapia.", "ok": False, "e": "La antiagregación plaquetaria es insuficiente para tratar embolia pulmonar aguda."}
        ]
      },
      {
        "id": "p6",
        "caso": "Paciente con diagnóstico confirmado de tromboembolia pulmonar aguda y antecedente reciente de hemorragia digestiva alta activa con descenso de hemoglobina de 3 g/dL.",
        "pregunta": "¿Cuál es la medida indicada ante contraindicación absoluta de anticoagulación?",
        "opciones": [
          {"t": "Trombólisis sistémica a media dosis.", "ok": False, "e": "El sangrado activo grave es contraindicación absoluta para trombólisis y anticoagulación."},
          {"t": "Colocación temporal de filtro de vena cava inferior y tratar el foco hemorrágico para iniciar anticoagulación en cuanto sea seguro.", "ok": True, "e": "Correcto: el filtro temporal previene nueva embolización mientras se controla la hemorragia."},
          {"t": "Alta a domicilio solo con medias de compresión graduada.", "ok": False, "e": "Sin protección mecánica o anticoagulación el riesgo de nueva embolia fatal es alto."},
          {"t": "Iniciar warfarina sin heparina desde el primer día.", "ok": False, "e": "Cualquier anticoagulante está contraindicado durante sangrado activo grave."}
        ]
      },
      {
        "id": "p7",
        "caso": "Varón de 42 años sin comorbilidades sufre fractura costal tras caída y acude con taquicardia e hipoxemia; se sospecha embolia pulmonar masiva pero desarrolla síndrome antifosfolípido triple positivo en su estudio de trombofilia.",
        "pregunta": "¿Qué anticoagulante oral a largo plazo se prefiere tras estabilización?",
        "opciones": [
          {"t": "Rivaroxabán 20 mg cada 24 h.", "ok": False, "e": "Los estudios TRAPS y EINSTEIN mostraron más eventos trombóticos con DOACs frente a warfarina en SAF triple positivo."},
          {"t": "Antagonista de vitamina K (warfarina/acenocumarol) con meta de INR 2.0–3.0.", "ok": True, "e": "Correcto: en síndrome antifosfolípido confirmado (sobre todo triple positivo) la warfarina sigue siendo el estándar frente a DOACs."},
          {"t": "Clopidogrel 75 mg diarios de forma indefinida.", "ok": False, "e": "No sustituye la anticoagulación oral en tromboembolia venosa."},
          {"t": "Suspender anticoagulación al mes.", "ok": False, "e": "El SAF requiere anticoagulación prolongada/indefinida mientras persista el riesgo."}
        ]
      },
      {
        "id": "p8",
        "caso": "En el electrocardiograma de un paciente con dolor torácico pleurítico e hipoxemia súbita se observa taquicardia sinusal de 124 lpm e inversión de ondas T en V1–V4.",
        "pregunta": "¿Qué refleja con mayor probabilidad la inversión de T precordial derecha en este contexto?",
        "opciones": [
          {"t": "Sobrecarga aguda del ventrículo derecho asociada a embolia pulmonar.", "ok": True, "e": "Correcto: la inversión de T en V1–V4 indica distensión/isquemia ventricular derecha aguda y suele correlacionar con gravedad."},
          {"t": "Descarta por completo tromboembolia pulmonar porque sugiere pericarditis.", "ok": False, "e": "La pericarditis da elevación difusa cóncava del ST y descenso del PR, no sobrecarga aislada de V1–V4."},
          {"t": "Es un hallazgo exclusivo de tromboembolia de riesgo bajo.", "ok": False, "e": "Se asocia frecuentemente a disfunción del VD y mayor riesgo de complicaciones."},
          {"t": "Indica hiperkalemia grave > 7.5 mmol/L.", "ok": False, "e": "La hiperkalemia produce ondas T picudas y simétricas, no inversión aislada por sobrecarga del VD."}
        ]
      }
    ],
    "caso": {
      "titulo": "Disnea súbita e inestabilidad tras cirugía ortopédica",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Mujer de 64 años en el día 6 tras fijación de cadera presenta síncope al intentar deambular. Llega a reanimación con PA 82/50 mmHg, FC 128 lpm, FR 30 rpm y SatO2 83 % al aire ambiente. Sin sangrado visible en la herida quirúrgica.",
          "opciones": [
            {"t": "Administrar oxígeno suplementario, norepinefrina para sostener presión arterial, heparina no fraccionada IV (si no hay sangrado activo) y realizar ecocardiograma transtorácico urgente al pie de cama.", "ir": "n2", "ok": True, "fb": "Correcto: paciente en choque obstructivo; la ecocardiografía portátil orienta de inmediato sin arriesgar un traslado inestable."},
            {"t": "Administrar 2,000 mL de solución salina rápida y trasladar sola al tomógrafo sin monitorización ni vasopresor.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: el volumen excesivo colapsa más el VI por desplazamiento septal y trasladar a un paciente en choque sin soporte es peligroso."}
          ]
        },
        "e1": {
          "texto": "Durante la carga rápida de volumen la presión cae a 68/40 mmHg y aumenta la distensión yugular. La paciente sigue inestable antes de entrar al tomógrafo.",
          "opciones": [
            {"t": "Corregir de inmediato: suspender líquidos rápidos, iniciar norepinefrina IV, realizar ecocardiograma en sala de choque y preparar infusión de heparina no fraccionada.", "ir": "n2", "ok": False, "fb": "Estabilizar en sala de choque corrige el error inicial, aunque no suma acierto por el deterioro evitable."},
            {"t": "Indicar otros 1,500 mL de cristaloide antes de llamar a terapia intensiva.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Persistir en sobrecarga hídrica precipita paro por falla ventricular derecha."}
          ]
        },
        "n2": {
          "texto": "El ecocardiograma junto a la cama revela dilatación marcada del ventrículo derecho, movimiento septal paradójico y signo de McConnell, con trombo en tránsito en aurícula derecha. Persiste con PA 80/48 mmHg bajo norepinefrina y sin antecedente neuroquirúrgico ni sangrado intracraneal.",
          "opciones": [
            {"t": "Confirmar tromboembolia pulmonar de riesgo alto y administrar trombólisis sistémica urgente (revisando contraindicaciones absolutas) manteniendo anticoagulación.", "ir": "n3", "ok": True, "fb": "Correcto: la trombólisis reduce rápidamente la poscarga pulmonar derecha en riesgo alto."},
            {"t": "Posponer toda reperfusión 24 horas esperando el dímero D del laboratorio.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "El dímero D no tiene utilidad aquí y la demora conlleva altísima mortalidad."}
          ]
        },
        "n3": {
          "texto": "Tras la trombólisis y vigilancia en terapia intensiva, la PA mejora a 114/70 mmHg, se retira progresivamente la norepinefrina y la SatO2 sube a 94 %. A las 48 horas se encuentra estable, sin sangrados y con función renal conservada (TFG 68 mL/min).",
          "opciones": [
            {"t": "Transicionar de heparina no fraccionada a anticoagulación terapéutica de mantenimiento (p. ej. DOAC o HBPM según protocolo), buscar trombosis venosa residual y planear duración mínima de 3 meses.", "ir": "fin_ok", "ok": True, "fb": "Correcto: consolidar la anticoagulación evita recurrencia temprana mientras se evalúan factores reversibles."},
            {"t": "Suspender toda anticoagulación al terminar la trombólisis para evitar hematomas en la cadera.", "ir": "fin_mal", "ok": False, "fb": "Sin anticoagulación posterior la retrombosis temprana es muy frecuente."}
          ]
        },
        "fin_ok": {"texto": "Recuperación hemodinámica favorable sin secuelas hemorrágicas. Enseñanza: en embolia pulmonar de alto riesgo, la ecocardiografía portátil permite confirmar sobrecarga del VD sin traslados riesgosos, se evita sobrecargar volumen y se reperfusiona oportunamente.", "fin": True},
        "fin_mal": {"texto": "Paro cardiorrespiratorio por falla ventricular derecha o recurrencia trombótica. Enseñanza: respetar límites de líquidos en VD sobrecargado, evitar demoras innecesarias en alto riesgo y continuar anticoagulación posreperfusión.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "meningitis-bacteriana-encefalitis",
    "titulo": "Meningitis bacteriana aguda y encefalitis viral",
    "anio": "R2",
    "minutos": 25,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "IDSA Practice Guidelines for the Management of Bacterial Meningitis", "anio": 2004},
      {"nombre": "ESCMID Guideline: Diagnosis and Treatment of Acute Bacterial Meningitis", "anio": 2016},
      {"nombre": "Guía de Práctica Clínica IMSS sobre meningitis bacteriana aguda", "anio": "POR PRECISAR"}
    ],
    "resumen": {
      "intro": "La meningitis bacteriana aguda es una emergencia neurológica tiempo-dependiente cuya mortalidad y secuelas aumentan con cada hora de retraso en los antibióticos. El residente debe identificar en minutos cuándo se puede puncionar de forma segura vs cuándo tomar hemocultivos, administrar dexametasona más antibioticoterapia empírica inmediata y realizar tomografía craneal previa.",
      "secciones": [
        {
          "titulo": "Presentación clínica y criterios de tomografía antes de punción lumbar",
          "puntos": [
            "La tríada clásica (fiebre, rigidez de nuca y alteración del estado mental) está presente en menos de la mitad de los adultos, pero casi todos presentan al menos dos signos de cuatro (fiebre, cefalea, rigidez de nuca, estado mental alterado).",
            "Realizar tomografía simple de cráneo ANTES de la punción lumbar solo si existe al menos un criterio de riesgo (IDSA/ESCMID): inmunocompromiso grave, antecedente de enfermedad del SNC, crisis convulsivas de reciente inicio (<= 1 semana), papiledema, déficit neurológico focal o deterioro profundo del alerta (escala de Glasgow < 10 según ESCMID).",
            "Regla de oro: si se decide solicitar tomografía previa, tomar DOS pares de hemocultivos y administrar dexametasona + antibióticos empíricos ANTES de enviar al paciente a tomografía; jamás retrasar antibióticos por esperar imagen."
          ]
        },
        {
          "titulo": "Interpretación rápida del líquido cefalorraquídeo",
          "puntos": [
            "Meningitis bacteriana típica: pleocitosis intensa (> 1,000 células/µL) con predominio de neutrófilos (> 80 %), proteínas muy elevadas (> 100–200 mg/dL), hipoglucorraquia (< 40 mg/dL o relación glucosa LCR/sérica < 0.4) y lactato >= 4 mmol/L.",
            "Meningitis o encefalitis viral: pleocitosis moderada (10–500 células/µL) de predominio linfocítico (puede ser neutrofílica en las primeras 24 horas), glucosa normal (> 50 % de la sérica) y proteínas leves o normales.",
            "Meningitis tuberculosa o fúngica: curso subagudo, predominio linfocítico, proteínas marcadamente altas e hipoglucorraquia pronunciada; solicitar ADA, tinta china / antígeno criptocócico y GeneXpert MTB/RIF según sospecha."
          ]
        },
        {
          "titulo": "Tratamiento empírico inmediato (dosis de penetración meníngea)",
          "puntos": [
            "Dexametasona IV 10 mg (adulto; niños 0.15 mg/kg) antes o simultáneamente con la primera dosis antibiótica (máximo hasta 4 horas después según ESCMID; suspender si se descarta S. pneumoniae o no es bacteriana).",
            "Adulto de 18–50 años inmunocompetente: ceftriaxona 2 g IV c/12 h (máx. 4 g/día) MÁS vancomicina 15–20 mg/kg IV c/8–12 h (dosis de carga según función renal y protocolo institucional, máx. POR PRECISAR).",
            "Adulto > 50 años, inmunocomprometido o alcohólico: agregar ampicilina 2 g IV c/4 h (máx. 12 g/día) para cubrir Listeria monocytogenes. Si hay crisis, deterioro conductual o afectación temporal sugestiva de encefalitis herpética, añadir aciclovir 10 mg/kg IV c/8 h (ajustado con TFG disminuida)."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Esquema antibiótico empírico de meningitis bacteriana en adultos",
        "columnas": ["Grupo de edad / riesgo", "Patógenos principales", "Esquema IV inmediato"],
        "filas": [
          ["18–50 años inmunocompetente", "S. pneumoniae, N. meningitidis", "Ceftriaxona 2 g c/12 h + Vancomicina 15–20 mg/kg c/8–12 h (+ Dexametasona 10 mg c/6 h × 4 días)"],
          ["> 50 años, embarazo o inmunocompromiso", "+ Listeria monocytogenes", "Ceftriaxona 2 g c/12 h + Vancomicina + Ampicilina 2 g c/4 h (+ Dexametasona)"],
          ["Posneurocirugía o fractura base de cráneo", "S. aureus, P. aeruginosa, bacilos G(-)", "Vancomicina + Cefepima 2 g c/8 h o Meropenem 2 g c/8 h (ajustar a TFG)"]
        ]
      },
      "perlas": [
        "La tríada clásica falta en > 50 % de los casos; fiebre + cefalea + cualquier alteración del estado mental basta para iniciar el algoritmo.",
        "La dexametasona debe aplicarse justo antes o junto con la primera dosis de ceftriaxona/vancomicina y no después de haber iniciado antibióticos por horas.",
        "La afección febril aguda con alucinaciones olfatorias, alteración de conducta, afasia o lesiones en lóbulo temporal obliga a cubrir virus herpes simple con aciclovir IV sin esperar PCR."
      ],
      "banderas_rojas": [
        "Déficit neurológico focal, papiledema, convulsiones recientes o Glasgow < 10 antes de punción lumbar: riesgo de herniación transtentorial.",
        "Púrpura petequial o equimótica de rápida progresión (meningococemia): iniciar ceftriaxona y aislamiento de gotas inmediato.",
        "Retraso en inicio antibiótico esperando tomografía o reporte completo de LCR."
      ]
    },
    "novedades": [],
    "enlaces_assist": [
      {"etiqueta": "Abrir MI Assist", "href": "../mi/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Regla clave antes de enviar a tomografía cuando está indicada previa a punción lumbar", "r": "Tomar dos pares de hemocultivos e iniciar dexametasona + antibióticos empíricos IV de inmediato ANTES de ir a imagen."},
      {"id": "t2", "f": "Indicaciones principales de TC craneal previa a punción lumbar (IDSA/ESCMID)", "r": "Inmunocompromiso, lesión previa del SNC, crisis convulsivas recientes, papiledema, déficit focal o deterioro grave de conciencia."},
      {"id": "t3", "f": "Dosis de ceftriaxona en meningitis bacteriana del adulto", "r": "2 g IV cada 12 horas (total 4 g/día; doble de la dosis estándar de infección no meníngea)."},
      {"id": "t4", "f": "¿Qué antibiótico debe agregarse siempre en mayores de 50 años o embarazadas?", "r": "Ampicilina 2 g IV cada 4 horas (o trimetoprim-sulfametoxazol si alergia grave a betalactámicos) para cubrir Listeria monocytogenes."},
      {"id": "t5", "f": "Dosis y momento de la dexametasona en meningitis bacteriana del adulto", "r": "10 mg IV antes o junto con el primer antibiótico, y continuar cada 6 horas por 4 días si se confirma neumococo."},
      {"id": "t6", "f": "Patrón de LCR característico de meningitis bacteriana", "r": "Leucocitos > 1,000/µL (> 80 % neutrófilos), proteínas > 100–200 mg/dL y glucosa LCR/sérica < 0.4."},
      {"id": "t7", "f": "Patrón de LCR característico de meningitis viral", "r": "Leucocitos 10–500/µL (predominio linfocítico tras las primeras 24 h), proteínas < 100 mg/dL y glucosa normal (> 50 % de sérica)."},
      {"id": "t8", "f": "Tratamiento empírico ante sospecha de encefalitis herpética (VHS-1)", "r": "Aciclovir 10 mg/kg IV cada 8 horas (vigilando hidratación y función renal por riesgo de cristaluria nefrotóxica)."},
      {"id": "t9", "f": "Cobertura empírica en meningitis asociada a derivación ventricular o posneurocirugía", "r": "Vancomicina + cefepima 2 g c/8 h o meropenem 2 g c/8 h IV para cubrir estafilococos y Pseudomonas aeruginosa."},
      {"id": "t10", "f": "Efecto sobre hemocultivos si se administra antibiótico antes de puncionar", "r": "Los hemocultivos previos al antibiótico recuperan el germen en > 50–70 % de casos y el LCR conserva pleocitosis y bioquímica alterada."},
      {"id": "t11", "f": "Quimioprofilaxis para contactos estrechos de meningitis por Neisseria meningitidis", "r": "Rifampicina 600 mg VO c/12 h × 2 días (o ciprofloxacina 500 mg DU o ceftriaxona 250 mg IM DU en embarazo)."},
      {"id": "t12", "f": "Precaución de aislamiento inicial en sospecha de meningitis meningocócica", "r": "Precauciones de gotas hasta completar 24 horas de antibioticoterapia efectiva."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Varón de 64 años llega a urgencias por fiebre de 39.2 °C, cefalea intensa, confusión progresiva y hemiparesia braquiocrural derecha de 2 horas de evolución.",
        "pregunta": "¿Cuál es la secuencia correcta de acciones en los primeros 15 minutos?",
        "opciones": [
          {"t": "Realizar punción lumbar inmediata y esperar el análisis del LCR para decidir antibióticos.", "ok": False, "e": "Tiene déficit focal (hemiparesia); puncionar sin tomografía previa conlleva riesgo de herniación."},
          {"t": "Tomar dos hemocultivos, aplicar dexametasona IV + ceftriaxona 2 g + vancomicina + ampicilina 2 g IV de inmediato y trasladar a TC simple de cráneo antes de punción lumbar.", "ok": True, "e": "Correcto: nunca se retrasan antibióticos ni esteroide por la tomografía y en > 50 años se agrega ampicilina para Listeria."},
          {"t": "Enviar primero a TC de cráneo y, si no hay edema, dar ceftriaxona 1 g cada 24 h.", "ok": False, "e": "La espera en tomografía retrasa tratamiento vital y 1 g cada 24 h es subdosis para meninges."},
          {"t": "Administrar solo paracetamol IV y reevaluar estado neurológico en 2 horas.", "ok": False, "e": "La meningitis bacteriana requiere cobertura antimicrobiana urgente."}
        ]
      },
      {
        "id": "p2",
        "caso": "Resultado de LCR en mujer de 34 años sin focalización: aspecto turbio, leucocitos 2,400/µL (92 % neutrófilos), proteínas 280 mg/dL, glucosa LCR 18 mg/dL (glucemia capilar 120 mg/dL).",
        "pregunta": "¿Qué diagnóstico explica mejor este perfil?",
        "opciones": [
          {"t": "Meningitis bacteriana aguda.", "ok": True, "e": "Correcto: pleocitosis > 1,000 con predominio neutrofílico, proteinorraquia alta e hipoglucorraquia marcada (relación 0.15) son clásicas de etiología bacteriana."},
          {"t": "Meningitis viral no complicada.", "ok": False, "e": "La etiología viral suele cursar con glucosa normal y predominio linfocítico moderado."},
          {"t": "Hemorragia subaracnoidea aislada.", "ok": False, "e": "No explica > 2,000 neutrófilos ni glucosa de 18 mg/dL sin xantocromía ni eritrocitos."},
          {"t": "Punción lumbar traumática pura.", "ok": False, "e": "La punción traumática mantiene glucosa normal y eritrocitos elevados."}
        ]
      },
      {
        "id": "p3",
        "caso": "Paciente de 28 años con antecedente de fractura craneofacial hace 10 días e implante neuroquirúrgico reciente ingresa con fiebre, cefalea y rigidez de nuca.",
        "pregunta": "¿Qué esquema antibiótico empírico cubre los microorganismos asociados a este contexto?",
        "opciones": [
          {"t": "Ampicilina en monoterapia.", "ok": False, "e": "No cubre Pseudomonas ni estafilococos resistentes."},
          {"t": "Vancomicina + cefepima 2 g IV c/8 h (o meropenem 2 g IV c/8 h).", "ok": True, "e": "Correcto: en meningitis posneuroquirúrgica se requiere cubrir S. aureus (incluyendo SARM) y bacilos gramnegativos como Pseudomonas."},
          {"t": "Ceftriaxona 1 g IV c/24 h.", "ok": False, "e": "Carece de actividad anti-Pseudomonas y la dosis es insuficiente."},
          {"t": "Aciclovir oral más amoxicilina.", "ok": False, "e": "Inadecuado para meningitis bacteriana nosocomial."}
        ]
      },
      {
        "id": "p4",
        "caso": "Varón de 46 años llega con fiebre, alteración aguda de conducta, alucinaciones olfatorias y crisis convulsiva focal. La punción lumbar (tras TC normal) muestra 95 leucocitos/µL (88 % linfocitos), proteínas 78 mg/dL y glucosa normal.",
        "pregunta": "¿Qué antiviral debe iniciarse sin esperar el reporte de PCR en LCR?",
        "opciones": [
          {"t": "Oseltamivir 75 mg VO cada 12 h.", "ok": False, "e": "Se usa para influenza, no para encefalitis viral aguda."},
          {"t": "Aciclovir 10 mg/kg IV cada 8 h (hidratación adecuada y vigilancia renal).", "ok": True, "e": "Correcto: la sospecha de encefalitis por VHS obliga a iniciar aciclovir IV inmediato porque mejora la supervivencia."},
          {"t": "Valaciclovir 500 mg VO cada 12 h.", "ok": False, "e": "La biodisponibilidad oral no alcanza niveles suficientes en encefalitis."},
          {"t": "Ninguno hasta confirmar PCR positiva en 72 horas.", "ok": False, "e": "Demorar el antiviral empeora gravemente las secuelas neurológicas."}
        ]
      },
      {
        "id": "p5",
        "caso": "Sobre el uso de dexametasona en meningitis bacteriana aguda del adulto.",
        "pregunta": "¿En qué momento pierde su eficacia demostrada para reducir mortalidad y secuelas?",
        "opciones": [
          {"t": "Cuando se administra justo antes o al mismo tiempo que el primer antibiótico.", "ok": False, "e": "Ese es justamente el momento óptimo indicado."},
          {"t": "Cuando se inicia varias horas después de los antibióticos porque ya ocurrió lisis bacteriana masiva.", "ok": True, "e": "Correcto: la dexametasona atenúa la respuesta inflamatoria subaracnoidea desencadenada por la bacteriólisis."},
          {"t": "Cuando el paciente es mayor de 40 años.", "ok": False, "e": "Su beneficio principal en adultos es en meningitis neumocócica."},
          {"t": "Cuando se combina con vancomicina y ceftriaxona.", "ok": False, "e": "Es el esquema estándar recomendado."}
        ]
      },
      {
        "id": "p6",
        "caso": "Joven de 19 años que habita en dormitorio universitario llega con fiebre, hipotensión leve y petequias que coalescen en piernas rápidamente. Se inicia ceftriaxona empírica.",
        "pregunta": "¿Qué medida preventiva adicional corresponde para sus compañeros de habitación?",
        "opciones": [
          {"t": "Quimioprofilaxis con rifampicina, ciprofloxacina (dosis única) o ceftriaxona IM y aislamiento de gotas 24 h.", "ok": True, "e": "Correcto: en sospecha de meningococemia se requiere quimioprofilaxis temprana a contactos estrechos."},
          {"t": "Aislamiento respiratorio estricto durante 14 días sin profilaxis farmacológica.", "ok": False, "e": "Tras 24 horas de antibiótico efectivo cede el contagio y los contactos necesitan quimioprofilaxis."},
          {"t": "Administrar dexametasona oral a todo el dormitorio.", "ok": False, "e": "Los esteroides no sirven de profilaxis."},
          {"t": "Esperar 10 días para ver quién desarrolla fiebre.", "ok": False, "e": "La mayoría de casos secundarios ocurren en la primera semana."}
        ]
      },
      {
        "id": "p7",
        "caso": "En un paciente con sospecha de meningitis y alergia grave documentada a penicilinas (anafilaxia previa), mayor de 55 años.",
        "pregunta": "¿Qué fármaco sustituye eficazmente a ampicilina para cobertura de Listeria monocytogenes?",
        "opciones": [
          {"t": "Clindamicina 600 mg IV cada 8 h.", "ok": False, "e": "Listeria es intrínsecamente resistente a lincosamidas y cefalosporinas."},
          {"t": "Trimetoprim-sulfametoxazol IV (calculado por componente TMP).", "ok": True, "e": "Correcto: TMP-SMX es la alternativa de elección para Listeria en anafilaxia grave a penicilina."},
          {"t": "Cefepima 2 g IV cada 8 h.", "ok": False, "e": "Las cefalosporinas carecen de actividad clínica contra Listeria monocytogenes."},
          {"t": "Azitromicina 500 mg IV cada 24 h.", "ok": False, "e": "Mala penetración al sistema nervioso central."}
        ]
      },
      {
        "id": "p8",
        "caso": "Mujer de 24 años con cefalea intensa, fiebre de 38.6 °C y rigidez de nuca, sin inmunocompromiso, Glasgow 15, fondo de ojo normal y sin crisis convulsivas ni déficit focal.",
        "pregunta": "¿Es obligatoria una tomografía de cráneo antes de realizar la punción lumbar?",
        "opciones": [
          {"t": "Sí, en todo paciente con cefalea debe pedirse TC antes de la punción.", "ok": False, "e": "Las guías IDSA y ESCMID muestran que la TC rutinaria sin criterios de alarma solo retrasa el diagnóstico."},
          {"t": "No; al no tener ningún criterio de riesgo neurológico ni inmunocompromiso, puede procederse directamente a la punción lumbar.", "ok": True, "e": "Correcto: sin banderas rojas de masa ocupativa o herniación, se hace punción lumbar directa tras hemocultivos."},
          {"t": "Solo si tiene más de 25 años.", "ok": False, "e": "La edad no es criterio de TC previa por sí sola (para antibióticos en > 50 sí cambia ampicilina)."},
          {"t": "Debe hacerse resonancia magnética antes de cualquier otra acción.", "ok": False, "e": "No está indicada de entrada para retrasar antibióticos."}
        ]
      }
    ],
    "caso": {
      "titulo": "Fiebre, confusión y crisis convulsiva en urgencias",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Varón de 61 años con etilismo crónico es traído por fiebre de 39.4 °C, somnolencia (Glasgow 11) y una crisis convulsiva tónico-clónica generalizada en el trayecto a urgencias. Rigidez de nuca positiva y sin petequias.",
          "opciones": [
            {"t": "Tomar dos pares de hemocultivos, aplicar dexametasona 10 mg IV + ceftriaxona 2 g + vancomicina + ampicilina 2 g IV y solicitar TC de cráneo previa a la punción lumbar.", "ir": "n2", "ok": True, "fb": "Correcto: la crisis convulsiva y > 50 años justifican TC previa, cobertura para Listeria e inicio inmediato de tratamiento antes de bajar a imagen."},
            {"t": "Enviar primero a TC simple sin tomar cultivos ni administrar antibióticos hasta ver si se puede hacer punción lumbar.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: retrasar el antibiótico por esperar la tomografía eleva directamente la mortalidad."}
          ]
        },
        "e1": {
          "texto": "Pasan 75 minutos entre la espera del tomógrafo y la camilla; el paciente desciende a Glasgow 9 con taquicardia e hipotensión limítrofe antes de que salga el reporte radiológico.",
          "opciones": [
            {"t": "Corregir de inmediato: obtener hemocultivos al instante, aplicar dexametasona + ceftriaxona + vancomicina + ampicilina IV y optimizar vía aérea/hemodinamia.", "ir": "n2", "ok": False, "fb": "Iniciar el esquema ahora frena la progresión aunque la demora generó riesgo grave no contabilizable como acierto."},
            {"t": "Esperar otros 40 minutos a que el radiólogo dicte el resultado oficial para elegir antibiótico.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "La sepsis meningocócica o neumocócica progresa rápidamente a choque refractario."}
          ]
        },
        "n2": {
          "texto": "La TC de cráneo descarta masa ocupativa o efecto de herniación. Se realiza punción lumbar: LCR turbio con 3,100 leucocitos/µL (91 % neutrófilos), proteínas 310 mg/dL, glucosa 15 mg/dL y cocos grampositivos en diplos en la tinción de Gram.",
          "opciones": [
            {"t": "Mantener ceftriaxona + vancomicina IV, continuar dexametasona 10 mg IV c/6 h × 4 días ante sospecha de neumococo y ajustar ampicilina cuando se descarte Listeria en cultivo.", "ir": "n3", "ok": True, "fb": "Correcto: en diplococos grampositivos la dexametasona ha mostrado beneficio y vancomicina cubre posible resistencia a penicilina/ceftriaxona."},
            {"t": "Suspender de inmediato vancomicina y dexametasona porque ya vimos cocos grampositivos.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "S. pneumoniae resistente a cefalosporinas requiere vancomicina hasta antibiograma y la dexametasona es clave en neumococo."}
          ]
        },
        "n3": {
          "texto": "A las 48 horas el cultivo confirma Streptococcus pneumoniae sensible a ceftriaxona (CMI baja) y hemocultivos negativos para Listeria. Paciente afebril y recuperando alerta.",
          "opciones": [
            {"t": "Desescalar vancomicina y ampicilina según antibiograma, completar esquema de ceftriaxona meníngea (10–14 días) y valorar función auditiva previa al egreso.", "ir": "fin_ok", "ok": True, "fb": "Correcto: el desescalamiento dirigido evita toxicidad innecesaria (como nefrotoxicidad por vancomicina) sin perder eficacia."},
            {"t": "Cambiar a amoxicilina oral 500 mg cada 8 h al día 3 por mejoría clínica.", "ir": "fin_mal", "ok": False, "fb": "La vía oral no logra concentraciones bactericidas en espacio subaracnoideo."}
          ]
        },
        "fin_ok": {"texto": "Resolución clínica sin secuelas motoras graves. Enseñanza: ante banderas rojas se pide TC antes de punción lumbar, pero los hemocultivos, dexametasona y antibióticos empíricos SIEMPRE van antes de la tomografía.", "fin": True},
        "fin_mal": {"texto": "Choque séptico refractario o recaída neurológica grave. Enseñanza: nunca diferir tratamiento esperando tomografía ni suspender vancomicina antes del antibiograma en neumococo.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "estado-hiperosmolar-hiperglucemico",
    "titulo": "Estado hiperosmolar hiperglucémico",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "ADA/EASD/JBDS Consensus Report: Hyperglycemic Crises in Adults With Diabetes", "anio": 2024},
      {"nombre": "Joint British Diabetes Societies (JBDS): Management of Hyperosmolar Hyperglycaemic State (HHS) in Adults", "anio": 2022}
    ],
    "resumen": {
      "intro": "El estado hiperosmolar hiperglucémico cursa con hiperglucemia extrema, deshidratación grave e hiperosmolaridad plasmática con cetosis mínima o ausente. Aunque comparte pilares con la cetoacidosis, el déficit de agua libre es mucho mayor (8–10 litros) y la reposición hídrica precede deliberadamente a la insulina para prevenir colapso circulatorio y descenso brusco de osmolaridad.",
      "secciones": [
        {
          "titulo": "Diagnóstico y cálculo de osmolaridad efectiva",
          "puntos": [
            "Criterios ADA 2024: glucemia >= 600 mg/dL, osmolaridad sérica efectiva > 300 mOsm/kg (o osmolaridad total > 320 mOsm/kg), ausencia de cetosis significativa (beta-hidroxibutirato < 3.0 mmol/L o cetonuria < 2+), pH arterial/venoso >= 7.30 y bicarbonato >= 15–18 mmol/L.",
            "Osmolaridad efectiva = 2 × [Na medido (mmol/L)] + [Glucosa (mg/dL) / 18]. Recordar corregir el sodio por hiperglucemia (+1.6 mEq/L por cada 100 mg/dL arriba de 100 mg/dL; +2.4 si glucosa > 400 mg/dL) para decidir tipo de solución tras la primera hora.",
            "El deterioro neurológico (obnubilación, estupor o convulsiones focales) correlaciona estrechamente con osmolaridad efectiva > 320–330 mOsm/kg más que con el nivel aislado de glucemia."
          ]
        },
        {
          "titulo": "Hidratación cuidadosa antes de insulina",
          "puntos": [
            "Déficit típico de agua libre de 100 a 200 mL/kg. Iniciar con solución salina al 0.9 % (500–1,000 mL/h en las primeras horas, ajustado a estado cardiopulmonar y renal en el adulto mayor).",
            "Según JBDS 2022 y consenso ADA 2024: en el estado hiperosmolar puro (sin cetoacidosis significativa) la rehidratación sola baja la glucosa 75–100 mg/dL/h; retrasar la insulina IV hasta que la glucosa deje de descender con líquidos o al menos 1–2 horas tras restaurar perfusión.",
            "Meta segura de descenso: glucosa 50–75 mg/dL/h y osmolaridad 3–8 mOsm/kg/h; cambios más rápidos aumentan el riesgo de edema cerebral o desmielinización osmótica."
          ]
        },
        {
          "titulo": "Insulina, electrolitos y prevención de trombosis",
          "puntos": [
            "Verificar SIEMPRE potasio >= 3.5 mmol/L antes de iniciar insulina (regla de oro compartida con cetoacidosis; con < 3.5 reponer primero a 20–40 mEq/h con monitorización).",
            "Cuando se inicie insulina regular IV, hacerlo a velocidad menor que en cetoacidosis (0.05 UI/kg/h, ajustando según protocolo; máximo POR PRECISAR) y mantener glucosa objetivo entre 200 y 250–300 mg/dL añadiendo dextrosa al llegar a 250–300 mg/dL.",
            "La hiperosmolaridad grave confiere un riesgo elevado de trombosis venosa y arterial: iniciar tromboprofilaxis farmacológica con heparina de bajo peso molecular o HNF salvo contraindicación hemorrágica activa."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Diferencias prácticas entre Cetoacidosis y Estado Hiperosmolar",
        "columnas": ["Parámetro", "Cetoacidosis diabética", "Estado hiperosmolar hiperglucémico"],
        "filas": [
          ["Glucosa y osmolaridad efectiva", ">= 200 mg/dL; osmolaridad variable", ">= 600 mg/dL; osmolaridad efectiva > 300 mOsm/kg"],
          ["pH y beta-hidroxibutirato", "pH < 7.30, HCO3 < 18, cetonas >= 3.0 mmol/L", "pH >= 7.30, HCO3 >= 15–18, cetonas < 3.0 mmol/L"],
          ["Inicio de insulina IV", "Inmediato tras K >= 3.5 (0.1 UI/kg/h)", "Tras reanimación hídrica inicial y K >= 3.5 (0.05 UI/kg/h)"]
        ]
      },
      "perlas": [
        "En un adulto mayor con hiperglucemia de 950 mg/dL, la hidratación isotónica inicial suele descender la glucemia significativamente sin necesidad de bolo de insulina.",
        "Al bajar la glucosa con insulina, el agua se mueve del espacio intravascular al intracelular: si no hidrataste primero, precipitas choque hipovolémico.",
        "Revisa cuidadosamente pies y puntos de presión: la deshidratación severa y el estado protrombótico del HHS precipitan isquemia arterial aguda y eventos trombóticos."
      ],
      "banderas_rojas": [
        "Inicio prematuro de bolo de insulina antes de restaurar volumen intravascular o con potasio < 3.5 mmol/L.",
        "Descenso de osmolaridad > 8 mOsm/kg/h o descenso rápido de glucosa > 100 mg/dL/h con deterioro neurológico.",
        "Adulto mayor frágil con cardiopatía en quien cargas hídricas sin vigilancia causan edema pulmonar."
      ]
    },
    "novedades": [
      {"anio": 2024, "texto": "El consenso ADA/EASD/JBDS 2024 fijó el punto de corte práctico de osmolaridad efectiva en > 300 mOsm/kg (o total > 320 mOsm/kg) e insistió en tasas de insulina reducidas (0.05 UI/kg/h) una vez estabilizado el volumen."}
    ],
    "enlaces_assist": [
      {"etiqueta": "Abrir MI Assist", "href": "../mi/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Fórmula de osmolaridad sérica efectiva", "r": "2 × [Na medido (mmol/L)] + [Glucosa (mg/dL) / 18]. (Valor diagnóstico > 300 mOsm/kg en consenso ADA 2024)."},
      {"id": "t2", "f": "Por qué NO se recomienda bolo inicial de insulina en estado hiperosmolar puro", "r": "El desplazamiento súbito de glucosa y agua hacia las células sin volumen previo puede colapsar la volemia y causar caída brusca de osmolaridad."},
      {"id": "t3", "f": "Velocidad recomendada de infusión de insulina regular IV en HHS (JBDS / ADA 2024)", "r": "0.05 UI/kg/h (mitad que en CAD), tras hidratación inicial y confirmación de potasio >= 3.5 mmol/L."},
      {"id": "t4", "f": "Umbral de glucemia en el cual se agrega solución glucosada al 5 % en HHS", "r": "Al llegar a 250–300 mg/dL (mantener entre 200 y 250 mg/dL mientras se normaliza la osmolaridad)."},
      {"id": "t5", "f": "Ritmo seguro de descenso de osmolaridad plasmática", "r": "Entre 3 y 8 mOsm/kg por hora."},
      {"id": "t6", "f": "Déficit aproximado de agua en estado hiperosmolar frente a cetoacidosis", "r": "Aproximadamente 100–200 mL/kg (~8–10 litros en adultos), mayor que en cetoacidosis (~6 litros)."},
      {"id": "t7", "f": "Complicación hematológica frecuente en HHS que exige prevención en hospitalización", "r": "Tromboembolia venosa o trombosis arterial: indicar tromboprofilaxis con HBPM o HNF si no hay sangrado."},
      {"id": "t8", "f": "Sodio corregido cuando glucosa es 900 mg/dL y sodio medido 142 mmol/L", "r": "142 + [2.4 × ((900 - 100)/100)] = 142 + 19.2 = 161.2 mmol/L (hipernatremia hiperosmolar grave)."},
      {"id": "t9", "f": "Precipitante infeccioso más común de estado hiperosmolar en adultos mayores", "r": "Neumonía e infección de vías urinarias (junto con omisión de tratamiento o evento vascular agudo)."},
      {"id": "t10", "f": "Signo clínico que explica por qué el sodio medido suele parecer normal o bajo inicialmente", "r": "Hiponatremia dilucional por salida osmótica de agua intracelular hacia el compartimiento vascular."},
      {"id": "t11", "f": "Criterio metabólico de resolución del HHS según JBDS / ADA 2024", "r": "Osmolaridad efectiva < 300 mOsm/kg, recuperación del estado de alerta basal y retorno de tolerancia oral."},
      {"id": "t12", "f": "¿Qué pacientes pueden presentar síndrome mixto CAD-HHS?", "r": "Hasta un tercio de las crisis hiperglucémicas cursan con pH < 7.30 + cetonemia >= 3.0 + osmolaridad > 300 mOsm/kg; se tratan con hidratación prioritaria e insulina 0.1 UI/kg/h."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Mujer de 74 años con diabetes tipo 2 llega letárgica tras 5 días de infección urinaria. Glucosa 880 mg/dL, Na medido 144 mmol/L, K 4.1 mmol/L, pH venoso 7.34, bicarbonato 21 mmol/L, cetonas séricas 0.6 mmol/L.",
        "pregunta": "¿Cuál es su osmolaridad efectiva aproximada y diagnóstico?",
        "opciones": [
          {"t": "295 mOsm/kg; cetoacidosis euglucémica.", "ok": False, "e": "Glucosa de 880 y pH 7.34 descartan cetoacidosis euglucémica."},
          {"t": "~337 mOsm/kg; estado hiperosmolar hiperglucémico.", "ok": True, "e": "Correcto: 2(144) + 880/18 = 288 + 48.9 = 336.9 mOsm/kg; cumple todos los criterios de HHS."},
          {"t": "312 mOsm/kg; cetoacidosis grave.", "ok": False, "e": "No hay acidosis metabólica ni cetosis significativa."},
          {"t": "270 mOsm/kg; hiponatremia sintomática.", "ok": False, "e": "El sodio corregido supera 162 mmol/L."}
        ]
      },
      {
        "id": "p2",
        "caso": "En el paciente anterior (HHS puro con K 4.1 y PA 92/58 mmHg), el residente de primer año propone aplicar un bolo de 10 UI de insulina regular en el minuto 1.",
        "pregunta": "¿Por qué debe evitarse esa conducta?",
        "opciones": [
          {"t": "Porque la insulina en HHS está prohibida durante toda la hospitalización.", "ok": False, "e": "Sí se usa insulina en infusión lenta después de hidratar si el descenso se estabiliza."},
          {"t": "Porque iniciar insulina rápida antes de reponer volumen desplaza agua hacia el espacio intracelular, agravando el choque hipovolémico y el descenso brusco de osmolaridad.", "ok": True, "e": "Correcto: la prioridad en la primera hora es restaurar el volumen con solución salina al 0.9 %."},
          {"t": "Porque provoca alcalosis respiratoria aguda.", "ok": False, "e": "No es un efecto de la insulina."},
          {"t": "Porque debe darse primero bicarbonato de sodio.", "ok": False, "e": "El bicarbonato no tiene indicación con pH >= 7.30."}
        ]
      },
      {
        "id": "p3",
        "caso": "Tras 3 horas de rehidratación con solución salina al 0.9 % (2 litros totales), el paciente mejora PA a 118/72 mmHg, diuresis 55 mL/h, K 3.9 mmol/L y glucosa 640 mg/dL (ya descendió más lento en la última hora).",
        "pregunta": "¿A qué dosis se recomienda iniciar la infusión continua de insulina regular IV en HHS puro?",
        "opciones": [
          {"t": "0.3 UI/kg/h con bolo previo de 0.2 UI/kg.", "ok": False, "e": "Dosis excesiva con alto riesgo de hipoglucemia y edema cerebral."},
          {"t": "0.05 UI/kg/h (sin bolo inicial) asegurando potasio >= 3.5 mmol/L.", "ok": True, "e": "Correcto: la infusión a baja velocidad (0.05 UI/kg/h) evita descensos bruscos osmóticos."},
          {"t": "Insulina glargina 40 UI subcutánea única sin infusión IV.", "ok": False, "e": "Su absorción en deshidratación es errática e impide titular hora a hora."},
          {"t": "Metformina 850 mg por sonda nasogástrica.", "ok": False, "e": "Contraindicada en crisis hiperglucémica aguda."}
        ]
      },
      {
        "id": "p4",
        "caso": "Un hombre de 69 años ingresado por HHS tiene osmolaridad efectiva inicial de 346 mOsm/kg. A las 3 horas de manejo su osmolaridad bajó a 310 mOsm/kg (-12 mOsm/kg/h) y presenta cefalea y confusión nueva.",
        "pregunta": "¿Qué riesgo clínico explica ese descenso demasiado rápido?",
        "opciones": [
          {"t": "Edema cerebral osmótico o lesión por cambio rápido de tonicidad.", "ok": True, "e": "Correcto: el cambio debe mantenerse idealmente en 3–8 mOsm/kg/h; velocidades mayores crean gradiente osmótico cerebral."},
          {"t": "Cetoacidosis de rebote inmediato.", "ok": False, "e": "La osmolaridad bajó, no hay falta de volumen ni acidosis súbita esperada."},
          {"t": "Crisis hipertensiva maligna por potasio.", "ok": False, "e": "No guarda relación."},
          {"t": "Es la evolución esperada normal sin necesidad de vigilar líquidos.", "ok": False, "e": "Un descenso de 12 mOsm/kg/h excede el margen seguro y exige desacelerar."}
        ]
      },
      {
        "id": "p5",
        "caso": "Paciente con HHS cuya glucosa desciende a 270 mg/dL mientras la osmolaridad efectiva sigue en 308 mOsm/kg y el paciente persiste somnoliento.",
        "pregunta": "¿Cuál es la conducta recomendada respecto a glucosa y soluciones?",
        "opciones": [
          {"t": "Agregar solución glucosada al 5 % manteniendo meta de glucosa entre 200 y 250–300 mg/dL mientras baja gradualmente el sodio/osmolaridad.", "ok": True, "e": "Correcto: protege contra hipoglucemia e hipoosmolaridad brusca mientras continúa la reposición de agua libre."},
          {"t": "Bajar la glucosa rápidamente por debajo de 90 mg/dL en las próximas 2 horas.", "ok": False, "e": "Aumenta riesgo de deterioro neurológico osmótico."},
          {"t": "Suspender toda hidratación IV inmediatamente.", "ok": False, "e": "Sigue con hiperosmolaridad > 300 mOsm/kg."},
          {"t": "Aplicar glucagón 1 mg IM de rutina.", "ok": False, "e": "Sin hipoglucemia no procede glucagón."}
        ]
      },
      {
        "id": "p6",
        "caso": "¿Qué medida de soporte profiláctico es particularmente importante en el adulto mayor hospitalizado por HHS sin contraindicación hemorrágica?",
        "pregunta": "Seleccione la conducta correcta:",
        "opciones": [
          {"t": "Anticoagulación profiláctica (enoxaparina o heparina no fraccionada según TFG) por el alto estado protrombótico.", "ok": True, "e": "Correcto: la deshidratación extrema y viscosidad incrementan notoriamente trombosis venosa y arterial."},
          {"t": "Ácido acetilsalicílico 500 mg cada 8 horas.", "ok": False, "e": "Aumenta riesgo gastrolesivo sin ofrecer profilaxis óptima de TVP."},
          {"t": "Transfusión de plasma fresco congelado.", "ok": False, "e": "No está indicada."},
          {"t": "Furosemida diaria para forzar diuresis.", "ok": False, "e": "Empeora severamente el déficit hídrico."}
        ]
      },
      {
        "id": "p7",
        "caso": "Paciente en estudio por HHS con sodio medido de 148 mmol/L tras corregir glucemia (sodio corregido 166 mmol/L) y PA estabilizada después de la primera hora.",
        "pregunta": "¿Qué solución intravenosa suele elegirse tras la reposición inicial isotónica si el sodio corregido permanece muy alto?",
        "opciones": [
          {"t": "Solución salina hipotónica al 0.45 % (250–500 mL/h) vigilando que la osmolaridad no caiga > 8 mOsm/kg/h.", "ok": True, "e": "Correcto: repone gradualmente el déficit de agua libre cuando el sodio corregido está elevado y el estado hemodinámico ya está estable."},
          {"t": "Solución salina hipertónica al 3 %.", "ok": False, "e": "Agravaría letalmente la hiperosmolaridad."},
          {"t": "Albúmina al 25 % en bolos repetidos.", "ok": False, "e": "No repone agua libre ni corrige hipernatremia."},
          {"t": "Bicarbonato molar 1 M en infusión rápida.", "ok": False, "e": "Aporta sodio adicional y empeora la hipernatremia."}
        ]
      },
      {
        "id": "p8",
        "caso": "Paciente llega con glucosa 720 mg/dL, osmolaridad efectiva 318 mOsm/kg, pH venoso 7.16, bicarbonato 11 mmol/L y beta-hidroxibutirato 4.5 mmol/L.",
        "pregunta": "¿Cómo se clasifica y maneja este cuadro?",
        "opciones": [
          {"t": "Crisis mixta (cetoacidosis + hiperosmolaridad): rehidratación vigorosa prioritaria + potasio >= 3.5 + infusión de insulina a 0.1 UI/kg/h para cerrar brecha aniónica.", "ok": True, "e": "Correcto: hasta un tercio de pacientes tiene componente mixto; requiere controlar tanto el déficit severo de volumen como la cetogénesis activa."},
          {"t": "HHS puro; prohibido usar insulina las primeras 12 horas.", "ok": False, "e": "Con cetonemia de 4.5 y pH 7.16 hay cetoacidosis activa que exige insulina tras hidratar y checar potasio."},
          {"t": "Hipoglucemia reactiva tardía.", "ok": False, "e": "Glucosa de 720 mg/dL."},
          {"t": "Acidosis láctica aislada por metformina sin relación con cetonas.", "ok": False, "e": "El beta-hidroxibutirato de 4.5 mmol/L confirma cetoacidosis significativa."}
        ]
      }
    ],
    "caso": {
      "titulo": "Adulto mayor somnoliento con glucemia extrema",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Varón de 76 años con diabetes tipo 2 vive solo y es traído por disminución de alerta tras 4 días de polidipsia, diarrea y fiebre. PA 88/54 mmHg, FC 116 lpm, mucosa oral muy seca. Glucometría capilar 'HI' (> 600 mg/dL), gasometría venosa con pH 7.35, HCO3 22 mmol/L, K 3.8 mmol/L, Na 143 mmol/L, glucosa venosa 920 mg/dL (osmolaridad efectiva 337 mOsm/kg).",
          "opciones": [
            {"t": "Iniciar rehidratación intravenosa con solución salina al 0.9 % (500–1,000 mL en la primera hora según tolerancia cardiopulmonar), solicitar cultivo/orina para foco infeccioso y diferir insulina hasta evaluar respuesta hídrica inicial.", "ir": "n2", "ok": True, "fb": "Correcto: la prioridad absoluta en el HHS puro hipotenso es restaurar la volemia lentamente."},
            {"t": "Aplicar bolo de 15 UI de insulina regular IV directo y pasar solo 250 mL de solución salina para no encharcarlo.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico: la insulina súbita sin volumen colapsa la presión arterial y desploma la osmolaridad."}
          ]
        },
        "e1": {
          "texto": "Quince minutos después del bolo de insulina sin suficiente hidratación, la PA cae a 74/42 mmHg y el paciente queda en estupor profundo.",
          "opciones": [
            {"t": "Corregir de inmediato: detener la insulina, pasar carga controlada de solución salina al 0.9 % (500–1,000 mL vigilando estertores) hasta recuperar PA > 90–100 mmHg.", "ir": "n2", "ok": False, "fb": "Suspender insulina y reponer volumen recupera la perfusión, aunque el episodio de hipotensión fue evitable."},
            {"t": "Administrar otro bolo de 10 UI de insulina IV porque la glucosa sigue arriba de 700 mg/dL.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Agravaría irreversiblemente el choque hipovolémico y el edema celular."}
          ]
        },
        "n2": {
          "texto": "Con 1.5 L de solución salina al 0.9 % en las primeras 2 horas y tratamiento antibiótico de pielonefritis, la PA sube a 112/66 mmHg, hay diuresis de 45 mL/h, K de control 3.7 mmol/L y glucosa 760 mg/dL (baja más lento). Osmolaridad 326 mOsm/kg.",
          "opciones": [
            {"t": "Iniciar infusión lenta de insulina regular IV a 0.05 UI/kg/h con KCl 20–30 mEq/L en soluciones y tromboprofilaxis farmacológica (ajustada a función renal).", "ir": "n3", "ok": True, "fb": "Correcto: perfusión estabilizada, K >= 3.5 mmol/L, insulina baja (0.05 UI/kg/h) y protección contra trombosis."},
            {"t": "Administrar dosis máxima de 0.2 UI/kg/h de insulina sin añadir potasio ni profilaxis antitrombótica.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Induce hipokalemia grave y caída osmótica peligrosa."}
          ]
        },
        "n3": {
          "texto": "Diez horas más tarde la glucosa llega a 265 mg/dL, osmolaridad efectiva 304 mOsm/kg (descenso aproximado 4 mOsm/kg/h) y el paciente ya obedece órdenes sencillas.",
          "opciones": [
            {"t": "Añadir solución glucosada al 5 % para sostener glucosa entre 200 y 250 mg/dL hasta alcanzar osmolaridad < 300 mOsm/kg y recuperación clínica completa, antes de traslapar a insulina SC.", "ir": "fin_ok", "ok": True, "fb": "Correcto: mantiene descenso osmótico controlado hasta consolidar la hidratación cerebral segura."},
            {"t": "Suspender de golpe hidratación e insulina en ese instante sin traslape.", "ir": "fin_mal", "ok": False, "fb": "Aún persiste osmolaridad > 300 mOsm/kg y riesgo de recaída hiperglucémica."}
          ]
        },
        "fin_ok": {"texto": "Recuperación progresiva del estado mental sin edema pulmonar ni trombosis. Enseñanza: en HHS la rehidratación precede a la insulina, el potasio >= 3.5 es obligatorio y la osmolaridad debe bajar de forma gradual (3–8 mOsm/kg/h).", "fin": True},
        "fin_mal": {"texto": "Colapso circulatorio, arritmia o edema cerebral osmótico. Enseñanza: hidratar antes de insulina, usar 0.05 UI/kg/h sin bolos y añadir tromboprofilaxis protege al adulto mayor.", "fin": True}
      }
    }
  },
  {
    "esquema": 1,
    "slug": "crisis-tiroidea-coma-mixedematoso",
    "titulo": "Tormenta tiroidea y coma mixedematoso",
    "anio": "R2",
    "minutos": 20,
    "estado": "borrador",
    "aprobado": None,
    "guias": [
      {"nombre": "American Thyroid Association (ATA): Guidelines for Diagnosis and Management of Hyperthyroidism and Other Causes of Thyrotoxicosis", "anio": 2016},
      {"nombre": "Japan Thyroid Association / Japan Endocrine Society Guideline for the Management of Thyroid Storm", "anio": 2016}
    ],
    "resumen": {
      "intro": "Las crisis tiroideas extremas representan dos caras opuestas de mortalidad alta si no se reconocen en urgencias: la tormenta tiroidea (descompensación hipermetabólica potencialmente fatal) y el coma mixedematoso (hipotiroidismo descompensado con hipotermia, hipoventilación e hiponatremia). Ambas exigen iniciar el tratamiento por sospecha clínica y soporte intensivo sin esperar el perfil tiroideo completo.",
      "secciones": [
        {
          "titulo": "Tormenta tiroidea: reconocimiento (Burch-Wartofsky) y orden estricto terapéutico",
          "puntos": [
            "Sospechar ante tirotoxicosis + fiebre alta, taquicardia desproporcionada (> 130–140 lpm o fibrilación auricular rápida), disfunción del SNC (agitación, delirium, psicosis o coma) o disfunción gastrointestinal/hepática (ictericia, vómito, diarrea). Puntaje de Burch-Wartofsky >= 45 apoya tormenta tiroidea (25–44 inminente).",
            "Regla de secuencia en las primeras horas: 1) Beta-bloqueador para frenar respuesta adrenérgica y conversión T4->T3 (propranolol 60–80 mg VO/SNG c/4–6 h o esmolol IV si hay falla cardíaca aguda); 2) Tionamida para bloquear síntesis nueva (propiltiouracilo 500–1,000 mg carga y 250 mg c/4 h —bloquea también T4->T3— o metimazol 20 mg c/4–6 h); 3) Esperar AL MENOS 1 HORA tras la tionamida antes de dar yodo (Lugol/yoduro de potasio) para evitar el efecto Jod-Basedow; 4) Hidrocortisona 100 mg IV c/8 h (300 mg carga luego 100 mg c/8 h).",
            "Evitar salicilatos (ácido acetilsalicílico) para la fiebre porque desplazan T4/T3 de la globulina fijadora y aumentan hormona libre; usar paracetamol y enfriamiento físico."
          ]
        },
        {
          "titulo": "Coma mixedematoso: triada clínica y sustitución urgente",
          "puntos": [
            "Triada cardinal: deterioro del estado mental (letargo, estupor o coma), hipotermia (< 35.5 °C) e hipoventilación hipercápnica con hiponatremia e hipoglucemia frecuentes, casi siempre en adultos mayores con desencadenante (infección, frío, sedantes, amiodarona o suspensión de levotiroxina).",
            "Secuencia vital inmediata: proteger vía aérea/ventilación si hipercapnia, calentamiento pasivo externo (mantas; evitar calentamiento activo rápido por vasodilatación e hipotensión), tomar muestra basal de TSH/T4L/cortisol y administrar HIDROCORTISONA 100 mg IV c/8 h ANTES o junto con levotiroxina (por posible insuficiencia suprarrenal autoinmune o relativa concomitante).",
            "Levotiroxina IV: carga inicial de 200 a 400 mcg IV lenta (dosis menor ~200 mcg en ancianos o cardiópatas para evitar isquemia o arritmias), seguida de 50–100 mcg IV/día hasta tolerar vía oral. (Disponibilidad de levotiroxina IV en unidad y pauta alternativa enteral POR PRECISAR)."
          ]
        }
      ],
      "tabla_rapida": {
        "titulo": "Secuencia de fármacos en tormenta tiroidea vs coma mixedematoso",
        "columnas": ["Urgencia", "Orden de administración", "Precaución crítica"],
        "filas": [
          ["Tormenta tiroidea", "1° Propranolol/esmolol + 2° PTU o metimazol + 3° (>1 h después) Lugol + 4° Hidrocortisona", "NUNCA dar yodo antes que tionamida (Jod-Basedow); evitar AAS"],
          ["Coma mixedematoso", "1° Vía aérea/calentamiento pasivo + 2° Hidrocortisona IV + 3° Levotiroxina IV 200–400 mcg", "NUNCA dar levotiroxina sin cobertura con hidrocortisona (crisis suprarrenal)"]
        ]
      },
      "perlas": [
        "En tormenta tiroidea la orden temporal del yodo es sagrada: primero bloqueas la fábrica (metimazol/PTU) y >= 60 minutos después aplicas el yodo para frenar la liberación.",
        "La ausencia de fiebre en un adulto mayor séptico con hipotiroidismo y bradicardia debe hacer pensar de inmediato en coma mixedematoso.",
        "Tanto la tormenta tiroidea como el coma mixedematoso requieren hidrocortisona empírica 100 mg IV c/8 h en la fase aguda."
      ],
      "banderas_rojas": [
        "Administración de Lugol o yodo antes de tionamida en tirotoxicosis (empeoramiento explosivo hormonal).",
        "Calentamiento activo agresivo con aire forzado caliente en coma mixedematoso hipotérmico (vasodilatación y colapso hemodinámico).",
        "Uso de propranolol en paciente asmático grave o en choque cardiogénico tirotóxico franco sin monitorización (preferir esmolol titulable con precaución o tratar falla de bomba)."
      ]
    },
    "novedades": [],
    "enlaces_assist": [
      {"etiqueta": "Abrir MI Assist", "href": "../mi/"}
    ],
    "tarjetas": [
      {"id": "t1", "f": "Puntaje de Burch-Wartofsky diagnóstico de tormenta tiroidea establecida", "r": ">= 45 puntos (25–44 sugiere tormenta inminente)."},
      {"id": "t2", "f": "Tiempo mínimo de espera tras metimazol/PTU antes de dar solución de Lugol o yoduro", "r": "Al menos 1 hora (60 minutos) para prevenir suministro de sustrato para nueva síntesis hormonal (efecto Jod-Basedow)."},
      {"id": "t3", "f": "¿Qué antipirético debe evitarse estrictamente en tormenta tiroidea y por qué?", "r": "Ácido acetilsalicílico (salicilatos), porque desplaza T4 y T3 de proteínas plasmáticas elevando la fracción libre circulante."},
      {"id": "t4", "f": "Ventaja adicional del propiltiouracilo frente al metimazol en la fase aguda de tormenta tiroidea", "r": "Inhibe además la conversión periférica de T4 a T3 (junto con el propranolol y la hidrocortisona)."},
      {"id": "t5", "f": "Dosis habitual de carga de hidrocortisona en tormenta tiroidea (ATA 2016)", "r": "300 mg IV de carga seguida de 100 mg IV cada 8 horas."},
      {"id": "t6", "f": "¿Qué hormona o esteroide debe aplicarse antes o con levotiroxina en coma mixedematoso?", "r": "Hidrocortisona 100 mg IV cada 8 horas por posible insuficiencia suprarrenal oculta (acelerar el metabolismo sin cortisol precipita crisis suprarrenal)."},
      {"id": "t7", "f": "Dosis de carga inicial recomendada de levotiroxina IV en coma mixedematoso (ATA)", "r": "200 a 400 mcg IV (ajustar hacia 200 mcg en ancianos o cardiopatía isquémica)."},
      {"id": "t8", "f": "Método recomendado de recalentamiento en coma mixedematoso", "r": "Recalentamiento pasivo con mantas y ambiente cálido; evitar calentamiento externo activo agresivo por riesgo de vasodilatación e hipotensión."},
      {"id": "t9", "f": "Trastorno electrolítico clásico del coma mixedematoso", "r": "Hiponatremia por deterioro de la excreción renal de agua libre (elevación inapropiada de vasopresina y menor perfusión renal)."},
      {"id": "t10", "f": "Precipitante clásico farmacológico tanto de hipertiroidismo como de hipotiroidismo grave", "r": "Amiodarona (y medios de contraste yodados o litio/suspensión súbita de fármacos antitiroideos)."},
      {"id": "t11", "f": "Ventaja del esmolol frente a propranolol en taquiarritmia por tormenta con reserva cardíaca limítrofe", "r": "Vida media ultracorta (~9 min) que permite titulación IV continua y suspensión rápida si aparece hipotensión."},
      {"id": "t12", "f": "Valor de la colestiramina como adyuvante en tormenta tiroidea refractaria", "r": "Fija hormonas tiroideas en el intestino interrumpiendo su circulación enterohepática (4 g VO c/6 h)."}
    ],
    "preguntas": [
      {
        "id": "p1",
        "caso": "Mujer de 32 años con enfermedad de Graves abandona metimazol hace 3 semanas e ingresa tras neumonía con T 39.8 °C, FC 152 lpm (FA rápida), agitación psicomotriz intensa y diarrea (Burch-Wartofsky 65).",
        "pregunta": "¿Cuál es la secuencia correcta de medicamentos en la primera hora?",
        "opciones": [
          {"t": "Aplicar solución de Lugol primero y esperar 2 horas antes de iniciar antitiroideos.", "ok": False, "e": "Dar yodo primero provee sustrato masivo para producir aún más hormona tiroidea (efecto Jod-Basedow)."},
          {"t": "Controlar frecuencia con propranolol/esmolol, iniciar PTU (o metimazol) e hidrocortisona IV, y administrar yodo (Lugol) AL MENOS 1 hora después de la tionamida.", "ok": True, "e": "Correcto: bloquea primero receptor beta y síntesis glandular, y 60 min después bloquea liberación con yodo."},
          {"t": "Dar ácido acetilsalicílico 1 g IV + yodo radiactivo urgente.", "ok": False, "e": "El AAS eleva hormona libre y el yodo radiactivo está contraindicado en tormenta aguda."},
          {"t": "Esperar resultados de TSH y T4 libre antes de dar cualquier fármaco.", "ok": False, "e": "La tormenta tiroidea es un diagnóstico clínico con alta mortalidad temprana."}
        ]
      },
      {
        "id": "p2",
        "caso": "En el caso anterior, la paciente persiste con fiebre de 39.6 °C.",
        "pregunta": "¿Qué antipirético está CONTRAINDICADO específicamente en tormenta tiroidea?",
        "opciones": [
          {"t": "Paracetamol.", "ok": False, "e": "Es el antipirético de primera línea en tormenta tiroidea."},
          {"t": "Ácido acetilsalicílico (salicilatos).", "ok": True, "e": "Correcto: los salicilatos desplazan la tiroxina de su proteína transportadora e incrementan T4 libre."},
          {"t": "Medios físicos con compresas frías o manta térmica fría.", "ok": False, "e": "Son seguros y recomendados (evitando escalofríos)."},
          {"t": "Metamizol en dosis vigilada.", "ok": False, "e": "No desplaza hormona tiroidea (el riesgo clásico descrito es específicamente de los salicilatos)."}
        ]
      },
      {
        "id": "p3",
        "caso": "Mujer de 78 años con antecedente de tiroidectomía sin adherencia a tratamiento llega en invierno con estupor, bradicardia de 42 lpm, temperatura 33.4 °C, PaCO2 62 mmHg y sodio sérico 122 mmol/L.",
        "pregunta": "¿Qué fármaco debe administrarse ANTES o simultáneamente con levotiroxina IV?",
        "opciones": [
          {"t": "Hidrocortisona 100 mg IV cada 8 horas.", "ok": True, "e": "Correcto: previene crisis suprarrenal aguda tras acelerar el metabolismo del cortisol por reemplazo tiroideo."},
          {"t": "Propranolol 40 mg por sonda.", "ok": False, "e": "Agrava fatalmente la bradicardia y choque en hipotiroidismo descompensado."},
          {"t": "Solución de Lugol 10 gotas.", "ok": False, "e": "El yodo no trata coma mixedematoso."},
          {"t": "Propiltiouracilo 500 mg.", "ok": False, "e": "Empeoraría el hipotiroidismo grave."}
        ]
      },
      {
        "id": "p4",
        "caso": "En la paciente de 78 años con coma mixedematoso y probable cardiopatía isquémica basal.",
        "pregunta": "¿Qué estrategia de recalentamiento y dosis de levotiroxina IV es más segura?",
        "opciones": [
          {"t": "Recalentamiento rápido con lámparas de calor + levotiroxina 1,000 mcg IV en bolo rápido.", "ok": False, "e": "El calor activo rápido provoca vasodilatación periférica y choque; dosis > 500 mcg desencadenan infarto o arritmias."},
          {"t": "Recalentamiento pasivo con mantas + hidrocortisona IV + levotiroxina 200 mcg IV lenta (extremo inferior del rango) bajo monitoreo cardíaco.", "ok": True, "e": "Correcto: protege hemodinamia y miocardio en adultos mayores frágiles."},
          {"t": "No dar hormona tiroidea durante la primera semana.", "ok": False, "e": "Sin reposición el coma mixedematoso tiene mortalidad > 50 %."},
          {"t": "Baño con agua caliente a 42 °C.", "ok": False, "e": "Desencadena colapso cardiovascular."}
        ]
      },
      {
        "id": "p5",
        "caso": "¿Cuál de los siguientes fármacos bloquea al mismo tiempo la síntesis tiroidea, la liberación hormonal (si es yodo no) o la conversión periférica T4->T3?",
        "pregunta": "Elige los tres agentes que inhiben conversión periférica T4 → T3 en tormenta tiroidea:",
        "opciones": [
          {"t": "Propiltiouracilo, propranolol y corticoides (hidrocortisona).", "ok": True, "e": "Correcto: los tres bloquean la desyodación periférica de T4 hacia T3 biológicamente más activa."},
          {"t": "Metimazol, paracetamol y amiodarona.", "ok": False, "e": "Metimazol inhibe síntesis glandular pero casi no conversión periférica; amiodarona es causa frecuente de disfunción."},
          {"t": "Lugol, digoxina y enoxaparina.", "ok": False, "e": "Ninguno actúa primariamente sobre desyodinasa periférica como los tres clásicos."},
          {"t": "Furosemida, levotiroxina y dopamina.", "ok": False, "e": "Incorrecto."}
        ]
      },
      {
        "id": "p6",
        "caso": "En el coma mixedematoso con hiponatremia grave (Na 119 mmol/L) y deterioro neurológico.",
        "pregunta": "¿Qué regla debe respetarse al corregir el sodio sérico?",
        "opciones": [
          {"t": "No elevar el sodio más de 6–8 mmol/L en 24 horas (restricción hídrica / salina hipertónica mínima solo si crisis convulsivas) además de reponer hormona e hidrocortisona.", "ok": True, "e": "Correcto: la corrección acelerada ocasiona mielinolisis pontina; el reemplazo hormonal corrige progresivamente la retención de agua."},
          {"t": "Subir 18 mmol/L en las primeras 12 horas con solución al 3 %.", "ok": False, "e": "Provoca desmielinización osmótica grave."},
          {"t": "Administrar solución glucosada al 5 % a libre demanda.", "ok": False, "e": "Empeora gravemente la hiponatremia dilucional."},
          {"t": "Restringir todo aporte de sodio IV aunque exista hipotensión.", "ok": False, "e": "En hipotensión prima mantener perfusión."}
        ]
      },
      {
        "id": "p7",
        "caso": "Paciente con tormenta tiroidea desarrolla insuficiencia cardíaca aguda de gasto bajo con fracción de eyección 25 % y FC 148 lpm.",
        "pregunta": "¿Por qué es delicado administrar un bolo alto de propranolol oral o IV sin vigilancia?",
        "opciones": [
          {"t": "Porque el bloqueo beta abrupto puede suprimir la taquicardia compensatoria y precipitar colapso cardiogénico; es preferible infusión titulable de esmolol con monitoreo estrecho.", "ok": True, "e": "Correcto: el esmolol permite ajuste minuto a minuto y reversión rápida."},
          {"t": "Porque el propranolol estimula receptores T3.", "ok": False, "e": "Bloquea receptores beta y conversión periférica."},
          {"t": "Porque solo funciona con TSH indetectable.", "ok": False, "e": "Actúa sobre receptores adrenérgicos independientemente del valor de TSH."},
          {"t": "Porque causa hipertermia maligna.", "ok": False, "e": "No induce hipertermia maligna."}
        ]
      },
      {
        "id": "p8",
        "caso": "Mujer con antecedente de enfermedad nodular tóxica ingresa por tormenta tiroidea leve-moderada sin fiebre muy alta; presenta ictericia colestásica y elevación de AST/ALT 5 veces lo normal.",
        "pregunta": "¿Qué consideración influye al elegir entre metimazol y propiltiouracilo para el tratamiento crónico posterior?",
        "opciones": [
          {"t": "El PTU conlleva riesgo conocido de hepatotoxicidad grave fulminante, por lo que tras superar la fase aguda suele preferirse metimazol o terapia definitiva si la función hepática lo permite (valorar toxicidad hepática de ambos).", "ok": True, "e": "Correcto: la FDA emitió alerta sobre falla hepática por PTU (salvo 1.er trimestre de embarazo o tormenta muy aguda)."},
          {"t": "El PTU protege el hígado frente a colestasis tirotóxica.", "ok": False, "e": "Al contrario, es más hepatotóxico."},
          {"t": "Ninguna tionamida tiene efectos hepáticos ni agranulocitosis.", "ok": False, "e": "Ambas pueden causar hepatotoxicidad y agranulocitosis; vigilar biometría y PFH ante fiebre/odinofagia."},
          {"t": "Cambiar inmediatamente a levotiroxina.", "ok": False, "e": "Contraindicada en hipertiroidismo no bloqueado."}
        ]
      }
    ],
    "caso": {
      "titulo": "Secuencia urgente ante tormenta tiroidea desencadenada por infección",
      "inicio": "n1",
      "nodos": {
        "n1": {
          "texto": "Mujer de 29 años con enfermedad de Graves sin apego terapéutico llega a urgencias con T 39.7 °C, FC 156 lpm en fibrilación auricular rápida, PA 108/64 mmHg, agitación marcada y vómito repetido tras cuadro respiratorio agudo. Puntaje de Burch-Wartofsky 60.",
          "opciones": [
            {"t": "Tomar muestras para TSH/T4L/cultivos, iniciar paracetamol + medios físicos, propranolol (o esmolol si disfunción ventricular), propiltiouracilo (o metimazol) e hidrocortisona 100 mg IV c/8 h, programando solución de Lugol al cumplirse 1 hora tras la tionamida.", "ir": "n2", "ok": True, "fb": "Correcto: sigue el orden terapéutico preciso sin esperar reporte de laboratorio ni provocar efecto Jod-Basedow."},
            {"t": "Administrar solución de Lugol de inmediato en el minuto 5 junto con ácido acetilsalicílico 1 g IV para la fiebre.", "ir": "e1", "ok": False, "error_critico": True, "fb": "Error crítico doble: el yodo previo a tionamida alimenta mayor síntesis hormonal y el AAS libera más T4/T3 no unida."}
          ]
        },
        "e1": {
          "texto": "Una hora después la frecuencia sube a 172 lpm con deterioro del estado de alerta e hipertensión lábil por mayor liberación y fracción libre de hormonas tiroideas.",
          "opciones": [
            {"t": "Corregir de inmediato: administrar PTU/metimazol en carga urgente, betabloqueador IV titulable (esmolol) + hidrocortisona 100 mg IV y cambiar antipirético a paracetamol.", "ir": "n2", "ok": False, "fb": "El bloqueo de síntesis y receptores frena la cascada, sin contar acierto por el error inicial."},
            {"t": "Repetir otra carga de Lugol sin betabloqueador ni tionamida.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Agravará de manera letal la tirotoxicosis."}
          ]
        },
        "n2": {
          "texto": "Con el bloqueo adrenérgico, la tionamida, el corticoide y la cobertura antibiótica del foco neumónico, al cumplirse 60 minutos desde la primera dosis antitiroidea toca administrar el bloqueo de liberación glandular.",
          "opciones": [
            {"t": "Administrar solución de Lugol (o yoduro de potasio) ahora que la síntesis tiroidea ya está inhibida por la tionamida.", "ir": "n3", "ok": True, "fb": "Correcto: 1 hora tras la tionamida el yodo ejerce efecto Wolff-Chaikoff y detiene rápidamente la liberación glandular."},
            {"t": "Aplicar carga de levotiroxina IV para estabilizar la retroalimentación hipofisaria.", "ir": "fin_mal", "ok": False, "error_critico": True, "fb": "Dar hormona tiroidea en tormenta tiroidea empeora la toxicidad letalmente."}
          ]
        },
        "n3": {
          "texto": "A las 36 horas la paciente baja a T 37.2 °C, FC 94 lpm en ritmo sinusal y recupera orientación completa.",
          "opciones": [
            {"t": "Suspender gradualmente yodo/hidrocortisona una vez superada la tormenta, mantener tionamida oral (valorar transición a metimazol si se usó PTU y función hepática normal) y referir a endocrinología para tratamiento definitivo.", "ir": "fin_ok", "ok": True, "fb": "Correcto: evita recaída y planifica solución definitiva (yodo radiactivo diferido o cirugía eutiroidea)."},
            {"t": "Suspender metimazol y propranolol el mismo día del alta sin seguimiento endocrinológico.", "ir": "fin_mal", "ok": False, "fb": "Condiciona recurrencia rápida de tormenta tiroidea."}
          ]
        },
        "fin_ok": {"texto": "Control exitoso de tormenta tiroidea sin falla orgánica. Enseñanza: recordar siempre la secuencia beta-bloqueador -> tionamida -> (1 h después) yodo -> hidrocortisona, y nunca usar salicilatos.", "fin": True},
        "fin_mal": {"texto": "Arritmia ventricular maligna o choque cardiogénico refractario. Enseñanza: nunca dar yodo antes de bloquear la síntesis con tionamida ni diferir el manejo por esperar el perfil tiroideo.", "fin": True}
      }
    }
  }
]
