"""Generador de Medicina Interna R4 Bloque 6: Investigación Clínica Avanzada y Publicación Científica.
Produce apps/study/galeria/mi-r4-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r4-b6-svg-diseno-eca",
        "Diseños avanzados: ECA, cohortes y no inferioridad",
        "Estimandos ICH E9(R1) · Margen M1/M2 · ECA complejos · Emulación de ensayo · Sesgos",
        [
            ("ECA y Estimandos", "Preguntas causales precisas y eventos intercurrentes", "ICH E9(R1) exige definir población, tratamiento, variable, evento intercurrente y medida resumen; estrategias: política de tratamiento, compuesta o hipotética."),
            ("No Inferioridad", "Límite superior IC 95 % < margen delta preespecificado", "M1 refleja el efecto del comparador activo vs placebo; M2 preserva >=50 % de M1. Reportar ITT y por protocolo concordantes para evitar sesgo conservador."),
            ("Cohortes/TTE", "Cohortes multicéntricas y emulación de ensayo diana", "Alinear elegibilidad, asignación y tiempo cero (T0) con diseño de nuevos usuarios; evita sesgo de tiempo inmortal, usuarios prevalentes y garantía."),
            ("Sesgos Complejos", "Colisionadores, desgaste y causalidad inversa", "Nunca ajustar por un colisionador ni por mediadores en la vía causal; auditar con DAGs causales, RoB 2 en ensayos y ROBINS-I en observacionales."),
        ],
        nota="La validez interna precede al poder estadístico: un tamaño muestral masivo solo hace más precisas las estimaciones sesgadas.",
    )
    write_clinical_svg(
        "mi-r4-b6-svg-bioestadistica-avanzada",
        "Bioestadística avanzada para el internista investigador",
        "Regresión multivariable · Puntajes de propensión · Sensibilidad · Metaanálisis en red",
        [
            ("Regresión Avanzada", "No linealidad, colinealidad y sobreajuste", "Modelar variables continuas con splines cúbicos restringidos; vigilar VIF (<5), eventos por variable, regularización penalizada (LASSO/ridge) y bootstrap interno."),
            ("Propensity Score", "IPTW, emparejamiento y verificación de positividad", "Estima la probabilidad condicional de tratamiento; exigir soporte común y diferencias estandarizadas SMD <0.10 en todas las covariables basales ponderadas."),
            ("Sensibilidad", "E-value, tipping-point y controles negativos", "El E-value cuantifica la fuerza mínima de un confusor no medido para anular el RR observado; imputation múltiple + tipping-point audita datos MNAR."),
            ("NMA y CINeMA", "Transitividad, coherencia y jerarquías SUCRA", "Validar transitividad clínica e inconsistencia (node-splitting) antes de interpretar efectos indirectos; nunca confundir SUCRA alto con certeza alta."),
        ],
        nota="Ningún método sofisticado sustituye el diseño: los puntajes de propensión solo equilibran confusores medidos y el NMA exige transitividad.",
    )
    write_clinical_svg(
        "mi-r4-b6-svg-defensa-tesis",
        "Culminación metodológica y defensa de tesis R4",
        "Cierre de datos · Análisis final · Discusión crítica · Limitaciones · Defensa ante jurado",
        [
            ("Cierre y Auditoría", "Bloqueo de base, diccionario y reproducibilidad", "Congelar base de datos con control de versiones, script trazable (R/Stata/Python), diagrama de flujo completo y verificación de valores extremos antes de analizar."),
            ("Resultados Sobrios", "Tamaños de efecto, IC 95 % y ausencia de spin", "Presentar estimaciones puntuales e intervalos de confianza sobre p dicotómica; no reetiquetar desenlaces secundarios ni ocultar análisis post hoc."),
            ("Discusión Crítica", "Contraste, mecanismos y dirección del sesgo", "Explicar el grado y dirección probable de sesgos (hacia o lejos del nulo), imprecisión, generalizabilidad y coherencia con la evidencia previa sin sobreafirmar."),
            ("Jurado Académico", "Exposición ejecutiva y respuestas estructuradas", "Estructura 15–20 min centrada en pregunta, método, resultado primario y limitaciones; responder objeciones validando el punto, dando evidencia y alcance real."),
        ],
        nota="Un jurado riguroso valora más la honestidad intelectual sobre las limitaciones que conclusiones grandilocuentes sobre datos modestos.",
    )
    write_clinical_svg(
        "mi-r4-b6-svg-redaccion-consort",
        "Redacción científica, guías EQUATOR y proceso editorial",
        "CONSORT 2025 · STROBE · PRISMA 2020 · CARE · ICMJE · Respuesta a revisores y COPE",
        [
            ("Guías EQUATOR", "Listas de reporte obligatorias por diseño", "CONSORT 2025 (30 ítems, ciencia abierta) para ECA; STROBE (22 ítems) observacionales; PRISMA 2020 (27 ítems) revisiones; CARE (13 ítems) reportes de caso."),
            ("Revista y Envío", "Indexación, revistas depredadoras y preprints", "Verificar JCR/Scopus/PubMed, comité editorial, políticas de acceso abierto y costos APC; desconfiar de invitaciones urgentes, revisión exprés y falsos índices."),
            ("Revisión por Pares", "Carta punto por punto con tono colaborativo", "Responder cada comentario numerado con respuesta directa, evidencia metodológica, texto exacto modificado (página/línea) y control de cambios limpio."),
            ("Integridad ICMJE", "Autoría, COI, datos y prevención de fraude", "Cumplir los 4 criterios ICMJE de autoría; declarar conflictos y uso de IA; evitar publicación salami, duplicación y manipulación de imágenes (guías COPE)."),
        ],
        nota="Las guías de reporte no garantizan calidad metodológica, pero vuelven visibles los méritos y defectos del estudio para editores y lectores.",
    )
    write_clinical_svg(
        "mi-r4-b6-svg-traduccion-conocimiento",
        "Traducción del conocimiento e implementación clínica local",
        "GRADE-ADOLOPMENT · CFIR 2.0 · RE-AIM · Auditoría y retroalimentación · Equidad",
        [
            ("Adaptación Local", "Adoptar, adaptar o crear con GRADE-ADOLOPMENT", "Usa marcos EtD (evidencia a la decisión) integrando certeza, balance beneficio-daño, preferencias, costo-efectividad, equidad y factibilidad del hospital."),
            ("CFIR 2.0 y Barreras", "Diagnóstico multinivel antes de intervenir", "Evalúa 5 dominios: innovación, entorno externo, entorno interno, individuos y proceso; identifica cuellos de botella reales en abasto, flujo y capacitación."),
            ("RE-AIM y Cambio", "Alcance, eficacia, adopción e implementación", "Mide fidelidad y sostenibilidad con ciclos PDSA, recordatorios EHR y auditoría con retroalimentación; evita documentos pasivos sin champions locales."),
            ("Recursos Limitados", "MBE pragmática y listas esenciales OMS", "Prioriza intervenciones de alto impacto/bajo costo, diagnósticos esenciales, negociación en compras consolidadas y equidad para reducir brechas evitables."),
        ],
        nota="Una guía internacional impecable fracasa si no considera insumos, costos de bolsillo, flujo operativo y monitoreo local continuo.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b6-diseno-avanzado-investigacion",
            "numero": 1,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Diseño avanzado de investigación clínica",
            "subtitulo": "Ensayos clínicos aleatorizados complejos, cohortes multicéntricas, no inferioridad, estimandos ICH E9(R1) y sesgos metodológicos",
            "minutos": 22,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "ECA complejos, estimandos ICH E9(R1), márgenes M1/M2 de no inferioridad, emulación de ensayo diana y DAGs causales",
            "preguntaInicial": "Un ensayo abierto multicéntrico evalúa si un esquema corto de antibióticos es no inferior al estándar en bacteriemia por gramnegativos, con margen delta de 10 % y 18 % de cruces terapéuticos: ¿cómo juzgas si el estudio demuestra realmente no inferioridad y qué sesgos amenazan su validez?",
            "resumen": {
                "intro": "En el cuarto año de Medicina Interna dejas de ser un lector pasivo de conclusiones clínicas para convertirte en evaluador crítico y diseñador de evidencia rigurosa. Los ensayos clínicos modernos rara vez son experimentos paralelos simples: emplean marcos de estimandos, diseños por conglomerados, plataformas adaptativas o hipótesis de no inferioridad con márgenes sutiles capaces de invertir una decisión terapéutica. Paralelamente, las cohortes multicéntricas bien diseñadas complementan preguntas de seguridad y efectividad real cuando emulan explícitamente un ensayo diana y neutralizan sesgos estructurales como el tiempo inmortal o el ajuste por colisionadores.",
                "secciones": [
                    {
                        "titulo": "Arquitectura avanzada de ensayos clínicos aleatorizados y marco de estimandos",
                        "rotulos": [
                            "Estimandos ICH E9(R1)",
                            "Eventos intercurrentes",
                            "Aleatorización estratificada",
                            "Cegamiento y adjudicación",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-diseno-eca",
                            "Elementos esenciales de arquitectura causal en ECA modernos, estudios de no inferioridad y cohortes multicéntricas.",
                        ),
                        "puntos": [
                            "La adenda ICH E9(R1) transformó el diseño de ensayos clínicos al exigir definir con precisión el estimando antes de elegir pruebas estadísticas. Un estimando especifica cinco atributos: tratamiento de interés, población objetivo, variable de desenlace, medida resumen poblacional y manejo de eventos intercurrentes como abandono, rescate terapéutico o muerte no relacionada. Sin esta claridad conceptual, dos equipos podrían analizar los mismos datos y responder preguntas causales radicalmente distintas.",
                            "Frente a los eventos intercurrentes existen cinco estrategias analíticas formalizadas: política de tratamiento (equivalente a la intención de tratar pragmática), estrategia compuesta (incorporar el evento como falla), hipotética (estimar qué ocurriría si el evento no existiera), estrato principal (evaluar en subpoblaciones que no sufrirían el evento) y mientras esté en tratamiento. Elegir una estrategia inadecuada introduce interpretaciones clínicas artificiales y oculta la verdadera tolerabilidad terapéutica.",
                            "En ensayos multicéntricos con heterogeneidad basal relevante, la aleatorización en bloques permutados estratificados por centro y factor pronóstico mayor evita desequilibrios accidentales que comprometan comparabilidad y poder. El ocultamiento de la asignación debe centralizarse mediante sistemas interactivos automatizados con tamaño de bloque variable, impidiendo que los investigadores predigan la siguiente asignación e introduzcan sesgo de selección desde el reclutamiento inicial.",
                            "Cuando el doble cegamiento resulta inviable —por ejemplo, en intervenciones quirúrgicas, dispositivos o ajustes dinámicos de insulina—, se debe implementar un diseño PROBE con desenlaces objetivos adjudicados por un comité independiente cegado a la asignación. Esta medida atenúa el sesgo de detección y de desempeño sin sacrificar viabilidad operativa en hospitales reales, especialmente cuando se combina con definiciones estandarizadas de eventos clínicos.",
                        ],
                    },
                    {
                        "titulo": "Diseños pragmáticos, por conglomerados, escalonados y plataformas adaptativas",
                        "rotulos": [
                            "Conglomerados e ICC",
                            "Stepped-wedge",
                            "Plataformas adaptativas",
                            "PRECOG y pragmática",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-diseno-eca-no-inferioridad",
                            "Esquema comparativo de ensayos de superioridad, no inferioridad con márgenes M1/M2 y arquitecturas ECA modernas.",
                        ),
                        "puntos": [
                            "Los ensayos aleatorizados por conglomerados (cluster RCT) asignan hospitales, salas o médicos completos cuando existe alto riesgo de contaminación entre pacientes individuales, como en intervenciones de higiene de manos o protocolos de sepsis. Como los pacientes dentro de una misma sede comparten características y prácticas, el tamaño muestral debe multiplicarse por el efecto de diseño: 1 + (m − 1) × ICC, donde m es el tamaño medio del conglomerado e ICC el coeficiente de correlación intraclase.",
                            "El diseño escalonado o stepped-wedge introduce una intervención logística de manera progresiva hasta que todos los centros la reciben, lo que resulta útil cuando existe reticencia ética a mantener un brazo control permanente. Sin embargo, su vulnerabilidad principal es el sesgo por tendencia temporal secular: si la mortalidad hospitalaria cae globalmente con el tiempo, una intervención introducida al final parecerá falsamente superior sin ajuste estricto por periodo.",
                            "Los ensayos de plataforma adaptativa —como RECOVERY en COVID-19 o REMAP-CAP en sepsis comunitaria— evalúan múltiples terapias simultáneas frente a un control compartido bajo un protocolo maestro, permitiendo añadir ramas nuevas y descartar temprano las inútiles mediante reglas bayesianas preespecificadas. Esta arquitectura reduce duplicación operativa, acelera respuestas en emergencias sanitarias y exige cuidado extremo para evitar comparaciones con controles no concurrentes sesgados por olas epidemiológicas.",
                            "La herramienta PRECIS-2 ubica cada ensayo en un continuo entre diseño explicativo (condiciones ideales, pacientes altamente seleccionados, alta eficacia) y pragmático (hospitales habituales, criterios amplios, alta efectividad externa). En Medicina Interna, un ensayo excesivamente explicativo suele excluir adultos mayores con enfermedad renal o polifarmacia, generando una brecha considerable cuando sus resultados se trasladan directamente a pacientes complejos de hospitalización.",
                        ],
                    },
                    {
                        "titulo": "Estudios de no inferioridad y equivalencia: márgenes M1/M2 y análisis dual",
                        "rotulos": [
                            "Hipótesis y delta",
                            "Derivación M1 y M2",
                            "ITT frente a PP",
                            "Biocreep y constancia",
                        ],
                        "puntos": [
                            "Un ensayo de no inferioridad busca demostrar que una intervención nueva —generalmente más segura, barata, oral o de curso corto— no resulta inaceptablemente peor que un comparador activo probado. La hipótesis nula afirma inferioridad (diferencia igual o mayor al margen delta), y la no inferioridad solo se concluye cuando el límite superior del intervalo de confianza del 95 % para daño (o límite inferior para beneficio) excluye íntegramente el margen delta preespecificado.",
                            "Conforme a la guía reguladora de la FDA, el margen no puede fijarse por conveniencia ni por tamaño muestral disponible. Primero se determina M1, que representa la magnitud conservadora del efecto del comparador activo frente a placebo derivada de metaanálisis históricos. Después se define M2, la fracción de M1 que es clínicamente aceptable ceder —habitualmente reteniendo al menos 50 % del efecto probado—, bajo el supuesto crítico de constancia y sensibilidad del ensayo.",
                            "A diferencia de los ensayos de superioridad, donde el análisis por intención de tratar (ITT) suele ser conservador, en no inferioridad la baja adherencia, los cruces terapéuticos y la dilución de efectos sesgan ambos grupos hacia la similitud y pueden fabricar una falsa conclusión de no inferioridad. Por ello se exige presentar en paralelo análisis ITT y por protocolo (PP) con verificación de concordancia, idealmente complementados con estimandos causales de adherencia.",
                            "Un riesgo sistémico grave es el fenómeno de biocreep: aceptar sucesivamente fármacos ligeramente inferiores usando cada nuevo ganador como comparador del siguiente ensayo, erosionando progresivamente la eficacia clínica real hasta aproximarse al placebo. Asimismo, si un ensayo de no inferioridad muestra que un fármaco tiene un intervalo de confianza que excluye completamente el cero en dirección favorable, puede declararse superioridad sin penalización alfa si la jerarquía de prueba se preespecificó.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un antibiótico nuevo evalúa falla clínica a 30 días frente al estándar con margen de no inferioridad delta = +8 %. En el análisis ITT la diferencia es +2.5 % (IC 95 %: −2.1 % a +7.1 %), pero en el análisis por protocolo es +3.4 % (IC 95 %: −1.8 % a +9.2 %) con 20 % de cruces. ¿Puedes declarar no inferioridad?",
                            "respuesta": "No. Aunque el análisis ITT excluye el +8 % en su límite superior (+7.1 %), el análisis por protocolo cruza el margen (+9.2 % > +8 %) en un contexto de alta tasa de cruces que diluye diferencias. La discordancia ITT/PP impide demostrar no inferioridad de manera robusta y exige cautela o un estudio con mayor adherencia.",
                        },
                    },
                    {
                        "titulo": "Cohortes multicéntricas y emulación formal del ensayo clínico diana",
                        "rotulos": [
                            "Protocolo diana",
                            "Alineación tiempo cero",
                            "Nuevos usuarios",
                            "Heterogeneidad de sede",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-diseno-eca",
                            "Integración de criterios de emulación de ensayo diana y evaluación de sesgos con RoB 2 y ROBINS-I.",
                        ),
                        "puntos": [
                            "Los estudios de cohortes multicéntricos capturan poblaciones subrepresentadas, eventos raros y seguridad a largo plazo en la práctica real, además de potenciar la validez externa mediante diversidad geográfica. No obstante, su diseño requiere armonizar definiciones operativas de exposición, desenlaces adjudicados y protocolos de captura entre hospitales para evitar sesgo diferencial de medición entre centros con distinta intensidad diagnóstica.",
                            "El marco de emulación del ensayo clínico diana (Target Trial Emulation), sistematizado por Hernán y Robins, obliga a redactar primero el protocolo de un ensayo hipotético ideal y luego replicar fielmente sus siete componentes usando datos observacionales: criterios de elegibilidad, estrategias de tratamiento, asignación, tiempo cero (T0), seguimiento, desenlace y análisis causal. Muchos resultados paradójicos de estudios observacionales desaparecen al aplicar esta disciplina.",
                            "La causa más frecuente de sesgo severo en farmacoepidemiología es la desalineación del tiempo cero, donde la elegibilidad o el seguimiento comienzan antes o después de la asignación terapéutica. Adoptar un diseño de nuevos usuarios con comparador activo (active comparator, new user) reduce simultáneamente el sesgo de usuarios prevalentes —quienes ya sobrevivieron y toleraron la terapia— y la confusión por indicación, haciendo los grupos comparables desde el arranque.",
                            "En cohortes multicéntricas de alta calidad conviene incluir efectos aleatorios o estratificación por hospital para modelar el agrupamiento intrasitio, evaluar el desempeño temporal por años calendario ante cambios en guías clínicas y documentar exhaustivamente la tasa y los motivos de pérdida en el seguimiento mediante análisis comparativos entre sujetos retenidos y perdidos.",
                        ],
                    },
                    {
                        "titulo": "Sesgos metodológicos complejos: grafos causales, tiempo inmortal y colisionadores",
                        "rotulos": [
                            "DAGs causales",
                            "Sesgo tiempo inmortal",
                            "Sesgo de colisionador",
                            "Confusión residual",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-diseno-eca-no-inferioridad",
                            "Visualización de trayectorias causales, control de sesgos temporales y rigor comparativo en investigación clínica.",
                        ),
                        "puntos": [
                            "Los grafos acíclicos dirigidos (DAGs) explicitan gráficamente el conocimiento causal previo sobre exposición, desenlace, confusores, mediadores y colisionadores antes de construir cualquier modelo estadístico. A diferencia de la selección mecánica de covariables por valor de p bivariado, un DAG determina con rigor qué variables deben ajustarse para bloquear rutas traseras (backdoor paths) y qué variables jamás deben incluirse para no fabricar sesgo artificial.",
                            "Un colisionador es una variable causada simultáneamente por dos factores independientes, por ejemplo hospitalización causada por tabaquismo y por sepsis. Ajustar o restringir el análisis a pacientes hospitalizados induce una asociación espuria entre factores —paradoja de Berkson o sesgo de colisionador—. De forma análoga, ajustar por un mediador intermedio situado en la vía causal atenúa indebidamente el efecto total real del tratamiento evaluado.",
                            "El sesgo de tiempo inmortal surge cuando el periodo comprendido entre el inicio del seguimiento y la recepción efectiva de un tratamiento se clasifica erróneamente como tiempo expuesto, cuando por definición el paciente debía permanecer vivo para alcanzar dicha intervención. Este artificio otorga falsas reducciones masivas de mortalidad y se corrige con modelos de exposición dependiente del tiempo, análisis landmark o clonación-censura-ponderación.",
                            "La confusión por indicación ocurre cuando el médico prescribe una terapia según gravedad clínica no completamente registrada en el expediente, como fragilidad, estado funcional o deterioro subjetivo. Ni siquiera grandes bases administrativas con decenas de códigos CIE-10 eliminan por completo este sesgo, por lo que debe evaluarse su magnitud posible mediante triangulación de diseños y análisis cuantitativos de sensibilidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una cohorte retrospectiva concluye que iniciar estatinas durante la hospitalización por sepsis reduce 45 % la mortalidad intrahospitalaria. Quienes recibieron estatina la iniciaron en promedio al día 4 de estancia, pero el seguimiento comenzó al día 1 en ambos grupos. ¿Qué sesgo domina este hallazgo y cómo se corrige?",
                            "respuesta": "Predomina el sesgo de tiempo inmortal: los pacientes que murieron en los días 1 a 3 nunca pudieron recibir la estatina y fueron clasificados como no expuestos, inflando falsamente la supervivencia del grupo tratado. Se corrige modelando la estatina como covariable dependiente del tiempo, fijando un tiempo cero landmark o aplicando clonación-censura-ponderación.",
                        },
                    },
                    {
                        "titulo": "Auditoría estructurada de riesgo de sesgo, tamaño muestral y ética regulatoria",
                        "rotulos": [
                            "RoB 2 y ROBINS-I",
                            "Poder y alfa gasto",
                            "Multiplicidad y DSMB",
                            "NOM-012 y Helsinki",
                        ],
                        "puntos": [
                            "La evaluación crítica contemporánea abandona las escalas globales aditivas como Jadad y utiliza herramientas orientadas por dominios. RoB 2 audita ensayos aleatorizados en cinco dominios —aleatorización, desviaciones de la intervención, datos faltantes, medición del desenlace y reporte selectivo—, mientras que ROBINS-I compara estudios no aleatorizados frente a un ensayo diana hipotético en siete dominios, reservando calificación de bajo riesgo solo a estudios excepcionales.",
                            "Todo cálculo de tamaño muestral debe reflejar la diferencia mínima clínicamente importante (MCID) y no una expectativa optimista inflada del efecto terapéutico. En diseños con análisis interinos de eficacia o futilidad se requiere ajustar el error tipo I acumulado mediante funciones de gasto alfa como O'Brien-Fleming, que imponen umbrales extremadamente estrictos al inicio y preservan casi intacto el nivel alfa en el análisis final.",
                            "Cuando se evalúan múltiples desenlaces primarios o subgrupos sin control de multiplicidad, el riesgo de falso positivo se dispara rápidamente. Los ensayos de alto nivel protegen el error global familiar mediante pruebas jerárquicas secuenciales o ajustes como Holm-Bonferroni, bajo la supervisión independiente de un Comité de Monitorización de Datos y Seguridad (DSMB) facultado para recomendar detención ética por beneficio abrumador, daño o futilidad.",
                            "En México, la ejecución de investigación en seres humanos se rige por la Ley General de Salud, su Reglamento en Materia de Investigación y la NOM-012-SSA3-2012, en armonía con la Declaración de Helsinki actualizada en 2024. Todo protocolo exige aprobación previa por comités de ética, investigación y, si aplica, bioseguridad, registro prospectivo público en ClinicalTrials.gov o plataforma equivalente, consentimiento informado comprensible y protección estricta de datos personales.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de diseños avanzados y sesgos dominantes",
                    "columnas": ["Diseño / Marco", "Característica clave", "Sesgo o riesgo crítico"],
                    "filas": [
                        ["ECA no inferioridad", "Límite IC 95 % excluye margen M2", "Dilución ITT por cruces; biocreep"],
                        ["Cluster RCT", "Multiplicar N por 1+(m−1)×ICC", "Contaminación o desbalance basal entre sedes"],
                        ["Stepped-wedge", "Adopción secuencial en todos los sitios", "Confusión por tendencia temporal secular"],
                        ["Target Trial Emulation", "Alinear elegibilidad, asignación y T0", "Tiempo inmortal y usuarios prevalentes"],
                        ["DAG causal", "Bloqueo explícito de rutas traseras", "Ajustar por colisionadores o mediadores"],
                    ],
                },
                "banderas_rojas": [
                    "Declarar no inferioridad utilizando únicamente análisis por intención de tratar cuando existe una elevada tasa de abandono o cruces terapéuticos entre brazos.",
                    "Aumentar la precisión de una cohorte observacional mediante regresión multivariable que ajusta accidentalmente por variables intermedias o colisionadores.",
                    "Interpretar un estudio stepped-wedge sin ajustar por tiempo calendario durante periodos de cambios epidemiológicos o mejoras continuas de calidad.",
                    "Iniciar recolección de datos prospectivos o reclutamiento de pacientes antes de contar con dictamen aprobatorio del comité de ética y registro público del protocolo.",
                ],
                "perlas": [
                    "Definir el estimando ICH E9(R1) antes de programar el análisis evita responder preguntas clínicas equivocadas ante muertes competitivas o cambios de tratamiento.",
                    "Un margen de no inferioridad siempre debe justificarse clínicamente con M1 y M2, nunca recalibrarse retrospectivamente para que quepa el intervalo de confianza.",
                    "En estudios observacionales de tratamientos, el diseño de nuevos usuarios con comparador activo supera sistemáticamente al contraste frente a no usuarios.",
                    "En análisis críticos de ensayos abiertos, verifica si el desenlace primario fue adjudicado por un comité cegado independiente o sujeto a apreciación subjetiva.",
                    "Más pacientes nunca corrigen el sesgo sistemático: solo estrechan el intervalo de confianza alrededor de un número equivocado.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al sexto bloque de Medicina Interna R4. En esta primera lección pasarás de leer ensayos clínicos a dominar su ingeniería profunda: estimandos, arquitecturas adaptativas, no inferioridad, emulación de ensayos diana y grafos causales.",
                "puentes": [
                    "Comencemos por la precisión conceptual de los estimandos ICH E9(R1) y la arquitectura de cegamiento en ensayos complejos.",
                    "Exploremos diseños innovadores para escenarios hospitalarios reales: conglomerados, stepped-wedge, plataformas adaptativas y enfoque pragmático.",
                    "Ahora analicemos con lupa las reglas matemáticas y trampas clínicas de los estudios de no inferioridad y el fenómeno de biocreep.",
                    "Revisemos cómo elevar la credibilidad causal de una cohorte multicéntrica mediante emulación formal del ensayo clínico diana.",
                    "Identifiquemos los tres sesgos que más falsean la literatura observacional: colisionadores, mediadores indebidos y tiempo inmortal.",
                    "Cerremos integrando auditoría estructurada con RoB 2 y ROBINS-I, control de multiplicidad y el marco regulatorio NOM-012-SSA3-2012.",
                ],
                "cierre": "Dominar el diseño avanzado te blinda contra conclusiones infladas en la literatura y te capacita para concebir protocolos clínicos con verdadera validez causal y ética impecable.",
            },
            "tarjetas": [
                card("¿Qué cinco atributos exige definir el marco de estimandos ICH E9(R1) antes de analizar un ensayo clínico?", "Tratamiento de interés, población objetivo, variable de desenlace, medida resumen poblacional y manejo explícito de eventos intercurrentes."),
                card("En un ensayo aleatorizado por conglomerados (cluster RCT), ¿cuál es la fórmula del efecto de diseño?", "1 + (m − 1) × ICC, donde m es el tamaño promedio por conglomerado e ICC el coeficiente de correlación intraclase."),
                card("¿Cuál es la principal amenaza de sesgo metodológico en un ensayo escalonado (stepped-wedge)?", "La confusión por tendencia temporal secular, que debe controlarse ajustando explícitamente por el periodo calendario."),
                card("¿Qué diferencia a los márgenes M1 y M2 en la guía FDA para ensayos de no inferioridad?", "M1 estima el efecto conservador del comparador activo frente a placebo; M2 es la pérdida máxima clínicamente aceptable, preservando habitualmente >=50 % de M1."),
                card("¿Por qué un análisis solo por intención de tratar puede sesgar hacia falsa no inferioridad?", "Porque la falta de adherencia y los cruces terapéuticos diluyen las diferencias reales entre brazos, acercando la estimación a la igualdad aparente."),
                card("¿En qué consiste el fenómeno de 'biocreep' en ensayos consecutivos de no inferioridad?", "En aceptar secuencialmente terapias ligeramente inferiores usando cada nueva como comparador del siguiente estudio, erosionando gradualmente la eficacia frente a placebo."),
                card("¿Qué es el diseño de nuevos usuarios con comparador activo en cohortes farmacoepidemiológicas?", "Incluir solo pacientes que inician el fármaco o un comparador clínicamente equivalente, alineando tiempo cero para evitar sesgos de prevalentes e indicación."),
                card("En un grafo acíclico dirigido (DAG), ¿qué ocurre si ajustas estadísticamente por un colisionador?", "Se abre una vía espuria y se fabrica una asociación falsa entre causas originalmente independientes (paradoja de Berkson o sesgo de selección)."),
                card("¿Cómo se define el sesgo de tiempo inmortal en estudios de cohortes clínicas?", "Clasificar como tiempo expuesto el periodo previo al inicio real de una terapia durante el cual el paciente necesariamente debió permanecer libre del desenlace."),
                card("¿Qué diferencia el enfoque de RoB 2 frente a ROBINS-I al auditar riesgo de sesgo?", "RoB 2 evalúa ensayos aleatorizados en 5 dominios; ROBINS-I evalúa estudios no aleatorizados frente a un ensayo diana hipotético en 7 dominios."),
                card("¿Cuál es el propósito de las fronteras de gasto alfa tipo O'Brien-Fleming en análisis interinos?", "Exigir niveles de significancia muy estrictos en cortes tempranos para proteger el error tipo I global y conservar poder en el análisis final."),
                card("¿Qué norma mexicana regula los criterios para ejecutar proyectos de investigación para la salud en seres humanos?", "La NOM-012-SSA3-2012, articulada con la Ley General de Salud y su Reglamento en Materia de Investigación."),
            ],
            "preguntas": [
                preg(
                    "Un ensayo multicéntrico abierto compara una estrategia corta de tratamiento contra el esquema estándar y utiliza mortalidad por todas las causas adjudicada por un comité independiente cegado a la asignación. ¿Qué arquitectura describe mejor esta estrategia?",
                    [
                        "Diseño cruzado con periodo de lavado insuficiente",
                        "Diseño PROBE (prospectivo, aleatorizado, abierto, con evaluación cegada de desenlaces)",
                        "Estudio de casos y controles anidado en una cohorte transversal",
                        "Ensayo factorial 2×2 doblemente enmascarado con placebo",
                    ],
                    1,
                    "El diseño PROBE permite realizar ensayos pragmáticos cuando el doble cegamiento es inviable, minimizando el sesgo de detección mediante adjudicación cegada independiente.",
                ),
                preg(
                    "En un ensayo de no inferioridad que compara un anticoagulante nuevo frente a warfarina en prevención de evento vascular cerebral, el margen delta preespecificado es HR <= 1.38 (derivado de M2). Si el resultado es HR 1.12 (IC 95 %: 0.96–1.31) en ITT y HR 1.10 (IC 95 %: 0.94–1.29) en PP con <3 % de cruces, ¿cuál es la interpretación correcta?",
                    [
                        "No se demuestra no inferioridad porque el intervalo de confianza incluye el valor 1.00",
                        "Se demuestra superioridad definitiva frente a warfarina",
                        "Se demuestra no inferioridad de manera consistente porque ambos límites superiores excluyen el margen 1.38",
                        "El estudio es inconcluyente porque debe exigirse una p <0.001 en superioridad",
                    ],
                    2,
                    "Incluir 1.00 descarta superioridad, no inferioridad: si tanto ITT como PP excluyen completamente el margen delta (1.38) con alta adherencia, se confirma no inferioridad.",
                ),
                preg(
                    "Un estudio planea aleatorizar 20 hospitales (promedio de 50 pacientes por sede) con un ICC estimado de 0.04 para evaluar una intervención de sepsis. ¿Cuál es el factor multiplicador aproximado del tamaño muestral por efecto de diseño?",
                    [
                        "1.04",
                        "2.00",
                        "2.96",
                        "4.00",
                    ],
                    2,
                    "Efecto de diseño = 1 + (m − 1) × ICC = 1 + (50 − 1) × 0.04 = 1 + 1.96 = 2.96, lo que casi triplica el tamaño muestral respecto a aleatorización individual.",
                ),
                preg(
                    "En un DAG causal se estudia el efecto de un fármaco (X) sobre mortalidad (Y). La variable Z reduce la presión arterial por acción directa del fármaco (X -> Z -> Y), mientras que W es consecuencia tanto del fármaco como de la gravedad tumoral independiente (X -> W <- G -> Y). ¿Qué ajuste es estadísticamente correcto para estimar el efecto total de X sobre Y?",
                    [
                        "Ajustar simultáneamente por Z y W para maximizar el R cuadrado",
                        "Ajustar únicamente por Z y omitir W",
                        "Ajustar únicamente por W y omitir Z",
                        "No ajustar ni por el mediador Z ni por el colisionador W",
                    ],
                    3,
                    "Ajustar por el mediador Z bloquea parte del efecto causal real de X sobre Y, y ajustar por el colisionador W abre una ruta espuria hacia G y sesga la estimación.",
                ),
                preg(
                    "Una cohorte observa que los pacientes con cirrosis que completan 12 meses de betabloqueador tienen 60 % menor mortalidad que quienes nunca lo recibieron, midiendo la supervivencia desde el diagnóstico inicial de cirrosis. ¿Cuál es la falla más probable?",
                    [
                        "Sesgo de tiempo inmortal por requerir sobrevivir 12 meses para clasificarse como expuesto",
                        "Sesgo de publicación por ausencia de funnel plot",
                        "Efecto techo por muestra excesivamente grande",
                        "Error tipo I por uso de Bonferroni",
                    ],
                    0,
                    "Definir la exposición con base en un evento futuro (completar 12 meses) obliga a los expuestos a sobrevivir ese intervalo, generando una ventaja ilusoria.",
                ),
                preg(
                    "Según la herramienta PRECIS-2, ¿cuál de los siguientes rasgos aproxima un ensayo clínico al extremo pragmático?",
                    [
                        "Restringir la inclusión a adultos jóvenes sin comorbilidades en centros de investigación exclusivos",
                        "Incluir pacientes representativos de la práctica habitual con criterios amplios y seguimiento integrado a la atención rutinaria",
                        "Exigir adherencia perfecta mediante llamadas diarias del equipo de investigación",
                        "Utilizar un desenlace subrogado de laboratorio sin relevancia clínica directa",
                    ],
                    1,
                    "PRECIS-2 define los ensayos pragmáticos por criterios de elegibilidad amplios, entorno asistencial cotidiano, flexibilidad terapéutica y desenlaces relevantes para el paciente.",
                ),
                preg(
                    "En un ensayo con análisis interinos programados al 33 %, 66 % y 100 % de los eventos, ¿por qué se prefiere una frontera de gasto alfa tipo O'Brien-Fleming?",
                    [
                        "Permite detener el estudio prematuramente con p = 0.049 en cualquier corte",
                        "Elimina por completo la necesidad de comité independiente DSMB",
                        "Es muy conservadora al inicio (evita detenciones prematuras por azar) y deja casi íntegro el alfa para el análisis final",
                        "Convierte un ensayo de no inferioridad en uno observacional",
                    ],
                    2,
                    "Las fronteras O'Brien-Fleming evitan exagerar efectos aleatorios tempranos y preservan la eficiencia estadística al final del ensayo.",
                ),
                preg(
                    "Un ensayo de plataforma adaptativa evalúa tres fármacos simultáneamente frente a un brazo control estándar y desea añadir un cuarto fármaco un año después. ¿Qué recaudo metodológico es indispensable al comparar el nuevo fármaco contra el control?",
                    [
                        "Compararlo únicamente contra datos históricos de literatura publicada antes de la pandemia",
                        "Usar exclusivamente pacientes concurrentes aleatorizados en el mismo periodo para evitar sesgo por cambios temporales en el cuidado estándar",
                        "Eliminar el ocultamiento de la asignación en el cuarto brazo",
                        "Fusionar las cohortes de todos los años sin ajuste por época ni centro",
                    ],
                    1,
                    "En plataformas adaptativas, la comparación primaria debe privilegiar controles concurrentes para evitar confusión por evolución temporal del estándar terapéutico.",
                ),
            ],
            "caso": {
                "titulo": "Comité académico R4: auditoría de un ensayo de no inferioridad y cohorte multicéntrica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Participas en la revisión de un protocolo de investigación de tu hospital que propone evaluar 5 días versus 10 días de antibiótico en pielonefritis complicada. El investigador propone fijar el margen de no inferioridad en +15 % porque 'con ese margen solo necesitamos 180 pacientes'. ¿Cuál es tu dictamen metodológico inicial?",
                        "opciones": [
                            {"t": "Aprobar el margen de +15 % porque la factibilidad financiera siempre determina el margen estadístico", "ok": False, "ir": "n1", "fb": "Incorrecto: el margen delta nunca debe elegirse por conveniencia muestral; debe derivarse de M1 y M2 clínicamente aceptables."},
                            {"t": "Rechazar la justificación de conveniencia y exigir derivar M1 (efecto del estándar vs placebo) y M2 (fracción preservada clínicamente aceptable), además de un análisis dual ITT y PP", "ok": True, "ir": "n2", "fb": "Correcto: aplicaste las reglas FDA/EMA para proteger la seguridad del paciente y prevenir conclusiones falsas de no inferioridad."},
                            {"t": "Sustituir el ensayo por una encuesta transversal sin grupo comparador", "ok": False, "ir": "n1", "fb": "Una encuesta transversal no puede responder una hipótesis causal comparativa de eficacia terapéutica."},
                        ],
                    },
                    "n2": {
                        "texto": "Al revisar una cohorte multicéntrica complementaria enviada por otro servicio, notas que se evalúa el uso de albúmina en choque séptico ajustando por 'administración de vasopresor a las 48 horas' y midiendo mortalidad desde el ingreso a urgencias, aunque muchos recibieron albúmina hasta el tercer día. ¿Qué dos fallas críticas debes señalar?",
                        "opciones": [
                            {"t": "Falta de doble cegamiento y ausencia de gráfico circular en la tabla 1", "ok": False, "ir": "n2", "fb": "El doble cegamiento no aplica a cohortes observacionales, y el problema de fondo es de causalidad temporal y ajuste."},
                            {"t": "Sesgo de tiempo inmortal por desalineación de T0 y posible sesgo de mediador/colisionador al ajustar por una variable posterior al tratamiento", "ok": True, "ir": "n3", "fb": "Exacto: identificaste simultáneamente la desalineación del tiempo cero y el ajuste indebido por una variable pos-exposición."},
                            {"t": "Tamaño muestral demasiado grande que anula la validez externa", "ok": False, "ir": "n2", "fb": "Un tamaño muestral grande aumenta la precisión estadística; no genera sesgo por sí mismo."},
                        ],
                    },
                    "n3": {
                        "texto": "Para resolver ambos defectos en la cohorte multicéntrica y preparar el protocolo ante el comité de ética institucional, ¿qué propuesta integradora recomiendas?",
                        "opciones": [
                            {"t": "Aplicar emulación formal del ensayo diana con alineación de T0, construir un DAG causal previo, evaluar riesgo con ROBINS-I y tramitar dictamen bajo NOM-012-SSA3-2012 antes de reclutar", "ok": True, "ir": "fin", "fb": "Impecable: alineaste validez causal, transparencia metodológica y cumplimiento regulatorio mexicano."},
                            {"t": "Excluir a los pacientes que fallecieron antes del tercer día y conservar el ajuste por variables posteriores", "ok": False, "ir": "n3", "fb": "Excluir fallecimientos tempranos empeora gravemente el sesgo de selección y destruye la validez causal."},
                            {"t": "Publicar primero los resultados preliminares y solicitar aprobación ética después si los hallazgos son significativos", "ok": False, "ir": "n3", "fb": "Grave violación ética y regulatoria: la NOM-012-SSA3-2012 exige aprobación previa obligatoria del comité."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dictamen concluido con rigor de investigador clínico. Previniste un margen de no inferioridad inseguro, detectaste sesgos causales ocultos y estructuraste el protocolo conforme a estándares internacionales y normativa mexicana.",
                    },
                },
            },
            "guias": [
                {"nombre": "FDA — Non-Inferiority Clinical Trials to Establish Effectiveness (Guidance for Industry)", "anio": 2016, "url": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials"},
                {"nombre": "EMA — ICH E9(R1) Addendum on Estimands and Sensitivity Analysis in Clinical Trials", "anio": 2019, "url": "https://www.ema.europa.eu/en/ich-e9-statistical-principles-clinical-trials-scientific-guideline"},
                {"nombre": "BMJ — RoB 2: a revised tool for assessing risk of bias in randomised trials (Sterne et al.)", "anio": 2019, "url": "https://www.bmj.com/content/366/bmj.l4898"},
                {"nombre": "BMJ — ROBINS-I: assessing risk of bias in non-randomised studies of interventions (Sterne et al.)", "anio": 2016, "url": "https://www.bmj.com/content/355/bmj.i4919"},
                {"nombre": "DOF — NOM-012-SSA3-2012, Criterios para la ejecución de proyectos de investigación para la salud en seres humanos", "anio": 2013, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5284148&fecha=04/01/2013"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b6-bioestadistica-avanzada-mi",
            "numero": 2,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Bioestadística avanzada para el internista",
            "subtitulo": "Modelos de regresión multivariable, puntajes de propensión (IPTW y emparejamiento), análisis de sensibilidad y metaanálisis en red",
            "minutos": 22,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Regresión penalizada y splines, propensity score IPTW/SMD, E-value/tipping-point y metaanálisis en red CINeMA",
            "preguntaInicial": "Un estudio de cohorte reporta un HR ajustado de 0.72 mediante ponderación IPTW, pero no muestra diferencias estandarizadas posponderación ni analiza confusión no medida; además, un metaanálisis en red corona a un fármaco con SUCRA de 92 %: ¿qué verificaciones técnicas exiges antes de cambiar tu prescripción?",
            "resumen": {
                "intro": "La literatura de Medicina Interna incorpora cada vez con mayor frecuencia modelos de regresión penalizada, puntajes de propensión, análisis de sensibilidad cuantitativos para datos faltantes o confusión oculta y metaanálisis en red capaces de comparar decenas de terapias. Para el residente de cuarto año, comprender qué supuestos sostienen cada técnica —y cuándo estos se rompen— resulta tan vital como conocer el mecanismo de acción de un biológico. Esta lección desarrolla los criterios operativos para ejecutar e interpretar bioestadística avanzada sin caer en el espejismo de la sofisticación matemática.",
                "secciones": [
                    {
                        "titulo": "Regresión multivariable avanzada: splines, colinealidad, penalización y validación",
                        "rotulos": [
                            "Splines y no linealidad",
                            "Colinealidad y VIF",
                            "LASSO y Firth",
                            "Validación interna",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-bioestadistica-avanzada",
                            "Hoja de ruta de bioestadística avanzada: modelado multivariable, balance de propensión, sensibilidad y síntesis en red.",
                        ),
                        "puntos": [
                            "Dicotomizar variables continuas como edad, creatinina o HbA1c en puntos de corte arbitrarios destruye hasta un tercio de la información estadística y crea saltos biológicamente inverosímiles. La práctica recomendada es conservarlas continuas y modelar relaciones no lineales mediante splines cúbicos restringidos (generalmente 3 a 5 nodos), lo que captura curvas en U o J frecuentes en cardiología, metabolismo y nefrología sin multiplicar parámetros innecesariamente.",
                            "La multicolinealidad severa —por ejemplo, incluir simultáneamente creatinina sérica, tasa de filtrado glomerular estimada y estadio de enfermedad renal en la misma ecuación— infla dramáticamente los errores estándar e invierte incluso el signo de los coeficientes. Debe diagnosticarse con el factor de inflación de varianza (VIF): valores mayores a 5 sugieren alerta moderada y mayores a 10 exigen eliminar o combinar covariables redundantes antes de interpretar estimaciones.",
                            "Cuando el número de predictores candidatos es elevado respecto a los eventos disponibles, los modelos clásicos sufren sobreajuste y optimismo exagerado en muestras externas. La regresión penalizada —ridge (contracción L2), LASSO (selección L1) o elastic net— encoge los coeficientes extremos hacia cero para mejorar la predicción fuera de muestra. En eventos binarios muy raros con separación completa, la regresión logística penalizada de Firth evita estimaciones infinitas de razón de momios.",
                            "La selección automática paso a paso (stepwise) guiada exclusivamente por valores de p es obsoleta porque infla el error tipo I y produce modelos inestables. En su lugar, la especificación debe guiarse por conocimiento clínico previo (DAGs para inferencia causal) o validación interna mediante bootstrap (200 a 1,000 réplicas) reportando discriminación corregida por optimismo y curvas de calibración flexibles bajo la guía TRIPOD+AI.",
                        ],
                    },
                    {
                        "titulo": "Puntajes de propensión: emparejamiento, IPTW, positividad y diagnóstico de balance",
                        "rotulos": [
                            "Supuestos causales",
                            "Emparejamiento vs IPTW",
                            "Estabilización y recorte",
                            "SMD y Love plot",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-propensity-nma-bioestadistica",
                            "Flujo visual de puntajes de propensión (emparejamiento/IPTW) y arquitectura geométrica de metaanálisis en red.",
                        ),
                        "puntos": [
                            "El puntaje de propensión (PS) resume la probabilidad condicional de recibir el tratamiento dada una constelación de covariables basales medidas. Su validez causal exige tres supuestos formales: intercambiabilidad (ausencia de confusión no medida), consistencia de la intervención y positividad (todo paciente tiene probabilidad estrictamente mayor que cero y menor que uno de recibir cualquiera de los dos tratamientos). El PS jamás equilibra confusores desconocidos o no registrados.",
                            "El emparejamiento por PS (frecuentemente 1:1 con calibre de 0.2 desviaciones estándar del logit del PS) estima habitualmente el efecto promedio en los tratados (ATT) y es intuitivo, pero descarta pacientes sin pareja y reduce tamaño muestral. La ponderación por el inverso de la probabilidad de tratamiento (IPTW) conserva toda la cohorte para estimar el efecto promedio poblacional (ATE), siendo preferible cuando existen suficientes sujetos en la región de soporte común.",
                            "En IPTW, pacientes que recibieron un tratamiento muy improbable según sus características obtienen pesos extremos que dominan la varianza y desestabilizan el resultado. Para mitigarlo deben utilizarse pesos estabilizados (multiplicando por la probabilidad marginal del tratamiento), inspeccionar visualmente el solapamiento de curvas de densidad y aplicar recorte (trimming) o truncamiento en percentiles 1–99, además de calcular errores estándar robustos tipo sándwich.",
                            "Jamás debes evaluar el éxito del balance con pruebas de hipótesis (valores de p), ya que estas dependen artificialmente del tamaño muestral. El estándar de Austin y Stuart exige reportar diferencias estandarizadas de medias (SMD) antes y después de emparejar o ponderar en un Love plot: un SMD absoluto menor a 0.10 en todas las covariables basales —y opcionalmente sus momentos cuadráticos o interacciones— confirma balance aceptable.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una cohorte usa IPTW para comparar dos esquemas antidiabéticos. Tras ponderar, la edad media pasa de SMD = 0.42 a SMD = 0.06, pero la proporción de insuficiencia cardiaca mantiene SMD = 0.24 con pesos máximos de 38. ¿Es válida la estimación causal?",
                            "respuesta": "No. Un SMD de 0.24 supera el umbral de 0.10 (confusión residual relevante) y un peso máximo de 38 evidencia violación práctica de positividad. Debes reespecificar el modelo de PS (términos no lineales o interacciones), evaluar pesos estabilizados/truncados o aplicar ponderación de solapamiento (overlap weights).",
                        },
                    },
                    {
                        "titulo": "Modelado avanzado de supervivencia: riesgos no proporcionales y modelos mixtos",
                        "rotulos": [
                            "RMST y Cox estratificado",
                            "Covariables dinámicas",
                            "Modelos multinivel",
                            "Efectos aleatorios",
                        ],
                        "puntos": [
                            "Cuando las curvas de Kaplan-Meier se cruzan o el efecto terapéutico tarda meses en aparecer —patrón típico de inmunoterapia o prevención cardiovascular—, se viola el supuesto de riesgos proporcionales de Cox y un único hazard ratio resume engañosamente efectos cambiantes. Las alternativas robustas incluyen Cox estratificado, partición por intervalos temporales o la diferencia en tiempo medio restringido de supervivencia (RMST), que entrega meses ganados de vida fáciles de explicar al paciente.",
                            "En estudios hospitalarios con exposiciones que cambian durante el ingreso —como inicio de hemodiálisis, vasopresores o esteroides— resulta erróneo usar la exposición final como si estuviera presente desde el día uno. Incorporar covariables dependientes del tiempo en modelos de Cox extendidos o modelos estructurales marginales con ponderación inversa corrige tanto la dinámica temporal como la confusión dependiente del tiempo afectada por tratamientos previos.",
                            "En datos longitudinales con múltiples mediciones por paciente (HbA1c trimestral, tasa de filtrado glomerular anual) o pacientes anidados en varios hospitales, las observaciones no son independientes. Ignorar esta correlación subestima artificialmente los errores estándar e infla falsos positivos. Los modelos lineales mixtos (o modelos generalizados mixtos) incorporan interceptos y pendientes aleatorias para separar con elegancia la variabilidad intrapaciente de la variabilidad entre individuos.",
                            "Para cuantificar cuánta varianza del desenlace pertenece realmente al nivel hospitalario en estudios multicéntricos binarios se calcula el coeficiente de partición de varianza o la mediana del odds ratio (MOR). Un MOR elevado indica diferencias institucionales sustanciales más allá del perfil clínico de los pacientes, abriendo la puerta a intervenciones específicas de mejora de calidad en las sedes rezagadas.",
                        ],
                    },
                    {
                        "titulo": "Análisis de sensibilidad cuantitativos: E-value, datos faltantes y controles negativos",
                        "rotulos": [
                            "E-value de VanderWeele",
                            "Rubin y MI (MAR)",
                            "Tipping-point (MNAR)",
                            "Controles negativos",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-bioestadistica-avanzada",
                            "Análisis de sensibilidad frente a confusión no medida (E-value) y supuestos no verificables de datos faltantes.",
                        ),
                        "puntos": [
                            "En investigación observacional, el riesgo de confusión residual no medida nunca es cero. El E-value, propuesto por VanderWeele y Ding, cuantifica la fuerza mínima de asociación —en escala de razón de riesgos— que un confusor no medido tendría que poseer tanto con la exposición como con el desenlace para explicar por completo el efecto observado. Debe reportarse siempre para la estimación puntual y para el límite del intervalo de confianza más cercano al nulo.",
                            "El análisis de casos completos sesga severamente los resultados si los datos no faltan completamente al azar (MCAR). La imputación múltiple por ecuaciones encadenadas (MICE) asume un mecanismo MAR (faltante al azar condicionado a variables observadas) y combina estimaciones mediante las reglas de Rubin para preservar la incertidumbre real. Es fundamental incluir tanto el desenlace como posibles variables auxiliares en el modelo de imputación.",
                            "Dado que ningún algoritmo estadístico puede verificar directamente si los datos faltan al azar o no al azar (MNAR) —por ejemplo, pacientes más graves que abandonan el seguimiento—, se requiere un análisis de punto de inflexión (tipping-point). Este desplaza gradualmente el desenlace imputado en el grupo con pérdidas hasta identificar qué tan extremo tendría que ser el escenario adverso para anular la conclusión estadística primaria.",
                            "Los controles negativos añaden una verificación empírica elegante de sesgos sistémicos: un desenlace de control negativo (como fractura traumática al estudiar una vacuna respiratoria) no debería mostrar asociación causal alguna si el ajuste controló adecuadamente la confusión y el efecto usuario sano. Cualquier señal significativa en un control negativo delata inmediatamente confusión residual o sesgo de medición pendiente de resolver.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un estudio de cohorte encuentra RR = 0.80 (IC 95 %: 0.68–0.94) entre un fármaco y mortalidad. El E-value calculado para la estimación puntual es 1.81 y para el límite superior del IC 95 % (0.94) es 1.32. ¿Qué tan robusta es la evidencia frente a confusión no medida?",
                            "respuesta": "Es frágil: bastaría un confusor no medido (como fragilidad funcional o adherencia global) asociado con RR >= 1.32 tanto al fármaco como a la mortalidad para desplazar el intervalo de confianza hasta el valor nulo (1.00) y eliminar la significancia estadística.",
                        },
                    },
                    {
                        "titulo": "Metaanálisis en red (NMA): transitividad, coherencia y jerarquías SUCRA",
                        "rotulos": [
                            "Geometría y nodos",
                            "Transitividad clínica",
                            "Incoherencia y loops",
                            "SUCRA y P-score",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-propensity-nma-bioestadistica",
                            "Evaluación de redes de evidencia: conexiones directas/indirectas, bucles cerrados, incoherencia y ranking probabilístico.",
                        ),
                        "puntos": [
                            "El metaanálisis en red (NMA) permite comparar simultáneamente tres o más intervenciones combinando evidencia directa (ensayos cabeza a cabeza) e indirecta (mediada por un comparador común, como placebo). El gráfico de red muestra el tamaño de los nodos proporcional al número de pacientes y el grosor de las aristas proporcional a la cantidad de ensayos, revelando de inmediato qué tratamientos cuentan con respaldo directo sólido y cuáles descansan en puentes frágiles.",
                            "La piedra angular del NMA es el supuesto clínico de transitividad: las distribuciones de modificadores de efecto (gravedad basal, año del ensayo, dosis del comparador común, riesgo de sesgo) deben ser suficientemente similares entre las distintas comparaciones indirectas. Si el fármaco A se probó frente a placebo en pacientes de alto riesgo y el fármaco B en bajo riesgo, la comparación indirecta A vs B resulta epidemiológicamente inválida aunque la red esté conectada.",
                            "En presencia de bucles cerrados (comparaciones con evidencia tanto directa como indirecta), la consistencia o coherencia estadística evalúa si ambas fuentes coinciden. Debe auditarse globalmente (prueba de diseño por tratamiento) y localmente mediante división de nodos (node-splitting) o método de lado partido. Una incoherencia significativa con p baja indica heterogeneidad metodológica o clínica grave que invalida el efecto combinado del bucle afectado.",
                            "Los rankings probabilísticos como SUCRA (en marcos bayesianos) o P-score (frecuentista) resumen la probabilidad de que un tratamiento figure entre los mejores, oscilando de 0 a 100 %. El error de interpretación más frecuente es tratar un SUCRA de 90 % como certeza clínica absoluta: una terapia evaluada en un único ensayo pequeño con amplio intervalo de confianza y alto riesgo de sesgo puede liderar artificialmente el ranking.",
                        ],
                    },
                    {
                        "titulo": "Evaluación de certeza en NMA con CINeMA, metarregresión y errores frecuentes",
                        "rotulos": [
                            "Seis dominios CINeMA",
                            "Matriz contribución",
                            "Metarregresión y sesgo",
                            "Reportar efectos abs.",
                        ],
                        "puntos": [
                            "El marco CINeMA (Confidence in Network Meta-Analysis) operacionaliza los principios GRADE en seis dominios específicos: sesgo intrínseco del estudio, sesgo de reporte, evidencia indirecta, imprecisión, heterogeneidad e incoherencia. Su innovación central es la matriz de contribución porcentual, que calcula cuánto peso aporta cada ensayo directo individual a cada contraste relativo de la red, calificando la confianza final como alta, moderada, baja o muy baja.",
                            "Para explorar heterogeneidad entre ensayos, la metarregresión evalúa si características a nivel de estudio —como duración del seguimiento o dosis— explican la dispersión de efectos. Sin embargo, interpretar conclusiones sobre características individuales (como edad promedio del ensayo) expone a la falacia ecológica, pues la relación entre promedios grupales rara vez refleja fielmente la interacción dentro de cada paciente individual.",
                            "Los estudios con muestra pequeña tienden a producir efectos sobrestimados y pueden detectarse en el gráfico de embudo ajustado por comparación (comparison-adjusted funnel plot). A la par, debe vigilarse que los investigadores no agrupen dosis subóptimas con dosis plenas en un mismo nodo ('lumping' excesivo) ni dividan artificialmente intervenciones equivalentes ('splitting'), ya que ambas decisiones deforman la geometría y la interpretación del metaanálisis.",
                            "Al traducir un metaanálisis en red hacia la toma de decisiones hospitalarias, los efectos relativos (OR, RR, HR) y el orden SUCRA deben acompañarse siempre de efectos absolutos estimados según el riesgo basal del paciente local (eventos por 1,000 tratados) y la clasificación de certeza. Solo así el clínico distingue entre un fármaco de primer lugar con certeza alta y uno provisionalmente bien posicionado por azar o escasez de comparaciones.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Criterios de auditoría rápida en bioestadística avanzada",
                    "columnas": ["Método", "Diagnóstico clave", "Umbral / Red flag"],
                    "filas": [
                        ["Regresión multivariable", "VIF y validación bootstrap", "VIF >5–10 indica colinealidad grave; evitar stepwise"],
                        ["Propensity score (IPTW)", "Love plot / SMD posponderación", "Exigir SMD <0.10 y revisar pesos extremos"],
                        ["Supervivencia no PH", "Cruce de curvas Kaplan-Meier", "Usar RMST o Cox estratificado/dependiente del tiempo"],
                        ["Sensibilidad confusión", "E-value puntual y límite IC", "E-value cercano a 1.0–1.5 revela alta fragilidad"],
                        ["Metaanálisis en red", "Transitividad + node-splitting + CINeMA", "No interpretar SUCRA sin certeza de evidencia"],
                    ],
                },
                "banderas_rojas": [
                    "Aceptar el balance de un modelo de puntaje de propensión únicamente porque las pruebas de hipótesis (valores de p) dejaron de ser significativas tras el emparejamiento.",
                    "Ejecutar un análisis de sensibilidad de imputación múltiple bajo supuesto MAR y afirmar que resuelve automáticamente pérdidas informativas dependientes de gravedad (MNAR).",
                    "Escoger el tratamiento ganador de un metaanálisis en red guiándose solo por el porcentaje SUCRA sin inspeccionar intervalos de confianza ni calificación CINeMA.",
                    "Extrapolar resultados de metarregresión basados en la edad media del ensayo para predecir respuesta individual en el consultorio (falacia ecológica).",
                ],
                "perlas": [
                    "Usa splines cúbicos restringidos para variables continuas: preservan poder estadístico y evitan inventar umbrales biológicos artificiales.",
                    "Los pesos estabilizados y el análisis de soporte común previenen que unos pocos pacientes atípicos secuestren toda la estimación IPTW.",
                    "El E-value del límite del intervalo de confianza más cercano al nulo es la prueba ácida real contra confusión no medida.",
                    "En un metaanálisis en red, la transitividad es un juicio clínico-epidemiológico previo; ninguna prueba estadística por sí sola puede confirmarla.",
                    "La diferencia absoluta estimada (eventos por 1,000 pacientes) siempre comunica mejor el impacto clínico que un SUCRA o hazard ratio aislado.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección de Medicina Interna R4 dominarás la bioestadística avanzada que hoy sostiene las revistas de mayor impacto: modelado multivariable moderno, puntajes de propensión, análisis de sensibilidad y metaanálisis en red.",
                "puentes": [
                    "Empecemos perfeccionando los modelos de regresión con splines cúbicos, diagnóstico VIF, penalización y validación por bootstrap.",
                    "Después revisaremos los tres supuestos causales de los puntajes de propensión y cómo auditar el balance real mediante SMD y pesos estabilizados.",
                    "Abordemos qué hacer cuando se rompen los supuestos clásicos de supervivencia o independencia mediante RMST y modelos mixtos multinivel.",
                    "Ahora cuantifiquemos la vulnerabilidad frente a sesgos invisibles usando E-value, imputación múltiple, tipping-point y controles negativos.",
                    "Exploremos la lógica geométrica del metaanálisis en red: transitividad clínica, detección de incoherencia y lectura honesta de SUCRA.",
                    "Cerraremos aplicando los seis dominios de CINeMA para evitar caer en falacias ecológicas y traducir efectos relativos en riesgo absoluto.",
                ],
                "cierre": "La estadística avanzada no es una caja negra mágica: es un conjunto de herramientas precisas que solo ofrecen respuestas confiables cuando sus supuestos clínicos y matemáticos son rigurosamente auditados.",
            },
            "tarjetas": [
                card("¿Por qué se prefieren splines cúbicos restringidos en lugar de dicotomizar variables continuas en regresión?", "Porque preservan toda la información estadística y modelan relaciones no lineales (curvas en U o J) sin crear saltos artificiales."),
                card("¿Qué indica un factor de inflación de varianza (VIF) mayor a 5–10 en una regresión multivariable?", "Multicolinealidad relevante entre predictores, lo que infla errores estándar y vuelve inestables o invertidos los coeficientes estimados."),
                card("¿Qué ventaja ofrece la regresión logística penalizada de Firth frente a la logística estándar?", "Elimina estimaciones infinitas y reduce el sesgo en eventos muy raros o escenarios de separación casi completa de datos."),
                card("¿Cuáles son los tres supuestos causales indispensables para inferencia con puntajes de propensión?", "Intercambiabilidad (sin confusión no medida), consistencia de la intervención y positividad (probabilidad entre 0 y 1 de recibir cada brazo)."),
                card("¿Qué métrica diagnóstica confirma balance adecuado de covariables en emparejamiento o IPTW según Austin y Stuart?", "Diferencia estandarizada de medias (SMD) absoluta menor a 0.10 en todas las covariables basales ponderadas, nunca valores de p."),
                card("¿Para qué se emplean pesos estabilizados y recorte (trimming) en ponderación IPTW?", "Para evitar que pacientes con probabilidad muy baja de recibir su tratamiento real generen pesos extremos que inflen excesivamente la varianza."),
                card("¿Qué alternativa interpretable a Cox se usa cuando las curvas de supervivencia se cruzan (no proporcionalidad)?", "La diferencia en tiempo medio restringido de supervivencia (RMST), que expresa meses de vida ganados dentro de un horizonte temporal fijo."),
                card("¿Qué cuantifica exactamente el E-value de VanderWeele y Ding en un estudio observacional?", "La asociación mínima (en escala RR) que un confusor no medido requeriría con la exposición y el desenlace para anular el efecto observado."),
                card("¿Para qué sirve un análisis tipping-point cuando existen datos faltantes posiblemente MNAR?", "Desplaza progresivamente los valores imputados hasta hallar qué desviación extrema de los no observados invertiría la conclusión estadística."),
                card("¿Qué diferencia a la transitividad clínica de la coherencia estadística en un metaanálisis en red?", "La transitividad exige similitud de modificadores de efecto entre comparaciones; la coherencia evalúa acuerdo numérico entre evidencia directa e indirecta."),
                card("¿Por qué un valor SUCRA de 90 % no equivale necesariamente a la mejor opción clínica en NMA?", "Porque refleja probabilidad de ranking sin incorporar tamaño muestral, riesgo de sesgo ni certeza; un ensayo pequeño sesgado puede liderar artificialmente."),
                card("¿Cuáles son los seis dominios que evalúa el marco CINeMA para calificar la confianza en un NMA?", "Sesgo dentro del estudio, sesgo de reporte, evidencia indirecta, imprecisión, heterogeneidad e incoherencia."),
            ],
            "preguntas": [
                preg(
                    "En un modelo de regresión para mortalidad hospitalaria incluyes simultáneamente creatinina sérica, TFG estimada y urea, obteniendo un VIF de 14.2 para creatinina y cambio de signo respecto al análisis bivariado. ¿Cuál es la conducta estadística adecuada?",
                    [
                        "Conservar las tres variables y aumentar el alfa a 0.10",
                        "Aplicar selección automática stepwise hasta obtener p <0.05 en todas",
                        "Resolver la multicolinealidad conservando una sola medida renal clínicamente óptima o combinándolas adecuadamente",
                        "Convertir las tres variables en categorías dicotómicas arbitrarias",
                    ],
                    2,
                    "Un VIF >10 revela multicolinealidad severa que distorsiona signos y errores estándar; eliminar redundancia fisiológica estabiliza el modelo.",
                ),
                preg(
                    "Un investigador reporta haber balanceado dos cohortes con puntaje de propensión afirmando que 'ninguna variable basal tuvo p <0.05 tras el emparejamiento'. ¿Por qué este argumento es metodológicamente insuficiente?",
                    [
                        "Porque las pruebas de p dependen del tamaño muestral reducido tras emparejar y no miden la magnitud real del desequilibrio (debe usarse SMD <0.10)",
                        "Porque las pruebas de p solo aplican a ensayos fase I",
                        "Porque el emparejamiento siempre exige p <0.01 entre grupos para demostrar balance",
                        "Porque el puntaje de propensión corrige automáticamente confusores no medidos aunque exista desequilibrio",
                    ],
                    0,
                    "El valor de p evalúa una hipótesis muestral dependiente de N; la diferencia estandarizada de medias (SMD) evalúa magnitud del balance independientemente de N.",
                ),
                preg(
                    "¿Cuál es la consecuencia principal de violar el supuesto práctico de positividad en un análisis IPTW?",
                    [
                        "Aumenta artificialmente la concordancia entre ITT y por protocolo",
                        "Genera pesos inversos extremos en subgrupos casi deterministas, disparando la varianza y produciendo estimaciones inestables",
                        "Reduce la heterogeneidad clínica entre hospitales participantes",
                        "Permite inferencia causal libre de confusión no medida",
                    ],
                    1,
                    "Cuando un paciente tiene probabilidad cercana a cero de recibir una terapia (p. ej. 0.01), su peso 1/p = 100 domina el análisis y desestabiliza la estimación.",
                ),
                preg(
                    "En un ensayo de inmunoterapia frente a quimioterapia, las curvas de Kaplan-Meier permanecen juntas los primeros 4 meses y luego divergen ampliamente, arrojando una prueba de Schoenfeld significativa (p = 0.003). ¿Qué medida es más apropiada para reportar el beneficio a 24 meses?",
                    [
                        "Ignorar la prueba de Schoenfeld y presentar un único hazard ratio constante",
                        "Calcular y reportar la diferencia en tiempo medio restringido de supervivencia (RMST) a 24 meses",
                        "Excluir los primeros 4 meses de todos los pacientes del grupo inmunoterapia",
                        "Sustituir el análisis de supervivencia por una prueba de chi cuadrada simple",
                    ],
                    1,
                    "La violación de riesgos proporcionales invalida un HR único; el RMST resume directamente el área entre curvas sin requerir proporcionalidad.",
                ),
                preg(
                    "Un estudio observacional obtiene un RR de 1.50 (IC 95 %: 1.08–2.08) con E-value de 2.37 para el punto estimado y 1.37 para el límite inferior del IC 95 %. ¿Cómo interpretas correctamente ese E-value de 1.37?",
                    [
                        "El riesgo real de la población es exactamente 1.37 veces mayor",
                        "Se requiere un confusor no medido con RR >= 1.37 asociado tanto a exposición como a desenlace para explicar la pérdida de significancia estadística",
                        "Existe un 37 % de probabilidad de que el resultado sea un falso positivo",
                        "La prueba de Egger descartó sesgo de publicación en el estudio",
                    ],
                    1,
                    "El E-value del límite más cercano al nulo indica la fuerza mínima de confusión no medida necesaria para que el intervalo cruce el valor 1.0.",
                ),
                preg(
                    "Para explorar la eficacia de un fármaco, una revisión evalúa un control negativo de desenlace (fractura por accidente vehicular) dentro de la misma cohorte ajustada y descubre un HR protector de 0.74 (p = 0.002). ¿Qué concluyes?",
                    [
                        "El fármaco posee un beneficio pleiotrópico inesperado contra traumatismos",
                        "Existe evidencia empírica de confusión residual severa (como efecto usuario sano) o sesgo de medición no controlado",
                        "El ajuste por puntaje de propensión alcanzó intercambiabilidad perfecta",
                        "El tamaño muestral es insuficiente para interpretar el desenlace primario",
                    ],
                    1,
                    "Los controles negativos sin plausibilidad biológica deben resultar nulos; un efecto protector significativo denuncia sesgos residuales activos en el diseño.",
                ),
                preg(
                    "Al evaluar un metaanálisis en red sobre tres tratamientos biológicos en artritis reumatoide, detectas mediante node-splitting una discrepancia significativa (p = 0.008) entre la evidencia directa e indirecta en la comparación A vs B. ¿Cómo debe procederse?",
                    [
                        "Reportar el efecto combinado ignorando la discrepancia porque el SUCRA supera 85 %",
                        "Investigar causas clínicas/metodológicas de incoherencia (modificadores de efecto, dosis, sesgo) y disminuir la confianza del contraste según CINeMA",
                        "Duplicar los estudios del bucle para estrechar artificialmente el intervalo de confianza",
                        "Eliminar el comparador placebo de toda la literatura previa",
                    ],
                    1,
                    "La incoherencia local significativa cuestiona la transitividad; exige revisión etiológica y degradación de la certeza en CINeMA antes de concluir.",
                ),
                preg(
                    "Una metarregresión observa que los ensayos donde la edad promedio era mayor a 70 años tuvieron menor eficacia de un fármaco y el autor concluye que 'el fármaco no funciona en pacientes mayores de 70 años'. ¿Qué error lógico comete?",
                    [
                        "Falacia ecológica al inferir efectos a nivel individual a partir de promedios agregados de estudio",
                        "Sesgo de colisionador por usar datos pareados",
                        "Violación de positividad por recorte de pesos IPTW",
                        "Error de tipo II por exceso de nodos en el spline cúbico",
                    ],
                    0,
                    "La relación entre el promedio de edad de un estudio y el tamaño de efecto global puede confundirse con otras variables a nivel de ensayo (falacia ecológica).",
                ),
            ],
            "caso": {
                "titulo": "Sesión metodológica R4: rescatando un análisis IPTW y evaluando un NMA",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un residente presenta un borrador que evalúa corticoides tempranos en neumonía grave mediante IPTW. En la tabla ponderada, el choque séptico tiene SMD = 0.28 y dos pacientes tienen pesos de 52 y 46. El autor asegura que 'todo está listo porque la p del HR es 0.018'. ¿Qué le indicas primero?",
                        "opciones": [
                            {"t": "Que la p = 0.018 valida automáticamente el balance y puede enviar el manuscrito", "ok": False, "ir": "n1", "fb": "Incorrecto: un valor de p significativo no corrige desequilibrios residuales graves ni pesos extremos."},
                            {"t": "Detener la interpretación causal, reespecificar el modelo de PS hasta lograr SMD <0.10 en todas las covariables y evaluar pesos estabilizados, soporte común o overlap weights", "ok": True, "ir": "n2", "fb": "Correcto: exigiste cumplimiento real de balance y positividad antes de leer el efecto estimado."},
                            {"t": "Eliminar la covariable de choque séptico del modelo para que desaparezca el SMD alto", "ok": False, "ir": "n1", "fb": "Omitir un confusor crítico como choque séptico empeora dramáticamente el sesgo por indicación."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras corregir el modelo se logra SMD máximo de 0.07 y se obtiene RR = 0.82 (IC 95 %: 0.70–0.96). Además, 18 % de los pacientes perdieron seguimiento en forma diferencial. ¿Qué par de análisis de sensibilidad solicitas para fortalecer la credibilidad?",
                        "opciones": [
                            {"t": "Calcular el E-value (puntual y del límite 0.96) para confusión no medida y realizar imputación múltiple con tipping-point para datos faltantes MNAR", "ok": True, "ir": "n3", "fb": "Excelente: cuantificas simultáneamente vulnerabilidad a confusión oculta y pérdida de seguimiento no aleatoria."},
                            {"t": "Reemplazar el RR por un gráfico de barras y repetir una prueba t de Student", "ok": False, "ir": "n2", "fb": "Una prueba t simplifica en exceso y no evalúa confusión oculta ni datos faltantes."},
                            {"t": "Hacer análisis stepwise con 30 variables de laboratorio hasta bajar el valor de p", "ok": False, "ir": "n2", "fb": "El p-hacking con stepwise degrada la validez y no aborda los sesgos estructurales."},
                        ],
                    },
                    "n3": {
                        "texto": "Finalmente, el jefe de servicio pregunta si adoptar una terapia nueva que lidera un metaanálisis en red publicado con SUCRA = 91 %, pero con un único ensayo pequeño indirecto, intervalo de confianza muy amplio y certeza 'baja' en CINeMA. ¿Cuál es tu recomendación?",
                        "opciones": [
                            {"t": "Adoptarla de inmediato porque cualquier SUCRA mayor a 90 % demuestra eficacia definitiva", "ok": False, "ir": "n3", "fb": "Error clásico: SUCRA alto sin certeza alta puede reflejar imprecisión y sesgo de un solo estudio pequeño."},
                            {"t": "Explicar que el SUCRA sin respaldo de precisión ni certeza CINeMA es inestable, presentar riesgos absolutos y mantener el comparador con certeza moderada-alta hasta nueva evidencia directa", "ok": True, "ir": "fin", "fb": "Razonamiento experto de R4: integraste jerarquía estadística, incertidumbre real y traducción prudente a la cama del paciente."},
                            {"t": "Prohibir los metaanálisis en red en el hospital porque siempre carecen de utilidad", "ok": False, "ir": "n3", "fb": "El NMA bien ejecutado y auditado con CINeMA es una herramienta valiosa; lo incorrecto es malinterpretar su ranking."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Análisis bioestadístico concluido con nivel de especialidad superior. Auditaste balance real en IPTW, protegiste el estudio frente a sesgos no medidos y evitaste una decisión clínica prematura guiada solo por SUCRA.",
                    },
                },
            },
            "guias": [
                {"nombre": "Statistics in Medicine — Best practice for IPTW balance diagnostics (Austin & Stuart)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/26238958/"},
                {"nombre": "Annals of Internal Medicine — Sensitivity Analysis Introducing the E-Value (VanderWeele & Ding)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28693043/"},
                {"nombre": "PLOS Medicine — CINeMA: Confidence in Network Meta-Analysis (Nikolakopoulou et al.)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32243454/"},
                {"nombre": "Cochrane Handbook for Systematic Reviews of Interventions (Current Version)", "anio": 2024, "url": "https://training.cochrane.org/handbook/current"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b6-culminacion-defensa-tesis",
            "numero": 3,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Culminación y defensa de tesis de especialidad",
            "subtitulo": "Cierre reproducible de datos, análisis final sin spin, discusión crítica, limitaciones metodológicas y defensa ante jurado académico",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Congelación de base de datos, resultados con IC 95 %, discusión estructurada de sesgos y defensa oral ante jurado R4",
            "preguntaInicial": "Faltan tres semanas para defender tu tesis de Medicina Interna: el desenlace primario arrojó p = 0.08 con intervalo de confianza de 0.65 a 1.02, pero un subgrupo mostró p = 0.03 no preespecificado. ¿Cómo analizas, redactas y defiendes tus hallazgos con rigor y sin perder credibilidad ante un jurado exigente?",
            "resumen": {
                "intro": "La culminación de la tesis de especialidad marca la transición del médico residente al especialista capaz de generar y sustentar conocimiento propio bajo escrutinio académico formal. Muchos proyectos con datos hospitalarios valiosos fracasan en la recta final no por falta de esfuerzo clínico, sino por bases de datos desordenadas, análisis improvisados, sobreinterpretación de valores de p fronterizos o respuestas defensivas frente a los sinodales. Esta lección ofrece una guía práctica para cerrar tu base con trazabilidad, redactar resultados y limitaciones con madurez científica y defender tu trabajo con solvencia ejecutiva.",
                "secciones": [
                    {
                        "titulo": "Congelación de base de datos, control de calidad y análisis final reproducible",
                        "rotulos": [
                            "Diccionario y bitácora",
                            "Limpieza y outliers",
                            "Scripts trazables",
                            "Congelación de datos",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-defensa-tesis",
                            "Ruta crítica para el cierre auditable de tesis, redacción equilibrada y defensa sólida ante jurado académico.",
                        ),
                        "puntos": [
                            "Antes de ejecutar cualquier prueba estadística definitiva debe completarse la congelación formal de la base de datos (database lock). Esto requiere un diccionario de variables con unidades, rangos biológicamente plausibles, codificación de datos faltantes diferenciada (no aplicable versus perdido) y una bitácora de auditoría que registre cada corrección realizada frente al expediente fuente. Nunca se edita un archivo maestro en hoja de cálculo sin conservar intacta la versión cruda original.",
                            "La exploración inicial de calidad revisa duplicados de pacientes, coherencia cronológica (fecha de egreso igual o posterior a ingreso), proporciones de pérdida por variable y valores atípicos extremos. Un valor extremo no se elimina jamás por incomodidad estadística: primero se verifica si corresponde a un error de captura tipográfico (por ejemplo, potasio de 45 en vez de 4.5 mEq/L); si el dato es biológicamente real, se conserva y su impacto se evalúa mediante análisis de sensibilidad.",
                            "La reproducibilidad moderna exige abandonar procedimientos manuales irrepetibles y ejecutar todo el flujo analítico mediante scripts comentados en R, Stata, Python o sintaxis guardada de SPSS. De este modo, si un sinodal solicita recalcular una tabla excluyendo diez pacientes o estratificando por sexo durante las revisiones previas, el equipo obtiene resultados exactos en segundos sin errores de copiado manual ni inconsistencias entre texto y tablas.",
                            "El diagrama de flujo de participantes debe construirse antes de analizar los desenlaces, registrando cuántos expedientes fueron tamizados, excluidos por cada criterio específico, analizados efectivamente y perdidos durante el seguimiento. Mantener concordancia aritmética exacta entre el resumen, el diagrama de flujo, la tabla descriptiva y los resultados multivariables es el primer filtro de confiabilidad que inspecciona cualquier jurado académico experimentado.",
                        ],
                    },
                    {
                        "titulo": "Presentación sobria de resultados: estimaciones, intervalos de confianza y cero spin",
                        "rotulos": [
                            "Desenlace primario",
                            "IC 95 % sobre p",
                            "Tablas sin redundancia",
                            "Detección de spin",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-tesis-defensa-redaccion",
                            "Integración visual entre análisis final reproducible, estructura de discusión crítica y estrategia de defensa oral.",
                        ),
                        "puntos": [
                            "La presentación de resultados sigue un orden narrativo estricto: descripción de la muestra y flujo de selección, características basales comparativas (Tabla 1), respuesta directa al objetivo primario, desenlaces secundarios preespecificados y finalmente análisis exploratorios o de sensibilidad claramente rotulados como tales. No deben incluirse interpretaciones fisiopatológicas ni juicios de valor en la sección de resultados; esa función corresponde exclusivamente a la discusión.",
                            "Una tesis de nivel R4 supera la obsesión dicotómica de 'significativo versus no significativo' y reporta siempre medidas de tamaño del efecto (OR, RR, HR, diferencia de medias o proporciones) acompañadas de intervalos de confianza del 95 % y valores exactos de p (salvo <0.001). Un resultado de HR 0.81 con IC 95 % de 0.65 a 1.02 y p = 0.07 no demuestra 'ausencia de efecto', sino compatibilidad con un beneficio clínicamente relevante e imprecisión muestral.",
                            "Las tablas y figuras deben complementarse sin duplicar exactamente las mismas cifras. En estudios observacionales, recuerda evitar valores de p en la Tabla 1 basal si solo deseas describir diferencias de magnitud clínica o balance; y reserva los gráficos (forest plot, curvas de Kaplan-Meier con tabla de sujetos en riesgo al pie, diagramas de flujo) para hallazgos complejos que resultan difíciles de asimilar en prosa.",
                            "Se denomina 'spin' a cualquier maniobra retórica que distorsiona los hallazgos para hacerlos parecer más positivos que los datos reales: destacar como titular un subgrupo con p = 0.03 cuando el desenlace primario resultó nulo, usar expresiones como 'tendencia casi significativa' o recomendar cambios terapéuticos a partir de estudios exploratorios. Eliminar el spin fortalece drásticamente tu autoridad ética y científica frente al jurado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tu tesis evaluó mortalidad hospitalaria (desenlace primario: OR 0.78, IC 95 %: 0.56–1.09, p = 0.14) y en uno de seis subgrupos no preespecificados (mujeres >70 años) halló OR 0.49 (p = 0.03). ¿Cómo redactas la conclusión correcta?",
                            "respuesta": "Reconoce primero que el desenlace primario no alcanzó significancia estadística aunque el IC 95 % resulta compatible con posible beneficio o daño leve (imprecisión). Presenta el hallazgo del subgrupo únicamente como exploratorio y generador de hipótesis sujeto a multiplicidad y validación prospectiva, nunca como eficacia demostrada.",
                        },
                    },
                    {
                        "titulo": "Discusión crítica estructurada: síntesis, mecanismos y contraste literario",
                        "rotulos": [
                            "Cinco párrafos guía",
                            "Mecanismo y contexto",
                            "Literatura divergente",
                            "Implicación clínica",
                        ],
                        "puntos": [
                            "La estructura más efectiva para una discusión académica sigue la secuencia clásica de cinco movimientos: resumen conciso del hallazgo principal en un solo párrafo sin repetir cifras exhaustivas; explicación de mecanismos fisiopatológicos o contextuales; comparación crítica con literatura nacional e internacional señalando acuerdos y discordancias; análisis honesto de fortalezas y limitaciones; y cierre con implicaciones clínicas prudentes y preguntas futuras concretas.",
                            "Al contrastar tus resultados con series previas publicadas, evita enumerar estudios en fila tipo lista bibliográfica. Agrupa la evidencia según población, definición operativa de desenlace o sistema de salud y explica por qué tu hospital pudo arrojar cifras distintas: mayor gravedad basal, menor disponibilidad tecnológica, tiempo de referencia prolongado o diferencias en adherencia terapéutica local.",
                            "Un error frecuente en tesis de residencia es exagerar la aplicabilidad general de un estudio monocéntrico de tercer nivel. Delimita con precisión a qué pacientes reales podrían trasladarse tus resultados —por ejemplo, adultos hospitalizados con características demográficas y acceso diagnóstico similares— y diferencia entre validez interna (confiabilidad en tu muestra) y validez externa (capacidad de generalización a otras instituciones).",
                            "Diferencia nítidamente entre significancia estadística y relevancia clínica mínima. En cohortes grandes, una reducción de presión arterial sistólica de 1.5 mmHg puede arrojar p <0.0001 sin justificar un cambio de protocolo; inversamente, en una enfermedad rara, una tendencia consistente con intervalo amplio puede resultar altamente informativa si su magnitud clínica supera la diferencia mínima importante y se integra en futuros metaanálisis.",
                        ],
                    },
                    {
                        "titulo": "Análisis honesto de limitaciones metodológicas y dirección del sesgo",
                        "rotulos": [
                            "Sesgo y dirección",
                            "No excusas genéricas",
                            "Mitigación ejecutada",
                            "Fortalezas reales",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-defensa-tesis",
                            "Evaluación madura de limitaciones: fuente del sesgo, magnitud probable, dirección hacia o lejos del nulo y mitigación.",
                        ),
                        "puntos": [
                            "La mayoría de los tesistas escriben un catálogo superficial y genérico como 'el estudio tuvo muestra pequeña y diseño retrospectivo', lo cual frustra al jurado porque omite analizar qué consecuencias concretas provocan esas debilidades. El estándar académico exige abordar cada limitación en tres pasos: identificar el sesgo específico, estimar su dirección más probable (hacia el nulo o alejándolo del nulo) y describir qué se hizo para mitigarlo.",
                            "Por ejemplo, si utilizaste una prueba diagnóstica con baja sensibilidad aplicada por igual en expuestos y no expuestos (error de clasificación no diferencial), debes explicar que este sesgo tiende habitualmente a atenuar la asociación hacia la nulidad, por lo que el efecto verdadero podría incluso ser ligeramente mayor. En contraste, el registro más minucioso de complicaciones en el grupo tratado genera sesgo diferencial que infla artificialmente el riesgo.",
                            "También conviene detallar el potencial sesgo de confusión residual identificando variables concretas ausentes en el expediente clínico —como estado socioeconómico, fragilidad geriátrica, tabaquismo cuantitativo o automedicación previa—, en lugar de usar la frase vaga 'pueden existir otros factores'. Señalar qué variables faltaron demuestra conocimiento clínico profundo del fenómeno investigado y orienta directamente cómo mejorar el siguiente protocolo.",
                            "Equilibra el apartado destacando tus fortalezas metodológicas concretas sin soberbia: tamaño muestral relevante en un centro de referencia latinoamericano, adjudicación estandarizada de variables con concordancia verificada, uso de modelos ajustados preespecificados, análisis de sensibilidad coherentes o tasa mínima de datos perdidos. Esto permite al lector ponderar de forma justa la validez neta del trabajo.",
                        ],
                    },
                    {
                        "titulo": "Arquitectura de la defensa oral y comunicación ejecutiva de resultados",
                        "rotulos": [
                            "Guion de 15 minutos",
                            "Diapositivas limpias",
                            "Ritmo y dominio",
                            "Mensajes ancla",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-tesis-defensa-redaccion",
                            "Estrategia visual de presentación oral ante sínodo: síntesis de diapositivas, gráficos clave y gestión del tiempo.",
                        ),
                        "puntos": [
                            "Una defensa de especialidad típica dispone de 15 a 20 minutos efectivos. Distribuye el tiempo estratégicamente: 10 % para justificación y pregunta PICO/PECO, 25 % para diseño y metodología (mostrando el cálculo muestral y flujo de análisis), 35 % para resultados clave con gráficos claros, 20 % para discusión y limitaciones, y 10 % para conclusiones ejecutivas estrictamente alineadas con los objetivos planteados.",
                            "Cada diapositiva debe funcionar como soporte visual, jamás como teleprompter saturado de párrafos ilegibles. Usa una idea central por lámina, máximo 25–30 palabras de texto, títulos declarativos que resuman el hallazgo (por ejemplo, 'El retraso >6 h duplicó la mortalidad ajustada' en vez de 'Tabla 3'), tablas depuradas resaltando la cifra crítica y gráficos de alta resolución con ejes rotulados y escalas claras.",
                            "Proyectar las diapositivas ante un cronómetro durante al menos tres ensayos completos —idealmente uno frente a colegas críticos— elimina muletillas, detecta desbordes de tiempo y te permite memorizar los valores cardinales (tamaño muestral, estimación primaria, IC 95 %, p exacta y principales predictores) sin leer la pantalla ni dar la espalda al sínodo.",
                            "Prepara un apéndice de respaldo ('diapositivas ocultas') al final del archivo con detalles técnicos previstos: cálculo completo de tamaño muestral, supuestos de normalidad o riesgos proporcionales, matriz de datos faltantes, análisis por subgrupos y comparaciones alternativas. Mostrar instantáneamente la evidencia solicitada durante las preguntas transmite preparación excepcional y calma bajo presión.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante tu defensa de 15 minutos notas al minuto 11 que aún te faltan 6 diapositivas de tablas secundarias antes de llegar a discusión y conclusiones. ¿Qué haces para preservar el impacto de tu defensa?",
                            "respuesta": "Resume verbalmente en una frase los resultados secundarios sin leer fila por fila, avanza directamente a la figura integradora, a la discusión de limitaciones y a las conclusiones finales. Deja el detalle secundario disponible como respaldo para la ronda de preguntas del sínodo.",
                        },
                    },
                    {
                        "titulo": "Manejo profesional de preguntas difíciles del jurado y transición a manuscrito",
                        "rotulos": [
                            "Método de respuesta",
                            "Preguntas hostiles",
                            "Alcance de datos",
                            "De tesis a artículo",
                        ],
                        "puntos": [
                            "Ante cada pregunta del jurado emplea una secuencia de tres tiempos: escucha completa sin interrumpir ni adoptar postura defensiva; reconoce el valor metodológico de la observación; y responde de forma directa, breve y sustentada en tus datos o literatura vigente. Si desconoces un dato específico, admítelo con honestidad y explica cómo podría verificarse o incorporarse en la versión final en lugar de improvisar cifras.",
                            "Las objeciones más recurrentes del jurado de Medicina Interna se agrupan en cinco temas: justificación del tamaño muestral y poder estadístico post hoc (recuerda que el poder observado es una función redundante del valor de p y conviene remitirse al IC 95 %), elección de covariables de ajuste, posibles confusores no medidos, aplicabilidad en el hospital real y coherencia entre conclusión y objetivo primario.",
                            "Frente a un cuestionamiento intenso sobre una limitación real del estudio, nunca minimices el defecto ni culpes a los expedientes o al tutor. Responde demostrando dominio: confirma la limitación, especifica en qué dirección pudo mover la estimación y señala cómo acotaste tus conclusiones exactamente hasta donde los datos permiten sostenerlas.",
                            "Finalmente, una tesis no debe morir encuadernada en el archivo universitario. Aprovecha el impulso del cierre para condensar el documento de 80 páginas en un manuscrito conciso de 3,000 a 3,500 palabras ajustado a STROBE o CONSORT, verifica con tu comité los criterios de autoría y define el cronograma de envío a una revista indexada en los siguientes 60 a 90 días posteriores al grado.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía de cierre y defensa de tesis de especialidad",
                    "columnas": ["Etapa", "Entregable crítico", "Error frecuente a evitar"],
                    "filas": [
                        ["Cierre de base", "Diccionario + bitácora + script reproducible", "Editar Excel maestro sin copia cruda"],
                        ["Resultados", "Estimación + IC 95 % + p exacta", "Dicotomizar en 'significativo/no' o hacer spin"],
                        ["Limitaciones", "Tipo de sesgo + dirección + mitigación", "Escribir excusas vagas sin análisis causal"],
                        ["Defensa oral", "15 min + títulos declarativos + backup", "Leer párrafos densos y pasarse del tiempo"],
                        ["Preguntas", "Validar + evidencia directa + límite real", "Actitud defensiva o inventar cifras"],
                    ],
                },
                "banderas_rojas": [
                    "Presentar inconsistencias aritméticas entre el diagrama de flujo de selección, la Tabla 1 y las cifras narradas en el texto principal.",
                    "Recalcular poder estadístico post hoc para intentar justificar un desenlace primario no significativo en lugar de interpretar el intervalo de confianza del 95 %.",
                    "Destacar un análisis de subgrupo no preespecificado como conclusión principal de la tesis ('spin').",
                    "Improvisar datos, p-values o citas bibliográficas frente a preguntas complejas del sínodo en lugar de responder con rigor y transparencia.",
                ],
                "perlas": [
                    "Congelar la base de datos y correr todo desde un script auditable ahorra días de correcciones y blinda tus tablas frente a errores humanos.",
                    "El jurado perdona una muestra modesta; rara vez perdona sobreinterpretar hallazgos débiles o esconder limitaciones evidentes.",
                    "Analizar la dirección probable del sesgo (hacia o lejos del nulo) distingue instantáneamente una tesis sobresaliente de un reporte descriptivo.",
                    "Un archivo de diapositivas de respaldo ocultas resuelve con elegancia el 80 % de las preguntas técnicas del sínodo.",
                    "Convierte tu tesis en artículo indexado en los primeros tres meses tras titularte, cuando los datos y la literatura aún están frescos.",
                ],
            },
            "guion": {
                "entrada": "Hoy abordaremos la culminación y defensa de tu tesis de especialidad: cómo cerrar la base con reproducibilidad total, redactar resultados y limitaciones con madurez de R4 y dominar el examen de grado ante un jurado exigente.",
                "puentes": [
                    "Primero aseguraremos la integridad técnica mediante congelación de base de datos, auditoría de outliers y scripts completamente trazables.",
                    "A continuación revisaremos cómo reportar resultados sobrios priorizando intervalos de confianza y erradicando cualquier rastro de spin.",
                    "Estructuraremos una discusión crítica sólida capaz de explicar discrepancias frente a la literatura sin exagerar la validez externa.",
                    "Veremos cómo redactar limitaciones de nivel editorial precisando el sesgo, su dirección probable y las estrategias de mitigación.",
                    "Diseñaremos una defensa oral de 15 minutos con títulos declarativos, ritmo preciso y diapositivas ocultas de respaldo.",
                    "Cerraremos con el método profesional para responder preguntas difíciles del sínodo y transformar tu tesis en un artículo publicado.",
                ],
                "cierre": "Defender bien tu tesis no significa demostrar que tu estudio fue perfecto, sino probar que comprendes con absoluta claridad científica qué pueden y qué no pueden afirmar tus datos.",
            },
            "tarjetas": [
                card("¿Qué pasos integran una congelación formal de base de datos (database lock) previa al análisis final?", "Diccionario de variables, conservación intacta del archivo crudo, bitácora de auditoría de correcciones y validación de rangos y fechas coherentes."),
                card("¿Cómo debe manejarse un valor atípico extremo (outlier) detectado durante la limpieza de datos de una tesis?", "Verificar primero en el expediente fuente si es error de captura; si es un valor biológicamente real, conservarlo y evaluar su impacto con análisis de sensibilidad."),
                card("¿Qué se entiende por 'spin' al redactar los resultados o conclusiones de una tesis clínica?", "Estrategias retóricas que distorsionan hallazgos para aparentar mayor efecto positivo, como destacar un subgrupo exploratorio ante un desenlace primario nulo."),
                card("¿Por qué el cálculo de poder estadístico post hoc carece de utilidad interpretativa en un resultado negativo?", "Porque es una transformación matemática redundante del valor de p observado; la imprecisión real debe interpretarse directamente con el intervalo de confianza del 95 %."),
                card("¿Qué tres elementos deben acompañarse siempre al analizar una limitación metodológica en nivel R4?", "Identificación precisa del sesgo, dirección más probable de su efecto (hacia o lejos del nulo) y medidas aplicadas o futuras para mitigarlo."),
                card("¿En qué dirección suele sesgar el error de clasificación no diferencial de una exposición dicotómica?", "Típicamente atenúa la magnitud de la asociación estimada hacia el valor nulo (bias toward the null)."),
                card("¿Cuál es la distribución óptima del tiempo en una defensa oral de tesis de 15 a 20 minutos?", "Aproximadamente 10 % introducción/PICO, 25 % metodología, 35 % resultados clave, 20 % discusión/limitaciones y 10 % conclusiones ejecutivas."),
                card("¿Qué función cumplen los títulos declarativos en las diapositivas de una defensa de tesis?", "Comunican directamente el hallazgo principal de la lámina (en vez de etiquetas genéricas como 'Tabla 2'), facilitando comprensión inmediata del jurado."),
                card("¿Qué contenido debe incluir el apéndice de diapositivas ocultas de respaldo para la sesión de preguntas?", "Cálculo detallado de muestra, pruebas de supuestos del modelo, manejo de datos faltantes, análisis de sensibilidad y tablas secundarias completas."),
                card("¿Cuál es la diferencia fundamental entre validez interna y validez externa en la discusión de una tesis?", "Validez interna mide qué tan libre de sesgos está la inferencia en la muestra estudiada; validez externa evalúa si los hallazgos se generalizan a otras poblaciones."),
                card("¿Qué secuencia de tres pasos permite responder eficazmente a una objeción difícil del sinodal?", "Escuchar sin interrumpir, validar el mérito metodológico del punto y responder con evidencia directa y el alcance real de los datos."),
                card("¿Cuál es el error editorial más común al intentar convertir directamente una tesis en manuscrito científico?", "Mantener formato extenso y repeticiones innecesarias en lugar de condensar a 3,000–3,500 palabras bajo la guía EQUATOR correspondiente."),
            ],
            "preguntas": [
                preg(
                    "Durante la revisión previa de tu tesis, un sinodal pide confirmar los resultados excluyendo 8 pacientes con enfermedad renal estadio 5. ¿Qué práctica de cierre garantiza responder con precisión y sin errores en minutos?",
                    [
                        "Borrar manualmente las 8 filas en la hoja de cálculo maestra y recalcular de memoria",
                        "Ejecutar un script reproducible comentado desde la base cruda congelada, registrando el filtro como análisis de sensibilidad",
                        "Estimar el nuevo resultado reduciendo proporcionalmente el OR anterior",
                        "Negar el análisis alegando que la base no puede volver a leerse",
                    ],
                    1,
                    "La trazabilidad con código (R/Stata/Python) sobre una base cruda inmutable garantiza reproducibilidad exacta y respuesta inmediata al jurado.",
                ),
                preg(
                    "El desenlace primario de tu tesis (reingreso a 30 días) tuvo RR 0.85 (IC 95 %: 0.68–1.06, p = 0.15). ¿Cuál de las siguientes frases constituye una interpretación correcta libre de spin?",
                    [
                        "El protocolo demostró una clara tendencia significativa que obliga a adoptarlo en todo el hospital",
                        "El estudio probó definitivamente que la intervención no tiene ningún efecto biológico",
                        "No se demostró una diferencia estadísticamente significativa; el IC 95 % abarca desde una reducción clínicamente relevante (32 %) hasta un ligero incremento (6 %)",
                        "El poder post hoc bajo demuestra que la intervención funcionaría con 50 pacientes más",
                    ],
                    2,
                    "Describir el intervalo de confianza completo transmite simultáneamente ausencia de significancia y rango real de efectos compatibles sin distorsionar la evidencia.",
                ),
                preg(
                    "Al revisar los expedientes de tu estudio observacional, descubres que el cuestionario de adherencia tiene exactamente la misma tasa baja de sensibilidad en el grupo con desenlace y en el grupo sin desenlace. ¿Cómo explicas este sesgo en la sección de limitaciones?",
                    [
                        "Como un sesgo de clasificación no diferencial que probablemente atenúa la asociación observada hacia la nulidad",
                        "Como un error irrelevante que no modifica la magnitud ni el error estándar",
                        "Como un sesgo de selección que garantiza falsos positivos extremos",
                        "Como un sesgo de publicación imputable a las revistas indexadas",
                    ],
                    0,
                    "En variables dicotómicas, el error de clasificación no diferencial suele diluir la asociación estimada hacia el valor nulo.",
                ),
                preg(
                    "¿Cuál de las siguientes afirmaciones corresponde a la práctica moderna recomendada para la Tabla 1 de un ensayo clínico aleatorizado?",
                    [
                        "Incluir valores de p en cada variable basal y eliminar cualquier variable con p <0.05",
                        "Describir las características basales con medias/DE o medianas/RIC y porcentajes sin pruebas de hipótesis innecesarias sobre diferencias debidas al azar de aleatorización",
                        "Ordenar alfabéticamente todas las variables clínicas sin agrupar por dominio",
                        "Omitir comorbilidades basales para ahorrar espacio visual",
                    ],
                    1,
                    "En un ECA correctamente aleatorizado, cualquier diferencia basal ocurre por azar; usar pruebas de hipótesis en la Tabla 1 carece de sustento inferencial.",
                ),
                preg(
                    "En una defensa de tesis de especialidad, un sinodal afirma que tu estudio monocéntrico de un hospital de tercer nivel 'no sirve para nada porque no es multicéntrico'. ¿Cuál es la respuesta académica más sólida?",
                    [
                        "Discutir el tono del sinodal y afirmar que los estudios monocéntricos siempre son superiores",
                        "Validar la observación sobre validez externa, precisar el contexto asistencial al que sí aplican los resultados y explicar los mecanismos que resguardan su validez interna como base para futuros estudios multicéntricos",
                        "Cambiar verbalmente el título del trabajo para presentarlo como un estudio nacional",
                        "Afirmar que el tamaño muestral pequeño garantiza representatividad universal",
                    ],
                    1,
                    "Separar validez interna y externa, reconocer el límite real y delimitar la aplicabilidad clínica refleja madurez académica ejemplar.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos representa la inconsistencia más grave en la auditoría inicial de una tesis clínica antes de la defensa?",
                    [
                        "Usar fuente sans-serif en vez de serif en las gráficas",
                        "Citar un artículo publicado hace tres años en el marco teórico",
                        "Discordancia numérica entre los pacientes analizados en el diagrama de flujo, la Tabla 1 y el modelo multivariable",
                        "Incluir un apéndice con el instrumento de recolección de datos",
                    ],
                    2,
                    "La incoherencia aritmética entre flujo, tablas y texto destruye instantáneamente la confianza del jurado en toda la base de datos.",
                ),
                preg(
                    "¿Qué estrategia es más recomendable al redactar la comparación de tus resultados con la literatura previa en la sección de Discusión?",
                    [
                        "Listar cronológicamente 20 artículos con sus resúmenes literales sin integrarlos",
                        "Sintetizar acuerdos y discrepancias explicando diferencias concretas en población, severidad, definición de desenlace y recursos locales",
                        "Citar únicamente estudios cuyos resultados coincidan exactamente con los propios",
                        "Copiar íntegramente los porcentajes de la sección de Resultados en cada párrafo",
                    ],
                    1,
                    "Una discusión madura compara críticamente la literatura y explica las fuentes biológicas o metodológicas de divergencia.",
                ),
                preg(
                    "Un sinodal pregunta por una variable confusora que no registraste en tu cohorte retrospectiva (p. ej. nivel de fragilidad geriátrica previa). ¿Qué respuesta refleja dominio metodológico R4?",
                    [
                        "Negar que la fragilidad pueda relacionarse con mortalidad en adultos mayores",
                        "Reconocerla como fuente específica de confusión residual, estimar en qué dirección podría sesgar la estimación y proponer medirla prospectivamente en un estudio ulterior",
                        "Inventar un porcentaje aproximado de pacientes frágiles para responder con seguridad",
                        "Asegurar que la regresión multivariable ajusta automáticamente también variables no medidas",
                    ],
                    1,
                    "Admitir un confusor no medido concreto, discutir su dirección y evitar prometer ajustes mágicos demuestra solvencia científica.",
                ),
            ],
            "caso": {
                "titulo": "Examen de grado R4: cerrando y defendiendo tu tesis bajo presión",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A dos semanas de tu defensa, descubres una cifra de potasio sérico de '54 mEq/L' en un paciente de tu base de datos y también notas que el desenlace primario resultó p = 0.09 (HR 0.76, IC 95 %: 0.55–1.05). ¿Qué haces primero?",
                        "opciones": [
                            {"t": "Borrar silenciosamente el caso del potasio y reescribir la conclusión para resaltar solo un subgrupo con p = 0.04", "ok": False, "ir": "n1", "fb": "Error doble: manipular datos sin verificación fuente y cometer spin destruyen la integridad de la tesis."},
                            {"t": "Auditar el expediente original para corregir si 54 fue error de captura (5.4 mEq/L) dejando trazabilidad en bitácora, y preparar la interpretación del desenlace primario basada en el IC 95 %", "ok": True, "ir": "n2", "fb": "Conducta impecable: aseguraste calidad documental antes de congelar la base y enfoque estadístico honesto."},
                            {"t": "Mantener el dato de 54 mEq/L sin revisar para no atrasar la impresión del empastado", "ok": False, "ir": "n1", "fb": "Un error tipográfico biológicamente imposible distorsiona medias y regresión y resta credibilidad ante el jurado."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante el ensayo general frente a tu tutor, notas que tu presentación tiene 34 diapositivas llenas de tablas completas y te toma 28 minutos cuando el reglamento concede 15. ¿Cómo la reestructuras?",
                        "opciones": [
                            {"t": "Hablar al doble de velocidad para alcanzar a leer todas las diapositivas en 15 minutos", "ok": False, "ir": "n2", "fb": "Hablar apresurado fatiga al jurado y vuelve incomprensibles los resultados centrales."},
                            {"t": "Reducir a ~15 láminas principales con títulos declarativos y gráficos clave (priorizando 35 % a resultados y 20 % a limitaciones), enviando las tablas secundarias a un apéndice oculto de respaldo", "ok": True, "ir": "n3", "fb": "Excelente diseño ejecutivo: claridad narrativa en tiempo exacto con soporte técnico instantáneo."},
                            {"t": "Eliminar por completo la metodología y las limitaciones para dejar espacio a la introducción histórica", "ok": False, "ir": "n2", "fb": "La metodología y las limitaciones son precisamente los dos apartados que más evalúa un sínodo de especialidad."},
                        ],
                    },
                    "n3": {
                        "texto": "En la defensa real, una sinodal pregunta por qué no calculaste poder post hoc ante p = 0.09 y si puedes asegurar que tu fármaco no funciona. ¿Cómo contestas?",
                        "opciones": [
                            {"t": "Agradecer la pregunta, explicar que el poder post hoc es redundante con p = 0.09 y señalar que el IC 95 % (0.55–1.05) no descarta un beneficio relevante sino que evidencia imprecisión compatible con efecto moderado o nulo", "ok": True, "ir": "fin", "fb": "Respuesta magistral digna de mención honorífica: dominio estadístico, serenidad y respeto académico."},
                            {"t": "Afirmar que p = 0.09 demuestra 'equivalencia absoluta' y que el estudio cerró el tema definitivamente", "ok": False, "ir": "n3", "fb": "Confundir no significancia con equivalencia es un error clásico en exámenes de grado."},
                            {"t": "Contestar que el tutor se encargó de toda la estadística y tú solo recolectaste los expedientes", "ok": False, "ir": "n3", "fb": "El sustentante responde integralmente por la metodología, el análisis y las conclusiones de su tesis."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Defensa aprobada con solvencia académica. Aseguraste reproducibilidad de datos, comunicaste incertidumbre sin spin y respondiste objeciones técnicas con serenidad y rigor.",
                    },
                },
            },
            "guias": [
                {"nombre": "EQUATOR Network — Portal global de guías para reporte transparente de investigación", "anio": 2025, "url": "https://www.equator-network.org/"},
                {"nombre": "WMA — Declaración de Helsinki (Actualización 2024)", "anio": 2024, "url": "https://www.wma.net/policies-post/wma-declaration-of-helsinki/"},
                {"nombre": "ICMJE — Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work", "anio": 2024, "url": "https://www.icmje.org/recommendations/"},
                {"nombre": "PLOS Medicine — STROBE Explanation and Elaboration (Vandenbroucke et al.)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/17938396/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b6-redaccion-cientifica-editorial",
            "numero": 4,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Redacción científica y proceso editorial",
            "subtitulo": "Guías CONSORT 2025, STROBE, PRISMA 2020 y CARE; selección de revistas indexadas, respuesta a revisores e integridad científica",
            "minutos": 22,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estándares CONSORT 2025/STROBE/PRISMA 2020/CARE, filtro contra revistas depredadoras, respuesta a revisores e integridad ICMJE/COPE",
            "preguntaInicial": "Tu manuscrito recibe una decisión editorial de 'revisiones mayores' con comentarios contradictorios de dos revisores; al mismo tiempo, te llega un correo ofreciendo publicarlo 'en 72 horas' con un factor de impacto desconocido: ¿cómo seleccionas revistas legítimas, respondes a los pares y blindas la integridad científica de tu publicación?",
            "resumen": {
                "intro": "Publicar investigación clínica en una revista arbitrada e indexada cierra el ciclo ético del conocimiento: una tesis guardada en un archivo no beneficia a ningún paciente. Sin embargo, el ecosistema editorial actual exige navegar con precisión las guías de reporte actualizadas —como CONSORT 2025, STROBE, PRISMA 2020 y CARE—, distinguir revistas indexadas de publicaciones depredadoras, negociar revisiones por pares con elegancia y cumplir estrictamente los estándares ICMJE y COPE de autoría, transparencia e inteligencia artificial. Esta lección te equipa para publicar con impacto real y reputación intacta.",
                "secciones": [
                    {
                        "titulo": "Estándares de reporte internacional: CONSORT 2025, STROBE, PRISMA 2020 y CARE",
                        "rotulos": [
                            "CONSORT 2025 (ECA)",
                            "STROBE (observacional)",
                            "PRISMA 2020 (RS/MA)",
                            "CARE (caso clínico)",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-consort-prisma-implementacion",
                            "Mapa integrador de guías de reporte EQUATOR (CONSORT, STROBE, PRISMA, CARE) y traducción al flujo editorial.",
                        ),
                        "puntos": [
                            "La actualización CONSORT 2025 —publicada simultáneamente en BMJ, JAMA, Lancet, Nature Medicine y PLOS Medicine— moderniza el reporte de ensayos clínicos aleatorizados mediante una lista de 30 ítems y una nueva sección dedicada a ciencia abierta (registro prospectivo, acceso a protocolo, plan estadístico, intercambio de datos y código). Además incorpora requisitos actualizados sobre participación de pacientes y público en el diseño, manejo estandarizado de daños y mayor claridad en el flujo de participantes por brazo desde el tamizaje hasta el análisis final.",
                            "STROBE abarca estudios observacionales de cohortes, casos y controles y transversales mediante 22 ítems esenciales (18 transversales y 4 específicos por diseño), exigiendo describir con nitidez criterios de elegibilidad, definición operativa de exposiciones y confusores, fuentes potenciales de sesgo, manejo explícito de datos faltantes y resultados crudos junto con estimaciones ajustadas. Conviene recordar que STROBE evalúa transparencia de reporte y no constituye una escala numérica de calidad metodológica; extensiones útiles incluyen RECORD para datos rutinarios electrónicos y TRIPOD+AI para modelos predictivos.",
                            "PRISMA 2020 establece 27 ítems y un diagrama de flujo renovado para revisiones sistemáticas y metaanálisis, obligando a incluir la estrategia exacta de búsqueda por base de datos, criterios de elegibilidad, proceso de selección duplicado, evaluación de riesgo de sesgo por estudio y certeza del conjunto mediante GRADE. También exige reportar cualquier desviación respecto al protocolo registrado previamente en PROSPERO o OSF, diferenciando claramente reportes excluidos por motivo específico y estudios todavía en curso o pendientes de clasificación.",
                            "Para los reportes de caso típicos de Medicina Interna, CARE estructura 13 ítems indispensables: título explícito con 'reporte de caso', cronología clínica visual (timeline), hallazgos diagnósticos y diferenciales evaluados, intervención terapéutica con seguimiento y adherencia, perspectiva del paciente y consentimiento informado escrito obligatorio para publicación. Las revistas de alto nivel suelen exigir que el caso aporte un mensaje diagnóstico o terapéutico novedoso y verificable, no únicamente una rareza epidemiológica carente de utilidad clínica para el lector.",
                        ],
                    },
                    {
                        "titulo": "Arquitectura IMRyD, carta de presentación y claridad editorial",
                        "rotulos": [
                            "Título y resumen",
                            "IMRyD disciplinado",
                            "Visuales y tablas",
                            "Cover letter estratégica",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-redaccion-consort",
                            "Flujo completo del manuscrito: cumplimiento EQUATOR, selección editorial legítima, revisión por pares e integridad COPE.",
                        ),
                        "puntos": [
                            "Un manuscrito se juzga en sus primeros noventa segundos mediante título, resumen estructurado y carta al editor. El título debe ser preciso, informativo y reflejar el diseño real (por ejemplo, 'estudio de cohorte multicéntrico') sin exagerar causalidad. El resumen concentra el hallazgo numérico principal con intervalo de confianza y concuerda exactamente con las cifras del texto y tablas.",
                            "En el formato IMRyD, la Introducción sigue una estructura de embudo breve de tres párrafos: qué se sabe, qué vacío específico persiste y cuál es el objetivo exacto. Métodos ofrece detalle suficiente para replicación externa; Resultados narra los hechos objetivos en pasado sin especular; y Discusión contextualiza el aporte con sobriedad científica sin extenderse en revisiones enciclopédicas de libro de texto.",
                            "La calidad de las figuras y tablas suele inclinar decisiones editoriales en manuscritos fronterizos. Cada tabla debe ser autoexplicativa con notas al pie definiendo siglas y pruebas estadísticas, evitando redundancia entre texto y matriz. Las figuras vectoriales o de alta resolución (>=300 dpi) con paletas accesibles para daltonismo proyectan rigor profesional desde la revisión inicial.",
                            "La carta de presentación (cover letter) no debe copiar el resumen literal: resume en tres párrafos por qué el estudio importa a los lectores específicos de esa revista, confirma originalidad sin envío simultáneo, resume el cumplimiento ético y de guías EQUATOR y declara conflictos de interés o preprints previos. Nunca menciones la revista equivocada por descuido al reenviar tras un rechazo.",
                        ],
                    },
                    {
                        "titulo": "Selección estratégica de revistas indexadas y defensa contra revistas depredadoras",
                        "rotulos": [
                            "Bases e índices reales",
                            "Métricas con contexto",
                            "Señales depredadoras",
                            "Preprints y acceso abierto",
                        ],
                        "puntos": [
                            "Antes de invertir semanas formateando un manuscrito, verifica si la revista se encuentra realmente indexada en bases confiables: MEDLINE/PubMed, Web of Science (JCR/SCIE), Scopus o SciELO/Redalyc para literatura regional de calidad. Evalúa tres factores de ajuste: alcance temático real (alcance de sus artículos publicados recientemente), tipo de artículo aceptado y audiencia clínica objetivo —un artículo sobre atención local en México puede tener mayor impacto práctico en una revista clínica regional indexada que quedar rechazado en serie.",
                            "Las métricas bibliométricas deben interpretarse con cautela: el Factor de Impacto (JCR) y el CiteScore (Scopus) miden el promedio de citas recientes de la revista, no la calidad individual de cada artículo, y son fuertemente sensibles a revisiones y guías clínicas. Los cuartiles (Q1–Q4) permiten comparar revistas dentro de la misma especialidad, mientras que la Declaración DORA advierte contra evaluar la carrera científica únicamente por el factor de impacto.",
                            "Las revistas depredadoras lucran con cargos por procesamiento de artículos (APC) sin revisión por pares genuina ni indexación rigurosa. Sus señales de alarma incluyen invitaciones halagadoras masivas desde correos genéricos, promesas de aceptación en días, factores de impacto inventados (como 'Global Impact Factor'), comités editoriales inexistentes o sin filiación verificable y sitios web llenos de errores ortográficos. Ante duda, aplica el filtro 'Think. Check. Submit.' y consulta el DOAJ.",
                            "Los servidores de preprints médicos (como medRxiv) permiten difundir resultados rápidamente y recibir retroalimentación comunitaria temprana, pero no sustituyen la revisión por pares ni deben presentarse como evidencia clínica definitiva sin advertir su estado preliminar. Verifica siempre la política específica de la revista objetivo sobre preprints, exenciones de APC para países de ingresos medios y licencias Creative Commons.",
                        ],
                        "ejercicio": {
                            "pregunta": "Recibes un correo que ofrece publicar tu tesis en una 'Revista Internacional de Medicina Avanzada' con revisión por pares garantizada en 5 días, Factor de Impacto 4.8 según 'Universal Index' y tarifa de 650 USD pagadera tras la aceptación inmediata. ¿Qué haces?",
                            "respuesta": "Descartar la oferta inmediatamente: reúne señales clásicas de revista depredadora (solicitación agresiva, revisión exprés imposible, métrica falsa no reconocida en JCR/Scopus y promesa de aceptación). Verifica cualquier opción legítima en PubMed/MEDLINE, DOAJ, JCR o Scopus mediante Think. Check. Submit.",
                        },
                    },
                    {
                        "titulo": "Gestión editorial y redacción de cartas de respuesta punto por punto a revisores",
                        "rotulos": [
                            "Decisiones editoriales",
                            "Estructura punto a punto",
                            "Revisor difícil/opuesto",
                            "Reenvío tras rechazo",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-redaccion-consort",
                            "Protocolo editorial para responder revisiones mayores: trazabilidad exacta, tono profesional y respaldo metodológico.",
                        ),
                        "puntos": [
                            "Las decisiones editoriales comprenden rechazo inmediato de escritorio (desk reject, habitual cuando falta ajuste de alcance o novedad), rechazo tras revisión, revisiones menores, revisiones mayores y aceptación. Una revisión mayor representa una señal sumamente positiva: significa que el editor considera el trabajo publicable si resuelves satisfactoriamente las objeciones técnicas dentro del plazo estipulado.",
                            "La respuesta exitosa sigue un formato impecable: breve agradecimiento profesional al editor y revisores, seguido de una tabla o documento numerado que transcribe literalmente cada comentario, ofrece una respuesta directa y cortés, explica qué modificación se realizó y cita con exactitud la página, línea y texto corregido entre comillas. Se entregan dos versiones del manuscrito: una con control de cambios visible y otra limpia.",
                            "Cuando un revisor solicita un cambio inviable o equivocado —o dos revisores se contradicen directamente—, jamás respondas con sarcasmo ni obediencia ciega que dañe el artículo. Explica respetuosamente el argumento metodológico respaldado por referencias o guías EQUATOR, muestra qué ajuste alternativo se ofrece (por ejemplo, añadir una nota explícita en limitaciones) y deja al editor como árbitro equilibrado del punto.",
                            "Si el manuscrito es rechazado tras revisión por pares, espera 48 horas para procesar la frustración antes de reenviarlo. Aprovecha los comentarios recibidos para robustecer el artículo antes de mandarlo a una segunda revista —pues existe alta probabilidad de compartir revisores en nichos especializados— y ajusta exhaustivamente el formato, referencias y carta de presentación al nuevo destino.",
                        ],
                        "ejercicio": {
                            "pregunta": "El revisor 1 pide eliminar la tabla de sensibilidad por brevedad y el revisor 2 exige ampliarla con detalles del modelo. ¿Cómo respondes sin entrar en conflicto ni incumplir límites de extensión?",
                            "respuesta": "Agradece ambas perspectivas y explica la solución de compromiso: resume en una frase el hallazgo clave de sensibilidad en el texto principal (respetando la concisión solicitada por el revisor 1) y traslada la tabla detallada completa al Material Suplementario en línea (satisfaciendo el rigor solicitado por el revisor 2).",
                        },
                    },
                    {
                        "titulo": "Autoría ICMJE, conflictos de interés, uso de IA y transparencia de datos",
                        "rotulos": [
                            "4 criterios ICMJE",
                            "Orden y contribuciones",
                            "Conflictos e IA",
                            "Datos y código abierto",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-tesis-defensa-redaccion",
                            "Estándares éticos del proceso de publicación: autoría legítima, ciencia abierta, declaración de IA y trazabilidad.",
                        ),
                        "puntos": [
                            "Conforme al Comité Internacional de Editores de Revistas Médicas (ICMJE), la autoría exige cumplir simultáneamente los cuatro criterios: contribución sustancial al concepto/diseño o adquisición/análisis/interpretación; redacción o revisión crítica intelectual; aprobación de la versión final; y responsabilidad integral sobre la exactitud del trabajo. Excluir a quien cumple todos (autoría fantasma) o incluir jefes sin aporte real (autoría honoraria o de regalo) constituye mala conducta editorial.",
                            "La taxonomía CRediT (Contributor Roles Taxonomy) complementa los criterios ICMJE asignando 14 roles transparentes —conceptualización, curación de datos, análisis formal, metodología, redacción original, supervisión, etc.—, reduciendo disputas frecuentes en servicios hospitalarios. Conviene acordar por escrito el orden de autores y el autor de correspondencia antes de iniciar la recolección de datos, nunca después de ver los resultados.",
                            "Todo autor debe declarar conflictos de interés financieros y no financieros (honorarios, financiamiento industrial, consultorías, patentes o posiciones institucionales) mediante el formulario estandarizado ICMJE. Respecto a inteligencia artificial generativa, las políticas internacionales coinciden: una herramienta de IA jamás puede listarse como autora por no poder asumir responsabilidad legal ni científica; su uso para edición lingüística o apoyo técnico debe declararse explícitamente y los autores responden por toda alucinación o cita inventada.",
                            "Las revistas líderes adoptan políticas crecientes de intercambio de datos (FAIR: localizables, accesibles, interoperables y reutilizables) mediante repositorios seguros y anonimizados conforme a normativa de privacidad. Incluir una declaración de disponibilidad de datos y código estadístico multiplica la credibilidad del manuscrito y acelera su reutilización responsable en futuras síntesis de evidencia.",
                        ],
                    },
                    {
                        "titulo": "Integridad científica y mala conducta editorial bajo el marco COPE",
                        "rotulos": [
                            "Falsificación y plagio",
                            "Salami y duplicación",
                            "Manipulación imagen",
                            "Corrección y retracto",
                        ],
                        "puntos": [
                            "El Committee on Publication Ethics (COPE) clasifica las faltas más graves en fabricación (inventar datos inexistentes), falsificación (manipular resultados, exclusiones o gráficas para alterar conclusiones) y plagio (apropiación de texto, ideas o figuras sin atribución). Incluso el autoplagio —reciclar párrafos idénticos propios sin citar ni justificar— infringe normas editoriales y suele ser detectado automáticamente por software antiplagio como iThenticate antes de llegar a revisión.",
                            "Otras prácticas indebidas frecuentes en entornos académicos incluyen la publicación redundante o duplicada (enviar el mismo estudio a dos revistas simultáneamente o publicarlo en dos idiomas sin permiso cruzado) y la publicación 'salami' (fragmentar artificialmente una sola cohorte en múltiples artículos mínimos para inflar productividad curricular). Estas conductas distorsionan la literatura y duplican pacientes en futuros metaanálisis.",
                            "La manipulación indebida de imágenes —duplicar bandas de Western blot, alterar contraste selectivamente o recortar microfotografías para ocultar hallazgos— constituye una causa creciente de retractaciones de alto perfil. Conservar los archivos originales crudos de laboratorio y radiología durante al menos cinco años permite responder con solvencia ante cualquier auditoría editorial posterior.",
                            "Cuando se detecta un error honesto tras la publicación que no invalida las conclusiones, COPE indica emitir una corrección (erratum/corrigendum). Si existen dudas serias aún en investigación se publica una expresión de preocupación; y cuando el error mayor o la mala conducta invalidan el hallazgo central se procede a la retractación pública permanente del artículo, preservando siempre el rastro histórico sin borrar el registro científico.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guías de reporte EQUATOR y controles editoriales clave",
                    "columnas": ["Guía / Marco", "Aplicación principal", "Requisito distintivo clave"],
                    "filas": [
                        ["CONSORT 2025", "Ensayos clínicos aleatorizados", "30 ítems + nueva sección de ciencia abierta"],
                        ["STROBE", "Cohortes, casos-controles, transversales", "22 ítems (18 comunes + 4 por diseño)"],
                        ["PRISMA 2020", "Revisiones sistemáticas y metaanálisis", "27 ítems + flujo renovado y búsqueda exacta"],
                        ["CARE", "Reportes de caso clínico", "13 ítems + timeline + consentimiento escrito"],
                        ["ICMJE / COPE", "Autoría, COI, IA y mala conducta", "4 criterios simultáneos; prohibida IA autora"],
                    ],
                },
                "banderas_rojas": [
                    "Enviar un manuscrito a una revista que promete aceptación garantizada o revisión por pares exprés en pocos días tras recibir invitación masiva por correo.",
                    "Incluir a una herramienta de inteligencia artificial como coautora o copiar referencias bibliográficas generadas por IA sin verificarlas en PubMed.",
                    "Fragmentar una cohorte única en múltiples artículos casi idénticos ('publicación salami') o enviar el mismo trabajo de forma simultánea a dos revistas.",
                    "Incluir autores honorarios por jerarquía administrativa o excluir residentes que aportaron diseño, análisis y redacción (incumplimiento ICMJE).",
                ],
                "perlas": [
                    "Selecciona la guía EQUATOR desde la fase de protocolo, no una noche antes de enviar el manuscrito a la revista.",
                    "Ante comentarios contradictorios de dos revisores, combina concisión en el texto principal con detalle completo en material suplementario.",
                    "La verificación en Think. Check. Submit. y DOAJ evita perder tu tesis en revistas depredadoras sin indexación real.",
                    "La decisión de 'revisiones mayores' suele ser la puerta más cercana a la aceptación si respondes punto por punto con rigor y cortesía.",
                    "Conserva siempre bases crudas, código y figuras originales durante años para respaldar cualquier auditoría de integridad COPE.",
                ],
            },
            "guion": {
                "entrada": "En esta cuarta lección recorreremos el camino editorial completo de un manuscrito médico: estándares EQUATOR actualizados, selección segura de revistas, negociación con revisores e integridad científica internacional.",
                "puentes": [
                    "Comencemos diferenciando cuándo y cómo aplicar CONSORT 2025, STROBE, PRISMA 2020 y CARE con rigor de autor experimentado.",
                    "Revisemos la arquitectura IMRyD, la calidad visual de tablas y figuras y la estrategia persuasiva de la carta de presentación.",
                    "Aprendamos a elegir revistas indexadas acordes a tu alcance y a detectar al instante las trampas de las publicaciones depredadoras.",
                    "Ahora construyamos una carta de respuesta punto por punto impecable incluso frente a revisores exigentes o contradictorios.",
                    "Clarifiquemos los cuatro criterios ICMJE de autoría, la taxonomía CRediT, los conflictos de interés y las reglas para declarar uso de IA.",
                    "Cerraremos revisando el marco COPE frente a falsificación, publicación salami, manipulación de imágenes y retractaciones.",
                ],
                "cierre": "Publicar en una revista arbitrada con total transparencia ética multiplica el alcance de tu investigación y protege para siempre tu credibilidad como especialista.",
            },
            "tarjetas": [
                card("¿Qué novedad estructural incorpora la actualización CONSORT 2025 para ensayos clínicos aleatorizados?", "Una lista reorganizada de 30 ítems que incluye una nueva sección dedicada a ciencia abierta (protocolo, registro, intercambio de datos y código)."),
                card("¿Cuántos ítems integran la lista STROBE y cuántos son específicos según el diseño observacional?", "22 ítems en total: 18 comunes para todos los diseños y 4 adaptados específicamente a cohortes, casos y controles o transversales."),
                card("¿Cuántos ítems exige PRISMA 2020 y qué detalle clave pide sobre la estrategia de búsqueda?", "27 ítems; exige reportar la cadena de búsqueda completa y exacta tal como se ejecutó en cada base de datos consultada."),
                card("¿Qué dos requisitos distintivos pide la guía CARE para publicar un reporte de caso clínico?", "Una línea de tiempo cronológica (timeline) del caso y el consentimiento informado escrito del paciente para publicación."),
                card("¿Qué señala la Declaración DORA respecto al uso del factor de impacto de las revistas?", "Desaconseja evaluar la calidad de un artículo individual o la trayectoria de un investigador exclusivamente por el factor de impacto de la revista."),
                card("¿Qué señales clásicas identifican a una revista depredadora mediante la verificación Think. Check. Submit.?", "Correos masivos halagadores, revisión exprés de días, métricas inventadas fuera de JCR/Scopus, comités dudosos y cobros poco transparentes."),
                card("¿Qué ventaja y qué precaución exige difundir un manuscrito en un servidor de preprints como medRxiv?", "Permite difusión rápida y retroalimentación temprana, pero carece aún de revisión por pares formal y no debe citarse como práctica definitiva."),
                card("¿Qué dos archivos del manuscrito deben adjuntarse junto con la carta punto por punto en una revisión mayor?", "Una copia con control de cambios marcado (resaltando ubicación exacta) y una copia limpia lista para edición."),
                card("¿Cuáles son los cuatro criterios simultáneos de autoría definidos por el ICMJE?", "Contribución sustancial, redacción o revisión crítica intelectual, aprobación final y responsabilidad integral sobre la exactitud del trabajo."),
                card("¿Qué establece el consenso editorial internacional respecto al uso de inteligencia artificial generativa en artículos?", "La IA nunca puede figurar como autora; su uso debe declararse transparentemente y los autores responden por toda exactitud y cita."),
                card("¿En qué consiste la mala conducta editorial denominada 'publicación salami'?", "Fragmentar indebidamente un solo estudio o cohorte en múltiples artículos mínimos para inflar el número de publicaciones curriculares."),
                card("Según COPE, ¿qué diferencia una corrección (corrigendum) de una retractación editorial?", "La corrección enmienda errores honestos que no invalidan las conclusiones; la retractación señala permanentemente fallas graves o fraude que invalidan el estudio."),
            ],
            "preguntas": [
                preg(
                    "Una revista te pide el flujo completo del ensayo clínico incluyendo una sección explícita de ciencia abierta y acceso a protocolo y código. ¿Qué guía de reporte actualizada estás aplicando?",
                    [
                        "CARE 2013",
                        "CONSORT 2025",
                        "TRIPOD 2015",
                        "SQUIRE 2.0",
                    ],
                    1,
                    "CONSORT 2025 (30 ítems) incorporó una nueva sección dedicada a ciencia abierta para reforzar transparencia y reproducibilidad en ECA.",
                ),
                preg(
                    "Un colega afirma que obtuvo '20 de 22 puntos en STROBE' y por tanto su estudio de cohorte está libre de sesgo. ¿Cuál es la aclaración correcta?",
                    [
                        "STROBE certifica automáticamente validez causal si se alcanzan >=18 puntos",
                        "STROBE es una guía de transparencia de reporte, no un instrumento de puntuación de calidad metodológica ni riesgo de sesgo",
                        "STROBE únicamente aplica a ensayos aleatorizados de fase III",
                        "Un estudio con 22 ítems STROBE no necesita evaluación ROBINS-I",
                    ],
                    1,
                    "Vandenbroucke y la iniciativa STROBE enfatizan que reportar transparentemente permite detectar defectos, no eliminarlos ni puntuar calidad.",
                ),
                preg(
                    "Un jefe de departamento que no participó en el diseño, análisis ni redacción crítica exige figurar como último autor solo por haber firmado el permiso administrativo del hospital. Según el ICMJE, ¿qué tipo de autoría es y cómo corresponde reconocerlo?",
                    [
                        "Autoría legítima obligatoria por jerarquía institucional",
                        "Autoría fantasma; debe ir como primer autor",
                        "Autoría honoraria o de regalo; no cumple los 4 criterios ICMJE y debe figurar únicamente en Agradecimientos",
                        "Autoría correspondiente automática",
                    ],
                    2,
                    "La autoría exige cumplir los cuatro criterios simultáneos; los apoyos exclusivamente administrativos se agradecen, no se acreditan como autoría.",
                ),
                preg(
                    "Utilizaste un modelo de lenguaje para mejorar la fluidez en inglés de tu discusión y verificar gramática. ¿Cuál es la conducta editorial correcta al enviar el manuscrito?",
                    [
                        "Listar la herramienta de IA como coautora en la página del título",
                        "Ocultarlo totalmente porque declarar apoyo lingüístico provoca rechazo automático",
                        "Declarar explícitamente su uso según política de la revista, revisar íntegramente el texto y verificar que no alteró datos ni inventó citas",
                        "Pedir a la IA que redacte el formulario ICMJE de conflictos de interés por sí misma",
                    ],
                    2,
                    "La IA no puede asumir responsabilidad autoral; su uso debe declararse con transparencia manteniendo verificación humana absoluta.",
                ),
                preg(
                    "¿Cuál de las siguientes prácticas constituye 'publicación salami' sancionada por los lineamientos COPE?",
                    [
                        "Publicar una revisión sistemática y luego un protocolo prospectivo independiente",
                        "Dividir una sola cohorte pequeña de 120 pacientes en tres artículos separados (uno para edad, otro para sexo y otro para urea) sin justificación científica distinta",
                        "Presentar resultados preliminares en un congreso nacional como póster antes de publicar el artículo completo",
                        "Publicar un análisis secundario prespecificado claramente identificado y que cita la publicación primaria",
                    ],
                    1,
                    "Fragmentar artificialmente resultados de un mismo conjunto de datos para multiplicar publicaciones distorsiona la síntesis de evidencia.",
                ),
                preg(
                    "Tras recibir una decisión de 'revisiones mayores', ¿qué acción reduce más la probabilidad de un rechazo posterior en la segunda ronda?",
                    [
                        "Responder brevemente 'todas las observaciones fueron atendidas' sin detallar cambios",
                        "Entregar respuesta punto por punto numerada con el texto exacto modificado, página/línea, tono respetuoso, copia con cambios marcados y copia limpia",
                        "Ignorar los comentarios del revisor que parecen más estrictos",
                        "Enviar el mismo manuscrito sin cambios a otra revista esperando mejores revisores",
                    ],
                    1,
                    "La trazabilidad exacta y el tono colaborativo facilitan la labor del editor y demuestran rigor en cada punto solicitado.",
                ),
                preg(
                    "Un autor descubre dos meses después de publicado su artículo un error honesto de trasposición en dos porcentajes de la Tabla 2 que no altera los OR ni las conclusiones clínicas. ¿Cuál es el procedimiento ético adecuado según COPE?",
                    [
                        "No hacer nada para evitar dañar la reputación del grupo",
                        "Solicitar una corrección formal (corrigendum) al editor de la revista para enmendar públicamente la tabla manteniendo transparencia",
                        "Exigir a la revista borrar el artículo sin dejar rastro en PubMed",
                        "Volver a enviar el artículo completo corregido como un nuevo manuscrito original",
                    ],
                    1,
                    "Los errores honestos que no invalidan el resultado principal se resuelven mediante una corrección formal publicada y vinculada al artículo.",
                ),
                preg(
                    "Al preparar una revisión sistemática siguiendo PRISMA 2020, ¿qué información sobre la búsqueda bibliográfica es obligatoria para garantizar reproducibilidad?",
                    [
                        "Solo mencionar los nombres de las bases consultadas sin palabras clave",
                        "Incluir la estrategia de búsqueda completa y exacta (términos MeSH, texto libre, operadores y filtros) al menos para cada base de datos utilizada",
                        "Publicar únicamente los artículos que coincidieron con la hipótesis inicial",
                        "Sustituir el diagrama de flujo por un párrafo narrativo aproximado",
                    ],
                    1,
                    "PRISMA 2020 exige reportar las cadenas completas de búsqueda por base de datos para que terceros puedan auditar y replicar la selección.",
                ),
            ],
            "caso": {
                "titulo": "Decisión editorial R4: integridad, revista legítima y revisión mayor",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Preparas la publicación de tu reporte de caso raro de vasculitis y tu cohorte de sepsis. El mismo día recibes un correo ofreciendo publicar tu cohorte en 4 días por 500 USD con un 'International Factor 6.1', y además un colega sugiere usar los datos crudos de la misma cohorte para sacar dos artículos casi iguales. ¿Cuál es tu postura?",
                        "opciones": [
                            {"t": "Aceptar la oferta exprés porque asegura publicación antes de graduarte y aprobar los dos artículos simultáneos", "ok": False, "ir": "n1", "fb": "Cometes dos errores graves: caer en revista depredadora y practicar publicación salami/duplicada."},
                            {"t": "Rechazar el correo depredador aplicando Think. Check. Submit. (PubMed/DOAJ/Scopus), mantener una sola publicación integral con STROBE y solicitar consentimiento escrito para el caso bajo CARE", "ok": True, "ir": "n2", "fb": "Excelente criterio editorial y ético desde el inicio."},
                            {"t": "Publicar ambos artículos primero en un blog personal y luego en la revista exprés", "ok": False, "ir": "n1", "fb": "No resuelve el fraude editorial de la revista depredadora ni la fragmentación injustificada."},
                        ],
                    },
                    "n2": {
                        "texto": "Al enviar la cohorte a una revista indexada real, obtienes 'revisiones mayores'. El revisor 1 cuestiona tu exclusión de pacientes con estancia <24 h (pide justificarla o hacer sensibilidad) y el revisor 2 considera excesivo mantener una tabla secundaria extensa en el cuerpo principal. ¿Cómo procedes?",
                        "opciones": [
                            {"t": "Ejecutar análisis de sensibilidad incluyendo estancias <24 h, trasladar la tabla extensa al material suplementario y entregar carta punto por punto con página/línea, copia marcada y copia limpia", "ok": True, "ir": "n3", "fb": "Respuesta editorial sobresaliente: atiendes el rigor causal del revisor 1 y la concisión del revisor 2 con total trazabilidad."},
                            {"t": "Responder que los revisores no entendieron el hospital y retirar el manuscrito indignado", "ok": False, "ir": "n2", "fb": "Rechazar una revisión mayor por orgullo desperdicia la oportunidad real de aceptación en una revista indexada."},
                            {"t": "Mover únicamente comas en el texto y reenviar sin correr ningún análisis adicional", "ok": False, "ir": "n2", "fb": "Ignorar solicitudes metodológicas razonables garantiza el rechazo en la segunda ronda."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes del envío final, tu jefe solicita incluir como coautor a un director administrativo que no leyó el borrador ni aportó al diseño, y un residente pregunta si pueden añadir la IA usada para pulir inglés como autora. ¿Cómo resuelves el cierre ICMJE?",
                        "opciones": [
                            {"t": "Aceptar a ambos para evitar fricciones internas", "ok": False, "ir": "n3", "fb": "Incumple gravemente las reglas ICMJE de autoría y transparencia de inteligencia artificial."},
                            {"t": "Incluir únicamente a quienes cumplen los 4 criterios ICMJE (reconociendo apoyo administrativo en Agradecimientos) y declarar el uso lingüístico de IA en el apartado correspondiente sin listarla como autora", "ok": True, "ir": "fin", "fb": "Cierre editorial impecable conforme a ICMJE y COPE."},
                            {"t": "Incluir solo al director y ocultar por completo el uso de IA", "ok": False, "ir": "n3", "fb": "Tanto la autoría honoraria como ocultar el uso de IA vulneran la integridad científica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Publicación aprobada con ética irreprochable. Elegiste una revista indexada real, superaste la revisión mayor con trazabilidad exacta y protegiste los criterios internacionales de autoría e integridad.",
                    },
                },
            },
            "guias": [
                {"nombre": "BMJ — CONSORT 2025 statement: updated guideline for reporting randomised trials (Hopewell et al.)", "anio": 2025, "url": "https://pubmed.ncbi.nlm.nih.gov/40228833/"},
                {"nombre": "EQUATOR Network — STROBE Reporting Guideline for Observational Studies", "anio": 2024, "url": "https://www.equator-network.org/reporting-guidelines/strobe/"},
                {"nombre": "BMJ — The PRISMA 2020 statement: updated guideline for reporting systematic reviews (Page et al.)", "anio": 2021, "url": "https://www.bmj.com/content/372/bmj.n71"},
                {"nombre": "CARE Statement — Case Report Guidelines", "anio": 2024, "url": "https://www.care-statement.org/"},
                {"nombre": "COPE — Committee on Publication Ethics Core Practices & Guidance", "anio": 2024, "url": "https://publicationethics.org/guidance"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b6-traduccion-conocimiento-practica",
            "numero": 5,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Traducción del conocimiento a la práctica clínica",
            "subtitulo": "Implementación de guías clínicas locales, GRADE-ADOLOPMENT, CFIR 2.0, RE-AIM y medicina basada en evidencia con recursos limitados",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "GRADE-ADOLOPMENT/EtD, ciencia de implementación CFIR 2.0 y RE-AIM, ciclos PDSA y MBE pragmática en recursos limitados",
            "preguntaInicial": "Tu hospital público adopta una guía europea de insuficiencia cardiaca que exige cuatro fármacos costosos y seguimiento biomarcador seriado, pero el cuadro básico carece de dos de ellos y las citas se dan cada cuatro meses: ¿cómo traduces esa evidencia en un protocolo local equitativo, factible y medible?",
            "resumen": {
                "intro": "Traducir evidencia científica en mejores desenlaces poblacionales exige mucho más que publicar un PDF o repetir guías internacionales en pase de visita. En promedio, la incorporación sostenida de una práctica probada tarda más de una década en consolidarse debido a barreras organizativas, desabasto de insumos, costos de bolsillo e inercia clínica. Esta última lección del bloque de investigación dota al internista R4 de las herramientas modernas de la ciencia de la implementación —GRADE-ADOLOPMENT, CFIR 2.0, RE-AIM y auditoría activa— para aterrizar medicina basada en evidencia en hospitales reales y escenarios con recursos limitados.",
                "secciones": [
                    {
                        "titulo": "Del conocimiento a la acción: brecha evidencia-práctica y ciencia de implementación",
                        "rotulos": [
                            "Marco KTA",
                            "Eficacia vs efectividad",
                            "Estrategias multifacéticas",
                            "Contexto hospitalario",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-traduccion-conocimiento",
                            "Arquitectura de traducción del conocimiento: adaptación local GRADE-ADOLOPMENT, diagnóstico CFIR 2.0 y evaluación RE-AIM.",
                        ),
                        "puntos": [
                            "El marco Knowledge-to-Action (KTA) divide la traducción del conocimiento en dos ciclos interdependientes: la creación de evidencia (investigación primaria, síntesis sistemáticas y herramientas de decisión) y el ciclo de acción (identificación del problema local, adaptación al contexto, diagnóstico de barreras, selección de intervenciones, monitoreo de uso, evaluación de desenlaces y sostenibilidad). Sin el ciclo de acción, la evidencia permanece encerrada en bibliotecas académicas y nunca reduce mortalidad, reingresos ni eventos adversos prevenibles en la hospitalización cotidiana.",
                            "La investigación clásica demuestra eficacia en condiciones altamente controladas; la ciencia de implementación estudia cómo lograr adopción fiel, aceptable y sostenible en entornos rutinarios complejos. Una herramienta metodológica clave son los diseños híbridos efectividad-implementación (tipos 1, 2 y 3 de Curran), que permiten medir simultáneamente desenlaces clínicos en el paciente y métricas operativas de implementación —como viabilidad, penetración y costo— evitando perder años adicionales entre demostrar eficacia y lograr uso clínico real.",
                            "Las revisiones sistemáticas demuestran que la difusión pasiva —enviar correos masivos, repartir trípticos impresos o dictar una sola clase magistral— produce cambios mínimos y efímeros en la conducta clínica. Las intervenciones exitosas combinan estrategias multifacéticas activas: recordatorios integrados al expediente electrónico, listas de verificación breves, líderes de opinión locales (champions), auditoría con retroalimentación continua y rediseño de flujos operativos que hagan que la decisión basada en evidencia resulte la opción más fácil por defecto.",
                            "El internista R4 desempeña un rol catalizador único como traductor bidireccional: comprende el rigor estadístico de los ensayos internacionales y, simultáneamente, conoce de primera mano el abasto real de farmacia, la carga de enfermería y las barreras socioculturales de los pacientes atendidos en su sede hospitalaria. Esta doble competencia permite negociar prioridades clínicas frente a dirección médica y comités de farmacia sustentando cada cambio con datos locales verificables.",
                        ],
                    },
                    {
                        "titulo": "Adaptación de guías clínicas locales: marcos ADAPTE y GRADE-ADOLOPMENT",
                        "rotulos": [
                            "Adoptar/Adaptar/Crear",
                            "Marcos GRADE EtD",
                            "AGREE II previo",
                            "Participación clave",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-consort-prisma-implementacion",
                            "Flujo estructurado de implementación: desde la guía internacional y marcos EtD hasta protocolos locales sostenibles.",
                        ),
                        "puntos": [
                            "Redactar una guía de práctica clínica completamente desde cero exige años de síntesis metodológica y recursos prohibitivos para un solo hospital. Por ello, los marcos internacionales como ADAPTE y GRADE-ADOLOPMENT ofrecen una ruta eficiente combinando tres decisiones explícitas para cada recomendación: adoptar (aplicarla intacta), adaptar (modificarla según epidemiología, abasto o costos locales) o desarrollar de novo cuando no exista guía previa confiable.",
                            "Antes de adaptar cualquier guía externa debe auditarse su rigor metodológico con el instrumento AGREE II (evaluando alcance, rigor del desarrollo, claridad, aplicabilidad e independencia editorial). Adoptar sin filtro una guía patrocinada por intereses comerciales o desprovista de búsqueda sistemática transparente simplemente importa sesgos a escala institucional.",
                            "El corazón de GRADE-ADOLOPMENT es el marco Evidence-to-Decision (EtD), que obliga al panel local a documentar transparentemente siete dimensiones más allá de la certeza de evidencia: magnitud de efectos deseables e indeseables, valores y preferencias de los pacientes, uso de recursos y costo-efectividad, impacto en equidad sanitaria, aceptabilidad por el equipo y factibilidad operativa real.",
                            "Un comité local legítimo integra voces diversas desde el inicio: Medicina Interna, enfermería, farmacia clínica, laboratorio, administración/compras, trabajo social y, cuando sea factible, representación de pacientes. Un protocolo impuesto unilateralmente por un solo servicio suele generar resistencia operativa y fracasa en el primer mes de transición de turnos.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico de barreras y facilitadores con CFIR 2.0 y Theoretical Domains",
                        "rotulos": [
                            "Cinco dominios CFIR",
                            "Entorno interno real",
                            "Determinantes conducta",
                            "Mapeo a estrategias",
                        ],
                        "puntos": [
                            "Implementar una solución sin diagnosticar antes las barreras reales equivale a prescribir antibióticos sin identificar el foco infeccioso. El Consolidated Framework for Implementation Research (CFIR 2.0) organiza sistemáticamente los determinantes del éxito en cinco dominios: características de la innovación, entorno externo (políticas, presupuesto, epidemiología), entorno interno (cultura, infraestructura, abasto), características de los individuos y proceso de implementación.",
                            "En hospitales públicos y privados latinoamericanos, las barreras más determinantes suelen alojarse en el entorno interno y externo: rotación semestral de médicos residentes, interoperabilidad deficiente del expediente clínico, desabasto intermitente de pruebas rápidas o fármacos y ausencia de métricas protegidas para calidad. Reconocerlos anticipadamente permite diseñar protocolos resistentes a la rotación de personal.",
                            "Mientras CFIR 2.0 mapea barreras organizacionales amplias, el Theoretical Domains Framework (TDF) profundiza en los frenos psicológicos del cambio individual —falta de destreza, percepción de autoeficacia, memoria/atención en guardias saturadas o normas sociales de pares—. Por ejemplo, el olvido de solicitar tromboprofilaxis no se resuelve con más conferencias sobre fisiopatología, sino con una alerta obligatoria o casilla precargada en la nota de ingreso.",
                            "Una matriz de mapeo vincula cada barrera identificada con una intervención específica (taxonomía ERIC): si falta conocimiento se aplica capacitación breve basada en casos; si falla la disponibilidad se optimiza inventario en piso; si existe inercia conductual se despliega auditoría con retroalimentación entre pares y soporte de decisión clínica en tiempo real.",
                        ],
                    },
                    {
                        "titulo": "Evaluación de impacto y sostenibilidad: marco RE-AIM, fidelidad y ciclos PDSA",
                        "rotulos": [
                            "Dimensiones RE-AIM",
                            "Indicadores proceso",
                            "Fidelidad vs adaptación",
                            "Ciclos rápidos PDSA",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b6-svg-traduccion-conocimiento",
                            "Monitoreo pragmático con RE-AIM, indicadores de proceso y ciclos iterativos PDSA para sostenibilidad real.",
                        ),
                        "puntos": [
                            "El éxito de un protocolo local no se mide por cuántos médicos asistieron a la sesión inaugural, sino mediante el marco RE-AIM: Reach (alcance: qué proporción de pacientes elegibles recibió la intervención), Effectiveness (efectividad real y seguridad en piso), Adoption (adopción: qué servicios y turnos participan), Implementation (fidelidad, costo y tiempo real) y Maintenance (mantenimiento sostenido más allá de seis meses). Complementariamente, la taxonomía de Proctor distingue aceptabilidad, idoneidad, factibilidad, costo de implementación, penetración y sostenibilidad.",
                            "Diferenciar entre indicadores de estructura (existencia del insumo), proceso (porcentaje de sepsis con hemocultivos y antibiótico oportuno) y desenlace (mortalidad ajustada, estancia o reingresos) permite detectar exactamente dónde se rompe la cadena de atención. Además conviene monitorear indicadores de equilibrio (balancing measures) para vigilar consecuencias no deseadas, como aumento de infecciones por Clostridioides difficile o eventos renales tras acelerar antibióticos empíricos de amplio espectro en urgencias saturadas.",
                            "En ciencia de implementación existe una tensión productiva entre fidelidad (mantener intactos los componentes esenciales que garantizan el efecto biológico) y adaptación contextual (flexibilizar logística periférica como formato de registro, horario o perfil profesional responsable). Nunca deben suprimirse los ingredientes nucleares de una intervención; solo se ajustan los mecanismos de entrega para encajar con los recursos locales, documentando explícitamente cada modificación mediante el marco FRAME para preservar trazabilidad científica.",
                            "Los ciclos Planear-Hacer-Estudiar-Actuar (PDSA) permiten pilotar cambios en una sola sala durante una o dos semanas antes de escalarlos a todo el hospital. Medir pequeñas pruebas iterativas reduce resistencia, detecta errores de diseño a bajo costo y aporta evidencia empírica propia que persuade incluso a los equipos más escépticos para consolidar la adopción institucional; cuando se evalúan formalmente estos proyectos para publicación, corresponde reportarlos bajo la guía SQUIRE 2.0.",
                        ],
                        "ejercicio": {
                            "pregunta": "Implantas una alerta electrónica para tromboprofilaxis en piso médico. En 3 meses la cobertura sube de 42 % a 85 % en el turno matutino, pero permanece en 38 % en urgencias nocturnas y aumentan los sangrados menores 0.4 %. ¿Cómo clasificas esos tres indicadores bajo RE-AIM?",
                            "respuesta": "El salto global de cobertura refleja Reach/Implementation; la brecha del turno nocturno evidencia problema de Adoption (desigualdad operativa entre turnos); y el sangrado menor funciona como métrica de seguridad/Effectiveness y balancing measure que exige revisar criterios de exclusión hemorrágica.",
                        },
                    },
                    {
                        "titulo": "Medicina basada en evidencia en escenarios de recursos limitados",
                        "rotulos": [
                            "Priorización por valor",
                            "Listas esenciales OMS",
                            "Equidad y bolsillo",
                            "Sustitución racional",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-consort-prisma-implementacion",
                            "Estrategias de alto valor y equidad para aplicar MBE cuando los recursos diagnósticos o farmacológicos son restringidos.",
                        ),
                        "puntos": [
                            "Practicar medicina basada en evidencia en recursos limitados no significa aceptar medicina de segunda categoría, sino maximizar salud ganada por cada peso invertido priorizando intervenciones con mayor beneficio absoluto y menor número necesario a tratar (NNT). Tratar hipertensión arterial, diabetes o profilaxis antitrombótica en pacientes de muy alto riesgo con genéricos bioequivalentes produce reducciones de mortalidad dramáticamente mayores por unidad presupuestal que financiar terapias marginales de alto costo.",
                            "La Lista Modelo de Medicamentos Esenciales y la Lista de Diagnósticos Esenciales de la Organización Mundial de la Salud constituyen referentes metodológicos de oro para orientar compras institucionales y protocolos escalonados. Cuando un fármaco de primera línea internacional resulta inaccesible, la adaptación local selecciona alternativas con evidencia comparativa de eficacia (generalmente con certeza moderada-alta), explicita la razón en el protocolo y define criterios claros para escalar cuando el insumo esté disponible.",
                            "El costo de bolsillo del paciente es una causa mayor de no adherencia y abandono terapéutico rara vez reflejada en ensayos europeos o norteamericanos. Preguntar activamente por capacidad de acceso continuo, simplificar posologías combinando dosis fijas o tabletas una vez al día y optar por alternativas eficaces de bajo costo protege tanto los resultados clínicos como la protección financiera familiar.",
                            "En contextos con capacidad limitada de laboratorio o imagen (por ejemplo, falta de procalcitonina, resonancia urgente o tomografía nocturna), la MBE pragmática potencia el uso de reglas de predicción clínica validadas, ultrasonido en punto de atención (POCUS) operado por personal capacitado y pruebas rápidas en sitio. Reducir estudios innecesarios de bajo rendimiento libera presupuesto crítico para atender oportunamente a quienes verdaderamente lo requieren.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tu hospital solo cuenta con enalapril, metoprolol succinato, espironolactona y furosemida en cuadro básico (sin ARNI ni SGLT2 disponibles en farmacia gratuita) para pacientes con insuficiencia cardiaca con FEVI reducida. ¿Cómo aplicas GRADE-ADOLOPMENT y MBE pragmática?",
                            "respuesta": "Adopta inmediatamente el uso optimizado y titulado de la terapia disponible de alto impacto en mortalidad (IECA + BB + ARM), educa en síntomas y diurético flexible, gestiona mediante farmacia y trabajo social la priorización escalonada de SGLT2 (genéricos/convenios) en los pacientes de mayor riesgo y documenta la barrera de acceso como brecha institucional medible.",
                        },
                    },
                    {
                        "titulo": "Desimplementación de prácticas de bajo valor y sostenibilidad del cambio",
                        "rotulos": [
                            "Elegir sabiamente",
                            "Inercia y cultura",
                            "Auditoría continua",
                            "Sostenibilidad real",
                        ],
                        "puntos": [
                            "La traducción del conocimiento tiene dos caras: implementar innovaciones de alto valor y desimplementar activamente prácticas rutinarias obsoletas o dañinas (Choosing Wisely). Ejemplos cotidianos en Medicina Interna incluyen radiografías de tórax diarias rutinarias en UCI, profilaxis de úlcera por estrés en pacientes sin riesgo, antibióticos para bacteriuria asintomática o transfusiones con hemoglobina mayor a 7 g/dL sin isquemia aguda.",
                            "Desimplementar suele ser psicológicamente más difícil que añadir un fármaco nuevo debido al sesgo de comisión ('hacer algo parece más seguro que observar'), temor médico-legal o hábitos heredados de tutores previos. Para revertirlo funcionan mejor las órdenes predeterminadas en sentido contrario (default de no pedir sin indicación clínica), justificación breve en el sistema electrónico y respaldo colegiado explícito del servicio.",
                            "La auditoría y retroalimentación (audit and feedback) logra sus mayores efectos cuando cumple cinco atributos demostrados por Cochrane: proviene de un par o supervisor respetado, se entrega de forma repetida (no una sola vez), se presenta tanto en formato verbal como escrito, establece metas específicas alcanzables y compara el desempeño con un referente realista acompañado de un plan de acción concreto.",
                            "Finalmente, ningún cambio sobrevive a una rotación de residentes si depende únicamente del entusiasmo heroico de una sola persona. Garantizar sostenibilidad (la 'M' de RE-AIM) exige institucionalizar el protocolo en la inducción semestral de nuevos ingresos, vincularlo a plantillas del expediente electrónico, asignar un responsable permanente y reevaluar anualmente su vigencia frente a nueva evidencia publicada.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas clave de traducción del conocimiento e implementación",
                    "columnas": ["Marco / Herramienta", "Propósito operativo", "Error frecuente a evitar"],
                    "filas": [
                        ["GRADE-ADOLOPMENT", "Adoptar, adaptar o crear con EtD", "Copiar guías sin evaluar costos ni abasto"],
                        ["AGREE II", "Evaluar calidad de guía externa", "Adaptar guías comerciales o sin rigor"],
                        ["CFIR 2.0 / TDF", "Diagnosticar barreras multinivel", "Imponer cambios sin entender el entorno"],
                        ["RE-AIM", "Evaluar alcance, adopción y mantenimiento", "Medir solo asistencia a la clase inicial"],
                        ["Desimplementación", "Retirar prácticas de bajo valor", "Confiar solo en PDF o correo pasivo"],
                    ],
                },
                "banderas_rojas": [
                    "Distribuir una guía internacional de 150 páginas por correo institucional esperando cambios automáticos de conducta clínica sin estrategias activas.",
                    "Prescribir fármacos de alto costo no cubiertos por el sistema sin verificar capacidad de pago continuo, precipitando abandono terapéutico agudo.",
                    "Escalar una intervención piloto a todo el hospital antes de probarla en ciclos PDSA ni evaluar posibles efectos adversos no deseados (balancing measures).",
                    "Asumir que una intervención de implementación falló porque la evidencia era mala, sin medir previamente fidelidad, alcance y adopción entre turnos.",
                ],
                "perlas": [
                    "GRADE-ADOLOPMENT evita reinventar la rueda: aprovecha síntesis rigurosas existentes y añade el juicio local de costo, equidad y factibilidad.",
                    "Las estrategias pasivas rara vez superan un efecto marginal; los cambios duraderos viven en el diseño del flujo operativo y el expediente electrónico.",
                    "Mide siempre indicadores de equilibrio (balancing measures) para detectar efectos secundarios organizativos antes de que se vuelvan crisis.",
                    "En recursos limitados, maximizar cobertura de terapias esenciales de bajo NNT salva más vidas que perseguir innovaciones marginales inalcanzables.",
                    "Desimplementar prácticas obsoletas libera tiempo clínico, reduce daño iatrogénico y financia intervenciones verdaderamente transformadoras.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de investigación de Medicina Interna R4 con el puente más importante de toda la especialidad: convertir la mejor evidencia publicada en resultados tangibles y equitativos para nuestros pacientes reales.",
                "puentes": [
                    "Iniciemos con el ciclo Knowledge-to-Action y por qué la difusión pasiva fracasa frente a estrategias multifacéticas activas.",
                    "Revisemos cómo auditar guías externas con AGREE II y adaptarlas rigurosamente mediante GRADE-ADOLOPMENT y marcos EtD.",
                    "Diagnostiquemos barreras organizacionales y conductuales reales utilizando CFIR 2.0 y el Theoretical Domains Framework.",
                    "Aprendamos a medir el éxito verdadero y la sostenibilidad mediante las cinco dimensiones RE-AIM y ciclos rápidos PDSA.",
                    "Abordemos la práctica pragmática de medicina basada en evidencia cuando el presupuesto, los fármacos o los estudios son limitados.",
                    "Concluyamos integrando desimplementación de prácticas de bajo valor y auditoría con retroalimentación continua.",
                ],
                "cierre": "La verdadera excelencia del internista R4 une rigor metodológico con pragmatismo compasivo: saber tanto diseñar un ensayo como hacer que una guía salve vidas en la guardia real con los recursos disponibles.",
            },
            "tarjetas": [
                card("¿Qué tres estrategias combina GRADE-ADOLOPMENT para elaborar recomendaciones locales de forma eficiente?", "Adoptar recomendaciones confiables intactas, adaptarlas al contexto local con marcos EtD o desarrollar recomendaciones de novo cuando sea necesario."),
                card("¿Qué criterios adicionales a la certeza de evidencia evalúa un marco Evidence-to-Decision (EtD) de GRADE?", "Balance beneficio-daño, valores y preferencias del paciente, uso de recursos/costos, impacto en equidad, aceptabilidad y factibilidad."),
                card("¿Para qué se emplea el instrumento AGREE II antes de adaptar una guía de práctica clínica internacional?", "Para evaluar la calidad metodológica, rigor de desarrollo, aplicabilidad e independencia editorial de la guía fuente."),
                card("¿Cuáles son los cinco dominios principales del marco consolidado CFIR 2.0 en ciencia de implementación?", "Innovación, entorno externo, entorno interno, características de los individuos y proceso de implementación."),
                card("¿Qué diferencia el foco de CFIR 2.0 frente al Theoretical Domains Framework (TDF)?", "CFIR 2.0 evalúa determinantes multinivel organizacionales; TDF profundiza en determinantes psicológicos y conductuales individuales del cambio."),
                card("¿Qué significan las cinco siglas del marco de evaluación RE-AIM?", "Reach (alcance), Effectiveness (efectividad/seguridad), Adoption (adopción), Implementation (fidelidad/costo) y Maintenance (mantenimiento sostenible)."),
                card("¿Qué es un indicador de equilibrio (balancing measure) al implementar un protocolo hospitalario?", "Una métrica diseñada para detectar consecuencias adversas no previstas en otras áreas del sistema tras acelerar una intervención."),
                card("¿Por qué fallan casi siempre las intervenciones basadas únicamente en difusión pasiva (PDFs o clases únicas)?", "Porque no modifican los flujos operativos, recordatorios ni incentivos reales en el punto de decisión clínica."),
                card("¿Qué distingue a la fidelidad frente a la adaptación contextual al implementar una guía clínica?", "La fidelidad preserva los ingredientes esenciales de eficacia; la adaptación ajusta mecanismos logísticos periféricos al entorno local."),
                card("¿Qué cinco atributos potencian la eficacia de la auditoría con retroalimentación según revisiones Cochrane?", "Entregada por un par/supervisor respetado, repetida, verbal y escrita, con metas claras alcanzables y plan de acción concreto."),
                card("¿Qué herramientas de la OMS guían la priorización pragmática en sistemas de salud con recursos limitados?", "La Lista Modelo de Medicamentos Esenciales y la Lista de Diagnósticos Esenciales, enfocadas en alto beneficio poblacional."),
                card("¿En qué consiste la desimplementación (de-implementation) en medicina basada en valor?", "Retirar activamente prácticas clínicas rutinarias de bajo valor, obsoletas o potencialmente dañinas para reducir iatrogenia y costos."),
            ],
            "preguntas": [
                preg(
                    "Un comité hospitalario quiere adaptar una guía europea para su unidad pública con presupuesto limitado, analizando no solo certeza GRADE sino costos, equidad, aceptabilidad y factibilidad. ¿Qué metodología está aplicando?",
                    [
                        "Metaanálisis en red sin ajuste de transitividad",
                        "GRADE-ADOLOPMENT con marcos Evidence-to-Decision (EtD)",
                        "Emulación retrospectiva de ensayo clínico diana",
                        "Análisis de sensibilidad tipping-point",
                    ],
                    1,
                    "GRADE-ADOLOPMENT integra marcos EtD para adoptar, adaptar o desarrollar recomendaciones contextualizadas y transparentes.",
                ),
                preg(
                    "Antes de invertir tiempo adaptando una guía externa encontrada en internet, ¿qué instrumento validado debe aplicarse para comprobar su rigor metodológico e independencia editorial?",
                    [
                        "AGREE II",
                        "Escala de Braden",
                        "Índice de Charlson",
                        "Criterios CARE",
                    ],
                    0,
                    "AGREE II es el estándar internacional para evaluar la calidad metodológica y transparencia de las guías de práctica clínica.",
                ),
                preg(
                    "Tras implementar una guía local de sepsis, el porcentaje de cumplimiento sube a 82 % en medicina interna pero permanece en 25 % en el turno nocturno de urgencias. Según el marco RE-AIM, ¿qué dimensión refleja primordialmente esta brecha?",
                    [
                        "Eficacia biológica del antibiótico",
                        "Adopción desigual entre entornos o equipos de atención",
                        "Validez interna del cálculo muestral histórico",
                        "Falta de declaración de autoría ICMJE",
                    ],
                    1,
                    "La adopción (Adoption) evalúa el grado de participación real entre los distintos servicios, turnos o profesionales elegibles.",
                ),
                preg(
                    "Para reducir infecciones urinarias asociadas a sonda, la jefatura distribuyó hace 6 meses un memorando por correo sin lograr cambio alguno. Desde la ciencia de implementación, ¿qué intervención combinada tiene mayor probabilidad de éxito sostenible?",
                    [
                        "Enviar el mismo memorando en letra más grande y en color rojo",
                        "Rediseñar la orden electrónica con criterio obligatorio, listas diarias de retiro lideradas por enfermería, champions locales y auditoría con retroalimentación",
                        "Dictar una conferencia anual opcional sobre microbiología básica",
                        "Sancionar únicamente a los médicos en formación del turno matutino",
                    ],
                    1,
                    "Las estrategias multifacéticas activas integradas en el flujo operativo superan consistentemente a cualquier difusión pasiva.",
                ),
                preg(
                    "Un programa de antibioticoterapia empírica acelerada en sepsis logra bajar el tiempo a primera dosis, pero simultáneamente duplica el uso innecesario de carbapenémicos en infecciones no graves. ¿Cómo se denomina al monitoreo de este efecto secundario no intencionado?",
                    [
                        "Sesgo de colisionador",
                        "Indicador de equilibrio (balancing measure)",
                        "Métrica de transitividad clínica",
                        "Efecto de diseño por conglomerados",
                    ],
                    1,
                    "Las balancing measures vigilan efectos colaterales no deseados provocados por cambios operativos dirigidos a mejorar otro indicador.",
                ),
                preg(
                    "En un hospital con recursos restringidos, se debe elegir entre financiar un fármaco innovador de altísimo costo con NNT = 95 en mortalidad o garantizar abasto continuo y gratuito de IECA + betabloqueador con NNT = 11 en población amplia. Desde la MBE con equidad, ¿cuál es la prioridad?",
                    [
                        "Priorizar el fármaco más reciente aunque solo cubra al 2 % de los pacientes",
                        "Asegurar cobertura universal de las intervenciones esenciales de alto impacto absoluto y menor NNT antes de expandir terapias marginales",
                        "Suspender ambos tratamientos por falta de ensayos locales propios",
                        "Trasladar el costo completo al bolsillo del paciente independientemente de su ingreso",
                    ],
                    1,
                    "Maximizar vida ganada y equidad con presupuestos finitos exige priorizar terapias esenciales de bajo NNT y costo-efectividad probada.",
                ),
                preg(
                    "¿Cuál es la barrera psicológica que explica por qué suele ser más difícil desimplementar radiografías de tórax diarias rutinarias en UCI que adoptar un nuevo antibiótico?",
                    [
                        "Sesgo de comisión y percepción errónea de que 'hacer más estudios siempre protege al paciente'",
                        "Exceso de evidencia PRISMA 2020 contra la auscultación pulmonar",
                        "Prohibición legal de la NOM-004 para suspender estudios innecesarios",
                        "Violación del supuesto de riesgos proporcionales de Cox",
                    ],
                    0,
                    "El sesgo de comisión e inercia cultural favorecen mantener órdenes rutinarias de bajo valor; los defaults operativos ayudan a revertirlo.",
                ),
                preg(
                    "¿Qué característica distingue a una prueba piloto ejecutada mediante ciclos rápidos PDSA antes de escalar un protocolo a todo el hospital?",
                    [
                        "Obligar a todos los servicios a cambiar al mismo tiempo desde el primer día sin medición",
                        "Probar cambios pequeños en una unidad durante 1–2 semanas, estudiar métricas reales y ajustar iterativamente antes de generalizar",
                        "Esperar cinco años de publicación en revista Q1 antes de iniciar cualquier mejora local",
                        "Eliminar la retroalimentación del personal de enfermería para evitar desacuerdos",
                    ],
                    1,
                    "Los ciclos PDSA permiten aprender rápido a bajo costo y refinar la logística antes del escalamiento institucional.",
                ),
            ],
            "caso": {
                "titulo": "Jefatura de residentes R4: implementando una guía de insuficiencia cardiaca en hospital público",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "La dirección te encarga adaptar una guía internacional de insuficiencia cardiaca al hospital. Dos de los cuatro fármacos ideales no están en el cuadro básico gratuito y la consulta externa tiene agenda saturada cada cuatro meses. ¿Cómo inicias el proyecto?",
                        "opciones": [
                            {"t": "Traducir literalmente la guía extranjera a español, imprimirla y pegarla en todos los consultorios", "ok": False, "ir": "n1", "fb": "Ineficaz: la copia acrítica y difusión pasiva chocan con el abasto real y no cambian resultados."},
                            {"t": "Auditar la guía fuente con AGREE II y convocar un panel multidisciplinario (MI, farmacia, enfermería, administración) bajo GRADE-ADOLOPMENT y marcos EtD", "ok": True, "ir": "n2", "fb": "Excelente arranque: aseguras calidad metodológica, representación clave y evaluación realista de recursos y equidad."},
                            {"t": "Exigir a todos los pacientes comprar de su bolsillo los cuatro fármacos sin ofrecer alternativas cubiertas", "ok": False, "ir": "n1", "fb": "Trasladar costos insostenibles al paciente dispara el abandono terapéutico y profundiza inequidades."},
                        ],
                    },
                    "n2": {
                        "texto": "Tu diagnóstico CFIR 2.0 revela que el 60 % de los egresos carece de receta ajustada por el olvido en guardias saturadas y falta de seguimiento temprano de potasio/creatinina. ¿Qué estrategia de implementación despliegas primero?",
                        "opciones": [
                            {"t": "Un piloto PDSA de 2 semanas en un piso usando lista de verificación de egreso precargada en el expediente, consulta puente con enfermería y optimización del cuadro básico disponible (IECA/BB/ARM)", "ok": True, "ir": "n3", "fb": "Diseño impecable: atacas barreras reales de entorno interno con intervenciones activas probadas a pequeña escala."},
                            {"t": "Enviar un correo semanal recordando la fisiopatología del sistema renina-angiotensina", "ok": False, "ir": "n2", "fb": "El problema identificado no es déficit teórico sino diseño operativo del egreso y seguimiento."},
                            {"t": "Escalar sin prueba previa a los cinco pisos y cancelar la evaluación por falta de tiempo", "ok": False, "ir": "n2", "fb": "Escalar sin pilotar ni medir multiplica errores logísticos y desperdicia capital político del equipo."},
                        ],
                    },
                    "n3": {
                        "texto": "Al tercer mes deseas evaluar si el protocolo funciona realmente y no está provocando daños ocultos (como hiperkalemia grave por titulación sin control de electrolitos). ¿Qué tablero de evaluación defines?",
                        "opciones": [
                            {"t": "Medir únicamente cuántas copias PDF del protocolo se descargaron", "ok": False, "ir": "n3", "fb": "Las descargas miden interés superficial, no adopción clínica ni desenlaces en pacientes."},
                            {"t": "Aplicar el marco RE-AIM midiendo Reach (egresos elegibles con protocolo), Adoption por turno, fidelidad, reingresos a 30 días y balancing measure de hiperkalemia grave, con auditoría y retroalimentación mensual", "ok": True, "ir": "fin", "fb": "Cierre de liderazgo clínico: combinaste métricas de proceso, resultado, equidad y seguridad para sostener el cambio."},
                            {"t": "Considerar exitoso el programa porque nadie envió quejas formales a la dirección", "ok": False, "ir": "n3", "fb": "La ausencia de quejas nunca sustituye el monitoreo cuantitativo de eficacia y seguridad."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Proyecto implementado con éxito sostenible. Adaptaste evidencia internacional a la realidad local con GRADE-ADOLOPMENT, neutralizaste barreras con CFIR 2.0 y blindaste la seguridad del paciente mediante RE-AIM y auditoría continua.",
                    },
                },
            },
            "guias": [
                {"nombre": "Journal of Clinical Epidemiology — GRADE-ADOLOPMENT (Schünemann et al.)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27712955/"},
                {"nombre": "GRADE Working Group — Evidence to Decision (EtD) Frameworks", "anio": 2024, "url": "https://www.gradeworkinggroup.org/"},
                {"nombre": "CFIR 2.0 — Consolidated Framework for Implementation Research", "anio": 2022, "url": "https://cfirguide.org/"},
                {"nombre": "RE-AIM — Framework for Evaluating Implementation and Sustainability", "anio": 2024, "url": "https://re-aim.org/"},
                {"nombre": "WHO — Model List of Essential Medicines (EML)", "anio": 2023, "url": "https://www.who.int/groups/expert-committee-on-selection-and-use-of-essential-medicines/essential-medicines-lists"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(6, build_lessons(), anio="R4")
