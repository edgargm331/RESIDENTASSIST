"""Generador de Cirugía General R1 Bloque 7: Comunicación, Bioética y Fundamentos Académicos del R1.
Produce apps/study/galeria/cx-r1-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,860–2,080 palabras/tema).
Nota: por cuota temporal de Nano Banana, los temas reutilizan 4 láminas NB3 PNG
existentes y verificadas en apps/study/galeria/ combinadas con los 5 SVGs propios.
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r1-b7-svg-nom004-cx",
        "Expediente clínico quirúrgico conforme a NOM-004-SSA3-2012",
        "Secuencia documental trazable · Preoperatoria · Posoperatoria · Evolución · Egreso",
        [
            (
                "Preoperatoria",
                "Indicación, diagnóstico, plan y riesgo quirúrgico",
                "Incluye fecha, diagnóstico preoperatorio, procedimiento planeado, riesgo ASA/Caprini, cuidados y pronóstico antes del traslado.",
            ),
            (
                "Posoperatoria",
                "Hallazgos, técnica, incidentes, conteo y sangrado",
                "Redactar al término inmediato: cirujano, ayudantes, anestesia, diagnóstico posoperatorio, piezas a patología, drenajes y estado.",
            ),
            (
                "Evolución diaria",
                "SOAP clínico objetivo con balance y dispositivos",
                "Signos vitales, herida, gasto de drenajes, tolerancia oral, tromboprofilaxis, antibióticos y plan terapéutico firmado con cédula.",
            ),
            (
                "Resumen de egreso",
                "Integración clínica, signos de alarma y seguimiento",
                "Diagnóstico final, cirugía realizada, evolución, fármacos conciliados, cuidados de herida, incapacidad y fecha exacta de cita.",
            ),
        ],
        nota="NOM-004-SSA3-2012: conservación mínima 5 años; sin tachaduras, abreviaturas ambiguas ni datos ajenos. Lo no escrito no existe legalmente.",
    )
    write_clinical_svg(
        "cx-r1-b7-svg-consentimiento",
        "Consentimiento informado quirúrgico y protocolo SPIKES",
        "Decisión autónoma compartida · Riesgos materiales · Alternativas · Noticias difíciles",
        [
            (
                "Validez ética",
                "Capacidad, información suficiente y voluntariedad",
                "El diálogo precede siempre a la firma: explicar objetivo, beneficios, riesgos frecuentes y graves, alternativas y qué ocurre sin operar.",
            ),
            (
                "Excepciones",
                "Urgencia vital y autorización de procedimientos anexos",
                "Ante riesgo inmediato de muerte o pérdida orgánica sin representante, dos médicos documentan la urgencia y el acto estrictamente necesario.",
            ),
            (
                "SPIKES (1–3)",
                "Entorno (Setting), Percepción e Invitación",
                "Lugar privado y sentado; explorar qué sabe la familia y preguntar cuánta información desea antes de comunicar hallazgos quirúrgicos.",
            ),
            (
                "SPIKES (4–6)",
                "Conocimiento, Empatía y Estrategia (Summary)",
                "Lenguaje claro sin jerga en bloques cortos, silencio empático, validación emocional, plan concreto y verificación de comprensión (teach-back).",
            ),
        ],
        nota="ACS Statements on Principles: el consentimiento es un proceso activo de confianza y transparencia sobre el equipo quirúrgico, no un trámite de papel.",
    )
    write_clinical_svg(
        "cx-r1-b7-svg-sbar-ipass",
        "Comunicación quirúrgica estructurada: SBAR, I-PASS y OMS",
        "Entrega de guardia sin omisiones · Ciclo cerrado en quirófano · Mitigación de fatiga",
        [
            (
                "SBAR en crisis",
                "Situación, Antecedentes, Evaluación y Recomendación",
                "Ideal para llamadas urgentes o deterioro posoperatorio: dato objetivo, contexto quirúrgico breve, juicio clínico y acción solicitada.",
            ),
            (
                "I-PASS en pase",
                "Gravedad, Resumen, Pendientes, Contingencia y Síntesis",
                "Illness severity, Patient summary, Action list, Situation awareness (si pasa X, hacer Y) y read-back verbal del residente receptor.",
            ),
            (
                "Quirófano seguro",
                "Lista OMS y comunicación en bucle cerrado (closed-loop)",
                "Sign-in, time-out y sign-out con todo el equipo; órdenes nominales repetidas y confirmadas, más briefing y debriefing posoperatorio.",
            ),
            (
                "Fatiga y error",
                "Higiene cognitiva, listas físicas y supervisión escalonada",
                "Las guardias prolongadas deterioran la atención igual que la intoxicación leve; usa hojas escritas I-PASS y escala decisiones de riesgo.",
            ),
        ],
        nota="Estudio I-PASS (NEJM 2014): las entregas estructuradas redujeron 23 % los errores médicos y 30 % los eventos adversos prevenibles.",
    )
    write_clinical_svg(
        "cx-r1-b7-svg-mbe-cx",
        "Medicina basada en evidencia y lectura crítica quirúrgica",
        "Pregunta PICO · Particularidades de ensayos quirúrgicos · Validez y guías GRADE",
        [
            (
                "Búsqueda PICO",
                "Paciente, Intervención, Comparador y Desenlace",
                "Traduce la duda clínica de guardia en términos MeSH/booleanos en PubMed, Embase o Cochrane para recuperar ensayos y guías vigentes.",
            ),
            (
                "Ensayos quirúrgicos",
                "Curva de aprendizaje, cegamiento y cruzamiento",
                "Evalúa estandarización técnica, experiencia del cirujano, cegamiento de evaluadores, análisis por intención de tratar y pérdidas >20 %.",
            ),
            (
                "Magnitud real",
                "RAR, NNT, IC 95 % y desenlaces centrados en paciente",
                "No te quedes con el riesgo relativo ni p <0.05: calcula NNT = 1/RAR, revisa significancia clínica y complicaciones Clavien-Dindo.",
            ),
            (
                "Guías (GRADE/AGREE)",
                "Certeza de evidencia y fuerza de recomendación",
                "Audita transparencia metodológica (AGREE II), conflictos de interés, aplicabilidad local y si la recomendación es fuerte o condicional.",
            ),
        ],
        nota="CONSORT 2025 y Cochrane: la validez externa quirúrgica exige verificar si tu hospital y equipo replican el volumen y soporte del ensayo.",
    )
    write_clinical_svg(
        "cx-r1-b7-svg-bienestar-ergonomia",
        "Ergonomía en quirófano y bienestar sostenible del R1",
        "Prevención musculoesquelética · Manejo del estrés en guardias · Seguridad psicológica",
        [
            (
                "Postura neutra",
                "Altura de mesa, alineación ocular y microdescansos",
                "Cirugía abierta: mesa al codo; laparoscopía: codos a 90–120°, hombros relajados y monitor 15–30° debajo de la línea visual horizontal.",
            ),
            (
                "Cuerpo y fatiga",
                "Microbreaks de 1–2 min cada 20–40 min y calzado",
                "Hombros, cuello y región lumbar lideran lesiones laborales: alterna peso, usa tapete antifatiga, hidrátate y estira entre procedimientos.",
            ),
            (
                "Estrés en guardia",
                "Regulación autonómica, triage cognitivo y sueño",
                "Aplica respiración en caja ante crisis, prioriza tareas críticas, protege siestas estratégicas y limita cafeína cerca del descanso.",
            ),
            (
                "Cultura segura",
                "Seguridad psicológica, peer support y señales de burnout",
                "Detecta agotamiento emocional, despersonalización y pérdida de eficacia; pide ayuda temprana sin estigma y participa en M&M constructivas.",
            ),
        ],
        nota="ACS Surgical Ergonomics & Well-Being: proteger tu salud física y emocional desde el R1 es un requisito ético para cuidar pacientes con seguridad.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b7-expediente-notas-nom004",
            "numero": 1,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Expediente clínico quirúrgico y notas operatorias (NOM-004)",
            "subtitulo": "Redacción precisa de nota preoperatoria, nota posoperatoria, evolución diaria y resumen de egreso con rigor médico-legal",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estructura normativa NOM-004-SSA3-2012 para notas preoperatoria, posoperatoria, evolución SOAP y resumen de egreso quirúrgico",
            "preguntaInicial": "Tras una apendicectomía laparoscópica nocturna con apéndice perforado y absceso pélvico, un R1 escribe en la nota posoperatoria 'cirugía sin eventualidades, todo en orden' sin registrar conteo de gasas, drenaje colocado ni envío a patología. ¿Qué riesgos clínicos y médico-legales crea esa omisión y qué elementos exige la NOM-004-SSA3-2012?",
            "resumen": {
                "intro": "El expediente clínico es simultáneamente una herramienta de seguridad asistencial, una memoria científica del paciente y un documento técnico-administrativo con valor jurídico pleno. En Cirugía General, la Norma Oficial Mexicana NOM-004-SSA3-2012 establece el contenido obligatorio de cada nota que redactas desde tu primer día de guardia: nota preoperatoria, nota posoperatoria, nota de evolución y nota de egreso. Una redacción imprecisa, tardía o incompleta fragmenta la continuidad entre turnos, oculta hallazgos intraoperatorios decisivos y deja vulnerable tanto al paciente como al equipo quirúrgico ante revisiones institucionales o arbitrales.",
                "secciones": [
                    {
                        "titulo": "Fundamentos legales, integridad y trazabilidad de la NOM-004-SSA3-2012",
                        "rotulos": [
                            "Propiedad y conservación quinquenal",
                            "Identificación completa sin ambigüedades",
                            "Tinta, cronología y prohibición de tachaduras",
                            "Confidencialidad y ética del acceso",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Marco legal sanitario y trazabilidad documental aplicable al expediente clínico quirúrgico y a la prevención de controversias.",
                        ),
                        "puntos": [
                            "La NOM-004-SSA3-2012 define que el expediente clínico es propiedad de la institución o del prestador de servicios, mientras el paciente conserva el derecho de titularidad sobre la información de su salud y a recibir resúmenes clínicos cuando los solicite. Debe conservarse por un periodo mínimo de cinco años contados a partir de la fecha del último acto médico registrado, incluso si el paciente solo acudió una vez por urgencias quirúrgicas o seguimiento ambulatorio.",
                            "Toda nota exige ficha de identificación institucional completa, nombre completo y edad del paciente, sexo, número de registro clínico, servicio, fecha y hora exacta en formato de veinticuatro horas, además de nombre completo, firma autógrafa o electrónica avanzada y cédula profesional de quien elabora y valida la nota. Cuando redacta un residente, se identifica también al cirujano adscrito responsable y se evita dejar espacios vacíos sin cerrar que permitan añadidos indebidos.",
                            "El registro debe elaborarse en lenguaje técnico-médico objetivo, sin abreviaturas confusas, enmendaduras, líquido corrector ni tachaduras. Si detectas un error material en una nota ya firmada, jamás alteres el texto original: añade una nota aclaratoria fechada y firmada señalando el dato que se corrige, preservando intacta la cadena cronológica de custodia clínica y la confiabilidad jurídica frente a cualquier auditoría interna o externa.",
                            "Los datos personales y sensibles contenidos en el expediente están protegidos por el secreto profesional y la normativa mexicana de privacidad. Evita fotografías clínicas en teléfonos personales sin autorización expresa y anonimización, nunca comentes detalles identificables en pasillos o ascensores y no compartas capturas del sistema hospitalario en aplicaciones de mensajería no institucionales; bloquea siempre tu sesión electrónica al levantarte de la computadora del piso.",
                        ],
                    },
                    {
                        "titulo": "Nota preoperatoria: sustento de la indicación y prevención de eventos adversos",
                        "rotulos": [
                            "Indicación diagnóstica y plan quirúrgico",
                            "Estratificación de riesgo perioperatorio",
                            "Preparación prequirúrgica y consentimiento",
                            "Cuidados, pronóstico y trazabilidad temporal",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-nom004-cx",
                            "Esquema secuencial NOM-004 para la nota preoperatoria, posoperatoria, evolución diaria y resumen de egreso quirúrgico.",
                        ),
                        "puntos": [
                            "La nota preoperatoria debe elaborarse siempre antes del ingreso a quirófano y sustentar con lógica clínica la decisión de intervenir. Incluye fecha programada de la cirugía, diagnóstico preoperatorio preciso con lateralidad explícita cuando corresponda, plan quirúrgico específico y justificación basada en la exploración física, los laboratorios y los estudios de imagen que respaldan la urgencia o electividad.",
                            "Documenta de forma estructurada la estratificación de riesgo quirúrgico y anestésico: clase ASA, riesgo tromboembólico (escala de Caprini en cirugía general), riesgo cardiovascular o pulmonar relevante, alergias confirmadas, comorbilidades descompensadas, uso reciente de anticoagulantes o antiagregantes y reserva de hemoderivados si se prevé sangrado significativo. Registrar estas variables anticipa contingencias intraoperatorias.",
                            "Verifica y plasma en la nota preoperatoria la existencia de ayuno apropiado, la indicación exacta de profilaxis antibiótica preincisión y profilaxis antitrombótica mecánica o farmacológica, la marcación del sitio quirúrgico en procedimientos laterales o múltiples y la obtención previa del consentimiento informado firmado por paciente o representante legal. Una lista incompleta exige resolución antes de la inducción anestésica.",
                            "La NOM-004 solicita además consignar los cuidados y el plan terapéutico preoperatorio inmediato, así como el pronóstico estimado para la vida y la función. En urgencias con riesgo vital inminente, redacta una nota preoperatoria concisa pero completa que acredite la indicación inmediata, el estado hemodinámico inicial, las medidas de reanimación en curso y la comunicación realizada al familiar.",
                        ],
                        "ejercicio": {
                            "pregunta": "Estás por bajar a quirófano a un paciente de 58 años con hernia inguinal derecha encarcelada para plastia de urgencia. ¿Qué dato de lateralidad, qué escala de riesgo trombótico y qué tres elementos obligatorios no pueden faltar en tu nota preoperatoria?",
                            "respuesta": "Especificar claramente 'región inguinal derecha' (y sitio marcado), calcular riesgo tromboembólico Caprini junto con clase ASA, e incluir diagnóstico preoperatorio con justificación clínica, plan quirúrgico (posible exploración intestinal) y pronóstico para vida y función con mención del consentimiento informado firmado.",
                        },
                    },
                    {
                        "titulo": "Nota posoperatoria: exactitud técnica, hallazgos y conteo quirúrgico",
                        "rotulos": [
                            "Participantes, diagnósticos y tiempos",
                            "Descripción cronológica de la técnica",
                            "Sangrado, incidentes y conteo completo",
                            "Piezas patológicas, drenajes y estado",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-nom004-cx",
                            "Elementos críticos obligatorios de la nota posoperatoria inmediata según la normativa vigente en Cirugía General.",
                        ),
                        "puntos": [
                            "La nota posoperatoria se redacta de inmediato al concluir la intervención, nunca horas después ni delegada a memoria diferida. Registra el nombre completo y rol de todo el equipo (cirujano titular, ayudantes, anestesiólogo, instrumentista y circulante), tipo de anestesia, hora de inicio y término, diagnóstico preoperatorio, diagnóstico posoperatorio definitivo y operación planeada frente a la efectivamente realizada, explicando con claridad cualquier conversión o cambio táctico.",
                            "Describe la técnica quirúrgica en orden cronológico y anatómico verificable: posición del paciente, antisepsia y colocación de campos, tipo de incisión o posición de trócares laparoscópicos, hallazgos intraoperatorios objetivos con medidas y grados de contaminación, maniobras ejecutadas, material de sutura o grapas empleado, tipo de anastomosis o refuerzo protésico y técnica de cierre de pared abdominal por planos, incluyendo relación sutura-herida cuando proceda.",
                            "Consigna obligatoriamente el sangrado estimado en mililitros, los líquidos y hemoderivados administrados, las complicaciones o incidentes intraoperatorios (y cómo se resolvieron), el resultado explícito del conteo de gasas, compresas, agujas e instrumental reportado por enfermería al cierre y la clasificación de la herida quirúrgica (limpia, limpia-contaminada, contaminada o sucia) para orientar el esquema antibiótico y el riesgo esperado de infección.",
                            "Anota con precisión el envío de especímenes a anatomía patológica o cultivos con tipo de frasco y etiquetado, el número, tipo, calibre y ubicación anatómica de sondas o drenajes (y su fijación), el estado clínico posoperatorio inmediato (extubado, intubado, estable o en choque), el destino (recuperación o terapia intensiva) y el pronóstico actualizado con plan inmediato de vigilancia durante las primeras horas.",
                        ],
                    },
                    {
                        "titulo": "Nota de evolución quirúrgica diaria: formato SOAP enfocado en decisiones",
                        "rotulos": [
                            "Subjetivo clínico relevante del turno",
                            "Objetivo con herida, abdomen y drenajes",
                            "Análisis fisiopatológico no repetitivo",
                            "Plan estructurado y metas verificables",
                        ],
                        "puntos": [
                            "En la sección Subjetiva documenta los síntomas reales de las últimas veinticuatro horas: intensidad del dolor con escala visual análoga, presencia de náusea o vómito, tolerancia a la dieta, canalización de gases o evacuaciones, deambulación, disnea y cualquier evento reportado por enfermería durante la noche. Evita frases vacías como 'sin cambios' o copiar y pegar el texto del día previo.",
                            "En la sección Objetiva registra tendencias de signos vitales (temperatura máxima, frecuencia cardiaca, tensión arterial, saturación y uresis horaria en mililitros por kilogramo por hora), balance hídrico neto, exploración abdominal dirigida, estado de la herida quirúrgica (limpia, eritema, exudado, dehiscencia), características y volumen exacto de cada drenaje por separado, y resultados recientes de laboratorio o imagen.",
                            "El Análisis es el corazón intelectual de la nota: sintetiza en qué día posoperatorio se encuentra el paciente, interpreta si evoluciona conforme a lo esperado o si aparecen desviaciones sutiles (taquicardia persistente, gasto biliar, fiebre o íleo prolongado), actualiza la sospecha diagnóstica y justifica explícitamente por qué escalas, mantienes o desescalas estudios y antimicrobianos.",
                            "En el Plan redacta órdenes accionables y concordantes con las indicaciones médicas: metas de analgesia multimodal, inicio o progresión dietética, retiro de sonda urinaria o catéteres innecesarios, continuidad de tromboprofilaxis, días exactos de antibiótico con criterio de suspensión, curaciones, fisioterapia respiratoria y criterios claros de egreso o de revaloración urgente por el médico adscrito.",
                        ],
                    },
                    {
                        "titulo": "Nota o resumen de egreso quirúrgico y continuidad ambulatoria segura",
                        "rotulos": [
                            "Resumen hospitalario e intervención realizada",
                            "Diagnóstico definitivo y estado al alta",
                            "Conciliación farmacológica e indicaciones claras",
                            "Signos de alarma y seguimiento programado",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Trazabilidad de egreso y comunicación de signos de alarma para reducir reingresos prevenibles y responsabilidad legal.",
                        ),
                        "puntos": [
                            "La nota de egreso integra la trayectoria completa del internamiento: fecha y hora de ingreso y de egreso, motivo de consulta, resumen conciso de la evolución clínica, procedimientos quirúrgicos efectuados con su fecha, complicaciones presentadas y su resolución, estudios relevantes pendientes de resultado definitivo (por ejemplo, reporte histopatológico o cultivos) y motivo del alta (mejoría, traslado, voluntaria o defunción).",
                            "Registra con exactitud el diagnóstico principal y los diagnósticos secundarios definitivos, evitando términos vagos que dificulten la codificación hospitalaria o la continuidad en primer nivel. Deja constancia del estado funcional al alta: tolerancia oral, control del dolor, deambulación, estado de la herida o estoma, retiro o permanencia de drenajes y estabilidad de signos vitales confirmada el día del egreso.",
                            "Realiza conciliación medicamentosa explícita comparando el tratamiento crónico previo del paciente con las nuevas prescripciones quirúrgicas: especifica nombre genérico, dosis, vía, intervalo y duración exacta de analgésicos, antibióticos y tromboprofilaxis extendida cuando aplique, además de qué fármacos deben reiniciarse o suspenderse temporalmente (por ejemplo, anticoagulantes o antiagregantes). Indica también incapacidad laboral y restricciones físicas reales.",
                            "Detalla por escrito los cuidados específicos de la herida o del estoma, las fechas para retiro de suturas o grapas, la cita exacta de consulta externa de seguimiento con Cirugía General y una lista comprensible de signos de alarma (fiebre persistente, enrojecimiento expansivo, salida de pus, vómito repetido, dolor creciente, ictericia o sangrado) que obligan a acudir de inmediato a urgencias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente operado de colecistectomía laparoscópica se egresa a las 24 horas con reporte de patología pendiente. ¿Qué cuatro puntos de seguridad debes dejar asentados tanto en la nota de egreso como en su receta y hojas de alta?",
                            "respuesta": "Conciliación farmacológica con analgesia pautada y duración exacta, cuidados de las incisiones laparoscópicas sin baño por inmersión prolongada, signos de alarma específicos (fiebre, ictericia, coluria, dolor intenso o vómito) y fecha concreta de cita en consulta externa para revisión clínica y entrega formal del resultado histopatológico.",
                        },
                    },
                    {
                        "titulo": "Errores frecuentes de documentación en el R1 y auditoría de calidad",
                        "rotulos": [
                            "Peligro de copiar y pegar notas previas",
                            "Abreviaturas prohibidas y cifras inexactas",
                            "Concordancia entre notas e indicaciones",
                            "Notas de interconsulta y defunción rigurosas",
                        ],
                        "puntos": [
                            "Copiar y pegar notas de evolución previas es uno de los errores más peligrosos de la residencia: perpetúa antibióticos suspendidos, reporta drenajes ya retirados, describe heridas inexistentes y oculta cambios agudos como taquicardia progresiva o disminución del gasto urinario. Si utilizas plantilla electrónica, audita cada línea contra la cama del paciente antes de firmar.",
                            "Evita abreviaturas ambiguas que inducen errores de medicación o interpretación quirúrgica, como 'U' en lugar de unidades, 'QD' en lugar de cada 24 horas o abreviaturas caseras para procedimientos complejos. Nunca escribas hallazgos con adverbios subjetivos ('mucho sangrado', 'absceso grande') cuando puedes precisar volumen estimado en mililitros, localización anatómica y dimensiones aproximadas.",
                            "La coherencia documental entre notas médicas, hoja de enfermería, reporte anestésico e indicaciones terapéuticas es la primera verificación en una auditoría de calidad o queja ante la Comisión Nacional de Arbitraje Médico. Si cambias un antibiótico, indicas una transfusión o colocas una sonda, registra tanto la orden como su justificación fisiopatológica en la nota del turno.",
                            "En notas de interconsulta solicita y responde preguntas clínicas concretas con plazo de acción, evitando derivaciones imprecisas. Ante un evento adverso o fallecimiento, redacta con serenidad y objetividad estricta hechos cronológicos, maniobras de reanimación efectuadas y horarios de notificación a familiares, absteniéndote de emitir juicios especulativos, reproches entre colegas o alteraciones retrospectivas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Checklist operativo NOM-004-SSA3-2012 por tipo de nota quirúrgica",
                    "columnas": ["Nota clínica", "Momento obligatorio", "Datos críticos que nunca deben faltar"],
                    "filas": [
                        ["Preoperatoria", "Antes del ingreso a quirófano", "Diagnóstico con lateralidad, plan quirúrgico, ASA/Caprini, cuidados y pronóstico"],
                        ["Posoperatoria", "Inmediato al concluir cirugía", "Equipo, diagnósticos pre/pos, técnica, sangrado, conteo de gasas, patología y drenajes"],
                        ["Evolución (SOAP)", "Diario y ante cambio clínico", "Tendencia vital, herida, gasto de cada drenaje, análisis fisiopatológico y plan activo"],
                        ["Resumen de egreso", "Al momento del alta hospitalaria", "Diagnóstico final, cirugía, conciliación farmacológica, alarma y cita con patología"],
                    ],
                },
                "banderas_rojas": [
                    "Firmar una nota posoperatoria omitiendo el conteo de gasas, compresas e instrumental o el destino de las piezas quirúrgicas enviadas a patología.",
                    "Copiar y pegar notas de evolución sin actualizar el día posoperatorio, los drenajes retirados ni la respuesta real del paciente.",
                    "Alterar, borrar o sobrescribir notas ya firmadas en lugar de agregar una nota aclaratoria fechada y firmada conforme a la NOM-004.",
                    "Egresar a un paciente quirúrgico sin conciliación medicamentosa, sin signos de alarma comprensibles ni seguimiento de resultados histopatológicos pendientes.",
                ],
                "perlas": [
                    "En medicina legal y seguridad del paciente rige una regla sencilla: todo lo que no quedó documentado de forma objetiva, legible y oportuna no puede demostrarse ni comunicarse con certeza al siguiente turno.",
                    "La nota preoperatoria justifica la cirugía con lateralidad explícita y riesgo estratificado (ASA y Caprini) antes de cruzar la puerta de quirófano.",
                    "Una nota posoperatoria de alta calidad permite a otro cirujano que atienda una complicación a las 3:00 a. m. reconstruir exactamente qué planos se abrieron, qué se ligó, qué malla o sutura se dejó y dónde quedó cada drenaje.",
                    "El error material en un expediente clínico jamás se tacha: se corrige mediante nota aclaratoria posterior con fecha, hora, firma y cédula.",
                    "El resumen de egreso es tu última intervención de seguridad: traduce las órdenes hospitalarias en instrucciones domésticas seguras, signos de alarma precisos y cita de seguimiento verificable.",
                    "Un expediente quirúrgico ordenado desde el R1 facilita también la vigilancia de complicaciones infecciosas, la auditoría de morbimortalidad y la continuidad con especialidades interconsultantes en casos complejos o reingresos.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al séptimo y último bloque de Cirugía General R1: comunicación, bioética y fundamentos académicos. Arrancamos con un pilar que usarás en absolutamente cada guardia desde el día uno: el expediente clínico quirúrgico y la redacción precisa de notas operatorias conforme a la NOM-004-SSA3-2012.",
                "puentes": [
                    "Comencemos por el marco normativo que da validez clínica y jurídica a cada palabra que escribes en el expediente: propiedad, conservación, integridad y confidencialidad.",
                    "Ahora revisemos qué debe contener la nota preoperatoria antes de ingresar a quirófano para blindar la indicación quirúrgica, la lateralidad y la prevención de eventos adversos.",
                    "Al salir de sala entra en juego la nota posoperatoria inmediata: veamos cómo redactar técnica, hallazgos, sangrado, conteo de gasas, drenajes y piezas de patología sin omisiones.",
                    "En el piso quirúrgico tu instrumento diario es la nota de evolución SOAP: aprenderemos a convertirla en un razonamiento clínico vivo en lugar de un texto repetitivo.",
                    "Al momento del alta, el resumen de egreso cierra el ciclo de seguridad con conciliación de fármacos, signos de alarma comprensibles y trazabilidad de estudios pendientes.",
                    "Para terminar, identifiquemos los errores de documentación más comunes en el R1 —desde copiar y pegar hasta abreviaturas ambiguas— y cómo evitarlos mediante auditoría personal.",
                ],
                "cierre": "Cada nota clara y veraz protege a tu paciente, respalda al equipo quirúrgico y refleja tu madurez clínica. Adopta desde hoy el hábito de escribir como si otro cirujano fuera a depender de tu texto en la madrugada.",
            },
            "tarjetas": [
                card("Según la NOM-004-SSA3-2012, ¿cuál es el tiempo mínimo de conservación del expediente clínico en México?", "Un periodo mínimo de 5 años contados a partir de la fecha del último acto médico registrado."),
                card("En la NOM-004, ¿quién es propietario del expediente clínico y quién es titular de la información de salud?", "La institución o prestador de servicios es propietario del expediente físico o electrónico; el paciente es titular de su información de salud."),
                card("Si cometes un error material en una nota quirúrgica ya firmada, ¿cuál es la forma correcta de corregirlo?", "Jamás tachar ni sobrescribir: se agrega una nota aclaratoria fechada, firmada y con cédula que precise el dato corregido."),
                card("¿Qué cinco elementos clave exige la nota preoperatoria antes de ingresar a quirófano?", "Diagnóstico preoperatorio con lateralidad, plan quirúrgico justificado, riesgo estimado (ASA/Caprini), cuidados/plan preoperatorio y pronóstico."),
                card("¿Qué dato de seguridad de enfermería debe asentarse explícitamente al cierre en toda nota posoperatoria?", "El resultado completo del conteo de gasas, compresas, agujas e instrumental reportado como completo o resuelto con protocolo radiológico."),
                card("¿Cuál es la diferencia clínica entre consignar el diagnóstico preoperatorio y el posoperatorio en la nota operatoria?", "El preoperatorio refleja la sospecha e indicación antes de incidir; el posoperatorio documenta los hallazgos anatómicos reales confirmados en sala."),
                card("¿Qué clasificación de herida quirúrgica debe incluirse en la nota posoperatoria para guiar antibióticos?", "Limpia, limpia-contaminada, contaminada o sucia, acorde al grado de contaminación bacteriana encontrado durante el procedimiento."),
                card("¿Qué componente de la nota de evolución SOAP aporta mayor valor clínico en Cirugía General y por qué?", "El Análisis: integra el día posoperatorio, interpreta tendencias (fiebre, taquicardia, gasto de drenaje) y justifica cambios terapéuticos."),
                card("¿Qué riesgos implica copiar y pegar notas de evolución previas sin verificación a la cabecera?", "Arrastra datos falsos (drenajes retirados, antibióticos suspendidos) y enmascara deterioros agudos, comprometiendo seguridad y respaldo legal."),
                card("¿Qué información específica debe quedar en la nota de egreso respecto a piezas enviadas a anatomía patológica?", "Dejar constancia expresa del resultado pendiente y asignar fecha concreta de cita en consulta externa para su revisión e integración clínica."),
                card("¿Qué es la conciliación medicamentosa al redactar el resumen de egreso quirúrgico?", "Comparar los fármacos crónicos previos con los nuevos posoperatorios, indicando dosis, vía, duración y qué suspender o reiniciar."),
                card("¿Por qué está prohibido almacenar fotografías quirúrgicas identificables en teléfonos personales?", "Vulnera la confidencialidad y el secreto profesional sobre datos sensibles del paciente; solo se permiten capturas autorizadas y anonimizadas."),
            ],
            "preguntas": [
                preg(
                    "Un residente de primer año redacta una nota posoperatoria de urgencia y nota, al firmarla, que escribió 'sangrado estimado 50 mL' cuando en realidad fueron 500 mL. ¿Cuál es la conducta correcta conforme a la NOM-004-SSA3-2012?",
                    [
                        "Aplicar corrector líquido sobre el documento original y escribir encima 500 mL",
                        "Elaborar una nota aclaratoria posterior con fecha, hora, firma y cédula precisando el volumen correcto",
                        "Eliminar la hoja original y volver a redactar todo el expediente con fecha retroactiva",
                        "Dejar el dato erróneo porque ya se informó verbalmente al servicio de recuperación",
                    ],
                    1,
                    "La NOM-004 prohíbe tachaduras, enmendaduras y alteraciones retrospectivas; toda corrección se realiza con nota aclaratoria cronológica y firmada.",
                ),
                preg(
                    "¿Cuál de los siguientes elementos es OBLIGATORIO registrar en la nota posoperatoria inmediata de una laparotomía exploradora?",
                    [
                        "El nombre comercial exacto de la mesa quirúrgica y la marca del monitor anestésico",
                        "El resultado explícito del conteo de gasas, compresas, agujas e instrumental",
                        "La opinión subjetiva del equipo sobre la complejidad emocional del caso",
                        "La lista de estudios de laboratorio solicitados tres meses antes del ingreso",
                    ],
                    1,
                    "El conteo de gasas, compresas, agujas e instrumental es un requisito crítico de seguridad y trazabilidad en la nota posoperatoria.",
                ),
                preg(
                    "En una nota de evolución SOAP al tercer día posoperatorio de una hemicolectomía derecha, ¿qué redacción refleja el mejor análisis clínico?",
                    [
                        "'Paciente igual, sin eventualidades, continúa mismo manejo por cirugía general'",
                        "'Herida limpia, afebril, pendiente evolución para decidir alta según jefe de servicio'",
                        "'DPO 3: taquicardia persistente de 108 lpm y oliguria leve pese a analgesia; se descarta sangrado externo y se solicita BH/PCR y valoración de fuga temprana'",
                        "'Continúa esquema antibiótico y soluciones base; resto sin cambios respecto a ayer'",
                    ],
                    2,
                    "Un buen análisis sintetiza el día posoperatorio, detecta señales sutiles de deterioro (taquicardia, oliguria) y justifica una conducta diagnóstica concreta.",
                ),
                preg(
                    "Al preparar la nota preoperatoria de una tiroidectomía total electiva, ¿qué información NO puede faltar para prevenir eventos centinela?",
                    [
                        "El costo estimado de los insumos hospitalarios por día de estancia",
                        "Diagnóstico e indicación quirúrgica, riesgo perioperatorio, plan específico y referencia al consentimiento informado firmado",
                        "El resumen histórico de vacunas pediátricas recibidas en la infancia",
                        "La fotografía clínica del cuello pegada dentro del expediente sin consentimiento adicional",
                    ],
                    1,
                    "La nota preoperatoria valida la indicación, estratifica el riesgo perioperatorio y documenta el plan junto con el consentimiento informado.",
                ),
                preg(
                    "Respecto al periodo de conservación legal del expediente clínico establecido en la NOM-004-SSA3-2012, ¿cuál afirmación es correcta?",
                    [
                        "Se destruye automáticamente a los 6 meses del egreso hospitalario",
                        "Solo se conserva durante 2 años si no existió complicación quirúrgica",
                        "Debe conservarse mínimo 5 años a partir de la fecha del último acto médico",
                        "Pertenece legalmente al médico residente que redactó el mayor número de notas",
                    ],
                    2,
                    "La NOM-004 exige conservar el expediente clínico un mínimo de cinco años desde el último acto médico; la institución es su propietaria.",
                ),
                preg(
                    "¿Cuál de las siguientes prácticas vulnera directamente la confidencialidad y el marco ético-legal del expediente clínico?",
                    [
                        "Presentar el caso de forma anónima en una sesión académica interna de morbimortalidad",
                        "Enviar fotografías intraoperatorias con nombre visible del paciente en un grupo informal de mensajería",
                        "Entregar copia del resumen clínico al paciente previa solicitud formal y registro",
                        "Documentar la interconsulta con el servicio de medicina interna dentro del expediente",
                    ],
                    1,
                    "Compartir imágenes con datos identificables por aplicaciones informales viola el secreto profesional y la protección de datos sensibles.",
                ),
                preg(
                    "Durante el egreso de un paciente operado de apendicitis aguda perforada, ¿qué elemento es esencial en el resumen de alta para evitar reingresos evitables?",
                    [
                        "Indicar únicamente 'acudir si se siente mal' sin especificar síntomas",
                        "Omitir el nombre de los medicamentos crónicos previos para simplificar la receta",
                        "Conciliar fármacos con dosis/duración, detallar cuidados de herida, enumerar signos de alarma específicos y agendar cita de revisión",
                        "Entregar solo la orden de incapacidad sin resumen diagnóstico ni quirúrgico",
                    ],
                    2,
                    "Un resumen de egreso seguro concilia la medicación, educa sobre signos de alarma concretos y garantiza continuidad en consulta externa.",
                ),
                preg(
                    "Un paciente refiere haber sido operado hace dos años en otro hospital y hoy acude por obstrucción intestinal por adherencias. ¿Por qué una nota posoperatoria precisa es vital en este escenario?",
                    [
                        "Porque sustituye la necesidad de realizar exploración física abdominal actual",
                        "Porque permite conocer incisiones previas, resecciones, anastomosis, mallas y hallazgos que reducen el riesgo de lesión inadvertida",
                        "Porque exime automáticamente de solicitar biometría hemática y estudios de imagen",
                        "Porque evita la necesidad de recabar un nuevo consentimiento informado",
                    ],
                    1,
                    "El detalle anatómico de la nota operatoria previa guía el acceso seguro, la disección de adherencias y la planificación quirúrgica en reoperaciones.",
                ),
            ],
            "caso": {
                "titulo": "Auditoría de la nota operatoria y alta segura tras apendicectomía complicada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acabas de asistir como R1 en una apendicectomía laparoscópica nocturna por apendicitis perforada con peritonitis localizada pélvica. Se dejó un drenaje cerrado en hueco pélvico, el sangrado fue de 80 mL y se envió la pieza en formol a patología. El conteo de enfermería fue completo. El sistema electrónico está listo para capturar tu nota posoperatoria. ¿Cómo la redactas?",
                        "opciones": [
                            {
                                "t": "Redactar de inmediato registrando equipo, diagnóstico pre/pos, hallazgos anatómicos, técnica, sangrado (80 mL), herida sucia/contaminada, drenaje pélvico, envío a patología y conteo completo",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Documentación ejemplar conforme a la NOM-004: oportuna, completa y útil para cualquier colega que revalore al paciente durante la guardia.",
                            },
                            {
                                "t": "Dejar una nota breve que diga 'apendicectomía sin complicaciones, pasa a piso' y prometer completarla al día siguiente",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Riesgo grave: la nota posoperatoria se redacta de inmediato. Omitir drenaje, perforación, conteo y patología compromete el manejo antibiótico y la seguridad legal.",
                            },
                            {
                                "t": "Pegar la plantilla de apendicectomía no complicada cambiando únicamente el nombre del paciente y la fecha",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: documentar datos falsos (herida limpia-contaminada sin drenaje) engaña al siguiente turno y genera responsabilidad médico-legal directa.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Al revisar tu nota ya firmada al amanecer detectas un error material: escribiste 'drenaje en fosa iliaca izquierda' cuando en realidad quedó exteriorizado en flanco derecho apuntando a hueco pélvico. ¿Cuál es la forma correcta de corregirlo?",
                        "opciones": [
                            {
                                "t": "Agregar una nota aclaratoria fechada, firmada y con cédula precisando el sitio anatómico exacto del drenaje sin alterar la nota original",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Correcto: la cadena cronológica permanece íntegra y el equipo de enfermería e imagen sabrá con exactitud dónde evaluar el drenaje.",
                            },
                            {
                                "t": "Pedir al personal de archivo que borre la nota previa y sustituya el texto sin dejar rastro del cambio",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Improcedente: alterar o suprimir notas firmadas viola la NOM-004 y destruye la credibilidad legal del expediente.",
                            },
                            {
                                "t": "No modificar el expediente y solo comentarlo en voz baja durante el pase de visita",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Insuficiente: la comunicación verbal se pierde entre turnos; un registro anatómico erróneo puede inducir retiros o curaciones equivocadas.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al cuarto día posoperatorio el paciente tolera dieta blanda, está afebril, el drenaje se retiró sin incidentes y el adscrito autoriza su egreso. El resultado histopatológico del apéndice aún está pendiente. ¿Qué incluye tu nota e instrucciones de egreso?",
                        "opciones": [
                            {
                                "t": "Entregar únicamente receta con analgésico por tres días y decir verbalmente que regrese si le duele mucho",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Alta insegura: carece de conciliación farmacológica, signos de alarma escritos y mecanismo para recuperar el reporte histopatológico.",
                            },
                            {
                                "t": "Resumen con diagnóstico definitivo y hallazgos, conciliación de medicamentos, cuidados de heridas, lista clara de signos de alarma y cita programada para revisar clínica y reporte de patología",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Cierre perfecto de la atención hospitalaria: aseguras continuidad clínica, detección temprana de absceso residual y revisión obligatoria de patología.",
                            },
                            {
                                "t": "Retener al paciente hospitalizado indefinidamente aunque esté estable solo para no dejar un estudio pendiente al alta",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Innecesario: la estancia prolongada sin indicación eleva infecciones nosocomiales y costos; el seguimiento seguro ambulatorio con cita asignada es el estándar.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor normativo. Dominaste la redacción inmediata posoperatoria, la corrección transparente de errores materiales y el egreso quirúrgico seguro conforme a la NOM-004-SSA3-2012.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5272787&fecha=15/10/2012"},
                {"nombre": "ACS — Statements on Principles (responsabilidad del cirujano y documentación)", "anio": 2023, "url": "https://www.facs.org/for-medical-professionals/about-acs/statements/statement-on-principles/"},
                {"nombre": "OMS — Safe Surgery: Tools and Resources (Lista de verificación quirúrgica)", "anio": 2024, "url": "https://www.who.int/teams/integrated-health-services/patient-safety/technical-topics/safe-surgery"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b7-consentimiento-comunicacion",
            "numero": 2,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Consentimiento informado quirúrgico y comunicación clínica",
            "subtitulo": "Autonomía del paciente, explicación de riesgos, beneficios y alternativas, excepciones en urgencia y entrega de noticias con SPIKES",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Proceso ético de consentimiento informado quirúrgico, método teach-back y protocolo SPIKES para comunicación con familiares",
            "preguntaInicial": "A las 2:00 a. m. debes recabar el consentimiento para una laparotomía por úlcera péptica perforada y la familia te pregunta si puedes garantizar que todo saldrá bien. ¿Cómo distingues el proceso de diálogo de la simple firma del formato y qué pasos garantizan una comunicación honesta, empática y jurídicamente sólida?",
            "resumen": {
                "intro": "En Cirugía General, el consentimiento informado no es un formulario administrativo que se recaba con prisa en el elevador de quirófano, sino la expresión viva del principio bioético de autonomía y de una relación médico-paciente basada en la confianza. Implica informar con claridad el diagnóstico, el objetivo de la operación, sus beneficios esperados, los riesgos frecuentes y graves, las alternativas terapéuticas y el pronóstico si no se interviene. En paralelo, el R1 se enfrenta cotidianamente a conversaciones de alto impacto emocional con pacientes y familiares —complicaciones, hallazgos oncológicos o fallecimiento— que exigen un método estructurado como SPIKES.",
                "secciones": [
                    {
                        "titulo": "Los tres pilares bioéticos y requisitos legales del consentimiento informado",
                        "rotulos": [
                            "Capacidad de decisión verificada",
                            "Información comprensible y suficiente",
                            "Voluntariedad sin coacción",
                            "Diferencia entre proceso y documento",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Principios bioéticos aplicados a la decisión quirúrgica compartida, transparencia y respeto a la autonomía del paciente.",
                        ),
                        "puntos": [
                            "Un consentimiento quirúrgico es éticamente válido cuando concurren tres condiciones esenciales: capacidad mental del paciente para comprender y ponderar información, revelación suficiente y comprensible de los hechos clínicos relevantes, y voluntariedad genuina libre de presiones, amenazas o manipulación. Si la persona presenta delirium, sedación o intoxicación grave, su capacidad está temporalmente comprometida y debe evaluarse quién actúa como representante legal antes de decidir cualquier acto electivo.",
                            "En México, tanto la Ley General de Salud como la NOM-004-SSA3-2012 exigen consentimiento informado por escrito antes de cualquier intervención quirúrgica, procedimiento de alto riesgo o anestesia. El documento debe especificar datos institucionales, nombre del paciente, acto autorizado, riesgos y beneficios esperados, autorización para atender contingencias y firma de paciente o representante, médico informante y dos testigos plenamente identificados.",
                            "El formato impreso jamás reemplaza el diálogo presencial: es apenas la evidencia documental de una conversación previa ocurrida con tiempo suficiente para preguntar y reflexionar. Recabar una firma en el área de traslado preanestésico cuando el paciente ya recibió sedación o cuando el personal lo apresura invalida éticamente el acto y deteriora gravemente la confianza terapéutica construida con la familia.",
                            "Siguiendo los principios del American College of Surgeons, el cirujano titular conserva la responsabilidad última de garantizar que el paciente entienda quién realizará la intervención y cuál será la participación supervisada de residentes y ayudantes. Cuando un R1 apoya en el proceso informativo, debe hacerlo bajo supervisión, dentro de su competencia real y escalando de inmediato dudas técnicas complejas o pronósticos inciertos al adscrito.",
                        ],
                    },
                    {
                        "titulo": "Cómo explicar riesgos, beneficios, alternativas y evitar garantías irreales",
                        "rotulos": [
                            "Estructura clara de la explicación",
                            "Riesgos frecuentes frente a riesgos graves",
                            "Alternativas y curso sin cirugía",
                            "Comprobación activa mediante teach-back",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-consentimiento",
                            "Estructura operativa del consentimiento informado quirúrgico y del protocolo SPIKES para noticias difíciles.",
                        ),
                        "puntos": [
                            "Organiza la conversación en lenguaje cotidiano evitando jerga técnica innecesaria: explica primero qué problema encontramos y por qué sugerimos operar, luego en qué consiste la cirugía en pasos simples, cuál es el beneficio concreto esperado en supervivencia o calidad de vida y cómo será el periodo habitual de recuperación hospitalaria, dolor y retorno a actividades.",
                            "Los riesgos se comunican bajo el criterio de persona razonable: incluye tanto complicaciones frecuentes aunque sean menores (infección de herida, seroma, dolor, íleo) como complicaciones infrecuentes pero devastadoras o específicas del procedimiento (lesión de vía biliar, fuga anastomótica, sangrado mayor, conversión a cirugía abierta, necesidad de estoma, trombosis o muerte). Usar frecuencias absolutas comprensibles facilita la comprensión.",
                            "Todo consentimiento genuino debe describir las alternativas reales: manejo conservador o médico, abordajes endoscópicos o percutáneos, vigilancia estrecha o traslado a otro centro con mayor experiencia. Explica además con honestidad qué consecuencias probables ocurrirían si el paciente decide no operarse, respetando el derecho al rechazo informado cuando posee plena capacidad.",
                            "Finaliza siempre verificando comprensión real con la técnica de teach-back en lugar de preguntar '¿entendió?'. Una pregunta abierta respetuosa —'para asegurarme de haberme explicado bien, ¿con sus palabras cómo le contaría a su familia qué cirugía vamos a hacer y cuál es el riesgo principal?'— detecta malentendidos a tiempo y permite aclararlos antes de firmar.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el consentimiento para colecistectomía laparoscópica electiva, el paciente pregunta: 'doctor, ¿me promete que no tendré ninguna complicación?' ¿Cómo respondes con honestidad y empatía?",
                            "respuesta": "Evitas cualquier garantía absoluta ('en cirugía nadie puede prometer cero riesgo'), validas su preocupación, explicas las tasas bajas de complicaciones en cirugía electiva junto con las medidas concretas de seguridad que usa el equipo (visión crítica de seguridad, antibiótico profiláctico) y detallas qué riesgos principales vigilarán.",
                        },
                    },
                    {
                        "titulo": "Urgencias vitales, capacidad disminuida y extensión intraoperatoria",
                        "rotulos": [
                            "Excepción de urgencia vital inmediata",
                            "Doble firma médica documentada",
                            "Contingencias y hallazgos inesperados",
                            "Respeto a directrices anticipadas",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-consentimiento",
                            "Flujo ético-legal para situaciones de urgencia vital, incapacidad transitoria y contingencias durante la cirugía.",
                        ),
                        "puntos": [
                            "Cuando existe riesgo inminente de muerte o daño orgánico irreversible y el paciente se encuentra inconsciente o incapacitado sin familiar ni representante legal disponible, la ley respalda actuar bajo la excepción de urgencia vital para preservar la vida. Nunca retrases el control de una hemorragia masiva o una perforación séptica únicamente por falta de una firma administrativa.",
                            "En ese escenario la NOM-004 exige dejar constancia detallada en el expediente con la valoración y firma de al menos dos médicos (por ejemplo, cirujano y anestesiólogo o médico de urgencias) describiendo la gravedad, la imposibilidad de obtener autorización previa y la proporcionalidad de la intervención. En cuanto llegue un familiar o el paciente recupere capacidad, informa de manera transparente lo realizado.",
                            "Durante el diálogo preoperatorio incluye siempre qué contingencias previsibles podrían requerir ampliar el procedimiento —por ejemplo, convertir una laparoscopía a cirugía abierta, realizar una resección intestinal o confeccionar un estoma ante gangrena o contaminación severa—. Autorizar estas contingencias reduce dilemas éticos en sala y evita despertar al paciente para una segunda intervención evitable.",
                            "Respeta de manera estricta las voluntades anticipadas válidamente otorgadas y las convicciones culturales o religiosas del paciente adulto competente (como rechazo documentado a transfusión sanguínea). En esos casos, el equipo debe discutir precozmente alternativas de ahorro hemático, confirmar el alcance exacto del rechazo sin coacción y, en menores de edad, priorizar siempre el interés superior del niño con respaldo institucional y legal.",
                        ],
                    },
                    {
                        "titulo": "Protocolo SPIKES para entrega de malas noticias a pacientes y familiares",
                        "rotulos": [
                            "Preparación del entorno y percepción previa",
                            "Invitación y entrega gradual de hechos",
                            "Empatía activa y manejo del silencio",
                            "Resumen, estrategia y acuerdos inmediatos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Comunicación empática de malas noticias y acompañamiento ético en situaciones quirúrgicas de alto impacto emocional.",
                        ),
                        "puntos": [
                            "El protocolo SPIKES ordena las conversaciones difíciles en seis pasos. Comienza preparando el entorno (Setting): busca un sitio privado, siéntate a la altura de la familia, silencia alertas no urgentes y confirma quiénes deben estar presentes. Después explora la Percepción preguntando qué saben o sospechan del estado actual de su familiar antes de emitir un solo dato técnico o suponer su grado de comprensión.",
                            "Obtén la Invitación evaluando cuánta profundidad desea escuchar el paciente o familiar en ese momento, y comunica el Conocimiento (Knowledge) con frases breves, honestas y sin eufemismos. Si hay un fallecimiento o hallazgo de cáncer avanzado, usa una frase de advertencia suave ('lamento tener noticias muy difíciles') seguida de la verdad clara, evitando tecnicismos que bloquean la comprensión y haciendo pausas cortas para asimilar cada idea.",
                            "La fase de Empatía es el paso que con mayor frecuencia se salta el residente apresurado. Ante llanto, silencio, incredulidad o enojo, mantén calma, ofrece unos segundos de silencio respetuoso, nombra la emoción con respeto ('comprendo lo doloroso e inesperado que es esto') y jamás respondas con frases defensivas ni minimices el sufrimiento intentando pasar rápido a los trámites hospitalarios o administrativos.",
                            "Concluye con Resumen y Estrategia (Summary/Strategy): explica de forma concreta qué ocurrirá en las próximas horas (soporte en terapia intensiva, estudios de extensión, control del dolor o acompañamiento en defunción), ofrece un espacio para preguntas, indica quién y a qué hora volverá a informar y documenta brevemente en el expediente quién estuvo presente, las dudas resueltas y el resumen exacto de lo comunicado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Sales de quirófano tras hallar carcinomatosis peritoneal extensa e irresecable en una paciente cuyo esposo cree que 'solo tenía una hernia'. ¿Qué haces en los primeros dos pasos de SPIKES antes de dar el diagnóstico?",
                            "respuesta": "S (Setting): trasladas al esposo a una sala privada, te sientas a su lado junto con el adscrito y evitas interrupciones; P (Perception): le preguntas con suavidad qué comprendió antes de la cirugía y qué cree que esperaban encontrar, calibrando así cómo entregar la noticia.",
                        },
                    },
                    {
                        "titulo": "Comunicación honesta de complicaciones quirúrgicas y revelación de errores",
                        "rotulos": [
                            "Diferencia entre complicación y error",
                            "Comunicación oportuna dirigida por el adscrito",
                            "Transparencia sin especulación ni culpa",
                            "Plan inmediato de reparación y seguimiento",
                        ],
                        "puntos": [
                            "Toda complicación quirúrgica mayor (fuga anastomótica, reintervención, lesión iatrogénica o sangrado inesperado) exige comunicación honesta, rápida y empática. Diferencia en privado junto con el equipo qué corresponde a una complicación inherente al riesgo operatorio y qué pudo derivar de un fallo de proceso, manteniendo siempre una postura de responsabilidad compartida centrada en proteger al paciente y corregir el problema con celeridad.",
                            "La revelación formal de un evento adverso grave debe ser liderada por el cirujano adscrito titular, idealmente con apoyo institucional de calidad y seguridad del paciente; el R1 participa escuchando, tomando notas objetivas y manteniendo actitud de respeto. El silencio, las evasivas o las respuestas contradictorias entre miembros del equipo multiplican la angustia familiar y son detonantes frecuentes de conflicto legal y quejas formales.",
                            "Explica únicamente los hechos confirmados en ese momento —qué sucedió, qué signos observamos y qué medidas tomamos para resolverlo— sin inventar hipótesis, sin señalar culpables frente a la familia y sin prometer desenlaces que aún son inciertos. Reconocer el sufrimiento del paciente y expresar una disculpa sincera por el evento vivido fortalece la integridad profesional y la confianza a largo plazo.",
                            "Presenta de inmediato el plan asistencial para mitigar el daño (nueva intervención, antibióticos, drenaje percutáneo, vigilancia estrecha), asegura un punto único de contacto con horarios definidos de actualización y lleva el caso de manera constructiva a la sesión de morbimortalidad para aprender como sistema. Posteriormente registra en el expediente únicamente hechos objetivos, acuerdos y horas exactas de la reunión familiar.",
                        ],
                    },
                    {
                        "titulo": "Barreras culturales, alfabetización en salud y consentimiento en poblaciones vulnerables",
                        "rotulos": [
                            "Traducción profesional ante barrera lingüística",
                            "Adaptación cultural y alfabetización visual",
                            "Asentimiento en adolescentes y menores",
                            "Intervención de trabajo social y ética",
                        ],
                        "puntos": [
                            "Cuando existe barrera de idioma o uso de lengua originaria, recurre siempre que sea posible a un intérprete capacitado o mediador intercultural en lugar de depender exclusivamente de un familiar menor de edad o involucrado emocionalmente. Los errores de traducción omiten riesgos clave, distorsionan preguntas del paciente y comprometen tanto la seguridad anestésica como la validez ética del consentimiento.",
                            "Adapta el ritmo y la complejidad a la alfabetización en salud real de cada persona: los esquemas dibujados a mano en una hoja simple sobre dónde está la vesícula, el colon o la hernia multiplican la comprensión frente a discursos verbales prolongados. Evita infantilizar al adulto mayor y recuerda que las alteraciones visuales o auditivas requieren lentes, auxiliares o tipografía legible.",
                            "En pacientes pediátricos o adolescentes el consentimiento legal corresponde a padres o tutores, pero el principio ético exige buscar además el asentimiento del menor acorde a su edad y madurez cognitiva. Explicarle con honestidad apropiada qué va a sentir al dormir, si despertará con curaciones o sondas y quién estará al salir disminuye la ansiedad perioperatoria de forma notable.",
                            "Ante desacuerdos complejos —por ejemplo, rechazo de tratamiento vital en una persona con dudas sobre su capacidad decisoria o ausencia total de red familiar en un paciente dependiente— involucra tempranamente a trabajo social, dirección médica y al comité hospitalario de bioética. Ningún residente debe cargar en solitario dilemas legales ni tomar decisiones unilaterales fuera de su nivel de responsabilidad.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de comunicación clínica en cirugía: Consentimiento vs. SPIKES",
                    "columnas": ["Escenario", "Objetivo principal", "Elementos irrenunciables"],
                    "filas": [
                        ["Consentimiento electivo", "Decisión autónoma compartida", "Beneficios, riesgos frecuentes/graves, alternativas, no operar y teach-back"],
                        ["Urgencia vital sin familia", "Preservar vida o función", "Excepción legal documentada por >=2 médicos e informe posterior transparente"],
                        ["Noticias difíciles (SPIKES)", "Verdad compasiva y plan", "Privacidad, explorar percepción, bloques cortos, empatía, resumen y seguimiento"],
                        ["Complicación grave / error", "Reparación y confianza", "Hechos confirmados con el adscrito, cero culpas, plan inmediato y registro objetivo"],
                    ],
                },
                "banderas_rojas": [
                    "Recabar la firma del consentimiento informado en el área de quirófano cuando el paciente ya recibió sedación o sin espacio para preguntas.",
                    "Prometer 'cero complicaciones' o minimizar riesgos graves específicos como lesión de vía biliar, fuga anastomótica o necesidad de estoma.",
                    "Retrasar una laparotomía salvadora en urgencia vital por esperar firmas administrativas cuando procede la excepción documentada por dos médicos.",
                    "Comunicar una complicación grave o un diagnóstico oncológico en un pasillo público, de pie y con jerga técnica incomprensible.",
                ],
                "perlas": [
                    "El papel firmado no es el consentimiento informado: es la constancia de una conversación previa donde el paciente comprendió riesgos, beneficios, alternativas y consecuencias de no operarse.",
                    "La técnica de teach-back ('¿cómo le explicaría usted a su familiar qué vamos a hacer?') sustituye con enorme ventaja al ineficaz '¿tiene dudas?'.",
                    "En cirugía nunca se garantizan resultados absolutos; se garantiza diligencia técnica, seguridad perioperatoria y honestidad continua.",
                    "En el protocolo SPIKES, la percepción previa y la empatía silenciosa valen tanto como la precisión de los hechos médicos que transmites.",
                    "Ante una complicación mayor, la comunicación liderada pronto por el cirujano adscrito reduce el sufrimiento familiar y previene el deterioro irreversible de la relación clínica.",
                    "Documentar con brevedad objetiva quién estuvo presente, qué riesgos o alternativas se explicaron y qué acuerdos se tomaron respalda éticamente tanto al paciente como al equipo en cada turno.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda videoclase abordamos el consentimiento informado quirúrgico y la comunicación clínica. Operar bien exige destreza en sala, pero acompañar con claridad y empatía antes y después de la cirugía es lo que convierte la técnica en verdadera medicina.",
                "puentes": [
                    "Empecemos diferenciando el trámite administrativo del verdadero acto ético: cuáles son los tres pilares del consentimiento válido y la responsabilidad del cirujano titular.",
                    "A continuación veremos cómo explicar riesgos frecuentes y graves, beneficios y alternativas con lenguaje comprensible y comprobación activa mediante teach-back.",
                    "Luego revisaremos cómo proceder en escenarios límite: urgencias vitales sin familiar, capacidad disminuida, extensiones intraoperatorias y directrices anticipadas.",
                    "En el cuarto segmento aplicaremos el protocolo SPIKES paso a paso para entregar malas noticias con serenidad, verdad gradual y empatía real.",
                    "También aprenderemos cómo manejar la comunicación honesta tras una complicación quirúrgica mayor, siempre en coordinación directa con el médico adscrito.",
                    "Cerraremos abordando barreras de idioma, alfabetización en salud y consentimiento en poblaciones vulnerables para no dejar a ningún paciente fuera de sus decisiones.",
                ],
                "cierre": "Recuerda antes de cada firma y de cada informe familiar: siéntate, escucha primero, habla claro sin promesas irreales y asegura siempre que el paciente comprenda el plan que acuerdan juntos.",
            },
            "tarjetas": [
                card("¿Cuáles son los tres pilares bioéticos que hacen válido un consentimiento informado quirúrgico?", "Capacidad de decisión del paciente, revelación suficiente y comprensible de la información, y voluntariedad libre de coacción."),
                card("¿Por qué un formulario firmado en el pasillo de quirófano tras recibir sedación no es éticamente válido?", "Porque compromete la capacidad cognitiva, impide reflexionar o hacer preguntas y reduce un diálogo autónomo a un mero trámite."),
                card("¿Qué cuatro ejes temáticos deben explicarse durante el diálogo de consentimiento informado quirúrgico?", "Indicación y beneficios esperados, riesgos frecuentes y graves específicos, alternativas disponibles (incluyendo no operar) y recuperación esperada."),
                card("¿En qué consiste la técnica de teach-back aplicada al consentimiento informado quirúrgico?", "Pedir al paciente que explique con sus propias palabras qué procedimiento se realizará, su objetivo y sus riesgos principales para verificar comprensión real."),
                card("¿Cuándo procede actuar sin consentimiento previo firmado en una urgencia quirúrgica vital?", "Cuando existe riesgo inminente de muerte o daño irreversible en un paciente incapacitado sin representante legal disponible, documentado por al menos dos médicos."),
                card("¿Qué significa la sigla SPIKES en la entrega de noticias difíciles a pacientes y familiares?", "Setting (entorno), Perception (percepción), Invitation (invitación), Knowledge (conocimiento), Empathy (empatía) y Summary/Strategy (resumen y plan)."),
                card("En el protocolo SPIKES, ¿por qué se explora la 'Percepción' antes de entregar el diagnóstico quirúrgico?", "Permite conocer qué sabe, entiende o teme la familia y adaptar el ritmo y lenguaje para evitar brechas bruscas de comprensión."),
                card("¿Cuál es la regla respecto a prometer resultados quirúrgicos durante el consentimiento informado?", "Nunca se garantizan resultados ni 'cero complicaciones'; se explican tasas realistas, medidas de seguridad del equipo y plan ante contingencias."),
                card("¿Por qué conviene incluir la autorización de contingencias previsibles en el consentimiento quirúrgico?", "Permite resolver hallazgos esperables (conversión a cirugía abierta, resección intestinal o estoma) sin exponer al paciente a una segunda operación evitable."),
                card("¿Quién debe liderar formalmente la comunicación inicial con la familia ante una complicación grave o evento adverso?", "El cirujano adscrito titular, idealmente con apoyo institucional; el residente participa sin emitir especulaciones ni culpas."),
                card("¿Cómo se maneja éticamente el rechazo a un procedimiento en un paciente adulto plenamente competente?", "Confirmando su capacidad, asegurando que comprende riesgos y consecuencias de no operarse, respetando su decisión y documentándola claramente en el expediente."),
                card("Ante una barrera de idioma importante, ¿cuál es el recurso ideal para recabar el consentimiento informado?", "Un intérprete profesional o mediador intercultural capacitado, evitando depender exclusivamente de familiares menores o involucrados emocionalmente."),
            ],
            "preguntas": [
                preg(
                    "Antes de iniciar una plastia umbilical electiva, el cirujano verifica que el paciente ya recibió midazolam en preanestesia y pide al R1 'que le saque rápido la firma del consentimiento'. ¿Qué principio se vulnera?",
                    [
                        "Únicamente una formalidad administrativa sin relevancia clínica",
                        "La validez ética del consentimiento, pues la sedación compromete la capacidad y no existió diálogo ni tiempo para preguntar",
                        "El principio de confidencialidad de los datos personales del expediente",
                        "La obligación de utilizar un intérprete bilingüe certificado",
                    ],
                    1,
                    "La sedación altera la capacidad decisoria; el consentimiento debe obtenerse antes, tras una conversación comprensible y voluntaria.",
                ),
                preg(
                    "¿Cuál de las siguientes preguntas utiliza correctamente la técnica de teach-back para confirmar comprensión antes de una colectomía?",
                    [
                        "'¿Me entendió todo perfectamente, verdad?'",
                        "'¿No tiene ninguna duda sobre lo que acabo de decirle?'",
                        "'Para asegurarme de haberme explicado bien, ¿cómo le contaría a su esposa qué vamos a operar y cuál es el riesgo principal?'",
                        "'¿Ya leyó usted las dos páginas completas del contrato antes de firmar?'",
                    ],
                    2,
                    "El teach-back solicita que el paciente reformule el mensaje con sus propias palabras, revelando malentendidos reales de manera respetuosa.",
                ),
                preg(
                    "Un paciente inconsciente llega con choque hemorrágico refractario por herida abdominal por arma de fuego y sin ningún familiar localizable. ¿Cuál es la conducta ético-legal correcta?",
                    [
                        "Esperar hasta localizar a un familiar directo antes de ingresarlo a quirófano",
                        "Ingresarlo de inmediato a cirugía salvadora documentando la urgencia vital con firma de al menos dos médicos",
                        "Solicitar que el camillero firme como representante legal del paciente",
                        "Mantenerlo únicamente en observación hasta que recupere conciencia para decidir",
                    ],
                    1,
                    "Bajo la excepción de urgencia vital inminente, se interviene de inmediato para salvar la vida dejando respaldo escrito de al menos dos médicos.",
                ),
                preg(
                    "Durante una conversación SPIKES para comunicar una recurrencia oncológica irresecable, la hija del paciente comienza a llorar en silencio. ¿Cuál es la respuesta más apropiada en la fase E (Empathy)?",
                    [
                        "Continuar inmediatamente enumerando estadísticas de supervivencia para no perder tiempo",
                        "Hacer una pausa silenciosa respetuosa, validar su emoción y ofrecer apoyo antes de pasar al plan de cuidados",
                        "Decirle que no debe llorar porque eso pone nervioso a su familiar",
                        "Retirarse de la sala inmediatamente para evitar incomodidad emocional",
                    ],
                    1,
                    "En la fase de empatía, validar las emociones con calma y silencio compasivo permite que la familia procese el impacto antes de recibir el plan.",
                ),
                preg(
                    "Al explicar riesgos en el consentimiento para una funduplicatura laparoscópica, ¿qué combinación refleja una revelación adecuada?",
                    [
                        "Mencionar únicamente riesgos triviales para no asustar al paciente antes de operar",
                        "Leer en voz alta un párrafo incomprensible con términos latinos sin explicar su significado",
                        "Explicar complicaciones frecuentes menores, riesgos graves específicos (disfagia, perforación, conversión), alternativas médicas y qué ocurriría sin operar",
                        "Indicar que como el procedimiento es laparoscópico no existen riesgos significativos",
                    ],
                    2,
                    "La revelación suficiente abarca beneficios, riesgos frecuentes y graves específicos, alternativas reales y pronóstico sin cirugía.",
                ),
                preg(
                    "Tras una colecistectomía se identifica una lesión térmica de vía biliar que requerirá derivación y manejo especializado. ¿Cuál conducta comunicativa es correcta?",
                    [
                        "Evitar mencionarlo a la familia y decir únicamente que la cirugía 'se alargó un poco'",
                        "Señalar públicamente al residente menor como único responsable frente a los familiares",
                        "Informar de forma pronta, honesta y empática encabezada por el adscrito, explicando hechos confirmados y el plan de reparación",
                        "Esperar hasta el momento del alta para mencionarlo brevemente en la receta",
                    ],
                    2,
                    "La transparencia oportuna encabezada por el titular, enfocada en hechos y plan de atención sin culpas, preserva la confianza y seguridad ética.",
                ),
                preg(
                    "Según los principios del American College of Surgeons sobre transparencia en hospitales escuela, ¿qué debe saber el paciente respecto al equipo quirúrgico?",
                    [
                        "Nada sobre la participación de residentes para no generar desconfianza",
                        "Quién es el cirujano titular responsable y que los residentes participarán de manera supervisada acorde a su nivel",
                        "Únicamente el nombre del anestesiólogo y el circulante",
                        "Solo los títulos académicos de los médicos si ocurriera una complicación",
                    ],
                    1,
                    "El paciente tiene derecho a conocer quién dirige su operación y el rol supervisado de los médicos en formación.",
                ),
                preg(
                    "Una paciente adulta lúcida y sin deterioro cognitivo rechaza una amputación supracondílea recomendada por isquemia irreversible tras escuchar riesgos, alternativas y riesgo de sepsis mortal. ¿Cuál es la postura ética correcta?",
                    [
                        "Operarla de todos modos sin su permiso porque el médico conoce mejor su bien",
                        "Confirmar plena capacidad, reforzar información sin coacción, explorar motivos y respetar su rechazo documentándolo en el expediente",
                        "Darla de alta inmediatamente sin analgesia ni cuidados paliativos como sanción",
                        "Pedir a un vecino que firme el consentimiento por encima de la voluntad de la paciente",
                    ],
                    1,
                    "Un adulto con plena capacidad conserva el derecho de rechazar una intervención incluso vital; debe documentarse exhaustivamente y ofrecer soporte.",
                ),
            ],
            "caso": {
                "titulo": "Consentimiento en urgencias y hallazgo inesperado en quirófano",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 23:40 h valoras a un hombre de 62 años alerta y orientado con peritonitis por sospecha de úlcera perforada o diverticulitis complicada. Requiere laparotomía urgente. El camillero ya espera en la puerta para bajarlo a sala. ¿Cómo manejas el consentimiento informado?",
                        "opciones": [
                            {
                                "t": "Tomarte unos minutos a la cabecera para explicar diagnóstico, beneficio, riesgos graves (infección, fuga, posible estoma, conversión, muerte), alternativas, aplicar teach-back y firmar con testigos",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente equilibrio entre urgencia clínica y respeto ético: incluiste contingencias reales (posible estoma) y verificaste comprensión antes de bajar.",
                            },
                            {
                                "t": "Pedirle que firme de inmediato un formato en blanco sin leerlo porque el camillero ya está esperando",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inaceptable: un paciente alerta y capaz merece información clara sobre riesgos y contingencias antes de ingresar a quirófano.",
                            },
                            {
                                "t": "Asegurarle que la operación es de rutina y que no existe ningún riesgo de complicaciones graves ni de requerir bolsa intestinal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error ético: omitir la posibilidad de estoma en una peritonitis grave vulnera la autonomía y destruye la confianza si resulta necesario.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "En la laparotomía encuentran diverticulitis perforada Hinchey IV con peritonitis fecal; el adscrito realiza resección de sigmoides y colostomía tipo Hartmann. Ahora sales junto con el adscrito a informar a la esposa, quien cree que solo iban a 'lavar el estómago'. ¿Cuál es la mejor apertura siguiendo SPIKES?",
                        "opciones": [
                            {
                                "t": "Decirle rápido en el pasillo 'le hicimos un Hartmann por Hinchey IV fecal, mañana lo vemos' y regresar a piso",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error: lugar sin privacidad, jerga técnica incomprensible y ausencia total de exploración emocional o empatía.",
                            },
                            {
                                "t": "Entrar a un área privada, sentarse, explorar primero qué comprendía antes de entrar a sala y usar una frase de transición suave antes de explicar en lenguaje simple qué hallaron y por qué fue necesaria la colostomía",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Aplicación impecable de Setting, Perception, Invitation y Knowledge: reduces el choque informativo y preparas el terreno para la empatía.",
                            },
                            {
                                "t": "Omitir que salió con colostomía para que descanse tranquila y decirle que se entere mañana al verlo en cama",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: ocultar una modificación corporal mayor prolonga el daño emocional y rompe de inmediato la credibilidad del equipo quirúrgico.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "La esposa se quiebra en llanto preocupada por cómo cuidará la colostomía y si su esposo podrá vivir con ella. ¿Cómo cierras la conversación (Empathy + Summary/Strategy)?",
                        "opciones": [
                            {
                                "t": "Minimizar su miedo diciendo 'hay cosas peores, no exagere, todas las enfermeras saben cambiar eso'",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Respuesta invalidante: aumenta la sensación de soledad y obstaculiza la futura colaboración en los cuidados del estoma.",
                            },
                            {
                                "t": "Respetar un breve silencio empático, validar su temor, explicar que la colostomía salvó la vida y que contará con capacitación de estomaterapia, y resumir el plan de las próximas 24 horas y la siguiente hora de informe",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Cierre ejemplar: uniste compasión genuina con información clara, esperanza realista y continuidad definida del equipo quirúrgico.",
                            },
                            {
                                "t": "Prometerle con absoluta certeza que en exactamente tres meses se reconectará sin ningún riesgo adicional",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Promesa imprudente: la posibilidad y fecha de reversión dependen de la recuperación, patología y riesgo quirúrgico futuro.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Conversación clínica completada con excelencia. Integraste consentimiento informado riguroso, autorización de contingencias y el protocolo SPIKES completo con una familia en crisis.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACS — Statements on Principles (consentimiento informado y transparencia del equipo)", "anio": 2023, "url": "https://www.facs.org/for-medical-professionals/about-acs/statements/statement-on-principles/"},
                {"nombre": "Baile WF et al. — SPIKES: A Six-Step Protocol for Delivering Bad News (The Oncologist)", "anio": 2000, "url": "https://pubmed.ncbi.nlm.nih.gov/10964998/"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5272787&fecha=15/10/2012"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b7-equipo-sbar-ipass",
            "numero": 3,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Trabajo en equipo y entrega de guardia estructurada",
            "subtitulo": "Protocolos SBAR e I-PASS, comunicación en quirófano en bucle cerrado, lista OMS y prevención de errores por fatiga",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Entrega de guardia estructurada SBAR/I-PASS, comunicación en bucle cerrado en quirófano y estrategias contra la fatiga",
            "preguntaInicial": "A las 7:00 a. m., tras 24 horas de guardia, entregas a un compañero tres pacientes operados durante la madrugada solo diciendo 'pendiente BH y vigilar drenaje'. Cuatro horas después, uno desarrolla choque hemorrágico no anticipado. ¿Cómo habrían evitado I-PASS y SBAR esa cadena de error?",
            "resumen": {
                "intro": "La inmensa mayoría de los eventos centinela en hospitales modernos no nace de ignorancia anatómica aislada, sino de fallas de comunicación durante las transiciones de turno y el trabajo bajo presión en quirófano. Como residente de primer año, eres el nodo operativo que enlaza enfermería, anestesia, urgencias, estudios de imagen y médicos adscritos. Dominar herramientas estandarizadas como SBAR para escalaciones urgentes, I-PASS para entregas de guardia, la comunicación en bucle cerrado en sala y las estrategias de mitigación de fatiga reduce directamente la mortalidad evitable y multiplica la confiabilidad de todo el servicio.",
                "secciones": [
                    {
                        "titulo": "Por qué fallan las transiciones de guardia y la ciencia detrás de SBAR e I-PASS",
                        "rotulos": [
                            "Vulnerabilidad en cambios de turno",
                            "Evidencia clínica del estudio I-PASS",
                            "Estandarización frente a memoria oral",
                            "Condiciones físicas de una buena entrega",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Análisis de riesgos y barreras de seguridad del paciente para prevenir fallas en las transiciones clínicas quirúrgicas.",
                        ),
                        "puntos": [
                            "Cada cambio de turno representa un momento crítico en que se transfiere simultáneamente responsabilidad clínica, contexto implícito y tareas pendientes. Sin estructura compartida, quien entrega asume que el receptor intuye qué paciente es más grave, y quien recibe pierde detalles sutiles como un cambio en el gasto del drenaje o una reserva pendiente de sangre.",
                            "La evidencia multicéntrica demuestra el impacto tangible de estandarizar el pase: en el estudio prospectivo I-PASS publicado en The New England Journal of Medicine, implantar un paquete estructurado de entrega escrita y verbal junto con capacitación redujo 23 % los errores médicos totales y 30 % los eventos adversos prevenibles, sin incrementar el tiempo dedicado al cambio de guardia.",
                            "La memoria humana bajo estrés omite con facilidad datos numéricos y fechas, sobre todo al final de una guardia nocturna. Combinar un resumen escrito actualizado con una exposición verbal concisa crea redundancia de seguridad: si el residente entrante tiene dudas a las tres de la tarde, no depende de recordar una frase fugaz de la mañana.",
                            "Una entrega segura exige proteger el ambiente: lugar tranquilo alejado de pasillos ruidosos, interrupciones mínimas salvo emergencias reales, presencia puntual de ambos turnos, acceso simultáneo al expediente o lista electrónica de pendientes y un orden consistente que empiece siempre por los pacientes inestables o de mayor riesgo de deterioro inmediato.",
                        ],
                    },
                    {
                        "titulo": "Protocolo SBAR: comunicación precisa en llamadas urgentes y deterioro agudo",
                        "rotulos": [
                            "S: Situación inmediata y concreta",
                            "B: Antecedentes quirúrgicos pertinentes",
                            "A: Evaluación clínica y gravedad",
                            "R: Recomendación con plazo claro",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-sbar-ipass",
                            "Esquema operativo SBAR para escalaciones urgentes, I-PASS para entregas de guardia y comunicación segura en quirófano.",
                        ),
                        "puntos": [
                            "SBAR (Situación, Background o antecedentes, Assessment o evaluación, Recomendación) es el lenguaje universal para avisar a un adscrito, anestesiólogo o intensivista sobre un cambio agudo. En la S (Situación) preséntate por nombre y grado, identifica paciente y cama, y expone en una sola oración el motivo urgente con el signo vital más alterado (por ejemplo, 'taquicardia de 128 lpm y TA de 86/50 mmHg' con saturación reciente).",
                            "En la B (Antecedentes) selecciona únicamente los hechos necesarios para interpretar el problema actual: diagnóstico principal, cirugía efectuada y hora exacta, sangrado o hallazgos relevantes, alergias, anticoagulación y cambios recientes en la evolución o en los últimos laboratorios. Evita leer cronológicamente toda la nota de ingreso cuando el paciente está deteriorándose y cada minuto de demora compromete la perfusión orgánica.",
                            "En la A (Evaluación) demuestra criterio clínico sintetizando lo que piensas que está ocurriendo y la gravedad real: 'sospecho sangrado posoperatorio activo en lecho quirúrgico versus fuga anastomótica temprana; el gasto del drenaje pasó de seroso a hemático con 250 mL en la última hora y el paciente está hipotenso'. Declarar tu juicio con franqueza ayuda al adscrito a priorizar la respuesta de urgencia.",
                            "En la R (Recomendación) formula explícitamente qué necesitas y en qué marco temporal: 'solicito que acuda a valorar al paciente de inmediato y autorice biometría urgente, cruce de dos paquetes globulares y posible reingreso a quirófano; mientras tanto inicio cristaloides y monitorización continua'. Al colgar, repite la indicación acordada para confirmar que no existan malentendidos ni retrasos ocultos en enfermería.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 3:15 a. m. enfermería te avisa que un paciente operado hace 6 horas de tiroidectomía total tiene aumento brusco de volumen cervical, estridor y ansiedad. Redacta mentalmente tu llamada SBAR al cirujano adscrito.",
                            "respuesta": "S: Soy el R1; en cama 14 el paciente posoperado de tiroidectomía presenta hematoma cervical expansivo con estridor agudo y SpO2 90 %. B: Se operó hace 6 h por bocio multinodular sin coagulopatía conocida. A: Sospecho compromiso crítico inminente de vía aérea por hematoma a tensión. R: Necesito su presencia inmediata y aviso a anestesia; voy abriendo sutura de herida a la cabecera si empeora la obstrucción.",
                        },
                    },
                    {
                        "titulo": "Protocolo I-PASS aplicado al pase de guardia en Cirugía General",
                        "rotulos": [
                            "I y P: Gravedad y resumen clínico",
                            "A: Lista de acciones con responsable",
                            "S: Conciencia situacional ('si pasa X')",
                            "S: Síntesis verbal por el receptor",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-sbar-ipass",
                            "Integración de los cinco pasos del protocolo I-PASS para entregas de guardia quirúrgicas sin omisiones críticas.",
                        ),
                        "puntos": [
                            "La letra I (Illness severity) etiqueta de entrada a cada paciente como 'estable', 'observación vigilante' (watcher) o 'inestable'. Así, en diez segundos el turno entrante ajusta su nivel de alerta antes de escuchar el detalle clínico. La letra P (Patient summary) condensa diagnóstico, cirugía y día posoperatorio, trayectoria reciente, accesos o drenajes vigentes y situación basal clave en tres o cuatro líneas precisas.",
                            "La letra A (Action list) transforma las tareas vagas en compromisos concretos con dueño y plazo: en vez de 'pendiente laboratorios', escribe 'revisar biometría y lactato a las 10:00 h; si hemoglobina <7 g/dL, transfundir un paquete globular y avisar al R2'. Separar tareas completadas de pendientes reales evita duplicar dosis, repetir punciones innecesarias o pasar por alto estudios críticos.",
                            "La primera S (Situation awareness and contingency planning) es el elemento más poderoso de I-PASS y el más olvidado en guardias cansadas. Declara escenarios explícitos de 'qué hacer si ocurre X': 'si la diuresis cae debajo de 0.5 mL/kg/h durante dos horas seguidas o el drenaje supera 100 mL/h hemático, repetir gasometría, avisar de inmediato al adscrito y activar sala de urgencias'.",
                            "La segunda S (Synthesis by receiver) consiste en el cierre activo por parte de quien recibe la guardia: resume brevemente en sus propias palabras la prioridad principal, los planes de contingencia y las preguntas pendientes. Esta lectura de retorno (read-back) detecta omisiones, corrige suposiciones erróneas y convierte la entrega en una responsabilidad verdaderamente compartida entre ambos residentes y el equipo completo.",
                        ],
                    },
                    {
                        "titulo": "Comunicación en quirófano, lista OMS y bucle cerrado (TeamSTEPPS)",
                        "rotulos": [
                            "Las tres pausas de la lista OMS",
                            "Órdenes en bucle cerrado (closed-loop)",
                            "Asertividad respetuosa ante riesgo",
                            "Briefing previo y debriefing posterior",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Barreras de comunicación en equipo dentro de quirófano alineadas con TeamSTEPPS y la lista de verificación quirúrgica OMS.",
                        ),
                        "puntos": [
                            "La lista de verificación de cirugía segura de la OMS estructura tres momentos no negociables: entrada (antes de la inducción anestésica), pausa quirúrgica o time-out (antes de la incisión, confirmando identidad, sitio marcado, procedimiento, profilaxis antibiótica y riesgos previstos) y salida o sign-out (antes de abandonar la sala, verificando conteo completo, etiquetado de patología y plan posoperatorio para recuperación o terapia intensiva).",
                            "En momentos críticos dentro de sala utiliza comunicación en bucle cerrado (closed-loop): la orden se emite nombrando a la persona ('enfermera Ana, por favor pase 500 mL de salina tibia'), el receptor la repite en voz alta para confirmar ('entendido, pasando 500 mL de salina tibia') y el emisor valida el cierre. Esto elimina errores graves por instrucciones ambiguas lanzadas al aire durante hemorragias.",
                            "Fomenta la asertividad respetuosa cuando detectes un riesgo potencial —una posible violación de esterilidad, lateralidad dudosa o un paso omitido en la profilaxis— usando una escalera gradual como la regla CUS de TeamSTEPPS: 'estoy Preocupado (Concerned)', 'me siento Incómodo (Uncomfortable)' y 'esta es una cuestión de Seguridad (Safety issue)', que faculta a cualquier integrante a detener el proceso hasta resolver la duda.",
                            "Un briefing de sesenta segundos antes de comenzar (rol de cada miembro, material especial esperado, pérdida sanguínea previsible y necesidad eventual de hemoderivados) y un debriefing breve al terminar (qué funcionó bien y qué falla de equipo o insumo debe corregirse para el siguiente caso) consolidan la conciencia situacional compartida y mejoran continuamente la eficiencia, puntualidad y armonía del quirófano.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el time-out de una colecistectomía observas que la profilaxis antibiótica aún no se ha administrado y el adscrito pide el bisturí. ¿Cómo intervienes aplicando seguridad del paciente y el marco CUS?",
                            "respuesta": "Hablas con voz clara y respetuosa: 'Disculpe doctor, me preocupa la seguridad del paciente: aún no completamos la profilaxis antibiótica preincisión y la pausa OMS no ha concluido. ¿Podemos administrar el antibiótico antes de incidir?'",
                        },
                    },
                    {
                        "titulo": "Neurobiología de la fatiga y estrategias prácticas para prevenir errores",
                        "rotulos": [
                            "Efecto de la privación de sueño",
                            "Cargas cognitivas y sesgo de túnel",
                            "Listas físicas y doble verificación",
                            "Escalamiento oportuno sin falsa heroína",
                        ],
                        "puntos": [
                            "La privación aguda de sueño deteriora la velocidad de reacción, la memoria de trabajo, la atención sostenida y el juicio moral de manera comparable a la intoxicación etílica leve: permanecer dieciocho a veinticuatro horas despierto equivale aproximadamente a 0.05–0.10 % de alcohol en sangre. Negar ese efecto no aumenta tu fortaleza, solo eleva el riesgo de cometer un error grave.",
                            "La fatiga induce visión de túnel, hace que aceptes sin cuestionar el primer diagnóstico plausible (cierre prematuro), favorece errores aritméticos en dosis por peso y erosiona la empatía con pacientes y colegas. Reconocer tus propias señales de alarma —releer la misma línea tres veces, irritabilidad súbita o dudas con cálculos habituales— es una competencia clínica de primer orden.",
                            "Contrarresta la fatiga con herramientas externas en lugar de confiar en la fuerza de voluntad: usa listas escritas para pendientes nocturnos, aplica doble verificación independiente antes de indicar fármacos de alto riesgo (insulina, potasio, heparina, opioides), consulta calculadoras verificadas para dosis pediátricas o renales y solicita una segunda revisión antes de cerrar el expediente de un paciente complejo.",
                            "Abandona la cultura obsoleta de la 'falsa heroína' que premia no pedir ayuda aunque estés agotado. En cirugía, la seguridad del paciente exige escalar decisiones de alto impacto al residente mayor o al adscrito cuando la complejidad o el cansancio superan tu margen seguro, y aprovechar responsablemente las ventanas de descanso y recuperación posguardia asignadas.",
                        ],
                    },
                    {
                        "titulo": "Resolución constructiva de conflictos interprofesionales y liderazgo del R1",
                        "rotulos": [
                            "Enfoque en el paciente y en hechos",
                            "Escucha activa con enfermería y pares",
                            "Jerarquía sana sin autoritarismo",
                            "Retroalimentación privada y constructiva",
                        ],
                        "puntos": [
                            "Las fricciones entre Cirugía, Urgencias, Medicina Interna o Enfermería suelen nacer de objetivos desalineados, escasez de camas o mensajes ambiguos bajo presión. Cuando surja un desacuerdo, reencuadra la conversación en los hechos objetivos del paciente y en la pregunta compartida '¿qué es lo más seguro ahora mismo?' en lugar de defender el orgullo del servicio.",
                            "Enfermería pasa más horas junto al paciente que cualquier médico: escuchar con atención una inquietud aparentemente sutil ('no me gusta cómo se ve este paciente aunque sus signos sigan normales') detecta deterioros horas antes de que colapsen las cifras vitales. Responder con gratitud y verificación a la cabecera construye una alianza protectora insustituible.",
                            "Una jerarquía médica sana ofrece claridad de mando durante una crisis sin silenciar las observaciones de seguridad de quienes ocupan rangos menores. Como R1, ejerce un micro-liderazgo confiable cumpliendo compromisos a tiempo, avisando con honestidad cuando no pudiste completar una tarea y tratando con el mismo respeto a internos, estudiantes, camilleros e instrumentistas.",
                            "Si debes corregir un error o expresar una molestia hacia un compañero, aplica la regla clásica de elogiar en público y corregir en privado, describiendo conductas concretas y su impacto clínico en lugar de etiquetas personales. Resolver tensiones tempranamente evita hostilidades crónicas que fragmentan la comunicación y degradan directamente la calidad del cuidado quirúrgico.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas estructuradas de comunicación en Cirugía General",
                    "columnas": ["Herramienta", "Cuándo se utiliza", "Estructura clave"],
                    "filas": [
                        ["SBAR", "Llamadas urgentes y deterioro agudo", "Situación · Antecedentes · Evaluación · Recomendación con plazo"],
                        ["I-PASS", "Entrega formal de guardia entre turnos", "Gravedad · Resumen · Acciones · Contingencia ('si pasa X') · Read-back"],
                        ["Lista OMS", "Tres pausas obligatorias en quirófano", "Entrada · Time-out preincisión · Sign-out posoperatorio"],
                        ["Bucle cerrado + CUS", "Órdenes críticas y freno de seguridad", "Nombrar -> repetir -> confirmar; Preocupado / Incómodo / Seguridad"],
                    ],
                },
                "banderas_rojas": [
                    "Entregar un turno quirúrgico únicamente de memoria verbal sin lista escrita ni planes de contingencia ('si pasa X, hacer Y').",
                    "Omitir el read-back (síntesis de retorno) al recibir pacientes inestables o indicaciones telefónicas de alto riesgo.",
                    "Iniciar una incisión quirúrgica antes de completar el time-out de la OMS o sin confirmar profilaxis antibiótica y lateralidad.",
                    "Calcular dosis de fármacos de alto riesgo en la madrugada tras >20 horas sin dormir sin doble verificación ni calculadora.",
                ],
                "perlas": [
                    "En una entrega de guardia quirúrgica, la frase 'si pasa X, hacer Y' (contingencia de I-PASS) vale más que diez párrafos de antecedentes antiguos.",
                    "El protocolo SBAR transforma una llamada confusa y reactiva en una solicitud clínica ejecutiva con recomendación y tiempo concretos.",
                    "El estudio I-PASS demostró una reducción de 23 % en errores médicos y 30 % en eventos adversos prevenibles mediante estructura y read-back.",
                    "En quirófano, una orden lanzada al aire sin destinatario nominal ni confirmación en bucle cerrado es una orden que nadie ejecutó con certeza.",
                    "La fatiga de 24 horas deteriora el desempeño cognitivo de forma similar a una intoxicación etílica leve: las listas escritas y la doble verificación te protegen a ti y a tus pacientes.",
                    "Escuchar con humildad las alertas clínicas de enfermería e internos detecta deterioros tempranos horas antes del colapso hemodinámico y fortalece una cultura hospitalaria verdaderamente confiable.",
                ],
            },
            "guion": {
                "entrada": "La cirugía moderna es un deporte de equipo de altísima precisión. En esta tercera videoclase aprenderás a blindar tus guardias y tus turnos en quirófano usando SBAR, I-PASS, la lista OMS, comunicación en bucle cerrado y prevención activa de errores por fatiga.",
                "puentes": [
                    "Empecemos entendiendo por qué las transiciones de turno son el punto más frágil del hospital y qué evidencia respalda estandarizar nuestras entregas.",
                    "Ahora practiquemos la estructura SBAR para llamadas urgentes, donde cada segundo exige claridad, juicio clínico y una recomendación concreta.",
                    "A continuación desglosaremos el protocolo I-PASS paso a paso para convertir tu pase de guardia quirúrgico en un blindaje sin omisiones ni sorpresas.",
                    "Pasemos al interior del quirófano: las tres pausas de la OMS, la comunicación en bucle cerrado y el uso respetuoso de la regla CUS para frenar riesgos.",
                    "Luego miraremos de frente un enemigo silencioso de todo R1: la neurobiología de la fatiga y las barreras prácticas para evitar errores en la madrugada.",
                    "Y cerraremos con liderazgo cotidiano y resolución constructiva de conflictos interprofesionales, recordando siempre poner al paciente al centro.",
                ],
                "cierre": "Cuando entregas una guardia clara, hablas en bucle cerrado y pides apoyo a tiempo, elevas el estándar de seguridad de todo tu servicio. Convierte SBAR e I-PASS en tus reflejos diarios.",
            },
            "tarjetas": [
                card("¿Qué porcentajes de reducción demostró el estudio I-PASS (NEJM 2014) en errores y eventos adversos?", "23 % menos errores médicos totales y 30 % menos eventos adversos prevenibles sin alargar la duración del cambio de guardia."),
                card("¿Qué significan las cuatro letras del protocolo SBAR para escalaciones urgentes?", "Situation (situación actual), Background (antecedentes relevantes), Assessment (evaluación clínica) y Recommendation (recomendación con plazo)."),
                card("¿En qué componente de SBAR expresas tu sospecha clínica principal sobre lo que ocurre con el paciente?", "En la A (Assessment o evaluación), integrando signos vitales, hallazgos recientes y nivel de gravedad percibido."),
                card("¿Qué significan las cinco letras del protocolo I-PASS para entrega de guardia?", "Illness severity (gravedad), Patient summary (resumen), Action list (pendientes), Situation awareness (contingencias) y Synthesis by receiver (read-back)."),
                card("¿Qué tres categorías clasifica la letra 'I' (Illness severity) en el pase I-PASS?", "Paciente estable, paciente en vigilancia estrecha ('watcher') o paciente inestable de atención inmediata."),
                card("¿Cuál es la utilidad exacta de la 'Situation awareness' en I-PASS durante una guardia quirúrgica?", "Establecer planes explícitos de contingencia ('si ocurre X, entonces hacer Y') para acelerar decisiones en caso de deterioro."),
                card("¿Qué es el 'read-back' o síntesis por el receptor al finalizar una entrega I-PASS?", "Que el residente entrante resuma en sus propias palabras la gravedad, los pendientes y las contingencias para detectar malentendidos u omisiones."),
                card("¿Cuáles son las tres fases obligatorias de la lista de verificación de cirugía segura de la OMS?", "Entrada (antes de inducción), pausa quirúrgica o time-out (antes de incisión) y salida o sign-out (antes de salir de quirófano)."),
                card("¿Cómo funciona la comunicación en bucle cerrado (closed-loop) dentro del quirófano?", "El emisor nombra a una persona concreta al dar la orden, el receptor la repite para confirmar y el emisor valida el cierre o la ejecución."),
                card("¿Qué significa la herramienta de asertividad CUS de AHRQ TeamSTEPPS?", "Concerned (estoy preocupado), Uncomfortable (me siento incómodo) y Safety issue (esta es una cuestión de seguridad del paciente)."),
                card("¿A qué equivale cognitivamente permanecer despierto entre 18 y 24 horas continuas en guardia?", "A un deterioro de atención, reacción y juicio similar a tener entre 0.05 y 0.10 % de alcohol en sangre."),
                card("¿Cuál es la medida de seguridad más eficaz al indicar fármacos de alto riesgo durante la madrugada?", "Doble verificación independiente y uso de listas escritas o calculadoras validadas en lugar de confiar únicamente en la memoria cansada."),
            ],
            "preguntas": [
                preg(
                    "A las 2:00 a. m. el paciente posoperado de colectomía desciende su tensión arterial a 84/48 mmHg y su drenaje cambia a hemático. ¿Cuál llamada al cirujano adscrito aplica correctamente el protocolo SBAR?",
                    [
                        "'Doctor, disculpe la hora, el señor de la cama 8 no se ve bien, ¿quiere que le haga algo?'",
                        "'Soy el R1; cama 8 posoperado hace 5 h de hemicolectomía está con TA 84/48 y FC 126 lpm. Tiene 300 mL hemáticos en drenaje. Sospecho hemorragia activa intraabdominal; solicito su valoración inmediata, cruce de sangre y preparar sala'",
                        "'Le voy a leer desde el principio la historia clínica de hace seis meses porque la presión bajó hace rato'",
                        "'Ya le puse un litro de solución y luego le aviso en dos horas cómo amaneció'",
                    ],
                    1,
                    "Identifica situación aguda con cifras, antecedentes quirúrgicos mínimos, evaluación clínica concreta y recomendación específica con urgencia clara.",
                ),
                preg(
                    "Durante la entrega de guardia matutina utilizando I-PASS, ¿qué elemento evita que un residente entrante pierda tiempo o se sorprenda ante el deterioro súbito de un paciente?",
                    [
                        "Omitir los datos de gravedad para que el nuevo residente saque sus propias conclusiones",
                        "Clasificar la gravedad (Illness severity) e incluir planes de contingencia explícitos ('si pasa X, hacer Y')",
                        "Hablar lo más rápido posible de pie en el pasillo frente a los familiares",
                        "Usar únicamente la frase 'pendiente laboratorios y vigilar evolución'",
                    ],
                    1,
                    "La gravedad inicial prioriza recursos y la conciencia situacional (contingencias) guía una respuesta rápida ante deterioro.",
                ),
                preg(
                    "¿Cuál es el propósito del paso final de 'Synthesis by receiver' (read-back) en el protocolo I-PASS?",
                    [
                        "Evitar que el residente saliente tenga que escribir notas en el expediente",
                        "Asegurar que quien recibe comprendió correctamente prioridades, pendientes y planes de contingencia mediante repetición breve",
                        "Evaluar la velocidad de escritura taquigráfica del residente entrante",
                        "Sustituir la necesidad de visitar físicamente a los pacientes inestables",
                    ],
                    1,
                    "El read-back cierra el ciclo comunicativo y permite corregir omisiones o suposiciones erróneas antes de que el turno saliente se retire.",
                ),
                preg(
                    "En quirófano, durante una urgencia hemorrágica, el cirujano dice en voz alta: '¡Necesito sangre y un paquete de gasas ya!'. ¿Cómo se optimiza esta orden con comunicación en bucle cerrado?",
                    [
                        "Repitiendo el grito más fuerte sin mirar a nadie en particular",
                        "Nombrando a cada responsable ('Enfermera Laura, prepare gasas; Dr. Pérez, active banco de sangre') y esperando confirmación verbal repetida",
                        "Esperando en silencio a que alguien decida voluntariamente qué hacer",
                        "Anotando la orden en un papel para comentarla durante el sign-out",
                    ],
                    1,
                    "Asignar nominalmente la orden y recibir confirmación verbal evita la difusión de responsabilidad y acelera la respuesta crítica.",
                ),
                preg(
                    "Según la lista de verificación de cirugía segura de la OMS, ¿en qué momento exacto debe confirmarse la profilaxis antibiótica, el sitio quirúrgico y los riesgos previstos por todo el equipo?",
                    [
                        "En la consulta externa dos meses antes del procedimiento",
                        "Durante la pausa quirúrgica (time-out) justo antes de realizar la incisión cutánea",
                        "Mientras el paciente se recupera en su domicilio una semana después",
                        "Al finalizar el cierre de la piel dentro del sign-out",
                    ],
                    1,
                    "El time-out previo a la incisión reúne a cirujano, anestesia y enfermería para confirmar identidad, sitio, procedimiento, antibiótico y riesgos.",
                ),
                preg(
                    "Eres R1 y observas que un compañero está a punto de contaminar la mesa estéril antes de entregar una prótesis vascular, pero no se ha percatado. Aplicando el marco CUS de TeamSTEPPS, ¿cuál intervención es adecuada?",
                    [
                        "Guardar silencio para evitar contradecir a un colega con más experiencia",
                        "Reírte frente a todo el equipo para evidenciar su descuido",
                        "Decir con firmeza y respeto: 'Disculpa, detengámonos un segundo; me preocupa la seguridad del paciente porque tu guante rozó la zona no estéril'",
                        "Esperar al día siguiente para escribir una queja anónima sin corregir el riesgo en sala",
                    ],
                    2,
                    "El lenguaje CUS empodera a cualquier miembro del equipo para detener un riesgo real de manera profesional y respetuosa.",
                ),
                preg(
                    "¿Cuál afirmación describe mejor el impacto de 24 horas continuas de guardia sobre el rendimiento cognitivo del residente?",
                    [
                        "Aumenta la agudeza mental gracias a la adrenalina acumulada",
                        "Equivale en lentitud de reacción y riesgo de error a una intoxicación etílica leve, exigiendo listas escritas y doble verificación",
                        "Solo afecta las habilidades físicas pero mantiene intacto el cálculo de dosis",
                        "Se corrige por completo bebiendo grandes cantidades de café sin modificar conductas de seguridad",
                    ],
                    1,
                    "La privación de sueño altera el desempeño cognitivo de forma objetiva; las barreras de sistema (listas, doble verificación, supervisión) son indispensables.",
                ),
                preg(
                    "Una enfermera con amplia experiencia te comenta: 'Doctor, el paciente de la cama 3 aún tiene signos vitales normales, pero lo noto muy inquieto y diferente a hace una hora'. ¿Cuál es la mejor conducta?",
                    [
                        "Desestimar la alerta porque las cifras numéricas aún están dentro de rango",
                        "Pedirle que solo vuelva a llamarte si la presión arterial cae por debajo de 80/50 mmHg",
                        "Agradecer la observación, acudir a valorar físicamente al paciente y buscar causas precoces de deterioro (sangrado, sepsis, hipoxia, retención)",
                        "Indicar una benzodiacepina por teléfono sin revisar al paciente",
                    ],
                    2,
                    "La inquietud o cambio clínico subjetivo detectado por enfermería suele preceder a la alteración hemodinámica manifiesta y exige valoración inmediata.",
                ),
            ],
            "caso": {
                "titulo": "Cambio de guardia crítico y seguridad en quirófano nocturno",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 7:00 a. m. entregas tu guardia quirúrgica. Entre los 14 pacientes está una mujer de 54 años operada hace 8 horas de bypass gástrico cuya frecuencia cardiaca subió progresivamente de 78 a 104 lpm con dolor abdominal en aumento, aún con TA 112/72 mmHg. ¿Cómo la entregas usando I-PASS?",
                        "opciones": [
                            {
                                "t": "Incluirla al final del listado diciendo 'estable, posoperada de bypass, vigilar signos y repetir laboratorios mañana'",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error peligroso: la taquicardia persistente tras cirugía bariátrica es una señal clásica de alarma de fuga o hemorragia temprana.",
                            },
                            {
                                "t": "Abrir el pase con ella clasificándola como 'watcher/vigilancia estrecha', resumir evolución, fijar acciones con hora (valoración clínica inmediata y BH) y plan de contingencia ('si FC >110 o fiebre/hipotensión, avisar de inmediato al adscrito y solicitar TC'), pidiendo read-back",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Entrega I-PASS impecable: priorizaste al paciente en riesgo, asignaste acciones concretas y garantizaste comprensión compartida con read-back.",
                            },
                            {
                                "t": "Entregarla únicamente por mensaje de texto de dos líneas para poder salir más temprano del hospital",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inaceptable: los pacientes con tendencia anormal exigen entrega verbal y escrita estructurada con posibilidad de preguntas.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Dos horas después, el residente entrante revalora a la paciente: ahora tiene FC 124 lpm, TA 88/54 mmHg, sudoración fría y hemoglobina que cayó 2.6 g/dL. Debe llamar al adscrito. ¿Cómo lo hace con SBAR?",
                        "opciones": [
                            {
                                "t": "Decir 'doctor, la paciente de cirugía bariátrica no amaneció bien, mejor véngase si tiene chance'",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Mensaje ambiguo y sin urgencia cuantificada: retrasa el despliegue de sangre y quirófano.",
                            },
                            {
                                "t": "Comunicar SBAR exacto: situación con cifras críticas, antecedente de bypass hace 10 h, evaluación de probable hemorragia activa con choque y recomendación clara de valoración presencial inmediata, transfusión y reintervención",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente escalamiento SBAR: activa en segundos la respuesta coordinada del adscrito, banco de sangre y sala.",
                            },
                            {
                                "t": "Administrar solo analgesia IV adicional y esperar cuatro horas a ver si baja la frecuencia cardiaca",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Riesgo fatal: enmascarar taquicardia e hipotensión tras bypass retarda el control quirúrgico de un sangrado o fuga.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "En quirófano de urgencia, el equipo se prepara para laparoscopía exploradora. Al hacer el time-out, notas que nadie ha verificado si hay hemoderivados cruzados listos en sala y el equipo parece apresurado por incidir. ¿Qué haces?",
                        "opciones": [
                            {
                                "t": "No interrumpir porque todos están estresados y esperar a ver si sangra más durante la exploración",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligroso: los imprevistos hemorrágicos en choque se previenen verificando disponibilidad de sangre antes de incidir.",
                            },
                            {
                                "t": "Usar CUS y bucle cerrado: 'Me preocupa la seguridad; confirmemos el time-out completo y si ya tenemos los paquetes globulares en sala. Dr. anestesia, ¿confirma disponibilidad?'",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Liderazgo seguro de alto nivel: detuviste brevemente la inercia por presión para proteger al paciente mediante verificación explícita.",
                            },
                            {
                                "t": "Gritar en general hacia la puerta preguntando si alguien trajo sangre sin dirigirte a nadie",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Comunicación abierta ineficaz: sin destinatario nominal ni confirmación de retorno, nadie asume la verificación.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Simulación completada con éxito. Aplicaste I-PASS con read-back, SBAR en choque posoperatorio y asertividad CUS con bucle cerrado dentro de quirófano.",
                    },
                },
            },
            "guias": [
                {"nombre": "AHRQ — TeamSTEPPS 3.0 Program (trabajo en equipo y seguridad del paciente)", "anio": 2023, "url": "https://www.ahrq.gov/teamstepps-program/index.html"},
                {"nombre": "Starmer AJ et al. — I-PASS Study: Changes in Medical Errors after Implementation of a Handoff Program (NEJM)", "anio": 2014, "url": "https://doi.org/10.1056/NEJMsa1405556"},
                {"nombre": "OMS — Safe Surgery: Tools and Resources (Lista de verificación de cirugía segura)", "anio": 2024, "url": "https://www.who.int/teams/integrated-health-services/patient-safety/technical-topics/safe-surgery"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b7-mbe-lectura-critica-cx",
            "numero": 4,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Medicina basada en evidencia y lectura crítica quirúrgica",
            "subtitulo": "Pregunta PICO, búsqueda bibliográfica eficiente, lectura crítica de ensayos quirúrgicos, medidas de efecto y evaluación de guías",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ciclo MBE quirúrgico: pregunta PICO, sesgos propios de ensayos en cirugía, métricas RAR/NNT/IC 95 % y evaluación de guías GRADE/AGREE II",
            "preguntaInicial": "Un artículo afirma que una técnica nueva de cierre de pared reduce 50 % la infección de herida con p = 0.04, pasando de 2 % a 1 % en centros de alto volumen con seguimiento de 30 días. ¿Significa eso que debes cambiar hoy la técnica de todo el hospital? ¿Qué debes auditar antes?",
            "resumen": {
                "intro": "En la formación quirúrgica tradicional era frecuente justificar conductas con la frase 'así se ha hecho siempre en este hospital'. La medicina basada en evidencia (MBE) no sustituye tu juicio clínico ni tu destreza manual: los potencia integrando la mejor investigación científica disponible, la experiencia real del equipo y los valores concretos del paciente. En Cirugía General, leer un ensayo clínico exige agudeza adicional porque intervenir con bisturí introduce sesgos propios —como la curva de aprendizaje, la dificultad de cegar al cirujano y el cruzamiento entre ramas— que todo R1 debe aprender a detectar.",
                "secciones": [
                    {
                        "titulo": "Formulación PICO y estrategia eficiente de búsqueda bibliográfica",
                        "rotulos": [
                            "Estructura de pregunta clínica PICO",
                            "Operadores booleanos y términos MeSH",
                            "Jerarquía práctica de fuentes",
                            "Separación entre ruido y evidencia",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Integración de docencia clínica, pregunta estructurada y búsqueda de evidencia aplicada al cuidado real del paciente quirúrgico.",
                        ),
                        "puntos": [
                            "Toda búsqueda rigurosa nace de una duda concreta convertida en formato PICO: Paciente o población (por ejemplo, adultos con apendicitis aguda no complicada), Intervención (tratamiento antibiótico exclusivo), Comparador (apendicectomía laparoscópica) y Outcome o desenlace relevante (recurrencia, complicaciones mayores, calidad de vida o estancia). Afinar cada componente evita descargar cientos de artículos irrelevantes.",
                            "En bases como PubMed, Embase o la Biblioteca Cochrane, combina términos controlados MeSH con palabras libres en título o resumen usando operadores booleanos: OR agrupa sinónimos para ampliar sensibilidad, AND une conceptos distintos de tu PICO para ganar precisión y NOT excluye subgrupos ajenos con cautela para no perder estudios útiles.",
                            "Aprovecha el tiempo de guardia aplicando una búsqueda escalonada: inicia con guías de práctica clínica recientes o revisiones sistemáticas Cochrane de alta calidad, desciende luego a ensayos clínicos aleatorizados bien diseñados para responder preguntas terapéuticas específicas y utiliza estudios observacionales o series de casos solo cuando la evidencia experimental sea inexistente o inviable éticamente.",
                            "Evita tomar decisiones clínicas importantes a partir de resúmenes aislados, publicaciones promocionales de la industria o notas rápidas en redes sociales sin leer los métodos y las tablas completas. La calidad de la respuesta científica depende siempre del diseño del estudio y de la transparencia de sus datos, no del tamaño del titular ni de la fama del autor.",
                        ],
                    },
                    {
                        "titulo": "Particularidades y sesgos críticos de los ensayos clínicos quirúrgicos",
                        "rotulos": [
                            "Aleatorización, ocultamiento y CONSORT",
                            "Dificultad real para el cegamiento",
                            "Curva de aprendizaje y estandarización",
                            "Cruzamiento e intención de tratar",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-mbe-cx",
                            "Marco de lectura crítica quirúrgica: PICO, sesgos metodológicos específicos, RAR/NNT y evaluación de guías internacionales.",
                        ),
                        "puntos": [
                            "Al leer un ensayo aleatorizado quirúrgico utiliza la lista CONSORT como mapa rápido: verifica si la asignación aleatoria fue real, si existió ocultamiento de la secuencia antes de reclutar al paciente (evita sesgo de selección), si ambos grupos arrancaron comparables en comorbilidades y gravedad, y si el flujo de participantes explica pérdidas o exclusiones. Pérdidas superiores al 20 % amenazan seriamente la validez interna.",
                            "A diferencia de una tableta frente a placebo, casi nunca es posible cegar al cirujano respecto a la técnica ejecutada. Sin embargo, los ensayos rigurosos sí pueden cegar al paciente cuando sea ético, al médico que adjudica los desenlaces (complicaciones, infección, recurrencia) y al estadístico que analiza los datos, reduciendo drásticamente los sesgos de detección, adjudicación y notificación selectiva.",
                            "Un sesgo distintivo de la cirugía es la curva de aprendizaje y la heterogeneidad técnica: si un ensayo compara una operación clásica que todos dominan contra una técnica innovadora ejecutada por novatos —o viceversa, por tres expertos mundiales—, los resultados pueden reflejar habilidad del operador y volumen hospitalario más que superioridad real del procedimiento. Exige verificación de estandarización técnica, videos o auditoría de calidad.",
                            "El cruzamiento entre brazos (por ejemplo, pacientes asignados a antibióticos en apendicitis que requieren cirugía de rescate) debe analizarse prioritariamente por intención de tratar (ITT) para preservar el beneficio de la aleatorización, complementado con análisis por protocolo para comprender la eficacia técnica. Asimismo, revisa si el seguimiento fue suficientemente largo para captar recurrencias de hernia, adherencias o estenosis anastomóticas tardías.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un ensayo compara sutura mecánica frente a manual en anastomosis colorrectal, pero excluye del análisis final a cinco pacientes del grupo mecánico porque 'la engrapadora falló y se convirtió a manual'. ¿Qué sesgo aparece y qué análisis debieron priorizar?",
                            "respuesta": "Se introduce un sesgo grave de desgaste/selección posaleatorización que infla artificialmente el rendimiento de la técnica mecánica. Debieron mantener a todos los pacientes en su grupo original mediante análisis por intención de tratar (ITT) y reportar explícitamente las fallas técnicas.",
                        },
                    },
                    {
                        "titulo": "Cómo interpretar medidas de efecto, intervalos de confianza y relevancia clínica",
                        "rotulos": [
                            "Riesgo relativo frente a riesgo absoluto",
                            "Cálculo práctico de NNT y NNH",
                            "Valor de p e intervalos de confianza 95 %",
                            "Desenlaces clínicos frente a subrogados",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-mbe-cx",
                            "Interpretación práctica de RAR, NNT, NNH e intervalos de confianza para evitar decisiones basadas solo en riesgo relativo.",
                        ),
                        "puntos": [
                            "Desconfía de los titulares que expresan solo reducción de riesgo relativo (RRR), porque exageran cambios diminutos cuando el evento basal es raro. Si una infección baja de 2 % a 1 %, la RRR suena impresionante (50 %), pero la reducción absoluta de riesgo (RAR) es apenas de 1 punto porcentual (0.01). Exige siempre las tasas absolutas crudas reportadas en ambos brazos del estudio.",
                            "Convierte la RAR en número necesario a tratar (NNT = 1 / RAR) para entender cuántos pacientes reales debes someter a la nueva intervención para evitar un solo evento: con RAR de 1 %, el NNT es 100. Contrasta siempre ese NNT con el número necesario para dañar (NNH) por complicaciones, costos o tiempo quirúrgico adicional antes de recomendar un cambio masivo en protocolos hospitalarios.",
                            "Un valor p menor de 0.05 únicamente descarta con cierta convención el azar, pero no mide tamaño del efecto ni importancia clínica. Inspecciona siempre el intervalo de confianza del 95 % (IC 95 %): si es muy estrecho, la estimación es precisa; si cruza el valor nulo (0 para diferencias o 1 para razones de riesgo/odds), no es concluyente; y si abarca efectos triviales, la utilidad clínica práctica resulta dudosa.",
                            "Prioriza desenlaces verdaderamente relevantes para el paciente —mortalidad, reintervención, complicaciones mayores clasificadas en Clavien-Dindo >=III, estancia real, dolor crónico o calidad de vida— sobre desenlaces puramente subrogados o de laboratorio (como unos miligramos menos de proteína C reactiva). Asimismo, observa con escepticismo los desenlaces compuestos que mezclan muerte o reoperación con resultados menores y frecuentes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una intervención perioperatoria reduce la infección de sitio quirúrgico de 12 % en el grupo control a 8 % en el grupo intervenido. Calcula la RRR, la RAR y el NNT.",
                            "respuesta": "RAR = 12 % - 8 % = 4 % (0.04). RRR = 4 % / 12 % = 33.3 %. NNT = 1 / 0.04 = 25 pacientes: se requiere aplicar la intervención a 25 pacientes para prevenir una infección de sitio quirúrgico.",
                        },
                    },
                    {
                        "titulo": "Evaluación de revisiones sistemáticas, metaanálisis y validez externa local",
                        "rotulos": [
                            "Heterogeneidad estadística I² y clínica",
                            "Sesgo de publicación y calidad primaria",
                            "Aplicabilidad real en tu hospital",
                            "Reproducibilidad del soporte perioperatorio",
                        ],
                        "puntos": [
                            "Un metaanálisis no es automáticamente infalible: si combina estudios pequeños con alto riesgo de sesgo, solo empaqueta el sesgo con falsa precisión matemática. Revisa siempre la metodología Cochrane (búsqueda exhaustiva en varias bases, evaluación independiente del riesgo de sesgo y protocolo previo registrado) junto con la calidad real de los ensayos individuales incluidos en el diagrama de bosque o forest plot.",
                            "Examina la heterogeneidad clínica (si las poblaciones, técnicas quirúrgicas y definiciones de complicación son realmente comparables) y la heterogeneidad estadística medida por I². Cuando I² supera valores moderados o altos (por ejemplo >50–75 %) y los estudios apuntan en direcciones distintas, el promedio combinado puede no representar con fidelidad a ningún paciente concreto ni justificar recomendaciones rígidas.",
                            "Verifica la existencia de sesgo de publicación, donde los ensayos pequeños con resultados favorables se publican mucho más rápido que los estudios negativos o neutros. Un gráfico en embudo (funnel plot) asimétrico o la ausencia de ensayos negativos registrados en plataformas públicas sugieren que la evidencia publicada podría sobrestimar los beneficios reales de un dispositivo, malla o técnica quirúrgica nueva.",
                            "Finalmente evalúa la validez externa antes de trasladar un resultado a tu guardia: ¿tu paciente coincide en edad, comorbilidades, índice de masa corporal y estadio patológico con los criterios de inclusión? Además, comprueba si tu institución cuenta con el volumen quirúrgico, radiología intervencionista, terapia intensiva y seguimiento continuo que hicieron posibles las cifras publicadas en el estudio original.",
                        ],
                    },
                    {
                        "titulo": "Evaluación crítica de guías de práctica clínica (AGREE II y GRADE)",
                        "rotulos": [
                            "Calidad metodológica según AGREE II",
                            "Certeza de evidencia en sistema GRADE",
                            "Recomendaciones fuertes vs. condicionales",
                            "Transparencia y conflictos de interés",
                        ],
                        "puntos": [
                            "No todas las guías internacionales tienen el mismo rigor metodológico. El instrumento AGREE II evalúa seis dominios clave —alcance y objetivo, participación de actores relevantes, rigor en la elaboración, claridad de presentación, aplicabilidad e independencia editorial— para distinguir consensos de opinión informal frente a guías verdaderamente sustentadas en revisiones sistemáticas transparentes, actualizadas y reproducibles por terceros.",
                            "El sistema GRADE clasifica por separado la certeza de la evidencia en cuatro niveles (alta, moderada, baja y muy baja) considerando riesgo de sesgo, inconsistencia entre estudios, evidencia indirecta, imprecisión e indicios de sesgo de publicación. Los ensayos aleatorizados comienzan como certeza alta pero pueden descender; los estudios observacionales parten de certeza baja pero suben ante efectos muy grandes o dosis-respuesta clara.",
                            "GRADE distingue también la fuerza de la recomendación: una recomendación 'fuerte' implica que la gran mayoría de pacientes y cirujanos elegiría esa conducta porque los beneficios superan claramente los riesgos y costos. En cambio, una recomendación 'condicional' o débil refleja un balance estrecho donde la decisión debe individualizarse compartiendo valores, preferencias y contexto hospitalario con cada paciente.",
                            "Revisa invariablemente la declaración de conflictos de interés de los autores y la fuente de financiamiento de la guía, especialmente cuando se recomiendan implantes costosos, mallas específicas o dispositivos desechables de energía. Además, verifica la fecha exacta de actualización bibliográfica: en cirugía oncológica y cuidados perioperatorios, una guía de hace diez años puede estar parcialmente obsoleta frente a ensayos recientes.",
                        ],
                    },
                    {
                        "titulo": "Sesiones bibliográficas (journal club) y paso de la lectura a la práctica diaria",
                        "rotulos": [
                            "Presentación estructurada en 15 minutos",
                            "Equilibrio entre crítica y utilidad",
                            "Respeto a los valores del paciente",
                            "Microhábito académico en la residencia",
                        ],
                        "puntos": [
                            "En tu residencia presentarás múltiples sesiones bibliográficas o journal clubs. Estructura tu exposición con claridad: plantea primero el caso clínico real que motiva la duda y la pregunta PICO, resume diseño y diagrama CONSORT sin recitar tablas enteras, analiza fortalezas y limitaciones metodológicas concretas, expone métricas absolutas (RAR, NNT, IC 95 %) y cierra proponiendo una conclusión aplicable a tu hospital con base en los recursos reales disponibles.",
                            "Evita los dos extremos improductivos del club bibliográfico: alabar sin criterio todo artículo publicado en una revista prestigiosa o destruir con cinismo cualquier estudio por no ser perfecto. En cirugía los ensayos ideales son difíciles y costosos; el objetivo maduro es calibrar cuánta confianza merece el hallazgo, qué riesgos residuales persisten y qué decisiones clínicas apoya o limita hoy.",
                            "Recuerda el tercer círculo de la MBE: las preferencias, temores y prioridades del paciente. Un ensayo puede demostrar tasas ligeramente menores de recurrencia con cirugía frente a antibióticos en apendicitis no complicada, pero un paciente específico podría valorar evitar quirófano y baja laboral inmediata. La buena evidencia habilita una conversación informada, nunca una imposición mecánica ni rígida.",
                            "Desarrolla desde R1 un microhábito académico sostenible: guarda en tu gestor bibliográfico una sola duda clínica por guardia, lee un artículo original completo con lupa metodológica cada dos semanas y anota tres aprendizajes breves aplicables a tus pacientes. Esta disciplina constante te prepara tanto para el consejo de especialidad como para tu protocolo de tesis y futuras publicaciones en años superiores.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Checklist rápido de lectura crítica quirúrgica (MBE R1)",
                    "columnas": ["Dimensión", "Qué auditar en el artículo", "Señal de alerta / sesgo"],
                    "filas": [
                        ["Pregunta y búsqueda", "PICO claro y fuentes primarias vigentes", "Resumen aislado o nota comercial sin métodos"],
                        ["Validez interna", "Aleatorización oculta, CONSORT, cegamiento evaluador, ITT", "Pérdidas >20 %, exclusión de conversiones o fallas"],
                        ["Efecto real", "Tasas absolutas, RAR, NNT, NNH e IC 95 %", "Solo reportar RRR, valor p sin IC o subrogados"],
                        ["Guías (AGREE/GRADE)", "Certeza de evidencia, fuerza y conflictos de interés", "Financiamiento oculto o fecha desactualizada"],
                    ],
                },
                "banderas_rojas": [
                    "Cambiar un protocolo quirúrgico guiándote exclusivamente por una reducción de riesgo relativo (RRR) sin calcular RAR ni NNT.",
                    "Aceptar como definitivo un ensayo quirúrgico que excluye del análisis a los pacientes convertidos a cirugía abierta (ruptura de ITT).",
                    "Aplicar en un hospital comunitario de bajo volumen los resultados de un centro de referencia altamente especializado sin evaluar validez externa.",
                    "Ignorar conflictos de interés y patrocinio comercial al revisar ensayos o guías sobre dispositivos, mallas o tecnologías costosas.",
                ],
                "perlas": [
                    "Fórmula de oro para lectura crítica: RRR puede impresionar; RAR (diferencia absoluta) y NNT (1/RAR) dicen la verdad operativa para tu paciente.",
                    "En cirugía el cegamiento del operador suele ser inviable, pero siempre exige cegar a quien evalúa y adjudica las complicaciones.",
                    "El análisis por intención de tratar (ITT) preserva la aleatorización y evita esconder conversiones o fallas técnicas bajo la alfombra.",
                    "En el sistema GRADE, 'recomendación condicional' significa que no existe una única receta universal y la decisión debe individualizarse con el paciente.",
                    "Una sola pregunta PICO bien formulada por guardia construye en cuatro años un criterio científico quirúrgico sólido e independiente.",
                    "Antes de adoptar cualquier innovación tecnológica en tu servicio, verifica si tu volumen de casos, recursos perioperatorios y población real reproducen la validez externa del ensayo original.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos a la cuarta videoclase de este bloque: medicina basada en evidencia y lectura crítica quirúrgica. Aquí aprenderás a separar innovación real de ruido estadístico antes de cambiar una sola conducta en tus pacientes.",
                "puentes": [
                    "Empecemos traduciendo las dudas de guardia en preguntas PICO precisas y estrategias inteligentes de búsqueda en PubMed y Cochrane.",
                    "A continuación pondremos la lupa en los sesgos propios de los ensayos quirúrgicos: cegamiento limitado, curva de aprendizaje, cruzamiento e intención de tratar.",
                    "En el tercer bloque haremos cuentas sencillas que cambian tu criterio: riesgo absoluto, NNT, NNH, intervalos de confianza y desenlaces que sí importan al paciente.",
                    "Luego revisaremos cómo evaluar metaanálisis sin dejarnos engañar por la heterogeneidad ni el sesgo de publicación, y cómo juzgar la validez externa en tu hospital.",
                    "También conoceremos las herramientas AGREE II y GRADE para diferenciar guías metodológicamente sólidas de simples opiniones de consenso.",
                    "Cerraremos con una receta práctica para presentar un journal club memorable y sostener un hábito académico realista durante toda la residencia.",
                ],
                "cierre": "Cada vez que alguien diga 'salió un estudio nuevo', aplica tus cuatro filtros: validez interna, efecto absoluto, aplicabilidad local y valores del paciente. Ese rigor define al cirujano académico del siglo veintiuno.",
            },
            "tarjetas": [
                card("¿Qué significa cada letra del acrónimo PICO para formular una pregunta clínica quirúrgica?", "P: Paciente/población, I: Intervención, C: Comparador y O: Outcome o desenlace clínico relevante."),
                card("¿Para qué sirven los operadores booleanos OR y AND en una búsqueda en PubMed?", "OR agrupa sinónimos para ampliar sensibilidad; AND combina conceptos distintos del PICO para aumentar precisión."),
                card("¿Qué estándar internacional orienta el reporte transparente de ensayos clínicos aleatorizados?", "La declaración CONSORT (diagrama de flujo y lista de verificación de diseño, asignación, seguimiento y análisis)."),
                card("¿Qué particularidad respecto al cegamiento presentan casi todos los ensayos clínicos quirúrgicos?", "Generalmente no puede cegarse al cirujano; por ello es crucial cegar al evaluador/adjudicador de desenlaces y al analista estadístico."),
                card("¿Qué es el sesgo por curva de aprendizaje en investigación quirúrgica?", "La ventaja artificial de una técnica sobre otra cuando los operadores dominan una intervención pero tienen menor experiencia con la comparada."),
                card("¿Por qué es esencial el análisis por intención de tratar (ITT) cuando hay conversiones entre ramas?", "Porque mantiene a cada paciente en el grupo asignado al azar, evitando ocultar fallas técnicas y preservando la comparabilidad basal."),
                card("Si un evento baja de 2 % a 1 %, ¿cuál es la diferencia entre su RRR y su RAR?", "La reducción de riesgo relativo (RRR) es 50 %, pero la reducción absoluta de riesgo (RAR) es solo 1 % (0.01)."),
                card("¿Cómo se calcula el NNT y cuál es el NNT cuando la RAR equivale a 4 % (0.04)?", "NNT = 1 / RAR. Con RAR de 0.04, NNT = 25 pacientes tratados para evitar un evento adverso."),
                card("¿Qué indica un intervalo de confianza del 95 % que cruza el valor 1 en una razón de riesgos (RR)?", "Que el resultado no es estadísticamente concluyente, pues es compatible tanto con beneficio como con daño o ausencia de efecto."),
                card("¿Qué evalúa el índice estadístico I² dentro de un metaanálisis quirúrgico?", "El porcentaje de variabilidad entre estudios atribuible a heterogeneidad real más allá del azar."),
                card("¿Qué diferencia principal existe entre AGREE II y el sistema GRADE?", "AGREE II evalúa el rigor metodológico global de una guía clínica; GRADE califica la certeza de la evidencia y la fuerza de cada recomendación."),
                card("¿Qué significa una recomendación 'condicional' o débil según el sistema GRADE?", "Que beneficios y riesgos están balanceados o la certeza es limitada, exigiendo individualizar la decisión según valores y contexto del paciente."),
            ],
            "preguntas": [
                preg(
                    "Un estudio promocional afirma que un nuevo antiséptico reduce en 50 % la infección de herida (p = 0.04). Al revisar la tabla de resultados observas que bajó de 2.0 % a 1.0 %. ¿Cuál es la lectura correcta?",
                    [
                        "Se evita una infección por cada 2 pacientes tratados",
                        "La RAR es de 1 punto porcentual y el NNT es 100 pacientes para prevenir una infección",
                        "El intervalo de confianza no importa mientras p sea menor de 0.05",
                        "Es obligatorio suspender de inmediato la clorhexidina en todo el país",
                    ],
                    1,
                    "RAR = 2 % - 1 % = 1 % (0.01); NNT = 1 / 0.01 = 100. La RRR exagera beneficios absolutos pequeños.",
                ),
                preg(
                    "En un ensayo que compara tratamiento antibiótico contra apendicectomía, el 25 % del grupo antibiótico requirió cirugía posterior. ¿Qué tipo de análisis protege mejor contra el sesgo de selección?",
                    [
                        "Excluir del análisis a todos los pacientes que cambiaron de tratamiento",
                        "Análisis por intención de tratar (ITT) manteniendo a cada paciente en su grupo aleatorizado original",
                        "Cambiar retrospectivamente a esos pacientes al grupo quirúrgico y calcular p de nuevo",
                        "Reportar únicamente las encuestas de quienes quedaron satisfechos",
                    ],
                    1,
                    "El análisis por intención de tratar preserva la aleatorización inicial y evita inflar artificialmente los resultados.",
                ),
                preg(
                    "¿Cuál es el principal problema metodológico si un ensayo clínico compara una técnica abierta habitual contra un abordaje robótico realizado por residentes sin experiencia previa en consola?",
                    [
                        "Sesgo por curva de aprendizaje y falta de estandarización técnica",
                        "Exceso de cegamiento triple",
                        "Sobrerrepresentación de desenlaces clínicos duros",
                        "Uso correcto de términos MeSH en PubMed",
                    ],
                    0,
                    "La asimetría de experiencia entre operadores distorsiona la comparación real entre procedimientos quirúrgicos.",
                ),
                preg(
                    "Al revisar una razón de riesgos (RR) de 0.78 para fuga anastomótica con un intervalo de confianza del 95 % de 0.52 a 1.18, ¿qué concluyes?",
                    [
                        "La intervención demuestra reducción definitiva de fugas anastomóticas",
                        "El resultado es impreciso y no concluyente porque el IC 95 % cruza la unidad (1.0)",
                        "El ensayo tiene necesariamente un error de publicación grave",
                        "El RR menor a 1 siempre garantiza significancia clínica",
                    ],
                    1,
                    "En medidas de razón (RR, OR, HR), un IC 95 % que incluye 1.0 abarca ausencia de efecto, beneficio y posible daño.",
                ),
                preg(
                    "Un metaanálisis sobre mallas en hernia ventral muestra un índice I² de 82 % con ensayos pequeños que arrojan resultados opuestos. ¿Qué precaución debes tener?",
                    [
                        "Confiar ciegamente en el estimador combinado porque agrupa más pacientes",
                        "Desconfiar de la validez de promediar estudios tan heterogéneos y revisar fuentes de variabilidad clínica y calidad primaria",
                        "Asumir que I² alto significa excelente homogeneidad entre hospitales",
                        "Omitir la lectura de los ensayos originales que integran el análisis",
                    ],
                    1,
                    "Un I² alto revela gran heterogeneidad entre estudios, lo que debilita la interpretación de un promedio global único.",
                ),
                preg(
                    "Al comparar dos guías internacionales de práctica clínica con la herramienta AGREE II, ¿cuál característica suma mayor rigor metodológico?",
                    [
                        "Haber sido redactada por un solo experto reconocido sin revisión sistemática",
                        "Independencia editorial clara, declaración de conflictos de interés, búsqueda sistemática explícita y revisión multidisciplinaria",
                        "Omitir la fecha de publicación para parecer siempre vigente",
                        "Contener únicamente recomendaciones financiadas por el fabricante de un dispositivo",
                    ],
                    1,
                    "AGREE II premia la transparencia metodológica, la independencia editorial y la ausencia de conflictos de interés encubiertos.",
                ),
                preg(
                    "¿Cuál de los siguientes constituye un desenlace clínico centrado en el paciente más sólido que un desenlace subrogado en un ensayo de cirugía abdominal?",
                    [
                        "Descenso de 0.8 mg/dL de proteína C reactiva al segundo día posoperatorio",
                        "Tasa de complicaciones mayores Clavien-Dindo >=III, reintervención y mortalidad a 30 días",
                        "Variación aislada de 150 leucocitos/mm³ sin cambio clínico",
                        "Nivel de satisfacción subjetiva del fabricante del instrumental",
                    ],
                    1,
                    "Complicaciones mayores, reintervención, mortalidad y calidad de vida impactan directamente la supervivencia y función del paciente.",
                ),
                preg(
                    "Una guía basada en GRADE emite una recomendación 'condicional' a favor de un abordaje quirúrgico sobre el manejo conservador. ¿Cómo la traduces a tu paciente?",
                    [
                        "Como una orden obligatoria que no admite discusión ni alternativas",
                        "Explicando que el balance beneficio-riesgo es estrecho o la certeza limitada, para decidir en conjunto según sus prioridades",
                        "Ignorando la guía porque carece de cualquier utilidad práctica",
                        "Recomendando siempre la opción más costosa disponible en el hospital",
                    ],
                    1,
                    "Las recomendaciones condicionales de GRADE requieren explícitamente toma de decisiones compartida individualizada.",
                ),
            ],
            "caso": {
                "titulo": "Journal Club del viernes: ¿cambiamos el protocolo de cierre abdominal?",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "En el pase de visita, un representante muestra un estudio reciente que promete 'reducir 40 % la dehiscencia fascial con una nueva sutura recubierta'. Te piden preparar en el journal club si el servicio debe sustituir el estándar actual. ¿Cuál es tu primer paso metodológico?",
                        "opciones": [
                            {
                                "t": "Aceptar el resumen comercial de una página y sugerir la compra inmediata para la próxima semana",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error de lectura crítica: los folletos comerciales destacan reducciones relativas y omiten limitaciones, costos y sesgos.",
                            },
                            {
                                "t": "Formular una pregunta PICO clara, recuperar el artículo original completo y guías vigentes en PubMed/Cochrane y auditar su diseño mediante CONSORT",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Inicio riguroso de MBE: conviertes el estímulo comercial en una pregunta clínica verificable con lectura de fuentes primarias.",
                            },
                            {
                                "t": "Rechazar de entrada cualquier estudio nuevo por principio sin revisar sus métodos ni resultados",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Actitud anticientífica: el objetivo de la lectura crítica no es rechazar por prejuicio, sino evaluar con objetividad.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Al leer el artículo original descubres tres datos clave: (1) la tasa absoluta bajó de 5 % a 3 % (RR 0.60, IC 95 %: 0.34–1.06, p = 0.08); (2) la nueva sutura cuesta seis veces más; y (3) todos los casos fueron electivos sin contaminación ni pérdida de seguimiento declarada, además de financiamiento directo del fabricante. ¿Cuál es tu análisis?",
                        "opciones": [
                            {
                                "t": "Concluir que es una evidencia concluyente de superioridad y que debe obligarse en todas las laparotomías de urgencia",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Falla grave: el IC 95 % cruza 1.0 (no concluyente), la muestra solo incluyó electivas (baja validez externa en urgencias) y hay conflicto de interés.",
                            },
                            {
                                "t": "Reportar RAR aparente de 2 % (NNT hipotético 50), señalar que el IC 95 % cruza 1.0 (resultado no concluyente), destacar el sesgo de aplicabilidad hacia urgencias contaminadas y el conflicto de financiamiento",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Lectura crítica sobresaliente: desmontaste la promesa relativa con métricas absolutas, incertidumbre estadística y validez externa real.",
                            },
                            {
                                "t": "Criticar únicamente que el artículo está escrito en inglés y omitir cualquier análisis estadístico",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Irrelevante: la evaluación científica se centra en metodología, precisión estadística y aplicabilidad clínica.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "El jefe de servicio te pregunta qué recomendación práctica das al hospital basada en la totalidad de la evidencia disponible (como el principio small bites con sutura convencional). ¿Cómo cierras tu presentación?",
                        "opciones": [
                            {
                                "t": "No sustituir de forma obligatoria el estándar actual por la sutura costosa no concluyente; reforzar en cambio la adherencia a técnicas comprobadas (relación sutura-herida 4:1, small bites) y reevaluar si surgen ensayos independientes robustos",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente criterio quirúrgico y económico: priorizas técnicas respaldadas por certeza sólida y proteges al servicio de adopciones prematuras.",
                            },
                            {
                                "t": "Sugerir comprar la sutura cara solo para pacientes que insistan después de ver publicidad en internet",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Improcedente: la evidencia actual no demuestra ventaja concluyente y fomentar gastos injustificados contraviene la ética clínica.",
                            },
                            {
                                "t": "Afirmar que la técnica de sutura de pared nunca influye en las hernias incisionales",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Falso: la técnica de cierre fascial (por ejemplo small bites 4:1) tiene sólida evidencia en prevención de dehiscencia y hernia incisional.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Journal Club completado con rigor académico. Desmontaste un titular promocional con PICO, CONSORT, métricas absolutas, validez externa y recomendaciones sustentadas.",
                    },
                },
            },
            "guias": [
                {"nombre": "CONSORT-SPIRIT — Guías oficiales para el reporte transparente de ensayos aleatorizados", "anio": 2025, "url": "https://www.consort-spirit.org"},
                {"nombre": "Cochrane Handbook for Systematic Reviews of Interventions", "anio": 2024, "url": "https://training.cochrane.org/handbook"},
                {"nombre": "AGREE Trust — AGREE II Instrument (evaluación de guías de práctica clínica)", "anio": 2017, "url": "https://www.agreetrust.org"},
                {"nombre": "GRADE Working Group — Certeza de la evidencia y fuerza de recomendaciones", "anio": 2024, "url": "https://www.gradeworkinggroup.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r1-b7-bienestar-residente-cirugia",
            "numero": 5,
            "anio": "R1",
            "bloque": 7,
            "titulo": "Bienestar del residente de cirugía",
            "subtitulo": "Ergonomía en quirófano abierto y laparoscópico, manejo del estrés y burnout en guardias, apoyo entre pares y seguridad psicológica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Ergonomía física en quirófano, microdescansos intraoperatorios, prevención de burnout y cultura de seguridad psicológica en la residencia",
            "preguntaInicial": "A los seis meses del R1 presentas dolor cervical y lumbar crónico tras jornadas de laparoscopía prolongadas, irritabilidad creciente al llegar a casa y temor a admitir dudas frente al adscrito por miedo a parecer débil. ¿Qué ajustes ergonómicos, emocionales y culturales transforman la supervivencia en una carrera quirúrgica sostenible?",
            "resumen": {
                "intro": "La residencia de Cirugía General es una de las etapas formativas más exigentes de la medicina por la convergencia de destreza psicomotora fina, carga horaria intensa, decisiones de vida o muerte y exposición continua al sufrimiento humano. Durante décadas se normalizó el agotamiento físico y emocional como supuesta prueba de carácter; hoy la evidencia demuestra exactamente lo contrario: el dolor musculoesquelético temprano, el síndrome de burnout y los ambientes intimidatorios incrementan el error quirúrgico, deterioran la docencia y acortan carreras enteras. Cuidar tu cuerpo, tu mente y la cultura de tu equipo es un deber profesional desde el primer año.",
                "secciones": [
                    {
                        "titulo": "Ergonomía en quirófano abierto y laparoscópico: protege tu columna y tus manos",
                        "rotulos": [
                            "Altura ideal de mesa quirúrgica",
                            "Alineación de monitor en laparoscopía",
                            "Posición neutra de hombros y muñecas",
                            "Calzado, apoyo y estatura desigual",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Enseñanza clínica sostenible, modelado ergonómico y cuidado del residente durante la formación hospitalaria diaria.",
                        ),
                        "puntos": [
                            "La prevalencia de síntomas musculoesqueléticos en cirujanos en formación es extraordinariamente alta, encabezada por cuello, hombros, región lumbar, muñecas y pulgares. En cirugía abierta, ajusta la mesa quirúrgica para que las manos operen aproximadamente a la altura del codo flexionado a noventa grados, evitando encorvar la columna cervical hacia adelante durante horas o trabajar con hombros contraídos.",
                            "En laparoscopía la altura de mesa suele ser más baja porque el instrumental largo eleva los antebrazos: busca que los codos permanezcan cómodamente flexionados entre noventa y ciento veinte grados con los hombros completamente relajados, nunca elevados hacia las orejas. Si existe diferencia de estatura con el cirujano titular, pide bancos o plataformas estables para nivelar al más bajo en lugar de obligarlo a torcer la espalda durante todo el procedimiento.",
                            "Coloca el monitor laparoscópico directamente frente a tus ojos, en línea con tu torso y el eje de trabajo, evitando girar el cuello lateralmente durante todo el caso. El borde superior o centro de la pantalla debe ubicarse ligeramente por debajo de la horizontal —unos quince a treinta grados hacia abajo— para mantener la mirada neutra y reducir contractura cervical crónica y cefalea tensional.",
                            "Sostén las pinzas y portas sin hiperextender ni desviar cubitalmente la muñeca; usa ambos brazos para alternar tracción, apoya el pie de forma alterna sobre un descansapiés bajo si la cirugía se alarga y utiliza calzado cerrado con buen soporte de arco más tapetes antifatiga cuando estén disponibles. Ajustar la sala dos minutos antes de incidir te ahorra años de radiculopatía lumbar o cervical.",
                        ],
                    },
                    {
                        "titulo": "Microdescansos intraoperatorios, fatiga física y hábitos de longevidad",
                        "rotulos": [
                            "Microbreaks de uno a dos minutos",
                            "Estiramientos cervicales y escapulares",
                            "Hidratación, glucemia y descanso real",
                            "Fortalecimiento físico fuera de sala",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-bienestar-ergonomia",
                            "Recomendaciones prácticas de ergonomía física en quirófano, regulación del estrés y cultura de seguridad psicológica.",
                        ),
                        "puntos": [
                            "Las recomendaciones de ergonomía del American College of Surgeons destacan el valor de los microdescansos guiados (microbreaks): pausas breves de sesenta a noventa segundos cada veinte a cuarenta minutos durante cirugías prolongadas, sin romper la esterilidad ni perder el ritmo del caso. Sueltan la tensión isométrica continua que acumula microlesiones tendinosas, rigidez escapular y fatiga ocular.",
                            "Durante un microdescanso realiza una secuencia discreta y segura: suelta ligeramente la presión de los dedos, relaja hombros hacia abajo y atrás, realiza retracción cervical suave, flexiona y extiende tobillos para activar la bomba venosa y descansa la vista unos segundos enfocando un punto lejano. Estudios controlados confirman menor dolor lumbar y cervical sin prolongar el tiempo quirúrgico ni comprometer concentración.",
                            "Los hábitos básicos dentro de una guardia de veinticuatro horas sostienen el rendimiento fino: lleva agua y bebe entre casos, prioriza comidas reales con proteína y fibra en vez de azúcar líquida que provoca caídas bruscas de glucosa, y modera la cafeína durante las últimas seis a ocho horas previas a tu descanso para preservar el sueño profundo reparador tras la fatiga acumulada.",
                            "Fuera del hospital, un programa breve pero constante de ejercicio de fuerza dorsal, estabilidad de core, movilidad de cadera y condicionamiento cardiovascular protege mucho mejor tu columna que cualquier faja improvisada. Recuerda además usar protección visual y plomada adecuada ante fluoroscopía intraoperatoria, verificando el ajuste del collarín tiroideo y dosímetro personal durante cada procedimiento guiado por rayos X.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparoscopía compleja de tres horas notas que llevas el cuello girado 45 grados hacia un monitor muy alto, los hombros tensos y un dolor punzante entre las escápulas. ¿Qué cuatro ajustes inmediatos realizas?",
                            "respuesta": "Pides reubicar el monitor frente a tu eje visual y ligeramente por debajo de la horizontal, ajustas altura de mesa o banco para relajar hombros (codos 90–120°), ejecutas un microdescanso de 60–90 segundos con retracción cervical y escapular, y alternas suavemente el apoyo de los pies.",
                        },
                    },
                    {
                        "titulo": "Manejo del estrés agudo en guardia y prevención del síndrome de burnout",
                        "rotulos": [
                            "Las tres dimensiones del burnout",
                            "Regulación fisiológica ante crisis aguda",
                            "Descarga cognitiva y límites saludables",
                            "Atención profesional libre de estigma",
                        ],
                        "figura": fig_svg(
                            "cx-r1-b7-svg-bienestar-ergonomia",
                            "Herramientas de afrontamiento fisiológico del estrés en guardia y detección temprana del síndrome de burnout.",
                        ),
                        "puntos": [
                            "El síndrome de burnout ocupacional se caracteriza por tres dimensiones descritas clásicamente por Maslach: agotamiento emocional profundo, despersonalización o cinismo hacia pacientes y colegas, y sensación persistente de baja realización o ineficacia personal. Reconocer estos síntomas en ti o en un compañero no es un fallo de vocación, sino una alerta de sobrecarga crónica que requiere intervención temprana.",
                            "Durante una emergencia aguda —por ejemplo, una hemorragia inesperada o un código azul— tu sistema simpático puede estrechar la atención y bloquear el pensamiento secuencial. Aplica una técnica ultracorta de regulación fisiológica como la respiración táctica (inhalar cuatro segundos, sostener cuatro, exhalar cuatro, pausar cuatro) para recuperar voz calmada, precisión manual y liderazgo sereno.",
                            "Al salir de una guardia pesada practica un ritual consciente de cierre mental: entrega tus pendientes estructurados mediante I-PASS para evitar la hipervigilancia constante desde casa, desconecta las notificaciones laborales no urgentes cuando estés de descanso y reserva tiempo real para sueño, vínculos afectivos, alimentación y pasatiempos ajenos a la medicina que nutran tu identidad integral.",
                            "El malestar persistente —insomnio severo, tristeza profunda, pérdida de interés, consumo problemático de sustancias o ideas de desesperanza— exige buscar apoyo profesional confidencial sin temor ni vergüenza. Las iniciativas modernas del American College of Surgeons impulsan eliminar preguntas estigmatizantes sobre salud mental y ofrecer rutas seguras de acompañamiento psicológico y psiquiátrico para médicos en formación.",
                        ],
                    },
                    {
                        "titulo": "Seguridad psicológica en cirugía: aprender del error sin humillación",
                        "rotulos": [
                            "Definición de seguridad psicológica",
                            "Impacto directo en la seguridad clínica",
                            "Sesiones de morbimortalidad constructivas",
                            "Apoyo entre pares tras evento adverso",
                        ],
                        "puntos": [
                            "La seguridad psicológica en un servicio quirúrgico no significa bajar el nivel de exigencia ni evitar la crítica técnica; significa garantizar que cualquier residente, estudiante o enfermera pueda hacer una pregunta, admitir un límite, reportar un error temprano o señalar un riesgo de seguridad sin temor a ser humillado, ridiculizado o castigado arbitrariamente por su jerarquía.",
                            "En servicios dominados por el miedo y el maltrato verbal, los errores se ocultan hasta volverse catástrofes irreversibles porque nadie se atreve a levantar la mano a tiempo. En contraste, cuando el entorno ofrece respeto y retroalimentación firme pero constructiva, las complicaciones se detectan antes, la curva de aprendizaje se acelera y la retención del equipo quirúrgico mejora sustancialmente.",
                            "Las sesiones de morbimortalidad (M&M) son el laboratorio ético por excelencia de la cirugía. Un formato maduro analiza primero los factores de sistema, procesos y comunicación que facilitaron la complicación antes de emitir juicios individuales, evitando la cacería de brujas y formulando acciones concretas verificables que protejan al siguiente paciente que entre al hospital para una urgencia similar.",
                            "Todo residente que vive un evento adverso grave o la muerte inesperada de un paciente puede experimentar el fenómeno de la 'segunda víctima': culpa paralizante, recuerdos intrusivos, insomnio y pérdida de confianza clínica. Activar programas de apoyo entre pares (peer support) —conversar en confianza con otro residente o adscrito entrenado que valide la experiencia sin juzgarla— previene el aislamiento y acelera la recuperación emocional saludable.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el pase de visita, notas que un residente menor omitió por temor reportar una fiebre de 38.4 °C registrada a las 4:00 a. m. porque ayer recibió una burla pública por hacer una pregunta. ¿Qué daño clínico genera esa dinámica y cómo respondes como equipo?",
                            "respuesta": "Genera retraso diagnóstico potencialmente mortal en una sepsis o fuga posoperatoria por pérdida de seguridad psicológica. Priorizas primero valorar al paciente con calma, agradeces que el dato ya esté sobre la mesa y luego, en privado, refuerzas la expectativa clara de reportar siempre signos anormales sin temor a represalias.",
                        },
                    },
                    {
                        "titulo": "Síndrome del impostor, resiliencia realista y crecimiento durante el R1",
                        "rotulos": [
                            "Normalidad de la curva de transición",
                            "Separación entre error y valía personal",
                            "Autocompasión enfocada en mejora",
                            "Redes de mentoría y vida personal",
                        ],
                        "puntos": [
                            "Casi todos los residentes de primer año experimentan en algún momento el síndrome del impostor: la sensación de que saben menos que sus pares o de que 'no merecen estar ahí'. Recuerda que el salto de estudiante a médico responsable en guardia es abrupto y que la inseguridad inicial suele reflejar conciencia prudente de la responsabilidad, no incompetencia definitiva.",
                            "Aprende a separar con precisión tu desempeño en una tarea específica de tu valía como ser humano o futuro cirujano. Una retroalimentación dura sobre un nudo imperfecto o una nota incompleta es información valiosa para pulir una habilidad concreta, jamás un veredicto permanente sobre tu capacidad para llegar a ser un excelente especialista.",
                            "Cultiva una autocompasión orientada al crecimiento: en lugar de caer en autocrítica destructiva ('soy un desastre'), formula una pregunta práctica ('¿qué paso concreto haré distinto la próxima vez y a quién le pido que me observe?'). Comparar tu evolución únicamente contra quién eras hace tres meses refleja tu progreso real mucho mejor que compararte con un R4 experimentado.",
                            "Construye deliberadamente tu red de soporte: busca al menos un mentor clínico accesible para dudas técnicas y orientación vocacional, cultiva compañerismo genuino con tu generación de R1 evitando la competencia tóxica y mantén el contacto regular con familia o amigos fuera del hospital. Un cirujano con raíces firmes fuera de la bata toma mejores decisiones dentro del quirófano.",
                        ],
                    },
                    {
                        "titulo": "Compromiso del R1 frente al maltrato, límites saludables y futuro sostenible",
                        "rotulos": [
                            "Diferencia entre rigor docente y abuso",
                            "Canales institucionales de protección",
                            "Compromiso personal con generaciones menores",
                            "Bienestar como competencia profesional",
                        ],
                        "puntos": [
                            "Existe una frontera inequívoca entre la exigencia académica rigurosa y el maltrato o acoso laboral. Exigir estudio, puntualidad, preparación previa y precisión técnica en sala forma cirujanos seguros; en cambio, insultar, humillar públicamente, lanzar instrumental, discriminar o privar arbitrariamente de alimento y descanso constituye violencia inaceptable que perjudica tanto a los residentes como a los pacientes.",
                            "Conoce desde el inicio los canales confidenciales de protección de tu institución —jefatura de enseñanza, comité de bienestar, defensoría de derechos universitarios o comité de ética— y documenta de manera objetiva cualquier patrón sostenido de abuso o violación sistemática de seguridad. Buscar apoyo formal protege no solo tu integridad, sino la de toda la cohorte.",
                            "Recuerda que el ejemplo docente que decides encarnar hoy define la cultura quirúrgica de los próximos diez años. Cuando recibas internos o estudiantes de medicina en tu guardia, trata a cada uno con la dignidad, claridad y paciencia que hubieras deseado encontrar en tu primer día: la excelencia técnica y el trato humano jamás son excluyentes.",
                            "Asume tu bienestar físico, mental y relacional como una competencia profesional tan seria como anudar un vaso o interpretar una tomografía. El objetivo del primer año no es quemarte para sobrevivir hasta junio, sino construir bases clínicas, éticas y personales sólidas que te permitan ejercer una Cirugía General apasionante, segura y longeva durante décadas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Mapa práctico de ergonomía y bienestar sostenible para el R1 de Cirugía",
                    "columnas": ["Ámbito", "Riesgo frecuente en R1", "Acción preventiva inmediata"],
                    "filas": [
                        ["Laparoscopía", "Monitor alto/lateral y hombros elevados", "Monitor frente al eje, 15–30° abajo; codos 90–120° y banco si hace falta"],
                        ["Cirugía larga", "Contractura cervical/lumbar y fatiga", "Microbreaks de 60–90 s cada 20–40 min sin romper esterilidad"],
                        ["Guardia aguda", "Bloqueo por estrés y burnout progresivo", "Respiración 4-4-4-4, hidratación, entrega I-PASS y desconexión en descanso"],
                        ["Cultura de equipo", "Temor a reportar errores o segundas víctimas", "Seguridad psicológica, M&M sin humillación y apoyo entre pares (peer support)"],
                    ],
                },
                "banderas_rojas": [
                    "Ignorar dolor cervical, lumbar o de muñeca progresivo durante meses hasta desarrollar radiculopatía o limitación funcional.",
                    "Ocultar errores clínicos, signos vitales anormales o dudas técnicas por miedo a burlas o humillación en el pase de visita.",
                    "Normalizar señales de burnout severo, insomnio persistente, abuso de sustancias o ideas de desesperanza sin pedir ayuda profesional.",
                    "Confundir el maltrato verbal o el lanzamiento de instrumental en quirófano con 'exigencia formativa necesaria' en Cirugía General.",
                ],
                "perlas": [
                    "La mejor posición quirúrgica es aquella en la que puedes operar durante horas con cuello neutro, hombros relajados y codos cerca del cuerpo.",
                    "Los microdescansos guiados de 60 a 90 segundos cada 20–40 minutos reducen significativamente el dolor musculoesquelético sin alargar la cirugía.",
                    "El burnout tiene tres rostros: agotamiento emocional, despersonalización y baja realización; detectarlo a tiempo salva carreras y vidas.",
                    "Sin seguridad psicológica no existe verdadera seguridad del paciente: el miedo silencia las alertas tempranas que evitan catástrofes.",
                    "Cuidar tu salud física y emocional desde el R1 no es egoísmo: es una condición ética indispensable para operar con claridad y compasión durante décadas.",
                    "Pedir apoyo confidencial tras un evento adverso o ante síntomas persistentes de burnout protege tu recuperación como ser humano y la seguridad de tus futuros pacientes.",
                ],
            },
            "guion": {
                "entrada": "Llegamos a la última videoclase de Cirugía General R1. Después de revisar expedientes, consentimiento, trabajo en equipo y evidencia científica, cerramos con el recurso más importante de todo el quirófano: tú mismo. Hablemos de ergonomía, estrés, burnout y seguridad psicológica.",
                "puentes": [
                    "Comencemos por tu cuerpo en el quirófano: cómo ajustar mesa, altura y monitores en cirugía abierta y laparoscópica para prevenir lesiones tempranas.",
                    "Ahora sumemos los microdescansos intraoperatorios y los hábitos reales de guardia que sostienen tu energía y protegen tu columna a largo plazo.",
                    "Luego miremos de frente el estrés agudo y las tres caras del síndrome de burnout, con técnicas inmediatas de regulación y señales para pedir apoyo sin estigma.",
                    "En el cuarto segmento exploraremos la seguridad psicológica: cómo una cultura libre de humillación acelera tu aprendizaje y salva vidas en el hospital.",
                    "También pondremos nombre al síndrome del impostor y a la resiliencia realista que te permite crecer cada mes sin destruir tu autoestima.",
                    "Y cerraremos trazando la frontera clara entre rigor docente y maltrato, asumiendo tu bienestar como una auténtica competencia profesional desde el R1.",
                ],
                "cierre": "Felicidades por completar el Bloque 7 y todo el temario de Cirugía General R1. Cuida tu postura, pide ayuda a tiempo, trata con respeto a quienes aprenden junto a ti y construye una carrera quirúrgica que disfrutes por décadas.",
            },
            "tarjetas": [
                card("En cirugía laparoscópica, ¿a qué ángulo deben mantenerse flexionados los codos y cómo deben estar los hombros?", "Codos cómodamente flexionados entre 90° y 120° con los hombros completamente relajados, evitando elevarlos o encorvar la columna."),
                card("¿Dónde debe ubicarse idealmente el monitor laparoscópico respecto al eje visual del cirujano?", "Directamente frente al eje visual y torso del cirujano, aproximadamente 15° a 30° por debajo de la línea visual horizontal."),
                card("¿Qué son los microdescansos intraoperatorios (microbreaks) recomendados por el ACS y cada cuánto se realizan?", "Pausas breves de 60 a 90 segundos cada 20 a 40 minutos en cirugías prolongadas para estirar cuello, hombros y extremidades sin romper esterilidad."),
                card("¿Cómo se compensa una diferencia importante de estatura entre dos cirujanos frente a la misma mesa?", "Ajustando la mesa al cirujano más alto y colocando bancos o plataformas estables para nivelar al más bajo, manteniendo postura neutra en ambos."),
                card("¿Cuáles son las tres dimensiones clásicas del síndrome de burnout ocupacional (Maslach)?", "Agotamiento emocional, despersonalización (cinismo hacia pacientes o colegas) y sensación de baja realización o eficacia personal."),
                card("¿Cómo se aplica la técnica de respiración táctica en caja durante un evento de estrés agudo en guardia?", "Inhalar 4 segundos, sostener el aire 4 segundos, exhalar lentamente 4 segundos y pausar 4 segundos para regular la respuesta autonómica."),
                card("¿Qué es la seguridad psicológica dentro de un servicio quirúrgico?", "Un clima donde cualquier integrante puede hacer preguntas, admitir dudas o reportar errores y riesgos tempranos sin temor a humillación ni represalias."),
                card("¿Cómo se relaciona directamente la seguridad psicológica con la mortalidad hospitalaria?", "Sin miedo al castigo, los residentes reportan anomalías y errores antes de que escalen, permitiendo intervenciones oportunas que salvan vidas."),
                card("¿Qué se entiende por el fenómeno de la 'segunda víctima' en Cirugía General?", "El impacto emocional intenso (culpa, insomnio, duda clínica, aislamiento) que sufre un médico tras verse involucrado en un evento adverso grave o muerte inesperada."),
                card("¿Qué caracteriza a una sesión de morbimortalidad (M&M) constructiva frente a una punitiva?", "Analiza primero fallos de sistema, procesos y comunicación para generar mejoras concretas, en lugar de humillar o señalar culpables individuales."),
                card("¿Qué es el síndrome del impostor tan común durante los primeros meses de residencia quirúrgica?", "La sensación persistente de no estar a la altura pese a la capacidad objetiva; suele reflejar conciencia responsable ante la exigencia del nuevo rol."),
                card("¿Qué frontera separa el rigor formativo legítimo del maltrato laboral en la residencia?", "El rigor exige preparación y precisión con respeto; el maltrato usa humillación, insultos, agresión física o privación arbitraria de necesidades básicas."),
            ],
            "preguntas": [
                preg(
                    "Un R1 de cirugía refiere dolor cervical intenso después de cada colecistectomía laparoscópica porque mira un monitor colocado muy alto y a su derecha. ¿Cuál es la corrección ergonómica más efectiva?",
                    [
                        "Trabajar con los brazos aún más altos para compensar la inclinación cervical",
                        "Reubicar el monitor frente a su eje visual y unos 15° a 30° por debajo de la horizontal",
                        "Cruzar los pies y apoyar el peso en una sola pierna durante toda la intervención",
                        "Tomar analgésicos crónicos todos los días sin modificar la altura de mesa ni pantalla",
                    ],
                    1,
                    "Alinear el monitor directamente frente al torso y ligeramente bajo la horizontal elimina la rotación y extensión cervical sostenida.",
                ),
                preg(
                    "Según las recomendaciones del American College of Surgeons sobre ergonomía quirúrgica, ¿qué beneficio ofrecen los microdescansos guiados (60–90 s cada 20–40 min) en cirugías largas?",
                    [
                        "Obligan a cambiar estérilmente de bata y guantes cada media hora",
                        "Reducen significativamente el dolor musculoesquelético y la fatiga sin alargar de forma relevante el tiempo quirúrgico",
                        "Duplican la duración promedio de la anestesia general en todos los procedimientos",
                        "Solo son útiles en cirugía robótica pero ineficaces en laparoscopía o cirugía abierta",
                    ],
                    1,
                    "Los microbreaks interrumpen la contracción isométrica continua y alivian cuello, hombros y región lumbar sin perder eficiencia operatoria.",
                ),
                preg(
                    "Un residente de primer año nota que lleva semanas exhausto, habla de sus pacientes con cinismo creciente y siente que nada de lo que hace sirve. ¿Qué entidad clínica sugiere este perfil?",
                    [
                        "Síndrome del impostor benigno aislado",
                        "Síndrome de burnout con sus tres dimensiones (agotamiento, despersonalización y baja realización)",
                        "Reflejo normal obligatorio que debe ignorarse durante los cuatro años",
                        "Intoxicación aguda por exceso de microdescansos",
                    ],
                    1,
                    "La tríada de agotamiento emocional, despersonalización y baja eficacia personal define clásicamente el síndrome de burnout.",
                ),
                preg(
                    "Durante una urgencia crítica en sala, sientes palpitaciones intensas y bloqueo mental momentáneo antes de dar una indicación. ¿Qué estrategia fisiológica inmediata te ayuda a recuperar control?",
                    [
                        "Aumentar la velocidad de tu habla y gritar más fuerte al equipo",
                        "Ejecutar un ciclo breve de respiración táctica (4-4-4-4) antes de emitir una orden clara en bucle cerrado",
                        "Abandonar el quirófano sin avisar durante veinte minutos",
                        "Ocultar tu estrés y tomar una decisión impulsiva sin verificar dosis",
                    ],
                    1,
                    "La respiración controlada desacelera la activación simpática excesiva y restaura claridad ejecutiva en pocos segundos.",
                ),
                preg(
                    "¿Cuál de las siguientes prácticas refleja una cultura genuina de seguridad psicológica en un servicio de Cirugía General?",
                    [
                        "Ridiculizar públicamente al R1 que pregunta una duda anatómica antes de una incisión",
                        "Permitir que cualquier miembro del equipo señale un riesgo o admita un límite sin temor a humillación, acompañado de retroalimentación respetuosa",
                        "Exigir que nadie reporte complicaciones menores para mejorar artificialmente las estadísticas",
                        "Limitar las sesiones de morbimortalidad únicamente a asignar castigos individuales",
                    ],
                    1,
                    "La seguridad psicológica combina altos estándares técnicos con respeto y apertura para alertar riesgos y aprender sin humillación.",
                ),
                preg(
                    "Tras una complicación quirúrgica grave e inesperada, un residente experimenta culpa abrumadora, insomnio y pérdida de confianza clínica (fenómeno de 'segunda víctima'). ¿Cuál es la mejor intervención?",
                    [
                        "Aislarse y no comentar el tema con nadie para demostrar fortaleza",
                        "Participar en apoyo entre pares (peer support) y, si persiste el malestar, acceder a atención profesional confidencial sin estigma",
                        "Cambiar de especialidad impulsivamente al día siguiente del evento",
                        "Culpar de inmediato a enfermería o a otro servicio para aliviar la tensión interna",
                    ],
                    1,
                    "El apoyo entre pares y el acompañamiento profesional oportuno protegen la salud mental del residente y favorecen su recuperación clínica.",
                ),
                preg(
                    "Un cirujano experimentado con estatura de 1.85 m opera con un R1 de 1.60 m en cirugía abierta. ¿Cuál ajuste ergonómico es correcto?",
                    [
                        "Dejar la mesa ajustada al R1 obligando al adscrito a encorvarse todo el caso",
                        "Ajustar la mesa al cirujano más alto y colocar un banco estable bajo los pies del R1 para nivelar sus codos a la altura óptima",
                        "Pedir al R1 que opere en puntas durante tres horas para fortalecer las pantorrillas",
                        "Trabajar ambos con los brazos extendidos por arriba del pecho",
                    ],
                    1,
                    "Nivelar al integrante de menor estatura con un banco estable mantiene alineación lumbar y escapular óptima en ambos cirujanos.",
                ),
                preg(
                    "¿Cuál afirmación distingue correctamente el rigor académico quirúrgico del maltrato laboral?",
                    [
                        "Lanzar pinzas o insultar en quirófano mejora la memoria anatómica a largo plazo",
                        "El rigor docente exige preparación, puntualidad y precisión con trato digno; el abuso utiliza humillación, agresión o privación arbitraria",
                        "Cualquier corrección técnica en privado debe considerarse acoso laboral",
                        "El residente no dispone de canales institucionales confidenciales para reportar violencia",
                    ],
                    1,
                    "Exigencia alta y respeto humano son complementarios; la violencia y la humillación dañan al residente y comprometen la seguridad del paciente.",
                ),
            ],
            "caso": {
                "titulo": "Sexto mes del R1: ergonomía, estrés de guardia y seguridad psicológica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Inicias una colecistectomía y exploración laparoscópica prolongada con un compañero más alto. El monitor quedó colocado muy alto y lateral respecto a ti; sientes tensión en el cuello desde el minuto quince. ¿Qué decides hacer antes de avanzar más?",
                        "opciones": [
                            {
                                "t": "Aguantar callado tres horas para no parecer incómodo ni interrumpir el inicio de la cirugía",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error ergonómico: ignorar una postura forzada genera contractura cervical temprana y reduce tu precisión fina.",
                            },
                            {
                                "t": "Pedir con cortesía ajustar el monitor frente a tu línea visual (15–30° abajo), solicitar un banco estable si hay desnivel y acordar un microdescanso de 60 segundos cada 30 minutos",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente autocuidado profesional: dos minutos de ajuste ergonómico protegen tu columna y mejoran el desempeño de todo el equipo.",
                            },
                            {
                                "t": "Abandonar el campo estéril a mitad de la disección sin avisar para estirar en el pasillo",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inseguro: los microdescansos se realizan de forma coordinada y manteniendo intacta la esterilidad.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Una semana después, tras una guardia difícil donde falleció un paciente de trauma que operaste, notas insomnio, culpa intensa y una sensación de agotamiento emocional profundo. ¿Cómo enfrentas esta experiencia de 'segunda víctima'?",
                        "opciones": [
                            {
                                "t": "Encerrarte en silencio, aumentar el consumo de café para no pensar y ocultar el malestar a todo el servicio",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Riesgo alto: el aislamiento y la privación de sueño aceleran el burnout y la pérdida de confianza profesional.",
                            },
                            {
                                "t": "Conversar de forma confidencial con un compañero o mentor entrenado en apoyo entre pares, revisar objetivamente el caso en la M&M constructiva y acudir a apoyo profesional si persisten los síntomas",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Respuesta madura y valiente: transformas el duelo clínico en aprendizaje compartido protegiendo tu salud mental.",
                            },
                            {
                                "t": "Autojustificarte culpando agresivamente a otros servicios para no revisar nada del caso",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Reacción defensiva que impide procesar el duelo emocional y bloquea las mejoras sistémicas reales.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Dos meses más tarde ya eres un R1 más sólido y recibes a un interno nuevo que comete una duda básica en el pase de visita y confiesa temer equivocarse contigo. ¿Qué cultura decides modelar?",
                        "opciones": [
                            {
                                "t": "Burlarte frente al grupo para 'forjarle carácter' igual que en anécdotas antiguas",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Perpetúa el maltrato y la ocultación de errores, dañando directamente a futuros pacientes.",
                            },
                            {
                                "t": "Corregir el concepto técnico con precisión y firmeza en un tono respetuoso, agradecer que preguntara a tiempo y reforzar que en este equipo siempre se reportan dudas o alarmas sin miedo",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Liderazgo quirúrgico ejemplar: conjugas excelencia académica con seguridad psicológica real para tus futuros compañeros y pacientes.",
                            },
                            {
                                "t": "Dejar de enseñarle y resolver todo solo para ahorrar tiempo",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Omisión formativa: la docencia escalonada segura forma equipos más confiables y alivia la carga asistencial a mediano plazo.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Módulo y bloque completados con excelencia. Integraste ergonomía física en quirófano, autocuidado frente a la 'segunda víctima' y creación activa de seguridad psicológica.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACS — Surgical Ergonomics Recommendations & Training Program", "anio": 2024, "url": "https://www.facs.org/for-medical-professionals/education/programs/surgical-ergonomics-training-program/"},
                {"nombre": "ACS — Surgeon Well-Being Program & Peer Support Coalition", "anio": 2024, "url": "https://www.facs.org/for-medical-professionals/practice-management/surgeon-well-being/"},
                {"nombre": "AHRQ — TeamSTEPPS 3.0 Program (cultura de seguridad y comunicación en equipo)", "anio": 2023, "url": "https://www.ahrq.gov/teamstepps-program/index.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(7, build_lessons(), anio="R1")
