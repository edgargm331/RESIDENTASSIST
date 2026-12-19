"""Generador de Medicina Interna R4 Bloque 3: Salud Digital, Telemedicina e Inteligencia Artificial Clínica.
Produce apps/study/galeria/mi-r4-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r4-b3-svg-telemedicina-hac",
        "Telemedicina, telemonitorización crónica y Hospitalización en Casa (HaC)",
        "Sincrónica/asincrónica · RPM (IC, EPOC, DM) · Elegibilidad HaC · NOM-004/024 · Consentimiento",
        [
            ("Modelos Operativos", "Sincrónica, asincrónica, interconsulta y mHealth", "Video en tiempo real para decisión clínica; store-and-forward para dermatología/retinopatía/ECG; tele-interconsulta para hospitales rurales sin subespecialista."),
            ("RPM Crónicos", "Insuficiencia cardiaca, EPOC y diabetes mellitus", "IC: peso diario (+1.5-2 kg/48 h), PA, síntomas o CardioMEMS. EPOC: SpO2, disnea y rescate. DM: CGM (TIR >70 %, TBR <4 %) con titulación estructurada."),
            ("Hospital en Casa", "Criterios clínicos, sociales y de seguridad HaC", "Estabilidad hemodinámica, diagnóstico definido, necesidad de nivel hospitalario IV/monitorización, domicilio seguro, red de apoyo y ruta de escalamiento <=30 min."),
            ("Marco Regulatorio", "Trazabilidad, consentimiento y prescripción segura", "En México: NOM-004-SSA3-2012, NOM-024-SSA3-2012 y LFPDPPP. Consentimiento digital expreso, verificación de identidad, firma electrónica y plan explícito de alarma."),
        ],
        nota="La telemedicina amplía acceso sin sustituir el examen físico cuando hay inestabilidad; ante banderas rojas se escala de inmediato a urgencias.",
    )
    write_clinical_svg(
        "mi-r4-b3-svg-ia-cdss",
        "IA clínica, sistemas de apoyo a la decisión (CDSS) y sesgos algorítmicos",
        "Predicción temprana de sepsis · AUROC vs AUPRC · Calibración · Drift · TRIPOD+AI/CONSORT-AI",
        [
            ("Tipos de CDSS", "Basados en reglas vs aprendizaje automático y LLM", "Reglas deterministas: transparentes pero rígidas. ML/DL: capturan patrones no lineales (sepsis, LRA, deterioro). LLM: apoyo narrativo con riesgo de alucinación."),
            ("Métricas Clave", "AUROC, AUPRC, calibración y curva de decisión", "Con baja prevalencia el AUROC luce optimista; exige AUPRC, sensibilidad/VPP en el umbral operativo, Brier/calibración y utilidad neta (DCA) en validación externa."),
            ("Sesgos y Drift", "Subgrupos, atajos espurios y deriva temporal", "Sesgo de representación, proxy (gasto sanitario por gravedad real) y atajos de adquisición. El data/concept drift degrada desempeño al cambiar flujos o epidemias."),
            ("Gobernanza IA", "Human-in-the-loop, SaMD y reportes clínicos", "Evalúa según TRIPOD+AI, DECIDE-AI y CONSORT-AI. Regulación SaMD (FDA/IMDRF/COFEPRIS): el clínico mantiene responsabilidad final y vigilancia poscomercialización."),
        ],
        nota="Un modelo con AUROC 0.90 en un hospital terciario puede fallar con VPP <10 % en otro centro si no se recalibra ni se valida prospectivamente.",
    )
    write_clinical_svg(
        "mi-r4-b3-svg-ece-lfpdppp",
        "Informática médica, ECE interoperable y cumplimiento de LFPDPPP",
        "HL7 FHIR R4 · SNOMED CT / CIE-11 / LOINC / RxNorm · Fatiga de alertas · Ciberseguridad · ARCO",
        [
            ("Interoperabilidad", "Sintáctica (HL7/FHIR) y semántica (ontologías)", "FHIR R4 intercambia recursos REST/JSON (Patient, Observation, MedicationRequest). Semántica: SNOMED CT (clínico), CIE-10/11 (diagnóstico), LOINC (lab) y RxNorm (fármacos)."),
            ("Fatiga de Alertas", "Diseño centrado en flujo y jerarquía de severidad", "Anulación >80 % señala baja especificidad. Escalonar en niveles (bloqueo duro solo críticas), suprimir duplicados, auditar overrides y medir carga cognitiva."),
            ("Ciberseguridad", "Zero-trust, cifrado, MFA y continuidad operativa", "Control de acceso basado en roles (RBAC), cifrado TLS/AES-256, autenticación multifactor, respaldos inmutables 3-2-1 y simulacros contra ransomware hospitalario."),
            ("LFPDPPP y NOM", "Datos sensibles de salud y derechos ARCO", "Datos de salud = sensibles (consentimiento expreso y escrito). Principios de licitud, finalidad, proporcionalidad y aviso de privacidad; derechos ARCO y notificación de brechas."),
        ],
        nota="La interoperabilidad sin gobernanza de alertas satura al internista; la digitalización sin cifrado y LFPDPPP expone información clínica irreversible.",
    )
    write_clinical_svg(
        "mi-r4-b3-svg-rwe-bigdata",
        "Ciencia de datos, evidencia del mundo real (RWE) y lectura crítica",
        "RWD -> RWE · Emulación de ensayo objetivo · Tiempo inmortal · Confusión residual · RECORD/STROBE",
        [
            ("ECA vs RWE", "Complementariedad entre validez interna y externa", "ECA: aleatorización minimiza confusión pero excluye multimorbilidad. RWE: refleja práctica real, subgrupos y eventos raros, pero expone a sesgos observacionales."),
            ("Target Trial", "Emulación explícita de un ensayo objetivo", "Alinea elegibilidad, asignación de estrategia, tiempo cero (T0), seguimiento y desenlace para evitar sesgo de tiempo inmortal y sesgo de usuarios prevalentes."),
            ("Control de Sesgos", "Propensity score, IPTW, DAG y controles negativos", "Construye DAG antes de ajustar (evita colisionadores). Usa PSM/IPTW, variables instrumentales, controles negativos y valor E para cuantificar confusión no medida."),
            ("Calidad del Dato", "Faltantes, enlaces deterministas y guías STROBE/RECORD", "Evalúa completitud, codificación errónea y mecanismo de datos faltantes (MCAR/MAR/MNAR). Audita reporte con RECORD/STROBE y reproducibilidad del código."),
        ],
        nota="Un millón de registros en big data no corrige el sesgo de selección ni el tiempo inmortal: un tamaño muestral enorme solo estrecha intervalos erróneos.",
    )
    write_clinical_svg(
        "mi-r4-b3-svg-comunicacion-digital",
        "Comunicación digital clínica y combate a la desinformación médica",
        "Infodemia OMS · Teach-back · Prebunking/debunking · Alfabetización digital · Ética en redes",
        [
            ("Diagnóstico Infodemia", "Ecosistemas algorítmicos y vulnerabilidad clínica", "La amplificación emocional, cámaras de eco y sesgos cognitivos (confirmación, efecto Dunning-Kruger) impulsan abandono terapéutico y terapias no probadas."),
            ("Prebunking/Debunking", "Inoculación psicológica y refutación estructurada", "Debunking: hecho verificado -> mito advertido -> explicación de la falacia -> cierre con hecho claro. Evitar tono burlón que activa reactancia psicológica."),
            ("Educación Digital", "Teach-back, lenguaje claro y prescripción de recursos", "Aplica teach-back, ayudas visuales con riesgo absoluto (no solo relativo) y receta fuentes confiables evaluadas con DISCERN/CRAAP y aval institucional."),
            ("Ética en Redes", "Privacidad, conflictos de interés y límites digitales", "Desidentificación total (incluso combinaciones de datos raros), separación personal/profesional, declaración de patrocinios y no prescribir sin historia clínica."),
        ],
        nota="Combatir la desinformación exige combinar rigor científico, empatía sin paternalismo y presencia ética verificada donde ya buscan información los pacientes.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b3-telemedicina-hospitalizacion-casa",
            "numero": 1,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Telemedicina y hospitalización en casa",
            "subtitulo": "Modelos operativos de consulta remota, monitorización domiciliaria de crónicos (IC, EPOC, DM), elegibilidad de hospitalización en casa y marco regulatorio en México",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Teleconsulta sincrónica y asincrónica, telemonitorización de IC/EPOC/DM, hospitalización en casa (HaC) y cumplimiento NOM-004/NOM-024/LFPDPPP",
            "preguntaInicial": "Un paciente de 74 años con insuficiencia cardiaca con fracción de eyección reducida (FEVI 30 %) egresa tras descompensación y hoy vive a 90 minutos del hospital; otra paciente de 68 años con pielonefritis no complicada hemodinámicamente estable solicita completar antibiótico IV en domicilio: ¿cómo decides entre teleconsulta, monitorización remota o hospitalización en casa cumpliendo seguridad y regulación?",
            "resumen": {
                "intro": "La transformación digital de la Medicina Interna no consiste en trasladar la consulta presencial a una videollamada improvisada, sino en rediseñar procesos asistenciales continuos centrados en el riesgo clínico del paciente. Como internista R4 liderarás programas híbridos que articulan telemedicina sincrónica y asincrónica, monitorización remota de enfermedades crónicas de alta carga y esquemas de hospitalización en casa con resultados comparables o superiores al internamiento convencional en pacientes bien seleccionados. Dominar sus modelos operativos, umbrales de escalamiento y marco regulatorio mexicano es indispensable para ejercer medicina moderna y legalmente segura.",
                "secciones": [
                    {
                        "titulo": "Modelos operativos de telemedicina e integración clínica híbrida",
                        "rotulos": [
                            "Modalidad sincrónica",
                            "Modalidad asincrónica",
                            "Tele-interconsulta",
                            "Triage y continuidad",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b3-svg-telemedicina-hac",
                            "Arquitectura operativa de telemedicina, monitorización remota de crónicos, Hospitalización en Casa y marco regulatorio.",
                        ),
                        "puntos": [
                            "La telemedicina sincrónica establece interacción audiovisual bidireccional en tiempo real para evaluar historia clínica, esfuerzo respiratorio visible, adherencia farmacológica, conciliación medicamentosa y ajuste en crónicos estables o posalta temprana. Exige verificación formal de identidad con dos identificadores, confirmación de la ubicación física del paciente ante emergencias y respaldo telefónico inmediato si se interrumpe el video.",
                            "La modalidad asincrónica (store-and-forward) captura datos, imágenes, trazos electrocardiográficos o perfiles glucémicos que el especialista revisa posteriormente bajo tiempos máximos de respuesta definidos. En Medicina Interna destaca en cribado de retinopatía diabética, úlceras de pie diabético, teledermatología de apoyo, lectura diferida de Holter y vigilancia domiciliaria de presión arterial, evitando citas presenciales de bajo valor.",
                            "La tele-interconsulta conecta a hospitales rurales o de primer nivel sin subespecialistas con internistas de referencia, reduciendo traslados innecesarios y acelerando decisiones en nefrología, infectología o cardiología. Todo modelo institucional exige resumen estructurado, acceso interoperable a estudios previos, nota firmada electrónicamente e integración inmediata en el expediente receptor para garantizar trazabilidad compartida.",
                            "Ningún modelo digital sustituye la exploración física cuando el cuadro lo demanda: el triaje excluye de manejo exclusivamente remoto a pacientes con inestabilidad hemodinámica, disnea en reposo, dolor torácico agudo, déficit neurológico focal, alteración del alerta o necesidad de maniobras decisivas. Un programa maduro opera de forma híbrida con acceso expedito a valoración urgente ante alarmas.",
                        ],
                    },
                    {
                        "titulo": "Monitorización remota de enfermedades crónicas: insuficiencia cardiaca, EPOC y diabetes",
                        "rotulos": [
                            "Insuficiencia cardiaca",
                            "EPOC y riesgo agudo",
                            "Diabetes y CGM",
                            "Gestión de excepciones",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-telemedicina-hospital-casa",
                            "Flujo integrado de monitorización remota domiciliaria para IC, EPOC y diabetes junto con Hospitalización en Casa y escalamiento.",
                        ),
                        "puntos": [
                            "En insuficiencia cardiaca crónica, la telemonitorización no invasiva integra peso diario en ayunas, presión arterial, frecuencia cardiaca y síntomas para detectar congestión subclínica días antes de la descompensación; ganar más de 1.5 a 2 kg en 48 horas o 2.5 a 3 kg en una semana activa contacto proactivo y ajuste de diurético de asa. En pacientes seleccionados de muy alto riesgo, el monitoreo invasivo de presión pulmonar (CardioMEMS) reduce reingresos.",
                            "En EPOC, la vigilancia domiciliaria combina oximetría seriada, frecuencia respiratoria, uso de rescate y escalas de disnea y esputo para detectar exacerbaciones tempranas. Para evitar falsas alarmas debe individualizarse la saturación basal —en retenedores crónicos de CO2 la meta es 88 a 92 %— e integrar técnica inhalatoria, planes escritos de acción y telerehabilitación supervisada.",
                            "En diabetes mellitus, el monitoreo continuo de glucosa (CGM) sustituye la foto estática de la HbA1c por el perfil glucémico ambulatorio (AGP): en adultos sin fragilidad las metas son tiempo en rango (70–180 mg/dL) >70 %, debajo de rango <4 %, <54 mg/dL menor a 1 % y variabilidad <=36 %. En adultos mayores frágiles se prioriza evitar hipoglucemia reduciendo el tiempo bajo 70 mg/dL a <1 %.",
                            "Transmitir datos crudos sin intervención estructurada no reduce mortalidad ni hospitalizaciones; el beneficio surge de la gestión por excepciones respaldada por enfermería avanzada y protocolos médicos claros. Todo programa debe definir responsable, horario de revisión, algoritmo de titulación y retroalimentación oportuna para sostener adherencia y evitar abandono tecnológico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 71 años con insuficiencia cardiaca con FEVI reducida (32 %) en telemonitorización gana 2.3 kg en 48 horas, reporta disnea al vestirse y edemas maleolares nuevos, manteniendo PA 118/74 mmHg, FC 84 lpm y SpO2 94 %. ¿Cuál es el manejo operativo correcto?",
                            "respuesta": "Alarma amarilla por congestión aguda incipiente pero hemodinámicamente estable: contacto telefónico o videollamada el mismo día, descartar banderas rojas (dolor torácico, síncope, hipoxemia), investigar causa precipitante (exceso de sodio, falta de adherencia, AINE, infección), ajustar temporalmente dosis de diurético de asa con control de electrolitos/función renal en 48–72 horas y reevaluar respuesta clínica diaria.",
                        },
                    },
                    {
                        "titulo": "Hospitalización en casa: criterios de elegibilidad, operación y seguridad clínica",
                        "rotulos": [
                            "Definición y alcance",
                            "Criterios de elegibilidad",
                            "Cartera de patologías",
                            "Escalamiento de rescate",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-telemedicina-hospital-casa",
                            "Criterios clínicos, sociales y logísticos de elegibilidad y circuito de escalamiento rápido en Hospitalización en Casa.",
                        ),
                        "puntos": [
                            "La hospitalización en casa (HaC) provee intervenciones de intensidad comparable a una cama de Medicina Interna —antibióticos o diuréticos IV, oxígeno, laboratorios diarios, imagen portátil y visita híbrida— en la vivienda del paciente. Exige gobernanza hospitalaria formal, farmacia con cadena de frío, suministros dedicados y cobertura médica continua las veinticuatro horas.",
                            "La selección combina tres filtros: estabilidad clínica (trayectoria predecible sin UCI ni vasopresores), necesidad real de nivel hospitalario (no incluir casos ambulatorios) y viabilidad social/ambiental (vivienda segura con agua, luz, teléfono, radio operativo cercano y cuidador capacitado si existe dependencia). Se requiere consentimiento voluntario informado explicando beneficios y riesgos frente al internamiento físico.",
                            "Los síndromes mejor validados para ingreso directo o traslado temprano incluyen celulitis que requiere terapia IV, pielonefritis no complicada, neumonía moderada estable, exacerbación leve a moderada de EPOC o insuficiencia cardiaca descompensada con respuesta diurética predecible y cuadros selectos de deshidratación corregible.",
                            "La clave de seguridad es el escalamiento preacordado: monitoreo con sensores según riesgo, línea médica inmediata y ambulancia o cama directa sin volver a hacer fila en urgencias en menos de 30 minutos ante deterioro hemodinámico, hipoxemia, delirium o falla del cuidador. Con este estándar se logra menor delirium, menos infecciones nosocomiales y menor costo por episodio.",
                        ],
                    },
                    {
                        "titulo": "Evaluación semiológica adaptada y prescripción electrónica segura",
                        "rotulos": [
                            "Exploración guiada",
                            "Dispositivos domésticos",
                            "Receta electrónica",
                            "Brecha digital",
                        ],
                        "puntos": [
                            "La exploración física virtual exige creatividad clínica estructurada: observar patrón respiratorio, uso de músculos accesorios y capacidad para completar oraciones sin pausa; guiar al paciente o cuidador para mostrar coloración cutánea, lesiones, llenado capilar distal o edema con fóvea tibial; evaluar marcha y levantarse de la silla para estimar fragilidad; y realizar pruebas neurológicas focales observables como simetría facial, elevación de brazos y articulación del lenguaje.",
                            "Para garantizar datos confiables, el médico debe verificar la calibración y validación clínica de los dispositivos domésticos: tensiómetros de brazo con manguito adecuado (evitando modelos de muñeca sin validar), oxímetros con buena curva de pulso y conocimiento de sus limitaciones en pigmentación cutánea oscura o mala perfusión periférica, y básculas digitales colocadas en superficie plana. La documentación debe distinguir explícitamente entre signos observados directamente, medidos por dispositivo validado o autorreportados por el paciente.",
                            "La prescripción electrónica en telemedicina requiere los mismos filtros de seguridad que el entorno presencial: verificación de alergias e interacciones, ajuste por función renal estimada, dosis exactas sin abreviaturas peligrosas, nombre genérico, duración definida y firma electrónica avanzada o trazabilidad verificable. Los fármacos controlados o de alto riesgo (opioides, benzodiacepinas, anticoagulantes de inicio nuevo o quimioterápicos orales) deben sujetarse a regulaciones estrictas de prescripción, identidad reforzada y seguimiento estrecho de eventos adversos.",
                            "Un internista responsable evalúa siempre la alfabetización digital y la equidad de acceso antes de indicar un plan virtual: barreras como ausencia de banda ancha, déficit visual o auditivo, deterioro cognitivo leve o idioma distinto pueden excluir injustamente a adultos mayores vulnerables si no se ofrecen alternativas como llamadas de solo audio, acompañamiento por familiar, dispositivos prestados en comodato o atención presencial prioritaria en el centro de salud.",
                        ],
                    },
                    {
                        "titulo": "Marco regulatorio mexicano, consentimiento y responsabilidad médico-legal",
                        "rotulos": [
                            "NOM-004 y NOM-024",
                            "LFPDPPP y privacidad",
                            "Consentimiento digital",
                            "Licencia y jurisdicción",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b3-svg-telemedicina-hac",
                            "Integración de requisitos regulatorios mexicanos aplicables a telemedicina y Hospitalización en Casa.",
                        ),
                        "puntos": [
                            "En México, la práctica de la telemedicina carece todavía de una norma oficial única y exhaustiva exclusiva, por lo que se rige mediante la convergencia obligatoria de la Ley General de Salud, la NOM-004-SSA3-2012 (que exige integrar cada teleconsulta al expediente clínico con fecha, hora, signos vitales disponibles, análisis, plan y firma/cédula con conservación mínima de cinco años) y la NOM-024-SSA3-2012, que regula los sistemas de registro electrónico para salud, su interoperabilidad, seguridad y trazabilidad.",
                            "Toda plataforma utilizada para videoconsultas, mensajería clínica o envío de estudios debe cumplir la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) en el ámbito privado o la ley general homóloga en instituciones públicas. Dado que la información de salud constituye datos personales sensibles, su transmisión requiere canales cifrados de extremo a extremo, aviso de privacidad específico y prohibición expresa de compartir identificadores clínicos o fotografías diagnósticas mediante aplicaciones comerciales de mensajería sin salvaguardas institucionales.",
                            "El consentimiento informado para telemedicina debe ser previo, específico y documentado, explicando en lenguaje comprensible los alcances y limitaciones de la atención a distancia (especialmente la imposibilidad de exploración física presencial), riesgos de privacidad tecnológica, costos, plan de contingencia ante fallas técnicas y escenarios exactos que obligan a acudir de urgencia a un hospital. En hospitalización en casa se requiere consentimiento adicional por escrito detallando los procedimientos invasivos domiciliarios y el protocolo de traslado.",
                            "La responsabilidad médico-legal y el estándar de cuidado en telemedicina son idénticos a los de una consulta presencial: los errores por omisión diagnóstica al no reconocer banderas rojas o no escalar oportunamente generan responsabilidad civil, administrativa o penal equivalente. Además, cuando la atención involucra pacientes ubicados en otra entidad federativa o país deben verificarse las reglas de jurisdicción sanitaria, vigencia de cédula profesional y cobertura de póliza de responsabilidad civil para práctica remota transfronteriza.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una videoconsulta de seguimiento por hipertensión, una mujer de 62 años refiere opresión retroesternal irradiada a mandíbula desde hace 25 minutos con diaforesis. ¿Cuál es la conducta clínica y médico-legal obligatoria?",
                            "respuesta": "Suspender el seguimiento electivo de inmediato: instruir activación de ambulancia/911 hacia hospital con capacidad de intervención coronaria, prohibir que conduzca por sí misma, confirmar su ubicación exacta y acompañante, mantener conexión hasta la llegada de ayuda si es posible y documentar en el expediente la hora de alerta, signos referidos e indicaciones de urgencia conforme a la NOM-004.",
                        },
                    },
                    {
                        "titulo": "Indicadores de calidad, sostenibilidad financiera y diseño centrado en el paciente",
                        "rotulos": [
                            "Métricas de proceso",
                            "Desenlaces clínicos",
                            "Seguridad y equidad",
                            "Evaluación económica",
                        ],
                        "puntos": [
                            "Para evitar programas piloto que colapsan tras el entusiasmo inicial, la dirección médica debe medir un tablero equilibrado de indicadores de calidad: tiempo de respuesta ante alertas clínicas, tasa de consultas convertidas a atención presencial no programada, porcentaje de conciliación medicamentosa completada en teleconsulta, tasa de documentación conforme a NOM-004 y porcentaje de interrupciones técnicas resueltas adecuadamente durante la sesión.",
                            "Los desenlaces clínicos duros permiten demostrar valor real: en insuficiencia cardiaca y EPOC se monitorizan reingresos a 30 y 90 días, días vivos fuera del hospital y adherencia al tratamiento médico dirigido por guías; en hospitalización en casa se auditan mortalidad a 30 días, incidencia de delirium, caídas, infecciones asociadas a catéter venoso periférico, tasa de escalamiento a cama hospitalaria convencional y finalización oportuna del plan antibiótico o diurético.",
                            "La dimensión de experiencia y equidad integra encuestas estandarizadas de satisfacción tanto de pacientes como de cuidadores principales —vigilando sobrecarga del cuidador en HaC— y estratifica utilización por edad, nivel socioeconómico, ruralidad y lengua materna. Si un servicio digital reduce citas perdidas en jóvenes urbanos pero aumenta el rezago en adultos mayores rurales, el diseño operativo requiere corrección inmediata con navegación asistida.",
                            "Desde la gestión financiera en salud, la sostenibilidad exige modelos de reembolso y presupuesto que reconozcan el tiempo real de revisión asincrónica, la infraestructura logística de farmacia y sensores, y el ahorro neto obtenido al liberar camas de agudos para pacientes de mayor complejidad. Un caso de negocio sólido no solo recorta costos por episodio en HaC, sino que mejora capacidad hospitalaria instalada y reduce saturación de servicios de urgencias.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa operativa: teleconsulta, telemonitorización crónica y Hospitalización en Casa",
                    "columnas": ["Modalidad", "Paciente ideal", "Señal de escalamiento", "Sustento normativo"],
                    "filas": [
                        ["Teleconsulta sincrónica", "Crónico estable, revisión de estudios, posalta", "Dolor torácico, disnea aguda, focalidad neurológica", "NOM-004, NOM-024, consentimiento remoto"],
                        ["Store-and-forward", "Retinopatía, úlcera crónica, ECG, perfil PA", "Imagen sugestiva de necrosis, infección sistémica o arritmia crítica", "Tiempos SLA, cifrado LFPDPPP"],
                        ["RPM (IC, EPOC, DM)", "Alto riesgo de reingreso o ajuste terapéutico dinámico", "IC +1.5-2 kg/48 h; SpO2 <basal -4 %; glucosa <54 mg/dL", "Gestión por excepciones + aviso de privacidad"],
                        ["Hospitalización en casa", "Estable hemodinámicamente que requiere manejo nivel IV/cama", "Inestabilidad, hipoxemia progresiva, delirium o falla de cuidador", "Consentimiento HaC + rescate <=30 min"],
                    ],
                },
                "banderas_rojas": [
                    "Atender exclusivamente por telemedicina a un paciente con inestabilidad hemodinámica, disnea en reposo, dolor torácico agudo, síncope o déficit neurológico focal en lugar de activar urgencias.",
                    "Instalar dispositivos de telemonitorización domiciliaria sin un equipo responsable con horarios, umbrales de acción y respuesta terapéutica definida.",
                    "Ingresar a Hospitalización en Casa a pacientes sin red de apoyo confiable, con entorno doméstico inseguro o sin ruta de escalamiento hospitalario directo en menos de 30 minutos.",
                    "Compartir fotografías clínicas, recetas o laboratorios con identificadores de pacientes mediante aplicaciones de mensajería personal sin cifrado ni cumplimiento de LFPDPPP.",
                ],
                "perlas": [
                    "La telemedicina efectiva es un modelo híbrido guiado por riesgo clínico, nunca la simple sustitución mecánica de todas las consultas físicas.",
                    "En insuficiencia cardiaca monitoreada en casa, una ganancia ponderal de 1.5–2 kg en 48 horas precede días antes a la descompensación franca.",
                    "El beneficio del monitoreo continuo de glucosa (CGM) se traduce en metas claras: TIR >70 %, TBR <4 % y variabilidad <=36 % en adultos sin fragilidad.",
                    "La Hospitalización en Casa exige intensidad terapéutica hospitalaria real con menor incidencia de delirium e infecciones nosocomiales en candidatos bien elegidos.",
                    "El estándar médico-legal de diligencia y registro en telemedicina en México es exactamente igual al presencial (NOM-004, NOM-024 y LFPDPPP).",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al Bloque 3 de Medicina Interna R4. En este primer tema aprenderás a diseñar y operar modelos seguros de telemedicina, monitorización domiciliaria de crónicos y hospitalización en casa bajo el marco regulatorio mexicano vigente.",
                "puentes": [
                    "Comencemos diferenciando los modelos sincrónicos, asincrónicos y de tele-interconsulta para construir flujos híbridos seguros.",
                    "Ahora revisaremos cómo vigilar de forma proactiva insuficiencia cardiaca, EPOC y diabetes evitando alertas vacías.",
                    "A continuación veremos los criterios clínicos, sociales y de escalamiento que hacen segura a la hospitalización en casa.",
                    "Examinemos cómo adaptar la semiología, validar dispositivos domésticos y emitir prescripciones electrónicas seguras.",
                    "Revisemos las obligaciones legales exactas en México bajo la NOM-004, la NOM-024 y la LFPDPPP.",
                    "Finalmente integraremos los indicadores de calidad, equidad y sostenibilidad que mantienen vivo un programa digital.",
                ],
                "cierre": "Cuando seleccionas al paciente correcto, defines protocolos claros de escalamiento y cumples el marco regulatorio, la salud digital multiplica el alcance y la seguridad de la Medicina Interna.",
            },
            "tarjetas": [
                card("¿Qué tres requisitos operativos mínimos deben verificarse al inicio de una teleconsulta sincrónica?", "Identidad con dos identificadores, ubicación física exacta del paciente (para activar emergencias) y medio alterno de contacto si falla el video."),
                card("En insuficiencia cardiaca bajo telemonitorización domiciliaria, ¿qué ganancia ponderal activa una alerta de congestión incipiente?", "Un incremento mayor de 1.5 a 2.0 kg en 48 horas o de 2.5 a 3.0 kg en una semana."),
                card("¿Qué metas de monitoreo continuo de glucosa (CGM) aplican en un adulto con diabetes sin fragilidad?", "Tiempo en rango (70–180 mg/dL) >70 %, tiempo debajo de rango (<70 mg/dL) <4 %, tiempo <54 mg/dL <1 % y variabilidad <=36 %."),
                card("En telemonitorización de EPOC crónico, ¿por qué se debe individualizar el umbral de SpO2?", "Porque los retenedores crónicos de CO2 tienen líneas base más bajas (meta habitual 88–92 %) y un umbral genérico dispara falsas alarmas."),
                card("¿Qué diferencia a la gestión por excepciones del simple envío pasivo de datos en RPM?", "Solo intervienen protocolos clínicos estructurados ante valores fuera de rango predefinidos, con responsable, ventana de respuesta y ajuste terapéutico real."),
                card("¿Cuáles son los tres filtros obligatorios de elegibilidad para Hospitalización en Casa (HaC)?", "Estabilidad clínica con trayectoria predecible, indicación real de nivel hospitalario y viabilidad social/ambiental (domicilio seguro y cuidador competente)."),
                card("¿Qué patologías médicas de Medicina Interna cuentan con mayor evidencia para manejo en Hospitalización en Casa?", "Celulitis que requiere antibiótico IV, pielonefritis no complicada, NAC moderada estable, exacerbación leve-moderada de EPOC e IC descompensada estable."),
                card("¿Cuál es la ventaja clínica más consistente de la Hospitalización en Casa frente al internamiento convencional en adultos mayores?", "Menor incidencia de delirium intrahospitalario, menos infecciones nosocomiales y mayor movilidad/satisfacción manteniendo seguridad comparable."),
                card("¿Qué normas mexicanas convergen para regular la telemedicina en ausencia de una NOM exclusiva única?", "Ley General de Salud, NOM-004-SSA3-2012 (expediente clínico), NOM-024-SSA3-2012 (ECE/interoperabilidad) y LFPDPPP (privacidad de datos sensibles)."),
                card("¿Qué elemento clave debe incluirse en el consentimiento informado específico de telemedicina?", "Explicación de alcances y limitaciones (imposibilidad de exploración física presencial), riesgos de seguridad tecnológica y criterios exactos para acudir a urgencias."),
                card("¿Por qué está contraindicado compartir fotografías clínicas identificables por mensajería comercial personal?", "Porque los datos de salud son datos personales sensibles bajo LFPDPPP y dichas plataformas carecen de gobernanza institucional, cifrado auditado e integración al ECE."),
                card("¿Qué principio técnico y de equidad debe verificarse al usar oxímetros domésticos en teleconsulta?", "Curva de pulso confiable, estado de perfusión periférica y posibles sesgos de sobreestimación de SpO2 en pacientes con pigmentación cutánea oscura."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 73 años con insuficiencia cardiaca con FEVI reducida (28 %) en programa de telemonitorización presenta aumento de peso de 2.4 kg en 48 horas, disnea de medianos esfuerzos nuevos y edema bilateral, con PA 112/70 mmHg, FC 86 lpm y SpO2 94 %. ¿Cuál es la intervención operativa más adecuada?",
                    [
                        "Esperar 7 días hasta su cita presencial mensual para no saturar urgencias",
                        "Realizar contacto clínico el mismo día, descartar banderas rojas y precipitantes, ajustar diurético de asa según protocolo y controlar electrolitos/función renal en 48–72 h",
                        "Indicar suspender betabloqueador y antagonista mineralocorticoide por teléfono sin control",
                        "Enviar ambulancia automática con traslado inmediato a UCI sin evaluar estabilidad",
                    ],
                    1,
                    "Es una congestión aguda incipiente pero estable: la intervención oportuna guiada por excepciones resuelve la descompensación en domicilio y evita reingreso.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes cumple correctamente los tres filtros de elegibilidad (clínico, intensidad hospitalaria y social) para ingreso a Hospitalización en Casa desde urgencias?",
                    [
                        "Varón de 66 años con pielonefritis aguda sin choque, fiebre de 38.4 °C, intolerancia gástrica inicial que requiere antibiótico IV, vivienda segura a 15 minutos con hija cuidadora y teléfono",
                        "Mujer de 79 años con neumonía, SpO2 84 % con mascarilla reservorio, confusión aguda y que vive sola en zona rural sin energía estable",
                        "Varón de 45 años con faringoamigdalitis leve tolerando vía oral y completamente estable",
                        "Mujer de 70 años con choque séptico que requiere norepinefrina en infusión continua y vigilancia en UCI",
                    ],
                    0,
                    "Combina necesidad real de nivel IV/hospitalario, estabilidad hemodinámica predecible, domicilio seguro dentro del radio de rescate y cuidador capacitado.",
                ),
                preg(
                    "En un programa institucional de telemedicina para adultos mayores con diabetes en México, el equipo nota que las consultas digitales funcionan bien en jóvenes urbanos pero fracasan en mayores de 75 años con menor alfabetización digital. ¿Cuál es la respuesta de diseño más correcta?",
                    [
                        "Eliminar completamente la telemedicina para todos los pacientes de la clínica",
                        "Obligar a todos los adultos mayores a comprar tabletas de última generación como requisito de atención",
                        "Implementar un modelo híbrido equitativo con navegación asistida, soporte telefónico de solo audio, acompañamiento familiar y acceso presencial prioritario",
                        "Mantener exclusivamente el portal digital y considerar el abandono como falta de interés del paciente",
                    ],
                    2,
                    "La equidad digital exige detectar brechas de acceso/alfabetización y ofrecer vías alternativas para no profundizar desigualdades en salud.",
                ),
                preg(
                    "Según el marco jurídico mexicano aplicable a la telemedicina, ¿cuál afirmación sobre la NOM-004-SSA3-2012 y la LFPDPPP es CORRECTA?",
                    [
                        "Las videoconsultas no requieren registrarse en el expediente clínico si no se receta medicamento controlado",
                        "El estándar de diligencia médico-legal es idéntico al presencial; cada acto debe documentarse en expediente (conservación >=5 años) y protegerse como dato sensible con consentimiento expreso",
                        "Al ser una herramienta digital, la LFPDPPP solo aplica a hospitales extranjeros y no a consultorios privados en México",
                        "Si el paciente acepta videollamada por WhatsApp personal, desaparece toda obligación de confidencialidad médica",
                    ],
                    1,
                    "La telemedicina mantiene plena responsabilidad legal, integración obligatoria al expediente clínico bajo NOM-004 y protección reforzada de datos sensibles bajo LFPDPPP.",
                ),
                preg(
                    "Un adulto mayor frágil de 82 años con diabetes tipo 2 de larga evolución, ERC estadio 3b y antecedente de caída por hipoglucemia usa monitoreo continuo de glucosa (CGM). ¿Cuál es la meta recomendada de tiempo debajo de rango (<70 mg/dL)?",
                    [
                        "Menor a 10 % para priorizar estrictamente HbA1c <6.0 %",
                        "Menor a 1 % priorizando prevención de hipoglucemia sobre metas glucémicas estrictas",
                        "Entre 4 y 8 % como tolerancia fisiológica de envejecimiento",
                        "El CGM no puede utilizarse en mayores de 75 años",
                    ],
                    1,
                    "En adultos mayores frágiles o de alto riesgo las guías priorizan seguridad evitando hipoglucemias: meta <1 % debajo de 70 mg/dL y TIR >50 %.",
                ),
                preg(
                    "¿Cuál es la causa más frecuente de fracaso clínico de los programas de monitorización remota domiciliaria de enfermedades crónicas en ensayos pragmáticos?",
                    [
                        "Transmitir datos continuamente sin protocolos de acción, personal responsable ni ventana definida de intervención terapéutica",
                        "Utilizar básculas digitales calibradas en lugar de analógicas",
                        "Permitir que el paciente conozca su propia cifra de presión arterial",
                        "Incluir enfermería de práctica avanzada en el equipo de vigilancia",
                    ],
                    0,
                    "Los datos crudos sin circuito clínico cerrado (gestión por excepciones y ajuste activo de tratamiento) generan ruido sin reducir hospitalizaciones.",
                ),
                preg(
                    "¿Cuál es el principal criterio de seguridad arquitectónica al evaluar un programa de Hospitalización en Casa desde la dirección de Medicina Interna?",
                    [
                        "Que el paciente firme una renuncia total a demandar si presenta complicaciones graves",
                        "Que la ruta de escalamiento garantice contacto médico 24/7 y traslado/reingreso directo a cama hospitalaria en menos de 30 minutos sin pasar nuevamente por triaje de urgencias",
                        "Que no se realice ningún estudio de laboratorio durante todo el episodio domiciliario",
                        "Que las visitas médicas solo ocurran una vez por semana sin sensores ni enfermería",
                    ],
                    1,
                    "La equivalencia en seguridad hospitalaria depende de vigilancia clínica continua y capacidad inmediata de rescate directo a cama hospitalaria.",
                ),
                preg(
                    "En telemedicina asincrónica (store-and-forward) para cribado de pie diabético y retinopatía, ¿cuál elemento contractual/operativo es indispensable para evitar responsabilidad por retraso diagnóstico?",
                    [
                        "Dejar la revisión de imágenes 'cuando el especialista tenga tiempo libre' sin límite establecido",
                        "Omitir el consentimiento informado porque el paciente no está presente en vivo",
                        "Establecer acuerdos de nivel de servicio (SLA) con tiempos máximos de revisión, mecanismo explícito de alerta crítica y trazabilidad de recepción/lectura",
                        "Eliminar las imágenes del servidor inmediatamente después de mirarlas en el celular",
                    ],
                    2,
                    "El almacenamiento y reenvío exige SLA definidos, alertas activas para hallazgos críticos y archivo seguro integrado al expediente clínico.",
                ),
            ],
            "caso": {
                "titulo": "Transición digital segura: de urgencias a Hospitalización en Casa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 68 años con diabetes controlada e hipertensión acude a urgencias por pielonefritis aguda izquierda: fiebre de 38.6 °C, PA 126/78 mmHg, FC 94 lpm, SpO2 97 %, leucocitos 14,800, Cr basal 0.9 mg/dL, lactato 1.1 mmol/L, intolerancia oral inicial por náusea que cede tras primera dosis de ceftriaxona IV y ondansetrón. Vive a 18 minutos del hospital con su esposa capacitada y cuenta con teléfono, agua y luz. Propone completar manejo en Hospitalización en Casa (HaC). ¿Cuál es tu decisión inicial?",
                        "opciones": [
                            {"t": "Rechazar HaC de forma automática porque ninguna infección febril puede tratarse fuera de una cama física de hospital", "ok": False, "ir": "n1", "fb": "Demasiado restrictivo: la pielonefritis hemodinámicamente estable en paciente bien seleccionado es una de las indicaciones mejor validadas de HaC."},
                            {"t": "Aprobar elegibilidad preliminar tras verificar los 3 filtros (estabilidad clínica, indicación IV y red de apoyo/domicilio seguro) y recabar consentimiento informado específico para HaC", "ok": True, "ir": "n2", "fb": "Excelente criterio clínico y operativo: cumple estabilidad, requiere nivel IV/vigilancia inicial y dispone de soporte domiciliario seguro."},
                            {"t": "Enviar al paciente a su domicilio con una receta oral sin vigilancia porque el lactato es normal", "ok": False, "ir": "n1", "fb": "Prematuro: tuvo intolerancia oral y requiere vigilancia estrecha de respuesta a la primera fase de antibiótico parenteral."},
                        ],
                    },
                    "n2": {
                        "texto": "Al coordinar el ingreso a HaC, el personal pregunta si pueden enviar la foto de la receta y los resultados de laboratorio del paciente por un grupo personal de WhatsApp para agilizar la farmacia. ¿Qué instrucción das?",
                        "opciones": [
                            {"t": "Autorizarlo por única ocasión porque la atención en casa es urgente", "ok": False, "ir": "n2", "fb": "Incumple LFPDPPP y NOM-024: los datos de salud son datos sensibles que no deben circular por mensajería personal no auditada."},
                            {"t": "Prohibir el envío por mensajería personal y canalizar la orden electrónica y laboratorios exclusivamente mediante el ECE cifrado con acceso por roles y trazabilidad", "ok": True, "ir": "n3", "fb": "Cumplimiento estricto de ciberseguridad, NOM-024 y LFPDPPP protegiendo la confidencialidad del paciente."},
                            {"t": "Mandar solo las iniciales y la cama para evitar identificarlo aunque incluya foto del QR de laboratorio", "ok": False, "ir": "n2", "fb": "Sigue siendo un riesgo de reidentificación y fuga de datos sensibles fuera del ecosistema institucional cifrado."},
                        ],
                    },
                    "n3": {
                        "texto": "A las 36 horas de HaC, la enfermera reporta en la teleconsulta vespertina que el paciente presenta PA 88/54 mmHg, FC 118 lpm, escalofrío intenso y confusión fluctuante leve. ¿Cuál es la acción correcta?",
                        "opciones": [
                            {"t": "Activar de inmediato el protocolo de escalamiento de HaC: ambulancia prioritaria y traslado directo a cama hospitalaria/choque en <=30 min con aviso previo y nota de traslado en el ECE", "ok": True, "ir": "fin", "fb": "Ejecución impecable de seguridad en HaC: deterioro hemodinámico y delirium incipiente exigen escalamiento inmediato ante sospecha de sepsis/bacteriemia."},
                            {"t": "Indicar paracetamol oral y reevaluar en la videollamada del día siguiente", "ok": False, "ir": "n3", "fb": "Peligroso: retrasar atención ante hipotensión, taquicardia y confusión aguda incrementa drásticamente la mortalidad por sepsis."},
                            {"t": "Cambiar el antibiótico a vía oral y esperar respuesta en domicilio otras 24 horas", "ok": False, "ir": "n3", "fb": "Inapropiado ante criterios de choque séptico emergente que exigen reanimación hospitalaria y hemocultivos."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. Seleccionaste correctamente un candidato para Hospitalización en Casa, protegiste sus datos sensibles bajo LFPDPPP/NOM-024 y ejecutaste un escalamiento seguro ante signos tempranos de sepsis.",
                    },
                },
            },
            "guias": [
                {"nombre": "CMS — Acute Hospital Care at Home (AHCaH) Program Standards", "anio": 2024, "url": "https://qualitynet.cms.gov/acute-hospital-care-at-home"},
                {"nombre": "AHA — Scientific Statement on Telehealth and Remote Patient Monitoring in Heart Failure", "anio": 2024, "url": "https://www.ahajournals.org/journal/circ"},
                {"nombre": "ADA — Standards of Care in Diabetes: Diabetes Technology (CGM/AGP Targets)", "anio": 2025, "url": "https://diabetesjournals.org/care"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-024-SSA3-2012, Sistemas de Información de Registro Electrónico para la Salud", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5280847&fecha=30/11/2012"},
                {"nombre": "WHO — Consolidated Guideline on Digital Interventions for Health System Strengthening", "anio": 2019, "url": "https://www.who.int/publications/i/item/9789241550505"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b3-inteligencia-artificial-mi",
            "numero": 2,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Inteligencia artificial aplicada a la Medicina Interna",
            "subtitulo": "Sistemas de apoyo a la decisión clínica (CDSS), predicción temprana de sepsis y deterioro agudo, evaluación estadística, sesgos algorítmicos y gobernanza SaMD",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "CDSS basados en reglas vs ML/LLM, predicción temprana de sepsis/LRA, calibración/AUPRC, sesgos/drift y gobernanza TRIPOD+AI/CONSORT-AI",
            "preguntaInicial": "Tu hospital desea activar una alerta comercial de inteligencia artificial para 'predicción temprana de sepsis' que anuncia un AUROC de 0.91 en otro país, pero en piso la prevalencia de sepsis es del 4 % y la tasa de alertas por turno empieza a abrumar a enfermería: ¿cómo auditas su calibración, sesgos y utilidad clínica real antes de confiar en sus recomendaciones?",
            "resumen": {
                "intro": "La inteligencia artificial clínica dejó de ser una promesa abstracta para integrarse en monitores, expedientes electrónicos, interpretación de imagen y asistentes documentales. Sin embargo, adoptar modelos opacos sin evaluación crítica expone a errores sistemáticos, sobrecarga de alertas y profundización de inequidades sanitarias. En esta lección aprenderás a distinguir arquitecturas de sistemas de apoyo a la decisión clínica (CDSS), auditar predictores tempranos de sepsis y deterioro agudo con las métricas estadísticas correctas, identificar sesgos algorítmicos y deriva temporal, y aplicar marcos internacionales de validación y gobernanza clínica antes de incorporar cualquier algoritmo al pase de visita.",
                "secciones": [
                    {
                        "titulo": "Taxonomía de los sistemas de apoyo a la decisión clínica (CDSS) en hospitalización",
                        "rotulos": [
                            "CDSS basados en reglas",
                            "Aprendizaje automático",
                            "Modelos de lenguaje",
                            "Integración al flujo",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b3-svg-ia-cdss",
                            "Comparativa de arquitecturas CDSS, métricas de validación clínica, sesgos algorítmicos y gobernanza SaMD.",
                        ),
                        "puntos": [
                            "Los sistemas de apoyo a la decisión clínica basados en reglas (deterministas) codifican guías explícitas del tipo 'si-entonces', como ajustes de dosis según tasa de filtrado glomerular, alertas de interacción medicamentosa grave o recordatorios de profilaxis antitrombótica. Su gran fortaleza es la transparencia total y trazabilidad auditada; su debilidad radica en la rigidez frente a pacientes multimórbidos donde múltiples reglas colisionan y generan recomendaciones repetitivas de escaso valor contextual.",
                            "Los modelos de aprendizaje automático (machine learning) supervisado y aprendizaje profundo (deep learning) estiman probabilidades de riesgo a partir de relaciones complejas y no lineales en variables tabulares, series temporales de signos vitales, notas o imágenes. En Medicina Interna destacan modelos de estratificación de sepsis, lesión renal aguda, deterioro clínico en piso, tromboembolia y lectura asistida de electrocardiogramas o radiografías torácicas, aunque suelen comportarse como 'cajas negras' que requieren evaluación empírica rigurosa.",
                            "Los modelos de lenguaje de gran tamaño (LLM) introducen capacidades generativas útiles para resumir expedientes extensos, extraer estructuras clínicas de texto libre y apoyar redacción preliminar de notas (escribas ambientales). No obstante, presentan riesgos específicos de 'alucinación' (afirmaciones verosímiles pero falsas), sensibilidad extrema al enunciado (prompt), falta de determinismo y exposición potencial de datos protegidos si se utilizan servidores externos sin contrato de confidencialidad ni certificación sanitaria.",
                            "Independientemente de su sofisticación algorítmica, un CDSS solo mejora desenlaces cuando cumple los cinco correctos clásicos de la informática clínica: la información correcta, para la persona correcta, en el formato de intervención adecuado, por el canal apropiado y en el momento preciso del flujo de trabajo. Un modelo brillante incrustado en una pestaña oculta o activado cuando el médico ya tomó la decisión carece de impacto real sobre la mortalidad hospitalaria.",
                        ],
                    },
                    {
                        "titulo": "Predicción temprana de sepsis, deterioro agudo y desempeño real en piso",
                        "rotulos": [
                            "Fisiología del predictor",
                            "Ventana de antelación",
                            "Evaluación externa real",
                            "Impacto frente a ruido",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-ia-cdss-sesgos",
                            "Arquitectura de predicción temprana de sepsis/deterioro con CDSS, fuentes de sesgo algorítmico y supervisión humana.",
                        ),
                        "puntos": [
                            "Las herramientas de predicción temprana de sepsis y deterioro en salas generales combinan tendencias sutiles de frecuencia cardiaca, presión arterial, frecuencia respiratoria, temperatura, saturación, leucocitos, lactato y frecuencia de órdenes médicas. A diferencia de escalas lineales clásicas como NEWS2 o qSOFA, los modelos secuenciales buscan capturar pendientes de empeoramiento antes de que ocurra la hipotensión franca o la disfunción orgánica manifiesta.",
                            "El valor clínico de una alerta temprana depende del equilibrio entre la ventana de antelación (lead time) y la accionabilidad: una alerta que suena cuando el médico ya ordenó antibióticos y lactato solo genera redundancia, mientras que una predicción con seis horas de adelanto pero sin pistas fisiológicas claras ni protocolo asociado desorienta al equipo. Estudios multicéntricos independientes demostraron que algunos modelos comerciales de sepsis perdieron drásticamente sensibilidad y dispararon cargas excesivas de falsas alarmas al salir del entorno donde fueron entrenados.",
                            "Los modelos predictivos de lesión renal aguda (LRA) en hospitalización ejemplifican el salto necesario entre 'predecir' y 'mejorar': la detección algorítmica de pequeños ascensos de creatinina puede alertar oportunamente, pero varios ensayos aleatorizados demostraron que mostrar simplemente una alerta electrónica sin un paquete obligatorio de acción (suspensión de nefrotóxicos, ajuste hemodinámico y reevaluación de volumen) no reduce por sí sola la necesidad de diálisis ni la mortalidad.",
                            "Por ello, la adopción responsable en Medicina Interna exige ensayos pragmáticos de impacto o implementaciones piloto en modo 'sombra' (silent mode) donde el modelo corre sin interrumpir al equipo durante meses para medir su precisión local, su tasa de falsos positivos por cada cien camas-día y la viabilidad operativa de responder a las alertas antes de activar interrupciones clínicas reales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tu servicio prueba en modo sombra un detector de sepsis con sensibilidad de 80 % y especificidad de 85 % en un piso donde la prevalencia real de sepsis es del 3 %. ¿Cuál es su valor predictivo positivo (VPP) aproximado y qué implica operativamente?",
                            "respuesta": "De cada 1,000 ingresos, 30 tienen sepsis (24 verdaderos positivos) y 970 no (146 falsos positivos). VPP = 24 / (24 + 146) ≈ 14.1 %. Aproximadamente 6 de cada 7 alertas serán falsas alarmas, obligando a recalibrar el umbral o usar un triage secundario para evitar fatiga clínica.",
                        },
                    },
                    {
                        "titulo": "Métricas estadísticas críticas: más allá del AUROC en baja prevalencia",
                        "rotulos": [
                            "AUROC vs AUPRC",
                            "Calibración y Brier",
                            "Utilidad neta (DCA)",
                            "Validación externa",
                        ],
                        "puntos": [
                            "El área bajo la curva ROC (AUROC) evalúa la discriminación global —probabilidad de asignar mayor puntaje a un enfermo que a un sano— pero es insensible al desbalance de clases en eventos poco frecuentes como sepsis o paro intrahospitalario. Un modelo puede exhibir AUROC de 0.90 manteniendo una tasa inaceptable de falsas alarmas; por ello es indispensable exigir el área bajo la curva precisión-exhaustividad (AUPRC), el valor predictivo positivo (VPP) y el número necesario de alertas para detectar un caso verdadero (number needed to alert).",
                            "La calibración mide si la probabilidad predicha coincide con la frecuencia real observada: si un algoritmo anuncia 30 % de riesgo de mortalidad, aproximadamente 30 de cada 100 pacientes con ese puntaje deben fallecer. Se evalúa mediante gráficos de calibración (pendiente e intercepto) y el puntaje de Brier; un modelo bien discriminador pero mal calibrado induce sobretratamiento peligroso o falsa tranquilidad al cruzar umbrales terapéuticos.",
                            "El análisis de curva de decisión (Decision Curve Analysis, DCA) supera las métricas puramente matemáticas al cuantificar el 'beneficio neto' clínico en función de la probabilidad umbral que el internista está dispuesto a aceptar para intervenir. Compara explícitamente usar el algoritmo frente a tratar a todos o tratar a nadie, permitiendo demostrar si el modelo realmente aporta ventaja práctica dentro del rango de decisión relevante en sala.",
                            "La validación interna (como validación cruzada o split aleatorio del mismo hospital) suele sobreestimar el desempeño real por similitud en población, equipos y codificación. Antes de confiar en un predictor se debe exigir validación externa temporal y geográfica en cohortes independientes con distinta prevalencia, infraestructura y patrones de documentación clínica.",
                        ],
                    },
                    {
                        "titulo": "Sesgos algorítmicos, aprendizaje de atajos y deriva temporal (drift)",
                        "rotulos": [
                            "Sesgo de representación",
                            "Variables proxy injustas",
                            "Atajos espurios",
                            "Data y concept drift",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-ia-cdss-sesgos",
                            "Fuentes de sesgo algorítmico (representación, proxy, atajos) y degradación por drift en entornos clínicos reales.",
                        ),
                        "puntos": [
                            "El sesgo de representación y muestreo aparece cuando las cohortes de entrenamiento subrepresentan mujeres, minorías étnicas, adultos mayores frágiles o poblaciones latinoamericanas atendidas en sistemas públicos. Un modelo entrenado primordialmente con datos de centros terciarios privados norteamericanos puede mostrar menor sensibilidad o peor calibración al aplicarse en un hospital general mexicano con diferente carga de comorbilidades y acceso a estudios.",
                            "El sesgo de etiqueta o variable proxy ocurre cuando se entrena al algoritmo usando un sustituto administrativo en lugar del desenlace biológico real. El ejemplo paradigmático documentado en Science mostró un algoritmo de asignación de recursos que usaba el gasto sanitario previo como proxy de necesidad médica: como poblaciones minoritarias enfrentaban barreras históricas de acceso y menor gasto, el modelo les asignó sistemáticamente puntajes de riesgo más bajos pese a presentar mayor gravedad objetiva.",
                            "El aprendizaje de atajos (shortcut learning) se presenta cuando redes profundas detectan correlaciones accidentales en lugar de fisiopatología: por ejemplo, clasificar 'neumonía grave' porque la radiografía fue tomada con equipo portátil en urgencias o con marcadores laterales propios de UCI, o predecir sepsis únicamente porque el médico ya ordenó un lactato. Este fenómeno provoca desplomes catastróficos de precisión al cambiar de equipo o protocolo institucional.",
                            "Todo modelo desplegado sufre deriva (drift) con el tiempo: el data drift refleja cambios en distribución de pacientes o instrumentos (por ejemplo, una nueva ola epidémica o actualización del analizador de troponina) y el concept drift ocurre cuando cambia la relación real entre predictores y desenlace (por ejemplo, aparición de nuevas terapias que modifican la mortalidad). La vigilancia continua auditada trimestralmente y la recalibración periódica son obligatorias tras el despliegue.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un algoritmo de IA para detectar neumonía grave obtiene AUROC de 0.94 en validación interna usando radiografías de tórax, pero al aplicarlo en otra sede hospitalaria cae a 0.62. ¿Cuál es la explicación técnica más probable y cómo lo investigarías?",
                            "respuesta": "Probable aprendizaje de atajos (shortcut learning) o data drift por diferencias en equipos de adquisición, proyecciones portátiles frente a PA o marcadores metálicos del sitio original. Se investiga con mapas de saliencia (saliency maps/Grad-CAM), auditoría estratificada por tipo de equipo/sede y nueva validación externa.",
                        },
                    },
                    {
                        "titulo": "Explicabilidad, sesgo de automatización y supervisión humana",
                        "rotulos": [
                            "Human-in-the-loop",
                            "Sesgo de automatización",
                            "Explicabilidad prudente",
                            "Responsabilidad clínica",
                        ],
                        "puntos": [
                            "El principio de 'humano en el circuito' (human-in-the-loop) establece que los sistemas de IA en Medicina Interna deben asistir y amplificar el juicio del médico, nunca sustituirlo de manera autónoma en decisiones de alto riesgo como retiro de soporte vital, inicio de vasopresores o selección de esquemas oncológicos. El internista conserva la obligación de contrastar cualquier recomendación algorítmica con la clínica del paciente, su contexto biológico y sus valores personales.",
                            "Paradójicamente, incluso herramientas de apoyo precisas introducen el sesgo de automatización: la tendencia cognitiva humana a aceptar acríticamente una sugerencia generada por computadora pese a existir signos clínicos contradictorios, especialmente bajo fatiga en guardias nocturnas. En el extremo opuesto, la 'aversión algorítmica' lleva a ignorar por completo alertas útiles tras experimentar unas cuantas falsas alarmas consecutivas.",
                            "Los métodos de explicabilidad post-hoc (como valores SHAP, LIME o mapas de calor en imagen) pueden orientar qué variables empujaron una puntuación, pero tienen limitaciones matemáticas conocidas y no prueban causalidad biológica. La verdadera confianza clínica proviene menos de explicaciones visuales llamativas y más de la validación prospectiva rigurosa, la calibración auditada por subgrupos y el conocimiento transparente de cuándo NO debe utilizarse el modelo.",
                            "Cuando un modelo de lenguaje generativo participa en el resumen de historias clínicas o generación de diferenciales, debe tratarse como un borrador sujeto a verificación línea por línea contra el expediente fuente: los LLM pueden inventar dosis, omitir alergias críticas o fabricar citas bibliográficas inexistentes. Jamás debe pegarse en una nota oficial texto generado automáticamente sin revisión y validación directa del médico firmante.",
                        ],
                    },
                    {
                        "titulo": "Estándares de reporte, regulación SaMD y gobernanza institucional de IA",
                        "rotulos": [
                            "TRIPOD+AI y DECIDE-AI",
                            "CONSORT-AI",
                            "Regulación SaMD",
                            "Comité de IA hospitalaria",
                        ],
                        "puntos": [
                            "Para leer críticamente un estudio de IA en salud existen guías internacionales específicas según la fase de desarrollo: TRIPOD+AI estandariza el reporte de desarrollo y validación de modelos predictivos con aprendizaje automático; DECIDE-AI guía la evaluación clínica temprana de sistemas en flujo real a pequeña escala; y CONSORT-AI exige transparencia completa en ensayos clínicos aleatorizados que prueban intervenciones asistidas por algoritmos (versión, manejo de datos faltantes e interacción humano-IA).",
                            "Las agencias regulatorias clasifican la mayoría de los algoritmos diagnósticos o terapéuticos como Software como Dispositivo Médico (SaMD). El marco IMDRF, la FDA y autoridades sanitarias como COFEPRIS evalúan riesgo clínico, evidencia analítica y clínica y planes de control de cambios predeterminados (PCCP) para modelos que requieren actualizaciones controladas sin comprometer la seguridad demostrada antes de su comercialización.",
                            "Cada hospital que adopta IA debería contar con un comité multidisciplinario de gobernanza integrado por internistas, informática biomédica, bioética, ciencia de datos, jurídico y representación de pacientes. Su función abarca aprobar inventarios de algoritmos activos, exigir pruebas de equidad por sexo/edad/etnia, auditar contratos con proveedores respecto a propiedad de datos y detener de inmediato cualquier sistema cuya calibración se degrade o cause eventos adversos.",
                            "Finalmente, la transparencia hacia el paciente fortalece la relación médico-paciente: cuando un sistema de inteligencia artificial contribuye de manera sustancial al diagnóstico, priorización o documentación (por ejemplo, escribas ambientales de audio), debe informarse claramente su rol, asegurar protección de datos sensibles y respetar la decisión del paciente de declinar grabación o evaluación automatizada cuando existan alternativas clínicas equivalentes.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Lista crítica de evaluación de un algoritmo de IA clínica antes de adoptarlo",
                    "columnas": ["Dimensión", "Qué exigir", "Bandera roja de rechazo"],
                    "filas": [
                        ["Métricas", "AUPRC, VPP local, calibración (Brier) y utilidad neta (DCA)", "Reportar solo AUROC en evento de baja prevalencia"],
                        ["Validación", "Cohorte externa independiente y piloto en modo sombra", "Solo validación interna o split aleatorio de un solo hospital"],
                        ["Equidad", "Auditoría de sensibilidad/calibración por subgrupos y proxy", "Entrenado solo con gasto sanitario o población homogénea"],
                        ["Ciclo de vida", "Vigilancia de drift, comité de IA y reporte TRIPOD+AI/CONSORT-AI", "Caja negra sin plan de monitoreo ni responsable clínico"],
                    ],
                },
                "banderas_rojas": [
                    "Activar una alerta comercial de sepsis o mortalidad basándose únicamente en un AUROC elevado reportado en un hospital distinto sin probarla en modo sombra local.",
                    "Aceptar una recomendación algorítmica que contradice hallazgos evidentes a la cabecera del paciente por fatiga o sesgo de automatización.",
                    "Incorporar salidas de un modelo de lenguaje (LLM) en el expediente clínico o prescripción sin verificación humana directa de dosis, alergias y fuentes.",
                    "Desplegar algoritmos predictivos sin auditar variables proxy injustas (como gasto sanitario) ni vigilar deriva temporal (drift) posimplementación.",
                ],
                "perlas": [
                    "En eventos poco frecuentes como sepsis intrahospitalaria, el AUROC suele lucir optimista; exige siempre AUPRC, VPP en tu prevalencia real y calibración.",
                    "Predecir un evento no equivale a mejorar desenlaces: una alerta de IA sin paquete terapéutico accionable ni protocolo claro suele fallar en ensayos clínicos.",
                    "El aprendizaje de atajos (portátil vs PA, marcadores de UCI) explica desplomes abruptos de modelos aparentemente brillantes al cambiar de hospital.",
                    "Evalúa la evidencia de IA según fase con TRIPOD+AI (desarrollo/validación), DECIDE-AI (evaluación temprana) y CONSORT-AI (ensayo aleatorizado).",
                    "El médico siempre permanece en el circuito (human-in-the-loop) y conserva la responsabilidad ética y legal total frente al paciente.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema abordarás la inteligencia artificial aplicada a la Medicina Interna con ojo crítico de R4: qué distingue a los CDSS modernos, por qué fallan muchas alertas de sepsis, cómo detectar sesgos algorítmicos y qué marcos de validación debes exigir antes de desplegar un modelo.",
                "puentes": [
                    "Empecemos diferenciando los sistemas basados en reglas, el aprendizaje automático y los modelos generativos de lenguaje.",
                    "Analicemos la realidad de la predicción temprana de sepsis y lesión renal aguda en salas generales.",
                    "Revisemos las métricas estadísticas correctas más allá del AUROC: AUPRC, calibración y utilidad neta.",
                    "Ahora identifiquemos sesgos de representación, variables proxy, atajos espurios y deriva temporal.",
                    "Examinemos la interacción humano-IA, el sesgo de automatización y las cautelas ante la explicabilidad post-hoc.",
                    "Cerraremos con las guías TRIPOD+AI, DECIDE-AI, CONSORT-AI y el modelo de gobernanza institucional SaMD.",
                ],
                "cierre": "Dominar la inteligencia artificial no es confiar ciegamente en puntajes automáticos, sino saber auditar su estadística, su equidad y su seguridad real para ponerla al servicio del juicio clínico.",
            },
            "tarjetas": [
                card("¿Cuáles son los 'cinco correctos' clásicos para que un CDSS tenga impacto real en el flujo clínico?", "Información correcta, persona correcta, formato de intervención adecuado, canal apropiado y momento exacto del flujo de trabajo."),
                card("¿Qué métrica de discriminación se prefiere sobre el AUROC cuando se evalúa un predictor de evento raro como sepsis?", "El área bajo la curva precisión-exhaustividad (AUPRC) junto con el valor predictivo positivo (VPP) en la prevalencia local."),
                card("¿Qué mide la calibración de un modelo predictivo clínico y qué puntaje la cuantifica?", "La concordancia entre las probabilidades predichas y la frecuencia observada real; se cuantifica con curvas de calibración (pendiente/intercepto) y puntaje de Brier."),
                card("¿Qué evalúa el análisis de curva de decisión (DCA) frente a las métricas matemáticas tradicionales?", "El beneficio neto clínico del modelo a distintos umbrales de probabilidad comparado con las estrategias de tratar a todos o tratar a nadie."),
                card("¿Qué riesgo específico demostró el estudio clásico de Obermeyer sobre sesgo por variable proxy en algoritmos de salud?", "Entrenar con gasto sanitario previo como sustituto de gravedad clínica subestimó sistemáticamente la necesidad médica de pacientes con menor acceso histórico."),
                card("¿En qué consiste el 'aprendizaje de atajos' (shortcut learning) en modelos de imagen o señales clínicas?", "En que el algoritmo aprovecha artefactos accidentales (tipo de equipo portátil, etiquetas o decisiones previas) en vez de rasgos fisiopatológicos verdaderos."),
                card("¿Qué diferencia al data drift del concept drift en modelos desplegados en un hospital?", "Data drift es un cambio en la distribución de datos de entrada (ej. nueva población/sensor); concept drift es un cambio en la relación real entre predictores y desenlace."),
                card("¿Qué es el 'modo sombra' (silent mode) al implementar un predictor de sepsis en Medicina Interna?", "Ejecutar el algoritmo en tiempo real sin mostrar alertas al clínico para medir calibración, VPP y falsas alarmas reales antes de activar interrupciones."),
                card("¿Qué fenómeno cognitivo ocurre cuando el médico acepta acríticamente una recomendación errónea de la computadora durante una guardia cansada?", "Sesgo de automatización (automation bias), opuesto a la aversión algorítmica que rechaza alertas válidas."),
                card("¿Qué tres guías de reporte internacional corresponden al desarrollo/validación, evaluación clínica temprana y ensayos aleatorizados de IA?", "TRIPOD+AI (desarrollo/validación), DECIDE-AI (evaluación clínica temprana en flujo) y CONSORT-AI (ensayos clínicos aleatorizados con IA)."),
                card("¿Qué es un SaMD según los marcos regulatorios de IMDRF, FDA y COFEPRIS?", "Software como Dispositivo Médico (Software as a Medical Device): programa destinado a fines médicos sin formar parte de hardware médico físico."),
                card("¿Por qué un modelo de lenguaje (LLM) no debe pegarse directamente sin revisión en la nota oficial del expediente?", "Por riesgo de alucinaciones (datos o dosis fabricadas), sensibilidad al prompt, no determinismo y obligación de verificación humana por el médico firmante."),
            ],
            "preguntas": [
                preg(
                    "Un proveedor comercial ofrece a tu hospital un algoritmo de predicción de sepsis en piso con 'AUROC de 0.90' validado en un centro terciario extranjero. En tu servicio la prevalencia de sepsis es del 2 %. ¿Cuál es la primera pregunta metodológica crítica antes de aprobar su compra?",
                    [
                        "¿Qué marca de tarjetas gráficas utilizó el proveedor para entrenar la red?",
                        "¿Cuál es su AUPRC, calibración y VPP en nuestra prevalencia local tras validación externa y piloto en modo sombra?",
                        "¿Qué color de ventana emergente resulta más llamativo para el residente?",
                        "Si tiene AUROC de 0.90, ¿ya está garantizado que reduce mortalidad en cualquier hospital del mundo?",
                    ],
                    1,
                    "En baja prevalencia el AUROC oculta enormes tasas de falsos positivos; se requiere validar externamente AUPRC, VPP real, calibración y desempeño en modo sombra.",
                ),
                preg(
                    "Un predictor de lesión renal aguda (LRA) detecta ascensos de 0.3 mg/dL en creatinina 24 horas antes del equipo tratante, pero en un ensayo pragmático no reduce diálisis ni mortalidad. ¿Cuál es la explicación más probable respaldada por la evidencia?",
                    [
                        "Las alertas tempranas de LRA son imposibles en nefrología moderna",
                        "Mostrar únicamente una alerta sin un paquete terapéutico estandarizado ni acciones vinculadas rara vez cambia desenlaces clínicos duros",
                        "Solo funciona si la alerta bloquea el teclado por 30 minutos obligatorios",
                        "Los ensayos clínicos nunca deben utilizarse para evaluar software médico",
                    ],
                    1,
                    "Predecir no equivale a tratar: el impacto clínico requiere emparejar el aviso con un conjunto accionable de intervenciones y seguimiento verificable.",
                ),
                preg(
                    "Durante una auditoría, descubres que un modelo predictivo para priorizar manejo crónico asigna sistemáticamente menor riesgo a pacientes de comunidades vulnerables pese a tener más comorbilidades descontroladas. El modelo fue entrenado para predecir 'costo anual hospitalario'. ¿Qué sesgo identificaste?",
                    [
                        "Sesgo de supervivencia de Kaplan-Meier",
                        "Sesgo por variable proxy injusta al confundir gasto sanitario histórico (limitado por barreras de acceso) con necesidad biológica real",
                        "Error de redondeo en punto flotante",
                        "Efecto placebo digital",
                    ],
                    1,
                    "Es el clásico sesgo de etiqueta/proxy: usar gasto o utilización como sustituto de gravedad clínica reproduce y amplifica inequidades estructurales.",
                ),
                preg(
                    "Dos años después de desplegar un excelente modelo de predicción de mortalidad intrahospitalaria, su calibración empeora notablemente tras la introducción de un nuevo antivírico y cambios en los criterios de admisión a terapia intermedia. ¿Cómo se denomina este fenómeno y qué acción procede?",
                    [
                        "Concept/data drift; requiere auditoría continua, recalibración o reentrenamiento controlado bajo gobernanza institucional",
                        "Estabilidad asintótica; no se requiere modificar nada porque ya fue aprobado una vez",
                        "Sesgo de publicación; se resuelve eliminando el gráfico de calibración",
                        "Aversión algorítmica; basta con ocultar el puntaje a los médicos mayores",
                    ],
                    0,
                    "Los cambios en epidemiología, tratamientos o flujos degradan modelos estáticos; la vigilancia posdespliegue y recalibración periódica son obligatorias.",
                ),
                preg(
                    "En un estudio publicado sobre un ensayo clínico aleatorizado que evalúa un asistente de IA en tiempo real para mejorar el control glucémico hospitalario, ¿qué guía de reporte debes emplear para verificar su calidad metodológica?",
                    [
                        "CARE para reportes de caso único",
                        "CONSORT-AI (extensión específica de CONSORT para ensayos con intervenciones de inteligencia artificial)",
                        "PRISMA-ScR para revisiones exploratorias",
                        "AMSTAR-2 para metaanálisis",
                    ],
                    1,
                    "CONSORT-AI estandariza el reporte de ensayos clínicos aleatorizados con intervenciones de IA; TRIPOD+AI cubre desarrollo/validación y DECIDE-AI evaluación temprana.",
                ),
                preg(
                    "Un residente agotado a las 03:00 h recibe una alerta de un CDSS que clasifica como 'muy bajo riesgo de TEP' a un paciente con FC 124 lpm, SpO2 87 %, hemoptisis e inmovilización reciente (porque faltó introducir el antecedente quirúrgico en el campo estructurado). Si el residente cancela la angio-TC confiando ciegamente en la máquina, ¿qué error ocurrió?",
                    [
                        "Sesgo de automatización agravado por datos faltantes en el modelo",
                        "Cumplimiento ejemplar del principio human-in-the-loop",
                        "Calibración óptima de baja prevalencia",
                        "Sobreajuste benigno del operador",
                    ],
                    0,
                    "El sesgo de automatización lleva a ignorar signos clínicos evidentes por deferencia excesiva hacia un puntaje incompleto o erróneo.",
                ),
                preg(
                    "Un algoritmo de radiografía de tórax para detectar derrame pleural grave alcanza AUROC 0.96 en un hospital académico, pero su mapa de saliencia muestra que se fija principalmente en los bordes de las camas portátiles y las etiquetas metálicas 'PORT'. ¿Qué problema revela?",
                    [
                        "Validación externa sobresaliente",
                        "Aprendizaje de atajos (shortcut learning) que provocará caída severa al aplicarlo en otros equipos o sedes",
                        "Perfecta causalidad fisiopatológica aprendida",
                        "Excelente cumplimiento de DECIDE-AI",
                    ],
                    1,
                    "Los mapas de saliencia permiten destapar atajos espurios basados en metadatos o entorno de adquisición en lugar de patología pulmonar real.",
                ),
                preg(
                    "¿Cuál es la práctica clínicamente y éticamente CORRECTA al emplear un modelo de lenguaje de gran tamaño (LLM) como escriba ambiental para redactar notas de evolución en Medicina Interna?",
                    [
                        "Firmar y publicar la nota automáticamente sin leerla para ahorrar tiempo en el pase de visita",
                        "Informar al paciente cuando se utilice grabación/IA, usar plataforma institucional protegida (sin fugar datos sensibles) y verificar manualmente cada hallazgo, dosis y alergia antes de firmar",
                        "Copiar el caso con nombre completo y CURP del paciente en un chatbot público gratuito desde el teléfono personal",
                        "Omitir cualquier revisión clínica porque los LLM nunca inventan dosis ni contraindicaciones",
                    ],
                    1,
                    "Requiere transparencia con el paciente, seguridad de datos bajo contrato institucional y revisión humana rigurosa contra alucinaciones antes de firmar.",
                ),
            ],
            "caso": {
                "titulo": "Comité de IA: evaluando un predictor de sepsis antes de su despliegue",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Como jefe de residentes R4 participas en el comité hospitalario que evalúa activar una alerta comercial de sepsis integrada al expediente electrónico. El folleto destaca 'AUROC de 0.92 en un centro estadounidense'. En tu hospital la prevalencia de sepsis en piso es de 3 % y enfermería ya reporta saturación por alertas previas. ¿Cuál es tu recomendación inicial?",
                        "opciones": [
                            {"t": "Aprobar la activación inmediata en todas las salas con bloqueo duro obligatorio porque AUROC 0.92 es excelente", "ok": False, "ir": "n1", "fb": "Riesgo alto de fatiga de alertas y fallos de calibración: el AUROC externo no garantiza buen VPP en tu prevalencia local de 3 %."},
                            {"t": "Exigir datos de AUPRC/calibración externa y ejecutar primero un piloto en modo sombra local para estimar VPP, tasa de alertas por turno y subgrupos antes de activar interrupciones", "ok": True, "ir": "n2", "fb": "Criterio de excelencia R4: evaluarás desempeño real sin perturbar el flujo ni arriesgar seguridad del paciente."},
                            {"t": "Descartar toda herramienta de IA permanentemente porque los algoritmos nunca aportan utilidad clínica", "ok": False, "ir": "n1", "fb": "Postura rígida: el rechazo sin auditoría empírica impide aprovechar herramientas potencialmente útiles si se validan y calibran bien."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras dos meses en modo sombra, el reporte muestra que en adultos mayores de 75 años y en pacientes con enfermedad renal crónica el modelo tiene sensibilidad aceptable, pero en mujeres jóvenes presenta calibración deficiente y subestima el riesgo; además, 85 % de las alertas ocurren en pacientes donde el médico ya ordenó lactato 20 minutos antes. ¿Qué concluyes?",
                        "opciones": [
                            {"t": "Activar el sistema igual pero ocultando el reporte por subgrupos para no atrasar el proyecto", "ok": False, "ir": "n2", "fb": "Inaceptable ética y clínicamente: ocultar sesgos de calibración y redundancia daña a pacientes y satura al personal."},
                            {"t": "Retrasar el despliegue general, exigir recalibración/auditoría de sesgo en subgrupos y rediseñar el disparo para suprimir alertas redundantes cuando ya hay órdenes activas de sepsis", "ok": True, "ir": "n3", "fb": "Diagnóstico técnico impecable: abordaste equidad algorítmica (calibración por subgrupo) y oportunidad temporal (evitar alertas post-acción)."},
                            {"t": "Aumentar la sensibilidad al 99 % aunque genere 120 falsas alarmas por turno", "ok": False, "ir": "n2", "fb": "Empeoraría drásticamente el VPP y dispararía fatiga de alertas y aversión algorítmica."},
                        ],
                    },
                    "n3": {
                        "texto": "Meses después, el modelo recalibrado entra en operación junto con un paquete estructurado de respuesta a sepsis en piso. Un residente observa a un paciente febril con taquicardia e hipotensión leve pero se resiste a escalarlo porque 'el puntaje de IA está en verde'. ¿Cuál es tu intervención inmediata?",
                        "opciones": [
                            {"t": "Reiterar el principio human-in-the-loop: priorizar el juicio clínico a la cabecera, evaluar sepsis/escalamiento de inmediato y reportar el falso negativo al comité de IA para vigilancia de drift", "ok": True, "ir": "fin", "fb": "Manejo clínico y de gobernanza perfecto: proteges al paciente frente al sesgo de automatización y retroalimentas el ciclo de vigilancia."},
                            {"t": "Dar la razón al residente y esperar a que la computadora cambie de color para tomar lactato", "ok": False, "ir": "n3", "fb": "Grave error de seguridad por sesgo de automatización."},
                            {"t": "Apagar definitivamente el servidor del expediente electrónico entero", "ok": False, "ir": "n3", "fb": "Desproporcionado; basta corregir el manejo del paciente y auditar ese caso en el comité."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con rigor de líder clínico. Protegiste a tu hospital de un despliegue acrítico, exigiste calibración por subgrupos y neutralizaste el sesgo de automatización manteniendo vigilancia posdespliegue.",
                    },
                },
            },
            "guias": [
                {"nombre": "BMJ — TRIPOD+AI Statement: Guidance for Reporting Clinical Prediction Models Using Regression or Machine Learning", "anio": 2024, "url": "https://www.bmj.com/content/385/bmj-2023-078378"},
                {"nombre": "Nature Medicine — CONSORT-AI Extension for Clinical Trials Involving Artificial Intelligence", "anio": 2020, "url": "https://www.nature.com/articles/s41591-020-1034-x"},
                {"nombre": "Nature Medicine — DECIDE-AI Reporting Guideline for Early-Stage Clinical Evaluation of AI Decision Support", "anio": 2022, "url": "https://www.nature.com/articles/s41591-022-01772-9"},
                {"nombre": "FDA — Artificial Intelligence/Machine Learning (AI/ML)-Based Software as a Medical Device (SaMD) Action Plan", "anio": 2024, "url": "https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-software-medical-device"},
                {"nombre": "WHO — Ethics and Governance of Artificial Intelligence for Health", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240029200"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b3-informatica-medica-ece",
            "numero": 3,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Informática médica y expediente clínico electrónico",
            "subtitulo": "Interoperabilidad sintáctica y semántica (HL7 FHIR, SNOMED CT, CIE-11, LOINC, RxNorm), gestión de alertas sin fatiga, ciberseguridad clínica y cumplimiento estricto de la LFPDPPP",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Interoperabilidad HL7 FHIR R4 y ontologías clínicas, prevención de fatiga de alertas, ciberseguridad Zero-Trust y cumplimiento de LFPDPPP/NOM-024",
            "preguntaInicial": "Tras actualizar el expediente clínico electrónico de tu hospital, la tasa de anulación de alertas farmacológicas sube a 91 %, dos clínicas no logran intercambiar laboratorios codificados y ocurre una sospecha de acceso indebido a datos de un paciente: ¿cómo diagnosticas la falla de interoperabilidad, rediseñas las alertas sin fatiga y ejecutas el protocolo legal bajo LFPDPPP?",
            "resumen": {
                "intro": "El expediente clínico electrónico (ECE) constituye el sistema nervioso de la atención hospitalaria contemporánea, pero su implementación deficiente puede fragmentar la comunicación entre servicios, multiplicar errores de medicación y desencadenar agotamiento profesional. Para un internista de cuarto año, comprender cómo interoperan los sistemas mediante estándares internacionales, cómo diseñar alertas clínicas de alta especificidad sin fatiga, cómo proteger la infraestructura ante ciberataques y cómo cumplir cabalmente la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) y la NOM-024-SSA3-2012 es indispensable para liderar equipos clínicos seguros.",
                "secciones": [
                    {
                        "titulo": "Arquitectura de interoperabilidad sintáctica y semántica en salud",
                        "rotulos": [
                            "Niveles de intercambio",
                            "HL7 v2 y FHIR R4",
                            "Terminologías clínicas",
                            "NOM-024 e intercambio",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b3-svg-ece-lfpdppp",
                            "Arquitectura de interoperabilidad FHIR/terminologías, gobernanza contra fatiga de alertas, ciberseguridad y LFPDPPP.",
                        ),
                        "puntos": [
                            "La interoperabilidad efectiva opera en capas complementarias: la interoperabilidad técnica permite conectividad segura entre redes; la sintáctica o estructural estandariza el formato del mensaje para que dos sistemas puedan parsearlo sin error; la semántica asegura que ambos entiendan exactamente el mismo significado clínico del término intercambiado; y la organizacional alinea marcos legales, gobernanza y procesos entre instituciones para compartir información con fluidez.",
                            "Mientras el estándar tradicional HL7 v2 sostiene gran parte de la mensajería hospitalaria intradepartamental mediante segmentos delimitados por caracteres, HL7 FHIR R4 (Fast Healthcare Interoperability Resources) representa la arquitectura moderna basada en la web mediante API RESTful y formatos JSON/XML. Modela la información en recursos modulares reutilizables —como Patient, Encounter, Observation, Condition, MedicationRequest y DiagnosticReport— facilitando aplicaciones integradas al expediente y portales seguros para el paciente.",
                            "Sin vocabularios estandarizados, la interoperabilidad sintáctica solo traslada texto ambiguo: por ello la capa semántica articula ontologías específicas para cada dominio. SNOMED CT aporta terminología clínica granular para problemas y hallazgos; CIE-10 y CIE-11 estandarizan codificación diagnóstica y epidemiológica; LOINC identifica de forma inequívoca pruebas de laboratorio y observaciones clínicas (distinguiendo glucosa en suero frente a sangre capilar); y RxNorm normaliza principios activos, dosis y presentaciones farmacéuticas.",
                            "En el entorno mexicano, la NOM-024-SSA3-2012 establece los requisitos obligatorios de los Sistemas de Información de Registro Electrónico para la Salud (SIRES), promoviendo el uso de catálogos oficiales de la Secretaría de Salud, identificadores únicos, auditoría de accesos y capacidad de intercambio seguro entre unidades médicas. La ausencia de interoperabilidad obliga a repetir tomografías o laboratorios, retrasa transferencias críticas y degrada la continuidad del cuidado en pacientes con multimorbilidad.",
                        ],
                    },
                    {
                        "titulo": "Diseño centrado en el usuario y gestión de alertas clínicas sin fatiga",
                        "rotulos": [
                            "Anatomía de la fatiga",
                            "Jerarquía escalonada",
                            "Gobernanza y auditoría",
                            "Errores por copia-pega",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-ece-interoperabilidad-lfpdppp",
                            "Estrategia escalonada para prevenir fatiga de alertas, asegurar interoperabilidad HL7 FHIR y proteger datos sensibles bajo LFPDPPP.",
                        ),
                        "puntos": [
                            "La fatiga de alertas ocurre cuando la exposición repetida a notificaciones de baja especificidad o escasa relevancia clínica desensibiliza al médico y eleva dramáticamente el riesgo de ignorar una advertencia verdaderamente letal. Una métrica clásica de alarma institucional es observar tasas de anulación (override rates) superiores al 80 o 90 % en interacciones medicamentosas: cuando casi todo se cancela con un clic automático, el filtro de seguridad ha perdido por completo su propósito.",
                            "La solución consiste en estratificar las alertas por severidad y probabilidad de daño grave (tiering). Solo las alertas críticas de altísimo riesgo con daño inmediato irreversible —como alergia anafiláctica documentada o duplicación peligrosa de anticoagulantes/quimioterápicos— ameritan interrupción obligatoria con bloqueo duro (hard stop) y justificación explícita; las de riesgo moderado deben mostrarse como sugerencias pasivas en línea (non-interruptive), y las triviales o teóricas deben suprimirse del flujo activo.",
                            "Una gobernanza madura de alertas combina factores humanos con auditoría periódica: un comité farmacoterapéutico e informático revisa cada trimestre las diez alertas más disparadas y más anuladas, ajusta umbrales contextuales (por ejemplo, no disparar alerta de hiperkalemia leve por IECA cuando el potasio es 4.1 mEq/L ni alertar alergia a cefalosporina por intolerancia digestiva previa) y sustituye advertencias genéricas por recomendaciones accionables en un solo clic.",
                            "Otro riesgo grave derivado de interfaces deficientes es la propagación de errores mediante copiar y pegar (copy-forward) de notas previas, que perpetúa diagnósticos obsoletos, resultados de días anteriores y signos vitales falsamente estables. Las buenas prácticas obligan a resaltar visualmente el texto reutilizado, exigir verificación activa de cambios diarios y privilegiar notas concisas orientadas por problemas en lugar de volcados automáticos interminables de laboratorios.",
                        ],
                        "ejercicio": {
                            "pregunta": "En tu hospital, la alerta de interacción 'warfarina + ibuprofeno' se dispara igual que la alerta de 'potencial interacción menor entre dos fármacos de baja relevancia', y el 88 % de los residentes pulsa 'ignorar' sin leer. ¿Qué tres medidas aplicas para restaurar seguridad?",
                            "respuesta": "1) Implementar jerarquía escalonada (tiering): reclasificar las alertas menores como pasivas o suprimirlas; 2) conservar interrupción activa con justificación solo para alto riesgo (como warfarina + AINE, ofreciendo alternativa segura en un clic); 3) auditar trimestralmente tasas de override y eventos adversos reales con el comité de informática y farmacia.",
                        },
                    },
                    {
                        "titulo": "Ciberseguridad clínica, continuidad operativa y resiliencia ante ransomware",
                        "rotulos": [
                            "Control de accesos",
                            "Cifrado y respaldo 3-2-1",
                            "Ransomware hospitalario",
                            "Procedimiento de caída",
                        ],
                        "puntos": [
                            "La ciberseguridad en el hospital es un problema directo de seguridad del paciente, no una mera tarea del departamento de informática. El principio de menor privilegio y control de acceso basado en roles (RBAC) asegura que cada trabajador acceda exclusivamente a los registros de los pacientes bajo su atención activa; se complementa con autenticación multifactor (MFA), cierre automático de sesiones inactivas y prohibición estricta de compartir contraseñas o credenciales en estaciones de piso.",
                            "La protección técnica de los datos en tránsito y en reposo se fundamenta en cifrado robusto (como TLS 1.3 para comunicaciones y AES-256 para bases de datos y dispositivos portátiles), segmentación de redes médicas (aislando equipos biomédicos antiguos de Internet abierto) y parcheo oportuno de vulnerabilidades. Además, los respaldos deben seguir la regla 3-2-1 con copias inmutables desconectadas (offline/air-gapped) que impidan su cifrado durante un ataque malicioso.",
                            "Los ataques de ransomware pueden paralizar en minutos el expediente electrónico, sistemas de laboratorio, imagenología y bombas de infusión conectadas, obligando incluso a desviar ambulancias y retrasar tratamientos vitales. El entrenamiento preventivo contra phishing (principal vector de entrada mediante correos engañosos), la monitorización continua de anomalías y los simulacros periódicos de respuesta ante incidentes resultan críticos para reducir el tiempo de afectación clínica.",
                            "Todo servicio de Medicina Interna debe contar con un procedimiento operativo de continuidad en papel (downtime procedure) practicado y accesible en formato físico: formatos de órdenes de medicamentos y laboratorio, listado periódico de pacientes activos con alergias y dosis críticas, y protocolo estructurado de reconciliación posterior para migrar fielmente al ECE toda acción realizada durante la caída del sistema sin duplicar fármacos ni perder resultados.",
                        ],
                    },
                    {
                        "titulo": "Protección de datos sensibles y cumplimiento de la LFPDPPP en salud",
                        "rotulos": [
                            "Datos sensibles y consentimiento",
                            "Principios rectores",
                            "Aviso y derechos ARCO",
                            "Gestión de brechas",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-ece-interoperabilidad-lfpdppp",
                            "Marco operativo de cumplimiento LFPDPPP: consentimiento expreso para datos sensibles de salud, derechos ARCO y respuesta ante brechas.",
                        ),
                        "puntos": [
                            "Bajo la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) vigente en México para hospitales privados, clínicas y consultorios, toda información sobre estado de salud presente o futuro, información genética y diagnósticos constituye datos personales sensibles. Su tratamiento exige un nivel reforzado de protección y, como regla general, consentimiento expreso y por escrito del titular mediante firma autógrafa, firma electrónica o mecanismo equivalente de autenticación.",
                            "La ley impone principios obligatorios de licitud, consentimiento, información, calidad, finalidad, lealtad, proporcionalidad y responsabilidad. En términos prácticos para el internista esto significa recopilar únicamente los datos clínicos necesarios para la finalidad asistencial declarada, evitar accesos por curiosidad hacia expedientes de colegas o personajes públicos ('snooping', que constituye falta grave auditada por registros de acceso o audit logs) y mantener exactitud y actualización de la información.",
                            "Toda institución debe poner a disposición un aviso de privacidad claro detallando identidad del responsable, finalidades primarias (atención médica) y secundarias (investigación o docencia anonimizada, que requieren mecanismo de negativa), transferencias de datos y procedimiento para ejercer los derechos ARCO: Acceso, Rectificación, Cancelación y Oposición. En salud, la cancelación no permite destruir el expediente clínico obligatorio antes de los cinco años exigidos por la NOM-004, aplicándose en su lugar bloqueo conforme a la ley.",
                            "Ante una vulneración de seguridad que afecte significativamente los derechos patrimoniales o morales de los pacientes —como robo de una laptop sin cifrar, filtración de base de datos o acceso ilícito masivo—, el responsable debe informar sin dilación al titular afectado para que adopte medidas protectoras, además de documentar el incidente, contener la brecha y ejecutar medidas correctivas técnicas y administrativas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente solicita por escrito ejercer su derecho ARCO de 'Cancelación' para que el hospital borre inmediatamente todo su expediente clínico seis meses después de una hospitalización. ¿Cómo debe responder legalmente el área médica/jurídica?",
                            "respuesta": "Explicar de forma fundada que los datos de salud en el expediente clínico están sujetos a una obligación legal de conservación mínima de cinco años (NOM-004-SSA3-2012), por lo que no procede la eliminación inmediata; en su lugar se procede al bloqueo para limitar su tratamiento exclusivamente a fines legales/asistenciales hasta cumplir el plazo normativo.",
                        },
                    },
                    {
                        "titulo": "Auditoría de trazabilidad, interoperabilidad clínica práctica y portal del paciente",
                        "rotulos": [
                            "Registros de auditoría",
                            "Conciliación al egreso",
                            "Portal del paciente",
                            "Investigación anonimizada",
                        ],
                        "puntos": [
                            "Todo ECE que cumpla con la NOM-024 mantiene bitácoras inalterables (audit trails) que registran quién accedió a cada pantalla, desde qué terminal, en qué fecha y hora, y qué datos consultó, modificó o imprimió. Estas bitácoras son la herramienta forense indispensable para investigar filtraciones internas, auditar calidad de documentación clínica y respaldar legalmente la secuencia exacta de decisiones ante complicaciones o inconformidades.",
                            "El momento de mayor vulnerabilidad informática durante la estancia es la transición de cuidados (ingreso, traslado a UCI o alta hospitalaria). Los módulos de conciliación medicamentosa estructurados permiten contrastar el tratamiento crónico real del paciente con las órdenes intrahospitalarias y la receta de egreso, reduciendo duplicidades terapéuticas, omisiones de fármacos vitales (como anticoagulantes o insulina) y reingresos prevenibles por errores de prescripción.",
                            "Los portales interoperables que otorgan al paciente acceso oportuno a sus notas resumidas, alergias, inmunizaciones y resultados de laboratorio han demostrado mejorar la comprensión de su enfermedad, la adherencia farmacológica y la detección temprana de errores administrativos en el propio expediente. No obstante, requieren acompañamiento comunicativo sensible al liberar resultados críticos como diagnósticos oncológicos nuevos o pruebas de VIH.",
                            "Cuando los datos del ECE se reutilizan para docencia, sesiones anatomoclínicas o proyectos de investigación, debe aplicarse anonimización o seudonimización robusta que elimine no solo nombre y CURP, sino también fechas exactas, números de expediente, fotografías con tatuajes o combinaciones raras de edad-patología-localidad que permitan reidentificar al paciente en cohortes pequeñas.",
                        ],
                    },
                    {
                        "titulo": "Evaluación de usabilidad, carga administrativa y bienestar del clínico",
                        "rotulos": [
                            "Carga del ECE y burnout",
                            "Documentación concisa",
                            "Integración de equipos",
                            "Métricas de adopción",
                        ],
                        "puntos": [
                            "Múltiples estudios de informática médica vinculan el tiempo excesivo de documentación fuera de horario laboral ('tiempo de pijama' o pajama time) con agotamiento profesional (burnout) e intención de abandono en residentes e internistas. La solución no es culpar al clínico por teclear lento, sino medir la carga real de clics por orden y optimizar plantillas inteligentes, órdenes agrupadas por síndrome (order sets) y flujos de equipo compartido.",
                            "Los equipos de alta eficiencia emplean modelos de documentación basada en colaboración interprofesional: enfermería, nutrición, farmacia clínica y trabajo social capturan sus datos estructurados en campos interoperables compartidos, liberando al internista para concentrarse en la síntesis diagnóstica, el plan terapéutico razonado y la conversación directa con el paciente en lugar de transcribir cifras manualmente.",
                            "Al seleccionar o actualizar módulos de ECE, los médicos deben participar desde la etapa de diseño probando tareas reales en escenarios simulados antes del despliegue (prueba de usabilidad). Evaluar el tiempo requerido para prescribir una infusión compleja, verificar tendencias de creatinina o conciliar medicación evita adquirir interfaces visualmente atractivas pero peligrosas en la urgencia de las 02:00 h.",
                            "Finalmente, el liderazgo digital hospitalario audita métricas equilibradas de desempeño del ECE: tiempo medio de resolución de órdenes críticas, tasas de anulación de alertas, incidentes de seguridad atribuidos a usabilidad, disponibilidad del sistema (uptime) y satisfacción de los clínicos. Un buen expediente electrónico debe ser casi invisible cuando las cosas marchan bien y extraordinariamente protector cuando surge un riesgo real.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estándares de interoperabilidad semántica y sintáctica en Medicina Interna",
                    "columnas": ["Estándar", "Dominio principal", "Ejemplo clínico práctico"],
                    "filas": [
                        ["HL7 FHIR R4", "Interoperabilidad sintáctica (API REST/JSON)", "Intercambiar recurso Observation o MedicationRequest entre apps"],
                        ["SNOMED CT", "Terminología clínica granular", "Concepto unívoco de insuficiencia cardiaca con FEVI reducida"],
                        ["CIE-10 / CIE-11", "Clasificación diagnóstica y estadística", "Codificación de egresos hospitalarios y mortalidad nacional"],
                        ["LOINC", "Identificación de pruebas y observaciones", "Distinguir glucosa venosa en suero vs capilar en tira reactiva"],
                        ["RxNorm", "Normalización de medicamentos", "Vincular marca comercial y genérico exacto con dosis y vía"],
                    ],
                },
                "banderas_rojas": [
                    "Ignorar tasas de anulación de alertas (override rate) superiores al 80 % sin rediseñar la jerarquía de severidad del sistema.",
                    "Compartir contraseñas del ECE, dejar sesiones abiertas en estaciones de piso o consultar expedientes de pacientes fuera de tu atención directa ('snooping').",
                    "Carecer de un procedimiento físico de continuidad operativa (downtime) practicado ante caídas del sistema o ataques de ransomware.",
                    "Tratar o transferir datos personales sensibles de salud sin aviso de privacidad, consentimiento expreso o medidas de cifrado conforme a la LFPDPPP.",
                ],
                "perlas": [
                    "HL7 FHIR resuelve cómo viaja el mensaje (sintáctica), pero SNOMED CT, CIE-11, LOINC y RxNorm aseguran que ambos hospitales entiendan exactamente lo mismo (semántica).",
                    "Las alertas con bloqueo duro (hard stop) deben reservarse exclusivamente para riesgos críticos irreversibles; todo lo demás requiere diseño escalonado sin fatiga.",
                    "El principio 'copy-forward' sin verificación activa es una fuente silenciosa de error diagnóstico que propaga signos y datos obsoletos durante días.",
                    "En México, los derechos ARCO coexisten con la NOM-004: la cancelación de un expediente clínico antes de 5 años se responde con bloqueo legal, no destrucción.",
                    "La ciberseguridad hospitalaria (MFA, RBAC, cifrado, respaldos inmutables 3-2-1 y simulacros de downtime) protege vidas tanto como una lista de verificación quirúrgica.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema estudiarás la columna vertebral invisible del hospital moderno: la interoperabilidad del expediente clínico electrónico, el diseño inteligente de alertas sin fatiga, la ciberseguridad clínica y el cumplimiento estricto de la LFPDPPP.",
                "puentes": [
                    "Comencemos diferenciando la interoperabilidad sintáctica de HL7 FHIR y las ontologías semánticas esenciales.",
                    "Ahora analicemos cómo erradicar la fatiga de alertas mediante jerarquía escalonada y auditoría continua.",
                    "Revisemos cómo blindar el hospital frente a ransomware y ejecutar con seguridad un procedimiento de caída.",
                    "Detallaremos tus obligaciones concretas bajo la LFPDPPP para datos sensibles, derechos ARCO y brechas.",
                    "Exploremos el valor de los registros de auditoría, la conciliación medicamentosa y los portales interoperables.",
                    "Cerraremos abordando usabilidad, carga administrativa del ECE y prevención de burnout en residentes.",
                ],
                "cierre": "Un expediente clínico electrónico interoperable, seguro y centrado en el usuario multiplica la inteligencia colectiva del hospital y protege tanto al paciente como al médico.",
            },
            "tarjetas": [
                card("¿Qué diferencia a la interoperabilidad sintáctica de la semántica en informática médica?", "La sintáctica define la estructura del intercambio (ej. HL7 FHIR R4 en JSON/XML); la semántica garantiza significado clínico idéntico (ej. SNOMED CT, LOINC, RxNorm)."),
                card("¿Qué arquitectura web y formato moderno utiliza HL7 FHIR R4 para intercambiar recursos clínicos?", "API RESTful utilizando formatos ligeros como JSON o XML estructurados en recursos modulares (Patient, Observation, Condition, MedicationRequest)."),
                card("¿Para qué dominio específico se utilizan LOINC y RxNorm respectivamente?", "LOINC codifica pruebas de laboratorio y observaciones clínicas; RxNorm normaliza medicamentos, principios activos, dosis y presentaciones."),
                card("¿Qué indica una tasa de anulación de alertas (override rate) superior al 80–90 % en un ECE?", "Baja especificidad y fatiga grave de alertas, lo que aumenta el riesgo de omitir advertencias verdaderamente letales."),
                card("¿Cuándo está justificado utilizar un bloqueo duro (hard stop) en una alerta clínica del expediente?", "Exclusivamente en riesgos críticos de daño inmediato e irreversible (ej. alergia anafiláctica confirmada o duplicación peligrosa de anticoagulantes/quimioterapia)."),
                card("¿Qué peligro clínico oculta la práctica indiscriminada de copiar y pegar (copy-forward) en el ECE?", "Perpetúa diagnósticos ya descartados, resultados caducos y signos vitales copiados que inducen decisiones clínicas erróneas."),
                card("¿En qué consiste la regla de respaldos 3-2-1 con copias inmutables para resiliencia ante ransomware?", "Mantener 3 copias de los datos, en 2 tipos distintos de almacenamiento, con al menos 1 copia fuera de línea o inmutable (air-gapped) no cifrable remotamente."),
                card("¿Qué es el procedimiento de downtime en Medicina Interna?", "Protocolo físico en papel previamente ensayado para continuar atención, órdenes y registros seguros durante caídas del ECE y reconciliar todo después."),
                card("¿Cómo clasifica la LFPDPPP a los datos de salud y qué tipo de consentimiento exige como regla general?", "Los clasifica como datos personales sensibles y exige consentimiento expreso y por escrito del titular (firma autógrafa o electrónica)."),
                card("¿Qué significan las siglas de los derechos ARCO en México?", "Acceso, Rectificación, Cancelación y Oposición respecto al tratamiento de datos personales por el responsable."),
                card("¿Qué es el 'snooping' en un expediente electrónico y cómo se detecta?", "El acceso curioso o no autorizado a expedientes de pacientes fuera de la atención clínica directa; se detecta mediante bitácoras inalterables de auditoría (audit trails)."),
                card("¿Qué es el 'tiempo de pijama' (pajama time) en informática clínica?", "El tiempo adicional que el médico invierte documentando en el ECE fuera del horario laboral, un predictor clave de agotamiento profesional (burnout)."),
            ],
            "preguntas": [
                preg(
                    "Dos hospitales utilizan el estándar HL7 FHIR R4 para enviarse resultados de laboratorio, pero el sistema receptor no logra distinguir si un valor de 'glucosa 180' corresponde a muestra sérica venosa, LCR o sangre capilar. ¿Qué capa de interoperabilidad está fallando y qué estándar la resuelve?",
                    [
                        "Falla la capa técnica; se resuelve aumentando el ancho de banda",
                        "Falla la interoperabilidad semántica; se resuelve codificando con LOINC",
                        "Falla el cifrado AES-256; se resuelve cambiando contraseñas",
                        "Falla la ley ARCO; se resuelve omitiendo unidades de medida",
                    ],
                    1,
                    "LOINC asigna códigos inequívocos para cada prueba de laboratorio especificando analito, matriz/espécimen y método, resolviendo la interoperabilidad semántica.",
                ),
                preg(
                    "Un comité detecta que el 93 % de las alertas emergentes de interacción farmacológica en piso se cierran con clic inmediato sin lectura. ¿Qué intervención basada en factores humanos reduce más la fatiga sin comprometer la seguridad?",
                    [
                        "Convertir todas las alertas en bloqueos duros que exijan clave del director médico",
                        "Aplicar tiering por severidad: suprimir alertas triviales, volver pasivas las moderadas y reservar interrupción activa con alternativa accionable solo para alto riesgo",
                        "Aumentar el tamaño de fuente de las alertas en color rojo parpadeante",
                        "Desactivar por completo todas las alertas incluyendo alergias anafilácticas",
                    ],
                    1,
                    "Estratificar por riesgo real elimina el ruido crónico y restaura la atención del clínico sobre las alertas verdaderamente peligrosas.",
                ),
                preg(
                    "Un residente comenta en confianza que revisó desde su cuenta el expediente electrónico de un familiar de un compañero que está internado en otra área 'solo para ver cómo sigue'. ¿Cómo se evalúa esta conducta?",
                    [
                        "Es admisible si no se imprime ni se comenta en redes sociales",
                        "Es una falta grave de privacidad (snooping) que viola LFPDPPP/confidencialidad y queda registrada en las bitácoras de auditoría (audit trails)",
                        "Es recomendable como demostración de empatía médica",
                        "Solo es falta si el paciente pertenece a otro país",
                    ],
                    1,
                    "Solo puede accederse al expediente de pacientes bajo relación asistencial activa; el acceso curioso viola la ley y la ética médica.",
                ),
                preg(
                    "Un hospital privado en México sufre un ataque de ransomware que cifra el servidor del ECE y expone temporalmente datos identificables de pacientes. Conforme a la LFPDPPP y principios de continuidad clínica, ¿qué acciones son prioritarias?",
                    [
                        "Pagar en secreto sin activar contingencia ni informar a los afectados",
                        "Activar el protocolo de downtime en papel para continuidad segura, contener la brecha, restaurar desde respaldos inmutables 3-2-1 y notificar sin dilación a los titulares afectados",
                        "Borrar las bitácoras de auditoría para evitar responsabilidades",
                        "Continuar operando sin registro escrito hasta que se restablezca Internet semanas después",
                    ],
                    1,
                    "La respuesta adecuada protege primero la continuidad asistencial en papel, contiene técnicamente con respaldos offline y cumple la notificación obligatoria de brechas.",
                ),
                preg(
                    "Una paciente atendida hace 8 meses exige por escrito bajo el derecho ARCO de 'Cancelación' la destrucción inmediata de su expediente hospitalario completo. ¿Cuál es la respuesta jurídicamente exacta en México?",
                    [
                        "Triturar y borrar de inmediato el expediente completo porque el derecho ARCO prevalece sobre cualquier norma sanitaria",
                        "Negar el acceso a su propia información para siempre",
                        "Explicar que la NOM-004-SSA3-2012 obliga a conservar el expediente mínimo 5 años, por lo que no puede destruirse aún y corresponde aplicar bloqueo legal",
                        "Publicar el expediente en un portal público para demostrar transparencia",
                    ],
                    2,
                    "Ante obligación legal de conservación (5 años NOM-004), la cancelación procede mediante periodo de bloqueo sin destrucción prematura.",
                ),
                preg(
                    "En una auditoría de notas de evolución en Medicina Interna detectas que tres días seguidos aparece textualmente 'paciente sin fiebre, SO2 96 %, sin edema' pese a que en la hoja de enfermería hay fiebre de 38.9 °C y edema grado II. ¿Qué vicio informático ocurrió?",
                    [
                        "Interoperabilidad semántica con SNOMED CT",
                        "Propagación de errores clínicos por uso acrítico de copy-forward (copiar y pegar) sin verificación activa",
                        "Resiliencia óptima ante downtime",
                        "Aplicación correcta de RxNorm",
                    ],
                    1,
                    "El copy-forward ciego arrastra información obsoleta o contradictoria y compromete el diagnóstico diario; debe auditarse y exigirse verificación explícita.",
                ),
                preg(
                    "¿Cuál estándar semántico debes utilizar para normalizar principios activos, concentraciones y formas farmacéuticas cuando integras módulos de prescripción entre dos hospitales distintos?",
                    [
                        "RxNorm",
                        "TLS 1.3",
                        "AES-256",
                        "HTTP/2",
                    ],
                    0,
                    "RxNorm proporciona identificadores normalizados para fármacos clínicos facilitando alertas de interacción, conciliación y análisis entre instituciones.",
                ),
                preg(
                    "¿Qué práctica técnica del personal de piso reduce más el riesgo de acceso no autorizado a expedientes en computadoras compartidas de hospitalización?",
                    [
                        "Pegar la contraseña en un papel debajo del teclado para no olvidarla",
                        "Utilizar autenticación multifactor, control de acceso basado en roles (RBAC) y cierre de sesión automático/manual al retirarse de la terminal",
                        "Compartir una única cuenta genérica 'medicina_interna_1' entre los 20 residentes",
                        "Dejar abierta la sesión todo el turno para ahorrar 5 segundos al escribir notas",
                    ],
                    1,
                    "RBAC, cuentas individuales auditables, MFA y bloqueo de sesión previenen accesos indebidos y garantizan trazabilidad legal individual.",
                ),
            ],
            "caso": {
                "titulo": "Crisis informática en piso: alertas saturadas, privacidad y caída del ECE",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Como R4 encargado del turno matutino detectas que un interno anuló una alerta de 'alergia grave a penicilina' al indicar piperacilina-tazobactam porque se confundió entre cinco ventanas emergentes consecutivas sobre interacciones menores. Afortunadamente enfermería lo detuvo antes de administrarlo. ¿Qué medida estructural propones a informática clínica?",
                        "opciones": [
                            {"t": "Sancionar únicamente al interno y mantener exactamente igual la configuración de alertas para todo el hospital", "ok": False, "ir": "n1", "fb": "Enfoque punitivo ineficaz: el error humano fue propiciado por fatiga sistémica de alertas de baja especificidad."},
                            {"t": "Reportar el cuasi-evento como falla de factores humanos, revisar override rates y promover tiering estricto dejando bloqueo duro solo para alergias/riesgos críticos reales", "ok": True, "ir": "n2", "fb": "Excelente cultura de seguridad e informática clínica: ataca la causa raíz estructural eliminando ruido y preservando barreras críticas."},
                            {"t": "Desactivar las alertas de alergia para que nadie pierda tiempo cerrando ventanas", "ok": False, "ir": "n1", "fb": "Peligroso: eliminaría una barrera vital frente a anafilaxia potencialmente mortal."},
                        ],
                    },
                    "n2": {
                        "texto": "Ese mismo mediodía el sistema electrónico colapsa abruptamente por sospecha de ransomware y las pantallas muestran un mensaje de rescate. ¿Cuál es la primera acción operativa en el piso de Medicina Interna?",
                        "opciones": [
                            {"t": "Desconectar las terminales afectadas según instrucción de TI, activar de inmediato el procedimiento de continuidad en papel (downtime) verificando dosis y alergias en la lista impresa más reciente y priorizar pacientes críticos", "ok": True, "ir": "n3", "fb": "Respuesta correcta: protege la continuidad segura del cuidado y limita la propagación técnica del ataque."},
                            {"t": "Suspender la administración de antibióticos e insulina hasta que TI pague o arregle los servidores", "ok": False, "ir": "n2", "fb": "Inaceptable: detendría tratamientos vitales poniendo en riesgo inmediato la vida de los pacientes hospitalizados."},
                            {"t": "Pedir a los residentes que guarden todas las órdenes en sus notas privadas de teléfonos personales sin aviso institucional", "ok": False, "ir": "n2", "fb": "Genera fragmentación del registro y fuga masiva de datos sensibles fuera de formatos oficiales controlados."},
                        ],
                    },
                    "n3": {
                        "texto": "Dos días después el ECE se restaura desde respaldos inmutables 3-2-1 y TI confirma que un subconjunto de datos personales identificables quedó expuesto antes del bloqueo. ¿Cuál es el paso obligatorio respecto a los registros en papel y los pacientes afectados bajo LFPDPPP?",
                        "opciones": [
                            {"t": "Desechar las hojas de papel sin capturarlas para ahorrar tiempo", "ok": False, "ir": "n3", "fb": "Grave falta médica y legal: se perdería trazabilidad de medicamentos administrados y cumplimiento NOM-004."},
                            {"t": "Conciliar y transcribir cronológicamente al ECE todas las órdenes/notas del downtime evitando duplicar fármacos, y activar la notificación formal de la brecha a los titulares afectados con medidas correctivas", "ok": True, "ir": "fin", "fb": "Cierre ejemplar: garantizas integridad del expediente clínico, seguridad farmacológica y cumplimiento estricto de la LFPDPPP."},
                            {"t": "Ocultar la exposición de datos para no dañar la imagen del hospital", "ok": False, "ir": "n3", "fb": "Incumplimiento directo de la obligación legal y ética de notificar vulneraciones significativas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con dominio integral. Rediseñaste alertas contra la fatiga, lideraste la continuidad clínica durante un incidente de ransomware y aseguraste conciliación y cumplimiento cabal de la LFPDPPP.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP)", "anio": 2025, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-024-SSA3-2012, Sistemas de Información de Registro Electrónico para la Salud", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5280847&fecha=30/11/2012"},
                {"nombre": "HL7 International — FHIR Release 4 Specification", "anio": 2019, "url": "https://hl7.org/fhir/R4/"},
                {"nombre": "WHO — International Classification of Diseases 11th Revision (ICD-11)", "anio": 2024, "url": "https://icd.who.int/"},
                {"nombre": "HHS/OCR — Cybersecurity Guidance and Ransomware Fact Sheet for Healthcare", "anio": 2024, "url": "https://www.hhs.gov/hipaa/for-professionals/security/guidance/cybersecurity/index.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b3-ciencia-datos-rwe",
            "numero": 4,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Ciencia de datos en salud y medicina basada en registros",
            "subtitulo": "Evidencia del mundo real (RWE) frente a ensayos clínicos aleatorizados (ECA), emulación de ensayo objetivo, sesgo de tiempo inmortal y lectura crítica de estudios de big data",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "RWD a RWE, ECA vs estudios observacionales, emulación de ensayo objetivo (Target Trial), DAG/IPTW/tiempo inmortal y reporte STROBE/RECORD",
            "preguntaInicial": "Un estudio retrospectivo basado en 850,000 expedientes electrónicos concluye que iniciar cierto hipolipemiante reduce la mortalidad total en 42 % (HR 0.58, IC 95 % 0.55–0.61), un efecto casi tres veces mayor que el hallado en ensayos clínicos aleatorizados: ¿cómo detectas si esa cifra extraordinaria oculta sesgo de tiempo inmortal, confusión residual o usuarios prevalentes?",
            "resumen": {
                "intro": "La digitalización masiva de expedientes, registros nacionales y bases administrativas ha impulsado una explosión de estudios de 'evidencia del mundo real' (RWE) y big data en revistas de alto impacto. Aunque permiten investigar subgrupos excluidos de los ensayos clínicos, eventos adversos raros y efectividad a largo plazo, su aparente tamaño muestral descomunal suele engañar al lector acrítico: un millón de pacientes mal analizados no elimina los sesgos, simplemente produce intervalos de confianza estrechísimos alrededor de un error sistemático. En esta lección aprenderás a comparar con precisión RWE frente a ensayos aleatorizados, dominar la emulación de ensayo objetivo y auditar estudios de registros como un internista experto.",
                "secciones": [
                    {
                        "titulo": "Datos del mundo real (RWD), evidencia (RWE) y complementariedad con los ECA",
                        "rotulos": [
                            "Definiciones precisas",
                            "Fortalezas del ECA",
                            "Valor único de RWE",
                            "Complementariedad clínica",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b3-svg-rwe-bigdata",
                            "Comparativa ECA vs RWE, emulación de ensayo objetivo, control causal de sesgos y calidad de registros clínicos.",
                        ),
                        "puntos": [
                            "Los datos del mundo real (RWD) comprenden información generada rutinariamente fuera de ensayos controlados: expedientes electrónicos, registros de enfermedades o trasplantes, bases de reclamaciones administrativas, farmacias y dispositivos portátiles. La evidencia del mundo real (RWE) no es sinónimo de dato crudo, sino la evidencia clínica derivada del análisis riguroso, reproducible y metodológicamente sólido de esos RWD para responder preguntas concretas sobre uso, efectividad o seguridad.",
                            "El ensayo clínico aleatorizado (ECA) permanece como el estándar de referencia para inferencia causal porque la aleatorización equilibra en promedio tanto los factores de confusión conocidos como los desconocidos, logrando máxima validez interna. Sin embargo, los ECA suelen excluir adultos mayores frágiles, mujeres embarazadas o pacientes con enfermedad renal avanzada y tienen seguimiento relativamente corto, lo que limita su validez externa frente al paciente multimórbido típico de Medicina Interna.",
                            "La RWE resulta irremplazable cuando los ensayos aleatorizados son éticamente inviables, demasiado costosos o lentos: vigilancia poscomercialización de eventos adversos graves e infrecuentes (como hepatitis fulminante o miocarditis medicamentosa), historia natural de enfermedades raras, evaluación de efectividad en poblaciones subrepresentadas, comparación de múltiples esquemas terapéuticos reales y caracterización de adherencia real fuera del estricto entorno de protocolo.",
                            "Lejos de competir entre sí, ECA y RWE son complementarios a lo largo del ciclo de evidencia: la FDA y agencias regulatorias emplean cada vez más RWE de alta calidad para expandir indicaciones, diseñar brazos de control externo en patologías ultrarraras y confirmar seguridad en práctica habitual. No obstante, el tamaño masivo de una base jamás suple la ausencia de aleatorización cuando se evalúan beneficios terapéuticos marginales.",
                        ],
                    },
                    {
                        "titulo": "Emulación de ensayo objetivo (Target Trial Emulation) y alineación del tiempo cero",
                        "rotulos": [
                            "Protocolo target trial",
                            "Alineación tiempo cero",
                            "Sesgo de tiempo inmortal",
                            "Diseño nuevo usuario",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-rwe-ciencia-datos-desinformacion",
                            "Pipeline de evidencia del mundo real (RWE): emulación de ensayo objetivo, control de sesgos y comunicación basada en evidencia.",
                        ),
                        "puntos": [
                            "La herramienta metodológica más poderosa para reducir sesgos de diseño en estudios observacionales de registros es la emulación explícita de un ensayo objetivo (target trial emulation), popularizada por Hernán y Robins. Consiste en redactar primero el protocolo de un ensayo aleatorizado hipotético ideal —criterios de elegibilidad, estrategias de tratamiento, asignación, inicio del seguimiento (tiempo cero), desenlace y plan de análisis— y luego replicar cada componente con los datos observacionales disponibles.",
                            "La regla de oro es alinear simultáneamente tres momentos en el tiempo cero (T0): verificación de elegibilidad, asignación de estrategia terapéutica e inicio del conteo de seguimiento. Desalinear estos puntos es la causa número uno de conclusiones exageradas y falsas en la literatura observacional publicada en grandes bases de datos médicas, incluso cuando se aplican ajustes estadísticos complejos posteriores.",
                            "El sesgo de tiempo inmortal (immortal time bias) ocurre cuando los pacientes del grupo tratado deben obligatoriamente sobrevivir libres de evento entre el tiempo cero y el momento en que reciben la prescripción para ser clasificados como 'expuestos'. Ese intervalo inicial se cuenta erróneamente a favor del fármaco como tiempo protegido, fabricando reducciones ilusorias de mortalidad de 30 a 50 %; se evita mediante emulación secuencial, análisis dependiente del tiempo o método de clonación-censura-ponderación.",
                            "Asimismo, comparar 'usuarios prevalentes' (pacientes que ya toleran el fármaco hace meses o años) frente a 'no usuarios' introduce sesgo de depleción de susceptibles y usuario sano. El diseño de 'nuevo usuario con comparador activo' (active-comparator, new-user design) mitiga fuertemente ambos problemas al comparar pacientes que inician simultáneamente dos tratamientos alternativos indicados para el mismo estadio clínico (por ejemplo, iSGLT2 frente a inhibidor de DPP-4 en diabetes tipo 2).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una cohorte hospitalaria compara pacientes con COVID-19 que recibieron estatina en algún momento de su estancia frente a quienes nunca la recibieron, contando mortalidad desde el día de ingreso. ¿Qué sesgo fatal invalida la conclusión y cómo se corrige?",
                            "respuesta": "Sesgo de tiempo inmortal: quienes murieron en los primeros días no alcanzaron a recibir estatina y quedaron clasificados como 'no expuestos', inflando artificialmente la supervivencia del grupo tratado. Se corrige alineando tiempo cero con la exposición mediante diseño de ensayo objetivo (clonación-censura-ponderación o covariable dependiente del tiempo).",
                        },
                    },
                    {
                        "titulo": "Confusión por indicación, grafos acíclicos dirigidos (DAG) y métodos causales",
                        "rotulos": [
                            "Confusión por indicación",
                            "DAG y colisionadores",
                            "PSM e IPTW",
                            "Controles negativos y E-value",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b3-svg-rwe-bigdata",
                            "Control causal de confusión residual mediante DAG, puntajes de propensión (PSM/IPTW), controles negativos y valor E.",
                        ),
                        "puntos": [
                            "La confusión por indicación constituye el talón de Aquiles de la farmacoepidemiología observacional: en la práctica real los médicos no prescriben al azar, sino que reservan ciertos tratamientos para pacientes más graves o más sanos. Por ejemplo, el 'sesgo del usuario sano' (healthy user bias) explica por qué quienes toman adherencia estricta a vitaminas o estatinas también hacen ejercicio, acuden a cribado y tienen mejor situación socioeconómica, generando aparentes beneficios espurios en desenlaces no relacionados.",
                            "Antes de ejecutar cualquier modelo de regresión conviene dibujar un grafo acíclico dirigido (DAG) basado en conocimiento fisiopatológico para identificar confusores reales (que causan tanto exposición como desenlace), mediadores (ubicados en la ruta causal) y colisionadores (causados por ambos). Ajustar equivocadamente por un mediador oculta el efecto real del tratamiento, mientras que ajustar por un colisionador introduce un sesgo artificial inexistente en los datos crudos.",
                            "Los puntajes de propensión (propensity score) estiman la probabilidad de recibir el tratamiento dadas las características basales observadas y permiten equilibrar grupos mediante emparejamiento (PSM) o ponderación inversa por probabilidad de tratamiento (IPTW), verificando siempre el balance con diferencias medias estandarizadas menores a 0.10. Cuando existen factores no medidos importantes, pueden explorarse variables instrumentales o diseños autocontrolados, recordando que PSM/IPTW solo ajustan variables efectivamente medidas.",
                            "Para auditar confusión residual no medida, los estudios rigurosos emplean desenlaces de control negativo (eventos que biológicamente no deberían modificarse por el fármaco, como fractura accidental al evaluar un antihipertensivo reciente; si aparece asociación fuerte, existe sesgo residual) y calculan el valor E (E-value), que cuantifica qué tan fuerte debería ser un confusor no medido para anular por completo la asociación observada.",
                        ],
                    },
                    {
                        "titulo": "Calidad de datos de registro, fenotipos computables y datos faltantes",
                        "rotulos": [
                            "Codificación y error",
                            "Fenotipos computables",
                            "Datos faltantes",
                            "Enlace de bases",
                        ],
                        "puntos": [
                            "A diferencia de un cuaderno de ensayo clínico monitorizado por especialistas, los registros administrativos y expedientes electrónicos fueron creados para atención clínica o facturación, no para investigación. Presentan errores de codificación, sesgo de diagnóstico por incentivo económico (upcoding), falta de diferenciación entre antecedente crónico y evento agudo, y variabilidad drástica entre hospitales según sus hábitos de captura.",
                            "Por ello, definir una enfermedad en big data exige validar 'fenotipos computables': algoritmos reproducibles que combinan códigos diagnósticos, resultados de laboratorio, fármacos y notas clínicas (por ejemplo, no confiar solo en un código CIE aislado de insuficiencia renal crónica, sino cruzar TFG sostenida menor de 60 mL/min/1.73 m2). Un buen estudio reporta la sensibilidad y el valor predictivo positivo del algoritmo de cohorte contra revisión manual de expedientes.",
                            "Los datos faltantes en registros rara vez ocurren completamente al azar (MCAR): por ejemplo, en piso hospitalario solo se mide lactato o troponina cuando el clínico sospecha gravedad (faltante informativo o MNAR/MAR). Excluir simplemente a los pacientes sin laboratorio completo ('análisis de casos completos') distorsiona la muestra; las técnicas apropiadas comprenden imputación múltiple bajo supuestos explícitos y análisis de sensibilidad para escenarios extremos.",
                            "Al combinar registros de distintas fuentes (hospitales, defunciones civiles y farmacias), el enlace de registros (record linkage) exige auditar tasas de falsas coincidencias y omisiones, especialmente en poblaciones sin identificador único nacional consistente. La pérdida diferencial de seguimiento —por ejemplo, muertes ocurridas fuera del hospital no vinculadas al registro nacional— sesga gravemente las curvas de supervivencia si no se documenta y corrige.",
                        ],
                    },
                    {
                        "titulo": "Falacia del tamaño muestral gigante, p-hacking y reproducibilidad",
                        "rotulos": [
                            "Paradoja del n enorme",
                            "p-hacking y HARKing",
                            "Efectos múltiples",
                            "Prerregistro y código",
                        ],
                        "puntos": [
                            "La paradoja del tamaño muestral gigante (big data paradox) establece que con cientos de miles o millones de registros casi cualquier diferencia trivial alcanza significancia estadística (p < 0.001), aunque sea clínicamente irrelevante o fruto puro del sesgo. Al leer estos trabajos debes priorizar la magnitud del efecto (reducción absoluta de riesgo, número necesario a tratar), su plausibilidad biológica y la congruencia con ensayos aleatorizados previos antes que mirar el número de ceros en el valor p.",
                            "La facilidad para explorar miles de variables en bases masivas favorece prácticas cuestionables como p-hacking (probar docenas de subgrupos, cortes o ajustes hasta hallar una p menor a 0.05) y HARKing (formular la hipótesis después de conocer los resultados). Cuando se prueban veinte comparaciones independientes sin corrección estadística por comparaciones múltiples, la probabilidad de fabricar al menos un falso positivo supera el 64 %.",
                            "Para frenar esta crisis de reproducibilidad, las mejores cohortes de RWE prerregistran su protocolo, plan estadístico y lista de análisis de sensibilidad en plataformas públicas (como OSF o ENCEnPP/EU PAS Register) antes de observar los desenlaces. Publicar el código analítico completo y las definiciones exactas de códigos CIE/LOINC/RxNorm permite que otros grupos independientes auditen y repliquen cada paso.",
                            "Como internista R4, cuando un hallazgo llamativo de un estudio de big data contradice de frente la biología conocida o múltiples ensayos aleatorizados bien ejecutados (por ejemplo, atribuir un 45 % de reducción de mortalidad total a un fármaco sin efecto en ensayos previos), debes activar escepticismo inmediato y buscar sistemáticamente sesgo de tiempo inmortal, confusión residual o usuario sano.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un estudio retrospectivo con 1.2 millones de pacientes reporta que el consumo de suplemento X se asocia con HR 0.96 (IC 95 % 0.94–0.98, p < 0.0001) para mortalidad cardiovascular. ¿Cómo lo interpretas críticamente?",
                            "respuesta": "Pese a la p < 0.0001 producida por la enorme muestra, el efecto relativo es minúsculo (4 %) y muy susceptible a confusión residual por usuario sano no medida (un pequeño E-value bastaría para anularlo). No justifica cambiar la práctica clínica sin respaldo de ensayos aleatorizados.",
                        },
                    },
                    {
                        "titulo": "Lectura crítica estructurada y estándares STROBE, RECORD y ROBINS-I",
                        "rotulos": [
                            "STROBE y RECORD",
                            "Dominios ROBINS-I",
                            "Consistencia externa",
                            "Traslación al paciente",
                        ],
                        "puntos": [
                            "Las guías de reporte garantizan transparencia mínima: STROBE orienta estudios observacionales en general (cohortes, casos y controles, transversales), mientras que RECORD extiende STROBE específicamente para estudios basados en datos rutinarios de salud (registros, ECE y bases administrativas), exigiendo listar todos los códigos usados para definir población, exposiciones y desenlaces, además de describir cómo se validó la calidad del enlace entre fuentes.",
                            "Para juzgar riesgo de sesgo en estudios no aleatorizados de intervenciones, la herramienta ROBINS-I de Cochrane audita siete dominios estructurados: confusión basal, selección de participantes (donde vive el tiempo inmortal), clasificación de intervenciones, desviaciones de la intervención prevista, datos faltantes, medición del desenlace y selección del resultado reportado. Un solo dominio con riesgo crítico compromete la validez causal de todo el estudio.",
                            "Un paso práctico indispensable consiste en triangular la evidencia (triangulation): comparar resultados de RWE con distintos diseños (por ejemplo, nuevo usuario con comparador activo frente a variable instrumental), distintas bases de datos de diferentes países y resultados de ensayos clínicos aleatorizados existentes. Si múltiples aproximaciones con diferentes estructuras de sesgo convergen hacia el mismo efecto, la confianza causal crece considerablemente.",
                            "Al llevar la evidencia basada en registros a tu paciente en piso, evalúa siempre aplicabilidad clínica: ¿coinciden los criterios de elegibilidad, el nivel socioeconómico, las comorbilidades y el estándar de cuidado del registro con tu hospital? La ciencia de datos en salud alcanza su máximo valor cuando ilumina vacíos reales de conocimiento y personaliza decisiones manteniendo intacto el rigor metodológico de la medicina basada en evidencia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Checklist de lectura crítica de estudios de big data y evidencia del mundo real (RWE)",
                    "columnas": ["Riesgo principal", "Pregunta de auditoría", "Solución metodológica esperada"],
                    "filas": [
                        ["Tiempo inmortal", "¿Elegibilidad, asignación y T0 ocurren juntos?", "Emulación de ensayo objetivo / análisis dependiente del tiempo"],
                        ["Confusión residual", "¿Los grupos iniciaron la misma indicación al mismo tiempo?", "Nuevo usuario + comparador activo + DAG + controles negativos"],
                        ["Paradoja big data", "¿Importa la magnitud absoluta o solo la p pequeña?", "Evaluar HR/IC, reducción absoluta, E-value y coherencia con ECA"],
                        ["Calidad del registro", "¿Se validaron los códigos y datos faltantes?", "Fenotipos validados, imputación múltiple y reporte RECORD"],
                    ],
                },
                "banderas_rojas": [
                    "Aceptar como causal una reducción masiva de mortalidad (30–50 %) en un estudio de registros que no alinea tiempo cero ni emula ensayo objetivo.",
                    "Confundir significancia estadística (p < 0.0001) en una muestra de cientos de miles de pacientes con relevancia clínica o ausencia de sesgo.",
                    "Ajustar modelos observacionales sin dibujar un DAG previo, introduciendo riesgo de sesgo por colisionador o ajuste de mediadores.",
                    "Omitir revisión de controles negativos, codificación validada y calidad del manejo de datos faltantes antes de aplicar resultados en Medicina Interna.",
                ],
                "perlas": [
                    "En big data, un tamaño muestral enorme jamás corrige el sesgo: solo vuelve extremadamente estrechos los intervalos de confianza alrededor de un error.",
                    "La emulación explícita de un ensayo objetivo (target trial) alineando elegibilidad, asignación y tiempo cero neutraliza el sesgo de tiempo inmortal.",
                    "El diseño de nuevo usuario con comparador activo combate simultáneamente el sesgo de usuario sano y la depleción de susceptibles.",
                    "Exige siempre controles negativos, valor E y reporte RECORD/ROBINS-I cuando leas un estudio basado en expedientes electrónicos o bases administrativas.",
                    "ECA y RWE no se excluyen: los ECA establecen causalidad interna limpia y la RWE aporta seguridad poscomercialización y validez externa en multimorbilidad.",
                ],
            },
            "guion": {
                "entrada": "En este cuarto tema aprenderás a leer y evaluar estudios de ciencia de datos y evidencia del mundo real (RWE) con rigor de R4, distinguiendo hallazgos genuinos de ilusiones estadísticas fabricadas por sesgos de registro.",
                "puentes": [
                    "Empecemos delimitando RWD, RWE y el papel complementario frente a los ensayos clínicos aleatorizados.",
                    "Ahora estudiaremos la emulación de ensayo objetivo y cómo detectar el sesgo de tiempo inmortal.",
                    "Revisemos la confusión por indicación, los DAG, puntajes de propensión, controles negativos y valor E.",
                    "Examinemos los desafíos ocultos de los datos rutinarios: fenotipos computables, codificación y datos faltantes.",
                    "Analicemos la paradoja del tamaño muestral gigante, el p-hacking y las reglas de reproducibilidad.",
                    "Cerraremos con las herramientas prácticas STROBE, RECORD y ROBINS-I para auditar estudios en tu pase de visita.",
                ],
                "cierre": "Cuando sabes alinear el tiempo cero, detectar confusión residual y triangular registros con ensayos clínicos, el big data pasa de ser ruido seductor a verdadera evidencia clínica útil.",
            },
            "tarjetas": [
                card("¿Qué diferencia a los datos del mundo real (RWD) de la evidencia del mundo real (RWE)?", "RWD son datos crudos rutinarios (ECE, registros, reclamaciones); RWE es la evidencia clínica obtenida mediante su análisis metodológicamente riguroso."),
                card("¿Qué ventaja central conserva el ensayo clínico aleatorizado (ECA) sobre cualquier estudio de big data?", "La aleatorización equilibra confusores conocidos y desconocidos, garantizando validez interna superior para inferencia causal."),
                card("¿En qué consiste la emulación de un ensayo objetivo (target trial emulation)?", "Definir el protocolo de un ECA hipotético (elegibilidad, asignación, tiempo cero, seguimiento y desenlace) y replicarlo rigurosamente en datos observacionales."),
                card("¿Qué es el sesgo de tiempo inmortal (immortal time bias)?", "Contar como 'tiempo protegido' el periodo inicial entre el ingreso y el inicio real del fármaco en pacientes que obligatoriamente sobrevivieron para recibirlo."),
                card("¿Qué dos sesgos mitiga principalmente el diseño de 'nuevo usuario con comparador activo'?", "Mitiga el sesgo de depleción de susceptibles (usuarios prevalentes) y reduce confusión por indicación/usuario sano al comparar dos tratamientos equivalentes."),
                card("¿Por qué se recomienda dibujar un grafo acíclico dirigido (DAG) antes de ajustar modelos observacionales?", "Para distinguir confusores verdaderos de mediadores (cuyo ajuste oculta el efecto) y colisionadores (cuyo ajuste fabrica sesgo espurio)."),
                card("¿Cuál es la limitación principal de los puntajes de propensión (PSM e IPTW)?", "Solo logran equilibrar variables confusoras que fueron efectivamente medidas en el registro; no eliminan la confusión residual no medida."),
                card("¿Qué función cumplen un desenlace de control negativo y el valor E (E-value) en RWE?", "El control negativo detecta sesgo residual (efecto donde no debe haberlo) y el E-value cuantifica la fuerza mínima de un confusor no medido para anular el hallazgo."),
                card("¿Qué es un fenotipo computable validado en estudios con expedientes electrónicos?", "Algoritmo reproducible que combina códigos, laboratorios y fármacos (verificado manualmente) para identificar con precisión una enfermedad en bases rutinarias."),
                card("¿En qué consiste la 'paradoja del big data' respecto al valor p?", "Con muestras masivas, diferencias mínimas o sesgos sistemáticos producen valores p <0.0001 e intervalos muy estrechos sin relevancia clínica ni causalidad."),
                card("¿Qué guía de reporte internacional extiende STROBE para estudios con datos rutinarios de salud?", "RECORD (REporting of studies Conducted using Observational Routinely-collected health Data)."),
                card("¿Qué siete dominios evalúa la herramienta ROBINS-I de Cochrane en estudios no aleatorizados de intervenciones?", "Confusión, selección de participantes, clasificación de intervenciones, desviaciones, datos faltantes, medición del desenlace y selección del resultado reportado."),
            ],
            "preguntas": [
                preg(
                    "Un estudio retrospectivo en 600,000 pacientes hospitalizados clasifica en el grupo 'tratado' a quienes recibieron anticoagulante oral en cualquier día posterior al alta, midiendo supervivencia desde el día de ingreso. Reporta una reducción de mortalidad de 48 %. ¿Qué sesgo explica fundamentalmente ese resultado?",
                    [
                        "Sesgo de tiempo inmortal por desalineación del tiempo cero y la asignación al tratamiento",
                        "Sesgo de Hawthorne de seguimiento",
                        "Efecto de techo en escalas visuales",
                        "Falta de potencia estadística por muestra pequeña",
                    ],
                    0,
                    "Quienes fallecieron antes de iniciar el fármaco fueron asignados al grupo no expuesto, regalando tiempo libre de evento al grupo tratado (tiempo inmortal).",
                ),
                preg(
                    "¿Cuál diseño observacional en farmacoepidemiología ofrece el mejor control estructural contra el sesgo de usuario sano y la depleción de susceptibles al comparar dos antidiabéticos?",
                    [
                        "Comparar usuarios prevalentes antiguos contra pacientes sin ningún fármaco",
                        "Diseño de nuevo usuario con comparador activo (ej. inicio de iSGLT2 vs iDPP-4 en el mismo estadio clínico)",
                        "Estudio transversal de una sola semana en consulta privada",
                        "Serie de casos sin grupo control",
                    ],
                    1,
                    "El diseño active-comparator, new-user alinea el inicio terapéutico y compara pacientes con indicaciones y pronóstico basales similares.",
                ),
                preg(
                    "Al revisar el análisis estadístico de un estudio de big data, notas que los autores ajustaron por una variable que es consecuencia directa tanto de la exposición como del desenlace (un colisionador). ¿Cuál es el efecto probable de este ajuste?",
                    [
                        "Aumenta la validez causal convirtiéndolo en ensayo aleatorizado",
                        "Introduce un sesgo artificial espurio que no existía en la asociación real",
                        "Corrige automáticamente los datos faltantes MNAR",
                        "Reduce a cero el sesgo de información",
                    ],
                    1,
                    "Ajustar por un colisionador abre un camino espúreo en el DAG (sesgo de Berkson/colisionador), distorsionando la estimación causal.",
                ),
                preg(
                    "Un registro observacional afirma que un suplemento reduce 28 % el riesgo de demencia, pero el mismo análisis muestra que también reduce 26 % las fracturas accidentales por colisión de vehículo en los primeros 3 meses (desenlace control negativo). ¿Qué concluyes?",
                    [
                        "Que el suplemento fortalece milagrosamente los huesos y evita accidentes viales",
                        "Que existe severa confusión residual (probable sesgo de usuario sano) que invalida la interpretación causal",
                        "Que el estudio debe publicarse de inmediato como guía terapéutica",
                        "Que los controles negativos carecen de utilidad epidemiológica",
                    ],
                    1,
                    "Una asociación casi idéntica con un desenlace biológicamente implausible demuestra confusión residual no controlada.",
                ),
                preg(
                    "¿Cuál afirmación respecto al emparejamiento por puntaje de propensión (PSM) en estudios de registros clínicos es CORRECTA?",
                    [
                        "Equilibra variables medidas y también todas las no medidas exactamente igual que la aleatorización",
                        "Equilibra únicamente los confusores medidos incluidos en el modelo; no puede eliminar confusión residual no medida",
                        "Elimina por completo el sesgo de tiempo inmortal aunque T0 esté mal alineado",
                        "Hace innecesario revisar las diferencias medias estandarizadas",
                    ],
                    1,
                    "Los puntajes de propensión no sustituyen la aleatorización ni corrigen confusores no medidos ni errores de diseño como tiempo inmortal.",
                ),
                preg(
                    "En una base de datos de hospitalización, los valores de lactato faltan en el 70 % de los ingresos porque los médicos solo lo solicitan en pacientes graves. Si el estudio aplica 'análisis de casos completos' descartando a quienes no tienen lactato, ¿qué ocurre?",
                    [
                        "Se obtiene la estimación más representativa de todo el hospital",
                        "Se induce sesgo de selección severo al tratarse de datos faltantes informativos (no aleatorios)",
                        "Se corrige el error de codificación de CIE-11",
                        "Se duplica automáticamente la especificidad del estudio",
                    ],
                    1,
                    "El faltante en clínica es informativo (MNAR/MAR): restringir a pacientes con lactato sobrerrepresenta gravedad clínica y sesga la cohorte.",
                ),
                preg(
                    "Un estudio con 2.4 millones de pacientes reporta que la dieta Z produce HR 0.97 (IC 95 % 0.96–0.98, p < 0.00001) en mortalidad por cualquier causa, con E-value de 1.21. ¿Qué evaluación crítica es más precisa?",
                    [
                        "El resultado es incontrovertible porque la p es menor a 0.00001",
                        "Aunque estadísticamente significativo por el enorme n, la magnitud es mínima y un confusor no medido muy débil (HR 1.21) bastaría para explicar toda la asociación",
                        "Un E-value de 1.21 demuestra causalidad definitiva",
                        "Indica que debe suspenderse toda investigación en nutrición",
                    ],
                    1,
                    "Es un ejemplo clásico de paradoja del big data: efecto trivial con altísima vulnerabilidad a confusión residual mínima.",
                ),
                preg(
                    "Al auditar un estudio observacional basado en bases administrativas nacionales y expedientes electrónicos, ¿qué combinación de herramientas guía tu reporte transparente y evaluación del riesgo de sesgo causal?",
                    [
                        "CONSORT y Jadad",
                        "RECORD (extensión de STROBE para datos rutinarios) y ROBINS-I",
                        "AGREE-II y CARE",
                        "QUADAS-2 únicamente",
                    ],
                    1,
                    "RECORD asegura transparencia específica en datos rutinarios (códigos, enlace y validación) y ROBINS-I evalúa rigor causal en 7 dominios.",
                ),
            ],
            "caso": {
                "titulo": "Club de revistas R4: desmontando un estudio de big data",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante el club de revistas, un residente propone prescribir sistemáticamente un fármaco X en piso basándose en un estudio retrospectivo de 420,000 expedientes que muestra HR 0.56 (IC 95 % 0.52–0.60, p < 0.0001) para mortalidad hospitalaria. Un metaanálisis previo de tres ECA había encontrado HR 0.96 (IC 95 % 0.88–1.05). ¿Cuál es tu primer paso analítico?",
                        "opciones": [
                            {"t": "Aceptar el estudio de big data sobre los ECA porque 420,000 pacientes siempre superan a tres ensayos de 3,000 pacientes", "ok": False, "ir": "n1", "fb": "Caíste en la paradoja del big data: una muestra enorme no corrige sesgos de diseño ni confusión residual."},
                            {"t": "Inspeccionar primero si se alinearon elegibilidad, asignación y tiempo cero (emulación de ensayo objetivo) buscando sesgo de tiempo inmortal y confusión por indicación", "ok": True, "ir": "n2", "fb": "Análisis metodológico certero: una discrepancia tan enorme frente a ECA exige auditar inmediatamente el diseño temporal."},
                            {"t": "Ignorar ambos estudios y prescribir según intuición personal", "ok": False, "ir": "n1", "fb": "No corresponde a la medicina basada en evidencia."},
                        ],
                    },
                    "n2": {
                        "texto": "Al revisar la sección de Métodos confirmas que el estudio asignó como 'usuarios de fármaco X' a cualquiera que lo recibiera antes del egreso, pero contó la mortalidad desde el minuto cero del ingreso; además, usó un grupo comparador 'sin fármaco'. ¿Qué concluyes?",
                        "opciones": [
                            {"t": "Que la metodología es sólida porque al menos tiene muchos pacientes y valor p diminuto", "ok": False, "ir": "n2", "fb": "Incorrecto: el sesgo de tiempo inmortal infla falsamente la supervivencia sin importar el tamaño muestral."},
                            {"t": "Que existe un sesgo crítico de tiempo inmortal combinado con confusión por indicación (dominio crítico en ROBINS-I) que invalida el efecto causal reportado", "ok": True, "ir": "n3", "fb": "Diagnóstico exacto: los métodos del estudio no resisten auditoría bajo emulación de ensayo objetivo ni ROBINS-I."},
                            {"t": "Que basta agregar un gráfico de barras en color para publicarlo en una guía clínica", "ok": False, "ir": "n2", "fb": "Totalmente erróneo."},
                        ],
                    },
                    "n3": {
                        "texto": "Tu residente pregunta entonces cómo diseñaría correctamente un estudio con esos mismos registros para aportar RWE útil. ¿Qué recomendación le das?",
                        "opciones": [
                            {"t": "Aplicar emulación de ensayo objetivo con nuevo usuario y comparador activo, dibujar un DAG previo, usar IPTW/clonación-censura, validar fenotipos, incluir controles negativos y reportar según RECORD", "ok": True, "ir": "fin", "fb": "Diseño de investigación de alto nivel listo para generar evidencia del mundo real robusta y reproducible."},
                            {"t": "Eliminar al azar a la mitad de los fallecidos del grupo tratado hasta que cuadre con los ECA", "ok": False, "ir": "n3", "fb": "Eso constituiría fraude científico inaceptable."},
                            {"t": "Probar 50 subgrupos distintos hasta encontrar una p < 0.05 y reportar solo ese hallazgo", "ok": False, "ir": "n3", "fb": "Eso es p-hacking y destruye la reproducibilidad científica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Club de revistas resuelto con maestría. Desarmaste un sesgo de tiempo inmortal escondido tras 420,000 registros y trazaste la arquitectura real de un estudio RWE confiable.",
                    },
                },
            },
            "guias": [
                {"nombre": "BMJ — Target Trial Emulation: A Framework for Causal Inference From Big Data (Hernán MA, Robins JM)", "anio": 2022, "url": "https://www.bmj.com/content/379/bmj-2022-070632"},
                {"nombre": "PLOS Medicine — RECORD Statement for Studies Using Routinely-Collected Health Data", "anio": 2015, "url": "https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1001885"},
                {"nombre": "Cochrane — ROBINS-I Tool for Assessing Risk of Bias in Non-Randomised Studies of Interventions", "anio": 2016, "url": "https://www.bmj.com/content/355/bmj.i4919"},
                {"nombre": "FDA — Real-World Evidence Program Framework", "anio": 2024, "url": "https://www.fda.gov/science-research/science-and-research-special-topics/real-world-evidence"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b3-comunicacion-digital-desinformacion",
            "numero": 5,
            "anio": "R4",
            "bloque": 3,
            "titulo": "Comunicación digital y combate a la desinformación médica",
            "subtitulo": "Gestión de infodemia, educación al paciente basada en evidencia (teach-back, prebunking y debunking), evaluación de fuentes digitales y ética profesional en redes sociales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Anatomía de la infodemia, técnicas de prebunking y debunking, educación digital con teach-back, evaluación DISCERN y ética médica en redes",
            "preguntaInicial": "Un paciente de 56 años con insuficiencia renal crónica estadio 4 anuncia en consulta que suspenderá sus inhibidores de SGLT2 e insulina porque un video viral promete 'curar los riñones en 21 días' con un suplemento alcalino; además, un residente pregunta si puede publicar el caso clínico en redes educativas: ¿cómo respondes con empatía basada en evidencia y rigor ético?",
            "resumen": {
                "intro": "En la práctica moderna de la Medicina Interna, el consultorio dejó de ser el único espacio donde se forman las creencias de salud: antes de sentarse frente a ti, la mayoría de los pacientes ya consultó buscadores, videos cortos, grupos de mensajería o asistentes generativos cargados tanto de recursos útiles como de desinformación comercial o ideológica. Combatir la infodemia requiere habilidades clínicas precisas —comunicación empática sin paternalismo, inoculación preventiva (prebunking), refutación estructurada (debunking), prescripción de fuentes confiables y una conducta ética irreprochable en entornos digitales— que hoy definen el profesionalismo del internista R4.",
                "secciones": [
                    {
                        "titulo": "Anatomía de la infodemia, algoritmos y vulnerabilidad cognitiva",
                        "rotulos": [
                            "Mis- vs desinformación",
                            "Amplificación algorítmica",
                            "Sesgos del receptor",
                            "Impacto clínico real",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b3-svg-comunicacion-digital",
                            "Estrategias de diagnóstico de infodemia, prebunking/debunking, educación digital y ética profesional en redes.",
                        ),
                        "puntos": [
                            "La Organización Mundial de la Salud define la infodemia como una sobreabundancia de información —tanto precisa como falsa— que dificulta encontrar fuentes fiables cuando se necesitan. Conviene distinguir entre información errónea (misinformation, difundida sin intención de engañar), desinformación deliberada (disinformation, creada con ánimo de lucro, fraude o manipulación) y malinformación (hechos reales descontextualizados para provocar daño). Identificar la motivación ayuda a calibrar la estrategia educativa.",
                            "Las plataformas digitales priorizan contenidos que maximizan permanencia e interacción emocional: indignación, miedo, promesas milagrosas y testimonios anecdóticos dramáticos se viralizan mucho más rápido que los mensajes científicos matizados que explican incertidumbre, riesgos absolutos o seguimiento a largo plazo. Las cámaras de eco refuerzan continuamente las mismas creencias cerrando el contacto del paciente con perspectivas clínicas basadas en evidencia.",
                            "Desde la psicología cognitiva, las personas no aceptan mitos médicos simplemente por falta de inteligencia, sino por sesgos universales: sesgo de confirmación (creer lo que alivia miedos o confirma preferencias previas), efecto de verdad ilusoria (confundir repetición frecuente con exactitud), heurístico de disponibilidad (dar enorme peso al testimonio emocional del 'primo que se curó') y efecto de falsa equivalencia al otorgar igual credibilidad a un opinador viral que a un consenso científico.",
                            "Las consecuencias clínicas de la infodemia son tangibles y letales en Medicina Interna: abandono de insulina o antihipertensivos por suplementos 'naturales', toxicidad hepática o renal aguda por herbolaria no regulada, retraso en diagnóstico oncológico, rechazo a vacunación en inmunocomprometidos y uso inapropiado de antibióticos o antiparasitarios promovidos sin evidencia.",
                        ],
                    },
                    {
                        "titulo": "Entrevista empática y técnicas de prebunking y debunking en consulta",
                        "rotulos": [
                            "Indagación sin burla",
                            "Inoculación (prebunking)",
                            "Secuencia debunking",
                            "Respeto y autonomía",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-rwe-ciencia-datos-desinformacion",
                            "Integración de evidencia científica sólida con estrategias de prebunking, debunking y comunicación clínica ética.",
                        ),
                        "puntos": [
                            "El error comunicativo más destructivo frente a un paciente que trae un mito digital es la burla, el tono condescendiente o la confrontación agresiva. Estas reacciones activan reactancia psicológica y fortalecen el vínculo defensivo con la fuente falsa. La entrevista motivacional propone primero pedir permiso, validar la preocupación legítima detrás de la pregunta ('entiendo que quieras evitar la diálisis y busques opciones') y explorar qué espera lograr con esa terapia alternativa.",
                            "El prebunking o inoculación psicológica actúa de manera preventiva antes de que el paciente sea expuesto al engaño: consiste en advertir brevemente sobre las tácticas habituales de manipulación digital (promesas de 'cura total rápida', ataques a 'la conspiración médica', testimonios sin ensayos ni seguridad o lenguaje falsamente técnico) para fortalecer su inmunidad crítica al navegar por Internet.",
                            "Cuando el mito ya arraigó, la refutación estructurada (debunking) basada en evidencia cognitiva sigue cuatro pasos precisos: 1) exponer primero el hecho científico verdadero de forma clara y memorable; 2) advertir explícitamente que el mito que viene es incorrecto (evitando repetirlo innecesariamente al inicio); 3) explicar la falacia o mecanismo engañoso que explica por qué el mito suena plausible; y 4) cerrar reforzando nuevamente el hecho correcto y el plan seguro acordado.",
                            "Incluso tras explicar riesgos con claridad, la autonomía del paciente adulto competente exige respetar un diálogo continuo: si aún duda, ofrece una revisión de seguimiento breve, separa con claridad qué es seguro mantener, qué presenta toxicidad comprobada (como suspender insulina o tomar compuestos con metales pesados o esteroides ocultos) y mantén la puerta clínica abierta para no empujarlo hacia charlatanes clandestinos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con diabetes afirma que un influencer mostró 'pruebas' de que el vinagre de manzana y suspender metformina regenera el páncreas. Redacta una respuesta breve aplicando el esquema de 4 pasos de debunking sin activar reactancia.",
                            "respuesta": "1) Hecho: 'La metformina y los hábitos de vida son las herramientas probadas que protegen tus riñones, corazón y visión.' 2) Advertencia: 'El video que viste no es exacto: el vinagre no regenera el páncreas.' 3) Explicación: 'Usa testimonios individuales y omite ensayos controlados; si bien puede bajar mínimamente la glucosa tras comer, suspender metformina deja tu cuerpo desprotegido.' 4) Cierre: 'Sigamos con metformina y acordemos metas claras en tu próximo control.'",
                        },
                    },
                    {
                        "titulo": "Educación al paciente basada en evidencia: lenguaje claro, riesgos y teach-back",
                        "rotulos": [
                            "Lenguaje sencillo",
                            "Riesgo absoluto vs relativo",
                            "Técnica teach-back",
                            "Toma compartida",
                        ],
                        "puntos": [
                            "La alfabetización en salud digital (eHealth literacy) suele sobreestimarse en consulta: incluso personas con grado universitario tienen dificultades para comprender términos técnicos bajo estrés diagnóstico. Comunicar en lenguaje claro (plain language) implica estructurar un máximo de tres mensajes clave por consulta, usar oraciones breves, evitar jerga innecesaria y complementar la explicación verbal con infografías visuales concisas o resúmenes digitales accesibles desde el teléfono.",
                            "Tanto pacientes como medios de comunicación se confunden fácilmente con reducciones relativas de riesgo magnificadas en titulares. Para educar honestamente emplea siempre frecuencias naturales y riesgos absolutos con el mismo denominador: en lugar de decir 'este fármaco reduce 50 % el riesgo de infarto', explica 'de cada 100 pacientes como tú, 4 tendrían un infarto sin el medicamento y 2 con el medicamento' (NNT = 50), equilibrándolo con la probabilidad real de efectos adversos.",
                            "La técnica de verificación de comprensión (teach-back) sustituye la pregunta inútil '¿quedó claro?' —que casi todos contestan 'sí' por cortesía— por una invitación respetuosa centrada en el médico: 'Quiero asegurarme de haberte explicado bien; si tuvieras que contarle a tu familia cómo ajustarás tu insulina y cuándo acudirías a urgencias, ¿qué les dirías?'. Permite corregir malentendidos inmediatos antes del alta hospitalaria.",
                            "La toma de decisiones compartida integra la mejor evidencia disponible con los objetivos, valores culturales y realidad económica del paciente. Recetar digitalmente información de alta calidad —enlaces verificados de sociedades médicas, folletos descargables o videos breves institucionales— desplaza el vacío informativo que de otro modo llenan rápidamente los algoritmos comerciales.",
                        ],
                    },
                    {
                        "titulo": "Evaluación crítica de fuentes digitales de salud e inteligencia artificial para pacientes",
                        "rotulos": [
                            "Instrumento DISCERN",
                            "Criterios CRAAP/OMS",
                            "Banderas rojas web",
                            "Chatbots de pacientes",
                        ],
                        "puntos": [
                            "En lugar de prohibir inútilmente que los pacientes busquen en Internet, el internista enseña a filtrar calidad mediante herramientas validadas como DISCERN (orientada a evaluar información sobre opciones terapéuticas: ¿cita fuentes?, ¿explica beneficios, riesgos e incertidumbre?, ¿menciona qué pasa sin tratamiento?) o los criterios prácticos de autoría, fecha de actualización, transparencia editorial y propósito comercial.",
                            "Resulta útil compartir una lista breve de señales de alarma frente a sitios o cuentas dudosas: uso de testimonios emocionales como única prueba, promesas absolutas de cura rápida para múltiples enfermedades distintas, venta directa del producto 'milagro' promocionado, ausencia de referencias revisadas por pares o autor sin credenciales médicas verificables, y narrativa conspirativa que acusa a toda la comunidad científica de ocultar curas.",
                            "Cada vez más pacientes llegan a consulta con recomendaciones generadas por chatbots públicos de inteligencia artificial. Aunque pueden ayudar a redactar preguntas ordenadas o traducir términos médicos complejos, suelen omitir contexto clínico crítico, mezclar guías de otros países o inventar referencias plausibles. El médico debe valorar la iniciativa del paciente de informarse, contrastar juntos la respuesta generada con guías actualizadas y advertir contra introducir datos personales sensibles en plataformas abiertas.",
                            "Al curar o recomendar páginas institucionales (como OMS, OPS, CDC, NIH MedlinePlus o guías para pacientes de sociedades de Medicina Interna y cardiología), el equipo clínico actúa como filtro activo de calidad. Además, adaptar esos recursos al idioma local, contexto cultural y nivel de lectura garantiza que la educación basada en evidencia sea verdaderamente accionable en México.",
                        ],
                    },
                    {
                        "titulo": "Ética profesional en redes sociales, confidencialidad y conflictos de interés",
                        "rotulos": [
                            "Privacidad y desidentificación",
                            "Declaración de conflictos",
                            "Fronteras profesionales",
                            "No prescripción pública",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b3-svg-comunicacion-digital",
                            "Marco ético para la presencia digital del internista: privacidad reforzada, conflictos de interés y límites en redes.",
                        ),
                        "puntos": [
                            "El secreto profesional no se diluye en Internet: los códigos éticos internacionales (AMA, ACP) prohíben publicar fotografías, trazos o casos clínicos que permitan identificar directa o indirectamente al paciente. Quitar el nombre no basta; combinaciones específicas de edad, fecha de ingreso, hospital, tatuajes, ocupación o enfermedad rara facilitan reidentificación inmediata por familiares o prensa. Para difusión educativa formal se exige desidentificación estricta y, preferentemente, consentimiento informado expreso por escrito.",
                            "La credibilidad del médico divulgador reposa en su independencia científica y transparencia financiera: todo vínculo comercial, patrocinio de industria farmacéutica, recepción de honorarios o venta de suplementos/cursos relacionados debe declararse de forma visible y clara en el perfil o publicación. Promocionar productos sin evidencia clínica utilizando la bata blanca y la cédula profesional vulnera gravemente la ética médica y erosiona la confianza pública.",
                            "Mantener límites profesionales saludables exige separar cuentas personales de perfiles académicos o de divulgación, evitar aceptar solicitudes de amistad o discusiones clínicas íntimas con pacientes en espacios informales públicos y abstenerse de comentarios impulsivos, insultos o difamación hacia colegas o pacientes. Toda publicación digital es potencialmente permanente, indexable y susceptible de escrutinio por instituciones, comités de ética y tribunales.",
                            "Finalmente, ninguna interacción en redes sociales sustituye la relación clínica formal: está éticamente desaconsejado emitir diagnósticos definitivos o prescripciones personalizadas en comentarios públicos o mensajes directos sin historia clínica completa, verificación de identidad ni integración al expediente (NOM-004). La respuesta ética orienta con información educativa general y dirige oportunamente a valoración médica presencial o teleconsulta regulada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un residente toma una foto en piso de una lesión cutánea poco común en un varón de 31 años (tapando los ojos y el nombre) y pregunta si puede subirla hoy a su cuenta educativa pública mencionando la ciudad y el turno de guardia. ¿Qué le indicas?",
                            "respuesta": "Que NO la publique: ocultar ojos y nombre es insuficiente cuando enfermedad rara + ciudad + fecha/turno permiten reidentificación (viola ética profesional y LFPDPPP). Solo podría utilizarse con fines educativos mediante consentimiento informado escrito expreso del paciente, desidentificación exhaustiva y autorización institucional.",
                        },
                    },
                    {
                        "titulo": "Estrategias de divulgación científica institucional y escucha social",
                        "rotulos": [
                            "Voz científica activa",
                            "Escucha social ética",
                            "Alianzas comunitarias",
                            "Métricas de impacto",
                        ],
                        "puntos": [
                            "Cuando los profesionales de la salud se retiran del entorno digital por temor a la hostilidad, dejan el espacio abierto a vendedores de desinformación. Los departamentos de Medicina Interna pueden construir presencia digital rigurosa mediante cápsulas breves en lenguaje claro sobre prevención cardiovascular, vacunación, adherencia terapéutica y signos de alarma, respaldadas por revisión editorial interna y fechas visibles de actualización.",
                            "La escucha social (social listening) consiste en monitorizar preguntas recurrentes, rumores y dudas emergentes de la comunidad en foros o líneas institucionales para anticipar campañas educativas pertinentes antes de que el mito escale. A diferencia de la vigilancia intrusiva individual, se enfoca en tendencias temáticas agregadas y anónimas que orientan prioridades reales de salud pública.",
                            "Los mensajes científicos alcanzan mayor penetración cuando se co-diseñan con líderes comunitarios, asociaciones de pacientes, enfermería y educadores en salud confiables. Un mensaje epidemiológico correcto pero desconectado de la cultura y economía local suele fracasar frente a un testimonio emotivo en lengua propia.",
                            "Evaluar una estrategia de educación digital exige mirar más allá de 'me gusta' o visualizaciones superficiales: importan la tasa de comprensión verificada, la reducción de dudas frecuentes en urgencias, el incremento real en vacunación o tamizaje y la disminución de suspensiones terapéuticas motivadas por mitos virales. Educar con evidencia es también una intervención terapéutica de alto impacto poblacional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía práctica de comunicación digital y respuesta a desinformación médica",
                    "columnas": ["Situación", "Herramienta recomendada", "Conducta a evitar"],
                    "filas": [
                        ["Mito viral arraigado", "Secuencia debunking (hecho -> mito -> falacia -> hecho)", "Burlarse, regañar o repetir primero el mito sin contexto"],
                        ["Prevención en consulta", "Prebunking (inocular sobre tácticas de manipulación)", "Prohibir usar Internet sin ofrecer alternativas seguras"],
                        ["Explicar riesgos terapéuticos", "Frecuencias naturales y riesgo absoluto + teach-back", "Citar solo reducción relativa o preguntar '¿entendido?'"],
                        ["Publicar caso educativo", "Consentimiento escrito + desidentificación total + COI", "Subir fotos con metadatos/contexto raro sin permiso"],
                    ],
                },
                "banderas_rojas": [
                    "Ridiculizar o reprender al paciente por seguir consejos de redes sociales, provocando reactancia psicológica y abandono del seguimiento médico.",
                    "Publicar fotografías clínicas, trazos o casos raros en redes sociales eliminando solo el nombre sin consentimiento escrito ni desidentificación real.",
                    "Emitir diagnósticos definitivos o prescripciones individualizadas en comentarios públicos o mensajes privados de redes sociales sin expediente clínico.",
                    "Recomendar suplementos, tratamientos o cursos propios usando credenciales médicas sin evidencia científica ni declaración transparente de conflictos de interés.",
                ],
                "perlas": [
                    "La secuencia de debunking más efectiva es: hecho verdadero -> advertencia sobre el mito -> explicación de la falacia -> cierre con el hecho correcto.",
                    "Usa siempre riesgo absoluto con frecuencias naturales ('2 de cada 100 frente a 4 de cada 100') y verifica comprensión mediante teach-back.",
                    "Quitar el nombre no anonimiza un caso clínico: la combinación de edad, fecha, ciudad, hospital y patología rara permite reidentificación rápida.",
                    "El prebunking inocula al paciente frente a tácticas clásicas de manipulación antes de que encuentre videos virales o promesas milagrosas.",
                    "La ética profesional en redes exige separación de roles, declaración clara de conflictos de interés y abstenerse de diagnosticar en público sin historia clínica.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 3 de Medicina Interna R4 abordando un desafío cotidiano indispensable: comunicarnos con rigor y empatía en el ecosistema digital, combatir la desinformación con ciencia cognitiva y sostener una ética intachable en redes sociales.",
                "puentes": [
                    "Empecemos comprendiendo qué impulsa la infodemia, los algoritmos emocionales y nuestros propios sesgos cognitivos.",
                    "Ahora practicaremos la entrevista empática y las secuencias exactas de prebunking y debunking en consulta.",
                    "Revisemos cómo traducir evidencia compleja en lenguaje claro, riesgos absolutos y técnica teach-back.",
                    "Aprenderemos a enseñar a los pacientes a filtrar sitios web y chatbots de IA usando herramientas como DISCERN.",
                    "Fijaremos los límites éticos irrenunciables en redes sociales: privacidad, conflictos de interés y no prescripción.",
                    "Cerraremos con la importancia de la divulgación científica institucional y las métricas reales de impacto educativo.",
                ],
                "cierre": "La desinformación se combate con mejor ciencia, mejor comunicación y mayor presencia ética: cuando combinas empatía, evidencia y profesionalismo digital, multiplicas la salud de toda tu comunidad.",
            },
            "tarjetas": [
                card("¿Cómo diferencia la OMS entre información errónea (misinformation), desinformación (disinformation) y malinformación?", "Misinformation es falsa sin intención de dañar; disinformation es falsa con intención deliberada de engañar o lucrar; malinformación usa hechos reales fuera de contexto para causar daño."),
                card("¿Qué es el 'efecto de verdad ilusoria' en el consumo de noticias médicas digitales?", "El sesgo cognitivo por el cual la exposición repetida a una afirmación hace que se perciba más verdadera, independientemente de su validez científica."),
                card("¿En qué consiste el 'prebunking' o inoculación psicológica contra la desinformación médica?", "Advertir preventivamente al paciente sobre tácticas típicas de manipulación (promesas milagrosas, testimonios sin control, conspiración) antes de que encuentre el mito."),
                card("¿Cuáles son los cuatro pasos ordenados de una refutación efectiva (debunking)?", "1) Hecho verdadero primero; 2) advertencia explícita del mito; 3) explicación de la falacia o truco engañoso; 4) cierre reforzando el hecho correcto."),
                card("¿Por qué el tono burlón o agresivo fracasa al corregir un mito de salud en consulta?", "Activa reactancia psicológica, pone a la defensiva al paciente, rompe la alianza terapéutica y refuerza el apego a la fuente falsa."),
                card("¿Cómo se aplica correctamente la técnica de verificación 'teach-back'?", "Invitar al paciente (sin culparlo) a explicar con sus propias palabras qué entendió del plan y signos de alarma para confirmar comprensión real."),
                card("¿Por qué conviene explicar riesgos terapéuticos en frecuencias naturales absolutas en vez de solo reducción relativa?", "Porque las reducciones relativas magnifican la percepción del beneficio; las frecuencias naturales con el mismo denominador permiten evaluar balance beneficio-riesgo honestamente."),
                card("¿Qué evalúa el instrumento validado DISCERN aplicado a información digital de salud?", "La calidad de información sobre opciones terapéuticas: citación de fuentes, balance de beneficios/riesgos, incertidumbre e impacto sobre calidad de vida."),
                card("¿Por qué suprimir únicamente el nombre y apellidos NO garantiza la desidentificación de un caso publicado en redes?", "Porque la combinación de edad, fecha, ciudad, hospital, tatuajes o enfermedad poco común permite reidentificación rápida del paciente (cuasi-identificadores)."),
                card("¿Qué obligación ética aplica a un médico divulgador que recibe patrocinios de la industria farmacéutica o vende suplementos?", "Declarar visible y transparentemente todos sus conflictos de interés y abstenerse de respaldar productos sin evidencia científica usando su autoridad médica."),
                card("¿Por qué no debe emitirse un diagnóstico definitivo ni prescribir tratamientos en comentarios públicos de redes sociales?", "Porque carece de historia clínica completa, exploración, verificación de identidad, continuidad y registro legal obligatorio en expediente (NOM-004)."),
                card("¿Qué es la escucha social (social listening) aplicada por departamentos de Medicina Interna?", "Monitorizar tendencias agregadas y anónimas de dudas o rumores comunitarios para diseñar campañas educativas oportunas antes de que escale un mito."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 59 años con hipertensión controlada anuncia que suspenderá losartán porque un creador viral asegura que 'el ajo negro cura la hipertensión y los médicos ocultan la cura'. ¿Cuál es el primer paso comunicativo correcto?",
                    [
                        "Regañarlo con dureza por creer tonterías de Internet y negarle nueva cita",
                        "Validar sin burla su deseo de cuidar su salud, pedir permiso para compartir evidencia y aplicar la secuencia de debunking (hecho -> advertencia -> falacia -> hecho)",
                        "Aceptar suspender losartán sin seguimiento para respetar su autonomía",
                        "Compartir en redes una burla sobre el paciente para educar a otros",
                    ],
                    1,
                    "La empatía sin reactancia abre el diálogo y permite que la refutación estructurada (debunking) corrija el mito preservando la alianza terapéutica.",
                ),
                preg(
                    "¿Cuál de las siguientes secuencias aplica correctamente el modelo cognitivo de refutación (debunking) ante el mito viral de que 'las estatinas causan demencia inevitablemente'?",
                    [
                        "Repetir tres veces 'las estatinas causan demencia' como titular y terminar sin conclusión",
                        "Iniciar con el hecho ('las estatinas reducen infartos e ictus sin evidencia de causar demencia en ensayos'), advertir el mito, explicar la falacia de confundir reportes anecdóticos con causalidad y reafirmar el hecho protector",
                        "Decir 'el médico aquí soy yo y no voy a discutir lo que leíste'",
                        "Enviar únicamente un archivo PDF técnico en inglés de 60 páginas",
                    ],
                    1,
                    "Presentar el hecho correcto antes y después, explicar por qué el mito engaña y evitar reforzarlo innecesariamente maximiza la retención del mensaje verdadero.",
                ),
                preg(
                    "Al explicarle a un paciente de 65 años el beneficio de un fármaco para prevención secundaria cardiovascular que reduce eventos del 10 % al 8 % en 5 años (RRR 20 %, RRA 2 %), ¿qué formulación respeta mejor la educación basada en evidencia?",
                    [
                        "'Este medicamento elimina un quinto de todos los problemas del corazón'",
                        "'De cada 100 pacientes como tú, 10 tendrían un evento sin el fármaco y 8 con el fármaco en 5 años (evita 2 eventos de cada 100), con estos efectos adversos posibles'",
                        "'Tómalo y ya; los porcentajes solo confunden a los pacientes'",
                        "'Te garantiza al 100 % que no te dará un infarto'",
                    ],
                    1,
                    "Las frecuencias naturales con el mismo denominador comunican honestamente el beneficio absoluto y facilitan la toma compartida de decisiones.",
                ),
                preg(
                    "Tras explicar un nuevo esquema de insulina y signos de hipoglucemia al egreso, ¿cuál frase implementa correctamente la técnica teach-back?",
                    [
                        "'¿Entendió todo perfectamente, verdad?'",
                        "'¿Tiene alguna duda o ya podemos firmar el alta?'",
                        "'Para estar seguro de que me expliqué bien, ¿me podría contar con sus palabras cuántas unidades se pondrá en la noche y qué haría si siente sudoración y temblor?'",
                        "'Lea el instructivo en casa si se le olvida algo'",
                    ],
                    2,
                    "Teach-back evalúa comprensión real transfiriendo la responsabilidad de claridad al médico y permitiendo corregir errores antes del egreso.",
                ),
                preg(
                    "Un colega sube a una red social pública la radiografía y foto de una lesión dermatológica rarísima de un paciente ingresado hoy en tu hospital, recortando únicamente el nombre pero dejando fecha, ciudad y descripción exacta de su profesión. ¿Qué evaluación ética corresponde?",
                    [
                        "Es perfectamente ético porque no aparece el nombre completo",
                        "Viola la confidencialidad médica y privacidad: los cuasi-identificadores permiten reidentificar al paciente sin consentimiento escrito ni desidentificación real",
                        "Solo sería falta si el paciente paga consulta privada",
                        "Está avalado por las guías ACP y AMA siempre que gane seguidores educativos",
                    ],
                    1,
                    "Los estándares éticos y la LFPDPPP prohíben publicar datos con riesgo de reidentificación indirecta sin consentimiento informado expreso escrito.",
                ),
                preg(
                    "Una paciente consulta a un chatbot público de IA sobre su diagnóstico de lupus y te muestra la respuesta en consulta. ¿Cuál es la conducta clínica más adecuada?",
                    [
                        "Prohibirle volver a usar Internet bajo amenaza de darla de baja",
                        "Valorar su interés por aprender, revisar juntos la exactitud frente a guías vigentes, corregir posibles alucinaciones y advertirle no ingresar datos personales identificables en chats públicos",
                        "Aceptar la respuesta del chatbot sin leerla para ahorrar tiempo",
                        "Subir tú mismo sus laboratorios completos con nombre al mismo chatbot",
                    ],
                    1,
                    "Acompañar críticamente el uso de IA del paciente fortalece la alfabetización digital, corrige errores y protege su privacidad.",
                ),
                preg(
                    "Al utilizar la herramienta DISCERN para enseñar a tus pacientes a evaluar una página web sobre tratamientos para osteoartritis, ¿cuál criterio representa una señal de ALTA calidad informativa?",
                    [
                        "Promete curar la enfermedad definitivamente en 10 días con un único testimonio",
                        "Cita fuentes verificables, declara fechas de actualización, equilibra beneficios y riesgos (incluyendo no tratar) y reconoce áreas de incertidumbre",
                        "Solo vende directamente un suplemento exclusivo con descuento limitado",
                        "Oculta quién escribió el artículo para 'protegerlo de la industria'",
                    ],
                    1,
                    "Transparencia editorial, fuentes claras, balance beneficio-riesgo y honestidad sobre incertidumbre distinguen fuentes confiables de fraude.",
                ),
                preg(
                    "A través de comentarios públicos en redes sociales, una usuaria desconocida te envía sus cifras de presión y te pide que le ajustes hoy mismo la dosis de amlodipino. ¿Cuál es la conducta ética y legal correcta?",
                    [
                        "Indicarle duplicar la dosis en el comentario público para ayudar rápido",
                        "Pedirle que suba foto de sus recetas y laboratorios con nombre en el hilo público",
                        "Declinar prescribir o ajustar dosis en redes sociales sin evaluación formal, ofrecer únicamente orientación general sobre signos de alarma y remitirla a consulta presencial o teleconsulta regulada",
                        "Enviar una receta electrónica en imagen sin abrir expediente clínico",
                    ],
                    2,
                    "No debe prescribirse sin relación médico-paciente formal, historia clínica ni expediente; orientar a canales regulados protege al paciente y cumple ética/NOM-004.",
                ),
            ],
            "caso": {
                "titulo": "Consultorio y redes: desinformación renal y ética digital",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un varón de 56 años con diabetes tipo 2 y ERC estadio 3b con albuminuria anuncia en tu consulta que suspenderá dapagliflozina y losartán porque un video viral de un 'especialista en nutrición celular' promete limpiar los riñones en 21 días con un suplemento alcalino. ¿Cuál es tu respuesta inicial?",
                        "opciones": [
                            {"t": "Decirle con sarcasmo que si quiere acabar en hemodiálisis puede seguir haciendo caso a charlatanes en Internet", "ok": False, "ir": "n1", "fb": "Activa reactancia psicológica y probablemente lo empuje a abandonar la consulta sin escucharte."},
                            {"t": "Validar empáticamente su preocupación por proteger sus riñones, pedir permiso para contrastar la información y aplicar debunking estructurado (hecho -> mito -> falacia -> hecho)", "ok": True, "ir": "n2", "fb": "Abordaje empático y basado en evidencia cognitiva que mantiene abierta la alianza terapéutica."},
                            {"t": "Aceptar que cambie sus medicamentos por el suplemento alcalino durante 3 meses sin controles", "ok": False, "ir": "n1", "fb": "Riesgo grave de progresión acelerada de enfermedad renal, descontrol glucémico e incluso toxicidad por suplemento no regulado."},
                        ],
                    },
                    "n2": {
                        "texto": "El paciente pregunta con sinceridad cómo saber cuánto realmente ayudan los fármacos y cómo identificar videos engañosos en el futuro. ¿Qué combinación de herramientas aplicas?",
                        "opciones": [
                            {"t": "Explicar el beneficio en frecuencias naturales absolutas, usar teach-back para verificar su plan y hacer prebunking sobre banderas rojas (cura rápida, venta directa, ausencia de estudios) entregando fuentes confiables", "ok": True, "ir": "n3", "fb": "Educación digital integral: honesta, verificable y protectora frente a futuros engaños."},
                            {"t": "Citar solo 'reducción relativa del 39 %' y prohibirle abrir cualquier red social", "ok": False, "ir": "n2", "fb": "Las cifras relativas aisladas confunden y la prohibición absoluta rara vez funciona."},
                            {"t": "Terminar preguntando '¿quedó claro?' y darle un papel en blanco", "ok": False, "ir": "n2", "fb": "Pregunta cerrada ineficaz que no verifica comprensión real."},
                        ],
                    },
                    "n3": {
                        "texto": "Al terminar la consulta, tu residente R2 propone grabar un video educativo en su perfil público contando este caso 'sin decir el nombre', mencionando que es el único hombre de 56 años del pueblo atendido hoy en la clínica de nefroprotección. ¿Qué le indicas?",
                        "opciones": [
                            {"t": "Adelante mientras no aparezca su cara ni nombre completo", "ok": False, "ir": "n3", "fb": "Los cuasi-identificadores permiten reidentificar al paciente en su comunidad, violando ética y LFPDPPP."},
                            {"t": "Rechazar la publicación con detalles identificables; si desea educar en redes, usar un caso compuesto completamente ficticio y declarar cualquier conflicto de interés", "ok": True, "ir": "fin", "fb": "Conducta ética irreprochable: educa a la comunidad con rigor científico protegiendo por completo la confidencialidad."},
                            {"t": "Subir el caso y pedirle disculpas después si alguien lo reconoce", "ok": False, "ir": "n3", "fb": "Una vez publicada en redes, la violación de confidencialidad es irreversible."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia profesional. Desarmaste un mito peligroso sin reactancia, empoderaste al paciente con prebunking/teach-back y blindaste la ética médica de tu equipo en redes sociales.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO — Infodemic Management and Public Health Information Integrity Framework", "anio": 2024, "url": "https://www.who.int/health-topics/infodemic"},
                {"nombre": "ACP — Online Medical Professionalism: Ethical and Practical Challenges Position Paper", "anio": 2023, "url": "https://www.acpjournals.org/doi/10.7326/M12-3043"},
                {"nombre": "AMA — Code of Medical Ethics: Professionalism in the Use of Social Media (Opinion 2.3.2)", "anio": 2024, "url": "https://code-medical-ethics.ama-assn.org/ethics-opinions/professionalism-use-social-media"},
                {"nombre": "DISCERN Project — Quality Criteria for Consumer Health Information on Treatment Choices (Charnock et al., JECH)", "anio": 1999, "url": "https://pubmed.ncbi.nlm.nih.gov/10066845/"},
                {"nombre": "AHRQ — Health Literacy Universal Precautions Toolkit (Teach-Back Method)", "anio": 2024, "url": "https://www.ahrq.gov/health-literacy/improve/precautions/index.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(3, build_lessons(), anio="R4")
