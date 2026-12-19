"""Generador de Medicina Interna R4 Bloque 1: Integración Clínica y Manejo de Casos de Alta Complejidad.
Produce apps/study/galeria/mi-r4-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r4-b1-svg-cpc-experto",
        "Razonamiento diagnóstico experto y casos clínico-patológicos",
        "Illness scripts · Bayes en cascada · Desesgo cognitivo · CPC y HScore · Auditoría Goldman",
        [
            ("Bayes Serial", "Momios pretest x LR1 x LR2 con independencia", "Actualiza probabilidades en cascada cuando las pruebas miden ejes distintos; evita sobreestimar certeza por dependencia condicional o ignorar tasa base."),
            ("Desesgo Activo", "Pausa diagnóstica, red team y esquema TWED", "Neutraliza cierre prematuro, diagnostic momentum y search satisficing buscando datos discordantes, sesgos afectivos y amenazas letales no descartadas."),
            ("CPC Complejo", "Línea de tiempo, pivote y mimetizadores sistémicos", "Contrasta navaja de Occam vs dictamen de Hickam; considera HLH (HScore >=169), IgG4, VEXAS, linfoma oculto y tuberculosis extrapulmonar diseminada."),
            ("Auditoría", "Taxonomía DEER, autopsia y clases de Goldman", "Goldman I/II revelan discrepancias diagnósticas con impacto terapéutico real. Usa cada sesión CPC para calibrar confianza vs exactitud probabilística."),
        ],
        nota="El clínico experto no acierta por intuición infalible: explicita incertidumbre, recalibra probabilidades y busca activamente evidencia que refute su hipótesis.",
    )
    write_clinical_svg(
        "mi-r4-b1-svg-multimorbilidad",
        "Gestión integral del paciente multimórbido complejo",
        "Fragilidad (CFS) · Beers 2023 / STOPP-START v3 · Cascadas · Time-to-benefit · Desprescripción",
        [
            ("Complejidad", "Multimorbilidad, fragilidad y carga de tratamiento", "Diferencia comorbilidad índice de multimorbilidad real. Evalúa CFS de Rockwood, sarcopenia y carga terapéutica (NICE NG56 / principios de Ariadne)."),
            ("Polifarmacia", "Cascadas de prescripción y ajustes renales reales", "Detecta amlodipino->diurético, AINE->IECA o metoclopramida->levodopa. Usa CKD-EPI 2021 y cistatina C en sarcopenia; vigila carga anticolinérgica (ACB)."),
            ("Priorización", "Time-to-benefit vs expectativa de vida y 5Ms", "Reconcilia guías conflictivas jerarquizando NNT vs NNH, riesgos competitivos y lo que importa al paciente. Flexibiliza HbA1c y PA en fragilidad avanzada."),
            ("Desprescripción", "Algoritmo de 5 pasos y retiro gradual seguro", "Concilia, estima riesgo-beneficio, prioriza retiro, ejecuta tapering (IBP, benzodiacepinas, ISRS, esteroides, betabloqueadores) y monitoriza rebote."),
        ],
        nota="Prescribir menos pero con mayor precisión terapéutica suele mejorar supervivencia funcional, adherencia y seguridad en polifarmacia extrema.",
    )
    write_clinical_svg(
        "mi-r4-b1-svg-cronico-critico",
        "Paciente crónicamente crítico y hospitalización prolongada",
        "PIICS / PICS · Transición UCI->piso · Traqueostomía y PEG · Rehabilitación · Egreso complejo",
        [
            ("CCI y PIICS", ">=8 días UCI, falla orgánica y síndrome PICS", "Inflamación persistente, inmunosupresión y catabolismo (PIICS) generan sarcopenia, infecciones recurrentes y secuelas físicas, cognitivas y psiquiátricas."),
            ("Transición UCI", "Entrega I-PASS y depuración farmacológica", "Revisa estabilidad respiratoria/hemodinámica, retira dispositivos fútiles y suspende fármacos heredados de UCI sin indicación (IBP, antipsicóticos, sedantes)."),
            ("Vía Aérea/PEG", "Traqueostomía segura y cuidados de gastrostomía", "Con válvula Passy-Muir DESINFLA SIEMPRE el balón. Si decanulación <7 días no fuerces reinserción a ciegas; asegura vía aérea oral y busca experto."),
            ("Rehab y Egreso", "Nutrición 1.3-2.0 g/kg/d, disfagia y plan familiar", "Evalúa MRC (<48 ICUAW), tamiza disfagia (FEES), previene delirium con ABCDEF y capacita al cuidador en aspiración, PEG, alarmas y metas de cuidado."),
        ],
        nota="La supervivencia al egreso de la UCI es solo la mitad del trayecto: la coordinación interdisciplinaria define la recuperación funcional real a un año.",
    )
    write_clinical_svg(
        "mi-r4-b1-svg-cardiorrenal-hps",
        "Síndrome cardiorrenal, SHP y portopulmonar",
        "SCR 1-5 · Natriuresis y VExUS · SHP (burbujas tardías) · PoPH (CCD) · ACLF / SHR-LRA",
        [
            ("SCR y Riñón", "Congestión venosa renal y WRF permisivo", "La PVC alta impulsa el deterioro renal más que el bajo gasto aislado. Un alza leve de creatinina con descongestión efectiva no obliga a suspender GDMT."),
            ("Descongestión", "UNa 2 h (>50-70 mEq/L) y bloqueo secuencial", "Escala asa si UNa <50-70 mEq/L o uresis <100-150 mL/h; combina tiazida, acetazolamida (ADVOR) o iSGLT2. Vigila potasio con quelantes (SZC/patirómer)."),
            ("SHP vs PoPH", "Vasodilatación intrapulmonar vs vasoconstricción", "SHP: A-a >=15 mmHg (>=20 si >64 a) + eco burbujas tardío (>=3-6 ciclos); prioriza MELD. PoPH: mPAP >20, PCP <=15, RVP >2 UW; evita BB no selectivos."),
            ("Falla Crónica", "ACLF, SHR-LRA y decisiones multiorgánicas", "En SHR-LRA vigila sobrecarga pulmonar con albúmina + terlipresina. Deriva oportunamente a trasplante dual (corazón/hígado-riñón) o cuidados paliativos."),
        ],
        nota="Tratar la congestión venosa de forma guiada por fisiología y distinguir SHP de PoPH en cirrosis cambia radicalmente el pronóstico y la elegibilidad a trasplante.",
    )
    write_clinical_svg(
        "mi-r4-b1-svg-transicion-adulto",
        "Medicina de transición: del adolescente al adulto",
        "Six Core Elements 3.0 · ACHD · Fibrosis quística · EIM · Reumatología juvenil",
        [
            ("Marco 3.0", "Transición gradual desde 12-14 a hasta 21-25 a", "Got Transition Six Core Elements 3.0: política, seguimiento, preparación (TRAQ), planeación conjunta, transferencia con resumen portable y confirmación."),
            ("ACHD y FQ", "Fallot/Fontan/Eisenmenger y moduladores CFTR", "En Fontan vigila FALD y enteropatía perdedora de proteínas; en Fallot QRS >180 ms. En FQ monitoriza CYP3A4/hígado por ETI y tamizaje anual de CFRD."),
            ("Metabólicas", "Hiperamonemia aguda en ciclo de la urea y EIM", "Suspende proteína, inicia dextrosa IV alta, depuradores (benzoato/fenilbutirato) y hemodiálisis si amonio elevado persistente o deterioro neurológico."),
            ("Reuma y Ley", "AIJ, LES juvenil, teratogenicidad y autonomía", "Vigila uveítis asintomática, SAM, nefritis lúpica y salud ósea. Asegura anticoncepción con MTX/MMF, confidencialidad legal >=18 años y abasto continuo."),
        ],
        nota="Transferir sin transición dispara la pérdida de seguimiento entre los 18 y 21 años, elevando descompensaciones evitables, ingresos de urgencia y mortalidad.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Razonamiento diagnóstico experto y casos clínico-patológicos (CPC)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r4-b1-razonamiento-experto-cpc",
            "numero": 1,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Razonamiento diagnóstico experto y casos clínico-patológicos (CPC)",
            "subtitulo": "Resolución estructurada de casos multisistémicos, diagnóstico probabilístico en cascada, prevención de errores cognitivos y auditoría anatomoclínica",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Razonamiento bayesiano serial, scripts de enfermedad, taxonomía de sesgos cognitivos, metodología CPC (Occam vs Hickam, HScore) y auditoría Goldman",
            "preguntaInicial": "Como jefe de residentes diriges la sesión clínico-patológica de una mujer de 54 años con fiebre prolongada, pancitopenia, hiperferritinemia de 18,400 ng/mL, infiltrados pulmonares e insuficiencia hepática aguda tras tres semanas de tratamiento antibiótico infructuoso: ¿cómo desmontas el momento diagnóstico, integras razones de verosimilitud en serie y conduces una resolución CPC rigurosa?",
            "resumen": {
                "intro": "En el cuarto año de Medicina Interna, el dominio diagnóstico evoluciona desde reconocer síndromes típicos hacia gobernar la incertidumbre extrema en pacientes multisistémicos. El residente superior actúa como árbitro cognitivo del equipo: encapsula hallazgos en scripts de enfermedad de alta resolución, ejecuta cálculos bayesianos en serie respetando la dependencia condicional de las pruebas, neutraliza sesgos afectivos e institucionales y lidera sesiones clínico-patológicas (CPC) con rigor científico. Esta lección consolida la arquitectura mental del diagnosticador experto para resolver casos refractarios, detectar grandes mimetizadores y transformar el error diagnóstico en mejora sistémica mediante auditoría clínica.",
                "secciones": [
                    {
                        "titulo": "Arquitectura cognitiva experta: encapsulación e illness scripts",
                        "rotulos": [
                            "Encapsulación clínica",
                            "Illness scripts avanzados",
                            "Proceso dual calibrado",
                            "Metacognición en el R4",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-cpc-experto",
                            "Arquitectura integrada del razonamiento experto: actualización bayesiana, desesgo, análisis CPC y auditoría Goldman.",
                        ),
                        "puntos": [
                            "El internista experto comprime decenas de datos aislados en conceptos fisiopatológicos de alto nivel mediante encapsulación del conocimiento. En lugar de enumerar sodio bajo, fiebre vespertina, sudoración y granulomas caseificantes por separado, integra en segundos un síndrome consuntivo febril subagudo con secreción inadecuada de hormona antidiurética y alto riesgo de tuberculosis diseminada. Esta síntesis abstracta libera memoria de trabajo y permite comparar hipótesis competidoras complejas sin saturación cognitiva.",
                            "Cada script de enfermedad (illness script) articula tres componentes dinámicos: condiciones habilitantes (edad, inmunosupresión, exposición epidemiológica), falla fisiopatológica subyacente y consecuencias clínicas con su firma temporal. Mientras el residente inicial compara síntomas sueltos, el R4 contrasta guiones completos en busca de ausencias clave: un dato esperado que no aparece suele descartar una hipótesis con mayor potencia que un hallazgo inespecífico presente, evitando anclajes estériles en marcadores limítrofes.",
                            "La teoría del proceso dual adquiere madurez ejecutiva cuando el Sistema 1 genera hipótesis iniciales rápidas y la vigilancia metacognitiva decide con disciplina cuándo activar el Sistema 2 analítico. Reconocer indicadores de riesgo cognitivo —evolución atípica, falta de respuesta terapéutica esperada, multimorbilidad grave, reingreso temprano o fatiga de guardia— funciona como disparador obligatorio para detener la inercia y reconstruir el problema diagnóstico desde los datos crudos.",
                            "Durante la supervisión clínica, verbalizar en voz alta el puente entre calificadores semánticos, representación del problema y script activado convierte la experiencia tácita en enseñanza explícita. Formular una representación en una sola oración precisa obliga a distinguir ruido incidental de hallazgos cardinales y orienta la selección racional de pruebas discriminativas antes de solicitar baterías extensas que multiplican falsos positivos.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico probabilístico avanzado y teorema de Bayes en cascada",
                        "rotulos": [
                            "Momios y Bayes serial",
                            "Dependencia condicional",
                            "Falacia de tasa base",
                            "Regresión y Simpson",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-cpc-razonamiento-experto",
                            "Esquema de razonamiento diagnóstico experto: actualización probabilística en serie, desesgo y síntesis CPC.",
                        ),
                        "puntos": [
                            "Ante incertidumbre diagnóstica sustancial, encadenar pruebas exige trabajar en momios (odds = p / [1 − p]): los momios postest equivalen al producto de los momios pretest por cada razón de verosimilitud (LR). Al finalizar, la probabilidad postest se recupera con p = odds / (1 + odds). Este formalismo evita el error habitual de sumar probabilidades porcentuales de forma lineal cuando la sospecha es muy baja o muy alta.",
                            "Multiplicar razones de verosimilitud sucesivas solo es válido cuando las pruebas son condicionalmente independientes dada la presencia o ausencia de enfermedad. Solicitar ferritina, proteína C reactiva y velocidad de sedimentación como tres multiplicadores independientes de inflamación duplica artificialmente la certeza porque todas reflejan la misma respuesta de fase aguda; el clínico experto combina ejes ortogonales como imagen, microbiología y anatomía patológica.",
                            "La falacia de la tasa base ocurre al sobrevalorar una prueba con buena sensibilidad y especificidad en un escenario de prevalencia mínima. Incluso con sensibilidad del 95 % y especificidad del 95 % (LR+ = 19), ante una prevalencia de 0.5 %, la mayoría de los resultados positivos serán falsos positivos. Contextualizar siempre con epidemiología local, estación y comorbilidades previene cascadas diagnósticas dañinas.",
                            "Otros sesgos estadísticos frecuentes incluyen la regresión hacia la media —interpretar la normalización espontánea de un valor extremo como éxito de un tratamiento empírico— y la paradoja de Simpson, donde una asociación poblacional se invierte al estratificar por gravedad o sitio de atención. Reconocer estas trampas protege la toma de decisiones tanto en piso hospitalario como al leer estudios diagnósticos complejos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente inmunocomprometido tiene probabilidad pretest de 20 % (odds 0.25) de infección fúngica invasora. Se obtienen dos pruebas independientes: galactomanano sérico positivo (LR+ = 4) y tomografía pulmonar con signo del halo (LR+ = 5). ¿Cuál es la probabilidad postest exacta?",
                            "respuesta": "Odds pretest = 0.20 / 0.80 = 0.25. Multiplicando ambas LR independientes: 0.25 × 4 × 5 = 5.0. Probabilidad postest = 5.0 / (1 + 5.0) = 83.3 %. Como cruza ampliamente el umbral terapéutico, debe iniciarse antifúngico dirigido sin retrasar el tratamiento.",
                        },
                    },
                    {
                        "titulo": "Taxonomía profunda de sesgos cognitivos, afectivos y desesgo",
                        "rotulos": [
                            "Sesgos de cierre",
                            "Search satisficing",
                            "Sesgos afectivos y fatiga",
                            "Estrategias de desesgo",
                        ],
                        "puntos": [
                            "Más allá del anclaje y el cierre prematuro, el R4 debe detectar sesgos sutiles de alta letalidad. El search satisficing consiste en detener la búsqueda al hallar una anormalidad plausible —por ejemplo, una infección urinaria asintomática o una fractura menor— pasando por alto una segunda patología mortal coexistente como disección aórtica, endocarditis infecciosa o neoplasia oculta que explica el deterioro global real.",
                            "El diagnostic momentum institucional consolida etiquetas provisionales heredadas de urgencias o traslados externos hasta volverlas indiscutibles. Se agrava con el sesgo de autoridad, la obediencia jerárquica y el framing, donde una presentación inicial orientada hacia una especialidad predetermina la hipótesis del equipo. Revisar los datos crudos sin leer primero la conclusión previa constituye un antídoto práctico inmediato.",
                            "Los sesgos afectivos —empatía excesiva, aversión al paciente difícil o estigmatización por consumo de sustancias y enfermedad psiquiátrica— deforman el juicio clínico generando tanto errores de comisión (estudios innecesarios por ansiedad) como de omisión (minimizar síntomas somáticos graves). Reconocer la sobrecarga emocional, la privación de sueño y la fatiga decisional al final de la guardia es una competencia de seguridad del paciente.",
                            "El desesgo estructurado se apoya en tres hábitos reproducibles: aplicar la lista TWED (amenaza vital, qué falta, evidencia en contra y disposiciones afectivas o del entorno), designar un 'equipo rojo' (red team) en casos complejos cuya tarea explícita sea refutar la hipótesis dominante y documentar siempre una pregunta de contingencia: qué hallazgo nos obligaría a cambiar completamente de diagnóstico en las próximas veinticuatro horas.",
                        ],
                    },
                    {
                        "titulo": "Metodología del caso clínico-patológico (CPC) y lógica multisistémica",
                        "rotulos": [
                            "Disección cronológica",
                            "Pivote y matriz",
                            "Occam vs Hickam",
                            "Simulación de hipótesis",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-cpc-experto",
                            "Estructura de resolución de casos clínico-patológicos: jerarquización temporal, síndromes pivote y contraste diagnóstico.",
                        ),
                        "puntos": [
                            "La resolución experta de un CPC comienza construyendo una línea temporal exacta que distinga eventos prodrómicos, exposiciones, fármacos introducidos y la secuencia de afección orgánica. Colocar laboratorio e imagen sobre ese eje cronológico revela relaciones causales invisibles en listas desordenadas, como eosinofilia que antecede al exantema o lesión renal que inicia días después de un nuevo antibiótico o contraste.",
                            "A continuación se jerarquizan los datos en hallazgos duros (biopsias, citologías, hemocultivos positivos, imagen específica) frente a marcadores blandos o inespecíficos (fiebre aislada, leucocitosis discreta, elevación modesta de dímero D). Anclar el análisis en uno o dos pivotes objetivos reduce el espacio diagnóstico a categorías manejables y evita construir castillos etiológicos sobre un dato limítrofe o probablemente falso positivo.",
                            "En pacientes complejos el clínico debe arbitrar conscientemente entre la navaja de Occam (parsimonia etiológica: una sola enfermedad sistémica unifica múltiples órganos) y el dictamen de Hickam (múltiples enfermedades independientes coexisten, especialmente en adultos mayores o inmunocomprometidos). Un corolario útil de Saint recuerda que un mismo trastorno puede desencadenar complicaciones secundarias en cadena que simulan patologías distintas.",
                            "La selección final de la hipótesis CPC exige una matriz que pondere verosimilitud clínica, compatibilidad anatómica con el daño descrito y capacidad explicativa global sin forzar excepciones. Antes de revelar la patología, conviene nombrar explícitamente la prueba definitiva que habría confirmado el diagnóstico en vida y señalar qué pistas tempranas permitían anticiparlo sin esperar al desenlace anatomopatológico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 62 años con fiebre persistente de 39.6 °C, hepatoesplenomegalia, pancitopenia (Hb 8.1 g/dL, leucocitos 2,400/µL, plaquetas 48,000/µL), ferritina 11,500 ng/mL, triglicéridos 410 mg/dL, fibrinógeno 140 mg/dL y AST 185 U/L sin inmunosupresión previa conocida. ¿Cómo orientas el diagnóstico sindromático y etiológico?",
                            "respuesta": "El HScore supera ampliamente el umbral diagnóstico de 169 puntos (fiebre >39.4 °C = 49, organomegalia = 38, 3 citopenias = 34, ferritina >6,000 = 50, TG >354 = 64, fibrinógeno <=250 = 30, AST >=30 = 19; subtotal = 284 incluso antes del aspirado medular). Confirma alta probabilidad de síndrome hemofagocítico secundario (HLH) e impulsa de inmediato a buscar el disparador subyacente (linfoma T/B, infección o enfermedad autoinflamatoria).",
                        },
                    },
                    {
                        "titulo": "Grandes mimetizadores e incertidumbre diagnóstica extrema",
                        "rotulos": [
                            "Fiebre de origen oscuro",
                            "HLH y síndromes IgG4",
                            "VEXAS y autoinflamación",
                            "Pruebas terapéuticas",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-cpc-razonamiento-experto",
                            "Algoritmo visual para abordar fiebre prolongada, mimetizadores multisistémicos y pruebas terapéuticas controladas.",
                        ),
                        "puntos": [
                            "Los casos multisistémicos refractarios se concentran repetidamente en un grupo acotado de grandes mimetizadores: infecciones endémicas o indolentes (tuberculosis extrapulmonar, histoplasmosis diseminada, brucelosis, endocarditis con cultivos negativos), neoplasias ocultas (linfoma intravascular, carcinoma renal, síndrome paraneoplásico) y trastornos inmunomediados (vasculitis ANCA o de grandes vasos, lupus de inicio tardío y sarcoidosis sistémica).",
                            "En el adulto mayor o de mediana edad, el R4 debe incorporar entidades emergentes de frontera diagnóstica: la enfermedad relacionada con IgG4 (masas seudotumorales, fibrosis retroperitoneal, pancreatitis autoinmune con biopsia estoriforme y flebitis obliterante) y el síndrome VEXAS en varones con inflamación refractaria, anemia macrocítica, vacuolas en precursores mieloides y mutación somática en UBA1.",
                            "Ante sospecha de linfohistiocitosis hemofagocítica secundaria (HLH), el cálculo temprano del HScore de Fardet (corte ≥169 con sensibilidad de 93 % y especificidad de 86 %) agiliza el reconocimiento antes de que progrese la falla multiorgánica. Nunca debe interpretarse 'HLH' como diagnóstico final cerrado: siempre es un síndrome reactivo que exige documentar exhaustivamente la neoplasia, infección o patología autoinmune detonante.",
                            "Cuando las pruebas invasivas iniciales no resultan concluyentes pero el deterioro clínico amenaza la vida, una prueba terapéutica empírica (esteroides, antituberculosos o antimicrobianos dirigidos) solo es metodológicamente válida si se establecen previamente objetivos medibles, plazo estricto de reevaluación y criterios de retiro. En particular, administrar esteroides antes de biopsiar un ganglio sospechoso puede enmascarar un linfoma y retrasar meses el diagnóstico real.",
                        ],
                    },
                    {
                        "titulo": "Auditoría diagnóstica, calibración epistémica y docencia CPC",
                        "rotulos": [
                            "Escala de Goldman",
                            "Taxonomía DEER",
                            "Calibración del clínico",
                            "Liderazgo docente CPC",
                        ],
                        "puntos": [
                            "Las autopsias clínicas y las revisiones de morbimortalidad mantienen un papel insustituible para detectar errores ocultos que los estudios modernos no siempre revelan. La clasificación de Goldman distingue discrepancias mayores clase I (el diagnóstico correcto habría alterado el tratamiento y probablemente la supervivencia) y clase II (sin impacto probable en el desenlace), frente a hallazgos menores clases III y IV.",
                            "Para analizar fallas de manera sistémica y sin cultura punitiva, la taxonomía DEER (Diagnosis Error Evaluation and Research) ubica exactamente en qué etapa del proceso ocurrió la desviación: acceso o presentación, historia clínica, exploración física, solicitud o interpretación de estudios, integración cognitiva y seguimiento. Esta granularidad permite diseñar barreras institucionales efectivas en lugar de emitir exhortaciones genéricas a tener más cuidado.",
                            "La calibración epistémica mide la concordancia entre la confianza subjetiva del médico y su exactitud diagnóstica real. La sobreconfianza sistemática predice menor solicitud de interconsultas y menor revisión de pruebas. Llevar un registro longitudinal de casos inciertos con hipótesis iniciales, probabilidades estimadas y diagnóstico final al egreso fortalece el aprendizaje deliberado a lo largo de toda la residencia.",
                            "Al moderar una sesión CPC, el jefe de residentes modela humildad intelectual, evita el sesgo de retrospectiva (hindsight bias) —juzgar decisiones pasadas sabiendo ya el resultado— y guía preguntas socráticas que obligan a cada grado a justificar su diagnóstico con datos cronológicos. El objetivo no es adivinar la enfermedad más rara, sino perfeccionar un método reproducible de pensamiento clínico.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz operativa de razonamiento experto y CPC",
                    "columnas": ["Dimensión", "Herramienta o criterio", "Trampa cognitiva que evita"],
                    "filas": [
                        ["Probabilidad en serie", "Odds pretest × LR1 × LR2 (pruebas independientes)", "Sobreestimar certeza por pruebas redundantes o ignorar tasa base"],
                        ["Desesgo estructurado", "Lista TWED + pausa diagnóstica + red team", "Cierre prematuro, diagnostic momentum y search satisficing"],
                        ["Mimetizadores graves", "HScore ≥169, biopsia previa a esteroides, IgG4/VEXAS", "Atribuir síndrome sistémico a infección inespecífica o enmascarar linfoma"],
                        ["Auditoría de error", "Goldman (I–IV) + taxonomía DEER", "Hindsight bias y cultura punitiva en sesiones de morbimortalidad"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar glucocorticoides sistémicos empíricos ante fiebre y adenopatías sin obtener antes biopsia excisional o descartar infección endémica y linfoma.",
                    "Aceptar 'linfohistiocitosis hemofagocítica' como diagnóstico definitivo sin buscar activamente el detonante neoplásico, infeccioso o autoinmune.",
                    "Multiplicar razones de verosimilitud de pruebas fisiopatológicamente dependientes (por ejemplo, PCR, VSG y ferritina) inflando artificialmente la probabilidad postest.",
                    "Atribuir un deterioro multisistémico a un hallazgo trivial aislado (search satisficing) e ignorar datos discordantes graves como hipotensión o citopenias progresivas.",
                ],
                "perlas": [
                    "En casos multisistémicos, las ausencias inesperadas de hallazgos cardinales suelen pesar más para descartar una hipótesis que los signos inespecíficos presentes.",
                    "Trabajar en momios (odds) con pruebas independientes permite combinar evidencia clínica, de imagen y de laboratorio sin distorsiones aritméticas.",
                    "El search satisficing es especialmente letal en el paciente hospitalizado: hallar una explicación no te exime de buscar una segunda entidad concurrente.",
                    "Antes de iniciar esteroides en una fiebre de origen desconocido, prioriza siempre el tejido histológico y los cultivos para no borrar la evidencia diagnóstica.",
                    "Un HScore de Fardet igual o mayor a 169 orienta con alta sensibilidad a HLH secundaria, pero el verdadero reto es identificar el gatillo oculto.",
                    "La humildad intelectual y la auditoría con escalas Goldman y DEER convierten cada discrepancia diagnóstica en aprendizaje sistémico duradero.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al primer tema de Medicina Interna R4. Hoy refinaremos el razonamiento diagnóstico de nivel experto: cómo actualizar probabilidades en cascada, neutralizar sesgos cognitivos sutiles y conducir sesiones clínico-patológicas de alta complejidad con rigor científico.",
                "puentes": [
                    "Primero analizaremos cómo la encapsulación del conocimiento y los scripts de enfermedad estructuran la mente del internista senior.",
                    "Después aplicaremos el teorema de Bayes en momios y cuidaremos las trampas de dependencia condicional, tasa base y paradoja de Simpson.",
                    "En seguida exploraremos sesgos profundos como search satisficing, momentum institucional y fatiga decisional junto con estrategias activas de desesgo.",
                    "Luego recorreremos la metodología formal del CPC: cronología exacta, hallazgos duros y contraste consciente entre Occam y Hickam.",
                    "Revisaremos ahora los grandes mimetizadores multisistémicos, desde HLH con HScore hasta enfermedad por IgG4, síndrome VEXAS y pruebas terapéuticas.",
                    "Cerraremos con auditoría diagnóstica mediante las clases de Goldman, la taxonomía DEER y la conducción educativa de sesiones anatomoclínicas.",
                ],
                "cierre": "El liderazgo diagnóstico en el R4 nace de combinar precisión probabilística, escepticismo constructivo frente a tus propias hipótesis y una cultura de revisión transparente que protege al paciente.",
            },
            "tarjetas": [
                card("En razonamiento clínico experto, ¿qué es la 'encapsulación del conocimiento'?", "Compresión de múltiples datos crudos en conceptos fisiopatológicos o sindromáticos de alto nivel que liberan memoria de trabajo y activan illness scripts."),
                card("¿Cómo se encadenan correctamente dos pruebas diagnósticas independientes mediante momios bayesianos?", "Odds postest = Odds pretest × LR1 × LR2; luego p postest = odds / (1 + odds), válido solo si las pruebas son condicionalmente independientes."),
                card("¿Por qué no deben multiplicarse las LR de PCR, VSG y ferritina como si fueran independientes?", "Porque presentan dependencia condicional al reflejar la misma vía de inflamación sistémica, lo que infla artificialmente la probabilidad postest."),
                card("¿Qué describe el sesgo cognitivo de 'search satisficing'?", "Detener prematuramente la búsqueda diagnóstica al encontrar una anormalidad plausible, omitiendo una segunda patología grave o letal coexistente."),
                card("¿Qué evalúa el mnemónico TWED en estrategias de desesgo cognitivo?", "Threat (amenaza vital), What else (diagnósticos alternativos), Evidence (datos en contra) y Dispositional factors (sesgos afectivos, fatiga y entorno)."),
                card("¿En qué consiste el 'corolario de Saint' en casos multisistémicos complejos?", "En que una enfermedad primaria puede generar múltiples complicaciones secundarias en cadena, haciendo parecer que coexisten entidades no relacionadas."),
                card("¿Cuál es el punto de corte óptimo del HScore de Fardet (2014) para HLH reactiva en adultos y su rendimiento?", "HScore >=169 puntos, con sensibilidad de 93 % y especificidad de 86 %; siempre obliga a investigar el desencadenante neoplásico, infeccioso o autoinmune."),
                card("¿Qué tríada hematológica y genética caracteriza al síndrome autoinflamatorio VEXAS?", "Varón adulto con inflamación sistémica refractaria, anemia macrocítica con vacuolas en precursores mieloides y mutación somática en el gen UBA1."),
                card("¿Qué riesgo crítico conlleva iniciar esteroides empíricos antes de biopsiar adenopatías en fiebre prolongada?", "Enmascarar histológicamente un linfoma (lisis linfoide transitoria) y retrasar el diagnóstico definitivo o empeorar infecciones endémicas no tratadas."),
                card("En auditoría por autopsia clínica, ¿qué diferencia a las discrepancias de Goldman clase I y clase II?", "Clase I: discrepancia mayor cuyo diagnóstico correcto probablemente habría cambiado el tratamiento y la supervivencia. Clase II: discrepancia mayor sin impacto probable en supervivencia."),
                card("¿Para qué se utiliza la taxonomía DEER en seguridad diagnóstica hospitalaria?", "Para localizar con precisión la etapa exacta donde ocurrió un error diagnóstico (acceso, historia, exploración, pruebas, integración o seguimiento) sin culpar al individuo."),
                card("¿Qué es el sesgo de retrospectiva (hindsight bias) durante una sesión CPC o de morbimortalidad?", "Juzgar erróneamente las decisiones tomadas por un equipo previo con la ventaja de conocer ya el desenlace final, distorsionando la evaluación justa del razonamiento."),
            ],
            "preguntas": [
                preg(
                    "Un paciente con probabilidad pretest de 25 % (odds 0.333) de meningitis bacteriana se somete a dos pruebas independientes: procalcitonina en LCR positiva (LR+ = 3) y tinción de Gram positiva (LR+ = 6). ¿Cuál es la probabilidad postest exacta aproximada?",
                    [
                        "Alrededor de 86 % (odds postest = 0.333 × 3 × 6 = 6.0 -> 6/7)",
                        "Exactamente 50 % porque se promedian ambas razones de verosimilitud",
                        "Cercana a 100 % porque dos pruebas positivas eliminan cualquier error",
                        "Menor a 25 % porque las LR positivas se restan de la prevalencia basal",
                    ],
                    0,
                    "Odds = 0.333 × 3 × 6 = 6.0, lo que corresponde a una probabilidad postest de 6 / (1 + 6) = 85.7 %, claramente sobre el umbral terapéutico.",
                ),
                preg(
                    "Un residente encuentra leucocituria y nitritos positivos en una mujer de 74 años con dolor torácico atípico, diaforesis e hipotensión relativa, diagnostica 'infección urinaria complicada' y cancela el ECG seriado y angio-TC. ¿Qué sesgo cognitivo ilustra mejor este error?",
                    [
                        "Paradoja de Simpson en estudios transversales",
                        "Search satisficing: detener la búsqueda al encontrar un hallazgo plausible y omitir una amenaza vital coexistente",
                        "Regresión hacia la media por variabilidad biológica",
                        "Falacia de la tasa base en pruebas de tamizaje poblacional",
                    ],
                    1,
                    "La bacteriuria asintomática distrajo al equipo del cuadro cardiopulmonar agudo (search satisficing), un error frecuente y potencialmente letal.",
                ),
                preg(
                    "¿En cuál de las siguientes situaciones es metodológicamente INCORRECTO multiplicar las razones de verosimilitud de dos pruebas sucesivas?",
                    [
                        "Cuando una es clínica y la otra es un cultivo microbiológico independiente",
                        "Cuando ambas pruebas fueron realizadas en días distintos",
                        "Cuando ambas pruebas son condicionalmente dependientes porque miden el mismo eje fisiopatológico (ej. PCR y VSG)",
                        "Cuando la probabilidad pretest es inferior al 50 %",
                    ],
                    2,
                    "La regla bayesiana en cascada exige independencia condicional; combinar marcadores redundantes de fase aguda sobrestima la certeza diagnóstica.",
                ),
                preg(
                    "Un varón de 68 años presenta fiebre recurrente, policondritis, dermatosis neutrofílica, trombosis venosa, anemia macrocítica (VCM 108 fL) y aspirado medular con vacuolas citoplasmáticas en precursores mieloides. ¿Qué diagnóstico debes considerar prioritariamente?",
                    [
                        "Artritis reumatoide seronegativa clásica",
                        "Policitemia vera con mutación JAK2 V617F",
                        "Deficiencia aislada de tiamina",
                        "Síndrome VEXAS asociado a mutación somática en UBA1",
                    ],
                    3,
                    "El síndrome VEXAS cursa típicamente en varones mayores con inflamación sistémica refractaria, macrocitosis, vacuolas mieloides y mutación en UBA1.",
                ),
                preg(
                    "Al calcular el HScore de Fardet en un adulto con sepsis refractaria, fiebre de 39.8 °C, esplenomegalia, bicitopenia, ferritina de 9,000 ng/mL, triglicéridos de 380 mg/dL, fibrinógeno de 180 mg/dL y AST de 110 U/L, obtienes >230 puntos. ¿Cuál es la conducta integral correcta?",
                    [
                        "Reconocer alta probabilidad de HLH secundaria, iniciar evaluación urgente del disparador oculto (neoplasia, infección o autoinmunidad) y coordinar tratamiento dirigido",
                        "Considerar HLH descartada porque falta la confirmación genética familiar",
                        "Esperar 4 semanas para repetir únicamente la ferritina antes de intervenir",
                        "Administrar antibióticos sin estudiar médula ósea, virus ni linfoma",
                    ],
                    0,
                    "Un HScore >=169 indica muy alta probabilidad de HLH reactiva (S 93 %, E 86 %), pero siempre exige investigar agresivamente el gatillo subyacente.",
                ),
                preg(
                    "En una sesión de morbimortalidad, la autopsia demuestra tromboembolia pulmonar masiva no diagnosticada en un paciente tratado como 'insuficiencia cardiaca refractaria', hallazgo que habría modificado el tratamiento y probablemente evitado la muerte. ¿Cómo clasifica Goldman esta discrepancia?",
                    [
                        "Clase III (hallazgo menor sin impacto)",
                        "Clase I (discrepancia mayor con probable impacto terapéutico y en supervivencia)",
                        "Clase IV (discrepancia menor oculta)",
                        "Clase II (discrepancia mayor sin relevancia clínica)",
                    ],
                    1,
                    "La clase I de Goldman designa discrepancias diagnósticas mayores donde conocer el diagnóstico en vida habría cambiado el manejo y probablemente la supervivencia.",
                ),
                preg(
                    "¿Cuál es la mejor intervención estructural para minimizar el sesgo de retrospectiva (hindsight bias) al moderar un caso clínico-patológico (CPC)?",
                    [
                        "Anunciar el diagnóstico anatomopatológico antes de iniciar la discusión grupal",
                        "Evaluar únicamente el resultado final de la biopsia sin revisar notas previas",
                        "Presentar la información en secuencia cronológica ciega pidiendo comprometer hipótesis y pruebas discriminativas antes de revelar cada dato nuevo",
                        "Descartar las opiniones de residentes de primer y segundo año",
                    ],
                    2,
                    "La revelación progresiva y ciega replica la incertidumbre real del médico tratante y permite calibrar el razonamiento sin la distorsión del desenlace conocido.",
                ),
                preg(
                    "Una prueba serológica con sensibilidad de 95 % y especificidad de 95 % se aplica como tamizaje masivo en una población cuya prevalencia real es de 0.5 %. ¿Cuál es la implicación clínica principal?",
                    [
                        "El valor predictivo positivo supera automáticamente el 95 %",
                        "La especificidad baja a 50 % cuando disminuye la prevalencia",
                        "Todos los resultados negativos son falsos negativos",
                        "La mayoría de los resultados positivos serán falsos positivos debido a la falacia de la tasa base",
                    ],
                    3,
                    "Con prevalencia de 0.5 % y LR+ = 19, el valor predictivo positivo apenas alcanza ~8.7 %; la tasa base domina el valor predictivo positivo.",
                ),
            ],
            "caso": {
                "titulo": "CPC R4: fiebre persistente, pancitopenia y el riesgo de la etiqueta heredada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Diriges el pase de visita de una mujer de 51 años transferida con etiqueta de 'sepsis de foco urinario refractaria' tras 14 días de antibióticos de amplio espectro. Persiste con fiebre de 39.6 °C, hepatoesplenomegalia, Hb 7.9 g/dL, leucocitos 1,800/µL, plaquetas 42,000/µL, ferritina 14,200 ng/mL, triglicéridos 395 mg/dL, fibrinógeno 135 mg/dL y AST 210 U/L. Cultivos de orina y sangre seriados están negativos. ¿Cuál es tu primer paso como R4?",
                        "opciones": [
                            {"t": "Escalar nuevamente antibióticos a un esquema empírico más amplio por otros 7 días sin cuestionar el diagnóstico inicial", "ok": False, "ir": "n1", "fb": "Error de diagnostic momentum y cierre prematuro: cultivos negativos, citopenias progresivas y ferritina extrema no encajan en sepsis urinaria aislada."},
                            {"t": "Activar pausa diagnóstica (TWED), calcular HScore (muy por encima de 169) y reestructurar el abordaje como sospecha de síndrome hemofagocítico secundario buscando el disparador oculto", "ok": True, "ir": "n2", "fb": "Excelente liderazgo cognitivo: rompiste el momentum institucional y reconociste oportunamente el síndrome hiperinflamatorio grave."},
                            {"t": "Iniciar de inmediato pulsos altos de metilprednisolona sin solicitar biopsias, PET/TC ni estudios virales ni hematológicos", "ok": False, "ir": "n1", "fb": "Prematuro: los esteroides sin búsqueda tisular previa pueden enmascarar un linfoma subyacente y empeorar infecciones endémicas."},
                        ],
                    },
                    "n2": {
                        "texto": "La TC contrastada revela adenopatías retroperitoneales y paraaórticas de 2.8 cm. El residente menor propone dar metilprednisolona hoy mismo para 'bajar la ferritina' y biopsiar el ganglio la próxima semana. ¿Qué decides?",
                        "opciones": [
                            {"t": "Agilizar primero biopsia excisional ganglionar y aspirado/biopsia de médula ósea (además de serología viral/EBV/VIH y panel infeccioso endémico) antes de esteroides si la hemodinámica lo permite", "ok": True, "ir": "n3", "fb": "Decisión de especialista: preservar el rendimiento diagnóstico tisular antes de la inmunosupresión evita borrar un linfoma u ocultarlo durante meses."},
                            {"t": "Aplicar 1 g/día de esteroide durante 5 días y cancelar definitivamente la biopsia si cede la fiebre", "ok": False, "ir": "n2", "fb": "Peligroso: la defervescencia transitoria con esteroides ocurre tanto en linfomas como en tuberculosis o autoinmunidad y NO confirma benignidad."},
                            {"t": "Calcular el valor multiplicando PCR × VSG × ferritina para descartar neoplasia por completo", "ok": False, "ir": "n2", "fb": "Error metodológico: son pruebas condicionalmente dependientes y ninguna descarta neoplasia."},
                        ],
                    },
                    "n3": {
                        "texto": "El patólogo confirma linfoma no Hodgkin de células T periférico con hemofagocitosis secundaria. Al cerrar la sesión CPC con tus residentes, ¿qué mensaje educativo sintetiza mejor el aprendizaje del caso?",
                        "opciones": [
                            {"t": "Culpar públicamente al médico que recibió a la paciente en urgencias", "ok": False, "ir": "n3", "fb": "Contraproducente: la cultura punitiva y el sesgo de retrospectiva destruyen el aprendizaje institucional."},
                            {"t": "Mostrar únicamente que el linfoma T es raro y no se puede prever", "ok": False, "ir": "n3", "fb": "Incorrecto: los datos discordantes (ferritina extrema, pancitopenia, esplenomegalia y cultivos negativos) eran pistas tempranas claras para activar el Sistema 2."},
                            {"t": "Analizar de forma no punitiva con taxonomía DEER cómo el momentum institucional retrasó la reevaluación, y reforzar el uso de pausas diagnósticas y HScore ante cuadros refractarios", "ok": True, "ir": "fin", "fb": "Cierre pedagógico impecable: transforma una discrepancia compleja en mejora sistémica y calibración epistémica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "CPC resuelto con maestría. Desmontaste el momentum diagnóstico, preservaste el rendimiento histopatológico antes de esteroides y condujiste una auditoría no punitiva de alto impacto formativo.",
                    },
                },
            },
            "guias": [
                {"nombre": "NASEM — Improving Diagnosis in Health Care", "anio": 2015, "url": "https://nap.nationalacademies.org/catalog/21794/improving-diagnosis-in-health-care"},
                {"nombre": "Croskerry P et al. — Cognitive debiasing 1 & 2 (BMJ Quality & Safety)", "anio": 2013, "url": "https://qualitysafety.bmj.com/content/22/Suppl_2/ii58"},
                {"nombre": "Fardet L et al. — Development and Validation of the HScore (Arthritis Rheumatol)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24782338/"},
                {"nombre": "McGee S — Simplifying Likelihood Ratios (J Gen Intern Med)", "anio": 2002, "url": "https://pubmed.ncbi.nlm.nih.gov/12110078/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 2: Gestión integral del paciente multimórbido complejo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r4-b1-paciente-multimorbido-complejo",
            "numero": 2,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Gestión integral del paciente multimórbido complejo",
            "subtitulo": "Priorización terapéutica en polifarmacia extrema, interacciones fármaco-enfermedad, cascadas de prescripción y desprescripción basada en evidencia",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Fragilidad (CFS), criterios Beers 2023 y STOPP/START v3, cascadas de prescripción, time-to-benefit y algoritmo de desprescripción en 5 pasos",
            "preguntaInicial": "Un hombre de 83 años con fragilidad moderada (CFS 6), insuficiencia cardiaca, DM2, fibrilación auricular, ERC estadio 4 y caídas recurrentes acude con 15 fármacos activos prescritos por cuatro subespecialidades distintas: ¿cómo identificas cascadas de prescripción, reconcilias metas terapéuticas conflictivas y ejecutas una desprescripción segura sin inducir rebote ni abstinencia?",
            "resumen": {
                "intro": "La multimorbilidad —coexistencia de dos o más enfermedades crónicas con interacción mutua— representa hoy el núcleo real de la práctica del internista hospitalista y ambulatorio. Aplicar mecánicamente guías diseñadas para patologías aisladas conduce a hiperpolifarmacia, cascadas de prescripción, toxicidad acumulativa y una carga de tratamiento abrumadora que supera la capacidad funcional del paciente. Como R4 aprenderás a estratificar la fragilidad biológica, detectar interacciones críticas, equilibrar el tiempo hasta el beneficio frente a la expectativa de vida y ejecutar protocolos seguros de desprescripción centrados en lo que realmente importa al paciente.",
                "secciones": [
                    {
                        "titulo": "Multimorbilidad, fragilidad biológica y carga de tratamiento",
                        "rotulos": [
                            "Multimorbilidad vs índice",
                            "Escala CFS y sarcopenia",
                            "Carga de tratamiento",
                            "Principios de Ariadne",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-multimorbilidad",
                            "Estrategia integral para el paciente multimórbido: fragilidad, polifarmacia, priorización y desprescripción.",
                        ),
                        "puntos": [
                            "Mientras el enfoque clásico de comorbilidad subordina las patologías adicionales a una enfermedad índice única, la multimorbilidad reconoce que cada condición modifica simultáneamente la fisiopatología, el pronóstico, las metas metabólicas y la seguridad terapéutica de las demás. Gestionar este ecosistema requiere una mirada integradora de Medicina Interna capaz de coordinar múltiples subespecialidades evitando duplicidades terapéuticas, recomendaciones contradictorias y pruebas diagnósticas redundantes que elevan costos y hospitalizaciones.",
                            "La edad cronológica predice mal la vulnerabilidad frente al estrés agudo o farmacológico; por ello debe estratificarse la fragilidad mediante herramientas validadas como la Escala Clínica de Fragilidad de Rockwood (CFS 1 a 9) o el fenotipo de Fried y evaluar sarcopenia con fuerza de prensión y desempeño físico. Un paciente de 82 años robusto (CFS 3) tolera intervenciones preventivas e intensivas muy distintas a otro de 71 años con dependencia moderada (CFS 7).",
                            "La carga de tratamiento (treatment burden) comprende el tiempo diario, costo económico de bolsillo, desplazamientos, restricciones dietéticas, automonitoreo capilar y complejidad posológica que impone el régimen médico al paciente y sus cuidadores. Cuando esta carga excede la reserva biopsicosocial disponible, la adherencia colapsa de forma predecible; la guía NICE NG56 recomienda evaluarla activamente y cuantificar el esfuerzo exigido en cada consulta integral de multimorbilidad.",
                            "Los principios de Ariadne ofrecen un marco operativo claro y reproducible para la práctica real: iniciar evaluando interacciones entre enfermedades y contexto vital, priorizar metas realistas mediante conversación honesta sobre pronóstico y preferencias personales, individualizar el plan terapéutico reduciendo intervenciones preventivas de bajo valor agregado y reevaluar dinámicamente todo el esquema farmacológico tras cada hospitalización, caída o cambio funcional significativo.",
                        ],
                    },
                    {
                        "titulo": "Polifarmacia extrema, cascadas de prescripción y farmacocinética",
                        "rotulos": [
                            "Beers 2023 y STOPP v3",
                            "Cascadas de prescripción",
                            "Cambios PK/PD",
                            "CKD-EPI y cistatina C",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-multimorbilidad-desprescripcion",
                            "Mapa visual de cascadas de prescripción, criterios Beers 2023 y STOPP/START v3 y algoritmo de desprescripción.",
                        ),
                        "puntos": [
                            "La polifarmacia suele definirse como el uso concomitante de cinco o más fármacos y la hiperpolifarmacia como diez o más; lo determinante no es la cifra sino su adecuación clínica. Los criterios AGS Beers 2023 y la versión 3 de STOPP/START (2023, con 190 criterios explícitos) permiten auditar sistemáticamente medicamentos potencialmente inapropiados y omisiones terapéuticas de alto impacto.",
                            "Las cascadas de prescripción ocurren cuando un efecto adverso farmacológico se confunde con una enfermedad nueva y desencadena la prescripción de otro fármaco. Ejemplos clásicos son amlodipino seguido de furosemida por edema maleolar, AINE seguido de antihipertensivo, metoclopramida seguida de levodopa por parkinsonismo iatrogénico e inhibidor de acetilcolinesterasa seguido de oxibutinina por incontinencia urinaria.",
                            "El envejecimiento y la fragilidad alteran drásticamente la farmacocinética: disminuye el agua corporal total y la masa magra (concentrando más los fármacos hidrofílicos), aumenta la grasa corporal (prolongando la vida media de lipofílicos como benzodiacepinas), desciende la albúmina en enfermedad crónica y se reduce el metabolismo hepático de fase I y la reserva barorreceptora, potenciando el daño.",
                            "La creatinina sérica sobrestima peligrosamente la función renal en pacientes ancianos o sarcopénicos. Emplear CKD-EPI 2021 y confirmar con cistatina C o depuración medida resulta indispensable para ajustar antimicrobianos, anticoagulantes orales directos, metformina y gabapentinoides; asimismo, cuantificar la carga anticolinérgica acumulada (escala ACB ≥3) previene delirium, caídas y deterioro cognitivo acelerado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 79 años con hipertensión, deterioro cognitivo leve e incontinencia urinaria de reciente inicio toma amlodipino 10 mg, furosemida 40 mg, donepezilo 10 mg y oxibutinina 5 mg. ¿Qué dos cascadas de prescripción y qué contradicción farmacodinámica identificas?",
                            "respuesta": "Primera cascada: edema por amlodipino tratado erróneamente con furosemida (provoca depleción e hipotensión). Segunda cascada: urgencia urinaria por donepezilo tratada con oxibutinina. Además existe antagonismo farmacodinámico directo (colinérgico frente a anticolinérgico potente) que empeora el deterioro cognitivo y precipita delirium.",
                        },
                    },
                    {
                        "titulo": "Interacciones fármaco-enfermedad y fármaco-fármaco críticas",
                        "rotulos": [
                            "Triple whammy renal",
                            "Hemorragia y QT largo",
                            "Fármacos en IC y EPOC",
                            "Disnatremias e hiperK+",
                        ],
                        "puntos": [
                            "El denominado triple whammy —asociación simultánea de IECA o ARA-II, diurético y AINE— incrementa drásticamente el riesgo de lesión renal aguda prerrenal al combinar dilatación de la arteriola eferente, constricción de la aferente y depleción de volumen efectivo. A ello se suman interacciones metabólicas frecuentes por inhibidores o inductores de CYP3A4 y glucoproteína P, como claritromicina o ketoconazol coadministrados con apixabán, simvastatina, tacrolimus o amiodarona.",
                            "El riesgo hemorrágico se dispara de forma sinérgica al sumar anticoagulantes orales, antiagregantes plaquetarios, ISRS y AINE sin indicación cardiovascular estricta; la escala HAS-BLED debe guiar la corrección activa de factores modificables más que la suspensión injustificada de anticoagulación. Paralelamente, la acumulación de fármacos que prolongan el QTc (haloperidol, ondansetrón, fluoroquinolonas, macrólidos, citalopram) requiere calcular el puntaje de Tisdale, vigilar el trazado ECG y corregir potasio y magnesio séricos.",
                            "En insuficiencia cardiaca descompensada deben evitarse fármacos nefrotóxicos, retentores de sodio o inotrópicos negativos como AINE, tiazolidinedionas (pioglitazona), verapamilo o diltiazem en fracción de eyección reducida y cilostazol. En EPOC avanzada o asma persistente, los sedantes benzodiacepínicos, opioides en dosis crecientes sin titulación y betabloqueadores no selectivos pueden agravar la retención hipercápnica nocturna o precipitar broncoespasmo grave refractario.",
                            "Las disnatremias y la hiperkalemia iatrogénica figuran entre los motivos más prevenibles de reingreso hospitalario en adultos mayores: los ISRS, tiazidas, carbamazepina y desmopresina causan SIADH e hiponatremia con inestabilidad de marcha y caídas; mientras que los bloqueadores del SRAA, trimetoprim-sulfametoxazol, espironolactona y AINE disparan hiperkalemia potencialmente arrítmica. Todo nuevo síntoma neurológico, sincopal o metabólico debe auditarse primero contra la lista medicamentosa completa.",
                        ],
                    },
                    {
                        "titulo": "Priorización terapéutica, time-to-benefit y metas flexibles",
                        "rotulos": [
                            "Time-to-benefit",
                            "NNT vs NNH y competing",
                            "Metas en fragilidad",
                            "Enfoque geronto-5Ms",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-multimorbilidad",
                            "Marco decisional de priorización terapéutica en multimorbilidad: expectativa de vida, time-to-benefit y modelo 5Ms.",
                        ),
                        "puntos": [
                            "Todo tratamiento preventivo posee un tiempo hasta el beneficio (time-to-benefit, TTB): el lapso promedio necesario para que un paciente obtenga reducción significativa de eventos. Mientras el alivio sintomático actúa en días y las estatinas en prevención secundaria requieren meses a dos años, el control glucémico intensivo tarda ocho a diez años en prevenir complicaciones microvasculares; si la expectativa vital es menor, el daño inmediato supera al beneficio.",
                            "En pacientes multimórbidos, los riesgos competitivos (competing risks) atenúan el beneficio absoluto calculado en ensayos clínicos jóvenes que excluyen fragilidad. El R4 pondera siempre el número necesario a tratar (NNT) frente al número necesario para dañar (NNH) dentro del horizonte real del paciente, priorizando intervenciones que reducen hospitalizaciones urgentes, dolor, disnea o pérdida de independencia.",
                            "Las metas numéricas rígidas deben individualizarse conforme a guías contemporáneas: en adultos mayores frágiles o con expectativa limitada, la ADA recomienda relajar HbA1c a menos de 8.0 % (evitando sobre todo hipoglucemia nocturna e inestabilidad), retirar sulfonilureas de acción prolongada y tolerar presión arterial sistólica algo mayor (130–145 mmHg) si existe ortostatismo o caídas.",
                            "El modelo geriátrico de las 5Ms (Mind, Mobility, Medications, Multicomplexity y Matters Most) ordena el pase de visita de manera práctica. Preguntar explícitamente al paciente y su familia qué valoran más —mantener claridad mental, caminar sin caerse, permanecer en casa o prolongar la supervivencia a costa de efectos adversos— ancla toda la prescripción en un propósito ético verificable.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 86 años con demencia moderada, CFS 7, expectativa de vida ~12–18 meses, DM2 (HbA1c 6.3 % con glibenclamida), hipertensión (PA 104/60 mmHg con tres antihipertensivos), caídas frecuentes y dolor artrósico mal controlado. ¿Cuáles son tus 3 ajustes prioritarios?",
                            "respuesta": "1) Suspender glibenclamida de inmediato por riesgo alto de hipoglucemia grave y fijar meta relajada (HbA1c <8.0–8.5 %); 2) Reducir/desescalar antihipertensivos por hipotensión sintomática y riesgo de caídas (priorizando seguridad ortostática); 3) Optimizar analgesia multimodal segura (paracetamol/tópicos) evitando AINE y opioides potentes si no son indispensables.",
                        },
                    },
                    {
                        "titulo": "Metodología de desprescripción basada en evidencia",
                        "rotulos": [
                            "Algoritmo en 5 pasos",
                            "Criterios de selección",
                            "Retiro gradual seguro",
                            "Síndromes de rebote",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-multimorbilidad-desprescripcion",
                            "Secuencia de desprescripción basada en evidencia (5 pasos) y esquemas de retiro gradual para fármacos de alto riesgo.",
                        ),
                        "puntos": [
                            "La desprescripción no es abandono terapéutico ni racionamiento económico, sino un acto clínico supervisado para retirar medicamentos cuyo daño potencial supera su beneficio actual. El algoritmo CEASE en cinco pasos comprende: conciliar toda la lista incluyendo suplementos y herbolaria, estimar el riesgo-beneficio individual, identificar fármacos candidatos, acordar e iniciar el retiro gradual de uno o pocos fármacos a la vez y monitorizar evolución.",
                            "La herramienta STOPPFrail versión 2 orienta la desprescripción en pacientes con fragilidad grave y pronóstico limitado, cuestionando estatinas de prevención primaria, inhibidores de colinesterasa sin beneficio funcional claro, antiagregantes sin indicación cardiovascular reciente, vitaminas redundantes y supresores ácidos sin hemorragia ni esofagitis grave. A su vez, los criterios START recuerdan no omitir analgesia, vacunación o profilaxis realmente indicadas.",
                            "Diversos fármacos exigen reducción escalonada (tapering) para prevenir abstinencia o efecto rebote: las benzodiacepinas se disminuyen entre 10 y 25 % cada una a dos semanas (con mayor cautela si uso prolongado); los inhibidores de bomba de protones se reducen a la mitad o días alternos por cuatro semanas ante hipersecreción ácida de rebote; los ISRS se titulan gradualmente para evitar síndrome de discontinuación.",
                            "En el ámbito cardiovascular y endocrino, suspender bruscamente betabloqueadores desencadena taquicardia e isquemia de rebote; retirar corticoides crónicos (>20 mg/día de prednisona o equivalente por ≥3 semanas) arriesga insuficiencia suprarrenal aguda; y los opioides crónicos requieren acuerdos claros y reducción lenta. Siempre debe dejarse por escrito la fecha de reevaluación y el síntoma que justificaría reiniciar el fármaco.",
                        ],
                    },
                    {
                        "titulo": "Coordinación interdisciplinaria, adherencia y continuidad segura",
                        "rotulos": [
                            "Conciliación en transición",
                            "Equipo multidisciplinario",
                            "Simplificación y teach-back",
                            "Bloqueo de represcripción",
                        ],
                        "puntos": [
                            "La mayoría de los errores graves de medicación ocurren durante las transiciones asistenciales: ingreso hospitalario, traslado desde UCI y egreso a domicilio. Ejecutar conciliación medicamentosa estructurada —comparando prescripción ambulatoria real, recetas emitidas por otros subespecialistas, medicamentos de libre venta y adherencia efectiva con técnica brown bag— constituye el estándar central del reto global de la OMS Medication Without Harm para prevenir daño farmacológico evitable.",
                            "El manejo de multimorbilidad compleja supera la capacidad aislada de un solo médico: integrar farmacia clínica hospitalaria (revisión exhaustiva de interacciones, ajustes renales y duplicidades), nutrición clínica, fisioterapia, geriatría y trabajo social reduce reingresos evitables a treinta días. Las rondas conjuntas enfocadas en optimización farmacológica han demostrado disminuir reacciones adversas graves, caídas intrahospitalarias y estancias prolongadas en pacientes con hiperpolifarmacia.",
                            "Para mejorar la adherencia real en casa conviene simplificar esquemas posológicos hacia formulaciones combinadas o dosis únicas diarias, sincronizar fechas de surtido, emplear pastilleros rotulados con apoyos visuales cuando existe deterioro cognitivo leve y validar la comprensión real mediante teach-back con el paciente y su cuidador primario. Un régimen teóricamente perfecto fracasa si la familia confunde indicaciones, horarios o señales de suspensión.",
                            "Un riesgo sumamente frecuente tras desprescribir durante la hospitalización es la represcripción inadvertida durante la consulta de seguimiento ambulatorio o al renovar recetas electrónicas previas. Documentar claramente en el resumen de egreso y expediente electrónico el motivo clínico exacto de cada suspensión ('suspendido por hipotensión ortostática', 'suspendido por HbA1c 6.1 % y caídas') protege el trabajo realizado y brinda claridad inmediata al equipo receptor.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de auditoría y desprescripción en multimorbilidad",
                    "columnas": ["Fármaco / Escenario", "Riesgo principal", "Estrategia de ajuste o retiro"],
                    "filas": [
                        ["Sulfonilureas (glibenclamida) en frágil", "Hipoglucemia grave y caídas", "Suspender; meta HbA1c <8.0–8.5 % sin hipoglucemia"],
                        ["IBP crónico sin indicación fuerte", "Fracturas, C. difficile, hipomagnesemia", "Reducir 50 % o días alternos por 4 semanas (evitar rebote)"],
                        ["Benzodiacepinas crónicas", "Delirium, fractura de cadera, sedación", "Tapering 10–25 % cada 1–2 semanas + medidas no farmacológicas"],
                        ["Triple whammy (IECA/ARA-II+diurético+AINE)", "Lesión renal aguda grave e hiperK+", "Suspender AINE; usar analgesia tópica/multimodal y vigilar Cr/K+"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener metas intensivas de HbA1c (<6.5–7.0 %) o PA (<120/70 mmHg) en adultos frágiles con caídas recurrentes, síncope o expectativa de vida corta.",
                    "Tratar un efecto adverso farmacológico como una nueva enfermedad (cascada de prescripción) añadiendo más tabletas en lugar de retirar el agente causal.",
                    "Suspender abruptamente benzodiacepinas, betabloqueadores o glucocorticoides crónicos sin esquema de reducción escalonada ni plan de vigilancia.",
                    "Confiar en la creatinina sérica aislada para dosificar ACODs o antimicrobianos en un adulto mayor sarcopénico sin estimar filtrado real o cistatina C.",
                ],
                "perlas": [
                    "En el paciente multimórbido, la edad biológica expresada por la escala CFS de Rockwood guía mucho mejor las decisiones que la fecha de nacimiento.",
                    "Preguntar siempre '¿podría este síntoma nuevo ser efecto adverso de un fármaco reciente?' desarticula cascadas de prescripción desde el origen.",
                    "Cuando el tiempo hasta el beneficio (time-to-benefit) supera la expectativa de vida real del paciente, continuar el preventivo solo añade daño y carga.",
                    "Los criterios AGS Beers 2023 y STOPP/START v3 se complementan: auditan tanto lo que sobra como las omisiones terapéuticas verdaderamente valiosas.",
                    "La desprescripción exitosa exige tapering seguro, consenso con la familia y un plan escrito en el alta para evitar represcripciones accidentales.",
                    "Alinear el plan terapéutico con el modelo 5Ms coloca lo que realmente importa al paciente por encima de metas numéricas descontextualizadas.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al segundo tema de Medicina Interna R4. Abordaremos uno de los mayores retos cotidianos de la especialidad: gobernar la multimorbilidad compleja, desmontar la polifarmacia extrema y desprescribir con rigor científico y humanidad.",
                "puentes": [
                    "Iniciaremos diferenciando la multimorbilidad real del modelo de comorbilidad índice, midiendo fragilidad con CFS y evaluando la carga de tratamiento.",
                    "Revisaremos luego los criterios Beers 2023 y STOPP/START v3, las cascadas de prescripción y los cambios farmacocinéticos y renales de la fragilidad.",
                    "Analizaremos las interacciones fármaco-enfermedad y fármaco-fármaco más peligrosas, desde el triple whammy hasta la prolongación acumulativa del QTc.",
                    "Aprenderemos a reconciliar guías conflictivas utilizando tiempo hasta el beneficio, riesgos competitivos, metas flexibles y el marco geriátrico 5Ms.",
                    "Después ejecutaremos paso a paso la desprescripción basada en evidencia, incluyendo esquemas de tapering seguro para evitar rebote y abstinencia.",
                    "Concluiremos fortaleciendo la conciliación en transiciones, el trabajo con farmacia clínica y la documentación clara que previene represcripciones accidentales.",
                ],
                "cierre": "En la medicina de alta complejidad, la excelencia no se mide por cuántos medicamentos sabes iniciar, sino por tu criterio para priorizar los que aportan valor real y retirar con seguridad aquellos que perjudican.",
            },
            "tarjetas": [
                card("¿Qué diferencia a la 'multimorbilidad' del concepto clásico de 'comorbilidad'?", "La comorbilidad se centra en una enfermedad índice principal; la multimorbilidad reconoce múltiples condiciones simultáneas que interactúan entre sí sin jerarquía fija."),
                card("¿Qué mide la herramienta STOPP/START versión 3 (2023) y cuántos criterios explícitos incluye?", "Audita medicación potencialmente inapropiada (STOPP) y omisiones terapéuticas (START) en adultos mayores; la versión 3 reúne 190 criterios explícitos."),
                card("¿Cuál es una cascada de prescripción clásica con calcioantagonistas dihidropiridínicos y qué daño induce?", "Edema maleolar por amlodipino confundido con insuficiencia cardiaca y tratado con furosemida, lo que provoca depleción de volumen, hipokalemia e hipotensión ortostática."),
                card("¿Qué contradicción farmacodinámica ocurre al prescribir donepezilo junto con oxibutinina?", "El donepezilo es inhibidor de acetilcolinesterasa y la oxibutinina es anticolinérgico potente: antagonizan sus efectos y empeoran la cognición y el riesgo de delirium."),
                card("¿Qué fármacos componen el 'triple whammy' nefrotóxico?", "La combinación simultánea de IECA o ARA-II + diurético + AINE, que precipita lesión renal aguda prerrenal por caída brusca de la presión de filtración glomerular."),
                card("¿Por qué la creatinina sérica puede resultar engañosa al dosificar fármacos en ancianos con fragilidad?", "Por sarcopenia y baja masa muscular, la creatinina permanece falsamente baja y sobrestima la TFG; conviene corroborar con cistatina C o cálculo ajustado."),
                card("¿Qué es el 'time-to-benefit' (tiempo hasta el beneficio) y cómo guía la priorización terapéutica?", "Es el plazo promedio para que una intervención preventiva reduzca eventos clínicos; si excede la expectativa de vida real del paciente, debe priorizarse su retiro."),
                card("¿Cuáles son los 5 pilares del marco geriátrico de las 5Ms?", "Mind (mente/cognición/delirium), Mobility (movilidad/caídas), Medications (medicación óptima), Multicomplexity (multimorbilidad) y Matters Most (lo que importa al paciente)."),
                card("¿Cuáles son los 5 pasos del algoritmo de desprescripción CEASE?", "1) Conciliar toda la lista actual; 2) Estimar riesgo-beneficio global; 3) Seleccionar candidatos a retiro; 4) Priorizar y ejecutar tapering; 5) Monitorizar respuesta y rebote."),
                card("¿Cómo debe desprescribirse un IBP usado crónicamente sin indicación fuerte para evitar rebote ácido?", "Reducir gradualmente la dosis (50 % o días alternos durante ~4 semanas) antes de suspender por completo, ofreciendo rescate sintomático puntual."),
                card("¿Qué velocidad orientativa de reducción gradual (tapering) se recomienda para benzodiacepinas crónicas?", "Disminuir 10 % a 25 % de la dosis total cada 1 a 2 semanas (aún más lento en uso muy prolongado) con seguimiento estrecho de abstinencia."),
                card("¿Qué medida en la nota de egreso previene mejor la represcripción accidental tras una desprescripción hospitalaria?", "Registrar explícitamente en el resumen de alta qué fármaco se suspendió, el motivo clínico exacto (ej. hipoglucemia o caídas) y el plan de monitoreo."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 81 años inicia donepezilo por demencia leve y dos meses después desarrolla incontinencia urinaria de urgencia, por lo que le agregan oxibutinina; posteriormente empeora su confusión. ¿Cuál es la intervención correcta?",
                    [
                        "Aumentar la dosis de donepezilo para compensar la oxibutinina",
                        "Reconocer la cascada de prescripción y antagonismo farmacodinámico, suspender oxibutinina y reevaluar necesidad y dosis de donepezilo",
                        "Sustituir oxibutinina por difenhidramina oral nocturna",
                        "Agregar haloperidol diario para controlar la confusión vespertina",
                    ],
                    1,
                    "La oxibutinina revierte el efecto colinérgico del donepezilo y potencia el delirium; suspender el anticolinérgico rompe la cascada.",
                ),
                preg(
                    "En un paciente de 85 años con sarcopenia severa (peso 46 kg, CFS 7), diabetes e hipertensión, creatinina sérica de 0.9 mg/dL, ¿qué estrategia estima con mayor seguridad la función renal antes de ajustar un ACOD?",
                    [
                        "Confiar en que una creatinina <1.0 mg/dL siempre equivale a TFG normal",
                        "Duplicar la dosis estándar del anticoagulante por seguridad trombótica",
                        "Complementar con cistatina C y/o depuración medida porque la sarcopenia produce falsamente baja creatinina",
                        "Utilizar únicamente el nitrógeno ureico aislado como marcador de filtración",
                    ],
                    2,
                    "La baja masa muscular reduce la generación de creatinina y oculta enfermedad renal significativa; la cistatina C mejora la exactitud.",
                ),
                preg(
                    "Una mujer de 84 años con fragilidad severa, expectativa de vida estimada de 10 meses y caídas frecuentes tiene HbA1c de 6.1 % bajo glibenclamida y metformina. Según el principio de time-to-benefit y metas geriátricas, ¿qué acción es prioritaria?",
                    [
                        "Suspender glibenclamida de inmediato y relajar la meta glucémica (<8.0–8.5 %) evitando hipoglucemias",
                        "Agregar insulina basal nocturna para llevar HbA1c a 5.5 %",
                        "Mantener glibenclamida porque previene retinopatía en 3 meses",
                        "Añadir una sulfonilurea de mayor vida media para evitar picos posprandiales",
                    ],
                    0,
                    "El beneficio microvascular intensivo tarda 8–10 años; el daño por hipoglucemia grave con glibenclamida es inmediato e inaceptable en fragilidad.",
                ),
                preg(
                    "¿Cuál de las siguientes combinaciones representa una interacción farmacológica de altísimo riesgo para lesión renal aguda e hiperkalemia ('triple whammy')?",
                    [
                        "Metformina + estatina + vitamina D",
                        "Paracetamol + omeprazol + levotiroxina",
                        "Losartán + furosemida + ibuprofeno",
                        "Amlodipino + ácido fólico + salbutamol inhalado",
                    ],
                    2,
                    "La tríada ARA-II/IECA + diurético + AINE colapsa simultáneamente la hemodinamia glomerular y dispara LRA.",
                ),
                preg(
                    "¿Qué riesgo grave se evita al reducir de forma escalonada (tapering) la prednisona tras 6 semanas de uso a 30 mg/día?",
                    [
                        "Síndrome serotoninérgico agudo",
                        "Insuficiencia suprarrenal aguda por supresión del eje hipotálamo-hipófisis-adrenal",
                        "Rabdomiólisis por acumulación muscular del esteroide",
                        "Hemorragia gastrointestinal aguda de rebote",
                    ],
                    1,
                    "Dosis equivalentes >=20 mg/día de prednisona por >=3 semanas pueden suprimir el eje HHA y exigir retiro gradual supervisado.",
                ),
                preg(
                    "Según los criterios STOPPFrail v2, ¿cuál de los siguientes tratamientos es candidato frecuente a desprescripción en un paciente con fragilidad grave y pronóstico muy limitado (<1 año)?",
                    [
                        "Oxígeno suplementario en hipoxemia sintomática",
                        "Paracetamol pautado para dolor osteoarticular limitante",
                        "Laxante osmótico en tratamiento concomitante con opioides",
                        "Estatina indicada únicamente para prevención primaria cardiovascular",
                    ],
                    3,
                    "La estatina en prevención primaria requiere años para mostrar beneficio absoluto, mientras los demás fármacos alivian síntomas o previenen daño inmediato.",
                ),
                preg(
                    "¿Qué instrumento de seguridad clínica en el punto de atención permite evaluar de forma rápida si la paciente y su familia comprendieron realmente los cambios de prescripción al alta?",
                    [
                        "Método teach-back (pedir que expliquen con sus propias palabras cómo y para qué tomarán cada fármaco)",
                        "Entregar una receta escrita con abreviaturas técnicas sin explicarla verbalmente",
                        "Anotar únicamente 'se explica al paciente' en la nota médica",
                        "Preguntar únicamente '¿entendió todo?' esperando respuesta afirmativa",
                    ],
                    0,
                    "El teach-back confirma comprensión real y detecta confusiones de dosis, horario o indicaciones de suspensión.",
                ),
                preg(
                    "Un paciente crónico en tratamiento con metoprolol 100 mg/día desde hace 6 años por cardiopatía isquémica ingresa por gastroenteritis leve con PA 112/68 y FC 68 lpm. ¿Qué riesgo implica suspender abruptamente el betabloqueador sin indicación hemodinámica?",
                    [
                        "Aumento inmediato de la densidad ósea",
                        "Taquicardia refleja, hipertensión e isquemia miocárdica de rebote por hipersensibilidad beta-adrenérgica",
                        "Hipoglucemia refractaria por exceso de insulina",
                        "Hipercalcemia aguda sintomática",
                    ],
                    1,
                    "La suspensión brusca de betabloqueadores crónicos induce rebote adrenérgico con riesgo de angina, infarto o arritmia.",
                ),
            ],
            "caso": {
                "titulo": "Consulta R4: desarmando la hiperpolifarmacia en un octogenario frágil",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evalúas a un hombre de 83 años (CFS 6, vive con su hija) con 2 caídas en 3 meses. Lista de 13 medicamentos: losartán, furosemida, amlodipino, ibuprofeno diario por gonartrosis, glibenclamida (HbA1c 6.2 %), metformina, simvastatina, omeprazol (sin sangrado ni úlcera previa), alprazolam nocturno desde hace 4 años, oxibutinina, zolpidem PRN, atorvastatina duplicada por error de receta y ácido fólico. Presenta PA 98/58 de pie (122/70 acostado), Cr 1.4 mg/dL y K+ 5.3 mEq/L. ¿Cuál es tu acción inmediata prioritaria?",
                        "opciones": [
                            {"t": "Mantener todos los fármacos y solo añadir fludrocortisona para subir la presión arterial", "ok": False, "ir": "n1", "fb": "Clásico ejemplo de cascada de prescripción iatrogénica que empeorará sobrecarga hídrica y complejidad."},
                            {"t": "Realizar conciliación integral: suspender de inmediato la duplicidad de estatina, el ibuprofeno (triple whammy/hiperK+), la glibenclamida (hipoglucemia) y la oxibutinina (caídas/anticolinérgico)", "ok": True, "ir": "n2", "fb": "Priorización impecable: eliminas primero los agentes con riesgo inmediato de LRA, hiperkalemia, hipoglucemia grave y caídas."},
                            {"t": "Suspender abruptamente los 13 fármacos el mismo día incluyendo alprazolam sin plan de monitoreo", "ok": False, "ir": "n1", "fb": "Peligroso: retirar bruscamente alprazolam tras 4 años provoca síndrome de abstinencia grave con agitación y convulsiones."},
                        ],
                    },
                    "n2": {
                        "texto": "La hija pregunta específicamente cómo retirarán el alprazolam nocturno y el omeprazol crónico que el paciente lleva tomando años. ¿Qué esquema basado en evidencia indicas?",
                        "opciones": [
                            {"t": "Retiro escalonado de alprazolam (reducir 10–25 % cada 1–2 semanas con higiene de sueño y seguimiento) y descenso gradual de omeprazol (mitad de dosis o días alternos por 4 semanas para evitar rebote ácido), reevaluando síntomas", "ok": True, "ir": "n3", "fb": "Manejo seguro y realista: evitas abstinencia benzodiacepínica e hipersecreción ácida de rebote, integrando medidas no farmacológicas."},
                            {"t": "Cambiar alprazolam por diazepam de vida media aún más larga y mantenerlo indefinidamente", "ok": False, "ir": "n2", "fb": "Error: los criterios Beers desaconsejan benzodiacepinas de larga acción por acumulación y mayor riesgo de fractura."},
                            {"t": "Suspender alprazolam de golpe hoy y triplicar zolpidem para dormir", "ok": False, "ir": "n2", "fb": "Los fármacos Z comparten riesgos graves de caídas, delirium y dependencia en adultos mayores."},
                        ],
                    },
                    "n3": {
                        "texto": "También notas que el paciente continúa con amlodipino + furosemida desde que apareció edema maleolar hace 2 años sin disnea ni elevación de NT-proBNP. ¿Cómo cierras el plan con el paciente, su hija y otros especialistas?",
                        "opciones": [
                            {"t": "Dejar la lista sin documentar motivos para que el cardiólogo vuelva a prescribir los mismos fármacos", "ok": False, "ir": "n3", "fb": "Sin documentación explícita, la represcripción accidental ocurre con altísima frecuencia tras el alta."},
                            {"t": "Reevaluar el edema como cascada probable por amlodipino, ajustar antihipertensivos por ortostatismo, documentar el motivo exacto de cada retiro en expediente y verificar comprensión mediante teach-back con seguimiento en 2 semanas", "ok": True, "ir": "fin", "fb": "Cierre de excelencia en multimorbilidad: desarticulas la cascada, documentas para continuidad y aseguras participación activa familiar."},
                            {"t": "Duplicar la furosemida para secar los tobillos definitivamente", "ok": False, "ir": "n3", "fb": "Empeoraría la hipotensión ortostática, el riesgo de caídas y la función renal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con criterio de internista senior. Eliminaste interacciones letales, planeaste tapering seguro y blindaste la continuidad terapéutica del paciente frágil.",
                    },
                },
            },
            "guias": [
                {"nombre": "AGS 2023 Updated Beers Criteria for Potentially Inappropriate Medication Use in Older Adults", "anio": 2023, "url": "https://doi.org/10.1111/jgs.18372"},
                {"nombre": "O'Mahony D et al. — STOPP/START Criteria Version 3 (European Geriatric Medicine)", "anio": 2023, "url": "https://doi.org/10.1007/s41999-023-00777-y"},
                {"nombre": "NICE NG56 — Multimorbidity: Clinical Assessment and Management", "anio": 2016, "url": "https://www.nice.org.uk/guidance/ng56"},
                {"nombre": "Deprescribing.org — Evidence-Based Deprescribing Guidelines & Algorithms", "anio": 2024, "url": "https://deprescribing.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 3: Paciente crónicamente crítico y hospitalización prolongada
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r4-b1-cronico-critico-prolongada",
            "numero": 3,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Paciente crónicamente crítico y hospitalización prolongada",
            "subtitulo": "Transición de UCI a piso, manejo de traqueostomía y gastrostomía, rehabilitación integral, síndrome PICS y coordinación de egreso complejo",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Síndrome PIICS/PICS, transición segura UCI-piso (I-PASS), seguridad en traqueostomía y PEG, rehabilitación MRC y coordinación de egreso",
            "preguntaInicial": "Un varón de 64 años sobrevive a 24 días en UCI por choque séptico grave y llega a tu piso de Medicina Interna con traqueostomía de 5 días, gastrostomía reciente, debilidad muscular severa, delirium fluctuante y seis infusiones orales heredadas: ¿cómo blindas la transición, previenes urgencias de vía aérea y coordinas una rehabilitación y egreso seguros?",
            "resumen": {
                "intro": "Los avances en soporte vital han multiplicado la supervivencia temprana en cuidados intensivos, pero han creado una población creciente de pacientes crónicamente críticos (CCI) que permanecen hospitalizados durante semanas con falla orgánica persistente, dispositivos invasivos y desgaste catabólico profundo. El internista de cuarto año coordina el tramo más vulnerable de esta trayectoria: la transición desde la UCI al piso, la vigilancia de traqueostomía y gastrostomía, la rehabilitación contra la debilidad adquirida y el egreso complejo. Dominar estos ejes reduce drásticamente los reingresos a UCI, la mortalidad a un año y el sufrimiento familiar.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología del paciente crónicamente crítico, PIICS y PICS",
                        "rotulos": [
                            "Definición de CCI",
                            "Eje PIICS catabólico",
                            "Síndrome PICS/PICS-F",
                            "Pronóstico a 1 año",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-cronico-critico",
                            "Abordaje integral del paciente crónicamente crítico: PIICS, transición UCI-piso, vía aérea, PEG y rehabilitación.",
                        ),
                        "puntos": [
                            "El paciente crónicamente crítico (chronic critical illness, CCI) suele definirse como aquel con estancia en UCI igual o mayor a ocho días que persiste con disfunción orgánica continua —particularmente necesidad de ventilación mecánica prolongada, traqueostomía, soporte nutricional enteral por sonda, encefalopatía persistente, insuficiencia renal dependiente de soporte o infecciones nosocomiales recurrentes— aun tras resolverse el choque o la agresión inicial que motivó su ingreso.",
                            "Su sustrato biológico es el síndrome de inflamación persistente, inmunosupresión y catabolismo (PIICS). Aunque los marcadores agudos ceden parcialmente, la liberación sostenida de mediadores proinflamatorios coexiste con agotamiento linfocitario (linfopenia prolongada, disminución de HLA-DR monocitario y susceptibilidad a patógenos oportunistas) y proteólisis muscular acelerada que conduce a caquexia profunda, sarcopenia refractaria, úlceras por presión y pobre cicatrización tisular.",
                            "A esta biología se suma el síndrome post-cuidados intensivos (PICS), que compromete tres esferas interdependientes: física (debilidad neuromuscular, fatiga, disfagia, neuropatía y dolor crónico), cognitiva (déficit ejecutivo, de memoria de trabajo y atención) y psiquiátrica (ansiedad, depresión y trastorno por estrés postraumático). No debe olvidarse el PICS-F: síntomas graves de duelo anticipado, insomnio, ansiedad o agotamiento en el cuidador familiar.",
                            "Comunicar con honestidad empática el pronóstico real transforma la toma de decisiones compartida: cerca de la mitad de los pacientes CCI fallecen dentro del primer año y una proporción menor recupera independencia funcional basal. Esta realidad clínica exige alinear tempranamente las metas de cuidado y preferencias vitales mientras se optimiza activamente cada intervención rehabilitadora y nutricional con potencial beneficio neto.",
                        ],
                    },
                    {
                        "titulo": "Transición segura de UCI a piso y depuración farmacológica",
                        "rotulos": [
                            "Criterios de traslado",
                            "Entrega I-PASS",
                            "Fármacos heredados",
                            "Vigilancia de reingreso",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-cronico-critico-transicion",
                            "Protocolo de transición UCI a piso: entrega I-PASS, conciliación de dispositivos/fármacos y prevención de reingreso.",
                        ),
                        "puntos": [
                            "La transición de UCI a hospitalización general es uno de los puntos de mayor riesgo de evento adverso grave y reingreso temprano en las primeras 48 a 72 horas. Antes de aceptar el traslado deben verificarse criterios objetivos: estabilidad hemodinámica sostenida sin vasopresores, patrón respiratorio seguro con secreciones manejables, balance hídrico conciliado, monitoreo adecuado en piso y un plan claro de escalamiento o techo terapéutico.",
                            "Una entrega estructurada mediante formato I-PASS reduce omisiones críticas al transferir el caso: severidad clínica y riesgo de descompensación, resumen evolutivo, lista priorizada de pendientes inmediatos (cultivos por cerrar, retiro de catéteres, cambio de cánula), conciencia situacional con planes de contingencia ('si satura <90 % o aumenta taquipnea…') y síntesis confirmada por el equipo receptor.",
                            "Casi todos los egresos de UCI arrastran fármacos iniciados por estrés agudo cuya indicación ya cesó: inhibidores de bomba de protones para profilaxis de úlcera por estrés, antipsicóticos típicos o atípicos iniciados por delirium, sedantes residuales, broncodilatadores sin obstrucción bronquial ni ASMA/EPOC, y suplementos electrolíticos empíricos. Auditar y depurar esa lista en las primeras 24 horas previene eventos adversos evitables.",
                            "Retirar oportunamente vías venosas centrales innecesarias, líneas arteriales y sondas urinarias reduce de inmediato infecciones asociadas a la atención de la salud (CLABSI y CAUTI). Simultáneamente, establecer metas claras de control glucémico hospitalario (140–180 mg/dL), tromboprofilaxis ajustada a peso y función renal y criterios tempranos de alerta de respuesta rápida blinda las primeras jornadas en piso.",
                        ],
                        "ejercicio": {
                            "pregunta": "Recibes en piso a un paciente post-UCI de 19 días de estancia que trae: omeprazol IV 40 mg/d (sin hemorragia), quetiapina 50 mg c/12 h (por agitación hace 10 días), sonda Foley permeable sin retención urinaria ni control estricto necesario y catéter venoso central de 16 días sin infusiones continuas. ¿Cuál es tu auditoría de las primeras 24 horas?",
                            "respuesta": "1) Suspender IBP profiláctico al desaparecer los factores de riesgo de úlcera por estrés; 2) Reevaluar y planear descenso/suspensión de quetiapina si el delirium cedió (vigilando QTc); 3) Retirar sonda Foley y evaluar residuo posmiccional; 4) Retirar CVC innecesario para prevenir CLABSI, sustituyendo por acceso periférico si aún requiere medicación IV.",
                        },
                    },
                    {
                        "titulo": "Manejo avanzado y urgencias de traqueostomía en piso",
                        "rotulos": [
                            "Tipos de cánula",
                            "Válvula Passy-Muir",
                            "Urgencias y decanulación",
                            "Camino a decanulación",
                        ],
                        "puntos": [
                            "Todo internista en piso debe conocer exactamente qué tipo de traqueostomía porta su paciente: fecha de colocación, diámetro interno, si es quirúrgica o percutánea, presencia de balón (neumotaponamiento) o fenestración y si posee endocánula removible. Mantener al pie de cama el kit de emergencia (cánula idéntica y una de menor calibre, obturador, aspirador funcional y fuente de oxígeno) es estándar básico de seguridad.",
                            "Para permitir fonación y mejorar la fisiología de la deglución suele emplearse la válvula fonatoria unidireccional (Passy-Muir), que abre en inspiración y cierra en espiración forzando el aire hacia las cuerdas vocales. Regla vital absoluta: el balón de la cánula debe estar COMPLETAMENTE DESINFLADO antes de colocar una válvula fonatoria; omitir este paso impide la espiración y provoca atrapamiento aéreo, neumotórax y paro cardiorrespiratorio.",
                            "Ante dificultad respiratoria súbita o desaturación en un paciente traqueostomizado, el algoritmo seguro prioriza retirar la endocánula para descartar tapón mucoso, intentar aspiración suave y verificar permeabilidad mientras se oxigena simultáneamente por cara y estoma. Si ocurre decanulación accidental en los primeros siete días (tracto inmaduro), no debe forzarse la reinserción a ciegas por riesgo de falsa vía mediastínica: debe asegurarse ventilación oral/intubación endotraqueal por experto.",
                            "Las fístulas traqueoinnominadas son una complicación catastrófica tardía (usualmente entre una y tres semanas) precedida en ocasiones por un sangrado centinela pulsátil. En sentido opuesto, cuando la patología causal resuelve, la secreción es escasa, la tos es efectiva y se tolera oclusión prolongada con endocánula sin balón (o prueba de azul de metileno y evaluación endoscópica), se progresa ordenadamente hacia la decanulación.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 2:00 h, un paciente con traqueostomía quirúrgica colocada hace 5 días presenta agitación súbita, SpO2 de 78 % y la cánula se encuentra completamente salida en la sábana. ¿Qué haces primero y qué maniobra está contraindicada?",
                            "respuesta": "Pide ayuda inmediata de vía aérea, aplica oxígeno alto flujo sobre boca/nariz y estoma, cubre el estoma con gasa estéril si ventilas con bolsa-mascarilla por vía aérea superior y prepara intubación orotraqueal estándar por experto. Está CONTRAINDICADO forzar la reinserción a ciegas de la cánula en un estoma inmaduro (<7 días) por alto riesgo de crear una falsa vía letal.",
                        },
                    },
                    {
                        "titulo": "Soporte nutricional, gastrostomía (PEG) y prevención de infecciones",
                        "rotulos": [
                            "Nutrición en PIICS",
                            "Síndrome de realimentación",
                            "Cuidados y complicaciones PEG",
                            "UPP y prevención IAAS",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-cronico-critico",
                            "Estrategia diaria de cuidado de dispositivos, gastrostomía (PEG), nutrición hiperproteica y prevención de complicaciones nosocomiales.",
                        ),
                        "puntos": [
                            "En fase crónica de recuperación catabólica, las guías ESPEN 2023 recomiendan aporte energético guiado preferentemente por calorimetría indirecta (o 25–30 kcal/kg/día) combinado con carga proteica elevada de 1.3 a 2.0 g/kg/día cuando la función renal lo permite, para frenar el desgaste muscular. Monitorizar balance nitrogenado, fuerza funcional y cicatrización orienta ajustes mejor que la albúmina aislada, que refleja inflamación.",
                            "La hospitalización prolongada mantiene riesgo de síndrome de realimentación tardío, especialmente tras periodos repetidos de ayuno por procedimientos o sepsis intercurrente. Antes de escalar calorías debe administrarse tiamina (200–300 mg/día), vigilar diariamente fósforo, potasio y magnesio y reponer agresivamente ante cualquier caída brusca para prevenir arritmias, insuficiencia respiratoria o falla cardiaca.",
                            "El cuidado de la gastrostomía endoscópica percutánea (PEG) incluye limpieza diaria con agua y jabón suave, rotación periódica una vez maduro el trayecto (después de 10–14 días) y evitar tensión excesiva del disco externo. La complicación mecánica tardía más temida es el síndrome de buried bumper (migración interna del tope hacia la pared gástrica), que se manifiesta con dolor, fuga periestomal, dificultad para infundir e imposibilidad de movilizar la sonda.",
                            "En caso de extracción accidental de una PEG madura (>4 semanas), debe colocarse rápidamente una sonda de reemplazo o Foley temporal para evitar que el tracto gastrocutáneo se cierre en pocas horas; si el trayecto es inmaduro (<2–4 semanas), se requiere valoración urgente por endoscopia o cirugía. Además, cambios posturales cada dos horas (escala Braden), superficies antiescaras y vigilancia diaria de dispositivos reducen úlceras por presión y sepsis tardía.",
                        ],
                    },
                    {
                        "titulo": "Rehabilitación integral, disfagia, ICUAW y delirium persistente",
                        "rotulos": [
                            "Debilidad adquirida (ICUAW)",
                            "Movilidad y terapia física",
                            "Evaluación de disfagia",
                            "Delirium y salud mental",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-cronico-critico-transicion",
                            "Integración de rehabilitación temprana, evaluación de disfagia y manejo no farmacológico de delirium persistente en PICS.",
                        ),
                        "puntos": [
                            "La debilidad adquirida en UCI (ICUAW) engloba polineuropatía y miopatía del paciente crítico y se diagnostica clínicamente con un puntaje en la escala MRC (Medical Research Council) menor de 48 sobre 60 puntos tras evaluar doce grupos musculares bilaterales en ausencia de causas alternativas. Afecta severamente los músculos respiratorios, retrasando el destete y prolongando la dependencia de cama.",
                            "La rehabilitación integral exige movilización temprana progresiva —desde ejercicios pasivos y electroestimulación neuromuscular hasta sedestación al borde de cama y marcha asistida utilizando la ICU Mobility Scale— coordinada diariamente entre fisioterapia, terapia ocupacional y enfermería. Reducir el reposo absoluto en cama acorta la ventilación mecánica, mejora la fuerza al egreso y disminuye el delirium.",
                            "La disfagia post-extubación y asociada a traqueostomía es extremadamente frecuente y predispone a neumonía por aspiración silenciosa, malnutrición y reingresos. Nunca debe reiniciarse vía oral empíricamente en un paciente CCI sin tamizaje formal de deglución; ante dudas o voz húmeda, la evaluación endoscópica con fibra óptica (FEES) o la videofluoroscopia definen consistencias seguras y necesidad de terapia foniátrica.",
                            "El delirium prolongado en piso requiere sostener un paquete ABCDEF extendido: despertar y orientación frecuentes, gafas y audífonos desde primera hora, luz diurna natural y protección del sueño nocturno, retiro de sujeciones físicas y minimización estricta de benzodiacepinas y anticolinérgicos. Paralelamente, el cribado de ansiedad, depresión y trastorno por estrés postraumático permite iniciar apoyo psicológico oportuno para el paciente y su familia.",
                        ],
                    },
                    {
                        "titulo": "Coordinación de egreso complejo y alineación de metas",
                        "rotulos": [
                            "Planeación temprana",
                            "Destinos posibles de egreso",
                            "Entrenamiento del cuidador",
                            "Adecuación terapéutica",
                        ],
                        "puntos": [
                            "La planificación del egreso de un paciente crónicamente crítico no empieza cuando el médico decide dar el alta, sino desde los primeros días tras salir de UCI. Reuniones multidisciplinarias semanales que integren Medicina Interna, trabajo social, rehabilitación, nutrición, enfermería y familia permiten anticipar barreras de vivienda, oxígeno, insumos de traqueostomía, bombas de infusión y cobertura aseguradora.",
                            "Según la reserva funcional, complejidad tecnológica y red de apoyo, los destinos posibles incluyen centro de cuidados prolongados o rehabilitación intensiva, hospitalización domiciliaria estructurada con enfermería especializada, egreso a casa con soporte familiar capacitado o programa de cuidados paliativos y hospicio cuando la trayectoria clínica es irreversible.",
                            "Antes de egresar con dispositivos complejos, el cuidador primario debe demostrar competencia práctica supervisada —no solo escuchar instrucciones verbales— en aspiración de secreciones, cuidado diario del estoma, manejo de bombas enterales, prevención de úlceras por presión, identificación de signos de alarma (sangrado traqueal, fiebre, obstrucción o fuga PEG) y acceso telefónico de respuesta rápida ante emergencias.",
                            "Finalmente, cuando tras semanas de soporte óptimo no existe progreso hacia el destete ni hacia una calidad de vida aceptable para el paciente, es responsabilidad ética del internista conducir juntas familiares estructuradas para recalibrar metas de cuidado. Adecuar el esfuerzo terapéutico hacia confort y dignidad cuando el soporte vital resulta fútil no es rendirse: es ejercer medicina de la más alta integridad.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Lista de control R4 para paciente crónicamente crítico",
                    "columnas": ["Dominio", "Estándar operativo", "Error crítico a evitar"],
                    "filas": [
                        ["Transición UCI → piso", "Entrega I-PASS + depuración de IBP/antipsicóticos/catéteres", "Arrastrar dispositivos y fármacos de estrés sin indicación activa"],
                        ["Traqueostomía", "Passy-Muir solo con balón DESINFLADO; kit doble calibre en cabecera", "Colocar válvula fonatoria con balón inflado o forzar reinserción <7 días"],
                        ["Nutrición y PEG", "Proteína 1.3–2.0 g/kg/d + vigilancia fósforo/K+/Mg2+/tiamina", "Ignorar buried bumper o tardar horas en sustituir PEG madura salida"],
                        ["Rehabilitación / PICS", "Escala MRC (<48 ICUAW), tamizaje FEES, ABCDEF extendido", "Reiniciar dieta oral sin evaluar disfagia ni planear egreso temprano"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar una válvula fonatoria Passy-Muir sin verificar que el balón (neumotaponamiento) esté completamente desinflado: causa atrapamiento aéreo mortal.",
                    "Intentar reinsertar a ciegas una cánula de traqueostomía decanulada en un estoma inmaduro (<7 días) por riesgo de falsa vía hacia mediastino.",
                    "Considerar un sangrado traqueal leve o pulsátil tardío como trauma menor sin descartar fístula traqueoinnominada inminente.",
                    "Mantener sondas Foley, CVC, benzodiacepinas o antipsicóticos heredados de la UCI sin indicación clínica vigente al llegar a piso.",
                ],
                "perlas": [
                    "El síndrome PIICS explica por qué el paciente crónicamente crítico combina inflamación crónica, linfopenia persistente y pérdida muscular acelerada.",
                    "Una auditoría farmacológica y de dispositivos en las primeras 24 horas post-UCI reduce delirium, infecciones nosocomiales y reingresos rápidos.",
                    "En traqueostomía, la regla de oro de supervivencia es absoluta: balón completamente desinflado antes de cualquier válvula fonatoria.",
                    "El síndrome de buried bumper en PEG se sospecha ante dolor, fuga periestomal, resistencia al infundir y pérdida de movilidad axial de la sonda.",
                    "Un puntaje MRC bilateral menor de 48/60 identifica debilidad adquirida en UCI e impulsa rehabilitación temprana y vigilancia del destete.",
                    "Capacitar al cuidador mediante demostración práctica y alinear metas reales desde el día uno transforma el egreso complejo en transición segura.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema de Medicina Interna R4 nos enfocaremos en el paciente crónicamente crítico y la hospitalización prolongada: una población compleja que exige precisión en dispositivos, rehabilitación y coordinación interdisciplinaria.",
                "puentes": [
                    "Comenzaremos definiendo el síndrome PIICS, el impacto multidimensional del PICS físico, cognitivo y psiquiátrico y el pronóstico real a un año.",
                    "Luego aseguraremos la transición de UCI a piso mediante entrega estructurada I-PASS, depuración de fármacos heredados y retiro oportuno de catéteres.",
                    "Revisaremos a detalle la seguridad en traqueostomía, la regla vital de la válvula Passy-Muir y el manejo de decanulación temprana y fístula traqueoinnominada.",
                    "En seguida integraremos nutrición hiperproteica ESPEN 2023, realimentación tardía y detección de complicaciones de gastrostomía como buried bumper.",
                    "Después abordaremos la debilidad adquirida en UCI con escala MRC, la evaluación formal de disfagia y el manejo no farmacológico del delirium prolongado.",
                    "Concluiremos coordinando el egreso complejo, la capacitación práctica del cuidador primario y la adecuación ética de metas cuando no hay recuperación funcional.",
                ],
                "cierre": "Cuidar al paciente crónicamente crítico con rigor técnico y empatía real redefine la diferencia entre solo sobrevivir a la UCI y recuperar una vida digna fuera del hospital.",
            },
            "tarjetas": [
                card("¿Qué tres ejes biológicos integran el síndrome PIICS del paciente crónicamente crítico?", "Inflamación persistente, inmunosupresión (linfopenia/agotamiento inmune e infecciones recurrentes) y catabolismo proteico sostenido con caquexia y sarcopenia."),
                card("¿Cuáles son los tres dominios del síndrome post-cuidados intensivos (PICS) en el sobreviviente?", "Dominio físico (debilidad neuromuscular, fatiga, disfagia), cognitivo (déficit de memoria y función ejecutiva) y psiquiátrico (ansiedad, depresión y TEPT)."),
                card("¿Qué fármacos heredados de la UCI suelen suspenderse al trasladar al paciente estable a piso?", "IBP de profilaxis de úlcera por estrés si ya cesaron los factores de riesgo, antipsicóticos por delirium resuelto, sedantes residuales y broncodilatadores sin indicación."),
                card("¿Cuál es la regla de seguridad absoluta antes de colocar una válvula fonatoria Passy-Muir en traqueostomía?", "El balón (neumotaponamiento) debe estar COMPLETAMENTE DESINFLADO; colocarla con el balón inflado impide espirar y causa atrapamiento aéreo y paro."),
                card("Ante decanulación accidental de una traqueostomía reciente (<7 días), ¿qué maniobra está contraindicada?", "Está contraindicado forzar la reinserción a ciegas en un estoma inmaduro por alto riesgo de falsa vía mediastínica; debe asegurarse vía aérea oral por experto."),
                card("¿Qué complicación grave debe sospecharse ante un sangrado centinela pulsátil 1–3 semanas tras traqueostomía?", "Fístula traqueoinnominada: urgencia quirúrgica potencialmente fulminante que requiere hiperinflación temporal del balón o compresión digital urgente si sangra masivamente."),
                card("¿Qué aporte proteico diario recomienda ESPEN 2023 en la fase crónica catabólica de recuperación post-UCI?", "Aproximadamente 1.3 a 2.0 g/kg/día (según reserva renal), acompañado de energía ajustada y vigilancia de fósforo, potasio, magnesio y tiamina."),
                card("¿Cómo se presenta clínicamente el síndrome de 'buried bumper' en una sonda de gastrostomía (PEG)?", "Migración del disco interno hacia la pared gástrica: dolor abdominal al infundir, fuga periestomal, obstrucción/alta resistencia e imposibilidad de rotar o movilizar la sonda."),
                card("¿Qué diferencia la conducta tras salida accidental de una PEG madura (>4 semanas) vs inmadura (<2–4 semanas)?", "En madura se reemplaza rápidamente (o sonda Foley temporal) para mantener el tracto abierto; en inmadura requiere valoración endoscópica o quirúrgica urgente."),
                card("¿Qué puntaje en la escala MRC bilateral define clínicamente debilidad adquirida en UCI (ICUAW)?", "Puntaje total menor de 48 sobre 60 puntos tras evaluar 12 grupos musculares bilaterales, en ausencia de causa neurológica alternativa."),
                card("¿Qué estudios instrumentales confirman disfagia y aspiración silenciosa antes de reiniciar vía oral en un paciente CCI?", "Evaluación endoscópica de la deglución con fibra óptica (FEES) o videofluoroscopia de la deglución."),
                card("¿Qué debe incluir siempre la capacitación del cuidador antes del alta domiciliaria de un paciente con traqueostomía o PEG?", "Demostración práctica supervisada de aspiración, cuidados de estoma, infusión enteral, detección de signos de alarma y acceso rápido a urgencias."),
            ],
            "preguntas": [
                preg(
                    "Un paciente traqueostomizado con cánula con balón inicia terapia de comunicación y colocan una válvula fonatoria Passy-Muir sin desinflar el balón. Dos minutos después desarrolla pánico, cianosis y bradicardia. ¿Cuál es la causa y la acción inmediata?",
                    [
                        "Retirar de inmediato la válvula fonatoria, desinflar el balón y ventilar/oxigenar por la cánula tras verificar permeabilidad",
                        "Administrar morfina IV para reducir la ansiedad y mantener la válvula colocada",
                        "Inflar aún más el balón para evitar fugas alrededor del estoma",
                        "Solicitar una radiografía de tórax antes de retirar la válvula",
                    ],
                    0,
                    "La válvula unidireccional con balón inflado atrapa todo el aire inspirado sin vía de salida espiratoria, provocando hiperinsuflación y paro.",
                ),
                preg(
                    "Un paciente con estancia previa de 22 días en UCI presenta linfopenia persistente, infecciones nosocomiales repetidas, pérdida de 14 kg de masa magra y PCR moderadamente elevada persistente. ¿Qué síndrome describe esta fisiopatología?",
                    [
                        "Síndrome de realimentación clásico hiperagudo",
                        "Síndrome PIICS (inflamación persistente, inmunosupresión y catabolismo)",
                        "Choque distributivo hiperdinámico reversible",
                        "Síndrome de lisis tumoral tardía",
                    ],
                    1,
                    "PIICS explica la inflamación mantenida, agotamiento inmune y catabolismo muscular prolongado en pacientes crónicamente críticos.",
                ),
                preg(
                    "Un varón de 66 años con PEG colocada hace 4 meses refiere dolor intenso al pasar la nutrición, fuga ácida alrededor del estoma y enfermería nota que la sonda no gira ni avanza hacia el interior. ¿Cuál es la sospecha principal?",
                    [
                        "Estreñimiento funcional leve",
                        "Reflujo biliar aislado",
                        "Síndrome de buried bumper (migración interna del tope hacia la pared gástrica)",
                        "Alergia cutánea al látex",
                    ],
                    2,
                    "La tríada de dolor, fuga/obstrucción e inmovilidad axial de la sonda PEG sugiere buried bumper y requiere confirmación endoscópica y retiro/reemplazo.",
                ),
                preg(
                    "Durante la valoración física de un paciente tras 3 semanas de ventilación mecánica y esteroides, obtienes un puntaje MRC total bilateral de 38/60 sin déficit focal central ni alteración sensitiva asimétrica. ¿Qué diagnóstico se establece?",
                    [
                        "Esclerosis lateral amiotrófica aguda",
                        "Síndrome de Guillain-Barré típico por Campylobacter",
                        "Hipotensión ortostática neurógena",
                        "Debilidad adquirida en UCI (ICUAW, MRC <48/60)",
                    ],
                    3,
                    "Un puntaje MRC bilateral <48/60 en contexto crítico tras excluir otras causas confirma ICUAW e indica rehabilitación temprana intensiva.",
                ),
                preg(
                    "¿Cuál de las siguientes acciones al recibir en piso un traslado post-UCI reduce con mayor evidencia el riesgo de CLABSI y CAUTI?",
                    [
                        "Auditar diariamente y retirar de inmediato catéteres venosos centrales y sondas urinarias sin indicación activa",
                        "Cambiar rutinariamente la sonda Foley cada 3 días aunque esté permeable",
                        "Administrar antibióticos profilácticos mientras permanezca el catéter colocado",
                        "Dejar el catéter central 'por si acaso' durante toda la hospitalización restante",
                    ],
                    0,
                    "La duración de exposición al dispositivo es el principal factor modificable; el retiro temprano diario es la medida de mayor impacto.",
                ),
                preg(
                    "Un paciente con traqueostomía colocada hace 16 días presenta un sangrado rojo brillante pulsátil escaso por el estoma que cede solo tras toser. ¿Qué conducta corresponde?",
                    [
                        "Aplicar crema tópica humectante y vigilar hasta el pase matutino",
                        "Tratar como posible sangrado centinela de fístula traqueoinnominada: activar alerta quirúrgica/endoscópica urgente sin retirar la cánula innecesariamente",
                        "Administrar aspirina profiláctica para evitar trombosis traqueal",
                        "Colocar inmediatamente una válvula fonatoria con balón inflado",
                    ],
                    1,
                    "El sangrado centinela pulsátil en semanas 1–3 obliga a descartar de urgencia fístula traqueoinnominada por riesgo de hemorragia fulminante.",
                ),
                preg(
                    "¿Qué intervención es indispensable antes de permitir el reinicio de la vía oral en un paciente que tuvo intubación prolongada y traqueostomía?",
                    [
                        "Iniciar dieta blanda directamente si el paciente pide agua",
                        "Comprobar únicamente saturación de oxígeno en reposo",
                        "Realizar tamizaje formal de deglución y, ante riesgo o duda, evaluación instrumental con FEES o videofluoroscopia",
                        "Suspender por completo la nutrición enteral antes de probar líquidos",
                    ],
                    2,
                    "La aspiración silenciosa post-extubación y con traqueostomía es frecuente y requiere evaluación estructurada antes de reiniciar vía oral.",
                ),
                preg(
                    "Al estructurar la entrega de un paciente complejo de UCI a piso mediante I-PASS, ¿qué elemento evita principalmente la pasividad ante un deterioro súbito nocturno?",
                    [
                        "Omitir el resumen evolutivo para ahorrar tiempo",
                        "Anotar únicamente la lista de diagnósticos de ingreso",
                        "Eliminar toda mención a dispositivos invasivos",
                        "Contingencia y conciencia situacional explícitas ('si ocurre X, evaluar Y y activar respuesta rápida') con verificación cerrada del receptor",
                    ],
                    3,
                    "I-PASS explicita planes de contingencia y obliga a síntesis de confirmación (synthesis by receiver), cerrando brechas críticas en guardia.",
                ),
            ],
            "caso": {
                "titulo": "Piso R4: transición post-UCI y seguridad de dispositivos en paciente CCI",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en tu sala de Medicina Interna a una mujer de 61 años que estuvo 26 días en UCI por neumonía grave y choque séptico. Porta traqueostomía quirúrgica colocada hace 5 días, PEG aún inmadura (hace 8 días), CVC subclavio de 18 días sin vasopresores, sonda Foley sin retención, omeprazol IV profiláctico y haloperidol pautado. Tiene MRC de 40/60. ¿Cuál es tu paquete inicial de seguridad al ingreso a piso?",
                        "opciones": [
                            {"t": "Completar entrega I-PASS verificando kit de traqueostomía en cabecera, retirar CVC/Foley sin indicación, suspender IBP/revisar haloperidol e iniciar fisioterapia temprana + vigilancia de fósforo/K+/Mg2+/tiamina", "ok": True, "ir": "n2", "fb": "Excelente auditoría integral post-UCI: reduces IAAS, previenes delirium y proteges el eje nutricional/rehabilitador."},
                            {"t": "Dejar todos los catéteres, Foley y fármacos de UCI intactos por dos semanas hasta que 'se acostumbre' al piso", "ok": False, "ir": "n1", "fb": "Exponer a un paciente PIICS a dispositivos y fármacos innecesarios dispara CLABSI, CAUTI y delirium."},
                            {"t": "Retirar inmediatamente la sonda PEG de 8 días para probar dieta líquida oral sin estudio de deglución", "ok": False, "ir": "n1", "fb": "Doble riesgo: aspiración silenciosa grave y cierre/fuga peritoneal en un estoma PEG inmaduro."},
                        ],
                    },
                    "n2": {
                        "texto": "Al día siguiente, enfermería intenta colocar una válvula fonatoria Passy-Muir para que la paciente se comunique con su hija, pero no verifica el balón. La paciente se pone pálida, agitada y su SpO2 cae a 80 %. ¿Qué haces en los primeros segundos?",
                        "opciones": [
                            {"t": "Aumentar la presión del balón y administrar benzodiacepina para calmarla", "ok": False, "ir": "n2", "fb": "Fatal: agrava el atrapamiento aéreo total y deprime el impulso ventilatorio."},
                            {"t": "Retirar inmediatamente la válvula fonatoria, comprobar y desinflar por completo el balón, aspirar suavemente por endocánula y oxigenar recuperando permeabilidad aérea", "ok": True, "ir": "n3", "fb": "Reacción de especialista: resolviste de inmediato una urgencia obstructiva reversible de vía aérea."},
                            {"t": "Solicitar tomografía de tórax urgente antes de manipular el dispositivo", "ok": False, "ir": "n2", "fb": "Inaceptable retraso ante una hipoxemia aguda causada directamente por atrapamiento aéreo mecánico."},
                        ],
                    },
                    "n3": {
                        "texto": "Tres semanas después la paciente logra tolerar desinflado y oclusión con buena tos, pero persiste con debilidad moderada (MRC 46/60) y requiere rehabilitación respiratoria y nutrición por PEG. La familia desea llevarla a casa. ¿Qué define un egreso seguro?",
                        "opciones": [
                            {"t": "Dar alta hoy con una hoja impresa sin entrenar a la familia porque ya pasó más de un mes hospitalizada", "ok": False, "ir": "n3", "fb": "El alta sin capacitación práctica dispara reingresos evitables y eventos adversos graves en domicilio."},
                            {"t": "Retenerla indefinidamente sin plan de egreso ni rehabilitación domiciliaria", "ok": False, "ir": "n3", "fb": "Aumenta el riesgo de nuevas infecciones nosocomiales y deterioro cognitivo/funcional."},
                            {"t": "Coordinar reunión multidisciplinaria, verificar FEES antes de dieta oral, completar demostración práctica supervisada del cuidador (estoma, PEG, alarmas), asegurar insumos y enlazar seguimiento domiciliario y rehabilitación", "ok": True, "ir": "fin", "fb": "Transición de egreso ejemplar centrada en seguridad, funcionalidad y apoyo real a la familia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manejo sobresaliente del paciente crónicamente crítico. Ejecutaste una transición post-UCI segura, resolviste una urgencia crítica de válvula fonatoria y coordinaste un egreso domiciliario sostenible.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESPEN Practical and Partially Revised Guideline: Clinical Nutrition in the ICU", "anio": 2023, "url": "https://doi.org/10.1016/j.clnu.2023.07.011"},
                {"nombre": "SCCM — ICU Liberation (ABCDEF Bundle) & Post-Intensive Care Syndrome (PICS)", "anio": 2024, "url": "https://www.sccm.org/clinical-resources/iculiberation-home"},
                {"nombre": "National Tracheostomy Safety Project — Multidisciplinary Tracheostomy Guidelines", "anio": 2023, "url": "https://www.tracheostomy.org.uk/"},
                {"nombre": "I-PASS Study Group — Handoff Bundle for Safe Care Transitions", "anio": 2022, "url": "https://www.ipassinstitute.com/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 4: Complicaciones multisistémicas de enfermedades crónicas avanzadas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r4-b1-complicaciones-multisistemicas-cronicas",
            "numero": 4,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Complicaciones multisistémicas de enfermedades crónicas avanzadas",
            "subtitulo": "Síndrome cardiorrenal, síndrome hepatopulmonar, hipertensión portopulmonar, ACLF y falla multiorgánica crónica",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "SCR tipos 1-5, descongestión guiada por UNa y VExUS, SHP (burbujas tardías), PoPH (cateterismo derecho) y manejo de ACLF/SHR-LRA",
            "preguntaInicial": "Un varón de 60 años con cirrosis Child-Pugh B presenta disnea que empeora al sentarse y SpO2 de 84 % de pie frente a 92 % en decúbito, mientras otro paciente con insuficiencia cardiaca congestiva sube su creatinina de 1.5 a 1.9 mg/dL tras iniciar furosemida IV: ¿cómo diferencias SHP de hipertensión portopulmonar y cuándo mantienes la descongestión en el síndrome cardiorrenal?",
            "resumen": {
                "intro": "En las etapas avanzadas de insuficiencia cardiaca, cirrosis hepática y enfermedad renal crónica, los órganos dejan de fallar de forma aislada y desencadenan círculos viciosos hemodinámicos, neurohormonales e inflamatorios. El internista de cuarto año debe dominar la fisiopatología de acoplamiento interorgánico: diferenciar congestión venosa renal de bajo gasto puro en el síndrome cardiorrenal, separar con precisión síndrome hepatopulmonar de hipertensión portopulmonar y reconocer oportunamente la insuficiencia hepática aguda sobre crónica. Estas decisiones determinan directamente tanto la supervivencia inmediata como el acceso oportuno a trasplante.",
                "secciones": [
                    {
                        "titulo": "Síndrome cardiorrenal (SCR): taxonomía de Ronco y congestión venosa",
                        "rotulos": [
                            "Clasificación SCR 1-5",
                            "Eje PVC y perfusión renal",
                            "Resistencia a diuréticos",
                            "WRF permisivo vs lesión",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-cardiorrenal-hps",
                            "Acoplamiento interorgánico en enfermedad crónica avanzada: síndrome cardiorrenal, SHP, PoPH y ACLF.",
                        ),
                        "puntos": [
                            "La clasificación de Ronco divide el síndrome cardiorrenal en cinco tipos según temporalidad y órgano iniciador: tipo 1 (falla cardiaca aguda que induce LRA), tipo 2 (insuficiencia cardiaca crónica que induce ERC progresiva), tipo 3 (LRA aguda que desencadena disfunción cardiaca aguda), tipo 4 (ERC crónica que causa remodelado y disfunción cardiaca) y tipo 5 (enfermedad sistémica simultánea como sepsis, amiloidosis o lupus eritematoso que daña ambos órganos).",
                            "El paradigma fisiopatológico moderno desplazó la idea de que el SCR tipo 1 deriva únicamente de bajo gasto cardiaco anterógrado. El predictor hemodinámico más potente de deterioro renal agudo es la congestión venosa renal (elevación sostenida de presión venosa central): al incrementarse la presión retrógrada dentro de una cápsula renal inextensible cae el gradiente arteriovenoso de perfusión, agravándose la hipoxia medular junto con activación neurohormonal del SRAA y sistema simpático.",
                            "La resistencia a los diuréticos de asa emerge por hipertrofia y avidez distal de sodio en el túbulo contorneado distal, hipoalbuminemia que reduce el transporte luminal del fármaco, absorción intestinal errática por edema esplácnico y competencia orgánica por secreción en el túbulo proximal. Superarla exige estrategias farmacológicas intravenosas dirigidas y bloqueo tubular combinado más allá de insistir con dosis orales bajas o espaciadas.",
                            "Uno de los errores más costosos en hospitalización es suspender prematuramente los diuréticos o el tratamiento modificador de la enfermedad (GDMT) ante una elevación modesta de creatinina (0.3–0.5 mg/dL) durante descongestión clínica efectiva. Este pseudo-empeoramiento renal (WRF permisivo por hemoconcentración e incremento transitorio de albúmina) suele acompañarse de mejoría disneica y buen pronóstico, a diferencia de la lesión tubular verdadera evaluada con biomarcadores como NGAL o cistatina C.",
                        ],
                    },
                    {
                        "titulo": "Descongestión guiada por fisiología y preservación de GDMT",
                        "rotulos": [
                            "Natriuresis a las 2 horas",
                            "Bloqueo secuencial ADVOR",
                            "VExUS y ultrasonido",
                            "Quelantes y ultrafiltración",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-cardiorrenal-hepatopulmonar",
                            "Algoritmo multimodal de descongestión cardiorrenal guiada por natriuresis/VExUS y diagnóstico diferencial SHP vs PoPH.",
                        ),
                        "puntos": [
                            "Las guías contemporáneas de insuficiencia cardiaca recomiendan guiar la titulación de diuréticos de asa IV mediante respuesta cuantitativa temprana: sodio urinario puntual (UNa) a las dos horas mayor de 50–70 mEq/L y gasto urinario sostenido superior a 100–150 mL/hora. Si no se alcanza esa meta, la dosis intravenosa se duplica de inmediato (hasta techo seguro) para no perder días críticos en congestión.",
                            "Cuando persiste refractariedad pese a dosis altas de diurético de asa, el bloqueo secuencial de nefrona restaura la natriuresis: añadir tiazida o metolazona bloquea la reabsorción distal, mientras que acetazolamida IV (500 mg/día, respaldada por el ensayo ADVOR) inhibe la anhidrasa carbónica proximal acelerando la descongestión. Incorporar iSGLT2 aporta natriuresis osmótica, nefroprotección y menor reingreso.",
                            "Evaluar la volemia solo por crepitos o edema periférico conduce a altas prematuras con congestión subclínica. Integrar VExUS (vena cava inferior ≥2 cm más Doppler hepático, portal e intrarrenal), ultrasonido pulmonar (líneas B difusas) y tendencia de NT-proBNP permite confirmar verdadera euvolemia antes del egreso y evitar tanto la sobrecarga persistente como la depleción excesiva.",
                            "La hiperkalemia ya no justifica abandonar permanentemente IECA, ARA-II, ARNI ni antagonistas de mineralocorticoides: los quelantes modernos (ciclosilicato de sodio y zirconio o patirómer) permiten sostener el bloqueo neurohormonal con seguridad. La ultrafiltración o terapia de reemplazo renal se reserva para congestión refractaria con oliguria severa o acidosis/hiperkalemia incontrolable.",
                        ],
                        "ejercicio": {
                            "pregunta": "Paciente hospitalizado por IC descompensada con VExUS grado 3, recibió 40 mg IV de furosemida. A las 2 horas, el sodio urinario puntual es de 34 mEq/L y el gasto urinario acumulado es de 110 mL en 2 h. Su creatinina subió de 1.4 a 1.6 mg/dL mientras sigue muy edematoso. ¿Cuál es la conducta correcta?",
                            "respuesta": "El UNa de 34 mEq/L (<50–70) y uresis de 55 mL/h demuestran respuesta natriurética inadecuada; el alza leve de Cr no debe frenar la descongestión. Debes duplicar la dosis de furosemida a 80 mg IV, considerar añadir acetazolamida 500 mg IV (o tiazida) y repetir UNa a las 2 horas manteniendo vigilancia estrecha de electrolitos.",
                        },
                    },
                    {
                        "titulo": "Síndrome hepatopulmonar (SHP): tríada, burbujas y trasplante",
                        "rotulos": [
                            "Tríada diagnóstica SHP",
                            "Platipnea y ortodeoxia",
                            "Eco con burbujas tardío",
                            "Gravedad y excepción MELD",
                        ],
                        "puntos": [
                            "El síndrome hepatopulmonar (SHP) afecta aproximadamente al 10–30 % de los candidatos a trasplante hepático y se define por una tríada obligatoria: enfermedad hepática crónica o hipertensión portal, defecto de oxigenación arterial (gradiente alveolo-arterial ≥15 mmHg en aire ambiente, o ≥20 mmHg en mayores de 64 años) y dilataciones vasculares intrapulmonares (IPVDs) que generan shunt funcional derecha-izquierda.",
                            "La sobreproducción hepática/pulmonar de óxido nítrico dilata los capilares precapilares y poscapilares predominantemente en las bases pulmonares, impidiendo que el oxígeno difunda hasta el centro del flujo eritrocitario. Su hallazgo clínico clásico es la platipnea-ortodeoxia: disnea y caída de PaO2 ≥4 mmHg (o SpO2 ≥5 %) al pasar del decúbito a la bipedestación debido al mayor flujo gravitacional hacia las bases dilatadas.",
                            "El método diagnóstico estándar es el ecocardiograma transtorácico con contraste salino agitado (burbujas): la aparición de microburbujas en cavidades izquierdas de forma tardía —entre el tercer y sexto ciclo cardiaco tras opacificar cavidades derechas— confirma dilatación vascular intrapulmonar, diferenciándolo del cortocircuito intracardiaco (foramen oval permeable), donde las burbujas cruzan de forma inmediata en uno a dos ciclos.",
                            "El SHP se estadifica según PaO2 en aire ambiente: leve (≥80 mmHg), moderado (60–79), grave (50–59) y muy grave (<50 mmHg). No existe farmacoterapia curativa eficaz; el soporte consiste en oxígeno suplementario y el único tratamiento definitivo es el trasplante hepático, que suele revertir la hipoxemia en meses y otorga puntos de excepción MELD cuando la PaO2 es menor de 60 mmHg.",
                        ],
                    },
                    {
                        "titulo": "Hipertensión portopulmonar (PoPH) y diagnóstico diferencial cirrótico",
                        "rotulos": [
                            "Criterios CCD (ESC 2022)",
                            "PoPH vs SHP",
                            "Riesgo de BB no selectivos",
                            "Terapia puente y trasplante",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-cardiorrenal-hps",
                            "Contraste fisiopatológico y hemodinámico entre síndrome hepatopulmonar (vasodilatación) e hipertensión portopulmonar (vasoconstricción).",
                        ),
                        "puntos": [
                            "A diferencia del SHP (vasodilatación), la hipertensión portopulmonar (PoPH) es una hipertensión arterial pulmonar del grupo 1 causada por vasoconstricción y remodelado proliferativo arteriolar pulmonar en pacientes con hipertensión portal. Las guías ESC/ERS 2022 definen su diagnóstico por cateterismo cardiaco derecho (CCD): presión arterial pulmonar media (mPAP) >20 mmHg, presión en cuña (PCP) ≤15 mmHg y resistencia vascular pulmonar (RVP) >2 unidades Wood.",
                            "Es imperativo distinguir clínicamente y hemodinámicamente la PoPH del síndrome hepatopulmonar y de otras causas de disnea en cirrosis como hidrotórax hepático, edema pulmonar cardiogénico, estado hiperdinámico o ascitis a tensión. Un ecocardiograma con PSAP estimada elevada es solo método de tamizaje; nunca debe confirmarse PoPH ni iniciarse vasodilatadores específicos sin cateterismo cardiaco derecho formal que excluya congestión poscapilar.",
                            "El error terapéutico clásico más peligroso consiste en mantener betabloqueadores no selectivos (propranolol, nadolol, carvedilol) indicados para profilaxis de várices esofágicas en un paciente con PoPH moderada a grave. Al reducir la frecuencia y contractilidad del ventrículo derecho claudicante, precipitan síncope, colapso hemodinámico y muerte súbita; en estos casos la profilaxis variceal debe migrarse a ligadura endoscópica.",
                            "El manejo dirigido de PoPH utiliza terapias específicas de hipertensión arterial pulmonar —inhibidores de fosfodiesterasa 5 (sildenafil, tadalafil), antagonistas de endotelina (vigilando hepatotoxicidad) o prostanoides parenterales en casos graves— buscando llevar la hemodinámica a metas seguras (mPAP <35 mmHg con función VD preservada) como puente al trasplante hepático, ya que mPAP >45–50 mmHg no controlada suele contraindicar la cirugía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 57 años con cirrosis e hipertensión portal refiere disnea progresiva y síncope de esfuerzo. Eco: velocidad pico de regurgitación tricuspídea elevada, VD dilatado, sin burbujas tardías. CCD: mPAP 38 mmHg, PCP 11 mmHg, RVP 5.2 UW. Toma nadolol 40 mg/d por várices. ¿Qué diagnóstico y qué 3 acciones indicas?",
                            "respuesta": "Diagnóstico: hipertensión portopulmonar (PoPH) moderada-grave (mPAP >20, PCP <=15, RVP >2 UW). Acciones: 1) Suspender nadolol y sustituir profilaxis variceal por ligadura endoscópica; 2) Iniciar terapia específica PAH (ej. inhibidor PDE5 o antagonista de endotelina vigilando función hepática); 3) Derivar a centro de trasplante para reevaluación hemodinámica (meta mPAP <35 mmHg).",
                        },
                    },
                    {
                        "titulo": "Falla multiorgánica crónica, ACLF y síndrome hepatorrenal-LRA",
                        "rotulos": [
                            "Definición de ACLF",
                            "Criterios SHR-LRA",
                            "Albúmina + terlipresina",
                            "Acoplamiento multisistémico",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-cardiorrenal-hepatopulmonar",
                            "Identificación de complicaciones multisistémicas avanzadas: ACLF, SHR-LRA, cardiomiopatía cirrótica y síndromes cruzados.",
                        ),
                        "puntos": [
                            "La insuficiencia hepática aguda sobre crónica (ACLF) se diferencia de la descompensación cirrótica habitual por la irrupción de inflamación sistémica intensa, fallas orgánicas agudas simultáneas (hepática, renal, cerebral, coagulación, circulatoria o respiratoria) y altísima mortalidad a veintiocho días. Las escalas validadas CLIF-C OF y CLIF-C ACLF cuantifican con precisión la severidad (grados 1 a 3) y orientan tanto el escalamiento prioritario como los límites de futilidad terapéutica.",
                            "El síndrome hepatorrenal con lesión renal aguda (SHR-LRA) es un diagnóstico de exclusión funcional estricta que exige cirrosis con ascitis, LRA según criterios KDIGO/ICA, ausencia de choque séptico o hipovolémico, suspensión previa de nefrotóxicos y diuréticos y falta de respuesta renal tras cuarenta y ocho horas de expansión plasmática con albúmina (1 g/kg/día, máximo 100 g/día), además de descartar glomerulonefritis activa u obstrucción urinaria mediante ultrasonido.",
                            "La vasoconstricción esplácnica de primera línea emplea terlipresina (preferiblemente en infusión continua para reducir eventos isquémicos periféricos e intestinales) o norepinefrina en terapia intensiva junto con albúmina controlada. Un aprendizaje crítico reciente (estudio CONFIRM) advierte que dicha combinación en pacientes con hipoxemia basal, ACLF grado 3 o sobrecarga hídrica dispara el riesgo de edema pulmonar agudo y falla respiratoria mortal, exigiendo monitoreo estricto de SpO2, balance y VExUS.",
                            "Más allá de hígado y riñón, la falla crónica multiorgánica acopla cardiomiopatía cirrótica (respuesta inotrópica embotada y disfunción diastólica al estrés), hipertensión intraabdominal por ascitis a tensión que comprime vasos renales, síndrome pulmón-riñón en vasculitis sistémica y el triángulo anemia–inflamación–caquexia. Evaluar cada órgano en función de su interacción con el resto evita intervenciones que mejoran un biomarcador aislado mientras descompensan críticamente otro sistema.",
                        ],
                    },
                    {
                        "titulo": "Trasplante multiorgánico, soporte extracorpóreo y paliación",
                        "rotulos": [
                            "Referencia a trasplante dual",
                            "Criterios de no futilidad",
                            "TIPS y soporte paliativo",
                            "Trayectoria terminal",
                        ],
                        "puntos": [
                            "Reconocer oportunamente el techo de la terapia médica evita retrasar la referencia a trasplante único o combinado (hígado-riñón simultáneo o corazón-riñón). La indicación de trasplante hepatorrenal simultáneo suele guiarse por ERC establecida (TFG persistente ≤40 mL/min) o LRA prolongada dependiente de diálisis ≥6 semanas con escasa probabilidad de recuperación renal intrínseca.",
                            "El soporte extracorpóreo —ECMO, asistencia ventricular izquierda (LVAD), hemofiltración continua o soporte hepático artificial— solo debe considerarse como puente claro hacia recuperación viable, trasplante o decisión informada (bridge to decision). Utilizarlo como destino prolongado en ACLF grado 3 con falla multiorgánica no reversible genera sufrimiento desproporcionado y alto consumo de recursos sin beneficio neto.",
                            "Para pacientes no elegibles a trasplante con ascitis refractaria, edema cardiorrenal intratable o disnea crónica, las estrategias paliativas avanzadas preservan confort y reducen hospitalizaciones: paracentesis de gran volumen periódica o catéter peritoneal tunelizado, TIPS selectivo (evitando si existe encefalopatía grave o PoPH severa), diálisis peritoneal paliativa en SCR avanzado y opioides seguros en dosis bajas ajustadas.",
                            "La trayectoria clínica en insuficiencia cardiaca terminal y cirrosis avanzada se caracteriza por altibajos impredecibles donde cada hospitalización deja un nuevo nivel basal más bajo. Integrar cuidados paliativos tempranos en paralelo al manejo óptimo —no solo en las últimas horas de vida— permite discutir voluntades anticipadas, controlar prurito, calambres, disnea y angustia existencial con dignidad.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación práctica: síndrome hepatopulmonar vs hipertensión portopulmonar",
                    "columnas": ["Característica", "Síndrome hepatopulmonar (SHP)", "Hipertensión portopulmonar (PoPH)"],
                    "filas": [
                        ["Fisiopatología", "Vasodilatación intrapulmonar (NO) y shunt D→I", "Vasoconstricción y remodelado arteriolar pulmonar"],
                        ["Clínica típica", "Platipnea-ortodeoxia, cianosis, acropaquia", "Disnea de esfuerzo, síncope, falla VD"],
                        ["Diagnóstico clave", "A-a ≥15 (≥20 si >64 a) + burbujas tardías (3–6 ciclos)", "CCD: mPAP >20, PCP ≤15, RVP >2 UW"],
                        ["Conducta / Trasplante", "O2 + excepción MELD si PaO2 <60 mmHg", "Evitar BB no selectivos; PDE5/ERA puente si mPAP <35"],
                    ],
                },
                "banderas_rojas": [
                    "Suspender prematuramente furosemida o GDMT ante un alza modesta de creatinina (0.3–0.5 mg/dL) mientras persiste congestión clínica y VExUS elevado.",
                    "Mantener betabloqueadores no selectivos (propranolol, nadolol, carvedilol) en un paciente cirrótico con PoPH moderada o grave.",
                    "Iniciar vasodilatadores pulmonares específicos por sospecha ecocardiográfica de PoPH sin confirmación hemodinámica mediante cateterismo derecho.",
                    "Administrar albúmina intensiva y terlipresina en SHR-LRA con hipoxemia basal o ACLF grado 3 sin vigilar sobrecarga pulmonar y edema agudo.",
                ],
                "perlas": [
                    "La presión venosa central elevada predice mejor el deterioro renal en IC descompensada que el bajo gasto cardiaco aislado.",
                    "Un sodio urinario a las 2 horas <50–70 mEq/L tras diurético de asa IV indica resistencia diurética temprana y obliga a duplicar dosis.",
                    "En eco con burbujas, el paso tardío (≥3–6 ciclos cardiacos) apunta a SHP; el paso inmediato (1–2 ciclos) sugiere cortocircuito intracardiaco.",
                    "La PoPH y el SHP son opuestos vasculares: en PoPH, suspender betabloqueadores no selectivos y migrar a ligadura variceal salva vidas.",
                    "El ensayo ADVOR respalda añadir acetazolamida IV para potenciar el bloqueo proximal y acelerar la descongestión en IC aguda.",
                    "En ACLF y enfermedad orgánica terminal, integrar cuidados paliativos en paralelo al manejo médico evita intervenciones fútiles tardías.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al cuarto tema de Medicina Interna R4. Hoy conectaremos el fallo de múltiples órganos en enfermedad crónica avanzada: síndrome cardiorrenal, síndrome hepatopulmonar, hipertensión portopulmonar e insuficiencia hepática aguda sobre crónica.",
                "puentes": [
                    "Primero revisaremos la clasificación de Ronco y por qué la congestión venosa renal supera al bajo gasto aislado en la génesis del síndrome cardiorrenal.",
                    "Después aplicaremos descongestión cuantitativa guiada por natriuresis a las dos horas, bloqueo secuencial tipo ADVOR, VExUS y quelantes modernos de potasio.",
                    "Abordaremos luego el síndrome hepatopulmonar, su tríada diagnóstica, la platipnea-ortodeoxia y la interpretación del ecocardiograma con burbujas tardías.",
                    "Contrastaremos enseguida con la hipertensión portopulmonar, los criterios hemodinámicos ESC/ERS 2022 y el peligro mortal de mantener betabloqueadores no selectivos.",
                    "En seguida integraremos el espectro de ACLF, los criterios de SHR-LRA y las precauciones respiratorias al usar albúmina con terlipresina.",
                    "Cerraremos con criterios oportunos de trasplante dual, soporte extracorpóreo con propósito claro e integración temprana de cuidados paliativos.",
                ],
                "cierre": "Dominar la hemodinámica de acoplamiento interorgánico te permite descongestar sin miedo al número aislado, distinguir síndromes pulmonares opuestos en cirrosis y decidir con sabiduría entre trasplante y paliación.",
            },
            "tarjetas": [
                card("En la clasificación de Ronco, ¿qué diferencia al SCR tipo 1 del tipo 3 y del tipo 5?", "Tipo 1: falla cardiaca aguda induce LRA. Tipo 3: LRA aguda induce disfunción cardiaca aguda. Tipo 5: enfermedad sistémica simultánea (ej. sepsis, amiloidosis) daña corazón y riñón."),
                card("¿Qué variable hemodinámica predice mejor el empeoramiento renal en la insuficiencia cardiaca aguda descompensada?", "La congestión venosa renal (PVC elevada), que reduce el gradiente de perfusión arteriovenoso renal dentro de una cápsula rígida."),
                card("¿Qué metas tempranas de respuesta confirman buena eficacia de un bolo IV de diurético de asa en IC aguda?", "Sodio urinario puntual (UNa) a las 2 horas >50–70 mEq/L y gasto urinario >100–150 mL/hora."),
                card("¿Qué hallazgo demostró el ensayo clínico ADVOR en insuficiencia cardiaca aguda congestiva?", "Que añadir acetazolamida IV (500 mg/día) al diurético de asa mejora significativamente la tasa de descongestión exitosa mediante bloqueo tubular proximal."),
                card("¿Qué es el pseudo-empeoramiento renal (WRF permisivo) durante la descongestión de IC?", "Elevación modesta de creatinina (0.3–0.5 mg/dL) por hemoconcentración durante descongestión clínica efectiva; no se asocia con daño tubular real ni obliga a suspender GDMT."),
                card("¿Cuál es la tríada diagnóstica obligatoria del síndrome hepatopulmonar (SHP)?", "1) Hepatopatía crónica/hipertensión portal; 2) Gradiente A-a ≥15 mmHg (≥20 en >64 años); 3) Dilataciones vasculares intrapulmonares demostradas (eco burbujas tardío o MAA-Tc99m)."),
                card("En el ecocardiograma con contraste salino agitado, ¿cómo distingues SHP de un foramen oval permeable?", "En SHP las microburbujas aparecen en cavidades izquierdas tardíamente (3–6 ciclos cardiacos); en cortocircuito intracardiaco cruzan inmediatamente (1–2 ciclos)."),
                card("¿Qué es la platipnea-ortodeoxia característica del síndrome hepatopulmonar?", "Aumento de la disnea (platipnea) y descenso de PaO2 >=4 mmHg o SpO2 >=5 % (ortodeoxia) al pasar del decúbito a la bipedestación por shunt en las bases pulmonares."),
                card("¿Cuáles son los criterios hemodinámicos por cateterismo derecho para hipertensión portopulmonar (PoPH) según ESC/ERS 2022?", "Hipertensión portal más mPAP >20 mmHg, PCP ≤15 mmHg y RVP >2 unidades Wood."),
                card("¿Por qué están contraindicados los betabloqueadores no selectivos en PoPH moderada a grave?", "Porque deprimen la respuesta cronotrópica e inotrópica del ventrículo derecho claudicante, precipitando síncope, bajo gasto y muerte súbita; se prefiere ligadura endoscópica."),
                card("¿Qué complicación grave debe vigilarse al usar terlipresina más albúmina en SHR-LRA (estudio CONFIRM)?", "Edema pulmonar agudo e insuficiencia respiratoria, especialmente en pacientes con hipoxemia basal, sobrecarga hídrica o ACLF grado 3."),
                card("¿Qué umbral de PaO2 en el síndrome hepatopulmonar suele justificar puntos de excepción MELD para trasplante hepático?", "PaO2 <60 mmHg en aire ambiente (SHP grave/muy grave), al ser el trasplante hepático el único tratamiento curativo del síndrome."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 69 años con IC aguda descompensada (VExUS grado 3) recibe 60 mg IV de furosemida. A las 2 h tiene UNa de 28 mEq/L y gasto urinario de 65 mL/h; persiste con ortopnea e ingurgitación yugular. ¿Cuál es la conducta inmediata más apropiada?",
                    [
                        "Reducir la furosemida a 20 mg VO para proteger el riñón",
                        "Duplicar la dosis a 120 mg IV y considerar bloqueo secuencial (acetazolamida IV o tiazida) monitorizando electrolitos",
                        "Suspender todo diurético e iniciar infusión de solución salina 0.9 %",
                        "Indicar hemodiálisis de emergencia sin escalar previamente diuréticos",
                    ],
                    1,
                    "UNa <50–70 mEq/L y uresis <100 mL/h indican resistencia diurética temprana; debe duplicarse la dosis IV y añadirse bloqueo secuencial.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en el ecocardiograma con solución salina agitada confirma dilatación vascular intrapulmonar compatible con síndrome hepatopulmonar?",
                    [
                        "Opacificación únicamente de la aurícula y ventrículo derechos",
                        "Aparición inmediata de burbujas en aurícula izquierda en el primer ciclo cardiaco",
                        "Aparición tardía de microburbujas en cavidades izquierdas entre el 3.° y 6.° ciclo cardiaco",
                        "Ausencia total de burbujas tras maniobra de Valsalva",
                    ],
                    2,
                    "El cruce tardío (≥3–6 ciclos) refleja paso por lecho capilar pulmonar dilatado; el paso precoz apunta a cortocircuito intracardiaco.",
                ),
                preg(
                    "Un varón con cirrosis e hipertensión portal presenta mPAP 34 mmHg, PCP 12 mmHg y RVP 4.5 UW en el cateterismo derecho. Toma propranolol 60 mg/día por várices esofágicas grandes. ¿Cuál es el ajuste terapéutico prioritario?",
                    [
                        "Duplicar el propranolol para bajar la presión pulmonar",
                        "Añadir diltiazem a dosis máximas aunque no tenga prueba de vasorreactividad",
                        "Realizar derivación portosistémica intrahepática (TIPS) inmediata aunque empeore la precarga derecha",
                        "Suspender el betabloqueador no selectivo, migrar a ligadura endoscópica variceal e iniciar terapia específica de PAH como puente evaluable a trasplante",
                    ],
                    3,
                    "Los betabloqueadores no selectivos comprometen la compensación del VD en PoPH y elevan mortalidad; la ligadura sustituye la profilaxis variceal.",
                ),
                preg(
                    "Durante la descongestión de una paciente con SCR tipo 1 y creatinina basal de 1.2 mg/dL, la creatinina sube a 1.5 mg/dL al día 3, pero ya perdió 5 kg, desapareció la ortopnea y disminuyó 45 % el NT-proBNP. ¿Cómo interpretas este cambio?",
                    [
                        "Pseudo-empeoramiento renal permisivo asociado a hemoconcentración y descongestión exitosa",
                        "Necrosis tubular irreversible que exige hemodiálisis inmediata",
                        "Choque cardiogénico terminal oculto",
                        "Falla hepática aguda sobre crónica",
                    ],
                    0,
                    "Un alza modesta de Cr acompañada de descongestión clínica efectiva y caída de NT-proBNP representa WRF permisivo de buen pronóstico.",
                ),
                preg(
                    "Según las guías ESC/ERS 2022, ¿qué combinación de valores en cateterismo derecho define hipertensión arterial pulmonar precapilar (como la PoPH)?",
                    [
                        "mPAP ≥25 mmHg, PCP >18 mmHg y RVP <1 UW",
                        "mPAP >20 mmHg, PCP ≤15 mmHg y RVP >2 UW",
                        "mPAP >35 mmHg y PCP >20 mmHg únicamente",
                        "PSAP ecocardiográfica >35 mmHg sin necesidad de cateterismo",
                    ],
                    1,
                    "La definición ESC/ERS 2022 redujo los umbrales a mPAP >20 mmHg y RVP >2 UW manteniendo PCP ≤15 mmHg para HAP precapilar.",
                ),
                preg(
                    "En un paciente cirrótico con ascitis tensa que cumple criterios de SHR-LRA y presenta SpO2 de 89 % con infiltrados intersticiales bilaterales y ACLF grado 3, ¿qué riesgo específico debes vigilar antes y durante terlipresina más albúmina?",
                    [
                        "Hipercalcemia maligna aguda",
                        "Rabdomiólisis fulminante",
                        "Edema pulmonar agudo e insuficiencia respiratoria por aumento de poscarga y volumen",
                        "Hipoglucemia refractaria por hiperinsulinismo",
                    ],
                    2,
                    "El ensayo CONFIRM evidenció mayor riesgo de falla respiratoria por edema pulmonar con terlipresina + albúmina en hipoxemia o ACLF grado 3.",
                ),
                preg(
                    "Un paciente con ICFEr, ERC estadio 3b y FEVI 28 % desarrolla K+ de 5.6 mEq/L con sacubitrilo-valsartán y espironolactona, sin cambios ECG. ¿Cuál es la estrategia óptima para no perder beneficio de supervivencia?",
                    [
                        "Suspender permanentemente todos los inhibidores del SRAA y antagonistas mineralocorticoides",
                        "Indicar infusión de gluconato de calcio tres veces al día en domicilio",
                        "Agregar ibuprofeno para mejorar la excreción renal de potasio",
                        "Controlar la dieta y añadir un quelante moderno de potasio (SZC o patirómer) manteniendo el bloqueo neurohormonal con monitoreo",
                    ],
                    3,
                    "Los quelantes modernos (SZC/patirómer) permiten sostener terapias modificadoras de mortalidad en ICFEr y ERC sin hiperkalemia sostenida.",
                ),
                preg(
                    "¿Cuál es el único tratamiento definitivo demostrado capaz de revertir el síndrome hepatopulmonar moderado-grave?",
                    [
                        "Trasplante hepático ortotópico (elegible a excepción MELD cuando PaO2 <60 mmHg)",
                        "Betabloqueadores no selectivos en dosis altas",
                        "Corticoides sistémicos prolongados",
                        "Anticoagulación plena indefinida con warfarina",
                    ],
                    0,
                    "Ningún fármaco revierte de manera consistente el SHP; el trasplante hepático resuelve la vasodilatación intrapulmonar y la hipoxemia.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R4: descongestión cardiorrenal y disnea hipoxémica en cirrosis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 59 años con cirrosis alcohólica (Child B), várices esofágicas en manejo con propranolol y disnea progresiva. Refiere que empeora al sentarse y mejora al acostarse. En decúbito su SpO2 es 93 % (PaO2 68 mmHg) y de pie cae a 85 % (PaO2 53 mmHg). Radiografía sin derrame pleural ni infiltrados. ¿Cuál es tu sospecha diagnóstica inicial y estudio confirmatorio clave?",
                        "opciones": [
                            {"t": "Hidrotórax hepático masivo; realizar toracocentesis bilateral a ciegas", "ok": False, "ir": "n1", "fb": "La radiografía descartó derrame significativo; puncionar a ciegas es peligroso e injustificado."},
                            {"t": "Síndrome hepatopulmonar (platipnea-ortodeoxia con PaO2 <60 mmHg grave); confirmar con ecocardiograma transtorácico con contraste salino agitado (burbujas tardías) y calcular gradiente A-a", "ok": True, "ir": "n2", "fb": "Reconocimiento clínico preciso de SHP grave, el cual cambia por completo la prioridad hacia trasplante hepático."},
                            {"t": "Asma ocupacional tardía; iniciar esteroide inhalado y alta", "ok": False, "ir": "n1", "fb": "Inaceptable ante hipoxemia posicional severa en un paciente cirrótico."},
                        ],
                    },
                    "n2": {
                        "texto": "El eco con burbujas muestra opacificación tardía de aurícula y ventrículo izquierdos en el 4.° ciclo cardiaco, sin dilatación de VD ni PSAP elevada (26 mmHg), descartando PoPH y cortocircuito intracardiaco. La PaO2 en aire ambiente sentado es 53 mmHg. ¿Cuál es tu conducta definitiva?",
                        "opciones": [
                            {"t": "Prescribir sildenafil como cura definitiva del SHP y no evaluar trasplante", "ok": False, "ir": "n2", "fb": "Los vasodilatadores pulmonares no curan el SHP y pueden incluso empeorar el shunt V/Q en áreas dilatadas."},
                            {"t": "Indicar oxígeno suplementario domiciliario y derivar con prioridad a equipo de trasplante hepático para valoración de excepción MELD (PaO2 <60 mmHg)", "ok": True, "ir": "n3", "fb": "Manejo basado en evidencia: el trasplante hepático es la única terapia definitiva capaz de revertir el SHP grave."},
                            {"t": "Realizar pleurodesis química bilateral", "ok": False, "ir": "n2", "fb": "Sin hidrotórax no tiene indicación alguna y añade morbilidad."},
                        ],
                    },
                    "n3": {
                        "texto": "Paralelamente, en la cama vecina evalúas un paciente con ICFEr congestivo (VExUS 3) que recibió 40 mg IV de furosemida con UNa de 32 mEq/L a las 2 h y alza de Cr de 1.5 a 1.7 mg/dL. ¿Qué ordenas para ambos casos al cerrar tu turno?",
                        "opciones": [
                            {"t": "Suspender diuréticos en el paciente cardiaco por el alza de 0.2 mg/dL de Cr y dar de alta al paciente cirrótico sin oxígeno", "ok": False, "ir": "n3", "fb": "Doble error crítico que perpetúa congestión cardiorrenal e hipoxemia grave."},
                            {"t": "Duplicar furosemida a 80 mg IV + valorar acetazolamida IV en el SCR monitorizando UNa/electrolitos (sin abandonar GDMT por WRF leve), y mantener O2 + protocolo de trasplante en el SHP grave", "ok": True, "ir": "fin", "fb": "Integración sobresaliente de fisiología cardiorrenal y hepatopulmonar."},
                            {"t": "Iniciar terlipresina empírica en el paciente con ICFEr", "ok": False, "ir": "n3", "fb": "Terlipresina elevaría dramáticamente la poscarga cardiaca y precipitaría edema pulmonar fulminante."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Resolución multisistémica ejemplar. Distinguiste con precisión SHP de PoPH, aseguraste ruta prioritaria de trasplante y optimizaste la descongestión cardiorrenal guiada por natriuresis.",
                    },
                },
            },
            "guias": [
                {"nombre": "AHA Scientific Statement — Cardiorenal Syndrome (Rangaswami J et al., Circulation)", "anio": 2019, "url": "https://doi.org/10.1161/CIR.0000000000000664"},
                {"nombre": "ESC/ERS 2022 Guidelines for the Diagnosis and Treatment of Pulmonary Hypertension", "anio": 2022, "url": "https://doi.org/10.1093/eurheartj/ehac237"},
                {"nombre": "ILTS Practice Guidelines — Hepatopulmonary Syndrome & Portopulmonary Hypertension (Krowka et al.)", "anio": 2016, "url": "https://doi.org/10.1097/TP.0000000000001229"},
                {"nombre": "EASL Clinical Practice Guidelines for Decompensated Cirrhosis", "anio": 2018, "url": "https://doi.org/10.1016/j.jhep.2018.03.024"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 5: Medicina de transición (del adolescente al adulto)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r4-b1-medicina-transicion-adolescente-adulto",
            "numero": 5,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Medicina de transición (del adolescente al adulto)",
            "subtitulo": "Seguimiento estructurado de cardiopatías congénitas, fibrosis quística, enfermedades metabólicas hereditarias y patologías reumatológicas juveniles",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Got Transition Six Core Elements 3.0, cardiopatías congénitas del adulto (Fallot/Fontan/Eisenmenger), fibrosis quística/ETI, EIM y reumatología juvenil",
            "preguntaInicial": "Un joven de 19 años con circulación de Fontan y una mujer de 20 años con artritis idiopática juvenil bajo metotrexato acuden por primera vez a tu consulta de Medicina Interna tras dos años sin seguimiento pediátrico: ¿cómo evitas el abandono clínico, detectas secuelas ocultas propias de la edad adulta y proteges su autonomía y salud reproductiva?",
            "resumen": {
                "intro": "Gracias a la cirugía pediátrica, los antibióticos modernos, la terapia enzimática y los fármacos biológicos o moduladores genéticos, más de 90 % de los niños con enfermedades crónicas graves alcanzan hoy la edad adulta. El internista moderno recibe entonces pacientes con fisiologías únicas —como circulación univentricular de Fontan, fibrosis quística tratada con moduladores CFTR o errores innatos del metabolismo— a menudo durante la ventana de mayor vulnerabilidad psicosocial. Esta lección brinda un marco operativo riguroso para ejecutar una transición segura, prevenir descompensaciones tardías letales y acompañar el desarrollo hacia la autogestión adulta.",
                "secciones": [
                    {
                        "titulo": "Arquitectura de la transición: Got Transition Six Core Elements 3.0",
                        "rotulos": [
                            "Transición vs transferencia",
                            "Six Core Elements 3.0",
                            "Ventana de abandono",
                            "Preparación y resumen",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-transicion-adulto",
                            "Marco integral de medicina de transición: Six Core Elements 3.0, patologías de alto riesgo y dimensiones legales.",
                        ),
                        "puntos": [
                            "Existe una diferencia crucial entre transferencia (el acto administrativo puntual de cambiar de expediente o médico) y transición (el proceso gradual, planificado y educativo que prepara al adolescente para asumir el cuidado autónomo de su salud en el sistema adulto). La transición ideal inicia entre los doce y catorce años en pediatría y se consolida entre los dieciocho y veinticinco años bajo seguimiento coordinado en Medicina Interna.",
                            "El estándar internacional Got Transition Six Core Elements 3.0 estructura seis pasos secuenciales: política escrita de transición, registro y seguimiento activo de jóvenes en proceso, evaluación periódica de preparación mediante escalas como TRAQ, planificación individualizada incluyendo metas y emergencias, transferencia efectiva con resumen médico portable y confirmación de que el paciente acudió realmente a sus citas en adultos.",
                            "Entre los dieciocho y veintiún años ocurre el pico máximo de pérdida de seguimiento (hasta 40–60 % en diversas cohortes de cardiopatía congénita o reumatología). Esta brecha se traduce directamente en brotes de nefritis lúpica, crisis metabólicas hiperamoniémicas, abandono de inmunosupresores o anticoagulantes y aumento significativo de hospitalizaciones de urgencia, daño orgánico acumulado y mortalidad temprana prevenible.",
                            "Para el internista receptor, la reunión conjunta con el equipo pediátrico (o teleconferencia estructurada) y un resumen clínico de una página —diagnóstico anatómico o genético exacto, cirugías previas, plan escrito de crisis agudas, alergias, esquema de vacunas y fármacos de alto costo— eliminan vacíos de información peligrosos desde la primera consulta y consolidan confianza terapéutica en el paciente y su familia.",
                        ],
                    },
                    {
                        "titulo": "Cardiopatías congénitas del adulto (ACHD): Fallot, Fontan y Eisenmenger",
                        "rotulos": [
                            "Clasificación AHA/ACC AP",
                            "Tetralogía de Fallot",
                            "Circulación de Fontan",
                            "Eisenmenger y embarazo",
                        ],
                        "puntos": [
                            "Las guías AHA/ACC 2018 para cardiopatías congénitas del adulto sustituyen la evaluación puramente anatómica por una clasificación combinada Anatómico-Fisiológica (AP): clases anatómicas I (simple), II (moderada) y III (gran complejidad) cruzadas con estadios fisiológicos A a D según arritmias, cianosis, capacidad funcional e insuficiencia cardiaca. El estadio fisiológico dirige la frecuencia de seguimiento y la referencia a centros ACHD.",
                            "En la Tetralogía de Fallot reparada, la supervivencia suele ser excelente pero persisten secuelas tardías graves: insuficiencia pulmonar crónica que dilata progresivamente el ventrículo derecho (indicando reemplazo valvular antes de remodelado irreversible), arritmias ventriculares malignas y riesgo de muerte súbita asociado particularmente a QRS ≥180 ms, disfunción ventricular o cicatrices de ventriculotomía.",
                            "La circulación de Fontan carece de bomba subpulmonar y depende de presión venosa sistémica elevada y baja resistencia pulmonar para perfundir los pulmones. Esta fisiología genera complicaciones multisistémicas únicas en el adulto: hepatopatía asociada a Fontan (FALD, con riesgo de cirrosis y hepatocarcinoma que exige cribado periódico), enteropatía perdedora de proteínas (hipoalbuminemia, ascitis y linfopenia), arritmias auriculares y tromboembolismo crónico.",
                            "En el síndrome de Eisenmenger (hipertensión arterial pulmonar con inversión de cortocircuito), la eritrocitosis secundaria es adaptativa: la flebotomía rutinaria está contraindicada porque depleta hierro y aumenta el riesgo de evento vascular cerebral. Asimismo, el embarazo conlleva altísima mortalidad materna (clase mWHO IV), exigiendo consejería preconcepcional y anticoncepción segura (sin estrógenos por riesgo trombótico).",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 22 años con antecedente de reparación de Fontan acude por edema progresivo, ascitis, albúmina de 2.1 g/dL, linfocitos totales de 450/µL y diarrea crónica sin proteinuria. ¿Qué complicación propia del Fontan sospechas y qué otros órganos debes tamizar?",
                            "respuesta": "Sospecha de enteropatía perdedora de proteínas (PLE) confirmada con alfa-1 antitripsina fecal elevada. Además debes evaluar hemodinámica del circuito de Fontan (descartar obstrucción/trombosis o arritmia), tamizar hepatopatía asociada a Fontan (FALD: elastografía/imagen hepática y AFP para hepatocarcinoma) y función renal/cardiopulmonar en centro ACHD.",
                        },
                    },
                    {
                        "titulo": "Fibrosis quística (FQ) en el adulto y era de moduladores CFTR",
                        "rotulos": [
                            "Impacto de moduladores ETI",
                            "Vigilancia hepática y CYP3A4",
                            "Microbiología y CFRD",
                            "Hueso, páncreas y fertilidad",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-transicion-adulto",
                            "Vigilancia multisistémica del adulto joven en transición: cardiopatías congénitas, fibrosis quística, EIM y enfermedades reumatológicas.",
                        ),
                        "puntos": [
                            "La terapia moduladora triple de alta eficacia elexacaftor-tezacaftor-ivacaftor (ETI) ha revolucionado la fibrosis quística del adulto elegible (mutaciones como F508del), aumentando drásticamente el VEF1, reduciendo exacerbaciones y desplazando la expectativa vital hacia la mediana edad. Sin embargo, el internista debe continuar vigilando comorbilidades metabólicas, cardiovasculares y riesgo neoplásico gastrointestinal emergentes con el envejecimiento.",
                            "Los moduladores CFTR son metabolizados extensamente por CYP3A4: inhibidores potentes (claritromicina, azoles sistémicos como voriconazol o posaconazol, jugo de toronja) obligan a reducir la dosis de ETI, mientras inductores fuertes (rifampicina, carbamazepina) la anulan. Además exigen vigilancia trimestral inicial de transaminasas y bilirrubinas por posible hepatotoxicidad, así como revisión oftalmológica de cataratas en jóvenes.",
                            "Las exacerbaciones pulmonares continúan guiadas por colonización crónica específica —Pseudomonas aeruginosa, Staphylococcus aureus resistente, complejo Burkholderia cepacia o micobacterias no tuberculosas— requiriendo cultivos seriados y esquemas antibióticos dirigidos sin retraso. En el eje metabólico, la diabetes relacionada con fibrosis quística (CFRD) se tamiza anualmente con curva de tolerancia oral a la glucosa (PTOG) —la HbA1c aislada carece de sensibilidad— y su base terapéutica es la insulina.",
                            "A nivel extrapulmonar deben controlarse insuficiencia pancreática exocrina (reemplazo enzimático con cada alimento y vitaminas liposolubles A, D, E y K), enfermedad ósea de FQ (densitometría periódica), cirrosis biliar focal y salud reproductiva: casi todos los varones presentan infertilidad obstructiva por ausencia congénita bilateral de conductos deferentes, mientras que las mujeres recuperan fertilidad rápidamente con ETI y requieren asesoría anticonceptiva.",
                        ],
                    },
                    {
                        "titulo": "Enfermedades metabólicas hereditarias (EIM) en el adulto",
                        "rotulos": [
                            "Crisis hiperamoniémica",
                            "Trastornos ciclo urea",
                            "Glucogenosis y PKU",
                            "Enfermedades lisosomales",
                        ],
                        "puntos": [
                            "Los errores innatos del metabolismo (EIM) ya no son exclusivos de pediatría: el internista puede recibir tanto pacientes en transición como presentaciones de inicio tardío desenmascaradas por infección grave, ayuno prolongado, cirugía mayor, esteroides o posparto. Un protocolo escrito de emergencia metabólica accesible en urgencias y en el teléfono del paciente salva tejido cerebral en cuestión de horas.",
                            "En trastornos del ciclo de la urea (como deficiencia tardía de ornitina transcarbamilasa), la encefalopatía hiperamoniémica se manifiesta inicialmente con náusea, ataxia, confusión o alcalosis respiratoria progresiva antes del coma. El manejo de urgencia (guías Häberle 2019) exige suspender proteínas de inmediato, aportar dextrosa IV alta (con insulina según necesidad) para frenar catabolismo, iniciar depuradores de amonio (benzoato y fenilbutirato de sodio más arginina) y hemodiálisis urgente si amonio elevado persistente (>150–200 µmol/L con deterioro neurológico) o en ascenso rápido.",
                            "En fenilcetonuria (PKU), mantener el control dietético evita disfunción ejecutiva en el adulto y resulta vital antes y durante el embarazo para prevenir el síndrome de fenilcetonuria materna (microcefalia, discapacidad intelectual y cardiopatías fetales graves). En glucogenosis tipo Ia, el adulto requiere vigilancia estrecha de adenomas hepáticos (riesgo de transformación maligna), hipertrigliceridemia severa, gota y enfermedad renal progresiva.",
                            "Las enfermedades de depósito lisosomal (Fabry, Gaucher, Pompe) exigen continuidad estricta en terapia de reemplazo enzimático o chaperonas farmacológicas y monitoreo multiorgánico adulto: miocardiopatía hipertrófica, evento vascular cerebral juvenil y ERC en Fabry; osteonecrosis y citopenias en Gaucher; e insuficiencia respiratoria nocturna por debilidad diafragmática en Pompe. Interrumpir el suministro durante la transición genera daño orgánico acumulado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 23 años con deficiencia conocida de ornitina transcarbamilasa (ciclo de la urea) acude a urgencias 48 horas tras colecistectomía con vómito, confusión fluctuante, hiperventilación (alcalosis respiratoria) y amonio arterial de 240 µmol/L en ascenso. ¿Cuál es la conducta inmediata?",
                            "respuesta": "Suspender de inmediato todo aporte proteico, infundir dextrosa IV al 10 % (+ lípidos/insulina para revertir catabolismo), administrar depuradores de nitrógeno (benzoato/fenilbutirato de sodio + arginina IV) y activar hemodiálisis urgente sin retraso para prevenir edema cerebral irreversible y hernia.",
                        },
                    },
                    {
                        "titulo": "Enfermedades reumatológicas de inicio juvenil en transición",
                        "rotulos": [
                            "AIJ y uveítis silenciosa",
                            "LES pediátrico acumulado",
                            "Autoinflamatorias y hueso",
                            "Teratogenicidad y vacunas",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b1-svg-transicion-adulto",
                            "Prioridades reumatológicas en la transición juvenil: control de uveítis/SAM, daño lúpico acumulado y seguridad reproductiva.",
                        ),
                        "puntos": [
                            "Los estándares EULAR/PReS destacan que la artritis idiopática juvenil (AIJ) no desaparece al cumplir dieciocho años: más de la mitad de los pacientes persisten con actividad clínica o requieren terapias biológicas continuas en la edad adulta. El internista debe diferenciar subtipos relevantes —oligoarticular ANA+ con riesgo sostenido de uveítis anterior asintomática que exige lámpara de hendidura periódica frente a AIJ sistémica propensa a síndrome de activación macrofágica potencialmente letal.",
                            "El lupus eritematoso sistémico de inicio pediátrico conlleva mayor carga acumulada de daño renal (nefritis lúpica proliferativa), afección neuropsiquiátrica grave y exposición prolongada a corticoides sistémicos comparado con el debut adulto. El tamizaje agresivo de riesgo cardiovascular precoz, nefroprotección sostenida, prevención de pérdida ósea y adherencia al micofenolato e hidroxicloroquina resultan decisivos durante la transición universitaria o laboral del paciente joven.",
                            "Las enfermedades autoinflamatorias hereditarias (como fiebre mediterránea familiar y síndromes periódicos asociados a criopirina) requieren sostener colchicina o inhibidores de IL-1 sin interrupciones para prevenir amiloidosis AA renal irreversible. En todo paciente reumatológico juvenil expuesto a glucocorticoides crónicos debe optimizarse calcio, vitamina D, ejercicio de impacto y densidad mineral ósea, además de actualizar esquemas de vacunación evitando vacunas vivas atenuadas bajo inmunosupresión intensa.",
                            "La transición coincide frecuentemente con el inicio de la vida sexual activa; por ello la consejería reproductiva debe ser explícita, periódica y libre de estigmas. Fármacos como metotrexato, micofenolato mofetilo, leflunomida y ciclofosfamida son fuertemente teratogénicos y exigen anticoncepción eficaz documentada, suspensión planificada con lavado cuando corresponde antes de concebir y migración hacia terapias compatibles (como hidroxicloroquina, azatioprina o anti-TNF seleccionados según guía vigente).",
                        ],
                    },
                    {
                        "titulo": "Neurodesarrollo, autonomía legal, salud mental y métricas de éxito",
                        "rotulos": [
                            "Maduración ejecutiva",
                            "Marco legal ≥18 años",
                            "Salud mental y estigma",
                            "Continuidad y métricas",
                        ],
                        "puntos": [
                            "Las neurociencias explican por qué muchos jóvenes aparentemente independientes fallan en el autocuidado complejo: las redes prefrontales encargadas de planificación a largo plazo, inhibición de impulsos, organización de citas y gestión de riesgo continúan madurando hasta alrededor de los veinticinco años. Estructurar recordatorios claros, citas flexibles y acompañamiento progresivo no es sobreprotección, sino ajuste clínico realista al neurodesarrollo cerebral del adulto joven.",
                            "En el plano jurídico en México, al cumplir dieciocho años la persona adquiere plena mayoría de edad, confidencialidad absoluta de su expediente clínico y facultad exclusiva de otorgar consentimiento informado (salvo discapacidad legalmente declarada con representación). Conviene iniciar consultas a solas de forma gradual desde la adolescencia tardía, negociando con respeto qué información desea compartir el paciente con sus padres como red de apoyo.",
                            "La ansiedad, depresión, fatiga crónica e imagen corporal alterada son altamente prevalentes en jóvenes con enfermedades crónicas complejas y reducen directamente la adherencia farmacológica. Integrar cribado sistemático de salud mental (PHQ-9/GAD-7), exploración respetuosa de consumo de alcohol o sustancias, consejería laboral y apoyo entre pares previene crisis silenciosas que suelen detonar hospitalizaciones evitables en la etapa universitaria.",
                            "Finalmente, el equipo de transición debe asegurar continuidad administrativa del seguro y del abasto de medicamentos de alto costo (moduladores CFTR, terapia enzimática, biológicos o depuradores de amonio), pues una sola interrupción burocrática de meses puede provocar daño orgánico irreversible. Indicadores objetivos de éxito incluyen asistencia confirmada a las dos primeras citas en adultos, cero brechas de surtido, estabilidad biomarcadora y satisfacción reportada del paciente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Mapa de vigilancia crítica en medicina de transición",
                    "columnas": ["Patología en transición", "Complicación tardía crítica", "Monitorización o acción esencial del internista"],
                    "filas": [
                        ["Fontan / Fallot reparados", "FALD, enteropatía perdedora de proteínas; QRS ≥180 ms", "Imagen hepática/AFP, albúmina/linfocitos, centro ACHD"],
                        ["Fibrosis quística (ETI)", "Interacción CYP3A4, hepatotoxicidad, CFRD", "Ajuste con azoles/macrólidos, PFH seriadas, PTOG anual"],
                        ["Ciclo de la urea (EIM)", "Encefalopatía hiperamoniémica aguda", "Sin proteína + dextrosa alta + depuradores + HD si >150–200 µmol/L"],
                        ["AIJ / LES juvenil", "Uveítis asintomática, SAM, nefritis y teratogenicidad", "Oftalmología, tamizaje renal/CV y anticoncepción con MTX/MMF"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar flebotomía rutinaria en eritrocitosis secundaria compensada del síndrome de Eisenmenger: provoca ferropenia y mayor riesgo de evento vascular cerebral.",
                    "Confiar en HbA1c aislada para descartar diabetes relacionada con fibrosis quística (CFRD) en lugar de realizar curva de tolerancia oral a la glucosa anual.",
                    "Retrasar hemodiálisis o mantener ingesta proteica en un adulto con trastorno del ciclo de la urea e hiperamonemia sintomática en ascenso.",
                    "Mantener metotrexato o micofenolato en una joven sexualmente activa sin consejería preconcepcional ni anticoncepción eficaz documentada.",
                ],
                "perlas": [
                    "La transición es un proceso educativo estructurado desde los 12–14 años; la transferencia sin preparación dispara el abandono entre los 18 y 21 años.",
                    "Got Transition Six Core Elements 3.0 exige confirmar que el joven realmente asistió a sus citas en Medicina Interna antes de cerrar el ciclo.",
                    "En pacientes con Fontan, toda ascitis con hipoalbuminemia y linfopenia obliga a descartar enteropatía perdedora de proteínas y hepatopatía asociada (FALD).",
                    "Los moduladores CFTR (ETI) tienen interacciones potentes con CYP3A4 y pueden restaurar rápidamente la fertilidad femenina, exigiendo consejería inmediata.",
                    "Ante vómito, confusión o alcalosis respiratoria inexplicables post-cirugía en un joven, solicita siempre amonio arterial urgente pensando en un EIM.",
                    "En enfermedades reumatológicas juveniles, la uveítis anterior puede ser silenciosa y el daño cardiovascular y óseo inicia décadas antes de lo habitual.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el primer bloque de Medicina Interna R4 con medicina de transición: cómo recibir, vigilar y empoderar a adolescentes y adultos jóvenes que llegan con enfermedades complejas tradicionalmente pediátricas.",
                "puentes": [
                    "Empezaremos diferenciando transferencia de transición estructurada bajo el modelo Got Transition Six Core Elements 3.0.",
                    "En seguida abordaremos cardiopatías congénitas del adulto: clasificación anatómico-fisiológica, Tetralogía de Fallot, Fontan y síndrome de Eisenmenger.",
                    "Revisaremos la transformación de la fibrosis quística con moduladores CFTR, sus interacciones CYP3A4, el tamizaje de CFRD y la fertilidad.",
                    "Después resolveremos urgencias metabólicas del adulto como la hiperamonemia en trastornos del ciclo de la urea, además de PKU, glucogenosis y lisosomales.",
                    "Analizaremos las enfermedades reumatológicas juveniles en transición, protegiendo ojos, riñón, hueso y seguridad reproductiva ante teratogénicos.",
                    "Concluiremos integrando neurodesarrollo prefrontal, confidencialidad legal desde los dieciocho años, salud mental y continuidad del abasto terapéutico.",
                ],
                "cierre": "Una transición bien ejecutada protege décadas de esfuerzo pediátrico, previene descompensaciones evitables y acompaña a cada joven a tomar las riendas de su propia salud adulta.",
            },
            "tarjetas": [
                card("¿Qué diferencia a la 'transición' de la 'transferencia' en el paso de pediatría a adultos?", "La transferencia es un evento administrativo puntual de cambio de servicio; la transición es un proceso planificado y progresivo de preparación para la autogestión (desde 12–14 hasta 21–25 años)."),
                card("¿Cuáles son los 6 pasos del marco Got Transition Six Core Elements 3.0?", "1) Política escrita; 2) Seguimiento y registro; 3) Evaluación de preparación (TRAQ); 4) Planeación conjunta; 5) Transferencia con resumen portable; 6) Confirmación de integración en adultos."),
                card("¿Qué dos complicaciones sistémicas tardías destacan en adultos con circulación de Fontan?", "Hepatopatía asociada a Fontan (FALD, riesgo de cirrosis/hepatocarcinoma) y enteropatía perdedora de proteínas (hipoalbuminemia, ascitis y linfopenia)."),
                card("En Tetralogía de Fallot reparada, ¿qué hallazgo electrocardiográfico se asocia clásicamente a alto riesgo de arritmia ventricular y muerte súbita?", "Prolongación marcada del QRS ≥180 ms (asociada a dilatación/disfunción del ventrículo derecho e insuficiencia pulmonar crónica)."),
                card("¿Por qué está contraindicada la flebotomía rutinaria en el síndrome de Eisenmenger?", "Porque la eritrocitosis es compensatoria; extraer sangre repetidamente induce ferropenia, microcitosis rígida y eleva el riesgo de evento vascular cerebral."),
                card("¿Por qué se requiere vigilancia hepática e interacciones CYP3A4 con el modulador triple CFTR (ETI)?", "Elexacaftor-tezacaftor-ivacaftor puede elevar transaminasas/bilirrubinas y se metaboliza por CYP3A4; inhibidores como azoles o claritromicina obligan a ajustar dosis."),
                card("¿Cuál es la prueba de tamizaje anual correcta para diabetes relacionada con fibrosis quística (CFRD)?", "Curva de tolerancia oral a la glucosa (PTOG); la HbA1c aislada carece de sensibilidad suficiente para tamizaje en fibrosis quística."),
                card("¿Qué medidas de urgencia inmediata exige una crisis hiperamoniémica en un trastorno del ciclo de la urea?", "Suspender proteínas, infundir dextrosa IV alta (+ insulina si precisa), iniciar depuradores (benzoato/fenilbutirato + arginina) y hemodiálisis si amonio elevado persistente (>150–200 µmol/L) o encefalopatía."),
                card("¿Qué complicación grave ocurre si una mujer adulta con fenilcetonuria no controla dieta antes y durante el embarazo?", "Síndrome de fenilcetonuria materna: microcefalia, discapacidad intelectual y cardiopatías congénitas en el feto."),
                card("¿Por qué un joven con AIJ oligoarticular ANA+ requiere seguimiento oftalmológico aunque no tenga ojo rojo?", "Por riesgo de uveítis anterior crónica asintomática que puede progresar silenciosamente a cataratas, glaucoma y ceguera irreversible."),
                card("¿Qué fármacos reumatológicos de transición son teratogénicos y exigen anticoncepción segura antes de migrar terapia?", "Metotrexato, micofenolato mofetilo, leflunomida y ciclofosfamida; deben sustituirse oportunamente antes de buscar embarazo."),
                card("¿En qué etapa del neurodesarrollo culmina la maduración prefrontal de funciones ejecutivas en el adulto joven?", "Alrededor de los 25 años; explica la necesidad de transiciones graduadas, recordatorios y soporte sin sobreprotección."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 21 años con reparación de Fontan presenta ascitis, edema, albúmina de 1.9 g/dL, linfocitos de 380/µL y examen de orina sin proteinuria. ¿Qué diagnóstico debes confirmar prioritariamente?",
                    [
                        "Síndrome nefrótico membranoso idiopático",
                        "Enteropatía perdedora de proteínas (confirmada con alfa-1 antitripsina fecal) asociada a circulación de Fontan",
                        "Tuberculosis intestinal aislada sin evaluación cardiaca",
                        "Insuficiencia hepática fulminante por acetaminofén",
                    ],
                    1,
                    "La tríada ascitis + hipoalbuminemia + linfopenia sin proteinuria en Fontan apunta a enteropatía perdedora de proteínas y obliga a revisar hemodinámica del circuito.",
                ),
                preg(
                    "Una mujer de 24 años con síndrome de Eisenmenger y hematocrito de 64 % acude asintomática para revisión rutinaria. ¿Cuál es la conducta correcta respecto a su eritrocitosis y anticoncepción?",
                    [
                        "Realizar flebotomía semanal profiláctica e indicar anticonceptivos con estrógenos",
                        "Indicar embarazo supervisado en primer nivel sin consejería",
                        "Evitar flebotomía rutinaria (solo en hiperviscosidad sintomática tras descartar deshidratación) y ofrecer anticoncepción segura libre de estrógenos",
                        "Suspender todo seguimiento cardiológico por estar estable",
                    ],
                    2,
                    "La flebotomía rutinaria induce ferropenia y EVC; el embarazo conlleva mortalidad extrema (mWHO IV) y los estrógenos aumentan el riesgo trombótico.",
                ),
                preg(
                    "Un adulto con fibrosis quística en tratamiento con elexacaftor-tezacaftor-ivacaftor (ETI) requiere tratamiento antifúngico prolongado con voriconazol (inhibidor potente de CYP3A4). ¿Qué consideración farmacológica es obligatoria?",
                    [
                        "Duplicar la dosis de ETI porque voriconazol acelera su depuración",
                        "Mantener ambas dosis estándar sin vigilancia hepática",
                        "Suspender permanentemente las enzimas pancreáticas",
                        "Ajustar/reducir la dosis de ETI por inhibición potente de CYP3A4 y vigilar estrechamente transaminasas y bilirrubinas",
                    ],
                    3,
                    "Los inhibidores potentes de CYP3A4 elevan sustancialmente las concentraciones de ETI, obligando a reducir la dosis según ficha técnica y monitorizar PFH.",
                ),
                preg(
                    "¿Cuál es la estrategia de tamizaje estándar anual recomendada para detectar diabetes relacionada con fibrosis quística (CFRD) a partir de los 10 años?",
                    [
                        "Curva de tolerancia oral a la glucosa (PTOG) anual",
                        "Hemoglobina glucosilada (HbA1c) aislada cada 3 años",
                        "Tira reactiva de glucosa en orina matutina",
                        "Péptido C en ayuno únicamente cuando haya pérdida de peso",
                    ],
                    0,
                    "La HbA1c subestima frecuentemente la CFRD; la PTOG anual es la prueba estándar de tamizaje.",
                ),
                preg(
                    "Un varón de 20 años con trastorno del ciclo de la urea conocido presenta vómito, desorientación y amonio arterial de 215 µmol/L tras un cuadro infeccioso febril. ¿Qué intervención está prioritariamente indicada además de suspender proteína y aportar dextrosa IV alta?",
                    [
                        "Iniciar dieta hiperproteica para estimular cicatrización",
                        "Administrar depuradores de nitrógeno IV (benzoato/fenilbutirato + arginina) y coordinar hemodiálisis urgente ante hiperamonemia grave sintomática",
                        "Administrar benzodiacepinas sedantes para controlar la agitación y esperar 48 h",
                        "Tratar solo con antiemético oral y observar en casa",
                    ],
                    1,
                    "La hiperamonemia sintomática >150–200 µmol/L amenaza con edema cerebral irreversible; exige detoxificación farmacológica y extracorpórea urgente.",
                ),
                preg(
                    "Una joven de 19 años con lupus eritematoso sistémico pediátrico bajo micofenolato mofetilo e hidroxicloroquina desea iniciar vida sexual y pregunta sobre embarazo a mediano plazo. ¿Cuál es la orientación adecuada?",
                    [
                        "Continuar micofenolato durante todo el primer trimestre porque es seguro",
                        "Suspender hidroxicloroquina inmediatamente y conservar micofenolato",
                        "Asegurar anticoncepción eficaz ahora, mantener hidroxicloroquina y planificar cambio de micofenolato a alternativa compatible meses antes de concebir",
                        "Prohibir definitivamente cualquier posibilidad de maternidad futura",
                    ],
                    2,
                    "El micofenolato es altamente teratogénico y debe suspenderse/cambiarse con antelación; la hidroxicloroquina protege contra recaídas lúpicas durante el embarazo.",
                ),
                preg(
                    "¿Qué paso final diferencia a un programa sólido basado en Got Transition Six Core Elements 3.0 de una simple entrega de nota de referencia?",
                    [
                        "Entregar la receta sin fecha de cita",
                        "Dar de alta al paciente de pediatría apenas cumpla 18 años sin verificar asistencia",
                        "Prohibir el acceso del paciente al resumen de su propio expediente",
                        "Confirmar activamente que el joven completó su transición e ingresó al seguimiento en Medicina Interna (feedback entre equipos)",
                    ],
                    3,
                    "El sexto elemento exige confirmar la asistencia real en adultos y cerrar el ciclo comunicativo con pediatría para evitar pérdidas de seguimiento.",
                ),
                preg(
                    "Un paciente de 18 años con artritis idiopática juvenil acude acompañado de su madre; el joven se muestra lúcido y competente y solicita hablar unos minutos a solas sobre consumo de alcohol y sexualidad. Desde el marco legal y ético en México, ¿cómo procedes?",
                    [
                        "Respetar la confidencialidad del adulto de 18 años concediendo el espacio a solas y promoviendo comunicación saludable con su red familiar",
                        "Negar el espacio a solas y obligar a que la madre conteste todas las preguntas",
                        "Revelar toda la conversación confidencial a la madre sin consentimiento",
                        "Cancelar la consulta hasta que acuda con un abogado",
                    ],
                    0,
                    "Al cumplir 18 años adquiere plena autonomía legal y derecho a confidencialidad; acompañar gradualmente esta transición fortalece la adherencia real.",
                ),
            ],
            "caso": {
                "titulo": "Transición R4: evitando el abismo entre pediatría y Medicina Interna",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes por primera vez a un joven de 19 años con antecedentes de deficiencia de ornitina transcarbamilasa (ciclo de la urea) y abandono de seguimiento desde los 17 años. Acude a urgencias tras 3 días de gastroenteritis viral con somnolencia, habla incoherente y alcalosis respiratoria leve. Amonio arterial: 230 µmol/L. ¿Cuál es tu acción inmediata en los primeros minutos?",
                        "opciones": [
                            {"t": "Aplicar protocolo de urgencia metabólica: suspender proteínas, iniciar dextrosa IV al 10 % (frenar catabolismo), depuradores de nitrógeno IV (benzoato/fenilbutirato + arginina) y activar hemodiálisis urgente", "ok": True, "ir": "n2", "fb": "Excelente respuesta ante crisis metabólica del adulto: evitas edema cerebral y secuela neurológica irreversible."},
                            {"t": "Iniciar hidratación oral con caldos de pollo ricos en proteína y observar 24 horas", "ok": False, "ir": "n1", "fb": "Fatal: aportar proteína dispara la producción de amonio en plena crisis catabólica."},
                            {"t": "Atribuir la somnolencia únicamente a deshidratación leve y dar egreso con ondansetrón", "ok": False, "ir": "n1", "fb": "Un amonio de 230 µmol/L con encefalopatía es una urgencia neurológica potencialmente mortal."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras la hemodiálisis y el manejo metabólico, el amonio desciende a 42 µmol/L y el paciente recupera su estado alerta basal. Al revisar la historia descubres que dejó de acudir a pediatría porque 'le daba pena ir con niños pequeños' y nunca recibió un resumen médico ni plan escrito. ¿Qué implementas antes del egreso?",
                        "opciones": [
                            {"t": "Decirle que vuelva solo si vuelve a entrar en coma", "ok": False, "ir": "n2", "fb": "Repite la brecha de abandono típica de los 18–21 años."},
                            {"t": "Integrarlo a un programa estructurado tipo Six Core Elements 3.0: resumen médico portable de emergencia, receta asegurada de depuradores, cita confirmada en Medicina Interna/Nutrición metabólica y tamizaje de salud mental", "ok": True, "ir": "n3", "fb": "Intervención transformadora que cierra definitivamente la brecha de transición."},
                            {"t": "Exigir que su madre firme todos los consentimientos futuros aunque él es plenamente competente", "ok": False, "ir": "n2", "fb": "Vulneración de la autonomía y confidencialidad legal de un adulto de 19 años."},
                        ],
                    },
                    "n3": {
                        "texto": "En la misma clínica atiendes ese día a una joven de 20 años con AIJ oligoarticular ANA+ en remisión con metotrexato que desea planear un embarazo en el próximo año y lleva 3 años sin revisión oftalmológica. ¿Cuál es el cierre preventivo correcto?",
                        "opciones": [
                            {"t": "Suspender hoy todo medicamento y omitir revisión ocular porque el ojo no está rojo", "ok": False, "ir": "n3", "fb": "La uveítis en AIJ es típicamente asintomática y suspender sin transición arriesga recaída articular."},
                            {"t": "Solicitar solo biometría hemática y mantener metotrexato aunque busque embarazo", "ok": False, "ir": "n3", "fb": "Metotrexato es fuertemente teratogénico y requiere anticoncepción y planeación previa."},
                            {"t": "Asegurar revisión por oftalmología (lámpara de hendidura), reforzar anticoncepción eficaz ahora y planear migración segura de metotrexato antes de la concepción en coordinación con reumatología", "ok": True, "ir": "fin", "fb": "Transición integral impecable: previenes ceguera silenciosa y proteges la seguridad reproductiva."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominio completo de medicina de transición. Salvaste a un joven de una crisis hiperamoniémica letal, cerraste la brecha de abandono con Six Core Elements 3.0 y aseguraste vigilancia oftalmológica y reproductiva en AIJ.",
                    },
                },
            },
            "guias": [
                {"nombre": "Got Transition — Six Core Elements of Health Care Transition 3.0", "anio": 2020, "url": "https://www.gottransition.org/six-core-elements/"},
                {"nombre": "AHA/ACC 2018 Guideline for the Management of Adults With Congenital Heart Disease (Stout KK et al.)", "anio": 2018, "url": "https://doi.org/10.1161/CIR.0000000000000603"},
                {"nombre": "Häberle J et al. — Suggested Guidelines for Urea Cycle Disorders: First Revision (JIMD)", "anio": 2019, "url": "https://doi.org/10.1002/jimd.12100"},
                {"nombre": "EULAR/PReS Standards for Transitional Care of Young People with Juvenile-Onset Rheumatic Diseases", "anio": 2017, "url": "https://doi.org/10.1136/annrheumdis-2016-210112"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(1, build_lessons(), anio="R4")
