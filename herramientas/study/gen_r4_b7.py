"""Generador de TyO R4 Bloque 7: Investigación, Docencia, Liderazgo y Certificación.
Produce apps/study/galeria/tyo-r4-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r4_helpers import card, fig_png, fig_svg, preg, save_r4_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r4-lid-bioestadistica-critica",
        "Bioestadística avanzada y lectura crítica de la literatura ortopédica",
        "ECA quirúrgicos · Sesgos en cohortes de implantes · Fragilidad / MCID · Metaanálisis en red",
        [
            ("ECA Quirúrgicos", "Retos propios: cegamiento difícil (cirujano), curva de aprendizaje (diseño basado en pericia), cruces entre brazos (crossover -> análisis ITT)", "El análisis por intención de tratar (ITT) preserva la aleatorización y evita sesgar resultados al excluir pacientes que cambiaron de tratamiento."),
            ("Cohortes Implantes", "Sesgos frecuentes: selección por indicación (confounding by indication), pérdida de seguimiento >20 % y riesgo competitivo de muerte en Kaplan-Meier", "El índice de fragilidad (Fragility Index) mide cuántos eventos bastarían para que una p <0.05 deje de ser significativa (en ortopedia suele ser <=3)."),
            ("MCID vs p <0.05", "Una diferencia estadísticamente significativa (p <0.01) en un estudio masivo puede ser clínicamente irrelevante si no supera la MCID (o PASS)", "Ejemplo: ganar 2 puntos en una escala de 100 con p=0.004 no cambia la vida real del paciente si la MCID es 10 puntos."),
            ("Metaanálisis en Red", "Network Meta-Analysis (NMA) compara >=3 tratamientos simultáneamente (evidencia directa + indirecta) exigiendo transitividad y consistencia", "Verificar siempre heterogeneidad (I² >50 %), sesgo de publicación (funnel plot) y certeza de la evidencia con el sistema GRADE."),
        ],
        nota="No confundas significancia estadística (p <0.05) con relevancia clínica (superar la Diferencia Mínima Clínicamente Importante, MCID) ni un ensayo pequeño frágil con certeza definitiva.",
    )
    write_clinical_svg(
        "r4-lid-tesis-publicacion",
        "Culminación de tesis de especialidad, redacción científica y publicación indexada",
        "Guías EQUATOR (CONSORT/STROBE/PRISMA) · Revisión por pares · Integridad científica",
        [
            ("Guías EQUATOR", "CONSORT (ensayos aleatorizados) · STROBE (cohortes, casos-controles, transversales) · PRISMA (revisiones sistemáticas) · CARE (reporte de caso)", "Usar la lista de cotejo correcta desde el protocolo eleva drásticamente la transparencia metodológica y las probabilidades de aceptación."),
            ("Estructura IMRyD", "Introducción (brecha y objetivo PICO) · Métodos (reproducible + comité ética) · Resultados (objetivos sin repetir tablas) · Discusión (limitaciones honestas)", "Asegurar que el registro en Comité de Ética e Investigación (y ClinicalTrials en ECA) sea PREVIO al reclutamiento, nunca retrospectivo."),
            ("Revisión por Pares", "Responder a revisores punto por punto con cortesía, rigor y trazabilidad de cambios (manuscrito con cambios resaltados + carta de respuesta)", "Elegir revista indexada real (PubMed/JCR/Scopus) verificando alcance, factor de impacto real y evitando revistas depredadoras ('predatory journals')."),
            ("Integridad / Autoría", "Criterios ICMJE: los 4 requisitos obligatorios (contribución sustancial, redacción/revisión crítica, aprobación final y responsabilidad de integridad)", "Faltas graves: plagio, fabricación/falsificación de datos, publicación duplicada ('salami slicing') y autoría honoraria o fantasma."),
        ],
        nota="Una tesis de especialidad bien diseñada no debe quedarse empolvada en un archivo universitario: transfórmala en un manuscrito limpio bajo STROBE/CONSORT y compártela con la comunidad ortopédica.",
    )
    write_clinical_svg(
        "r4-lid-docencia-simulacion",
        "Docencia quirúrgica, simulación de habilidades y evaluación por competencias",
        "Modelo Zwisch · Retroalimentación efectiva · Simulación artroscópica/osteosíntesis · OSATS/EPA",
        [
            ("Enseñanza Quirófano", "Modelo BID (Briefing breve preoperatorio de 1 objetivo -> Intraoperative teaching guiado -> Debriefing estructurado de 2 minutos al cerrar)", "Escala de autonomía progresiva Zwisch: Mostrar y contar -> Ayuda activa -> Ayuda pasiva -> Solo supervisión (residente lidera seguro)."),
            ("Simulación", "Práctica deliberada fuera del paciente: modelos sintéticos Sawbones (osteosíntesis), simuladores artroscópicos VR/caja y laboratorios en cadáver", "Reduce drásticamente los errores de la fase temprana de la curva de aprendizaje (triangulación artroscópica, fresado seguro) sin exponer al paciente."),
            ("Evaluación / EPA", "Evaluación basada en competencias (CBME): actividades profesionales confiables (EPA), OSATS (escala técnica estructurada) y Mini-CEX clínico", "Evalúa desempeño observable real en quirófano y consulta, no solo calificación de exámenes teóricos escritos."),
            ("Feedback Seguro", "Retroalimentación oportuna, específica, basada en conductas observables (no juicios personales) y orientada a la siguiente acción concreta", "La seguridad psicológica en enseñanza fomenta que el residente pregunte a tiempo en vez de ocultar dudas peligrosas para el paciente."),
        ],
        nota="El mejor maestro quirúrgico no es quien humilla ni quien quita las pinzas a la primera dificultad, sino quien define objetivos claros antes de abrir piel, guía con calma y da retroalimentación honesta al cerrar.",
    )
    write_clinical_svg(
        "r4-lid-jefe-residentes",
        "Liderazgo del Jefe de Residentes, guardias, sesiones M&M y gestión de conflictos",
        "Roles del Jefe R4 · Equidad de guardias · Sesiones M&M constructivas · Resolución conflictos",
        [
            ("Rol del Jefe R4", "Puente estratégico entre profesores/dirección y residentes: organiza rotaciones, guardias, programa académico, clínica de residentes y defensa del bienestar", "Liderazgo de servicio: predicar con el ejemplo clínico, puntualidad, trato digno y transparencia en la distribución de oportunidades quirúrgicas."),
            ("Guardias y Entrega", "Roles equitativos respetando límites de fatiga y normativa vigente (NOM-001-SSA3 residencias médicas) · Entrega de guardia estructurada SBAR/I-PASS", "La mayoría de los errores críticos intrahospitalarios nacen en entregas de guardia desordenadas o incompletas."),
            ("Sesiones Clínicas", "Sesión bibliográfica (lectura crítica), pase radiográfico matutino y Sesión de Morbimortalidad (M&M) enfocada en aprendizaje sistémico no punitivo", "Estandarizar plantillas concisas (caso -> decisión -> desenlace -> análisis sistémico -> cambio de protocolo) evita sesiones improvisadas o agresivas."),
            ("Gestión Conflictos", "Manejo temprano y privado de desacuerdos entre residentes o interservicios (anestesia, urgencias, enfermería): escucha activa, hechos y metas comunes", "El paciente siempre es el eje unificador: desescalar egos y fortalecer el respeto interdisciplinario multiplica la eficacia del servicio."),
        ],
        nota="Ser Jefe de Residentes no es un título de autoridad para mandar, sino la primera gran escuela de liderazgo clínico, justicia distributiva y protección del equipo.",
    )
    write_clinical_svg(
        "r4-lid-certificacion-bienestar",
        "Certificación CMOT, educación continua, ergonomía quirúrgica y prevención del burnout",
        "Consejo Mexicano (CMOT) · Ergonomía en quirófano · Burnout (Maslach) · Carrera sostenible",
        [
            ("Certificación CMOT", "Consejo Mexicano de Ortopedia y Traumatología (CONACEM): acredita competencia especialista al egreso y exige recertificación periódica (cada 5 años)", "Preparación integral: examen teórico-clínico de casos (ciencias básicas, trauma, ortopedia pediátrica, columna, artroplastia, deporte, tumor, mano) + defensa estructurada."),
            ("Ergonomía Quirófano", "Hasta 60–80 % de los ortopedistas sufren dolor cervical o lumbar ocupacional por flexión cervical sostenida >20°, delantales pesados y mesas mal ajustadas", "Prevención: mesa a altura del codo/ombligo del cirujano, monitor artroscópico a la altura de los ojos, chaleco/falda emplomada de dos piezas y pausas de estiramiento."),
            ("Burnout Médico", "Tríada de Maslach: agotamiento emocional, despersonalización (cinismo hacia pacientes) y baja realización personal (CIE-11 fenómeno ocupacional)", "Factores de riesgo en residencia/cirugía: privación crónica de sueño, sobrecarga administrativa, falta de autonomía y aislamiento tras complicaciones."),
            ("Bienestar Sostenible", "Límites saludables de descanso, actividad física, mentoría, redes personales y búsqueda temprana de apoyo en salud mental SIN estigma", "Cuidar tu cuerpo y tu mente no es egoísmo: un cirujano descansado, ergonómico y equilibrado opera mejor y comete menos errores."),
        ],
        nota="Tu carrera en Traumatología y Ortopedia es un maratón de 30 años, no un sprint de residencia: certifícate con rigor, protege tu columna y tu salud mental, y nunca dejes de aprender.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "r4-lid-bioestadistica-lectura-critica",
            "numero": 1,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Bioestadística avanzada y lectura crítica ortopédica",
            "subtitulo": "Ensayos clínicos quirúrgicos, sesgos en estudios de cohortes de implantes y metaanálisis en red",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "ECA quirúrgicos (ITT/pericia), cohortes de implantes, MCID/Índice de Fragilidad y metaanálisis en red",
            "preguntaInicial": "Un ECA financiado por el fabricante declara 'superioridad significativa' de una placa costosa, pero su desenlace primario tuvo p = 0.34, destacó un subgrupo secundario inferior a la MCID y perdió 21 % de los pacientes: ¿cómo diseccionas este artículo y qué exige un metaanálisis en red confiable?",
            "resumen": {
                "intro": "Cada mes se publican cientos de artículos en Traumatología y Ortopedia promoviendo nuevas técnicas quirúrgicas, implantes costosos o terapias biológicas. Sin embargo, gran parte de la literatura quirúrgica presenta limitaciones metodológicas profundas —muestras pequeñas, resultados estadísticamente frágiles, sesgos de selección o conflictos de interés— que pueden inducir decisiones clínicas erróneas si se lee únicamente el resumen y el valor de p. En este primer tema del bloque final de cuarto año consolidarás herramientas de bioestadística avanzada y lectura crítica para evaluar ensayos quirúrgicos, cohortes de implantes y metaanálisis en red con criterio de especialista.",
                "secciones": [
                    {
                        "titulo": "Particularidades y desafíos de los ensayos clínicos aleatorizados quirúrgicos",
                        "rotulos": ["Análisis ITT", "Curva de pericia", "Cegamiento factible"],
                        "figura": fig_svg("r4-lid-bioestadistica-critica", "Pilares de lectura crítica avanzada en cirugía ortopédica: ECA, cohortes de implantes, MCID y metaanálisis en red."),
                        "puntos": [
                            "Aunque el ensayo clínico aleatorizado (ECA) es el estándar de oro para inferencia causal porque equilibra factores de confusión conocidos y desconocidos entre grupos, los ECA quirúrgicos enfrentan desafíos únicos que no existen en ensayos farmacológicos.",
                            "Primero, el cegamiento del cirujano casi nunca es posible; no obstante, los ensayos quirúrgicos de alta calidad SÍ pueden y deben cegar al evaluador independiente de desenlaces, al estadístico y —en cirugías artroscópicas seleccionadas— al paciente mediante protocolos estandarizados.",
                            "Segundo, la 'curva de aprendizaje diferencial': si un ensayo compara una técnica clásica que todos dominan contra una técnica nueva que los cirujanos apenas están aprendiendo, los resultados sesgan injustamente contra la técnica nueva; los ensayos 'basados en pericia' (expertise-based RCTs), donde cada paciente es operado por un especialista experto en el brazo asignado, resuelven este sesgo.",
                            "Tercero, los cruces entre brazos (crossover, p. ej. pacientes aleatorizados a manejo conservador de hernia discal o rotura de manguito que finalmente piden cirugía): el análisis primario obligatorio debe ser por Intención de Tratar (ITT), manteniendo a cada paciente en su grupo asignado originalmente para preservar la aleatorización, complementado con análisis de sensibilidad.",
                            "Un ECA quirúrgico bien ejecutado (como los estudios FAITH, HEALTH, PROFHER o DRAFFT) define un único desenlace primario preespecificado en su protocolo público (ClinicalTrials.gov) antes de reclutar al primer paciente, evitando la 'pesca de significancia' (p-hacking).",
                            "También es fundamental revisar el ocultamiento de la asignación aleatoria (allocation concealment, p. ej. sistema web centralizado en vez de sobres no opacos o alternancia por día de la semana): sin ocultamiento real, los investigadores pueden sesgar quién entra en cada grupo y sobreestimar el efecto del tratamiento hasta en 30 %."
                        ]
                    },
                    {
                        "titulo": "Sesgos críticos en estudios observacionales y cohortes de implantes",
                        "rotulos": ["Confusión por indicación", "Pérdida seguimiento", "Riesgo competitivo"],
                        "figura": fig_png("r3-ges-nb3-kaplan", "Interpretación rigurosa de curvas de supervivencia y riesgo competitivo en cohortes de implantes."),
                        "puntos": [
                            "La mayor parte de la literatura ortopédica está compuesta por series de casos y cohortes observacionales de implantes; saber detectar sus sesgos estructurales evita aceptar conclusiones engañosas.",
                            "El 'sesgo de confusión por indicación' (confounding by indication) ocurre cuando los cirujanos asignan los casos más sencillos o pacientes más sanos al implante nuevo y reservan el implante convencional para pacientes complejos u osteoporóticos; los métodos como el emparejamiento por puntaje de propensión (propensity score matching) atenúan sesgos medidos, pero nunca eliminan confusores no medidos.",
                            "El sesgo de desgaste o pérdida de seguimiento (attrition bias) invalida las series ortopédicas cuando se pierde >15–20 % de la cohorte: los pacientes que no regresan a consulta con frecuencia son precisamente quienes tuvieron peor evolución o se revisaron en otro hospital ('regla del peor escenario').",
                            "El sesgo de tiempo inmortal (immortal time bias) y el sesgo de selección por diseño (estudios realizados únicamente por el cirujano inventor de la prótesis) sobreestiman sistemáticamente la supervivencia real frente a la práctica comunitaria.",
                            "En el análisis de supervivencia de artroplastias en adultos mayores, el estimador de Kaplan-Meier asume censura no informativa; cuando una proporción importante muere sin revisión, debe reportarse la función de incidencia acumulada mediante riesgo competitivo (Aalen-Johansen) junto con el número de pacientes en riesgo al pie de la curva.",
                            "En estudios que analizan caderas o rodillas bilaterales del mismo paciente, tratar ambas extremidades como observaciones estadísticas independientes viola el supuesto de independencia y estrecha artificialmente los intervalos de confianza; se requieren modelos mixtos o análisis ajustados por conglomerado de paciente."
                        ]
                    },
                    {
                        "titulo": "Significancia estadística vs relevancia clínica: MCID, PASS e Índice de Fragilidad",
                        "rotulos": ["p <0.05 vs MCID", "PASS y SCB", "Índice de fragilidad"],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Jerarquía de la evidencia científica y valoración crítica de la relevancia clínica real."),
                        "puntos": [
                            "Un error ubicuo al leer literatura ortopédica es equiparar una p <0.05 con un resultado clínicamente importante: en bases de datos masivas de decenas de miles de pacientes, diferencias diminutas e imperceptibles (como 1.5° de flexión o 2 puntos en una escala de 100) alcanzan p <0.001 sin aportar ningún beneficio percibido por el paciente.",
                            "Para evaluar la relevancia clínica real se utilizan umbrales centrados en el paciente: la Diferencia Mínima Clínicamente Importante (MCID, cambio mínimo que el paciente nota como mejoría), el Beneficio Clínico Sustancial (SCB) y el Estado Sintomático Aceptable para el Paciente (PASS, umbral absoluto de satisfacción).",
                            "Evaluar siempre el Intervalo de Confianza del 95 % (IC 95 %) en lugar de mirar únicamente el valor de p: el IC 95 % muestra tanto la magnitud del efecto como la precisión (o imprecisión) del estimado y permite ver si todo el intervalo supera o no la MCID.",
                            "El Índice de Fragilidad (Fragility Index, FI) cuantifica cuántos pacientes del grupo con mejores resultados tendrían que cambiar de estado (de 'sin evento' a 'con evento') para que una diferencia estadísticamente significativa deje de serlo (p >=0.05); en ensayos ortopédicos publicados en revistas de alto impacto, la mediana del FI es sorprendentemente baja (frecuentemente 2 a 4 pacientes), incluso menor que el número de pacientes perdidos en el seguimiento.",
                            "El Índice de Fragilidad Inverso (RFI) aplica el mismo concepto a ensayos 'negativos' (p >=0.05), recordando que 'ausencia de evidencia de diferencia' por bajo poder estadístico (error tipo II o beta) no equivale a 'evidencia de equivalencia'.",
                            "Al comparar estudios que utilizan escalas funcionales distintas (p. ej. KOOS, Oxford, WOMAC o Lysholm), conocer si la herramienta tiene efecto techo (muchos pacientes alcanzan el puntaje máximo pese a diferencias finas en deporte) evita malinterpretar falsas igualdades entre técnicas."
                        ]
                    },
                    {
                        "titulo": "Estudios de no inferioridad, poder estadístico y análisis multivariado",
                        "rotulos": ["Margen delta", "Error tipo I y II", "Regresión y confusión"],
                        "figura": fig_svg("r4-lid-bioestadistica-critica", "Interpretación de intervalos de confianza en ensayos de superioridad y no inferioridad."),
                        "puntos": [
                            "Muchos ensayos ortopédicos modernos (como comparar profilaxis con aspirina frente a anticoagulantes o telerehabilitación frente a terapia presencial) son ensayos de NO INFERIORIDAD: buscan probar que una intervención más segura, sencilla o económica no es peor que el estándar por más de un margen clínico predefinido (margen delta).",
                            "Al leer un ensayo de no inferioridad, el punto más crítico a auditar es el margen delta: si los autores eligen un margen absurdamente amplio (p. ej. aceptar hasta 10 % más de infección profunda como 'no inferior'), el ensayo declarará falsamente no inferioridad pese a un daño inaceptable; además, en no inferioridad deben reportarse tanto el análisis ITT como el análisis por protocolo (PP).",
                            "El cálculo previo del tamaño muestral requiere definir el error tipo I (alfa, habitualmente 0.05), el poder estadístico (1 - beta, mínimo 80 % o 90 %) y la diferencia mínima clínicamente relevante esperada; los estudios subpotenciados producen falsos negativos frecuentes.",
                            "En modelos de regresión multivariada (logística para desenlaces binarios como infección -> Odds Ratio; riesgos proporcionales de Cox para tiempo al evento -> Hazard Ratio), debe verificarse la regla de eventos por variable (idealmente >=10 eventos por cada predictor introducido) para evitar sobreajuste (overfitting).",
                            "Recuerda además que el Odds Ratio (OR) solo aproxima al Riesgo Relativo (RR) cuando el evento es raro (<10 %); cuando un desenlace es frecuente (p. ej. 40 % de rigidez), interpretar el OR como si fuera riesgo relativo exagera dramáticamente la magnitud de la asociación.",
                            "Asimismo, probar decenas de comparaciones secundarias sin corrección por multiplicidad (como ajuste de Bonferroni o tasa de falsos descubrimientos) garantiza que al menos una de cada veinte pruebas resulte falsamente significativa (p <0.05) por puro azar."
                        ]
                    },
                    {
                        "titulo": "Revisiones sistemáticas, metaanálisis tradicionales y metaanálisis en red (NMA)",
                        "rotulos": ["Heterogeneidad I²", "Transitividad NMA", "Certeza GRADE"],
                        "figura": fig_svg("r4-lid-bioestadistica-critica", "Claves metodológicas para evaluar metaanálisis tradicionales y metaanálisis en red (NMA)."),
                        "puntos": [
                            "Un metaanálisis no convierte mágicamente estudios primarios sesgados en verdad científica ('basura que entra, basura que sale'): siempre debe evaluarse primero el riesgo de sesgo de los estudios incluidos (herramienta RoB 2 para ECA o ROBINS-I para estudios no aleatorizados).",
                            "Al leer un gráfico de bosque (forest plot), revisa la heterogeneidad estadística (I²: >50–75 % indica heterogeneidad sustancial que exige investigar causas clínicas y usar modelos de efectos aleatorios en vez de efectos fijos) y el gráfico en embudo (funnel plot) para sospechar sesgo de publicación.",
                            "El Metaanálisis en Red (Network Meta-Analysis, NMA) permite comparar simultáneamente tres o más tratamientos (p. ej. placa bloqueada vs clavo endomedular vs hemiartroplastia vs prótesis reversa en fractura de húmero proximal) combinando comparaciones directas e indirectas a través de comparadores comunes.",
                            "La validez de un NMA depende estrictamente de dos supuestos: 1) Transitividad (las poblaciones y gravedad clínica de los estudios A vs B y B vs C deben ser comparables); y 2) Consistencia (la evidencia directa e indirecta en bucles cerrados debe concordar sin incoherencia estadística).",
                            "Cuidado con las clasificaciones probabilísticas SUCRA de los NMA: un tratamiento puede aparecer 'en primer lugar del ranking SUCRA' basado en un solo estudio pequeño con certeza GRADE muy baja; jamás leas el ranking sin verificar el nivel de certeza GRADE.",
                            "Otra señal de calidad en revisiones sistemáticas ortopédicas es revisar si la búsqueda se registró prospectivamente en PROSPERO, si dos revisores extrajeron los datos de forma independiente y si los análisis de sensibilidad excluyeron los ensayos con alto riesgo de sesgo."
                        ]
                    },
                    {
                        "titulo": "Método práctico en 5 minutos para leer críticamente un artículo ortopédico",
                        "rotulos": ["Pregunta PICO", "Validez interna", "Aplicabilidad local"],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Guía rápida de lectura crítica para sesiones bibliográficas y decisiones en consulta."),
                        "puntos": [
                            "Paso 1 (Relevancia y conflicto de interés): lee el título, la pregunta PICO exacta y la sección de financiamiento/conflictos de interés al final antes de dejarte persuadir por las conclusiones del abstract.",
                            "Paso 2 (Validez interna en Métodos): verifica diseño, aleatorización oculta, cegamiento de evaluadores, registro previo del desenlace primario, tasa de seguimiento (>80–85 %) y manejo de cruces (ITT).",
                            "Paso 3 (Magnitud y fragilidad en Resultados): mira el desenlace primario, el tamaño real del efecto en unidades clínicas, el IC 95 %, el NNT (número necesario a tratar), el NNH (número necesario para dañar) y si supera la MCID.",
                            "Paso 4 (Cuidado con los subgrupos y el 'spin'): desconfía de artículos cuyo desenlace primario fue negativo pero el resumen enfatiza un análisis de subgrupo secundario no preespecificado o usa frases engañosas como 'tendencia hacia la significancia' (p = 0.08).",
                            "Paso 5 (Validez externa / aplicabilidad): pregúntate si tu paciente en México comparte edad, comorbilidades, disponibilidad de implantes y volumen quirúrgico del centro del estudio antes de cambiar tu conducta clínica.",
                            "Practicar este esquema de 5 pasos en cada sesión bibliográfica del servicio convierte a los residentes en consumidores exigentes de evidencia, inmunes al mercadeo disfrazado de ciencia y capaces de defender decisiones clínicas sólidas."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas de bioestadística avanzada para lectura crítica en TyO",
                    "columnas": ["Concepto", "Qué mide exactamente", "Bandera crítica al leer un artículo"],
                    "filas": [
                        ["Análisis ITT", "Analiza pacientes según grupo aleatorizado original", "Excluir cruces o complicaciones rompe la aleatorización"],
                        ["MCID / PASS", "Cambio mínimo percibido / estado aceptable del paciente", "p <0.05 con cambio menor a MCID no es clínicamente relevante"],
                        ["Índice de Fragilidad", "N.º de eventos que revertirían una p <0.05", "FI <=2–3 (o menor que pérdidas de seguimiento) = resultado frágil"],
                        ["No inferioridad", "Prueba que lo nuevo no es peor más allá de delta", "Revisar que el margen delta sea clínicamente estricto y reportar ITT + PP"],
                        ["Metaanálisis en red", "Compara >=3 terapias (evidencia directa + indirecta)", "Exigir transitividad, consistencia y certeza GRADE (no solo SUCRA)"]
                    ]
                },
                "banderas_rojas": [
                    "Cambiar tu práctica quirúrgica basándote solo en una p <0.05 sin verificar si la diferencia supera la MCID o si el Índice de Fragilidad es mínimo.",
                    "Aceptar las conclusiones de una serie de casos de implantes con más del 20–25 % de pacientes perdidos en el seguimiento.",
                    "Interpretar el ranking SUCRA de un metaanálisis en red sin comprobar la calidad GRADE de los estudios primarios ni la consistencia de la red.",
                    "Caer en el 'spin' editorial: aceptar conclusiones entusiastas basadas en desenlaces secundarios cuando el desenlace primario del estudio fue negativo."
                ],
                "perlas": [
                    "En ensayos ortopédicos quirúrgicos, el diseño 'basado en pericia' (expertise-based RCT) neutraliza el sesgo de curva de aprendizaje diferencial entre dos técnicas.",
                    "Si el Índice de Fragilidad de un ensayo es menor que el número de pacientes perdidos en el seguimiento, sus conclusiones son estadísticamente muy frágiles.",
                    "Calcula siempre el NNT (1 / reducción absoluta de riesgo): una reducción relativa del 50 % suena espectacular, pero bajar un riesgo del 2 % al 1 % implica un NNT de 100 pacientes."
                ]
            },
            "guion": {
                "entrada": "Arrancamos el último bloque de tu residencia de cuarto año, dedicado a investigación, docencia, liderazgo y certificación. En este primer tema afilaremos tu lectura crítica y bioestadística avanzada para que nunca te dejes engañar por un valor de p atractivo ni por una cohorte sesgada de implantes.",
                "puentes": [
                    "Comencemos por los ensayos clínicos aleatorizados en cirugía: por qué el cegamiento y la curva de aprendizaje exigen diseños especiales como los ensayos basados en pericia y el análisis por intención de tratar.",
                    "Pasemos a los sesgos más frecuentes en cohortes de implantes ortopédicos: confusión por indicación, pérdida de seguimiento y riesgo competitivo en curvas de supervivencia.",
                    "Ahora abordemos la distinción más importante de la medicina basada en evidencia moderna: significancia estadística frente a relevancia clínica real mediante MCID, PASS e Índice de Fragilidad.",
                    "Revisemos también cómo auditar ensayos de no inferioridad, el margen delta y las reglas de los modelos multivariados.",
                    "Después exploraremos los metaanálisis tradicionales y los metaanálisis en red o NMA, aprendiendo a revisar heterogeneidad, transitividad y certeza GRADE.",
                    "Y cerraremos con un método estructurado de cinco pasos para diseccionar cualquier artículo ortopédico en cinco minutos en tu sesión bibliográfica o consultorio."
                ],
                "cierre": "Leer críticamente es una destreza clínica tan importante como operar bien. Pregúntate siempre por la validez interna, el tamaño real del efecto, la fragilidad del resultado y si realmente beneficia al paciente que tienes enfrente."
            },
            "tarjetas": [
                card("¿Qué sesgo quirúrgico específico corrige un ensayo clínico aleatorizado 'basado en pericia' (expertise-based RCT)?", "El sesgo de curva de aprendizaje diferencial, ya que cada paciente es operado por un cirujano experto en el procedimiento asignado."),
                card("¿Por qué el análisis primario de un ECA con cruces entre brazos (crossover) debe ser por Intención de Tratar (ITT)?", "Porque mantiene la asignación aleatoria original, preserva el balance de confusores desconocidos y refleja la efectividad real de la estrategia clínica."),
                card("¿Qué es el sesgo de confusión por indicación (confounding by indication) en cohortes de implantes?", "Cuando los cirujanos seleccionan pacientes más sanos o fracturas más simples para el implante nuevo y casos complejos para el tradicional, distorsionando la comparación."),
                card("¿Qué umbral de pérdida de seguimiento suele comprometer seriamente la validez interna de una cohorte ortopédica?", "Pérdidas mayores al 15–20 %, pues quienes abandonan el seguimiento suelen tener peores resultados o haberse revisado en otro hospital."),
                card("¿Qué diferencia existe entre significancia estadística (p <0.05) y MCID?", "La p <0.05 solo indica baja probabilidad de azar, mientras la MCID define la diferencia mínima que un paciente realmente percibe como mejoría clínica."),
                card("¿Qué es el PASS (Patient Acceptable Symptom State) en investigación ortopédica?", "El puntaje umbral absoluto en una escala (como KOOS, HOOS u Oxford) a partir del cual los pacientes consideran satisfactorio su estado sintomático actual."),
                card("¿Qué mide el Índice de Fragilidad (Fragility Index) de un ensayo clínico aleatorizado?", "El número mínimo de pacientes que deberían cambiar de estado (de sin evento a con evento) para que una p <0.05 deje de ser estadísticamente significativa."),
                card("¿Qué elemento clave debe auditarse primero al leer un ensayo de no inferioridad?", "Que el margen de no inferioridad (delta) sea clínicamente estrecho y justificable, y que la no inferioridad se sostenga tanto en análisis ITT como por protocolo."),
                card("¿Cuándo sobreestima notablemente el Odds Ratio (OR) al Riesgo Relativo (RR)?", "Cuando la incidencia del desenlace es frecuente (>10–15 %); solo aproximan entre sí cuando el evento es raro."),
                card("¿Cuáles son los dos supuestos metodológicos fundamentales de un Metaanálisis en Red (NMA)?", "Transitividad (poblaciones comparables entre estudios indirectos) y Consistencia (concordancia entre evidencia directa e indirecta)."),
                card("¿Por qué es peligroso guiarse únicamente por el ranking SUCRA de un metaanálisis en red?", "Porque un tratamiento puede encabezar SUCRA con certeza GRADE baja o muy baja procedente de estudios pequeños o sesgados."),
                card("¿Qué se conoce como 'spin' en la literatura científica médica?", "Presentar conclusiones excesivamente positivas o centradas en subgrupos secundarios cuando el desenlace primario preespecificado del estudio fue negativo.")
            ],
            "preguntas": [
                preg("Un ensayo clínico multicéntrico de 4,000 pacientes compara dos diseños de vástago femoral y reporta a 2 años una diferencia de 1.8 puntos en el puntaje de Harris (escala 0–100, MCID = 10 puntos) con p = 0.002 a favor del implante nuevo que cuesta el doble. ¿Cuál es la interpretación correcta?",
                     ["El implante nuevo demuestra un beneficio clínico enorme y debe adoptarse de inmediato", "El resultado es estadísticamente significativo por el gran tamaño muestral, pero NO es clínicamente relevante al estar muy por debajo de la MCID", "Una p = 0.002 garantiza que el 99.8 % de los pacientes mejoraron", "La MCID no aplica a estudios grandes"], 1,
                     "En muestras muy grandes, diferencias clínicamente triviales alcanzan p <0.01; siempre debe compararse el tamaño del efecto contra la MCID."),
                preg("Un ECA publicado sobre reparación de tendón de Aquiles encuentra menos rerroturas con la técnica quirúrgica A (p = 0.03), con un Índice de Fragilidad de 2 y 14 pacientes perdidos en el seguimiento. ¿Qué concluyes sobre la robustez de este hallazgo?",
                     ["Es una evidencia definitiva e irrefutable", "Es un resultado estadísticamente muy frágil: bastarían 2 eventos distintos entre los 14 pacientes perdidos para revertir completamente la significancia", "Las pérdidas de seguimiento no influyen en la fragilidad", "Un Índice de Fragilidad de 2 indica certeza máxima"], 1,
                     "Cuando el Índice de Fragilidad es menor que las pérdidas en el seguimiento, el hallazgo depende de muy pocos casos y tiene alta incertidumbre."),
                preg("En un ECA que compara cirugía vs fisioterapia para rotura degenerativa de manguito rotador, el 25 % del grupo de fisioterapia decide operarse a los 6 meses (crossover). ¿Qué análisis debe reportarse como análisis primario para preservar la aleatorización?",
                     ["Eliminar del estudio a todos los pacientes que cruzaron", "Análisis por Intención de Tratar (ITT), manteniendo a cada paciente en su brazo asignado originalmente (acompañado de análisis de sensibilidad)", "Mover esos pacientes al brazo quirúrgico como análisis único", "Analizar solo a los pacientes con mejor puntaje"], 1,
                     "El análisis ITT conserva los beneficios de la aleatorización evitando el sesgo de selección por peor evolución en los cruces."),
                preg("Un metaanálisis en red (NMA) compara cinco métodos de fijación en fractura de húmero proximal y ubica al método X como #1 en el ranking SUCRA (82 %), pero la tabla GRADE indica 'certeza muy baja' por alto riesgo de sesgo e incoherencia. ¿Cuál es la lectura crítica correcta?",
                     ["Adoptar el método X como estándar indiscutible por liderar SUCRA", "Tratar el ranking con máxima cautela: un SUCRA alto con certeza GRADE muy baja NO justifica cambiar la práctica clínica", "Ignorar el sistema GRADE porque solo sirve para medicamentos", "Publicar que el método X tiene 82 % de éxito garantizado"], 1,
                     "SUCRA ordena probabilidades relativas sin incorporar la calidad de los estudios; siempre debe interpretarse junto con la certeza GRADE."),
                preg("¿Qué diseño de ensayo clínico aleatorizado resulta ideal para comparar un abordaje anterior directo de cadera con el abordaje posterolateral evitando perjudicar la técnica que un cirujano apenas domina?",
                     ["Serie de casos retrospectiva", "Ensayo aleatorizado basado en pericia (expertise-based RCT), asignando cada brazo a cirujanos experimentados en su abordaje", "Estudio transversal de encuestas", "Reporte de casos consecutivos"], 1,
                     "El diseño basado en pericia neutraliza el sesgo de curva de aprendizaje diferencial en comparaciones entre técnicas quirúrgicas."),
                preg("Un ensayo de no inferioridad evalúa un protocolo antibiótico corto en fracturas expuestas fijando un margen delta de +12 % de infección profunda como aceptable. ¿Qué defecto metodológico crítico identificas?",
                     ["Ninguno, 12 % es un margen conservador", "El margen de no inferioridad delta es clínicamente demasiado amplio e inaceptable, lo que podría declarar falsamente 'no inferior' a un esquema peligroso", "Los ensayos de no inferioridad no necesitan margen delta", "Solo faltó aumentar el valor de alfa a 0.20"], 1,
                     "Elegir un margen delta demasiado permisivo es la trampa clásica que invalida la utilidad clínica de los ensayos de no inferioridad."),
                preg("En una cohorte observacional de 15 años sobre una prótesis total de rodilla, el 32 % de los pacientes se perdió en el seguimiento y otro 25 % falleció por causas cardiovasculares. ¿Qué dos problemas metodológicos debes señalar?",
                     ["Ninguno si el seguimiento es largo", "Alto sesgo de desgaste (attrition bias >20 %) y necesidad de análisis de riesgo competitivo (Aalen-Johansen) para evitar que Kaplan-Meier sobreestime la revisión", "Solo falta añadir un análisis de chi-cuadrada", "Falta cegamiento del fabricante"], 1,
                     "Las pérdidas elevadas distorsionan las tasas de falla y la alta mortalidad competitiva exige corregir Kaplan-Meier con riesgo competitivo."),
                preg("Si un tratamiento reduce el riesgo de trombosis venosa sintomática de 2 % a 1 % (reducción relativa de 50 % y reducción absoluta de 1 %), ¿cuál es el Número Necesario a Tratar (NNT) para evitar un evento?",
                     ["NNT = 2 pacientes", "NNT = 50 pacientes", "NNT = 100 pacientes", "NNT = 10 pacientes"], 2,
                     "NNT = 1 / Reducción Absoluta de Riesgo = 1 / 0.01 = 100 pacientes tratados para prevenir una trombosis sintomática.")
            ],
            "caso": {
                "titulo": "Sesión bibliográfica R4: diseccionando un ensayo sobre una técnica quirúrgica costosa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Diriges la sesión bibliográfica semanal del servicio. Un residente presenta un ECA recién publicado (financiado por el fabricante) que compara una placa bloqueada especial de alto costo frente a un clavo intramedular estándar en fracturas de tibia distal (n = 84 pacientes). El resumen concluye: 'La nueva placa demostró superioridad funcional significativa'. Al revisar los métodos y resultados observas que: 1) el desenlace primario (puntaje funcional a 12 meses) tuvo p = 0.34 (sin diferencia); 2) un subgrupo secundario no preespecificado mostró 3 puntos más con p = 0.04 (MCID = 12 puntos); y 3) hubo 18 pacientes perdidos al año. ¿Cuál es tu veredicto metodológico?",
                        "opciones": [
                            {"t": "Señalar que el ensayo es NEGATIVO en su desenlace primario (p = 0.34), presenta 'spin' editorial al destacar un subgrupo secundario irrelevante (<MCID), sufre alta pérdida de seguimiento (>21 %) y tiene conflicto de interés financiero: NO justifica cambiar el estándar", "ok": True, "ir": "n2", "fb": "Lectura crítica de nivel especialista. Identificaste desenlace primario negativo, spin, irrelevancia clínica (<MCID) y sesgo de desgaste (>20 %)."},
                            {"t": "Adoptar inmediatamente la nueva placa porque el resumen dice 'superioridad significativa' y tiene p = 0.04", "ok": False, "ir": "n1", "fb": "Caíste en la trampa del 'spin': jamás decidas por el abstract sin comprobar el desenlace primario y la MCID."},
                            {"t": "Concluir que el clavo intramedular es superior solo porque el ensayo tuvo conflicto de interés", "ok": False, "ir": "n1", "fb": "El conflicto de interés exige escrutinio estricto, pero un ensayo negativo con alta pérdida indica ausencia de superioridad demostrada, no superioridad inversa automática."}
                        ]
                    },
                    "n2": {
                        "texto": "Un adscrito te pregunta cómo evaluarías mejor si existe ventaja real entre tres opciones (placa convencional, clavo intramedular y fijación externa híbrida) combinando varios ECA publicados. ¿Qué herramienta metodológica propones y qué dos supuestos debes verificar obligatoriamente antes de creer su ranking?",
                        "opciones": [
                            {"t": "Un Metaanálisis en Red (NMA) de ECA con evaluación RoB 2 y certeza GRADE, verificando estrictamente los supuestos de transitividad (poblaciones comparables) y consistencia (acuerdo entre evidencia directa e indirecta)", "ok": True, "ir": "fin", "fb": "Respuesta brillante. Integras el método adecuado para múltiples comparaciones con sus criterios reales de validez metodológica."},
                            {"t": "Un metaanálisis simple sumando solo series retrospectivas sin grupo control y ordenando por año de publicación", "ok": False, "ir": "n2", "fb": "Incorrecto: combinar series sin control multiplica sesgos y no permite comparar tres intervenciones simultáneamente."},
                            {"t": "Un NMA guiándote únicamente por el porcentaje SUCRA sin revisar riesgo de sesgo ni heterogeneidad", "ok": False, "ir": "n2", "fb": "Peligroso: el ranking SUCRA sin evaluar certeza GRADE, transitividad ni consistencia puede posicionar primero un tratamiento mal respaldado."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Sesión bibliográfica magistral. Desenmascaraste el spin editorial, diferenciaste p <0.05 de relevancia clínica (MCID) y aplicaste rigor metodológico a metaanálisis en red."
                    }
                }
            },
            "guias": [
                {"nombre": "PubMed — Fragility Index in Orthopaedic Surgery Randomized Controlled Trials", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33755635/"},
                {"nombre": "PMC — Users' Guide to the Orthopaedic Literature: MCID, PASS, and Network Meta-Analysis", "anio": 2022, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9126480/"},
                {"nombre": "AAOS — Evidence-Based Medicine & Clinical Practice Guideline Methodology", "anio": 2023, "url": "https://www.aaos.org/quality/quality-programs/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "r4-lid-tesis-publicacion",
            "numero": 2,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Culminación de tesis y publicación científica",
            "subtitulo": "Redacción de manuscritos (CONSORT/STROBE), envío a revistas indexadas, revisión por pares e integridad científica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Guías EQUATOR (CONSORT/STROBE/PRISMA), formato IMRyD, revistas indexadas, peer review e integridad ICMJE",
            "preguntaInicial": "Terminaste tu cohorte prospectiva de 140 fracturas de cadera para tesis R4 y recibes decisión de 'Revisión Mayor' de una revista indexada: ¿qué guía EQUATOR rige tu manuscrito, cómo respondes a los revisores y qué prácticas de autoría y envío están prohibidas por el ICMJE?",
            "resumen": {
                "intro": "Al concluir el cuarto año de residencia de Traumatología y Ortopedia, la culminación de la tesis de posgrado representa tanto un requisito universitario de titulación como una oportunidad irrepetible de contribuir con datos reales de nuestra población al conocimiento científico internacional. Demasiadas tesis valiosas se archivan sin publicarse por desconocer cómo transformar un documento académico en un manuscrito conciso conforme a las guías EQUATOR (CONSORT, STROBE, PRISMA), cómo elegir una revista indexada legítima, cómo navegar la revisión por pares y cómo custodiar los principios de integridad científica y autoría ética.",
                "secciones": [
                    {
                        "titulo": "De la tesis universitaria al artículo científico: guías EQUATOR",
                        "rotulos": ["CONSORT / STROBE", "PRISMA / CARE", "Redacción concisa"],
                        "figura": fig_svg("r4-lid-tesis-publicacion", "Ruta editorial completa desde la tesis de especialidad hasta la publicación indexada ética."),
                        "puntos": [
                            "Una tesis de especialidad suele extenderse 50 a 100 páginas con marco teórico amplio; un artículo original para una revista ortopédica indexada se sintetiza habitualmente en 2,500 a 3,500 palabras directas, siguiendo la arquitectura IMRyD (Introducción, Métodos, Resultados y Discusión).",
                            "La red EQUATOR concentra las guías internacionales de reporte obligatorio según el diseño del estudio: CONSORT (ensayos clínicos aleatorizados, con diagrama de flujo de participantes), STROBE (estudios observacionales: cohortes, casos y controles, transversales —los más comunes en tesis de residencia), PRISMA (revisiones sistemáticas y metaanálisis), STARD (estudios de pruebas diagnósticas) y CARE (reportes de caso).",
                            "Aplicar la lista de verificación STROBE o CONSORT durante la redacción asegura que no falten elementos esenciales: criterios explícitos de inclusión/exclusión, cálculo de tamaño muestral, definición de variables de exposición/desenlace, manejo de datos faltantes y diagrama de flujo de los pacientes analizados.",
                            "El título debe ser informativo, preciso y mencionar el diseño del estudio; el resumen estructurado (Antecedentes, Métodos, Resultados con cifras reales e IC 95 %, Conclusiones acordes a los datos) es la carta de presentación que decide si el editor envía tu trabajo a revisión por pares.",
                            "Escribir una tesis pensando desde el principio en su formato publicable ('tesis en formato de artículo' cuando la universidad lo permite) evita duplicar esfuerzos y dispara las tasas de publicación del servicio.",
                            "Además, identificar desde el protocolo la pregunta clínica precisa con formato PICO o PECO y el cálculo formal de tamaño muestral evita llegar al cuarto año con una base de datos subpotenciada o sin variables esenciales para publicación."
                        ]
                    },
                    {
                        "titulo": "Redacción de alto impacto: sección por sección del formato IMRyD",
                        "rotulos": ["Introducción en embudo", "Métodos reproducibles", "Discusión equilibrada"],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Alineación entre la pregunta clínica PICO, el diseño metodológico y la estructura del manuscrito."),
                        "puntos": [
                            "Introducción (3 a 4 párrafos cortos en embudo): párrafo 1 plantea la magnitud del problema clínico; párrafo 2 resume lo que ya se sabe; párrafo 3 identifica claramente la brecha de conocimiento; párrafo 4 enuncia el objetivo específico y la hipótesis (nunca resumir los resultados ni redactar un capítulo de libro).",
                            "Métodos (en tiempo pasado, lo bastante detallados para que otro ortopedista pueda replicar el estudio): diseño y periodo, aprobación del Comité de Ética e Investigación con número de registro y consentimiento informado, población y criterios de elegibilidad, técnica quirúrgica/evaluación estandarizada, variables, desenlaces primarios/secundarios y plan estadístico completo con software utilizado.",
                            "Resultados (hechos objetivos sin interpretación): iniciar describiendo el flujo y características basales (Tabla 1), presentar primero el desenlace primario con medidas de efecto e intervalos de confianza (no solo valores de p), y usar tablas o figuras limpias sin repetir textualmente cada número en el párrafo.",
                            "Discusión (estructura en 5 bloques): 1) hallazgo principal en el primer párrafo respondiendo directamente a la pregunta; 2) comparación crítica con la literatura previa explicando coincidencias y discrepancias; 3) implicaciones clínicas prácticas; 4) párrafo honesto y riguroso de fortalezas y limitaciones metodológicas (los revisores desconfían de manuscritos que niegan sus limitaciones); y 5) conclusión sobria respaldada estrictamente por los datos.",
                            "Las referencias deben ser actuales, primarias (citar el estudio original, no citas de citas) y gestionadas con software bibliográfico (Zotero, Mendeley o EndNote) respetando el estilo de la revista (habitualmente Vancouver/AMA).",
                            "Cuidar la calidad visual de las figuras ortopédicas (radiografías anonimizadas de alta resolución >=300 dpi, sin etiquetas de paciente, correctamente recortadas y con flechas vectoriales nítidas) y diseñar tablas autoexplicativas eleva sustancialmente la percepción editorial del manuscrito."
                        ]
                    },
                    {
                        "titulo": "Aprobación ética, registro prospectivo y protección de datos en investigación",
                        "rotulos": ["Comité de Ética", "Declaración Helsinki", "Registro ClinicalTrials"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Requisitos éticos y legales obligatorios previos a la recolección de datos clínicos."),
                        "puntos": [
                            "Toda investigación con seres humanos o expedientes clínicos debe apegarse a la Declaración de Helsinki, la NOM-012-SSA3-2012 (criterios para la ejecución de proyectos de investigación para la salud en seres humanos en México) y contar con aprobación escrita PREVIA de los Comités de Investigación y de Ética en Investigación de la institución.",
                            "Un error irreversible frecuente es recolectar datos primero y pedir aprobación del comité de ética después: las revistas científicas serias rechazan de forma automática cualquier estudio cuya aprobación ética sea posterior al inicio del reclutamiento.",
                            "Para ensayos clínicos prospectivos, el registro público previo al enrolamiento del primer paciente (p. ej. en ClinicalTrials.gov o ISRCTN) es un requisito obligatorio del ICMJE; publicar un ensayo sin registro prospectivo prácticamente impide su aceptación en revistas indexadas.",
                            "Las bases de datos de investigación deben estar estrictamente seudonimizadas/anonimizadas (códigos numéricos, sin nombres, CURP, números de afiliación ni fechas completas de nacimiento), resguardadas con contraseña cifrada en cumplimiento de la LFPDPPP.",
                            "En reportes de caso o fotografías clínicas publicables, aunque se oculten los ojos del paciente, es obligatorio obtener consentimiento informado escrito específico del paciente para publicación de imágenes clínicas.",
                            "Conservar de forma ordenada y auditable la hoja de cálculo original, el código estadístico y el oficio de aprobación ética durante al menos 5 años después de la publicación protege a los autores ante cualquier solicitud de verificación de datos por parte de la revista."
                        ]
                    },
                    {
                        "titulo": "Selección de revista indexada y detección de revistas depredadoras",
                        "rotulos": ["PubMed / Scopus / JCR", "Alcance editorial", "Revistas depredadoras"],
                        "figura": fig_svg("r4-lid-tesis-publicacion", "Criterios objetivos para seleccionar una revista indexada legítima y evitar publicaciones depredadoras."),
                        "puntos": [
                            "Elegir la revista correcta desde el primer envío ahorra meses de demora: alinea el alcance temático y la jerarquía metodológica de tu trabajo con revistas indexadas en bases verificables (MEDLINE/PubMed, Science Citation Index / JCR, Scopus, SciELO o Lilacs/Medigraphic en ámbito iberoamericano según el alcance del estudio).",
                            "Antes de enviar, revisa meticulosamente las 'Instrucciones para Autores' (límite de palabras, formato de figuras a 300 dpi, estilo de citas, plantilla de carta de presentación o cover letter) para evitar un rechazo administrativo inmediato (desk rejection).",
                            "En el panorama actual abundan las 'revistas depredadoras' (predatory journals): cobran tarifas de publicación (APC) a cambio de aceptar manuscritos en pocos días sin revisión por pares real, envían correos masivos halagadores con nombres casi idénticos a revistas prestigiosas y exhiben métricas falsas ('GIF', 'SJIF') en lugar de Journal Impact Factor real (Clarivate) o CiteScore (Scopus).",
                            "Publicar tu tesis en una revista depredadora daña tu currículum académico, no cuenta para certificación o sistemas de investigadores y hace que tu trabajo se pierda fuera de PubMed/MEDLINE; verifica siempre la revista en el catálogo de NLM/PubMed, DOAJ (para acceso abierto legítimo) y la guía Think. Check. Submit.",
                            "Si recibes un rechazo inicial (algo normal incluso para investigadores consolidados), aprovecha cualquier comentario útil, mejora el manuscrito y reenvíalo pronto a la siguiente revista de tu lista priorizada.",
                            "La carta de presentación al editor (cover letter) debe redactarse en menos de una página, destacando en tres frases qué aporta de nuevo tu estudio a los lectores de ESA revista específica, confirmando la originalidad y declarando ausencia de envío simultáneo."
                        ]
                    },
                    {
                        "titulo": "Cómo responder profesionalmente a la revisión por pares (Peer Review)",
                        "rotulos": ["Revisión mayor/menor", "Respuesta punto por punto", "Cortesía y rigor"],
                        "figura": fig_svg("r4-lid-tesis-publicacion", "Estrategia ganadora para responder a los dictámenes de revisores y lograr la aceptación final."),
                        "puntos": [
                            "Recibir una decisión de 'Revisión Mayor' (Major Revision) o 'Revisión Menor' es una excelente noticia: significa que el editor ve mérito publicable en tu estudio si logras responder satisfactoriamente a las observaciones técnicas.",
                            "Regla emocional de oro: lee los comentarios de los revisores, si alguno parece duro o injusto cierra el correo y deja pasar 24–48 horas antes de redactar la respuesta; jamás respondas con tono defensivo, irónico o agresivo.",
                            "Construye una carta de respuesta estructurada 'punto por punto': agradece el tiempo del editor y los revisores, copia textualmente cada comentario numerado, responde con claridad y respeto debajo de cada uno y cita el texto exacto modificado con página y número de línea (adjuntando una versión con control de cambios y una versión limpia).",
                            "Si un revisor señala una limitación real que no puede resolverse con nuevos datos (p. ej. diseño retrospectivo), reconócela abiertamente e inclúyela en el párrafo de limitaciones; si una sugerencia es científicamente errónea, explica cortésmente por qué no se adopta respaldando tu postura con referencias sólidas.",
                            "Cumple estrictamente el plazo de reenvío o solicita formalmente una prórroga breve antes del vencimiento si necesitas correr análisis estadísticos adicionales.",
                            "Cuando el manuscrito es aceptado, revisar con lupa las pruebas de imprenta (galley proofs) —en especial nombres de autores, afiliaciones, unidades de tablas y leyendas de figuras— es la última oportunidad de corregir errores antes de la publicación definitiva con DOI."
                        ]
                    },
                    {
                        "titulo": "Integridad científica, criterios de autoría (ICMJE) y conducta ética",
                        "rotulos": ["4 criterios ICMJE", "Cero plagio / falsificación", "Sin autoría regalada"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Principios de integridad científica, transparencia de datos y responsabilidad compartida de autores."),
                        "puntos": [
                            "Las tres formas cardinales de mala conducta científica grave son: Fabricación (inventar datos o pacientes), Falsificación (manipular resultados, imágenes radiográficas o excluir casos desfavorables para lograr p <0.05) y Plagio (copiar texto, tablas o ideas de otros —o autoplagio de trabajos previos propios— sin atribución adecuada).",
                            "Las recomendaciones del Comité Internacional de Editores de Revistas Médicas (ICMJE) exigen cumplir SIMULTÁNEAMENTE los cuatro criterios para figurar como autor: 1) contribución sustancial a la concepción/diseño o adquisición/análisis de datos; 2) redacción o revisión crítica intelectual del manuscrito; 3) aprobación de la versión final; y 4) asumir responsabilidad sobre la exactitud e integridad de todo el trabajo.",
                            "Quienes solo prestaron un expediente, aportaron financiamiento, dieron jefatura administrativa sin trabajar en el manuscrito o hicieron correcciones menores deben ir en la sección de Agradecimientos, NO como autores ('autoría honoraria o regalada' y 'autoría fantasma' son faltas éticas graves).",
                            "También deben evitarse la publicación redundante (enviar el mismo estudio a dos revistas a la vez —totalmente prohibido—) y la publicación fragmentada ('salami slicing': dividir artificialmente una sola base pequeña en múltiples artículos mínimos para inflar currículum).",
                            "Declarar honestamente los conflictos de interés financieros y el uso de herramientas de apoyo lingüístico/IA (la IA nunca puede ser autora ni generar datos clínicos ficticios) preserva tu prestigio académico de por vida.",
                            "Contar con un identificador ORCID único desde la residencia vincula de manera permanente todas tus publicaciones, tesis y revisiones por pares, evitando confusiones por apellidos compuestos hispanos en bases internacionales como PubMed."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Guías EQUATOR y requisitos editoriales para publicar tu tesis de TyO",
                    "columnas": ["Diseño de tu tesis", "Guía obligatoria", "Elemento metodológico clave a incluir"],
                    "filas": [
                        ["Ensayo clínico aleatorizado", "CONSORT", "Registro prospectivo previo (ClinicalTrials) + diagrama de flujo + ITT"],
                        ["Cohorte / Casos-controles / Transversal", "STROBE", "Criterios claros, cálculo muestral, control de confusores y pérdidas"],
                        ["Revisión sistemática / Metaanálisis", "PRISMA", "Registro PROSPERO, estrategia de búsqueda completa, RoB 2 y diagrama"],
                        ["Prueba diagnóstica / Escala", "STARD", "Estándar de referencia cegado, sensibilidad, especificidad y curvas ROC"],
                        ["Reporte de caso inusual", "CARE", "Línea de tiempo clínica + consentimiento escrito para publicar imágenes"]
                    ]
                },
                "banderas_rojas": [
                    "Enviar el mismo manuscrito simultáneamente a dos o más revistas científicas: falta ética grave que provoca rechazo en ambas y posible sanción editorial.",
                    "Recoger datos de pacientes y solicitar aprobación del Comité de Ética retroactivamente al terminar el estudio.",
                    "Pagar tarifas de publicación en una revista depredadora no indexada en PubMed/Scopus que promete aceptación en 5 días sin revisión real.",
                    "Incluir como autores a colegas o jefes que no cumplieron los 4 criterios del ICMJE, o excluir a un residente que sí redactó y analizó el estudio."
                ],
                "perlas": [
                    "Acuerda el orden de autoría y los roles específicos POR ESCRITO antes de iniciar la recolección de datos de tu tesis o artículo: evita el 90 % de los conflictos académicos.",
                    "Una 'Revisión Mayor' es una puerta abierta hacia la publicación: responde punto por punto con cortesía, precisión de línea/página y sin tono defensivo.",
                    "Verifica siempre cualquier revista desconocida en MEDLINE/PubMed, JCR, Scopus o DOAJ antes de enviar tu manuscrito."
                ]
            },
            "guion": {
                "entrada": "En este segundo tema del bloque de liderazgo e investigación vamos a convertir tu tesis de especialidad en un artículo científico publicable. Revisaremos las guías EQUATOR, la redacción clara bajo estructura IMRyD, la ética de la investigación, cómo elegir una revista real evitando revistas depredadoras y cómo salir airoso de la revisión por pares.",
                "puentes": [
                    "Primero veamos el puente entre una tesis extensa y un artículo original conciso, y qué guía de la red EQUATOR corresponde exactamente a tu diseño de estudio.",
                    "Recorramos ahora cada sección del formato IMRyD para escribir con claridad, evitando los errores clásicos en introducción, métodos, resultados y discusión.",
                    "Detengámonos en un requisito innegociable: la aprobación previa del Comité de Ética bajo la NOM-012, el registro prospectivo de ensayos y la anonimización estricta de bases de datos.",
                    "Pasemos a la estrategia editorial: cómo elegir una revista indexada legítima y cómo detectar de inmediato las señales de alerta de una revista depredadora.",
                    "Luego aprenderemos el arte práctico de responder a una revisión por pares punto por punto, con serenidad, rigor y trazabilidad de cambios.",
                    "Y cerraremos con los pilares de la integridad científica y los cuatro criterios obligatorios del ICMJE para definir una autoría justa y ética."
                ],
                "cierre": "Publicar tu tesis honra el tiempo de tus pacientes, respalda el trabajo de tu servicio y fortalece la ortopedia latinoamericana. Planea con ética desde el día uno, escribe con claridad bajo STROBE o CONSORT y defiende siempre la integridad científica."
            },
            "tarjetas": [
                card("¿Qué guía EQUATOR corresponde obligatoriamente a un estudio de cohorte o transversal (típico de tesis de residencia)?", "STROBE (Strengthening the Reporting of Observational Studies in Epidemiology)."),
                card("¿Qué guía EQUATOR rige los ensayos clínicos aleatorizados y qué requisito previo al reclutamiento exige el ICMJE?", "Guía CONSORT, y registro público prospectivo del protocolo (p. ej. ClinicalTrials.gov) ANTES de enrolar al primer paciente."),
                card("¿Qué guía EQUATOR se utiliza para revisiones sistemáticas y metaanálisis?", "PRISMA (Preferred Reporting Items for Systematic Reviews and Meta-Analyses), junto con registro previo del protocolo (PROSPERO)."),
                card("¿Qué norma mexicana regula la ejecución de proyectos de investigación para la salud en seres humanos?", "La NOM-012-SSA3-2012, que exige aprobación previa de los Comités de Investigación y de Ética en Investigación."),
                card("¿Cuáles son los 4 criterios obligatorios del ICMJE para figurar como autor de un artículo científico?", "1) Contribución sustancial al diseño/datos; 2) Redacción o revisión intelectual crítica; 3) Aprobación de versión final; 4) Responsabilidad sobre la exactitud e integridad del trabajo."),
                card("¿Cómo deben reconocerse las contribuciones importantes que NO cumplen los 4 criterios del ICMJE (p. ej. financiamiento o apoyo administrativo)?", "En la sección de Agradecimientos, jamás como autoría honoraria o regalada."),
                card("¿Cuáles son las tres faltas cardinales de mala conducta científica grave?", "Fabricación (inventar datos), Falsificación (manipular datos/imágenes) y Plagio (apropiarse de texto o ideas sin atribución)."),
                card("¿Qué es el 'salami slicing' en publicación científica?", "La fragmentación artificial de un mismo estudio o base de datos en múltiples artículos mínimos para inflar artificialmente el número de publicaciones."),
                card("¿Qué señales delatan a una 'revista depredadora' (predatory journal)?", "Correos masivos halagadores, promesa de aceptación en días sin revisión real, tarifas ocultas, métricas falsas y ausencia de indexación real en PubMed/MEDLINE, Scopus o DOAJ."),
                card("¿Está permitido enviar un mismo manuscrito simultáneamente a dos revistas para ver cuál acepta primero?", "No; el envío simultáneo está terminantemente prohibido por las normas editoriales internacionales y conlleva rechazo inmediato en ambas revistas."),
                card("¿Cuál es la forma correcta de estructurar la respuesta a los revisores tras una decisión de 'Revisión Mayor'?", "Carta punto por punto copiando cada comentario, respondiendo con cortesía y rigor, citando página/línea de cada cambio y adjuntando versión con control de cambios y versión limpia."),
                card("¿Qué requisito ético adicional exige publicar fotografías clínicas en un reporte de caso (guía CARE)?", "Obtener consentimiento informado escrito específico del paciente para la publicación de sus imágenes, además de proteger al máximo su anonimato.")
            ],
            "preguntas": [
                preg("Terminaste tu tesis retrospectiva de cohorte comparando dos técnicas de osteosíntesis de calcáneo en 110 pacientes y vas a redactar el manuscrito para una revista indexada. ¿Qué lista de verificación EQUATOR debes utilizar?",
                     ["CONSORT", "STROBE", "PRISMA", "CARE"], 1,
                     "STROBE es la guía internacional específica para estudios observacionales (cohortes, casos y controles y estudios transversales)."),
                preg("Un residente recolectó datos de 90 pacientes operados de ligamento cruzado anterior durante dos años y, al terminar el análisis, acude por primera vez al Comité de Ética a pedir un oficio 'con fecha retrospectiva' para poder publicar. ¿Cuál es la evaluación correcta?",
                     ["Es un trámite normal en todas las revistas", "Es una falta ética y metodológica grave: la aprobación del Comité de Ética (NOM-012) debe obtenerse SIEMPRE antes de iniciar la recolección de datos", "Basta con omitir la mención del comité en el artículo", "Solo se necesita comité en estudios con animales"], 1,
                     "La evaluación ética protege a los participantes antes de intervenir o revisar datos; emitir aprobaciones retroactivas vulnera la Declaración de Helsinki y la NOM-012."),
                preg("Un jefe administrativo que nunca leyó el manuscrito, no participó en el diseño ni analizó datos exige aparecer como segundo autor del artículo de tu tesis solo por haber autorizado el uso del archivo clínico. Según los criterios del ICMJE, ¿cómo se clasifica esta práctica?",
                     ["Autoría estándar obligatoria", "Autoría honoraria o regalada (falta ética); esa contribución administrativa corresponde únicamente a la sección de Agradecimientos", "Autoría fantasma", "Revisión por pares interna"], 1,
                     "Los cuatro criterios del ICMJE son acumulativos y obligatorios; otorgar autoría por jerarquía sin contribución intelectual constituye autoría honoraria."),
                preg("Recibes un correo no solicitado de una revista llamada 'International Global Journal of Orthopedic Innovations' elogiando tu nombre, prometiendo revisión en 4 días y publicación garantizada por $900 USD, sin aparecer en MEDLINE/PubMed, Scopus ni DOAJ. ¿Qué tipo de publicación es?",
                     ["Una revista de élite de acceso rápido", "Una revista depredadora (predatory journal) que debes evitar por completo", "Una revista oficial del ICMJE", "Una revista indexada en Clarivate JCR"], 1,
                     "Las promesas de aceptación ultrarrápida mediante correos masivos sin indexación verificable son señales clásicas de revistas depredadoras."),
                preg("Al recibir una decisión de 'Revisión Mayor' de una revista indexada, el Revisor 2 critica duramente el diseño retrospectivo de tu estudio y pide aclarar cómo manejaste los datos faltantes. ¿Cuál es la respuesta más efectiva?",
                     ["Escribir una carta molesta acusando al revisor de no entender tu trabajo", "Agradecer sus observaciones, realizar el análisis de sensibilidad solicitado sobre datos faltantes, reconocer honestamente el diseño retrospectivo en Limitaciones y entregar una carta punto por punto con versión marcada", "Retirar el artículo inmediatamente y enviarlo a una revista depredadora", "Ignorar al Revisor 2 y responder solo al Revisor 1"], 1,
                     "Una respuesta profesional, serena y meticulosa punto por punto convierte frecuentemente una revisión mayor en aceptación definitiva."),
                preg("Durante el análisis estadístico de tu tesis notas que si eliminas discretamente 4 pacientes que tuvieron infección profunda (sin criterio preespecificado), el valor de p baja de 0.07 a 0.04. ¿Cómo se tipifica manipular los datos de esta manera?",
                     ["Limpieza estadística rutinaria", "Falsificación de datos (mala conducta científica grave)", "Análisis por intención de tratar", "Ajuste de Bonferroni"], 1,
                     "Excluir selectivamente casos desfavorables para forzar significancia estadística constituye falsificación y fraude científico."),
                preg("¿Qué debe contener idealmente el primer párrafo de la sección de Discusión de un artículo científico original?",
                     ["Una historia de la ortopedia desde el siglo XIX", "Un resumen directo del hallazgo principal del estudio respondiendo de forma clara a la pregunta/objetivo planteado", "La bibliografía completa del estudio", "El cálculo del tamaño muestral"], 1,
                     "Iniciar la discusión respondiendo directamente a la hipótesis central orienta al lector y al revisor desde la primera frase."),
                preg("¿En qué consiste el requisito de registro prospectivo de ensayos clínicos exigido por el ICMJE?",
                     ["Registrar el ensayo en un diario público únicamente si los resultados son positivos", "Inscribir el protocolo y su desenlace primario en un registro público (como ClinicalTrials.gov) ANTES de reclutar al primer paciente, para prevenir sesgo de publicación y cambio de desenlaces", "Pagar una patente del implante", "Enviar el artículo a dos revistas simultáneamente"], 1,
                     "El registro previo garantiza transparencia sobre el desenlace primario y evita que los ensayos con resultados negativos se oculten.")
            ],
            "caso": {
                "titulo": "De la tesis de R4 a la publicación en revista indexada con integridad",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Concluiste exitosamente el análisis de tu tesis de R4 (cohorte prospectiva de 140 fracturas de cadera geriátricas bajo vía ortogeriátrica con aprobación previa del Comité de Ética) y estás por redactar el manuscrito para una revista internacional indexada en PubMed. Un compañero te sugiere: 1) dividir los mismos 140 pacientes en tres artículos diminutos cambiando un solo parámetro en cada uno; 2) enviar el primer borrador a tres revistas a la vez para ahorrar tiempo; y 3) añadir como autor a un médico externo que nunca vio el trabajo a cambio de que te incluya en otro futuro. ¿Qué estrategia profesional aplicas?",
                        "opciones": [
                            {"t": "Rechazar las tres prácticas (salami slicing, envío simultáneo y autoría honoraria); redactar un manuscrito sólido siguiendo STROBE, incluir únicamente a quienes cumplan los 4 criterios ICMJE y enviarlo a una sola revista indexada verificada acorde al alcance", "ok": True, "ir": "n2", "fb": "Integridad editorial impecable. Evitas las faltas científicas más comunes y construyes un artículo robusto con altas probabilidades de aceptación real."},
                            {"t": "Aplicar el envío simultáneo a tres revistas pero evitar dividir el artículo", "ok": False, "ir": "n1", "fb": "El envío simultáneo está prohibido por todas las revistas científicas serias y genera retracción o veto editorial."},
                            {"t": "Aceptar el intercambio de autorías porque 'así se hace currículum más rápido'", "ok": False, "ir": "n1", "fb": "El intercambio de autorías honorarias viola directamente los 4 criterios del ICMJE y compromete tu responsabilidad ética sobre un trabajo que no controlas."}
                        ]
                    },
                    "n2": {
                        "texto": "Ocho semanas después, la revista indexada responde con decisión de 'Revisión Mayor'. El Revisor 1 solicita agregar un diagrama de flujo STROBE de los pacientes excluidos y un análisis multivariado ajustado por comorbilidad (índice de Charlson); el Revisor 2 pide aclarar el manejo de anticoagulantes y te cuestiona una tabla confusa. ¿Cómo procedes?",
                        "opciones": [
                            {"t": "Ejecutar el análisis multivariado ajustado por Charlson, añadir el diagrama STROBE, rediseñar la tabla con claridad, agradecer a ambos revisores y enviar una carta de respuesta punto por punto indicando página y línea de cada cambio más la versión con control de cambios", "ok": True, "ir": "fin", "fb": "Excelente manejo del peer review. Con rigor técnico, humildad y respuestas ordenadas, tu tesis queda aceptada en una revista indexada legítima."},
                            {"t": "Contestar brevemente que 'el análisis original ya está bien' sin hacer el ajuste por Charlson ni el diagrama", "ok": False, "ir": "n2", "fb": "Negarse sin fundamento científico a solicitudes metodológicas razonables conduce casi seguramente al rechazo."},
                            {"t": "Abandonar el proceso y pagar para publicarlo en 3 días en una revista que te escribió por correo spam", "ok": False, "ir": "n2", "fb": "Desperdiciarías un trabajo serio de años en una revista depredadora sin visibilidad ni validez académica."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Publicación alcanzada con excelencia científica y ética. Convertiste tu tesis de especialidad en conocimiento indexado confiable cumpliendo STROBE, NOM-012 y los estándares del ICMJE."
                    }
                }
            },
            "guias": [
                {"nombre": "DOF México — NOM-012-SSA3-2012 Criterios para la ejecución de proyectos de investigación para la salud en seres humanos", "anio": 2013, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5284148&fecha=04/01/2013"},
                {"nombre": "PubMed — STROBE and CONSORT Reporting Guidelines in Orthopaedic Research", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34125410/"},
                {"nombre": "PMC — ICMJE Authorship Criteria, Peer Review and Avoiding Predatory Journals in Surgery", "anio": 2022, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9235104/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "r4-lid-docencia-simulacion",
            "numero": 3,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Docencia quirúrgica y simulación en ortopedia",
            "subtitulo": "Enseñanza supervisada en quirófano, laboratorios de habilidades (artroscopía/osteosíntesis) y evaluación por competencias",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Modelo BID y escala Zwisch, práctica deliberada en simulador, evaluación OSATS/EPA y seguridad psicológica",
            "preguntaInicial": "Supervisas a un R2 en su primer clavo intramedular tibial quien realiza tres intentos erróneos demasiado mediales con el punzón mientras sube la fluoroscopía: ¿cómo intervienes en sala aplicando el modelo BID y cómo diseñas su remediación con práctica deliberada y OSATS?",
            "resumen": {
                "intro": "El vocablo 'doctor' proviene del latín docere: enseñar. En Traumatología y Ortopedia, el residente de cuarto año asume ya un papel docente directo fundamental, guiando a residentes menores (R1–R3) e internos en urgencias, consulta externa y dentro del quirófano. Superar el modelo anticuado de 'ver uno, hacer uno, enseñar uno' hacia una educación quirúrgica estructurada —basada en el modelo BID en quirófano, autonomía progresiva segura (escala Zwisch), práctica deliberada en simulación de artroscopía y osteosíntesis, y evaluación objetiva por competencias— eleva tanto la formación de las nuevas generaciones como la seguridad de cada paciente.",
                "secciones": [
                    {
                        "titulo": "Enseñanza estructurada en quirófano: modelo BID y escala Zwisch",
                        "rotulos": ["Briefing-Intraop-Debriefing", "Escala Zwisch", "Autonomía segura"],
                        "figura": fig_svg("r4-lid-docencia-simulacion", "Modelos modernos de docencia quirúrgica: ciclo BID, autonomía Zwisch, simulación y evaluación OSATS/EPA."),
                        "puntos": [
                            "El modelo clásico de aprendizaje por ósmosis ('see one, do one, teach one') resulta éticamente obsoleto frente a la complejidad actual de los implantes y los estándares de seguridad del paciente.",
                            "El modelo BID (Briefing, Intraoperative Teaching, Debriefing) toma apenas 3 a 5 minutos adicionales y multiplica el aprendizaje en cada cirugía: 1) Briefing (antes de lavarse: acordar UN objetivo específico de aprendizaje para el residente, p. ej. 'hoy tú realizarás el abordaje y la reducción del maléolo lateral'); 2) Enseñanza intraoperatoria (guía verbal calma paso a paso sin acaparar el instrumental salvo riesgo inminente); y 3) Debriefing (2 minutos al cerrar piel: qué salió bien, qué mejorar la próxima vez y un compromiso concreto).",
                            "La escala de autonomía supervisada Zwisch clasifica objetivamente cuatro niveles progresivos según la complejidad del caso y la madurez del residente: 1) Mostrar y contar (Show and Tell: el profesor opera y explica cada paso); 2) Ayuda activa (Active Help: profesor y residente alternan liderazgo de pasos clave); 3) Ayuda pasiva (Passive Help: el residente lidera la mayor parte y el profesor asiste activamente); y 4) Solo supervisión (Supervision Only: el residente R4 ejecuta con seguridad todo el procedimiento bajo vigilancia presencial).",
                            "La regla de oro de la docencia quirúrgica es que la seguridad del paciente jamás se subordina a la práctica: el profesor/R4 debe anticipar pasos críticos (protección del nervio radial o peroneo, profundidad de broca en pelvis) y retomar el control con serenidad y sin humillación si la anatomía o el sangrado superan la destreza actual del aprendiz.",
                            "Explicar en voz alta el razonamiento de las decisiones intraoperatorias ('pensar en voz alta': por qué elijo este punto de entrada o por qué cambio a placa de soporte) enseña criterio quirúrgico, que es mucho más difícil de adquirir que la sola habilidad manual.",
                            "La preparación mental previa del residente (repasar la anatomía del abordaje, dibujar la secuencia de pasos y anticipar las tres complicaciones principales la noche anterior) multiplica el aprovechamiento de cada hora dentro del quirófano."
                        ]
                    },
                    {
                        "titulo": "Simulación quirúrgica y práctica deliberada en ortopedia",
                        "rotulos": ["Sawbones / osteosíntesis", "Triangulación artroscópica", "Curva fuera del paciente"],
                        "figura": fig_png("bases-nb3-artroscopia-rodilla", "Entrenamiento de triangulación, exploración sistemática y habilidades artroscópicas en simulador."),
                        "puntos": [
                            "La simulación permite trasladar la fase más empinada y riesgosa de la curva de aprendizaje (torpeza inicial con la broca, pérdida de orientación con óptica de 30°, daño iatrogénico del cartílago articular) fuera del quirófano y hacia un entorno seguro donde el error enseña sin dañar a ningún paciente.",
                            "Existen cuatro niveles complementarios de simulación en ortopedia: 1) modelos de banco de baja fidelidad y bajo costo (huesos sintéticos tipo Sawbones para practicar principios AO de compresión interfragmentaria, tornillos de tracción, placas puente y reducción); 2) cajas artroscópicas y simuladores de realidad virtual háptica (para dominar triangulación y manejo de óptica de 30°); 3) entrenamiento en cadáver humano fresco-congelado (estándar de oro para abordajes quirúrgicos, planos internerviosos y artroplastia); y 4) simulación de crisis de equipo in situ en quirófano.",
                            "Para que la simulación produzca transferencia real de habilidades al quirófano, no basta con practicar libremente: requiere 'práctica deliberada' (Ericsson), caracterizada por tareas bien definidas, repetición enfocada, retroalimentación inmediata de un experto y métricas objetivas de dominio (por ejemplo, completar un recorrido artroscópico diagnóstico sin colisiones condrales antes de tocar una rodilla real).",
                            "Estudios aleatorizados en residentes de ortopedia demuestran que el entrenamiento previo en simulador artroscópico reduce significativamente el tiempo quirúrgico, la longitud de trayectoria del instrumental y las lesiones condrales iatrogénicas durante las primeras artroscopias reales.",
                            "Incluso en hospitales con presupuesto limitado, los talleres mensuales estructurados con huesos sintéticos, instrumental dado de baja y cajas de entrenamiento artroscópico caseras tienen un impacto formativo extraordinario.",
                            "La práctica distribuida (sesiones cortas de 30–45 minutos cada semana) genera una consolidación psicomotora mucho más duradera que un taller intensivo aislado de un solo día al año ('efecto de espaciado')."
                        ]
                    },
                    {
                        "titulo": "Educación Médica Basada en Competencias (CBME), OSATS y EPAs",
                        "rotulos": ["CBME y hitos", "Escala OSATS", "EPAs confiables"],
                        "figura": fig_svg("r4-lid-docencia-simulacion", "Instrumentos objetivos de evaluación clínica y técnica en residencias de Traumatología y Ortopedia."),
                        "puntos": [
                            "La Educación Médica Basada en Competencias (CBME) desplaza el énfasis desde 'cuántos meses rotó un residente' hacia 'qué procedimientos y decisiones clínicas puede ejecutar con competencia verificable y segura'.",
                            "Las Actividades Profesionales Confiables (EPAs, Entrustable Professional Activities) son unidades concretas de trabajo ortopédico (p. ej. 'evaluar y estabilizar inicialmente una fractura expuesta', 'realizar osteosíntesis de fractura de tobillo', 'ejecutar una artroplastia primaria de cadera') en las que se documenta gradualmente el nivel de supervisión requerido hasta alcanzar autonomía.",
                            "La herramienta OSATS (Objective Structured Assessment of Technical Skill) evalúa el desempeño en quirófano o simulador mediante una lista de cotejo específica del procedimiento y una escala global de calificación de 7 dominios (respeto por tejidos, tiempo y movimiento, manejo de instrumental, conocimiento de pasos, uso de ayudantes, flujo de la cirugía y conocimiento general).",
                            "En consulta externa y pase de visita, el Mini-CEX (Mini Clinical Evaluation Exercise) y la Discusión Basada en Casos (CbD) permiten observar durante 15 minutos la entrevista, la exploración física ortopédica y el razonamiento diagnóstico-terapéutico, ofreciendo retroalimentación inmediata documentada.",
                            "Evaluar tempranamente brechas de habilidad (p. ej. un R2 con dificultad en interpretación radiográfica o manejo de tejidos) permite diseñar un plan de remediación estructurado y constructivo mucho antes del último año.",
                            "A diferencia de los exámenes sumativos únicos al final del año, la evaluación formativa frecuente y de bajo riesgo (multiple low-stakes observations) reduce la ansiedad del residente y ofrece un mapa continuo de progreso real."
                        ]
                    },
                    {
                        "titulo": "Retroalimentación efectiva y seguridad psicológica en el aprendizaje",
                        "rotulos": ["Específica y oportuna", "Conducta, no persona", "Seguridad psicológica"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Principios de retroalimentación constructiva y cultura de seguridad psicológica en equipos docentes."),
                        "puntos": [
                            "La retroalimentación (feedback) es el motor más poderoso del aprendizaje clínico, pero en muchos hospitales se confunde erróneamente con elogios vagos ('muy bien, sigue así') o regaños personales humillantes que bloquean la memoria y generan miedo.",
                            "Una retroalimentación efectiva cumple cinco características (modelo R2C2 / Pendelton): 1) Oportuna (cercana al evento, idealmente el mismo día); 2) En privado cuando es correctiva; 3) Basada en conductas concretas observadas, jamás en etiquetas personales ('colocaste la broca con ángulo excesivo hacia dorsal' en lugar de 'eres torpe'); 4) Bidireccional (empezar pidiendo la autoevaluación del residente); y 5) Accionable (acordar 1 o 2 pasos claros para el próximo caso).",
                            "El concepto de 'seguridad psicológica' (Amy Edmondson) describe un clima de equipo donde los residentes menores y enfermería sienten confianza para hacer preguntas, admitir que no saben un paso o señalar un riesgo de seguridad (como una lateralidad dudosa) sin temor a burla o represalia.",
                            "Alta seguridad psicológica NO significa bajar la exigencia académica: al contrario, el cuadrante ideal de excelencia docente combina estándares clínicos muy altos con trato humano digno, respeto y acompañamiento real.",
                            "Erradicar el maltrato, los castigos humillantes y la enseñanza basada en el miedo mejora la salud mental de los residentes, eleva su retención de conocimiento y protege directamente a los pacientes.",
                            "Un buen docente también modela la vulnerabilidad intelectual honesta: decir 'no recuerdo ese detalle exacto, revisémoslo juntos en la guía al terminar el pase' enseña a los residentes a verificar hechos en lugar de inventar respuestas."
                        ]
                    },
                    {
                        "titulo": "Didáctica clínica: pase de visita, sesiones académicas y mentoría",
                        "rotulos": ["Preceptor de 1 minuto", "Preguntas socráticas", "Mentoría longitudinal"],
                        "figura": fig_svg("r4-lid-docencia-simulacion", "Técnicas de enseñanza clínica eficiente en pases de visita y consulta ortopédica de alto volumen."),
                        "puntos": [
                            "En pases de visita y consultas externas de alta demanda, el método del 'Preceptor de Un Minuto' (One-Minute Preceptor) permite enseñar eficazmente sin retrasar el servicio en cinco micropasos: 1) pedir compromiso diagnóstico/terapéutico al residente ('¿qué diagnóstico y plan propones?'); 2) explorar el razonamiento ('¿qué te hace pensar eso?'); 3) enseñar una regla general breve; 4) reforzar específicamente lo que hizo bien; y 5) corregir errores con claridad.",
                            "Usar preguntas socráticas escalonadas por nivel (al R1 anatomía y clasificación básica; al R2 principio de fijación; al R3 abordaje y complicaciones; al R4 manejo de rescate y evidencia) mantiene a todo el equipo involucrado sin avergonzar a nadie.",
                            "El aprendizaje en adultos (andragogía) es mucho más efectivo cuando se vincula inmediatamente a problemas reales de pacientes atendidos esa misma semana (aprendizaje basado en casos y problemas).",
                            "Una buena mentoría va más allá de enseñar a poner una placa: acompaña al residente menor en su organización de estudio, manejo emocional de las guardias, proyecto de tesis y elección informada de alta especialidad o práctica general.",
                            "Como R4, tus actitudes cotidianas —cómo hablas de los pacientes, cómo tratas a enfermería y cómo reaccionas ante una complicación— conforman el 'currículo oculto' que los residentes menores imitarán durante años.",
                            "Integrar herramientas digitales modernas —como bancos de casos clínicos interactivos, radiografías comentadas y videos quirúrgicos anotados por pasos clave— complementa la enseñanza presencial y permite que el residente llegue al quirófano dominando la secuencia teórica."
                        ]
                    },
                    {
                        "titulo": "Diseño de talleres de habilidades y cultura docente en el servicio",
                        "rotulos": ["Taller estructurado", "Curva documentada", "Evaluación bidireccional"],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Organización de laboratorios prácticos y formación continua en el entorno quirúrgico."),
                        "puntos": [
                            "Organizar un laboratorio mensual de habilidades quirúrgicas en tu servicio (osteosíntesis en Sawbones, suturas tendinosas, artroscopia en simulador, colocación de fijador externo en urgencias) requiere objetivos escritos claros, lista de verificación de pasos, proporción ideal de 1 instructor por cada 2–4 residentes y evaluación pre/pospráctica.",
                            "La bitácora quirúrgica (logbook) moderna no debe ser un simple conteo pasivo de casos donde el residente 'estuvo en la sala', sino registrar el grado real de participación (asistente, ejecutante supervisado Zwisch 3/4) y las complicaciones observadas para reflexionar y aprender.",
                            "La evaluación docente debe ser bidireccional y confidencial: escuchar cómo perciben los residentes la calidad de las sesiones, la supervisión quirúrgica y el clima laboral permite a profesores y jefes de enseñanza perfeccionar el programa año con año.",
                            "Invertir tiempo en formarte como docente quirúrgico —mediante cursos de principios de enseñanza (como cursos de instructores AO o diplomados en educación médica)— multiplica la calidad de toda tu trayectoria profesional.",
                            "Enseñar bien obliga a comprender más profundamente cada principio biomecánico y clínico: quien enseña con rigor, aprende dos veces.",
                            "Documentar formalmente tus actividades docentes, talleres impartidos y asesorías de tesis en un portafolio docente desde el cuarto año abre puertas futuras para integrarte como profesor titular o adjunto en programas universitarios y sociedades ortopédicas."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas prácticas de docencia quirúrgica para residentes senior y profesores",
                    "columnas": ["Herramienta", "Cuándo se usa", "Objetivo central"],
                    "filas": [
                        ["Modelo BID", "Antes, durante y al cierre de cada cirugía", "Fijar 1 meta previa, guiar en sala y dar debriefing de 2 min"],
                        ["Escala Zwisch (1–4)", "Asignación de autonomía intraoperatoria", "Graduar liderazgo quirúrgico seguro del residente paso a paso"],
                        ["Preceptor de 1 minuto", "Pase de visita y consulta externa rápida", "Enseñar razonamiento clínico en 5 micropasos sin atrasar flujo"],
                        ["OSATS / EPA", "Evaluación objetiva en sala o simulador", "Medir competencia técnica observable y nivel de confiabilidad"],
                        ["Práctica deliberada", "Talleres Sawbones, VR artroscopia, cadáver", "Superar errores tempranos de la curva fuera del paciente"]
                    ]
                },
                "banderas_rojas": [
                    "Permitir que un residente realice un paso quirúrgico crítico (protección neurovascular, osteotomía, brocado pélvico) sin supervisión presencial directa ni verificación previa de su competencia.",
                    "Utilizar humillación pública, gritos o sarcasmo como método docente: destruye la seguridad psicológica y hace que los residentes oculten dudas que ponen en riesgo al paciente.",
                    "Dar retroalimentación vaga ('todo mal' o 'todo bien') o basada en ataques personales en lugar de conductas técnicas concretas y mejorables.",
                    "Confiar en que 'mirar muchas cirugías' basta para adquirir destreza artroscópica o de osteosíntesis sin práctica deliberada estructurada."
                ],
                "perlas": [
                    "Dedicar 60 segundos antes de lavarse para acordar UN objetivo específico del residente (Briefing) y 2 minutos al cerrar piel para el Debriefing transforma radicalmente el aprendizaje en quirófano.",
                    "En docencia, exige excelencia técnica alta CON seguridad psicológica alta: respeto firme, claridad y cero humillación.",
                    "El 'currículo oculto' pesa más que cualquier clase magistral: los residentes menores copian tu trato al paciente, tu calma en crisis y tu rigor con la asepsia."
                ]
            },
            "guion": {
                "entrada": "Como residente de cuarto año ya eres maestro diario de las generaciones que vienen detrás de ti. En este tercer tema exploraremos cómo enseñar cirugía de forma moderna, segura y efectiva: el modelo BID en quirófano, la simulación práctica, la evaluación por competencias y el poder de la retroalimentación constructiva.",
                "puentes": [
                    "Empecemos dentro del quirófano con dos herramientas muy prácticas: el ciclo BID de briefing y debriefing y los cuatro niveles de autonomía segura de la escala Zwisch.",
                    "Veamos por qué la simulación en huesos sintéticos, cajas artroscópicas y cadáver —bajo el principio de práctica deliberada— protege al paciente de los errores tempranos de la curva de aprendizaje.",
                    "Pasemos a la evaluación objetiva por competencias: qué son las actividades profesionales confiables o EPAs, la escala técnica OSATS y el Mini-CEX.",
                    "Ahora abordemos un tema decisivo en toda residencia médica: cómo dar retroalimentación útil y por qué la seguridad psicológica eleva simultáneamente el aprendizaje y la seguridad del paciente.",
                    "Revisemos técnicas ágiles de docencia en consulta y pase de visita, como el Preceptor de Un Minuto y la importancia del currículo oculto.",
                    "Y cerraremos con claves concretas para organizar talleres de habilidades útiles y una cultura docente viva en cualquier servicio de ortopedia."
                ],
                "cierre": "La verdadera grandeza de un cirujano no se mide solo por cuántas prótesis o fracturas opera, sino por la calidad humana y técnica de los médicos a los que ayuda a formar. Enseña con exigencia, claridad y respeto."
            },
            "tarjetas": [
                card("¿Cuáles son las tres fases del modelo BID de enseñanza en quirófano?", "1) Briefing (acordar 1 objetivo breve antes de lavarse), 2) Intraoperative teaching (guía verbal estructurada) y 3) Debriefing (2 minutos de retroalimentación al cierre)."),
                card("¿Cuáles son los cuatro niveles progresivos de la escala de autonomía quirúrgica Zwisch?", "1) Mostrar y contar (Show and Tell), 2) Ayuda activa (Active Help), 3) Ayuda pasiva (Passive Help) y 4) Solo supervisión (Supervision Only)."),
                card("¿Qué caracteriza a la 'práctica deliberada' en simulación quirúrgica?", "Tareas bien definidas con objetivos concretos, repetición enfocada, métricas objetivas de desempeño y retroalimentación inmediata de un experto."),
                card("¿Qué beneficio demostrado aporta la simulación artroscópica antes de operar rodillas reales?", "Reduce tiempo quirúrgico, mejora la triangulación con óptica de 30° y disminuye lesiones iatrogénicas del cartílago articular en los primeros casos reales."),
                card("¿Qué significa EPA en Educación Médica Basada en Competencias (CBME)?", "Actividad Profesional Confiable (Entrustable Professional Activity): unidad concreta de trabajo clínico/quirúrgico evaluada según el nivel de supervisión requerido."),
                card("¿Qué evalúa la herramienta OSATS en cirugía ortopédica?", "Desempeño técnico objetivo en quirófano o simulador mediante lista de cotejo y escala global de 7 dominios (respeto por tejidos, manejo instrumental, flujo, conocimiento, etc.)."),
                card("¿Cuáles son las cinco cualidades de una retroalimentación (feedback) docente efectiva?", "Oportuna, en privado si es correctiva, basada en conductas observables (no juicios personales), bidireccional (con autoevaluación) y accionable."),
                card("¿Qué significa 'seguridad psicológica' en un equipo quirúrgico docente?", "Un clima donde los residentes y el equipo pueden preguntar, reconocer dudas o señalar un riesgo de seguridad sin temor a humillación o represalia."),
                card("¿Cuáles son los 5 micropasos del método 'Preceptor de Un Minuto' en consulta o pase de visita?", "1) Pedir compromiso diagnóstico/plan; 2) Explorar el razonamiento; 3) Enseñar una regla general; 4) Reforzar lo correcto; 5) Corregir errores constructivamente."),
                card("¿Qué es el 'currículo oculto' en la formación de residentes de ortopedia?", "Los valores, actitudes y conductas implícitas que los residentes menores absorben al observar diariamente cómo tratan los superiores a pacientes, colegas y enfermería."),
                card("¿Qué ventaja ofrece la técnica de 'pensar en voz alta' del cirujano profesor durante un caso complejo?", "Hace visible el razonamiento táctico y la toma de decisiones intraoperatorias, que son más difíciles de aprender que la sola destreza manual."),
                card("¿Qué diferencia a una bitácora quirúrgica (logbook) basada en competencias de un simple conteo de cirugías?", "Documenta el grado real de autonomía/ejecución alcanzada en cada procedimiento y la reflexión sobre resultados y complicaciones, no solo la asistencia pasiva.")
            ],
            "preguntas": [
                preg("Estás por iniciar una osteosíntesis de fractura de tobillo bimaleolar con un R2 que ya ha ayudado en cinco casos similares. Al aplicar el modelo BID de enseñanza en quirófano, ¿qué haces antes de lavarte las manos?",
                     ["No decir nada y ver sobre la marcha qué sabe hacer", "Realizar un Briefing de 60 segundos acordando un objetivo claro y medible para este caso (p. ej. ejecutar el abordaje lateral y reducir el maléolo externo bajo guía)", "Dejarlo operar solo desde la entrada mientras vas a tomar café", "Aplicar un examen escrito de 50 preguntas en el vestidor"], 1,
                     "El Briefing breve alinea expectativas, enfoca la atención del residente en una meta concreta y eleva la seguridad y eficacia docente."),
                preg("En la escala de autonomía quirúrgica Zwisch, ¿a qué nivel corresponde una cirugía donde el R4 dirige casi toda la artroplastia de cadera y el profesor actúa esencialmente como ayudante optimizando exposición y dando orientación puntual?",
                     ["Nivel 1: Mostrar y contar", "Nivel 2: Ayuda activa", "Nivel 3: Ayuda pasiva (Passive Help)", "Nivel 0: Observación desde galería"], 2,
                     "En 'Ayuda pasiva' el residente lidera la mayor parte del procedimiento mientras el profesor brinda asistencia activa y respaldo."),
                preg("Durante una osteosíntesis de húmero con un R2, el residente pierde orientación en el plano muscular y se acerca peligrosamente al nervio radial. ¿Cuál es la intervención docente óptima?",
                     ["Gritarle frente a todo el quirófano que es un incompetente y sacarlo de la sala", "Detener calmadamente el paso, tomar control momentáneo para identificar y proteger juntos el nervio radial explicando las referencias anatómicas, y hacer debriefing constructivo al finalizar", "Dejarlo continuar para que 'aprenda de sus errores'", "No decir nada y esperar a ver si hay parálisis posoperatoria"], 1,
                     "La seguridad del paciente es absoluta; corregir con calma y explicar la referencia anatómica protege el nervio y preserva la seguridad psicológica."),
                preg("¿Por qué el entrenamiento en simulador artroscópico bajo práctica deliberada supera al aprendizaje tradicional directo en pacientes durante los primeros meses de residencia?",
                     ["Porque elimina la necesidad de operar pacientes reales", "Porque permite repetir la triangulación con óptica de 30° con retroalimentación inmediata y métricas objetivas, reduciendo tiempo quirúrgico y daño condral iatrogénico en los primeros casos reales", "Porque sustituye el conocimiento anatómico", "Porque no requiere instructores"], 1,
                     "La práctica deliberada en simulador traslada los errores iniciales fuera del paciente y acelera la competencia real en quirófano."),
                preg("¿Qué distingue a la herramienta OSATS frente a una calificación global subjetiva al final de la rotación?",
                     ["Se basa únicamente en la simpatía del residente", "Evalúa de forma estructurada y observable habilidades técnicas específicas y dominios quirúrgicos (respeto por tejidos, manejo instrumental, flujo) directamente durante el acto o simulación", "Solo mide velocidad cronometrada sin importar calidad", "Es un examen de opción múltiple en computadora"], 1,
                     "OSATS aporta objetividad, permite identificar exactamente qué habilidad mejorar y documenta progresión real."),
                preg("Al cerrar la herida de una fractura de radio distal donde un R1 colocó bien la placa pero manejó los bordes cutáneos con demasiada tracción, ¿cuál es el mejor ejemplo de retroalimentación efectiva?",
                     ["'Estuvo horrible, tienes manos muy pesadas'", "'Todo excelente, sigue igual'", "'Lograste muy buena reducción y colocación de la placa; para mejorar la cicatrización, en el próximo caso usemos separadores sin apretar el borde cutáneo y evitemos pinzar la dermis directamente. ¿Cómo lo sentiste tú?'", "No comentar nada y ponerle baja calificación a fin de mes"], 2,
                     "Una retroalimentación efectiva es específica, oportuna, enfocada en conductas concretas, equilibrada y abre diálogo con autoevaluación."),
                preg("En una consulta externa saturada, un R2 te presenta un paciente con dolor inguinal y pide que le digas qué hacer. Al aplicar el método del 'Preceptor de Un Minuto', ¿cuál es tu primer paso?",
                     ["Darle inmediatamente la receta escrita sin preguntarle nada", "Pedirle que se comprometa con una impresión diagnóstica y plan inicial ('¿Cuál es tu diagnóstico más probable y qué estudio pedirías primero?')", "Mandarlo a leer un libro de 500 páginas", "Ver al paciente tú solo fuera de su presencia"], 1,
                     "Pedir compromiso diagnóstico y luego explorar el razonamiento revela rápidamente qué comprende bien y dónde está la brecha de conocimiento."),
                preg("¿Qué consecuencia clínica directa tiene un entorno de baja seguridad psicológica donde los residentes menores temen ser humillados si preguntan?",
                     ["Mejora la disciplina y elimina errores", "Aumenta el riesgo para el paciente porque los residentes ocultan dudas, retrasan pedir ayuda ante complicaciones tempranas y evitan señalar errores de seguridad en quirófano", "Acelera la curva de aprendizaje sin efectos secundarios", "No tiene ningún efecto en la atención médica"], 1,
                     "La evidencia en seguridad del paciente demuestra que el miedo silencia alertas críticas y retrasa el rescate de complicaciones.")
            ],
            "caso": {
                "titulo": "Supervisión quirúrgica segura y remediación docente de un residente menor",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Como R4 estás supervisando junto con tu adscrito a un R2 que realiza su primera fijación con clavo intramedular de tibia. Antes de empezar no hubo Briefing, y a mitad del procedimiento el R2 tiene dificultad repetida para encontrar el punto de entrada suprapatelar correcto, hace tres intentos con el punzón en zona demasiado medial y empieza a ponerse nervioso mientras el tiempo de fluoroscopía sube rápidamente. ¿Cómo intervienes?",
                        "opciones": [
                            {"t": "Pausar serenamente el procedimiento sin regaños, revisar juntos en las proyecciones AP y lateral la referencia exacta medial a la espina tibial lateral y justo anterior a la superficie articular, guiar su mano o ejecutar ese paso clave explicando en voz alta y luego devolverle pasos seguros con debriefing al final", "ok": True, "ir": "n2", "fb": "Excelente intervención docente: proteges la anatomía articular y el tiempo de radiación del paciente, calmas al residente y conviertes el tropiezo en aprendizaje sólido."},
                            {"t": "Quitarle el instrumental con molestia diciendo frente a todos que 'mejor se vaya a escribir notas porque no sirve para clavos'", "ok": False, "ir": "n1", "fb": "Destruye la seguridad psicológica, bloquea el aprendizaje futuro y crea un ambiente hostil en el quirófano."},
                            {"t": "Dejarlo hacer seis intentos más perforando la meseta tibial medial para que 'aprenda a la fuerza'", "ok": False, "ir": "n1", "fb": "Inaceptable: jamás se sacrifica la integridad ósea ni la seguridad del paciente por dejar continuar un paso erróneo."}
                        ]
                    },
                    "n2": {
                        "texto": "Al terminar la cirugía (que culminó con excelente reducción y alineación), te reúnes en privado 3 minutos con el R2 para el debriefing y notas que tiene una brecha real de orientación tridimensional con el arco en C. ¿Qué plan de mejora basado en competencias propones?",
                        "opciones": [
                            {"t": "Pedir primero su autoevaluación, darle retroalimentación específica sobre lo que hizo bien y el ajuste del punto de entrada, y acordar una sesión breve de práctica deliberada en hueso sintético Sawbones con evaluación OSATS antes de su siguiente clavo tibial", "ok": True, "ir": "fin", "fb": "Docencia quirúrgica de primer nivel. Combinas retroalimentación respetuosa, simulación dirigida y evaluación objetiva de progreso."},
                            {"t": "Decirle simplemente 'estuvo todo perfecto' para no incomodarlo", "ok": False, "ir": "n2", "fb": "La falsa indulgencia impide corregir una brecha técnica real y perjudica su formación y a futuros pacientes."},
                            {"t": "Suspenderlo de entrar a quirófanos durante tres meses sin ningún plan de entrenamiento", "ok": False, "ir": "n2", "fb": "Castigar sin remediación práctica no resuelve el déficit de habilidad espacial."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Supervisión docente ejemplar. Protegiste al paciente en tiempo real, mantuviste un entorno de respeto exigente y diseñaste una remediación práctica efectiva en simulador."
                    }
                }
            },
            "guias": [
                {"nombre": "PubMed — The BID Model and Zwisch Scale for Progressive Autonomy in Surgical Education", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33491846/"},
                {"nombre": "PMC — Simulation-Based Training and OSATS Assessment in Orthopaedic Residency", "anio": 2022, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9021843/"},
                {"nombre": "AAOS — Orthopaedic Surgical Simulation and Competency-Based Education Resources", "anio": 2023, "url": "https://www.aaos.org/education/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "r4-lid-jefe-residentes",
            "numero": 4,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Liderazgo del Jefe de Residentes y trabajo interdisciplinario",
            "subtitulo": "Organización de guardias, sesiones clínicas y de morbimortalidad, y resolución de conflictos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Liderazgo de servicio, normativa NOM-001, entregas I-PASS/SBAR, sesiones M&M constructivas y mediación",
            "preguntaInicial": "Dos incidentes serios ocurrieron en tu servicio por entregas de guardia apresuradas en pasillo sin lista escrita, y en la sesión M&M un adscrito reprende públicamente al R1: ¿cómo rediseñas la entrega con I-PASS y cómo reconduces la sesión con liderazgo constructivo?",
            "resumen": {
                "intro": "En el cuarto año de Traumatología y Ortopedia —ya sea desempeñando formalmente el cargo de Jefe de Residentes o liderando un módulo clínico y quirúrgico— tus responsabilidades trascienden la atención individual para abarcar la coordinación humana y operativa de todo el cuerpo de residentes. Organizar roles de guardia equitativos conformes a la normativa, estructurar entregas de guardia sin fugas de información, conducir sesiones de morbimortalidad constructivas y resolver conflictos interpersonales e interdisciplinarios con madurez define la transición definitiva de alumno a líder médico.",
                "secciones": [
                    {
                        "titulo": "Liderazgo de servicio y responsabilidades del Jefe de Residentes",
                        "rotulos": ["Liderazgo de servicio", "Puente institucional", "Justicia distributiva"],
                        "figura": fig_svg("r4-lid-jefe-residentes", "Competencias esenciales del Jefe de Residentes: equidad operativa, entregas SBAR/I-PASS, sesiones M&M y mediación."),
                        "puntos": [
                            "El liderazgo efectivo en una residencia médica no descansa en el autoritarismo ni en el rango jerárquico ('porque soy R4'), sino en el 'liderazgo de servicio' (servant leadership): dar el ejemplo cotidiano en puntualidad, calidad clínica, respeto a los pacientes y disposición para apoyar cuando el servicio se satura.",
                            "El Jefe de Residentes actúa como puente bidireccional entre el profesor titular, los médicos adscritos, la jefatura de enseñanza y los residentes: traduce las prioridades asistenciales en planes viables y, al mismo tiempo, representa con respeto y evidencia las necesidades académicas, logísticas y de bienestar del grupo.",
                            "Una de sus funciones más sensibles es garantizar la justicia distributiva en la asignación de cirugías, rotaciones externas, vacaciones y guardias: el favoritismo, los privilegios opacos o el reparto desigual de cargas destruyen rápidamente la cohesión del equipo.",
                            "La delegación inteligente implica asignar tareas acordes al año de residencia con expectativas claras y verificación de cierre, sin caer ni en la microgestión asfixiante ni en el abandono sin supervisión.",
                            "Mantener comunicación proactiva —reuniones breves mensuales de retroalimentación con los representantes de cada año— permite detectar tensiones, cansancio extremo o fallas logísticas antes de que escalen en crisis.",
                            "La gestión eficaz del tiempo del Jefe de Residentes distingue entre lo urgente y lo importante: reservar bloques fijos semanales para programación académica, revisión de roles y seguimiento administrativo evita que las tareas de coordinación absorban sus horas quirúrgicas y su estudio personal."
                        ]
                    },
                    {
                        "titulo": "Organización de guardias, normativa NOM-001-SSA3 y entregas seguras (I-PASS)",
                        "rotulos": ["NOM-001 residencias", "Mitigación de fatiga", "Entrega I-PASS / SBAR"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Prevención de errores por fatiga y entregas de guardia estandarizadas en servicios de trauma."),
                        "puntos": [
                            "En México, la NOM-001-SSA3-2012 (y su actualización normativa sobre organización y funcionamiento de residencias médicas) regula los derechos y obligaciones de los médicos residentes, estableciendo lineamientos sobre jornadas, frecuencia de guardias (habitualmente esquema máximo ABCD o equivalente institucional sin castigos arbitrarios), descansos y supervisión docente.",
                            "La privación severa de sueño (>24 horas continuas sin descanso) deteriora la coordinación psicomotora, el tiempo de reacción y el juicio clínico de manera comparable a una intoxicación alcohólica leve; planificar roles previsibles, descansos reales postguardia y relevos en turnos saturados protege la seguridad del paciente.",
                            "Uno de los momentos de mayor vulnerabilidad hospitalaria es la entrega de guardia: hasta dos tercios de los eventos centinela por falla de comunicación involucran transiciones de turno incompletas o verbales sin registro.",
                            "Implementar el formato estructurado I-PASS en cada entrega de guardia ortopédica reduce significativamente los errores prevenibles: I (Illness severity — severidad del paciente: estable, vigilancia, inestable), P (Patient summary — resumen diagnóstico y cirugía/estado neurovascular), A (Action list — pendientes concretos con horario), S (Situation awareness — contingencias 'si pasa X, hacer Y') y S (Synthesis by receiver — síntesis en voz alta de quien recibe).",
                            "En situaciones urgentes por teléfono o pasillo con otro servicio, usar SBAR (Situación, Antecedentes/Background, Evaluación/Assessment y Recomendación) garantiza respuestas rápidas y precisas.",
                            "Un buen rol de guardias se publica con al menos 2–3 semanas de anticipación, respeta de forma equitativa días festivos y fines de semana, cuenta con un sistema transparente de permutas autorizadas y garantiza supervisión real escalonada (R1/R2 respaldados por R3/R4 y adscrito localizable)."
                        ]
                    },
                    {
                        "titulo": "Dirección de sesiones clínicas, radiográficas y de Morbimortalidad (M&M)",
                        "rotulos": ["Pase radiográfico", "Sesión M&M sistémica", "Cierre con protocolo"],
                        "figura": fig_svg("r4-lid-jefe-residentes", "Estructura de una Sesión de Morbimortalidad moderna orientada a la mejora sistémica y aprendizaje colectivo."),
                        "puntos": [
                            "El pase de visita radiográfico matutino de Traumatología y Ortopedia es la joya docente de la especialidad: bien conducido (puntual, con proyecciones ortogonales completas, clasificación clara, plan preoperatorio y crítica técnica respetuosa de las reducciones de la guardia), forma el criterio quirúrgico en 30 minutos diarios.",
                            "Las sesiones de Morbimortalidad (M&M) representan la oportunidad más valiosa para transformar complicaciones reales en aprendizaje institucional, pero fracasan si degeneran en inquisiciones humillantes o, por el contrario, en excusas complacientes donde nadie analiza los errores.",
                            "Una M&M de alta calidad sigue un guion estandarizado y confidencial: 1) selección objetiva de casos (reingresos, infecciones, fallas de fijación, lesiones neurovasculares, defunciones); 2) presentación breve y cronológica de hechos sin señalar culpables personales; 3) análisis estructurado de factores humanos, técnicos y del sistema (modelo de Ishikawa/Reason); 4) revisión breve de evidencia relevante; y 5) definición de 1 o 2 acciones concretas de mejora con responsable y fecha de seguimiento.",
                            "Mantener un calendario académico semestral equilibrado —combinando clases del temario oficial, sesiones bibliográficas críticas, talleres de simulación y M&M— prepara sólidamente a todos los años para sus exámenes universitarios y de consejo.",
                            "Fomentar que los R1–R3 presenten con plantillas limpias, referencias primarias verificadas y apego estricto al tiempo asignado eleva la calidad académica de todo el hospital.",
                            "Llevar una bitácora de acuerdos derivados de las sesiones de Morbimortalidad —revisando al mes siguiente si se corrigió el protocolo de antibióticos, la vigilancia de yesos o la programación de trauma— demuestra al equipo que analizar errores sirve realmente para salvar pacientes."
                        ]
                    },
                    {
                        "titulo": "Trabajo interdisciplinario efectivo en Trauma y Ortopedia",
                        "rotulos": ["Ortogeriatría", "Anestesia y enfermería", "Trabajo horizontal"],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Coordinación interdisciplinaria entre ortopedia, anestesiología, enfermería, geriatría y rehabilitación."),
                        "puntos": [
                            "El ortopedista moderno nunca trabaja aislado: los mejores resultados clínicos en politrauma, fractura de cadera geriátrica, infecciones periprotésicas y sarcomas provienen de equipos interdisciplinarios verdaderamente integrados.",
                            "En el modelo de ortogeriatría (manejo conjunto diario entre ortopedia y geriatría/medicina interna desde urgencias), la mortalidad a un año tras fractura de cadera, el delirio y la estancia hospitalaria disminuyen significativamente frente al modelo tradicional de interconsultas fragmentadas.",
                            "En infección periprotésica y osteomielitis compleja, la unidad multidisciplinaria de infección osteoarticular (ortopedia, infectología, microbiología, cirugía plástica y nutrición) logra tasas muy superiores de erradicación y salvamento de extremidad.",
                            "La relación con enfermería quirúrgica, anestesiología, radiología y fisioterapia define el clima y la seguridad del quirófano: conocer sus nombres, valorar sus alertas de seguridad, comunicar con anticipación necesidades de sangre, posicionamiento o equipo especial y reconocer públicamente su labor construye aliados invaluables.",
                            "Cuando surja una discrepancia técnica con otro servicio (por ejemplo, criterios de optimización preoperatoria en un anciano con fractura de cadera), resolverla mediante diálogo médico directo basado en guías clínicas —y no mediante notas pasivo-agresivas en el expediente— acelera la atención y protege al paciente.",
                            "En servicios de rehabilitación y terapia física, compartir notas claras de alta quirúrgica especificando estabilidad alcanzada, límites reales de carga (descarga, parcial o total) y restricciones de arcos evita confusiones que puedan comprometer la fijación o provocar rigidez."
                        ]
                    },
                    {
                        "titulo": "Resolución constructiva de conflictos y manejo de conversaciones difíciles",
                        "rotulos": ["Intervención temprana", "Escucha en privado", "Enfoque en hechos"],
                        "figura": fig_svg("r4-lid-jefe-residentes", "Pasos prácticos para mediar conflictos intragrupales e interservicios sin escalada emocional."),
                        "puntos": [
                            "Los conflictos dentro de un servicio de residencia (desequilibrio percibido de cargas, choque de personalidades bajo fatiga, incumplimiento de tareas o roces con otros departamentos) son inevitables; lo que determina el daño es ignorarlos hasta que estallan o manejarlos con parcialidad.",
                            "Principio de intervención temprana y privada: abordar cualquier conflicto cara a cara, en un espacio tranquilo, escuchando primero a todas las partes involucradas sin prejuzgar ni ventilar chismes en pasillos o chats grupales.",
                            "Separar a las personas del problema (método de negociación basada en principios): hablar desde hechos observables y su impacto en el paciente o el equipo ('en las últimas dos guardias quedaron pendientes tres valoraciones sin avisar'), evitando ataques al carácter ('eres irresponsable').",
                            "Buscar acuerdos explícitos, medibles y con fecha de revisión; si el conflicto involucra acoso, hostigamiento, discriminación, consumo de sustancias o riesgo grave para pacientes, el Jefe de Residentes NO debe ocultarlo ni intentar resolverlo informalmente, sino escalarlo de inmediato al profesor titular y a la jefatura de enseñanza conforme al protocolo institucional.",
                            "Aprender a manejar conversaciones difíciles con serenidad, firmeza y empatía durante tu año de R4 te prepara para dirigir cualquier equipo quirúrgico o departamento en el futuro.",
                            "La inteligencia emocional aplicada al liderazgo —autoconciencia ante el propio cansancio, autorregulación para no reaccionar impulsivamente bajo presión y empatía hacia el punto de vista ajeno— distingue a los líderes duraderos de los jefes meramente transitorios."
                        ]
                    },
                    {
                        "titulo": "Ética de la comunicación digital interna y cohesión del equipo",
                        "rotulos": ["Respeto en horarios", "Canales institucionales", "Reconocimiento genuino"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Prácticas saludables de comunicación y cohesión grupal dentro del servicio de ortopedia."),
                        "puntos": [
                            "Los grupos de mensajería interna de residentes suelen convertirse en fuentes de estrés constante o de fugas de datos clínicos (LFPDPPP) si carecen de reglas claras: establecer normas explícitas sobre anonimización estricta, uso exclusivo para logística operativa (no datos identificables de pacientes) y respeto a los horarios de descanso cuando no exista una urgencia real.",
                            "El reconocimiento genuino y específico del buen trabajo —agradecer a un R1 tras una guardia extenuante bien llevada o reconocer a la instrumentista que anticipó un implante— genera un efecto multiplicador sobre la moral y el compromiso del equipo.",
                            "El Jefe de Residentes también debe saber pedir ayuda y cuidar sus propios límites: asumir toda la carga solo conduce rápidamente al agotamiento y al resentimiento; compartir responsabilidades con los demás R4 construye liderazgo colectivo.",
                            "Al final del ciclo, preparar una transición ordenada de dos a cuatro semanas con el R3 entrante (entregando calendarios, contactos de bancos/proveedores, protocolos de sesiones y lecciones aprendidas) garantiza la continuidad de las mejoras logradas.",
                            "El legado más valioso de un gran Jefe de Residentes no es que todos le hayan temido, sino dejar un servicio más humano, mejor organizado y clínicamente más seguro que el que recibió.",
                            "Promover pequeños rituales de integración sana y apoyo entre generaciones —como dar una bienvenida estructurada con manual operativo a los nuevos R1 en marzo— acorta su curva de adaptación y fortalece la identidad positiva del servicio."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas operativas del Jefe de Residentes y liderazgo interdisciplinario",
                    "columnas": ["Escenario", "Herramienta recomendada", "Resultado clave esperado"],
                    "filas": [
                        ["Entrega de guardia", "Formato I-PASS (severidad, resumen, acciones, contingencias, síntesis)", "Elimina pendientes olvidados y reduce errores de transición"],
                        ["Comunicación urgente", "SBAR (Situación, Antecedentes, Evaluación, Recomendación)", "Decisiones rápidas y claras con anestesia, UCI o adscritos"],
                        ["Sesión M&M", "Análisis sistémico no punitivo + plan de acción con fecha", "Convierte complicaciones en mejoras reales de protocolo"],
                        ["Conflicto laboral", "Diálogo privado temprano centrado en hechos y metas comunes", "Desescala tensiones sin dañar cohesión ni atención"],
                        ["Fractura de cadera", "Co-manejo ortogeriátrico integrado desde urgencias", "Reduce mortalidad, delirio y tiempo a quirófano (<48 h)"]
                    ]
                },
                "banderas_rojas": [
                    "Entregas de guardia apresuradas, exclusivamente verbales y sin lista de pendientes ni contingencias ('si sangra o pierde pulso, hacer X').",
                    "Utilizar el cargo de Jefe de Residentes para acaparar cirugías, otorgar privilegios a amigos o imponer guardias de castigo arbitrarias fuera de norma.",
                    "Convertir la sesión de Morbimortalidad en un juicio público humillante contra un residente en lugar de un análisis sistémico constructivo.",
                    "Resolver discrepancias con anestesiología o medicina interna escribiendo indirectas agresivas en las notas del expediente clínico en vez de dialogar directamente."
                ],
                "perlas": [
                    "La 'S' final de I-PASS (Síntesis en voz alta por quien recibe la guardia) es el paso que con más frecuencia se omite y el que más errores previene.",
                    "Nunca uses el expediente clínico como campo de batalla para pelear con otros servicios: el expediente es un documento médico-legal que leen los pacientes y los jueces.",
                    "Predica con el ejemplo, distribuye oportunidades con transparencia y escucha en privado antes de juzgar: esa es la fórmula del liderazgo respetado.",
                    "Una Sesión de Morbimortalidad verdadera no termina cuando se apaga el proyector: termina al mes siguiente cuando auditas si el protocolo modificado redujo realmente las infecciones, los retrasos antibióticos o las fallas de vigilancia.",
                    "Planear una entrega formal del cargo de Jefe de Residentes durante las últimas semanas con el R3 entrante —compartiendo calendarios, bitácoras de sesiones y contactos interdisciplinarios— preserva el progreso institucional para la siguiente generación."
                ]
            },
            "guion": {
                "entrada": "En este cuarto tema hablamos de liderazgo en la vida real hospitalaria: el rol del Jefe de Residentes, la organización justa de guardias, las entregas seguras de turno, las sesiones de morbimortalidad y el trabajo en equipo con otras especialidades.",
                "puentes": [
                    "Comencemos por redefinir qué significa ser un gran Jefe de Residentes bajo el principio de liderazgo de servicio y justicia distributiva.",
                    "Revisemos la organización normativa de guardias bajo la NOM-001, el impacto real de la fatiga y cómo blindar cada cambio de turno con los formatos I-PASS y SBAR.",
                    "Pasemos a las sesiones que construyen cultura académica: el pase radiográfico diario y cómo dirigir una sesión de morbimortalidad verdaderamente útil y no punitiva.",
                    "Analicemos ahora el valor demostrado del trabajo interdisciplinario —ortogeriatría, unidades de infección osteoarticular y alianza con enfermería y anestesiología.",
                    "Veamos un método práctico y sereno para mediar conflictos dentro del servicio y saber cuándo escalar situaciones graves a las autoridades docentes.",
                    "Y cerraremos con buenas prácticas de comunicación interna, reconocimiento del equipo y entrega ordenada del cargo a la siguiente generación."
                ],
                "cierre": "Un líder médico auténtico hace que todos a su alrededor trabajen mejor y con mayor seguridad. Cuida la equidad, protege las entregas de guardia, construye puentes con otros servicios y deja siempre el servicio mejor de como lo encontraste."
            },
            "tarjetas": [
                card("¿Qué significa cada letra del acrónimo I-PASS para entregas de guardia seguras?", "I: Illness severity (severidad), P: Patient summary (resumen), A: Action list (pendientes), S: Situation awareness (contingencias), S: Synthesis by receiver (síntesis de quien recibe)."),
                card("¿Qué significa SBAR en comunicación clínica urgente interdisciplinaria?", "Situación, Antecedentes (Background), Evaluación (Assessment) y Recomendación."),
                card("¿Qué norma oficial mexicana regula la organización y funcionamiento de las residencias médicas?", "La NOM-001-SSA3-2012 (y sus actualizaciones regulatorias sobre educación en salud y residencias médicas)."),
                card("¿Cuál es el efecto fisiológico de trabajar más de 24 horas continuas sin descanso sobre el desempeño quirúrgico?", "Deteriora atención, coordinación y toma de decisiones de forma equiparable a una intoxicación alcohólica leve, elevando errores evitables."),
                card("¿Cuál es el principio fundamental del 'liderazgo de servicio' en el Jefe de Residentes?", "Liderar con el ejemplo clínico, equidad distributiva y apoyo operativo al equipo, no mediante autoritarismo ni privilegios personales."),
                card("¿Cuál es el objetivo principal de una Sesión de Morbimortalidad (M&M) moderna?", "Analizar de forma estructurada y no punitiva factores técnicos y sistémicos de complicaciones para implementar mejoras concretas de protocolo."),
                card("¿Qué beneficio clínico comprobado tiene el modelo de co-manejo ortogeriátrico en fractura de cadera?", "Acorta tiempo a cirugía, reduce delirio y complicaciones médicas, acorta estancia hospitalaria y disminuye la mortalidad."),
                card("¿Qué especialidades integran idealmente una unidad multidisciplinaria de infección osteoarticular compleja?", "Traumatología y Ortopedia, Infectología, Microbiología, Cirugía Plástica/Reconstructiva, Radiología y Nutrición/Rehabilitación."),
                card("¿Cómo debe manejarse una discrepancia técnica con anestesiología o medicina interna sobre un paciente?", "Mediante comunicación directa, respetuosa y basada en guías clínicas —jamás mediante notas pasivo-agresivas en el expediente clínico."),
                card("¿Cuál es el primer paso ante un conflicto interpersonal entre residentes del servicio?", "Intervenir tempranamente en privado, escuchar activamente a ambas partes sin prejuzgar y enfocar la conversación en hechos concretos y bienestar del paciente."),
                card("¿Qué situaciones obligan al Jefe de Residentes a escalar formalmente un caso a dirección/enseñanza en lugar de mediarlo informalmente?", "Denuncias de acoso, hostigamiento, discriminación, consumo de sustancias, vulneración grave de seguridad del paciente o conducta temeraria."),
                card("¿Qué paso asegura la continuidad de mejoras al terminar el año como Jefe de Residentes?", "Una transición planificada de 2–4 semanas con el R3 entrante entregando calendarios, protocolos, contactos clave y aprendizajes operativos.")
            ],
            "preguntas": [
                preg("Durante la entrega de guardia matutina en un servicio de Trauma con 35 hospitalizados, el residente saliente menciona rápido de memoria solo tres pacientes y se retira sin confirmar si el residente entrante anotó la vigilancia neurovascular de un paciente con fractura de meseta tibial. ¿Qué elemento de I-PASS se omitió de forma crítica?",
                     ["Únicamente el nombre del hospital", "La lista estructurada de acciones pendientes (A), conciencia situacional/contingencias (S) y la síntesis confirmatoria por quien recibe (S)", "La firma del paciente", "El código postal de los hospitalizados"], 1,
                     "Sin lista concreta de pendientes, contingencias ('si aumenta dolor o parestesias, valorar compartimental') ni síntesis de quien recibe, los pacientes de alto riesgo quedan desprotegidos."),
                preg("Un médico internista difiere contigo sobre posponer 4 días la cirugía de una anciana de 81 años con fractura de cadera por un soplo sistólico benigno estable sin síntomas. ¿Cuál es la conducta interdisciplinaria más profesional y efectiva?",
                     ["Escribir una nota sarcástica en el expediente culpando a Medicina Interna si la paciente muere", "Hablar directamente en persona o por teléfono con el internista, revisar juntos los hallazgos y la evidencia de guías sobre riesgo de demorar >48 h vs evaluación cardiológica rápida dirigida, y acordar un plan común", "Operar a escondidas sin avisar a anestesiología", "Esperar 10 días sin hacer nada"], 1,
                     "El diálogo colegiado basado en evidencia resuelve rápidamente cuellos de botella en beneficio del paciente y preserva el respeto interservicios."),
                preg("Como Jefe de Residentes debes moderar la sesión mensual de Morbimortalidad sobre un caso de infección profunda tras osteosíntesis de pilón tibial. ¿Cuál es el enfoque correcto de moderación?",
                     ["Señalar públicamente al residente que cerró la herida como culpable único", "Presentar la cronología objetiva, analizar factores biológicos y sistémicos (estado de partes blandas, ventana quirúrgica, profilaxis, control glucémico) y concluir con un ajuste verificable del protocolo del servicio", "Omitir presentar el caso para que el servicio se vea perfecto", "Cambiar el tema a una clase teórica sin analizar el caso"], 1,
                     "La M&M sistémica transforma complicaciones reales en mejores protocolos institucionales sin destruir la seguridad psicológica."),
                preg("Dos residentes de segundo año tienen una discusión fuerte en el pasillo frente a familiares por el reparto de ingresos en urgencias. Como Jefe de Residentes, ¿qué acción tomas inmediatamente?",
                     ["Unirte a gritarles en el pasillo para imponer autoridad", "Desescalar con calma, llevarlos a un área privada lejos de pacientes y familiares, escuchar a ambos por separado/juntos centrándose en hechos objetivos y establecer reglas claras y equitativas de distribución", "Ignorarlo completamente hasta el fin de año", "Imponer guardias de castigo a ambos sin preguntar qué ocurrió"], 1,
                     "Proteger el entorno de pacientes y familias, escuchar con imparcialidad en privado y fijar criterios justos resuelve conflictos de raíz."),
                preg("¿Qué conducta del Jefe de Residentes destruye más rápidamente la confianza y cohesión del grupo de residentes?",
                     ["Publicar los roles de guardias y rotaciones con anticipación y criterios transparentes", "El favoritismo opaco al asignar cirugías y guardias o aprovechar el cargo para eludir responsabilidades clínicas", "Realizar reuniones mensuales breves de escucha", "Exigir puntualidad en el pase radiográfico"], 1,
                     "La percepción de injusticia distributiva y privilegios personales erosiona de inmediato la moral y credibilidad del liderazgo."),
                preg("Necesitas comunicar por teléfono al anestesiólogo de guardia en 30 segundos el deterioro agudo de un politraumatizado con fractura pélvica que requiere pasar de inmediato a empaquetamiento y fijación externa. ¿Qué estructura de comunicación optimiza la respuesta?",
                     ["Relatar en desorden la infancia del paciente", "Formato SBAR: Situación actual (choque refractario), Antecedentes (trauma pélvico APC III, transfusión), Evaluación (inestabilidad hemodinámica) y Recomendación (sala inmediata de trauma y transfusión masiva)", "Mandar un emoji en un chat grupal", "Dejar un recado con un camillero"], 1,
                     "SBAR sintetiza en segundos los datos vitales y la acción requerida, evitando ambigüedades en emergencias."),
                preg("Una residente menor te confía en privado una situación reiterada de hostigamiento y trato denigrante por parte de un integrante del hospital. ¿Cuál es tu deber ético e institucional como Jefe de Residentes?",
                     ["Pedirle que aguante porque 'así siempre ha sido la residencia'", "Escucharla con respeto y confidencialidad, validar su reporte y acompañarla a activar el canal formal institucional (jefatura de enseñanza / comité de ética / protocolo de cero tolerancia) sin encubrimiento", "Ventilar el asunto en el grupo de chat de residentes", "Minimizarlo si la persona señalada opera muy bien"], 1,
                     "El acoso y hostigamiento jamás se toleran ni se encubren; requieren protección de la persona afectada y activación inmediata de canales institucionales."),
                preg("¿Por qué el co-manejo ortogeriátrico integrado supera al esquema tradicional de interconsultas aisladas en adultos mayores con fractura de cadera?",
                     ["Porque elimina la cirugía en la mayoría de pacientes", "Porque la valoración conjunta diaria desde urgencias optimiza anticoagulación, electrolitos, analgesia, prevención de delirio y movilización temprana, reduciendo mortalidad y estancia", "Porque sustituye al anestesiólogo", "Porque cuesta más caro y dura más días"], 1,
                     "La atención coordinada entre ortopedia y geriatría/medicina interna ataca directamente las causas médicas de mortalidad perioperatoria.")
            ],
            "caso": {
                "titulo": "Liderazgo del Jefe de Residentes ante crisis de entregas de guardia y saturación del servicio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres Jefe de Residentes en un hospital de trauma de alto volumen. En la última semana ocurrieron dos incidentes serios tras el cambio de turno matutino: un paciente con fractura abierta no recibió su segunda dosis de cefazolina por 10 horas y otro con yeso braquipalmar con edema progresivo no fue revalorado hasta que enfermería avisó por dolor intenso. Al investigar notas que las entregas de guardia se hacen de pie en el pasillo en 5 minutos sin lista escrita. ¿Qué intervención de liderazgo implementas?",
                        "opciones": [
                            {"t": "Implementar una entrega de guardia estructurada obligatoria con lista escrita/electrónica bajo formato I-PASS (resaltando pacientes de vigilancia neurovascular y antibióticos horarios), en espacio tranquilo con síntesis confirmatoria de quien recibe y auditoría semanal durante un mes", "ok": True, "ir": "n2", "fb": "Liderazgo operativo excelente: atacas la causa sistémica de la fuga de información con una herramienta validada internacionalmente (I-PASS)."},
                            {"t": "Poner guardias de castigo a los dos R1 involucrados sin cambiar el método de entrega", "ok": False, "ir": "n1", "fb": "Medida punitiva ineficaz: castigar individuos sin corregir un proceso de entrega desordenado garantiza que el error se repita la próxima semana."},
                            {"t": "Pedirle a enfermería que se encargue de todo porque los residentes están muy ocupados", "ok": False, "ir": "n1", "fb": "Abdicar la responsabilidad médica de vigilancia y coordinación agrava el riesgo para el paciente y daña la relación interdisciplinaria."}
                        ]
                    },
                    "n2": {
                        "texto": "Dos semanas después, en la sesión mensual de Morbimortalidad se analiza precisamente aquel caso de edema progresivo bajo yeso (resuelto oportunamente abriendo el yeso a tiempo sin síndrome compartimental establecido). Durante la sesión, un adscrito comienza a reprender duramente al R1 frente a todo el auditorio. ¿Cómo ejerces tu liderazgo con respeto y firmeza?",
                        "opciones": [
                            {"t": "Reconducir serenamente la discusión hacia el análisis sistémico (cómo la ausencia de una lista de vigilancia estructurada favoreció el retraso), mostrar los primeros resultados positivos del nuevo protocolo I-PASS y cerrar con una regla clara de revaloración neurovascular programada en todo paciente inmovilizado", "ok": True, "ir": "fin", "fb": "Gran madurez y liderazgo. Proteges la seguridad psicológica del equipo sin perder rigor clínico y consolidas una mejora institucional duradera."},
                            {"t": "Unirte a la crítica dura contra el R1 para quedar bien con el adscrito", "ok": False, "ir": "n2", "fb": "Falla de liderazgo: abandonar a un residente menor ante una crítica no constructiva destruye la confianza de todo el grupo."},
                            {"t": "Interrumpir la sesión y cancelarla sin analizar las lecciones del caso", "ok": False, "ir": "n2", "fb": "Cerrar el análisis desperdicia una oportunidad valiosa de aprendizaje colectivo; lo correcto es encauzarlo constructivamente."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Liderazgo de servicio consolidado. Transformaste dos cuasifallas graves en un sistema confiable de entregas I-PASS y condujiste una sesión M&M constructiva y respetuosa."
                    }
                }
            },
            "guias": [
                {"nombre": "DOF México — NOM-001-SSA3-2012 Educación en salud: organización y funcionamiento de residencias médicas", "anio": 2013, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5284147&fecha=04/01/2013"},
                {"nombre": "PubMed — I-PASS Handoff Bundle and Reduction of Preventable Medical Errors", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/25372088/"},
                {"nombre": "PMC — Orthogeriatric Co-Management and Multidisciplinary Bone Infection Units", "anio": 2022, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9182315/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "r4-lid-certificacion-bienestar",
            "numero": 5,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Certificación profesional y bienestar del cirujano ortopedista",
            "subtitulo": "Preparación para el Consejo Mexicano de Ortopedia y Traumatología (CMOT), ergonomía y prevención del burnout",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Certificación CMOT/CONACEM, ergonomía quirúrgica, bioseguridad ocupacional y prevención del burnout",
            "preguntaInicial": "A dos meses del examen del CMOT sufres una punción sangrante con alambre de cerclaje durante una cirugía nocturna y además detectas señales de burnout severo en un compañero R4: ¿qué protocolo inmediato sigues ante la exposición biológica y cómo abordas la prevención del desgaste y la certificación?",
            "resumen": {
                "intro": "Al completar los cuatro años de residencia en Traumatología y Ortopedia culminas una etapa extraordinaria, pero apenas comienza una carrera quirúrgica que puede extenderse treinta o cuarenta años. En este tema final de la residencia consolidamos tres pilares que determinarán la solidez y longevidad de tu vida profesional: la acreditación de excelencia ante el Consejo Mexicano de Ortopedia y Traumatología (CMOT), el cuidado ergonómico de tu cuerpo frente a las altas demandas físicas del quirófano ortopédico y la prevención activa del síndrome de desgaste profesional (burnout) para construir una práctica sostenible, plena y segura.",
                "secciones": [
                    {
                        "titulo": "Certificación ante el Consejo Mexicano de Ortopedia y Traumatología (CMOT)",
                        "rotulos": ["CONACEM y CMOT", "Requisitos y examen", "Recertificación 5 años"],
                        "figura": fig_svg("r4-lid-certificacion-bienestar", "Pilares del egresado de TyO: certificación CMOT, ergonomía quirúrgica preventiva y salud mental sostenible."),
                        "puntos": [
                            "En México, la Ley General de Salud (Artículos 81 y 272 Bis) establece que para realizar procedimientos médico-quirúrgicos de especialidad se requiere cédula de especialidad expedida por autoridad educativa competente y certificado vigente de especialista otorgado por el consejo de la especialidad avalado por el Comité Normativo Nacional de Consejos de Especialidades Médicas (CONACEM).",
                            "El Consejo Mexicano de Ortopedia y Traumatología (CMOT) es el organismo académico encargado de certificar que el egresado posee los conocimientos, el criterio clínico y los estándares éticos necesarios para ejercer de forma independiente, así como de coordinar la vigencia de certificación (recertificación) cada 5 años mediante créditos de educación médica continua o examen.",
                            "La certificación vigente del CMOT no es solo un requisito formal para ingresar al cuerpo médico de hospitales privados certificados, convenios con aseguradoras y concursos institucionales: es un compromiso público de calidad y actualización continua ante nuestros pacientes.",
                            "La preparación estratégica para el examen de certificación debe iniciar al menos 6 a 9 meses antes del egreso con un calendario estructurado por dominios: ciencias básicas y biomecánica, trauma de extremidades y pelvis, ortopedia pediátrica, columna, reconstrucción articular/artroplastia, medicina deportiva, cirugía de mano/pie, oncología musculoesquelética, infecciones y marco ético-normativo.",
                            "El método de estudio con mayor retención probada científicamente combina recuperación activa (resolución diaria de casos clínicos tipo examen con justificación de distractores) y repetición espaciada (tarjetas SM-2), priorizando las áreas más débiles en lugar de releer pasivamente temas que ya dominas.",
                            "Revisar oportunamente la convocatoria oficial vigente del CMOT (documentación universitaria de residencia, constancia de tesis/titulación, fechas de inscripción y formato del examen) evita tropiezos administrativos de último minuto."
                        ]
                    },
                    {
                        "titulo": "Estrategia para casos clínicos complejos y educación médica continua",
                        "rotulos": ["Estructura de respuesta", "Seguridad primero", "Aprendizaje vitalicio"],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Razonamiento clínico estructurado basado en evidencia para el examen de consejo y la práctica diaria."),
                        "puntos": [
                            "Tanto en exámenes de casos clínicos como en la defensa oral ante sinodales, una respuesta ordenada proyecta madurez de especialista: 1) estabilización inicial y seguridad vital/neurovascular (ATLS/descartar urgencias ocultas); 2) exploración dirigida e imagen precisa; 3) diagnóstico y clasificación relevante para el tratamiento; 4) plan terapéutico justificado (indicaciones conservadoras vs quirúrgicas); y 5) manejo de complicaciones previsibles.",
                            "Dos errores clásicos en evaluaciones de especialidad son 'saltarse el ABC o la exploración neurovascular' para ir directo al nombre de un implante, y proponer cirugías agresivas en fracturas o artrosis donde el manejo conservador es claramente de primera elección.",
                            "Al egresar del R4, la vida útil del conocimiento médico específico es corta: implantes, guías de tromboprofilaxis, antibióticos y técnicas artroscópicas evolucionan cada lustro. Diseñar un hábito sostenible de actualización (leer 2–3 artículos originales al mes, asistir a congresos académicos de calidad, participar en sesiones interhospitalarias y cursos prácticos en cadáver) mantiene tu vigencia clínica.",
                            "Evaluar con honestidad si cursar una alta especialidad (fellowship en columna, reemplazo articular, trauma complejo, pediatría, deporte, mano o tumores) o consolidar una práctica integral de Traumatología y Ortopedia debe basarse en vocación real, necesidad epidemiológica de tu región y proyecto de vida personal.",
                            "Construir una red de mentores y colegas de confianza a quienes puedas consultar un caso difícil a lo largo de toda tu carrera es una de las mayores fortalezas de la práctica madura.",
                            "Participar activamente en colegios estatales y federaciones nacionales de Traumatología y Ortopedia (como FEMECOT o el Colegio Mexicano de Ortopedia) facilita el acceso a créditos de recertificación, actualización normativa y vínculos académicos duraderos."
                        ]
                    },
                    {
                        "titulo": "Ergonomía quirúrgica: protegiendo tu columna, cuello y manos por 30 años",
                        "rotulos": ["Lesiones MSK 60–80 %", "Altura de mesa/monitor", "Delantal dos piezas"],
                        "figura": fig_png("asepsia-nb3-vestido-quirurgico", "Postura ergonómica en quirófano, equipo emplomado de dos piezas y protección musculoesquelética del cirujano."),
                        "puntos": [
                            "Traumatología y Ortopedia es una de las especialidades físicamente más demandantes: las encuestas internacionales reportan que entre 60 % y 80 % de los ortopedistas experimentan trastornos musculoesqueléticos ocupacionales (cervicalgia, hernia discal cervical/lumbar, tendinopatía de manguito rotador y síndrome del túnel del carpo), obligando a algunos a reducir su actividad quirúrgica prematuramente.",
                            "El principal enemigo cervical es la flexión sostenida del cuello >20°–30° durante horas (cada 15° adicionales de flexión multiplica la carga sobre los discos cervicales), agravada por lupas quirúrgicas con ángulo de declinación insuficiente o lámparas frontales mal balanceadas.",
                            "Reglas prácticas de ergonomía en sala: 1) ajustar la altura de la mesa quirúrgica a nivel del ombligo/antebrazos en 90°–110° del cirujano principal (usar bancos estables para ayudantes de menor estatura); 2) en artroscopia, colocar el monitor directamente enfrente (no rotado lateralmente) y ligeramente por debajo de la línea de los ojos (10°–15° abajo) para mantener el cuello neutro; y 3) usar tapetes antifatiga y calzado de soporte adecuado.",
                            "Respecto al blindaje radiológico, sustituir los delantales emplomados pesados de una sola pieza (que cargan todo el peso sobre hombros y columna cervical) por conjuntos livianos sin plomo de dos piezas (chaleco + falda que transfieren >50 % del peso a la pelvis) reduce drásticamente el dolor lumbar y cervical.",
                            "Incorporar micropausas intraoperatorias de 30–60 segundos cada 45–60 minutos en cirugías prolongadas (soltar hombros, extender cuello, movilizar muñecas) y un programa regular de fortalecimiento de core y cintura escapular fuera del hospital protege tu longevidad quirúrgica.",
                            "Al utilizar herramientas de alto esfuerzo manual (cizallas, dobladores de placas, pinzas de reducción y martillos), mantener la muñeca en posición neutra en lugar de desviación cubital extrema y aprovechar brazos de palanca adecuados previene epicondilitis, tendinitis de De Quervain y atrapamiento del nervio mediano."
                        ]
                    },
                    {
                        "titulo": "Salud ocupacional integral: exposición biológica, ruido y humo quirúrgico",
                        "rotulos": ["Doble guante", "Punzocortantes seguros", "Ruido y humo"],
                        "figura": fig_svg("r4-lid-certificacion-bienestar", "Medidas de autoprotección física y biológica cotidianas del cirujano ortopedista en quirófano."),
                        "puntos": [
                            "Las perforaciones de guantes ocurren en 15 % a 40 % de las cirugías ortopédicas por contacto con espículas óseas afiladas, alambres de cerclaje y agujas; utilizar sistemáticamente DOBLE GUANTE con indicador de perforación de color reduce en >70–80 % el contacto directo de sangre con la piel.",
                            "Emplear técnica de 'zona neutra' (hands-free passing: dejar el bisturí o instrumento punzocortante en una charola intermedia en lugar de pasarlo mano a mano), nunca reencapuchar agujas y usar protección ocular completa (gafas emplomadas o careta contra salpicaduras de hueso/sangre al usar sierra oscilante o lavado pulsátil) previene exposiciones a VIH, VHB y VHC.",
                            "Si ocurre una punción accidental o salpicadura en mucosas, suspender la manipulación, lavar inmediatamente con agua y jabón (sin exprimir violentamente la herida), reportar de inmediato a Medicina Preventiva/Epidemiología e iniciar profilaxis posexposición (PEP) dentro de las primeras horas (idealmente <2 h, máximo 72 h) según serologías del paciente fuente.",
                            "Otros riesgos frecuentemente olvidados en quirófano ortopédico incluyen el trauma acústico crónico por sierras oscilantes, fresas y martilleo (que superan 90–100 dB en picos) y la inhalación de humo quirúrgico de electrocauterio y vapores de metilmetacrilato (cemento óseo: usar siempre sistemas de mezclado al vacío para reducir exposición respiratoria).",
                            "Mantener esquema de vacunación completo (hepatitis B con títulos de anticuerpos confirmados, influenza anual, tétanos y refuerzos) es responsabilidad profesional básica.",
                            "Durante cirugías en pacientes con patógenos transmisibles por sangre conocidos no se discrimina jamás la atención: se aplican las precauciones universales estándar de forma rigurosa para todos los pacientes por igual, pues muchos portadores desconocen su estado serológico."
                        ]
                    },
                    {
                        "titulo": "Síndrome de desgaste profesional (Burnout) y salud mental del cirujano",
                        "rotulos": ["Tríada de Maslach", "Señales tempranas", "Pedir ayuda sin estigma"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Prevención del desgaste profesional y cuidado de la salud mental como pilar de seguridad del paciente."),
                        "puntos": [
                            "La OMS (CIE-11) clasifica el burnout como un fenómeno ocupacional derivado de estrés laboral crónico mal gestionado, caracterizado por la tríada de Maslach: 1) agotamiento emocional profundo; 2) despersonalización o cinismo creciente hacia pacientes y colegas; y 3) sensación de baja realización profesional.",
                            "Entre 40 % y 55 % de los residentes y especialistas en cirugía ortopédica reportan síntomas significativos de burnout en algún momento de su trayectoria; lejos de ser una 'debilidad personal', está impulsado por jornadas extremas, carga burocrática excesiva, miedo a demandas, aislamiento tras complicaciones y desequilibrio vida-trabajo.",
                            "El burnout tiene consecuencias clínicas graves: se asocia directamente con mayor tasa de errores médicos, menor empatía con los pacientes, aumento de conflictos interpersonales, depresión, abuso de sustancias y riesgo elevado de ideación suicida en la profesión médica.",
                            "Reconocer las señales tempranas en ti o en un compañero (irritabilidad persistente, insomnio, pérdida total de interés por operar, cinismo extremo, aislamiento social o consumo creciente de alcohol/fármacos para dormir) permite actuar a tiempo.",
                            "Romper el estigma en cirugía: buscar apoyo psicológico o psiquiátrico profesional confidencial es una muestra de inteligencia, valentía y responsabilidad hacia ti mismo, tu familia y tus pacientes.",
                            "La prevención eficaz del burnout exige acciones en dos frentes simultáneos: estrategias individuales de autocuidado y reformas institucionales reales (reducir carga burocrática redundante, respetar descansos, fomentar comunidades de apoyo entre pares y ofrecer servicios confidenciales de salud mental)."
                        ]
                    },
                    {
                        "titulo": "Construyendo una carrera sostenible, ética y con propósito",
                        "rotulos": ["Equilibrio sostenible", "Finanzas y límites", "Vocación duradera"],
                        "figura": fig_svg("r4-lid-certificacion-bienestar", "Elementos clave para una trayectoria profesional duradera, equilibrada y gratificante en ortopedia."),
                        "puntos": [
                            "El tránsito de residente a especialista independiente trae libertades nuevas pero también presiones económicas y emocionales inéditas: aprender a decir 'no' a compromisos quirúrgicos que exceden tu capacidad de descanso o tu área de entrenamiento protege tu criterio y tu salud.",
                            "Proteger bloques no negociables en tu semana para sueño reparador, ejercicio físico regular, nutrición saludable, relaciones familiares y actividades ajenas a la medicina no te quita tiempo de ser mejor cirujano: recarga la claridad mental y precisión fina que tus pacientes necesitan en el quirófano.",
                            "La planeación financiera y administrativa temprana (contabilidad ordenada, seguro de responsabilidad civil profesional, seguro de gastos médicos y de invalidez laboral para cirujanos, fondo de emergencia) elimina el estrés económico que a menudo empuja a jornadas insostenibles o decisiones apresuradas.",
                            "Recordar en los días difíciles por qué elegiste Traumatología y Ortopedia —ver caminar sin dolor a una abuela tras su fractura de cadera, devolver a un joven a su deporte o salvar una extremidad tras un accidente grave— renueva el sentido profundo de nuestra vocación.",
                            "Has recorrido los 140 temas de R1 a R4 con rigor clínico, criterio ético y visión integral: sigue estudiando con humildad, opera con precisión y cuida de ti mismo para poder cuidar de tus pacientes toda la vida.",
                            "Recordar que el prestigio genuino en ortopedia se edifica paciente por paciente —con indicaciones honestas, manos preparadas, seguimiento cercano y calidad humana— te acompañará como brújula durante toda tu vida profesional."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Lista de verificación integral del egresado de Traumatología y Ortopedia",
                    "columnas": ["Pilar", "Acción concreta obligatoria", "Impacto a largo plazo"],
                    "filas": [
                        ["Certificación CMOT", "Plan 6–9 m con casos clínicos + tarjetas SM-2 + recertificación c/5 años", "Acreditación legal (LGS Art. 81/272 Bis) y excelencia clínica"],
                        ["Ergonomía quirófano", "Mesa a altura de codo, monitor frente a ojos, chaleco/falda 2 piezas", "Previene hernia cervical/lumbar y dolor ocupacional crónico"],
                        ["Bioseguridad sala", "Doble guante con indicador, zona neutra, gafas y mezclado al vacío", "Reduce >75 % exposición cutánea a sangre y vapores tóxicos"],
                        ["Prevención burnout", "Sueño, ejercicio, límites de agenda y apoyo en salud mental sin estigma", "Previene desgaste, depresión y errores médicos evitables"],
                        ["Práctica madura", "Seguro responsabilidad civil, red de mentores y actualización continua", "Carrera quirúrgica ética, segura y sostenible por décadas"]
                    ]
                },
                "banderas_rojas": [
                    "Ejercer procedimientos quirúrgicos de especialidad sin cédula de especialista ni certificación vigente ante el Consejo Mexicano (CMOT / CONACEM).",
                    "Ignorar síntomas progresivos de agotamiento emocional, cinismo severo, insomnio crónico, abuso de sustancias o desesperanza en ti o en un colega.",
                    "Operar de rutina con guante único, sin protección ocular frente a sierras/lavado pulsátil o pasando bisturís mano a mano sin zona neutra.",
                    "Usar durante años delantales pesados de una sola pieza y operar con flexión cervical severa sostenida frente a monitores mal ubicados."
                ],
                "perlas": [
                    "La combinación más efectiva para aprobar con excelencia el examen del CMOT es la práctica diaria con casos clínicos integrados y repetición espaciada, no la lectura pasiva de capítulos enteros.",
                    "Un chaleco y falda emplomados de dos piezas junto con la altura correcta de mesa y monitor son la mejor inversión que harás para tu columna cervical y lumbar.",
                    "Pedir ayuda oportuna en salud mental o consultar a un mentor en un caso quirúrgico difícil es señal de madurez profesional, nunca de debilidad."
                ]
            },
            "guion": {
                "entrada": "Llegamos al último tema del cuarto año y de todo el programa de Traumatología y Ortopedia. Hoy hablaremos de ti: de cómo prepararte con éxito para tu certificación ante el Consejo Mexicano de Ortopedia y Traumatología, cómo cuidar tu cuerpo en el quirófano durante las próximas décadas y cómo prevenir el burnout para disfrutar una carrera larga y plena.",
                "puentes": [
                    "Empecemos por la meta académica y legal inmediata al egresar: el marco de la certificación y recertificación del CMOT avalado por CONACEM, y cómo organizar un plan de estudio realmente efectivo.",
                    "Veamos cómo estructurar tus respuestas ante casos clínicos complejos y cómo sostener una educación médica continua realista cuando ya estés ejerciendo.",
                    "Ahora pongamos atención a tu herramienta de trabajo más valiosa: tu propio cuerpo. Revisemos las reglas concretas de ergonomía en quirófano para evitar lesiones cervicales, lumbares y de hombro.",
                    "Complementemos esto con la bioseguridad diaria del ortopedista: doble guante con indicador, técnica de zona neutra, manejo inmediato de punciones y reducción de vapores de cemento.",
                    "Hablemos abiertamente de un tema que durante años fue tabú en cirugía: el síndrome de burnout, sus señales tempranas y la importancia de cuidar la salud mental sin estigma.",
                    "Y cerraremos reflexionando sobre cómo diseñar una práctica independiente sostenible, ética y llena de sentido humano para las próximas décadas."
                ],
                "cierre": "Felicidades por llegar hasta aquí y completar todo el recorrido de R1 a R4 en Traumatología y Ortopedia. Cuida tu certificación, cuida tu cuerpo, cuida tu mente y conserva siempre la empatía que te trajo a la medicina. Muchos éxitos en tu vida como especialista."
            },
            "tarjetas": [
                card("¿Qué artículos de la Ley General de Salud en México respaldan el requisito de cédula y certificación vigente de especialidad para procedimientos quirúrgicos?", "Los Artículos 81 y 272 Bis de la Ley General de Salud (certificación emitida por consejos avalados por CONACEM, como el CMOT)."),
                card("¿Cada cuántos años debe renovarse la vigencia de certificación ante el CMOT?", "Cada 5 años, mediante acumulación de puntos de educación médica continua o examen de vigencia."),
                card("¿Cuál es el método de estudio con mayor respaldo científico para preparar el examen del CMOT?", "Recuperación activa (resolución diaria de casos clínicos tipo examen analizando distractores) combinada con repetición espaciada (tarjetas SM-2)."),
                card("¿Qué estructura ordenada proyecta mayor madurez clínica al responder un caso complejo en examen de consejo?", "1) Estabilización ABC/neurovascular; 2) Exploración e imagen; 3) Diagnóstico/clasificación útil; 4) Plan terapéutico justificado; 5) Prevención y manejo de complicaciones."),
                card("¿Qué porcentaje aproximado de cirujanos ortopedistas reporta dolor o lesiones musculoesqueléticas ocupacionales a lo largo de su carrera?", "Entre el 60 % y el 80 %, predominando dolor cervical, lumbar, tendinopatía de hombro y síndrome del túnel del carpo."),
                card("¿Dónde debe ubicarse el monitor artroscópico para prevenir lesiones cervicales del cirujano?", "Directamente frente al cirujano (sin torsión lateral del cuello) y ligeramente por debajo de la altura de los ojos (10°–15° abajo)."),
                card("¿Por qué se recomienda el blindaje radiológico de dos piezas (chaleco y falda) frente al delantal tradicional de una pieza?", "Porque transfiere más del 50 % del peso a la pelvis y caderas, descargando la columna cervical, los hombros y la región lumbar."),
                card("¿Cuánto reduce el uso sistemático de doble guante con indicador de color la exposición cutánea a sangre por perforaciones?", "En más del 70–80 %, vital en ortopedia donde las espículas óseas y alambres perforan el guante externo en 15–40 % de los casos."),
                card("¿Qué es la técnica de 'zona neutra' (hands-free passing) en quirófano?", "Depositar bisturís y punzocortantes en una charola intermedia anunciándolo verbalmente, en lugar de pasarlos directamente mano a mano."),
                card("¿Cuál es la ventana ideal para iniciar profilaxis posexposición (PEP) tras una punción accidental con riesgo de VIH?", "Lo antes posible —idealmente dentro de las primeras 2 horas y siempre antes de 72 horas— tras lavar con agua y jabón y reportar a Epidemiología."),
                card("¿Cuáles son las tres dimensiones de la tríada de Maslach que definen el síndrome de burnout (CIE-11)?", "1) Agotamiento emocional, 2) Despersonalización o cinismo hacia pacientes/colegas, y 3) Baja sensación de realización personal."),
                card("¿Cómo disminuye la exposición respiratoria del equipo a los vapores de metilmetacrilato al cementar una prótesis?", "Utilizando sistemas cerrados de mezclado de cemento al vacío junto con adecuada renovación de aire del quirófano.")
            ],
            "preguntas": [
                preg("Según los Artículos 81 y 272 Bis de la Ley General de Salud en México, ¿qué dos acreditaciones requiere un médico para realizar procedimientos médico-quirúrgicos de especialidad como Traumatología y Ortopedia?",
                     ["Únicamente título de médico general", "Cédula de especialista emitida por autoridad educativa competente y certificado vigente de especialista otorgado por el consejo avalado por CONACEM (CMOT)", "Solo haber asistido a tres congresos", "Constancia de servicio social"], 1,
                     "La certificación vigente del CMOT (CONACEM) y la cédula profesional de especialidad son el marco legal y académico de calidad en México."),
                preg("Durante cirugías artroscópicas prolongadas de hombro y rodilla, un ortopedista desarrolla cervicalgia crónica con parestesias en el brazo derecho. Al evaluar su sala, notas el monitor colocado 60° a su izquierda por encima de su cabeza y una mesa muy baja. ¿Qué ajuste ergonómico corrige la causa raíz?",
                     ["Usar un collarín rígido mientras opera", "Ajustar la mesa a altura de codos/ombligo del cirujano, colocar el monitor directamente enfrente a 10°–15° por debajo de la línea de los ojos y realizar micropausas de estiramiento", "Subir aún más el monitor hacia el techo", "Apretar más los hombros durante la triangulación"], 1,
                     "Mantener el cuello neutro frente al monitor y los antebrazos cómodos elimina la sobrecarga crónica sobre los discos cervicales."),
                preg("¿Qué ventaja biomecánica ofrece utilizar un conjunto emplomado ligero de dos piezas (chaleco y falda) en lugar de un delantal pesado convencional de una sola pieza?",
                     ["Protege menos contra los rayos X", "Redistribuye gran parte del peso hacia la cintura pélvica, reduciendo sustancialmente la compresión sobre hombros, columna cervical y lumbar", "Se coloca encima de la bata estéril", "Evita usar gafas emplomadas"], 1,
                     "Descargar el peso axial de los hombros hacia la pelvis es una de las intervenciones ergonómicas más efectivas para cirujanos expuestos a fluoroscopía."),
                preg("Al realizar el lavado pulsátil y corte óseo con sierra oscilante en una artroplastia de rodilla, ¿qué combinación de barreras de bioseguridad protege mejor al equipo quirúrgico?",
                     ["Guante único y sin lentes para ver mejor", "Doble guante con indicador de perforación, protección ocular completa (gafas/careta) y técnica de zona neutra para punzocortantes", "Solo doble cubrebocas sin guantes", "Pasar el bisturí mano a mano lo más rápido posible"], 1,
                     "Las espículas óseas y aerosoles sanguíneos en ortopedia hacen indispensables el doble guante con indicador, la protección ocular y la zona neutra."),
                preg("Durante una fijación con alambre de cerclaje sufres una punción profunda en el dedo índice con sangre visible de un paciente con serología desconocida. ¿Cuál es la secuencia inmediata correcta?",
                     ["Seguir operando hasta terminar la cirugía y ver al día siguiente", "Detener tu participación de inmediato (relevo seguro), lavar suavemente con abundante agua y jabón sin exprimir violentamente, reportar a Epidemiología/Medicina Preventiva para serologías y valorar PEP idealmente en las primeras 2 horas", "Aplicar alcohol puro y ponerse otro guante encima sin reportar", "Esperar 5 días a ver si aparece fiebre"], 1,
                     "La eficacia de la profilaxis posexposición (PEP) para VIH y el manejo de hepatitis B/C dependen críticamente de la notificación inmediata y el inicio temprano."),
                preg("Un colega adscrito que antes disfrutaba mucho su trabajo comienza a mostrar agotamiento extremo, respuestas cínicas y deshumanizadas hacia pacientes con fracturas, insomnio y sensación de que 'nada de lo que hace sirve'. ¿Qué cuadro ocupacional describe esta tríada?",
                     ["Fatiga muscular leve de un solo día", "Síndrome de desgaste profesional (burnout) en las tres dimensiones de Maslach, que requiere atención y soporte profesional oportuno", "Comportamiento normal deseable en cirugía", "Trastorno exclusivamente de médicos generales"], 1,
                     "Agotamiento emocional, despersonalización y baja realización personal constituyen la tríada clásica del burnout, con impacto directo en salud y seguridad clínica."),
                preg("¿Cuál es la estrategia de estudio más eficiente para consolidar los conocimientos de R1 a R4 durante los 6 a 9 meses previos al examen de certificación del CMOT?",
                     ["Releer pasivamente subrayando un tratado de 4,000 páginas la última semana", "Calendario por bloques combinando resolución activa de casos clínicos diarios, análisis de errores y repetición espaciada con tarjetas enfocadas en tus temas más débiles", "Estudiar únicamente la subespecialidad que más te gusta", "Memorizar epónimos sin contexto clínico"], 1,
                     "La recuperación activa y la repetición espaciada superan ampliamente a la relectura pasiva en retención a largo plazo y desempeño en exámenes clínicos."),
                preg("Al evaluar una oferta de práctica independiente al egresar, ¿qué conjunto de medidas preventivas protege tu estabilidad profesional y personal a largo plazo?",
                     ["Operar sin seguro de responsabilidad civil para ahorrar dinero", "Mantener certificación CMOT vigente, póliza de responsabilidad civil profesional, límites saludables de descanso/agenda, red de mentores y educación continua", "Aceptar todas las cirugías de cualquier subespecialidad aunque no tengas entrenamiento", "Aislarte completamente de colegas para evitar competencia"], 1,
                     "La sostenibilidad profesional combina rigor legal/académico, límites realistas de competencia, protección financiera y comunidad médica de apoyo.")
            ],
            "caso": {
                "titulo": "Cierre del R4: manejo de punción ocupacional y prevención del burnout antes del CMOT",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Estás en los últimos dos meses de tu R4, preparando tu examen del CMOT mientras coordinas un servicio muy ocupado. Durante una cirugía nocturna de fractura periprotésica compleja con alambres de cerclaje, el alambre perfora tu doble guante y te produce una punción sangrante en el pulgar izquierdo; el paciente tiene antecedente desconocido de serologías virales. El adscrito te dice que 'faltan 40 minutos para cerrar'. ¿Qué haces?",
                        "opciones": [
                            {"t": "Retirarte inmediatamente del campo dejando el relevo seguro al otro ayudante, lavar la herida con agua y jabón abundante, notificar al servicio de Epidemiología/Urgencias para protocolo de exposición laboral (serologías con consentimiento del paciente fuente y evaluación inmediata de PEP <2 h)", "ok": True, "ir": "n2", "fb": "Correcto. Tu salud biológica tiene prioridad inmediata; la ventana óptima de profilaxis posexposición es dentro de las primeras 2 horas y jamás debe posponerse por 'acabar de cerrar'."},
                            {"t": "Ponerte un tercer guante encima de la sangre y esperar hasta mañana para avisar", "ok": False, "ir": "n1", "fb": "Error peligroso: retrasar el lavado y la evaluación de PEP reduce la ventana de protección y mantiene riesgo de contaminación cruzada."},
                            {"t": "No reportar el accidente para evitar papeleo administrativo", "ok": False, "ir": "n1", "fb": "Sin reporte formal pierdes acceso inmediato a pruebas, seguimiento serológico gratuito y cobertura de riesgo de trabajo."}
                        ]
                    },
                    "n2": {
                        "texto": "El protocolo de exposición resulta favorable (serologías negativas y vacunación VHB con títulos protectores). Sin embargo, en las semanas previas al examen del CMOT notas en un compañero R4 señales claras de burnout severo: duerme menos de 4 horas, ha empezado a tratar con cinismo duro a pacientes y residentes menores, presenta dolor cervical incapacitante por el delantal pesado y te confiesa en privado sentirse completamente rebasado y sin ganas de seguir. ¿Cómo actúas?",
                        "opciones": [
                            {"t": "Escucharlo con empatía sin minimizar ni estigmatizar, animarlo y acompañarlo a buscar apoyo psicológico profesional confidencial, coordinar redistribución justa de cargas administrativas y proponer juntos ajustes ergonómicos y un plan realista de estudio por bloques con descanso protegido para el CMOT", "ok": True, "ir": "fin", "fb": "Compañerismo, humanidad y liderazgo extraordinarios. Cuidar la salud mental y física de nuestros colegas salva carreras y protege a los pacientes."},
                            {"t": "Decirle que 'todos los ortopedistas aguantan así' y que no sea débil", "ok": False, "ir": "n2", "fb": "La cultura de negación y estigma agrava el burnout, precipita errores médicos y eleva el riesgo de depresión severa."},
                            {"t": "Recomendarle tomar estimulantes sin prescripción y estudiar toda la noche para aprobar el CMOT", "ok": False, "ir": "n2", "fb": "Peligroso: empeora la privación de sueño, deteriora la memoria y pone en riesgo su salud y la seguridad de sus pacientes."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Cierre impecable de tu formación de Traumatología y Ortopedia R1–R4. Dominaste bioseguridad ocupacional, ergonomía, certificación CMOT y cuidado compasivo del bienestar médico."
                    }
                }
            },
            "guias": [
                {"nombre": "DOF México — Ley General de Salud Artículos 81 y 272 Bis (Certificación CONACEM / Consejos de Especialidad)", "anio": 2024, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5721912&fecha=01/04/2024"},
                {"nombre": "CDC — Updated Guidelines for Management of Occupational Exposures to HIV, HBV, and HCV", "anio": 2020, "url": "https://www.cdc.gov/niosh/healthcare/risk-factors/bloodborne-infectious-diseases.html"},
                {"nombre": "PubMed — Ergonomics, Occupational Musculoskeletal Injuries, and Burnout in Orthopaedic Surgeons", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35412978/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_r4_block(7, build_lessons())
