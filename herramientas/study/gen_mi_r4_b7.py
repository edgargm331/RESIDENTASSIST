"""Generador de Medicina Interna R4 Bloque 7: Liderazgo Médico, Docencia y Certificación Profesional.
Produce apps/study/galeria/mi-r4-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
Nota: reutiliza 4 láminas NB3 verificadas existentes en apps/study/galeria/
(mi-r3-nb3-b7-docencia-pie-cama, mi-r3-nb3-b7-calidad-valor-bioetica,
mi-r2-nb3-b7-geriatria-investigacion, mi-r1-nb3-b1-diagnostico).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r4-b7-svg-liderazgo-jefe",
        "Liderazgo del Jefe de Residentes y gestión de crisis",
        "Operación académica/asistencial · TeamSTEPPS 3.0 · HICS · Negociación de Harvard · Thomas-Kilmann",
        [
            ("Gobernanza", "Equilibrio entre misión asistencial y formativa", "Alinea guardias, rotaciones, censos y sesiones sin violar la NOM-001 ni sacrificar descanso posguardia ni supervisión escalonada por competencias."),
            ("Crisis (HICS)", "Comando de incidentes, huddles y delegación cerrada", "Ante saturación o contingencia: líder único, comunicación closed-loop, huddles breves de 5 min, redistribución de camas y escalamiento oportuno."),
            ("Negociación", "Método Harvard: intereses sobre posiciones", "Separa personas del problema, explora intereses compartidos, genera opciones de beneficio mutuo y decide con criterios objetivos (normas y métricas)."),
            ("Conflictos", "Estilos Thomas-Kilmann y seguridad psicológica", "Elige colaboración en temas críticos, compromiso en tiempo limitado y arbitraje justo cuando hay riesgo clínico; protege el espacio seguro para hablar."),
        ],
        nota="El liderazgo del jefe de residentes se mide en confiabilidad del equipo, claridad operativa bajo presión y crecimiento real de los residentes a su cargo.",
    )
    write_clinical_svg(
        "mi-r4-b7-svg-docencia-minicex",
        "Docencia médica estructurada y evaluación por competencias",
        "Taxonomía de Bloom · ABP · One-Minute Preceptor · Mini-CEX · Retroalimentación R2C2 · Mentoría",
        [
            ("Sesiones Clínicas", "Alineación constructiva y pirámide de Miller", "Define objetivos medibles (Bloom), activa recuperación previa y cierra con transferencia clínica. Evita diapositivas saturadas y cátedra pasiva prolongada."),
            ("ABP y OMP", "Aprendizaje basado en problemas y 5 microhabilidades", "ABP guía razonamiento inductivo con casos reales. OMP: compromiso, evidencia, regla general, reforzar acierto y corregir error en <5 minutos."),
            ("Mini-CEX", "Observación directa estructurada en 15–20 min", "Evalúa 7 dominios en escala 1–9 (entrevista, exploración, profesionalismo, juicio, consejería, organización, global) con >=4–6 encuentros/año."),
            ("Feedback y Mentoría", "Modelo R2C2 y mentoría diferenciada del coaching", "Construye relación, explora reacción emocional, analiza contenido y co-diseña plan de acción. La mentoría patrocina trayectoria; el coaching afina destrezas."),
        ],
        nota="Evaluar sin observar directamente produce inferencias débiles; enseñar sin retroalimentación específica perpetúa brechas invisibles.",
    )
    write_clinical_svg(
        "mi-r4-b7-svg-conversaciones-dificiles",
        "Comunicación avanzada, errores médicos y juntas familiares",
        "CANDOR (AHRQ) · Cultura justa · SPIKES · NURSE (VitalTalk) · Mediación interdisciplinaria",
        [
            ("Error y CANDOR", "Revelación transparente, temprana y sin culpa defensiva", "Informa hechos verificados, pide disculpa empática sincera, explica estabilización inmediata, activa análisis sistémico y da soporte al segundo afectado."),
            ("Cultura Justa", "Error humano vs conducta de riesgo vs temeraria", "Consuela el error humano honesto, entrena la conducta de riesgo por atajos sistémicos y sanciona únicamente el desprecio consciente de normas de seguridad."),
            ("Junta Familiar", "Protocolo SPIKES + respuestas empáticas NURSE", "Prepara escenario y agenda; explora percepción; da información en dosis breves (ask-tell-ask); valida emociones antes de ofrecer opciones y acuerda plan."),
            ("Mediación", "Gestión de desacuerdos clínicos interdisciplinarios", "Enfoca la conversación en valores y seguridad del paciente, escucha activa sin interrumpir, explicita supuestos de cada servicio y formaliza plan unificado."),
        ],
        nota="La emoción no resuelta bloquea la cognición: en toda conversación difícil, atiende primero el afecto con empatía antes de volver a los datos técnicos.",
    )
    write_clinical_svg(
        "mi-r4-b7-svg-bienestar-burnout",
        "Bienestar médico, ergonomía cognitiva y prevención del burnout",
        "Maslach (MBI) · Fatiga por compasión · Carga cognitiva · Segundo afectado · Cultura laboral",
        [
            ("Burnout (OMS)", "Agotamiento, despersonalización y baja realización", "Síndrome ocupacional crónico (CIE-11 QD85), no fracaso personal. El 80 % de sus determinantes son organizacionales: carga, autonomía y burocracia EHR."),
            ("Riesgo Emocional", "Fatiga por compasión y trauma secundario", "Monitoriza hiperalerta, embotamiento afectivo, aislamiento y cinismo. Difieren de depresión mayor y requieren debriefing, apoyo entre pares y derivación."),
            ("Ergonomía Cognitiva", "Reducción de carga extrínseca e interrupciones", "Agrupa tareas por bloques, estandariza listas de verificación, automatiza recordatorios y protege zonas libres de interrupciones en pases críticos."),
            ("Cultura Saludable", "9 estrategias organizacionales (Shanafelt)", "Mide bienestar con periodicidad, entrena líderes empáticos, elimina tareas de bajo valor, favorece flexibilidad, comunidad y acceso confidencial a salud mental."),
        ],
        nota="La resiliencia individual jamás compensa un sistema disfuncional: prevenir el burnout exige intervenir simultáneamente procesos, liderazgo y autocuidado.",
    )
    write_clinical_svg(
        "mi-r4-b7-svg-certificacion-cmmi",
        "Certificación CMMI, subespecialidad y desarrollo profesional",
        "CONACEM / Art. 81 LGS · CMMI · Plan de estudio basado en evidencia · Fellowship · DPC/EMC",
        [
            ("Marco Legal", "Art. 81 LGS, CONACEM y Consejo CMMI", "Certificación inicial vigente por 5 años indispensable para ejercicio especializado; recertificación periódica por puntaje curricular o examen."),
            ("Preparación CMMI", "Repetición espaciada, intercalado y simulacros", "Prioriza áreas de mayor peso epidemiológico y terapéutico mediante práctica de recuperación activa, bancos de casos tipo viñeta y análisis de distractores."),
            ("Subespecialidad", "Decisión de ruta, mentoría y CV competitivo", "Contrasta afinidad clínica, estilo de vida, mercado laboral y proyectos de investigación; consolida cartas de recomendación, publicaciones y rotaciones electivas."),
            ("DPC y EMC", "Educación médica continua y aprendizaje autodirigido", "Combina congresos CMIM/ACP, lectura crítica, comités hospitalarios y portafolio verificable; evita créditos pasivos desconectados de tu brecha real."),
        ],
        nota="La certificación no es la meta final de la residencia, sino el compromiso público y verificable de mantener competencia clínica durante toda tu carrera.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b7-liderazgo-jefe-residentes",
            "numero": 1,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Liderazgo del Jefe de Residentes y gestión de equipos",
            "subtitulo": "Organización académica y asistencial, manejo de crisis hospitalarias, negociación de Harvard y resolución de conflictos",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Gobernanza académica/asistencial, comando de crisis hospitalarias, negociación basada en intereses y gestión de conflictos",
            "preguntaInicial": "Como jefe de residentes de Medicina Interna enfrentas simultáneamente saturación del piso, baja por enfermedad de dos R2 y un conflicto abierto entre un R3 y el servicio de Urgencias por los criterios de ingreso: ¿cómo reorganizas la guardia, contienes la crisis y negocias un acuerdo duradero sin sacrificar la seguridad del paciente ni el bienestar del equipo?",
            "resumen": {
                "intro": "El jefe de residentes no solo resuelve sus propios pacientes: diseña el entorno humano y operativo donde todo el equipo ejerce medicina segura, ética y formativa. Esta lección integra gobernanza asistencial y académica bajo la normativa mexicana, respuesta ante crisis hospitalarias, negociación basada en intereses y resolución constructiva de conflictos.",
                "secciones": [
                    {
                        "titulo": "Rol dual, autoridad informal y arquitectura de gobernanza",
                        "rotulos": [
                            "Puente jerárquico",
                            "Autoridad moral",
                            "Delegación supervisada",
                            "Límites y transparencia",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-liderazgo-jefe",
                            "Arquitectura de liderazgo del jefe de residentes: gobernanza, crisis, negociación y gestión de conflictos.",
                        ),
                        "puntos": [
                            "El jefe de residentes ocupa una posición estructuralmente ambigua: sirve como bisagra entre la jefatura del servicio, los médicos adscritos, las áreas administrativas y la plantilla de residentes de primero a cuarto año. Carece por lo general de poder formal para contratar, sancionar económicamente o modificar plantillas base, por lo que su eficacia depende de la influencia credencial, la equidad verificable y la coherencia diaria entre el discurso y la conducta asistencial.",
                            "La autoridad moral se construye asumiendo cargas visibles en momentos críticos, reconociendo errores propios sin transferir culpas y aplicando reglas idénticas para todos los miembros independientemente de simpatías personales. Un líder que exige puntualidad pero omite pasar lista equitativamente, o que protege incumplimientos de sus pares cercanos mientras reprende con dureza a los residentes menores, destruye en semanas la legitimidad necesaria para sostener acuerdos difíciles durante todo el año.",
                            "La delegación eficaz en Medicina Interna se guía por el nivel de autonomía confiable (entrustable professional activities): asignar cobertura de pisos, interconsultas o procedimientos exige emparejar complejidad clínica con competencia demostrada, explicitar criterios claros de escalamiento inmediato y mantener supervisión accesible. Delegar sin seguimiento equivale a abandono operativo, mientras que microgestionar cada indicación de los R2 y R3 bloquea su maduración clínica y dispara el agotamiento del propio jefe.",
                            "Establecer canales de comunicación transparentes previene la mayoría de las fracturas de confianza dentro del servicio. Publicar con anticipación calendarios de guardias, criterios explícitos para permutas, reglas de distribución equitativa de ingresos y actas breves de reuniones con jefatura reduce los rumores, permite que los residentes planifiquen su vida personal y transforma decisiones potencialmente impopulares en acuerdos comprensibles respaldados por datos objetivos de carga laboral y equidad.",
                        ],
                    },
                    {
                        "titulo": "Organización académica y asistencial sostenible",
                        "rotulos": [
                            "Planeación de rotaciones",
                            "Equilibrio asistencia-estudio",
                            "Cargas y normativa",
                            "Continuidad en entregas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Integración de calidad, seguridad, equidad organizacional y cultura ética en la operación de Medicina Interna.",
                        ),
                        "puntos": [
                            "Diseñar el rol anual de rotaciones y guardias implica balancear tres variables en tensión constante: cobertura hospitalaria segura, cumplimiento de metas curriculares del Programa Único de Especializaciones Médicas (PUEM) y distribución justa de servicios de alta demanda como Urgencias, Terapia Intensiva y Medicina Interna general. Utilizar una matriz pública de equidad contabilizando fines de semana, días festivos y noches acumuladas evita percepciones de favoritismo y agiliza ajustes ante contingencias.",
                            "La presión asistencial tiende a desplazar el tiempo académico protegido si el jefe de residentes no defiende activamente bloques libres de tareas administrativas. Garantizar puntualidad de inicio y cierre en sesiones clínicas, dividir las actividades por nivel de complejidad (fundamentos para R1, toma de decisiones complejas para R3-R4) y proteger la presencia de un adscrito moderador eleva el rendimiento formativo sin prolongar artificialmente la jornada hospitalaria.",
                            "En México, la planeación debe armonizar con la NOM-001-SSA3-2012, velando por límites de jornada, descanso posguardia real, supervisión escalonada y alimentación digna. Aunque el jefe no controla presupuestos de contratación, documentar sobrecargas sostenidas con métricas objetivas de censo por médico fortalece la gestión ante la Dirección de Enseñanza.",
                            "La calidad de las entregas de guardia define la continuidad asistencial y la mortalidad evitable nocturna. Estandarizar el pase mediante I-PASS (severidad, resumen del paciente, lista de acciones, contingencias y síntesis por quien recibe), en un espacio silencioso y horario fijo, reduce omisiones críticas y errores de medicación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el mes de diciembre, dos residentes R2 solicitan permiso extraordinario coincidiendo con un pico estacional de ingresos respiratorios; los R1 se quejan de que la carga de notas y procedimientos superará su capacidad segura. ¿Qué criterios objetivos utilizas para rediseñar la cobertura?",
                            "respuesta": "Calculas primero la proporción real de pacientes por residente y el nivel de gravedad (censos críticos), proteges el descanso posguardia y la supervisión directa de los R1, reubicas temporalmente rotaciones electivas de baja prioridad según acuerdos de Enseñanza, haces visible la compensación posterior de guardias en la matriz pública de equidad y escalas a jefatura el déficit estructural con cifras verificables.",
                        },
                    },
                    {
                        "titulo": "Manejo estructurado de crisis hospitalarias y contingencias",
                        "rotulos": [
                            "Detección y triaje",
                            "Comando único",
                            "Comunicación cerrada",
                            "Debriefing operativo",
                        ],
                        "puntos": [
                            "Las crisis en un servicio de Medicina Interna adoptan múltiples formas: saturación aguda de camas con pacientes en pasillos de urgencias, brotes infecciosos intrahospitalarios, desabasto súbito de fármacos esenciales, fallas informáticas del expediente electrónico o emergencias simultáneas en un turno nocturno. La primera responsabilidad del líder es reconocer el umbral en el que el flujo rutinario deja de funcionar y activar de forma explícita un modo de operación de contingencia antes de que el caos se normalice.",
                            "Inspirado en el Sistema de Comando de Incidentes Hospitalarios (HICS), el manejo eficaz de crisis exige designar un líder único responsable de la visión global —que idealmente no quede absorbido ejecutando un único procedimiento prolongado—, asignar funciones concretas a cada miembro (coordinación de camas, enlace con laboratorio/imagen, soporte clínico crítico, comunicación con familiares) y evitar órdenes contradictorias provenientes de múltiples jerarquías simultáneas.",
                            "Bajo estrés agudo la memoria de trabajo se contrae y los errores comunicativos se multiplican. Implementar ciclos breves de situación (huddles de 3 a 5 minutos cada 2 a 4 horas), comunicación en bucle cerrado (closed-loop: emitir orden nominal, repetir para confirmar y reportar ejecución) y listas visibles de priorización clínica (rojo inestable, amarillo deterioro potencial, verde estable para egreso o traslado) mantiene alineado al equipo y acelera el flujo de pacientes.",
                            "Una vez superada la contingencia, el cierre comprende recuperación inmediata del personal expuesto (relevo, hidratación, descanso) y un debriefing operativo enfocado en procesos, no en culpables. Registrar aciertos y cuellos de botella actualiza protocolos futuros y evita trauma institucional acumulativo.",
                        ],
                    },
                    {
                        "titulo": "Negociación basada en intereses y gestión de recursos escasos",
                        "rotulos": [
                            "Posiciones vs intereses",
                            "Separar personas",
                            "Opciones y criterios",
                            "Concepto de MAAN",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-liderazgo-jefe",
                            "Aplicación práctica del método de negociación de Harvard para resolver cuellos de botella interservicios.",
                        ),
                        "puntos": [
                            "La mayor parte de las negociaciones hospitalarias —por ejemplo, definir criterios de ingreso entre Urgencias y Medicina Interna, distribuir turnos con otros servicios o solicitar espacios académicos— se estancan cuando ambas partes discuten posiciones rígidas ('no aceptamos un ingreso más' frente a 'tienen que recibirlo ya'). El modelo de negociación de Harvard propone indagar los intereses subyacentes: seguridad clínica, tiempos de respuesta, sobrecarga real de personal y claridad de responsabilidades.",
                            "Separar a las personas del problema permite atacar el cuello de botella asistencial sin dañar la relación colegial con profesionales con quienes deberás colaborar durante meses o años. Evitar atribuciones de mala intención ('siempre nos botan trabajo'), emplear lenguaje descriptivo respaldado en hechos recientes y escuchar parafraseando las preocupaciones del interlocutor reduce la actitud defensiva y habilita un tono cooperativo orientado a la atención del paciente.",
                            "Antes de exigir una única salida, conviene diseñar al menos dos o tres opciones de beneficio mutuo basadas en criterios objetivos independientes de la voluntad de las partes: guías clínicas vigentes, protocolos de estabilidad hemodinámica, capacidad instalada publicada, metas de estancia en urgencias o indicadores de seguridad del paciente. Los criterios objetivos transforman un choque de poder personal en una revisión técnica verificable y defendible ante la dirección médica.",
                            "Preparar tu Mejor Alternativa a un Acuerdo Negociado (MAAN o BATNA) te otorga serenidad y evita ceder ante presiones improcedentes que comprometan la seguridad clínica. Conocer de antemano cuál es el mecanismo institucional de escalamiento (por ejemplo, mediación del subdirector médico con criterios firmados) y hasta qué punto puedes comprometer recursos de tu equipo previene acuerdos impulsivos imposibles de cumplir que después erosionan tu credibilidad frente a ambos servicios.",
                        ],
                    },
                    {
                        "titulo": "Resolución constructiva de conflictos y estilos Thomas-Kilmann",
                        "rotulos": [
                            "Diagnóstico del conflicto",
                            "Cinco estilos",
                            "Intervención temprana",
                            "Acuerdos verificables",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Supervisión presencial, cohesión de equipo y conducción formativa en escenarios hospitalarios de alta exigencia.",
                        ),
                        "puntos": [
                            "En hospitales de alta presión los conflictos son inevitables y, bien encauzados, pueden revelar fallas de proceso o mejorar decisiones clínicas; sin embargo, el conflicto relacional no atendido degrada la seguridad psicológica, frena la comunicación de riesgos y alimenta el burnout colectivo. Clasificar si la disputa nace de datos incompletos, expectativas ambiguas de rol, escasez de recursos, choques de personalidad o valores éticos distintos orienta con precisión la estrategia de intervención.",
                            "El modelo de Thomas-Kilmann describe cinco estilos según el balance entre asertividad y cooperación: evitación (útil solo en desacuerdos triviales o para enfriar emociones agudas), acomodación (pertinente cuando el tema importa mucho más al otro y no hay riesgo clínico), competencia (reservada para urgencias vitales donde una decisión rápida es indispensable), compromiso (soluciones rápidas con concesión mutua ante tiempo limitado) y colaboración (óptima para acuerdos estructurales que exigen compromiso sostenido).",
                            "Intervenir temprano mediante conversaciones privadas y estructuradas evita que los desacuerdos escalen a humillaciones públicas o bandos internos. El formato SBI-I (Situación, Comportamiento observado, Impacto concreto y propuesta de Indagación o cambio) reemplaza etiquetas vagas como 'eres irresponsable' por hechos objetivos verificables, permitiendo escuchar la perspectiva del residente o colega —incluyendo factores ocultos de salud o sobrecarga— antes de fijar medidas correctivas.",
                            "Todo manejo de conflicto debe cerrar con acuerdos concretos, fechados y medibles: qué conducta o proceso cambia, quién asume cada responsabilidad y en qué fecha exacta se revisará el cumplimiento en privado. Escalar de forma documentada hacia la jefatura de enseñanza o comité académico corresponde únicamente cuando persiste incumplimiento reiterado, hostigamiento, acoso laboral o riesgo directo para la seguridad de los pacientes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un R3 humilla públicamente a un R1 durante el pase de visita por no saber el cálculo exacto de corrección de sodio, generando silencio total en el equipo. ¿Cómo intervienes en el momento y qué pasos sigues después?",
                            "respuesta": "En el momento reencuadras con firmeza y respeto hacia el aprendizaje ('hagamos el cálculo juntos y revisemos la regla práctica'), protegiendo la seguridad psicológica del pase. Después sostienes una conversación privada con el R3 usando SBI-I sobre el impacto en la seguridad y el clima del equipo, verificas el bienestar del R1 y acuerdas seguimiento semanal de conductas docentes.",
                        },
                    },
                    {
                        "titulo": "Seguridad psicológica, trabajo en equipo y legado del jefe de residentes",
                        "rotulos": [
                            "Voz sin represalias",
                            "TeamSTEPPS 3.0",
                            "Sostenibilidad del rol",
                            "Transición ordenada",
                        ],
                        "puntos": [
                            "La seguridad psicológica, conceptualizada por Amy Edmondson, no equivale a bajar los estándares de rigor clínico ni a evitar la retroalimentación exigente; consiste en la convicción compartida de que cualquier miembro —desde un interno hasta enfermería— puede hacer preguntas, admitir dudas o señalar un error potencial sin miedo a humillación ni represalias. Combinar altos estándares clínicos con alta seguridad psicológica crea la zona real de aprendizaje y alto desempeño.",
                            "El marco TeamSTEPPS 3.0 de la AHRQ sintetiza cuatro competencias de liderazgo de equipos clínicos: comunicación estructurada, liderazgo facilitador, monitoreo mutuo de situación (cruzarse datos para detectar sobrecarga o deterioro ajeno) y respaldo mutuo. Fomentar herramientas como la regla de las dos impugnaciones (two-challenge rule: expresar una preocupación de seguridad dos veces con claridad) y la palabra clave CUS (preocupado, incómodo, seguridad comprometida) empodera a todo el servicio para detener errores antes del daño.",
                            "Sostener un año de jefatura exige reconocer tus propios límites de tiempo y energía, evitando convertirte en el amortiguador silencioso de todas las carencias del hospital. Construir una red de pares jefes de otras especialidades, mantener reuniones mensuales de mentoría con un adscrito de confianza y proteger espacios personales de descanso previene que la entrega vocacional desemboque en desgaste severo, cinismo o pérdida de criterio clínico durante el último trimestre del R4.",
                            "El liderazgo maduro culmina con una transición ordenada que no obliga al siguiente jefe de residentes a reinventar la rueda cada mes de marzo. Elaborar un manual operativo vivo con calendarios tipo, contactos clave, acuerdos interservicios vigentes, lecciones aprendidas de contingencias recientes y pendientes estratégicos multiplica la estabilidad del programa y consolida un legado institucional que perdura más allá de una sola generación de egresados.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas operativas de liderazgo para el Jefe de Residentes",
                    "columnas": ["Escenario", "Marco de referencia", "Acción inmediata verificable"],
                    "filas": [
                        ["Entrega de guardia", "I-PASS (AHRQ)", "Severidad, resumen, acciones, contingencias y síntesis de quien recibe"],
                        ["Crisis / saturación", "HICS + closed-loop", "Líder único, huddle de 5 min c/2-4 h y lista rojo/amarillo/verde"],
                        ["Negociación interservicio", "Método Harvard", "Explorar intereses reales, fijar criterios objetivos y preparar MAAN"],
                        ["Desacuerdo interpersonal", "Thomas-Kilmann + SBI-I", "Elegir colaboración en temas críticos y retroalimentar en privado con hechos"],
                        ["Seguridad del equipo", "TeamSTEPPS 3.0", "Normalizar CUS y dos impugnaciones sin represalias en todo el servicio"],
                    ],
                },
                "banderas_rojas": [
                    "Tomar decisiones de guardias o permutas por afinidad personal sin matriz pública de equidad.",
                    "Ejecutar un procedimiento complejo durante una crisis hospitalaria perdiendo la visión global y la coordinación del equipo.",
                    "Permitir humillaciones públicas o intimidación durante el pase de visita bajo el pretexto de 'forjar carácter'.",
                    "Cerrar acuerdos verbales con otros servicios que comprometan la seguridad clínica o el descanso posguardia normativo.",
                    "Omitir la documentación de incidentes estructurales de sobrecarga y esperar a que ocurra un evento centinela para escalar.",
                ],
                "perlas": [
                    "La autoridad formal dura un nombramiento; la autoridad moral se gana y se pierde cada mañana en el pase de visita.",
                    "Un equipo con altos estándares y baja seguridad psicológica no produce excelencia: produce errores ocultos y silencio defensivo.",
                    "En una negociación difícil, el acuerdo más sólido suele surgir al cambiar la pregunta de '¿quién tiene razón?' a '¿qué criterio protege mejor al paciente?'.",
                    "El jefe de residentes que resuelve todo personalmente impide que el equipo crezca y se convierte en el principal cuello de botella del servicio.",
                    "Delegar bien exige tres certezas: competencia comprobada, objetivo claro y umbral explícito para pedir ayuda inmediata.",
                    "Un manual de transición bien hecho ahorra meses de fricción operativa a la siguiente generación de residentes.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al séptimo y último bloque de Medicina Interna R4. Arrancamos con el liderazgo del jefe de residentes: cómo coordinar con equidad lo asistencial y lo académico, conducir crisis hospitalarias y transformar los conflictos en acuerdos duraderos.",
                "puentes": [
                    "Comencemos analizando el rol dual del jefe de residentes y cómo se construye autoridad moral con delegación segura y transparencia.",
                    "Pasemos a la arquitectura operativa diaria: planeación de rotaciones, normativa vigente y entregas de turno sin pérdidas de información.",
                    "Veamos ahora qué cambia cuando ocurre una crisis hospitalaria y cómo el comando único y los huddles restablecen el control clínico.",
                    "A continuación aplicaremos el método de negociación de Harvard para destrabar acuerdos con otros servicios usando criterios objetivos.",
                    "Revisemos cómo diagnosticar y resolver conflictos con los estilos de Thomas-Kilmann y conversaciones privadas estructuradas.",
                    "Cerremos integrando seguridad psicológica, herramientas de TeamSTEPPS 3.0 y una transición ordenada que deje legado real en el programa.",
                ],
                "cierre": "Liderar un equipo de Medicina Interna significa elevar la confiabilidad colectiva sin perder la humanidad. Lleva estas herramientas a cada guardia, negociación y pase de visita.",
            },
            "tarjetas": [
                card("¿Qué diferencia a la autoridad formal de la autoridad moral en el rol de jefe de residentes?", "La autoridad formal deriva del nombramiento; la moral se gana mediante equidad verificable, ejemplo clínico y coherencia diaria al aplicar reglas."),
                card("¿Cuáles son los cinco elementos mnemotécnicos de la entrega de guardia estructurada I-PASS?", "Illness severity (severidad), Patient summary (resumen), Action list (pendientes), Situation awareness/contingency (contingencias) y Synthesis by receiver (síntesis)."),
                card("En el manejo de crisis hospitalarias basado en HICS, ¿por qué el líder debe evitar absorberse en un único procedimiento?", "Porque pierde la conciencia situacional global, duplica órdenes y deja al resto del equipo sin coordinación ni priorización segura."),
                card("¿En qué consiste la comunicación en bucle cerrado (closed-loop) durante una emergencia o saturación?", "El líder emite la orden nominal, el receptor repite para confirmar contenido y posteriormente informa de forma explícita cuando la tarea quedó completada."),
                card("¿Qué cuatro principios definen la negociación basada en intereses del método de Harvard?", "Separar a las personas del problema, enfocarse en intereses y no en posiciones, inventar opciones de beneficio mutuo e insistir en criterios objetivos."),
                card("¿Qué significa MAAN (o BATNA) al preparar una negociación interservicios en el hospital?", "Mejor Alternativa a un Acuerdo Negociado: el plan institucional respaldo si no se logra consenso, evitando aceptar acuerdos inseguros por presión."),
                card("Según el modelo Thomas-Kilmann, ¿cuándo es preferible el estilo de colaboración frente al de competencia?", "Colaboración en problemas estructurales que requieren compromiso duradero; competencia solo en emergencias vitales que exigen decisión inmediata."),
                card("¿Qué estructura sigue el modelo de retroalimentación SBI-I ante un conflicto interpersonal?", "Situación concreta, Comportamiento observable, Impacto clínico o de equipo e Indagación/propuesta de acuerdo verificable en privado."),
                card("¿Cómo define Amy Edmondson la seguridad psicológica en un equipo clínico?", "Creencia compartida de que el equipo es seguro para asumir riesgos interpersonales: preguntar, dudar o señalar errores sin temor a humillación ni represalias."),
                card("¿Qué significan las siglas CUS de TeamSTEPPS 3.0 para escalar preocupaciones de seguridad?", "Estoy Preocupado (Concerned), me siento Incómodo (Uncomfortable) y esto es un problema de Seguridad (Safety issue) que exige detener y revisar."),
                card("¿En qué consiste la 'regla de las dos impugnaciones' (two-challenge rule) dentro de TeamSTEPPS?", "Si un riesgo de seguridad no es atendido al expresarlo la primera vez, el miembro debe reiterarlo con claridad una segunda vez antes de escalar."),
                card("¿Por qué el jefe de residentes debe documentar con métricas los déficits estructurales de personal?", "Porque las cifras objetivas (censos por médico, incumplimiento de descanso posguardia) sustentan la gestión institucional ante Dirección y previenen normalizar el riesgo."),
            ],
            "preguntas": [
                preg(
                    "En una noche de saturación en Medicina Interna con 3 pacientes descompensados y 10 ingresos pendientes en Urgencias, ¿cuál es la conducta de liderazgo MÁS acorde con los principios de HICS?",
                    [
                        "Instalar personalmente el catéter venoso central del paciente más complejo mientras los demás resuelven como puedan",
                        "Asumir coordinación global, asignar roles concretos, realizar huddles de 5 min con priorización rojo/amarillo/verde y usar comunicación closed-loop",
                        "Delegar la jefatura de la guardia al R1 con menos pendientes para quedar libre de llamadas",
                        "Suspender las entregas de turno y atender los ingresos únicamente por orden de llegada administrativa",
                    ],
                    1,
                    "En crisis hospitalarias el líder mantiene conciencia situacional global, coordina roles claros, prioriza por gravedad y confirma ejecución en bucle cerrado.",
                ),
                preg(
                    "Un jefe de Urgencias exige que Medicina Interna acepte de inmediato a un paciente en choque séptico sin estabilización ni valoración de UCI con la frase 'siempre se niegan a ayudar'. Según el método de negociación de Harvard, ¿qué respuesta es MÁS efectiva?",
                    [
                        "Responder con firmeza que Urgencias nunca estabiliza bien a sus pacientes y cerrar la conversación",
                        "Aceptar el ingreso en piso general aunque comprometa la seguridad del paciente para evitar fricciones",
                        "Separar persona del problema, indagar el interés común (seguridad y flujo), y proponer valoración conjunta basada en criterios objetivos de ingreso a UCI vs piso",
                        "Convocar una votación entre los residentes de guardia para decidir si se recibe o no",
                    ],
                    2,
                    "El método Harvard evita escaladas personales, centra el diálogo en el interés compartido y resuelve la disputa con criterios clínicos objetivos.",
                ),
                preg(
                    "Según el modelo de conflicto de Thomas-Kilmann, ¿en qué escenario clínico resulta MÁS apropiado utilizar el estilo de 'competencia' (alta asertividad, baja cooperación)?",
                    [
                        "Rediseñar junto con Enseñanza el rol semestral de vacaciones del servicio",
                        "Negociar criterios anuales de interconsulta con Cardiología y Nefrología",
                        "Mediar un desacuerdo menor sobre el orden de presentación de artículos en la sesión bibliográfica",
                        "Imponer de inmediato una medida de seguridad cuando un miembro insiste en administrar una dosis letal errónea durante una reanimación",
                    ],
                    3,
                    "El estilo directivo o competitivo se reserva para situaciones de urgencia vital o seguridad inmediata donde no hay margen para negociación prolongada.",
                ),
                preg(
                    "Durante una junta de equipo notas que ningún R1 ni interno se atreve a reportar errores de medicación ni a cuestionar diagnósticos de los R3 por temor a burlas. ¿Qué diagnóstico organizacional y acción prioritaria corresponden?",
                    [
                        "Falta de seguridad psicológica; intervenir modelando humildad diagnóstica, detener humillaciones en privado y habilitar canales de reporte no punitivos",
                        "Exceso de seguridad psicológica; incrementar la exigencia pública durante el pase de visita",
                        "Bajo coeficiente académico de la generación; reemplazar los casos clínicos por exámenes sorpresa diarios",
                        "Problema exclusivamente individual de timidez; ignorarlo porque desaparecerá al pasar a R2",
                    ],
                    0,
                    "La ausencia de voz ante riesgos clínicos refleja baja seguridad psicológica; el líder debe proteger el clima para hablar sin sacrificar rigor académico.",
                ),
                preg(
                    "Un R2 llega repetidamente 30 minutos tarde al pase de visita de guardia, pero se defiende diciendo que está comprometido con el servicio. ¿Cómo aplicas correctamente la herramienta SBI-I?",
                    [
                        "Decirle frente al grupo: 'eres muy impuntual y descomprometido con tus compañeros'",
                        "En privado, señalar las tres fechas exactas de retraso (situación/conducta), explicar el impacto en el inicio de pendientes críticos y preguntar qué obstáculos enfrenta antes de acordar medidas",
                        "Quitarle guardias de fin de semana sin previo aviso para que note la consecuencia",
                        "Enviar un mensaje anónimo al grupo de WhatsApp pidiendo que todos sean puntuales",
                    ],
                    1,
                    "SBI-I se realiza en privado, describe hechos observables, explicita el impacto clínico y abre indagación antes de pactar compromisos medibles.",
                ),
                preg(
                    "¿Cuál de las siguientes afirmaciones describe MEJOR el concepto de MAAN (BATNA) en una negociación del jefe de residentes con la Dirección Médica por sobrecarga crónica de censos?",
                    [
                        "La amenaza emocional de renunciar colectivamente si no se duplican los salarios",
                        "El acuerdo ideal máximo que desearías obtener aunque sea presupuestalmente inviable",
                        "La mejor alternativa institucional verificable (p. ej., redistribución formal temporal y registro normativo de incidentes) disponible si no prospera el acuerdo principal",
                        "Cualquier concesión inmediata que permita terminar rápido la reunión sin conflicto",
                    ],
                    2,
                    "El MAAN representa tu alternativa realista de respaldo antes de negociar, otorgando claridad y evitando ceder por debajo del umbral de seguridad.",
                ),
                preg(
                    "Al implementar la entrega estructurada I-PASS en tu servicio, ¿cuál componente reduce con mayor eficacia las malas interpretaciones de lo que dijo el equipo saliente?",
                    [
                        "La lectura literal en voz alta de todos los resultados normales de laboratorio",
                        "Omitir las contingencias nocturnas para que el residente entrante practique autonomía",
                        "Reemplazar la entrega verbal por una hoja impresa sin preguntas",
                        "La síntesis por parte de quien recibe (read-back), confirmando prioridades y planes 'si ocurre X, hacer Y'",
                    ],
                    3,
                    "La síntesis activa por el receptor verifica comprensión real de severidad, pendientes y contingencias, cerrando el bucle de información.",
                ),
                preg(
                    "Una residente de cuarto año asume la jefatura de residentes y desea delegar la coordinación académica semanal a un R3 muy competente. ¿Qué requisito asegura una delegación segura y formativa?",
                    [
                        "Definir objetivos medibles, plazos, recursos disponibles, autonomía esperada y punto de revisión periódica sin abandonar la supervisión",
                        "Entregar la tarea sin instrucciones para evaluar si logra improvisar sola durante seis meses",
                        "Rehacer todas las presentaciones del R3 la noche previa para garantizar perfección",
                        "Delegar la responsabilidad formal ante la jefatura pero conservar el control exclusivo de cada decisión",
                    ],
                    0,
                    "La delegación efectiva empareja competencia con claridad de alcance, recursos y seguimiento estructurado.",
                ),
            ],
            "caso": {
                "titulo": "Jefatura R4: saturación de piso y choque entre servicios",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Es martes por la noche y eres jefe de residentes. Dos R2 reportaron incapacidad aguda por gastroenteritis, el censo del piso subió a 135 % de ocupación y acaba de generarse una discusión acalorada en la estación entre un R3 de tu servicio y un médico de Urgencias porque intentan subir un paciente séptico sin lactato ni antibiótico iniciado. ¿Cuál es tu primer paso?",
                        "opciones": [
                            {"t": "Sumarte a la discusión en el pasillo para defender al R3 y exigir que Urgencias resuelva solo", "ok": False, "ir": "n1", "fb": "Escalar públicamente el conflicto deteriora la relación interservicios y retrasa la atención de un paciente séptico crítico."},
                            {"t": "Desescalar en voz serena, pedir valorar juntos al paciente con criterio clínico inmediato y separar el diálogo operativo de la emoción pública", "ok": True, "ir": "n2", "fb": "Correcto: proteges primero al paciente séptico, modelas temple bajo presión y evitas humillación o escalada innecesaria."},
                            {"t": "Enviar al R1 a recibir el paciente sin valorar criterios y suspender la revisión de pendientes de los demás enfermos", "ok": False, "ir": "n1", "fb": "Peligroso: expone a un paciente inestable y a un residente en formación sin supervisión ni estabilización."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras iniciar reanimación y primera dosis de antibiótico junto con Urgencias y coordinar interconsulta a UCI, necesitas reorganizar la guardia con dos R2 menos sin desproteger pisos ni infringir descanso posguardia. ¿Qué haces?",
                        "opciones": [
                            {"t": "Activas huddle breve de contingencia, redistribuyes cargas por gravedad (rojo/amarillo/verde), pides apoyo temporal supervisado a jefatura y comunicas en bucle cerrado", "ok": True, "ir": "n3", "fb": "Excelente comando de crisis: priorización clínica real, roles explícitos, respaldo institucional y trazabilidad."},
                            {"t": "Asignas todo el doble de pacientes a los R1 en silencio para no molestar al adscrito de guardia", "ok": False, "ir": "n2", "fb": "Riesgo severo de seguridad del paciente y agotamiento del equipo; nunca ocultes una contingencia crítica a la supervisión superior."},
                            {"t": "Decides absorber personalmente todas las notas de evolución de los dos pisos afectados sin delegar", "ok": False, "ir": "n2", "fb": "Pierdes la visión de coordinación global y generas un cuello de botella operativo."},
                        ],
                    },
                    "n3": {
                        "texto": "A la mañana siguiente necesitas evitar que se repita el choque con Urgencias por criterios de traslado de pacientes sépticos. ¿Qué estrategia de negociación aplicas?",
                        "opciones": [
                            {"t": "Publicas una queja en el chat general de residentes para que todos conozcan el error de Urgencias", "ok": False, "ir": "n3", "fb": "Destruye confianza interservicios y no resuelve la causa raíz ni establece protocolos."},
                            {"t": "Evitas hablar del tema esperando que la próxima guardia esté más tranquila", "ok": False, "ir": "n3", "fb": "La evitación en problemas sistémicos recurrentes perpetúa el riesgo para futuros pacientes."},
                            {"t": "Propones reunión breve con ambos jefes de servicio enfocada en intereses comunes (seguridad/flujo) y redactan una lista objetiva de verificación previa al traslado con firma de validación", "ok": True, "ir": "fin", "fb": "Negociación Harvard ejemplar: intereses compartidos, criterios objetivos verificables y solución sostenible."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Contingencia resuelta con liderazgo maduro. Contuviste el riesgo vital inmediato, reorganizaste la guardia bajo principios HICS y transformaste un conflicto interservicios en un protocolo objetivo.",
                    },
                },
            },
            "guias": [
                {"nombre": "AHRQ — TeamSTEPPS 3.0 Curriculum and Tools", "anio": 2023, "url": "https://www.ahrq.gov/teamstepps-program/curriculum/index.html"},
                {"nombre": "AHRQ — TeamSTEPPS 3.0 Resources", "anio": 2023, "url": "https://www.ahrq.gov/teamstepps-program/resources/index.html"},
                {"nombre": "PubMed — A systematic review of factors that enable psychological safety in healthcare teams (O'Donovan R, McAuliffe E)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32232323/"},
                {"nombre": "PubMed — Executive Leadership and Physician Well-being (Shanafelt TD, Noseworthy JH)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27871627/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b7-docencia-medica-estructurada",
            "numero": 2,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Docencia médica estructurada",
            "subtitulo": "Diseño de sesiones clínicas, aprendizaje basado en problemas (ABP), One-Minute Preceptor, Mini-CEX y mentoría a residentes menores",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Diseño instruccional (Bloom/Miller), ABP, 5 microhabilidades OMP, evaluación Mini-CEX y mentoría R2C2",
            "preguntaInicial": "Debes dirigir la sesión académica semanal de R1 y R2 sobre hiponatremia aguda y, acto seguido, evaluar en piso la entrevista clínica de un R1 con dificultad para priorizar diagnósticos: ¿cómo diseñas una sesión de aprendizaje activo, aplicas el modelo One-Minute Preceptor y completas un Mini-CEX con retroalimentación verdaderamente transformadora?",
            "resumen": {
                "intro": "Todo internista de cuarto año ejerce docencia diaria, tanto en el aula hospitalaria como al pie de la cama; sin embargo, dominar la fisiopatología no equivale automáticamente a saber enseñarla ni evaluarla. La educación médica moderna exige pasar de la exposición magistral pasiva al diseño intencional centrado en competencias observables, razonamiento clínico activo y retroalimentación constructiva. En esta lección aprenderás a estructurar sesiones de alto impacto, facilitar aprendizaje basado en problemas, aplicar microhabilidades clínicas, ejecutar evaluaciones Mini-CEX válidas y ejercer mentoría ética a residentes menores.",
                "secciones": [
                    {
                        "titulo": "Diseño instruccional de sesiones clínicas de alto rendimiento",
                        "rotulos": [
                            "Objetivos observables",
                            "Alineación constructiva",
                            "Carga cognitiva visual",
                            "Recuperación activa",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-docencia-minicex",
                            "Flujo completo de docencia médica estructurada: diseño, ABP, One-Minute Preceptor, Mini-CEX y mentoría.",
                        ),
                        "puntos": [
                            "Una sesión clínica eficaz comienza formulando de dos a cuatro objetivos de aprendizaje concretos mediante verbos observables de la taxonomía de Bloom revisada —como diferenciar, priorizar, calcular o interpretar— en lugar de metas ambiguas como 'conocer' o 'revisar' un tema. Definir con precisión qué deberá ser capaz de hacer el residente al salir del aula permite seleccionar únicamente el contenido esencial y evita sobrecargar la hora académica con datos epidemiológicos memorísticos irrelevantes para la guardia.",
                            "La alineación constructiva exige coherencia estricta entre objetivos, actividades de aprendizaje y verificación final del dominio, guiada por la pirámide de Miller (sabe, sabe cómo, demuestra cómo y hace). Si tu objetivo es que los R1 ajusten dosis de antibióticos según función renal, no basta proyectar una tabla estática: deben resolver al menos dos viñetas reales, confrontar sus errores de cálculo y justificar en voz alta la decisión terapéutica.",
                            "Las diapositivas sobrecargadas de texto violan el principio de carga cognitiva de Mayer: obligan al auditorio a leer párrafos mientras intenta escuchar al expositor, saturando el canal verbal y reduciendo la retención. Emplear una sola idea central por lámina, gráficos o algoritmos limpios, jerarquía tipográfica amplia y ejemplos de contraste diagnóstico (enfermedad A frente a enfermedad B) libera memoria de trabajo para el análisis clínico profundo y el debate participativo.",
                            "Insertar pausas de aprendizaje activo cada 10 a 15 minutos —como preguntas rápidas con votación, pensar-compartir-discutir (think-pair-share) o pausas de diagnóstico diferencial— multiplica la retención a largo plazo mediante práctica de recuperación activa. Cerrar siempre con tres ideas clave accionables y una pregunta de reflexión para el pase de visita de ese mismo día transforma la sesión matutina en cambio observable de conducta clínica.",
                        ],
                    },
                    {
                        "titulo": "Aprendizaje basado en problemas (ABP) y discusión de casos clínicos",
                        "rotulos": [
                            "Disparador realista",
                            "Razonamiento progresivo",
                            "Facilitación no directiva",
                            "Síntesis y cierre",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Conducción de docencia clínica al pie de la cama y facilitación estructurada de razonamiento con residentes.",
                        ),
                        "puntos": [
                            "El aprendizaje basado en problemas (ABP) invierte la secuencia educativa tradicional: en lugar de exponer primero la teoría y dejar el caso como adorno final, presenta desde el minuto uno un problema clínico auténtico e incompleto que despierta necesidad real de comprender mecanismos fisiopatológicos y criterios diagnósticos. Un buen caso disparador refleja complejidad cotidiana, introduce incertidumbre genuina e incluye datos distractores realistas que obligan al grupo a discriminar lo relevante.",
                            "La revelación progresiva de la información —motivo de consulta y signos vitales iniciales, luego hallazgos dirigidos de exploración, después estudios básicos y finalmente evolución— replica fielmente el razonamiento clínico en urgencias y hospitalización. Pedir a los residentes que actualicen explícitamente su lista diferencial y estimen probabilidad pretest en cada etapa evita el sesgo retrospectivo de creer que el diagnóstico era obvio desde el inicio.",
                            "El rol del R4 en ABP no es dictar respuestas desde la tarima, sino facilitar el pensamiento mediante preguntas socráticas calibradas: '¿qué dato nos obligaría a descartar esa hipótesis?', '¿qué mecanismo fisiopatológico explica la discrepancia?' o '¿qué riesgo asumiríamos si nos equivocamos?'. Crear un ritmo de participación inclusivo que incorpore a internos y R1 sin exponerlos al ridículo garantiza aprendizaje equitativo y mantiene alerta a todo el salón.",
                            "Toda sesión de ABP requiere una síntesis rigurosa en los últimos diez minutos para evitar que el grupo se marche con hipótesis incorrectas sin refutar o dudas abiertas flotando. Contrastar lo que el equipo propuso con guías vigentes, explicitar los errores cognitivos surgidos durante la discusión y asignar una micropregunta específica de búsqueda bibliográfica (con fecha de respuesta breve) cierra el ciclo del aprendizaje autodirigido con impacto clínico real.",
                        ],
                        "ejercicio": {
                            "pregunta": "Facilitando un caso de fiebre de origen desconocido en ABP, los R1 proponen de inmediato solicitar PET-CT y panel reumatológico completo antes de completar historia de exposición y hemocultivos. ¿Cómo rediriges el razonamiento sin dar directamente la respuesta?",
                            "respuesta": "Preguntas: '¿Cuál es su probabilidad pretest actual y qué hallazgos básicos faltan en la historia y exploración que cambiarían esa probabilidad?', luego solicitas ordenar las pruebas según rendimiento diagnóstico, costo y riesgo antes de escalar a estudios de tercer nivel.",
                        },
                    },
                    {
                        "titulo": "Docencia al pie de la cama: One-Minute Preceptor (OMP) y SNAPPS",
                        "rotulos": [
                            "Cinco microhabilidades",
                            "Compromiso y evidencia",
                            "Regla general breve",
                            "Modelo SNAPPS",
                        ],
                        "puntos": [
                            "La enseñanza en piso suele fracasar por falta de tiempo cuando el adscrito o el R4 corrigen apresuradamente el plan sin explorar el pensamiento del residente. El modelo One-Minute Preceptor (OMP), descrito por Neher y colaboradores en 1992, ofrece cinco microhabilidades ejecutables en menos de cinco minutos tras la presentación de un caso: obtener un compromiso, indagar evidencia de soporte, enseñar reglas generales, reforzar lo hecho correctamente y corregir errores específicos.",
                            "El primer paso crítico es obtener un compromiso explícito ('¿qué crees que tiene el paciente y cuál sería tu conducta inicial?') evitando rescatar demasiado pronto al alumno cuando duda. Acto seguido, indagar la evidencia ('¿qué datos a favor y en contra te llevaron ahí?') revela de forma inmediata si el error nace de desconocimiento factual, recolección semiológica incompleta o sesgo de razonamiento cognitivo.",
                            "Con ese diagnóstico educativo preciso, enseñas una o dos reglas generales transferibles a futuros pacientes —no una conferencia interminable sobre toda la enfermedad— como por ejemplo la relación entre gradiente albúmina sérica-ascitis e hipertensión portal. Terminas reforzando de manera específica un acierto concreto ('distinguiste muy bien el patrón colestásico') y corrigiendo con tacto y claridad el error principal indicando qué hacer la próxima vez.",
                            "Para residentes intermedios y avanzados resulta altamente complementario el modelo SNAPPS, liderado por el propio aprendiz en seis pasos: resumir brevemente el caso, acotar 2 a 3 diagnósticos diferenciales, analizarlos comparando evidencia a favor y en contra, sondear dudas activamente ante el preceptor, proponer el plan de manejo y seleccionar un tema autodirigido para revisión posterior. SNAPPS multiplica el razonamiento explícito y fomenta autonomía madura.",
                        ],
                    },
                    {
                        "titulo": "Evaluación por competencias y aplicación rigurosa del Mini-CEX",
                        "rotulos": [
                            "Propósito del Mini-CEX",
                            "Siete dominios",
                            "Confiabilidad y sesgos",
                            "Retroalimentación inmediata",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico estructurado y guiones de enfermedad como base de la evaluación clínica directa.",
                        ),
                        "puntos": [
                            "El Mini-Clinical Evaluation Exercise (Mini-CEX), validado por Norcini en Annals of Internal Medicine (2003), es una herramienta de evaluación formativa y sumativa basada en observación directa de un encuentro clínico real durante 15 a 20 minutos, seguida de 5 minutos de retroalimentación inmediata. Evalúa lo que el residente realmente 'muestra cómo hacer' frente a pacientes auténticos en urgencias, hospitalización o consulta externa, superando las limitaciones de los exámenes escritos aislados.",
                            "Califica siete dominios en una escala de 1 a 9 (1–3 insatisfactorio, 4–6 satisfactorio, 7–9 superior): habilidades de entrevista clínica, exploración física, cualidades humanísticas y profesionalismo, juicio clínico, consejería al paciente, organización y eficiencia, y competencia clínica global. Permite también registrar la complejidad del caso (baja, moderada o alta) y el foco predominante del encuentro (diagnóstico, tratamiento, seguimiento o prevención) para contextualizar la puntuación.",
                            "Un solo Mini-CEX carece de confiabilidad suficiente debido a la especificidad de caso y la variabilidad entre evaluadores; la literatura recomienda acumular entre cuatro y seis observaciones anuales realizadas por distintos docentes en escenarios clínicos diversos. Los evaluadores deben vigilar activamente el efecto halo (asumir excelencia global por una sola virtud), la indulgencia extrema (calificar siempre 8 o 9) y la tendencia central que anula el valor discriminativo.",
                            "El verdadero motor educativo del Mini-CEX no reside en el dígito anotado en el formato, sino en los cinco minutos posteriores de retroalimentación inmediata y bidireccional. Documentar en ese momento una fortaleza observable y un único objetivo concreto de mejora verificable en el siguiente encuentro —por ejemplo, resumir las expectativas del paciente antes de cerrar la entrevista— transforma una obligación administrativa en progreso medible hacia la autonomía clínica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un Mini-CEX en piso, un R1 realiza exploración cardiopulmonar adecuada y muestra excelente trato, pero formula un diagnóstico sin explorar antecedentes de fármacos ni pedir consentimiento antes de auscultar en zona íntima. ¿Qué riesgo de evaluación evitas y qué retroalimentación brindas?",
                            "respuesta": "Evitas el efecto halo (calificar todo con 8 por su buen trato). Registras fortalezas en exploración dirigida y profesionalismo empático, pero señalas brechas específicas en juicio clínico/historia y respeto a la autonomía corporal; acuerdas una meta observable para el próximo Mini-CEX.",
                        },
                    },
                    {
                        "titulo": "Retroalimentación efectiva (R2C2) y conversación de mejora",
                        "rotulos": [
                            "Fase de relación",
                            "Reacción emocional",
                            "Contenido basado en datos",
                            "Coaching de acción",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-docencia-minicex",
                            "Modelo R2C2 para transformar la evaluación observacional en planes concretos de mejora clínica.",
                        ),
                        "puntos": [
                            "El tradicional 'sándwich de retroalimentación' (elogio, crítica, elogio) suele fallar en residentes exigentes porque resulta predecible, diluye el mensaje correctivo y entrena al aprendiz a ignorar el halago inicial esperando el 'pero'. En su lugar, la educación médica contemporánea adopta marcos dialógicos como R2C2 (Relación, Reacción, Contenido y Coaching), centrados en convertir al residente en agente activo que analiza su propio desempeño en lugar de receptor pasivo.",
                            "En la fase de Relación estableces propósito formativo compartido y seguridad psicológica ('esta revisión busca ayudarte a crecer como clínico, no juzgarte'). En la fase de Reacción exploras cómo vivió el residente el encuentro o la evaluación ('¿cómo te sentiste durante la entrevista y qué te resultó más difícil?'), permitiendo nombrar y procesar frustración, ansiedad o sorpresa antes de revisar datos objetivos.",
                            "Durante la fase de Contenido revisas conjuntamente los datos específicos y observables recolectados (ej. preguntas cerradas excesivas, ausencia de priorización en el plan o desorden en la entrega), contrastándolos con la autoevaluación del propio residente. La convergencia entre su percepción y tus observaciones concretas incrementa de forma significativa la aceptación de las brechas y reduce la actitud defensiva.",
                            "En la fase de Coaching acuerdan juntos una o dos acciones concretas, alcanzables y con plazo de reevaluación: 'en las próximas tres guardias usarás una tarjeta mental de reconciliación farmacológica antes de cerrar la nota y lo revisaremos el viernes'. Dar seguimiento explícito a ese microcompromiso demuestra que la retroalimentación importa realmente y consolida hábitos duraderos de excelencia profesional.",
                        ],
                    },
                    {
                        "titulo": "Mentoría estructurada, patrocinio y detección del residente con dificultades",
                        "rotulos": [
                            "Mentoría vs coaching",
                            "Desarrollo longitudinal",
                            "Diagnóstico temprano",
                            "Plan de remediación",
                        ],
                        "puntos": [
                            "Distinguir entre mentoría, coaching y patrocinio clarifica el impacto que un R4 puede ofrecer a los residentes menores. El coaching se enfoca en perfeccionar una habilidad puntual en el corto plazo (como presentar mejor un caso); la mentoría es una relación longitudinal de orientación sobre valores, bienestar, carrera y equilibrio vital; y el patrocinio (sponsorship) implica usar tu reputación y redes para recomendar activamente a un residente talentoso en proyectos o rotaciones.",
                            "Una mentoría efectiva comienza pactando expectativas, frecuencia de reuniones (por ejemplo, trimestrales de 30 minutos fuera de la presión del pase de visita), confidencialidad y metas del semestre. Practicar escucha atenta sin imponer tu propia trayectoria profesional ayuda al residente menor a descubrir su identidad como internista, evitar decisiones precipitadas por presión grupal y construir resiliencia ante los inevitables tropiezos formativos.",
                            "Detectar tempranamente al residente con dificultades académicas o profesionales evita que las brechas se cronifiquen hasta el final del año. Conviene clasificar el problema en dominios concretos —déficit de conocimiento, fallas de razonamiento clínico, desorganización/eficiencia, actitudes/profesionalismo o factores extrínsecos como salud mental, duelo o burnout— ya que un estudiante agotado por depresión necesita apoyo clínico y descarga temporal, no un castigo de guardias adicionales.",
                            "Ante un desempeño persistentemente por debajo de lo esperado, el rol del R4 es documentar hechos observables con confidencialidad y escalar oportunamente al profesor titular para activar un plan formal de remediación con metas medibles, tutoría cercana y fechas claras de reevaluación. La remediación respetuosa protege simultáneamente la seguridad de los pacientes hospitalizados y el derecho del residente a una oportunidad justa y estructurada de mejora.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa rápida de herramientas docentes en Medicina Interna",
                    "columnas": ["Herramienta", "Duración / Frecuencia", "Uso óptimo en el servicio"],
                    "filas": [
                        ["ABP (caso disparador)", "45–60 min semanal", "Integrar fisiopatología, incertidumbre diagnóstica y estudio dirigido"],
                        ["One-Minute Preceptor", "3–5 min por caso", "Enseñanza rápida al pie de la cama con R1-R2 durante pases saturados"],
                        ["SNAPPS", "5–8 min liderado por alumno", "Promover razonamiento explícito y autonomía en R2-R4"],
                        ["Mini-CEX", "15–20 min + 5 feedback (4–6/año)", "Evaluación directa en escala 1–9 de 7 competencias clínicas reales"],
                        ["R2C2", "10–15 min tras evaluación", "Retroalimentación dialógica que traduce hallazgos en plan de acción"],
                    ],
                },
                "banderas_rojas": [
                    "Calificar sistemáticamente 8 o 9 en todos los dominios del Mini-CEX ('indulgencia') ocultando brechas reales de exploración o juicio clínico.",
                    "Basar toda la evaluación de un residente en impresiones de pasillo sin haberlo observado directamente con un paciente.",
                    "Responder de inmediato por el aprendiz en el pase de visita impidiéndole comprometerse con un diagnóstico y exponer su razonamiento.",
                    "Confundir un deterioro de desempeño secundario a depresión, duelo o burnout severo con 'falta de interés' o negligencia.",
                    "Dar retroalimentación pública humillante o recurrir siempre al 'sándwich' ambiguo que diluye el área concreta de mejora.",
                ],
                "perlas": [
                    "Enseñar bien no es transmitir todo lo que sabes: es crear la fricción cognitiva justa para que el residente construya y pruebe su propio criterio.",
                    "En el One-Minute Preceptor, obtener un compromiso explícito antes de corregir es el paso con mayor poder diagnóstico sobre el pensamiento del alumno.",
                    "Un solo Mini-CEX es una fotografía aislada; cuatro a seis observaciones por distintos docentes en escenarios variados forman una película confiable.",
                    "En toda sesión de docencia, una diapositiva con cuatro líneas claras y un buen caso supera a treinta láminas llenas de tablas ilegibles.",
                    "Antes de exigir mejora técnica tras un error, explora con R2C2 la reacción emocional y los obstáculos reales del entorno.",
                    "La mejor mentoría escucha más de lo que aconseja y ayuda al residente a encontrar su propia ruta profesional.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección de R4 pasarás de ser buen clínico a ser educador médico efectivo: revisaremos diseño instruccional, ABP, las microhabilidades del One-Minute Preceptor, evaluación Mini-CEX y mentoría longitudinal.",
                "puentes": [
                    "Iniciemos con los principios de diseño instruccional: objetivos medibles de Bloom, alineación constructiva y reducción de carga cognitiva.",
                    "Ahora exploremos cómo conducir un aprendizaje basado en problemas realista que active el razonamiento clínico progresivo.",
                    "Llevemos la docencia directamente al pie de la cama mediante el One-Minute Preceptor y el modelo SNAPPS.",
                    "Continuemos con la evaluación directa por competencias usando el Mini-CEX de manera válida, justa y libre de sesgos.",
                    "Profundicemos en la retroalimentación efectiva con el modelo R2C2 para convertir hallazgos en cambios concretos.",
                    "Cerraremos diferenciando mentoría, coaching y patrocinio, y abordando con rigor humano al residente con dificultades.",
                ],
                "cierre": "La trascendencia de un internista no solo vive en los pacientes que atiende, sino en la calidad clínica y humana de los residentes a quienes forma cada día.",
            },
            "tarjetas": [
                card("¿Qué plantea el principio de alineación constructiva al diseñar una sesión clínica?", "Coherencia directa entre objetivos de aprendizaje observables (Bloom), actividades prácticas realizadas en clase y método de evaluación del dominio."),
                card("¿Qué cuatro niveles conforman la pirámide de evaluación clínica de Miller?", "Sabe (conocimiento), Sabe cómo (competencia aplicada en papel/viñeta), Demuestra cómo (observación/simulación) y Hace (desempeño real diario)."),
                card("¿Cuáles son las cinco microhabilidades del modelo One-Minute Preceptor (Neher 1992)?", "1) Obtener compromiso, 2) Indagar evidencia de soporte, 3) Enseñar reglas generales, 4) Reforzar aciertos y 5) Corregir errores."),
                card("¿Qué diferencia estructural distingue al modelo SNAPPS del One-Minute Preceptor?", "SNAPPS es liderado activamente por el aprendiz (resume, acota diferenciales, analiza, pregunta, propone plan y elige tema de estudio)."),
                card("¿Qué siete dominios evalúa el formato Mini-CEX validado por Norcini (2003)?", "Entrevista clínica, exploración física, profesionalismo/humanismo, juicio clínico, consejería, organización/eficiencia y competencia clínica global."),
                card("¿Qué escala utiliza el Mini-CEX y cuántas observaciones anuales recomiendan para buena confiabilidad?", "Escala de 1 a 9 (1–3 insatisfactorio, 4–6 satisfactorio, 7–9 superior) con al menos 4 a 6 encuentros anuales por distintos evaluadores."),
                card("¿En qué consiste el 'efecto halo' como sesgo al calificar un Mini-CEX?", "Permitir que una impresión global muy positiva (ej. empatía o carisma) infle automáticamente las calificaciones en dominios independientes como juicio clínico."),
                card("¿Qué significan las cuatro fases del modelo de retroalimentación R2C2?", "Relationship (relación/confianza), Reaction (explorar reacción emocional), Content (revisar datos objetivos) y Coaching (co-diseñar plan de mejora)."),
                card("¿Por qué el método 'sándwich' de retroalimentación pierde eficacia frente a modelos dialógicos?", "Porque resulta predecible, genera desconfianza ante el elogio inicial, diluye el mensaje central de mejora y mantiene al aprendiz en rol pasivo."),
                card("¿Qué diferencia existe entre coaching, mentoría y patrocinio (sponsorship) en residencia?", "Coaching afina una destreza puntual; mentoría guía el desarrollo longitudinal de carrera y valores; patrocinio abre activamente puertas y oportunidades."),
                card("En el aprendizaje basado en problemas (ABP), ¿por qué se utiliza revelación progresiva del caso?", "Para replicar la incertidumbre clínica real, obligar a actualizar probabilidades paso a paso y prevenir el sesgo retrospectivo."),
                card("¿Qué cuatro categorías deben explorarse ante un residente con dificultades persistentes de desempeño?", "Conocimiento/habilidad clínica, organización/eficiencia, profesionalismo/actitud y factores externos o de salud mental (burnout, duelo, depresión)."),
            ],
            "preguntas": [
                preg(
                    "Un R4 está diseñando una sesión de 45 minutos para enseñar a los R1 a manejar la cetoacidosis diabética en guardia. ¿Cuál objetivo de aprendizaje está mejor redactado según la taxonomía de Bloom y la alineación constructiva?",
                    [
                        "Conocer ampliamente la fisiopatología histórica de la diabetes mellitus tipo 1",
                        "Revisar toda la guía de la ADA leyendo las diapositivas en orden secuencial",
                        "Calcular reposición hídrica, ajuste de potasio e inicio seguro de insulina IV en tres viñetas clínicas con retroalimentación inmediata",
                        "Familiarizarse con la epidemiología mundial de las emergencias hiperglucémicas",
                    ],
                    2,
                    "El objetivo observable y accionable ('calcular... en tres viñetas') alinea práctica real con el nivel 'sabe cómo/demuestra cómo' de Miller.",
                ),
                preg(
                    "Durante el pase de visita, un R1 presenta un caso de disnea pero se detiene diciendo 'no estoy seguro qué tiene, dígame qué estudios pido'. Aplicando el One-Minute Preceptor, ¿cuál es la respuesta docente más eficaz?",
                    [
                        "Indicarle directamente que pida dímero D y angio-TC para terminar rápido el pase",
                        "Solicitar primero un compromiso: 'con los datos que ya recolectaste, ¿cuáles son tus dos hipótesis principales y qué te inclina hacia una?'",
                        "Mandarlo a leer un capítulo entero y suspender la valoración del paciente hasta mañana",
                        "Pedirle al R3 que presente todo el caso desde cero ignorando al R1",
                    ],
                    1,
                    "Obtener un compromiso explícito activa el razonamiento del residente y permite diagnosticar con precisión dónde radica su brecha educativa.",
                ),
                preg(
                    "Al completar 12 formatos Mini-CEX durante el semestre, notas que un adscrito califica 9/9 en todos los dominios a todos los residentes sin observaciones escritas. ¿Qué consecuencia psicométrica y educativa ocurre?",
                    [
                        "Aumenta la validez predictiva porque demuestra alta motivación del servicio",
                        "Garantiza la aprobación automática de la generación ante el CMMI",
                        "Sesgo de indulgencia extrema que elimina la validez discriminativa del instrumento e impide detectar necesidades reales de retroalimentación",
                        "Reduce la especificidad de caso haciendo innecesarias más observaciones",
                    ],
                    2,
                    "La indulgencia extrema vacía de valor formativo el Mini-CEX; requiere calibración docente y comentarios específicos basados en observación.",
                ),
                preg(
                    "¿Cuál de las siguientes acciones refleja correctamente la fase de 'Reacción' del modelo R2C2 tras una evaluación clínica desfavorable?",
                    [
                        "Imponer de inmediato una lista de diez capítulos obligatorios antes de escuchar al aprendiz",
                        "Preguntar '¿cómo te sentiste durante el encuentro y qué parte consideras que fue más retadora?' y validar su respuesta sin juzgar",
                        "Iniciar diciendo dos cumplidos genéricos para amortiguar la noticia",
                        "Publicar el resultado en la pizarra del servicio para motivar competitividad",
                    ],
                    1,
                    "R2C2 atiende la respuesta emocional antes de analizar los datos objetivos, reduciendo la actitud defensiva y facilitando el aprendizaje.",
                ),
                preg(
                    "Un R3 autónomo y motivado te presenta un caso de pericarditis constrictiva usando el modelo SNAPPS. ¿Qué elemento corresponde específicamente a la 'S' final de SNAPPS?",
                    [
                        "Solicitar al jefe de servicio que le firme la nota de evolución sin leerla",
                        "Sancionar al residente menor que no solicitó ecocardiograma al ingreso",
                        "Seleccionar un tema relacionado con sus propias dudas del caso para aprendizaje autodirigido y revisión posterior",
                        "Suspender la discusión clínica antes de plantear diferenciales",
                    ],
                    2,
                    "En SNAPPS la 'S' final (Select a case-related issue for self-directed learning) consolida el estudio dirigido nacido de brechas reales.",
                ),
                preg(
                    "Para mejorar la confiabilidad del Mini-CEX en un programa de Medicina Interna, ¿qué estrategia está mejor respaldada por la evidencia publicada por Norcini?",
                    [
                        "Realizar un único Mini-CEX de 60 minutos con el profesor titular al final del R4",
                        "Acumular 4 a 6 encuentros observados breves (15–20 min) al año por evaluadores distintos y en diferentes escenarios clínicos",
                        "Sustituir la observación con paciente real por un cuestionario de opción múltiple",
                        "Permitir que el residente llene su propia hoja y recabe firma sin presencia del evaluador",
                    ],
                    1,
                    "La variabilidad entre casos y evaluadores exige múltiples muestreos breves con distintos docentes para lograr estimación confiable.",
                ),
                preg(
                    "Un R2 que solía ser puntual y brillante empieza a olvidar pendientes, se muestra irritable y comete dos errores menores de dosificación en tres semanas. ¿Cuál es la primera hipótesis educativa responsable?",
                    [
                        "Asumir pérdida súbita de capacidad intelectual e iniciar trámite de baja definitiva",
                        "Duplicarle el número de guardias para forzar disciplina operativa",
                        "Explorar en privado factores subyacentes de sobrecarga, burnout, salud mental o crisis personal además de revisar sus procesos de organización",
                        "No intervenir hasta que termine el año académico para evitar incomodidad",
                    ],
                    2,
                    "Un declive abrupto en un residente previamente sólido sugiere causas reversibles como agotamiento, salud mental o estrés grave que exigen abordaje confidencial.",
                ),
                preg(
                    "¿Cuál enunciado ilustra mejor el rol de 'patrocinador' (sponsor) frente al de 'mentor' en la formación de residentes de Medicina Interna?",
                    [
                        "Recomendar activamente ante el investigador principal a una R2 destacada para liderar el manuscrito del registro institucional de insuficiencia cardiaca",
                        "Escuchar una vez al mes las inquietudes de una R1 sobre manejo del tiempo",
                        "Corregir la técnica de exploración de tiroides durante un pase de visita",
                        "Explicar en clase los criterios diagnósticos de lupus eritematoso sistémico",
                    ],
                    0,
                    "El patrocinador aboga activamente y utiliza su capital profesional para conectar al residente con oportunidades concretas de crecimiento.",
                ),
            ],
            "caso": {
                "titulo": "Docencia R4: Mini-CEX y retroalimentación a un R1 en piso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Observas directamente durante 18 minutos un Mini-CEX de un R1 con un paciente de 72 años ingresado por síndrome confusional y caída. El R1 es cálido y empático, pero interrumpe tres veces al familiar, no revisa la lista de fármacos del domicilio y salta directamente a diagnosticar 'demencia avanzada'. ¿Cómo estructurarías la calificación en el formato?",
                        "opciones": [
                            {"t": "Calificar 8/9 en todos los rubros para no desmotivarlo al inicio del año", "ok": False, "ir": "n1", "fb": "Cometes sesgo de indulgencia y efecto halo, privando al R1 de identificar brechas críticas de seguridad."},
                            {"t": "Diferenciar dominios: reconocer trato empático/profesionalismo adecuado y registrar calificación formativa más baja en entrevista y juicio clínico por omitir fármacos y anclaje prematuro", "ok": True, "ir": "n2", "fb": "Evaluación válida y diferenciada: separa fortalezas reales de brechas observables de razonamiento."},
                            {"t": "Reprobar todo el bloque sin darle comentarios verbales para que lea las instrucciones en casa", "ok": False, "ir": "n1", "fb": "El Mini-CEX exige retroalimentación inmediata y constructiva; la puntuación sin diálogo carece de valor formativo."},
                        ],
                    },
                    "n2": {
                        "texto": "Pasas a un espacio privado para los 5 minutos de retroalimentación inmediata usando R2C2. El R1 se ve tenso y dice: 'creo que lo hice fatal porque no supe qué pedir'. ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Empiezas validando su emoción (Reacción), resaltas que mostró excelente empatía y exploras con él qué dato clave faltó antes de cerrar el diagnóstico", "ok": True, "ir": "n3", "fb": "Excelente uso de R2C2: contención emocional, autoevaluación guiada y análisis basado en datos concretos."},
                            {"t": "Le dices 'no exageres' y recitas en monólogo los 12 errores que cometió durante la entrevista", "ok": False, "ir": "n2", "fb": "Invalidar la emoción y abrumar con una lista larga genera parálisis defensiva y bloquea el aprendizaje."},
                            {"t": "Usas un sándwich vago: 'muy bien todo, solo ponte más atento con los viejitos, excelente actitud'", "ok": False, "ir": "n2", "fb": "Ambiguo y carente de acciones medibles; el R1 no sabrá exactamente qué cambiar."},
                        ],
                    },
                    "n3": {
                        "texto": "El R1 comprende que omitió investigar anticolinérgicos y benzodiacepinas y se comprometió a mejorar. ¿Cómo cierras el ciclo de coaching?",
                        "opciones": [
                            {"t": "Le pides que prometa 'estudiar más Geriatría en general' sin fecha ni verificación", "ok": False, "ir": "n3", "fb": "Una meta genérica difícilmente cambia el desempeño en la próxima guardia."},
                            {"t": "Acuerdan un microcompromiso verificable: en los próximos tres ingresos geriátricos ejecutará conciliación completa de fármacos y pausa diagnóstica, y repetirán un Mini-CEX breve en dos semanas", "ok": True, "ir": "fin", "fb": "Cierre perfecto de docencia clínica: meta específica, observable, oportuna y reevaluada."},
                            {"t": "Indicas que ya no necesitará más Mini-CEX durante el resto del semestre porque mostró buena actitud", "ok": False, "ir": "n3", "fb": "La confiabilidad y el seguimiento requieren múltiples observaciones longitudinales."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Ciclo docente completado con rigor y empatía. Aplicaste observación directa sin efecto halo, retroalimentación R2C2 y un plan medible que acelerará la maduración clínica del R1.",
                    },
                },
            },
            "guias": [
                {"nombre": "PubMed — The mini-CEX: a method for assessing clinical skills (Norcini JJ, Ann Intern Med)", "anio": 2003, "url": "https://pubmed.ncbi.nlm.nih.gov/12639081/"},
                {"nombre": "PubMed — A five-step 'microskills' model of clinical teaching (Neher JO, JABFM)", "anio": 1992, "url": "https://pubmed.ncbi.nlm.nih.gov/1496899/"},
                {"nombre": "PubMed — The mini-CEX: a preliminary investigation (Norcini JJ, Ann Intern Med)", "anio": 1995, "url": "https://pubmed.ncbi.nlm.nih.gov/7574198/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b7-comunicacion-conversaciones-dificiles",
            "numero": 3,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Comunicación avanzada y manejo de conversaciones difíciles",
            "subtitulo": "Revelación honesta de errores médicos (CANDOR), cultura justa, conducción de juntas familiares complejas (SPIKES/NURSE) y mediación interdisciplinaria",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Revelación transparente de errores médicos, protocolo SPIKES, empatía NURSE y mediación de conflictos clínicos complejos",
            "preguntaInicial": "Tras un error de duplicación de anticoagulante en piso, un paciente sufre un sangrado gastrointestinal mayor; simultáneamente, su familia exige respuestas inmediatas y dos servicios discuten sobre la indicación de medidas invasivas: ¿cómo conduces una revelación honesta del error, sostienes la junta familiar con empatía estructurada y medias entre las especialidades involucradas?",
            "resumen": {
                "intro": "Las decisiones más críticas en R4 rara vez fallan por desconocer fármacos: fallan cuando una mala noticia se da con tecnicismos fríos, un error se oculta por miedo legal o una junta familiar se polariza. Esta lección desarrolla revelación transparente de errores, cultura justa, juntas familiares con SPIKES y NURSE, y mediación interdisciplinaria.",
                "secciones": [
                    {
                        "titulo": "Revelación transparente de errores médicos y marco CANDOR",
                        "rotulos": [
                            "Imperativo ético",
                            "Preparación previa",
                            "Cuatro elementos clave",
                            "Prevención y soporte",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-conversaciones-dificiles",
                            "Integración de revelación de errores (CANDOR), cultura justa, SPIKES/NURSE y mediación interdisciplinaria.",
                        ),
                        "puntos": [
                            "La revelación honesta (open disclosure) ante un evento adverso con daño es simultáneamente una obligación ética hacia la autonomía del paciente y una práctica de calidad respaldada por la AHRQ a través del marco CANDOR (Communication and Optimal Resolution). La evidencia demuestra que los pacientes y familiares buscan fundamentalmente honestidad sobre lo ocurrido, comprensión de por qué pasó, disculpa sincera y garantía tangible de que se modificarán los procesos para evitar que vuelva a suceder.",
                            "Nunca improvises una revelación en un pasillo ni antes de estabilizar clínicamente al paciente. Antes de acudir a la habitación conviene verificar exclusivamente los hechos confirmados (sin especular culpas ni lanzar acusaciones hacia compañeros), notificar al médico adscrito responsable y al área institucional de calidad/seguridad del paciente, asegurar un espacio privado sin interrupciones y acordar quién conducirá la conversación principal para mantener un mensaje coherente.",
                            "Una conversación de revelación de alto estándar incluye cuatro elementos indispensables: 1) exposición clara y comprensible de los hechos verificados sin jerga evasiva ('hubo una duplicación en la dosis de anticoagulante'), 2) expresión explícita de arrepentimiento y disculpa empática sincera ('lamento profundamente el daño que esto le causó'), 3) plan inmediato de atención para mitigar las consecuencias y 4) compromiso verificable de revisión sistémica y seguimiento con la familia.",
                            "La revelación nunca termina al cerrar la puerta: debe documentarse objetivamente —hechos clínicos, fecha, hora, asistentes y plan acordado, sin conjeturas punitivas— conforme a la NOM-004. Asimismo, debe brindarse acompañamiento emocional al personal involucrado (atención al 'segundo afectado'), evitando que la culpa no atendida fomente ocultamiento futuro.",
                        ],
                    },
                    {
                        "titulo": "Cultura justa y análisis sistémico sin ocultamiento defensivo",
                        "rotulos": [
                            "Tres conductas clave",
                            "Modelo del queso suizo",
                            "Sesgo retrospectivo",
                            "Acciones sistémicas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Articulación entre ética clínica, seguridad del paciente, cultura justa y transparencia institucional.",
                        ),
                        "puntos": [
                            "La cultura justa (Just Culture), formulada para entornos de alto riesgo, abandona los extremos tóxicos tanto de la cultura punitiva ('buscar a quién culpar') como de la permisividad irresponsable ('todo se perdona sin límites'). Su eje central es evaluar la naturaleza de la conducta y el entorno sistémico que la permitió, distinguiendo claramente entre error humano honesto, conducta de riesgo por atajos normalizados y conducta temeraria.",
                            "El error humano es un desliz involuntario o lapsus de memoria facilitado por fatiga, interrupciones o interfaces confusas: la respuesta justa es consolar y rediseñar el proceso. La conducta de riesgo ocurre cuando el profesional toma un atajo porque percibe erróneamente que el riesgo es bajo o la carga exige rapidez (ej. omitir doble verificación): corresponde entrenar, alinear incentivos y eliminar barreras operativas. La conducta temeraria implica ignorar deliberadamente un riesgo sustancial e injustificable, exigiendo intervención disciplinaria.",
                            "Los accidentes graves en Medicina Interna rara vez nacen de una sola falla humana; según el modelo del queso suizo de Reason, ocurren cuando múltiples debilidades latentes —falta de alertas electrónicas, etiquetado similar de fármacos, entregas incompletas y saturación nocturna— se alinean simultáneamente. Conducir un análisis de causa raíz (ACR) riguroso exige desarmar activamente el sesgo retrospectivo ('parecía obvio que eso pasaría') y reconstruir cómo percibían el riesgo los clínicos en ese preciso instante.",
                            "El producto útil de una sesión de morbimortalidad bajo cultura justa no son recomendaciones débiles como 'tener más cuidado' o 'poner atención la próxima vez', sino barreras de diseño fuertes: funciones forzadas en la prescripción electrónica, estandarización de concentraciones, alertas farmacológicas específicas y separación física de medicamentos de alto riesgo (LASA). Al ver cambios tangibles derivados de sus reportes, los residentes reportan más cuasifallas y evitan daños graves antes de que ocurran.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una guardia saturada, una R2 administra potasio concentrado con orden verbal mal escuchada porque no había protocolo de doble chequeo en el servicio. El paciente presenta arritmia revertida. ¿Cómo clasificas la conducta y qué barrera fuerte propones?",
                            "respuesta": "Evitas etiquetarla como conducta temeraria aislada: coexisten error humano/comunicativo y conducta de riesgo facilitada por ausencia de barreras sistémicas. Das soporte a la R2, revelas el evento con honestidad y propones eliminar el almacenamiento libre de ampulas concentradas, prohibir órdenes verbales salvo paro cardiaco y exigir doble verificación independiente.",
                        },
                    },
                    {
                        "titulo": "Conducción estructurada de juntas familiares complejas con SPIKES",
                        "rotulos": [
                            "Preparación y escenario",
                            "Percepción e invitación",
                            "Conocimiento dosificado",
                            "Estrategia y cierre",
                        ],
                        "puntos": [
                            "Las juntas familiares de alta complejidad —como comunicar diagnóstico oncológico metastásico, falla multiorgánica refractaria o transición a cuidados paliativos— requieren planeación deliberada antes de sentarse. El protocolo SPIKES (Baile et al., 2000) sistematiza seis pasos: Setting (entorno privado, asientos al mismo nivel, celulares silenciados y presencia del tomador de decisiones legítimo), Perception (explorar qué entiende ya la familia) e Invitation (preguntar qué nivel de detalle desean recibir).",
                            "Antes de explicar resultados complejos o pronósticos sombríos, resulta indispensable alinear al equipo multidisciplinario fuera de la sala (Medicina Interna, UCI, Trabajo Social, Enfermería o Paliativos) para evitar contradicciones devastadoras frente a la familia. Verificar quién es el familiar portavoz legalmente reconocido y preguntar abiertamente '¿qué les han dicho hasta ahora y qué es lo que más les preocupa?' te ofrece un mapa preciso de malentendidos, expectativas o duelos previos.",
                            "La fase de Knowledge demanda usar lenguaje claro y libre de eufemismos médicos confusos (no decir 'tiene un infiltrado progresivo de mal pronóstico' cuando el hecho es cáncer avanzado no curable), lanzar una breve frase de aviso ('me temo que las noticias no son las que esperábamos') y entregar la información en fragmentos cortos mediante el ciclo Ask–Tell–Ask. Tras cada dato crítico conviene guardar silencio intencional para permitir que la familia procese el impacto sin inundarla.",
                            "En el cierre de Summarize and Strategize resume en pocas frases el estado actual, explicita la recomendación médica alineada con los valores conocidos del paciente y concreta un plan verificable con fechas de seguimiento, control de síntomas y contacto del equipo. Evitar frases vacías de abandono como 'ya no hay nada que hacer' —sustituyéndolas por 'siempre hay mucho que hacer para controlar el dolor, darle comodidad y acompañar a su familia'— preserva la alianza terapéutica hasta el final.",
                        ],
                    },
                    {
                        "titulo": "Gestión de emociones intensas mediante el protocolo NURSE (VitalTalk)",
                        "rotulos": [
                            "Nombrar y comprender",
                            "Respetar y apoyar",
                            "Explorar raíz emocional",
                            "Evitar debate cognitivo",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-conversaciones-dificiles",
                            "Secuencia de respuestas empáticas NURSE para contener emociones antes de retornar al plan terapéutico.",
                        ),
                        "puntos": [
                            "Un error sumamente frecuente en juntas familiares difíciles es intentar 'arreglar' la angustia, el enojo o la negación lanzando más porcentajes, tomografías y argumentos técnicos. La neurobiología de la comunicación confirma que la emoción intensa secuestra transitoriamente el procesamiento cognitivo: mientras la familia se sienta incomprendida o amenazada, no registrará adecuadamente ninguna explicación clínica. La regla cardinal de VitalTalk consiste en atender primero la emoción antes de retomar los datos.",
                            "El acrónimo NURSE ofrece cinco tipos de respuestas empáticas verbales y entrenables: Name (nombrar la emoción observada: 'parece que esta noticia les resulta abrumadora'), Understand (comprender su legitimidad: 'tiene todo el sentido sentirse enojado ante un cambio tan repentino'), Respect (reconocer fortaleza: 'admiro el esfuerzo incansable con el que lo han cuidado'), Support (garantizar compañía: 'vamos a atravesar esto juntos') y Explore ('¿qué es lo que más temen en este momento?').",
                            "El silencio terapéutico de cinco a diez segundos tras una mala noticia suele sentirse eterno para el médico, pero constituye una herramienta insustituible para el familiar que intenta digerir una pérdida irreparable. Sostener una postura abierta, contacto visual respetuoso, tono vocal pausado y expresión congruente —sin mirar el reloj ni cruzar los brazos— comunica presencia humana genuina cuando no existen palabras capaces de eliminar el dolor.",
                            "Ante expresiones intensas como 'no creo en sus estudios, quiero que hagan todo', en lugar de debatir futilidad desde el enfrentamiento, responde validando el deseo de amor y protección ('deseo tanto como usted que hubiera una cura; ojalá los resultados fueran distintos'). Utilizar frases con 'deseo / me preocupa' (wish/worry/wonder) mantiene honestidad pronóstica absoluta sin aplastar brutalmente la esperanza ni alimentar falsas expectativas terapéuticas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una junta por choque séptico refractario, la hija del paciente golpea la mesa gritando: 'ustedes no hicieron suficiente, si no lo intuban y reaniman ahora los voy a demandar'. ¿Cómo respondes en los primeros 30 segundos usando NURSE sin ceder a tratamientos dañinos ni escalar la agresión?",
                            "respuesta": "Mantienes voz calma y postura abierta, validas emoción sin confrontar ('veo que está profundamente asustada y molesta porque ama a su padre; tiene sentido que quiera verlo luchar'), aseguras alianza ('estamos de su lado y queremos lo mejor para él') y exploras ('¿qué cree que desearía él si pudiera escucharnos ahora?') antes de retomar el plan médico.",
                        },
                    },
                    {
                        "titulo": "Mediación interdisciplinaria y alineación de metas de cuidado",
                        "rotulos": [
                            "Raíz del desacuerdo",
                            "Escucha sin interrumpir",
                            "Marco ético común",
                            "Consenso documentado",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Estandarización de razonamiento clínico explícito para alinear hipótesis y metas entre distintas especialidades.",
                        ),
                        "puntos": [
                            "Los desacuerdos clínicos entre especialidades —por ejemplo, si un paciente con neoplasia terminal debe someterse a hemodiálisis aguda, gastrostomía o ingreso a terapia intensiva— rara vez se deben a indiferencia moral; suelen originarse en horizontes temporales distintos, incentivos divergentes o información fragmentada sobre las prioridades vitales del paciente. Nombrar esas diferencias con respeto evita descalificaciones personales y prepara una deliberación ética constructiva.",
                            "Como jefe de residentes o internista coordinador, tu rol de mediador consiste en convocar una mesa breve con todas las voces relevantes —incluyendo enfermería, cuya observación longitudinal al pie de la cama suele aportar información invaluable sobre sufrimiento real— y establecer tres reglas básicas: no interrumpir, hablar desde la intención compartida de beneficiar al paciente y fundamentar cada postura en pronóstico realista y valores conocidos del enfermo.",
                            "Desplazar el debate desde 'qué procedimiento sabemos hacer' hacia 'qué desenlace funcional es posible y qué carga toleraría este paciente para lograrlo' suele destrabar bloqueos crónicos. Cuando persiste incertidumbre clínica genuina, proponer una prueba terapéutica limitada en tiempo (time-limited trial) —por ejemplo, 48 a 72 horas de soporte máximo con criterios objetivos previos de reevaluación— ofrece un puente justo y verificable tanto para los equipos médicos como para la familia.",
                            "Si tras deliberación clínica respetuosa el conflicto ético permanece sin consenso, la ruta institucional apropiada es solicitar interconsulta formal al Comité Hospitalario de Bioética, documentando claramente en el expediente los argumentos técnicos, la voluntad anticipada o preferencias reportadas y las opciones presentadas. Dejar acuerdos verbales ambiguos al cambio de guardia suele obligar al turno nocturno a tomar decisiones irreversibles en crisis.",
                        ],
                    },
                    {
                        "titulo": "Documentación sensible, comunicación de límites y prevención médico-legal",
                        "rotulos": [
                            "Expediente objetivo",
                            "Adecuación del esfuerzo",
                            "Seguridad personal",
                            "Descompresión del equipo",
                        ],
                        "puntos": [
                            "Las notas de juntas familiares y revelación de errores deben redactarse con serenidad, objetividad estricta y apego absoluto a la NOM-004: consignar fecha, hora, participantes con parentesco o cargo, información médica brindada en resumen, preguntas expresadas, reacciones relevantes y acuerdos o metas terapéuticas fijadas. Jamás utilices lenguaje sarcástico, defensivo, acusatorio ni comentarios emocionales impropios dentro de un documento legal público.",
                            "En el abordaje de limitación o adecuación del esfuerzo terapéutico (AET), es indispensable dejar explícita la diferencia entre no iniciar o retirar medidas fútiles y abandonar al paciente. Detallar de forma positiva qué medidas sí continúan —analgesia proporcional, manejo de disnea, higiene, acompañamiento familiar, apoyo espiritual y cuidados paliativos— protege al paciente, otorga certidumbre jurídica al equipo de enfermería y evita órdenes contradictorias durante la madrugada.",
                            "Cuando durante una junta se identifican señales de violencia verbal creciente o amenazas físicas hacia el personal, la seguridad del equipo es prioritaria: mantener salida despejada, evitar confrontación a solas en habitaciones cerradas, activar de inmediato a seguridad hospitalaria y dirección en turno, y solicitar acompañamiento institucional. La empatía médica profesional exige firmeza en el respeto mutuo y nunca obliga a tolerar agresiones físicas.",
                            "Conducir repetidamente revelaciones de error, muertes inesperadas o juntas hostiles genera desgaste emocional acumulativo. Cerrar estas jornadas con cinco minutos de descompresión entre el equipo —validando lo difícil del encuentro y reconociendo aciertos comunicativos— previene fatiga por compasión y fortalece la solidaridad profesional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Protocolos clave para conversaciones difíciles en Medicina Interna",
                    "columnas": ["Situación", "Protocolo / Marco", "Principio rector"],
                    "filas": [
                        ["Error médico con daño", "CANDOR (AHRQ)", "Hechos claros + disculpa sincera + cuidado inmediato + mejora sistémica"],
                        ["Análisis del evento", "Cultura Justa / ACR", "Separar error humano, conducta de riesgo y temeridad; barreras fuertes"],
                        ["Mala noticia compleja", "SPIKES (6 pasos)", "Entorno, percepción, invitación, conocimiento dosificado, empatía, plan"],
                        ["Reacción emocional intensa", "NURSE (VitalTalk)", "Nombrar, comprender, respetar, apoyar y explorar antes de volver a datos"],
                        ["Incertidumbre entre servicios", "Time-Limited Trial", "Prueba acotada con metas objetivas y fecha fija de reevaluación conjunta"],
                    ],
                },
                "banderas_rojas": [
                    "Ocultar o minimizar un error clínico verificable con la esperanza de que el paciente o la familia no lo noten.",
                    "Dar malas noticias o revelar eventos adversos de pie en un pasillo, rodeado de extraños o mientras revisas el teléfono.",
                    "Responder a una explosión emocional familiar con porcentajes, estadísticas o tecnicismos en lugar de empatía NURSE.",
                    "Decir a una familia en cuidados paliativos 'ya no hay nada que hacer' provocando sensación de abandono.",
                    "Escribir juicios personales, culpa hacia compañeros o lenguaje defensivo dentro de la nota oficial del expediente.",
                ],
                "perlas": [
                    "Una disculpa honesta y temprana no es señal de debilidad: humaniza la medicina, reconstruye confianza y reduce sustancialmente el conflicto litigioso.",
                    "Antes de corregir la percepción técnica de una familia alterada, valida la emoción que está detrás de sus palabras.",
                    "El silencio terapéutico de unos segundos tras una mala noticia comunica más respeto y compasión que un discurso largo lleno de eufemismos.",
                    "Las recomendaciones de un análisis de causa raíz que solo piden 'tener más cuidado' casi siempre fracasan; prioriza barreras de sistema.",
                    "Una prueba terapéutica limitada en tiempo con criterios claros construye consenso cuando la familia y el equipo ven distinto el pronóstico.",
                    "Documentar acuerdos de adecuación terapéutica en forma positiva (qué SÍ haremos por confort) evita decisiones contradictorias en la guardia nocturna.",
                ],
            },
            "guion": {
                "entrada": "Las conversaciones más complejas de la especialidad no se improvisan. En este tema dominarás la revelación honesta de errores médicos, la cultura justa, las juntas familiares estructuradas con SPIKES y NURSE, y la mediación interdisciplinaria.",
                "puentes": [
                    "Empecemos por el imperativo ético y operativo de revelar errores médicos con el marco CANDOR.",
                    "Analicemos cómo pasar de la culpa defensiva a una cultura justa centrada en fallas de sistema y barreras fuertes.",
                    "Revisemos la coreografía práctica de una junta familiar difícil mediante los seis pasos del protocolo SPIKES.",
                    "Profundicemos en el manejo de emociones intensas aplicando las respuestas empáticas NURSE de VitalTalk.",
                    "Veamos cómo mediar desacuerdos entre especialidades y alinear metas mediante pruebas terapéuticas acotadas.",
                    "Cerremos con documentación médico-legal serena, adecuación terapéutica positiva y descompresión del equipo.",
                ],
                "cierre": "Cuando no podemos curar una enfermedad, la claridad empática, la honestidad ética y la presencia firme se convierten en nuestra intervención terapéutica más poderosa.",
            },
            "tarjetas": [
                card("¿Qué significa el acrónimo CANDOR de la AHRQ para eventos adversos con daño?", "Communication and Optimal Resolution: marco para revelación temprana, disculpa empática, atención inmediata, análisis sistémico y resolución justa."),
                card("¿Qué cuatro elementos esenciales debe contener una conversación de revelación de error médico?", "Hechos verificados en lenguaje claro, disculpa empática sincera, plan clínico inmediato de estabilización y compromiso de análisis/prevención sistémica."),
                card("¿Qué tres categorías de conducta distingue la Cultura Justa ante un incidente de seguridad?", "Error humano (consolar/rediseñar), conducta de riesgo por atajos (entrenar/corregir incentivos) y conducta temeraria (sancionar desprecio deliberado)."),
                card("¿A quién se denomina 'segundo afectado' o 'segunda víctima' tras un evento adverso grave?", "Al profesional de la salud que sufre impacto emocional, ansiedad, culpa o trauma psicológico secundario tras estar involucrado en un error clínico."),
                card("¿Qué representan los seis pasos del protocolo SPIKES para dar malas noticias?", "Setting (escenario), Perception (percepción), Invitation (invitación), Knowledge (conocimiento dosificado), Empathy (empatía) y Summarize/Strategize (cierre y plan)."),
                card("¿En qué consiste la técnica Ask-Tell-Ask al transmitir información compleja en una junta?", "Preguntar primero qué sabe o quiere saber la familia, dar un fragmento breve y claro, y volver a preguntar para verificar comprensión y reacción."),
                card("¿Qué significan las cinco letras del acrónimo NURSE de VitalTalk para responder a emociones?", "Name (nombrar), Understand (comprender), Respect (respetar), Support (apoyar) y Explore (explorar la emoción subyacente)."),
                card("¿Por qué resulta contraproducente aportar muchos datos técnicos inmediatamente ante un familiar enojado o en shock?", "Porque la activación emocional intensa bloquea transitoriamente el procesamiento cognitivo; primero debe validarse y contenerse la emoción."),
                card("¿En qué consiste la estructura comunicativa 'deseo / me preocupa' (wish/worry)?", "Validar esperanza compasiva ('deseo tanto como usted que hubiera cura') seguida de honestidad pronóstica clara ('me preocupa que el cuerpo ya no responda')."),
                card("¿Qué es una prueba terapéutica limitada en tiempo (time-limited trial) en conflictos clínicos?", "Acuerdo entre equipo y familia para aplicar un tratamiento intensivo durante un plazo definido con metas objetivas previas de continuación o transición."),
                card("¿Qué principio debe guiar la redacción de órdenes de adecuación del esfuerzo terapéutico (AET)?", "Documentar en positivo qué medidas de confort, analgesia, control de síntomas y acompañamiento SÍ continúan, evitando la narrativa de 'no hacer nada'."),
                card("¿Qué error se comete al concluir un análisis de causa raíz recomendando únicamente 'poner más atención'?", "Es una barrera humana débil dependiente de memoria y fatiga; se requieren barreras de diseño fuertes como alertas, funciones forzadas y estandarización."),
            ],
            "preguntas": [
                preg(
                    "Un paciente recibe una dosis duplicada de insulina por confusión en el cambio de turno y presenta hipoglucemia grave revertida sin secuelas permanentes. Según el marco CANDOR, ¿cuál es el paso ético y profesional correcto?",
                    [
                        "No informar al paciente porque se recuperó por completo y así se evita una queja innecesaria",
                        "Explicar en privado al paciente y su familia los hechos verificados, pedir disculpa sincera, detallar el monitoreo actual y comprometerse a revisar el proceso sistémico",
                        "Informar que fue una reacción impredecible del paciente para proteger la reputación del hospital",
                        "Esperar a que la familia sospeche el error antes de comentar cualquier detalle",
                    ],
                    1,
                    "La revelación honesta temprana (CANDOR) es obligatoria ante errores con daño clínico y exige claridad, disculpa, cuidado inmediato y mejora de procesos.",
                ),
                preg(
                    "Durante una junta familiar para comunicar cáncer pancreático metastásico irresecable, el hijo dice entre lágrimas: 'entonces ustedes se están rindiendo'. ¿Qué respuesta aplica mejor el protocolo NURSE?",
                    [
                        "'No nos rendimos, las estadísticas dicen que la sobrevida a un año es menor del 15 %'",
                        "'Por favor cálmese para poder leerle el reporte de la tomografía completo'",
                        "'Veo lo doloroso y frustrante que es escuchar esto; no vamos a abandonarlos y trabajaremos juntos para controlar su dolor y cuidar lo más importante para él'",
                        "'Esa es una reacción de negación normal en la etapa uno del duelo de Kübler-Ross'",
                    ],
                    2,
                    "La respuesta nombra y valida la emoción, expresa apoyo explícito ('no vamos a abandonarlos') y evita confrontar con estadísticas frías o etiquetas técnicas.",
                ),
                preg(
                    "En el marco de Cultura Justa, un médico residente se salta deliberadamente un protocolo de asepsia y tiempo fuera quirúrgico a pesar de advertencias explícitas de enfermería solo por 'terminar antes e irse a comer'. ¿Qué categoría y acción corresponden?",
                    [
                        "Error humano simple: consolar y no aplicar ninguna medida de responsabilidad",
                        "Falla exclusiva del equipo informático del hospital",
                        "Conducta temeraria: desprecio consciente de un riesgo sustancial e injustificable que requiere medida disciplinaria formal",
                        "Variabilidad esperada de aprendizaje sin necesidad de revisión",
                    ],
                    2,
                    "Ignorar de forma deliberada un riesgo conocido y normas obligatorias de seguridad por conveniencia personal constituye conducta temeraria.",
                ),
                preg(
                    "¿Cuál de los siguientes pasos del protocolo SPIKES suele omitirse con más frecuencia cuando un residente apurado entrega una mala noticia?",
                    [
                        "Recitar todos los valores de laboratorio alterados sin pausa",
                        "Explorar primero la percepción previa del paciente/familia e invitar a definir cuánta información desean recibir",
                        "Firmar rápidamente el alta voluntaria al término de la charla",
                        "Utilizar términos médicos en latín para mantener distancia profesional",
                    ],
                    1,
                    "Omitir Perception e Invitation lleva a entregar datos en dosis inadecuadas o sobre supuestos completamente distintos a los que tiene la familia.",
                ),
                preg(
                    "Un paciente de 84 años con demencia grave y neumonía recurrente enfrenta desacuerdo entre Medicina Interna (enfoque de confort) y Nefrología (iniciar hemodiálisis). La familia está indecisa y exhausta. ¿Qué herramienta mediadora resulta más constructiva?",
                    [
                        "Realizar la hemodiálisis de inmediato sin informar a la familia para evitar conflicto",
                        "Proponer una mesa multidisciplinaria basada en valores del paciente y, ante incertidumbre compartida, considerar una prueba terapéutica limitada en tiempo con criterios objetivos claros",
                        "Dejar que cada servicio escriba indicaciones contradictorias en el expediente para que enfermería decida",
                        "Retirar el contacto con la familia hasta que firmen la opción más rápida",
                    ],
                    1,
                    "La deliberación interdisciplinaria centrada en metas y el time-limited trial permiten construir acuerdos éticos verificables sin polarizar el cuidado.",
                ),
                preg(
                    "Al realizar el análisis de causa raíz de una confusión entre heparina no fraccionada y solución salina en un turno nocturno, ¿cuál acción correctiva tiene mayor eficacia sistémica?",
                    [
                        "Enviar un correo recordando a todo el personal que 'lea bien las etiquetas'",
                        "Hacer firmar una carta compromiso de atención a las enfermeras de turno",
                        "Separar físicamente medicamentos de aspecto similar, usar envases prellenados estandarizados y exigir doble verificación independiente en bombas",
                        "Aumentar las sanciones verbales durante el pase de guardia matutino",
                    ],
                    2,
                    "Las barreras físicas y tecnológicas fuertes previenen errores con mucha mayor eficacia que los recordatorios o exhortos a la atención humana.",
                ),
                preg(
                    "¿Cuál enunciado refleja una documentación médico-legal adecuada tras una junta de revelación de error conforme a la NOM-004?",
                    [
                        "'El familiar se puso muy necio y nos gritó por una equivocación absurda del servicio nocturno'",
                        "No documentar la reunión para que no quede evidencia escrita en el expediente",
                        "Consignar fecha, hora, asistentes, hechos clínicos objetivos comunicados, disculpa/plan terapéutico actual, dudas expresadas y compromiso de seguimiento",
                        "Modificar la nota previa del turno nocturno borrando el medicamento duplicado",
                    ],
                    2,
                    "El expediente debe reflejar objetividad, serenidad, trazabilidad completa y respeto absoluto sin adjetivos defensivos ni alteraciones retroactivas.",
                ),
                preg(
                    "¿Cuál frase ilustra mejor el uso apropiado del 'deseo / me preocupa' (wish/worry) con un familiar que pide 'hacer un milagro' ante falla orgánica terminal?",
                    [
                        "'Los milagros no existen y usted debe aceptar la realidad hoy mismo'",
                        "'Haré todo lo posible por conseguir un milagro si usted insiste'",
                        "'Deseo profundamente que hubiera un tratamiento capaz de revertir esto; me preocupa que su cuerpo ya no tolere medidas invasivas sin aumentar su sufrimiento'",
                        "'Pregúntele mejor al turno de la tarde porque yo voy saliendo'",
                    ],
                    2,
                    "Wish/worry equilibra alineación emocional compasiva ('deseo') con honestidad pronóstica clara ('me preocupa') sin abandonar ni engañar.",
                ),
            ],
            "caso": {
                "titulo": "Comunicación R4: error de medicación y junta familiar tensa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante la mañana detectas que una paciente de 68 años recibió ayer doble dosis de apixabán por duplicidad entre nota de ingreso y orden electrónica, presentando melena y caída de Hb de 10.8 a 7.2 g/dL. Ya está hemodinámicamente estable tras transfusión y suspensión del fármaco. ¿Qué decides hacer antes de hablar con la familia?",
                        "opciones": [
                            {"t": "Entras de inmediato solo en el pasillo diciendo que 'probablemente fue culpa del sistema y de urgencias'", "ok": False, "ir": "n1", "fb": "Improvisar en pasillo y culpar a terceros erosiona la confianza y vulnera la confidencialidad."},
                            {"t": "Verificas hechos exactos, confirmas estabilización clínica, coordinas mensaje único con tu adscrito y Calidad/Seguridad y preparas sala privada", "ok": True, "ir": "n2", "fb": "Preparación impecable alineada con CANDOR: hechos verificados, equipo coordinado y entorno adecuado."},
                            {"t": "Esperas al alta hospitalaria para ver si la familia pregunta por la transfusión", "ok": False, "ir": "n1", "fb": "Retrasar u ocultar la revelación de un evento adverso con daño viola la ética médica y destruye confianza."},
                        ],
                    },
                    "n2": {
                        "texto": "En la sala privada, explicas claramente la duplicación del anticoagulante y el manejo actual. El esposo pregunta indignado: '¿cómo pudo pasar algo así en este hospital? ¿quién tuvo la culpa?'. ¿Cuál es tu mejor respuesta?",
                        "opciones": [
                            {"t": "'Lamento profundamente este daño; tiene todo el sentido que esté enojado. El error ocurrió por una duplicación en nuestras órdenes, no por descuido de su esposa; estamos revisando el proceso para impedir que vuelva a suceder'", "ok": True, "ir": "n3", "fb": "Revelación ejemplar: disculpa sincera, validación NURSE, transparencia factual y compromiso sistémico."},
                            {"t": "'En realidad son riesgos normales de cualquier anticoagulante y no hubo ningún error grave'", "ok": False, "ir": "n2", "fb": "Minimizar un error comprobado invalida al familiar y suele disparar quejas y litigios."},
                            {"t": "'Fue el R1 de turno de anoche; ya lo regañaremos fuerte mañana'", "ok": False, "ir": "n2", "fb": "Rompe la cultura justa, desvía culpas individuales y oculta la falla latente de duplicidad electrónica."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras contener la emoción y acordar plan de vigilancia, ¿cómo cierras el evento para la paciente, el expediente y el equipo residente?",
                        "opciones": [
                            {"t": "Archivas el asunto verbalmente para evitar mal ambiente en el servicio", "ok": False, "ir": "n3", "fb": "Sin documentación, análisis de causa raíz ni soporte al equipo, el error tiene alta probabilidad de repetirse."},
                            {"t": "Documentas nota objetiva conforme a NOM-004, reportas al comité de seguridad para barrera electrónica anti-duplicidad y brindas apoyo confidencial al segundo afectado", "ok": True, "ir": "fin", "fb": "Cierre magistral: rigor legal, mejora sistémica fuerte y cuidado humano de tu propio equipo."},
                            {"t": "Pides a todos los residentes firmar una carta donde prometen no volver a equivocarse", "ok": False, "ir": "n3", "fb": "Inútil como barrera de seguridad y perpetúa cultura punitiva defensiva."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con ética sobresaliente. Ejecutaste revelación honesta CANDOR, empatía NURSE y rediseño bajo cultura justa protegiendo a la paciente y a tu equipo.",
                    },
                },
            },
            "guias": [
                {"nombre": "AHRQ — Communication and Optimal Resolution (CANDOR) Toolkit", "anio": 2022, "url": "https://www.ahrq.gov/patient-safety/capacity/candor/index.html"},
                {"nombre": "PubMed — SPIKES: A Six-Step Protocol for Delivering Bad News (Baile WF, Oncologist)", "anio": 2000, "url": "https://pubmed.ncbi.nlm.nih.gov/10964998/"},
                {"nombre": "PubMed — Approaching Difficult Communication Tasks in Oncology (Back AL, CA Cancer J Clin)", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/15890634/"},
                {"nombre": "VitalTalk — Clinician Resources for Serious Illness Communication", "anio": 2024, "url": "https://www.vitaltalk.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b7-bienestar-medico-burnout",
            "numero": 4,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Bienestar médico y prevención del burnout",
            "subtitulo": "Síndrome de burnout (OMS/Maslach), fatiga por compasión, ergonomía cognitiva, salud mental del médico y cultura laboral saludable",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Triada de Maslach, fatiga por compasión, ergonomía cognitiva y las 9 estrategias organizacionales de bienestar",
            "preguntaInicial": "A mitad del R4 observas que una compañera brillante se despierta con palpitaciones antes de ir al hospital, evita hablar con los familiares, se describe 'vacía y en piloto automático' y comete olvidos frecuentes: ¿cómo diferencias burnout, fatiga por compasión y depresión, qué cambios de ergonomía cognitiva y liderazgo protegen al equipo y cómo canalizas ayuda sin estigma?",
            "resumen": {
                "intro": "El desgaste profesional dejó de ser un tabú silencioso para reconocerse como una amenaza directa a la salud de los médicos y a la seguridad de los pacientes hospitalizados: múltiples cohortes muestran que los equipos agotados cometen significativamente más errores de medicación, presentan mayor rotación y experimentan mayor ideación suicida. Lejos de resolverse únicamente con frases de autoayuda, prevenir el burnout exige comprender su base ocupacional sistémica, cuidar la fatiga por compasión, aplicar ergonomía cognitiva en los flujos de trabajo y promover activamente una cultura laboral saludable.",
                "secciones": [
                    {
                        "titulo": "Definición, epidemiología y diagnóstico diferencial del burnout",
                        "rotulos": [
                            "Triada de Maslach",
                            "Clasificación CIE-11",
                            "Impacto en seguridad",
                            "Diferencial clínico",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-bienestar-burnout",
                            "Panorama integrado de burnout, riesgo emocional, ergonomía cognitiva y estrategias organizacionales.",
                        ),
                        "puntos": [
                            "El síndrome de burnout, operacionalizado por Maslach mediante el inventario MBI, se compone de tres dimensiones: agotamiento emocional (sensación de haber vaciado los recursos físicos y afectivos), despersonalización o cinismo (distancia fría y actitudes deshumanizadas hacia pacientes y colegas) y baja realización personal (sentimiento persistente de ineficacia profesional). En la CIE-11 la OMS lo clasifica como fenómeno ocupacional (código QD85) resultante del estrés crónico laboral no gestionado con éxito.",
                            "Considerar el burnout únicamente como fragilidad individual del residente es un error conceptual y ético. El informe de la National Academy of Medicine (2019) subraya que la mayoría de sus determinantes derivan del entorno de trabajo: carga excesiva de pacientes, horas prolongadas con privación de sueño, baja autonomía en horarios, carga clerical desproporcionada del expediente electrónico y desalineación entre valores vocacionales y presiones administrativas del hospital.",
                            "La relevancia clínica es indiscutible y bidireccional: un residente con burnout no solo sufre deterioro cardiovascular, metabólico, trastornos del sueño y mayor riesgo de consumo problemático de sustancias, sino que duplica su probabilidad de errores médicos autorreportados, reduce empatía percibida por pacientes y disminuye el tiempo dedicado a la docencia de residentes menores. Proteger el bienestar del clínico es, en última instancia, proteger la calidad asistencial del servicio.",
                            "Resulta indispensable diferenciar burnout ocupacional de trastorno depresivo mayor y ansiedad generalizada: aunque pueden coexistir y el burnout prolongado aumenta el riesgo de depresión, el burnout se circunscribe inicialmente al entorno laboral y mejora parcialmente en vacaciones o descansos reales, mientras que la depresión genera anhedonia global, desesperanza, alteraciones psicomotoras e ideación autolítica transversales a todas las esferas vitales y exige atención psiquiátrica oportuna.",
                        ],
                    },
                    {
                        "titulo": "Fatiga por compasión, estrés traumático secundario y daño moral",
                        "rotulos": [
                            "Desgaste empático",
                            "Trauma secundario",
                            "Daño moral clínico",
                            "Resiliencia compasiva",
                        ],
                        "puntos": [
                            "La fatiga por compasión aparece de manera insidiosa cuando los clínicos atienden de forma sostenida sufrimiento humano intenso, muertes frecuentes y duelos familiares complejos sin tiempo adecuado de procesamiento ni soporte emocional. A diferencia del burnout —que puede surgir en cualquier profesión sometida a burocracia y sobrecarga—, la fatiga por compasión brota del costo neurobiológico de conectar empáticamente con el dolor ajeno guardia tras guardia.",
                            "Cuando el residente queda expuesto de forma súbita a eventos devastadores (reanimaciones pediátricas o de pacientes jóvenes, agresiones, muertes evitables o eventos centinela), puede desarrollar síntomas de estrés traumático secundario similares al estrés postraumático: recuerdos intrusivos, pesadillas, hipervigilancia, evitación de ciertas salas o embotamiento afectivo. Reconocer estas reacciones como respuestas humanas esperables ante trauma vicario reduce la vergüenza y facilita pedir apoyo.",
                            "Un concepto complementario de gran pertinencia en hospitales públicos y privados es el daño moral (moral injury): el sufrimiento psicológico profundo que surge cuando el médico sabe exactamente qué atención merece el paciente, pero restricciones externas —falta de insumos, camas, estudios oportunos o incentivos administrativos— le impiden brindarla. Etiquetar ese dolor como 'falta de resiliencia' resulta injusto y agrava el cinismo institucional.",
                            "Transformar el desgaste empático requiere prácticas intencionales de cierre emocional: reconocer las pérdidas difíciles con breves minutos de silencio o debriefing grupal tras muertes impactantes ('the pause'), mantener límites saludables que permitan acompañar con calidez sin fusionar la identidad propia con cada desenlace fatal y cultivar redes colegiales donde sea lícito admitir vulnerabilidad sin temor a perder respeto profesional.",
                        ],
                    },
                    {
                        "titulo": "Ergonomía cognitiva, manejo de interrupciones y carga del expediente",
                        "rotulos": [
                            "Tres tipos de carga",
                            "Costo de interrupciones",
                            "Trabajo en bloques",
                            "Higiene del EHR",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Diseño ético de procesos clínicos y eliminación de tareas de bajo valor para sostener la seguridad.",
                        ),
                        "puntos": [
                            "La ergonomía cognitiva busca diseñar el entorno de información, horarios y herramientas hospitalarias respetando los límites reales de la memoria de trabajo y la atención humana. Según la teoría de carga cognitiva, debemos minimizar la carga extrínseca (ruido, formatos redundantes, búsquedas caóticas de estudios) para reservar capacidad mental a la carga intrínseca del diagnóstico complejo y la carga germinal del aprendizaje clínico profundo.",
                            "Un residente en piso recibe decenas de interrupciones por hora entre alarmas, teléfonos, mensajes y preguntas informales. Cada interrupción durante una tarea crítica —como prescribir insulina o conciliar anticoagulantes— multiplica el riesgo de omisión y exige varios minutos para recuperar la concentración previa. Proteger zonas estériles de prescripción ('no interrumpir durante preparación/ordenamiento de alto riesgo') y canalizar preguntas no urgentes a rondas programadas protege simultáneamente la mente del médico y la vida del enfermo.",
                            "Adoptar técnicas de agrupamiento de tareas (batching) reduce radicalmente la fatiga de decisión: responder pendientes administrativos no urgentes en dos ventanas definidas al día, redactar notas evolutivas con plantillas inteligentes libres de copiar-pegar innecesario y utilizar listas de verificación externas para evitar depender exclusivamente de la memoria. Descargar información rutinaria hacia herramientas confiables disminuye la rumiación mental ansiosa al salir del hospital.",
                            "La burocracia del expediente electrónico se ha consolidado como una de las principales causas de desgaste fuera de horario ('pajama time'). Los líderes del servicio pueden abogar por eliminar plantillas infladas con párrafos automáticos ilegibles, simplificar órdenes frecuentes mediante paquetes validados por patología y cuestionar cada reporte redundante que no aporte valor clínico real al paciente ni requisito normativo genuino.",
                        ],
                        "ejercicio": {
                            "pregunta": "Notas que los R1 tardan 2 horas extra cada tarde en redactar evoluciones llenas de laboratorios pegados y son interrumpidos constantemente mientras prescriben antibióticos. ¿Qué dos cambios de ergonomía cognitiva implementas esta misma semana?",
                            "respuesta": "Rediseñas una plantilla SOAP concisa que elimine duplicaciones innecesarias (liberando carga extrínseca) y estableces una franja protegida de 30 minutos de 'prescripción sin interrupciones' con canalización de mensajes no urgentes a una revisión única con enfermería antes del cambio de turno.",
                        },
                    },
                    {
                        "titulo": "Autocuidado fisiológico basado en evidencia y límites sostenibles",
                        "rotulos": [
                            "Sueño y ritmo circadiano",
                            "Ejercicio y nutrición",
                            "Desconexión psicológica",
                            "Cuidado médico propio",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-bienestar-burnout",
                            "Pilares complementarios de autocuidado fisiológico y desconexión cognitiva fuera del turno.",
                        ),
                        "puntos": [
                            "Dormir menos de cinco a seis horas de forma crónica provoca un deterioro neurocognitivo comparable a niveles de intoxicación alcohólica leve, elevando errores de diagnóstico, lentitud de reacción y siniestros viales al conducir posguardia. Priorizar higiene de sueño real (oscuridad, horario estable fuera de guardia, cafeína limitada a primeras horas del turno y siestas estratégicas breves de 20–30 minutos cuando sea posible) no es lujo personal: es responsabilidad clínica de primer orden.",
                            "La actividad física regular —incluso en dosis realistas de 25 a 30 minutos de caminata rápida o fuerza tres a cuatro veces por semana— constituye una de las intervenciones no farmacológicas más robustas para modular eje hipotálamo-hipófisis-suprarrenal, mejorar calidad de sueño y reducir síntomas ansioso-depresivos. De igual forma, planear hidratación accesible y alimentos con proteína y fibra durante la guardia evita los picos hipoglucémicos que agravan irritabilidad y fatiga cognitiva.",
                            "El descanso verdadero no consiste solo en estar físicamente fuera del hospital, sino en lograr desconexión psicológica: silenciar notificaciones de chats laborales que no correspondan a una guardia activa, evitar revisar expedientes desde casa por ansiedad compulsiva y preservar actividades de significado propio fuera de la medicina (vínculos afectivos, música, deporte, naturaleza). Un médico cuya identidad entera cabe dentro de su bata queda extremadamente vulnerable ante cualquier tropiezo clínico.",
                            "Un rasgo cultural riesgoso de nuestra profesión es la autoprescripción informal y la negación de la propia enfermedad. Contar con un médico de cabecera independiente fuera del círculo laboral, acudir a chequeos preventivos, utilizar licencias médicas reales cuando corresponda sin culpa heroica y pedir apoyo psicológico preventivo ante pérdidas o transiciones difíciles construye carreras sostenibles de décadas en lugar de sprints destructivos.",
                        ],
                    },
                    {
                        "titulo": "Salud mental del médico, prevención del suicidio y apoyo confidencial",
                        "rotulos": [
                            "Estigma y barreras",
                            "Señales de alerta",
                            "Conversación directa",
                            "Rutas confidenciales",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Acompañamiento cercano, comunidad de pares y cultura docente que protege la salud mental de los residentes.",
                        ),
                        "puntos": [
                            "La profesión médica presenta históricamente tasas elevadas de depresión y mortalidad por suicidio respecto a la población general, particularmente durante periodos de transición y residencia. El obstáculo principal rara vez es desconocimiento técnico de los síntomas, sino el temor al estigma entre colegas, la creencia errónea de invulnerabilidad y el miedo a repercusiones administrativas en evaluaciones o credenciales futuras.",
                            "Como par o jefe de residentes debes estar atento a señales de alerta persistentes: aislamiento social abrupto, cambios notables en higiene o peso, ausencias no justificadas, lentitud cognitiva progresiva, expresiones de desesperanza o inutilidad ('el servicio estaría mejor sin mí'), aumento en consumo de alcohol o sedantes y abandono de actividades previamente disfrutadas. Desestimar estos signos atribuyéndolos únicamente a 'cansancio de guardia' retrasa intervenciones capaces de salvar vidas.",
                            "Ante sospecha de riesgo suicida, preguntar de manera directa, serena y compasiva ('¿has tenido pensamientos de hacerte daño o desear no despertar?') NO induce la idea; por el contrario, alivia el aislamiento y abre la puerta al auxilio. Evita minimizar el dolor con frases como 'échale ganas' o 'todos pasamos por esto', permanece acompañado de la persona si existe riesgo inminente y activa sin demora valoración psiquiátrica urgente.",
                            "Todo programa de residencia saludable requiere canales confidenciales, gratuitos e independientes de la cadena de evaluación académica (líneas de crisis 24/7, servicios externos de psicoterapia y psiquiatría, grupos de apoyo entre pares). En México, además de los servicios institucionales de salud mental, el acceso oportuno a urgencias psiquiátricas y a la Línea de la Vida (800 911 2000) ofrece respaldo inmediato confidencial ante crisis emocionales severas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el último mes de R3, un compañero bromea diciendo que 'ojalá no despertara mañana para no regresar al hospital', ha dejado de comer con el grupo y se ve visiblemente exhausto. ¿Cuál es tu acción inmediata como colega y jefe de residentes?",
                            "respuesta": "Abres un espacio privado y sin prisa, expresas preocupación genuina, preguntas directamente por ideación suicida y plan sin juzgar ni minimizar, aseguras acompañamiento cercano y gestionas derivación confidencial inmediata a salud mental (o urgencias si hay riesgo inminente), cubriendo discretamente su guardia sin exponer su diagnóstico al servicio.",
                        },
                    },
                    {
                        "titulo": "Nueve estrategias organizacionales (Shanafelt) y cultura laboral saludable",
                        "rotulos": [
                            "Medir y liderar",
                            "Eficiencia de procesos",
                            "Comunidad y propósito",
                            "Infraestructura continua",
                        ],
                        "puntos": [
                            "En su artículo seminal de Mayo Clinic Proceedings (2017), Shanafelt y Noseworthy enfatizan que las iniciativas de bienestar centradas exclusivamente en yoga o mindfulness individual resultan insuficientes e incluso irritantes si ignoran la sobrecarga estructural. Proponen nueve estrategias organizacionales encabezadas por reconocer y medir sistemáticamente el problema mediante encuestas anónimas periódicas seguidas de devolución transparente de resultados y planes concretos de mejora.",
                            "El comportamiento de los líderes directos es uno de los predictores más potentes de satisfacción y menor burnout en cualquier equipo clínico. Entrenar a jefes y adscritos en escucha empática, reconocimiento genuino, equidad transparente, desarrollo profesional y comunicación clara produce reducciones medibles de agotamiento emocional. Invertir en el bienestar del propio equipo no resta productividad: reduce ausentismo, errores clínicos y deserción de residentes valiosos.",
                            "Cultivar comunidad en el trabajo —por ejemplo, proteger pausas breves para comer juntos, celebrar logros clínicos y académicos, y compartir historias de pacientes que recuperaron calidad de vida— contrarresta la soledad y reactiva el propósito vocacional. De igual manera, eliminar tareas clericales de bajo valor y promover integración justa entre vida laboral y familiar (permisos por paternidad/maternidad, luto y citas médicas reales) refleja respeto auténtico por la dignidad del médico.",
                            "Finalmente, el bienestar sostenible requiere infraestructura dedicada e indicadores de mejora continua en el tiempo, igual que cualquier programa de calidad asistencial. Integrar bienestar del equipo en las reuniones trimestrales con la Dirección de Enseñanza, auditar cumplimiento de descansos posguardia y proteger el tiempo de aprendizaje genuino transforma la cultura hospitalaria de 'sobrevivir a la residencia' a 'florecer ejerciendo medicina de excelencia'.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación práctica y nivel de intervención ante desgaste profesional",
                    "columnas": ["Entidad", "Rasgo cardinal", "Intervención prioritaria"],
                    "filas": [
                        ["Burnout (QD85)", "Agotamiento + cinismo + baja eficacia laboral", "Rediseño de carga, autonomía, EHR y soporte de liderazgo"],
                        ["Fatiga por compasión", "Desgaste empático por exposición continua al dolor", "Debriefing, pausas compasivas y límites saludables"],
                        ["Daño moral", "Barreras externas impiden brindar el cuidado correcto", "Abogacía sistémica, transparencia y soporte de pares"],
                        ["Trauma secundario", "Recuerdos intrusivos/hiperalerta tras evento grave", "Atención al segundo afectado y psicoterapia focalizada"],
                        ["Depresión / riesgo suicida", "Anhedonia global, desesperanza o ideación autolítica", "Pregunta directa, compañía, derivación psiquiátrica urgente"],
                    ],
                },
                "banderas_rojas": [
                    "Recomendar talleres individuales de resiliencia mientras se ignoran censos crónicamente saturados e incumplimiento de descansos posguardia.",
                    "Minimizar bromas repetidas sobre 'no querer despertar' o expresiones de desesperanza atribuyéndolas a humor negro de residencia.",
                    "Conducir un vehículo tras guardia nocturna prolongada con privación aguda de sueño severa.",
                    "Ocultar o estigmatizar a un compañero que solicita apoyo psicológico o tratamiento psiquiátrico.",
                    "Sostener interrupciones constantes durante la preparación y prescripción electrónica de fármacos de alto riesgo.",
                ],
                "perlas": [
                    "El burnout no es una falla moral de médicos débiles: es una señal ocupacional predecible de un sistema que excede la capacidad humana sostenible.",
                    "Preguntar con calma y respeto por ideación suicida no siembra la idea: suele ofrecer alivio y abrir el primer puente hacia ayuda real.",
                    "Proteger treinta minutos diarios libres de interrupciones durante órdenes críticas salva más concentración y pacientes que cualquier charla motivacional.",
                    "El descanso real exige desconexión psicológica: silenciar chats no urgentes fuera de guardia es higiene cognitiva, no desinterés.",
                    "La calidad del liderazgo directo influye en el desgaste del equipo tanto como la carga total de horas trabajadas.",
                    "Nunca serás un buen cuidador de pacientes complejos si abandonas sistemáticamente tu propia salud física y mental.",
                ],
            },
            "guion": {
                "entrada": "Cuidar de quienes cuidan es una competencia directiva central de Medicina Interna R4. Hoy diferenciaremos burnout, fatiga por compasión y depresión, revisaremos ergonomía cognitiva, prevención del suicidio médico y cultura laboral saludable.",
                "puentes": [
                    "Comencemos por la triada de Maslach, el reconocimiento del burnout en la CIE-11 y su impacto directo en seguridad clínica.",
                    "Distingamos ahora el burnout ocupacional de la fatiga por compasión, el trauma secundario y el daño moral.",
                    "Apliquemos principios de ergonomía cognitiva para domar las interrupciones constantes y la sobrecarga del expediente electrónico.",
                    "Revisemos hábitos fisiológicos realistas de autocuidado y límites saludables que sí caben en una residencia exigente.",
                    "Abordemos sin tabúes la salud mental del médico, las señales de alarma y las rutas confidenciales de apoyo en crisis.",
                    "Cerremos con las nueve estrategias organizacionales de Shanafelt para construir una cultura laboral verdaderamente sostenible.",
                ],
                "cierre": "La excelencia clínica sostenible no nace del sacrificio ciego ni de ignorar el cansancio: nace de equipos protegidos, procesos inteligentes y comunidades que cuidan con rigor a su propia gente.",
            },
            "tarjetas": [
                card("¿Qué tres dimensiones conforman la triada clásica del burnout descrita por Maslach?", "Agotamiento emocional, despersonalización o cinismo hacia pacientes/colegas y sensación disminuida de realización o eficacia profesional."),
                card("¿Cómo clasifica la CIE-11 de la OMS al síndrome de burnout (código QD85)?", "Como fenómeno estrictamente ocupacional derivado de estrés laboral crónico no gestionado con éxito, no como enfermedad psiquiátrica individual aislada."),
                card("¿Qué rasgo clínico ayuda a diferenciar el burnout ocupacional de un trastorno depresivo mayor?", "El burnout se vincula inicialmente al trabajo y mejora parcialmente con descansos reales; la depresión genera anhedonia global, desesperanza y síntomas transversales."),
                card("¿En qué se diferencia la fatiga por compasión del burnout clásico?", "La fatiga por compasión surge del desgaste empático por exposición continua al sufrimiento ajeno y trauma vicario; el burnout nace sobre todo de sobrecarga y burocracia."),
                card("¿Qué define al 'daño moral' (moral injury) en el ejercicio médico hospitalario?", "El malestar psicológico profundo que ocurre cuando barreras sistémicas (falta de insumos, camas o procesos) impiden brindar el cuidado que el médico sabe correcto."),
                card("¿Por qué el modelo de ergonomía cognitiva busca reducir la 'carga extrínseca'?", "Para liberar memoria de trabajo limitada (evitando ruido, plantillas infladas y búsquedas caóticas) y dedicar atención plena al razonamiento clínico crítico."),
                card("¿Qué riesgo inmediato generan las interrupciones frecuentes durante la prescripción electrónica?", "Fragmentan la atención, elevan el tiempo de reorientación mental y multiplican errores de dosificación u omisión de fármacos de alto riesgo."),
                card("¿Qué significa 'desconexión psicológica' fuera del horario de guardia?", "Desprenderse mentalmente de asuntos no urgentes del hospital (p. ej., silenciar chats laborales no operativos) para permitir recuperación neurocognitiva real."),
                card("¿Qué efecto demostrado tiene preguntar directamente y con empatía sobre ideación suicida a un compañero en riesgo?", "No induce el pensamiento autolítico; reduce la sensación de aislamiento, valida el sufrimiento y facilita la canalización oportuna a ayuda profesional."),
                card("¿Cuál es la crítica principal de Shanafelt y Noseworthy (2017) a los programas basados solo en mindfulness individual?", "Que resultan insuficientes e incluso contraproducentes si la institución no corrige sobrecarga, burocracia electrónica, falta de autonomía y liderazgo deficiente."),
                card("¿Qué tres estrategias organizacionales abren la lista de Shanafelt para promover bienestar médico?", "Reconocer y medir sistemáticamente el problema, aprovechar el poder del liderazgo directo e implementar intervenciones dirigidas de eficiencia operativa."),
                card("¿Qué número gratuito confidencial brinda apoyo en crisis emocionales las 24 horas en México?", "La Línea de la Vida: 800 911 2000 (además de servicios institucionales confidenciales y urgencias psiquiátricas ante riesgo inminente)."),
            ],
            "preguntas": [
                preg(
                    "Un residente R4 refiere agotamiento severo, actitud cínica ante los ingresos y sensación de ineficacia únicamente en el hospital, mientras que fuera de vacaciones recupera energía e interés por sus proyectos personales. ¿Qué cuadro es más compatible?",
                    [
                        "Trastorno bipolar tipo I en fase maníaca",
                        "Síndrome de burnout ocupacional (CIE-11 QD85), vigilando evolución para descartar progresión a depresión",
                        "Esquizofrenia paranoide de inicio tardío",
                        "Déficit exclusivo de vitamina D sin relación con el trabajo",
                    ],
                    1,
                    "La vinculación laboral y la mejoría parcial al alejarse de la fuente ocupacional caracterizan inicialmente al burnout frente a la depresión mayor global.",
                ),
                preg(
                    "Un hospital público reporta que el 60 % de sus residentes presenta burnout y responde contratando únicamente una plática trimestral obligatoria de yoga después de la guardia. Según Shanafelt y la National Academy of Medicine, ¿qué limitación crítica tiene esta medida?",
                    [
                        "El yoga está contraindicado en médicos menores de 40 años",
                        "Individualiza un problema mayoritariamente sistémico y omite corregir carga laboral, burocracia electrónica, autonomía y liderazgo",
                        "Aumenta la adherencia al expediente electrónico fuera de horario",
                        "Solo es efectiva si se imparte sin descansos posguardia",
                    ],
                    1,
                    "El bienestar sostenible requiere intervenciones organizacionales prioritarias; ofrecer solo resiliencia individual ante sobrecarga crónica genera cinismo.",
                ),
                preg(
                    "Durante una rotación de pacientes oncológicos y cuidados paliativos, una R2 que trabaja en un ambiente organizado empieza a tener pesadillas con las muertes recientes, hipervigilancia y embotamiento afectivo. ¿Qué concepto describe mejor su cuadro?",
                    [
                        "Daño moral por falta exclusiva de camas",
                        "Fatiga por compasión y estrés traumático secundario por exposición repetida al sufrimiento grave",
                        "Bajo rendimiento cognitivo congénito",
                        "Efecto placebo inverso del descanso posguardia",
                    ],
                    1,
                    "Los recuerdos intrusivos, hiperalerta y desgaste afectivo tras exposición continua a muertes y dolor intenso definen trauma secundario y fatiga por compasión.",
                ),
                preg(
                    "¿Cuál de las siguientes medidas representa una intervención concreta de ergonomía cognitiva en hospitalización?",
                    [
                        "Añadir tres contraseñas más antes de consultar cada biometría hemática",
                        "Obligar a copiar y pegar toda la historia clínica original dentro de cada nota de evolución diaria",
                        "Establecer una franja protegida de prescripción sin interrupciones y simplificar plantillas SOAP eliminando duplicación innecesaria",
                        "Atender llamadas telefónicas no urgentes simultáneamente mientras se indican dosis de insulina",
                    ],
                    2,
                    "Eliminar interrupciones en tareas críticas y simplificar el registro reduce carga cognitiva extrínseca y errores clínicos.",
                ),
                preg(
                    "Un compañero confiesa en confianza que lleva dos semanas sin dormir bien, siente que 'todo sería mejor si desapareciera' y no ve salida. ¿Cuál es la conducta correcta e inmediata?",
                    [
                        "Decirle que 'no sea dramático y le eche ganas' porque solo faltan tres meses para graduarse",
                        "No hacer preguntas sobre suicidio para evitar 'darle la idea' y dejarlo solo en el cuarto de médicos",
                        "Preguntar directamente y con empatía sobre ideación/plan suicida, permanecer acompañado si hay riesgo inminente y activar ayuda psiquiátrica confidencial urgente",
                        "Comentar el caso en el grupo general de WhatsApp para pedir opiniones",
                    ],
                    2,
                    "La indagación directa empática y el enlace inmediato a atención confidencial salvan vidas; el silencio y la minimización aumentan el riesgo.",
                ),
                preg(
                    "Un internista sabe que su paciente séptico requiere cultivo y antibiótico inmediato, pero el hospital carece de insumos básicos y camas por tercer día consecutivo, generándole profunda angustia ética. ¿Qué término describe mejor ese malestar?",
                    [
                        "Daño moral (moral injury) por restricciones sistémicas que impiden actuar según los propios valores clínicos",
                        "Despersonalización voluntaria sin relación con el entorno",
                        "Cierre prematuro cognitivo",
                        "Efecto Hawthorne",
                    ],
                    0,
                    "El daño moral emerge cuando barreras externas impiden reiteradamente brindar la atención correcta que el médico conoce y desea ofrecer.",
                ),
                preg(
                    "De acuerdo con la evidencia sobre privación de sueño en médicos residentes, ¿cuál afirmación es verdadera?",
                    [
                        "Después de 20 guardias consecutivas el cerebro se adapta por completo y elimina el déficit atencional",
                        "La privación crónica de sueño deteriora el juicio clínico y el tiempo de reacción de manera comparable a intoxicación alcohólica leve, elevando accidentes viales posguardia",
                        "Tomar bebidas energéticas en exceso sustituye íntegramente el sueño de ondas lentas",
                        "El sueño menor a 4 horas mejora la empatía durante las juntas familiares",
                    ],
                    1,
                    "La neurofisiología confirma que no existe adaptación inocua a la privación severa de sueño; afecta seguridad clínica y vial.",
                ),
                preg(
                    "¿Cuál práctica de un jefe de residentes demuestra liderazgo promotor de bienestar según el modelo organizacional de Shanafelt?",
                    [
                        "Publicar que no se permiten permisos por consultas médicas personales hasta terminar el año",
                        "Aplicar encuestas anónimas periódicas de clima/burnout, devolver resultados con transparencia y co-diseñar mejoras concretas de eficiencia con el equipo",
                        "Revisar en voz alta frente al grupo las notas médicas de quienes tardan más en egresar",
                        "Mandar casos clínicos para estudio todas las noches a medianoche en el grupo general",
                    ],
                    1,
                    "Medir periódicamente, rendir cuentas con transparencia y mejorar procesos reales fortalece confianza y reduce el burnout del equipo.",
                ),
            ],
            "caso": {
                "titulo": "Bienestar R4: detectando desgaste oculto y rediseñando el piso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "En octubre, dos R2 de un mismo piso cometen errores de transcripción menores y una de ellas te comenta llorando que no ha dormido bien en semanas, siente vacío emocional y dice: 'si no sirvo para esto mejor ya no debería despertar'. ¿Cuál es tu prioridad absoluta?",
                        "opciones": [
                            {"t": "Le sugieres una aplicación de meditación y le dices que regrese al pase de visita", "ok": False, "ir": "n1", "fb": "Insuficiente y riesgoso ante una expresión de desesperanza con posible ideación autolítica."},
                            {"t": "La acompañas a un espacio privado, preguntas con empatía y de forma directa sobre pensamientos de hacerse daño y coordinas atención psiquiátrica confidencial inmediata cubriendo su turno con discreción", "ok": True, "ir": "n2", "fb": "Respuesta impecable: seguridad vital inmediata, confidencialidad, cero estigma y respaldo real."},
                            {"t": "Le levantas un acta administrativa por los errores de transcripción para que se enfoque mejor", "ok": False, "ir": "n1", "fb": "Punitivo y peligroso; agrava una crisis potencial de salud mental."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras asegurar que tu compañera se encuentra acompañada y recibiendo atención confidencial, analizas el piso donde ocurrieron ambos errores: censos al 125 %, interrupciones cada 3 minutos y notas con 4 páginas de texto automático. ¿Qué medidas organizacionales propones?",
                        "opciones": [
                            {"t": "Implantar franja protegida de prescripción sin interrupciones, depurar plantillas SOAP redundantes y gestionar redistribución objetiva de censo con jefatura", "ok": True, "ir": "n3", "fb": "Excelente enfoque sistémico de ergonomía cognitiva y prevención de burnout."},
                            {"t": "Prohibir que los residentes comenten su cansancio para evitar contagiar pesimismo", "ok": False, "ir": "n2", "fb": "Silenciar síntomas destruye seguridad psicológica y favorece crisis más graves."},
                            {"t": "Organizar únicamente un desayuno motivacional el viernes sin cambiar ningún proceso del piso", "ok": False, "ir": "n2", "fb": "Los gestos sociales no reemplazan la corrección de sobrecarga e ineficiencia estructural."},
                        ],
                    },
                    "n3": {
                        "texto": "Dos meses después, el clima ha mejorado y deseas sostener esta cultura saludable antes de entregar la jefatura. ¿Qué mecanismo institucional implementas?",
                        "opciones": [
                            {"t": "Eliminar las mediciones de bienestar porque el problema ya pasó", "ok": False, "ir": "n3", "fb": "Sin seguimiento periódico las ganancias se erosionan con la siguiente generación."},
                            {"t": "Establecer encuesta anónima semestral de desgaste/clima vinculada a revisión trimestral con Enseñanza y directorio visible de canales confidenciales de salud mental", "ok": True, "ir": "fin", "fb": "Infraestructura sostenible alineada con las estrategias de Shanafelt y la NAM."},
                            {"t": "Mantener los canales de ayuda en secreto para que solo los pida quien llegue a urgencias", "ok": False, "ir": "n3", "fb": "Las rutas confidenciales deben ser visibles, accesibles y normalizadas desde el primer día de R1."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Situación abordada con humanidad y visión sistémica. Salvaguardaste la vida de una colega, optimizaste la ergonomía del servicio e institucionalizaste una cultura de bienestar duradera.",
                    },
                },
            },
            "guias": [
                {"nombre": "National Academy of Medicine — Taking Action Against Clinician Burnout: A Systems Approach", "anio": 2019, "url": "https://nap.nationalacademies.org/catalog/25521/taking-action-against-clinician-burnout-a-systems-approach-to-professional"},
                {"nombre": "NAM — Action Collaborative on Clinician Well-Being and Resilience", "anio": 2024, "url": "https://nam.edu/initiatives/clinician-resilience-and-well-being/"},
                {"nombre": "PubMed — Executive Leadership and Physician Well-being: Nine Organizational Strategies (Shanafelt TD, Noseworthy JH)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27871627/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b7-certificacion-cmmi-dpc",
            "numero": 5,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Certificación y desarrollo profesional continuo",
            "subtitulo": "Preparación estratégica para el Consejo Mexicano de Medicina Interna (CMMI), marco CONACEM, rutas de subespecialidad y educación médica continua",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Marco CONACEM/CMMI, estrategia cognitiva de examen, elección de subespecialidad y portafolio de educación médica continua",
            "preguntaInicial": "A nueve meses de concluir el R4 debes aprobar el examen de certificación del CMMI, decidir si postulas a una subespecialidad clínica o ejerces Medicina Interna integral y diseñar tu plan de educación médica continua: ¿cómo integras un calendario de estudio basado en ciencia cognitiva, cumples los requisitos normativos vigentes en México y construyes una trayectoria profesional coherente?",
            "resumen": {
                "intro": "El cierre de la residencia no representa el final del aprendizaje estructurado, sino la transición hacia la autonomía regulada y el aprendizaje autodirigido de por vida. En México, la certificación ante el Consejo Mexicano de Medicina Interna (CMMI), bajo supervisión del CONACEM, acredita públicamente la competencia clínica del especialista y constituye un requisito jurídico indispensable para el ejercicio hospitalario y privado. En esta lección final dominarás el marco normativo de certificación y vigencia, la preparación óptima del examen, el análisis estratégico de subespecialidades y la arquitectura de tu desarrollo profesional continuo.",
                "secciones": [
                    {
                        "titulo": "Marco legal de certificación en México: LGS, CONACEM y CMMI",
                        "rotulos": [
                            "Artículo 81 LGS",
                            "Rol de CONACEM",
                            "CMMI y primera vez",
                            "Vigencia quinquenal",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-certificacion-cmmi",
                            "Mapa estratégico de certificación CMMI, vigencia quinquenal, rutas de subespecialidad y DPC.",
                        ),
                        "puntos": [
                            "En México, el artículo 81 de la Ley General de Salud establece que para la realización de cualquier procedimiento médico-quirúrgico de especialidad se requiere contar con cédula de especialista y certificado vigente emitido por un consejo con declaratoria de idoneidad. Esto convierte a la certificación no en un diploma honorífico opcional, sino en una obligación legal y un compromiso de rendición de cuentas directa ante los pacientes y las instituciones de salud.",
                            "El Comité Normativo Nacional de Consejos de Especialidades Médicas (CONACEM) actúa como organismo auxiliar de la Administración Pública Federal encargado de supervisar, coordinar y emitir la declaratoria de idoneidad a los consejos de especialidad reconocidos. En su portal oficial público cualquier ciudadano o institución empleadora puede verificar en segundos el registro vigente del médico especialista, fortaleciendo la transparencia y combatiendo el intrusismo profesional.",
                            "El Consejo Mexicano de Medicina Interna, A.C. (CMMI) evalúa conocimientos clínicos, razonamiento diagnóstico, terapéutica basada en evidencia, ética y normativa en quienes concluyen una residencia avalada por institución universitaria reconocida. Antes de cada convocatoria anual es imprescindible revisar en el sitio oficial cmmi.org.mx los requisitos documentales exactos —constancia de estudios, carta de sede, cédula profesional de médico general, fotografía y pago oportuno— para evitar retrasos administrativos que bloqueen tu sustentación.",
                            "La certificación del CMMI tiene vigencia de cinco años. Al acercarse su vencimiento, el especialista debe tramitar la vigencia de certificación (recertificación) mediante dos vías principales previstas por el Consejo: acumulación comprobable del puntaje curricular mínimo exigido en educación médica continua, docencia, publicaciones y práctica profesional, o presentación y aprobación de un examen de renovación. Planificar la recolección de constancias desde el primer año posresidencia evita prisas innecesarias al cuarto año.",
                        ],
                    },
                    {
                        "titulo": "Estrategia basada en evidencia cognitiva para aprobar el CMMI",
                        "rotulos": [
                            "Práctica de recuperación",
                            "Repetición espaciada",
                            "Estudio intercalado",
                            "Análisis de errores",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-geriatria-investigacion",
                            "Integración de lectura crítica, evidencia clínica y razonamiento epidemiológico en la preparación de alto nivel.",
                        ),
                        "puntos": [
                            "La ciencia cognitiva demuestra de forma consistente que releer capítulos enteros, subrayar con marcatextos o ver videoclases pasivas genera una 'ilusión de competencia' con muy baja retención bajo estrés de examen. En contraste, las tres estrategias de mayor rendimiento documentado son la práctica de recuperación activa (autoevaluación frecuente con viñetas clínicas), la repetición espaciada en intervalos crecientes y el estudio intercalado alternando distintos bloques de especialidades.",
                            "Para un examen comprensivo como el CMMI conviene iniciar entre seis y nueve meses antes con un diagnóstico basal que identifique tus áreas de menor desempeño real (por ejemplo, Reumatología, Hematología o Nefrología frente a tus zonas de confort). Distribuir el tiempo proporcionalmente al peso temático y a tu brecha personal evita el sesgo placentero de volver a estudiar exclusivamente Cardiología o Infectología porque ya las dominas con facilidad.",
                            "La resolución deliberada de bancos de casos tipo viñeta resulta mucho más productiva cuando analizas en profundidad por qué fallaste cada reactivo y por qué las otras tres opciones son incorrectas. Registrar en una bitácora de errores concisa (o tarjetas digitales tipo flashcards) la regla fisiopatológica o el punto de corte terapéutico que indujo la confusión —y no simplemente memorizar la letra correcta— transforma cada fallo en aprendizaje transferible.",
                            "En las últimas cuatro semanas previas al examen conviene ejecutar al menos dos o tres simulacros cronometrados en condiciones reales para entrenar resistencia cognitiva, manejo del reloj por bloque y lectura cuidadosa de calificadores como 'excepto', 'más probable' o 'primer paso'. Respetar el sueño de 7 a 8 horas en la semana previa consolida la memoria declarativa mucho más que el desvelo frenético memorizando guías raras de última hora.",
                        ],
                        "ejercicio": {
                            "pregunta": "Faltan 12 semanas para el CMMI. Un compañero estudia 4 horas diarias subrayando Harrison desde la página 1, mientras otra dedica 2.5 horas a bloques mixtos de preguntas tipo viñeta, flashcards espaciadas de sus errores y simulacros semanales. ¿Qué método predice mayor desempeño y por qué?",
                            "respuesta": "El segundo método: la recuperación activa, el espaciado y el intercalado fortalecen vías de recuperación bajo formato de decisión clínica, mientras subrayar pasivamente genera ilusión de familiaridad con pobre retención en el examen.",
                        },
                    },
                    {
                        "titulo": "Evaluación estratégica de rutas: Medicina Interna integral vs subespecialidad",
                        "rotulos": [
                            "Claridad de propósito",
                            "Mapa de subespecialidades",
                            "Balance vida-mercado",
                            "Perfil competitivo",
                        ],
                        "puntos": [
                            "Durante el R4 surge frecuentemente una presión social implícita que presenta la subespecialidad como el único paso lógico de prestigio. Sin embargo, el internista general de alta complejidad —hospitalista, clínico ambulatorio, líder de medicina perioperatoria, catedrático o coordinador de comités— sigue siendo uno de los perfiles más versátiles, demandados y resolutivos del sistema de salud mexicano. La decisión correcta nace de autoconocimiento honesto, no de inercia generacional.",
                            "Si consideras una subespecialidad clínica derivada o de rama (Cardiología, Nefrología, Gastroenterología, Endocrinología, Infectología, Reumatología, Hematología, Oncología, Terapia Intensiva, Neumología, Geriatría, Alergia o Cuidados Paliativos), evalúa cuatro dimensiones: afinidad real con los problemas diarios de esa consulta o guardia, proporción deseada de procedimientos frente a razonamiento diagnóstico, tolerancia al estrés agudo/nocturno y oportunidades reales de inserción laboral en la ciudad donde deseas vivir.",
                            "Antes de comprometer dos o tres años adicionales de formación, realiza inmersiones breves honestas: conversa tanto con residentes actuales como con subespecialistas que tengan entre cinco y diez años ejerciendo para conocer su rutina verdadera, carga de guardias, ingresos realistas y grado de burnout. Evita elegir únicamente por el carisma de un adscrito o por un mes de rotación idealizada sin evaluar la sostenibilidad de esa especialidad a veinte años plazo.",
                            "Construir una postulación competitiva para programas nacionales o fellowships internacionales exige planeación desde R2–R3: mantener desempeño sólido en evaluaciones y Mini-CEX, cultivar un proyecto de investigación o reporte clínico publicable, obtener cartas de recomendación genuinas y personalizadas de mentores que conozcan tu trabajo real, dominar lectura científica en inglés y alinear tu carta de motivos con aportes concretos que sumarás al programa receptor.",
                        ],
                    },
                    {
                        "titulo": "Otras trayectorias de impacto: investigación, gestión, docencia e innovación",
                        "rotulos": [
                            "Carrera académica",
                            "Gestión y calidad",
                            "Medicina hospitalaria",
                            "Integración de nichos",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b7-svg-certificacion-cmmi",
                            "Diversificación de rutas profesionales para el egresado de Medicina Interna más allá del molde único.",
                        ),
                        "puntos": [
                            "El internista contemporáneo posee un privilegio poco común: una base sistémica amplia que le permite diseñar carreras híbridas de alto impacto social e intelectual. Muchos egresados combinan práctica clínica con maestrías en ciencias médicas, epidemiología clínica o salud pública, liderando ensayos clínicos, registros multicéntricos o grupos de medicina basada en evidencia que transforman la práctica nacional desde instituciones universitarias o centros de investigación.",
                            "Otra ruta creciente y altamente demandada es la gestión hospitalaria, la calidad asistencial y la seguridad del paciente. Médicos con formación clínica sólida que complementan su perfil con posgrados en administración de sistemas de salud, bioética o informática médica desempeñan roles clave como directores médicos, líderes de optimización del expediente electrónico o coordinadores de control de infecciones y uso racional de antimicrobianos.",
                            "En el ámbito privado y público de México, la consolidación del modelo de medicina hospitalaria (hospitalistas internistas), clínicas multidisciplinarias de riesgo cardiometabólico y programas de atención domiciliaria o telemedicina regulada abre escenarios de ejercicio autónomo con mayor previsibilidad horaria. Construir un portafolio profesional coherente exige revisar tendencias demográficas locales: envejecimiento poblacional, multimorbilidad compleja y alta carga de enfermedades crónicas no transmisibles.",
                            "Ninguna de estas rutas excluye las otras ni exige decidirse para siempre a los treinta años. Lo esencial al graduarte es identificar el problema clínico o sistémico que más te entusiasma resolver durante los próximos cinco años, rodearte de mentores de distintas generaciones y conservar intacta la competencia clínica fundamental —tu criterio diagnóstico y trato humano— como ancla de credibilidad en cualquier liderazgo futuro.",
                        ],
                    },
                    {
                        "titulo": "Educación médica continua (EMC) y desarrollo profesional continuo (DPC)",
                        "rotulos": [
                            "De EMC pasiva a DPC",
                            "Portafolio curricular",
                            "Colegios y sociedades",
                            "Lectura crítica selectiva",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "El razonamiento bayesiano y la autoevaluación de brechas guían un desarrollo profesional continuo pertinente.",
                        ),
                        "puntos": [
                            "La educación médica continua (EMC) tradicional suele asociarse a asistir pasivamente a congresos para sumar constancias con puntaje. El desarrollo profesional continuo (DPC) amplía ese concepto hacia un ciclo intencional y autodirigido: identificar brechas concretas nacidas de tus propios casos difíciles, elegir actividades educativas capaces de cerrarlas, aplicar el cambio en consulta o piso y auditar posteriormente el resultado clínico real en tus pacientes.",
                            "Para mantener actualizada tu práctica sin ahogarte en la sobrecarga informativa (miles de artículos publicados semanalmente), diseña una dieta informativa sostenible: suscríbete a dos o tres fuentes de síntesis clínica rigurosa y resúmenes curados de revistas mayores (NEJM, Annals, JAMA, Lancet), lee críticamente guías clave de sociedades internacionales cuando aparezcan cambios de estándar y usa sesiones de lectura crítica mensuales con colegas para contrastar aplicabilidad local.",
                            "Participar activamente en sociedades académicas como el Colegio de Medicina Interna de México (CMIM), su revista científica, capítulos estatales y grupos de trabajo interdisciplinarios ofrece triple beneficio: créditos avalados para la vigencia quinquenal ante el CMMI, actualización continua mediante pares expertos y una red de mentoría y referencia clínica que protege contra el aislamiento intelectual en la práctica privada o rural.",
                            "Gestionar tu archivo profesional de forma ordenada desde el primer día como especialista —una carpeta digital respaldada con copia en la nube que reúna títulos, cédulas, certificado CMMI, constancias de ponencias, publicaciones, cursos con aval y actas de comités— ahorra semanas de búsqueda frenética al momento de tramitar recertificación, privilegios hospitalarios, convocatorias docentes o evaluaciones académicas universitarias.",
                        ],
                        "ejercicio": {
                            "pregunta": "A un año de certificarte, notas que manejas bien diabetes e hipertensión pero te sientes inseguro actualizando terapias biológicas en enfermedades autoinmunes frecuentes. ¿Cómo diseñas un ciclo de DPC superior a simplemente asistir a un congreso general?",
                            "respuesta": "Defines la brecha puntual (biológicos en LES/AR/vasculitis), seleccionas un curso monográfico con casos clínicos y lectura de guías ACR/EULAR vigentes, implementas una lista de tamizaje previo (TB latente, VHB, vacunas) en tus pacientes reales y auditas tu adherencia tras seis meses documentando el aprendizaje en tu portafolio CMMI.",
                        },
                    },
                    {
                        "titulo": "Transición a la práctica autónoma, ética profesional e identidad del internista",
                        "rotulos": [
                            "Primer año posresidencia",
                            "Contratos y legalidad",
                            "Red de consulta segura",
                            "Identidad y propósito",
                        ],
                        "puntos": [
                            "El primer año como especialista adscrito o médico independiente es una transición emocionalmente intensa: desaparece la red invisible de respaldo del pase de visita matutino y cada firma en el expediente asume plena responsabilidad clínica y jurídica. Es normal experimentar episodios temporales de síndrome del impostor; combatirlo exige distinguir entre ignorancia peligrosa y prudencia clínica madura que consulta guías y colegas oportunamente ante escenarios complejos.",
                            "Antes de firmar tu primer contrato hospitalario o integrarte a un consultorio, revisa aspectos legales y operativos indispensables: seguro de responsabilidad profesional con cobertura adecuada y defensa jurídica, alta fiscal, aviso de funcionamiento o cumplimiento NOM-004/expediente electrónico si ejerces de forma independiente, claridad en horarios, guardias, vacaciones, pago por productividad y cláusulas explícitas de seguridad laboral.",
                            "Una de las inversiones más valiosas al egresar es mantener activa una 'red de consulta segura' compuesta por dos o tres compañeros internistas y subespecialistas de confianza con quienes puedas comentar con confidencialidad (sin datos identificatorios del paciente) un caso incierto o difícil. Nadie ejerce medicina interna moderna de forma completamente solitaria sin aumentar su riesgo de sesgos de cierre prematuro y agotamiento profesional.",
                            "Al completar cuatro años de residencia has integrado conocimiento extenso, destrezas diagnósticas y capacidad de liderazgo bajo presión. Lleva contigo el núcleo irrenunciable de nuestra especialidad: pensar con método bayesiano, tratar personas enteras y no órganos fragmentados, hablar con honestidad empática, cuidar a tu equipo y mantener viva la curiosidad humilde del aprendiz durante cada década de tu carrera.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Hoja de ruta práctica hacia la certificación CMMI y el DPC",
                    "columnas": ["Etapa / Elemento", "Plazo sugerido", "Entregable concreto"],
                    "filas": [
                        ["Revisión de convocatoria CMMI", "6–9 meses antes", "Expediente completo validado en cmmi.org.mx"],
                        ["Estudio cognitivo activo", "6 meses continuos", "Diagnóstico basal + viñetas espaciadas + bitácora de errores"],
                        ["Simulacros cronometrados", "Últimas 4 semanas", "2–3 exámenes completos analizando distractores y ritmo"],
                        ["Ruta posresidencia", "Inicio del R4", "Decisión documentada (MI integral / subespecialidad / gestión)"],
                        ["Portafolio de recertificación", "Ciclo de 5 años", "Carpeta digital anual con constancias avaladas, docencia y artículos"],
                    ],
                },
                "banderas_rojas": [
                    "Ejercer procedimientos o consulta de especialidad en México sin contar con cédula de especialista ni certificación vigente de un consejo idóneo (Art. 81 LGS).",
                    "Dejar la revisión de requisitos documentales de la convocatoria CMMI para la última semana antes del cierre.",
                    "Basar toda la preparación del examen en lectura pasiva y subrayado de tratados extensos sin practicar recuperación activa ni simulacros.",
                    "Elegir una subespecialidad exclusivamente por presión social o por idealizar una rotación breve sin analizar mercado ni estilo de vida a largo plazo.",
                    "Descuidar el registro anual de constancias de EMC durante cuatro años y enfrentar urgencia administrativa al vencer la vigencia quinquenal.",
                ],
                "perlas": [
                    "La certificación CMMI no solo acredita lo que memorizaste en el R4: valida públicamente ante México tu compromiso ético con la competencia clínica.",
                    "Para exámenes integradores largos, una hora resolviendo y analizando viñetas espaciadas rinde más que tres horas releyendo capítulos subrayados.",
                    "El internista general de alta complejidad es un pilar insustituible del sistema de salud; hacer subespecialidad debe ser elección vocacional, nunca obligación automática.",
                    "Un portafolio digital ordenado desde el primer mes posresidencia vuelve indoloro el trámite de vigencia quinquenal ante el CMMI.",
                    "Diseñar tu DPC desde tus casos difíciles reales transforma los créditos administrativos en mejor atención verificable para tus pacientes.",
                    "Pedir una segunda opinión a un colega de confianza no demuestra debilidad: refleja madurez diagnóstica y respeto profundo por el paciente.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al cierre de Medicina Interna R4. En esta última lección trazaremos tu puente hacia la práctica autónoma: certificación legal ante el CMMI y CONACEM, ciencia cognitiva para preparar el examen, elección estratégica de ruta profesional y desarrollo profesional continuo.",
                "puentes": [
                    "Revisemos primero el marco legal mexicano vigente: artículo 81 de la Ley General de Salud, supervisión de CONACEM y proceso ante el CMMI.",
                    "Apliquemos ahora estrategias cognitivas basadas en evidencia —recuperación activa, espaciado e intercalado— para rendir al máximo en el examen.",
                    "Exploremos cómo decidir con lucidez entre Medicina Interna integral y una subespecialidad sin ceder a inercias sociales.",
                    "Veamos otras rutas crecientes de impacto profesional para el internista: investigación, gestión hospitalaria, docencia y medicina hospitalaria.",
                    "Organicemos tu educación médica continua como un ciclo real de desarrollo profesional continuo con portafolio listo para recertificación.",
                    "Cerremos preparando tu transición emocional, legal y colegial hacia tu primer año como médico internista certificado.",
                ],
                "cierre": "Felicidades por completar todo el currículo de Medicina Interna R4. Egresa con rigor científico, liderazgo sereno, compasión firme y compromiso inquebrantable con tu aprendizaje de por vida.",
            },
            "tarjetas": [
                card("¿Qué exige el artículo 81 de la Ley General de Salud en México para ejercer una especialidad médica?", "Contar con cédula de especialidad y certificación vigente emitida por un consejo de especialidad con declaratoria de idoneidad avalado por CONACEM."),
                card("¿Cuál es la función principal del CONACEM en México?", "Supervisar, coordinar y otorgar declaratoria de idoneidad a los consejos de especialidades médicas, además de publicar el directorio oficial verificable de certificados."),
                card("¿Cada cuántos años debe renovarse la vigencia de certificación ante el CMMI y por qué vías?", "Cada 5 años, ya sea mediante puntaje curricular verificable de educación médica continua y actividades académicas, o mediante examen de vigencia."),
                card("¿Por qué releer y subrayar libros extensos resulta ineficaz para preparar un examen como el CMMI?", "Genera 'ilusión de competencia' (familiaridad visual superficial) con baja recuperación real bajo presión temporal en escenarios de decisión clínica."),
                card("¿Qué tres estrategias cognitivas ofrecen mayor retención para aprobar exámenes de certificación médica?", "Práctica de recuperación activa (preguntas tipo viñeta), repetición espaciada en intervalos crecientes y estudio intercalado alternando distintos temas."),
                card("¿Qué propósito cumple llevar una 'bitácora de errores' al resolver bancos de preguntas?", "Identificar la regla fisiopatológica, punto de corte o sesgo que indujo cada fallo, evitando memorizar únicamente letras correctas sin comprensión."),
                card("¿Qué diferencia al desarrollo profesional continuo (DPC) de la educación médica continua (EMC) tradicional?", "La EMC suele enfocarse en sumar créditos pasivos; el DPC parte de brechas clínicas reales, busca cerrarlas y audita impacto en la práctica."),
                card("¿Qué cuatro ejes ayudan a decidir entre Medicina Interna integral y una subespecialidad clínica?", "Afinidad con la rutina diaria, balance entre procedimientos y razonamiento diagnóstico, tolerancia a guardias/estrés y viabilidad laboral en tu localidad."),
                card("¿Por qué conviene mantener una carpeta digital ordenada desde el primer año posresidencia?", "Facilita acreditar sin estrés la vigencia quinquenal ante el CMMI, privilegios hospitalarios, convocatorias docentes y trámites institucionales."),
                card("¿Qué valor estratégico ofrece afiliarse al Colegio de Medicina Interna de México (CMIM)?", "Acceso a actualización académica avalada para recertificación, publicación científica, capítulos estatales y red de mentoría y referencia profesional."),
                card("¿Qué aspectos legales y operativos básicos conviene revisar antes de firmar el primer contrato como especialista?", "Seguro de responsabilidad profesional con defensa jurídica, situación fiscal, cumplimiento normativo (NOM-004), horarios/guardias, descansos y cláusulas de pago."),
                card("¿Cómo se afronta de forma saludable el síndrome del impostor durante el primer año como adscrito?", "Normalizándolo como transición esperada, manteniendo estudio dirigido y apoyándose en una red confidencial de colegas para contrastar casos complejos."),
            ],
            "preguntas": [
                preg(
                    "Un médico termina la residencia de Medicina Interna y planea abrir consulta privada anunciándose como especialista antes de tramitar su certificación. Según el artículo 81 de la Ley General de Salud en México, ¿qué situación jurídica enfrenta?",
                    [
                        "No requiere ningún aval adicional si solo atiende pacientes ambulatorios",
                        "Incumple la exigencia legal de contar con certificación vigente de un consejo con declaratoria de idoneidad (CMMI/CONACEM) además de su cédula de especialidad",
                        "Solo necesita constancia de asistencia a un congreso estatal",
                        "Puede reemplazar permanentemente la certificación con un diplomado en línea de 40 horas",
                    ],
                    1,
                    "El Art. 81 de la LGS exige tanto cédula de especialidad como certificación vigente ante un consejo avalado por CONACEM para ejercer la especialidad.",
                ),
                preg(
                    "¿Cuál es la vía más eficiente para preparar el examen de primera certificación del CMMI en un periodo de 6 meses?",
                    [
                        "Releer íntegramente un tratado de 3,000 páginas subrayando párrafos en orden alfabético",
                        "Ver maratones de conferencias grabadas a doble velocidad durante el último mes",
                        "Realizar diagnóstico basal, estudio intercalado con preguntas tipo viñeta, repetición espaciada de errores y simulacros cronometrados",
                        "Estudiar únicamente los tres temas que ya dominas para aumentar confianza emocional",
                    ],
                    2,
                    "La evidencia cognitiva confirma superioridad clara de recuperación activa, repetición espaciada, intercalado y simulacros realistas.",
                ),
                preg(
                    "¿Cada cuántos años expira la vigencia de certificación otorgada por el Consejo Mexicano de Medicina Interna (CMMI)?",
                    [
                        "Cada 2 años obligatoriamente por examen presencial",
                        "Es vitalicia y nunca requiere actualización ni vigencia",
                        "Cada 5 años, renovable mediante puntaje curricular verificable o examen de vigencia",
                        "Cada 10 años presentando únicamente dos cartas de recomendación",
                    ],
                    2,
                    "La vigencia quinquenal del CMMI protege la actualización continua del especialista mediante puntaje curricular o examen.",
                ),
                preg(
                    "Un R4 está indeciso entre ejercer Medicina Interna hospitalaria o postular a una subespecialidad intervencionista. ¿Qué enfoque de decisión tiene mayor solidez?",
                    [
                        "Elegir la subespecialidad únicamente porque todos sus compañeros de generación aplicarán a ella",
                        "Decidir tras una sola guardia agradable durante su rotación de R2 sin investigar mercado",
                        "Evaluar afinidad con el trabajo diario, estilo de vida a 10–20 años, mercado laboral local y entrevistar tanto a residentes como a especialistas con años de ejercicio",
                        "Lanzar una moneda porque el perfil de ambas carreras es idéntico",
                    ],
                    2,
                    "La decisión de carrera requiere contraste realista entre vocación clínica, estilo de vida sostenible, demanda local y visión longitudinal.",
                ),
                preg(
                    "¿Cuál acción representa un ciclo auténtico de Desarrollo Profesional Continuo (DPC) más allá de la simple acumulación de constancias?",
                    [
                        "Asistir a sesiones no relacionadas con tu práctica solo para registrar firma de entrada",
                        "Detectar una brecha en tus casos recientes, cursar formación focalizada basada en evidencia, aplicar el cambio y auditar mejora en tus pacientes",
                        "Descargar guías clínicas en PDF sin abrirlas nunca",
                        "Publicar opiniones informales en redes sociales sin respaldo bibliográfico",
                    ],
                    1,
                    "El DPC transforma la actualización en un ciclo reflexivo y verificable que impacta directamente en la calidad de atención prestada.",
                ),
                preg(
                    "¿En qué sitio oficial público de México puede cualquier paciente u hospital verificar si un especialista cuenta con certificación vigente?",
                    [
                        "En el registro nacional de escuelas preparatorias",
                        "En el directorio oficial de médicos certificados de CONACEM (conacem.org.mx) y de CMMI (cmmi.org.mx)",
                        "Únicamente mediante solicitud judicial ante el ministerio público",
                        "En redes sociales personales del médico",
                    ],
                    1,
                    "Tanto CONACEM como el CMMI mantienen buscadores públicos oficiales para corroborar vigencia de certificación de manera transparente.",
                ),
                preg(
                    "Durante las cuatro semanas previas al examen del CMMI, ¿qué combinación optimiza el rendimiento cognitivo el día de la evaluación?",
                    [
                        "Desvelarse hasta las 3 a.m. leyendo temas ultrarraros y omitir comidas para estudiar más",
                        "Completar 2–3 simulacros cronometrados analizando distractores y proteger 7–8 horas de sueño la semana final",
                        "Suspender por completo las preguntas de práctica y solo releer resúmenes pasivos",
                        "Triplicar la dosis habitual de cafeína por primera vez el día del examen",
                    ],
                    1,
                    "Los simulacros entrenan ritmo y resistencia cognitiva, mientras el sueño adecuado consolida la memoria y el juicio clínico.",
                ),
                preg(
                    "Al iniciar tu primer año como internista independiente, te sientes inseguro ante un caso atípico de fiebre y citopenias. ¿Qué conducta refleja madurez profesional?",
                    [
                        "Indicar esteroides empíricos sin estudio para no mostrar dudas ante el paciente",
                        "Reconocer la incertidumbre con honestidad, revisar literatura vigente y contrastar el caso de forma confidencial con colegas de tu red segura o subespecialistas",
                        "Evitar leer el expediente hasta que el cuadro se resuelva solo",
                        "Rechazar la atención de todo paciente con más de dos comorbilidades",
                    ],
                    1,
                    "La humildad epistémica y la colaboración colegial oportuna previenen sesgos de cierre prematuro y elevan la seguridad del paciente.",
                ),
            ],
            "caso": {
                "titulo": "Transición R4: plan CMMI, elección de ruta y portafolio DPC",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Faltan 7 meses para terminar el R4. Aún no revisas la convocatoria del CMMI, tus compañeros te presionan para inscribirte a una subespecialidad que nunca te ha convencido y tu método de estudio actual consiste en releer subrayados de tratados extensos. ¿Qué haces primero esta semana?",
                        "opciones": [
                            {"t": "Sigues subrayando más capítulos hasta terminar el tratado y decides la subespecialidad por presión grupal el último día", "ok": False, "ir": "n1", "fb": "Combinas estudio de baja retención con una decisión vital impulsada por inercia ajena."},
                            {"t": "Revisas requisitos oficiales en cmmi.org.mx, aplicas examen diagnóstico para guiar estudio intercalado con viñetas espaciadas y agendas conversación honesta con un mentor sobre tus metas", "ok": True, "ir": "n2", "fb": "Arranque estratégico sobresaliente: certeza administrativa, método cognitivo eficaz y reflexión vocacional guiada."},
                            {"t": "Pospones el trámite del CMMI dos años para 'tener más tranquilidad después de graduarte'", "ok": False, "ir": "n1", "fb": "Riesgo legal y profesional: la certificación vigente es indispensable conforme al Art. 81 de la LGS y suele ser requisito hospitalario inmediato."},
                        ],
                    },
                    "n2": {
                        "texto": "Tu diagnóstico basal revela alto dominio en Cardiología e Infectología, pero brechas claras en Reumatología y Hematología. Tienes 12 horas semanales protegidas. ¿Cómo distribuyes tu estudio?",
                        "opciones": [
                            {"t": "Dedicas 10 horas a repasar Cardiología porque disfrutas sentir que aciertas casi todo", "ok": False, "ir": "n2", "fb": "Sesgo de comodidad que deja intactas las áreas donde más puntos perderás en el examen."},
                            {"t": "Priorizas bloques espaciados de viñetas y bitácora de errores en Reumatología y Hematología, intercalando repasos breves de tus áreas fuertes y simulacros cronometrados mensuales", "ok": True, "ir": "n3", "fb": "Distribución cognitivamente óptima: cierra brechas reales sin descuidar el mantenimiento global."},
                            {"t": "Estudias un solo tema al mes sin volver a tocarlo hasta el día del examen", "ok": False, "ir": "n2", "fb": "La práctica en bloques aislados produce olvido rápido comparado con el estudio espaciado e intercalado."},
                        ],
                    },
                    "n3": {
                        "texto": "Apruebas exitosamente la certificación CMMI y decides comenzar ejerciendo como internista hospitalista de alta complejidad mientras exploras gestión de calidad. ¿Cómo garantizas tu vigencia quinquenal y desarrollo continuo?",
                        "opciones": [
                            {"t": "Guardas tu certificado en un cajón y vuelves a preocuparte en cuatro años y medio", "ok": False, "ir": "n3", "fb": "Acumular puntajes de última hora genera estrés innecesario y pérdida de oportunidades educativas."},
                            {"t": "Organizas un portafolio digital anual de DPC basado en brechas reales, te integras a actividades avaladas (p. ej. CMIM) y verificas que tu registro aparezca vigente en CONACEM", "ok": True, "ir": "fin", "fb": "Cierre ejemplar de R4: carrera sostenible, legalmente sólida y comprometida con la excelencia clínica continua."},
                            {"t": "Asistes únicamente a pláticas promocionales sin aval curricular oficial", "ok": False, "ir": "n3", "fb": "No sustituyen créditos curriculares verificables ni fortalecen tu juicio clínico basado en evidencia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "¡Felicidades! Completaste el bloque 7 y todo el programa de Medicina Interna R4. Saldrás preparado para liderar equipos, formar residentes, comunicar con compasión, proteger tu bienestar y sostener una carrera certificada de excelencia.",
                    },
                },
            },
            "guias": [
                {"nombre": "CMMI — Consejo Mexicano de Medicina Interna, A.C. (Certificación y Vigencia)", "anio": 2025, "url": "https://www.cmmi.org.mx"},
                {"nombre": "CONACEM — Comité Normativo Nacional de Consejos de Especialidades Médicas", "anio": 2025, "url": "https://conacem.org.mx"},
                {"nombre": "CMIM — Colegio de Medicina Interna de México, A.C. (Educación Médica Continua)", "anio": 2025, "url": "https://cmim.org"},
                {"nombre": "PubMed — The mini-CEX: a method for assessing clinical skills (Norcini JJ, Ann Intern Med)", "anio": 2003, "url": "https://pubmed.ncbi.nlm.nih.gov/12639081/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(7, build_lessons(), anio="R4")
