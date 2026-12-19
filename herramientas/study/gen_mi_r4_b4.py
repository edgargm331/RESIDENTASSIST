"""Generador de Medicina Interna R4 Bloque 4: Gestión Hospitalaria, Calidad y Economía de la Salud.
Produce apps/study/galeria/mi-r4-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r4-b4-svg-gestion-servicio",
        "Dirección y gestión de un servicio de Medicina Interna",
        "Indicadores KPI · Ajuste por riesgo (GRD/SMR) · Flujo de camas · Eficiencia operativa",
        [
            ("KPIs de Uso", "Estancia media (EMH), ocupación y rotación", "EMH = días-estancia / egresos. Ocupación óptima hospitalaria: 80–85 % (sobre 90 % dispara esperas, boarding e IAAS). Giro-cama = egresos / camas censables."),
            ("Ajuste de Riesgo", "Mortalidad ajustada (RME/SMR) y casemix (GRD)", "RME = muertes observadas / esperadas según complejidad (GRD, Elixhauser, Charlson). Evaluar mortalidad cruda castiga falsamente a hospitales de referencia."),
            ("Reingresos 30 d", "Transiciones seguras y estratificación LACE", "Reingreso no programado a 30 días refleja calidad de transición, conciliación y acceso ambulatorio. Distingue reingresos evitables de progresión natural."),
            ("Flujo y Lean", "Teoría de colas, cuellos de botella y altas tempranas", "Atacar el bloqueo de egreso (estudios pendientes, farmacia, soporte social) libera capacidad real sin ampliar camas; tablero visual diario y ronda interdisciplinaria."),
        ],
        nota="Una jefatura de Medicina Interna eficaz equilibra acceso, seguridad y costo ajustando siempre los resultados por complejidad clínica (casemix).",
    )
    write_clinical_svg(
        "mi-r4-b4-svg-acr-amfe",
        "Seguridad del paciente, ACR, AMFE y cultura justa",
        "Taxonomía de incidentes · Queso suizo · Ishikawa · NPR en AMFE · Algoritmo de cultura justa",
        [
            ("Taxonomía", "Cuasifalla, incidente sin daño, evento adverso y centinela", "Todo evento centinela (muerte, pérdida permanente grave o cirugía en sitio erróneo) exige notificación inmediata y Análisis Causa-Raíz obligatorio."),
            ("ACR (Reactivo)", "Línea de tiempo, 5 porqués y diagrama de Ishikawa", "Investiga fallas latentes del sistema (comunicación, diseño, carga laboral, entorno), no culpa individual. Produce barreras físicas y acciones sostenibles."),
            ("AMFE (Proactivo)", "Índice de Prioridad de Riesgo: NPR = S × O × D", "Evalúa cada modo de fallo potencial antes de que ocurra el daño: Severidad (1–10), Ocurrencia (1–10) y Detectabilidad (1–10). Prioriza acciones en NPR altos o S >=9."),
            ("Cultura Justa", "Error humano vs. conducta de riesgo vs. imprudencia", "Error humano: consolar y rediseñar. Conducta de riesgo: coaching y alinear incentivos. Imprudencia temeraria: rendición de cuentas disciplinaria justa."),
        ],
        nota="Los hospitales de alta confiabilidad aprenden de las cuasifallas, combinan ACR reactivo con AMFE proactivo y protegen a las segundas víctimas.",
    )
    write_clinical_svg(
        "mi-r4-b4-svg-farmacoeconomia",
        "Economía de la salud y evaluación farmacoeconómica",
        "ACE/ACU/ACB/AMC · RCEI e ICER · AVAC (QALY) y AVAD (DALY) · Impacto presupuestario",
        [
            ("Evaluaciones", "Costo-efectividad (ACE), costo-utilidad (ACU) y AMC", "ACE usa unidades naturales (años de vida ganados, eventos evitados). ACU usa AVAC (QALY) para comparar entre distintas enfermedades. AMC aplica solo ante equivalencia clínica."),
            ("RCEI / ICER", "Costo incremental dividido por efectividad incremental", "RCEI = (C_nuevo − C_actual) / (E_nuevo − E_actual). Se interpreta en el plano de costo-efectividad frente al costo de oportunidad real del pagador, no solo un umbral fijo."),
            ("GPC y CNIS", "Guías basadas en evidencia y priorización de insumos", "En México, el CMGPC de CENETEC y el Compendio Nacional de Insumos (CNIS) articulan evidencia GRADE con evaluación económica y sostenibilidad del financiamiento."),
            ("Impacto Fiscal", "Análisis de impacto presupuestario (AIP) y equidad", "Una intervención puede ser costo-efectiva pero financieramente inviable a corto plazo si su población objetivo es masiva. Evalúa gasto de bolsillo y carga fiscal a 1–5 años."),
        ],
        nota="La costo-efectividad evalúa valor por unidad de salud; el análisis de impacto presupuestario determina si el sistema público puede pagarlo hoy.",
    )
    write_clinical_svg(
        "mi-r4-b4-svg-acreditacion-csg",
        "Acreditación hospitalaria, AESP y normativa sanitaria en México",
        "CSG y MUEC/CUNCEEC · 6 MISP y 8 AESP (2023) · NOM clínicas clave · COFEPRIS",
        [
            ("CSG y MUEC", "Modelo Único de Evaluación de la Calidad en salud", "El Consejo de Salubridad General y DGCES armonizan acreditación y certificación mediante el CUNCEEC, midiendo estructura, procesos centrados en paciente y resultados."),
            ("MISP y AESP", "6 metas internacionales y 8 acciones esenciales DOF 2023", "Identificación, comunicación efectiva, medicación segura, procedimientos, IAAS, caídas, registro de eventos (7) y cultura de seguridad (8, actualización CSG 2023)."),
            ("NOM Clave", "Expediente, infraestructura, ECE, IAAS y farmacovigilancia", "NOM-004 (expediente), NOM-016 (infraestructura hospitalaria), NOM-024 (ECE interoperable), NOM-045 (IAAS/nosocomiales), NOM-087 (RPBI) y NOM-220 (farmacovigilancia)."),
            ("Gobernanza", "Comités hospitalarios y trazabilidad regulatoria", "COFEPRIS vigila licencias, medicamentos y tecnovigilancia (NOM-240). Comités de calidad, mortalidad, infecciones y bioética convierten la norma en hábito clínico."),
        ],
        nota="Acreditación y certificación no son trámites documentales: son auditorías de trazabilidad real sobre seguridad y mejora continua en el piso clínico.",
    )
    write_clinical_svg(
        "mi-r4-b4-svg-modelos-practica",
        "Modelos de práctica profesional en Medicina Interna",
        "Sector público · Ambulatorio de alta resolución · Medicina hospitalista · Emprendimiento ético",
        [
            ("Hospital Público", "IMSS, ISSSTE, IMSS-Bienestar y gestión de alta demanda", "Enfoque en equidad, guías institucionales, comités técnicos y uso eficiente del presupuesto público. Combina asistencia de alta complejidad con docencia e investigación."),
            ("Alta Resolución", "Consulta externa integrada y diagnóstico en un tiempo", "Acceso a laboratorio, gabinete y POCUS en el mismo acto clínico para reducir visitas fragmentadas, evitar ingresos prevenibles y optimizar adherencia en crónicos."),
            ("Hospitalista", "Atención continua centrada en el episodio agudo", "Presencia física constante, co-manejo médico-quirúrgico, coordinación de egresos seguros y liderazgo directo en calidad, estancia media y prevención de reingresos."),
            ("Emprendimiento", "Viabilidad financiera con integridad bioética estricta", "Separar decisiones clínicas de incentivos comerciales; prohibida la dicotomía o referencia interesada. Transparencia en honorarios, LFPDPPP, aviso COFEPRIS y valor real."),
        ],
        nota="El modelo profesional sostenible alinea propósito clínico, bienestar del médico, cumplimiento regulatorio y valor medible para el paciente.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b4-direccion-gestion-servicio-mi",
            "numero": 1,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Dirección y gestión de un servicio de Medicina Interna",
            "subtitulo": "Indicadores hospitalarios (estancia media, tasa de reingreso, mortalidad ajustada), gestión de camas y eficiencia operativa",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "KPIs hospitalarios, mortalidad ajustada por GRD, gestión de flujo de camas y liderazgo operativo en Medicina Interna",
            "preguntaInicial": "Tu servicio de Medicina Interna registra ocupación de 96 %, estancia media de 8.4 días, reingresos a 30 días de 19 % y mortalidad cruda superior a la media nacional: ¿cómo diagnosticas si el problema es complejidad real del paciente o ineficiencia operativa, y qué plan estructurado de flujo y gobernanza ejecutas en 90 días?",
            "resumen": {
                "intro": "Al egresar como especialista R4, dirigir un servicio de Medicina Interna exige traducir la excelencia clínica en resultados poblacionales, financieros y operativos medibles. Un jefe de servicio no gobierna únicamente con intuición médica ni con recriminaciones ante el exceso de censo: necesita dominar indicadores ajustados por riesgo, teoría de colas, gestión dinámica de camas, estandarización de procesos y liderazgo interdisciplinario. Esta lección integra los fundamentos cuantitativos y organizacionales indispensables para optimizar capacidad instalada, seguridad y eficiencia en hospitales públicos y privados de México.",
                "secciones": [
                    {
                        "titulo": "Arquitectura de indicadores hospitalarios y cuadro de mando integral",
                        "rotulos": [
                            "Estructura, proceso, resultado",
                            "Estancia media y giro-cama",
                            "Índice de ocupación óptimo",
                            "Balanced Scorecard clínico",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-gestion-servicio",
                            "Síntesis de KPIs de utilización, ajuste por riesgo GRD, reingresos a 30 días y gestión Lean de camas en Medicina Interna.",
                        ),
                        "puntos": [
                            "El modelo de Avedis Donabedian organiza la evaluación en tres dimensiones: estructura (razón enfermera-paciente, ultrasonido, cobertura nocturna), proceso (apego al paquete de sepsis, conciliación al alta, profilaxis antitrombótica) y resultado (mortalidad ajustada, estancia media, reingresos a 30 días y eventos adversos). Medir solo resultados sin vigilar procesos convierte el tablero en una autopsia tardía incapaz de orientar correcciones oportunas.",
                            "La estancia media hospitalaria (EMH) divide los días-estancia generados entre los egresos del periodo. Por el sesgo positivo de hospitalizaciones prolongadas, reporta media, mediana y rango intercuartilar, analizando aparte los casos superiores al percentil 95. Acortar estancias improductivas —esperas de estudio, ausencia de alta dominical o demoras sociales— libera capacidad funcional sin construir camas nuevas.",
                            "El porcentaje de ocupación divide días-cama ocupados entre días-cama disponibles por cien; el giro-cama divide egresos entre camas censables. Aunque algunos administradores persiguen ocupaciones cercanas al 100 %, la teoría de colas demuestra que superar 85 % en unidades agudas dispara exponencialmente esperas en urgencias, alojamiento impropio, agotamiento del personal e infecciones nosocomiales.",
                            "Un cuadro de mando integral (Balanced Scorecard) evita recortes miopes al equilibrar cuatro perspectivas: resultados clínicos y seguridad, experiencia del usuario, eficiencia operativa y presupuesto, y formación, investigación y bienestar laboral. Cada indicador exige ficha técnica con numerador, denominador, fuente, periodicidad, meta alcanzable, responsable nominado y umbral de alerta temprana para activar planes correctivos oportunos.",
                        ],
                    },
                    {
                        "titulo": "Mortalidad ajustada por riesgo, casemix (GRD) y reingresos hospitalarios",
                        "rotulos": [
                            "Limitación de tasa cruda",
                            "Agrupadores GRD y peso",
                            "Razón SMR y Elixhauser",
                            "Reingresos evitables 30 d",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-gestion-indicadores-camas",
                            "Flujo hospitalario isométrico integrando rotación de camas, coordinación de enfermería, salidas oportunas y tendencia de indicadores KPI.",
                        ),
                        "puntos": [
                            "Comparar hospitales o médicos con mortalidad cruda o estancia sin ajuste de riesgo penaliza falsamente a centros de referencia que atienden adultos mayores frágiles o traslados tardíos. Toda evaluación comparativa debe separar la variación por gravedad basal respecto de la atribuible a fallas de calidad o infraestructura.",
                            "Los Grupos Relacionados por el Diagnóstico (GRD) agrupan hospitalizaciones clínicamente coherentes e isoconsumo según diagnóstico principal, comorbilidades, procedimientos, edad y destino al alta. El Case Mix Index (CMI) refleja el peso relativo promedio de complejidad y permite estimar la estancia relativa observada sobre esperada (EMH O/E).",
                            "La razón de mortalidad estandarizada (RME o SMR) divide muertes observadas entre esperadas según casemix e índices de comorbilidad (Charlson, Elixhauser). Un SMR de 1.0 refleja desempeño esperado; menor a 1.0 sugiere protección; y mayor a 1.0 obliga a auditar fallas de rescate, sepsis o adecuación paliativa.",
                            "La tasa de reingreso no programado a 30 días refleja continuidad y seguridad de transición. La puntuación LACE (estancia, agudeza, comorbilidades, urgencias previas) focaliza seguimiento en vulnerables. Evita metas ciegas que frenen ingresos necesarios; vigila siempre mortalidad y observación simultáneamente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un servicio de Medicina Interna con 40 camas censables registra en un mes de 30 días: 160 egresos, 1,140 días-estancia ocupados, 16 muertes observadas y 12.5 muertes esperadas según GRD. Calcula EMH, porcentaje de ocupación, giro-cama y SMR, e interpreta qué prioridad gerencial emerge.",
                            "respuesta": "EMH = 1,140 / 160 = 7.13 días; ocupación = 1,140 / (40 × 30) = 95.0 %; giro-cama = 160 / 40 = 4.0 egresos/cama/mes; SMR = 16 / 12.5 = 1.28. La ocupación crítica de 95 % con exceso de mortalidad (+28 % sobre lo esperado) exige auditoría inmediata de muertes evitables y despresurización urgente del flujo.",
                        },
                    },
                    {
                        "titulo": "Gestión de camas, flujo hospitalario integral y variabilidad artificial",
                        "rotulos": [
                            "Cuellos de botella sistémicos",
                            "Boarding en urgencias",
                            "Variabilidad natural vs artificial",
                            "Regulación y altas tempranas",
                        ],
                        "puntos": [
                            "La saturación hospitalaria suele deberse a desalineación entre ingresos y egresos más que a falta absoluta de camas. El marco de flujo integral del IHI analiza urgencias, pisos, UCI, diagnóstico y rehabilitación como sistema acoplado donde un bloqueo final colapsa la entrada de urgencias.",
                            "El alojamiento prolongado en urgencias en espera de cama (boarding) eleva mortalidad, errores de medicación, estancia posterior y desgaste laboral. Mitigarlo exige altas antes del mediodía en pacientes estables, limpieza trazable menor a 45 minutos y evitar reservas territoriales rígidas en picos de demanda.",
                            "Distingue variabilidad natural (demanda impredecible de urgencias) de artificial (agendas electivas desiguales, retrasos de fin de semana o imagen limitada). La natural se amortigua con capacidad flexible; la artificial se elimina suavizando ingresos, habilitando estudios en fin de semana y usando corta estancia.",
                            "La gestión centralizada con tableros en tiempo real sustituye negociaciones informales por reglas explícitas. Preguntar diariamente en pase '¿qué impide egresar hoy?' —fijando fecha estimada desde el ingreso y rondas con enfermería, trabajo social y farmacia— anticipa barreras familiares o de oxígeno domiciliario.",
                        ],
                    },
                    {
                        "titulo": "Eficiencia operativa, metodología Lean y reducción de desperdicios clínicos",
                        "rotulos": [
                            "Valor frente a desperdicio",
                            "Mapeo de flujo de valor",
                            "Ciclos PDSA rápidos",
                            "Medicina de alto valor",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-gestion-servicio",
                            "Aplicación práctica de principios Lean y eliminación de tiempos muertos en el proceso de hospitalización y egreso médico.",
                        ),
                        "puntos": [
                            "La eficiencia operativa en salud no significa apresurar consultas ni recortar insumos necesarios, sino maximizar resultados clínicos relevantes y seguridad por unidad de recurso invertido. Adaptar la metodología Lean al servicio de Medicina Interna implica identificar sistemáticamente desperdicios (muda): esperas innecesarias por interconsultas o resultados, repetición de estudios por mala comunicación, sobretratamiento, traslados improductivos, inventarios vencidos en piso y exceso de documentación redundante que roba tiempo frente a la cama del paciente.",
                            "El mapeo del flujo de valor (Value Stream Mapping) sigue el recorrido real de un paciente prototipo —por ejemplo, ingreso por insuficiencia cardiaca descompensada o neumonía grave— cronometrando tiempo de valor agregado frente a tiempo de espera muerto. Con frecuencia, más de 60 % de la estancia en un hospital general corresponde a esperas entre decisiones, validaciones de estudios, dispensación de antibióticos o trámites de contrarreferencia, revelando oportunidades inmediatas de rediseño sin inversión de capital mayor.",
                            "Para implementar cambios operativos sin parálisis burocrática se utilizan ciclos rápidos Planificar-Hacer-Estudiar-Actuar (PDSA, por sus siglas en inglés) a pequeña escala. Antes de imponer un nuevo formato de alta en todo el hospital, el servicio prueba el protocolo con un equipo durante dos semanas, mide indicadores de resultado y de balance (por ejemplo, carga administrativa percibida por residentes y satisfacción del paciente), ajusta fricciones prácticas y solo entonces estandariza y escala la mejora.",
                            "La gestión operativa moderna se vincula estrechamente con la iniciativa Choosing Wisely y la medicina de alto valor: eliminar laboratorios matutinos rutinarios sin cambio esperado de conducta, promover el paso oportuno de antibióticos intravenosos a vía oral, evitar tomografías redundantes y aplicar programas de hospitalización domiciliaria o unidad de corta estancia en patologías seleccionadas. Cada prueba innecesaria genera gasto directo, incomodidad, riesgo de hallazgos incidentales falsos y demora potencial en el egreso hospitalario.",
                        ],
                    },
                    {
                        "titulo": "Planeación de recursos humanos, presupuestos y sostenibilidad operativa",
                        "rotulos": [
                            "Dimensionamiento de plantilla",
                            "Prevención de burnout",
                            "Presupuesto y costos fijos",
                            "Control de variaciones",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-gestion-indicadores-camas",
                            "Distribución equilibrada de cargas asistenciales, camas de observación y recursos de enfermería para evitar cuellos de botella.",
                        ),
                        "puntos": [
                            "El dimensionamiento seguro de plantillas médicas y de enfermería en Medicina Interna no puede basarse únicamente en el número estático de camas; debe contemplar rotación de pacientes, complejidad promedio (CMI), tiempo protegido para docencia e investigación y picos estacionales respiratorios. La sobrecarga crónica de pacientes por médico adscrito y por enfermera se asocia directamente con incremento de errores de medicación, estancias prolongadas, omisión de cuidados básicos y aumento de mortalidad intrahospitalaria.",
                            "Un servicio sostenible cuida activamente el bienestar ocupacional y previene el desgaste profesional (burnout) del equipo. La literatura demuestra que la pérdida de autonomía, la carga excesiva de trámites en el expediente electrónico, los turnos ininterrumpidos mal diseñados y la falta de reconocimiento institucional multiplican la rotación de personal y el costo por ausentismo. Distribuir equitativamente las cargas de trabajo, proteger tiempos de retroalimentación y facilitar la automatización de tareas administrativas son inversiones con retorno clínico inmediato.",
                            "Desde la perspectiva financiera, quien dirige un servicio debe diferenciar costos fijos (salarios de base, infraestructura, depreciación de equipos, licencias) de costos variables (medicamentos, material de curación, estudios subrogados, reactivos de laboratorio), así como costos directos frente a indirectos. Cuando un servicio reduce la estancia media mediante mejor flujo, no siempre disminuye de inmediato el gasto contable fijo, pero reduce el costo marginal por caso y libera capacidad para atender mayor volumen o disminuir listas de espera.",
                            "El seguimiento presupuestario mensual compara gasto ejecutado contra presupuesto autorizado ajustado por volumen y complejidad, investigando las causas de variación antes de recurrir a recortes lineales indiscriminados. En particular, los cinco mayores impulsores de gasto variable en Medicina Interna suelen ser antimicrobianos de amplio espectro, terapias biológicas o de alto costo, hemoderivados, imagenología avanzada y estudios de laboratorio subrogados; gestionarlos mediante protocolos clínicos acordados preserva calidad mientras protege solvencia operativa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el trimestre invernal, el gasto en antibióticos de amplio espectro y tomografías creció 32 %, pero el hospital solo incrementó egresos en 6 % y el CMI subió 4 %. ¿Cómo enfocas la revisión gerencial antes de aprobar un recorte presupuestario?",
                            "respuesta": "Descompón la variación en volumen (+6 %), severidad (+4 %) e intensidad de uso/precio (+22 % no explicado). Audita apego a guías PROA (desescalamiento, paso IV-VO), pertinencia de tomografías y precios unitarios de compra; corrige sobreutilización clínica en lugar de imponer recortes ciegos que dañen pacientes graves.",
                        },
                    },
                    {
                        "titulo": "Liderazgo clínico, gobernanza colegiada y gestión del cambio organizacional",
                        "rotulos": [
                            "Liderazgo situacional",
                            "Cultura de datos y equidad",
                            "Manejo de conflictos",
                            "Sostenibilidad del cambio",
                        ],
                        "puntos": [
                            "La transición de excelente clínico individual a jefe de servicio exige abandonar el heroísmo solitario para ejercer liderazgo sistémico y situacional. El médico que asume una jefatura debe alinear intereses diversos —dirección general, enfermería, farmacia, urgencias, subespecialidades y residentes— traduciendo objetivos institucionales en lenguaje clínico significativo. Las personas respaldan con mayor compromiso los cambios que comprenden, co-diseñan y perciben como beneficiosos para la seguridad y dignidad de sus propios pacientes.",
                            "La gestión moderna se apoya en gobernanza transparente mediante sesiones breves de resultados (huddles operativos) donde los indicadores del servicio se revisan sin personalizar culpas ni manipular cifras. Cuando los datos se presentan de forma cruda, oportuna y desagregada por área o turno, el equipo asume propiedad colectiva sobre las brechas; por el contrario, ocultar desviaciones o usar métricas de manera punitiva incentiva el registro cosmético, la transferencia defensiva de casos complejos y el cinismo organizacional.",
                            "Los conflictos interdepartamentales —tales como disputas por admisión de pacientes con patología mixta entre Medicina Interna, Cirugía o Urgencias— requieren protocolos institucionales claros de ingreso y escalamiento acordados en comités directivos, no negociaciones emocionales en el pasillo de madrugada. Aplicar técnicas de negociación basada en intereses (separar a las personas del problema, enfocar criterios objetivos de seguridad clínica y pactar acuerdos verificables) resuelve fricciones recurrentes y protege la continuidad asistencial.",
                            "Según el marco de gestión del cambio de John Kotter, la mayoría de las iniciativas de calidad fracasan porque imponen normas antes de construir urgencia compartida, coalición guía y victorias tempranas visibles. Para sostener una mejora en Medicina Interna conviene designar líderes clínicos pares (champions), eliminar obstáculos estructurales reales en el flujo de trabajo, celebrar avances cuantificados a 30 y 60 días e integrar definitivamente los nuevos estándares en inducción de residentes, listas de verificación y evaluaciones periódicas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Indicadores nucleares de gestión para un servicio de Medicina Interna",
                    "columnas": ["Indicador", "Fórmula operativa", "Meta / interpretación crítica"],
                    "filas": [
                        ["Estancia media (EMH)", "Días-estancia / Egresos", "Comparar siempre con mediana y estancia esperada por GRD (O/E <=1.0)"],
                        ["Porcentaje de ocupación", "(Días-cama ocupados / disponibles) × 100", "Óptimo 80–85 %; >90 % eleva boarding en urgencias e IAAS"],
                        ["Giro-cama", "Egresos / Camas censables", "Mide velocidad de rotación; vigilar junto con reingreso a 30 d"],
                        ["Mortalidad ajustada (SMR)", "Muertes observadas / esperadas (GRD)", "SMR = 1.0 estándar; >1.0 requiere auditoría clínica inmediata"],
                        ["Reingreso 30 días", "Reingresos no programados / Egresos × 100", "Usar LACE y monitorizar mortalidad para evitar efectos no deseados"],
                    ],
                },
                "banderas_rojas": [
                    "Evaluar desempeño de un servicio de referencia o sancionar médicos usando mortalidad cruda sin ajuste por casemix (GRD) o comorbilidades.",
                    "Perseguir metas de ocupación hospitalaria superiores al 95 % como signo de 'eficiencia', ignorando el colapso de urgencias y el aumento de eventos adversos.",
                    "Aplicar recortes presupuestarios lineales a fármacos o estudios sin diferenciar crecimiento por volumen, severidad clínica y sobreutilización injustificada.",
                    "Fomentar una cultura de ocultamiento de datos o manipulación de altas para cumplir metas numéricas de estancia media a costa de reingresos graves.",
                ],
                "perlas": [
                    "Una estancia media baja solo representa eficiencia real cuando no aumenta reingresos no programados ni mortalidad posalta a 30 días.",
                    "Según teoría de colas, pasar de 85 % a 95 % de ocupación multiplica desproporcionadamente los tiempos de espera y el boarding en urgencias.",
                    "El ajuste por riesgo mediante GRD y CMI distingue un servicio con pacientes verdaderamente graves de un servicio con procesos ineficientes.",
                    "Atacar los bloqueos del alta hospitalaria y los fines de semana pasivos genera más capacidad efectiva que exigir mayor velocidad de pase de visita.",
                    "Todo indicador del cuadro de mando debe incluir una medida de balance para detectar oportunamente efectos colaterales no intencionados.",
                    "Los ciclos PDSA pequeños y medidos vencen a los grandes manuales directivos que nunca se prueban en la realidad operativa del piso.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al Bloque 4 de Medicina Interna R4: Gestión Hospitalaria, Calidad y Economía de la Salud. En esta primera lección pasarás de gestionar un caso individual a dirigir todo un servicio clínico con rigor cuantitativo, ajuste por riesgo y visión sistémica.",
                "puentes": [
                    "Comencemos definiendo el cuadro de mando integral del servicio bajo el modelo de Donabedian y las fórmulas nucleares de utilización hospitalaria.",
                    "Avancemos hacia el ajuste por riesgo con GRD, mortalidad estandarizada y reingresos a 30 días para evitar comparaciones injustas o engañosas.",
                    "Ahora analicemos la dinámica real del flujo hospitalario, el peligro del boarding en urgencias y cómo suavizar la variabilidad artificial.",
                    "A continuación aplicaremos pensamiento Lean, mapeo del flujo de valor y ciclos PDSA para eliminar desperdicios clínicos y trámites estériles.",
                    "Revisemos cómo dimensionar plantillas, proteger al equipo contra el burnout y gobernar presupuestos diferenciando costos fijos, variables y severidad.",
                    "Cerraremos con liderazgo situacional, gobernanza colegiada de datos y gestión del cambio para sostener mejoras reales en el hospital.",
                ],
                "cierre": "Dirigir un servicio de Medicina Interna con excelencia une ciencia clínica, analítica de datos y liderazgo humano: cuando alineas flujo, seguridad y valor, los pacientes reciben mejor atención y el equipo trabaja de forma sostenible.",
            },
            "tarjetas": [
                card("En el modelo de Donabedian para evaluar un servicio de Medicina Interna, ¿cuáles son las tres categorías de indicadores?", "Estructura (recursos y plantillas), proceso (qué se hace y apego a protocolos) y resultado (mortalidad ajustada, estancia, reingresos y seguridad)."),
                card("¿Cómo se calcula la estancia media hospitalaria (EMH) y por qué conviene acompañarla de la mediana?", "EMH = días-estancia / egresos. La mediana corrige el sesgo positivo producido por pacientes con hospitalizaciones extremadamente prolongadas."),
                card("¿Qué rango de ocupación censal se considera óptimo en hospitalización médica aguda según teoría de colas?", "Aproximadamente 80–85 %; superar el 90 % incrementa exponencialmente las esperas en urgencias (boarding), errores e infecciones nosocomiales."),
                card("¿Qué mide el giro-cama o índice de rotación hospitalaria?", "El número de egresos atendidos por cada cama censable en un periodo determinado (egresos / camas censables)."),
                card("¿Qué función cumplen los Grupos Relacionados por el Diagnóstico (GRD) y el Case Mix Index (CMI)?", "Clasifican episodios por homogeneidad clínica e isoconsumo de recursos; el CMI expresa el peso relativo promedio o complejidad global atendida."),
                card("¿Cómo se interpreta una razón de mortalidad estandarizada (SMR) de 1.28 en un servicio de Medicina Interna?", "Indica 28 % más muertes observadas que las esperadas para la gravedad del casemix; exige auditoría de calidad y procesos de rescate clínico."),
                card("¿Qué cuatro variables integran la escala LACE para estratificar riesgo de reingreso a 30 días?", "Estancia (Length of stay), Agudeza del ingreso, Comorbilidades (Charlson) y visitas previas a urgencias (Emergency department visits)."),
                card("¿Qué diferencia la variabilidad natural de la variabilidad artificial en el flujo hospitalario?", "La natural deriva de la demanda impredecible de urgencias; la artificial proviene de horarios, agendas desiguales y cuellos de botella organizacionales corregibles."),
                card("¿Qué consecuencias clínicas demuestra la evidencia ante el boarding prolongado en urgencias?", "Incremento de mortalidad hospitalaria, retrasos en antibióticos y reanimación, más errores de medicación, estancia posterior más larga y desgaste del personal."),
                card("¿Qué significa aplicar un 'indicador de balance' dentro de un ciclo PDSA de gestión?", "Vigilar efectos secundarios no deseados de una mejora; por ejemplo, al acortar la estancia media, monitorear reingresos a 30 días y mortalidad posalta."),
                card("¿Cuál es la diferencia práctica entre costos fijos y costos variables en la operación de un piso médico?", "Los fijos no varían con cada paciente adicional a corto plazo (salarios base, infraestructura); los variables cambian directamente con volumen e intensidad clínica (fármacos, reactivos, insumos)."),
                card("En gestión del cambio de Kotter, ¿por qué conviene priorizar 'victorias tempranas' medibles?", "Construyen credibilidad clínica, vencen el escepticismo inicial del equipo y demuestran en 30–60 días que el rediseño operativo produce valor tangible."),
            ],
            "preguntas": [
                preg(
                    "Un hospital terciario reporta mortalidad cruda de 6.8 % en Medicina Interna frente a 4.5 % en un hospital general vecino. Antes de atribuir menor calidad al centro terciario, ¿qué análisis es indispensable según la gestión clínica basada en evidencia?",
                    [
                        "Reducir el número de ingresos desde urgencias hasta igualar la cifra cruda",
                        "Calcular la razón de mortalidad estandarizada (SMR) ajustada por casemix (GRD) y comorbilidades (Charlson/Elixhauser)",
                        "Comparar únicamente la estancia media sin revisar gravedad ni edad",
                        "Suspender las interconsultas a subespecialidades para simplificar el registro",
                    ],
                    1,
                    "La mortalidad cruda no considera severidad ni complejidad; solo el SMR ajustado por GRD/comorbilidades permite comparar calidad de forma válida.",
                ),
                preg(
                    "Un servicio de 50 camas censables genera en un mes de 30 días un total de 1,410 días-estancia y 200 egresos. ¿Cuáles son su porcentaje de ocupación y estancia media, y cuál es el riesgo operativo principal?",
                    [
                        "Ocupación 94 % y EMH 7.05 días; alto riesgo de boarding en urgencias, eventos adversos e IAAS",
                        "Ocupación 70 % y EMH 14.2 días; exceso de camas ociosas sin riesgo operativo",
                        "Ocupación 82 % y EMH 4.5 días; operación óptima dentro de márgenes ideales",
                        "Ocupación 99 % y EMH 3.2 días; máxima eficiencia sin consecuencias clínicas",
                    ],
                    0,
                    "Ocupación = 1,410 / (50 × 30) = 94.0 %; EMH = 1,410 / 200 = 7.05 días. Superar 90 % colapsa la capacidad de amortiguación por teoría de colas.",
                ),
                preg(
                    "Al analizar las estancias prolongadas de tu piso descubres que 35 % de los pacientes con insuficiencia cardiaca y neumonía permanecen 2 días adicionales exclusivamente esperando estudios de imagen o gestión de oxígeno domiciliario. ¿Qué tipo de intervención Lean resuelve la raíz del problema?",
                    [
                        "Incrementar el número de guardias nocturnas de residentes sin modificar horarios de imagen",
                        "Rediseñar el flujo de valor con fecha estimada de alta desde el ingreso, priorización de estudios de alta y ronda multidisciplinaria con trabajo social",
                        "Prohibir que ingresen pacientes con insuficiencia cardiaca en fines de semana",
                        "Solicitar una ampliación arquitectónica de 20 camas nuevas antes de auditar procesos",
                    ],
                    1,
                    "Las esperas administrativas y diagnósticas son desperdicios clásicos (muda); eliminarlos mediante mapeo de flujo libera capacidad sin construir camas nuevas.",
                ),
                preg(
                    "Si implementas un programa agresivo para acortar la estancia media en Medicina Interna de 6.5 a 4.5 días, ¿qué indicador de balance debes vigilar obligatoriamente para descartar altas prematuras?",
                    [
                        "Exclusivamente el consumo mensual de papelería de oficina",
                        "Tasa de reingresos no programados a 30 días y mortalidad posalta (o visitas tempranas a urgencias)",
                        "Número de sesiones bibliográficas impartidas por residentes",
                        "Porcentaje de habitaciones pintadas durante el trimestre",
                    ],
                    1,
                    "Los indicadores de balance detectan consecuencias adversas no deseadas; acortar estancia sin transiciones seguras puede disparar reingresos y mortalidad.",
                ),
                preg(
                    "En la planeación anual de flujo hospitalario, ¿cuál de las siguientes medidas aborda directamente la 'variabilidad artificial'?",
                    [
                        "Aumentar la capacidad de reserva para responder a epidemias súbitas de influenza",
                        "Suavizar la programación de ingresos electivos y asegurar disponibilidad diagnóstica y de altas los fines de semana",
                        "Contratar camas móviles exclusivamente para desastres naturales",
                        "Cerrar aleatoriamente 10 % de las camas censables los lunes por la mañana",
                    ],
                    1,
                    "La variabilidad artificial surge de decisiones internas de programación y horarios; suavizar agendas y habilitar altas continuas la reduce sustancialmente.",
                ),
                preg(
                    "Una jefatura revisa el presupuesto trimestral y observa +28 % en gasto de fármacos y estudios, con +5 % en egresos y +3 % en CMI. ¿Cuál es la decisión directiva técnicamente correcta?",
                    [
                        "Aplicar un recorte uniforme de 25 % a todos los medicamentos incluyendo insulina y antibióticos empíricos",
                        "Auditar la variación de intensidad/precio (+20 % residual) mediante apego a guías PROA, pertinencia de estudios y precios unitarios",
                        "Congelar el ingreso de pacientes mayores de 65 años durante el siguiente trimestre",
                        "Reportar el incremento como inevitable sin analizar impulsores específicos",
                    ],
                    1,
                    "Descomponer volumen, severidad (CMI) e intensidad permite corregir sobreutilización real sin comprometer intervenciones esenciales.",
                ),
                preg(
                    "Al iniciar un proyecto de conciliación farmacológica al alta para reducir reingresos, ¿qué estrategia de implementación sigue correctamente el ciclo PDSA?",
                    [
                        "Emitir una circular obligatoria para todo el hospital y evaluarla únicamente un año después",
                        "Pilotar el proceso en una sola ala durante 2 semanas, medir apego y tiempo invertido, ajustar fricciones y luego escalar progresivamente",
                        "Esperar a adquirir un software costoso antes de realizar cualquier cambio de comunicación",
                        "Sancionar administrativamente al equipo que no cumpla 100 % desde el primer día",
                    ],
                    1,
                    "Los ciclos PDSA prueban cambios a pequeña escala, miden impacto real y aprenden rápidamente antes de estandarizar en toda la institución.",
                ),
                preg(
                    "¿Qué característica define a un cuadro de mando integral (Balanced Scorecard) bien diseñado para la jefatura de Medicina Interna?",
                    [
                        "Concentrarse únicamente en el ahorro financiero mensual para demostrar productividad",
                        "Equilibrar indicadores de calidad clínica/seguridad, experiencia del paciente, eficiencia operativa y formación/bienestar del personal",
                        "Registrar solo indicadores sin meta ni responsable para evitar tensiones entre médicos",
                        "Mostrar únicamente datos anuales históricos sin desagregación por servicio o turno",
                    ],
                    1,
                    "Un Balanced Scorecard evita distorsiones monofocales integrando clínica, paciente, operación/finanzas y aprendizaje/equipo con metas y responsables claros.",
                ),
            ],
            "caso": {
                "titulo": "Jefatura de Medicina Interna: crisis de saturación y SMR elevado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Asumes la jefatura de un servicio de Medicina Interna de 45 camas censables. El último trimestre registró ocupación de 96 %, estancia media de 8.2 días, boarding en urgencias de 18 horas promedio y una tasa cruda de mortalidad de 7.1 %. La dirección te presiona para 'dar de alta más rápido' hoy mismo. ¿Cuál es tu primer paso diagnóstico antes de dictar medidas?",
                        "opciones": [
                            {"t": "Ordenar que todo paciente con más de 5 días sea egresado de inmediato para bajar la estancia media antes del fin de mes", "ok": False, "ir": "n1", "fb": "Riesgo grave: acelerar egresos sin auditar severidad ni condiciones de seguridad incrementa reingresos graves y mortalidad posalta."},
                            {"t": "Desglosar KPIs ajustados por riesgo (CMI/GRD y SMR), revisar mediana de estancia, valores atípicos >percentil 95 y mapear bloqueos del flujo de egreso", "ok": True, "ir": "n2", "fb": "Correcto: diagnosticas si la desviación proviene de mayor complejidad real o de ineficiencia operativa antes de intervenir."},
                            {"t": "Exigir la construcción de un nuevo piso hospitalario como única solución y suspender auditorías internas", "ok": False, "ir": "n1", "fb": "Inviable a corto plazo y metodológicamente erróneo sin primero optimizar el flujo actual de camas."},
                        ],
                    },
                    "n2": {
                        "texto": "Tu análisis revela CMI estable, SMR de 1.24 (exceso de muertes esperadas), mediana de estancia de 6 días con cola larga de casos esperando imagen/oxígeno domiciliario, y cero altas programadas los fines de semana. ¿Qué intervención operativa de 30 días priorizas con un ciclo PDSA?",
                        "opciones": [
                            {"t": "Implementar ronda interdisciplinaria diaria con fecha estimada de alta, priorización de estudios de egreso y cobertura de altas en fin de semana en un ala piloto", "ok": True, "ir": "n3", "fb": "Excelente: ataca variabilidad artificial y desperdicios Lean con un piloto medible antes de escalar."},
                            {"t": "Reemplazar la supervisión clínica por correo electrónico para ahorrar tiempo en el pase de visita", "ok": False, "ir": "n2", "fb": "Debilita el razonamiento clínico, la seguridad y el rescate oportuno de pacientes deteriorados."},
                            {"t": "Imponer cuotas punitivas a los médicos con más de 2 defunciones al mes sin revisar expedientes", "ok": False, "ir": "n2", "fb": "Genera cultura defensiva, manipulación de datos y rechazo a atender casos complejos sin resolver la causa sistémica."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras 8 semanas la ocupación bajó a 86 %, el boarding en urgencias disminuyó a 7 horas y la EMH cayó a 6.4 días. Para asegurar que la mejoría sea real y sostenible —sin ocultar daños colaterales ni agotar al equipo—, ¿qué combinación de indicadores incorporas en tu tablero mensual?",
                        "opciones": [
                            {"t": "Mantener únicamente el conteo total de egresos mensuales porque resume todo el desempeño", "ok": False, "ir": "n3", "fb": "Un indicador aislado oculta reingresos, mortalidad posalta y sobrecarga laboral."},
                            {"t": "Integrar indicadores de resultado (SMR, EMH O/E), de balance (reingresos no programados a 30 días, mortalidad posalta) y de bienestar/carga del personal en un Balanced Scorecard", "ok": True, "ir": "fin", "fb": "Gobernanza sobresaliente: aseguras sostenibilidad clínica, financiera y humana con transparencia."},
                            {"t": "Ocultar los datos de reingresos para no alarmar a la dirección general", "ok": False, "ir": "n3", "fb": "Contrario a la integridad ética y a la gobernanza basada en evidencia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor directivo. Diagnosticaste mediante ajuste por riesgo GRD/SMR, eliminaste cuellos de botella con Lean y PDSA y blindaste la sostenibilidad mediante un cuadro de mando equilibrado con indicadores de balance.",
                    },
                },
            },
            "guias": [
                {"nombre": "IHI — Achieving Hospital-Wide Patient Flow (White Paper)", "anio": 2020, "url": "https://www.ihi.org/"},
                {"nombre": "AHRQ — Hospital Readmissions and Transitions of Care Resources", "anio": 2024, "url": "https://www.ahrq.gov/patient-safety/index.html"},
                {"nombre": "OECD — Health at a Glance & Hospital Performance Indicators", "anio": 2023, "url": "https://www.oecd.org/en/topics/health.html"},
                {"nombre": "WHO — Integrated Health Services and Quality of Care", "anio": 2024, "url": "https://www.who.int/teams/integrated-health-services/patient-safety/policy/global-patient-safety-action-plan"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b4-seguridad-gestion-riesgos",
            "numero": 2,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Seguridad del paciente y gestión de riesgos clínicos",
            "subtitulo": "Análisis causa-raíz (ACR), análisis modal de fallos y efectos (AMFE), cultura justa y reporte de eventos adversos",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Modelo del queso suizo, ACR con diagrama de Ishikawa, matriz AMFE (NPR) y algoritmo de cultura justa",
            "preguntaInicial": "Un paciente de 72 años recibió una sobredosis de insulina intravenosa de diez veces la dosis en piso de Medicina Interna durante un cambio de turno saturado, resultando en neuroglucopenia grave: ¿cómo conduces un ACR riguroso sin cazar culpables, aplicas cultura justa y rediseñas barreras mediante AMFE para evitar que vuelva a ocurrir?",
            "resumen": {
                "intro": "La seguridad del paciente no se logra pidiendo al personal sanitario 'poner más atención' ni sancionando al último profesional que cometió un desliz en un sistema defectuoso. En organizaciones de alta confiabilidad, la gestión de riesgos clínicos combina herramientas reactivas —como el Análisis Causa-Raíz (ACR) tras eventos adversos o centinela— con herramientas proactivas como el Análisis Modal de Fallos y Efectos (AMFE), sostenidas por un sistema voluntario de notificación, cultura justa y cuidado a las segundas víctimas. Esta lección te prepara para liderar investigaciones sistémicas de seguridad en Medicina Interna.",
                "secciones": [
                    {
                        "titulo": "Taxonomía de incidentes y arquitectura del error en sistemas complejos",
                        "rotulos": [
                            "Cuasifalla y evento adverso",
                            "Definición de centinela",
                            "Modelo del queso suizo",
                            "Fallas activas y latentes",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-acr-amfe",
                            "Taxonomía de eventos de seguridad, secuencia de ACR/AMFE y algoritmo de cultura justa para gestión hospitalaria.",
                        ),
                        "puntos": [
                            "Estandarizar definiciones conforme a OMS y CSG evita ambigüedades: una cuasifalla (near miss) se intercepta antes de llegar al paciente; un incidente sin daño alcanza al paciente sin lesión; un evento adverso causa daño no intencional por atención médica; y un evento centinela produce muerte o daño permanente grave inesperado que exige investigación obligatoria.",
                            "Los sistemas maduros celebran la captura de cuasifallas porque muestran grietas antes de cobrar víctimas. Según la pirámide de Heinrich y Bird, detrás de cada centinela hay decenas de daños menores y cientos de cuasifallas ocultas; investigar solo tragedias deja ciego al hospital frente al riesgo acumulado.",
                            "En el modelo del queso suizo de James Reason, cada barrera defensiva (doble verificación, alertas inteligentes del expediente, protocolos de farmacia, comunicación estructurada I-PASS y supervisión senior) posee orificios dinámicos. El daño grave surge únicamente cuando los agujeros de varias capas se alinean de manera simultánea y permiten que la trayectoria del peligro alcance directamente al paciente.",
                            "Distingue fallas activas (el desliz o error frontal cometido al pie de cama) de condiciones latentes (apariencia similar en fármacos LASA, fatiga por turnos extendidos, desensibilización por alertas excesivas y mal diseño ergonómico en entregas de turno). Sancionar únicamente la falla activa deja intacto el entorno defectuoso y garantiza que otro profesional repita el mismo error.",
                        ],
                    },
                    {
                        "titulo": "Análisis causa-raíz (ACR): metodología sistemática y jerarquía de acciones",
                        "rotulos": [
                            "Equipo y línea de tiempo",
                            "Cinco porqués e Ishikawa",
                            "Declaraciones causales",
                            "Jerarquía de intervenciones",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Representación integrada del modelo del queso suizo de Reason, diagrama de causa-efecto (Ishikawa) y escudo de seguridad clínica.",
                        ),
                        "puntos": [
                            "El Análisis Causa-Raíz (ACR) es una investigación retrospectiva e interdisciplinaria obligatoria tras eventos centinela o adversos graves recurrentes. Inicia conteniendo el daño, reuniendo equipo imparcial con facilitador entrenado y elaborando una línea de tiempo factual verificada en expediente y entrevistas no punitivas.",
                            "Los 'cinco porqués' y el diagrama de Ishikawa ordenan factores contribuyentes en factor humano, comunicación, normas, tecnología, fármacos, entorno y organización. Nunca aceptes frases vagas como 'falta de cuidado' o 'error humano' como causa raíz.",
                            "Culmina en declaraciones causales (causa → efecto → evento) libres de culpa personal: por ejemplo, 'concentraciones no estandarizadas y frascos similares facilitaron confusión nocturna y sobredosis decuplicada'. Así emergen rediseños concretos en lugar de exhortos vagos.",
                            "La jerarquía de efectividad (ingeniería de factores humanos y VA NCPS) clasifica acciones en fuertes (funciones forzantes, estandarización física, eliminación de insumos peligrosos y bloqueos de software no omitibles), intermedias (listas cognitivas de verificación, alertas contextuales y doble verificación independiente) y débiles (memorándums, avisos verbales y capacitación aislada). Todo ACR exige al menos una barrera fuerte o intermedia con responsable asignado, fecha compromiso y métrica objetiva de adherencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras un error grave de administración de cloruro de potasio concentrado directo en bolo en piso, el comité propone como única medida enviar un memorándum recordatorio y dar una plática de 20 minutos. ¿Por qué es insuficiente desde la jerarquía de acciones del ACR y qué rediseño fuerte propones?",
                            "respuesta": "Capacitación y memorándums son acciones débiles con altísima tasa de recaída bajo estrés o fatiga. Propón una función forzante fuerte: retirar viales de KCl concentrado de los botiquines de piso, centralizar diluciones estandarizadas en farmacia y usar bombas inteligentes con límites duros de velocidad y alerta de código de barras.",
                        },
                    },
                    {
                        "titulo": "Análisis modal de fallos y efectos (AMFE): gestión proactiva del riesgo",
                        "rotulos": [
                            "Enfoque preventivo",
                            "Mapa del proceso crítico",
                            "Cálculo de NPR (S×O×D)",
                            "Priorización por severidad",
                        ],
                        "puntos": [
                            "Mientras el ACR es reactivo, el AMFE (FMEA) analiza prospectivamente procesos de alto riesgo antes del daño: nuevos biológicos, apertura de áreas, migración a expediente electrónico, quimioterapia o transfusión sanguínea.",
                            "El equipo mapea cada subpaso mediante un diagrama de flujo detallado preguntando sistemáticamente qué podría fallar (modo de fallo), qué daño clínico causaría si ocurriera (efecto) y qué mecanismo del entorno podría dispararlo (causa potencial), revelando traspasos ambiguos, redundancias frágiles y puntos únicos de fallo invisibles cuando el protocolo se diseña únicamente desde el escritorio.",
                            "Cada fallo se puntúa del 1 al 10 en Severidad (S), Ocurrencia (O) y dificultad de Detectabilidad (D, donde 10 es indetectable). NPR = S × O × D (rango 1–1,000) ayuda a jerarquizar recursos de rediseño.",
                            "No mires solo el NPR total: un fallo letal raro (S=10, O=2, D=3 → NPR=60) supera en urgencia a uno trivial frecuente (S=4, O=5, D=5 → NPR=100). Todo modo con S = 9–10 recibe prioridad automática de función forzante y recálculo residual.",
                        ],
                    },
                    {
                        "titulo": "Cultura justa: equilibrio entre aprendizaje sistémico y rendición de cuentas",
                        "rotulos": [
                            "Tres tipos de conducta",
                            "Error humano y consuelo",
                            "Conducta de riesgo",
                            "Imprudencia temeraria",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-acr-amfe",
                            "Matriz decisional de cultura justa diferenciando error humano, conducta de riesgo e imprudencia temeraria.",
                        ),
                        "puntos": [
                            "La cultura justa no equivale a impunidad absoluta ni a cultura punitiva ciega; es un marco de gobernanza psicológicamente seguro que diferencia con equidad las acciones del personal según su origen conductual, preservando la rendición de cuentas profesional y el aprendizaje continuo. Su propósito central consiste en fomentar el reporte honesto y oportuno de errores y cuasifallas sin temor a represalias injustas, al tiempo que traza límites inequívocos frente a conductas deliberadamente inseguras.",
                            "Según el algoritmo de David Marx, existen tres categorías conductuales claramente diferenciadas. La primera es el error humano involuntario —un desliz, olvido o equivocación inadvertida al actuar de buena fe—. Frente a él, la respuesta institucional apropiada es consolar al profesional afectado, evitar el reproche moral y corregir las condiciones del entorno, herramientas o cargas de trabajo que facilitaron el error. Sancionar errores humanos honestos jamás mejora la seguridad y solo impulsa el silencio organizacional.",
                            "La segunda categoría es la conducta de riesgo o atajo (at-risk behavior): una elección donde el profesional omite una regla de seguridad porque no percibe el peligro o porque considera el riesgo injustificadamente menor frente a la presión operativa —como saltar la higiene de manos o evitar la doble verificación en una guardia saturada—. Aquí corresponde orientación cercana (coaching), eliminación de incentivos perversos que premian velocidad sobre seguridad y rediseño ergonómico para que hacer lo correcto sea el camino más sencillo.",
                            "La tercera categoría es la conducta temeraria o imprudente (reckless behavior): la decisión consciente de despreciar un riesgo sustancial e injustificable para el paciente —como ejercer bajo intoxicación, falsificar intencionalmente resultados del expediente o realizar un procedimiento invasivo sin consentimiento ni capacidad existiendo alternativa segura—. Solo esta categoría amerita acción disciplinaria formal y proporcional, independientemente de si por pura suerte se produjo o no daño físico final.",
                        ],
                    },
                    {
                        "titulo": "Sistemas de reporte de eventos adversos, sesgos de notificación y retroalimentación",
                        "rotulos": [
                            "Características del reporte",
                            "Barreras psicológicas",
                            "Cierre del ciclo (feedback)",
                            "Triangulación de fuentes",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Detección temprana de fallas latentes combinando reportes voluntarios, auditorías clínicas y barreras protectoras del equipo.",
                        ),
                        "puntos": [
                            "Un sistema eficaz de notificación de incidentes cumple cinco características esenciales descritas por la OMS: es confidencial o anónimo opcionalmente, independiente de procesos disciplinarios punitivos, centrado en el aprendizaje sistémico, oportuno en la respuesta y gestionado por personal con competencia técnica en factores humanos. En México se complementa con la notificación obligatoria de reacciones adversas a medicamentos (farmacovigilancia, NOM-220-SSA1-2016) y fallas de dispositivos médicos (tecnovigilancia, NOM-240-SSA1-2012) hacia los comités institucionales y COFEPRIS.",
                            "El subreporte crónico sigue siendo el principal obstáculo de la seguridad clínica en hospitales. Las barreras más frecuentes incluyen temor a represalias legales o laborales, vergüenza frente a colegas, formularios electrónicos engorrosos de diez minutos y percepción extendida de inutilidad ('nadie lee los reportes ni cambia nada'). Facilitar reportes breves en menos de noventa segundos desde dispositivos clínicos y proteger legalmente el propósito de mejora duplica o triplica la captura útil de cuasifallas críticas.",
                            "La regla de oro para sostener el volumen y la calidad de los reportes es cerrar visiblemente el ciclo de retroalimentación (closing the loop). Cada vez que un residente o enfermera notifica un riesgo —por ejemplo, una etiqueta confusa o una alerta defectuosa— el comité de seguridad debe devolver respuesta concisa explicando qué cambio concreto se ejecutó gracias a su reporte. Si la organización recibe información pero nunca comparte acciones, el personal interpreta indiferencia y cesa de notificar.",
                            "Conviene recordar que la tasa de reportes voluntarios NO mide la seguridad real ni permite comparar qué hospital tiene menos daños; paradójicamente, los hospitales más seguros suelen exhibir inicialmente tasas más altas de reporte debido a su sólida cultura de transparencia. Por ello, todo servicio de Medicina Interna debe triangular múltiples fuentes de detección: reportes voluntarios, herramientas de búsqueda activa (Global Trigger Tool de IHI), revisión de historias con muerte o reingreso, rondas ejecutivas de seguridad y datos de farmacia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un AMFE del proceso de transfusión en piso identificas dos fallas: (A) error de etiquetado con muestra cruzada incorrecta (S=10, O=2, D=4); (B) retraso administrativo menor de 20 minutos en entrega de formato físico (S=2, O=7, D=6). Calcula ambos NPR y define cuál rediseñas primero.",
                            "respuesta": "Falla A: NPR = 10 × 2 × 4 = 80 (pero Severidad = 10, potencialmente mortal por reacción hemolítica aguda). Falla B: NPR = 2 × 7 × 6 = 84. Aunque B tiene NPR ligeramente mayor, A exige prioridad absoluta e inmediata por su severidad catastrófica (S >=9).",
                        },
                    },
                    {
                        "titulo": "Transparencia abierta (disclosure) y cuidado integral de las segundas víctimas",
                        "rotulos": [
                            "Comunicación honesta",
                            "Deber ético de disculpa",
                            "Síndrome de segunda víctima",
                            "Soporte en tres niveles",
                        ],
                        "puntos": [
                            "Cuando ocurre un evento adverso con daño, el paciente y su familia (las primeras víctimas) tienen derecho ético y legal a una comunicación abierta, oportuna, empática y honesta sobre lo sucedido, las consecuencias clínicas reales y las medidas tomadas para mitigar el daño y evitar repetición. Encubrir o minimizar hechos no solo lesiona la dignidad humana y la confianza médica; la evidencia demuestra que la opacidad multiplica la ira familiar y la probabilidad de quejas formales y demandas judiciales.",
                            "La revelación honesta (open disclosure) debe conducirse de forma planeada junto con el equipo directivo y asesoría institucional, usando lenguaje claro libre de jerga defensiva, expresando lamentación sincera y disculpa humana por el daño sufrido, evitando especular sobre culpables antes del ACR y comprometiendo seguimiento clínico cercano. Nunca deben alterarse notas previas del expediente ni ocultarse estudios; la transparencia documentada en tiempo real fortalece la integridad profesional y ética del servicio.",
                            "El término 'segunda víctima' (descrito por Albert Wu) identifica al profesional sanitario que experimenta trauma emocional, culpa paralizante, insomnio, ansiedad, pérdida de confianza clínica o ideación autolítica tras verse involucrado en un evento adverso grave o muerte inesperada. Ignorar este impacto humano no solo constituye una falta de compasión laboral: un médico afectado sin soporte presenta mayor riesgo de abandonar la profesión, caer en práctica defensiva y cometer un nuevo error inmediato.",
                            "Los hospitales de alta confiabilidad estructuran programas de apoyo a segundas víctimas en tres niveles escalonados (modelo de Scott): nivel 1 de contención inmediata empática por colegas del propio servicio (pausa laboral segura y escucha no enjuiciadora); nivel 2 de acompañamiento entrenado por pares dentro del hospital durante el seguimiento y el ACR; y nivel 3 de derivación confidencial a psicología o psiquiatría especializada. Proteger tanto al paciente como al clínico consolida una verdadera cultura de seguridad madura.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa operativa: ACR vs. AMFE y algoritmo de cultura justa",
                    "columnas": ["Herramienta / Nivel", "Cuándo se usa", "Acción o salida obligatoria"],
                    "filas": [
                        ["ACR (reactivo)", "Después de evento centinela o adverso grave", "Línea de tiempo + 5 porqués/Ishikawa + barreras fuertes con responsable"],
                        ["AMFE (proactivo)", "Antes de implementar o rediseñar procesos críticos", "Cálculo de NPR = S×O×D; prioridad absoluta si S >=9"],
                        ["Error humano", "Desliz u olvido involuntario de buena fe", "Consolar al clínico y rediseñar el sistema/entorno"],
                        ["Conducta de riesgo", "Atajo habitual que subestima el peligro real", "Coaching cercano, alinear incentivos y facilitar proceso seguro"],
                        ["Imprudencia temeraria", "Desprecio consciente de riesgo sustancial", "Acción disciplinaria formal y proporcional"],
                    ],
                },
                "banderas_rojas": [
                    "Aceptar 'falta de atención' o 'error humano' como conclusión final de un Análisis Causa-Raíz sin investigar condiciones latentes del sistema.",
                    "Proponer únicamente memorándums, firmas de enterado o capacitación verbal aislada tras un evento centinela con fármacos de alto riesgo.",
                    "Utilizar la tasa absoluta de reportes voluntarios como indicador punitivo para calificar qué turno o servicio es 'más inseguro'.",
                    "Omitir la comunicación honesta con el paciente/familia o dejar sin apoyo psicológico inmediato a una segunda víctima tras un evento grave.",
                ],
                "perlas": [
                    "Las cuasifallas son oro operativo: permiten reparar grietas del sistema antes de que se alineen los agujeros del queso suizo.",
                    "En AMFE, la severidad catastrófica (S = 9–10) siempre supera al NPR numérico bruto al momento de priorizar rediseños.",
                    "La cultura justa no es impunidad: traza una línea clara y justa entre error honesto, conducta de riesgo e imprudencia temeraria.",
                    "La herramienta Global Trigger Tool detecta hasta diez veces más eventos adversos que el reporte voluntario aislado.",
                    "Cerrar el ciclo de retroalimentación (closing the loop) es el predictor más potente de reportes sostenidos por parte del equipo.",
                    "La transparencia empática con la familia reduce litigios y preserva la integridad moral del médico y de la institución.",
                ],
            },
            "guion": {
                "entrada": "Hoy abordaremos el corazón de la alta confiabilidad hospitalaria: seguridad del paciente y gestión de riesgos clínicos. Como R4 aprenderás a sustituir la búsqueda de culpables por investigación sistémica, rediseño proactivo y cultura justa.",
                "puentes": [
                    "Empecemos dominando la taxonomía exacta de incidentes y la lógica de fallas activas frente a latentes en el modelo del queso suizo.",
                    "Revisemos ahora paso a paso cómo conducir un Análisis Causa-Raíz riguroso usando línea de tiempo, Ishikawa y la jerarquía de acciones fuertes.",
                    "Pasemos de lo reactivo a lo proactivo con el Análisis Modal de Fallos y Efectos, aprendiendo a interpretar NPR y severidad crítica.",
                    "Después analizaremos el algoritmo de cultura justa para responder con equidad ante errores humanos, conductas de riesgo e imprudencia.",
                    "Integraremos el diseño de sistemas de reporte efectivos, cierre del ciclo y triangulación mediante herramientas como Global Trigger Tool.",
                    "Finalizaremos con comunicación honesta hacia primeras víctimas y el soporte estructurado a segundas víctimas dentro del equipo médico.",
                ],
                "cierre": "Cuando transformas un error en una barrera más fuerte, proteges a miles de pacientes futuros; la seguridad real nace del diseño inteligente, la transparencia y el respeto mutuo.",
            },
            "tarjetas": [
                card("¿Qué diferencia a una cuasifalla (near miss) de un evento adverso y de un evento centinela?", "La cuasifalla se intercepta antes de llegar al paciente; el evento adverso produce daño no intencional por la atención; el centinela causa muerte o daño permanente grave inesperado."),
                card("En el modelo del queso suizo de Reason, ¿qué distingue una falla activa de una condición latente?", "La falla activa es el desliz inmediato en línea frontal; la condición latente es el defecto estructural del sistema (diseño, fatiga, fármacos LASA) que permanece oculto y favorece el error."),
                card("¿Cuál es la secuencia correcta para conducir un Análisis Causa-Raíz (ACR)?", "Contener daño → formar equipo imparcial → línea de tiempo factual → análisis de factores (Ishikawa/5 porqués) → declaraciones causales → acciones fuertes con responsable y métrica."),
                card("Dentro de la jerarquía de efectividad de acciones correctivas, ¿cuál es la diferencia entre una barrera fuerte y una débil?", "Fuertes: funciones forzantes, eliminación de riesgo, estandarización física o candados de software. Débiles: memorándums, pláticas informativas o exhortos a 'tener cuidado'."),
                card("¿Qué significa cada factor en la fórmula NPR = S × O × D del análisis AMFE?", "Severidad del daño potencial (1–10), probabilidad de Ocurrencia (1–10) y dificultad de Detectabilidad antes del daño (1–10, donde 10 es indetectable)."),
                card("En un AMFE clínico, ¿por qué no debe priorizarse únicamente por el puntaje NPR total?", "Porque un fallo raro pero mortal (S=10, O=2, D=3 → NPR=60) exige barreras inmediatas por encima de fallos frecuentes pero triviales (S=2, O=7, D=6 → NPR=84)."),
                card("Según el modelo de cultura justa, ¿cuál es la respuesta institucional ante un error humano involuntario?", "Consolar empáticamente al profesional y rediseñar el proceso o entorno; nunca aplicar castigos que silencien el reporte de riesgos."),
                card("¿Cómo responde una cultura justa ante una 'conducta de riesgo' o atajo operativo habitual?", "Mediante coaching, revisión de incentivos/presiones operativas y facilitación ergonómica para que cumplir la norma sea la opción más práctica."),
                card("¿Qué define a la imprudencia temeraria (reckless behavior) dentro de la cultura justa?", "Despreciar conscientemente un riesgo sustancial e injustificable para el paciente; amerita medida disciplinaria formal independientemente del desenlace."),
                card("¿Por qué un aumento inicial en reportes voluntarios de incidentes suele reflejar mejora en cultura de seguridad?", "Porque indica mayor confianza, seguridad psicológica y conciencia de riesgo del personal, no necesariamente un aumento real de daños."),
                card("¿Qué herramienta activa complementa al subreporte voluntario para medir eventos adversos con mayor sensibilidad?", "Global Trigger Tool del IHI (auditoría estructurada de expedientes mediante 'disparadores' clínicos), triangulada con mortalidad, reingresos y farmacovigilancia."),
                card("¿Quiénes constituyen las 'primeras' y 'segundas víctimas' tras un evento adverso grave?", "Primeras víctimas: paciente y familia (merecen revelación abierta y reparación). Segundas víctimas: profesionales sanitarios afectados emocionalmente (requieren soporte en 3 niveles)."),
            ],
            "preguntas": [
                preg(
                    "Un paciente sufre una reacción hemolítica grave por transfusión de concentrado eritrocitario destinado al compañero de cuarto. La investigación demuestra falta de escaneo de brazalete, etiquetas idénticas y sobrecarga nocturna. ¿Cuál de las siguientes recomendaciones pertenece al nivel MÁS FUERTE de la jerarquía del ACR?",
                    [
                        "Enviar un correo recordatorio enfatizando la importancia de la concentración nocturna",
                        "Implementar verificación obligatoria por código de barras con bloqueo de sistema que impida transfundir si brazalete y unidad no coinciden",
                        "Hacer firmar al personal de piso un compromiso moral de no equivocarse",
                        "Colocar un cartel impreso de colores en la estación de enfermería",
                    ],
                    1,
                    "Una función forzante física o tecnológica que bloquea el error antes de llegar al paciente es mucho más efectiva que recordatorios o carteles.",
                ),
                preg(
                    "Durante el rediseño de la quimioterapia ambulatoria se ejecuta un AMFE. El modo de fallo 'confusión de vía intratecal vs. intravenosa de vincristina' obtiene S=10, O=1, D=5 (NPR=50), mientras 'demora de 30 minutos en sala de espera' obtiene S=2, O=8, D=5 (NPR=80). ¿Cuál es la prioridad correcta?",
                    [
                        "Atender exclusivamente la demora en sala porque su NPR de 80 es numéricamente mayor",
                        "Priorizar de inmediato la prevención de vincristina intratecal (S=10) mediante preparación en bolsa de dilución mínima no compatible con vía intratecal",
                        "Ignorar ambos fallos porque ninguno supera el umbral arbitrario de NPR 200",
                        "Multiplicar primero D por O y descartar el factor de severidad",
                    ],
                    1,
                    "En seguridad clínica, todo modo de fallo con severidad catastrófica (9–10) recibe prioridad inmediata de función forzante pese a un NPR moderado.",
                ),
                preg(
                    "Un residente R2 omite rutinariamente el lavado de manos al entrar a aislamientos argumentando que 'con 20 pacientes no alcanza el tiempo'. Conforme al algoritmo de cultura justa, ¿cuál es la clasificación y respuesta apropiada?",
                    [
                        "Error humano involuntario; consolar sin abordar la práctica de omisión",
                        "Conducta de riesgo (atajo); aplicar coaching, asegurar dispensadores accesibles y revisar carga de trabajo e incentivos",
                        "Imprudencia temeraria con despido inmediato en el primer evento observado",
                        "Evento centinela exento de cualquier retroalimentación individual",
                    ],
                    1,
                    "Omitir una barrera por presión percibida subestimando el riesgo es conducta de riesgo: requiere coaching, accesibilidad ergonómica y cambio de entorno.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones ejemplifica inequívocamente una conducta temeraria (reckless behavior) bajo cultura justa?",
                    [
                        "Confundir dos presentaciones casi idénticas de fármacos LASA durante una urgencia nocturna caótica",
                        "Olvidar ajustar manualmente una dosis renal cuando la alerta del expediente estaba desactivada",
                        "Alterar dolosamente notas y resultados de signos vitales en el expediente para encubrir una omisión y evitar ser evaluado",
                        "Requerir ayuda de un adscrito por primera vez al realizar una toracocentesis difícil",
                    ],
                    2,
                    "La falsificación deliberada del expediente implica desprecio consciente del riesgo clínico y la integridad ética, ameritando rendición de cuentas formal.",
                ),
                preg(
                    "El director médico celebra que en el último año los reportes voluntarios de incidentes cayeron de 180 a 12 y concluye que 'ahora el hospital es 15 veces más seguro'. ¿Por qué su conclusión es metodológicamente errónea?",
                    [
                        "Porque las tasas de reporte voluntario solo deben dividirse entre el número de camas",
                        "Porque una caída brusca en reportes suele reflejar pérdida de confianza, temor punitivo o falta de retroalimentación (subreporte), no ausencia real de daño",
                        "Porque solo los pacientes externos pueden reportar eventos adversos",
                        "Porque los hospitales seguros siempre reportan exactamente cero incidentes",
                    ],
                    1,
                    "El reporte voluntario mide cultura y disposición de notificación; para estimar daño real debe triangularse con herramientas activas como Global Trigger Tool.",
                ),
                preg(
                    "¿Cuál es el defecto metodológico más frecuente al redactar conclusiones de un Análisis Causa-Raíz hospitalario?",
                    [
                        "Incluir personal de enfermería y farmacia en la mesa de trabajo",
                        "Detener la investigación en 'error humano' o 'descortesía' sin identificar factores latentes ni diseñar acciones con responsable y fecha",
                        "Construir una línea de tiempo factual basada en el expediente",
                        "Medir la adherencia a la medida correctiva 90 días después",
                    ],
                    1,
                    "Concluir con culpas individuales aborta el aprendizaje del sistema y deja intactas las condiciones que provocarán la repetición del daño.",
                ),
                preg(
                    "Tras un evento adverso moderado con daño prolongado, el equipo se pregunta cómo informar a la familia. ¿Cuál es el estándar ético de revelación abierta (open disclosure)?",
                    [
                        "Negar el evento y atribuir toda complicación exclusivamente a la enfermedad de base",
                        "Comunicar de forma oportuna, honesta y empática los hechos conocidos, ofrecer disculpa humana sincera, explicar el plan mitigador y documentar objetivamente",
                        "Esperar una demanda judicial formal antes de hablar con la familia",
                        "Señalar públicamente al residente en formación como único responsable frente a los familiares",
                    ],
                    1,
                    "La revelación abierta protege los derechos éticos del paciente, reduce hostilidad/litigios y mantiene integridad clínica y confianza institucional.",
                ),
                preg(
                    "Tras una muerte inesperada asociada a una falla de medicación, una médica joven presenta insomnio severo, culpa paralizante y afirma querer abandonar la residencia. Conforme al modelo de soporte a segundas víctimas (Scott), ¿cuál es la acción prioritaria?",
                    [
                        "Aislarla del equipo y pedirle que resuelva el problema emocional en privado sin hablarlo",
                        "Activación inmediata de contención empática por pares (nivel 1–2), pausa laboral segura y derivación confidencial a soporte psicológico especializado (nivel 3)",
                        "Exhibir su nombre en la sesión general como ejemplo preventivo",
                        "Obligarla a encabezar sola el interrogatorio con los familiares esa misma noche",
                    ],
                    1,
                    "Las segundas víctimas requieren soporte estructurado escalonado para prevenir daño psicológico grave, deserción y nuevos errores clínicos.",
                ),
            ],
            "caso": {
                "titulo": "Comité de Seguridad: evento centinela por fármaco de alto riesgo",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "En tu hospital ocurre un evento grave: un paciente de 72 años recibió 10 veces la dosis indicada de insulina IV en piso durante un cambio de turno saturado, desarrollando hipoglucemia grave y crisis convulsivas antes de ser revertido. El jefe administrativo exige 'despedir al residente responsable hoy mismo'. Como líder de calidad de Medicina Interna, ¿qué decisión tomas primero?",
                        "opciones": [
                            {"t": "Avalar la sanción inmediata para tranquilizar a la administración y cerrar el caso sin investigar", "ok": False, "ir": "n1", "fb": "Error crítico: sancionar la falla activa antes de investigar condiciones latentes perpetúa el riesgo y destruye la cultura de reporte."},
                            {"t": "Estabilizar al paciente, asegurar revelación abierta con la familia, brindar soporte inicial a la segunda víctima y convocar un ACR interdisciplinario no punitivo", "ok": True, "ir": "n2", "fb": "Correcto: proteges primeras y segundas víctimas y abres una investigación sistémica rigurosa."},
                            {"t": "Eliminar discretamente la nota de administración del expediente electrónico para evitar riesgos legales", "ok": False, "ir": "n1", "fb": "Ilegal y gravemente antiético; constituye alteración de expediente y conducta temeraria."},
                        ],
                    },
                    "n2": {
                        "texto": "El ACR identifica múltiples condiciones latentes: prescripción sin espacio antes de 'U' confundida con '0', ausencia de bomba inteligente con límite de insulina, y sobrecarga durante el pase de guardia sin entrega estructurada I-PASS. ¿Qué paquete de acciones priorizas?",
                        "opciones": [
                            {"t": "Publicar un cartel que diga 'no abreviar unidades' y repetir una plática anual de farmacología", "ok": False, "ir": "n2", "fb": "Acciones débiles insuficientes para fármacos de alto riesgo como insulina intravenosa."},
                            {"t": "Combinar barreras fuertes (prohibición electrónica de abreviatura 'U', concentraciones estándar y bombas inteligentes con límites duros) con doble verificación independiente y entrega I-PASS", "ok": True, "ir": "n3", "fb": "Excelente: priorizas jerarquía fuerte e intermedia con responsables y fechas verificables."},
                            {"t": "Prohibir el uso de insulina en todo el hospital sin protocolo sustituto", "ok": False, "ir": "n2", "fb": "Inviable clínicamente; genera daño por hiperglucemia y cetoacidosis no tratada."},
                        ],
                    },
                    "n3": {
                        "texto": "Seis meses después propones aplicar un AMFE al nuevo protocolo de infusión antes de extenderlo a urgencias y UCI, y notas además que el personal reporta ahora el triple de cuasifallas de insulina. ¿Cómo interpretas y comunicas este resultado?",
                        "opciones": [
                            {"t": "Lo celebras como signo de cultura de seguridad madura, cierras el ciclo compartiendo las mejoras generadas por esos reportes y priorizas en AMFE los modos de fallo con severidad >=9", "ok": True, "ir": "fin", "fb": "Liderazgo de alta confiabilidad ejemplar: cultura justa, cierre de ciclo y prevención proactiva."},
                            {"t": "Lo declaras fracaso porque aumentaron los reportes y suspenden el sistema de notificación", "ok": False, "ir": "n3", "fb": "Error de interpretación clásico: más reportes de cuasifallas indican mayor transparencia y detección temprana antes del daño."},
                            {"t": "Ignoras el AMFE porque el piso ya tuvo un ACR hace seis meses", "ok": False, "ir": "n3", "fb": "Transferir procesos a áreas distintas como urgencias o UCI introduce nuevos riesgos que requieren análisis proactivo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con estándar de alta confiabilidad. Gestionaste el evento con revelación abierta, cultura justa, ACR con barreras fuertes y transición hacia prevención proactiva mediante AMFE.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO — Global Patient Safety Action Plan 2021–2030", "anio": 2021, "url": "https://www.who.int/teams/integrated-health-services/patient-safety/policy/global-patient-safety-action-plan"},
                {"nombre": "AHRQ PSNet — Patient Safety Primers (RCA, FMEA & Just Culture)", "anio": 2024, "url": "https://psnet.ahrq.gov/"},
                {"nombre": "IHI — Patient Safety and Global Trigger Tool", "anio": 2024, "url": "https://www.ihi.org/"},
                {"nombre": "DOF — NOM-220-SSA1-2016, Instalación y operación de la farmacovigilancia", "anio": 2017, "url": "https://www.gob.mx/cofepris"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b4-economia-salud-farmacoeconomia",
            "numero": 3,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Economía de la salud y farmacoeconomía",
            "subtitulo": "Análisis costo-efectividad y costo-utilidad, guías de práctica clínica y sostenibilidad financiera del sistema de salud en México",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Balanza costo-utilidad (QALY/ICER), plano de costo-efectividad, GPC de CENETEC y financiamiento sanitario mexicano",
            "preguntaInicial": "Un nuevo anticuerpo monoclonal reduce exacerbaciones graves en 25 % y suma 0.40 AVAC por paciente, pero cuesta $480,000 MXN adicionales por año frente al estándar: ¿cómo evalúas su RCEI/ICER, analizas el impacto presupuestario en el sistema público mexicano y decides su incorporación racional en una guía institucional?",
            "resumen": {
                "intro": "Todo presupuesto sanitario es finito frente a necesidades potencialmente infinitas; por ello, cada peso destinado a una intervención de alto costo y beneficio marginal representa salud no producida en otro paciente (costo de oportunidad). El internista R4 participa activamente en comités de farmacia y terapéutica, implementación de guías clínicas y evaluación crítica de nuevas tecnologías. Dominar los métodos farmacoeconómicos, el significado exacto de los AVAC y los retos fiscales del sistema de salud en México permite conciliar innovación terapéutica, equidad y sostenibilidad financiera.",
                "secciones": [
                    {
                        "titulo": "Fundamentos de evaluación económica: minimización, efectividad, utilidad y beneficio",
                        "rotulos": [
                            "Escasez y costo oportunidad",
                            "Perspectiva del análisis",
                            "Tipos de evaluación (AMC-ACB)",
                            "Costos directos e indirectos",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-farmacoeconomia",
                            "Marco conceptual de evaluaciones farmacoeconómicas, cálculo de RCEI/ICER, guías clínicas e impacto presupuestario.",
                        ),
                        "puntos": [
                            "La economía de la salud asigna recursos finitos para maximizar salud poblacional y equidad. Su principio rector es el costo de oportunidad: financiar una terapia costosa implica renunciar al beneficio alternativo de esos pesos en prevención, vacunación o medicamentos esenciales.",
                            "Declara siempre la perspectiva antes de medir costos. La perspectiva del pagador institucional incluye solo gastos médicos directos financiados; la social añade gasto de bolsillo, traslados, cuidadores y pérdida de productividad laboral.",
                            "Existen cuatro evaluaciones completas: minimización de costos (AMC, ante equivalencia clínica demostrada), costo-efectividad (ACE, unidades naturales como años de vida o eventos evitados), costo-utilidad (ACU, AVAC/QALY para comparar enfermedades distintas) y costo-beneficio (ACB, beneficios monetizados).",
                            "Clasifica costos en directos médicos, directos no médicos e indirectos. En horizontes mayores a un año aplica descuento anual (3–5 % en México) sobre costos y beneficios, acompañado de análisis de sensibilidad determinístico y probabilístico.",
                        ],
                    },
                    {
                        "titulo": "AVAC (QALY), AVAD (DALY), RCEI/ICER y plano de costo-efectividad",
                        "rotulos": [
                            "Utilidad y AVAC (QALY)",
                            "AVAD (DALY) poblacional",
                            "Fórmula y lectura de RCEI",
                            "Umbrales y costo oportunidad",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-farmacoeconomia-qaly",
                            "Balanza farmacoeconómica que pondera supervivencia y calidad de vida (QALY) frente al costo de recursos y sostenibilidad sistémica.",
                        ),
                        "puntos": [
                            "El AVAC (QALY) multiplica años vividos por un coeficiente de utilidad entre 0 (muerte) y 1 (salud perfecta), con estados peores que la muerte en valor negativo, obtenido con instrumentos validados como EQ-5D o intercambio temporal (time trade-off): vivir 4 años con utilidad de 0.75 equivale exactamente a generar 3.0 AVAC.",
                            "El AVAD (DALY) suma años perdidos por muerte prematura más años vividos con discapacidad. Mientras los AVAC se maximizan, los AVAD buscan evitarse al menor costo incremental posible.",
                            "RCEI (ICER) = (Costo_nuevo − Costo_estándar) / (Efectividad_nueva − Efectividad_estándar), usando siempre el estándar vigente como comparador. En el plano de costo-efectividad: el cuadrante sureste representa estrategia dominante (más efectiva y más barata: adoptar), el noroeste representa estrategia dominada (menos efectiva y más cara: rechazar) y el noreste exige contrastar contra la disponibilidad a pagar real del sistema.",
                            "La antigua regla OMS de 1–3× PIB per cápita ignora el costo de oportunidad local. En México se usa ~1× PIB per cápita como referencia prudente, siempre complementada con impacto presupuestario y valor social.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un fármaco oral nuevo cuesta $140,000 MXN/año y genera 1.65 AVAC totales en el horizonte analizado; el estándar cuesta $50,000 MXN/año y genera 1.25 AVAC. Calcula la RCEI/ICER y evalúa si la estrategia es dominante, dominada o requiere decisión frente a umbral de disponibilidad a pagar.",
                            "respuesta": "Costo incremental = $140,000 − $50,000 = $90,000 MXN. Efectividad incremental = 1.65 − 1.25 = 0.40 AVAC. RCEI = $90,000 / 0.40 = $225,000 MXN por AVAC ganado. Se ubica en el cuadrante noreste (más cara y más efectiva); debe contrastarse contra el umbral de disposición a pagar del sistema y su impacto presupuestario.",
                        },
                    },
                    {
                        "titulo": "Análisis de impacto presupuestario (AIP) e incertidumbre en modelos",
                        "rotulos": [
                            "Diferencia ACE vs. AIP",
                            "Horizonte fiscal 1–5 años",
                            "Análisis de sensibilidad",
                            "Curvas de aceptabilidad",
                        ],
                        "puntos": [
                            "Un error frecuente en comités hospitalarios es confundir costo-efectividad con asequibilidad financiera. Una terapia puede mostrar un RCEI perfectamente atractivo por paciente individual, pero volverse financieramente inviable si la enfermedad objetivo afecta a millones de personas —como diabetes, hipertensión o esteatohepatitis metabólica—. El Análisis de Impacto Presupuestario (AIP) responde a una pregunta gerencial distinta: ¿cuánto dinero real adicional necesitará el pagador cada año en flujo de efectivo si adopta esta tecnología?",
                            "Conforme a recomendaciones metodológicas internacionales de ISPOR, un AIP proyecta un horizonte corto de 1 a 5 años sin aplicar tasa de descuento, incorporando población elegible real, velocidad gradual de adopción o penetración de mercado, desplazamientos de tratamientos previos, costos de diagnóstico acompañante y posibles ahorros por hospitalizaciones evitadas en el corto plazo. Omitir costos colaterales —como biomarcadores moleculares o monitoreo frecuente— subestima gravemente la carga fiscal real sobre la institución.",
                            "Debido a que los modelos de decisión (árboles o modelos de Markov) descansan en supuestos inciertos —eficacia a largo plazo extrapolada, precios reales negociados, adherencia en vida real—, resulta obligatorio ejecutar análisis de sensibilidad. El análisis determinístico univariado (diagrama de tornado) identifica qué parámetro mueve más el RCEI; el análisis probabilístico (simulación de Monte Carlo) varía simultáneamente cientos de parámetros según sus distribuciones estadísticas para cuantificar la incertidumbre global.",
                            "Los resultados del análisis probabilístico suelen resumirse en una curva de aceptabilidad de costo-efectividad (CEAC), que muestra qué probabilidad tiene la nueva terapia de ser costo-efectiva para distintos niveles de disponibilidad a pagar. Si a un umbral realista del sistema público la probabilidad de costo-efectividad apenas alcanza 35 %, el comité debe negociar reducción de precio, implementar acuerdos de riesgo compartido basados en desempeño o restringir la cobertura al subgrupo con mayor beneficio clínico absoluto.",
                        ],
                    },
                    {
                        "titulo": "Guías de práctica clínica (GPC), metodología GRADE y priorización en México",
                        "rotulos": [
                            "CMGPC y CENETEC",
                            "Metodología GRADE",
                            "Compendio Nacional (CNIS)",
                            "Adopción e implementación",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-farmacoeconomia",
                            "Integración de evidencia GRADE, guías CENETEC y evaluación económica en la incorporación de insumos del CNIS en México.",
                        ),
                        "puntos": [
                            "En México, el Centro Nacional de Excelencia Tecnológica en Salud (CENETEC) coordina el Catálogo Maestro de Guías de Práctica Clínica (CMGPC), publicando para cada tema una Guía de Evidencias y Recomendaciones (GER) extensa y una Guía de Referencia Rápida (GRR). Estas guías estandarizan la práctica clínica entre IMSS, ISSSTE, Secretaría de Salud e instituciones afines, buscando disminuir la variabilidad injustificada y orientar compras racionales de medicamentos y pruebas diagnósticas basadas en evidencia.",
                            "Las guías contemporáneas utilizan el sistema GRADE (Grading of Recommendations, Assessment, Development and Evaluations) para distinguir certeza de la evidencia (alta, moderada, baja, muy baja) respecto de la fuerza de la recomendación (fuerte o condicional/débil). Crucialmente, GRADE incorpora de forma explícita balance riesgo-beneficio, valores y preferencias del paciente, factibilidad operativa y consumo de recursos económicos, evitando emitir recomendaciones fuertes para terapias marginales extraordinariamente caras sin evidencia robusta.",
                            "La inclusión formal de nuevos medicamentos, biológicos o dispositivos en el sector público mexicano pasa por el Compendio Nacional de Insumos para la Salud (CNIS), coordinado por el Consejo de Salubridad General (CSG). Los expedientes deben aportar evidencia comparativa de eficacia y seguridad frente al estándar existente, evaluación farmacoeconómica completa y análisis de impacto presupuestario, lo cual protege al erario frente a innovaciones con sobreprecio que no demuestran valor clínico agregado genuino (fármacos 'me-too').",
                            "Aun las mejores guías fracasan si permanecen guardadas en archivos PDF sin estrategias de implementación local. El internista R4 debe impulsar adaptación institucional realista (adapting guidelines), integración en órdenes electrónicas del expediente, auditoría con retroalimentación entre pares y vigilancia activa del apego terapéutico. Asimismo, una guía clínica orienta la mayoría de los casos pero no reemplaza el juicio médico individualizado ni constituye una camisa de fuerza ciega ante comorbilidades complejas.",
                        ],
                    },
                    {
                        "titulo": "Sostenibilidad financiera y retos estructurales del sistema de salud en México",
                        "rotulos": [
                            "Fragmentación institucional",
                            "Gasto de bolsillo elevado",
                            "Transición epidemiológica",
                            "Estrategias de eficiencia",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-farmacoeconomia-qaly",
                            "Equilibrio entre equidad financiera, cobertura de crónicos de alto impacto y uso racional de tecnologías innovadoras en salud.",
                        ),
                        "puntos": [
                            "El sistema de salud en México se caracteriza históricamente por segmentación y fragmentación entre seguridad social ligada al empleo formal (IMSS, ISSSTE, PEMEX, Sedena, Semar), esquemas públicos para población sin seguridad social (como IMSS-Bienestar y servicios estatales) y un sector privado financiado en gran medida directamente por hogares. Esta fragmentación duplica estructuras administrativas, dificulta la portabilidad clínica, limita economías de escala y produce desigualdades importantes en gasto per cápita y disponibilidad efectiva de tratamientos.",
                            "Uno de los indicadores más preocupantes de desprotección financiera en México es el alto gasto de bolsillo (out-of-pocket spending), que históricamente ronda cerca del 40–45 % del gasto total en salud, muy por encima del promedio de países de la OCDE (~18 %). Este gasto se concentra particularmente en medicamentos ambulatorios y consultas privadas cuando existen tiempos largos de espera o desabasto en instituciones públicas, pudiendo empujar a familias vulnerables hacia gastos catastróficos y abandono terapéutico.",
                            "La sostenibilidad financiera enfrenta una presión estructural simultánea: envejecimiento poblacional acelerado, epidemia de diabetes mellitus tipo 2, enfermedad renal crónica, hipertensión, obesidad y cáncer, junto con llegada continua de terapias biológicas, inmunoterapias y medicina de precisión de precio elevado. Como la mayoría del presupuesto público de salud mexicano se sitúa históricamente cerca de 2.8–3.2 % del PIB —inferior al mínimo referencial de 6 % sugerido por la OPS/OMS para avanzar hacia cobertura universal—, cada punto de eficiencia operativa cobra enorme relevancia social.",
                            "Fortalecer la sostenibilidad exige combinar medidas fiscales y clínicas: priorizar atención primaria preventiva y diagnóstico temprano para evitar complicaciones catastróficas, impulsar compras consolidadas transparentes, fomentar genéricos bioequivalentes y biosimilares aprobados por COFEPRIS, implementar pagos vinculados a valor/resultados (GRD, paquetes integrales) en lugar de solo pago por acto, y empoderar a los internistas para erradicar estudios y prescripciones de bajo valor mediante guías actualizadas y auditoría PROA.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un biológico innovador para una enfermedad crónica frecuente cuesta $120,000 MXN anuales por paciente, es costo-efectivo ($210,000 MXN/AVAC), pero existen 80,000 pacientes elegibles en tu institución pública (si se cubre 50 % el primer año). Calcula el AIP bruto del primer año y propón dos medidas de mitigación fiscal.",
                            "respuesta": "Población cubierta año 1 = 40,000 pacientes. AIP bruto = 40,000 × $120,000 = $4,800 millones de MXN anuales (antes de restar terapia desplazada o ahorros). Mitigación: restringir criterios de inicio a subgrupos de mayor severidad/fallo previo y negociar descuento por volumen, biosimilares futuros o acuerdo de riesgo compartido basado en respuesta.",
                        },
                    },
                    {
                        "titulo": "Ética de la asignación de recursos, equidad y evaluación crítica de la industria",
                        "rotulos": [
                            "Justicia distributiva",
                            "Acuerdos de riesgo compartido",
                            "Sesgos en estudios económicos",
                            "Desprescripción y biosimilares",
                        ],
                        "puntos": [
                            "Cuando los recursos públicos son limitados, aplicar principios de justicia distributiva requiere criterios transparentes, consistentes y auditables —marco de 'rendición de cuentas para la razonabilidad' (accountability for reasonableness)— en vez de favoritismos, presión mediática o decisiones opacas caso por caso. Los médicos participamos en equilibrar la defensa leal de nuestro paciente individual (beneficencia) con la responsabilidad fiduciaria de no dilapidar el presupuesto colectivo que sostiene la atención de toda la comunidad.",
                            "Frente a innovaciones promisorias con alta incertidumbre clínica o precios elevados, los sistemas avanzados emplean acuerdos de entrada gestionada (managed entry agreements) o riesgo compartido: descuentos confidenciales escalonados por volumen, topes presupuestarios por paciente o pago por desempeño (el pagador solo cubre el tratamiento en pacientes que alcanzan remisión o respuesta objetiva). Estas herramientas trasladan parte del riesgo financiero desde el hospital o erario público hacia el fabricante.",
                            "Al leer estudios farmacoeconómicos patrocinados por la industria farmacéutica, el internista R4 debe aplicar escrutinio crítico riguroso. Los sesgos más comunes incluyen elegir un comparador obsoleto o subóptimo para inflar artificialmente la efectividad incremental, utilizar horizontes temporales excesivamente largos extrapolando curvas de supervivencia inmaduras, omitir costos de efectos adversos graves y seleccionar tasas de descuento o utilidades que favorecen sistemáticamente el fármaco del patrocinador.",
                            "En la práctica diaria de Medicina Interna, dos decisiones cotidianas generan ahorros masivos sin sacrificar eficacia clínica: la prescripción racional de medicamentos genéricos bioequivalentes y biosimilares respaldados por evidencia regulatoria robusta, y la desprescripción estructurada de fármacos duplicados o sin indicación vigente en adultos mayores multimórbidos. Con ello se libera margen económico real para financiar verdaderas innovaciones transformadoras en los pacientes que más se benefician de ellas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Tipos de evaluación farmacoeconómica y sus medidas de resultado",
                    "columnas": ["Tipo de análisis", "Unidad de beneficio", "Uso óptimo en Medicina Interna"],
                    "filas": [
                        ["Minimización de costos (AMC)", "Eficacia/seguridad equivalentes", "Elegir entre genérico bioequivalente, biosimilar o fármaco de igual desempeño"],
                        ["Costo-efectividad (ACE)", "Unidades naturales (AVG, eventos evitados)", "Comparar tratamientos dentro de una misma patología (ej. IC o EVC)"],
                        ["Costo-utilidad (ACU)", "AVAC (QALY) o AVAD evitados", "Asignar presupuesto entre distintas enfermedades y especialidades"],
                        ["Costo-beneficio (ACB)", "Unidades monetarias ($)", "Evaluar programas poblacionales amplios o inversión en prevención"],
                        ["Impacto presupuestario (AIP)", "Flujo fiscal neto anual (1–5 años)", "Determinar viabilidad financiera real de adopción en el pagador"],
                    ],
                },
                "banderas_rojas": [
                    "Confundir un análisis de minimización de costos con un tratamiento de inferior eficacia clínica demostrada solo porque resulta más barato.",
                    "Aprobar la compra masiva de una terapia únicamente por tener un RCEI favorable sin calcular el análisis de impacto presupuestario (AIP).",
                    "Aceptar sin lectura crítica estudios farmacoeconómicos patrocinados que comparan contra un placebo o tratamiento estándar obsoleto.",
                    "Tratar las recomendaciones de las Guías de Práctica Clínica como mandato rígido ignorando el contexto individual o la certeza GRADE.",
                ],
                "perlas": [
                    "Costo de oportunidad significa que cada gasto ineficiente hoy priva de salud real a otros pacientes dentro del mismo presupuesto.",
                    "Una terapia en el cuadrante sureste del plano costo-efectividad es dominante (más efectiva y más barata) y debe adoptarse de inmediato.",
                    "La costo-efectividad mide valor relativo; el impacto presupuestario (AIP) responde si el sistema puede pagarlo en los próximos 1 a 5 años.",
                    "En México, el gasto de bolsillo cercano a 40–45 % representa uno de los mayores retos de equidad y protección financiera sanitaria.",
                    "El CNIS y el CMGPC de CENETEC vinculan evidencia científica GRADE con sostenibilidad presupuestaria en el sector público.",
                    "Un fármaco biosimilar aprobado con equivalencia demostrada ofrece una de las palancas éticas más potentes para ampliar cobertura.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al tercer tema del Bloque 4: economía de la salud y farmacoeconomía. Hoy aprenderás a evaluar con rigor cuantitativo si una terapia innovadora realmente entrega valor clínico y cómo sostener financieramente nuestro sistema de salud.",
                "puentes": [
                    "Partamos del costo de oportunidad, las perspectivas de análisis y los cuatro grandes tipos de evaluación económica completa.",
                    "Ahora cuantifiquemos valor mediante AVAC, AVAD, la fórmula del RCEI/ICER y la lectura del plano de costo-efectividad.",
                    "Diferenciemos enseguida costo-efectividad de viabilidad fiscal a través del análisis de impacto presupuestario y el análisis de sensibilidad.",
                    "Conectemos esta evidencia con las guías de práctica clínica de CENETEC, la metodología GRADE y el Compendio Nacional de Insumos en México.",
                    "Analicemos la fragmentación estructural, el gasto de bolsillo y los retos de sostenibilidad financiera del sistema de salud mexicano.",
                    "Concluiremos integrando justicia distributiva, acuerdos de riesgo compartido y lectura crítica de estudios farmacoeconómicos de la industria.",
                ],
                "cierre": "La buena economía de la salud no compite con el juramento médico: lo protege al garantizar que cada peso disponible produzca la mayor cantidad posible de vida digna, equitativa y basada en evidencia.",
            },
            "tarjetas": [
                card("¿Qué es el 'costo de oportunidad' en economía de la salud?", "El valor del mejor beneficio en salud alternativo al que se renuncia cuando los recursos finitos se destinan a una intervención específica."),
                card("¿Cuándo es metodológicamente válido aplicar un análisis de minimización de costos (AMC)?", "Únicamente cuando existe evidencia robusta de equivalencia clínica en eficacia y seguridad entre las opciones comparadas (ej. biosimilares o genéricos)."),
                card("¿Qué diferencia la perspectiva del pagador institucional frente a la perspectiva social?", "El pagador solo incluye costos médicos directos a su cargo; la perspectiva social agrega gasto de bolsillo, traslados, cuidadores y pérdida de productividad."),
                card("¿Cómo se calcula un Año de Vida Ajustado por Calidad (AVAC/QALY)?", "Multiplicando los años de vida ganados por un ponderador de utilidad entre 0 (muerte) y 1 (salud perfecta), reflejando cantidad y calidad de vida."),
                card("¿Qué diferencia al AVAD (DALY) del AVAC (QALY)?", "El AVAC mide salud ganada que se busca maximizar; el AVAD mide carga de enfermedad perdida (muerte prematura + discapacidad) que se busca minimizar."),
                card("En el plano de costo-efectividad, ¿qué significa una intervención en el cuadrante sureste y otra en el noroeste?", "Sureste: dominante (más efectiva y menos costosa, adoptar). Noroeste: dominada (menos efectiva y más costosa, rechazar)."),
                card("¿Cuál es la fórmula de la Razón Costo-Efectividad Incremental (RCEI/ICER)?", "RCEI = (Costo_intervención − Costo_comparador) / (Efectividad_intervención − Efectividad_comparador), usando el estándar vigente como comparador."),
                card("¿Qué pregunta responde el Análisis de Impacto Presupuestario (AIP) que no responde el RCEI?", "Si el pagador dispone del flujo de efectivo real para financiar la adopción gradual de la tecnología en toda la población elegible durante 1–5 años."),
                card("En la metodología GRADE de las GPC, ¿qué dos dimensiones se califican por separado?", "La certeza o calidad de la evidencia (alta, moderada, baja, muy baja) y la fuerza de la recomendación (fuerte o condicional/débil)."),
                card("¿Qué función cumplen CENETEC/CMGPC y el CNIS en el sistema de salud mexicano?", "CENETEC coordina el Catálogo Maestro de Guías de Práctica Clínica (GER y GRR); el CNIS prioriza qué insumos y medicamentos se adquieren con recursos públicos."),
                card("¿Cuál es el orden de magnitud aproximado del gasto de bolsillo en México frente al promedio de la OCDE?", "En México ronda cerca de 40–45 % del gasto total en salud, más del doble del promedio de la OCDE (~18 %), impulsando riesgo catastrófico familiar."),
                card("¿En qué consiste un acuerdo de riesgo compartido basado en desempeño?", "Un contrato donde el pago al fabricante se condiciona a resultados clínicos reales alcanzados en los pacientes, protegiendo al pagador ante incertidumbre."),
            ],
            "preguntas": [
                preg(
                    "Dos fármacos para la misma enfermedad crónica demostraron en ensayos aleatorizados de equivalencia idéntica eficacia clínica e idéntico perfil de seguridad. ¿Qué evaluación económica completa resulta más apropiada para seleccionar uno?",
                    [
                        "Análisis costo-beneficio monetizando años de vida",
                        "Análisis de minimización de costos (AMC) comparando costos totales de adquisición, monitoreo y administración",
                        "Análisis costo-utilidad con simulación probabilística de 30 años",
                        "Análisis de impacto presupuestario sin incluir precios unitarios",
                    ],
                    1,
                    "Cuando las alternativas son clínicamente equivalentes, comparar exclusivamente los costos totales mediante AMC es el método directo y válido.",
                ),
                preg(
                    "Una terapia cardiológica nueva cuesta $260,000 MXN en el horizonte analizado y produce 2.20 AVAC; el estándar actual cuesta $140,000 MXN y produce 1.70 AVAC. ¿Cuál es el RCEI/ICER exacto?",
                    [
                        "$120,000 MXN por AVAC ganado",
                        "$240,000 MXN por AVAC ganado",
                        "$60,000 MXN por AVAC ganado",
                        "$400,000 MXN por AVAC ganado",
                    ],
                    1,
                    "RCEI = (260,000 − 140,000) / (2.20 − 1.70) = 120,000 / 0.50 = $240,000 MXN por AVAC ganado.",
                ),
                preg(
                    "Un fármaco oral nuevo muestra menor costo total por paciente (-$18,000 MXN) y además mayor supervivencia ajustada (+0.35 AVAC) frente al estándar vigente. ¿Dónde se ubica en el plano costo-efectividad?",
                    [
                        "Cuadrante noroeste (estrategia dominada)",
                        "Cuadrante sureste (estrategia dominante; debe adoptarse)",
                        "Cuadrante suroeste (menos efectiva y más barata)",
                        "Estrategia indeterminada que debe descartarse por defecto",
                    ],
                    1,
                    "Más efectiva y más barata corresponde al cuadrante sureste: estrategia dominante con adopción recomendada.",
                ),
                preg(
                    "Un medicamento metabólico resulta costo-efectivo ($185,000 MXN/AVAC), pero se estima que 120,000 derechohabientes cumplen criterios de indicación en los próximos 2 años. ¿Qué análisis adicional es indispensable antes de incluirlo de forma universal?",
                    [
                        "Únicamente un análisis de sensibilidad univariado sin evaluar volumen",
                        "Análisis de impacto presupuestario (AIP) a 1–5 años estimando población elegible, velocidad de adopción y costos netos anuales",
                        "Reemplazar el ensayo clínico por una encuesta de opinión local",
                        "Aplicar una tasa de descuento de 15 % exclusivamente a los ingresos del hospital",
                    ],
                    1,
                    "Una intervención costo-efectiva con gran población elegible puede quebrar el flujo presupuestario anual; el AIP mide su asequibilidad real.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos representa un sesgo metodológico mayor al revisar un estudio farmacoeconómico patrocinado por el fabricante?",
                    [
                        "Utilizar un horizonte temporal suficiente para captar eventos crónicos",
                        "Seleccionar como comparador un tratamiento obsoleto o dosis subóptima que exagera artificialmente la ventaja del nuevo fármaco",
                        "Presentar un diagrama de tornado y una curva de aceptabilidad CEAC",
                        "Declarar explícitamente la perspectiva económica y la tasa de descuento",
                    ],
                    1,
                    "Comparar contra una alternativa subóptima infla artificialmente el denominador de efectividad incremental y distorsiona el RCEI.",
                ),
                preg(
                    "En el sistema GRADE utilizado en guías de práctica clínica, ¿por qué puede existir una recomendación CONDICIONAL incluso cuando la certeza de la evidencia sobre eficacia es moderada o alta?",
                    [
                        "Porque GRADE prohíbe emitir recomendaciones fuertes sobre medicamentos",
                        "Porque los costos muy elevados, el balance estrecho riesgo-beneficio o las preferencias heterogéneas de los pacientes impiden una conducta única universal",
                        "Porque las guías siempre se basan exclusivamente en opinión de expertos",
                        "Porque los beneficios solo se miden en unidades monetarias",
                    ],
                    1,
                    "GRADE pondera además de certeza científica: costos/recursos, factibilidad, equidad y preferencias del paciente.",
                ),
                preg(
                    "¿Qué característica financiera del sistema de salud mexicano incrementa con mayor fuerza el riesgo de gasto catastrófico y abandono terapéutico en familias con enfermedades crónicas?",
                    [
                        "El uso generalizado de genéricos bioequivalentes aprobados",
                        "La elevada proporción de gasto de bolsillo (~40–45 % del gasto total en salud) y la fragmentación entre subsistemas",
                        "La publicación gratuita del Catálogo Maestro de Guías de Práctica Clínica",
                        "La aplicación de programas hospitalarios PROA",
                    ],
                    1,
                    "Un gasto de bolsillo cercano a 40–45 % traslada el riesgo financiero directamente a los hogares, duplicando la vulnerabilidad ante enfermedades crónicas.",
                ),
                preg(
                    "¿Cuál es la diferencia práctica fundamental entre el uso de tasa de descuento en un ACE/ACU frente a un Análisis de Impacto Presupuestario (AIP)?",
                    [
                        "El ACE/ACU descuenta costos y beneficios mayores a 1 año (usualmente 3–5 %); el AIP no descuenta porque refleja flujo fiscal real anual",
                        "El AIP siempre aplica 10 % de descuento y el ACE nunca descuenta",
                        "Ambos prohíben descontar costos en cualquier horizonte temporal",
                        "Solo se descuentan las muertes y nunca los costos monetarios",
                    ],
                    0,
                    "Las guías ISPOR y nacionales establecen descuento en evaluaciones económicas a largo plazo, mientras que el AIP reporta presupuestos anuales nominales sin descuento.",
                ),
            ],
            "caso": {
                "titulo": "Comité de Farmacia: evaluación de nuevo anticuerpo monoclonal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Integras el Comité de Farmacia y Terapéutica de un hospital público. El representante propone incluir un nuevo anticuerpo monoclonal para asma eosinofílica grave argumentando que 'reduce exacerbaciones 25 %' y cuesta $480,000 MXN/año por paciente. Te entrega un folleto que solo muestra eficacia relativa frente a placebo. ¿Qué solicitas primero?",
                        "opciones": [
                            {"t": "Aprobarlo de inmediato porque el 25 % relativo suena clínicamente atractivo", "ok": False, "ir": "n1", "fb": "Deficiente: faltan comparador activo estándar, reducción absoluta, costo incremental y evaluación económica independiente."},
                            {"t": "Exigir comparación frente al estándar biológico vigente, cálculo de RCEI/ICER con análisis de sensibilidad y un Análisis de Impacto Presupuestario independiente", "ok": True, "ir": "n2", "fb": "Correcto: aseguras rigor metodológico frente a marketing y proteges el costo de oportunidad institucional."},
                            {"t": "Rechazar cualquier biológico permanentemente sin revisar evidencia científica ni subgrupos", "ok": False, "ir": "n1", "fb": "Igual de inadecuado: algunos subgrupos graves pueden obtener alto valor clínico y ahorrar hospitalizaciones."},
                        ],
                    },
                    "n2": {
                        "texto": "La evaluación independiente muestra RCEI de $340,000 MXN/AVAC en la población total, pero de $135,000 MXN/AVAC en el subgrupo refractario con >=3 exacerbaciones graves anuales y eosinófilos elevados; además, el impacto presupuestario total excedería el presupuesto anual del servicio. ¿Cuál es la recomendación óptima al comité?",
                        "opciones": [
                            {"t": "Aprobar uso libre irrestricto para todos los pacientes con asma leve y moderada", "ok": False, "ir": "n2", "fb": "Generaría gasto insostenible en población de muy bajo beneficio absoluto (alto costo de oportunidad)."},
                            {"t": "Aprobar cobertura focalizada al subgrupo de mayor beneficio clínico con criterios estrictos de inicio/suspensión, y negociar precio o acuerdo de riesgo compartido", "ok": True, "ir": "n3", "fb": "Excelente decisión de valor: maximiza AVAC ganados y protege solvencia presupuestaria."},
                            {"t": "Elegir arbitrariamente por orden de llegada sin criterios clínicos hasta agotar el fondo", "ok": False, "ir": "n2", "fb": "Contrario a la justicia distributiva y a la transparencia ética."},
                        ],
                    },
                    "n3": {
                        "texto": "A los 12 meses aparece un biosimilar equivalente del anticuerpo previo con 38 % menor precio y bioequivalencia regulatoria avalada por COFEPRIS. ¿Qué evaluación respalda sustituir nuevas adquisiciones y qué haces con el ahorro generado?",
                        "opciones": [
                            {"t": "Aplicar minimización de costos (AMC) para incorporar el biosimilar y reinvertir el margen en ampliar cobertura a pacientes elegibles sin tratamiento", "ok": True, "ir": "fin", "fb": "Impecable: AMC justifica eficiencia pura y amplía equidad real dentro del mismo presupuesto."},
                            {"t": "Negarse a evaluar biosimilares bajo el supuesto de que 'más caro siempre es mejor'", "ok": False, "ir": "n3", "fb": "Prejuicio sin sustento científico que perpetúa costos excesivos e inequidad."},
                            {"t": "Solicitar un ensayo de mortalidad a 15 años antes de ahorrar en compras de un biosimilar ya autorizado", "ok": False, "ir": "n3", "fb": "Desproporcionado frente a los estándares regulatorios de comparabilidad biosimilar."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con solidez farmacoeconómica. Protegiste el presupuesto mediante evaluación comparativa, criterios de subgrupo, acuerdos de riesgo compartido y adopción ética de biosimilares.",
                    },
                },
            },
            "guias": [
                {"nombre": "CENETEC — Catálogo Maestro de Guías de Práctica Clínica (CMGPC)", "anio": 2024, "url": "https://www.gob.mx/salud/acciones-y-programas/guias-de-practica-clinica"},
                {"nombre": "NICE — Health Technology Evaluations and Appraisal Methods", "anio": 2024, "url": "https://www.nice.org.uk/about/what-we-do/our-programmes/nice-guidance/nice-technology-appraisal-guidance"},
                {"nombre": "ISPOR — Good Practices for Outcomes Research & Budget Impact", "anio": 2024, "url": "https://www.ispor.org/"},
                {"nombre": "OECD — Health Financing and Out-of-Pocket Spending Data", "anio": 2023, "url": "https://www.oecd.org/en/topics/health.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b4-acreditacion-normativa-sanitaria",
            "numero": 4,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Acreditación hospitalaria y normativa sanitaria",
            "subtitulo": "Certificación del Consejo de Salubridad General, metas internacionales de seguridad del paciente y normas oficiales mexicanas",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Pilar de certificación CSG/MUEC, 8 AESP actualizadas 2023, 6 MISP y normas oficiales mexicanas clave",
            "preguntaInicial": "Tu hospital se prepara para evaluación del Modelo Único de Evaluación de la Calidad (MUEC) del Consejo de Salubridad General y una auditoría de COFEPRIS en 60 días: ¿cómo alineas tus procesos reales de Medicina Interna con las 8 AESP actualizadas, las MISP y las NOM críticas sin caer en 'simulación documental'?",
            "resumen": {
                "intro": "La acreditación y la certificación hospitalaria no constituyen simples adornos administrativos para enmarcar en la recepción, sino garantías públicas de que un establecimiento dispone de estructura segura, procesos estandarizados y gobernanza clínica auditable. En México, la convergencia entre el Consejo de Salubridad General (CSG), el Modelo Único de Evaluación de la Calidad (MUEC), las Acciones Esenciales para la Seguridad del Paciente (AESP actualizadas en 2023) y las Normas Oficiales Mexicanas (NOM) define el marco obligatorio que todo internista R4 debe dominar para dirigir servicios confiables y legalmente blindados.",
                "secciones": [
                    {
                        "titulo": "Consejo de Salubridad General, acreditación y Modelo Único de Evaluación (MUEC)",
                        "rotulos": [
                            "Autoridad constitucional CSG",
                            "Acreditación vs. certificación",
                            "MUEC y catálogo CUNCEEC",
                            "Metodología de trazadores",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-acreditacion-csg",
                            "Estructura regulatoria de México integrando CSG/MUEC, 8 AESP 2023, NOM clínicas y vigilancia de COFEPRIS.",
                        ),
                        "puntos": [
                            "El Consejo de Salubridad General (CSG) es órgano constitucional dependiente de la Presidencia que emite disposiciones obligatorias de salubridad general —incluido el CNIS y la política nacional de certificación—, en coordinación con DGCES y autoridades estatales.",
                            "Antes coexistían acreditación (obligatoria para fondos públicos de población sin seguridad social) y certificación (voluntaria de alta calidad tipo Joint Commission), duplicando evaluaciones y carga documental en hospitales.",
                            "El Modelo Único de Evaluación de la Calidad (MUEC), impulsado conjuntamente por el CSG y la DGCES, armoniza ambos esquemas mediante el Catálogo Único Nacional de Criterios y Estándares (CUNCEEC), evaluando estructura, procesos centrados en el paciente, gobernanza organizacional y resultados clínicos de manera continua y progresiva en unidades públicas y privadas.",
                            "La evaluación emplea metodología de trazadores (patient tracer y system tracer): sigue el recorrido real de pacientes desde urgencias hasta piso, farmacia, imagenología y egreso, entrevistando directamente al personal operativo y auditando expedientes vigentes para comprobar que la seguridad exista verdaderamente en la práctica cotidiana y no solo en carpetas archivadas.",
                        ],
                    },
                    {
                        "titulo": "Metas Internacionales (MISP) y las 8 Acciones Esenciales (AESP, DOF 2023)",
                        "rotulos": [
                            "Las 6 metas MISP (JCI)",
                            "AESP 1–4: identidad a procesos",
                            "AESP 5–6: IAAS y caídas",
                            "AESP 7–8: reporte y cultura",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-acreditacion-csg-modelos",
                            "Certificación institucional CSG/MUEC respaldando la continuidad de seguridad desde hospitalización hasta consulta ambulatoria.",
                        ),
                        "puntos": [
                            "Las seis Metas Internacionales de Seguridad del Paciente (MISP/IPSG) de Joint Commission International resumen intervenciones universales de máximo impacto preventivo: 1) identificar correctamente al paciente; 2) mejorar la comunicación efectiva; 3) mejorar la seguridad de los medicamentos de alto riesgo; 4) garantizar cirugía/procedimientos correctos en lugar, procedimiento y paciente correctos; 5) reducir el riesgo de infecciones asociadas a la atención sanitaria (IAAS); y 6) reducir el riesgo de daño por caídas.",
                            "En México, el acuerdo obligatorio del CSG publicado originalmente en 2017 y actualizado en el Diario Oficial de la Federación en junio de 2023 elevó estos estándares a ocho Acciones Esenciales para la Seguridad del Paciente (AESP), reforzando además la corresponsabilidad de pacientes y familias. Las primeras cuatro abarcan: identificación correcta con mínimo dos datos (nombre completo y fecha de nacimiento, nunca número de cama); comunicación efectiva (orden verbal/telefónica con escuchar-escribir-leer-confirmar y entrega estructurada); seguridad en el proceso de medicación (doble verificación en fármacos de alto riesgo, electrolitos concentrados y quimioterapia); y seguridad en procedimientos invasivos (tiempo fuera).",
                            "Las acciones quinta y sexta se enfocan en riesgos hospitalarios prevalentes en Medicina Interna. La AESP 5 promueve programas integrales de prevención de IAAS basados en los cinco momentos de higiene de manos de la OMS, vigilancia microbiológica y paquetes preventivos para catéter venoso central, sonda urinaria y ventilación mecánica. La AESP 6 exige evaluar dinámicamente el riesgo de caídas (por ejemplo, escalas de Morse o Downton) en cada ingreso, traslado o cambio de medicación sedante, implementando barandales, timbre accesible y vigilancia diferenciada.",
                            "La actualización 2023 consolida las acciones séptima y octava como motor sistémico de aprendizaje continuo. La AESP 7 obliga al registro y análisis confidencial de cuasifallas, eventos adversos y eventos centinela para detectar patrones y prevenir recurrencia. La AESP 8 incorpora explícitamente la medición y mejora periódica de la Cultura de Seguridad del Paciente mediante encuestas validadas anónimas (como HSOPS de AHRQ), evaluando dimensiones como trabajo en equipo, apertura de comunicación y respuesta no punitiva ante el error.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un trazador de MUEC en piso de Medicina Interna, el evaluador pregunta a un interno cómo valida una orden telefónica urgente de potasio IV y observa que el médico identifica a los pacientes diciendo 'el señor de la cama 4'. ¿Qué dos AESP se incumplen y cuál es el procedimiento correcto?",
                            "respuesta": "Se incumplen AESP 1 (identificación correcta) y AESP 2 (comunicación efectiva), además de riesgo en AESP 3 (electrolitos de alto riesgo). Correcto: usar mínimo 2 identificadores (nombre completo y fecha de nacimiento) y aplicar protocolo escuchar-escribir-leer-confirmar con doble verificación independiente antes de preparar/administrar.",
                        },
                    },
                    {
                        "titulo": "Normas Oficiales Mexicanas (NOM) esenciales para la práctica del internista",
                        "rotulos": [
                            "NOM-004 y NOM-024 (ECE)",
                            "NOM-016 (infraestructura)",
                            "NOM-045 (IAAS) y NOM-087",
                            "NOM-220 y NOM-240",
                        ],
                        "puntos": [
                            "El expediente clínico se rige por la NOM-004-SSA3-2012 (notas cronológicas firmadas con nombre y cédula, cartas de consentimiento informado con dos testigos, conservación mínima de 5 años, prohibición de tachaduras o abreviaturas ambiguas) y la NOM-024-SSA3-2012 para interoperabilidad, catálogos estandarizados e integridad de los sistemas de expediente clínico electrónico (SIRES).",
                            "La NOM-016-SSA3-2012 fija infraestructura mínima, aislamientos, gases medicinales y equipamiento en hospitales y consultorios de especialidad; incumplirla bloquea licencias o avisos de funcionamiento.",
                            "La NOM-045-SSA2-2005 regula históricamente vigilancia y control de infecciones nosocomiales (evolucionando hacia IAAS y CODECIN), mientras la NOM-087-SEMARNAT-SSA1-2002 regula RPBI (punzocortantes rígidos hasta máximo 80 %).",
                            "COFEPRIS vigila el cumplimiento obligatorio de la NOM-220-SSA1-2016 (modificada en 2020) sobre instalación y operación de farmacovigilancia (notificación oportuna de reacciones adversas RAM, sospechas SRAM y eventos posvacunales ESAVI) y de la NOM-240-SSA1-2012 sobre tecnovigilancia de incidentes adversos atribuibles a dispositivos médicos, bombas de infusión o monitores defectuosos.",
                        ],
                    },
                    {
                        "titulo": "Comités hospitalarios obligatorios y gobernanza clínica intersectorial",
                        "rotulos": [
                            "COCASEP y calidad",
                            "CODECIN y vigilancia IAAS",
                            "Farmacia y morbimortalidad",
                            "Bioética y trasplantes",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-acreditacion-csg",
                            "Articulación de comités hospitalarios obligatorios para traducir normas oficiales y estándares MUEC en mejora clínica real.",
                        ),
                        "puntos": [
                            "El Comité de Calidad y Seguridad del Paciente (COCASEP) lidera la gobernanza transversal de calidad en el hospital: analiza indicadores de las 8 AESP, coordina la ejecución de encuestas de cultura de seguridad, revisa eventos centinela con sus planes ACR y supervisa los avances hacia acreditación o certificación. Para ser funcional y no meramente ceremonial, requiere sesiones periódicas con quórum directivo, minutas trazables y seguimiento estricto del cierre de acuerdos.",
                            "El Comité para la Detección y Control de las Infecciones Nosocomiales o Asociadas a la Atención de la Salud (CODECIN) integra infectología, epidemiología hospitalaria, enfermería, microbiología, dirección médica y farmacia. Supervisa tasas estandarizadas por 1,000 días-dispositivo (bacteriemia asociada a catéter venoso central, neumonía asociada a ventilación, infección urinaria asociada a sonda), brotes intrahospitalarios, apego a higiene de manos y cumplimiento del programa PROA de optimización antimicrobiana.",
                            "El Comité de Farmacia y Terapéutica aprueba el cuadro básico o lista institucional de medicamentos, vigila almacenamiento y caducidades, evalúa solicitudes de fármacos fuera de cuadro bajo criterios farmacoeconómicos y coordina con la Unidad de Farmacovigilancia el reporte de reacciones adversas. Paralelamente, el Comité de Mortalidad y Morbilidad analiza de forma educativa y no punitiva defunciones evitables, ingresos no planeados a terapia intensiva y discrepancias clinicopatológicas relevantes.",
                            "El Comité Hospitalario de Bioética (obligatorio en establecimientos públicos, sociales y privados que realicen internamiento o atención compleja) orienta dilemas éticos como adecuación del esfuerzo terapéutico, voluntad anticipada, rechazo informado de tratamiento y objeción de conciencia. En hospitales que realizan procuración de órganos, el Comité Interno de Coordinación para la Donación opera bajo supervisión estricta del CENATRA. El internista R4 debe saber activar y documentar la intervención oportuna de cada comité.",
                        ],
                    },
                    {
                        "titulo": "Auditoría interna, preparación para certificación y rol de COFEPRIS",
                        "rotulos": [
                            "Autoevaluación sin simulación",
                            "Vigilancia COFEPRIS",
                            "Derechos del paciente y privacidad",
                            "Acciones correctivas (CAPA)",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-acreditacion-csg-modelos",
                            "Integración de auditorías trazadoras y cumplimiento normativo entre áreas críticas, hospitalización y consulta externa.",
                        ),
                        "puntos": [
                            "Una práctica dañina pero extendida en ciertos hospitales es el 'maquillaje de certificación': entrenar discursos memorizados semanas antes de la visita externa y volver a las prácticas inseguras al día siguiente. La verdadera preparación inicia con autoevaluaciones trimestrales honestas utilizando el CUNCEEC, verificando trazabilidad viva en piso (expedientes reales, carros rojos sellados y revisados, temperatura de refrigeradores de biológicos y doble verificación de electrolitos concentrados en el turno nocturno).",
                            "Mientras el CSG evalúa calidad y seguridad organizacional, la Comisión Federal para la Protección contra Riesgos Sanitarios (COFEPRIS) ejerce autoridad regulatoria de inspección, sanción y control sanitario. Verifica licencias sanitarias, avisos de funcionamiento, cédulas y diplomas de especialidad vigentes, recetas con requisitos legales para medicamentos controlados (fracciones I, II y III), trazabilidad de cadena fría de vacunas, manejo de RPBI y operación de farmacia hospitalaria y laboratorio.",
                            "El cumplimiento normativo también protege la privacidad e integridad de los datos de salud bajo la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) en el sector privado y leyes equivalentes de transparencia en el sector público. Fotografiar pacientes o placas con datos identificables para compartir en redes sociales o aplicaciones de mensajería no cifradas vulnera simultáneamente secreto profesional, normativa de protección de datos y derechos humanos del paciente.",
                            "Cada desviación detectada en una auditoría interna o externa se gestiona mediante planes de Acciones Correctivas y Preventivas (CAPA): contener inmediatamente el riesgo agudo, identificar la causa raíz documental u operativa, asignar responsable y fecha compromiso, y verificar evidencia de eficacia sostenida meses después. Los dictámenes de no conformidad recurrentes sin cierre real comprometen la licencia sanitaria, la certificación y, sobre todo, la confianza pública depositada en la institución.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una autoauditoría previa a visita COFEPRIS/CSG detectas tres hallazgos en Medicina Interna: (1) contenedor rígido de punzocortantes RPBI al 95 % de llenado, (2) refrigerador de insulina sin bitácora de temperatura desde hace 4 días y (3) nota de evolución de residente sin firma ni cédula de adscrito supervisor. ¿Qué norma incumple cada uno?",
                            "respuesta": "(1) NOM-087-SEMARNAT-SSA1-2002 (RPBI debe sellarse y sustituirse al llegar al 80 %); (2) AESP 3 y regulación sanitaria COFEPRIS de red fría/almacenamiento seguro de medicamentos; (3) NOM-004-SSA3-2012 (toda nota del expediente exige fecha, hora, nombre, cédula y firma del médico responsable).",
                        },
                    },
                    {
                        "titulo": "Sostenibilidad regulatoria y liderazgo del internista en acreditación continua",
                        "rotulos": [
                            "Resiliencia diaria",
                            "Cultura de expediente íntegro",
                            "Integración del residente",
                            "Certificación como valor real",
                        ],
                        "puntos": [
                            "Lograr una certificación CSG o un dictamen MUEC favorable no es el punto de llegada, sino la línea base de un ciclo permanente de mejora continua. Como el dictamen tiene vigencia temporal limitada (usualmente 3 años sujeto a seguimiento), los hospitales líderes incorporan los estándares en la operación ordinaria diaria mediante tableros de adherencia mensuales, listas de verificación digitales y rondas ejecutivas de seguridad donde los jefes escuchan barreras reales del piso.",
                            "Los internistas desempeñamos un papel desproporcionadamente influyente en la evaluación de calidad porque coordinamos los casos más complejos del hospital —multimórbidos, ancianos polimedicados, interconsultas transversales y transiciones entre UCI, piso y domicilio—. La calidad de nuestras notas de ingreso, conciliaciones medicamentosas al traslado y resúmenes de egreso impacta directamente el puntaje de la mayoría de los estándares centrados en el paciente del catálogo CUNCEEC.",
                            "Incorporar desde el primer día a los residentes e internos en el cumplimiento real de las AESP y las NOM —enseñando en el pase de visita cómo hacer una conciliación precisa, cuándo activar un tiempo fuera en procedimientos de piso y cómo documentar consentimientos válidos— evita que perciban la normativa como un trámite molesto. La educación médica en seguridad y regulación transforma futuros especialistas en embajadores permanentes de la alta confiabilidad sanitaria.",
                            "Desde la perspectiva estratégica, la certificación hospitalaria genera valor tangible más allá de la reputación: reduce primas de seguros de responsabilidad civil y eventos adversos costosos, facilita convenios con aseguradoras privadas o financiamientos públicos, atrae talento médico y enfermería de alta calidad y —lo más relevante— ofrece a pacientes y familias evidencia verificable e independiente de que su seguridad guía cada decisión clínica de la institución.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Mapa normativo rápido para jefatura de Medicina Interna en México",
                    "columnas": ["Norma / Estándar", "Ámbito principal obligatorio", "Verificación típica en piso / trazador"],
                    "filas": [
                        ["MUEC / CUNCEEC (CSG)", "Acreditación y certificación unificada", "Trazador real de paciente desde urgencias hasta egreso"],
                        ["8 AESP (DOF jun 2023)", "Seguridad transversal obligatoria SNS", "2 identificadores, comunicación, medicación, tiempo fuera, IAAS, caídas, reporte y cultura"],
                        ["NOM-004-SSA3-2012", "Expediente clínico y consentimientos", "Notas firmadas/cédula, conservación >=5 años, sin tachaduras ni abreviaturas ambiguas"],
                        ["NOM-016 / NOM-024", "Infraestructura y expediente electrónico", "Áreas/equipamiento mínimo e interoperabilidad segura SIRES"],
                        ["NOM-045 / NOM-087", "IAAS (nosocomiales) y RPBI", "Paquetes IAAS, tasas por 1,000 días-dispositivo, rígido rojo <=80 %"],
                        ["NOM-220 / NOM-240", "Farmacovigilancia y tecnovigilancia", "Reporte oportuno de SRAM, ESAVI e incidentes por dispositivos"],
                    ],
                },
                "banderas_rojas": [
                    "Identificar pacientes por número de cama o habitación en lugar de emplear mínimo dos identificadores oficiales (AESP 1).",
                    "Simular cumplimiento documental semanas antes de una evaluación MUEC/CSG sin modificar la práctica real nocturna o de fin de semana.",
                    "Llenar contenedores rígidos de punzocortantes RPBI por encima de 80 % de su capacidad, incumpliendo la NOM-087.",
                    "Compartir fotografías clínicas o capturas de expediente con datos personales en mensajería comercial no protegida, violando confidencialidad y LFPDPPP.",
                ],
                "perlas": [
                    "El MUEC unifica los antiguos esquemas de acreditación y certificación mediante el catálogo nacional CUNCEEC.",
                    "La actualización DOF 2023 elevó a 8 las AESP añadiendo explícitamente la cultura de seguridad del paciente (AESP 8).",
                    "Los evaluadores usan metodología de trazadores: lo que importa es lo que ocurre en la cama del paciente, no la carpeta perfecta.",
                    "NOM-004 (expediente), NOM-024 (ECE), NOM-016 (infraestructura), NOM-045 (IAAS), NOM-087 (RPBI) y NOM-220 (farmacovigilancia) forman el núcleo regulatorio.",
                    "Mientras el CSG certifica calidad y seguridad sistémica, COFEPRIS ejerce inspección regulatoria, licencias y control sanitario.",
                    "La mayoría de los estándares centrados en el paciente del CSG se auditan directamente en las notas e indicaciones de Medicina Interna.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema aterrizaremos todo el marco de calidad en la realidad regulatoria mexicana: certificación del Consejo de Salubridad General, Modelo Único de Evaluación de la Calidad, las 8 AESP actualizadas y las NOM indispensables para tu práctica.",
                "puentes": [
                    "Comencemos entendiendo la autoridad constitucional del CSG y cómo el MUEC integra acreditación y certificación mediante trazadores reales.",
                    "Repasemos ahora las 6 Metas Internacionales de Seguridad y las 8 Acciones Esenciales vigentes en México tras la actualización de junio de 2023.",
                    "Revisemos las Normas Oficiales Mexicanas críticas que regulan expediente, infraestructura, interoperabilidad, IAAS, RPBI y farmacovigilancia.",
                    "Veamos cómo operan los comités hospitalarios obligatorios —COCASEP, CODECIN, Farmacia, Mortalidad y Bioética— en la vida diaria del piso.",
                    "Abordemos la diferencia práctica entre evaluación de calidad del CSG, vigilancia de COFEPRIS, privacidad de datos y planes CAPA.",
                    "Cerraremos posicionando al internista como motor cultural que convierte la certificación en hábito diario sostenible más allá de la visita externa.",
                ],
                "cierre": "La normativa y la acreditación cobran sentido cuando dejan de ser papeles temidos para convertirse en la red de seguridad invisible que protege a cada paciente y respalda legalmente tu criterio médico.",
            },
            "tarjetas": [
                card("¿Qué busca el Modelo Único de Evaluación de la Calidad (MUEC) impulsado por CSG y DGCES en México?", "Unificar y armonizar los procesos de acreditación y certificación hospitalaria bajo el catálogo nacional CUNCEEC, evaluando estructura, procesos y resultados."),
                card("¿En qué consiste la metodología de 'trazadores' durante una evaluación de certificación hospitalaria?", "Seguir el recorrido real de un paciente desde ingreso hasta egreso entrevistando al personal y revisando expedientes vivos para confirmar práctica real, no solo papel."),
                card("¿Cuál fue el principal cambio estructural en las Acciones Esenciales para la Seguridad del Paciente (AESP) publicado en el DOF en junio de 2023?", "Se actualizaron a 8 acciones obligatorias, incorporando explícitamente la AESP 8 (Cultura de seguridad del paciente) y reforzando la corresponsabilidad de pacientes y familias."),
                card("En la AESP 1 y AESP 2, ¿qué prácticas exactas se prohíben y cuáles se exigen?", "Se prohíbe identificar por número de cama (exige mínimo 2 identificadores: nombre completo y fecha de nacimiento); en órdenes verbales/telefónicas exige escuchar-escribir-leer-confirmar."),
                card("¿Qué diferencia a la AESP 7 de la AESP 8 en un hospital certificado?", "AESP 7 exige registro y análisis de cuasifallas, eventos adversos y centinela; AESP 8 exige medir y mejorar periódicamente la cultura de seguridad del personal."),
                card("¿Cuál es la jerarquía constitucional del Consejo de Salubridad General (CSG) en México?", "Es un órgano colegiado con rango constitucional dependiente directamente de la Presidencia de la República cuyas disposiciones generales son obligatorias en todo el país."),
                card("¿Qué regulan las normas NOM-016-SSA3-2012 y NOM-024-SSA3-2012?", "NOM-016 regula infraestructura física y equipamiento mínimo de hospitales y consultorios de especialidad; NOM-024 regula interoperabilidad e intercambio en expedientes electrónicos (SIRES)."),
                card("Según la NOM-087-SEMARNAT-SSA1-2002, ¿cuál es el límite máximo de llenado de un contenedor rígido de punzocortantes RPBI?", "80 % de su capacidad total; debe cerrarse definitivamente y sustituirse para evitar accidentes por punción ocupacional."),
                card("¿Qué diferencia operativa existe entre la NOM-220-SSA1-2016 y la NOM-240-SSA1-2012?", "NOM-220 regula farmacovigilancia (notificación de RAM, SRAM y ESAVI); NOM-240 regula tecnovigilancia (incidentes adversos con dispositivos médicos)."),
                card("¿Qué diferencia las funciones de COCASEP frente a CODECIN dentro del hospital?", "COCASEP coordina calidad transversal, AESP, cultura de seguridad y planes ACR; CODECIN vigila, previene y controla infecciones asociadas a la atención (IAAS) y brotes."),
                card("¿En qué se diferencia el rol del CSG respecto al de COFEPRIS en un hospital o consultorio?", "El CSG certifica estándares voluntarios/unificados de calidad y seguridad organizacional; COFEPRIS ejerce inspección regulatoria, licencias, recetas controladas y sanciones sanitarias."),
                card("¿Qué regula la LFPDPPP en la práctica privada del internista?", "La protección, confidencialidad, aviso de privacidad y seguridad de los datos personales y sensibles de salud de los pacientes (incluyendo prohibir uso no autorizado de imágenes clínicas)."),
            ],
            "preguntas": [
                preg(
                    "El director de un hospital público pregunta por qué su institución debe prepararse bajo el CUNCEEC y el MUEC si antes únicamente realizaba acreditación estatal. ¿Cuál es la respuesta normativamente exacta?",
                    [
                        "Porque el MUEC sustituyó exclusivamente a los comités de bioética en hospitales privados",
                        "Porque el MUEC unifica los criterios de acreditación y certificación entre CSG y DGCES en un modelo progresivo común de evaluación de estructura, procesos y resultados",
                        "Porque las certificaciones ahora son emitidas directamente por compañías farmacéuticas",
                        "Porque la NOM-004 derogó todas las normas hospitalarias previas en 2023",
                    ],
                    1,
                    "El MUEC, operado mediante el CUNCEEC por CSG y DGCES, armoniza acreditación y certificación en un sistema nacional unificado.",
                ),
                preg(
                    "Según la actualización del Anexo Único de las AESP publicada en el Diario Oficial de la Federación en junio de 2023, ¿qué acción quedó incorporada explícitamente como la número 8?",
                    [
                        "Reducción de costos farmacéuticos de hospitalización",
                        "Cultura de seguridad del paciente (medición y mejora periódica de la percepción del personal)",
                        "Acreditación arquitectónica de estacionamientos médicos",
                        "Obligatoriedad de publicidad digital institucional",
                    ],
                    1,
                    "La actualización DOF 2023 añadió la AESP 8 enfocada en medir y fortalecer activamente la cultura de seguridad organizacional.",
                ),
                preg(
                    "Durante un trazador hospitalario en Medicina Interna, el evaluador pregunta por qué no existe una carpeta con notas firmadas por el médico adscrito y solo hay notas manuscritas con tachaduras y corrector. ¿Qué NOM específica se incumple de forma directa?",
                    [
                        "NOM-087-SEMARNAT-SSA1-2002",
                        "NOM-004-SSA3-2012, del expediente clínico",
                        "NOM-240-SSA1-2012, de tecnovigilancia",
                        "NOM-016-SSA3-2012, sobre gases medicinales",
                    ],
                    1,
                    "La NOM-004-SSA3-2012 exige notas completas con nombre, cédula y firma del responsable, prohibiendo tachaduras, corrector o alteración retroactiva.",
                ),
                preg(
                    "Un paciente hospitalizado recibe un nuevo anticoagulante y presenta un evento hemorrágico grave atribuible al fármaco; al mismo tiempo una bomba de infusión falla emitiendo flujo incorrecto sin alarma. ¿Qué par de normas regula respectivamente la notificación de ambos sucesos?",
                    [
                        "NOM-024 (fármaco) y NOM-016 (bomba)",
                        "NOM-220-SSA1-2016 (farmacovigilancia) y NOM-240-SSA1-2012 (tecnovigilancia)",
                        "NOM-004 (fármaco) y NOM-087 (bomba)",
                        "NOM-045 (fármaco) y LFPDPPP (bomba)",
                    ],
                    1,
                    "NOM-220 regula sospechas de reacciones adversas a medicamentos (SRAM) y NOM-240 regula incidentes por dispositivos médicos.",
                ),
                preg(
                    "¿Cuál es la conducta correcta ante un contenedor rígido rojo de punzocortantes RPBI que alcanza el 85 % de llenado en la estación de enfermería?",
                    [
                        "Presionar los residuos hacia abajo con un abatelenguas para aprovechar el 15 % restante",
                        "Retirarlo, sellarlo definitivamente y sustituirlo de inmediato porque superó el límite máximo normativo del 80 % (NOM-087)",
                        "Vaciarlo en la bolsa negra de basura municipal para ahorrar costos de recolección",
                        "Esperar hasta que se desborde para reportarlo en el corte mensual",
                    ],
                    1,
                    "La NOM-087 establece un tope máximo de 80 % de llenado para evitar punciones accidentales y exposición biológica.",
                ),
                preg(
                    "Una residente solicita autorización para fotografiar una lesión dermatológica rara con el rostro visible del paciente y enviarla a un grupo privado de mensajería para pedir opinión informal. Conforme a normativa sanitaria y protección de datos, ¿cuál es la respuesta correcta?",
                    [
                        "Permitirlo libremente porque las aplicaciones móviles cifran automáticamente los datos clínicos",
                        "Negar el envío de datos identificables; requiere consentimiento informado específico, anonimización estricta y canales institucionales protegidos conforme a confidencialidad y LFPDPPP",
                        "Publicarla solo en redes sociales profesionales sin nombre escrito",
                        "Guardar la fotografía en el expediente externo personal de por vida",
                    ],
                    1,
                    "Las imágenes clínicas identificables son datos personales sensibles protegidos por secreto profesional y leyes de privacidad como LFPDPPP.",
                ),
                preg(
                    "Un hospital busca abrir un nuevo módulo de consultorios de Medicina Interna con área de procedimientos menores. ¿Qué norma oficial mexicana debe cumplir para garantizar dimensiones mínimas, ventilación, equipamiento e infraestructura?",
                    [
                        "NOM-045-SSA2-2005",
                        "NOM-016-SSA3-2012",
                        "NOM-220-SSA1-2016",
                        "NOM-024-SSA3-2012",
                    ],
                    1,
                    "La NOM-016-SSA3-2012 define infraestructura y equipamiento mínimos obligatorios en hospitales y consultorios de especialidad.",
                ),
                preg(
                    "En una reunión de evaluación interna previa al dictamen del CSG, un jefe sugiere memorizar respuestas estándar sin corregir la falta real de doble verificación de insulina en el turno nocturno. ¿Qué riesgo principal implica esta conducta?",
                    [
                        "Ninguno, ya que los evaluadores nunca visitan los pisos nocturnos ni entrevistan personal operativo",
                        "Fracasar en la metodología de trazadores, exponer pacientes reales a eventos centinela y consolidar una cultura de simulación incompatible con la certificación",
                        "Obtener automáticamente un puntaje superior por disciplina verbal",
                        "Evitar sanciones de COFEPRIS por tiempo indefinido",
                    ],
                    1,
                    "Los trazadores auditan realidad viva y expedientes actuales; simular cumplimiento engaña al equipo y mantiene expuestos a los pacientes.",
                ),
            ],
            "caso": {
                "titulo": "Auditoría MUEC/COFEPRIS en Medicina Interna: cero simulación",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Tu hospital será evaluado bajo el modelo MUEC del CSG en 60 días. Al hacer un recorrido trazador nocturno por Medicina Interna detectas que los internistas identifican pacientes por número de cama, no hay tiempo fuera en colocación de catéteres centrales y los contenedores de punzocortantes están al 95 %. ¿Cuál es tu prioridad inmediata?",
                        "opciones": [
                            {"t": "Comprar carpetas nuevas con manuales impresos y esconder los contenedores llenos el día de la visita", "ok": False, "ir": "n1", "fb": "Simulación inaceptable que pone en peligro directo a pacientes y personal y falla ante trazadores reales."},
                            {"t": "Contener de inmediato el riesgo RPBI (NOM-087), implantar doble identificador (AESP 1) y lista obligatoria de tiempo fuera (AESP 4) con auditoría viva en turnos nocturnos", "ok": True, "ir": "n2", "fb": "Correcto: corriges brechas reales de seguridad de alto impacto y aseguras cumplimiento normativo genuino."},
                            {"t": "Postergar toda corrección hasta recibir el dictamen oficial de no conformidad en dos meses", "ok": False, "ir": "n1", "fb": "Dejar activos riesgos ocupacionales y fallas de seguridad durante 60 días es éticamente inaceptable."},
                        ],
                    },
                    "n2": {
                        "texto": "En el mismo recorrido confirmas que un nuevo módulo de expediente electrónico (SIRES) no está cumpliendo estándares de interoperabilidad y que nadie ha notificado dos reacciones graves a un antibiótico ni el fallo recurrente de una bomba de infusión. ¿Qué comités y normas activas?",
                        "opciones": [
                            {"t": "Coordinar con TI cumplimiento de NOM-024-SSA3-2012, notificar SRAM bajo NOM-220-SSA1-2016 y reportar fallo de bomba bajo NOM-240-SSA1-2012 vía comités correspondientes", "ok": True, "ir": "n3", "fb": "Dominio regulatorio completo: conectas cada hallazgo con la norma vigente y el comité técnico responsable."},
                            {"t": "Devolver la bomba defectuosa sin etiqueta al almacén general para que otra área la pruebe", "ok": False, "ir": "n2", "fb": "Peligro severo: reintroducir un equipo defectuoso puede causar eventos centinela en UCI o urgencias."},
                            {"t": "Desinstalar el expediente electrónico y volver a notas sin firma ni fecha", "ok": False, "ir": "n2", "fb": "Incumple la NOM-004 y destruye trazabilidad clínica y seguridad farmacológica."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras aprobar la evaluación MUEC, la dirección propone desmantelar las rondas de cultura de seguridad y posponer la encuesta anónima (AESP 8) hasta dentro de tres años. ¿Qué postura defiendes como jefe de Medicina Interna?",
                        "opciones": [
                            {"t": "Aceptar, ya que la certificación garantiza automáticamente calidad durante tres años sin monitoreo", "ok": False, "ir": "n3", "fb": "Las barreras de seguridad se degradan rápidamente sin auditoría, medición y liderazgo continuo."},
                            {"t": "Mantener ciclos continuos de trazadores internos, encuesta periódica de cultura (AESP 8) y planes CAPA trazables en COCASEP para sostener seguridad diaria real", "ok": True, "ir": "fin", "fb": "Liderazgo maduro: conviertes la certificación en un hábito operativo permanente centrado en el paciente."},
                            {"t": "Sustituir las rondas por sanciones automáticas a quienes mencionen problemas en la encuesta", "ok": False, "ir": "n3", "fb": "Destruye la anonimidad de la encuesta y paraliza la mejora continua."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor normativo y ético. Aplicaste el MUEC/CUNCEEC, las 8 AESP 2023 y las NOM esenciales para construir seguridad sostenible sin simulación documental.",
                    },
                },
            },
            "guias": [
                {"nombre": "Consejo de Salubridad General (CSG) — MUEC y AESP 2023", "anio": 2023, "url": "https://www.gob.mx/csg"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle_popup.php?codigo=5272787"},
                {"nombre": "COFEPRIS — Regulación sanitaria, farmacovigilancia y tecnovigilancia", "anio": 2024, "url": "https://www.gob.mx/cofepris"},
                {"nombre": "Joint Commission — International Patient Safety Goals (IPSG)", "anio": 2024, "url": "https://www.jointcommission.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b4-modelos-practica-profesional",
            "numero": 5,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Modelos de práctica profesional",
            "subtitulo": "Práctica hospitalaria pública, medicina interna ambulatoria de alta resolución, medicina hospitalista y emprendimiento médico ético",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Hospital público, consulta ambulatoria de alta resolución, medicina hospitalista y emprendimiento médico ético",
            "preguntaInicial": "A seis meses de graduarte como internista tienes tres ofertas y un proyecto propio: plaza hospitalaria pública, consulta externa de alta resolución con POCUS, turno hospitalista 7×7 y clínica privada en sociedad. ¿Cómo comparas clínicamente, económicamente y éticamente cada modelo para diseñar una carrera sostenible de alto impacto?",
            "resumen": {
                "intro": "Al concluir el R4, el internista dispone de una versatilidad clínica incomparable que le permite transitar por múltiples modelos asistenciales y organizacionales. Elegir un modelo de práctica profesional —o combinar estratégicamente dos de ellos— determina no solo ingresos y horario, sino también propósito clínico, exposición académica, riesgo médico-legal, bienestar personal y valor real aportado a la sociedad. Esta última lección del Bloque 4 analiza rigurosamente la práctica hospitalaria pública, la medicina ambulatoria de alta resolución, la medicina hospitalista y el emprendimiento médico ético en el contexto mexicano.",
                "secciones": [
                    {
                        "titulo": "Práctica hospitalaria pública en México: misión social, escalas y liderazgo",
                        "rotulos": [
                            "Equidad y alta complejidad",
                            "Beneficios y restricciones",
                            "Docencia e investigación",
                            "Impacto sistémico público",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-modelos-practica",
                            "Comparativa estratégica entre hospital público, consulta de alta resolución, medicina hospitalista y emprendimiento ético.",
                        ),
                        "puntos": [
                            "El sector público (IMSS, ISSSTE, IMSS-Bienestar, institutos, hospitales universitarios, PEMEX y fuerzas armadas) concentra la atención compleja y equitativa de la mayoría poblacional, ofreciendo patología multisistémica real y colaboración interdisciplinaria.",
                            "Aporta estabilidad laboral, prestaciones, vacaciones regladas, pensión y respaldo legal institucional. En contraparte, enfrenta techos salariales tabulados, sobrecarga censal, esperas diagnósticas y fricción burocrática.",
                            "Su ventaja intelectual insustituible es la docencia de internos y residentes y la investigación aplicada, que sostienen actualización continua, evitan aislamiento y abren puertas a comités y liderazgo directivo.",
                            "Prosperar exige gestión práctica: pase estructurado, comunicación clara, apego racional al CNIS, notas sólidas (NOM-004) y mejora activa en comités de calidad y PROA.",
                        ],
                    },
                    {
                        "titulo": "Medicina interna ambulatoria de alta resolución (consulta en acto único)",
                        "rotulos": [
                            "Concepto de alta resolución",
                            "POCUS e integración en sitio",
                            "Gestión de crónicos complejos",
                            "Ahorro y satisfacción",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-acreditacion-csg-modelos",
                            "Transición articulada desde hospitalización aguda hacia unidades ambulatorias de alta resolución y práctica consultiva moderna.",
                        ),
                        "puntos": [
                            "La consulta externa de alta resolución rompe el circuito fragmentado tradicional de cuatro citas separadas a lo largo de meses: integra valoración clínica integral, pruebas diagnósticas rápidas y plan terapéutico o de referencia definitiva durante la misma jornada o en menos de 48 horas, evitando pérdidas en seguimiento y progresión innecesaria de enfermedad.",
                            "La incorporación de tecnologías en sitio —ultrasonido focalizado POCUS (pulmonar, cardiaco, abdominal, tiroideo y venoso para descartar TVP), pruebas point-of-care (HbA1c, péptidos natriuréticos, PCR, troponina, cetonas), espirometría de consultorio y monitoreo ambulatorio MAPA— acelera decisiones diagnósticas seguras en tiempo real cuando se emplea con entrenamiento certificado y razonamiento bayesiano.",
                            "Resulta ideal para multimorbilidad geriátrica, síndrome metabólico complejo y transición temprana posalta (7 días en IC o EPOC), permitiendo desprescribir, vacunar y prevenir hospitalizaciones evitables.",
                            "Requiere agenda estratificada, enfermería navegadora y expediente electrónico estructurado. Aunque exige mayor inversión inicial, ofrece diferenciación clínica, fidelidad y menor costo total para aseguradoras y pacientes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una clínica ambulatoria de alta resolución evalúa atender pacientes posalta de insuficiencia cardiaca en cita única de 7 días. Su costo fijo mensual es de $180,000 MXN, el costo variable por visita (enfermería, POCUS insumos, pruebas POC) es de $400 MXN y el ingreso neto promedio por consulta es de $1,600 MXN. Calcula el punto de equilibrio mensual.",
                            "respuesta": "Margen de contribución por consulta = $1,600 − $400 = $1,200 MXN. Punto de equilibrio = Costos fijos / Margen de contribución = $180,000 / $1,200 = 150 consultas mensuales (aprox. 7–8 consultas por día hábil para cubrir gastos; a partir de la 151 se genera excedente).",
                        },
                    },
                    {
                        "titulo": "Medicina hospitalista: continuidad aguda, co-manejo y valor sistémico",
                        "rotulos": [
                            "Definición y origen SHM",
                            "Turnos continuos (7×7)",
                            "Co-manejo médico-quirúrgico",
                            "Riesgos de discontinuidad",
                        ],
                        "puntos": [
                            "La medicina hospitalista —consolidada por la Society of Hospital Medicine (SHM)— redefine el papel del internista dedicando su práctica exclusivamente al cuidado integral del paciente hospitalizado agudo sin dividir atención con un consultorio externo distante. Su presencia física constante en piso permite evaluar deterioros clínicos en minutos, ajustar terapéutica varias veces al día, coordinar estudios en tiempo real y conversar oportunamente con familias cuando surgen decisiones críticas o paliativas.",
                            "El esquema horario más extendido opera por bloques continuos (por ejemplo, 7 días consecutivos trabajando seguido de 7 días libres, o coberturas diurnas/nocturnas diferenciadas con nocturnistas). Esta estructura protege la recuperación personal, delimita claramente tiempo asistencial de vida familiar y elimina llamadas telefónicas crónicas de urgencia durante el descanso. Sin embargo, los turnos continuos de alta intensidad exigen carga segura de pacientes (habitualmente 12–16 por hospitalista según complejidad) para prevenir fatiga y deterioro decisional.",
                            "Múltiples metaanálisis confirman que los programas hospitalistas bien estructurados reducen estancia media hospitalaria y costos totales por episodio sin incrementar mortalidad, destacando además su papel en el co-manejo médico-quirúrgico de pacientes frágiles en ortopedia (fractura de cadera), neurocirugía, cirugía vascular y oncología. Paralelamente, el hospitalista funge como líder natural en seguridad del paciente, comités de calidad, optimización antimicrobiana (PROA) y desarrollo de guías locales de atención aguda.",
                            "La principal vulnerabilidad intrínseca de la medicina hospitalista radica en la fragmentación durante las transiciones de cuidado: tanto el cambio entre hospitalistas al terminar un bloque de 7 días como el alta hacia el médico ambulatorio externo. Mitigar este riesgo exige obligatoriamente resúmenes de egreso estructurados enviados en menos de 24–48 horas, entregas de guardia estandarizadas con herramientas como I-PASS, conciliación farmacológica rigurosa y comunicación directa ante hallazgos pendientes (cultivos o biopsias en proceso).",
                        ],
                    },
                    {
                        "titulo": "Emprendimiento médico ético: modelo de negocio, cumplimiento y finanzas",
                        "rotulos": [
                            "Propuesta de valor real",
                            "Plan financiero y estructura",
                            "Regulación y LFPDPPP",
                            "Riesgo fiscal y seguros",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b4-svg-modelos-practica",
                            "Pilares del emprendimiento médico ético: propuesta clínica diferenciada, viabilidad financiera y cumplimiento legal.",
                        ),
                        "puntos": [
                            "Emprender en salud —ya sea fundando un consultorio de especialidad, un grupo interdisciplinario, una clínica de crónicos o una plataforma de salud digital— requiere formular primero una propuesta de valor clínica genuina: qué problema relevante de pacientes o instituciones resuelves mejor, más rápido o con mayor seguridad que las alternativas actuales. Los proyectos sostenibles nacen de necesidades reales detectadas en la práctica y de la reputación ética del especialista, no de estrategias agresivas de volumen ni promesas milagrosas.",
                            "Todo proyecto médico privado exige rigor financiero básico antes de firmar un contrato de arrendamiento o adquirir equipo a crédito: diferenciar capital inicial (CAPEX: mobiliario, equipo POCUS, adecuación NOM-016), costos fijos recurrentes (renta, nómina, licencias, seguros) y costos variables; calcular el punto de equilibrio conservador; y contar con reserva de liquidez de al menos 6 meses para soportar la curva natural de crecimiento de cartera. Además, conviene asesoría contable y jurídica para elegir figura fiscal adecuada (persona física vs. sociedad civil o mercantil).",
                            "El cumplimiento regulatorio desde el día uno evita multas y clausuras que destruyen reputación. Requiere aviso de funcionamiento o licencia sanitaria ante COFEPRIS según procedimientos realizados, cumplimiento arquitectónico de la NOM-016-SSA3-2012, contrato de recolección de RPBI (NOM-087) si aplica, expediente clínico conforme a NOM-004 o NOM-024, aviso de privacidad y seguridad informática acorde a la LFPDPPP, y título/cédula de especialidad exhibidos públicamente además de certificación vigente del Consejo Mexicano de Medicina Interna.",
                            "Proteger la viabilidad patrimonial del médico emprendedor exige contratar póliza de seguro de responsabilidad civil profesional acorde al perfil real de procedimientos (riesgo ambulatorio vs. hospitalario invasivo), contar con consentimientos informados específicos y mantener separación estricta entre finanzas personales y finanzas de la clínica. En el entorno digital, toda publicidad médica en México debe cumplir el reglamento de la Ley General de Salud y contar con aviso o permiso de publicidad de COFEPRIS cuando corresponda, evitando afirmaciones engañosas.",
                        ],
                    },
                    {
                        "titulo": "Bioética comercial: conflictos de interés, dicotomía y práctica basada en valor",
                        "rotulos": [
                            "Prohibición de dicotomía",
                            "Independencia en prescripción",
                            "Transparencia de honorarios",
                            "Contratos y valor clínico",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-gestion-indicadores-camas",
                            "Optimización de flujos, capacidad y resultados medibles al alinear modelos asistenciales con incentivos éticos basados en valor.",
                        ),
                        "puntos": [
                            "El principio bioético de no maleficencia y la relación fiduciaria prohíben categóricamente convertir la confianza del paciente en fuente de lucro oculto. Una de las faltas éticas más graves en la práctica privada es la dicotomía médica (fee-splitting): cobrar o recibir comisiones clandestinas de laboratorios, gabinetes de imagen o cirujanos por referir pacientes. Toda derivación diagnóstica o terapéutica debe justificarse exclusivamente por calidad técnica, idoneidad clínica y conveniencia real para el paciente.",
                            "En el emprendimiento médico y en la práctica de consultorio existen conflictos de interés legítimos —como ser socio de un gabinete de laboratorio o clínica de infusión donde se remiten pacientes propios— que deben gestionarse con transparencia total. La regla ética exige informar por escrito al paciente de la relación financiera, ofrecer explícitamente alternativas independientes equivalentes, garantizar que no exista coerción alguna y auditar periódicamente que las tasas de solicitud de estudios se mantengan alineadas con guías basadas en evidencia.",
                            "Los modelos de remuneración también moldean el comportamiento clínico. El pago puramente por acto (fee-for-service) puede incentivar inconscientemente sobreutilización de estudios y consultas innecesarias; por el contrario, la capitación mal ajustada por riesgo incentiva subatención o selección de pacientes sanos. Los esquemas híbridos modernos y de pago por valor (bundles o incentivos ligados a control metabólico, apego preventivo y reducción de hospitalizaciones) equilibran sostenibilidad económica con resultados reales centrados en la salud.",
                            "Respecto a honorarios profesionales, la ética contemporánea demanda transparencia anticipada: informar costos de consulta, procedimientos y posibles gastos hospitalarios o de insumos antes de intervenir siempre que la condición clínica lo permita. Asimismo, mantener independencia estricta frente a incentivos promocionales de la industria farmacéutica (viajes, regalos o honorarios sin contraprestación educativa real) preserva la credibilidad del especialista ante sus pacientes, sus residentes y los comités de certificación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Como internista con consultorio privado exitoso, un laboratorio local te ofrece un retorno mensual de 18 % en efectivo sobre cada perfil diagnóstico que refieras a sus instalaciones, y una aseguradora te sugiere pedir paneles hormonales amplios a todos los adultos sanos. ¿Cómo evalúas ambas propuestas desde la ética profesional?",
                            "respuesta": "La primera es dicotomía médica (fee-splitting), falta ética grave e ilegal/sancionable que rompe el deber fiduciario. La segunda es sobreutilización sin sustento clínico (viola Choosing Wisely y no maleficencia). Ambas deben rechazarse categóricamente; tus referencias deben basarse solo en calidad diagnóstica e indicación médica real.",
                        },
                    },
                    {
                        "titulo": "Diseño estratégico de carrera, portafolio profesional y bienestar sostenible",
                        "rotulos": [
                            "Carrera en portafolio",
                            "Recertificación vigente",
                            "Salud financiera personal",
                            "Mentoría y legado clínico",
                        ],
                        "puntos": [
                            "Cada vez menos especialistas mantienen un único modelo rígido durante treinta años. La 'carrera en portafolio' permite al internista combinar sinérgicamente dos esferas complementarias —por ejemplo, plaza hospitalaria pública matutina con consulta ambulatoria de alta resolución vespertina, o medicina hospitalista 7×7 combinada con telemedicina, docencia universitaria o consultoría de calidad hospitalaria—. Esta diversificación intelectual previene el estancamiento profesional, reduce vulnerabilidad económica ante cambios de mercado y multiplica oportunidades de liderazgo.",
                            "Cualquiera que sea el modelo elegido, la vigencia profesional exige educación médica continua estructurada y recertificación periódica ante el Consejo Mexicano de Medicina Interna (CMMI), además de actualización constante en soporte vital, bioética y herramientas digitales. En entornos competitivos y cada vez más regulados, la recertificación vigente no solo cumple exigencias institucionales de hospitales públicos y privados: constituye una señal objetiva de compromiso con la excelencia y protege la credibilidad frente a pacientes y aseguradoras.",
                            "Una carrera médica sostenible exige además alfabetización financiera personal básica: presupuesto realista desde el primer año posresidencia (evitando inflación abrupta de estilo de vida), fondo de emergencia equivalente a 6–12 meses de gastos, cobertura adecuada de seguros de vida, gastos médicos mayores y discapacidad profesional (el mayor activo del internista es su capacidad cognitiva y laboral), así como planeación temprana de retiro. La tranquilidad financiera reduce presiones para aceptar acuerdos comerciales éticamente cuestionables.",
                            "Finalmente, el éxito duradero de un internista rara vez se mide únicamente por el tamaño de su agenda o facturación. Buscar mentores honestos en distintas etapas profesionales, cultivar redes de colaboración respetuosa con subespecialistas, reservar tiempo protegido para familia y salud física, y devolver conocimiento mediante docencia o atención socialmente responsable construyen una trayectoria fecunda, íntegra y resistente al desgaste durante décadas de ejercicio profesional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de los cuatro modelos principales de práctica en Medicina Interna",
                    "columnas": ["Modelo", "Fortaleza distintiva", "Riesgo / reto principal a gestionar"],
                    "filas": [
                        ["Hospital público", "Alta complejidad, equidad social, docencia y prestaciones", "Sobrecarga censal, techos salariales y escasez ocasional de insumos"],
                        ["Ambulatorio alta resolución", "Continuidad, POCUS/POC en acto único y fidelidad del paciente", "Inversión inicial en equipo y diseño eficiente de agendas/flujo"],
                        ["Medicina hospitalista", "Impacto agudo continuo, turnos 7×7 y co-manejo quirúrgico", "Discontinuidad en transiciones (exige I-PASS y resumen en <48 h)"],
                        ["Emprendimiento ético", "Autonomía estratégica, diferenciación y potencial patrimonial", "Riesgo financiero, carga regulatoria COFEPRIS/SAT y conflictos de interés"],
                    ],
                },
                "banderas_rojas": [
                    "Aceptar acuerdos de dicotomía médica (fee-splitting), comisiones ocultas por referencias o bonos ligados a volumen de estudios innecesarios.",
                    "Abrir un consultorio privado o clínica sin aviso de funcionamiento COFEPRIS, cumplimiento NOM-016, contrato RPBI (cuando aplica) ni aviso de privacidad LFPDPPP.",
                    "Operar un modelo hospitalista de bloques continuos sin entregas estructuradas (I-PASS) ni resúmenes de egreso oportunamente enviados en 24–48 horas.",
                    "Emprender con endeudamiento alto sin calcular punto de equilibrio mensual ni mantener fondo de liquidez mínimo de 6 meses.",
                ],
                "perlas": [
                    "La consulta ambulatoria de alta resolución combina juicio clínico, POCUS y pruebas POC para resolver en un solo tiempo lo que solía tardar meses.",
                    "El éxito del hospitalista depende tanto de su pericia aguda como de la excelencia de sus transiciones al alta y cambios de turno.",
                    "Punto de equilibrio mensual = Costos fijos mensuales / (Precio neto por consulta − Costo variable por consulta).",
                    "La transparencia total ante conflictos de interés y la prohibición de dicotomía protegen la relación fiduciaria que sostiene la profesión.",
                    "Una carrera en portafolio que combina dos modelos complementarios reduce burnout y amplía libertad financiera e intelectual.",
                    "La recertificación vigente y un seguro de responsabilidad civil acorde a tus procedimientos blindan tu reputación en cualquier entorno.",
                ],
            },
            "guion": {
                "entrada": "Llegamos a la última lección del Bloque 4: modelos de práctica profesional. Ahora que dominas gestión hospitalaria, seguridad, economía y normativa, aplicarás todo ese criterio para diseñar una carrera médica ética, próspera y sostenible.",
                "puentes": [
                    "Evaluemos primero las fortalezas, retos y valor docente de la práctica hospitalaria pública en el sistema de salud mexicano.",
                    "Pasemos después al modelo ambulatorio de alta resolución, donde el diagnóstico en acto único con POCUS transforma la atención de crónicos.",
                    "Analicemos la medicina hospitalista, su esquema de bloques continuos, el co-manejo quirúrgico y cómo blindar las transiciones al alta.",
                    "Revisemos los pilares del emprendimiento médico ético: propuesta de valor, punto de equilibrio, cumplimiento COFEPRIS y protección patrimonial.",
                    "Detengámonos en la bioética comercial: por qué rechazar la dicotomía, gestionar conflictos de interés y alinear honorarios con valor clínico.",
                    "Cerraremos diseñando una carrera en portafolio apoyada en recertificación vigente, salud financiera personal y bienestar a largo plazo.",
                ],
                "cierre": "Tu título de internista te abre puertas extraordinarias: elige el modelo —o combinación de modelos— que una excelencia clínica, ética innegociable y una vida profesional verdaderamente sostenible.",
            },
            "tarjetas": [
                card("¿Qué ventajas estructurales diferencian a la práctica hospitalaria pública frente al consultorio solitario?", "Estabilidad y prestaciones laborales, respaldo institucional, manejo de alta complejidad multisistémica, docencia de residentes e investigación clínica."),
                card("¿Qué define a la medicina interna ambulatoria de alta resolución?", "Resolver valoración integral, pruebas diagnósticas (ej. POCUS/POC) y plan terapéutico o de referencia definitiva en un solo acto o en menos de 48 horas."),
                card("¿Cuál es la fórmula operativa del punto de equilibrio mensual para un consultorio o clínica ambulatoria?", "Costos fijos mensuales / (Ingreso neto por consulta − Costo variable por consulta)."),
                card("¿Qué distingue a la medicina hospitalista de la práctica internista tradicional?", "Dedicación exclusiva al paciente hospitalizado agudo con presencia física continua en piso, co-manejo médico-quirúrgico y liderazgo directo en calidad y estancias."),
                card("¿Cuál es el riesgo de seguridad inherente más relevante del modelo hospitalista por bloques (ej. 7×7)?", "La fragmentación en transiciones (relevo entre bloques y egreso); exige I-PASS, conciliación medicamentosa y resumen enviado en 24–48 horas."),
                card("¿Qué significa la 'dicotomía médica' (fee-splitting) en la práctica privada?", "La falta ética grave de cobrar o recibir comisiones ocultas por referir pacientes a laboratorios, gabinetes de imagen o colegas."),
                card("Si un internista es socio de un gabinete diagnóstico al que deriva pacientes propios, ¿qué conducta exige la bioética?", "Divulgación transparente por escrito de la relación financiera, oferta de alternativas independientes equivalentes y cero coerción."),
                card("¿Qué requisitos regulatorios mínimos exige iniciar un consultorio privado de Medicina Interna en México?", "Aviso de funcionamiento COFEPRIS, cumplimiento NOM-016, expediente clínico (NOM-004/024), aviso de privacidad (LFPDPPP), cédula y certificación vigente (y contrato RPBI si aplica)."),
                card("¿Qué diferencia los incentivos de pago por acto (fee-for-service) frente a capitación sin ajuste y pago por valor?", "Fee-for-service puede inducir sobreutilización; capitación mal ajustada puede inducir subatención; pago por valor alinea compensación con desenlaces clínicos reales."),
                card("¿Qué liquidez de reserva preventiva se recomienda antes de emprender una clínica privada?", "Un fondo operativo líquido equivalente al menos a 6 meses de costos fijos para absorber con calma la rampa de crecimiento de cartera."),
                card("¿Qué es una 'carrera en portafolio' para el internista contemporáneo?", "Combinar estratégicamente dos modelos complementarios (ej. hospital público + consulta de alta resolución o hospitalista + docencia/calidad) para equilibrar propósito, ingresos y prevención de burnout."),
                card("¿Por qué el seguro por discapacidad profesional es crítico en la planeación financiera del médico?", "Porque la capacidad clínica, cognitiva y física de ejercer representa el principal activo generador de patrimonio durante toda la carrera profesional."),
            ],
            "preguntas": [
                preg(
                    "Una unidad ambulatoria de Medicina Interna de alta resolución desea incorporar ultrasonido POCUS y pruebas point-of-care para evaluar pacientes posalta. ¿Cuál es el beneficio operativo principal frente al modelo tradicional?",
                    [
                        "Aumentar artificialmente el número de citas administrativas por paciente",
                        "Acortar el tiempo desde sospecha hasta decisión terapéutica segura en acto único, reduciendo pérdidas de seguimiento e ingresos evitables",
                        "Sustituir completamente la historia clínica y la exploración física",
                        "Evitar cumplir requisitos de privacidad o expediente electrónico",
                    ],
                    1,
                    "La alta resolución condensa diagnóstico y conducta en una misma jornada, mejorando adherencia y reduciendo descompensaciones prevenibles.",
                ),
                preg(
                    "Un consultorio compartido tiene costos fijos mensuales de $120,000 MXN, costo variable por consulta de $300 MXN y tarifa neta de $1,500 MXN. ¿Cuántas consultas mensuales necesita para alcanzar su punto de equilibrio?",
                    [
                        "80 consultas mensuales",
                        "100 consultas mensuales",
                        "120 consultas mensuales",
                        "150 consultas mensuales",
                    ],
                    1,
                    "Margen de contribución = $1,500 − $300 = $1,200 MXN. Punto de equilibrio = $120,000 / $1,200 = 100 consultas mensuales.",
                ),
                preg(
                    "Al diseñar un programa de medicina hospitalista en un hospital general con bloques de 7×7, ¿qué práctica estandarizada mitiga mejor su principal debilidad estructural?",
                    [
                        "Evitar documentar resultados de laboratorio pendientes para agilizar la entrega",
                        "Implementar entregas estructuradas con protocolo I-PASS en cambios de bloque y resúmenes de egreso enviados al médico externo en <48 horas",
                        "Aumentar el censo por hospitalista a 30 pacientes agudos complejos",
                        "Prohibir la comunicación con el médico de cabecera ambulatorio",
                    ],
                    1,
                    "Las transiciones son el punto débil del hospitalista; I-PASS y resúmenes oportunos blindan continuidad y seguridad clínica.",
                ),
                preg(
                    "Un gabinete de imagenología ofrece al internista un 'apoyo académico' de 15 % por cada resonancia magnética indicada a pacientes privados. ¿Cuál es la calificación ética correcta de esta oferta?",
                    [
                        "Una práctica comercial aceptable siempre que no aparezca en el recibo",
                        "Dicotomía médica (fee-splitting), conducta éticamente inaceptable que genera conflicto de interés oculto y riesgo de sobreutilización",
                        "Un incentivo obligatorio dentro del modelo de alta resolución",
                        "Una estrategia recomendada de minimización de costos",
                    ],
                    1,
                    "Recibir retornos vinculados a volumen de referencias rompe la relación fiduciaria y compromete la objetividad clínica.",
                ),
                preg(
                    "Dos internistas fundan una clínica privada y además son accionistas minoritarios del laboratorio clínico ubicado en planta baja. Para manejar éticamente este conflicto de interés, ¿qué obligación tienen con cada paciente?",
                    [
                        "Ocultar su participación accionaria para evitar preguntas incómodas",
                        "Exigir obligatoriamente que todos los estudios se realicen en ese laboratorio bajo pena de negar la consulta",
                        "Informar de forma transparente la relación financiera, ofrecer alternativas independientes equivalentes y justificar cada estudio por guía clínica",
                        "Solicitar paneles anuales exhaustivos sin indicación para acelerar el retorno de inversión",
                    ],
                    2,
                    "La divulgación explícita y la libertad real de elección protegen la autonomía y confianza del paciente.",
                ),
                preg(
                    "¿Cuál de los siguientes requisitos corresponde a una obligación regulatoria de cumplimiento obligatorio para publicitar servicios de Medicina Interna en redes sociales en México?",
                    [
                        "Garantizar curación definitiva de enfermedades crónicas en la descripción del perfil",
                        "Exhibir cédula profesional y especialidad real, cumplir reglas de publicidad sanitaria (aviso/permiso COFEPRIS cuando aplique) y evitar testimonios engañosos",
                        "Publicar fotografías de pacientes hospitalizados sin anonimización como prueba de experiencia",
                        "Compararse negativamente contra hospitales públicos sin evidencia auditable",
                    ],
                    1,
                    "La publicidad médica se rige por la Ley General de Salud y COFEPRIS, exigiendo veracidad científica, acreditación verificable y respeto a privacidad.",
                ),
                preg(
                    "En cuanto a incentivos económicos de modelos asistenciales, ¿cuál es el riesgo principal del pago estrictamente por acto (fee-for-service) sin controles de calidad?",
                    [
                        "Desincentivar completamente cualquier tipo de consulta de especialidad",
                        "Fomentar potencialmente sobreutilización de pruebas, procedimientos y visitas innecesarias sin garantizar mejores resultados de salud",
                        "Obligar a todos los pacientes a pagar cero por servicios privados",
                        "Eliminar toda posibilidad de llevar un expediente electrónico",
                    ],
                    1,
                    "Remunerar exclusivamente por volumen de actos puede alinear ingresos contra la medicina de alto valor si carece de auditoría y guías.",
                ),
                preg(
                    "¿Por qué se considera estratégica una 'carrera en portafolio' para muchos especialistas en Medicina Interna?",
                    [
                        "Porque permite ejercer sin actualizarse ni recertificarse ante el Consejo",
                        "Porque combina modelos complementarios (ej. asistencia pública/hospitalista con consulta de alta resolución o docencia), reduciendo burnout y riesgo económico",
                        "Porque evita pagar impuestos o contratar seguro de responsabilidad civil",
                        "Porque reemplaza totalmente el trabajo en equipo interdisciplinario",
                    ],
                    1,
                    "Diversificar roles protege bienestar mental, enriquece el criterio clínico y reduce vulnerabilidad financiera ante cambios del entorno.",
                ),
            ],
            "caso": {
                "titulo": "Decisión de egreso R4: diseñando una clínica de alta resolución ética",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Al egresar del R4 conservas media jornada como hospitalista/adscrito en hospital público y planeas abrir por las tardes una consulta de alta resolución junto con un colega. El agente comercial de un laboratorio les ofrece pagar la renta mensual si le garantizan 100 perfiles extensos al mes. ¿Qué decides?",
                        "opciones": [
                            {"t": "Aceptar el trato en efectivo para no desembolsar renta inicial y ordenar el perfil a todo paciente nuevo", "ok": False, "ir": "n1", "fb": "Dicotomía médica y sobreutilización injustificada: destruye integridad ética y expone al paciente a cascadas diagnósticas dañinas."},
                            {"t": "Rechazar la comisión oculta, financiar la renta mediante plan financiero propio con punto de equilibrio realista y elegir laboratorios solo por calidad técnica y precio justo", "ok": True, "ir": "n2", "fb": "Excelente inicio: proteges tu independencia clínica y fundamentas el proyecto en viabilidad económica honesta."},
                            {"t": "Renunciar al hospital público sin fondo de emergencia ni estudio de demanda para dedicar el día entero a publicidad agresiva", "ok": False, "ir": "n1", "fb": "Exposición financiera imprudente sin colchón de liquidez ni propuesta clínica madura."},
                        ],
                    },
                    "n2": {
                        "texto": "Antes de abrir la puerta al primer paciente, revisas la lista de cumplimiento para tu consultorio equipado con POCUS y pruebas POC. ¿Qué conjunto asegura arranque legalmente blindado en México?",
                        "opciones": [
                            {"t": "Solo abrir cuenta bancaria y comprar tarjetas de presentación", "ok": False, "ir": "n2", "fb": "Expone a clausura inmediata por COFEPRIS, sanciones fiscales y vulnerabilidad legal."},
                            {"t": "Aviso de funcionamiento COFEPRIS, cumplimiento NOM-016, expediente conforme a NOM-004/024, aviso de privacidad LFPDPPP, RPBI si aplica, cédula/CMMI vigentes y póliza de responsabilidad civil", "ok": True, "ir": "n3", "fb": "Cumplimiento integral que protege a tus pacientes y a tu patrimonio profesional."},
                            {"t": "Utilizar hojas sueltas sin firma ni conservación y publicar casos identificables en redes sociales", "ok": False, "ir": "n2", "fb": "Viola simultáneamente NOM-004, secreto profesional y LFPDPPP."},
                        ],
                    },
                    "n3": {
                        "texto": "Seis meses después la clínica supera su punto de equilibrio y tus pacientes posalta de insuficiencia cardiaca muestran baja tasa de reingreso. Un colega te propone diseñar un esquema de cobro transparente ligado a seguimiento integral con metas clínicas en vez de múltiples visitas sueltas. ¿Qué haces?",
                        "opciones": [
                            {"t": "Adoptar un modelo de paquete basado en valor con honorarios transparentes previos, recertificación continua y coordinación directa con el hospital público para transiciones seguras", "ok": True, "ir": "fin", "fb": "Culminación ejemplar: unes valor clínico, ética comercial y bienestar profesional en una carrera sostenible."},
                            {"t": "Multiplicar artificialmente las citas cada semana para maximizar cobro por acto aunque el paciente esté estable", "ok": False, "ir": "n3", "fb": "Contradice la medicina de alto valor y erosiona la confianza construida."},
                            {"t": "Dejar de enviar resúmenes de transición al hospital o médico tratante para retener exclusivamente al paciente", "ok": False, "ir": "n3", "fb": "La fragmentación deliberada de información clínica perjudica la seguridad del paciente."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con visión estratégica e integridad ética. Estructuraste una carrera en portafolio legalmente sólida, financieramente viable y enfocada en valor real para el paciente.",
                    },
                },
            },
            "guias": [
                {"nombre": "Society of Hospital Medicine (SHM) — Hospital Medicine Resources", "anio": 2024, "url": "https://www.hospitalmedicine.org/"},
                {"nombre": "American College of Physicians (ACP) — Ethics Manual & Practice Models", "anio": 2024, "url": "https://www.acponline.org/"},
                {"nombre": "COFEPRIS — Avisos de funcionamiento y publicidad sanitaria en México", "anio": 2024, "url": "https://www.gob.mx/cofepris"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle_popup.php?codigo=5272787"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(4, build_lessons(), anio="R4")
