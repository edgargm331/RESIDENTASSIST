"""Parche ENARM Assist v1.8 -> v1.9: amplía banco en borrador de 160 a 200 reactivos (+40, 14 casos, F/M/D 60/100/40)."""
import json
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

APP = Path(ROOT) / "apps" / "enarm"
DATA = APP / "data"

NUEVOS_CASOS = {
    "mi-alto-rendimiento.json": [
        {
            "id": "enarm_mi_c014",
            "troncal": "mi",
            "subtema": "Neumología · EPOC estable y exacerbación aguda",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "GOLD Global Strategy for COPD (2024/2025) · GPC IMSS diagnóstico y tratamiento de EPOC (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["gpc_nom", "urgencias"],
            "vineta": "Hombre de 67 años con antecedente de tabaquismo de 45 paquetes-año, disnea progresiva mMRC 2 y tos productiva crónica. Acude por aumento de disnea, mayor volumen y purulencia del esputo desde hace 48 horas. Espirometría previa posbroncodilatador: VEF1/CVF 0.58, VEF1 46 % del predicho. Saturación al aire ambiente 86 %, FR 26 rpm, sibilancias espiratorias bilaterales sin consolidación en radiografía.",
            "reactivos": [
                {
                    "id": "enarm_mi_c014_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Qué hallazgo espirométrico posbroncodilatador confirma el diagnóstico de enfermedad pulmonar obstructiva crónica (GOLD 2024/2025)?",
                    "opciones": [
                        "Relación VEF1/CVF posbroncodilatador < 0.70 persistente",
                        "VEF1 basal < 80 % que normaliza a > 0.75 tras salbutamol",
                        "Disminución aislada de capacidad vital forzada con relación VEF1/CVF > 0.85",
                        "Reversibilidad del VEF1 > 12 % y > 200 mL como criterio único excluyente"
                    ],
                    "correcta": 0,
                    "explicacion": "La guía GOLD define limitación crónica al flujo aéreo compatible con EPOC cuando la relación VEF1/CVF posbroncodilatador permanece < 0.70 en un contexto clínico y de exposición compatible.",
                    "descarte_distractores": [
                        "La normalización de la relación VEF1/CVF por encima de 0.70 tras broncodilatador orienta a asma, no a EPOC.",
                        "Una CVF reducida con relación VEF1/CVF normal/alta corresponde a patrón restrictivo.",
                        "La respuesta parcial a broncodilatador no descarta EPOC ni sustituye la relación VEF1/CVF < 0.70."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c014_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Durante esta exacerbación moderada-grave con esputo purulento e hipoxemia, ¿qué esquema sistémico está indicado además de broncodilatadores de acción corta y oxígeno titulado (SpO2 88–92 %)?",
                    "opciones": [
                        "Azitromicina profiláctica indefinida sin esteroide sistémico",
                        "Prednisona 40 mg VO al día durante 5 días más antibiótico dirigido (p. ej., amoxicilina-clavulanato o equivalente) por los 3 criterios cardinales de Anthonisen",
                        "Metilprednisolona en megadosis por 21 días y ventilación mecánica invasiva inmediata",
                        "Teofilina intravenosa en infusión como monoterapia"
                    ],
                    "correcta": 1,
                    "explicacion": "GOLD recomienda prednisona 40 mg/día durante 5 días en exacerbaciones de EPOC (no más de 5–7 días), junto con antibiótico por 5 días cuando concurren los 3 síntomas cardinales (aumento de disnea, volumen y purulencia del esputo) y oxigenoterapia controlada buscando SpO2 88–92 %.",
                    "descarte_distractores": [
                        "Omitir el corticoide sistémico y los broncodilatadores empeora la recuperación y aumenta recaídas.",
                        "Los cursos prolongados de 21 días de esteroide incrementan efectos adversos sin beneficio clínico frente a 5 días.",
                        "Las metilxantinas IV tienen estrecho margen terapéutico y no son terapia de primera línea en exacerbación."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c014_r3",
                    "enfoque": "prevencion",
                    "pregunta": "Una vez estabilizado en fase estable (respirando aire ambiente), ¿qué umbral gasométrico indica oxigenoterapia domiciliaria continua (≥ 15 h/día) para prolongar la supervivencia en EPOC?",
                    "opciones": [
                        "PaO2 de 64 mmHg sin poliglobulia ni cor pulmonale",
                        "SpO2 de 93 % en reposo únicamente durante ejercicio intenso",
                        "PaO2 ≤ 55 mmHg (o SaO2 ≤ 88 %), o bien PaO2 56–59 mmHg si existe cor pulmonale, hipertensión pulmonar o hematocrito > 55 %",
                        "PaCO2 > 45 mmHg aislada con PaO2 de 72 mmHg"
                    ],
                    "correcta": 2,
                    "explicacion": "La oxigenoterapia domiciliaria ≥ 15 horas/día reduce mortalidad en pacientes estables con hipoxemia crónica grave: PaO2 ≤ 55 mmHg (o SaO2 ≤ 88 %) confirmada en reposo, o PaO2 56–59 mmHg asociada a insuficiencia cardiaca derecha o policitemia.",
                    "descarte_distractores": [
                        "Una PaO2 de 64 mmHg sin datos de sobrecarga derecha no cumple criterios de oxígeno continuo.",
                        "La SpO2 de 93 % está por encima del umbral hipoxémico que ha demostrado beneficio en supervivencia.",
                        "La hipercapnia aislada sin hipoxemia grave orienta a valorar ventilación no invasiva, no oxígeno aislado."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c015",
            "troncal": "mi",
            "subtema": "Endocrinología · Hipertiroidismo (Graves) y tormenta tiroidea",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ATA Guidelines for Diagnosis and Management of Hyperthyroidism (2016) · GPC IMSS hipertiroidismo (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Mujer de 32 años con antecedente de bocio difuso, pérdida de 8 kg, palpitaciones y exoftalmos bilateral desde hace 6 meses, sin apego terapéutico. Ingresa a urgencias tras infección respiratoria con temperatura 39.8 °C, FC 156 lpm irregular (fibrilación auricular), TA 142/68 mmHg, agitación psicomotriz marcada y TSH < 0.01 mUI/L con T4 libre muy elevada.",
            "reactivos": [
                {
                    "id": "enarm_mi_c015_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por la combinación de fiebre alta, taquicardia > 140 lpm con fibrilación auricular y alteración del estado mental en una paciente hipertiroidea, ¿cuál es el diagnóstico sindromático inmediato?",
                    "opciones": [
                        "Hipotiroidismo subclínico descompensado",
                        "Tiroiditis subaguda indolora sin repercusión sistémica",
                        "Crisis tirotóxica (tormenta tiroidea, puntaje Burch-Wartofsky ≥ 45)",
                        "Feocromocitoma puro con TSH suprimida secundaria"
                    ],
                    "correcta": 2,
                    "explicacion": "La tormenta tiroidea es una emergencia endocrina potencialmente mortal caracterizada por descompensación multisistémica (hipertermia, taquicardia extrema/FA, delirio o agitación e insuficiencia cardiaca o disfunción GI/hepática), evaluada con la escala de Burch-Wartofsky (≥ 45 puntos alta probabilidad).",
                    "descarte_distractores": [
                        "La TSH suprimida con T4 libre muy elevada descarta hipotiroidismo.",
                        "La disfunción neurológica, fiebre de 39.8 °C y FA rápida exceden por mucho una tiroiditis indolora.",
                        "El cuadro con exoftalmos, bocio difuso y perfil tiroideo clásico corresponde a enfermedad de Graves descompensada."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c015_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la secuencia terapéutica correcta en tormenta tiroidea (ATA 2016)?",
                    "opciones": [
                        "Administrar solución yodada de Lugol primero y esperar 24 horas para iniciar antitiroideo",
                        "Suspender todo betabloqueador y administrar solo paracetamol y diazepam",
                        "Levotiroxina intravenosa en bolo más furosemida",
                        "Betabloqueador (propranolol), tionamida (propiltiouracilo o metimazol) e hidrocortisona IV de inicio, y administrar yodo (Lugol/yoduro) solo hasta 1 hora DESPUÉS de la tionamida"
                    ],
                    "correcta": 3,
                    "explicacion": "La secuencia crítica bloquea primero la respuesta adrenérgica (propranolol), la síntesis hormonal (propiltiouracilo —preferido en tormenta por frenar además conversión periférica T4→T3— o metimazol) y la inflamación/conversión periférica (hidrocortisona); el yodo (efecto Wolff-Chaikoff) debe esperarse ~1 h tras la tionamida para no servir de sustrato a más hormona.",
                    "descarte_distractores": [
                        "Dar yodo antes de bloquear la organificación con tionamida alimenta la síntesis de más hormona tiroidea (efecto Jod-Basedow).",
                        "Los betabloqueadores son clave para controlar respuesta adrenérgica y conversión T4→T3 (si no hay choque cardiogénico grave).",
                        "La levotiroxina está completamente contraindicada en tirotoxicosis."
                    ],
                    "dificultad": "dificil"
                },
                {
                    "id": "enarm_mi_c015_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "En una paciente con enfermedad de Graves sin tormenta tiroidea que se encuentra en el primer trimestre del embarazo, ¿qué antitiroideo se prefiere durante las primeras 16 semanas?",
                    "opciones": [
                        "Propiltiouracilo (PTU) en el primer trimestre por menor riesgo de embriopatía comparado con metimazol",
                        "Yodo radiactivo (I-131) en dosis ablativa",
                        "Metimazol en dosis altas continuas durante todo el primer trimestre sin valoración de cambio",
                        "Litio como monoterapia crónica en el primer trimestre"
                    ],
                    "correcta": 0,
                    "explicacion": "En embarazo, ATA recomienda propiltiouracilo durante el primer trimestre (menor asociación con aplasia cutis y atresia esofágica/coanal por metimazol) y valorar cambio a metimazol en el segundo trimestre por hepatotoxicidad del PTU. Fuera del 1T y sin tormenta, el metimazol es de elección.",
                    "descarte_distractores": [
                        "El yodo radiactivo I-131 está absolutamente contraindicado en el embarazo por destrucción tiroidea fetal.",
                        "El metimazol en organogénesis temprana se asocia a embriopatía específica.",
                        "El litio en el primer trimestre implica riesgo teratogénico (anomalía de Ebstein) y no es primera línea antitiroidea."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_mi_c016",
            "troncal": "mi",
            "subtema": "Infectología · Endocarditis infecciosa",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ESC Guidelines for the management of endocarditis (2023) · Duke-ISCVID Criteria (2023)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Hombre de 49 años con fiebre de 38.9 °C de 2 semanas de evolución, malestar general y antecedente de válvulas protésicas biológicas previas no documentadas negado; refiere uso reciente de drogas intravenosas. A la exploración presenta soplo holosistólico nuevo en foco tricuspídeo, nódulos eritematosos dolorosos en pulpejos digitales y petequias conjuntivales.",
            "reactivos": [
                {
                    "id": "enarm_mi_c016_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Antes de iniciar antibioticoterapia empírica en un paciente hemodinámicamente estable con sospecha de endocarditis infecciosa, ¿cuál es el paso diagnóstico prioritario?",
                    "opciones": [
                        "Iniciar ceftriaxona inmediatamente y tomar un solo hemocultivo 48 horas después",
                        "Obtener al menos 3 pares de hemocultivos (aerobio y anaerobio) de sitios de venopunción distintos antes del antibiótico y realizar ecocardiograma",
                        "Realizar biopsia de nódulo de Osler como prueba diagnóstica definitiva",
                        "Solicitar únicamente procalcitonina y dímero D"
                    ],
                    "correcta": 1,
                    "explicacion": "La toma de ≥ 3 sets de hemocultivos de venopunciones separadas antes de iniciar antimicrobianos maximiza la identificación microbiológica y sensibilidad dirigida (criterios mayores de Duke junto con el hallazgo ecocardiográfico de vegetación/absceso).",
                    "descarte_distractores": [
                        "Iniciar antibióticos antes de hemocultivar reduce drásticamente el rendimiento y genera endocarditis con cultivo negativo.",
                        "Los nódulos de Osler son fenómenos inmunológicos de apoyo clínico (criterio menor), no requieren biopsia como primer paso.",
                        "Los marcadores inflamatorios son inespecíficos y no confirman endocarditis ni identifican el germen."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c016_r2",
                    "enfoque": "diagnostico",
                    "pregunta": "En usuarios de drogas intravenosas con endocarditis de válvula tricúspide, ¿qué microorganismo es el agente etiológico más frecuente?",
                    "opciones": [
                        "Streptococcus bovis (gallolyticus)",
                        "Enterococcus faecium en válvulas nativas sanas",
                        "Staphylococcus aureus",
                        "Pseudomonas aeruginosa en > 80 % de los casos"
                    ],
                    "correcta": 2,
                    "explicacion": "Staphylococcus aureus es el agente predominante de endocarditis derecha (tricuspídea) asociada al uso de drogas intravenosas y se relaciona con embolismos sépticos pulmonares frecuentes.",
                    "descarte_distractores": [
                        "Streptococcus gallolyticus se asocia clásicamente a endocarditis izquierda en pacientes con neoplasia colorrectal.",
                        "Enterococcus suele afectar adultos mayores tras instrumentación urinaria o gastrointestinal.",
                        "Pseudomonas puede aparecer ocasionalmente, pero con frecuencia mucho menor que S. aureus."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c016_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál de las siguientes situaciones constituye indicación absoluta de cirugía valvular temprana en endocarditis infecciosa (ESC 2023)?",
                    "opciones": [
                        "Fiebre persistente en las primeras 24 horas tras iniciar vancomicina con paciente estable",
                        "Presencia aislada de manchas de Roth en fondo de ojo",
                        "Vegetación tricuspídea pequeña de 4 mm en paciente respondedor al tratamiento médico",
                        "Insuficiencia valvular aguda grave con insuficiencia cardiaca refractaria / edema agudo pulmonar, absceso perivalvular o infección fúngica/no controlada"
                    ],
                    "correcta": 3,
                    "explicacion": "Las tres indicaciones principales de cirugía temprana (emergente o urgente) son: falla cardiaca por disfunción valvular aguda, infección localmente incontrolada (absceso, fístula, pseudoaneurisma, endocarditis fúngica o bacteriemia persistente) y prevención de embolismos en vegetaciones grandes (> 10 mm) con eventos previos o alto riesgo.",
                    "descarte_distractores": [
                        "La defervescencia puede tardar varios días con antibiótico adecuado sin indicar fracaso terapéutico.",
                        "Las manchas de Roth son un fenómeno inmunológico que no indica cirugía por sí solo.",
                        "Las vegetaciones pequeñas del lado derecho con buena respuesta clínica suelen resolverse con terapia antimicrobiana."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c017",
            "troncal": "mi",
            "subtema": "Hematología · Anemia megaloblástica por deficiencia de vitamina B12",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "BSH Guideline for diagnosis and treatment of cobalamin and folate disorders (2014/act.) · GPC IMSS anemia megaloblástica (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Mujer de 58 años con antecedente de vitíligo e hipotiroidismo autoinmune. Consulta por fatiga progresiva, glositis dolorosa y parestesias simétricas en pies de 4 meses de evolución, acompañadas de marcha inestable. Exploración: pérdida de sensibilidad vibratoria y propioceptiva en miembros inferiores con signo de Romberg positivo. Biometría hemática: Hb 8.4 g/dL, VCM 114 fL, reticulocitos bajos; frotis con neutrófilos hipersegmentados.",
            "reactivos": [
                {
                    "id": "enarm_mi_c017_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Ante anemia macrocítica (VCM 114 fL), neutrófilos hipersegmentados y alteración de cordones posteriores (sensibilidad vibratoria/propiocepción), ¿qué deficiencia explica el cuadro completo?",
                    "opciones": [
                        "Deficiencia aislada de ácido fólico sin alteración de B12",
                        "Anemia por deficiencia de hierro incipiente",
                        "Talasemia beta menor",
                        "Deficiencia de vitamina B12 (cobalamina), compatible con anemia perniciosa autoinmune"
                    ],
                    "correcta": 3,
                    "explicacion": "Tanto el déficit de B12 como el de folato producen anemia megaloblástica (macrocitosis + neutrófilos hipersegmentados), pero SOLO la deficiencia de vitamina B12 causa degeneración combinada subaguda de la médula espinal (ataxia sensitiva, abolición de palestesia/propiocepción y signo de Romberg). El contexto de vitíligo e hipotiroidismo sugiere anemia perniciosa.",
                    "descarte_distractores": [
                        "La deficiencia aislada de ácido fólico produce megaloblastosis hematológica, pero NO provoca neuropatía ni desmielinización cordonal.",
                        "La ferropenia cursa típicamente con microcitosis e hipocromía (VCM bajo).",
                        "Las talasemias producen microcitosis marcada con recuento eritrocitario relativamente preservado."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c017_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "En casos limítrofes donde la vitamina B12 sérica está en límite bajo-normal, ¿qué metabolito se eleva de forma característica en déficit de B12 pero permanece normal en déficit aislado de folato?",
                    "opciones": [
                        "Ferritina sérica",
                        "Ácido metilmalónico sérico o urinario (elevado junto con homocisteína)",
                        "Ácido úrico sérico como único marcador diferencial",
                        "Haptoglobina elevada"
                    ],
                    "correcta": 1,
                    "explicacion": "La cobalamina es cofactor tanto de la metionina sintasa (su déficit eleva homocisteína) como de la metilmalonil-CoA mutasa (su déficit eleva ácido metilmalónico). En cambio, en déficit de ácido fólico sube la homocisteína pero el ácido metilmalónico permanece normal.",
                    "descarte_distractores": [
                        "La ferritina evalúa depósitos de hierro y reactantes de fase aguda, no metabolismo de cobalamina.",
                        "El ácido úrico puede aumentar por eritropoyesis ineficaz en ambos trastornos, sin distinguir B12 de folato.",
                        "En anemia megaloblástica hay hemólisis intramedular con consumo (disminución) de haptoglobina, no elevación."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c017_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Por qué es un error crítico administrar únicamente ácido fólico antes de corregir o descartar deficiencia de vitamina B12?",
                    "opciones": [
                        "Porque el ácido fólico provoca aplasia medular irreversible en 24 horas",
                        "Porque bloquea de inmediato la absorción intestinal de hierro",
                        "Porque puede corregir parcialmente la anemia hematológica y enmascarar el diagnóstico mientras empeora la degeneración neurológica",
                        "Porque induce crisis hemolítica intravascular fulminante"
                    ],
                    "correcta": 2,
                    "explicacion": "La suplementación con ácido fólico solo puede mejorar los parámetros hematológicos en un paciente con déficit de B12, retrasando el diagnóstico y permitiendo la progresión potencialmente irreversible del daño neurológico (cordones posteriores y haces corticoespinales). Por ello debe reponerse hidroxocobalamina/cianocobalamina parenteral o en dosis terapéuticas.",
                    "descarte_distractores": [
                        "El folato no causa aplasia medular.",
                        "El folato no bloquea la absorción de hierro en el duodeno.",
                        "No desencadena hemólisis aguda; al contrario, corrige transitoriamente la eritropoyesis ineficaz."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "pedi-alto-rendimiento.json": [
        {
            "id": "enarm_pedi_c012",
            "troncal": "pedi",
            "subtema": "Urgencias pediátricas · Crisis convulsivas febriles",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "AAP Clinical Practice Guideline: Febrile Seizures (2011, reafirmada) · GPC IMSS crisis convulsiva febril en pediatría (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Preescolar de 22 meses (12 kg) traído a urgencias tras presentar en casa una crisis tónico-clónica generalizada simétrica de 3 minutos de duración asociada a fiebre de 39.2 °C y rinofaringitis aguda de 24 horas. A su ingreso está alerta, reactivo, interactúa con su madre, sin rigidez de nuca ni déficit focal; esquema de vacunación completo para su edad y desarrollo psicomotor normal.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c012_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por su edad (6 a 60 meses), duración (< 15 min), carácter generalizado y ausencia de recurrencia en 24 horas, ¿cómo se clasifica el episodio?",
                    "opciones": [
                        "Crisis convulsiva febril simple",
                        "Estatus epiléptico febril",
                        "Crisis convulsiva febril compleja",
                        "Epilepsia genética confirmada"
                    ],
                    "correcta": 0,
                    "explicacion": "La crisis febril simple ocurre entre los 6 meses y 5 años, con fiebre en ausencia de infección del SNC ni alteración metabólica, es generalizada, dura menos de 15 minutos y no recurre dentro de las siguientes 24 horas.",
                    "descarte_distractores": [
                        "El estatus epiléptico implica crisis continua ≥ 5 minutos (o clásicamente ≥ 30 min en definiciones antiguas de estatus febril).",
                        "Sería compleja si fuera focal, durara ≥ 15 minutos o se repitiera en las mismas 24 horas.",
                        "Una única crisis febril simple no constituye epilepsia."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c012_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "En este paciente neurológicamente íntegro, con estado de alerta recuperado y vacunación completa (incluido Hib y neumococo), ¿qué estudios paraclínicos neurológicos recomienda de rutina la AAP?",
                    "opciones": [
                        "Tomografía simple de cráneo y electroencefalograma urgentes en todos los casos",
                        "Punción lumbar obligatoria en todo niño mayor de 18 meses con crisis febril simple",
                        "Resonancia magnética cerebral antes del alta",
                        "Ningún estudio de neuroimagen ni electroencefalograma de rutina; enfocarse en identificar la causa de la fiebre"
                    ],
                    "correcta": 3,
                    "explicacion": "La AAP señala que en crisis febriles simples con exploración neurológica normal y recuperación completa NO están indicados de rutina EEG, TC/RM ni laboratorios extensos; la punción lumbar se valora solo si hay signos meníngeos, en menores de 6–12 meses no inmunizados o tras tratamiento antibiótico previo.",
                    "descarte_distractores": [
                        "La TC y el EEG de rutina en crisis febril simple tienen rendimiento muy bajo y no predicen epilepsia ni recurrencia.",
                        "A los 22 meses con exploración normal y vacunas completas no está indicada la punción lumbar sistemática.",
                        "La RM no se requiere en una crisis febril simple típica."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c012_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Qué orientación basada en evidencia debe darse a los padres respecto a prevención medicamentosa de futuras crisis febriles?",
                    "opciones": [
                        "Iniciar ácido valproico diario por 2 años",
                        "Indicar fenobarbital continuo de mantenimiento",
                        "No se recomienda terapia anticonvulsivante continua ni antipiréticos como supuestos preventivos de recurrencia; educar en signos de alarma",
                        "Administrar diazepam cada 8 horas siempre que tenga febrícula ≥ 37.5 °C"
                    ],
                    "correcta": 2,
                    "explicacion": "Aunque los antipiréticos brindan confort sintomático, NO previenen la recurrencia de crisis febriles; tampoco se justifican anticonvulsivantes diarios (fenobarbital, valproato) en crisis febriles simples porque sus riesgos tóxicos superan el curso benigno.",
                    "descarte_distractores": [
                        "El ácido valproico conlleva riesgo de hepatotoxicidad grave en menores de 2 años y no está indicado.",
                        "El fenobarbital afecta cognición y conducta sin cambiar el pronóstico neurológico a largo plazo.",
                        "El diazepam programado ante cualquier febrícula causa sedación y enmascaramiento clínico innecesarios."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_pedi_c013",
            "troncal": "pedi",
            "subtema": "Neonatología · Síndrome de dificultad respiratoria neonatal (déficit de surfactante)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "European Consensus Guidelines on Management of RDS (2022) · GPC IMSS dificultad respiratoria del recién nacido (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Recién nacido pretérmino de 30 semanas de gestación (1,350 g) nacido por cesárea de urgencia sin esquema previo de maduración pulmonar fetal. A los 15 minutos de vida presenta quejido espiratorio audible, tiraje intercostal marcado, aleteo nasal y cianosis que mejora con oxígeno suplementario. Radiografía de tórax: bajo volumen pulmonar con patrón reticular fino en «vidrio despulido» y broncograma aéreo bilateral.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c013_r1",
                    "enfoque": "fisiopatologia",
                    "pregunta": "¿Cuál es la causa fisiopatológica primaria de este cuadro clínico-radiográfico?",
                    "opciones": [
                        "Déficit cuantitativo y cualitativo de surfactante pulmonar por inmadurez de neumocitos tipo II",
                        "Retraso en la reabsorción de líquido pulmonar fetal en recién nacido a término",
                        "Obstrucción de vía aérea por aspiración de meconio espeso",
                        "Fístula traqueoesofágica distal congénita"
                    ],
                    "correcta": 0,
                    "explicacion": "En el recién nacido prematuro (< 34 SDG, especialmente < 32 SDG), la insuficiencia de surfactante alveolar aumenta la tensión superficial y causa atelectasia progresiva (membrana hialina / SDR neonatal), dando el patrón radiográfico en vidrio despulido con broncograma aéreo.",
                    "descarte_distractores": [
                        "La taquipnea transitoria por líquido pulmonar ocurre típicamente en término/cercano a término con cisuritis e hiperinsuflación, no bajo volumen en vidrio despulido a 30 SDG.",
                        "La aspiración de meconio suele verse en postérmino/estrés hipóxico con atrapamiento aéreo e infiltrados gruesos irregulares.",
                        "La fístula traqueoesofágica produce sialorrea y sonda detenida en esófago, no patrón difuso de vidrio despulido."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c013_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es el manejo respiratorio y específico inicial de elección en sala de parto/UCIN para este prematuro con respiración espontánea?",
                    "opciones": [
                        "Oxígeno al 100 % en cámara cefálica sin presión positiva",
                        "Inicio temprano de CPAP nasal (presión positiva continua) más administración de surfactante exógeno intratraqueal si requiere FiO2 > 0.30",
                        "Furosemida intravenosa para secar el intersticio pulmonar como medida principal",
                        "Ventilación con FiO2 fija de 1.0 sin medir saturación objetivo"
                    ],
                    "correcta": 1,
                    "explicacion": "Las guías europeas de SDR recomiendan estabilizar de entrada con CPAP nasal en todo prematuro con esfuerzo espontáneo para evitar barotrauma/intubación innecesaria, administrando surfactante exógeno precoz de rescate si empeora o requiere FiO2 > 0.30 en CPAP ≥ 6 cmH2O (y titulando SpO2 entre 90–94 %).",
                    "descarte_distractores": [
                        "El oxígeno libre sin presión positiva no mantiene reclutados los alvéolos colapsados por falta de surfactante.",
                        "Los diuréticos no corrigen el déficit de surfactante y pueden causar hipovolemia.",
                        "La hiperoxia sin meta de SpO2 aumenta el riesgo de retinopatía del prematuro y displasia broncopulmonar."
                    ],
                    "dificultad": "dificil"
                },
                {
                    "id": "enarm_pedi_c013_r3",
                    "enfoque": "prevencion",
                    "pregunta": "¿Qué intervención prenatal en madres con amenaza de parto pretérmino entre 24 y 34 semanas reduce significativamente la incidencia y mortalidad de este síndrome?",
                    "opciones": [
                        "Dosis única materna de ambroxol oral",
                        "Sulfato de magnesio como único inductor de surfactante",
                        "Esquema de corticosteroides antenatales (betametasona o dexametasona)",
                        "Administración materna de vitamina K al ingreso"
                    ],
                    "correcta": 2,
                    "explicacion": "La administración materna de betametasona (12 mg IM c/24 h × 2 dosis) o dexametasona (6 mg IM c/12 h × 4 dosis) acelera la maduración de neumocitos tipo II, producción de surfactante y reduce SDR, hemorragia intraventricular y mortalidad neonatal.",
                    "descarte_distractores": [
                        "El ambroxol prenatal no sustituye a los corticoides antenatales en evidencia ni guías.",
                        "El sulfato de magnesio protege contra parálisis cerebral (< 32 SDG), pero no induce síntesis de surfactante.",
                        "La vitamina K previene enfermedad hemorrágica del recién nacido, no madura el pulmón fetal."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_pedi_c014",
            "troncal": "pedi",
            "subtema": "Gastroenterología pediátrica · Estenosis hipertrófica del píloro",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "GPC SS/IMSS Estenosis hipertrófica congénita del píloro (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Lactante masculino de 4 semanas de vida, primogénito, alimentado con fórmula. Presenta desde hace 6 días vómitos posprandiales inmediatos de contenido lácteo (no bilioso), progresivamente más intensos y «en proyectil», tras los cuales pide alimento con avidez. Exploración: mucosas secas, ondas peristálticas visibles en epigastrio y masa pequeña firme palpable en cuadrante superior derecho. Electrolitos: Na 133 mEq/L, K 2.9 mEq/L, Cl 84 mEq/L, HCO3 34 mEq/L, pH 7.51.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c014_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Qué patrón ácido-base y electrolítico clásico presenta este lactante?",
                    "opciones": [
                        "Acidosis metabólica con brecha aniónica elevada",
                        "Alcalosis respiratoria crónica por taquipnea compensatoria",
                        "Hiponatremia hiperkalémica con acidosis metabólica",
                        "Alcalosis metabólica hipoclorémica e hipokalémica por pérdida gástrica de HCl"
                    ],
                    "correcta": 3,
                    "explicacion": "La pérdida repetida de jugo gástrico rico en ácido clorhídrico sin contenido biliar genera alcalosis metabólica hipoclorémica e hipokalémica (por pérdida gástrica y activación de aldosterona por contracción de volumen).",
                    "descarte_distractores": [
                        "La diarrea profusa o cetoacidosis causan acidosis metabólica, no los vómitos pospilóricos/gástricos altos.",
                        "La compensación ante alcalosis metabólica es hipoventilación (retención ligera de CO2), no alcalosis respiratoria.",
                        "La hiponatremia hiperkalémica con acidosis orienta a hiperplasia suprarrenal congénita perdedora de sal."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c014_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "¿Cuál es el estudio de imagen de primera elección para confirmar la estenosis hipertrófica del píloro?",
                    "opciones": [
                        "Endoscopia digestiva alta urgente bajo sedación profunda",
                        "Tomografía computarizada abdominal con doble contraste",
                        "Ultrasonido abdominal (grosor muscular pilórico ≥ 3–4 mm y longitud del canal ≥ 14–16 mm)",
                        "Tránsito esofagogastroduodenal con bario como primera prueba obligada"
                    ],
                    "correcta": 2,
                    "explicacion": "El ultrasonido abdominal es inocuo, sin radiación y con sensibilidad/especificidad > 95 %: confirma estenosis hipertrófica cuando el grosor del músculo pilórico es ≥ 3–4 mm y la longitud del canal pilórico ≥ 14–16 mm (signo de la diana/dona).",
                    "descarte_distractores": [
                        "La endoscopia es invasiva, requiere anestesia y no mide el grosor muscular del píloro.",
                        "La TC expone al lactante a radiación innecesaria.",
                        "La serie con contraste oral solo se usa de forma excepcional si el ultrasonido es no concluyente por el riesgo de broncoaspiración."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c014_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la conducta terapéutica correcta antes de llevar al paciente a piloromiotomía extramucosa de Fredet-Ramstedt?",
                    "opciones": [
                        "Pasar a quirófano de inmediato sin esperar reposición porque el cuadro es una emergencia quirúrgica minuto a minuto",
                        "Suspender vía oral, descomprimir si precisa y corregir primero la deshidratación, hipocloremia, hipokalemia y alcalosis metabólica IV antes de operar",
                        "Administrar bicarbonato de sodio IV para acelerar el ingreso quirúrgico",
                        "Iniciar omeprazol oral y observar 4 semanas más"
                    ],
                    "correcta": 1,
                    "explicacion": "La estenosis hipertrófica del píloro es una urgencia MÉDICA antes que quirúrgica: operar con alcalosis hipoclorémica e hipokalemia eleva el riesgo de apnea posanestésica. Debe reponerse hidratación y electrolitos IV (llevando Cl ≥ 100 mEq/L, K normalizado y bicarbonato < 28–30 mEq/L) previo a la piloromiotomía.",
                    "descarte_distractores": [
                        "Operar sin corregir alcalosis ni electrolitos aumenta morbilidad anestésica y depresión respiratoria posoperatoria.",
                        "El bicarbonato empeoraría gravemente la alcalosis metabólica.",
                        "La obstrucción mecánica por hipertrofia muscular requiere tratamiento quirúrgico definitivo."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "gyo-alto-rendimiento.json": [
        {
            "id": "enarm_gyo_c012",
            "troncal": "gyo",
            "subtema": "Ginecología · Enfermedad pélvica inflamatoria (EPI)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "CDC Sexually Transmitted Infections Treatment Guidelines: Pelvic Inflammatory Disease (2021) · GPC IMSS EPI (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Mujer de 23 años nuligesta con múltiples parejas sexuales sin uso regular de preservativo. Consulta por dolor hipogástrico progresivo de 4 días de evolución, dispareunia y flujo vaginal mucopurulento. Temperatura 37.9 °C, prueba de embarazo negativa. Tacto bimanual: dolor intenso a la movilización cervical y dolor anexial bilateral sin masas palpables; tolera la vía oral.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c012_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Con qué criterio mínimo recomienda el CDC iniciar tratamiento empírico para enfermedad pélvica inflamatoria en mujeres jóvenes sexualmente activas con riesgo de ITS?",
                    "opciones": [
                        "Presencia de dolor a la movilización cervical O sensibilidad uterina O sensibilidad anexial (descartado embarazo)",
                        "Únicamente tras confirmar crecimiento bacteriano en laparoscopia diagnóstica",
                        "Solo si existe fiebre > 39 °C y absceso tubo-ovárico de > 5 cm",
                        "Exclusivamente con leucocitosis > 20,000/mm³"
                    ],
                    "correcta": 0,
                    "explicacion": "Por el alto riesgo de secuelas reproductivas (infertilidad tubárica, embarazo ectópico y dolor pélvico crónico), basta un criterio mínimo clínico (dolor a la movilización cervical, dolor uterino o dolor anexial) habiendo descartado embarazo para iniciar tratamiento empírico sin demora.",
                    "descarte_distractores": [
                        "Esperar confirmación laparoscópica o cultivos retrasa la terapia y aumenta daño tubárico permanente.",
                        "La fiebre alta o absceso son criterios de gravedad/hospitalización, no requisitos mínimos para diagnosticar EPI.",
                        "La ausencia de leucocitosis marcada no descarta EPI."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c012_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es el esquema ambulatorio recomendado por CDC 2021 para EPI leve-moderada para cubrir N. gonorrhoeae, C. trachomatis y anaerobios?",
                    "opciones": [
                        "Ciprofloxacino VO en dosis única solamente",
                        "Ampicilina VO por 5 días como monoterapia",
                        "Fluconazol oral 150 mg dosis única",
                        "Ceftriaxona 500 mg IM dosis única (≥ 150 kg: 1 g) + Doxiciclina 100 mg VO c/12 h × 14 días + Metronidazol 500 mg VO c/12 h × 14 días"
                    ],
                    "correcta": 3,
                    "explicacion": "La guía CDC 2021 recomienda ceftriaxona 500 mg IM dosis única + doxiciclina 100 mg VO cada 12 h por 14 días + metronidazol 500 mg VO cada 12 h por 14 días (agregado sistemáticamente por cobertura anaeróbica), además de tratar parejas de los últimos 60 días.",
                    "descarte_distractores": [
                        "Las fluoroquinolonas ya no son primera línea contra N. gonorrhoeae por resistencia extensa ni cubren anaerobios/clamidia.",
                        "La ampicilina oral carece de cobertura frente a C. trachomatis y gonorrea resistente.",
                        "El fluconazol trata candidiasis, no infección bacteriana ascendente del tracto genital superior."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c012_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál de las siguientes condiciones obliga a hospitalizar e iniciar esquema parenteral en EPI?",
                    "opciones": [
                        "Presencia de embarazo, absceso tubo-ovárico, intolerancia a la vía oral, enfermedad grave/fiebre alta o falta de respuesta a 72 h de terapia oral",
                        "Resultado positivo en cultivo endocervical sin signos sistémicos ni intolerancia oral",
                        "Edad menor de 25 años como criterio único independiente",
                        "Uso previo de anticonceptivos orales combinados"
                    ],
                    "correcta": 0,
                    "explicacion": "Requieren hospitalización y antibióticos IV (p. ej., cefotetán o cefoxitina + doxiciclina, o clindamicina + gentamicina): imposibilidad de descartar emergencia quirúrgica (apendicitis), embarazo, intolerancia oral, cuadro clínico grave, absceso tubo-ovárico o falla terapéutica ambulatoria a 72 horas.",
                    "descarte_distractores": [
                        "Un cultivo positivo sin datos de gravedad ni complicaciones se maneja ambulatoriamente completando esquema.",
                        "La edad joven por sí sola no exige ingreso hospitalario si cumple manejo ambulatorio.",
                        "El uso de anticonceptivos orales no es criterio de hospitalización."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_gyo_c013",
            "troncal": "gyo",
            "subtema": "Obstetricia · Amenaza de parto pretérmino y neuroprotección fetal",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Practice Bulletin No. 234 (2021) · ACOG CO 652 / MgSO4 Neuroprotection · GPC IMSS parto pretérmino (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Secundigesta de 27 años con embarazo único de 29 semanas de gestación (USG del primer trimestre). Consulta por contracciones uterinas regulares cada 6 minutos desde hace 3 horas. Exploración: signos vitales normales, sin fiebre ni sangrado, FCF 144 lpm categoría I, membranas íntegras, cérvix con 3 cm de dilatación y 60 % de borramiento.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c013_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "Además de evaluar tocolisis de ciclo corto (48 h, p. ej., nifedipino), ¿qué esquema de maduración pulmonar fetal corresponde a las 29 semanas de gestación (ACOG)?",
                    "opciones": [
                        "Betametasona 12 mg IM cada 24 horas por 2 dosis (o dexametasona 6 mg IM c/12 h × 4 dosis)",
                        "Hidrocortisona tópica abdominal",
                        "Ciclo continuo de betametasona semanal hasta la semana 37",
                        "No se administran corticoides porque la maduración se indica solo después de las 34 semanas"
                    ],
                    "correcta": 0,
                    "explicacion": "Se indica un ciclo único de corticoide antenatal (betametasona 12 mg IM c/24 h × 2 o dexametasona 6 mg IM c/12 h × 4) en embarazos con riesgo de parto pretérmino en los próximos 7 días entre las 24 0/7 y 33 6/7 semanas (y considerar hasta 36 6/7 si no recibió antes).",
                    "descarte_distractores": [
                        "Los esteroides tópicos no atraviesan ni alcanzan concentraciones fetales sistémicas.",
                        "Los ciclos semanales repetidos se asocian a restricción del crecimiento fetal y menor perímetro cefálico.",
                        "La ventana de mayor impacto para reducir SDR neonatal y mortalidad es precisamente < 34 SDG."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c013_r2",
                    "enfoque": "prevencion",
                    "pregunta": "Si progresa hacia parto inminente antes de las 32 semanas (< 32 0/7 SDG), ¿qué fármaco está indicado para neuroprotección fetal (reducir el riesgo de parálisis cerebral)?",
                    "opciones": [
                        "Fenitoína intravenosa en bolo único",
                        "Sulfato de magnesio intravenoso (bolo 4 g IV seguido de infusión 1 g/h mientras persiste amenaza de parto inminente, máx. ~24 h)",
                        "Nifedipino sublingual repetido",
                        "Ácido acetilsalicílico 300 mg VO"
                    ],
                    "correcta": 1,
                    "explicacion": "El sulfato de magnesio administrado antes de un parto pretérmino inminente < 32 SDG reduce significativamente la incidencia y gravedad de parálisis cerebral infantil.",
                    "descarte_distractores": [
                        "La fenitoína no tiene indicación ni evidencia para neuroprotección fetal en prematuridad.",
                        "El nifedipino actúa como tocolítico bloqueador de calcio, sin efecto neuroprotector demostrado en parálisis cerebral.",
                        "El AAS a 300 mg no protege al feto contra hemorragia/daño neurológico de prematuridad e incrementa riesgo hemorrágico."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c013_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿En cuál de los siguientes escenarios está CONTRAINDICADA la tocólisis en trabajo de parto pretérmino?",
                    "opciones": [
                        "Embarazo de 29 semanas con membranas íntegras y sin infección",
                        "Antecedente de parto pretérmino previo resuelto por vía vaginal",
                        "Corioamnionitis (infección intraamniótica), muerte fetal, desprendimiento prematuro de placenta con inestabilidad o preeclampsia grave",
                        "Cérvix con 3 cm de dilatación sin datos infecciosos ni sufrimiento fetal"
                    ],
                    "correcta": 2,
                    "explicacion": "Prolongar la gestación con tocolíticos empeora la morbimortalidad materna y fetal ante corioamnionitis, óbito fetal, preeclampsia con datos de severidad/eclampsia, sufrimiento fetal agudo o hemorragia obstétrica grave.",
                    "descarte_distractores": [
                        "Con 29 SDG y feto estable sin infección sí está indicada tocólisis breve de 48 h para completar el efecto del corticoide antenatal.",
                        "El antecedente de parto pretérmino no contraindica la tocólisis.",
                        "Una dilatación de 3 cm permite aún tocólisis de 48 h para maduración y traslado."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "cx-alto-rendimiento.json": [
        {
            "id": "enarm_cx_c010",
            "troncal": "cx",
            "subtema": "Trauma y Ortopedia · Fractura expuesta de tibia (Gustilo-Anderson)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "BOAST Open Fractures (2017) · AAOS Clinical Practice Guideline · GPC IMSS fracturas expuestas (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/tyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Hombre de 31 años atropellado por motocicleta. Presenta deformidad en tercio medio de pierna derecha con herida de 12 cm de longitud, pérdida de cobertura muscular extensa y contaminación visible con tierra de pavimento, con fractura conminuta de tibia; pulsos pedio y tibial posterior presentes con adecuado llenado capilar distal.",
            "reactivos": [
                {
                    "id": "enarm_cx_c010_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por el tamaño de la herida (> 10 cm), alta energía, daño extenso de tejidos blandos y contaminación grave con conservación del flujo arterial principal, ¿cómo se clasifica en Gustilo-Anderson?",
                    "opciones": [
                        "Grado I",
                        "Grado II",
                        "Grado IIIC obligadamente aunque tenga pulsos presentes",
                        "Grado IIIA o IIIB (dependiendo de si logra cobertura primaria adecuada de partes blandas o requiere colgajo)"
                    ],
                    "correcta": 3,
                    "explicacion": "Las lesiones de alta energía, herida > 10 cm, conminución o contaminación intensa corresponden a Gustilo III: IIIA cuando hay cobertura ósea adecuada sin colgajos y IIIB cuando existe denudamiento perióstico/pérdida de cobertura que exige colgajo plástico.",
                    "descarte_distractores": [
                        "Gustilo I corresponde a herida limpia < 1 cm con mínimo trauma de tejidos blandos.",
                        "Gustilo II mide de 1 a 10 cm sin lesión extensa de tejidos blandos ni colgajos avulsivos graves.",
                        "Gustilo IIIC se reserva específicamente para fractura expuesta con lesión arterial que requiere reparación quirúrgica vascular."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c010_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Además de inmovilización temporal, profilaxis antitetánica y fotografía/cubierta estéril antes de quirófano, ¿cuál es la medida médica de urgencia que más reduce infección profunda?",
                    "opciones": [
                        "Esperar hasta obtener resultados del cultivo de superficie antes de iniciar antibióticos",
                        "Cierre hermético primario inmediato en el área de choque sin lavado ni antibióticos",
                        "Empaquetar la herida con pasta de vancomicina tópica y diferir el lavado 5 días",
                        "Iniciar antibioticoterapia IV precoz (< 1–3 h desde el ingreso) con cobertura contra grampositivos y gramnegativos (p. ej., cefazolina + aminoglucósido o piperacilina-tazobactam; añadir penicilina si hay riesgo de anaerobios/tierra)"
                    ],
                    "correcta": 3,
                    "explicacion": "La administración temprana de antibióticos sistémicos IV es la medida aislada de mayor impacto en disminuir osteomielitis e infección profunda tras fractura expuesta; en Gustilo III se amplía cobertura contra gramnegativos (y penicilina si hay contaminación con tierra/heces por Clostridium), además de desbridamiento y lavado quirúrgico en quirófano.",
                    "descarte_distractores": [
                        "Los cultivos de superficie previos no predicen al patógeno infectante y demorar el antibiótico dispara las infecciones.",
                        "Cerrar una herida traumática contaminada sin desbridamiento formal atrapa inoculo bacteriano y favorece gangrena/osteomielitis.",
                        "Retrasar 5 días el desbridamiento es inaceptable."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c010_r3",
                    "enfoque": "prevencion",
                    "pregunta": "Para profilaxis antitetánica en esta herida propensa a tétanos (sucia/contaminada) si el paciente desconoce su esquema o tuvo su último refuerzo hace > 5 años, ¿qué debe indicarse?",
                    "opciones": [
                        "Toxoide tetánico (Td/Tdap) únicamente si tiene < 3 dosis y nunca inmunoglobulina",
                        "Vacuna toxoide tetánico + inmunoglobulina humana antitetánica (IGAT) si esquema desconocido o < 3 dosis; solo vacuna si tiene ≥ 3 dosis y última hace > 5 años",
                        "No se requiere profilaxis si recibe cefazolina intravenosa",
                        "Penicilina benzatínica 1.2 millones UI dosis única como reemplazo de la vacuna"
                    ],
                    "correcta": 1,
                    "explicacion": "En heridas sucias/contaminadas (tétanos-propensas): con historial desconocido o < 3 dosis se aplican vacuna Td/Tdap E inmunoglobulina antitetánica (sitios distintos); con ≥ 3 dosis previas, basta refuerzo vacunal si han pasado > 5 años (frente a > 10 años en heridas limpias).",
                    "descarte_distractores": [
                        "Si tiene < 3 dosis o historia desconocida, la vacuna sola no protege de inmediato; requiere IGAT.",
                        "La cefazolina no neutraliza la toxina tetánica ni sustituye la inmunización.",
                        "La penicilina no reemplaza la vacunación ni la inmunoglobulina pasiva."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_cx_c011",
            "troncal": "cx",
            "subtema": "Cirugía vascular · Isquemia arterial aguda de extremidad (Rutherford)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ESVS Clinical Practice Guidelines on Acute Limb Ischaemia (2020) · ACC/AHA PAD Guideline",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Hombre de 71 años con antecedente de fibrilación auricular crónica sin anticoagulación. Refiere inicio súbito hace 3 horas de dolor intenso en miembro pélvico derecho, acompañado de palidez marcada y frialdad de pie y pierna distal. Exploración: ausencia de pulsos poplíteo, pedio y tibial posterior, señal Doppler venosa audible, señal Doppler arterial inaudible, hipoestesia en dedos y paresia moderada de dorsiflexión del pie.",
            "reactivos": [
                {
                    "id": "enarm_cx_c011_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por presentar déficit sensitivo que excede los dedos, debilidad motora moderada y ausencia de flujo arterial Doppler con preservación venosa, ¿en qué categoría de Rutherford se encuentra?",
                    "opciones": [
                        "Rutherford IIb (extremidad inmediatamente amenazada)",
                        "Rutherford I (extremidad viable sin amenaza)",
                        "Rutherford IIa (marginalmente amenazada, sin déficit motor)",
                        "Rutherford III (extremidad irreversible con rigidez cadavérica)"
                    ],
                    "correcta": 0,
                    "explicacion": "La clasificación de Rutherford define categoría IIb (inmediatamente amenazada) cuando hay pérdida sensitiva más allá de los dedos asociada a dolor de reposo y debilidad motora leve-moderada, con señal arterial inaudible y venosa presente; requiere revascularización de emergencia para salvar la extremidad.",
                    "descarte_distractores": [
                        "En Rutherford I no hay déficit sensitivo ni motor y las señales Doppler arterial y venosa están presentes.",
                        "En Rutherford IIa la pérdida sensitiva es mínima o limitada a dedos y NO existe debilidad muscular.",
                        "Rutherford III cursa con anestesia profunda, parálisis completa, ausencia de señal venosa y rigidez muscular irreversible."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c011_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "En espera del procedimiento urgente en quirófano/sala de hemodinamia (si no existe contraindicación hemorrágica), ¿qué medida médica inmediata se indica en urgencias?",
                    "opciones": [
                        "Elevar la extremidad a 45° y aplicar compresas calientes directamente sobre el pie",
                        "Heparina no fraccionada IV en bolo e infusión continua inmediata para evitar propagación del trombo",
                        "Ácido acetilsalicílico oral únicamente sin anticoagulación sistémica",
                        "Compresión elástica fuerte desde el pie hasta el muslo"
                    ],
                    "correcta": 1,
                    "explicacion": "Ante isquemia arterial aguda se administra anticoagulación sistémica inmediata con heparina no fraccionada IV para frenar la propagación distal/proximal del trombo en la microcirculación (salvo contraindicación absoluta), analgésicos y protección pasiva evitando calor extremo.",
                    "descarte_distractores": [
                        "Elevar la extremidad empeora la perfusión por gravedad y el calor directo aumenta la demanda metabólica y provoca quemaduras en piel isquémica.",
                        "La antiagregación sola no frena la cascada trombótica aguda sobre el lecho arterial.",
                        "Los vendajes compresivos reducen aún más el escaso flujo arterial colateral."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c011_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la conducta quirúrgica definitiva de elección para salvar esta extremidad en categoría Rutherford IIb (probable origen embólico por FA)?",
                    "opciones": [
                        "Solicitar angiotomografía con espera de 24 h antes de tomar decisiones",
                        "Iniciar warfarina oral ambulatoria y citar en 1 semana",
                        "Revascularización urgente (embolectomía con catéter de Fogarty / trombectomía quirúrgica abierta más fasciotomía profiláctica si riesgo compartimental)",
                        "Amputación supracondílea primaria inmediata"
                    ],
                    "correcta": 2,
                    "explicacion": "La categoría IIb obliga a revascularización urgente (< 6 h totales ideales) mediante embolectomía abierta (Fogarty en origen embólico típico de FA) o revascularización híbrida, vigilando síndrome compartimental tras reperfusión.",
                    "descarte_distractores": [
                        "Diferir estudios de imagen 24 horas en categoría IIb provoca necrosis muscular irreversible y pérdida de la extremidad.",
                        "La anticoagulación oral sola no restablece el flujo arterial obstruido de forma aguda.",
                        "La amputación primaria se reserva para categoría III irreversible, donde revascularizar provocaría mioglobinuria e hiperkalemia letales."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_cx_c012",
            "troncal": "cx",
            "subtema": "Coloproctología · Cáncer colorrectal",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "NCCN Colon/Rectal Cancer Guidelines (2024) · GPC IMSS cáncer de colon y recto (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Hombre de 64 años con fatiga progresiva y pérdida ponderal de 6 kg en 4 meses, sin sangrado macroscópico visible ni cambios en el calibre de las heces. Biometría hemática: Hb 8.9 g/dL, VCM 69 fL, ferritina 9 ng/mL, sangre oculta en heces positiva. Antecedente: padre diagnosticado con cáncer de colon a los 60 años.",
            "reactivos": [
                {
                    "id": "enarm_cx_c012_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Ante anemia ferropénica inexplicable en un hombre de 64 años con pérdida de peso y sangre oculta positiva, ¿cuál es la localización más frecuente del carcinoma de colon con esta presentación clínica?",
                    "opciones": [
                        "Colon descendente con obstrucción mecánica temprana como debut obligatorio",
                        "Recto inferior con hematoquezia roja rutilante aislada siempre",
                        "Apéndice cecal como hallazgo incidental en el 90 %",
                        "Colon derecho (ciego y colon ascendente), donde el lumen más amplio y contenido líquido favorecen sangrado oculto crónico"
                    ],
                    "correcta": 3,
                    "explicacion": "Los tumores de colon derecho suelen crecer en forma exofítica dentro de un diámetro luminal amplio con heces líquidas, debutando con anemia ferropénica crónica, fatiga y pérdida ponderal; en cambio los del colon izquierdo suelen dar obstrucción y cambio de hábito intestinal o hematoquezia.",
                    "descarte_distractores": [
                        "El colon descendente tiene menor luz y contenido sólido, presentándose más con dolor cólico, estreñimiento u obstrucción.",
                        "Los tumores rectales causan típicamente hematoquezia roja rutilante, tenesmo y sensación de evacuación incompleta.",
                        "El adenocarcinoma apendicular primario es infrecuente frente al colon proximal."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c012_r2",
                    "enfoque": "estandar_oro",
                    "pregunta": "¿Cuál es el estándar de oro diagnóstico para confirmar cáncer colorrectal?",
                    "opciones": [
                        "Colonoscopia total con toma de biopsia para estudio histopatológico",
                        "Antígeno carcinoembrionario (ACE) sérico elevado > 10 ng/mL",
                        "Colon por enema de doble contraste como diagnóstico definitivo",
                        "Tomografía simple de abdomen sin preparación"
                    ],
                    "correcta": 0,
                    "explicacion": "La colonoscopia completa permite visualizar todo el marco cólico (descartando lesiones sincrónicas en 3–5 %), tomar biopsias histopatológicas confirmatorias y tatuar la lesión si es necesario.",
                    "descarte_distractores": [
                        "El ACE carece de sensibilidad/especificidad para diagnóstico inicial; su utilidad principal es pronóstico basal y vigilancia posquirúrgica de recurrencia.",
                        "El colon por enema no obtiene muestra histológica y tiene menor sensibilidad para lesiones planas o pequeñas.",
                        "La TC participa en la estadificación a distancia, no sustituye la confirmación histológica."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c012_r3",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Una vez confirmado histológicamente el adenocarcinoma de colon ascendente sin obstrucción, ¿qué estudios completan la estadificación preoperatoria?",
                    "opciones": [
                        "Gammagrama óseo y PET-FDG de rutina antes de resección en todos los casos",
                        "Tomografía computarizada contrastada de tórax, abdomen y pelvis más antígeno carcinoembrionario (ACE) basal",
                        "Biopsia hepática percutánea de protocolo aunque la imagen sea normal",
                        "Únicamente telerradiografía de tórax posteroanterior"
                    ],
                    "correcta": 1,
                    "explicacion": "La estadificación estándar del carcinoma de colon confirmado incluye TC contrastada de tórax, abdomen y pelvis (evaluar metástasis hepáticas, pulmonares, ganglionares o invasión local) y ACE sérico basal preoperatorio para seguimiento futuro.",
                    "descarte_distractores": [
                        "El PET-FDG y gammagrama óseo no son estudios iniciales de rutina en colon localizado salvo hallazgos dudosos específicos.",
                        "No se biopsia hígado sano sin lesiones sospechosas.",
                        "La placa simple de tórax y ausencia de TC abdominal dejan sin evaluar el principal sitio metastásico (hígado)."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "ingles-medico.json": [
        {
            "id": "enarm_ingles_c009",
            "troncal": "mi",
            "subtema": "Endocrinology · Diabetic foot infection and osteomyelitis",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "IWGDF/IDSA Guidelines on the Diagnosis and Treatment of Diabetes-related Foot Infections (2023)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["gpc_nom", "urgencias"],
            "vineta": "A 60-year-old man with poorly controlled type 2 diabetes and peripheral neuropathy presents with a 3-cm deep plantar ulcer under the first metatarsal head with surrounding erythema extending > 2 cm, purulent drainage and fever (38.3 °C). On sterile blunt metal probe examination, hard bone is easily palpated at the base of the ulcer. Plain foot radiographs are initially normal.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c009_r1",
                    "enfoque": "estandar_oro",
                    "pregunta": "Plain radiographs lack sensitivity in early osteomyelitis. Beyond a positive probe-to-bone test, what is the imaging modality of choice (gold-standard non-invasive imaging) to confirm diabetic foot osteomyelitis (IWGDF/IDSA 2023)?",
                    "opciones": [
                        "Repeat plain X-ray in 6 hours only",
                        "Venous duplex ultrasound of the calf",
                        "Contrast-enhanced MRI of the foot (with bone biopsy if culture-guided therapy is needed)",
                        "Surface swab culture of the ulcer exudate"
                    ],
                    "correcta": 2,
                    "explicacion": "Con una prueba de contacto óseo positiva (probe-to-bone) y radiografía inicial normal, la resonancia magnética es el estudio de imagen de mayor sensibilidad y especificidad para confirmar osteomielitis temprana y delimitar extensión antes de desbridamiento/toma ósea profunda.",
                    "descarte_distractores": [
                        "La radiografía simple requiere hasta 2–3 semanas (30–50 % de pérdida mineral) para mostrar cambios óseos; repetirla a las 6 h no aporta.",
                        "El ultrasonido Doppler evalúa sistema vascular venoso o arterial, no médula ósea.",
                        "El hisopado superficial refleja colonización polimicrobiana cutánea, no el microorganismo causal en hueso."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c009_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Because this patient has systemic signs (fever, erythema > 2 cm, deep infection probing to bone), how should initial management proceed alongside surgical debridement and vascular assessment?",
                    "opciones": [
                        "Topical mupirocin ointment alone with dry gauze dressings",
                        "Single-agent oral amoxicillin for 3 days",
                        "Immediate below-knee amputation before antibiotic administration",
                        "Hospitalization for empiric IV broad-spectrum antibiotics covering Gram-positives (including MRSA if risk/severe), Gram-negatives and anaerobes (e.g., piperacillin-tazobactam ± vancomycin)"
                    ],
                    "correcta": 3,
                    "explicacion": "La infección grave de pie diabético (eritema > 2 cm/afección profunda + datos sistémicos) amerita hospitalización, antibióticos IV empíricos de amplio espectro (grampositivos, gramnegativos y anaerobios, ajustados tras cultivos profundos), valoración vascular y desbridamiento quirúrgico oportuno.",
                    "descarte_distractores": [
                        "El tratamiento tópico carece de penetración en tejidos profundos y hueso.",
                        "La amoxicilina oral simple es insuficiente en espectro y duración para infección grave/osteomielitis.",
                        "No se indica amputación mayor sin intento previo de control infeccioso, desbridamiento y evaluación de perfusión."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_ingles_c010",
            "troncal": "pedi",
            "subtema": "Pediatric Surgery · Ileocolic intussusception",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "APS/AAP Pediatric Surgery Guidelines: Intussusception · GPC IMSS invaginación intestinal en pediatría (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "An 8-month-old previously healthy boy is brought to the emergency department with sudden episodes of inconsolable crying and drawing his knees up to his abdomen lasting 2–3 minutes every 15–20 minutes, appearing lethargic between episodes. He had two episodes of non-bilious vomiting and one bloody, mucoid stool resembling 'currant jelly'. Physical exam reveals a sausage-shaped mass in the right upper quadrant with no peritoneal signs.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c010_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "What is the first-line diagnostic imaging study of choice to confirm ileocolic intussusception without ionizing radiation?",
                    "opciones": [
                        "Abdominal ultrasound showing the 'target' (doughnut) or pseudokidney sign",
                        "CT scan of the abdomen and pelvis with IV contrast",
                        "Upper endoscopy under general anesthesia",
                        "Diagnostic laparoscopy before any imaging"
                    ],
                    "correcta": 0,
                    "explicacion": "El ultrasonido abdominal tiene sensibilidad y especificidad cercanas al 98–100 % sin radiación ionizante: muestra típicamente el signo de la diana («target/doughnut sign») en corte transversal y el signo de pseudorriñón en corte longitudinal.",
                    "descarte_distractores": [
                        "La TC expone innecesariamente al lactante a radiación teniendo ecografía disponible.",
                        "La endoscopia alta no alcanza ni evalúa la región ileocecal en sospecha de invaginación.",
                        "La cirugía/laparoscopia se reserva para casos con perforación, peritonitis o fracaso de reducción no quirúrgica."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c010_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Once ultrasound confirms ileocolic intussusception and the infant is hemodynamically stable after IV hydration without peritonitis or free air, what is the preferred definitive treatment?",
                    "opciones": [
                        "Expectant observation with oral clear liquids for 48 hours",
                        "Non-operative pneumatic (air) or hydrostatic (saline/contrast) enema reduction under ultrasound or fluoroscopic guidance",
                        "Immediate open laparotomy with mandatory bowel resection in every patient",
                        "Intravenous loperamide and rectal suppositories"
                    ],
                    "correcta": 1,
                    "explicacion": "En pacientes estables sin datos de perforación ni peritonitis, la reducción no quirúrgica mediante enema neumático (aire) o hidrostático guiado por ultrasonido o fluoroscopia logra éxito en ~80–90 % de los casos; la cirugía queda reservada si falla el enema, hay peritonitis/aire libre o inestabilidad.",
                    "descarte_distractores": [
                        "La observación diferida favorece isquemia, necrosis intestinal y perforación.",
                        "Operar de entrada con resección sin intentar enema expone a cirugía innecesaria en la mayoría de los casos estables.",
                        "La loperamida está contraindicada en lactantes y agrava cuadros obstructivos."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ]
}

# Verificar cuentas exactas del lote (+40 reactivos, 12/20/8 F/M/D, [10,10,10,10] A/B/C/D)
n_casos = 0
n_r = 0
dif = {"facil": 0, "media": 0, "dificil": 0}
corr = [0, 0, 0, 0]
for fn, casos in NUEVOS_CASOS.items():
    for c in casos:
        n_casos += 1
        assert len(c["vineta"]) >= 80, c["id"]
        for r in c["reactivos"]:
            n_r += 1
            dif[r["dificultad"]] += 1
            corr[r["correcta"]] += 1
            assert len(r["opciones"]) == 4 and len(set(o.strip().lower() for o in r["opciones"])) == 4, r["id"]
            assert len(r["explicacion"]) >= 20, r["id"]
            assert len(r["descarte_distractores"]) == 3 and all(len(d) >= 8 for d in r["descarte_distractores"]), r["id"]
assert n_casos == 14 and n_r == 40, (n_casos, n_r)
assert dif == {"facil": 12, "media": 20, "dificil": 8}, dif
assert corr == [10, 10, 10, 10], corr

# 1) Actualizar los 5 bancos JSON en borrador
tot_casos = 0
tot_r = 0
tot_dif = {"facil": 0, "media": 0, "dificil": 0}
tot_corr = [0, 0, 0, 0]
for fn in ["mi-alto-rendimiento.json", "pedi-alto-rendimiento.json", "gyo-alto-rendimiento.json", "cx-alto-rendimiento.json", "ingles-medico.json"]:
    p = DATA / fn
    raw = rd(str(p))
    d = json.loads(raw)
    existing_ids = {c["id"] for c in d["casos_seriados"]}
    for nc in NUEVOS_CASOS[fn]:
        assert nc["id"] not in existing_ids, f"Duplicado: {nc['id']}"
        d["casos_seriados"].append(nc)
    assert d["estado"] == "borrador" and d["aprobado"] is None and d["schema_version"] == "1.1"
    for c in d["casos_seriados"]:
        tot_casos += 1
        for r in c["reactivos"]:
            tot_r += 1
            tot_dif[r["dificultad"]] += 1
            tot_corr[r["correcta"]] += 1
    out = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
    wr(str(p), eol(raw, out))

assert tot_casos == 66 and tot_r == 200, (tot_casos, tot_r)
assert tot_dif == {"facil": 60, "media": 100, "dificil": 40}, tot_dif
assert tot_corr == [50, 50, 50, 50], tot_corr

# 2) Actualizar apps/enarm/index.html -> v1.9 (70 pruebas)
h_path = APP / "index.html"
h_raw = rd(str(h_path))
h = h_raw.replace("\r\n", "\n")
h = rep(h, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.8</span></h1>', '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.9</span></h1>')
h = rep(h, '<h4>Autodiagnóstico (69 pruebas)</h4>', '<h4>Autodiagnóstico (70 pruebas)</h4>')
h = rep(h, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (69)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (70)</button>')
h = rep(h, '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.8</span> · Parte de Resident Assist.</b></p>', '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.9</span> · Parte de Resident Assist.</b></p>')
h = rep(h, '<div class="app-foot">ENARM Assist v1.8 · Offline · Contenido en borrador</div>', '<div class="app-foot">ENARM Assist v1.9 · Offline · Contenido en borrador</div>')
h = rep(h, 'const ENARM_CFG = { id: "enarm", version: "1.8", cacheName: "enarm-v1.8", prefix: "ra_v1_enarm_", tests: 69,', 'const ENARM_CFG = { id: "enarm", version: "1.9", cacheName: "enarm-v1.9", prefix: "ra_v1_enarm_", tests: 70,')

h = rep(
    h,
    '        await t("65. Bancos v1.8: los 160 reactivos tienen dificultad calibrada 30/50/20 (48/80/32)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 160 && d.sin_etiqueta === 0 && d.facil === 48 && d.media === 80 && d.dificil === 32;\n'
    '        });',
    '        await t("65. Bancos v1.9: los 200 reactivos tienen dificultad calibrada 30/50/20 (60/100/40)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 200 && d.sin_etiqueta === 0 && d.facil === 60 && d.media === 100 && d.dificil === 40;\n'
    '        });',
)

h = rep(
    h,
    '        await t("68. Bancos v1.8: 52 casos en borrador sin sesgo de letra (40/40/40/40) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const na = S.D.rx.enarm_mi_c010_r2, asma = S.D.rx.enarm_pedi_c010_r2, lab = S.D.rx.enarm_gyo_c009_r2;\n'
    '          return S.D.casos.length === 52 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "40/40/40/40" &&\n'
    '            !!na && /150 mL IV en 20 minutos/.test(na.r.opciones[na.r.correcta]) &&\n'
    '            !!asma && /40 mg/.test(asma.r.opciones[asma.r.correcta]) &&\n'
    '            !!lab && /300 mg/.test(lab.r.opciones[lab.r.correcta]);\n'
    '        });',
    '        await t("68. Bancos v1.8: anclas clínicas de hiponatremia ESE 2014, asma pediátrica y labetalol", () => {\n'
    '          if (!S.D) return false;\n'
    '          const na = S.D.rx.enarm_mi_c010_r2, asma = S.D.rx.enarm_pedi_c010_r2, lab = S.D.rx.enarm_gyo_c009_r2;\n'
    '          return S.D.casos.length >= 52 && SCH.sesgoCorrectas(S.D.bancos).sesgo === false &&\n'
    '            !!na && /150 mL IV en 20 minutos/.test(na.r.opciones[na.r.correcta]) &&\n'
    '            !!asma && /40 mg/.test(asma.r.opciones[asma.r.correcta]) &&\n'
    '            !!lab && /300 mg/.test(lab.r.opciones[lab.r.correcta]);\n'
    '        });',
)

TEST_69_70 = (
    '        await t("69. Bancos v1.9: 66 casos en borrador sin sesgo de letra (50/50/50/50) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const epoc = S.D.rx.enarm_mi_c014_r2, piloro = S.D.rx.enarm_pedi_c014_r2, exp = S.D.rx.enarm_cx_c010_r2;\n'
    '          return S.D.casos.length === 66 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "50/50/50/50" &&\n'
    '            !!epoc && /Prednisona 40 mg VO al día durante 5 días/.test(epoc.r.opciones[epoc.r.correcta]) &&\n'
    '            !!piloro && /Ultrasonido abdominal/.test(piloro.r.opciones[piloro.r.correcta]) &&\n'
    '            !!exp && /antibioticoterapia IV precoz/i.test(exp.r.opciones[exp.r.correcta]);\n'
    '        });\n'
    '        await t("70. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {'
)

h = rep(
    h,
    '        await t("69. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {',
    TEST_69_70,
)
wr(str(h_path), eol(h_raw, h))

# 3) Actualizar apps/enarm/sw.js -> enarm-v1.9
sw_path = APP / "sw.js"
sw_raw = rd(str(sw_path))
sw = rep(sw_raw.replace("\r\n", "\n"), 'const CACHE_NAME = "enarm-v1.8";', 'const CACHE_NAME = "enarm-v1.9";')
wr(str(sw_path), eol(sw_raw, sw))

print("OK ENARM v1.9 parcheada:", tot_casos, "casos,", tot_r, "reactivos, F/M/D:", tot_dif, "A/B/C/D:", tot_corr)
