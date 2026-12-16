"""Generador de Medicina Interna R1 Bloque 1: Razonamiento Clínico, Semiología y Medicina Hospitalaria.
Produce apps/study/galeria/mi-r1-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r1-b1-svg-razonamiento",
        "Razonamiento diagnóstico bayesiano, sesgos y NOM-004",
        "Probabilidad pretest · LR+/LR- · Desesgo cognitivo · VINDICATE · Expediente clínico",
        [
            ("Bayes y LR", "Probabilidad pretest y razones de verosimilitud", "LR+ = S/(1-E) y LR- = (1-S)/E. LR 2/5/10 sube la probabilidad aprox. +15/+30/+45 %; LR 0.5/0.2/0.1 la reduce en magnitud similar."),
            ("Sesgos Cognitivos", "Anclaje, cierre prematuro y momento diagnóstico", "El cierre prematuro explica la mayoría de errores evitables. Haz pausa diagnóstica: ¿qué hallazgo no encaja? ¿qué no puedo dejar pasar?"),
            ("VINDICATE", "Diagnóstico diferencial estructurado y sindromático", "Vascular, Infeccioso, Neoplásico, Drogas/Degenerativo, Iatrogénico, Congénito, Autoinmune, Traumático y Endocrino-metabólico."),
            ("NOM-004-SSA3", "Estructura legal obligatoria del expediente clínico", "Propiedad institucional con confidencialidad del paciente; conservación mínima 5 años, notas firmadas, sin tachaduras y consentimiento informado."),
        ],
        nota="Una prueba nunca se interpreta aislada: siempre multiplica tu probabilidad pretest por el LR y documenta el razonamiento conforme a la NOM-004.",
    )
    write_clinical_svg(
        "mi-r1-b1-svg-estudios",
        "Interpretación sistemática de laboratorios básicos y ECG",
        "Biometría hemática · PFH y factor R · Sedimento urinario · Gasometría 5 pasos · ECG",
        [
            ("BH y Frotis", "Índices eritrocitarios (VCM/RDW) e IPR", "Clasifica anemia por VCM (<80, 80-100, >100 fL) e IPR (<2 hipoproliferativa vs >2 regenerativa). Busca esquistocitos y blastos en frotis."),
            ("Química y PFH", "Factor R y verdadera función de síntesis hepática", "Factor R = (ALT/LSN)/(FA/LSN): >=5 hepatocelular, <=2 colestásico. Evalúa síntesis real con albúmina, TP/INR y bilirrubina; BUN/Cr >20 prerrenal."),
            ("EGO y Sedimento", "Cilindros diagnósticos en lesión renal", "Granulosos lodosos: NTA; eritrocitarios y acantocitos: glomerulonefritis; leucocitarios: pielonefritis/NIA; sangre positiva sin eritrocitos: mioglobina/Hb."),
            ("Gases y ECG", "Regla de 5 pasos en gasometría y 7 pasos en ECG", "Gasometría: pH, primario, compensación, AG/delta-delta, PaO2/FiO2. ECG: técnica, FC, ritmo, eje, PR/QRS/QTc (<450/460 ms), hipertrofia e isquemia."),
        ],
        nota="Nunca trates un número aislado: corrobora calibración del ECG, calidad de la muestra sanguínea y correlación clínica antes de intervenir.",
    )
    write_clinical_svg(
        "mi-r1-b1-svg-electrolitos",
        "Equilibrio hidroelectrolítico y ácido-base en hospitalización",
        "Sodio y prevención SDO · Potasio y ECG · Calcio/Magnesio · Brecha aniónica y Winter",
        [
            ("Hiponatremia", "Osmolaridad, Na urinario y límite <=6-8 mEq/L/24 h", "Síntomas graves: bolo NaCl 3 % 100 mL IV en 10 min (meta +4-6 mEq/L). En alto riesgo SDO limitar a <=4-6 mEq/L/24 h; rescatar con D5 % + DDAVP."),
            ("Hiperkalemia", "Estabilizar membrana -> redistribuir -> eliminar", "Gluconato de calcio 10 % 30 mL en 10 min SOLO con cambios ECG; insulina regular + dextrosa, salbutamol; diurético de asa, SZC/patirómer o diálisis."),
            ("K+, Ca2+ y Mg2+", "Reposición segura e interacciones críticas", "Hipokalemia: VO preferente, IV máx 10 mEq/h periférica y corregir Mg2+. En paciente crítico mide calcio ionizado; corrige Ca total por albúmina."),
            ("Ácido-Base", "Brecha aniónica, fórmula de Winter y delta-delta", "AG corregida = AG + 2.5*(4-alb). Winter: PaCO2 = 1.5*HCO3 + 8 +/- 2. Delta-delta <1 hiperclorémica agregada; >2 alcalosis metabólica coexistente."),
        ],
        nota="En electrolitos y ácido-base, la velocidad de corrección y la monitorización seriada protegen tanto como el diagnóstico etiológico.",
    )
    write_clinical_svg(
        "mi-r1-b1-svg-seguridad",
        "Seguridad del paciente médico hospitalizado",
        "Padua (TEV) · Braden (UPP) · CAM/HELP (Delirium) · Morse (Caídas) · IAAS · Conciliación",
        [
            ("TEV y UPP", "Escala de Padua (>=4) y escala de Braden (<=18)", "Padua >=4 indica HBPM/HNF (o mecánica si sangrado activo). Braden guía cambios posturales c/2 h, superficies especiales y nutrición proteica."),
            ("Delirium (CAM)", "Paquete HELP y evitar benzodiacepinas/anticolinérgicos", "CAM+: inicio agudo fluctuante + inatención + (pensamiento desorganizado o conciencia alterada). Reorienta, lentes/audífonos y retira sondas."),
            ("Prevención IAAS", "Paquetes para NAVM, CAUTI y bacteriemia CVC", "Higiene de manos (5 momentos OMS), cabecera 30-45°, retiro diario de sonda Foley y CVC innecesarios, clorhexidina 2 % y barrera estéril máxima."),
            ("Metas y Fármacos", "Conciliación medicamentosa y 6 Metas AESP", "Concilia fármacos en ingreso, traslado y egreso; doble identificador, comunicación SBAR/I-PASS y doble verificación en fármacos de alto riesgo."),
        ],
        nota="Gran parte de la morbimortalidad intrahospitalaria es prevenible mediante listas de verificación diarias, retiro temprano de dispositivos y deprescripción.",
    )
    write_clinical_svg(
        "mi-r1-b1-svg-preoperatoria",
        "Valoración preoperatoria del paciente médico",
        "ACC/AHA 2024 y RCRI · ARISCAT · Anticoagulantes · Insulina/SGLT2 · Esteroides",
        [
            ("Riesgo Cardiaco", "Algoritmo ACC/AHA 2024, RCRI de Lee y METs >=4", "Descarta cirugía de emergencia y condiciones cardiacas activas. Si METs >=4 (subir un piso), procede sin pruebas de estrés cardiaco rutinarias."),
            ("Riesgo Pulmonar", "Escala ARISCAT (>=45 alto riesgo) y optimización", "Valora edad, SpO2, infección reciente, Hb <=10, sitio quirúrgico y duración. Sin Rx tórax ni espirometría rutinaria en asintomáticos."),
            ("Antitrombóticos", "Puenteo SOLO en alto riesgo; ACODs sin puenteo", "Warfarina -5 días (puenteo solo válvulas mecánicas mitrales, TEV <3 m o alto CHA2DS2-VASc). ACODs -1 a -2 días según riesgo hemorrágico y TFG."),
            ("Fármacos Clave", "Insulina basal -20 %, SGLT2 -3 a -4 d y esteroides", "Suspende SGLT2 3-4 días antes (CAD euglucémica). Continúa betabloqueador y estatina; dosis de estrés solo si supresión eje HPA (>=20 mg >=3 sem)."),
        ],
        nota="La valoración preoperatoria no otorga 'luz verde': cuantifica riesgos reales, optimiza comorbilidades y evita estudios y suspensiones innecesarias.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b1-razonamiento-nom004",
            "numero": 1,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Historia clínica integral y razonamiento diagnóstico",
            "subtitulo": "Probabilidad pretest, teorema de Bayes (LR+/LR-), sesgos cognitivos, diagnóstico diferencial VINDICATE y NOM-004-SSA3-2012",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Razonamiento bayesiano (LR+/LR-), sesgos cognitivos, diagnóstico diferencial VINDICATE y marco legal NOM-004-SSA3-2012",
            "preguntaInicial": "Un varón de 58 años llega referido con diagnóstico previo de 'EPOC exacerbado', pero presenta taquicardia desproporcionada y dolor pleurítico súbito tras un viaje largo: ¿cómo evitas el sesgo de cierre prematuro, actualizas la probabilidad con razones de verosimilitud y documentas tu conducta conforme a la NOM-004-SSA3-2012?",
            "resumen": {
                "intro": "El razonamiento diagnóstico es la competencia nuclear del internista: más de 70 % de las hipótesis correctas emergen de una historia clínica estructurada y una exploración dirigida por problemas, mucho antes de solicitar estudios de gabinete. Sin embargo, los errores diagnósticos representan una de las principales causas de daño prevenible en hospitales por sesgos cognitivos y uso acrítico de pruebas diagnósticas. En esta primera lección del R1 integrarás la semiología orientada por hipótesis, el cálculo bayesiano con razones de verosimilitud, las estrategias de desesgo cognitivo, la taxonomía VINDICATE y el rigor jurídico de la NOM-004-SSA3-2012.",
                "secciones": [
                    {
                        "titulo": "Historia clínica orientada por hipótesis y representación del problema",
                        "rotulos": [
                            "Interrogatorio dirigido",
                            "Calificadores semánticos",
                            "Exploración enfocada",
                            "Síntesis sindromática",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-razonamiento",
                            "Arquitectura integrada del razonamiento diagnóstico bayesiano, control de sesgos y expediente clínico NOM-004.",
                        ),
                        "puntos": [
                            "La historia clínica en Medicina Interna no es un cuestionario mecánico de casillas, sino un proceso iterativo de generación y contraste de hipótesis desde los primeros noventa segundos del encuentro. Iniciar con preguntas abiertas permite captar la narrativa real del paciente sin contaminarla, para luego acotar el padecimiento actual mediante cronología precisa, factores desencadenantes, síntomas acompañantes y repercusión funcional, integrando antecedentes heredofamiliares, fármacos activos, alergias y contexto epidemiológico local.",
                            "Transformar los datos crudos en una 'representación resumida del problema' mediante calificadores semánticos —términos abstractos y dicotómicos como agudo frente a crónico, monoarticular frente a poliarticular, continuo frente a intermitente o inmunocompetente frente a inmunocomprometido— es la característica que mejor distingue a los clínicos expertos. Esta síntesis en una o dos oraciones activa los guiones de enfermedad (illness scripts) almacenados en memoria y orienta de inmediato qué maniobras semiológicas tienen mayor rendimiento discriminativo.",
                            "La exploración física dirigida por hipótesis abandona la inspección ritual superficial y busca deliberadamente signos con alto valor predictivo que desplacen la probabilidad entre diagnósticos competidores. Por ejemplo, ante disnea aguda, evaluar ingurgitación yugular, desplazamiento del choque de punta, asimetría de ruidos respiratorios, edema unilateral de extremidad inferior y saturación de oxígeno permite diferenciar rápidamente insuficiencia cardiaca descompensada, neumotórax, neumonía o tromboembolia pulmonar antes de contar con radiografía o biomarcadores.",
                            "Integrar la información mediante el registro orientado por problemas (formato SOAP: Subjetivo, Objetivo, Análisis y Plan) evita listas caóticas de síntomas sueltos y obliga a agrupar hallazgos en síndromes clínicos coherentes. En el apartado de Análisis debe explicitarse el diagnóstico principal, los diagnósticos diferenciales jerarquizados con su sustento a favor y en contra, y la justificación precisa de cada estudio o intervención terapéutica ordenada en el Plan.",
                        ],
                    },
                    {
                        "titulo": "Teorema de Bayes, probabilidad pretest, LR+/LR- y umbrales clínicos",
                        "rotulos": [
                            "Probabilidad pretest",
                            "Razones de verosimilitud",
                            "Regla práctica de Fagan",
                            "Umbrales diagnósticos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Flujo visual de razonamiento bayesiano: probabilidad pretest, aplicación de LR+/LR- y cruce de umbrales de decisión.",
                        ),
                        "puntos": [
                            "Ninguna prueba de laboratorio o imagen posee un valor absoluto independiente del contexto clínico: según el teorema de Bayes, la probabilidad postest de enfermedad depende estrictamente de la probabilidad pretest estimada por la historia clínica, la exploración y la prevalencia local. Solicitar un dímero D en un paciente con probabilidad clínica baja descarta tromboembolia con gran seguridad, mientras que pedirlo sin criterio en un paciente hospitalizado con inflamación sistémica genera falsos positivos y cascadas diagnósticas costosas.",
                            "Las razones de verosimilitud (Likelihood Ratios, LR) superan a la sensibilidad y especificidad aisladas porque combinan ambas en un solo factor aplicable directamente a cualquier paciente individual. La razón de verosimilitud positiva se calcula como LR+ = sensibilidad / (1 - especificidad) y cuantifica cuánto aumenta la probabilidad ante un resultado positivo; la razón negativa es LR- = (1 - sensibilidad) / especificidad y mide cuánto disminuye la probabilidad cuando la prueba resulta negativa.",
                            "Para aplicar el cálculo bayesiano al pie de la cama sin calculadora puedes emplear el nomograma de Fagan o la regla aproximada de McGee en probabilidades intermedias (10–90 %): un LR+ de 2, 5 o 10 incrementa la probabilidad absoluta aproximadamente en +15 %, +30 % y +45 % respectivamente, mientras que un LR- de 0.5, 0.2 o 0.1 la reduce en -15 %, -30 % y -45 %. Valores de LR+ mayores a 10 o LR- menores a 0.1 suelen generar cambios decisivos capaces de confirmar o descartar un diagnóstico.",
                            "Toda decisión diagnóstica opera entre dos fronteras operativas: el umbral de prueba (debajo del cual la enfermedad es tan improbable que no justifica estudiar ni tratar) y el umbral terapéutico (encima del cual el diagnóstico es tan probable que debe iniciarse tratamiento sin demorar con más estudios). Solo debes ordenar una prueba cuando su resultado tenga capacidad real de cruzar alguno de estos dos umbrales y modificar la conducta clínica hacia el paciente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente tiene una probabilidad pretest de 40 % de insuficiencia cardiaca aguda. Le solicitas un péptido natriurético (BNP) cuyo resultado positivo tiene sensibilidad de 90 % y especificidad de 82 % (LR+ = 5). ¿Cuál es la probabilidad postest aproximada con la regla de McGee?",
                            "respuesta": "Con LR+ = 5, la probabilidad aumenta aproximadamente +30 % desde el 40 % inicial, elevando la probabilidad postest cerca de 70 % (cálculo exacto por momios: odds pretest 0.67 × 5 = 3.33 -> probabilidad postest 77 %), superando el umbral terapéutico.",
                        },
                    },
                    {
                        "titulo": "Teoría del proceso dual, sesgos cognitivos y estrategias de desesgo",
                        "rotulos": [
                            "Sistemas 1 y 2",
                            "Anclaje y cierre prematuro",
                            "Disponibilidad y momento",
                            "Pausa metacognitiva",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-razonamiento",
                            "Mapa de sesgos cognitivos de alto impacto en Medicina Interna y contramedidas estructuradas de desesgo.",
                        ),
                        "puntos": [
                            "El razonamiento clínico opera mediante la teoría del proceso dual: el Sistema 1 es rápido, intuitivo y basado en reconocimiento automático de patrones, ideal para escenarios típicos de alta familiaridad; el Sistema 2 es lento, analítico, deliberado y exigente en recursos cognitivos, indispensable ante cuadros atípicos, multimorbilidad o evolución inesperada. Los internistas expertos no eliminan el Sistema 1, sino que monitorizan activamente cuándo es necesario activar el freno analítico del Sistema 2.",
                            "El sesgo de anclaje consiste en fijarse rígidamente en un dato inicial llamativo —como una glucemia elevada o un antecedente de gastritis— sin recalibrar la hipótesis cuando surgen datos contradictorios. Su consecuencia más peligrosa es el cierre prematuro: aceptar un diagnóstico verosímil demasiado pronto y dejar de buscar otras explicaciones o comorbilidades coexistentes, fenómeno que figura como el error cognitivo más frecuente en autopsias clínicas y sesiones de morbimortalidad hospitalaria.",
                            "Otros sesgos ubicuos en piso y urgencias incluyen el sesgo de disponibilidad (juzgar un diagnóstico más probable simplemente porque vimos un caso reciente o dramático), el sesgo de confirmación (buscar exclusivamente datos que respalden nuestra sospecha inicial e ignorar hallazgos discordantes), el sesgo de encuadre o framing (dejarse influir por la forma en que otro colega presentó el caso) y el momento diagnóstico, en el que una etiqueta tentativa escrita en urgencias se copia sin cuestionamiento durante días enteros.",
                            "Las estrategias de desesgo (debiasing) requieren hábitos deliberados y reproducibles: realizar una 'pausa diagnóstica' formal en cada pase de visita preguntándote explícitamente qué hallazgos NO encajan con tu diagnóstico principal, formular al menos tres diagnósticos alternativos antes de cerrar la nota de ingreso, utilizar listas de verificación diagnóstica ante presentaciones de alto riesgo (dolor torácico, disnea, fiebre sin foco, estado confusional) y promover un ambiente donde residentes y enfermería puedan cuestionar hipótesis sin temor.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico diferencial estructurado: enfoque sindromático y matriz VINDICATE",
                        "rotulos": [
                            "Enfoque sindromático",
                            "Nemotecnia VINDICATE",
                            "Priorización letalidad",
                            "Guiones de enfermedad",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Construcción de diagnóstico diferencial sistemático combinando síndrome pivote, matriz VINDICATE y filtros de letalidad.",
                        ),
                        "puntos": [
                            "Ante un cuadro complejo con múltiples signos inespecíficos, elegir un 'hallazgo pivote' objetivo —como fiebre persistente, derrame pleural exudativo, pancitopenia, ictericia colestásica o hiponatremia hipotónica— permite anclar el diagnóstico diferencial en una categoría fisiopatológica acotada. En lugar de enumerar enfermedades aisladas al azar desde la memoria, el abordaje sindromático agrupa primero el mecanismo alterado, facilita el uso de algoritmos diagnósticos validados y reduce drásticamente el riesgo de omitir etiologías poco comunes pero perfectamente tratables.",
                            "Cuando el cuadro clínico no encaja en un patrón inmediato, la matriz VINDICATE garantiza amplitud diagnóstica sistemática al recorrer nueve categorías etiológicas: Vascular (isquemia, trombosis, vasculitis), Infeccioso/Inflamatorio, Neoplásico, Degenerativo o Drogas/tóxicos, Iatrogénico/Idiopático, Congénito/hereditario, Autoinmune, Traumático/mecánico y Endocrino-metabólico. Recorrer mentalmente cada letra evita quedar atrapado en un solo órgano o especialidad y obliga a revisar siempre la lista completa de fármacos, suplementos y herbolaria como causa reversible.",
                            "Una lista diferencial bien construida no se ordena alfabéticamente ni por exotismo, sino combinando dos ejes: probabilidad clínica (lo frecuente ocurre con frecuencia) y gravedad/letalidad potencial ('diagnósticos que no puedo dejar pasar' o must-not-miss). Por ejemplo, ante dolor torácico agudo debes descartar activamente síndrome coronario agudo, tromboembolia pulmonar, disección aórtica, neumotórax a tensión, taponamiento cardiaco y ruptura esofágica antes de atribuir el cuadro a osteocondritis o reflujo.",
                            "Comparar de manera explícita los guiones de enfermedad (epidemiología, curso temporal, hallazgos cardinales y criterios de exclusión) de los dos o tres diagnósticos principales te permite elegir la prueba con mayor poder discriminativo entre ellos. Además, conviene recordar el equilibrio entre la navaja de Occam (en pacientes jóvenes suele existir una sola entidad que explica todos los síntomas) y el dictamen de Hickam (en adultos mayores polimedicados es frecuente que coexistan dos o más enfermedades independientes).",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 42 años con fiebre de 3 semanas, pérdida ponderal, artralgias, anemia normocítica y hematuria microscópica. ¿Cómo aplicas VINDICATE para estructurar las 4 familias etiológicas prioritarias antes de pedir estudios dirigidos?",
                            "respuesta": "Prioriza: Infeccioso (endocarditis subaguda, tuberculosis diseminada, VIH), Autoinmune (lupus eritematoso sistémico, vasculitis ANCA), Neoplásico (linfoma, carcinoma renal) y Drogas/Iatrogénico (fiebre medicamentosa o nefritis intersticial); luego elige pruebas de alto rendimiento (hemocultivos, EGO con sedimento, ANA/ANCA, imagen).",
                        },
                    },
                    {
                        "titulo": "Estructura jurídica y requisitos obligatorios de la NOM-004-SSA3-2012",
                        "rotulos": [
                            "Propiedad y conservación",
                            "Notas hospitalarias",
                            "Consentimiento informado",
                            "Integridad médico-legal",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-razonamiento",
                            "Requisitos normativos indispensables del expediente clínico en México bajo la NOM-004-SSA3-2012.",
                        ),
                        "puntos": [
                            "La Norma Oficial Mexicana NOM-004-SSA3-2012 establece los criterios científicos, éticos, tecnológicos y administrativos obligatorios para la integración, uso, manejo, archivo y conservación del expediente clínico en los sectores público, social y privado. El expediente es propiedad de la institución o prestador de servicios que lo genera, pero los datos personales y el derecho de confidencialidad pertenecen al paciente; además, debe conservarse obligatoriamente por un periodo mínimo de cinco años contados a partir de la fecha del último acto médico.",
                            "En hospitalización, la norma exige documentación cronológica completa que comprende historia clínica integral, nota de ingreso, notas de evolución (al menos una vez por turno o cada vez que cambie el estado clínico, con signos vitales, exploración, resultados relevantes, diagnósticos y plan), notas de interconsulta, traslado, referencia/contrarreferencia y nota de egreso con resumen clínico, diagnósticos finales, pronóstico, fármacos prescritos y signos de alarma. Cada nota debe llevar fecha, hora, nombre completo, cédula profesional y firma autógrafa o electrónica del médico responsable.",
                            "Las cartas de consentimiento informado son obligatorias para ingreso hospitalario, procedimientos quirúrgicos, anestesia, procedimientos diagnósticos o terapéuticos con riesgo (como toracocentesis, punción lumbar, endoscopia o colocación de catéter venoso central), transfusiones, investigación clínica y necropsia. Deben redactarse en lenguaje comprensible señalando riesgos y beneficios esperados, firmadas por el paciente (o representante legal si está incapacitado) y dos testigos; únicamente en urgencias vitales donde el retraso ponga en peligro la vida o función puede actuarse dejando constancia escrita firmada por dos médicos.",
                            "Desde el punto de vista médico-legal y de seguridad, toda nota debe redactarse con lenguaje técnico-médico claro, sin tachaduras, borraduras, líquido corrector ni abreviaturas ambiguas que induzcan errores de medicación. Si ocurriese un error de redacción, se testa con una línea fina que permita leer lo original o se agrega una nota aclaratoria fechada y firmada; nunca se altera retroactivamente un registro, pues el expediente clínico es la prueba documental central ante quejas, auditorías de calidad o procesos judiciales.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de razones de verosimilitud (LR) y control de sesgos",
                    "columnas": ["Herramienta / Concepto", "Regla operativa", "Aplicación inmediata en piso"],
                    "filas": [
                        ["LR+ = 10 / 5 / 2", "Aumenta probabilidad aprox. +45 % / +30 % / +15 %", "Confirma sospecha si la probabilidad pretest era intermedia"],
                        ["LR- = 0.1 / 0.2 / 0.5", "Disminuye probabilidad aprox. -45 % / -30 % / -15 %", "Descarta enfermedad si la probabilidad pretest era baja-intermedia"],
                        ["Cierre prematuro", "Aceptar el primer diagnóstico y dejar de investigar", "Preguntar siempre: ¿qué dato clínico o de laboratorio NO encaja?"],
                        ["Matriz VINDICATE", "9 categorías etiológicas sistemáticas", "Usar en cuadros atípicos, fiebre sin foco o síndromes complejos"],
                        ["NOM-004-SSA3-2012", "Conservación >=5 años, firma/cédula, sin tachaduras", "Documentar razonamiento, signos vitales y consentimiento informado"],
                    ],
                },
                "banderas_rojas": [
                    "Copiar sin verificación clínica una etiqueta diagnóstica heredada de urgencias ('momento diagnóstico') cuando los signos vitales o la evolución la contradicen.",
                    "Interpretar un estudio positivo o negativo de laboratorio ignorando la probabilidad pretest y la prevalencia real de la enfermedad.",
                    "Realizar procedimientos invasivos electivos (catéter central, paracentesis, transfusión) sin carta de consentimiento informado firmada por paciente y dos testigos conforme a la NOM-004.",
                    "Alterar, tachar o enmendar retrospectivamente notas del expediente clínico en lugar de redactar una nota aclaratoria fechada y firmada.",
                ],
                "perlas": [
                    "Una buena representación del problema con calificadores semánticos reduce el ruido narrativo y activa al instante los guiones diagnósticos pertinentes.",
                    "Antes de ordenar cualquier estudio pregúntate: ¿un resultado positivo o negativo cambiará realmente mi conducta terapéutica o cruzará un umbral clínico?",
                    "La sensibilidad alta descarta cuando es negativa (SnNout: LR- muy bajo) y la especificidad alta confirma cuando es positiva (SpPin: LR+ muy alto).",
                    "En adultos mayores polimedicados aplica el dictamen de Hickam: evalúa siempre si un medicamento o una segunda patología explica el deterioro.",
                    "En la NOM-004-SSA3-2012 lo que no está documentado con fecha, hora, firma y razonamiento clínico simplemente no existe en una auditoría médico-legal.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al bloque inaugural de Medicina Interna R1. Hoy sentaremos las bases de tu mente clínica: cómo construir una historia orientada por problemas, actualizar probabilidades con el teorema de Bayes, blindarte contra sesgos cognitivos y documentar impecablemente bajo la NOM-004-SSA3-2012.",
                "puentes": [
                    "Empecemos por transformar el interrogatorio tradicional en una historia clínica orientada por hipótesis y calificadores semánticos precisos.",
                    "Ahora cuantifiquemos la incertidumbre clínica mediante la probabilidad pretest, las razones de verosimilitud y los umbrales de prueba y tratamiento.",
                    "Revisemos por qué incluso médicos experimentados cometen errores diagnósticos: el proceso dual, el cierre prematuro y las pausas de desesgo.",
                    "Después estructuraremos un diagnóstico diferencial infalible combinando hallazgos pivote, la matriz VINDICATE y la priorización por letalidad.",
                    "Cerraremos dominando el marco jurídico obligatorio de la NOM-004-SSA3-2012 para proteger tanto la seguridad del paciente como tu práctica médica.",
                ],
                "cierre": "El diagnóstico excelente no depende de memorizar listas infinitas, sino de pensar con método, cuestionar tus propias anclas cognitivas y respaldar cada paso con razonamiento bayesiano y documentación clínica irreprochable.",
            },
            "tarjetas": [
                card("En razonamiento diagnóstico, ¿qué es un 'calificador semántico' al construir la representación del problema?", "Término abstracto y dicotómico (ej. agudo vs crónico, monoarticular vs poliarticular) que sintetiza datos crudos y activa guiones de enfermedad."),
                card("¿Cómo se calculan la razón de verosimilitud positiva (LR+) y la negativa (LR-)?", "LR+ = Sensibilidad / (1 - Especificidad); LR- = (1 - Sensibilidad) / Especificidad."),
                card("Según la regla práctica de McGee, ¿cuánto cambia la probabilidad postest un LR+ de 2, 5 y 10?", "Incrementa la probabilidad absoluta aproximadamente en +15 %, +30 % y +45 % respectivamente (en rangos pretest de 10–90 %)."),
                card("¿Qué define el 'umbral terapéutico' en la toma de decisiones diagnósticas?", "La probabilidad de enfermedad por encima de la cual se justifica iniciar tratamiento directamente sin demorar con pruebas diagnósticas adicionales."),
                card("¿En qué consiste el sesgo cognitivo de cierre prematuro en Medicina Interna?", "Aceptar una hipótesis diagnóstica verosímil de forma anticipada y suspender la búsqueda de datos discordantes o diagnósticos alternativos."),
                card("¿Qué es el sesgo de 'momento diagnóstico' (diagnostic momentum) en un hospital?", "La tendencia a arrastrar y dar por definitiva una etiqueta diagnóstica tentativa asignada en un nivel previo (ej. urgencias) sin reevaluar la evidencia."),
                card("¿Qué diferencia al razonamiento del Sistema 1 frente al Sistema 2 en la teoría del proceso dual?", "Sistema 1 es rápido, intuitivo y automático por reconocimiento de patrones; Sistema 2 es lento, analítico y deliberado ante casos atípicos o complejos."),
                card("¿Qué significan las letras de la nemotecnia VINDICATE para diagnóstico diferencial?", "Vascular, Infeccioso/Inflamatorio, Neoplásico, Degenerativo/Drogas, Iatrogénico/Idiopático, Congénito, Autoinmune, Traumático y Endocrino-metabólico."),
                card("¿Qué diferencia a la navaja de Occam del dictamen de Hickam en Medicina Interna?", "Occam busca una sola enfermedad que explique todos los hallazgos (útil en jóvenes); Hickam recuerda que un paciente mayor puede tener varias enfermedades simultáneas."),
                card("Según la NOM-004-SSA3-2012, ¿a quién pertenece el expediente clínico y cuántos años mínimos debe conservarse?", "Es propiedad de la institución o prestador de servicios (los datos confidenciales pertenecen al paciente) y debe conservarse mínimo 5 años desde el último acto médico."),
                card("¿Qué excepción contempla la NOM-004-SSA3-2012 para actuar sin carta de consentimiento informado previa?", "Urgencia médica con riesgo inminente para la vida o función cuando el paciente no puede consentir y no hay representante, dejando constancia firmada por dos médicos."),
                card("¿Cómo debe corregirse un error de escritura en una nota del expediente clínico conforme a la NOM-004?", "Nunca usar corrector ni tachaduras ilegibles; se deja trazabilidad clara o se redacta una nota aclaratoria fechada, con hora, nombre, cédula y firma."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 54 años con dolor torácico atípico tiene una probabilidad pretest de 20 % de síndrome coronario agudo. Se realiza una prueba con LR+ = 5 y resulta positiva. ¿Cuál es la probabilidad postest aproximada mediante la regla de McGee?",
                    [
                        "Aproximadamente 50 % (incremento cercano a +30 % sobre el 20 % basal)",
                        "Exactamente 95 % porque toda prueba positiva confirma el diagnóstico",
                        "Permanece en 20 % porque el LR+ solo modifica la especificidad",
                        "Disminuye a 5 % porque el valor predictivo es inverso al LR+",
                    ],
                    0,
                    "Un LR+ de 5 incrementa la probabilidad absoluta en torno a +30 % en probabilidades intermedias (cálculo exacto por momios: odds 0.25 × 5 = 1.25 -> 55.6 %).",
                ),
                preg(
                    "Un paciente de 62 años llega a urgencias con tos y fiebre; tras ver una radiografía con 'infiltrado basal' en el triage, el residente diagnostica neumonía e ignora que el paciente presenta taquicardia de 128 lpm, asimetría de pantorrilla izquierda y dímero D muy elevado. ¿Qué sesgo cognitivo explica principalmente este error?",
                    [
                        "Sesgo de memoria retrógrada",
                        "Sesgo de cierre prematuro asociado a anclaje en el hallazgo radiográfico inicial",
                        "Sesgo de publicación científica",
                        "Efecto Hawthorne de observación clínica",
                    ],
                    1,
                    "Fijarse en el infiltrado basal (anclaje) y suspender la evaluación ante datos discordantes que apuntan a TEP constituye cierre prematuro.",
                ),
                preg(
                    "Durante el pase de visita, una residente presenta a una paciente hospitalizada desde hace 4 días por 'gastroenteritis viral' diagnosticada en otro hospital; nadie ha cuestionado el diagnóstico pese a ictericia progresiva e hipoglucemia. ¿Cómo se denomina este sesgo específico?",
                    [
                        "Sesgo de disponibilidad inversa",
                        "Sesgo de espectro de severidad",
                        "Momento diagnóstico (diagnostic momentum)",
                        "Sesgo de tiempo inmortal",
                    ],
                    2,
                    "El momento diagnóstico ocurre cuando una etiqueta tentativa adquiere inercia institucional y se perpetúa sin reevaluación crítica.",
                ),
                preg(
                    "Una prueba rápida para descartar una infección grave tiene sensibilidad de 95 % y especificidad de 50 %. ¿Cuál es su razón de verosimilitud negativa (LR-) y su principal utilidad clínica?",
                    [
                        "LR- = 1.9; sirve exclusivamente para confirmar la enfermedad",
                        "LR- = 0.50; produce un cambio mínimo casi inútil",
                        "LR- = 2.0; duplica la probabilidad si sale negativa",
                        "LR- = 0.10; un resultado negativo reduce potentemente la probabilidad (útil para descartar)",
                    ],
                    3,
                    "LR- = (1 - 0.95) / 0.50 = 0.05 / 0.50 = 0.10, lo que disminuye la probabilidad aprox. -45 % y convierte un negativo en herramienta potente de descarte.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones exige OBLIGATORIAMENTE recabar una carta de consentimiento informado específica según la NOM-004-SSA3-2012?",
                    [
                        "Colocación programada de catéter venoso central y realización de toracocentesis diagnóstica",
                        "Toma de signos vitales matutinos por enfermería",
                        "Solicitud de biometría hemática y química sanguínea periférica",
                        "Realización de electrocardiograma de superficie de 12 derivaciones",
                    ],
                    0,
                    "La NOM-004-SSA3-2012 exige consentimiento informado escrito para procedimientos diagnósticos o terapéuticos con riesgo inherente e ingreso hospitalario.",
                ),
                preg(
                    "En la construcción del diagnóstico diferencial de un adulto mayor con síndrome confusional y fiebre sin foco evidente, ¿cuál es el orden correcto de priorización clínica?",
                    [
                        "Listar únicamente enfermedades raras autoinmunes antes que infecciones comunes",
                        "Integrar probabilidad pretest con potencial letalidad ('must-not-miss') y causas reversibles (infección, fármacos, metabólico)",
                        "Elegir un único diagnóstico y evitar registrar diferenciales para no confundir la nota",
                        "Ordenar los diagnósticos estrictamente por el costo de las pruebas confirmatorias",
                    ],
                    1,
                    "El diagnóstico diferencial prioriza simultáneamente lo más probable, lo potencialmente mortal si se omite (meningitis, sepsis, hipoglucemia) y lo reversible.",
                ),
                preg(
                    "Un paciente hospitalizado solicita una copia del resumen clínico de su expediente para pedir una segunda opinión. Conforme a la NOM-004-SSA3-2012, ¿cuál es la respuesta jurídicamente correcta?",
                    [
                        "Negar el resumen porque el expediente y toda su información pertenecen exclusivamente al médico tratante",
                        "Entregarle el expediente físico original para que se lo lleve definitivamente a casa",
                        "Proporcionar un resumen clínico por escrito previa solicitud del paciente, conservando la institución el expediente original por al menos 5 años",
                        "Exigir una orden judicial penal antes de entregar cualquier dato de salud al propio titular",
                    ],
                    2,
                    "La institución es propietaria y custodia del expediente físico (mínimo 5 años), pero el paciente tiene derecho legal a recibir un resumen clínico escrito.",
                ),
                preg(
                    "¿Qué pregunta de metacognición durante el pase de visita constituye la herramienta más eficaz contra el sesgo de confirmación y el cierre prematuro?",
                    [
                        "'¿Qué estudio más caro podemos pedir hoy para tranquilizarnos?'",
                        "'¿Podemos dar de alta al paciente si ya cedió la fiebre esta mañana?'",
                        "'¿Quién firmó la nota de ingreso en urgencias?'",
                        "'¿Qué hallazgos clínicos o paraclínicos NO encajan con nuestro diagnóstico principal y qué entidad letal podríamos estar pasando por alto?'",
                    ],
                    3,
                    "Forzar la búsqueda explícita de datos discordantes y amenazas vitales activa el Sistema 2 y neutraliza el sesgo de confirmación.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R1: rompiendo el momento diagnóstico en disnea aguda",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en piso a un varón de 58 años ingresado desde urgencias con etiqueta de 'EPOC exacerbado'. El paciente fuma poco, niega esputo purulento, pero refiere disnea súbita y dolor pleurítico derecho tras un viaje en autobús de 14 horas hace 3 días. Tiene FC 118 lpm, FR 26 rpm, SpO2 89 % aire ambiente, campos pulmonares limpios sin sibilancias y discreto edema asimétrico en pierna derecha. ¿Cuál es tu acción diagnóstica inicial?",
                        "opciones": [
                            {"t": "Mantener el diagnóstico de EPOC exacerbado y añadir solo nebulizaciones con salbutamol para no contradecir a urgencias", "ok": False, "ir": "n1", "fb": "Caíste en momento diagnóstico y cierre prematuro: la ausencia de sibilancias, inicio súbito, viaje prolongado y edema asimétrico contradicen EPOC."},
                            {"t": "Hacer una pausa diagnóstica, desechar el anclaje previo, calcular probabilidad pretest de TEP (Wells alta) y planificar angio-TC pulmonar tras estabilizar oxigenación", "ok": True, "ir": "n2", "fb": "Excelente uso del Sistema 2: detectaste hallazgos discordantes, neutralizaste el sesgo heredado y reestimaste la probabilidad pretest de un diagnóstico letal."},
                            {"t": "Solicitar únicamente espirometría ambulatoria y esperar evolución 48 horas", "ok": False, "ir": "n1", "fb": "Peligroso: retrasar el abordaje de una probable tromboembolia pulmonar aguda con hipoxemia pone en riesgo la vida del paciente."},
                        ],
                    },
                    "n2": {
                        "texto": "Tu compañero propone solicitar primero un dímero D antes de la angio-TC porque 'así descartamos TEP sin irradiarlo'. Considerando que la probabilidad pretest por escala de Wells es alta (>50 %), ¿qué le respondes desde el razonamiento bayesiano?",
                        "opciones": [
                            {"t": "Que en probabilidad pretest alta un dímero D negativo NO baja la probabilidad postest debajo del umbral de descarte y solo retrasa el estudio definitivo (angio-TC)", "ok": True, "ir": "n3", "fb": "Razonamiento bayesiano impecable: el dímero D tiene utilidad de descarte únicamente en probabilidad pretest baja o intermedia, nunca en alta."},
                            {"t": "Que tiene razón porque el dímero D tiene 100 % de especificidad en todos los escenarios", "ok": False, "ir": "n2", "fb": "Incorrecto: el dímero D tiene alta sensibilidad pero muy baja especificidad, y en pretest alto no excluye TEP de forma segura."},
                            {"t": "Que mejor pidan dímero D y, si sale positivo, traten sin confirmar con imagen en ningún caso", "ok": False, "ir": "n2", "fb": "Un dímero D positivo tiene bajo LR+ y no confirma TEP por sí solo; en pretest alto se debe confirmar directamente con angio-TC (o anticoagular empíricamente mientras se realiza)."},
                        ],
                    },
                    "n3": {
                        "texto": "La angio-TC confirma TEP segmentaria bilateral sin disfunción ventricular derecha y decides iniciar anticoagulación y actualizar el expediente. Además, el paciente requerirá un procedimiento con contraste adicional por hallazgo incidental. ¿Cómo documentas correctamente conforme a la NOM-004-SSA3-2012?",
                        "opciones": [
                            {"t": "Tachar con corrector la nota previa de urgencias para borrar el diagnóstico de EPOC y escribir encima 'TEP'", "ok": False, "ir": "n3", "fb": "Grave falta médico-legal: la NOM-004 prohíbe tachaduras, corrector o alteración retroactiva del expediente."},
                            {"t": "Anotar únicamente 'se agrega enoxaparina' sin signos vitales, fecha ni cédula profesional", "ok": False, "ir": "n3", "fb": "Incumple la NOM-004: las notas de evolución deben contener fecha, hora, signos vitales, razonamiento clínico completo, plan y firma con cédula."},
                            {"t": "Redactar nota de evolución completa con fecha, hora, signos vitales, análisis SOAP justificando el cambio diagnóstico, firma/cédula y recabar consentimiento informado escrito con dos testigos para el procedimiento de riesgo", "ok": True, "ir": "fin", "fb": "Documentación íntegra y legalmente sólida conforme a la NOM-004-SSA3-2012."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. Rompiste un cierre prematuro heredado, aplicaste probabilidad pretest y umbrales bayesianos correctamente y aseguraste cumplimiento estricto de la NOM-004-SSA3-2012.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle_popup.php?codigo=5272787"},
                {"nombre": "National Academies of Sciences, Engineering, and Medicine — Improving Diagnosis in Health Care", "anio": 2015, "url": "https://nap.nationalacademies.org/catalog/21794/improving-diagnosis-in-health-care"},
                {"nombre": "PubMed — Simplifying Likelihood Ratios (McGee S, J Gen Intern Med)", "anio": 2002, "url": "https://pubmed.ncbi.nlm.nih.gov/12110078/"},
                {"nombre": "AHRQ — Diagnostic Safety and Cognitive Bias Mitigation Primer", "anio": 2024, "url": "https://psnet.ahrq.gov/primer/diagnostic-errors"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b1-estudios-basicos",
            "numero": 2,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Interpretación sistemática de estudios básicos",
            "subtitulo": "Biometría hemática, química sanguínea, pruebas de función hepática, EGO, gases arteriales y electrocardiograma básico",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Biometría hemática e IPR, factor R hepático, cilindros en EGO, gasometría 5 pasos y ECG sistemático",
            "preguntaInicial": "Un paciente hospitalizado presenta hemoglobina de 8.4 g/dL, VCM 106 fL, ALT 420 U/L, FA 110 U/L, cilindros granulosos marrones en orina y un ECG con QTc de 535 ms: ¿cómo interpretas sistemáticamente cada estudio sin pasar por alto una urgencia oculta?",
            "resumen": {
                "intro": "Cada mañana en el pase de visita de Medicina Interna revisarás decenas de biometrías hemáticas, químicas sanguíneas, pruebas hepáticas, exámenes de orina, gasometrías y electrocardiogramas. Mirar únicamente los valores marcados con asterisco en rojo conduce a diagnósticos incompletos y a omitir alteraciones potencialmente mortales con cifras 'casi normales'. Esta lección te entrega un método sistemático, reproducible y fisiopatológico para extraer todo el valor diagnóstico de los seis estudios básicos fundamentales del internista de primer año.",
                "secciones": [
                    {
                        "titulo": "Biometría hemática: índices eritrocitarios, reticulocitos y frotis periférico",
                        "rotulos": [
                            "Clasificación por VCM y RDW",
                            "Índice reticulocitario",
                            "Serie blanca y plaquetas",
                            "Hallazgos críticos en frotis",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-estudios",
                            "Lectura sistemática de biometría hemática, pruebas hepáticas, sedimento urinario, gasometría y ECG.",
                        ),
                        "puntos": [
                            "El abordaje de toda anemia inicia combinando el Volumen Corpuscular Medio (VCM) y la amplitud de distribución eritrocitaria (ADE o RDW). Un VCM <80 fL (microcítica) orienta a ferropenia (RDW elevada), talasemia (RDW normal con eritrocitos altos), anemia de enfermedad crónica o sideroblástica; un VCM de 80–100 fL (normocítica) apunta a pérdida aguda, enfermedad crónica, insuficiencia renal o hemólisis; y un VCM >100 fL (macrocítica) obliga a distinguir causas megaloblásticas (déficit de vitamina B12 o folatos) de no megaloblásticas (alcoholismo, hepatopatía, hipotiroidismo, mielodisplasia o reticulocitosis marcada).",
                            "El recuento de reticulocitos diferencia si la médula ósea responde adecuadamente o falla en producir eritrocitos. Sin embargo, el porcentaje bruto engaña cuando el hematocrito está bajo, por lo que debe calcularse el Índice de Producción Reticulocitaria (IPR = [% reticulocitos × Hto paciente / 45] / factor de maduración según Hto): un IPR >=2 indica anemia regenerativa (hemólisis o sangrado agudo reciente), mientras que un IPR <2 revela respuesta medular insuficiente (déficit nutricional, infiltración, aplasia o enfermedad renal/crónica).",
                            "En la serie blanca, la neutrofilia con desviación a la izquierda (bandas >10 %, metamielocitos, granulaciones tóxicas) sugiere infección bacteriana aguda o inflamación intensa, mientras que la linfocitosis persistente en mayores de 60 años obliga a descartar leucemia linfocítica crónica y la eosinofilia marcada (>1,500/µL) orienta a parásitos, fármacos (DRESS) o vasculitis. Ante trombocitopenia aislada sin sangrado, descarta siempre pseudotrombocitopenia por aglutinación dependiente de EDTA solicitando frotis y recuento en tubo con citrato.",
                            "El frotis de sangre periférica aporta diagnósticos de urgencia que ningún analizador automatizado sustituye. La presencia de esquistocitos (>1 % por campo) junto con trombocitopenia y anemia hemolítica constituye una emergencia hematológica por microangiopatía trombótica (PTT, SHU, CID); los neutrófilos hipersegmentados confirman anemia megaloblástica; los esferocitos señalan hemólisis autoinmune o esferocitosis hereditaria; y los blastos circulantes con bicitopenia o hiperleucocitosis exigen valoración hematológica inmediata por leucemia aguda.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 36 años con Hb 8.1 g/dL, Hto 25 %, VCM 72 fL, RDW 19.5 % y reticulocitos 1.0 % (factor maduración 2.0). ¿Cuál es el IPR y qué patrón diagnóstico integra?",
                            "respuesta": "IPR = (1.0 × 25 / 45) / 2.0 = 0.28 (<2). Integra anemia microcítica, heterogénea (RDW alta) e hipoproliferativa, patrón clásico de anemia ferropénica (confirmar con ferritina sérica).",
                        },
                    },
                    {
                        "titulo": "Química sanguínea y pruebas de función hepática: patrón y síntesis",
                        "rotulos": [
                            "Glucosa y relación BUN/Cr",
                            "Daño vs función hepática",
                            "Factor R hepatocelular/colestásico",
                            "Claves enzimáticas específicas",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-ecg-lab",
                            "Integración visual de patrones de laboratorio hepático, renal, gasometría y electrocardiograma básico.",
                        ),
                        "puntos": [
                            "En la química sanguínea básica, la glucemia siempre debe contextualizarse con el estado de ayuno y la HbA1c, recordando que una hipoglucemia (<70 mg/dL, y crítica <54 mg/dL) es una emergencia neurológica inmediata. En la evaluación renal, la creatinina sérica sola subestima el daño en ancianos o desnutridos con baja masa muscular (siempre estima TFGe por CKD-EPI sin factor racial); una relación BUN/creatinina >20:1 sugiere azoemia prerrenal, hemorragia digestiva alta o catabolismo aumentado, mientras que <15:1 orienta a lesión renal intrínseca como necrosis tubular aguda.",
                            "Un error habitual en primer año es llamar 'pruebas de función hepática' a las transaminasas sin distinguir lesión de función. La AST, ALT, fosfatasa alcalina (FA) y GGT reflejan daño hepatocelular o canalicular, NO capacidad funcional; la verdadera función de síntesis del hígado se evalúa con la albúmina sérica (vida media ~20 días, marcador de cronicidad), el tiempo de protrombina/INR (vida media de factor VII ~6 horas, marcador sensible de falla hepática aguda si no corrige con vitamina K) y la depuración de bilirrubina.",
                            "Ante elevación de enzimas hepáticas, calcula el factor R = (ALT / LSN de ALT) ÷ (FA / LSN de FA) para clasificar el patrón de lesión: un factor R >=5 define patrón hepatocelular (hepatitis viral, fármacos/DILI, isquemia hepática, autoinmune); un factor R <=2 define patrón colestásico (obstrucción biliar, colangitis biliar primaria, fármacos colestásicos, infiltración); y un valor entre 2 y 5 indica patrón mixto. Para confirmar el origen hepático de una FA elevada (frente a origen óseo o placentario), solicita GGT o 5'-nucleotidasa.",
                            "La magnitud y proporción de las enzimas acotan rápidamente el diagnóstico: elevaciones extremas de transaminasas (>1,000 U/L) apuntan a hepatitis isquémica ('hígado de choque'), toxicidad por paracetamol o hepatitis viral aguda; un cociente AST/ALT >=2 con AST rara vez >300–400 U/L sugiere hepatopatía alcohólica (por déficit de piridoxal-5'-fosfato); y la hiperbilirrubinemia predominantemente indirecta con transaminasas normales obliga a investigar hemólisis o síndrome de Gilbert antes de solicitar estudios biliares complejos.",
                        ],
                    },
                    {
                        "titulo": "Examen general de orina (EGO) y lectura del sedimento urinario",
                        "rotulos": [
                            "Tira reactiva y trampas",
                            "Proteinuria y hematuria",
                            "Cilindros diagnósticos",
                            "Bacteriuria y cristales",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-estudios",
                            "Correlación clínica entre los hallazgos de la tira reactiva, los cilindros urinarios y el diagnóstico nefrológico.",
                        ),
                        "puntos": [
                            "El examen general de orina funciona como una 'biopsia renal líquida' económica y de alto rendimiento cuando se lee de forma sistemática. En la tira reactiva, la densidad urinaria orienta sobre la capacidad de concentración tubular y el estado de volemia (1.005 en diuresis acuosa vs >1.025 en deshidratación o presencia de contraste/glucosa), mientras que el pH urinario es clave en acidosis metabólica (un pH >5.5 pese a acidemia sugiere acidosis tubular renal distal) y en litiasis urinaria.",
                            "Presta especial atención a dos trampas clásicas de la tira reactiva: primero, la almohadilla de 'sangre' detecta actividad peroxidasa del grupo hemo, por lo que resulta positiva en hematuria verdadera, hemoglobinuria y mioglobinuria; si la tira marca sangre intensa (+++) pero el microscopio muestra 0–2 eritrocitos por campo, sospecha rabdomiólisis o hemólisis intravascular. Segundo, la tira de proteínas detecta principalmente albúmina y puede pasar por alto cadenas ligeras de mieloma múltiple (proteinuria de Bence-Jones), que requieren relación proteína/creatinina o inmunofijación.",
                            "El sedimento microscópico define el compartimento renal lesionado mediante los cilindros formados sobre matriz de proteína de Tamm-Horsfall: los cilindros hialinos pueden aparecer en sujetos sanos o estados prerrenales; los cilindros granulosos marrones ('lodosos') con células epiteliales tubulares confirman necrosis tubular aguda; los cilindros eritrocitarios y eritrocitos dismórficos (acantocitos) son patognomónicos de glomerulonefritis; los cilindros leucocitarios sugieren pielonefritis o nefritis intersticial aguda (eosinofiluria no es indispensable); y los cilindros céreos o anchos indican enfermedad renal crónica avanzada.",
                            "La positividad combinada de esterasa leucocitaria y nitritos apoya infección urinaria por enterobacterias reductoras de nitratos (como E. coli), aunque bacterias grampositivas como Enterococcus o Pseudomonas no producen nitritos. Jamás trates con antibióticos una bacteriuria asintomática solo por un EGO alterado en ancianos o portadores de sonda vesical (las excepciones estrictas son embarazo y procedimientos urológicos con sangrado mucoso esperado), pues fomenta resistencia bacteriana e infección por Clostridioides difficile.",
                        ],
                    },
                    {
                        "titulo": "Gasometría arterial: regla de los 5 pasos y evaluación de la oxigenación",
                        "rotulos": [
                            "Validación y paso 1 (pH)",
                            "Paso 2 y 3 (primario/compensación)",
                            "Paso 4 (AG y delta-delta)",
                            "Paso 5 (PaO2/FiO2 y A-a)",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-ecg-lab",
                            "Algoritmo estructurado en 5 pasos para la interpretación integral de la gasometría arterial e intercambio gaseoso.",
                        ),
                        "puntos": [
                            "Antes de interpretar una gasometría verifica que sea arterial (pulso, correlación con SpO2) y comprueba su consistencia interna con la ecuación de Henderson modificada ([H+] = 24 × PaCO2 / HCO3, donde pH 7.40 equivale a [H+] 40 nmol/L). En el Paso 1 clasifica el pH: <7.35 indica acidemia y >7.45 indica alcalemia; recuerda que un pH normal (7.35–7.45) NO descarta un trastorno ácido-base, pues puede ocultar un trastorno mixto perfectamente contrapuesto o una compensación crónica muy eficaz.",
                            "En el Paso 2 determina el trastorno primario observando qué componente (PaCO2 normal 35–45 mmHg o HCO3 normal 22–26 mEq/L) se mueve en la dirección que explica el pH. En el Paso 3 evalúa si la respuesta compensadora es adecuada: en acidosis metabólica aplica la fórmula de Winter (PaCO2 esperada = 1.5 × HCO3 + 8 ± 2); en acidosis respiratoria aguda el HCO3 sube 1 mEq/L por cada 10 mmHg que aumenta la PaCO2, mientras que en la crónica sube 3.5–4 mEq/L por cada 10 mmHg; cualquier desviación fuera del rango esperado revela un segundo trastorno primario simultáneo.",
                            "En el Paso 4 calcula siempre la brecha aniónica (AG = Na - [Cl + HCO3], normal 8–12 mEq/L) incluso cuando el pH sea normal, y corrígela por albúmina sumando 2.5 mEq/L por cada 1 g/dL de albúmina por debajo de 4.0 g/dL. Si existe acidosis metabólica con brecha aniónica elevada (AG >12), calcula inmediatamente la relación delta-delta (ΔAG / ΔHCO3) para desenmascarar acidosis hiperclorémica o alcalosis metabólica ocultas (lo cual profundizarás en la siguiente lección).",
                            "En el Paso 5 analiza el intercambio gaseoso calculando el cociente PaO2/FiO2 (normal >400 mmHg; <300 mmHg define hipoxemia significativa/SDRA según criterios de Berlín) y el gradiente alveolo-arterial de oxígeno [P(A-a)O2 = PAO2 - PaO2, donde PAO2 = FiO2 × (Patm - 47) - (PaCO2 / 0.8), ajustando a la presión barométrica local como ~585 mmHg en Ciudad de México]. Un gradiente A-a normal en hipoxemia señala hipoventilación alveolar pura o baja FiO2, mientras que un gradiente elevado indica alteración V/Q, cortocircuito (shunt) o trastorno de difusión.",
                        ],
                        "ejercicio": {
                            "pregunta": "Gasometría arterial en urgencias: pH 7.26, PaCO2 24 mmHg, HCO3 10 mEq/L, Na 138, Cl 102, albúmina 4.0 g/dL. Aplica los pasos 1 a 4.",
                            "respuesta": "1) Acidemia (pH 7.26); 2) Acidosis metabólica primaria (HCO3 10); 3) Winter: PaCO2 esperada = 1.5(10) + 8 ± 2 = 21–25 mmHg (PaCO2 real 24 -> compensación respiratoria adecuada); 4) AG = 138 - (102 + 10) = 26 mEq/L (elevada); ΔAG/ΔHCO3 = (26-12)/(24-10) = 14/14 = 1.0 -> acidosis metabólica de brecha aniónica elevada pura.",
                        },
                    },
                    {
                        "titulo": "Electrocardiograma básico sistemático en 7 pasos para piso y urgencias",
                        "rotulos": [
                            "Técnica, frecuencia y ritmo",
                            "Eje eléctrico e intervalos",
                            "QTc e hipertrofias",
                            "Isquemia, lesión y necrosis",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-ecg-lab",
                            "Secuencia sistemática de lectura electrocardiográfica en 7 pasos para detectar arritmias, QTc prolongado e isquemia.",
                        ),
                        "puntos": [
                            "Todo ECG debe leerse con una secuencia rígida que impida omitir hallazgos sutiles por centrarse solo en el segmento ST. Paso 1 (Técnica): verifica velocidad estándar de 25 mm/s, voltaje de 10 mm/mV y correcta colocación de electrodos (onda P y QRS negativos en aVR; una P positiva en aVR con inversión en DI sugiere intercambio de cables de brazos). Paso 2 y 3 (Frecuencia y Ritmo): en ritmo regular divide 300 entre cuadros grandes (o 1,500 entre cuadros pequeños); en ritmo irregular multiplica los complejos de 6 segundos por 10; confirma ritmo sinusal verificando onda P positiva en DI, DII y aVF precediendo de forma constante a cada QRS.",
                            "Paso 4 (Eje eléctrico): evalúa la polaridad neta del QRS en DI y aVF; si ambas son positivas, el eje está entre 0° y +90° (normal es de -30° a +90°); si DI es positiva y aVF negativa, mira DII (positiva en DII aún es normal hasta -30°, negativa indica desviación izquierda). Paso 5 (Intervalos): mide el PR (normal 120–200 ms; >200 ms bloqueo AV de primer grado; <120 ms con onda delta sugiere preexcitación/WPW) y la duración del QRS (normal <120 ms; >=120 ms indica bloqueo de rama derecha o izquierda, ritmo ventricular o toxicidad/hiperkalemia).",
                            "Nunca omitas calcular el intervalo QT corregido (QTc = QT / √RR por Bazett, o fórmula de Fridericia en taquicardia/bradicardia), normal <450 ms en varones y <460 ms en mujeres: un QTc >500 ms (o incremento >60 ms respecto al basal) conlleva riesgo inminente de taquicardia ventricular polimórfica en entorchado (Torsades de Pointes), obligando a suspender fármacos prolongadores del QT (ondansetrón, haloperidol, macrólidos, fluoroquinolonas) y corregir potasio y magnesio. En el Paso 6 busca crecimiento auricular e hipertrofia ventricular izquierda (Sokolow-Lyon: S en V1 + R en V5/V6 >=35 mm; o criterios de Cornell).",
                            "En el Paso 7 analiza metódicamente la repolarización y necrosis por territorios anatómicos contiguos (inferior DII/DIII/aVF; anterior V1–V4; lateral DI/aVL/V5–V6; posterior depresión ST en V1–V3 con R alta -> confirmar con V7–V9). Distingue elevación del segmento ST en punto J en al menos dos derivaciones contiguas (lesión transmural/IAMCEST, o pericarditis si es difusa cóncava con depresión del PR), depresión horizontal/descendente del ST o inversión simétrica profunda de ondas T (isquemia subendocárdica, patrón de Wellens) y ondas Q patológicas (>=40 ms y >=25 % de la R siguiente).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Valores pivote de los 6 estudios básicos del internista R1",
                    "columnas": ["Estudio", "Parámetro / Fórmula clave", "Interpretación operativa inmediata"],
                    "filas": [
                        ["Biometría hemática", "IPR = (%Ret × Hto/45) / factor", "IPR <2 hipoproliferativa; IPR >=2 regenerativa (hemólisis/sangrado)"],
                        ["PFH", "Factor R = (ALT/LSN) ÷ (FA/LSN)", "R >=5 hepatocelular; R <=2 colestásico; síntesis = INR + albúmina"],
                        ["Química renal", "Relación BUN / Creatinina", ">20:1 prerrenal o HDA; <15:1 lesión renal intrínseca (NTA)"],
                        ["EGO / Sedimento", "Cilindros y sangre en tira", "Granulosos = NTA; eritrocitarios = GN; sangre(+) sin eritrocitos = mioglobina/Hb"],
                        ["Gasometría / ECG", "Winter / QTc", "PaCO2 = 1.5×HCO3 + 8 ± 2 | QTc >500 ms = alto riesgo Torsades"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir la revisión del frotis periférico ante anemia hemolítica con trombocitopenia y pasar por alto esquistocitos de una microangiopatía trombótica (PTT).",
                    "Prescribir haloperidol, ondansetrón o azitromicina sin haber calculado el QTc en un paciente con intervalo >500 ms o hipokalemia/hipomagnesemia.",
                    "Concluir que 'la función hepática está normal' mirando solo transaminasas en un paciente con cirrosis o falla hepática aguda que tiene INR prolongado y albúmina baja.",
                    "Iniciar antibióticos por una bacteriuria asintomática en un adulto mayor sin síntomas urinarios ni indicaciones especiales.",
                ],
                "perlas": [
                    "Ante trombocitopenia aislada sin petequias ni sangrado, descarta primero pseudotrombocitopenia por EDTA repitiendo el conteo en tubo con citrato.",
                    "Una elevación aislada de fosfatasa alcalina requiere confirmar origen hepatobiliar con GGT antes de atribuirla a colestasis.",
                    "Un pH arterial normal (7.35–7.45) nunca descarta trastorno ácido-base: revisa siempre PaCO2, HCO3 y brecha aniónica corregida por albúmina.",
                    "En el ECG, una onda P positiva en aVR con complejo invertido en DI casi siempre señala inversión de cables de miembros superiores, no dextrocardia.",
                    "En hipoxemia con gradiente A-a normal piensa en hipoventilación (sobredosis de opioides, debilidad neuromuscular) más que en patología parenquimatosa.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección dominaremos la lectura sistemática de los seis estudios básicos que definen cada guardia de Medicina Interna: biometría hemática, química y pruebas hepáticas, examen de orina, gasometría arterial y electrocardiograma.",
                "puentes": [
                    "Iniciemos con la biometría hemática completa, yendo más allá de la hemoglobina mediante VCM, RDW, índice reticulocitario y frotis periférico.",
                    "Pasemos a la química sanguínea y las pruebas hepáticas para separar con precisión daño celular, patrón colestásico con factor R y verdadera función de síntesis.",
                    "A continuación revisaremos el examen general de orina y el sedimento microscópico, una ventana directa al glomérulo y al túbulo renal.",
                    "Después aplicaremos la regla de los cinco pasos en gasometría arterial para no perder nunca un trastorno mixto ni una alteración del intercambio gaseoso.",
                    "Concluiremos con el método en siete pasos para leer cualquier electrocardiograma con seguridad, prestando especial atención al QTc y a la isquemia.",
                ],
                "cierre": "Cuando lees cada estudio básico con un método ordenado en lugar de cazar asteriscos aislados, conviertes pruebas cotidianas en herramientas diagnósticas de precisión quirúrgica.",
            },
            "tarjetas": [
                card("En el estudio de anemia, ¿qué diferencia un Índice de Producción Reticulocitaria (IPR) >=2 frente a <2?", "IPR >=2 indica respuesta medular regenerativa (hemólisis o sangrado agudo); IPR <2 indica anemia hipoproliferativa por falla de producción medular."),
                card("¿Qué hallazgo en frotis periférico junto con trombocitopenia y anemia hemolítica constituye una emergencia hematológica?", "La presencia de esquistocitos (>1 % por campo), sugestiva de microangiopatía trombótica como púrpura trombocitopénica trombótica (PTT) o CID."),
                card("¿Cómo se descarta pseudotrombocitopenia por EDTA ante plaquetas bajas sin sangrado?", "Revisando el frotis periférico (agregados plaquetarios) y repitiendo la biometría hemática en un tubo con citrato de sodio."),
                card("¿Qué parámetros de laboratorio miden la verdadera función de síntesis hepática frente al daño celular?", "Albúmina sérica, tiempo de protrombina/INR y depuración de bilirrubina; AST, ALT, FA y GGT solo reflejan lesión hepatocelular o canalicular."),
                card("¿Cómo se interpreta el factor R = (ALT/LSN) ÷ (FA/LSN) en lesiones hepáticas?", "R >=5 indica patrón hepatocelular; R <=2 patrón colestásico; entre 2 y 5 patrón mixto."),
                card("¿Qué sugiere un cociente AST/ALT >=2 con elevación moderada de transaminasas (<400 U/L)?", "Hepatopatía alcohólica (debido al agotamiento de piridoxal-5'-fosfato que limita preferentemente la actividad de ALT)."),
                card("En el EGO, ¿qué sospechas si la tira reactiva muestra sangre (+++) pero el sedimento reporta 0 eritrocitos por campo?", "Hemoglobinuria (hemólisis intravascular) o mioglobinuria (rabdomiólisis), pues la tira detecta actividad peroxidasa del grupo hemo."),
                card("¿Qué diagnóstico nefrológico orientan los cilindros granulosos marrones ('lodosos') frente a los cilindros eritrocitarios?", "Los granulosos marrones orientan a necrosis tubular aguda (NTA); los cilindros eritrocitarios y acantocitos orientan a glomerulonefritis."),
                card("¿Cuál es la secuencia de la regla de los 5 pasos para interpretar una gasometría arterial?", "1) pH (acidemia/alcalemia), 2) trastorno primario, 3) compensación esperada, 4) brecha aniónica corregida y delta-delta, 5) oxigenación (PaO2/FiO2 y gradiente A-a)."),
                card("¿Cómo cambia el HCO3 en acidosis respiratoria aguda frente a crónica por cada 10 mmHg de aumento de PaCO2?", "Sube aprox. 1 mEq/L en acidosis respiratoria aguda y 3.5–4 mEq/L en acidosis respiratoria crónica por compensación renal."),
                card("¿Qué valores de intervalo PR, QRS y QTc se consideran normales en el ECG de superficie?", "PR 120–200 ms, QRS <120 ms y QTc <450 ms en varones o <460 ms en mujeres (>500 ms alto riesgo de Torsades de Pointes)."),
                card("¿Qué indica un gradiente alveolo-arterial de oxígeno P(A-a)O2 normal en un paciente con hipoxemia?", "Hipoventilación alveolar pura (ej. depresión del centro respiratorio por opioides o debilidad neuromuscular) o disminución de la FiO2 inspirada."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 59 años ingresa con ictericia indolora de 3 semanas. Sus laboratorios reportan ALT 80 U/L (LSN 40), AST 70 U/L, fosfatasa alcalina 480 U/L (LSN 120), GGT 390 U/L y bilirrubina directa 7.4 mg/dL. ¿Cuál es el factor R y el patrón de lesión hepática?",
                    [
                        "Factor R = 4.0; patrón hepatocelular puro por hepatitis isquémica",
                        "Factor R = 0.5; patrón colestásico de origen hepatobiliar (confirmado por GGT elevada)",
                        "Factor R = 6.0; patrón mixto de origen óseo",
                        "Factor R = 2.5; patrón de hemólisis intravascular",
                    ],
                    1,
                    "ALT/LSN = 80/40 = 2; FA/LSN = 480/120 = 4; Factor R = 2/4 = 0.5 (<=2 = patrón colestásico). La GGT elevada confirma origen hepatobiliar.",
                ),
                preg(
                    "Una mujer de 68 años con diabetes e hipertensión ingresa por sepsis urinaria y choque; tras 48 horas desarrolla creatinina de 3.2 mg/dL (basal 0.9), BUN 36 mg/dL y sedimento con abundantes cilindros granulosos marrones y células epiteliales tubulares. ¿Cuál es el diagnóstico más probable?",
                    [
                        "Glomerulonefritis rápidamente progresiva",
                        "Azoemia prerrenal pura reversible en 2 horas",
                        "Necrosis tubular aguda (NTA) isquémica/séptica",
                        "Nefrolitiasis bilateral no obstructiva",
                    ],
                    2,
                    "La relación BUN/Cr baja (~11:1) y los cilindros granulosos marrones ('lodosos') son hallazgos clásicos de necrosis tubular aguda.",
                ),
                preg(
                    "En un paciente asintomático sin hemorragias, la biometría hemática de rutina muestra plaquetas de 28,000/µL con Hb y leucocitos normales. ¿Cuál es el primer paso diagnóstico más costo-efectivo?",
                    [
                        "Transfundir de inmediato una aféresis plaquetaria profiláctica",
                        "Iniciar dexametasona 40 mg/día por sospecha de trombocitopenia inmune",
                        "Solicitar aspirado y biopsia de médula ósea de urgencia",
                        "Solicitar frotis de sangre periférica y repetir el recuento plaquetario en tubo con citrato para descartar pseudotrombocitopenia por EDTA",
                    ],
                    3,
                    "Antes de iniciar tratamientos o estudios invasivos ante trombocitopenia aislada asintomática se debe descartar pseudotrombocitopenia por aglutinación en EDTA.",
                ),
                preg(
                    "Un varón de 45 años rescatado tras permanecer inconsciente en el piso durante 18 horas presenta orina oscura color té, tira reactiva con sangre (+++) y examen microscópico con 0–1 eritrocitos por campo. ¿Qué entidad debes sospechar y confirmar de inmediato?",
                    [
                        "Rabdomiólisis con mioglobinuria (solicitar creatina cinasa sérica y electrolitos)",
                        "Cistitis hemorrágica bacteriana por E. coli",
                        "Litiasis ureteral izquierda sin obstrucción",
                        "Glomerulonefritis postestreptocócica clásica",
                    ],
                    0,
                    "Sangre intensamente positiva en tira reactiva sin eritrocitos en el sedimento indica mioglobinuria (rabdomiólisis) o hemoglobinuria.",
                ),
                preg(
                    "Recibes la siguiente gasometría arterial de un paciente con EPOC conocido que acude por somnolencia: pH 7.36, PaCO2 64 mmHg, HCO3 35 mEq/L. ¿Cuál es la interpretación correcta?",
                    [
                        "Gasometría completamente normal por tener pH dentro de rango",
                        "Acidosis respiratoria crónica compensada (elevación de HCO3 ~3.5–4 mEq/L por cada 10 mmHg de PaCO2)",
                        "Alcalosis metabólica primaria sin componente respiratorio",
                        "Acidosis metabólica con brecha aniónica elevada",
                    ],
                    1,
                    "La PaCO2 subió ~24 mmHg sobre 40; en compensación crónica el HCO3 esperado sube ~8.5–10 mEq/L (de 24 a ~33–34 mEq/L), explicando el pH cercano a lo normal.",
                ),
                preg(
                    "Al revisar el ECG de un paciente hospitalizado con neumonía que recibe levofloxacino y ondansetrón IV, observas ritmo sinusal a 60 lpm, PR 160 ms, QRS 90 ms y QT medido de 540 ms (RR = 1.0 s). ¿Cuál es la conducta inmediata más apropiada?",
                    [
                        "Mantener ambos fármacos porque la frecuencia cardiaca es normal",
                        "Añadir haloperidol profiláctico para evitar agitación nocturna",
                        "Reconocer QTc críticamente prolongado (540 ms, alto riesgo de Torsades), suspender fármacos prolongadores del QT, monitorizar telemetría y corregir K+ y Mg2+",
                        "Administrar adenosina 6 mg IV en bolo rápido",
                    ],
                    2,
                    "Con RR = 1.0 s, QTc = QT = 540 ms (>500 ms = peligro inminente de Torsades de Pointes); retirar desencadenantes y reponer K+/Mg2+ es urgente.",
                ),
                preg(
                    "Una paciente de 29 años con lupus eritematoso sistémico presenta edema palpebral, creatinina 1.9 mg/dL y sedimento urinario con cilindros eritrocitarios y acantocitos. ¿Qué compartimento renal está comprometido?",
                    [
                        "Vía urinaria baja (vejiga y uretra)",
                        "Vasculatura renal extrarrenal exclusivamente",
                        "Médula renal por necrosis papilar pura",
                        "Glomérulo renal (síndrome nefrítico / glomerulonefritis)",
                    ],
                    3,
                    "Los cilindros eritrocitarios y los eritrocitos dismórficos (acantocitos) son marcadores altamente específicos de sangrado de origen glomerular.",
                ),
                preg(
                    "En un paciente de 72 años con anemia macrocítica (Hb 8.2 g/dL, VCM 114 fL, IPR 0.4), leucopenia leve y trombocitopenia leve, el frotis reporta neutrófilos hipersegmentados y macroovalocitos. ¿Cuál es el diagnóstico más probable?",
                    [
                        "Anemia megaloblástica por deficiencia de vitamina B12 o ácido fólico",
                        "Anemia ferropénica crónica por sangrado oculto",
                        "Talasemia menor heterocigota",
                        "Anemia hemolítica autoinmune por anticuerpos calientes",
                    ],
                    0,
                    "Macrocitosis marcada (VCM >110 fL), pancitopenia hipoproliferativa (IPR <2), macroovalocitos y neutrófilos hipersegmentados definen anemia megaloblástica.",
                ),
            ],
            "caso": {
                "titulo": "Pase de visita R1: integrando laboratorios alterados y un ECG peligroso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evalúas en piso a una mujer de 64 años ingresada por ictericia, fatiga y malestar general tras iniciar un antibiótico combinado hace 2 semanas. Sus laboratorios muestran: ALT 480 U/L (LSN 40), FA 180 U/L (LSN 120), bilirrubina total 5.8 mg/dL, albúmina 3.9 g/dL e INR 1.9 (sin anticoagulantes). ¿Cómo clasificas su lesión hepática y su gravedad funcional?",
                        "opciones": [
                            {"t": "Patrón hepatocelular (factor R = 8.0) CON compromiso agudo de la función de síntesis hepática (INR 1.9), requiriendo vigilancia estrecha de falla hepática aguda y suspensión del fármaco sospechoso", "ok": True, "ir": "n2", "fb": "Análisis exacto: ALT/LSN = 12, FA/LSN = 1.5 -> R = 8 (>=5 hepatocelular), y el INR 1.9 refleja deterioro real de síntesis hepática (factor VII)."},
                            {"t": "Patrón colestásico puro con función hepática completamente intacta porque la albúmina es normal", "ok": False, "ir": "n1", "fb": "Incorrecto: el factor R es 8 (hepatocelular) y la albúmina tiene vida media larga (~20 días), por lo que en daño agudo el INR es el marcador sensible de disfunción."},
                            {"t": "Lesión ósea aislada sin relevancia clínica por tener FA discretamente elevada", "ok": False, "ir": "n1", "fb": "Error grave: hay elevación de ALT 12 veces el límite normal, hiperbilirrubinemia y coagulopatía hepática."},
                        ],
                    },
                    "n2": {
                        "texto": "Al día siguiente la paciente presenta oliguria con creatinina de 2.4 mg/dL (basal 0.8), BUN 26 mg/dL y un EGO con densidad 1.010, sangre (+), proteínas (+) y abundantes cilindros granulosos marrones en el sedimento. ¿Qué patrón renal integras?",
                        "opciones": [
                            {"t": "Infección urinaria baja simple tratable solo con nitrofurantoína", "ok": False, "ir": "n2", "fb": "Incorrecto: los cilindros granulosos marrones con elevación de creatinina señalan lesión tubular intrínseca, no cistitis."},
                            {"t": "Glomerulonefritis aguda porque cualquier traza de sangre en tira reactiva confirma daño glomerular", "ok": False, "ir": "n2", "fb": "Sin cilindros eritrocitarios ni acantocitos, la presencia predominante de cilindros granulosos lodosos no apunta a glomerulonefritis."},
                            {"t": "Lesión renal aguda intrínseca compatible con necrosis tubular aguda (relación BUN/Cr <15:1, orina isostenúrica y cilindros granulosos marrones)", "ok": True, "ir": "n3", "fb": "Correlación excelente entre química sanguínea y sedimento urinario: confirma NTA y obliga a evitar nefrotóxicos y ajustar dosis farmacológicas."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente refiere náusea intensa y la enfermera pregunta si puede administrar ondansetrón IV. Antes de aprobarlo, revisas su ECG sistemáticamente: ritmo sinusal 68 lpm, PR 170 ms, QRS 88 ms, QTc calculado de 538 ms (con K+ 3.1 mEq/L y Mg2+ 1.4 mg/dL). ¿Cuál es tu decisión?",
                        "opciones": [
                            {"t": "Aprobar ondansetrón IV porque no existen elevaciones del segmento ST ni bloqueo AV", "ok": False, "ir": "n3", "fb": "Peligroso: el QTc está críticamente prolongado (>500 ms) y el ondansetrón junto con hipokalemia/hipomagnesemia puede precipitar Torsades de Pointes."},
                            {"t": "Contraindicar ondansetrón y cualquier fármaco prolongador del QT, colocar monitorización cardiaca continua y reponer potasio y magnesio de inmediato", "ok": True, "ir": "fin", "fb": "Lectura sistemática que salva vidas: detectar el QTc >500 ms evitó una arritmia ventricular potencialmente fatal."},
                            {"t": "Administrar amiodarona profiláctica para estabilizar el ritmo sinusal", "ok": False, "ir": "n3", "fb": "Contraindicado: la amiodarona prolonga todavía más el intervalo QT."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente integración clínica. Aplicaste el factor R y la evaluación de síntesis hepática, diagnosticaste NTA por sedimento y preveniste Torsades de Pointes mediante lectura sistemática del ECG.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACG Clinical Guideline — Evaluation of Abnormal Liver Chemistries", "anio": 2017, "url": "https://journals.lww.com/ajg/fulltext/2017/01000/acg_clinical_guideline__evaluation_of_abnormal.13.aspx"},
                {"nombre": "AHA/ACCF/HRS — Recommendations for the Standardization and Interpretation of the Electrocardiogram", "anio": 2009, "url": "https://www.ahajournals.org/doi/10.1161/CIRCULATIONAHA.108.191095"},
                {"nombre": "KDIGO Clinical Practice Guideline for Acute Kidney Injury", "anio": 2012, "url": "https://kdigo.org/guidelines/acute-kidney-injury/"},
                {"nombre": "NEJM — Physiological Approach to Assessment of Acid-Base Disturbances (Berend K et al.)", "anio": 2014, "url": "https://www.nejm.org/doi/full/10.1056/NEJMra1003327"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b1-equilibrio-hidroelectrolitico",
            "numero": 3,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Equilibrio hidroelectrolítico y ácido-base",
            "subtitulo": "Hiponatremia/hipernatremia, hipokalemia/hiperkalemia, calcio/magnesio y trastornos ácido-base metabólicos y respiratorios",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Corrección segura de sodio (SDO), secuencia de hiperkalemia, calcio/magnesio y acidosis metabólica (AG/Winter/delta-delta)",
            "preguntaInicial": "Ingresa un varón de 66 años con antecedente de alcoholismo, Na+ de 113 mEq/L y crisis convulsivas, y horas después otro paciente presenta K+ de 6.9 mEq/L con QRS ensanchado: ¿qué dosis exactas de emergencia aplicas y qué límites de corrección evitan daño iatrogénico irreversible?",
            "resumen": {
                "intro": "Los trastornos hidroelectrolíticos y del equilibrio ácido-base constituyen el escenario más frecuente —y a la vez más vulnerable a iatrogenia— en las guardias de Medicina Interna. Una corrección apresurada del sodio puede provocar desmielinización osmótica devastadora, mientras que omitir el calcio intravenoso ante una hiperkalemia con cambios electrocardiográficos puede culminar en paro cardiaco en minutos. En esta lección dominarás el algoritmo fisiopatológico y las reglas de seguridad milimétricas para el manejo de sodio, potasio, calcio, magnesio y trastornos ácido-base complejos.",
                "secciones": [
                    {
                        "titulo": "Hiponatremia: algoritmo diagnóstico y corrección segura contra SDO",
                        "rotulos": [
                            "Osmolaridad y Na urinario",
                            "Manejo de síntomas graves",
                            "Límites contra SDO",
                            "Rescate de sobrecorrección",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-electrolitos",
                            "Reglas críticas de seguridad para hiponatremia, hiperkalemia, calcio/magnesio y trastornos ácido-base.",
                        ),
                        "puntos": [
                            "El abordaje de la hiponatremia (Na+ <135 mEq/L) inicia midiendo osmolaridad plasmática para descartar pseudohiponatremia isotónica (hiperlipidemia o paraproteinemia grave) e hiponatremia hipertónica por hiperglucemia (suma 1.6 mEq/L por cada 100 mg/dL de glucosa sobre 100, o 2.4 si excede 400 mg/dL). Confirmada hiponatremia hipotónica real, la osmolaridad urinaria (<100 mOsm/kg en polidipsia/potomanía vs >=100 acción de ADH), la volemia y el Na+ urinario (<20–30 hipovolemia/edemas vs >30–40 SIADH, tiazidas, insuficiencia suprarrenal o cerebro perdedor de sal) orientan la etiología.",
                            "La prioridad terapéutica absoluta depende de la gravedad neurológica, no solo del número en el laboratorio. Ante síntomas graves por edema cerebral (convulsiones, estupor, coma, vómito incoercible o dificultad respiratoria), administra de inmediato un bolo intravenoso de NaCl al 3 % de 100 mL en 10 minutos (repetible hasta dos veces cada 10 minutos si persisten síntomas) buscando elevar el Na+ sérico 4 a 6 mEq/L en las primeras horas, lo cual basta para reducir drásticamente la presión intracraneal y detener la herniación sin esperar pruebas etiológicas completas.",
                            "En hiponatremia crónica (>48 horas o duración desconocida), corregir demasiado rápido desencadena síndrome de desmielinización osmótica (SDO: cuadriparesia espástica, disartria, síndrome de enclaustramiento). El límite de corrección estándar debe mantenerse estrictamente en <=6–8 mEq/L en 24 horas (sin superar jamás 10 mEq/L en 24 h ni 18 mEq/L en 48 h); en pacientes con muy alto riesgo de SDO (alcoholismo, desnutrición, hipokalemia, hepatopatía crónica o Na+ inicial <=105 mEq/L), la meta segura es 4–6 mEq/L y nunca exceder 8 mEq/L en 24 horas.",
                            "Monitoriza el sodio sérico cada 2 a 4 horas durante la fase activa y vigila estrictamente el gasto urinario: la aparición súbita de poliuria diluida (>100 mL/h con osmolaridad urinaria baja) anuncia 'autocorrección' por acuaresis cuando se restaura la volemia y cae la ADH. Si la velocidad amenaza superar los 6–8 mEq/L en 24 horas, suspende de inmediato soluciones hipertónicas o isotónicas e inicia estrategia de freno/re-descenso con dextrosa al 5 % intravenosa más desmopresina (DDAVP 1–2 µg IV/SC cada 6–8 horas) para proteger el puente encefálico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Paciente diabético acude con glucosa de 600 mg/dL y Na+ reportado de 126 mEq/L. ¿Cuál es su sodio corregido y tiene hiponatremia hipotónica verdadera?",
                            "respuesta": "Exceso de glucosa = 500 mg/dL sobre 100. Con factor 1.6: 126 + (5 × 1.6) = 134 mEq/L (con factor 2.4 por glucosa >400: 126 + 12 = 138 mEq/L). No tiene hiponatremia hipotónica verdadera, sino hiponatremia hipertónica translocacional; el Na+ normalizará al corregir la hiperglucemia.",
                        },
                    },
                    {
                        "titulo": "Hipernatremia: déficit de agua libre y corrección controlada",
                        "rotulos": [
                            "Fisiopatología y causas",
                            "Cálculo de déficit de agua",
                            "Elección de soluciones",
                            "Límites contra edema cerebral",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Algoritmo comparativo de manejo seguro de disnatremias y trastornos del potasio en el paciente hospitalizado.",
                        ),
                        "puntos": [
                            "La hipernatremia (Na+ >145 mEq/L) representa siempre un estado de hiperosmolaridad por déficit relativo de agua libre respecto al sodio corporal total. Como el mecanismo de la sed es extraordinariamente potente, la hipernatremia sostenida casi siempre ocurre en pacientes con acceso restringido al agua (ancianos con deterioro cognitivo, pacientes intubados o con alteración del estado de alerta) combinada con pérdidas hipotónicas (fiebre, diarrea, diuresis osmótica por hiperglucemia o manitol) o diabetes insípida central/nefrogénica (poliuria con orina inapropiadamente diluida).",
                            "Para planificar la reposición calcula el déficit de agua libre estimado mediante la fórmula: Déficit de agua (L) = Agua Corporal Total (ACT) × [(Na+ actual / 140) - 1], donde el ACT corresponde aproximadamente a 0.6 × peso (kg) en varón joven, 0.5 × peso en mujer joven o varón adulto mayor y 0.45 × peso en mujer adulta mayor. Además del déficit calculado, recuerda sumar las pérdidas insensibles obligadas (aproximadamente 800–1,000 mL/día) y las pérdidas renales o gastrointestinales activas para evitar que el sodio siga ascendiendo.",
                            "Si el paciente presenta inestabilidad hemodinámica o choque hipovolémico, la primera prioridad siempre es reanimar la perfusión tisular con cristaloides isotónicos (NaCl 0.9 % o solución balanceada) hasta estabilizar la presión arterial. Una vez euvolémico, la reposición del agua libre se realiza preferentemente por vía oral o sonda enteral con agua simple; cuando la vía enteral no es viable, se infunde dextrosa al 5 % en agua o solución salina hipotónica (NaCl 0.45 %) vigilando la glucemia y midiendo el sodio cada 4 a 6 horas.",
                            "Al igual que en la hiponatremia, la cronicidad dicta la velocidad segura: en hipernatremia crónica (>48 horas o duración incierta), el cerebro ha acumulado osmolitos idiogénicos protectores y reducir el Na+ demasiado rápido provoca entrada abrupta de agua al parénquima y edema cerebral mortal. Limita el descenso a no más de 8–10 mEq/L en 24 horas (máximo 0.5 mEq/L/hora); únicamente en hipernatremia aguda documentada (<24 horas, como intoxicación salina accidental) se permite corregir más rápido a razón de 1 mEq/L/hora.",
                        ],
                    },
                    {
                        "titulo": "Hipokalemia e hiperkalemia: prioridades electrocardiográficas y terapéuticas",
                        "rotulos": [
                            "Hipokalemia y magnesio",
                            "Hiperkalemia y calcio ECG",
                            "Redistribución intracelular",
                            "Eliminación real de potasio",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Secuencia terapéutica de emergencia en hiperkalemia y normas de reposición segura de potasio.",
                        ),
                        "puntos": [
                            "En la hipokalemia (K+ <3.5 mEq/L; grave <2.5 mEq/L), busca depresión del ST, aplanamiento de onda T y ondas U en el ECG. Si es leve-moderada con tolerancia digestiva, la reposición oral (KCl) es la más segura; reserva la vía IV para K+ <2.5–3.0 mEq/L, cambios ECG o intolerancia oral, máximo 10 mEq/h periférica (20–40 mEq/h solo por CVC con monitorización continua, evitando dextrosa inicial). Corrige SIEMPRE la hipomagnesemia concomitante, pues mantiene abiertos los canales ROMK y vuelve refractaria la hipokalemia.",
                            "Ante hiperkalemia (K+ >5.0–5.5 mEq/L), descarta pseudohiperkalemia por hemólisis y realiza un ECG inmediato (T picudas simétricas -> PR largo y pérdida de P -> QRS ancho -> patrón sinusoidal). Cuando existen cambios electrocardiográficos atribuibles a hiperkalemia, la primera intervención salvadora es estabilizar la membrana miocárdica con gluconato de calcio al 10 %, 30 mL (3 g) IV en 10 minutos —indicado SOLO si hay cambios ECG—; actúa en 1–3 minutos y dura 30–60 minutos sin modificar el potasio sérico.",
                            "El segundo pilar en hiperkalemia aguda desplaza temporalmente el potasio al espacio intracelular: insulina regular IV (10 UI —o 5 UI en ERC avanzada por alto riesgo de hipoglucemia— más 25 g de dextrosa [50 mL al 50 %] si la glucemia es <250 mg/dL, con glucometría horaria durante 4 horas) y salbutamol nebulizado 10–20 mg en 10–15 minutos. Estas medidas descienden el K+ 0.5–1.2 mEq/L en 15–30 minutos, pero su efecto es transitorio (2–4 horas).",
                            "El tercer pilar elimina realmente el potasio corporal para evitar rebote letal. Si existe diuresis conservada, los diuréticos de asa (furosemida IV) promueven kaliuresis rápida; por vía digestiva se prefieren quelantes modernos seguros como ciclosilicato de sodio y circonio (SZC, inicio en 1 hora) o patirómer, evitando poliestireno sulfonato de sodio (Kayexalate) por riesgo de necrosis colónica. En hiperkalemia refractaria, grave o con anuria/ERC terminal, la hemodiálisis urgente es el tratamiento definitivo.",
                        ],
                    },
                    {
                        "titulo": "Calcio corregido/ionizado y magnesio: evaluación y reposición clínica",
                        "rotulos": [
                            "Calcio corregido vs ionizado",
                            "Hipocalcemia sintomática",
                            "Hipercalcemia aguda",
                            "Trastornos del magnesio",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-electrolitos",
                            "Interpretación práctica del calcio ionizado, manejo escalonado de hipercalcemia y relevancia clínica del magnesio.",
                        ),
                        "puntos": [
                            "Cerca de 40 % del calcio plasmático circula unido a la albúmina, mientras que la fracción biológicamente activa es el calcio ionizado (~45–50 %). En pacientes estables puede estimarse el calcio total corregido con la fórmula: Ca corregido = Ca medido + 0.8 × (4.0 - albúmina en g/dL); sin embargo, en pacientes críticos, con hepatopatía grave, transfusiones masivas (citrato) o trastornos ácido-base —donde la alcalemia aumenta la unión a albúmina y precipita hipocalcemia ionizada sintomática con calcio total normal—, el estándar de oro obligado es medir directamente el calcio ionizado.",
                            "La hipocalcemia sintomática (parestesias periorales, calambres, signos de Chvostek y Trousseau, espasmo carpopedal, laringoespasmo, convulsiones o prolongación del intervalo QTc) exige reposición intravenosa controlada con 1–2 g de gluconato de calcio al 10 % diluidos en 50–100 mL de dextrosa 5 % o NaCl 0.9 % en 10–20 minutos bajo monitorización electrocardiográfica, seguida de infusión continua si persiste el déficit. Investiga siempre hipoparatiroidismo posquirúrgico, deficiencia severa de vitamina D, pancreatitis aguda, rabdomiólisis o hipomagnesemia oculta (que bloquea la secreción y acción de la PTH).",
                            "En 90 % de los casos la hipercalcemia se debe a hiperparatiroidismo primario (PTH elevada o inapropiadamente normal) o malignidad (PTH suprimida por PTHrP, osteólisis o calcitriol). Ante hipercalcemia grave (>14 mg/dL) o sintomática (confusión, deshidratación, QT corto), el pilar inicial es hidratación vigorosa con NaCl 0.9 % (200–300 mL/h vigilando sobrecarga), seguida de calcitonina para descenso rápido en 4–6 horas y ácido zoledrónico IV o denosumab (preferido en TFG <30 mL/min) para control sostenido.",
                            "La hipomagnesemia (<1.7 mg/dL) por diarrea crónica, alcoholismo, diuréticos o IBP prolongados precipita Torsades de Pointes (sulfato de magnesio 2 g IV) e hipokalemia/hipocalcemia refractarias; sin arritmia inestable, infúndelo lento (2 g en 1–2 h) porque los bolos rápidos se excretan por riñón. La hipermagnesemia (>2.5 mg/dL, usualmente iatrogénica en ERC) causa abolición de reflejos osteotendinosos, debilidad respiratoria y bloqueo AV, tratándose con calcio IV antagonista y diálisis.",
                        ],
                    },
                    {
                        "titulo": "Trastornos ácido-base: brecha aniónica, Winter, delta-delta y alcalosis",
                        "rotulos": [
                            "HAGMA y GOLD MARK",
                            "Winter y delta-delta",
                            "Acidosis hiperclorémica",
                            "Alcalosis metabólica/respiratoria",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Mapa integrador de acidosis metabólica (brecha aniónica, Winter, delta-delta) y clasificación de alcalosis.",
                        ),
                        "puntos": [
                            "Toda acidosis metabólica (HCO3 <22 mEq/L) se divide según la brecha aniónica corregida por albúmina [AG = Na - (Cl + HCO3); +2.5 por cada 1 g/dL de albúmina bajo 4.0]. Una brecha aniónica elevada (HAGMA, >12 mEq/L) indica acumulación de ácidos no medidos y se recuerda mediante la nemotecnia moderna GOLD MARK: Glicoles (etilenglicol, propilenglicol), Oxoprolina (uso crónico de paracetamol en desnutridos), L-lactato (hipoperfusión/sepsis), D-lactato (síndrome de intestino corto), Metanol, Aspirina (salicilatos), falla Renal (uremia) y Cetoacidosis (diabética, alcohólica o por ayuno).",
                            "En toda acidosis metabólica realiza dos comprobaciones para hallar trastornos ocultos. Primero, fórmula de Winter (PaCO2 esperada = 1.5 × HCO3 + 8 ± 2): PaCO2 real mayor indica acidosis respiratoria agregada; menor indica alcalosis respiratoria agregada (sepsis, salicilatos). Segundo, en HAGMA calcula la relación delta-delta ([AG corregida - 12] ÷ [24 - HCO3]): <1 revela acidosis hiperclorémica coexistente, 1–2 HAGMA pura, y >2 alcalosis metabólica agregada (ej. cetoacidosis con vómitos).",
                            "La acidosis hiperclorémica (AG normal) resulta de pérdida de bicarbonato (diarrea, fístulas, ATR proximal), falla de acidificación renal (ATR distal tipo 1 o hipoaldosteronismo tipo 4) o exceso de NaCl 0.9 %. La brecha aniónica urinaria (Na u + K u - Cl u) distingue origen extrarrenal (negativa en diarrea) de falla tubular (positiva en ATR distal). Reserva bicarbonato IV para acidemia severa (pH <7.10–7.15) o pérdidas directas de bicarbonato, tratando siempre la causa.",
                            "La alcalosis metabólica (HCO3 >26 mEq/L) se mantiene por depleción de volumen/cloro, hipokalemia o exceso mineralocorticoide; el cloro urinario diferencia alcalosis cloruro-sensible (Cl u <20 mEq/L por vómitos, sonda nasogástrica o diuréticos previos -> responde a NaCl 0.9 % y KCl) de cloruro-resistente (Cl u >20 mEq/L en hiperaldosteronismo primario, Cushing o síndrome de Bartter/Gitelman). Por su parte, la alcalosis respiratoria primaria (PaCO2 <35 mmHg) obliga a descartar hipoxemia, tromboembolia pulmonar, sepsis temprana, dolor, insuficiencia hepática o salicilismo antes de etiquetarla como ansiedad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón con cetoacidosis diabética y vómitos incoercibles presenta pH 7.30, PaCO2 34 mmHg, HCO3 16 mEq/L, Na 136, Cl 90 y albúmina 4.0 g/dL. Calcula AG, Winter y delta-delta.",
                            "respuesta": "AG = 136 - (90 + 16) = 30 mEq/L (HAGMA). Winter: PaCO2 esperada = 1.5(16) + 8 ± 2 = 30–34 mmHg (PaCO2 34 -> compensación respiratoria adecuada). Delta-delta: ΔAG = 30 - 12 = 18; ΔHCO3 = 24 - 16 = 8; ΔAG/ΔHCO3 = 18/8 = 2.25 (>2 -> alcalosis metabólica coexistente por los vómitos).",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Dosis de urgencia y límites de seguridad hidroelectrolítica",
                    "columnas": ["Trastorno", "Intervención crítica inmediata", "Límite o regla de seguridad"],
                    "filas": [
                        ["Hiponatremia grave", "Bolo NaCl 3 % 100 mL IV en 10 min (hasta ×3)", "Corregir <=6–8 mEq/L en 24 h (<=4–6 si alto riesgo SDO)"],
                        ["Hipernatremia crónica", "Agua libre VO/enteral o D5 % / NaCl 0.45 %", "Descenso <=8–10 mEq/L en 24 h para evitar edema cerebral"],
                        ["Hipokalemia", "KCl VO preferente; IV si <2.5–3.0 o ECG", "Máx 10 mEq/h periférica; corregir Mg2+ concomitante"],
                        ["Hiperkalemia + ECG", "Gluconato Ca 10 % 30 mL en 10 min + insulina/D50 + salbutamol", "Calcio SOLO con cambios ECG; siempre asegurar eliminación real"],
                        ["Acidosis metabólica", "Tratar causa (sepsis, CAD, tóxico); medir AG + Winter", "Corregir AG (+2.5 por g/dL albúmina <4) y calcular delta-delta"],
                    ],
                },
                "banderas_rojas": [
                    "Corregir una hiponatremia crónica por encima de 8–10 mEq/L en 24 horas (especialmente en alcoholismo, desnutrición o hipokalemia) precipitando desmielinización osmótica irreversible.",
                    "Administrar insulina con dextrosa en hiperkalemia con QRS ensanchado sin estabilizar antes la membrana miocárdica con gluconato de calcio IV, u olvidar la vigilancia horaria de hipoglucemia en ERC.",
                    "Infundir cloruro de potasio en bolo intravenoso directo o a >10 mEq/h por vía periférica, provocando flebitis química severa o paro cardiaco por hiperkalemia aguda.",
                    "Confiar en un calcio total 'bajo' sin corregir por albúmina o en un calcio total 'normal' durante alcalemia severa sin medir calcio ionizado.",
                ],
                "perlas": [
                    "En hiponatremia con síntomas neurológicos graves, elevar solo 4–6 mEq/L en la primera hora detiene la herniación cerebral; nunca busques normalizar el sodio el primer día.",
                    "Si el sodio comienza a subir demasiado rápido por poliuria acuosa en hiponatremia crónica, frena la acuaresis inmediatamente con dextrosa 5 % y desmopresina.",
                    "Toda hipokalemia o hipocalcemia que no responde a reposición adecuada tiene una hipomagnesemia oculta hasta demostrar lo contrario.",
                    "El gluconato de calcio protege el miocardio en minutos ante cambios ECG por hiperkalemia, pero no baja ni 0.1 mEq/L el potasio sérico: combina siempre redistribución y eliminación.",
                    "Un paciente con vómitos y cetoacidosis puede tener pH casi normal con brecha aniónica de 30: calcular siempre AG y delta-delta evita dar de alta una urgencia oculta.",
                ],
            },
            "guion": {
                "entrada": "Hoy abordamos uno de los pilares más decisivos de cualquier guardia de Medicina Interna: el equilibrio hidroelectrolítico y ácido-base. Aprenderás no solo qué diagnosticar, sino exactamente a qué velocidad corregir sin dañar al paciente.",
                "puentes": [
                    "Comencemos por la hiponatremia: su clasificación por osmolaridad y Na urinario, el bolo de NaCl al 3 % en síntomas graves y el límite estricto contra la desmielinización osmótica.",
                    "Ahora revisemos la hipernatremia, el cálculo del déficit de agua libre y cómo descender el sodio sin provocar edema cerebral.",
                    "Pasemos al potasio: reposición segura de hipokalemia con corrección de magnesio, y la secuencia salvadora en hiperkalemia guiada por el electrocardiograma.",
                    "A continuación integraremos calcio corregido frente a calcio ionizado y el impacto arritmogénico y metabólico del magnesio.",
                    "Cerraremos dominando la acidosis metabólica con brecha aniónica, fórmula de Winter y delta-delta, además de las alcalosis metabólica y respiratoria.",
                ],
                "cierre": "Recuerda esta regla de oro de guardia: en electrolitos y ácido-base el exceso de prisa mata tanto como la omisión. Calcula, monitoriza de forma seriada y corrige siempre la fisiopatología de fondo.",
            },
            "tarjetas": [
                card("¿Cuál es el bolo inicial recomendado en hiponatremia con síntomas neurológicos graves (convulsiones o coma)?", "NaCl al 3 % 100 mL IV en 10 minutos (repetible hasta dos veces cada 10 min buscando elevar Na+ 4–6 mEq/L en agudo)."),
                card("¿Cuál es el límite seguro de corrección de hiponatremia crónica en 24 horas para prevenir SDO?", "<=6–8 mEq/L en 24 horas (y aún más estricto, 4–6 mEq/L/24 h, en pacientes de alto riesgo: alcoholismo, desnutrición, hepatopatía, hipokalemia o Na+ <=105)."),
                card("¿Qué intervención frena una sobrecorrección aguda de hiponatremia acompañada de poliuria diluida?", "Suspender soluciones con sodio e iniciar dextrosa al 5 % IV más desmopresina (DDAVP 1–2 µg IV/SC c/6–8 h) para frenar la acuaresis y re-descender el Na+."),
                card("¿Cuál es la fórmula del déficit de agua libre en hipernatremia y el límite seguro de descenso en cuadros crónicos?", "Déficit (L) = ACT × [(Na+ actual / 140) - 1] (ACT = 0.6/0.5/0.45 × peso); en hipernatremia crónica no bajar >8–10 mEq/L en 24 horas."),
                card("¿Por qué la hipomagnesemia vuelve refractaria la reposición de hipokalemia?", "Porque el déficit intracelular de magnesio libera la inhibición de los canales ROMK en la nefrona distal, perpetuando la pérdida renal de potasio."),
                card("¿Cuál es la velocidad máxima segura de infusión de potasio por vena periférica frente a catéter central?", "Máximo 10 mEq/h por vena periférica; hasta 20–40 mEq/h únicamente por catéter venoso central con monitorización electrocardiográfica continua."),
                card("¿Cuándo está indicado el gluconato de calcio al 10 % (30 mL IV en 10 min) en hiperkalemia y cuál es su mecanismo?", "Indicado SOLO cuando existen cambios electrocardiográficos (T picudas, PR largo, QRS ancho); estabiliza el umbral de membrana miocárdica sin reducir el K+ sérico."),
                card("¿Por qué se prefiere ciclosilicato de sodio y circonio (SZC) o patirómer sobre poliestireno sulfonato de sodio (Kayexalate) en hiperkalemia?", "Por su perfil de seguridad superior y acción predecible (SZC inicia en 1 h), evitando el riesgo de necrosis colónica asociado al poliestireno sulfonato."),
                card("¿Cuál es la fórmula de calcio total corregido por albúmina y cuándo es obligatorio medir calcio ionizado?", "Ca corregido = Ca medido + 0.8 × (4.0 - albúmina). El calcio ionizado es obligatorio en pacientes críticos, transfusión masiva o trastornos ácido-base (alcalosis)."),
                card("¿Qué causas abarca la nemotecnia GOLD MARK de acidosis metabólica con brecha aniónica elevada?", "Glicoles, Oxoprolina, L-lactato, D-lactato, Metanol, Aspirina (salicilatos), falla Renal (uremia) y Cetoacidosis (Ketoacidosis)."),
                card("¿Cuál es la fórmula de Winter en acidosis metabólica y qué significa una PaCO2 real mayor a la esperada?", "PaCO2 esperada = 1.5 × HCO3 + 8 ± 2; si la PaCO2 real es mayor, existe una acidosis respiratoria agregada (riesgo de fatiga ventilatoria)."),
                card("¿Cómo diferencia el cloro urinario las dos grandes categorías de alcalosis metabólica?", "Cloro urinario <20 mEq/L indica alcalosis cloruro-sensible (vómitos, diuréticos previos -> responde a NaCl 0.9 %); >20 mEq/L indica cloruro-resistente (hiperaldosteronismo)."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 64 años con antecedente de alcoholismo y desnutrición ingresa con Na+ de 112 mEq/L y presenta una crisis convulsiva tónico-clónica generalizada en urgencias. ¿Cuál es la intervención inmediata de primera línea?",
                    [
                        "Restricción hídrica aislada y repetir electrolitos en 12 horas",
                        "Administrar bolo intravenoso de NaCl al 3 % 100 mL en 10 minutos para elevar Na+ 4–6 mEq/L de forma aguda",
                        "Administrar tolvaptán oral 30 mg dosis única",
                        "Infundir NaCl 0.9 % 3 litros rápidos para normalizar el sodio a 135 mEq/L en 6 horas",
                    ],
                    1,
                    "La hiponatremia con síntomas neurológicos graves (convulsiones) es una urgencia vital que exige bolo inmediato de NaCl 3 % 100 mL en 10 min.",
                ),
                preg(
                    "En el paciente del caso anterior (alcoholismo, Na+ basal 112 mEq/L), tras ceder las convulsiones observas a las 6 horas diuresis súbita de 350 mL/h y un control de Na+ en 121 mEq/L (+9 mEq/L en 6 h). ¿Cuál es la conducta urgente correcta?",
                    [
                        "Continuar NaCl 3 % hasta llegar a 130 mEq/L aprovechando la mejoría",
                        "Cambiar a NaCl 0.9 % en infusión rápida para reponer el volumen urinario",
                        "Detener todo aporte de sodio hipertónico/isotónico e iniciar dextrosa 5 % IV más desmopresina (DDAVP) para frenar la acuaresis y re-descender el sodio dentro de meta (<=6–8 mEq/L en 24 h)",
                        "Administrar furosemida 40 mg IV para aumentar la excreción renal de sodio",
                    ],
                    2,
                    "Un aumento de +9 mEq/L en 6 h en un paciente alcohólico conlleva altísimo riesgo de SDO; la estrategia de rescate con D5 % + DDAVP detiene la sobrecorrección.",
                ),
                preg(
                    "Un paciente de 70 años con ERC estadio 4 acude por debilidad generalizada. Tiene K+ sérico de 6.8 mEq/L y su ECG muestra complejos QRS ensanchados a 150 ms con ausencia de ondas P. ¿Cuál debe ser la PRIMERA intervención intravenosa?",
                    [
                        "Furosemida 40 mg IV y esperar diuresis en 2 horas",
                        "Ciclosilicato de sodio y circonio 10 g vía oral como monoterapia",
                        "Bicarbonato de sodio oral y repetir potasio en 4 horas",
                        "Gluconato de calcio al 10 %, 30 mL IV en 10 minutos para estabilizar la membrana miocárdica, seguido inmediatamente de insulina+dextrosa, salbutamol y plan de eliminación",
                    ],
                    3,
                    "Con cambios ECG severos (QRS ancho, pérdida de P), el gluconato de calcio IV es prioritario para evitar paro cardiaco inminente antes/junto con medidas reductoras de K+.",
                ),
                preg(
                    "Una paciente con hiperkalemia de 5.9 mEq/L por uso de espironolactona tiene un ECG completamente normal (sin ondas T picudas, PR normal, QRS estrecho). ¿Cuál de las siguientes afirmaciones sobre el gluconato de calcio es correcta?",
                    [
                        "No está indicado administrar gluconato de calcio porque no existen cambios electrocardiográficos; debe enfocarse en suspender el fármaco y eliminar el potasio (diurético/quelante)",
                        "Debe infundirse gluconato de calcio 30 mL porque reduce el potasio sérico 1.5 mEq/L en 10 minutos",
                        "El gluconato de calcio está contraindicado si el paciente tiene ritmo sinusal",
                        "Debe administrarse siempre que el K+ supere 5.2 mEq/L independientemente del ECG",
                    ],
                    0,
                    "El gluconato de calcio solo estabiliza la membrana ante cambios ECG (y no disminuye el K+ sérico); sin alteraciones ECG se prioriza eliminar potasio y retirar desencadenantes.",
                ),
                preg(
                    "Un varón hospitalizado por diarrea crónica presenta K+ de 2.6 mEq/L que permanece en 2.7 mEq/L pese a haber recibido 120 mEq de cloruro de potasio en 24 horas. ¿Qué anomalía electrolítica asociada debes buscar y corregir de inmediato?",
                    [
                        "Hipercalcemia subclínica",
                        "Hipomagnesemia concomitante que perpetúa la pérdida renal de potasio",
                        "Hiperfosfatemia leve",
                        "Hipouricemia por tubulopatía proximal",
                    ],
                    1,
                    "La hipomagnesemia desinhibe los canales ROMK del túbulo colector causando kaliuresis continua e hipokalemia refractaria.",
                ),
                preg(
                    "Una anciana de 82 años (peso 50 kg, ACT factor 0.45) institucionalizada ingresa estuporosa con Na+ sérico de 164 mEq/L de evolución mayor a 5 días y signos vitales estables. ¿Cuál es su déficit aproximado de agua libre y el límite de descenso en las primeras 24 horas?",
                    [
                        "Déficit ~1.0 L; corregir todo hasta 140 mEq/L en las primeras 6 horas",
                        "Déficit ~8.5 L; descender 20 mEq/L en las primeras 24 horas",
                        "Déficit ~3.86 L [22.5 × (164/140 - 1)]; limitar el descenso a <=8–10 mEq/L en 24 horas para evitar edema cerebral",
                        "Déficit ~0.5 L; administrar NaCl 3 % para prevenir mielinólisis",
                    ],
                    2,
                    "ACT = 0.45 × 50 = 22.5 L; déficit = 22.5 × (1.171 - 1) = 3.86 L. En hipernatremia crónica, bajar >10 mEq/L/24 h provoca edema cerebral.",
                ),
                preg(
                    "Un paciente con sepsis abdominal presenta pH 7.22, PaCO2 40 mmHg, HCO3 16 mEq/L, Na 140, Cl 104 y albúmina 2.0 g/dL. ¿Cuál es su brecha aniónica corregida y qué revela la fórmula de Winter?",
                    [
                        "AG corregida 15; compensación respiratoria adecuada",
                        "AG corregida 20; alcalosis respiratoria agregada",
                        "AG corregida 10; acidosis hiperclorémica pura compensada",
                        "AG corregida 25 mEq/L (20 + 5 por albúmina); Winter espera PaCO2 30–34 mmHg, por lo que PaCO2 40 revela acidosis respiratoria agregada",
                    ],
                    3,
                    "AG cruda = 140 - 120 = 20; albúmina 2.0 está 2 g/dL bajo 4.0 -> +5 = 25. Winter = 1.5(16)+8 ± 2 = 30–34 mmHg; PaCO2 40 indica retención de CO2 (acidosis respiratoria añadida).",
                ),
                preg(
                    "Una mujer de 69 años con carcinoma pulmonar metastásico llega confusa y deshidratada con calcio total de 14.8 mg/dL (albúmina 3.0 g/dL -> Ca corregido 15.6 mg/dL) y creatinina 1.4 mg/dL. ¿Cuál es el paso terapéutico inicial prioritario?",
                    [
                        "Hidratación intravenosa vigorosa con NaCl 0.9 % (200–300 mL/h vigilando sobrecarga), seguida de calcitonina para descenso rápido y bifosfonato IV (ácido zoledrónico)",
                        "Furosemida 80 mg IV en bolo antes de administrar líquidos",
                        "Calcio oral con vitamina D para suprimir la PTHrP",
                        "Restricción hídrica estricta a 800 mL/día",
                    ],
                    0,
                    "La hipercalcemia severa causa marcada depleción de volumen por diabetes insípida nefrogénica; la expansión con NaCl 0.9 % es siempre el primer paso, seguida de calcitonina y antirresortivos.",
                ),
            ],
            "caso": {
                "titulo": "Guardia crítica R1: sodio peligroso, sobrecorrección y potasio letal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a un varón de 68 años con antecedente de alcoholismo crónico que ingresa tras sufrir dos crisis convulsivas generalizadas. Su Na+ sérico es de 114 mEq/L, K+ 3.6 mEq/L, glucosa 98 mg/dL y osmolaridad plasmática 242 mOsm/kg. Permanece somnoliento y confuso. ¿Cuál es tu primera orden médica?",
                        "opciones": [
                            {"t": "Administrar bolo IV de NaCl al 3 % 100 mL en 10 minutos (repetible hasta 2 veces si persisten síntomas graves) buscando un alza aguda de 4–6 mEq/L", "ok": True, "ir": "n2", "fb": "Conducta salvadora: las convulsiones por hiponatremia hipotónica exigen bolo inmediato de solución salina hipertónica al 3 %."},
                            {"t": "Restricción hídrica de 800 mL/día y esperar 24 horas para evitar SDO", "ok": False, "ir": "n1", "fb": "Peligroso: el paciente tiene síntomas graves de edema cerebral (convulsiones) con riesgo de herniación si no se eleva el sodio de inmediato 4–6 mEq/L."},
                            {"t": "Infundir NaCl 3 % en goteo continuo para alcanzar Na+ de 130 mEq/L antes de 12 horas", "ok": False, "ir": "n1", "fb": "Excesivo y peligroso: elevar +16 mEq/L en 12 horas en un paciente alcohólico causaría desmielinización osmótica devastadora."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras dos bolos de NaCl 3 %, las convulsiones ceden y el paciente mejora neurológicamente (Na+ 119 mEq/L a las 2 horas). Se suspende NaCl 3 %, pero a las 7 horas enfermería reporta poliuria clara de 400 mL/h y el nuevo Na+ sube a 123 mEq/L (+9 mEq/L en 7 h). Recuerda su alto riesgo de SDO por alcoholismo. ¿Qué haces ahora?",
                        "opciones": [
                            {"t": "Observar pasivamente porque el paciente ya despertó y 123 mEq/L aún está por debajo de lo normal", "ok": False, "ir": "n2", "fb": "Error crítico: en un paciente alcohólico superar 6–8 mEq/L en 24 h (y continuar subiendo por acuaresis) dispara el riesgo de SDO."},
                            {"t": "Iniciar inmediatamente dextrosa al 5 % IV y administrar desmopresina (DDAVP 1–2 µg IV/SC) para frenar la acuaresis y re-descender suavemente el sodio por debajo del límite seguro de 24 h", "ok": True, "ir": "n3", "fb": "Manejo experto de sobrecorrección: la combinación de DDAVP + D5 % detiene la poliuria acuosa y protege al tronco encefálico contra la mielinólisis."},
                            {"t": "Administrar furosemida 40 mg IV y solución salina isotónica a 150 mL/h", "ok": False, "ir": "n2", "fb": "Contraproducente: la solución isotónica y diuréticos pueden agravar la desregulación osmótica."},
                        ],
                    },
                    "n3": {
                        "texto": "Estabilizado el sodio en 119–120 mEq/L durante el primer día, tres días después el paciente desarrolla lesión renal aguda oligúrica con K+ de 6.9 mEq/L y ECG que muestra ondas T picudas y ensanchamiento del QRS (145 ms). ¿Cuál es la secuencia terapéutica inmediata?",
                        "opciones": [
                            {"t": "Indicar solo ciclosilicato de sodio y circonio oral y repetir ECG en 4 horas", "ok": False, "ir": "n3", "fb": "Insuficiente ante QRS ensanchado: un quelante oral no estabiliza la membrana cardiaca de inmediato."},
                            {"t": "Gluconato de calcio 10 % 30 mL IV en 10 minutos (indicado por cambios ECG), seguido de insulina regular IV + dextrosa 50 %, salbutamol nebulizado y gestión de eliminación definitiva (diurético/quelante o hemodiálisis urgente)", "ok": True, "ir": "fin", "fb": "Secuencia magistral de los 3 pilares de hiperkalemia: estabilización inmediata por cambios ECG, redistribución rápida y eliminación real."},
                            {"t": "Administrar insulina regular 10 UI sin dextrosa y evitar el calcio por el antecedente de hiponatremia", "ok": False, "ir": "n3", "fb": "Doble error grave: omitir calcio con QRS ancho expone a paro cardiaco, y dar insulina sin dextrosa con glucemia normal provoca hipoglucemia severa."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Guardia superada con nivel de residente senior. Trataste el edema cerebral por hiponatremia, rescataste una sobrecorrección amenazante de SDO y estabilizaste una hiperkalemia con toxicidad miocárdica.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESE/ESICM/ERA-EDTA — Clinical Practice Guideline on Diagnosis and Treatment of Hyponatraemia", "anio": 2014, "url": "https://academic.oup.com/ejendo/article/170/3/G1/6655290"},
                {"nombre": "KDIGO — Clinical Practice Guideline for Management of Potassium Disorders / Controversies Conference", "anio": 2020, "url": "https://www.kidney-international.org/article/S0085-2538(19)31015-4/fulltext"},
                {"nombre": "AHA — Part 10: Special Circumstances of Resuscitation (Electrolyte Abnormalities / Hyperkalemia)", "anio": 2020, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000000916"},
                {"nombre": "Endocrine Society — Treatment of Hypercalcemia of Malignancy in Adults Clinical Practice Guideline", "anio": 2023, "url": "https://academic.oup.com/jcem/article/108/3/507/6916871"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b1-seguridad-hospitalizado",
            "numero": 4,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Seguridad del paciente hospitalizado",
            "subtitulo": "Tromboprofilaxis (Padua), úlceras por presión (Braden), delirium (CAM/HELP), caídas (Morse), IAAS y conciliación medicamentosa",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Prevención de TEV (Padua), UPP (Braden), delirium (CAM/HELP), caídas (Morse), IAAS y Metas Internacionales",
            "preguntaInicial": "Una mujer de 78 años hospitalizada por neumonía permanece encamada con sonda Foley colocada en urgencias, sin tromboprofilaxis y con difenhidramina nocturna; al tercer día despierta confusa e inatenta: ¿qué escalas y paquetes preventivos omitidos explican este daño hospitalario prevenible?",
            "resumen": {
                "intro": "Hospitalizar a un paciente médico no es un acto inocuo: entre 5 % y 10 % de los ingresos sufren eventos adversos evitables como tromboembolia venosa, lesiones por presión, delirium, caídas, infecciones nosocomiales o errores de medicación. La excelencia en Medicina Interna hospitalaria no se mide únicamente por acertar diagnósticos complejos, sino por blindar sistemáticamente a cada enfermo desde el minuto del ingreso contra los peligros del entorno hospitalario. Esta lección reúne las escalas validadas, los paquetes de prevención basados en evidencia y las Metas Internacionales de Seguridad del Paciente.",
                "secciones": [
                    {
                        "titulo": "Prevención de tromboembolia venosa (TEV): escala de Padua y tromboprofilaxis",
                        "rotulos": [
                            "Escala de Padua",
                            "Balance hemorrágico",
                            "Profilaxis farmacológica",
                            "Profilaxis mecánica",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-seguridad",
                            "Pilares integrados de seguridad hospitalaria: tromboprofilaxis, UPP, delirium, IAAS y conciliación medicamentosa.",
                        ),
                        "puntos": [
                            "La tromboembolia pulmonar es la causa prevenible más frecuente de muerte súbita intrahospitalaria, y más de la mitad de los episodios de TEV asociados a hospitalización ocurren en pacientes médicos no quirúrgicos. Todo paciente médico admitido debe estratificarse al ingreso con la escala de predicción de Padua (11 variables): otorgan 3 puntos el cáncer activo, TEV previo, movilidad reducida >=3 días y trombofilia conocida; 2 puntos trauma o cirugía <=1 mes; y 1 punto edad >=70 años, insuficiencia cardiaca o respiratoria, IAM o EVC isquémico, infección aguda o enfermedad reumatológica, IMC >=30 kg/m² y terapia hormonal. Un puntaje >=4 identifica alto riesgo de TEV (~11 % sin profilaxis).",
                            "Antes de prescribir anticoagulación profiláctica, evalúa el riesgo hemorrágico individual (p. ej. escala IMPROVE bleeding: úlcera gastroduodenal activa, sangrado en los últimos 3 meses, plaquetas <50,000/µL, INR >1.5, insuficiencia hepática o renal severa, catéter neuroaxial). Un puntaje Padua <4 no requiere profilaxis farmacológica (solo deambulación precoz), evitando sangrados y costos innecesarios en pacientes médicos jóvenes o móviles de bajo riesgo.",
                            "En pacientes con Padua >=4 y riesgo hemorrágico aceptable, la profilaxis farmacológica de elección es una heparina de bajo peso molecular (HBPM), como enoxaparina 40 mg SC cada 24 horas (ajustada a 30 mg SC cada 24 h si TFG <30 mL/min, o preferir heparina no fraccionada 5,000 UI SC cada 8–12 horas en insuficiencia renal grave) o fondaparinux 2.5 mg SC cada 24 h (útil en antecedente de trombocitopenia inducida por heparina, contraindicado si TFG <30 mL/min). La profilaxis se mantiene durante la estancia hospitalaria aguda sin extenderse rutinariamente tras el egreso salvo protocolos específicos.",
                            "Cuando coexisten Padua >=4 y contraindicación para anticoagulación (hemorragia activa, hemorragia intracraneal reciente, trombocitopenia <50,000/µL o coagulopatía severa), indica inmediatamente profilaxis mecánica mediante dispositivos de compresión neumática intermitente (CNI) o medias de compresión graduada bien ajustadas (verificando ausencia de enfermedad arterial periférica severa o lesiones cutáneas). Reevalúa diariamente el riesgo de sangrado para iniciar profilaxis farmacológica tan pronto como sea segura.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 74 años hospitalizado por neumonía comunitaria, en reposo en cama esperado >4 días, sin sangrado activo, plaquetas 210,000/µL y TFG 22 mL/min. Calcula su puntaje de Padua y elige la profilaxis óptima.",
                            "respuesta": "Padua = 3 (movilidad reducida >=3 días) + 1 (edad >=70) + 1 (infección aguda) = 5 puntos (>=4 alto riesgo). Por TFG <30 mL/min, prescribe heparina no fraccionada 5,000 UI SC cada 8–12 h o enoxaparina ajustada a 30 mg SC cada 24 h.",
                        },
                    },
                    {
                        "titulo": "Prevención de lesiones por presión (Braden) y caídas intrahospitalarias (Morse)",
                        "rotulos": [
                            "Escala de Braden",
                            "Medidas anti-UPP",
                            "Escala de Morse",
                            "Prevención sin sujeciones",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Integración de valoración diaria de riesgo hospitalario: integridad cutánea, movilidad segura y alerta temprana.",
                        ),
                        "puntos": [
                            "Las lesiones o úlceras por presión (UPP) prolongan la estancia, provocan sepsis de tejidos blandos y reflejan fallas en el cuidado interdisciplinario. La escala de Braden estratifica el riesgo al ingreso y periódicamente evaluando seis dominios (percepción sensorial, humedad cutánea, actividad, movilidad, nutrición y fricción/cizallamiento, puntaje de 6 a 23): a menor puntaje, mayor riesgo (<=18 indica riesgo; 13–14 riesgo moderado; <=12 riesgo alto y <=9 muy alto), exigiendo inspección diaria activa de sacro, talones, trocánteres y occipucio.",
                            "Ante un puntaje de Braden <=18, el plan preventivo exige cuatro pilares coordinados con enfermería y nutrición: reposicionamiento programado cada 2 horas (evitando apoyar directamente sobre prominencias óseas o eritema no blanqueable), utilización de colchones de presión alternante o superficies de redistribución y descarga completa de talones ('talones flotantes'), manejo estricto de humedad/incontinencia con cremas de barrera y soporte nutricional adecuado (1.2–1.5 g/kg/día de proteína y corrección de déficits en desnutrición).",
                            "Las caídas hospitalarias generan fracturas de cadera, hematomas subdurales y pérdida irreversible de independencia. La escala de Morse evalúa seis ítems prácticos (antecedente de caídas en últimos 3 meses, diagnósticos secundarios, uso de ayudas para deambular, terapia intravenosa o catéter, características de la marcha y estado mental sobre sus propias limitaciones): puntajes >=45 señalan alto riesgo de caída y activan intervenciones intensivas desde el primer turno.",
                            "Las estrategias eficaces contra caídas son multifactoriales y centradas en la dignidad: mantener la cama baja con frenos activados, calzado antideslizante, iluminación nocturna adecuada, timbre y pertenencias al alcance, asistencia programada para el baño y revisión diaria para deprescribir fármacos de alto riesgo de caída (benzodiacepinas, hipnóticos Z, anticolinérgicos, opioides y antihipertensivos que causen hipotensión ortostática). Nunca uses sujeciones mecánicas ni barandales completos levantados como sustituto de vigilancia: aumentan paradójicamente el riesgo de lesiones graves y estrangulación.",
                        ],
                    },
                    {
                        "titulo": "Delirium hospitalario: criterios CAM, paquete HELP y deprescripción segura",
                        "rotulos": [
                            "Reconocimiento y CAM",
                            "Paquete multicomponente HELP",
                            "Fármacos a evitar (Beers)",
                            "Manejo de agitación grave",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-seguridad",
                            "Abordaje preventivo y terapéutico del delirium hospitalario mediante tamizaje CAM y paquete HELP.",
                        ),
                        "puntos": [
                            "El delirium es una falla cerebral aguda caracterizada por inicio súbito, curso fluctuante y alteración nuclear de la atención que afecta a 20–30 % de los adultos mayores hospitalizados (y hasta 70 % en UCI), duplicando la mortalidad y acelerando el deterioro cognitivo. Su fenotipo más común es el delirium hipoactivo (somnolencia, apatía, retiro), frecuentemente mal etiquetado como 'depresión' o 'paciente tranquilo'. El instrumento de tamizaje de referencia es el CAM (Confusion Assessment Method), positivo cuando concurren los criterios 1 (inicio agudo y curso fluctuante) + 2 (inatención) + ya sea 3 (pensamiento desorganizado) O 4 (nivel de conciencia alterado).",
                            "Hasta 30–40 % de los episodios de delirium intrahospitalario son prevenibles con intervenciones no farmacológicas sistematizadas como el paquete HELP (Hospital Elder Life Program). Sus seis componentes operativos son: reorientación cognitiva y actividades terapéuticas diarias, corrección sensorial inmediata (asegurar gafas y auxiliares auditivos limpios y puestos), protocolo no farmacológico de sueño (silencio nocturno, luces tenues, agrupar toma de signos vitales), movilización temprana evitando encamamiento, hidratación y nutrición adecuadas, y retiro precoz de cualquier dispositivo restrictivo (sonda Foley, vías innecesarias).",
                            "La revisión farmacológica diaria es indispensable tanto para prevenir como para revertir el delirium. Siguiendo los criterios de Beers de la Sociedad Americana de Geriatría, deben evitarse estrictamente las benzodiacepinas (salvo abstinencia alcohólica o de benzodiacepinas), los anticolinérgicos de primera generación (difenhidramina, hidroxicina, escopolamina, antidepresivos tricíclicos, oxibutinina), la meperidina y los antihistamínicos H2 cuando existen alternativas. Ante todo delirium nuevo, busca causas médicas reversibles: infección (neumonía, IVU), hipoxemia, retención urinaria, impactación fecal, dolor mal controlado o trastornos hidroelectrolíticos.",
                            "No existe ningún fármaco aprobado para prevenir o acortar la duración del delirium, y los antipsicóticos NO deben usarse rutinariamente ni en delirium hipoactivo. Reserva dosis mínimas de antipsicóticos (p. ej. haloperidol 0.25–0.5 mg o quetiapina en parkinsonismo/demencia por cuerpos de Lewy) exclusivamente para agitación hiperactiva severa con peligro físico inminente para el paciente o el personal cuando fracasaron las medidas de desescalamiento verbal, verificando previamente el intervalo QTc y reevaluando la suspensión diaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Anciano de 81 años hospitalizado por fractura vertebral comienza súbitamente por la tarde a perder el hilo de la conversación, no logra recitar los meses del año al revés y habla incoherencias con fluctuación respecto a la mañana. ¿Es CAM positivo y qué ordenas primero?",
                            "respuesta": "Sí, CAM positivo: cumple 1 (inicio agudo fluctuante) + 2 (inatención al fallar meses al revés) + 3 (pensamiento desorganizado). Primero busca causas orgánicas reversibles (dolor, retención urinaria, hipoxemia, infección, fármacos), activa paquete HELP y evita benzodiacepinas.",
                        },
                    },
                    {
                        "titulo": "Prevención de Infecciones Asociadas a la Atención de la Salud (IAAS)",
                        "rotulos": [
                            "Higiene de manos (OMS)",
                            "Paquete NAVM",
                            "Paquete IVU-catéter (CAUTI)",
                            "Paquete bacteriemia CVC",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-seguridad",
                            "Paquetes preventivos basados en evidencia para reducir NAVM, infecciones urinarias por catéter y bacteriemias por CVC.",
                        ),
                        "puntos": [
                            "Las Infecciones Asociadas a la Atención de la Salud (IAAS) constituyen un indicador directo de calidad y seguridad hospitalaria. La medida individual más costo-efectiva y universal es el apego riguroso a los 5 Momentos para la Higiene de Manos de la OMS (antes de tocar al paciente, antes de realizar una tarea limpia/aséptica, después del riesgo de exposición a líquidos corporales, después de tocar al paciente y después del contacto con el entorno del paciente), prefiriendo solución alcoholada cuando las manos no están visiblemente sucias y lavado con agua y jabón ante esporas de Clostridioides difficile.",
                            "Para prevenir la neumonía asociada a ventilación mecánica (NAVM), los paquetes (bundles) de evidencia sólida integran: elevación de la cabecera de la cama a 30–45°, evaluación diaria de interrupción de sedación y prueba de ventilación espontánea para extubar lo antes posible, higiene bucal estructurada con cepillado dental, manejo adecuado de secreciones subglóticas, profilaxis racional de úlcera por estrés únicamente en pacientes con factores de riesgo (evitando uso indiscriminado de IBP) y evitar cambios programados innecesarios de los circuitos del ventilador.",
                            "La infección urinaria asociada a catéter (CAUTI) se previene principalmente evitando la inserción de sondas Foley por 'comodidad' o para cuantificar diuresis en pacientes continentes que pueden usar cómodo u orinal; las indicaciones válidas son retención urinaria aguda, medición estricta en paciente crítico inestable, cirugía urológica/prolongada o curación de úlceras sacras grado III–IV en incontinentes. Cuando la sonda es indispensable, exige técnica estéril de inserción, sistema de drenaje cerrado siempre por debajo del nivel vesical y auditoría diaria formal para retirarla en cuanto desaparezca la indicación.",
                            "Para erradicar la bacteriemia asociada a catéter venoso central (CLABSI), el paquete preventivo exige cinco pasos no negociables: higiene de manos estricta, precauciones máximas de barrera estéril durante la inserción (gorro, cubrebocas, bata estéril, guantes estériles y campo estéril que cubra todo el paciente), antisepsia cutánea con clorhexidina alcohólica al 2 % respetando tiempo de secado, selección óptima del sitio (preferir vena subclavia o yugular guiada por ultrasonido y evitar la vena femoral en adultos) y revisión diaria para retirar el catéter apenas deje de ser imprescindible.",
                        ],
                    },
                    {
                        "titulo": "Conciliación medicamentosa y Metas Internacionales de Seguridad del Paciente",
                        "rotulos": [
                            "Conciliación en transiciones",
                            "Identificación y comunicación",
                            "Medicamentos de alto riesgo",
                            "Cultura justa de seguridad",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Integración de conciliación medicamentosa en las transiciones de atención y las 6 Acciones Esenciales de Seguridad.",
                        ),
                        "puntos": [
                            "Más de 40 % de los errores graves de medicación ocurren en las transiciones de cuidado (ingreso hospitalario, traslado de terapia intensiva a piso y egreso al domicilio). La conciliación medicamentosa es un proceso estructurado en cuatro pasos: obtener la mejor historia farmacológica posible (contrastando al paciente/familiar, recetas previas, medicamentos de venta libre y herbolaria), compararla contra las indicaciones médicas nuevas, identificar y resolver discrepancias no intencionales (como omitir anticonvulsivos, levotiroxina o insulina, o duplicar antihipertensivos) y documentar y comunicar claramente al paciente los cambios realizados al alta.",
                            "Las Metas Internacionales de Seguridad del Paciente (adoptadas en México como las Acciones Esenciales para la Seguridad del Paciente, AESP) estandarizan barreras contra errores catastróficos. La Meta 1 obliga a identificar al paciente con al menos dos identificadores (nombre completo y fecha de nacimiento, nunca número de cama) antes de administrar fármacos, transfundir sangre o extraer muestras; la Meta 2 exige comunicación efectiva mediante el protocolo escuchar-escribir-leer-confirmar en órdenes verbales de urgencia o valores críticos de laboratorio, y entregas de guardia estructuradas con I-PASS o SBAR.",
                            "La Meta 3 protege el manejo de medicamentos de alto riesgo (electrolitos concentrados como KCl o NaCl hipertónico, insulinas, anticoagulantes, quimioterápicos y opioides): prohíbe almacenar electrolitos concentrados libremente en pisos generales, exige etiquetado de alerta visual y doble verificación independiente antes de su preparación y administración. Se complementa con la Meta 4 (procedimiento, paciente y sitio anatómico correctos con pausa de seguridad/tiempo fuera), Meta 5 (reducción de IAAS por higiene de manos) y Meta 6 (reducción del riesgo de daño por caídas).",
                            "Finalmente, la seguridad hospitalaria sostenible depende de construir una cultura justa no punitiva en la que el reporte voluntario de cuasifallas y eventos adversos sea visto como oportunidad de aprendizaje sistémico y no como persecución individual. Como residente de primer año, verificar alergias y dosis antes de firmar, cuestionar con respeto órdenes ambiguas y participar en las sesiones de morbimortalidad con enfoque de análisis causa-raíz (modelo del queso suizo de Reason) salva más vidas que cualquier intervención heroica aislada.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Escalas y paquetes preventivos esenciales en el pase de visita R1",
                    "columnas": ["Riesgo hospitalario", "Herramienta / Umbral", "Acción preventiva de primera línea"],
                    "filas": [
                        ["TEV en paciente médico", "Padua >=4 puntos", "HBPM (enoxaparina 40 mg/d; HNF si TFG <30) o CNI si sangrado"],
                        ["Úlceras por presión", "Braden <=18 (<=12 alto)", "Cambios posturales c/2 h, talones flotantes, piel seca, nutrición"],
                        ["Delirium", "CAM positivo (1+2+[3 o 4])", "Paquete HELP, buscar causa orgánica, evitar BZD y anticolinérgicos"],
                        ["Caídas", "Morse >=45 alto riesgo", "Cama baja, deprescribir sedantes, baño asistido; NO sujeciones"],
                        ["IAAS (CVC / Foley)", "Auditoría diaria de líneas", "Retiro inmediato sin indicación, higiene de manos, clorhexidina 2 %"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener colocada una sonda vesical o un catéter venoso central 'por si acaso' sin indicación médica vigente, disparando el riesgo diario de CAUTI, CLABSI y delirium.",
                    "Prescribir benzodiacepinas (diazepam, lorazepam) o difenhidramina para tratar el insomnio o la agitación del delirium en adultos mayores hospitalizados.",
                    "Identificar a un paciente únicamente por su número de cama ('el de la 204') o transcribir órdenes verbales sin realizar lectura de confirmación (read-back).",
                    "Egresar a un paciente polimedicado sin conciliar sus medicamentos crónicos previos ni explicar por escrito qué fármacos se suspendieron, ajustaron o iniciaron.",
                ],
                "perlas": [
                    "En el pase de visita diario aplica la pregunta de los dos dispositivos: ¿este paciente realmente necesita hoy su sonda Foley y su catéter central?",
                    "El delirium hipoactivo es el más frecuente y el más letal porque pasa inadvertido; aplica activamente el tamizaje CAM en todo adulto mayor con cambio sutil de conducta.",
                    "No toda hospitalización exige HBPM: calcula siempre Padua (y riesgo de sangrado) para proteger al paciente de alto riesgo sin sobretratar al de bajo riesgo.",
                    "Las sujeciones mecánicas y los cuatro barandales arriba NO previenen caídas: aumentan la agitación, el delirium y las lesiones graves por intento de escape.",
                    "La higiene de manos con alcohol-gel basta para casi todos los patógenos, pero ante Clostridioides difficile es obligatorio lavar con agua y jabón para arrastrar esporas.",
                ],
            },
            "guion": {
                "entrada": "En esta cuarta lección nos enfocaremos en la seguridad del paciente hospitalizado: el conjunto de escudos clínicos que distinguen una medicina interna moderna y compasiva de una hospitalización plagada de complicaciones evitables.",
                "puentes": [
                    "Iniciemos con la prevención de tromboembolia venosa mediante la escala de Padua y la selección segura entre tromboprofilaxis farmacológica y mecánica.",
                    "Pasemos a la protección de la piel y la movilidad segura utilizando las escalas de Braden para lesiones por presión y de Morse para caídas.",
                    "Ahora revisaremos el delirium intrahospitalario: cómo detectarlo con el método CAM, prevenirlo con el paquete HELP y evitar fármacos iatrogénicos.",
                    "A continuación aplicaremos los paquetes preventivos contra las principales infecciones nosocomiales: NAVM, IVU asociada a catéter y bacteriemia por catéter central.",
                    "Concluiremos integrando la conciliación medicamentosa en cada transición de cuidado junto con las seis Metas Internacionales de Seguridad del Paciente.",
                ],
                "cierre": "Cada día que retiras a tiempo una sonda innecesaria, ajustas una tromboprofilaxis, concilias una receta y evitas una benzodiacepina, estás practicando la medicina preventiva de más alto impacto del hospital.",
            },
            "tarjetas": [
                card("¿Qué variables otorgan 3 puntos cada una en la escala de Padua para riesgo de TEV en pacientes médicos?", "Cáncer activo, antecedente de TEV previo, movilidad reducida >=3 días y trombofilia conocida (puntaje >=4 indica alto riesgo de TEV)."),
                card("¿Qué tromboprofilaxis está indicada en un paciente con Padua >=4 y hemorragia digestiva activa o plaquetas <50,000/µL?", "Profilaxis mecánica mediante compresión neumática intermitente (CNI) o medias de compresión graduada, reevaluando diariamente cuándo es seguro anticoagular."),
                card("¿Qué seis dominios evalúa la escala de Braden y qué puntaje indica riesgo de lesiones por presión?", "Percepción sensorial, humedad, actividad, movilidad, nutrición y fricción/cizallamiento; puntaje <=18 indica riesgo (<=12 alto riesgo)."),
                card("¿Cuáles son los criterios diagnósticos del algoritmo CAM (Confusion Assessment Method) para delirium?", "Presencia obligatoria de (1) inicio agudo y curso fluctuante + (2) inatención, combinados con (3) pensamiento desorganizado O (4) nivel de conciencia alterado."),
                card("¿Qué seis componentes no farmacológicos conforman el paquete HELP para prevenir el delirium hospitalario?", "Reorientación cognitiva, corrección visual/auditiva (gafas/audífonos), higiene del sueño sin fármacos, movilización temprana, hidratación/nutrición y retiro de dispositivos."),
                card("¿En qué única situación clínica las benzodiacepinas son primera línea en un paciente con delirium?", "Únicamente en el delirium secundario a síndrome de abstinencia alcohólica (delirium tremens) o abstinencia de benzodiacepinas; en los demás casos lo empeoran."),
                card("¿Cuál es la medida de prevención más eficaz contra la infección urinaria asociada a catéter (CAUTI)?", "Evitar la colocación innecesaria de la sonda vesical (solo por indicación médica estricta) y auditar diariamente su retiro temprano."),
                card("¿Qué cinco elementos integran el paquete preventivo contra bacteriemia asociada a catéter venoso central (CLABSI)?", "Higiene de manos, barrera estéril máxima, clorhexidina alcohólica 2 %, evitar acceso femoral en adultos (preferir subclavia/yugular) y retiro diario si ya no es necesario."),
                card("¿Cuándo es obligatorio lavar las manos con agua y jabón en lugar de utilizar únicamente solución alcoholada?", "Cuando las manos están visiblemente sucias con sangre/fluidos y tras atender pacientes con infección por patógenos formadores de esporas como Clostridioides difficile."),
                card("¿En qué momentos específicos del proceso hospitalario es obligatorio realizar la conciliación medicamentosa?", "En toda transición de cuidado: al ingreso hospitalario, en traslados entre áreas/servicios (ej. UCI a piso) y al egreso hospitalario."),
                card("Según la Meta Internacional 1 (AESP 1), ¿qué datos deben utilizarse para identificar correctamente a un paciente?", "Al menos dos identificadores (nombre completo y fecha de nacimiento), nunca el número de cama ni el diagnóstico."),
                card("¿Qué exige la Meta Internacional 3 (AESP 3) respecto a los electrolitos concentrados como KCl en áreas de hospitalización?", "Retirarlos del almacenamiento libre en pisos generales, resguardarlos con etiquetado de alto riesgo y aplicar doble verificación independiente antes de su preparación/administración."),
            ],
            "preguntas": [
                preg(
                    "Una paciente de 76 años con obesidad (IMC 32) ingresa por insuficiencia cardiaca descompensada con indicación de reposo relativo en cama por al menos 4 días; TFG 58 mL/min y sin riesgo de sangrado. ¿Cuál es su puntaje de Padua y la conducta correcta?",
                    [
                        "Padua 2 puntos; no requiere profilaxis farmacológica ni mecánica",
                        "Padua 6 puntos (movilidad 3 + edad 1 + IC 1 + IMC 1); indicar tromboprofilaxis farmacológica con HBPM (enoxaparina 40 mg SC c/24 h)",
                        "Padua 4 puntos; indicar únicamente aspirina 100 mg/día",
                        "Padua 7 puntos; iniciar warfarina sin puenteo",
                    ],
                    1,
                    "Suma 6 puntos (>=4 alto riesgo); con TFG >30 y sin riesgo hemorrágico, la HBPM (enoxaparina 40 mg SC/d) es la profilaxis de elección (la aspirina no sustituye a la heparina).",
                ),
                preg(
                    "Un varón de 80 años hospitalizado por pielonefritis despierta al segundo día somnoliento, desorientado en tiempo, incapaz de mantener la atención en preguntas sencillas y con marcada fluctuación respecto al turno matutino. ¿Qué intervención farmacológica debes EVITAR categóricamente?",
                    [
                        "Evaluar y corregir hipoxemia o desequilibrio electrolítico",
                        "Colocar sus lentes y auxiliar auditivo y retirar la sonda urinaria si ya no se requiere",
                        "Administrar lorazepam IV o difenhidramina para inducir el sueño nocturno",
                        "Investigar retención urinaria, dolor o progresión séptica",
                    ],
                    2,
                    "Las benzodiacepinas y los anticolinérgicos como difenhidramina precipitan y prolongan el delirium en adultos mayores (criterios de Beers).",
                ),
                preg(
                    "Para reducir las infecciones asociadas a catéter venoso central (CLABSI) en la unidad de Medicina Interna, ¿qué combinación refleja fielmente el paquete de medidas basado en evidencia?",
                    [
                        "Antisepsia con alcohol isopropílico simple, guantes no estériles y acceso femoral rutinario",
                        "Cambio profiláctico de todo catéter central cada 72 horas aunque no tenga signos de infección",
                        "Aplicar antibiótico profiláctico sistémico diario mientras permanezca el catéter",
                        "Higiene de manos, barrera estéril máxima, clorhexidina alcohólica 2 %, preferir subclavia/yugular evitando femoral y revisión diaria para retiro precoz",
                    ],
                    3,
                    "El paquete CLABSI (estudio Keystone/Pronovost) demostró reducir drásticamente las bacteriemias con estas 5 medidas; el recambio rutinario programado no se recomienda.",
                ),
                preg(
                    "Un paciente de 69 años con evento vascular cerebral isquémico extenso presenta hemiplejia derecha, incontinencia urinaria, hipoalbuminemia y puntaje de Braden de 11. ¿Cuál es el conjunto de medidas prioritario?",
                    [
                        "Reposicionamiento cada 2 horas, superficie de redistribución de presión con talones flotantes, barrera cutánea contra humedad y soporte nutricional proteico",
                        "Masaje vigoroso sobre las áreas enrojecidas del sacro cada 4 horas",
                        "Colocar sonda Foley indefinida únicamente para evitar humedad cutánea sin cambios posturales",
                        "Usar donas inflables bajo el sacro y restringir proteínas a 0.6 g/kg/día",
                    ],
                    0,
                    "Braden <=12 es alto riesgo de UPP; los masajes sobre eritema y los dispositivos tipo dona empeoran la isquemia local y están proscritos.",
                ),
                preg(
                    "Una mujer de 74 años hospitalizada por descompensación de EPOC recibe nebulizaciones con bromuro de ipratropio y esteroide sistémico; tiene puntaje de Morse de 60. ¿Cuál es la intervención más segura contra caídas?",
                    [
                        "Colocar sujeción mecánica en ambas muñecas durante la noche",
                        "Cama baja con frenos, timbre accesible, calzado antideslizante, asistencia programada al baño y revisión/deprescripción de fármacos que causan mareo u ortostatismo",
                        "Levantar los cuatro barandales completos para impedir que baje sola de la cama",
                        "Indicar zolpidem nocturno para que no se levante al baño",
                    ],
                    1,
                    "Las medidas multifactoriales sin sujeciones reducen caídas reales; las sujeciones, los cuatro barandales y los hipnóticos Z elevan el riesgo de caídas graves y fracturas.",
                ),
                preg(
                    "Un residente recibe por teléfono de laboratorio un valor crítico de potasio de 6.6 mEq/L de un paciente en piso. Conforme a la Meta Internacional 2 de comunicación efectiva, ¿qué procedimiento debe seguir?",
                    [
                        "Anotarlo mentalmente y revisar al paciente al terminar la nota actual",
                        "Pedir a la enfermera que lo verifique solo por el número de cama",
                        "Escuchar, escribir en la bitácora/expediente, leer de vuelta al interlocutor (read-back) y confirmar dos identificadores del paciente y la cifra exacta",
                        "Repetir la muestra al día siguiente para confirmar antes de registrarlo",
                    ],
                    2,
                    "La comunicación de valores críticos exige el ciclo completo escuchar-escribir-leer-confirmar con dos identificadores del paciente.",
                ),
                preg(
                    "Al revisar las indicaciones de ingreso de un paciente de 65 años con epilepsia y diabetes hospitalizado por celulitis, notas que se ordenaron antibióticos pero se omitió su levetiracetam crónico y su insulina glargina. ¿Qué proceso de seguridad falló?",
                    [
                        "La escala de Braden cutánea",
                        "El paquete de prevención de NAVM",
                        "La verificación de sitio quirúrgico correcto",
                        "La conciliación medicamentosa al ingreso hospitalario",
                    ],
                    3,
                    "La omisión no intencional de medicamentos crónicos esenciales al ingreso es la falla clásica que previene la conciliación medicamentosa sistemática.",
                ),
                preg(
                    "¿Cuál de las siguientes SÍ constituye una indicación médica válida para mantener una sonda vesical (Foley) en un paciente hospitalizado?",
                    [
                        "Retención urinaria aguda obstructiva o medición horaria estricta de diuresis en un paciente hemodinámicamente inestable en choque",
                        "Cuantificación rutinaria de líquidos en un paciente estable y continente",
                        "Comodidad del personal de enfermería en un adulto mayor con movilidad lenta",
                        "Obtención de muestra única para examen general de orina en paciente capaz de miccionar espontáneamente",
                    ],
                    0,
                    "Mantener la sonda Foley exclusivamente ante indicaciones validadas (retención aguda, inestabilidad hemodinámica, cirugía urológica, UPP sacras grado III–IV) reduce drásticamente las CAUTI.",
                ),
            ],
            "caso": {
                "titulo": "Auditoría de seguridad R1: rescatando a una paciente mayor de la iatrogenia hospitalaria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en tu piso a una mujer de 79 años con neumonía comunitaria, reposo en cama esperado >4 días, sin antecedente de sangrado, plaquetas 240,000/µL y TFG 62 mL/min. En urgencias le colocaron sonda Foley 'para medir orina' aunque es continente y estable, y no tiene tromboprofilaxis indicada. ¿Cuál es tu primera acción de seguridad al ingreso?",
                        "opciones": [
                            {"t": "Calcular Padua (5 puntos: movilidad 3 + edad 1 + infección 1), iniciar enoxaparina 40 mg SC c/24 h y ordenar retiro inmediato de la sonda Foley sin indicación válida", "ok": True, "ir": "n2", "fb": "Excelente enfoque preventivo: cubriste alto riesgo de TEV y eliminaste de inmediato el principal factor de riesgo de CAUTI y delirium."},
                            {"t": "Mantener la sonda Foley durante toda la estancia y diferir la tromboprofilaxis hasta ver si desarrolla edema de piernas", "ok": False, "ir": "n1", "fb": "Doble omisión peligrosa: la sonda sin indicación multiplica las infecciones urinarias y esperar edema para actuar anula el concepto de profilaxis."},
                            {"t": "Indicar únicamente aspirina 100 mg diarios como tromboprofilaxis médica", "ok": False, "ir": "n1", "fb": "La aspirina no es una tromboprofilaxis adecuada en el paciente médico hospitalizado con Padua >=4."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la madrugada del día 2, otro médico prescribió difenhidramina 50 mg IV porque la paciente 'no podía dormir'. Al pase de visita del día 3 la encuentras inatenta, con habla inconexa y fluctuación respecto a la mañana (CAM positivo), aunque sin agresividad física. ¿Cuál es la conducta más segura?",
                        "opciones": [
                            {"t": "Indicar lorazepam 2 mg IV cada 8 horas para controlar la confusión", "ok": False, "ir": "n2", "fb": "Grave error: las benzodiacepinas empeoran y prolongan el delirium no alcohólico y aumentan el riesgo de caídas."},
                            {"t": "Indicar haloperidol 5 mg IV y sujeción mecánica profiláctica", "ok": False, "ir": "n2", "fb": "Contraindicado: sin peligro físico inminente no se usan antipsicóticos (y menos 5 mg en una anciana) ni sujeciones mecánicas."},
                            {"t": "Suspender de inmediato la difenhidramina, descartar causas orgánicas (hipoxemia, electrolitos, sepsis), activar el paquete HELP (gafas, reorientación, higiene de sueño, movilización) y reevaluar diariamente", "ok": True, "ir": "n3", "fb": "Manejo ejemplar basado en evidencia: eliminaste el agente anticolinérgico desencadenante y activaste medidas multicomponente HELP."},
                        ],
                    },
                    "n3": {
                        "texto": "Al sexto día la paciente se recupera por completo de la neumonía y del delirium, lista para egresar a casa. Toma habitualmente metformina, losartán y levotiroxina (suspendidos temporalmente al ingreso), y egresará completando 3 días de amoxicilina-clavulanato. ¿Cómo aseguras un egreso libre de errores?",
                        "opciones": [
                            {"t": "Entregar únicamente la receta del antibiótico asumiendo que ella recordará reanudar sus fármacos crónicos", "ok": False, "ir": "n3", "fb": "Falla clásica de conciliación medicamentosa: la omisión al egreso provoca descompensaciones evitables y reingresos tempranos."},
                            {"t": "Realizar conciliación medicamentosa formal verificando reinicio seguro de losartán, levotiroxina y metformina, entregar lista escrita comprensible con horarios y datos de alarma y confirmar comprensión (teach-back) con la paciente y su familia", "ok": True, "ir": "fin", "fb": "Transición de cuidado de alta seguridad: integraste conciliación formal, educación clara y confirmación de entendimiento."},
                            {"t": "Indicar que suspenda indefinidamente sus medicamentos previos hasta que vea a su médico familiar en 3 meses", "ok": False, "ir": "n3", "fb": "Suspender sin indicación antihipertensivos, levotiroxina y antidiabéticos provocará descontrol crónico y morbilidad prevenible."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Misión cumplida en seguridad hospitalaria. Previniste TEV y CAUTI, revertiste un delirium iatrogénico sin sedantes peligrosos y ejecutaste una conciliación medicamentosa impecable al alta.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASH 2018 Guidelines for Management of Venous Thromboembolism: Prophylaxis for Hospitalized Medical Patients", "anio": 2018, "url": "https://ashpublications.org/bloodadvances/article/2/22/3198/16115/American-Society-of-Hematology-2018-guidelines-for"},
                {"nombre": "AGS — Updated AGS Beers Criteria for Potentially Inappropriate Medication Use in Older Adults", "anio": 2023, "url": "https://agsjournals.onlinelibrary.wiley.com/doi/10.1111/jgs.18372"},
                {"nombre": "SHEA/IDSA/APIC Practice Recommendation — Strategies to Prevent Catheter-Associated Urinary Tract Infections and CLABSI", "anio": 2023, "url": "https://www.cambridge.org/core/journals/infection-control-and-hospital-epidemiology/article/sheaidsaapic-practice-recommendation-strategies-to-prevent-catheterassociated-urinary-tract-infections-in-acute-care-hospitals-2022-update/"},
                {"nombre": "Consejo de Salubridad General (México) — Acciones Esenciales para la Seguridad del Paciente (AESP)", "anio": 2023, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5692439&fecha=16/06/2023"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b1-valoracion-preoperatoria",
            "numero": 5,
            "anio": "R1",
            "bloque": 1,
            "titulo": "Valoración preoperatoria del paciente médico",
            "subtitulo": "Estratificación cardiovascular (RCRI/ACC-AHA 2024), riesgo pulmonar (ARISCAT), anticoagulantes, antiagregantes, insulina, antihipertensivos y esteroides",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo ACC/AHA 2024 (RCRI y METs), ARISCAT pulmonar, manejo de anticoagulantes, insulina/SGLT2 y dosis de estrés",
            "preguntaInicial": "Un varón de 67 años con cardiopatía isquémica estable, fibrilación auricular en apixabán y diabetes en glargina + empagliflozina será sometido a colectomía electiva y sube dos pisos sin disnea: ¿necesita prueba de estrés cardiaco, requiere puenteo con heparina y cuándo suspendes sus fármacos?",
            "resumen": {
                "intro": "Una de las interconsultas más frecuentes para el internista es la valoración preoperatoria de pacientes con multimorbilidad programados para cirugía no cardiaca. El propósito de esta evaluación jamás es firmar una 'autorización quirúrgica' burocrática, sino estratificar objetivamente los riesgos cardiovascular y pulmonar, detectar condiciones activas que exijan diferir una cirugía electiva, evitar estudios innecesarios y emitir instrucciones milimétricas sobre anticoagulantes, antiagregantes, insulina, SGLT2, antihipertensivos y esteroides.",
                "secciones": [
                    {
                        "titulo": "Riesgo cardiovascular perioperatorio: RCRI, METs y guías ACC/AHA 2024",
                        "rotulos": [
                            "Algoritmo ACC/AHA 2024",
                            "Índice RCRI de Lee",
                            "Capacidad funcional (METs)",
                            "Cuándo pedir pruebas",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-preoperatoria",
                            "Algoritmo integral de valoración preoperatoria: riesgo cardiaco (ACC/AHA 2024), pulmonar (ARISCAT) y fármacos.",
                        ),
                        "puntos": [
                            "El enfoque estructurado de las guías AHA/ACC 2024 para cirugía no cardiaca sigue una secuencia paso a paso. Paso 1: identificar si la cirugía es de emergencia (p. ej. aneurisma roto o isquemia mesentérica), donde no se retrasa el quirófano por estudios cardiacos y el internista optimiza en paralelo. Paso 2: descartar condiciones cardiacas activas o inestables —síndrome coronario agudo reciente, insuficiencia cardiaca descompensada, arritmias de alto grado o estenosis aórtica severa sintomática—, las cuales obligan a diferir cualquier cirugía electiva hasta su estabilización y tratamiento específico.",
                            "En el Paso 3 se combina el riesgo quirúrgico intrínseco (<1 % bajo vs >=1 % elevado como cirugía abdominal mayor, torácica, ortopédica mayor o vascular) con el Índice de Riesgo Cardiaco Revisado (RCRI de Lee, 1 punto cada variable): cirugía de alto riesgo (intraperitoneal, intratorácica o vascular suprainguinal), cardiopatía isquémica, insuficiencia cardiaca, EVC o AIT previo, diabetes dependiente de insulina y creatinina >2.0 mg/dL; 0 puntos implican bajo riesgo (<1 %) y >=2 puntos riesgo cardiovascular elevado.",
                            "En el Paso 4 se evalúa la capacidad funcional: alcanzar >=4 equivalentes metabólicos (METs) —operativamente, subir un tramo de escaleras o caminar cuesta arriba sin disnea ni angina, o puntuar >34 en el cuestionario DASI (Duke Activity Status Index)— predice excelente reserva cardiopulmonar. Incluso si el paciente tiene RCRI elevado, si su capacidad funcional es >=4 METs puede proceder directamente a la cirugía sin pruebas adicionales de estrés cardiaco ni biomarcadores innecesarios, salvo vigilancia clínica habitual.",
                            "Las pruebas de estrés farmacológico con imagen (ecocardiograma con dobutamina o gammagrafía de perfusión) y biomarcadores como BNP/NT-proBNP o troponina basal se reservan estrictamente para pacientes con riesgo quirúrgico y clínico elevado (RCRI >=2) cuya capacidad funcional es baja (<4 METs) o desconocida Y SOLO si un hallazgo anormal cambiaría realmente el plan perioperatorio (por ejemplo, modificar la técnica quirúrgica, intensificar monitorización o considerar cuidados paliativos). La revascularización coronaria profiláctica en enfermedad coronaria estable NO reduce el infarto ni la mortalidad perioperatoria (estudio CARP).",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 68 años con antecedente de EVC hace 2 años y diabetes en insulina glargina (creatinina 1.2 mg/dL) programado para hemicolectomía laparoscópica electiva; camina 30 minutos diarios y sube 2 pisos sin síntomas. Calcula RCRI y decide si solicita prueba de estrés.",
                            "respuesta": "RCRI = 3 puntos (cirugía intraperitoneal + antecedente de EVC + diabetes insulinodependiente -> riesgo elevado). Sin embargo, su capacidad funcional es >=4 METs (sube 2 pisos sin síntomas), por lo que según ACC/AHA 2024 NO requiere prueba de estrés cardiaco y procede optimizando su medicación.",
                        },
                    },
                    {
                        "titulo": "Estratificación de riesgo pulmonar perioperatorio (ARISCAT) y optimización",
                        "rotulos": [
                            "Escala ARISCAT",
                            "Pruebas sin rutina",
                            "Cese tabáquico y SAOS",
                            "Estrategias postoperatorias",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Evaluación preoperatoria integrada del riesgo pulmonar (ARISCAT), antitrombóticos y control metabólico.",
                        ),
                        "puntos": [
                            "Las complicaciones pulmonares postoperatorias (atelectasias, neumonía, insuficiencia respiratoria o broncoespasmo) igualan en morbilidad a las cardiacas. La escala ARISCAT predice este riesgo con siete variables: edad (>50 y >80 años), SpO2 basal (<=95 % y <=90 %), infección respiratoria en el último mes, anemia (Hb <=10 g/dL), incisión abdominal superior o intratorácica, duración (>2 h y >3 h) y cirugía de urgencia: <26 bajo riesgo, 26–44 intermedio y >=45 alto riesgo (>40 % de complicaciones).",
                            "Un error sumamente costoso y frecuente es ordenar radiografía de tórax, espirometría o gasometría arterial de manera rutinaria antes de cualquier operación. Las guías clínicas establecen que NO debe solicitarse radiografía de tórax ni pruebas de función pulmonar preoperatorias en pacientes asintomáticos sin enfermedad cardiopulmonar conocida; la espirometría se reserva principalmente para cirugía de resección pulmonar o para diagnosticar/optimizar disnea inexplicada o EPOC/asma mal controlados.",
                            "Las medidas preoperatorias modificables más eficaces incluyen optimizar el control de asma y EPOC (asegurando broncodilatadores inhalados hasta el día de la cirugía y difiriendo cirugía electiva 2–4 semanas tras una infección respiratoria aguda), corregir anemia ferropénica significativa, tamizar apnea obstructiva del sueño (SAOS) con el cuestionario STOP-BANG (continuando CPAP propio en el postoperatorio) y aconsejar el cese del tabaquismo idealmente 4 a 8 semanas antes, aunque suspender en cualquier momento reduce la carboxihemoglobina y beneficia la cicatrización.",
                            "En el periodo postoperatorio inmediato, los pacientes con ARISCAT intermedio o alto se benefician de un paquete de protección pulmonar que comprende analgesia multimodal eficaz (incluyendo analgesia epidural torácica en cirugía abdominal superior/torácica para evitar hipoventilación por dolor y sobredosis de opioides), descompresión gástrica selectiva (evitando sondas nasogástricas de rutina), cabecera elevada, movilización y deambulación temprana, y ejercicios supervisados de respiración profunda y expansión pulmonar.",
                        ],
                    },
                    {
                        "titulo": "Manejo perioperatorio de anticoagulantes (warfarina/ACODs) y antiagregantes",
                        "rotulos": [
                            "Warfarina y puenteo selectivo",
                            "ACODs sin puenteo",
                            "Aspirina perioperatoria",
                            "Terapia dual y stents",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Calendario operativo de suspensión y reinicio de warfarina, ACODs y antiagregantes según riesgo hemorrágico y trombótico.",
                        ),
                        "puntos": [
                            "El manejo de anticoagulantes equilibra el riesgo hemorrágico del procedimiento (mínimo vs bajo-moderado vs alto) contra el riesgo trombótico individual. Suspende warfarina 5 días antes en riesgo no mínimo (meta INR <1.5). Tras el estudio BRIDGE, el puenteo con HBPM NO se realiza de rutina en FA de bajo-moderado riesgo (triplica sangrados sin reducir EVC) y se reserva SOLO para alto riesgo trombótico: prótesis mecánica mitral/antigua, TEV <3 meses, trombofilia severa o FA con CHA2DS2-VASc >=7 o EVC <3 meses.",
                            "Los ACODs (apixabán, rivaroxabán, edoxabán y dabigatrán) tienen vida media corta y nunca requieren puenteo con heparina (protocolo PAUSE). Apixabán y rivaroxabán se suspenden 1 día completo antes en riesgo hemorrágico bajo-moderado y 2 días antes en riesgo alto; dabigatrán con TFG <50 mL/min se extiende a 2 y 4 días respectivamente. Tras confirmar hemostasia postoperatoria, se reinician a las 24 horas en riesgo bajo-moderado y a las 48–72 horas en riesgo alto.",
                            "Respecto a la aspirina (AAS), en pacientes que la consumen para prevención primaria puede suspenderse 7 días antes o descontinuarse definitivamente. En prevención secundaria (cardiopatía isquémica, EVC previo, enfermedad arterial periférica), mantener dosis baja de AAS (81–100 mg/día) durante el perioperatorio suele ser seguro en la mayoría de cirugías no cardiacas (equilibrando el riesgo trombótico), suspendiéndola únicamente en procedimientos de espacio cerrado con riesgo hemorrágico catastrófico como neurocirugía intracraneal, cirugía espinal intradural o cirugía de cámara posterior ocular.",
                            "En portadores de stents coronarios con terapia antiagregante dual (DAPT: AAS + inhibidor P2Y12 como clopidogrel, prasugrel o ticagrelor), la suspensión prematura dispara la trombosis del stent con mortalidad cercana al 50 %. Idealmente se difiere toda cirugía electiva al menos 3–6 meses tras un stent liberador de fármaco (DES) en síndrome coronario crónico y 6–12 meses tras un SCA; si la cirugía es urgente-sensible al tiempo (>1–3 meses), se discute con cardiología continuar AAS y suspender temporalmente el inhibidor P2Y12 (clopidogrel y ticagrelor 5 días antes; prasugrel 7 días antes), reiniciándolo en cuanto exista hemostasia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 72 años con FA no valvular (CHA2DS2-VASc = 4, sin EVC reciente) en tratamiento con apixabán 5 mg c/12 h (TFG 68 mL/min), programada para artroplastia total de cadera (alto riesgo hemorrágico). ¿Cuándo suspende apixabán y requiere puenteo con enoxaparina?",
                            "respuesta": "Suspende apixabán 2 días completos antes de la cirugía (última dosis 3 días antes por la noche) y NO requiere puenteo con heparina; reinicia anticoagulación a las 48–72 h tras confirmar hemostasia (puede usar dosis profiláctica de HBPM en las primeras 24–48 h si procede).",
                        },
                    },
                    {
                        "titulo": "Manejo perioperatorio de diabetes mellitus, insulina y suspensión de SGLT2",
                        "rotulos": [
                            "Metas glucémicas",
                            "Ajuste de insulina basal",
                            "Suspensión de SGLT2",
                            "Metformina y GLP-1",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-preoperatoria",
                            "Esquema de ajuste perioperatorio de insulinas, inhibidores SGLT2, hipoglucemiantes orales y agonistas GLP-1.",
                        ),
                        "puntos": [
                            "El estrés quirúrgico eleva cortisol y catecolaminas induciendo hiperglucemia, que empeora la función neutrofílica, la cicatrización y aumenta las infecciones de sitio quirúrgico. Sin embargo, el control glucémico excesivamente estricto (<110 mg/dL) incrementa las hipoglucemias graves y la mortalidad; por ello, la meta glucémica perioperatoria universal recomendada es de 140 a 180 mg/dL (con monitoreo capilar cada 4–6 horas mientras dure el ayuno y corrección con insulina rápida subcutánea, o infusión intravenosa continua de insulina en cirugías prolongadas, pacientes críticos o glucemias persistentemente >180–200 mg/dL).",
                            "El ajuste de insulinas sigue una regla práctica: reduce la insulina basal de acción prolongada (glargina, detemir, degludec) en 20 % (administra 75–80 % de la dosis habitual) la noche previa o mañana de la cirugía, y en NPH aplica 50 % de la dosis matutina. En DM tipo 1 JAMÁS suspendas completamente la insulina basal durante el ayuno por riesgo inmediato de cetoacidosis; las insulinas prandiales rápidas sí se omiten mientras persista el ayuno.",
                            "Los inhibidores del cotransportador sodio-glucosa tipo 2 (iSGLT2: empagliflozina, dapagliflozina, canagliflozina, ertugliflozina) representan una trampa perioperatoria crítica: deben suspenderse obligatoriamente 3 días antes de la cirugía (4 días antes para ertugliflozina) debido al riesgo bien documentado de cetoacidosis diabética euglucémica (acidosis metabólica con brecha aniónica elevada y cetonemia significativa pese a glucemias normales <200–250 mg/dL), favorecida por el ayuno, la reducción de insulina y el aumento de glucagón. No se reinician hasta que el paciente tolere completamente la vía oral y esté hemodinámicamente estable.",
                            "En cuanto a otros antidiabéticos, la metformina se omite el día de la cirugía (y se mantiene suspendida 48 horas si hay administración de contraste yodado con deterioro renal o inestabilidad hemodinámica, para evitar acidosis láctica); las sulfonilureas (glibenclamida, glimepirida) y glinidas se suspenden la mañana de la cirugía por alto riesgo de hipoglucemia durante el ayuno; y los agonistas del receptor GLP-1 (semaglutida, dulaglutida, liraglutida) exigen evaluación conjunta con anestesiología por su efecto de vaciamiento gástrico retardado y riesgo de broncoaspiración (valorando dieta líquida previa o suspensión conforme a las guías anestésicas actuales).",
                        ],
                    },
                    {
                        "titulo": "Antihipertensivos, estatinas y dosis de estrés de corticoesteroides",
                        "rotulos": [
                            "Betabloqueadores y estatinas",
                            "IECA y ARA-II",
                            "Supresión del eje HPA",
                            "Dosis de estrés por cirugía",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b1-svg-preoperatoria",
                            "Conducta perioperatoria sobre fármacos cardiovasculares y protocolo de cobertura esteroidea según magnitud quirúrgica.",
                        ),
                        "puntos": [
                            "Los betabloqueadores deben CONTINUARSE ininterrumpidamente durante todo el perioperatorio en los pacientes que ya los reciben de forma crónica (Clase I), pues su retiro brusco provoca taquicardia de rebote, hipertensión e isquemia miocárdica. Por el contrario, NO deben iniciarse betabloqueadores el mismo día de la cirugía (el ensayo POISE demostró que iniciar metoprolol agudamente el día quirúrgico aumenta la mortalidad total y los EVC por hipotensión y bradicardia); si existe nueva indicación, deben titularse al menos 7 días antes. Las estatinas también se continúan sin interrupción por su efecto estabilizador de placa.",
                            "Respecto a los inhibidores de la ECA (IECA) y antagonistas del receptor de angiotensina II (ARA-II), la evidencia más reciente sugiere omitirlos habitualmente durante las 24 horas previas a la cirugía no cardiaca en pacientes tratados únicamente por hipertensión para reducir episodios de hipotensión intraoperatoria refractaria bajo anestesia general, reiniciándolos tan pronto como el paciente esté euvolémico y normotenso (generalmente 24–48 horas postoperatorias). Sin embargo, en insuficiencia cardiaca con FEVI reducida o hipertensión severa de difícil control se individualiza su continuación. Los calcioantagonistas y la clonidina se continúan (la clonidina causa hipertensión severa de rebote si se suspende).",
                            "En usuarios crónicos de corticoesteroides, el riesgo de crisis suprarrenal aguda (hipotensión refractaria a líquidos y vasopresores) depende de la supresión del eje HPA: 1) Sin supresión (<5 mg/día de prednisona o <3 semanas) -> continuar dosis habitual; 2) Supresión confirmada (>=20 mg/día de prednisona por >=3 semanas o rasgos de Cushing) -> requiere obligatoriamente dosis de estrés perioperatoria; 3) Zona intermedia (5–20 mg/día por >=3 semanas) -> valorar con cortisol 8:00 AM o cobertura según cirugía.",
                            "Cuando existe supresión del eje HPA, la hidrocortisona se ajusta al estrés quirúrgico: en procedimientos menores bajo anestesia local basta la dosis habitual; en cirugía moderada (colecistectomía, artroplastia, histerectomía) administra hidrocortisona 50–75 mg IV en la inducción seguida de 20–25 mg IV c/8 h por 24 horas y retorno a basal; y en cirugía mayor (colectomía, torácica o vascular) administra 100 mg IV en la inducción seguidos de 50 mg IV c/8 h por 24 horas y descenso gradual diario.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de manejo farmacológico perioperatorio",
                    "columnas": ["Fármaco / Clase", "Conducta preoperatoria recomendada", "Fundamento clínico clave"],
                    "filas": [
                        ["Warfarina", "Suspender 5 d antes (INR <1.5); puenteo SOLO alto riesgo", "BRIDGE: puenteo rutinario en FA aumenta sangrado sin reducir EVC"],
                        ["ACODs (apixabán/rivaroxabán)", "Suspender 1 d (bajo riesgo) o 2 d (alto riesgo); SIN puenteo", "Vida media corta predecible (PAUSE); ajustar más en dabigatrán + ERC"],
                        ["Insulina basal / iSGLT2", "Reducir basal 20 %; suspender iSGLT2 3–4 días antes", "Nunca suspender basal en DM1; SGLT2 causa CAD euglucémica"],
                        ["Betabloqueador / Estatina", "CONTINUAR siempre; no iniciar BB el mismo día", "Previene rebote isquémico; inicio agudo aumenta EVC (POISE)"],
                        ["Esteroides (>=20 mg >=3 sem)", "Hidrocortisona 50–75 mg (moderada) o 100 mg (mayor) IV", "Previene crisis adrenal e hipotensión refractaria intraoperatoria"],
                    ],
                },
                "banderas_rojas": [
                    "Suspender completamente la insulina basal en un paciente con diabetes mellitus tipo 1 por estar en ayuno preoperatorio, precipitando cetoacidosis diabética.",
                    "Mantener un inhibidor SGLT2 (empagliflozina/dapagliflozina) hasta el día de la cirugía, exponiendo al paciente a cetoacidosis diabética euglucémica con glucemia casi normal.",
                    "Iniciar betabloqueadores a dosis plenas la mañana de la cirugía o suspender bruscamente un betabloqueador o clonidina crónicos.",
                    "Indicar puenteo con enoxaparina terapéutica de forma rutinaria a pacientes con fibrilación auricular de bajo-moderado riesgo o usuarios de ACODs, multiplicando hemorragias mayores.",
                ],
                "perlas": [
                    "En cirugía no cardiaca, un paciente que sube un tramo de escaleras sin disnea ni angina (>=4 METs) rara vez se beneficia de pruebas de estrés cardiaco preoperatorias.",
                    "Jamás escribas 'paciente autorizado para cirugía'; redacta 'riesgo cardiovascular RCRI X (bajo/elevado), riesgo pulmonar ARISCAT Y, con las siguientes recomendaciones de optimización'.",
                    "La radiografía de tórax y la espirometría rutinarias en pacientes sanos asintomáticos no reducen complicaciones y solo generan falsos positivos y retrasos.",
                    "En un paciente en ayuno postoperatorio que recibió iSGLT2 recientemente y presenta acidosis metabólica con AG alta y glucosa de 170 mg/dL, piensa inmediatamente en CAD euglucémica.",
                    "Si un paciente crónicamente esteroideo presenta choque intraoperatorio refractario a cristaloides y vasopresores, administra hidrocortisona 100 mg IV sin esperar cortisol sérico.",
                ],
            },
            "guion": {
                "entrada": "Cerramos este primer bloque de Medicina Interna R1 con una de las responsabilidades más visibles del internista en el hospital: la valoración preoperatoria del paciente médico complejo.",
                "puentes": [
                    "Comencemos revisando el algoritmo cardiovascular ACC/AHA 2024, el índice RCRI de Lee y el papel decisivo de la capacidad funcional en METs.",
                    "Pasemos ahora a la estratificación del riesgo pulmonar mediante la escala ARISCAT y las medidas que realmente reducen complicaciones respiratorias.",
                    "A continuación desglosaremos el manejo seguro de anticoagulantes —warfarina, puenteo selectivo y ACODs— junto con los antiagregantes plaquetarios.",
                    "Revisaremos después el control glucémico perioperatorio, la regla de reducir 20 % la insulina basal y la suspensión obligatoria de inhibidores SGLT2.",
                    "Y cerraremos con antihipertensivos, estatinas y las dosis exactas de estrés de corticoesteroides en pacientes con supresión del eje suprarrenal.",
                ],
                "cierre": "Una valoración preoperatoria sobresaliente no frena cirugías con estudios innecesarios: anticipa riesgos reales, protege contra sangrados, cetoacidosis y crisis adrenales, y acompaña al equipo quirúrgico con recomendaciones claras y basadas en evidencia.",
            },
            "tarjetas": [
                card("¿Cuáles son las 6 variables del Índice de Riesgo Cardiaco Revisado (RCRI de Lee) en valoración preoperatoria?", "Cirugía de alto riesgo (intraperitoneal, intratorácica o vascular suprainguinal), cardiopatía isquémica, IC, EVC/AIT previo, diabetes con insulina y creatinina >2.0 mg/dL."),
                card("Según las guías ACC/AHA 2024, ¿qué conducta procede si un paciente con RCRI elevado tiene capacidad funcional >=4 METs?", "Proceder directamente a la cirugía sin pruebas adicionales de estrés cardiaco, pues alcanzar >=4 METs (subir un tramo de escaleras) predice buena reserva cardiopulmonar."),
                card("¿Qué siete variables integran la escala ARISCAT de riesgo pulmonar perioperatorio y qué puntaje define alto riesgo?", "Edad, SpO2 basal, infección respiratoria reciente (<1 mes), Hb <=10 g/dL, sitio de incisión, duración >2 h y cirugía de urgencia; puntaje >=45 indica alto riesgo."),
                card("¿Cuándo está justificado el 'puenteo' con HBPM al suspender warfarina en el periodo perioperatorio?", "Únicamente en pacientes de alto riesgo trombótico (prótesis valvular mecánica mitral/antigua, TEV <3 meses, trombofilia severa o FA con CHA2DS2-VASc >=7 o EVC <3 meses); nunca de rutina."),
                card("¿Cuántos días antes de una cirugía se suspenden apixabán o rivaroxabán y requieren terapia puente?", "1 día antes en riesgo hemorrágico bajo-moderado y 2 días antes en riesgo hemorrágico alto (sin terapia puente con heparina en ningún caso)."),
                card("¿Por qué el ensayo POISE contraindica iniciar betabloqueadores el mismo día de una cirugía no cardiaca?", "Porque el inicio agudo el día quirúrgico incrementa la mortalidad total y los eventos vasculares cerebrales por hipotensión y bradicardia; solo deben continuarse los ya prescritos."),
                card("¿Cómo debe ajustarse la insulina basal de acción prolongada (glargina/degludec) la noche previa a la cirugía?", "Reducir la dosis en 20 % (administrar 75–80 % de la dosis habitual) y nunca suspenderla por completo en DM1; omitir únicamente las insulinas prandiales durante el ayuno."),
                card("¿Cuántos días antes de una cirugía electiva deben suspenderse los inhibidores SGLT2 y por qué complicación específica?", "3 días antes (empagliflozina, dapagliflozina, canagliflozina) o 4 días antes (ertugliflozina) para prevenir cetoacidosis diabética euglucémica perioperatoria."),
                card("¿Cuál es la meta glucémica perioperatoria recomendada en el paciente médico hospitalizado?", "Entre 140 y 180 mg/dL, evitando metas estrictas (<110 mg/dL) que elevan el riesgo de hipoglucemia severa y mortalidad."),
                card("¿Qué conducta se recomienda habitualmente respecto a IECA y ARA-II la mañana de una cirugía no cardiaca en HTA?", "Omitirlos las 24 horas previas a la cirugía para reducir episodios de hipotensión intraoperatoria refractaria bajo anestesia, reiniciándolos una vez estable en el postoperatorio."),
                card("¿Qué pacientes en esteroides crónicos se consideran con supresión confirmada del eje HPA y requieren dosis de estrés?", "Quienes reciben >=20 mg/día de prednisona (o equivalente) por >=3 semanas o presentan fenotipo clínico de síndrome de Cushing."),
                card("¿Cuál es la dosis de estrés estándar de hidrocortisona en un paciente con supresión del eje HPA sometido a cirugía mayor?", "Hidrocortisona 100 mg IV en la inducción anestésica, seguida de 50 mg IV cada 8 horas durante 24 horas y descenso gradual del 50 % diario hasta la dosis basal."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 66 años con diabetes en insulina y antecedente de IAM hace 4 años (sin angina actual) será sometido a colectomía electiva. Sube dos pisos de escaleras cargando bolsas sin disnea ni dolor torácico (>=4 METs). Conforme a las guías ACC/AHA 2024, ¿cuál es la recomendación preoperatoria?",
                    [
                        "Solicitar obligatoriamente gammagrafía de perfusión con dipiridamol y coronariografía profiláctica",
                        "Proceder a la cirugía sin pruebas adicionales de estrés cardiaco, manteniendo su terapia médica óptima (estatina, betabloqueador si lo toma) y control glucémico",
                        "Diferir la cirugía 6 meses para realizar ecocardiograma transesofágico",
                        "Iniciar metoprolol 100 mg la mañana de la cirugía aunque nunca lo haya tomado",
                    ],
                    1,
                    "Aunque su RCRI es >=2, una capacidad funcional demostrada >=4 METs permite proceder a la cirugía sin pruebas de estrés cardiaco ni revascularización profiláctica.",
                ),
                preg(
                    "Una mujer de 61 años con diabetes tipo 2 tratada con insulina glargina 30 UI nocturna, metformina y empagliflozina 10 mg/día está programada para histerectomía abdominal en 5 días. ¿Qué instrucciones exactas debes dar sobre sus antidiabéticos?",
                    [
                        "Suspender glargina por completo la noche previa y mantener empagliflozina hasta la mañana de la cirugía",
                        "Duplicar la metformina y continuar empagliflozina para lograr glucemia <100 mg/dL",
                        "Suspender empagliflozina 3 días antes (riesgo de CAD euglucémica), reducir glargina 20 % (a 24 UI) la noche previa y omitir metformina el día de la cirugía",
                        "Mantener todos los fármacos idénticos sin ajuste durante el ayuno",
                    ],
                    2,
                    "Los iSGLT2 se suspenden 3 días antes para prevenir CAD euglucémica, la insulina basal se reduce 20 % y la metformina se omite el día quirúrgico.",
                ),
                preg(
                    "Un varón de 74 años con fibrilación auricular paroxística (CHA2DS2-VASc = 3, sin EVC previo) anticoagulado con warfarina será sometido a resección de colon electiva. ¿Cuál es el manejo anticoagulante basado en evidencia (ensayo BRIDGE)?",
                    [
                        "Continuar warfarina con INR de 2.5 durante la colectomía",
                        "Suspender warfarina 5 días antes e indicar obligatoriamente puenteo con enoxaparina 1 mg/kg c/12 h",
                        "Suspender warfarina 1 día antes y administrar vitamina K 10 mg IV de rutina",
                        "Suspender warfarina 5 días antes (meta INR <1.5) SIN terapia puente con heparina, reiniciando tras hemostasia quirúrgica",
                    ],
                    3,
                    "En FA con riesgo trombótico bajo-moderado (CHA2DS2-VASc 3), el puenteo con HBPM aumenta sangrados mayores sin reducir eventos tromboembólicos.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes SÍ tiene indicación formal de terapia puente con heparina (HBPM/HNF) al suspender warfarina antes de una cirugía mayor?",
                    [
                        "Paciente portadora de prótesis valvular mecánica en posición mitral",
                        "Paciente con FA no valvular y CHA2DS2-VASc de 2",
                        "Paciente con trombosis venosa profunda provocada hace 2 años",
                        "Paciente anticoagulado con rivaroxabán por FA con CHA2DS2-VASc de 4",
                    ],
                    0,
                    "Las válvulas mecánicas mitrales conllevan muy alto riesgo trombótico y requieren puenteo; los usuarios de ACODs nunca requieren puenteo.",
                ),
                preg(
                    "Un paciente de 55 años con artritis reumatoide recibe prednisona 25 mg diarios desde hace 8 meses y presenta facies cushingoide. Está programado para reemplazo total de rodilla (cirugía de estrés moderado). ¿Cuál es el esquema perioperatorio correcto de esteroides?",
                    [
                        "Suspender la prednisona 7 días antes para mejorar la cicatrización de la herida",
                        "Administrar dosis de estrés con hidrocortisona 50–75 mg IV en la inducción seguida de 20–25 mg IV c/8 h por 24 h y regreso a su dosis habitual",
                        "Mantener únicamente su dosis oral sin ningún refuerzo ni vigilancia por tener bajo riesgo",
                        "Administrar dexametasona 100 mg IV diarios durante 14 días",
                    ],
                    1,
                    "Con >=20 mg/día por >=3 semanas y fenotipo Cushing existe supresión confirmada del eje HPA; una cirugía moderada requiere hidrocortisona 50–75 mg IV iniciales.",
                ),
                preg(
                    "Una mujer de 48 años completamente sana, no fumadora y asintomática, acude a valoración preoperatoria para colecistectomía laparoscópica electiva. ¿Qué estudios pulmonares preoperatorios están indicados?",
                    [
                        "Radiografía de tórax PA y lateral obligatoria más espirometría con broncodilatador",
                        "Gasometría arterial basal y tomografía de tórax simple",
                        "Ningún estudio pulmonar de rutina: en pacientes sanos asintomáticos ni la Rx de tórax ni la espirometría mejoran desenlaces",
                        "Polisomnografía nocturna obligatoria previa a anestesia general",
                    ],
                    2,
                    "Tanto las guías de Medicina Interna como de Anestesiología contraindican estudios pulmonares de rutina en pacientes asintomáticos sin patología cardiopulmonar.",
                ),
                preg(
                    "Un paciente hipertenso en tratamiento crónico con losartán 50 mg/día, atorvastatina 40 mg/día y bisoprolol 5 mg/día (por cardiopatía isquémica) se opera mañana de nefrectomía parcial. ¿Cuál es la indicación más segura para la mañana de la cirugía?",
                    [
                        "Suspender los tres fármacos 48 horas antes de la cirugía",
                        "Continuar losartán y suspender bisoprolol y atorvastatina",
                        "Suspender bisoprolol para evitar bradicardia intraoperatoria",
                        "Continuar bisoprolol y atorvastatina sin interrupción y considerar omitir losartán durante las 24 horas previas para disminuir el riesgo de hipotensión intraoperatoria refractaria",
                    ],
                    3,
                    "Betabloqueadores crónicos y estatinas siempre se continúan; los ARA-II/IECA en HTA suelen omitirse la mañana de la cirugía para evitar hipotensión bajo inducción anestésica.",
                ),
                preg(
                    "Al segundo día postoperatorio de cirugía abdominal, una paciente diabética que olvidó suspender dapagliflozina presenta náusea, taquipnea, glucosa capilar de 168 mg/dL, pH 7.21, HCO3 11 mEq/L, AG 25 y cetonemia elevada. ¿Cuál es el diagnóstico y tratamiento?",
                    [
                        "Cetoacidosis diabética euglucémica inducida por iSGLT2; iniciar líquidos IV, infusión de insulina IV con dextrosa concomitante y reposición de potasio",
                        "Acidosis láctica leve autolimitada sin necesidad de insulina por tener glucosa <200 mg/dL",
                        "Alcalosis metabólica por vómitos postoperatorios",
                        "Hipoglucemia reactiva por ayuno que solo requiere suspender insulina",
                    ],
                    0,
                    "La CAD euglucémica por iSGLT2 cursa con glucemia <200–250 mg/dL pero requiere el protocolo completo de cetoacidosis con insulina IV + dextrosa para frenar la cetogénesis.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta preoperatoria R1: el paciente multimórbido rumbo a colectomía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te solicitan valoración preoperatoria para un varón de 67 años programado en 10 días para colectomía derecha electiva por cáncer de colon. Antecedentes: cardiopatía isquémica estable (IAM hace 5 años, sin angina), FA no valvular (CHA2DS2-VASc = 4, sin EVC) en apixabán 5 mg c/12 h, DM2 en glargina 28 UI/noche + empagliflozina 10 mg/d, metoprolol 50 mg/d y atorvastatina 40 mg/d. Creatinina 1.1 mg/dL (TFG 70). Sube dos pisos de escaleras diariamente sin síntomas (>=4 METs). ¿Qué decides respecto al riesgo cardiaco y pruebas de estrés?",
                        "opciones": [
                            {"t": "Calcular RCRI = 3 (cirugía intraperitoneal + cardiopatía isquémica + DM con insulina); dado que mantiene capacidad funcional >=4 METs y sin condiciones cardiacas activas, procede a cirugía sin prueba de estrés cardiaco y sin retrasar su oncología", "ok": True, "ir": "n2", "fb": "Aplicación impecable del algoritmo ACC/AHA 2024: identificaste RCRI elevado pero evitaste pruebas inútiles gracias a su capacidad funcional >=4 METs."},
                            {"t": "Diferir la cirugía oncológica para realizar gammagrafía cardiaca y cateterismo coronario profiláctico", "ok": False, "ir": "n1", "fb": "Incorrecto: con >=4 METs y cardiopatía estable, las pruebas de estrés y la revascularización profiláctica no reducen mortalidad y retrasan la cirugía oncológica."},
                            {"t": "Informar riesgo RCRI = 0 porque no ha tenido angina en los últimos 5 años", "ok": False, "ir": "n1", "fb": "Error de cálculo: el antecedente de cardiopatía isquémica, la cirugía intraperitoneal y el uso de insulina suman 3 puntos en el RCRI."},
                        ],
                    },
                    "n2": {
                        "texto": "Ahora debes redactar las instrucciones exactas para apixabán, metoprolol y atorvastatina considerando que la colectomía es una cirugía de alto riesgo hemorrágico y su TFG es de 70 mL/min. ¿Cuál es la indicación correcta?",
                        "opciones": [
                            {"t": "Suspender apixabán 5 días antes e indicar puenteo terapéutico con enoxaparina 1 mg/kg c/12 h, y suspender metoprolol el día previo", "ok": False, "ir": "n2", "fb": "Doble error: los ACODs nunca requieren puenteo con heparina, y suspender un betabloqueador crónico provoca taquicardia e isquemia de rebote."},
                            {"t": "Suspender apixabán 2 días completos antes de la cirugía SIN terapia puente (reiniciar a las 48–72 h tras hemostasia) y CONTINUAR metoprolol y atorvastatina sin interrupción", "ok": True, "ir": "n3", "fb": "Precisión de especialista: respetaste el protocolo PAUSE para ACODs en alto riesgo hemorrágico y protegiste el miocardio manteniendo betabloqueador y estatina."},
                            {"t": "Mantener apixabán hasta la mañana de la cirugía para evitar trombosis por cáncer", "ok": False, "ir": "n2", "fb": "Peligroso: operar una colectomía bajo efecto pleno de apixabán produce hemorragia quirúrgica mayor."},
                        ],
                    },
                    "n3": {
                        "texto": "Por último, debes emitir la pauta segura para su diabetes mellitus (insulina glargina 28 UI nocturnas + empagliflozina 10 mg/día) y definir la meta glucémica intrahospitalaria. ¿Qué escribes en tu nota de valoración?",
                        "opciones": [
                            {"t": "Suspender empagliflozina 3 días antes (prevención de CAD euglucémica), reducir glargina 20 % (a 22 UI) la noche previa y fijar meta glucémica perioperatoria de 140–180 mg/dL con esquema de corrección", "ok": True, "ir": "fin", "fb": "Manejo perioperatorio impecable: previniste tanto la cetoacidosis euglucémica como la hipoglucemia intraoperatoria."},
                            {"t": "Suspender tanto glargina como empagliflozina únicamente la mañana de la cirugía y buscar glucemia estricta de 80–100 mg/dL", "ok": False, "ir": "n3", "fb": "Error doble: empagliflozina requiere suspenderse 3 días antes, y la meta <110 mg/dL eleva el riesgo de hipoglucemia letal."},
                            {"t": "Mantener empagliflozina por su efecto cardioprotector y duplicar glargina por el estrés quirúrgico", "ok": False, "ir": "n3", "fb": "Peligroso: mantener iSGLT2 dispara el riesgo de CAD euglucémica y duplicar basal en ayuno provocará hipoglucemia grave."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Valoración preoperatoria magistral. Estratificaste riesgo sin pruebas innecesarias, manejaste ACODs y betabloqueadores con precisión y blindaste al paciente contra la cetoacidosis euglucémica por iSGLT2.",
                    },
                },
            },
            "guias": [
                {"nombre": "AHA/ACC/ACS/ASNC/HRS/SCA/SCCT/SCMR/SVM — 2024 Guideline for Perioperative Cardiovascular Management for Noncardiac Surgery", "anio": 2024, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001285"},
                {"nombre": "CHEST Clinical Practice Guideline — Perioperative Management of Antithrombotic Therapy (Douketis JD et al.)", "anio": 2022, "url": "https://journal.chestnet.org/article/S0012-3692(22)01359-9/fulltext"},
                {"nombre": "ADA — Standards of Care in Diabetes: Diabetes Care in the Hospital & Perioperative Glycemic Management", "anio": 2024, "url": "https://diabetesjournals.org/care/article/47/Supplement_1/S295/153946/16-Diabetes-Care-in-the-Hospital-Standards-of-Care"},
                {"nombre": "Association of Anaesthetists / Royal College of Physicians / Society for Endocrinology — Perioperative Glucocorticoid Management", "anio": 2020, "url": "https://associationofanaesthetists-publications.onlinelibrary.wiley.com/doi/10.1111/anae.14963"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(1, build_lessons(), anio="R1")
