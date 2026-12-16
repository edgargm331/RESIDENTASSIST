"""Generador de TyO R4 Bloque 6: Gestión Quirúrgica, Calidad, Economía y Marco Médico-Legal.
Produce apps/study/galeria/tyo-r4-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r4_helpers import card, fig_png, fig_svg, preg, save_r4_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r4-ges-servicios-quirofano",
        "Gestión de servicios de Traumatología y Ortopedia, quirófano y bancos de hueso",
        "Eficiencia de quirófano (FCOTS/TOT) · Listas de espera · Osteosíntesis · Banco de tejidos",
        [
            ("Métricas Quirófano", "FCOTS (inicio puntual del primer caso >=85 %) · TOT (tiempo de recambio entre cirugías <=25–30 min) · Tasa de cancelación el mismo día (<5 %)", "La causa #1 evitable de cancelación en ortopedia es la falta de implante completo/estéril o falta de valoración preoperatoria oportuna."),
            ("Listas de Espera", "Priorización clínica transparente por urgencia y deterioro funcional (fractura cadera <48 h > sarcoma > radiculopatía progresiva > artroplastia electiva)", "La gestión activa evita que fracturas diferidas evolucionen a maluniones o que pacientes electivos pierdan ventana preoperatoria."),
            ("Logística Implantes", "Sistemas de consignación vs inventario propio · Verificación 24–48 h antes ('huddle' quirúrgico) de placas, tornillos, tamaños y CEyE", "Mantener bandejas estandarizadas y reducidas ahorra esterilización, tiempo de enfermería y errores de armado."),
            ("Banco de Hueso", "Aloinjerto liofilizado/fresco-congelado (-80 °C): requiere licencia sanitaria COFEPRIS, trazabilidad donante-receptor y serologías completas", "Cadena de frío ininterrumpida y registro obligatorio en expediente del código de tejido implantado para biovigilancia."),
        ],
        nota="Un servicio de ortopedia de alta calidad no solo opera bien dentro de la sala: planifica 48 horas antes los implantes, inicia puntual y prioriza sus listas de espera con equidad clínica.",
    )
    write_clinical_svg(
        "r4-ges-economia-implantes",
        "Economía de la salud, costo-efectividad de implantes y ética profesional",
        "ICER / AVAC (QALY) · Compras consolidadas · TDABC · Ética en práctica privada",
        [
            ("Evaluación Económica", "Costo-efectividad (ICER = ΔCosto / ΔAVAC [QALY]): mide cuánto cuesta ganar un año de vida ajustado por calidad", "La artroplastia total de cadera y rodilla son de las intervenciones más costo-efectivas de toda la medicina moderna."),
            ("Compras Consolidadas", "Estandarizar 2–3 sistemas probados por volumen (matriz precio-techo) reduce hasta 30–50 % el costo de prótesis sin bajar calidad", "Separar la selección basada en evidencia (registros/ODEP) de preferencias sin respaldo mejora sostenibilidad hospitalaria."),
            ("Costeo Real (TDABC)", "El costo real de un episodio incluye implante + tiempo de sala + estancia + rehabilitación + costo de complicaciones/reingresos", "Un implante 'barato' con alta tasa de revisión a 3 años resulta muchísimo más caro para el sistema que uno validado."),
            ("Ética y Conflictos", "Transparencia absoluta en honorarios y proveedores · Prohibidas comisiones ocultas por implantar una marca específica ('kickbacks')", "Indicar cirugías innecesarias o sobreindicar tecnología sin evidencia vulnera la bioética y destruye la confianza social."),
        ],
        nota="La medicina basada en valor (Value-Based Healthcare) se define como Resultados Clínicos Relevantes para el Paciente divididos entre el Costo Total del Ciclo de Atención.",
    )
    write_clinical_svg(
        "r4-ges-seguridad-adversos",
        "Seguridad del paciente, eventos centinela y comunicación honesta de errores",
        "Lista OMS y sitio correcto · Evento centinela · Análisis causa-raíz (RCA) · Cultura justa",
        [
            ("Prevención Primaria", "Marcaje inequívoco del sitio y lateralidad con el paciente despierto + Lista de Verificación OMS (Entrada, Pausa Quirúrgica y Salida)", "Los 'never events' ortopédicos (sitio/lado equivocado, implante incorrecto, cuerpo extraño retenido) son 100 % prevenibles con disciplina de pausa."),
            ("Evento Centinela", "Evento adverso inesperado que causa muerte, daño físico permanente o riesgo grave (p. ej. cirugía en extremidad errónea, error de nivel espinal)", "Requiere atención clínica inmediata del daño, preservación de insumos/registros y notificación institucional sin ocultar información."),
            ("Análisis Causa-Raíz", "Enfoque sistémico (modelo del queso suizo de Reason, diagrama de Ishikawa y '5 porqués'): busca fallas de procesos, no chivos expiatorios", "Cultura justa: distingue error humano involuntario (corregir sistema), conducta de riesgo (reentrenar) y conducta temeraria (sancionar)."),
            ("Comunicación Honesta", "Revelación abierta (Open Disclosure): explicar hechos verificados con empatía, ofrecer disculpa sincera, detallar plan de corrección y seguimiento", "La transparencia temprana reduce el trauma emocional del paciente, protege la relación terapéutica y disminuye litigios por ocultamiento."),
        ],
        nota="La pausa quirúrgica (time-out) no es un trámite burocrático: es la última barrera activa que impide operar el lado, el nivel vertebral o el implante equivocado.",
    )
    write_clinical_svg(
        "r4-ges-medico-legal",
        "Marco médico-legal, peritaje, incapacidades (LFT/IMSS) y NOM-004 en México",
        "NOM-004 expediente · Consentimiento · LFT Art. 514 · Lex Artis · CONAMED",
        [
            ("NOM-004 Expediente", "Propiedad de la institución, resguardo mínimo 5 años: notas legibles, sin abreviaturas confusas, fecha/hora, firma y sin tachaduras ni alteraciones", "En juicio, 'lo que no está escrito en el expediente no se hizo': registrar estado neurovascular pre y posoperatorio salva pacientes y defensas."),
            ("Consentimiento", "Proceso informativo y documento firmado por paciente y dos testigos: diagnóstico, beneficios, riesgos específicos, alternativas y derecho a revocar", "Solo se omite en urgencia vital inmediata con incapacidad del paciente y ausencia de representante (documentar con dos médicos)."),
            ("Incapacidad LFT/IMSS", "Temporal (IT), Permanente Parcial (IPP, valuada con tabla LFT Art. 514 según pérdida de movilidad/amputación) y Permanente Total (IPT)", "Distinguir siempre riesgo de trabajo (accidente en centro laboral o en trayecto) frente a enfermedad general: cambia subsidio y pensión."),
            ("Responsabilidad", "Se juzga apego a la Lex Artis ad hoc (obligación de medios, no de resultados); vías: conciliación (CONAMED), civil, administrativa y penal", "El peritaje ortopédico debe ser objetivo, técnico, basado en exploración verificable e imagen, sin juicios de valor ni parcialidad."),
        ],
        nota="El mejor escudo médico-legal del ortopedista es la combinación de buena comunicación empática, apego a la Lex Artis, consentimiento específico y expediente completo bajo NOM-004.",
    )
    write_clinical_svg(
        "r4-ges-regulacion-cofepris",
        "Regulación sanitaria en México: COFEPRIS, implantes, tecnovigilancia y CSG",
        "Registro sanitario Clase III · NOM-240 tecnovigilancia · NOM-241 · Certificación CSG",
        [
            ("Clasificación COFEPRIS", "Dispositivos médicos según riesgo (LGS Art. 262): Clase I (bajo), Clase II (riesgo moderado/corto plazo), Clase III (implantes permanentes >30 días)", "Toda prótesis, placa, clavo, tornillo o sustituto óseo implantable en México es Clase III y EXIGE registro sanitario vigente de COFEPRIS."),
            ("Tecnovigilancia", "NOM-240-SSA1: vigilancia poscomercialización de incidentes adversos con dispositivos médicos (fractura prematura de implante, empaque no estéril)", "Todo profesional de la salud tiene obligación de reportar incidentes adversos al Comité/Unidad de Tecnovigilancia y al sistema COFEPRIS."),
            ("Trazabilidad / Lote", "Conservación de etiquetas de lote/serie en expediente y hoja de enfermería + aviso al paciente (tarjeta de implante)", "Imprescindible ante alertas sanitarias o retiros del mercado ('recalls') y para prohibir el reúso ilegal de material desechable."),
            ("Certificación CSG", "Modelo Único de Evaluación de la Calidad / Consejo de Salubridad General: Metas Internacionales de Seguridad del Paciente (MISP)", "MISP 1 identificación, MISP 4 cirugía segura, MISP 5 higiene de manos y prevención de IAAS; NOM-016 infraestructura hospitalaria."),
        ],
        nota="Implantar un dispositivo médico Clase III sin registro sanitario vigente de COFEPRIS o reutilizar un insumo de un solo uso sin validación constituye una falta sanitaria y legal grave.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "r4-ges-servicios-quirofano",
            "numero": 1,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Gestión de servicios de Traumatología y Ortopedia",
            "subtitulo": "Eficiencia de quirófano, manejo de listas de espera, logística de bancos de hueso e insumos de osteosíntesis",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Métricas FCOTS/TOT, priorización de listas, consignación de implantes, bancos de hueso y control ambiental",
            "preguntaInicial": "A las 7:30 a. m., con una paciente lista para revisión de cadera, el proveedor entrega tres cajas de implantes en consignación sin esterilizar y propone un ciclo rápido ('flash') de 10 minutos: ¿qué decides y qué trazabilidad exige implantar un aloinjerto de banco de hueso?",
            "resumen": {
                "intro": "Un servicio de Traumatología y Ortopedia de excelencia no se define únicamente por la destreza técnica dentro de la sala de operaciones, sino por su capacidad organizativa para llevar al paciente correcto, con el implante exacto y en la ventana biológica óptima, sin cancelar cirugías ni desperdiciar recursos escasos. Al egresar como especialista —y desde tu rol de R4 coordinando programación quirúrgica— dominarás los indicadores clave de eficiencia de quirófano, los criterios éticos para priorizar listas de espera, la logística de consignación de implantes y las exigencias sanitarias de los bancos de hueso y tejidos.",
                "secciones": [
                    {
                        "titulo": "Indicadores clave de eficiencia de quirófano en ortopedia",
                        "rotulos": ["FCOTS >=85 %", "Recambio <=30 min", "Cancelaciones <5 %"],
                        "figura": fig_svg("r4-ges-servicios-quirofano", "Tablero de gestión quirúrgica: métricas de eficiencia, listas de espera, logística de implantes y bancos de hueso."),
                        "puntos": [
                            "El quirófano es simultáneamente el mayor motor clínico y el centro de costos más elevado de un hospital; cada minuto improductivo retrasa atención urgente y satura las listas de espera.",
                            "Los cuatro indicadores operativos estándar incluyen: inicio puntual del primer caso del día (First Case On-Time Start, FCOTS, meta >=85 %), tiempo de recambio entre cirugías (Turnover Time, TOT, meta <=25–30 minutos con limpieza terminal estandarizada y procesamiento paralelo), utilización real del bloque asignado (meta 80–85 %) y tasa de cancelación el mismo día (meta <5 %).",
                            "En Traumatología y Ortopedia, el principal cuello de botella no suele ser la habilidad del cirujano, sino las demoras evitables preoperatorias: falta de valoración anestésica o de medicina interna, omisión de suspensión de anticoagulantes, ausencia de sangre cruzada o llegada tardía del instrumental de osteosíntesis.",
                            "Instituir una reunión breve de verificación 24 a 48 horas antes ('surgical huddle') entre ortopedia, enfermería quirúrgica, anestesiología y proveedores de implantes reduce drásticamente las cancelaciones de último minuto y garantiza que las bandejas lleguen a la CEyE con tiempo suficiente para esterilización validada.",
                            "El 'procesamiento paralelo' —colocar bloqueos regionales en una sala de inducción mientras se limpia el quirófano y contar con listas de preferencias actualizadas por cirujano— permite operar un caso adicional por turno sin apresurar el acto quirúrgico ni comprometer la seguridad.",
                            "Registrar los tiempos exactos de cada fase (entrada a sala, fin de anestesia, incisión, cierre, salida y limpieza) en un tablero transparente permite identificar cuellos de botella reales —por ejemplo, demora en camillería o falta de arco en C disponible— en lugar de repartir culpas subjetivas entre departamentos."
                        ]
                    },
                    {
                        "titulo": "Gestión transparente y priorización clínica de listas de espera",
                        "rotulos": ["Ventana biológica", "Trauma dedicado", "Equidad clínica"],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Organización eficiente de salas de trauma dedicado y cirugía electiva limpia."),
                        "puntos": [
                            "La demanda ortopédica combina urgencias no programables (fracturas expuestas, síndromes compartimentales, luxaciones, fracturas de cadera) con patología electiva de alta carga de discapacidad (artrosis avanzada, deformidades, lesiones deportivas).",
                            "Una práctica organizativa respaldada por evidencia internacional es disponer de una 'sala de trauma dedicado' matutina separada de los quirófanos de cirugía electiva limpia: evita suspender artroplastias programadas cada vez que llega una fractura y reduce las cirugías de trauma innecesarias en horario nocturno donde la fatiga eleva complicaciones.",
                            "La priorización de la lista de espera debe basarse en criterios clínicos objetivos y auditables, no en orden arbitrario: 1) emergencias vitales/extremidad en horas (síndrome compartimental, lesión vascular, fractura expuesta, artritis séptica, cauda equina); 2) urgencias de ventana corta <24–48 h (fractura de cadera geriátrica, fractura de cuello femoral joven, inestabilidad espinal); 3) prioridad oncológica y neurológica progresiva; 4) electivos ordenados por severidad funcional y tiempo de espera.",
                            "El retraso prolongado de fracturas periarticulares o diafisarias más allá de 2–3 semanas por falta de implante o sala transforma una osteosíntesis estándar en una cirugía compleja de callo vicioso con mayor sangrado y peores resultados funcionales.",
                            "Mantener listas depuradas y comunicación periódica con los pacientes en espera evita pérdidas de vigencia de estudios preoperatorios y mejora la confianza institucional.",
                            "En servicios de alto volumen, crear una clínica de optimización preoperatoria 4 a 6 semanas antes de artroplastia electiva (corrección de anemia ferropénica, control de HbA1c <7.5–8 %, cese de tabaco y saneamiento dental/cutáneo) evita cancelaciones tardías y reduce drásticamente complicaciones posoperatorias."
                        ]
                    },
                    {
                        "titulo": "Logística de insumos de osteosíntesis, consignación y CEyE",
                        "rotulos": ["Consignación vs stock", "Tiempos de CEyE", "Racionalización de bandejas"],
                        "figura": fig_png("bases-nb3-biomateriales", "Estandarización de implantes, cajas de osteosíntesis y gestión de materiales quirúrgicos."),
                        "puntos": [
                            "La traumatología depende de cientos de tamaños de placas, tornillos, clavos intramedulares y componentes protésicos; ningún hospital puede comprar de contado todo el catálogo sin inmovilizar capital ni sufrir caducidades.",
                            "Los modelos de abastecimiento combinan inventario propio para insumos de alta rotación y urgencias (fijadores externos, tornillos canulados, clavos femorales/tibiales estándar, hemiartroplastias) con esquemas de consignación o renta por evento ('loaner trays') para implantes de especialidad y revisión.",
                            "Una falla crítica de seguridad es recibir cajas en consignación la misma mañana de la cirugía y recurrir a esterilización de uso inmediato ('flash sterilization'); las guías de control de infecciones exigen entrega con al menos 24–48 horas de anticipación para lavado enzimático completo, inspección, empaque y ciclo estándar con indicador biológico en la CEyE.",
                            "La racionalización de bandejas (eliminar instrumentos duplicados que nadie usa) disminuye el peso ergonómico para enfermería (<11 kg por charola), reduce costos de reprocesamiento, acorta el conteo de instrumental y disminuye perforaciones de envolturas estériles.",
                            "Antes de anestesiar al paciente, la enfermera instrumentista y el cirujano deben confirmar la presencia física del implante principal, medidas adyacentes (una talla arriba y una abajo), brocas nuevas y el instrumental de extracción en casos de revisión.",
                            "En cirugía de revisión protésica o retiro de material antiguo, la gestión de logística comienza semanas antes solicitando la hoja quirúrgica original para confirmar marca, geometría de destornilladores (hexagonal, estrella/Torx, medidas en pulgadas vs milímetros) y preparar juegos universales de extracción de tornillos barridos."
                        ]
                    },
                    {
                        "titulo": "Gestión de bancos de hueso y tejidos musculoesqueléticos",
                        "rotulos": ["Tamizaje serológico", "Cadena de frío -80 °C", "Biovigilancia"],
                        "figura": fig_svg("r4-ges-servicios-quirofano", "Requisitos sanitarios de almacenamiento, descongelación y trazabilidad de aloinjertos óseos y tendinosos."),
                        "puntos": [
                            "Los aloinjertos musculoesqueléticos (hueso esponjoso morcelizado, cabezas femorales, aloinjertos estructurales corticales, injertos osteocondrales frescos y aloinjertos tendinosos para ligamentos) son herramientas esenciales en revisión protésica, oncología y medicina deportiva.",
                            "En México, los bancos de tejidos requieren licencia sanitaria específica de COFEPRIS y vigilancia del CENATRA, con estricto tamizaje clínico-epidemiológico del donante y pruebas serológicas y de ácidos nucleicos (NAT) para VIH, hepatitis B y C, sífilis y HTLV para minimizar el riesgo de transmisión infecciosa.",
                            "Existen dos presentaciones principales: aloinjertos liofilizados (deshidratados, conservables a temperatura ambiente, rehidratables en sala, con menor resistencia mecánica estructural) y aloinjertos fresco-congelados (conservados a -70 °C a -80 °C en ultracongeladores monitoreados 24/7 con alarma y respaldo eléctrico, que preservan mejor resistencia biomecánica).",
                            "Los aloinjertos osteocondrales frescos (para defectos focales de rodilla) NO se congelan (se conservan refrigerados a 4 °C en medio nutritivo) y tienen una ventana estrecha de viabilidad condrocitaria de 14 a 28 días desde la procuración.",
                            "Cada aloinjerto implantado exige trazabilidad bidireccional obligatoria: el código único del tejido y el banco de origen deben asentarse en el expediente del receptor y reportarse al banco para garantizar biovigilancia en caso de detectarse posteriormente una infección transmisible en otro receptor del mismo donante.",
                            "Durante la descongelación en quirófano de un aloinjerto fresco-congelado debe usarse solución salina estéril tibia controlada siguiendo estrictamente las instrucciones del banco (jamás agua hirviendo ni recongelación de sobrantes), tomando un hisopado/cultivo de control solo conforme al protocolo institucional para evitar falsos positivos contaminantes."
                        ]
                    },
                    {
                        "titulo": "Control de infecciones y disciplina ambiental en quirófano ortopédico",
                        "rotulos": ["Tráfico en sala", "Presión positiva", "Temperatura y aire"],
                        "figura": fig_png("asepsia-nb3-vestido-quirurgico", "Control del ambiente quirúrgico, barreras estériles y reducción de tráfico de puertas en cirugía con implantes."),
                        "puntos": [
                            "En cirugía de implantes ortopédicos, la contaminación aérea de la herida se correlaciona directamente con el número de personas presentes en quirófano y el número de aperturas de puertas durante el procedimiento.",
                            "Los estándares de ingeniería hospitalaria (NOM-016-SSA3 y recomendaciones internacionales) exigen presión positiva en el quirófano respecto al pasillo, filtración HEPA, al menos 20 renovaciones de aire por hora, temperatura controlada (18–22 °C) y humedad relativa de 30–60 %.",
                            "Mantener normotermia del paciente (>36 °C con mantas de aire caliente), glucemia controlada (<180 mg/dL) y administración oportuna de profilaxis antibiótica (cefazolina en los 30–60 minutos previos a la incisión, con redosificación cada 4 h o ante sangrado >1.5 L) son medidas de gestión verificables en cada turno.",
                            "Establecer una política estricta de 'puertas cerradas durante artroplastia' —usando intercomunicador y llevando todo el material previsto antes de la incisión— reduce significativamente el conteo de partículas bacterianas en el campo estéril.",
                            "La vigilancia epidemiológica activa de tasas de infección de sitio quirúrgico (ISQ) estratificadas por procedimiento (artroplastia primaria, fractura de cadera, columna instrumentada) permite detectar brotes tempranamente y auditar fallas en la CEyE o en la técnica antiséptica.",
                            "Las guías recientes de prevención de ISQ (OMS, CDC e ICM) coinciden en que el flujo laminar por sí solo no sustituye a las medidas fundamentales de gestión ambiental: profilaxis antibiótica oportuna ajustada por peso, antisepsia cutánea con clorhexidina alcohólica, normotermia, control glucémico y restricción estricta del tráfico en sala."
                        ]
                    },
                    {
                        "titulo": "Transformación hacia servicios de alto desempeño (Lean y cultura de datos)",
                        "rotulos": ["Metodología Lean", "Tablero mensual", "Trabajo en equipo"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Ciclo de mejora continua en gestión de servicios ortopédicos basado en indicadores objetivos."),
                        "puntos": [
                            "La aplicación de principios Lean en un servicio de ortopedia consiste en mapear el flujo del paciente desde urgencias o consulta hasta el alta, eliminando pasos que no agregan valor (esperas innecesarias de autorización, estudios repetidos, búsquedas de insumos) sin sacrificar rigor clínico.",
                            "Un tablero mensual conciso revisado en sesión de servicio —con 6 a 8 indicadores clave (tiempo a cirugía en fractura de cadera, tasa de ISQ, FCOTS, cancelaciones evitables, reingresos a 30 días y estancia media)— alinea a cirujanos, residentes, enfermería y administración en metas compartidas.",
                            "La integración de protocolos de recuperación acelerada (ERAS) en artroplastia y fractura de cadera (vía ortogeriátrica) reduce la estancia hospitalaria en 1 a 3 días, libera camas para urgencias y disminuye complicaciones médicas como delirio, neumonía y úlceras por presión.",
                            "En servicios académicos, coordinar la distribución equitativa de quirófanos asegura que la eficiencia operativa conviva armónicamente con la enseñanza quirúrgica supervisada de los residentes.",
                            "Un jefe de servicio o médico adscrito con competencias sólidas de gestión protege tanto la calidad asistencial de sus pacientes como el bienestar y la sostenibilidad operativa de su equipo.",
                            "Implementar contratos de nivel de servicio (SLA) claros con los proveedores de implantes —definiendo plazos obligatorios de entrega a CEyE, soporte técnico autorizado sin invadir decisiones médicas y penalizaciones por cajas incompletas— profesionaliza el abastecimiento de cualquier hospital público o privado."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Indicadores operativos de referencia para un servicio de TyO",
                    "columnas": ["Indicador", "Meta recomendada", "Acción correctiva principal si se desvía"],
                    "filas": [
                        ["Inicio puntual 1.er caso (FCOTS)", ">=85 %", "Huddle 48 h antes + llegada temprana de paciente y anestesia"],
                        ["Tiempo de recambio (TOT)", "<=25–30 min", "Limpieza estandarizada + procesamiento paralelo en inducción"],
                        ["Cancelación el mismo día", "<5 %", "Clínica preanestésica + verificación física de implantes 24 h antes"],
                        ["Fractura de cadera <48 h", ">=85–90 %", "Sala de trauma dedicado matutina + vía ortogeriátrica"],
                        ["Bandejas en consignación", "Entrega >=24–48 h antes", "Prohibir esterilización flash de rutina; acuerdo estricto con proveedor"],
                        ["Aloinjerto óseo congelado", "-70 °C a -80 °C + registro", "Ultracongelador con alarma + trazabilidad bidireccional obligatoria"]
                    ]
                },
                "banderas_rojas": [
                    "Aceptar cajas de implantes en consignación minutos antes de operar y recurrir rutinariamente a esterilización de uso inmediato ('flash'): eleva el riesgo de infección profunda.",
                    "Iniciar una cirugía electiva o de revisión sin confirmar físicamente que están estériles todas las tallas del implante y los extractores necesarios.",
                    "Implantar aloinjerto óseo o tendinoso sin licencia sanitaria del banco de origen, sin verificar integridad de la cadena de frío o sin registrar su código de trazabilidad en el expediente.",
                    "Mantener puertas abiertas y alto tráfico de personas no esenciales dentro del quirófano durante una artroplastia o instrumentación espinal."
                ],
                "perlas": [
                    "La herramienta más eficaz para bajar las cancelaciones del mismo día a <5 % es una breve junta de verificación ('huddle') 24–48 horas antes con enfermería, anestesia y logística de implantes.",
                    "Una sala de trauma dedicado matutina protege tanto a los pacientes electivos (sin suspensiones) como a los politraumatizados (menos cirugía nocturna con fatiga).",
                    "Recuerda la diferencia térmica de aloinjertos: liofilizado = temperatura ambiente; fresco-congelado = -80 °C; osteocondral fresco = refrigerado a 4 °C (máximo 14–28 días).",
                    "Solicitar la hoja quirúrgica original semanas antes de una cirugía de revisión o retiro de material antiguo permite prever la geometría exacta de destornilladores, extractores de vástago y tallas de respaldo evitando demoras críticas en sala.",
                    "Medir mensualmente un tablero compacto de seis indicadores (FCOTS, tiempo de recambio, cancelaciones, cadera <48 h, infecciones de sitio quirúrgico y estancia media) convierte las intuiciones subjetivas en mejoras operativas verificables."
                ]
            },
            "guion": {
                "entrada": "Iniciamos el sexto bloque de cuarto año, dedicado a gestión quirúrgica, economía de la salud, seguridad del paciente y marco médico-legal. En este primer tema veremos cómo dirigir y optimizar un servicio de Traumatología y Ortopedia: desde las métricas de quirófano y las listas de espera hasta la logística de implantes y bancos de hueso.",
                "puentes": [
                    "Empecemos midiendo el desempeño real del quirófano. Revisaremos los cuatro indicadores clave —inicio puntual, recambio, utilización y cancelaciones— y cómo el huddle de 48 horas transforma el turno quirúrgico.",
                    "Pasemos a la gestión de listas de espera y al valor demostrado de separar una sala de trauma dedicado matutina de los quirófanos electivos limpios.",
                    "Ninguna cirugía ortopédica sale bien sin logística impecable de implantes. Analicemos el balance entre inventario propio, consignación, tiempos seguros de la CEyE y racionalización de charolas.",
                    "Ahora revisemos las reglas técnicas y sanitarias de los bancos de hueso y tejidos: tamizaje serológico, diferencias entre liofilizado, fresco-congelado y osteocondral fresco, y trazabilidad obligatoria.",
                    "Complementemos la gestión con el control ambiental del quirófano ortopédico: presión positiva, filtración HEPA y la política de puertas cerradas en artroplastia.",
                    "Cerraremos viendo cómo integrar metodología Lean, protocolos ERAS y un tablero mensual de indicadores para construir un servicio de alto desempeño."
                ],
                "cierre": "Gestionar bien un servicio multiplica tu impacto clínico mucho más allá de tus propias manos. Si aseguras implantes verificados a tiempo, salas puntuales, aloinjertos trazables y listas de espera justas, salvas extremidades y elevas la calidad de todo el hospital."
            },
            "tarjetas": [
                card("¿Qué mide el indicador FCOTS en gestión de quirófano y cuál es su meta recomendada?", "First Case On-Time Start (inicio puntual del primer caso del día); su meta habitual es >=85 %."),
                card("¿Cuál es la causa evitable más frecuente de cancelación el mismo día en cirugía ortopédica?", "Falta de valoración preoperatoria completa o ausencia/esterilización incompleta del implante e instrumental."),
                card("¿Con cuánta anticipación mínima deben entregarse a la CEyE las charolas de implantes en consignación?", "Al menos 24 a 48 horas antes de la cirugía para lavado completo, inspección y ciclo de esterilización estándar validado (evitando esterilización flash)."),
                card("¿Qué ventaja clínica y operativa aporta una sala de trauma dedicado matutina?", "Evita cancelar artroplastias electivas, garantiza operar fracturas de cadera en <48 h y reduce cirugías nocturnas con fatiga del equipo."),
                card("¿A qué temperatura deben almacenarse los aloinjertos óseos fresco-congelados en un banco de tejidos?", "Entre -70 °C y -80 °C en ultracongeladores con monitoreo continuo y alarma de respaldo."),
                card("¿Cuál es la ventana máxima de viabilidad condrocitaria de un aloinjerto osteocondral fresco conservado a 4 °C?", "Aproximadamente 14 a 28 días desde su procuración (nunca debe congelarse)."),
                card("¿Qué exige la biovigilancia al implantar un aloinjerto óseo o tendinoso?", "Registrar el código único del tejido y banco de origen en el expediente del receptor y notificar al banco para trazabilidad bidireccional."),
                card("¿Qué relación existe entre las aperturas de puertas en quirófano y el riesgo de infección en artroplastia?", "A mayor número de personas y aperturas de puertas, mayor turbulencia, mayor conteo de partículas aéreas y mayor riesgo de contaminación de la herida."),
                card("¿Cuántas renovaciones de aire por hora y qué presión ambiental requiere un quirófano ortopédico estándar?", "Presión positiva respecto al pasillo, filtros HEPA y al menos 20 renovaciones de aire por hora."),
                card("¿Cuál es el peso ergonómico máximo recomendado por charola de instrumental para la CEyE y enfermería?", "Aproximadamente 11 kg (25 libras); racionalizar bandejas reduce lesiones, costos de lavado y perforaciones de envolturas estériles."),
                card("¿Qué es el procesamiento paralelo en gestión de quirófanos ortopédicos?", "Realizar la preparación preanestésica o bloqueo regional en sala de inducción mientras se realiza limpieza y montaje del quirófano para acortar el recambio."),
                card("¿En qué orden ético-clínico deben priorizarse las cirugías de un servicio de TyO?", "1) Emergencias vitales/extremidad en horas; 2) Urgencias de ventana corta (<48 h como cadera geriátrica); 3) Oncología/déficit neurológico; 4) Electivos por severidad funcional.")
            ],
            "preguntas": [
                preg("Un servicio de ortopedia presenta una tasa de cancelación el mismo día del 18 %, principalmente porque las bandejas en consignación llegan incompletas o sin esterilizar la mañana de la cirugía. ¿Cuál es la intervención administrativa más eficaz?",
                     ["Utilizar esterilización rápida ('flash') de rutina para todas las prótesis", "Instituir un huddle de verificación 24–48 horas antes y exigir por contrato entrega de bandejas a CEyE >=24–48 h previas al procedimiento", "Cancelar todas las cirugías con implantes", "Operar sin revisar los tamaños de placas"], 1,
                     "La entrega anticipada con verificación previa elimina las cancelaciones evitables y proscribe el uso rutinario de esterilización flash en implantes."),
                preg("¿Qué beneficio principal demuestra implementar una sala matutina dedicada exclusivamente a trauma ortopédico en un hospital general?",
                     ["Aumenta el número de cirugías realizadas a las 3:00 a. m.", "Mejora el cumplimiento de cirugía <48 h en fracturas de cadera, protege la programación electiva limpia y reduce complicaciones asociadas a fatiga nocturna", "Elimina la necesidad de enfermeras instrumentistas", "Duplica el costo de antibióticos"], 1,
                     "Separar flujos de trauma y electivos optimiza tiempos biológicos, evita cancelaciones en cadena y reduce la cirugía nocturna innecesaria."),
                preg("Al recibir un aloinjerto estructural de fémur distal fresco-congelado para una revisión oncológica, ¿qué verificación es obligatoria antes de descongelarlo e implantarlo?",
                     ["Comprobar solo que esté frío al tacto", "Verificar licencia sanitaria del banco, integridad del empaque, registro de cadena de frío (-70 a -80 °C), serologías negativas y anotar su código único de trazabilidad en el expediente", "Remojarlo en alcohol etílico al 70 %", "Esterilizarlo en autoclave a 134 °C"], 1,
                     "La trazabilidad bidireccional y la integridad de la cadena de frío garantizan seguridad microbiológica y biomecánica; el autoclave destruiría la resistencia del aloinjerto."),
                preg("Durante una artroplastia total de cadera primaria, observas que la puerta del quirófano se abrió 45 veces en una hora para entrar a buscar suministros y saludar colegas. ¿Qué impacto clínico tiene esta práctica?",
                     ["Ninguno si el paciente recibió cefazolina", "Rompe la presión positiva, incrementa la carga bacteriana aérea y eleva el riesgo de infección periprotésica", "Mejora la oxigenación del paciente", "Reduce el tiempo de fraguado del cemento"], 1,
                     "La disciplina de puertas cerradas y el mínimo personal indispensable son pilares comprobados de prevención de infección en artroplastia."),
                preg("Un paciente de 32 años requiere un aloinjerto osteocondral fresco para un defecto condral de 4 cm² en el cóndilo femoral medial. ¿Cuál es la característica logística crítica de este injerto?",
                     ["Se guarda a temperatura ambiente durante 5 años", "Debe mantenerse refrigerado a ~4 °C (nunca congelado) e implantarse en una ventana de 14–28 días para preservar condrocitos vivos", "Se esteriliza con radiación gamma a dosis masiva", "Puede congelarse y descongelarse tres veces"], 1,
                     "Congelar un aloinjerto osteocondral destruye los condrocitos; su eficacia biológica depende de conservar viabilidad celular en refrigeración durante la ventana de 2–4 semanas."),
                preg("¿Cuál de las siguientes medidas de gestión reduce el tiempo de recambio (TOT) entre artroplastias sin comprometer la asepsia?",
                     ["Omitir la limpieza del piso entre cirugías", "Aplicar limpieza terminal estandarizada por equipo entrenado y realizar el bloqueo regional del siguiente paciente en sala de inducción (procesamiento paralelo)", "Usar los mismos campos estériles si no se mancharon", "Iniciar la cirugía sin pausa quirúrgica"], 1,
                     "El procesamiento paralelo y los roles claros de limpieza acortan el recambio respetando íntegramente las normas de control de infecciones."),
                preg("¿Cuál de los siguientes casos debe recibir prioridad quirúrgica #1 en la programación de un servicio de TyO?",
                     ["Gonartrosis grado IV programada hace 6 meses", "Fractura expuesta Gustilo IIIB de tibia con compromiso vascular / sospecha de síndrome compartimental", "Hallux valgus moderado sintomático", "Retiro electivo de placa de clavícula consolidada"], 1,
                     "Las emergencias con riesgo vital o de viabilidad de la extremidad (vascular, compartimental, fractura expuesta) tienen prioridad absoluta inmediata."),
                preg("¿Qué ventaja operativa aporta la racionalización (estandarización y depuración) de bandejas quirúrgicas de osteosíntesis?",
                     ["Impide resolver fracturas complejas", "Disminuye peso ergonómico, ahorra costos de lavado/esterilización, acorta tiempos de armado y reduce errores de conteo", "Aumenta el riesgo de infección", "Obliga a comprar implantes más caros"], 1,
                     "Eliminar instrumentos redundantes en charolas sobredimensionadas optimiza el flujo de la CEyE y la eficiencia en mesa de mayo.")
            ],
            "caso": {
                "titulo": "Crisis de cancelaciones y llegada tardía de implantes en un servicio de TyO",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres R4 encargado de coordinar la programación quirúrgica de tu hospital. A las 7:30 a. m. —con una paciente de 74 años ya en sala de preparación para revisión de prótesis de cadera— el proveedor llega con tres cajas de implantes en consignación SIN esterilizar y sugiere meterlas a un ciclo rápido ('flash') de 10 minutos para no perder el turno. ¿Qué decides?",
                        "opciones": [
                            {"t": "Rechazar categóricamente la esterilización flash para un implante protésico definitivo, diferir el caso para procesarlo con ciclo estándar validado en CEyE, aprovechar el turno con otro paciente listo y exigir protocolo contractual de entrega >=24–48 h antes", "ok": True, "ir": "n2", "fb": "Correcto. La seguridad infecciosa de un implante definitivo jamás se negocia; la esterilización de uso inmediato solo aplica a un instrumento caído irreemplazable, nunca a juegos completos de implantes."},
                            {"t": "Aceptar el ciclo flash en las tres cajas para que no suba la estadística de cancelaciones", "ok": False, "ir": "n1", "fb": "Inaceptable: comprometer la esterilidad de una prótesis de revisión expone a la paciente a una infección periprotésica devastadora."},
                            {"t": "Anestesiar a la paciente mientras intentan lavar las cajas rápido y ver si alcanzan", "ok": False, "ir": "n1", "fb": "Error grave de seguridad: jamás se induce anestesia sin la presencia física y estéril verificada de todos los implantes necesarios."}
                        ]
                    },
                    "n2": {
                        "texto": "Al día siguiente la paciente se opera con implantes estériles validados y se requiere además un aloinjerto de cabeza femoral congelado del banco de tejidos para impactación acetabular. Antes de implantarlo, la enfermera circulante te entrega el registro del tejido. ¿Qué verificación es indispensable antes de concluir la cirugía?",
                        "opciones": [
                            {"t": "Confirmar trazabilidad completa (licencia del banco, integridad de cadena de frío -80 °C, código único de lote/donante), dejar la etiqueta asentada en el expediente clínico y remitir el formato de implantación al banco para biovigilancia", "ok": True, "ir": "fin", "fb": "Excelente gestión integral: garantizas bioseguridad, cumplimiento regulatorio COFEPRIS/CENATRA y trazabilidad bidireccional."},
                            {"t": "Desechar las etiquetas del frasco una vez implantado el hueso porque ya no se necesitan", "ok": False, "ir": "n2", "fb": "Falla grave de biovigilancia: sin el código del donante/tejido en el expediente es imposible rastrear eventos adversos transmisibles."},
                            {"t": "Guardar una mitad del aloinjerto descongelado en el refrigerador común del quirófano para otro paciente la semana siguiente", "ok": False, "ir": "n2", "fb": "Prohibido absolutamente: un aloinjerto descongelado y abierto jamás puede recongelarse ni reutilizarse en otro paciente."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Gestión quirúrgica de alto nivel. Protegiste a la paciente frente a la esterilización flash, estableciste reglas preventivas con proveedores y aseguraste biovigilancia impecable del banco de hueso."
                    }
                }
            },
            "guias": [
                {"nombre": "CDC Guideline — Prevention of Surgical Site Infection & Sterilization Standards", "anio": 2017, "url": "https://www.cdc.gov/infection-control/hcp/surgical-site-infection/index.html"},
                {"nombre": "WHO — Safe Surgery Saves Lives & Operating Room Efficiency Standards", "anio": 2009, "url": "https://www.who.int/teams/integrated-health-services/patient-safety/research/safe-surgery"},
                {"nombre": "DOF México — NOM-016-SSA3-2012 Infraestructura y equipamiento de hospitales y consultorios", "anio": 2013, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5284306&fecha=08/01/2013"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "r4-ges-economia-implantes",
            "numero": 2,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Economía de la salud y evaluación de implantes",
            "subtitulo": "Relación costo-efectividad de prótesis y materiales, compras consolidadas y modelos éticos de práctica privada",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Atención basada en valor (AVAC/ICER), compras precio-techo, evaluación tecnológica y ética con la industria",
            "preguntaInicial": "En una licitación hospitalaria anual de 350 prótesis de rodilla compiten dos sistemas con >94 % supervivencia a 12–15 años en registros y un implante 20 % más barato sin datos en registros: ¿cómo estructuras una compra basada en valor y cómo respondes ante un incentivo comercial indebido?",
            "resumen": {
                "intro": "Traumatología y Ortopedia es una de las especialidades con mayor peso presupuestal en cualquier sistema de salud debido al alto costo de prótesis, material de osteosíntesis, biológicos y tecnología asistida. Comprender los fundamentos de la economía de la salud —como el análisis de costo-efectividad por años de vida ajustados por calidad (AVAC/QALY), el costeo real del ciclo de atención y la dinámica de las compras consolidadas— permite al ortopedista defender el acceso de sus pacientes a implantes de alta calidad comprobada, evitar el derroche en novedades sin sustento y ejercer una práctica privada y pública éticamente intachable.",
                "secciones": [
                    {
                        "titulo": "Fundamentos de economía de la salud y atención basada en valor",
                        "rotulos": ["Valor = Resultado/Costo", "AVAC (QALY) e ICER", "Costo de oportunidad"],
                        "figura": fig_svg("r4-ges-economia-implantes", "Pilares de economía de la salud ortopédica: costo-efectividad, compras consolidadas y ética profesional."),
                        "puntos": [
                            "La economía de la salud no busca simplemente 'gastar lo menos posible', sino maximizar la salud y calidad de vida ganadas por cada peso invertido dentro de un presupuesto siempre finito (concepto de costo de oportunidad).",
                            "En el modelo de Atención Basada en Valor (Value-Based Healthcare, Porter), el valor se define como los resultados clínicos relevantes para el paciente (dolor, movilidad, independencia, ausencia de revisión) divididos entre el costo total del episodio completo de atención.",
                            "El análisis de costo-utilidad compara intervenciones mediante la razón de costo-efectividad incremental (ICER = diferencia de costos / diferencia en AVAC o QALY ganados), donde un AVAC equivale a un año de vida en salud perfecta.",
                            "La artroplastia total de cadera y la artroplastia total de rodilla primaria se sitúan de manera consistente entre las intervenciones quirúrgicas más costo-efectivas de toda la medicina moderna (ICER muy por debajo de los umbrales internacionales de disponibilidad a pagar), porque devuelven autonomía y reducen discapacidad durante 15 a 25 años.",
                            "Reducir costos a costa de bajar la calidad clínica destruye valor; por el contrario, prevenir una sola infección periprotésica o una revisión temprana ahorra entre 3 y 5 veces el costo de la cirugía primaria original.",
                            "En economía sanitaria se distinguen además los costos directos médicos (implantes, quirófano, hospitalización, medicamentos), los costos directos no médicos (traslados, cuidadores) y los costos indirectos (días de incapacidad laboral y pérdida de productividad), todos cruciales en población económicamente activa con trauma."
                        ]
                    },
                    {
                        "titulo": "Evaluación económica de implantes: precio unitario frente a costo del ciclo de vida",
                        "rotulos": ["Costo total de episodio", "Falla temprana cara", "Evidencia sobre moda"],
                        "figura": fig_png("r3-ges-nb3-protesis", "Evaluación integral de prótesis: supervivencia en registros frente al precio de adquisición inicial."),
                        "puntos": [
                            "El error más frecuente en compras hospitalarias burocráticas es evaluar los implantes únicamente por el precio más bajo de licitación sin ponderar su supervivencia documentada en registros independientes.",
                            "Un implante 'económico' sin respaldo en registros que incrementa la tasa de revisión a 5 años apenas un 3–4 % genera un sobrecosto catastrófico para el sistema por reoperaciones, prótesis de revisión, antibióticos prolongados, incapacidad laboral y demanda de camas.",
                            "En el extremo opuesto, pagar un sobreprecio del 40–100 % por implantes de 'última generación' (recubrimientos exóticos, diseños mínimamente modificados o guías comerciales sin beneficio demostrado en ensayos aleatorizados ni registros) consume presupuesto que podría financiar más cirugías o rehabilitación.",
                            "La metodología de costeo basado en el tiempo y actividades (TDABC) desglosa el costo real del episodio: preoperatorio, implantes, minutos de quirófano, hospitalización, analgesia/sangre, rehabilitación y complicaciones a 90 días; muestra que optimizar estancia y evitar reingresos impacta tanto como negociar el implante.",
                            "Criterio técnico equilibrado para comités de evaluación: exigir evidencia mínima de supervivencia comprobada (p. ej. calificación ODEP 10A/15A o desempeño equivalente en registros nacionales) y, entre los sistemas que cumplen ese estándar de calidad, seleccionar el de mejor relación costo-beneficio.",
                            "Para cirujanos que desconocen el precio de lo que implantan, iniciativas simples de transparencia de costos en quirófano ('etiquetas de precio' o reportes trimestrales comparativos del gasto promedio por caso sin afectar resultados) han demostrado reducir entre 10 % y 20 % el desperdicio en suturas, anclas y biológicos."
                        ]
                    },
                    {
                        "titulo": "Compras consolidadas, estandarización y matrices precio-techo",
                        "rotulos": ["Precio techo", "Ahorro 30–50 %", "2–3 sistemas probados"],
                        "figura": fig_svg("r4-ges-economia-implantes", "Estrategia de estandarización de implantes y compras consolidadas sin pérdida de calidad clínica."),
                        "puntos": [
                            "Cuando cada cirujano de un hospital solicita libremente una marca distinta de prótesis o placa para el mismo diagnóstico sin negociación centralizada, el hospital pierde poder de compra y paga precios inflados mientras multiplica inventario y errores de enfermería.",
                            "Las estrategias de estandarización y compras consolidadas —especialmente el modelo de 'matriz precio-techo' (capitated pricing)— establecen un precio máximo fijo que el hospital paga por una prótesis primaria estándar (p. ej. ATC o ATR), invitando a los proveedores con implantes clínicamente validados a ajustarse a ese techo.",
                            "Hospitales académicos y sistemas públicos que consolidan 80–90 % de su volumen en 2 a 3 proveedores aprobados con evidencia sólida logran reducciones de costo de implantes del 30 al 50 % sin ningún deterioro en desenlaces clínicos ni libertad técnica para casos complejos.",
                            "Además del ahorro financiero, reducir la variabilidad innecesaria de marcas en un servicio mejora la curva de dominio de las enfermeras instrumentistas, acorta tiempos de quirófano y reduce errores de ensamblaje de componentes.",
                            "Todo esquema de compra consolidada debe conservar una 'válvula de excepción técnica' ágil y justificada para casos de alta complejidad (revisiones masivas, oncología, deformidades extremas) que genuinamente requieran implantes especiales fuera del catálogo básico.",
                            "La participación activa de médicos ortopedistas en la redacción de las fichas técnicas de licitación pública impide que criterios puramente administrativos excluyan implantes de calidad probada o que especificaciones dirigidas favorezcan indebidamente a un solo proveedor sin competencia real."
                        ]
                    },
                    {
                        "titulo": "Evaluación de tecnologías sanitarias (ETS) antes de adoptar innovaciones",
                        "rotulos": ["Seguridad y eficacia", "Impacto presupuestal", "Curva de adopción"],
                        "figura": fig_png("r3-ges-nb3-kaplan", "Curvas de evidencia clínica y evaluación tecnológica antes de incorporar nuevos dispositivos."),
                        "puntos": [
                            "La Evaluación de Tecnologías Sanitarias (ETS) analiza sistemáticamente cuatro dimensiones antes de incorporar un nuevo dispositivo o procedimiento: seguridad, eficacia/efectividad clínica real, costo-efectividad e impacto presupuestal/organizacional en la institución.",
                            "En ortopedia, los implantes y tecnologías suelen aprobarse regulatoriamente por equivalencia sustancial (como la vía 510(k) en EE. UU.) sin haber demostrado superioridad clínica en ensayos aleatorizados previos a su comercialización; por ello, el registro sanitario acredita seguridad básica, NO superioridad terapéutica.",
                            "Adoptar una tecnología en fase temprana requiere plantear preguntas concretas: ¿resuelve un problema clínico hoy mal resuelto?, ¿existe evidencia independiente libre de conflicto de interés?, ¿cuál es el número necesario a tratar (NNT) y el costo por evento evitado?",
                            "Un ejemplo práctico es el uso de sustitutos óseos biológicos costosos (como BMP-2 o matrices demineralizadas caras) en fracturas simples donde el autoinjerto local o la técnica biológica adecuada logra consolidación equivalente a una fracción del costo.",
                            "El residente de cuarto año entrenado en ETS se convierte en un líder indispensable dentro de los comités hospitalarios de insumos y medicamentos.",
                            "Una herramienta práctica de ETS es el umbral de costo por beneficio clínico mínimo: antes de aceptar un implante que cuesta el doble, exigir que la literatura independiente demuestre reducción real en revisiones, infecciones o reingresos y no solo ventajas mecánicas en hueso sintético de laboratorio."
                        ]
                    },
                    {
                        "titulo": "Modelos de financiamiento, aseguradoras y sostenibilidad en práctica privada",
                        "rotulos": ["Pago por evento vs paquete", "Transparencia de presupuestos", "Preautorización clínica"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Transparencia financiera, consentimiento económico y modelos de pago en práctica ortopédica."),
                        "puntos": [
                            "En el entorno mexicano coexisten el sector público (IMSS, ISSSTE, IMSS-Bienestar, institutos nacionales, hospitales militares y estatales) y la práctica privada financiada por gasto de bolsillo o seguros de gastos médicos mayores (SGMM).",
                            "El modelo tradicional de pago por servicio (fee-for-service) incentiva volumen de procedimientos, mientras que los modelos de pago por episodio o paquete quirúrgico ('bundled payments') fijan un monto global por cirugía y seguimiento temprano, alineando incentivos hacia la eficiencia y la prevención de complicaciones.",
                            "En práctica privada ética, el paciente tiene derecho a recibir por adelantado un presupuesto claro, desglosado y honesto que separe honorarios del equipo médico, costos hospitalarios y costo aproximado de implantes, advirtiendo posibles escenarios de contingencia (como requerir un vástago de revisión o terapia intensiva).",
                            "Al llenar informes médicos para aseguradoras (SGMM), el ortopedista tiene el deber legal y ético de consignar información estrictamente veraz sobre fechas de inicio, antecedentes y justificación clínica; falsear diagnósticos o fechas para obtener cobertura constituye fraude y responsabilidad penal.",
                            "Una práctica privada sostenible se construye sobre resultados consistentes, comunicación transparente y reputación a largo plazo, jamás sobre sobretratamiento ni costos ocultos.",
                            "Conocer los principios básicos de administración de consultorio —estructura de costos fijos, facturación formal, convenios transparentes de tabuladores y cobertura de seguro de gastos médicos— permite ofrecer honorarios justos y evitar presiones económicas que comprometan la independencia clínica."
                        ]
                    },
                    {
                        "titulo": "Ética de la relación con la industria médica y conflictos de interés",
                        "rotulos": ["Cero comisiones ocultas", "Declaración de conflictos", "Primacía del paciente"],
                        "figura": fig_svg("r4-ges-economia-implantes", "Límites éticos de la interacción entre el cirujano ortopedista y la industria de implantes."),
                        "puntos": [
                            "La colaboración entre cirujanos ortopedistas y la industria de dispositivos médicos ha sido históricamente fructífera para desarrollar mejores implantes, instrumental y cursos de entrenamiento en cadáver; sin embargo, entraña conflictos de interés reales que deben gestionarse con transparencia absoluta.",
                            "Aceptar comisiones económicas ocultas, bonificaciones por volumen implantado, regalos personales lujosos o viajes recreativos disfrazados de congresos a cambio de elegir una marca específica ('kickbacks' o dicotomía) es una falta ética grave que corrompe el juicio clínico y perjudica al paciente.",
                            "Los códigos éticos internacionales (AAOS, AdvaMed, OMS) y los códigos de ética médica en México establecen que cualquier relación legítima de consultoría, docencia remunerada o desarrollo de patentes con la industria debe corresponder a trabajo real a valor justo de mercado, constar en contrato escrito y declararse abiertamente en publicaciones, ponencias y ante el comité hospitalario.",
                            "Indicar cirugías no justificadas por la evidencia (p. ej. artroscopias de lavado en gonartrosis avanzada sin bloqueo, fusiones lumbares multinivel por lumbalgia inespecífica sin inestabilidad o colocación de implantes innecesarios) motivado por incentivo económico representa la forma más grave de deterioro ético profesional.",
                            "La regla práctica de oro ante cualquier incentivo comercial es la 'prueba de la transparencia': ¿te sentirías completamente cómodo si tu paciente y tus colegas conocieran exactamente el acuerdo que estás por aceptar? Si la respuesta es no, recházalo.",
                            "Asimismo, en hospitales escuela debe regularse estrictamente el acceso de representantes de la industria a los residentes, garantizando que toda actividad educativa patrocinada tenga aval académico independiente, contenido balanceado y cero presión promocional sobre decisiones clínicas."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas de evaluación económica y ética en ortopedia",
                    "columnas": ["Concepto", "Definición operativa", "Aplicación práctica en TyO"],
                    "filas": [
                        ["AVAC (QALY)", "Año de vida ajustado por calidad (0 muerte a 1 salud plena)", "Cuantifica la ganancia funcional real tras ATC/ATR"],
                        ["ICER", "ΔCosto / ΔAVAC entre dos estrategias", "Determina si un implante más caro justifica su beneficio"],
                        ["Matriz precio-techo", "Límite máximo de pago hospitalario por categoría de implante", "Reduce 30–50 % el costo de prótesis manteniendo calidad"],
                        ["TDABC", "Costeo basado en tiempo y actividades del episodio completo", "Revela que prevenir 1 infección ahorra 3–5× el costo primario"],
                        ["Conflicto de interés", "Incentivo secundario que puede sesgar el juicio clínico", "Prohibidas comisiones por marca; declaración abierta obligatoria"]
                    ]
                },
                "banderas_rojas": [
                    "Aceptar pagos, comisiones o regalos condicionados a utilizar una marca específica de implante ('kickbacks' o dicotomía): falta ética y legal grave.",
                    "Comprar el implante más barato de una licitación sin exigir evidencia de supervivencia en registros independientes: eleva las revisiones y el costo real del sistema.",
                    "Falsear fechas de padecimiento o diagnósticos en formatos de seguros de gastos médicos mayores.",
                    "Adoptar biológicos o prótesis de alto sobrecosto basándose solo en folletos comerciales sin evaluación de costo-efectividad ni evidencia independiente."
                ],
                "perlas": [
                    "La artroplastia total de cadera y rodilla figuran entre las cirugías con mejor relación costo-efectividad de toda la medicina moderna.",
                    "Estandarizar 2–3 sistemas de prótesis validados en registros con matriz precio-techo ahorra 30–50 % del presupuesto de implantes sin sacrificar calidad.",
                    "El registro sanitario acredita seguridad básica de fabricación, NO demuestra superioridad clínica ni costo-efectividad frente a implantes probados.",
                    "Al evaluar cualquier insumo o sustituto óseo costoso, compara siempre su precio contra el costo total del episodio (TDABC) y exige evidencia independiente de reducción de revisiones o complicaciones antes de aprobar su inclusión masiva.",
                    "En práctica privada ética, entregar un presupuesto desglosado y honesto antes de la cirugía —separando honorarios, hospital e implantes y explicando posibles contingencias— fortalece la confianza y elimina conflictos posteriores.",
                    "La regla definitiva frente a incentivos de la industria es la prueba de la transparencia pública: cualquier acuerdo que no te sentirías orgulloso de declarar ante tus pacientes y colegas debe rechazarse de inmediato."
                ]
            },
            "guion": {
                "entrada": "En este segundo tema del bloque de gestión abordaremos un área pocas veces enseñada durante la residencia, pero decisiva para tu vida profesional: la economía de la salud, la evaluación crítica de implantes y la ética en práctica pública y privada.",
                "puentes": [
                    "Comencemos por entender el concepto de atención basada en valor, los años de vida ajustados por calidad o AVAC y por qué la artroplastia es una de las intervenciones más costo-efectivas de la medicina.",
                    "Ahora diferenciemos entre el precio de factura de un implante y el costo real de todo el episodio clínico, incluyendo lo que cuesta reparar una falla temprana o una infección.",
                    "Veamos cómo funcionan las compras consolidadas y las matrices de precio-techo para ahorrar decenas de puntos porcentuales sin comprometer la calidad clínica.",
                    "Después analizaremos la evaluación de tecnologías sanitarias: qué preguntas debes hacer antes de aceptar un implante novedoso o un sustituto óseo costoso en tu hospital.",
                    "Aterricemos estos principios en los modelos de financiamiento y en la transparencia presupuestal y documental que exige la práctica privada en México.",
                    "Para cerrar, hablaremos sin rodeos sobre los conflictos de interés con la industria de implantes y la regla de oro de la transparencia ética."
                ],
                "cierre": "Un buen ortopedista defiende los recursos del sistema con la misma convicción con que defiende a su paciente. Exige evidencia en registros, impulsa compras inteligentes y mantén una ética irreprochable frente a cualquier incentivo comercial."
            },
            "tarjetas": [
                card("¿Cómo se define el 'valor' en el modelo de Atención Basada en Valor (Value-Based Healthcare)?", "Resultados clínicos relevantes para el paciente divididos entre el costo total del ciclo completo de atención."),
                card("¿Qué mide la razón de costo-efectividad incremental (ICER)?", "El costo adicional necesario para ganar una unidad adicional de efectividad, habitualmente un Año de Vida Ajustado por Calidad (AVAC/QALY)."),
                card("¿Por qué el precio unitario más bajo en una licitación puede resultar mucho más caro para un hospital?", "Porque un implante sin evidencia con mayor tasa de revisión temprana multiplica costos en reoperaciones, hospitalización, antibióticos y discapacidad."),
                card("¿Qué es una 'matriz de precio-techo' (capitated pricing) en compras de prótesis?", "Fijar un precio máximo hospitalario para implantes estándar validados, permitiendo participar a proveedores de calidad que se ajusten a ese techo (ahorro 30–50 %)."),
                card("¿A cuánto equivale aproximadamente el costo económico de una infección periprotésica frente a la artroplastia primaria?", "Habitualmente entre 3 y 5 veces el costo completo de la cirugía primaria original."),
                card("¿Qué cuatro dimensiones analiza la Evaluación de Tecnologías Sanitarias (ETS)?", "Seguridad, eficacia/efectividad clínica real, costo-efectividad e impacto presupuestal y organizacional."),
                card("¿Acredita un registro sanitario que un implante nuevo es clínicamente superior a uno existente?", "No; acredita cumplimiento de requisitos básicos de seguridad y fabricación, pero no superioridad clínica ni costo-efectividad."),
                card("¿Qué diferencia al pago por episodio ('bundled payment') del pago por servicio tradicional?", "El pago por episodio asigna un presupuesto global al ciclo quirúrgico y seguimiento temprano, incentivando la eficiencia y la prevención de complicaciones."),
                card("¿Qué información financiera debe entregarse al paciente antes de una cirugía electiva en práctica privada?", "Un presupuesto claro y desglosado que separe honorarios médicos, gastos hospitalarios y costo estimado de implantes, advirtiendo contingencias."),
                card("¿Qué implicación ética y legal tiene alterar fechas de inicio de síntomas en un informe para aseguradora?", "Constituye falsedad documental y fraude, exponiendo al médico a sanciones legales, cancelación de convenios y responsabilidad profesional."),
                card("¿Qué práctica está terminantemente prohibida en la relación entre ortopedistas y proveedores de implantes?", "Recibir comisiones ocultas, bonificaciones por volumen implantado o regalos personales condicionados al uso de una marca ('kickbacks' o dicotomía)."),
                card("¿Qué requisito ético debe cumplirse cuando un cirujano tiene un contrato legítimo de docencia o consultoría con la industria?", "Corresponder a trabajo real a valor justo de mercado, constar por escrito y declararse abiertamente en ponencias, publicaciones y comités hospitalarios.")
            ],
            "preguntas": [
                preg("¿Por qué las artroplastias totales primarias de cadera y rodilla son consideradas modelos de alta costo-efectividad en economía de la salud?",
                     ["Porque sus implantes no cuestan dinero", "Porque generan una gran ganancia sostenida de AVAC (alivio del dolor y recuperación de autonomía por 15–25 años) a un ICER muy favorable", "Porque nunca requieren rehabilitación", "Porque sustituyen todos los medicamentos crónicos"], 1,
                     "La gran mejora sostenida en calidad de vida frente a su costo total posiciona a la ATC y ATR entre las intervenciones más costo-efectivas de la medicina."),
                preg("Un comité administrativo propone comprar una marca desconocida de prótesis total de rodilla 20 % más barata, pero sin publicaciones ni datos en registros nacionales. ¿Cuál es el argumento económico más sólido para oponerse?",
                     ["Que el empaque no es atractivo", "Que un pequeño aumento en la tasa de revisión temprana (3–5 %) anula completamente el ahorro inicial y multiplica el costo total del episodio de atención", "Que los implantes baratos nunca tienen registro sanitario", "Que los pacientes siempre prefieren implantes caros"], 1,
                     "Las complicaciones y revisiones son el principal disparador del gasto sanitario; la evaluación debe hacerse sobre el costo del ciclo de vida y la evidencia de supervivencia."),
                preg("¿Qué estrategia de abastecimiento ha demostrado reducir entre 30 y 50 % el gasto en prótesis primarias sin afectar los resultados clínicos?",
                     ["Comprar una marca distinta para cada paciente sin contrato", "Consolidar volumen en 2–3 sistemas con supervivencia comprobada mediante una matriz de precio-techo, conservando excepción técnica para casos complejos", "Reutilizar componentes retirados de otros pacientes", "Eliminar por completo las cirugías de revisión"], 1,
                     "La consolidación competitiva entre proveedores validados reduce costos y estandariza la curva del equipo quirúrgico."),
                preg("Un representante comercial te ofrece un reembolso personal de 10 % por cada caja de sustituto óseo sintético que indiques en tus cirugías. ¿Cómo se tipifica esta propuesta y cuál es tu respuesta?",
                     ["Es un bono normal de productividad; aceptarlo discretamente", "Es una comisión oculta ('kickback'/dicotomía) éticamente inaceptable que sesga la indicación clínica; rechazarla tajantemente y reportarla según política institucional", "Aceptarla solo si se dona la mitad a la sala de espera", "Aceptarla únicamente en hospitales privados"], 1,
                     "Cualquier incentivo financiero personal condicionado a la prescripción de un insumo viola gravemente la ética médica y la confianza del paciente."),
                preg("En la evaluación de una nueva tecnología ortopédica de alto costo, ¿qué significa que el dispositivo obtuvo aprobación regulatoria por 'equivalencia sustancial'?",
                     ["Que demostró superioridad en un ensayo clínico aleatorizado a 10 años", "Que cumple estándares básicos de seguridad al asemejarse a un dispositivo previo, pero NO prueba superioridad clínica ni mejor costo-efectividad", "Que es obligatorio adoptarlo en todos los hospitales", "Que tiene garantía contra infecciones"], 1,
                     "Confundir autorización de comercialización con superioridad clínica es uno de los errores más comunes al evaluar innovaciones médicas."),
                preg("¿Qué mide la metodología TDABC (Time-Driven Activity-Based Costing) en un programa de artroplastia?",
                     ["Únicamente el salario del cirujano", "El costo real de cada etapa del proceso de atención según el tiempo y los recursos consumidos, identificando oportunidades concretas de mejora de valor", "El número de radiografías archivadas", "La distancia del domicilio del paciente"], 1,
                     "TDABC revela con precisión cuánto cuesta cada minuto de sala, hospitalización y complicación para rediseñar procesos con mayor valor."),
                preg("Un paciente privado con seguro de gastos médicos mayores te pide poner en el informe inicial que su lesión crónica de manguito rotador de hace 3 años ocurrió 'ayer en una caída' para evitar periodo de espera. ¿Cuál es tu deber profesional?",
                     ["Acceder para ayudar económicamente al paciente", "Explicarle con respeto que como médico estás obligado ética y legalmente a reportar únicamente hechos clínicos veraces", "Dejar en blanco la fecha para que el paciente la llene", "Cambiar el diagnóstico a fractura aguda"], 1,
                     "Alterar la verdad clínica en documentos aseguradores es fraude y compromete gravemente tu cédula profesional y responsabilidad penal."),
                preg("¿Qué condición es indispensable para que una relación de consultoría o docencia de un ortopedista con una empresa de implantes sea éticamente aceptable?",
                     ["Mantenerla en secreto para evitar envidias", "Que remunere un trabajo real a valor de mercado, conste en contrato formal sin cuota de uso de implantes y se declare abiertamente como conflicto de interés", "Que incluya obligación de usar solo esa marca en el hospital", "Que se pague en efectivo sin factura"], 1,
                     "La transparencia, el valor justo por servicio real y la ausencia de condicionamiento prescriptivo son los pilares éticos internacionales.")
            ],
            "caso": {
                "titulo": "Licitación hospitalaria de implantes y gestión ética de un conflicto de interés",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Participas en la mesa técnica de compras de tu hospital para renovar el contrato anual de artroplastia total de rodilla (350 casos/año). Hay tres ofertas: Proveedor A (sistema con 15 años de registro >95 % supervivencia, precio $42,000 MXN), Proveedor B (sistema equivalente con 12 años en registros >94 % supervivencia, dispuesto a igualar precio-techo en $31,000 MXN), y Proveedor C (sistema sin datos en registros internacionales, $25,000 MXN). ¿Qué recomendación técnica y económica defiendes?",
                        "opciones": [
                            {"t": "Establecer una matriz precio-techo alrededor de $31,000 MXN exigiendo calificación de supervivencia comprobada en registros (>10 años), invitando a los proveedores validados (A y B) a competir en ese techo y descartando al proveedor C sin evidencia", "ok": True, "ir": "n2", "fb": "Excelente decisión de Medicina Basada en Valor: obtienes ~25 % de ahorro presupuestal protegiendo estrictamente la calidad y supervivencia de las prótesis."},
                            {"t": "Seleccionar al Proveedor C por ser el más barato sin revisar su supervivencia en registros", "ok": False, "ir": "n1", "fb": "Riesgo alto: ahorrar $6,000 MXN hoy con un implante sin respaldo puede costar cientos de miles de pesos en revisiones tempranas en 3–5 años."},
                            {"t": "Rechazar cualquier negociación de precio y pagar $42,000 MXN sin abrir competencia entre sistemas validados", "ok": False, "ir": "n1", "fb": "Desaprovechas el poder de compra consolidado del hospital para financiar más cirugías o rehabilitación sin sacrificar calidad."}
                        ]
                    },
                    "n2": {
                        "texto": "Al terminar la reunión, el representante de uno de los proveedores se acerca en el pasillo y te ofrece patrocinar tus vuelos y hospedaje de lujo a un congreso internacional si respaldas incluir además un recubrimiento costoso sin evidencia de superioridad en el catálogo base. ¿Cuál es la conducta ética correcta?",
                        "opciones": [
                            {"t": "Rechazar tajantemente el ofrecimiento, documentar la recomendación técnica del comité basada exclusivamente en evidencia clínica y mantener la separación estricta entre decisiones de compra y patrocinios personales", "ok": True, "ir": "fin", "fb": "Integridad profesional ejemplar. Evitas un conflicto de interés directo y proteges la transparencia del proceso de evaluación tecnológica."},
                            {"t": "Aceptar el viaje porque al fin y al cabo el proveedor ya tiene buenos implantes", "ok": False, "ir": "n2", "fb": "Falta ética grave: condicionar un incentivo personal a la inclusión de un insumo sin sustento vulnera la imparcialidad médica y las normas anticorrupción."},
                            {"t": "Aceptar el viaje y simplemente no contárselo al comité", "ok": False, "ir": "n2", "fb": "El ocultamiento de conflictos de interés agrava aún más la falta ética y disciplinaria."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Resolución impecable en economía de la salud y bioética. Aplicaste compra basada en valor con evidencia de registros y defendiste la transparencia institucional."
                    }
                }
            },
            "guias": [
                {"nombre": "AAOS — Standards of Professionalism: Orthopaedist-Industry Conflicts of Interest", "anio": 2022, "url": "https://www.aaos.org/about/bylaws-policies/standards-of-professionalism/"},
                {"nombre": "NICE Guidance — Joint Replacement Cost-Effectiveness & Implant Selection", "anio": 2020, "url": "https://www.nice.org.uk/guidance/ng157"},
                {"nombre": "PubMed — Value-Based Health Care and Implant Standardization in Orthopaedic Surgery", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33950892/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "r4-ges-seguridad-eventos-adversos",
            "numero": 3,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Seguridad del paciente y manejo de eventos adversos mayores",
            "subtitulo": "Análisis causa-raíz, manejo de complicaciones catastróficas y comunicación honesta con el paciente",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Lista OMS, prevención de never events, manejo de crisis, análisis causa-raíz y revelación honesta",
            "preguntaInicial": "Al perforar el cuadrante anterosuperior acetabular en una revisión de cadera sobreviene sangrado arterial pulsátil masivo con hipotensión súbita: ¿cuál es tu respuesta inmediata en sala, cómo conduces el Open Disclosure con la familia y cómo estructura el hospital el Análisis Causa-Raíz?",
            "resumen": {
                "intro": "Traumatología y Ortopedia es una especialidad con alto riesgo inherente de errores de lateralidad, nivel vertebral, selección de implantes y eventos hemodinámicos intraoperatorios agudos. Prevenir los eventos adversos evitables mediante barreras activas y, cuando ocurre una complicación mayor o un evento centinela, saber liderar la estabilización inmediata, realizar un análisis causa-raíz sistémico y sostener una comunicación honesta y compasiva con el paciente y su familia son marcas distintivas de madurez del residente de cuarto año.",
                "secciones": [
                    {
                        "titulo": "Prevención de 'never events' ortopédicos y la pausa quirúrgica activa",
                        "rotulos": ["Marcaje despierto", "Lista OMS", "Verificación de implante"],
                        "figura": fig_svg("r4-ges-seguridad-adversos", "Barreras de seguridad quirúrgica, análisis causa-raíz sistémico y protocolo de revelación honesta."),
                        "puntos": [
                            "Los eventos que nunca deberían ocurrir ('never events') en ortopedia incluyen cirugía en extremidad o dedo equivocado, cirugía en nivel espinal incorrecto, implantación de prótesis de lateralidad o medida incompatible (p. ej. copa izquierda en cadera derecha o cabeza incompatible con el cono femoral) y retención inadvertida de gasas o instrumentos.",
                            "El Protocolo Universal exige tres barreras redundantes independientes: 1) verificación preoperatoria de identidad, consentimiento e imagen; 2) marcaje del sitio quirúrgico por el cirujano responsable con iniciales indelebles estando el paciente DESPIERTO y participando antes de la sedación (nunca marcar el lado sano ni usar una 'X' ambigua); y 3) pausa quirúrgica (time-out) en voz alta con todo el equipo detenido antes de la incisión.",
                            "La Lista de Verificación de la Seguridad de la Cirugía de la OMS (Entrada antes de anestesia, Pausa antes de incisión, Salida antes de abandonar sala) reduce la mortalidad y complicaciones quirúrgicas mayores en más de 30 % solo cuando se ejecuta activamente y no como un listado tachado mecánicamente.",
                            "En cirugía de columna, el error de nivel ocurre en hasta 1 de cada 3,000 procedimientos si no se usa protocolo estricto: se debe contar desde una referencia inequívoca (sacro o C2), correlacionar con radiografía/TC preoperatoria por vértebras de transición y tomar fluoroscopía intraoperatoria con marcador metálico fijado al hueso antes de descomprimir o fusionar.",
                            "Antes de abrir el empaque estéril de cada componente protésico, la enfermera circulante y el cirujano deben leer en voz alta marca, lado, tamaño, cono/taper y fecha de caducidad ('doble verificación de implante').",
                            "En cirugía de mano y pie, el riesgo de operar el dedo o metatarsiano equivocado es particularmente alto; debe marcarse exactamente el dedo afectado (nunca solo el dorso de la mano) y confirmar la lesión con radiografía visible en sala justo antes de la incisión."
                        ]
                    },
                    {
                        "titulo": "Manejo de crisis intraoperatorias y complicaciones catastróficas",
                        "rotulos": ["Síndrome de cemento", "Lesión vascular aguda", "Ayuda temprana"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Liderazgo de crisis en quirófano y coordinación multidisciplinaria inmediata ante eventos mayores."),
                        "puntos": [
                            "El síndrome de implantación de cemento óseo (BCIS) —hipoxia aguda, hipotensión súbita, caída del CO2 espirado y colapso cardiovascular al presurizar cemento en el canal femoral, especialmente en ancianos frágiles con fractura de cadera o metástasis— requiere prevención activa (lavado pulsátil, secado del canal, ventilación distal, comunicación verbal 'voy a cementar' con anestesiología) y reanimación inmediata con oxígeno al 100 %, vasopresores y soporte hemodinámico.",
                            "Ante una hemorragia arterial catastrófica inesperada (p. ej. lesión de vasos ilíacos externos durante fijación acetabular o de la arteria poplítea en osteotomía tibial/ATR), la primera reacción NO es pinzar a ciegas en un lago de sangre —lo que desgarra más el vaso y lesiona nervios vecinos—, sino aplicar compresión directa firme con compresas, avisar en voz alta a anestesiología para activar transfusión masiva y llamar de inmediato a cirugía vascular.",
                            "En una caída súbita de potenciales evocados motores (>50–80 % de amplitud) durante corrección de deformidad espinal, debe ejecutarse la lista de verificación estandarizada: detener manipulación, elevar presión arterial media (PAM >=85 mmHg), corregir anemia/hipotermia/anestésicos, verificar electrodos y, si persiste, revertir la corrección o retirar el tornillo sospechoso.",
                            "Durante cualquier crisis en quirófano aplica la gestión de recursos en crisis (CRM): designar un líder claro, comunicación en asa cerrada ('pide transfusión masiva — entendido, activando protocolo'), pedir ayuda de un colega senior tempranamente y evitar la visión de túnel.",
                            "La humildad quirúrgica para pedir apoyo inmediato de un adscrito más experimentado o de otra especialidad salva vidas y extremidades.",
                            "Entrenar periódicamente simulacros breves in situ de crisis ortopédicas (BCIS, hemorragia pélvica masiva, anafilaxia a antibiótico o pérdida de potenciales en columna) con cirujanos, anestesiología y enfermería acorta drásticamente el tiempo de respuesta cuando ocurre una emergencia real."
                        ]
                    },
                    {
                        "titulo": "Taxonomía de incidentes y diferencia entre complicación, error y evento centinela",
                        "rotulos": ["Cuasifalla", "Evento adverso", "Evento centinela"],
                        "figura": fig_svg("r4-ges-seguridad-adversos", "Clasificación de eventos de seguridad del paciente y criterios de notificación institucional."),
                        "puntos": [
                            "No todo desenlace desfavorable es un error médico: es esencial distinguir una complicación inherente al procedimiento pese a técnica impecable (p. ej. trombosis venosa pese a profilaxis adecuada o infección tardía hematógena) de un evento adverso prevenible derivado de una falla de atención.",
                            "Una cuasifalla (near miss) es un error detectado y detenido antes de dañar al paciente (p. ej. detectar durante la pausa quirúrgica que la radiografía colgada correspondía a otro paciente); reportar las cuasifallas es oro puro porque revela vulnerabilidades del sistema antes de que ocurra una tragedia.",
                            "Un evento adverso es un daño no intencional causado por la atención médica y no por la enfermedad de base; un evento centinela es un hecho inesperado de máxima gravedad que involucra muerte, pérdida permanente de función o riesgo mayor (cirugía en sitio equivocado, retención de cuerpo extraño, transfusión incompatible).",
                            "Ante un evento centinela, la prioridad #1 es mitigar el daño clínico del paciente; la prioridad #2 es preservar intacta toda la evidencia objetiva (empaques, implantes retirados, equipos defectuosos y expediente sin alteraciones retroactivas); y la prioridad #3 es notificar oportunamente a la dirección médica y al comité de calidad.",
                            "Alterar, borrar o reescribir notas retrospectivas en el expediente después de un evento adverso destruye la credibilidad científica y convierte un incidente manejable en un desastre ético y penal.",
                            "Si se detecta un error u omisión honesta en una nota previa, la única manera correcta de aclararlo es redactar una nota aclaratoria o adendum con la fecha y hora actuales explicando la precisión clínica sin modificar ni ocultar el texto original."
                        ]
                    },
                    {
                        "titulo": "Análisis causa-raíz (RCA) y el modelo del queso suizo",
                        "rotulos": ["Queso suizo (Reason)", "Diagrama Ishikawa", "5 porqués y acciones fuertes"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Análisis sistémico de causas latentes frente a fallas activas en quirófano."),
                        "puntos": [
                            "El modelo del queso suizo de James Reason explica que los eventos adversos graves raramente ocurren por una sola persona 'descuidada', sino cuando se alinean fallas activas en el frente clínico con condiciones latentes del sistema (fatiga, iluminación pobre, etiquetas idénticas, presión por apresurar turnos, ausencia de pausa).",
                            "El Análisis Causa-Raíz (RCA) es una investigación multidisciplinaria estructurada, no punitiva, que reconstruye la cronología exacta y emplea herramientas como el diagrama de espina de pescado (Ishikawa) y la técnica de los '5 porqués' para llegar a las causas estructurales.",
                            "En el diseño de mejoras tras un RCA debe evitarse depender solo de 'acciones débiles' (enviar un memorándum pidiendo 'poner más atención' o dar una plática aislada), priorizando 'acciones fuertes' (funciones forzadas físicas, estandarización de diseño, bloqueo informático de alertas, reestructuración de turnos).",
                            "La 'cultura justa' (Just Culture) supera tanto la cultura punitiva ciega (que hace que el personal oculte errores por miedo) como la impunidad absoluta: diferencia el error humano involuntario (consolar y rediseñar el sistema), la conducta de riesgo por atajos normalizados (entrenar y eliminar incentivos al atajo) y la conducta temeraria deliberada (aplicar sanción justa).",
                            "Las sesiones de morbimortalidad (M&M) modernas deben estructurarse como foros de aprendizaje sistémico y mejora de procesos, jamás como tribunales de humillación pública contra residentes.",
                            "Un RCA completo debe concluir con un plan de acción con responsables designados, plazos concretos y un indicador de seguimiento a 3 y 6 meses que verifique que la nueva barrera realmente funciona en la práctica cotidiana."
                        ]
                    },
                    {
                        "titulo": "Comunicación honesta de eventos adversos (Open Disclosure)",
                        "rotulos": ["Honestidad y empatía", "Hechos sin especular", "Plan y seguimiento"],
                        "figura": fig_svg("r4-ges-seguridad-adversos", "Pasos estructurados de la comunicación honesta con el paciente y familia tras un evento adverso."),
                        "puntos": [
                            "Cuando ocurre una complicación mayor o un error médico, el paciente y su familia tienen derecho ético y legal a recibir una explicación temprana, clara, veraz y empática por parte del médico responsable (Open Disclosure).",
                            "La conversación debe realizarse en un espacio privado, sentado, sin prisa y con lenguaje comprensible (sin jerga defensiva): exponer únicamente los hechos verificados conocidos hasta ese momento, expresar pesar sincero o disculpa genuina por el daño ocurrido, explicar las medidas inmediatas para tratarlo y acordar cómo se investigará y dará seguimiento.",
                            "Dos errores frecuentes que deben evitarse: 1) especular prematuramente sobre causas aún no investigadas o culpar a otros compañeros ('fue culpa de enfermería/anestesia'); y 2) desaparecer o eludir al paciente y su familia, pues el abandono emocional y la sensación de encubrimiento son los principales detonantes de demandas legales.",
                            "La evidencia de programas de comunicación y resolución (como CANDOR y el modelo de Michigan) demuestra que la revelación honesta acompañada de apoyo clínico y reparación oportuna mejora la confianza, reduce el sufrimiento del paciente y disminuye la frecuencia y costo de litigios prolongados.",
                            "Documentar de forma objetiva, neutral y respetuosa la conversación sostenida en el expediente clínico forma parte esencial del cierre transparente del proceso.",
                            "Es recomendable preparar la reunión de Open Disclosure brevemente antes de entrar (idealmente acompañado del jefe de servicio o un representante de calidad/trabajo social si fue un evento centinela), acordando un punto de contacto único y directo para que la familia nunca se sienta desatendida."
                        ]
                    },
                    {
                        "titulo": "El fenómeno de la 'segunda víctima' y apoyo al equipo quirúrgico",
                        "rotulos": ["Segunda víctima", "Apoyo entre pares", "Recuperación segura"],
                        "figura": fig_png("asepsia-nb3-vestido-quirurgico", "Cuidado del equipo quirúrgico tras eventos traumáticos para preservar la seguridad clínica futura."),
                        "puntos": [
                            "Tras un evento adverso grave o la muerte inesperada de un paciente en quirófano, el profesional de la salud involucrado suele experimentar culpa intensa, insomnio, flashbacks, pérdida de confianza técnica y síntomas de estrés agudo: fenómeno conocido como la 'segunda víctima' (Albert Wu).",
                            "Un cirujano o residente conmocionado tras una complicación catastrófica tiene mayor riesgo de cometer nuevos errores si se le obliga a continuar operando inmediatamente sin pausa ni soporte emocional.",
                            "Los hospitales con alta cultura de seguridad disponen de programas de apoyo entre pares ('peer support'), donde un colega entrenado ofrece escucha confidencial sin juicio en las primeras 24 horas y canaliza atención psicológica profesional cuando es necesario.",
                            "El liderazgo del Jefe de Residentes y de los adscritos resulta decisivo: acompañar personalmente al residente durante la comunicación difícil con la familia y en el análisis constructivo del caso evita el aislamiento, el desgaste crónico y el abandono profesional.",
                            "Reconocer que incluso los cirujanos más experimentados enfrentan complicaciones mayores y aprender a transformarlas en barreras más sólidas fortalece la resiliencia y la seguridad de todo el servicio.",
                            "Fomentar desde la residencia la cultura de hablar abiertamente sobre los errores aprendidos —como lo hacen los grandes maestros en sesiones constructivas— reduce el aislamiento emocional y acelera la madurez clínica de todo el equipo."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Protocolo de respuesta estructurada ante un evento adverso mayor en TyO",
                    "columnas": ["Fase", "Acción prioritaria", "Error crítico a evitar"],
                    "filas": [
                        ["1. Inmediata (minutos)", "Estabilizar al paciente, pedir ayuda senior/vascular, comunicación en asa cerrada", "Pinzar a ciegas en hemorragia o continuar solo por orgullo"],
                        ["2. Documental (horas)", "Nota objetiva real y preservación de empaques/implantes involucrados", "Alterar, tachar o reescribir notas anteriores del expediente"],
                        ["3. Comunicación (<24 h)", "Open Disclosure privado, empático, con hechos verificados y plan de cuidado", "Ocultar lo ocurrido, culpar a otros o desaparecer del pase de visita"],
                        ["4. Investigación (días)", "Análisis Causa-Raíz multidisciplinario (Ishikawa/5 porqués) con acciones fuertes", "Buscar un culpable individual y solo mandar un memorándum"],
                        ["5. Equipo (inmediato)", "Activar apoyo a la 'segunda víctima' y relevo si el equipo está afectado", "Obligar a operar de inmediato sin pausa ni soporte emocional"]
                    ]
                },
                "banderas_rojas": [
                    "Omitir el marcaje del sitio quirúrgico con el paciente despierto o realizar la pausa quirúrgica de manera mecánica sin verificar lateralidad, nivel vertebral e implantes.",
                    "Alterar, enmendar o falsificar retroactivamente el expediente clínico después de un evento adverso.",
                    "Ocultar una complicación mayor al paciente o culpar a otros miembros del equipo sin investigación previa.",
                    "Ignorar una caída súbita de presión arterial y CO2 espirado durante la cementación femoral (síndrome de implantación de cemento óseo)."
                ],
                "perlas": [
                    "En cirugía de columna, marca el nivel con un instrumento radiopaco fijado al hueso y confirma con fluoroscopía comparando desde el sacro o C2 antes de descomprimir.",
                    "La doble verificación en voz alta de marca, lado, medida y caducidad antes de abrir cada componente protésico elimina errores de implante incompatible.",
                    "Tras un RCA, desconfía de las soluciones que solo dicen 'capacitar o recordar': busca acciones fuertes que rediseñen el proceso para hacer casi imposible el error."
                ]
            },
            "guion": {
                "entrada": "Hablemos ahora de uno de los temas más humanos y exigentes de la cirugía: la seguridad del paciente y el manejo de eventos adversos mayores. Todo ortopedista que opera lo suficiente enfrentará crisis intraoperatorias y complicaciones; la diferencia entre un servicio seguro y uno vulnerable está en sus barreras preventivas y en cómo responde cuando algo sale mal.",
                "puentes": [
                    "Empecemos por la primera línea de defensa: el marcaje del sitio con el paciente despierto, la pausa quirúrgica activa de la OMS y la doble verificación de implantes antes de abrir cada caja.",
                    "Revisemos cómo actuar en segundos ante tres crisis catastróficas reales en quirófano: el síndrome de implantación de cemento, una hemorragia vascular mayor y una caída de potenciales evocados en columna.",
                    "Ahora diferenciemos con precisión entre una complicación inherente, una cuasifalla, un evento adverso y un evento centinela, y por qué jamás se debe alterar el expediente.",
                    "Entremos en el análisis causa-raíz: cómo aplicar el modelo del queso suizo y la cultura justa para diseñar barreras fuertes en lugar de buscar chivos expiatorios.",
                    "Uno de los momentos más difíciles de nuestra carrera es mirar a los ojos al paciente y a su familia tras un evento adverso. Repasemos las reglas de la comunicación honesta o Open Disclosure.",
                    "Y cerraremos hablando del fenómeno de la segunda víctima: cómo cuidar también al cirujano y al residente afectados para proteger su salud y la seguridad de futuros pacientes."
                ],
                "cierre": "La seguridad del paciente no es burocracia: es respeto absoluto por quien pone su cuerpo en nuestras manos. Ejecuta cada pausa quirúrgica con convicción, pide ayuda temprano en una crisis, comunica siempre con honestidad y convierte cada aprendizaje en un sistema más seguro."
            },
            "tarjetas": [
                card("¿Cuándo y cómo debe realizarse el marcaje del sitio quirúrgico para evitar cirugía en lado equivocado?", "Por el cirujano responsable, con marcador indeleble (iniciales, nunca 'X' ambigua) estando el paciente DESPIERTO y participando antes de la sedación."),
                card("¿Cuáles son los tres momentos obligatorios de la Lista de Verificación de Cirugía Segura de la OMS?", "1) Entrada (antes de inducción anestésica), 2) Pausa quirúrgica / Time-out (antes de la incisión cutánea) y 3) Salida (antes de que el paciente abandone el quirófano)."),
                card("¿Cómo se previene y maneja en quirófano una crisis por síndrome de implantación de cemento óseo (BCIS)?", "Prevención con lavado pulsátil, secado, ventilación distal y aviso previo a anestesia; manejo inmediato con O2 al 100 %, vasopresores y soporte hemodinámico."),
                card("¿Cuál es la primera acción correcta ante una hemorragia arterial mayor inesperada en pelvis o rodilla?", "Compresión directa firme con compresas, avisar en voz alta a anestesiología para activar transfusión masiva y llamar de inmediato a cirugía vascular (NO pinzar a ciegas)."),
                card("¿Qué pasos iniciales exige una caída súbita >50–80 % de potenciales evocados motores durante cirugía de deformidad espinal?", "Detener manipulación, elevar PAM >=85 mmHg, corregir anemia/hipotermia/anestésicos, verificar electrodos y revertir corrección o retirar implante sospechoso si persiste."),
                card("¿Por qué es valioso reportar las 'cuasifallas' (near misses) en un hospital?", "Porque revelan debilidades latentes del sistema antes de que causen un daño real al paciente, permitiendo corregir procesos preventivamente."),
                card("¿Qué ilustra el modelo del queso suizo de James Reason en seguridad del paciente?", "Que los eventos adversos graves resultan de la alineación de fallas activas humanas con múltiples vulnerabilidades latentes del sistema."),
                card("¿Qué diferencia a una 'acción fuerte' de una 'acción débil' tras un Análisis Causa-Raíz?", "Las acciones fuertes rediseñan el entorno o crean funciones forzadas que impiden el error; las débiles dependen solo de la memoria humana (avisos o pláticas)."),
                card("¿Cómo clasifica las conductas el marco de Cultura Justa (Just Culture)?", "Error humano involuntario (rediseñar sistema), conducta de riesgo por atajos (reentrenar y corregir incentivos) y conducta temeraria deliberada (sancionar)."),
                card("¿Cuáles son los pilares de la comunicación honesta (Open Disclosure) tras un evento adverso?", "Conversación temprana y privada, hechos verificados sin especular ni culpar a terceros, empatía/disculpa sincera, plan de manejo del daño y seguimiento continuo."),
                card("¿Qué consecuencia tiene alterar retroactivamente una nota del expediente tras un evento adverso?", "Destruye la credibilidad médico-legal y constituye falsificación documental que agrava drásticamente cualquier procedimiento legal."),
                card("¿A qué se refiere el término 'segunda víctima' en seguridad del paciente?", "Al sufrimiento emocional, culpa intensa y riesgo de desgaste o error posterior que experimenta el profesional de la salud involucrado en un evento adverso grave.")
            ],
            "preguntas": [
                preg("Justo antes de iniciar una artroscopia de rodilla izquierda, la pausa quirúrgica revela que la pierna marcada con tinta es la derecha porque el residente marcó el lado equivocado sin preguntarle al paciente despierto. ¿Cómo se clasifica este incidente y qué debes hacer?",
                     ["Evento centinela; continuar operando la izquierda sin decir nada", "Cuasifalla (near miss) detectada por la pausa quirúrgica; detener el procedimiento, verificar expediente/consentimiento/resonancia, reconfirmar lateralidad y reportar la falla del proceso de marcaje", "Complicación esperada de la artroscopia", "Error irrelevante porque aún no se cortó la piel"], 1,
                     "Detectar el error antes de la incisión demuestra el valor vital de la pausa quirúrgica; reportar la cuasifalla permite blindar el protocolo de marcaje."),
                preg("Durante la cementación de un vástago femoral en un anciano de 85 años con fractura de cuello femoral, el anestesiólogo anuncia caída brusca de la presión arterial a 60/35 mmHg y desplome del CO2 espirado. ¿Cuál es el diagnóstico más probable y la acción inmediata?",
                     ["Reacción leve a la cefazolina; continuar impactando con fuerza", "Síndrome de implantación de cemento óseo (BCIS); detener la presurización, iniciar oxígeno 100 %, vasopresores, reanimación volumétrica y soporte hemodinámico inmediato", "Hipotermia benigna; colocar una manta", "Tromboembolia venosa crónica; esperar 15 minutos"], 1,
                     "El BCIS por embolización medular y mediadores vasoactivos puede evolucionar a paro cardiaco en segundos si no se trata agresivamente."),
                preg("Al realizar una osteotomía tibial proximal por vía posterior aparece súbitamente sangrado arterial rojo rutilante y pulsátil profuso. ¿Qué maniobra está CONTRAINDICADA como primer gesto?",
                     ["Aplicar compresión directa sostenida con compresas", "Introducir pinzas hemostáticas a ciegas dentro del lago hemático intentando atrapar el vaso", "Avisar en voz alta a anestesiología y activar transfusión", "Solicitar apoyo inmediato de cirugía vascular"], 1,
                     "Pinzar a ciegas amplía el desgarro arterial, dificulta la reparación vascular primaria y lesiona estructuras nerviosas adyacentes como el nervio tibial."),
                preg("Un comité de calidad realiza un Análisis Causa-Raíz tras haberse implantado una cabeza femoral de 28 mm en un inserto de 32 mm. ¿Cuál de las siguientes propuestas constituye una 'acción fuerte'?",
                     ["Enviar un correo electrónico recordando a todos leer mejor las cajas", "Implementar doble verificación obligatoria en voz alta con escaneo de código de barras que alerta incompatibilidad antes de abrir el empaque estéril", "Regañar al residente frente a todo el servicio", "Colgar un póster genérico en el pasillo"], 1,
                     "Las funciones forzadas y verificaciones electrónicas con escaneo bloquean el error en la fuente en lugar de confiar únicamente en la memoria humana."),
                preg("Al día siguiente de una complicación intraoperatoria grave (lesión nerviosa iatrogénica), ¿cuál es el enfoque ético y práctico correcto con el paciente y su familia?",
                     ["Evitar pasar visita y enviar al residente de primer año a dar informes", "Sostener una reunión privada con empatía, explicar claramente los hechos conocidos, ofrecer disculpa sincera, detallar el plan de manejo/rehabilitación y asegurar seguimiento cercano", "Culpar al fabricante del separador sin haber investigado", "Decir que la lesión ya existía antes de la cirugía"], 1,
                     "La revelación honesta y el acompañamiento clínico cercano son un deber ético y reducen el sufrimiento y la escalada litigiosa."),
                preg("¿Qué distingue a la 'cultura justa' de un enfoque punitivo tradicional al investigar errores en un servicio de ortopedia?",
                     ["Nunca aplica ninguna consecuencia ante negligencia temeraria", "Reconoce que los humanos cometen errores involuntarios en sistemas defectuosos, rediseña procesos ante fallas sistémicas y reserva sanciones solo para conductas deliberadamente temerarias", "Prohíbe realizar sesiones de morbimortalidad", "Oculta los eventos centinela para proteger la imagen hospitalaria"], 1,
                     "La cultura justa fomenta el reporte abierto de riesgos mientras mantiene responsabilidad profesional ante conductas imprudentes deliberadas."),
                preg("En cirugía de columna toracolumbar, ¿qué medida previene con mayor eficacia el error de nivel vertebral?",
                     ["Palpar únicamente las apófisis espinosas a través de la piel", "Tomar imagen fluoroscópica intraoperatoria con marcador radiopaco fijado al hueso y contar sistemáticamente desde el sacro o C2 correlacionando anomalías de transición", "Guiarse únicamente por la longitud de la incisión cutánea", "Contar costillas solo en la radiografía de tórax previa"], 1,
                     "Las vértebras de transición lumbosacras y las variantes costales engañan fácilmente si no se correlaciona imagen preoperatoria e intraoperatoria desde una referencia inequívoca."),
                preg("Tras un evento centinela en quirófano, el cirujano y el residente presentan ansiedad aguda, temblor y bloqueo emocional, y aún quedan dos cirugías electivas programadas en la tarde. ¿Cuál es la decisión más segura?",
                     ["Obligarlos a operar las dos cirugías para que 'se les quite el susto'", "Activar apoyo a la segunda víctima, relevar al equipo afectado o reprogramar los casos electivos para proteger la seguridad de los siguientes pacientes", "Sancionarlos administrativamente en el momento", "Darles café y continuar en 10 minutos"], 1,
                     "Un profesional en estado de choque emocional tiene alto riesgo de cometer nuevos errores; el relevo y el apoyo entre pares protegen tanto al equipo como a los siguientes pacientes.")
            ],
            "caso": {
                "titulo": "Error de verificación evitado y manejo de lesión vascular intraoperatoria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante una cirugía de revisión acetabular, al colocar un tornillo de fijación en el cuadrante anterosuperior del acetábulo, tras retirar la broca brota súbitamente un chorro de sangre arterial roja pulsátil que inunda el campo profundo y la presión arterial cae a 75/40 mmHg. ¿Cuál es tu reacción inmediata en los primeros 30 segundos?",
                        "opciones": [
                            {"t": "Aplicar compresión directa firme con compresas (o taponamiento temporal en el orificio), anunciar la emergencia en voz alta a anestesiología para activar transfusión masiva, mantener la calma y solicitar de inmediato a cirugía vascular preparando exposición ilioinguinal/retroperitoneal", "ok": True, "ir": "n2", "fb": "Correcto. Controlar temporalmente con compresión firme, coordinar reanimación en asa cerrada y traer a cirugía vascular de inmediato salva la vida del paciente."},
                            {"t": "Intentar atrapar el vaso a ciegas con pinzas de Kelly profundas a través del orificio acetabular", "ok": False, "ir": "n1", "fb": "Muy peligroso: desgarras la arteria o vena ilíaca externa intrapélvica convirtiendo una lesión reparable en una exanguinación fatal."},
                            {"t": "Cerrar rápidamente la herida con grapas y pedir una angiotomografía para mañana", "ok": False, "ir": "n1", "fb": "Catastrófico: una lesión arterial activa de vasos ilíacos con choque hipovolémico provoca la muerte en minutos sin control vascular."}
                        ]
                    },
                    "n2": {
                        "texto": "Gracias al control compresivo y al rápido abordaje retroperitoneal conjunto con cirugía vascular, se repara la arteria ilíaca externa y el paciente sobrevive estable en la UCI con perfusión distal íntegra. Al salir del quirófano, debes hablar con la familia y hacer la nota quirúrgica. ¿Cómo procedes?",
                        "opciones": [
                            {"t": "Reunirte en privado con la familia con serenidad y empatía para explicar con honestidad la lesión vascular ocurrida, cómo se resolvió junto con cirugía vascular y el plan de vigilancia en UCI; además documentar fielmente los hechos en el expediente y reportar el caso al comité de calidad para RCA", "ok": True, "ir": "fin", "fb": "Liderazgo quirúrgico y humano ejemplar. La transparencia, la documentación fiel y el análisis sistémico protegen al paciente, a la familia y a futuros casos."},
                            {"t": "Decirle a la familia que todo salió 'sin ningún incidente' y que solo pasó a UCI por protocolo rutinario", "ok": False, "ir": "n2", "fb": "Falla ética grave: ocultar una lesión arterial mayor con abordaje adicional destruye la confianza cuando la familia descubra la cicatriz y la verdad."},
                            {"t": "Omitir en la nota quirúrgica la lesión vascular para evitar preguntas del comité", "ok": False, "ir": "n2", "fb": "Inaceptable ética y legalmente: la ocultación documental invalida la continuidad de cuidados en UCI y constituye falsedad en el expediente."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Crisis salvada y manejada con máxima integridad. Aplicaste manejo de crisis en quirófano, pediste apoyo vascular oportuno, documentaste con veracidad y practicaste comunicación honesta con la familia."
                    }
                }
            },
            "guias": [
                {"nombre": "WHO — Surgical Safety Checklist & Implementation Manual", "anio": 2009, "url": "https://www.who.int/teams/integrated-health-services/patient-safety/research/safe-surgery"},
                {"nombre": "APSF — Bone Cement Implantation Syndrome & Perioperative Patient Safety", "anio": 2022, "url": "https://www.apsf.org/"},
                {"nombre": "BOA / AAOS — Never Events, Wrong-Site Surgery Prevention and Open Disclosure", "anio": 2022, "url": "https://www.boa.ac.uk/standards-guidance.html"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "r4-ges-medico-legal-peritaje",
            "numero": 4,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Marco médico-legal y peritaje en Traumatología y Ortopedia",
            "subtitulo": "Valoración de secuelas, incapacidades laborales (LFT/IMSS), expediente clínico (NOM-004) y responsabilidad profesional",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Expediente NOM-004, consentimiento válido, incapacidades LFT Art. 514, Lex Artis ad hoc y dictamen pericial",
            "preguntaInicial": "Un obrero sufre fractura-luxación de codo derecho en su obra con déficit inicial del nervio cubital; tras operarse recupera el nervio pero queda con arco residual de 25°–115° a los 10 meses: ¿qué requisitos de la NOM-004 blindan la atención inicial y cómo redactas el informe de secuelas para valuación LFT/IMSS?",
            "resumen": {
                "intro": "Traumatología y Ortopedia figura consistentemente entre las especialidades con mayor exposición a quejas, dictámenes de incapacidad laboral y litigios de responsabilidad profesional, ya que atiende lesiones traumáticas de alto impacto donde el paciente con frecuencia espera recuperar el 100 % de su función previa. Dominar los requisitos legales del expediente clínico en México (NOM-004-SSA3-2012), el consentimiento informado válido, la clasificación y valuación de secuelas laborales conforme a la Ley Federal del Trabajo y el IMSS, así como los principios de la Lex Artis ad hoc y el peritaje objetivo es esencial para tu práctica profesional.",
                "secciones": [
                    {
                        "titulo": "Expediente clínico en México (NOM-004-SSA3-2012) como documento probatorio",
                        "rotulos": ["Resguardo 5 años", "Neurovascular escrito", "Sin tachaduras"],
                        "figura": fig_svg("r4-ges-medico-legal", "Pilares médico-legales de la práctica ortopédica en México: NOM-004, LFT/IMSS, Lex Artis y peritaje."),
                        "puntos": [
                            "La NOM-004-SSA3-2012 establece las características obligatorias de integración, titularidad, uso y resguardo del expediente clínico en México (tanto físico como electrónico, en sector público y privado): el expediente es propiedad de la institución o del médico particular y debe conservarse un mínimo de 5 años a partir del último acto médico.",
                            "Todas las notas deben incluir fecha, hora, nombre completo, cédula profesional y firma del médico, redactarse con letra legible (o registro electrónico autenticado), en lenguaje técnico comprensible, SIN abreviaturas ambiguas, SIN tachaduras ni enmendaduras y con orden cronológico estricto.",
                            "En Traumatología y Ortopedia existe una regla probatoria de oro: 'lo que no está escrito en el expediente jurídicamente nunca ocurrió'. Consignar explícitamente el estado neurovascular distal (pulsos, llenado capilar, sensibilidad y motricidad nervio por nervio) ANTES y DESPUÉS de cada reducción, inmovilización o cirugía protege al paciente y al médico ante alegatos de lesión iatrogénica.",
                            "En el expediente quirúrgico deben constar sin excepción: nota preoperatoria con plan y pronóstico, carta de consentimiento informado firmada, lista de verificación de cirugía segura, nota posoperatoria completa (hallazgos, técnica, implantes con lote, conteo de gasas, sangrado, incidentes y plan inmediato) y nota de alta con signos de alarma escritos.",
                            "El paciente (o su representante legal acreditado) tiene derecho a solicitar un resumen clínico por escrito con fines de referencia o seguimiento; la entrega de copias del expediente completo atiende los procedimientos legales y de confidencialidad establecidos por la normativa y autoridad competente.",
                            "En servicios de urgencias traumatológicas con alta saturación, el uso de notas preestructuradas que obliguen a capturar mecanismo de lesión, lesiones asociadas, estado neurovascular distal, profilaxis antitetánica/antibiótica y signos de alarma escritos al alta elimina las omisiones documentales más castigadas en auditorías."
                        ]
                    },
                    {
                        "titulo": "Consentimiento bajo información válido y excepciones en urgencias",
                        "rotulos": ["Proceso informativo", "Riesgos específicos", "Dos testigos"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Elementos obligatorios del consentimiento informado y documentación de riesgos específicos."),
                        "puntos": [
                            "El consentimiento informado no es un formulario genérico firmado apresuradamente en la puerta del quirófano: es un proceso comunicativo ético-legal que culmina en un documento escrito conforme a la NOM-004.",
                            "Un consentimiento jurídicamente robusto debe especificar en lenguaje claro: diagnóstico, procedimiento propuesto, beneficios esperados, riesgos específicos y complicaciones frecuentes o graves del acto (p. ej. infección, pseudoartrosis, rigidez, lesión neurovascular, trombosis, necesidad de retiro de material o reintervención), alternativas terapéuticas (incluido el manejo conservador) y la autorización para atender contingencias derivadas del acto autorizado.",
                            "Debe estar fechado y firmado por el paciente (o tutor/representante legal si es menor de edad o incapaz), el médico tratante y dos testigos.",
                            "En casos de urgencia vital inmediata o riesgo inminente de pérdida de la extremidad donde el paciente esté inconsciente o incapacitado y no exista familiar o representante presente, la normativa permite actuar sin firma previa, siempre que se asiente la justificación clínica en el expediente respaldada por la firma de al menos dos médicos.",
                            "Comunicar desde el inicio que las fracturas graves o las artroplastias conllevan secuelas residuales posibles y que la medicina es una obligación de medios —nunca de resultado garantizado— previene la mayoría de los conflictos derivados de expectativas irreales.",
                            "Cuando un paciente competente rechaza un tratamiento indicado (como una amputación salvavidas o una fasciotomía urgente), el médico debe explicarle claramente los riesgos específicos de la negativa —incluyendo riesgo de muerte o pérdida de extremidad— y documentar la hoja de alta voluntaria o rechazo informado con firmas del paciente y testigos."
                        ]
                    },
                    {
                        "titulo": "Riesgos de trabajo, incapacidades y tabla de valuación (LFT / IMSS)",
                        "rotulos": ["Riesgo de trabajo", "IT, IPP e IPT", "Tabla LFT Art. 514"],
                        "figura": fig_svg("r4-ges-medico-legal", "Diferenciación entre enfermedad general y riesgo de trabajo, tipos de incapacidad y valuación de secuelas."),
                        "puntos": [
                            "En el sistema laboral y de seguridad social mexicano (Ley Federal del Trabajo y Ley del Seguro Social / IMSS), el ortopedista participa directamente en el diagnóstico y seguimiento que sustenta la calificación de Medicina del Trabajo.",
                            "Se distinguen dos orígenes jurídicos fundamentales: Riesgo de Trabajo (accidentes ocurridos en ejercicio o con motivo del trabajo, accidentes en trayecto directo domicilio-trabajo-domicilio, y enfermedades de trabajo vinculadas causalmente al puesto) frente a Enfermedad General o accidente no laboral; el riesgo de trabajo otorga subsidio del 100 % del salario registrado desde el primer día y prestaciones específicas.",
                            "Existen tres tipos de incapacidad laboral: 1) Incapacidad Temporal (IT), pérdida de facultades que impide laborar por un periodo mientras ocurre curación o rehabilitación; 2) Incapacidad Permanente Parcial (IPP), disminución definitiva de facultades o aptitudes tras alcanzar la máxima mejoría médica; y 3) Incapacidad Permanente Total (IPT), pérdida de facultades que imposibilita desempeñar cualquier trabajo por el resto de la vida.",
                            "La valuación porcentual de secuelas en México se rige por la Tabla de Valuación de Incapacidades Permanentes del Artículo 514 de la Ley Federal del Trabajo (actualizada en reforma reciente), que asigna rangos porcentuales específicos a amputaciones, anquilosis, pseudoartrosis, acortamientos de extremidades, rigideces articulares y lesiones de nervios periféricos.",
                            "Para emitir un informe útil para Medicina del Trabajo, el ortopedista debe documentar mediciones objetivas y reproducibles: goniometría exacta activa y pasiva comparada con el lado sano, perímetros musculares, fuerza por escala MRC, sensibilidad dermatómica y consolidación radiográfica, indicando si el paciente ya alcanzó su máxima mejoría médica.",
                            "En el IMSS y sistemas equivalentes, la calificación formal de riesgo de trabajo (formatos como ST-7 para probable accidente laboral y ST-3 para dictamen de incapacidad permanente o defunción) corresponde a Medicina del Trabajo, apoyándose en el diagnóstico y evolución objetiva documentada por Traumatología y Ortopedia."
                        ]
                    },
                    {
                        "titulo": "Responsabilidad profesional médica y concepto de Lex Artis ad hoc",
                        "rotulos": ["Obligación de medios", "Lex Artis ad hoc", "CONAMED y vías legales"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Marco jurídico de la responsabilidad médica y mecanismos alternativos de resolución en México."),
                        "puntos": [
                            "El ejercicio de la medicina constituye jurídicamente una obligación de medios (aplicar conocimientos actualizados, diligencia, prudencia y recursos disponibles), NO una obligación de resultados garantizados; la sola aparición de una complicación no implica mala práctica.",
                            "La 'Lex Artis ad hoc' es el criterio valorativo que determina si el acto médico concreto se ajustó a las buenas prácticas científicas vigentes en las circunstancias específicas de tiempo, lugar, complejidad del caso y recursos disponibles del hospital donde se atendió al paciente.",
                            "La mala práctica médica por culpa se analiza habitualmente bajo tres figuras: impericia (falta de conocimientos o habilidades técnicas exigibles al especialista), imprudencia (actuar de manera temeraria o precipitada asumiendo riesgos injustificados) y negligencia (omisión de cuidados, vigilancia o seguimiento debidos).",
                            "En México, un conflicto derivado de atención médica puede ventilarse por distintas vías: 1) conciliación o arbitraje especializado ante la CONAMED (Comisión Nacional de Arbitraje Médico, mecanismo técnico gratuito y expedito); 2) vía civil (reparación del daño patrimonial o moral); 3) vía administrativa (servidores públicos en instituciones estatales/federales); y 4) vía penal (solo en delitos dolosos o lesiones/homicidio culposos graves).",
                            "Contar con un seguro de responsabilidad civil profesional vigente y asesoría legal especializada antes de emitir declaraciones ante autoridades es una medida prudente e indispensable para todo cirujano en ejercicio.",
                            "Para configurar responsabilidad civil médica se requieren generalmente tres elementos probados: la existencia de un hecho ilícito o apartamiento de la Lex Artis, la existencia de un daño real verificable y un nexo causal directo entre la conducta médica y dicho daño."
                        ]
                    },
                    {
                        "titulo": "El ortopedista como perito: objetividad, método y dictamen técnico",
                        "rotulos": ["Imparcialidad", "Causalidad y secuela", "Estructura del dictamen"],
                        "figura": fig_svg("r4-ges-medico-legal", "Estructura metodológica del dictamen pericial ortopédico objetivo."),
                        "puntos": [
                            "Un peritaje médico-ortopédico es un dictamen técnico solicitado por una autoridad judicial, arbitral o administrativa para ilustrar cuestiones científicas ajenas al derecho: nexo de causalidad entre un traumatismo y una lesión, apego a la Lex Artis en una atención previa o magnitud real de secuelas anatómicas y funcionales.",
                            "El deber supremo del perito es la imparcialidad y el rigor científico absoluto: el perito auxilia a la justicia con la verdad técnica, jamás actúa como abogado encubierto de una de las partes ni emite descalificaciones personales contra colegas.",
                            "Para evaluar causalidad traumática deben comprobarse criterios médico-legales clásicos: realidad y suficiencia del traumatismo, concordancia topográfica, continuidad evolutiva cronológica y exclusión de estado anterior preexistente (p. ej. diferenciar una artrosis crónica severa preexistente de un desgarro agudo laboral).",
                            "Un dictamen pericial bien estructurado contiene: identificación y objeto de la pericia, metodología y documentos/estudios analizados, exploración física objetiva (incluyendo maniobras de congruencia o signos de Waddell en columna cuando corresponda), análisis técnico fundamentado en literatura y guías vigentes, y conclusiones numeradas claras que respondan exactamente las preguntas planteadas.",
                            "También debe evaluarse con tacto y objetividad la congruencia entre los síntomas referidos y los hallazgos anatómicos (atrofia por desuso, callosidades en manos o plantas, estudios de electrodiagnóstico) sin acusar de simulación sin pruebas objetivas.",
                            "La calidad de un perito ortopedista se reconoce por su capacidad de traducir conceptos complejos —como consolidación viciosa, inestabilidad articular o necrosis avascular— a un lenguaje claro, verificable y sin sesgo que permita al juzgador tomar una decisión justa."
                        ]
                    },
                    {
                        "titulo": "Prevención práctica de litigios desde el consultorio y quirófano",
                        "rotulos": ["Relación médico-paciente", "Expectativas realistas", "Seguimiento cercano"],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Buenas prácticas cotidianas que elevan la calidad asistencial y previenen conflictos médico-legales."),
                        "puntos": [
                            "Las estadísticas de la CONAMED muestran consistentemente que la mala comunicación, el trato descortés, la falta de información clara sobre pronóstico y las fallas en el expediente clínico están presentes en la inmensa mayoría de las quejas contra traumatólogos.",
                            "Invertir cinco minutos extra antes de la cirugía para explicar qué sí y qué no logra una operación (por ejemplo, que tras una fractura compleja de pilón tibial o calcáneo puede persistir rigidez y riesgo de artrosis postraumática pese a una reconstrucción impecable) desactiva conflictos futuros.",
                            "Evitar promesas absolutas ('va a quedar como nuevo en un mes'), evitar comentarios despectivos infundados sobre tratamientos previos realizados por otros colegas sin conocer el expediente original ('crítica de pasillo') y respetar el alcance de la propia competencia (referir casos fuera de entrenamiento) son reglas de oro de defensa preventiva.",
                            "Registrar las inasistencias del paciente a sus citas de control o el incumplimiento documentado de indicaciones (como apoyar precozmente un yeso o retirar un fijador) en notas objetivas y neutrales protege la trazabilidad del curso clínico.",
                            "Finalmente, recordar que el mejor blindaje jurídico no es la 'medicina defensiva' (pedir estudios innecesarios por miedo), sino la medicina excelente, humana, basada en evidencia y meticulosamente documentada.",
                            "Ante una citación judicial o una queja en CONAMED, responder con serenidad, reunir copia fiel del expediente y los estudios de imagen completos, no alterar ningún registro y apoyarse en asesoría médico-legal especializada permite defender adecuadamente una práctica apegada a la ciencia."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida médico-legal para el ortopedista en México",
                    "columnas": ["Área legal", "Norma / Referencia", "Requisito práctico clave"],
                    "filas": [
                        ["Expediente clínico", "NOM-004-SSA3-2012", "Resguardo >=5 años, fecha/hora/firma, estado neurovascular pre y pos, sin tachaduras"],
                        ["Consentimiento informado", "NOM-004 + LGS", "Riesgos específicos, alternativas, firma de paciente, médico y 2 testigos"],
                        ["Urgencia sin consentimiento", "NOM-004", "Riesgo vital/extremidad sin representante: justificar con firma de >=2 médicos"],
                        ["Incapacidades laborales", "LFT Art. 514 / IMSS", "Diferenciar riesgo de trabajo vs enfermedad general; medir goniometría objetiva"],
                        ["Resolución de conflictos", "CONAMED / Lex Artis", "Obligación de medios; apego a Lex Artis ad hoc según circunstancias y recursos"]
                    ]
                },
                "banderas_rojas": [
                    "Omitir el registro escrito del examen neurovascular distal antes y después de una reducción cerrada, colocación de yeso o cirugía ortopédica.",
                    "Operar un procedimiento electivo con un formato de consentimiento en blanco, sin especificar riesgos propios de la cirugía o sin firmas de paciente y testigos.",
                    "Emitir comentarios despectivos contra el tratamiento previo de un colega frente al paciente sin revisar radiografías iniciales ni el expediente completo.",
                    "Realizar un peritaje parcializado sin exploración objetiva ni sustento bibliográfico, o diagnosticar 'simulación' sin pruebas clínicas de incongruencia."
                ],
                "perlas": [
                    "La medicina es jurídicamente una obligación de medios (Lex Artis ad hoc), nunca una promesa de resultado garantizado.",
                    "En trauma laboral (IMSS/LFT), tu nota de ortopedia debe aportar mediciones objetivas (goniometría bilateral, perímetros, MRC y consolidación) y declarar cuándo se alcanzó la máxima mejoría médica.",
                    "La 'crítica de pasillo' sin conocer las condiciones iniciales de una fractura es uno de los mayores detonantes injustos de demandas en Traumatología."
                ]
            },
            "guion": {
                "entrada": "Llegamos al cuarto tema de este bloque: el marco médico-legal y el peritaje en Traumatología y Ortopedia en México. Conocer la ley no sirve para practicar medicina defensiva, sino para proteger a tus pacientes, documentar con rigor científico tu trabajo y desenvolverte con seguridad ante incapacidades laborales o peritajes.",
                "puentes": [
                    "Empecemos por la columna vertebral probatoria de cualquier acto médico en México: la NOM-004 del expediente clínico y la regla de oro del registro neurovascular antes y después de cada intervención.",
                    "Revisemos los requisitos reales de un consentimiento bajo información jurídicamente válido y la excepción exacta para urgencias vitales cuando el paciente no puede firmar.",
                    "Pasemos a la práctica cotidiana en seguridad social y medicina del trabajo: cómo se distinguen riesgos de trabajo y enfermedad general, los tres tipos de incapacidad y la tabla de valuación del Artículo 514 de la Ley Federal del Trabajo.",
                    "Analicemos ahora el concepto jurídico de Lex Artis ad hoc, la obligación de medios y las vías de resolución de controversias en México, empezando por la CONAMED.",
                    "Veremos también cómo actuar con rigor e imparcialidad si alguna vez se te solicita elaborar un dictamen pericial ortopédico sobre secuelas o nexo de causalidad.",
                    "Y cerraremos con las medidas preventivas más efectivas contra litigios, todas basadas en buena comunicación, expectativas honestas y respeto entre colegas."
                ],
                "cierre": "Un expediente limpio, un consentimiento informado honesto y un trato cercano y respetuoso con cada paciente y su familia son las mejores herramientas médico-legales que existen. Ejerce siempre apegado a la Lex Artis y documenta tu trabajo con el mismo orgullo con el que operas."
            },
            "tarjetas": [
                card("¿Cuál es el periodo mínimo obligatorio de conservación del expediente clínico según la NOM-004-SSA3-2012?", "Mínimo 5 años contados a partir de la fecha del último acto médico."),
                card("¿Qué registro específico en Traumatología y Ortopedia resulta crítico antes y después de toda reducción, yeso o cirugía?", "El estado neurovascular distal detallado (pulsos, llenado capilar, sensibilidad y motricidad nervio por nervio)."),
                card("¿Qué firmas exige la NOM-004 para la validez del consentimiento bajo información?", "Firma del paciente (o representante legal), del médico tratante y de dos testigos."),
                card("¿En qué situación permite la NOM-004 operar sin consentimiento firmado previamente?", "En urgencia vital inmediata o riesgo inminente con paciente incapacitado y ausencia de representante legal, asentando justificación firmada por al menos dos médicos."),
                card("¿Qué artículo de la Ley Federal del Trabajo en México contiene la Tabla de Valuación de Incapacidades Permanentes?", "El Artículo 514 de la Ley Federal del Trabajo."),
                card("¿Cuáles son los tres tipos de incapacidad laboral reconocidos por la LFT y el IMSS?", "Incapacidad Temporal (IT), Incapacidad Permanente Parcial (IPP) e Incapacidad Permanente Total (IPT)."),
                card("¿Qué diferencia a un riesgo de trabajo de una enfermedad general en el sistema laboral mexicano?", "El riesgo de trabajo incluye accidentes en ejercicio/motivo laboral, accidentes en trayecto y enfermedades profesionales, con subsidio del 100 % desde el día 1."),
                card("¿Por qué el acto médico se considera jurídicamente una 'obligación de medios' y no de resultados?", "Porque el médico está obligado a aplicar diligencia, conocimiento científico actualizado y recursos disponibles (Lex Artis), pero no puede garantizar biológicamente la curación sin complicaciones."),
                card("¿Qué significa 'Lex Artis ad hoc' en responsabilidad profesional médica?", "El estándar de buenas prácticas científicas evaluado según las circunstancias específicas de tiempo, lugar, complejidad del paciente y recursos reales disponibles."),
                card("¿Qué diferencia a impericia, imprudencia y negligencia en mala práctica médica?", "Impericia = falta de conocimiento/habilidad exigible; imprudencia = actuar precipitadamente asumiendo riesgo injustificado; negligencia = omisión de cuidado o vigilancia debidos."),
                card("¿Qué función cumple la CONAMED en México?", "Comisión Nacional de Arbitraje Médico: ofrece conciliación y arbitraje técnico especializado, gratuito e imparcial para resolver controversias derivadas de la atención médica."),
                card("¿Qué datos objetivos debe aportar el ortopedista en un informe de valoración de secuelas laborales?", "Goniometría activa/pasiva bilateral, fuerza muscular (MRC), perímetros, sensibilidad dermatómica, estado radiográfico y declaración de máxima mejoría médica.")
            ],
            "preguntas": [
                preg("Un paciente que sufrió una fractura de húmero diafisario hace 6 meses alega que su parálisis del nervio radial ocurrió durante la osteosíntesis con placa posterior. Al revisar el expediente original, el residente de guardia olvidó escribir la exploración neurológica de ingreso en urgencias. ¿Qué principio probatorio perjudica severamente la defensa médica?",
                     ["El principio de inmunidad hospitalaria", "La regla documental de la NOM-004: al no quedar asentado el déficit previo al acto quirúrgico, no puede probarse que la parálisis era preexistente y no iatrogénica", "No afecta porque los nervios radiales siempre se lesionan", "Basta con agregar ahora una nota con fecha de hace 6 meses"], 1,
                     "Documentar el examen neurovascular pre y posoperatorio es indispensable; agregar notas retroactivas falsificadas es delito grave."),
                preg("Llega a urgencias un joven politraumatizado inconsciente, sin acompañantes ni familiares localizables, con fractura abierta de tibia y lesión arterial poplítea que amenaza la extremidad y la vida. ¿Cómo se documenta legalmente la intervención quirúrgica inmediata conforme a la NOM-004?",
                     ["Esperar 24 horas hasta encontrar un familiar", "Proceder inmediatamente a cirugía de salvamento asentando en el expediente la justificación de urgencia vital con la firma de al menos dos médicos", "Pedir a un guardia de seguridad que firme como tutor legal", "No operarlo y trasladarlo sin estabilizar"], 1,
                     "La NOM-004 contempla expresamente la excepción de urgencia vital/pérdida de órgano con paciente incapacitado sin representante, respaldada por la firma de al menos dos médicos."),
                preg("Un obrero sufre una fractura grave de calcáneo al caer de un andamio en su fábrica; tras 10 meses de cirugía y rehabilitación alcanza consolidación y máxima mejoría médica, pero persiste con rigidez subastragalina dolorosa que limita su marcha en terrenos irregulares aunque puede desempeñar otras labores. ¿Qué tipo de incapacidad le corresponde valuar bajo el Art. 514 de la LFT?",
                     ["Incapacidad Temporal indefinida", "Incapacidad Permanente Parcial (IPP) por riesgo de trabajo", "Incapacidad Permanente Total automática", "Enfermedad general sin secuelas"], 1,
                     "Al quedar una disminución anatómica/funcional definitiva tras máxima mejoría sin impedir toda actividad laboral, se valúa como Incapacidad Permanente Parcial."),
                preg("Un paciente demanda porque desarrolló infección profunda tardía tras una fractura abierta Gustilo IIIB, pese a que recibió antibiótico en <1 hora, desbridamiento meticuloso, fijación adecuada y cobertura de colgajo oportuna con consentimiento específico. ¿Bajo qué concepto jurídico se evalúa la actuación del equipo?",
                     ["Obligación de resultados garantizados", "Apego a la Lex Artis ad hoc (obligación de medios): una complicación inherente bien atendida y prevista en consentimiento no constituye mala práctica", "Responsabilidad penal automática", "Impericia por definición"], 1,
                     "El derecho médico reconoce la incertidumbre biológica; cumplir la Lex Artis ad hoc con consentimiento informado específico excluye responsabilidad por culpa."),
                preg("¿Qué conducta describe con precisión una falla por 'negligencia' médica en ortopedia?",
                     ["Intentar una cirugía de pelvis compleja sin tener formación ni supervisión", "Omitir la vigilancia neurovascular y de signos de síndrome compartimental durante 18 horas en un paciente con yeso circular y dolor refractario", "Operar una fractura de cadera en 24 horas con técnica estándar", "Referir un tumor óseo a un centro oncológico"], 1,
                     "La negligencia consiste en omitir los cuidados, vigilancia o seguimiento razonablemente exigibles al médico."),
                preg("Al elaborar un dictamen pericial ortopédico solicitado por un juez sobre una lumbalgia supuestamente secundaria a un choque vehicular leve de hace un año, ¿cuál es tu obligación ética principal como perito?",
                     ["Favorecer siempre a la parte que pagó tus honorarios", "Emitir un dictamen técnico imparcial, fundamentado en exploración física verificable, estudios de imagen, criterios de causalidad y literatura científica vigente", "Descalificar personalmente al médico que trató antes al paciente", "Copiar el expediente sin explorar al paciente"], 1,
                     "La imparcialidad científica y la objetividad técnica son el fundamento de toda pericia médica."),
                preg("Según la NOM-004-SSA3-2012, ¿cuál de los siguientes requisitos es OBLIGATORIO en todas las notas del expediente clínico?",
                     ["Escribir con abreviaturas personales para ahorrar espacio", "Fecha, hora, nombre completo, cédula profesional, firma del médico, lenguaje claro sin tachaduras ni enmendaduras", "Guardar el expediente solo 6 meses", "Permitir que el paciente se lleve el expediente original a su casa"], 1,
                     "El expediente es propiedad de la institución o prestador (con resguardo mínimo de 5 años) y debe estar íntegramente identificado y libre de alteraciones."),
                preg("¿Cuál es la actitud más profesional cuando llega a tu consultorio un paciente con una pseudoartrosis tras una cirugía efectuada por otro traumatólogo?",
                     ["Decirle al paciente que el otro doctor 'le hizo una porquería' antes de ver las placas iniciales", "Solicitar las radiografías iniciales y resumen clínico, explicar objetivamente los factores biológicos y mecánicos de la pseudoartrosis y concentrarse en el plan reconstructivo actual", "Negarse a atenderlo", "Alentarlo a demandar sin analizar el expediente"], 1,
                     "Juzgar sin conocer la lesión inicial, los recursos ni el apego del paciente es antiético y fomenta conflictos injustos; la prioridad es resolver profesionalmente el problema actual.")
            ],
            "caso": {
                "titulo": "Documentación NOM-004 y valoración objetiva de secuelas laborales en IMSS/LFT",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en urgencias a un trabajador de la construcción de 38 años que cayó 3 metros en su obra (riesgo de trabajo) sufriendo fractura-luxación de codo derecho con lesión inicial del nervio cubital (parestesias en 4.° y 5.° dedos y debilidad de interóseos MRC 3/5). Estás por pasar a reducción cerrada bajo sedación y posterior osteosíntesis. ¿Qué dos elementos documentales son innegociables ANTES de sedar al paciente?",
                        "opciones": [
                            {"t": "Asentar en la nota de ingreso la exploración neurovascular detallada previa (registrando claramente el déficit cubital preexistente y el pulso radial) y recabar consentimiento informado específico con riesgos de rigidez, inestabilidad y lesión neurológica firmado por paciente, médico y dos testigos", "ok": True, "ir": "n2", "fb": "Correcto. Registrar el déficit cubital ANTES de intervenir demuestra que era traumático y no iatrogénico, y el consentimiento específico cumple la NOM-004."},
                            {"t": "Pasarlo rápido a quirófano sin escribir la exploración del nervio cubital y anotarla al día siguiente si se acuerda", "ok": False, "ir": "n1", "fb": "Error probatorio grave: sin registro previo al acto médico, cualquier déficit persistente podría atribuirse injustamente a tu manipulación o cirugía."},
                            {"t": "Usar un formato genérico que solo dice 'autorizo cualquier procedimiento' sin mencionar riesgos específicos", "ok": False, "ir": "n1", "fb": "Un consentimiento genérico en blanco carece de validez real como proceso informativo conforme a la NOM-004."}
                        ]
                    },
                    "n2": {
                        "texto": "Diez meses después, la fractura está consolidada, el nervio cubital se recuperó completamente (sensibilidad normal y fuerza MRC 5/5), pero tras 6 meses de rehabilitación supervisada el paciente alcanzó su máxima mejoría médica con un arco residual de flexo-extensión de codo de 25° a 115° (déficit de extensión de 25°) y pronosupinación completa. Medicina del Trabajo te solicita un informe de alta de ortopedia para valuación bajo la LFT. ¿Cómo redactas tus conclusiones?",
                        "opciones": [
                            {"t": "Reportar mediciones goniométricas objetivas bilaterales (codo derecho 25°–115° vs sano 0°–140°), recuperación neurológica completa, consolidación radiográfica y señalar que alcanzó máxima mejoría médica para que Medicina del Trabajo realice la valuación de posible IPP conforme al Art. 514 de la LFT", "ok": True, "ir": "fin", "fb": "Excelente informe técnico: proporcionas datos objetivos, verificables y precisos respetando la competencia legal de Medicina del Trabajo."},
                            {"t": "Escribir únicamente 'quedó casi bien, alta sin secuelas' omitiendo el déficit de extensión de 25°", "ok": False, "ir": "n2", "fb": "Injusto e inexacto: omitir una limitación funcional objetiva perjudica los derechos laborales legales del trabajador."},
                            {"t": "Asignar arbitrariamente una Incapacidad Permanente Total del 100 % sin mediciones goniométricas", "ok": False, "ir": "n2", "fb": "Incorrecto: un arco funcional útil de 25°–115° no impide desempeñar todo trabajo y la valuación porcentual formal corresponde a Medicina del Trabajo."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manejo médico-legal impecable. Blindaste la atención desde urgencias con documentación NOM-004 completa y emitiste un informe técnico objetivo para la valuación justa de secuelas laborales."
                    }
                }
            },
            "guias": [
                {"nombre": "DOF México — NOM-004-SSA3-2012 Del expediente clínico", "anio": 2012, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5272787&fecha=15/10/2012"},
                {"nombre": "DOF México — Reforma a la Tabla de Enfermedades y Valuación de Incapacidades Permanentes (LFT Art. 513 y 514)", "anio": 2023, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5710412&fecha=04/12/2023"},
                {"nombre": "DOF México — Ley General de Salud (Responsabilidad profesional, consentimiento y atención médica)", "anio": 2024, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5721912&fecha=01/04/2024"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "r4-ges-regulacion-cofepris",
            "numero": 5,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Regulación sanitaria en México",
            "subtitulo": "Normativa COFEPRIS para dispositivos médicos implantables, tecnovigilancia y estándares de certificación hospitalaria",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Dispositivos Clase III COFEPRIS, tecnovigilancia NOM-240, cero reúso, certificación CSG/MISP y RPBI NOM-087",
            "preguntaInicial": "Antes de abrir un componente tibial de ATR detectas que carece de registro sanitario COFEPRIS y tiene el sello del blíster parcialmente despegado; semanas después retiras un clavo fracturado prematuramente: ¿cuál es tu actuación regulatoria conforme a la LGS y la NOM-240-SSA1?",
            "resumen": {
                "intro": "Cada prótesis, tornillo, clavo intramedular, cemento con antibiótico, sustituto óseo o sutura que colocas en el cuerpo de un paciente está regulado por la Ley General de Salud y supervisado por la Comisión Federal para la Protección contra Riesgos Sanitarios (COFEPRIS). Asimismo, los hospitales donde operarás se evalúan bajo los estándares de certificación del Consejo de Salubridad General (CSG) y las Metas Internacionales de Seguridad del Paciente. Dominar esta normativa evita sanciones administrativas, impide el uso de implantes irregulares y convierte al ortopedista en un agente activo de tecnovigilancia.",
                "secciones": [
                    {
                        "titulo": "Clasificación de dispositivos médicos y registro sanitario ante COFEPRIS",
                        "rotulos": ["LGS Art. 262", "Implantes = Clase III", "Registro vigente"],
                        "figura": fig_svg("r4-ges-regulacion-cofepris", "Esquema regulatorio mexicano: clasificación de dispositivos médicos, tecnovigilancia NOM-240 y estándares CSG."),
                        "puntos": [
                            "El Artículo 262 de la Ley General de Salud define los dispositivos médicos (equipo médico, prótesis, órtesis, ayudas funcionales, materiales quirúrgicos y de curación) y los clasifica por nivel de riesgo sanitario en tres clases.",
                            "Clase I: insumos conocidos en la práctica médica que no se introducen en el organismo y tienen riesgo mínimo (p. ej. vendas elásticas, férulas externas simples, muletas). Clase II: insumos con variaciones en material o concentración o que se introducen al organismo permaneciendo menos de 30 días (p. ej. sondas, clavos percutáneos temporales cortos, algunos materiales de curación).",
                            "Clase III: insumos nuevos o recientemente aceptados en la práctica médica, o TODOS aquellos que se introducen en el organismo y permanecen en él por MÁS de 30 días —esto incluye la totalidad de prótesis articulares, placas, tornillos, clavos intramedulares, cajas intersomáticas, anclas de sutura, cemento óseo y sustitutos óseos implantables.",
                            "Todo dispositivo médico Clase III comercializado o implantado en México debe contar con Registro Sanitario vigente emitido por COFEPRIS (clave alfanumérica tipo 'XXXXC202X SSA'), etiquetado en español conforme a la NOM-137-SSA1 y distribuidor legalmente autorizado.",
                            "Implantar material de 'contrabando técnico', sin registro sanitario vigente, con registro vencido o procedente de muestras demostrativas ('solo para uso educativo / no implantar en humanos') constituye una violación sanitaria gravísima que expone al paciente a fallas catastróficas y al médico a responsabilidad civil, administrativa y penal.",
                            "La verificación rápida de legitimidad de un implante en quirófano revisa cuatro elementos en la caja original sellada: número de registro sanitario COFEPRIS vigente, nombre del fabricante/importador autorizado en español (NOM-137), fecha de caducidad de esterilidad y número de lote/serie trazable."
                        ]
                    },
                    {
                        "titulo": "Tecnovigilancia obligatoria en México (NOM-240-SSA1-2012)",
                        "rotulos": ["NOM-240-SSA1", "Incidente adverso", "Reporte oportuno"],
                        "figura": fig_png("bases-nb3-biomateriales", "Vigilancia poscomercialización de biomateriales e implantes ante fallas mecánicas o de empaque."),
                        "puntos": [
                            "La tecnovigilancia (regulada por la NOM-240-SSA1-2012) es el conjunto de actividades que tienen por objeto identificar y evaluar los incidentes adversos producidos por los dispositivos médicos en uso, así como identificar factores de riesgo asociados con el fin de proteger la salud pública.",
                            "Un incidente adverso en ortopedia incluye: fractura o fatiga prematura inesperada de una placa, clavo o vástago; delaminación o desgaste acelerado anómalo de polietileno; ruptura de una broca o destornillador que deja fragmentos metálicos; defecto en el sellado estéril de un empaque; o errores de etiquetado de medida en la caja.",
                            "La NOM-240 establece que NO solo el fabricante, sino los hospitales (a través de su Unidad de Tecnovigilancia) y todos los profesionales de la salud tienen la responsabilidad de notificar los incidentes adversos ante el Centro Nacional de Farmacovigilancia / COFEPRIS.",
                            "Los plazos de notificación dependen de la gravedad: los incidentes graves (que causaron muerte o deterioro grave de la salud, como una reoperación mayor por falla de implante) deben notificarse de forma prioritaria (en los primeros días hábiles tras conocerse) y conservarse el implante explantado descontaminado y embalado —sin destruirlo ni tirarlo a la basura— para investigación técnica.",
                            "Consultar periódicamente las alertas sanitarias emitidas por COFEPRIS sobre dispositivos médicos permite suspender de inmediato lotes comprometidos y dar seguimiento oportuno a los pacientes.",
                            "Un incidente adverso reportado a tecnovigilancia no implica automáticamente culpa del cirujano: por el contrario, documenta con transparencia que se identificó una falla de diseño o fabricación del dispositivo y aporta datos vitales para retirar lotes peligrosos del mercado."
                        ]
                    },
                    {
                        "titulo": "Prohibición del reúso de dispositivos de un solo uso y buenas prácticas (NOM-241)",
                        "rotulos": ["Un solo uso (SUD)", "Cero reúso ilegal", "NOM-241 fabricación"],
                        "figura": fig_png("asepsia-nb3-campo-esteril", "Control de empaque estéril, integridad de dispositivos desechables y trazabilidad en quirófano."),
                        "puntos": [
                            "En Traumatología y Ortopedia existen múltiples insumos etiquetados por el fabricante con el símbolo universal de un '2' tachado ('Dispositivo de un solo uso / Single Use Device'): brocas desechables, puntas de rasurador artroscópico (shavers), puntas de radiofrecuencia, hojas de sierra, fresas de alta velocidad y, por supuesto, tornillos, placas o prótesis.",
                            "Reutilizar implantes retirados de un paciente en otro paciente está absolutamente prohibido por riesgo de fatiga metalúrgica oculta, corrosión, falla mecánica y transmisión de priones o patógenos resistentes a la esterilización.",
                            "Igualmente, reesterilizar insumos desechables de un solo uso (como puntas de shaver o brocas descartables) sin un proceso validado y autorizado degrada el filo, produce necrosis térmica ósea, libera partículas metálicas dentro de la articulación y puede transmitir infecciones cruzadas por imposibilidad de limpiar lúmenes internos estrechos.",
                            "La NOM-241-SSA1-2021 establece las Buenas Prácticas de Fabricación de dispositivos médicos en México (gestión de calidad ISO 13485, validación de esterilización, almacenamiento y trazabilidad de distribución), garantizando la calidad desde la planta hasta el quirófano.",
                            "La tarjeta de implante entregada al paciente al alta (con fabricante, modelo, número de lote/serie, fecha y hospital) es una buena práctica regulatoria internacional que facilita futuras revisiones, alertas sanitarias y controles de seguridad en resonancia magnética.",
                            "Además de los implantes metálicos, los sustitutos óseos sintéticos, el cemento con antibiótico, las membranas de colágeno y los equipos electromédicos (torres artroscópicas, electrocauterios, motores de sierra) requieren mantenimiento preventivo calibrado con bitácora vigente conforme a la normativa hospitalaria."
                        ]
                    },
                    {
                        "titulo": "Certificación de hospitales en México: Consejo de Salubridad General (CSG)",
                        "rotulos": ["CSG / MUEC", "Estándares centrados en paciente", "Infraestructura NOM-016"],
                        "figura": fig_png("r3-ges-nb3-seguridad", "Integración de las Metas Internacionales de Seguridad del Paciente en la certificación hospitalaria."),
                        "puntos": [
                            "El Consejo de Salubridad General (CSG) —a través de sus estándares de certificación hospitalaria y del Modelo Único de Evaluación de la Calidad (MUEC)— evalúa voluntaria y rigurosamente que los hospitales públicos y privados de México cumplan requisitos elevados de seguridad del paciente y calidad de la atención.",
                            "La certificación evalúa tanto estándares centrados en el paciente (acceso y continuidad, derechos, evaluación clínica, atención quirúrgica y anestésica, manejo y uso de medicamentos) como estándares centrados en la gestión (prevención y control de infecciones PCI, gestión y seguridad de instalaciones FMS, competencias del personal y mejora continua).",
                            "En el ámbito de Traumatología y Ortopedia, los auditores del CSG revisan con lupa: integración completa del expediente clínico (NOM-004), ejecución real de la pausa quirúrgica y marcaje de sitio, trazabilidad de implantes y bancos de hueso, conciliación de medicamentos (anticoagulantes y profilaxis antibiótica), evaluación del dolor y prevención de caídas.",
                            "Complementariamente, la NOM-016-SSA3-2012 fija los requisitos mínimos obligatorios de infraestructura y equipamiento de quirófanos, centrales de esterilización (CEyE con áreas roja, azul y verde unidireccionales), salas de recuperación y áreas de urgencias.",
                            "Participar en un proceso de certificación hospitalaria durante la residencia entrena al R4 para auditar procesos y liderar mejoras reales de calidad en cualquier institución donde labore.",
                            "Los estándares de competencias y privilegios clínicos (SQE) exigen además que cada hospital verifique periódicamente cédula profesional de especialidad, certificación vigente de consejo (CMOT) y privilegios específicos autorizados antes de permitir operar procedimientos de alta complejidad."
                        ]
                    },
                    {
                        "titulo": "Las 6 Metas Internacionales de Seguridad del Paciente (MISP) aplicadas a TyO",
                        "rotulos": ["MISP 1 a 6", "Cirugía segura MISP 4", "Prevención caídas MISP 6"],
                        "figura": fig_svg("r4-ges-regulacion-cofepris", "Aplicación práctica en ortopedia de las seis Metas Internacionales de Seguridad del Paciente."),
                        "puntos": [
                            "MISP 1 (Identificar correctamente a los pacientes): usar siempre al menos dos identificadores (nombre completo y fecha de nacimiento, nunca el número de cama) antes de administrar fármacos, transfundir, tomar radiografías o pasar a quirófano.",
                            "MISP 2 (Mejorar la comunicación efectiva): aplicar el proceso 'escuchar-escribir-leer-confirmar' (read-back) en órdenes verbales de urgencia o resultados críticos de laboratorio (como potasio crítico o hemoglobina <7 g/dL) y usar entregas de guardia estructuradas (SBAR).",
                            "MISP 3 (Mejorar la seguridad de los medicamentos de alto riesgo): doble verificación obligatoria de electrolitos concentrados, anticoagulantes (enoxaparina, heparina, DOACs), insulinas y opioides intravenosos utilizados en analgesia ortopédica.",
                            "MISP 4 (Garantizar cirugías en el lugar correcto, con el procedimiento correcto y al paciente correcto): marcaje despierto del sitio, verificación preoperatoria de imagen e implantes y pausa quirúrgica completa.",
                            "MISP 5 (Reducir el riesgo de infecciones asociadas a la atención de la salud): cumplimiento estricto de los 5 momentos de higiene de manos de la OMS, asepsia quirúrgica y vigilancia de ISQ. MISP 6 (Reducir el riesgo de daño por caídas): escala de riesgo al ingreso, barandales, timbre al alcance y acompañamiento al reiniciar marcha tras bloqueo regional o artroplastia.",
                            "En el entorno mexicano las Acciones Esenciales para la Seguridad del Paciente (AESP, publicadas por el CSG y la Secretaría de Salud) amplían estas seis metas agregando dos acciones adicionales: AESP 7 (registro y análisis de eventos centinela, eventos adversos y cuasifallas) y AESP 8 (medición periódica de la cultura de seguridad del paciente)."
                        ]
                    },
                    {
                        "titulo": "Residuos peligrosos biológico-infecciosos (RPBI) y responsabilidad ambiental hospitalaria",
                        "rotulos": ["NOM-087 RPBI", "Punzocortantes", "Patológicos"],
                        "figura": fig_png("asepsia-nb3-vestido-quirurgico", "Manejo seguro de residuos biológico-infecciosos y punzocortantes al cierre quirúrgico."),
                        "puntos": [
                            "La NOM-087-SEMARNAT-SSA1-2002 regula la clasificación, envasado, almacenamiento temporal y disposición final de los Residuos Peligrosos Biológico-Infecciosos (RPBI) en México.",
                            "En el quirófano de Traumatología y Ortopedia la segregación correcta protege directamente al personal de enfermería e intendencia frente a punciones accidentales con riesgo de VIH, VHB y VHC: todos los punzocortantes (hojas de bisturí, agujas, clavos de Kirschner, alambres de cerclaje y brocas contaminadas) van EXCLUSIVAMENTE en contenedores rígidos rojos de polipropileno llenados hasta máximo el 80 % de su capacidad.",
                            "Los residuos no anatómicos empapados en sangre (gasas y compresas saturadas que gotean) se depositan en bolsas rojas; los residuos patológicos sólidos (cabezas femorales resecadas no enviadas a banco/patología, segmentos amputados o tejidos) van en bolsas amarillas; y los empaques secos de implantes no contaminados con sangre van a basura municipal o reciclaje, evitando encarecer innecesariamente el tratamiento de RPBI.",
                            "Las cabezas femorales y piezas de resección oncológica o infecciosa requieren rotulado inmediato en sala con dos identificadores del paciente para envío a Anatomía Patológica o Microbiología conforme al protocolo hospitalario.",
                            "El cumplimiento cotidiano de la regulación sanitaria —desde el registro COFEPRIS del implante hasta la correcta disposición de un clavo de Kirschner— demuestra profesionalismo integral del cirujano ortopedista.",
                            "Finalmente, el manejo responsable de medicamentos controlados (como analgésicos opioides de la fracción I de la Ley General de Salud) exige recetario especial con código de barras autorizado por COFEPRIS, dosis justificada y control estricto de consumo perioperatorio."
                        ]
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Mapa normativo esencial para el ejercicio de la Traumatología y Ortopedia en México",
                    "columnas": ["Norma / Ley", "Ámbito regulado", "Aplicación directa en TyO"],
                    "filas": [
                        ["LGS Art. 262 / COFEPRIS", "Registro sanitario de dispositivos médicos", "Todo implante permanente (>30 días) es Clase III y exige registro vigente"],
                        ["NOM-240-SSA1-2012", "Tecnovigilancia", "Obligación de reportar fallas de implantes y conservar pieza explantada"],
                        ["NOM-241-SSA1-2021", "Buenas prácticas de fabricación", "Calidad, esterilidad, trazabilidad y almacenamiento de implantes"],
                        ["NOM-004-SSA3-2012", "Expediente clínico", "Notas completas, consentimiento, resguardo 5 años y confidencialidad"],
                        ["NOM-016-SSA3-2012", "Infraestructura hospitalaria", "Estándares obligatorios de quirófano, CEyE y áreas de recuperación"],
                        ["NOM-087-SEMARNAT-SSA1", "Manejo de RPBI", "Punzocortantes (K-wires/bisturís) en contenedor rígido rojo <=80 %"]
                    ]
                },
                "banderas_rojas": [
                    "Implantar una prótesis, placa, tornillo o sustituto óseo sin registro sanitario vigente de COFEPRIS o etiquetado como muestra educativa.",
                    "Desechar a la basura un implante que falló prematuramente sin fotografiarlo, descontaminarlo, resguardarlo ni reportarlo a la Unidad de Tecnovigilancia (NOM-240).",
                    "Reutilizar implantes retirados de otro paciente o reesterilizar insumos desechables de un solo uso sin validación sanitaria.",
                    "Dejar clavos de Kirschner, alambres o agujas sueltas en compresas o bolsas de tela poniendo en riesgo de punción al personal de enfermería y limpieza."
                ],
                "perlas": [
                    "Regla mnemotécnica COFEPRIS: cualquier dispositivo que permanezca en el cuerpo humano más de 30 días es Clase III y requiere registro sanitario vigente.",
                    "Ante una falla mecánica inesperada de un implante o defecto de empaque estéril, guarda empaque/lote y pieza explantada y notifica a Tecnovigilancia (NOM-240).",
                    "Recuerda las MISP de mayor peso diario en ortopedia: MISP 1 (dos identificadores), MISP 4 (cirugía segura/lateralidad), MISP 5 (higiene de manos) y MISP 6 (prevención de caídas)."
                ]
            },
            "guion": {
                "entrada": "Cerramos el sexto bloque con un tema clave para tu ejercicio independiente en México: la regulación sanitaria. Veremos cómo clasifica COFEPRIS los implantes ortopédicos, cómo funciona la tecnovigilancia bajo la NOM-240, qué exige la certificación hospitalaria del Consejo de Salubridad General y cómo cerrar cada turno cumpliendo las normas de seguridad y RPBI.",
                "puentes": [
                    "Empecemos por la base legal de cada tornillo y cada prótesis que colocamos: la clasificación de dispositivos médicos de la Ley General de Salud y por qué todo implante permanente es Clase III.",
                    "Ahora revisemos qué hacer cuando un implante falla prematuramente o llega con empaque defectuoso: la tecnovigilancia obligatoria de la NOM-240 y la conservación de la pieza.",
                    "Hablemos con claridad de un riesgo real en muchos quirófanos: la prohibición del reúso de implantes y dispositivos de un solo uso, y las buenas prácticas de la NOM-241.",
                    "Pasemos al nivel institucional: cómo audita el Consejo de Salubridad General a los hospitales certificados en México y qué verifica específicamente en un servicio de ortopedia.",
                    "Repasemos la aplicación cotidiana en ortopedia de las seis Metas Internacionales de Seguridad del Paciente, desde la identificación correcta hasta la prevención de caídas tras bloqueos regionales.",
                    "Y terminemos con la segregación correcta de residuos biológico-infecciosos y punzocortantes bajo la NOM-087 para proteger a todo el equipo de quirófano."
                ],
                "cierre": "La regulación sanitaria no es un obstáculo burocrático: es la red de protección que garantiza que los implantes sean seguros, que las fallas se investiguen a tiempo y que tanto el paciente como el equipo de salud salgan ilesos del quirófano."
            },
            "tarjetas": [
                card("Según el Art. 262 de la LGS en México, ¿a qué clase pertenecen todos los implantes ortopédicos que permanecen >30 días en el organismo?", "Clase III (máximo nivel de control sanitario), exigiendo registro sanitario vigente de COFEPRIS."),
                card("¿Qué diferencia a un dispositivo médico Clase II de uno Clase III en la normativa mexicana?", "Los Clase II permanecen <30 días en el organismo o tienen riesgo moderado; los Clase III permanecen >30 días o son innovaciones de alto riesgo."),
                card("¿Qué norma oficial mexicana regula la tecnovigilancia de dispositivos médicos?", "La NOM-240-SSA1-2012 (Instalación y operación de la tecnovigilancia)."),
                card("¿Qué debe hacerse con un implante ortopédico que se fractura prematuramente de forma inexplicable y se retira en revisión?", "Descontaminarlo y resguardarlo sin destruirlo junto con los datos de lote/marca, documentarlo en el expediente y notificar el incidente adverso a Tecnovigilancia (NOM-240)."),
                card("¿Qué norma mexicana regula las buenas prácticas de fabricación de dispositivos médicos?", "La NOM-241-SSA1-2021."),
                card("¿Por qué está prohibido reesterilizar insumos desechables de un solo uso (como puntas de shaver o brocas descartables) sin validación?", "Por pérdida de filo/necrosis térmica, desprendimiento de partículas metálicas e imposibilidad de limpiar lúmenes internos con riesgo de infección cruzada."),
                card("¿Qué información debe incluir la tarjeta de implante entregada al paciente tras una artroplastia?", "Fabricante, modelo, número de lote y serie (UDI), sitio anatómico, fecha de cirugía, nombre del cirujano y hospital."),
                card("¿Qué organismo coordina la certificación voluntaria de calidad y seguridad hospitalaria en México?", "El Consejo de Salubridad General (CSG) mediante sus estándares / Modelo Único de Evaluación de la Calidad."),
                card("¿Cuál es la Meta Internacional de Seguridad del Paciente (MISP 1) y qué práctica prohíbe?", "Identificar correctamente al paciente usando al menos dos identificadores (nombre completo y fecha de nacimiento); prohíbe identificar por número de cama."),
                card("¿En qué consiste la MISP 4 aplicada a Traumatología y Ortopedia?", "Garantizar cirugía en el sitio correcto, procedimiento correcto y paciente correcto mediante verificación preoperatoria, marcaje despierto y pausa quirúrgica."),
                card("¿Cómo deben desecharse los clavos de Kirschner, alambres y hojas de bisturí según la NOM-087 de RPBI?", "En contenedores rígidos rojos de polipropileno para punzocortantes, llenados máximo al 80 % de su capacidad."),
                card("¿En qué bolsa o recipiente deben depositarse las piezas anatómicas patológicas (como una cabeza femoral resecada no enviada a banco) según la NOM-087?", "En bolsa amarilla destinada a residuos patológicos sólidos (o recipiente amarillo si son líquidos patológicos).")
            ],
            "preguntas": [
                preg("Un proveedor local ofrece al servicio unas placas bloqueadas de titanio 'importadas directamente' a mitad de precio, pero al revisar la caja observas que carecen de clave de registro sanitario de COFEPRIS y el etiquetado está solo en otro idioma. ¿Cuál es la conducta obligatoria?",
                     ["Implantarlas si se ven de buen acabado metálico", "Rechazar categóricamente su uso porque todo implante permanente es dispositivo médico Clase III y requiere registro sanitario vigente de COFEPRIS y etiquetado conforme a normativa", "Usarlas únicamente en fracturas cerradas simples", "Esterilizarlas dos veces para compensar la falta de registro"], 1,
                     "Colocar implantes Clase III sin registro sanitario vigente de COFEPRIS viola la Ley General de Salud y expone a fallas metalúrgicas y graves responsabilidades legales."),
                preg("A los 4 meses de una osteosíntesis de tibia con técnica impecable y sin carga excesiva, una placa nueva de cierto lote se fractura bruscamente de forma atípica; un colega reporta otro caso idéntico del mismo lote esa misma semana. ¿Qué acción regulatoria debes ejecutar bajo la NOM-240-SSA1?",
                     ["Tirar la placa retirada al contenedor común y cambiar de marca sin decir nada", "Conservar la pieza explantada descontaminada con número de lote/marca y notificar de inmediato el incidente adverso grave a la Unidad de Tecnovigilancia del hospital y a COFEPRIS", "Devolver la placa al representante comercial sin dejar constancia en el expediente", "Esperar a juntar 20 casos antes de avisar"], 1,
                     "La tecnovigilancia oportuna permite detectar lotes defectuosos de fabricación y emitir alertas sanitarias que protegen a cientos de pacientes."),
                preg("¿A qué clase de riesgo sanitario pertenecen las prótesis totales de cadera, los clavos intramedulares femorales y el cemento óseo acrílico según el Artículo 262 de la Ley General de Salud?",
                     ["Clase I", "Clase II", "Clase III (permanecen más de 30 días dentro del organismo)", "No son dispositivos médicos"], 2,
                     "Todo dispositivo implantable que permanece más de 30 días en el cuerpo se clasifica como Clase III."),
                preg("Para reducir costos, un administrativo sugiere reesterilizar en autoclave y reutilizar hasta cinco veces las puntas desechables de rasurador artroscópico (shaver) etiquetadas de un solo uso. ¿Por qué debes oponerte con fundamento técnico y sanitario?",
                     ["Porque las puntas pierden el color del plástico", "Porque su diseño con lúmenes estrechos impide garantizar limpieza biológica, pierden filo liberando detritos metálicos intraarticulares y el reúso no validado viola la seguridad del paciente y la normativa", "Solo falta enjuagarlas con jabón quirúrgico", "No hay riesgo si se usan en pacientes jóvenes"], 1,
                     "El reúso ilegal de dispositivos de un solo uso expone a sinovitis por metalosis, falla mecánica intraarticular y transmisión cruzada de infecciones."),
                preg("Durante una auditoría de certificación hospitalaria del Consejo de Salubridad General, un evaluador te pregunta cómo aplicas la MISP 6 (prevención de caídas) en un paciente recién operado de ATR con bloqueo del canal de los aductores. ¿Cuál es la respuesta completa?",
                     ["Dejarlo levantarse solo al baño en la noche para fomentar independencia", "Evaluar escala de riesgo de caída, mantener cama baja con frenos y barandales, timbre al alcance, verificar fuerza del cuádriceps antes de la bipedestación y asistir SIEMPRE las primeras marchas", "Sujetarlo permanentemente con correas a la cama", "La MISP 6 solo aplica en pediatría"], 1,
                     "Los bloqueos nerviosos regionales y la analgesia multimodal aumentan transitoriamente el riesgo de caídas hospitalarias con fractura periprotésica catastrófica."),
                preg("Al concluir una fijación percutánea de radio distal con tres clavos de Kirschner, ¿dónde deben desecharse los sobrantes cortados de los clavos conforme a la NOM-087-SEMARNAT-SSA1?",
                     ["En la bolsa negra de basura municipal", "En la bolsa roja de gasas contaminadas", "En el contenedor rígido rojo de polipropileno para punzocortantes (sin rebasar el 80 % de llenado)", "En la bolsa amarilla de residuos patológicos"], 2,
                     "Los alambres y clavos metálicos perforan bolsas plásticas y causan lesiones graves por punción; van exclusivamente en contenedor rígido rojo."),
                preg("¿Qué requisito de la MISP 2 (comunicación efectiva) debe cumplirse cuando el laboratorio llama al quirófano reportando una hemoglobina crítica de 6.1 g/dL o un potasio de 6.5 mEq/L?",
                     ["Anotarlo mentalmente y revisar después", "Escuchar, escribir en bitácora, leer en voz alta de vuelta (read-back) y confirmar con quien reportó antes de actuar", "Colgar y pedir que manden un mensaje de texto", "Ignorarlo hasta el cambio de turno"], 1,
                     "El ciclo escuchar-escribir-leer-confirmar elimina errores de transcripción en valores críticos y órdenes verbales urgentes."),
                preg("¿Qué establece la NOM-016-SSA3-2012 respecto a la Central de Equipos y Esterilización (CEyE) de un hospital con quirófano de ortopedia?",
                     ["Que puede mezclarse material sucio y estéril en la misma mesa", "Que debe mantener un flujo físico unidireccional estricto separado en área roja (contaminada/lavado), área azul (limpia/empaque) y área verde (estéril/almacenamiento)", "Que solo necesita un lavabo doméstico", "Que las prótesis no pasan por CEyE"], 1,
                     "La separación física unidireccional de áreas roja, azul y verde impide la recontaminación cruzada del instrumental quirúrgico estéril.")
            ],
            "caso": {
                "titulo": "Detección de implante irregular y reporte obligatorio de tecnovigilancia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante la preparación de una artroplastia total de rodilla en un hospital privado, al realizar la doble verificación del implante antes de abrir el empaque, notas que el componente tibial trae una etiqueta sobrepuesta sin número de registro sanitario de COFEPRIS y además el sello del blíster interno está parcialmente despegado. El representante insiste en que 'solo se despegó tantito en el transporte y trae un papel de importación en trámite'. ¿Qué decides?",
                        "opciones": [
                            {"t": "Rechazar tajantemente ese componente, no implantarlo bajo ninguna circunstancia, solicitar un componente sellado con registro sanitario COFEPRIS vigente y levantar reporte inmediato a la Unidad de Tecnovigilancia y dirección médica", "ok": True, "ir": "n2", "fb": "Correcto. Un empaque con sello roto se considera NO estéril y un implante Clase III sin registro sanitario vigente no puede implantarse jamás en México."},
                            {"t": "Meter el componente tibial en autoclave rápida y ponerlo para no retrasar la cirugía", "ok": False, "ir": "n1", "fb": "Triple falta grave: viola esterilidad validada, ignora la ausencia de registro sanitario COFEPRIS y compromete la seguridad del paciente."},
                            {"t": "Implantarlo y pedirle al representante que mande el registro por correo la semana entrante", "ok": False, "ir": "n1", "fb": "Inaceptable legal y sanitariamente: el empaque vulnerado conlleva riesgo directo de infección periprotésica y el dispositivo carece de autorización sanitaria."}
                        ]
                    },
                    "n2": {
                        "texto": "Un mes después operas una revisión por fractura atípica temprana (a los 3 meses sin traumatismo) de un clavo cefalomedular colocado en otro centro, y al retirarlo observas una grieta de fatiga en el orificio del tornillo cefálico de un lote comercial vigente. ¿Cuál es el manejo correcto de la pieza explantada conforme a la NOM-240-SSA1?",
                        "opciones": [
                            {"t": "Fotografiar el hallazgo, descontaminar y conservar cuidadosamente la pieza explantada identificada (con datos de marca, modelo y lote si constan en el expediente previo), documentar el evento y reportarlo a la Unidad de Tecnovigilancia / COFEPRIS", "ok": True, "ir": "fin", "fb": "Excelente cultura de tecnovigilancia. Preservar la pieza y notificar bajo la NOM-240 permite investigar fallas de manufactura y proteger a otros pacientes."},
                            {"t": "Entregar la pieza al paciente de recuerdo sin levantar ningún reporte técnico", "ok": False, "ir": "n2", "fb": "Se pierde evidencia crítica para investigar una posible falla de lote en el mercado."},
                            {"t": "Desechar el clavo fracturado directamente en la bolsa negra común", "ok": False, "ir": "n2", "fb": "Error doble: incumples la notificación de tecnovigilancia (NOM-240) y violas la segregación de RPBI punzocortante/contaminado."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Actuación sanitaria ejemplar. Detuviste a tiempo un implante irregular con sello vulnerado y cumpliste íntegramente el protocolo mexicano de tecnovigilancia NOM-240."
                    }
                }
            },
            "guias": [
                {"nombre": "DOF México — NOM-240-SSA1-2012 Instalación y operación de la tecnovigilancia", "anio": 2012, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5275834&fecha=30/10/2012"},
                {"nombre": "DOF México — NOM-241-SSA1-2021 Buenas prácticas de fabricación de dispositivos médicos", "anio": 2021, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5638793&fecha=20/12/2021"},
                {"nombre": "DOF México — NOM-087-SEMARNAT-SSA1-2002 Protección ambiental y manejo de RPBI", "anio": 2003, "url": "https://dof.gob.mx/nota_detalle.php?codigo=704675&fecha=17/02/2003"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_r4_block(6, build_lessons())
