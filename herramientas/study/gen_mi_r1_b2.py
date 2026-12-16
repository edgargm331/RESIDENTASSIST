"""Generador de Medicina Interna R1 Bloque 2: Cardiología Básica y Urgencias Cardiovasculares.
Produce apps/study/galeria/mi-r1-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote mi-r1-b2 en mi.json (1,850-2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r1-b2-svg-hipertension",
        "Hipertensión arterial sistémica y algoritmo de crisis hipertensivas",
        "Diagnóstico con MAPA/AMPA · Primera línea combinada · Urgencia vs emergencia hipertensiva",
        [
            ("1. Diagnóstico", "Consultorio >=140/90 (ESC/GPC) o >=130/80 (ACC/AHA) · Confirmar con MAPA 24 h (>=130/80) o AMPA (>=135/85)", "Técnica correcta: reposo 5 min, sin cafeína/tabaco 30 min, brazo a nivel del corazón y manguito adecuado; descartar bata blanca y HTA enmascarada."),
            ("2. Primera Línea", "Combinación fija inicial: IECA o ARA-II + calcioantagonista DHP o tiazida-like (clortalidona/indapamida)", "Paso 2: triple terapia (IECA/ARA-II + BCC + tiazida). Paso 3 (HTA resistente): añadir espironolactona. NUNCA combinar IECA + ARA-II."),
            ("3. Urgencia HTA", "PA >=180/120 mmHg SIN daño agudo a órgano blanco · Reposo 30 min y ajuste de terapia ORAL progresiva", "Reducir la PA gradualmente en 24–48 h sin hospitalizar de rutina. ESTRICTAMENTE PROHIBIDO nifedipino sublingual por isquemia brusca."),
            ("4. Emergencia HTA", "Daño agudo (EVC, disección aórtica, EAP, SCA, preeclampsia): UCI + fármacos IV titulables (labetalol, nicardipino)", "Meta general: bajar PAM <=25 % en 1.ª h. Excepción crítica: disección aórtica -> betabloqueo IV primero (FC <60) y PAS <120 mmHg en 20 min."),
        ],
        nota="No trates un número aislado en urgencias: busca SIEMPRE daño agudo a órgano blanco antes de decidir vía oral vs infusión IV titulable.",
    )
    write_clinical_svg(
        "mi-r1-b2-svg-sca",
        "Síndrome coronario agudo (SCA): ECG <10 min, hs-cTn 0/1 h y reperfusión",
        "Equivalentes de IAMCEST · Antitrombóticos iniciales · ICP primaria vs fibrinólisis",
        [
            ("1. ECG <10 min", "IAMCEST típico + equivalentes OMI: de Winter, Wellens A/B, Sgarbossa modificado en BRIHH, posterior V7-V9, aVR", "Repite ECG cada 15–30 min si el dolor continúa. Solicita V3R–V4R en infarto inferior para descartar infarto de ventrículo derecho."),
            ("2. hs-cTn y Riesgo", "Algoritmo ESC 0/1 h con troponina de alta sensibilidad (rule-out / observar / rule-in) · GRACE y TIMI", "SCASEST muy alto riesgo (choque, dolor refractario, arritmias malignas): ICP <2 h. Alto riesgo (GRACE >140, cambios ST): ICP <24 h."),
            ("3. Manejo Inicial", "AAS 300 mg masticado + inhibidor P2Y12 + anticoagulación parenteral + estatina alta intensidad (atorvastatina 80 mg)", "O2 solo si SatO2 <90 %. Nitroglicerina contraindicada en IAM de VD, PAS <90 mmHg o uso reciente de inhibidores PDE-5 (24–48 h)."),
            ("4. Reperfusión", "IAMCEST: ICP primaria si PCM-guía <=120 min (puerta-balón <=60–90 min). Si traslado >120 min: fibrinólisis <30 min", "Tras fibrinólisis (tenecteplasa/alteplasa), estrategia farmacoinvasiva obligatoria: ICP de rescate inmediata si falla o angiografía 2–24 h."),
        ],
        nota="El tiempo es miocardio: ante dolor torácico sugestivo, el ECG de 12 derivaciones debe realizarse e interpretarse en menos de 10 minutos.",
    )
    write_clinical_svg(
        "mi-r1-b2-svg-ic",
        "Insuficiencia cardiaca aguda y crónica: perfiles de Stevenson y 4 pilares",
        "Clasificación FEVI · Descongestión guiada por sodio urinario · Terapia cuádruple ICFEr",
        [
            ("1. FEVI y BNP", "ICFEr <=40 % · ICFEml 41–49 % · ICFEp >=50 % · ICFE mejorada (no suspender terapia fundacional)", "BNP <100 o NT-proBNP <300 pg/mL descartan IC aguda. La obesidad reduce falsamente el BNP; la ERC, FA y edad avanzada lo elevan."),
            ("2. Stevenson", "Caliente-húmedo (más común): diurético IV + vasodilatador · Frío-húmedo (bajo gasto): inotrópico/vasopresor", "Identifica SIEMPRE el precipitante agudo (CHAMPIT: SCA, emergencia HTA, arritmia, causa mecánica, TEP, infección, taponamiento)."),
            ("3. Descongestión", "Furosemida IV >=1–2x dosis oral previa · Evaluar Na urinario a 2 h (<50–70 mEq/L) y diuresis a 6 h (<100–150 mL/h)", "Si respuesta insuficiente: doblar furosemida y sumar tiazida o acetazolamida (ADVOR). En EAP hipertensivo: VMNI (CPAP/BiPAP) + nitroglicerina."),
            ("4. Cuatro Pilares", "ICFEr: 1) ARNI (lavado 36 h tras IECA) o IECA · 2) Betabloqueador · 3) ARM · 4) iSGLT2 (también Clase I en ICFEp)", "Iniciar y titular tempranamente antes del alta (STRONG-HF) mejora sobrevida y reduce rehospitalizaciones; vigilar K+, TFG y PA."),
        ],
        nota="No suspendas betabloqueadores crónicos ante una descompensación leve caliente-húmeda; redúcelos o suspéndelos solo en choque o EAP refractario.",
    )
    write_clinical_svg(
        "mi-r1-b2-svg-arritmias",
        "Arritmias frecuentes en piso y urgencias: FA, TSV y bradiarritmias",
        "Evaluación hemodinámica · Regla de 48 h y anticoagulación · Valsalva/adenosina · Bloqueos AV",
        [
            ("1. Inestabilidad", "Hipotensión, choque, dolor isquémico, EAP o alteración mental -> cardioversión eléctrica sincronizada inmediata", "En bradicardia inestable: atropina 1 mg IV c/3–5 min (máx. 3 mg); si falla, marcapasos transcutáneo o infusión de dopamina/adrenalina."),
            ("2. FA Frec./Ritmo", "Meta frecuencia <110 lpm: BB o diltiazem/verapamilo (si FEVI >40 %); BB/digoxina si FEVI <=40 % (evitar BCC no-DHP)", "Cardioversión segura si <48 h (o >=3 sem anticoagulado); si >=48 h o incierto -> ETE previo. Anticoagular mínimo 4 sem post-cardioversión."),
            ("3. FA Anticoag.", "CHA2DS2-VASc / CHA2DS2-VA (>=2 Clase I) · HAS-BLED (>=3 corrige factores, NO prohíbe anticoagular)", "ACODs primera línea en FA no valvular. Warfarina OBLIGATORIA (ACOD contraindicado) en estenosis mitral moderada-grave o válvula mecánica."),
            ("4. TSV / WPW / BAV", "TSV estable: Valsalva modificada (REVERT) -> adenosina 6 mg y 12 mg IV rápidos con flush salino", "FA preexcitada (WPW, QRS ancho irregular): PROHIBIDOS bloqueadores AV (adenosina/diltiazem/BB/digoxina). Mobitz II y BAV 3.° -> marcapasos."),
        ],
        nota="Ante cualquier taquicardia de QRS ancho irregular (FA con WPW), evita frenar el nodo AV: prefiere cardioversión sincronizada o procainamida IV.",
    )
    write_clinical_svg(
        "mi-r1-b2-svg-tep",
        "Tromboembolia pulmonar (TEP) y TVP: pretest, estratificación ESC y manejo",
        "Wells/Ginebra/PERC · Dímero D ajustado por edad · Riesgo ESC · Anticoagulación y trombólisis",
        [
            ("1. Pretest / D-D", "Wells TEP (<=4 improbable, >4 probable) o Ginebra · PERC solo en riesgo bajo (<15 %) para omitir dímero D", "En probabilidad baja/intermedia: dímero D negativo descarta TEP. En >50 años usar umbral ajustado: edad x 10 ng/mL (FEU)."),
            ("2. Imagen", "Probabilidad alta o dímero D positivo -> Angio-TC pulmonar (CTPA) · USG Doppler venoso con compresión en TVP", "En inestable no trasladable: ETT a la cabecera buscando disfunción aguda del VD (McConnell, 60/60, septo en D) para decidir reperfusión."),
            ("3. Riesgo ESC", "Alto: inestabilidad hemodinámica · Intermedio-alto: sPESI >=1 + disfunción VD + troponina alta · Bajo: sPESI 0", "Intermedio-alto requiere vigilancia estrecha (UCI/monitor) por riesgo de deterioro y trombólisis de rescate, sin trombólisis primaria de rutina."),
            ("4. Terapia", "Estables: ACODs (apixabán/rivaroxabán directos; dabigatrán/edoxabán tras 5 d HBPM) · Alto riesgo/ERC grave: HNF IV", "Alto riesgo: alteplasa 100 mg IV en 2 h (evitar sobrecarga de volumen; norepinefrina de soporte). Filtro VCI solo si anticoagulación contraindicada."),
        ],
        nota="Nunca pidas dímero D en pacientes con alta probabilidad clínica de TEP ni retrases la anticoagulación empírica mientras esperas la angio-TC.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Hipertensión arterial sistémica y crisis hipertensivas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b2-hipertension-crisis",
            "titulo": "Hipertensión arterial sistémica y crisis hipertensivas",
            "anio": "R1",
            "bloque": 2,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Algoritmo de diagnóstico ambulatorio, terapia combinada inicial y diferenciación entre urgencia y emergencia hipertensiva",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 58 años llega a urgencias con presión arterial de 210/118 mmHg, cefalea occipital leve, sin déficit neurológico, sin dolor torácico, con electrocardiograma normal y creatinina basal sin cambios; un interno sugiere administrar 10 mg de nifedipino sublingual: ¿se trata de una urgencia o de una emergencia hipertensiva, por qué esa indicación es peligrosa y cuál es la conducta correcta?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La hipertensión arterial sistémica (HAS) es el principal factor de riesgo modificable de mortalidad cardiovascular y enfermedad vascular cerebral en México. Para el R1 de Medicina Interna, dominarla exige dos competencias clave: el diagnóstico ambulatorio riguroso con terapia combinada de primera línea, y la diferenciación inmediata en urgencias entre urgencia hipertensiva (sin daño agudo a órgano blanco) y emergencia hipertensiva real con compromiso orgánico potencialmente letal.",
                "secciones": [
                    {
                        "titulo": "1. Diagnóstico correcto, técnica de medición y confirmación con MAPA o AMPA",
                        "rotulos": [
                            "Técnica estandarizada en consultorio",
                            "Umbrales ESC 2024, ACC/AHA y GPC",
                            "Confirmación mediante MAPA de 24 horas",
                            "Monitoreo domiciliario estructurado (AMPA)",
                            "Fenotipos bata blanca y enmascarada",
                        ],
                        "puntos": [
                            "La medición en consultorio exige reposo silencioso de cinco minutos, vejiga vacía, sin cafeína, tabaco ni ejercicio en los treinta minutos previos, espalda apoyada, pies en el piso sin cruzar y brazo a nivel del corazón con manguito adecuado (cámara que cubra al menos ochenta por ciento de la circunferencia braquial); se promedian dos a tres lecturas separadas por uno a dos minutos.",
                            "Los umbrales diagnósticos en consultorio difieren entre guías: ACC/AHA define hipertensión desde 130/80 mmHg (estadio 1: 130–139/80–89; estadio 2: >=140/90 mmHg), mientras que ESC 2024 y la GPC de México mantienen el diagnóstico en cifras sostenidas >=140/90 mmHg, incorporando ESC 2024 la categoría de presión arterial elevada (120–139/70–89 mmHg) para intervención temprana según riesgo global.",
                            "Salvo cifras >=180/110 mmHg o daño orgánico evidente, el diagnóstico debe confirmarse fuera del consultorio. El MAPA de veinticuatro horas define hipertensión con promedio de 24 h >=130/80 mmHg, diurno >=135/85 mmHg o nocturno >=120/70 mmHg, e identifica el patrón circadiano nocturno (dipper normal de 10–20 % frente a non-dipper o riser de mayor riesgo vascular).",
                            "Como alternativa accesible al MAPA, el AMPA con equipo oscilométrico braquial validado registra dos tomas matutinas (previas a fármacos) y dos nocturnas durante tres a siete días, descartando el primer día y confirmando hipertensión con promedio >=135/85 mmHg.",
                            "Combinar consultorio con MAPA o AMPA separa dos fenotipos críticos: la hipertensión de bata blanca (alta en consultorio y normal en casa, manejada con estilo de vida y vigilancia) y la hipertensión enmascarada (normal en consultorio y alta en casa o de noche, frecuente en diabetes, obesidad o apnea del sueño, que exige farmacoterapia).",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-hipertension.svg",
                            "Algoritmo integral de diagnóstico con MAPA/AMPA, terapia combinada de primera línea y manejo diferencial de crisis hipertensivas.",
                        ),
                    },
                    {
                        "titulo": "2. Evaluación inicial, daño a órgano blanco y sospecha de hipertensión secundaria",
                        "rotulos": [
                            "Estudios basales obligatorios",
                            "Tamizaje de daño subclínico a órgano blanco",
                            "Estratificación del riesgo cardiovascular global",
                            "Claves clínicas de hipertensión secundaria",
                            "Abordaje dirigido de causas secundarias frecuentes",
                        ],
                        "puntos": [
                            "Todo adulto recién diagnosticado requiere un panel basal sobrio y dirigido para estratificar riesgo, detectar daño subclínico y establecer parámetros de seguridad antes de prescribir antihipertensivos: biometría hemática, química sanguínea con creatinina y TFG estimada (CKD-EPI), sodio y potasio séricos, glucosa en ayuno y HbA1c, perfil lipídico completo, examen general de orina con relación albúmina/creatinina urinaria (RAC) y electrocardiograma de doce derivaciones.",
                            "Detectar daño a órgano blanco mediado por hipertensión (hipertrofia ventricular izquierda por criterios de Sokolow-Lyon o Cornell en ECG o en ecocardiograma, albuminuria persistente >=30 mg/g, caída de TFG <60 mL/min/1.73 m2, retinopatía hipertensiva avanzada o índice tobillo-brazo <0.90) reclasifica inmediatamente al paciente a riesgo alto y exige inicio farmacológico sin demora.",
                            "En pacientes con presión arterial elevada (120–139/70–89 mmHg en ESC 2024) o hipertensión grado 1 sin enfermedad cardiovascular establecida, el cálculo formal del riesgo cardiovascular a diez años (SCORE2/SCORE2-OP, PREVENT o Globorisk en población mexicana) define si se prueban cambios de estilo de vida por tres meses o se inicia tratamiento farmacológico inmediato ante riesgo alto, diabetes o enfermedad renal crónica.",
                            "Aunque el noventa por ciento corresponde a hipertensión primaria esencial, sospecha causa secundaria ante inicio antes de los 30–40 años sin obesidad ni antecedentes familiares, hipertensión resistente verdadera a tres fármacos incluida una tiazida, deterioro súbito de una presión previamente controlada, emergencias recurrentes, hipokalemia espontánea o elevación de creatinina >30 % tras iniciar un IECA o ARA-II.",
                            "El tamizaje es siempre dirigido por la clínica: relación aldosterona/renina plasmática en hipokalemia o HTA resistente (hiperaldosteronismo primario); polisomnografía en obesidad, ronquido y patrón non-dipper (apnea obstructiva del sueño); Doppler o angio-TC renal en sospecha de estenosis arterial renal aterosclerótica o displasia fibromuscular; metanefrinas fraccionadas ante paroxismos adrenérgicos (feocromocitoma); y suspensión de fármacos presores como AINEs, corticosteroides, anticonceptivos con estrógenos y descongestionantes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 34 años sin sobrepeso con PA de 168/104 mmHg pese a losartán, amlodipino e hidroclorotiazida en dosis plenas; su potasio sérico es de 3.0 mEq/L sin pérdidas digestivas. ¿Cuál es la causa secundaria más probable y el tamizaje inicial?",
                            "respuesta": "Hiperaldosteronismo primario. El estudio de tamizaje inicial es la relación aldosterona plasmática / actividad o concentración de renina plasmática (ARR) matutina tras corregir la hipokalemia y ajustar fármacos interferentes si es clínicamente seguro.",
                        },
                        "figura": fig_png(
                            "mi-r1-nb3-b2-ic-remodelado.png",
                            "Remodelado ventricular izquierdo e hipertrofia concéntrica por sobrecarga crónica de presión: marcador clásico de daño a órgano blanco hipertensivo.",
                        ),
                    },
                    {
                        "titulo": "3. Metas terapéuticas actualizadas y modificaciones del estilo de vida",
                        "rotulos": [
                            "Intervenciones no farmacológicas clave",
                            "Metas de presión arterial ESC 2024",
                            "Metas ACC/AHA y GPC de México",
                            "Principio ALARA en adultos mayores y fragilidad",
                            "Vigilancia de hipotensión ortostática y diastólica",
                        ],
                        "puntos": [
                            "El estilo de vida constituye la base y potencia todo esquema antihipertensivo: restricción de sodio menor a 2 gramos diarios (<5 g de sal), patrón alimentario DASH o mediterráneo rico en potasio (salvo ERC avanzada o hiperkalemia), ejercicio aeróbico >=150 minutos semanales combinado con fuerza, pérdida ponderal sostenible, limitación o abstinencia de alcohol y suspensión definitiva del tabaco.",
                            "La guía ESC 2024 unificó las metas para la mayoría de los adultos tratados en una PAS de 120 a 129 mmHg y PAD de 70 a 79 mmHg siempre que sea bien tolerada, reflejando la reducción significativa de infarto, EVC y mortalidad demostrada en ensayos como SPRINT y STEP.",
                            "La guía ACC/AHA propone una meta general <130/80 mmHg para adultos con hipertensión confirmada, mientras que la GPC de México plantea lograr primero <140/90 mmHg en población general y descender a <130/80 mmHg en pacientes con diabetes mellitus, enfermedad renal crónica con albuminuria o alto riesgo cardiovascular si no presentan efectos adversos.",
                            "En adultos mayores de ochenta y cinco años, pacientes con fragilidad moderada a grave o expectativa de vida limitada, la guía ESC 2024 aplica el principio ALARA (tan baja como sea razonablemente alcanzable), aceptando una meta prudente <140/90 mmHg sin forzar descensos que provoquen mareo, caídas o síncope.",
                            "En cada visita de seguimiento de adultos mayores y diabéticos resulta indispensable medir la presión arterial sentado y tras uno y tres minutos en bipedestación para detectar hipotensión ortostática, evitando además reducir la presión diastólica por debajo de 60 a 65 mmHg en pacientes con cardiopatía isquémica obstructiva significativa.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-hipertension.svg",
                            "Comparación operativa de metas terapéuticas (ESC 2024, ACC/AHA y GPC México) y adaptación en pacientes frágiles.",
                        ),
                    },
                    {
                        "titulo": "4. Farmacoterapia de primera línea, combinaciones fijas e hipertensión resistente",
                        "rotulos": [
                            "Cuatro clases farmacológicas de primera línea",
                            "Terapia dual inicial en combinación fija",
                            "Prohibición absoluta de doble bloqueo SRAA",
                            "Triple terapia e hipertensión resistente",
                            "Selección dirigida por comorbilidades",
                        ],
                        "puntos": [
                            "Las cuatro clases de primera línea son IECA (enalapril, ramipril, lisinopril), ARA-II (losartán, telmisartán, valsartán), calcioantagonistas dihidropiridínicos (amlodipino o nifedipino de liberación prolongada) y diuréticos tiazídicos o tiazida-like, prefiriendo clortalidona o indapamida sobre hidroclorotiazida por mayor vida media y evidencia cardiovascular.",
                            "La estrategia recomendada en la mayoría de los pacientes es iniciar con terapia dual en combinación fija en una sola tableta (IECA o ARA-II más calcioantagonista DHP o tiazida-like), logrando control más rápido y mejor adherencia; la monoterapia se reserva para pacientes frágiles, >=85 años o HTA grado 1 de bajo riesgo.",
                            "Está prohibido combinar IECA + ARA-II (o aliskireno): el doble bloqueo del sistema renina-angiotensina no reduce eventos cardiovasculares e incrementa significativamente hiperkalemia, lesión renal aguda e hipotensión; además ambos son estrictamente teratogénicos en el embarazo.",
                            "Si no se alcanza meta tras 4 a 8 semanas se escala a triple terapia fija (IECA/ARA-II + BCC + tiazida). Ante hipertensión resistente (>140/90 mmHg pese a tres fármacos en dosis plenas), primero descarta pseudorresistencia y falta de adherencia con MAPA, y agrega espironolactona (25–50 mg/d) como cuarta línea demostrada en PATHWAY-2.",
                            "Los betabloqueadores se reservan para indicaciones específicas (cardiopatía isquémica, ICFEr, control de frecuencia en FA o mujeres con deseo de embarazo con labetalol); en diabetes o albuminuria prioriza siempre IECA o ARA-II.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-coronario.png",
                            "La elección del régimen antihipertensivo protege el árbol coronario y se adapta a la coexistencia de cardiopatía isquémica o diabetes.",
                        ),
                    },
                    {
                        "titulo": "5. Urgencia hipertensiva vs emergencia hipertensiva: diferenciación clínica crítica",
                        "rotulos": [
                            "Criterio definitorio: daño agudo a órgano blanco",
                            "Rastreo sistemático de cinco territorios diana",
                            "Manejo ambulatorio gradual de la urgencia",
                            "Prohibición absoluta del nifedipino sublingual",
                        ],
                        "puntos": [
                            "La diferencia entre urgencia y emergencia hipertensiva NO depende de un valor aislado, sino del daño agudo a órgano blanco ante cifras gravemente elevadas (>=180/120 mmHg, o menores en embarazo o disección aórtica): en la urgencia hipertensiva no existe daño orgánico agudo; en la emergencia existe lesión aguda de cerebro, corazón, aorta, riñón, retina o unidad fetoplacentaria.",
                            "En urgencias explora cinco territorios diana en menos de diez minutos: sistema nervioso central (déficit focal, confusión, convulsiones), corazón (dolor anginoso, disnea, estertores), aorta (dolor desgarrador interescapular, asimetría de pulsos o PA >20 mmHg entre brazos), riñón (oliguria, elevación aguda de creatinina) y retina (hemorragias, exudados o papiledema), confirmando con ECG, creatinina y examen de orina.",
                            "En urgencia hipertensiva sin daño orgánico NO hospitalices ni administres antihipertensivos intravenosos: coloca al paciente en reposo treinta minutos en ambiente tranquilo, corrige detonantes (omisión de fármacos, dolor, ansiedad o AINEs) y reinicia o ajusta terapia ORAL progresivamente para descender la presión en veinticuatro a cuarenta y ocho horas, egresando con cita en tres a siete días.",
                            "Está ESTRICTAMENTE PROHIBIDO administrar nifedipino sublingual en crisis hipertensivas: su absorción errática provoca caídas bruscas e impredecibles de la perfusión que rebasan la autorregulación cerebral y coronaria, precipitando EVC isquémico, infarto de miocardio, amaurosis y lesión renal aguda.",
                        ],
                        "ejercicio": {
                            "pregunta": "Paciente de 63 años que suspendió amlodipino hace 10 días llega a urgencias asintomático con PA de 196/112 mmHg. Exploración neurológica, cardiopulmonar, fondo de ojo, ECG y creatinina normales. ¿Cuál es el manejo correcto?",
                            "respuesta": "Urgencia hipertensiva sin daño a órgano blanco. Tras 30 minutos de reposo se reinstala y ajusta su esquema antihipertensivo oral buscando descenso gradual en 24–48 horas, se prohíben nifedipino sublingual y fármacos IV, y egresa con seguimiento en 3–7 días.",
                        },
                        "figura": fig_svg(
                            "mi-r1-b2-svg-hipertension.svg",
                            "Diferenciación operativa en urgencias: evaluación de órganos diana, manejo oral gradual en urgencia y contraindicación de nifedipino sublingual.",
                        ),
                    },
                    {
                        "titulo": "6. Manejo de emergencias hipertensivas: metas de descenso por escenario y fármacos IV",
                        "rotulos": [
                            "Principios de UCI y fármacos IV titulables",
                            "Regla general: máximo 25 % en la primera hora",
                            "Excepción crítica: disección aórtica aguda",
                            "Edema agudo pulmonar, SCA y preeclampsia severa",
                            "Metas específicas en EVC isquémico y hemorrágico",
                        ],
                        "puntos": [
                            "Toda emergencia hipertensiva requiere ingreso a UCI o choque con monitor continuo (idealmente línea arterial) y fármacos IV de vida media corta y titulación fina: labetalol, nicardipino, clevidipino, esmolol o nitroglicerina. El nitroprusiato se evita por toxicidad por cianuro/tiocianato y elevación de presión intracraneal.",
                            "La regla general (encefalopatía hipertensiva, HTA maligna con microangiopatía o lesión renal aguda) es reducir la presión arterial media en <=25 % durante la primera hora, continuar hacia ~160/100 mmHg en las siguientes dos a seis horas si está estable y normalizar gradualmente en veinticuatro a cuarenta y ocho horas.",
                            "La excepción más urgente es la disección aórtica aguda: para frenar la fuerza de cizallamiento (dP/dt) se administra PRIMERO un betabloqueador IV (esmolol o labetalol) buscando FC <60 lpm, y luego un vasodilatador (nicardipino) si falta para alcanzar PAS <120 mmHg en los primeros veinte minutos; nunca vasodilates antes de bloquear la frecuencia cardiaca.",
                            "En edema agudo pulmonar hipertensivo o SCA la meta es PAS <140 mmHg inmediata con nitroglicerina IV (sumando furosemida y VMNI en EAP; evitando betabloqueo IV en congestión activa). En preeclampsia severa o eclampsia (>=160/110 mmHg) se baja a <160/105 mmHg con labetalol IV, hidralazina IV o nifedipino VO de liberación inmediata (no sublingual) más sulfato de magnesio IV, evitando IECA, ARA-II y nitroprusiato.",
                            "En EVC isquémico sin trombólisis solo se trata si PA >=220/120 mmHg (bajando 15 % en 24 h); en candidatos a trombólisis IV se mantiene <185/110 mmHg antes del bolo y <180/105 mmHg por 24 horas. En hemorragia intracerebral aguda se busca PAS ~140 mmHg (130–150) evitando caídas bruscas >60 mmHg.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-ic-remodelado.png",
                            "Emergencias hipertensivas con compromiso agudo cardiopulmonar y vascular: metas de descenso diferenciadas por órgano diana.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Metas de presión arterial y fármacos IV en emergencias hipertensivas",
                    "columnas": ["Escenario clínico", "Meta de PA y tiempo", "Fármacos IV de elección", "Qué evitar"],
                    "filas": [
                        ["Disección aórtica aguda", "FC <60 lpm y PAS <120 mmHg en 20 min", "Esmolol o labetalol primero; luego nicardipino", "Vasodilatador antes del betabloqueador"],
                        ["Edema agudo pulmonar / SCA", "PAS <140 mmHg inmediata", "Nitroglicerina IV (+ furosemida/VMNI en EAP)", "Betabloqueador IV en EAP activo; hidralazina"],
                        ["Encefalopatía / HTA maligna", "Bajar PAM <=25 % en 1.ª h", "Labetalol o nicardipino IV", "Descensos bruscos >25–30 % en 1.ª h"],
                        ["EVC isquémico (sin rtPA / con rtPA)", "Tratar si >=220/120 / <185/110 pre-rtPA", "Labetalol o nicardipino IV", "Nitroprusiato; bajar PA <180 si no va a rtPA"],
                        ["Preeclampsia severa / eclampsia", "<160/105 mmHg + MgSO4 IV", "Labetalol IV, hidralazina IV o nifedipino VO", "IECA, ARA-II, nitroprusiato, nifedipino SL"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar nifedipino sublingual en una urgencia hipertensiva: produce hipotensión impredecible e isquemia cerebral, coronaria o retiniana grave.",
                    "Iniciar un vasodilatador intravenoso antes de bloquear la frecuencia cardiaca en una disección aórtica aguda: la taquicardia refleja aumenta la fuerza de cizallamiento y propaga la disección.",
                    "Combinar un IECA con un ARA-II en el mismo paciente: aumenta lesión renal aguda, hiperkalemia e hipotensión sin beneficio cardiovascular.",
                    "Reducir agresivamente la presión arterial en un paciente con EVC isquémico agudo fuera de protocolo de trombólisis (con PA <220/120 mmHg): destruye la zona de penumbra isquémica.",
                ],
                "perlas": [
                    "La diferencia entre urgencia y emergencia hipertensiva la define el daño agudo a órgano blanco, nunca un valor aislado en el monitor.",
                    "Confirma siempre el diagnóstico ambulatorio de HAS con MAPA de 24 h (>=130/80 mmHg) o AMPA (>=135/85 mmHg) para evitar tratar hipertensión de bata blanca.",
                    "Inicia la mayoría de los pacientes con terapia dual en combinación fija (IECA o ARA-II más calcioantagonista DHP o tiazida-like) y añade espironolactona en hipertensión resistente verdadera.",
                    "En emergencias hipertensivas baja la PAM <=25 % en la primera hora, recordando la gran excepción: disección aórtica exige FC <60 lpm y PAS <120 mmHg en 20 minutos.",
                    "Ante hipokalemia espontánea o hipertensión resistente en adulto joven, solicita relación aldosterona/renina plasmática para descartar hiperaldosteronismo primario.",
                ],
            },
            "guion": {
                "entrada": "Pocas situaciones ponen a prueba el temple del residente de primer año como un paciente en urgencias con doscientos sobre ciento veinte en el monitor o una consulta llena de hipertensos mal controlados. Hoy aprenderás a diagnosticar la hipertensión con rigor técnico, a elegir combinaciones de primera línea basadas en evidencia y a separar con seguridad clínica una urgencia hipertensiva de una emergencia hipertensiva real.",
                "puentes": [
                    "Empecemos por la base diagnóstica: cómo medir correctamente la presión arterial y cuándo usar MAPA o AMPA para confirmar el diagnóstico sin caer en la trampa de la bata blanca.",
                    "Con el diagnóstico confirmado, revisemos qué estudios basales necesita todo paciente, cómo detectar daño subclínico a órgano blanco y qué señales apuntan a hipertensión secundaria.",
                    "Ahora definamos hacia dónde vamos: repasemos las metas terapéuticas actuales de la ESC 2024, ACC/AHA y GPC de México, así como los ajustes necesarios en pacientes frágiles.",
                    "Pasemos al tratamiento farmacológico ambulatorio: las cuatro clases de primera línea, el valor de la combinación fija inicial y cómo abordar la hipertensión resistente.",
                    "Llevemos esto a la sala de urgencias: aprendamos a diferenciar una urgencia de una emergencia hipertensiva y por qué el nifedipino sublingual está definitivamente proscrito.",
                    "Cerramos con el escenario de mayor gravedad: las metas exactas de descenso por órgano diana y los fármacos intravenosos titulables en cada emergencia hipertensiva.",
                ],
                "cierre": "Llévate estas tres reglas a tu próxima guardia: confirma el diagnóstico fuera del consultorio, inicia terapia combinada en una tableta cuando esté indicado, y frente a cifras extremas en urgencias evalúa siempre los órganos diana antes de decidir entre ajuste oral gradual o infusión intravenosa titulable. Ponlo a prueba en el caso clínico.",
            },
            "guias": [
                {"nombre": "ESC Guidelines for the Management of Elevated Blood Pressure and Hypertension (Eur Heart J 2024)", "anio": 2024, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Elevated-Blood-Pressure-and-Hypertension"},
                {"nombre": "ACC/AHA Guideline for the Prevention, Detection, Evaluation, and Management of High Blood Pressure in Adults", "anio": 2017, "url": "https://www.ahajournals.org/doi/10.1161/HYP.0000000000000065"},
                {"nombre": "ESC Council on Hypertension Position Document on the Management of Hypertensive Emergencies (Eur Heart J Cardiovasc Pharmacother 2019)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30165588/"},
                {"nombre": "GPC IMSS — Diagnóstico y Tratamiento de la Hipertensión Arterial en el Primer Nivel de Atención", "anio": 2021, "url": "https://www.imss.gob.mx/profesionales-salud/gpc"},
            ],
            "tarjetas": [
                card("¿Qué umbrales diagnósticos en MAPA de 24 h y AMPA confirman hipertensión arterial?", "MAPA: promedio 24 h >=130/80 mmHg, diurno >=135/85 mmHg o nocturno >=120/70 mmHg. AMPA: promedio >=135/85 mmHg en 3 a 7 días."),
                card("¿Cómo se diferencian la hipertensión de bata blanca y la hipertensión enmascarada?", "Bata blanca: elevada en consultorio pero normal en MAPA/AMPA. Enmascarada: normal en consultorio pero elevada en MAPA/AMPA (alto riesgo CV)."),
                card("¿Cuál es la meta de presión arterial recomendada por la guía ESC 2024 para la mayoría de los adultos tratados?", "PAS de 120 a 129 mmHg y PAD de 70 a 79 mmHg si es bien tolerada (principio ALARA en pacientes >=85 años o frágiles)."),
                card("¿Cuáles son las cuatro clases de fármacos antihipertensivos de primera línea?", "IECA, ARA-II, calcioantagonistas dihidropiridínicos (ej. amlodipino) y diuréticos tiazídicos/tiazida-like (clortalidona/indapamida preferibles)."),
                card("¿Por qué está prohibido combinar un IECA con un ARA-II en hipertensión?", "Porque el doble bloqueo del SRAA no reduce eventos cardiovasculares y eleva significativamente el riesgo de hiperkalemia, lesión renal aguda e hipotensión."),
                card("¿Cuál es el fármaco de cuarta línea de elección en la hipertensión resistente verdadera?", "Espironolactona (25–50 mg/día), tras descartar pseudorresistencia, mala adherencia y causas secundarias, vigilando potasio y TFG."),
                card("¿Qué diferencia una urgencia hipertensiva de una emergencia hipertensiva?", "La presencia de daño agudo a órgano blanco: ausente en la urgencia hipertensiva (manejo oral gradual 24–48 h) y presente en la emergencia hipertensiva (UCI + fármacos IV titulables)."),
                card("¿Por qué está estrictamente prohibido el nifedipino sublingual en crisis hipertensivas?", "Porque provoca un descenso brusco e impredecible de la PA que supera la autorregulación tisular y desencadena EVC isquémico, IAM o isquemia retiniana."),
                card("¿Cuál es la regla general de descenso de presión arterial en la mayoría de las emergencias hipertensivas?", "Reducir la presión arterial media (PAM) en <=25 % durante la primera hora, y luego descender progresivamente a ~160/100 mmHg en 2–6 horas."),
                card("¿Cuál es la meta de PA, el tiempo y el orden farmacológico en la disección aórtica aguda?", "Primero betabloqueador IV (esmolol/labetalol) para FC <60 lpm, luego vasodilatador si falta para lograr PAS <120 mmHg en los primeros 20 minutos."),
                card("¿Cuándo se trata la presión arterial en el EVC isquémico agudo con y sin trombólisis intravenosa?", "Sin trombólisis: solo si >=220/120 mmHg (bajar 15 % en 24 h). Con trombólisis: mantener <185/110 mmHg antes del bolo y <180/105 mmHg por 24 h."),
                card("¿Qué antihipertensivos se usan en preeclampsia severa/eclampsia y cuáles están contraindicados?", "De elección: labetalol IV, hidralazina IV o nifedipino VO de liberación inmediata + MgSO4 IV. Contraindicados: IECA, ARA-II y nitroprusiato."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 54 años acude a consulta con PA en consultorio de 148/92 mmHg en dos visitas. Su AMPA estandarizado de 7 días reporta un promedio de 124/76 mmHg y no tiene daño a órgano blanco. ¿Cómo se clasifica y cuál es el manejo inicial?",
                    [
                        "Hipertensión enmascarada; iniciar triple terapia fija de inmediato",
                        "Hipertensión de bata blanca; reforzar cambios en estilo de vida y vigilar periódicamente con AMPA/MAPA",
                        "Emergencia hipertensiva oculta; referir a urgencias",
                        "Hipertensión resistente; iniciar espironolactona",
                    ],
                    1,
                    "Una PA elevada en consultorio con AMPA/MAPA normal (<135/85 mmHg) corresponde a hipertensión de bata blanca; sin daño orgánico ni alto riesgo se maneja con estilo de vida y vigilancia.",
                ),
                preg(
                    "¿Cuál de las siguientes combinaciones antihipertensivas iniciales es la más apropiada en un adulto de 58 años con HAS recién diagnosticada (158/96 mmHg), DM2 y albuminuria de 120 mg/g?",
                    [
                        "Enalapril + losartán en dosis bajas",
                        "Atenolol + clonidina en monoterapia secuencial",
                        "Ramipril (o telmisartán) + amlodipino en combinación fija",
                        "Hidroclorotiazida + prazosina",
                    ],
                    2,
                    "En DM2 con albuminuria se prioriza un IECA o ARA-II combinado en tableta fija con un calcioantagonista dihidropiridínico o tiazida-like; nunca IECA + ARA-II.",
                ),
                preg(
                    "Una paciente de 62 años llega a urgencias con PA de 204/116 mmHg y cefalea tensional leve tras olvidar sus medicamentos por 4 días. Está alerta, sin déficit focal, sin dolor torácico ni disnea; ECG, creatinina y fondo de ojo son normales. ¿Cuál es la conducta correcta?",
                    [
                        "Administrar 10 mg de nifedipino sublingual y revalorar en 15 minutos",
                        "Iniciar infusión de nitroprusiato de sodio en área de choque",
                        "Dejar en reposo 30 minutos, reinstalar y ajustar su terapia antihipertensiva oral buscando descenso gradual en 24–48 horas y seguimiento ambulatorio",
                        "Administrar furosemida 80 mg IV en bolo para forzar diuresis",
                    ],
                    2,
                    "Sin daño agudo a órgano blanco es una urgencia hipertensiva; el manejo es reposo y ajuste oral progresivo en 24–48 h, proscribiendo nifedipino sublingual y bolos IV agresivos.",
                ),
                preg(
                    "Un varón de 60 años ingresa por dolor torácico desgarrador irradiado a región interescapular, PA de 212/114 mmHg en brazo derecho y 178/98 mmHg en izquierdo, FC 108 lpm; la angio-TC confirma disección aórtica tipo B. ¿Qué orden farmacológico y meta son correctos?",
                    [
                        "Esmolol o labetalol IV primero para lograr FC <60 lpm, seguido de nicardipino si es necesario hasta PAS <120 mmHg en los primeros 20 minutos",
                        "Nicardipino IV aislado buscando bajar solo 20 % en la primera hora",
                        "Nitroprusiato IV antes de cualquier betabloqueador para vasodilatar rápido",
                        "Losartán oral y observar evolución en piso general",
                    ],
                    0,
                    "La disección aórtica es la gran excepción a la regla del 25 %: requiere bloqueo beta IV primero (FC <60 lpm) para frenar la dP/dt y luego vasodilatador para PAS <120 mmHg en 20 min.",
                ),
                preg(
                    "Un paciente de 71 años llega a urgencias a los 70 minutos de iniciar hemiparesia derecha y afasia (NIHSS 11). La TC simple descarta hemorragia y es candidato a trombólisis IV, pero su PA es de 196/112 mmHg. ¿Qué meta de presión arterial debes alcanzar antes de iniciar alteplasa?",
                    [
                        "No tratar la presión arterial a menos que supere 220/120 mmHg",
                        "Reducir la PA por debajo de 140/90 mmHg antes del bolo",
                        "Administrar nifedipino sublingual hasta llegar a 160/90 mmHg",
                        "Reducir la PA por debajo de 185/110 mmHg con labetalol o nicardipino IV y mantenerla <180/105 mmHg durante 24 horas",
                    ],
                    3,
                    "En candidatos a trombólisis por EVC isquémico la PA debe ser <185/110 mmHg antes del bolo y mantenerse <180/105 mmHg durante las primeras 24 h para reducir riesgo de hemorragia.",
                ),
                preg(
                    "Mujer de 29 años con embarazo de 34 semanas ingresa con PA de 174/112 mmHg, fosfenos, cefalea intensa y epigastralgia. Además de sulfato de magnesio IV, ¿qué antihipertensivo es seguro y apropiado?",
                    [
                        "Enalaprilato IV en bolos repetidos",
                        "Labetalol IV (o hidralazina IV / nifedipino VO de liberación inmediata)",
                        "Losartán 100 mg VO",
                        "Nitroprusiato de sodio en infusión continua",
                    ],
                    1,
                    "En preeclampsia severa se usan labetalol IV, hidralazina IV o nifedipino oral de liberación inmediata (no sublingual) junto con MgSO4; IECA, ARA-II y nitroprusiato están contraindicados.",
                ),
                preg(
                    "Un paciente de 66 años tiene PA de 154/94 mmHg en MAPA pese a adherencia confirmada con telmisartán 80 mg, amlodipino 10 mg y clortalidona 25 mg diarios; TFG 64 mL/min y potasio 4.1 mEq/L. ¿Qué fármaco de cuarta línea tiene mayor respaldo clínico?",
                    [
                        "Agregar enalapril 20 mg cada 12 horas",
                        "Agregar espironolactona 25 mg cada 24 horas vigilando potasio y creatinina",
                        "Sustituir clortalidona por furosemida oral",
                        "Suspender amlodipino y dejar monoterapia con clonidina",
                    ],
                    1,
                    "El ensayo PATHWAY-2 demostró que la espironolactona es el fármaco de cuarta línea más eficaz en hipertensión resistente verdadera siempre que el potasio y la TFG lo permitan.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en el abordaje inicial de un paciente hipertenso de 38 años obliga a descartar hiperaldosteronismo primario?",
                    [
                        "Presión arterial controlada con dosis baja de amlodipino",
                        "Potasio sérico de 4.4 mEq/L y descenso nocturno dipper del 15 %",
                        "Hipokalemia espontánea (K+ 3.1 mEq/L) acompañada de hipertensión grado 2 o resistente",
                        "Índice de masa corporal de 22 kg/m2 con sodio sérico normal",
                    ],
                    2,
                    "La hipokalemia espontánea o inducida fácilmente por diuréticos junto con HAS resistente o de inicio temprano es una indicación clásica de tamizaje con relación aldosterona/renina.",
                ),
            ],
            "caso": {
                "titulo": "Crisis hipertensiva en urgencias: dolor torácico desgarrador vs hipertensión no controlada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en urgencias a un hombre de 59 años con hipertensión de 12 años y mal apego. Ingresa por dolor torácico súbito, máximo desde el inicio, de carácter desgarrador irradiado a la espalda. PA brazo derecho 218/116 mmHg, brazo izquierdo 184/100 mmHg, FC 106 lpm, SatO2 96 %, sin déficit neurológico y ECG con hipertrofia ventricular izquierda sin elevación del ST. ¿Cuál es tu impresión clínica y prioridad inmediata?",
                        "opciones": [
                            {
                                "t": "Emergencia hipertensiva con alta sospecha de síndrome aórtico agudo (disección aórtica): ingresar a reanimación, asegurar dos accesos IV, monitor continuo/línea arterial, solicitar angio-TC de aorta y preparar betabloqueo IV inmediato",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Criterio excelente: dolor desgarrador interescapular con diferencia de PA >20 mmHg entre brazos obliga a tratar como emergencia hipertensiva por disección aórtica hasta demostrar lo contrario.",
                            },
                            {
                                "t": "Urgencia hipertensiva por mal apego: dar captopril oral y observar 2 horas antes de pedir estudios",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: la clínica de dolor desgarrador y asimetría de presiones indica daño agudo vascular potencialmente letal; jamás se maneja como urgencia hipertensiva.",
                            },
                            {
                                "t": "Administrar nifedipino 10 mg sublingual y 300 mg de ácido acetilsalicílico más enoxaparina por sospecha de SCA",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble peligro mortal: el nifedipino sublingual está proscrito y anticoagular una disección aórtica aguda sin descartarla precipita hemorragia catastrófica.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Antes de trasladarlo a la angio-TC, el paciente sigue con PA 214/112 mmHg y FC 104 lpm con dolor intenso. ¿Qué estrategia farmacológica intravenosa inicias primero y cuál es tu meta hemodinámica?",
                        "opciones": [
                            {
                                "t": "Iniciar nicardipino IV aislado buscando bajar solo 20 % de la PAM en la primera hora",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: un vasodilatador aislado antes del betabloqueo dispara taquicardia refleja, elevando la fuerza de cizallamiento (dP/dt) sobre la pared aórtica.",
                            },
                            {
                                "t": "Administrar analgesia opioide IV + betabloqueador IV (esmolol o labetalol) primero para bajar FC <60 lpm, y luego añadir nicardipino IV si hace falta para alcanzar PAS <120 mmHg en los primeros 20 minutos",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo de libro: controlar el dolor y bloquear primero el impulso sistólico (FC <60 lpm) y luego llevar PAS <120 mmHg en 20 min detiene la propagación de la disección.",
                            },
                            {
                                "t": "Administrar nitroprusiato IV a dosis máxima para lograr PAS <90 mmHg de inmediato",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligroso: el nitroprusiato sin betabloqueo previo causa taquicardia refleja y toxicidad por cianuro, y bajar PAS <90 mmHg compromete perfusión cerebral y renal.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Con esmolol IV y morfina se logra FC de 56 lpm y PAS de 114 mmHg; la angio-TC confirma disección aórtica tipo B no complicada sin mala perfusión visceral. Tras estabilizarse en UCI durante 5 días, planeas la transición a terapia antihipertensiva oral definitiva. ¿Qué esquema ambulatorio es más adecuado?",
                        "opciones": [
                            {
                                "t": "Mantener un betabloqueador oral como pilar de control de FC y sumar combinación de ARA-II/IECA más calcioantagonista DHP si se requiere para mantener PAS <120–130 mmHg",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión óptima: tras disección aórtica el betabloqueador oral sigue siendo fundamental para reducir estrés parietal, complementado con antihipertensivos de primera línea para control estricto.",
                            },
                            {
                                "t": "Combinar enalapril + losartán en dosis máximas y suspender el betabloqueador",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Doble error: está prohibido combinar IECA + ARA-II y retirar el betabloqueador deja la pared aórtica expuesta a mayor estrés hemodinámico.",
                            },
                            {
                                "t": "Egresar solo con cambios en el estilo de vida y cita en 6 meses",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inaceptable: un paciente con disección aórtica tipo B requiere control estricto permanente de PA y frecuencia cardiaca con seguimiento estrecho por imagen.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El paciente egresa estable con presión arterial controlada en 118/72 mmHg, frecuencia cardiaca de 58 lpm y seguimiento estrecho por Medicina Interna y Cirugía Vascular, evitando progresión aneurismática y recurrencia de emergencia hipertensiva.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Síndrome coronario agudo (enfoque R1)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b2-sindrome-coronario-agudo",
            "titulo": "Síndrome coronario agudo (enfoque R1)",
            "anio": "R1",
            "bloque": 2,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Diagnóstico ECG en menos de 10 minutos, equivalentes de IAMCEST, algoritmo hs-cTn 0/1 h y rutas de reperfusión",
            "minutos": 18,
            "preguntaInicial": "Un hombre de 61 años llega a un hospital de segundo nivel sin sala de hemodinamia tras 90 minutos de dolor torácico opresivo; su electrocardiograma tomado a los 5 minutos muestra elevación del segmento ST de 3 mm en V1 a V4, y el centro con hemodinamia más cercano está a 160 minutos de traslado: ¿qué fármacos antitrombóticos administras de inmediato y qué estrategia de reperfusión eliges?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El síndrome coronario agudo (SCA) abarca angina inestable, IAMSEST e IAMCEST, originados habitualmente por rotura o erosión de placa aterosclerótica con trombosis coronaria. En los primeros diez a treinta minutos de atención, el residente de primer año define el diagnóstico electrocardiográfico, la terapia antitrombótica segura y la ruta de reperfusión que salva miocardio y vida.",
                "secciones": [
                    {
                        "titulo": "1. Diagnóstico electrocardiográfico en menos de 10 minutos y localización topográfica",
                        "rotulos": [
                            "Regla de los diez minutos y trazos seriados",
                            "Criterios clásicos de IAMCEST por derivaciones",
                            "Correlación topográfica y arteria culpable",
                            "Derivaciones derechas V3R-V4R en infarto inferior",
                            "Derivaciones posteriores V7-V9 ante depresión anterior",
                        ],
                        "puntos": [
                            "Ante todo dolor torácico agudo o equivalente anginoso (disnea súbita, diaforesis, epigastralgia o síncope en diabéticos, mujeres o adultos mayores), realiza e interpreta un ECG de doce derivaciones en menos de diez minutos desde el primer contacto médico, repitiéndolo cada quince a treinta minutos si el dolor persiste con trazo no diagnóstico.",
                            "El IAMCEST clásico exige elevación del segmento ST en el punto J en >=2 derivaciones contiguas: >=1 mm en todas las derivaciones salvo V2–V3 (>=2 mm en hombres >=40 años, >=2.5 mm en hombres <40 años y >=1.5 mm en mujeres); la depresión recíproca en espejo refuerza la especificidad.",
                            "La localización anticipa complicaciones: anterior V1–V4 (descendente anterior: mayor riesgo de IC y choque), lateral I/aVL/V5–V6 (circunfleja o diagonal) e inferior II/III/aVF (coronaria derecha en 80 %, asociada a bradicardia o bloqueo AV nodal).",
                            "En todo infarto inferior (especialmente si elevación III > II) solicita derivaciones derechas V3R y V4R: elevación >=1 mm en V4R diagnostica infarto del ventrículo derecho, dependiente de precarga y con contraindicación absoluta de nitroglicerina y diuréticos.",
                            "Ante depresión horizontal del ST >=0.5 mm en V1–V3 con R alta solicita derivaciones posteriores V7–V9: elevación >=0.5 mm en dos derivaciones confirma infarto posterior verdadero equivalente a IAMCEST.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-coronario.png",
                            "Rotura de placa aterosclerótica con trombosis coronaria aguda y correlación topográfica de las principales arterias coronarias.",
                        ),
                    },
                    {
                        "titulo": "2. Equivalentes de IAMCEST (patrones de oclusión coronaria aguda)",
                        "rotulos": [
                            "Patrón de de Winter en descendente anterior",
                            "Síndrome de Wellens tipo A y tipo B",
                            "Criterios de Sgarbossa modificados en BRIHH",
                            "Elevación en aVR con depresión difusa del ST",
                            "Conducta inmediata ante equivalentes de oclusión",
                        ],
                        "puntos": [
                            "El patrón de de Winter traduce oclusión proximal aguda de la arteria descendente anterior sin elevación clásica del ST: muestra depresión ascendente del ST de 1 a 3 mm en el punto J en derivaciones V1 a V6 que asciende directamente hacia ondas T altas, picudas y simétricas, frecuentemente con leve elevación de 0.5 a 1 mm en aVR.",
                            "El síndrome de Wellens aparece típicamente en pacientes que tuvieron dolor anginoso reciente pero se encuentran SIN dolor al momento del trazo, y predice estenosis crítica proximal de la descendente anterior con alto riesgo de infarto anterior masivo: el tipo A (25 %) presenta ondas T bifásicas (+/-) en V2 y V3, y el tipo B (75 %) ondas T invertidas profundas y simétricas en V2 y V3. Está estrictamente prohibida la prueba de esfuerzo; exige angiografía temprana.",
                            "Ante bloqueo de rama izquierda (BRIHH) o ritmo de marcapasos ventricular, los criterios de Sgarbossa modificados por Smith confirman oclusión coronaria aguda ante cualquiera de los siguientes: 1) elevación concordante del ST >=1 mm en derivación con QRS positivo; 2) depresión concordante >=1 mm en V1–V3; o 3) elevación discordante excesiva con relación ST/S <= -0.25 (amplitud de elevación >=25 % de la profundidad de la onda S).",
                            "La combinación de depresión difusa del ST >=1 mm en seis o más derivaciones acompañada de elevación >=1 mm en aVR (y a menudo V1) traduce isquemia subendocárdica global severa por lesión crítica del tronco coronario izquierdo, enfermedad trivascular grave o choque profundo, ameritando coronariografía urgente ante dolor refractario o inestabilidad.",
                            "Bajo el paradigma moderno de infarto por oclusión (OMI), cualquier paciente con dolor isquémico persistente y un equivalente confirmado —de Winter, Sgarbossa modificado positivo, infarto posterior en V7–V9 o inestabilidad con aVR elevado— debe activar el código infarto para cateterismo emergente sin esperar el resultado de las troponinas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 56 años llega con dolor torácico de 50 minutos; su ECG muestra depresión ascendente del ST de 2 mm en V2–V5 seguida de ondas T muy altas y simétricas, con elevación de 1 mm en aVR. ¿Cuál es el diagnóstico y conducta?",
                            "respuesta": "Patrón de de Winter (equivalente de IAMCEST por oclusión proximal aguda de la descendente anterior). Debe activarse reperfusión emergente (ICP primaria inmediata) sin esperar troponinas.",
                        },
                        "figura": fig_svg(
                            "mi-r1-b2-svg-sca.svg",
                            "Equivalentes electrocardiográficos de oclusión coronaria aguda (de Winter, Wellens, Sgarbossa modificado, posterior y aVR).",
                        ),
                    },
                    {
                        "titulo": "3. Troponinas de alta sensibilidad (algoritmo 0/1 h) y estratificación GRACE/TIMI",
                        "rotulos": [
                            "Cuarta Definición Universal y tipos de IAM",
                            "Algoritmo ESC 0/1 h con hs-cTn",
                            "Diferencia entre IAMSEST y angina inestable",
                            "Escalas GRACE y TIMI en SCASEST",
                            "Tiempos de estrategia invasiva en SCASEST",
                        ],
                        "puntos": [
                            "La Cuarta Definición Universal define infarto por ascenso y/o descenso de troponina cardiaca con al menos un valor >percentil 99 acompañado de evidencia clínica, electrocardiográfica o de imagen de isquemia aguda. Distinguir IAM tipo 1 (rotura de placa aterotrombótica) de IAM tipo 2 (desequilibrio aporte-demanda por anemia grave, sepsis, crisis hipertensiva o taquiarritmia) o de lesión miocárdica no isquémica (ERC, IC crónica, TEP) evita anticoagular a quien requiere corregir el desencadenante.",
                            "En pacientes sin elevación del ST, el algoritmo ESC 0/1 hora (o 0/2 h) con troponina de alta sensibilidad (hs-cTn) permite descartar infarto de forma segura (rule-out: basal muy bajo con dolor >3 h, o basal bajo con delta mínimo a la hora), confirmarlo (rule-in: basal muy alto o cambio significativo a la hora) o ubicar al paciente en zona de observación con tercera medición a las tres horas y ecocardiograma.",
                            "Dentro del SCA sin elevación del ST, el IAMSEST presenta necrosis miocárdica demostrada por curva dinámica de troponina >percentil 99, mientras que la angina inestable cursa con angina de reposo, de reciente inicio grave o progresiva con troponinas seriadas persistentemente normales.",
                            "La escala GRACE (edad, FC, PAS, creatinina, clase Killip, paro al ingreso, desviación del ST y biomarcadores) predice con alta precisión la mortalidad intrahospitalaria y a seis meses, definiendo riesgo alto cuando supera 140 puntos; la escala TIMI (0–7 puntos) complementa la evaluación rápida al pie de cama.",
                            "Los tiempos hacia coronariografía en SCASEST se dividen en tres escalones: estrategia invasiva inmediata (<2 h) en riesgo muy alto (choque cardiogénico, inestabilidad hemodinámica, dolor refractario, arritmias malignas, complicaciones mecánicas o IC aguda); invasiva temprana (<24 h) en riesgo alto (IAMSEST confirmado, cambios dinámicos ST/T o GRACE >140); e invasiva selectiva o prueba de isquemia en bajo riesgo.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-sca.svg",
                            "Algoritmo ESC 0/1 h con troponinas de alta sensibilidad y tiempos de cateterismo en SCASEST según estratificación GRACE.",
                        ),
                    },
                    {
                        "titulo": "4. Terapia antiisquémica inicial, oxigenoterapia racional y medidas de soporte",
                        "rotulos": [
                            "Oxígeno suplementario solo ante hipoxemia",
                            "Nitroglicerina y contraindicaciones críticas",
                            "Analgesia cautelosa y suspensión de AINEs",
                            "Betabloqueadores orales con selección segura",
                            "Monitoreo continuo y prevención de arritmias",
                        ],
                        "puntos": [
                            "El mnemotécnico MONA automático está obsoleto: el ensayo DETO2X-AMI demostró que el oxígeno rutinario en normoxémicos no reduce mortalidad y la hiperoxia favorece vasoconstricción coronaria y estrés oxidativo. Administra oxígeno suplementario únicamente si SatO2 <90 % o existe dificultad respiratoria clínica evidente.",
                            "La nitroglicerina (0.4 mg sublingual cada 5 min hasta tres dosis, o infusión IV en dolor persistente, hipertensión o edema pulmonar) reduce precarga y alivia isquemia, pero exige verificar tres contraindicaciones absolutas: infarto de ventrículo derecho, PAS <90 mmHg y consumo reciente de inhibidores de PDE-5 (sildenafil o vardenafil <24 h; tadalafil <48 h) por colapso vasopléjico.",
                            "Reserva la morfina IV (2–4 mg titulados) solo para dolor isquémico severo refractario a nitratos porque retrasa el vaciamiento gástrico y retarda la absorción y efecto de los inhibidores orales de P2Y12; suspende de inmediato cualquier AINE distinto a la aspirina por aumentar reinfarto, mortalidad y rotura miocárdica.",
                            "Inicia betabloqueador oral (metoprolol o bisoprolol) dentro de las primeras 24 horas en pacientes estables para disminuir consumo miocárdico de oxígeno y arritmias, evitando su uso en choque cardiogénico, IC aguda (Killip >=II), alto riesgo de choque (edad >70 años, PAS <120 mmHg, FC >110 lpm), bradicardia o bloqueo AV.",
                            "Mantén al paciente bajo monitoreo electrocardiográfico continuo con desfibrilador listo a la cabecera (el mayor riesgo de fibrilación ventricular primaria ocurre en las primeras horas), acceso venoso permeable y control glucémico moderado evitando hiperglucemia >180–200 mg/dL e hipoglucemia <70 mg/dL.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-ic-remodelado.png",
                            "Prevención de choque cardiogénico, disfunción ventricular y complicaciones mecánicas mediante soporte antiisquémico seguro.",
                        ),
                    },
                    {
                        "titulo": "5. Terapia antitrombótica y prevención secundaria inmediata",
                        "rotulos": [
                            "Ácido acetilsalicílico de carga masticado",
                            "Elección del inhibidor P2Y12 según escenario",
                            "Anticoagulación parenteral: HNF, enoxaparina y fondaparinux",
                            "Estatinas de alta intensidad y protección gástrica",
                            "Prevención secundaria al egreso y duración DAPT",
                        ],
                        "puntos": [
                            "Salvo alergia grave o sangrado catastrófico, administra de inmediato carga de ácido acetilsalicílico de 150 a 300 mg VO MASTICADO (sin cubierta entérica para alcanzar inhibición plaquetaria en menos de quince minutos), continuando con 75 a 100 mg diarios de forma indefinida.",
                            "Suma un inhibidor P2Y12: en ICP se prefieren los agentes potentes prasugrel (carga 60 mg, mantenimiento 10 mg/d; CONTRAINDICADO en antecedente de EVC/AIT y ajustar en <60 kg o >=75 años) o ticagrelor (carga 180 mg, mantenimiento 90 mg c/12 h). En SCASEST que irá a coronariografía <24 h, ESC 2023 evita el pretratamiento sistemático antes de conocer la anatomía coronaria; en fibrinólisis el único P2Y12 agudo de elección es clopidogrel (carga 300 mg en <=75 años; 75 mg sin carga en >75 años).",
                            "La anticoagulación parenteral se inicia desde el diagnóstico: HNF IV es de elección en ICP primaria; HNF o enoxaparina (1 mg/kg SC c/12 h, ajustando si CrCl 15–30 mL/min) en SCASEST invasivo; y fondaparinux (2.5 mg SC/d) destaca en manejo conservador por menor sangrado, recordando SIEMPRE añadir un bolo completo de HNF durante el cateterismo si va a ICP para prevenir trombosis del catéter guía.",
                            "Desde las primeras 24 horas del ingreso —sin esperar el perfil lipídico— inicia una estatina de alta intensidad (atorvastatina 80 mg/d o rosuvastatina 40 mg/d, buscando meta posterior de LDL <55 mg/dL y descenso >=50 %), y añade un inhibidor de bomba de protones (como pantoprazol) en pacientes con doble antiagregación y riesgo de sangrado digestivo.",
                            "Antes del alta completa la terapia pronóstica según función ventricular y comorbilidades: IECA (o ARA-II) en infarto anterior, FEVI <=40 %, diabetes o hipertensión; ARM (eplerenona o espironolactona) si FEVI <=40 % con IC o diabetes; y doble antiagregación estándar por doce meses (individualizando según riesgo hemorrágico e isquémico).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 68 años con antecedente de EVC isquémico hace 2 años ingresa por IAMCEST inferior directo a ICP primaria tras recibir AAS 300 mg y HNF IV. ¿Qué inhibidor P2Y12 está estrictamente CONTRAINDICADO y cuál eliges?",
                            "respuesta": "Prasugrel está estrictamente contraindicado por antecedente de EVC previo (alto riesgo de hemorragia intracraneal). Se elige ticagrelor (carga 180 mg VO, luego 90 mg c/12 h).",
                        },
                        "figura": fig_png(
                            "mi-r1-nb3-b2-coronario.png",
                            "Bloqueo antitrombótico escalonado sobre la placa coronaria trombosada: AAS, inhibidores P2Y12 y anticoagulación parenteral.",
                        ),
                    },
                    {
                        "titulo": "6. Reperfusión en IAMCEST: ICP primaria, fibrinólisis y estrategia farmacoinvasiva",
                        "rotulos": [
                            "Regla de los 120 minutos: ICP primaria vs fibrinólisis",
                            "Metas de tiempo y acceso radial en ICP primaria",
                            "Protocolo de fibrinólisis y contraindicaciones absolutas",
                            "Criterios de éxito a 60–90 min e ICP de rescate",
                            "Estrategia farmacoinvasiva obligatoria en 2 a 24 h",
                        ],
                        "puntos": [
                            "En todo IAMCEST con menos de doce horas de evolución, la pregunta logística decisiva es si puede lograrse el paso de la guía en hemodinamia en <=120 minutos desde el diagnóstico ECG: si es factible, la ICP primaria es el estándar de oro; si el traslado superará 120 minutos, se administra fibrinólisis inmediata en el hospital de primer contacto.",
                            "En centros con hemodinamia la meta diagnóstico-guía es <=60 minutos (clásicamente puerta-balón <=90 minutos en redes de traslado), prefiriendo el acceso vascular radial sobre el femoral por reducir significativamente hemorragias mayores y mortalidad.",
                            "La fibrinólisis debe iniciarse en <10 a 30 minutos tras verificar ausencia de contraindicaciones absolutas (hemorragia intracraneal previa, EVC isquémico <6 meses, neoplasia o lesión vascular SNC, cirugía o trauma mayor <3 semanas, sangrado digestivo <1 mes o sospecha de disección aórtica), utilizando tenecteplasa ajustada por peso (reduciendo al 50 % en >=75 años) o alteplasa junto con AAS, clopidogrel y enoxaparina.",
                            "Entre los 60 y 90 minutos posteriores al fibrinolítico evalúa reperfusión exitosa: descenso >=50 % de la elevación del ST en la derivación más afectada, alivio del dolor y eventuales arritmias benignas de reperfusión como ritmo idioventricular acelerado. Si el descenso del ST es <50 % o persiste inestabilidad, indica ICP DE RESCATE inmediata sin repetir una segunda dosis de fibrinolítico.",
                            "Incluso tras una fibrinólisis exitosa, el tratamiento no concluye allí: todo paciente trombolizado debe trasladarse sistemáticamente a un centro con hemodinamia dentro de la estrategia farmacoinvasiva para coronariografía e ICP de rutina entre las dos y veinticuatro horas posteriores, reduciendo reinfarto e isquemia recurrente.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-sca.svg",
                            "Árbol de decisión de reperfusión en IAMCEST: metas <=120 min para ICP primaria vs fibrinólisis <30 min y estrategia farmacoinvasiva 2–24 h.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de decisiones y tiempos en el Síndrome Coronario Agudo",
                    "columnas": ["Escenario", "Criterio clave", "Tiempo meta", "Conducta central"],
                    "filas": [
                        ["Diagnóstico inicial", "Dolor torácico o equivalente anginoso", "<10 min desde PCM", "ECG 12 derivaciones (+ V3R/V4R o V7–V9 si aplica)"],
                        ["IAMCEST con ICP disponible", "Traslado + procedimiento <=120 min", "Puerta-balón <=60–90 min", "ICP primaria + AAS + ticagrelor/prasugrel + HNF"],
                        ["IAMCEST sin ICP <=120 min", "Evolución <12 h sin contraindicaciones", "Fibrinólisis <10–30 min", "TNK/rtPA + AAS + clopidogrel + enoxaparina -> farmacoinvasiva 2–24 h"],
                        ["SCASEST muy alto riesgo", "Choque, dolor refractario, TV/FV, IC aguda", "Inmediata <2 h", "Coronariografía emergente"],
                        ["SCASEST alto riesgo", "IAMSEST confirmado o GRACE >140", "Temprana <24 h", "Coronariografía temprana + anticoagulación + estatina alta intensidad"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar nitroglicerina en un infarto inferior con compromiso de ventrículo derecho (elevación ST en V4R) o tras uso reciente de inhibidores de PDE-5: desencadena colapso hemodinámico grave.",
                    "Indicar una prueba de esfuerzo a un paciente sin dolor pero con síndrome de Wellens (ondas T bifásicas o invertidas profundas en V2–V3): puede precipitar infarto anterior masivo y muerte súbita.",
                    "Retrasar la reperfusión en un IAMCEST esperando resultados de troponina o repetir una segunda dosis de fibrinolítico cuando falló la primera en lugar de trasladar a ICP de rescate.",
                    "Administrar prasugrel a un paciente con antecedente de EVC o AIT previo, o realizar ICP bajo fondaparinux sin añadir bolo de HNF durante el procedimiento.",
                ],
                "perlas": [
                    "Obtén e interpreta el ECG de 12 derivaciones en menos de 10 minutos; en todo infarto inferior solicita V3R–V4R y ante depresión del ST en V1–V3 solicita V7–V9.",
                    "Conoce los equivalentes de IAMCEST (de Winter, Wellens, Sgarbossa modificado con relación ST/S <=-0.25, posterior y aVR) para no retrasar jamás la reperfusión de una oclusión coronaria aguda.",
                    "El oxígeno solo se indica si SatO2 <90 %, la aspirina se administra masticada (150–300 mg) y la estatina de alta intensidad (atorvastatina 80 mg) se inicia desde el primer día.",
                    "En IAMCEST, si el traslado a ICP primaria supera 120 minutos y la evolución es <12 horas, tromboliza en <30 minutos (media dosis de tenecteplasa si >=75 años) y traslada para estrategia farmacoinvasiva en 2–24 horas.",
                    "En SCASEST, el algoritmo 0/1 h con troponina de alta sensibilidad y la escala GRACE (>140 = alto riesgo, cateterismo <24 h) ordenan el diagnóstico y el tiempo de cateterismo.",
                ],
            },
            "guion": {
                "entrada": "Cuando llega un paciente con dolor torácico opresivo a urgencias, el reloj corre en contra del miocardio viable. En esta clase de Medicina Interna R1 vas a dominar el abordaje paso a paso del síndrome coronario agudo: desde el electrocardiograma en los primeros diez minutos y los equivalentes de oclusión coronaria que muchos pasan por alto, hasta las troponinas de alta sensibilidad, los antitrombóticos y la elección exacta entre ICP primaria y fibrinólisis.",
                "puentes": [
                    "Comenzamos por el pilar de los primeros diez minutos: criterios de IAMCEST, localización territorial y cuándo añadir derivaciones derechas o posteriores.",
                    "Ahora afilamos el ojo clínico con los equivalentes de IAMCEST —de Winter, Wellens, Sgarbossa modificado y aVR— que exigen cateterismo urgente sin elevación clásica del ST.",
                    "Pasemos al diagnóstico bioquímico con troponinas de alta sensibilidad en el algoritmo 0/1 h y la estratificación de riesgo con GRACE y TIMI.",
                    "Revisemos la terapia antiisquémica inicial, por qué abandonamos el oxígeno rutinario y cuándo la nitroglicerina o el betabloqueador son peligrosos.",
                    "Entremos al corazón farmacológico del SCA: carga de aspirina masticada, elección del inhibidor P2Y12, anticoagulación parenteral y estatinas de alta intensidad.",
                    "Cerramos con la decisión que más vidas salva en IAMCEST: cuándo enviar directo a ICP primaria, cuándo trombolizar en menos de treinta minutos y cómo completar la estrategia farmacoinvasiva.",
                ],
                "cierre": "Recuerda siempre esta secuencia: ECG en menos de diez minutos buscando también equivalentes de oclusión, antitrombóticos precisos evitando contraindicaciones mortales y reperfusión sin excusas dentro de los tiempos meta. Ahora aplica todo en el caso clínico.",
            },
            "guias": [
                {"nombre": "ESC Guidelines for the Management of Acute Coronary Syndromes (Eur Heart J 2023)", "anio": 2023, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Acute-Coronary-Syndromes-ACS-Guidelines"},
                {"nombre": "ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the Management of Patients With Acute Coronary Syndromes (Circulation 2025)", "anio": 2025, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001309"},
                {"nombre": "Fourth Universal Definition of Myocardial Infarction (Thygesen et al., Eur Heart J 2018)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30165617/"},
                {"nombre": "GPC IMSS — Diagnóstico y Tratamiento del Infarto Agudo de Miocardio con Elevación del Segmento ST", "anio": 2021, "url": "https://www.imss.gob.mx/profesionales-salud/gpc"},
            ],
            "tarjetas": [
                card("¿En cuánto tiempo máximo debe realizarse e interpretarse el ECG inicial ante sospecha de SCA?", "En menos de 10 minutos desde el primer contacto médico, repitiéndolo cada 15–30 minutos si persiste dolor con trazo no diagnóstico."),
                card("¿Qué derivaciones adicionales son obligatorias en un infarto inferior (II, III, aVF) y qué complicación buscan?", "Derivaciones derechas V3R y V4R para descartar infarto de ventrículo derecho (elevación ST >=1 mm en V4R), donde la nitroglicerina está contraindicada."),
                card("¿Cómo se reconoce el patrón electrocardiográfico de de Winter y qué arteria está ocluida?", "Depresión ascendente del ST (1–3 mm) en el punto J de V1 a V6 seguida de ondas T picudas y simétricas (con leve elevación en aVR); traduce oclusión proximal aguda de la DA."),
                card("¿Cómo se presenta el síndrome de Wellens (tipos A y B) y qué prueba está estrictamente contraindicada?", "Paciente sin dolor con ondas T bifásicas en V2–V3 (tipo A) o invertidas profundas simétricas en V2–V3 (tipo B) por estenosis crítica proximal de la DA; está contraindicada la prueba de esfuerzo."),
                card("¿Cuál es el tercer criterio de Sgarbossa modificado por Smith en BRIHH para diagnosticar oclusión coronaria aguda?", "Elevación discordante del ST con relación ST/S <= -0.25 (amplitud de elevación del ST >=25 % de la profundidad de la onda S precedente)."),
                card("¿Cuándo debe administrarse oxígeno suplementario en un paciente con síndrome coronario agudo?", "Únicamente cuando la SatO2 es <90 % o existe hipoxemia/dificultad respiratoria; el oxígeno rutinario en normoxémicos no beneficia y puede causar vasoconstricción coronaria."),
                card("¿Cuáles son las tres contraindicaciones mayores de la nitroglicerina en el SCA?", "Infarto de ventrículo derecho, hipotensión (PAS <90 mmHg) y uso reciente de inhibidores de PDE-5 (sildenafil <24 h, tadalafil <48 h)."),
                card("¿Qué dosis y forma de administración inicial de ácido acetilsalicílico se indica en el SCA?", "Carga inmediata de 150 a 300 mg por vía oral MASTICADA (sin cubierta entérica), seguida de 75 a 100 mg diarios."),
                card("¿Qué inhibidor P2Y12 está contraindicado si existe antecedente de EVC o AIT previo?", "Prasugrel (por alto riesgo de hemorragia intracraneal); preferir ticagrelor en ICP o clopidogrel según el escenario."),
                card("¿Cuál es la ventana de decisión en IAMCEST entre ICP primaria y fibrinólisis intravenosa?", "ICP primaria si el tiempo desde el diagnóstico hasta el paso de la guía es <=120 min (puerta-balón <=60–90 min); si el traslado supera 120 min y evolución <12 h -> fibrinólisis en <10–30 min."),
                card("¿Qué define la estrategia farmacoinvasiva tras la fibrinólisis en IAMCEST?", "Traslado sistemático a centro con hemodinamia: ICP de rescate inmediata si falla reperfusión a los 60–90 min (descenso del ST <50 %), o angiografía de rutina entre las 2 y 24 horas si fue exitosa."),
                card("¿Qué puntaje GRACE define SCASEST de alto riesgo y qué ventana de cateterismo indica?", "Puntaje GRACE >140 (junto con IAMSEST confirmado o cambios dinámicos del ST/T) indica estrategia invasiva temprana en <24 horas (y <2 horas si existe riesgo muy alto)."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 64 años consulta por dolor precordial opresivo de 45 minutos. Su ECG a los 6 minutos muestra elevación del ST en II, III y aVF (III > II), PA 86/54 mmHg, FC 62 lpm, ingurgitación yugular y campos pulmonares limpios. V4R muestra elevación del ST de 2 mm. ¿Cuál es la intervención INMEDIATA más apropiada además de activar ICP primaria?",
                    [
                        "Administrar nitroglicerina IV y furosemida 40 mg IV por la ingurgitación yugular",
                        "Administrar reto cuidadoso de cristaloides IV para optimizar precarga del VD y evitar estrictamente nitratos y diuréticos",
                        "Iniciar metoprolol IV 5 mg cada 5 minutos",
                        "Esperar 3 horas a la curva de troponina antes de activar hemodinamia",
                    ],
                    1,
                    "La tríada de hipotensión, ingurgitación yugular y pulmones limpios con elevación ST en V4R confirma infarto del ventrículo derecho, el cual es dependiente de precarga y colapsa con nitratos o diuréticos.",
                ),
                preg(
                    "Una mujer de 59 años acudió por dolor torácico que cedió completamente hace una hora. Su ECG actual en reposo muestra ondas T bifásicas (positiva-negativa) muy marcadas en V2 y V3 con troponina basal apenas limítrofe. ¿Cuál es el diagnóstico y la conducta más segura?",
                    [
                        "Síndrome de Wellens tipo A (estenosis crítica proximal de DA); hospitalizar, iniciar terapia antiisquémica/antitrombótica y programar angiografía coronaria temprana evitando prueba de esfuerzo",
                        "Cambios inespecíficos benignos; egresar con prueba de esfuerzo ambulatoria en 48 horas",
                        "Pericarditis aguda; iniciar colchicina y alta a domicilio",
                        "Infarto posterior aislado; administrar fibrinólisis inmediata",
                    ],
                    0,
                    "El síndrome de Wellens tipo A predice estenosis crítica proximal de la descendente anterior con alto riesgo de infarto anterior masivo; la prueba de esfuerzo está contraindicada.",
                ),
                preg(
                    "Un paciente de 78 años con IAMCEST anterior de 2 horas de evolución llega a un hospital rural a 170 minutos de la sala de hemodinamia más cercana, sin contraindicaciones para trombólisis. ¿Qué régimen fibrinolítico y adyuvante es el correcto?",
                    [
                        "Trasladar sin trombólisis porque la ICP primaria siempre es mejor sin importar el tiempo",
                        "Administrar tenecteplasa a dosis completa + prasugrel 60 mg + fondaparinux",
                        "Administrar tenecteplasa al 50 % de la dosis ajustada por peso (por edad >=75 años) + AAS masticado + clopidogrel 75 mg (sin carga) + enoxaparina ajustada y trasladar para estrategia farmacoinvasiva",
                        "Esperar 6 horas y solo dar anticoagulación con warfarina",
                    ],
                    2,
                    "Con traslado >120 min se realiza fibrinólisis en <30 min; en >=75 años se usa media dosis de tenecteplasa y clopidogrel 75 mg sin dosis de carga para reducir hemorragia intracraneal, seguido de traslado farmacoinvasivo.",
                ),
                preg(
                    "A los 75 minutos de recibir fibrinólisis con tenecteplasa por un IAMCEST anterior, el paciente continúa con dolor torácico intenso y el ECG repetido muestra descenso del segmento ST de solo el 20 % respecto al inicial. ¿Cuál es la conducta indicada?",
                    [
                        "Aplicar una segunda dosis completa de tenecteplasa",
                        "Observar otras 12 horas porque el efecto tarda hasta un día",
                        "Iniciar dopamina y diferir cateterismo una semana",
                        "Trasladar de inmediato para ICP de rescate por falla de fibrinólisis",
                    ],
                    3,
                    "Un descenso del ST <50 % a los 60–90 minutos con dolor persistente define fracaso de la fibrinólisis y exige ICP de rescate inmediata, jamás repetir el fibrinolítico.",
                ),
                preg(
                    "Un hombre de 62 años ingresa con IAMSEST confirmado (hs-cTnT basal 85 ng/L, a la hora 162 ng/L), depresión dinámica del ST de 1.5 mm en V4–V6, hemodinámicamente estable, sin dolor actual y puntaje GRACE de 156. ¿En qué plazo debe realizarse la coronariografía?",
                    [
                        "En menos de 24 horas (estrategia invasiva temprana por riesgo alto)",
                        "Solo si falla una prueba de esfuerzo a las 6 semanas",
                        "En menos de 30 minutos mediante fibrinólisis sistémica",
                        "No requiere coronariografía si la troponina baja al tercer día",
                    ],
                    0,
                    "En SCASEST, el diagnóstico confirmado de IAMSEST y un puntaje GRACE >140 clasifican al paciente en riesgo alto, con indicación de estrategia invasiva temprana en <24 horas (la fibrinólisis está contraindicada en SCASEST).",
                ),
                preg(
                    "En un paciente con BRIHH crónico que acude por angina severa de 40 minutos, ¿qué hallazgo cumple los criterios de Sgarbossa modificados por Smith para activar código infarto?",
                    [
                        "Onda T discordante positiva en V2 con relación ST/S de -0.10",
                        "Elevación discordante del ST de 5 mm en V2 donde la onda S mide 16 mm (relación ST/S = -0.31)",
                        "Ausencia de ondas Q en V5 y V6",
                        "Duración del QRS de 130 ms sin síntomas",
                    ],
                    1,
                    "Una elevación discordante del ST cuya relación ST/S es <= -0.25 (aquí -5/16 = -0.31) cumple el tercer criterio de Sgarbossa modificado e indica oclusión coronaria aguda.",
                ),
                preg(
                    "Un paciente de 55 años con SCASEST recibió fondaparinux 2.5 mg SC al ingreso y al día siguiente pasa a coronariografía con necesidad de ICP y colocación de stent. ¿Qué medida anticoagulante es obligatoria durante el procedimiento?",
                    [
                        "No añadir nada porque el fondaparinux cubre por completo el cateterismo",
                        "Administrar un bolo estándar de heparina no fraccionada IV durante la ICP para evitar trombosis del catéter",
                        "Administrar vitamina K IV antes de puncionar la arteria radial",
                        "Suspender la aspirina por 48 horas antes del stent",
                    ],
                    1,
                    "El ensayo OASIS-5 mostró mayor riesgo de trombosis de catéter guía cuando se realiza ICP solo con fondaparinux; por ello es obligatorio añadir un bolo completo de HNF durante la ICP.",
                ),
                preg(
                    "¿Cuál de las siguientes afirmaciones sobre el uso de estatinas en el síndrome coronario agudo es correcta?",
                    [
                        "Solo deben iniciarse si el colesterol LDL basal supera 190 mg/dL",
                        "Deben iniciarse únicamente después de 3 meses del egreso hospitalario",
                        "Debe iniciarse una estatina de alta intensidad (atorvastatina 80 mg o rosuvastatina 40 mg) desde las primeras 24 horas del ingreso independientemente del LDL basal",
                        "Simvastatina 10 mg es equivalente a atorvastatina 80 mg en prevención secundaria post-SCA",
                    ],
                    2,
                    "Las guías ESC y ACC/AHA recomiendan iniciar estatinas de alta intensidad lo antes posible durante la hospitalización por SCA sin esperar el perfil lipídico, buscando LDL <55 mg/dL.",
                ),
            ],
            "caso": {
                "titulo": "Dolor torácico en hospital sin hemodinamia: reperfusión y ruta farmacoinvasiva",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres el R1 de guardia en un hospital general sin sala de hemodinamia. Ingresa un hombre de 63 años con 80 minutos de dolor retroesternal opresivo 9/10, diaforesis y náusea. PA 138/84 mmHg, FC 88 lpm, SatO2 95 %, pulmones limpios. En 6 minutos tomas el ECG: elevación convexa del ST de 3.5 mm en V1 a V4 con depresión recíproca en II, III y aVF. El hospital con ICP primaria más cercano está a 165 minutos por tráfico. No tiene sangrados, cirugías ni EVC previos. ¿Cuál es tu conducta inmediata?",
                        "opciones": [
                            {
                                "t": "Administrar AAS 300 mg masticado + clopidogrel 300 mg + enoxaparina (bolo IV + SC) e iniciar fibrinólisis inmediata con tenecteplasa en <30 min (sin O2 rutinario porque SatO2 es 95 %), coordinando traslado a centro con hemodinamia",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Ejecución impecable: traslado >120 min y evolución <12 h obligan a fibrinólisis inmediata con el esquema antitrombótico exacto (clopidogrel + enoxaparina) y sin oxígeno innecesario.",
                            },
                            {
                                "t": "Solicitar troponina de alta sensibilidad 0/1 h y esperar el resultado antes de decidir fibrinólisis",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error grave: en un IAMCEST evidente nunca se esperan troponinas para iniciar reperfusión; cada minuto de retraso incrementa la necrosis anterior.",
                            },
                            {
                                "t": "Administrar ticagrelor 180 mg, oxígeno a 10 L/min y trasladar sin fibrinólisis para ICP primaria en casi 3 horas",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inadecuado: superar los 120 minutos retrasa excesivamente la reperfusión frente a la fibrinólisis inmediata, y en pacientes normoxémicos no se indica oxígeno a alto flujo.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Administraste tenecteplasa a los 18 minutos del diagnóstico. A los 75 minutos repites el ECG: la elevación del ST en V2–V3 descendió de 3.5 mm a 1.0 mm (reducción >70 %), el dolor cedió a 1/10 y el paciente presentó 40 segundos de ritmo idioventricular acelerado a 78 lpm autolimitado, manteniéndose con PA 126/78 mmHg. ¿Cómo interpretas estos hallazgos y cuál es el siguiente paso?",
                        "opciones": [
                            {
                                "t": "Arritmia ventricular maligna por toxicidad del fibrinolítico; aplicar cardioversión eléctrica inmediata",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: el ritmo idioventricular acelerado (RIVA) en un paciente estable tras trombólisis es un marcador benigno y clásico de reperfusión exitosa que no requiere cardioversión ni antiarrítmicos.",
                            },
                            {
                                "t": "Criterios positivos de reperfusión exitosa; continuar traslado programado al centro con hemodinamia para angiografía coronaria dentro de las siguientes 2 a 24 horas (estrategia farmacoinvasiva)",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente juicio clínico: el descenso del ST >=50 %, el alivio del dolor y el RIVA confirman reperfusión exitosa, pero la estrategia farmacoinvasiva (angiografía en 2–24 h) sigue siendo obligatoria.",
                            },
                            {
                                "t": "Reperfusión completa definitiva; cancelar el traslado y manejarlo exclusivamente con medicamentos en tu hospital",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error estratégico: la lesión residual tras fibrinólisis tiene alto riesgo de reoclusión; el traslado para angiografía en 2–24 h reduce significativamente reinfarto e isquemia recurrente.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente se realiza coronariografía que documenta estenosis residual del 85 % en la descendente anterior proximal y se implanta un stent farmacoactivo exitoso. El ecocardiograma muestra FEVI de 38 % sin insuficiencia cardiaca clínica y su LDL basal es de 132 mg/dL. ¿Qué régimen de prevención secundaria al egreso es el correcto?",
                        "opciones": [
                            {
                                "t": "Doble antiagregación (AAS + P2Y12) por 12 meses + atorvastatina 80 mg/día (meta LDL <55 mg/dL) + betabloqueador oral + IECA + rehabilitación cardiaca y suspensión de tabaco",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Tratamiento integral óptimo: cubre protección del stent, estabilización de placa de alta intensidad y remodelado ventricular favorable por FEVI <=40 %.",
                            },
                            {
                                "t": "Monoterapia con clopidogrel por 1 mes y simvastatina 20 mg si el LDL supera 160 mg/dL",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligroso: suspender prematuramente la doble antiagregación provoca trombosis catastrófica del stent y una estatina de baja potencia no alcanza la meta de LDL <55 mg/dL.",
                            },
                            {
                                "t": "Aspirina + ibuprofeno diario para dolor pericárdico leve sin estatina ni IECA",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: los AINEs como el ibuprofeno incrementan eventos cardiovasculares y antagonizan la aspirina, y omitir IECA y estatina de alta intensidad empobrece el pronóstico.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Gracias a la fibrinólisis oportuna en menos de 20 minutos, la estrategia farmacoinvasiva dentro de las primeras 24 horas y la prevención secundaria completa, el paciente recupera función ventricular en el seguimiento y reanuda su vida activa sin reinfarto.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Insuficiencia cardiaca aguda y crónica
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b2-insuficiencia-cardiaca",
            "titulo": "Insuficiencia cardiaca aguda y crónica",
            "anio": "R1",
            "bloque": 2,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Clasificación por FEVI, perfiles hemodinámicos de Stevenson, descongestión en urgencias y terapia cuádruple en ICFEr",
            "minutos": 18,
            "preguntaInicial": "Una paciente de 67 años con insuficiencia cardiaca crónica y FEVI de 32 % (toma furosemida 40 mg VO cada 12 h) llega a urgencias con ortopnea, estertores bilaterales, edema hasta rodillas, PA 146/86 mmHg y extremidades tibias: ¿qué perfil de Stevenson presenta, qué dosis inicial de furosemida IV indicas y cómo verificas la respuesta descongestiva a las 2 horas?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La insuficiencia cardiaca (IC) representa la vía final común de múltiples cardiopatías y una de las principales causas de hospitalización y reingreso en Medicina Interna. Como residente de primer año debes dominar dos competencias esenciales: estabilizar al paciente descompensado en urgencias aplicando los perfiles hemodinámicos de Stevenson y la descongestión guiada por sodio urinario, e implementar tempranamente la terapia fundacional cuádruple que transforma la supervivencia en la insuficiencia cardiaca crónica.",
                "secciones": [
                    {
                        "titulo": "1. Definición universal, clasificación por FEVI y trayectoria clínica",
                        "rotulos": [
                            "Definición universal de insuficiencia cardiaca",
                            "Categorías por fracción de eyección (FEVI)",
                            "IC con FEVI mejorada y no suspensión",
                            "Estadios ACC/AHA y clase funcional NYHA",
                            "Búsqueda sistemática de la etiología subyacente",
                        ],
                        "puntos": [
                            "La definición universal establece que la insuficiencia cardiaca es un síndrome clínico caracterizado por síntomas típicos (disnea, ortopnea, disnea paroxística nocturna, fatiga) y/o signos (ingurgitación yugular, tercer ruido, estertores pulmonares, edema periférico) causados por una anomalía cardiaca estructural o funcional, corroborados por péptidos natriuréticos elevados o evidencia objetiva de congestión pulmonar o sistémica.",
                            "La clasificación según la fracción de eyección del ventrículo izquierdo (FEVI) medida por ecocardiografía transtorácica dirige la terapéutica basada en evidencia: IC con FEVI reducida (ICFEr, <=40 %), IC con FEVI ligeramente reducida (ICFEml, 41–49 %) e IC con FEVI preservada (ICFEp, >=50 % con evidencia de disfunción diastólica o presiones de llenado elevadas).",
                            "La IC con FEVI mejorada (previa <=40 % que logra un incremento >=10 puntos hasta >40 %) refleja remisión clínica y NO curación definitiva: el ensayo TRED-HF demostró recaída rápida en casi la mitad de los pacientes al retirar el tratamiento, por lo que los cuatro pilares fundacionales deben mantenerse indefinidamente.",
                            "Complementa siempre la valoración con la clase funcional NYHA (I sin limitación, II síntomas con esfuerzo ordinario, III con esfuerzos menores y IV en reposo) y los estadios ACC/AHA (A en riesgo, B pre-IC estructural asintomática, C IC sintomática y D IC avanzada refractaria).",
                            "Diagnosticar IC nunca termina el abordaje: investiga siempre la etiología causal —cardiopatía isquémica (causa más común de ICFEr), cardiopatía hipertensiva, valvulopatías, miocardiopatías dilatadas o infiltrativas (amiloidosis cardiaca en ICFEp con hipertrofia discordante y túnel carpiano bilateral), taquicardiomiopatía o toxicidad por alcohol/quimioterapia— porque el manejo etiológico cambia el pronóstico.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-ic-remodelado.png",
                            "Remodelado ventricular excéntrico en ICFEr frente a hipertrofia y rigidez diastólica en ICFEp con congestión pulmonar.",
                        ),
                    },
                    {
                        "titulo": "2. Biomarcadores (BNP/NT-proBNP), imagen y precipitantes agudos",
                        "rotulos": [
                            "Umbrales de exclusión en agudo y crónico",
                            "Cortes por edad de NT-proBNP y efecto del ARNI",
                            "Causas de falsos negativos y positivos",
                            "Valor de la ecocardiografía y POCUS pulmonar",
                            "Búsqueda de precipitantes agudos (CHAMPIT)",
                        ],
                        "puntos": [
                            "Los péptidos natriuréticos (BNP y NT-proBNP) destacan por su elevadísimo valor predictivo negativo: en urgencias, BNP <100 pg/mL o NT-proBNP <300 pg/mL prácticamente descartan IC aguda como causa de la disnea; en escenario crónico ambulatorio los puntos de corte de exclusión son aún menores (BNP <35 pg/mL o NT-proBNP <125 pg/mL).",
                            "Para confirmar IC aguda con alta especificidad, el NT-proBNP emplea umbrales ajustados por edad: >450 pg/mL (<50 años), >900 pg/mL (50–75 años) y >1,800 pg/mL (>75 años). Recuerda que en pacientes tratados con sacubitrilo/valsartán (ARNI), la inhibición de neprilisina eleva artificialmente el BNP, por lo que el seguimiento bioquímico se hace exclusivamente con NT-proBNP.",
                            "Interpreta los péptidos siempre en contexto clínico: la obesidad reduce falsamente los niveles de BNP y NT-proBNP (pudiendo hallarse concentraciones moderadas pese a congestión real), mientras que la enfermedad renal crónica, la fibrilación auricular, la edad avanzada, la sepsis y la TEP los elevan sin falla ventricular izquierda primaria.",
                            "El ecocardiograma transtorácico cuantifica FEVI, dimensiones, presiones de llenado (E/e') y valvulopatías. En urgencias, el POCUS complementa la exploración con gran sensibilidad: tres o más líneas B bilaterales confirman congestión intersticial mejor que los estertores, y una vena cava inferior >21 mm con colapso <50 % confirma presión venosa central elevada.",
                            "En toda descompensación aguda busca y corrige el factor desencadenante mediante el acrónimo CHAMPIT de la ESC: síndrome Coronario agudo, emergencia Hipertensiva, Arritmias (especialmente FA rápida), causa Mecánica aguda, tromboembolia Pulmonar, Infecciones y Taponamiento cardiaco, sumando mala adherencia dietética o farmacológica y consumo de AINEs.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 64 años con obesidad grado II (IMC 37 kg/m2) y tratamiento con sacubitrilo/valsartán llega a urgencias con disnea progresiva y líneas B bilaterales. ¿Qué péptido natriurético debes solicitar y qué sesgo impone su IMC?",
                            "respuesta": "Solicita NT-proBNP (nunca BNP, pues sacubitrilo lo eleva artificialmente al inhibir neprilisina) y considera que la obesidad suprime falsamente los péptidos natriuréticos, por lo que valores bajos-intermedios no excluyen congestión clínica.",
                        },
                        "figura": fig_svg(
                            "mi-r1-b2-svg-ic.svg",
                            "Algoritmo diagnóstico de IC: umbrales de BNP/NT-proBNP, perfiles de Stevenson y descongestión guiada por objetivos.",
                        ),
                    },
                    {
                        "titulo": "3. Perfiles hemodinámicos de Stevenson y evaluación clínica en urgencias",
                        "rotulos": [
                            "Evaluación de congestión (húmedo vs seco)",
                            "Evaluación de perfusión (caliente vs frío)",
                            "Perfil caliente y húmedo (el más frecuente)",
                            "Perfil frío y húmedo (choque cardiogénico)",
                            "Perfil frío y seco y perfil compensado",
                        ],
                        "puntos": [
                            "La clasificación de Stevenson a la cabecera del paciente define en dos minutos la fisiología de la IC aguda cruzando congestión y perfusión: los datos de congestión ('húmedo') incluyen ortopnea, disnea paroxística nocturna, ingurgitación yugular, reflujo hepatoyugular, estertores pulmonares, tercer ruido, ascitis, hepatomegalia congestiva y edema periférico bilateral.",
                            "Los signos de hipoperfusión tisular ('frío') no exigen hipotensión franca (un paciente puede permanecer con PA aparentemente conservada por vasoconstricción compensatoria): busca extremidades frías y sudorosas, llenado capilar >2–3 segundos, presión de pulso estrecha (<25 % de la PAS), oliguria (<0.5 mL/kg/h), confusión o somnolencia y elevación de lactato sérico con acidosis metabólica.",
                            "El perfil 'caliente y húmedo' corresponde al setenta a ochenta por ciento de los ingresos por IC aguda: el paciente está congestionado pero bien perfundido, por lo que el manejo se centra en descongestión eficaz con diuréticos de asa intravenosos y vasodilatadores IV (nitroglicerina o nitroprusiato) si la PAS supera 110 mmHg, especialmente en edema agudo pulmonar hipertensivo por redistribución vascular.",
                            "El perfil 'frío y húmedo' refleja bajo gasto cardiaco o choque cardiogénico (el escenario con mayor mortalidad intrahospitalaria): contraindica iniciar betabloqueadores y vasodilatadores agresivos; exige soporte inotrópico (dobutamina, milrinona o levosimendán) y vasopresor de primera línea (norepinefrina si PAS <90 mmHg), añadiendo diuréticos una vez restaurada una presión de perfusión renal adecuada y evaluando soporte circulatorio mecánico si es refractario.",
                            "El perfil 'frío y seco' traduce hipovolemia relativa o exceso previo de diuréticos en un ventrículo con reserva limitada y suele responder a un reto monitorizado de volumen (250 mL de cristaloide) reevaluando pulmones y perfusión antes de escalar a inotrópicos; finalmente, el perfil 'caliente y seco' representa al paciente compensado listo para optimizar y titular su terapia fundacional oral.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-ic.svg",
                            "Cuadrantes hemodinámicos de Stevenson para guiar diuréticos, vasodilatadores, inotrópicos y vasopresores en urgencias.",
                        ),
                    },
                    {
                        "titulo": "4. Manejo descongestivo en urgencias: furosemida IV, sodio urinario y VMNI",
                        "rotulos": [
                            "Dosis inicial de furosemida intravenosa",
                            "Monitoreo temprano con sodio urinario y diuresis",
                            "Bloqueo secuencial de la nefrona y resistencia diurética",
                            "Ventilación mecánica no invasiva en edema agudo pulmonar",
                            "Criterios de descongestión completa antes del alta",
                        ],
                        "puntos": [
                            "En IC aguda caliente-húmeda se administra diurético de asa por vía intravenosa porque el edema de pared intestinal reduce la absorción oral: inicia furosemida 20–40 mg IV en vírgenes a diurético, y en usuarios crónicos una dosis inicial IV de al menos 1 a 2 veces su dosis oral diaria previa (ej. si tomaba 40 mg VO c/12 h -> iniciar 80–160 mg IV en bolos divididos o infusión).",
                            "No esperes 24 horas para evaluar respuesta: mide sodio urinario en muestra aislada a las 2 horas (meta >50–70 mEq/L) y gasto urinario a las 6 horas (meta >100–150 mL/h). Si no se alcanzan estas metas, duplica de inmediato la dosis de furosemida IV.",
                            "Si persiste respuesta pobre (resistencia diurética por hipertrofia del túbulo distal), aplica bloqueo secuencial de la nefrona combinando el diurético de asa con una tiazida (clortalidona, hidroclorotiazida o metolazona) o acetazolamida IV (500 mg/día por 3 días, ensayo ADVOR), vigilando K+ y Mg2+. Un ascenso leve de creatinina (<0.3–0.5 mg/dL) con buena diuresis suele reflejar hemoconcentración y no debe llevar a suspender el diurético mientras persista congestión.",
                            "En edema agudo pulmonar cardiogénico con dificultad respiratoria (FR >25/min, SatO2 <90 % o hipercapnia), inicia tempranamente VMNI (CPAP o BiPAP) junto con nitroglicerina IV (si PAS >110 mmHg) y furosemida IV: recluta alvéolos, reduce precarga y poscarga, y disminuye significativamente la intubación y mortalidad (evitar morfina rutinaria).",
                            "Egresar a un paciente con congestión residual es el predictor más potente de reingreso y muerte a 30 días: confirma antes del alta euvolemia clínica (sin ortopnea, peso seco alcanzado, caída de NT-proBNP) y al menos 24 horas estables con diurético oral.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-ic-remodelado.png",
                            "Fisiopatología de la congestión venosa pulmonar y sistémica y respuesta terapéutica a diuréticos IV, vasodilatadores y VMNI.",
                        ),
                    },
                    {
                        "titulo": "5. Terapia fundacional cuádruple en ICFEr: los cuatro pilares que salvan vidas",
                        "rotulos": [
                            "Pilar 1: ARNI (lavado 36 h) o IECA",
                            "Pilar 2: Betabloqueadores basados en evidencia",
                            "Pilar 3: Antagonistas del receptor mineralocorticoide",
                            "Pilar 4: Inhibidores de SGLT2",
                            "Inicio simultáneo temprano y titulación (STRONG-HF)",
                        ],
                        "puntos": [
                            "En ICFEr (FEVI <=40 %) los cuatro pilares combinados reducen la mortalidad global en >60 %. El primer pilar es ARNI (sacubitrilo/valsartán, superior a enalapril en PARADIGM-HF) o IECA/ARA-II; al transicionar de un IECA a ARNI es obligatorio respetar un periodo de lavado estricto de 36 horas para evitar angioedema potencialmente mortal.",
                            "El segundo pilar lo integran exclusivamente betabloqueadores con evidencia en mortalidad: bisoprolol, carvedilol, metoprolol succinato y nebivolol. Se inician a dosis bajas en paciente estabilizado y euvolémico (nunca en choque o EAP activo), y se mantienen en descompensaciones leves caliente-húmedas.",
                            "El tercer pilar son los ARM (espironolactona o eplerenona, ensayos RALES y EMPHASIS-HF), que bloquean la fibrosis miocárdica y reducen muerte súbita, exigiendo monitoreo de K+ (<=5.0–5.5 mEq/L) y TFG (>=30 mL/min) en semanas 1, 4 y 12.",
                            "El cuarto pilar son los iSGLT2 (dapagliflozina o empagliflozina 10 mg/d, DAPA-HF y EMPEROR-Reduced), que reducen rápidamente hospitalizaciones y muerte cardiovascular tanto con diabetes como sin ella, en dosis única fija, con mínimo impacto tensional y seguros hasta TFG >=20 mL/min.",
                            "Tras el ensayo STRONG-HF y la actualización ESC 2023, se recomienda iniciar los cuatro pilares en dosis bajas antes del alta hospitalaria (una vez resuelta la congestión aguda) y titularlos rápidamente en consultas estrechas durante las primeras seis semanas vigilando PA, K+, creatinina y NT-proBNP.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 60 años con ICFEr (FEVI 30 %) toma enalapril, bisoprolol y espironolactona (PA 118/74, K+ 4.4, TFG 58). Se cambia enalapril a sacubitrilo/valsartán y se añade el cuarto pilar. ¿Qué precaución crítica aplicas al cambiar a ARNI y qué fármaco completa los cuatro pilares?",
                            "respuesta": "Suspender enalapril y esperar un lavado obligatorio >=36 horas antes de iniciar sacubitrilo/valsartán por riesgo de angioedema. El cuarto pilar faltante es un iSGLT2 (dapagliflozina o empagliflozina 10 mg/d), tenga o no diabetes.",
                        },
                        "figura": fig_svg(
                            "mi-r1-b2-svg-ic.svg",
                            "Los cuatro pilares fundacionales de la ICFEr (ARNI/IECA, betabloqueador, ARM e iSGLT2) y su inicio temprano pre-alta.",
                        ),
                    },
                    {
                        "titulo": "6. Manejo basado en evidencia en ICFEp e ICFEml, hierro IV y dispositivos",
                        "rotulos": [
                            "iSGLT2 como terapia Clase I en ICFEp e ICFEml",
                            "Control de congestión y comorbilidades en ICFEp",
                            "Reposición de ferropenia con hierro intravenoso",
                            "Indicaciones de DAI en prevención primaria",
                            "Terapia de resincronización cardiaca (TRC) y autocuidado",
                        ],
                        "puntos": [
                            "Tras los ensayos EMPEROR-Preserved y DELIVER, la actualización ESC 2023 otorga recomendación Clase I a los iSGLT2 (empagliflozina o dapagliflozina) tanto en ICFEp (>=50 %) como en ICFEml (41–49 %) para reducir hospitalizaciones por IC y muerte cardiovascular independientemente de la diabetes.",
                            "El manejo de la ICFEp se complementa con diuréticos de asa en dosis mínima efectiva para euvolemia, control estricto de hipertensión y fibrilación auricular, manejo del fenotipo obeso (beneficio sintomático de agonistas GLP-1) y consideración de ARM no esteroideos (finerenona, ensayo FINEARTS-HF).",
                            "La deficiencia de hierro (ferritina <100 ng/mL, o 100–299 ng/mL con saturación de transferrina <20 %) en pacientes sintomáticos con ICFEr o ICFEml debe corregirse con hierro INTRAVENOSO (carboximaltosa o derisomaltosa férrica), que mejora síntomas y reduce hospitalizaciones; el hierro oral es ineficaz.",
                            "Indica desfibrilador automático implantable (DAI) en prevención primaria en pacientes con ICFEr sintomática (NYHA II–III) cuya FEVI persista <=35 % tras >=3 meses de terapia óptima y expectativa de vida >1 año (esperando >=40 días tras un IAM).",
                            "Indica terapia de resincronización cardiaca (TRC, Clase I) si con FEVI <=35 % pese a terapia óptima existe ritmo sinusal y bloqueo de rama izquierda con QRS >=150 ms. Educa siempre en peso diario, vacunación anual y prohibición estricta de AINEs y glitazonas.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-coronario.png",
                            "Evaluación de etiología isquémica, dispositivos (DAI/TRC) y terapias específicas en ICFEr, ICFEml e ICFEp.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de perfiles hemodinámicos y terapia crónica en Insuficiencia Cardiaca",
                    "columnas": ["Escenario / Perfil", "Hallazgos clave", "Manejo inmediato / pilares", "Monitoreo crítico"],
                    "filas": [
                        ["Caliente y húmedo", "Congestión pulmonar/sistémica, buena perfusión", "Furosemida IV (>=1–2x VO) + nitroglicerina si PAS >110 + VMNI en EAP", "Na urinario a 2 h (>50–70 mEq/L) y diuresis a 6 h (>100–150 mL/h)"],
                        ["Frío y húmedo", "Congestión + hipoperfusión (lactato, oliguria, frialdad)", "Inotrópico (dobutamina) +/- norepinefrina; evitar BB inicial", "Lactato, gasto urinario, PAM >=65 mmHg, causa precipitante"],
                        ["ICFEr crónica (FEVI <=40 %)", "Disfunción sistólica ventricular izquierda", "4 pilares: ARNI/IECA + BB evidencia + ARM + iSGLT2", "K+, creatinina/TFG, PA, NT-proBNP, peso diario"],
                        ["ICFEp crónica (FEVI >=50 %)", "Disfunción diastólica / presiones llenado altas", "iSGLT2 (Clase I) + diuréticos si congestión + comorbilidades", "Signos de congestión, HTA, FA, peso corporal"],
                    ],
                },
                "banderas_rojas": [
                    "Cambiar directamente de un IECA a sacubitrilo/valsartán sin respetar las 36 horas de lavado obligatorio: alto riesgo de angioedema grave potencialmente fatal.",
                    "Iniciar un betabloqueador o administrar vasodilatadores agresivos en un paciente con perfil frío y húmedo (choque cardiogénico) o edema agudo pulmonar florido.",
                    "Utilizar dosis subóptimas de furosemida intravenosa (menores a la dosis oral diaria habitual del paciente) o egresar al paciente con congestión residual.",
                    "Suspender los cuatro pilares fundacionales en un paciente con ICFEr cuya FEVI mejoró a >40 % (ICFE mejorada): la recaída clínica y ventricular supera el 40 %.",
                ],
                "perlas": [
                    "En IC aguda caliente-húmeda inicia furosemida IV en dosis >=1–2x la dosis oral previa y evalúa respuesta a las 2 h con sodio urinario (>50–70 mEq/L) y a las 6 h con diuresis (>100–150 mL/h).",
                    "La VMNI temprana (CPAP o BiPAP) en el edema agudo pulmonar hipertensivo reduce la intubación endotraqueal y la mortalidad intrahospitalaria.",
                    "Recuerda el lavado obligatorio de 36 horas entre IECA y sacubitrilo/valsartán, y usa NT-proBNP (nunca BNP) para el seguimiento bioquímico de pacientes en ARNI.",
                    "Los cuatro pilares de la ICFEr (ARNI/IECA, betabloqueador basado en evidencia, ARM e iSGLT2) deben iniciarse tempranamente en dosis bajas antes del alta (STRONG-HF).",
                    "Los inhibidores de SGLT2 (empagliflozina o dapagliflozina) son recomendación Clase I tanto en ICFEr como en ICFEp e ICFEml, independientemente de la diabetes.",
                ],
            },
            "guion": {
                "entrada": "La insuficiencia cardiaca es el pan de cada día en Medicina Interna, tanto en la sala de urgencias con un paciente ahogándose en edema agudo pulmonar como en la consulta de seguimiento. Hoy dominarás cómo clasificarla por fracción de eyección, cómo leer el perfil hemodinámico de Stevenson en dos minutos, cómo descongestivar guiándote por el sodio urinario y cómo instaurar la terapia cuádruple que prolonga la vida.",
                "puentes": [
                    "Empecemos ordenando el panorama: la clasificación universal por FEVI y por qué una fracción de eyección recuperada no significa curación ni permiso para suspender fármacos.",
                    "Pasemos al laboratorio y la cabecera del paciente: cómo interpretar BNP y NT-proBNP evitando las trampas de la obesidad y el ARNI, y cómo rastrear precipitantes con CHAMPIT.",
                    "Ahora entremos a urgencias con los cuadrantes de Stevenson para separar al paciente caliente-húmedo del paciente frío-húmedo en choque cardiogénico.",
                    "Revisemos la descongestión moderna: dosis correcta de furosemida intravenosa, monitoreo a las dos horas con sodio urinario, bloqueo secuencial de la nefrona y ventilación no invasiva.",
                    "Avancemos a la terapia que transforma la sobrevida en ICFEr: los cuatro pilares fundacionales y la estrategia de inicio rápido antes del alta hospitalaria.",
                    "Cerramos con la insuficiencia cardiaca con FEVI preservada, el papel Clase I de los iSGLT2, el hierro intravenoso y las indicaciones de DAI y resincronización.",
                ],
                "cierre": "Llévate esta hoja de ruta: define el perfil de Stevenson y busca el precipitante, descongestiva midiendo sodio urinario y diuresis temprana, no egreses con congestión residual e instaura cuanto antes los cuatro pilares en ICFEr y los iSGLT2 en todo el espectro de FEVI. Practícalo ahora en el caso clínico.",
            },
            "guias": [
                {"nombre": "2023 Focused Update of the 2021 ESC Guidelines for the Diagnosis and Treatment of Acute and Chronic Heart Failure (Eur Heart J 2023)", "anio": 2023, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Focused-Update-on-Heart-Failure-Guidelines"},
                {"nombre": "2022 AHA/ACC/HFSA Guideline for the Management of Heart Failure (Circulation 2022)", "anio": 2022, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001063"},
                {"nombre": "STRONG-HF Trial — Safety, Tolerability and Efficacy of Up-titration of Guideline-Directed Medical Therapies for Acute Heart Failure (Lancet 2022)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/36351456/"},
                {"nombre": "ADVOR Trial — Acetazolamide in Acute Decompensated Heart Failure with Volume Overload (NEJM 2022)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/36027559/"},
            ],
            "tarjetas": [
                card("¿Cómo se clasifica la insuficiencia cardiaca según la FEVI?", "ICFEr: FEVI <=40 %. ICFEml: FEVI 41–49 %. ICFEp: FEVI >=50 %. ICFE mejorada: previa <=40 % que aumenta >=10 puntos a >40 %."),
                card("¿Qué umbrales de BNP y NT-proBNP descartan insuficiencia cardiaca aguda en urgencias?", "BNP <100 pg/mL o NT-proBNP <300 pg/mL (en escenario crónico ambulatorio: BNP <35 pg/mL o NT-proBNP <125 pg/mL)."),
                card("¿Qué condición común produce niveles FALSAMENTE BAJOS de BNP y NT-proBNP?", "La obesidad (IMC elevado aumenta la depuración y suprime la síntesis de péptidos natriuréticos)."),
                card("¿Qué biomarcador debe usarse para dar seguimiento a un paciente que toma sacubitrilo/valsartán (ARNI) y por qué?", "NT-proBNP, porque el sacubitrilo inhibe la neprilisina y eleva artificialmente los niveles séricos de BNP."),
                card("¿Qué representan los cuatro perfiles hemodinámicos de Stevenson en IC aguda?", "Cruzan congestión (húmedo vs seco) y perfusión (caliente vs frío): caliente-húmedo (más común), frío-húmedo (bajo gasto/choque), frío-seco y caliente-seco."),
                card("¿Qué dosis inicial de furosemida IV se indica en un paciente con IC aguda que ya tomaba diurético oral crónico?", "Al menos 1 a 2 veces su dosis oral diaria total (en vírgenes a diurético de asa: 20 a 40 mg IV en bolo)."),
                card("¿Qué metas tempranas confirman buena respuesta a la furosemida IV en urgencias?", "Sodio urinario >50–70 mEq/L a las 2 horas y gasto urinario >100–150 mL/hora en las primeras 6 horas; si no se cumplen, doblar la dosis."),
                card("¿Qué fármacos se añaden en resistencia diurética para lograr bloqueo secuencial de la nefrona?", "Un diurético tiazídico/tiazida-like (clortalidona, hidroclorotiazida o metolazona) o acetazolamida IV (500 mg/día por 3 días, ensayo ADVOR)."),
                card("¿Cuáles son los cuatro pilares fundacionales de la ICFEr?", "1) ARNI (sacubitrilo/valsartán) o IECA; 2) Betabloqueador basado en evidencia (bisoprolol, carvedilol, metoprolol succinato, nebivolol); 3) ARM (espironolactona/eplerenona); 4) iSGLT2 (dapagliflozina/empagliflozina)."),
                card("¿Qué periodo de lavado obligatorio debe respetarse al cambiar de un IECA a sacubitrilo/valsartán?", "Al menos 36 horas sin IECA antes de la primera dosis de sacubitrilo/valsartán para prevenir angioedema grave."),
                card("¿Qué clase farmacológica tiene recomendación Clase I para reducir hospitalizaciones y muerte CV en ICFEp (>=50 %)?", "Los inhibidores de SGLT2 (empagliflozina o dapagliflozina), independientemente de si el paciente tiene diabetes o no."),
                card("¿Qué vía de reposición de hierro es eficaz en pacientes con ICFEr/ICFEml sintomática y deficiencia de hierro?", "Hierro INTRAVENOSO (carboximaltosa o derisomaltosa férrica); el hierro oral no mejora capacidad funcional ni hospitalizaciones en IC."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 70 años con ICFEr crónica (FEVI 34 %, furosemida oral 40 mg c/12 h) ingresa por ortopnea y anasarca. PA 148/88 mmHg, FC 94 lpm, extremidades tibias, estertores bibasales. ¿Cuál es su perfil de Stevenson y la dosis inicial correcta de furosemida IV?",
                    [
                        "Frío y húmedo; iniciar dobutamina antes de cualquier diurético",
                        "Caliente y seco; aumentar únicamente bisoprolol oral",
                        "Caliente y húmedo; iniciar furosemida IV en dosis >=80 mg (1 a 2 veces su dosis oral diaria) y evaluar sodio urinario a las 2 horas",
                        "Caliente y húmedo; iniciar furosemida 20 mg IV cada 24 horas para no dañar el riñón",
                    ],
                    2,
                    "Presenta congestión con buena perfusión (caliente-húmedo). La dosis IV inicial en usuarios crónicos debe ser al menos 1–2 veces su dosis diaria oral previa (>=80 mg) con evaluación de Na urinario a las 2 horas.",
                ),
                preg(
                    "Dos horas después de un bolo de 80 mg IV de furosemida en un paciente con IC aguda caliente-húmeda, el sodio urinario reporta 32 mEq/L y la diuresis acumulada es de 70 mL. ¿Cuál es la conducta recomendada por las guías ESC?",
                    [
                        "Esperar 24 horas para evaluar el balance hídrico completo",
                        "Duplicar la dosis de furosemida IV (y considerar añadir tiazida o acetazolamida si persiste respuesta insuficiente)",
                        "Suspender el diurético y administrar 1 litro de solución salina",
                        "Cambiar inmediatamente a furosemida oral 20 mg",
                    ],
                    1,
                    "Un sodio urinario <50–70 mEq/L a las 2 h o diuresis <100–150 mL/h demuestra respuesta descongestiva insuficiente y obliga a duplicar la dosis de furosemida IV y escalar a bloqueo secuencial si es necesario.",
                ),
                preg(
                    "Una paciente de 74 años ingresa con edema agudo pulmonar hipertensivo: PA 192/106 mmHg, FR 32/min, SatO2 85 %, uso de músculos accesorios y estertores hasta vértices. ¿Qué combinación inicial reduce más la necesidad de intubación y la mortalidad?",
                    [
                        "Ventilación mecánica no invasiva (CPAP/BiPAP) + nitroglicerina IV + furosemida IV",
                        "Morfina IV en bolos repetidos + oxígeno en puntas nasales a 2 L/min",
                        "Metoprolol IV 5 mg cada 5 minutos + solución salina",
                        "Digoxina IV + observación en sala de espera",
                    ],
                    0,
                    "En EAP hipertensivo con dificultad respiratoria, la VMNI temprana junto con nitroglicerina IV y furosemida IV revierte la congestión y reduce intubación y mortalidad.",
                ),
                preg(
                    "Un paciente de 62 años con ICFEr (FEVI 28 %) ingresa con disnea, ingurgitación yugular, extremidades frías y marmóreas, llenado capilar de 5 segundos, PA 84/56 mmHg, lactato 4.8 mmol/L y oliguria. ¿Qué fármaco está CONTRAINDICADO en esta fase aguda y cuál es la prioridad?",
                    [
                        "Contraindicada la norepinefrina; iniciar carvedilol a dosis plenas",
                        "Contraindicado iniciar betabloqueadores o vasodilatadores agresivos; priorizar soporte inotrópico/vasopresor (norepinefrina + dobutamina) y tratar la causa precipitante",
                        "Contraindicado el ecocardiograma; solo dar furosemida oral",
                        "Contraindicado el oxígeno; administrar diltiazem IV",
                    ],
                    1,
                    "El paciente está en perfil frío y húmedo (choque cardiogénico): los betabloqueadores y vasodilatadores empeoran el colapso; requiere soporte vasopresor/inotrópico y corrección del precipitante.",
                ),
                preg(
                    "¿Cuál de los siguientes betabloqueadores NO forma parte de los agentes basados en evidencia recomendados para reducir mortalidad en la ICFEr?",
                    [
                        "Bisoprolol",
                        "Carvedilol",
                        "Metoprolol succinato de liberación prolongada",
                        "Atenolol",
                    ],
                    3,
                    "Solo bisoprolol, carvedilol, metoprolol succinato y nebivolol han demostrado reducción de mortalidad en ICFEr; el atenolol no debe usarse con este fin.",
                ),
                preg(
                    "Un hombre de 58 años con diagnóstico de ICFEr hace 18 meses (FEVI inicial 31 %) ha seguido disciplinadamente sus cuatro pilares (sacubitrilo/valsartán, carvedilol, espironolactona y dapagliflozina). Hoy está asintomático y su ecocardiograma reporta FEVI de 52 %. ¿Qué debes hacer con su tratamiento?",
                    [
                        "Mantener de forma indefinida la terapia fundacional cuádruple, explicándole que se trata de IC con FEVI mejorada y no de curación definitiva",
                        "Suspender los cuatro fármacos porque su corazón ya es normal",
                        "Suspender sacubitrilo/valsartán y carvedilol y dejar solo aspirina",
                        "Cambiar toda la terapia por diltiazem",
                    ],
                    0,
                    "El ensayo TRED-HF demostró que suspender la terapia fundacional en IC con FEVI mejorada produce recaída en ~40 % de los pacientes en pocos meses; los cuatro pilares deben continuarse.",
                ),
                preg(
                    "Una mujer de 76 años con hipertensión de larga evolución, obesidad y disnea de esfuerzos tiene ecocardiograma con FEVI de 58 %, hipertrofia concéntrica, aurícula izquierda dilatada, relación E/e' de 16 y NT-proBNP de 780 pg/mL; HbA1c de 5.6 % (no diabética). ¿Qué fármaco tiene indicación Clase I para reducir hospitalizaciones por IC?",
                    [
                        "Digoxina en dosis altas",
                        "Empagliflozina o dapagliflozina (iSGLT2)",
                        "Verapamilo de liberación inmediata",
                        "Ivabradina",
                    ],
                    1,
                    "Los iSGLT2 (empagliflozina o dapagliflozina) tienen recomendación Clase I en ICFEp para reducir muerte cardiovascular y hospitalizaciones por IC, tengan o no diabetes.",
                ),
                preg(
                    "Un paciente de 65 años con ICFEr sintomática (NYHA III) tras 6 meses de terapia cuádruple óptima persiste con FEVI de 30 %, ritmo sinusal y bloqueo de rama izquierda del haz de His con QRS de 162 ms. ¿Qué dispositivo está indicado con recomendación Clase I?",
                    [
                        "Marcapasos unicameral ventricular (VVI) aislado",
                        "Terapia de resincronización cardiaca con desfibrilador (TRC-D)",
                        "Filtro de vena cava inferior",
                        "Ningún dispositivo, solo aumentar furosemida",
                    ],
                    1,
                    "Con FEVI <=35 % tras >=3 meses de terapia óptima, ritmo sinusal y BRIHH con QRS >=150 ms, la TRC (combinada con DAI si cumple criterios de prevención primaria) tiene indicación Clase I.",
                ),
            ],
            "caso": {
                "titulo": "Descompensación caliente-húmeda y optimización de la terapia fundacional cuádruple",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en urgencias a un hombre de 66 años con cardiopatía isquémica previa y FEVI de 34 %. Toma enalapril 10 mg c/12 h, bisoprolol 5 mg/d y furosemida 40 mg VO cada 24 h (sin ARM ni iSGLT2). Acude por 5 días de ortopnea y aumento de 4 kg de peso tras abandonar la dieta hiposódica. PA 144/84 mmHg, FC 86 lpm, FR 24/min, SatO2 93 %, extremidades tibias, ingurgitación yugular +++, estertores bibasales y edema maleolar bilateral. ¿Cuál es tu clasificación inicial y orden terapéutica inmediata?",
                        "opciones": [
                            {
                                "t": "Perfil caliente y húmedo: iniciar furosemida 80 mg IV en bolo (2x su dosis oral diaria), mantener bisoprolol al no haber choque, descartar SCA/precipitantes y medir sodio urinario a las 2 horas y diuresis a las 6 horas",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Manejo excelente: clasifica correctamente el perfil caliente-húmedo, usa una dosis IV adecuada (>=1–2x VO), no suspende el betabloqueador sin razón y monitorea respuesta descongestiva temprana.",
                            },
                            {
                                "t": "Perfil frío y húmedo: suspender bisoprolol e iniciar dobutamina en infusión continua",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error de perfil: el paciente tiene extremidades tibias y PA 144/84 mmHg (bien perfundido); iniciar inotrópicos sin hipoperfusión aumenta arritmias y mortalidad.",
                            },
                            {
                                "t": "Dar furosemida 40 mg VO y citarlo a consulta externa en 1 semana",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Insuficiente: la congestión aguda con edema intestinal limita la absorción oral y requiere descongestión intravenosa monitorizada.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "A las 2 horas del primer bolo de 80 mg IV de furosemida, el sodio urinario resulta en 38 mEq/L y la diuresis acumulada es de 90 mL (45 mL/h). Sus electrolitos muestran K+ 4.3 mEq/L, Na+ 136 mEq/L y creatinina 1.2 mg/dL (basal 1.1). ¿Qué ajuste descongestivo realizas ahora?",
                        "opciones": [
                            {
                                "t": "Suspender furosemida por temor a elevar la creatinina a 1.3 mg/dL",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error frecuente: la creatinina apenas varió y el paciente sigue congestionado; suspender el diurético perpetúa la congestión venosa renal y empeora la función renal.",
                            },
                            {
                                "t": "Duplicar la dosis de furosemida IV (160 mg) y considerar añadir bloqueo secuencial de la nefrona (acetazolamida 500 mg IV o una tiazida) vigilando electrolitos y diuresis",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Conducta basada en guías ESC y ADVOR: el sodio urinario <50–70 mEq/L identifica respuesta insuficiente a tiempo para intensificar la descongestión.",
                            },
                            {
                                "t": "Administrar albúmina al 25 % y suspender la medición de gasto urinario",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Sin respaldo rutinario: en resistencia diurética con albúmina normal la estrategia demostrada es escalar dosis de asa y añadir bloqueo secuencial.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tras 4 días de descongestión exitosa el paciente alcanza su peso seco sin ortopnea ni estertores, con PA 122/74 mmHg, FC 72 lpm, K+ 4.1 mEq/L y TFG 56 mL/min. Antes del egreso quieres optimizar su terapia fundacional para ICFEr según STRONG-HF y ESC 2023. ¿Qué plan es el correcto?",
                        "opciones": [
                            {
                                "t": "Iniciar dapagliflozina 10 mg/d y espironolactona 25 mg/d antes del alta, mantener bisoprolol, y planear la transición de enalapril a sacubitrilo/valsartán respetando un lavado estricto de 36 horas, con control de K+ y creatinina en 1–2 semanas",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente medicina interna: completa los cuatro pilares tempranamente antes del egreso con el lavado seguro de 36 h para ARNI y seguimiento estrecho de laboratorio.",
                            },
                            {
                                "t": "Cambiar enalapril a sacubitrilo/valsartán en la misma mañana sin periodo de lavado y esperar 6 meses antes de agregar iSGLT2",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Doble error: omitir las 36 horas de lavado entre IECA y ARNI conlleva alto riesgo de angioedema grave, y retrasar los iSGLT2 desperdicia su beneficio temprano.",
                            },
                            {
                                "t": "Egresar solo con furosemida oral en dosis altas y suspender bisoprolol para evitar fatiga",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inaceptable: los diuréticos alivian síntomas pero no reducen mortalidad; retirar los pilares fundacionales condena al paciente a rehospitalización rápida.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con la descongestión guiada por sodio urinario y la instauración temprana de los cuatro pilares fundacionales más seguimiento estrecho a las dos semanas, el paciente mejora a clase funcional NYHA I y permanece libre de reingresos durante el año siguiente.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Arritmias frecuentes en piso y urgencias
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b2-arritmias-frecuentes",
            "titulo": "Arritmias frecuentes en piso y urgencias",
            "anio": "R1",
            "bloque": 2,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Manejo de fibrilación auricular (frecuencia, ritmo y anticoagulación), taquicardias supraventriculares, WPW y bradiarritmias",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 32 años ingresa a urgencias por palpitaciones súbitas y mareo; su PA es de 112/70 mmHg y el electrocardiograma muestra una taquicardia irregularmente irregular a 210 lpm con complejos QRS anchos de morfología y anchura cambiantes: ¿por qué estaría estrictamente prohibido administrar adenosina, diltiazem o amiodarona y cuál es el manejo seguro?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las arritmias cardiacas figuran entre los motivos más frecuentes de llamado al residente de primer año en el piso de Medicina Interna y en urgencias. Ante un monitor acelerado o bradicárdico, el orden clínico evita errores fatales: primero evalúa siempre la estabilidad hemodinámica del paciente, después clasifica el trazo electrocardiográfico (fibrilación auricular, TSV regular, FA preexcitada o bloqueo AV) y aplica la terapia eléctrica, farmacológica y antitrombótica exacta.",
                "secciones": [
                    {
                        "titulo": "1. Evaluación hemodinámica inmediata y principio de cardioversión sincronizada",
                        "rotulos": [
                            "Cinco signos universales de inestabilidad",
                            "Cardioversión eléctrica sincronizada inmediata",
                            "Sincronización sobre onda R y sedación breve",
                            "Anticoagulación inmediata sin retrasar en FA inestable",
                            "Búsqueda sistemática de disparadores reversibles",
                        ],
                        "puntos": [
                            "Antes de discutir el nombre fino de una arritmia compleja, tu primera pregunta siempre es si el paciente está estable o inestable: la inestabilidad hemodinámica se define por hipotensión o choque, alteración aguda del estado mental, signos de hipoperfusión periférica, dolor torácico isquémico o insuficiencia cardiaca aguda con edema pulmonar atribuibles a la arritmia.",
                            "Frente a cualquier taquiarritmia con pulso e inestabilidad hemodinámica (FA con respuesta rápida inestable, flutter auricular, TSV o TV monomórfica con pulso), el tratamiento de elección inmediato es la cardioversión eléctrica SINCRONIZADA (120–200 J bifásico en FA; 50–100 J en TSV regular o flutter auricular).",
                            "Verifica siempre que el modo SINCRONIZADO (SYNC) esté activado con marcas visibles sobre cada onda R para evitar descargar sobre la onda T (fenómeno R sobre T y fibrilación ventricular); administra sedación y analgesia breves si el paciente está consciente sin demorar la descarga ante colapso inminente.",
                            "En una fibrilación auricular hemodinámicamente inestable JAMÁS retrases la cardioversión esperando un ecocardiograma transesofágico o tres semanas de anticoagulación: la prioridad es restaurar la perfusión, iniciando anticoagulación con heparina tan pronto como sea posible y continuándola mínimo cuatro semanas.",
                            "En paralelo a la estabilización de toda arritmia hospitalaria descarta y corrige disparadores reversibles frecuentes: hipokalemia, hipomagnesemia, hipoxemia, fiebre o sepsis, anemia aguda, isquemia miocárdica, hipertiroidismo, tromboembolia pulmonar, abstinencia alcohólica y simpaticomiméticos.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-arritmias.svg",
                            "Algoritmo de evaluación hemodinámica y manejo inicial de fibrilación auricular, TSV y bradiarritmias.",
                        ),
                    },
                    {
                        "titulo": "2. Fibrilación auricular: control de frecuencia vs ritmo y regla de las 48 horas",
                        "rotulos": [
                            "Diagnóstico ECG y marco AF-CARE (ESC 2024)",
                            "Control de frecuencia según fracción de eyección",
                            "Control de ritmo y selección del antiarrítmico",
                            "Regla de las 48 horas y ecocardiograma transesofágico",
                            "Anticoagulación obligatoria post-cardioversión",
                        ],
                        "puntos": [
                            "La fibrilación auricular (FA) se diagnostica por intervalos RR irregularmente irregulares, ausencia de ondas P definidas y línea basal fibrilatoria (ondas f). La guía ESC 2024 organiza su manejo con el marco AF-CARE: control de Comorbilidades, prevención de EVC mediante Anticoagulación, control de Frecuencia o Ritmo y Evaluación periódica.",
                            "Para control de frecuencia en FA estable, la meta inicial laxa es <110 lpm en reposo (ensayo RACE II; <80 lpm si persisten síntomas o sospecha de taquicardiomiopatía). Si FEVI >40 % emplea betabloqueadores o calcioantagonistas no dihidropiridínicos (diltiazem/verapamilo); si FEVI <=40 %, los calcioantagonistas no-DHP están CONTRAINDICADOS por inotropismo negativo y se usan betabloqueadores y/o digoxina (o amiodarona IV de rescate).",
                            "El control de ritmo temprano (ensayo EAST-AFNET 4) mejora síntomas y pronóstico en pacientes seleccionados, jóvenes, muy sintomáticos o con IC asociada. Para cardioversión farmacológica usa flecainida o propafenona SOLO en ausencia absoluta de cardiopatía estructural o isquémica; si existe cardiopatía estructural o ICFEr, el antiarrítmico seguro es amiodarona.",
                            "Antes de una cardioversión electiva en FA estable aplica la regla de las 48 horas (con precaución adicional entre 24 y 48 h en alto riesgo según ESC 2024): si la duración está documentada con certeza <48 h o existe anticoagulación terapéutica continua >=3 semanas, se puede cardiovertir; si dura >=48 h o es incierta sin 3 semanas de anticoagulación, realiza un ecocardiograma transesofágico (ETE) para descartar trombo en orejuela izquierda o anticoagula 3 semanas antes.",
                            "Debido al aturdimiento mecánico auricular temporal tras recuperar el ritmo sinusal, todo paciente cardiovertido requiere anticoagulación terapéutica durante al menos cuatro semanas posteriores, manteniéndola indefinidamente si su riesgo tromboembólico lo amerita (nunca suspender anticoagulación solo por haber regresado a ritmo sinusal).",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-fa-conduccion.png",
                            "Focos ectópicos en venas pulmonares, conducción irregular a través del nodo AV y estasis en orejuela izquierda durante la fibrilación auricular.",
                        ),
                    },
                    {
                        "titulo": "3. Anticoagulación en FA: CHA2DS2-VASc / CHA2DS2-VA, HAS-BLED y ACODs vs warfarina",
                        "rotulos": [
                            "CHA2DS2-VASc y actualización CHA2DS2-VA",
                            "Interpretación correcta de HAS-BLED",
                            "ACODs de primera línea y ajuste de dosis",
                            "Indicaciones obligatorias de warfarina (FA valvular)",
                            "Manejo de sangrado mayor y reversión",
                        ],
                        "puntos": [
                            "La indicación de anticoagulación crónica depende del riesgo tromboembólico del paciente y NO del patrón temporal de la FA (paroxística, persistente o permanente conllevan riesgo embólico comparable): CHA2DS2-VASc —Insuficiencia cardiaca, Hipertensión, Edad >=75 (2), Diabetes, EVC/AIT (2), enfermedad Vascular, Edad 65–74 y Sexo femenino— y la actualización simplificada sin sexo CHA2DS2-VA de la guía ESC 2024 establecen indicación Clase I de anticoagulación oral con puntaje >=2 y sugieren considerarla (Clase IIa) con puntaje de 1.",
                            "La escala HAS-BLED (hipertensión no controlada, función renal o hepática anormal, EVC, sangrado previo, INR lábil, edad >65 años y fármacos como AINEs o consumo de alcohol) estima el riesgo hemorrágico; recuerda que un puntaje >=3 NUNCA contraindica por sí solo la anticoagulación, sino que obliga a identificar y corregir todos los factores modificables y vigilar más de cerca al paciente.",
                            "En la fibrilación auricular no valvular, los ACODs (apixabán, rivaroxabán, edoxabán y dabigatrán) son primera línea sobre la warfarina por ofrecer eficacia igual o superior con aproximadamente cincuenta por ciento menos hemorragia intracraneal y sin necesidad de INR rutinario; verifica siempre la depuración de creatinina por Cockcroft-Gault y ajusta la dosis únicamente bajo criterios formales (por ejemplo, apixabán 2.5 mg c/12 h solo si cumple >=2 de: edad >=80 años, peso <=60 kg o creatinina >=1.5 mg/dL).",
                            "Los ACODs están ESTRICTAMENTE CONTRAINDICADOS en dos escenarios donde la warfarina (meta de INR 2.0–3.0, o 2.5–3.5 según tipo y posición de prótesis) sigue siendo obligatoria: estenosis mitral moderada a grave (ensayo INVICTUS) y prótesis valvulares cardiacas mecánicas (ensayo RE-ALIGN). Asimismo, la aspirina en monoterapia ya no se recomienda para prevenir EVC por FA.",
                            "Ante hemorragia mayor amenazante para la vida bajo anticoagulación, además de suspender el fármaco, dar soporte hemodinámico y controlar el sitio sangrante, aplica reversión específica: concentrado de complejo protrombínico de cuatro factores (CCP4F) más vitamina K IV en warfarina, idarucizumab en dabigatrán, y andexanet alfa o CCP4F en inhibidores del factor Xa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 69 años con FA paroxística, hipertensión, IC (FEVI 45 %) y úlcera gástrica curada hace 3 años tiene CrCl 62 mL/min, sin valvulopatía mitral ni válvula mecánica, y HAS-BLED de 3. ¿Debe anticoagularse y con qué fármaco?",
                            "respuesta": "Sí: tiene CHA2DS2-VA de 3 (indicación Clase I). Un HAS-BLED de 3 no prohíbe anticoagular, sino obliga a indicar IBP y evitar AINEs; se prefiere un ACOD como apixabán 5 mg c/12 h por su favorable perfil gastrointestinal.",
                        },
                        "figura": fig_png(
                            "mi-r1-nb3-b2-ic-remodelado.png",
                            "Interacción bidireccional entre fibrilación auricular e insuficiencia cardiaca: control de frecuencia seguro y prevención de cardioembolismo.",
                        ),
                    },
                    {
                        "titulo": "4. Taquicardias supraventriculares regulares (TSV): Valsalva modificada y adenosina",
                        "rotulos": [
                            "Mecanismos de TSV regular de QRS estrecho",
                            "Maniobra de Valsalva modificada (REVERT)",
                            "Protocolo correcto de adenosina 6-12 mg IV",
                            "Segunda línea en TSV estable refractaria",
                            "Desenmascaramiento de flutter auricular 2:1",
                        ],
                        "puntos": [
                            "Las TSV regulares de QRS estrecho (<120 ms) de inicio y fin súbitos corresponden habitualmente a taquicardia por reentrada nodal AV (TRNAV, ~60 %, ondas P retrógradas ocultas o pseudo-r' en V1) o reentrada AV ortodrómica a través de una vía accesoria (TRAV, ~30 %).",
                            "En el paciente hemodinámicamente estable, el primer paso es la maniobra de Valsalva modificada validada en el ensayo REVERT: soplar contra una jeringa a 40 mmHg durante 15 segundos en posición semisentada (45°), seguido inmediatamente de decúbito supino plano y elevación pasiva de piernas a 45° por 15 segundos adicionales (eleva la reversión a ~43 % frente a ~17 % de la técnica estándar).",
                            "Si falla la maniobra vagal, el fármaco de primera línea es adenosina 6 mg IV en bolo ultra-rápido por vena gruesa proximal seguido de flush inmediato de 20 mL de solución salina, bajo registro ECG continuo y con desfibrilador listo; si no revierte en 1–2 minutos se aplica una segunda dosis de 12 mg IV (reducir a 3 mg en trasplante cardiaco, vía central o uso de dipiridamol; precaución en asma grave descompensada).",
                            "Si la TSV regular de QRS estrecho persiste tras adenosina bien aplicada (y se descarta preexcitación), se escala a bloqueadores del nodo AV intravenosos como diltiazem, verapamilo o un betabloqueador IV, o cardioversión sincronizada ante intolerancia clínica.",
                            "Ante una taquicardia regular de QRS estrecho clavada cerca de 150 lpm, sospecha siempre flutter auricular con conducción 2:1: aunque la adenosina no lo revierte, el bloqueo nodal transitorio desenmascara las ondas F en 'dientes de sierra' en II, III y aVF orientando la anticoagulación igual que en FA.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-fa-conduccion.png",
                            "Circuitos de reentrada nodal AV y vías accesorias responsables de las taquicardias supraventriculares paroxísticas.",
                        ),
                    },
                    {
                        "titulo": "5. Trampa letal en urgencias: fibrilación auricular preexcitada (síndrome de WPW)",
                        "rotulos": [
                            "Reconocimiento ECG de la FA preexcitada ('FBI')",
                            "Prohibición absoluta de bloqueadores del nodo AV",
                            "Manejo seguro: cardioversión o procainamida IV",
                            "Regla de oro ante taquicardia regular de QRS ancho",
                            "Tratamiento curativo con ablación por catéter",
                        ],
                        "puntos": [
                            "En el síndrome de Wolff-Parkinson-White (haz de Kent con PR corto y onda delta en sinusal), la aparición de FA produce una taquicardia muy rápida (>200–250 lpm), de QRS ancho, irregularmente irregular y con morfología y anchura cambiantes latido a latido, resumida en la regla 'FBI' (Fast, Broad, Irregular).",
                            "Están ESTRICTAMENTE CONTRAINDICADOS todos los fármacos bloqueadores del nodo AV: adenosina, diltiazem, verapamilo, betabloqueadores, digoxina y amiodarona IV, porque suprimen el freno nodal y desvían sin filtro todos los impulsos auriculares caóticos por la vía accesoria desencadenando fibrilación ventricular letal.",
                            "El tratamiento más rápido y seguro es la cardioversión eléctrica sincronizada inmediata (obligatoria ante inestabilidad o mínima duda hemodinámica), o procainamida IV (o ibutilida IV) si el paciente se encuentra completamente estable.",
                            "Recuerda la regla complementaria: toda taquicardia REGULAR de QRS ancho (>120 ms) en adultos, especialmente con cardiopatía estructural, debe tratarse como taquicardia ventricular (cardioversión si inestable; amiodarona o procainamida IV si estable, evitando verapamilo/diltiazem).",
                            "Todo paciente con WPW sintomático o episodio de FA preexcitada debe referirse a electrofisiología para ablación con radiofrecuencia de la vía accesoria, procedimiento curativo con tasas de éxito >95 %.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa un joven de 27 años con palpitaciones a 225 lpm, PA 108/68 mmHg y ECG con taquicardia irregular de QRS ancho con morfología cambiante. ¿Cuál es el diagnóstico, qué fármacos están prohibidos y qué tratamiento eliges?",
                            "respuesta": "FA preexcitada (WPW). Están prohibidos adenosina, diltiazem, verapamilo, betabloqueadores, digoxina y amiodarona IV por riesgo de fibrilación ventricular. Se indica cardioversión eléctrica sincronizada (o procainamida IV si estable).",
                        },
                        "figura": fig_svg(
                            "mi-r1-b2-svg-arritmias.svg",
                            "Reconocimiento de la FA preexcitada (WPW) y lista de bloqueadores AV estrictamente contraindicados.",
                        ),
                    },
                    {
                        "titulo": "6. Bradiarritmias sintomáticas y bloqueos auriculoventriculares en piso y urgencias",
                        "rotulos": [
                            "Clasificación ECG de bloqueos AV (1.°, 2.° y 3.°)",
                            "Diferencia pronóstica entre Mobitz I y Mobitz II",
                            "Atropina 1 mg IV y sus limitaciones anatómicas",
                            "Marcapasos transcutáneo y soporte cronotrópico",
                            "Descarte de causas reversibles y marcapasos definitivo",
                        ],
                        "puntos": [
                            "Diferencia los bloqueos AV con precisión en el trazo: 1.er grado (PR >200 ms constante con todas las P conducidas), 2.° grado Mobitz I o Wenckebach (alargamiento progresivo del PR hasta una P no conducida, habitualmente nodal con QRS estrecho), 2.° grado Mobitz II (PR fijo con ondas P bloqueadas de forma súbita, infranodal His-Purkinje con QRS generalmente ancho) y 3.er grado o completo (disociación AV total).",
                            "Mientras el Mobitz I asintomático suele ser benigno y transitorio, el Mobitz II y el BAV de tercer grado conllevan altísimo riesgo de progresar abruptamente a asistolia o síncope de Stokes-Adams y constituyen indicación de marcapasos.",
                            "En toda bradiarritmia inestable o sintomática la primera línea ACLS es atropina 1 mg IV en bolo cada 3 a 5 minutos (máximo total 3 mg), recordando que suele ser ineficaz en bloqueos infranodales (Mobitz II y BAV 3.° con QRS ancho) y en pacientes con corazón trasplantado.",
                            "Si falla la atropina —o desde el inicio ante BAV infranodal inestable— instala de inmediato marcapasos transcutáneo (con analgesia/sedación si consciente, confirmando captura eléctrica en el monitor Y captura mecánica por pulso femoral/carotídeo) o infusión puente de dopamina (5–20 mcg/kg/min) o adrenalina (2–10 mcg/min) hacia marcapasos transvenoso temporal.",
                            "Antes de decidir implante de marcapasos definitivo descarta y trata sistemáticamente causas reversibles: hiperkalemia grave (calcio IV y medidas hipokalemiantes), acumulación o sobredosis de betabloqueadores, calcioantagonistas no-DHP, digoxina o amiodarona, isquemia inferior aguda, hipotiroidismo grave e hipotermia.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-arritmias.svg",
                            "Clasificación de bloqueos AV (Mobitz I, Mobitz II y 3.er grado) y secuencia de rescate con atropina y marcapasos transcutáneo.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de urgencias para arritmias frecuentes en Medicina Interna",
                    "columnas": ["Arritmia", "Clínica / ECG clave", "Primera línea (estable)", "Alerta crítica / inestable"],
                    "filas": [
                        ["Fibrilación auricular", "RR irregularmente irregular, sin P", "Frecuencia <110: BB o diltiazem (FEVI >40 %); BB/digoxina (FEVI <=40 %)", "Inestable -> cardioversión sincronizada 120–200 J; >=48 h -> ETE"],
                        ["TSV regular (TRNAV/TRAV)", "QRS estrecho regular >150 lpm", "Valsalva modificada -> adenosina 6 mg y 12 mg IV rápidos + flush", "Inestable -> cardioversión sincronizada 50–100 J"],
                        ["FA preexcitada (WPW)", "QRS ancho irregular cambiante ('FBI')", "Cardioversión sincronizada o procainamida IV", "PROHIBIDOS adenosina, diltiazem, verapamilo, BB, digoxina, amiodarona"],
                        ["BAV Mobitz II / 3.er grado", "PR fijo con P bloqueadas / disociación AV", "Descartar K+/fármacos/isquemia; preparar marcapasos", "Inestable -> atropina 1 mg IV (suele fallar) -> marcapasos transcutáneo"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar adenosina, diltiazem, verapamilo, betabloqueadores, digoxina o amiodarona IV en una FA preexcitada (WPW): precipita fibrilación ventricular letal.",
                    "Prescribir ACODs (apixabán, rivaroxabán, dabigatrán, edoxabán) en pacientes con estenosis mitral moderada-grave o prótesis valvular mecánica: están contraindicados y requieren warfarina.",
                    "Usar diltiazem o verapamilo para control de frecuencia en una FA con ICFEr (FEVI <=40 %): empeoran la contractilidad y precipitan choque o edema pulmonar.",
                    "Confiar en que la atropina resolverá un bloqueo AV Mobitz II o completo con QRS ancho sin tener listos el marcapasos transcutáneo o la infusión de adrenalina/dopamina.",
                ],
                "perlas": [
                    "Ante cualquier taquiarritmia con pulso e inestabilidad hemodinámica, la respuesta siempre es cardioversión eléctrica sincronizada inmediata.",
                    "En FA estable, usa CHA2DS2-VA (>=2 Clase I) para anticoagular, corrige los factores de HAS-BLED sin negar anticoagulación, y prefiere ACODs salvo estenosis mitral moderada-grave o válvula mecánica (warfarina).",
                    "Respeta la regla de las 48 horas antes de cardiovertir una FA electiva (ETE o 3 semanas de anticoagulación si >=48 h o incierta) y anticoagula al menos 4 semanas después del procedimiento.",
                    "En TSV estable, aplica la maniobra de Valsalva modificada (REVERT) antes de adenosina (6 mg -> 12 mg IV ultra-rápido con flush de 20 mL), y nunca uses bloqueadores AV en FA preexcitada.",
                    "En bradicardia inestable administra atropina 1 mg IV (máx. 3 mg), pero escala sin demora a marcapasos transcutáneo verificando captura eléctrica Y pulso mecánico en bloqueos infranodales.",
                ],
            },
            "guion": {
                "entrada": "Cuando la enfermera te llama de madrugada porque un paciente en piso tiene ciento ochenta de frecuencia cardiaca o treinta y cinco latidos por minuto con mareo, tu calma depende de tener algoritmos nítidos en la cabeza. En esta clase dominarás el manejo práctico de la fibrilación auricular, las taquicardias supraventriculares, la trampa mortal del síndrome de Wolff-Parkinson-White y los bloqueos auriculoventriculares.",
                "puentes": [
                    "Arrancamos por la regla de oro universal: cómo evaluar la estabilidad hemodinámica en segundos y ejecutar una cardioversión eléctrica sincronizada segura.",
                    "Entramos a la arritmia sostenida más común: fibrilación auricular, cómo elegir control de frecuencia según FEVI y cómo aplicar la regla de las cuarenta y ocho horas y el ecocardiograma transesofágico.",
                    "Revisemos ahora la prevención del evento vascular cerebral en FA: CHA2DS2-VA, la interpretación correcta de HAS-BLED y cuándo es obligatoria la warfarina sobre los ACODs.",
                    "Pasemos a las taquicardias supraventriculares regulares: la maniobra de Valsalva modificada del estudio REVERT y la técnica exacta de administración de adenosina.",
                    "Detengámonos en una trampa que todo residente debe reconocer al instante: la fibrilación auricular preexcitada por WPW y por qué bloquear el nodo AV puede matar al paciente.",
                    "Cerramos con las bradiarritmias sintomáticas: diferenciar Mobitz I, Mobitz II y bloqueo completo, usar correctamente la atropina de un miligramo y cuándo instalar marcapasos transcutáneo.",
                ],
                "cierre": "Llévate esta disciplina a cada guardia: primero evalúa la estabilidad del paciente, luego lee el QRS y la regularidad, nunca bloquees el nodo AV en una taquicardia irregular de QRS ancho y anticoagula la fibrilación auricular guiado por riesgo tromboembólico. Demuéstralo en el caso clínico.",
            },
            "guias": [
                {"nombre": "2024 ESC Guidelines for the Management of Atrial Fibrillation (Eur Heart J 2024)", "anio": 2024, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Atrial-Fibrillation"},
                {"nombre": "2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibrillation (Circulation 2023)", "anio": 2023, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001193"},
                {"nombre": "2019 ESC Guidelines for the Management of Patients with Supraventricular Tachycardia (Eur Heart J 2020)", "anio": 2020, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Supraventricular-Tachycardia"},
                {"nombre": "AHA ACLS Guidelines for Adult Bradycardia and Tachycardia With a Pulse (Circulation 2020)", "anio": 2020, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000000916"},
            ],
            "tarjetas": [
                card("¿Cuáles son los cinco signos de inestabilidad hemodinámica que obligan a cardioversión sincronizada inmediata en una taquiarritmia?", "Hipotensión/choque, alteración aguda del estado mental, signos de hipoperfusión, dolor torácico isquémico o insuficiencia cardiaca aguda."),
                card("¿Cuál es la meta inicial de control de frecuencia en reposo en FA según el ensayo RACE II?", "<110 latidos por minuto en reposo (control estricto <80 lpm solo si persisten síntomas o sospecha de taquicardiomiopatía)."),
                card("¿Qué fármacos para control de frecuencia en FA están CONTRAINDICADOS cuando la FEVI es <=40 %?", "Calcioantagonistas no dihidropiridínicos (diltiazem y verapamilo) por su efecto inotrópico negativo; usar betabloqueadores y/o digoxina."),
                card("¿Qué exige la regla de las 48 horas antes de cardiovertir una FA estable de duración >=48 h o incierta?", "Realizar un ecocardiograma transesofágico (ETE) para descartar trombo en orejuela izquierda, o anticoagular terapéuticamente 3 semanas antes; siempre anticoagular >=4 semanas después."),
                card("¿Qué cambia en el puntaje CHA2DS2-VA de la guía ESC 2024 respecto a CHA2DS2-VASc?", "Se elimina la categoría de sexo femenino: puntaje >=2 es indicación Clase I de anticoagulación oral y puntaje 1 sugiere considerarla (Clase IIa)."),
                card("¿Un puntaje HAS-BLED >=3 contraindica iniciar anticoagulación oral en fibrilación auricular?", "NO; sirve para identificar y corregir factores modificables de sangrado (HTA, AINEs, alcohol, INR lábil) y realizar seguimiento más estrecho."),
                card("¿En qué dos condiciones valvulares están estrictamente CONTRAINDICADOS los ACODs y debe usarse warfarina?", "Estenosis mitral moderada a grave y prótesis valvulares cardiacas mecánicas."),
                card("¿Cómo se ejecuta la maniobra de Valsalva modificada (ensayo REVERT) en una TSV estable?", "Soplar a 40 mmHg por 15 segundos en posición semisentada, seguido inmediatamente de decúbito supino plano y elevación pasiva de piernas a 45° por 15 segundos."),
                card("¿Cuál es la dosis y técnica correcta de administración de adenosina en TSV estable?", "6 mg IV en bolo ultra-rápido por vena proximal seguido de flush inmediato de 20 mL de solución salina; si no revierte en 1–2 min, segunda dosis de 12 mg IV."),
                card("¿Qué fármacos están estrictamente PROHIBIDOS en la fibrilación auricular preexcitada (WPW) y por qué?", "Adenosina, diltiazem, verapamilo, betabloqueadores, digoxina y amiodarona IV: bloquean el nodo AV y desvían impulsos por la vía accesoria desencadenando fibrilación ventricular."),
                card("¿Cómo se diferencian en el ECG el bloqueo AV 2.° grado Mobitz I y el Mobitz II?", "Mobitz I (nodal): PR se alarga progresivamente hasta una P bloqueada. Mobitz II (infranodal, alto riesgo): PR constante en latidos conducidos con P bloqueadas súbitas."),
                card("¿Cuál es la dosis inicial de atropina en bradicardia inestable y en qué bloqueos suele fracasar?", "Atropina 1 mg IV en bolo c/3–5 min (máx. 3 mg); suele fracasar en bloqueos infranodales (Mobitz II y BAV 3.° con QRS ancho) y corazón trasplantado, requiriendo marcapasos transcutáneo."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 72 años con FA de inicio hace 5 días llega a urgencias con PA 76/48 mmHg, diaforesis, estertores bilaterales y FC 168 lpm. No toma anticoagulantes. ¿Cuál es la intervención INMEDIATA más apropiada?",
                    [
                        "Anticoagular por 3 semanas antes de intentar cualquier cardioversión",
                        "Solicitar primero un ecocardiograma transesofágico de urgencia antes de cardiovertir",
                        "Realizar cardioversión eléctrica sincronizada inmediata (120–200 J bifásico) previa sedación breve e iniciar anticoagulación tan pronto sea posible",
                        "Administrar diltiazem IV y observar en piso general",
                    ],
                    2,
                    "Ante inestabilidad hemodinámica (choque y EAP) nunca se retrasa la cardioversión eléctrica sincronizada por el tiempo de evolución ni por ETE; se inicia anticoagulación de inmediato tras/junto con la estabilización.",
                ),
                preg(
                    "Un hombre de 68 años con antecedentes de ICFEr (FEVI 30 %) acude a urgencias por palpitaciones de 10 horas. Está estable (PA 114/72 mmHg), sin estertores, con FA a 138 lpm. ¿Qué fármaco está CONTRAINDICADO para controlar la frecuencia ventricular?",
                    [
                        "Diltiazem o verapamilo IV",
                        "Digoxina IV en dosis de carga cuidadosa",
                        "Betabloqueador titulado cautelosamente",
                        "Amiodarona IV como rescate si fallan otras medidas",
                    ],
                    0,
                    "Los calcioantagonistas no dihidropiridínicos (diltiazem y verapamilo) tienen efecto inotrópico negativo y están contraindicados en ICFEr (FEVI <=40 %).",
                ),
                preg(
                    "Una mujer de 54 años con antecedente de fiebre reumática y estenosis mitral grave (área valvular 1.0 cm2) desarrolla fibrilación auricular persistente. ¿Cuál es el anticoagulante oral indicado?",
                    [
                        "Apixabán 5 mg cada 12 horas",
                        "Rivaroxabán 20 mg cada 24 horas",
                        "Warfarina ajustada para mantener INR entre 2.0 y 3.0",
                        "Ácido acetilsalicílico 100 mg diarios en monoterapia",
                    ],
                    2,
                    "En estenosis mitral moderada a grave (así como en prótesis valvulares mecánicas) los ACODs están contraindicados y la warfarina (INR 2.0–3.0) es obligatoria.",
                ),
                preg(
                    "Un hombre de 38 años sin cardiopatía acude por palpitaciones de inicio súbito hace 30 minutos; PA 122/78 mmHg, FC 188 lpm, ECG con taquicardia regular de QRS estrecho (90 ms). Tras fallar la maniobra de Valsalva modificada, ¿cuál es el siguiente paso?",
                    [
                        "Adenosina 6 mg IV en bolo ultra-rápido por vena proximal con flush inmediato de 20 mL de solución salina (y 12 mg si no revierte)",
                        "Amiodarona 300 mg IV en 10 minutos",
                        "Atropina 1 mg IV en bolo",
                        "Digoxina 0.25 mg VO y revalorar en 12 horas",
                    ],
                    0,
                    "Tras fallar la maniobra de Valsalva modificada en una TSV regular estable de QRS estrecho, la primera línea farmacológica es adenosina 6 mg IV rápida con flush salino (luego 12 mg).",
                ),
                preg(
                    "Un varón de 29 años ingresa con palpitaciones a 220 lpm, PA 106/66 mmHg y ECG con taquicardia irregularmente irregular de QRS ancho con morfología y anchura cambiantes. Un médico propone diltiazem IV. ¿Por qué debes detener esa orden de inmediato?",
                    [
                        "Porque el diltiazem no tiene presentación intravenosa",
                        "Porque se trata de una FA preexcitada (WPW) y bloquear el nodo AV puede precipitar fibrilación ventricular; debe realizarse cardioversión sincronizada o administrar procainamida IV",
                        "Porque solo debe usarse adenosina en bolos de 12 mg",
                        "Porque el diagnóstico es bloqueo AV de tercer grado",
                    ],
                    1,
                    "En FA con preexcitación (WPW), los bloqueadores del nodo AV (diltiazem, verapamilo, adenosina, BB, digoxina, amiodarona IV) aceleran la conducción por la vía accesoria hacia fibrilación ventricular.",
                ),
                preg(
                    "Un paciente de 74 años con hipertensión y diabetes consulta por FA detectada hace 2 semanas (duración incierta) sin anticoagulación previa. Está estable con frecuencia controlada en 92 lpm y se planea cardioversión eléctrica electiva. ¿Cuál de las siguientes conductas es segura?",
                    [
                        "Realizar cardioversión hoy mismo sin estudios porque su frecuencia ya está controlada",
                        "Administrar una sola dosis de aspirina antes del procedimiento",
                        "Realizar ecocardiograma transesofágico (ETE) para descartar trombo en orejuela izquierda antes de cardiovertir (o anticoagular 3 semanas previas) y mantener anticoagulación mínimo 4 semanas después",
                        "Cardiovertir primero y decidir anticoagulación al mes siguiente",
                    ],
                    2,
                    "Con FA >=48 h o de duración incierta sin >=3 semanas de anticoagulación terapéutica se requiere ETE previo o 3 semanas de anticoagulación antes de cardiovertir, más mínimo 4 semanas posteriores.",
                ),
                preg(
                    "Un hombre de 77 años llega a urgencias por presíncope, diaforesis y PA 78/46 mmHg. El monitor muestra ondas P regulares a 88 lpm completamente disociadas de un ritmo de escape ventricular de QRS ancho a 32 lpm. Tras aplicar atropina 1 mg IV no hay mejoría. ¿Cuál es la acción inmediata más correcta?",
                    [
                        "Repetir atropina hasta llegar a 8 mg totales",
                        "Instalar marcapasos transcutáneo inmediato (verificando captura eléctrica y pulso mecánico) o iniciar adrenalina/dopamina IV como puente a marcapasos transvenoso temporal",
                        "Administrar adenosina 6 mg IV",
                        "Indicar observación en cama porque el BAV completo suele ceder espontáneamente",
                    ],
                    1,
                    "En un bloqueo AV de tercer grado infranodal (QRS ancho) inestable, la atropina suele fallar; el paso inmediato es marcapasos transcutáneo (confirmando pulso mecánico) o infusión cronotrópica puente a marcapasos transvenoso.",
                ),
                preg(
                    "Un varón de 67 años con FA paroxística, hipertensión arterial y diabetes mellitus (sin cardiopatía valvular, CrCl 74 mL/min) consulta porque solo toma aspirina 100 mg diarios. Su CHA2DS2-VA es de 3. ¿Cuál es la conducta recomendada por las guías ESC 2024?",
                    [
                        "Mantener aspirina 100 mg porque la FA es paroxística y no permanente",
                        "Aumentar aspirina a 300 mg y añadir clopidogrel",
                        "Suspender aspirina (salvo otra indicación coronaria) e iniciar anticoagulación oral crónica con un ACOD",
                        "No anticoagular hasta que su FA se vuelva permanente",
                    ],
                    2,
                    "El riesgo embólico en FA paroxística es equivalente al de la FA permanente; con CHA2DS2-VA >=2 debe iniciarse un ACOD y la aspirina en monoterapia está proscrita para prevenir EVC por FA.",
                ),
            ],
            "caso": {
                "titulo": "Fibrilación auricular de inicio incierto en piso y bradiarritmia por bloqueo AV",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te llaman al piso de Medicina Interna por una mujer de 73 años hospitalizada por neumonía en resolución, con antecedentes de hipertensión arterial, diabetes tipo 2 y ecocardiograma reciente con FEVI de 56 % sin estenosis mitral. Presenta palpitaciones de inicio incierto (no sabe desde cuándo); está alerta, sin dolor torácico ni estertores, PA 134/78 mmHg, SatO2 95 %. El ECG confirma fibrilación auricular con respuesta ventricular de 142 lpm. ¿Cuál es tu primera decisión terapéutica?",
                        "opciones": [
                            {
                                "t": "Dado que está hemodinámicamente estable y con FEVI >40 %, iniciar control de frecuencia (betabloqueador o diltiazem buscando meta <110 lpm en reposo) y evaluar inicio de anticoagulación sin cardiovertir de forma electiva sin ETE",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente enfoque clínico: prioriza control de frecuencia seguro acorde a FEVI conservada, evita cardioversión a ciegas por duración incierta y corrige el detonante infeccioso.",
                            },
                            {
                                "t": "Realizar cardioversión eléctrica sincronizada inmediata sin ETE porque su frecuencia es de 142 lpm",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error de seguridad: la paciente está estable y la duración es incierta; cardiovertir sin ETE ni 3 semanas de anticoagulación conlleva alto riesgo de EVC cardioembólico.",
                            },
                            {
                                "t": "Administrar adenosina 6 mg IV rápida para revertir la fibrilación auricular",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto: la adenosina no revierte la fibrilación auricular; su uso es en taquicardias supraventriculares regulares dependientes del nodo AV.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Con metoprolol la frecuencia desciende a 96 lpm y la paciente se siente cómoda. Al revisar su riesgo tromboembólico y hemorrágico (edad 73 años, HTA, DM2, CrCl 58 mL/min, sin sangrados previos, toma ibuprofeno ocasional por osteoartritis), decides la estrategia de prevención de EVC. ¿Qué indicación es la correcta?",
                        "opciones": [
                            {
                                "t": "CHA2DS2-VA de 3 (indicación Clase I): suspender el ibuprofeno para reducir riesgo hemorrágico e iniciar un ACOD (por ejemplo apixabán 5 mg c/12 h o rivaroxabán 20 mg/d)",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Decisión impecable: el puntaje >=2 obliga a anticoagular, los ACODs son primera línea en FA no valvular y retirar AINEs corrige un factor modificable de HAS-BLED.",
                            },
                            {
                                "t": "Indicar únicamente aspirina 100 mg diarios porque tiene menos riesgo de sangrado y la FA fue detonada por neumonía",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: la aspirina no protege adecuadamente contra EVC por FA, y la FA asociada a estrés agudo tiene alta tasa de recurrencia y riesgo embólico que amerita anticoagulación según CHA2DS2-VA.",
                            },
                            {
                                "t": "Iniciar warfarina obligatoriamente porque todos los pacientes mayores de 70 años tienen contraindicados los ACODs",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Falso: los ACODs son primera línea incluso (y especialmente) en adultos mayores con FA no valvular por su menor riesgo de hemorragia intracraneal; warfarina solo es obligatoria en estenosis mitral moderada-grave o válvula mecánica.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Dos meses después, en otro turno de urgencias, recibes a un hombre de 79 años con mareo severo, PA 80/48 mmHg y sudoración fría; el ECG muestra ondas P regulares a 82 lpm sin relación con complejos QRS anchos a 34 lpm (bloqueo AV de tercer grado), potasio sérico de 4.2 mEq/L y sin uso de fármacos frenadores. Tras un bolo de atropina 1 mg IV la frecuencia sigue en 34 lpm y el paciente comienza a somnolencia. ¿Qué haces de inmediato?",
                        "opciones": [
                            {
                                "t": "Instalar marcapasos transcutáneo inmediato con sedoanalgesia verificando captura eléctrica y pulso mecánico (o iniciar infusión puente de adrenalina/dopamina) mientras se coordina marcapasos transvenoso temporal",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Respuesta de urgencias impecable: en un BAV completo infranodal inestable que no responde a atropina, el marcapasos transcutáneo inmediato salva la vida como puente al transvenoso.",
                            },
                            {
                                "t": "Administrar amiodarona 150 mg IV para estabilizar el ritmo de escape",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligroso: suprimir el ritmo de escape ventricular con un antiarrítmico precipita asistolia inmediata.",
                            },
                            {
                                "t": "Esperar 30 minutos a que la atropina haga efecto tardío y pedir un Holter de 24 horas",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error grave: la atropina actúa en 1–2 minutos y suele ser ineficaz en bloqueos infranodales; retrasar el marcapasos expone al paciente a paro cardiaco.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La paciente con FA egresa con frecuencia controlada y anticoagulación segura con ACOD sin eventos embólicos, y el paciente con bloqueo AV completo recupera perfusión inmediata con captura mecánica del marcapasos transcutáneo pasando a implante definitivo exitoso.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Tromboembolia pulmonar y trombosis venosa profunda
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b2-tep-tvp",
            "titulo": "Tromboembolia pulmonar y trombosis venosa profunda",
            "anio": "R1",
            "bloque": 2,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Probabilidad pretest (Wells/Ginebra/PERC), dímero D ajustado por edad, estratificación ESC, anticoagulación y trombólisis",
            "minutos": 18,
            "preguntaInicial": "Una paciente de 68 años posoperada de reemplazo de rodilla hace 10 días presenta disnea súbita y taquicardia de 116 lpm con PA de 112/70 mmHg y SatO2 de 89 %; la angio-TC confirma tromboembolia pulmonar bilateral con relación VD/VI de 1.25 y su troponina I de alta sensibilidad está elevada: ¿en qué categoría de riesgo ESC se clasifica, está indicada la trombólisis sistémica primaria de rutina y dónde debe hospitalizarse?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La enfermedad tromboembólica venosa —trombosis venosa profunda (TVP) y tromboembolia pulmonar (TEP)— constituye la tercera causa de muerte cardiovascular y la principal causa prevenible de mortalidad hospitalaria. Para el R1 de Medicina Interna, el dominio del algoritmo evita omitir una TEP potencialmente mortal y evita solicitar estudios de imagen innecesarios aplicando probabilidad clínica pretest, dímero D ajustado por edad, estratificación de riesgo ESC y anticoagulación o trombólisis oportunas.",
                "secciones": [
                    {
                        "titulo": "1. Probabilidad clínica pretest (Wells, Ginebra y PERC) y abordaje de TVP",
                        "rotulos": [
                            "Probabilidad pretest como primer paso obligatorio",
                            "Escalas de Wells y Ginebra revisada",
                            "Regla PERC exclusivamente en riesgo bajo",
                            "Evaluación clínica y escala de Wells para TVP",
                            "Anticoagulación empírica previa a la imagen",
                        ],
                        "puntos": [
                            "La presentación de la TEP (disnea súbita, dolor torácico pleurítico, taquicardia, síncope o hemoptisis) es inespecífica, y los hallazgos electrocardiográficos (taquicardia sinusal como el más frecuente, S1Q3T3, bloqueo incompleto de rama derecha o inversión de T en V1–V4) orientan sospecha pero jamás descartan el diagnóstico; el paso #1 obligatorio siempre es calcular la probabilidad clínica pretest.",
                            "La escala de Wells para TEP suma puntos por signos de TVP (3), diagnóstico alternativo menos probable (3), FC >100 lpm (1.5), inmovilización >=3 días o cirugía <4 semanas (1.5), TEV previa (1.5), hemoptisis (1) y cáncer activo (1): <=4 puntos es TEP improbable y >4 es TEP probable. La escala de Ginebra revisada ofrece rendimiento equivalente con variables puramente objetivas.",
                            "La regla PERC (ocho criterios negativos: edad <50 años, FC <100, SatO2 >=95 %, sin hemoptisis, sin estrógenos, sin cirugía/trauma <4 semanas, sin TEV previa ni edema unilateral) aplica EXCLUSIVAMENTE en probabilidad clínica baja (<15 %) para descartar TEP sin pedir dímero D ni imagen; si falla un criterio, PERC no aplica.",
                            "Ante sospecha de TVP de miembros pélvicos (edema unilateral de pantorrilla >3 cm, dolor en trayecto venoso profundo, edema con fóvea y red venosa colateral) aplica Wells para TVP: puntaje <=1 improbable (dímero D) y >=2 probable (ultrasonido Doppler venoso con compresión).",
                            "En pacientes con probabilidad clínica ALTA de TEP —o intermedia cuando el estudio de imagen tardará varias horas— y sin sangrado activo ni contraindicación mayor, inicia anticoagulación parenteral empírica de inmediato sin esperar la confirmación tomográfica.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-tep.svg",
                            "Algoritmo diagnóstico pretest de TEP y TVP: Wells, Ginebra, PERC y dímero D ajustado por edad.",
                        ),
                    },
                    {
                        "titulo": "2. Dímero D ajustado por edad e imagen diagnóstica (angio-TC, USG Doppler y ETT)",
                        "rotulos": [
                            "Dímero D solo en probabilidad baja o intermedia",
                            "Umbral ajustado por edad en mayores de 50 años",
                            "Angio-TC pulmonar como estándar de oro",
                            "USG Doppler venoso y gammagrafía V/Q",
                            "Ecocardiograma a la cabecera en paciente inestable",
                        ],
                        "puntos": [
                            "El dímero D tiene sensibilidad >95 % y VPN >99 %, pero baja especificidad (se eleva en hospitalizados, infección, cáncer, trauma y embarazo): solo debe solicitarse en probabilidad clínica baja o intermedia (Wells <=4). En probabilidad ALTA (Wells >4) NUNCA se solicita dímero D sino que se procede directo a imagen confirmatoria.",
                            "En mayores de cincuenta años con probabilidad baja o intermedia, aplica el umbral de dímero D ajustado por edad validado en el estudio ADJUST-PE: edad × 10 ng/mL en unidades FEU (ej. 74 años -> 740 ng/mL), lo cual aumenta significativamente la especificidad y evita angio-tomografías innecesarias sin perder sensibilidad.",
                            "La angio-TC pulmonar (CTPA) es el estudio confirmatorio de elección en pacientes estables con probabilidad alta o dímero D positivo: detecta defectos de llenado intraluminal hasta ramas segmentarias, evalúa diagnósticos diferenciales torácicos y cuantifica simultáneamente la relación VD/VI (>=0.9–1.0 indica dilatación y sobrecarga del ventrículo derecho).",
                            "El ultrasonido Doppler venoso con compresión confirma TVP cuando la vena femoral o poplítea no colapsa completamente; demostrar TVP proximal en embarazadas, alergia grave al contraste o ERC avanzada confirma ETV y justifica anticoagulación sin radiación. La gammagrafía pulmonar V/Q es la alternativa principal si la radiografía de tórax es normal.",
                            "En el paciente hemodinámicamente inestable (choque obstructivo) que no puede trasladarse a tomografía, el ecocardiograma transtorácico a la cabecera mostrando dilatación aguda del VD, aplanamiento septal en 'D', signo de McConnell, signo 60/60 o trombo en tránsito justifica reperfusión urgente inmediata.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 76 años acude por disnea leve y dolor pleurítico; su puntaje de Wells para TEP es de 3 puntos (improbable) y su dímero D resulta en 680 ng/mL (FEU). ¿Requiere angio-TC pulmonar?",
                            "respuesta": "No. Con probabilidad improbable (Wells <=4) y edad >50 años, su umbral ajustado por edad es 76 × 10 = 760 ng/mL. Como 680 ng/mL está por debajo del umbral, la TEP se descarta sin necesidad de angio-TC.",
                        },
                        "figura": fig_png(
                            "mi-r1-nb3-b2-tep-pulmonar.png",
                            "Cascada tromboembólica desde TVP proximal hacia las arterias pulmonares con incremento súbito de la poscarga del ventrículo derecho.",
                        ),
                    },
                    {
                        "titulo": "3. Estratificación pronóstica de riesgo ESC: destino y necesidad de reperfusión",
                        "rotulos": [
                            "TEP de alto riesgo (inestabilidad hemodinámica)",
                            "Índice pronóstico sPESI en normotensos",
                            "TEP de riesgo intermedio-alto (sPESI + VD + troponina)",
                            "TEP de riesgo intermedio-bajo",
                            "TEP de bajo riesgo y manejo ambulatorio (Hestia)",
                        ],
                        "puntos": [
                            "La estratificación ESC guía el sitio de atención y la necesidad de reperfusión según el impacto sobre el ventrículo derecho. La TEP de ALTO RIESGO se define por inestabilidad hemodinámica: paro cardiaco, choque obstructivo (PAS <90 mmHg o vasopresores con hipoperfusión orgánica) o hipotensión persistente (PAS <90 mmHg o caída >=40 mmHg por >15 minutos).",
                            "En todo paciente NORMOTENSO se calcula el índice sPESI (1 punto por cada criterio: edad >80 años, cáncer activo, enfermedad cardiopulmonar crónica, FC >=110 lpm, PAS <100 mmHg y SatO2 <90 %) y se evalúa la presencia de disfunción del VD y elevación de troponina o péptidos natriuréticos.",
                            "La TEP de riesgo INTERMEDIO-ALTO corresponde al paciente normotenso con sPESI >=1 y AMBOS marcadores positivos: disfunción del VD (angio-TC o eco) Y troponina elevada. No lleva trombólisis primaria de rutina (ensayo PEITHO por exceso de hemorragia intracraneal), pero exige ingreso a UCI o unidad monitorizada con anticoagulación para trombólisis de rescate inmediata si aparece deterioro.",
                            "La TEP de riesgo INTERMEDIO-BAJO agrupa a pacientes normotensos con sPESI >=1 y solo UNO o ninguno de los marcadores (disfunción del VD o troponina) positivos; se hospitalizan en piso general de Medicina Interna con anticoagulación terapéutica estándar.",
                            "La TEP de BAJO RIESGO (sPESI = 0, sin disfunción del VD y sin criterios de exclusión médica o social según la lista Hestia como requerimiento de oxígeno, dolor severo o sangrado activo) es candidata a egreso temprano (<24–48 h) o manejo ambulatorio directo con ACODs.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b2-ic-remodelado.png",
                            "Sobrecarga aguda de presión del ventrículo derecho, abombamiento septal hacia el ventrículo izquierdo e interdependencia ventricular en la TEP.",
                        ),
                    },
                    {
                        "titulo": "4. Anticoagulación en TEP y TVP: ACODs, HBPM, HNF y escenarios especiales",
                        "rotulos": [
                            "ACODs de primera línea: sin puente vs con puente",
                            "Indicaciones de HBPM y HNF intravenosa",
                            "Anticoagulación en cáncer activo",
                            "Embarazo y síndrome antifosfolípido",
                            "Duración mínima y anticoagulación extendida",
                        ],
                        "puntos": [
                            "Para la mayoría de TVP y TEP estables, los ACODs son primera línea sobre warfarina por eficacia equivalente y menor sangrado mayor: apixabán (10 mg c/12 h × 7 días -> 5 mg c/12 h) y rivaroxabán (15 mg c/12 h × 21 días -> 20 mg/d con alimento) inician directamente por vía oral sin puente; dabigatrán y edoxabán requieren obligatoriamente 5 a 10 días previos de HBPM.",
                            "La HBPM (enoxaparina 1 mg/kg SC c/12 h o 1.5 mg/kg c/24 h) se emplea en riesgo intermedio-alto o como puente parenteral. La HNF IV (bolo 80 U/kg + infusión 18 U/kg/h ajustando TTPa) se reserva para TEP de alto riesgo (posible trombólisis), ERC grave (CrCl <30 mL/min) u obesidad mórbida extrema.",
                            "En TEV asociada a cáncer activo se utilizan ACODs inhibidores del factor Xa (apixabán, edoxabán o rivaroxabán) o HBPM, prefiriendo HBPM sobre rivaroxabán o edoxabán en neoplasias gastrointestinales o genitourinarias luminales no resecadas por menor hemorragia mucosa.",
                            "Durante el embarazo la única anticoagulación segura es la HBPM (warfarina y ACODs están contraindicados); en pacientes con síndrome antifosfolípido triple positivo los ACODs están contraindicados por mayor trombosis arterial y debe usarse warfarina (INR 2.0–3.0).",
                            "La duración mínima de anticoagulación es de 3 meses: si el evento fue provocado por un factor transitorio mayor reversible (cirugía con anestesia general >30 min o fractura con inmovilización) puede suspenderse a los 3 meses; si fue no provocado o existe factor persistente (cáncer, SAF o TEV recurrente) se recomienda anticoagulación extendida indefinida.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-tep.svg",
                            "Selección de anticoagulación en TEP/TVP: ACODs con y sin puente parenteral, HBPM, HNF IV y situaciones especiales.",
                        ),
                    },
                    {
                        "titulo": "5. Manejo de la TEP de alto riesgo: soporte del VD y trombólisis sistémica",
                        "rotulos": [
                            "Peligro de sobrecarga hídrica y norepinefrina IV",
                            "Trombólisis sistémica con alteplasa 100 mg en 2 h",
                            "Contraindicaciones absolutas de trombólisis",
                            "Alternativas PERT: embolectomía y terapias por catéter",
                            "Soporte respiratorio evitando intubación prematura",
                        ],
                        "puntos": [
                            "El soporte hemodinámico en la TEP de alto riesgo prohíbe cargas masivas de cristaloides: el volumen excesivo sobredistiende un VD ya obstruido, desvía el septo hacia el VI (interdependencia ventricular) y agrava el choque obstructivo. Limita los bolos a <=500 mL si hay hipovolemia clara y utiliza norepinefrina IV de primera línea para preservar la perfusión coronaria del VD.",
                            "La reperfusión de primera línea en TEP de alto riesgo es la trombólisis sistémica intravenosa: el esquema estándar es alteplasa (rtPA) 100 mg IV en 2 horas (o régimen acelerado 0.6 mg/kg máx. 50 mg en 15 minutos ante paro cardiaco o colapso inminente), con beneficio máximo dentro de las primeras 48 horas y ventana hasta 14 días.",
                            "Antes de administrar el trombolítico verifica contraindicaciones absolutas: EVC hemorrágico previo en cualquier momento, EVC isquémico <6 meses, neoplasia del SNC, cirugía mayor o trauma craneoencefálico <3 semanas y sangrado activo; recuerda que en paro o choque refractario las contraindicaciones relativas pasan a segundo plano frente a la muerte inminente.",
                            "Cuando la trombólisis sistémica está absolutamente contraindicada o ha fracasado, activa al equipo multidisciplinario PERT para realizar embolectomía quirúrgica pulmonar o trombectomía mecánica percutánea dirigida por catéter, considerando VA-ECMO como puente en choque refractario.",
                            "Corrige la hipoxemia buscando SatO2 >90 % con oxígeno suplementario o cánula nasal de alto flujo, evitando la intubación endotraqueal salvo falla respiratoria extrema porque la inducción anestésica y la presión positiva intratorácica reducen abruptamente el retorno venoso y pueden precipitar paro cardiaco.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre de 61 años ingresa con TEP bilateral confirmada, PA 78/46 mmHg, lactato 5.2 mmol/L y dilatación severa del VD, sin contraindicaciones de sangrado. ¿Por qué evitas pasar 2 litros de solución salina y qué dos medidas farmacológicas inicias de inmediato?",
                            "respuesta": "Las cargas grandes de volumen sobredistienden el VD obstruido y empeoran el choque obstructivo. Debes iniciar norepinefrina IV (más HNF IV) y trombólisis sistémica con alteplasa 100 mg IV en 2 horas.",
                        },
                        "figura": fig_png(
                            "mi-r1-nb3-b2-tep-pulmonar.png",
                            "Fisiopatología del choque obstructivo en la TEP de alto riesgo y mecanismo de rescate mediante trombólisis sistémica o embolectomía.",
                        ),
                    },
                    {
                        "titulo": "6. Filtro de vena cava inferior, TVP distal/proximal y secuelas a largo plazo",
                        "rotulos": [
                            "Indicaciones estrictas de filtro de vena cava inferior",
                            "Retiro oportuno del filtro recuperable",
                            "Manejo de TVP proximal vs distal aislada",
                            "Vigilancia de hipertensión pulmonar tromboembólica crónica",
                            "Deambulación temprana y síndrome postrombótico",
                        ],
                        "puntos": [
                            "El filtro de vena cava inferior (VCI) se restringe estrictamente a dos indicaciones clínicas bien definidas por las guías ESC y CHEST: 1) contraindicación ABSOLUTA para anticoagular en TVP proximal aguda o TEP (hemorragia intracraneal reciente, trauma neuroquirúrgico o sangrado digestivo activo incontrolable); y 2) recurrencia objetivamente documentada de TEP pese a anticoagulación terapéutica verificada y óptima. No debe colocarse de forma rutinaria junto con anticoagulación.",
                            "Siempre que se requiera un filtro de VCI implanta un dispositivo recuperable y establece desde el egreso hospitalario un plan activo de retiro en cuanto se resuelva la contraindicación y se reinicie la anticoagulación terapéutica, ya que dejarlo permanente sin necesidad incrementa TVP recurrente, trombosis de cava, fractura de patas y migración.",
                            "Toda TVP proximal (venas poplítea, femoral o ilíaca) exige anticoagulación terapéutica inmediata por su altísimo riesgo de embolización pulmonar; en la TVP distal aislada (venas tibiales o peroneas de la pantorrilla) de bajo riesgo con síntomas leves puede realizarse vigilancia Doppler seriada en una a dos semanas, anticoagulando de inmediato si hay síntomas severos, extensión cercana a la poplítea o cáncer activo.",
                            "Reevalúa sistemáticamente a todo sobreviviente de TEP entre los tres y seis meses posteriores buscando disnea persistente o intolerancia al ejercicio: alrededor del tres por ciento desarrollan hipertensión pulmonar tromboembólica crónica (HPTEC), detectable mediante ecocardiograma transtorácico y gammagrafía pulmonar V/Q y potencialmente curable mediante tromboendarterectomía pulmonar en centros de referencia.",
                            "En pacientes con TVP proximal, la deambulación temprana una vez iniciada la anticoagulación es segura y disminuye el dolor; aunque las medias de compresión graduada ya no se indican de manera universal para prevenir el síndrome postrombótico (ensayo SOX), siguen siendo útiles para el alivio sintomático del edema crónico de la extremidad.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b2-svg-tep.svg",
                            "Indicaciones estrictas de filtro de vena cava inferior, duración de anticoagulación y vigilancia de HPTEC a los 3–6 meses.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estratificación de riesgo ESC y decisiones terapéuticas en Tromboembolia Pulmonar",
                    "columnas": ["Categoría ESC", "Criterios definitorios", "Lugar de manejo", "Tratamiento principal"],
                    "filas": [
                        ["Alto riesgo", "Inestabilidad hemodinámica (paro, choque, PAS <90)", "UCI / Reanimación", "HNF IV + norepinefrina + trombólisis (alteplasa 100 mg en 2 h)"],
                        ["Intermedio-alto", "Normotenso + sPESI >=1 + disfunción VD + troponina alta", "UCI / Unidad monitorizada", "Anticoagulación (HBPM/HNF) + vigilancia estrecha (trombólisis solo de rescate)"],
                        ["Intermedio-bajo", "Normotenso + sPESI >=1 + solo 1 o ningún marcador", "Piso de Medicina Interna", "Anticoagulación (ACODs o HBPM)"],
                        ["Bajo riesgo", "Normotenso + sPESI = 0 + sin disfunción VD", "Egreso temprano / ambulatorio", "ACODs (apixabán o rivaroxabán directo) si cumple Hestia"],
                    ],
                },
                "banderas_rojas": [
                    "Solicitar dímero D en un paciente con probabilidad clínica ALTA de TEP (Wells >4): retrasa el diagnóstico y un resultado limítrofe nunca descarta TEP en alto riesgo.",
                    "Administrar cargas masivas de líquidos intravenosos (1–2 litros) en una TEP de alto riesgo con hipotensión: sobredistiende el ventrículo derecho y agrava el choque obstructivo.",
                    "Indicar trombólisis sistémica primaria de rutina en una TEP de riesgo intermedio-alto normotensa: el riesgo de hemorragia intracraneal supera el beneficio salvo deterioro hemodinámico.",
                    "Colocar un filtro de vena cava inferior rutinario en pacientes que sí pueden recibir anticoagulación o prescribir ACODs durante el embarazo o en síndrome antifosfolípido triple positivo.",
                ],
                "perlas": [
                    "Aplica siempre probabilidad pretest (Wells/Ginebra) antes de pedir dímero D; usa PERC solo en riesgo bajo (<15 %) y ajusta el dímero D en >50 años (edad × 10 ng/mL).",
                    "En TEP de riesgo intermedio-alto (sPESI >=1 + disfunción del VD + troponina elevada), vigila en unidad monitorizada con anticoagulación y reserva la trombólisis para rescate si hay deterioro.",
                    "Apixabán y rivaroxabán inician directamente por vía oral sin puente parenteral; dabigatrán y edoxabán requieren 5 a 10 días previos de HBPM.",
                    "En TEP de alto riesgo con choque obstructivo evita sobrecargar de volumen al VD, usa norepinefrina IV y administra alteplasa 100 mg IV en 2 horas si no hay contraindicaciones absolutas.",
                    "Reserva el filtro de vena cava inferior únicamente para contraindicación absoluta de anticoagulación o recurrencia confirmada pese a anticoagulación óptima, y retíralo cuanto antes.",
                ],
            },
            "guion": {
                "entrada": "La tromboembolia pulmonar y la trombosis venosa profunda son el gran simulador de las guardias de Medicina Interna: pueden presentarse desde una disnea discreta hasta un choque obstructivo fulminante. Hoy vas a dominar el algoritmo completo desde la probabilidad clínica pretest y el dímero D ajustado por edad hasta la estratificación de riesgo de la ESC, la elección del anticoagulante y el manejo seguro de la TEP masiva.",
                "puentes": [
                    "Iniciemos con el filtro diagnóstico que ordena todo: escalas de Wells y Ginebra, cuándo aplicar PERC y el abordaje clínico de la trombosis venosa profunda.",
                    "Pasemos al dímero D ajustado por edad en mayores de cincuenta años y a la elección de la imagen correcta: angio-TC pulmonar, ultrasonido Doppler venoso y ecocardiografía a la cabecera.",
                    "Ahora estratifiquemos el riesgo según la guía europea: cómo separar alto riesgo, intermedio-alto, intermedio-bajo y bajo riesgo para decidir destino y vigilancia.",
                    "Revisemos la anticoagulación moderna: cuáles ACODs inician directo por vía oral, cuáles exigen puente con HBPM, cuándo usar HNF y cómo tratar cáncer, embarazo y síndrome antifosfolípido.",
                    "Entremos al escenario más crítico: cómo sostener el ventrículo derecho sin ahogarlo con líquidos y cómo administrar alteplasa en la TEP de alto riesgo.",
                    "Cerramos con las indicaciones estrictas del filtro de vena cava inferior, la duración de la anticoagulación y la detección temprana de hipertensión pulmonar tromboembólica crónica.",
                ],
                "cierre": "Llévate esta secuencia grabada: probabilidad pretest primero, dímero D ajustado por edad solo en riesgo bajo o intermedio, estratificación ESC inmediata para decidir monitorización o trombólisis, y anticoagulación personalizada según comorbilidades. Ponlo a prueba ahora en el caso clínico.",
            },
            "guias": [
                {"nombre": "2019 ESC Guidelines for the Diagnosis and Management of Acute Pulmonary Embolism (Eur Heart J 2020)", "anio": 2020, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Acute-Pulmonary-Embolism-Diagnosis-and-Management-of"},
                {"nombre": "CHEST Guideline and Expert Panel Report — Antithrombotic Therapy for VTE Disease (Second Update, Chest 2021)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34352278/"},
                {"nombre": "ADJUST-PE Study — Age-Adjusted D-Dimer Cutoff Levels to Rule Out Pulmonary Embolism (JAMA 2014)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24643600/"},
                {"nombre": "PEITHO Trial — Fibrinolysis for Patients with Intermediate-Risk Pulmonary Embolism (NEJM 2014)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24716681/"},
            ],
            "tarjetas": [
                card("¿En qué pacientes es válida la regla PERC para descartar TEP sin solicitar dímero D?", "Exclusivamente en pacientes con probabilidad clínica pretest BAJA (<15 %) que cumplen los 8 criterios negativos (edad <50, FC <100, SatO2 >=95 %, sin hemoptisis, estrógenos, cirugía/trauma <4 sem, TEV previa ni edema unilateral)."),
                card("¿Cómo se calcula el umbral de dímero D ajustado por edad en mayores de 50 años?", "Edad × 10 ng/mL (en unidades FEU; por ejemplo, 70 años -> 700 ng/mL), aplicable solo en probabilidad clínica baja o intermedia (Wells <=4)."),
                card("¿Debe solicitarse dímero D en un paciente con alta probabilidad clínica de TEP (Wells >4)?", "NO; se procede directamente a angio-TC pulmonar (e incluso se inicia anticoagulación empírica si no hay sangrado activo)."),
                card("¿Qué estudio a la cabecera del paciente guía la reperfusión en una TEP inestable no trasladable a tomografía?", "Ecocardiograma transtorácico (ETT) buscando sobrecarga aguda del VD (dilatación VD, septo en 'D', signo de McConnell, signo 60/60 o trombo en tránsito)."),
                card("¿Cómo define la guía ESC la TEP de alto riesgo?", "Presencia de inestabilidad hemodinámica: paro cardiaco, choque obstructivo (PAS <90 mmHg o vasopresores con hipoperfusión) o hipotensión persistente (PAS <90 mmHg o caída >=40 mmHg >15 min)."),
                card("¿Qué criterios definen la TEP de riesgo intermedio-alto según la ESC y cuál es su manejo?", "Paciente normotenso con sPESI >=1 + disfunción del VD + troponina elevada; manejo en UCI/unidad monitorizada con anticoagulación y trombólisis solo de rescate si se deteriora."),
                card("¿Cuáles ACODs se inician directamente por vía oral en TEV y cuáles requieren puente previo con HBPM?", "Directos sin puente: apixabán (10 mg c/12 h × 7 d -> 5 mg c/12 h) y rivaroxabán (15 mg c/12 h × 21 d -> 20 mg/d). Con puente de 5–10 d de HBPM: dabigatrán y edoxabán."),
                card("¿En qué tres escenarios se prefiere heparina no fraccionada (HNF) IV sobre HBPM o ACODs en TEP?", "TEP de alto riesgo candidata a trombólisis, insuficiencia renal grave (CrCl <30 mL/min) y obesidad extrema."),
                card("¿Qué anticoagulante está indicado en TEV durante el embarazo y cuál en síndrome antifosfolípido triple positivo?", "Embarazo: HBPM (ACODs y warfarina contraindicados). Síndrome antifosfolípido triple positivo: warfarina con INR 2.0–3.0 (ACODs contraindicados)."),
                card("¿Cuál es la dosis estándar de trombólisis sistémica en TEP de alto riesgo?", "Alteplasa (rtPA) 100 mg IV en infusión durante 2 horas (o 0.6 mg/kg máx. 50 mg en 15 min en paro o colapso inminente)."),
                card("¿Por qué son peligrosas las cargas masivas de cristaloides en una TEP de alto riesgo hipotensa?", "Porque sobredistienden un ventrículo derecho agudamente obstruido, empeoran el abombamiento septal hacia el VI (interdependencia ventricular) y agravan el choque obstructivo."),
                card("¿Cuáles son las únicas dos indicaciones claras de un filtro de vena cava inferior?", "Contraindicación absoluta para anticoagulación en TVP proximal/TEP aguda, o recurrencia confirmada de TEP pese a anticoagulación terapéutica óptima."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 72 años consulta por disnea leve de 24 horas; su puntuación de Wells para TEP es de 1.5 puntos (probabilidad baja). No cumple PERC por la edad y su dímero D resulta en 640 ng/mL (FEU). ¿Cuál es el paso correcto?",
                    [
                        "Solicitar angio-TC pulmonar urgente porque supera 500 ng/mL",
                        "Iniciar enoxaparina terapéutica y hospitalizar 7 días",
                        "Descartar TEP con seguridad porque su umbral de dímero D ajustado por edad es de 720 ng/mL (72 × 10) y no requiere angio-TC",
                        "Realizar trombólisis preventiva",
                    ],
                    2,
                    "En mayores de 50 años con probabilidad clínica baja o intermedia, el umbral ajustado por edad es edad × 10 ng/mL (720 ng/mL); un valor de 640 ng/mL descarta TEP sin radiación.",
                ),
                preg(
                    "Una mujer de 66 años con antecedente de cirugía ortopédica hace 12 días presenta disnea súbita, edema asimétrico de pantorrilla izquierda y FC de 114 lpm (Wells TEP = 7.5, alta probabilidad). No tiene sangrado activo y la angio-TC tardará 2 horas. ¿Cuál es la conducta inmediata?",
                    [
                        "Pedir primero un dímero D para decidir si se hace la angio-TC",
                        "Iniciar anticoagulación parenteral empírica de inmediato mientras se coordina la angio-TC pulmonar (sin pedir dímero D)",
                        "Aplicar la regla PERC para darla de alta",
                        "Esperar el resultado de la angio-TC antes de indicar cualquier fármaco",
                    ],
                    1,
                    "Con alta probabilidad clínica (Wells >4) nunca se solicita dímero D y debe iniciarse anticoagulación empírica inmediata salvo contraindicación hemorrágica mientras se realiza la angio-TC.",
                ),
                preg(
                    "Un paciente de 69 años con TEP bilateral confirmada está alerta y normotenso (PA 118/74 mmHg), pero tiene FC de 116 lpm, SatO2 de 89 % (sPESI = 2), relación VD/VI de 1.3 en la angio-TC y troponina I elevada. ¿Cómo se estratifica según la ESC y cuál es el manejo correcto?",
                    [
                        "Alto riesgo; administrar alteplasa 100 mg IV en 2 horas de inmediato",
                        "Bajo riesgo; egresar a domicilio con apixabán oral",
                        "Riesgo intermedio-alto; hospitalizar en unidad monitorizada/UCI con anticoagulación parenteral y vigilancia estrecha para trombólisis de rescate solo si hay deterioro hemodinámico",
                        "Riesgo intermedio-bajo; colocar filtro de vena cava inferior profiláctico",
                    ],
                    2,
                    "Normotenso con sPESI >=1 + disfunción del VD + troponina elevada corresponde a riesgo intermedio-alto: requiere monitorización estrecha y anticoagulación, reservando trombólisis para rescate (ensayo PEITHO).",
                ),
                preg(
                    "Un varón de 58 años ingresa en choque obstructivo (PA 74/46 mmHg, lactato 5.4 mmol/L, SatO2 84 %) y el ecocardiograma a la cabecera muestra dilatación masiva del VD, signo de McConnell y trombo en tránsito en aurícula derecha. No tiene contraindicaciones de sangrado. ¿Cuál es la intervención terapéutica primaria?",
                    [
                        "Administrar 3 litros de solución salina rápida antes de cualquier otra medida",
                        "Iniciar apixabán oral 10 mg cada 12 horas en piso general",
                        "Iniciar soporte con norepinefrina IV, HNF IV y trombólisis sistémica con alteplasa 100 mg IV en 2 horas",
                        "Colocar filtro de vena cava inferior sin anticoagulación ni trombólisis",
                    ],
                    2,
                    "En la TEP de alto riesgo con choque obstructivo se evita la sobrecarga hídrica, se sostiene la perfusión con norepinefrina y se administra reperfusión inmediata con alteplasa 100 mg IV en 2 horas.",
                ),
                preg(
                    "¿Cuál de los siguientes regímenes con anticoagulantes orales directos NO requiere un puente previo de 5 a 10 días con heparina de bajo peso molecular al iniciar el tratamiento de una TVP/TEP aguda estable?",
                    [
                        "Apixabán (10 mg c/12 h × 7 días, luego 5 mg c/12 h) o rivaroxabán (15 mg c/12 h × 21 días, luego 20 mg/día)",
                        "Dabigatrán 150 mg cada 12 horas desde el día 1",
                        "Edoxabán 60 mg cada 24 horas desde el día 1",
                        "Warfarina 5 mg diarios en monoterapia desde el día 1",
                    ],
                    0,
                    "Solo apixabán y rivaroxabán fueron validados como monoterapia oral directa desde el día 1 sin puente parenteral; dabigatrán, edoxabán y warfarina exigen heparina parenteral inicial.",
                ),
                preg(
                    "Una paciente de 31 años con embarazo de 26 semanas presenta TVP iliofemoral izquierda confirmada por ultrasonido Doppler con compresión. ¿Qué anticoagulante está indicado?",
                    [
                        "Rivaroxabán 15 mg cada 12 horas",
                        "Warfarina ajustada a INR 2.0–3.0",
                        "Heparina de bajo peso molecular (enoxaparina ajustada por peso) durante el embarazo",
                        "Aspirina 300 mg diarios",
                    ],
                    2,
                    "La HBPM no atraviesa la placenta y es el anticoagulante de elección durante el embarazo; tanto warfarina como ACODs están contraindicados.",
                ),
                preg(
                    "Un hombre de 64 años sufre un accidente automovilístico con hemorragia intraparenquimatosa cerebral aguda hace 48 horas y hoy desarrolla TVP femoral extensa confirmada por Doppler. ¿Cuál es la intervención adecuada para prevenir una TEP mortal?",
                    [
                        "Iniciar enoxaparina a dosis terapéuticas completas pese a la hemorragia cerebral",
                        "Colocar un filtro recuperable de vena cava inferior y planear su retiro en cuanto sea seguro iniciar anticoagulación",
                        "Administrar alteplasa 100 mg IV",
                        "Indicar únicamente medias elásticas de compresión",
                    ],
                    1,
                    "La contraindicación absoluta de anticoagulación (hemorragia intracraneal aguda) en presencia de TVP proximal aguda es la indicación clásica de filtro recuperable de VCI.",
                ),
                preg(
                    "Una mujer de 52 años con TEP aguda no provocada completó 6 meses de anticoagulación adecuada pero persiste con disnea de medianos esfuerzos. ¿Qué complicación tardía potencialmente curable debes investigar y cuál es el primer estudio?",
                    [
                        "Hipertensión pulmonar tromboembólica crónica (HPTEC); solicitar ecocardiograma transtorácico (seguido de gammagrafía pulmonar V/Q si sugiere hipertensión pulmonar)",
                        "Síndrome de Wellens; solicitar prueba de esfuerzo",
                        "Pericarditis constrictiva; solicitar dímero D seriado",
                        "Ninguna, la disnea residual a los 6 meses siempre es normal tras una TEP",
                    ],
                    0,
                    "La disnea persistente 3 a 6 meses después de una TEP obliga a descartar HPTEC mediante ecocardiograma transtorácico y gammagrafía V/Q, pues puede curarse con tromboendarterectomía.",
                ),
            ],
            "caso": {
                "titulo": "Tromboembolia pulmonar posoperatoria: estratificación ESC y manejo de deterioro agudo",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en urgencias a una mujer de 65 años que hace 9 días fue sometida a artroplastia total de cadera derecha y suspendió su profilaxis al egresar. Acude por disnea súbita y dolor pleurítico. PA 116/72 mmHg, FC 118 lpm, FR 26/min, SatO2 89 % al aire ambiente, pantorrilla derecha 4 cm mayor que la izquierda y dolorosa. Wells para TEP = 9 puntos (alta probabilidad). La angio-TC estará lista en 90 minutos y no tiene sangrado activo. ¿Cuál es tu conducta inmediata?",
                        "opciones": [
                            {
                                "t": "Administrar oxígeno para SatO2 >90 %, iniciar anticoagulación parenteral empírica de inmediato (HBPM o HNF IV sin pedir dímero D) y proceder directamente a la angio-TC pulmonar",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Ejecución impecable: con alta probabilidad clínica nunca se pide dímero D y la anticoagulación empírica inmediata reduce la mortalidad temprana mientras se realiza la angio-TC.",
                            },
                            {
                                "t": "Solicitar dímero D ajustado por edad antes de pedir la angio-TC o dar heparina",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error de algoritmo: en probabilidad clínica alta (Wells >4) el dímero D no tiene lugar y solo retrasa el diagnóstico y tratamiento.",
                            },
                            {
                                "t": "Aplicar la regla PERC y observarla sin anticoagulación hasta tener confirmación radiológica",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto: PERC solo se utiliza en probabilidad clínica baja (<15 %) y aquí incumple múltiples criterios; retrasar la anticoagulación en alta probabilidad es peligroso.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La angio-TC confirma tromboembolia pulmonar bilateral en silla de montar con relación VD/VI de 1.32 y abombamiento del septo interventricular. La paciente sigue normotensa (PA 112/70 mmHg), FC 114 lpm, SatO2 93 % con puntas nasales (sPESI = 2), y la troponina I de alta sensibilidad resulta elevada (145 ng/L). ¿Cuál es su categoría de riesgo ESC y dónde la hospitalizas?",
                        "opciones": [
                            {
                                "t": "Riesgo intermedio-alto: hospitalizar en UCI o unidad de cuidados intermedios con monitorización estrecha, continuar anticoagulación parenteral (HNF o HBPM) y reservar trombólisis para rescate si aparece inestabilidad",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Estratificación exacta: normotensa con sPESI >=1 + disfunción del VD + troponina elevada = riesgo intermedio-alto; no lleva trombólisis primaria de rutina (PEITHO) pero sí vigilancia estrecha.",
                            },
                            {
                                "t": "Bajo riesgo: egresar hoy mismo con rivaroxabán 15 mg cada 12 horas",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligroso: tiene sPESI >=1, disfunción severa del VD y lesión miocárdica; egresarla la expone a colapso súbito mortal.",
                            },
                            {
                                "t": "Alto riesgo: infundir de inmediato 2 litros de solución salina y colocar filtro de vena cava inferior sin heparina",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error: está normotensa (no es alto riesgo aún), las cargas grandes de volumen dañan al VD y no existe contraindicación para anticoagular.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Cuatro horas después de ingresar a la unidad monitorizada, la paciente presenta deterioro súbito: PA cae a 76/44 mmHg sostenida, FC 134 lpm, confusión, piel fría y lactato de 4.9 mmol/L (progresión a TEP de alto riesgo). Recibía HNF IV; su cirugía ortopédica fue hace 9 días (contraindicación relativa/reciente de sangrado quirúrgico, sin hemorragia intracraneal ni sangrado activo). ¿Cuál es el manejo hemodinámico y de reperfusión correcto?",
                        "opciones": [
                            {
                                "t": "Iniciar norepinefrina IV (evitando sobrecarga hídrica), activar equipo PERT y proceder a reperfusión urgente: trombectomía mecánica percutánea por catéter (o trombólisis sistémica de rescate con alteplasa si no hay acceso inmediato a intervención) valorando balance riesgo-beneficio frente a cirugía reciente de hace 9 días",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Criterio sobresaliente de Medicina Interna: reconoce el choque obstructivo, sostiene la perfusión con norepinefrina sin ahogar al VD y ejecuta reperfusión de rescate adaptada al antecedente quirúrgico reciente.",
                            },
                            {
                                "t": "Administrar 2.5 litros de solución Hartmann en 30 minutos e intubar profilácticamente de inmediato",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Grave riesgo de paro cardiaco: tanto la sobrecarga masiva de volumen como la inducción e intubación prematura colapsan el ventrículo derecho sobrecargado.",
                            },
                            {
                                "t": "Mantener únicamente la misma dosis de heparina y reevaluar a la mañana siguiente",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inaceptable: la progresión a choque obstructivo tiene mortalidad muy elevada sin reperfusión urgente.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con norepinefrina y reperfusión urgente guiada por PERT, la presión arterial y la función del ventrículo derecho se normalizan en horas; la paciente completa 3 meses de anticoagulación oral con ACOD por tratarse de un evento provocado por cirugía mayor y permanece sin disnea ni secuelas de HPTEC.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(2, build_lessons(), anio="R1")
