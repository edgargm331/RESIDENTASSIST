"""Generador de Cirugía General R4 Bloque 5: Gestión de Quirófano, Calidad y Economía Quirúrgica.
Produce apps/study/galeria/cx-r4-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r4-b5-svg-gestion-quirofano",
        "Gestión estratégica del bloque quirúrgico",
        "KPI operativos · Bloques y sala ACS · Cancelaciones · Flujo y cuellos de botella · Lean/Six Sigma",
        [
            (
                "INDICADORES",
                "Tablero diario de eficiencia quirúrgica",
                "Utilización 75–85 %, FCOTS >=85–90 %, recambio <=25–30 min, horas extra controladas y reducción continua del tiempo muerto entre casos.",
            ),
            (
                "PROGRAMACIÓN",
                "Bloques dinámicos y sala de cirugía aguda",
                "Asignar bloques según demanda histórica real y liberar capacidad no usada. Separar sala ACS protege la agenda electiva y acelera urgencias.",
            ),
            (
                "CANCELACIONES",
                "Valoración previa y prehabilitación multimodal",
                "Meta de cancelación el mismo día <5 %. Revisar ayuno, anticoagulantes, comorbilidades, hemoderivados e insumos críticos 48–72 h antes.",
            ),
            (
                "FLUJO Y LEAN",
                "Eliminación de desperdicios y cuellos de botella",
                "Mapear flujo desde admisión hasta UCPA, UCI y piso. Aplicar Lean/DMAIC para evitar retenciones en recuperación y esperas de camillería.",
            ),
        ],
        nota="Subir la utilización sobre 90 % sin reserva de urgencias dispara horas extra y cancelaciones.",
    )
    write_clinical_svg(
        "cx-r4-b5-svg-calidad-nsqip",
        "Calidad quirúrgica, NSQIP y auditoría clínica",
        "Donabedian · Mortalidad O/E · ISQ · Clavien-Dindo y CCI · ACS NSQIP · Estándares CSG",
        [
            (
                "DONABEDIAN",
                "Estructura, proceso y resultado clínico",
                "Evaluar recursos (equipo/personal), apego a procesos (profilaxis, pausa) y resultados ajustados al riesgo (mortalidad, reingresos, ISQ).",
            ),
            (
                "MORTALIDAD O/E",
                "Razón observada/esperada ajustada al riesgo",
                "O/E <1 indica mejor desempeño del esperado; O/E >1 alerta brechas sistémicas. Separar tasas brutas evita penalizar centros de referencia.",
            ),
            (
                "MORBILIDAD",
                "Clavien-Dindo I–V y el índice continuo CCI",
                "Clavien-Dindo clasifica por intervención requerida (I–V); el CCI (0–100) integra todas las complicaciones del paciente sin sesgo de gravedad.",
            ),
            (
                "NSQIP Y CSG",
                "Registro a 30 días y certificación hospitalaria",
                "ACS NSQIP audita muestras a 30 días con calculadora de riesgo validada. En México, el CSG evalúa calidad y seguridad bajo el modelo MUEC.",
            ),
        ],
        nota="Auditar resultados sin ajuste por riesgo distorsiona la comparación entre hospitales complejos.",
    )
    write_clinical_svg(
        "cx-r4-b5-svg-economia-insumos",
        "Economía de la salud e insumos quirúrgicos",
        "Costos fijos/variables · Costo por minuto · Alto costo · Tarjetas de preferencia · Práctica privada",
        [
            (
                "ESTRUCTURA",
                "Costos fijos, variables y minuto de quirófano",
                "Los fijos (planta, nómina base) dominan el costo total; los variables (desechables, implantes) cambian por caso. Reducir tiempo mejora eficiencia.",
            ),
            (
                "ALTO COSTO",
                "Evaluación crítica de tecnología quirúrgica",
                "Comparar engrapadoras motorizadas, energía avanzada, mallas (sintética vs biológica) y robótica por valor incremental, no solo por novedad.",
            ),
            (
                "ESTANDARIZACIÓN",
                "Tarjetas de preferencia y cero desperdicio",
                "Mantener artículos de uso seguro abiertos y otros en disponibilidad cerrada (hold). Estandarizar reduce apertura innecesaria y mermas.",
            ),
            (
                "PRÁCTICA PRIVADA",
                "Paquetes, aseguradoras y trazabilidad ética",
                "Controlar compras consolidadas y lotes trazables. Negociar honorarios, tabuladores y paquetes quirúrgicos con transparencia y ética médica.",
            ),
        ],
        nota="El costo-efectividad exige medir desenlaces clínicos y estancia frente al gasto incremental.",
    )
    write_clinical_svg(
        "cx-r4-b5-svg-seguridad-cultura-justa",
        "Seguridad del paciente y cultura justa en quirófano",
        "MISP/AESP · Lista OMS · Sitio correcto · Objetos retenidos · Incendio · Crisis · Cultura justa",
        [
            (
                "PAUSA OMS",
                "Entrada, antes de incisión y salida segura",
                "Verificar identidad, sitio marcado, alergias, profilaxis antibiótica, riesgo de sangrado y plan crítico en equipo antes de incidir.",
            ),
            (
                "CONTEO ESTRICTO",
                "Prevención de objetos quirúrgicos retenidos",
                "Contar gasas, compresas, agujas e instrumentos al inicio, antes de cavidad y al cierre. Discrepancia: búsqueda y radiografía obligatoria.",
            ),
            (
                "FUEGO Y CRISIS",
                "Triada de fuego y ayudas cognitivas de crisis",
                "Separar oxidante (O2), ignición y combustible alcohólico seco. Usar listas Stanford/Ariadne en paro intraoperatorio, choque o anafilaxia.",
            ),
            (
                "CULTURA JUSTA",
                "Sistema resiliente frente al castigo ciego",
                "Consolar el error humano inadvertido, entrenar la conducta de riesgo y sancionar solo la conducta temeraria deliberada que ignora seguridad.",
            ),
        ],
        nota="Nunca cerrar una cavidad con conteo discrepante sin búsqueda exhaustiva e imagen confirmatoria.",
    )
    write_clinical_svg(
        "cx-r4-b5-svg-marco-legal-cirujano",
        "Marco médico-legal del cirujano en México",
        "NOM-004-SSA3-2012 · Lex artis · CONAMED · Peritaje · Responsabilidad · LFPDPPP",
        [
            (
                "NOM-004",
                "Expediente clínico completo e inalterable",
                "Notas pre/posoperatoria con conteo, sangrado, hallazgos y firmas; consentimiento informado §10.1. Prohibido tachar o enmendar tardíamente.",
            ),
            (
                "LEX ARTIS",
                "Elementos objetivos de la mala práctica",
                "Se configura cuando coinciden deber de cuidado, incumplimiento de lex artis ad hoc, daño real y nexo causal directo entre ambos.",
            ),
            (
                "CONAMED",
                "Resolución alterna de controversias médicas",
                "Cuatro vías: orientación, gestión inmediata, conciliación con convenio y arbitraje mediante laudo vinculante; además emite dictámenes.",
            ),
            (
                "RESPONSABILIDAD",
                "Civil, administrativa, penal y datos LFPDPPP",
                "Mantener seguro vigente, preparación ante peritaje y resguardo estricto de datos sensibles de salud (aviso de privacidad y derechos ARCO).",
            ),
        ],
        nota="Un expediente completo, contemporáneo y veraz es la principal defensa técnica del cirujano.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b5-gestion-estrategica-departamento",
            "numero": 1,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Gestión estratégica de un departamento de Cirugía General",
            "subtitulo": "Indicadores operativos de quirófano, programación por bloques, sala dedicada de cirugía aguda, prevención de cancelaciones, listas de espera, cuellos de botella y metodología Lean/Six Sigma",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tablero operativo de quirófano (utilización, FCOTS, recambio, horas extra), programación por bloques con sala ACS, prevención de cancelaciones y flujo Lean/Six Sigma",
            "preguntaInicial": "Como jefe de residentes y enlace operativo de Cirugía General detectas que en el último trimestre las salas arrancan tarde el 45 % de los días, se cancelan el 12 % de los casos electivos y el tiempo de recambio supera los 55 minutos: ¿qué indicadores priorizas primero, cómo reestructuras la programación electiva frente a las urgencias y qué herramientas Lean despliegas para recuperar capacidad sin sobreexplotar al equipo?",
            "resumen": {
                "intro": "Dirigir estratégicamente un departamento de Cirugía General trasciende la destreza técnica individual: exige gobernar el bloque quirúrgico como un sistema clínico complejo, interdependiente y de altísimo costo. Para el residente de cuarto año, comprender los indicadores operativos, diseñar una programación equitativa que proteja tanto al paciente electivo como a la urgencia, abatir cancelaciones evitables y deshacer cuellos de botella hospitalarios marca la diferencia entre una operación reactiva saturada y un servicio seguro, predecible y financieramente sostenible.",
                "secciones": [
                    {
                        "titulo": "Indicadores operativos clave del bloque quirúrgico",
                        "rotulos": [
                            "Utilización real de salas",
                            "Inicio puntual FCOTS",
                            "Tiempo de recambio",
                            "Horas extra y tiempo muerto",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b5-svg-gestion-quirofano",
                            "Arquitectura estratégica de gestión de quirófano: indicadores operativos, programación por bloques con sala ACS, prevención de cancelaciones y metodología Lean/Six Sigma.",
                        ),
                        "puntos": [
                            "La utilización de salas mide la proporción del tiempo asignado efectivamente ocupada por procedimientos quirúrgicos, sumando tiempos operativos reales y recambio estandarizado cuando así se define institucionalmente. La franja óptima se sitúa entre 75 y 85 %: por debajo existe capacidad ociosa costosa; por encima de 90 %, la variabilidad natural provoca retrasos en cascada, cancelaciones vespertinas y agotamiento de enfermería y anestesia. Conviene diferenciar utilización ajustada de utilización bruta para evitar sesgos de interpretación entre turnos matutinos y vespertinos.",
                            "El inicio puntual del primer caso del día, conocido como FCOTS por sus siglas en inglés, registra el porcentaje de salas cuyo primer paciente ingresa o recibe incisión a la hora pactada, con tolerancias habituales menores o iguales a cinco minutos. Cuando el primer caso se retrasa 25 minutos, se pierden minutos irrecuperables en el pico de disponibilidad de personal y se empuja toda la jornada hacia horario vespertino. Auditar cada retraso según su causa exacta —paciente, documentación, anestesia, enfermería o cirujano— elimina acusaciones improductivas.",
                            "El tiempo de recambio abarca desde la salida del paciente previo hasta el ingreso del siguiente en la misma sala. En cirugía general estándar se busca un objetivo menor o igual a 25–30 minutos mediante tareas paralelas: limpieza terminal rápida, montaje simultáneo de instrumental y preparación del siguiente enfermo en el área preoperatoria antes de finalizar la sutura previa. Distinguir el recambio en casos limpios frente a cirugías contaminadas o de alta complejidad permite fijar metas realistas y auditar desviaciones con equidad.",
                            "Las horas extra no planeadas y el tiempo muerto intrabloque completan el tablero directivo. El tiempo muerto refleja huecos generados por casos más cortos de lo estimado, ausencias médicas, falta de instrumental o bloqueos administrativos sin estrategia de reasignación. Medir estos cinco indicadores por sala y por cirujano permite sustituir percepciones subjetivas por decisiones basadas en tendencias semanales. Cuando el tablero se revisa en formato de tendencia mensual —y no como dato aislado de un solo día— el departamento detecta patrones estructurales antes de entrar en crisis operativa.",
                        ],
                    },
                    {
                        "titulo": "Programación por bloques y separación de la cirugía aguda",
                        "rotulos": [
                            "Bloques por especialidad",
                            "Reglas de liberación temprana",
                            "Sala dedicada ACS",
                            "Estimación por tiempos reales",
                        ],
                        "puntos": [
                            "La programación por bloques asigna jornadas fijas a servicios o cirujanos con volumen predecible, ofreciendo certidumbre a pacientes y equipo. Sin embargo, el bloque no es un privilegio vitalicio: requiere revisión trimestral con reglas claras de desempeño y ventanas automáticas de liberación, por ejemplo de 7 a 14 días previos, para redistribuir tiempo ocioso a colegas con lista de espera activa.",
                            "La causa más frecuente de desborde vespertino es estimar la duración quirúrgica con intuición en vez de datos históricos. Programar cada intervención empleando la mediana o el percentil 75 de los últimos casos similares del mismo cirujano —ajustada por abordaje laparoscópico o abierto, complejidad y comorbilidad— reduce tanto el tiempo ocioso como las invasiones al turno siguiente.",
                            "Mezclar urgencias no diferibles en salas electivas destruye la puntualidad de todo el hospital. Disponer de una sala dedicada de cirugía aguda o modelo ACS absorbe apendicitis, colecistitis complicadas, perforaciones, infecciones necrotizantes y laparotomías de urgencia sin cancelar cirugías oncológicas ni hernioplastías programadas, acortando el tiempo entre diagnóstico e incisión.",
                            "Cuando el volumen hospitalario no justifica una sala de urgencias las 24 horas, conviene establecer una reserva protegida diaria de horas dentro del tablero matutino o una política explícita de escalonamiento por categorías clínicas: emergencias inmediatas que comprometen vida o extremidad, urgencias de menos de seis horas, urgencias diferibles a 24 horas y casos electivos priorizados por riesgo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hospital de segundo nivel registra utilización matutina de 94 % en cuatro salas compartidas, sin sala de urgencias, con dos cancelaciones diarias por apendicitis o colecistitis urgentes. ¿Cuál es la intervención estructural de mayor impacto?",
                            "respuesta": "Redistribuir la agenda para proteger una franja o sala dedicada de cirugía aguda según volumen histórico, llevar la utilización programada electiva a la banda de 80–85 % y aplicar tiempos quirúrgicos basados en medianas reales del servicio.",
                        },
                    },
                    {
                        "titulo": "Causas evitables de cancelación el día de la cirugía y prehabilitación",
                        "rotulos": [
                            "Auditoría de cancelaciones",
                            "Clínica preoperatoria anticipada",
                            "Verificación de insumos",
                            "Prehabilitación multimodal",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-gestion-indicadores-camas",
                            "Panel integrado de indicadores hospitalarios de ocupación, rotación de camas, estancias y flujo quirúrgico para orientar la gestión estratégica departamental.",
                        ),
                        "puntos": [
                            "Una tasa aceptable de cancelación el día de la cirugía se ubica por debajo del 5 %, aunque muchos hospitales públicos superan el 12 o 15 %. Clasificar rigurosamente cada cancelación entre causas atribuibles al paciente, causas médicas no optimizadas, falta de recursos o fallas administrativas demuestra que entre 60 y 80 % son prevenibles con coordinación anticipada.",
                            "La consulta preoperatoria multidisciplinaria y el pase anestésico idealmente realizados dos a cuatro semanas antes de cirugías mayores eliminan sorpresas evitables: descontrol glucémico severo, hipertensión no tratada, anemia ferropénica corregible, suspensión equivocada de anticoagulantes o antiagregantes y necesidad de valoración cardiológica o neumológica que nunca se tramitó.",
                            "Confirmar la preparación logística 48 a 72 horas antes del procedimiento blinda el día operatorio. La enfermería de programación verifica consentimientos, estudios de imagen actualizados, reserva confirmada de hemoderivados, disponibilidad de terapia intensiva, esterilización completa de cajas especiales, implantes, mallas y equipos de energía, además de reforzar telefónicamente instrucciones de ayuno moderno.",
                            "En cirugía mayor electiva oncológica o de pared abdominal compleja, la prehabilitación multimodal durante cuatro semanas combina ejercicio físico supervisado, optimización nutricional hiperproteica, corrección de anemia, cesación tabáquica y apoyo psicológico. Esta intervención no solo reduce complicaciones y estancia hospitalaria, sino que disminuye descompensaciones agudas previas que motivan suspensiones tardías.",
                        ],
                    },
                    {
                        "titulo": "Gestión de listas de espera y cuellos de botella del flujo hospitalario",
                        "rotulos": [
                            "Priorización clínica justa",
                            "Bloqueo de salida en UCPA",
                            "Coordinación con UCI y piso",
                            "Alta temprana y cirugía ambulatoria",
                        ],
                        "puntos": [
                            "La lista de espera quirúrgica jamás debe administrarse únicamente por orden cronológico de llegada. Una estratificación explícita por gravedad y ventana terapéutica coloca en nivel prioritario a neoplasias agresivas, riesgo inminente de estrangulación herniaria, litiasis complicada recurrente y patología sintomática incapacitante, documentando criterios transparentes y auditablemente equitativos para evitar reclamos institucionales.",
                            "Muchos retrasos aparentes de quirófano en realidad se originan aguas abajo, en lo que se denomina bloqueo de salida. Cuando la unidad de cuidados postanestésicos se llena porque no hay camas libres en hospitalización ni traslados oportunos, los pacientes permanecen retenidos dentro del quirófano con sala y equipo paralizados mientras el siguiente caso espera afuera.",
                            "Sincronizar el egreso hospitalario matutino con el bloque quirúrgico exige reuniones breves diarias de flujo entre cirugía, anestesia, enfermería de recuperación, urgencias y camas. Identificar altas probables desde la tarde anterior, priorizar el egreso temprano en salas de observación y reservar con criterio camas de cuidados intensivos reduce retenciones en recuperación y evita cancelaciones por falta de cama.",
                            "Derivar procedimientos de baja complejidad como hernioplastía inguinal no complicada, colecistectomía selectiva en pacientes ASA I–II, patología anal benigna y biopsias ganglionares hacia unidades de cirugía ambulatoria libera salas de alta tecnología para resecciones complejas, disminuye infecciones nosocomiales y reduce de manera sustancial el costo por episodio quirúrgico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tres salas terminan puntualmente a las 11:00 h, pero el inicio de los siguientes casos se retrasa 70 minutos porque la recuperación está saturada sin camas disponibles en piso. ¿Dónde reside realmente el cuello de botella y cómo lo resuelves?",
                            "respuesta": "Es un bloqueo de salida aguas abajo, no una lentitud del cirujano; se corrige adelantando altas matutinas en piso, creando salas de transición para egresos, agilizando el transporte de camillería y coordinando el pase diario de camas desde la tarde previa.",
                        },
                    },
                    {
                        "titulo": "Metodología Lean y Six Sigma aplicada a procesos quirúrgicos",
                        "rotulos": [
                            "Eliminación de desperdicios Lean",
                            "Ciclo DMAIC de Six Sigma",
                            "Mapeo de flujo de valor",
                            "Gestión visual y reuniones breves",
                        ],
                        "puntos": [
                            "La filosofía Lean busca maximizar el valor percibido por el paciente eliminando desperdicios operativos clásicos como esperas innecesarias, movimientos redundantes para buscar suturas, inventario excesivo en carros quirúrgicos, sobreprocesamiento administrativo y retrabajo por errores en papelería. Cada minuto ahorrado en búsqueda o espera se reinvierte en seguridad clínica y atención directa.",
                            "Six Sigma complementa a Lean al reducir la variabilidad de los procesos mediante el ciclo DMAIC: definir el problema medible, medir la línea basal con datos confiables, analizar causas raíz, implementar mejoras estandarizadas y controlar la sostenibilidad en el tiempo. Mientras Lean acelera el flujo, Six Sigma estabiliza la variabilidad extrema en recambios, retrasos o tasas de infección.",
                            "El mapeo de flujo de valor reúne en una misma mesa a cirujanos, anestesiólogos, instrumentistas, circulantes, camilleros, personal de limpieza y farmacia para trazar cada paso desde que el paciente ingresa al hospital hasta su llegada a piso. Este ejercicio revela tiempos ocultos, cuellos de botella de firma y duplicidad de interrogatorios invisibles desde una sola especialidad.",
                            "La gestión visual transforma las metas en acciones cotidianas: tableros electrónicos en vivo muestran estado de cada sala, retrasos acumulados y causas estandarizadas, acompañados de reuniones de pie de diez minutos al cierre de turno para corregir desviaciones inmediatas. Sin esta gobernanza rutinaria, las mejoras logradas en proyectos aislados suelen diluirse en pocas semanas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras acortar el tiempo de recambio de 52 a 27 minutos mediante tareas paralelas, dos meses después el promedio regresa a 46 minutos. ¿Qué fase de la metodología DMAIC falló y qué medida asegura sostenibilidad?",
                            "respuesta": "Falló la fase de Control; es indispensable instalar indicadores semanales visibles por sala, auditorías aleatorias del flujo estándar, responsables explícitos por turno y retroalimentación inmediata en las reuniones breves multidisciplinarias.",
                        },
                    },
                    {
                        "titulo": "Liderazgo operativo, gobernanza y acreditación hospitalaria",
                        "rotulos": [
                            "Comité de quirófano multidisciplinario",
                            "Cultura de responsabilidad compartida",
                            "Seguridad psicológica y datos",
                            "Alineación con acreditación",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-acreditacion-csg-modelos",
                            "Articulación de los modelos de gestión clínica y evaluación de la calidad del Consejo de Salubridad General con la gobernanza operativa de los servicios quirúrgicos.",
                        ),
                        "puntos": [
                            "El comité ejecutivo de quirófano debe integrar liderazgo médico de cirugía y anestesiología, jefatura de enfermería quirúrgica, central de esterilización, farmacia e ingeniería biomédica con autoridad real para modificar horarios, suspender prácticas inseguras y reasignar bloques. Sin representación de enfermería ni soporte logístico, cualquier acuerdo médico fracasa en la ejecución diaria.",
                            "El liderazgo del cirujano senior y del jefe de residentes se ejerce con el ejemplo: llegar puntualmente al primer caso, respetar tiempos de ayuno y pausas quirúrgicas, completar notas e indicaciones sin demora y resolver discrepancias en privado. El incumplimiento crónico de normas por figuras jerárquicas erosiona instantáneamente la autoridad de todo el comité operativo.",
                            "Los conflictos entre cirujanos por salas prioritarias o casos agregados se arbitran con políticas escritas y transparencia en indicadores, nunca por favoritismos personales. Publicar mensualmente puntajes desagregados de puntualidad, cancelaciones evitables y precisión en duración estimada genera rendición de cuentas constructiva y estimula a todo el departamento a mejorar sus propios estándares.",
                            "Finalmente, la gestión operativa enlaza directamente con los requisitos de certificación hospitalaria y los estándares del Consejo de Salubridad General en México. Mantener trazabilidad de la esterilización, mantenimiento preventivo de máquinas de anestesia y torres laparoscópicas, competencias acreditadas del personal y tableros continuos de calidad convierte el cumplimiento normativo en una consecuencia natural del buen manejo departamental. Invertir además en comunicación asertiva con pacientes y familiares sobre demoras reales reduce drásticamente inconformidades durante días de alta demanda quirúrgica y protege la confianza institucional a largo plazo.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Tablero ejecutivo de indicadores operativos en un bloque quirúrgico",
                    "columnas": ["Indicador", "Definición operativa", "Meta orientativa", "Acción ante desviación"],
                    "filas": [
                        ["Utilización de sala", "Tiempo real ocupado / tiempo asignado", "75–85 %", "Liberar bloques ociosos o añadir capacidad si >90 %"],
                        ["FCOTS (primer caso)", "% primeros casos iniciados en hora pactada", ">=85–90 %", "Auditar retrasos de ingreso, firma y anestesia"],
                        ["Tiempo de recambio", "Salida del paciente previo a entrada del siguiente", "<=25–30 min", "Tareas paralelas de limpieza, montaje y admisión"],
                        ["Cancelación el mismo día", "Casos suspendidos tras publicarse agenda final", "<5 %", "Clínica preoperatoria e inventario 48–72 h antes"],
                        ["Bloqueo de salida UCPA", "Retención en sala por falta de cama destino", "<5 % de casos", "Egresos matutinos y gestión diaria de camas"],
                    ],
                },
                "banderas_rojas": [
                    "Forzar una utilización de salas mayor al 90 % sin reserva para urgencias, generando horas extra crónicas, errores por fatiga y cancelaciones vespertinas.",
                    "Programar duraciones quirúrgicas según estimaciones intuitivas del cirujano en lugar de medianas históricas reales del servicio.",
                    "Mezclar urgencias quirúrgicas no diferibles dentro de salas electivas sin sala dedicada ACS ni reserva horaria protegida.",
                    "Culpar únicamente a enfermería por los recambios lentos sin mapear cuellos de botella en camillería, limpieza, anestesia o falta de camas en recuperación.",
                    "Administrar listas de espera por antigüedad ciega o afinidad personal, postergando patología oncológica o de alto riesgo de complicación aguda.",
                ],
                "perlas": [
                    "La banda óptima de utilización quirúrgica oscila entre 75 y 85 %; superar el 90 % incrementa desbordes y riesgo operativo.",
                    "Un retraso en el primer caso del día comprime toda la jornada y suele ser la causa más rentable de corregir.",
                    "Entre 60 y 80 % de las cancelaciones el día de la cirugía son evitables con clínica preoperatoria y verificación logística 48–72 horas antes.",
                    "Separar la cirugía aguda en una sala dedicada ACS protege el flujo electivo y reduce el tiempo al quirófano en urgencias.",
                    "Lean elimina desperdicios de espera y movimiento; Six Sigma y su ciclo DMAIC reducen la variabilidad y sostienen la mejora con control continuo.",
                    "El bloqueo de salida en UCPA simula ineficiencia de quirófano: resolverlo exige coordinar egresos hospitalarios desde la tarde previa.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el Bloque 5 de Cirugía General R4 asumiendo la visión estratégica de un jefe de servicio. En este tema revisaremos los indicadores operativos de quirófano, la programación por bloques con sala de cirugía aguda, el abatimiento de cancelaciones evitables, los cuellos de botella hospitalarios y la aplicación práctica de Lean y Six Sigma.",
                "puentes": [
                    "Comencemos por el tablero básico: qué miden la utilización, el inicio puntual del primer caso, el recambio, las horas extra y el tiempo muerto.",
                    "Veamos cómo diseñar bloques quirúrgicos justos basados en tiempos reales y por qué una sala dedicada de cirugía aguda blinda la programación electiva.",
                    "Ahora analicemos cómo llevar las cancelaciones el mismo día por debajo del cinco por ciento combinando clínica preoperatoria, logística anticipada y prehabilitación.",
                    "Sigamos el recorrido del paciente aguas abajo para detectar bloqueos de salida en recuperación, UCI y piso, y priorizar listas de espera con equidad.",
                    "Integremos las herramientas de ingeniería de procesos: Lean para suprimir desperdicios y Six Sigma DMAIC para sostener resultados sin recaídas.",
                    "Cerremos con el liderazgo operativo real: gobernanza del comité de quirófano, rendición de cuentas transparente y alineación con acreditación hospitalaria.",
                ],
                "cierre": "Un buen quirófano no corre más rápido improvisando: mide con honestidad, separa lo urgente de lo electivo, prepara cada caso días antes y alinea a todo el hospital alrededor del paciente.",
            },
            "tarjetas": [
                card("¿Cuál es el rango objetivo habitual de utilización de salas quirúrgicas y qué ocurre al superar el 90 %?", "La banda óptima es 75–85 %; superar el 90 % sin colchón de urgencias dispara horas extra, retrasos en cascada, cancelaciones y fatiga del equipo."),
                card("¿Qué mide el indicador FCOTS en la gestión diaria de un bloque quirúrgico?", "El porcentaje de primeros casos del día que ingresan o inician incisión a la hora programada (habitualmente meta >=85–90 % con tolerancia <=5 min)."),
                card("¿Qué estrategia operativa reduce con mayor eficacia el tiempo de recambio entre casos de cirugía general?", "Ejecutar tareas en paralelo: limpieza rápida, apertura estandarizada simultánea de instrumental y preparación anticipada del siguiente paciente antes del cierre previo."),
                card("¿Qué regla evita que la programación por bloques genere capacidad ociosa crónica en un departamento quirúrgico?", "Auditar periódicamente la ocupación real del bloque y aplicar ventanas automáticas de liberación (por ejemplo 7–14 días antes) para reasignar turnos no usados."),
                card("¿Qué dato debe guiar la duración estimada de cada cirugía en la agenda del quirófano?", "La mediana o percentil histórico real de ese procedimiento para ese cirujano y abordaje, evitando estimaciones subjetivas optimistas."),
                card("¿Qué ventaja estructural aporta una sala dedicada de cirugía aguda (ACS) dentro del bloque quirúrgico?", "Absorbe emergencias y urgencias sin interrumpir cirugías electivas u oncológicas, disminuyendo cancelaciones y acortando el tiempo diagnóstico-incisión."),
                card("¿Por debajo de qué porcentaje se busca mantener la tasa de cancelación el día de la cirugía y qué proporción suele ser evitable?", "Meta <5 %; entre 60 y 80 % de las suspensiones son prevenibles mediante valoración preoperatoria anticipada y confirmación logística 48–72 horas antes."),
                card("¿Cómo contribuye la prehabilitación multimodal en cirugía electiva mayor a la eficiencia del departamento?", "Mejora la reserva funcional (ejercicio, nutrición proteica, corrección de anemia, cese de tabaco), reduciendo cancelaciones por descompensación, complicaciones y estancia."),
                card("¿En qué consiste el bloqueo de salida en el flujo quirúrgico hospitalario?", "Es la retención de pacientes recién operados dentro del quirófano o UCPA por falta de camas disponibles en hospitalización o UCI, paralizando el inicio del siguiente caso."),
                card("¿Qué diferencia complementaria existe entre Lean y Six Sigma en la mejora de procesos de quirófano?", "Lean elimina desperdicios y aceleración de flujo (esperas, traslados, inventario); Six Sigma (ciclo DMAIC) reduce la variabilidad y estabiliza el proceso con control continuo."),
                card("¿Por qué suelen revertirse las mejoras de tiempo de recambio pocos meses después de un proyecto DMAIC?", "Porque se descuida la fase de Control: faltan indicadores semanales visibles, auditorías aleatorias del estándar y seguimiento en reuniones breves de turno."),
                card("¿Qué integrantes mínimos necesita un comité ejecutivo de quirófano para implementar cambios sostenibles?", "Cirugía, anestesiología, enfermería quirúrgica, central de esterilización, farmacia e ingeniería biomédica o dirección administrativa con autoridad efectiva."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un departamento de Cirugía General opera al 95 % de utilización programada en horario matutino sin sala dedicada de urgencias y acumula horas extra diarias. ¿Cuál es la interpretación y conducta directiva más acertada?",
                    [
                        ("La sobreutilización mayor al 90 % carece de reserva ante variabilidad y urgencias; conviene ajustar la programación electiva a 80–85 % y crear capacidad protegida para cirugía aguda", True, "Exacto: operar al límite sin colchón de urgencias multiplica retrasos en cascada, cancelaciones vespertinas y costos por tiempo extra."),
                        ("El problema se resuelve únicamente eliminando el conteo de gasas para acelerar cierres", False, "Omitir protocolos críticos de seguridad jamás es una estrategia de eficiencia aceptable y expone al paciente a eventos centinela."),
                        ("Es el desempeño ideal y deben añadirse dos casos electivos extra por sala", False, "Incrementar aún más la carga agravará el agotamiento del personal y elevará las cancelaciones del día siguiente."),
                        ("Debe cancelarse la valoración preoperatoria para liberar personal de enfermería", False, "Suprimir la revisión previa eleva las suspensiones de último minuto y la morbimortalidad perioperatoria."),
                    ],
                ),
                preg(
                    2,
                    "Al auditar un retraso promedio de 38 minutos en el inicio de los primeros casos del día (FCOTS de 52 %), ¿qué intervención ofrece el mayor retorno inmediato?",
                    [
                        ("Programar todos los casos complejos al final del turno vespertino", False, "Desplaza el riesgo hacia horarios con menor disponibilidad de personal y soporte diagnóstico."),
                        ("Estandarizar la llegada previa del paciente, firmas, verificación anestésica y apertura de sala antes de la hora cero con seguimiento visible diario por sala", True, "Correcto: los retrasos del FCOTS suelen originarse en preparación tardía y falta de coordinación previa; resolverlos recupera productividad durante todo el día."),
                        ("Reducir arbitrariamente la dosis de antibiótico profiláctico para ganar cinco minutos", False, "Atenta contra la prevención de infección de sitio quirúrgico sin aportar eficiencia real."),
                        ("Sustituir la lista de verificación OMS por una firma posterior al alta", False, "Viola los estándares de seguridad del paciente y el expediente clínico contemporáneo."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál es la causa más frecuente de invasión al turno vespertino cuando un cirujano programa cuatro colecistectomías y una colectomía en un mismo bloque?",
                    [
                        ("Usar historias clínicas electrónicas en lugar de papel", False, "La digitalización bien implementada agiliza la consulta de estudios y órdenes."),
                        ("Mantener la temperatura ambiental del quirófano dentro de norma", False, "La normotermia previene infecciones y no prolonga el tiempo operatorio."),
                        ("Subestimar sistemáticamente la duración de los casos con intuición en vez de emplear medianas históricas reales por procedimiento y cirujano", True, "Exacto: programar con tiempos irreales oculta la carga verdadera del bloque y desencadena retrasos acumulativos inevitables."),
                        ("Solicitar consentimiento informado por escrito un día antes", False, "Recabar el consentimiento anticipado acelera la entrada a sala y evita cancelaciones."),
                    ],
                ),
                preg(
                    4,
                    "Un hospital presenta una tasa de cancelación el día de la cirugía del 14 %; el análisis revela que la mayoría ocurre por falta de valoración cardiológica, hiperglucemia mayor a 300 mg/dL y ausencia de un engrapador específico. ¿Qué estrategia ataca la raíz del problema?",
                    [
                        ("Sancionar económicamente a los pacientes cuando se cancele la cirugía por falta de insumos", False, "Las fallas de planeación hospitalaria y logística de inventario no son responsabilidad del paciente."),
                        ("Aumentar las listas de espera electivas para sustituir huecos improvisando", False, "Sustituir casos a última hora sin evaluación incrementa el riesgo clínico y el caos administrativo."),
                        ("Implementar una clínica preoperatoria multidisciplinaria anticipada junto con un corte logístico obligatorio 48–72 horas previas que verifique estudios, metas y disponibilidad real de insumos", True, "Correcto: la optimización médica anticipada y la confirmación logística previa abaten la mayoría de las cancelaciones evitables."),
                        ("Operar con hiperglucemia severa sin corregir ni evaluar riesgos perioperatorios", False, "Aumenta de forma inaceptable la infección de sitio quirúrgico y la morbimortalidad."),
                    ],
                ),
                preg(
                    5,
                    "Las salas de cirugía completan suturas con eficiencia, pero el siguiente paciente tarda más de una hora en ingresar porque la UCPA se encuentra saturada sin camas libres en hospitalización. Este fenómeno se conoce como:",
                    [
                        ("Desperdicio de sobreproducción de Lean", False, "Sobreproducción es fabricar o abrir insumos antes o más allá de lo requerido."),
                        ("Efecto de curva de aprendizaje quirúrgica", False, "El retraso ocurre tras concluir la operación por congestión de camas, no por técnica intraoperatoria."),
                        ("Error aleatorio de muestreo NSQIP", False, "El muestreo NSQIP evalúa auditoría de resultados a 30 días, no flujo de camas en vivo."),
                        ("Bloqueo de salida del bloque quirúrgico, cuya solución exige coordinar altas matutinas y gestión de camas desde el día previo", True, "Exacto: cuando el egreso de UCPA hacia piso o UCI se detiene, el quirófano entero se paraliza aguas arriba."),
                    ],
                ),
                preg(
                    6,
                    "Un equipo quirúrgico ejecuta un proyecto para reducir la variabilidad extrema de los tiempos de recambio aplicando el ciclo DMAIC de Six Sigma. ¿Cuál es la secuencia correcta de sus cinco etapas?",
                    [
                        ("Definir, Medir, Analizar, Mejorar (Improve) y Controlar", True, "Exacto: DMAIC estructura la mejora desde la definición cuantitativa y línea basal hasta el análisis causal, cambio y sostenimiento mediante control continuo."),
                        ("Diagnosticar, Multiplicar, Aprobar, Inspeccionar y Cancelar", False, "No corresponde a las fases establecidas de Six Sigma."),
                        ("Dirigir, Motivar, Asignar, Intervenir y Cobrar", False, "Son conceptos generales de administración, no el ciclo técnico DMAIC."),
                        ("Diseñar, Minimizar, Archivar, Imprimir y Certificar", False, "Carece de relación con la metodología estadística DMAIC."),
                    ],
                ),
                preg(
                    7,
                    "Durante la revisión mensual de listas de espera existen tres pacientes con idéntica antigüedad: una hernia umbilical asintomática pequeña, un adenocarcinoma gástrico cT2N0 tras neoadyuvancia y una colecistitis crónica leve estable. ¿Qué criterio de priorización refleja equidad clínica?",
                    [
                        ("Operar primero la hernia umbilical porque tarda menos minutos en quirófano", False, "Optimizar únicamente volumen numérico sin considerar riesgo vital pospone neoplasias potencialmente curables."),
                        ("Elegir al azar para evitar discusiones entre cirujanos", False, "Ignora la ventana oncológica y el gradiente clínico de riesgo."),
                        ("Priorizar el adenocarcinoma gástrico en su ventana posneoadyuvancia conforme a una escala explícita de severidad y urgencia clínica auditable", True, "Correcto: la priorización ética y transparente jerarquiza por riesgo de progresión, morbilidad inminente y ventana terapéutica."),
                        ("Dar preferencia al paciente con mayor insistencia telefónica", False, "Vulnera la justicia distributiva y la objetividad departamental."),
                    ],
                ),
                preg(
                    8,
                    "Respecto al gobierno de un bloque quirúrgico eficiente, ¿qué afirmación sobre los bloques asignados y el liderazgo del comité es verdadera?",
                    [
                        ("Una vez otorgado un bloque a un cirujano, jamás debe modificarse ni medirse su ocupación", False, "La inmovilidad perpetúa capacidad ociosa mientras otros pacientes esperan cirugía oportuna."),
                        ("Los bloques deben revisarse periódicamente con reglas claras de liberación temprana, y el comité debe integrar cirugía, anestesia, enfermería, esterilización y logística con respaldo de datos", True, "Exacto: la transparencia de indicadores y la gobernanza multidisciplinaria permiten reasignar capacidad de forma justa y sostenible."),
                        ("Las decisiones del quirófano corresponden exclusivamente al área contable sin voz de enfermería ni anestesia", False, "Excluir a los equipos clínicos provoca fallas graves de ejecución y seguridad."),
                        ("La metodología Lean recomienda mantener abiertos todos los sets de alta especialidad en cada caso por precaución", False, "Abrir todo genera desperdicio masivo, gasto innecesario y reprocesamiento de esterilización."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Rescate operativo de un bloque quirúrgico congestionado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres jefe de residentes en un hospital de tercer nivel con seis salas matutinas: FCOTS de 48 %, recambio de 56 minutos, cancelaciones del día en 13 % y utilización aparente de 93 % por urgencias intercaladas. ¿Qué haces primero en el comité de quirófano?",
                        "opciones": [
                            {"t": "Exigir verbalmente que todos operen más rápido y sancionar a enfermería por los recambios", "ok": False, "ir": "n1", "fb": "Ineficaz: sin datos ni rediseño del sistema, culpar personas deteriora el clima y no resuelve cuellos de botella."},
                            {"t": "Construir una línea basal objetiva clasificando causas de retraso, cancelación y saturación de UCPA, e instaurar un mapeo de flujo de valor multidisciplinario", "ok": True, "ir": "n2", "fb": "Correcto: el diagnóstico basado en datos (Lean y fase Definir/Medir de DMAIC) revela exactamente dónde se pierde capacidad."},
                            {"t": "Suspender durante un mes toda la cirugía oncológica para bajar la lista de hernias", "ok": False, "ir": "n1", "fb": "Clínicamente inaceptable: viola la priorización por gravedad y compromete supervivencia oncológica."},
                        ],
                    },
                    "n2": {
                        "texto": "El análisis muestra que 65 % de las cancelaciones se deben a descompensación médica no optimizada o falta de insumos, y que dos urgencias diarias desplazan casos electivos. ¿Qué paquete estructural propones?",
                        "opciones": [
                            {"t": "Asignar una sala dedicada de cirugía aguda, ajustar la utilización electiva a 80–85 % con tiempos reales, y crear clínica preoperatoria más verificación logística 48–72 h antes", "ok": True, "ir": "n3", "fb": "Excelente diseño operativo: separa la urgencia, estabiliza la agenda y ataca directamente las causas prevenibles de cancelación."},
                            {"t": "Sobrecargar cada sala al 100 % esperando que alguna cancelación libere espacio", "ok": False, "ir": "n2", "fb": "Aumenta la variabilidad, multiplica horas extra y perpetúa suspensiones vespertinas."},
                            {"t": "Abrir los equipos de energía avanzada y mallas desde la noche anterior en las seis salas", "ok": False, "ir": "n2", "fb": "Riesgo de contaminación estéril y desperdicio económico injustificable."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras ocho semanas el FCOTS sube a 86 % y el recambio baja a 28 minutos, pero en la semana diez detectas un rebote de recambio a 41 minutos por retención en UCPA y relajación del montaje paralelo. ¿Qué acción asegura sostenibilidad?",
                        "opciones": [
                            {"t": "Dar por concluido el proyecto y suspender las mediciones para ahorrar tiempo administrativo", "ok": False, "ir": "n3", "fb": "Sin fase de Control la mejora se desvanece en semanas."},
                            {"t": "Culpabilizar al residente de guardia cada vez que ocurra un atraso en UCPA", "ok": False, "ir": "n3", "fb": "No resuelve el bloqueo de salida de camas ni fortalece el trabajo en equipo."},
                            {"t": "Activar la fase de Control DMAIC: tablero visual semanal, reunión diaria de flujo de camas con altas matutinas y auditoría breve del recambio paralelo", "ok": True, "ir": "fin", "fb": "Brillante cierre directivo: sostienes las ganancias con gobernanza visual, coordinación hospitalaria aguas abajo y mejora continua."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con liderazgo estratégico R4. Diagnosticaste cuellos de botella con datos, separaste la cirugía aguda, blindaste la preparación preoperatoria y aseguraste sostenibilidad bajo DMAIC.",
                    },
                },
            },
            "guias": [
                {"nombre": "IHI — Achieving Hospital-Wide Patient Flow (White Paper)", "anio": 2020, "url": "https://www.ihi.org/"},
                {"nombre": "Consejo de Salubridad General (CSG) — Modelo Único de Evaluación de la Calidad (MUEC)", "anio": 2023, "url": "https://www.gob.mx/csg"},
                {"nombre": "OECD — Health at a Glance & Hospital Performance Indicators", "anio": 2023, "url": "https://www.oecd.org/en/topics/health.html"},
                {"nombre": "AHRQ — Patient Safety and Surgical Flow Resources", "anio": 2024, "url": "https://www.ahrq.gov/patient-safety/index.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b5-indicadores-calidad-nsqip",
            "numero": 2,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Indicadores de calidad quirúrgica y auditoría clínica",
            "subtitulo": "Tríada de Donabedian, mortalidad O/E ajustada por riesgo, reoperaciones, reingresos a 30 días, infección de sitio quirúrgico, Clavien-Dindo, índice CCI, ACS NSQIP y estándares CSG",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Modelo Donabedian (estructura, proceso, resultado), mortalidad O/E, clasificación ISQ, Clavien-Dindo I–V y CCI, auditoría ACS NSQIP y certificación CSG",
            "preguntaInicial": "Tu hospital presenta una mortalidad quirúrgica bruta de 3.2 %, superior al 1.8 % de un hospital comunitario vecino; sin embargo, operas tumores avanzados, pacientes sépticos y traslados críticos: ¿cómo evalúas objetivamente si la calidad real del servicio está por encima o por debajo de lo esperado y qué registro estandarizado propones para convertir datos en mejoras medibles?",
            "resumen": {
                "intro": "Medir la calidad en cirugía exige rigor metodológico para distinguir el azar y la complejidad del paciente de verdaderas fallas del sistema. Un departamento maduro sustituye las cifras anecdóticas por indicadores ajustados por riesgo, clasificaciones universales de complicaciones y auditoría prospectiva comparable con pares internacionales. Dominar el modelo de Donabedian, la razón mortalidad observada/esperada, la escala Clavien-Dindo, el Comprehensive Complication Index y los principios de programas como ACS NSQIP capacita al residente senior para liderar la mejora continua con evidencia objetiva.",
                "secciones": [
                    {
                        "titulo": "Tríada de Donabedian y selección equilibrada de métricas quirúrgicas",
                        "rotulos": [
                            "Indicadores de estructura",
                            "Indicadores de proceso",
                            "Indicadores de resultado",
                            "Equilibrio del tablero",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b5-svg-calidad-nsqip",
                            "Marco integral de calidad quirúrgica: tríada de Donabedian, mortalidad O/E ajustada por riesgo, clasificación Clavien-Dindo/CCI, auditoría ACS NSQIP y certificación CSG.",
                        ),
                        "puntos": [
                            "Avedis Donabedian estableció el marco clásico de tres dimensiones interconectadas para evaluar la calidad asistencial. La estructura examina los recursos estables con los que cuenta el servicio: infraestructura física de quirófanos, disponibilidad de unidad de cuidados intensivos, tecnología laparoscópica y de energía, razón enfermera-paciente, certificación vigente de cirujanos y protocolos escritos disponibles en cada área clínica.",
                            "Los indicadores de proceso miden si las acciones clínicas basadas en evidencia realmente se ejecutan de forma correcta y oportuna en cada episodio. Ejemplos esenciales en cirugía son la profilaxis antibiótica administrada dentro de la hora previa a la incisión, el cumplimiento íntegro de la pausa quirúrgica, la normotermia intraoperatoria, la tromboprofilaxis adecuada y el retiro temprano de sondas dentro de rutas de recuperación acelerada.",
                            "Los indicadores de resultado reflejan el impacto final sobre la salud del enfermo, incluyendo mortalidad a 30 o 90 días, infección de sitio quirúrgico, dehiscencia anastomótica, reoperaciones no planeadas, reingresos hospitalarios, falla renal aguda, eventos tromboembólicos y calidad de vida reportada por el paciente. Son los desenlaces más relevantes para el enfermo, pero requieren muestras amplias y ajuste por riesgo para interpretarse con justicia.",
                            "Ninguna dimensión basta por sí sola: una estructura moderna no garantiza buenos procesos, y un buen apego a listas puede coexistir con deficiencias técnicas o rescate tardío de complicaciones. Integrar métricas estructurales, de proceso y de resultado —acompañadas de indicadores de balance como estancia y satisfacción— evita optimizar un solo número a costa de descuidar la atención global. Los indicadores de balance confirman, por ejemplo, que acortar la estancia hospitalaria no dispare reingresos tempranos ni complicaciones no detectadas en casa.",
                        ],
                    },
                    {
                        "titulo": "Mortalidad ajustada por riesgo (O/E), reoperaciones y reingresos a 30 días",
                        "rotulos": [
                            "Razón observada/esperada",
                            "Intervalos y volumen",
                            "Reoperación no planeada",
                            "Reingresos a 30 días",
                        ],
                        "puntos": [
                            "Comparar tasas brutas de mortalidad entre hospitales distintos induce conclusiones injustas porque ignora la gravedad basal, la edad, la clase ASA, la urgencia y la complejidad oncológica. La razón observada/esperada (O/E) divide los eventos reales entre los predichos por un modelo multivariado ajustado por riesgo: un valor menor a 1 indica mejor desempeño que el esperado, mientras un valor mayor a 1 señala área de oportunidad.",
                            "En servicios de bajo volumen, un único fallecimiento puede desplazar drásticamente la tasa bruta anual. Por ello se emplean intervalos de confianza al 95 %, gráficos de embudo o cartas de control estadístico para distinguir la variación aleatoria común de señales especiales de deterioro que obligan a auditoría profunda de procesos, selección quirúrgica y capacidad de rescate ante complicaciones graves. Monitorear tendencias trimestrales continuas evita tanto la alarma prematura ante un dato aislado como la complacencia frente a un deterioro persistente.",
                            "La tasa de reoperaciones no planeadas dentro de los primeros 30 días constituye un indicador sensible de calidad técnica y decisión intraoperatoria. Captura eventos como sangrado posoperatorio, fuga anastomótica, evisceración, lesión inadvertida de víscera hueca o cuerpo extraño retenido, aunque debe interpretarse junto con la cultura de vigilancia: detectar y reexplorar oportunamente a un paciente grave salva vidas y reduce la mortalidad por falta de rescate.",
                            "Los reingresos no planeados a 30 días evalúan la eficacia de la transición al domicilio, la educación sobre signos de alarma y la coordinación ambulatoria. En cirugía abdominal mayor suelen concentrarse en infección de sitio quirúrgico, íleo persistente, deshidratación por ostomía de alto gasto y colecciones residuales. Estructurar seguimiento telefónico precoz y citas tempranas reduce reingresos evitables sin ocultar complicaciones reales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un centro oncológico presenta mortalidad bruta de 3.0 % con mortalidad esperada ajustada por riesgo de 3.9 %, mientras un hospital electivo de baja complejidad tiene mortalidad bruta de 1.2 % y esperada de 0.6 %. ¿Cuál centro muestra mejor desempeño ajustado por riesgo?",
                            "respuesta": "El centro oncológico tiene razón O/E de 0.77 (mejor de lo esperado), mientras el hospital de baja complejidad tiene O/E de 2.0 (el doble de muertes esperadas, requiriendo auditoría inmediata de procesos y rescate).",
                        },
                    },
                    {
                        "titulo": "Vigilancia de infección de sitio quirúrgico (ISQ) por profundidad",
                        "rotulos": [
                            "ISQ superficial",
                            "ISQ profunda",
                            "ISQ órgano-espacio",
                            "Vigilancia posalta y paquetes",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Evaluación del valor en salud y la calidad asistencial centrada en desenlaces relevantes para el paciente, ética profesional y uso responsable de indicadores clínicos.",
                        ),
                        "puntos": [
                            "La vigilancia estandarizada distingue tres categorías anatómicas según las definiciones tipo CDC/NHSN. La infección incisional superficial compromete únicamente piel y tejido celular subcutáneo dentro de los 30 días posteriores a la cirugía, manifestándose con eritema, calor, drenaje purulento, cultivo positivo o apertura deliberada por el cirujano ante sospecha clínica compatible.",
                            "La infección incisional profunda involucra fascia y planos musculares, afectando de forma directa la integridad de la pared abdominal y elevando el riesgo de dehiscencia, evisceración y hernia incisional futura. Se vigila habitualmente durante 30 días, extendiéndose hasta 90 días en procedimientos específicos con colocación de implantes o material protésico según las definiciones epidemiológicas vigentes.",
                            "La infección de órgano-espacio compromete cualquier cavidad, órgano o espacio anatómico distinto de la incisión que haya sido abierto o manipulado durante la operación, como un absceso intraabdominal posapendicectomía, colección pélvica por fuga colorrectal o infección periprotésica profunda. Conlleva mayor mortalidad, necesidad de drenaje percutáneo o reoperación, estancia prolongada y alto costo hospitalario.",
                            "Dado que una proporción sustancial de infecciones aparece después del alta hospitalaria, medir únicamente casos intrahospitalarios subestima dramáticamente la incidencia real. Las auditorías robustas aplican paquetes preventivos —higiene antiséptica con clorhexidina alcohólica, antibiótico profiláctico en ventana correcta con redosificación si la cirugía se prolonga, normotermia, control glucémico y recorte de vello sin rasuradora— combinados con vigilancia activa posalta a 30 días.",
                        ],
                    },
                    {
                        "titulo": "Clasificación de Clavien-Dindo (I–V) y Comprehensive Complication Index",
                        "rotulos": [
                            "Grados I y II médicos",
                            "Grados IIIa y IIIb",
                            "Grados IV y V graves",
                            "Índice continuo CCI",
                        ],
                        "puntos": [
                            "La clasificación de Clavien-Dindo ordena objetivamente las complicaciones posoperatorias según la intervención necesaria para resolverlas, eliminando adjetivos ambiguos como leve o grave. El grado I incluye toda desviación del curso habitual que no exige tratamiento farmacológico fuera de antieméticos, antipiréticos, analgésicos, diuréticos, electrolitos y fisioterapia, además de infecciones de herida abiertas en cama. El grado II requiere fármacos adicionales, transfusiones o nutrición parenteral total.",
                            "El grado III agrupa complicaciones que exigen intervención quirúrgica, endoscópica o radiológica intervencionista: IIIa cuando se efectúa sin anestesia general —por ejemplo un drenaje percutáneo de absceso bajo guía tomográfica con anestesia local— y IIIb cuando requiere anestesia general en quirófano, como una relaparotomía por sangrado o fuga anastomótica.",
                            "El grado IV representa complicaciones potencialmente letales que exigen manejo en unidad de cuidados intensivos o intermedios: IVa corresponde a disfunción de un único órgano, incluyendo diálisis aguda o ventilación mecánica aislada, y IVb a falla multiorgánica. El grado V corresponde a la muerte del paciente. El sufijo d señala que el enfermo egresa con discapacidad persistente derivada de la complicación y requiere seguimiento específico.",
                            "La limitación clásica de Clavien-Dindo es que los reportes tradicionales suelen registrar únicamente la complicación de mayor grado por paciente, ocultando la carga acumulada cuando un mismo enfermo sufre varias complicaciones moderadas. El Comprehensive Complication Index (CCI) resuelve ese sesgo integrando todas las complicaciones ponderadas por su gravedad en una escala continua de 0 (evolución impecable) a 100 (fallecimiento), aumentando la sensibilidad estadística para auditoría e investigación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente tras resección anterior de recto desarrolla retención urinaria que requiere sonda vesical, transfusión de dos concentrados eritrocitarios por anemia sintomática y drenaje percutáneo con anestesia local de un absceso pélvico. ¿Cómo se clasifica en Clavien-Dindo y qué aporta el CCI?",
                            "respuesta": "Por máxima severidad corresponde a grado IIIa (drenaje con anestesia local). Sin embargo, el CCI suma el peso de los tres eventos (I/II/IIIa), reflejando mejor la morbilidad acumulada real que un solo grado aislado.",
                        },
                    },
                    {
                        "titulo": "Programas de auditoría comparativa tipo ACS NSQIP",
                        "rotulos": [
                            "Muestreo y datos a 30 días",
                            "Enfermero revisor certificado",
                            "Calculadora de riesgo",
                            "Ciclos de mejora locales",
                        ],
                        "puntos": [
                            "El programa National Surgical Quality Improvement Program del American College of Surgeons nació en hospitales de veteranos y demostró reducciones sostenidas de mortalidad y morbilidad al sustituir datos administrativos de facturación por información clínica prospectiva validada. Sus pilares son definiciones estrictas estandarizadas, auditoría independiente, ajuste estadístico robusto y retroalimentación confidencial comparativa entre hospitales pares.",
                            "Un revisor clínico entrenado recolecta sistemáticamente variables preoperatorias, detalles intraoperatorios y desenlaces exactos durante 30 días completos tras la operación, incluyendo eventos ocurridos después del egreso o atendidos en otra institución mediante llamada telefónica y revisión documental. El muestreo estandarizado evita la selección a conveniencia y garantiza comparabilidad interinstitucional auditable.",
                            "Con millones de registros validados, ACS NSQIP ofrece una calculadora pública de riesgo quirúrgico que estima probabilidades personalizadas de muerte, neumonía, infección, falla renal, reoperación, tromboembolismo y estancia prolongada según el procedimiento y el perfil del enfermo. Esta herramienta potencia el consentimiento informado, la planeación de UCI y la estratificación para prehabilitación.",
                            "Recopilar datos sin actuar no mejora desenlaces. Los informes semestrales estratificados identifican en qué dominios el hospital es un valor atípico negativo —por ejemplo, infección en cirugía colorrectal o neumonía en laparotomía alta—, permitiendo desplegar equipos multidisciplinarios focalizados, medir el apego a paquetes preventivos y verificar el descenso real en la siguiente cohorte auditada. Incluso hospitales sin membresía formal pueden replicar esta lógica auditable con cohortes locales estandarizadas, seguimiento telefónico a 30 días y revisión multidisciplinaria trimestral de indicadores clave.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tu servicio presenta una tasa de infección de sitio quirúrgico de 18 % en cirugía colorrectal, muy por encima del percentil de referencia NSQIP. ¿Cómo usas el informe comparativo para revertir esa desviación en seis meses?",
                            "respuesta": "Analizar los subgrupos afectados (abordaje, urgencia, preparación intestinal), auditar el apego real a profilaxis oportuna con redosificación, normotermia y control glucémico, desplegar un paquete correctivo multidisciplinario y reevaluar prospectivamente la cohorte a 30 días.",
                        },
                    },
                    {
                        "titulo": "Estándares de certificación del Consejo de Salubridad General en México",
                        "rotulos": [
                            "Modelo Único MUEC",
                            "Comités hospitalarios activos",
                            "Auditoría de morbimortalidad",
                            "Trazabilidad documental",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-acreditacion-csg-modelos",
                            "Integración del Modelo Único de Evaluación de la Calidad del Consejo de Salubridad General con los sistemas internos de auditoría quirúrgica y mejora continua.",
                        ),
                        "puntos": [
                            "En el sistema mexicano, el Consejo de Salubridad General (CSG) impulsa la evaluación externa de hospitales mediante el Modelo Único de Evaluación de la Calidad (MUEC), armonizando acreditación pública y certificación en un marco centrado en seguridad del paciente, calidad clínica y gestión organizacional. Un departamento quirúrgico debe conocer estos criterios y alinear sus indicadores desde el trabajo diario.",
                            "Entre los estándares más exigentes para cirugía destacan las Acciones Esenciales para la Seguridad del Paciente, la gestión de medicamentos de alto riesgo, la prevención y control de infecciones asociadas a la atención de la salud, la competencia verificada de los cirujanos para otorgar privilegios operatorios específicos y la trazabilidad completa del proceso de esterilización e implantes.",
                            "Las sesiones periódicas de morbimortalidad representan el espacio clínico natural de auditoría interna. Cuando se conducen con método estructurado, selección de casos con razón inesperada, clasificación Clavien-Dindo y análisis de causas del sistema en lugar de juicios personales, generan acciones correctivas verificables que nutren directamente el plan hospitalario de calidad y seguridad.",
                            "Finalmente, el liderazgo del residente senior consiste en cerrar el ciclo: definir responsables, plazos y métricas de seguimiento para cada hallazgo de auditoría, documentar las actas en los comités correspondientes y reevaluar el indicador al cabo de tres a seis meses. La certificación hospitalaria deja de percibirse como un trámite episódico y se consolida como disciplina cotidiana de excelencia quirúrgica.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación de complicaciones posoperatorias de Clavien-Dindo",
                    "columnas": ["Grado", "Definición operativa clave", "Ejemplo quirúrgico típico", "Impacto en auditoría"],
                    "filas": [
                        ["I", "Desviación sin fármacos especiales ni intervención", "Íleo leve, herida abierta en cama", "Complicación menor; suma peso en CCI"],
                        ["II", "Fármacos distintos a grado I, transfusión o nutrición parenteral", "Infección urinaria antibiótica, transfusión", "Incrementa estancia y costo variable"],
                        ["IIIa / IIIb", "Intervención sin (a) o con (b) anestesia general", "Drenaje percutáneo / relaparotomía", "Evento mayor; mide calidad técnica y rescate"],
                        ["IVa / IVb", "Falla orgánica única (a) o múltiple (b) en UCI", "Choque séptico, ventilación o diálisis", "Riesgo vital alto; evalúa capacidad de rescate"],
                        ["V", "Mortalidad posoperatoria del paciente", "Fallecimiento por sepsis o hemorragia", "Alimenta razón O/E ajustada por riesgo"],
                    ],
                },
                "banderas_rojas": [
                    "Comparar tasas brutas de mortalidad entre centros distintos sin ajustar por riesgo ni considerar intervalos de confianza en volúmenes bajos.",
                    "Limitar la vigilancia de infecciones de sitio quirúrgico al periodo hospitalario, ignorando eventos diagnosticados después del alta a los 30 o 90 días.",
                    "Reportar complicaciones posoperatorias con adjetivos subjetivos (leve, regular) en lugar de utilizar Clavien-Dindo y, cuando corresponda, CCI.",
                    "Medir únicamente la complicación de mayor grado y pasar por alto múltiples eventos moderados que deterioran seriamente la recuperación y el costo.",
                    "Permitir que las sesiones de morbimortalidad deriven en escarnio individual sin traducirse en cambios auditables de procesos del sistema.",
                ],
                "perlas": [
                    "La tríada de Donabedian integra estructura, proceso y resultado; omitir una dimensión produce una evaluación incompleta de la calidad.",
                    "Una razón mortalidad O/E menor a 1 indica mejor desempeño del predicho según riesgo; mayor a 1 exige auditoría focalizada.",
                    "Distinguir infección superficial, profunda y de órgano-espacio orienta tanto la prevención como la severidad pronóstica y económica.",
                    "Clavien-Dindo clasifica según el tratamiento requerido; el CCI (0–100) integra todas las complicaciones acumuladas del paciente.",
                    "El modelo ACS NSQIP supera a los datos administrativos porque audita muestras prospectivas completas a 30 días con definiciones estandarizadas.",
                    "En México, alinear la auditoría quirúrgica con el modelo MUEC del CSG transforma la certificación en mejora continua real.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema de gestión quirúrgica aprenderemos a medir la calidad con rigor científico y sin sesgos de percepción. Revisaremos Donabedian, la mortalidad ajustada por riesgo, la vigilancia de infección de sitio quirúrgico, Clavien-Dindo, el índice continuo CCI, los registros tipo ACS NSQIP y el modelo MUEC del Consejo de Salubridad General.",
                "puentes": [
                    "Empecemos con la tríada de Donabedian para equilibrar métricas de estructura, proceso y resultado en cualquier servicio quirúrgico.",
                    "Pasemos al ajuste por riesgo: por qué la razón observada/esperada supera a la tasa bruta y cómo interpretar reoperaciones y reingresos a 30 días.",
                    "Revisemos la vigilancia de infección de sitio quirúrgico por planos anatómicos y la importancia crítica de no perder eventos posalta.",
                    "Ordenemos la morbilidad con lenguaje universal: Clavien-Dindo del grado I al V y la ventaja estadística del Comprehensive Complication Index.",
                    "Exploremos cómo funciona un programa de auditoría comparativa como ACS NSQIP y el uso clínico de su calculadora de riesgo.",
                    "Cerremos aterrizando estos estándares en México mediante el Consejo de Salubridad General, el MUEC y sesiones productivas de morbimortalidad.",
                ],
                "cierre": "Lo que no se mide con definiciones estándar y ajuste por riesgo no se puede comparar ni mejorar: registra con honestidad, clasifica con Clavien-Dindo y convierte cada auditoría en un proceso más seguro.",
            },
            "tarjetas": [
                card("¿Cuáles son los tres pilares de la tríada de Donabedian para evaluar la calidad en cirugía?", "Estructura (recursos e infraestructura), Proceso (ejecución de prácticas basadas en evidencia) y Resultado (desenlaces clínicos como mortalidad, ISQ o reingresos)."),
                card("¿Cómo se interpreta una razón de mortalidad observada/esperada (O/E) de 0.72 frente a una de 1.45?", "0.72 indica 28 % menos mortalidad que la predicha por riesgo (desempeño favorable); 1.45 indica 45 % más muertes de las esperadas y exige auditoría de procesos."),
                card("¿Por qué el término 'falta de rescate' complementa el análisis de reoperaciones no planeadas?", "Porque una mortalidad elevada suele reflejar retraso al reconocer y tratar complicaciones graves, no solo una tasa alta de eventos adversos iniciales."),
                card("¿Qué diferencia anatómica separa la infección de sitio quirúrgico superficial, profunda y de órgano-espacio?", "Superficial: piel y subcutáneo; profunda: fascia y músculo; órgano-espacio: cualquier órgano o cavidad manipulada distinta de la incisión abierta."),
                card("¿Qué ventana temporal de vigilancia aplica habitualmente para infección incisional superficial frente a procedimientos con implante?", "30 días para incisional superficial y cirugías sin implante; hasta 90 días en procedimientos específicos con prótesis o implantes bajo vigilancia CDC/NHSN vigente."),
                card("En la clasificación de Clavien-Dindo, ¿qué distingue un grado I de un grado II?", "El grado I no usa fármacos más allá de antieméticos, antipiréticos, analgésicos, diuréticos, electrolitos y fisioterapia; el grado II requiere otros fármacos, transfusión o nutrición parenteral."),
                card("¿Cómo se diferencia un grado Clavien-Dindo IIIa de un IIIb?", "IIIa requiere intervención quirúrgica, endoscópica o radiológica sin anestesia general; IIIb exige realizar dicha intervención bajo anestesia general."),
                card("¿Qué indican los grados Clavien-Dindo IVa, IVb y V, y qué significa el sufijo 'd'?", "IVa: disfunción orgánica única en UCI; IVb: falla multiorgánica; V: muerte del paciente; el sufijo 'd' indica discapacidad persistente al alta hospitalaria."),
                card("¿Qué problema metodológico corrige el Comprehensive Complication Index (CCI)?", "Corrige la pérdida de información al reportar solo la complicación máxima, integrando todas las complicaciones ponderadas del paciente en una escala continua de 0 a 100."),
                card("¿Por qué los registros clínicos tipo ACS NSQIP superan a las bases administrativas de egresos?", "Porque revisores entrenados recolectan datos prospectivos estandarizados y verifican desenlaces reales hasta 30 días posoperatorios, incluso tras el alta, con ajuste multivariado."),
                card("¿Para qué sirve clínicamente la calculadora de riesgo ACS NSQIP antes de una cirugía electiva?", "Estima riesgos individualizados (mortalidad, ISQ, falla renal, reoperación, estancia), fortaleciendo el consentimiento informado, la prehabilitación y la reserva de UCI."),
                card("¿Qué marco institucional impulsa el Consejo de Salubridad General en México para evaluar calidad y seguridad hospitalaria?", "El Modelo Único de Evaluación de la Calidad (MUEC), que integra seguridad del paciente, control de infecciones, privilegios médicos y mejora continua."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un cirujano propone medir la calidad de su servicio únicamente por el porcentaje de pacientes que reciben antibiótico profiláctico en la hora previa a la incisión. Según Donabedian, esta métrica evalúa:",
                    [
                        ("Estructura hospitalaria exclusiva", False, "La estructura mide recursos físicos, equipamiento y dotación de personal."),
                        ("Resultado clínico ajustado por riesgo", False, "El resultado mide desenlaces en el enfermo como ISQ o mortalidad, no el cumplimiento del paso preventivo."),
                        ("Proceso asistencial, que debe complementarse con indicadores de estructura y resultado", True, "Exacto: administrar correctamente el antibiótico profiláctico es un indicador de proceso y debe enlazarse con tasas reales de infección de sitio quirúrgico."),
                        ("Indicador económico de impacto presupuestario", False, "No cuantifica costos directos ni razón costo-efectividad incremental."),
                    ],
                ),
                preg(
                    2,
                    "El hospital A reporta mortalidad bruta de 2.9 % con mortalidad esperada de 3.8 %; el hospital B reporta mortalidad bruta de 1.1 % con esperada de 0.6 %. Respecto a la calidad ajustada por riesgo:",
                    [
                        ("El hospital A supera el desempeño esperado (O/E 0.76), mientras el hospital B requiere auditoría por exceso de mortalidad relativa (O/E 1.83)", True, "Exacto: la razón O/E corrige la mezcla de gravedad y demuestra dónde ocurren muertes evitables respecto a lo predicho."),
                        ("El hospital B es automáticamente superior porque su tasa bruta es menor", False, "Ignorar la gravedad basal penaliza injustamente a los centros terciarios que atienden casos complejos."),
                        ("Ambos hospitales tienen desempeño idéntico", False, "Sus razones observada/esperada apuntan en sentidos opuestos respecto a la unidad."),
                        ("Debe suspenderse toda cirugía en ambos centros hasta bajar a 0 %", False, "Es irreal e ignora el riesgo inherente de patologías oncológicas y urgencias críticas."),
                    ],
                ),
                preg(
                    3,
                    "Dos semanas después de una colectomía sigmoidea laparoscópica, un paciente reingresa por fiebre y la tomografía demuestra una colección pélvica de 6 cm con líquido purulento junto a la línea anastomótica. ¿Qué tipo de infección de sitio quirúrgico corresponde?",
                    [
                        ("Infección incisional superficial", False, "Solo involucra piel y tejido subcutáneo de la herida."),
                        ("Infección de órgano-espacio", True, "Correcto: compromete una cavidad anatómica profunda manipulada durante la operación distinta de la incisión cutánea o fascial."),
                        ("Infección incisional profunda", False, "Abarca fascia y músculo de la pared abdominal, no la cavidad pélvica."),
                        ("No clasifica como infección quirúrgica porque ocurrió tras el alta", False, "Las infecciones hasta 30 días posoperatorios forman parte obligatoria de la vigilancia."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente operada de gastrectomía presenta dehiscencia duodenal con sepsis que requiere relaparotomía exploradora bajo anestesia general para lavado y drenaje controlado. ¿Qué grado de Clavien-Dindo corresponde?",
                    [
                        ("Grado II", False, "El grado II se limita a tratamiento farmacológico, transfusión o nutrición parenteral sin procedimiento invasivo."),
                        ("Grado IIIa", False, "IIIa aplica a intervenciones efectuadas sin anestesia general, como drenajes percutáneos con anestesia local."),
                        ("Grado IVb", False, "IVb exige falla multiorgánica documentada en unidad de cuidados intensivos."),
                        ("Grado IIIb", True, "Exacto: toda reintervención quirúrgica realizada bajo anestesia general se clasifica como grado IIIb."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál es la ventaja principal de reportar el Comprehensive Complication Index (CCI) además del grado máximo de Clavien-Dindo en una auditoría de cirugía pancreática?",
                    [
                        ("Sustituye por completo la necesidad de vigilancia de 30 días", False, "Sigue requiriendo seguimiento prospectivo estandarizado."),
                        ("Elimina la necesidad de clasificar cada evento individual", False, "El CCI se calcula precisamente a partir de todos los grados Clavien-Dindo registrados."),
                        ("Integra en una escala continua de 0 a 100 todas las complicaciones acumuladas del paciente, evitando subestimar morbilidad múltiple", True, "Correcto: captura la carga total real de morbilidad en pacientes con más de un evento adverso."),
                        ("Mide únicamente el costo de los insumos robóticos utilizados", False, "Es un índice clínico de morbilidad, no una factura de materiales."),
                    ],
                ),
                preg(
                    6,
                    "Respecto al diseño de un programa de auditoría clínica tipo ACS NSQIP, ¿qué rasgo explica su alta validez frente a reportes administrativos hospitalarios?",
                    [
                        ("Depende exclusivamente de códigos de facturación al egreso", False, "Los códigos administrativos confunden comorbilidades previas con complicaciones posoperatorias y pierden eventos posalta."),
                        ("Recolecta datos clínicos prospectivos estandarizados mediante personal entrenado con seguimiento real de 30 días y ajuste estadístico por riesgo", True, "Exacto: la validez clínica, la definición uniforme y el seguimiento posalta garantizan comparaciones equitativas y accionables."),
                        ("Excluye todas las urgencias para mejorar artificialmente los promedios", False, "La auditoría representativa incluye casos urgentes y los ajusta estadísticamente."),
                        ("Publica rankings sin ofrecer retroalimentación para mejora interna", False, "El objetivo central es identificar brechas y desencadenar proyectos locales de mejora."),
                    ],
                ),
                preg(
                    7,
                    "Al revisar los reingresos no planeados a 30 días tras cirugía de colon, descubres que el 40 % obedece a deshidratación grave por ileostomía de alto gasto. ¿Qué intervención reduce mejor este indicador?",
                    [
                        ("Negar el ingreso en urgencias para mejorar la cifra mensual", False, "Ocultar reingresos poniendo en riesgo la vida del paciente es una grave falta ética."),
                        ("Mantener a todos los pacientes hospitalizados durante 30 días obligatorios", False, "Eleva costos e infecciones nosocomiales de manera injustificada."),
                        ("Retirar de inmediato el registro de reingresos del tablero del servicio", False, "Omitir un indicador sensible impide corregir un problema clínico frecuente."),
                        ("Implementar educación estructurada sobre balance hídrico, plan escrito de antidiarreicos y seguimiento telefónico temprano dentro de las primeras 72 horas posalta", True, "Exacto: la transición estructurada al domicilio detecta gastos altos antes del choque hipovolémico y reduce reingresos evitables."),
                    ],
                ),
                preg(
                    8,
                    "En una sesión de morbimortalidad alineada con los estándares del Consejo de Salubridad General (MUEC), ¿qué práctica asegura verdadero aprendizaje institucional?",
                    [
                        ("Enfocar el análisis en fallas del sistema, clasificar complicaciones con Clavien-Dindo y asignar acciones correctivas con responsable y fecha de reevaluación", True, "Exacto: la auditoría sistémica y medible cierra el ciclo de mejora sin recurrir a culpa improductiva."),
                        ("Omitir los casos más graves para proteger la reputación del servicio", False, "Impide aprender de los eventos de mayor impacto y vulnera la cultura de seguridad."),
                        ("Limitarse a leer la historia clínica sin formular propuestas de cambio", False, "Una sesión sin plan de acción ni seguimiento carece de efecto sobre la calidad."),
                        ("Señalar públicamente al médico interno como responsable único de una fuga anastomótica", False, "Contraviene la cultura justa y oculta causas organizacionales reales."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Auditoría de infecciones y morbilidad en cirugía colorrectal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante el trimestre pasado el departamento detecta una razón O/E de infección de sitio quirúrgico de 1.7 en colectomías electivas. Sin embargo, el reporte proviene únicamente de diagnósticos registrados antes del alta. ¿Cuál es tu primer paso metodológico?",
                        "opciones": [
                            {"t": "Declarar el dato irrelevante porque muchos hospitales no registran infecciones", "ok": False, "ir": "n1", "fb": "Negar una señal estadística de riesgo perpetúa daño evitable en los pacientes."},
                            {"t": "Instaurar definiciones estandarizadas (superficial, profunda, órgano-espacio) con seguimiento activo a 30 días posalta y auditar el apego real a los paquetes preventivos", "ok": True, "ir": "n2", "fb": "Exacto: confirmas la magnitud real del problema y enlazas resultados con procesos tipo Donabedian."},
                            {"t": "Administrar antibióticos intravenosos durante 10 días tras toda colectomía sin evidencia", "ok": False, "ir": "n1", "fb": "Contraindicado: induce resistencia bacteriana e infección por Clostridioides difficile sin reducir ISQ."},
                        ],
                    },
                    "n2": {
                        "texto": "La auditoría revela que 38 % de los casos recibe antibiótico fuera de la ventana óptima, no se redosifica tras cuatro horas y la hipotermia intraoperatoria ocurre en 29 %. Al mismo tiempo, tres pacientes presentaron complicaciones múltiples. ¿Qué herramienta emplearás para medir la morbilidad total?",
                        "opciones": [
                            {"t": "Clasificar con Clavien-Dindo cada evento y calcular el Comprehensive Complication Index (CCI) además del seguimiento de infecciones por profundidad", "ok": True, "ir": "n3", "fb": "Excelente rigor: capturas tanto severidad máxima como carga acumulada real con métricas comparables."},
                            {"t": "Calificar cada caso simplemente como 'evolución regular' o 'evolución mala'", "ok": False, "ir": "n2", "fb": "Subjetivo e inútil para comparar cohortes o detectar mejoras reales."},
                            {"t": "Registrar únicamente defunciones e ignorar drenajes percutáneos o reoperaciones", "ok": False, "ir": "n2", "fb": "Enmascara la morbilidad severa previa a la mortalidad."},
                        ],
                    },
                    "n3": {
                        "texto": "Implementas un paquete preventivo (clorhexidina alcohólica, profilaxis oportuna con redosificación, normotermia y control glucémico) con auditoría mensual. Seis meses después, ¿cómo verificas el éxito y lo alineas con el MUEC del CSG?",
                        "opciones": [
                            {"t": "Dejar de medir una vez cumplida la visita de certificación", "ok": False, "ir": "n3", "fb": "La mejora sin monitoreo continuo decae rápidamente."},
                            {"t": "Cambiar la definición interna para excluir abscesos pélvicos del conteo", "ok": False, "ir": "n3", "fb": "Manipular definiciones falsea la calidad y constituye una falta ética grave."},
                            {"t": "Comparar la nueva razón O/E de ISQ a 30 días, el descenso del CCI y el apego sostenido al paquete, documentando actas y planes en los comités del hospital", "ok": True, "ir": "fin", "fb": "Cierre ejemplar: integras auditoría científica, evidencia comparativa y cumplimiento vivo del modelo MUEC."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con dominio R4. Aplicaste Donabedian, vigilancia estandarizada de ISQ a 30 días, Clavien-Dindo con CCI y ciclos de mejora alineados con NSQIP y el CSG.",
                    },
                },
            },
            "guias": [
                {"nombre": "Donabedian A — The Quality of Care: How Can It Be Assessed? (JAMA)", "anio": 1988, "url": "https://doi.org/10.1001/jama.260.12.1743"},
                {"nombre": "Dindo D, Demartines N, Clavien PA — Classification of Surgical Complications (Ann Surg)", "anio": 2004, "url": "https://doi.org/10.1097/01.sla.0000133083.54934.ae"},
                {"nombre": "Slankamenac K et al. — Comprehensive Complication Index (CCI, Ann Surg)", "anio": 2013, "url": "https://doi.org/10.1097/SLA.0b013e318296c732"},
                {"nombre": "ACS NSQIP — National Surgical Quality Improvement Program & Risk Calculator", "anio": 2024, "url": "https://www.facs.org/quality-programs/data-registries/acs-nsqip"},
                {"nombre": "Consejo de Salubridad General (CSG) — MUEC y estándares de calidad en México", "anio": 2023, "url": "https://www.gob.mx/csg"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b5-economia-salud-insumos-quirurgicos",
            "numero": 3,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Economía de la salud y logística de insumos quirúrgicos",
            "subtitulo": "Estructura de costos y minuto de quirófano, costo-efectividad de engrapadoras, mallas, energía avanzada y robótica, tarjetas de preferencia, compras consolidadas y práctica privada ética en México",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Costos fijos/variables y minuto de quirófano, análisis de valor en insumos de alto costo, tarjetas de preferencia, compras trazables y modelos de práctica privada en México",
            "preguntaInicial": "Tu hospital recibe dos solicitudes para estandarizar insumos: reemplazar todas las mallas sintéticas por mallas biológicas de alto costo en hernias limpias y adquirir un sistema robótico para colecistectomías rutinarias. ¿Qué herramientas de economía de la salud aplicas para evaluar cada propuesta y cómo equilibras la innovación con la sostenibilidad financiera y ética?",
            "resumen": {
                "intro": "Cada sutura, cartucho de engrapadora, sello vascular y minuto de anestesia representa recursos finitos que compiten por atender a toda una población. En el cuarto año de Cirugía General, el especialista no solo elige el dispositivo técnicamente más atractivo: evalúa evidencia incremental de valor, domina el impacto real de sus decisiones sobre el costo por episodio y comprende cómo se construyen modelos de práctica privada transparentes y sostenibles en México. La excelencia quirúrgica contemporánea integra rigurosamente eficacia clínica, logística eficiente y responsabilidad económica.",
                "secciones": [
                    {
                        "titulo": "Estructura de costos quirúrgicos y costo por minuto de quirófano",
                        "rotulos": [
                            "Costos fijos dominantes",
                            "Costos variables directos",
                            "Costos indirectos hospitalarios",
                            "Costo por minuto real",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b5-svg-economia-insumos",
                            "Gestión económica y logística en cirugía: estructura de costos, evaluación de insumos de alto costo, estandarización de tarjetas de preferencia y práctica privada ética.",
                        ),
                        "puntos": [
                            "Los costos fijos representan erogaciones que no cambian ante un caso adicional en el corto plazo: infraestructura del quirófano, depreciación de torres laparoscópicas y mesas quirúrgicas, energía base, climatización de presión positiva y nómina fija de planta. En la mayoría de los hospitales constituyen la proporción dominante del gasto total del departamento y exigen mantener utilización estable para diluirse entre más procedimientos. Comprender esta estructura impide creer erróneamente que suspender casos electivos sin reducir nómina ni planta genera ahorros significativos inmediatos.",
                            "Los costos variables directos se consumen exclusivamente cuando se realiza una intervención específica: suturas, trocares desechables, cartuchos de engrapadora, mallas protésicas, hemostáticos tópicos, fármacos anestésicos, soluciones y hemoderivados. Aunque suelen pesar menos que la nómina global, representan el componente donde la estandarización y el criterio del cirujano generan ahorros tangibles inmediatos sin reducir calidad.",
                            "Los costos indirectos abarcan servicios compartidos indispensables que no siempre se facturan renglón por renglón en la sala, como central de esterilización, lavandería, limpieza especializada, banco de sangre, laboratorio, radiología, sistemas de información y administración hospitalaria. Omitirlos distorsiona el cálculo real de rentabilidad de un programa quirúrgico o de un paquete institucional. Los métodos de costeo basado en actividades permiten asignar estos recursos compartidos con mucha mayor fidelidad clínica que un simple prorrateo porcentual ciego.",
                            "El costo por minuto de quirófano estima el gasto operativo de mantener abierta la sala e integra personal, infraestructura y desgaste tecnológico. Aunque varía ampliamente según país y nivel hospitalario, suele traducir de forma elocuente que cada minuto perdido en recambios innecesarios o búsquedas de instrumental cuesta mucho dinero. Sin embargo, reducir un caso 10 minutos abriendo dispositivos carísimos solo ahorra si esos minutos realmente permiten realizar más cirugías o evitar horas extra.",
                        ],
                    },
                    {
                        "titulo": "Evaluación económica: costo-efectividad e impacto presupuestario",
                        "rotulos": [
                            "Valor frente a precio",
                            "Costo-efectividad incremental",
                            "Análisis de impacto presupuestario",
                            "Horizonte del episodio completo",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-farmacoeconomia-qaly",
                            "Principios de evaluación económica en salud, razón costo-efectividad incremental, años de vida ajustados por calidad e impacto presupuestario para tecnologías quirúrgicas.",
                        ),
                        "puntos": [
                            "El dispositivo más barato de compra no siempre resulta el más económico para el hospital si incrementa complicaciones, fugas, reoperaciones o días de estancia. La evaluación de valor en salud divide los desenlaces clínicos relevantes obtenidos entre el costo total del episodio completo de atención, desde la valoración preoperatoria hasta la recuperación y posibles reingresos dentro de 30 o 90 días.",
                            "El análisis de costo-efectividad compara dos alternativas midiendo cuánto dinero adicional exige cada unidad extra de beneficio clínico, como complicaciones evitadas, días de estancia ahorrados o años de vida ajustados por calidad ganados. Una tecnología costosa que aporta equivalencia clínica frente a otra más accesible no ofrece valor incremental y debe reservarse o negociarse a menor precio. Revisar conflictos de interés en los estudios patrocinados por fabricantes resulta esencial antes de adoptar estimaciones demasiado optimistas de ahorro indirecto.",
                            "El análisis de impacto presupuestario responde a una pregunta distinta y práctica para el director médico: aun si una tecnología nueva resulta costo-efectiva a largo plazo, ¿puede pagarla el presupuesto anual real del hospital dado el volumen esperado de pacientes? Este cálculo incorpora gastos de adquisición, consumibles anuales, curva de aprendizaje, capacitación y mantenimiento preventivo.",
                            "También es indispensable separar el gasto en capital inicial del costo por caso. Una compra financiada bajo comodato o pago por consumo puede resultar financieramente atractiva solo si el hospital alcanza un volumen mínimo garantizado sin inducir sobreindicación quirúrgica innecesaria ni inflar el número de consumibles desechables abiertos por procedimiento.",
                        ],
                    },
                    {
                        "titulo": "Insumos de alto costo: engrapadoras, mallas, energía avanzada y robótica",
                        "rotulos": [
                            "Engrapadoras mecánicas y motorizadas",
                            "Mallas sintéticas y biológicas",
                            "Energía ultrasónica y bipolar",
                            "Sistemas robóticos selectivos",
                        ],
                        "puntos": [
                            "Las engrapadoras lineales y circulares motorizadas aportan compresión uniforme y menor esfuerzo ergonómico, con evidencia favorable en casos complejos como resección rectal baja o bariátrica donde reducen sangrado o disparos incompletos. En cambio, cada recarga extra eleva rápidamente el costo variable; emplear la longitud y altura de grapa correcta desde el primer disparo evita cartuchos redundantes y fallas de hemostasia.",
                            "En reparación herniaria limpia, la malla sintética macroporosa de polipropileno ofrece excelente durabilidad, integración tisular y el menor costo, constituyendo el estándar global. Las mallas biosintéticas absorbibles y las biológicas tienen costos varias veces superiores y no han demostrado superioridad universal en terrenos contaminados seleccionados sobre mallas sintéticas macroporosas en ensayos contemporáneos; por ello requieren indicación rigurosa y autorización basada en evidencia.",
                            "Los dispositivos de energía avanzada ultrasónica y bipolar selladora acortan disección y sangrado en colectomías, gastrectomías, tiroidectomías y esplenectomías complejas. Sin embargo, utilizarlos de rutina en procedimientos simples como una apendicectomía no complicada o una colecistectomía fácil añade un costo variable importante frente a clips y cauterio convencional sin beneficio clínico demostrable.",
                            "La cirugía asistida por robot ofrece visión tridimensional estable, instrumentos articulados y ergonomía superior en espacios pélvicos o anatómicos estrechos como resección rectal, hernia ventral compleja selecta o esofagectomía en centros expertos. Pese a ello, en procedimientos básicos como colecistectomía o hernia inguinal unilateral estándar suele elevar costos y tiempo operativo sin ventaja clínica sustancial; su adopción exige concentración de volumen y auditoría transparente de resultados.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un colega solicita incluir mallas biológicas en toda eventración electiva limpia para reducir infecciones. Desde la economía de la salud y la evidencia actual, ¿cuál es la postura correcta del comité de insumos?",
                            "respuesta": "Rechazar el uso rutinario: en campo limpio, la malla sintética macroporosa presenta eficacia duradera similar a una fracción del costo. Restringir mallas biológicas o biosintéticas únicamente a escenarios excepcionales evaluados por comité con justificación clínica documentada.",
                        },
                    },
                    {
                        "titulo": "Tarjetas de preferencia del cirujano y reducción de desperdicio",
                        "rotulos": [
                            "Artículos abiertos vs en espera",
                            "Estandarización departamental",
                            "Mapeo real de desperdicio",
                            "Auditoría de variantes costosas",
                        ],
                        "puntos": [
                            "La tarjeta de preferencia del cirujano especifica los guantes, suturas, trocares, drenajes y equipos requeridos para cada intervención. Cuando estas tarjetas nunca se actualizan, acumulan artículos obsoletos que el personal abre sistemáticamente antes de la incisión aunque jamás se utilicen, generando mermas millonarias acumuladas y sobrecarga innecesaria en el manejo de residuos peligrosos.",
                            "La regla operativa más rentable divide los insumos en dos categorías: artículos esenciales que siempre se usan y deben abrirse antes de incidir, y artículos contingentes que permanecen cerrados en disponibilidad inmediata dentro de la sala para abrirse únicamente si la anatomía o el hallazgo transoperatorio lo exigen, como suturas especiales, drenajes o recargas adicionales.",
                            "Depurar tarjetas de preferencia al menos una vez al año y comparar el consumo promedio por procedimiento entre cirujanos del mismo servicio saca a la luz variaciones inexplicables. Estudios de gestión demuestran con frecuencia diferencias del doble o triple en el gasto variable de una misma colecistectomía o hernioplastía sin ninguna diferencia en complicaciones ni tiempo operatorio.",
                            "Involucrar directamente a los cirujanos mostrándoles reportes transparentes y desagregados con el costo real unitario de cada insumo —porque la mayoría desconoce el precio de los materiales que solicita— reduce espontáneamente el desperdicio entre 15 y 25 %, preservando absoluta autonomía clínica cuando un dispositivo especializado realmente aporta seguridad al paciente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Dos cirujanos realizan colecistectomías laparoscópicas electivas similares con resultados idénticos; uno gasta 18,000 pesos en insumos variables y el otro 7,500 pesos por el uso rutinario de energía avanzada y trocares desechables extra. ¿Cómo manejas esta brecha?",
                            "respuesta": "Compartir los datos comparativos y costos unitarios en el comité quirúrgico, actualizar la tarjeta de preferencia pasando artículos no esenciales a estado cerrado en espera y acordar un paquete estándar basado en evidencia que conserve flexibilidad ante casos difíciles.",
                        },
                    },
                    {
                        "titulo": "Compras consolidadas, cadena de suministro y trazabilidad de inventario",
                        "rotulos": [
                            "Compras consolidadas por volumen",
                            "Control PEPS y caducidad",
                            "Trazabilidad de implantes y lotes",
                            "Registro sanitario COFEPRIS",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-gestion-indicadores-camas",
                            "Articulación entre rotación hospitalaria, disponibilidad de recursos críticos y planeación logística para asegurar suministro oportuno y eficiencia de costos.",
                        ),
                        "puntos": [
                            "La estandarización tecnológica permite negociar compras consolidadas por volumen mediante licitaciones transparentes o contratos multianuales con múltiples hospitales de una misma red, obteniendo mejores precios y condiciones de servicio técnico. Cuando cada cirujano exige una marca exclusiva sin superioridad clínica demostrada, el poder de negociación institucional se fragmenta y el costo por unidad se dispara.",
                            "Una gestión moderna de almacén aplica inventarios ajustados a la demanda con niveles mínimos de seguridad para evitar tanto desabasto crítico como exceso de capital inmovilizado. La rotación bajo el principio de primeras entradas, primeras salidas (PEPS) y las alertas digitales de caducidad a 90 y 60 días previenen pérdidas silenciosas en suturas especiales, mallas y cartuchos de bajo movimiento.",
                            "En cirugía contemporánea la trazabilidad es un imperativo sanitario y médico-legal. Cada malla protésica, prótesis vascular, clip permanente o engrapadora implantable requiere registrar marca, modelo, número de lote, fecha de caducidad y proveedor tanto en el inventario hospitalario como en el expediente clínico del paciente, permitiendo localización inmediata ante cualquier alerta o retiro preventivo de tecnovigilancia.",
                            "En México, todo dispositivo médico e insumo quirúrgico adquirido en el sector público o privado debe contar con registro sanitario vigente ante COFEPRIS, factura legal y cadena de conservación verificada. Rechazar insumos de procedencia dudosa o reesterilizados fuera de norma protege la seguridad del enfermo y blinda al cirujano y al hospital frente a graves responsabilidades sanitarias y penales.",
                        ],
                    },
                    {
                        "titulo": "Modelos de práctica privada en México y sostenibilidad financiera ética",
                        "rotulos": [
                            "Honorarios y tabuladores",
                            "Paquetes quirúrgicos cerrados",
                            "Relación con aseguradoras",
                            "Ética y cumplimiento fiscal",
                        ],
                        "puntos": [
                            "El cirujano que egresa a la práctica privada en México enfrenta múltiples esquemas de remuneración: pago directo por honorarios libres, atención por convenio con aseguradoras de gastos médicos mayores sujeto a tabuladores por procedimiento, participación en hospitales con paquetes quirúrgicos cerrados y sociedades médicas grupales. Comprender costos fijos de consultorio, nómina, renta, seguros y tiempo no facturable es indispensable desde el primer año.",
                            "Los paquetes quirúrgicos integran hospitalización, sala, insumos estándar y honorarios en una tarifa predecible que resulta transparente para el paciente y atractiva para pagadores. Su riesgo financiero radica en no acotar claramente exclusiones ante complicaciones mayores, estancias en UCI o implantes extraordinarios; diseñar contratos claros basados en costos históricos evita pérdidas severas o conflictos al alta.",
                            "Con aseguradoras, documentar exhaustivamente la justificación clínica de la cirugía, el estadio, los estudios diagnósticos y la carta de programación previene rechazos, retrasos de pago o auditorías por supuesta sobreindicación. La comunicación franca sobre honorarios, coaseguro, deducible y posibles diferencias económicas debe realizarse por escrito antes de ingresar al quirófano.",
                            "La sostenibilidad económica nunca justifica prácticas antiéticas como comisiones ocultas por referencia, sobreuso de dispositivos caros incentivado por proveedores, duplicación de estudios o fragmentación artificial de códigos quirúrgicos. Declarar conflictos de interés, facturar exclusivamente actos reales bajo estricto cumplimiento fiscal y cobrar honorarios justos construye prestigio duradero y protege la confianza social en la profesión.",
                        ],
                        "ejercicio": {
                            "pregunta": "Antes de operar a un paciente privado con seguro de gastos médicos mayores por una colectomía programada, ¿qué tres elementos administrativos y éticos conviene dejar claros por escrito?",
                            "respuesta": "Presupuesto detallado incluyendo honorarios del equipo y eventual diferencia fuera de tabulador, autorización previa de la aseguradora verificando deducible y coaseguro, y exclusiones o ajustes previstos ante hallazgos complejos o complicaciones mayores.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Evaluación comparativa de valor en insumos quirúrgicos de alto costo",
                    "columnas": ["Categoría", "Alternativa estándar", "Tecnología de alto costo", "Criterio de valor clínico"],
                    "filas": [
                        ["Mallas de hernia", "Sintética macroporosa", "Biosintética o biológica", "Sintética estándar en limpio; restringir biológicas por comité"],
                        ["Energía hemostática", "Cauterio y clips simples", "Ultrasónica / bipolar selladora", "Mayor valor en resecciones complejas; evitar en casos simples"],
                        ["Engrapadoras", "Recarga estándar correcta", "Motorizada / cartuchos extra", "Asegurar altura/longitud óptima al primer disparo"],
                        ["Plataforma de acceso", "Laparoscopía convencional", "Sistema robótico", "Valor focalizado en espacios estrechos y alto volumen experto"],
                        ["Inventario en sala", "Artículos en espera cerrada", "Todo abierto preincisión", "Abrir solo lo esencial abate 15–25 % de desperdicio"],
                    ],
                },
                "banderas_rojas": [
                    "Aprobar insumos costosos o sistemas robóticos basándose en mercadotecnia comercial sin análisis de costo-efectividad ni impacto presupuestario local.",
                    "Abrir rutinariamente mallas, suturas especiales y energía avanzada antes de iniciar la cirugía en lugar de mantener artículos contingentes cerrados.",
                    "Adquirir o implantar dispositivos médicos sin registro sanitario COFEPRIS vigente o sin trazabilidad de lote y caducidad en el expediente clínico.",
                    "Ofrecer paquetes quirúrgicos cerrados sin detallar por escrito exclusiones ante complicaciones mayores, terapia intensiva o implantes especiales.",
                    "Participar en comisiones ocultas por referencia, sobreuso de consumibles o fragmentación engañosa de códigos ante aseguradoras.",
                ],
                "perlas": [
                    "En la mayoría de los hospitales los costos fijos dominan el gasto total, pero los costos variables son el área de ahorro inmediato del cirujano.",
                    "Un minuto de quirófano ahorrado con dispositivos carísimos solo genera ganancia financiera real si se convierte en más casos o menos horas extra.",
                    "En hernias limpias la malla sintética macroporosa mantiene el mejor valor clínico-económico frente a mallas biológicas de costo mucho mayor.",
                    "Mantener artículos contingentes cerrados en sala y mostrar precios reales a los cirujanos reduce el desperdicio entre 15 y 25 %.",
                    "La trazabilidad completa de implantes (lote, caducidad, marca y registro COFEPRIS) protege al paciente ante alertas de tecnovigilancia.",
                    "En práctica privada, la transparencia escrita sobre honorarios, tabuladores, deducibles y exclusiones evita conflictos legales y reputacionales.",
                ],
            },
            "guion": {
                "entrada": "Continuamos en Cirugía General R4 abordando la dimensión económica y logística que sostiene a cualquier servicio moderno. Veremos cómo se construyen los costos en quirófano, cómo evaluar tecnología cara con criterio científico, cómo abatir desperdicio mediante tarjetas de preferencia y trazabilidad, y cómo edificar una práctica privada ética en México.",
                "puentes": [
                    "Revisemos primero la arquitectura de costos fijos, variables e indirectos, y qué significa realmente el costo por minuto de quirófano.",
                    "Apliquemos herramientas de economía de la salud: valor en salud, costo-efectividad incremental e impacto presupuestario anual.",
                    "Examinemos con lupa los insumos de alto costo: engrapadoras, mallas sintéticas frente a biológicas, energía avanzada y cirugía robótica.",
                    "Pasemos al ahorro inmediato en sala: depuración de tarjetas de preferencia y visibilidad de precios unitarios entre colegas.",
                    "Veamos cómo las compras consolidadas, la rotación PEPS y la trazabilidad bajo COFEPRIS blindan el inventario y la seguridad del implante.",
                    "Concluyamos con la práctica privada en México: honorarios, aseguradoras, paquetes quirúrgicos bien delimitados y ética profesional innegociable.",
                ],
                "cierre": "La mejor cirugía combina excelencia técnica con administración responsable: usa tecnología costosa cuando realmente cambia el desenlace, evita el desperdicio invisible y gestiona tu práctica privada con absoluta transparencia.",
            },
            "tarjetas": [
                card("¿Qué diferencia a los costos fijos de los costos variables directos dentro de un quirófano?", "Los fijos no cambian por un caso adicional (planta, nómina base, equipos); los variables se consumen solo al operar (suturas, cartuchos, mallas, energía desechable)."),
                card("¿Por qué reducir 10 minutos de cirugía abriendo un dispositivo muy caro puede NO ahorrar dinero al hospital?", "Porque el costo fijo ya está pagado y ese ahorro de tiempo solo genera valor económico real si permite realizar más casos o evitar horas extra."),
                card("¿Qué pregunta responde el análisis de impacto presupuestario frente al estudio de costo-efectividad?", "Costo-efectividad mide valor incremental por beneficio ganado; impacto presupuestario evalúa si el hospital puede costear la adopción anual dado su volumen real."),
                card("En reparación de hernia ventral electiva limpia, ¿qué tipo de malla ofrece la mejor relación costo-efectividad?", "La malla sintética macroporosa de polipropileno, con durabilidad comprobada y costo sustancialmente menor frente a mallas biológicas o biosintéticas."),
                card("¿En qué escenarios quirúrgicos la energía avanzada ultrasónica o bipolar justifica su costo variable?", "En disecciones complejas con alto riesgo de sangrado (colectomía, tiroidectomía, gastrectomía), no de rutina en procedimientos simples como apendicectomía no complicada."),
                card("¿Qué estrategia con las tarjetas de preferencia abate rápidamente el desperdicio en sala?", "Separar artículos esenciales que siempre se abren de artículos contingentes que permanecen cerrados en espera hasta confirmar necesidad transoperatoria."),
                card("¿Por qué compartir costos unitarios reales con los cirujanos reduce la variación de gasto por caso?", "Porque muchos desconocen el precio real de los insumos; la retroalimentación comparativa suele bajar el desperdicio 15–25 % sin sacrificar resultados."),
                card("¿Qué ventaja financiera aporta estandarizar marcas y realizar compras consolidadas en un servicio?", "Aumenta el poder de negociación por volumen en licitaciones, simplifica el inventario, facilita capacitación y reduce el precio unitario de los insumos."),
                card("¿Qué significa el principio PEPS en la gestión de almacén quirúrgico?", "Primeras Entradas, Primeras Salidas: usar primero los lotes con vencimiento más próximo para prevenir caducidad y mermas silenciosas."),
                card("¿Qué datos de trazabilidad deben anotarse en el expediente clínico al colocar un implante quirúrgico en México?", "Marca, modelo, número de lote, fecha de caducidad y registro sanitario vigente ante COFEPRIS para responder ante alertas de tecnovigilancia."),
                card("¿Cuál es el principal riesgo financiero de un paquete quirúrgico cerrado en práctica privada?", "No delimitar por escrito las exclusiones ante complicaciones mayores, estancias prolongadas en UCI, hemoderivados extraordinarios o implantes especiales."),
                card("¿Qué prácticas económicas se consideran faltas éticas graves en la relación del cirujano con aseguradoras o proveedores?", "Comisiones ocultas por referencia, sobreuso de consumibles de alto costo por incentivo comercial, duplicidad innecesaria y fragmentación artificial de códigos."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En el estado de resultados de un hospital, ¿cuáles corresponden a costos variables directos de una colecistectomía laparoscópica?",
                    [
                        ("La depreciación del edificio y la nómina mensual fija de vigilancia", False, "Son costos fijos e indirectos independientes del número puntual de casos."),
                        ("Clips, suturas, trocares desechables, bolsas de extracción y fármacos anestésicos consumidos en ese caso", True, "Exacto: los costos variables directos dependen exclusivamente de ejecutar ese procedimiento concreto."),
                        ("La renta mensual del estacionamiento del hospital", False, "Es un costo fijo general no atribuible directamente a cada cirugía."),
                        ("La póliza anual de seguro del inmueble hospitalario", False, "Constituye un gasto fijo administrativo."),
                    ],
                ),
                preg(
                    2,
                    "Un representante comercial ofrece un nuevo sellador que ahorra 8 minutos en una cirugía de bajo volumen a cambio de un incremento de 9,000 pesos por caso, sin disminuir complicaciones ni estancia. ¿Cuál es la evaluación económica correcta?",
                    [
                        ("No genera valor incremental ni ahorro real si esos 8 minutos no permiten agregar casos ni eliminar horas extra", True, "Exacto: el costo adicional es tangible mientras el tiempo recuperado sin uso productivo no compensa el gasto fijo ya erogado."),
                        ("Debe adquirirse obligatoriamente porque toda innovación reciente es costo-efectiva", False, "La novedad tecnológica nunca equivale automáticamente a mayor valor clínico o económico."),
                        ("Debe aplicarse incluso en drenajes de abscesos cutáneos simples", False, "Incrementa el desperdicio sin ningún beneficio clínico."),
                        ("Garantiza automáticamente la reducción de la mortalidad ajustada por riesgo", False, "No existe evidencia de reducción de mortalidad en ese escenario."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál es la conducta basada en evidencia y economía de la salud al seleccionar mallas para una hernioplastía ventral electiva en campo quirúrgico limpio?",
                    [
                        ("Utilizar sistemáticamente mallas biológicas para disminuir el tiempo de anestesia", False, "Multiplica el costo sin superioridad demostrada sobre mallas sintéticas en campo limpio."),
                        ("No colocar malla en ninguna hernia mayor de 5 cm", False, "Eleva drásticamente la tasa de recurrencia y reoperaciones costosas."),
                        ("Preferir malla sintética macroporosa de polipropileno por su durabilidad y bajo costo, reservando alternativas costosas para casos excepcionales justificados", True, "Correcto: maximiza eficacia a largo plazo con excelente eficiencia presupuestaria."),
                        ("Elegir el implante según el patrocinio educativo ofrecido al equipo", False, "Constituye conflicto de interés y vulnera la ética médica."),
                    ],
                ),
                preg(
                    4,
                    "Al revisar los costos de la misma intervención entre cinco cirujanos, uno gasta el doble en materiales porque solicita abrir tres engrapadoras y dos selladores 'por si se ocupan'. ¿Qué medida de gestión resulta más efectiva?",
                    [
                        ("Cerrar el quirófano permanentemente para ese procedimiento", False, "Desproporcionado y perjudica la atención a la población."),
                        ("Prohibir por decreto todo uso de engrapadoras en el hospital incluso en resecciones complejas", False, "Compromete la seguridad en casos donde sí aportan valor real."),
                        ("Ocultar los precios para evitar incomodar a los especialistas", False, "La falta de transparencia perpetúa el desperdicio."),
                        ("Actualizar la tarjeta de preferencia colocando los artículos contingentes en estado cerrado en espera y compartir los costos unitarios reales con el equipo", True, "Exacto: conserva autonomía clínica para urgencias reales mientras elimina aperturas innecesarias y mermas."),
                    ],
                ),
                preg(
                    5,
                    "¿Qué práctica logística de inventario minimiza la caducidad de suturas especiales y mallas protésicas en la bodega de quirófano?",
                    [
                        ("Almacenar siempre los lotes nuevos al frente y consumir los recién llegados primero", False, "Dejar atrás los lotes antiguos acelera pérdidas por caducidad."),
                        ("Aplicar rotación PEPS (primeras entradas, primeras salidas) con alertas digitales de caducidad a 90 y 60 días", True, "Correcto: asegura consumo oportuno del material más antiguo y evita mermas costosas."),
                        ("Comprar cinco años de inventario en un solo pago sin revisar rotación", False, "Inmoviliza capital y dispara el riesgo de caducidad y obsolescencia."),
                        ("Retirar las fechas de vencimiento para poder utilizar el stock remanente", False, "Riesgo sanitario grave e ilegal."),
                    ],
                ),
                preg(
                    6,
                    "Tras implantar una malla protésica permanente en una cirugía de pared abdominal, ¿qué elemento documental es obligatorio por razones de tecnovigilancia en México?",
                    [
                        ("Guardar el empaque vacío únicamente en el escritorio personal del cirujano", False, "No asegura acceso institucional ni trazabilidad en el expediente."),
                        ("Anotar solo el color de la malla sin especificar fabricante ni caducidad", False, "Resulta insuficiente ante un retiro sanitario de lote."),
                        ("Registrar marca, modelo, número de lote, fecha de caducidad y verificar registro sanitario COFEPRIS vigente dentro del expediente clínico", True, "Exacto: permite rastrear de inmediato a los pacientes afectados ante cualquier alerta sanitaria."),
                        ("Entregar la etiqueta adhesiva al camillero sin anexarla a la hoja quirúrgica", False, "Rompe la cadena de trazabilidad clínica y legal."),
                    ],
                ),
                preg(
                    7,
                    "Respecto al uso de plataformas robóticas en un departamento de Cirugía General, ¿qué criterio económico-clínico respalda una adquisición sostenible?",
                    [
                        ("Operar todas las colecistectomías simples con robot aunque aumente costo y tiempo", False, "No demuestra valor incremental frente a la laparoscopía convencional."),
                        ("Concentrar su uso en procedimientos complejos de alto valor anatómico y volumen suficiente, midiendo resultados y costo total del episodio", True, "Exacto: diluye costos fijos de capital y maximiza el beneficio clínico en cirugías técnicamente demandantes."),
                        ("Adquirirlo exclusivamente como estrategia publicitaria sin plan de capacitación", False, "Exacerba costos y aumenta riesgos durante la curva de aprendizaje."),
                        ("Ignorar el costo anual de consumibles y mantenimiento en el presupuesto", False, "El mantenimiento y desechables suelen superar rápidamente el impacto del capital inicial."),
                    ],
                ),
                preg(
                    8,
                    "En la práctica privada con aseguradoras de gastos médicos en México, ¿qué conducta promueve sostenibilidad financiera y ética profesional?",
                    [
                        ("Acordar honorarios, tabuladores, deducibles, exclusiones y justificación clínica por escrito antes del procedimiento, facturando solo actos reales", True, "Exacto: la transparencia previa evita conflictos con paciente y pagador y resguarda la integridad ética."),
                        ("Dividir un único procedimiento en tres códigos ficticios para aumentar el reembolso", False, "Es fraude a la aseguradora y una grave falta ética y legal."),
                        ("Aceptar comisiones ocultas de un proveedor por elegir su engrapadora más costosa", False, "Corrompe la independencia prescriptiva en perjuicio del paciente."),
                        ("Informar al paciente el monto de los honorarios una semana después de la cirugía", False, "Genera inconformidad legítima, quejas y litigios evitables."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Comité de insumos: tecnología de alto costo y control de desperdicio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Integras el comité de tecnología de tu hospital. Se solicita presupuesto para comprar mallas biológicas de rutina en hernias limpias y aprobar energía avanzada universal en todas las apendicectomías. ¿Qué criterio usas para dictaminar?",
                        "opciones": [
                            {"t": "Aprobar todo sin análisis porque la industria afirma que reduce molestias", "ok": False, "ir": "n1", "fb": "Descapitaliza el presupuesto hospitalario sin respaldo científico sólido."},
                            {"t": "Aplicar evaluación de costo-efectividad e impacto presupuestario: mantener malla sintética macroporosa y energía convencional en casos simples, reservando insumos caros a indicaciones complejas justificadas", "ok": True, "ir": "n2", "fb": "Exacto: alineas evidencia clínica real con sostenibilidad financiera del servicio."},
                            {"t": "Rechazar indefinidamente toda tecnología avanzada sin excepción", "ok": False, "ir": "n1", "fb": "También es erróneo negar selladores o engrapadoras en resecciones mayores donde sí aportan valor."},
                        ],
                    },
                    "n2": {
                        "texto": "Al revisar la bodega de quirófano detectas suturas vencidas de baja rotación y apertura masiva de consumibles que regresan intactos a la basura. ¿Qué dos medidas despliegas de inmediato?",
                        "opciones": [
                            {"t": "Rotación PEPS con alertas de caducidad y actualización de tarjetas de preferencia separando artículos esenciales abiertos de contingentes cerrados en espera", "ok": True, "ir": "n3", "fb": "Excelente gestión logística: frenas mermas de almacén y recortas desperdicio intraoperatorio sin limitar seguridad."},
                            {"t": "Reutilizar suturas caducadas y reesterilizar trocares desechables sin norma", "ok": False, "ir": "n2", "fb": "Peligroso e ilegal: viola COFEPRIS y eleva el riesgo infeccioso."},
                            {"t": "Ocultar los datos de mermas para evitar cuestionamientos de dirección", "ok": False, "ir": "n2", "fb": "Impide corregir pérdidas económicas crónicas."},
                        ],
                    },
                    "n3": {
                        "texto": "Al iniciar tu práctica privada vespertina diseñarás paquetes de colecistectomía y hernioplastía. ¿Cómo proteges financieramente tanto al paciente como a tu clínica?",
                        "opciones": [
                            {"t": "Publicar una tarifa verbal aproximada sin aclarar qué incluye", "ok": False, "ir": "n3", "fb": "Fuente segura de disputas ante cualquier hallazgo inesperado."},
                            {"t": "Incluir comisiones por enviar al paciente a laboratorios específicos sin declararlo", "ok": False, "ir": "n3", "fb": "Vulnera la ética profesional y la confianza del paciente."},
                            {"t": "Redactar paquetes claros basados en costos reales incluyendo exclusiones ante complicaciones/UCI, carta de autorización con aseguradora y consentimiento financiero previo firmado", "ok": True, "ir": "fin", "fb": "Impecable: combinas transparencia, viabilidad financiera y apego ético total."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor R4. Dominaste costos quirúrgicos, evaluación de valor en tecnologías caras, control de desperdicio bajo COFEPRIS y sostenibilidad ética en práctica privada.",
                    },
                },
            },
            "guias": [
                {"nombre": "ISPOR — Good Practices for Outcomes Research & Budget Impact Analysis", "anio": 2024, "url": "https://www.ispor.org/"},
                {"nombre": "NICE — Health Technology Evaluations and Appraisal Methods", "anio": 2024, "url": "https://www.nice.org.uk/about/what-we-do/our-programmes/nice-guidance/nice-technology-appraisal-guidance"},
                {"nombre": "COFEPRIS — Regulación sanitaria de dispositivos médicos y tecnovigilancia", "anio": 2024, "url": "https://www.gob.mx/cofepris"},
                {"nombre": "OECD — Health Financing and Hospital Efficiency Indicators", "anio": 2023, "url": "https://www.oecd.org/en/topics/health.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b5-seguridad-paciente-cultura-justa",
            "numero": 4,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Seguridad del paciente y cultura justa en cirugía",
            "subtitulo": "MISP y AESP del CSG, Lista de Verificación OMS, prevención de error de sitio y objetos retenidos, incendios en quirófano, ayudas cognitivas Stanford/Ariadne y cultura justa",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Pausa quirúrgica OMS, marcado de sitio correcto, conteo estricto con radiografía ante discrepancia, prevención de incendio, ayudas cognitivas de crisis y cultura justa",
            "preguntaInicial": "Al final de una laparotomía de urgencia por trauma, con el paciente estable y listo para cerrar piel, la enfermera instrumentista informa que falta una compresa abdominal en el conteo final; tú crees haber revisado el abdomen con cuidado: ¿cuál es tu conducta inmediata obligatoria, cómo evitas que vuelva a ocurrir y cómo distingues un error humano de una conducta de riesgo al analizar el caso?",
            "resumen": {
                "intro": "El quirófano es un entorno de alta complejidad y tolerancia cero ante eventos centinela evitables como operar el sitio equivocado, retener una gasa o desatar un incendio sobre el paciente. La seguridad moderna reconoce que las personas capacitadas también cometen errores; por ello construye barreras redundantes independientes de la memoria individual. Dominar las Metas Internacionales y las Acciones Esenciales mexicanas, ejecutar activamente la pausa quirúrgica OMS, gestionar con rigor cada discrepancia de conteo, desplegar ayudas cognitivas de crisis y liderar bajo cultura justa define la madurez del cirujano R4.",
                "secciones": [
                    {
                        "titulo": "MISP, Acciones Esenciales CSG y Lista de Verificación de Cirugía Segura OMS",
                        "rotulos": [
                            "MISP y AESP 2023",
                            "Entrada antes de inducción",
                            "Pausa antes de incisión",
                            "Salida antes de abandonar sala",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b5-svg-seguridad-cultura-justa",
                            "Sistema integral de seguridad en quirófano: pausa quirúrgica OMS, conteo estricto con radiografía ante discrepancia, prevención de incendios, protocolos de crisis y cultura justa.",
                        ),
                        "puntos": [
                            "Las Metas Internacionales de Seguridad del Paciente y las ocho Acciones Esenciales para la Seguridad del Paciente del Consejo de Salubridad General en México (edición 2023) estructuran las barreras fundamentales: identificación con dos datos, comunicación efectiva con lectura confirmatoria, seguridad en medicamentos de alto riesgo, seguridad en procedimientos, higiene de manos, prevención de caídas, registro de eventos y cultura de seguridad.",
                            "La Lista de Verificación de Cirugía Segura de la OMS no es un formulario burocrático, sino una herramienta de comunicación en equipo dividida en tres momentos obligatorios. En la Entrada, antes de inducir anestesia, se confirma identidad del paciente, sitio y procedimiento, consentimiento, marcado visible, funcionamiento del oxímetro, alergias conocidas, vía aérea difícil y riesgo estimado de sangrado mayor a 500 mL.",
                            "En la Pausa quirúrgica, antes de la incisión cutánea, todo el equipo detiene brevemente sus tareas para presentarse por nombre y rol, reconfirmar verbalmente paciente, procedimiento y lateralidad, verificar antibiótico profiláctico administrado en los últimos 60 minutos, revisar imágenes esenciales visibles y anticipar pasos críticos, duración estimada y disponibilidad de sangre o equipos especiales.",
                            "En la Salida, antes de que el enfermo abandone la sala, se confirma el nombre exacto del procedimiento realizado, el cierre completo del conteo de gasas, compresas, agujas e instrumental, el etiquetado correcto de piezas quirúrgicas con lectura en voz alta, cualquier falla de equipamiento y los puntos clave para la recuperación en UCPA o cuidados intensivos.",
                        ],
                    },
                    {
                        "titulo": "Prevención de cirugía en paciente, sitio o procedimiento erróneo",
                        "rotulos": [
                            "Verificación cruzada preoperatoria",
                            "Marcado preoperatorio activo",
                            "Pausa real sin distracciones",
                            "Empoderamiento del equipo",
                        ],
                        "puntos": [
                            "Los eventos de cirugía en sitio, paciente o procedimiento erróneo son completamente prevenibles y se clasifican como eventos centinela de máxima gravedad. Su prevención sigue el Protocolo Universal en tres pasos secuenciales: verificación preoperatoria de documentos e imagen, marcado inequívoco del sitio quirúrgico y pausa quirúrgica inmediata antes de realizar la incisión cutánea o introducir energía.",
                            "El marcado aplica a toda estructura con lateralidad, órganos pares, múltiples niveles anatómicos o lesiones múltiples. Debe realizarlo preferentemente el cirujano que ejecutará la operación, con el paciente despierto e involucrado siempre que sea posible, empleando marcador indeleble resistente a la asepsia y con un símbolo inequívoco cercano al sitio; debe evitarse la letra X porque puede interpretarse ambiguamente como no operar.",
                            "Las imágenes diagnósticas en pantalla deben corresponder inequívocamente al paciente, con fecha y orientación verificadas durante la pausa quirúrgica. En casos con cambios de posición intraoperatoria —por ejemplo decúbito lateral o prono— o múltiples cirujanos relevándose, conviene repetir una verificación explícita de lateralidad después de colocar campos estériles y antes de la primera maniobra irreversible.",
                            "La barrera final más poderosa es una cultura donde cualquier miembro del equipo —residente menor, estudiante, anestesiólogo o circulante— tenga la autorización explícita de detener la incisión si detecta una discrepancia sin temor a represalias. Una pausa ejecutada mientras alguien acomoda cables o escucha música pierde por completo su capacidad protectora y convierte el protocolo en una simulación peligrosa. Reforzar verbalmente y agradecer cuando un colaborador señala una duda consolida la seguridad psicológica real dentro de todo el quirófano.",
                        ],
                    },
                    {
                        "titulo": "Prevención de objetos quirúrgicos retenidos y protocolo ante discrepancia",
                        "rotulos": [
                            "Conteo estricto estandarizado",
                            "Material radiopaco y trazabilidad",
                            "Conducta ante conteo discrepante",
                            "Radiografía intraoperatoria obligatoria",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Disciplina de campo estéril, organización visual de instrumental y conteo ordenado de gasas y compresas como barrera primaria en quirófano.",
                        ),
                        "puntos": [
                            "La retención inadvertida de cuerpos extraños quirúrgicos —principalmente compresas y gasas, aunque también agujas, cintas umbilicales o fragmentos de instrumental— genera sepsis, fístulas, obstrucción, reoperaciones y litigios prácticamente indefendibles. Sus factores de riesgo incluyen cirugía de urgencia, cambios inesperados de procedimiento, hemorragia masiva, obesidad, múltiples cavidades y relevo de enfermería durante la intervención.",
                            "La prevención exige contar exclusivamente material textil con hilo radiopaco, nunca cortar gasas ni introducirlas sueltas sin control, y efectuar conteos audibles y visuales compartidos entre instrumentista y circulante en momentos clave: al inicio, al agregar material, antes de cerrar cualquier cavidad interna como útero o tórax, al cerrar fascia y al concluir piel, además de cada relevo de personal. Mantener un registro visual ordenado en pizarrón o bolsas transparentes compartimentadas permite detectar al instante cualquier pieza faltante antes de concluir el acto.",
                            "Ante cualquier discrepancia en el conteo, el principio es innegociable: nunca asumir un error aritmético ni cerrar definitivamente. El equipo suspende el cierre, el cirujano inspecciona metódicamente la cavidad quirúrgica incluyendo recesos subdiafragmáticos, correderas y pelvis, y simultáneamente la circulante revisa mesas, bolsas de basura, sábanas, suelo y cubetas de succión.",
                            "Si el conteo permanece incorrecto tras la búsqueda exhaustiva —o cuando la gravedad extrema obligó a cerrar de urgencia en control de daños— es obligatorio obtener una radiografía intraoperatoria de toda el área quirúrgica con interpretación inmediata por cirujano o radiólogo antes de concluir el traslado o despertar al paciente, documentando fielmente el hallazgo y la acción ejecutada en la nota posoperatoria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el cierre de fascia tras una hemicolectomía derecha abierta falta una aguja curva grande en el conteo. No se observa en la mesa ni en el suelo. ¿Cuál es la conducta correcta?",
                            "respuesta": "Detener el cierre, informar a todo el equipo, revisar meticulosamente campo quirúrgico, sábanas y recipientes con imán si se dispone, y si continúa sin aparecer solicitar radiografía intraoperatoria de alta resolución del campo antes de terminar el procedimiento, dejando registro completo.",
                        },
                    },
                    {
                        "titulo": "Prevención de incendios en quirófano y manejo de la triada de fuego",
                        "rotulos": [
                            "Triada oxidante-ignición-combustible",
                            "Secado de antiséptico alcohólico",
                            "Control de oxígeno suplementario",
                            "Respuesta inmediata al conato",
                        ],
                        "puntos": [
                            "El incendio en quirófano es un evento devastador pero prevenible cuando se gestionan simultáneamente los tres elementos de la triada de fuego: un oxidante como oxígeno enriquecido u óxido nitroso, una fuente de ignición como electrocirugía monopolar, láser o fibra óptica caliente, y un combustible como soluciones alcohólicas, gasas, campos quirúrgicos, vello corporal o tubos endotraqueales.",
                            "El mayor riesgo ocurre en cirugías de cabeza, cuello y tórax superior o cuando se utiliza oxígeno suplementario en paciente bajo sedación con cánula nasal. Para minimizarlo deben aplicarse medidas estrictas: coordinar con anestesia la reducción de fracción inspirada de oxígeno al mínimo tolerado (idealmente menor a 30 % en vía aérea abierta), sellar campos para impedir acumulación bajo lonas y evitar colocar puntas monopolares encendidas sobre campos secos.",
                            "Las soluciones antisépticas con clorhexidina en base alcohólica son superiores para prevenir infección, pero altamente inflamables hasta evaporarse por completo. Es obligatorio respetar al menos tres minutos de secado total al aire —y más tiempo en pliegues o zonas con vello— evitando escurrimientos o charcos debajo de la espalda, ombligo o sábanas antes de acercar cualquier fuente de energía.",
                            "Si estalla un incendio sobre el paciente se aplica de inmediato una respuesta coordinada: retirar campos incendiados, apagar o desconectar la fuente de oxígeno hacia la vía aérea en caso de fuego endotraqueal y retirar el tubo si arde, extinguir llamas sobre tejidos con solución salina estéril o agua, usar extintor adecuado en el entorno, atender lesiones térmicas y reportar formalmente el evento. Practicar estos roles con antelación entre anestesia, cirugía y enfermería evita segundos de parálisis crítica cuando aparece humo o flama.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una resección de lesión cutánea facial bajo sedación con cánula nasal de oxígeno a 4 L/min, aplicas clorhexidina alcohólica y el equipo solicita encender el cauterio monopolar de inmediato. ¿Qué riesgo identificas y qué modificas antes de incidir?",
                            "respuesta": "Se reúnen oxidante enriquecido, combustible húmedo e ignición (riesgo máximo de incendio). Debes esperar mínimo tres minutos de secado total sin acumulaciones, reducir el oxígeno al mínimo tolerado o cambiar a aire ambiente, y emplear energía bipolar o bisturí frío si es factible.",
                        },
                    },
                    {
                        "titulo": "Protocolos de crisis y ayudas cognitivas de Stanford y Ariadne Labs",
                        "rotulos": [
                            "Limitación de la memoria en estrés",
                            "Listas Stanford y Ariadne",
                            "Lector dedicado en la crisis",
                            "Debriefing inmediato poscrisis",
                        ],
                        "puntos": [
                            "Durante una emergencia intraoperatoria de baja frecuencia y alta letalidad —como hipertermia maligna, embolia gaseosa masiva, anafilaxia severa, intoxicación por anestésico local, hemorragia masiva o paro intraoperatorio— la sobrecarga cognitiva estrecha la atención y provoca omisiones críticas incluso en cirujanos y anestesiólogos experimentados.",
                            "Las ayudas cognitivas estructuradas, como el Emergency Manual de Stanford y las Operating Room Crisis Checklists de Ariadne Labs, funcionan como listas de acción paso a paso en formato físico laminado dentro de cada quirófano. Su eficacia radica en presentar dosificaciones exactas, prioridades inmediatas y diagnósticos diferenciales con tipografía clara de lectura rápida sin depender de búsquedas en internet.",
                            "El éxito de estas listas exige asignar explícitamente un lector dedicado distinto del líder quirúrgico principal, quien lee cada paso en voz alta, espera confirmación verbal y verifica que ninguna medida salvadora —por ejemplo dantroleno, emulsión lipídica, adrenalina, activación de transfusión masiva o compresión aórtica— se omita mientras se controla la escena.",
                            "Practicar estos protocolos mediante simulación interprofesional de alta fidelidad entrena tanto el conocimiento técnico como la comunicación en bucle cerrado: orden dirigida por nombre, repetición exacta y confirmación al ejecutarse. Al concluir toda crisis real se efectúa una reunión breve de análisis inmediato para atender el impacto emocional del equipo y capturar aprendizajes del sistema.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una tiroidectomía bajo anestesia general se eleva abruptamente el CO2 espirado, aparece taquicardia inexplicable, rigidez muscular e hipertermia. ¿Cómo utilizas las ayudas cognitivas en la crisis?",
                            "respuesta": "Activar de inmediato el protocolo de hipertermia maligna del manual Stanford o Ariadne con un lector dedicado, suspender agentes gatillo, pedir carro de crisis y dantroleno, hiperventilar con oxígeno al 100 %, enfriar activamente y mantener comunicación en bucle cerrado.",
                        },
                    },
                    {
                        "titulo": "Cultura justa y herramientas de análisis sistémico de incidentes",
                        "rotulos": [
                            "Error humano inadvertido",
                            "Conducta de riesgo",
                            "Conducta temeraria deliberada",
                            "ACR y AMFE preventivo",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Aplicación de análisis causa raíz tras eventos adversos y análisis modal de fallos y efectos preventivo dentro de una cultura justa en salud.",
                        ),
                        "puntos": [
                            "La cultura justa rechaza tanto la culpa ciega ante cualquier error como la impunidad total frente a violaciones peligrosas. Diferencia tres categorías conductuales para orientar la respuesta institucional: error humano (desliz o equivocación no intencional), conducta de riesgo (elección donde no se percibe el peligro o se normalizó un atajo) y conducta temeraria (desprecio consciente e injustificable de un riesgo sustancial).",
                            "Frente al error humano inadvertido se consuela al profesional y se rediseña el sistema para hacer más difícil que el fallo se repita. Ante una conducta de riesgo —como omitir la pausa quirúrgica por prisa cotidiana— corresponde entrenamiento, eliminación de incentivos perversos y refuerzo normativo. Únicamente la conducta temeraria deliberada, como falsificar conteos o acudir intoxicado a operar, amerita medida disciplinaria formal.",
                            "Fomentar el reporte voluntario y confidencial de cuasifallas —incidentes detectados antes de alcanzar al paciente— multiplica la inteligencia preventiva del hospital. Para analizar eventos centinela consumados se utiliza el análisis causa raíz (ACR) enfocado en barreras fallidas, factores humanos y diseño del entorno; de manera prospectiva, el análisis modal de fallos y efectos (AMFE) permite anticipar y bloquear vulnerabilidades antes del daño.",
                            "En el departamento quirúrgico, el respaldo a las segundas víctimas —cirujanos o enfermeras profundamente afectados por un evento adverso grave— completa el círculo de la cultura justa. Acompañar psicológicamente al equipo, comunicar con honestidad y empatía al paciente y su familia y corregir las fallas estructurales previene tanto la ocultación defensiva como la deserción profesional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz de decisión en Cultura Justa para incidentes quirúrgicos",
                    "columnas": ["Tipo de conducta", "Rasgo esencial", "Ejemplo en quirófano", "Respuesta institucional"],
                    "filas": [
                        ["Error humano", "Fallo o desliz inadvertido sin intención", "Confundir involuntariamente dos ampollas idénticas LASA", "Consolar al profesional y rediseñar el sistema"],
                        ["Conducta de riesgo", "Elección de atajo sin percibir riesgo real", "Omitir pausa OMS por presión habitual de tiempo", "Entrenar, eliminar incentivos de prisa y monitorear"],
                        ["Conducta temeraria", "Desprecio consciente de un riesgo sustancial", "Firmar conteo completo sabiendo que falta compresa", "Sanción disciplinaria proporcional y rendición"],
                        ["Cuasifalla", "Detectada antes de alcanzar al paciente", "Corregir marcado lateral antes de incidir piel", "Agradecer reporte y reforzar barreras"],
                    ],
                },
                "banderas_rojas": [
                    "Cerrar definitivamente una cavidad quirúrgica ante conteo discrepante sin búsqueda exhaustiva ni radiografía intraoperatoria obligatoria.",
                    "Ejecutar la pausa quirúrgica de manera mecánica o posterior a la incisión, o utilizar una 'X' ambigua para marcar lateralidad.",
                    "Acercar electrocirugía monopolar antes de esperar el secado completo del antiséptico alcohólico o en ambiente enriquecido con oxígeno.",
                    "Improvisar de memoria durante una crisis intraoperatoria rara sin activar las ayudas cognitivas ni designar lector dedicado.",
                    "Castigar públicamente el error humano inadvertido, destruyendo el reporte voluntario de cuasifallas y promoviendo el ocultamiento defensivo.",
                ],
                "perlas": [
                    "La lista OMS exige tres pausas activas reales: Entrada, Pausa quirúrgica antes de incisión y Salida antes de abandonar la sala.",
                    "El marcado preoperatorio lo realiza preferentemente el cirujano con el paciente despierto usando un signo inequívoco distinto de una 'X'.",
                    "Discrepancia de conteo significa detener cierre, búsqueda sistemática en cavidad y sala, y radiografía intraoperatoria si persiste la duda.",
                    "Para prevenir fuego en quirófano, deja secar al menos tres minutos el antiséptico alcohólico y reduce la FiO2 en cirugías de cabeza, cuello o tórax.",
                    "Las ayudas cognitivas de Stanford y Ariadne Labs salvan vidas en crisis raras cuando se designa un lector dedicado y comunicación en bucle cerrado.",
                    "Cultura justa no es impunidad: consuela el error humano, entrena la conducta de riesgo y sanciona únicamente la conducta temeraria deliberada.",
                ],
            },
            "guion": {
                "entrada": "La destreza quirúrgica sin barreras de seguridad deja al paciente expuesto a eventos catastróficos prevenibles. En este cuarto tema revisaremos las Acciones Esenciales mexicanas, la lista OMS, la prevención de error de sitio y objetos retenidos, el control de incendios en quirófano, los protocolos de crisis y los pilares de la cultura justa.",
                "puentes": [
                    "Empecemos por las metas de seguridad y la ejecución genuina de los tres momentos de la lista de verificación quirúrgica de la OMS.",
                    "Revisemos cómo blindar el sitio, el paciente y el procedimiento correcto mediante marcado inequívoco y empoderamiento del equipo.",
                    "Abordemos uno de los eventos centinela más temidos: el conteo estricto y el protocolo obligatorio ante una discrepancia textil o de agujas.",
                    "Controlar la triada de fuego salva vida y función: veamos cómo prevenir y responder a incendios sobre el paciente en quirófano.",
                    "Exploremos las ayudas cognitivas de Stanford y Ariadne Labs para gobernar crisis intraoperatorias raras sin depender de la memoria.",
                    "Cerremos integrando la cultura justa, el análisis causa raíz y el AMFE para aprender del sistema sin castigar errores humanos inevitables.",
                ],
                "cierre": "La seguridad quirúrgica real se demuestra cuando frenas una incisión dudosa, no cierras con un conteo incompleto, sacas la lista en plena crisis y proteges a quien reporta una falla para cuidar mejor al próximo paciente.",
            },
            "tarjetas": [
                card("En la ejecución activa de la Lista OMS de Cirugía Segura, ¿qué tres pausas dividen el acto operatorio y qué verifica cada una?", "Entrada (antes de inducción: identidad, sitio, alergias, vía aérea y sangrado), Pausa quirúrgica (antes de incisión: equipo, antibiótico e imagen) y Salida (antes de salir: conteo, pieza y cuidados)."),
                card("¿Quién debe realizar preferentemente el marcado preoperatorio del sitio quirúrgico y qué símbolo debe evitarse?", "El cirujano que realizará la intervención con el paciente despierto e involucrado; se evita la 'X' por su ambigüedad y se emplea un marcador indeleble resistente a asepsia."),
                card("¿Cuáles son los factores de riesgo más asociados a retención inadvertida de objetos quirúrgicos?", "Cirugía de urgencia, cambios inesperados de procedimiento, hemorragia masiva, obesidad, múltiples cavidades abiertas y relevos de enfermería durante la cirugía."),
                card("¿En qué momentos deben ejecutarse los conteos estrictos de gasas, compresas, agujas e instrumental?", "Al inicio, al añadir nuevo material, antes de cerrar cada cavidad interna, al cerrar fascia, al terminar piel y en cada relevo de personal."),
                card("¿Cuál es el paso obligatorio si un conteo quirúrgico sigue discrepante tras búsqueda exhaustiva en campo y sala?", "No cerrar definitivamente y obtener una radiografía intraoperatoria inmediata que cubra el área quirúrgica, con lectura documentada antes de despertar al paciente."),
                card("¿Qué tres componentes forman la triada de fuego en el quirófano?", "Un oxidante (oxígeno u óxido nitroso), una fuente de ignición (electrocirugía, láser, fibra óptica) y un combustible (alcohol no evaporado, gasas, campos, vello, tubo endotraqueal)."),
                card("¿Qué tiempo mínimo de secado debe respetarse tras aplicar antiséptico alcohólico antes de usar electrocirugía?", "Al menos tres minutos de secado completo al aire (o más en zonas con vello o pliegues), verificando que no queden charcos ni escurrimientos bajo el paciente."),
                card("¿Qué ventaja clínica aportan las ayudas cognitivas Stanford y Ariadne Labs en emergencias intraoperatorias?", "Reducen omisiones causadas por estrés en eventos raros y letales al ofrecer listas claras paso a paso con dosis y prioridades sin depender de la memoria."),
                card("¿Qué rol del equipo potencia al máximo la eficacia de una lista de crisis intraoperatoria?", "Designar un lector dedicado distinto del líder quirúrgico para leer cada acción en voz alta y confirmar ejecución con comunicación en bucle cerrado."),
                card("¿Cuáles son las tres categorías conductuales que distingue la cultura justa ante un incidente?", "Error humano inadvertido (consolar y rediseñar), conducta de riesgo (entrenar y corregir incentivos) y conducta temeraria deliberada (sancionar proporcionalmente)."),
                card("¿En qué se diferencia el análisis causa raíz (ACR) del análisis modal de fallos y efectos (AMFE)?", "El ACR es reactivo y analiza un evento centinela ya ocurrido para corregir barreras; el AMFE es prospectivo e identifica vulnerabilidades antes de que ocurra el daño."),
                card("¿Por qué el reporte de cuasifallas resulta tan valioso para un departamento de Cirugía General?", "Porque revela brechas del sistema antes de lesionar al paciente, permitiendo fortalecer barreras preventivas con una frecuencia mucho mayor que los eventos centinela."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Durante la Pausa quirúrgica de la OMS (antes de la incisión cutánea), ¿cuál de los siguientes elementos debe confirmarse obligatoriamente en voz alta con todo el equipo?",
                    [
                        ("Nombre completo y rol, paciente, procedimiento, sitio marcado, profilaxis antibiótica en los últimos 60 minutos, imágenes clave y pasos críticos", True, "Exacto: son los pilares comunicativos del segundo momento OMS para prevenir error de sitio, infección y fallas anticipables."),
                        ("El conteo final de gasas y el etiquetado de la pieza de patología", False, "Corresponden a la Salida, antes de que el paciente deje el quirófano."),
                        ("El número de seguro fiscal del cirujano ayudante", False, "Irrelevante para la seguridad clínica intraoperatoria."),
                        ("Únicamente el tipo de música seleccionada para la sala", False, "Distrae del objetivo crítico de la pausa y debe evitarse durante momentos de verificación."),
                    ],
                ),
                preg(
                    2,
                    "En una hernioplastía inguinal derecha programada, el paciente está despierto en el área preoperatoria. ¿Cómo se realiza de forma correcta el marcado de lateralidad?",
                    [
                        ("Dibujar una gran 'X' sobre la ingle izquierda para señalar el lado prohibido", False, "La 'X' genera confusión peligrosa y no debe marcarse el sitio equivocado."),
                        ("Esperar a que el paciente esté dormido bajo campos para preguntar al circulante", False, "Excluye al paciente y anula una barrera esencial del Protocolo Universal."),
                        ("El cirujano involucrado marca el lado derecho con tinta indeleble e inequívoca junto con el paciente despierto, verificando expediente e imagen", True, "Correcto: elimina ambigüedad e involucra activamente al paciente en su propia seguridad."),
                        ("Confiar en que el diagnóstico verbal del familiar es suficiente sin marcar piel", False, "Omite un requisito obligatorio de seguridad en cirugías con lateralidad."),
                    ],
                ),
                preg(
                    3,
                    "Al iniciar el cierre de una laparotomía de urgencia por perforación duodenal, el conteo reporta que falta una compresa abdominal. Una rápida mirada superficial no la encuentra. ¿Cuál es la acción inmediata?",
                    [
                        ("Cerrar la pared abdominal y revisar una radiografía una semana después en consulta", False, "Exponer al paciente a un cuerpo extraño retenido y segunda cirugía evitable es inaceptable."),
                        ("Detener el cierre, realizar búsqueda sistemática en cavidad, mesas, sábanas y cubetas, y si persiste la discrepancia tomar radiografía intraoperatoria obligatoria", True, "Exacto: el protocolo de discrepancia exige búsqueda exhaustiva y verificación por imagen antes de concluir el acto quirúrgico."),
                        ("Anotar en la hoja que 'probablemente salió en un paquete mal contado de fábrica'", False, "Es una suposición insegura y médicamente indefendible."),
                        ("Descontar una compresa limpia de la mesa de reserva para cuadrar el número", False, "Falsificar un conteo constituye conducta temeraria grave."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál combinación intraoperatoria presenta el riesgo más alto de desencadenar un incendio sobre el paciente durante una traqueostomía o biopsia cervical?",
                    [
                        ("Clorhexidina alcohólica ya completamente seca más tijera fría y aire ambiente al 21 %", False, "Carece de combustible húmedo y de ignición térmica con oxígeno enriquecido."),
                        ("Bisturí frío con gasas húmedas en solución salina", False, "Elimina la fuente de ignición y mantiene ambiente húmedo seguro."),
                        ("Uso de cauterio monopolar con solución alcohólica aún húmeda o acumulada y fracción inspirada de oxígeno elevada en vía aérea abierta", True, "Exacto: reúne simultáneamente oxidante concentrado, fuente de ignición y combustible inflamable."),
                        ("Sutura manual con portaagujas convencional en abdomen inferior", False, "No incorpora ignición ni acumulación de oxidante."),
                    ],
                ),
                preg(
                    5,
                    "Durante una laparoscopía se sospecha intoxicación sistémica por anestésico local con arritmia y convulsiones. Con base en los principios de crisis Stanford/Ariadne Labs, ¿qué medida optimiza la respuesta del equipo?",
                    [
                        ("Apagar las luces y trabajar en silencio sin leer ninguna guía para no perder tiempo", False, "Multiplica errores por carga cognitiva en una emergencia rara."),
                        ("Esperar 20 minutos a ver si cede espontáneamente antes de pedir apoyo", False, "Pone en riesgo mortal inmediato al paciente."),
                        ("Dejar que una sola persona decida, lea, prepare emulsión lipídica y ejecute compresiones simultáneamente", False, "Satura a un solo integrante y garantiza omisiones críticas."),
                        ("Abrir la ayuda cognitiva laminada, designar un lector dedicado distinto del líder y comunicarse en bucle cerrado asegurando administración inmediata de emulsión lipídica", True, "Correcto: el lector dedicado y el bucle cerrado previenen omisiones salvadoras bajo estrés extremo."),
                    ],
                ),
                preg(
                    6,
                    "Un residente comete un desliz inadvertido administrando una dosis incorrecta porque dos frascos casi idénticos estaban mezclados en el mismo cajón sin etiquetado de alto riesgo. Bajo el marco de cultura justa, ¿cuál es la respuesta correcta?",
                    [
                        ("Consolar y apoyar al residente mientras se corrige el almacenamiento, el etiquetado y las barreras del sistema para evitar recurrencia", True, "Exacto: un error humano inducido por mal diseño ambiental se aborda con empatía al profesional y rediseño sistémico."),
                        ("Expulsar inmediatamente al residente sin cambiar la organización del cajón", False, "No elimina la causa estructural y garantiza que otro médico vuelva a sufrir el mismo fallo."),
                        ("Ocultar el incidente para evitar que enfermería se entere", False, "Impide el aprendizaje preventivo y viola la transparencia clínica."),
                        ("Declarar que se trató de conducta temeraria intencional", False, "No existe desprecio consciente de un riesgo sino una trampa latente de medicamentos LASA."),
                    ],
                ),
                preg(
                    7,
                    "Un cirujano omite repetidamente la pausa quirúrgica y además firma en falso el conteo textil sabiendo que faltaba una gasa para no esperar la radiografía. Según cultura justa, esto corresponde a:",
                    [
                        ("Error humano inadvertido digno de rediseño exclusivamente", False, "Falsificar un conteo conocido jamás es un desliz accidental."),
                        ("Cuasifalla positiva sin consecuencias", False, "No fue interceptada antes de lesionar ni es una conducta segura."),
                        ("Conducta temeraria deliberada que amerita medida disciplinaria formal y protección inmediata de los pacientes", True, "Exacto: existe elección consciente e injustificable frente a un riesgo grave y falsificación de un registro crítico."),
                        ("Evento esperado normal de la práctica quirúrgica", False, "Constituye una grave transgresión de seguridad y ética."),
                    ],
                ),
                preg(
                    8,
                    "Antes de iniciar el uso de una nueva bomba de infusión quirúrgica en diez salas, el comité quiere detectar posibles fallos de programación y diseñar controles antes de que ocurra algún daño. ¿Qué herramienta corresponde emplear?",
                    [
                        ("Análisis causa raíz (ACR) retrospectivo de un fallecimiento inexistente", False, "El ACR analiza eventos que ya ocurrieron."),
                        ("Análisis modal de fallos y efectos (AMFE) de carácter prospectivo", True, "Correcto: el AMFE mapea pasos del proceso, pondera riesgos potenciales e instala barreras preventivas antes de exponer al paciente."),
                        ("Auditoría financiera exclusiva de facturas del proveedor", False, "No evalúa modos de fallo clínico ni seguridad de uso."),
                        ("Encuesta de satisfacción al egreso hospitalario", False, "Carece de precisión técnica para detectar fallos latentes de equipamiento."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Discrepancia de conteo y respuesta bajo cultura justa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Concluyes una esplenectomía de urgencia por trauma. El paciente está estable con presión de 115/70 mmHg, listo para cerrar piel, pero enfermería reporta que falta una compresa abdominal en el conteo final. ¿Qué haces de inmediato?",
                        "opciones": [
                            {"t": "Cerrar rápido para no prolongar la anestesia y pedir radiografía si desarrolla fiebre semanas después", "ok": False, "ir": "n1", "fb": "Error grave: en un paciente estable jamás se cierra una cavidad dejando sin resolver una discrepancia de conteo."},
                            {"t": "Detener el cierre, realizar búsqueda exhaustiva ordenada en cavidad abdominal (incluido hueco esplénico y pelvis) y simultáneamente revisar mesas, suelo y cubetas de la sala", "ok": True, "ir": "n2", "fb": "Conducta ejemplar: antepones la seguridad del paciente mediante búsqueda metódica en equipo."},
                            {"t": "Pedir que vuelvan a anotar el conteo como completo porque viste la zona limpia", "ok": False, "ir": "n1", "fb": "Falsificar un conteo constituye conducta temeraria grave."},
                        ],
                    },
                    "n2": {
                        "texto": "La compresa sigue sin aparecer tras la inspección directa y la revisión completa de basura y lencería. ¿Cuál es el siguiente paso obligatorio antes de terminar el procedimiento?",
                        "opciones": [
                            {"t": "Solicitar radiografía intraoperatoria portátil que abarque todo el campo quirúrgico con lectura confirmatoria antes de cerrar definitivamente o trasladar al enfermo", "ok": True, "ir": "n3", "fb": "Exacto: la imagen intraoperatoria localiza material radiopaco oculto antes de que ocurra el evento centinela."},
                            {"t": "Despertar al paciente y enviarlo a casa con antibiótico oral preventivo", "ok": False, "ir": "n2", "fb": "Absolutamente inaceptable e inseguro."},
                            {"t": "Reemplazar la compresa faltante con una nueva de otro paquete", "ok": False, "ir": "n2", "fb": "No resuelve la posible retención intracorpórea."},
                        ],
                    },
                    "n3": {
                        "texto": "La radiografía revela la compresa oculta en la corredera parietocólica izquierda, se retira con éxito, el conteo cuadra y el paciente evoluciona sin daño. Al día siguiente diriges la revisión del caso bajo cultura justa. ¿Qué concluyes?",
                        "opciones": [
                            {"t": "Sancionar con despido al instrumentista que avisó honestamente de la discrepancia", "ok": False, "ir": "n3", "fb": "Destruiría el valor de hablar oportunamente y fomentaría encubrimientos futuros."},
                            {"t": "Archivar el hecho sin comentarlo para no manchar el historial del servicio", "ok": False, "ir": "n3", "fb": "Pierdes la oportunidad de corregir factores de riesgo reales en urgencias."},
                            {"t": "Reconocer la alerta oportuna del equipo que evitó el daño, analizar factores del sistema (urgencia, relevo de turno, conteo en pizarrón) y reforzar la barrera preventiva sin castigo", "ok": True, "ir": "fin", "fb": "Liderazgo de excelencia: fortaleces la cultura justa, celebras hablar a tiempo y proteges a futuros pacientes."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con solidez R4. Aplicaste el protocolo de conteo discrepante con radiografía intraoperatoria y convertiste una cuasifalla grave en aprendizaje sistémico bajo cultura justa.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO — Surgical Safety Checklist & Safe Surgery Programme", "anio": 2024, "url": "https://www.who.int/teams/patient-safety/safe-surgery"},
                {"nombre": "Ariadne Labs — Operating Room Crisis Checklists", "anio": 2024, "url": "https://orcc.ariadnelabs.net/"},
                {"nombre": "Stanford Anesthesia Cognitive Aid Group — Emergency Manual", "anio": 2024, "url": "https://emergencymanual.stanford.edu/"},
                {"nombre": "AHRQ PSNet — Patient Safety Primers (Just Culture, RCA & FMEA)", "anio": 2024, "url": "https://psnet.ahrq.gov/"},
                {"nombre": "Consejo de Salubridad General (CSG) — Acciones Esenciales para la Seguridad del Paciente (AESP)", "anio": 2023, "url": "https://www.gob.mx/csg"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b5-marco-medico-legal-nom004-conamed",
            "numero": 5,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Marco médico-legal y responsabilidad profesional del cirujano",
            "subtitulo": "Expediente clínico NOM-004-SSA3-2012, consentimiento informado §10.1, lex artis ad hoc, mala práctica, CONAMED, peritaje quirúrgico, responsabilidad civil/administrativa/penal, seguro y LFPDPPP",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Requisitos del expediente NOM-004-SSA3-2012, lex artis ad hoc, proceso CONAMED, peritaje quirúrgico, responsabilidad civil/penal y protección de datos LFPDPPP",
            "preguntaInicial": "Un paciente evoluciona con lesión de vía biliar tras colecistectomía difícil y presenta una queja formal ante CONAMED alegando que nunca se le explicó ese riesgo y que la nota posoperatoria omite el conteo de gasas y los hallazgos anatómicos: ¿qué documentos de la NOM-004 te resultan críticos, qué elementos analizan los peritos para determinar mala práctica y cómo se desarrolla el procedimiento conciliatorio o arbitral en México?",
            "resumen": {
                "intro": "Todo cirujano general convive con complicaciones inherentes al acto operatorio; sin embargo, una complicación conocida no equivale jurídicamente a mala práctica. La diferencia ante una queja, auditoría o litigio suele decidirse en la calidad científica y ética del expediente clínico, la validez real del consentimiento informado, la comunicación honesta con el paciente y la documentación contemporánea de cada decisión tomada. Dominar la NOM-004-SSA3-2012, el concepto de lex artis ad hoc, las facultades de CONAMED y la protección de datos LFPDPPP constituye un blindaje esencial del ejercicio quirúrgico responsable en México.",
                "secciones": [
                    {
                        "titulo": "Expediente clínico quirúrgico conforme a la NOM-004-SSA3-2012",
                        "rotulos": [
                            "Reglas generales y conservación",
                            "Nota preoperatoria obligatoria",
                            "Nota posoperatoria completa",
                            "Prohibición de alteración tardía",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b5-svg-marco-legal-cirujano",
                            "Estructura médico-legal del cirujano en México: expediente NOM-004-SSA3-2012, lex artis ad hoc, vías de CONAMED, peritaje, responsabilidad profesional y protección de datos LFPDPPP.",
                        ),
                        "puntos": [
                            "La Norma Oficial Mexicana NOM-004-SSA3-2012 es de observancia obligatoria para establecimientos públicos, sociales y privados en todo el país. Establece que las notas deben redactarse en lenguaje técnico médico, con letra legible, sin abreviaturas, con fecha, hora, nombre completo y firma de quien elabora. El expediente es propiedad de la institución o prestador y debe conservarse mínimo cinco años desde el último acto médico; el paciente es titular de sus datos y tiene derecho a un resumen clínico por escrito.",
                            "La nota preoperatoria (§8.4) redactada por el cirujano responsable antes del acto incluye fecha de cirugía, diagnóstico, plan quirúrgico, tipo de intervención planeada, riesgo quirúrgico, cuidados y plan terapéutico preoperatorios y pronóstico. Debe acompañarse de la nota preanestésica y del registro anestésico correspondientes, reflejando una planeación reflexiva y acorde con las guías vigentes.",
                            "La nota posoperatoria (§8.8) se integra al concluir el procedimiento y contiene obligatoriamente diagnóstico preoperatorio y posoperatorio, operación planeada y realizada, descripción precisa de la técnica y hallazgos transoperatorios, reporte explícito del conteo de gasas, compresas e instrumental, incidentes y accidentes, cuantificación de sangrado y transfusiones, estudios transoperatorios, nombres del equipo quirúrgico, estado inmediato, plan posoperatorio, pronóstico, envío de piezas a patología y firma del cirujano responsable.",
                            "Una regla cardinal es la integridad inalterable del registro: quedan estrictamente prohibidas las tachaduras, enmendaduras, borraduras o añadidos retrospectivos para encubrir omisiones. Si se requiere una aclaración legítima posterior, se redacta una nota aclaratoria nueva fechada, firmada y justificada respetando la cronología original; alterar un expediente destruye la credibilidad técnica del médico y puede configurar delitos propios. La misma disciplina aplica a las notas de evolución diaria y a la nota de egreso, donde se detallan signos de alarma y cita de seguimiento.",
                        ],
                    },
                    {
                        "titulo": "Consentimiento informado válido (§10.1) y situaciones de urgencia",
                        "rotulos": [
                            "Proceso comunicativo previo",
                            "Elementos formales §10.1",
                            "Eventos obligatorios específicos",
                            "Excepción real de urgencia",
                        ],
                        "puntos": [
                            "El consentimiento informado no es un formulario de trámite administrativo firmado al subir al camillero, sino la culminación escrita de un diálogo comprensible donde el paciente capaz conoce su diagnóstico, opciones terapéuticas incluida la alternativa no quirúrgica, beneficios esperados, riesgos frecuentes y graves específicos del procedimiento —como fuga, sangrado, lesión biliar o conversión a abierta— y hace preguntas con libertad.",
                            "Conforme al apartado §10.1 de la NOM-004-SSA3-2012, toda carta válida debe incluir nombre de la institución, razón o denominación social, título del documento, lugar y fecha, acto autorizado, riesgos y beneficios esperados, autorización expresa para atender contingencias y urgencias derivadas del acto bajo libertad prescriptiva, además de nombres completos y firmas del paciente (o representante legal), médico tratante y dos testigos.",
                            "La norma exige carta específica como mínimo en ingreso hospitalario, procedimientos de cirugía mayor, anestesia general o regional, salpingoclasia o vasectomía, donación de órganos, investigación clínica, amputaciones o mutilación y procedimientos diagnósticos o terapéuticos de alto riesgo. Un consentimiento genérico en blanco o sin detallar riesgos inherentes resulta jurídicamente débil e incapaz de respaldar al cirujano ante una complicación esperada.",
                            "En una urgencia verdadera donde peligra de forma inmediata la vida o la función del órgano y el paciente está inconsciente sin familiar o representante legal disponible, la ley permite intervenir para salvarlo. Aun así, debe asentarse detalladamente la justificación médica en el expediente, procurando la firma concurrente de al menos dos médicos cuando las circunstancias lo permitan, e informar puntualmente a la familia apenas sea localizable.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colecistectomía laparoscópica electiva con consentimiento genérico que solo dice 'cirugía abdominal', ocurre una lesión de vía biliar que exige conversión a abierta. ¿Qué vulnerabilidad jurídica revela este caso?",
                            "respuesta": "Falta especificidad conforme al §10.1 de NOM-004: no documenta el acto exacto autorizado, la posibilidad de conversión abierta ni los riesgos inherentes de lesión biliar o fístula, debilitando gravemente la defensa sobre deber de información.",
                        },
                    },
                    {
                        "titulo": "Lex artis ad hoc y elementos constitutivos de la mala práctica",
                        "rotulos": [
                            "Significado de lex artis ad hoc",
                            "Cuatro elementos del daño",
                            "Complicación vs negligencia",
                            "Obligación de medios",
                        ],
                        "puntos": [
                            "La lex artis ad hoc representa el estándar científico, técnico y ético exigible a un cirujano prudente ante un caso concreto, considerando las circunstancias específicas de tiempo, modo, lugar, urgencia y recursos reales disponibles. No exige perfección sobrehumana ni contar en un hospital rural con tecnología de tercer nivel, sino actuar conforme a la evidencia aceptada y con diligencia proporcional al contexto.",
                            "Para acreditar responsabilidad por mala práctica deben concurrir cuatro elementos simultáneos: existencia de un deber médico derivado de la relación clínica, incumplimiento de la lex artis (por impericia, imprudencia, negligencia o inobservancia de reglamentos), un daño real e identificable en el paciente y un nexo causal directo entre ese incumplimiento y el daño sufrido. Si falta cualquiera de los cuatro, no se configura jurídicamente mala práctica.",
                            "Esta distinción resulta crucial en cirugía: un cirujano puede enfrentar una complicación descrita y grave —como fístula pancreática o infección pélvica— aun ejecutando técnica impecable y seguimiento oportuno. En cambio, tardar 48 horas en valorar una peritonitis evidente, ignorar signos de sangrado activo o no registrar ni confirmar el conteo textil sí configuran incumplimiento claro del deber de cuidado.",
                            "Salvo supuestos excepcionales pactados de manera estricta, el ejercicio quirúrgico conlleva una obligación de medios y no de resultados: el médico se compromete a emplear diligentemente los conocimientos, recursos y cautela vigentes para buscar la mejoría, pero no puede garantizar biológicamente la curación absoluta ni la ausencia total de complicaciones imprevisibles. Comunicar esta realidad con honestidad reduce falsas expectativas y litigios.",
                        ],
                    },
                    {
                        "titulo": "Resolución de controversias en México: papel y vías de CONAMED",
                        "rotulos": [
                            "Orientación y gestión inmediata",
                            "Etapa de conciliación",
                            "Arbitraje y laudo vinculante",
                            "Dictámenes institucionales",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Marco institucional de resolución alterna de controversias en México mediante CONAMED, integrando orientación, conciliación, arbitraje y dictámenes médicos.",
                        ),
                        "puntos": [
                            "La Comisión Nacional de Arbitraje Médico (CONAMED) constituye un mecanismo público especializado, gratuito e imparcial para resolver conflictos derivados de la atención médica sin iniciar de inmediato un juicio civil o penal prolongado. Atiende tanto quejas de usuarios como asesorías para prestadores, favoreciendo acuerdos técnicos basados en análisis clínico objetivo y no en confrontaciones desgastantes.",
                            "Su actuación inicia con orientación y asesoría médica o jurídica, seguida cuando procede de gestión inmediata para solucionar urgencias de atención pendientes —por ejemplo lograr una cita prioritaria, entrega de estudios o resumen clínico— antes de que el conflicto escale. Un porcentaje elevado de inconformidades se resuelve en estas etapas tempranas cuando existe apertura y comunicación empática del equipo tratante.",
                            "Si la queja continúa, se instala la etapa de conciliación voluntaria donde las partes escuchan la valoración técnica y negocian acuerdos como reembolsos, atención correctiva o disculpa institucional; el convenio firmado adquiere fuerza de cosa juzgada. De no conciliarse, ambas partes pueden someterse voluntariamente al arbitraje en amigable composición o estricto derecho, culminando en un laudo obligatorio.",
                            "Además del proceso arbitral, CONAMED y las comisiones estatales emiten dictámenes médicos institucionales cuando lo solicitan formalmente fiscalías, ministerios públicos o jueces dentro de investigaciones penales o juicios civiles. Dichos dictámenes analizan rigurosamente el expediente clínico completo frente a las guías vigentes, confirmando nuevamente que el registro contemporáneo y veraz protege la integridad profesional.",
                        ],
                    },
                    {
                        "titulo": "Peritaje quirúrgico, esferas de responsabilidad y seguro profesional",
                        "rotulos": [
                            "Peritaje médico objetivo",
                            "Responsabilidad civil y administrativa",
                            "Esfera penal estricta",
                            "Seguro de responsabilidad profesional",
                        ],
                        "puntos": [
                            "El perito médico quirúrgico actúa como auxiliar científico imparcial cuya misión es traducir los hechos clínicos al juez o autoridad sin defender emocionalmente ni al colega ni al paciente. Un buen peritaje evalúa cronología completa, notas firmadas, estudios de imagen, consentimientos, guías aplicables en la fecha del acto y presencia o ausencia de nexo causal directo entre desviación técnica y desenlace.",
                            "Un mismo evento puede generar consecuencias en esferas independientes. La responsabilidad civil busca reparar económicamente daños materiales o morales comprobados; la responsabilidad administrativa alcanza a servidores públicos ante órganos de control o sanciones sanitarias ante COFEPRIS cuando se incumplen normas oficiales o licencias de funcionamiento, aun si el paciente no falleció ni sufrió secuela grave.",
                            "La responsabilidad penal se reserva para conductas culposas o dolosas previstas expresamente en la ley que producen lesiones u homicidio por negligencia inexcusable, impericia grave o incumplimiento manifiesto de deberes de cuidado, así como delitos vinculados con falsificación de documentos clínicos. Por ello nunca debe delegarse una decisión compleja sin supervisión ni abandonar al paciente posoperatorio complicado.",
                            "Contar con un seguro vigente de responsabilidad profesional médica con cobertura adecuada para Cirugía General —revisando exclusiones de procedimientos estéticos o bariátricos, suma asegurada, retroactividad y respaldo jurídico inmediato desde la primera queja— no sustituye la buena medicina, pero protege el patrimonio familiar y ofrece acompañamiento experto ante reclamaciones infundadas o complicadas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Recibes una notificación formal de queja ante CONAMED por una complicación posoperatoria ocurrida hace seis meses. ¿Qué debes evitar y qué paso inmediato te protege mejor?",
                            "respuesta": "Evitar a toda costa modificar notas previas o contactar agresivamente al paciente; notificar de inmediato a tu aseguradora y área jurídica institucional, reunir copia íntegra foliada del expediente y preparar una cronología técnica objetiva respaldada en guías vigentes.",
                        },
                    },
                    {
                        "titulo": "Protección de datos personales (LFPDPPP) y confidencialidad digital",
                        "rotulos": [
                            "Datos personales sensibles",
                            "Aviso de privacidad y derechos ARCO",
                            "Fotografías y redes sociales",
                            "Interoperabilidad segura NOM-024",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-ece-interoperabilidad-lfpdppp",
                            "Estándares de expediente clínico electrónico interoperable, resguardo de información sanitaria y cumplimiento de la LFPDPPP en la práctica médica mexicana.",
                        ),
                        "puntos": [
                            "En el sector privado mexicano, la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) cataloga la información sobre salud como dato personal sensible que exige el mayor nivel de resguardo físico, técnico y administrativo. Su tratamiento requiere aviso de privacidad claro y consentimiento expreso y por escrito del titular, salvo las excepciones previstas para atención médica urgente.",
                            "Los pacientes ejercen en todo momento sus derechos ARCO —acceso, rectificación, cancelación y oposición— dentro de los límites que impone la obligación sanitaria de conservar el expediente clínico por al menos cinco años. Una solicitud de acceso nunca puede negarse de manera arbitraria, pero el manejo de copias y resúmenes debe seguir procedimientos verificables que acrediten la identidad del titular.",
                            "Un error cotidiano de altísimo riesgo legal en residencias y práctica privada es fotografiar heridas, tomografías o hallazgos transoperatorios con teléfonos personales y enviarlos por aplicaciones de mensajería no cifradas o publicarlos en redes sociales. Cualquier imagen que permita identificar al paciente —rostro, tatuajes, pulsera o metadatos— sin autorización expresa escrita vulnera el secreto profesional y la ley de datos.",
                            "Cuando se emplean expedientes clínicos electrónicos en la nube, deben cumplirse los criterios de interoperabilidad, autenticidad e integridad establecidos en la NOM-024-SSA3-2012: contraseñas individuales intransferibles, trazabilidad automática de accesos y modificaciones sin borrado silencioso, respaldos cifrados y prohibición absoluta de compartir credenciales entre residentes o médicos adscritos. Antes de contratar un proveedor de software clínico, el cirujano privado debe verificar el contrato de confidencialidad, la ubicación segura de servidores y los mecanismos de exportación completa si cambia de plataforma.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un residente toma una fotografía intraoperatoria de un tumor abdominal con su teléfono personal incluyendo la pulsera de identificación del paciente y planea compartirla en un grupo abierto de mensajería para discutir el caso. ¿Qué falta legal ocurre y cómo se hace correctamente?",
                            "respuesta": "Vulnera el secreto profesional y la protección de datos sensibles bajo LFPDPPP. Para fines docentes o interconsulta legítima se requiere autorización escrita expresa del titular, eliminación total de identificadores y metadatos, y uso exclusivo de canales institucionales seguros y cifrados.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de esferas de responsabilidad profesional del cirujano en México",
                    "columnas": ["Esfera", "Objeto principal", "Instancia típica", "Defensa preventiva clave"],
                    "filas": [
                        ["Civil", "Reparación económica de daño material o moral", "Juzgado civil / acuerdo CONAMED", "Consentimiento §10.1, lex artis y seguro"],
                        ["Administrativa", "Sanción por incumplir normas oficiales o deberes", "Órgano interno / COFEPRIS", "Apego estricto NOM-004 y licencias vigentes"],
                        ["Penal", "Lesiones u homicidio culposo o falsedad documental", "Fiscalía / juzgado penal", "Cuidado diligente y cero alteración de notas"],
                        ["Arbitral (CONAMED)", "Conciliación o laudo vinculante voluntario", "CONAMED / comisiones estatales", "Comunicación empática y expediente completo"],
                        ["Datos personales", "Protección de información sensible de salud", "Autoridad competente LFPDPPP", "Aviso de privacidad, ARCO y cero fotos indebidas"],
                    ],
                },
                "banderas_rojas": [
                    "Alterar, tachar o añadir retrospectivamente párrafos en un expediente clínico tras surgir una complicación o queja formal.",
                    "Operar cirugía mayor con un consentimiento informado genérico en blanco, sin especificar riesgos inherentes, alternativas ni dos testigos (§10.1).",
                    "Emitir una nota posoperatoria incompleta que omita hallazgos anatómicos, conteo de gasas/compresas/instrumental, sangrado o firma responsable.",
                    "Compartir fotografías clínicas o estudios identificables de pacientes en grupos informales de mensajería o redes sociales sin autorización escrita.",
                    "Abandonar la comunicación empática con el paciente y la familia cuando ocurre un evento adverso, detonando quejas evitables y litigios.",
                ],
                "perlas": [
                    "Según NOM-004-SSA3-2012, el expediente pertenece al establecimiento y se conserva al menos 5 años; el paciente es titular de los datos.",
                    "Una complicación esperada documentada no equivale a mala práctica: se requieren deber, incumplimiento de lex artis, daño y nexo causal.",
                    "La nota posoperatoria (§8.8) debe incluir conteo textil e instrumental, hallazgos, técnica, sangrado, equipo, piezas a patología y firma.",
                    "CONAMED ofrece vías escalonadas y gratuitas: orientación, gestión inmediata, conciliación con convenio y arbitraje mediante laudo vinculante.",
                    "Ante una queja, nunca enmiendes el expediente: avisa a tu aseguradora y jurídica, preserva copias íntegras y documenta cronología objetiva.",
                    "Bajo la LFPDPPP, los datos de salud son datos sensibles: exige aviso de privacidad, resguardo cifrado y respeto estricto a los derechos ARCO.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 5 con un tema indispensable para ejercer la cirugía con serenidad y respaldo jurídico en México. Revisaremos los requisitos obligatorios de la NOM-004-SSA3-2012, la validez del consentimiento informado, la lex artis ad hoc, los mecanismos de CONAMED, el peritaje quirúrgico, las esferas de responsabilidad y la protección de datos LFPDPPP.",
                "puentes": [
                    "Arranquemos con los cimientos: cómo integrar un expediente clínico quirúrgico impecable e inalterable según la NOM-004.",
                    "Revisemos el apartado 10.1 sobre consentimiento informado válido y cómo actuar legalmente en una urgencia vital sin representante.",
                    "Aclaremos la diferencia entre complicación inherente y mala práctica revisando la lex artis ad hoc y sus cuatro elementos.",
                    "Exploremos las cuatro vías de CONAMED en México: orientación, gestión inmediata, conciliación y arbitraje con laudo vinculante.",
                    "Analicemos cómo se valora un peritaje quirúrgico, las esferas civil, administrativa y penal, y qué revisar en un seguro profesional.",
                    "Concluyamos protegiendo los datos sensibles de salud conforme a la LFPDPPP y la confidencialidad en expedientes electrónicos y mensajería.",
                ],
                "cierre": "La mejor prevención médico-legal no es la medicina defensiva: es operar con diligencia, conversar con honestidad, documentar a tiempo y en forma íntegra, y respetar la privacidad de cada paciente.",
            },
            "tarjetas": [
                card("¿Durante cuánto tiempo mínimo debe conservarse el expediente clínico conforme a la NOM-004-SSA3-2012 y a quién pertenece?", "Mínimo 5 años contados a partir del último acto médico; es propiedad de la institución o prestador, mientras el paciente es titular de sus datos personales."),
                card("¿Qué elementos obligatorios incluye la nota posoperatoria (§8.8) según NOM-004-SSA3-2012?", "Diagnósticos pre y posoperatorio, operación planeada y realizada, técnica, hallazgos, conteo de gasas/compresas/instrumental, sangrado, incidentes, equipo, plan, pronóstico, envío a patología y firma."),
                card("¿Cómo debe corregirse un error u omisión legítima detectado días después en un expediente clínico?", "Nunca tachar, borrar ni alterar el texto original; redactar una nota aclaratoria nueva fechada, firmada y justificada que respete la cronología previa."),
                card("¿Qué requisitos formales esenciales exige el §10.1 de NOM-004 en una carta de consentimiento informado?", "Institución, título, lugar y fecha, acto autorizado, riesgos y beneficios esperados, atención de contingencias/urgencias, y nombres y firmas de paciente (o representante), médico y dos testigos."),
                card("¿Cómo procede el cirujano en una urgencia vital inmediata cuando el paciente está inconsciente sin representante legal?", "Interviene para salvar la vida o función dejando justificación detallada en el expediente, procurando la firma de dos médicos cuando sea posible e informando luego a la familia."),
                card("¿Qué significa jurídicamente lex artis ad hoc en Cirugía General?", "El estándar técnico, científico y ético exigible a un cirujano diligente según las circunstancias concretas de tiempo, lugar, urgencia y recursos reales disponibles."),
                card("¿Cuáles son los cuatro elementos que deben coincidir para acreditar mala práctica médica?", "Deber derivado de la relación médico-paciente, incumplimiento de la lex artis, daño real y nexo causal directo entre el incumplimiento y el daño."),
                card("¿Qué diferencia una obligación de medios de una obligación de resultados en la cirugía general habitual?", "Salvo excepciones específicas, el cirujano asume obligación de medios: aplicar diligentemente el conocimiento vigente sin poder garantizar curación biológica absoluta."),
                card("¿Cuáles son las cuatro vías o etapas principales de actuación de CONAMED en México?", "Orientación y asesoría, gestión inmediata, conciliación (convenio con fuerza de cosa juzgada) y arbitraje (amigable composición o estricto derecho con laudo obligatorio)."),
                card("¿En qué se distinguen las esferas civil, administrativa y penal de la responsabilidad profesional médica?", "Civil: reparación económica de daños; administrativa: incumplimiento de normas o deberes institucionales/COFEPRIS; penal: delitos de lesiones u homicidio culposo o falsedad documental."),
                card("¿Qué características críticas debes revisar al contratar un seguro de responsabilidad profesional quirúrgica?", "Cobertura expresa de Cirugía General, exclusiones (bariátrica/estética), suma asegurada, cláusula de retroactividad y defensa jurídica inmediata desde la queja inicial."),
                card("¿Qué categoría legal tienen los datos de salud bajo la LFPDPPP y qué derechos ampara al paciente?", "Son datos personales sensibles que requieren aviso de privacidad y consentimiento expreso escrito, garantizando derechos ARCO (acceso, rectificación, cancelación y oposición)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un paciente solicita una copia de su resumen clínico tres años después de una cirugía electiva. Según la NOM-004-SSA3-2012, ¿cuál es la conducta correcta?",
                    [
                        ("Negar el resumen argumentando que la obligación de archivo dura solo dos años", False, "La conservación obligatoria es de mínimo cinco años desde el último acto médico."),
                        ("Entregar un resumen clínico por escrito tras acreditar identidad, conservando el expediente original íntegro durante al menos cinco años", True, "Exacto: el establecimiento custodia el expediente original y el paciente tiene derecho al resumen de sus datos."),
                        ("Destruir el expediente después de entregar el resumen al paciente", False, "Viola el plazo obligatorio de conservación de la norma."),
                        ("Cobrar una multa punitiva por solicitar información médica propia", False, "El paciente es titular de sus datos clínicos."),
                    ],
                ),
                preg(
                    2,
                    "Al concluir una laparotomía, el cirujano advierte dos días después que olvidó consignar en la nota posoperatoria el conteo de instrumental y el envío de biopsia a patología. ¿Qué debe hacer?",
                    [
                        ("Imprimir una nota nueva sustituyendo la hoja original y destruyendo la anterior", False, "Configura alteración documental ilícita y destruye la credibilidad médico-legal."),
                        ("Pedir al residente que use corrector blanco y escriba encima", False, "La NOM-004 prohíbe expresamente tachaduras, corrector o enmendaduras."),
                        ("Elaborar una nota aclaratoria nueva con fecha y hora reales actuales, firmada, integrando la información omitida sin alterar el registro original", True, "Correcto: preserva la integridad cronológica y transparencia del expediente."),
                        ("Dejarlo sin registrar esperando que nadie revise el archivo", False, "Mantiene un incumplimiento normativo grave ante auditoría o litigio."),
                    ],
                ),
                preg(
                    3,
                    "¿Qué elemento convierte en jurídicamente deficiente una carta de consentimiento informado para una colectomía electiva conforme al §10.1 de la NOM-004-SSA3-2012?",
                    [
                        ("Incluir el nombre completo y firma de dos testigos", False, "Es un requisito obligatorio de validez."),
                        ("Detallar los riesgos específicos de fuga anastomótica, sangrado e infección", False, "Fortalece la validez y el deber de información."),
                        ("Contener la autorización expresa para atender contingencias y urgencias derivadas del acto", False, "Es un elemento expresamente previsto en la norma."),
                        ("Ser un formato genérico en blanco firmado sin especificar acto autorizado, riesgos inherentes ni firma del médico tratante", True, "Exacto: carece de información comprensible y requisitos esenciales del §10.1."),
                    ],
                ),
                preg(
                    4,
                    "Llega a urgencias un paciente inconsciente e indocumentado con ruptura esplénica y presión de 65/40 mmHg, sin familiares localizables. ¿Cómo se fundamenta legalmente la cirugía inmediata?",
                    [
                        ("Debe esperarse al menos 48 horas hasta encontrar un testigo para firmar", False, "Condenaría a muerte al paciente por choque hemorrágico."),
                        ("Procede intervenir bajo excepción de urgencia vital documentando la justificación en el expediente y recabando firma de dos médicos cuando sea posible", True, "Correcto: la ley prioriza preservar la vida ante incapacidad y ausencia de representante, exigiendo registro riguroso."),
                        ("Omitir cualquier nota médica para evitar responsabilidad legal", False, "Deja al equipo indefenso y viola la NOM-004."),
                        ("Negar atención en el hospital por carecer de identificación oficial", False, "Transgrede el deber legal y ético de atención de urgencias."),
                    ],
                ),
                preg(
                    5,
                    "Durante una colecistectomía se presenta una complicación técnica esperada pese a que el cirujano aplicó visión crítica de seguridad, documentó anatomía, notificó oportunamente y solicitó apoyo especializado. ¿Se configura mala práctica?",
                    [
                        ("Sí, porque toda complicación posoperatoria implica automáticamente delito", False, "Confunde complicación inherente con incumplimiento culpable."),
                        ("Sí, porque el cirujano garantiza legalmente un resultado perfecto sin excepciones", False, "La cirugía conlleva generalmente obligación de medios, no de resultados."),
                        ("No, porque falta el elemento esencial de incumplimiento de la lex artis ad hoc", True, "Exacto: sin desviación injustificada del estándar de cuidado no se configuran los cuatro elementos de la mala práctica."),
                        ("Solo si el paciente no firmó el alta voluntaria", False, "Irrelevante para la definición jurídica de negligencia."),
                    ],
                ),
                preg(
                    6,
                    "Un paciente y un hospital deciden someter su controversia médica ante CONAMED mediante arbitraje formal tras fracasar la conciliación. ¿Qué carácter tiene el laudo emitido?",
                    [
                        ("Es una resolución jurídicamente vinculante y obligatoria para ambas partes", True, "Exacto: el arbitraje voluntario ante CONAMED concluye con un laudo obligatorio equivalente a una sentencia."),
                        ("Es una simple recomendación informal sin ningún efecto jurídico", False, "A diferencia de la orientación, el laudo arbitral sí obliga a las partes."),
                        ("Solo aplica si el Ministerio Público ordena prisión preventiva", False, "El arbitraje médico de CONAMED es una vía civil-técnica alterna, no penal."),
                        ("Obliga únicamente al paciente y libera al hospital de todo compromiso", False, "Vincula por igual a ambas partes suscriptoras del compromiso arbitral."),
                    ],
                ),
                preg(
                    7,
                    "Un residente envía por una aplicación comercial de mensajería fotografías de un paciente identificable por rostro y tatuajes para pedir opinión informal en un grupo con externos. ¿Qué norma principal está vulnerando?",
                    [
                        ("La regla de tiempo de recambio quirúrgico", False, "No guarda relación con privacidad de datos."),
                        ("La clasificación de Clavien-Dindo", False, "Es una escala clínica de complicaciones."),
                        ("El principio PEPS de almacén quirúrgico", False, "Aplica únicamente a caducidad de inventarios."),
                        ("La confidencialidad médica y la protección de datos personales sensibles bajo la LFPDPPP", True, "Correcto: divulgar imágenes identificables sin consentimiento expreso viola la privacidad sanitaria y la ley mexicana de datos."),
                    ],
                ),
                preg(
                    8,
                    "Al utilizar el expediente clínico electrónico en un hospital mexicano, ¿qué práctica cumple adecuadamente con la seguridad y trazabilidad exigidas por la normativa (NOM-024-SSA3-2012)?",
                    [
                        ("Compartir la contraseña del adscrito con todos los residentes para ahorrar tiempo", False, "Rompe la autoría, autenticidad e integridad legal del registro electrónico."),
                        ("Mantener cuentas individuales intransferibles con registro automático de accesos y modificaciones sin borrado silencioso", True, "Exacto: garantiza trazabilidad confiable, confidencialidad y validez probatoria del expediente."),
                        ("Anotar las contraseñas en notas adhesivas pegadas al monitor de enfermería", False, "Facilita accesos no autorizados y fugas de datos sensibles."),
                        ("Permitir editar notas firmadas dos años atrás sin dejar rastro de la versión previa", False, "Vulnera directamente el principio de inalterabilidad documental."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Queja ante CONAMED tras complicación biliar compleja",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un paciente operado por colecistitis aguda gangrenosa evoluciona con lesión de vía biliar que se repara en tercer nivel. Semanas después recibes citatorio de CONAMED por presunta mala práctica y falta de información. ¿Cuál es tu primera reacción correcta?",
                        "opciones": [
                            {"t": "Entrar al archivo y reescribir la nota posoperatoria añadiendo detalles de la visión crítica que olvidaste anotar", "ok": False, "ir": "n1", "fb": "Desastroso: alterar el expediente destruye tu credibilidad técnica y puede configurar delito de falsedad documental."},
                            {"t": "Notificar de inmediato a tu aseguradora y departamento jurídico, preservar copia fiel íntegra del expediente original y elaborar una cronología objetiva apoyada en guías vigentes", "ok": True, "ir": "n2", "fb": "Excelente temple profesional: actúas con legalidad, orden técnico y respaldo experto desde el primer día."},
                            {"t": "Llamar enfadado al paciente para exigirle retirar la queja o negar seguimiento futuro", "ok": False, "ir": "n1", "fb": "Agrava el conflicto, daña al paciente y fortalece una eventual demanda judicial."},
                        ],
                    },
                    "n2": {
                        "texto": "Al revisar el expediente constatas que el consentimiento informado §10.1 especificó riesgo de lesión biliar y conversión, y que la nota posoperatoria documentó hallazgos, conteo y referencia inmediata. ¿Qué analizará el dictamen técnico en CONAMED?",
                        "opciones": [
                            {"t": "Si concurren los cuatro elementos de mala práctica: deber, incumplimiento de lex artis ad hoc, daño y nexo causal directo frente a los recursos y evidencia vigentes", "ok": True, "ir": "n3", "fb": "Exacto: el peritaje distingue una complicación inherente bien tratada de una verdadera negligencia."},
                            {"t": "Únicamente si el hospital tuvo suficiente ganancia financiera ese mes", "ok": False, "ir": "n2", "fb": "Ajeno por completo a la valoración técnico-científica del acto médico."},
                            {"t": "Solo la opinión de redes sociales sobre el médico", "ok": False, "ir": "n2", "fb": "Los dictámenes se basan estrictamente en ciencia médica y evidencia documental."},
                        ],
                    },
                    "n3": {
                        "texto": "En la audiencia conciliatoria de CONAMED el paciente expresa frustración por haberse enterado del traslado con poca explicación. La institución valora continuar el acompañamiento clínico. ¿Cuál es el mejor cierre?",
                        "opciones": [
                            {"t": "Romper el expediente y negarse a dialogar con la familia", "ok": False, "ir": "n3", "fb": "Conducta ilegal e irracional que empuja al litigio civil o penal."},
                            {"t": "Publicar fotografías del expediente del paciente en internet para defender tu reputación", "ok": False, "ir": "n3", "fb": "Grave violación de la LFPDPPP y del secreto profesional."},
                            {"t": "Mantener comunicación empática y transparente explicando los hechos técnicos, facilitar la continuidad reconstructiva y documentar el acuerdo conciliatorio respetando la privacidad de sus datos", "ok": True, "ir": "fin", "fb": "Resolución magistral: honras la ética médica, proteges al paciente y resuelves el conflicto de forma justa y definitiva."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 5 de Cirugía General R4 completado con rigor sobresaliente. Dominaste gestión estratégica de quirófano, calidad NSQIP/CSG, economía e insumos, seguridad y cultura justa, y el marco médico-legal del cirujano en México.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle_popup.php?codigo=5272787"},
                {"nombre": "CONAMED — Proceso de queja, gestión inmediata, conciliación y arbitraje", "anio": 2024, "url": "https://www.gob.mx/conamed"},
                {"nombre": "DOF — Ley General de Salud (Responsabilidad y derechos de los usuarios)", "anio": 2024, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LGS.pdf"},
                {"nombre": "Cámara de Diputados — Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP)", "anio": 2024, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-024-SSA3-2012, Sistemas de información de registro electrónico para la salud", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5280847&fecha=30/11/2012"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(5, build_lessons(), anio="R4")
