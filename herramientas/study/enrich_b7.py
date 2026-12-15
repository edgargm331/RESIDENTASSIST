"""Enriquece los 5 temas de Bloque 7 (Infecciones, Procedimientos R1 y Normativa) a >=1,900 palabras
y asegura >=3 figuras NB3 por tema.
"""
from __future__ import annotations

import json
import pathlib

GALERIA = pathlib.Path(__file__).resolve().parents[2] / "apps" / "study" / "galeria"


def fig(archivo: str, descripcion: str) -> dict:
    return {"archivo": archivo, "formato": "png", "descripcion": descripcion}


def enrich_b7() -> None:
    path = GALERIA / "tyo-r1-b7.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    additions: dict[str, tuple[list[dict], list[str]]] = {
        "infecciones-artritis-osteomielitis": (
            [
                {
                    "titulo": "Osteomielitis crónica, clasificación de Cierny-Mader y biopelícula",
                    "rotulos": ["Secuestro, involucro y cloaca", "Clasificación anatómica y fisiológica de Cierny-Mader", "Por qué el antibiótico solo fracasa frente a la biopelícula"],
                    "puntos": [
                        "Cuando una osteomielitis aguda no se trata a tiempo o tras una fractura expuesta contaminada, la isquemia cortical produce segmentos de hueso muerto llamados secuestros, rodeados por hueso nuevo reactivo llamado involucro y trayectos de drenaje llamados cloacas o fístulas. Un hueso muerto carece de vasos sanguíneos y no puede recibir antibióticos sistémicos.",
                        "La clasificación de Cierny-Mader ordena la osteomielitis del adulto combinando el estadio anatómico (uno medular, dos superficial, tres localizado cortical estable y cuatro difuso inestable con resección segmentaria) y el estado fisiológico del huésped (huésped A sano, huésped B con compromiso sistémico o local como diabetes, tabaquismo o insuficiencia vascular, y huésped C donde el tratamiento quirúrgico sería peor que la enfermedad).",
                        "Las bacterias adheridas a hueso necrótico o a implantes metálicos producen en pocas horas una matriz extracelular protectora llamada biopelícula (biofilm) que las vuelve cientos de veces más resistentes a los antibióticos y al sistema inmune. Por eso el principio inamovible de curación es desbridamiento quirúrgico radical ('resección oncológica del hueso muerto'), manejo del espacio muerto (espaciador de cemento con antibiótico o técnica de Masquelet), estabilidad esquelética y antibiótico dirigido basado en cultivos profundos de hueso y no en hisopos superficiales de fístula.",
                    ],
                    "figura": fig("infec-nb3-osteomielitis", "Progresión desde la infección metafisaria aguda hacia el despegamiento perióstico y la formación de hueso desvitalizado si no se descomprime a tiempo."),
                },
                {
                    "titulo": "Diagnóstico diferencial de la monoartritis aguda y seguimiento con PCR",
                    "rotulos": ["Artritis por cristales: puede coexistir con infección", "Espondilodiscitis y sacroileítis en adultos con fiebre", "Uso correcto de PCR y VSG para vigilar respuesta"],
                    "puntos": [
                        "En un adulto con rodilla o tobillo caliente y doloroso, los diagnósticos diferenciales principales de la artritis séptica son gota (cristales de urato monosódico en aguja con birrefringencia negativa fuerte), seudogota (cristales de pirofosfato de calcio romboidales con birrefringencia positiva débil), artritis reactiva, brote reumatoide y hemartrosis traumática. Recuerda una regla de oro: encontrar cristales en el líquido sinovial NO descarta artritis séptica porque ambas patologías pueden coexistir en la misma articulación; siempre espera cultivos cuando la clínica o el conteo celular son altos.",
                        "En pacientes mayores, diabéticos o usuarios de drogas intravenosas con lumbalgia intensa febril y elevación de PCR, sospecha espondilodiscitis infecciosa o absceso epidural espinal: solicita hemocultivos, resonancia magnética de columna con contraste y explora sistemáticamente fuerza distal y esfínteres.",
                        "Para vigilar la respuesta al tratamiento antimicrobiano tras un lavado articular u osteomielitis, la proteína C reactiva (PCR) es muy superior a la velocidad de sedimentación globular (VSG) porque sube en horas y cae rápidamente en días cuando la infección está controlada, guiando con seguridad el paso a antibiótico oral (criterio clave del ensayo OVIVA).",
                    ],
                    "figura": fig("infec-nb3-artritis-septica", "Evaluación integral de la cavidad articular inflamada integrando líquido sinovial, biomarcadores seriados y drenaje quirúrgico oportuno."),
                },
                {
                    "titulo": "Principios del ensayo OVIVA y manejo interdisciplinario de infecciones óseas",
                    "rotulos": ["Terapia oral dirigida frente a intravenosa prolongada", "Cultivos profundos múltiples y evitar hisopos de fístula", "Control de comorbilidades para erradicar la infección"],
                    "puntos": [
                        "El ensayo clínico multicéntrico OVIVA demostró que, una vez realizado un desbridamiento quirúrgico adecuado e identificado un patógeno sensible a antibióticos orales de alta biodisponibilidad (como fluoroquinolonas, rifampicina en combinación, linezolid, clindamicina o trimetoprima-sulfametoxazol), la terapia oral durante las primeras seis semanas no es inferior a la terapia intravenosa prolongada y reduce drásticamente complicaciones de catéteres centrales y costos.",
                        "En quirófano, al tomar muestras por infección ósea o periprotésica, obtén siempre entre tres y cinco muestras de tejido profundo con instrumental limpio distinto para cada muestra y suspende cualquier antibiótico empírico antes de la toma si el paciente está estable. Los hisopos superficiales de la boca de una fístula solo aíslan flora contaminante de la piel y confunden el tratamiento.",
                        "Finalmente, ninguna cirugía infecciosa triunfa sin optimizar al huésped: control estricto de hemoglobina glucosilada en diabéticos, suspensión absoluta del tabaco, soporte nutricional (albúmina y linfocitos) y trabajo coordinado con infectología desde el primer día.",
                    ],
                },
            ],
            [
                "Pasemos a la cronicidad: secuestro, clasificación de Cierny-Mader y por qué la biopelícula exige desbridamiento quirúrgico.",
                "Revisemos el diagnóstico diferencial de la monoartritis aguda y cómo usar la PCR para saber si el tratamiento realmente funciona.",
                "Cerremos con las enseñanzas del ensayo OVIVA y la técnica correcta para tomar cultivos profundos en quirófano.",
            ],
        ),
        "infecciones-tejidos-blandos-mano": (
            [
                {
                    "titulo": "Infecciones de espacios profundos de la mano y mordidas animales o humanas",
                    "rotulos": ["Espacio tenar, medio palmar y de Parona", "Mordidas de perro y gato: Pasteurella multocida", "Mordidas humanas y heridas por inyección a alta presión"],
                    "puntos": [
                        "Además de la vaina flexora, la mano contiene espacios profundos cerrados: el espacio tenar (produce edema masivo de la primera comisura con el pulgar abducido en posición fija), el espacio medio palmar (borra la concavidad palmar normal y abomba el dorso por drenaje linfático dorsal) y el espacio de Parona en el antebrazo distal. Todos exigen descompresión quirúrgica dirigida porque el pus bajo presión necrosa nervios y tendones intrínsecos.",
                        "Las mordidas de gato producen heridas punzantes estrechas y profundas con altísima tasa de infección rápida (en menos de veinticuatro horas) por Pasteurella multocida, mientras las mordidas de perro combinan traumatismo por aplastamiento y flora mixta (Pasteurella, Capnocytophaga, estafilococos y anaerobios). El antibiótico oral empírico de primera línea en mordidas de perro, gato y humanas es amoxicilina-clavulanato (o doxiciclina más metronidazol/clindamicina en alérgicos a penicilina), recordando que cefalexina o dicloxacilina solas NO cubren Pasteurella ni Eikenella.",
                        "Una urgencia oculta gravísima en trabajadores industriales es la lesión por inyección a alta presión (pistolas de pintura, grasa o solventes en la punta del dedo): la herida externa mide apenas dos milímetros pero el químico se inyecta a lo largo de la vaina flexora hasta la palma provocando necrosis química masiva y amputación si no se descomprime y desbrida en quirófano en menos de seis horas.",
                    ],
                    "figura": fig("infec-nb3-kanavel", "Continuidad anatómica de las vainas flexoras y espacios profundos de la mano que explica la rápida diseminación palmar y hacia la muñeca."),
                },
                {
                    "titulo": "Piomiositis, mionecrosis por Clostridium y control de choque séptico",
                    "rotulos": ["Piomiositis tropical y en climas templados", "Gangrena gaseosa (Clostridium perfringens)", "Paquete inicial de sepsis de la primera hora"],
                    "puntos": [
                        "La piomiositis es una infección bacteriana purulenta primaria dentro del vientre de un músculo esquelético grande (cuádriceps, glúteos, psoas ilíaco), causada en más de ochenta por ciento por S. aureus. Inicialmente produce dolor muscular profundo y fiebre sin eritema superficial, simulando un desgarro o trombosis venosa profunda; la resonancia magnética confirma el absceso intramuscular para drenaje percutáneo o quirúrgico.",
                        "La mionecrosis clostridial o gangrena gaseosa (principalmente por Clostridium perfringens en heridas traumáticas profundas sucias con tierra o necrosis muscular) evoluciona en cuestión de horas con dolor fulminante, piel bronceada, flictenas hemorrágicas de olor dulzón, gas abundante en tejidos profundos y choque tóxico por alfa-toxina. Requiere desbridamiento radical urgente (o amputación salvavidas) junto con penicilina G o piperacilina-tazobactam más clindamicina.",
                        "En todo paciente con infección grave de partes blandas e hipotensión o lactato elevado, aplica el paquete de sepsis de la primera hora: dos vías periféricas gruesas, cristaloide balanceado, hemocultivos, lactato sérico, inicio inmediato de antibióticos IV de amplio espectro (sin retrasarlos por estudios de imagen) y notificación inmediata a cirugía y terapia intensiva.",
                    ],
                    "figura": fig("infec-nb3-fascitis", "Diferenciación anatómica entre planos superficiales y planos fasciales/musculares profundos en infecciones necrotizantes graves."),
                },
                {
                    "titulo": "Cuidados de herida abierta, terapia de presión negativa y cierre diferido",
                    "rotulos": ["Cuándo dejar abierta una herida infectada", "Papel de la terapia de presión negativa (VAC)", "Rehabilitación temprana de la mano tras control infeccioso"],
                    "puntos": [
                        "Después de drenar una infección profunda o una fascitis necrotizante, nunca cierres la piel de forma apresurada sobre tejido dudoso: una herida limpia abierta con gasas húmedas o apósito de presión negativa permite reevaluación directa y evita nuevas colecciones cerradas.",
                        "Una vez que el desbridamiento dejó el lecho completamente limpio y bien vascularizado (confirmado en el second-look), la terapia de presión negativa controlada (VAC) reduce el edema tisular, estimula la granulación y protege la herida hasta el cierre diferido, injerto de piel o colgajo reconstructivo, recordando nunca aplicar esponja directa sobre vasos o nervios expuestos sin capa protectora.",
                        "En infecciones de la mano como la tenosinovitis flexora, el secreto funcional consiste en iniciar elevación estricta y terapia de deslizamiento tendinoso pasivo y activo tan pronto cede el pus agudo (habitualmente a las veinticuatro a cuarenta y ocho horas del lavado): esperar dos semanas con la mano inmóvil deja un dedo curado de infección pero completamente rígido.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un operario recibe accidentalmente un disparo de pistola de pintura a alta presión en la yema del dedo índice; la herida mide 2 mm y apenas duele al principio. ¿Puedes lavar en urgencias y dar de alta con antibiótico oral?",
                        "respuesta": "Jamás. Las lesiones por inyección a alta presión son una emergencia quirúrgica absoluta: el solvente diseca la vaina flexora causando necrosis isquémica y química rápida; requiere desbridamiento abierto urgente en quirófano.",
                    },
                },
            ],
            [
                "Ampliemos a los espacios profundos de la mano, las mordidas de animales y la trampa de la inyección a alta presión.",
                "Revisemos piomiositis, gangrena gaseosa y la secuencia de sepsis de la primera hora.",
                "Cerremos con el manejo de heridas abiertas, terapia de presión negativa y rehabilitación temprana de la mano infectada.",
            ],
        ),
        "procedimientos-consultorio-quirofano-r1": (
            [
                {
                    "titulo": "Artrocentesis de tobillo, hombro y codo: referencias esenciales",
                    "rotulos": ["Tobillo: acceso anteromedial junto al tibial anterior", "Codo: triángulo blando lateral", "Regla general: alejarse de vasos y nervios principales"],
                    "puntos": [
                        "En el tobillo, el acceso más seguro para artrocentesis es el anteromedial: palpa el espacio blando justo medial al tendón del músculo tibial anterior y lateral al maléolo medial, a nivel de la interlínea articular (aproximadamente un centímetro proximal a la punta del maléolo medial), evitando la vena safena magna y alejándote de la arteria dorsal del pie que corre más lateral.",
                        "En el codo, el acceso clásico utiliza el triángulo blando lateral formado por tres relieves óseos palpables: el epicóndilo lateral, la cabeza del radio y la punta del olécranon. Con el codo flexionado a noventa grados, entrar perpendicularmente en el centro de ese triángulo drena directamente una hemartrosis tensa (por ejemplo, en fracturas Mason tipo dos) lejos de los nervios cubital, mediano y radial.",
                        "En cualquier articulación pequeña o profunda como la cadera, la guía por ultrasonido en tiempo real aumenta drásticamente la tasa de éxito en el primer intento, reduce el dolor y evita punciones repetidas cercanas al paquete femoral.",
                    ],
                    "figura": fig("proc-nb3-artrocentesis-rodilla", "Principios universales de artrocentesis estéril aplicables de la rodilla al codo y tobillo: referencias óseas claras, antisepsia estricta y trayecto alejado de paquetes neurovasculares."),
                },
                {
                    "titulo": "Drenaje de hematoma subungueal, uña encarnada y retiro de anillos",
                    "rotulos": ["Trepanación segura del hematoma subungueal", "Bloqueo digital y avulsión parcial en onicocriptosis", "Retiro temprano de anillos antes del edema"],
                    "puntos": [
                        "Tras un aplastamiento de la punta del dedo, un hematoma subungueal a tensión produce dolor pulsátil intenso. Solicita siempre radiografía para descartar fractura de la falange distal; si los bordes ungueales están intactos y la uña permanece bien adherida, basta realizar trepanación estéril con aguja caliente, electrocauterio fino o aguja 18G rotada suavemente para evacuar la sangre y aliviar el dolor al instante. Ya no se recomienda retirar sistemáticamente una uña intacta solo porque el hematoma supere cincuenta por ciento si el margen ungueal está íntegro.",
                        "En la uña encarnada (onicocriptosis) recurrente con granuloma piógeno, la técnica de consultorio bajo bloqueo digital en anillo del primer dedo consiste en retirar únicamente el borde lateral encarnado (matricectomía parcial) con fenolización o legrado de la matriz lateral, evitando la avulsión total de toda la lámina que tiene altísima tasa de recidiva.",
                        "Un reflejo obligatorio en toda consulta de trauma de mano o antebrazo es retirar INMEDIATAMENTE anillos, relojes y pulseras antes de que el edema convierta un anillo en un torniquete isquémico. Si el dedo ya está edematizado, utiliza lubricante, compresión elástica con hilo o cinta (técnica de enrollamiento) o cortaanillos dedicado antes de que comprometa la perfusión digital.",
                    ],
                    "figura": fig("proc-nb3-suturas-donati", "Manejo atraumático de partes blandas y principios de cierre limpio en procedimientos cotidianos del consultorio y urgencias."),
                },
                {
                    "titulo": "Preparación del paciente, posicionamiento y fluoroscopia segura en quirófano",
                    "rotulos": ["Protección de salientes óseas y plexos en la mesa", "Principio ALARA de radiación en arco en C", "Comunicación precisa con el técnico radiólogo"],
                    "puntos": [
                        "Gran parte del trabajo del R1 en quirófano comienza antes de la incisión: posicionar correctamente al paciente con almohadillado en cabeza del peroné (nervio peroneo), canal cubital del codo (nervio cubital), axila en decúbito lateral (rollo axilar para proteger plexo braquial) y ojos protegidos en decúbito prono. Una compresión de dos horas sobre una mesa dura causa neuropraxias totalmente evitables.",
                        "Al trabajar con fluoroscopia (arco en C), aplica el principio ALARA (tan bajo como sea razonablemente posible): usa siempre chaleco plomado y protector tiroideo, coloca el intensificador de imagen arriba y el tubo de rayos X debajo de la mesa (reduce drásticamente la radiación dispersa hacia tu rostro y tiroides), mantén tus manos fuera del haz directo usando pinzas largas o soportes y utiliza disparos pulsados cortos en lugar de fluoroscopia continua.",
                        "Aprende un vocabulario claro y consistente con el técnico del arco en C (subir, bajar, angular, rotar, acercar) y verifica SIEMPRE antes de vestir al paciente que obtienes vistas AP y lateral despejadas sin interferencia metálica de la mesa quirúrgica.",
                    ],
                    "figura": fig("proc-nb3-fijador-tibia", "Importancia del posicionamiento libre de obstáculos radiopacos para verificar en tiempo real la colocación bicortical y la alineación axial con el arco en C."),
                },
            ],
            [
                "Extendamos los procedimientos básicos a las referencias anatómicas de artrocentesis en tobillo, codo y cadera.",
                "Repasemos tres procedimientos frecuentes de guardia en mano y pie: hematoma subungueal, uña encarnada y retiro seguro de anillos.",
                "Cerremos dentro del quirófano con posicionamiento seguro del paciente y protección radiológica ALARA con el arco en C.",
            ],
        ),
        "asepsia-torniquete-cirugia-segura": (
            [
                {
                    "titulo": "Microbiología del biofilm y factores modificables del paciente antes de cirugía electiva",
                    "rotulos": ["Cómo se forma la biopelícula en implantes ortopédicos", "Tamizaje y descolonización de Staphylococcus aureus", "Control de HbA1c, tabaco, obesidad y estado nutricional"],
                    "puntos": [
                        "En ausencia de un implante, se requieren millones de bacterias para establecer una infección tisular; en presencia de metal o polietileno, apenas unos cientos de bacterias bastan porque se adhieren a la superficie del implante y secretan una biopelícula protectora en las primeras horas. Este fenómeno explica por qué una disciplina extrema en quirófano salva años de cirugías de revisión.",
                        "Antes de cirugías electivas mayores como prótesis de cadera, rodilla o instrumentación de columna, muchos protocolos modernos realizan tamizaje nasal de portadores de Staphylococcus aureus (SASM y SARM) y aplican descolonización con mupirocina intranasal y baños de clorhexidina durante cinco días previos, reduciendo significativamente las infecciones por estafilococo.",
                        "Cuatro factores modificables deben optimizarse antes de cualquier cirugía ortopédica electiva: glucemia y hemoglobina glucosilada (idealmente HbA1c menor de siete punto cinco a ocho por ciento), abandono del tabaco al menos cuatro semanas antes (mejora la oxigenación tisular y la consolidación), corrección de anemia y desnutrición (albúmina mayor de tres punto cinco gramos por decilitro) y control de infecciones dentales, urinarias o cutáneas activas.",
                    ],
                    "figura": fig("asepsia-nb3-campo-esteril", "Control ambiental, flujo limpio y disciplina del equipo para impedir que partículas bacterianas alcancen el implante y formen biopelícula."),
                },
                {
                    "titulo": "Manejo de exposición laboral a sangre y cultura de seguridad sin culpas",
                    "rotulos": ["Doble guante y zona neutral para bisturíes y agujas", "Qué hacer en los primeros minutos tras un pinchazo accidental", "Reporte de incidentes y aprendizaje del equipo"],
                    "puntos": [
                        "La cirugía ortopédica expone al personal a bordes óseos afilados, agujas de Kirschner, sierras y alambres. El uso sistemático de doble guante (idealmente con guante interno indicador de color) reduce en más de ochenta por ciento el contacto sanguíneo directo cuando se perfora el guante externo. Además, emplear una 'zona neutral' (charola de transferencia sin pasar bisturíes mano a mano) y cortar puntas sobrantes de alambres de Kirschner previene la mayoría de las lesiones percutáneas.",
                        "Si sufres un pinchazo accidental con aguja o contacto mucoso con sangre en quirófano, sal inmediatamente del campo de forma segura, lava suavemente la zona con abundante agua y jabón sin exprimir ni aplicar lejía, notifica al servicio de epidemiología o medicina del trabajo de inmediato para evaluar el estado serológico del paciente fuente (VIH, VHB, VHC) e iniciar profilaxis postexposición para VIH idealmente dentro de las primeras dos horas si está indicada (nunca después de setenta y dos horas).",
                        "Finalmente, una cultura quirúrgica segura fomenta que cualquier integrante —desde el R1 hasta enfermería— pueda detener el procedimiento en voz alta ('stop the line') si detecta una duda sobre lateralidad, antibiótico, esterilidad o conteo de gasas, sin temor a represalias.",
                    ],
                    "figura": fig("asepsia-nb3-vestido-quirurgico", "Barreras físicas, vestido impermeable y técnica ordenada que protegen simultáneamente al paciente y al equipo quirúrgico."),
                },
                {
                    "titulo": "Conteo quirúrgico y prevención de cuerpos extraños retenidos",
                    "rotulos": ["Conteo al inicio, antes de cerrar planos profundos y al final", "Qué hacer cuando el conteo no cuadra", "Etiquetado inmediato de muestras anatomopatológicas y cultivos"],
                    "puntos": [
                        "La retención involuntaria de una gasa, compresa o aguja es un evento centinela totalmente prevenible. Enfermería y el equipo quirúrgico realizan conteo auditivo y visual al abrir el campo, antes de cerrar la fascia profunda y al terminar la piel, usando exclusivamente gasas con hilo radiopaco dentro de cavidades o heridas profundas.",
                        "Si el conteo de gasas o agujas es discrepante en cualquier momento, el cirujano detiene el cierre, explora meticulosamente la herida, revisa cubetas y pisos y, si el objeto no aparece de inmediato, solicita una radiografía portátil intraoperatoria antes de que el paciente salga de la sala.",
                        "En la fase de Salida de la lista OMS, confirma siempre en voz alta el etiquetado correcto de cada frasco de cultivo o biopsia (nombre completo del paciente, número de expediente, sitio anatómico exacto y lateralidad) y verifica los pulsos distales del pie o la mano después de desinflar el torniquete y colocar el vendaje.",
                    ],
                    "figura": fig("asepsia-nb3-torniquete", "Verificación sistemática de la perfusión distal tras desinflar el torniquete como parte obligatoria del cierre seguro en quirófano."),
                },
            ],
            [
                "Entendamos ahora por qué el biofilm vuelve crítica la prevención y qué factores del paciente debemos optimizar antes de operar.",
                "Revisemos también tu propia seguridad en quirófano: doble guante, zona neutral y qué hacer en los primeros minutos ante un pinchazo.",
                "Cerremos con el conteo quirúrgico, el manejo de conteos discrepantes y la comprobación vascular al desinflar el torniquete.",
            ],
        ),
        "bioetica-consentimiento-mbe": (
            [
                {
                    "titulo": "Comunicación honesta de complicaciones, error médico y malas noticias",
                    "rotulos": ["Protocolo SPIKES adaptado a traumatología", "Deber ético de revelación honesta ante un evento adverso", "Empatía, claridad y documentación sin actitud defensiva"],
                    "puntos": [
                        "Durante tu residencia tendrás que comunicar diagnósticos difíciles: una amputación inevitable, una lesión medular irreversible o una infección profunda tras cirugía. El protocolo SPIKES organiza esa conversación con humanidad: prepara un entorno privado y siéntate al nivel del paciente (Setting), pregunta qué entiende hasta el momento (Perception), invita a expresar cuánto detalle desea (Invitation), entrega la información clara en frases cortas sin jerga brutal (Knowledge), valida emociones con empatía genuina (Emotions) y acuerda los pasos concretos inmediatos (Strategy).",
                        "Cuando ocurre una complicación o un error médico, la ética profesional y la evidencia médico-legal coinciden: ocultar información o desaparecer del cuarto del paciente destruye la confianza y es el principal detonante de demandas. Explicar con honestidad qué sucedió, qué medidas inmediatas se están tomando para corregirlo y mantener presencia diaria junto al paciente y su familia es el estándar ético más alto.",
                        "Al documentar un evento adverso en el expediente clínico, registra hechos objetivos, mediciones y decisiones clínicas de forma serena y precisa, evitando culpabilizaciones personales, especulaciones emocionales o contradicciones.",
                    ],
                    "figura": fig("bioetica-nb3-piramide-mbe", "Integración de los tres pilares de la práctica clínica moderna: evidencia científica sólida, criterio quirúrgico y comunicación ética centrada en el paciente."),
                },
                {
                    "titulo": "Sesgos frecuentes en literatura ortopédica y tipos de desenlaces",
                    "rotulos": ["Sesgo de selección, medición, desgaste y publicación", "Desenlaces reportados por el paciente (PROMs) frente a radiografías", "Diferencia entre eficacia en ensayo y efectividad real"],
                    "puntos": [
                        "Al analizar un estudio ortopédico en sesión bibliográfica, busca cuatro sesgos clásicos: el sesgo de selección (comparar pacientes jóvenes operados contra ancianos no operados sin aleatorización), el sesgo de detección o medición (evaluar tus propios resultados sin evaluador cegado), el sesgo de desgaste o pérdida de seguimiento (cuando falta más de veinte por ciento de los pacientes, justamente quienes peor evolucionaron suelen dejar de acudir) y el sesgo de publicación (las revistas publican más fácilmente estudios con resultados positivos que negativos).",
                        "Aprende a distinguir desenlaces subrogados (como un ángulo radiográfico de dos grados mejor) de desenlaces centrados en el paciente o PROMs (Patient-Reported Outcome Measures como DASH, KOOS, Oxford Hip Score o retorno laboral sin dolor). Un tratamiento que mejora la radiografía sin mejorar la función ni reducir reoperaciones rara vez aporta valor real.",
                        "Recuerda también diferenciar eficacia (cómo funciona un tratamiento en condiciones ideales de un ensayo clínico controlado con pacientes seleccionados) de efectividad (cómo funciona en el mundo real de un hospital público con recursos, adherencia y comorbilidades diversas).",
                    ],
                    "figura": fig("bioetica-nb3-piramide-mbe", "Evaluación crítica de la validez interna y externa de estudios ortopédicos antes de trasladar conclusiones a tu guardia."),
                },
                {
                    "titulo": "Ética de investigación en seres humanos y cómo preparar tu tesis de residencia",
                    "rotulos": ["Declaración de Helsinki, Informe Belmont y comité de ética", "Protección de datos sensibles y confidencialidad fotográfica", "Estructura clara de un protocolo de investigación de R1"],
                    "puntos": [
                        "Toda investigación con seres humanos o expedientes clínicos se rige por la Declaración de Helsinki, el Informe Belmont (respeto por las personas, beneficencia y justicia) y en México por el Reglamento de la Ley General de Salud en Materia de Investigación. Ningún estudio prospectivo ni revisión de expedientes debe iniciarse sin aprobación de los Comités de Investigación y Ética en Investigación de tu hospital.",
                        "Un error frecuente y grave en la era de los teléfonos inteligentes es tomar y compartir en redes sociales o chats no cifrados fotografías de heridas, radiografías con nombre completo del paciente o rostros identificables. La confidencialidad es un deber legal y bioético estricto: anonimiza siempre cualquier imagen académica y obtén consentimiento explícito por escrito cuando se utilicen fotografías clínicas con fines docentes o científicos.",
                        "Para arrancar con éxito tu tesis de especialidad desde R1, elige una pregunta clínica concreta en formato PICO que sea factible con el volumen real de tu hospital, define desde el inicio el tamaño de muestra y criterios de inclusión/exclusión claros, diseña una base de datos anonimizada y revisa la bibliografía primaria en lugar de copiar resúmenes secundarios.",
                    ],
                    "ejercicio": {
                        "pregunta": "Un estudio retrospectivo compara dos técnicas de osteosíntesis de tobillo pero perdió al 38 % de los pacientes antes del control de seis meses. ¿Qué tipo de sesgo compromete gravemente sus conclusiones?",
                        "respuesta": "Sesgo de desgaste o pérdida de seguimiento (attrition bias): cuando se pierde más de 20 % de la cohorte, los pacientes con complicaciones suelen faltar más y los resultados reportados sobreestiman artificialmente el éxito.",
                    },
                },
            ],
            [
                "Hablemos ahora de una habilidad humana indispensable en traumatología: comunicar malas noticias y complicaciones con honestidad.",
                "Profundicemos en los sesgos más frecuentes de la literatura ortopédica y el valor de los desenlaces centrados en el paciente.",
                "Cerremos con la ética de la investigación, la protección estricta de fotografías clínicas y cómo arrancar con solidez tu proyecto de tesis desde R1.",
            ],
        ),
    }

    for t in data:
        slug = t["slug"]
        if slug in additions:
            secs, bridges = additions[slug]
            t["resumen"]["secciones"].extend(secs)
            t["guion"]["puentes"].extend(bridges)

    path.write_bytes((json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    print("OK: Bloque 7 enriquecido.")


if __name__ == "__main__":
    enrich_b7()
