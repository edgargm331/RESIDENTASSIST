"""Generador de Cirugía General R1 Bloque 2: Evaluación Preoperatoria, Quirófano y Técnica Quirúrgica Básica.
Produce apps/study/galeria/cx-r1-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote cx-r1-b2 en cx.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r1-b2-svg-eras-riesgo",
        "Valoración preoperatoria, riesgo y pilares ERAS",
        "ASA/RCRI/Caprini · Ayuno moderno ASA 2023 · Normotermia · Tromboprofilaxis",
        [
            ("1. Riesgo", "ASA I–VI + RCRI (Lee) + DASI (>=4 MET)", "Caprini estratifica riesgo de ETV posoperatoria; urgencia agrega letra E y no se posterga para pruebas electivas."),
            ("2. Ayuno ASA", "2 h claros · 4 h materna · 6 h ligero · 8 h grasa", "Carga de carbohidratos claros 2 h antes atenúa resistencia insulínica; precaución en gastroparesia, obstrucción o GLP-1."),
            ("3. Normotermia", "Meta central >=36.0 °C en todo el periodo", "Aire forzado convectivo, fluidos tibios y precalentamiento reducen ISQ, sangrado, escalofrío y arritmias cardiacas."),
            ("4. ETV y ERAS", "Mecánica + HBPM/HNF según Caprini y sangrado", "Retirar sondas pronto, analgesia multimodal ahorradora de opioides, balance hídrico euvolémico y deambulación temprana."),
        ],
        nota="Con buena capacidad funcional (>=4 MET) rara vez se requieren pruebas cardiacas extra en cirugía electiva.",
    )
    write_clinical_svg(
        "cx-r1-b2-svg-asepsia-oms",
        "Asepsia, vestimenta estéril y lista OMS",
        "Higiene quirúrgica · Clorhexidina alcohólica · Tres pausas OMS · Ergonomía",
        [
            ("1. Antisepsia", "Lavado o fricción hidroalcohólica (2–5 min)", "En piel intacta preferir clorhexidina 2 % en alcohol 70 % con secado completo antes de activar energía monopolar."),
            ("2. Barrera Estéril", "Mesa/bata: cintura a hombros y codos a puño", "Nunca bajar manos bajo la cintura ni girar la espalda al campo; guantes con técnica cerrada y cambio ante punción."),
            ("3. Pausa OMS", "Sign In · Time Out · Sign Out obligatorios", "Confirmar identidad, sitio marcado, profilaxis antibiótica <=60 min, conteo exacto y etiquetado de pieza quirúrgica."),
            ("4. Ergonomía", "Mesa a altura de codos y cuello neutro", "Alternar apoyo plantar, evitar hombros elevados y mantener monitor laparoscópico a nivel de ojos o 15° debajo."),
        ],
        nota="Seca por completo la clorhexidina alcohólica antes de activar energía para evitar incendios.",
    )
    write_clinical_svg(
        "cx-r1-b2-svg-suturas-energia",
        "Suturas, nudos y fuentes de energía quirúrgica",
        "Absorbibles vs no absorbibles · Seguridad del nudo · Monopolar vs bipolar/ultrasónica",
        [
            ("1. Suturas", "Monofilamento vs trenzado · Calibre USP", "Poliglactina/polidioxanona absorbibles para planos internos; nylon/polipropileno para piel, fascia o anastomosis vascular."),
            ("2. Nudos Seguros", "Cuadrado o cirujano: mínimo 4–6 seminudos", "Monofilamento resbala más y exige más lazadas; evitar nudo corredizo accidental y tensión isquemiante en bordes."),
            ("3. Monopolar", "Corte puro vs coagulación · Placa de retorno", "La corriente atraviesa al paciente; riesgo de quemadura en placa, acoplamiento directo/capacitivo y falla de aislamiento."),
            ("4. Avanzadas", "Bipolar avanzada y energía ultrasónica", "Menor dispersión térmica lateral (1–3 mm); el bisturí ultrasónico vibra a 55.5 kHz sin paso de corriente eléctrica."),
        ],
        nota="Usa la menor potencia eficaz en monopolar y revisa siempre el aislamiento laparoscópico.",
    )
    write_clinical_svg(
        "cx-r1-b2-svg-laparoscopia",
        "Laparoscopía básica: acceso y neumoperitoneo",
        "Fisiología del CO2 · Veress vs Hasson · Triangulación · Lesiones y conversión",
        [
            ("1. Neumoperitoneo", "CO2 a 12–15 mmHg (bajar a 8–10 en riesgo)", "Aumenta presión intratorácica y poscarga, reduce retorno venoso y provoca hipercapnia/acidosis respiratoria."),
            ("2. Acceso", "Hasson (abierto) · Veress (cerrado) · Óptico", "En abdomen hostil o múltiples cirugías previas preferir Hasson o punto de Palmer (CSI) lejos de cicatrices medias."),
            ("3. Trócares", "Cámara + trabajo bajo visión directa", "Respetar triangulación (60–90° entre instrumentos) e identificar vasos epigástricos inferiores por transiluminación."),
            ("4. Seguridad", "Bradicardia súbita o sangrado -> desinflar", "Vigilar lesión vascular/intestinal en entrada, embolia gaseosa por CO2 y cerrar fascia en puertos >=10 mm."),
        ],
        nota="Convertir a cirugía abierta es una decisión de seguridad ante anatomía insegura o sangrado difícil.",
    )
    write_clinical_svg(
        "cx-r1-b2-svg-posop-5w",
        "Fiebre posoperatoria (5 W) y complicaciones",
        "Atelectasia · ITU · Herida/ISQ · TVP/TEP · Fármacos y dehiscencia fascial",
        [
            ("1. Día 0–2 Wind", "Atelectasia (pulmón) · Reacción temprana", "Fiebre <38.5 °C: fisioterapia respiratoria, espirometría incentiva y deambulación; buscar causas ocultas si persiste."),
            ("2. Día 3–5 Water", "ITU por sonda · Flebitis · Íleo posop.", "Retirar Foley pronto y solicitar EGO/urocultivo dirigido; íleo mejora con deambulación, chicle y menos opioides."),
            ("3. Día 4–7+ Wound", "ISQ superficial/profunda · Colección/fuga", "Eritema, calor o pus: abrir piel y drenar; salida súbita de líquido asalmonado alerta dehiscencia fascial urgente."),
            ("4. Walk y Wonder", "TVP/TEP · Fármacos · Absceso intraabdominal", "Disnea, taquicardia o asimetría pélvica exigen descartar TEP; revisar accesos venosos, transfusiones y antibióticos."),
        ],
        nota="Las 5 W orientan el estudio, pero nunca sustituyen la exploración física ni descartar fuga.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Valoración preoperatoria y protocolos ERAS
        # =====================================================================
        {
            "esquema": 1,
            "slug": "cx-r1-b2-valoracion-preoperatoria-eras",
            "titulo": "Valoración preoperatoria y protocolos ERAS",
            "anio": "R1",
            "bloque": 2,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Estratificación de riesgo quirúrgico (ASA, RCRI, Caprini), ayuno moderno ASA 2023, normotermia y bundles ERAS perioperatorios",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 68 años con hipertensión controlada, obesidad IMC 33 y capacidad funcional de 5 MET está programado para colectomía electiva por cáncer; lleva 8 horas de ayuno de sólidos y pregunta si puede tomar agua clara o una bebida de carbohidratos: ¿cómo estratificas su riesgo ASA/RCRI/Caprini, qué indicas sobre el ayuno y qué pilares ERAS aplicas antes de entrar a quirófano?",
            "repasoClase": [1, 2, 3, 5, 6, 8],
            "resumen": {
                "intro": "La valoración preoperatoria moderna dejó de ser un trámite de rutina para convertirse en una intervención activa de optimización fisiológica y prevención de complicaciones. Junto con los protocolos ERAS (Enhanced Recovery After Surgery), permite modular la respuesta catabólica al trauma, reducir infecciones de sitio quirúrgico, acortar la estancia hospitalaria y disminuir la mortalidad. Para el R1 de Cirugía General, dominar ASA, RCRI, Caprini, ayuno moderno, normotermia y tromboprofilaxis es el cimiento de todo acto quirúrgico seguro.",
                "secciones": [
                    {
                        "titulo": "1. Estratificación del riesgo quirúrgico: ASA, RCRI y capacidad funcional",
                        "rotulos": [
                            "Clasificación física ASA (I–VI y sufijo E)",
                            "Índice de riesgo cardiaco revisado (RCRI)",
                            "Capacidad funcional en equivalentes metabólicos",
                            "Criterios de urgencia y estudios dirigidos",
                        ],
                        "puntos": [
                            "La escala ASA clasifica el estado físico basal en seis categorías: ASA I sano; ASA II enfermedad sistémica leve sin limitación funcional (hipertensión o diabetes controladas, IMC 30–39.9, tabaquismo activo); ASA III enfermedad sistémica grave con limitación (EPOC moderada, IMC >=40, angina estable, diálisis); ASA IV amenaza constante para la vida; ASA V moribundo; y ASA VI muerte cerebral donador. Toda urgencia añade el sufijo E.",
                            "El Índice de Riesgo Cardiaco Revisado (RCRI de Lee) asigna un punto por cada predictor: cirugía de alto riesgo (intraperitoneal, intratorácica o vascular suprainguinal), cardiopatía isquémica, insuficiencia cardiaca, enfermedad cerebrovascular, diabetes insulinodependiente y creatinina sérica >2.0 mg/dL. Con cero o un punto el riesgo de evento cardiaco mayor es bajo (<6 % en cohortes contemporáneas), mientras que con dos o más puntos el riesgo se eleva significativamente.",
                            "La guía AHA/ACC 2024 enfatiza estimar la capacidad funcional mediante el cuestionario estructurado DASI (Duke Activity Status Index) en lugar de la impresión subjetiva: tolerar al menos cuatro equivalentes metabólicos (subir un piso de escaleras sin detenerse o caminar en plano a paso rápido) predice buena reserva cardiopulmonar. Un paciente con >=4 MET y cirugía no cardiaca electiva habitualmente no requiere pruebas de estrés preoperatorias adicionales.",
                            "En cirugía electiva evita pedir baterías indiscriminadas de laboratorios, radiografía de tórax o electrocardiograma en pacientes jóvenes ASA I asintomáticos sin factores de riesgo, pues generan falsos positivos, retrasos y costos sin mejorar desenlaces. Solicita estudios guiados por edad, comorbilidad y magnitud del procedimiento, recordando que en urgencias quirúrgicas reales (sepsis, hemorragia o perforación) la reanimación rápida y el control de foco no se retrasan por valoraciones extensas.",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b2-svg-eras-riesgo",
                            "Esquema integrador de valoración preoperatoria: ASA/RCRI/Caprini, ayuno moderno ASA 2023, normotermia y bundles ERAS.",
                        ),
                    },
                    {
                        "titulo": "2. Escala de Caprini y estrategia de tromboprofilaxis perioperatoria",
                        "rotulos": [
                            "Componentes clave de la puntuación Caprini",
                            "Categorías de riesgo tromboembólico quirúrgico",
                            "Tromboprofilaxis mecánica y farmacológica",
                            "Profilaxis extendida y contraindicaciones",
                        ],
                        "puntos": [
                            "La escala de Caprini cuantifica el riesgo individual de enfermedad tromboembólica venosa (ETV) sumando puntos por factores de exposición y comorbilidad: un punto (edad 41–60 años, cirugía menor, IMC >25, edema, venas varicosas), dos puntos (edad 61–74 años, cirugía mayor abierta o laparoscópica >45 min, cáncer activo, encamamiento >72 h), tres puntos (edad >=75 años, ETV previa, trombofilia hereditaria) y cinco puntos (EVC reciente, artroplastia electiva o fractura mayor).",
                            "Según la suma total, los pacientes quirúrgicos se estratifican habitualmente en riesgo muy bajo (0 puntos), bajo (1–2 puntos), moderado (3–4 puntos) y alto (>=5 puntos). En cirugía abdominal mayor, oncológica o pélvica la mayoría de los adultos alcanza al menos riesgo moderado a alto, por lo que omitir la estratificación documentada en la nota preoperatoria constituye una falla grave de seguridad del paciente y un riesgo medicolegal.",
                            "La tromboprofilaxis mecánica (compresión neumática intermitente o medias de compresión graduada) se aplica desde el preoperatorio o inicio de quirófano y es la única opción mientras exista sangrado activo o coagulopatía grave. En riesgo moderado a alto sin contraindicación hemorrágica se suma profilaxis farmacológica con heparina de bajo peso molecular (enoxaparina 40 mg SC/24 h ajustada por peso y TFG) o heparina no fraccionada 5,000 UI SC cada 8 a 12 horas.",
                            "Revisa siempre el riesgo de sangrado y el tiempo respecto a anestesia neuroaxial: la colocación o retiro de catéter epidural exige ventanas estrictas tras dosis de HBPM (habitualmente 12 horas para dosis profiláctica y 24 horas para terapéutica) para evitar hematoma epidural. En pacientes sometidos a cirugía oncológica mayor abdominopélvica de alto riesgo trombótico se recomienda extender la HBPM hasta por cuatro semanas posoperatorias tras el egreso.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 64 años con adenocarcinoma de colon, IMC 29 kg/m2, programada para hemicolectomía derecha laparoscópica de 150 minutos sin antecedentes de sangrado ni ETV previa. ¿Cuál es su puntaje Caprini aproximado y qué esquema de tromboprofilaxis corresponde?",
                            "respuesta": "Suma al menos 7 puntos: edad 61–74 (2), IMC >25 (1), cirugía laparoscópica >45 min (2) y malignidad activa (2). Corresponde a riesgo alto: compresión neumática intermitente intraoperatoria más HBPM (enoxaparina 40 mg SC/24 h) iniciada de forma segura y valorada para extensión a 4 semanas posoperatorias.",
                        },
                    },
                    {
                        "titulo": "3. Ayuno preoperatorio moderno y carga de carbohidratos (ASA 2023)",
                        "rotulos": [
                            "Regla 2–4–6–8 de ayuno en adultos sanos",
                            "Carga preoperatoria de carbohidratos claros",
                            "Goma de mascar y actualización modular 2023",
                            "Excepciones por vaciamiento gástrico lento",
                        ],
                        "puntos": [
                            "El ayuno tradicional absoluto desde la medianoche carece de sustento fisiológico y empeora la deshidratación, la ansiedad y la resistencia a la insulina. Las guías ASA vigentes establecen para procedimientos electivos en pacientes sin riesgo de broncoaspiración la regla 2–4–6–8: dos horas para líquidos claros (agua, té sin leche, café negro, jugo sin pulpa), cuatro horas para leche materna, seis horas para comida ligera o leche no humana y ocho horas para comidas grasas o fritas.",
                            "La actualización modular ASA 2023 respalda explícitamente la administración de bebidas claras ricas en carbohidratos complejos (con o sin proteína según protocolo institucional, típicamente maltodextrina al 12.5 %) hasta dos horas antes de la inducción anestésica en adultos sanos. Esta intervención segura reduce el catabolismo posoperatorio, disminuye la resistencia insulínica, atenúa la sed y la ansiedad, y preserva la masa muscular sin aumentar el volumen gástrico residual.",
                            "Respecto a la goma de mascar, la actualización ASA 2023 señala que no se debe retrasar la cirugía electiva de rutina en adultos sanos únicamente por haber masticado chicle antes de la inducción, siempre que se retire antes del procedimiento y no exista ingestión adicional. Confirmar explícitamente la última ingesta y el tipo de alimento durante la pausa preoperatoria sigue siendo indispensable para reducir suspensiones innecesarias.",
                            "Las reglas liberales de ayuno no aplican indiscriminadamente a pacientes con alto riesgo de aspiración pulmonar: obstrucción intestinal, íleo, gastroparesia diabética sintomática, reflujo grave, embarazo avanzado, trauma agudo o uso reciente de agonistas del receptor GLP-1 (como semaglutida o liraglutida). En estos escenarios coordina con anestesiología medidas específicas de protección de vía aérea, ultrasonido gástrico a la cabecera o inducción de secuencia rápida.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Evaluación integral preoperatoria: integración de riesgo cardiopulmonar, fármacos perioperatorios y preparación segura del paciente quirúrgico.",
                        ),
                    },
                    {
                        "titulo": "4. Prevención de hipotermia perioperatoria y control metabólico",
                        "rotulos": [
                            "Mecanismos de pérdida térmica en quirófano",
                            "Consecuencias clínicas de la temperatura <36.0 °C",
                            "Medidas activas de calentamiento y monitoreo",
                            "Control glucémico perioperatorio seguro",
                        ],
                        "puntos": [
                            "Durante la anestesia general y neuroaxial la redistribución interna del calor desde el compartimento central hacia la periferia explica la caída abrupta de la temperatura en la primera hora. A esto se suman las pérdidas por radiación hacia el quirófano frío, convección, evaporación de cavidades abiertas y administración de soluciones o hemoderivados sin calentar, especialmente en cirugías abdominales prolongadas o en pacientes adultos mayores y delgados.",
                            "La hipotermia perioperatoria inadvertida (temperatura central <36.0 °C) no es un hallazgo menor: deteriora la función neutrofílica y la vasoconstricción subcutánea elevando la infección de sitio quirúrgico hasta tres veces, altera la agregación plaquetaria y la cascada de coagulación aumentando el sangrado, prolonga el metabolismo de relajantes musculares, desencadena escalofrío posoperatorio e incrementa el consumo miocárdico de oxígeno favoreciendo arritmias e isquemia.",
                            "La prevención exige un bundle activo desde el área preoperatoria: precalentamiento cutáneo con aire forzado convectivo durante 15 a 30 minutos previos, mantas térmicas activas intraoperatorias, calentadores en línea para líquidos intravenosos y sangre (en especial si el volumen supera 1 L), temperatura de quirófano controlada y cobertura de extremidades. Monitoriza continuamente la temperatura central (esofágica, vesical o nasofaríngea) buscando mantenerla siempre >=36.0 °C.",
                            "Junto con la normotermia, el control glucémico evita hipercatabolismo e infecciones: la meta hospitalaria estándar para la mayoría de los pacientes quirúrgicos es de 140 a 180 mg/dL, evitando hipoglucemias (<70 mg/dL) que duplican la morbimortalidad. Suspende hipoglucemiantes orales como inhibidores SGLT2 tres a cuatro días antes de cirugía electiva por riesgo de cetoacidosis euglucémica, manteniendo esquemas basales ajustados de insulina en lugar de escalas móviles aisladas.",
                        ],
                    },
                    {
                        "titulo": "5. Principios de los protocolos ERAS y manejo preoperatorio",
                        "rotulos": [
                            "Educación, prehabilitación y optimización nutricional",
                            "Evitar preparación mecánica intestinal de rutina",
                            "Fluidoterapia guiada por metas y euvolemia",
                            "Profilaxis de náusea y vómito posoperatorios",
                        ],
                        "puntos": [
                            "Los protocolos ERAS agrupan más de veinte intervenciones basadas en evidencia diseñadas para atenuar el estrés quirúrgico y acelerar la recuperación funcional. Comienzan semanas antes con educación estructurada del paciente, cese de tabaco y alcohol al menos cuatro semanas previas, corrección de anemia preoperatoria (hierro intravenoso en ferropenia), control de desnutrición y prehabilitación con ejercicio aeróbico y respiratorio dirigido en cirugías mayores electivas.",
                            "A diferencia de la práctica histórica, ERAS desaconseja la preparación mecánica intestinal oral sistemática aislada en cirugía electiva de colon, porque induce deshidratación, alteraciones electrolíticas e incomodidad sin reducir infecciones ni fugas. Asimismo, limita la colocación rutinaria de sondas nasogástricas de descompresión y drenajes abdominales profilácticos, ya que retrasan la deambulación, aumentan molestias y no previenen complicaciones anastomóticas ni permiten su diagnóstico temprano confiable.",
                            "La fluidoterapia perioperatoria busca estrictamente un estado de euvolemia (balance cero): tanto la hipovolemia como la sobrecarga hídrica dañan la perfusión tisular. El exceso de cristaloides provoca edema intersticial e intestinal que prolonga el íleo posoperatorio, retrasa la cicatrización anastomótica y aumenta complicaciones cardiopulmonares. En cirugía mayor de alto riesgo se utilizan parámetros dinámicos (variación de presión de pulso) y soluciones balanceadas isotónicas sobre salino al 0.9 %.",
                            "La prevención multimodal de náusea y vómito posoperatorios (NVPO) utiliza la escala de Apfel (sexo femenino, no fumador, antecedente de NVPO o cinetosis y uso de opioides posoperatorios). En pacientes con dos o más factores combina al menos dos antieméticos de distinto mecanismo (por ejemplo, dexametasona en la inducción más ondansetrón al cierre), reduciendo broncoaspiración, dolor de herida y retrasos en la tolerancia oral.",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Vigilancia perioperatoria basada en evidencia: prevención de lesión miocárdica, estabilidad hemodinámica y recuperación segura.",
                        ),
                    },
                    {
                        "titulo": "6. Analgesia multimodal, retiro temprano de dispositivos y recuperación",
                        "rotulos": [
                            "Analgesia multimodal ahorradora de opioides",
                            "Bloqueos regionales y epidural torácica",
                            "Retiro precoz de sonda vesical y accesos",
                            "Inicio temprano de dieta y deambulación",
                        ],
                        "puntos": [
                            "El dolor mal controlado genera respuesta simpática, atelectasias, hiperglucemia e inmovilidad; sin embargo, el uso excesivo de opioides precipita íleo, depresión respiratoria, sedación, retención urinaria y dependencia. La estrategia ERAS establece analgesia multimodal programada desde el preoperatorio combinando paracetamol, antiinflamatorios no esteroideos o inhibidores COX-2 (si función renal y riesgo hemorrágico lo permiten) y coadyuvantes según tipo de cirugía, dejando opioides solo como rescate.",
                            "La anestesia y analgesia regional completan el ahorro de opioides: la analgesia epidural torácica continúa siendo de referencia en laparotomías mayores abiertas (por ejemplo, resecciones pancreáticas o colorrectales abiertas), mientras que en cirugía laparoscópica los bloqueos de pared abdominal como el bloqueo del plano transverso abdominal (TAP) o la infiltración local de puertos ofrecen control analgésico eficaz con menor riesgo de hipotensión y retención urinaria.",
                            "Retirar de forma temprana la sonda vesical (idealmente en las primeras 24 horas posoperatorias en cirugía electiva no pélvica o según estabilidad hemodinámica) reduce de manera directa la tasa de infecciones urinarias asociadas a catéter y elimina una barrera física para caminar. De igual modo, suspender soluciones intravenosas tan pronto como el paciente tolera líquidos orales disminuye la sobrecarga hídrica y facilita el alta hospitalaria segura.",
                            "La movilización temprana (sentarse en reposet el mismo día quirúrgico y caminar distancias progresivas desde el primer día posoperatorio) junto con el reinicio temprano de vía oral (líquidos claros en horas y dieta blanda según tolerancia) previene trombosis venosa, sarcopenia y atelectasias. La adherencia global al protocolo ERAS por encima del 70 % se asocia consistentemente con menor estancia y menos complicaciones mayores.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un residente indica ayuno absoluto de 48 horas, sonda nasogástrica profiláctica, 4 L diarios de solución salina 0.9 % y morfina IV horaria tras una colectomía laparoscópica electiva no complicada. Señala tres desviaciones graves respecto a ERAS y cómo corregirlas.",
                            "respuesta": "1) Ayuno y SNG de rutina: retirar SNG al extubar y ofrecer líquidos claros tempranos el mismo día. 2) Sobrecarga con NaCl 0.9 %: usar cristaloides balanceados en régimen euvolémico y suspender IV al tolerar vía oral. 3) Monoterapia con opioide: cambiar a analgesia multimodal programada (paracetamol + AINE/COX-2 + bloqueo TAP) con opioide solo de rescate.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo preoperatorio: ayuno ASA 2023, Caprini y metas ERAS",
                    "columnas": ["Dominio", "Umbral / Regla clave", "Intervención práctica", "Precaución / Excepción"],
                    "filas": [
                        ["Ayuno líquidos claros", "2 horas previas a inducción", "Agua, té claro o carga de carbohidratos 12.5 %", "Gastroparesia, obstrucción, GLP-1"],
                        ["Ayuno sólidos", "6 h ligero · 8 h comida grasa", "Verificar última comida en la pausa preop", "Urgencia/trauma = estómago lleno"],
                        ["Temperatura central", ">=36.0 °C continua", "Aire forzado convectivo + fluidos tibios", "Hipotermia triplica riesgo de ISQ"],
                        ["Tromboprofilaxis", "Caprini >=3 moderado · >=5 alto", "CNI + HBPM/HNF (extender en oncología)", "Respetar ventana neuroaxial/sangrado"],
                        ["Glucemia perioperatoria", "140–180 mg/dL", "Insulina basal-bolo; suspender iSGLT2 3–4 d", "Evitar hipoglucemia <70 mg/dL"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener ayuno prolongado innecesario con líquidos claros o retrasar una urgencia quirúrgica vital esperando pruebas electivas de estrés cardiaco.",
                    "Omitir la escala de Caprini y la tromboprofilaxis mecánica o farmacológica en cirugía abdominal mayor, oncológica o pélvica.",
                    "Ignorar el uso reciente de agonistas GLP-1, obstrucción intestinal o gastroparesia al aplicar reglas liberales de ayuno de dos horas.",
                    "Permitir hipotermia intraoperatoria (<36.0 °C) sin monitoreo central ni dispositivos activos de calentamiento.",
                    "Administrar HBPM sin verificar los intervalos de seguridad respecto a colocación o retiro de catéter epidural por riesgo de hematoma espinal.",
                ],
                "perlas": [
                    "Una capacidad funcional >=4 MET medida por DASI evita la mayoría de las pruebas cardiacas preoperatorias innecesarias en cirugía electiva.",
                    "La regla moderna de ayuno ASA es 2–4–6–8: líquidos claros y carga de carbohidratos hasta dos horas antes atenúan el catabolismo en pacientes sin riesgo de aspiración.",
                    "Prevenir la hipotermia (<36.0 °C) mediante aire forzado convectivo y fluidos tibios reduce infecciones de sitio quirúrgico, sangrado y arritmias.",
                    "Los inhibidores SGLT2 deben suspenderse tres a cuatro días antes de cirugía electiva por riesgo de cetoacidosis diabética euglucémica perioperatoria.",
                    "En protocolos ERAS, la analgesia multimodal ahorradora de opioides, la euvolemia y el retiro precoz de sondas son tan decisivos como la técnica quirúrgica.",
                ],
            },
            "guion": {
                "entrada": "Una cirugía segura comienza mucho antes de la primera incisión. En este tema integrarás la estratificación moderna del riesgo con ASA, RCRI y Caprini, el ayuno actualizado de la ASA 2023, la prevención activa de hipotermia y los pilares ERAS que transforman el pronóstico posoperatorio del paciente quirúrgico.",
                "puentes": [
                    "Arranquemos con la estratificación formal: cómo combinar ASA, el índice cardiaco RCRI y la capacidad funcional en equivalentes metabólicos para evitar tanto omisiones como estudios innecesarios.",
                    "Con el riesgo cardiopulmonar definido, cuantifiquemos el riesgo tromboembólico con Caprini y traduzcámoslo en tromboprofilaxis segura.",
                    "Ahora desmontemos un dogma clásico: repasemos la regla de ayuno 2–4–6–8, la carga preoperatoria de carbohidratos y las excepciones de vaciamiento gástrico lento.",
                    "Pasemos al cuidado fisiológico invisible dentro de sala: prevención de hipotermia perioperatoria y metas glucémicas seguras.",
                    "Integraremos todo dentro del protocolo ERAS: desde la prehabilitación y el rechazo a la SNG de rutina hasta el balance hídrico euvolémico y la profilaxis de náusea.",
                    "Cerramos con el paso al posoperatorio inmediato: analgesia multimodal ahorradora de opioides, retiro precoz de sondas y movilización temprana.",
                ],
                "cierre": "Llévate cuatro hábitos a cada pase de visita preoperatorio: documenta ASA y Caprini, prescribe ayuno moderno cuando sea seguro, calienta activamente al paciente para sostener >=36.0 °C y diseña un plan ERAS con euvolemia y analgesia multimodal. Demuéstralo en el caso clínico.",
            },
            "guias": [
                {"nombre": "Thompson A et al. — 2024 AHA/ACC/ACS Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery", "anio": 2024, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001285"},
                {"nombre": "Joshi GP et al. — 2023 ASA Practice Guidelines for Preoperative Fasting (Modular Update)", "anio": 2023, "url": "https://pubs.asahq.org/anesthesiology/article/138/2/132/137905/2023-American-Society-of-Anesthesiologists"},
                {"nombre": "Gustafsson UO et al. — Guidelines for Perioperative Care in Elective Colorectal Surgery: ERAS Society Recommendations", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30426190/"},
                {"nombre": "Anderson DR et al. — ASH 2019 Guidelines for Prevention of VTE in Surgical Hospitalized Patients", "anio": 2019, "url": "https://doi.org/10.1182/bloodadvances.2019000975"},
            ],
            "tarjetas": [
                card("¿Qué significa el sufijo 'E' añadido a la clasificación ASA y cómo modifica la valoración?", "Indica cirugía de urgencia (Emergency), cuando el retraso pone en riesgo la vida o una extremidad; la reanimación y control de foco prevalecen sobre estudios electivos."),
                card("¿Cuáles son los seis factores del Índice de Riesgo Cardiaco Revisado (RCRI de Lee)?", "Cirugía de alto riesgo, cardiopatía isquémica, insuficiencia cardiaca, enfermedad cerebrovascular, diabetes insulinodependiente y creatinina sérica >2.0 mg/dL."),
                card("¿Qué umbral de capacidad funcional (MET) predice menor riesgo cardiaco en cirugía no cardiaca electiva?", "Al menos 4 MET (ej. subir un piso de escaleras sin detenerse o caminar rápido en plano), evaluado idealmente con cuestionario DASI."),
                card("¿Cómo se interpreta la regla moderna de ayuno preoperatorio 2–4–6–8 de la ASA?", "2 h líquidos claros, 4 h leche materna, 6 h comida ligera o leche no humana y 8 h comidas grasas o fritas en pacientes sin riesgo de aspiración."),
                card("¿Qué beneficio aporta la carga preoperatoria de carbohidratos claros 2 h antes de la inducción?", "Atenúa la resistencia a la insulina, reduce el catabolismo proteico posoperatorio, calma sed y ansiedad y no aumenta el residuo gástrico."),
                card("¿Qué fármacos metabólicos deben suspenderse 3 a 4 días antes de cirugía electiva por riesgo de cetoacidosis euglucémica?", "Los inhibidores SGLT2 (empagliflozina, dapagliflozina, canagliflozina), manteniendo control glucémico basal seguro con insulina si es preciso."),
                card("¿Cuál es la meta de glucemia perioperatoria para la mayoría de los pacientes quirúrgicos hospitalizados?", "140 a 180 mg/dL, evitando estrictamente hipoglucemias (<70 mg/dL) y prefiriendo insulina basal-bolo sobre escalas móviles aisladas."),
                card("¿Qué puntaje de Caprini define riesgo alto de ETV en cirugía y qué profilaxis exige?", "Caprini >=5 puntos; exige compresión neumática intermitente más HBPM/HNF (y extensión a 4 semanas tras cirugía oncológica abdominopélvica mayor)."),
                card("¿Qué temperatura central define hipotermia perioperatoria y cuáles son sus tres daños quirúrgicos mayores?", "Temperatura central <36.0 °C; aumenta hasta 3 veces la ISQ, induce coagulopatía con mayor sangrado y favorece escalofrío e isquemia miocárdica."),
                card("¿Qué medida activa es más eficaz para prevenir la hipotermia intraoperatoria?", "Precalentamiento cutáneo y calentamiento activo con aire forzado convectivo, combinado con calentadores de líquidos intravenosos y monitoreo central continuo."),
                card("¿Por qué el protocolo ERAS recomienda evitar la sobrecarga hídrica y preferir cristaloides balanceados?", "Porque el exceso de líquidos produce edema intestinal que prolonga el íleo, compromete anastomosis y eleva complicaciones pulmonares."),
                card("¿Cuáles son los cuatro factores de riesgo de la escala de Apfel para NVPO?", "Sexo femenino, no fumador, antecedente de náusea/vómito posoperatorio o cinetosis y uso previsto de opioides posoperatorios."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 62 años con hipertensión bien controlada, diabetes tipo 2 tratada con metformina, IMC de 32 kg/m2 y capacidad funcional de 6 MET en el DASI se someterá a colecistectomía laparoscópica electiva. ¿Qué clasificación ASA y conducta respecto a pruebas cardiacas corresponde?",
                    [
                        "ASA III; solicitar gammagrafía de perfusión miocárdica",
                        "ASA II; proceder sin pruebas cardiacas de estrés adicionales",
                        "ASA IV; diferir cirugía 6 meses para rehabilitación",
                        "ASA I; indicar únicamente ayuno de 12 horas",
                    ],
                    1,
                    "Hipertensión y diabetes controladas con IMC 30–39.9 corresponden a ASA II; con capacidad funcional >=4 MET y cirugía de riesgo bajo-intermedio no requiere pruebas de estrés.",
                ),
                preg(
                    "¿Cuál de las siguientes indicaciones cumple correctamente con la guía ASA 2023 de ayuno preoperatorio en un adulto sano programado para hernioplastia inguinal electiva?",
                    [
                        "Ayuno total de agua y sólidos desde la medianoche anterior",
                        "Bebida clara rica en carbohidratos hasta 2 horas antes y comida ligera hasta 6 horas antes de la inducción",
                        "Leche con café 2 horas antes y sándwich de tocino 6 horas antes",
                        "Suspender la cirugía por haber masticado chicle 3 horas antes aunque lo escupió",
                    ],
                    1,
                    "La ASA 2023 avala líquidos claros (incluyendo carbohidratos claros) hasta 2 h antes y comida ligera hasta 6 h antes; la goma de mascar no obliga a cancelar si no se ingirió.",
                ),
                preg(
                    "Una paciente de 66 años usa semaglutida semanal para diabetes tipo 2 y refiere náusea y saciedad temprana frecuente. Se programa para colectomía electiva. ¿Qué consideración preoperatoria es la más importante?",
                    [
                        "Aplicar sin cambios el protocolo de líquidos claros hasta 2 h antes sin avisar a anestesia",
                        "Reconocer el riesgo de vaciamiento gástrico retardado y coordinar con anestesiología manejo específico de vía aérea o suspensión/dieta líquida según protocolo vigente",
                        "Administrar doble dosis de metformina la mañana de la cirugía",
                        "Sustituir la anestesia por sedación profunda sin protección de vía aérea",
                    ],
                    1,
                    "Los agonistas GLP-1 y la gastroparesia sintomática retardan el vaciamiento gástrico e incrementan riesgo de aspiración; exigen individualización y coordinación estrecha con anestesiología.",
                ),
                preg(
                    "Un varón de 70 años con cáncer gástrico e IMC de 28 kg/m2 va a gastrectomía abierta de 4 horas. ¿Cuál es el esquema óptimo de tromboprofilaxis perioperatoria si su función renal y plaquetas son normales?",
                    [
                        "Solo deambulación al tercer día posoperatorio",
                        "Compresión neumática intermitente intraoperatoria más HBPM posoperatoria, valorando extensión hasta 4 semanas al egreso",
                        "Ácido acetilsalicílico 100 mg VO como única medida",
                        "Colocación profiláctica de filtro de vena cava inferior",
                    ],
                    1,
                    "Suma Caprini muy alto (edad, malignidad, IMC >25, cirugía mayor abierta), por lo que requiere profilaxis mecánica + farmacológica combinada y extensión posalta en cáncer abdominal mayor.",
                ),
                preg(
                    "Durante una laparotomía prolongada, la temperatura esofágica desciende a 35.1 °C. ¿Cuál de las siguientes consecuencias fisiopatológicas está directamente asociada con esta hipotermia?",
                    [
                        "Disminución del riesgo de infección de sitio quirúrgico por efecto bacteriostático",
                        "Alteración de la función plaquetaria con mayor sangrado y aumento sustancial del riesgo de ISQ",
                        "Aceleración del metabolismo de bloqueadores neuromusculares",
                        "Prevención de arritmias auriculares posoperatorias",
                    ],
                    1,
                    "La hipotermia (<36.0 °C) deteriora coagulación y defensa inmune local, incrementando sangrado, ISQ, escalofrío y consumo miocárdico de oxígeno.",
                ),
                preg(
                    "¿Cuál de los siguientes antidiabéticos debe suspenderse 3 a 4 días antes de una cirugía abdominal mayor electiva para evitar cetoacidosis diabética euglucémica?",
                    [
                        "Insulina glargina basal en dosis reducida",
                        "Empagliflozina (inhibidor SGLT2)",
                        "Sitagliptina una semana antes",
                        "Insulina lispro en bolo posprandial",
                    ],
                    1,
                    "Los inhibidores SGLT2 se asocian con cetoacidosis euglucémica perioperatoria desencadenada por ayuno y estrés quirúrgico; requieren suspensión 3–4 días previos.",
                ),
                preg(
                    "Una mujer de 42 años no fumadora con antecedente de mareo en carretera se someterá a colecistectomía laparoscópica con probable uso de opioide de rescate. ¿Cuál es su puntaje de Apfel y la profilaxis recomendada para NVPO?",
                    [
                        "Apfel 1; no requiere antieméticos profilácticos",
                        "Apfel 4 (muy alto riesgo); profilaxis multimodal con al menos dos antieméticos de distinto mecanismo (ej. dexametasona + ondansetrón)",
                        "Apfel 2; solo sonda nasogástrica al terminar",
                        "Apfel 0; indicar metoclopramida oral al día siguiente",
                    ],
                    1,
                    "Reúne los 4 factores de Apfel (mujer, no fumadora, cinetosis/NVPO previa, opioides); requiere profilaxis antiemética combinada intraoperatoria.",
                ),
                preg(
                    "En un protocolo ERAS para resección colorrectal electiva laparoscópica, ¿qué combinación refleja mejor las recomendaciones vigentes?",
                    [
                        "Preparación mecánica sola, SNG profiláctica 48 h y 4 L de NaCl 0.9 % diario",
                        "Carga de carbohidratos 2 h antes, normotermia activa, fluidoterapia euvolémica con soluciones balanceadas, analgesia multimodal y movilización temprana",
                        "Ayuno desde el mediodía previo, morfina IV horaria y reposo en cama 72 h",
                        "Sonda vesical durante 5 días y transfusión liberal con hemoglobina <10 g/dL",
                    ],
                    1,
                    "ERAS busca atenuar la respuesta al estrés mediante carbohidratos claros, normotermia, euvolemia, analgesia multimodal ahorradora de opioides y recuperación funcional precoz.",
                ),
            ],
            "caso": {
                "titulo": "Optimización preoperatoria ERAS en colectomía electiva",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta preoperatoria a una mujer de 66 años con cáncer de sigmoides no obstructivo, IMC 31 kg/m2, hipertensión controlada y diabetes tipo 2 tratada con empagliflozina y metformina. Sube un piso de escaleras sin disnea (5 MET). Está programada para colectomía laparoscópica electiva en 7 días. ¿Cuál es tu primera prioridad de optimización?",
                        "opciones": [
                            {
                                "t": "Documentar ASA II y Caprini alto, suspender empagliflozina 3–4 días antes, explicar el protocolo ERAS con carga de carbohidratos y planear tromboprofilaxis combinada",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente abordaje integral: estratifica riesgo real, previene cetoacidosis euglucémica y prepara los pilares ERAS sin retrasar innecesariamente la cirugía oncológica.",
                            },
                            {
                                "t": "Solicitar cateterismo cardiaco diagnóstico de rutina porque tiene más de 65 años",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Conducta inapropiada: con buena capacidad funcional (>=4 MET) y sin síntomas isquémicos, el cateterismo rutinario carece de indicación y retrasa el tratamiento del cáncer.",
                            },
                            {
                                "t": "Indicar ayuno absoluto de 14 horas y mantener empagliflozina hasta la mañana de la cirugía",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble error: el ayuno prolongado agrava el catabolismo y mantener un inhibidor SGLT2 expone a cetoacidosis diabética euglucémica perioperatoria.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La mañana de la cirugía la paciente está tranquila, con glucemia de 154 mg/dL, temperatura basal 36.6 °C y tomó su bebida de carbohidratos claros 2.5 horas antes. Al entrar a quirófano, el anestesiólogo planea catéter epidural o bloqueo TAP y te pregunta por la preparación intraoperatoria. ¿Qué indicas?",
                        "opciones": [
                            {
                                "t": "Colocar aire forzado convectivo con meta >=36.0 °C, compresión neumática intermitente desde el inicio, fluidos tibios balanceados y profilaxis multimodal de NVPO (dexametasona + ondansetrón)",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Perfecto: integra normotermia activa, tromboprofilaxis mecánica inmediata, euvolemia y profilaxis antiemética por puntaje de Apfel alto.",
                            },
                            {
                                "t": "Omitir la compresión neumática porque ya recibirá antibiótico profiláctico y mantener sala a 16 °C sin manta térmica",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error crítico: la hipotermia (<36.0 °C) triplica las ISQ y aumenta sangrado; el antibiótico no sustituye la tromboprofilaxis mecánica.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "La colectomía laparoscópica concluye sin sangrado significativo ni incidencias; el anestesiólogo colocó bloqueo TAP bilateral. ¿Qué paquete de órdenes posoperatorias inmediatas aplicas en piso?",
                        "opciones": [
                            {
                                "t": "Paracetamol y AINE/COX-2 programados con opioide solo de rescate, retirar SNG al extubar, líquidos claros tempranos, deambulación el mismo día, retirar Foley en <=24 h y HBPM en horario seguro (valorando extensión a 4 semanas)",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Manejo ERAS impecable: acelera la recuperación intestinal, minimiza infecciones y reduce la estancia hospitalaria con seguridad.",
                            },
                            {
                                "t": "Ayuno absoluto 4 días, sonda nasogástrica por débito, reposo estricto y morfina IV cada 4 horas por horario",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Esas órdenes retrógradas promueven íleo, atelectasia, infección urinaria y ETV sin aportar protección alguna a la anastomosis.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La paciente tolera líquidos claros a las 6 horas, camina por el pasillo en el día 1 sin náuseas y egresa al día 3 con enoxaparina profiláctica extendida por 4 semanas y datos de alarma claros. Dominaste la integración práctica de valoración preoperatoria y ERAS.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Asepsia, antisepsia y seguridad en quirófano
        # =====================================================================
        {
            "esquema": 1,
            "slug": "cx-r1-b2-asepsia-antisepsia-seguridad-oms",
            "titulo": "Asepsia, antisepsia y seguridad en quirófano",
            "anio": "R1",
            "bloque": 2,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Lavado quirúrgico, vestimenta estéril, antisepsia de la piel, lista de verificación de cirugía segura OMS y ergonomía del cirujano",
            "minutos": 18,
            "preguntaInicial": "Antes de una laparotomía urgente, el circulante aplica clorhexidina alcohólica en abdomen, el R1 se viste con bata y guantes pero apoya brevemente una mano bajo la cintura y nadie ha verificado la profilaxis antibiótica ni el sitio marcado: ¿qué brechas de seguridad detectas y cómo las corriges antes de incidir?",
            "repasoClase": [1, 2, 3, 4, 6, 7],
            "resumen": {
                "intro": "El quirófano es un entorno de alta complejidad donde una sola brecha de esterilidad, comunicación o postura puede traducirse en infección de sitio quirúrgico, cirugía en sitio equivocado, incendio eléctrico o lesión osteomuscular crónica del cirujano. Dominar los principios de asepsia y antisepsia, la vestimenta estéril, la Lista de Verificación de Cirugía Segura de la OMS y la ergonomía constituye la disciplina profesional esencial del residente de primer año desde su primer día en sala.",
                "secciones": [
                    {
                        "titulo": "1. Lavado quirúrgico y preparación antiséptica de la piel",
                        "rotulos": [
                            "Objetivo del lavado y flora transitoria/residente",
                            "Fricción con solución hidroalcohólica vs cepillado",
                            "Antisepsia cutánea: clorhexidina vs yodopovidona",
                            "Tiempos de secado y prevención de incendios",
                        ],
                        "puntos": [
                            "La higiene quirúrgica de manos elimina la flora transitoria y reduce la residente antes de enguantarse, protegiendo al paciente si ocurre microperforación del guante. Las uñas se mantienen cortas, limpias y sin esmalte ni postizos; anillos, relojes y pulseras se retiran antes del lavado según las recomendaciones de la OMS.",
                            "La OMS respalda con igual eficacia el lavado con jabón antimicrobiano (clorhexidina al 4 % o yodopovidona al 7.5 %) y la fricción hidroalcohólica validada (dos a cinco minutos), con menor irritación cutánea en esta última. El primer lavado del día incluye limpieza subungueal; evita cepillar vigorosamente la piel porque las microabrasiones aumentan la colonización bacteriana.",
                            "En piel intacta, la OMS prefiere antisépticos alcohólicos —clorhexidina al 2 % en alcohol isopropílico al 70 %— sobre yodopovidona acuosa, por su inicio rápido y efecto residual prolongado. En mucosas, conjuntiva, oído medio o heridas abiertas extensas se evitan vehículos alcohólicos y se emplean soluciones acuosas seguras como yodopovidona.",
                            "Aplica la antisepsia desde la incisión hacia la periferia de forma concéntrica sin regresar jamás con una gasa contaminada al centro. Respeta el secado completo al aire (unos tres minutos en soluciones alcohólicas): asegura máxima acción bactericida y evita que vapores o acúmulos de alcohol se enciendan con la energía monopolar.",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b2-svg-asepsia-oms",
                            "Mapa visual de seguridad en quirófano: antisepsia cutánea, límites de barrera estéril, tres pausas OMS y ergonomía.",
                        ),
                    },
                    {
                        "titulo": "2. Vestimenta estéril, colocación de guantes y disciplina del campo",
                        "rotulos": [
                            "Reglas anatómicas de la zona estéril",
                            "Técnica cerrada y técnica asistida de guantes",
                            "Manejo de contaminación y doble guante",
                            "Tránsito seguro y flujo laminar en sala",
                        ],
                        "puntos": [
                            "La vestimenta estéril transforma al equipo en parte activa de la barrera antimicrobiana, pero tiene límites geométricos estrictos: en la bata quirúrgica únicamente se consideran estériles la cara anterior desde el nivel del pecho hasta la cintura (o nivel de la mesa estéril) y las mangas desde cinco centímetros arriba del codo hasta el puño. La espalda, el cuello, las axilas y cualquier segmento por debajo de la cintura se consideran no estériles.",
                            "La colocación de bata se realiza sujetándola por su cara interna y alejada del cuerpo; los guantes estériles propios se colocan mediante técnica cerrada (sin exponer los dedos desnudos fuera del puño elástico) para minimizar el riesgo de contaminación con la piel. Cuando un miembro ya vestido ayuda al cirujano (técnica asistida), abre el guante presentando el pulgar hacia el operador y protege sus propios dedos enrollando el puño.",
                            "En procedimientos de alto riesgo de perforación (cirugía de trauma, ortopedia, cierres fasciales o pacientes con riesgo serológico) el doble guante —idealmente con par interno de color contrastante indicador— reduce significativamente las punciones cutáneas inadvertidas. Ante cualquier desgarro, perforación o contacto accidental con un objeto no estéril, el miembro contaminado debe anunciarlo de inmediato en voz alta y reemplazar guante o bata sin minimizar el incidente.",
                            "Las puertas del quirófano permanecen cerradas para conservar la presión positiva respecto a los pasillos y reducir el recambio bacteriano aéreo. Al desplazarse entre miembros estériles se pasa frente a frente o espalda con espalda, nunca pasando entre la mesa de instrumentación y el campo ni dando la espalda a una superficie estéril. Si un instrumento toca la orilla colgante inferior de un campo o cae bajo la mesa se descarta de inmediato.",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Vestimenta estéril quirúrgica: bata, guantes y límites de esterilidad desde los hombros/cintura y antebrazo distal.",
                        ),
                    },
                    {
                        "titulo": "3. Rasurado, profilaxis antibiótica y prevención ambiental de ISQ",
                        "rotulos": [
                            "Eliminación del vello con rasuradora eléctrica",
                            "Temporización y redosificación antibiótica",
                            "Oxigenación, normotermia y control del tránsito",
                            "Manejo de cables y protección ocular/facial",
                        ],
                        "puntos": [
                            "El vello no debe retirarse de forma rutinaria a menos que interfiera directamente con la incisión o la fijación de campos adhesivos. Cuando resulta necesario retirarlo, la OMS y el CDC exigen usar recortadora eléctrica (clipper) inmediatamente antes de la cirugía y prohíben terminantemente el rasurado con navaja, porque las microlaceraciones epidérmicas favorecen la colonización bacteriana e incrementan de forma comprobada la infección de sitio quirúrgico.",
                            "Aunque la profilaxis antibiótica suele integrarse en el tema de infecciones, su ejecución pertenece al tiempo de seguridad en quirófano: el antibiótico profiláctico debe infundirse dentro de los 60 minutos previos a la incisión (hasta 120 minutos para vancomicina o fluoroquinolonas). Se redosifica intraoperatoriamente cuando el procedimiento supera dos vidas medias del fármaco o cuando existe sangrado mayor de 1,500 mL en adultos, manteniendo concentraciones tisulares eficaces al cierre.",
                            "Limitar el número de personas dentro de la sala, restringir el tránsito innecesario y evitar conversaciones ajenas al procedimiento disminuyen la carga de partículas transportadas por el aire. Complementariamente, cubrir con apósitos estériles secos al cierre, evitar derrames de líquidos en el suelo y mantener un manejo riguroso de la ropa contaminada reducen los riesgos infecciosos y laborales para todo el equipo quirúrgico.",
                            "El equipo quirúrgico también protege su propia integridad biológica mediante equipo de protección personal completo: gorro que cubra totalmente el cabello, cubrebocas ajustado de alto filtrado, protección ocular antisalpicaduras y zapato cerrado impermeable. Los objetos punzocortantes (bisturíes, agujas) se transfieren preferiblemente mediante zona neutra (bandeja magnética o riñón), anunciando verbalmente cada pase para evitar punciones accidentales con riesgo de transmisión hemática.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una hernioplastia con malla se perfora el guante izquierdo del primer ayudante al pasar un punto y el circulante observa que no se retiró el vello púbico con navaja la noche previa (se recortó con clipper en sala). ¿Qué conducta es correcta respecto al guante y cómo evalúas el manejo del vello?",
                            "respuesta": "El manejo del vello con clipper en sala fue correcto (la navaja la noche previa está contraindicada por microlesiones). Respecto al guante perforado, debe detenerse el contacto con el campo, anunciarlo en voz alta y cambiar inmediatamente el guante mediante técnica asistida estéril antes de manipular la malla.",
                        },
                    },
                    {
                        "titulo": "4. Lista de verificación de cirugía segura de la OMS (tres pausas)",
                        "rotulos": [
                            "Fase 1: Entrada (Sign In) antes de inducción",
                            "Fase 2: Pausa quirúrgica (Time Out) pre-incisión",
                            "Fase 3: Salida (Sign Out) antes de salir",
                            "Cultura de voz alta y jerarquía plana",
                        ],
                        "puntos": [
                            "La Lista de Verificación de Cirugía Segura de la OMS demostró reducciones significativas en mortalidad y complicaciones mayores al estandarizar tres momentos críticos de comunicación. La Entrada (Sign In) ocurre antes de la inducción anestésica con presencia del anestesiólogo y enfermería: confirma identidad del paciente, sitio quirúrgico marcado, consentimiento informado, funcionamiento del oxímetro, alergias conocidas, riesgo de vía aérea difícil o broncoaspiración y riesgo de sangrado >500 mL.",
                            "La Pausa Quirúrgica (Time Out) se ejecuta inmediatamente antes de la incisión cutánea con todo el equipo detenido y atento: cada integrante se presenta por nombre y función si no se conocen; se reconfirma paciente, procedimiento y lado exacto en voz alta; se verifica la administración del antibiótico profiláctico en la última hora, la disponibilidad de imágenes esenciales y los pasos críticos o contingencias de sangrado e implantes.",
                            "La Salida (Sign Out) se realiza antes de que el paciente abandone la sala (habitualmente al iniciar el cierre de piel o justo al concluir): confirma el nombre exacto del procedimiento realizado, el recuento completo y concordante de gasas, compresas, agujas e instrumental, el etiquetado correcto de las piezas quirúrgicas con lectura en voz alta del nombre del paciente y los problemas de equipos o indicaciones prioritarias para la recuperación posoperatoria.",
                            "El éxito de la lista nunca depende de llenar casillas de memoria ni de firmarla al terminar la jornada, sino de ejercer una comunicación activa con jerarquía plana: cualquier integrante —estudiante, circulante, instrumentista o residente— debe sentirse seguro para detener el procedimiento si detecta discrepancia en el lado marcado, falta de antibiótico o conteo incompleto. Si el recuento falla, se detiene el cierre, se busca exhaustivamente y se toma radiografía portátil si persiste.",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Configuración del campo estéril quirúrgico y organización de barreras e instrumental durante la pausa de seguridad.",
                        ),
                    },
                    {
                        "titulo": "5. Marcaje de sitio, conteo quirúrgico y prevención de eventos centinela",
                        "rotulos": [
                            "Reglas del marcaje lateral y consentimiento",
                            "Protocolo estricto de conteo de gasas e instrumental",
                            "Manejo de pieza quirúrgica y trazabilidad",
                            "Prevención de incendios en el campo quirúrgico",
                        ],
                        "puntos": [
                            "Los eventos centinela quirúrgicos (cirugía en paciente o sitio equivocado, retención inadvertida de cuerpos extraños e incendios en quirófano) son casi por completo prevenibles. El marcaje del sitio quirúrgico aplica a todo órgano par, nivel vertebral, dedo o lateralidad; debe hacerlo el cirujano responsable o un miembro capacitado con marcador indeleble antes de la sedación, idealmente con el paciente despierto participando activamente y permaneciendo visible tras la antisepsia.",
                            "La retención de gasas o compresas (gossypiboma) produce abscesos, fístulas y reoperaciones catastróficas. Exige tres recuentos sistemáticos: inicial (antes de incidir), al iniciar cierre de cavidad (peritoneo o fascia) y final (piel). Toda gasa o compresa introducida en abdomen debe contar con hilo radiopaco visible e idealmente permanecer montada en pinza o con cola fuera del campo en cavidades profundas o trauma masivo.",
                            "El manejo incorrecto de muestras patológicas genera errores diagnósticos irreversibles: toda pieza (apéndice, vesícula, tumor o ganglio) debe colocarse en recipiente adecuado con formol al 10 % (excepto estudios transoperatorios en fresco o cultivos en solución estéril), etiquetarse frente al equipo con dos identificadores del paciente, lateralidad y orientación anatómica con hilos si aplica, y registrarse de inmediato en la solicitud de patología.",
                            "El incendio quirúrgico requiere la tríada clásica: oxidante (oxígeno suplementario u óxido nitroso cerca de vía aérea o cabeza/cuello), combustible (gasas secas, vello, campos, alcohol aún húmedo) y fuente de ignición (electrobisturí, fibra óptica o láser). Minimiza la concentración de oxígeno inspirado bajo campos cercanos al rostro, espera siempre el secado total de antisépticos alcohólicos y mantén electrobisturíes dentro de su funda aislante cuando no se activen.",
                        ],
                    },
                    {
                        "titulo": "6. Ergonomía quirúrgica y prevención de lesiones ocupacionales",
                        "rotulos": [
                            "Altura ideal de mesa y postura neutra",
                            "Ergonomía específica en cirugía laparoscópica",
                            "Distribución de monitores y pedales",
                            "Micropausas, fatiga y prevención de lesiones",
                        ],
                        "puntos": [
                            "El dolor cervical, lumbar y de hombros afecta a muchos cirujanos y reduce la precisión técnica. En cirugía abierta ajusta la mesa a nivel de los codos (ligeramente debajo si se requiere fuerza vertical), mantén hombros relajados, flexión cervical <20° y usa banquito estable ante diferencias de estatura.",
                            "La laparoscopía aumenta la carga biomecánica por posturas estáticas. Coloca la mesa más baja que en cirugía abierta (codos en flexión de 90–120° y mangos a nivel de cintura), alinea eje visual, manos y órgano blanco, y utiliza empuñaduras ergonómicas que eviten desviación cubital.",
                            "Sitúa el monitor principal directamente frente al cirujano (sin giro cervical) con el centro entre 15° y 25° bajo el horizonte ocular, a uno o dos metros según tamaño. Alinea los pedales de energía con el pie dominante evitando apoyo inestable prolongado.",
                            "Realiza micropausas de 60 a 90 segundos cada media hora en casos largos para relajar hombros, estirar cuello y alternar peso sobre tapetes antifatiga. Descansar antes de guardias críticas, hidratarse y pedir relevo ante fatiga extrema fortalecen la seguridad quirúrgica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un R1 de 1.85 m ayuda en una colecistectomía laparoscópica con el monitor colocado alto y a su derecha; a los 40 minutos presenta dolor cervical y tensión en ambos trapecios. ¿Qué tres ajustes ergonómicos inmediatos debes realizar?",
                            "respuesta": "1) Reubicar o girar un segundo monitor directamente frente a su línea visual evitando rotación cervical. 2) Bajar la altura del monitor hasta que el centro quede 15–25° por debajo de sus ojos. 3) Ajustar la mesa de modo que sus codos permanezcan relajados en 90–120° sin elevar los hombros, usando tapete antifatiga y realizando micropausas de estiramiento.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Las tres pausas de la Lista de Verificación de Cirugía Segura OMS",
                    "columnas": ["Fase OMS", "Momento exacto", "Verificaciones críticas mínimas", "Responsable de coordinar"],
                    "filas": [
                        ["Entrada (Sign In)", "Antes de inducción anestésica", "Identidad, sitio marcado, alergias, oxímetro, vía aérea, sangrado >500 mL", "Enfermería + anestesiología"],
                        ["Pausa (Time Out)", "Justo antes de incidir piel", "Presentación, lado/procedimiento, antibiótico <=60 min, imágenes, eventos críticos", "Cirujano + todo el equipo"],
                        ["Salida (Sign Out)", "Antes de salir de quirófano", "Procedimiento real, conteo exacto, etiqueta de pieza, equipos y plan posop", "Enfermería + cirujano"],
                    ],
                },
                "banderas_rojas": [
                    "Activar el electrobisturí sobre piel con clorhexidina alcohólica aún húmeda o con oxígeno acumulado bajo campos faciales: riesgo inmediato de incendio quirúrgico.",
                    "Rasurar el vello corporal con navaja la noche previa a la cirugía en lugar de usar recortadora eléctrica (clipper) en sala si realmente estorba.",
                    "Continuar el cierre fascial o cutáneo ante un conteo incompleto de gasas, compresas o agujas sin búsqueda exhaustiva ni radiografía portátil de control.",
                    "Ocultar o minimizar una perforación de guante o contacto con superficie no estéril por miedo a interrumpir al cirujano titular.",
                    "Realizar una pausa quirúrgica (Time Out) ficticia o firmada al final de la cirugía sin detener al equipo antes de la incisión.",
                ],
                "perlas": [
                    "La clorhexidina al 2 % en alcohol isopropílico al 70 % es el antiséptico preferido por la OMS en piel intacta, pero siempre exige secado completo antes de la energía.",
                    "Solo el frente de la bata entre el pecho y la cintura y las mangas desde 5 cm arriba del codo hasta el puño se consideran estériles.",
                    "La antibióticoprofilaxis debe infundirse dentro de los 60 min previos a incidir (120 min para vancomicina/fluoroquinolonas) y redosificarse en cirugías largas o sangrantes.",
                    "El pase seguro de punzocortantes en zona neutra y el doble guante con indicador de color reducen sustancialmente el riesgo de lesión percutánea.",
                    "En laparoscopía, alinear el monitor frente a los ojos (15° abajo) y bajar la mesa a la altura del codo previene lesiones cervicales y mejora la precisión.",
                ],
            },
            "guion": {
                "entrada": "La técnica quirúrgica brillante pierde valor si ocurre una infección prevenible, una gasa olvidada o un error de lateralidad. En esta clase dominarás el lavado y la antisepsia basada en evidencia, la disciplina estricta del campo estéril, las tres pausas de la OMS y los principios ergonómicos que cuidan tu cuerpo durante toda la residencia.",
                "puentes": [
                    "Empecemos desde el lavabo: diferencia entre lavado tradicional y fricción hidroalcohólica, elección del antiséptico cutáneo y secado seguro.",
                    "Ya en la puerta de sala, repasemos los límites exactos de la bata estéril, la colocación de guantes y el manejo sin silencios ante cualquier contaminación.",
                    "Sumemos medidas complementarias de prevención de ISQ: uso de clipper en lugar de navaja, tiempo antibiótico exacto y pase seguro de punzocortantes.",
                    "Ahora detengamos el reloj en la herramienta de seguridad más costo-efectiva de la medicina: las tres pausas obligatorias de la Lista OMS.",
                    "Profundicemos en la prevención de eventos centinela: marcaje lateral, conteo estricto de gasas, trazabilidad de piezas y tríada del incendio quirúrgico.",
                    "Cerramos cuidando al operador: ergonomía en cirugía abierta y laparoscópica, posición de monitores y micropausas para prevenir fatiga y lesiones.",
                ],
                "cierre": "Lleva esta regla a cada cirugía: habla fuerte durante la pausa OMS, anuncia de inmediato cualquier contaminación, exige secado completo del alcohol antes de dar energía y ajusta tu mesa y monitor antes del primer punto. Aplícalo ahora en el caso clínico.",
            },
            "guias": [
                {"nombre": "World Health Organization — Surgical Safety Checklist & Implementation Manual", "anio": 2009, "url": "https://iris.who.int/handle/10665/44186"},
                {"nombre": "World Health Organization — Safe Surgery Programme", "anio": 2024, "url": "https://www.who.int/teams/patient-safety/safe-surgery"},
                {"nombre": "World Health Organization — Global Guidelines for the Prevention of Surgical Site Infection (2nd ed.)", "anio": 2018, "url": "https://www.who.int/publications/i/item/9789241550475"},
                {"nombre": "SAGES — Fundamentals and Safety Resources for Minimally Invasive Surgery", "anio": 2024, "url": "https://www.sages.org"},
            ],
            "tarjetas": [
                card("¿Qué antiséptico cutáneo prefiere la OMS en piel intacta antes de la incisión quirúrgica?", "Gluconato de clorhexidina al 2 % en alcohol isopropílico al 70 % (salvo mucosas, conjuntiva o heridas abiertas), respetando su secado completo."),
                card("¿Cuánto tiempo dura habitualmente la fricción quirúrgica con solución hidroalcohólica y qué evita?", "De 2 a 5 minutos según fabricante; iguala la eficacia del lavado con jabón antimicrobiano y produce menor abrasión cutánea."),
                card("¿Qué partes exactas de la bata quirúrgica puesta se consideran estériles?", "Solo la parte anterior desde el nivel del pecho hasta la cintura/mesa y las mangas desde 5 cm arriba del codo hasta el puño; espalda y axilas no son estériles."),
                card("¿Cuándo y con qué instrumento se debe retirar el vello del sitio quirúrgico si estorba la incisión?", "Inmediatamente antes de la cirugía con recortadora eléctrica (clipper); jamás rasurar con navaja la noche previa por microabrasiones que elevan ISQ."),
                card("¿En qué ventana temporal previa a la incisión debe administrarse la profilaxis antibiótica estándar?", "Dentro de los 60 minutos previos (o hasta 120 minutos para vancomicina y fluoroquinolonas), redosificando en cirugías largas o con sangrado >1,500 mL."),
                card("¿Cuáles son las tres fases de la Lista de Verificación de Cirugía Segura de la OMS?", "Entrada (Sign In, pre-inducción), Pausa Quirúrgica (Time Out, pre-incisión) y Salida (Sign Out, antes de dejar la sala)."),
                card("¿Qué acción es obligatoria si el conteo de gasas o agujas no coincide antes de cerrar el abdomen?", "Detener el cierre, realizar búsqueda sistemática en campo y sala, e indicar radiografía portátil intraoperatoria si la discrepancia persiste."),
                card("¿Cuál es la tríada que desencadena un incendio en el campo quirúrgico?", "Oxidante (oxígeno u óxido nitroso), combustible (gasas, campos, alcohol aún húmedo, vello) y fuente de ignición (electrobisturí, láser o fibra óptica)."),
                card("¿Cómo deben pasarse bisturíes y agujas entre instrumentista y cirujano para prevenir accidentes laborales?", "Mediante una zona neutra (riñón o charola magnética), sin pase mano a mano directo y anunciando verbalmente cada objeto punzocortante."),
                card("¿Qué ventaja ofrece el uso de doble guante con par interno de color contrastante?", "Reduce el riesgo de perforación cutánea del operador y permite detectar visualmente de forma inmediata microperforaciones en el guante externo."),
                card("¿A qué altura y ángulo debe ubicarse el monitor en cirugía laparoscópica ergonómica?", "Directamente frente al cirujano (sin rotación cervical) con el centro entre 15° y 25° por debajo de la línea horizontal de la mirada."),
                card("¿Cómo debe ajustarse la altura de la mesa en laparoscopía respecto a la cirugía abierta?", "Más baja que en cirugía abierta, para mantener hombros relajados y codos en flexión cómoda de 90° a 120° al sujetar los instrumentos."),
            ],
            "preguntas": [
                preg(
                    "Antes de iniciar una apendicectomía abierta, el equipo aplica clorhexidina al 2 % en alcohol al 70 % en fosa iliaca derecha y el cirujano pide inmediatamente el electrobisturí sin esperar el secado. ¿Cuál es el riesgo principal inmediato?",
                    [
                        "Únicamente retraso en la cicatrización epidérmica al día 14",
                        "Incendio quirúrgico y quemadura térmica al encender vapores o acúmulos de alcohol",
                        "Inactivación inmediata de la profilaxis antibiótica IV",
                        "Reacción anafiláctica cruzada al látex",
                    ],
                    1,
                    "El alcohol acumulado o húmedo es combustible volátil que puede encenderse con la chispa monopolar; es obligatorio respetar el tiempo de secado completo al aire.",
                ),
                preg(
                    "Durante una laparotomía, el R1 se da la vuelta para descansar la espalda contra la mesa estéril de Mayo y sus manos caen por debajo de la cintura. ¿Qué regiones de su vestimenta deben considerarse contaminadas?",
                    [
                        "Ninguna, porque todo el quirófano tiene presión positiva",
                        "Tanto su espalda como sus manos y toda la superficie de la mesa que tocó",
                        "Solo los guantes, bastando enjuagarlos con solución salina",
                        "Únicamente el gorro quirúrgico",
                    ],
                    1,
                    "La espalda de la bata y todo lo que desciende bajo la cintura/mesa se consideran no estériles; exige cambio estéril de vestimenta y reemplazo/reaislamiento de la superficie tocada.",
                ),
                preg(
                    "En una hernioplastia inguinal electiva, ¿qué preparación del vello se apega a las recomendaciones vigentes de la OMS y el CDC?",
                    [
                        "Rasurado con navaja desechable la noche previa en hospitalización",
                        "Depilación con cera tibia dos días antes",
                        "No retirar el vello si no estorba, o recortarlo con clipper eléctrico justo antes de la incisión",
                        "Rasurado seco con navaja dentro del quirófano una hora antes",
                    ],
                    2,
                    "Las guías recomiendan evitar la remoción rutinaria y, si es necesaria, usar recortadora eléctrica (clipper) inmediatamente antes de operar; la navaja está contraindicada.",
                ),
                preg(
                    "¿Cuál de los siguientes elementos se verifica específicamente durante la 'Pausa Quirúrgica' (Time Out) inmediatamente antes de la incisión cutánea?",
                    [
                        "Que el paciente haya firmado el alta hospitalaria",
                        "Administración de antibiótico profiláctico dentro de los últimos 60 minutos, procedimiento/lado correcto e imágenes esenciales visibles",
                        "Recuento final de gasas y etiquetado definitivo de la pieza patológica",
                        "Limpieza terminal de los pisos por intendencia",
                    ],
                    1,
                    "El Time Out pre-incisión confirma equipo, identidad/sitio/procedimiento, profilaxis antibiótica <=60 min, imágenes y contingencias críticas; el recuento final y la pieza corresponden al Sign Out.",
                ),
                preg(
                    "Al iniciar el cierre de piel tras una hemicolectomía derecha, la enfermera instrumentista informa que falta una compresa abdominal. El paciente está hemodinámicamente estable. ¿Cuál es la conducta obligatoria?",
                    [
                        "Concluir la sutura cutánea y anotar en la nota que podría haberse perdido en la basura",
                        "Detener el cierre, revisar minuciosamente el campo, cavidad, sábanas y contenedores, y solicitar radiografía portátil si la compresa no aparece",
                        "Dar egreso inmediato y citar en 7 días con ultrasonido abdominal",
                        "Indicar antibiótico de amplio espectro por 14 días para cubrir una posible compresa retenida",
                    ],
                    1,
                    "Un conteo discordante obliga a detener el cierre, buscar sistemáticamente y realizar imagen portátil intraoperatoria antes de sacar al paciente de sala.",
                ),
                preg(
                    "Un cirujano envía a patología un ganglio centinela y un margen tumoral orientado con un hilo corto en el borde superior. ¿Qué error en la fase Sign Out compromete gravemente el diagnóstico?",
                    [
                        "Leer en voz alta el nombre del paciente y la orientación de la sutura",
                        "Etiquetar el frasco con un solo nombre sin lateralidad ni descripción del hilo de orientación y dejar la solicitud pendiente para el día siguiente",
                        "Confirmar el medio adecuado (fresco vs formol según estudio requerido)",
                        "Usar dos identificadores oficiales del paciente",
                    ],
                    1,
                    "La ausencia de doble identificador, lateralidad y orientación de márgenes en el frasco genera errores diagnósticos irreversibles y posibles reintervenciones en sitio equivocado.",
                ),
                preg(
                    "Respecto al lavado quirúrgico con fricción hidroalcohólica frente al cepillado vigoroso tradicional con jabón antiséptico, ¿qué afirmación es correcta según la evidencia actual?",
                    [
                        "El cepillado agresivo con esponja dura es obligatorio en cada cirugía para remover la dermis superficial",
                        "La fricción hidroalcohólica validada (2–5 min) ofrece eficacia antimicrobiana equivalente con menor daño cutáneo",
                        "La fricción alcohólica sustituye por completo el uso de guantes estériles",
                        "Los anillos lisos de matrimonio no interfieren con la higiene quirúrgica",
                    ],
                    1,
                    "La OMS avala la fricción hidroalcohólica quirúrgica como alternativa equivalente o superior en tolerancia cutánea; deben retirarse joyas y evitarse cepillados abrasivos repetidos.",
                ),
                preg(
                    "¿Qué ajuste ergonómico reduce con mayor claridad el dolor cervical y la sobrecarga de trapecios durante una laparoscopía de 2 horas?",
                    [
                        "Colocar el monitor lo más alto posible y a un costado del paciente",
                        "Elevar la mesa quirúrgica a la altura del hombro del operador",
                        "Alinear el monitor directamente frente al cirujano 15–25° bajo el nivel de los ojos y bajar la mesa para mantener codos en 90–120°",
                        "Operar apoyando el peso en un solo pie durante toda la intervención",
                    ],
                    2,
                    "La alineación visual directa con ligera mirada descendente y la mesa ajustada a codos relajados previenen la fatiga cervical y lumbar crónica.",
                ),
            ],
            "caso": {
                "titulo": "Brecha de seguridad durante la pausa quirúrgica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres R1 asignado a una hernioplastia inguinal izquierda electiva. Al ingresar a sala notas tres hechos: no se ve marca indeleble en la región inguinal izquierda, el paciente aún no recibe cefazolina profiláctica y el circulante ya empapó el abdomen con clorhexidina alcohólica hace 10 segundos. El cirujano adjunto pide el bisturí eléctrico para iniciar de inmediato. ¿Cuál es tu conducta?",
                        "opciones": [
                            {
                                "t": "Hablar con firmeza y respeto para detener el inicio (Time Out): confirmar lado con expediente y consentimiento, asegurar marcaje visible, infundir cefazolina antes de incidir y esperar secado total del antiséptico",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente cultura de seguridad: priorizas la jerarquía plana y previenes simultáneamente error de lateralidad, ISQ e incendio quirúrgico.",
                            },
                            {
                                "t": "Guardar silencio por ser R1 y entregar el electrobisturí para no retrasar el programa",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: la seguridad del paciente supera la jerarquía; el silencio cómplice ante tres fallas mayores expone a eventos centinela.",
                            },
                            {
                                "t": "Esperar solo el secado del alcohol pero omitir el antibiótico y el marcaje",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Insuficiente: omitir verificación de lateralidad y profilaxis en tiempo deja expuestos al paciente a cirugía en sitio erróneo e infección protésica.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Tras resolver la pausa, colocar la marca verificada, infundir cefazolina y esperar el secado completo de la clorhexidina, inicia la cirugía. Durante la disección, sientes un leve tirón en la punta de tu índice izquierdo y ves un pequeño tono verde debajo del guante blanco. ¿Qué haces?",
                        "opciones": [
                            {
                                "t": "Anunciar de inmediato en voz alta la perforación del guante externo, retirar la mano del campo y realizar cambio estéril antes de manipular la malla",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Conducta impecable: el sistema de doble guante indicador cumplió su función y tú preservaste la esterilidad del implante protésico.",
                            },
                            {
                                "t": "Ignorarlo hasta el final porque llevas doble guante",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error: la perforación del guante externo compromete la barrera y el riesgo de contaminación aumenta drásticamente al manipular una malla.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Con la malla colocada y el defecto cerrado, estás a punto de terminar la sutura cutánea. La instrumentista dice: 'Creo que nos falta una gasa, pero probablemente cayó en la bolsa roja'. ¿Cómo procedes en el Sign Out?",
                        "opciones": [
                            {
                                "t": "Detener el cierre final hasta completar la búsqueda exhaustiva en campo, sábanas y cubetas; si no aparece, solicitar radiografía portátil de control antes de salir de sala",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Protocolo perfecto: nunca se cierra definitivamente ni se traslada al paciente con un conteo discordante sin descartar cuerpo extraño retenido.",
                            },
                            {
                                "t": "Concluir el cierre y anotar que la gasa probablemente se fue a la bolsa roja",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error grave: suponer la ubicación de una gasa faltante es la causa clásica de gossypiboma y reintervención prevenible.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La gasa aparece doblada bajo un campo húmedo en la cubeta de descarte, el conteo cuadra al cien por ciento, la hoja Sign Out se completa con éxito y el paciente pasa estable a recuperación. Ejerciste liderazgo clínico real en seguridad quirúrgica.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Instrumental quirúrgico, suturas y fuentes de energía
        # =====================================================================
        {
            "esquema": 1,
            "slug": "cx-r1-b2-instrumental-suturas-energia",
            "titulo": "Instrumental quirúrgico, suturas y fuentes de energía",
            "anio": "R1",
            "bloque": 2,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Clasificación de instrumental básico, selección de suturas absorbibles/no absorbibles, nudos seguros, electrocirugía monopolar/bipolar y energía ultrasónica",
            "minutos": 19,
            "preguntaInicial": "Debes cerrar una laparotomía media electiva y hemostasiar vasos mesentéricos adyacentes al uréter izquierdo; tienes disponibles polidioxanona, seda trenzada, nylon, electrocirugía monopolar en coagulación de alto voltaje, bipolar avanzada y bisturí ultrasónico: ¿qué sutura y técnica eliges para la fascia, qué fuente de energía prefieres cerca del uréter y qué riesgos eléctricos debes evitar?",
            "repasoClase": [1, 2, 3, 4, 5, 6],
            "resumen": {
                "intro": "La técnica quirúrgica básica se apoya en tres pilares que todo R1 debe manejar con soltura desde sus primeros procedimientos: el uso preciso del instrumental, la selección racional de hilos y nudos seguros según el tejido y el dominio físico y de seguridad de las fuentes de energía. Elegir la sutura equivocada conduce a dehiscencia, fístula o granuloma; usar energía monopolar inadecuada cerca de estructuras vitales o con aislamiento dañado provoca quemaduras térmicas silenciosas y letales.",
                "secciones": [
                    {
                        "titulo": "1. Instrumental quirúrgico básico: corte, hemostasia, tracción y exposición",
                        "rotulos": [
                            "Instrumentos de corte y disección precisa",
                            "Pinzas hemostáticas y pinzas de tejidos",
                            "Portaagujas y sujeción biomecánica",
                            "Separadores manuales y autoestáticos",
                        ],
                        "puntos": [
                            "El instrumental quirúrgico se agrupa por función en cinco familias clásicas: corte y disección (bisturíes con hojas 10, 11, 15 y 20; tijeras de Metzenbaum finas para tejido blando y Mayo rectas/curvas para suturas y aponeurosis gruesa), hemostasia, tracción, exposición y síntesis. Sostener tijeras y pinzas con anillos en los dedos pulgar y anular —con el índice apoyado sobre el vástago como estabilizador— maximiza precisión y evita temblores.",
                            "Entre las pinzas hemostáticas destacan la mosquito o Halsted (pequeña y delicada), la Kelly (curva o recta con estrías parciales para vasos medianos) y la Rochester-Péan o Carmalt (grandes, para pedículos gruesos); todas se pinzan con la punta y se cierran gradualmente para evitar desgarro. Las pinzas de disección sin dientes (DeBakey o rusa) respetan intestino y vasos, mientras que las con dientes (Adson o estándar) agarran piel o fascia con firmeza sin aplastamiento.",
                            "La elección de pinzas de prensión tisular refleja la fragilidad anatómica: Allis o Kocher traumatizan por sus dientes y se reservan para fascia, tejidos por extirpar o bordes fuertes, nunca para intestino viable. Por el contrario, Babcock y Duval presentan extremos atraumáticos en forma de cesta ideales para sujetar apéndice, trompa o asas intestinales delicadas sin generar isquemia ni perforación tardía.",
                            "El portaagujas Mayo-Hegar o Ryder (puntilla más fina para cirugía vascular) debe sujetar la aguja aproximadamente en la unión de su tercio posterior con los dos tercios anteriores, jamás sobre la punta ni en el área débil del ensamblado del hilo. En exposición, los separadores manuales (Farabeuf, Richardson, Deaver, maleable) exigen tracción firme pero intermitente para evitar isquemia visceral o compresión nerviosa cuando se emplean separadores autoestáticos (Balfour, Bookwalter).",
                        ],
                    },
                    {
                        "titulo": "2. Clasificación y selección de suturas quirúrgicas y agujas",
                        "rotulos": [
                            "Absorbibles vs no absorbibles",
                            "Monofilamento vs trenzado (multifilamento)",
                            "Calibre USP y fuerza tensil residual",
                            "Geometría de agujas: ahusada vs cortante",
                        ],
                        "puntos": [
                            "Las suturas se clasifican según su degradación (absorbibles frente a no absorbibles), origen (natural frente a sintético) y estructura (monofilamento frente a multifilamento trenzado). Los sintéticos absorbibles son el estándar para planos internos: poliglecaprona 25 (Monocryl, rápida, ~2–3 semanas) para cierre intradérmico, poliglactina 910 (Vicryl, intermedia, ~3–4 semanas) para subcutáneo o ligaduras, y polidioxanona (PDS, lenta, ~6 semanas) para aponeurosis y anastomosis biliodigestivas.",
                            "Las suturas no absorbibles mantienen fuerza indefinida o muy prolongada: nylon (poliamida) y polipropileno (Prolene) son monofilamentos inertes ideales para sutura cutánea, reparaciones vasculares o fijación de mallas; la seda trenzada ofrece excelente manejabilidad y seguridad de nudo para ligaduras o fijación de drenajes, pero induce reacción inflamatoria intensa y alberga bacterias en sus intersticios, por lo que no debe usarse en heridas contaminadas ni vía urinaria o biliar.",
                            "El calibre USP (United States Pharmacopeia) sigue una regla inversa para ceros: más ceros indican un hilo más fino (por ejemplo, 5-0 o 6-0 es mucho más delgado que 2-0 o 0, y 1 es más grueso que 0). Para cerrar aponeurosis de línea media abdominal las guías EHS/AHS 2022 favorecen sutura monofilamento lentamente absorbible (PDS 2-0) en técnica de mordidas pequeñas (small bites: 5 mm del borde y cada 5 mm) con relación longitud de sutura a herida >=4:1.",
                            "La geometría de la aguja determina su uso seguro: las agujas de punta ahusada (cuerpo redondo) separan fibras sin cortarlas y se emplean en tejidos blandos internos (intestino, vasos, peritoneo, músculo y fascia delicada); las agujas cortantes o reverso-cortantes (sección triangular con filo en el borde externo para no rasgar la incisión hacia el borde de la herida) se reservan para tejidos densos y resistentes como piel y tendones.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Técnica de sutura cutánea y afrontamiento de bordes (punto Donati/colchonero vertical): manejo correcto de aguja, tensión y eversión.",
                        ),
                    },
                    {
                        "titulo": "3. Nudos quirúrgicos seguros y técnica de anudado",
                        "rotulos": [
                            "Anatomía del nudo cuadrado vs nudo corredizo",
                            "Nudo de cirujano y número de seminudos",
                            "Memoria, coeficiente de fricción y tensión",
                            "Prevención de isquemia de bordes y dehiscencia",
                        ],
                        "puntos": [
                            "La seguridad de un nudo depende de alternar correctamente el sentido de tracción en cada seminudo para conformar un nudo cuadrado verdadero (plano y autobloqueante). Si se jala siempre en la misma dirección o se mantienen ángulos asimétricos sin cruzar las manos se forma un nudo corredizo (half-hitch) o un nudo falso que se desliza bajo la presión arterial o la distensión abdominal, desencadenando hemorragia posoperatoria o evisceración aguda.",
                            "El nudo de cirujano realiza una doble lazada en el primer tiro para aumentar la fricción inicial y evitar que los bordes se abran antes del segundo tiro; resulta muy útil en ligaduras profundas o bajo leve tensión, pero siempre debe bloquearse con tiros cuadrados adicionales opuestos. Cualquier nudo requiere tracción suave y controlada perpendicular a la incisión, evitando jalar verticalmente porque ello arranca vasos o desgarra tejidos friables.",
                            "El número mínimo de seminudos varía con el coeficiente de fricción y la memoria del hilo: los multifilamentos trenzados (seda, poliglactina) suelen quedar firmes con tres a cuatro tiros cuadrados, mientras que los monofilamentos sintéticos lisos y con alta memoria (polipropileno, nylon, polidioxanona) exigen entre cinco y siete seminudos cuadrados bien asentados y cabos de longitud adecuada (3–5 mm en internos; 5–10 mm en piel para facilitar el retiro).",
                            "En síntesis cutánea y fascial la regla de oro es aproximar sin estrangular: los bordes deben quedar afrontados (y ligeramente evertidos en piel) permitiendo el edema posoperatorio fisiológico sin blanquear el tejido. Una tensión excesiva colapsa la microcirculación local, produce necrosis marginal, favorece infección de sitio quirúrgico y origina dehiscencia fascial temprana o marcas permanentes en escalera en la cicatriz cutánea.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía media por cáncer de colon, un compañero cierra la fascia con seda 1-0 dejando cabos cortos de 2 mm y mordidas de 1.5 cm apretadas hasta blanquear los bordes. ¿Qué errores técnicos existen y cuál es el estándar recomendado por EHS/AHS 2022?",
                            "respuesta": "Errores: usar sutura trenzada no absorbible en sitio potencialmente contaminado (riesgo de senos y granulomas), cabos demasiado cortos, mordidas grandes e isquemia tisular. Estándar EHS/AHS 2022: sutura continua con monofilamento lentamente absorbible (PDS 2-0), técnica small bites (5 mm × 5 mm), tensión de aproximación sin estrangular y relación longitud de sutura/herida >=4:1.",
                        },
                    },
                    {
                        "titulo": "4. Electrocirugía monopolar: física, formas de onda y seguridad",
                        "rotulos": [
                            "Circuito monopolar y placa de retorno",
                            "Onda de corte puro vs coagulación (fulguración)",
                            "Dispersión térmica y quemadura en placa",
                            "Cuidados en pacientes con marcapasos/DAI",
                        ],
                        "puntos": [
                            "La electrocirugía utiliza corriente alterna de radiofrecuencia (>300 kHz) para evitar estimulación neuromuscular y fibrilación cardiaca. En el modo monopolar, la corriente sale de la punta del electrodo activo, atraviesa todo el cuerpo del paciente y retorna al generador a través de una placa de retorno (electrodo dispersivo) de gran superficie colocada en un sitio muscular bien vascularizado, seco, depilado y alejado de prominencias óseas o implantes metálicos.",
                            "La forma de onda define el efecto tisular: el modo corte puro emplea una onda sinusoidal continua de bajo voltaje que vaporiza agua intracelular rápidamente creando una incisión limpia con mínima dispersión térmica lateral; el modo coagulación (fulguración) usa ráfagas intermitentes de alto voltaje que desecan y carbonizan el tejido con mayor daño térmico colateral y riesgo de arco eléctrico. El modo mixto (blend) combina ambas propiedades para disecar hemostáticamente.",
                            "La mayoría de las quemaduras en el sitio de la placa se deben a despegamiento parcial que reduce el área de contacto y concentra la densidad de corriente; los generadores modernos poseen monitoreo continuo de impedancia (REM) que bloquea la salida ante contacto deficiente. Evita además colocar electrodos de ECG muy cerca del campo y retira joyería metálica o verifica que la piel del paciente no toque partes metálicas de la mesa quirúrgica.",
                            "En pacientes portadores de marcapasos o desfibrilador automático implantable (DAI), la corriente monopolar puede interferir con la detección, inhibir la estimulación o inducir descargas inapropiadas. Coordina previamente con cardiología o anestesiología para reprogramación o uso de imán si aplica, coloca la placa de retorno lo más lejos posible del generador cardiaco evitando que el trayecto cruce el tórax, utiliza ráfagas cortas a baja potencia y prefiere energía bipolar o ultrasónica.",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b2-svg-suturas-energia",
                            "Resumen comparativo de suturas, seguridad de nudos, electrocirugía monopolar frente a bipolar avanzada y energía ultrasónica.",
                        ),
                    },
                    {
                        "titulo": "5. Energía bipolar avanzada y energía ultrasónica",
                        "rotulos": [
                            "Bipolar convencional y sellado vascular avanzado",
                            "Mecanismo físico del bisturí ultrasónico",
                            "Dispersión térmica lateral comparada",
                            "Enfriamiento de la mandíbula y humo quirúrgico",
                        ],
                        "puntos": [
                            "En la electrocirugía bipolar, tanto el electrodo activo como el de retorno residen en las dos ramas de la pinza: la corriente recorre exclusivamente el tejido comprimido entre ellas sin atravesar el cuerpo del paciente, eliminando la necesidad de placa de retorno y las interferencias con marcapasos. Los sistemas de sellado bipolar avanzado combinan presión mecánica calibrada y retroalimentación continua de impedancia para fusionar colágeno y elastina, sellando con seguridad vasos de hasta 7 mm.",
                            "Los dispositivos de energía ultrasónica (bisturí armónico) convierten energía eléctrica en vibración mecánica longitudinal de alta frecuencia (~55.5 kHz) en su hoja activa. Esta oscilación produce desnaturalización de proteínas y cavitación por fricción a temperaturas moderadas (típicamente 50–100 °C en lugar de 150–400 °C de la monopolar), permitiendo cortar y coagular simultáneamente vasos de hasta 5 mm (o 7 mm en versiones dedicadas) sin paso alguno de corriente eléctrica por el paciente.",
                            "La dispersión térmica lateral es significativamente menor en energía bipolar (1–3 mm) y ultrasónica (1–3 mm) que en coagulación monopolar de alto voltaje (>5 mm), razón por la cual se prefieren al disecar cerca del uréter, colédoco, nervio laríngeo recurrente o asas intestinales. Aun así, jamás se deben tocar vísceras huecas inmediatamente después de activar una pinza ultrasónica: la hoja mantiene temperatura lesiva durante varios segundos y puede causar perforación térmica tardía.",
                            "El uso de cualquier fuente energética genera humo quirúrgico que contiene vapor de agua, partículas finas, compuestos orgánicos volátiles tóxicos e incluso ADN viral viable, reduciendo además la visibilidad en laparoscopía. Utiliza siempre aspiración activa de humo mediante evacuador dedicado con filtro de alta eficiencia (ULPA) y protección ocular/mascarilla ajustada, especialmente en procedimientos prolongados o lesiones con sospecha viral.",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Manejo seguro del campo estéril: aislamiento de cables, fundas de electrobisturí, control de humedad y prevención de quemaduras.",
                        ),
                    },
                    {
                        "titulo": "6. Complicaciones eléctricas específicas en laparoscopía (FUSE)",
                        "rotulos": [
                            "Falla de aislamiento del instrumental",
                            "Acoplamiento directo y lesión inadvertida",
                            "Acoplamiento capacitivo y trócares híbridos",
                            "Reglas de prevención de quemaduras térmicas",
                        ],
                        "puntos": [
                            "El currículo FUSE (SAGES) destaca tres mecanismos de lesión eléctrica oculta en laparoscopía. La falla de aislamiento ocurre cuando una fisura en la camisa plástica de una pinza monopolar descarga corriente hacia intestino o hígado adyacentes, causando necrosis transmural que suele perforarse entre los días tres y siete.",
                            "El acoplamiento directo sucede cuando el electrodo activo toca otro instrumento metálico dentro del abdomen (cámara, pinza o clip). La corriente viaja al instante hacia cualquier tejido tocado por el segundo objeto, incluso fuera de pantalla. Nunca actives monopolar si la punta no está completamente visible.",
                            "El acoplamiento capacitivo aparece cuando una corriente alterna induce carga en un conductor separado por aislante (como un trócar híbrido plástico-metal). La energía atrapada puede descargarse al intestino sin dañar la piel. Evita trócares híbridos y prefiere totalmente plásticos o metálicos con monitoreo activo.",
                            "Medidas diarias: usa la menor potencia eficaz, evita coagulación de alto voltaje en circuito abierto, revisa visualmente el aislamiento antes de operar y guarda siempre el lápiz monopolar en su funda aislante cuando no esté activo para impedir descargas accidentales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colecistectomía laparoscópica se emplea un trócar híbrido (cánula metálica con fijador plástico) y un gancho monopolar en coagulación a 50 W. Tres días después la paciente presenta fiebre, peritonitis y perforación yeyunal lejos de la fosa vesicular. ¿Qué mecanismo explica la lesión?",
                            "respuesta": "Acoplamiento capacitivo (o falla de aislamiento): el trócar híbrido actúa como capacitor impidiendo que la corriente inducida se disperse en la pared abdominal y descargándola directamente hacia el intestino adyacente, generando necrosis térmica tardía.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación rápida de fuentes de energía quirúrgica",
                    "columnas": ["Fuente", "Paso de corriente", "Capacidad de sellado", "Dispersión térmica", "Precaución principal"],
                    "filas": [
                        ["Monopolar (corte/coag)", "Sí (paciente + placa)", "Vasos pequeños (<2 mm)", "Mayor (>3–5 mm en coag)", "Placa, marcapasos, aislamiento/FUSE"],
                        ["Bipolar convencional", "Solo entre ramas", "Vasos pequeños/medianos", "Baja (1–3 mm)", "Carbonización y adherencia tisular"],
                        ["Bipolar avanzada", "Solo entre ramas", "Vasos hasta 7 mm", "Baja (1–3 mm)", "Retardo térmico; no soltar incompleto"],
                        ["Ultrasónica (55.5 kHz)", "No (vibración mecánica)", "Vasos hasta 5–7 mm", "Baja (1–3 mm)", "Hoja caliente tras activar (evitar víscera)"],
                    ],
                },
                "banderas_rojas": [
                    "Activar energía monopolar fuera del campo visual o utilizando trócares híbridos metal-plástico: riesgo elevado de quemadura intestinal inadvertida con perforación tardía.",
                    "Usar sutura multifilamento trenzada no absorbible (como seda) en heridas contaminadas, anastomosis urinarias o vía biliar por riesgo de infección crónica y litiasis.",
                    "Sujetar intestino viable con pinzas traumáticas con dientes (Allis o Kocher) o apretar suturas hasta blanquear e isquemizar los bordes fasciales o cutáneos.",
                    "Tocar el duodeno, colon o colédoco con la hoja de un bisturí ultrasónico inmediatamente después de activarlo: conserva calor suficiente para causar necrosis transmural.",
                    "Dejar un electrobisturí suelto sobre el campo estéril fuera de su funda aislante por riesgo de activación accidental y quemadura grave.",
                ],
                "perlas": [
                    "En calibres USP, más ceros significan hilo más delgado: 5-0 es muy fino para cara o vasos, mientras que 0 o 2-0 se emplean en cierres profundos.",
                    "Para cerrar laparotomía media electiva (EHS/AHS 2022), usa monofilamento lentamente absorbible (PDS 2-0) en técnica small bites (5 mm × 5 mm) con relación >=4:1.",
                    "Los monofilamentos lisos (polipropileno, nylon, PDS) tienen alta memoria y exigen 5 a 7 seminudos cuadrados bien asentados para no deslizarse.",
                    "La energía bipolar avanzada y la ultrasónica reducen la dispersión térmica lateral (1–3 mm) y evitan interferencia con marcapasos/DAI.",
                    "Las perforaciones por lesión térmica laparoscópica suelen debutar tardíamente (días 3 a 7) con sepsis abdominal inexplicada.",
                ],
            },
            "guion": {
                "entrada": "Cada pinza, cada hilo y cada watt de energía tienen una indicación física y biológica exacta. En este tema dominarás el instrumental básico, la selección racional de suturas y nudos, la diferencia real entre energía monopolar, bipolar y ultrasónica, y las lesiones eléctricas invisibles que todo residente debe prevenir en laparoscopía.",
                "puentes": [
                    "Empecemos por las manos: conozcamos las familias de instrumental básico y qué pinzas respetan realmente el intestino viable.",
                    "Con los tejidos expuestos, aprendamos a elegir la sutura adecuada según absorción, filamento, calibre USP y geometría de aguja.",
                    "Un gran hilo falla con un mal nudo: revisemos la mecánica del nudo cuadrado, el nudo de cirujano y por qué la tensión excesiva causa dehiscencia.",
                    "Ahora entremos en la física de la electrocirugía monopolar: placa de retorno, onda de corte frente a coagulación y precauciones con marcapasos.",
                    "Comparemos con tecnologías avanzadas: sellado bipolar de vasos de hasta 7 mm, bisturí ultrasónico a 55.5 kHz y manejo seguro del humo quirúrgico.",
                    "Cerramos con el estándar FUSE de SAGES en laparoscopía: falla de aislamiento, acoplamiento directo y acoplamiento capacitivo.",
                ],
                "cierre": "Recuerda estas cuatro reglas en cada cirugía: pinza atraumática para vísceras, sutura small bites 4:1 sin estrangular la fascia, menor potencia eficaz en monopolar y energía solo bajo visión directa. Pásalo a prueba en el caso clínico.",
            },
            "guias": [
                {"nombre": "Deerenberg EB et al. — Updated Guideline for Closure of Abdominal Wall Incisions (EHS/AHS 2022)", "anio": 2022, "url": "https://doi.org/10.1093/bjs/znac302"},
                {"nombre": "SAGES — Fundamental Use of Surgical Energy (FUSE) & Laparoscopic Safety Resources", "anio": 2024, "url": "https://www.sages.org"},
                {"nombre": "WHO — Global Guidelines for the Prevention of Surgical Site Infection (Suture & Safety)", "anio": 2018, "url": "https://www.who.int/publications/i/item/9789241550475"},
            ],
            "tarjetas": [
                card("¿Qué pinzas de prensión tisular son atraumáticas e indicadas para manipular intestino o apéndice?", "Pinzas Babcock y Duval (y disección sin dientes como DeBakey); evita Allis o Kocher sobre vísceras huecas viables."),
                card("¿En qué punto de la aguja quirúrgica debe sujetarla el portaagujas?", "En la unión del tercio posterior con los dos tercios anteriores, evitando la punta y la zona frágil de inserción del hilo."),
                card("¿Qué sutura absorbible sintética se prefiere para cierre fascial de laparotomía media según EHS/AHS 2022?", "Monofilamento lentamente absorbible (polidioxanona, PDS 2-0) en sutura continua con técnica small bites y relación sutura/herida >=4:1."),
                card("¿Por qué debe evitarse la seda trenzada en heridas contaminadas, vía biliar o vía urinaria?", "Por su alta reacción inflamatoria, tendencia a albergar bacterias en sus intersticios y riesgo de formar granulomas, fístulas o cálculos."),
                card("¿Cómo funciona la escala de calibres USP para suturas con ceros?", "Es inversa: a mayor número de ceros, hilo más delgado (5-0 es mucho más fino que 2-0 o 0; 1 es más grueso que 0)."),
                card("¿Cuál es la diferencia práctica entre aguja de punta ahusada y aguja reverso-cortante?", "La ahusada separa fibras en tejidos blandos (intestino, vasos, fascia); la reverso-cortante penetra tejidos densos (piel, tendón) sin rasgar hacia la herida."),
                card("¿Cuántos seminudos cuadrados requiere típicamente un monofilamento sintético liso (Prolene, nylon, PDS)?", "De 5 a 7 seminudos cuadrados bien asentados debido a su bajo coeficiente de fricción y elevada memoria."),
                card("¿Qué diferencia la onda de corte puro de la onda de coagulación en electrocirugía monopolar?", "Corte puro: onda continua de bajo voltaje con vaporización limpia y menos daño lateral. Coagulación: ráfagas de alto voltaje con mayor carbonización y dispersión térmica."),
                card("¿Por qué la energía bipolar y ultrasónica son más seguras cerca del uréter o en pacientes con marcapasos?", "Porque limitan el daño térmico lateral (1–3 mm) y no hacen circular corriente a través de todo el cuerpo del paciente ni requieren placa de retorno."),
                card("¿Qué frecuencia mecánica utiliza el bisturí ultrasónico y qué riesgo conserva tras desactivarse?", "Vibra longitudinalmente a ~55.5 kHz sin pasar corriente eléctrica, pero su hoja permanece caliente durante varios segundos pudiendo quemar vísceras."),
                card("¿Qué es el acoplamiento capacitivo en laparoscopía y qué tipo de trócar lo favorece?", "Inducción de corriente eléctrica hacia un conductor adyacente separado por aislante; lo favorecen los trócares híbridos (cánula metálica con camisa plástica)."),
                card("¿Qué es la falla de aislamiento en cirugía laparoscópica y cuándo suele manifestarse clínicamente?", "Rotura del recubrimiento del instrumento monopolar que descarga corriente a órganos cercanos; la perforación térmica suele manifestarse entre los días 3 y 7."),
            ],
            "preguntas": [
                preg(
                    "Un R1 debe sostener un segmento de íleon terminal sano mientras el titular realiza una anastomosis. ¿Qué pinza es la más apropiada?",
                    [
                        "Pinza Kocher con dientes",
                        "Pinza Allis de prensión fuerte",
                        "Pinza Babcock atraumática",
                        "Portaagujas Mayo-Hegar",
                    ],
                    2,
                    "La pinza Babcock (o DeBakey para disección) sujeta vísceras huecas de forma atraumática; Kocher y Allis producen laceración e isquemia.",
                ),
                preg(
                    "Para el cierre electivo de una laparotomía media abdominal en un adulto sin infección, ¿qué elección técnica cumple las guías EHS/AHS 2022?",
                    [
                        "Sutura continua de polidioxanona (PDS 2-0) con mordidas de 5 mm separadas cada 5 mm (relación >=4:1) sin estrangular bordes",
                        "Puntos separados de seda 1 con mordidas de 2 cm apretadas al máximo",
                        "Catgut crómico 0 en sutura rápida con relación 2:1",
                        "Poliglactina 910 en sutura intradérmica superficial como único plano",
                    ],
                    0,
                    "La evidencia EHS/AHS 2022 respalda small bites (5 × 5 mm) con monofilamento lentamente absorbible y relación sutura/herida >=4:1 para reducir hernias incisionales.",
                ),
                preg(
                    "¿Qué combinación de características describe mejor a una sutura ideal para una reparación arterial vascular delicada?",
                    [
                        "Catgut simple grueso con aguja cortante",
                        "Seda trenzada 0 con aguja traumática",
                        "Polipropileno (Prolene) monofilamento fino 5-0 o 6-0 con aguja ahusada",
                        "Poliglecaprona gruesa 1 con aguja reverso-cortante",
                    ],
                    2,
                    "El polipropileno es monofilamento no absorbible, muy inerte y suave al paso por la pared vascular; la aguja ahusada evita rasgar el vaso.",
                ),
                preg(
                    "Durante una colecistectomía en un paciente con desfibrilador automático implantable (DAI), ¿qué fuente de energía minimiza la interferencia electromagnética?",
                    [
                        "Electrocirugía monopolar en coagulación de alto voltaje con placa sobre el hombro derecho",
                        "Bisturí ultrasónico o energía bipolar avanzada (sin corriente a través del cuerpo)",
                        "Fulguración con gas argón sobre el borde hepático",
                        "Monopolar continuo con la placa colocada en el brazo izquierdo",
                    ],
                    1,
                    "El bisturí ultrasónico carece de corriente eléctrica y la energía bipolar confina la corriente a sus mandíbulas, evitando interferir con el marcapasos o DAI.",
                ),
                preg(
                    "¿Cuál es la causa más frecuente de quemadura cutánea en el sitio de la placa de retorno monopolar?",
                    [
                        "Uso de onda de corte puro durante menos de 5 segundos",
                        "Despegamiento parcial de la placa que reduce el área de contacto y eleva la densidad de corriente",
                        "Colocación sobre el muslo lateral seco y bien vascularizado",
                        "Empleo simultáneo de energía ultrasónica",
                    ],
                    1,
                    "Cuando disminuye la superficie adherida de la placa, la corriente se concentra en un punto generando calor excesivo; los sistemas REM detectan este cambio de impedancia.",
                ),
                preg(
                    "Mientras realizas una resección laparoscópica, activas el electrodo monopolar cuya punta está apoyada sobre un clip de titanio fuera de vista en el monitor. ¿Qué mecanismo de lesión ocurre?",
                    [
                        "Falla de placa de retorno",
                        "Acoplamiento directo con riesgo de quemadura en cualquier tejido que toque el clip",
                        "Cavitación ultrasónica fría",
                        "Desnaturalización por formol",
                    ],
                    1,
                    "El acoplamiento directo transfiere energía del electrodo activo hacia otro conductor metálico (clip, cámara o pinza) pudiendo lesionar tejidos fuera de la imagen.",
                ),
                preg(
                    "En una tiroidectomía cerca del nervio laríngeo recurrente, ¿qué medida de seguridad es crucial tras activar un dispositivo de energía ultrasónica?",
                    [
                        "Apoyar inmediatamente la hoja sobre la tráquea o el nervio para disecar en frío",
                        "Permitir un breve enfriamiento de la hoja activa y mantener margen seguro sin tocar estructuras nerviosas o vísceras huecas",
                        "Cambiar a coagulación monopolar a 60 W sobre el nervio",
                        "Irrigar con alcohol al 70 % para enfriar más rápido",
                    ],
                    1,
                    "Aunque la energía ultrasónica tiene menor dispersión térmica lateral que la monopolar, su hoja retiene temperaturas lesivas por varios segundos después de desactivarse.",
                ),
                preg(
                    "¿Por qué se forma un nudo inseguro (corredizo) al anudar una ligadura vascular con seda o polipropileno?",
                    [
                        "Por alternar el sentido de tracción en cada tiro formando un nudo cuadrado",
                        "Por traccionar siempre en el mismo sentido sin cruzar las manos o no asentar los tiros en el mismo plano",
                        "Por realizar cinco seminudos en polipropileno",
                        "Por cortar los cabos a 4 mm en plano profundo",
                    ],
                    1,
                    "Para que el nudo sea cuadrado y autobloqueante debe invertirse la dirección de tracción en cada seminudo; traccionar asimétricamente produce un nudo corredizo propenso a soltarse.",
                ),
            ],
            "caso": {
                "titulo": "Selección de suturas y seguridad energética en colectomía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Asistes en una resección de colon izquierdo con movilización cercana al uréter izquierdo y un paciente portador de marcapasos DDD. El instrumentista ofrece energía monopolar en modo coagulación a 50 W con un trócar híbrido o energía bipolar avanzada / ultrasónica con trócar totalmente plástico. ¿Cuál es tu recomendación?",
                        "opciones": [
                            {
                                "t": "Usar energía bipolar avanzada o ultrasónica con trócares no híbridos, evitando el trayecto monopolar cerca del uréter y el marcapasos",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Decisión óptima: reduce dispersión térmica cerca del uréter, elimina acoplamiento capacitivo y evita interferencia electromagnética con el marcapasos.",
                            },
                            {
                                "t": "Utilizar coagulación monopolar a 50 W con trócar híbrido directamente sobre la fascia periureteral",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Riesgo triple grave: lesión térmica del uréter, acoplamiento capacitivo e interferencia potencial con el marcapasos.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La hemostasia termina con éxito. Al final deben convertir la incisión de extracción de 7 cm en la línea media para extraer la pieza. Al cerrar la aponeurosis, ¿qué sutura y técnica eliges?",
                        "opciones": [
                            {
                                "t": "Monofilamento lentamente absorbible (PDS 2-0) continuo con técnica small bites (5 × 5 mm), relación sutura/herida >=4:1 y 5–7 seminudos cuadrados al rematar",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Cierre de referencia EHS/AHS 2022: minimiza hernias incisionales y garantiza seguridad mecánica del nudo en monofilamento liso.",
                            },
                            {
                                "t": "Seda trenzada 1 con mordidas de 2 cm apretadas hasta blanquear los bordes fasciales",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: la seda favorece infección/granuloma y las mordidas grandes isquemiantes disparan dehiscencia y hernia incisional.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Durante la última verificación previa al cierre de piel, observas que el electrobisturí quedó encendido fuera de su funda sobre la sábana estéril y que usaron un bisturí ultrasónico sobre un vaso grande hace 2 segundos. ¿Qué acción final tomas?",
                        "opciones": [
                            {
                                "t": "Guardar inmediatamente el lápiz monopolar en su funda aislante, mantener la hoja ultrasónica alejada del intestino hasta enfriarse y terminar piel con sutura intradérmica sin tensión",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente disciplina de quirófano: previenes tanto quemadura accidental sobre el campo como necrosis térmica visceral tardía.",
                            },
                            {
                                "t": "Dejar el lápiz suelto porque ya no se usará y apoyar la punta ultrasónica sobre el epiplón para limpiarla",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligro inmediato de quemadura accidental de paciente o equipo y daño térmico al epiplón o víscera subyacente.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El cierre transcurre sin incidentes térmicos, el marcapasos mantuvo función normal durante toda la cirugía y la herida sana con afrontamiento sin tensión. Dominaste suturas, nudos y seguridad energética.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Principios de cirugía mínimamente invasiva (laparoscopía básica)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "cx-r1-b2-laparoscopia-basica",
            "titulo": "Principios de cirugía mínimamente invasiva (laparoscopía básica)",
            "anio": "R1",
            "bloque": 2,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Fisiología del neumoperitoneo con CO2, técnicas de acceso (Hasson, Veress, óptico), triangulación de trócares, complicaciones y criterios de conversión",
            "minutos": 19,
            "preguntaInicial": "Un hombre de 67 años con antecedente de dos laparotomías medias previas por trauma y EPOC moderado entra a colecistectomía laparoscópica; al iniciar la insuflación presenta bradicardia súbita de 38 lpm e hipotensión: ¿qué técnica de acceso inicial fue más segura, qué fisiopatología explica la bradicardia aguda y qué haces exactamente en ese segundo?",
            "repasoClase": [1, 2, 3, 4, 5, 6],
            "resumen": {
                "intro": "La laparoscopía revolucionó la cirugía general al disminuir el dolor posoperatorio, las infecciones de herida, las hernias incisionales y la estancia hospitalaria; sin embargo, introduce desafíos fisiológicos propios del neumoperitoneo con CO2 y riesgos específicos en el acceso inicial a la cavidad abdominal. Para el R1, comprender la hemodinamia de la insuflación, dominar Hasson y Veress, respetar la triangulación de trócares y reconocer cuándo desinflar o convertir define la práctica segura.",
                "secciones": [
                    {
                        "titulo": "1. Fisiología cardiovascular y respiratoria del neumoperitoneo con CO2",
                        "rotulos": [
                            "Propiedades ideales del dióxido de carbono",
                            "Efectos cardiovasculares a 12–15 mmHg",
                            "Impacto respiratorio e hipercapnia permisible",
                            "Cambios renales, esplácnicos y posición",
                        ],
                        "puntos": [
                            "El dióxido de carbono (CO2) es el gas estándar para el neumoperitoneo porque no es inflamable ni favorece la combustión ante electrocirugía, posee alta solubilidad sanguínea (reduciendo —aunque no anulando— el riesgo de embolia gaseosa fatal) y es económico y fácilmente excretado por ventilación pulmonar. La presión intraabdominal habitual de trabajo en adultos oscila entre 12 y 15 mmHg, reduciéndose a 8–10 mmHg en pacientes ancianos, cardiópatas, embarazadas o con EPOC.",
                            "Desde el punto de vista hemodinámico, la elevación de la presión intraabdominal comprime la vena cava inferior y disminuye el retorno venoso (precarga), al mismo tiempo que aumenta la resistencia vascular sistémica (poscarga) por compresión arteriolar y liberación neurohumoral de catecolaminas y vasopresina. En pacientes normovolémicos esto suele elevar transitoriamente la presión arterial y reducir el gasto cardiaco un 10 a 30 %, pero en pacientes hipovolémicos o sépticos puede precipitar hipotensión severa.",
                            "Respiratoriamente, el diafragma desplazado cefálicamente reduce la capacidad residual funcional y la distensibilidad pulmonar, incrementa la presión pico de la vía aérea y favorece atelectasias basales. Paralelamente, la absorción transperitoneal continua de CO2 eleva la PaCO2 y el CO2 espirado (ETCO2), induciendo acidosis respiratoria si anestesiología no aumenta la ventilación minuto; en pacientes con EPOC o hipertensión pulmonar la hipercapnia sostenida puede desencadenar arritmias y vasoconstricción pulmonar.",
                            "La compresión venosa renal y la reducción del flujo esplácnico explican la oliguria transitoria durante laparoscopías prolongadas (habitualmente reversible al desinflar). El efecto posicional amplifica los cambios: la posición de Trendelenburg (pelvis elevada) favorece retorno venoso pero eleva la presión intracraneal e intraocular y comprime aún más el diafragma; la anti-Trendelenburg (cabeza elevada, típica en colecistectomía) mejora la ventilación pero reduce drásticamente el retorno venoso.",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b2-svg-laparoscopia",
                            "Fisiología del neumoperitoneo, comparación Veress vs Hasson, triangulación de trócares y conducta ante complicaciones.",
                        ),
                    },
                    {
                        "titulo": "2. Técnicas de acceso abdominal: Hasson (abierto) vs Veress (cerrado) y óptico",
                        "rotulos": [
                            "Técnica abierta de Hasson paso a paso",
                            "Técnica cerrada con aguja de Veress",
                            "Punto de Palmer en abdomen con cicatrices",
                            "Pruebas de seguridad y presión inicial",
                        ],
                        "puntos": [
                            "Ninguna técnica de entrada laparoscópica elimina por completo el riesgo de lesión, por lo que la elección depende de la anatomía y experiencia del operador. La técnica abierta de Hasson incide piel, separa tejidos hasta exponer y abrir la fascia y el peritoneo bajo visión directa, fija puntos fasciales de tracción y coloca un trócar romo antes de insuflar. Es la preferida en pacientes con cirugías previas o sospecha de adherencias periumbilicales.",
                            "La técnica cerrada con aguja de Veress emplea un estilete romo con resorte retráctil que se retrae al atravesar planos resistentes (fascia y peritoneo) y salta al entrar en cavidad libre protegiendo teóricamente las vísceras. Se introduce habitualmente en el ombligo (sitio de pared más delgada) con elevación controlada de la pared abdominal y ángulo dirigido hacia la pelvis (45° en delgados; ~90° en obesidad), evitando lesiones a la aorta o cava ubicadas justo por detrás del ombligo.",
                            "Cuando existen cicatrices medias previas o sospecha de adherencias umbilicales, el punto de Palmer (cuadrante superior izquierdo, 3 cm por debajo del reborde costal en la línea medioclavicular izquierda) ofrece una alternativa segura lejos de cirugías previas. Antes de puncionar el punto de Palmer es obligatorio confirmar descompresión gástrica con sonda orogástrica y descartar esplenomegalia o cirugía gástrica/esplénica previa en ese cuadrante.",
                            "Antes de elevar el flujo en la técnica cerrada, verifica siempre posición intraperitoneal mediante la prueba de aspiración (sin sangre ni contenido intestinal), prueba de la gota salina que desciende libremente y —la más confiable— presión intraabdominal inicial baja (<8–10 mmHg) con elevación progresiva y simétrica del timpanismo abdominal. Una presión elevada inmediata (>10 mmHg) sugiere punta atrapada en espacio preperitoneal, epiplón o víscera; nunca insistas insuflando a ciegas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 58 años con cesárea y laparotomía media previa por peritonitis se programa para colecistectomía laparoscópica. ¿Dónde y con qué técnica ingresas?",
                            "respuesta": "Evita punción umbilical cerrada con Veress; prefiere Hasson abierto o punto de Palmer (CSI, 3 cm bajo reborde costal LMC izquierda) previa sonda gástrica y presión inicial <8–10 mmHg.",
                        },
                    },
                    {
                        "titulo": "3. Colocación de trócares, triangulación y ergonomía de cámara",
                        "rotulos": [
                            "Principio geométrico de triangulación",
                            "Colocación de trócares bajo visión directa",
                            "Identificación de vasos epigástricos inferiores",
                            "Cierre fascial de puertos >=10 mm",
                        ],
                        "puntos": [
                            "Una buena triangulación evita el choque constante de instrumentos ('esgrima') y la fatiga del operador. Coloca el laparoscopio entre los dos puertos de trabajo principales buscando que la punta del órgano blanco forme el vértice de un triángulo equilátero, con un ángulo de aproximación de 60 a 90 grados entre ambos instrumentos de trabajo y una distancia cómoda entre puertos (al menos 5 a 8 cm) que permita la relación óptima 1:1 dentro y fuera del abdomen.",
                            "Una vez creado el neumoperitoneo e introducido el laparoscopio, todos los trócares secundarios se colocan estrictamente bajo visión directa continua desde el interior, observando el avance perpendicular de la punta hasta perforar el peritoneo sin acercarse a asas intestinales ni vasos mayores. El ángulo de entrada recto evita tunelizaciones oblicuas dolorosas y desgarros musculares que dificultan el movimiento de la pinza.",
                            "En el abdomen anterior inferior, la lesión de los vasos epigástricos inferiores (ramas de la ilíaca externa que ascienden bajo los rectos abdominales) es una causa clásica de sangrado masivo de pared o hematoma de rectos. Prevén esta complicación utilizando transiluminación desde el interior y visualizando directamente el pliegue umbilical lateral (donde discurren los vasos) antes de introducir trócares laterales.",
                            "Retira los trócares al final bajo visión directa para confirmar que no existe sangrado de los sitios de entrada ni atrapamiento visceral. Todo puerto de 10 mm o mayor (y en adultos mayores o casos de desnutrición incluso algunos de 5 mm sometidos a dilatación repetida) requiere cierre fascial seguro bajo visión directa para prevenir la hernia de puerto (Richter u oclusión intestinal estrangulada temprana).",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación del campo estéril laparoscópico: ordenamiento de torre, cables, trócares y disponibilidad inmediata de caja abierta de conversión.",
                        ),
                    },
                    {
                        "titulo": "4. Complicaciones agudas del acceso y del neumoperitoneo",
                        "rotulos": [
                            "Lesión vascular mayor retroperitoneal",
                            "Lesión visceral intestinal o gástrica",
                            "Embolia gaseosa por CO2 y bradicardia vagal",
                            "Enfisema subcutáneo y neumotórax",
                        ],
                        "puntos": [
                            "La complicación más catastrófica de la laparoscopía es la lesión de grandes vasos retroperitoneales (aorta abdominal, vena cava inferior o vasos ilíacos comunes), que ocurre casi siempre durante el acceso inicial cerrado con Veress o el primer trócar. Si aspiras sangre rutilante u oscura o ves hipotensión súbita inexplicable, deja el instrumento en su sitio para tamponar/marcar el punto, avisa de inmediato a anestesiología, activa protocolo de transfusión masiva y realiza laparotomía media de urgencia.",
                            "Las lesiones intestinales o gástricas ocurren hasta en la mitad de los casos durante la entrada inicial en pacientes con adherencias. Si se advierte entrada en víscera hueca antes de retirar la aguja o trócar, conviene dejarlo como guía para identificar y reparar con precisión el sitio lesionado (cierre primario en dos planos o resección según extensión); omitirla o confiar en un sello espontáneo conduce a peritonitis grave y sepsis tardía.",
                            "El estiramiento peritoneal rápido durante el inicio de la insuflación puede desencadenar un reflejo vasovagal intenso con bradicardia severa e incluso asistolia: la respuesta inmediata es desinflar el neumoperitoneo al instante y solicitar atropina si no revierte. La embolia gaseosa por CO2 (rara pero letal) ocurre por inyección directa en una vena grande o parénquima hepático; se presenta con caída abrupta de ETCO2, hipotensión, hipoxemia y soplo en 'rueda de molino': desinfla, coloca al paciente en decúbito lateral izquierdo con cabeza abajo (Durant), ventila con O2 100 % y aspira por CVC si está disponible.",
                            "El enfisema subcutáneo por colocación preperitoneal de la cánula o fugas repetidas provoca crepitación cervical/torácica y aumento rápido del ETCO2; generalmente se resuelve al reposicionar el trócar y aumentar la ventilación minuto sin suspender la cirugía. En disecciones hiatales o hepáticas puede producirse capnotórax (CO2 en cavidad pleural): si genera inestabilidad se disminuye la presión del neumoperitoneo, se pide PEEP y se valora descompresión pleural.",
                        ],
                    },
                    {
                        "titulo": "5. Manejo posoperatorio de heridas laparoscópicas y dolor referido",
                        "rotulos": [
                            "Omalgia derecha por irritación frénica",
                            "Infiltración local de puertos y drenaje del gas",
                            "Vigilancia de sangrado de sitio de puerto",
                            "Hernia de puerto e infección tardía",
                        ],
                        "puntos": [
                            "Hasta la mitad de los pacientes sometidos a laparoscopía refiere dolor en hombro derecho (omalgia) durante las primeras 24 a 48 horas. No se debe a una lesión del hombro, sino a la irritación ácida y mecánica del diafragma por el CO2 residual atrapado bajo la cúpula (ácido carbónico) que estimula el nervio frénico (raíces C3–C5). Exprimir suavemente el gas al final de la cirugía, evitar presiones innecesariamente altas e indicar analgesia multimodal alivian el síntoma.",
                            "La infiltración pre-incisional o al cierre de cada puerto con anestésico local de larga duración (bupivacaína o ropivacaína respetando la dosis tóxica máxima por kg) reduce significativamente el dolor somático de pared y el requerimiento de opioides en las primeras horas. Asegura también una aspiración y salida controlada del gas residual antes de retirar el último trócar para minimizar el neumoperitoneo posoperatorio sintomático.",
                            "Durante la recuperación vigila signos de sangrado oculto de pared en el sitio de trócares laterales (hematoma expansivo o caída inesperada de hemoglobina), así como taquicardia persistente, fiebre o dolor desproporcionado. Recuerda que el neumoperitoneo radiológico residual puede verse hasta 3–7 días posoperatorios, pero un aumento progresivo del aire libre o su asociación con irritación peritoneal siempre obliga a descartar perforación visceral o fuga anastomótica.",
                            "Cierra la piel de los puertos pequeños con sutura intradérmica absorbible o puntos subdérmicos sin tensión y protege la fascia de puertos >=10 mm para evitar hernias de puerto. Ante dolor localizado, náusea, vómito o tumoración irreductible junto a una cicatriz de trócar días después del alta, sospecha inmediatamente hernia encarcelada de tipo Richter (pellizcamiento del borde antimesentérico del intestino sin oclusión total) y solicita TC o exploración quirúrgica.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Afrontamiento preciso de incisiones de trócares y cierre fascial seguro de puertos >=10 mm para prevenir hernia de puerto.",
                        ),
                    },
                    {
                        "titulo": "6. Criterios de conversión oportuna a cirugía abierta y trabajo de cámara",
                        "rotulos": [
                            "Conversión como decisión de seguridad",
                            "Indicaciones absolutas de conversión inmediata",
                            "Manejo de óptica de 0° y 30°",
                            "Prevención de visión en túnel y empañamiento",
                        ],
                        "puntos": [
                            "El principio fundamental de la cirugía mínimamente invasiva es que la conversión a cirugía abierta jamás representa un fracaso técnico sino una decisión madura de seguridad para proteger la vida del paciente. Toda laparoscopía inicia con la caja de instrumental abierto disponible y verificada en sala y con el consentimiento informado explicando explícitamente la posibilidad de convertir si las condiciones anatómicas o fisiológicas lo exigen.",
                            "Las indicaciones principales para convertir de inmediato incluyen: hemorragia no controlable en segundos por vía laparoscópica, incapacidad de identificar con seguridad las estructuras anatómicas (por ejemplo, inflamación severa o adherencias densas que impiden lograr la visión crítica de seguridad en colecistectomía), sospecha de lesión visceral mayor que requiera reparación abierta segura, o intolerancia hemodinámica/respiratoria severa al neumoperitoneo.",
                            "Como R1, tu papel más frecuente al inicio será manejar la cámara con excelencia: mantén el horizonte nivelado (la referencia superior de la cámara siempre arriba), centra el instrumento activo del cirujano, evita movimientos bruscos que mareen al equipo y comprende la diferencia entre óptica de 0° (visión frontal directa) y de 30° (girando el cable de luz puedes observar 'alrededor de las esquinas' y visualizar mejor estructuras ocultas).",
                            "Antes de introducir el laparoscopio, precalienta la punta con baño térmico o solución antifog estéril para evitar empañamiento constante, y mantén el puerto de insuflación alejado de la entrada de cámara para reducir la condensación. Al finalizar o al retirar un trócar, nunca pierdas de vista las puntas de pinzas ni tijeras fuera del monitor: la regla básica es 'si no lo ves, no lo muevas y no le des energía'.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colecistectomía laparoscópica electiva aparece bradicardia súbita de 36 lpm con presión arterial de 72/40 mmHg inmediatamente tras iniciar la insuflación de CO2 a 15 mmHg. ¿Cuál es la primera maniobra exacta y qué haces después?",
                            "respuesta": "1) Detener la insuflación y desinflar completamente el neumoperitoneo de forma inmediata (abre válvulas de trócares). 2) Avisar a anestesiología para soporte hemodinámico (atropina IV si persiste bradicardia vasovagal, evaluar O2 100 % y descartar embolia gaseosa por CO2). Solo si se estabiliza y se descarta lesión vascular o embolia se reconsidera re-insuflar a presión menor (8–10 mmHg).",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Acceso laparoscópico y conducta ante emergencias del neumoperitoneo",
                    "columnas": ["Situación / Técnica", "Cuándo preferirla / Signo clave", "Presión / Referencia", "Acción prioritaria"],
                    "filas": [
                        ["Acceso Hasson (abierto)", "Cirugías previas, sospecha de adherencias", "Visión directa fascial y peritoneal", "Suturas de sostén y trócar romo antes de insuflar"],
                        ["Aguja de Veress (cerrado)", "Abdomen virgen sin adherencias", "Presión inicial <8–10 mmHg", "Pruebas de aspiración/gota y no insuflar con P alta"],
                        ["Punto de Palmer (CSI)", "Cicatriz media previa u ombligo hostil", "3 cm bajo reborde costal LMC izq.", "Sonda gástrica previa; descartar esplenomegalia"],
                        ["Bradicardia / reflejo vagal", "Inicio de insuflación -> FC <45 lpm", "Estiramiento peritoneal rápido", "Desinflar al instante + atropina si persiste"],
                        ["Embolia gaseosa CO2", "Caída súbita ETCO2 + choque + soplo", "Entrada directa venosa/hepática", "Desinflar + decúbito lat. izq. (Durant) + O2 100 %"],
                    ],
                },
                "banderas_rojas": [
                    "Insistir en insuflar CO2 con presión inicial >10 mmHg tras colocar aguja de Veress: indica punta preperitoneal, en epiplón o dentro de víscera.",
                    "Retirar inmediatamente la aguja o trócar tras perforar un vaso retroperitoneal o víscera hueca sin mantener referencia anatómica ni avisar a anestesia.",
                    "Ignorar una bradicardia súbita o caída brusca de ETCO2 al iniciar la insuflación sin desinflar de inmediato el neumoperitoneo.",
                    "Colocar trócares secundarios a ciegas sin visión directa ni identificar vasos epigástricos inferiores por transiluminación.",
                    "Dejar sin cierre fascial un puerto de 10 mm o mayor por riesgo de hernia incisional de puerto o estrangulamiento tipo Richter.",
                ],
                "perlas": [
                    "El CO2 es el gas ideal en laparoscopía porque no es inflamable, se absorbe y elimina rápido por el pulmón y reduce el riesgo de embolia letal.",
                    "En abdomen con múltiples cirugías previas, evita la punción umbilical cerrada: prefiere acceso abierto (Hasson) o punto de Palmer previa descompresión gástrica.",
                    "El mejor indicador de posición intraperitoneal correcta de la aguja de Veress es una presión intraabdominal inicial baja (<8–10 mmHg) con flujo libre.",
                    "La triangulación adecuada coloca los puertos de trabajo en ángulo de 60–90° con la cámara en medio, evitando el efecto de 'esgrima' entre instrumentos.",
                    "Convertir oportunamente a cirugía abierta ante anatomía oscura o sangrado no controlable es una señal de buen juicio quirúrgico, nunca un fracaso.",
                ],
            },
            "guion": {
                "entrada": "La cirugía mínimamente invasiva ofrece enormes beneficios al paciente, pero nos obliga a pensar en tres dimensiones y a entender la fisiología de un abdomen presurizado. Hoy dominarás el neumoperitoneo con CO2, el acceso seguro con Hasson y Veress, la triangulación de trócares, las emergencias de entrada y el arte de saber cuándo convertir.",
                "puentes": [
                    "Empecemos por la fisiología: qué le ocurre al corazón, al pulmón y al riñón cuando inflamos el abdomen con CO2 a 12 a 15 mmHg.",
                    "Ahora decidamos cómo entrar sin dañar: cuándo elegir Hasson, cómo comprobar la aguja de Veress y por qué el punto de Palmer salva vidas en abdomenes hostiles.",
                    "Una vez adentro, aprendamos la geometría del éxito: triangulación de trócares, cuidado de los epigástricos y cierre fascial de puertos grandes.",
                    "Revisemos las cuatro emergencias clásicas de la laparoscopía: lesión vascular mayor, perforación visceral, bradicardia vagal y embolia por CO2.",
                    "Después del cierre siguen detalles clave: el porqué de la omalgia derecha, la infiltración local y la sospecha temprana de hernia de Richter.",
                    "Cerramos con madurez quirúrgica: criterios claros de conversión oportuna y cómo ser el mejor camarógrafo de tu servicio.",
                ],
                "cierre": "Antes de tu próxima laparoscopía haz este chequeo mental: acceso seguro según cicatrices, presión inicial baja, trócares bajo visión directa, vasos epigástricos respetados y disposición absoluta para desinflar o convertir si la seguridad lo exige. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"nombre": "SAGES — Guidelines & Educational Resources for Safe Laparoscopy and FLS", "anio": 2024, "url": "https://www.sages.org"},
                {"nombre": "Deerenberg EB et al. — EHS/AHS 2022 Guideline for Closure of Abdominal Wall Incisions (Trocar Site Closure)", "anio": 2022, "url": "https://doi.org/10.1093/bjs/znac302"},
                {"nombre": "World Health Organization — Safe Surgery Programme", "anio": 2024, "url": "https://www.who.int/teams/patient-safety/safe-surgery"},
            ],
            "tarjetas": [
                card("¿Qué tres propiedades convierten al CO2 en el gas de elección para el neumoperitoneo?", "No es inflamable/combustible, tiene alta solubilidad sanguínea (menor riesgo de embolia letal) y se elimina fácilmente por vía respiratoria."),
                card("¿Cuál es la presión habitual del neumoperitoneo en adultos y cuándo debe reducirse a 8–10 mmHg?", "12–15 mmHg en adultos sanos; bajar a 8–10 mmHg en pacientes ancianos, cardiópatas, EPOC severo, inestabilidad hemodinámica o embarazo."),
                card("¿Qué cambios cardiovasculares provoca el neumoperitoneo con CO2 a 12–15 mmHg?", "Disminuye el retorno venoso (precarga) por compresión de cava, eleva la resistencia vascular sistémica (poscarga) y puede reducir el gasto cardiaco 10–30 %."),
                card("¿En qué escenarios se prefiere la técnica abierta de Hasson o el punto de Palmer sobre la punción umbilical cerrada?", "En pacientes con laparotomías previas, cicatrices medias o sospecha de adherencias periumbilicales."),
                card("¿Dónde se ubica exactamente el punto de Palmer y qué requisito previo es obligatorio?", "3 cm bajo el reborde costal izquierdo en la línea medioclavicular; exige descompresión gástrica previa con sonda y descartar esplenomegalia."),
                card("¿Cuál es el indicador más confiable de que la aguja de Veress se encuentra libre en cavidad peritoneal?", "Una presión intraabdominal inicial baja (<8–10 mmHg) con incremento gradual y simétrico durante la insuflación inicial."),
                card("¿Qué ángulo ideal debe formarse entre los dos instrumentos de trabajo en la triangulación laparoscópica?", "Aproximadamente 60° a 90° con la cámara situada entre ambos puertos para evitar el choque de instrumentos ('esgrima')."),
                card("¿Qué vasos de la pared abdominal inferior deben identificarse por transiluminación antes de poner trócares laterales?", "Los vasos epigástricos inferiores, cuyo trayecto discurre lateral al músculo recto y puede causar hemorragia severa o hematoma."),
                card("¿Qué maniobra inmediata se realiza ante bradicardia vagal súbita al iniciar el neumoperitoneo?", "Detener la insuflación y desinflar completamente el abdomen al instante; administrar atropina IV si la bradicardia persiste."),
                card("¿Cómo se presenta la embolia gaseosa por CO2 y cuál es su manejo posicional clásico?", "Caída súbita de ETCO2, hipotensión, hipoxemia y soplo en rueda de molino; desinflar, decúbito lateral izquierdo con cabeza abajo (Durant) y O2 al 100 %."),
                card("¿Qué explica el dolor en hombro derecho (omalgia) tras una colecistectomía laparoscópica?", "Irritación diafragmática por CO2 residual (ácido carbónico) transmitida por el nervio frénico (C3–C5); mejora evacuando bien el gas y con analgesia multimodal."),
                card("¿Qué puertos laparoscópicos requieren cierre fascial sistemático y qué hernia grave previenen?", "Todos los puertos de >=10 mm (y algunos de 5 mm muy manipulados); previenen la hernia de puerto y el estrangulamiento tipo Richter."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 71 años con insuficiencia cardiaca leve y dos laparotomías previas por peritonitis se someterá a laparoscopía diagnóstica. ¿Qué técnica de acceso inicial y meta de presión son las más seguras?",
                    [
                        "Aguja de Veress periumbilical a 20 mmHg de presión",
                        "Técnica abierta de Hasson (o punto de Palmer) manteniendo neumoperitoneo bajo de 8–10 mmHg",
                        "Trócar cortante a ciegas en cicatriz umbilical a 15 mmHg",
                        "Insuflar con oxígeno suplementario al 100 % para evitar hipercapnia",
                    ],
                    1,
                    "Con cicatrices previas se prefiere acceso abierto (Hasson) o Palmer; en reserva cardiovascular limitada se trabaja con neumoperitoneo reducido (8–10 mmHg).",
                ),
                preg(
                    "Durante el acceso cerrado con aguja de Veress en el ombligo, el insuflador marca una presión inicial inmediata de 18 mmHg sin flujo de gas. ¿Cuál es la interpretación y conducta correcta?",
                    [
                        "Subir la alarma a 25 mmHg para vencer la resistencia",
                        "Sospechar punta mal posicionada (espacio preperitoneal, epiplón o víscera), detener la insuflación y reposicionar o convertir a Hasson",
                        "Continuar insuflando hasta que se abombe la parte superior del tórax",
                        "Colocar inmediatamente un trócar de 12 mm por el mismo orificio",
                    ],
                    1,
                    "Una presión inicial alta (>10 mmHg) es la señal cardinal de mala posición de la aguja de Veress; nunca debe insuflarse a ciegas contra resistencia.",
                ),
                preg(
                    "Al iniciar rápidamente el neumoperitoneo con CO2, la frecuencia cardiaca cae de 82 a 38 lpm y la presión arterial desciende a 70/40 mmHg. ¿Cuál es el paso prioritario inmediato?",
                    [
                        "Aumentar la presión intraabdominal a 18 mmHg para mejorar la exposición",
                        "Detener la insuflación y desinflar completamente el neumoperitoneo de inmediato",
                        "Administrar un bolo rápido de nitroglicerina IV",
                        "Colocar al paciente en posición anti-Trendelenburg extrema",
                    ],
                    1,
                    "La distensión peritoneal rápida desencadena un reflejo vasovagal intenso; desinflar de inmediato suele revertir el cuadro junto con atropina si persiste.",
                ),
                preg(
                    "A los 20 minutos de una laparoscopía, el anestesiólogo reporta caída abrupta del ETCO2 de 38 a 14 mmHg, hipotensión severa, cianosis y un soplo cardiaco en 'rueda de molino'. ¿Qué complicación sospechas y qué posición adoptas?",
                    [
                        "Atelectasia basal; posición sentada a 90°",
                        "Embolia gaseosa por CO2; desinflar, posición de Durant (decúbito lateral izquierdo con cabeza abajo) y O2 100 %",
                        "Omalgia frénica; administrar ketorolaco IV",
                        "Enfisema subcutáneo leve; continuar sin cambios",
                    ],
                    1,
                    "Caída súbita de ETCO2 con choque y soplo en rueda de molino es clásica de embolia gaseosa masiva; requiere desinflado inmediato, posición de Durant y O2 100 %.",
                ),
                preg(
                    "¿Cuál es la complicación vascular más letal del acceso umbilical cerrado y qué signo intraoperatorio o hemodinámico debe alertarte al instante?",
                    [
                        "Lesión de vena epigástrica superficial; eritema cutáneo leve",
                        "Lesión de aorta abdominal, cava inferior o vasos ilíacos; retorno de sangre por aguja o hipotensión súbita inexplicada",
                        "Edema del ligamento redondo; aumento de ETCO2 a 40 mmHg",
                        "Desgarro de la piel umbilical; sangrado capilar autolimitado",
                    ],
                    1,
                    "La aorta y la cava se encuentran inmediatamente posteriores al ombligo; ante sospecha de lesión mayor se avisa a anestesia y se procede a laparotomía media de urgencia.",
                ),
                preg(
                    "Un paciente refiere dolor agudo en hombro derecho 12 horas después de una colecistectomía laparoscópica sin incidentes; está afebril, FC 78 lpm, abdomen blando y sin dolor a la descompresión. ¿Cuál es la causa más probable?",
                    [
                        "Tromboembolia pulmonar masiva como primera opción",
                        "Irritación del nervio frénico por CO2 residual bajo el diafragma (omalgia poslaparoscópica)",
                        "Isquemia miocárdica inferior por neumoperitoneo tardío",
                        "Lesión de vía biliar con bilioma",
                    ],
                    1,
                    "En paciente estable y con abdomen blando, el dolor en hombro derecho es típico de irritación diafragmática por CO2 residual (omalgia), manejada con analgesia multimodal.",
                ),
                preg(
                    "Al finalizar una apendicectomía laparoscópica usando puertos de 12 mm umbilical, 5 mm suprapúbico y 5 mm en FII, ¿qué cierre prevendrá con mayor eficacia una hernia de Richter posoperatoria?",
                    [
                        "Cerrar solo piel con tiras adhesivas en el puerto de 12 mm",
                        "Cierre fascial seguro bajo visión directa del puerto de 12 mm (y todo puerto >=10 mm)",
                        "Dejar abierto el defecto fascial para que drene el gas",
                        "Colocar un drenaje Penrose en el puerto umbilical",
                    ],
                    1,
                    "Todos los defectos fasciales de puertos >=10 mm deben suturarse para prevenir hernia incisional o estrangulamiento intestinal tipo Richter.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones constituye una indicación clara para convertir una laparoscopía a cirugía abierta de manera oportuna?",
                    [
                        "Una cirugía electiva que tarda 10 minutos más de lo esperado pero avanza con claridad anatómica",
                        "Incapacidad para identificar con seguridad la anatomía o sangrado activo no controlable rápidamente por laparoscopía",
                        "Solicitud del paciente antes de entrar porque prefiere cicatrices más pequeñas",
                        "Presencia de un trócar de 5 mm ligeramente angulado que se puede recolocar",
                    ],
                    1,
                    "La conversión protege la vida del paciente ante hemorragia no controlable, anatomía insegura o intolerancia fisiológica al neumoperitoneo.",
                ),
            ],
            "caso": {
                "titulo": "Acceso laparoscópico en abdomen con cicatriz previa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te preparas para realizar una colecistectomía laparoscópica en un hombre de 64 años con cicatriz media infra y supraumbilical por apendicitis perforada hace 15 años e índice de masa corporal de 29 kg/m2. ¿Cuál es la estrategia de acceso más segura?",
                        "opciones": [
                            {
                                "t": "Acceso abierto de Hasson lejos de la zona más adherente o entrada por punto de Palmer en CSI previa descompresión gástrica con sonda",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente criterio: evitas punción a ciegas sobre adherencias periumbilicales previas reduciendo riesgo de lesión intestinal o vascular.",
                            },
                            {
                                "t": "Punción rápida a ciegas con aguja de Veress directamente sobre la cicatriz umbilical",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error de alto riesgo: las asas intestinales pueden estar adheridas justo bajo la cicatriz umbilical previa.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Ingresas sin incidentes, colocas los puertos secundarios bajo visión directa visualizando los vasos epigástricos y respetas la triangulación. Dos minutos después de alcanzar 15 mmHg, anestesia informa que el paciente pasa de FC 78 a 39 lpm con PA 74/42 mmHg. ¿Qué haces?",
                        "opciones": [
                            {
                                "t": "Abrir válvulas de los trócares para desinflar completamente de inmediato y coordinar con anestesiología atropina si persiste y búsqueda de otras causas",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Reacción impecable ante un probable reflejo vasovagal por distensión peritoneal; al desinflar rápidamente se restaura la precarga y el tono vagal.",
                            },
                            {
                                "t": "Seguir disecando el triángulo de Calot rápido para terminar antes de que baje más la presión",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error peligroso: continuar con abdomen presurizado ante hipotensión y bradicardia severas puede progresar a asistolia.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "La FC y la PA se normalizan al instante tras desinflar; decides re-insuflar suavemente a 10 mmHg y concluyes la colecistectomía con visión crítica segura. Al retirar los puertos (incluyendo uno de 12 mm umbilical), ¿cuál es el cierre correcto?",
                        "opciones": [
                            {
                                "t": "Evacuar el CO2 residual, infiltrar anestésico local, retirar trócares bajo visión directa verificando hemostasia y cerrar la fascia del puerto de 12 mm",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Cierre perfecto: disminuye omalgia y dolor de herida, descarta sangrado epigástrico y previene hernia de puerto.",
                            },
                            {
                                "t": "Dejar salir el gas parcialmente y poner solo tiras adhesivas cutáneas en el puerto de 12 mm sin sutura fascial",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Riesgo alto de hernia incisional de puerto con estrangulamiento tipo Richter y mayor omalgia posoperatoria.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El paciente despierta estable, sin omalgia intensa ni complicaciones de herida, y egresa al día siguiente tolerando vía oral. Integraste fisiología del neumoperitoneo y seguridad laparoscópica.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Manejo posoperatorio y complicaciones tempranas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "cx-r1-b2-posoperatorio-complicaciones-tempranas",
            "titulo": "Manejo posoperatorio y complicaciones tempranas",
            "anio": "R1",
            "bloque": 2,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Algoritmo de fiebre posoperatoria (las 5 W), íleo posoperatorio, retención urinaria aguda, atelectasia y dehiscencia de herida o evisceración",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 63 años en su cuarto día tras colectomía abierta presenta fiebre de 38.7 °C, taquicardia de 112 lpm, distensión abdominal sin canalizar gases y un apósito súbitamente empapado con líquido serosanguinolento color 'agua de lavar carne': ¿qué emergencia quirúrgica está anunciando ese signo, cómo integras las 5 W y cuál es tu conducta inmediata?",
            "repasoClase": [1, 2, 3, 4, 5, 6],
            "resumen": {
                "intro": "Gran parte de la morbimortalidad quirúrgica se decide en la sala de hospitalización durante los primeros siete días posoperatorios. Saber distinguir una respuesta inflamatoria esperada de una complicación temprana grave exige exploración física sistemática diaria, lectura crítica de signos vitales y dominio de las cinco causas clásicas de fiebre posoperatoria (las 5 W). Reconocer a tiempo atelectasia, retención urinaria, íleo, tromboembolia, infección o dehiscencia fascial salva vidas.",
                "secciones": [
                    {
                        "titulo": "1. Fiebre posoperatoria y enfoque sistemático de las 5 W",
                        "rotulos": [
                            "Regla temporal de las 5 W y sus límites",
                            "Causa inflamatoria temprana en primeras 24–48 h",
                            "Evaluación clínica dirigida antes de pedir paneles",
                            "Banderas de alarma de sepsis o fuga",
                        ],
                        "puntos": [
                            "La fiebre posoperatoria (temperatura >=38.0 °C en dos tomas o >=38.3 °C aislada) se aborda con la mnemotecnia clásica de las 5 W: Wind (pulmón/atelectasia o neumonía, días 0–2), Water (infección urinaria, días 3–5), Wound (infección de sitio quirúrgico, días 4–7), Walk (tromboembolia venosa/TVP o TEP, días 5–7 o más) y Wonder drugs/What did we do (fármacos, colecciones, fuga anastomótica o flebitis, cualquier día).",
                            "En las primeras 24 a 48 horas la mayoría de las fiebres leves responde a la liberación de citocinas inflamatorias del propio trauma quirúrgico (interleucinas 1 y 6, factor de necrosis tumoral) o a atelectasia basal, y rara vez justifica iniciar antibióticos empíricos ni pedir baterías masivas sin signos focales. Sin embargo, fiebre alta (>39 °C), escalofríos, hipotensión o taquicardia marcada en día 1 exigen descartar causas fulminantes como fascitis necrotizante, sepsis abdominal o reacción transfusional.",
                            "La exploración física dirigida guía los estudios y evita costos inútiles: revisa siempre primero los signos vitales y su tendencia, ausculta campos pulmonares, palpa y descubre completamente la herida quirúrgica, revisa sitios de inserción venosa y sondas, palpa pantorrillas y evalúa la consistencia abdominal. Solo después solicita estudios focalizados (urocultivo, radiografía o TC con contraste si sospechas colección o fuga) según tu hipótesis clínica.",
                            "Nunca asumas ciegamente que la cronología descarta una causa grave: una infección necrotizante por estreptococo o clostridios debuta en el primer día posoperatorio, y una fuga anastomótica suele anunciarse primero con taquicardia persistente (>100 lpm), íleo recurrente, febrícula y malestar general antes de manifestarse con fiebre franca o peritonitis. En todo paciente séptico posoperatorio la prioridad es estabilidad hemodinámica y búsqueda anatómica del foco.",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b2-svg-posop-5w",
                            "Algoritmo temporal de fiebre posoperatoria (las 5 W), signos críticos de alarma y manejo inicial en piso quirúrgico.",
                        ),
                    },
                    {
                        "titulo": "2. Atelectasia y complicaciones pulmonares tempranas (Wind)",
                        "rotulos": [
                            "Fisiopatología de la atelectasia basal",
                            "Manifestaciones clínicas y diagnóstico",
                            "Prevención y tratamiento físico activo",
                            "Diferenciación con neumonía y broncoaspiración",
                        ],
                        "puntos": [
                            "La atelectasia es la complicación pulmonar posoperatoria más frecuente y aparece desde el primer día tras cirugías abdominales superiores o torácicas bajo anestesia general. Se debe a pérdida de capacidad residual funcional, respiración superficial secundaria al dolor incisional, acumulación de secreciones espesas y reducción de la tos eficaz; el colapso alveolar altera la relación ventilación-perfusión favoreciendo hipoxemia leve.",
                            "Clínicamente se sospecha en pacientes con febrícula vespertina, taquipnea leve, hipoxemia moderada y disminución del murmullo vesicular o estertores finos en las bases pulmonares. No se requiere radiografía de tórax rutinaria para confirmar una atelectasia típica leve en paciente estable; la placa se reserva para fiebre persistente, hipoxemia significativa o sospecha de neumonía, derrame, edema o neumotórax.",
                            "El tratamiento es primordialmente mecánico y fisiológico, nunca antibiótico: control efectivo del dolor mediante analgesia multimodal (permitiendo inspiración profunda sin temor), espirometría incentiva supervisada (10 inhalaciones lentas sostenidas cada hora despierto), tos asistida protegiendo la herida con una almohada, elevación de la cabecera a 30–45° y deambulación temprana el mismo día o al día siguiente.",
                            "Si la fiebre empeora después del tercer día acompañada de esputo purulento, leucocitosis creciente, deterioro de la oxigenación o infiltrado nuevo en la radiografía de tórax, reclasifica hacia neumonía asociada a la atención de la salud o neumonitis/neumonía por broncoaspiración e inicia cultivo respiratorio y antibióticos empíricos ajustados a la flora hospitalaria.",
                        ],
                    },
                    {
                        "titulo": "3. Íleo posoperatorio fisiológico vs íleo prolongado y obstrucción",
                        "rotulos": [
                            "Duración esperada por segmento intestinal",
                            "Factores que agravan o perpetúan el íleo",
                            "Medidas terapéuticas y descarte de causas secundarias",
                            "Diferenciación con obstrucción mecánica temprana",
                        ],
                        "puntos": [
                            "Tras una cirugía abdominal se produce un íleo fisiológico transitorio por manipulación intestinal, reflejos simpáticos inhibidores e inflamación local. En condiciones habituales la motilidad se recupera en orden secuencial: intestino delgado en las primeras 24 horas, estómago entre 24 y 48 horas, y colon entre 48 y 72 horas (más corto tras laparoscopía). Cuando la intolerancia oral, distensión y ausencia de canalización persisten más de 3 a 5 días se habla de íleo posoperatorio prolongado.",
                            "Los principales catalizadores reversibles son los opioides (que inhiben directamente el plexo mientérico), la sobrecarga de cristaloides con edema de asa, los trastornos electrolíticos (sobre todo hipokalemia e hipomagnesemia), la hipoalbuminemia y la inmovilidad. Sin embargo, el R1 debe recordar una regla cardinal: un íleo que no mejora o reaparece súbitamente tras haber tolerado dieta suele ser la máscara de una complicación intraabdominal grave (absceso, fuga anastomótica o sepsis).",
                            "El manejo conservador del íleo se apoya en descanso intestinal temporal, reposición guiada de líquidos y corrección estricta de potasio y magnesio, suspensión o reducción al mínimo de opioides sustituyéndolos por analgesia multimodal, deambulación frecuente y goma de mascar (que estimula el reflejo cefalovagal). La sonda nasogástrica solo se instala si existe vómito persistente, distensión tensa o riesgo de broncoaspiración, nunca de rutina.",
                            "Distingue siempre el íleo funcional de una obstrucción mecánica temprana (por adherencias, hernia interna o hernia de puerto): la obstrucción suele cursar con dolor cólico en oleadas, ruidos hidroaéreos hiperactivos de tono metálico iniciales y dilatación focal en radiografía o TC con punto de transición. Ante cualquier duda diagnóstica, leucocitosis creciente o signos peritoneales solicita tomografía computarizada abdominal con contraste.",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Vigilancia posoperatoria integral: monitoreo de taquicardia, perfusión tisular, lesión miocárdica y detección precoz de complicaciones.",
                        ),
                    },
                    {
                        "titulo": "4. Retención urinaria aguda posoperatoria e infección urinaria (Water)",
                        "rotulos": [
                            "Factores de riesgo de retención urinaria aguda",
                            "Diagnóstico rápido por ultrasonido vesical",
                            "Algoritmo de manejo y retiro seguro de sonda",
                            "Infección urinaria asociada a catéter (ITU-AC)",
                        ],
                        "puntos": [
                            "La retención urinaria posoperatoria aguda afecta con frecuencia a hombres mayores con hiperplasia prostática benigna y a pacientes sometidos a anestesia neuroaxial, cirugía anorrectal, pélvica o hernioplastia inguinal, especialmente cuando reciben exceso de fluidos intravenosos y opioides. Suele manifestarse entre las 4 y 12 horas posoperatorias con agitación, taquicardia, hipertensión, globo vesical suprapúbico doloroso o incontinencia por rebosamiento.",
                            "La confirmación no requiere retrasos: palpa el hipogastrio y utiliza un escáner vesical portátil o ultrasonido a la cabecera. Un volumen residual mayor de 300 a 400 mL en un paciente incapaz de miccionar confirma retención urinaria y exige descompresión antes de producir lesión vesical por sobredistensión, disfunción autonómica o bacteriemia. Siempre recuerda descartar primero retención antes de culpar al dolor o a la ansiedad por la agitación posoperatoria.",
                            "Si el paciente no logra micción espontánea tras deambular o sentarse con privacidad, realiza sondeo vesical intermitente estéril (entrada y salida). Cuando se requiere un segundo sondeo o el volumen inicial supera los 500–800 mL, deja sonda Foley permanente temporal por 24 a 48 horas e inicia antagonistas alfa-1 adrenérgicos (como tamsulosina) si existe sospecha de componente prostático antes del retiro para prueba de micción.",
                            "La infección urinaria asociada a catéter (Water, días 3–5) se correlaciona directamente con los días de permanencia de la sonda Foley. Ante fiebre y disuria o turbidez urinaria, obtén examen general de orina y urocultivo idealmente tras retirar o reemplazar la sonda si lleva más de 48 horas instalada, e inicia antibiótico dirigido evitando tratar bacteriuria asintomática. La mejor prevención es retirar toda sonda vesical no indispensable en las primeras 24 horas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Hombre de 68 años operado de hernioplastia inguinal bajo bloqueo espinal; 7 horas después está inquieto, sudoroso, TA 164/96 mmHg, FC 106 lpm y refiere presión en hipogastrio sin lograr orinar. El ultrasonido vesical estima 680 mL. ¿Cuál es tu conducta correcta?",
                            "respuesta": "Se trata de retención urinaria aguda posoperatoria (no de dolor incisional ni crisis hipertensiva primaria). Realiza cateterismo vesical estéril descompresivo; por superar 500–600 mL deja sonda Foley 24–48 h, revisa aporte hídrico y opioides, y considera iniciar tamsulosina antes del retiro.",
                        },
                    },
                    {
                        "titulo": "5. Infección de sitio quirúrgico (Wound) y dehiscencia fascial o evisceración",
                        "rotulos": [
                            "Infección superficial vs profunda y órgano-espacio",
                            "Signo centinela de dehiscencia fascial",
                            "Manejo de emergencia de la evisceración",
                            "Prevención y cierre definitivo de pared",
                        ],
                        "puntos": [
                            "La infección de sitio quirúrgico (ISQ) suele aparecer entre los días 4 y 7 posoperatorios. La ISQ superficial (piel y tejido subcutáneo) cursa con eritema, calor, induración, dolor localizado y exudado purulento: su tratamiento fundamental es retirar puntos de piel, abrir la herida para drenaje completo y realizar curaciones, añadiendo antibióticos solo si hay celulitis extensa o compromiso sistémico. Las ISQ profundas o de órgano-espacio exigen imagen (TC) y drenaje percutáneo o quirúrgico.",
                            "La dehiscencia fascial aguda (separación de la aponeurosis con o sin salida de vísceras) suele ocurrir entre los días 5 y 10 posoperatorios, precipitada por infección profunda, cierre técnico inadecuado (mordidas grandes o isquemia), desnutrición, esteroides, ascitis o accesos de tos. Su signo centinela clásico e inconfundible es la salida repentina de abundante líquido serosanguinolento color asalmonado ('agua de lavar carne') a través de la herida.",
                            "Si la piel se abre y ocurre evisceración (asas intestinales visibles fuera del abdomen), constituye una verdadera emergencia quirúrgica. En cama, jamás intentes reintroducir las asas a la fuerza ni dejes gasas secas: cubre inmediatamente las vísceras con compresas estériles ampliamente humedecidas en solución salina tibia, coloca una faja o protección suave para contenerlas, mantén ayuno, vía IV, antibiótico profiláctico de amplio espectro y traslada de urgencia a quirófano.",
                            "En el quirófano, la dehiscencia fascial o evisceración se explora buscando infección o fuga oculta subyacente, se lava abundantemente la cavidad y se decide entre cierre fascial primario reforzado (si los bordes están sanos y sin tensión excesiva) o cierre abdominal temporal con terapia de presión negativa si existe edema severo o peritonitis. En dehiscencia parcial pequeña con paciente estable sin evisceración se puede considerar manejo conservador cuidadoso solo tras valoración experta.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Inspección diaria de la línea de sutura: diferenciación entre cicatrización normal, ISQ superficial y signo de dehiscencia fascial.",
                        ),
                    },
                    {
                        "titulo": "6. Tromboembolia venosa (Walk), fiebre por fármacos y alta segura",
                        "rotulos": [
                            "Sospecha de TVP y TEP posoperatoria",
                            "Fiebre por fármacos y flebitis de catéteres",
                            "Seguimiento diario de laboratorios y drenajes",
                            "Criterios de egreso seguro y alarma",
                        ],
                        "puntos": [
                            "La enfermedad tromboembólica venosa (Walk, típicamente a partir de los días 5 a 7 pero posible en cualquier momento hasta 90 días posalta) es una de las principales causas evitables de muerte súbita posoperatoria. Sospecha TVP ante edema unilateral, eritema o dolor de pantorrilla (confirma con ultrasonido Doppler venoso); sospecha TEP ante disnea súbita, dolor pleurítico, taquicardia inexplicada o caída de saturación, indicando angio-TC pulmonar y anticoagulación oportuna si no hay sangrado activo.",
                            "En el grupo de 'Wonder drugs' revisa sistemáticamente la lista de medicamentos (betalactámicos, sulfas, fenitoína, heparina) y todos los accesos vasculares: una flebitis química o bacteriana en un catéter periférico es causa frecuente y fácilmente tratable de fiebre con eritema y cordón indurado en el antebrazo; retira y cambia la vía al primer signo. También considera gota aguda, abstinencia alcohólica o transfusión reciente como diagnósticos diferenciales no quirúrgicos.",
                            "Complementa la exploración física con revisión diaria del balance hídrico, diuresis horaria (meta >=0.5 mL/kg/h), aspecto y volumen de drenajes (bilis, sangre, pus o material entérico obligan a revaluación inmediata) y tendencia de hemoglobina, leucocitos y creatinina. Una proteína C reactiva persistentemente alta o ascendente en los días 3 a 5 tras cirugía colorrectal o gastrointestinal es un marcador sensible para sospechar fuga anastomótica temprana.",
                            "Antes de firmar el alta hospitalaria, confirma el cumplimiento de criterios objetivos: estabilidad hemodinámica sin fiebre, dolor controlado con analgésicos orales, tolerancia adecuada a dieta blanda, función urinaria normal, deambulación autónoma y herida limpia sin alarma. Entrega instrucciones escritas claras indicando signos de urgencia para regresar de inmediato (fiebre >=38.3 °C, vómito persistente, dolor intenso creciente, enrojecimiento o salida de pus/líquido por la herida, disnea o edema unilateral de pierna).",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 58 años en su sexto día posoperatorio de hemicolectomía derecha abierta presenta disnea súbita, FC 124 lpm, SatO2 88 % y edema asimétrico de pantorrilla izquierda con abdomen blando y herida limpia. ¿Qué complicación de las 5 W es prioritaria y cuál es tu acción inicial?",
                            "respuesta": "Sospecha alta de tromboembolia pulmonar aguda (Walk) secundaria a TVP. Coloca oxígeno suplementario, monitoriza hemodinamia, solicita angio-TC pulmonar (y/o Doppler venoso) y coordina inicio inmediato de anticoagulación terapéutica tras confirmar ausencia de sangrado quirúrgico activo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Las 5 W de la fiebre posoperatoria y primeras acciones del R1",
                    "columnas": ["Regla (W)", "Temporalidad típica", "Causa principal", "Estudio / Manejo inicial"],
                    "filas": [
                        ["Wind (Viento)", "Días 0–2", "Atelectasia (neumonía si >día 3)", "Espirometría incentiva, analgesia, deambular"],
                        ["Water (Agua)", "Días 3–5", "ITU asociada a sonda vesical", "Retirar/cambiar Foley, EGO + urocultivo"],
                        ["Wound (Herida)", "Días 4–7", "ISQ superficial/profunda · Dehiscencia", "Abrir piel si pus; TC si profunda; urgencia si eviscera"],
                        ["Walk (Caminar)", "Días 5–7+ (hasta 90 d)", "TVP / TEP", "Doppler venoso / angio-TC pulmonar + anticoagular"],
                        ["Wonder (Fármacos/Otros)", "Cualquier día", "Fármacos, flebitis, fuga/absceso", "Revisar vías y fármacos; TC ante sepsis abdominal"],
                    ],
                },
                "banderas_rojas": [
                    "Salida súbita de abundante líquido serosanguinolento asalmonado ('agua de lavar carne') por una herida abdominal: anuncia dehiscencia fascial aguda.",
                    "Intentar reintroducir asas intestinales evisceradas a la fuerza en la cama o cubrirlas con gasas secas en lugar de compresas estériles con salina tibia.",
                    "Indicar antibióticos empíricos para fiebre leve en las primeras 24 horas o abrir sin criterio una herida sana sin examinar primero al paciente.",
                    "Atribuir un íleo persistente o recurrente únicamente a 'normalidad posoperatoria' sin descartar fuga anastomótica, absceso intraabdominal o hipokalemia.",
                    "Desestimar taquicardia sostenida >100 lpm o disnea súbita en posoperatorio tardío como ansiedad sin descartar TEP ni hemorragia/fuga oculta.",
                ],
                "perlas": [
                    "La atelectasia del día 1–2 se trata con analgesia, espirometría incentiva y deambulación temprana, jamás con antibióticos de rutina.",
                    "Descarta siempre retención urinaria aguda mediante ultrasonido vesical ante agitación, taquicardia o hipertensión inexplicable en las primeras horas posoperatorias.",
                    "El íleo posoperatorio fisiológico resuelve primero en intestino delgado (24 h), luego estómago (24–48 h) y por último colon (48–72 h); si dura más o reaparece, busca foco.",
                    "El líquido asalmonado abundante por la incisión es el signo clásico de dehiscencia fascial y requiere valoración quirúrgica inmediata.",
                    "Una proteína C reactiva que no desciende o asciende entre los días 3 y 5 tras anastomosis intestinal obliga a descartar fuga anastomótica antes de dar de alta.",
                ],
            },
            "guion": {
                "entrada": "La cirugía termina en el quirófano, pero el resultado final se gana o se pierde durante la primera semana en piso. En este tema dominarás las 5 W de la fiebre posoperatoria, la fisiopatología de la atelectasia, el íleo, la retención urinaria aguda y la detección urgente de la dehiscencia fascial.",
                "puentes": [
                    "Ordenemos el pensamiento diagnóstico con las 5 W: qué buscar según el día posoperatorio y por qué la exploración física siempre precede a los estudios.",
                    "Empecemos por Wind: cómo distinguir una atelectasia basal común de una neumonía y tratarla sin antibióticos innecesarios.",
                    "Pasemos al abdomen: la secuencia normal de recuperación del íleo, qué factores lo prolongan y cómo no confundirlo con fuga ni obstrucción mecánica.",
                    "Continuemos con Water: prevención y manejo rápido de la retención urinaria aguda e infección asociada a sonda Foley.",
                    "Revisemos la herida quirúrgica (Wound): drenaje oportuno de ISQ superficial y manejo de emergencia ante líquido asalmonado o evisceración.",
                    "Cerramos con Walk, Wonder drugs y criterios de alta segura: detectar TEP, revisar flebitis y fármacos, y vigilar signos antes de egresar.",
                ],
                "cierre": "Haz esta rutina en cada pase de visita matutino: revisa signos vitales y tendencia de FC, escucha pulmones, descubre completamente la herida, revisa drenajes y vías, y pregúntate qué necesita hoy el paciente para caminar y recuperarse sin dispositivos innecesarios. Ponlo a prueba en el caso clínico.",
            },
            "guias": [
                {"nombre": "Deerenberg EB et al. — Updated Guideline for Closure of Abdominal Wall Incisions (Dehiscence Prevention, EHS/AHS 2022)", "anio": 2022, "url": "https://doi.org/10.1093/bjs/znac302"},
                {"nombre": "Gustafsson UO et al. — ERAS Society Recommendations for Perioperative Care in Elective Colorectal Surgery", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30426190/"},
                {"nombre": "Anderson DR et al. — ASH 2019 Guidelines for Prevention of VTE in Surgical Hospitalized Patients", "anio": 2019, "url": "https://doi.org/10.1182/bloodadvances.2019000975"},
                {"nombre": "Prowle JR et al. — POQI Consensus Statement on Postoperative Acute Kidney Injury", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33752855/"},
            ],
            "tarjetas": [
                card("¿Qué significan las 5 W de la fiebre posoperatoria y sus días típicos de presentación?", "Wind (atelectasia/pulmón, días 0–2), Water (ITU, días 3–5), Wound (ISQ/dehiscencia, días 4–7), Walk (TVP/TEP, días 5–7+) y Wonder drugs/otros (fármacos, flebitis, fuga)."),
                card("¿Cuál es la causa más frecuente de febrícula en las primeras 24 a 48 horas tras cirugía abdominal bajo anestesia general?", "Atelectasia basal (y respuesta inflamatoria al trauma quirúrgico); se maneja con analgesia, espirometría incentiva y deambulación, no con antibióticos."),
                card("¿En qué orden y tiempo habitual se recupera el tránsito intestinal tras una laparotomía?", "Intestino delgado (24 h), estómago (24–48 h) y colon (48–72 h); más allá de 3–5 días se considera íleo posoperatorio prolongado."),
                card("¿Cuáles son los principales factores reversibles que prolongan el íleo posoperatorio?", "Opioides, sobrecarga de cristaloides con edema de asa, hipokalemia, hipomagnesemia e inmovilidad; siempre descartar foco séptico o fuga oculta."),
                card("¿Qué volumen vesical por ultrasonido confirma retención urinaria aguda y cuándo se deja sonda Foley?", "Retención si >300–400 mL sin lograr micción; dejar Foley 24–48 h si requiere segundo sondeo o el volumen inicial supera 500–800 mL."),
                card("¿Cuál es el tratamiento primario de una infección de sitio quirúrgico superficial (piel y tejido subcutáneo)?", "Retirar puntos cutáneos, abrir la herida y drenar completamente con curaciones; antibióticos solo si hay celulitis extensa o sepsis sistémica."),
                card("¿Qué hallazgo clínico típico en el apósito anuncia una dehiscencia fascial aguda?", "Salida súbita de abundante líquido serosanguinolento color asalmonado ('agua de lavar carne') entre los días 5 y 10 posoperatorios."),
                card("¿Cuál es la conducta inmediata en cama ante una evisceración aguda?", "Cubrir suavemente con compresas estériles humedecidas en salina tibia (jamás reintroducir a la fuerza ni usar gasas secas), ayuno, IV, antibióticos y quirófano urgente."),
                card("¿Qué diferencia clínicamente un íleo funcional de una obstrucción intestinal mecánica temprana?", "La obstrucción suele presentar dolor cólico en oleadas, ruidos metálicos iniciales y punto de transición en TC; el íleo es sordo y difuso con ruidos disminuidos."),
                card("¿Qué signo vital aislado es a menudo el primer indicador de fuga anastomótica o TEP posoperatoria?", "Taquicardia persistente inexplicada (>100 lpm), acompañada de febrícula, íleo recurrente o disnea súbita según la causa."),
                card("¿Cómo se interpreta una PCR persistentemente elevada o en ascenso entre los días 3 y 5 tras anastomosis colorrectal?", "Alerta de alta sospecha de complicación infecciosa o fuga anastomótica; obliga a vigilancia estrecha y tomografía contrastada antes del alta."),
                card("¿Qué dos medidas son más eficaces para prevenir infección urinaria asociada a sonda Foley en posoperatorio?", "Retirar la sonda en las primeras 24 horas siempre que no sea indispensable y mantener sistema colector cerrado y estéril."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 48 años en su primer día posoperatorio tras colecistectomía abierta presenta temperatura de 38.1 °C, FC 84 lpm, SatO2 93 % al aire ambiente y leve hipoventilación bibasal; su abdomen está blando y la herida limpia. ¿Cuál es la conducta más apropiada?",
                    [
                        "Iniciar meropenem + vancomicina IV empíricos de inmediato",
                        "Optimizar analgesia, indicar espirometría incentiva horaria, elevar cabecera y fomentar deambulación temprana",
                        "Abrir la herida quirúrgica en cama para descartar absceso",
                        "Solicitar angio-TC pulmonar y anticoagulación terapéutica inmediata",
                    ],
                    1,
                    "Es un cuadro típico de atelectasia posoperatoria temprana (Wind, días 0–2); el manejo es fisioterapia respiratoria, analgesia y deambulación sin antibióticos innecesarios.",
                ),
                preg(
                    "Un paciente en su quinto día tras colectomía abierta se despierta con el apósito empapado en líquido serosanguinolento abundante color 'agua de lavar carne' tras un acceso de tos. ¿Qué complicación debes sospechar como primera prioridad?",
                    [
                        "Reacción alérgica benigna al adhesivo del apósito",
                        "Dehiscencia fascial aguda (con alto riesgo de evisceración)",
                        "Retención urinaria aguda por opioides",
                        "Flebitis química de catéter periférico",
                    ],
                    1,
                    "La salida súbita de líquido asalmonado es el signo clásico centinela de dehiscencia fascial aguda entre los días 5 y 10 posoperatorios.",
                ),
                preg(
                    "Durante tu guardia observas un asa de intestino delgado protruyendo por la incisión media abierta de un paciente posoperado hace 6 días. ¿Cuál es tu acción inmediata en cama?",
                    [
                        "Reintroducir el asa firmemente con los dedos y suturar piel en cama",
                        "Cubrir suavemente con gasas estériles secas y dar dieta líquida",
                        "Cubrir suavemente con compresas estériles empapadas en solución salina tibia, mantener ayuno, vía IV, antibióticos y preparar traslado urgente a quirófano",
                        "Observar evolución 24 horas con analgésico oral",
                    ],
                    2,
                    "La evisceración es una urgencia quirúrgica; las asas se protegen húmedas y tibias sin forzar reintroducción en cama mientras se coordina reparación urgente en quirófano.",
                ),
                preg(
                    "Un varón de 64 años en su cuarto día tras resección anterior baja presenta distensión abdominal sin gases, K+ 2.8 mEq/L, balance positivo de +3.5 L y morfina IV horaria. Está afebril con abdomen timpánico pero blando. ¿Cuál es el manejo inicial más correcto?",
                    [
                        "Indicar laparotomía exploradora urgente sin corrección previa",
                        "Corregir hipokalemia/hipomagnesemia, reducir opioides a analgesia multimodal, frenar sobrecarga hídrica, promover deambulación y chicle, reservando SNG solo si vomita",
                        "Iniciar enema jabonoso bajo presión en la anastomosis reciente",
                        "Duplicar la dosis de morfina para relajar el intestino",
                    ],
                    1,
                    "Tiene múltiples desencadenantes reversibles de íleo posoperatorio (hipokalemia, sobrecarga hídrica, opioides); además se contraindican enemas cerca de una anastomosis colorrectal reciente.",
                ),
                preg(
                    "Un paciente de 55 años con catéter Foley desde hace 4 días tras cirugía mayor presenta fiebre de 38.6 °C y dolor suprapúbico; herida limpia y pulmones claros. ¿Qué acción diagnóstica y terapéutica es más acertada?",
                    [
                        "Mantener la sonda Foley 10 días más y no tomar cultivos",
                        "Obtener EGO y urocultivo idealmente tras retirar o cambiar la sonda vesical y dirigir antibioticoterapia",
                        "Cambiar exclusivamente el vendaje de la herida abdominal",
                        "Iniciar furosemida 40 mg IV sin estudiar la fiebre",
                    ],
                    1,
                    "Corresponde a 'Water' (ITU asociada a catéter); retirar o recambiar la sonda antes de cultivar evita falsos resultados por biopelícula y acelera la resolución.",
                ),
                preg(
                    "En el día 5 tras una apendicectomía por apendicitis perforada, el paciente está afebril pero presenta eritema, dolor local y salida de pus franco por un punto cutáneo sin datos de sepsis sistémica ni fascia abierta. ¿Cuál es el manejo esencial?",
                    [
                        "Dejar la piel cerrada y administrar solo paracetamol",
                        "Retirar puntos cutáneos para abrir y drenar el tejido subcutáneo infectado realizando curaciones diarias",
                        "Realizar gastrectomía urgente",
                        "Aplicar crema con corticoesteroide tópico sobre el pus",
                    ],
                    1,
                    "El pilar terapéutico de la ISQ superficial es el drenaje mecánico mediante apertura de la incisión cutánea; los antibióticos sistémicos se reservan para celulitis extensa o sepsis.",
                ),
                preg(
                    "Un paciente en el día 4 posoperatorio tras anastomosis intestinal desarrolla taquicardia sostenida de 116 lpm, febrícula de 37.9 °C y PCR ascendente de 90 a 240 mg/L. ¿Qué complicación grave obliga a descartar de inmediato?",
                    [
                        "Atelectasia leve autolimitada",
                        "Fuga anastomótica o absceso intraabdominal oculto",
                        "Omalgia por CO2 residual",
                        "Estreñimiento crónico benigno",
                    ],
                    1,
                    "Taquicardia inexplicable y elevación persistente de PCR en los días 3–5 son señales tempranas clásicas de fuga anastomótica o colección séptica.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos clínicos debe hacer sospechar principalmente tromboembolia pulmonar aguda (Walk) en el séptimo día posoperatorio?",
                    [
                        "Omalgia leve que mejora al caminar",
                        "Disnea súbita, taquicardia, dolor pleurítico e hipoxemia con o sin edema unilateral de pantorrilla",
                        "Ruidos intestinales presentes al día 3",
                        "Escozor leve sobre el esparadrapo de la herida",
                    ],
                    1,
                    "La aparición aguda de disnea, dolor pleurítico, hipoxemia y taquicardia en el posoperatorio obliga a descartar de inmediato TEP mediante angio-TC pulmonar.",
                ),
            ],
            "caso": {
                "titulo": "Complicación en el día 5 tras colectomía abierta",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante la guardia del día 5 te llaman para valorar a un hombre de 66 años operado de hemicolectomía izquierda abierta por cáncer. Reporta que tras un acceso fuerte de tos sintió un 'chasquido' en el abdomen; al descubrir el apósito observas abundante líquido serosanguinolento color asalmonado ('agua de lavar carne') empapando la gasa. FC 108 lpm, TA 122/76 mmHg, Temp 37.8 °C. ¿Cuál es tu impresión inmediata?",
                        "opciones": [
                            {
                                "t": "Dehiscencia fascial aguda inminente: mantener ayuno, hidratación IV, retirar curación suavemente para inspeccionar sin manipular agresivamente, avisar de inmediato al cirujano titular y preparar quirófano",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Diagnóstico clínico clave: el líquido asalmonado abundante tras esfuerzo es el signo clásico de dehiscencia fascial aguda.",
                            },
                            {
                                "t": "Colocar un apósito grueso compresivo nuevo encima y revalorar hasta el pase de visita de la mañana",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: ignorar el líquido asalmonado puede terminar en evisceración aguda en la cama durante la madrugada.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Mientras esperas respuesta del quirófano, el paciente vuelve a toser y 4 cm de herida cutánea se abren dejando visible un segmento de intestino delgado sano y brillante. ¿Qué medida de emergencia aplicas en cama en ese instante?",
                        "opciones": [
                            {
                                "t": "Cubrir las asas con compresas estériles ampliamente empapadas en solución salina tibia, evitar reintroducción forzada, colocar contención suave, asegurar analgesia/antibiótico IV y trasladar urgente a quirófano",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo exacto de emergencia: protege la serosa intestinal contra desecación y necrosis evitando perforación por maniobras bruscas en cama.",
                            },
                            {
                                "t": "Empujar firmemente las asas adentro con una pinza Kelly y colocar tres puntos de nylon en la cama",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error catastrófico: reintroducir y cerrar a ciegas en cama conlleva riesgo de perforación, estrangulamiento y sepsis profunda.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "En el quirófano, tras lavar y descartar fuga anastomótica o absceso profundo, se confirma que la dehiscencia fue por rotura de un nudo previo en un tramo con bordes fasciales sanos. ¿Qué principios guiarán el manejo definitivo y la prevención posterior?",
                        "opciones": [
                            {
                                "t": "Cierre fascial seguro con monofilamento lentamente absorbible (small bites 4:1 o reforzado según calidad de tejido), control de tos/dolor multimodal, nutrición temprana y tromboprofilaxis",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente integración técnica y preventiva para evitar recurrencia y proteger el resto de la recuperación.",
                            },
                            {
                                "t": "Dejar la herida completamente abierta sin protección ni soporte y suspender la tromboprofilaxis indefinidamente",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: ante bordes sanos sin infección grave se cierra (o se protege temporalmente con presión negativa), sin abandonar prevención de ETV.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La reoperación resuelve la dehiscencia sin daño visceral, el paciente mantiene vigilancia estrecha con analgesia multimodal y espirometría incentiva, y evoluciona favorablemente hacia el alta. Dominaste el manejo posoperatorio y las complicaciones tempranas.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(2, build_lessons(), anio="R1")
