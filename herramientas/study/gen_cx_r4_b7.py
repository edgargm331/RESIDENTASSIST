"""Generador de Cirugía General R4 Bloque 7: Liderazgo del Jefe de Residentes, Docencia y Certificación.
Produce apps/study/galeria/cx-r4-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r4-b7-svg-jefe-residentes",
        "Liderazgo operativo del Jefe de Residentes",
        "Rol dual · Guardias y NOM-001-SSA-2023 · SBAR/I-PASS · Mediación · Crisis y cultura justa",
        [
            (
                "ROL DUAL",
                "Puente operativo entre residentes y jefatura",
                "Traduce prioridades asistenciales en metas viables y representa inquietudes formativas con datos objetivos, confidencialidad y respeto.",
            ),
            (
                "EQUIDAD OPERATIVA",
                "Guardias, rotaciones y curva quirúrgica",
                "Aplica reglas públicas y auditables: máximo 2 guardias/semana, intervalo >=3 días, <=80 h promedio y sin guardias punitivas impuestas por pares.",
            ),
            (
                "PASE ESTRUCTURADO",
                "Comunicación segura mediante SBAR e I-PASS",
                "Estandariza gravedad, resumen clínico, lista de pendientes, contingencias y síntesis verificada para cerrar brechas de información.",
            ),
            (
                "CRISIS Y ÉTICA",
                "Mediación, alta demanda y ejemplaridad",
                "Coordina roles en contingencias, media conflictos con comunicación no violenta y erradica acoso, favoritismos o jerarquías abusivas.",
            ),
        ],
        nota="La autoridad del jefe de residentes se sostiene en transparencia, equidad técnica y ejemplo diario.",
    )
    write_clinical_svg(
        "cx-r4-b7-svg-docencia-bid-osats",
        "Docencia quirúrgica estructurada en quirófano",
        "Modelo BID · Escala OSATS (cotejo + 7 dominios) · Escala Zwisch · Tutoría y remediación",
        [
            (
                "MODELO BID",
                "Briefing, enseñanza intraoperatoria y debriefing",
                "Acordar 1–2 objetivos concretos antes del lavado, guiar con foco durante el caso y cerrar con reflexión y retroalimentación específica.",
            ),
            (
                "ESCALA OSATS",
                "Lista de cotejo y escala global de 7 dominios",
                "Evalúa respeto al tejido, tiempo y movimiento, instrumental, manejo, flujo, ayudantes y conocimiento del procedimiento (escala 1–5).",
            ),
            (
                "ESCALA ZWISCH",
                "Progresión graduada de autonomía segura",
                "Cuatro niveles: mostrar y contar, ayuda activa, ayuda pasiva y solo supervisión; el residente avanza según desempeño, nunca solo por año.",
            ),
            (
                "REMEDIACIÓN",
                "Detección temprana y plan estructurado",
                "Documentar brechas conductuales, cognitivas o técnicas con metas medibles, mentoría, simulación y reevaluación sin estigmatización.",
            ),
        ],
        nota="Enseñar en quirófano exige equilibrar autonomía progresiva y seguridad absoluta del paciente.",
    )
    write_clinical_svg(
        "cx-r4-b7-svg-sesiones-morbimortalidad",
        "Sesiones clínico-patológicas y de morbimortalidad",
        "Enfoque sistémico · Clavien-Dindo >=III · Ishikawa y Reason · CPC · Cierre del ciclo",
        [
            (
                "PROPÓSITO",
                "Aprendizaje sistémico frente a culpa individual",
                "Reemplaza la cultura de vergüenza y castigo por análisis constructivo de barreras, sesgos cognitivos y fallas latentes de proceso.",
            ),
            (
                "SELECCIÓN",
                "Criterios objetivos y casos de alto valor",
                "Prioriza complicaciones Clavien-Dindo >=III, mortalidad, reoperaciones, eventos centinela, cuasi-fallas y casos con valor educativo.",
            ),
            (
                "PRESENTACIÓN",
                "Cronología limpia, ACR y evidencia actual",
                "Reconstruye hechos sin juicio, aplica diagrama de Ishikawa y modelo del queso suizo de Reason, contrasta guías y evita sesgo retrospectivo.",
            ),
            (
                "CIERRE DE CICLO",
                "Acciones SMART y auditoría de seguimiento",
                "Asigna responsables, plazos e indicadores concretos; en sesiones CPC entrena razonamiento diferencial previo a revelar la histología.",
            ),
        ],
        nota="Una sesión de morbimortalidad sin plan verificable ni seguimiento se convierte en relato estéril.",
    )
    write_clinical_svg(
        "cx-r4-b7-svg-ergonomia-longevidad",
        "Bienestar, ergonomía y longevidad profesional",
        "Lesiones musculoesqueléticas · Geometría de quirófano · Micropausas · Prevención de burnout",
        [
            (
                "CARGA LABORAL",
                "Epidemiología musculoesquelética en cirugía",
                "Alta prevalencia de dolor cervical, lumbar, hombro y muñeca por posturas estáticas sostenidas, torsión axial y esfuerzo repetitivo.",
            ),
            (
                "QUIRÓFANO",
                "Mesa, monitor, postura neutra y ayudas",
                "Monitor 15–30° bajo eje visual, muñecas neutras, hombros relajados, mesa a nivel de codos/ombligo, tapetes antifatiga y lupas bien ajustadas.",
            ),
            (
                "MICROPAUSAS",
                "Estiramientos guiados y alivio de carga",
                "Pausas breves de 1.5–2 min cada 20–40 min sin romper esterilidad reducen fatiga física y preservan la precisión y el enfoque mental.",
            ),
            (
                "SALUD MENTAL",
                "Burnout, apoyo temprano y sostenibilidad",
                "Vigilar agotamiento, despersonalización y baja realización personal; fomentar apoyo entre pares, atención sin estigma y límites sanos.",
            ),
        ],
        nota="Cuidar columna, manos y mente es un requisito clínico para operar con seguridad durante décadas.",
    )
    write_clinical_svg(
        "cx-r4-b7-svg-certificacion-cmcg",
        "Certificación y proyección profesional",
        "CMCG y CONACEM · DGP y PUEM/CIFRHS · Subespecialidad vs. práctica general · Carrera ética",
        [
            (
                "CERTIFICACIÓN",
                "Preparación integral ante el CMCG",
                "Estudio espaciado, simulacros cronometrados y dominio de guías para evaluación escrita y discusión estructurada de casos clínicos.",
            ),
            (
                "VIGENCIA QUINQUENAL",
                "Recertificación continua por puntos o examen",
                "Vigencia de 5 años avalada por CONACEM; registrar constancias asistenciales, congresos, docencia y publicaciones desde el egreso.",
            ),
            (
                "TRÁMITES MÉXICO",
                "Cédula DGP, PUEM/CIFRHS y bitácora validada",
                "Asegurar egreso formal, tesis defendida, bitácora quirúrgica firmada y registro electrónico del diploma de especialidad con e.firma.",
            ),
            (
                "PROYECCIÓN",
                "Alta especialidad, práctica general y mentoría",
                "Decidir con base en vocación, demanda regional y volumen quirúrgico; construir reputación ética, red profesional y marca sobria.",
            ),
        ],
        nota="La certificación no culmina la formación: inaugura una práctica autónoma, ética y en mejora continua.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b7-liderazgo-jefe-residentes",
            "numero": 1,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Liderazgo operativo del Jefe de Residentes",
            "subtitulo": "Rol dual ante jefatura y pares, equidad en guardias y quirófanos según NOM-001-SSA-2023, pases SBAR/I-PASS, mediación, crisis y ejemplaridad sin jerarquía abusiva",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tablero operativo del Jefe de Residentes: puente residentes-jefatura, matriz equitativa de guardias y quirófanos, pase I-PASS/SBAR y cultura justa",
            "preguntaInicial": "Asumes la jefatura de residentes de Cirugía General cuando estalla una inconformidad: tres R2 acumulan menos apendicectomías que sus pares, un adscrito pide cubrir una guardia extra sin intervalo mínimo y dos residentes discutieron frente a enfermería durante un pase de visita. ¿Cómo ordenas prioridades en las primeras veinticuatro horas sin recurrir al autoritarismo ni perder el respaldo de la jefatura?",
            "resumen": {
                "intro": "El cargo de Jefe de Residentes constituye el primer ejercicio formal de dirección clínica y operativa en la carrera quirúrgica. Exige articular la seguridad asistencial, la equidad en la exposición quirúrgica y el respeto normativo en un entorno de presión constante. Más allá de elaborar calendarios, el líder efectivo genera cohesión, protege la salud del equipo y transforma cada conflicto en aprendizaje institucional.",
                "secciones": [
                    {
                        "titulo": "Rol dual: puente operativo entre residentes y jefatura hospitalaria",
                        "rotulos": [
                            "Doble lealtad equilibrada",
                            "Comunicación ascendente con datos",
                            "Comunicación descendente clara",
                            "Confidencialidad y límites",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b7-svg-jefe-residentes",
                            "Esquema operativo del liderazgo del Jefe de Residentes: rol dual, equidad normativa, pase estructurado, manejo de crisis y conducta ética.",
                        ),
                        "puntos": [
                            "El jefe de residentes ocupa una posición estratégica de doble interlocución: representa las necesidades formativas y laborales de sus compañeros frente al profesor titular, la jefatura del servicio y la división de enseñanza, al tiempo que traduce las metas institucionales en acuerdos operativos ejecutables. Perder cualquiera de ambos equilibrios conduce al desgaste: alinearse solo con la autoridad aísla al grupo, mientras que proteger fallas graves erosiona la credibilidad directiva.",
                            "La representación ascendente eficaz sustituye quejas difusas por evidencia estructurada. Antes de solicitar ajustes en plantillas, insumos o rotaciones, conviene presentar bitácoras de procedimientos, tiempos de espera en quirófano, indicadores de ausentismo y cumplimiento de jornadas. Un problema descrito con cifras verificables y dos propuestas viables suele recibir respuesta institucional mucho más rápida que un reclamo emocional en pasillo.",
                            "Hacia abajo, las decisiones administrativas requieren contexto explícito: explicar qué criterio originó un cambio de rotación, por qué se priorizó cierto caso complejo y cuál será la fecha de revisión. Cuando un residentado percibe transparencia en la regla, tolera mejor los sacrificios temporales; cuando advierte opacidad o acuerdos privados, proliferan rumores, desmotivación y rivalidad malsana.",
                            "El liderazgo exige resguardar información sensible. Las situaciones de salud mental, dificultades académicas, quejas formales o sanciones disciplinarias no se ventilan en chats grupales ni frente a externos. Reconocer oportunamente el límite de competencia permite escalar incidentes legales, de acoso o de riesgo asistencial hacia enseñanza, recursos humanos o el comité de ética correspondiente, evitando improvisaciones que perjudiquen el debido proceso o expongan innecesariamente a las personas involucradas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una junta mensual, dos residentes te piden no informar al profesor titular que un compañero se ausentó repetidamente en su rotación vespertina por agotamiento severo, temiendo represalias. ¿Cómo aplicas tu rol dual de forma ética y segura?",
                            "respuesta": "Proteges la confidencialidad evitando exponer al grupo, entrevistas en privado al compañero para descartar riesgo personal o de seguridad del paciente y gestionas apoyo formal con enseñanza bajo un plan temporal de ajuste. Ocultar ausencias reiteradas compromete al paciente y retarda la ayuda clínica.",
                        },
                    },
                    {
                        "titulo": "Distribución equitativa de guardias, rotaciones y quirófanos",
                        "rotulos": [
                            "Marco NOM-001-SSA-2023",
                            "Criterios públicos de rotación",
                            "Equidad de curva quirúrgica",
                            "Continuidad y descansos protegidos",
                        ],
                        "puntos": [
                            "En México, la NOM-001-SSA-2023 establece que las guardias deben programarse en el documento operativo institucional con frecuencia máxima de dos veces por semana, intervalo mínimo de tres días entre guardias y promedio anual que no supere ochenta horas semanales incluyendo jornada ordinaria. Además, prohíbe expresamente que un residente asigne o imponga guardias a otros compañeros como medida arbitraria o punitiva.",
                            "La planeación de rotaciones internas y externas gana legitimidad cuando obedece a matrices visibles diseñadas con anticipación trimestral o semestral. Los criterios de asignación deben considerar año académico, objetivos pendientes del programa universitario, permisos aprobados previamente, rotación equitativa de fines de semana y días festivos, y mecanismos transparentes de intercambio autorizado por escrito para impedir tratos preferenciales.",
                            "La equidad quirúrgica no equivale a repartir exactamente el mismo número de casos a todos los grados, sino a garantizar exposición progresiva proporcional al nivel de competencia y al déficit de bitácora. Llevar un registro compartido de procedimientos clave por residente permite detectar rezagos antes de mitad de año y asignar conscientemente cirugías índice —colecistectomía, hernia, apendicectomía o resecciones mayores— a quien realmente requiere consolidar esa curva.",
                            "Cubrir contingencias por incapacidad o permiso nunca debe recaer de forma repetida sobre el mismo residente obediente ni sacrificar descansos protegidos. El jefe de residentes diseña una bolsa de respaldo rotativa acordada con la jefatura y monitorea signos de fatiga acumulada, recordando que las áreas de descanso dignas y la reducción de sobrecarga protegen directamente contra errores técnicos, olvidos en indicaciones y accidentes de tránsito al salir posguardia.",
                        ],
                    },
                    {
                        "titulo": "Gestión del pase de guardia estructurado con SBAR e I-PASS",
                        "rotulos": [
                            "Estandarización de información crítica",
                            "Implementación del formato I-PASS",
                            "Uso de SBAR en escalamientos",
                            "Supervisión y verificación activa",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-gestion-indicadores-camas",
                            "Gestión operativa de camas, flujo hospitalario e indicadores de calidad asistencial que orientan el pase de guardia y la coordinación diaria del servicio.",
                        ),
                        "puntos": [
                            "Las transiciones de turno representan uno de los momentos más vulnerables para eventos adversos prevenibles en cirugía hospitalaria. Omitir un drenaje con débito bilioso creciente, una alergia grave, una orden de transfusión pendiente o una valoración anestésica inconclusa fragmenta la continuidad clínica. El jefe de residentes estandariza un horario fijo, un espacio sin interrupciones innecesarias y una lista impresa o electrónica actualizada.",
                            "El modelo I-PASS ordena el pase de todos los pacientes hospitalizados mediante cinco componentes: gravedad de la enfermedad (estable, observador o inestable), resumen clínico conciso, lista de acciones pendientes con responsable y hora, conciencia situacional con planes de contingencia tipo «si ocurre X, hacer Y» y síntesis activa por parte del receptor. Este último paso confirma comprensión mutua y corrige omisiones en tiempo real.",
                            "Para llamadas urgentes, interconsultas críticas o escalamiento al médico adscrito, la herramienta SBAR ofrece máxima concisión: Situación actual y motivo de llamada, Antecedentes clínicos relevantes, Evaluación con signos vitales y sospecha principal, y Recomendación explícita con urgencia solicitada. Entrenar a R1 y R2 en este formato reduce ambigüedades nocturnas y acelera decisiones salvadoras.",
                            "La calidad del pase requiere auditoría constructiva semanal. El jefe de residentes observa periódicamente entregas matutinas y vespertinas verificando puntualidad, presencia de contingencias en pacientes recién operados de alto riesgo, confirmación verbal del receptor y trato respetuoso hacia enfermería y servicios de apoyo. Documentar mejoras periódicas convierte la cultura del pase en hábito irreversible del departamento.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 02:30 un R1 reporta por teléfono: «doctor, la cama 14 no se ve bien, creo que le falta líquido». ¿Cómo reformulas el mensaje usando SBAR antes de acudir a valorar al paciente?",
                            "respuesta": "Situación: paciente posoperado de gastrectomía hace 14 horas con hipotensión de 84/50 mmHg y taquicardia de 126 lpm. Antecedentes: anastomosis reciente, Hb basal 11.4 g/dL, drenaje hemático de 350 mL en tres horas. Evaluación: choque hemorrágico probable posoperatorio. Recomendación: valoración inmediata en cama, doble vía, cruce de sangre, gasometría y alerta preventiva a quirófano.",
                        },
                    },
                    {
                        "titulo": "Resolución constructiva de conflictos intradepartamentales e interservicios",
                        "rotulos": [
                            "Separar personas del problema",
                            "Comunicación no violenta",
                            "Mediación privada estructurada",
                            "Escalamiento oportuno y registro",
                        ],
                        "puntos": [
                            "Los servicios quirúrgicos concentran fatiga, presión de camas, urgencias simultáneas y estilos de personalidad diversos; por ello el conflicto resulta inevitable, pero la hostilidad no lo es. El líder maduro distingue el desacuerdo clínico legítimo del ataque personal y evita tomar partido antes de escuchar por separado los hechos verificables de cada parte involucrada.",
                            "La comunicación no violenta aporta una secuencia práctica para conversaciones tensas: describir la observación concreta sin etiquetas («llegaste veinte minutos después de iniciar la incisión»), nombrar el impacto asistencial o de equipo («el equipo quedó sin segundo ayudante en el tiempo crítico»), expresar la necesidad operativa («requerimos puntualidad y aviso previo») y formular una petición específica y verificable.",
                            "Las discusiones nunca deben corregirse mediante humillación pública frente a pacientes, familiares o enfermería. El jefe de residentes interviene para restaurar de inmediato la calma clínica, atiende la urgencia asistencial y convoca una reunión privada breve donde cada parte expone su perspectiva, se reconocen corresponsabilidades y se pacta una solución concreta con fecha de seguimiento.",
                            "Cuando un diferendo entre servicios —por ejemplo urgencias, radiología, anestesiología o terapia intensiva— bloquea la atención de un paciente o se repite sistemáticamente, el escalamiento deja de ser delación y pasa a ser obligación de seguridad. En estos casos se elabora una nota factual objetiva centrada en tiempos y riesgos clínicos, remitiéndola por canal institucional a ambas jefaturas para rediseñar el proceso compartido.",
                        ],
                    },
                    {
                        "titulo": "Liderazgo en situaciones de crisis, contingencia y alta demanda",
                        "rotulos": [
                            "Activación clara de mando",
                            "Asignación explícita de roles",
                            "Priorización clínica dinámica",
                            "Descompresión posterior del equipo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Calidad asistencial, valor clínico y bioética aplicada a la toma de decisiones durante alta demanda, priorización de recursos y liderazgo hospitalario.",
                        ),
                        "puntos": [
                            "Durante un ingreso masivo por trauma, saturación súbita de quirófanos o complicaciones intraoperatorias graves simultáneas, la indecisión multiplica los errores. El jefe de residentes adopta una postura serena y visible, unifica el canal de información con urgencias, banco de sangre y anestesiología, y evita órdenes contradictorias emitidas al mismo tiempo desde distintos niveles jerárquicos.",
                            "El reparto eficaz de funciones sigue el principio de asignación dirigida con circuito cerrado: nombrar a una persona específica para cada tarea (reanimación, consentimientos, imagen, reserva de sala, enlace familiar) y solicitar confirmación verbal al recibir y completar la acción. Esta práctica elimina el efecto espectador en el que todos suponen que otro integrante ya resolvió el pendiente crítico.",
                            "En alta demanda, priorizar significa reevaluar de forma continua la relación riesgo-beneficio y el tiempo crítico de cada intervención: choque refractario, perforación visceral o isquemia amenazante desplazan procedimientos diferibles sin exponer innecesariamente a pacientes en espera. Comunicar con honestidad las demoras a pacientes, familiares y cirujanos adscritos reduce fricciones y quejas formales.",
                            "Una vez estabilizada la emergencia, el liderazgo no concluye al colgar el uniforme. Conviene realizar una breve reunión operativa de cierre (hot debrief) de diez minutos para verificar pendientes, agradecer el esfuerzo coordinado, identificar un fallo sistémico corregible y detectar integrantes sobreexpuestos emocionalmente que puedan requerir descanso, relevo temporal o acompañamiento adicional.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llegan simultáneamente dos politraumatizados inestables y un paciente con apendicitis aguda no complicada mientras solo hay una sala disponible y tres residentes de guardia. ¿Cómo organizas el mando inicial?",
                            "respuesta": "Estableces mando único, asignas por nombre un residente con rol cerrado a cada politraumatizado para evaluación primaria y alertas inmediatas a adscrito y anestesiología, priorizas la sala según inestabilidad refractaria con cirugía de control de daños, reprogramas temporalmente la apendicitis con vigilancia y antibiótico, y realizas verificación rápida al estabilizar.",
                        },
                    },
                    {
                        "titulo": "Ética, ejemplaridad y erradicación del acoso y la jerarquía abusiva",
                        "rotulos": [
                            "Liderar mediante ejemplo visible",
                            "Cero tolerancia al hostigamiento",
                            "Diferencia entre rigor y maltrato",
                            "Cultura de seguridad psicológica",
                        ],
                        "puntos": [
                            "Ningún discurso inspirador compensa la incongruencia cotidiana. El jefe de residentes moldea la cultura del servicio mediante acciones observables: puntualidad en el pase, preparación bibliográfica genuina, trato digno al personal de limpieza y camillería, lavado estricto de manos, honestidad al reconocer errores propios y disposición real para apoyar cuando la carga asistencial desborda al residente menor.",
                            "El maltrato, el acoso sexual o laboral, la intimidación verbal, la exclusión deliberada de quirófanos como castigo y las burlas públicas constituyen violencia inaceptable que deteriora la salud mental, expulsa talento y eleva la tasa de complicaciones quirúrgicas. Cualquier denuncia o patrón observado debe registrarse con seriedad y canalizarse mediante los mecanismos institucionales formales sin minimizar ni revictimizar.",
                            "Es indispensable erradicar el mito de que la excelencia quirúrgica requiere trato hostil. El rigor académico y técnico exige preparación rigurosa, puntualidad, respeto anatómico y retroalimentación directa sobre áreas de mejora; en cambio, la jerarquía abusiva apela al miedo, la humillación y la arbitrariedad, produciendo silencio defensivo que impide reportar errores o pedir ayuda oportuna en sala.",
                            "La seguridad psicológica significa que cualquier R1, enfermera o estudiante se sienta autorizado para señalar una duda de conteo de gasas, una dosis sospechosa o un paso anatómico dudoso sin temor a represalias. Fomentar y agradecer públicamente esas intervenciones preventivas transforma al jefe de residentes en garante real de la vida del paciente y de la dignidad del equipo.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas operativas clave del Jefe de Residentes",
                    "columnas": ["Ámbito", "Herramienta o norma", "Indicador observable", "Error frecuente a evitar"],
                    "filas": [
                        ["Guardias y descansos", "NOM-001-SSA-2023", "<=2 guardias/sem, intervalo >=3 días, <=80 h", "Asignar guardias como castigo entre pares"],
                        ["Equidad quirúrgica", "Matriz pública y bitácora", "Distribución proporcional al año y rezago", "Concentrar casos índice en favoritos"],
                        ["Pase de guardia", "I-PASS / SBAR", "Contingencias + síntesis verbal del receptor", "Relevos de pasillo sin plan de contingencia"],
                        ["Conflictos", "Comunicación no violenta", "Mediación privada y acuerdo con fecha", "Corregir a gritos frente al equipo o familia"],
                        ["Crisis", "Mando único + circuito cerrado", "Roles por nombre y hot debrief posterior", "Órdenes simultáneas sin responsable claro"],
                    ],
                },
                "banderas_rojas": [
                    "Imponer guardias extraordinarias o cambios punitivos a residentes menores fuera del calendario autorizado por enseñanza y la NOM-001-SSA-2023.",
                    "Encubrir ausencias reiteradas, errores asistenciales graves o conductas de acoso por lealtad mal entendida hacia compañeros.",
                    "Permitir pases de guardia sin planes de contingencia explícitos para pacientes recién operados o hemodinámicamente inestables.",
                    "Humillar públicamente a un residente o personal de enfermería durante el pase de visita o en el quirófano como supuesto método de disciplina.",
                    "Omitir el escalamiento formal cuando un conflicto interservicios o déficit crónico de insumos compromete de forma directa la seguridad del paciente.",
                ],
                "perlas": [
                    "La autoridad formal dura un año; la credibilidad ética y técnica construida como jefe de residentes acompaña toda la carrera profesional.",
                    "Un dato objetivo en bitácora persuade diez veces más a la jefatura hospitalaria que una protesta verbal reiterada sin registros.",
                    "Conforme a la NOM-001-SSA-2023, ningún residente tiene facultad legal para programar o imponer guardias a otros residentes.",
                    "En I-PASS, la síntesis verbal final del receptor es el candado que detecta malentendidos antes de que escalen durante la noche.",
                    "Exigir alto desempeño y tratar con respeto absoluto no son conceptos opuestos: la seguridad psicológica mejora los resultados quirúrgicos.",
                    "Cerrar cada crisis con un hot debrief de diez minutos captura fallas sistémicas frescas y protege el bienestar emocional del equipo.",
                ],
            },
            "guion": {
                "entrada": "Al llegar a R4, muchos cirujanos descubren que dirigir personas resulta más complejo que ejecutar una disección difícil. En este tema revisamos cómo ejercer el liderazgo operativo del Jefe de Residentes con equidad normativa, comunicación estructurada, firmeza serena y cultura libre de abusos.",
                "puentes": [
                    "Primero delimitaremos el rol dual del jefe de residentes como puente honesto entre el grupo en formación y las autoridades hospitalarias.",
                    "Después analizaremos cómo programar guardias, rotaciones y quirófanos de manera transparente respetando la NOM-001-SSA-2023 y la equidad de curva.",
                    "A continuación estandarizaremos el pase de guardia con I-PASS y SBAR para blindar la seguridad durante las transiciones nocturnas.",
                    "Revisaremos estrategias concretas de mediación y comunicación no violenta para resolver conflictos internos e interservicios sin hostilidad.",
                    "Entraremos luego al liderazgo en contingencias y alta demanda, con mando único, circuito cerrado y cierre operativo posterior.",
                    "Cerraremos con la ética cotidiana, la seguridad psicológica y la erradicación firme del acoso y la jerarquía abusiva en cirugía.",
                ],
                "cierre": "Liderar una residencia quirúrgica no consiste en mandar más fuerte, sino en diseñar reglas justas, proteger al paciente en cada transición y formar un entorno donde los residentes crezcan con rigor y dignidad.",
            },
            "tarjetas": [
                card("En la gestión del Jefe de Residentes, ¿en qué consiste el equilibrio del «rol dual»?", "Actuar simultáneamente como portavoz basado en datos de los residentes ante la autoridad y como ejecutor transparente de las metas asistenciales e institucionales del servicio."),
                card("Según la NOM-001-SSA-2023 en México, ¿cuáles son los límites de frecuencia, intervalo y carga horaria semanal promedio para las guardias médicas?", "Máximo dos guardias por semana, intervalo mínimo de tres días entre cada una y promedio anual máximo de ochenta horas semanales incluyendo jornada ordinaria."),
                card("¿Qué práctica jerárquica histórica prohíbe expresamente la NOM-001-SSA-2023 respecto a la asignación de guardias?", "Prohíbe que un médico residente programe, asigne o imponga guardias a otros médicos residentes fuera del calendario formal institucional."),
                card("¿Cuál es la forma correcta de medir la «equidad quirúrgica» al asignar casos entre residentes de distintos años?", "Garantizando exposición progresiva proporcional al grado académico y priorizando déficits documentados en bitácora, no repartiendo cifras idénticas sin contexto."),
                card("En el protocolo I-PASS de pase de guardia, ¿cuáles son sus cinco componentes secuenciales?", "Gravedad de la enfermedad, resumen clínico del paciente, lista de acciones pendientes, conciencia situacional con planes de contingencia y síntesis verbal por el receptor."),
                card("¿Qué función cumple la síntesis final del receptor en un pase de guardia I-PASS?", "Verificar comprensión mutua, confirmar prioridades y detectar omisiones o discrepancias clínicas antes de asumir el turno."),
                card("¿Qué cuatro elementos integra la herramienta SBAR al escalar una urgencia quirúrgica por teléfono?", "Situación actual, antecedentes clínicos relevantes, evaluación con hallazgos objetivos y recomendación explícita con marco de urgencia."),
                card("En comunicación no violenta aplicada a conflictos de quirófano, ¿qué secuencia reemplaza al reproche personal?", "Observación objetiva sin etiquetas, impacto asistencial concreto, necesidad operativa del equipo y petición específica verificable."),
                card("¿Por qué jamás debe resolverse un conflicto interpersonal humillando a un compañero frente a pacientes o enfermería?", "Porque deteriora la confianza clínica, silencia futuras alertas preventivas, lesiona la imagen profesional del servicio y no corrige la causa raíz."),
                card("¿En qué consiste la asignación con «circuito cerrado» durante una emergencia quirúrgica múltiple?", "Nombrar explícitamente a un responsable para cada acción crítica y exigir confirmación verbal tanto al aceptar la tarea como al completarla."),
                card("¿Cuál es el objetivo del «hot debrief» de diez minutos inmediatamente después de una crisis hospitalaria?", "Consolidar pendientes residuales, reconocer el esfuerzo del equipo, registrar fallas sistémicas inmediatas y detectar sobrecarga emocional temprana."),
                card("¿Qué diferencia esencial existe entre el rigor quirúrgico legítimo y la jerarquía abusiva?", "El rigor exige preparación, técnica y retroalimentación directa en un clima seguro; el abuso usa miedo, humillación o arbitrariedad y reduce la seguridad del paciente."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Como Jefe de Residentes detectas que la plantilla de R2 presenta brechas notorias en colecistectomía laparoscópica y deseas solicitar una sala vespertina adicional al profesor titular. ¿Cuál abordaje resulta más efectivo y profesional?",
                    [
                        ("Presentar la bitácora comparativa de casos por residente, tiempos muertos de sala y dos propuestas concretas de calendarización y supervisión", True, "Exacto: los datos verificables acompañados de alternativas viables convierten una queja en gestión clínica ejecutable."),
                        ("Enviar un mensaje colectivo quejándose del trato desigual de los médicos adscritos", False, "Divide al equipo, erosiona la confianza institucional y no aporta información verificable."),
                        ("Quitar unilateralmente casos a los R3 para dárselos a los R2 sin avisar a la jefatura", False, "Rompe el plan formativo de otros grados y vulnera el canal de autoridad compartido."),
                        ("Esperar hasta el cierre del año académico para señalar la falta de volumen en la encuesta final", False, "Llegar demasiado tarde impide corregir la curva de aprendizaje antes del siguiente grado."),
                    ],
                ),
                preg(
                    2,
                    "Un residente R3 propone castigar a un R1 con tres guardias seguidas en una semana por llegar tarde al pase de visita. Con base en la NOM-001-SSA-2023, ¿qué determinación debe tomar el Jefe de Residentes?",
                    [
                        ("Permitirlo únicamente una vez si el R1 acepta de palabra frente al grupo", False, "El consentimiento bajo presión jerárquica no convalida una violación normativa."),
                        ("Rechazar la propuesta porque ningún residente puede asignar guardias a pares y la norma limita a máximo dos guardias semanales con intervalo >=3 días; abordar el retraso mediante retroalimentación formal", True, "Correcto: la NOM-001-SSA-2023 prohíbe guardias impuestas por residentes y fija topes estrictos para proteger seguridad y descanso."),
                        ("Aumentar la sanción a una semana continua sin salir del hospital", False, "Agrava la infracción legal, la fatiga crónica y el riesgo de eventos adversos graves."),
                        ("Aplicar la guardia extra en el servicio de urgencias sin registrarla en el rol oficial", False, "Ocultar guardias irregulares agrava la responsabilidad institucional y el riesgo médico-legal."),
                    ],
                ),
                preg(
                    3,
                    "Durante el cambio de guardia nocturno, el equipo saliente lee rápido una lista de camas pero no explica qué hacer si un paciente con drenaje abdominal aumenta su gasto hemático. Según I-PASS, ¿qué elemento crítico falta?",
                    [
                        ("Únicamente el domicilio fiscal del hospital", False, "Es irrelevante para la toma de decisiones clínicas nocturnas."),
                        ("Solo el apellido completo del médico de consulta externa", False, "No resuelve la respuesta ante deterioro agudo en la madrugada."),
                        ("Conciencia situacional y planes de contingencia («si ocurre X, ejecutar Y»), además de la síntesis verbal del receptor", True, "Exacto: los planes de contingencia anticipan escenarios de riesgo y permiten respuesta inmediata y segura."),
                        ("La lectura íntegra en voz alta de todo el expediente desde el ingreso", False, "Satura el pase con ruido innecesario y oculta los datos críticos de acción."),
                    ],
                ),
                preg(
                    4,
                    "Un R2 te llama angustiado en la madrugada usando solo frases vagas sobre un paciente posoperado. ¿Qué estructura le solicitas adoptar para recibir una comunicación clínica útil de inmediato?",
                    [
                        ("Relato cronológico extenso desde la infancia del paciente", False, "Consume minutos vitales en una urgencia aguda."),
                        ("Opiniones informales de familiares sobre el servicio de enfermería", False, "No aporta criterios fisiológicos ni plan terapéutico."),
                        ("Repetir tres veces la fecha exacta de ingreso sin signos vitales", False, "Carece de evaluación clínica actual ni recomendación."),
                        ("Formato SBAR: situación, antecedentes pertinentes, evaluación con datos objetivos y recomendación explícita", True, "Correcto: SBAR estandariza llamadas críticas y reduce retrasos diagnósticos o terapéuticos."),
                    ],
                ),
                preg(
                    5,
                    "Dos residentes sostienen una discusión acalorada frente a enfermería sobre quién debe pasar a sala una laparotomía urgente. ¿Cuál es la intervención inicial óptima del Jefe de Residentes?",
                    [
                        ("Detener de inmediato el intercambio público, definir quién atiende el caso para no demorar la cirugía y convocar posteriormente una mediación privada basada en hechos y acuerdos verificables", True, "Exacto: primero se protege al paciente y la serenidad clínica; la mediación formativa siempre se realiza en privado."),
                        ("Tomar partido a gritos frente al personal para reafirmar autoridad", False, "Escala el conflicto, destruye la seguridad psicológica y daña la cohesión interprofesional."),
                        ("Ignorar el incidente para que los residentes resuelvan solos su rivalidad", False, "Permite que el resentimiento cronifique y contamine futuras guardias."),
                        ("Publicar capturas del desacuerdo en el grupo general de mensajería del servicio", False, "Expone innecesariamente a los involucrados y constituye mala práctica directiva."),
                    ],
                ),
                preg(
                    6,
                    "En una contingencia nocturna llegan tres heridos graves en pocos minutos. El R1 toma notas pero nadie sabe con certeza quién solicitó hemoderivados ni quién notificó a quirófano. ¿Qué principio de gestión de crisis falló?",
                    [
                        ("Cantidad de diapositivas en la sesión bibliográfica semanal", False, "No guarda relación con el manejo agudo de contingencias."),
                        ("Asignación explícita de roles con comunicación en circuito cerrado", True, "Correcto: nombrar responsables individuales y confirmar verbalmente cada orden evita omisiones críticas en emergencias."),
                        ("Diseño de la papelería de egreso ambulatorio", False, "Es un proceso administrativo ajeno a la crisis aguda."),
                        ("Revisión de la calificación del examen nacional de hace tres años", False, "Irrelevante para la coordinación inmediata de un evento múltiple."),
                    ],
                ),
                preg(
                    7,
                    "Una residente menor te refiere de manera confidencial comentarios inapropiados reiterados por parte de un superior durante las cirugías vespertinas. ¿Qué conducta cumple con la ética directiva y normativa?",
                    [
                        ("Pedirle que guarde silencio para evitar problemas al servicio antes de la evaluación anual", False, "Encubre violencia, revictimiza a la denunciante y perpetúa daño grave."),
                        ("Aconsejarle que intente agradar más al superior para cambiar de sala", False, "Traslada indebidamente la culpa a la víctima y omite el deber de protección."),
                        ("Escuchar sin juzgar, resguardar confidencialidad, documentar hechos objetivos, evitar contacto directo de riesgo si procede y canalizar de inmediato por la vía institucional contra acoso", True, "Exacto: el jefe de residentes no minimiza ni juzga solo; activa los protocolos formales protegiendo a la persona afectada."),
                        ("Confrontar al acusado en un pasillo lleno de estudiantes y familiares", False, "Vulnera el debido proceso y puede exponer a la denunciante a represalias."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál indicador cotidiano refleja con mayor fidelidad la existencia de seguridad psicológica real dentro de un servicio quirúrgico dirigido por un R4?",
                    [
                        ("Ausencia absoluta de preguntas durante las sesiones matutinas por miedo al ridículo", False, "El silencio por temor indica intimidación, no seguridad psicológica."),
                        ("Que nadie reporte complicaciones menores para mantener cifras perfectas", False, "Encubrir eventos impide corregir fallas latentes y pone en peligro a los pacientes."),
                        ("Sustituir la retroalimentación técnica por halagos constantes sin corrección", False, "La seguridad psicológica no elimina el rigor; permite corregir errores con respeto."),
                        ("Que cualquier residente menor o enfermera se sienta autorizado para detener un paso inseguro o expresar una duda clínica sin temor a represalias", True, "Exacto: poder hablar oportunamente para proteger al paciente es el sello distintivo de la seguridad psicológica."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Primera crisis de gestión en tu mes inaugural como Jefe de Residentes",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Al asumir la jefatura descubres dos frentes inmediatos: el calendario actual deja a dos R2 con cuatro guardias en diez días y un adscrito te solicita que «no anotes» una discusión fuerte con enfermería porque retrasó un traslado crítico. ¿Qué decides primero?",
                        "opciones": [
                            {"t": "Auditar el calendario para cumplir la NOM-001-SSA-2023 (<=2 guardias/semana, intervalo >=3 días) con propuesta escrita a enseñanza y documentar objetivamente el incidente del traslado para reunión interservicios", "ok": True, "ir": "n2", "fb": "Inicio sólido: proteges el marco normativo de descanso y atiendes la falla de proceso sin encubrirla ni generar escándalo."},
                            {"t": "Mantener las guardias irregulares este mes y compensar después de palabra con días libres informales", "ok": False, "ir": "n1", "fb": "Inaceptable: vulnera la norma oficial y perpetúa la inequidad operativa y la fatiga de alto riesgo."},
                            {"t": "Archivar el incidente con enfermería para no incomodar al médico adscrito", "ok": False, "ir": "n1", "fb": "Omite una brecha de seguridad que probablemente volverá a retrasar otro paciente grave."},
                        ],
                    },
                    "n2": {
                        "texto": "Una semana después ocurre un choque múltiple con llegada simultánea de tres pacientes graves. Los residentes comienzan a emitir órdenes cruzadas en urgencias y nadie confirma quién alertó a banco de sangre. ¿Cómo restableces el control?",
                        "opciones": [
                            {"t": "Dejar que cada residente actúe según intuición para no perder tiempo hablando", "ok": False, "ir": "n2", "fb": "Agrava el caos y dispara omisiones en sangrado crítico y priorización de sala."},
                            {"t": "Asumir mando único con voz serena, asignar un rol específico por nombre a cada residente (sangre, quirófano, vía aérea/reanimación) con confirmación verbal en circuito cerrado y coordinar prioridades con el adscrito", "ok": True, "ir": "n3", "fb": "Excelente mando en crisis: el circuito cerrado elimina supuestos y sincroniza la atención de los tres pacientes."},
                            {"t": "Regañar públicamente al R1 por no saber coordinar urgencias", "ok": False, "ir": "n2", "fb": "Deteriora el rendimiento bajo estrés y desperdicia segundos esenciales."},
                        ],
                    },
                    "n3": {
                        "texto": "Los tres pacientes ingresaron a manejo definitivo y termina la contingencia. El equipo está exhausto y un R2 luce visiblemente afectado por una discusión previa con un servicio de apoyo. ¿Cuál es tu cierre de liderazgo?",
                        "opciones": [
                            {"t": "Retirarte sin hablar con nadie para demostrar dureza emocional", "ok": False, "ir": "n3", "fb": "Desaprovechas la ventana de aprendizaje inmediato y dejas sin soporte a un equipo fatigado."},
                            {"t": "Indicar al R2 que endurezca el carácter porque la cirugía siempre es hostil", "ok": False, "ir": "n3", "fb": "Refuerza una cultura tóxica incompatible con el liderazgo profesional moderno."},
                            {"t": "Conducir un hot debrief de diez minutos para revisar pendientes y mejoras de proceso, reconocer el trabajo realizado y conversar en privado con el R2 ofreciendo apoyo y seguimiento", "ok": True, "ir": "fin", "fb": "Cierre ejemplar: integras seguridad asistencial, mejora continua y cuidado genuino del equipo humano."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con liderazgo maduro. Equilibraste cumplimiento normativo, coordinación serena en crisis, mediación respetuosa y protección activa del bienestar del equipo.",
                    },
                },
            },
            "guias": [
                {"nombre": "Secretaría de Salud — NOM-001-SSA-2023 (Organización y funcionamiento de residencias médicas)", "anio": 2024, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5720561&fecha=19/03/2024"},
                {"nombre": "Starmer AJ et al. — I-PASS Handoff Program (NEJM)", "anio": 2014, "url": "https://doi.org/10.1056/NEJMsa1405556"},
                {"nombre": "AHRQ — TeamSTEPPS SBAR Communication Tool", "anio": 2023, "url": "https://www.ahrq.gov/teamstepps-program/index.html"},
                {"nombre": "American College of Surgeons — Residents as Teachers and Leaders", "anio": 2024, "url": "https://www.facs.org/for-medical-professionals/education/programs/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b7-docencia-quirofano-bid-osats",
            "numero": 2,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Docencia quirúrgica estructurada en quirófano",
            "subtitulo": "Modelo Briefing-Intraoperative Teaching-Debriefing (BID), evaluación objetiva OSATS y escala Zwisch de autonomía graduada, tutoría a R1–R3 y plan de remediación temprana",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ciclo docente en quirófano: objetivos en el lavado (Briefing), enseñanza focalizada intraoperatoria, evaluación OSATS/Zwisch y retroalimentación al cierre (Debriefing)",
            "preguntaInicial": "Te corresponde supervisar como R4 una colecistectomía laparoscópica realizada por un R2 mientras el adscrito acompaña en sala. El residente suele precipitar la disección del triángulo hepatocístico cuando siente presión de tiempo. ¿Qué objetivo exacto pactas antes de lavarte, cómo decides en vivo si intervenir verbalmente o retomar los instrumentos y qué evaluación estructurada entregas al quitarse la bata?",
            "resumen": {
                "intro": "Tradicionalmente, la cirugía se enseñó mediante observación pasiva y frases vagas al terminar el caso. Hoy sabemos que la pericia técnica requiere enseñanza deliberada, objetivos claros y evaluación objetiva. El residente R4 multiplica su impacto como educador cuando domina el modelo BID, gradúa autonomía con la escala Zwisch, califica con OSATS y detecta a tiempo brechas de aprendizaje antes de comprometer la seguridad del paciente.",
                "secciones": [
                    {
                        "titulo": "Modelo BID: briefing, enseñanza intraoperatoria y debriefing",
                        "rotulos": [
                            "Briefing breve prelavado",
                            "Enseñanza intraoperatoria focalizada",
                            "Debriefing inmediato constructivo",
                            "Viabilidad en tiempo real",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b7-svg-docencia-bid-osats",
                            "Arquitectura pedagógica del quirófano: ciclo BID, dominios globales OSATS, cuatro niveles Zwisch y ruta de remediación temprana.",
                        ),
                        "puntos": [
                            "El modelo Briefing-Intraoperative Teaching-Debriefing (BID), descrito por Roberts y colaboradores, transforma cualquier intervención rutinaria en una sesión estructurada que apenas añade tres a cinco minutos adicionales. Durante el briefing —mientras se revisa la imagen o antes del lavado— el docente evalúa la preparación previa del residente, pregunta qué parte le cuesta más trabajo y pacta uno o dos objetivos concretos, observables y realistas para ese caso específico.",
                            "La enseñanza intraoperatoria gira estrictamente alrededor de los objetivos acordados para evitar sobrecarga cognitiva. En lugar de narrar veinte detalles inconexos o dictar cada movimiento milimétrico, el docente utiliza pistas breves, anticipación de planos y micropreguntas de juicio anatómico («¿qué estructura corre lateral al clip que vas a colocar?»), manteniendo el ritmo quirúrgico y una comunicación serena frente al resto de la sala.",
                            "El debriefing ocurre al término de la cirugía —idealmente mientras se cierra la piel o inmediatamente en el área de cambio— y sigue cuatro pasos breves: pedir autoevaluación al residente, reforzar una conducta específica bien ejecutada, señalar una sola brecha prioritaria con ejemplo concreto y definir una regla práctica aplicable al siguiente caso. Sin debriefing, el aprendiz retiene impresiones imprecisas en lugar de reglas anatómicas transferibles.",
                            "En el entorno mexicano de alta carga asistencial, la clave del BID reside en su brevedad intencional. Elegir un único objetivo como lograr la visión crítica de seguridad o perfeccionar el nudo intracorpóreo permite enseñar con profundidad incluso en turnos con listas quirúrgicas largas, reduciendo tanto el estrés del residente como las interrupciones imprevistas del caso.",
                        ],
                        "ejercicio": {
                            "pregunta": "Antes de iniciar una plastia inguinal tipo Lichtenstein con un R1 que realiza su tercer caso, te dice «quiero aprender todo el procedimiento». ¿Cómo acotas ese deseo en un objetivo BID útil?",
                            "respuesta": "Reduces el alcance a dos objetivos medibles acordes a su etapa: identificar correctamente las estructuras del cordón preservando el nervio ilioinguinal y ejecutar la fijación medial de la malla al tubérculo púbico con margen suficiente sin atrapar el periostio.",
                        },
                    },
                    {
                        "titulo": "Evaluación técnica objetiva mediante escala OSATS",
                        "rotulos": [
                            "Dos componentes complementarios",
                            "Siete dominios globales",
                            "Anclas conductuales objetivas",
                            "Limitaciones y uso formativo",
                        ],
                        "puntos": [
                            "La herramienta Objective Structured Assessment of Technical Skill (OSATS), validada inicialmente por Martin y colaboradores, supera las calificaciones subjetivas («muy buen cirujano» o «le falta mano») mediante dos instrumentos complementarios: una lista de cotejo específica del procedimiento (ítems binarios paso por paso) y una escala global de calificación de cinco puntos aplicable a casi cualquier operación abierta o laparoscópica.",
                            "La escala global clásica evalúa siete dominios esenciales: respeto por los tejidos, tiempo y movimiento, conocimiento y manejo del instrumental, uso adecuado de los instrumentos, conocimiento del procedimiento específico, uso de los ayudantes y fluidez de la operación con planeación anticipada. Cada dominio recibe puntaje de 1 (desempeño deficiente con movimientos bruscos o pausas frecuentes) a 5 (ejecución fluida, segura y anticipada).",
                            "Evaluar mediante OSATS exige describir conductas observables y no rasgos de personalidad. Por ejemplo, calificar «respeto por los tejidos» en nivel 2 implica señalar con hechos que hubo agarres repetidos innecesarios o desgarro seroso durante la tracción, permitiendo que el aprendiz entienda exactamente qué hábito motor debe modificar en la práctica siguiente o en el laboratorio de simulación.",
                            "Aunque OSATS nació para estaciones simuladas y aporta gran confiabilidad cuando se combina con múltiples observaciones en el tiempo, no reemplaza el juicio sobre toma de decisiones clínicas, comunicación interprofesional ni cuidado posoperatorio. Su mayor fuerza en la residencia surge al registrar tendencias longitudinales caso tras caso, objetivando progreso real y justificando tanto autonomía adicional como apoyo temprano.",
                        ],
                    },
                    {
                        "titulo": "Escala Zwisch y progresión segura de la autonomía quirúrgica",
                        "rotulos": [
                            "Nivel 1: mostrar y contar",
                            "Nivel 2: ayuda activa",
                            "Nivel 3: ayuda pasiva",
                            "Nivel 4: solo supervisión",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Principios de docencia estructurada, modelaje clínico y retroalimentación oportuna trasladados desde el aprendizaje supervisado al entorno quirúrgico.",
                        ),
                        "puntos": [
                            "La escala Zwisch (DaRosa y colaboradores) define cuatro niveles graduados de interacción docente-aprendiz basados en la cantidad de guía requerida durante los pasos críticos. El nivel 1, mostrar y contar (show and tell), se aplica en casos iniciales o altamente complejos: el cirujano senior ejecuta la disección principal mientras narra referencias anatómicas, planos embriológicos y decisiones tácticas clave para construir el mapa mental del residente.",
                            "En el nivel 2, ayuda activa (active help), el residente realiza los pasos esenciales mientras el docente dirige activamente la exposición, corrige ángulos de tracción y guía paso a paso el plan operatorio. El objetivo es consolidar destreza motora y secuenciación correcta bajo acompañamiento estrecho, evitando que el alumno memorice movimientos aislados sin comprender la lógica de la exposición.",
                            "El nivel 3, ayuda pasiva (passive help), marca un salto cualitativo: el residente lidera la mayoría de la cirugía y solicita guía solo ante hallazgos inesperados o decisiones finas, mientras el docente mantiene rol silencioso de soporte seguro. Finalmente, el nivel 4, solo supervisión (supervision only), se reserva para residentes consolidados capaces de operar y resolver contingencias menores con el docente como respaldo sin intervención activa.",
                            "El error docente más común consiste en asignar autonomía por antigüedad de calendario en lugar de competencia demostrada —o, al extremo opuesto, mantener perpetuamente en nivel 1 a un residente capaz por impaciencia o búsqueda de velocidad—. Además, la transición de nivel 3 a nivel 1 puede ocurrir dinámicamente dentro del mismo caso si aparece inflamación severa, anatomía aberrante o sangrado mayor inesperado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un R3 realiza una colecistectomía en nivel Zwisch 3 (ayuda pasiva), pero al abordar el triángulo hepatocístico aparece fibrosis leñosa con anatomía irreconocible y sangrado en capa. ¿Qué ajuste de nivel aplica?",
                            "respuesta": "Regresas inmediatamente de forma temporal a nivel 2 o nivel 1 (ayuda activa o mostrar y contar), retomas control de la exposición y discutes estrategias de rescate seguras como colecistectomía subtotal o colangiografía, priorizando la seguridad del paciente sobre la autonomía.",
                        },
                    },
                    {
                        "titulo": "Principios de tutoría escalonada a R1, R2 y R3 protegiendo al paciente",
                        "rotulos": [
                            "Objetivos graduados por año",
                            "Seguridad innegociable del paciente",
                            "Modelaje de criterio y calma",
                            "Uso estratégico de simulación",
                        ],
                        "puntos": [
                            "No todo residente requiere la misma dosis de explicación ni el mismo desafío técnico. Con R1 conviene priorizar orientación anatómica, ergonomía de manos, manejo cuidadoso de tejidos, nudos seguros y lectura de planos básicos; con R2 se consolida la independencia en pasos estándar y la coordinación de ambos ayudantes; con R3 se entrena juicio intraoperatorio, anticipación de complicaciones y transición hacia enseñanza a menores.",
                            "El principio rector de toda tutoría quirúrgica es la doble lealtad ética: educar con generosidad sin transferir jamás un riesgo inaceptable al paciente. El docente mantiene un umbral explícito de intervención antes de llegar al punto de no retorno: si una maniobra amenaza una vía biliar, un uréter o un vaso mayor, se detiene con voz firme y serena («alto, reevaluemos el plano») sin recurrir al arrebato brusco salvo peligro inmediato.",
                            "Los residentes menores absorben tanto las actitudes como la técnica del R4. Mostrar humildad al consultar dudas con el adscrito, preparar el caso con imagen la noche previa, verificar la lista OMS y manejar imprevistos sin culpar al instrumentista enseña profesionalismo más eficazmente que cualquier clase teórica. El R4 también evita acaparar sistemáticamente la parte «interesante» de cada cirugía.",
                            "Cuando un residente necesita repetir veinte veces un paso motor básico —como sutura laparoscópica intracorpórea o ligadura en profundidad— el quirófano no debe funcionar como primer escenario de ensayo. Canalizar esa práctica deliberada hacia cajas endotrainer, modelos biológicos o simulación de nudos acorta la curva real y llega mucho mejor preparado al paciente vivo.",
                        ],
                    },
                    {
                        "titulo": "Técnicas de retroalimentación efectiva y comunicación en sala",
                        "rotulos": [
                            "Regla de inmediatez y especificidad",
                            "Elogio y corrección calibrados",
                            "Lenguaje neutral sin etiquetas",
                            "Plan de transferencia inmediata",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Coordinación precisa, respeto al campo estéril y comunicación clara entre docente, ayudantes e instrumentista durante la enseñanza activa en quirófano.",
                        ),
                        "puntos": [
                            "La retroalimentación pierde casi todo su poder cuando se posterga días o se expresa en juicios globales vacíos. Decir «estuvo bien» no refuerza qué conducta repetir, y afirmar «te falta iniciativa» genera postura defensiva sin ruta de mejora. La retroalimentación de alto impacto se entrega dentro de las primeras veinticuatro horas —idealmente en los cinco minutos posteriores al cierre— y se apoya en ejemplos verificables del caso recién vivido.",
                            "Aunque el clásico modelo del sándwich puede sentirse artificial cuando el aprendiz solo espera la crítica oculta, sí conviene iniciar invitando a la autoevaluación («¿qué salió bien y qué repetirías distinto?»). Escuchar primero revela si el residente reconoce sus propios puntos ciegos, factor determinante para distinguir un simple déficit técnico de una falta de conciencia metacognitiva.",
                            "Mantener un tono descriptivo y respetuoso ante el resto del equipo quirúrgico protege la concentración del aprendiz y evita la respuesta de bloqueo fisiológico por vergüenza. Las correcciones de seguridad se expresan de forma inmediata y directa («abre ligeramente las mandíbulas y suelta el tejido»), mientras que las reflexiones extensas sobre actitudes o desempeño crónico se reservan siempre para conversación privada.",
                            "Toda retroalimentación productiva concluye con una meta concreta, un recurso de apoyo y un momento de reevaluación. Acordar «practica diez nudos intracorpóreos en simulador esta semana y en la próxima apendicectomía intentarás la base bajo guía activa» convierte una observación en progreso medible y verificable.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el cierre de una laparotomía, el R1 aplicó tensión excesiva en dos puntos y desgarró levemente la aponeurosis. ¿Cómo redactas y verbalizas un debriefing eficaz en menos de dos minutos?",
                            "respuesta": "Pides autoevaluación breve, reconoces que mantuvo correcta la relación de avance pequeño y simétrico, señalas el dato observable («dos puntos se rasgaron al jalar perpendicularmente al eje») y pactas la corrección concreta: mantener tracción suave con la mano no dominante alineada a la herida y reevaluar en el siguiente cierre.",
                        },
                    },
                    {
                        "titulo": "Identificación temprana y plan de remediación para el residente en dificultad",
                        "rotulos": [
                            "Diagnóstico diferencial del rezago",
                            "Señales de alerta acumulativas",
                            "Diseño del plan escrito",
                            "Reevaluación, acompañamiento y ética",
                        ],
                        "puntos": [
                            "Un residente con bajo desempeño no necesariamente carece de aptitud quirúrgica. El primer paso consiste en realizar un diagnóstico diferencial pedagógico que distinga entre brechas de conocimiento teórico, déficit técnico-motor, pobre organización clínica, dificultades de comunicación o factores externos reversibles como depresión, agotamiento extremo, duelo familiar, trastorno del sueño o problemas de salud física.",
                            "Las señales de alerta suelen aparecer temprano si existe observación sistemática: falta repetida de conocimiento básico del caso, repetición de los mismos errores tras retroalimentación previa, evitación sutil de procedimientos complejos, impuntualidad crónica, dificultad para pedir ayuda o quejas consistentes de enfermería y otros servicios. Actuar de forma reactiva hasta el último semestre de R4 resulta injusto tanto para el residente como para los pacientes.",
                            "Confirmado el patrón mediante observaciones documentadas de varios adscritos y no solo una impresión aislada, el programa formaliza un plan de remediación por escrito junto con la jefatura de enseñanza. Este incluye metas específicas y realistas (usualmente cuatro a doce semanas), tutor designado, sesiones de simulación o lectura guiada, evaluaciones OSATS seriadas y consecuencias claras de logro o escalamiento académico.",
                            "La remediación efectiva combina firmeza con humanidad y confidencialidad estricta. No se etiqueta al residente frente a sus compañeros ni se lo excluye arbitrariamente de toda actividad clínica; se le acompaña con reevaluaciones periódicas objetivas, derivación opcional a apoyo psicológico cuando proceda y total transparencia en los registros, preservando tanto el estándar profesional de la especialidad como la dignidad de la persona.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía comparativa de evaluación y autonomía en quirófano",
                    "columnas": ["Herramienta", "Cuándo se aplica", "Qué mide principalmente", "Resultado esperado"],
                    "filas": [
                        ["BID", "Prelavado, caso y cierre", "Alineación de objetivos y reflexión", "1–2 metas concretas transferibles"],
                        ["OSATS (cotejo + global)", "Caso real o simulación", "7 dominios técnicos (1–5) + pasos clave", "Tendencia longitudinal objetiva"],
                        ["Escala Zwisch (1–4)", "Durante pasos críticos", "Nivel de guía y autonomía operativa", "Progresión segura según competencia"],
                        ["Autoevaluación + feedback", "Debriefing inmediato", "Metacognición y conducta observable", "Acción medible para el próximo caso"],
                        ["Plan de remediación", "Patrón repetido de rezago", "Déficit cognitivo, técnico o conductual", "Recuperación validada en 4–12 sem"],
                    ],
                },
                "banderas_rojas": [
                    "Otorgar autonomía Zwisch nivel 3–4 únicamente por el año académico sin confirmar dominio previo de los pasos críticos ni conocimiento anatómico.",
                    "Mantener silencio o emitir frases genéricas («todo bien») al finalizar un caso con errores técnicos evidentes, privando al aprendiz de corrección oportuna.",
                    "Retardar la detección de un residente en dificultad hasta el cierre del año sin observaciones documentadas ni plan de remediación estructurado.",
                    "Aumentar la presión verbal o humillar al residente en sala cuando comete una maniobra torpe, elevando el riesgo de lesión yatrógena.",
                    "No retomar el control activo (regresión inmediata a Zwisch 1–2) cuando aparece inflamación severa, anatomía inesperada o sangrado mayor.",
                ],
                "perlas": [
                    "El modelo BID requiere apenas tres a cinco minutos adicionales y duplica la claridad pedagógica de cualquier cirugía cotidiana.",
                    "Pactar más de dos objetivos en un solo caso diluye la atención intraoperatoria y genera sobrecarga cognitiva innecesaria.",
                    "En OSATS, describir conductas observables concretas en los siete dominios elimina sesgos de simpatía o antipatía personal.",
                    "La progresión en la escala Zwisch nunca es irreversible: ante un plano hostil o sangrado crítico, retroceder de nivel demuestra juicio experto.",
                    "La ausencia de autoevaluación precisa en el debriefing alerta sobre déficit metacognitivo, más difícil de corregir que la falta de destreza manual.",
                    "Todo plan de remediación serio separa la evaluación académica objetiva del respeto confidencial hacia la dignidad del residente.",
                ],
            },
            "guion": {
                "entrada": "Operar bien es indispensable para un cirujano, pero saber enseñar sin comprometer la seguridad del paciente define al verdadero R4 senior. En este tema convertimos el quirófano en un aula estructurada combinando el modelo BID, la evaluación OSATS, la escala Zwisch y la remediación oportuna.",
                "puentes": [
                    "Comenzaremos con la arquitectura ágil del modelo BID: briefing previo, enseñanza focalizada durante el caso y debriefing inmediato al cierre.",
                    "Después conoceremos la escala OSATS y sus siete dominios globales para sustituir impresiones vagas por retroalimentación técnica objetiva.",
                    "Revisaremos la progresión graduada de autonomía con los cuatro niveles de la escala Zwisch y cuándo regresar de nivel en vivo.",
                    "Luego aterrizaremos cómo tutorar a R1, R2 y R3 ajustando objetivos y apoyándonos en simulación para proteger al paciente.",
                    "Abordaremos las reglas prácticas para entregar retroalimentación inmediata, específica y respetuosa dentro del entorno de sala.",
                    "Concluiremos con el diagnóstico diferencial y el diseño ético de un plan de remediación para el residente en dificultad.",
                ],
                "cierre": "Cuando cada caso comienza con un objetivo claro, avanza con autonomía acorde a la competencia y termina con una regla concreta de mejora, tanto tus residentes como tus pacientes ganan desde el primer día.",
            },
            "tarjetas": [
                card("¿Qué significan las siglas del modelo educativo BID propuesto por Roberts para enseñanza en quirófano?", "Briefing (acuerdo previo de objetivos), Intraoperative teaching (enseñanza focalizada durante el caso) y Debriefing (reflexión y retroalimentación al cierre)."),
                card("¿Cuántos objetivos de aprendizaje conviene pactar durante el Briefing preoperatorio del modelo BID?", "Uno o dos objetivos concretos, observables y realistas acordes al nivel del residente, evitando saturarlo con múltiples metas simultáneas."),
                card("¿Qué dos instrumentos integran la evaluación técnica objetiva OSATS desarrollada por Martin y colaboradores?", "Una lista de cotejo específica paso por paso del procedimiento y una escala global de calificación de 1 a 5 en siete dominios técnicos."),
                card("¿Cuáles son los siete dominios clásicos de la escala global OSATS?", "Respeto por los tejidos, tiempo y movimiento, conocimiento del instrumental, manejo del instrumental, flujo de la operación, uso de los ayudantes y conocimiento del procedimiento específico."),
                card("¿Cuáles son los cuatro niveles progresivos de la escala Zwisch para graduar autonomía intraoperatoria?", "1) Mostrar y contar (show and tell), 2) ayuda activa (active help), 3) ayuda pasiva (passive help) y 4) solo supervisión (supervision only)."),
                card("¿Qué criterio determina el nivel Zwisch apropiado para un residente durante un procedimiento quirúrgico?", "La competencia técnica y el juicio demostrados en relación con la complejidad real del caso, nunca únicamente su año académico en el calendario."),
                card("¿Qué debe hacer el docente Zwisch si una cirugía inicia en nivel 3 pero surge fibrosis severa o sangrado inesperado?", "Retroceder de forma dinámica y temporal a nivel 2 o nivel 1 para retomar el control seguro y priorizar la integridad del paciente."),
                card("¿Por qué el debriefing eficaz debe iniciar invitando al residente a autoevaluarse?", "Porque revela si el aprendiz identifica sus propios errores y puntos ciegos, permitiendo calibrar la enseñanza y detectar brechas metacognitivas."),
                card("¿Qué ventaja ofrece la práctica en endotrainer o simulación antes de abordar pasos repetitivos en quirófano?", "Permite automatizar habilidades psicomotoras básicas sin riesgo para el paciente y acorta significativamente la curva de aprendizaje intraoperatoria."),
                card("En el abordaje de un residente en dificultad, ¿por qué se realiza un diagnóstico diferencial antes de aplicar medidas correctivas?", "Para distinguir entre brechas de conocimiento, déficit técnico, desorganización clínica, problemas de comunicación o factores personales y de salud mental reversibles."),
                card("¿Qué elementos mínimos incluye un plan formal escrito de remediación académica?", "Metas objetivas y acotadas en plazo (4–12 semanas), tutor asignado, recursos de práctica o lectura, evaluaciones seriadas tipo OSATS y criterios transparentes de logro."),
                card("¿Por qué una calificación aislada de un único adscrito no basta para declarar a un residente «en dificultad»?", "Porque las evaluaciones individuales son vulnerables a sesgo personal; se requiere un patrón documentado y consistente a través de múltiples observadores y casos."),
            ],
            "preguntas": [
                preg(
                    1,
                    "¿Cuál es la conducta que mejor refleja la fase de Briefing del modelo BID antes de una apendicectomía laparoscópica con un R1?",
                    [
                        ("Iniciar la incisión en silencio y explicar errores únicamente cuando aparezca sangrado", False, "Omite la planeación compartida y convierte la enseñanza en corrección reactiva."),
                        ("Acordar antes del lavado uno o dos objetivos específicos —por ejemplo exposición segura de la base apendicular y colocación correcta de clips— verificando preparación previa", True, "Exacto: delimitar 1–2 objetivos observables antes de empezar enfoca tanto al aprendiz como al docente."),
                        ("Solicitar al R1 que memorice doce capítulos de anatomía mientras se coloca la bata", False, "Produce sobrecarga cognitiva imposible de evaluar en un único procedimiento."),
                        ("Prometerle al R1 que realizará el 100 % de la cirugía aunque desconozca los pasos", False, "Compromete la seguridad del paciente y viola la progresión gradual."),
                    ],
                ),
                preg(
                    2,
                    "Al evaluar a un R2 mediante la escala global OSATS, ¿cuál anotación resulta metodológicamente correcta y útil para mejorar su técnica?",
                    [
                        ("«Tiene mal carácter para la cirugía y debería considerar otra especialidad»", False, "Es un ataque subjetivo ajeno a los dominios técnicos de OSATS."),
                        ("«Muy bien, sigue echándole ganas como siempre»", False, "Demasiado vago: no señala conductas concretas que repetir o corregir."),
                        ("«Respeto por los tejidos 2/5: tomó repetidamente la serosa intestinal con pinza cerrada provocando desgarro menor; en el próximo caso usar tracción con pinza atraumática y apoyo de gasa»", True, "Correcto: vincula puntaje numérico con conducta observable precisa y acción de mejora inmediata."),
                        ("«Calificación 5/5 en todo porque me cae bien y trabaja rápido»", False, "La rapidez sin criterio y el sesgo de afinidad invalidan la herramienta OSATS."),
                    ],
                ),
                preg(
                    3,
                    "En la escala Zwisch, un R3 realiza casi toda la disección de una hernia inguinal, toma la mayoría de las decisiones y el docente únicamente brinda confirmación breve en un punto delicado sin tomar el instrumental. ¿A qué nivel corresponde?",
                    [
                        ("Nivel 1: mostrar y contar", False, "En el nivel 1 es el docente quien ejecuta y narra la disección principal."),
                        ("Nivel 2: ayuda activa", False, "En ayuda activa el docente guía continuamente los movimientos y la exposición."),
                        ("Nivel 4: solo supervisión sin guía alguna", False, "Si aún requirió confirmación técnica en un paso delicado, permanece en nivel 3."),
                        ("Nivel 3: ayuda pasiva (passive help)", True, "Exacto: el residente lidera el caso y el docente actúa como respaldo discreto y selectivo."),
                    ],
                ),
                preg(
                    4,
                    "Supervisas a un R3 avanzado en una resección intestinal que habitualmente domina, pero al abrir el abdomen hallas carcinomatosis extensa y adherencias firmes con lesión serosa inminente. ¿Cuál decisión refleja dominio de la escala Zwisch?",
                    [
                        ("Retroceder inmediatamente a Zwisch nivel 1 o 2, asumir control activo de la disección crítica y replantear la estrategia junto con el adscrito", True, "Correcto: la autonomía siempre es dinámica y cede prioridad absoluta a la seguridad del paciente ante complejidad imprevista."),
                        ("Retirarte al cuarto de médicos porque el residente ya es R3", False, "Abandono grave de supervisión ante un escenario de alto riesgo."),
                        ("Exigirle terminar rápido sin ayudarlo para que aprenda a resolver presión", False, "Aumenta de manera injustificada el riesgo de perforación y hemorragia."),
                        ("Esperar a que ocurra una perforación completa antes de intervenir", False, "La intervención docente debe anticipar el daño, nunca esperar a que suceda."),
                    ],
                ),
                preg(
                    5,
                    "Durante el debriefing inmediatamente después de cerrar piel, ¿por qué resulta valioso preguntar primero «¿cómo evalúas tu desempeño en el objetivo pactado?»?",
                    [
                        ("Para ahorrar tiempo y evitar dar retroalimentación docente", False, "La autoevaluación complementa pero nunca sustituye la opinión experta."),
                        ("Para explorar la metacognición del residente y comprobar si reconoce sus aciertos y áreas de mejora antes de añadir la perspectiva docente", True, "Exacto: alinear percepción propia y desempeño real es clave para generar cambio duradero."),
                        ("Para avergonzarlo frente al equipo de anestesiología si se equivocó", False, "Genera bloqueo defensivo y daña la confianza en sala."),
                        ("Para calcular automáticamente el monto de su beca mensual", False, "No guarda relación alguna con la remuneración académica."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál práctica en el cuidado del paciente quirúrgico resulta más adecuada cuando un R1 presenta marcada lentitud y torpeza al realizar nudos intracorpóreos laparoscópicos?",
                    [
                        ("Prohibirle entrar al quirófano durante todo el semestre sin explicación", False, "Medida punitiva desproporcionada que no construye habilidad."),
                        ("Dejarlo intentar durante 50 minutos consecutivos en cada paciente despierto de anestesia local", False, "Prolonga tiempo operatorio e incomodidad sin optimizar el aprendizaje motor."),
                        ("Asignarle sesiones deliberadas en endotrainer con retroalimentación guiada y reevaluar su avance antes de retomar ese paso en paciente vivo", True, "Correcto: la simulación permite repetición segura hasta alcanzar fluidez mínima antes del caso real."),
                        ("Firmar que domina el paso para evitar fricciones en el expediente", False, "Falsificar competencia compromete gravemente la seguridad futura de los pacientes."),
                    ],
                ),
                preg(
                    7,
                    "A mitad del año, cuatro adscritos coinciden de manera independiente en que un R2 comete los mismos errores anatómicos pese a retroalimentación, llega tarde y luce exhausto e irritable. ¿Cuál es el primer paso formal apropiado?",
                    [
                        ("Difundir el problema en una junta abierta con todos los R1 para dar ejemplo", False, "Vulneración grave de confidencialidad y respeto."),
                        ("Expulsarlo de forma inmediata del programa sin entrevista ni evaluación", False, "Carece de debido proceso y pasa por alto causas reversibles."),
                        ("Realizar entrevista confidencial para explorar factores académicos y personales/salud mental, documentar hallazgos objetivos y estructurar un plan formal de remediación escrito junto con enseñanza", True, "Exacto: integra diagnóstico diferencial pedagógico, apoyo humano y metas claras verificables."),
                        ("Ignorar los reportes y confiar en que madurará espontáneamente al llegar a R4", False, "Postergar la intervención perjudica la formación del residente y arriesga pacientes."),
                    ],
                ),
                preg(
                    8,
                    "¿Qué característica distingue a un plan de remediación bien diseñado dentro de una residencia de Cirugía General?",
                    [
                        ("Objetivos vagos («mejorar actitud») sin fecha de cierre", False, "Imposibles de medir o cumplir de manera justa."),
                        ("Ausencia de tutor designado para que el aprendiz sea totalmente autodidacta", False, "Dejarlo solo suele profundizar el rezago."),
                        ("Negación de acceso a evaluaciones intermedias hasta el día del fallo definitivo", False, "Impide ajustar estrategias y vulnera la transparencia académica."),
                        ("Metas observables acotadas en 4–12 semanas, tutor asignado, práctica dirigida, evaluaciones OSATS seriadas y criterios claros de seguimiento confidencial", True, "Correcto: un plan medible, acompañado y transparente ofrece la mejor probabilidad de recuperación real."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Enseñanza bajo presión en una colecistectomía difícil con un R2",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acompañas a un R2 que opera una colecistectomía programada. Antes del lavado te comenta que le cuesta disecar con calma la hoja posterior del triángulo hepatocístico. El tiempo de sala es ajustado. ¿Qué haces?",
                        "opciones": [
                            {"t": "Aplicar Briefing de un minuto: acordar como único objetivo lograr la visión crítica de seguridad con tracción adecuada antes de colocar cualquier clip y revisar brevemente los hallazgos ecográficos", "ok": True, "ir": "n2", "fb": "Excelente inicio BID: acotaste un objetivo preciso, seguro y compatible con la agenda del quirófano."},
                            {"t": "Saltar el briefing para ganar tiempo y corregir sobre la marcha con frases improvisadas", "ok": False, "ir": "n1", "fb": "Pierdes claridad pedagógica y aumentas la tensión durante el paso crítico."},
                            {"t": "Fijar seis objetivos simultáneos incluyendo disección, sutura intracorpórea y redacción de tesis", "ok": False, "ir": "n1", "fb": "Sobrecarga cognitiva innecesaria que sabotea el aprendizaje en sala."},
                        ],
                    },
                    "n2": {
                        "texto": "Al abrir el peritoneo el residente se acelera y acerca la pinza energética muy próxima a un probable conducto accesorio en un plano fibroso más denso de lo previsto. ¿Cómo actúas?",
                        "opciones": [
                            {"t": "Callar y observar hasta que confirme si corta un vaso o un conducto biliar", "ok": False, "ir": "n2", "fb": "Grave error de seguridad: jamás se permite cruzar un plano riesgoso por «dejar aprender»."},
                            {"t": "Pedir con calma detener el movimiento («alto, reevaluemos el plano»), retroceder temporalmente a Zwisch nivel 1–2 para mostrar la referencia anatómica segura y completar la disección protegida", "ok": True, "ir": "n3", "fb": "Criterio sobresaliente: proteges la vía biliar y conviertes una trampa anatómica en una lección inolvidable sin maltrato."},
                            {"t": "Gritar frente al equipo y arrebatar las pinzas insultando su preparación", "ok": False, "ir": "n2", "fb": "Rompe la seguridad psicológica y eleva la tensión de todo el quirófano."},
                        ],
                    },
                    "n3": {
                        "texto": "La cirugía concluye sin lesiones ni sangrado. Mientras cierran piel dispones de tres minutos antes de pasar al siguiente caso. ¿Cómo cierras la experiencia docente?",
                        "opciones": [
                            {"t": "Salir de inmediato diciendo solo «buen trabajo, ahí seguimos»", "ok": False, "ir": "n3", "fb": "Omitir el debriefing borra la consolidación del objetivo pactado."},
                            {"t": "Decir en el pasillo que debe mejorar su actitud sin ejemplos concretos", "ok": False, "ir": "n3", "fb": "Etiqueta imprecisa sin utilidad práctica ni respaldo conductual."},
                            {"t": "Realizar debriefing breve: pedir autoevaluación, destacar su buena tracción inicial, señalar la conducta específica de pausa ante fibrosis y acordar repasar visión crítica y anatomía biliar variante para el siguiente caso", "ok": True, "ir": "fin", "fb": "Cierre perfecto BID/OSATS: refuerzo específico, regla clara y continuidad medible."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia pedagógica. Demostraste dominio integrado de BID, ajuste dinámico Zwisch, retroalimentación observable y protección irrestricta del paciente.",
                    },
                },
            },
            "guias": [
                {"nombre": "Roberts NK et al. — The Briefing, Intraoperative Teaching, Debriefing (BID) Model (J Am Coll Surg)", "anio": 2009, "url": "https://doi.org/10.1016/j.jamcollsurg.2008.10.024"},
                {"nombre": "Martin JA et al. — Objective Structured Assessment of Technical Skill (OSATS) (Br J Surg)", "anio": 1997, "url": "https://doi.org/10.1046/j.1365-2168.1997.02502.x"},
                {"nombre": "DaRosa DA et al. — Theory-Based Model / Zwisch Scale (J Surg Educ)", "anio": 2013, "url": "https://doi.org/10.1016/j.jsurg.2012.07.007"},
                {"nombre": "American College of Surgeons — Surgical Education & Faculty Development", "anio": 2024, "url": "https://www.facs.org/for-medical-professionals/education/programs/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b7-sesiones-cpc-morbimortalidad",
            "numero": 3,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Conducción de sesiones clínico-patológicas y de morbimortalidad",
            "subtitulo": "Transformación sistémica de la M&M frente a la cultura punitiva, selección objetiva Clavien-Dindo >=III, Ishikawa y queso suizo de Reason, sesiones CPC y cierre del ciclo de mejora",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Flujo moderno de M&M 2.0 y CPC: selección objetiva, cronología sin juicio, diagrama de Ishikawa y queso suizo de Reason, discusión diferencial y cierre con auditoría",
            "preguntaInicial": "Como R4 moderas la sesión semanal de morbimortalidad donde se presentará una fuga anastomótica colorrectal con sepsis y reoperación. Dos adscritos comienzan a interrumpir al R2 preguntando «por qué no viste eso antes». ¿Cómo rediriges la sala hacia un análisis sistémico de causas raíz, qué estructura exige una sesión reproducible y cómo aseguras que el acuerdo no muera en la diapositiva final?",
            "resumen": {
                "intro": "La sesión de morbimortalidad (M&M) y la sesión clínico-patológica (CPC) figuran entre las tradiciones educativas más valiosas de la cirugía académica. Sin embargo, cuando derivan en interrogatorios punitivos o en simples lecturas descriptivas de expedientes, pierden todo su potencial transformador. Conducirlas con método sistémico, clima de cultura justa y seguimiento verificable convierte cada evento adverso en protección real para los futuros pacientes.",
                "secciones": [
                    {
                        "titulo": "Propósito sistémico de la M&M frente al modelo punitivo tradicional",
                        "rotulos": [
                            "Crisis de vergüenza y culpa",
                            "Cultura justa en el aula",
                            "Control del sesgo retrospectivo",
                            "Protección confidencial del foro",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b7-svg-sesiones-morbimortalidad",
                            "Estructura moderna de conducción de sesiones de morbimortalidad y sesiones clínico-patológicas orientadas a mejora sistémica y aprendizaje colectivo.",
                        ),
                        "puntos": [
                            "Históricamente, muchas sesiones de morbimortalidad operaron bajo el modelo de «vergüenza y culpa»: el residente se ponía de pie como acusado mientras el auditorio buscaba un fallo personal con la ventaja injusta de conocer ya el desenlace. Ese enfoque oculta información valiosa, incentiva subregistro de complicaciones menores y fomenta silencio defensivo en lugar de mejorar la seguridad hospitalaria.",
                            "La M&M moderna (modelo 2.0) adopta la cultura justa: diferencia claramente entre error humano honesto (desliz o equivocación en un sistema vulnerable), conducta riesgosa (tomar atajos por normalización de desviaciones) y conducta temeraria intencional. Casi todas las complicaciones quirúrgicas surgen de fallas múltiples de comunicación, procesos, fatiga y diseño del entorno que el foro debe desarmar sin perseguir personas.",
                            "El moderador vigila activamente el sesgo retrospectivo (hindsight bias), es decir, la ilusión de que un resultado trágico parecía obvio antes de ocurrir. Una herramienta sencilla consiste en pausar la presentación clínica justo antes de revelar la complicación y preguntar abiertamente al público: «con los signos vitales, exploración y laboratorios disponibles a las seis de la mañana, ¿qué opciones razonables consideraban?». Así se estudia el razonamiento real en condiciones de incertidumbre clínica.",
                            "Para mantener franqueza clínica, la sesión debe celebrarse como espacio protegido de aprendizaje interprofesional, enfocado en hechos y procesos, evitando grabaciones informales o comentarios fuera del aula que alimenten chismes o litigios. Conviene invitar de manera selectiva a enfermería, anestesiología, radiología o terapia intensiva cuando la falla involucró la interfaz entre departamentos.",
                        ],
                        "ejercicio": {
                            "pregunta": "A mitad de la M&M, un médico senior interrumpe diciendo: «es evidente que el R2 fue negligente al no pedir tomografía el día dos». ¿Cuál intervención del moderador R4 reencauza el foro sin faltar al respeto al adscrito?",
                            "respuesta": "Agradeces la observación, recuerdas las reglas del foro y propones examinar los datos exactos disponibles ese día: «analicemos los criterios clínicos y el acceso a imagen esa tarde, así como las alertas de enfermería y la cobertura nocturna, para identificar qué barrera debemos reforzar».",
                        },
                    },
                    {
                        "titulo": "Selección objetiva y clasificación estandarizada de casos",
                        "rotulos": [
                            "Registro completo y no selectivo",
                            "Criterios Clavien-Dindo >=III",
                            "Eventos centinela y cuasi-fallas",
                            "Equilibrio con casos educativos",
                        ],
                        "puntos": [
                            "Diversos estudios comparativos —como el de Hutter frente a bases prospectivas tipo NSQIP— han demostrado que las sesiones tradicionales basadas solo en memoria o reporte voluntario omiten una proporción considerable de complicaciones reales y muertes tardías. El primer pilar de calidad consiste en mantener una bitácora prospectiva semanal actualizada con todos los egresos, reingresos a 30 días, reoperaciones y defunciones.",
                            "La clasificación de Clavien-Dindo aporta un idioma común reproducible para priorizar casos por gravedad terapéutica: grado I (desviaciones menores), grado II (manejo farmacológico o transfusión), grado III (intervención quirúrgica, endoscópica o radiológica, IIIa sin anestesia general y IIIb con ella), grado IV (disfunción orgánica que requiere terapia intensiva) y grado V (fallecimiento). De manera habitual, se auditan sistemáticamente todos los casos grado III o mayores.",
                            "Además de la morbimortalidad grave, conviene incluir periódicamente eventos centinela (error de sitio, cuerpo extraño retenido, muerte inesperada en paciente de bajo riesgo) y cuasi-fallas (near misses): situaciones donde el peligro se detectó milagrosamente antes de dañar al paciente. Estudiar cuasi-fallas aporta el mismo aprendizaje sistémico con cero costo humano y fomenta transparencia.",
                            "Finalmente, equilibrar el programa mensual con algún caso clínico complejo de desenlace exitoso o una complicación rara con rescate ejemplar evita el cinismo y la fatiga emocional del equipo. El auditorio comprueba que la sesión también celebra decisiones acertadas, escalamientos oportunos y buenas prácticas reproducibles por todo el servicio.",
                        ],
                    },
                    {
                        "titulo": "Estructura reproducible de presentación de un caso de morbimortalidad",
                        "rotulos": [
                            "Cronología limpia y sin adjetivos",
                            "Definición clara de la complicación",
                            "Revisión enfocada de evidencia",
                            "Síntesis de lecciones transferibles",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b1-cpc-razonamiento-experto",
                            "Razonamiento clínico experto y secuencial que ordena la presentación cronológica y la discusión diferencial estructurada antes de revelar el diagnóstico definitivo.",
                        ),
                        "puntos": [
                            "La presentación ideal dura entre diez y quince minutos de exposición para reservar al menos la mitad del tiempo a discusión colectiva y planes de acción. Inicia con ficha anonimizada, motivo de consulta, comorbilidades, indicación quirúrgica, hallazgos intraoperatorios y evolución cronológica exacta en horas y fechas, usando exclusivamente datos objetivos sin juicios ni adjetivos como «evolución tórpida inexplicada».",
                            "El ponente identifica explícitamente la complicación principal, la clasifica en Clavien-Dindo y precisa si ocurrió un error evitable, una limitación del paciente o un riesgo inherente conocido del procedimiento. Distinguir entre complicación esperada pese a manejo óptimo y evento prevenible evita paralizar al equipo frente a cirugías de alta complejidad o buscar culpables inexistentes.",
                            "La revisión bibliográfica no consiste en copiar guías enteras ni revisar fisiopatología básica durante veinte diapositivas. Se limita a responder una o dos preguntas clínicas concretas surgidas del caso —por ejemplo, sensibilidad de la proteína reactiva en el día tres posoperatorio para fuga anastomótica o protocolo de profilaxis extendida en cirugía oncológica— citando estudios vigentes y guías de referencia.",
                            "El cierre visual de cada caso expone tres elementos indispensables: factores contribuyentes detectados (nunca nombres propios), lección clínica aplicable al pase de guardia siguiente y propuesta preliminar de mejora para someter a consenso del servicio. Esa plantilla idéntica semana tras semana agiliza la preparación del residente y eleva la calidad intelectual del foro.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un R3 prepara 42 diapositivas para una fuga biliar: 30 repasan embriología hepática y solo una describe los hechos del caso sin plan de acción. ¿Qué corrección inmediata haces como moderador antes de la sesión?",
                            "respuesta": "Recortas la embriología a una sola diapositiva relevante, pides una cronología objetiva limpia con imágenes clave y clasificación Clavien-Dindo, acotas la evidencia a estrategias de prevención y detección precoz, y exiges cerrar con análisis causal y acciones concretas.",
                        },
                    },
                    {
                        "titulo": "Análisis causa raíz: diagrama de Ishikawa y modelo del queso suizo de Reason",
                        "rotulos": [
                            "Categorías de causa raíz",
                            "Diagrama de Ishikawa aplicado",
                            "Barreras fallidas según Reason",
                            "Técnica de los cinco porqués",
                        ],
                        "puntos": [
                            "Un análisis causa raíz (ACR) riguroso rechaza la explicación simplista de «error humano» como punto final y la trata como el comienzo de la investigación. Al preguntar «¿por qué el error fue posible y por qué no lo atrapó el sistema antes de llegar al paciente?», el equipo descubre condiciones latentes corregibles en flujos, alertas, suministros, comunicación y supervisión.",
                            "El diagrama de Ishikawa (espina de pescado) organiza visualmente los factores contribuyentes en seis categorías claras: factores del paciente (severidad clínica y comorbilidades), equipo y comunicación (pase incompleto o gradiente jerárquico), individuo (fatiga o inexperiencia), tarea y protocolos (ausencia de lista de verificación), entorno y recursos (disponibilidad de tomografía o energía avanzada) y factores organizacionales (carga excesiva o cobertura nocturna insuficiente).",
                            "El modelo del queso suizo de James Reason ilustra cómo cada defensa hospitalaria —valoración preoperatoria, profilaxis antibiótica, lista de cirugía segura, pase estructurado y signos de alarma en enfermería— posee pequeñas imperfecciones u «orificios». El daño grave ocurre únicamente cuando las fallas activas en el punto de atención y las condiciones latentes del sistema alinean simultáneamente los agujeros de varias capas defensivas.",
                            "La técnica de los cinco porqués profundiza de forma iterativa desde el síntoma superficial hasta la causa estructural. Si un paciente recibió profilaxis tardía, preguntar repetidamente «por qué» suele revelar que el antibiótico no estaba disponible en el carro del quirófano o que faltaba una alerta automatizada en la pausa quirúrgica, dirigiendo la intervención hacia el proceso real y no hacia un regaño estéril.",
                        ],
                    },
                    {
                        "titulo": "Conducción de sesiones clínico-patológicas (CPC) y razonamiento experto",
                        "rotulos": [
                            "Propósito diferencial de la CPC",
                            "Secuencia sin spoilers diagnósticos",
                            "Explicitación de sesgos cognitivos",
                            "Integración clínico-histológica final",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Herramientas de seguridad del paciente, análisis de causa raíz y análisis modal de fallos aplicables a la discusión estructurada de sesiones de morbimortalidad.",
                        ),
                        "puntos": [
                            "Mientras la M&M se enfoca en seguridad, procesos y eventos adversos, la sesión clínico-patológica (CPC) perfecciona el razonamiento diagnóstico de alto nivel en casos complejos, atípicos o con discordancia entre imagen e histología. Su objetivo no consiste en adivinar una enfermedad rarísima como concurso televisivo, sino en entrenar cómo un experto estructura hipótesis bajo incertidumbre y justifica qué estudios realmente cambian la conducta operatoria.",
                            "Para maximizar el aprendizaje, el moderador mantiene reserva estricta sobre el diagnóstico final hasta el cierre de la discusión. Primero se presenta la historia clínica e imagen en fases escalonadas, pidiendo al residente comentarista construir un diagnóstico diferencial priorizado en tres grupos: causas más frecuentes, entidades graves que no deben omitirse y alternativas raras compatibles con los hallazgos. Este orden evita que el público salte de inmediato a rarezas improbables.",
                            "Durante la deliberación conviene nombrar abiertamente los sesgos cognitivos clásicos que desviaron la sospecha inicial: anclaje prematuro (aferrarse al primer diagnóstico), disponibilidad (sobreestimar el caso reciente de guardia), confirmación (buscar solo datos a favor) y cierre prematuro (dejar de indagar al hallar una explicación parcial). Verbalizar el sesgo en voz alta lo vuelve reconocible y prevenible en futuras guardias nocturnas.",
                            "Finalmente, el patólogo proyecta la macroscopía, microscopía e inmunohistoquímica explicando qué datos clínicos previos correlacionaban con la biología del tumor o proceso inflamatorio. El moderador sintetiza qué pista ignorada pudo modificar el abordaje quirúrgico, por ejemplo evitar una resección radical innecesaria en un linfoma, una tuberculosis peritoneal o un proceso autoinmune simulador de neoplasia maligna.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una CPC sobre una masa cefálica pancreática en un hombre joven con elevación leve de IgG4 y pérdida ponderal, un R2 afirma en el minuto uno «es cáncer de páncreas y hay que hacer Whipple». ¿Cómo conduces la discusión?",
                            "respuesta": "Evitas adelantar la histología, señalas el posible sesgo de anclaje prematuro, pides dividir el diferencial entre neoplasia ductal, pancreatitis autoinmune y linfoma, y discutes qué estudio o biopsia preoperatoria habría evitado una pancreatectomía innecesaria.",
                        },
                    },
                    {
                        "titulo": "Cierre del ciclo de mejora: plan de acción, responsable, fecha y auditoría",
                        "rotulos": [
                            "Jerarquía de fuerza de acciones",
                            "Asignación SMART verificable",
                            "Seguimiento y auditoría periódica",
                            "Memoria institucional del servicio",
                        ],
                        "puntos": [
                            "El defecto más extendido de las sesiones de morbimortalidad es terminar con recomendaciones débiles e imposibles de verificar como «tener más cuidado», «leer más» o «poner atención en el pase». Según la ingeniería de seguridad del paciente, las acciones fuertes modifican el entorno o estandarizan procesos: listas físicas obligatorias, funciones automáticas en expediente, disponibilidad garantizada de insumos, pausas codificadas o cambios en la arquitectura de turnos y escalamientos.",
                            "Cada intervención acordada en la M&M debe redactarse con estructura concreta y verificable: qué cambio específico se implementará, quién es el responsable nominal, en qué fecha límite estará activo y con qué indicador se comprobará su cumplimiento. Por ejemplo: «implementar verificación de lactato y gasto de drenaje en el pase de cirugía abdominal mayor antes del día treinta, auditado semanalmente por la jefatura de residentes y reportado al comité de calidad».",
                            "El ciclo se cierra únicamente cuando el acuerdo regresa a la agenda cuatro a ocho semanas después en un segmento inicial de tres minutos dedicado a «seguimiento de acciones previas». Medir adherencia y desenlaces reales permite distinguir un documento archivado de una mejora viva que realmente redujo retrasos diagnósticos, errores de profilaxis antibiótica, descontrol de glucemia perioperatoria o reingresos evitables.",
                            "Conservar un archivo anonimizado e indexado de aprendizajes clave, diagramas de causa raíz y protocolos actualizados crea memoria institucional que sobrevive al recambio anual de residentes. Así, cada generación hereda las defensas construidas con esfuerzo por la anterior y fortalece una cultura hospitalaria madura en lugar de repetir cíclicamente los mismos tropiezos evitables cada marzo.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa operativa: sesión de morbimortalidad moderna vs. sesión clínico-patológica",
                    "columnas": ["Dimensión", "Morbimortalidad (M&M 2.0)", "Sesión clínico-patológica (CPC)"],
                    "filas": [
                        ["Objetivo central", "Mejorar seguridad y procesos sistémicos", "Entrenar razonamiento diagnóstico experto"],
                        ["Casos seleccionados", "Clavien-Dindo >=III, muertes, centinela, cuasi-fallas", "Dilemas complejos o discordancia imagen-histología"],
                        ["Herramienta nuclear", "Ishikawa, Reason (queso suizo), 5 porqués", "Diferencial priorizado + sesgos cognitivos"],
                        ["Cuidado del moderador", "Evitar culpa y sesgo retrospectivo", "Evitar spoilers y anclaje prematuro"],
                        ["Producto de cierre", "Acción fuerte con responsable, fecha e indicador", "Correlación anatomopatológica y lección diagnóstica"],
                    ],
                },
                "banderas_rojas": [
                    "Convertir la sesión de morbimortalidad en un juicio público punitivo orientado a señalar y avergonzar residentes o enfermería.",
                    "Concluir el análisis causal con la frase «error humano» o «poner más cuidado» sin explorar fallas latentes ni rediseñar procesos.",
                    "Seleccionar casos únicamente de memoria o conveniencia omitiendo complicaciones Clavien-Dindo >=III, reingresos o muertes tardías.",
                    "Revelar el diagnóstico histológico desde la segunda diapositiva en una CPC, anulando el ejercicio real de razonamiento diferencial.",
                    "Cerrar la M&M sin asignar responsable, fecha compromiso ni revisión posterior para comprobar si la mejora realmente se aplicó.",
                ],
                "perlas": [
                    "En M&M, «error humano» es el punto de partida del análisis causal, nunca su conclusión final.",
                    "Las sesiones tradicionales por reporte voluntario omiten complicaciones reales; un registro prospectivo tipo NSQIP corrige ese punto ciego.",
                    "Pausar la historia antes del desenlace desarma el sesgo retrospectivo y permite estudiar decisiones reales bajo incertidumbre.",
                    "Incluir cuasi-fallas (near misses) ofrece el mismo aprendizaje preventivo sin requerir que un paciente sufra daño grave.",
                    "Las acciones fuertes rediseñan flujos, insumos o alertas; las recomendaciones de «poner más cuidado» casi nunca cambian resultados.",
                    "Revisar los acuerdos pendientes durante tres minutos al inicio de cada M&M asegura que la sesión transforme realmente el hospital.",
                ],
            },
            "guion": {
                "entrada": "Una sesión de morbimortalidad puede ser el espacio más temido o el motor más poderoso de seguridad en un hospital. En este tema aprendemos a conducir sesiones de morbimortalidad y sesiones clínico-patológicas con rigor sistémico, clima justo y resultados verificables.",
                "puentes": [
                    "Comenzaremos desmontando el modelo punitivo tradicional para abrazar la cultura justa y neutralizar el sesgo retrospectivo.",
                    "Después definiremos cómo capturar y seleccionar casos de forma objetiva usando Clavien-Dindo >=III, eventos centinela y cuasi-fallas.",
                    "Revisaremos la estructura reproducible de presentación que mantiene el foco en cronología limpia, clasificación y evidencia concreta.",
                    "Aplicaremos dos herramientas esenciales del análisis causa raíz: el diagrama de Ishikawa y el modelo del queso suizo de Reason.",
                    "Pasaremos luego a la conducción de sesiones clínico-patológicas para perfeccionar el razonamiento diferencial y detectar sesgos cognitivos.",
                    "Cerraremos con la pieza que suele olvidarse: acciones fuertes con responsable, fecha límite y auditoría para completar el ciclo de mejora.",
                ],
                "cierre": "Cuando cada sesión de morbimortalidad deja un proceso más seguro y cada CPC deja una mente clínica más afilada, el tiempo del servicio se convierte en vidas protegidas.",
            },
            "tarjetas": [
                card("¿Qué diferencia filosófica separa a la M&M moderna (2.0) del modelo tradicional de «vergüenza y culpa»?", "La M&M moderna analiza fallas latentes del sistema bajo cultura justa para prevenir recurrencias, en lugar de buscar y avergonzar a un individuo como supuesto culpable único."),
                card("¿En qué consiste el sesgo retrospectivo (hindsight bias) durante una sesión de morbimortalidad?", "En la tendencia a percibir un desenlace adverso como obvio o fácilmente evitable una vez que ya se conoce el resultado final, ignorando la incertidumbre real previa."),
                card("Según la clasificación de Clavien-Dindo, ¿a partir de qué grado suelen seleccionarse sistemáticamente las complicaciones quirúrgicas para M&M?", "A partir del grado III (complicación que requiere intervención quirúrgica, endoscópica o radiológica), además de grados IV, V, eventos centinela y cuasi-fallas educativas."),
                card("¿Qué demostró el estudio de Hutter et al. al comparar la M&M tradicional frente al registro sistemático ACS-NSQIP?", "Que la conferencia tradicional basada en reporte voluntario o memoria subestima e identifica menos complicaciones y defunciones reales que un registro prospectivo estandarizado."),
                card("¿Por qué conviene incluir cuasi-fallas (near misses) en la agenda de morbimortalidad?", "Porque revelan exactamente las mismas brechas sistémicas que un evento grave, pero permiten corregirlas oportunamente sin que haya ocurrido daño real al paciente."),
                card("¿Qué seis grandes categorías suelen estructurar el diagrama de Ishikawa en análisis causa raíz quirúrgico?", "Factores del paciente, comunicación y equipo, factores individuales, tarea y protocolos, entorno/recursos y factores organizacionales o institucionales."),
                card("¿Qué representa la alineación de los orificios en el modelo del queso suizo de James Reason?", "El momento en que las fallas activas y las condiciones latentes atraviesan simultáneamente múltiples barreras defensivas fallidas y permiten que el error alcance al paciente."),
                card("¿Qué propósito cumple la técnica de los «cinco porqués» en una investigación de evento adverso?", "Profundizar reiteradamente más allá de la causa superficial o «error humano» hasta identificar la raíz estructural modificable del proceso."),
                card("Durante una sesión clínico-patológica (CPC), ¿en qué momento debe revelarse el diagnóstico histológico definitivo?", "Únicamente al final, después de que el comentarista y el auditorio hayan formulado y justificado su diagnóstico diferencial priorizado con los datos clínicos previos."),
                card("¿Qué es el sesgo cognitivo de anclaje prematuro revisado frecuentemente en sesiones CPC?", "La tendencia a aferrarse a la primera hipótesis diagnóstica planteada pese a la aparición posterior de datos clínicos o de imagen que la contradicen."),
                card("¿Qué diferencia a una acción «fuerte» de mejora frente a una recomendación «débil» al cerrar una M&M?", "Las acciones fuertes rediseñan procesos, estandarizan listas, alertas o disponibilidad de insumos; las débiles apelan solo a buena voluntad («tener más cuidado» o «leer más»)."),
                card("¿Qué cuatro datos obligatorios deben acompañar todo acuerdo de mejora generado en una sesión de morbimortalidad?", "Acción específica medible, responsable nominal designado, fecha límite de implementación e indicador para auditar su cumplimiento en una sesión posterior."),
            ],
            "preguntas": [
                preg(
                    1,
                    "¿Cuál intervención del moderador R4 ayuda mejor a neutralizar el sesgo retrospectivo cuando se discute un fallecimiento posoperatorio en M&M?",
                    [
                        ("Iniciar proyectando en grande la autopsia y preguntar inmediatamente quién tuvo la culpa", False, "Dispara de inmediato el sesgo retrospectivo y cierra la franqueza clínica."),
                        ("Pausar la historia antes de revelar el desenlace y preguntar qué decisiones razonables eran defendibles con la información disponible en ese momento", True, "Exacto: recrea la incertidumbre real y permite evaluar el razonamiento sin juzgar desde el resultado."),
                        ("Omitir los datos vitales y presentar únicamente el resumen final de patología", False, "Impide analizar la trayectoria clínica y las barreras de detección."),
                        ("Solicitar votación a mano alzada para señalar al peor residente del mes", False, "Práctica punitiva destructiva contraria a la cultura justa."),
                    ],
                ),
                preg(
                    2,
                    "De acuerdo con la clasificación de Clavien-Dindo, un paciente posoperado de colon que desarrolla una colección pélvica drenada por radiología intervencionista bajo anestesia local corresponde a:",
                    [
                        ("Grado I", False, "Grado I abarca solo desviaciones menores sin fármacos ni procedimientos invasivos adicionales."),
                        ("Grado II", False, "Grado II incluye antibióticos, nutrición parenteral o transfusiones, no drenaje invasivo."),
                        ("Grado IIIa", True, "Correcto: requiere intervención radiológica/endoscópica/quirúrgica sin anestesia general."),
                        ("Grado IVb", False, "Grado IVb corresponde a falla orgánica múltiple con amenaza vital inmediata."),
                    ],
                ),
                preg(
                    3,
                    "¿Qué hallazgo respalda sustituir la selección informal de casos de M&M por una bitácora prospectiva estandarizada?",
                    [
                        ("La memoria humana captura siempre el 100 % de los reingresos a treinta días", False, "Falso: múltiples estudios demuestran omisiones significativas con reporte informal."),
                        ("Los registros prospectivos sistemáticos no incluyen mortalidad", False, "Sí incluyen mortalidad y morbilidad con definiciones claras."),
                        ("Solo los casos exitosos deben revisarse en educación quirúrgica", False, "Limitar la revisión a éxitos oculta brechas críticas de seguridad."),
                        ("El reporte voluntario tradicional omite proporción importante de complicaciones reales y eventos tardíos en comparación con registros tipo ACS-NSQIP", True, "Exacto: Hutter et al. demostraron subregistro sustancial en la M&M tradicional frente a auditoría prospectiva."),
                    ],
                ),
                preg(
                    4,
                    "En una fuga anastomótica compleja identificada durante una M&M, ¿qué elemento encaja correctamente en la categoría «entorno y recursos» del diagrama de Ishikawa?",
                    [
                        ("Falta de disponibilidad de tomógrafo contrastado nocturno en fin de semana que retrasó doce horas el diagnóstico", True, "Correcto: es una condición latente organizacional y de recursos modificable mediante rediseño institucional."),
                        ("La edad cronológica del paciente", False, "Corresponde a factores propios del paciente."),
                        ("La alergia medicamentosa registrada al ingreso", False, "Es un factor clínico del paciente."),
                        ("El diagnóstico histológico definitivo de adenocarcinoma", False, "Representa característica biológica de la enfermedad, no entorno hospitalario."),
                    ],
                ),
                preg(
                    5,
                    "Una enfermera detecta que una prescripción nocturna de anticoagulación estaba en dosis diez veces mayor y logra detenerla antes de aplicarla. ¿Cómo se clasifica y si debe discutirse en M&M?",
                    [
                        ("Evento irreversible sin valor educativo", False, "No llegó al paciente, pero revela un riesgo altísimo."),
                        ("Cuasi-falla (near miss): sí conviene discutirla para fortalecer barreras antes de que ocurra daño real", True, "Exacto: estudiar cuasi-fallas aporta aprendizaje sistémico preventivo de altísimo valor."),
                        ("Complicación Clavien-Dindo grado V", False, "Grado V significa fallecimiento del paciente."),
                        ("Asunto estrictamente confidencial que no debe mencionarse jamás", False, "Ocultar cuasi-fallas garantiza que el defecto del sistema volverá a aparecer."),
                    ],
                ),
                preg(
                    6,
                    "Según el modelo del queso suizo de Reason, ¿por qué se produce un evento adverso catastrófico en un hospital quirúrgico?",
                    [
                        ("Porque un solo residente tuvo mala suerte sin ningún otro factor involucrado", False, "El modelo demuestra precisamente que casi nunca existe una única causa aislada."),
                        ("Porque los protocolos escritos son infalibles en cualquier contexto", False, "Toda barrera humana o técnica posee vulnerabilidades potenciales."),
                        ("Porque las fallas activas y condiciones latentes alinean simultáneamente los «agujeros» de múltiples barreras defensivas", True, "Correcto: cuando varias capas de protección fallan de forma concurrente, el peligro alcanza al paciente."),
                        ("Porque el cirujano omitió usar bata de cierto color", False, "No representa el principio estructural descrito por Reason."),
                    ],
                ),
                preg(
                    7,
                    "En una sesión clínico-patológica (CPC), el caso presenta una masa retroperitoneal que resultó ser linfoma tras sospecharse inicialmente sarcoma. ¿Qué conducta maximiza el aprendizaje del auditorio?",
                    [
                        ("Proyectar la palabra «linfoma» en el título de la invitación", False, "Arruina el razonamiento clínico bajo incertidumbre."),
                        ("Saltar la discusión clínica y mostrar únicamente cinco cortes histológicos", False, "Desaprovecha la correlación entre pistas clínicas y patología."),
                        ("Evitar mencionar el sesgo de anclaje si el diagnóstico inicial falló", False, "Identificar los sesgos cognitivos es precisamente uno de los fines de la CPC."),
                        ("Presentar los datos por fases, exigir diferencial priorizado (frecuente/grave/raro), explicitar posibles sesgos cognitivos y correlacionar al final con la histología", True, "Exacto: entrena el pensamiento diagnóstico estructurado y previene cirugías innecesarias."),
                    ],
                ),
                preg(
                    8,
                    "Al finalizar una M&M sobre infección de sitio quirúrgico por profilaxis tardía, ¿cuál plan de acción refleja mayor fuerza sistémica y trazabilidad?",
                    [
                        ("«Todos los residentes se comprometen a estar más atentos»", False, "Acción débil, subjetiva e imposible de auditar."),
                        ("«Leer un capítulo adicional de antibióticos en casa»", False, "No corrige la falla logística en sala de operaciones."),
                        ("«Culpar al servicio de farmacia sin asignar tareas conjuntas»", False, "Solo traslada culpa sin resolver el retraso."),
                        ("«Ubicar dosis de cefazolina en el botiquín de anestesia e incluir verificación de hora en la pausa quirúrgica OMS; responsable: jefatura de quirófano y R4; plazo: 30 días; auditoría de adherencia semanal»", True, "Correcto: rediseña el flujo real con responsable nominal, fecha límite e indicador auditable."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Moderación de una M&M difícil tras una sepsis abdominal tardía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Presentarás y moderarás el caso de una fuga anastomótica detectada con 18 horas de retraso el fin de semana (Clavien-Dindo IIIb/IVa). Antes de la sesión, el ponente trae diapositivas donde solo dice «faltó criterio del guardia». ¿Qué ajustas?",
                        "opciones": [
                            {"t": "Reescribir la presentación con cronología objetiva sin juicios, clasificación Clavien-Dindo, pausa previa al desenlace, diagrama de Ishikawa y revisión focalizada de alerta temprana de fuga", "ok": True, "ir": "n2", "fb": "Preparación impecable: blindas la objetividad del caso y habilitas un verdadero análisis sistémico."},
                            {"t": "Dejar la frase acusatoria para presionar al equipo nocturno", "ok": False, "ir": "n1", "fb": "Fomenta miedo y subregistro sin explicar qué falló realmente en el proceso."},
                            {"t": "Cancelar el caso para no incomodar al servicio", "ok": False, "ir": "n1", "fb": "Los eventos Clavien-Dindo >=III siempre merecen auditoría educativa constructiva."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la sesión se descubre que enfermería registró taquicardia sostenida durante seis horas, pero el protocolo de escalamiento no era claro, faltaba disponibilidad rápida de TC nocturna y el pase de guardia omitió vigilancia dirigida. Un asistente exige sancionar solo al residente. ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Aprobar una sanción individual para cerrar rápido la junta", "ok": False, "ir": "n2", "fb": "Ignora tres barreras sistémicas evidentes y garantiza que la falla se repita con otro residente."},
                            {"t": "Encuadrar el hallazgo con el modelo del queso suizo de Reason y distinguir error humano en sistema vulnerable frente a negligencia, dirigiendo la discusión a fortalecer las tres barreras rotas", "ok": True, "ir": "n3", "fb": "Excelente moderación: mantienes cultura justa sin renunciar al rigor analítico."},
                            {"t": "Culpar únicamente a enfermería para proteger a los cirujanos", "ok": False, "ir": "n2", "fb": "Rompe la colaboración interprofesional e impide una solución integral."},
                        ],
                    },
                    "n3": {
                        "texto": "Quedan cinco minutos para cerrar la sesión. El auditorio asiente diciendo «aprendimos mucho, tendremos más cuidado». ¿Cómo evitas que la reunión termine en discurso vacío?",
                        "opciones": [
                            {"t": "Dar por concluida la junta inmediatamente por falta de tiempo", "ok": False, "ir": "n3", "fb": "Sin acuerdos verificables la M&M no genera ninguna mejora real."},
                            {"t": "Escribir en el pizarrón «leer más sobre fugas» sin responsables ni fechas", "ok": False, "ir": "n3", "fb": "Recomendación débil que no cambia la detección temprana nocturna."},
                            {"t": "Formalizar un plan con responsable, fecha e indicador: criterios objetivos de escalamiento por signos vitales en enfermería, casilla de vigilancia anastomótica en I-PASS y vía preferente de TC ante sospecha, con auditoría de cumplimiento en seis semanas", "ok": True, "ir": "fin", "fb": "Cierre magistral: completas el ciclo de mejora institucional con impacto directo en futuros pacientes."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor de M&M 2.0. Transformaste un evento adverso grave en cambios concretos y auditables sin sacrificar cultura justa ni respeto interprofesional.",
                    },
                },
            },
            "guias": [
                {"nombre": "Dindo D, Demartines N, Clavien PA — Classification of Surgical Complications (Ann Surg)", "anio": 2004, "url": "https://doi.org/10.1097/01.sla.0000133083.54934.ae"},
                {"nombre": "Hutter MM et al. — Traditional Surgical M&M vs. ACS-NSQIP (J Am Coll Surg)", "anio": 2006, "url": "https://doi.org/10.1016/j.jamcollsurg.2006.07.010"},
                {"nombre": "Sacks GD et al. — Morbidity and Mortality Conference 2.0 (Ann Surg)", "anio": 2015, "url": "https://doi.org/10.1097/SLA.0000000000001268"},
                {"nombre": "Gore DC — National Survey of Surgical Morbidity and Mortality Conferences (Am J Surg)", "anio": 2006, "url": "https://doi.org/10.1016/j.amjsurg.2006.01.029"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b7-bienestar-ergonomia-longevidad",
            "numero": 4,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Bienestar, ergonomía y longevidad profesional del cirujano",
            "subtitulo": "Prevención de lesiones musculoesqueléticas en cirugía abierta y laparoscópica, geometría de quirófano, micropausas, síndrome de burnout, salud mental sin estigma y carrera sostenible",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mapa ergonómico y de bienestar del cirujano: postura neutra, monitor 15–30° bajo eje visual, altura de mesa, micropausas de estiramiento, prevención de burnout y apoyo emocional",
            "preguntaInicial": "Tras cuatro años de guardias y largas jornadas laparoscópicas, notas rigidez cervical persistente, parestesias leves en el pulgar derecho al terminar tres casos seguidos y sensación de cinismo hacia pacientes complejos al salir del hospital. ¿Qué ajustes ergonómicos inmediatos transforman tu práctica en quirófano y qué señales de desgaste profesional exigen actuar ahora antes de dañar tu salud y tu carrera?",
            "resumen": {
                "intro": "El cuerpo y la mente del cirujano constituyen sus instrumentos de trabajo más irremplazables, pero suelen ser los últimos en recibir mantenimiento. Al terminar la residencia, la mayoría acumula ya hábitos posturales lesivos y niveles altos de agotamiento crónico. Comprender la biomecánica del quirófano, adoptar micropausas basadas en evidencia, reconocer el síndrome de desgaste profesional sin estigma y diseñar una carrera sostenible permite ejercer cirugía segura durante décadas.",
                "secciones": [
                    {
                        "titulo": "Epidemiología y mecanismos de lesiones musculoesqueléticas en cirugía",
                        "rotulos": [
                            "Prevalencia alarmante en especialistas",
                            "Zonas anatómicas más vulnerables",
                            "Riesgo en cirugía abierta",
                            "Carga específica laparoscópica",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b7-svg-ergonomia-longevidad",
                            "Pilares de la longevidad quirúrgica: epidemiología musculoesquelética, ergonomía geométrica de quirófano, micropausas activas y prevención de burnout.",
                        ),
                        "puntos": [
                            "Las revisiones sistemáticas y metaanálisis —como el publicado por Epstein y colaboradores en JAMA Surgery— revelan que más de dos tercios de los cirujanos e intervencionistas sufren dolor o lesiones musculoesqueléticas relacionadas con el trabajo a lo largo de su carrera. Muchos minimizan los síntomas por cultura estoica, pero la cronicidad conduce a ausentismo, limitación operativa, intervenciones quirúrgicas propias e incluso retiro profesional prematuro.",
                            "Las regiones más afectadas son la columna cervical, la zona lumbar, los hombros, las muñecas y las manos. La contracción muscular isométrica prolongada reduce el flujo sanguíneo capilar local, favorece la acumulación de metabolitos dolorosos y acelera procesos degenerativos discales, tendinopatía del manguito rotador, síndrome del túnel carpiano y neuropatía digital por compresión en los anillos del instrumental.",
                            "En cirugía abierta, el principal agresor biomecánico es la flexión cervical sostenida al mirar hacia abajo dentro de cavidades profundas, agravada por inclinación anterior del tronco cuando la mesa queda demasiado baja y el uso prolongado de lupas con ángulo de declinación insuficiente. A ello se suma el peso acumulativo de frontoluces rígidos y chalecos de plomo mal ajustados sobre la cintura escapular.",
                            "La laparoscopía añade cargas particulares: posturas corporales más estáticas con menor alternancia de peso, abducción excesiva de hombros cuando los trócares o la mesa obligan a elevar los codos, desviación cubital forzada de la muñeca al manipular mangos rectos y compresión continua del pulgar o base del índice. Reconocer estos patrones desde R4 permite revertir años de sobrecarga innecesaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Terminas dos funduplicaturas laparoscópicas seguidas con dolor en trapecios y hormigueo en la cara lateral del pulgar derecho. ¿Qué dos mecanismos ergonómicos explican con mayor probabilidad estos síntomas?",
                            "respuesta": "Mesa quirúrgica o monitor mal posicionados que provocan elevación sostenida de hombros y extensión cervical (dolor en trapecios), junto con empuñadura rígida, mal ángulo del mango o compresión prolongada del nervio radial digital del pulgar dentro del anillo de la pinza.",
                        },
                    },
                    {
                        "titulo": "Ergonomía práctica en quirófano: mesa, monitor, postura neutra e implementos",
                        "rotulos": [
                            "Altura diferenciada de la mesa",
                            "Monitor 15–30° bajo eje visual",
                            "Alineación neutra de cuello y muñecas",
                            "Tapetes, lupas y protección radiológica",
                        ],
                        "puntos": [
                            "La altura correcta de la mesa varía según la vía de abordaje: en cirugía abierta, la superficie de trabajo debe situarse cerca de la altura de los codos (aproximadamente 5 a 10 cm debajo) para mantener hombros relajados y flexión cervical mínima; en laparoscopía, debido a la longitud de las pinzas, conviene bajarla más —entre el nivel del ombligo y los muslos— conservando codos en ángulo cercano a 90–120° y muñecas neutras.",
                            "El monitor principal debe colocarse directamente frente al cirujano en el eje de visión hacia las manos, evitando rotaciones cervicales constantes hacia un lado. Su centro debe ubicarse entre 15 y 30 grados por debajo del plano horizontal de la mirada, imitando el ángulo natural de lectura cómoda, a una distancia aproximada de dos a cuatro pies (según tamaño de pantalla) para disminuir fatiga ocular y cefalea.",
                            "La postura neutra reduce exponencialmente la carga articular: pies separados a la anchura de hombros distribuyendo el peso de forma simétrica, abdomen activado suavemente, orejas alineadas sobre los hombros, brazos pegados al torso sin alzar codos y muñecas rectas alineadas con el antebrazo. Cuando existe gran diferencia de estatura entre cirujano y ayudante, se ajusta la mesa para el operador principal y se proveen tarimas estables al resto.",
                            "Los pequeños aditamentos modifican drásticamente la jornada: tapetes antifatiga y calzado con buen soporte del arco reducen sobrecarga lumbar y retorno venoso deficiente; las lupas quirúrgicas deben poseer ángulo de declinación personalizado para no encorvar el cuello; y en procedimientos guiados por fluoroscopía conviene usar chalecos de plomo de dos piezas (falda y peto) que transfieran peso a la pelvis en lugar de cargarlo únicamente en hombros.",
                        ],
                    },
                    {
                        "titulo": "Micropausas, estiramientos intraoperatorios y mantenimiento físico fuera de sala",
                        "rotulos": [
                            "Evidencia de micropausas activas",
                            "Secuencia breve de 90 segundos",
                            "Mantenimiento de fuerza y movilidad",
                            "Sueño, hidratación y nutrición real",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Equipamiento, postura adecuada y adaptación física del equipo dentro de quirófano preservando esterilidad, movilidad confortable y prevención de fatiga acumulativa.",
                        ),
                        "puntos": [
                            "El estudio multicéntrico publicado por Park, Hallbeck y colaboradores en Annals of Surgery demostró que realizar micropausas intraoperatorias guiadas de apenas 1.5 a 2 minutos con estiramientos específicos —sin romper el campo estéril ni prolongar significativamente la cirugía— disminuye el dolor cervical y lumbar, mejora la función física percibida y eleva el enfoque mental del cirujano durante procedimientos largos.",
                            "Idealmente se programan pausas cada veinte a cuarenta minutos aprovechando transiciones naturales como cambio de sutura o espera de reporte patológico. La secuencia básica incluye retracción cervical suave («doble mentón»), rotación lenta de hombros hacia atrás, extensión torácica breve, apertura y cierre de dedos con estiramiento de antebrazos y elevación alternada de talones para reactivar la bomba muscular gemelar.",
                            "La longevidad quirúrgica exige preparación física similar a la de un atleta de resistencia: entrenamiento de fuerza dos a tres veces por semana enfocado en zona media (core), espalda alta, estabilizadores escapulares y musculatura glútea contrarresta el encorvamiento ocupacional. Añadir movilidad de cadera y estiramiento de flexores de muñeca previene tendinopatías dolorosas cuando el volumen quirúrgico aumenta en la práctica independiente.",
                            "El autocuidado fisiológico básico sigue siendo el cimiento ignorado en muchas residencias: hidratarse antes y entre cirugías (evitando jornadas enteras de ocho horas en ayuno hídrico), planear comidas reales ricas en proteína y fibra en lugar de solo café y ultraprocesados, y proteger la higiene del sueño cuando no existe guardia. Sin descanso neuronal suficiente, la ergonomía física pierde parte de su efecto protector.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colectomía laparoscópica de cuatro horas, el cirujano sénior dice que «parar dos minutos para estirar es perder el tiempo». ¿Qué argumento basado en evidencia respondes con respeto?",
                            "respuesta": "Señalas que el estudio multicéntrico de Park y Hallbeck en Annals of Surgery documentó que micropausas de 90–120 segundos en transiciones naturales sin romper esterilidad no alargan la cirugía y reducen fatiga física y errores atencionales al final del caso.",
                        },
                    },
                    {
                        "titulo": "Síndrome de desgaste profesional (burnout): reconocimiento y repercusiones",
                        "rotulos": [
                            "Tríada clásica de Maslach",
                            "Vínculo demostrado con errores",
                            "Señales sutiles de alarma",
                            "Causas estructurales vs. individuales",
                        ],
                        "puntos": [
                            "El burnout o desgaste profesional es un síndrome ocupacional crónico caracterizado por tres dimensiones: agotamiento emocional (sensación persistente de vaciamiento físico y psíquico), despersonalización o cinismo (distancia afectiva fría, trato mecánico o irritabilidad hacia pacientes y compañeros) y baja realización personal (percepción de ineficacia profesional pese al esfuerzo invertido). No es un defecto de carácter ni falta de vocación.",
                            "Existe relación directa entre burnout y seguridad del paciente. El estudio clásico de Shanafelt y colaboradores en Annals of Surgery demostró que el desgaste emocional y la despersonalización se asocian de manera significativa e independiente con un aumento de errores médicos autorreportados, además de incrementar depresión, ideación suicida, abandono de la profesión y deterioro de relaciones familiares.",
                            "En el residente quirúrgico R4 suelen manifestarse señales precoces que pasan inadvertidas: cinismo creciente en pases de guardia, dificultad para disfrutar logros quirúrgicos importantes, insomnio de conciliación, sensación de embotamiento tras eventos adversos, aislamiento social progresivo o uso creciente de alcohol u otras sustancias para desconectar al terminar el turno.",
                            "Aunque el autocuidado individual resulta valioso, la literatura actual enfatiza que la mayor parte del burnout nace de factores sistémicos: carga excesiva de tareas administrativas redundantes, falta de autonomía horaria, cultura jerárquica hostil, insuficiencia crónica de insumos y ausencia de reconocimiento genuino. Abordarlo eficazmente requiere tanto estrategias personales como rediseño institucional de flujos y horarios.",
                        ],
                    },
                    {
                        "titulo": "Salud mental sin estigma, líneas de apoyo y cuidado tras eventos adversos",
                        "rotulos": [
                            "Romper el silencio del cirujano",
                            "Diferenciar estrés, ansiedad y depresión",
                            "Impacto de la segunda víctima",
                            "Rutas reales de ayuda confidencial",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-equidad-genero-helsinki",
                            "Entorno clínico ético, respetuoso y protector de la dignidad humana, la equidad y el acceso sin estigmatización al cuidado de la salud del personal sanitario.",
                        ),
                        "puntos": [
                            "En medicina persiste el estigma infundado de que pedir atención psicológica o psiquiátrica equivale a debilidad o incapacidad para operar. Como R4 próximo a egresar, normalizar el cuidado de la salud mental salva vidas: consultar a un profesional ante sufrimiento persistente refleja responsabilidad clínica comparable a atenderse una fractura o una arritmia propia, y protege el juicio operatorio de quien atiende pacientes graves.",
                            "No todo malestar responde únicamente a cansancio físico. Es crucial distinguir el estrés transitorio normal tras una guardia compleja frente a trastornos establecidos —ansiedad generalizada, depresión mayor, trastorno de estrés postraumático tras eventos violentos o abuso de sustancias— que requieren valoración clínica formal, psicoterapia basada en evidencia y, cuando esté indicado, tratamiento farmacológico seguro prescrito con confidencialidad.",
                            "Las complicaciones graves y muertes inesperadas impactan profundamente al equipo quirúrgico (síndrome de la segunda víctima). Sentimientos agudos de culpa, rumiación nocturna y miedo paralizante a volver a entrar al quirófano necesitan acompañamiento estructurado de pares, mentoría compasiva y revisión constructiva del caso; aislarse en silencio multiplica el daño psicológico y precipita abandonos tempranos de la especialidad.",
                            "Todo residente debe conocer antes de necesitarlos los canales confidenciales disponibles: servicios universitarios o hospitalarios de salud mental, programas de apoyo al residente y líneas nacionales de crisis disponibles las veinticuatro horas (en México, la Línea de la Vida 800 911 2000 ofrece orientación psicológica gratuita y confidencial). Reconocer urgencia ante ideación de autolesión obliga a buscar acompañamiento inmediato sin quedar solo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras una hemorragia fatal en quirófano, un R3 confiesa en privado que no logra dormir desde hace dos semanas, teme volver a tomar un bisturí y siente vergüenza de pedir consulta psicológica. ¿Cómo respondes?",
                            "respuesta": "Validas su reacción como respuesta humana normal tras un evento catastrófico (segunda víctima), desactivas el estigma explicando que cuidar la salud mental fortalece la seguridad clínica, ofreces acompañamiento de pares y facilitas acceso confidencial inmediato a apoyo profesional o a la Línea de la Vida.",
                        },
                    },
                    {
                        "titulo": "Factores protectores y equilibrio sostenible vida-carrera por décadas",
                        "rotulos": [
                            "Propósito y valores personales",
                            "Red de apoyo fuera del hospital",
                            "Límites sostenibles al egresar",
                            "Diseño financiero y descanso real",
                        ],
                        "puntos": [
                            "Los cirujanos que conservan vitalidad tras veinte o treinta años de ejercicio comparten factores protectores reconocibles: reconexión periódica con el sentido profundo de la profesión, relaciones sólidas con familia y amistades fuera del hospital, aficiones no médicas que desconectan el cerebro analítico y mentoría mutua con colegas en quienes confiar dudas difíciles sin pose defensiva.",
                            "La transición de R4 a cirujano adscrito conlleva la tentación de aceptar todas las guardias, hospitales y cirugías disponibles para «arrancar rápido». Sin límites explícitos desde el primer año de práctica independiente, la disponibilidad absoluta destruye la salud física, posterga indefinidamente la vida familiar y reproduce voluntariamente un desgaste peor que el de la residencia.",
                            "Construir una carrera sostenible incluye higiene digital (horarios definidos para mensajes no urgentes), delegación administrativa inteligente, vacaciones reales desconectadas con cobertura acordada entre socios de confianza y planeación financiera prudente que libere al cirujano de la presión de operar por necesidad económica en lugar de indicación clínica rigurosa.",
                            "Elegir el ritmo de carrera no es renunciar a la ambición quirúrgica, sino proteger la calidad del desempeño a largo plazo. Un cirujano descansado, físicamente íntegro, bien acompañado y en paz emocional toma mejores decisiones frente a casos complejos, trata con mayor calidez a sus pacientes y disfruta el privilegio extraordinario de ejercer la cirugía durante toda una vida plena.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Lista de ajuste ergonómico y de bienestar antes y durante la cirugía",
                    "columnas": ["Elemento", "Ajuste recomendado", "Beneficio principal"],
                    "filas": [
                        ["Mesa en cirugía abierta", "Cerca de altura de codos (5–10 cm abajo)", "Hombros relajados y mínima flexión cervical"],
                        ["Mesa en laparoscopía", "Nivel ombligo–muslos; codos 90–120°", "Muñecas neutras y sin elevación de trapecios"],
                        ["Monitor laparoscópico", "Frente al eje visual, 15–30° debajo", "Elimina torsión y extensión cervical crónica"],
                        ["Micropausas activas", "90–120 s cada 20–40 min sin romper asepsia", "Reduce dolor y mejora enfoque mental"],
                        ["Prevención de burnout", "Límites, pares, sueño y apoyo sin estigma", "Protege seguridad clínica y longevidad"],
                    ],
                },
                "banderas_rojas": [
                    "Ignorar dolor cervical irradiado, pérdida de fuerza en manos o parestesias digitales persistentes como supuesto «precio normal» de operar.",
                    "Colocar el monitor laparoscópico de lado o por encima del eje horizontal de la mirada durante jornadas prolongadas.",
                    "Normalizar el cinismo, la irritabilidad constante o el aislamiento tras complicaciones graves sin buscar apoyo emocional ni descanso.",
                    "Dejar en soledad a un compañero afectado por un evento adverso grave o con expresiones de desesperanza o autolesión.",
                    "Aceptar al egresar sobrecargas permanentes sin cobertura ni vacaciones reales, sacrificando salud física y decisiones clínicas serenas.",
                ],
                "perlas": [
                    "Más de dos tercios de los cirujanos desarrollan lesiones musculoesqueléticas laborales; prevenirlas desde R4 multiplica décadas de vida operativa.",
                    "En laparoscopía la mesa debe estar más baja que en cirugía abierta para compensar la longitud del instrumental y proteger hombros y muñecas.",
                    "Ubicar el centro del monitor 15–30° bajo el horizonte visual evita la extensión cervical sostenida que detona cefalea y cervicalgia crónica.",
                    "Las micropausas estériles de 90–120 segundos mejoran función física y concentración mental sin prolongar significativamente el tiempo quirúrgico.",
                    "El burnout es un síndrome ocupacional con impacto comprobado sobre errores médicos; no refleja debilidad personal ni falta de vocación.",
                    "Pedir atención profesional de salud mental a tiempo y construir límites saludables al egresar son actos de responsabilidad hacia cada paciente futuro.",
                ],
            },
            "guion": {
                "entrada": "Durante cuatro años entrenamos manos, ojos y criterio para cuidar a los pacientes, pero casi nadie nos enseña a cuidar el cuerpo y la mente que sostendrán esas manos durante treinta años. En este tema revisamos ergonomía práctica en quirófano, prevención de burnout y claves de longevidad profesional.",
                "puentes": [
                    "Empezaremos revisando la elevada prevalencia de lesiones musculoesqueléticas y por qué la cirugía abierta y laparoscópica castigan regiones específicas.",
                    "A continuación ajustaremos la geometría exacta de la mesa, el monitor, las muñecas, los tapetes y las lupas o chalecos de plomo.",
                    "Luego integraremos las micropausas intraoperatorias demostradas en estudios multicéntricos junto con preparación física e hidratación reales.",
                    "Pasaremos al reconocimiento temprano del burnout, su tríada clásica y su vínculo directo con errores médicos y abandono profesional.",
                    "Hablaremos con claridad y sin estigma de salud mental, síndrome de segunda víctima y líneas confidenciales de apoyo disponibles.",
                    "Cerraremos con los factores protectores y los límites sostenibles que transforman una residencia exigente en una carrera quirúrgica plena y duradera.",
                ],
                "cierre": "Tu salud física y emocional no es un lujo ajeno a la excelencia quirúrgica: es la condición indispensable para que sigas operando con precisión, serenidad y compasión durante toda tu vida profesional.",
            },
            "tarjetas": [
                card("¿Qué hallazgo epidemiológico principal reportó Epstein et al. (JAMA Surgery 2018) sobre lesiones musculoesqueléticas en cirujanos?", "Que más de dos tercios de los cirujanos e intervencionistas presentan dolor o lesiones musculoesqueléticas laborales, predominando cuello, región lumbar, hombro y muñeca."),
                card("¿A qué altura relativa conviene situar la mesa quirúrgica durante una cirugía laparoscópica frente a una abierta?", "En laparoscopía debe colocarse más baja (nivel ombligo–muslos) para compensar el largo del instrumental y mantener codos entre 90–120° y muñecas neutras; en abierta, cerca del nivel de los codos."),
                card("¿Cuál es la posición angular y horizontal recomendada del monitor principal en laparoscopía?", "Directamente frente al eje visual del cirujano (sin torsión cervical) y con su centro 15 a 30 grados por debajo del plano horizontal de la mirada."),
                card("¿Qué ventaja biomecánica ofrece un chaleco de plomo de dos piezas (falda y peto) durante procedimientos guiados por fluoroscopía?", "Distribuye parte sustancial del peso sobre la pelvis en lugar de cargarlo únicamente en hombros y columna cervical."),
                card("¿Qué demostró el estudio multicéntrico de Park y Hallbeck (Annals of Surgery 2017) sobre las micropausas intraoperatorias?", "Que pausas guiadas de 1.5 a 2 minutos con estiramientos específicos sin romper esterilidad reducen dolor físico y mejoran enfoque mental sin prolongar de manera relevante la cirugía."),
                card("¿Qué músculos conviene fortalecer prioritariamente fuera del quirófano para prevenir dolor laboral en cirugía?", "Zona media (core), espalda alta, estabilizadores escapulares y glúteos, complementados con movilidad de cadera y estiramiento de flexores de muñeca."),
                card("¿Cuáles son las tres dimensiones clásicas que definen el síndrome de burnout ocupacional?", "Agotamiento emocional, despersonalización o cinismo hacia pacientes y colegas, y sensación de baja realización personal."),
                card("¿Qué relación documentó Shanafelt et al. (Annals of Surgery 2010) entre burnout y seguridad clínica en cirujanos?", "Que el agotamiento emocional y la despersonalización se asocian significativamente con mayor probabilidad de errores médicos mayores autorreportados."),
                card("¿Por qué el abordaje moderno del burnout no debe limitarse únicamente a yoga o resiliencia individual?", "Porque sus causas principales suelen ser sistémicas: sobrecarga administrativa, falta de autonomía, cultura jerárquica hostil y déficit de recursos."),
                card("¿Qué distingue la fatiga normal posguardia de una depresión o ansiedad que requiere valoración profesional?", "La persistencia durante semanas de tristeza, anhedonia, insomnio severo, desesperanza, irritabilidad extrema o afectación funcional incluso tras descansar."),
                card("¿Qué línea nacional gratuita y confidencial de apoyo emocional opera las 24 horas en México?", "La Línea de la Vida (800 911 2000), además de los servicios universitarios o hospitalarios confidenciales de salud mental."),
                card("¿Qué riesgo frecuente aparece durante el primer año de práctica independiente tras egresar de R4?", "Aceptar sobrecargas ilimitadas de guardias y hospitales sin descansos ni coberturas, precipitando burnout más severo que durante la residencia."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Durante una colecistectomía laparoscópica prolongada, observas que el residente eleva constantemente ambos hombros y dobla las muñecas hacia arriba para accionar el portaagujas. ¿Cuál es la corrección ergonómica principal?",
                    [
                        ("Subir aún más la mesa quirúrgica para acercar el abdomen al rostro", False, "Aumentaría la elevación de hombros y agravaría la tensión en trapecios y muñecas."),
                        ("Bajar la mesa quirúrgica (nivel ombligo–muslos o usar tarima para el cirujano) de modo que los codos queden relajados entre 90–120° y las muñecas en posición neutra", True, "Correcto: bajar la mesa compensa la longitud de los instrumentos laparoscópicos y restaura postura neutra."),
                        ("Colocar el monitor dos metros atrás y en el techo", False, "Provocaría extensión cervical sostenida y fatiga visual."),
                        ("Pedirle que sostenga la pinza apretando con máxima fuerza todo el tiempo", False, "Dispara neuropatía digital y tendinitis por compresión."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la ubicación óptima del monitor laparoscópico para proteger la columna cervical del cirujano principal?",
                    [
                        ("A 90 grados a la izquierda y a nivel de la frente", False, "Obliga a torsión y extensión cervical simultáneas altamente lesivas."),
                        ("Detrás de la cabeza del anestesiólogo sin ajuste angular", False, "Fuerza giro del tronco y sobreesfuerzo visual."),
                        ("Alineado directamente frente al cirujano con el centro 15–30° por debajo del plano horizontal de la mirada", True, "Exacto: imita la mirada natural de lectura cómoda reduciendo tensión cervical y fatiga ocular."),
                        ("Inclinado hacia el techo con el borde inferior a nivel del cuello", False, "Exige extensión cervical prolongada durante todo el caso."),
                    ],
                ),
                preg(
                    3,
                    "Respecto a las micropausas intraoperatorias evaluadas en el estudio multicéntrico de Park y Hallbeck, ¿cuál afirmación es correcta?",
                    [
                        ("Obligan a quitarse bata y guantes estériles cada diez minutos", False, "Se ejecutan sin romper la esterilidad en el mismo sitio quirúrgico."),
                        ("Duplican el tiempo operatorio total de cualquier cirugía abdominal", False, "El estudio demostró que no prolongan significativamente la duración operatoria."),
                        ("Resultan inútiles comparadas con esperar hasta terminar un caso de ocho horas", False, "La contracción estática continua empeora dolor y fatiga mental mucho más que pausas breves frecuentes."),
                        ("Pausas guiadas de 1.5–2 minutos con estiramientos específicos reducen molestias musculoesqueléticas y mejoran la concentración mental", True, "Exacto: intervención breve, segura y de gran impacto acumulado."),
                    ],
                ),
                preg(
                    4,
                    "Un cirujano debe realizar varios procedimientos largos con fluoroscopía semanal. ¿Qué medida reduce mejor la sobrecarga axial sobre sus hombros y columna?",
                    [
                        ("Usar chaleco de plomo de una pieza lo más pesado y holgado posible", False, "Concentra la carga sobre hombros y aumenta cizallamiento lumbar."),
                        ("Utilizar chaleco de plomo de dos piezas (falda y peto) bien ajustado que transfiera peso a la pelvis y retirarlo en cuanto cese la exposición", True, "Correcto: redistribuir carga hacia la pelvis disminuye fatiga cervical, torácica y de cintura escapular."),
                        ("Mantener puesto el delantal durante el pase de visita vespertino", False, "Añade carga ortopédica innecesaria fuera de radiación."),
                        ("Encorvar la espalda alta para equilibrar el peso del peto", False, "Agrava la cifosis postural y el riesgo discal."),
                    ],
                ),
                preg(
                    5,
                    "Un compañero R4 que antes era empático ahora habla de los pacientes como «la hernia de la 6», se siente vacío cada mañana y duda de su propia capacidad pese a operar bien. ¿Qué síndrome sospechas prioritariamente?",
                    [
                        ("Síndrome de desgaste profesional (burnout), al coexistir agotamiento emocional, despersonalización y baja realización personal", True, "Exacto: cumple las tres dimensiones clásicas y requiere intervención temprana."),
                        ("Incompetencia técnica irreversible que obliga a suspender la titulación", False, "Falso: es un cuadro ocupacional frecuente y tratable, no falta de capacidad."),
                        ("Simple falta de lectura sobre fisiología biliar", False, "No explica el agotamiento ni el cinismo afectivo."),
                        ("Adaptación saludable esperada de todo cirujano maduro", False, "Normalizar el cinismo daña tanto al médico como a los pacientes."),
                    ],
                ),
                preg(
                    6,
                    "Según la evidencia de Shanafelt y colaboradores sobre cirujanos, ¿por qué las instituciones deben priorizar la prevención del burnout como un tema de seguridad clínica?",
                    [
                        ("Porque únicamente mejora el color de los uniformes quirúrgicos", False, "Irrelevante."),
                        ("Porque el burnout se asocia con incremento significativo de errores médicos autorreportados, menor calidad asistencial y abandono profesional", True, "Exacto: proteger la salud del cirujano protege directamente la seguridad de los pacientes."),
                        ("Porque el burnout desaparece automáticamente al cobrar el primer honorario privado", False, "Al contrario, la práctica privada sin límites puede intensificarlo."),
                        ("Porque solo afecta a residentes de primer año y jamás a adscritos", False, "Afecta a especialistas en todas las etapas de la carrera."),
                    ],
                ),
                preg(
                    7,
                    "Tras una complicación fatal inesperada, un colega expresa culpa intensa, insomnio y comenta que «no sirve para vivir así». ¿Qué respuesta es segura y ética?",
                    [
                        ("Decirle que duerma una siesta y que no vuelva a hablar del tema por su reputación", False, "Lo deja aislado frente a un posible riesgo vital."),
                        ("Publicar su situación emocional en el grupo general para pedir solidaridad", False, "Vulnera gravemente su confidencialidad."),
                        ("Acompañarlo en persona, escuchar sin minimizar, no dejarlo solo si existe riesgo de autolesión y facilitar acceso inmediato a apoyo profesional confidencial (hospitalario o Línea de la Vida 800 911 2000)", True, "Exacto: combina cuidado humano, evaluación de seguridad y canalización profesional oportuna."),
                        ("Reírse del comentario para restar dramatismo a la guardia", False, "Minimizar señales de crisis emocional puede tener consecuencias fatales."),
                    ],
                ),
                preg(
                    8,
                    "¿Qué estrategia durante el primer año tras egresar de Cirugía General protege mejor la longevidad profesional sin sacrificar calidad médica?",
                    [
                        ("Aceptar guardias simultáneas en cuatro hospitales siete días a la semana", False, "Conduce rápidamente a fatiga crónica, errores y ruptura familiar."),
                        ("Rechazar toda actualización continua para ahorrar energía", False, "Deteriora la competencia clínica a corto plazo."),
                        ("Cortar contacto con amistades y familia durante cinco años", False, "Elimina los principales factores protectores frente al burnout."),
                        ("Establecer límites horarios razonables, cobertura cruzada con colegas de confianza para descansos reales, hábitos físicos sostenibles y planeación financiera prudente", True, "Correcto: sostenibilidad física, emocional y financiera garantiza décadas de práctica de alto nivel."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Prevención de lesión laboral y burnout en la recta final de R4",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "En los últimos tres meses de R4 encadenas cirugías laparoscópicas largas con mesa alta para el ayudante más alto y monitor lateral. Presentas cervicalgia diaria y hormigueo ocasional en la mano dominante. ¿Qué decides?",
                        "opciones": [
                            {"t": "Ajustar de inmediato la altura de la mesa a tu postura neutra (dando tarima al ayudante), alinear el monitor 15–30° debajo del eje visual, incorporar micropausas estériles de 90 s y valorar ergonomía de pinzas/calzado", "ok": True, "ir": "n2", "fb": "Acción preventiva acertada: eliminas la causa biomecánica antes de desarrollar lesión discal o tendinosa crónica."},
                            {"t": "Tomar analgésicos diarios durante años sin modificar nunca la postura en sala", "ok": False, "ir": "n1", "fb": "Enmascara el daño estructural progresivo mientras persiste la agresión diaria."},
                            {"t": "Asumir que todo buen cirujano debe tolerar dolor neuropático como prueba de vocación", "ok": False, "ir": "n1", "fb": "Mito peligroso responsable de lesiones crónicas y retiros prematuros."},
                        ],
                    },
                    "n2": {
                        "texto": "Además, notas que un colega R4 presenta cinismo persistente, insomnio y agotamiento extremo tras una reoperación compleja con desenlace adverso. ¿Cómo intervienes?",
                        "opciones": [
                            {"t": "Evitar hablar con él porque los cirujanos deben resolver solos sus emociones", "ok": False, "ir": "n2", "fb": "El aislamiento tras un evento adverso agrava el síndrome de segunda víctima y el riesgo de crisis."},
                            {"t": "Conversar en privado con empatía, validar que el desgaste es real y frecuente, acompañar sin juzgar y ofrecer canales confidenciales de salud mental y apoyo entre pares", "ok": True, "ir": "n3", "fb": "Intervención humana y madura: rompes el estigma y conectas con ayuda profesional oportuna."},
                            {"t": "Bromear frente al equipo sobre su sensibilidad en el pase de visita", "ok": False, "ir": "n2", "fb": "Refuerza estigma dañino y puede agravar la descompensación emocional."},
                        ],
                    },
                    "n3": {
                        "texto": "Al egresar recibes dos ofertas: una saturada de guardias sin cobertura que duplica tus ingresos iniciales y otra con volumen quirúrgico sólido, grupo colaborativo, vacaciones pactadas y crecimiento gradual. ¿Cuál criterio guía una carrera longeva?",
                        "opciones": [
                            {"t": "Elegir la sobrecarga extrema indefinida sin plan de relevo ni descanso", "ok": False, "ir": "n3", "fb": "Incrementa drásticamente burnout, errores clínicos y lesiones musculoesqueléticas."},
                            {"t": "Abandonar toda actividad quirúrgica por temor a cansarse algún día", "ok": False, "ir": "n3", "fb": "Reacción extrema innecesaria cuando existen modelos de práctica sostenibles."},
                            {"t": "Priorizar el modelo sostenible con respaldo de socios, límites explícitos, actualización continua y espacio para salud física y vida personal, protegiendo tu desempeño por décadas", "ok": True, "ir": "fin", "fb": "Decisión de sabiduría profesional: equilibras éxito clínico, bienestar duradero y seguridad de tus pacientes."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con visión de largo plazo. Protegiste tu columna y tus manos en quirófano, combatiste el estigma de salud mental y diseñaste una carrera quirúrgica sostenible.",
                    },
                },
            },
            "guias": [
                {"nombre": "Epstein S et al. — Work-Related Musculoskeletal Disorders Among Surgeons (JAMA Surg)", "anio": 2018, "url": "https://doi.org/10.1001/jamasurg.2017.4947"},
                {"nombre": "Park AE, Hallbeck MS et al. — Intraoperative Micro Breaks With Targeted Stretching (Ann Surg)", "anio": 2017, "url": "https://doi.org/10.1097/SLA.0000000000001665"},
                {"nombre": "American College of Surgeons — Surgical Ergonomics Hub", "anio": 2024, "url": "https://www.facs.org/quality-programs/education/surgical-ergonomics/"},
                {"nombre": "Shanafelt TD et al. — Burnout and Medical Errors Among American Surgeons (Ann Surg)", "anio": 2010, "url": "https://doi.org/10.1097/SLA.0b013e3181bfdab3"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b7-certificacion-cmcg-proyeccion",
            "numero": 5,
            "anio": "R4",
            "bloque": 7,
            "titulo": "Certificación y proyección profesional",
            "subtitulo": "Preparación integral ante el CMCG y vigencia quinquenal CONACEM, trámites DGP y PUEM/CIFRHS en México, elección de subespecialidad vs. práctica general, mentoría y carrera ética",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Hoja de ruta de egreso en México: examen CMCG escrito y oral/clínico, recertificación quinquenal, cédula DGP y PUEM/CIFRHS, elección de subespecialidad y marca médica ética",
            "preguntaInicial": "Te faltan nueve meses para concluir R4: debes validar tu bitácora quirúrgica y tesis, prepararte para certificarte ante el Consejo Mexicano de Cirugía General, tramitar tu diploma y cédula de especialidad ante la DGP y decidir si concursas por una subespecialidad o construyes una práctica general sólida en tu estado. ¿En qué orden ejecutas cada paso para llegar listo sin improvisaciones ni trámites atrasados?",
            "resumen": {
                "intro": "Concluir la residencia en Cirugía General representa simultáneamente un cierre académico y el lanzamiento de una vida profesional autónoma. Obtener la certificación del Consejo Mexicano de Cirugía General (CMCG), completar en regla la documentación regulatoria en México y elegir con lucidez entre subespecialidad, alta especialidad o práctica general de alto nivel evita tropiezos administrativos y cimienta una trayectoria respetable, ética y satisfactoria.",
                "secciones": [
                    {
                        "titulo": "Preparación integral para el examen de certificación del CMCG",
                        "rotulos": [
                            "Estructura evaluativa en dos componentes",
                            "Plan de estudio espaciado",
                            "Simulacros escritos y orales",
                            "Dominio técnico y templanza",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b7-svg-certificacion-cmcg",
                            "Ruta estratégica de egreso y proyección profesional: examen y vigencia CMCG, trámites oficiales DGP/PUEM, decisión de subespecialidad y construcción ética de carrera.",
                        ),
                        "puntos": [
                            "La certificación del Consejo Mexicano de Cirugía General (CMCG), avalado por el Comité Normativo Nacional de Consejos de Especialidades Médicas (CONACEM), acredita ante la sociedad, hospitales y autoridades que el especialista posee conocimientos, juicio clínico y competencia vigentes. Históricamente evalúa un componente escrito o en línea de conocimientos amplios (opción múltiple y modalidades adaptativas según convocatoria) y un componente práctico o de discusión estructurada de casos clínicos.",
                            "La preparación más sólida comienza seis a nueve meses antes del examen mediante repetición espaciada en lugar de atracones las últimas tres semanas. Conviene mapear el temario completo —abdomen agudo, trauma, pared, biliar/páncreas, esófago-estómago, colorrectal, mama, endocrino, vascular básico, cuidados críticos y perioperatorios— dedicando sesiones diarias breves de lectura activa con tarjetas y bancos de preguntas razonadas.",
                            "Para el componente escrito, realizar simulacros cronometrados completos entrena resistencia mental, lectura precisa de enunciados negativos («excepto», «menos probable») y manejo sereno del reloj sin cambiar compulsivamente respuestas iniciales. Para los casos clínicos orales o estructurados, resulta decisivo practicar en voz alta con otro residente o mentor usando un guion mental ordenado: reanimación inicial, diagnóstico diferencial, estudios prioritarios, indicación quirúrgica exacta, pasos clave y manejo de complicaciones.",
                            "Es indispensable revisar con anticipación la convocatoria vigente publicada exclusivamente en el portal oficial del CMCG (fechas, sede o lineamientos de supervisión remota con doble dispositivo y cámara, documentos probatorios, fotografías exactas y cotejo minucioso de nombre completo con acentos). Un descuido administrativo o técnico el día del examen puede postergar innecesariamente tu certificación por todo un ciclo.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un caso clínico oral te plantean un choque hemorrágico posoperatorio y conoces bien la fisiopatología, pero empiezas hablando desordenadamente sobre suturas. ¿Cómo recuperas estructura en diez segundos?",
                            "respuesta": "Pausas, respiras y retomas secuencia de cirujano seguro: primero estabilidad hemodinámica y reanimación/transfusión masiva, segundo diagnóstico diferencial inmediato y laboratorio/imagen pertinente, tercero indicación y táctica de reexploración o rescate, y cuarto prevención de recurrencia y comunicación familiar.",
                        },
                    },
                    {
                        "titulo": "Vigencia y recertificación quinquenal ante CMCG y CONACEM",
                        "rotulos": [
                            "Vigencia oficial de cinco años",
                            "Vía curricular por puntos",
                            "Vía de recertificación por examen",
                            "Archivo digital continuo",
                        ],
                        "puntos": [
                            "El certificado emitido por el CMCG mantiene una vigencia oficial de cinco años a partir de la fecha indicada en el diploma. Conforme al marco legal mexicano aplicable a especialidades médicas, los procedimientos y la práctica profesional especializada demandan mantener certificación vigente verificable ante hospitales públicos y privados, aseguradoras, instituciones académicas y el padrón público de CONACEM.",
                            "La vía ordinaria para renovar la certificación al cumplir el quinquenio consiste en la recertificación curricular por puntos de educación médica continua. Estos créditos se acumulan mediante labor asistencial comprobada en unidades certificadas, asistencia o ponencias en congresos nacionales e internacionales avalados, cursos de actualización, docencia universitaria, publicación de artículos indexados, dirección de tesis y actividades colegiadas dentro de los cinco años vigentes.",
                            "Cuando un especialista no reúne el puntaje mínimo dentro del periodo quinquenal —o deja vencer la fecha límite de renovación— la alternativa reglamentaria pasa a ser la recertificación mediante examen según la convocatoria oficial vigente. Por ello, esperar al último mes del quinto año para reunir cinco años de diplomas representa una fuente clásica y completamente evitable de estrés administrativo y riesgo laboral.",
                            "El hábito profesional más rentable desde el día uno como adscrito es abrir una carpeta digital organizada por año y cargar progresivamente cada constancia en la plataforma continua del consejo. Verificar anualmente el puntaje acumulado, revisar el estado del padrón y confirmar la fecha exacta de vencimiento convierte la recertificación quinquenal en un trámite fluido, predecible y sin sobresaltos.",
                        ],
                    },
                    {
                        "titulo": "Normativa y trámites de egreso en México: DGP, PUEM/CIFRHS y bitácora",
                        "rotulos": [
                            "Cumplimiento PUEM y CIFRHS",
                            "Tesis defendida y bitácora firmada",
                            "Cédula de especialidad ante DGP",
                            "Seguro y afiliaciones iniciales",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Acompañamiento docente, validación de competencias clínicas y revisión de bitácora académica durante la transición final hacia la certificación y el egreso.",
                        ),
                        "puntos": [
                            "Para egresar legalmente de una residencia avalada en México es indispensable cumplir en tiempo y forma los requisitos académicos del programa universitario correspondiente (como el PUEM de la UNAM u otro aval reconocido) y la normativa federal coordinada con CIFRHS y la NOM-001-SSA-2023. Entre ellos destacan rotaciones completas, evaluaciones anuales aprobadas, idioma si aplica y constancias de término expedidas por la sede hospitalaria.",
                            "La tesis de especialidad y la bitácora quirúrgica documentada no deben dejarse para la última quincena de febrero. Contar con protocolo registrado, base de datos depurada, aprobación de sinodales y defensa programada con meses de holgura evita retenes administrativos; de igual modo, una bitácora firmada periódicamente con diagnósticos, procedimientos y rol (ayudante o cirujano) respalda tanto el CMCG como futuras plazas hospitalarias o entrevistas de subespecialidad.",
                            "Una vez obtenido el diploma institucional y universitario de especialidad —emitido de forma electrónica por la universidad—, se gestiona el registro del diploma y la expedición de la cédula profesional de especialidad ante la Dirección General de Profesiones (DGP) de la SEP mediante el portal oficial gob.mx/cedulaprofesional y SIREP, requiriendo CURP, firma electrónica avanzada (e.firma vigente del SAT) y pago de derechos.",
                            "Antes de iniciar el primer empleo o práctica privada conviene completar un paquete regulatorio básico: alta o actualización fiscal ante el SAT, aviso o licencia sanitaria aplicable según consultorio, póliza vigente de seguro de responsabilidad civil profesional para cirugía, registro en los comités de credenciales de los hospitales donde operarás y resguardo digital de todos tus documentos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llegas al primer día de marzo sin haber renovado tu e.firma vencida del SAT y aún te faltan firmas del profesor titular en treinta cirugías de tu bitácora. ¿Qué impacto real genera este descuido?",
                            "respuesta": "Retrasa en cadena la obtención de la cédula de especialidad ante la DGP, frena tu credencialización hospitalaria, la contratación en plazas públicas o privadas y la integración completa del expediente requerido para certificación o ingreso a subespecialidad.",
                        },
                    },
                    {
                        "titulo": "Subespecialidad, alta especialidad o práctica general de alto nivel",
                        "rotulos": [
                            "Panorama de subespecialidades",
                            "Valor de la cirugía general sólida",
                            "Criterios objetivos de elección",
                            "Años de formación y mercado real",
                        ],
                        "puntos": [
                            "Cirugía General abre un abanico amplio de rutas formativas: subespecialidades reconocidas como cirugía oncológica, vascular y angiología, plástica y reconstructiva, pediátrica, cardiotorácica o coloproctología; y cursos de alta especialidad como cirugía hepatopancreatobiliar (HPB), bariátrica y metabólica, trauma y cuidados críticos, trasplante abdominal, pared abdominal compleja o cirugía mínimamente invasiva y robótica.",
                            "Conviene desmitificar el prejuicio de que un cirujano general sin subespecialidad vale menos. En gran parte de México —tanto en hospitales regionales como en centros privados metropolitanos— existe alta demanda de cirujanos generales completos capaces de resolver con excelencia abdomen agudo, pared abdominal, vía biliar, trauma, patología digestiva y endocrina frecuente, sosteniendo equipos de urgencias y manteniendo un volumen saludable.",
                            "Una decisión madura pondera cinco variables concretas: afinidad diaria real por el tipo de patología y estilo de vida (por ejemplo guardias de trauma o trasplante frente a agenda electiva oncológica o plástica), mercado laboral y saturación en la ciudad donde deseas vivir, disponibilidad real de infraestructura hospitalaria, costo de oportunidad económico de dos a tres años más de formación y existencia de mentores éticos en la sede elegida.",
                            "Es igual de válido decidir ingresar directamente a subespecialidad en marzo que trabajar un año como cirujano general adscrito para consolidar confianza, ahorrar, conocer de cerca qué disfrutas operar y postular después con mayor claridad. Elegir por presión de compañeros o prestigio aparente suele traducirse en frustración profesional años más tarde.",
                        ],
                    },
                    {
                        "titulo": "Mentoría profesional, redes académicas y transición a la autonomía",
                        "rotulos": [
                            "Tres perfiles complementarios de mentor",
                            "Construcción gradual de equipo quirúrgico",
                            "Primeros cien casos en autonomía",
                            "Colaboración frente a competencia",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Marco médico-legal, seguridad documental y responsabilidad profesional en México indispensables al iniciar el ejercicio quirúrgico autónomo.",
                        ),
                        "puntos": [
                            "Nadie crece en aislamiento absoluto. Al salir de R4 resulta sumamente valioso contar con al menos tres tipos de mentores: un mentor técnico al cual consultar por mensaje o teléfono un plano difícil antes o durante un caso complejo, un mentor académico o de carrera que oriente decisiones de plaza y subespecialidad, y un mentor de vida que ayude a preservar equilibrio, integridad y valores fuera del quirófano.",
                            "Durante los primeros cien casos como cirujano independiente, la prudencia vale oro. Seleccionar adecuadamente indicaciones, estudiar cada tomografía personalmente la víspera, invitar a un colega con más experiencia en casos límite y no dudar en pedir ayuda intraoperatoria cuando un plano no convence protege al paciente y fortalece tu reputación clínica mucho más que aparentar infalibilidad.",
                            "Integrarse activamente a asociaciones quirúrgicas regionales y nacionales, grupos académicos de estudio y comités hospitalarios de morbimortalidad multiplica oportunidades de aprendizaje, referencias clínicas y respaldo mutuo. La mayoría de los pacientes complejos llegan por recomendación honesta de colegas que conocen tu rigor diagnóstico, tu disponibilidad responsable y tu disposición real para colaborar sin ego.",
                            "Cultivar un equipo estable —anestesiólogo de confianza, enfermería quirúrgica experta y médicos de especialidades afines como gastroenterología, radiología intervencionista u oncología— eleva notablemente tus desenlaces y reduce la carga mental diaria. Tratar con respeto, puntualidad y transparencia financiera a cada integrante consolida lealtades duraderas que sostienen el crecimiento ético de toda la práctica.",
                        ],
                        "ejercicio": {
                            "pregunta": "En tu segundo mes como cirujano adscrito te refieren una hernia ventral gigante recidivante con pérdida parcial de domicilio, patología en la que solo participaste dos veces como ayudante en R4. ¿Qué conducta refleja madurez y mentoría?",
                            "respuesta": "Evitas operar solo por orgullo o urgencia económica; comentas el caso con tu mentor técnico o cirujano experto en pared abdominal para decidir optimización preoperatoria y co-cirugía supervisada, o refieres al paciente a un centro de alta experiencia si supera los recursos locales.",
                        },
                    },
                    {
                        "titulo": "Construcción ética de marca médica, comunicación y desarrollo de carrera",
                        "rotulos": [
                            "Reputación antes que publicidad",
                            "Ética en redes y privacidad",
                            "Relación transparente con pacientes",
                            "Visión a cinco y diez años",
                        ],
                        "puntos": [
                            "En cirugía, la marca personal más sólida no nace de eslóganes comerciales ni de prometer resultados garantizados, sino de cuatro pilares constantes: competencia clínica verificable, trato humano respetuoso, disponibilidad responsable para el seguimiento posoperatorio y honestidad absoluta sobre riesgos, alternativas y costos. Un paciente bien informado que se siente acompañado se convierte en el mejor embajador de tu consulta.",
                            "Si decides comunicar temas educativos en plataformas digitales, hazlo bajo estricto apego legal y bioético: nunca exhibas imágenes identificables ni datos sensibles de pacientes sin consentimiento informado escrito y propósito legítimo, evita descalificar a colegas, no prometas curaciones ni «cirugía sin riesgos», verifica la regulación vigente sobre publicidad médica y cita siempre información basada en evidencia.",
                            "Construir una carrera ética también exige rechazar prácticas lesivas como dicotomía (comisiones ocultas por referir), sobreindicación de cirugías innecesarias para cubrir metas económicas o aceptación de incentivos de la industria que distorsionen la elección de insumos. Dormir tranquilo sabiendo que operarías exactamente igual a un familiar tuyo es el activo más valioso de la profesión.",
                            "Finalmente, redacta un plan personal flexible a uno, cinco y diez años que combine metas clínicas (volumen quirúrgico, subespecialidad o certificaciones adicionales), metas académicas (docencia hospitalaria, investigación o ponencias), metas financieras básicas y metas personales de salud y familia. Revisarlo con honestidad una vez al año mantiene el rumbo consciente y coherente con tus valores en lugar de dejarte arrastrar únicamente por la urgencia cotidiana.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Lista de verificación regulatoria y estratégica del egresado de Cirugía General en México",
                    "columnas": ["Hito", "Instancia / Referencia", "Requisito clave", "Momento ideal"],
                    "filas": [
                        ["Tesis y bitácora", "Hospital sede / PUEM / CIFRHS", "Defensa programada y firmas validadas", "6–9 meses antes del egreso"],
                        ["Certificación inicial", "CMCG (aval CONACEM)", "Convocatoria oficial, examen escrito/casos", "Último año R4 / egreso inmediato"],
                        ["Cédula de especialidad", "SEP / DGP (gob.mx)", "Diploma electrónico, CURP, e.firma vigente", "Al expedirse diploma universitario"],
                        ["Recertificación", "CMCG", "Vigencia 5 años; puntos continuos o examen", "Archivo digital desde el año 1"],
                        ["Inicio autónomo", "SAT / Seguro RC / Hospitales", "Alta fiscal, póliza RC y credencialización", "Antes del primer caso independiente"],
                    ],
                },
                "banderas_rojas": [
                    "Postergar la tesis, las firmas de bitácora o la renovación de la e.firma hasta la última semana de febrero.",
                    "Presentar el examen del CMCG solo con lectura pasiva de última hora sin simulacros cronometrados ni práctica verbal de casos clínicos.",
                    "Dejar vencer la certificación quinquenal del CMCG sin haber subido constancias de educación médica continua en la plataforma.",
                    "Elegir una subespecialidad únicamente por presión social o moda sin evaluar mercado regional, estilo de vida ni vocación real.",
                    "Realizar publicidad digital sensacionalista, publicar fotos de pacientes sin consentimiento válido o aceptar prácticas de dicotomía.",
                ],
                "perlas": [
                    "El certificado del CMCG tiene vigencia de cinco años: cargar cada constancia en la plataforma desde el primer año ahorra urgencias al final del quinquenio.",
                    "En casos clínicos orales, el orden mental (estabilidad, diagnóstico, estudio clave, cirugía, complicaciones) proyecta seguridad incluso ante preguntas complejas.",
                    "En México, tramitar oportunamente la cédula de especialidad ante DGP requiere diploma electrónico universitario, CURP y e.firma vigente.",
                    "Una práctica general de alto nivel con excelente juicio en urgencias y patología frecuente es tan valiosa y respetable como cualquier subespecialidad.",
                    "Durante tus primeros cien casos independientes, pedir apoyo temprano a un mentor técnico demuestra madurez clínica y protege tu reputación.",
                    "La mejor estrategia de carrera a largo plazo es operar siempre bajo evidencia, sin comisiones ocultas y con honestidad radical hacia el paciente.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al tema de cierre de toda la residencia de Cirugía General: convertir cuatro años de esfuerzo en una certificación sólida, trámites en regla y una trayectoria profesional brillante y ética. Esta es tu hoja de ruta para cruzar con éxito la línea entre R4 y especialista independiente.",
                "puentes": [
                    "Primero trazaremos una preparación inteligente y espaciada para el examen escrito y de casos clínicos del Consejo Mexicano de Cirugía General.",
                    "Enseguida revisaremos cómo funciona la vigencia quinquenal ante CMCG y CONACEM y cómo acumular puntos sin estrés.",
                    "Aterrizaremos después todos los trámites esenciales en México: PUEM/CIFRHS, bitácora, tesis y cédula de especialidad ante la DGP.",
                    "Luego compararemos con honestidad la elección de subespecialidad o alta especialidad frente a una práctica general de alto nivel.",
                    "Revisaremos el papel decisivo de los mentores, el equipo estable y la prudencia durante los primeros cien casos en autonomía.",
                    "Concluiremos con los principios éticos para construir una marca médica respetable, legal y fiel a tus valores a cinco y diez años.",
                ],
                "cierre": "Egresas de R4 con mucho más que técnica operatoria: llevas criterio, liderazgo, capacidad docente y compromiso ético. Certifícate, cuida tus manos y tu mente, y honra la confianza de cada paciente que se entrega en tus manos.",
            },
            "tarjetas": [
                card("¿Qué organismo avala en México la calidad normativa de los consejos de especialidades médicas, incluido el CMCG?", "CONACEM (Comité Normativo Nacional de Consejos de Especialidades Médicas), que regula y vigila los procesos de certificación y recertificación."),
                card("¿Cuál es la vigencia oficial de la certificación y recertificación emitida por el Consejo Mexicano de Cirugía General (CMCG)?", "Cinco años contados a partir de la fecha establecida en el diploma o constancia vigente."),
                card("¿Cuáles son las dos vías reglamentarias para renovar la vigencia ante el CMCG al cumplir el quinquenio?", "Recertificación curricular por acumulación de puntos de educación médica continua dentro del periodo vigente, o recertificación mediante examen cuando no se alcanzan puntos o venció el plazo."),
                card("¿Con qué anticipación y estrategia se recomienda preparar el examen de certificación del CMCG?", "Con seis a nueve meses de anticipación mediante estudio espaciado, mapeo completo del temario, simulacros cronometrados escritos y práctica oral estructurada de casos clínicos."),
                card("¿Qué secuencia verbal ayuda a sobresalir durante la discusión de un caso clínico oral en certificación?", "Primero reanimación y estabilidad, segundo diagnóstico diferencial priorizado, tercero estudios indispensables, cuarto táctica quirúrgica exacta y quinto manejo de complicaciones."),
                card("¿Qué documento electrónico del SAT resulta indispensable para tramitar la cédula profesional de especialidad en línea ante la DGP?", "La firma electrónica avanzada (e.firma) vigente, junto con CURP, diploma electrónico expedido por la universidad y pago de derechos."),
                card("¿Qué organismo federal de la Secretaría de Educación Pública expide la cédula profesional de especialidad en México?", "La Dirección General de Profesiones (DGP), mediante su portal electrónico oficial (gob.mx/cedulaprofesional y sistema SIREP)."),
                card("¿Por qué conviene mantener firmada y actualizada la bitácora quirúrgica desde mucho antes del egreso de R4?", "Porque documenta volumen y rol real en procedimientos, respalda trámites ante el CMCG y fortalece postulaciones a plazas hospitalarias o concursos de subespecialidad."),
                card("¿Qué cinco variables objetivas deben ponderarse al elegir entre subespecialidad/alta especialidad y práctica general?", "Afinidad diaria y estilo de vida, demanda y saturación regional, disponibilidad de infraestructura hospitalaria, costo de oportunidad de años adicionales y calidad de mentores."),
                card("¿Qué tres perfiles complementarios de mentor resultan clave en los primeros años como especialista independiente?", "Un mentor técnico (dudas operatorias concretas), un mentor académico/de carrera (decisiones estratégicas) y un mentor de vida (equilibrio y valores)."),
                card("¿Qué conducta ética frente a incentivos económicos resulta obligatoria al iniciar una práctica quirúrgica privada?", "Rechazar dicotomía (comisiones ocultas por referencia), evitar sobreindicaciones por metas económicas y elegir insumos únicamente por beneficio clínico comprobado."),
                card("¿Qué requisitos éticos mínimos aplican si un cirujano publica contenido educativo en redes sociales?", "No difundir imágenes ni datos identificables de pacientes sin consentimiento informado escrito, evitar promesas garantizadas o ataques a colegas y basarse siempre en evidencia verificada."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un R4 desea aprobar con solvencia tanto el componente escrito como la discusión de casos clínicos del CMCG. ¿Cuál estrategia de preparación posee mayor respaldo educativo?",
                    [
                        ("Iniciar estudio espaciado 6–9 meses antes con tarjetas, simulacros escritos cronometrados y práctica semanal en voz alta de casos clínicos estructurados", True, "Exacto: combina retención a largo plazo, manejo del tiempo y fluidez de juicio clínico verbal."),
                        ("No abrir ningún libro hasta dos semanas antes para tener todo fresco en la memoria", False, "Los atracones tardíos generan fatiga y olvido rápido bajo presión."),
                        ("Estudiar exclusivamente cirugía hepatopancreatobiliar e ignorar trauma y pared", False, "La certificación evalúa de forma integral toda la Cirugía General."),
                        ("Practicar solo respuestas de memoria sin justificar diagnóstico ni manejo de complicaciones", False, "Falla especialmente en el componente de casos clínicos razonados."),
                    ],
                ),
                preg(
                    2,
                    "Sobre la vigencia y renovación de la certificación ante el Consejo Mexicano de Cirugía General (CMCG), ¿cuál afirmación es correcta?",
                    [
                        ("Una vez aprobado el examen inicial, el certificado dura de por vida sin ningún trámite adicional", False, "Falso: los consejos avalados por CONACEM exigen vigencia periódica."),
                        ("Tiene vigencia de cinco años; puede renovarse por puntos curriculares documentados dentro del plazo o por examen según convocatoria oficial vigente", True, "Correcto: cargar constancias continuamente facilita enormemente la recertificación por puntos."),
                        ("Caduca cada doce meses y requiere operar obligatoriamente fuera del país", False, "Totalmente incorrecto respecto a la normativa mexicana."),
                        ("Solo los cirujanos académicos universitarios deben recertificarse", False, "Aplica para todo cirujano certificado independientemente de ejercer en sector público o privado."),
                    ],
                ),
                preg(
                    3,
                    "Eres egresado de una especialidad cursada en México y tu universidad ya emitió electrónicamente tu diploma. ¿Cuál requisito personal debes tener vigente para solicitar tu cédula de especialidad en línea ante la DGP?",
                    [
                        ("Licencia de piloto privado", False, "Irrelevante para trámites educativos."),
                        ("Pasaporte europeo válido", False, "No es requisito para registro nacional."),
                        ("CURP y firma electrónica avanzada (e.firma) vigente emitida por el SAT, además del pago de derechos", True, "Correcto: la e.firma permite firmar digitalmente la solicitud de cédula electrónica ante la SEP/DGP."),
                        ("Carta de recomendación de cinco hospitales extranjeros", False, "No forma parte del trámite ante la DGP."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál error administrativo al cierre de R4 bloquea con mayor frecuencia el inicio oportuno de labores formales o concursos de subespecialidad?",
                    [
                        ("Asistir a un congreso regional en noviembre", False, "Al contrario, suma puntos y redes académicas."),
                        ("Respaldar la bitácora en la nube con doble copia", False, "Es una buena práctica preventiva."),
                        ("Actualizar la credencial del colegio estatal de médicos", False, "Resulta favorable para integración gremial."),
                        ("Dejar inconclusas la tesis, las firmas de bitácora quirúrgica y la renovación de e.firma hasta la última semana de febrero", True, "Exacto: estos cuellos de botella detienen diploma, cédula DGP y credencialización hospitalaria."),
                    ],
                ),
                preg(
                    5,
                    "Una residente de R4 ama resolver abdomen agudo, trauma y patología benigna frecuente, desea radicar en una ciudad mediana con déficit de cirujanos generales y busca equilibrio familiar pronto. ¿Qué consejo de carrera es más lucido?",
                    [
                        ("Una práctica general de alto nivel bien equipada es una elección sobresaliente y altamente demandada; solo conviene cursar subespecialidad si existe verdadera vocación y mercado acorde", True, "Exacto: la excelencia clínica no exige subespecializarse por inercia ni presión externa."),
                        ("Cursar obligatoriamente dos subespecialidades consecutivas que no le interesan para ganar prestigio", False, "Incrementa agotamiento y desajuste con su proyecto de vida real."),
                        ("Mudarse sin investigar demanda hospitalaria a una ciudad donde esa plaza ya está saturada", False, "Ignora la viabilidad profesional y económica."),
                        ("Abandonar la certificación porque no buscará alta especialidad", False, "La certificación CMCG es esencial también en la práctica general."),
                    ],
                ),
                preg(
                    6,
                    "En tu quinto caso privado como cirujano independiente enfrentas una vesícula escleroatrófica sumamente compleja con anatomía poco clara en el triángulo de Calot. ¿Qué actitud consolida mejor tu reputación y seguridad?",
                    [
                        ("Continuar disecando agresivamente a toda costa para demostrar que no necesitas ayuda", False, "Expone innecesariamente al paciente a una lesión devastadora de vía biliar."),
                        ("Solicitar apoyo intraoperatorio a un cirujano mentor con mayor experiencia o aplicar una estrategia segura de rescate como colecistectomía subtotal", True, "Correcto: pedir ayuda oportuna y priorizar la seguridad distingue al especialista maduro."),
                        ("Cerrar la piel sin drenar ni informar al paciente sobre el hallazgo", False, "Omite atención definitiva y vulnera la transparencia con el paciente."),
                        ("Culpar inmediatamente a la enfermera instrumentista ante los familiares", False, "Deteriora la ética profesional y la confianza de equipo."),
                    ],
                ),
                preg(
                    7,
                    "Un laboratorio o hospital privado te ofrece una comisión secreta del 15 % por cada paciente que refieras o por elegir una malla más costosa sin ventaja clínica demostrada. ¿Cuál es la respuesta ética?",
                    [
                        ("Aceptarla siempre que no aparezca en el recibo del paciente", False, "Constituye dicotomía oculta grave y conflicto de interés inaceptable."),
                        ("Aceptarla únicamente si otros colegas del hospital también lo hacen", False, "Una práctica común no se convierte por ello en ética ni legal."),
                        ("Rechazar cualquier comisión oculta o incentivo que condicione la indicación clínica y seleccionar insumos basándose exclusivamente en evidencia y beneficio para el paciente", True, "Exacto: protege la integridad profesional y la confianza social en la cirugía."),
                        ("Recomendar la malla más cara para obtener mayor prestigio visual en redes", False, "Antepone apariencia comercial a la medicina basada en valor."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál práctica en redes sociales profesionales cumple simultáneamente con la ética médica y la protección legal de datos?",
                    [
                        ("Publicar fotos de un abdomen abierto con cicatriz y tatuajes identificables diciendo «otro éxito total»", False, "Viola confidencialidad y privacidad aunque no muestre el rostro."),
                        ("Prometer en video «recuperación sin dolor y cero riesgo de complicaciones» para atraer consultas", False, "Publicidad engañosa incompatible con la realidad quirúrgica y la ética."),
                        ("Criticar públicamente con nombre propio el trabajo de un colega de la ciudad", False, "Desprestigia a la profesión y conlleva riesgo legal."),
                        ("Compartir educación médica general basada en evidencia, sin datos ni imágenes identificables de pacientes salvo consentimiento expreso válido, informando siempre riesgos y límites", True, "Correcto: educa con sobriedad, protege la privacidad y fortalece la confianza pública."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Transición estratégica de R4 a cirujano certificado e independiente",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Faltan ocho meses para terminar R4. Tienes la tesis en borrador, 60 cirugías sin firmar en bitácora, la e.firma próxima a vencer y aún no comienzas simulacros del CMCG. ¿Cuál plan de ejecución priorizas?",
                        "opciones": [
                            {"t": "Establecer calendario inmediato: renovar e.firma, cerrar firmas de bitácora y borrador final de tesis este mes, revisar convocatoria oficial del CMCG y arrancar estudio espaciado con simulacros semanales escritos y orales", "ok": True, "ir": "n2", "fb": "Excelente ejecución: eliminas cuellos de botella administrativos mientras construyes dominio sólido para certificación."},
                            {"t": "Esperar hasta febrero para resolver tesis, firmas, e.firma y examen en cuatro semanas", "ok": False, "ir": "n1", "fb": "Garantiza retraso en tu cédula DGP y riesgo elevado de reprobar el examen por improvisación."},
                            {"t": "Dedicar tiempo únicamente a diseñar logotipo y página web dejando pendientes tesis y CMCG", "ok": False, "ir": "n1", "fb": "Sin titulación, cédula ni certificación, ninguna promoción digital tiene sustento legal ni profesional."},
                        ],
                    },
                    "n2": {
                        "texto": "Ya egresado y certificado, dos colegas te sugieren decidir tu siguiente paso: uno presiona para cursar una subespecialidad que no te apasiona «por estatus», y un hospital regional sólido te ofrece plaza con buen volumen de cirugía general y mentoría. ¿Cómo decides?",
                        "opciones": [
                            {"t": "Inscribirte por obligación social en la subespecialidad que no disfrutas", "ok": False, "ir": "n2", "fb": "Alto riesgo de insatisfacción crónica y desgaste en pocos años."},
                            {"t": "Evaluar vocación diaria, estilo de vida, demanda local, mentores e impacto económico; si el hospital regional se alinea con tus valores, aceptar la plaza mientras mantienes educación continua y archivo digital para recertificación", "ok": True, "ir": "n3", "fb": "Criterio maduro: tomas decisiones propias alineadas con tu realidad clínica y personal."},
                            {"t": "Aceptar ambas propuestas al mismo tiempo sin tiempo para descansar ni prepararte", "ok": False, "ir": "n2", "fb": "Plan inviable que deriva en incumplimiento y agotamiento precoz."},
                        ],
                    },
                    "n3": {
                        "texto": "En tu primer año como especialista un conocido te ofrece una estrategia agresiva en redes («garantiza resultados») y una comisión oculta por usar cierto dispositivo. Al mismo tiempo llega tu primer paciente complejo derivado por un colega mentor. ¿Qué camino eliges?",
                        "opciones": [
                            {"t": "Aceptar la comisión oculta para acelerar el pago del consultorio", "ok": False, "ir": "n3", "fb": "Compromete irremediablemente tu integridad ética y tu credibilidad."},
                            {"t": "Publicar casos identificables sin permiso para ganar seguidores rápido", "ok": False, "ir": "n3", "fb": "Expone a los pacientes y te coloca frente a sanciones éticas y legales graves."},
                            {"t": "Rechazar publicidad engañosa y dicotomía, registrar tus constancias para recertificación quinquenal, operar el caso complejo con apoyo colaborativo y construir reputación basada en resultados honestos y acompañamiento humano", "ok": True, "ir": "fin", "fb": "Cierre ejemplar: inauguras una trayectoria quirúrgica íntegra, respetada y duradera."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "¡Felicidades! Has completado el Bloque 7 y la currícula integral de Cirugía General R4: liderazgo justo, docencia estructurada, análisis sistémico, longevidad profesional y certificación ética.",
                    },
                },
            },
            "guias": [
                {"nombre": "Consejo Mexicano de Cirugía General, A.C. (CMCG) — Certificación y recertificación", "anio": 2025, "url": "https://www.cmcgac.org.mx"},
                {"nombre": "CONACEM — Comité Normativo Nacional de Consejos de Especialidades Médicas", "anio": 2025, "url": "https://www.conacem.org.mx"},
                {"nombre": "SEP / Dirección General de Profesiones — Cédula Profesional Electrónica", "anio": 2025, "url": "https://www.gob.mx/cedulaprofesional"},
                {"nombre": "Secretaría de Salud — NOM-001-SSA-2023 (Residencias médicas, DOF)", "anio": 2024, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5720561&fecha=19/03/2024"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(7, build_lessons(), anio="R4")
