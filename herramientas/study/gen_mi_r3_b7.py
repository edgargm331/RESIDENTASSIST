"""Generador de Medicina Interna R3 Bloque 7: Gestión Clínica, Bioética e Investigación (Nivel R3).
Produce apps/study/galeria/mi-r3-b7.json, 7 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r3-b7-svg-calidad-valor",
        "Calidad asistencial, Choosing Wisely y altas seguras",
        "Valor = Resultados / (Costos + Daños) · Donabedian · PDSA · Project RED · LACE/HOSPITAL",
        [
            ("Valor Clínico", "Modelo Donabedian, IHI y desimplementación", "Estructura, proceso y resultado guiados por ciclos PDSA. Reduce laboratorios diarios rutinarios, telemetría prolongada y cultivos sin sospecha clínica."),
            ("Cascadas", "Sobrediagnóstico, incidentalomas y nudges EHR", "Toda prueba con baja probabilidad pretest dispara cascadas costosas y daño iatrogénico. Usa alertas selectivas, auditoría y retroalimentación por pares."),
            ("Alta Segura", "Project RED, IDEAL y método teach-back", "Conciliación medicamentosa verificada, resumen de alta legible, plan de signos de alarma, teach-back con paciente/cuidador y cita ambulatoria <7 días."),
            ("Reingresos", "Estratificación LACE / HOSPITAL y transición", "LACE >=10 o HOSPITAL >=7 señalan alto riesgo a 30 días. Prioriza IC, EPOC, cirrosis y polifarmacia con llamada 48-72 h y soporte social dirigido."),
        ],
        nota="Practicar medicina basada en valor no es racionar atención: es maximizar resultados centrados en el paciente eliminando intervenciones sin beneficio neto.",
    )
    write_clinical_svg(
        "mi-r3-b7-svg-bioetica-avanzada",
        "Bioética clínica avanzada: autonomía, capacidad y AET",
        "Appelbaum · Rechazo informado · Adecuación terapéutica · Voluntad anticipada · Doble efecto",
        [
            ("Capacidad", "4 criterios de Appelbaum y escala móvil", "Evalúa comprensión, apreciación, razonamiento y expresión de elección para UNA decisión específica. A mayor riesgo vital, mayor rigor de verificación."),
            ("Rechazo", "Autonomía del paciente competente sin paternalismo", "Un adulto capaz e informado puede rechazar tratamientos vitales (hemoderivados, diálisis, VM). Documenta capacidad, alternativas, riesgos y plan paliativo."),
            ("AET y Futilidad", "Proporcionalidad, no instaurar vs retirar soporte", "No iniciar y retirar soporte fútil son éticamente equivalentes. La sedación paliativa por síntoma refractario es lícita bajo doctrina del doble efecto."),
            ("Marco Legal MX", "LGS Art. 166 Bis, Voluntad Anticipada y NOM-011", "Jerarquía subrogada: directriz anticipada escrita -> juicio sustituto -> mejor interés. Nunca confundas adecuación terapéutica con abandono clínico."),
        ],
        nota="La ética clínica de excelencia equilibra el rigor fisiopatológico con el respeto estricto a los valores, la dignidad y la biografía del paciente.",
    )
    write_clinical_svg(
        "mi-r3-b7-svg-bioetica-comite",
        "Método deliberativo y Comité Hospitalario de Bioética",
        "4 cuadrantes de Jonsen · Deliberación de Diego Gracia · Lineamientos CONBIOÉTICA · REMAP",
        [
            ("4 Cuadrantes", "Jonsen-Siegler-Winslade en dilemas de piso", "Analiza indicaciones médicas, preferencias del paciente, calidad de vida y rasgos contextuales (familia, recursos, normativa) antes de decidir."),
            ("Deliberación", "Método de Diego Gracia y cursos intermedios", "Define hechos clínicos -> identifica conflictos de valores -> explora cursos extremos e intermedios -> elige el curso óptimo y verifica consistencia legal."),
            ("CHB CONBIOÉTICA", "Composición multidisciplinaria y rol consultivo", "Órgano autónomo, interdisciplinario y NO punitivo: cumple funciones consultiva, educativa y orientadora; distinto del CEI dedicado a investigación."),
            ("Comunicación", "Protocolo REMAP, juntas familiares y objeción", "REMAP alinea metas en enfermedad grave. La objeción de conciencia es individual, requiere referencia segura y NUNCA aplica ante urgencia vital inmediata."),
        ],
        nota="Ante desacuerdos persistentes sobre metas de cuidado, el Comité Hospitalario de Bioética facilita deliberación plural sin sustituir la responsabilidad clínica.",
    )
    write_clinical_svg(
        "mi-r3-b7-svg-bioestadistica-r3",
        "Bioestadística avanzada, supervivencia y metaanálisis",
        "DAG y confusión · Logística (ROC/Calibración) · Cox (HR/Schoenfeld) · PRISMA 2020 · GRADE",
        [
            ("Multivariable", "DAG, confusión, interacción, VIF y EPV >=10", "Distingue confusores (ajustar), modificadores (estratificar) y colisionadores (NO ajustar). Evita stepwise automático; requiere >=10 eventos por variable."),
            ("Logística/Cox", "ORa vs HRa, discriminación, calibración y censura", "Logística: AUC-ROC (discriminación) y calibración; OR sobrestima RR si incidencia >10 %. Cox: HRa exige riesgos proporcionales (Schoenfeld) o Fine-Gray."),
            ("Metaanálisis", "PRISMA 2020, efectos aleatorios, I2 y Egger", "Registra en PROSPERO, evalúa sesgo con RoB 2 / ROBINS-I. Usa efectos aleatorios si hay heterogeneidad clínica; I2 >50 % exige subgrupos/metarregresión."),
            ("Tesis R3", "Poder, datos faltantes, EQUATOR e integridad", "Calcula tamaño muestral a priori, maneja datos faltantes (MAR: imputación múltiple), reporta según STROBE/CONSORT y evita p-hacking o HARKing."),
        ],
        nota="La significancia estadística (p < 0.05) nunca sustituye al tamaño del efecto, la precisión del IC 95 %, el control de sesgos ni la relevancia clínica.",
    )
    write_clinical_svg(
        "mi-r3-b7-svg-pocus-vexus",
        "Ultrasonido clínico avanzado (POCUS nivel R3)",
        "VTI-TSVI y gasto cardiaco · VD y TAPSE · VExUS · TVP 3 puntos · Guía de procedimientos",
        [
            ("Función VI", "VTI en TSVI (18-22 cm), MAPSE, EPSS y E/e'", "VS = área TSVI x VTI; delta VTI >=10-12 % tras elevación pasiva de piernas predice respuesta a volumen. E/e' >14 indica presiones de llenado elevadas."),
            ("Función VD", "TAPSE <17 mm, signo D, McConnell y PSAP", "VD:VI >=1 y aplanamiento septal en sístole = sobrecarga de presión (TEP/HP). Grosor pared libre VD >5 mm orienta a cor pulmonale crónico."),
            ("TVP 3 Puntos", "Compresión femoral, bifurcación y poplítea", "Transductor lineal: la no compresibilidad venosa completa es el signo cardinal de TVP aguda. Repetir en 5-7 días si sospecha alta con estudio inicial normal."),
            ("Procedimientos", "Visualización dinámica de punta y seguridad", "En CVC yugular/femoral confirma guía metálica en vena en eje corto y largo antes de dilatar. Identifica epigástrica inferior en paracentesis y paquete costal."),
        ],
        nota="En el R3 el POCUS integra bomba, precarga, poscarga y congestión venosa en tiempo real, evitando bolos dañinos y complicaciones mecánicas.",
    )
    write_clinical_svg(
        "mi-r3-b7-svg-vexus-doppler",
        "Protocolo VExUS: gradación Doppler de congestión venosa",
        "Puerta de entrada VCI >=2.0 cm · Vena hepática · Vena porta · Venas intrarrenales · Grados 0-3",
        [
            ("Filtro VCI", "VCI <2.0 cm = VExUS 0 (sin congestión grave)", "Solo aplica Doppler venoso si VCI >=2.0 cm (cuidado con falsos positivos en ventilación mecánica, hipertensión pulmonar crónica o atletas jóvenes)."),
            ("Vena Hepática", "Normal S > D · Leve S < D · Grave S invertida", "Requiere trazo ECG simultáneo para distinguir sístole de diástole. La inversión de la onda S refleja reflujo sistólico retrógrado hacia el parénquima hepático."),
            ("Vena Porta", "Índice de pulsatilidad (Vmax-Vmin)/Vmax", "Normal <30 % (flujo monofásico continuo); anormalidad moderada 30-49 %; anormalidad grave >=50 % (flujo pulsátil marcado o bifásico)."),
            ("Intrarrenal", "Continuo -> Bifásico (S+D) -> Solo diastólico", "VExUS 1: congestión leve; VExUS 2: VCI >=2 cm + 1 patrón grave; VExUS 3: VCI >=2 cm + >=2 patrones graves (guía descongestión activa y predice LRA)."),
        ],
        nota="La congestión venosa grave (VExUS 2-3) reduce la presión de perfusión renal y se asocia con mayor lesión renal aguda y mortalidad en insuficiencia cardiaca.",
    )
    write_clinical_svg(
        "mi-r3-b7-svg-docencia-bedside",
        "Docencia clínica al pie de cama y liderazgo del R3",
        "Janicik-Fletcher · OMP y SNAPPS · Supervisión ACGME · Retroalimentación R2C2 · CPC y M&M",
        [
            ("Bedside 3 Fases", "Preparación, encuentro centrado y debriefing", "Acuerda objetivo antes de entrar, presenta al paciente como socio activo sin jerga estigmatizante y realiza retroalimentación clínica fuera de la habitación."),
            ("OMP y SNAPPS", "Enseñanza estructurada en pases de visita", "OMP: compromiso, explorar sustento, regla general, reforzar y corregir. SNAPPS empodera al R1/MIP para resumir, reducir diferenciales y planear aprendizaje."),
            ("Supervisión", "Niveles ACGME, EPAs y seguridad psicológica", "Gradúa supervisión (directa a indirecta) según competencia demostrada, no solo por grado. Reemplaza el 'pimping' punitivo por preguntas socráticas seguras."),
            ("Feedback y CPC", "R2C2 / Ask-Tell-Ask, Mini-CEX y cultura justa", "Retroalimentación oportuna, observada y accionable. En sesiones CPC enseña razonamiento probabilístico; en M&M analiza fallas sistémicas sin culpar."),
        ],
        nota="El R3 es el eje docente cotidiano del hospital: enseña tanto con sus microhabilidades pedagógicas como con el ejemplo clínico y humano frente al paciente.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Calidad asistencial y medicina basada en valor (Choosing Wisely)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b7-calidad-medicina-valor",
            "numero": 1,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Calidad asistencial y medicina basada en valor (Choosing Wisely)",
            "subtitulo": "Reducción de estudios innecesarios, desimplementación de prácticas de bajo valor, altas hospitalarias seguras y prevención de reingresos",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ecuación de valor clínico, Choosing Wisely (SHM/ABIM), control de cascadas diagnósticas, Project RED y prevención de reingresos (LACE/HOSPITAL)",
            "preguntaInicial": "Como R3 a cargo de una sala de Medicina Interna con 28 camas, detectas solicitudes diarias automáticas de biometría y química en pacientes estables y una tasa de reingreso a 30 días de 21 % en insuficiencia cardiaca: ¿cómo diseñas una intervención basada en valor que elimine pruebas redundantes sin comprometer la seguridad y blinde la transición al alta?",
            "resumen": {
                "intro": "En el tercer año de residencia, el internista trasciende el manejo individual del paciente para asumir liderazgo operativo sobre la calidad, la seguridad y la sostenibilidad del servicio hospitalario. Se estima que entre 20 % y 30 % del gasto sanitario proviene de estudios, procedimientos y tratamientos de bajo valor que no mejoran los desenlaces clínicos y exponen a los enfermos a iatrogenia evitable. Esta lección integra los fundamentos de la medicina basada en valor, las recomendaciones Choosing Wisely de Medicina Hospitalaria, el control de cascadas diagnósticas, la ingeniería de altas seguras y la estratificación para prevenir reingresos.",
                "secciones": [
                    {
                        "titulo": "1. Fundamentos de calidad asistencial y ecuación de valor clínico",
                        "rotulos": [
                            "Ecuación de valor",
                            "Dimensiones IOM y Donabedian",
                            "Ciclos PDSA de mejora",
                            "Valor frente a racionamiento",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-calidad-valor",
                            "Mapa integrado de medicina basada en valor, iniciativas Choosing Wisely, transición segura al alta y control de reingresos.",
                        ),
                        "puntos": [
                            "La medicina basada en valor (High-Value Care) relaciona los resultados de salud verdaderamente relevantes para el paciente —supervivencia, funcionalidad, control sintomático y calidad de vida— con la suma de los costos económicos y los daños potenciales de la atención. Incrementar el valor clínico no equivale a recortar gasto indiscriminadamente, sino a ofrecer toda intervención con beneficio comprobado mientras se eliminan prácticas redundantes, fútiles o peligrosas.",
                            "La evaluación sistemática de calidad descansa en la tríada clásica de Avedis Donabedian —estructura (recursos, equipamiento y personal), proceso (adherencia a prácticas basadas en evidencia) y resultado (mortalidad ajustada, infecciones, reingresos y experiencia del paciente)— articulada con los seis dominios del Instituto de Medicina (IOM): atención segura, efectiva, centrada en el paciente, oportuna, eficiente y equitativa. Ningún proyecto de mejora es sólido si vigila volumen sin medir desenlaces ni equidad.",
                            "Para transformar el piso hospitalario, el R3 aplica la ciencia de la mejora continua mediante ciclos PDSA (Planear, Hacer, Estudiar y Actuar) del Institute for Healthcare Improvement. Cada proyecto inicia con una meta SMART específica, define indicadores de resultado, proceso y equilibrio —estos últimos obligatorios para vigilar consecuencias no deseadas como retraso diagnóstico al reducir estudios— y prueba cambios a pequeña escala antes de estandarizarlos.",
                            "Distinguir la atención de alto valor del racionamiento es un imperativo ético y clínico. Mientras el racionamiento priva a un paciente de intervenciones beneficiosas por restricciones presupuestales externas, la medicina basada en valor lo protege activamente contra anemia iatrogénica, radiación innecesaria, falsos positivos y gasto catastrófico de bolsillo, liberando tiempo médico y recursos institucionales para diagnósticos realmente complejos.",
                        ],
                    },
                    {
                        "titulo": "2. Iniciativa Choosing Wisely y reducción de estudios innecesarios",
                        "rotulos": [
                            "Laboratorios diarios rutinarios",
                            "Telemetría y sondas",
                            "Cultivos e imagen sin criterio",
                            "Transfusión y gastroprotección",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Equilibrio entre resultados centrados en el paciente e intervenciones clínicas: medicina basada en valor, Choosing Wisely y decisiones compartidas.",
                        ),
                        "puntos": [
                            "La iniciativa Choosing Wisely de la Fundación ABIM y la Society of Hospital Medicine (SHM) identifica prácticas hospitalarias arraigadas de mínimo valor. La más ubicua es la solicitud automática de biometrías y químicas sanguíneas diarias en pacientes clínicamente estables: múltiples ensayos multicéntricos demuestran que suspender órdenes repetitivas por defecto reduce flebotomías hasta en 30 %, disminuye anemia adquirida en el hospital y recorta costos sin aumentar mortalidad, traslados a terapia intensiva ni reingresos.",
                            "Otro foco prioritario consiste en evitar la telemetría cardiaca continua fuera de guías de la AHA (arritmias activas, síncope de sospecha arrítmica, síndrome coronario agudo o prolongación crítica del QT), pues su abuso provoca fatiga de alarmas, inmovilidad y costos elevados. Paralelamente, retirar sondas vesicales mantenidas por comodidad fuera de retención urinaria, paciente crítico o diuresis estricta indispensable reduce directamente las infecciones urinarias asociadas a catéter.",
                            "En el terreno microbiológico y radiológico, Choosing Wisely desaconseja solicitar urocultivos en pacientes sin síntomas urinarios ni sepsis sin foco —la bacteriuria asintomática impulsa sobreuso antibiótico y selección de cepas multidrogorresistentes—, evita estudios de neuroimagen en síncope reflejo no complicado sin focalización neurológica ni trauma, y suprime radiografías portátiles de tórax diarias rutinarias en pacientes estables sin deterioro respiratorio.",
                            "Las medidas terapéuticas rutinarias también requieren auditoría permanente: mantener umbrales transfusionales restrictivos (hemoglobina <7 g/dL en hospitalizados hemodinámicamente estables y <8 g/dL en cardiopatía isquémica activa o cirugía ortopédica) y evitar inhibidores de bomba de protones para profilaxis de úlcera por estrés en piso general sin coagulopatía, ventilación mecánica ni sangrado digestivo previo previene neumonía nosocomial, infección por Clostridioides difficile y sobrecarga circulatoria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el pase de visita revisas a una mujer de 74 años hospitalizada por celulitis en remisión, afebril y con creatinina estable, que tiene ordenados laboratorios diarios automáticos, urocultivo de control por 'orina fétida' sin disuria y omeprazol IV profiláctico. ¿Qué tres acciones de Choosing Wisely ejecutas hoy?",
                            "respuesta": "1) Cancelas laboratorios diarios automáticos dejándolos solo ante cambio clínico; 2) anulas el urocultivo porque la orina fétida sin síntomas urinarios ni sepsis no indica infección y propicia tratamiento de bacteriuria asintomática; 3) suspendes omeprazol IV al no existir indicación de profilaxis de úlcera por estrés en piso general.",
                        },
                    },
                    {
                        "titulo": "3. Cascadas diagnósticas, sobrediagnóstico y estrategias de desimplementación",
                        "rotulos": [
                            "Anatomía de la cascada",
                            "Sobrediagnóstico e incidentalomas",
                            "Arquitectura de decisiones EHR",
                            "Auditoría y cultura de pares",
                        ],
                        "puntos": [
                            "Una cascada diagnóstica ocurre cuando una prueba inicial innecesaria o de baja probabilidad pretest arroja un hallazgo ambiguo, falso positivo o incidental que desencadena estudios invasivos, interconsultas, ansiedad y complicaciones evitables. Por ejemplo, solicitar un dímero D en neumonía con baja sospecha de tromboembolia conduce frecuentemente a angiotomografías innecesarias, nefropatía por contraste, nódulos pulmonares incidentales y biopsias con neumotórax.",
                            "El sobrediagnóstico consiste en detectar anomalías biológicamente reales que nunca habrían causado síntomas ni acortado la vida del enfermo —microémbolos subsegmentarios aislados sin trombosis venosa, nódulos tiroideos milimétricos o bacteriuria asintomática— exponiéndolo a toxicidad terapéutica tangible. Preguntarse siempre antes de firmar cada orden '¿cómo cambiará exactamente mi conducta si resulta positiva o negativa?' constituye la barrera cognitiva primaria contra el sobrediagnóstico.",
                            "La desimplementación sostenible de prácticas de bajo valor rara vez triunfa solo con pláticas educativas pasivas. Las intervenciones de mayor impacto rediseñan la arquitectura de decisiones del expediente electrónico (nudges): limitar órdenes de laboratorio a máximo 24–48 horas sin autorrenovación, exigir justificación clínica al pedir telemetría o tiempos de coagulación preoperatorios, mostrar costos referenciales y ofrecer perfiles diagnósticos preconfigurados alineados con guías.",
                            "Para consolidar el cambio conductual entre residentes y médicos adscritos, la estrategia de auditoría con retroalimentación individualizada y comparación anónima entre pares (peer comparison) logra disminuciones sostenidas de hasta 25 % en pruebas redundantes. Designar un 'campeón de alto valor' durante el pase de visita revisando estudios pendientes, accesos venosos y medicamentos innecesarios convierte la gestión eficiente en un hábito clínico compartido.",
                        ],
                    },
                    {
                        "titulo": "4. Seguridad hospitalaria, cultura justa y análisis de eventos adversos",
                        "rotulos": [
                            "Modelo del queso suizo",
                            "Cultura justa",
                            "Análisis causa-raíz (ACR)",
                            "Indicadores de piso MI",
                        ],
                        "puntos": [
                            "Según el modelo del queso suizo de James Reason, los eventos adversos graves raramente derivan de negligencia aislada de un individuo, sino de la alineación simultánea de fallas latentes del sistema —sobrecarga laboral, entregas de guardia desestructuradas, envases farmacológicos similares o ausencia de doble verificación— con un error activo al pie de cama. Fortalecer barreras sistémicas protege mucho mejor que exhortar a 'tener más cuidado'.",
                            "Una cultura justa (Just Culture) supera tanto el ambiente punitivo que oculta errores por temor a sanciones como la impunidad total. Distingue tres conductas: error humano involuntario (exige apoyo y rediseño sistémico), conducta de riesgo por atajos normalizados (requiere entrenamiento y corrección de incentivos perversos) y conducta temeraria con desprecio consciente de un riesgo grave (amerita sanción proporcionada).",
                            "Ante un evento centinela o cuasifalla mayor, el equipo participa en un Análisis Causa-Raíz (ACR) estructurado mediante diagrama de Ishikawa (espina de pescado) o la técnica de los cinco porqués para revelar vulnerabilidades organizacionales. Según la jerarquía de efectividad, las funciones forzadas físicas o electrónicas y la estandarización de procesos superan ampliamente a las advertencias escritas o capacitaciones repetitivas.",
                            "El R3 debe interpretar los indicadores clave de desempeño de Medicina Interna: tasas de infecciones asociadas a la atención de la salud (bacteriemia asociada a catéter central, infección urinaria por sonda, Clostridioides difficile), estancia hospitalaria media ajustada por severidad, eventos de hipoglucemia grave, porcentaje de conciliación medicamentosa al ingreso y egreso, y tasa de reporte voluntario de incidentes.",
                        ],
                    },
                    {
                        "titulo": "5. Altas hospitalarias seguras y transición de cuidados (Project RED)",
                        "rotulos": [
                            "Vulnerabilidad post-alta",
                            "Componentes Project RED",
                            "Conciliación y teach-back",
                            "Resumen de alta accionable",
                        ],
                        "puntos": [
                            "Las primeras dos semanas tras el egreso hospitalario son de máxima vulnerabilidad clínica: cerca del 20 % de los pacientes dados de alta de Medicina Interna sufre un evento adverso domiciliario, más de dos tercios relacionados con errores de medicación, omisión de estudios pendientes o comunicación fragmentada con el médico de primer contacto. El alta segura comienza desde las primeras 24 horas del ingreso.",
                            "El programa Project RED (Re-Engineered Discharge, Universidad de Boston y AHRQ) demostró reducciones mayores al 30 % en visitas a urgencias y reingresos mediante acciones estandarizadas: identificar barreras de alfabetización y soporte social, coordinar citas de seguimiento y laboratorios antes de egresar, conciliar meticulosamente medicamentos, entregar un plan de acción comprensible y realizar una llamada telefónica de refuerzo a las 48–72 horas.",
                            "La conciliación medicamentosa al egreso contrasta sistemáticamente tres listas: fármacos previos al ingreso, medicación intrahospitalaria y prescripción definitiva al alta, explicitando inicios, ajustes y suspensiones para prevenir duplicaciones terapéuticas peligrosas. Posteriormente, la técnica de teach-back ('para asegurarme de que me expliqué bien, ¿cómo tomará sus pastillas y qué signos lo harían volver?') confirma comprensión real en paciente y cuidador.",
                            "Un resumen de alta accionable debe entregarse al paciente y transmitirse al médico ambulatorio en <48 horas incluyendo cinco elementos indispensables: diagnósticos definitivos y evolución resumida, lista medicamentosa conciliada con motivos de cada cambio, estudios con resultados pendientes asignando un médico responsable (pending test ownership), signos de alarma claros con ruta de contacto y fecha exacta de la cita de control.",
                        ],
                    },
                    {
                        "titulo": "6. Estratificación y prevención de reingresos hospitalarios a 30 días",
                        "rotulos": [
                            "Índices LACE y HOSPITAL",
                            "Fenotipos de alto riesgo",
                            "Intervenciones puente",
                            "Determinantes sociales",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-calidad-valor",
                            "Estratificación con escalas LACE y HOSPITAL e intervenciones de transición para prevenir reingresos evitables a 30 días.",
                        ),
                        "puntos": [
                            "La tasa de reingreso no planificado a 30 días es un indicador centinela de calidad de transición, aunque solo 25–33 % resulta estrictamente evitable. Para focalizar recursos en quienes más se benefician se utilizan herramientas validadas como el índice LACE (Length of stay, Acuity, Comorbidity Charlson y Emergency visits en 6 meses previos; puntaje >=10 indica alto riesgo) y el puntaje HOSPITAL (Hb <12, Oncología, Na <135, Procedimiento, Ingreso no electivo, Admisiones previas y estancia >=5 días; >=7 alto riesgo).",
                            "En Medicina Interna, los diagnósticos con mayor carga de reingresos tempranos son insuficiencia cardiaca descompensada, exacerbación de EPOC, cirrosis con ascitis o encefalopatía, sepsis reciente y enfermedad renal crónica avanzada. Egresar antes de lograr euvolemia clínica, sin optimizar terapia fundacional modificadora ni verificar técnica inhalatoria o acceso real a diuréticos, precipita el retorno inevitable a urgencias.",
                            "Los bundles de transición más efectivos combinan múltiples capas coordinadas: entrega de los primeros días de medicación crítica antes de salir del hospital ('meds-to-beds'), llamada estructurada por enfermería o farmacia clínica en las primeras 48–72 horas, consulta presencial o telemedicina en <7 días para alto riesgo, y clínicas de acceso rápido para diurético intravenoso ante ganancia ponderal temprana.",
                            "Ningún algoritmo biomédico evita el reingreso si se ignoran los determinantes sociales de la salud: inseguridad alimentaria, imposibilidad de costear insulina o anticoagulantes, falta de transporte, aislamiento social, baja alfabetización en salud o deterioro cognitivo inadvertido. Integrar trabajo social, nutrición y cuidados paliativos domiciliarios desde el pase de visita convierte el egreso en una transición verdaderamente segura y equitativa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 68 años con insuficiencia cardiaca FEVI 30 % egresa tras 6 días de ingreso urgente, con índice de Charlson de 4 y 2 visitas previas a urgencias en los últimos 6 meses (Hb 11.4 g/dL, Na 133 mEq/L). ¿Qué puntaje LACE aproximado tiene y qué paquete de transición debes asegurar antes de firmar el alta?",
                            "respuesta": "Suma un LACE de 14 puntos (L:4 + A:3 + C:5 + E:2; alto riesgo >=10) y HOSPITAL elevado. Debes asegurar euvolemia documentada, conciliación con terapia cuádruple, teach-back sobre peso diario y signos de alarma, entrega o acceso garantizado de fármacos, llamada en 48–72 h y cita ambulatoria presencial en <7 días.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Referencia rápida de calidad asistencial, Choosing Wisely y transición segura",
                    "columnas": ["Dominio", "Herramienta / Criterio", "Acción operativa del R3"],
                    "filas": [
                        ["Alto valor (SHM)", "Choosing Wisely hospitalario", "Suprimir laboratorios diarios automáticos, telemetría fuera de guía y urocultivos sin síntomas"],
                        ["Mejora continua", "Ciclo PDSA + Donabedian", "Definir indicador de resultado, proceso y equilibrio (balance) antes de escalar cambios"],
                        ["Seguridad clínica", "Cultura justa + ACR", "Priorizar barreras sistémicas y funciones forzadas en EHR sobre medidas punitivas"],
                        ["Alta segura", "Project RED + Teach-back", "Conciliar 3 listas, asignar responsable de estudios pendientes y verificar comprensión"],
                        ["Riesgo reingreso", "LACE >=10 / HOSPITAL >=7", "Activar llamada 48–72 h, cita <7 días, soporte de farmacia y trabajo social"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener órdenes de laboratorio diario 'por protocolo' o telemetría continua indefinida en pacientes estables, generando anemia iatrogénica y cascadas diagnósticas.",
                    "Dar de alta a un paciente con estudios microbiológicos, de patología o imagen pendientes sin asignar explícitamente quién revisará y notificará el resultado.",
                    "Entregar una receta con cambios farmacológicos complejos sin realizar conciliación estructurada ni verificar comprensión mediante teach-back con paciente o cuidador.",
                    "Abordar un evento adverso grave culpando al residente de menor jerarquía en lugar de ejecutar un análisis causa-raíz sistémico bajo cultura justa.",
                ],
                "perlas": [
                    "La pregunta más poderosa de la medicina basada en valor antes de solicitar cualquier estudio es: ¿este resultado modificará mi diagnóstico o conducta hoy?",
                    "En todo proyecto PDSA, los indicadores de equilibrio (balancing measures) son obligatorios para demostrar que reducir estudios no aumentó eventos adversos.",
                    "Las funciones forzadas y ajustes por defecto en el expediente electrónico superan por amplio margen a las sesiones educativas aisladas para desimplementar prácticas de bajo valor.",
                    "Un alta hospitalaria segura empieza en las primeras 24 horas del ingreso identificando barreras sociales, medicamentos de alto riesgo y necesidad de seguimiento temprano.",
                    "Los puntajes LACE (>=10) y HOSPITAL (>=7) no predicen con perfección individual, pero permiten concentrar llamadas 48–72 h y citas <7 días en el subgrupo de mayor beneficio.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al séptimo bloque de Medicina Interna R3. Hoy asumiremos el liderazgo de la calidad asistencial y la medicina basada en valor: aprenderás a eliminar estudios innecesarios bajo Choosing Wisely, frenar cascadas diagnósticas, construir una cultura justa de seguridad y diseñar altas hospitalarias a prueba de reingresos.",
                "puentes": [
                    "Comencemos definiendo la ecuación de valor clínico, el modelo de Donabedian y los ciclos PDSA que guían toda mejora hospitalaria.",
                    "Ahora apliquemos las recomendaciones Choosing Wisely de Medicina Hospitalaria para erradicar laboratorios diarios rutinarios, telemetría excesiva y cultivos sin indicación.",
                    "Analicemos cómo se desencadenan las cascadas diagnósticas por sobrediagnóstico y qué estrategias de desimplementación realmente cambian hábitos en piso.",
                    "Revisemos la seguridad del paciente desde el modelo del queso suizo, la cultura justa y el análisis causa-raíz de eventos adversos.",
                    "Pasemos a la ingeniería de altas seguras con Project RED, conciliación medicamentosa rigurosa y verificación activa mediante teach-back.",
                    "Cerremos con las escalas LACE y HOSPITAL para estratificar el riesgo de reingreso a 30 días e integrar intervenciones puente y determinantes sociales.",
                ],
                "cierre": "Liderar un piso de Medicina Interna con visión de alto valor protege a tus pacientes de daños silenciosos, evita reingresos prevenibles y multiplica el impacto real de cada recurso hospitalario.",
            },
            "tarjetas": [
                card("¿Cómo se define la ecuación operativa de la medicina basada en valor (High-Value Care)?", "Valor = Resultados clínicos relevantes para el paciente / (Costos económicos + Daños potenciales de la atención)."),
                card("¿Cuáles son los tres componentes de la tríada de calidad de Donabedian y qué papel cumplen las medidas de equilibrio en un ciclo PDSA?", "Estructura, proceso y resultado; las medidas de equilibrio vigilan que una mejora no provoque efectos adversos no intencionados en otra área."),
                card("Según Choosing Wisely de la SHM, ¿cuál es el daño demostrado de solicitar biometrías y químicas diarias automáticas en pacientes estables?", "Aumenta la anemia iatrogénica adquirida en hospital, el malestar del paciente, los costos y las cascadas por falsos positivos sin mejorar mortalidad ni reingresos."),
                card("¿Qué caracteriza a una 'cascada diagnóstica' iniciada por una prueba de bajo valor?", "Un hallazgo ambiguo, incidental o falso positivo que desencadena estudios adicionales, procedimientos invasivos, ansiedad y complicaciones evitables."),
                card("¿Por qué el modelo de Cultura Justa (Just Culture) diferencia el error humano de la conducta de riesgo y la conducta temeraria?", "El error humano exige apoyo y rediseño sistémico; la conducta de riesgo requiere coaching y corregir incentivos; solo la conducta temeraria amerita sanción."),
                card("En el Análisis Causa-Raíz (ACR), ¿qué tipo de intervenciones correctivas poseen la mayor jerarquía de efectividad?", "Las funciones forzadas físicas o electrónicas, la automatización y la estandarización de procesos, muy por encima de capacitaciones o recordatorios."),
                card("¿Cuáles son las tres listas que deben contrastarse en una conciliación medicamentosa completa al alta hospitalaria?", "Medicación habitual previa al ingreso, medicación administrada durante la hospitalización y prescripción definitiva al egreso (explicitando altas, ajustes y suspensiones)."),
                card("¿En qué consiste la técnica de teach-back durante el proceso de alta hospitalaria segura?", "Pedir al paciente o cuidador que explique con sus propias palabras el esquema terapéutico y signos de alarma para confirmar comprensión real y corregir brechas."),
                card("¿Qué significa el principio de 'pending test ownership' en un resumen de alta de calidad?", "Documentar explícitamente todo estudio pendiente de resultado al egreso y asignar un médico responsable de revisarlo, interpretarlo y notificar al paciente."),
                card("¿Qué variables integran el índice LACE para predecir reingreso o muerte a 30 días y qué puntaje define alto riesgo?", "Length of stay (estancia), Acuity (ingreso urgente), Comorbidity (Charlson) y Emergency visits en 6 meses previos; LACE >=10 indica alto riesgo."),
                card("¿Qué variables clínicas y de laboratorio componen el puntaje HOSPITAL para riesgo de reingreso potencialmente evitable?", "Hemoglobina <12 g/dL, servicio de Oncología, Sodio <135 mEq/L, Procedimiento durante ingreso, tipo de Ingreso no electivo, número de Admisiones previas y estancia >=5 días (>=7 alto riesgo)."),
                card("¿Qué elemento clave del programa Project RED reduce hasta 30 % las visitas a urgencias y reingresos tras el egreso?", "La combinación de plan de alta comprensible, conciliación medicamentosa, cita ambulatoria programada <7 días y llamada telefónica estructurada a las 48–72 horas."),
            ],
            "preguntas": [
                preg(
                    "Un servicio de Medicina Interna implementa una iniciativa PDSA para eliminar órdenes automáticas de laboratorios diarios en pacientes estables. Además de medir número de flebotomías por paciente-día (proceso) y ahorro económico, ¿cuál de los siguientes es un indicador de EQUILIBRIO (balancing measure) esencial?",
                    [
                        "Número de sesiones educativas impartidas a los residentes sobre Choosing Wisely",
                        "Tasa de traslados no planeados a terapia intensiva o retraso en detección de lesión renal aguda",
                        "Porcentaje de residentes que firmaron la lista de asistencia al taller de alto valor",
                        "Cantidad de tubos de ensayo almacenados mensualmente en la farmacia central",
                    ],
                    1,
                    "Las medidas de equilibrio garantizan que la reducción de pruebas no genere daños colaterales como deterioro clínico inadvertido o traslados no planeados a UCI.",
                ),
                preg(
                    "De acuerdo con las recomendaciones Choosing Wisely de la Society of Hospital Medicine (SHM), ¿en cuál de los siguientes pacientes hospitalizados está plenamente justificada la solicitud de un urocultivo?",
                    [
                        "Adulto mayor asintomático con sonda Foley colocada hace 5 días y orina turbia de olor intenso",
                        "Mujer de 78 años hospitalizada por fractura de cadera con leucocituria en EGO rutinario sin fiebre ni disuria",
                        "Varón de 64 años con fiebre de 38.9 °C, escalofríos, dolor en flanco derecho y choque séptico sin otro foco aparente",
                        "Paciente diabética compensada que egresa hoy tras neumonía resuelta como 'control de egreso'",
                    ],
                    2,
                    "Solo síntomas urinarios focales o sepsis sin foco claro justifican urocultivo; estudiar orina turbia o piuria asintomática induce tratamiento inapropiado de bacteriuria asintomática.",
                ),
                preg(
                    "En un hospital de tercer nivel se busca desimplementar la solicitud rutinaria de pruebas de coagulación (TP/TTP) en pacientes sin hepatopatía, anticoagulación ni sangrado. ¿Qué estrategia de mejora tiene mayor evidencia de impacto sostenido?",
                    [
                        "Enviar un correo electrónico semestral recordando las guías de práctica clínica",
                        "Rediseñar los perfiles del expediente electrónico retirando TP/TTP por defecto y añadir un aviso clínico breve con auditoría y comparación anónima entre pares",
                        "Sancionar económicamente al médico interno que capture la orden sin consultar al adscrito",
                        "Colocar un póster informativo únicamente en la oficina de la dirección médica",
                    ],
                    1,
                    "Modificar la arquitectura de decisiones (defaults y nudges en EHR) combinado con auditoría y retroalimentación por pares supera ampliamente a la educación pasiva o medidas punitivas.",
                ),
                preg(
                    "Una residente de primer año administra por error 10 unidades de insulina rápida en lugar de insulina basal al paciente equivocado tras 28 horas de guardia, en un carro de medicamentos donde ambos frascos son visualmente idénticos y sin lectura de código de barras. Bajo el marco de Cultura Justa, ¿cuál es la respuesta institucional correcta?",
                    [
                        "Suspender definitivamente a la residente por conducta temeraria sin investigar el entorno",
                        "Ignorar el incidente si el paciente no desarrolló hipoglucemia sintomática",
                        "Brindar soporte emocional a la segunda víctima, reportar el evento y ejecutar un análisis causa-raíz para implantar almacenamiento diferenciado y verificación con código de barras",
                        "Reemplazar el reporte de incidentes por una amonestación verbal privada en pase de visita",
                    ],
                    2,
                    "Un error humano facilitado por fallas latentes del sistema exige apoyo al profesional involucrado y rediseño de barreras sistémicas, no castigo punitivo.",
                ),
                preg(
                    "Al preparar el egreso de un paciente de 71 años hospitalizado por exacerbación de EPOC e insuficiencia cardiaca, ¿qué práctica demuestra con mayor fiabilidad que comprendió su nuevo esquema de inhaladores y diuréticos?",
                    [
                        "Preguntar '¿le quedó todo claro?' y registrar 'sí' cuando asiente con la cabeza",
                        "Entregarle un folleto impreso de seis páginas con terminología técnica al salir por la puerta",
                        "Aplicar la técnica teach-back pidiéndole que demuestre el uso del inhalador y explique con sus palabras dosis y signos de alarma",
                        "Indicarle que consulte en internet los efectos adversos de furosemida si tiene dudas",
                    ],
                    2,
                    "El teach-back comprueba comprensión activa y permite corregir malentendidos en tiempo real; preguntar '¿entendió?' suele generar respuestas afirmativas por cortesía.",
                ),
                preg(
                    "Un varón de 65 años es dado de alta tras 7 días de hospitalización urgente por insuficiencia cardiaca descompensada (Charlson 4, dos visitas previas a urgencias en 5 meses, Hb 11.2 g/dL, Na 132 mEq/L). Al calcular LACE obtiene 15 puntos. ¿Qué acción prioritaria deriva de este hallazgo?",
                    [
                        "Prolongar innecesariamente la hospitalización 10 días más hasta normalizar la hemoglobina",
                        "Activar un paquete de transición de alta intensidad: conciliación verificada, acceso garantizado a fármacos, llamada telefónica a 48–72 h y cita presencial <7 días",
                        "Diferir su primera consulta de seguimiento a 3 meses porque ya fue valorado en piso",
                        "Suspender betabloqueador y antagonista mineralocorticoide para simplificar la receta",
                    ],
                    1,
                    "Un LACE >=10 identifica alto riesgo de reingreso a 30 días y justifica concentrar recursos de transición (llamada temprana, seguimiento <7 días y apoyo de farmacia/trabajo social).",
                ),
                preg(
                    "Un paciente egresa con una biopsia ganglionar y un hemocultivo aún pendientes de reporte definitivo. Según los estándares de transición segura de cuidados, ¿qué debe quedar garantizado en la nota de egreso?",
                    [
                        "No mencionar los estudios pendientes para evitar ansiedad innecesaria al paciente",
                        "Dejar a criterio del paciente llamar al laboratorio cada semana hasta obtener el informe",
                        "Listar explícitamente los estudios pendientes, asignar un médico responsable de su seguimiento (pending test ownership) y acordar vía de contacto con el paciente",
                        "Retrasar indefinidamente el alta administrativa aunque el paciente esté estable y sin necesidad hospitalaria",
                    ],
                    2,
                    "La omisión de estudios pendientes al alta es una causa mayor de daño prevenible y litigio; asignar responsabilidad explícita y trazable cierra esta brecha de seguridad.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones ejemplifica con mayor precisión el concepto de sobrediagnóstico con cascada diagnóstica en Medicina Interna?",
                    [
                        "Realizar angio-TC pulmonar en un paciente con Wells alto, taquicardia e hipoxemia aguda",
                        "Solicitar una TC abdominal de rutina por dispepsia leve en un adulto joven sano, hallar un incidentaloma suprarrenal de 1.1 cm y desencadenar múltiples estudios hormonales y biopsias innecesarias",
                        "Practicar hemocultivos pareados antes de iniciar antibióticos en sospecha de endocarditis infecciosa",
                        "Determinar troponina ultrasensible seriada en un paciente con dolor torácico opresivo típico y cambios del segmento ST",
                    ],
                    1,
                    "Una imagen sin indicación clínica descubre hallazgos incidentales inocuos que arrastran pruebas, ansiedad y procedimientos invasivos sin beneficio para el paciente.",
                ),
            ],
            "caso": {
                "titulo": "Liderazgo R3: transformando una sala con sobrediagnóstico y reingresos altos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Asumes la jefatura de piso como R3 en una sala de Medicina Interna. Al revisar las métricas del trimestre, observas un gasto excesivo en laboratorios diarios repetitivos (92 % de pacientes estables con BH y QS diarias), 4 casos recientes de infección por C. difficile y una tasa de reingreso a 30 días de 24 % en insuficiencia cardiaca. ¿Cuál es tu primer paso metodológico para liderar una intervención de calidad?",
                        "opciones": [
                            {"t": "Emitir un memorándum prohibiendo cualquier laboratorio después del día 2 bajo amenaza de reporte disciplinario", "ok": False, "ir": "n1", "fb": "Prohibiciones rígidas y punitivas comprometen la seguridad del paciente, fomentan resistencia y carecen de base en ciencia de la mejora."},
                            {"t": "Definir una meta SMART mediante ciclo PDSA, establecer indicadores de proceso, resultado y equilibrio, y rediseñar las órdenes por defecto junto con el equipo interdisciplinario", "ok": True, "ir": "n2", "fb": "Excelente liderazgo de calidad: aplicas metodología PDSA con métricas de seguridad (equilibrio) y rediseño sistémico colaborativo."},
                            {"t": "Limitar el proyecto a dar una clase teórica única de 20 minutos sobre Choosing Wisely sin medir indicadores", "ok": False, "ir": "n1", "fb": "La educación aislada sin retroalimentación ni cambios en el flujo de trabajo produce efectos mínimos y transitorios."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante el pase de visita, el R1 presenta a una paciente de 76 años ingresada por neumonía adquirida en la comunidad que lleva 72 horas afebril, sin oxígeno y tolerando vía oral. Tiene ordenados biometría diaria, omeprazol IV profiláctico, telemetría continua 'por edad' y urocultivo por orina concentrada sin síntomas urinarios. ¿Qué conducta basada en valor modelas frente al equipo?",
                        "opciones": [
                            {"t": "Mantener todo igual hasta el día del alta para 'estar cubiertos médico-legalmente'", "ok": False, "ir": "n2", "fb": "La medicina defensiva contradice Choosing Wisely y expone a la paciente a anemia, C. difficile, fatiga de alarmas y antibióticos innecesarios."},
                            {"t": "Suspender laboratorios diarios automáticos, retirar telemetría sin indicación AHA, cancelar el urocultivo en ausencia de síntomas urinarios y suspender omeprazol IV sin criterios de profilaxis", "ok": True, "ir": "n3", "fb": "Aplicación ejemplar de Choosing Wisely (SHM): reduces cuatro fuentes directas de iatrogenia y enseñas razonamiento de alto valor al R1."},
                            {"t": "Dejar únicamente el urocultivo y el omeprazol IV para prevenir complicaciones silenciosas", "ok": False, "ir": "n2", "fb": "Ambos son prácticas de bajo valor en esta paciente: inducen tratamiento de bacteriuria asintomática y elevan el riesgo de C. difficile."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente planeas el egreso de otro paciente de 69 años con insuficiencia cardiaca FEVI 28 %, estancia de 6 días, 2 hospitalizaciones previas en 4 meses y sodio de 133 mEq/L (LACE 14). Vive con su esposa de 70 años y tiene pendiente un resultado de ferritina y saturación de transferrina. ¿Cómo blindas su alta hospitalaria?",
                        "opciones": [
                            {"t": "Entregar receta rápida al familiar y citarlo en consulta externa general dentro de 8 semanas", "ok": False, "ir": "n3", "fb": "Insuficiente para un paciente con LACE 14: el riesgo de reingreso en los primeros 14 días es altísimo sin transición estructurada."},
                            {"t": "Aplicar Project RED: conciliación de 3 listas, teach-back con paciente y esposa, responsable explícito del perfil de hierro pendiente, asegurar surtimiento de fármacos, llamada en 48–72 h y cita en clínica de IC <7 días", "ok": True, "ir": "fin", "fb": "Transición impecable: integras conciliación, verificación activa, seguimiento de estudios pendientes y soporte temprano ajustado al riesgo."},
                            {"t": "Suspender los diuréticos y betabloqueadores al alta para evitar hipotensión en casa", "ok": False, "ir": "n3", "fb": "Suspender terapia descongestiva y modificadora de enfermedad precipita descompensación rápida y reingreso evitable."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. Integraste metodología PDSA, desimplementación bajo Choosing Wisely y transición segura basada en Project RED y LACE, demostrando liderazgo asistencial de nivel R3.",
                    },
                },
            },
            "guias": [
                {"nombre": "Society of Hospital Medicine (SHM) — Choosing Wisely: Adult Hospital Medicine Recommendations", "anio": 2023, "url": "https://www.hospitalmedicine.org/clinical-topics/choosing-wisely/"},
                {"nombre": "AHRQ — Re-Engineered Discharge (Project RED) Toolkit", "anio": 2023, "url": "https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html"},
                {"nombre": "American College of Physicians (ACP) — High Value Care Curriculum & Clinical Guidelines", "anio": 2024, "url": "https://www.acponline.org/clinical-information/high-value-care"},
                {"nombre": "Institute for Healthcare Improvement (IHI) — Science of Improvement & PDSA Cycles", "anio": 2024, "url": "https://www.ihi.org/resources/how-to-improve"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 2: Bioética clínica avanzada
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b7-bioetica-clinica-avanzada",
            "numero": 2,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Bioética clínica avanzada",
            "subtitulo": "Adecuación del esfuerzo terapéutico, evaluación de capacidad y rechazo de tratamiento, voluntad anticipada y comités hospitalarios de bioética",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Criterios de Appelbaum, adecuación del esfuerzo terapéutico, Ley de Voluntad Anticipada, método deliberativo de Diego Gracia y CHB (CONBIOÉTICA)",
            "preguntaInicial": "Un varón de 64 años con cirrosis Child-Pugh C y carcinoma hepatocelular irresecable, lúcido y orientado, rechaza la transfusión de concentrados eritrocitarios y la intubación orotraqueal, pero su familia exige 'hacer absolutamente todo' si pierde el conocimiento: ¿cómo evalúas su capacidad, fundamentas éticamente y legalmente su decisión y conduces el conflicto con la familia?",
            "resumen": {
                "intro": "En la medicina interna avanzada, las decisiones más difíciles rara vez dependen de la falta de tecnología, sino de definir qué intervenciones resultan proporcionales, éticamente justificables y coherentes con los valores del paciente. El residente R3 enfrenta cotidianamente rechazos de tratamientos vitales, límites del soporte orgánico en enfermedades crónicas terminales, conflictos familiares agudos y solicitudes de intervención al Comité Hospitalario de Bioética. Esta lección ofrece herramientas deliberativas, clínicas y jurídicas rigurosas para ejercer una bioética práctica centrada en la dignidad humana.",
                "secciones": [
                    {
                        "titulo": "1. Principialismo avanzado, cuatro cuadrantes y método deliberativo",
                        "rotulos": [
                            "Ponderación de principios",
                            "Cuadrantes de Jonsen",
                            "Deliberación de Diego Gracia",
                            "Cursos intermedios",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-bioetica-avanzada",
                            "Pilares de la bioética clínica avanzada: capacidad de decisión, rechazo informado, adecuación terapéutica y marco legal en México.",
                        ),
                        "puntos": [
                            "El principialismo de Beauchamp y Childress —autonomía, beneficencia, no maleficencia y justicia— establece deberes prima facie: ninguno prevalece automáticamente en abstracto, sino que se especifican y ponderan según los hechos concretos del caso. Cuando el respeto a la autonomía choca con la beneficencia clínica, el internista evita intuiciones personales o paternalismo mediante un análisis estructurado que articula hechos médicos y valores en tensión.",
                            "El método de los cuatro cuadrantes de Jonsen, Siegler y Winslade ordena el análisis clínico de piso en cuatro matrices complementarias: indicaciones médicas (diagnóstico, pronóstico y probabilidad de éxito terapéutico), preferencias del paciente (capacidad, valores expresados y directrices previas), calidad de vida (perspectiva subjetiva del propio enfermo, evitando sesgos del observador) y rasgos contextuales (dinámica familiar, marco legal, recursos institucionales y conflictos de interés).",
                            "En dilemas complejos de alta incertidumbre, el método deliberativo de Diego Gracia aporta rigor superior al evitar soluciones dicotómicas rígidas. Inicia estableciendo hechos clínicos y psicosociales precisos, identifica el problema moral central y los valores en conflicto, y explora deliberadamente no solo cursos extremos sino cursos intermedios, donde suelen preservarse simultáneamente la mayor cantidad posible de valores en juego.",
                            "Una vez seleccionado el curso óptimo, el método deliberativo exige someterlo a tres pruebas de consistencia crítica: prueba de legalidad (¿se ajusta al marco normativo vigente?), prueba de publicidad (¿puede defenderse racionalmente ante pares y sociedad?) y prueba de temporalidad (¿mantendríamos esta misma decisión con mayor tiempo para reflexionar?). Esta disciplina protege contra decisiones impulsivas en guardias nocturnas bajo presión emocional.",
                        ],
                    },
                    {
                        "titulo": "2. Evaluación de capacidad y rechazo de tratamiento por el paciente competente",
                        "rotulos": [
                            "Capacidad frente a competencia",
                            "Criterios de Appelbaum",
                            "Escala móvil de riesgo",
                            "Rechazo informado",
                        ],
                        "puntos": [
                            "Es indispensable diferenciar competencia legal —determinación judicial sobre el estatus jurídico general de una persona— de capacidad de toma de decisiones médicas, que evalúa cualquier clínico para una decisión específica en un momento determinado. Un paciente con depresión moderada, deterioro cognitivo leve o esquizofrenia controlada puede conservar plena capacidad para un procedimiento concreto, mientras que un delirium fluctuante la altera transitoriamente.",
                            "El estándar clínico universal para evaluar capacidad son los cuatro criterios de Appelbaum: 1) Comprensión (entender la información médica relevante sobre diagnóstico, opciones y riesgos); 2) Apreciación (reconocer cómo esa información y sus consecuencias se aplican a su propia situación personal); 3) Razonamiento (comparar alternativas lógicamente según sus valores); y 4) Expresión de una elección clara y estable. Todo hallazgo debe quedar documentado textualmente.",
                            "La evaluación de capacidad opera bajo un modelo de escala móvil (sliding scale): a mayor gravedad e irreversibilidad de las consecuencias —por ejemplo, rechazar antibióticos en choque séptico o una transfusión vital frente a aceptar una venopunción—, mayor rigor de certeza clínica se exige en los cuatro criterios de Appelbaum. Sin embargo, discrepar con la recomendación médica jamás equivale por sí solo a incapacidad mental.",
                            "Cuando un adulto con capacidad demostrada rechaza libre e informadamente un tratamiento potencialmente salvador —como hemoderivados en un paciente testigo de Jehová o inicio de hemodiálisis crónica—, el deber ético y legal es respetar su decisión sin coacción ni abandono. El médico descarta causas reversibles de confusión, ofrece alternativas compatibles (ahorro sanguíneo o manejo renal conservador), garantiza alivio sintomático integral y documenta el rechazo firmado con testigos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 52 años con leucemia mieloide aguda, orientada y sin delirium, rechaza transfusión de sangre por convicciones religiosas; explica correctamente que sin ella puede morir por hemorragia, reconoce que aplica a su caso y pide soporte con eritropoyetina, ácido tranexámico y cuidados paliativos. Su hermano exige transfundirla 'porque no está pensando bien'. ¿Cómo procedes?",
                            "respuesta": "Cumple los cuatro criterios de Appelbaum (comprensión, apreciación, razonamiento y elección estable); por tanto es capaz. Debes respetar su rechazo autónomo, documentar detalladamente la evaluación de capacidad y el consentimiento de rechazo con testigos, implementar alternativas sin hemoderivados y garantizar control sintomático sin acceder a la presión familiar.",
                        },
                    },
                    {
                        "titulo": "3. Adecuación del esfuerzo terapéutico (AET), futilidad y doble efecto",
                        "rotulos": [
                            "AET y proporcionalidad",
                            "Futilidad clínica",
                            "No instaurar frente a retirar",
                            "Sedación paliativa",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-bioetica-comite",
                            "Deliberación ética estructurada, cuadrantes de Jonsen, comunicación REMAP y funciones del Comité Hospitalario de Bioética.",
                        ),
                        "puntos": [
                            "La Adecuación del Esfuerzo Terapéutico (AET) —término preferido frente a 'limitación', porque no limita el cuidado sino que lo ajusta proporcionalmente a las metas del paciente— consiste en no instaurar o retirar soportes vitales desproporcionados incapaces de alcanzar un objetivo clínico significativo. Adecuar el esfuerzo jamás significa abandonar al enfermo: implica intensificar el control de dolor, disnea, delirium terminal y acompañamiento emocional y espiritual.",
                            "La futilidad terapéutica se diferencia en futilidad fisiológica estricta (intervención biológicamente incapaz de lograr su efecto, como continuar compresiones torácicas tras asistolia refractaria prolongada) y tratamiento potencialmente inapropiado o desproporcionado, donde existe efecto fisiológico parcial —mantener presión arterial con tres vasopresores en falla multiorgánica irreversible— pero nula probabilidad razonable de sobrevivir fuera de cuidados intensivos ni recuperar una vida aceptable.",
                            "Existe consenso bioético y jurídico consolidado de que no instaurar (withholding) y retirar (withdrawing) un soporte vital desproporcionado son moralmente equivalentes. Aunque retirar ventilación mecánica o vasopresores genera mayor carga emocional para el médico, negar esta equivalencia produce un daño paradójico: desalienta ofrecer pruebas terapéuticas acotadas en el tiempo (time-limited trials) por temor a no poder suspenderlas ante el fracaso.",
                            "Cuando un paciente en fase terminal presenta un síntoma refractario intolerable —disnea incoercible, dolor intratable o delirium agitado terminal— resulta éticamente lícito administrar sedación paliativa proporcional con midazolam u opioides titulados al confort. Se sustenta en la doctrina del doble efecto y se distingue radicalmente de la eutanasia por intención (aliviar sufrimiento, no causar muerte), método (dosis proporcionales) y resultado evaluado (control del malestar).",
                        ],
                        "ejercicio": {
                            "pregunta": "En terapia intermedia, un paciente de 79 años con fibrosis pulmonar terminal y choque séptico lleva 72 horas en una prueba terapéutica acotada con ventilación no invasiva y norepinefrina en ascenso, con lactato de 9 mmol/L y anuria. Un compañero dice que 'ya no podemos retirar la norepinefrina porque sería eutanasia'. ¿Qué argumento bioético aclara el error?",
                            "respuesta": "No iniciar y retirar soporte vital desproporcionado son éticamente equivalentes: la causa de la muerte es la enfermedad subyacente irreversible, no la suspensión de una medida fútil. Retirar el vasopresor en una prueba terapéutica fallida constituye adecuación del esfuerzo terapéutico acompañada de cuidados paliativos activos, nunca eutanasia.",
                        },
                    },
                    {
                        "titulo": "4. Voluntad anticipada, marco legal en México y toma de decisiones subrogada",
                        "rotulos": [
                            "LGS Art. 166 Bis y NOM-011",
                            "Voluntad anticipada en México",
                            "Juicio sustituto",
                            "Estándar del mejor interés",
                        ],
                        "puntos": [
                            "En México, la reforma a la Ley General de Salud (Título Octavo Bis, artículos 166 Bis a 166 Bis 21) y la Norma Oficial Mexicana NOM-011-SSA3-2014 garantizan el derecho de todo paciente en situación terminal a recibir cuidados paliativos integrales, rechazar la obstinación terapéutica y suspender medidas extraordinarias que solo prolonguen la agonía, prohibiendo expresamente la eutanasia y el suicidio asistido.",
                            "La Ley de Voluntad Anticipada (vigente en Ciudad de México y más de una docena de entidades federativas) permite que una persona capaz manifieste anticipadamente su negativa a medios o tratamientos que prolonguen artificialmente la vida en etapa terminal, mediante documento ante notario público o formato hospitalario suscrito ante dos testigos, designando además un representante para vigilar su cumplimiento.",
                            "Cuando el paciente carece de capacidad sin directriz anticipada aplicable al escenario actual, las decisiones con el representante legal o familiar subrogado siguen una jerarquía estricta: primero el estándar de juicio sustituto (substituted judgment), que no pregunta '¿qué haría la familia por sí misma?', sino '¿qué habría elegido este paciente concreto según sus valores, conversaciones previas y biografía?'.",
                            "Solo cuando se desconocen por completo los valores previos del paciente incapaz se recurre al estándar del mejor interés, ponderando beneficios y cargas objetivos que una persona razonable aceptaría. Al redactar órdenes de no reanimación (ONR/DNR), el R3 especifica claramente qué tratamientos permanecen activos (antibióticos, analgesia, hidratación de confort) para evitar confundirlas con retiro total de atención.",
                        ],
                    },
                    {
                        "titulo": "5. Comités Hospitalarios de Bioética (CHB): estructura, funciones y consulta",
                        "rotulos": [
                            "Marco CONBIOÉTICA",
                            "Integración multidisciplinaria",
                            "Funciones consultiva y educativa",
                            "CHB frente a CEI",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Brújula deliberativa, proporcionalidad terapéutica y diálogo clínico con paciente y familia en decisiones de bioética avanzada y consulta al CHB.",
                        ),
                        "puntos": [
                            "Conforme al artículo 41 Bis de la Ley General de Salud y las Guías Nacionales de la Comisión Nacional de Bioética (CONBIOÉTICA), todo hospital con internamiento de alta complejidad debe contar con un Comité Hospitalario de Bioética (CHB) registrado y autónomo. Su finalidad es brindar un espacio plural, laico y sistemático de reflexión ante conflictos de valores propios de la práctica asistencial cotidiana.",
                            "Para garantizar pluralidad real y evitar sesgos corporativos, el CHB se integra multidisciplinariamente con profesionales de salud de diversas especialidades, personal de enfermería, trabajo social, psicología, derecho o filosofía/bioética y al menos un representante de la comunidad sin relación laboral clínica directa. Sus deliberaciones protegen estrictamente la confidencialidad del expediente y la identidad de pacientes y clínicos.",
                            "El CHB cumple tres funciones sustantivas: función consultiva (emitir recomendaciones razonadas ante casos clínicos conflictivos a solicitud del equipo médico, paciente o familia), función orientadora (proponer lineamientos institucionales sobre voluntad anticipada, AET, donación de órganos o asignación de recursos) y función educativa (capacitar al personal). Sus dictámenes son consultivos: no sustituyen la responsabilidad legal del tratante ni tienen carácter punitivo.",
                            "El internista R3 no debe confundir el Comité Hospitalario de Bioética (CHB) con el Comité de Ética en Investigación (CEI): mientras el CHB atiende dilemas de la práctica asistencial clínica, el CEI evalúa exclusivamente protocolos de investigación en seres humanos, balance riesgo-beneficio y consentimientos informados de estudio. Interconsultar oportunamente al CHB ante desacuerdos persistentes sobre futilidad desescala tensiones y previene conflictos judiciales.",
                        ],
                    },
                    {
                        "titulo": "6. Comunicación de metas de cuidado, objeción de conciencia y distrés moral",
                        "rotulos": [
                            "Protocolo REMAP",
                            "Juntas familiares efectivas",
                            "Límites de objeción de conciencia",
                            "Prevención de distrés moral",
                        ],
                        "puntos": [
                            "Muchos conflictos etiquetados como 'familias difíciles' surgen en realidad de comunicación fragmentada o tardía del pronóstico. El protocolo REMAP (VitalTalk) ofrece una hoja de ruta estructurada para metas de cuidado: Reencuadrar la situación cuando cambia el estado clínico, Esperar y validar emociones con empatía antes de argumentar, Mapear valores esenciales del paciente, Alinearse con ellos y Proponer un plan médico concreto congruente.",
                            "Conducir una junta familiar de alto impacto exige preparación previa con todo el equipo (medicina interna, enfermería, cuidados paliativos y trabajo social) para hablar con una sola voz y evitar contradicciones. Se utiliza 'preguntar-decir-preguntar', silencios terapéuticos y se evita la pregunta abrumadora '¿quiere que hagamos todo?' —que culpa a los familiares—, sustituyéndola por recomendaciones clínicas responsables basadas en los valores del enfermo.",
                            "La objeción de conciencia permite a un médico abstenerse individualmente de un procedimiento contrario a sus convicciones morales profundas, pero nunca es absoluta ni institucional. Sus tres límites obligatorios son: notificar oportunamente garantizando referencia efectiva a otro profesional no objetor, no discriminar ni vulnerar derechos humanos y jamás invocarla ante urgencia con peligro inmediato para la vida o salud.",
                            "El distrés moral aparece cuando residentes o personal de enfermería reconocen el curso éticamente correcto —priorizar confort en un paciente agónico— pero restricciones jerárquicas, presiones familiares o burocracia impiden actuar en consecuencia. Reconocerlo abiertamente, celebrar breves debriefings éticos tras fallecimientos complejos e integrar al equipo interprofesional en decisiones de AET protege la salud mental y previene el agotamiento emocional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz rápida de bioética clínica avanzada y marco normativo en México",
                    "columnas": ["Escenario clínico", "Estándar ético / legal", "Conducta recomendada del R3"],
                    "filas": [
                        ["Rechazo de tratamiento vital", "4 criterios de Appelbaum + escala móvil", "Evaluar capacidad específica, descartar delirium, respetar autonomía y ofrecer alternativas"],
                        ["Soporte vital desproporcionado", "AET: withholding = withdrawing", "Proponer prueba terapéutica acotada o retiro con cuidados paliativos intensivos"],
                        ["Síntoma refractario terminal", "Doctrina del doble efecto", "Titular sedación paliativa proporcional al sufrimiento con registro y consentimiento"],
                        ["Paciente incapaz sin directriz", "Juicio sustituto -> Mejor interés", "Indagar valores biográficos previos con subrogado; evitar preguntar '¿hacemos todo?'"],
                        ["Conflicto persistente en piso", "CHB (CONBIOÉTICA) + método deliberativo", "Solicitar consulta consultiva multidisciplinaria; no confundir con CEI ni tribunal punitivo"],
                    ],
                },
                "banderas_rojas": [
                    "Asumir automáticamente que un paciente carece de capacidad solo porque rechaza una intervención recomendada por el equipo médico.",
                    "Confundir una orden de no reanimación (ONR) o la adecuación del esfuerzo terapéutico con abandono clínico, suspendiendo analgesia, hidratación de confort o seguimiento diario.",
                    "Trasladar a la familia la decisión técnica aislada preguntando '¿quiere que lo intubemos si se agrava?' sin explicar pronóstico real ni emitir una recomendación médica centrada en valores.",
                    "Invocar objeción de conciencia en una urgencia vital inmediata o negarse a referir oportunamente al paciente a un profesional no objetor.",
                ],
                "perlas": [
                    "La capacidad de decisión médica es específica para una decisión y un momento: siempre debe evaluarse y documentarse con los cuatro criterios de Appelbaum.",
                    "No iniciar un soporte vital fútil y retirarlo tras comprobar fracaso en una prueba terapéutica acotada poseen exactamente el mismo estatus ético y jurídico.",
                    "La sedación paliativa proporcional busca aliviar un síntoma refractario al final de la vida y difiere por intención, método y resultado de la eutanasia.",
                    "El método deliberativo de Diego Gracia enseña que los mejores desenlaces éticos suelen habitar en los cursos intermedios, no en posturas extremas polarizadas.",
                    "El Comité Hospitalario de Bioética es consultivo, multidisciplinario y no punitivo; interconsultarlo temprano previene la escalada del conflicto y el distrés moral.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección profundizaremos en la bioética clínica avanzada del internista R3: cómo deliberar en dilemas complejos, evaluar capacidad con rigor, fundamentar la adecuación del esfuerzo terapéutico, aplicar el marco legal mexicano de voluntad anticipada y colaborar con el Comité Hospitalario de Bioética.",
                "puentes": [
                    "Empecemos revisando cómo el principialismo ponderado, los cuatro cuadrantes de Jonsen y el método deliberativo de Diego Gracia estructuran decisiones difíciles.",
                    "Ahora precisemos la diferencia entre competencia legal y capacidad clínica con los cuatro criterios de Appelbaum ante el rechazo informado de tratamientos vitales.",
                    "Analicemos la adecuación del esfuerzo terapéutico, el concepto de futilidad, la equivalencia entre no instaurar y retirar soporte y la doctrina del doble efecto.",
                    "Revisemos la legislación mexicana vigente —Ley General de Salud artículo 166 Bis, NOM-011 y voluntad anticipada— junto con la jerarquía de decisiones subrogadas.",
                    "Conozcamos la integración, el alcance consultivo y las diferencias clave entre el Comité Hospitalario de Bioética y el Comité de Ética en Investigación.",
                    "Cerremos dominando la comunicación de metas de cuidado con REMAP, los límites de la objeción de conciencia y la prevención del distrés moral en tu equipo.",
                ],
                "cierre": "La excelencia clínica del R3 une ciencia impecable con deliberación moral sólida: respetar la autonomía, evitar la obstinación terapéutica y aliviar el sufrimiento con compasión y respaldo jurídico.",
            },
            "tarjetas": [
                card("¿Cuáles son los cuatro criterios clínicos de Appelbaum para evaluar la capacidad de toma de decisiones médicas?", "Comprensión de la información, apreciación de sus consecuencias en sí mismo, razonamiento lógico entre alternativas y expresión de una elección estable."),
                card("¿Cómo opera el modelo de 'escala móvil' (sliding scale) al evaluar la capacidad de un paciente?", "A mayor gravedad e irreversibilidad del riesgo de la decisión (ej. rechazar un tratamiento vital), mayor rigor de verificación se exige en los cuatro criterios de Appelbaum."),
                card("¿Qué cuatro dominios ordena el método de los cuatro cuadrantes de Jonsen, Siegler y Winslade?", "Indicaciones médicas, preferencias del paciente, calidad de vida y rasgos contextuales (familia, marco legal, economía y recursos)."),
                card("En el método deliberativo de Diego Gracia, ¿cuáles son las tres pruebas de consistencia que debe superar el curso óptimo de acción?", "Prueba de legalidad, prueba de publicidad (defendible públicamente con razones) y prueba de temporalidad (sostenible tras mayor reflexión)."),
                card("¿Por qué se prefiere el término 'Adecuación del Esfuerzo Terapéutico (AET)' frente a 'limitación del esfuerzo terapéutico'?", "Porque enfatiza que el cuidado no se retira ni se limita, sino que se reorienta proporcionalmente hacia objetivos realistas y control sintomático intensivo."),
                card("¿Cuál es la relación ética entre no instaurar (withholding) y retirar (withdrawing) un soporte vital desproporcionado?", "Son moralmente equivalentes; reconocer esta equivalencia permite realizar pruebas terapéuticas acotadas en el tiempo (time-limited trials) sin temor a la obstinación."),
                card("¿Qué distingue éticamente a la sedación paliativa proporcional de la eutanasia bajo la doctrina del doble efecto?", "La sedación paliativa tiene como intención aliviar un síntoma refractario con dosis tituladas al confort (no causar muerte), mientras que en la eutanasia la muerte es el fin o medio buscado."),
                card("¿Cuál es la jerarquía ética para la toma de decisiones en un paciente hospitalizado que ha perdido la capacidad?", "1) Directriz o voluntad anticipada válida; 2) estándar de juicio sustituto (qué habría elegido el paciente según sus valores); 3) estándar del mejor interés si se desconocen sus valores."),
                card("¿Qué garantiza el Título Octavo Bis (Art. 166 Bis) de la Ley General de Salud y la NOM-011-SSA3-2014 en México?", "El derecho a cuidados paliativos integrales en enfermedad terminal, la suspensión de medidas extraordinarias u obstinación terapéutica y el alivio del sufrimiento, prohibiendo eutanasia."),
                card("¿Cuáles son las tres funciones sustantivas del Comité Hospitalario de Bioética (CHB) según CONBIOÉTICA y cuál es su carácter?", "Funciones consultiva, orientadora y educativa; es multidisciplinario, autónomo, no punitivo y sus recomendaciones son consultivas (no sustituyen la responsabilidad legal del tratante)."),
                card("¿Qué pasos estructuran el protocolo REMAP (VitalTalk) para conversaciones sobre metas de cuidado en enfermedad avanzada?", "Reencuadrar la situación clínica, Esperar/validar emociones, Mapear valores del paciente, Alinearse con sus valores y Proponer un plan terapéutico congruente."),
                card("¿Cuáles son los límites éticos y legales obligatorios de la objeción de conciencia médica?", "Es individual (no institucional), requiere referencia oportuna a un profesional no objetor, no debe discriminar y jamás aplica ante urgencias con riesgo vital inmediato."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 58 años con enfermedad renal crónica estadio 5, plenamente consciente, sin delirium ni depresión mayor, rechaza iniciar hemodiálisis pese a comprender que fallecerá en semanas por uremia; argumenta de manera coherente que prioriza calidad de vida en casa con su familia y solicita manejo conservador paliativo. ¿Cuál es la evaluación y conducta correcta?",
                    [
                        "Solicitar una declaración judicial de interdicción porque rechazar un tratamiento vital prueba incapacidad mental",
                        "Documentar el cumplimiento de los 4 criterios de Appelbaum, respetar su rechazo informado, iniciar manejo renal conservador y referir a cuidados paliativos",
                        "Esperar a que desarrolle encefalopatía urémica para pedir consentimiento de diálisis a su hijo",
                        "Darle el alta voluntaria sin seguimiento ni medicamentos para deslindar responsabilidad",
                    ],
                    1,
                    "Discrepar con la recomendación médica no implica incapacidad; si satisface los cuatro criterios de Appelbaum, debe respetarse su autonomía asegurando cuidados paliativos activos.",
                ),
                preg(
                    "Una paciente de 82 años con demencia avanzada en estadio terminal ingresa con neumonía aspirativa e insuficiencia respiratoria. No dejó documento de voluntad anticipada, pero durante años expresó reiteradamente a sus hijas que jamás desearía permanecer conectada a un ventilador ni con sonda de alimentación. ¿Qué estándar ético debe guiar a las hijas en la junta familiar?",
                    [
                        "Estándar de juicio sustituto, decidiendo conforme a los valores y deseos previamente expresados por la paciente",
                        "Estándar de beneficencia paternalista absoluta, priorizando prolongar la función biológica a toda costa",
                        "Estándar de justicia distributiva por edad cronológica exclusivamente",
                        "Preferencia personal de la hija mayor aunque contradiga lo expresado por su madre",
                    ],
                    0,
                    "El juicio sustituto exige reconstruir la decisión que habría tomado la propia paciente a partir de sus valores biográficos y manifestaciones previas.",
                ),
                preg(
                    "Un paciente con cáncer pancreático metastásico en fase agónica presenta disnea severa y agitación terminal refractaria a dosis óptimas de morfina, oxígeno y haloperidol. El equipo decide iniciar infusión titulada de midazolam hasta lograr confort tranquilo (RASS -3/-4), explicando a la familia que el objetivo es aliviar el sufrimiento aunque pueda coexistir mínimo riesgo de acortamiento vital. ¿Qué principio ético respalda esta intervención?",
                    [
                        "Futilidad fisiológica absoluta",
                        "Doctrina del doble efecto aplicada a la sedación paliativa proporcional",
                        "Obstinación terapéutica justificada",
                        "Consentimiento presunto de emergencia quirúrgica",
                    ],
                    1,
                    "La sedación paliativa ante síntomas refractarios al final de la vida es lícita bajo el doble efecto: la acción es buena, la intención es aliviar sufrimiento y las dosis son proporcionales.",
                ),
                preg(
                    "Tras 96 horas de prueba terapéutica acotada en UCI, un varón de 74 años con cirrosis avanzada y falla multiorgánica de 4 sistemas empeora con lactato ascendente pese a tres vasopresores. Un residente argumenta que 'no haber iniciado vasopresores habría sido correcto, pero retirarlos ahora es moralmente inaceptable'. ¿Cuál es la postura de la bioética clínica contemporánea?",
                    [
                        "El residente tiene razón: una vez iniciado cualquier soporte vital nunca puede retirarse legalmente",
                        "No instaurar (withholding) y retirar (withdrawing) un tratamiento desproporcionado son éticamente equivalentes",
                        "Solo un juez penal puede autorizar el retiro de vasopresores en insuficiencia hepática",
                        "Se debe mantener la dosis actual indefinidamente sin escalar ni retirar para evitar dilemas",
                    ],
                    1,
                    "La equivalencia ética entre no instaurar y retirar soportes fútiles es un consenso central de la bioética clínica que hace posibles las pruebas terapéuticas acotadas.",
                ),
                preg(
                    "Durante una hospitalización surge un desacuerdo severo entre el equipo médico y tres hijos con posturas opuestas sobre retirar la nutrición parenteral en una paciente en estado vegetativo persistente de 2 años. ¿Cuál es la intervención institucional más apropiada respecto al Comité Hospitalario de Bioética (CHB)?",
                    [
                        "Solicitar una consulta al CHB para deliberación multidisciplinaria y emisión de recomendaciones consultivas no punitivas",
                        "Enviar el caso al Comité de Ética en Investigación (CEI) para que dicte una sanción a la familia",
                        "Pedir al CHB que firme las órdenes médicas en sustitución del médico tratante",
                        "Evitar consultar al CHB porque solo atiende protocolos de ensayos clínicos con fármacos",
                    ],
                    0,
                    "El CHB (distinto del CEI) brinda análisis deliberativo plural y recomendaciones consultivas que orientan la resolución de conflictos sin reemplazar la responsabilidad clínica del tratante.",
                ),
                preg(
                    "En una junta familiar por deterioro rápido de un paciente con insuficiencia cardiaca refractaria, la esposa pregunta entre lágrimas: '¿Significa que se están rindiendo con él?'. Aplicando el protocolo REMAP, ¿cuál es la respuesta más terapéutica?",
                    [
                        "Responder inmediatamente con estadísticas de mortalidad a 30 días para que acepte la orden de no reanimación",
                        "Validar su emoción ('veo cuánto lo ama y lo difícil que es escuchar esto'), reafirmar que nunca lo abandonarán y mapear qué es lo más importante para él en esta etapa",
                        "Preguntar directamente '¿entonces quiere que le demos masaje cardiaco y lo intubemos si hace paro?'",
                        "Dar por terminada la junta y delegar la conversación al trabajador social al día siguiente",
                    ],
                    1,
                    "El paso E (Esperar y responder a la emoción) antes de entregar datos técnicos y pasar a M (Mapear valores) construye alianza terapéutica y evita respuestas defensivas.",
                ),
                preg(
                    "En México, ¿cuál es una característica jurídicamente válida del documento o formato de Voluntad Anticipada conforme a la normativa estatal vigente y la LGS?",
                    [
                        "Autoriza al médico a administrar dosis letales de potasio si el paciente lo solicita por escrito",
                        "Permite a una persona capaz rechazar tratamientos que prolonguen artificialmente la vida en etapa terminal y designar un representante, preservando siempre cuidados paliativos",
                        "Solo tiene validez si el paciente ya se encuentra intubado y en coma irreversible",
                        "Exime al equipo hospitalario de controlar el dolor o la disnea una vez activado",
                    ],
                    1,
                    "La voluntad anticipada rechaza la obstinación terapéutica en etapa terminal y refuerza los cuidados paliativos integrales; nunca autoriza eutanasia ni abandono sintomático.",
                ),
                preg(
                    "Un médico adscrito manifiesta objeción de conciencia ante una solicitud legalmente procedente de retiro de ventilación mecánica en un paciente terminal con directriz anticipada válida. ¿Qué condición es indispensable para que su objeción sea ética y legalmente aceptable?",
                    [
                        "Impedir que cualquier otro médico del hospital ejecute la voluntad del paciente",
                        "Notificar oportunamente su objeción y garantizar la transferencia efectiva e ininterrumpida del caso a otro profesional competente no objetor",
                        "Mantener al paciente intubado indefinidamente hasta que cambie de opinión",
                        "Ejercer la objeción en nombre de toda la institución hospitalaria",
                    ],
                    1,
                    "La objeción de conciencia es estrictamente individual y nunca puede obstruir el derecho del paciente: obliga a asegurar continuidad asistencial con un médico no objetor.",
                ),
            ],
            "caso": {
                "titulo": "Dilema ético en piso: autonomía, rechazo informado y desacuerdo familiar",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 66 años con cirrosis Child-Pugh C y carcinoma hepatocelular multifocal irresecable, hospitalizado por hemorragia variceal controlada con ligadura. Está despierto, orientado en las 3 esferas, sin asterixis ni encefalopatía. Tras explicarle su pronóstico (supervivencia estimada <3 meses), expresa firmemente que si vuelve a sangrar no desea intubación, terapia intensiva ni reanimación cardiopulmonar, sino control estricto del dolor en compañía de su esposa. Su hijo mayor llega molesto exigiendo que 'se haga todo sin límites'. ¿Cuál es tu primer paso clínico-ético?",
                        "opciones": [
                            {"t": "Acatar la exigencia del hijo mayor porque los familiares tienen prioridad legal cuando hay desacuerdo", "ok": False, "ir": "n1", "fb": "Incorrecto: mientras el paciente conserve capacidad, su autonomía prevalece sobre las preferencias de cualquier familiar."},
                            {"t": "Evaluar formalmente la capacidad del paciente con los 4 criterios de Appelbaum, descartar delirium/depresión tratable y documentar textualmente su razonamiento en el expediente", "ok": True, "ir": "n2", "fb": "Correcto: el primer deber es verificar rigurosamente que la decisión sea verdaderamente autónoma, informada y estable conforme a Appelbaum."},
                            {"t": "Colocar inmediatamente una orden de no reanimación sin hablar con la familia ni explicar qué cuidados continuarán", "ok": False, "ir": "n1", "fb": "Aunque la decisión del paciente prevalece, omitir la verificación formal de capacidad y la comunicación empática con la familia agrava el conflicto."},
                        ],
                    },
                    "n2": {
                        "texto": "Confirmas que el paciente satisface los cuatro criterios de Appelbaum y firma su formato institucional de voluntad anticipada ante dos testigos, designando a su esposa como representante. El hijo insiste en que 'dejarlo morir sin intubar es eutanasia' y amenaza con demandar. ¿Cómo conduces la junta familiar?",
                        "opciones": [
                            {"t": "Discutir legalmente con el hijo advirtiéndole que será retirado de la sala si no firma el acuerdo", "ok": False, "ir": "n2", "fb": "La confrontación defensiva escala el conflicto y destruye la alianza terapéutica."},
                            {"t": "Aplicar el protocolo REMAP: validar el miedo y amor del hijo, aclarar con respeto que la AET y la voluntad anticipada respetan los deseos de su padre (distinto de eutanasia) y detallar el plan activo de cuidados paliativos", "ok": True, "ir": "n3", "fb": "Excelente comunicación clínica: contienes la emoción antes de explicar la base ética y alineas a la familia alrededor de los valores del paciente."},
                            {"t": "Prometer al hijo que intubarán al paciente 'solo por 24 horas' si pierde la conciencia para evitar conflictos", "ok": False, "ir": "n2", "fb": "Traicionar una voluntad anticipada válida y capaz viola la autonomía, la Ley General de Salud y la confianza del paciente."},
                        ],
                    },
                    "n3": {
                        "texto": "Cuarenta y ocho horas después, el paciente presenta resangrado masivo y entra en fase agónica con disnea severa y agitación refractarias a bolos repetidos de morfina. La esposa solicita aliviar su sufrimiento conforme a lo acordado, mientras un residente menor duda si iniciar midazolam en infusión podría ser reprochable. ¿Cuál es tu conducta como R3?",
                        "opciones": [
                            {"t": "Suspender también la morfina para no deprimir la respiración y esperar el desenlace sin sedación", "ok": False, "ir": "n3", "fb": "Inaceptable: dejar a un paciente terminal sufrir disnea y agitación refractarias viola el deber de beneficencia y el derecho a cuidados paliativos."},
                            {"t": "Iniciar sedación paliativa proporcional titulada al confort (midazolam + morfina) documentando síntoma refractario, intención paliativa, consentimiento de la representante y respaldo en la doctrina del doble efecto y NOM-011", "ok": True, "ir": "fin", "fb": "Manejo ético y clínico ejemplar: garantizas alivio efectivo del sufrimiento con documentación transparente y pleno apego a la ley mexicana."},
                            {"t": "Intubar al paciente de urgencia para 'controlar la disnea' pese a su voluntad anticipada firmada", "ok": False, "ir": "n3", "fb": "Constituye obstinación terapéutica y violación directa de una directriz anticipada válida."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido con rigor bioético. Verificaste capacidad con Appelbaum, protegiste la voluntad anticipada, mediaste empáticamente el conflicto familiar con REMAP y proporcionaste sedación paliativa ética y legalmente impecable.",
                    },
                },
            },
            "guias": [
                {"nombre": "CONBIOÉTICA México — Guía Nacional para la Integración y el Funcionamiento de los Comités Hospitalarios de Bioética", "anio": 2022, "url": "https://www.gob.mx/salud/conbioetica/documentos/guia-nacional-para-la-integracion-y-el-funcionamiento-de-los-comites-hospitalarios-de-bioetica"},
                {"nombre": "American College of Physicians (ACP) — Ethics Manual, Seventh Edition", "anio": 2019, "url": "https://www.acpjournals.org/doi/10.7326/M18-2160"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-011-SSA3-2014, Criterios para la atención de enfermos en situación terminal a través de cuidados paliativos", "anio": 2014, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5375019&fecha=09/12/2014"},
                {"nombre": "ATS/AACN/ACCP/ESICM/SCCM — Policy Statement on Responding to Requests for Potentially Inappropriate Treatments in ICUs", "anio": 2015, "url": "https://www.atsjournals.org/doi/10.1164/rccm.201505-0924ST"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 3: Metodología de la investigación y bioestadística avanzada
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b7-bioestadistica-investigacion-r3",
            "numero": 3,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Metodología de la investigación y bioestadística avanzada",
            "subtitulo": "Modelado multivariable, regresión logística y de Cox, revisiones sistemáticas PRISMA 2020, metaanálisis y ejecución rigurosa de tesis R3",
            "minutos": 22,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "DAG y control de confusión, regresión logística (AUC-ROC y calibración), riesgos proporcionales de Cox, PRISMA 2020, forest/funnel plots y ejecución de tesis",
            "preguntaInicial": "Al analizar los datos de tu tesis de R3 sobre predictores de mortalidad intrahospitalaria en 240 pacientes con cirrosis descompensada (38 fallecimientos), el programa estadístico ofrece una regresión logística con 12 variables mediante stepwise y un HR de Cox que varía entre la semana 1 y el mes 3: ¿qué errores metodológicos detectas y cómo los corriges antes de redactar resultados?",
            "resumen": {
                "intro": "En el tercer año de Medicina Interna, el residente pasa de formular su protocolo de tesis a ejecutar el análisis estadístico real, interpretar literatura de alta complejidad y sintetizar evidencia sistemática para la toma de decisiones clínicas. Dominar la bioestadística avanzada implica elegir modelos congruentes con la estructura de los datos, verificar sus supuestos, prevenir sesgos analíticos y traducir estimaciones en decisiones al pie de cama. Esta lección abarca modelado multivariable, regresión logística y de Cox, revisiones sistemáticas PRISMA 2020, metaanálisis y ejecución íntegra de tesis.",
                "secciones": [
                    {
                        "titulo": "1. Análisis multivariable: confusión, interacción, DAG y sobreajuste",
                        "rotulos": [
                            "Confusores frente a colisionadores",
                            "Modificación de efecto",
                            "Selección de variables y VIF",
                            "Regla de eventos por variable",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-bioestadistica-r3",
                            "Arquitectura bioestadística del internista R3: modelado multivariable, supervivencia de Cox, metaanálisis PRISMA y ejecución de tesis.",
                        ),
                        "puntos": [
                            "El análisis multivariable permite estimar la asociación independiente entre una exposición y un desenlace ajustando simultáneamente por múltiples covariables. Para decidir qué variables introducir sin sesgar el modelo conviene trazar un Gráfico Acíclico Dirigido (DAG): se debe ajustar por confusores (causas comunes de exposición y desenlace), pero nunca por mediadores ubicados en la vía causal ni por colisionadores (efectos comunes de ambos), cuyo ajuste introduce sesgo de selección artificial.",
                            "Es crucial distinguir confusión de modificación de efecto (interacción). La confusión es un sesgo que distorsiona la asociación real y se elimina mediante ajuste multivariable; la modificación de efecto es un fenómeno biológico verdadero donde la magnitud del efecto varía según una tercera variable (por ejemplo, beneficio diferencial de un fármaco según estadio renal), por lo que no se 'corrige', sino que se evalúa con términos de interacción y se reporta estratificada.",
                            "La selección automática de variables paso a paso (stepwise) guiada solo por valores p bivariados produce modelos inestables, coeficientes inflados y falsos positivos; las variables deben elegirse prioritariamente por plausibilidad biológica y conocimiento previo. Además, siempre debe verificarse la ausencia de multicolinealidad entre predictores altamente correlacionados (como creatinina sérica y tasa de filtrado glomerular juntas) mediante el Factor de Inflación de la Varianza (VIF), considerando problemáticos valores mayores de 5–10.",
                            "Uno de los errores más comunes en tesis de residencia es el sobreajuste (overfitting): incluir demasiados predictores respecto al número de desenlaces observados hace que el modelo memorice el ruido muestral y fracase en pacientes nuevos. Como regla clásica mínima, los modelos logísticos y de Cox requieren al menos 10 a 15 eventos observados (no participantes totales) por cada grado de libertad o variable independiente incluida.",
                        ],
                    },
                    {
                        "titulo": "2. Regresión logística binaria: OR ajustados, discriminación y calibración",
                        "rotulos": [
                            "Función logit y ORa",
                            "OR frente a riesgo relativo",
                            "Discriminación (AUC-ROC)",
                            "Calibración y validación",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-bioestadistica-cox-metaanalisis",
                            "Síntesis visual de bioestadística R3: curva logística sigmoidea, curvas de supervivencia Kaplan-Meier/Cox y forest plot de metaanálisis.",
                        ),
                        "puntos": [
                            "La regresión logística binaria modela la probabilidad de un desenlace dicotómico (ej. mortalidad a 30 días o desarrollo de lesión renal aguda) transformándola al logaritmo de los momios (logit). Exponenciar el coeficiente beta de cada predictor entrega el Odds Ratio ajustado (ORa) con su intervalo de confianza del 95 %: un ORa de 2.4 (IC 95 % 1.3–4.4) indica que la exposición aumenta 2.4 veces los momios del desenlace manteniendo constantes las demás covariables.",
                            "Un error frecuente al redactar tesis y leer artículos es interpretar el Odds Ratio como si fuera un Riesgo Relativo (RR). Aunque OR y RR son numéricamente similares cuando el evento es raro (incidencia <10 %), en eventos frecuentes dentro de hospitalización (25–50 %), el OR siempre se aleja más de 1 y sobrestima notablemente la razón de riesgos; en cohortes con desenlaces comunes conviene utilizar regresión de Poisson modificada con varianza robusta o log-binomial para estimar RR ajustados directos.",
                            "Cuando el propósito del modelo logístico es predecir riesgo individual, su desempeño exige evaluarse en dos dimensiones complementarias. La discriminación mide la capacidad de asignar mayor probabilidad a quien presenta el evento frente a quien no lo presenta, cuantificada mediante el área bajo la curva ROC (estadístico C): 0.5 equivale al azar, 0.70–0.79 es aceptable, 0.80–0.89 bueno y >=0.90 excelente.",
                            "La segunda dimensión —a menudo omitida en tesis— es la calibración, que verifica la concordancia entre probabilidad predicha y frecuencia observada real por deciles de riesgo mediante curvas de calibración (pendiente ideal = 1, intercepto = 0) y complemento de la prueba de Hosmer-Lemeshow (que pierde potencia en muestras pequeñas). Todo modelo predictivo requiere además validación interna (bootstrapping o validación cruzada) antes de generalizarse externamente.",
                        ],
                        "ejercicio": {
                            "pregunta": "En tu tesis de cohorte con 240 pacientes cirróticos ocurren 38 defunciones hospitalarias. El análisis bivariado muestra 10 variables con p < 0.15 y el software ajusta un modelo logístico con las 10 variables obteniendo un AUC-ROC de 0.91. ¿Por qué ese modelo es metodológicamente inválido y cuántas variables máximas soporta?",
                            "respuesta": "Con solo 38 eventos (defunciones), la regla de >=10 eventos por variable permite incluir como máximo 3 a 4 predictores en el modelo multivariable. Incluir 10 variables genera sobreajuste severo, intervalos de confianza amplios e inestables y un AUC-ROC artificialmente optimista que colapsará al validarse.",
                        },
                    },
                    {
                        "titulo": "3. Análisis de supervivencia y regresión de riesgos proporcionales de Cox",
                        "rotulos": [
                            "Tiempo al evento y censura",
                            "Kaplan-Meier y log-rank",
                            "Hazard Ratio y Schoenfeld",
                            "Riesgos competitivos",
                        ],
                        "puntos": [
                            "A diferencia de la regresión logística que ignora cuándo ocurre el desenlace, el análisis de supervivencia modela el tiempo transcurrido hasta el evento aprovechando sujetos seguidos durante periodos desiguales. Su eje central es la censura a la derecha (pacientes que concluyen sin evento o se pierden en el seguimiento): los métodos clásicos exigen censura no informativa, es decir, que la pérdida sea independiente del pronóstico real del paciente.",
                            "La curva de Kaplan-Meier estima de forma no paramétrica la probabilidad acumulada de supervivencia a lo largo del tiempo (escalones en cada evento y marcas en censuras) y permite calcular la mediana de supervivencia. Para comparar crudamente dos o más curvas se emplea la prueba log-rank, que pondera igual todos los momentos del seguimiento, pero no permite ajustar simultáneamente por confusores.",
                            "La regresión semiparamétrica de Cox modela la tasa instantánea de evento (hazard) ajustando múltiples covariables para entregar Hazard Ratios ajustados (HRa). Su supuesto fundamental es la proporcionalidad de riesgos (HR constante durante el seguimiento), verificada gráficamente (curvas log-menos-log paralelas) y mediante residuos de Schoenfeld; si se viola (cruce de curvas), se emplean modelos estratificados, covariables tiempo-dependientes o tiempo medio restringido de supervivencia (RMST).",
                            "En Medicina Interna los pacientes crónicos presentan frecuentemente riesgos competitivos: eventos que impiden la ocurrencia del desenlace de interés (como morir por sepsis antes de una recaída tumoral o trasplante renal antes de fallecer en diálisis). Censurar el evento competitivo en Kaplan-Meier sobrestima artificialmente la incidencia acumulada; en estos escenarios deben emplearse funciones de incidencia acumulada y el modelo de subdistribución de Fine-Gray.",
                        ],
                    },
                    {
                        "titulo": "4. Revisiones sistemáticas rigurosas y estándar PRISMA 2020",
                        "rotulos": [
                            "Protocolo PROSPERO",
                            "Búsqueda y tamizaje pareado",
                            "Riesgo de sesgo (RoB 2 / ROBINS-I)",
                            "Certeza GRADE",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-bioestadistica-r3",
                            "Flujo PRISMA 2020, evaluación de riesgo de sesgo, heterogeneidad I2 y certeza de la evidencia mediante el sistema GRADE.",
                        ),
                        "puntos": [
                            "Una revisión sistemática se distingue de una narrativa porque responde una pregunta PICO enfocada mediante metodología explícita, reproducible y auditable que minimiza el sesgo de selección. Debe iniciar con un protocolo redactado a priori y registrado públicamente en PROSPERO u OSF antes de extraer datos, impidiendo modificar desenlaces o criterios de inclusión oportunistamente tras observar resultados.",
                            "El estándar PRISMA 2020 exige búsqueda reproducible en al menos dos o tres bases electrónicas mayores (MEDLINE/PubMed, Embase, Cochrane CENTRAL y literatura gris), selección independiente y pareada de títulos, resúmenes y textos completos por dos revisores con resolución de discrepancias por un tercero, y registro transparente de exclusiones en el diagrama de flujo PRISMA actualizado.",
                            "La validez de una síntesis depende enteramente de la calidad metodológica de los estudios primarios incluidos ('basura entra, basura sale'). Para ensayos clínicos aleatorizados se emplea Cochrane RoB 2 (aleatorización, desviaciones, datos faltantes, medición del desenlace y reporte selectivo); para estudios observacionales de intervenciones ROBINS-I o Newcastle-Ottawa, y para pruebas diagnósticas QUADAS-2.",
                            "El sistema GRADE clasifica la certeza de la evidencia por desenlace crítico en alta, moderada, baja o muy baja. Los ensayos aleatorizados inician en certeza alta y descienden por cinco dominios (riesgo de sesgo, inconsistencia, evidencia indirecta, imprecisión y sesgo de publicación); los observacionales inician en baja pero pueden ascender por efecto muy grande, gradiente dosis-respuesta o confusión residual conservadora.",
                        ],
                    },
                    {
                        "titulo": "5. Metaanálisis: forest plot, efectos aleatorios, heterogeneidad y sesgo de publicación",
                        "rotulos": [
                            "Lectura del forest plot",
                            "Efectos fijos frente a aleatorios",
                            "Heterogeneidad (I2 y Q)",
                            "Funnel plot y Egger",
                        ],
                        "puntos": [
                            "El metaanálisis combina cuantitativamente estimaciones de estudios suficientemente homogéneos ponderándolos según la inversa de su varianza (estudios más grandes y precisos reciben mayor peso). En el forest plot, cada estudio aparece como un cuadrado proporcional a su peso con su IC 95 %, la línea vertical de no efecto (1 en OR/RR/HR; 0 en diferencia de medias) y el diamante inferior del efecto combinado.",
                            "Elegir entre modelo de efectos fijos y modelo de efectos aleatorios (DerSimonian-Laird o máxima verosimilitud restringida REML) responde a supuestos biológicos. Efectos fijos asume un único efecto verdadero idéntico en todos los estudios que solo difiere por error muestral; efectos aleatorios asume que el efecto real varía entre poblaciones o dosis y resulta más conservador y apropiado en Medicina Interna.",
                            "La variabilidad entre estudios más allá del azar es heterogeneidad estadística, evaluada con Q de Cochran y cuantificada mediante I2 (<25 % baja, 25–50 % moderada, >50–75 % sustancial o considerable). Ante I2 elevada no basta usar efectos aleatorios: debe explorarse su origen mediante subgrupos preespecificados, análisis de sensibilidad, metarregresión e intervalo de predicción.",
                            "El sesgo de publicación ocurre porque estudios pequeños con resultados negativos o nulos tienen menor probabilidad de publicarse, inflando el efecto combinado. Se explora visualmente mediante el funnel plot (tamaño del efecto frente a error estándar), donde una asimetría marcada sugiere estudios faltantes, complementado con la prueba de Egger cuando existen al menos 10 estudios incluidos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un metaanálisis de 12 ensayos sobre un biomarcador en sepsis reporta RR combinado de 0.78 (IC 95 % 0.64–0.95), I2 = 76 % y un funnel plot francamente asimétrico con prueba de Egger p = 0.01. ¿Puedes aceptar el beneficio como evidencia de alta certeza?",
                            "respuesta": "No. Aunque el RR combinado alcanza significancia estadística nominal, presenta heterogeneidad considerable (I2 = 76 %, inconsistencia) y fuerte evidencia de sesgo de publicación (Egger p = 0.01), ambos criterios que degradan la certeza GRADE y obligan a interpretar el efecto con cautela y explorar fuentes de variabilidad.",
                        },
                    },
                    {
                        "titulo": "6. Ejecución de tesis de especialidad R3, datos faltantes e integridad científica",
                        "rotulos": [
                            "Tamaño muestral y poder",
                            "Datos faltantes (MCAR/MAR/MNAR)",
                            "Gobernanza de base de datos",
                            "Integridad y reporte EQUATOR",
                        ],
                        "puntos": [
                            "Durante el R3 la tesis entra en fase crítica de recolección, limpieza y análisis. El cálculo de tamaño muestral a priori asegura poder estadístico suficiente (80–90 %, beta 0.10–0.20) para detectar la diferencia mínima clínicamente importante con alfa bilateral 0.05; un estudio subpotenciado produce resultados inconcluyentes que confunden ausencia de evidencia con evidencia de ausencia.",
                            "Eliminar automáticamente casos incompletos (casos completos) reduce poder e introduce sesgos si la pérdida no es completamente al azar (MCAR). Ante datos faltantes condicionados a variables observadas (MAR —por ejemplo, menos laboratorios en jóvenes con cuadros leves—), la imputación múltiple conserva la incertidumbre estadística mucho mejor que imputar por la media; bajo MNAR se exigen análisis de sensibilidad.",
                            "Una base de datos auditable requiere diccionario de variables estricto, codificación numérica consistente, verificación de rangos biológicos plausibles para detectar errores de captura, anonimización completa con identificador único y respaldo versionado con código reproducible (scripts en R, Stata o Python) en lugar de ediciones manuales irreproducibles en hojas de cálculo.",
                            "La integridad científica exige transparencia total siguiendo listas de la red EQUATOR (STROBE para observacionales, CONSORT para ensayos, PRISMA para revisiones y TRIPOD para modelos predictivos). El R3 debe erradicar el p-hacking (probar múltiples comparaciones hasta cazar p < 0.05) y el HARKing (presentar hipótesis formuladas post hoc como si fueran originales).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección y verificación de modelos bioestadísticos avanzados (Nivel R3)",
                    "columnas": ["Modelo / Método", "Desenlace y medida", "Supuesto / Verificación clave"],
                    "filas": [
                        ["Regresión logística", "Dicotómico -> ORa (IC 95 %)", "EPV >=10, VIF <5, AUC-ROC (discriminación) + curva de calibración"],
                        ["Regresión de Cox", "Tiempo al evento -> HRa (IC 95 %)", "Censura no informativa + riesgos proporcionales (residuos de Schoenfeld)"],
                        ["Modelo Fine-Gray", "Tiempo con riesgo competitivo -> sHR", "Preferido sobre Kaplan-Meier estándar cuando otro evento impide el desenlace"],
                        ["Metaanálisis aleatorios", "Efecto combinado (OR/RR/HR/DM)", "Explorar I2 >50 % con subgrupos/metarregresión; funnel plot y Egger si k >=10"],
                        ["Datos faltantes (MAR)", "Imputación múltiple", "Evita sesgo de casos completos y subestimación de varianza de imputación por media"],
                    ],
                },
                "banderas_rojas": [
                    "Incluir 8 o 10 variables en una regresión logística o de Cox cuando la tesis cuenta con menos de 40 eventos totales, provocando sobreajuste severo.",
                    "Interpretar un Odds Ratio como Riesgo Relativo en cohortes hospitalarias donde la incidencia del evento supera 10–15 %.",
                    "Ajustar un modelo multivariable por una variable colisionadora o mediadora en la vía causal sin revisar previamente un gráfico acíclico dirigido (DAG).",
                    "Ejecutar múltiples pruebas de subgrupos no planeados hasta encontrar una p < 0.05 y reportarla como hallazgo confirmatorio primario (p-hacking / HARKing).",
                ],
                "perlas": [
                    "La regla de oro del tamaño de muestra en regresión logística y de Cox depende del número de eventos observados (>=10–15 eventos por variable), no del total de pacientes.",
                    "En modelos predictivos, un AUC-ROC excelente carece de utilidad clínica si el modelo está mal calibrado y sobrestima o subestima sistemáticamente el riesgo real.",
                    "Siempre verifica el supuesto de riesgos proporcionales en Cox mediante residuos de Schoenfeld; si las curvas se cruzan, un único HR global resulta engañoso.",
                    "Ante heterogeneidad elevada (I2 >50 %) en un metaanálisis, la verdadera aportación científica está en explicar por qué varían los estudios, no solo en reportar un promedio.",
                    "Guardar scripts reproducibles, diccionario de variables y registro de decisiones analíticas hace de tu tesis de R3 un manuscrito publicable y defendible ante cualquier jurado.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al tercer tema del bloque: metodología de la investigación y bioestadística avanzada para el internista R3. Hoy llevarás tu criterio analítico al nivel de publicación científica, dominando el modelado multivariable, regresión logística y de Cox, revisiones sistemáticas PRISMA 2020, metaanálisis y ejecución impecable de tu tesis.",
                "puentes": [
                    "Arranquemos por la arquitectura del análisis multivariable: cómo usar gráficos DAG para distinguir confusores, mediadores y colisionadores sin caer en sobreajuste.",
                    "Ahora profundicemos en la regresión logística binaria: lectura exacta de Odds Ratios ajustados, discriminación por AUC-ROC y evaluación de calibración.",
                    "Pasemos al análisis de supervivencia con Kaplan-Meier, regresión de Cox, verificación de riesgos proporcionales y modelos de riesgos competitivos.",
                    "Revisemos cómo diseñar y auditar una revisión sistemática moderna desde el registro en PROSPERO hasta PRISMA 2020, RoB 2 y certeza GRADE.",
                    "Desglosemos la lectura crítica de un metaanálisis: interpretación de forest plots, efectos fijos frente a aleatorios, heterogeneidad I2 y sesgo de publicación.",
                    "Cerremos con las decisiones prácticas que definen una gran tesis de R3: poder estadístico, manejo de datos faltantes, guías EQUATOR e integridad científica.",
                ],
                "cierre": "Dominar estas herramientas bioestadísticas te permite leer la literatura médica sin dejarte engañar por valores p aislados y culminar una tesis de especialidad con rigor metodológico real.",
            },
            "tarjetas": [
                card("En un Gráfico Acíclico Dirigido (DAG), ¿qué diferencia práctica existe entre un confusor y un colisionador (collider)?", "El confusor es causa común de exposición y desenlace (DEBE ajustarse); el colisionador es efecto común de ambos y ajustarlo introduce sesgo artificial."),
                card("¿Cómo se maneja estadísticamente una modificación de efecto (interacción) frente a una variable confusora?", "La confusión se controla mediante ajuste multivariable; la modificación de efecto es un fenómeno real que se evalúa con términos de interacción y se reporta por estratos."),
                card("¿Qué establece la regla mínima de Eventos Por Variable (EPV) en regresión logística y de Cox?", "Requiere al menos 10 a 15 eventos (desenlaces observados, no pacientes totales) por cada predictor incluido para prevenir sobreajuste e inestabilidad de coeficientes."),
                card("¿Cuándo deja de ser aproximable el Odds Ratio (OR) al Riesgo Relativo (RR) y qué alternativa se recomienda en cohortes?", "Cuando la incidencia del desenlace supera ~10 %, el OR sobrestima la magnitud del RR; se recomienda regresión de Poisson modificada (varianza robusta) o log-binomial."),
                card("¿Qué diferencia a la discriminación de la calibración al evaluar un modelo predictivo de regresión logística?", "Discriminación (AUC-ROC) mide si el modelo separa bien casos de no casos; calibración evalúa si las probabilidades predichas coinciden con las frecuencias observadas."),
                card("¿Cuál es el supuesto central de la regresión de Cox y cómo se verifica estadísticamente?", "Supuesto de riesgos proporcionales (HR constante a lo largo del tiempo); se verifica con prueba de residuos de Schoenfeld y gráficos log-menos-log."),
                card("¿Cuándo debe utilizarse el modelo de subdistribución de Fine-Gray en lugar de Kaplan-Meier y Cox convencionales?", "Cuando existen riesgos competitivos (eventos que impiden que ocurra el desenlace primario), ya que censurarlos sobrestima la incidencia acumulada."),
                card("¿Qué herramientas estándar evalúan el riesgo de sesgo en ensayos clínicos aleatorizados y en estudios observacionales dentro de PRISMA 2020?", "RoB 2 (Cochrane Risk of Bias 2) para ensayos clínicos aleatorizados y ROBINS-I (o Newcastle-Ottawa) para estudios observacionales."),
                card("¿Cuáles son los cinco dominios que pueden disminuir la certeza de la evidencia en el sistema GRADE?", "Riesgo de sesgo, inconsistencia (heterogeneidad), evidencia indirecta, imprecisión (IC amplios) y sesgo de publicación."),
                card("¿Qué mide exactamente el estadístico I2 en un metaanálisis y qué debe hacerse cuando supera 50 %?", "Porcentaje de variabilidad total entre estudios atribuible a heterogeneidad real más allá del azar; exige explorar causas mediante subgrupos, sensibilidad o metarregresión."),
                card("¿Para qué se utilizan el funnel plot y la prueba de Egger en un metaanálisis y qué requisito mínimo requiere Egger?", "Para detectar asimetría sugestiva de sesgo de publicación (estudios pequeños negativos omitidos); la prueba de Egger requiere habitualmente >=10 estudios."),
                card("¿Qué significan los sesgos de p-hacking y HARKing que comprometen la integridad científica de una tesis?", "p-hacking es probar múltiples análisis hasta obtener p < 0.05; HARKing es presentar hipótesis formuladas tras ver los resultados como si hubieran sido planteadas a priori."),
            ],
            "preguntas": [
                preg(
                    "En una cohorte prospectiva de 300 pacientes hospitalizados por neumonía grave, 45 % desarrolla lesión renal aguda. Al ajustar un modelo logístico se obtiene un ORa de 3.2 (IC 95 % 1.8–5.6) para el uso de piperacilina-tazobactam con vancomicina. ¿Cuál es la interpretación metodológicamente más exacta?",
                    [
                        "El riesgo absoluto de lesión renal aumenta exactamente 3.2 veces (RR = 3.2)",
                        "Los momios ajustados de LRA son 3.2 veces mayores, pero dada la alta incidencia (45 %) este OR sobrestima el riesgo relativo real",
                        "La asociación es estadísticamente no significativa porque el IC 95 % supera 1.0",
                        "El modelo está necesariamente sobreajustado porque la incidencia es superior al 10 %",
                    ],
                    1,
                    "Cuando la incidencia del evento supera 10 %, el OR siempre es más extremo que el RR y no debe leerse como 'veces más riesgo'; conviene estimar RR directo con Poisson robusta.",
                ),
                preg(
                    "Un residente construye un modelo de regresión de Cox para mortalidad a 1 año en insuficiencia cardiaca; al revisar las curvas de Kaplan-Meier nota que la supervivencia del grupo A es superior en los primeros 60 días pero se cruza y resulta inferior después del día 120 (prueba de residuos de Schoenfeld p = 0.004). ¿Qué conclusión técnica corresponde?",
                    [
                        "Se cumple perfectamente el supuesto de riesgos proporcionales y el HR global es ideal",
                        "Se viola el supuesto de riesgos proporcionales, por lo que reportar un único HR constante para todo el año es engañoso",
                        "Debe reemplazar Cox por una prueba t de Student de tiempos promedio excluyendo a los censurados",
                        "El hallazgo demuestra que la censura fue necesariamente informativa",
                    ],
                    1,
                    "Una prueba de Schoenfeld significativa (p < 0.05) y el cruce de curvas confirman violación de riesgos proporcionales; se requieren análisis por intervalos, covariables tiempo-dependientes o RMST.",
                ),
                preg(
                    "Al diseñar el análisis de una tesis observacional sobre estancia hospitalaria y mortalidad por sepsis, el residente introduce simultáneamente 'creatinina sérica', 'TFG estimada por CKD-EPI' y 'estadio KDIGO' en el mismo modelo multivariable y observa errores estándar enormes e inversión del signo del coeficiente de creatinina. ¿Qué fenómeno explica este comportamiento?",
                    [
                        "Sesgo de publicación retrospectivo",
                        "Multicolinealidad severa entre predictores redundantes (VIF elevado)",
                        "Efecto de censura informativa a la izquierda",
                        "Modificación de efecto biológica genuina",
                    ],
                    1,
                    "Introducir variables que miden la misma información (Cr, TFG, KDIGO) dispara el VIF y desestabiliza los coeficientes beta y sus errores estándar.",
                ),
                preg(
                    "Un estudio evalúa la incidencia acumulada a 5 años de fractura de cadera en pacientes de 80 años con ERC avanzada; sin embargo, 42 % de la cohorte muere por causas cardiovasculares antes de sufrir una fractura. ¿Qué enfoque estadístico evita sobrestimar la incidencia acumulada de fractura?",
                    [
                        "Censurar la muerte cardiovascular en una curva estándar de Kaplan-Meier",
                        "Aplicar un análisis de riesgos competitivos con función de incidencia acumulada y modelo de Fine-Gray",
                        "Eliminar de la base de datos a todos los pacientes que fallecieron durante el seguimiento",
                        "Utilizar una regresión lineal ordinaria sobre la edad de fallecimiento",
                    ],
                    1,
                    "La muerte impide definitivamente que ocurra la fractura (riesgo competitivo); censurarla en Kaplan-Meier infla artificialmente el riesgo estimado, por lo que se requiere Fine-Gray.",
                ),
                preg(
                    "En un metaanálisis de 14 ensayos aleatorizados sobre un fármaco en EPOC se obtiene un HR combinado de 0.85 (IC 95 % 0.72–1.01) con heterogeneidad I2 = 68 %. Al analizar subgrupos preespecificados, los ensayos con eosinófilos >=300/µL muestran HR 0.68 (I2 = 10 %) y aquellos con <300/µL muestran HR 1.04 (I2 = 12 %), con p de interacción = 0.008. ¿Cuál es la lectura correcta?",
                    [
                        "El análisis de subgrupos explica gran parte de la heterogeneidad inicial y sugiere modificación de efecto creíble según recuento de eosinófilos",
                        "El fármaco debe administrarse por igual a todos los pacientes porque el HR global fue 0.85",
                        "La heterogeneidad de 68 % invalida cualquier intento de explorar subgrupos",
                        "Debe aplicarse un modelo de efectos fijos para lograr que el IC 95 % global excluya 1.0",
                    ],
                    0,
                    "Un subgrupo biológicamente plausible y preespecificado con p de interacción significativa que desploma la heterogeneidad intra-subgrupo explica de forma sólida la variabilidad observada.",
                ),
                preg(
                    "En la revisión de un modelo predictivo de mortalidad por pancreatitis aguda publicado en una revista, los autores reportan un AUC-ROC de 0.86 en su cohorte de derivación, pero no presentan curva de calibración ni validación interna/externa. ¿Cuál es la principal limitación para aplicarlo en tu hospital?",
                    [
                        "Un AUC-ROC de 0.86 indica discriminación equivalente al azar",
                        "Aunque discrimina bien dentro de la muestra original, sin calibración ni validación puede sobrestimar o subestimar severamente las probabilidades absolutas de muerte en pacientes nuevos",
                        "La regresión logística no requiere calibración cuando el AUC-ROC supera 0.80",
                        "La validación externa solo es necesaria en ensayos clínicos aleatorizados",
                    ],
                    1,
                    "Discriminación no garantiza calibración ni transportabilidad; sin validación interna/externa y curva de calibración el riesgo predicho puede estar sesgado en otra población.",
                ),
                preg(
                    "En tu base de datos de tesis retrospectiva (n = 320), falta el valor de procalcitonina en 18 % de los pacientes porque se solicitó con menos frecuencia en enfermos jóvenes con cuadros leves (mecanismo MAR). ¿Qué estrategia analítica es metodológicamente superior?",
                    [
                        "Sustituir todos los valores faltantes por la media aritmética global de procalcitonina",
                        "Asignar cero a todos los registros faltantes para conservar el tamaño muestral",
                        "Aplicar imputación múltiple incorporando las covariables asociadas a la pérdida de datos y verificar con análisis de sensibilidad",
                        "Borrar la variable procalcitonina incluso si es el predictor central de la hipótesis",
                    ],
                    2,
                    "Bajo el mecanismo MAR, la imputación múltiple preserva el poder y refleja adecuadamente la incertidumbre estadística, a diferencia de imputar por la media que distorsiona varianzas.",
                ),
                preg(
                    "Al realizar una revisión sistemática bajo PRISMA 2020 de ensayos clínicos que evalúan un esquema antibiótico acortado en bacteriemia, ¿qué combinación de prácticas metodológicas cumple el estándar de excelencia?",
                    [
                        "Buscar solo en PubMed en inglés, extraer datos con un solo revisor y omitir evaluación de sesgo",
                        "Registrar protocolo a priori en PROSPERO, buscar en múltiples bases con tamizaje independiente pareado, evaluar sesgo con RoB 2 y calificar certeza con GRADE",
                        "Elegir los estudios tras ver sus resultados positivos y evaluar calidad únicamente por el factor de impacto de la revista",
                        "Combinar en un solo metaanálisis de efectos fijos ensayos clínicos, series de casos y opiniones de expertos",
                    ],
                    1,
                    "Registro prospectivo (PROSPERO), búsqueda exhaustiva pareada, evaluación con RoB 2 y graduación GRADE constituyen el estándar dorado de PRISMA 2020.",
                ),
            ],
            "caso": {
                "titulo": "Auditoría metodológica de tu tesis de especialidad antes del jurado R3",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Estás finalizando tu tesis de R3: una cohorte prospectiva de 260 pacientes hospitalizados con insuficiencia cardiaca descompensada seguidos a 90 días para evaluar predictores de reingreso o muerte (ocurren 42 eventos compuestos). Tu asesor externo sugiere meter 11 variables en una regresión logística usando selección automática stepwise para 'quedarse con lo significativo'. ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Aceptar stepwise con las 11 variables porque automatiza el análisis y suele producir un AUC-ROC más alto", "ok": False, "ir": "n1", "fb": "Con 42 eventos, 11 predictores violan la regla EPV (>=10) y stepwise infla coeficientes y falsos positivos por sobreajuste."},
                            {"t": "Proponer seleccionar 3 a 4 predictores prespecificados por plausibilidad clínica y DAG (respetando EPV >=10) y preferir un modelo de supervivencia de Cox al contar con tiempo exacto al evento", "ok": True, "ir": "n2", "fb": "Excelente criterio bioestadístico: evitas sobreajuste, respetas la estructura causal y aprovechas la información temporal de tu cohorte."},
                            {"t": "Dividir el estudio en 15 pruebas bivariadas de Chi-cuadrada y evitar por completo cualquier análisis multivariable", "ok": False, "ir": "n1", "fb": "Renunciar al análisis multivariable deja el estudio vulnerable a confusión y múltiples comparaciones sin ajuste."},
                        ],
                    },
                    "n2": {
                        "texto": "Al correr el modelo de Cox con 4 variables clínicas (NT-proBNP, creatinina, sodio y VExUS >=2), compruebas que la variable 'sodio <135 mEq/L' tiene una prueba de residuos de Schoenfeld con p = 0.008 (impacto muy fuerte en los primeros 30 días y nulo después) y además falta NT-proBNP en 14 % de los pacientes con estancias más cortas (MAR). ¿Qué ajustes metodológicos realizas?",
                        "opciones": [
                            {"t": "Ignorar el resultado de Schoenfeld y reemplazar los NT-proBNP faltantes con la mediana de la cohorte", "ok": False, "ir": "n2", "fb": "Ignorar la violación de riesgos proporcionales sesga el HR de sodio, y la imputación simple por mediana subestima los errores estándar."},
                            {"t": "Aplicar imputación múltiple para los datos MAR de NT-proBNP y manejar la no proporcionalidad del sodio mediante estratificación en Cox o término dependiente del tiempo", "ok": True, "ir": "n3", "fb": "Solución de nivel publicación: preservas validez inferencial ante datos faltantes MAR y modelas fielmente la dinámica temporal del riesgo."},
                            {"t": "Eliminar de la base a los pacientes sin NT-proBNP y excluir el sodio del estudio aunque es un confusor clave", "ok": False, "ir": "n2", "fb": "Eliminar casos MAR reduce poder e introduce sesgo de selección, y omitir un confusor clave distorsiona los demás HR."},
                        ],
                    },
                    "n3": {
                        "texto": "Al revisar los resultados finales, el desenlace primario tiene p = 0.07 (HRa 1.65, IC 95 % 0.96–2.84), pero explorando 8 subgrupos post hoc descubres que en mujeres mayores de 75 años el valor p es 0.03. Un colega sugiere reescribir la hipótesis de la tesis centrada en mujeres mayores de 75 años para que sea 'significativa'. ¿Cuál es la conducta científicamente íntegra?",
                        "opciones": [
                            {"t": "Cambiar el objetivo primario retrospectivamente a mujeres mayores de 75 años para asegurar aprobación del jurado", "ok": False, "ir": "n3", "fb": "Eso constituye HARKing y p-hacking, faltas graves a la integridad científica que invalidan la inferencia."},
                            {"t": "Reportar con transparencia el resultado primario con su tamaño de efecto e IC 95 % según la guía STROBE, discutir el poder estadístico y mencionar el hallazgo de subgrupo únicamente como exploratorio generador de hipótesis", "ok": True, "ir": "fin", "fb": "Integridad científica ejemplar: priorizas transparencia, estimación del efecto con precisión y apego estricto a STROBE."},
                            {"t": "Ocultar el intervalo de confianza y reportar únicamente el HR de 1.65 como 'tendencia claramente significativa'", "ok": False, "ir": "n3", "fb": "Ocultar la precisión (IC 95 %) y forzar significancia inexistente ('spin') viola los estándares éticos de reporte científico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tesis defendida con solvencia metodológica. Controlaste el sobreajuste, verificaste supuestos de Cox, manejaste datos faltantes con imputación múltiple y sostuviste integridad científica bajo STROBE.",
                    },
                },
            },
            "guias": [
                {"nombre": "PRISMA 2020 — Updated Guideline for Reporting Systematic Reviews (BMJ)", "anio": 2021, "url": "https://www.bmj.com/content/372/bmj.n71"},
                {"nombre": "Cochrane Handbook for Systematic Reviews of Interventions (Version 6.4)", "anio": 2023, "url": "https://training.cochrane.org/handbook"},
                {"nombre": "EQUATOR Network — STROBE Statement for Reporting Observational Studies", "anio": 2024, "url": "https://www.equator-network.org/reporting-guidelines/strobe/"},
                {"nombre": "TRIPOD+AI Statement — Reporting Clinical Prediction Models (BMJ)", "anio": 2024, "url": "https://www.bmj.com/content/385/bmj-2023-078378"},
                {"nombre": "GRADE Working Group — Grading of Recommendations Assessment, Development and Evaluation", "anio": 2024, "url": "https://www.gradeworkinggroup.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 4: Ultrasonido clínico avanzado (POCUS nivel R3)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b7-pocus-avanzado-vexus",
            "numero": 4,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Ultrasonido clínico avanzado (POCUS nivel R3)",
            "subtitulo": "Integración hemodinámica (VTI, función biventricular y protocolo VExUS), evaluación de TVP y guía ecográfica de procedimientos complejos",
            "minutos": 22,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Cuantificación de gasto cardiaco por VTI-TSVI, valoración VD/TAPSE, Doppler venoso VExUS grados 0–3, protocolo TVP 3 puntos y guía ecográfica dinámica",
            "preguntaInicial": "Un varón de 64 años con síndrome cardiorrenal agudo y creatinina en ascenso recibe bolos de solución salina por oliguria, pero desarrolla mayor hipoxemia; tu POCUS revela VCI de 2.4 cm sin colapso, vena hepática con onda S invertida, vena porta con pulsatilidad del 65 % y VTI en TSVI de 13 cm: ¿cómo interpretas su perfil hemodinámico y qué cambio terapéutico inmediato ejecutas?",
            "resumen": {
                "intro": "Mientras el R2 adquiere las ventanas cualitativas esenciales del ultrasonido a la cabecera, el internista R3 avanza hacia la integración hemodinámica cuantitativa y procedimental de alta precisión. Evaluar simultáneamente gasto cardiaco por Doppler del tracto de salida ventricular, función del ventrículo derecho, congestión venosa orgánica con el protocolo VExUS, trombosis venosa profunda y guía ecográfica dinámica transforma el manejo del choque, el síndrome cardiorrenal y el paciente crítico en piso y terapia intermedia.",
                "secciones": [
                    {
                        "titulo": "1. Evaluación hemodinámica avanzada del ventrículo izquierdo y respuesta a precarga",
                        "rotulos": [
                            "VTI en TSVI y gasto cardiaco",
                            "MAPSE y EPSS",
                            "Presiones de llenado (E/e')",
                            "Elevación pasiva de piernas",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-pocus-vexus",
                            "Integración POCUS R3: cuantificación del ventrículo izquierdo (VTI), ventrículo derecho (TAPSE), protocolo TVP y procedimientos guiados.",
                        ),
                        "puntos": [
                            "La integral velocidad-tiempo del tracto de salida del ventrículo izquierdo (VTI-TSVI), obtenida con Doppler pulsado en apical 5 cámaras justo proximal a la válvula aórtica con ángulo <20°, sirve como subrogado directo del volumen sistólico (VS = área TSVI × VTI). Un VTI normal mide 18–22 cm; valores <14–15 cm señalan bajo gasto cardiaco por falla de bomba, hipovolemia grave u obstrucción sin depender de estimaciones visuales subjetivas.",
                            "Para complementar la estimación cualitativa de la fracción de eyección del VI, dos mediciones lineales en modo M ofrecen gran reproducibilidad al pie de la cama: la excursión sistólica del plano anular mitral (MAPSE lateral normal >=12 mm; <8 mm correlaciona con FEVI <50 %) y la separación punto E mitral-septum en eje largo paraesternal (EPSS normal <7 mm; >10 mm sugiere disfunción sistólica significativa en ausencia de estenosis mitral o insuficiencia aórtica).",
                            "Evaluar función diastólica y presiones de llenado del VI evita confundir disnea cardiogénica con causa pulmonar en pacientes con FEVI preservada. Combinando el flujo transmitral por Doppler pulsado (ondas E y A) con Doppler tisular del anillo mitral septal y lateral (onda e'), una relación E/e' promedio >14 indica presión telediastólica del VI y presión de oclusión pulmonar elevadas, respaldando el diagnóstico de edema pulmonar cardiogénico.",
                            "Más que administrar bolos de cristaloides a ciegas, el R3 evalúa respuesta dinámica a precarga midiendo el cambio porcentual del VTI-TSVI tras una maniobra reversible de elevación pasiva de piernas (PLR) a 45° durante 60–90 segundos (autotransfusión de ~300 mL). Un incremento del VTI >=10–12 % confirma que el paciente opera en la porción ascendente de la curva de Frank-Starling, evitando sobrecarga hídrica dañina en no respondedores.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un paciente con choque séptico, mides un VTI-TSVI basal de 14.0 cm. Tras realizar elevación pasiva de piernas durante 60 segundos el VTI sube a 16.5 cm. ¿Cuál es el cambio porcentual y qué decisión sobre fluidoterapia respalda?",
                            "respuesta": "El VTI aumentó (16.5 - 14.0) / 14.0 = +17.9 % (>=10–12 %). Confirma que el paciente es respondedor a precarga en la curva de Frank-Starling, por lo que una carga controlada de cristaloide incrementará su volumen sistólico.",
                        },
                    },
                    {
                        "titulo": "2. Ventrículo derecho, presión pulmonar e interdependencia ventricular",
                        "rotulos": [
                            "TAPSE y función sistólica VD",
                            "Signo de la D y McConnell",
                            "Estimación de PSAP",
                            "Cor pulmonale agudo frente a crónico",
                        ],
                        "puntos": [
                            "La evaluación sistemática del ventrículo derecho (VD) en el paciente con disnea, choque o hipoxemia refractaria es crítica porque su falla aguda precipita colapso circulatorio rápido ante sobrecarga de volumen. En ventana apical 4 cámaras, una relación basal VD:VI >=1.0 indica dilatación del VD, y TAPSE medida en modo M sobre el anillo lateral tricuspídeo cuantifica la función longitudinal: valores <17 mm indican disfunción sistólica del VD.",
                            "En eje corto paraesternal a nivel papilar, la sobrecarga hemodinámica del VD desplaza el tabique interventricular hacia el VI formando el 'signo de la D': el aplanamiento sistólico orienta a sobrecarga de presión (tromboembolia pulmonar aguda o hipertensión pulmonar) y el diastólico a sobrecarga de volumen. En apical 4 cámaras, la acinesia de pared libre del VD con preservación apical (signo de McConnell) apoya fuertemente embolia pulmonar aguda aunque no es patognomónico.",
                            "Cuando existe un chorro medible de insuficiencia tricuspídea por Doppler continuo, la ecuación modificada de Bernoulli (4 × velocidad pico² + presión estimada de aurícula derecha por VCI) estima la presión sistólica de la arteria pulmonar (PSAP). Una velocidad pico >2.8 m/s (gradiente >31 mmHg) sugiere hipertensión pulmonar significativa, recordando que un chorro excéntrico mal alineado puede subestimar el valor real.",
                            "Diferenciar sobrecarga aguda frente a crónica del VD redefine la conducta en urgencias y piso. El VD normal de pared delgada no puede generar presiones agudas mayores de ~50–60 mmHg; por ello, una pared libre engrosada (>5 mm en diástole medida en subcostal) acompañada de PSAP >60 mmHg apunta a cor pulmonale crónico adaptado, mientras una pared delgada severamente dilatada orienta a evento embólico agudo o SDRA.",
                        ],
                    },
                    {
                        "titulo": "3. Protocolo VExUS: evaluación Doppler de congestión venosa sistémica",
                        "rotulos": [
                            "Filtro de entrada VCI >=2.0 cm",
                            "Doppler de vena hepática",
                            "Pulsatilidad de vena porta",
                            "Flujo intrarrenal y grados 0–3",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-vexus-doppler",
                            "Espectro Doppler paso a paso del protocolo VExUS: filtro VCI y patrones normal, moderado y grave en venas hepática, porta e intrarrenal.",
                        ),
                        "puntos": [
                            "El protocolo VExUS (Venous Excess Ultrasound Score, Beaubien-Souligny) supera la evaluación aislada de la vena cava inferior para cuantificar si la presión venosa central elevada se transmite retrógradamente hacia órganos encapsulados (hígado y riñón), reduciendo su presión de perfusión y precipitando lesión renal aguda. El paso 1 es un filtro obligatorio: si la VCI mide <2.0 cm, el puntaje es automáticamente VExUS 0 (sin congestión venosa significativa).",
                            "Con VCI >=2.0 cm se interrogan tres territorios venosos con Doppler pulsado. En la vena hepática (idealmente con trazo ECG simultáneo para distinguir sístole de diástole), el flujo normal muestra onda sistólica mayor que la diastólica (S > D); en congestión leve-moderada se invierte (S < D); y en congestión grave aparece inversión franca de la onda S por encima de la línea basal (reflujo sistólico), recordando que la insuficiencia tricuspídea severa produce el mismo patrón.",
                            "En la vena porta —protegida normalmente de la pulsatilidad auricular por los sinusoides hepáticos— el flujo fisiológico es continuo monofásico con índice de pulsatilidad [(Vmax - Vmin) / Vmax] <30 %. Con congestión sistémica creciente asciende a 30–49 % (anormalidad moderada) y >=50 % o flujo bifásico invertido (anormalidad grave); la cirrosis avanzada puede atenuar falsamente esta pulsatilidad y adultos jóvenes delgados pueden exhibir pulsatilidad fisiológica leve.",
                            "En las venas interlobulares intrarrenales (corteza-médula), el flujo venoso normal es continuo monofásico; en congestión moderada se fragmenta en patrón bifásico (ondas S y D separadas) y en congestión grave queda únicamente flujo diastólico intermitente. Así se asigna el grado: VExUS 0 (VCI <2 cm), VExUS 1 (VCI >=2 cm sin patrones graves), VExUS 2 (VCI >=2 cm + un patrón grave) y VExUS 3 (VCI >=2 cm + dos o más patrones graves).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente hospitalizado por insuficiencia cardiaca descompensada tiene VCI de 2.5 cm con colapso <10 %, vena hepática con onda S invertida, vena porta con pulsatilidad de 62 % y flujo intrarrenal solo diastólico. ¿Qué grado VExUS integra y qué implica para su lesión renal aguda?",
                            "respuesta": "Integra VExUS grado 3 (VCI >=2 cm más tres patrones gravemente anormales). Confirma hipertensión venosa renal (síndrome cardiorrenal tipo 1), por lo que están contraindicados los bolos de líquidos y debe intensificarse la descongestión con diurético de asa IV (o ultrafiltración si refractario).",
                        },
                    },
                    {
                        "titulo": "4. Integración hemodinámica multimodal en choque y síndrome cardiorrenal",
                        "rotulos": [
                            "Bomba, congestión y perfusión",
                            "Limitaciones de la VCI aislada",
                            "Descongestión guiada por POCUS",
                            "Reevaluación dinámica seriada",
                        ],
                        "puntos": [
                            "El mayor valor del POCUS nivel R3 radica en integrar simultáneamente cuatro compartimentos: bomba y gasto cardiaco (FEVI/VTI/VD), congestión izquierda pulmonar (líneas B difusas y E/e'), congestión sistémica derecha (VCI y VExUS) y poscarga clínica. Esta integración evita el error clásico de infundir volumen a un paciente hipotenso u oligúrico cuyo verdadero problema es congestión venosa grave con bajo gasto o falla biventricular.",
                            "Reconocer las trampas fisiológicas de la VCI aislada distingue al operador avanzado: en ventilación mecánica con presión positiva la VCI se dilata artificialmente; en esfuerzos inspiratorios intensos (asma, acidosis severa) colapsa pese a volemia normal; y en hipertensión pulmonar crónica, taponamiento o tromboembolia pulmonar permanece pletórica sin exceso de agua corporal total. Nunca debe interpretarse aislada del corazón y del Doppler VExUS.",
                            "En el síndrome cardiorrenal agudo y la insuficiencia cardiaca hospitalizada, la monitorización seriada de líneas B pulmonares y grado VExUS ofrece una guía objetiva de descongestión superior al balance hídrico registrado o al edema maleolar. Documentar regresión desde VExUS 3 hacia VExUS 1–0 con aclaramiento de líneas B confirma descongestión orgánica efectiva, favoreciendo recuperación renal y menor reingreso a 30 días.",
                            "En choque séptico avanzado con vasopresores, reevaluar VTI-TSVI y VExUS tras cada intervención terapéutica permite detectar miocardiopatía séptica emergente (caída súbita de FEVI y VTI), detener la administración adicional de cristaloides en cuanto aparecen líneas B o VExUS >=2, y guiar el inicio oportuno de inotrópicos o descongestión activa en la fase de desescalamiento hemodinámico.",
                        ],
                    },
                    {
                        "titulo": "5. Evaluación ecográfica de trombosis venosa profunda (TVP) en extremidades inferiores",
                        "rotulos": [
                            "Protocolo de 2 y 3 puntos",
                            "Signo de no compresibilidad",
                            "Diagnóstico diferencial ecográfico",
                            "Seguimiento y limitaciones",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-pocus-vexus-tvp",
                            "Integración ecográfica R3: anatomía venosa VExUS (VCI, venas hepática, porta y renal), espectros Doppler y compresión venosa para diagnóstico de TVP.",
                        ),
                        "puntos": [
                            "El ultrasonido compresivo al pie de la cama con transductor lineal de alta frecuencia (7–12 MHz) alcanza sensibilidad y especificidad >90–95 % para TVP proximal de extremidades inferiores, acelerando la anticoagulación inmediata en pacientes inestables. El protocolo de 3 puntos evalúa sistemáticamente: 1) vena femoral común y unión safenofemoral; 2) bifurcación en vena femoral y femoral profunda más su trayecto proximal; y 3) vena poplítea hasta su trifurcación.",
                            "El único criterio diagnóstico definitivo de TVP aguda es la pérdida de compresibilidad completa de la luz venosa al aplicar presión perpendicular firme con el transductor hasta deformar ligeramente la arteria adyacente. Un trombo agudo suele ser anecoico o hipoecoico —casi invisible sin compresión— y dilata la vena; por el contrario, una vena completamente colapsable con paredes en aposición descarta trombo en ese segmento.",
                            "El operador R3 debe evitar tres trampas frecuentes: confundir un ganglio linfático inguinal no compresible con una vena trombosada (el ganglio es esférico, con hilio graso y desaparece al deslizar longitudinalmente); confundir un quiste de Baker poplíteo (comunicado con la articulación, sin flujo ni continuidad tubular); y distinguir trombo agudo (vena dilatada, hipoecoico) de trombo crónico (pared engrosada, recanalizado, ecogénico y adherido).",
                            "Dado que el protocolo de compresión de 2–3 puntos no explora sistemáticamente venas distales de pantorrilla ni ilíacas pélvicas, siempre debe integrarse con probabilidad clínica pretest (escala de Wells) y dímero D: un estudio inicial negativo con sospecha alta o síntomas persistentes obliga a repetir la ecografía en 5–7 días para detectar propagación proximal o realizar Doppler completo.",
                        ],
                    },
                    {
                        "titulo": "6. Guía ecográfica en tiempo real para procedimientos complejos del internista R3",
                        "rotulos": [
                            "Eje corto frente a eje largo",
                            "CVC y verificación de guía",
                            "Línea arterial compleja",
                            "Paracentesis y toracocentesis complejas",
                        ],
                        "puntos": [
                            "La guía ecográfica dinámica en tiempo real —visualizando continuamente la punta real de la aguja durante todo su trayecto— constituye el estándar de seguridad procedimental. El eje corto (fuera de plano) muestra la relación lateral entre vena y arteria pero exige barrido activo (walk-down) para no confundir el cuerpo con la punta; el eje largo (en plano) muestra toda la aguja entrando en la pared anterior y minimiza punción posterior.",
                            "En accesos venosos centrales yugular interno, femoral o axilar/subclavio, verificar ecográficamente la guía metálica intraluminal venosa tanto en eje corto como en eje largo ANTES de pasar el dilatador evita casi por completo la dilatación arterial catastrófica. Confirmar deslizamiento pleural bilateral y el signo de remolino auricular rápido (rapid atrial swirl sign) con salina agitada en ventana subcostal valida posición y descarta neumotórax en segundos.",
                            "En pacientes en choque vasopresor o edema severo donde falla la palpación del pulso radial, la línea arterial guiada por ultrasonido con transductor lineal y abordaje dinámico en eje corto eleva drásticamente el éxito al primer intento y reduce hematomas e isquemia digital. Optimizar profundidad (2–3 cm), centrar la arteria y avanzar en incrementos milimétricos siguiendo la punta hiperecoica vuelve el procedimiento altamente reproducible.",
                            "En paracentesis con ascitis escasa o adherencias y en toracocentesis con derrames pequeños o loculados, el ultrasonido con Doppler color protege estructuras críticas: en abdomen identifica y evita la arteria epigástrica inferior (borde lateral del músculo recto abdominal) y asas intestinales fijas; en tórax localiza el diafragma durante todo el ciclo respiratorio, evalúa septos y descarta arterias intercostales aberrantes antes de puncionar sobre el borde superior costal.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Puntos de corte cuantitativos esenciales de POCUS nivel R3",
                    "columnas": ["Parámetro POCUS", "Valor normal", "Umbral patológico / Decisión clínica"],
                    "filas": [
                        ["VTI en TSVI (A5C)", "18–22 cm", "<14–15 cm = bajo gasto; delta VTI >=10–12 % en PLR = respondedor a volumen"],
                        ["MAPSE / EPSS", "MAPSE >=12 mm · EPSS <7 mm", "MAPSE <8 mm o EPSS >10 mm sugieren disfunción sistólica significativa del VI"],
                        ["TAPSE / VD:VI", "TAPSE >=17 mm · VD:VI <0.6", "TAPSE <17 mm y VD:VI >=1.0 indican dilatación y disfunción sistólica del VD"],
                        ["VExUS (si VCI >=2 cm)", "Grado 0 (VCI <2 cm)", "Grado 2 (1 grave) y Grado 3 (>=2 graves) = congestión venosa severa -> descongestión"],
                        ["TVP compresión 3 pts", "Colapso venoso total", "No compresibilidad = TVP aguda; repetir en 5–7 días si Wells alto con estudio negativo"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar bolos repetidos de cristaloides por oliguria o creatinina elevada en un paciente con VExUS grado 2–3 y líneas B pulmonares difusas.",
                    "Pasar el dilatador de un catéter venoso central sin confirmar previamente la guía metálica intraluminal en la vena en dos planos (eje corto y eje largo).",
                    "Descartar definitivamente una TVP con un ultrasonido de 3 puntos negativo en un paciente con probabilidad clínica alta de Wells sin planear estudio completo o repetición a 5–7 días.",
                    "Interpretar el diámetro de la vena cava inferior de forma aislada en pacientes bajo ventilación mecánica, con insuficiencia tricuspídea grave o hipertensión pulmonar crónica.",
                ],
                "perlas": [
                    "Un aumento del VTI-TSVI >=10–12 % durante la elevación pasiva de piernas confirma respuesta a volumen sin exponer al paciente a líquidos innecesarios.",
                    "El protocolo VExUS solo se aplica cuando la VCI mide >=2.0 cm y detecta hipertensión venosa orgánica antes de agravar una lesión renal aguda.",
                    "Conectar el trazo de ECG al evaluar la vena hepática en VExUS evita confundir ondas S y D cuando existe taquicardia o arritmia.",
                    "En TVP, un trombo agudo frecuentemente es anecoico: solo la maniobra firme de compresión venosa confirma o descarta su presencia real.",
                    "En procedimientos guiados en eje corto, barre siempre el transductor distalmente para confirmar la punta real de la aguja y nunca su cuerpo.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al cuarto tema del bloque: ultrasonido clínico avanzado POCUS nivel R3. Hoy darás el salto desde las imágenes cualitativas básicas hacia la cuantificación hemodinámica del gasto cardiaco, la función biventricular, el protocolo VExUS, la evaluación de trombosis venosa profunda y la guía ecográfica de procedimientos complejos.",
                "puentes": [
                    "Comencemos midiendo la función del ventrículo izquierdo, el volumen sistólico mediante VTI en el tracto de salida y la respuesta dinámica a precarga.",
                    "Ahora evaluemos el ventrículo derecho con TAPSE, el signo de la D, la presión pulmonar estimada y cómo distinguir cor pulmonale agudo de crónico.",
                    "A continuación desglosaremos el protocolo VExUS paso a paso: filtro de vena cava inferior y patrones Doppler en vena hepática, porta e intrarrenal.",
                    "Integremos todos estos compartimentos hemodinámicos para guiar el choque complejo y la descongestión objetiva en el síndrome cardiorrenal.",
                    "Pasemos a la evaluación compresiva de 3 puntos para trombosis venosa profunda, sus trampas ecográficas y cuándo repetir el estudio.",
                    "Cerremos perfeccionando la guía ecográfica dinámica en tiempo real para catéteres centrales, líneas arteriales y paracentesis o toracocentesis complejas.",
                ],
                "cierre": "Cuando el R3 integra Doppler hemodinámico, VExUS y guía procedimental al pie de la cama, el ultrasonido deja de ser un complemento y se convierte en el estetoscopio fisiológico definitivo del internista.",
            },
            "tarjetas": [
                card("¿Dónde se coloca el volumen de muestra del Doppler pulsado para medir VTI-TSVI y cuál es su rango normal?", "En ventana apical de 5 cámaras justo proximal a la válvula aórtica (ángulo <20°); rango normal 18–22 cm (<14–15 cm indica bajo gasto cardiaco)."),
                card("¿Qué incremento porcentual del VTI-TSVI tras una elevación pasiva de piernas (PLR) predice respuesta positiva a volumen?", "Un aumento del VTI >=10–12 % a los 60–90 segundos de PLR confirma posición en la porción ascendente de la curva de Frank-Starling."),
                card("¿Qué umbrales de MAPSE y EPSS sugieren disfunción sistólica significativa del ventrículo izquierdo en modo M?", "MAPSE lateral <8 mm (normal >=12 mm) y EPSS >10 mm (normal <7 mm, en ausencia de estenosis mitral o insuficiencia aórtica)."),
                card("¿Qué valor de TAPSE indica disfunción sistólica del ventrículo derecho y cómo diferencia el 'signo de la D' sobrecarga de presión frente a volumen?", "TAPSE <17 mm indica disfunción sistólica del VD; aplanamiento septal sistólico señala sobrecarga de presión (TEP/HP) y diastólico sobrecarga de volumen."),
                card("¿Qué hallazgo ecocardiográfico distingue hipertensión pulmonar crónica adaptada de una sobrecarga aguda del ventrículo derecho?", "Un grosor diastólico de la pared libre del VD >5 mm (ventana subcostal) acompañado de PSAP >60 mmHg orienta a cronicidad frente a pared delgada en cor pulmonale agudo."),
                card("¿Cuál es el requisito obligatorio de entrada del protocolo VExUS y qué grado corresponde si no se cumple?", "Diámetro de vena cava inferior >=2.0 cm; si la VCI mide <2.0 cm, el paciente se clasifica directamente como VExUS grado 0."),
                card("En el protocolo VExUS, ¿qué patrones Doppler definen anormalidad GRAVE en vena hepática, vena porta y venas intrarrenales?", "Vena hepática: inversión de onda S (flujo retrógrado sistólico); vena porta: pulsatilidad >=50 %; venas intrarrenales: flujo exclusivamente diastólico."),
                card("¿Qué diferencia a VExUS grado 2 de VExUS grado 3 y cuál es su trascendencia clínica?", "VCI >=2.0 cm más 1 patrón gravemente anormal = grado 2; más >=2 patrones gravemente anormales = grado 3; ambos indican congestión venosa severa con alto riesgo de LRA."),
                card("¿Qué condición hepática puede producir un falso negativo de pulsatilidad portal en el protocolo VExUS?", "La cirrosis hepática avanzada con fibrosis sinusoidal impide la transmisión retrógrada de la onda de presión auricular, atenuando falsamente la pulsatilidad portal."),
                card("¿Cuáles son las tres estaciones anatómicas del protocolo ecográfico extendido de 3 puntos para TVP proximal?", "1) Vena femoral común y unión safenofemoral; 2) bifurcación en vena femoral y femoral profunda; 3) vena poplítea en fosa poplítea hasta su trifurcación."),
                card("¿Por qué la ausencia de material ecogénico intraluminal NO descarta una trombosis venosa profunda aguda en POCUS?", "Porque los trombos agudos suelen ser anecoicos o hipoecoicos; el único criterio definitivo para descartar TVP es la compresibilidad completa con aposición de paredes."),
                card("¿Qué verificación ecográfica obligatoria previene la dilatación arterial inadvertida durante un catéter venoso central?", "Confirmar la guía metálica dentro de la luz venosa (y no en la arteria) tanto en eje corto como en eje largo ANTES de introducir el dilatador."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 67 años hospitalizado por insuficiencia cardiaca descompensada presenta aumento de creatinina de 1.3 a 2.1 mg/dL y diuresis de 25 mL/h. Su POCUS muestra líneas B bilaterales difusas, VCI de 2.4 cm sin colapso, vena hepática con onda S invertida, vena porta con pulsatilidad del 58 % y flujo intrarrenal únicamente diastólico. ¿Cuál es la interpretación y conducta terapéutica correcta?",
                    [
                        "Deshidratación prerrenal por diuréticos; administrar bolo de 1,000 mL de solución Hartmann",
                        "VExUS grado 3 (congestión venosa orgánica severa); contraindicar bolos de líquidos e intensificar descongestión con diurético de asa IV",
                        "VExUS grado 1 sin repercusión renal; suspender diuréticos y observar 48 horas",
                        "Patrón normal de insuficiencia cardiaca crónica que no modifica el manejo de líquidos",
                    ],
                    1,
                    "VCI >=2 cm con tres patrones gravemente anormales define VExUS grado 3; la hipertensión venosa renal impulsa la LRA y exige descongestión intensiva, no volumen.",
                ),
                preg(
                    "Una mujer de 59 años con choque séptico de foco abdominal recibe 2 L de cristaloides y continúa con PAM de 60 mmHg en norepinefrina. En apical 5 cámaras su VTI-TSVI basal es de 15.0 cm y asciende a 15.5 cm tras elevación pasiva de piernas de 90 segundos, mientras aparecen líneas B pulmonares basales. ¿Qué indica este resultado?",
                    [
                        "Cambio de VTI de +3.3 % (<10–12 %): no es respondedora a precarga; evitar más bolos de líquidos y ajustar soporte vasopresor/inotrópico según función cardiaca",
                        "Cambio positivo suficiente para administrar 2 litros adicionales de solución salina",
                        "Error técnico obligatorio porque el VTI siempre debe duplicarse con elevación de piernas",
                        "Indicación absoluta de trombólisis sistémica por choque obstructivo",
                    ],
                    0,
                    "Un incremento del VTI inferior al 10–12 % confirma que el corazón está en la porción plana de la curva de Frank-Starling; más volumen solo agravará el edema pulmonar y la congestión venosa.",
                ),
                preg(
                    "Un varón de 53 años con disnea súbita e hipotensión presenta en POCUS una relación VD:VI de 1.2, TAPSE de 11 mm, aplanamiento sistólico del septum interventricular (signo de la D), pared libre del VD de 3.5 mm y acinesia de pared libre con ápex hiperdinámico. ¿Qué entidad hemodinámica integra con mayor probabilidad?",
                    [
                        "Hipertensión pulmonar crónica bien compensada de larga evolución",
                        "Cor pulmonale agudo por sobrecarga súbita de presión del VD (alta sospecha de tromboembolia pulmonar de alto riesgo)",
                        "Choque hipovolémico puro por hemorragia digestiva oculta",
                        "Estenosis mitral reumática aislada sin compromiso derecho",
                    ],
                    1,
                    "Dilatación del VD, TAPSE <17 mm, signo de la D sistólico, signo de McConnell y pared delgada (<5 mm) son característicos de sobrecarga aguda de presión del VD como en TEP masiva.",
                ),
                preg(
                    "Al realizar el protocolo VExUS en un paciente con insuficiencia tricuspídea torrentosa secundaria a endocarditis derecha, observas inversión franca de la onda S en la vena hepática, pero la vena porta tiene pulsatilidad del 18 % y las venas intrarrenales muestran flujo continuo normal. ¿Cuál es la consideración técnica más importante?",
                    [
                        "Clasificar automáticamente como VExUS grado 3 por la gravedad de la onda hepática",
                        "Reconocer que la insuficiencia tricuspídea severa produce inversión de la onda S hepática por regurgitación directa; integrarla con porta y riñón (solo un territorio grave = VExUS 2, interpretado con cautela)",
                        "Descartar por completo el ultrasonido porque la insuficiencia tricuspídea impide ver la VCI",
                        "Suspender el trazo de ECG porque interfiere con el Doppler pulsado hepático",
                    ],
                    1,
                    "La insuficiencia tricuspídea grave altera específicamente la vena hepática; evaluar los tres territorios en conjunto evita sobreinterpretar un hallazgo aislado.",
                ),
                preg(
                    "Una paciente de 62 años con cáncer de ovario acude con edema unilateral de pierna derecha (puntaje de Wells = 4, probabilidad alta). Le realizas un POCUS de compresión de 3 puntos en femoral común, bifurcación femoral y poplítea que resulta completamente compresible y negativo. ¿Cuál es la conducta clínica segura?",
                    [
                        "Descartar definitivamente TVP y dar de alta sin seguimiento adicional",
                        "No descartar definitivamente TVP ante Wells alto: solicitar Doppler completo de extremidad inferior (incluyendo venas distales/ilíacas) o repetir ecografía en 5–7 días si no se realiza estudio completo",
                        "Iniciar fibrinolisis sistémica inmediata por alta probabilidad clínica",
                        "Solicitar únicamente un dímero D y si sale negativo descartar TVP pese a Wells alto",
                    ],
                    1,
                    "El protocolo de 3 puntos no evalúa venas distales ni pélvicas; ante probabilidad pretest alta con estudio inicial negativo se requiere ultrasonido completo o reevaluación seriada a los 5–7 días.",
                ),
                preg(
                    "Durante la inserción de un catéter venoso central yugular interno derecho guiado por ultrasonido en eje corto, el residente observa un punto brillante dentro de la vena, avanza la guía metálica sin resistencia y se dispone a introducir el dilatador. ¿Qué paso de seguridad indispensable debes exigirle como R3 supervisor?",
                    [
                        "Pasar directamente el dilatador porque la sangre aspirada parecía oscura",
                        "Confirmar mediante ultrasonido que la guía metálica recorre la luz de la vena yugular tanto en eje corto como en eje largo antes de dilatar",
                        "Retirar el transductor y tomar una radiografía portátil de tórax antes de dilatar",
                        "Solicitar una gasometría venosa y esperar 30 minutos sosteniendo la guía",
                    ],
                    1,
                    "La confirmación ecográfica biplanar (eje corto y largo) de la guía metálica intraluminal venosa antes de dilatar es la barrera más eficaz contra la catástrofe de dilatación carotídea.",
                ),
                preg(
                    "Al evaluar a un paciente con ascitis moderada para paracentesis guiada por ultrasonido en cuadrante inferior izquierdo, activas el Doppler color sobre la pared abdominal anterior antes de anestesiar. ¿Qué estructura vascular crítica buscas identificar y evitar para prevenir un hematoma retroperitoneal o de vaina de los rectos?",
                    [
                        "Arteria mesentérica superior",
                        "Arteria epigástrica inferior a lo largo del borde lateral del músculo recto abdominal",
                        "Vena porta principal",
                        "Arteria renal izquierda",
                    ],
                    1,
                    "Identificar la arteria epigástrica inferior con transductor lineal y Doppler color antes de la punción evita una de las complicaciones hemorrágicas más graves de la paracentesis.",
                ),
                preg(
                    "Un paciente de 74 años con disnea aguda y FEVI preservada (60 %) presenta en POCUS líneas B bilaterales difusas y una relación E/e' promedio de 18 en Doppler transmitral/tisular. ¿Qué información hemodinámica fundamental añade la relación E/e' >14?",
                    [
                        "Descarta por completo insuficiencia cardiaca porque la FEVI es de 60 %",
                        "Confirma elevación de presiones de llenado del ventrículo izquierdo, apoyando edema pulmonar cardiogénico por insuficiencia cardiaca con FEVI preservada",
                        "Indica hipovolemia severa con necesidad urgente de expansión con albúmina",
                        "Diagnostica exclusivamente hipertensión arterial pulmonar precapilar",
                    ],
                    1,
                    "Una relación E/e' promedio >14 refleja presiones telediastólicas del VI elevadas y permite identificar edema pulmonar por IC-FEp frente a causas no cardiogénicas de líneas B.",
                ),
            ],
            "caso": {
                "titulo": "POCUS R3 en piso: rescatando un síndrome cardiorrenal mal tratado con líquidos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te interconsultan como R3 por un varón de 65 años ingresado por insuficiencia cardiaca con FEVI 32 % que lleva 24 horas con oliguria (20 mL/h) y creatinina en ascenso de 1.4 a 2.3 mg/dL. El médico de guardia suspendió la furosemida y administró dos bolos de 500 mL de solución salina 'por lesión renal prerrenal', pero el paciente ahora requiere O2 a 5 L/min y tiene PA 96/62 mmHg. Realizas POCUS inmediato: pulmón con líneas B difusas bilaterales, VTI-TSVI de 13 cm y VCI de 2.5 cm sin colapso. ¿Cuál es tu siguiente evaluación ecográfica prioritaria?",
                        "opciones": [
                            {"t": "Administrar un tercer bolo de 500 mL y repetir la VCI en 6 horas", "ok": False, "ir": "n1", "fb": "Peligroso: tiene líneas B difusas y VCI pletórica de 2.5 cm; más volumen agravará el edema pulmonar y la hipertensión venosa renal."},
                            {"t": "Ejecutar el protocolo VExUS completo (Doppler pulsado de vena hepática con ECG, vena porta y venas intrarrenales) y evaluar función del ventrículo derecho (TAPSE)", "ok": True, "ir": "n2", "fb": "Excelente integración POCUS R3: con VCI >=2.0 cm, VExUS cuantificará la congestión venosa orgánica que explica la caída de perfusión renal."},
                            {"t": "Suspender el ultrasonido y pedir una tomografía de abdomen simple para descartar litiasis", "ok": False, "ir": "n1", "fb": "Retrasa el diagnóstico hemodinámico inmediato cuando ya tienes evidencia directa de congestión cardiopulmonar."},
                        ],
                    },
                    "n2": {
                        "texto": "Tu Doppler VExUS muestra onda S invertida en vena hepática, pulsatilidad portal del 68 % y flujo venoso intrarrenal exclusivamente diastólico (VExUS grado 3), con TAPSE de 13 mm y VTI-TSVI de 13 cm. ¿Qué cambio terapéutico inmediato indicas?",
                        "opciones": [
                            {"t": "Mantener suspendidos los diuréticos para 'proteger el riñón' y añadir albúmina IV", "ok": False, "ir": "n2", "fb": "Error fisiopatológico clásico: en VExUS 3 la congestión venosa renal es la causa de la LRA, no la hipovolemia."},
                            {"t": "Suspender líquidos parenterales, reiniciar descongestión intensiva con furosemida IV en bolo/infusión (asociando bloqueo secuencial de nefrona si hay resistencia) y evaluar soporte inotrópico dada la hipoperfusión (VTI 13 cm)", "ok": True, "ir": "n3", "fb": "Conducta de experto: atacas simultáneamente la congestión venosa severa (VExUS 3) y el bajo gasto cardiaco monitorizado por VTI."},
                            {"t": "Colocar un catéter venoso central subclavio a ciegas sin ultrasonido para medir PVC aislada", "ok": False, "ir": "n2", "fb": "Innecesario y riesgoso: ya cuantificaste congestión orgánica grave de forma no invasiva y ningún CVC debe colocarse a ciegas habiendo ultrasonido."},
                        ],
                    },
                    "n3": {
                        "texto": "Decides colocar un acceso venoso central yugular interno derecho guiado por ultrasonido para infusión segura de vasopresor/inotrópico y diurético continuo. Durante la punción en eje corto obtienes retorno venoso oscuro y avanzas la guía metálica suavemente. ¿Qué verificas antes de pasar el dilatador?",
                        "opciones": [
                            {"t": "Introducir el dilatador de inmediato para no perder el acceso", "ok": False, "ir": "n3", "fb": "Nunca dilates sin confirmación ecográfica: el color de la sangre puede engañar en pacientes hipoxémicos."},
                            {"t": "Confirmar con el transductor lineal que la guía metálica se encuentra dentro de la luz de la vena yugular interna tanto en eje corto como en eje largo antes de dilatar", "ok": True, "ir": "fin", "fb": "Seguridad procedimental impecable: verificas la guía en dos planos eliminando el riesgo de lesión carotídea."},
                            {"t": "Confirmar únicamente por palpación del pulso carotídeo contralateral", "ok": False, "ir": "n3", "fb": "La palpación no descarta punción arterial ni trayectoria aberrante de la guía."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con maestría hemodinámica. Identificaste congestión venosa severa (VExUS 3) y bajo gasto por VTI, revertiste un manejo hídrico perjudicial y aseguraste un acceso venoso central con verificación ecográfica biplanar.",
                    },
                },
            },
            "guias": [
                {"nombre": "Society of Hospital Medicine (SHM) — Position Statement on Point-of-Care Ultrasound for Hospitalists", "anio": 2019, "url": "https://shmpublications.onlinelibrary.wiley.com/doi/10.12788/jhm.3073"},
                {"nombre": "Beaubien-Souligny W et al. — Quantifying Systemic Congestion with Point-of-Care Ultrasound: Development of the VExUS Grading System (Ultrasound J)", "anio": 2020, "url": "https://theultrasoundjournal.springeropen.com/articles/10.1186/s13089-020-00163-w"},
                {"nombre": "American Society of Echocardiography (ASE) — Recommendations for Cardiac Point-of-Care Ultrasound Nomenclature", "anio": 2022, "url": "https://www.onlinejase.com/article/S0894-7317(22)00193-4/fulltext"},
                {"nombre": "SHM — Recommendations on the Use of Ultrasound Guidance for Central and Peripheral Vascular Access in Adults", "anio": 2019, "url": "https://shmpublications.onlinelibrary.wiley.com/doi/10.12788/jhm.3119"},
                {"nombre": "Needleman L et al. — Ultrasound for Lower Extremity Deep Venous Thrombosis: Multidisciplinary Recommendations (Circulation)", "anio": 2018, "url": "https://www.ahajournals.org/doi/10.1161/CIRCULATIONAHA.117.030687"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 5: Docencia clínica al pie de cama
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b7-docencia-clinica-bedside",
            "numero": 5,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Docencia clínica al pie de cama",
            "subtitulo": "Supervisión graduada de residentes menores e internos, microhabilidades pedagógicas (OMP/SNAPPS), retroalimentación efectiva y sesiones clínico-patológicas",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Modelo Janicik-Fletcher de docencia al pie de cama, One-Minute Preceptor, SNAPPS, supervisión graduada ACGME, retroalimentación R2C2 y sesiones CPC/M&M",
            "preguntaInicial": "A las 8:00 a.m. lideras un pase de visita con 20 pacientes, dos R1 sobrecargados y tres médicos internos; uno de los R1 presenta un caso confuso sin haber explorado el abdomen y otro cometió un error de conciliación ayer: ¿cómo enseñas al pie de cama en menos de 5 minutos sin humillarlos, gradúas su supervisión y entregas retroalimentación que transforme su desempeño?",
            "resumen": {
                "intro": "Estudios clásicos en educación médica demuestran que hasta un tercio del aprendizaje clínico real de estudiantes, internos y residentes de primer año proviene directamente de sus residentes superiores. En el R3, enseñar se convierte en una competencia nuclear indisoluble de la seguridad del paciente. Esta lección brinda herramientas basadas en evidencia pedagógica para conducir docencia estructurada al pie de cama, aplicar One-Minute Preceptor y SNAPPS, graduar supervisión clínica, entregar retroalimentación accionable y dirigir sesiones clínico-patológicas y de morbimortalidad.",
                "secciones": [
                    {
                        "titulo": "1. Fundamentos de la docencia al pie de cama y seguridad psicológica",
                        "rotulos": [
                            "Aprendizaje adulto y Kolb",
                            "Modelo de 3 fases Janicik",
                            "Paciente como socio activo",
                            "Seguridad psicológica",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-docencia-bedside",
                            "Marco integral de docencia clínica para el R3: fases al pie de cama, OMP/SNAPPS, supervisión ACGME, retroalimentación R2C2 y sesiones CPC.",
                        ),
                        "puntos": [
                            "La docencia al pie de cama (bedside teaching) es irremplazable porque integra en tiempo real tres competencias que ninguna aula sustituye: habilidades de comunicación empática, semiología física verificable y razonamiento clínico aplicado a un ser humano concreto. Se sustenta en la andragogía de Knowles —los aprendices adultos retienen mejor conocimientos inmediatamente relevantes para resolver problemas reales— y en el ciclo experiencial de Kolb (experiencia concreta, observación reflexiva, conceptualización abstracta y experimentación activa).",
                            "Para vencer la falta de tiempo y la improvisación en el pase de visita, el modelo de tres fases de Janicik y Fletcher organiza el encuentro en menos de diez minutos: 1) Preparación previa fuera de la habitación (asignar un objetivo único claro —ej. 'hoy verificaremos ingurgitación yugular y reflejo hepatoyugular'— y roles definidos); 2) Encuentro con el paciente centrado en respeto y modelaje clínico; y 3) Debriefing breve fuera del cuarto para sintetizar aprendizajes y entregar retroalimentación sin exponer al aprendiz.",
                            "Incluir al paciente como socio activo transforma la experiencia: siempre se solicita su permiso explícito, se presenta por nombre y función a cada integrante del equipo, se explica con lenguaje comprensible evitando jerga alarmante ('masa maligna', 'paciente terminal') y se le invita a corregir datos de su historia. Contrario al mito hospitalario, las encuestas muestran que la gran mayoría de los pacientes percibe mayor calidad y confianza cuando el equipo examina y enseña respetuosamente a su lado.",
                            "Ningún aprendizaje profundo florece bajo humillación pública. El 'pimping' tóxico —lanzar preguntas rebuscadas para exhibir ignorancia y reafirmar jerarquía— induce ansiedad, bloqueo cognitivo y ocultamiento peligroso de errores clínicos. En contraste, establecer seguridad psicológica mediante preguntas socráticas calibradas al nivel del aprendiz, normalizar la frase 'no lo sé, vamos a verificarlo juntos' y validar dudas oportunas protege simultáneamente el aprendizaje y la seguridad del paciente.",
                        ],
                    },
                    {
                        "titulo": "2. Microhabilidades docentes en tiempo real: One-Minute Preceptor y SNAPPS",
                        "rotulos": [
                            "Compromiso y sustento (OMP)",
                            "Regla general y refuerzo",
                            "Corrección constructiva",
                            "Modelo SNAPPS centrado en aprendiz",
                        ],
                        "puntos": [
                            "El modelo del Preceptor de Un Minuto (One-Minute Preceptor, OMP) de Neher permite diagnosticar simultáneamente al paciente y al razonamiento del residente menor en menos de cinco minutos mediante cinco microhabilidades secuenciales. Comienza con dos pasos diagnósticos: 1) Obtener un compromiso ('¿qué diagnóstico o conducta consideras más probable?'), evitando rescatar prematuramente al aprendiz; y 2) Explorar la evidencia de soporte ('¿qué hallazgos te llevaron a esa conclusión?'), revelando aciertos lógicos y brechas ocultas de conocimiento.",
                            "Los tres pasos siguientes son terapéuticos para el aprendizaje: 3) Enseñar una regla general breve y transferible (un concepto perla aplicable a futuros casos, evitando conferencias exhaustivas que saturan la memoria de trabajo); 4) Reforzar específicamente lo bien hecho ('tu síntesis cronológica y el cálculo del índice de Wells fueron muy claros'); y 5) Corregir errores de forma oportuna, específica y sin descalificación personal, señalando cómo hacerlo mejor la próxima vez.",
                            "El modelo SNAPPS —particularmente eficaz en consulta externa y con R1 avanzados o R2— invierte el protagonismo entregando el guion al propio aprendiz en seis pasos estructurados: Resumir brevemente historia y exploración (Summarize), Reducir el diferencial a dos o tres hipótesis relevantes (Narrow), Analizar comparativamente argumentos a favor y en contra (Analyze), Sondear activamente al preceptor sobre sus dudas o incertidumbres (Probe), Planear el manejo (Plan) y Seleccionar un tema breve de autoestudio dirigido (Select).",
                            "Elegir entre OMP y SNAPPS depende del contexto y madurez del aprendiz: el OMP brilla en guardias rápidas y con internos o R1 iniciales que requieren estructura guiada por el R3, mientras SNAPPS cultiva autonomía intelectual y metacognición en residentes con mayor dominio semiológico. Combinarlos con la técnica de 'pensar en voz alta' (modelar explícitamente cómo ponderas probabilidades pretest y descartas diagnósticos letales) hace visible el razonamiento experto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un R1 presenta a una paciente con fiebre y disnea diciendo solo 'creo que tiene neumonía, le pedí radiografía y le inicié ceftriaxona'. Aplicando los primeros tres pasos del One-Minute Preceptor, ¿qué tres intervenciones breves haces?",
                            "respuesta": "1) Ya hubo compromiso ('neumonía'), así que pasas a explorar sustento ('¿qué datos de la exploración y gravedad apoyan neumonía frente a TEP o insuficiencia cardiaca?'); 2) verificas su razonamiento sobre severidad y cobertura; 3) enseñas una sola regla general transferible (ej. estratificar con CURB-65 y cubrir atípicos en hospitalizados), antes de reforzar aciertos y corregir el esquema.",
                        },
                    },
                    {
                        "titulo": "3. Supervisión graduada, delegación segura y aprendiz en dificultad",
                        "rotulos": [
                            "Niveles de supervisión ACGME",
                            "Confianza basada en EPAs",
                            "Seguridad en procedimientos",
                            "Detección de aprendiz en dificultad",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Docencia clínica al pie de cama: equipo intergeneracional junto al paciente como socio activo, supervisión graduada y ciclo continuo de retroalimentación.",
                        ),
                        "puntos": [
                            "La supervisión clínica efectiva equilibra dos objetivos irrenunciables: garantizar la seguridad inmediata del paciente y permitir el crecimiento progresivo hacia la autonomía. El marco ACGME clasifica la supervisión en cuatro niveles: supervisión directa (presencia física continua observando), indirecta con disponibilidad directa inmediata (el supervisor está en el hospital listo para acudir en minutos), indirecta con disponibilidad remota y supervisión a posteriori (revisión posterior de notas y decisiones).",
                            "El error más frecuente en servicios saturados es otorgar autonomía automáticamente por antigüedad en el calendario en lugar de basarla en competencia demostrada. El modelo de Actividades Profesionales Confiables (EPAs) evalúa si el interno o R1 ha demostrado consistentemente conocimientos, destrezas, honestidad sobre sus límites y capacidad de pedir ayuda oportuna antes de delegar tareas críticas como traspasos de guardia, ajustes de insulina o manejo inicial de deterioro agudo.",
                            "En procedimientos invasivos (paracentesis, toracocentesis, punción lumbar, accesos vasculares), el paradigma obsoleto 'ver uno, hacer uno, enseñar uno' fue sustituido por entrenamiento escalonado basado en simulación y dominio (mastery learning): revisión teórica de anatomía y consentimiento, práctica supervisada en simulador con lista de cotejo, ejecución inicial bajo supervisión directa estrecha del R3 o adscrito y transición gradual solo tras demostrar consistencia sin incidentes.",
                            "Identificar tempranamente al aprendiz en dificultad —usando el marco SOAP académico: brechas de conocimientos, habilidades clínicas, organización/eficiencia o profesionalismo/actitud— permite intervenir antes de un evento adverso o fracaso formativo. El R3 documenta observaciones objetivas de conducta (sin etiquetas personales), conversa en privado con empatía explorando factores estresores o fatiga, diseña un plan concreto de remediación a corto plazo y escala oportunamente al jefe de residentes o profesor titular.",
                        ],
                    },
                    {
                        "titulo": "4. Retroalimentación clínica efectiva y evaluación directa (Mini-CEX)",
                        "rotulos": [
                            "Más allá del 'sándwich'",
                            "Modelo Ask-Tell-Ask y R2C2",
                            "Características de calidad",
                            "Mini-CEX y DOPS en piso",
                        ],
                        "puntos": [
                            "La retroalimentación es el motor más potente del aprendizaje clínico, pero fracasa cuando es tardía, genérica ('muy bien, sigue así') o usa la obsoleta 'técnica del sándwich' (elogio artificial–crítica–elogio), percibida como insincera y diluyente del mensaje correctivo central. La retroalimentación moderna es un diálogo bidireccional de coaching orientado al crecimiento futuro (feedforward), no un veredicto unilateral.",
                            "Dos modelos estructuran conversaciones productivas incluso tras errores: Ask-Tell-Ask (pedir autoevaluación, compartir hechos observados y preguntar qué estrategia aplicará en el próximo turno) y el modelo R2C2 de Sargeant —construir Relación, explorar Reacciones emocionales, revisar el Contenido con claridad y Co-crear un plan de Coaching— especialmente útil cuando la retroalimentación resulta difícil o inesperada.",
                            "Para generar cambio conductual real debe cumplir seis criterios: basarse en observación directa (no rumores), entregarse pronto y en privado, focalizarse en una o dos conductas observables y modificables (nunca rasgos de personalidad), explicar su impacto clínico en el paciente, fomentar autorreflexión y cerrar con un compromiso concreto verificable en la siguiente guardia.",
                            "Integrar evaluaciones formativas breves en el trabajo cotidiano como Mini-CEX (observación directa de 10–15 min de interrogatorio, exploración, juicio clínico y comunicación seguida de 5 min de retroalimentación) y DOPS (observación directa de procedimientos) convierte la evaluación en desarrollo continuo vinculado al paciente real.",
                        ],
                        "ejercicio": {
                            "pregunta": "Observas que un médico interno interrumpe repetidamente a una paciente anciana durante el interrogatorio y lee una lista cerrada de preguntas sin mirarla. Al salir de la habitación aplicas Ask-Tell-Ask: ¿cómo formulas la intervención en menos de 2 minutos?",
                            "respuesta": "Ask: '¿Cómo sentiste el flujo del interrogatorio con la señora?'. Tell: 'Noté que estructuraste bien los antecedentes, pero al interrumpirla en los primeros 30 segundos y mirar la libreta se cohibió y omitió referir su ortopnea; dejar 60 segundos de narrativa abierta mejora tanto el vínculo como el diagnóstico'. Ask: '¿Qué harás distinto en el próximo ingreso para darle ese espacio inicial?'.",
                        },
                    },
                    {
                        "titulo": "5. Presentación de sesiones clínico-patológicas (CPC) y morbimortalidad (M&M)",
                        "rotulos": [
                            "Arquitectura de una CPC",
                            "Discusión probabilística",
                            "Correlación anatomopatológica",
                            "Sesiones M&M con cultura justa",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b7-svg-docencia-bedside",
                            "Guía metodológica para estructurar sesiones clínico-patológicas (CPC) de alto rendimiento y sesiones de morbimortalidad centradas en sistemas.",
                        ),
                        "puntos": [
                            "La sesión clínico-patológica (CPC, tradición de Cabot en el Massachusetts General Hospital) constituye la máxima vitrina del razonamiento diagnóstico en Medicina Interna. Presenta el caso cronológicamente con rigor semiológico y datos crudos (laboratorios seriados, ECG e imágenes clave), ocultando deliberadamente el diagnóstico final hasta el desenlace para razonar bajo incertidumbre real y evitar el sesgo retrospectivo (hindsight bias).",
                            "Al asumir el rol de discutidor de una CPC, el R3 formula una representación sintética del problema con calificadores semánticos precisos, elige un hallazgo pivote —ej. fiebre prolongada con pancitopenia y ferritina extrema— y despliega un diferencial jerarquizado por probabilidad y fisiopatología, descartando hipótesis con argumentos específicos hasta comprometerse explícitamente con un diagnóstico principal y su prueba confirmatoria.",
                            "El momento culminante contrasta el razonamiento clínico con el veredicto definitivo de patología, microbiología o biología molecular, integrando los mecanismos fisiopatológicos que explican cada signo atípico. Una sesión excelente cierra con tres a cinco perlas clínicas accionables y evidencia vigente aplicable desde el siguiente pase de visita.",
                            "Por su parte, las sesiones de Morbimortalidad (M&M) modernas abandonan el formato punitivo de culpa para convertirse en laboratorios de aprendizaje sistémico. El R3 presenta la línea de tiempo objetiva del evento adverso, analiza sesgos cognitivos (cierre prematuro, anclaje) y fallas latentes del sistema (traspasos, sobrecarga, falta de alertas), evita señalar culpables y propone mejoras verificables para el servicio.",
                        ],
                    },
                    {
                        "titulo": "6. Liderazgo docente del R3, eficiencia del pase de visita y bienestar del equipo",
                        "rotulos": [
                            "Modelaje de profesionalismo",
                            "Pase de visita docente ágil",
                            "Detección de burnout",
                            "Portafolio docente hacia R4",
                        ],
                        "puntos": [
                            "Más allá del currículo formal, internos y R1 absorben constantemente el 'currículo oculto': la manera en que su R3 trata a enfermería, responde ante pacientes difíciles, protege la confidencialidad en pasillos y admite sus propias equivocaciones. Modelar humildad intelectual, puntualidad, empatía genuina y rigor ético bajo presión ejerce una influencia formativa más duradera que cualquier diapositiva.",
                            "Organizar un pase de visita ágil y docente exige planeación intencional: priorizar desde el pre-pase (pacientes inestables y altas tempranas primero), elegir solo uno o dos 'pacientes docentes' por mañana para aplicar bedside teaching u OMP de cinco minutos, asignar micro-investigaciones clínicas de dos minutos para compartir al día siguiente y proteger horarios de alimentación y descanso.",
                            "El R3 ocupa una posición privilegiada para detectar tempranamente burnout, privación severa de sueño, agotamiento emocional, cinismo hacia los pacientes o sufrimiento psicológico en residentes menores e internos. Distribuir cargas equitativamente, realizar pausas reflexivas o debriefing tras reanimaciones fallidas y facilitar acceso confidencial a redes institucionales de apoyo psicológico previene crisis graves y errores médicos.",
                            "Consolidar estas competencias prepara directamente al R3 para el liderazgo integral del cuarto año. Llevar un portafolio docente —registrando sesiones CPC impartidas, evaluaciones Mini-CEX completadas, retroalimentación de residentes menores y mejoras educativas en el servicio— transforma la experiencia diaria en una trayectoria académica sólida y medible.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Caja de herramientas de docencia clínica al pie de cama (Nivel R3)",
                    "columnas": ["Herramienta pedagógica", "Estructura / Pasos clave", "Mejor escenario de aplicación"],
                    "filas": [
                        ["Janicik-Fletcher", "Preparación previa -> Encuentro centrado -> Debriefing externo", "Docencia al pie de cama en pase de visita (<10 min)"],
                        ["One-Minute Preceptor", "Compromiso, sustento, regla general, reforzar, corregir", "Presentaciones breves en piso y guardias con MIP/R1"],
                        ["Modelo SNAPPS", "Summarize, Narrow, Analyze, Probe, Plan, Select", "Consulta externa y residentes R1 avanzados / R2"],
                        ["Ask-Tell-Ask / R2C2", "Autoevaluación -> Observación específica -> Plan co-creado", "Retroalimentación formativa y manejo de errores"],
                        ["Mini-CEX / DOPS", "Observación directa 10–15 min + feedback inmediato 5 min", "Evaluación de competencias clínicas y procedimientos"],
                    ],
                },
                "banderas_rojas": [
                    "Practicar 'pimping' humillante frente al paciente o al grupo, destruyendo la seguridad psicológica e incentivando que los residentes menores oculten dudas o errores.",
                    "Corregir públicamente errores técnicos de un interno frente al paciente en lugar de intervenir con tacto y realizar el debriefing correctivo en privado.",
                    "Delegar procedimientos invasivos o decisiones críticas únicamente por antigüedad sin haber verificado competencia previa ni mantener supervisión proporcionada.",
                    "Convertir una sesión de morbimortalidad (M&M) en un juicio personal de culpabilidad en lugar de analizar sesgos cognitivos y fallas latentes del sistema.",
                ],
                "perlas": [
                    "La docencia al pie de cama excelente dura menos de diez minutos si defines un solo objetivo antes de entrar y realizas el debriefing fuera de la habitación.",
                    "En el One-Minute Preceptor, resistir la tentación de dar la respuesta inmediata y pedir primero un compromiso revela exactamente dónde necesita ayuda tu aprendiz.",
                    "La retroalimentación específica, oportuna y basada en observación directa (Ask-Tell-Ask o R2C2) supera radicalmente al elogio genérico y a la técnica del sándwich.",
                    "La supervisión graduada no se asigna por calendario, sino por confianza demostrada en actividades profesionales confiables (EPAs).",
                    "Una gran sesión CPC enseña a pensar bajo incertidumbre real: comprométete con una hipótesis principal antes de abrir el sobre de patología.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 7 de Medicina Interna R3 con una competencia que multiplica tu impacto en todo el hospital: la docencia clínica al pie de cama. Hoy aprenderás a estructurar encuentros docentes breves, dominar el One-Minute Preceptor y SNAPPS, graduar la supervisión, ofrecer retroalimentación transformadora y conducir sesiones CPC y M&M memorables.",
                "puentes": [
                    "Comencemos por la arquitectura de la docencia al pie de cama según Janicik-Fletcher, el rol activo del paciente y la construcción de seguridad psicológica.",
                    "Ahora practiquemos las dos herramientas estrella de enseñanza clínica en tiempo real: el One-Minute Preceptor y el modelo SNAPPS.",
                    "Revisemos cómo graduar la supervisión clínica según los niveles ACGME y las EPAs, y cómo intervenir temprano ante un aprendiz en dificultad.",
                    "Transformemos nuestra forma de dar retroalimentación pasando de la obsoleta técnica del sándwich a los modelos Ask-Tell-Ask, R2C2 y la observación directa Mini-CEX.",
                    "Estructuremos sesiones clínico-patológicas (CPC) que afilen el razonamiento probabilístico y sesiones de morbimortalidad centradas en sistemas y cultura justa.",
                    "Concluyamos integrando el liderazgo docente del R3, el currículo oculto positivo, la agilidad del pase de visita y el cuidado del bienestar del equipo.",
                ],
                "cierre": "Enseñar bien al pie de cama honra la esencia histórica de la Medicina Interna: formas médicos más capaces y humanos mientras elevas directamente la seguridad de cada paciente en tu sala.",
            },
            "tarjetas": [
                card("¿Cuáles son las tres fases del modelo de Janicik y Fletcher para la docencia clínica al pie de cama?", "1) Preparación previa (objetivo único y roles); 2) Encuentro respetuoso centrado en el paciente; 3) Debriefing y retroalimentación fuera de la habitación."),
                card("¿Qué son las cinco microhabilidades del modelo One-Minute Preceptor (OMP) de Neher?", "1) Lograr compromiso; 2) explorar razonamiento de soporte; 3) enseñar una regla general; 4) reforzar lo bien hecho; 5) corregir errores de forma constructiva."),
                card("¿Qué representan las seis letras del modelo docente SNAPPS centrado en el aprendiz?", "Summarize (resumir), Narrow (reducir diferencial), Analyze (analizar opciones), Probe (sondear dudas al preceptor), Plan (planear manejo) y Select (elegir tema de estudio)."),
                card("¿Por qué el 'pimping' humillante perjudica directamente la seguridad del paciente en un servicio hospitalario?", "Destruye la seguridad psicológica, bloquea el aprendizaje y provoca que internos y R1 oculten dudas o errores críticos por miedo a ser exhibidos."),
                card("¿Cuáles son los cuatro niveles de supervisión clínica definidos por el marco ACGME?", "Directa (presencia física), indirecta con disponibilidad directa inmediata, indirecta con disponibilidad remota y supervisión a posteriori."),
                card("¿Qué es una Actividad Profesional Confiable (EPA) en la supervisión graduada de residentes?", "Una unidad de práctica clínica esencial que puede delegarse progresivamente sin supervisión directa solo cuando el aprendiz ha demostrado competencia confiable y límites seguros."),
                card("¿Por qué se recomienda abandonar la 'técnica del sándwich' al entregar retroalimentación clínica?", "Porque los aprendices la perciben como artificial, genera desconfianza hacia el elogio inicial y diluye el mensaje correctivo accionable."),
                card("¿Qué cuatro fases estructuran el modelo R2C2 de retroalimentación y coaching clínico?", "Construir Relación, explorar Reacciones emocionales, revisar el Contenido observado y Co-crear un plan de Coaching accionable."),
                card("¿En qué consiste el instrumento de evaluación formativa Mini-CEX en Medicina Interna?", "Observación directa breve (10–15 min) de un encuentro clínico real evaluando entrevista, exploración, juicio clínico y profesionalismo, seguida de 5 min de retroalimentación inmediata."),
                card("¿Qué sesgo retrospectivo busca evitar el diseño clásico de una sesión clínico-patológica (CPC)?", "El sesgo de retrospectiva (hindsight bias), manteniendo oculto el desenlace definitivo para obligar a razonar bajo incertidumbre diagnóstica real."),
                card("¿Cuál es la diferencia fundamental entre una sesión de Morbimortalidad (M&M) tradicional punitiva y una M&M moderna de alta calidad?", "La M&M moderna aplica cultura justa para identificar sesgos cognitivos y fallas latentes del sistema con propuestas de mejora, en lugar de buscar culpables individuales."),
                card("¿Qué es el 'currículo oculto' en la residencia médica y qué papel juega el R3 en él?", "El conjunto de actitudes, trato al paciente, trabajo en equipo y hábitos éticos transmitidos implícitamente mediante el ejemplo cotidiano del residente superior."),
            ],
            "preguntas": [
                preg(
                    "Durante el pase de visita decides enseñar la exploración de la presión venosa yugular al pie de la cama de un paciente con insuficiencia cardiaca usando el modelo de Janicik y Fletcher. ¿Qué secuencia refleja fielmente esta metodología?",
                    [
                        "Entrar sin avisar al paciente, interrogar agresivamente al interno frente a él y discutir sus errores dentro de la habitación",
                        "Acordar antes el objetivo único y roles, pedir permiso al paciente presentándole al equipo en lenguaje claro, modelar la maniobra y realizar el debriefing fuera de la habitación",
                        "Leer un artículo de 20 minutos junto a la cama sin examinar al paciente",
                        "Delegar el examen al R1 sin observarlo y evaluarlo un mes después por escrito",
                    ],
                    1,
                    "Janicik-Fletcher protege el tiempo y la dignidad de paciente y aprendiz separando preparación previa, encuentro respetuoso y debriefing externo.",
                ),
                preg(
                    "Un R1 te presenta un caso de anemia macrocítica y pregunta directamente '¿qué estudios le pido?'. Aplicando el primer paso del One-Minute Preceptor (OMP), ¿cuál es tu mejor respuesta docente?",
                    [
                        "Dictarle de inmediato la lista completa de siete laboratorios para ahorrar tiempo",
                        "Pedirle que se comprometa primero: 'Antes de decírtelo, ¿cuáles son tus dos causas más probables y qué prueba inicial pedirías para diferenciarlas?'",
                        "Decirle que lo busque en internet y volver en la tarde",
                        "Cuestionarlo frente a enfermería por no saberlo de memoria en el primer mes",
                    ],
                    1,
                    "Lograr compromiso (get a commitment) activa el razonamiento del aprendiz y permite diagnosticar sus lagunas exactas antes de enseñar.",
                ),
                preg(
                    "Un residente de segundo año con buen desempeño en consulta externa presenta ordenadamente un caso de artritis oligoarticular, reduce el diferencial a tres entidades, compara argumentos a favor y en contra, te pregunta sobre el rendimiento de la artrocentesis en su escenario, propone el plan y elige revisar criterios de espondiloartritis. ¿Qué modelo docente está ejecutando?",
                    [
                        "Técnica del sándwich",
                        "Modelo SNAPPS centrado en el aprendiz",
                        "Evaluación sumativa de opción múltiple",
                        "Supervisión a posteriori sin retroalimentación",
                    ],
                    1,
                    "SNAPPS (Summarize, Narrow, Analyze, Probe, Plan, Select) empodera al aprendiz para liderar el razonamiento clínico y dirigir preguntas específicas al preceptor.",
                ),
                preg(
                    "Un R1 de tercer mes ha realizado únicamente una paracentesis en simulador y ninguna en pacientes reales. Durante una guardia nocturna te avisa que hará solo una paracentesis en un paciente cirrótico con coagulopatía porque 'ya vio dos en la mañana'. ¿Qué nivel de supervisión ACGME corresponde exigir?",
                    [
                        "Supervisión a posteriori revisando la nota a la mañana siguiente",
                        "Supervisión indirecta remota por teléfono",
                        "Supervisión directa con presencia física continua hasta que demuestre competencia confiable (EPA) y seguridad técnica",
                        "Ninguna supervisión, aplicando la regla 'ver uno, hacer uno, enseñar uno'",
                    ],
                    2,
                    "Los procedimientos invasivos iniciales requieren supervisión directa presencial tras práctica simulada; delegar sin competencia verificada compromete la seguridad del paciente.",
                ),
                preg(
                    "Tras observar directamente a un interno entregar un pase de guardia desordenado que omitió un potasio crítico de 6.1 mEq/L, deseas darle retroalimentación efectiva usando Ask-Tell-Ask. ¿Qué enfoque cumple las mejores prácticas pedagógicas?",
                    [
                        "Decirle en el pasillo frente a sus compañeros: 'Eres muy descuidado y vas a dañar a un paciente'",
                        "Citarlo en privado pronto, pedir su autoevaluación, describir el hecho observado (omisión del K+ crítico y su riesgo) y acordar el uso estructurado del formato I-PASS en la siguiente entrega",
                        "Usar la técnica del sándwich diciendo únicamente que 'lo hizo excelente' para no desmotivarlo",
                        "Esperar hasta la evaluación semestral escrita para mencionarlo por primera vez",
                    ],
                    1,
                    "La retroalimentación de alto impacto es privada, oportuna, específica sobre conductas observables (no rasgos personales) y culmina en un plan concreto verificable.",
                ),
                preg(
                    "Al preparar la discusión principal de una sesión clínico-patológica (CPC) departamental de Medicina Interna, ¿qué elemento pedagógico maximiza el valor formativo para la audiencia?",
                    [
                        "Revelar el diagnóstico histopatológico desde la segunda diapositiva para facilitar la exposición",
                        "Presentar 40 diagnósticos alfabéticamente sin descartar ninguno",
                        "Construir una representación sintética del problema con calificadores semánticos, jerarquizar el diferencial alrededor de un hallazgo pivote y comprometerse con un diagnóstico antes del veredicto patológico",
                        "Omitir los datos discordantes para que el caso parezca obvio desde el inicio",
                    ],
                    2,
                    "La CPC entrena el razonamiento bajo incertidumbre real: comprometerse explícitamente con un análisis probabilístico antes de conocer la patología neutraliza el sesgo de retrospectiva.",
                ),
                preg(
                    "En una sesión de Morbimortalidad (M&M) tras un retraso de 6 horas en la administración de antibióticos en choque séptico, un adscrito pregunta insistentemente '¿quién exactamente olvidó pasar la orden?'. Como R3 coordinador de la sesión, ¿cómo rediriges productivamente la discusión?",
                    [
                        "Señalar por nombre al interno de guardia para cerrar el caso rápidamente",
                        "Reenfocar la sesión hacia cultura justa analizando la línea de tiempo, los sesgos de anclaje inicial y las barreras del sistema (disponibilidad de farmacia, comunicación médico-enfermería) para proponer una mejora medible",
                        "Suspender definitivamente las sesiones de M&M para evitar incomodidades",
                        "Atribuir el retraso únicamente a la gravedad basal del paciente sin analizar procesos",
                    ],
                    1,
                    "Las sesiones M&M basadas en cultura justa transforman eventos adversos en rediseños de procesos y aprendizaje colectivo, evitando la búsqueda estéril de chivos expiatorios.",
                ),
                preg(
                    "Notas que un R1 habitualmente comprometido lleva dos semanas irritable con los pacientes, comete olvidos repetidos en notas y comenta sentirse 'vacío y sin sentido'. ¿Cuál es la intervención de liderazgo más adecuada del R3?",
                    [
                        "Aumentarle la carga de ingresos para 'fortalecer su carácter'",
                        "Ignorarlo porque el agotamiento es una parte inevitable e inmodificable de la residencia",
                        "Mantener una conversación privada empática para explorar signos de burnout o depresión, ajustar temporalmente cargas críticas si comprometen seguridad y conectarlo con apoyo confidencial institucional y jefatura",
                        "Exponer su bajo rendimiento frente a todo el equipo en el pase de visita matutino",
                    ],
                    2,
                    "El burnout afecta tanto la salud mental del residente como la seguridad del paciente; la detección precoz, empatía, apoyo confidencial y gestión segura de cargas son deberes del liderazgo docente.",
                ),
            ],
            "caso": {
                "titulo": "Pase de visita R3: docencia ágil, supervisión segura y retroalimentación R2C2",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Inicias el pase de visita matutino a cargo de dos R1 y dos internos con 18 pacientes. Un R1 presenta a un varón de 56 años con derrame pleural unilateral de etiología no filiada diciendo únicamente: 'Le pedí radiografía y creo que es insuficiencia cardiaca; ¿qué hacemos?'. El tiempo apremia y notas que aún no ha explorado la semiología respiratoria dirigida. ¿Cómo aplicas el One-Minute Preceptor al pie de cama?",
                        "opciones": [
                            {"t": "Exhibir al R1 frente al paciente preguntándole los 12 criterios bioquímicos raros de derrame pleural hasta que guarde silencio", "ok": False, "ir": "n1", "fb": "El 'pimping' humillante destruye la seguridad psicológica y deteriora la confianza del paciente en el equipo."},
                            {"t": "Indicarle fuera de la habitación que hoy explorarán juntos matidez y transmisión vocal, explorar qué datos apoyan o contradicen IC (derrame unilateral sin cardiomegalia), enseñar una regla breve sobre criterios de Light y reforzar su claridad", "ok": True, "ir": "n2", "fb": "Excelente integración de Janicik-Fletcher y OMP: mantienes seguridad psicológica, diagnosticas su razonamiento y enseñas una perla transferible en menos de 5 minutos."},
                            {"t": "Dictarle todas las órdenes en silencio sin hacer preguntas para terminar el pase 3 minutos antes", "ok": False, "ir": "n1", "fb": "Rescatar automáticamente al aprendiz resuelve el pendiente inmediato pero perpetúa su dependencia y brecha diagnóstica."},
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido confirma un derrame pleural moderado que requiere toracocentesis diagnóstica. El R1 te comenta entusiasmado que vio realizar una toracocentesis la semana pasada y ofrece hacerla ahora solo mientras tú vas a sesión radiológica. ¿Cómo ejerces la supervisión graduada ACGME?",
                        "opciones": [
                            {"t": "Autorizarlo a realizarla solo con supervisión telefónica para fomentar su autonomía temprana", "ok": False, "ir": "n2", "fb": "Grave riesgo de seguridad: haber observado un procedimiento no otorga competencia ni autoriza supervisión remota."},
                            {"t": "Mantener supervisión directa presencial: revisar juntos consentimiento, lista de cotejo y ultrasonido pleural, y guiarlo paso a paso junto a la cama (o realizarla modelando si aún no domina los pasos previos)", "ok": True, "ir": "n3", "fb": "Supervisión ejemplar basada en EPAs y seguridad del paciente: proteges al enfermo mientras construyes la competencia real del R1."},
                            {"t": "Prohibirle participar en cualquier procedimiento durante todo el R1 para evitar complicaciones", "ok": False, "ir": "n2", "fb": "Negar oportunidades supervisadas impide el desarrollo progresivo de habilidades clínicas esenciales."},
                        ],
                    },
                    "n3": {
                        "texto": "Al terminar la jornada, revisas que el otro R1 olvidó suspender la enoxaparina profiláctica en una paciente que inició hemorragia digestiva leve, situación que lograste corregir a tiempo. El R1 se nota tenso y a la defensiva cuando le pides hablar. ¿Cómo conduces la retroalimentación con el modelo R2C2 / Ask-Tell-Ask?",
                        "opciones": [
                            {"t": "Usar la técnica del sándwich diciendo 'eres el mejor R1 del hospital, solo se te pasó un detallito sin importancia, sigue así'", "ok": False, "ir": "n3", "fb": "La técnica del sándwich minimiza un riesgo real de seguridad y se percibe poco genuina, sin generar plan de mejora."},
                            {"t": "En un espacio privado, iniciar con relación empática, escuchar su reacción emocional, describir objetivamente la omisión observada y su impacto potencial, y co-crear un hábito verificable (revisión diaria obligatoria de anticoagulantes en cada nota)", "ok": True, "ir": "fin", "fb": "Retroalimentación de alto calibre (R2C2): transformas una cuasifalla en aprendizaje duradero preservando la alianza y la motivación."},
                            {"t": "Reportarlo directamente por escrito a dirección sin conversar con él primero", "ok": False, "ir": "n3", "fb": "Omitir la conversación formativa inicial ante un error humano corregido desperdicia una oportunidad clave de coaching clínico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Liderazgo docente consumado. Combinaste bedside teaching respetuoso, One-Minute Preceptor, supervisión directa proporcionada y retroalimentación R2C2 accionable al nivel esperado de un internista R3.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACGME — Internal Medicine Milestones and Clinical Supervision Standards", "anio": 2023, "url": "https://www.acgme.org/specialties/internal-medicine/milestones/"},
                {"nombre": "AMEE Guide No. 139 — Bedside Teaching in Clinical Practice (Medical Teacher)", "anio": 2021, "url": "https://www.tandfonline.com/doi/full/10.1080/0142159X.2020.1841888"},
                {"nombre": "Sargeant J et al. — The R2C2 Model in Residency Education: How Does It Foster Coaching and Feedback? (Acad Med)", "anio": 2018, "url": "https://journals.lww.com/academicmedicine/fulltext/2018/07000/the_r2c2_model_in_residency_education__how_does_it.34.aspx"},
                {"nombre": "Wolpaw TM et al. — SNAPPS: A Learner-Centered Model for Outpatient Education (Acad Med)", "anio": 2003, "url": "https://journals.lww.com/academicmedicine/fulltext/2003/09000/snapps__a_learner_centered_model_for_outpatient.10.aspx"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(7, build_lessons(), anio="R3")
