"""Generador de Ginecología y Obstetricia R1 Bloque 7: Normativa, Derechos Reproductivos y Bioética (Nivel R1).
Produce apps/study/galeria/gyo-r1-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r1-b7-svg-normativo-mexicano",
        "Marco normativo mexicano en salud materna",
        "NOM-004 · NOM-007 · NOM-005 · NOM-046 · Cero rechazo y vigilancia de muerte materna",
        [
            (
                "EXPEDIENTE NOM-004",
                "Integración, confidencialidad y consentimiento",
                "Notas con fecha, hora, firma y cédula; sin tachaduras. Conservación mínima de 5 años y consentimiento informado por procedimiento.",
            ),
            (
                "NOM-007",
                "Control prenatal, parto y salud preventiva",
                "Mínimo 5 consultas desde el primer trimestre, ácido fólico, tamizajes serológicos y vacuna Tdpa entre semanas 20 y 36 (CENSIA).",
            ),
            (
                "NOM-005 Y 046",
                "Planificación familiar y atención a violencia",
                "NOM-005 garantiza anticoncepción libre e informada. NOM-046 ordena atención médica urgente sin exigir denuncia penal previa.",
            ),
            (
                "EMERGENCIA Y RMM",
                "Cero rechazo y notificación en 24 horas",
                "Toda urgencia obstétrica se atiende sin importar afiliación. Toda muerte materna se notifica en menos de 24 h al SINAVE.",
            ),
        ],
        nota="Cumplir las Normas Oficiales Mexicanas protege derechos reproductivos, reduce mortalidad y respalda el acto médico.",
    )
    write_clinical_svg(
        "gyo-r1-b7-svg-parto-humanizado",
        "Parto humanizado y trato respetuoso",
        "OMS 2018 · Acompañante elegido · Libertad de posición · Consentimiento · Cero violencia",
        [
            (
                "DERECHOS Y TRATO",
                "Respeto, privacidad y comunicación efectiva",
                "Presentarse por nombre, explicar cada hallazgo en lenguaje claro, proteger intimidad y eliminar maltrato verbal o físico.",
            ),
            (
                "ACOMPAÑAMIENTO",
                "Acompañante elegido y movilidad libre",
                "Permitir apoyo continuo de confianza, hidratación ligera en bajo riesgo y posiciones verticales durante labor y expulsivo.",
            ),
            (
                "CONSENTIMIENTO",
                "Autorización explícita antes de intervenir",
                "Pedir permiso antes de cada tacto vaginal, amniotomía, oxitocina o episiotomía selectiva; la maniobra de Kristeller está proscrita.",
            ),
            (
                "APEGO INMEDIATO",
                "Pinzamiento tardío y primera hora dorada",
                "Si el recién nacido está vigoroso: pinzamiento de 1 a 3 min, piel con piel inmediato y lactancia materna temprana.",
            ),
        ],
        nota="Seguridad clínica y calidez humana no compiten: una experiencia positiva de parto mejora desenlaces maternos y neonatales.",
    )
    write_clinical_svg(
        "gyo-r1-b7-svg-violencia-sexual",
        "Atención inicial a violencia sexual (NOM-046)",
        "Sin denuncia previa · Profilaxis VIH e ITS · Anticoncepción 120 h · Cadena de custodia",
        [
            (
                "PRIORIDAD MÉDICA",
                "Urgencia inmediata sin condicionar denuncia",
                "Estabilizar lesiones y dar primeros auxilios psicológicos sin revictimizar. Nunca retrasar atención por esperar al Ministerio Público.",
            ),
            (
                "PROFILAXIS VIH/ITS",
                "Terapia antirretroviral profiláctica y antibióticos",
                "Profilaxis posexposición para VIH antes de 72 h por 28 días. Ceftriaxona, doxiciclina (o azitromicina) y metronidazol según riesgo.",
            ),
            (
                "EMERGENCIA 120 H",
                "Anticoncepción y acceso a interrupción voluntaria",
                "Levonorgestrel, ulipristal o DIU de cobre hasta 120 h. Interrupción voluntaria bajo protesta: 12+ años firma ella; <12 años tutor.",
            ),
            (
                "EVIDENCIA FORENSE",
                "Documentación objetiva y cadena de custodia",
                "Si la paciente desea peritaje: embalaje en papel, sellado, rótulo y registro de cada transferencia sin romper confidencialidad.",
            ),
        ],
        nota="La atención sanitaria protege la salud, la autonomía y la dignidad de la sobreviviente desde el primer contacto.",
    )
    write_clinical_svg(
        "gyo-r1-b7-svg-mbe-gyo",
        "Medicina basada en evidencia en GyO",
        "Pregunta PICO · Lectura crítica · NNT y OR vs RR · GRADE · WOMAN, MAGPIE, CRASH-2, ASPRE",
        [
            (
                "PREGUNTA PICO",
                "Formulación clínica y búsqueda reproducible",
                "Definir paciente, intervención, comparación y desenlace. Consultar PubMed/MeSH, Cochrane, OMS, ACOG, FIGO y portales vigentes.",
            ),
            (
                "LECTURA CRÍTICA",
                "Validez interna, sesgos y guías AGREE II",
                "Evaluar aleatorización, ocultamiento, cegamiento e intención de tratar. Distinguir ensayos de superioridad y no inferioridad.",
            ),
            (
                "BIOESTADÍSTICA",
                "Pruebas diagnósticas, RR vs OR, NNT y NNH",
                "Sensibilidad descarta, especificidad confirma. Cuando el evento supera 10 %, el OR sobrestima el RR; preferir intervalos de confianza.",
            ),
            (
                "GRADE Y ENSAYOS",
                "Evidencia emblemática aplicada a sala de labor",
                "WOMAN (tranexámico <3 h), MAGPIE (sulfato de magnesio), CRASH-2 (trauma) y ASPRE (aspirina 150 mg nocturna sem 12 a 36).",
            ),
        ],
        nota="La mejor evidencia externa se integra siempre con la experiencia clínica y los valores informados de cada paciente.",
    )
    write_clinical_svg(
        "gyo-r1-b7-svg-equipo-bienestar",
        "Equipo en sala de labor y bienestar R1",
        "SBAR e I-PASS · Bucle cerrado · Simulación · Seguridad psicológica · NOM-001-SSA-2023",
        [
            (
                "PASE ESTRUCTURADO",
                "SBAR urgente e I-PASS en entrega de guardia",
                "SBAR comunica deterioro agudo al instante. I-PASS ordena gravedad, resumen, acciones, contingencias y síntesis de quien recibe.",
            ),
            (
                "CÓDIGO MATER",
                "TeamSTEPPS y comunicación en bucle cerrado",
                "Roles claros ante hemorragia o eclampsia: orden dirigida por nombre, confirmación verbal en voz alta y aviso al completarla.",
            ),
            (
                "SIMULACIÓN Y ACR",
                "Entrenamiento in situ y cultura justa",
                "Ensayar distocia de hombros y HPP con debriefing no punitivo. Usar análisis causa raíz y AMFE para corregir fallas del sistema.",
            ),
            (
                "BIENESTAR NOM-001",
                "Prevención de burnout y límites de jornada",
                "Máximo 2 guardias por semana, 3 días de intervalo y 80 h semanales promedio anual. Fomentar seguridad psicológica y apoyo docente.",
            ),
        ],
        nota="Los equipos que se comunican sin miedo y descansan dentro de la norma salvan más madres y forman mejores especialistas.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b7-marco-normativo-mexicano",
            "numero": 1,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Marco normativo mexicano en salud materna y reproductiva",
            "subtitulo": "NOM-004-SSA3-2012 (expediente clínico), NOM-007-SSA2-2016 (embarazo, parto y puerperio), NOM-005-SSA2-1993 (planificación familiar), NOM-046-SSA2-2005 (violencia), cero rechazo y vigilancia de muerte materna",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mapa normativo mexicano: expediente NOM-004, atención prenatal NOM-007 y Tdpa, anticoncepción NOM-005, violencia NOM-046, cero rechazo obstétrico y notificación de muerte materna en 24 h",
            "preguntaInicial": "Ingresa a urgencias de tu hospital una mujer de 26 años sin derechohabiencia con embarazo de 34 semanas, cefalea intensa, visión borrosa y tensión arterial de 170/115 mmHg; además, el servicio no cuenta con convenio vigente con su municipio. ¿Qué obligación jurídica inmediata impone el marco mexicano, qué normas regulan tu atención y el expediente, y qué plazo rige si ocurriera una defunción materna?",
            "resumen": {
                "intro": "En México, la práctica de Ginecología y Obstetricia está regida por Normas Oficiales Mexicanas de observancia obligatoria en los sectores público, social y privado. Desde el primer día de residencia R1, conocer estas disposiciones evita omisiones clínicas, protege los derechos humanos y reproductivos de las pacientes y blinda jurídicamente cada nota médica. El dominio del marco normativo convierte la calidad asistencial y la seguridad materna en conductas sistemáticas y auditables.",
                "secciones": [
                    {
                        "titulo": "NOM-004-SSA3-2012 y el expediente clínico obstétrico",
                        "rotulos": [
                            "Naturaleza jurídica y conservación",
                            "Requisitos técnicos de notas",
                            "Consentimiento informado válido",
                            "Confidencialidad y titularidad",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b7-svg-normativo-mexicano",
                            "Resumen normativo mexicano para la práctica R1 de ginecoobstetricia: expediente, control prenatal, derechos reproductivos, cero rechazo y notificación de muerte materna.",
                        ),
                        "puntos": [
                            "La NOM-004-SSA3-2012 regula la integración, uso, manejo, archivo y confidencialidad del expediente clínico como instrumento médico-legal insustituible. Todo establecimiento debe conservar los expedientes por un periodo mínimo de cinco años contados desde la fecha del último acto médico registrado, asegurando su disponibilidad ante auditorías clínicas, revisiones de comités hospitalarios o requerimientos de autoridades sanitarias y judiciales competentes.",
                            "Cada nota de ingreso, evolución, parto, cirugía o egreso debe consignar fecha, hora exacta, signos vitales, exploración física, diagnóstico presuntivo o definitivo, pronóstico, plan terapéutico, nombre completo, cédula profesional y firma autógrafa o electrónica del médico responsable. Las abreviaturas ambiguas, tachaduras, enmendaduras y el uso de corrector están prohibidos; cualquier corrección requiere leyenda aclaratoria fechada y firmada sin ocultar el texto previo.",
                            "Las cartas de consentimiento informado son obligatorias para hospitalización, procedimientos quirúrgicos, anestesia, transfusiones, anticoncepción definitiva, interrupción del embarazo y actos que impliquen riesgo relevante. No constituyen simples firmas burocráticas: deben plasmar riesgos frecuentes, beneficios esperados, alternativas disponibles y libertad de revocación, respaldadas por dos testigos y el diálogo previo comprensible con la paciente o su representante legal.",
                            "Los datos personales y sensibles pertenecen a la paciente, mientras que el soporte documental físico o electrónico es propiedad de la institución o del prestador de servicios. La paciente tiene derecho a recibir resumen clínico cuando lo solicite y a que su información ginecoobstétrica —incluyendo diagnósticos infecciosos, pérdidas gestacionales o violencia— permanezca bajo estricta confidencialidad frente a terceros no autorizados.",
                        ],
                    },
                    {
                        "titulo": "NOM-007-SSA2-2016: atención materna y prevención",
                        "rotulos": [
                            "Consultas y enfoque intercultural",
                            "Suplementación y tamizajes clave",
                            "Vacunación materna Tdpa e influenza",
                            "Parto seguro y puerperio",
                        ],
                        "puntos": [
                            "La NOM-007-SSA2-2016 establece los criterios mínimos para la atención de la mujer durante el embarazo, parto y puerperio y de la persona recién nacida. Indica al menos cinco consultas prenatales con enfoque de riesgo e interculturalidad, iniciando idealmente antes de la semana ocho de gestación, para confirmar vitalidad, calcular edad gestacional confiable, abrir carnet perinatal e identificar oportunamente factores de alarma obstétrica.",
                            "Entre las intervenciones preventivas obligatorias figuran la suplementación con ácido fólico (0.4 mg diarios, o 4 mg en alto riesgo de defecto de tubo neural) y hierro según riesgo de anemia, la determinación de grupo sanguíneo y factor Rh, biometría hemática, glucosa plasmática, examen general de orina y urocultivo, además del tamizaje universal temprano de sífilis y VIH con asesoría informada y confidencial.",
                            "En el ámbito normativo preventivo coordinado con CENSIA y la NOM-036-SSA2-2012, toda embarazada debe recibir vacunación contra influenza estacional en cualquier trimestre y una dosis de vacuna acelular Tdpa (tétanos, difteria y tosferina) en cada embarazo preferentemente entre las semanas 20 y 36 de gestación —idealmente de la 27 a la 36— para transferir anticuerpos protectores al recién nacido contra tosferina grave.",
                            "Durante la atención del parto y el puerperio, la norma promueve el pinzamiento oportuno del cordón, el contacto piel con piel, la lactancia materna exclusiva, la vigilancia estrecha del sangrado en el cuarto periodo, las citas de seguimiento puerperal y el egreso con signos de alarma escritos y método anticonceptivo elegido. También exige registrar con rigor toda complicación hemorrágica, hipertensiva o séptica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una gestante sana de 28 semanas acude a su cuarta consulta prenatal sin esquema registrado de tosferina en el embarazo actual, aunque recibió refuerzo de tétanos hace tres años. ¿Qué vacuna indicas hoy según la normativa mexicana vigente?",
                            "respuesta": "Debes aplicar una dosis de vacuna Tdpa en este embarazo, pues la recomendación de CENSIA y la NOM-036-SSA2-2012 indica vacunar en cada gestación entre las semanas 20 y 36 independientemente del antecedente previo de tétanos, para proteger al neonato.",
                        },
                    },
                    {
                        "titulo": "NOM-005-SSA2-1993 y derechos en planificación familiar",
                        "rotulos": [
                            "Autonomía e información veraz",
                            "Consejería anticonceptiva posparto",
                            "Anticoncepción definitiva voluntaria",
                            "Diversidad de métodos y equidad",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Articulación entre Normas Oficiales Mexicanas, calidad del expediente clínico, prevención de controversias en CONAMED y protección de los derechos reproductivos.",
                        ),
                        "puntos": [
                            "La NOM-005-SSA2-1993 (y su modificación de 2004) rige los servicios de planificación familiar en México bajo los principios de libertad de decisión, acceso equitativo, calidad técnica y respeto irrestricto a la dignidad. Reconoce que toda persona tiene derecho a decidir de manera libre, responsable e informada sobre el número y espaciamiento de sus hijos, sin presiones médicas, conyugales, institucionales ni discriminatorias.",
                            "En el entorno hospitalario, la consejería anticonceptiva se inicia durante el control prenatal y se consolida tras un parto, cesárea o pérdida gestacional, antes del egreso. Ofrecer métodos reversibles de larga duración como el dispositivo intrauterino o el implante subdérmico en el periodo posparto inmediato reduce embarazos subsecuentes de intervalo corto, disminuyendo sustancialmente la anemia materna, prematurez y mortalidad perinatal en la población.",
                            "Para procedimientos definitivos como la oclusión tubaria bilateral o la vasectomía, la norma exige consentimiento informado por escrito con explicación explícita del carácter irreversible, alternativas reversibles efectivas, tasa de falla y posibilidad de arrepentimiento. Ningún médico debe condicionar la atención obstétrica, la analgesia ni la calidad del trato a la aceptación de un método anticonceptivo ni solicitar autorización del cónyuge.",
                            "En adolescentes, el personal sanitario debe brindar consejería confidencial, respetuosa y basada en evidencia conforme a los criterios de elegibilidad médica vigentes, facilitando el acceso real a métodos eficaces y anticoncepción de emergencia. La falta de registro sobre consejería otorgada, método elegido o motivo clínico de contraindicación vulnera tanto la NOM-005 como la NOM-004 y genera brechas prevenibles de salud reproductiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el trabajo de parto activo de una mujer de 22 años con tres gestaciones previas, un médico sugiere pedirle que firme ahí mismo el consentimiento de oclusión tubaria bilateral para realizarla tras el nacimiento. ¿Es jurídicamente y éticamente adecuado?",
                            "respuesta": "No. El dolor y el estrés del trabajo de parto activo comprometen la decisión libre e informada; conforme a NOM-005 y principios bioéticos, la consejería debe realizarse previamente con calma o diferirse al puerperio cuando la paciente recupere plena serenidad.",
                        },
                    },
                    {
                        "titulo": "NOM-046-SSA2-2005 y obligaciones frente a la violencia",
                        "rotulos": [
                            "Detección activa en consulta",
                            "Atención médica sin denuncia previa",
                            "Notificación al Ministerio Público",
                            "Integración al expediente clínico",
                        ],
                        "puntos": [
                            "La NOM-046-SSA2-2005 sobre violencia familiar, sexual y contra las mujeres (modificada en 2016) obliga al personal de salud a detectar activamente indicadores físicos, psicológicos y obstétricos de violencia durante las consultas ginecoobstétricas y prenatales. El embarazo suele ser un periodo de escalada de agresión doméstica, por lo que preguntar de forma privada y directa salva vidas maternas y neonatales.",
                            "La norma prohíbe condicionar la atención médica de urgencia, la profilaxis infecciosa, la anticoncepción de emergencia o el seguimiento clínico a la presentación de una denuncia penal previa. El deber primario del residente y del equipo hospitalario es atender la salud física y emocional de la paciente, garantizar un espacio seguro separado del posible agresor y registrar objetivamente los hallazgos observados.",
                            "Cuando se detectan lesiones presumiblemente vinculadas con violencia familiar o sexual, el establecimiento debe realizar el aviso correspondiente al Ministerio Público conforme al formato oficial aplicable, sin sustituir ni interrumpir la atención clínica. En casos de niñas, niños y adolescentes, prevalece siempre el interés superior de la niñez con notificación inmediata a las instancias de protección infantil correspondientes.",
                            "La documentación en el expediente exige precisión descriptiva sin juicios de valor: transcribir entre comillas el relato textual relevante, ubicar lesiones por región anatómica, forma, tamaño, coloración y mecanismo probable, y evitar calificar legalmente los hechos. Esta objetividad permite responder adecuadamente si una autoridad solicita dictamen o copias certificadas conforme a la NOM-004 y protege la dignidad de la paciente.",
                        ],
                    },
                    {
                        "titulo": "Cero rechazo y atención universal de emergencias obstétricas",
                        "rotulos": [
                            "Fundamento constitucional y legal",
                            "Criterios de urgencia obstétrica",
                            "Estabilización antes de traslado",
                            "Responsabilidad administrativa y penal",
                        ],
                        "puntos": [
                            "El artículo 4º constitucional, el artículo 55 de la Ley General de Salud y el Acuerdo Nacional para la Garantía de Atención a la Emergencia Obstétrica establecen la política de cero rechazo en México. Ninguna institución pública o privada puede negar atención inmediata a una mujer con emergencia obstétrica por carecer de afiliación, póliza, pago inicial, identificación oficial, carta de referencia o convenio interinstitucional.",
                            "Se consideran emergencias obstétricas los cuadros que ponen en riesgo agudo la vida o función materna o fetal: hemorragia obstétrica de cualquier trimestre, preeclampsia con datos de severidad, eclampsia, síndrome de HELLP, sepsis obstétrica, trabajo de parto expulsivo o complicado, ruptura uterina, embarazo ectópico roto, desprendimiento placentario y cualquier alteración hemodinámica, neurológica o respiratoria vinculada a la gestación.",
                            "Si la unidad médica carece de capacidad resolutiva —por ejemplo, falta de terapia intensiva, banco de sangre o quirófano disponible—, la obligación normativa consiste en estabilizar primero a la paciente (vía aérea, accesos venosos, sulfato de magnesio, uterotónicos o antihipertensivos agudos) y gestionar un traslado seguro con médico acompañante y hospital receptor confirmado. Enviar a una paciente inestable en transporte particular está proscrito.",
                            "El incumplimiento de esta obligación puede constituir responsabilidad administrativa, civil y penal por abandono de persona o denegación de servicio médico, además de quejas ante la Comisión Nacional de Arbitraje Médico o comisiones de derechos humanos. Para el R1, la regla operativa es inequívoca: primero recibe, evalúa y estabiliza a la paciente en urgencias; los trámites administrativos se resuelven después.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega una paciente sin seguro social en expulsivo con sangrado abundante y el área administrativa pide retener su ingreso hasta localizar a su familiar para cubrir el depósito. ¿Cuál es la conducta obligatoria?",
                            "respuesta": "Ordenar el ingreso inmediato a sala de choque o labor e iniciar la atención de urgencia obstétrica bajo la política de cero rechazo; documentar hora de arribo y estado clínico, y resolver el trámite administrativo posteriormente sin retrasar intervención alguna.",
                        },
                    },
                    {
                        "titulo": "Vigilancia epidemiológica de muerte materna y mejora continua",
                        "rotulos": [
                            "Definición y clasificación operativa",
                            "Notificación obligatoria en 24 horas",
                            "Comités y análisis de demoras",
                            "Acreditación y mejora de calidad",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-acreditacion-csg-modelos",
                            "Estándares institucionales de calidad y acreditación del Consejo de Salubridad General aplicados a la trazabilidad documental, seguridad obstétrica y análisis de muerte materna.",
                        ),
                        "puntos": [
                            "La vigilancia epidemiológica define muerte materna como la defunción de una mujer durante el embarazo o dentro de los 42 días posteriores a su terminación, por cualquier causa relacionada o agravada por la gestación o su atención, excluyendo causas accidentales o incidentales. Se distingue en directa (hemorragia, preeclampsia, sepsis obstétrica), indirecta (cardiopatía o diabetes agravada por el embarazo) y tardía (43 días a un año).",
                            "En México, toda defunción materna es un evento de notificación inmediata obligatoria al Sistema Nacional de Vigilancia Epidemiológica (SINAVE) en un plazo máximo de 24 horas desde que se tiene conocimiento, además de su seguimiento en la red negativa de vigilancia. La Razón de Mortalidad Materna (RMM) se expresa como el número de defunciones maternas por cada 100,000 nacidos vivos estimados.",
                            "Cada caso es analizado por el Comité Hospitalario y Estatal para el Estudio de la Mortalidad Materna mediante metodología de eslabones críticos y modelo de las tres demoras (reconocer el signo de alarma y buscar atención, llegar oportunamente al establecimiento y recibir atención médica adecuada y eficaz). El propósito es identificar brechas estructurales, de insumos o de apego a guías para evitar nuevas muertes.",
                            "La articulación entre las Normas Oficiales Mexicanas y los estándares de certificación y acreditación del Consejo de Salubridad General permite transformar un requisito jurídico en una cultura viva de seguridad: listas de verificación, disponibilidad garantizada de caja roja obstétrica, trazabilidad del expediente y auditoría periódica de adherencia. Documentar con rigor no es papeleo defensivo, sino cuidado ético y responsabilidad social.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Normas esenciales en Ginecología y Obstetricia (México)",
                    "columnas": ["Norma / Marco", "Objeto principal", "Regla operativa clave para el R1"],
                    "filas": [
                        ["NOM-004-SSA3-2012", "Expediente clínico", "Fecha, hora, firma, cédula; sin tachaduras; archivo mínimo 5 años"],
                        ["NOM-007-SSA2-2016", "Embarazo, parto y puerperio", "Mínimo 5 consultas, tamizaje VIH/sífilis, Tdpa sem 20–36 (CENSIA)"],
                        ["NOM-005-SSA2-1993", "Planificación familiar", "Autonomía reproductiva, consejería posparto y consentimiento libre"],
                        ["NOM-046-SSA2-2005 (2016)", "Violencia familiar y sexual", "Atención inmediata sin denuncia previa; aviso oficial cuando proceda"],
                        ["Cero rechazo / SINAVE", "Emergencia y muerte materna", "Estabilizar antes de trasladar; notificar defunción en <24 horas"],
                    ],
                },
                "banderas_rojas": [
                    "Negar, retrasar o condicionar la atención de una emergencia obstétrica por falta de afiliación, documento, pago o convenio hospitalario.",
                    "Trasladar a una paciente obstétrica hemodinámicamente inestable sin estabilización previa ni confirmación del hospital receptor.",
                    "Solicitar consentimiento de oclusión tubaria bilateral durante el trabajo de parto activo o exigir autorización del cónyuge.",
                    "Alterar, borrar, tachar o completar retroactivamente notas del expediente clínico tras un evento adverso materno o perinatal.",
                    "Retrasar más de 24 horas la notificación inmediata de una defunción materna al sistema de vigilancia epidemiológica SINAVE.",
                ],
                "perlas": [
                    "La política de cero rechazo obliga a recibir y estabilizar toda emergencia obstétrica antes de cualquier trámite administrativo.",
                    "En la NOM-004 cada nota requiere fecha, hora, nombre, firma y cédula; el archivo institucional se conserva al menos cinco años.",
                    "La vacuna Tdpa se indica en cada embarazo entre las semanas 20 y 36 según CENSIA y la NOM-036-SSA2-2012.",
                    "Bajo la NOM-005, ningún médico puede condicionar la atención obstétrica a la aceptación de un método anticonceptivo.",
                    "La Razón de Mortalidad Materna mide defunciones maternas por cada 100,000 nacidos vivos; la notificación inmediata ocurre en menos de 24 horas.",
                    "Un expediente clínico objetivo, oportuno y sin juicios de valor es simultáneamente una herramienta de calidad y la mejor defensa médico-legal.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el bloque siete de Ginecología y Obstetricia R1 con el marco normativo mexicano en salud materna y reproductiva. Veremos cómo las Normas Oficiales Mexicanas guían tu expediente, tu consulta prenatal, la planificación familiar, el cero rechazo y la vigilancia de la muerte materna.",
                "puentes": [
                    "Empecemos por la base médico-legal de cada guardia: qué exige la NOM-004 dentro del expediente clínico obstétrico y el consentimiento informado.",
                    "Pasemos ahora a la NOM-007 y al enfoque preventivo del control prenatal, incluyendo tamizajes serológicos y vacunación Tdpa en cada gestación.",
                    "Revisemos la NOM-005 para garantizar autonomía real en planificación familiar y consejería anticonceptiva segura desde el posparto.",
                    "Abordemos el alcance de la NOM-046 para detectar violencia, atender sin denuncia previa y documentar hallazgos con objetividad.",
                    "Aclaremos la regla innegociable de cero rechazo ante cualquier emergencia obstétrica y el deber de estabilizar antes de trasladar.",
                    "Cerremos con la definición, la notificación en 24 horas al SINAVE y el análisis de demoras que nos permite prevenir la mortalidad materna.",
                ],
                "cierre": "Recuerda la brújula del R1: atiende y estabiliza primero, respeta la autonomía en todo momento, documenta con precisión bajo la NOM-004 y notifica sin demora cada evento crítico.",
            },
            "tarjetas": [
                card("¿Durante cuántos años mínimos debe conservarse el expediente clínico en México conforme a la NOM-004-SSA3-2012?", "Por un periodo mínimo de cinco años contados a partir de la fecha del último acto médico registrado."),
                card("¿Cuántas consultas prenatales mínimas establece la NOM-007-SSA2-2016 y cuándo se recomienda iniciarlas?", "Al menos cinco consultas prenatales con enfoque de riesgo, iniciando idealmente en el primer trimestre (antes de la semana ocho)."),
                card("¿En qué ventana gestacional se indica la vacuna Tdpa en México según CENSIA y la NOM-036-SSA2-2012?", "Una dosis en cada embarazo entre las semanas 20 y 36 de gestación (preferentemente de la semana 27 a la 36), sin importar vacunación previa contra tétanos."),
                card("¿Qué norma oficial mexicana regula los servicios de planificación familiar y exige consentimiento libre para anticoncepción definitiva?", "La NOM-005-SSA2-1993 (y su modificación de 2004), que prohíbe presiones institucionales o requerir autorización del cónyuge."),
                card("¿Por qué no debe recabarse el consentimiento de oclusión tubaria bilateral durante el periodo expulsivo o labor intensa?", "Porque el dolor y estrés agudo limitan la libertad y comprensión necesarias para un consentimiento informado éticamente válido."),
                card("¿En qué consiste la política de cero rechazo a la emergencia obstétrica en México?", "Obliga a toda institución pública o privada a brindar atención inmediata y estabilización sin exigir afiliación, pago, referencia ni convenio previo."),
                card("¿Qué elementos deben cumplirse antes de trasladar a una paciente con emergencia obstétrica a otro hospital?", "Estabilización hemodinámica y terapéutica inicial, confirmación formal del hospital receptor y traslado seguro con personal médico capacitado."),
                card("¿Qué define exactamente una muerte materna directa frente a una muerte materna indirecta?", "La directa deriva de complicaciones propias del embarazo, parto o puerperio (ej. hemorragia, eclampsia); la indirecta resulta de enfermedad previa o intercurrente agravada por la gestación."),
                card("¿Cuál es el plazo máximo para la notificación inmediata de una defunción materna al SINAVE en México?", "Dentro de las primeras 24 horas desde que el establecimiento o autoridad sanitaria tiene conocimiento de la defunción."),
                card("¿Qué denominador utiliza la Razón de Mortalidad Materna (RMM) en vigilancia epidemiológica?", "El número de defunciones maternas por cada 100,000 nacidos vivos estimados en un periodo y población determinados."),
                card("¿Qué significa corregir un error en una nota clínica manuscrita según la NOM-004-SSA3-2012?", "Trazar una línea que deje legible el texto previo o añadir una nota aclaratoria con fecha, hora y firma, sin tachaduras, enmendaduras ni corrector líquido."),
                card("¿Qué modelo de análisis emplean los comités de mortalidad materna para identificar brechas corregibles?", "El modelo de las tres demoras: buscar atención oportunamente, llegar al establecimiento adecuado y recibir manejo clínico oportuno y eficaz."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 29 años sin derechohabiencia llega a un hospital general público con embarazo de 35 semanas, tensión arterial de 168/112 mmHg y dolor en epigastrio. ¿Cuál es la conducta obligatoria según el marco mexicano vigente?",
                    [
                        ("Ingresarla de inmediato, estabilizarla con antihipertensivo y sulfato de magnesio, y resolver trámites administrativos después", True, "Exacto: la política de cero rechazo obliga a atender y estabilizar toda emergencia obstétrica sin importar afiliación o capacidad de pago."),
                        ("Referirla en taxi al hospital materno más cercano antes de tomar signos vitales para evitar costos hospitalarios", False, "Incumple el deber de atención y expone a la paciente a eclampsia o desprendimiento placentario durante el traslado no estabilizado."),
                        ("Solicitar primero una carta de no derechohabiencia del municipio antes de abrir expediente en urgencias", False, "Condicionar la atención de una emergencia obstétrica a trámites burocráticos viola la Ley General de Salud y el Acuerdo de Emergencia Obstétrica."),
                        ("Dejarla en sala de espera hasta que un familiar firme un pagaré de garantía", False, "Es una denegación ilegal de atención ante riesgo agudo de muerte materna y perinatal."),
                    ],
                ),
                preg(
                    2,
                    "Al revisar una nota de atención de parto escrita por un compañero en el expediente físico, detectas un error en la dosis registrada de oxitocina. Según la NOM-004-SSA3-2012, ¿cómo debe procederse?",
                    [
                        ("Cubrir el número con corrector líquido y reescribir la dosis correcta encima", False, "El uso de corrector invalida la integridad médico-legal del expediente y está prohibido por la NOM-004."),
                        ("Arrancar la hoja completa y redactar una nota nueva con la fecha original", False, "Sustituir hojas altera la trazabilidad legal del expediente y puede configurar falsificación documental."),
                        ("Mantener legible el dato previo y redactar una nota aclaratoria fechada, firmada y con cédula profesional explicando la corrección", True, "Correcto: la norma exige transparencia documental sin tachaduras, borraduras ni alteraciones ocultas."),
                        ("Omitir la corrección porque las notas de parto no se auditan después de 48 horas", False, "El expediente se conserva al menos cinco años y cualquier error en medicación compromete la seguridad clínica y legal."),
                    ],
                ),
                preg(
                    3,
                    "Una gestante de 30 semanas acude a control prenatal en septiembre. Recibió la vacuna Tdpa en su embarazo anterior hace dos años. ¿Qué esquema de vacunación corresponde indicar hoy?",
                    [
                        ("Ninguna vacuna contra tosferina porque mantiene inmunidad de por vida desde su embarazo previo", False, "Los anticuerpos maternos descienden rápidamente; se requiere refuerzo en cada gestación para proteger al recién nacido."),
                        ("Aplicar Tdpa en este embarazo (ventana 20–36 semanas) y recomendar vacuna contra influenza estacional", True, "Exacto: CENSIA y la NOM-036-SSA2-2012 indican una dosis de Tdpa en cada embarazo entre semanas 20 y 36, además de influenza estacional."),
                        ("Diferir Tdpa hasta el posparto inmediato para evitar fiebre durante el tercer trimestre", False, "Vacunar posparto pierde la transferencia transplacentaria activa de anticuerpos hacia el lactante."),
                        ("Administrar únicamente toxoide tetánico sin componente acelular de tosferina", False, "El componente pertussis acelular de Tdpa es precisamente el que protege contra tosferina grave en el recién nacido."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 24 años con dos hijos solicita información sobre anticoncepción definitiva en consulta prenatal. ¿Cuál requisito establece la NOM-005-SSA2-1993?",
                    [
                        ("Firma obligatoria del cónyuge o pareja como condición indispensable", False, "La autonomía reproductiva es estrictamente individual; exigir autorización de terceros vulnera sus derechos."),
                        ("Contar con al menos tres hijos vivos y ser mayor de 30 años", False, "La norma no impone cuotas arbitrarias de edad o paridad para ejercer el derecho a la planificación familiar."),
                        ("Pagar una fianza reembolsable para garantizar que no solicitará reversión", False, "Es ilegal e incompatible con los principios de gratuidad y libertad de elección en servicios públicos."),
                        ("Otorgar consejería veraz sobre irreversibilidad y alternativas, y recabar consentimiento informado por escrito sin presiones", True, "Correcto: la decisión debe ser libre, informada y voluntaria, documentada por escrito tras explicar carácter permanente y otras opciones."),
                    ],
                ),
                preg(
                    5,
                    "Una mujer de 32 años fallece en el día 28 poscesárea debido a tromboembolia pulmonar masiva. ¿Cómo debe clasificarse y en qué plazo debe notificarse?",
                    [
                        ("Muerte incidental sin notificación obligatoria por ocurrir fuera del hospital", False, "La tromboembolia pulmonar en el puerperio está estrechamente ligada al estado protrombótico gestacional y sí es notificable."),
                        ("Muerte materna tardía, con plazo de reporte trimestral al archivo estadístico", False, "La muerte tardía abarca de los 43 días al primer año; al día 28 es una defunción materna clásica de reporte inmediato."),
                        ("Muerte materna directa (dentro de los primeros 42 días posparto), con notificación inmediata en menos de 24 horas al SINAVE", True, "Exacto: entra en la definición estándar de muerte materna directa y exige notificación inmediata en menos de 24 horas."),
                        ("Defunción ginecológica no materna, sin revisión por el Comité de Mortalidad Materna", False, "Toda defunción dentro de 42 días vinculada al embarazo o puerperio obliga a análisis del comité correspondiente."),
                    ],
                ),
                preg(
                    6,
                    "Durante una consulta ginecológica, una mujer de 27 años presenta equimosis en ambos brazos de distinta evolución y relata en privado que su pareja la golpea. ¿Qué acción vulnera la NOM-046-SSA2-2005?",
                    [
                        ("Condicionar su curación y seguimiento médico a que acuda primero a levantar una denuncia penal", True, "Exacto: la NOM-046 prohíbe exigir denuncia penal previa como requisito para otorgar atención médica y medidas de protección."),
                        ("Separarla en un espacio privado lejos del acompañante para completar la entrevista de forma segura", False, "Es una buena práctica indispensable para evitar represalias y proteger a la paciente."),
                        ("Describir objetivamente localización, coloración y tamaño de las equimosis sin emitir juicios legales", False, "Corresponde al registro clínico objetivo y preciso exigido por NOM-004 y NOM-046."),
                        ("Brindar información sobre redes de apoyo y realizar el aviso oficial correspondiente conforme a la normativa", False, "Forma parte del cumplimiento institucional y ético en casos de violencia familiar."),
                    ],
                ),
                preg(
                    7,
                    "En el cálculo epidemiológico estatal de salud materna, ¿cuál de los siguientes indicadores expresa correctamente la Razón de Mortalidad Materna (RMM)?",
                    [
                        ("Defunciones maternas por cada 1,000 mujeres en edad reproductiva", False, "Ese indicador corresponde a la tasa de mortalidad materna en población femenina fértil, no a la RMM."),
                        ("Defunciones fetales tardías por cada 1,000 nacimientos totales", False, "Eso mide mortalidad fetal o perinatal, no mortalidad materna."),
                        ("Defunciones maternas totales divididas entre el número de camas de obstetricia", False, "No es un indicador epidemiológico estandarizado de mortalidad materna."),
                        ("Defunciones maternas por cada 100,000 nacidos vivos estimados", True, "Correcto: la RMM relaciona muertes maternas con la exposición obstétrica estimada por cada 100,000 nacidos vivos."),
                    ],
                ),
                preg(
                    8,
                    "Un hospital comunitario recibe a una puérpera con hemorragia obstétrica grave por atonía uterina y cuenta con personal limitado y sin unidad de terapia intensiva. ¿Cuál es la secuencia conforme a la normativa?",
                    [
                        ("Subirla de inmediato a una ambulancia sin accesos venosos para ahorrar minutos", False, "Trasladar sin estabilización inicial precipita choque irreversible y paro cardiaco en trayecto."),
                        ("Activar Código Mater, iniciar resucitación, uterotónicos y taponamiento según recursos, coordinar receptor confirmado y trasladar con equipo médico", True, "Exacto: estabilizar primero, gestionar cama en hospital receptor y garantizar traslado seguro con acompañamiento profesional."),
                        ("Negar el ingreso en el hospital comunitario por no disponer de terapia intensiva", False, "Contradice directamente la política de cero rechazo a la emergencia obstétrica."),
                        ("Esperar seis horas para evaluar si la hemorragia cede espontáneamente antes de coordinar referencia", False, "La tercera demora en hemorragia posparto cuesta vidas maternas evitables."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Emergencia obstétrica sin afiliación y rigor normativo en guardia R1",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 02:15 h arriba a urgencias una mujer de 23 años sin seguridad social ni acompañante, con embarazo de 33 semanas, visión borrosa, tensión arterial de 174/118 mmHg y edema facial marcado. Vigilancia pregunta si debe enviarla a otro hospital por no tener afiliación. ¿Qué indicas?",
                        "opciones": [
                            {"t": "Ordenar ingreso inmediato bajo política de cero rechazo, iniciar monitoreo, accesos venosos, sulfato de magnesio y antihipertensivo agudo", "ok": True, "ir": "n2", "fb": "Decisión exacta: la atención inmediata y estabilización de la emergencia obstétrica prevalecen sobre cualquier trámite administrativo."},
                            {"t": "Pedirle que se retire a un hospital privado o regrese en la mañana con su póliza vigente", "ok": False, "ir": "n1", "fb": "Violación grave a la Ley General de Salud y al Acuerdo de Emergencia Obstétrica con riesgo letal de eclampsia o evento vascular cerebral."},
                            {"t": "Llamar primero a trabajo social para verificar afiliación antes de colocar la vía intravenosa", "ok": False, "ir": "n1", "fb": "Cualquier retraso administrativo ante preeclampsia con datos de severidad configura una tercera demora peligrosa."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente se estabiliza parcialmente y el hospital no cuenta con unidad neonatal para 33 semanas. Además, durante la valoración confiesa que su pareja la empujó dos veces esta semana. ¿Cuál es tu manejo documental y de traslado?",
                        "opciones": [
                            {"t": "Trasladarla de inmediato en vehículo particular omitiendo escribir lo del empujón para evitar problemas legales", "ok": False, "ir": "n2", "fb": "Doble error: el traslado requiere estabilización y unidad confirmada, y omitir indicadores de violencia incumple NOM-046 y NOM-004."},
                            {"t": "Estabilizar cifras tensionales, confirmar hospital receptor, registrar nota completa bajo NOM-004 con relato objetivo entre comillas conforme a NOM-046 y activar red de apoyo", "ok": True, "ir": "n3", "fb": "Manejo ejemplar: asegura seguridad materno-fetal en el traslado y protege los derechos y la integridad legal de la paciente."},
                            {"t": "Obligarla a levantar denuncia penal en este momento como requisito para autorizar la ambulancia", "ok": False, "ir": "n2", "fb": "La NOM-046 prohíbe estrictamente condicionar la atención o referencia médica a la denuncia previa."},
                        ],
                    },
                    "n3": {
                        "texto": "Al revisar el borrador de la nota de traslado notas que un interno escribió una dosis equivocada de sulfato de magnesio y dejó en blanco la hora exacta. ¿Cómo cierras correctamente el expediente?",
                        "opciones": [
                            {"t": "Usar corrector blanco para borrar la dosis y dejar la hora sin llenar", "ok": False, "ir": "n3", "fb": "Contradice la NOM-004-SSA3-2012, que prohíbe enmendaduras y exige fecha, hora y trazabilidad íntegra."},
                            {"t": "Enviar el traslado sin firmar la nota para evitar asumir responsabilidad", "ok": False, "ir": "n3", "fb": "El expediente carecería de validez médico-legal y compromete la continuidad segura en el hospital receptor."},
                            {"t": "Agregar aclaración legible fechada y firmada con nombre y cédula corrigiendo la dosis, completar la hora exacta y entregar resumen clínico completo", "ok": True, "ir": "fin", "fb": "Excelente cierre normativo: cumple NOM-004 y garantiza continuidad clínica segura durante la referencia obstétrica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la ruta normativa en sala de urgencias: aplicaste cero rechazo, estabilización segura, detección y registro objetivo de violencia bajo NOM-046 e integridad del expediente bajo NOM-004.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle_popup.php?codigo=5272787"},
                {"nombre": "DOF — NOM-007-SSA2-2016, Atención de la mujer durante el embarazo, parto y puerperio", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5432289&fecha=07/04/2016"},
                {"nombre": "DOF — Modificación NOM-046-SSA2-2005, Violencia familiar, sexual y contra las mujeres", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5430957&fecha=24/03/2016"},
                {"nombre": "Gobierno de México (CENSIA) — Vacunación en el embarazo (Tdpa e influenza)", "anio": 2024, "url": "https://www.gob.mx/salud/censia"},
                {"nombre": "CONAMED — Recomendaciones y derechos generales de pacientes y personal médico", "anio": 2024, "url": "https://www.gob.mx/conamed"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b7-parto-humanizado-violencia-obstetrica",
            "numero": 2,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Parto humanizado y prevención de violencia obstétrica",
            "subtitulo": "Recomendaciones OMS 2018 para una experiencia positiva del parto, atención materna respetuosa, acompañante elegido, posiciones verticales, consentimiento explícito antes de intervenir y erradicación de prácticas violentas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Modelo OMS 2018 de parto respetuoso: comunicación y privacidad, acompañante elegido, libertad de movimiento, consentimiento explícito por intervención, erradicación de Kristeller y violencia obstétrica, apego inmediato",
            "preguntaInicial": "Atiendes en sala de labor a una primigesta sana de 25 años en fase activa de 6 cm con frecuencia fetal normal; solicita caminar, beber agua y que su pareja entre a acompañarla. Un adscrito sugiere indicarle ayuno estricto, dejarla inmóvil en decúbito dorsal, realizar tactos cada hora y practicar episiotomía rutinaria «para apurar». ¿Cómo fundamentas una atención respetuosa y basada en evidencia?",
            "resumen": {
                "intro": "El parto fisiológico no es una enfermedad que deba acelerarse sistemáticamente, sino un evento vital que exige seguridad clínica y trato digno. En 2018, la Organización Mundial de la Salud consolidó un cambio de paradigma: no basta sobrevivir al parto, toda mujer merece una experiencia positiva. Para el residente R1, prevenir la violencia obstétrica comienza con gestos cotidianos de respeto, comunicación transparente, consentimiento explícito y abandono definitivo de intervenciones rutinarias sin sustento científico.",
                "secciones": [
                    {
                        "titulo": "Experiencia positiva del parto según la OMS (2018)",
                        "rotulos": [
                            "Definición centrada en la mujer",
                            "Respeto a la fisiología normal",
                            "Individualización de la progresión",
                            "Entorno seguro y acogedor",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b7-svg-parto-humanizado",
                            "Ejes del parto humanizado basados en OMS 2018: trato respetuoso, acompañamiento, consentimiento explícito previo a cada maniobra y apego piel con piel inmediato.",
                        ),
                        "puntos": [
                            "La guía de la OMS de 2018 define una experiencia positiva del parto como aquella que satisface o supera las expectativas y creencias socioculturales de la mujer, e incluye dar a luz a un bebé sano en un entorno clínica y psicológicamente seguro, con apoyo emocional continuo de un acompañante elegido y personal competente, amable y respetuoso de su autonomía reproductiva y corporal.",
                            "El modelo recomienda desmedicalizar el trabajo de parto de bajo riesgo eliminando rutinas obsoletas que aumentan incomodidad sin beneficio demostrado: están desaconsejados el rasurado perineal, el enema evacuante sistemático, la canalización venosa rutinaria en gestantes sanas, la amniotomía temprana de rutina y la conducción indiscriminada con oxitocina cuando la progresión materno-fetal permanece normal y no existe indicación clínica objetiva documentada.",
                            "En sintonía con la evidencia contemporánea de curvas de parto (Zhang), la OMS sustituyó la regla rígida de un centímetro por hora en fase activa (iniciando a partir de los 5 cm) por una evaluación individualizada. Respetar ritmos fisiológicos distintos reduce cesáreas innecesarias por falsos diagnósticos de detención de la dilatación y disminuye intervenciones dolorosas que generan desconfianza, agotamiento y trauma.",
                            "En gestantes de bajo riesgo se favorece la auscultación intermitente de la frecuencia cardiaca fetal frente al monitoreo electrónico continuo rutinario, que eleva intervenciones quirúrgicas sin reducir parálisis cerebral ni mortalidad perinatal en este grupo. Iluminación tenue, privacidad visual, temperatura confortable y control de ruido hospitalario disminuyen ansiedad y favorecen la liberación de oxitocina endógena fisiológica.",
                        ],
                    },
                    {
                        "titulo": "Comunicación respetuosa, privacidad y acompañamiento continuo",
                        "rotulos": [
                            "Presentación y lenguaje comprensible",
                            "Preservación de la intimidad corporal",
                            "Acompañante de libre elección",
                            "Equidad cultural y no discriminación",
                        ],
                        "puntos": [
                            "La comunicación efectiva empieza al presentarse por nombre y cargo, mirar a la paciente a los ojos, explicarle en lenguaje sencillo y libre de tecnicismos su estado clínico y responder sus dudas sin impaciencia. Invalidar sus emociones con frases condescendientes o infantilizar su autonomía erosiona la alianza terapéutica y constituye una forma frecuente de maltrato verbal.",
                            "Durante exploraciones, pujos y puerperio inmediato debe salvaguardarse el pudor físico: cerrar cortinas o puertas, cubrir abdomen y piernas con sábanas limpias, limitar el número de personas presentes en la sala y pedir autorización previa cuando estudiantes o médicos en formación necesiten observar o participar. La docencia médica jamás debe imponerse sobre la dignidad de una paciente.",
                            "La evidencia de revisiones sistemáticas demuestra que el acompañamiento continuo por una persona de confianza elegida por la mujer (pareja, familiar o acompañante de apoyo) se asocia a menor necesidad de analgesia farmacológica, trabajo de parto más corto, menor tasa de parto instrumentado o cesárea y mayor satisfacción materna. Negar este derecho por rigidez administrativa carece de justificación clínica.",
                            "La interculturalidad exige reconocer y adaptar prácticas seguras —como uso de lengua indígena con intérprete calificado, posiciones tradicionales o compañía espiritual— evitando cualquier discriminación por edad, embarazo adolescente, condición económica, origen étnico, discapacidad, orientación sexual o estado serológico. El respeto incondicional a la equidad es un principio ético elemental en cualquier sala de obstetricia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente hablante de náhuatl ingresa en labor de 5 cm y el equipo se frustra porque no responde rápido en español; un residente pide dejar fuera a su hermana bilingüe «por reglamento». ¿Qué decisión cumple OMS 2018 y derechos humanos?",
                            "respuesta": "Permitir el ingreso inmediato de su hermana como acompañante de elección e intérprete provisional respetando su consentimiento, explicando hallazgos con calma y gestionando comunicación intercultural sin regaños ni aislamiento lingüístico.",
                        },
                    },
                    {
                        "titulo": "Equidad de género, ética clínica y prevención de violencia obstétrica",
                        "rotulos": [
                            "Definición de violencia obstétrica",
                            "Conductas activas y omisiones dañinas",
                            "Marco legal mexicano y CONAMED",
                            "Principios bioéticos en sala de labor",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-equidad-genero-helsinki",
                            "Enfoque de equidad de género, derechos humanos y respeto a la autonomía en la atención obstétrica y en los procesos de formación e investigación clínica.",
                        ),
                        "puntos": [
                            "La violencia obstétrica comprende toda acción u omisión por parte del personal de salud que apropie, dañe, humille o vulnere los procesos reproductivos de la mujer, manifestándose mediante trato deshumanizado, abuso verbal o físico, pérdida de autonomía, discriminación o medicalización innecesaria sin consentimiento informado. La Ley General de Acceso de las Mujeres a una Vida Libre de Violencia y múltiples códigos estatales reconocen y sancionan estas conductas.",
                            "Incluye ejemplos cotidianos que el residente debe aprender a erradicar: regañar, burlarse o culpabilizar a una mujer por gritar durante el dolor; ignorar sus peticiones de analgesia; realizar tactos vaginales bruscos o repetidos sin permiso; practicar episiotomía o cesárea sin indicación real; colocar anticonceptivos sin consentimiento válido; o realizar la peligrosa maniobra de Kristeller presionando el fondo uterino.",
                            "La Comisión Nacional de Arbitraje Médico (CONAMED) y la OMS advierten que el maltrato en el parto no solo produce quejas y responsabilidad jurídica, sino también depresión posparto, trastorno de estrés postraumático y rechazo a futuros controles prenatales. Cuando una paciente percibe hostilidad en el hospital, aumenta el riesgo de que busque atención tardía en embarazos posteriores, incrementando mortalidad evitable.",
                            "Los cuatro principios de la bioética clínica aterrizan directamente en cada turno obstétrico: autonomía (consentimiento y respeto al plan de parto seguro), beneficencia (promover bienestar materno-neonatal con evidencia), no maleficencia (erradicar Kristeller, tactos innecesarios y abuso) y justicia (trato equitativo para toda mujer, independientemente de si paga atención privada o acude sin afiliación).",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el periodo expulsivo, alguien sugiere presionar con el antebrazo el fondo uterino porque la paciente «se ve cansada». ¿Por qué debes negarte a ejecutar o avalar esta maniobra?",
                            "respuesta": "Porque la maniobra de Kristeller está proscrita por la OMS y las guías obstétricas: carece de beneficio comprobado, causa lesiones maternas graves (desgarros perineales severos, ruptura uterina, hematoma hepático) y compromiso fetal, constituyendo violencia obstétrica.",
                        },
                    },
                    {
                        "titulo": "Consentimiento informado explícito antes de cada procedimiento",
                        "rotulos": [
                            "Autorización verbal en cada tacto",
                            "Criterios para tactos e intervenciones",
                            "Episiotomía restrictiva y oxitocina",
                            "Plan de parto como diálogo vivo",
                        ],
                        "puntos": [
                            "El consentimiento informado en obstetricia no se agota al firmar una hoja general en admisión. Cada intervención invasiva requiere una autorización verbal específica, previa y reversible: explicar por qué se propone, qué sentirá la paciente, qué alternativas existen y esperar su confirmación afirmativa antes de iniciar. Realizar un procedimiento tras un «no» explícito vulnera gravemente su integridad corporal.",
                            "Los tactos vaginales son molestos y aumentan el riesgo de infección ascendente cuando existe rotura de membranas. La OMS recomienda realizarlos habitualmente cada cuatro horas durante la fase activa normal salvo sospecha clínica de alteración fetal, sangrado o urgencia. Antes de explorar, pide permiso, usa lubricación y técnica suave, retira de inmediato la mano si hay dolor intenso y comparte el hallazgo con respeto.",
                            "La episiotomía rutinaria debe erradicarse; solo se considera de forma selectiva ante sospecha de compromiso fetal agudo en el expulsivo, parto instrumentado o necesidad anatómica concreta, solicitando permiso informado y aplicando anestesia local efectiva previa (lidocaína o bloqueo pudendo). De igual modo, indicar oxitocina o amniotomía exige indicación obstétrica documentada, explicación previa y vigilancia continua de taquisistolia.",
                            "El plan de parto elaborado durante el embarazo es una valiosa herramienta de comunicación compartida, no un contrato rígido ni un desafío a la autoridad médica. Debe revisarse al ingreso con apertura y flexibilidad, validando preferencias seguras (música, iluminación, posición, apego) y explicando con honestidad cuándo una complicación emergente obliga a proponer un cambio para salvaguardar la vida materna o fetal.",
                        ],
                    },
                    {
                        "titulo": "Movilidad, posiciones verticales, nutrición y manejo del dolor",
                        "rotulos": [
                            "Libertad de movimiento y postura",
                            "Ingesta oral en bajo riesgo",
                            "Estrategias no farmacológicas",
                            "Analgesia farmacológica accesible",
                        ],
                        "puntos": [
                            "Permitir que la mujer camine, cambie de posición o utilice pelota obstétrica durante el primer periodo y adopte posturas verticales, en cuclillas, semisentada o en decúbito lateral en el expulsivo aprovecha la gravedad, amplía diámetros pélvicos, reduce la compresión aortocava y disminuye la percepción de dolor y la duración del expulsivo. La litotomía rígida con piernas atadas debe abandonarse en partos fisiológicos.",
                            "En embarazos de bajo riesgo sin factores que anticipen anestesia general urgente, restringir totalmente líquidos claros y alimentos ligeros carece de sustento en la evidencia moderna y favorece cetosis, deshidratación, agotamiento materno y ansiedad. Ofrecer agua, jugos claros, caldos o bocadillos ligeros según tolerancia sostiene la energía física indispensable para un trabajo de parto prolongado.",
                            "Las medidas no farmacológicas tienen excelente perfil de seguridad y deben ofrecerse activamente: técnicas de respiración pausada, masaje lumbar o sacro, aplicación de calor o frío local, hidroterapia o ducha tibia, musicoterapia y refuerzo emocional positivo. Acompañar con presencia serena transforma la experiencia del dolor sin afectar el bienestar fetal ni frenar la dinámica uterina.",
                            "El acceso a analgesia farmacológica —principalmente analgesia neuroaxial epidural cuando la paciente la solicita y no existe contraindicación médica— también forma parte de la atención humanizada. Negar alivio analgésico por creencias moralizantes («el parto debe doler») o retrasar injustificadamente la valoración anestésica es inaceptable; la mujer debe elegir con información clara entre opciones no farmacológicas y farmacológicas, sin verse obligada a soportar sufrimiento evitable ni perder movilidad antes de decidir.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una segundigesta de bajo riesgo en fase activa de 5 cm lleva cuatro horas sin ingerir agua por indicación rutinaria de ayuno y solicita algo ligero para beber y cambiar a posición sentada en pelota obstétrica; el monitoreo intermitente es normal. ¿Qué decides y cómo lo fundamentas?",
                            "respuesta": "Autorizas ingesta de líquidos claros y alimentos ligeros según tolerancia junto con libertad de postura y movimiento en pelota obstétrica. Según la OMS 2018, restringir oralidad y confinar al decúbito en bajo riesgo carece de sustento científico, favorece cetosis y fatiga materna y deteriora innecesariamente la experiencia positiva del parto.",
                        },
                    },
                    {
                        "titulo": "Pinzamiento tardío, apego inmediato y dilemas en sala de labor",
                        "rotulos": [
                            "Pinzamiento tardío del cordón",
                            "Piel con piel y primera hora",
                            "Autonomía ante rechazo terapéutico",
                            "Debriefing y mejora de cultura",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-bioetica-futilidad-dilemas",
                            "Marco bioético para deliberar conflictos en obstetricia: proporcionalidad terapéutica, respeto a la autonomía materna y resolución de dilemas sin coerción.",
                        ),
                        "puntos": [
                            "Cuando el recién nacido nace vigoroso y no requiere maniobras inmediatas de reanimación, se recomienda pinzar el cordón umbilical entre uno y tres minutos tras el nacimiento (no antes de 60 segundos). Esta práctica fisiológica incrementa la transfusión placentaria, eleva reservas neonatales de hierro y reduce anemia infantil durante los primeros meses de vida sin aumentar hemorragia materna posparto.",
                            "El contacto inmediato piel con piel madre-recién nacido —secando al bebé sobre el abdomen materno con paños tibios y gorro, mientras se realiza la valoración inicial sin separarlos— estabiliza temperatura, glucosa y frecuencia cardiaca neonatal, promueve colonización microbiana benéfica, facilita la lactancia materna temprana en la primera hora y fortalece el vínculo afectivo. Pesar, medir y realizar profilaxis ocular o de vitamina K puede esperar sin prisas a que concluya este primer encuentro.",
                            "Cuando una paciente plenamente competente rechaza una intervención recomendada (por ejemplo, inducción o cesárea), el residente jamás debe recurrir a coerción, amenazas ni retiro de atención. Se debe activar comunicación empática, explicar riesgos reales con cifras claras y lenguaje comprensible, convocar apoyo del médico adscrito y, si persiste el desacuerdo, involucrar al comité hospitalario de bioética documentando el diálogo respetuoso en el expediente.",
                            "Finalmente, el cambio cultural exige reconocer y corregir el lenguaje despectivo incluso en pasillos y entregas de guardia, evitar bromas sobre cuerpos o decisiones de las pacientes y realizar sesiones breves de retroalimentación tras partos difíciles. Si un residente presencia una conducta irrespetuosa de un superior o par, debe priorizar primero la protección y contención de la paciente y activar canales institucionales de reporte seguro y acompañamiento ético.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Prácticas respetuosas OMS 2018 frente a prácticas desaconsejadas",
                    "columnas": ["Área de atención", "Práctica basada en evidencia (mantener)", "Práctica dañina o sin sustento (erradicar)"],
                    "filas": [
                        ["Acompañamiento", "Acompañante elegido continuo en labor y nacimiento", "Aislamiento rutinario por rigidez administrativa"],
                        ["Progresión y monitoreo", "Auscultación intermitente en bajo riesgo; ritmo individual", "Tactos horarios o regla rígida de 1 cm/h desde 4 cm"],
                        ["Movilidad e ingesta", "Posición vertical/libre y líquidos claros en bajo riesgo", "Litotomía obligatoria y ayuno universal injustificado"],
                        ["Intervenciones pélvicas", "Consentimiento explícito; episiotomía selectiva", "Episiotomía rutinaria y maniobra de Kristeller"],
                        ["Recién nacido", "Pinzamiento tardío (1–3 min) y piel con piel inmediato", "Separación temprana rutinaria para pesar o bañar"],
                    ],
                },
                "banderas_rojas": [
                    "Ejecutar la maniobra de Kristeller presionando el fondo uterino durante el expulsivo (proscrita por riesgo materno-fetal grave).",
                    "Realizar tactos vaginales, rotura de membranas, infusión de oxitocina o episiotomía sin explicar y obtener consentimiento previo.",
                    "Regañar, burlarse, amenazar o culpabilizar a una mujer por manifestar dolor o miedo durante el trabajo de parto.",
                    "Negar el acompañamiento continuo o la analgesia solicitada sin justificación clínica objetiva ni alternativa respetuosa.",
                    "Separar innecesariamente al recién nacido vigoroso de su madre durante la primera hora para rutinas administrativas o antropometría.",
                ],
                "perlas": [
                    "La guía OMS 2018 exige no solo supervivencia, sino una experiencia positiva del parto centrada en dignidad y seguridad.",
                    "El acompañamiento continuo elegido reduce analgesia farmacológica, duración de labor, cesáreas y trauma emocional posparto.",
                    "En fase activa normal (desde 5 cm), los tactos vaginales se recomiendan cada cuatro horas con consentimiento verbal previo.",
                    "La episiotomía debe ser estrictamente selectiva; practicarla de rutina aumenta desgarros graves, dolor y dispareunia.",
                    "La violencia obstétrica incluye tanto agresiones verbales o físicas como omisiones, trato indiferente e intervenciones sin permiso.",
                    "Pinzar el cordón entre uno y tres minutos y favorecer piel con piel inmediato mejora reservas neonatales de hierro y lactancia temprana.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema abordamos el parto humanizado y la prevención de la violencia obstétrica. Más allá de la técnica, aprenderemos cómo la evidencia de la OMS de 2018 alinea el trato respetuoso, la autonomía y la seguridad materno-neonatal en cada sala de labor.",
                "puentes": [
                    "Comencemos por el giro histórico de la OMS en 2018: qué define una experiencia positiva del parto y qué rutinas obsoletas debemos dejar atrás.",
                    "Revisemos el poder clínico del lenguaje claro, la intimidad corporal, el acompañante elegido y la atención intercultural sin discriminación.",
                    "Identifiquemos con franqueza qué constituye violencia obstétrica en la ley mexicana y cómo la bioética guía cada decisión.",
                    "Hablemos del consentimiento informado real: por qué se solicita permiso antes de cada tacto, oxitocina o episiotomía restrictiva.",
                    "Veamos cómo la libertad de movimiento, las posturas verticales, la ingesta ligera y el manejo integral del dolor fortalecen la fisiología.",
                    "Cerremos con el pinzamiento tardío del cordón, el apego piel con piel en la primera hora y el manejo empático de desacuerdos clínicos.",
                ],
                "cierre": "Cada parto es irrepetible para la familia que acompañas. Pregunta antes de tocar, respeta la voz de la mujer, abandona rutinas innecesarias y haz de la empatía un estándar tan estricto como la asepsia.",
            },
            "tarjetas": [
                card("¿Cómo define la guía OMS 2018 una experiencia positiva del parto?", "Dar a luz a un bebé sano en un entorno clínica y psicológicamente seguro, con apoyo continuo, trato respetuoso, participación en decisiones y mínimas intervenciones innecesarias."),
                card("¿Qué umbral de dilatación y ritmo recomienda la OMS 2018 en lugar de la antigua regla rígida de 1 cm/hora desde 4 cm?", "Reconoce el inicio de la fase activa alrededor de los 5 cm y sustituye la regla rígida de 1 cm/h por una evaluación individualizada mientras madre y feto estén bien."),
                card("¿Qué beneficios clínicos comprobados aporta el acompañante continuo elegido por la mujer durante el parto?", "Menor necesidad de analgesia farmacológica, trabajo de parto más corto, menor tasa de cesárea o parto instrumentado y mayor satisfacción emocional materna."),
                card("¿Cada cuántas horas recomienda la OMS realizar tactos vaginales en una fase activa de evolución normal?", "Habitualmente cada cuatro horas en parto normal de bajo riesgo, siempre con permiso verbal explícito, técnica suave e indicación clínica."),
                card("¿Qué prácticas rutinarias de ingreso desaconseja expresamente la OMS 2018 en gestantes de bajo riesgo?", "Rasurado perineal, enema evacuante sistemático, venoclisis profiláctica rutinaria, ayuno universal estricto y monitoreo electrónico continuo de rutina."),
                card("¿Por qué está proscrita la maniobra de Kristeller en la atención del periodo expulsivo?", "No acelera de forma segura el nacimiento y causa desgarros perineales severos, ruptura uterina, traumatismo visceral materno y lesión o hipoxia fetal."),
                card("¿Qué diferencia existe entre episiotomía rutinaria y episiotomía restrictiva o selectiva?", "La rutinaria se aplica sistemáticamente sin beneficio y aumenta desgarros; la restrictiva se reserva para indicaciones precisas con anestesia local y consentimiento."),
                card("¿Qué conductas configuran violencia obstétrica conforme a la legislación mexicana y a la OMS?", "Maltrato verbal o físico, humillaciones, discriminación, negación de analgesia, procedimientos sin consentimiento, maniobras proscritas o colocación no consentida de anticonceptivos."),
                card("¿Cuáles son los beneficios de la posición vertical o lateral durante el periodo expulsivo?", "Aprovecha la gravedad, amplía diámetros pélvicos, reduce compresión aortocava, mejora confort materno y facilita una progresión fisiológica del descenso."),
                card("¿Qué tiempo mínimo y rango de pinzamiento tardío del cordón se recomienda en recién nacidos vigorosos?", "Entre uno y tres minutos tras el nacimiento (no antes de 60 segundos), lo que mejora reservas neonatales de hierro sin elevar hemorragia materna."),
                card("¿Qué cuatro beneficios inmediatos ofrece el contacto piel con piel en la primera hora tras el parto?", "Estabiliza temperatura y glucemia neonatal, disminuye estrés cardio-respiratorio, favorece lactancia materna exclusiva temprana y consolida el apego materno."),
                card("¿Cómo debe actuar el residente si una paciente competente rechaza una intervención recomendada en sala de labor?", "Sin coerción ni amenazas: dialogar con empatía, explicar riesgos y alternativas, involucrar al adscrito y al comité de bioética si persiste conflicto, y documentar todo."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una primigesta sana de 26 años se encuentra en fase activa de 6 cm con frecuencia cardiaca fetal normal. ¿Cuál conjunto de indicaciones se apega mejor a las recomendaciones OMS 2018?",
                    [
                        ("Acompañante elegido, ingesta de líquidos claros, movilidad libre, auscultación intermitente y tacto cada 4 horas con permiso previo", True, "Exacto: refleja fielmente el modelo de atención respetuosa y fisiológica de la OMS 2018 para bajo riesgo."),
                        ("Ayuno absoluto, decúbito supino obligatorio y tactos vaginales cada 60 minutos", False, "Son rutinas obsoletas que incrementan incomodidad, infección ascendente y cesáreas sin beneficio demostrado."),
                        ("Rasurado perineal, enema evacuante y amniotomía temprana sistemática para acelerar", False, "La OMS desaconseja estas prácticas de rutina por carecer de beneficio clínico en partos fisiológicos."),
                        ("Oxitocina profiláctica sistemática para forzar dilatación de 1.5 cm por hora", False, "Interfiere innecesariamente con la fisiología y eleva riesgo de taquisistolia y desaceleraciones fetales."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de las siguientes afirmaciones sobre el consentimiento informado en sala de labor es correcta?",
                    [
                        ("Una sola firma general en el área de admisión autoriza cualquier tacto, episiotomía o amniotomía posterior", False, "El consentimiento general hospitalario nunca sustituye la autorización específica previa a cada procedimiento invasivo."),
                        ("Solo se solicita permiso verbal si la paciente es mayor de 30 años y tiene parto privado", False, "El derecho al consentimiento informado es universal e independiente de edad o tipo de hospital."),
                        ("Antes de cada tacto vaginal, amniotomía, oxitocina o episiotomía debe explicarse el motivo y obtener autorización explícita de la mujer", True, "Correcto: la autonomía corporal exige información comprensible y permiso específico antes de intervenir."),
                        ("Si la paciente dice no durante un tacto doloroso, conviene terminar rápido sin retirar la mano", False, "Continuar contra la negativa expresa constituye agresión física y violencia obstétrica."),
                    ],
                ),
                preg(
                    3,
                    "¿En qué situación resulta aceptable realizar una episiotomía bajo el enfoque de uso restrictivo?",
                    [
                        ("En toda primigesta para prevenir desgarros grado I y II", False, "La episiotomía rutinaria no protege el periné y, por el contrario, aumenta desgarros complejos grado III y IV."),
                        ("Por indicación médica precisa (como compromiso fetal agudo en expulsivo o parto instrumentado), con anestesia local y consentimiento previo", True, "Exacto: la episiotomía selectiva solo se realiza ante beneficio clínico claro, garantizando analgesia y autorización."),
                        ("Cuando el equipo tiene prisa por desocupar la sala antes del cambio de turno", False, "La conveniencia operativa jamás justifica una incisión quirúrgica perineal."),
                        ("De manera profiláctica en toda paciente menor de 20 años", False, "La edad joven no es indicación obstétrica de episiotomía."),
                    ],
                ),
                preg(
                    4,
                    "Durante el expulsivo en una sala con poco personal, una mujer refiere miedo y grita por el dolor; un colega le dice «si no te callas, no te atendemos». ¿Cómo se clasifica esta conducta y qué impacto tiene?",
                    [
                        ("Motivación enérgica necesaria para lograr pujos eficaces", False, "Amenazar con negar atención jamás motiva y produce bloqueo fisiológico por estrés agudo."),
                        ("Acto administrativo interno sin relevancia clínica ni ética", False, "Afecta gravemente la seguridad emocional y vulnera derechos humanos fundamentales."),
                        ("Conducta aceptable cuando hay saturación en el servicio de obstetricia", False, "La sobrecarga laboral exige gestión institucional, nunca maltrato hacia las pacientes."),
                        ("Violencia obstétrica (trato verbal humillante y coercitivo), asociada a trauma psicológico y alejamiento futuro de servicios de salud", True, "Correcto: tanto la OMS como la ley mexicana condenan estas prácticas por dañar la salud mental y generar riesgo en futuros embarazos."),
                    ],
                ),
                preg(
                    5,
                    "Un recién nacido de término nace vigoroso, con llanto fuerte y buen tono muscular tras parto eutócico. ¿Cuál es la secuencia inmediata más adecuada?",
                    [
                        ("Pinzar en menos de 10 segundos y trasladarlo de inmediato a cuna radiante para pesar, medir y bañar", False, "El pinzamiento inmediato y la separación rutinaria privan al neonato de reservas de hierro y apego temprano."),
                        ("Separarlo de la madre durante dos horas en observación preventiva obligatoria", False, "Carece de indicación en un recién nacido sano y dificulta el inicio de la lactancia materna."),
                        ("Colocarlo de inmediato piel con piel sobre la madre, pinzar el cordón entre 1 y 3 minutos y favorecer lactancia en la primera hora", True, "Exacto: maximiza reservas de hierro, termorregulación, estabilidad metabólica y vínculo madre-hijo."),
                        ("Administrar fórmula láctea de cortesía antes de ofrecer el seno materno", False, "Contradice la recomendación de lactancia materna exclusiva temprana."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es la postura recomendada respecto a la maniobra de Kristeller en la atención moderna del parto?",
                    [
                        ("Está proscrita porque no tiene sustento de beneficio y eleva complicaciones materno-fetales graves", True, "Exacto: aumenta ruptura uterina, desgarros perineales severos, lesiones viscerales e hipoxia o trauma fetal."),
                        ("Se indica de rutina en el expulsivo cuando supera los 20 minutos en primigestas", False, "El expulsivo fisiológico en primigestas dura mucho más y Kristeller no debe usarse."),
                        ("Es segura siempre que la ejecuten dos personas con consentimiento verbal", False, "El consentimiento no vuelve segura ni ética una maniobra intrínsecamente peligrosa y proscrita."),
                        ("Reemplaza al monitoreo fetal durante el descenso cefálico", False, "No guarda relación alguna con la vigilancia fetal intraparto."),
                    ],
                ),
                preg(
                    7,
                    "Una gestante de bajo riesgo trae un plan de parto escrito donde solicita caminar, música tranquila y evitar enema. ¿Cuál es la actitud profesional adecuada?",
                    [
                        ("Descartarlo sin leer porque «los planes de parto solo complican el turno»", False, "Rechazar el diálogo daña la confianza y refuerza una atención autoritaria."),
                        ("Obligarla a firmar que renuncia a la atención hospitalaria si no acepta las rutinas habituales", False, "Configura coerción inaceptable frente a solicitudes seguras basadas en evidencia."),
                        ("Permitirlo únicamente si promete no pedir analgesia epidural más adelante", False, "La paciente conserva el derecho de cambiar de opinión respecto al alivio del dolor en cualquier momento."),
                        ("Revisarlo con apertura como herramienta de comunicación compartida, respaldar preferencias seguras y aclarar con honestidad qué cambiaría ante una urgencia", True, "Correcto: el plan de parto facilita decisiones compartidas y alinea expectativas entre la familia y el equipo."),
                    ],
                ),
                preg(
                    8,
                    "Respecto al alivio del dolor durante el trabajo de parto humanizado, ¿cuál enunciado es correcto?",
                    [
                        ("Solo deben permitirse técnicas no farmacológicas; la analgesia epidural contradice el parto humanizado", False, "El parto humanizado defiende el acceso equitativo a opciones tanto no farmacológicas como farmacológicas según decisión informada."),
                        ("Se deben ofrecer medidas no farmacológicas (respiración, masaje, movimiento, ducha tibia) y también analgesia farmacológica oportuna cuando la paciente la solicite", True, "Exacto: humanizar significa acompañar la elección informada de la mujer para el manejo seguro de su dolor."),
                        ("Conviene esperar hasta dilatación completa para considerar cualquier medida de alivio", False, "Retrasar el alivio del dolor causa sufrimiento innecesario y estrés fisiológico evitable."),
                        ("La sedación profunda intravenosa rutinaria es el estándar recomendado por la OMS", False, "La analgesia neuroaxial es el método farmacológico más eficaz y seguro; la sedación profunda rutinaria incrementa riesgos materno-neonatales."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Respeto, consentimiento y seguridad en un parto fisiológico de madrugada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 24 años, primigesta de bajo riesgo en fase activa (6 cm), acompañada por su madre. Solicita agua, caminar y que no le realicen tactos frecuentes porque le duelen mucho. El servicio está tranquilo y la frecuencia fetal es categoría I. ¿Cuál es tu plan?",
                        "opciones": [
                            {"t": "Explicarle con calma el estado clínico, validar la presencia de su madre, permitir líquidos claros y movilidad, usar auscultación intermitente y programar el próximo tacto en 4 horas pidiendo permiso", "ok": True, "ir": "n2", "fb": "Excelente aplicación de la OMS 2018: promueve fisiología, respeto, comodidad y seguridad materno-fetal."},
                            {"t": "Restringir líquidos, acostarla en litotomía fija e indicar oxitocina para «no alargar la guardia»", "ok": False, "ir": "n1", "fb": "Intervención injustificada y deshumanizante que incrementa dolor, estrés y riesgo de cesárea innecesaria."},
                            {"t": "Pedir a su madre que salga para que la paciente «se concentre mejor» y explorar cada hora", "ok": False, "ir": "n1", "fb": "Privarla del acompañante elegido y realizar tactos frecuentes vulnera derechos y evidencia científica."},
                        ],
                    },
                    "n2": {
                        "texto": "Cuatro horas después está en expulsivo vigoroso, prefiere posición semisentada vertical y la cabeza fetal corona lentamente con buena frecuencia cardiaca fetal. Un compañero se acerca con tijeras de episiotomía sin hablarle. ¿Qué haces?",
                        "opciones": [
                            {"t": "Dejar que corte rápidamente para ahorrar cinco minutos de expulsivo", "ok": False, "ir": "n2", "fb": "La episiotomía rutinaria sin indicación ni consentimiento constituye una intervención dañina y violencia obstétrica."},
                            {"t": "Indicar también presión sobre el fondo uterino mientras se realiza el corte", "ok": False, "ir": "n2", "fb": "Sumar maniobra de Kristeller eleva gravemente el riesgo de ruptura uterina y desgarros anales complejos."},
                            {"t": "Detener con tacto la maniobra innecesaria, respetar la postura elegida, realizar protección perineal suave y explicar a la paciente cada avance antes de tocar", "ok": True, "ir": "n3", "fb": "Manejo ético y seguro: evita episiotomía innecesaria, protege el periné y mantiene el consentimiento y respeto en todo momento."},
                        ],
                    },
                    "n3": {
                        "texto": "Nace una niña vigorosa con llanto enérgico. La enfermera pregunta si pinza de inmediato el cordón para llevársela a la mesa de calor y pesarla. ¿Qué decides?",
                        "opciones": [
                            {"t": "Pinzar antes de 10 segundos y separarla durante una hora para completar trámites", "ok": False, "ir": "n3", "fb": "Desaprovecha la transfusión placentaria fisiológica y dificulta el apego y la lactancia temprana."},
                            {"t": "Colocarla piel con piel sobre la madre secándola con paño tibio, esperar 1 a 3 minutos para pinzar el cordón y apoyar inicio de lactancia materna", "ok": True, "ir": "fin", "fb": "Cierre perfecto de parto humanizado: maximiza seguridad hematológica neonatal, vínculo y experiencia positiva del parto."},
                            {"t": "Darle biberón con suero glucosado en cuanto termine el alumbramiento", "ok": False, "ir": "n3", "fb": "Innecesario en neonato sano vigoroso y perjudicial para la lactancia exclusiva."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste un parto respetuoso basado en evidencia: garantizaste acompañante, movilidad, consentimiento explícito, erradicaste prácticas violentas y aseguraste apego inmediato con pinzamiento tardío.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO Recommendations: Intrapartum Care for a Positive Childbirth Experience", "anio": 2018, "url": "https://www.who.int/publications/i/item/9789241550215"},
                {"nombre": "WHO Statement: Prevention and Elimination of Disrespect and Abuse During Facility-Based Childbirth", "anio": 2014, "url": "https://www.who.int/publications/i/item/WHO-RHR-14.23"},
                {"nombre": "DOF — Ley General de Acceso de las Mujeres a una Vida Libre de Violencia", "anio": 2024, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LGAMVLV.pdf"},
                {"nombre": "DOF — NOM-007-SSA2-2016, Atención del embarazo, parto y puerperio", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5432289&fecha=07/04/2016"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b7-atencion-violencia-sexual-nom046",
            "numero": 3,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Atención inicial a víctimas de violencia sexual",
            "subtitulo": "NOM-046-SSA2-2005 (modificación 2016): atención sin denuncia previa, profilaxis posexposición para VIH (<72 h, 28 días), profilaxis de ITS, anticoncepción de emergencia (<120 h), contención emocional, cadena de custodia e interrupción voluntaria",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ruta de urgencias NOM-046: estabilización y primeros auxilios psicológicos sin denuncia previa, terapia antirretroviral profiláctica <72 h, profilaxis ITS, anticoncepción 120 h, cadena de custodia e IVE (>=12 vs <12 años)",
            "preguntaInicial": "Acude a urgencias ginecológicas una joven de 19 años, 18 horas después de una agresión sexual con penetración vaginal sin protección; está llorando, aún no acude al Ministerio Público y pregunta si puede recibir medicamentos para prevenir VIH y embarazo sin levantar denuncia hoy. ¿Qué prioridades clínicas, profilácticas, emocionales y médico-legales ejecutas en la primera hora?",
            "resumen": {
                "intro": "La violencia sexual constituye una emergencia médica y de derechos humanos que exige respuesta inmediata, compasiva y técnicamente impecable. En México, la NOM-046-SSA2-2005 y su modificación de 2016 obligan a todas las unidades médicas a brindar atención integral urgente sin supeditarla a trámites ministeriales. Como residente R1, tus decisiones durante las primeras horas determinan la prevención de VIH, infecciones de transmisión sexual, embarazo no deseado y revictimización psicológica, además de resguardar eventual evidencia forense.",
                "secciones": [
                    {
                        "titulo": "Recepción urgente, atención sin denuncia previa y primeros auxilios",
                        "rotulos": [
                            "Cero condicionamiento legal",
                            "Seguridad y estabilización física",
                            "Primeros auxilios psicológicos",
                            "Entrevista sin revictimización",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b7-svg-violencia-sexual",
                            "Protocolo integral inicial bajo NOM-046-SSA2-2005: prioridad sanitaria sin denuncia previa, profilaxis VIH/ITS, anticoncepción de emergencia, cadena de custodia e interrupción voluntaria.",
                        ),
                        "puntos": [
                            "La NOM-046-SSA2-2005 (modificación 2016) establece que toda persona sobreviviente de violencia sexual tiene derecho a atención médica de urgencia inmediata, gratuita y confidencial sin exigir denuncia penal previa ni presencia de agentes del Ministerio Público. Esperar trámites legales retrasa la profilaxis crítica contra VIH y embarazo y vulnera la autonomía de quien decide si denunciar o en qué momento hacerlo.",
                            "La primera valoración sigue el orden vital habitual: descartar traumatismo craneoencefálico, lesiones hemorrágicas genitales o anales, signos de estrangulamiento o intoxicación por sustancias facilitadoras de sumisión química. Asegura un cubículo privado, ofrece compañía de apoyo si la paciente la desea y explica paso a paso lo que ocurrirá, recordándole en todo momento que ella mantiene control sobre su cuerpo.",
                            "Los primeros auxilios psicológicos reducen el impacto del estrés agudo: escuchar sin interrumpir ni cuestionar, validar que no tuvo culpa alguna, normalizar reacciones como llanto, temblor o bloqueo afectivo, garantizar sensación de seguridad inmediata y evaluar riesgo suicida o violencia doméstica recurrente con la pareja o conviviente. Antes del egreso coordina seguimiento con psicología o psiquiatría especializada.",
                            "La anamnesis se realiza una sola vez en un ambiente sereno para evitar revictimización por interrogatorios repetitivos. Recoge únicamente los datos clínicos necesarios: fecha y hora exacta de la agresión (para calcular ventanas de 72 y 120 horas), tipo de contacto y cavidades expuestas, uso de preservativo, posibilidad de embarazo previo, alergias farmacológicas, vacunación contra hepatitis B y tétanos, y estado serológico conocido.",
                        ],
                    },
                    {
                        "titulo": "Profilaxis posexposición para VIH y manejo preventivo de ITS",
                        "rotulos": [
                            "Terapia antirretroviral profiláctica",
                            "Seguimiento serológico de VIH",
                            "Profilaxis antibacteriana y tricomonas",
                            "Vacunación contra VHB, VPH y tétanos",
                        ],
                        "puntos": [
                            "Ante exposición de riesgo apreciable (penetración vaginal, anal u oral con eyaculación o lesión mucosa, agresor desconocido o seropositivo), debe iniciarse terapia antirretroviral profiláctica posexposición para VIH lo antes posible, idealmente dentro de las primeras horas y sin rebasar las 72 horas posevento, durante 28 días continuos. El esquema preferente combina tenofovir/emtricitabina con dolutegravir según lineamientos nacionales vigentes, tras prueba rápida basal de VIH.",
                            "No se debe negar ni retrasar la primera dosis de profilaxis posexposición para VIH mientras llegan resultados de laboratorio basal (química sanguínea, biometría hemática, función hepática y prueba de embarazo). La adherencia es determinante: entrega antiemético sintomático si es necesario, explica efectos adversos leves esperables y programa citas de seguimiento serológico a las 4–6 semanas, 3 meses y 6 meses según protocolo institucional.",
                            "De acuerdo con la guía CDC 2021 y protocolos nacionales, la profilaxis empírica de ITS bacterianas y parasitarias ante agresión sexual incluye ceftriaxona 500 mg intramuscular dosis única (1 g si pesa 150 kg o más) para gonorrea, doxiciclina 100 mg vía oral cada 12 horas por 7 días para clamidia (sustituir por azitromicina 1 g vía oral dosis única si hay embarazo o duda) y metronidazol 500 mg vía oral cada 12 horas por 7 días en mujeres.",
                            "Antes de iniciar antibióticos pueden obtenerse muestras basales mediante pruebas de amplificación de ácidos nucleicos (NAAT) para gonorrea y clamidia, además de serología basal para sífilis y hepatitis B y C. Asimismo, revisa el esquema de vacunación para iniciar o completar vacuna contra hepatitis B (con inmunoglobulina específica si el agresor es positivo conocido), vacuna contra virus del papiloma humano si es elegible y refuerzo antitetánico ante heridas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 22 años acude 20 horas después de agresión sexual vaginal con prueba de embarazo aún dudosa por retraso menstrual de una semana. ¿Qué ajustes aplicas a la profilaxis empírica de ITS y a la prevención de VIH?",
                            "respuesta": "Inicias de inmediato profilaxis posexposición para VIH por 28 días (dentro de las 72 h), aplicas ceftriaxona 500 mg IM dosis única, reemplazas doxiciclina por azitromicina 1 g vía oral dosis única ante posible embarazo y valoras metronidazol 500 mg c/12 h por 7 días.",
                        },
                    },
                    {
                        "titulo": "Anticoncepción de emergencia dentro de las 120 horas",
                        "rotulos": [
                            "Ventana terapéutica de 120 horas",
                            "Opciones orales: levonorgestrel y ulipristal",
                            "DIU de cobre como más eficaz",
                            "Prueba basal y consejería clara",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Integración de intervenciones preventivas urgentes tras violencia sexual: profilaxis farmacológica, vacunación contra hepatitis B, VPH y tétanos, y determinantes de salud.",
                        ),
                        "puntos": [
                            "Toda mujer en edad reproductiva con capacidad gestacional y sin embarazo confirmado merece oferta inmediata de anticoncepción de emergencia dentro de las primeras 120 horas (cinco días) posteriores a la agresión sexual. Cuanto antes se administre, mayor es la probabilidad de inhibir o retrasar la ovulación; por ello no se debe esperar la cita del día siguiente ni resultados tardíos para entregar el medicamento en urgencias.",
                            "El levonorgestrel 1.5 mg vía oral en dosis única es accesible y seguro; mantiene mayor eficacia en las primeras 72 horas y puede utilizarse hasta las 120 horas con descenso progresivo. El acetato de ulipristal 30 mg vía oral dosis única conserva alta eficacia hasta las 120 horas y resulta superior a levonorgestrel en mujeres con mayor índice de masa corporal; no debe reiniciarse anticoncepción hormonal combinada sino cinco días después.",
                            "El dispositivo intrauterino (DIU) de cobre insertado dentro de las primeras 120 horas constituye el método de anticoncepción de emergencia más eficaz (>99 % de protección), independientemente del peso corporal, y ofrece además anticoncepción continua de larga duración. Su colocación solo debe realizarse con pleno consentimiento de la paciente, una vez descartada infección cervical purulenta aguda y valorando su tolerancia al examen pélvico.",
                            "Siempre realiza una prueba de embarazo basal para descartar gestación previa (sin que ello implique daño teratogénico conocido por levonorgestrel si hubiese embarazo incidental). Explica que la anticoncepción de emergencia no interrumpe un embarazo establecido, advierte que la menstruación puede adelantarse o retrasarse y recomienda repetir prueba en dos o tres semanas si no se presenta sangrado menstrual esperado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega a urgencias una paciente de 26 años con índice de masa corporal de 33 kg/m² a las 96 horas de una agresión sexual sin protección; no desea colocación de DIU hoy por dolor emocional. ¿Qué opción farmacológica priorizas?",
                            "respuesta": "Acetato de ulipristal 30 mg vía oral en dosis única, ya que conserva superior eficacia entre las 72 y 120 horas posexposición y frente a levonorgestrel en personas con mayor peso corporal, además de explicar cuándo iniciar un método regular.",
                        },
                    },
                    {
                        "titulo": "Exploración clínica respetuosa, documentación y cadena de custodia",
                        "rotulos": [
                            "Consentimiento para cada revisión",
                            "Mapa objetivo de lesiones",
                            "Toma y embalaje de indicios",
                            "Trazabilidad de cadena de custodia",
                        ],
                        "puntos": [
                            "La exploración física y genital requiere consentimiento informado específico; la paciente puede negarse a cualquier parte del examen o detenerlo cuando lo necesite, sin perder su derecho a profilaxis ni anticoncepción. Idealmente se realiza un solo examen conjunto o bien documentado para evitar exploraciones repetidas que retraumaticen, priorizando siempre la presencia de personal acompañante si la paciente así lo solicita.",
                            "Documenta en el expediente con rigor descriptivo y lenguaje neutro bajo la NOM-004: estado emocional aparente, signos vitales y descripción detallada de cada lesión extragenital y anogenital (localización anatómica por carátula de reloj en vagina o ano, morfología, dimensiones en centímetros, coloración y sangrado), apoyándote en diagramas corporales. Evita concluir legalmente si «hubo violación» o emitir juicios sobre su vestimenta o conducta.",
                            "Cuando la paciente desea denuncia o peritaje forense —y el establecimiento cuenta con insumos y personal capacitado—, se recolectan muestras biológicas antes del baño o lavado (hisopos vaginales, anales u orales, uñas, ropa manchada) dejándolas secar al ambiente. Todo indicio biológico debe embalarse en sobres o bolsas de papel limpio, nunca en plástico hermético, porque la humedad prolifera hongos y degrada el ADN.",
                            "La cadena de custodia garantiza que los indicios no sean alterados, sustituidos ni extraviados desde su obtención hasta su entrega a la autoridad ministerial. Cada recipiente se sella, etiqueta con nombre o código, fecha, hora, sitio anatómico y firma de quien recolecta, registrando de manera cronológica cada persona que recibe, resguarda o traslada la evidencia, con hora, firma y cargo exactos.",
                        ],
                    },
                    {
                        "titulo": "Interrupción voluntaria del embarazo conforme a NOM-046 (2016)",
                        "rotulos": [
                            "Solicitud bajo protesta de decir verdad",
                            "Umbral de 12 años de edad",
                            "Objeción de conciencia individual",
                            "Atención oportuna y confidencial",
                        ],
                        "puntos": [
                            "La modificación de 2016 a la NOM-046-SSA2-2005 garantiza en todo México el acceso a la interrupción voluntaria del embarazo producto de violación como servicio médico urgente y obligatorio en instituciones públicas de salud. No se requiere denuncia penal previa, averiguación ministerial ni autorización judicial: basta una solicitud por escrito bajo protesta de decir verdad en la que se declare que el embarazo proviene de violación.",
                            "El criterio etario es decisivo y debe dominarse con precisión absoluta: en personas de 12 años de edad o más, la solicitud escrita y el consentimiento corresponden directamente a la propia paciente de manera autónoma e informada. En menores de 12 años, la solicitud debe presentarla el padre, la madre o, a falta de éstos, el tutor legal conforme a las disposiciones de protección a la infancia.",
                            "El personal médico no está facultado ni obligado a interrogar, investigar o verificar la veracidad del dicho de la paciente más allá de recibir la solicitud bajo protesta de decir verdad. Exigir pruebas de la agresión, retrasar deliberadamente el procedimiento o filtrar la información constituye una violación grave a la norma y a los derechos reproductivos con consecuencias administrativas y jurídicas.",
                            "La objeción de conciencia es estrictamente individual (nunca institucional), debe estar previamente declarada y no exime de responsabilidad al establecimiento: todo hospital público debe garantizar personal médico no objetor disponible o referencia inmediata para que la atención ocurra sin demora ni riesgo para la paciente. Ante urgencia vital o hemorragia activa, la atención médica nunca puede negarse por objeción.",
                        ],
                        "ejercicio": {
                            "pregunta": "Acude una adolescente de 13 años con embarazo de 9 semanas producto de violación, presentando solicitud escrita bajo protesta de decir verdad; el médico adscrito de turno es objetor de conciencia. ¿Cuál es la ruta correcta según NOM-046 (2016)?",
                            "respuesta": "Reconocer su autonomía para firmar directamente al tener 12 años o más (sin exigir denuncia ni firma parental) y activar de inmediato a un médico no objetor o referencia oportuna para efectuar el procedimiento sin demora.",
                        },
                    },
                    {
                        "titulo": "Aspectos legales, población pediátrica y seguimiento integral",
                        "rotulos": [
                            "Aviso en niñas, niños y adolescentes",
                            "Cuidado del entorno y confidencialidad",
                            "Red interdisciplinaria de seguimiento",
                            "Evaluación de riesgo de seguridad",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Responsabilidad legal y protección de derechos humanos en el manejo inicial de violencia sexual: trazabilidad documental, confidencialidad y acceso oportuno sin barreras.",
                        ),
                        "puntos": [
                            "Cuando la víctima es menor de edad, el equipo médico actúa bajo el principio del interés superior de la niñez: garantiza protección inmediata, evalúa riesgo de abuso intrafamiliar (evitando entregar a la menor a un presunto agresor) y notifica a la Procuraduría de Protección de Niñas, Niños y Adolescentes y al Ministerio Público conforme a la ley, ajustando profilaxis y dosis antibióticas a peso pediátrico.",
                            "La confidencialidad del expediente bajo NOM-004 y NOM-046 es absoluta frente a medios de comunicación, familiares no autorizados o curiosos dentro del hospital. Las copias certificadas o informes periciales solo se entregan a la paciente o a la autoridad ministerial o judicial mediante requerimiento oficial fundado y motivado, resguardando siempre la privacidad de la identidad de la sobreviviente.",
                            "La atención no concluye al cerrar la nota de urgencias. Es indispensable entregar plan escrito comprensible con fechas para valoración psicológica continua, seguimiento de adherencia y toxicidad a la terapia antirretroviral profiláctica, repetición de serologías de VIH, sífilis y hepatitis, prueba de embarazo de control a las dos o tres semanas y vinculación con refugios o líneas de crisis cuando exista peligro.",
                            "Antes del alta confirma con la paciente a qué lugar seguro regresará, quién la acompañará y qué signos de alarma justifican volver de inmediato (sangrado genital abundante, fiebre, dolor pélvico, erupción o ictericia medicamentosa, o ideas de autolesión). Como residente R1, tu actitud calmada, respetuosa y firme puede convertirse en el punto de inflexión que ayude a una persona a recuperar su seguridad.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Ventanas de intervención urgente en violencia sexual (NOM-046)",
                    "columnas": ["Intervención", "Ventana clave", "Conducta estándar (adultos / adolescentes >=45 kg)"],
                    "filas": [
                        ["Atención médica y apoyo", "Inmediata (sin demora)", "Sin exigir denuncia penal previa; primeros auxilios psicológicos"],
                        ["Profilaxis posexposición VIH", "Ideal primeras horas (<72 h)", "Terapia antirretroviral profiláctica por 28 días + seguimiento serológico"],
                        ["Profilaxis ITS empírica", "Primera consulta urgente", "Ceftriaxona 500 mg IM + doxiciclina 100 mg c/12 h × 7 d (azitro si embarazo) + metronidazol"],
                        ["Anticoncepción de emergencia", "Hasta 120 horas (5 días)", "DIU cobre (>99 %), ulipristal 30 mg VO o levonorgestrel 1.5 mg VO"],
                        ["Interrupción voluntaria (IVE)", "Conforme a NOM-046 (2016)", "Bajo protesta escrita: >=12 años firma ella; <12 años padre/madre/tutor"],
                    ],
                },
                "banderas_rojas": [
                    "Retrasar o negar atención médica, profilaxis o anticoncepción exigiendo que la víctima levante primero una denuncia penal.",
                    "Dejar pasar la ventana de 72 horas para iniciar terapia antirretroviral profiláctica posexposición para VIH por esperar laboratorios basales.",
                    "Indicar doxiciclina como profilaxis de clamidia sin descartar embarazo o sin sustituirla por azitromicina 1 g dosis única.",
                    "Guardar muestras biológicas forenses húmedas en bolsas de plástico herméticas, destruyendo la integridad del ADN en cadena de custodia.",
                    "Exigir autorización judicial o firma parental a una paciente de 12 años o más que solicita interrupción voluntaria por violación bajo NOM-046.",
                ],
                "perlas": [
                    "La atención médica bajo NOM-046 jamás se condiciona a una denuncia penal previa ni a la presencia del Ministerio Público.",
                    "La profilaxis posexposición para VIH debe iniciarse antes de las 72 horas y completarse durante 28 días con seguimiento serológico.",
                    "En embarazo o sospecha de embarazo tras agresión sexual, sustituye doxiciclina por azitromicina 1 g vía oral dosis única.",
                    "La anticoncepción de emergencia cubre hasta 120 horas; el DIU de cobre es la opción más eficaz, seguido de ulipristal en mayor peso.",
                    "En cadena de custodia, deja secar los indicios biológicos y embálalos siempre en papel rotulado, sellado y trazable.",
                    "Conforme a la modificación 2016 de la NOM-046: a partir de los 12 años la paciente firma su solicitud bajo protesta; menor de 12 años, padre, madre o tutor.",
                ],
            },
            "guion": {
                "entrada": "En el tema tres revisamos una competencia clínica y ética de máxima trascendencia: la atención inicial a víctimas de violencia sexual bajo la NOM-046-SSA2-2005. Aprenderemos a actuar con rapidez, rigor científico y total respeto desde el minuto uno.",
                "puentes": [
                    "Primero, la regla rectora de urgencias: atención inmediata y primeros auxilios psicológicos sin exigir denuncia penal previa.",
                    "Luego detallaremos la terapia antirretroviral profiláctica para VIH antes de 72 horas, los antibióticos empíricos de ITS y la vacunación.",
                    "Continuaremos con la anticoncepción de emergencia hasta las 120 horas, comparando levonorgestrel, ulipristal y DIU de cobre.",
                    "Revisaremos cómo documentar hallazgos con objetividad y resguardar indicios biológicos sin romper la cadena de custodia.",
                    "Aclararemos el protocolo legal exacto para la interrupción voluntaria del embarazo según la modificación 2016 y el umbral de los 12 años.",
                    "Cerremos con la protección de niñas, niños y adolescentes, confidencialidad y plan seguro de seguimiento tras el alta.",
                ],
                "cierre": "Cuando recibas a una sobreviviente de violencia sexual, tu calma, tu rapidez profiláctica y tu respeto protegen su salud y devuelven autonomía. Nunca condicionamos la salud a la denuncia.",
            },
            "tarjetas": [
                card("¿Se requiere denuncia penal previa para otorgar atención médica y profilaxis tras violencia sexual según la NOM-046-SSA2-2005?", "No. La atención médica de urgencia, profilaxis VIH/ITS, anticoncepción de emergencia y apoyo emocional se brindan de inmediato sin exigir denuncia previa."),
                card("¿Cuál es la ventana máxima y la duración total de la terapia antirretroviral profiláctica posexposición para VIH?", "Debe iniciarse idealmente en las primeras horas y máximo dentro de las 72 horas posteriores a la exposición, completando 28 días continuos."),
                card("Según CDC 2021, ¿qué esquema antibiótico empírico oral/IM cubre gonorrea, clamidia y tricomoniasis en mujeres adultas tras agresión sexual?", "Ceftriaxona 500 mg IM dosis única (1 g si >=150 kg), doxiciclina 100 mg VO c/12 h por 7 días y metronidazol 500 mg VO c/12 h por 7 días."),
                card("¿Por qué fármaco debe sustituirse la doxiciclina si la víctima de violencia sexual está embarazada o no puede descartarse embarazo?", "Por azitromicina 1 g vía oral en dosis única para cubrir Chlamydia trachomatis de manera segura durante la gestación."),
                card("¿Cuál es el plazo máximo para ofrecer anticoncepción de emergencia y cuál es el método más eficaz?", "Hasta 120 horas (5 días) posevento; el DIU de cobre es el más eficaz (>99 %), seguido por acetato de ulipristal 30 mg VO hasta 120 h y levonorgestrel 1.5 mg VO."),
                card("¿Qué ventaja ofrece el acetato de ulipristal sobre el levonorgestrel entre las 72 y 120 horas o en IMC elevado?", "Mantiene una tasa de eficacia anticonceptiva superior tardíamente (72–120 h) y en pacientes con sobrepeso u obesidad."),
                card("¿Por qué los indicios biológicos en cadena de custodia deben embalarse en sobres de papel y nunca en plástico?", "Porque el plástico retiene humedad, promueve proliferación de hongos y bacterias y degrada el material genético (ADN) impidiendo el peritaje."),
                card("¿Qué requisito documental solicita la NOM-046 (mod. 2016) para realizar interrupción voluntaria del embarazo por violación?", "Una solicitud por escrito bajo protesta de decir verdad de que el embarazo es producto de violación, sin exigir denuncia penal ni autorización judicial."),
                card("En la NOM-046 (mod. 2016), ¿quién firma la solicitud de interrupción voluntaria si la paciente tiene 12 años o más frente a menor de 12 años?", "Con 12 años o más solicita y consiente directamente la propia paciente; siendo menor de 12 años solicita el padre, madre o tutor legal."),
                card("¿Cómo opera la objeción de conciencia según la NOM-046 en servicios públicos ante una interrupción voluntaria del embarazo?", "Es estrictamente individual (nunca institucional) y obliga al establecimiento a contar con personal no objetor o referir de inmediato sin retrasar la atención."),
                card("¿Qué vacunas deben revisarse y ofrecerse tras una agresión sexual en urgencias?", "Hepatitis B (con inmunoglobulina si el agresor es positivo conocido), virus del papiloma humano según elegibilidad por edad y refuerzo antitetánico si hay heridas."),
                card("¿Qué significa revictimización en la entrevista clínica y cómo se evita?", "Es causar daño emocional adicional al repetir interrogatorios o emitir juicios; se evita con una sola entrevista privada, empática y lenguaje objetivo."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 21 años acude 14 horas tras violación vaginal sin preservativo. Manifiesta que no desea acudir aún al Ministerio Público. ¿Cuál es la acción prioritaria del médico R1?",
                    [
                        ("Iniciar de inmediato estabilización, apoyo emocional, prueba basal, terapia antirretroviral profiláctica, profilaxis ITS y anticoncepción de emergencia sin exigir denuncia", True, "Exacto: la NOM-046 obliga a brindar atención urgente integral sin condicionarla a una denuncia penal previa."),
                        ("Indicarle que regrese en cuanto cuente con copia certificada de la carpeta de investigación", False, "Retrasar la atención vulnera sus derechos y hace perder la ventana crítica de prevención de VIH y embarazo."),
                        ("Limitarse a dar analgésicos y suspender toda profilaxis hasta que autorice un perito médico legista", False, "No existe ningún impedimento legal para otorgar profilaxis inmediata antes de un peritaje."),
                        ("Avisar obligatoriamente a sus padres aunque sea mayor de edad y se niegue", False, "Rompe gravemente la confidencialidad médica protegida por la NOM-004 y NOM-046."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es el esquema temporal correcto para la profilaxis posexposición para VIH en una agresión sexual de alto riesgo?",
                    [
                        ("Hasta 120 horas posevento durante 7 días continuos", False, "120 horas es la ventana de anticoncepción de emergencia, no la de profilaxis para VIH."),
                        ("Dentro de las primeras 72 horas posevento, con esquema de 28 días continuos y seguimiento serológico", True, "Correcto: cuanto más pronto mejor dentro de las 72 horas, manteniendo adherencia por 28 días."),
                        ("Esperar dos semanas para confirmar seroconversión antes de prescribir antirretrovirales", False, "Perdería toda la eficacia profiláctica al permitir el establecimiento de la infección."),
                        ("Una sola dosis intramuscular de ceftriaxona reemplaza la terapia antirretroviral", False, "Ceftriaxona solo cubre gonorrea bacteriana y no tiene acción contra VIH."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente de 25 años tras agresión sexual presenta embarazo intrauterino incidental de 6 semanas confirmado por prueba. ¿Qué antibiótico debe sustituirse en la profilaxis empírica de ITS?",
                    [
                        ("Sustituir ceftriaxona por gentamicina oral", False, "Ceftriaxona es segura en embarazo y gentamicina no es esquema de elección oral para gonorrea."),
                        ("Mantener doxiciclina y suspender todos los demás medicamentos", False, "Doxiciclina se evita en embarazo; existen alternativas seguras y eficaces."),
                        ("Sustituir doxiciclina por azitromicina 1 g vía oral en dosis única", True, "Exacto: azitromicina 1 g dosis única es el esquema seguro de elección para cubrir clamidia durante la gestación."),
                        ("Omitir toda cobertura antibacteriana por seguridad fetal", False, "Las infecciones no tratadas como gonorrea o clamidia conllevan graves riesgos materno-fetales."),
                    ],
                ),
                preg(
                    4,
                    "¿Qué opción ofrece la mayor eficacia anticonceptiva de emergencia cuando una sobreviviente acude a las 108 horas de una agresión sexual?",
                    [
                        ("Esperar a la siguiente menstruación para iniciar anticonceptivos orales combinados", False, "Deja sin protección frente al embarazo actual."),
                        ("Duplicar dosis de anticonceptivo oral combinado antiguo con estrógenos altos", False, "Menos eficaz y con más efectos adversos que las opciones modernas recomendadas."),
                        ("Levonorgestrel 0.75 mg dosis única exclusivamente", False, "Dosis incompleta y eficacia notablemente reducida después de 72 horas."),
                        ("Dispositivo intrauterino (DIU) de cobre (si existe consentimiento y sin cervicitis aguda), o acetato de ulipristal 30 mg VO como alternativa oral superior", True, "Correcto: ambos mantienen alta eficacia hasta 120 horas, siendo el DIU de cobre el método de mayor efectividad (>99 %)."),
                    ],
                ),
                preg(
                    5,
                    "Durante la recolección de indicios biológicos para peritaje solicitado por la paciente, ¿qué práctica garantiza la integridad de la cadena de custodia?",
                    [
                        ("Colocar las prendas húmedas dentro de bolsas de plástico cerradas al vacío", False, "La humedad en plástico degrada el ADN y favorece crecimiento micótico."),
                        ("Dejar los hisopos y prendas sin rotular en una charola común hasta el cambio de turno", False, "Rompe la trazabilidad y facilita contaminación o extravío de evidencia."),
                        ("Secar al ambiente, embalar en papel limpio, sellar, etiquetar con datos de recolección y registrar cronológicamente cada firma de transferencia", True, "Exacto: cumple preservación biológica y trazabilidad legal ininterrumpida de la cadena de custodia."),
                        ("Realizar primero un lavado vaginal antiséptico antes de tomar los hisopos", False, "Elimina evidencia biológica indispensable antes de su recolección."),
                    ],
                ),
                preg(
                    6,
                    "Una adolescente de 15 años acude acompañada de una tía solicitando interrupción voluntaria del embarazo producto de violación, con solicitud escrita bajo protesta de decir verdad. ¿Qué dicta la NOM-046 (mod. 2016)?",
                    [
                        ("Al tener 12 años o más, puede firmar su solicitud y consentimiento de forma directa sin requerir autorización judicial ni denuncia previa", True, "Exacto: la modificación de 2016 reconoce la autonomía para solicitar IVE por violación desde los 12 años mediante escrito bajo protesta."),
                        ("Exigir presencia obligatoria de ambos padres y sentencia firme de un juez antes de proceder", False, "Contradice abiertamente la modificación 2016 de la NOM-046."),
                        ("Negar el procedimiento en cualquier hospital público por tratarse de una menor de 18 años", False, "Vulnera derechos sexuales, reproductivos y sanitarios de adolescentes."),
                        ("Obligar al médico a realizar una investigación policial para verificar el relato", False, "La norma prohíbe al personal médico exigir pruebas o verificar el dicho más allá de la solicitud bajo protesta."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál enunciado describe correctamente la objeción de conciencia ante una solicitud de interrupción voluntaria por violación en un hospital público?",
                    [
                        ("El director puede declarar objetor a todo el hospital y negar referencia a otras unidades", False, "La objeción jamás es institucional y no exime del deber de garantizar la prestación del servicio."),
                        ("Puede invocarse incluso cuando la paciente presenta choque hemorrágico y riesgo vital inmediato", False, "Ante urgencia vital nunca procede negar la atención médica necesaria."),
                        ("Permite retener el expediente de la paciente durante dos semanas para desalentarla", False, "Es una dilación ilícita contraria a NOM-004 y NOM-046."),
                        ("Es estrictamente individual y exige garantizar de inmediato un médico no objetor o referencia oportuna para no poner en riesgo a la paciente", True, "Correcto: equilibra libertad de conciencia individual con garantía efectiva del derecho a la salud."),
                    ],
                ),
                preg(
                    8,
                    "Al redactar la nota clínica en el expediente de una mujer atendida por violencia sexual, ¿cuál redacción cumple mejor con NOM-004 y NOM-046?",
                    [
                        ("«Paciente sufrió violación agravada claramente culpable el agresor por llegar ebria»", False, "Incluye calificación jurídica y juicio moral impropios del acto médico."),
                        ("«Refiere agresión sexual hace 18 h; se observan dos equimosis violáceas de 3 × 2 cm en cara interna de muslo izquierdo y eritema en horquilla posterior»", True, "Exacto: lenguaje neutro, preciso, anatómico y libre de revictimización o conclusiones legales."),
                        ("«Sin comentarios relevantes; se prescribe medicamento y se egresa»", False, "Omite datos clínicos esenciales para continuidad terapéutica y eventual requerimiento legal."),
                        ("«Sospecho que exagera el relato porque no lloraba durante el interrogatorio»", False, "Las respuestas emocionales al trauma varían ampliamente; escribir sospechas subjetivas revictimiza y daña el expediente."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Guardia nocturna bajo NOM-046: profilaxis urgente y cadena de custodia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 23:00 h llega a urgencias una mujer de 20 años, 26 horas después de una agresión sexual con penetración vaginal sin protección. Está angustiada, no desea ir aún a la fiscalía y pregunta si puedes ayudarla sin denuncia. ¿Cuál es tu respuesta inicial?",
                        "opciones": [
                            {"t": "Llevarla a un cubículo privado, ofrecer primeros auxilios psicológicos, descartar lesiones agudas y explicar que recibirá profilaxis y atención completa hoy sin necesidad de denuncia previa", "ok": True, "ir": "n2", "fb": "Excelente inicio: cumple NOM-046, protege su autonomía y reduce impacto emocional agudo."},
                            {"t": "Decirle que la atención preventiva solo se inicia con oficio del Ministerio Público", "ok": False, "ir": "n1", "fb": "Error normativo grave: viola la NOM-046 y desperdicia ventanas profilácticas críticas."},
                            {"t": "Pedirle que cuente los detalles tres veces en el pasillo frente a varios internos para agilizar la nota", "ok": False, "ir": "n1", "fb": "Falta grave de privacidad y revictimización innecesaria."},
                        ],
                    },
                    "n2": {
                        "texto": "Descartas lesiones hemorrágicas y la prueba rápida de VIH y la de embarazo son negativas. La paciente acepta profilaxis completa. ¿Qué paquete terapéutico indicas en esta consulta?",
                        "opciones": [
                            {"t": "Solo ketorolaco y citarla en cinco días para ver resultados de laboratorio", "ok": False, "ir": "n2", "fb": "Pierde por completo la ventana de 72 h para VIH y de 120 h para anticoncepción de emergencia."},
                            {"t": "Terapia antirretroviral profiláctica para VIH (28 días), ceftriaxona 500 mg IM + doxiciclina 100 mg c/12 h × 7 d + metronidazol 500 mg c/12 h × 7 d, anticoncepción de emergencia y valoración de vacunas VHB/VPH", "ok": True, "ir": "n3", "fb": "Esquema completo basado en NOM-046 y guías CDC 2021 dentro de todas las ventanas críticas."},
                            {"t": "Antibiótico tópico vaginal y levonorgestrel únicamente, omitiendo VIH por ser prueba basal negativa", "ok": False, "ir": "n2", "fb": "La prueba basal negativa no descarta exposición reciente en periodo de ventana; por ello se indica profilaxis posexposición."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de terminar, la paciente cambia de parecer y solicita recolectar indicios biológicos por si decide denunciar mañana. ¿Cómo manejas la muestra de su ropa interior y los hisopos vaginales?",
                        "opciones": [
                            {"t": "Meter todo húmedo en una bolsa plástica hermética y dejarla sin nombre en el mostrador", "ok": False, "ir": "n3", "fb": "La humedad en plástico degrada el ADN y omitir rotulación destruye la cadena de custodia."},
                            {"t": "Secar al ambiente, embalar en papel limpio, sellar, etiquetar con datos exactos e iniciar formato de cadena de custodia con firmas y horas, además de entregar plan de seguimiento", "ok": True, "ir": "fin", "fb": "Actuación íntegra: preserva la evidencia científica, protege la confidencialidad y asegura continuidad clínica y psicológica."},
                            {"t": "Decirle que ya no se puede tomar nada después de haber pasado 24 horas", "ok": False, "ir": "n3", "fb": "Aún a las 26 horas pueden recuperarse indicios útiles si no hubo lavado reciente; negar la toma sin valorar desperdicia evidencia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la ruta integral NOM-046: atención inmediata sin denuncia previa, profilaxis VIH/ITS, anticoncepción de emergencia, contención emocional y cadena de custodia impecable.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — Modificación a la NOM-046-SSA2-2005, Violencia familiar, sexual y contra las mujeres", "anio": 2016, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5430957&fecha=24/03/2016"},
                {"nombre": "CDC — Sexually Transmitted Infections Treatment Guidelines: Sexual Assault", "anio": 2021, "url": "https://www.cdc.gov/std/treatment-guidelines/sexual-assault-adults.htm"},
                {"nombre": "WHO — Responding to Intimate Partner Violence and Sexual Violence Against Women", "anio": 2013, "url": "https://www.who.int/publications/i/item/9789241548595"},
                {"nombre": "Gobierno de México (CENSIDA) — Guía de manejo antirretroviral y profilaxis posexposición", "anio": 2024, "url": "https://www.gob.mx/censida"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b7-mbe-ginecoobstetricia",
            "numero": 4,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Medicina basada en evidencia en ginecoobstetricia",
            "subtitulo": "Pregunta PICO, búsqueda en PubMed/Cochrane, lectura crítica de guías ACOG/FIGO/OMS/CENETEC vigente, pruebas diagnósticas, NNT/NNH, OR frente a RR, sistema GRADE y ensayos WOMAN, MAGPIE, CRASH-2 y ASPRE",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Pirámide MBE y GRADE aplicados a obstetricia: pregunta PICO, lectura crítica, sensibilidad/especificidad/NNT/OR vs RR y ensayos emblemáticos WOMAN, MAGPIE, CRASH-2 y ASPRE",
            "preguntaInicial": "En el pase de visita, una compañera propone iniciar ácido acetilsalicílico 150 mg cada noche desde la semana 12 a una gestante con factores de alto riesgo para preeclampsia; otra insiste en 81 mg diarios por leer una recomendación distinta. ¿Cómo estructuras una pregunta PICO, qué indicadores bioestadísticos buscas y qué demuestra la comparación entre el ensayo ASPRE y la postura ACOG/USPSTF?",
            "resumen": {
                "intro": "La medicina basada en evidencia integra tres pilares indivisibles: la mejor evidencia científica disponible, la experiencia clínica del médico y los valores informados de cada paciente. Durante el primer año de residencia en Ginecología y Obstetricia recibirás consejos heredados, protocolos antiguos y artículos contradictorios; saber formular preguntas precisas, localizar guías oficiales vigentes y traducir números estadísticos a decisiones seguras en sala de labor evita prácticas obsoletas y eleva tu juicio clínico.",
                "secciones": [
                    {
                        "titulo": "Pregunta PICO y búsqueda eficiente en fuentes oficiales",
                        "rotulos": [
                            "Estructura clínica PICO y PICOT",
                            "Operadores booleanos y términos MeSH",
                            "Pirámide de jerarquía de evidencia",
                            "Fuentes oficiales frente a enlaces viejos",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b7-svg-mbe-gyo",
                            "Integración práctica de la medicina basada en evidencia en ginecoobstetricia: PICO, lectura crítica, bioestadística esencial, GRADE y cuatro ensayos pivotales.",
                        ),
                        "puntos": [
                            "Toda búsqueda clínica comienza transformando una duda ambigua en una pregunta estructurada PICO: paciente o población específica (P), intervención o prueba evaluada (I), comparador o placebo (C) y desenlace clínicamente relevante (O), pudiendo añadir horizonte temporal (T). Formular «en gestantes con riesgo de preeclampsia, ¿aspirina 150 mg nocturna comparada con placebo reduce preeclampsia pretérmino?» filtra ruido editorial de forma inmediata.",
                            "En PubMed/MEDLINE conviene combinar descriptores estandarizados MeSH con texto libre usando operadores booleanos: AND restringe resultados uniendo conceptos distintos, OR amplía sinónimos (por ejemplo, preeclampsia OR pre-eclampsia) y NOT excluye con cautela para no perder artículos útiles. Filtrar por tipo de publicación (metaanálisis, ensayos controlados aleatorizados y guías) acelera respuestas fiables en guardia.",
                            "La pirámide clásica ordena los diseños por riesgo decreciente de sesgo: desde opiniones de expertos y reportes de casos, pasando por estudios transversales, casos y controles y cohortes, hasta ensayos aleatorizados y revisiones sistemáticas con metaanálisis. Sin embargo, la pirámide no es mecánica: un ensayo mal cegado con pérdidas elevadas puede aportar menos certeza que una cohorte prospectiva rigurosa.",
                            "Al consultar guías nacionales e internacionales, prioriza repositorios institucionales vigentes —PubMed, Biblioteca Cochrane, OMS, ACOG, FIGO, SMFM, NICE y los portales oficiales actualizados de la Secretaría de Salud/CENETEC— en lugar de depender de enlaces heredados o repositorios obsoletos que suelen quedar rotos o desactualizados. Verifica siempre el año de publicación, la fecha de la última revisión y la ausencia de retracciones editoriales.",
                        ],
                    },
                    {
                        "titulo": "Lectura crítica de ensayos aleatorizados y guías clínicas",
                        "rotulos": [
                            "Aleatorización y ocultamiento",
                            "Cegamiento e intención de tratar",
                            "Superioridad frente a no inferioridad",
                            "Evaluación crítica con AGREE II",
                        ],
                        "puntos": [
                            "Al leer un ensayo aleatorizado revisa primero su validez interna: ¿la generación de la secuencia fue realmente aleatoria y existió ocultamiento de la asignación para impedir que el investigador escogiera qué paciente entraba a cada brazo? Cuando el ocultamiento falla, el sesgo de selección puede inflar artificialmente el efecto terapéutico hasta en un treinta por ciento.",
                            "Valora también si hubo cegamiento de pacientes, clínicos y evaluadores del desenlace (crucial en variables subjetivas como intensidad del dolor obstétrico), la tasa de pérdidas al seguimiento (idealmente inferior al 20 %) y si se aplicó análisis por intención de tratar, que mantiene a cada participante en su grupo original para preservar la aleatorización y reflejar mejor la práctica real.",
                            "Los ensayos de superioridad buscan probar que un fármaco es mejor que el estándar, mientras que los de no inferioridad intentan demostrar que no resulta peor más allá de un margen predefinido aceptable (por ejemplo, menor costo o mejor tolerancia, como comparar carbetocina termoestable frente a oxitocina en hemorragia posparto). En no inferioridad es indispensable verificar tanto el análisis por intención de tratar como por protocolo.",
                            "Para juzgar una guía clínica de ACOG, FIGO, OMS o CENETEC emplea el instrumento AGREE II: comprueba que el alcance sea claro, incluya participación interdisciplinaria y de pacientes, realice búsqueda sistemática transparente, declare explícitamente conflictos de interés financieros y separe con nitidez la calidad metodológica de la evidencia frente a las opiniones de consenso local.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un ensayo abierto que compara analgesia epidural frente a opioides intravenosos, 25 % de las pacientes del grupo control cambian al brazo epidural y los autores excluyen a quienes cambiaron del análisis final. ¿Qué sesgo principal introduce esta exclusión?",
                            "respuesta": "Pérdida de la comparabilidad creada por la aleatorización (sesgo de desgaste/exclusión al omitir el análisis por intención de tratar), lo que distorsiona la estimación real del efecto y suele sobreestimar la ventaja del tratamiento.",
                        },
                    },
                    {
                        "titulo": "Sistema GRADE y jerarquización práctica de recomendaciones",
                        "rotulos": [
                            "Cuatro niveles de certeza",
                            "Cinco factores que degradan",
                            "Factores que elevan la certeza",
                            "Recomendación fuerte vs condicional",
                        ],
                        "figura": fig_png(
                            "bioetica-nb3-piramide-mbe",
                            "Jerarquía metodológica de la evidencia clínica: desde reportes observacionales hasta revisiones sistemáticas, integrando evaluación crítica y ética de las decisiones.",
                        ),
                        "puntos": [
                            "La mayoría de guías contemporáneas como la OMS utilizan el sistema GRADE para calificar la certeza de la evidencia en cuatro niveles: alta, moderada, baja y muy baja. Por defecto, los ensayos aleatorizados arrancan con certeza alta y los estudios observacionales con certeza baja, pero ambos pueden modificarse según el rigor real de los resultados para cada desenlace individual.",
                            "Cinco limitaciones obligan a descender uno o dos niveles la certeza: riesgo de sesgo metodológico, inconsistencia entre resultados de distintos estudios (heterogeneidad elevada), evidencia indirecta (poblaciones o desenlaces diferentes a tu paciente), imprecisión (intervalos de confianza amplios que cruzan la línea de no efecto o muestras pequeñas) y sesgo de publicación (ocultamiento de ensayos negativos).",
                            "En contraste, un estudio observacional muy bien diseñado puede ascender de categoría ante tres situaciones: magnitud de efecto muy grande sin confusores plausibles, gradiente dosis-respuesta consistente o presencia de sesgos residuales que en realidad hubieran reducido el efecto observado. Esto explica por qué intervenciones obstétricas históricas sin ensayos contra placebo mantienen respaldo sólido cuando el beneficio resulta contundente.",
                            "GRADE distingue además la fuerza de la recomendación en fuerte (cuando los beneficios superan claramente los daños para casi todas las pacientes) o condicional/débil (cuando el balance es estrecho o depende de preferencias, recursos o contexto local). Una recomendación condicional invita a deliberar abiertamente con la mujer y compartir la decisión, nunca a imponer una conducta uniforme sin explicación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una revisión sistemática de dos ensayos pequeños sobre un tocolítico nuevo encuentra un riesgo relativo de 0.72 con intervalo de confianza al 95 % de 0.35 a 1.48. ¿Qué dominio GRADE obliga a degradar la certeza de esta evidencia?",
                            "respuesta": "Imprecisión: el intervalo de confianza es sumamente amplio e incluye tanto un beneficio relevante (0.35) como un posible daño significativo (1.48), por lo que no permite concluir eficacia real ni seguridad con confianza.",
                        },
                    },
                    {
                        "titulo": "Bioestadística diagnóstica y medidas de efecto (OR frente a RR)",
                        "rotulos": [
                            "Sensibilidad, especificidad y valores",
                            "Razones de verosimilitud clínica",
                            "RR frente a OR en obstetricia",
                            "Intervalo de confianza frente a valor p",
                        ],
                        "puntos": [
                            "La sensibilidad mide la proporción de enfermas correctamente detectadas (útil para tamizaje: una prueba muy sensible con resultado negativo descarta la enfermedad), mientras que la especificidad mide la proporción de sanas correctamente identificadas (una prueba específica positiva confirma). En contraste, el valor predictivo positivo y el negativo dependen estrechamente de la prevalencia de la afección en tu población atendida.",
                            "Las razones de verosimilitud positiva (LR+) y negativa (LR-) resumen cuánto cambia la probabilidad de un diagnóstico independientemente de la prevalencia: un LR+ mayor de 10 modifica sustancialmente la probabilidad posprueba hacia confirmar, y un LR- menor de 0.1 la reduce con fuerza hacia descartar. Resultan especialmente útiles al interpretar pruebas rápidas de preeclampsia o rotura prematura de membranas.",
                            "El riesgo relativo (RR) divide la incidencia en expuestas entre la incidencia en no expuestas, mientras que la razón de momios (OR) proviene habitualmente de estudios de casos y controles o regresión logística. Regla crucial para el R1: cuando el desenlace es raro (<10 %), OR y RR se aproximan; si el desenlace obstétrico es frecuente (por ejemplo, cesárea o náusea >20 %), el OR sobrestima la magnitud del RR.",
                            "Un valor p menor de 0.05 únicamente informa poca compatibilidad con la hipótesis nula bajo el modelo elegido, pero no distingue relevancia clínica ni tamaño del efecto. Por ello analiza siempre el intervalo de confianza del 95 %: una reducción de la duración de labor de ocho minutos puede ser estadísticamente significativa en diez mil pacientes y carecer de impacto clínico real.",
                        ],
                    },
                    {
                        "titulo": "Reducción absoluta, NNT, NNH y traslado a la cama de la paciente",
                        "rotulos": [
                            "Relativo frente a absoluto",
                            "Cálculo práctico de NNT",
                            "Número necesario para dañar (NNH)",
                            "Aplicabilidad al riesgo basal",
                        ],
                        "puntos": [
                            "Los titulares científicos suelen enfatizar reducciones relativas de riesgo porque lucen impresionantes, pero la decisión clínica exige conocer la reducción absoluta de riesgo (RAR = incidencia en control menos incidencia en intervención). Una reducción relativa del 50 % suena enorme, pero bajar un evento del 0.2 % al 0.1 % produce una RAR de apenas 0.1 %, muy distinta a bajar del 20 % al 10 %.",
                            "El número necesario a tratar (NNT = 1 / RAR en proporción decimal, o 100 / RAR en porcentaje) traduce un ensayo a escala humana: indica cuántas pacientes debemos tratar para evitar un desenlace desfavorable adicional. En general, mientras menor sea el NNT y más grave el evento evitado (como eclampsia o muerte por hemorragia), mayor valor asistencial aporta la intervención.",
                            "En el lado opuesto, el número necesario para dañar (NNH = 1 / incremento absoluto de riesgo) cuantifica cuántas pacientes expuestas producirán un efecto adverso adicional (como toxicidad por magnesio o hemorragia gástrica). Comparar siempre NNT frente a NNH junto con la severidad clínica de ambos desenlaces permite evaluar si el tratamiento ofrece un beneficio neto real para la mujer.",
                            "Recuerda que el NNT depende directamente del riesgo basal de la paciente: el sulfato de magnesio ofrece un NNT mucho menor en preeclampsia con datos de severidad que en preeclampsia leve sin severidad. Antes de aplicar cualquier estudio a una paciente en tu unidad, verifica si comparte edad, comorbilidades, edad gestacional y acceso a monitoreo semejantes a los criterios de inclusión del ensayo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un protocolo profiláctico reduce la sepsis puerperal tras cesárea no programada del 8 % al 4 % en el brazo intervenido, mientras aumenta náusea leve transitoria del 10 % al 12 %. Calcula RAR, NNT y NNH.",
                            "respuesta": "RAR = 8 % − 4 % = 4 % (0.04), por lo que NNT = 1 / 0.04 = 25 cesáreas para prevenir una sepsis puerperal. El incremento absoluto de náusea leve es 2 % (0.02), dando un NNH = 50; el beneficio neto es claramente favorable.",
                        },
                    },
                    {
                        "titulo": "Cuatro ensayos emblemáticos que transformaron la obstetricia",
                        "rotulos": [
                            "Ensayo WOMAN (ácido tranexámico)",
                            "Ensayo MAGPIE (sulfato de magnesio)",
                            "CRASH-2 como puente conceptual",
                            "Ensayo ASPRE frente a pauta ACOG",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-diseno-eca-no-inferioridad",
                            "Diseño metodológico de ensayos controlados aleatorizados y lectura de resultados de superioridad o no inferioridad aplicados a protocolos obstétricos.",
                        ),
                        "puntos": [
                            "El ensayo WOMAN (The Lancet, 2017; más de 20,000 mujeres) demostró que administrar 1 g de ácido tranexámico intravenoso en las primeras tres horas tras el diagnóstico de hemorragia posparto reduce significativamente la mortalidad por sangrado (RR 0.81; aún más marcado si se aplica antes de tres horas) sin incrementar eventos tromboembólicos, consolidándolo como pilar inmediato junto a los uterotónicos.",
                            "El ensayo MAGPIE (The Lancet, 2002; más de 10,000 gestantes) comprobó que el sulfato de magnesio en preeclampsia reduce en 58 % el riesgo de eclampsia (RR 0.42) frente a placebo, con tendencia favorable en mortalidad materna. Su impacto clínico consolidó un esquema de bajo costo y NNT particularmente favorable en enfermedad grave, transformando protocolos globales de prevención convulsiva.",
                            "Previamente, el ensayo CRASH-2 (The Lancet, 2010) en más de 20,000 adultos con trauma hemorrágico grave demostró que el ácido tranexámico temprano antes de tres horas disminuye la mortalidad global y por hemorragia, mientras que aplicado después de tres horas podría aumentar riesgo de sangrado letal. Ese hallazgo fisiopatológico sobre hiperfibrinólisis temprana inspiró directamente el diseño del ensayo obstétrico WOMAN.",
                            "El ensayo ASPRE (NEJM, 2017) evaluó en población de alto riesgo tamizada en primer trimestre la aspirina 150 mg cada noche desde las semanas 11–14 hasta la 36, reduciendo preeclampsia pretérmino en 62 % (OR 0.38). Este dato contrasta con la pauta tradicional de 81 mg diarios recomendada por ACOG/USPSTF por disponibilidad local de presentaciones; conocer ambas evidencias permite elegir y dosificar con criterio crítico.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Ensayos emblemáticos en Obstetricia y su enseñanza clínica",
                    "columnas": ["Ensayo (año)", "Intervención clave", "Resultado central", "Aplicación en sala de labor"],
                    "filas": [
                        ["MAGPIE (2002)", "Sulfato de magnesio en preeclampsia", "Reduce eclampsia ~58 % (RR 0.42)", "Profilaxis anticonvulsiva estándar en preeclampsia severa"],
                        ["CRASH-2 (2010)", "Ácido tranexámico <3 h en trauma", "Reduce muerte por sangrado si <3 h", "Sustento fisiopatológico antifibrinolítico temprano"],
                        ["WOMAN (2017)", "Ácido tranexámico 1 g IV en HPP", "Reduce muerte por sangrado (RR 0.81)", "Asociar precozmente (<3 h) a uterotónicos en Código Mater"],
                        ["ASPRE (2017)", "Aspirina 150 mg nocturna sem 11–36", "Reduce preeclampsia pretérmino 62 %", "Dosis europea frente a 81 mg ACOG/USPSTF en alto riesgo"],
                    ],
                },
                "banderas_rojas": [
                    "Tomar decisiones terapéuticas guiándose por enlaces heredados o guías desactualizadas sin comprobar año y fuentes oficiales vigentes.",
                    "Interpretar un OR como idéntico al RR cuando el desenlace obstétrico tiene prevalencia superior al 10 %.",
                    "Administrar ácido tranexámico de forma tardía (>3 horas del inicio de hemorragia) ignorando la pérdida de beneficio observada en CRASH-2 y WOMAN.",
                    "Aceptar un valor p menor de 0.05 como sinónimo de beneficio clínico sin revisar el intervalo de confianza, la RAR ni el NNT.",
                    "Excluir del análisis a pacientes que abandonaron o cambiaron de grupo en un ensayo sin exigir análisis por intención de tratar.",
                ],
                "perlas": [
                    "Pregunta primero en formato PICO y busca siempre en portales vigentes (PubMed, Cochrane, OMS, ACOG, FIGO), nunca en enlaces heredados rotos.",
                    "Sensibilidad alta descarta cuando sale negativa; especificidad alta confirma cuando sale positiva; el VPP depende de la prevalencia.",
                    "Si la incidencia del evento supera 10 %, el OR sobrestima la fuerza del efecto comparado con el riesgo relativo real (RR).",
                    "El NNT (1 / RAR) traduce significancia estadística a utilidad clínica y disminuye cuanto mayor sea el riesgo basal de la paciente.",
                    "WOMAN consolidó ácido tranexámico 1 g IV temprano (<3 h) en hemorragia posparto, heredando el principio temporal de CRASH-2.",
                    "ASPRE respalda aspirina 150 mg nocturna (sem 11–14 a 36) para prevenir preeclampsia pretérmino, contrastando con la pauta de 81 mg de ACOG/USPSTF.",
                ],
            },
            "guion": {
                "entrada": "El tema cuatro nos equipa con herramientas de medicina basada en evidencia aplicadas directamente a Ginecología y Obstetricia. Pasaremos de la pregunta PICO a la bioestadística esencial, el sistema GRADE y los cuatro ensayos que cambiaron la obstetricia moderna.",
                "puentes": [
                    "Arranquemos construyendo preguntas PICO claras y aprendiendo a navegar PubMed, Cochrane y portales oficiales vigentes.",
                    "Revisemos cómo auditar un ensayo aleatorizado o una guía clínica con AGREE II sin dejarnos engañar por sesgos ocultos.",
                    "Entendamos cómo el sistema GRADE gradúa la certeza y por qué diferencia recomendaciones fuertes de condicionales.",
                    "Aclaremos pruebas diagnósticas, razones de verosimilitud, valor p frente a intervalo de confianza y por qué el OR sobrestima el RR.",
                    "Traduzcamos cualquier resultado a impacto real para nuestra paciente calculando reducción absoluta, NNT y NNH.",
                    "Cerremos con cuatro hitos obligatorios del R1: los ensayos WOMAN, MAGPIE, CRASH-2 y la diferencia entre ASPRE y ACOG.",
                ],
                "cierre": "No memorices recomendaciones aisladas: comprende el diseño, el riesgo basal y la magnitud real del efecto. Así sabrás distinguir una moda académica de una práctica que verdaderamente salva vidas.",
            },
            "tarjetas": [
                card("¿Qué significa cada letra del acrónimo PICO al formular una pregunta clínica?", "P: paciente o población; I: intervención o prueba diagnóstica; C: comparador o estándar; O: desenlace clínicamente relevante (outcome)."),
                card("¿Por qué no conviene depender de enlaces heredados antiguos al consultar guías clínicas mexicanas?", "Porque suelen caducar o corresponder a versiones obsoletas; debe consultarse siempre el portal oficial vigente, PubMed, Cochrane, OMS, ACOG o FIGO."),
                card("¿Cuál es la diferencia fundamental entre analizar un ensayo por intención de tratar y por protocolo?", "Por intención de tratar conserva a cada paciente en su grupo asignado originalmente preservando la aleatorización; por protocolo excluye desviaciones y puede sesgar el efecto."),
                card("¿Qué evalúa el instrumento AGREE II en la medicina basada en evidencia?", "La calidad metodológica, rigor de desarrollo, transparencia editorial, independencia e aplicabilidad de las guías de práctica clínica."),
                card("¿Qué significa un intervalo de confianza del 95 % amplio que cruza el valor nulo (RR = 1) bajo el sistema GRADE?", "Indica imprecisión estadística y clínica, motivo para degradar uno o dos niveles la certeza de la evidencia."),
                card("¿Qué parámetro diagnóstico se prefiere para descartar una enfermedad frente a uno para confirmarla?", "Alta sensibilidad para descartar ante resultado negativo (alto VPN) y alta especificidad para confirmar ante resultado positivo (alto VPP según prevalencia)."),
                card("¿Cuándo el odds ratio (OR) sobrestima de manera importante al riesgo relativo (RR)?", "Cuando el desenlace estudiado es frecuente (incidencia mayor al 10 % en la cohorte), por lo que no deben intercambiarse."),
                card("¿Cómo se calcula el número necesario a tratar (NNT) a partir de la reducción absoluta de riesgo (RAR)?", "NNT = 1 / RAR (en decimales) o 100 / RAR (en porcentaje), redondeando al entero superior para expresar cuántas pacientes tratar para evitar un evento."),
                card("¿Qué demostró el ensayo WOMAN (2017) respecto al ácido tranexámico en hemorragia posparto?", "Que 1 g IV administrado temprano (idealmente <3 h del inicio del sangrado) reduce significativamente la mortalidad por hemorragia (RR 0.81) sin aumentar trombosis."),
                card("¿Qué porcentaje aproximado de reducción de eclampsia demostró el ensayo MAGPIE (2002) con sulfato de magnesio?", "Aproximadamente 58 % de reducción relativa (RR 0.42) frente a placebo en mujeres con preeclampsia."),
                card("¿Qué hallazgo del ensayo CRASH-2 (2010) en trauma se trasladó conceptualmente al manejo de hemorragia obstétrica?", "El beneficio antifibrinolítico depende del tiempo: el ácido tranexámico reduce mortalidad dentro de las primeras tres horas, perdiendo eficacia si se administra tardíamente."),
                card("¿Qué dosis y ventana evaluó el ensayo ASPRE (2017) para prevenir preeclampsia pretérmino frente a la pauta tradicional estadounidense?", "ASPRE usó aspirina 150 mg cada noche de las semanas 11–14 a la 36 (reducción 62 %), frente a 81 mg diarios sugeridos frecuentemente por ACOG/USPSTF."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Deseas investigar si la inducción del parto a las 39 semanas en nulíparas de bajo riesgo reduce la tasa de cesárea comparada con el manejo expectante. ¿Qué componente «O» corresponde en el formato PICO?",
                    [
                        ("Tasa de operación cesárea", True, "Exacto: «O» (outcome) define el desenlace clínico medible que responde tu pregunta."),
                        ("Nulíparas de bajo riesgo a las 39 semanas", False, "Corresponde al componente «P» (paciente o población)."),
                        ("Inducción electiva del parto", False, "Representa la «I» (intervención evaluada)."),
                        ("Manejo expectante hasta semana 41", False, "Constituye la «C» (comparador o control)."),
                    ],
                ),
                preg(
                    2,
                    "Un estudio reporta que un suplemento reduce una complicación obstétrica rara del 2 % al 1 %. ¿Cuáles son la reducción relativa, la reducción absoluta y el NNT exactos?",
                    [
                        ("RRR 1 %, RAR 50 %, NNT 2", False, "Invierte los conceptos relativo y absoluto y da un NNT erróneo."),
                        ("RRR 50 %, RAR 1 %, NNT 100", True, "Correcto: (2−1)/2 = 50 % de reducción relativa; 2 %−1 % = 1 % absoluta; 100/1 = NNT de 100 pacientes."),
                        ("RRR 50 %, RAR 2 %, NNT 50", False, "Calcula mal la RAR al tomar la incidencia control completa en vez de la diferencia."),
                        ("RRR 25 %, RAR 1 %, NNT 10", False, "Tanto la reducción relativa como la división final para el NNT son incorrectas."),
                    ],
                ),
                preg(
                    3,
                    "En una cohorte obstétrica donde 35 % de las pacientes sometidas a inducción presentan el desenlace estudiado, los autores publican un OR de 2.8. ¿Cuál es la interpretación correcta?",
                    [
                        ("El riesgo relativo es idéntico a 2.8 independientemente de la prevalencia", False, "Solo se aproximan cuando la incidencia del evento es rara (<10 %)."),
                        ("El OR solo sirve para estudios de tamizaje neonatal", False, "El OR se usa ampliamente en regresión logística y estudios de casos y controles."),
                        ("Debido a que el evento supera el 10 %, el OR sobrestima la magnitud del riesgo relativo real", True, "Exacto: en desenlaces frecuentes nunca debe leerse un OR como si equivaliera al RR."),
                        ("Un OR mayor de 1 demuestra necesariamente efecto protector", False, "En comparación estándar, OR >1 indica mayor asociación con el desenlace, no protección."),
                    ],
                ),
                preg(
                    4,
                    "¿Cuál de los siguientes hallazgos en un ensayo clínico de obstetricia obligaría a bajar la calidad de la evidencia por «riesgo de sesgo» en GRADE?",
                    [
                        ("Publicación en revista de alto impacto con acceso abierto", False, "El tipo de acceso no es una limitación metodológica de validez interna."),
                        ("Inclusión multicéntrica en tres continentes distintos", False, "Aumenta la validez externa siempre que la metodología sea consistente."),
                        ("Cálculo previo correcto del tamaño muestral y análisis por intención de tratar", False, "Esos son indicadores de buena calidad metodológica."),
                        ("Ausencia de ocultamiento de la asignación y pérdida de 32 % de pacientes al seguimiento", True, "Correcto: ambos comprometen gravemente la aleatorización y elevan el riesgo de sesgo metodológico."),
                    ],
                ),
                preg(
                    5,
                    "Respecto al momento de administración del ácido tranexámico tras hemorragia posparto según los ensayos WOMAN y CRASH-2, ¿cuál enunciado es correcto?",
                    [
                        ("Solo funciona cuando se administra después de las 12 horas posparto", False, "Administrar tardíamente pierde el beneficio protector y puede asociarse a peores resultados."),
                        ("Reemplaza completamente el uso de oxitocina y masaje uterino", False, "El ácido tranexámico es coadyuvante hemostático y nunca sustituye a los uterotónicos ni a la corrección de causa."),
                        ("Su eficacia máxima ocurre dentro de las primeras tres horas desde el inicio del sangrado", True, "Exacto: la hiperfibrinólisis precoz hace decisiva la aplicación temprana (<3 horas) para reducir muerte por sangrado."),
                        ("Está contraindicado si la paciente requiere transfusión sanguínea", False, "Puede y debe administrarse precozmente junto con la reanimación hemostática."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es la diferencia práctica más citada entre la evidencia del ensayo ASPRE y la recomendación clásica de ACOG/USPSTF respecto a aspirina en preeclampsia?",
                    [
                        ("ASPRE evaluó aspirina 150 mg cada noche desde semanas 11–14 a 36; ACOG/USPSTF suelen recomendar 81 mg diarios por presentaciones locales", True, "Exacto: ambos respaldan aspirina profiláctica en alto riesgo, variando la dosis entre 150 mg nocturna (ASPRE/FIGO) y 81 mg (ACOG/USPSTF)."),
                        ("ASPRE recomendó omitir totalmente la aspirina en embarazos de alto riesgo", False, "Al contrario: demostró una reducción de 62 % en preeclampsia pretérmino."),
                        ("ACOG indica iniciar aspirina hasta la semana 34 como tratamiento curativo", False, "La aspirina es preventiva y se inicia idealmente entre semanas 12 y 16."),
                        ("ASPRE únicamente incluyó gestantes con hipertensión crónica tratada con tres fármacos", False, "Incluyó gestantes identificadas con alto riesgo mediante algoritmo combinado en primer trimestre."),
                    ],
                ),
                preg(
                    7,
                    "¿Qué propiedad caracteriza a una prueba de tamizaje con sensibilidad del 98 % y especificidad del 60 %?",
                    [
                        ("Si resulta positiva confirma el diagnóstico definitivo sin necesidad de pruebas adicionales", False, "Con especificidad de 60 % genera bastantes falsos positivos."),
                        ("Mantiene exactamente el mismo valor predictivo positivo en cualquier población", False, "Los valores predictivos cambian drásticamente según la prevalencia local."),
                        ("No sirve para tamizaje porque su especificidad es menor de 95 %", False, "Para tamizaje inicial se prioriza alta sensibilidad para no dejar escapar casos."),
                        ("Si resulta negativa descarta con alta confianza la condición evaluada (bajo número de falsos negativos)", True, "Correcto: una sensibilidad muy elevada permite descartar eficazmente cuando el resultado es negativo."),
                    ],
                ),
                preg(
                    8,
                    "En el ensayo MAGPIE (2002), ¿qué conclusión principal sustentó la adopción global de su intervención?",
                    [
                        ("Los diuréticos de asa evitan convulsiones en preeclampsia leve", False, "Los diuréticos no previenen eclampsia y pueden reducir perfusión placentaria."),
                        ("El sulfato de magnesio reduce a menos de la mitad el riesgo de eclampsia frente a placebo en mujeres con preeclampsia", True, "Exacto: RR 0.42 (~58 % menos eclampsia), con impacto especialmente favorable en preeclampsia con datos de severidad."),
                        ("La aspirina intravenosa sustituye al anticonvulsivo durante una crisis eclámptica", False, "La aspirina es profiláctica en primer/segundo trimestre, nunca tratamiento de eclampsia."),
                        ("Los ensayos aleatorizados pequeños superan siempre a los ensayos multicéntricos grandes", False, "MAGPIE fue precisamente un megaensayo multicéntrico de más de 10,000 mujeres con altísima precisión."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Lectura crítica en pase de visita: aspirina, ácido tranexámico y sesgos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "En el pase matutino se discute una gestante de 12 semanas con preeclampsia grave previa y riesgo alto de recurrencia. Un compañero trae un PDF de un enlace antiguo de 2011 que desaconseja aspirina. ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Formular pregunta PICO, verificar guías oficiales vigentes en PubMed/FIGO/ACOG/OMS y presentar la evidencia actual (ASPRE 150 mg nocturna vs 81 mg ACOG/USPSTF)", "ok": True, "ir": "n2", "fb": "Criterio MBE sólido: descartas enlaces obsoletos y traduces la mejor evidencia actualizada a la dosis profiláctica."},
                            {"t": "Seguir el PDF antiguo sin revisar porque «si está en internet sigue vigente»", "ok": False, "ir": "n1", "fb": "Error crítico: los enlaces heredados antiguos suelen omitir ensayos pivotales posteriores como ASPRE (2017)."},
                            {"t": "Confiar únicamente en un comentario de red social sin fuente verificable", "ok": False, "ir": "n1", "fb": "No constituye evidencia clínica confiable ni auditable."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la sesión bibliográfica muestran un ensayo que comparó dos uterotónicos y obtuvo un RR de 0.80 (IC 95 % 0.45–1.42) en hemorragia posparto. Un ponente afirma que «reduce 20 % la hemorragia y es igual de bueno». ¿Cuál es tu crítica?",
                        "opciones": [
                            {"t": "Aceptar la conclusión porque el RR puntual fue menor de 1", "ok": False, "ir": "n2", "fb": "Ignorar el intervalo de confianza induce interpretaciones peligrosamente erróneas."},
                            {"t": "Señalar imprecisión en GRADE porque el IC 95 % cruza la unidad (0.45–1.42), sin probar superioridad ni no inferioridad preestablecida", "ok": True, "ir": "n3", "fb": "Lectura crítica precisa: el ancho del IC muestra incertidumbre tanto de beneficio como de posible daño."},
                            {"t": "Multiplicar el RR por 100 para obtener automáticamente el NNT", "ok": False, "ir": "n2", "fb": "El NNT se calcula como 1 / RAR (diferencia absoluta), nunca directamente desde el RR."},
                        ],
                    },
                    "n3": {
                        "texto": "Esa misma tarde atiendes una hemorragia posparto a los 25 minutos del nacimiento; además de masaje y uterotónicos, te preguntan si conviene indicar ácido tranexámico. ¿Qué respondes con base en WOMAN y CRASH-2?",
                        "opciones": [
                            {"t": "Esperar hasta cumplir cuatro horas de sangrado para ver si cede primero", "ok": False, "ir": "n3", "fb": "Retrasar más de 3 horas anula el beneficio principal demostrado en WOMAN y CRASH-2."},
                            {"t": "No administrarlo nunca en obstetricia porque solo se estudió en trauma", "ok": False, "ir": "n3", "fb": "Ignora el megaensayo obstétrico WOMAN (2017) con más de 20,000 mujeres."},
                            {"t": "Administrar 1 g IV de forma temprana (dentro de las primeras 3 horas) junto al manejo integral del Código Mater", "ok": True, "ir": "fin", "fb": "Excelente aplicación de la evidencia a la práctica real: reduces mortalidad hemorrágica sin elevar eventos tromboembólicos."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el razonamiento MBE en Ginecología y Obstetricia: pregunta PICO, lectura crítica de intervalos e imprecisión, cálculo de NNT/OR y aplicación precisa de WOMAN, MAGPIE, CRASH-2 y ASPRE.",
                    },
                },
            },
            "guias": [
                {"nombre": "WOMAN Trial — Effect of Early Tranexamic Acid on Mortality in Postpartum Haemorrhage (Lancet)", "anio": 2017, "url": "https://doi.org/10.1016/S0140-6736(17)30638-4"},
                {"nombre": "MAGPIE Trial — Magnesium Sulphate for Prevention of Eclampsia (Lancet)", "anio": 2002, "url": "https://doi.org/10.1016/S0140-6736(02)08778-0"},
                {"nombre": "CRASH-2 Trial — Tranexamic Acid in Trauma Patients with Significant Haemorrhage (Lancet)", "anio": 2010, "url": "https://doi.org/10.1016/S0140-6736(10)60835-5"},
                {"nombre": "ASPRE Trial — Aspirin versus Placebo in High-Risk Preterm Preeclampsia (NEJM)", "anio": 2017, "url": "https://doi.org/10.1056/NEJMoa1704559"},
                {"nombre": "GRADE Working Group — Grading Quality of Evidence and Strength of Recommendations", "anio": 2024, "url": "https://www.gradeworkinggroup.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b7-equipo-labor-bienestar-residente",
            "numero": 5,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Trabajo en equipo en sala de labor y bienestar del residente",
            "subtitulo": "Entregas estructuradas SBAR e I-PASS, TeamSTEPPS y bucle cerrado en Código Mater, simulación de alta fidelidad, cultura justa (ACR/AMFE), seguridad psicológica, prevención del burnout y NOM-001-SSA-2023",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Factores humanos y sostenibilidad del R1: SBAR e I-PASS, bucle cerrado en Código Mater, simulación in situ con debriefing, ACR/AMFE, seguridad psicológica y límites de guardia NOM-001-SSA-2023",
            "preguntaInicial": "A las 07:00 h terminas tu tercera guardia de la semana por cambios informales en el rol y notas agotamiento intenso; recibes además una sala de labor llena con una paciente con preeclampsia severa inestable y otra con sangrado posparto. Un residente superior te ordena administrar un medicamento sin especificar dosis ni confirmar quién vigila signos vitales. ¿Cómo ordenas la entrega, la comunicación de seguridad y la protección de tu bienestar bajo la NOM-001-SSA-2023?",
            "resumen": {
                "intro": "En sala de labor coexisten dos vidas, incertidumbre biológica constante y transiciones frecuentes de turno. La mayoría de los eventos centinela obstétricos no nacen de falta de conocimiento individual, sino de fallas de comunicación, ambigüedad de roles y fatiga extrema. Este cierre de R1 reúne las herramientas de trabajo en equipo de alto desempeño y los derechos y estrategias de autocuidado que te permitirán ejercer con seguridad clínica y salud mental sostenible durante toda la residencia.",
                "secciones": [
                    {
                        "titulo": "Entregas de guardia seguras: SBAR e I-PASS en obstetricia",
                        "rotulos": [
                            "Riesgo en transiciones de turno",
                            "SBAR para escalamiento urgente",
                            "Estructura completa de I-PASS",
                            "Síntesis verbal de quien recibe",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b7-svg-equipo-bienestar",
                            "Arquitectura de equipos obstétricos de alto desempeño y bienestar del residente: SBAR/I-PASS, bucle cerrado, simulación, cultura justa y NOM-001-SSA-2023.",
                        ),
                        "puntos": [
                            "Las entregas de guardia constituyen el punto de mayor vulnerabilidad comunicativa en un hospital: cada cambio de turno fragmenta la memoria clínica y puede omitir pendientes críticos como un sulfato de magnesio próximo a toxicidad, una reserva de sangre incompleta o una cardiotocografía categoría II en evolución. Estandarizar el traspaso con herramientas validadas reduce errores médicos prevenibles en lugar de depender de improvisación verbal.",
                            "La técnica SBAR resulta ideal para comunicaciones breves y escalamiento urgente hacia un adscrito o anestesiología: Situación (quién soy y qué ocurre ahora), Antecedentes (semanas, patología, alergias y evolución), Evaluación (impresión clínica y gravedad actual) y Recomendación (qué pido concretamente y en qué plazo). En 30 segundos transforma un aviso confuso en una decisión ejecutiva clara.",
                            "Para el cambio de turno formal en sala de labor o piso destaca el protocolo I-PASS, respaldado por el estudio multicéntrico de Starmer (NEJM, 2014) con reducción significativa de eventos adversos prevenibles: Gravedad de la enfermedad (Illness severity: estable, vigilada o inestable), Resumen del paciente (Patient summary), Lista de acciones (Action list), Conciencia situacional y contingencias («si ocurre X, hacer Y») y Síntesis por el receptor.",
                            "El último paso —la síntesis verbal en bucle cerrado donde el equipo entrante resume lo crítico y confirma dudas— suele omitirse por prisa y es precisamente donde se atrapan malentendidos de dosis, lateralidad quirúrgica o estudios pendientes. Realizar la entrega en un sitio libre de interrupciones, apoyado en lista escrita o tablero actualizado, eleva drásticamente la continuidad asistencial.",
                        ],
                    },
                    {
                        "titulo": "TeamSTEPPS, Código Mater y comunicación en bucle cerrado",
                        "rotulos": [
                            "Roles definidos en Código Mater",
                            "Comunicación en bucle cerrado",
                            "Sesión breve situacional (huddle)",
                            "Lista de verificación y time-out",
                        ],
                        "puntos": [
                            "Durante una emergencia obstétrica activada mediante Código Mater (hemorragia grave, eclampsia, choque séptico o paro materno), el liderazgo explícito evita el caos de órdenes simultáneas. El equipo debe distribuir funciones visibles desde el primer minuto: un líder que coordina y no pierde la visión global, vía aérea y monitoreo hemodinámico, accesos venosos y medicamentos, control focal del sangrado y registro cronológico exacto.",
                            "TeamSTEPPS promueve la comunicación en bucle cerrado en tres pasos obligatorios: primero el líder emite una orden clara mirando y nombrando a la persona responsable («enfermera Laura, administre 1 g de ácido tranexámico IV en 10 minutos»); segundo la persona repite y confirma la orden en voz alta; tercero reporta de vuelta al concluir («ácido tranexámico administrado»). Así desaparece el peligroso «alguien debería ponerle algo».",
                            "Las sesiones breves situacionales o huddles (de uno a tres minutos) realizadas al iniciar la guardia o ante un cambio súbito en labor permiten recalibrar prioridades, identificar a las pacientes de mayor riesgo (placenta previa, preeclampsia grave, cesárea previa en prueba de trabajo de parto) y anticipar insumos críticos como balón intrauterino, paquetes globulares o disponibilidad inmediata de quirófano.",
                            "El time-out obstétrico previo a cesárea, aplicación de fórceps o procedimiento en quirófano confirma identidad, indicación, edad gestacional, alergias, profilaxis antibiótica, conteo inicial de gasas, disponibilidad de sangre y presencia de pediatría o reanimación neonatal. Estas pausas de seguridad breves protegen tanto a la madre como al recién nacido frente a errores de omisión bajo presión.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una atonía uterina escuchas que alguien dice al aire «hay que pasar oxitocina y pedir sangre» sin señalar quién hace qué. Convierte esa frase en una instrucción de comunicación en bucle cerrado siguiendo TeamSTEPPS.",
                            "respuesta": "«Doctor Pérez, por favor active banco de sangre solicitando dos concentrados eritrocitarios O negativo y confírmeme cuando lo haga; enfermera Ana, prepare e inicie infusión IV de 20 UI de oxitocina en 500 mL de solución y repórteme en cuanto esté pasando.»",
                        },
                    },
                    {
                        "titulo": "Seguridad psicológica y sistemas de aprendizaje (ACR y AMFE)",
                        "rotulos": [
                            "Voz sin temor y regla de dos retos",
                            "Escala CUS de escalamiento respetuoso",
                            "Modelo de Reason, ACR y AMFE",
                            "Cultura justa frente a cultura punitiva",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Herramientas de seguridad del paciente en obstetricia: análisis causa raíz (ACR) tras eventos adversos, análisis modal de fallos y efectos (AMFE) preventivo y cultura de sistemas.",
                        ),
                        "puntos": [
                            "La seguridad psicológica significa que cualquier integrante —residente R1, enfermería o estudiante— puede señalar un riesgo, admitir desconocimiento o pedir ayuda sin temor a burla, humillación o represalia. En obstetricia, donde la jerarquía rígida ha silenciado alertas oportunas sobre sangrado o frecuencias fetales críticas, cultivar confianza interprofesional salva vidas literalmente.",
                            "Cuando detectas una decisión potencialmente riesgosa de un colega o superior, utiliza lenguaje asertivo y no confrontativo como la regla de los dos retos y la escala CUS: «Estoy preocupado (Concerned) porque el registro lleva 10 minutos con bradicardia», «Me siento incómodo (Uncomfortable) al iniciar oxitocina ahora», «Esto es un asunto de seguridad (Safety issue) que debemos detener y reevaluar juntos».",
                            "Bajo el modelo del queso suizo de Reason, los accidentes graves surgen cuando se alinean múltiples fallas latentes del sistema. El Análisis Causa Raíz (ACR) investiga retrospectivamente un evento centinela buscando causas estructurales (falta de etiquetado, sobrecarga, falta de insumos), mientras que el Análisis Modal de Fallos y Efectos (AMFE) evalúa prospectivamente un proceso para corregir debilidades antes de que dañen a una paciente.",
                            "La cultura justa distingue claramente entre el error humano honesto (que requiere consuelo, apoyo y rediseño del sistema), la conducta de riesgo que toma atajos normalizados (que exige retroalimentación y entrenamiento) y la conducta temeraria deliberada (que sí amerita sanción proporcional). Reemplazar la caza de culpables por aprendizaje sistémico reduce la ocultación de incidentes y mejora la seguridad real.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un error de etiquetado casi provoca la transfusión de una bolsa equivocada en puerperio, pero enfermería lo detectó a tiempo (cuasi-evento). ¿Qué herramienta prospectiva o retrospectiva conviene aplicar sin castigar al personal?",
                            "respuesta": "Notificarlo como cuasi-evento en cultura justa y realizar un análisis de fallas (ACR focalizado o AMFE del circuito de banco de sangre y doble verificación) para corregir la barrera fallida antes de que ocurra un evento centinela real.",
                        },
                    },
                    {
                        "titulo": "Simulación clínica de alta fidelidad y debriefing no punitivo",
                        "rotulos": [
                            "Práctica deliberada de crisis raras",
                            "Simulacros in situ en sala de labor",
                            "Estructura de debriefing reflexivo",
                            "Entrenamiento de liderazgo y roles",
                        ],
                        "puntos": [
                            "Las emergencias obstétricas catastróficas —eclampsia, hemorragia masiva, distocia de hombros, prolapso de cordón, inversión uterina o paro materno— ocurren de manera relativamente infrecuente pero exigen coordinación impecable en segundos. La simulación clínica de alta fidelidad permite entrenar algoritmos críticos y memoria muscular repetidamente en un entorno seguro y supervisado, sin exponer jamás a una paciente real ni a su bebé a la curva de aprendizaje inicial.",
                            "Los simulacros in situ realizados directamente dentro de la sala de labor real con el propio equipo de guardia añaden un valor insustituible: revelan obstáculos latentes del entorno cotidiano, como carros de paro desordenados, falta de sonda de Bakri o de sulfato de magnesio en la caja roja, timbres inoperantes o tiempos reales excesivos de traslado desde urgencias obstétricas hasta el quirófano.",
                            "El aprendizaje profundo no ocurre tanto durante el escenario sino en el debriefing posterior, conducido bajo la premisa básica de que todos son inteligentes, capaces y desean mejorar. Un buen debriefing atraviesa tres fases: descarga emocional inicial (reacciones), análisis reflexivo objetivo (qué funcionó bien y qué falló en comunicación, roles o tiempos) y síntesis de acciones concretas aplicables en el próximo turno clínico.",
                            "En el nivel R1, participar activamente en simulaciones fortalece también competencias no técnicas esenciales: manejo del tono de voz bajo adrenalina, asignación temprana de cronometraje, solicitud oportuna de ayuda superior, liderazgo situacional progresivo y tolerancia a la retroalimentación constructiva. Cada simulacro concluido disminuye ansiedad anticipatoria en las guardias nocturnas reales y consolida confianza mutua entre obstetricia, enfermería y anestesiología.",
                        ],
                    },
                    {
                        "titulo": "Burnout, fatiga, salud mental y autocuidado del residente",
                        "rotulos": [
                            "Tríada clínica del burnout",
                            "Impacto de la privación de sueño",
                            "Señales de alarma emocional y riesgo",
                            "Redes de apoyo y límites sanos",
                        ],
                        "puntos": [
                            "El síndrome de desgaste profesional (burnout), descrito por Maslach, integra tres dimensiones: agotamiento emocional profundo, despersonalización (trato frío, cínico o distante hacia las pacientes) y sensación de baja realización personal. No refleja debilidad del residente, sino un desajuste prolongado entre demandas clínicas intensas, escasez de recursos, sobrecarga burocrática y falta sostenida de descanso o reconocimiento educativo.",
                            "La privación aguda y crónica de sueño deteriora funciones ejecutivas de forma comparable a la intoxicación etílica: enlentece reflejos quirúrgicos, aumenta errores de cálculo farmacológico, incrementa accidentes de tránsito posguardia y merma la empatía necesaria para evitar trato brusco en labor. Reconocer la propia fatiga y pedir relevo o descanso seguro es un acto de responsabilidad ética con las pacientes y contigo mismo.",
                            "Es vital vigilar tempranamente signos de alarma en ti y en tus compañeros: insomnio persistente, irritabilidad explosiva, anhedonia, consumo problemático de sustancias, aislamiento social, errores clínicos recurrentes, llanto frecuente o ideación de muerte o desesperanza. Ante cualquiera de estos indicadores se debe buscar valoración confidencial en salud mental sin estigma ni temor a represalias o repercusiones académicas.",
                            "El autocuidado realista durante el R1 combina pilares básicos sostenibles: hidratación y alimentación regular aun en turnos densos, higiene del sueño posguardia, actividad física breve, mentoría con adscritos respetuosos, convivencia con seres queridos fuera del hospital y pausas de descompresión tras pérdidas perinatales o eventos traumáticos (apoyo entre pares o «segundas víctimas»).",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras una guardia de 24 horas en fin de semana en la que ocurrió una muerte fetal inesperada, un compañero R1 se aísla, se culpa en voz alta y dice que no quiere volver a entrar a labor. ¿Qué respuesta de apoyo entre pares corresponde?",
                            "respuesta": "Aplicar contención empática no punitiva (reconocimiento de «segunda víctima»), escuchar sin minimizar su dolor, sugerir un espacio breve de debriefing con un adscrito de confianza, evitar que conduzca exhausto y acompañar la vinculación confidencial con apoyo en salud mental.",
                        },
                    },
                    {
                        "titulo": "NOM-001-SSA-2023 y dignidad en las residencias médicas",
                        "rotulos": [
                            "Frecuencia e intervalo de guardias",
                            "Tope anual de 80 horas semanales",
                            "Respeto académico y cero maltrato",
                            "Calidad asistencial vinculada al bienestar",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Convergencia entre calidad y valor en salud, bioética institucional, respeto al médico en formación y protección sostenible del paciente y del equipo.",
                        ),
                        "puntos": [
                            "En México, la NOM-001-SSA-2023 (publicada en el DOF el 19 de marzo de 2024) regula la organización y funcionamiento de las residencias médicas. Su apartado sobre guardias fija límites obligatorios de seguridad: máximo dos guardias por semana, con un intervalo mínimo de al menos tres días entre una guardia y la siguiente, protegiendo recuperación fisiológica, atención segura y aprendizaje clínico efectivo.",
                            "La norma establece además que el promedio anual de horas de servicio semanales no podrá exceder las 80 horas (incluyendo jornada ordinaria y guardias). En fines de semana y días festivos las guardias tienen duración de 24 horas conforme a los reglamentos internos. Conocer estos parámetros permite dialogar con argumentos normativos objetivos ante roles inequitativos, castigos improcedentes o sobrecargas sostenidas.",
                            "La residencia médica es un proceso educativo formal y no una licencia para humillación, acoso laboral, violencia de género ni castigos arbitrarios. Las instituciones receptoras deben garantizar enseñanza supervisada progresiva, alimentación adecuada durante la guardia, áreas dignas de descanso, canales confidenciales de denuncia ante maltrato y protección integral a la salud mental de cada médico residente.",
                            "Cuidar al residente y cuidar a la paciente no son objetivos opuestos: un equipo descansado, respetado y psicológicamente seguro comete menos errores, escucha con mayor calidez y ofrece una obstetricia verdaderamente humana. Como R1, aprende a pedir ayuda temprano, respeta a tus compañeros más jóvenes conforme avances y contribuye a dejar un servicio más sano, justo y formativo del que encontraste.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas de equipo y límites normativos en sala de labor",
                    "columnas": ["Herramienta / Norma", "Cuándo utilizarla", "Componentes o límite esencial"],
                    "filas": [
                        ["SBAR", "Alertas agudas y escalamiento urgente", "Situación, Antecedentes, Evaluación, Recomendación"],
                        ["I-PASS", "Entrega formal de guardia", "Gravedad, Resumen, Acciones, Contingencias, Síntesis receptora"],
                        ["TeamSTEPPS / CUS", "Crisis y seguridad psicológica", "Bucle cerrado dirigido + «Preocupado / Incómodo / Seguridad»"],
                        ["ACR / AMFE", "Seguridad de sistemas (cultura justa)", "ACR retrospectivo tras evento; AMFE prospectivo preventivo"],
                        ["NOM-001-SSA-2023", "Organización de residencias médicas", "Máx. 2 guardias/sem, >=3 días intervalo, <=80 h/sem promedio anual"],
                    ],
                },
                "banderas_rojas": [
                    "Emitir órdenes verbales «al aire» sin nombrar responsable ni confirmar ejecución en bucle cerrado durante Código Mater.",
                    "Realizar entregas de guardia improvisadas, sin resumen de contingencias ni síntesis verbal de quien recibe el turno.",
                    "Imponer castigos, burlas o represalias a quien señala un riesgo clínico o pide ayuda en una situación de incertidumbre.",
                    "Normalizar semanas de más de 80 horas sostenidas o guardias consecutivas violando los límites de la NOM-001-SSA-2023.",
                    "Minimizar signos de agotamiento grave, depresión o ideación suicida en uno mismo o en un compañero de residencia.",
                ],
                "perlas": [
                    "SBAR acelera decisiones en urgencias; I-PASS estructura entregas de guardia reduciendo errores médicos prevenibles.",
                    "En Código Mater una orden solo existe cuando lleva nombre, se confirma en voz alta y se reporta al ejecutarse (bucle cerrado).",
                    "La escala CUS permite frenar un riesgo con respeto incluso frente a un superior jerárquico.",
                    "Los simulacros in situ con debriefing no punitivo descubren fallas del sistema antes de que dañen a una paciente real.",
                    "El burnout reúne agotamiento emocional, despersonalización y baja realización; no es debilidad sino sobrecarga crónica manejable.",
                    "La NOM-001-SSA-2023 fija máximo 2 guardias/semana, intervalo mínimo de 3 días y tope promedio anual de 80 horas semanales.",
                ],
            },
            "guion": {
                "entrada": "Cerramos Ginecología y Obstetricia R1 con un tema tan vital como cualquier técnica quirúrgica: el trabajo en equipo en sala de labor y el bienestar del residente. Veremos herramientas de comunicación, simulación, cultura justa y tus derechos bajo la NOM-001-SSA-2023.",
                "puentes": [
                    "Comencemos blindando el momento más frágil de la guardia: entregas estructuradas con SBAR para alertas e I-PASS para cambio de turno.",
                    "Entremos en acción con TeamSTEPPS y comunicación en bucle cerrado para liderar y coordinar un Código Mater sin caos.",
                    "Revisemos la seguridad psicológica, la escala CUS y cómo el análisis causa raíz y AMFE corrigen sistemas en cultura justa.",
                    "Veamos el enorme poder de la simulación clínica de alta fidelidad in situ y del debriefing no punitivo ante emergencias raras.",
                    "Hablemos con honestidad sobre fatiga, burnout, segundas víctimas y cómo detectar a tiempo señales de alerta emocional.",
                    "Cerremos con los límites concretos de la NOM-001-SSA-2023 que protegen tu descanso, tu dignidad educativa y la seguridad de cada paciente.",
                ],
                "cierre": "Sobrevivir al R1 no significa callar el cansancio ni trabajar aislado: comunícate en bucle cerrado, alza la voz ante el riesgo, apoya a tu equipo y protege tu salud con la misma disciplina con la que estudias medicina.",
            },
            "tarjetas": [
                card("¿Qué significan las siglas SBAR utilizadas en escalamiento clínico urgente?", "Situación, Antecedentes (Background), Evaluación (Assessment) y Recomendación; sintetiza una alerta aguda en segundos para obtener decisión inmediata."),
                card("¿Qué elementos componen el protocolo I-PASS para entrega de guardia y qué evidenció el estudio Starmer (NEJM, 2014)?", "Gravedad (Illness severity), Resumen del paciente, Lista de acciones, Conciencia situacional/contingencias y Síntesis del receptor; redujo eventos adversos prevenibles."),
                card("¿Cuáles son los tres pasos de la comunicación en bucle cerrado durante un Código Mater?", "1) Orden clara dirigida por nombre; 2) repetición y confirmación verbal en voz alta; 3) reporte explícito una vez ejecutada la orden."),
                card("¿Qué significa cada letra de la herramienta CUS para seguridad psicológica en obstetricia?", "C: Concerned (estoy preocupado); U: Uncomfortable (me siento incómodo); S: Safety issue (esto es un riesgo de seguridad que exige detener y reevaluar)."),
                card("¿Qué diferencia existe entre Análisis Causa Raíz (ACR) y Análisis Modal de Fallos y Efectos (AMFE)?", "El ACR investiga retrospectivamente un evento adverso ya ocurrido buscando causas sistémicas; el AMFE evalúa prospectivamente un proceso para prevenir fallas antes del daño."),
                card("¿Qué distingue a la cultura justa de una cultura punitiva en la seguridad hospitalaria?", "La cultura justa diferencia el error humano honesto (apoyo y mejora sistémica), la conducta de riesgo (entrenamiento) y la imprudencia temeraria deliberada (sanción)."),
                card("¿Qué ventaja adicional ofrecen los simulacros obstétricos in situ frente a los realizados en aula externa?", "Entrenan al equipo real dentro del espacio habitual, detectando fallas latentes como insumos faltantes, carros desordenados o rutas lentas hacia quirófano."),
                card("¿Qué tres fases estructuran un debriefing reflexivo tras una simulación o emergencia real?", "Reacciones (descarga emocional breve), análisis objetivo (qué funcionó y qué ajustar en comunicación/roles) y síntesis de acciones concretas para el futuro."),
                card("¿Cuáles son las tres dimensiones del síndrome de burnout descritas por Maslach?", "Agotamiento emocional profundo, despersonalización (trato frío o distante) y sensación de baja realización personal."),
                card("¿Quién es una «segunda víctima» tras un evento adverso obstétrico grave o muerte perinatal?", "El profesional de salud que sufre impacto emocional, culpa o trauma agudo tras el evento y requiere contención psicológica y apoyo entre pares."),
                card("¿Cuántas guardias máximas por semana y qué intervalo mínimo establece la NOM-001-SSA-2023 en residencias médicas?", "Máximo dos guardias por semana, con un intervalo de por lo menos tres días entre cada guardia."),
                card("¿Cuál es el límite promedio anual de horas semanales de servicio que estipula la NOM-001-SSA-2023?", "No podrá exceder las 80 horas semanales en promedio anual, sumando jornada ordinaria y guardias."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Necesitas avisar de urgencia al adscrito sobre una puérpera con sangrado activo y taquicardia de 126 lpm. ¿Qué mensaje aplica correctamente la estructura SBAR?",
                    [
                        ("«Doctora, habla el R1; la cama 4 acaba de tener 900 mL de sangrado posparto y FC 126/TA 88/54 (S); tuvo parto hace 20 min con oxitocina, sin alergias (B); sospecho atonía con choque hipovolémico (A); solicito que baje de inmediato y activar Código Mater (R)»", True, "Exacto: entrega contexto, gravedad y petición específica de forma estructurada en segundos."),
                        ("«Doctora, si tiene un momento libre en una hora podría revisar una cama que se ve un poco pálida»", False, "Omite signos vitales, diagnóstico presuntivo y urgencia real, retrasando atención vital."),
                        ("«Se nos complicó el parto de la señora María; venga rápido pero no me pregunte datos ahorita»", False, "Sin antecedentes ni evaluación clínica el adscrito llega sin contexto para priorizar insumos."),
                        ("«Dejaré un mensaje en el chat informal del grupo por si alguien del turno lo lee después»", False, "Nunca se escala una emergencia obstétrica vital mediante mensajes asincrónicos."),
                    ],
                ),
                preg(
                    2,
                    "Durante una entrega de guardia con protocolo I-PASS, ¿qué paso cierra el ciclo y atrapa malentendidos críticos antes de retirarse el equipo saliente?",
                    [
                        ("Leer en silencio la hoja mientras todos caminan hacia el elevador", False, "Elimina la interacción activa y facilita omisiones por distracción."),
                        ("La síntesis verbal realizada por el médico entrante resumiendo prioridades y contingencias", True, "Correcto: confirmar con propias palabras qué pacientes están graves y qué acciones siguen evita errores de omisión."),
                        ("Escribir únicamente «sin cambios» al lado del nombre de las pacientes graves", False, "No aporta conciencia situacional ni plan de contingencia ante deterioro."),
                        ("Omitir información de pendientes menores para acortar la entrega a dos minutos", False, "Los pendientes no comunicados son causa clásica de eventos adversos entre turnos."),
                    ],
                ),
                preg(
                    3,
                    "En una hemorragia posparto activada en Código Mater, ¿cuál ejemplo corresponde a una comunicación en bucle cerrado eficaz?",
                    [
                        ("Gritar al centro de la sala «pónganle más líquidos y algún antibiótico»", False, "Carece de destinatario, dosis y confirmación verbal."),
                        ("Hacer el medicamento en silencio sin avisar al líder ni registrarlo", False, "Riesgo grave de duplicar dosis o perder cronometraje exacto."),
                        ("Nombrar «Carlos, administra 1 g de ácido tranexámico IV en 10 min»; Carlos repite la orden en voz alta y avisa al terminar la administración", True, "Exacto: emisor dirige por nombre, receptor confirma y reporta conclusión, cerrando el bucle."),
                        ("Esperar a que termine la emergencia para escribir quién debía poner los fármacos", False, "La ambigüedad durante la crisis provoca demoras potencialmente mortales."),
                    ],
                ),
                preg(
                    4,
                    "Observas que un superior se dispone a administrar un medicamento con dosis incorrecta antes de una cesárea. Empleas seguridad psicológica con la escala CUS. ¿Cuál secuencia es correcta?",
                    [
                        ("Callar por respeto jerárquico y anotarlo días después si hubo daño", False, "Silenciar un riesgo agudo antepone la jerarquía a la seguridad de la paciente."),
                        ("Gritar delante de la paciente que no sabe dosificar y abandonar la sala", False, "Genera conflicto destructivo y pánico en la paciente sin resolver la tarea clínica."),
                        ("Bloquear físicamente la puerta del quirófano sin explicar el motivo", False, "Conducta abrupta e ineficaz; la escala CUS utiliza asertividad estructurada."),
                        ("«Estoy preocupado por esta dosis», «me siento incómodo procediendo así», «esto es un asunto de seguridad, verifiquemos juntos antes de aplicar»", True, "Correcto: escala gradual, respetuosa y firme enfocada en proteger a la paciente."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál enunciado diferencia con precisión el Análisis Causa Raíz (ACR) del Análisis Modal de Fallos y Efectos (AMFE)?",
                    [
                        ("El ACR sirve para castigar penalmente al residente y el AMFE para evaluar finanzas hospitalarias", False, "Ambos pertenecen a la mejora de calidad y cultura justa no punitiva."),
                        ("Solo el AMFE se permite en México y el ACR está prohibido en hospitales obstétricos", False, "Ambos son herramientas recomendadas en acreditación y seguridad del paciente."),
                        ("El ACR es retrospectivo tras un evento adverso y el AMFE es prospectivo para prevenir fallas antes de que ocurran", True, "Exacto: ambos buscan debilidades del sistema, pero ACR mira hacia atrás y AMFE anticipa riesgos futuros."),
                        ("Ninguno revisa procesos de equipo; ambos evalúan únicamente fallas de máquinas", False, "Incluyen factores humanos, comunicación, entorno, insumos y procesos asistenciales."),
                    ],
                ),
                preg(
                    6,
                    "Conforme a la NOM-001-SSA-2023 sobre organización de residencias médicas en México, ¿qué límite de guardias y horas es obligatorio?",
                    [
                        ("Máximo cuatro guardias por semana sin límite de horas anuales", False, "Excede gravemente los límites normativos y dispara fatiga y error médico."),
                        ("Máximo dos guardias por semana, intervalo mínimo de tres días entre ellas y promedio anual no mayor a 80 horas semanales", True, "Correcto: corresponde exactamente a los parámetros vigentes publicados en el DOF en marzo de 2024."),
                        ("Guardias cada tercer día durante todo el R1 como requisito académico obligatorio", False, "Incumple el intervalo mínimo de tres días y las 80 horas promedio."),
                        ("Un máximo de 48 horas mensuales totales sin guardias de fin de semana", False, "No corresponde a lo establecido para residencias médicas en la norma vigente."),
                    ],
                ),
                preg(
                    7,
                    "Un residente R1 se siente exhausto, comienza a referirse a las pacientes como «la cama 6 molesta», siente que no sirve para la especialidad y sufre insomnio desde hace dos meses. ¿Qué síndrome sospechas y qué acción procede?",
                    [
                        ("Falta de vocación que se resuelve aumentando horas extra hasta acostumbrarse", False, "Aumentar la carga profundiza el agotamiento y el riesgo de daño personal y clínico."),
                        ("Trastorno benigno pasajero que no requiere intervención ni apoyo", False, "El burnout y los síntomas depresivos prolongados requieren atención activa y confidencial."),
                        ("Solo deshidratación leve posguardia", False, "Desatiende las tres dimensiones emocionales y cognitivas presentes."),
                        ("Síndrome de burnout (agotamiento emocional, despersonalización y baja realización); requiere apoyo confidencial en salud mental, descanso y revisión de carga", True, "Exacto: reconocerlo temprano protege la salud mental del médico y la seguridad humana de las pacientes."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es el propósito principal de un debriefing estructurado al concluir una simulación de distocia de hombros?",
                    [
                        ("Ofrecer un espacio seguro para descarga emocional, analizar objetivamente comunicación y tiempos, y acordar mejoras aplicables al turno real", True, "Correcto: convierte la práctica simulada en aprendizaje duradero de equipo y cultura de seguridad."),
                        ("Clasificar públicamente al residente más lento para aplicarle guardias de castigo", False, "Destruye la seguridad psicológica y el aprendizaje del equipo."),
                        ("Repetir exactamente las mismas palabras del libro sin discutir qué falló en la sala", False, "Omite la reflexión crítica sobre factores humanos y coordinación real."),
                        ("Sustituir totalmente la lectura teórica y la supervisión clínica con pacientes", False, "La simulación complementa, pero nunca reemplaza, el estudio y la tutoría supervisada."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Cambio de guardia caótico, Código Mater y protección del equipo R1",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 07:00 h te dispones a recibir la sala de labor con seis pacientes y dos casos graves. El residente saliente quiere irse rápido diciendo solo «todo tranquilo, revisa expedientes luego». ¿Qué haces?",
                        "opciones": [
                            {"t": "Solicitar entrega formal de cinco minutos en formato I-PASS (gravedad, resumen, acciones pendientes, contingencias y síntesis verbal tuya)", "ok": True, "ir": "n2", "fb": "Actitud profesional de seguridad: previene omisiones críticas en las pacientes inestables."},
                            {"t": "Aceptar sin preguntas para caer bien al compañero y evitar retrasarlo", "ok": False, "ir": "n1", "fb": "El riesgo de eventos adversos se dispara cuando se omiten entregas estructuradas."},
                            {"t": "Pedirle que solo te mande una foto de su libreta por WhatsApp sin conversar", "ok": False, "ir": "n1", "fb": "Insuficiente y además vulnera confidencialidad de datos sensibles bajo NOM-004."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la entrega identificas una puérpera inestable con atonía uterina recurrente y activas Código Mater. En medio de la presión, un residente de mayor jerarquía indica al aire «pónganle metilergonovina» a pesar de que la paciente tiene preeclampsia severa con TA de 162/106 mmHg. ¿Qué haces?",
                        "opciones": [
                            {"t": "Quedarte callado para no incomodar al superior y preparar el fármaco", "ok": False, "ir": "n2", "fb": "Metilergonovina está contraindicada en hipertensión por riesgo de crisis hipertensiva y evento vascular cerebral."},
                            {"t": "Usar escala CUS con respeto: «Estoy preocupado e incómodo porque tiene 162/106 mmHg; es un asunto de seguridad, propongo evitar metilergonovina y usar alternativa segura» y cerrar el bucle de la indicación correcta", "ok": True, "ir": "n3", "fb": "Intervención brillante: seguridad psicológica, asertividad clínica y prevención de daño grave en tiempo real."},
                            {"t": "Salir molesto de la sala y dejar que el equipo resuelva solo", "ok": False, "ir": "n2", "fb": "Abandonar el equipo en una emergencia agrava el riesgo vital de la paciente."},
                        ],
                    },
                    "n3": {
                        "texto": "La emergencia se resuelve exitosamente. Más tarde, revisas el rol del mes siguiente y descubres que te asignaron cuatro guardias en una sola semana con apenas un día de descanso entre ellas, y un compañero confiesa sentirse «vacío y al límite». ¿Cuál es tu paso?",
                        "opciones": [
                            {"t": "Guardar silencio y normalizar el exceso porque «así se formaron todos antes»", "ok": False, "ir": "n3", "fb": "Perpetúa fatiga peligrosa, burnout y violaciones a la norma vigente."},
                            {"t": "Reprocharle a tu compañero que aguante sin pedir ayuda para no verse débil", "ok": False, "ir": "n3", "fb": "Refuerza estigma y agrava el riesgo en salud mental."},
                            {"t": "Plantear respetuosamente la revisión del rol conforme a la NOM-001-SSA-2023 (máx. 2 guardias/sem, >=3 días de intervalo, <=80 h promedio) y acompañar a tu compañero a buscar apoyo confidencial", "ok": True, "ir": "fin", "fb": "Cierre ejemplar de R1: defiendes seguridad del paciente, dignidad educativa y solidaridad genuina con tu equipo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Concluiste todo el currículo de Ginecología y Obstetricia R1 con visión integral: entregas I-PASS/SBAR, comunicación en bucle cerrado, cultura justa, seguridad psicológica y bienestar normativo bajo NOM-001-SSA-2023.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — NOM-001-SSA-2023, Educación en salud: residencias médicas", "anio": 2024, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5720678&fecha=19/03/2024"},
                {"nombre": "Starmer et al. — Changes in Medical Errors after Implementation of I-PASS Handoff Program (NEJM)", "anio": 2014, "url": "https://doi.org/10.1056/NEJMsa1405556"},
                {"nombre": "AHRQ — TeamSTEPPS 3.0 Pocket Guide & Teamwork Tools", "anio": 2023, "url": "https://www.ahrq.gov/teamstepps-program/index.html"},
                {"nombre": "WHO — Global Patient Safety Action Plan 2021–2030", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240032705"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(7, build_lessons(), anio="R1")
