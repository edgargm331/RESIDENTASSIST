"""Generador de Medicina Interna R4 Bloque 5: Bioética Avanzada, Cuidados al Final de la Vida y Marco Legal.
Produce apps/study/galeria/mi-r4-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r4-b5-svg-dilemas-bioeticos",
        "Dilemas bioéticos complejos en Medicina Interna",
        "Objeción de conciencia · Futilidad y adecuación terapéutica · Sedación paliativa · Nutrición/hidratación",
        [
            ("Objeción", "Objeción de conciencia con deber de referencia", "LGS Art. 10 Bis: ejercicio individual no institucional; nunca aplica en urgencia vital, vida en riesgo ni falta de alternativa oportuna."),
            ("Futilidad", "Adecuación del esfuerzo terapéutico (AET)", "Distingue futilidad fisiológica (no logra objetivo biológico) de desproporción clínica. Retirar o no iniciar soporte tiene igual peso moral."),
            ("Sedación", "Sedación paliativa vs eutanasia (doble efecto)", "Indicación: síntoma refractario con agonía cercana. Titular midazolam proporcionalmente; intención es aliviar sufrimiento, nunca acelerar muerte."),
            ("Hidratación", "Nutrición/hidratación artificial y conflictos familiares", "En fase agónica no mejora supervivencia y agrava edema o estertores. Ante conflicto, deliberación estructurada, voluntad anticipada y comité."),
        ],
        nota="La bioética clínica del internista exige deliberación prudente, respeto a la autonomía y protección frente al encarnizamiento terapéutico.",
    )
    write_clinical_svg(
        "mi-r4-b5-svg-marco-legal-conamed",
        "Marco médico-legal, CONAMED y defensa del expediente",
        "Responsabilidad profesional · Peritaje médico · Conciliación y arbitraje · Consentimiento · NOM-004",
        [
            ("Responsabilidad", "Obligación de medios, lex artis ad hoc y culpa", "El acto médico suele ser obligación de medios, no de resultado. El daño solo es imputable con deber incumplido, culpa, daño y nexo causal."),
            ("CONAMED", "Queja, gestión inmediata, conciliación y arbitraje", "Vía extrajudicial gratuita en México: orientación, conciliación (convenio con cosa juzgada) o arbitraje vinculante (laudo con peritaje técnico)."),
            ("Peritaje", "Dictamen pericial independiente y cadena documental", "Evalúa apego a lex artis ad hoc, GPC vigentes y temporalidad del caso. Analiza hechos contemporáneos evitando sesgo de retrospectiva."),
            ("Defensa", "Consentimiento informado y rigor NOM-004-SSA3-2012", "Expediente íntegro, cronológico, sin tachaduras ni omisiones; consentimiento específico con riesgos reales, alternativas y dos testigos."),
        ],
        nota="El mejor escudo médico-legal del internista es la relación clínica transparente, la comunicación empática y un expediente contemporáneo impecable.",
    )
    write_clinical_svg(
        "mi-r4-b5-svg-paliativos-no-onco",
        "Cuidados paliativos tempranos no oncológicos",
        "IC avanzada · EPOC estadio IV · Cirrosis descompensada · ERC sin diálisis · Demencia avanzada",
        [
            ("IC y EPOC", "Trayectorias fluctuantes con descompensaciones graves", "IC: NYHA III-IV, choque/inotrópicos o pregunta sorpresa; desactivar choques DAI. EPOC: VEF1 <30 %, O2 domiciliario y opioides bajos para disnea."),
            ("Cirrosis", "MELD alto, encefalopatía y ascitis refractaria", "Derivación temprana con Child C o MELD >=15-20 incluso en lista de trasplante. Priorizar control de prurito, ascitis y planificación anticipada."),
            ("ERC Sin Diálisis", "Manejo renal conservador (Kdigo G5)", "Indicado en fragilidad extrema o preferencia informada. Controlar uremia, prurito (gabapentinoides ajustados) y evitar opioides neurotóxicos."),
            ("Demencia", "FAST >=7C, disfagia y rechazo de sonda PEG", "En demencia terminal la alimentación oral de confort supera a la PEG (no previene broncoaspiración ni mejora supervivencia)."),
        ],
        nota="Integrar cuidados paliativos junto al tratamiento modificador mejora calidad de vida, alivia síntomas y reduce ingresos fútiles sin acortar supervivencia.",
    )
    write_clinical_svg(
        "mi-r4-b5-svg-equidad-genero",
        "Equidad en salud, género y poblaciones vulnerables",
        "Competencia cultural · Determinantes sociales · NOM-046 violencia · Acceso a medicamentos esenciales",
        [
            ("Cultura", "Competencia cultural y barrera lingüística", "Evita asumir valores homogéneos; usa intérpretes calificados (no menores ni agresores), respeta cosmovisión y explora determinantes sociales."),
            ("Violencia", "Tamizaje activo y marco obligatorio NOM-046", "Indaga en privado ante lesiones incongruentes, somatomorfos o consultas repetidas. Garantiza confidencialidad, plan de seguridad y aviso MP si aplica."),
            ("Género", "Sesgos diagnósticos y atención interseccional", "Corrige subdiagnóstico cardiovascular y retraso analgésico en mujeres; atención digna y libre de estigma para diversidad sexual y migrantes."),
            ("Acceso", "Lista OMS de medicamentos esenciales y equidad", "Prescribe alternativas costo-efectivas y genéricos intercambiables; articula trabajo social, programas públicos y adherencia ante barreras económicas."),
        ],
        nota="La equidad no significa dar lo mismo a todos, sino asignar recursos y ajustes diferenciados para cerrar brechas injustas y evitables en salud.",
    )
    write_clinical_svg(
        "mi-r4-b5-svg-helsinki-coi",
        "Ética en investigación clínica y conflicto de interés",
        "Declaración de Helsinki 2024 · Buenas Prácticas Clínicas ICH E6(R3) · Transparencia e industria",
        [
            ("Helsinki 2024", "Primacía del participante y uso ético de placebo", "Los derechos e intereses del participante prevalecen sobre la ciencia. Placebo solo si no hay intervención probada o por necesidad metodológica estricta."),
            ("BPC / NOM-012", "Comité de Ética, consentimiento y monitoreo", "Aprobación previa CEI/CI, consentimiento continuo comprensible, protección de poblaciones vulnerables, privacidad y reporte estricto de EAS."),
            ("Publicación", "Registro prospectivo y acceso post-ensayo", "Todo ensayo se registra antes de reclutar; obligación de publicar resultados negativos y garantizar acceso post-ensayo a intervenciones benéficas."),
            ("Industria y COI", "Declaración, gestión y mitigación de sesgos", "Los conflictos económicos o intelectuales deben declararse de forma completa (ICMJE). Evita pagos ocultos, ghostwriting y dádivas promocionales."),
        ],
        nota="La integridad científica protege al paciente, sostiene la confianza pública en la Medicina Interna y evita que el interés comercial distorsione la evidencia.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b5-dilemas-bioeticos-complejos",
            "numero": 1,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Dilemas bioéticos complejos en Medicina Interna",
            "subtitulo": "Objeción de conciencia, futilidad y adecuación terapéutica, sedación paliativa, hidratación/nutrición artificial y conflictos familiares",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Deliberación bioética: objeción de conciencia, futilidad terapéutica, sedación paliativa, hidratación/nutrición y mediación familiar",
            "preguntaInicial": "Un paciente con cáncer metastásico refractario y encefalopatía hipóxica presenta disnea incoercible; su hijo exige intubación y nutrición parenteral total aunque el equipo considera que son fútiles, mientras un médico de guardia invoca objeción de conciencia para no suspender soporte: ¿cómo delibera y resuelve el internista R4 estos conflictos?",
            "resumen": {
                "intro": "En el cuarto año de Medicina Interna, los problemas más desafiantes rara vez se limitan a ajustar un fármaco: implican valores morales en tensión, incertidumbre pronóstica y familias exhaustas. El internista senior debe distinguir con rigor conceptual entre objeción de conciencia y abandono, entre futilidad terapéutica y discriminación, y entre sedación paliativa y eutanasia. Esta lección integra los principios de bioética clínica, el marco mexicano aplicable y el método deliberativo estructurado para tomar decisiones proporcionales, compasivas y defendibles junto al paciente, su familia y el comité de bioética hospitalaria.",
                "secciones": [
                    {
                        "titulo": "Fundamentos deliberativos y objeción de conciencia en el entorno hospitalario",
                        "rotulos": [
                            "Método deliberativo",
                            "Límites de la objeción",
                            "Deber de referencia",
                            "Marco legal mexicano",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-dilemas-bioeticos",
                            "Mapa integrado de dilemas bioéticos complejos: objeción de conciencia, futilidad, sedación paliativa e hidratación artificial.",
                        ),
                        "puntos": [
                            "Cuando principios como autonomía, beneficencia, no maleficencia y justicia entran en colisión, el internista no resuelve el caso por imposición jerárquica ni por intuición emocional, sino mediante deliberación ética estructurada. El método de Diego Gracia inicia aclarando los hechos clínicos y pronósticos, identifica el conflicto de valores, explora cursos de acción extremos e intermedios, evalúa su coherencia con el marco legal y social, y selecciona el curso prudente que mejor protege la dignidad del paciente.",
                            "La objeción de conciencia es la negativa individual de un profesional sanitario a participar en un procedimiento legalmente permitido que contradice convicciones morales, éticas o religiosas profundas y consistentes. Es estrictamente personal, por lo que no puede invocarse de forma institucional ni colectiva para negar atención en un hospital completo; tampoco puede utilizarse como pretexto para discriminar por identidad, orientación sexual, condición socioeconómica o creencias del enfermo.",
                            "El ejercicio legítimo de la objeción conlleva límites absolutos e innegociables. En México, el artículo 10 Bis de la Ley General de Salud y las interpretaciones de la Suprema Corte establecen que nunca puede invocarse cuando la vida del paciente esté en riesgo, en urgencias médicas inaplazables o cuando su negativa ocasione un daño irreversible por falta de personal no objetor disponible. En todo escenario, el médico mantiene el deber de trato digno y no abandono.",
                            "Para conciliar la libertad de conciencia del médico con el derecho a la salud del paciente, el objetor debe informar su postura de manera respetuosa y oportuna a la jefatura de servicio sin emitir juicios moralizantes ni intentar persuadir al paciente. La institución tiene la obligación directa de garantizar la continuidad asistencial asignando de inmediato a un profesional no objetor y documentando el relevo clínico en el expediente conforme a la normativa hospitalaria.",
                        ],
                    },
                    {
                        "titulo": "Futilidad terapéutica y adecuación del esfuerzo terapéutico (AET)",
                        "rotulos": [
                            "Futilidad fisiológica vs clínica",
                            "No iniciar vs retirar",
                            "Distribución justa",
                            "Proceso de consenso",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-bioetica-futilidad-dilemas",
                            "Lámina clínica de bioética avanzada: distinción entre futilidad fisiológica, desproporción terapéutica y criterios de adecuación del esfuerzo.",
                        ),
                        "puntos": [
                            "En bioética contemporánea se prefiere hablar de intervenciones potencialmente inapropiadas o fútiles, distinguiendo dos categorías operativas. La futilidad fisiológica ocurre cuando un tratamiento es biológicamente incapaz de alcanzar el objetivo mecánico perseguido, como la reanimación cardiopulmonar en una asistolia refractaria prolongada. La futilidad cualitativa o desproporción terapéutica surge cuando el procedimiento puede sostener una función orgánica aislada, pero sin posibilidad razonable de recuperar una vida consciente o acorde con las metas del paciente.",
                            "Un principio ético y jurídico fundamental es la equivalencia moral entre no iniciar y retirar un soporte vital fútil o no deseado. Retirar ventilación mecánica o vasopresores sin beneficio clínico no constituye eutanasia ni homicidio, sino la interrupción de un obstáculo desproporcionado; la muerte obedece a la enfermedad de base y el equipo continúa brindando confort.",
                            "La adecuación del esfuerzo terapéutico evita el encarnizamiento terapéutico, que prolonga el morir y multiplica el sufrimiento sin expectativa de recuperación. También evita el abandono prematuro en pacientes reversibles. Toda decisión se sustenta en pronóstico objetivo, evolución dinámica bajo prueba terapéutica acotada (time-limited trial) y metas explícitas.",
                            "Ningún médico debe limitar soporte de forma unilateral salvo urgencia fisiológica absoluta. La buena práctica exige consenso interdisciplinario, comunicación transparente con el paciente competente o representante legal y documentación en el expediente detallando medidas que se mantienen (analgesia, higiene, oxígeno de confort, acompañamiento) y cuáles no se escalan o se retiran.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 74 años con cirrosis Child C, choque séptico refractario a triple vasopresor y falla orgánica múltiple progresiva de 72 horas pese a antibióticos óptimos ingresa a pase de visita. Su familia teme que 'no intubar' o 'no iniciar hemodiálisis' sea abandonarlo. ¿Cómo replanteas éticamente el plan?",
                            "respuesta": "Explica que la diálisis y la escalada invasiva resultan desproporcionadas ante falla orgánica irreversible y añaden sufrimiento sin revertir la enfermedad. Reencuadra la adecuación del esfuerzo terapéutico como tratamiento activo enfocado en metas de confort, control sintomático riguroso y acompañamiento familiar continuo, dejando constancia escrita consensuada.",
                        },
                    },
                    {
                        "titulo": "Sedación paliativa frente a eutanasia y principio del doble efecto",
                        "rotulos": [
                            "Síntoma refractario",
                            "Titulación proporcional",
                            "Doble efecto ético",
                            "Diferencia con eutanasia",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-dilemas-bioeticos",
                            "Algoritmo ético y farmacológico de la sedación paliativa: indicación por síntoma refractario, proporcionalidad y contraste con eutanasia.",
                        ),
                        "puntos": [
                            "La sedación paliativa es la administración deliberada y monitorizada de fármacos sedantes en las dosis mínimas necesarias para reducir el nivel de conciencia de un paciente en situación terminal o agónica con uno o más síntomas refractarios. Un síntoma refractario —como disnea incoercible, delirium hiperactivo grave, dolor intratable o hemorragia masiva— se diferencia de un síntoma difícil porque no responde a intervenciones terapéuticas estándar aplicadas en un plazo razonable sin efectos adversos intolerables.",
                            "La justificación ética se apoya en el principio del doble efecto con cuatro condiciones: el acto en sí es lícito (aliviar sufrimiento), la intención busca solo el alivio y nunca la muerte, el eventual efecto adverso no es medio para el beneficio y existe razón proporcional (sufrimiento refractario).",
                            "En hospitalización suele utilizarse midazolam intravenoso o subcutáneo titulado proporcionalmente según escalas RASS o Ramsay, manteniendo opioides porque las benzodiacepinas no son analgésicos. Si el paciente es competente requiere consentimiento explícito; en agonía o delirium se obtiene del representante según la voluntad previa.",
                            "La sedación paliativa difiere radicalmente de la eutanasia y del suicidio médicamente asistido en cuatro ejes: intención (aliviar el síntoma frente a provocar la muerte), proceso (titulación mínima proporcional frente a dosis letales predeterminadas), resultado esperado (comodidad sin sufrimiento frente a fallecimiento inmediato) y marco legal en México, donde la eutanasia permanece prohibida pero la sedación paliativa en cuidados paliativos constituye un derecho reconocido por la Ley General de Salud y la NOM-011-SSA3-2014.",
                        ],
                    },
                    {
                        "titulo": "Hidratación y nutrición artificial al final de la vida",
                        "rotulos": [
                            "Naturaleza terapéutica",
                            "Beneficios y daños",
                            "Simbolismo cultural",
                            "Voluntad informada",
                        ],
                        "puntos": [
                            "Desde el punto de vista bioético y jurídico, la hidratación y nutrición artificiales —ya sea por sonda nasogástrica, gastrostomía endoscópica percutánea o vía parenteral— constituyen tratamientos médicos invasivos y no simples cuidados básicos de cortesía. Por ello requieren indicación clínica clara, balance entre beneficios y riesgos, consentimiento informado y posibilidad legítima de no instaurarse o retirarse cuando dejan de responder a las metas clínicas del paciente.",
                            "En la fase final de la vida y en agonía, la evidencia clínica demuestra que la hidratación y nutrición artificiales rara vez mejoran la supervivencia, el estado nutricional o la sensación subjetiva de sed. Por el contrario, frecuentemente precipitan sobrecarga hídrica, edema pulmonar, ascitis, incremento de secreciones respiratorias (estertores de agonía), diarrea, broncoaspiración o molestias por accesos venosos. La sequedad oral se alivia mejor mediante higiene bucal meticulosa, humectantes y pequeños sorbos a tolerancia.",
                            "Sin embargo, el alimento y el agua cargan un profundo significado afectivo, cultural y moral para muchas familias mexicanas, que pueden interpretar su suspensión como 'dejar morir de hambre o sed'. El internista debe validar emocionalmente esa preocupación sin recurrir al paternalismo, explicando con lenguaje sencillo la diferencia fisiológica entre el rechazo adaptativo de ingesta propio del morir y la inanición de un cuerpo sano, y demostrando presencia activa mediante cuidados de confort visibles.",
                            "Cuando existe incertidumbre en pacientes con pronóstico intermedio o deterioro agudo potencialmente reversible, resulta prudente acordar una prueba terapéutica acotada con criterios objetivos de reevaluación. En pacientes con voluntad anticipada válida o capacidad decisional preservada, su rechazo informado a la nutrición artificial debe respetarse estrictamente y documentarse con acompañamiento del equipo de trabajo social, psicología clínica y enfermería.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 82 años con neoplasia gástrica terminal en fase agónica (supervivencia estimada <7 días) deja de comer y beber; sus hijas piden colocarle solución salina 2,000 mL/24 h y sonda nasogástrica 'para que no sufra sed'. ¿Cuál es el abordaje correcto?",
                            "respuesta": "Validar el amor y la preocupación familiar, explicar con claridad que la hidratación artificial en agonía incrementa edema y secreciones respiratorias sin aliviar la sed, rechazar la sonda invasiva por desproporción y ofrecer un plan activo de higiene oral frecuente, humectación labial y monitoreo estrecho de confort.",
                        },
                    },
                    {
                        "titulo": "Conflictos familiares, toma de decisiones subrogada y voluntad anticipada",
                        "rotulos": [
                            "Juicio sustitutivo",
                            "Interés superior",
                            "Mediación estructurada",
                            "Comité de bioética",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-bioetica-futilidad-dilemas",
                            "Escalamiento en conflictos familiares: de la reunión empática y voluntad anticipada al Comité Hospitalario de Bioética.",
                        ),
                        "puntos": [
                            "La capacidad de decisión médica es específica para cada intervención y temporal: implica comprender información relevante, apreciar consecuencias personales, razonar opciones y comunicar una elección estable. Cuando el paciente pierde dicha capacidad, el equipo busca primero un documento de voluntad anticipada válido; si no existe, recurre al estándar de juicio sustitutivo, pidiendo al representante legal que decida lo que el propio paciente habría elegido según sus valores previos, no según los deseos propios del familiar.",
                            "Cuando se desconocen por completo los valores previos del enfermo o este nunca tuvo capacidad decisional, opera el estándar del mejor interés, ponderando objetivamente carga de sufrimiento, probabilidad real de beneficio y preservación de dignidad. Es crucial identificar dinámicas de culpa anticipada, negación, desacuerdos crónicos entre hermanos o el llamado 'síndrome del hijo de lejos', que súbitamente llega y exige medidas agresivas en desacuerdo con el proceso asumido por el cuidador principal.",
                            "Ante un conflicto familiar o discrepancia equipo-familia, la herramienta de primera línea es una reunión estructurada en un espacio privado, sin interrupciones ni prisas, liderada por el médico responsable junto con enfermería, psicología o trabajo social. Conviene aplicar comunicación empática (protocolo NURSE o SPIKES), permitir que cada voz exprese temores y expectativas, alinear primero el entendimiento real del pronóstico y recién después acordar metas terapéuticas concretas evitando confrontaciones técnicas.",
                            "Si tras reuniones reiteradas y mediación compasiva persiste un desacuerdo irreconciliable, existe sospecha de conflicto de intereses económicos en el representante o el equipo experimenta distrés moral severo, el internista debe activar el Comité Hospitalario de Bioética. En México, estos comités emiten recomendaciones consultivas no vinculantes que enriquecen la deliberación multidisciplinaria, protegen al paciente vulnerable y otorgan respaldo institucional transparente.",
                        ],
                    },
                    {
                        "titulo": "Distrés moral del equipo, documentación ética y transición al confort",
                        "rotulos": [
                            "Distrés moral",
                            "Cultura de seguridad",
                            "Registro en expediente",
                            "Órdenes de confort",
                        ],
                        "puntos": [
                            "El distrés moral surge cuando un médico o enfermero identifica el curso éticamente correcto para un paciente pero enfrenta barreras institucionales, jerárquicas o familiares que le impiden ejecutarlo. Su acumulación provoca desgaste profesional, cinismo, despersonalización y rotación de personal en áreas críticas y pisos de Medicina Interna. Reconocerlo abiertamente en sesiones interdisciplinarias permite atender tanto al paciente como a la salud emocional del equipo tratante.",
                            "Las decisiones de adecuación del esfuerzo terapéutico, rechazo informado o sedación paliativa jamás deben quedar en indicaciones verbales ambiguas de pasillo ni en claves crípticas como 'no mover'. Toda determinación requiere una nota clínica detallada que consigne diagnóstico y pronóstico, participantes en la reunión, capacidad decisional del paciente, argumentos bioéticos, plan terapéutico activo de confort y nombres completos con firmas correspondientes.",
                            "El internista R4 debe liderar la traducción práctica de las metas bioéticas a órdenes médicas coherentes: suspender laboratorios diarios que ya no modifican conducta, retirar monitores ruidosos que fragmentan el descanso, ajustar alarmas, liberalizar horarios de visita familiar, facilitar apoyo espiritual si el paciente lo solicita y asegurar analgesia anticipatoria para crisis de dolor o disnea. La coherencia entre discurso y prescripción consolida la confianza familiar.",
                            "Finalmente, el acompañamiento no concluye con la muerte del paciente. Un cierre respetuoso incluye confirmar fallecimiento con serenidad, permitir tiempo privado a la familia, explicar con claridad los trámites administrativos sin frialdad burocrática y ofrecer una breve sesión de cierre o debriefing al equipo de residentes y enfermería tras casos emocionalmente complejos para favorecer aprendizaje reflexivo y resiliencia profesional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz comparativa de intervenciones bioéticas al final de la vida",
                    "columnas": ["Concepto", "Criterio ético-clínico clave", "Diferencia o límite indispensable"],
                    "filas": [
                        ["Objeción de conciencia", "Convicción moral individual, no institucional", "Prohibida en urgencia vital; obliga referencia oportuna"],
                        ["Adecuación terapéutica (AET)", "Evita futilidad o desproporción terapéutica", "No iniciar y retirar tienen igual validez moral"],
                        ["Sedación paliativa", "Síntoma refractario en agonía; titulación mínima", "Difiere de eutanasia en intención, fármaco y legalidad"],
                        ["Hidratación/nutrición artificial", "Tratamiento médico invasivo, no cuidado básico", "En agonía suele aumentar edema y estertores"],
                        ["Juicio sustitutivo", "Decidir según valores previos del propio paciente", "No sustituye por preferencias personales del familiar"],
                    ],
                },
                "banderas_rojas": [
                    "Invocar objeción de conciencia ante una urgencia vital inmediata o abandonar al paciente sin garantizar transferencia efectiva a un colega no objetor.",
                    "Mantener órdenes verbales ambiguas ('no hacer nada') o ejecutar sedación paliativa sin documentar síntoma refractario, proporcionalidad y consentimiento.",
                    "Imponer nutrición parenteral o sonda invasiva en demencia terminal o agonía por presión emocional sin explicar riesgos ni explorar metas de confort.",
                    "Permitir que un familiar tome decisiones subrogadas contraviniendo un documento de voluntad anticipada válido y vigente.",
                ],
                "perlas": [
                    "En bioética clínica, la deliberación interdisciplinaria prudente siempre supera la imposición paternalista y la medicina defensiva.",
                    "No iniciar y retirar un soporte vital fútil son moralmente equivalentes; en ambos casos la muerte obedece a la enfermedad subyacente.",
                    "La sedación paliativa con midazolam proporcional alivia síntomas refractarios bajo el principio del doble efecto y no constituye eutanasia.",
                    "Al hablar de futilidad con la familia, reemplaza el lenguaje de 'ya no hay nada que hacer' por un plan explícito de cuidados activos de confort.",
                    "La capacidad de decisión médica no es global ni permanente: debe evaluarse específicamente para cada decisión relevante.",
                    "El Comité Hospitalario de Bioética orienta casos complejos con recomendaciones independientes que fortalecen la transparencia institucional.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al bloque de bioética avanzada y marco legal de Medicina Interna R4. Hoy abordaremos los dilemas éticos más complejos de nuestra práctica hospitalaria: objeción de conciencia, futilidad terapéutica, sedación paliativa, hidratación artificial y conflictos familiares.",
                "puentes": [
                    "Primero revisaremos el método deliberativo y los límites constitucionales y legales de la objeción de conciencia.",
                    "Ahora diferenciemos la futilidad fisiológica de la desproporción clínica para aplicar la adecuación del esfuerzo terapéutico sin abandono.",
                    "Analicemos la sedación paliativa bajo el principio del doble efecto y sus diferencias inequívocas frente a la eutanasia.",
                    "A continuación evaluemos por qué la hidratación y nutrición artificiales son tratamientos médicos invasivos con beneficios limitados en agonía.",
                    "Revisemos cómo conducir reuniones familiares ante desacuerdos, aplicar juicio sustitutivo y activar al Comité Hospitalario de Bioética.",
                    "Cerraremos con el manejo del distrés moral del equipo, la traducción a órdenes de confort y la documentación impecable en el expediente.",
                ],
                "cierre": "Dominar la bioética avanzada no te aleja de la clínica: te permite practicar una Medicina Interna más humana, lúcida y respetuosa de la dignidad en los momentos de mayor vulnerabilidad.",
            },
            "tarjetas": [
                card("Según la Ley General de Salud (Art. 10 Bis), ¿qué límites absolutos tiene la objeción de conciencia médica?", "Es estrictamente individual (no institucional), nunca procede en urgencias vitales ni cuando pone en riesgo la vida o causa daño irreversible, y exige referir oportunamente a un profesional no objetor."),
                card("¿Qué diferencia a la futilidad fisiológica de la futilidad cualitativa o desproporción terapéutica?", "La fisiológica ocurre cuando el tratamiento no logra el objetivo biológico (ej. RCP en asistolia refractaria); la cualitativa cuando sostiene una función sin expectativa real de recuperar metas vitales significativas."),
                card("¿Existe diferencia moral entre no iniciar (withholding) y retirar (withdrawing) un soporte vital fútil?", "No: ambos son moralmente equivalentes cuando la medida carece de beneficio clínico o contradice las metas del paciente; el fallecimiento se debe a la enfermedad de base."),
                card("¿Cuáles son las cuatro condiciones del principio del doble efecto en sedación paliativa?", "Acto lícito/neutro (aliviar sufrimiento), intención exclusiva de alivio (nunca morir), el efecto adverso posible no es medio para el bien, y proporcionalidad grave (síntoma refractario)."),
                card("¿Qué fármaco se prefiere para sedación paliativa continua o intermitente y qué requiere para el dolor?", "Midazolam titulado de forma proporcional al alivio; se mantiene opioide paralelo para analgesia o disnea porque las benzodiacepinas no son analgésicos."),
                card("¿Cómo se define clínicamente un 'síntoma refractario' que justifica sedación paliativa?", "Aquel síntoma en fase terminal o agónica que no logra alivio adecuado con tratamientos estándar intensivos aplicados oportunamente o cuyos efectos adversos resultan inaceptables."),
                card("¿En qué se distingue la sedación paliativa de la eutanasia?", "En intención (aliviar síntoma vs causar muerte), dosis (mínima proporcional titulada vs letal), resultado (confort sin sufrimiento vs muerte inmediata) y legalidad vigente en México."),
                card("¿Por qué la hidratación y nutrición artificiales pueden ser perjudiciales en fase agónica?", "No mejoran supervivencia ni sensación de sed, pero sí agravan edema pulmonar, ascitis, estertores de agonía y riesgo de broncoaspiración; la sed se alivia con higiene bucal."),
                card("¿Qué significa el estándar de 'juicio sustitutivo' en toma de decisiones subrogada?", "El representante debe decidir intentando reflejar lo que el propio paciente habría elegido según sus valores previos conocidos, no según sus deseos personales."),
                card("¿Cuándo se aplica el estándar de 'mejor interés' en lugar del juicio sustitutivo?", "Cuando se desconocen totalmente los valores o preferencias previas del paciente o cuando nunca tuvo capacidad para tomar decisiones médicas."),
                card("¿Cuál es la naturaleza de las resoluciones emitidas por un Comité Hospitalario de Bioética en México?", "Son recomendaciones consultivas, deliberativas, interdisciplinarias y no vinculantes que orientan la toma de decisiones y protegen derechos humanos."),
                card("¿Qué es el distrés moral en el equipo hospitalario de Medicina Interna?", "El malestar psicológico y ético que surge al reconocer la conducta moralmente correcta para un paciente pero verse impedido de realizarla por barreras externas o institucionales."),
            ],
            "preguntas": [
                preg(
                    "Una residente solicita ejercer objeción de conciencia frente a una urgencia vital nocturna en la que no existe otro médico disponible capaz de realizar el procedimiento para salvar la vida del paciente. Conforme al marco ético y legal mexicano, ¿cuál es la postura correcta?",
                    [
                        "La objeción de conciencia nunca procede cuando está en riesgo la vida o se trata de una urgencia inaplazable sin alternativa oportuna",
                        "La institución puede declararse objetora de conciencia para respaldar al personal en turno",
                        "El médico puede diferir la atención hasta el cambio de turno matutino dejando constancia de su objeción",
                        "Basta con informar verbalmente al paciente que busque atención en otro hospital público",
                    ],
                    0,
                    "El Art. 10 Bis de la LGS y los criterios constitucionales impiden ejercer objeción de conciencia en urgencias vitales o sin disponibilidad inmediata de personal no objetor.",
                ),
                preg(
                    "Un paciente de 79 años con fibrosis pulmonar terminal en insuficiencia respiratoria refractaria recibe ventilación mecánica sin mejoría tras una prueba terapéutica acotada de 7 días. Su familia pregunta si retirar el ventilador equivale a 'provocarle la muerte'. ¿Qué principio bioético sustenta la respuesta médica?",
                    [
                        "El retiro de soporte vital siempre equivale legalmente a eutanasia pasiva prohibida",
                        "No iniciar y retirar una intervención terapéutica fútil son moralmente equivalentes; retirar elimina una carga desproporcionada y permite la evolución natural de la enfermedad",
                        "Una vez iniciado un ventilador mecánico solo puede retirarse tras obtener autorización judicial penal",
                        "El médico debe mantener la ventilación indefinidamente aunque produzca daño iatrogénico grave",
                    ],
                    1,
                    "La equivalencia moral entre no iniciar y retirar soporte fútil es un consenso sólido en bioética clínica; el equipo mantiene medidas activas de confort.",
                ),
                preg(
                    "¿Cuál de los siguientes escenarios cumple estrictamente con la indicación de sedación paliativa bajo el principio del doble efecto?",
                    [
                        "Aumentar repentinamente morfina en dosis letal para acortar la agonía de un paciente que no presenta dolor ni disnea",
                        "Administrar midazolam a un paciente estable con tristeza leve porque su familia solicita que 'no se entere del diagnóstico'",
                        "Titular midazolam IV a dosis mínima necesaria en paciente agónico con delirium hiperactivo y disnea refractaria tras optimizar opioides y antipsicóticos",
                        "Suspender analgésicos y administrar exclusivamente haloperidol en bolo único para inducir coma profundo inmediato",
                    ],
                    2,
                    "La sedación paliativa exige síntoma refractario en final de vida, intención exclusiva de alivio, titulación proporcional y mantenimiento de analgesia paralela.",
                ),
                preg(
                    "En un paciente en fase agónica (pronóstico de días) que rechaza líquidos orales y no presenta indicación de soporte nutricional a largo plazo, ¿cuál es la conducta respaldada por la evidencia clínica?",
                    [
                        "Iniciar hidratación intravenosa 2,500 mL/día para prevenir deshidratación y sed intensa",
                        "Colocar sonda nasogástrica de alimentación continua para mejorar la supervivencia",
                        "Administrar nutrición parenteral periférica por 7 días para complacer expectativas familiares",
                        "Priorizar higiene oral frecuente, humectación labial y sorbos pequeños a tolerancia, evitando sobrecarga hídrica que agrave edema y estertores",
                    ],
                    3,
                    "La hidratación/nutrición artificial en agonía no mejora supervivencia ni sed y frecuentemente produce congestión pulmonar, ascitis y estertores molestos.",
                ),
                preg(
                    "Una paciente de 68 años pierde capacidad decisional por encefalopatía grave. Previamente conversó con su pareja y médico sobre no desear intubación prolongada si padecía deterioro irreversible, pero un sobrino lejano exige medidas invasivas completas. ¿Qué estándar debe guiar la decisión subrogada?",
                    [
                        "Juicio sustitutivo basado en los valores y preferencias previas expresadas por la propia paciente",
                        "El criterio personal del familiar con mayor capacidad económica para cubrir la cuenta hospitalaria",
                        "Decidir siempre por la intervención más invasiva posible para evitar cualquier discusión",
                        "El estándar de mejor interés ignorando completamente la historia de valores de la paciente",
                    ],
                    0,
                    "El juicio sustitutivo busca reconstruir fielmente la voluntad que la paciente competente habría expresado, por encima de preferencias personales de terceros.",
                ),
                preg(
                    "¿Cuál es la ventaja principal de acordar una prueba terapéutica acotada (time-limited trial) en un paciente grave con incertidumbre pronóstica moderada?",
                    [
                        "Sustituir la comunicación con la familia para evitar reuniones incómodas durante la guardia",
                        "Establecer metas clínicas y un plazo concreto de reevaluación para continuar o adecuar el soporte según respuesta objetiva",
                        "Garantizar legalmente que el paciente no fallecerá durante los primeros días de hospitalización",
                        "Permitir el retiro unilateral del ventilador sin necesidad de avisar al representante legal",
                    ],
                    1,
                    "El time-limited trial reduce incertidumbre y polarización familia-equipo al pactar criterios objetivos y plazos explícitos de beneficio clínico.",
                ),
                preg(
                    "Tras tres reuniones empáticas documentadas, la familia mantiene desacuerdo irreconciliable con el equipo sobre la adecuación terapéutica de un paciente incapacitado sin voluntad anticipada y se sospechan intereses económicos contradictorios. ¿Cuál es el siguiente paso institucional idóneo?",
                    [
                        "Ejecutar un alta voluntaria forzada sin explicar riesgos para liberar la cama hospitalaria",
                        "Publicar el caso en redes sociales médicas buscando consenso informal entre especialistas",
                        "Interconsultar al Comité Hospitalario de Bioética para deliberación independiente y recomendaciones documentadas",
                        "Suspender toda visita familiar y ocultar las notas de evolución al representante legal",
                    ],
                    2,
                    "El Comité Hospitalario de Bioética aporta deliberación plural, independiente y transparente ante conflictos éticos complejos o sospecha de conflicto de interés.",
                ),
                preg(
                    "¿Cuál de las siguientes prescripciones refleja mejor la coherencia clínica tras documentar formalmente una adecuación del esfuerzo terapéutico enfocada en confort?",
                    [
                        "Mantener laboratorios diarios de control, gasometrías cada 6 horas y alarma acústica de monitor continuo",
                        "Suspender toda medicación, incluyendo analgesia basal con opioides, para no interferir con la evolución natural",
                        "Escribir únicamente en la hoja de enfermería la sigla 'no mover' sin nota médica explicativa",
                        "Suspender monitoreo invasivo y estudios fútiles, mantener analgesia/disnea de confort, liberalizar acompañamiento familiar y registrar metas explícitas",
                    ],
                    3,
                    "La adecuación terapéutica exige alinear las órdenes reales con el confort integral, eliminando cargas fútiles sin abandonar jamás el alivio sintomático.",
                ),
            ],
            "caso": {
                "titulo": "Pase de visita R4: deliberación ética en insuficiencia respiratoria refractaria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Eres residente R4 a cargo de piso. Atiendes a un varón de 72 años con cáncer pulmonar metastásico progresivo y fibrosis post-quimioterapia, quien evoluciona con delirium hiperactivo y disnea refractaria grave pese a oxigenoterapia y morfina titulada. Su hija menor pide sedarlo para aliviar el sufrimiento, pero su hijo mayor llegó ayer del extranjero y exige intubación orotraqueal y nutrición parenteral total. Además, un médico interno manifiesta objeción de conciencia ante la sedación paliativa. ¿Cuál es tu primer paso?",
                        "opciones": [
                            {"t": "Ceder ante el hijo mayor e intubar de inmediato para evitar conflictos legales", "ok": False, "ir": "n1", "fb": "El encarnizamiento terapéutico contraviene la beneficencia y no maleficencia; una intervención fútil no se impone por presión emocional o miedo."},
                            {"t": "Convocar reunión estructurada con ambos hijos y equipo interdisciplinario para alinear pronóstico, explorar voluntad previa del padre y relevar respetuosamente al interno no involucrándolo", "ok": True, "ir": "n2", "fb": "Excelente liderazgo ético: priorizas deliberación compasiva, respeto a valores previos y gestión adecuada de la objeción sin abandonar al paciente."},
                            {"t": "Ejecutar la sedación de inmediato sin hablar con el hijo mayor y obligar al interno objetor a preparar el midazolam", "ok": False, "ir": "n1", "fb": "Genera conflicto evitable e irrespeta innecesariamente la objeción cuando existe personal no objetor disponible para la atención oportuna."},
                        ],
                    },
                    "n2": {
                        "texto": "En la reunión, confirmas que el paciente dejó un documento de voluntad anticipada válido rechazando intubación mecánica prolongada en fase terminal, pero ambos hermanos expresan temor a que 'muera de hambre o asfixia' si no se colocan soluciones abundantes. ¿Qué explicación técnica y empática ofreces?",
                        "opciones": [
                            {"t": "Informas con empatía que la hidratación/nutrición artificial en agonía agrava edema y estertores sin aliviar la sed, y planteas un plan activo de higiene bucal, opioides y posible sedación paliativa proporcional", "ok": True, "ir": "n3", "fb": "Integra evidencia clínica, validación emocional y respeto estricto a la voluntad anticipada."},
                            {"t": "Colocas 3 litros de solución salina diarios y sonda nasogástrica para evitar reclamos familiares", "ok": False, "ir": "n2", "fb": "Las intervenciones médicas invasivas sin beneficio clínico producen daño evitable en la agonía."},
                            {"t": "Les respondes fríamente que 'ya no hay nada que hacer' y te retiras de la sala", "ok": False, "ir": "n2", "fb": "El lenguaje de abandono aumenta sufrimiento moral y polariza innecesariamente la relación clínica."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras acuerdo informado basado en la voluntad anticipada, la disnea y agitación permanecen refractarias. Decides iniciar sedación paliativa intermitente a continua. ¿Cómo la prescribes y documentas correctamente?",
                        "opciones": [
                            {"t": "Aplicar bolo letal de morfina sin monitorizar para finalizar rápido el sufrimiento", "ok": False, "ir": "n3", "fb": "Confunde sedación paliativa con eutanasia; viola la lex artis, el doble efecto y la ley mexicana."},
                            {"t": "Suspender opioides y dejar indicación verbal de 'mantener dormido'", "ok": False, "ir": "n3", "fb": "Las benzodiacepinas no son analgésicas y las órdenes verbales ambiguas son una grave falla de seguridad y documentación."},
                            {"t": "Titular midazolam IV/SC a dosis mínima proporcional manteniendo opioide para disnea/dolor, evaluar RASS, documentar síntoma refractario, doble efecto, consentimiento y suspender estudios fútiles", "ok": True, "ir": "fin", "fb": "Conducta bioética, clínica y documentalmente ejemplar conforme a la NOM-011-SSA3-2014 y estándares internacionales."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste deliberación bioética, respeto a la voluntad anticipada, manejo apropiado de objeción de conciencia, comunicación empática sobre hidratación artificial y sedación paliativa proporcional.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — Ley General de Salud (Título Octavo Bis Cuidados Paliativos y Art. 10 Bis)", "anio": 2024, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LGS.pdf"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-011-SSA3-2014, Criterios para la atención de enfermos en situación terminal a través de cuidados paliativos", "anio": 2014, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5375019&fecha=09/12/2014"},
                {"nombre": "AMA — Code of Medical Ethics: Medically Ineffective Interventions & Palliative Sedation", "anio": 2024, "url": "https://code-medical-ethics.ama-assn.org/"},
                {"nombre": "Comisión Nacional de Bioética (CONBIOÉTICA) — Guía Nacional de Comités Hospitalarios de Bioética", "anio": 2023, "url": "https://www.gob.mx/salud/conbioetica"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b5-marco-medico-legal-conamed",
            "numero": 2,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Marco médico-legal y responsabilidad profesional",
            "subtitulo": "Peritaje médico, conciliación y arbitraje médico (CONAMED), consentimiento informado y defensa del expediente clínico",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Responsabilidad profesional, procedimiento CONAMED, peritaje médico, consentimiento informado y defensa documental NOM-004",
            "preguntaInicial": "Un familiar presenta una queja formal ante CONAMED alegando retraso diagnóstico y complicaciones tras una paracentesis terapéutica con desenlace fatal: ¿qué elementos determinan si hubo mala práctica, cómo opera la conciliación frente al arbitraje y qué papel juega el expediente clínico en tu defensa?",
            "resumen": {
                "intro": "El internista R4 egresa hacia un entorno donde la judicialización de la medicina y las expectativas sociales sobre la certeza diagnóstica exigen dominio riguroso del marco jurídico sanitario. Lejos de promover medicina defensiva basada en estudios innecesarios, conocer la responsabilidad profesional, la lex artis ad hoc, los mecanismos alternativos ante CONAMED y la arquitectura del peritaje médico fortalece una práctica segura, ética y centrada en la transparencia. En esta lección dominarás los pilares legales que protegen tanto los derechos del paciente como tu ejercicio profesional.",
                "secciones": [
                    {
                        "titulo": "Responsabilidad profesional médica, lex artis ad hoc y elementos de culpa",
                        "rotulos": [
                            "Obligación de medios",
                            "Lex artis ad hoc",
                            "Tipos de culpa",
                            "Nexo causal",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-marco-legal-conamed",
                            "Estructura integral del marco médico-legal mexicano: responsabilidad, CONAMED, peritaje y defensa del expediente.",
                        ),
                        "puntos": [
                            "En el derecho sanitario mexicano y comparado, el contrato o relación médico-paciente en Medicina Interna genera habitualmente una obligación de medios y no de resultados. Esto significa que el médico no está obligado a garantizar la curación, sino a emplear oportunamente todos los conocimientos científicos, diligencia razonable y recursos disponibles según el estado actual de la ciencia. Un desenlace adverso o la progresión natural de una enfermedad grave no constituyen por sí solos mala práctica ni delito.",
                            "El estándar técnico con el que se juzga la conducta del especialista se denomina lex artis ad hoc: la regla del buen oficio adaptada a las circunstancias concretas de tiempo, lugar, nivel de atención, insumos disponibles y urgencia clínica. No es jurídicamente equivalente evaluar una decisión tomada en un hospital rural sin tomógrafo frente a un instituto de tercer nivel con terapia intensiva completa; por ello, las limitaciones institucionales deben documentarse objetivamente en el expediente.",
                            "Para acreditar responsabilidad civil, administrativa o penal por mala práctica se requieren tres elementos concurrentes: un daño comprobable en la salud o vida del paciente, una conducta culpable derivada de impericia (falta de conocimientos o habilidades básicas), negligencia (omisión de deberes o abandono), imprudencia (acción temeraria sin cautela) o inobservancia de reglamentos, y un nexo de causalidad directo entre dicha conducta y el daño. Sin relación causal demostrada no existe imputabilidad.",
                            "La responsabilidad médica puede coexistir en distintas esferas independientes: civil (indemnización económica por daño material o moral), penal (lesiones u homicidio culposo, generalmente con pena alternativa cuando hay reparación o ausencia de dolo), administrativa (sanciones a servidores públicos por faltas o inobservancia normativa) y ética o institucional. Comprender estas vías evita confusiones alarmistas y orienta la estrategia técnica adecuada ante cualquier requerimiento legal.",
                        ],
                    },
                    {
                        "titulo": "CONAMED: conciliación, gestión inmediata y arbitraje médico",
                        "rotulos": [
                            "Naturaleza extrajudicial",
                            "Gestión inmediata",
                            "Etapa conciliatoria",
                            "Arbitraje y laudo",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Ruta procedimental ante la Comisión Nacional de Arbitraje Médico: orientación, gestión inmediata, conciliación y laudo arbitral.",
                        ),
                        "puntos": [
                            "La Comisión Nacional de Arbitraje Médico (CONAMED) es un órgano desconcentrado con autonomía técnica cuyo propósito es resolver conflictos entre usuarios y prestadores de servicios médicos mediante mecanismos alternativos gratuitos, confidenciales y especializados. Actúa de buena fe sin sustituir al Ministerio Público ni a los tribunales civiles, ofreciendo un foro técnico donde peritos médicos y abogados valoran la atención con menor desgaste temporal y emocional que un litigio judicial prolongado.",
                            "Cuando un paciente o familiar acude con un conflicto en curso —por ejemplo, demora en interconsulta, falta de información o desacuerdo sobre un alta—, la comisión puede activar la gestión inmediata. Esta vía busca soluciones ágiles y prácticas mediante comunicación directa con la institución hospitalaria para proteger la salud del paciente antes de que el diferendo escale a una queja formal o a un daño irreversible.",
                            "Si se admite una queja, la primera fase formal es la audiencia de conciliación. Aquí las partes dialogan con ayuda de un conciliador imparcial para explorar acuerdos voluntarios, que pueden incluir aclaraciones médicas, continuación de atención, reembolso de gastos o indemnización sin aceptar necesariamente culpa penal. Cuando se alcanza acuerdo, se firma un convenio conciliatorio que adquiere carácter jurídico de cosa juzgada y concluye definitivamente el conflicto.",
                            "Si la conciliación no prospera, ambas partes pueden optar voluntariamente por someter la controversia al arbitraje médico. Tras integrar expediente clínico, pruebas y dictamen médico institucional con peritaje técnico, CONAMED emite un laudo arbitral vinculante con efectos equivalentes a una sentencia judicial definitiva. Además, la comisión emite dictámenes técnicos periciales a solicitud de autoridades judiciales o ministeriales para esclarecer hechos en procesos externos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una audiencia de conciliación ante CONAMED por una queja de comunicación deficiente en hospitalización, el prestador considera que su tratamiento fue conforme a lex artis pero reconoce que el familiar no comprendió el pronóstico. ¿Cuál es una ventaja clave de la conciliación frente al litigio?",
                            "respuesta": "Permite aclarar con evidencia clínica la atención brindada, reparar la ruptura comunicacional, llegar a un acuerdo voluntario confidencial con valor de cosa juzgada sin admisión de culpa penal y evitar años de litigio judicial público y costoso.",
                        },
                    },
                    {
                        "titulo": "Peritaje médico independiente y análisis técnico sin sesgo retrospectivo",
                        "rotulos": [
                            "Estructura del dictamen",
                            "Fuentes normativas",
                            "Sesgo de retrospectiva",
                            "Valor probatorio",
                        ],
                        "puntos": [
                            "El peritaje médico es la opinión técnica fundamentada emitida por un especialista con conocimientos científicos vigentes para ilustrar a una autoridad judicial, arbitral o administrativa sobre si una atención cumplió la lex artis ad hoc. Su rigor exige imparcialidad estricta, metodología explícita y lenguaje claro comprensible para jueces y abogados que carecen de formación clínica, evitando juicios de valor morales o especulaciones sin sustento documental.",
                            "Un dictamen pericial sólido se estructura ordenadamente en identificación del caso, resumen cronológico fiel extraído exclusivamente de documentos verificables, análisis clínico-científico confrontando decisiones tomadas contra guías de práctica clínica y normas oficiales mexicanas vigentes en la fecha de los hechos (no guías publicadas años después), conclusiones numeradas precisas respondiendo a los cuestionamientos planteados y anexos bibliográficos de referencia.",
                            "Uno de los errores más frecuentes en evaluaciones médico-legales es el sesgo de retrospectiva (hindsight bias): juzgar como evidente o inexcusable un diagnóstico que solo resulta obvio una vez conocido el desenlace final o el resultado de la necropsia. El perito riguroso reconstruye qué información clínica, signos vitales y estudios estaban realmente disponibles para el médico en cada instante de la atención, valorando si sus hipótesis y acciones fueron razonables en ese momento.",
                            "Asimismo, el peritaje debe diferenciar con precisión una complicación inherente o conocida de un procedimiento bien indicado y ejecutado (como neumotórax tras biopsia pulmonar o sangrado tras paracentesis en cirrosis con hipertensión portal) de un evento atribuible a mala práctica. Evaluar también la oportunidad del reconocimiento y manejo de la complicación resulta determinante para concluir sobre diligencia profesional.",
                        ],
                    },
                    {
                        "titulo": "Consentimiento informado válido y excepciones normativas",
                        "rotulos": [
                            "Proceso comunicativo",
                            "Elementos obligatorios",
                            "Revocación y rechazo",
                            "Excepción de urgencia",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-marco-legal-conamed",
                            "Requisitos de validez jurídica del consentimiento informado: información comprensible, voluntariedad, capacidad y testigos NOM-004.",
                        ),
                        "puntos": [
                            "El consentimiento informado no es un formulario burocrático para recolectar firmas apresuradas minutos antes de un procedimiento, sino un proceso dialógico de autonomía compartida donde el paciente comprende su diagnóstico, naturaleza de la intervención propuesta, beneficios esperables, riesgos frecuentes y graves específicos, alternativas disponibles (incluida la opción de no tratar) y consecuencias probables de cada elección. La firma únicamente documenta que esa conversación genuina tuvo lugar.",
                            "Conforme a la NOM-004-SSA3-2012 y el Reglamento de la Ley General de Salud en Materia de Prestación de Servicios de Atención Médica, la carta de consentimiento informado escrita es obligatoria para ingreso hospitalario, cirugía, anestesia, procedimientos diagnósticos o terapéuticos de riesgo (endoscopia, catéter venoso central, punción lumbar, toracocentesis, biopsia), transfusiones, investigación clínica, amputación o necropsia. Debe contener institución, fecha, procedimiento, riesgos y beneficios, facultad de revocación, firma del paciente o representante y firma de dos testigos.",
                            "Todo paciente adulto con capacidad decisional tiene derecho a revocar un consentimiento previo o rechazar un tratamiento propuesto —como una transfusión sanguínea o hemodiálisis— aunque el médico considere que ello aumenta el riesgo de muerte. En tal caso debe verificarse comprensión real libre de coerción, informar consecuencias de manera respetuosa, ofrecer alternativas razonables (ej. manejo sin hemoderivados) y documentar la negativa mediante firma informada o constancia con testigos.",
                            "Los formatos genéricos 'en blanco' que autorizan 'cualquier procedimiento futuro que el médico considere necesario' carecen de validez jurídica real frente a complicaciones específicas previsibles. La única excepción legítima para omitir consentimiento escrito previo es la urgencia médica calificada con riesgo inminente para la vida o integridad funcional cuando el paciente no puede decidir y no existe representante legal localizable, dejando constancia escrita justificada y firmada preferentemente por dos médicos.",
                        ],
                    },
                    {
                        "titulo": "Defensa del expediente clínico: blindaje documental y errores frecuentes",
                        "rotulos": [
                            "Presunción probatoria",
                            "Integridad cronológica",
                            "Errores vulnerables",
                            "Aclaración sin alteración",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Estándares de defensa documental del expediente clínico bajo la NOM-004-SSA3-2012 frente a auditorías y peritajes.",
                        ),
                        "puntos": [
                            "En una auditoría de calidad, queja ante CONAMED o litigio judicial, el expediente clínico constituye la prueba documental reina. El juez o perito no estuvo presente en la habitación ni conoce tus intenciones mentales: su reconstrucción histórica depende casi íntegramente de lo que quedó asentado con precisión contemporánea. Si un signo vital, una explicación pronóstica o una interconsulta no figuran en el expediente, jurídicamente resulta sumamente difícil demostrar que ocurrieron.",
                            "La defensa sólida inicia desde la nota de ingreso y cada evolución diaria: registra fecha y hora exactas, signos vitales completos, hallazgos objetivos positivos y negativos pertinentes, razonamiento clínico que justifica por qué solicitas o difieres un estudio, información brindada al paciente o familia, respuesta a tratamientos previos, plan de contingencia ante deterioro y firma autógrafa o electrónica con nombre completo y cédula profesional verificable.",
                            "Entre las fallas documentales más frecuentes que destruyen la defensa de un médico diligente destacan el 'copiar y pegar' acrítico de notas electrónicas que arrastra datos contradictorios o vencidos, el uso de abreviaturas ambiguas, omitir la hora en alertas críticas de enfermería o interconsultas, carecer de trazabilidad en el seguimiento de resultados de laboratorio pendientes y escribir juicios peyorativos, sarcasmos o reproches dirigidos hacia pacientes, familiares o colegas.",
                            "Jamás alteres, borres, arranques hojas ni agregues inserciones retroactivas simulando fechas pasadas cuando surge un evento adverso o una queja: la manipulación documental destruye la credibilidad global de todo el expediente y puede configurar delito de falsificación. Si adviertes una omisión o imprecisión real en una nota previa, agrega una nota aclaratoria fechada y firmada en el momento actual explicando transparentemente la corrección.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tres días después de una complicación grave en piso, un residente detecta que olvidó documentar la reevaluación nocturna que sí realizó a las 02:30 h y piensa insertarla en el renglón en blanco de esa fecha. ¿Qué riesgo legal implica y cuál es la conducta correcta?",
                            "respuesta": "Insertar texto retroactivo en apariencia contemporánea constituye alteración documental grave que invalida la credibilidad del expediente. Lo correcto es redactar una nota aclaratoria o adenda con fecha y hora actuales, indicando explícitamente que corresponde a un hecho ocurrido a las 02:30 h de la fecha previa, sin tachar ni modificar registros originales.",
                        },
                    },
                    {
                        "titulo": "Divulgación honesta del error, evento adverso y manejo de la crisis",
                        "rotulos": [
                            "Comunicación abierta",
                            "Segunda víctima",
                            "Gestión del riesgo",
                            "Asesoría legal oportuna",
                        ],
                        "puntos": [
                            "La evidencia de seguridad del paciente demuestra que ocultar un error médico o adoptar una postura evasiva y hostil incrementa exponencialmente la probabilidad de demandas judiciales, mientras que la divulgación oportuna, honesta y empática (open disclosure) reduce litigiosidad y protege la confianza. Ante un evento adverso prevenible, el equipo debe estabilizar primero al paciente, revisar hechos objetivos con la jefatura y comunicar qué ocurrió, qué se hará para mitigar daños y qué medidas evitarán su repetición.",
                            "La disculpa empática por el sufrimiento o daño vivido —diferente de especular apresuradamente sobre culpas legales de terceros— constituye un acto ético humanizante que los familiares valoran profundamente. Al sostener la conversación evita atribuir responsabilidades a enfermería u otros servicios frente al paciente, documenta de forma neutral y cronológica los hechos clínicos en el expediente y mantén seguimiento continuo de las necesidades del enfermo.",
                            "Todo médico involucrado en un evento adverso grave o en una queja formal puede experimentar el fenómeno de la 'segunda víctima': ansiedad aguda, insomnio, duda clínica paralizante y aislamiento. Las instituciones responsables ofrecen contención psicológica confidencial, acompañamiento de pares y revisión técnica no punitiva mediante sesiones de análisis causa-raíz enfocadas en fallas sistémicas y no en chivos expiatorios individuales.",
                            "Finalmente, al recibir una notificación formal de CONAMED, Ministerio Público o juzgado, el internista debe conservar serenidad, abstenerse de responder impulsivamente o entregar copias sueltas sin control institucional, recabar copia certificada e íntegra del expediente conforme a norma, verificar su seguro de responsabilidad profesional y buscar de inmediato asesoría conjunta de abogado sanitario y perito médico calificado respetando los plazos legales de contestación.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Referencia rápida médico-legal para el internista R4",
                    "columnas": ["Elemento", "Definición operativa", "Punto crítico de defensa"],
                    "filas": [
                        ["Obligación de medios", "Compromiso de diligencia y ciencia, no de curación", "El mal resultado aislado no prueba mala práctica"],
                        ["Lex artis ad hoc", "Estándar técnico según tiempo, lugar e insumos", "Documentar limitaciones institucionales reales"],
                        ["Conciliación CONAMED", "Acuerdo voluntario, gratuito y confidencial", "Convenio firmado equivale a cosa juzgada"],
                        ["Arbitraje CONAMED", "Procedimiento técnico vinculante con peritaje", "Laudo con fuerza de sentencia judicial"],
                        ["NOM-004-SSA3-2012", "Prueba documental central del acto médico", "Notas contemporáneas, sin tachaduras ni adendas ocultas"],
                    ],
                },
                "banderas_rojas": [
                    "Alterar, tachar o insertar texto retroactivo en el expediente clínico después de un evento adverso o una notificación legal.",
                    "Usar cartas genéricas 'en blanco' de consentimiento informado sin especificar riesgos graves propios del procedimiento ni recabar testigos.",
                    "Copiar y pegar notas electrónicas diarias arrastrando hallazgos contradictorios, omisiones de seguimiento o abreviaturas ambiguas.",
                    "Contestar una notificación de queja formal sin asesoría jurídica especializada o fuera de los plazos perentorios establecidos.",
                ],
                "perlas": [
                    "La responsabilidad médica exige cuatro elementos probados: deber de atención, conducta culpable (impericia/negligencia/imprudencia), daño y nexo causal.",
                    "La lex artis ad hoc siempre evalúa lo que era razonable hacer en el momento y lugar exactos de la atención, nunca con sesgo de retrospectiva.",
                    "La conciliación ante CONAMED resuelve la mayoría de conflictos de manera gratuita y confidencial evitando años de litigio judicial.",
                    "El consentimiento informado es un proceso de diálogo autónomo; la hoja firmada es únicamente su constancia documental.",
                    "En un peritaje médico, las complicaciones inherentes bien reconocidas y oportunamente tratadas se distinguen claramente de la mala práctica.",
                    "Ante un evento adverso, prioriza estabilizar al paciente, comunicar con honestidad empática y documentar hechos objetivos sin culpar ni especular.",
                ],
            },
            "guion": {
                "entrada": "Continuamos en R4 Bloque 5 con un tema indispensable para tu ejercicio autónomo: marco médico-legal, responsabilidad profesional, mecanismos de CONAMED, peritaje médico y defensa rigurosa del expediente clínico.",
                "puentes": [
                    "Primero delimitaremos la obligación de medios, la lex artis ad hoc y los cuatro elementos jurídicos necesarios para acreditar mala práctica.",
                    "Ahora recorreremos el funcionamiento de CONAMED desde la gestión inmediata hasta la conciliación y el arbitraje vinculante.",
                    "Revisemos cómo se elabora un peritaje médico objetivo y cómo evitar el sesgo de retrospectiva al evaluar eventos adversos.",
                    "A continuación precisaremos qué hace jurídicamente válido un consentimiento informado y cuándo proceden sus excepciones.",
                    "Profundicemos en la defensa documental del expediente bajo la NOM-004-SSA3-2012 y los errores de redacción más peligrosos.",
                    "Cerraremos con la divulgación honesta del error, el cuidado de la segunda víctima y la respuesta serena ante notificaciones legales.",
                ],
                "cierre": "La mejor protección legal no es la medicina defensiva llena de estudios innecesarios, sino la excelencia técnica, la comunicación transparente y la documentación clínica honesta y contemporánea.",
            },
            "tarjetas": [
                card("¿Qué diferencia una obligación de medios de una obligación de resultados en Medicina Interna?", "La obligación de medios compromete al médico a aplicar ciencia, diligencia y recursos oportunos sin garantizar curación; un resultado adverso no implica mala práctica por sí solo."),
                card("¿Qué significa el concepto jurídico 'lex artis ad hoc' en un peritaje médico?", "El estándar de buena práctica médica adaptado a las circunstancias específicas de tiempo, lugar, nivel resolutivo, recursos disponibles y urgencia del caso."),
                card("¿Qué tres o cuatro elementos deben coexistir para configurar responsabilidad médica profesional?", "Deber profesional, daño comprobable, conducta culpable (impericia, negligencia, imprudencia o inobservancia normativa) y nexo causal directo entre conducta y daño."),
                card("¿Qué distingue a la impericia de la negligencia en el análisis de responsabilidad médica?", "Impericia es falta de conocimientos, destreza o actualización propios de la especialidad; negligencia es descuido, omisión o incumplimiento de un deber sabiendo cómo actuar."),
                card("¿Qué valor jurídico tiene un convenio firmado en la etapa de conciliación ante CONAMED?", "Adquiere fuerza jurídica de cosa juzgada y concluye definitivamente la controversia civil de forma gratuita, confidencial y sin admisión automática de culpa penal."),
                card("¿En qué consiste un laudo arbitral emitido por CONAMED y qué carácter posee?", "Es la resolución final tras un procedimiento voluntario de arbitraje médico con pruebas y peritaje; es vinculante y tiene efectos equivalentes a una sentencia judicial."),
                card("¿Qué es la 'gestión inmediata' dentro de los servicios que ofrece CONAMED?", "Mecanismo ágil de intervención temprana para resolver inconformidades activas en tiempo real y proteger la atención oportuna del paciente antes de formalizar una queja."),
                card("¿Qué es el sesgo de retrospectiva (hindsight bias) en un dictamen pericial médico?", "La tendencia errónea a juzgar como obvio o evitable un evento una vez conocido el desenlace final, ignorando la incertidumbre real que existía en el momento de decidir."),
                card("¿Qué características invalidan un formato genérico de consentimiento informado?", "Redactarlo 'en blanco' sin especificar el procedimiento, omitir riesgos frecuentes o graves particulares, no ofrecer alternativas o carecer de firma de dos testigos cuando aplica."),
                card("¿Cuál es la excepción legítima para realizar un procedimiento urgente sin consentimiento informado escrito?", "Urgencia médica con riesgo inminente para la vida o función cuando el paciente no puede decidir y no hay representante, dejando constancia escrita firmada preferentemente por dos médicos."),
                card("¿Cómo debe corregirse una omisión clínica advertida días después de un evento adverso sin alterar el expediente?", "Mediante una nota aclaratoria o adenda fechada y firmada en tiempo real actual, indicando a qué fecha/hora se refiere el hecho, sin tachaduras ni inserciones retroactivas."),
                card("¿A qué se refiere el concepto de 'segunda víctima' en seguridad del paciente?", "Al profesional de la salud que sufre impacto emocional, ansiedad o desgaste severo tras verse involucrado en un evento adverso grave o queja médica."),
            ],
            "preguntas": [
                preg(
                    "Un paciente diabético con sepsis grave fallece pese a reanimación adherida a guías y antibióticos oportunos en un hospital público que carece de hemodiálisis continua. En un eventual análisis legal, ¿qué concepto protege la evaluación justa de la conducta médica?",
                    [
                        "Evaluación conforme a la obligación de medios y la lex artis ad hoc considerando los recursos realmente disponibles en tiempo y lugar",
                        "Presunción automática de responsabilidad penal por todo fallecimiento en hospitalización",
                        "Obligación estricta de resultados que exige curación independientemente de la gravedad basal",
                        "Aplicación exclusiva de guías publicadas cinco años después de ocurrido el caso",
                    ],
                    0,
                    "La obligación del internista es de medios y se valora mediante lex artis ad hoc según circunstancias reales de tiempo, lugar e insumos disponibles.",
                ),
                preg(
                    "En una controversia médica sometida voluntariamente a CONAMED, las partes no logran acuerdo en la audiencia conciliatoria y deciden aceptar la etapa de arbitraje. ¿Qué característica tiene el laudo arbitral que emite la comisión?",
                    [
                        "Es una simple sugerencia amistosa que cualquiera de las partes puede ignorar sin consecuencias",
                        "Es una resolución vinculante con fuerza jurídica equivalente a una sentencia judicial definitiva",
                        "Solo aplica para determinar sanciones penales de prisión contra el médico",
                        "Obliga automáticamente al hospital a pagar la suma máxima solicitada sin requerir peritaje",
                    ],
                    1,
                    "El arbitraje médico ante CONAMED es voluntario para ingresar, pero su laudo final es vinculante y tiene eficacia jurídica similar a una sentencia.",
                ),
                preg(
                    "Un perito evalúa un caso de disección aórtica atípica inicialmente confundida con síndrome coronario y concluye que 'era obvio desde el primer dolor'. ¿Qué error metodológico está cometiendo?",
                    [
                        "Cumplimiento riguroso de la cadena de custodia probatoria",
                        "Aplicación correcta del principio de buena fe contractual",
                        "Sesgo de retrospectiva (hindsight bias), al evaluar el caso desde el desenlace ya conocido",
                        "Defensa técnica basada en la autonomía hospitalaria",
                    ],
                    2,
                    "El sesgo de retrospectiva distorsiona el peritaje al ignorar qué datos estaban realmente disponibles y qué incertidumbre existía en el instante de la decisión.",
                ),
                preg(
                    "Un médico de guardia omite solicitar hemocultivos y demora seis horas un antibiótico en un paciente con choque séptico manifiesto por descuido administrativo, contribuyendo a su deterioro. ¿Qué modalidad de culpa describe principalmente esta omisión?",
                    [
                        "Dolo directo eventual premeditado",
                        "Objeción de conciencia institucional",
                        "Caso fortuito completamente imprevisible",
                        "Negligencia médica por incumplir un deber básico de cuidado conocido",
                    ],
                    3,
                    "La negligencia ocurre cuando el médico conoce la conducta correcta pero omite ejecutarla por descuido, apatía o falta de diligencia oportuna.",
                ),
                preg(
                    "¿Cuál de las siguientes prácticas documentales representa la vulnerabilidad más grave ante una auditoría o queja formal en CONAMED?",
                    [
                        "Insertar retroactivamente párrafos en espacios en blanco simulando que se escribieron días antes",
                        "Redactar una adenda aclaratoria fechada y firmada el día actual precisando el evento previo",
                        "Documentar las limitaciones de insumos hospitalarios que retrasaron un estudio de imagen",
                        "Registrar los riesgos explicados y alternativas rechazadas por un paciente competente",
                    ],
                    0,
                    "Alterar o simular registros contemporáneos destruye la credibilidad integral del expediente y conlleva graves consecuencias legales y éticas.",
                ),
                preg(
                    "Un paciente Testigo de Jehová adulto, consciente y plenamente capaz rechaza de manera informada una transfusión de glóbulos rojos tras explicar riesgos mortales. ¿Cuál es la conducta jurídica y éticamente correcta?",
                    [
                        "Respetar el rechazo informado, documentar comprensión/alternativas con firma y testigos y optimizar manejo médico sin hemoderivados",
                        "Transfundir de inmediato en cuanto se duerma sin importar su negativa explícita previa",
                        "Solicitar que la enfermera firme un consentimiento genérico en representación del paciente",
                        "Darlo de alta automáticamente en estado grave sin ofrecer soporte clínico alternativo",
                    ],
                    0,
                    "La autonomía del adulto competente protege su derecho a rechazar tratamientos incluso vitales; debe optimizarse el soporte alternativo y documentarse rigurosamente.",
                ),
                preg(
                    "¿Cuál es un elemento indispensable en la redacción de un dictamen pericial médico de calidad ante una autoridad judicial?",
                    [
                        "Incluir juicios morales severos sobre la personalidad del médico acusado para dar énfasis",
                        "Sustentar las conclusiones únicamente en recuerdos verbales del demandante sin revisar el expediente",
                        "Confrontar cronológicamente los hechos documentados con normas oficiales y guías vigentes a la fecha de atención",
                        "Omitir cualquier complicación inherente al procedimiento para no confundir al juez",
                    ],
                    2,
                    "Un peritaje objetivo debe basarse en hechos documentales verificables contrastados con lex artis y literatura vigente en la fecha exacta del acto médico.",
                ),
                preg(
                    "Tras un error de dosificación farmacológica detectado en piso que causó lesión renal reversible, ¿qué estrategia reduce la litigiosidad y protege mejor la confianza ética?",
                    [
                        "Ocultar el error a la familia y culpar discretamente al servicio de enfermería",
                        "Evitar hablar con el paciente hasta recibir una demanda formal para no dar pistas",
                        "Eliminar la hoja de indicaciones original del expediente físico",
                        "Estabilizar primero al paciente, realizar divulgación honesta y empática de hechos objetivos con la jefatura y documentar las medidas correctivas",
                    ],
                    3,
                    "La divulgación honesta (open disclosure) centrada en seguridad del paciente y empatía es estándar ético moderno y reduce notablemente la escalada litigiosa.",
                ),
            ],
            "caso": {
                "titulo": "Auditoría CONAMED: defensa técnica y ética tras complicación de paracentesis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante una paracentesis terapéutica de gran volumen en un paciente con cirrosis Child C, ocurre hemoperitoneo tardío que requiere transfusión y estabilización. El hijo presenta una inconformidad formal alegando que nunca se le explicaron riesgos ni se vigiló al paciente. Revisas el expediente: notas de evolución completas y consentimiento específico firmado con dos testigos, pero faltó registrar la reevaluación de signos vitales de las 04:00 h que sí hiciste. ¿Qué haces con esa nota faltante?",
                        "opciones": [
                            {"t": "Escribirla en un renglón libre de las 04:00 h con pluma similar para que parezca contemporánea", "ok": False, "ir": "n1", "fb": "Falsificación documental gravísima: compromete todo el expediente y destruye tu defensa técnica."},
                            {"t": "Redactar una adenda aclaratoria fechada y firmada hoy señalando con transparencia el horario real en que se efectuó la revisión y los hallazgos", "ok": True, "ir": "n2", "fb": "Integridad documental irreprochable: preserva la credibilidad del expediente conforme a la NOM-004-SSA3-2012."},
                            {"t": "Ocultar esa hoja del expediente antes de enviarlo a la dirección jurídica", "ok": False, "ir": "n1", "fb": "Ilegal y antiético; agrava severamente cualquier procedimiento ante CONAMED o autoridades."},
                        ],
                    },
                    "n2": {
                        "texto": "Llega citatorio para audiencia de conciliación en CONAMED. El director sugiere que no pierdas tiempo revisando la guía y que mejor 'aceptes cualquier culpa para salir rápido'. ¿Cuál es tu decisión estratégica correcta?",
                        "opciones": [
                            {"t": "Preparar con asesoría jurídica sanitaria el expediente íntegro y soporte de guías vigentes (AASLD/EASL), demostrando que el sangrado fue una complicación inherente oportunamente manejada", "ok": True, "ir": "n3", "fb": "La conciliación basada en evidencia técnica distingue complicaciones inherentes de mala práctica y protege tu reputación profesional."},
                            {"t": "Acudir sin abogado ni expediente argumentando que 'todos los cirróticos sangran'", "ok": False, "ir": "n2", "fb": "La improvisación verbal sin respaldo documental debilita innecesariamente una defensa sólida."},
                            {"t": "Ignorar el citatorio porque CONAMED no impone pena de prisión", "ok": False, "ir": "n2", "fb": "Desaprovecha la vía conciliatoria gratuita y favorece que el familiar escale a un litigio civil o penal."},
                        ],
                    },
                    "n3": {
                        "texto": "En la audiencia, el familiar se muestra sobre todo dolido porque nadie le explicó con claridad qué es una complicación inherente de la hipertensión portal. ¿Cómo cierras el conflicto en la conciliación?",
                        "opciones": [
                            {"t": "Retarlo agresivamente y exigirle una disculpa pública por dudar de tu capacidad", "ok": False, "ir": "n3", "fb": "Rompe la mediación y empuja el caso hacia un litigio innecesario."},
                            {"t": "Firmar un convenio donde reconoces falsamente negligencia penal grave", "ok": False, "ir": "n3", "fb": "Injustificado cuando la atención cumplió lex artis ad hoc."},
                            {"t": "Explicar con empatía y claridad técnica lo ocurrido mostrando las notas contemporáneas y consentimiento específico, acordando cierre formal en convenio conciliatorio sin admisión de culpa penal", "ok": True, "ir": "fin", "fb": "Resolución ideal: el convenio adquiere valor de cosa juzgada y repara la confianza comunicacional."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto. Aplicaste integridad documental NOM-004, preparaste defensa basada en lex artis ad hoc y aprovechaste la conciliación de CONAMED con comunicación empática.",
                    },
                },
            },
            "guias": [
                {"nombre": "CONAMED — Comisión Nacional de Arbitraje Médico: Proceso de queja, conciliación y arbitraje", "anio": 2024, "url": "https://www.gob.mx/conamed"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-004-SSA3-2012, Del expediente clínico", "anio": 2012, "url": "https://www.dof.gob.mx/nota_detalle_popup.php?codigo=5272787"},
                {"nombre": "DOF — Ley General de Salud (Responsabilidad y derechos de los usuarios)", "anio": 2024, "url": "https://www.diputados.gob.mx/LeyesBiblio/pdf/LGS.pdf"},
                {"nombre": "AHRQ PSNet — Disclosure of Errors and Patient Safety Communication", "anio": 2024, "url": "https://psnet.ahrq.gov/primer/disclosure-errors"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b5-paliativos-no-oncologicos",
            "numero": 3,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Integración de cuidados paliativos tempranos en enfermedades no oncológicas",
            "subtitulo": "Insuficiencia cardiaca terminal, EPOC estadio IV, cirrosis descompensada, ERC sin diálisis y demencia avanzada",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Cuidados paliativos tempranos no oncológicos: IC terminal, EPOC IV, cirrosis, ERC conservadora y demencia FAST 7C",
            "preguntaInicial": "A diferencia del cáncer, las fallas orgánicas crónicas tienen trayectorias impredecibles con recuperaciones parciales tras cada crisis: ¿cómo identificas el momento exacto para integrar cuidados paliativos tempranos en insuficiencia cardiaca, EPOC IV, cirrosis, ERC avanzada y demencia sin esperar a la agonía?",
            "resumen": {
                "intro": "Históricamente, los cuidados paliativos quedaron restringidos a las últimas semanas del paciente oncológico. Sin embargo, en Medicina Interna la mayoría de quienes mueren con alta carga sintomática padecen insuficiencia cardiaca, EPOC grave, cirrosis descompensada, enfermedad renal crónica avanzada o demencia. Estas patologías siguen trayectorias fluctuantes que engañan el pronóstico y retrasan conversaciones vitales. Integrar cuidados paliativos tempranos en paralelo al tratamiento modificador de la enfermedad controla síntomas refractarios, evita hospitalizaciones fútiles y preserva dignidad sin acortar la supervivencia.",
                "secciones": [
                    {
                        "titulo": "Trayectorias no oncológicas, pregunta sorpresa y paliación temprana",
                        "rotulos": [
                            "Modelo integrado",
                            "Trayectorias clínicas",
                            "Pregunta sorpresa",
                            "Herramienta NECPAL/SPICT",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-paliativos-no-onco",
                            "Criterios de integración de cuidados paliativos tempranos en las cinco grandes trayectorias no oncológicas de Medicina Interna.",
                        ),
                        "puntos": [
                            "El modelo contemporáneo de cuidados paliativos abandona la visión secuencial antigua ('primero curar, luego paliar cuando ya no hay nada') para adoptar un enfoque concurrente e integrado desde el diagnóstico de enfermedad grave amenazante para la vida. En Medicina Interna, el tratamiento óptimo de insuficiencia cardiaca o cirrosis convive armónicamente con control de síntomas, soporte psicosocial al cuidador y planificación anticipada de decisiones mucho antes de la fase agónica.",
                            "Mientras el cáncer suele mostrar declive funcional sostenido y predecible en meses, las fallas orgánicas mayores (insuficiencia cardiaca, EPOC, cirrosis) presentan un patrón de meseta descendente salpicado de descompensaciones agudas potencialmente mortales seguidas de recuperaciones incompletas. Por contraste, la demencia y la fragilidad extrema cursan con deterioro lento y prolongado durante años con alta dependencia basal. Esperar certeza absoluta de muerte inminente garantiza llegar demasiado tarde.",
                            "Para vencer la parálisis pronóstica, los internistas utilizan la 'pregunta sorpresa': ¿le sorprendería que este paciente falleciera en los próximos 6 a 12 meses? Una respuesta negativa —combinada con hospitalizaciones recurrentes, pérdida ponderal involuntaria, deterioro funcional (ECOG >=3 o Karnofsky <=50 %) o sobrecarga del cuidador— posee utilidad pragmática sobresaliente para desencadenar conversación sobre metas de cuidado e interconsulta paliativa.",
                            "Herramientas estructuradas como NECPAL o SPICT sistematizan indicadores generales (vulnerabilidad clínica, demanda de atención no programada, síndrome de fragilidad) y específicos de órgano para detectar necesidades paliativas en consulta y pase de visita. Su empleo habitual transforma los cuidados paliativos en una competencia nuclear de Medicina Interna (paliativos primarios), reservando al equipo especializado para síntomas refractarios o dilemas complejos.",
                        ],
                    },
                    {
                        "titulo": "Insuficiencia cardiaca terminal: síntomas, inotrópicos y desfibriladores",
                        "rotulos": [
                            "Criterios I NEED HELP",
                            "Control de disnea",
                            "Inotrópicos paliativos",
                            "Desactivación de DAI",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-paliativos-no-oncologicos",
                            "Integración visual de cuidados paliativos tempranos: criterios de derivación en IC, EPOC IV, cirrosis, ERC conservadora y demencia.",
                        ),
                        "puntos": [
                            "En insuficiencia cardiaca con fracción de eyección reducida o preservada, la derivación paliativa temprana debe considerarse ante clase funcional NYHA III–IV persistente, intolerancia a terapia médica dirigida por guías, >=2 hospitalizaciones en el último año, caquexia cardiaca o signos de alarma de la regla mnemotécnica I NEED HELP (inotrópicos, NYHA avanzada, disfunción orgánica terminal, descargas frecuentes de DAI, hipotensión persistente).",
                            "El tratamiento de la disnea, fatiga, edema y ansiedad no se limita a suspender fármacos cardiológicos; al contrario, mantener diuréticos de asa bien titulados suele ser la intervención paliativa más potente para aliviar ortopnea y congestión. Cuando la disnea persiste pese a descongestión óptima, dosis bajas de opioides (morfina oral o IV titular) y oxígeno solo si hay hipoxemia documentada brindan alivio significativo sin empeorar el pronóstico.",
                            "En pacientes seleccionados no candidatos a trasplante ni asistencia ventricular duradera, el uso de inotrópicos continuos ambulatorios (milrinona o dobutamina) puede emplearse como estrategia paliativa para reducir disnea e ingresos hospitalarios, aceptando conscientemente mayor riesgo arrítmico y menor supervivencia teórica. Esta decisión exige consentimiento informado explícito sobre metas de confort y acompañamiento estrecho en domicilio.",
                            "Un imperativo ético frecuentemente olvidado en planta es revisar dispositivos cardiacos implantables al acercarse el final de la vida. Desactivar las descargas de un desfibrilador automático implantable (DAI) mediante reprogramación o imán en agonía evita choques dolorosos e inútiles que traumatizan al paciente y su familia; esta desactivación no equivale a eutanasia ni apaga el marcapasos antibradicardia cuando este aporta confort.",
                        ],
                    },
                    {
                        "titulo": "EPOC estadio IV: disnea refractaria, oxigenoterapia y opioides",
                        "rotulos": [
                            "Criterios de gravedad",
                            "Opioides en disnea",
                            "Ventilación no invasiva",
                            "Medidas no farmacológicas",
                        ],
                        "puntos": [
                            "Los pacientes con EPOC estadio GOLD IV presentan una carga de disnea, tos, ansiedad y aislamiento social comparable o superior a la del cáncer pulmonar avanzado. Indicadores para integrar paliación temprana incluyen VEF1 <30 %, requerimiento crónico de oxígeno domiciliario, hipercapnia persistente, >=2 exacerbaciones graves anuales con hospitalización, pérdida ponderal o escala mMRC 3–4 pese a broncodilatación máxima y rehabilitación.",
                            "Ante disnea refractaria que limita actividades básicas, las guías GOLD y ATS respaldan dosis bajas de opioides de liberación inmediata o prolongada (ej. morfina 2.5–5 mg VO c/4–6 h ajustada cuidadosamente según función renal y tolerancia). Los opioides modulan la percepción central de disnea y ansiedad respiratoria; iniciados a dosis bajas con vigilancia estrecha rara vez causan depresión respiratoria clínicamente relevante y mejoran sustancialmente la calidad de vida.",
                            "Intervenciones sencillas de alto impacto incluyen ventilador de mano dirigido al rostro (estimulación trigeminal fresca que disminuye la disnea percibida), posicionamiento erguido con apoyo anterior, rehabilitación respiratoria adaptada, terapia cognitivo-conductual para pánico respiratorio y tratamiento de depresión o ansiedad comórbidas con ISRS o benzodiacepinas cautelosas solo como coadyuvantes.",
                            "La ventilación no invasiva domiciliaria o en exacerbaciones tardías debe alinearse con metas explícitas: en muchos pacientes alivia la hipercapnia sintomática y permite despedirse con lucidez, mientras que en otros resulta claustrofóbica e intolerable. Conversar anticipadamente sobre preferencias de intubación evita decisiones traumáticas durante una insuficiencia respiratoria aguda de madrugada en urgencias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente con EPOC GOLD IV domiciliario, SpO2 90 % con oxígeno 2 L/min, mMRC 4 y pánico nocturno presenta disnea incapacitante pese a triple terapia inhalada óptima y esteroides descartada infección. ¿Qué intervención farmacológica de primera línea alivia su disnea refractaria?",
                            "respuesta": "Iniciar morfina oral de liberación inmediata a dosis muy bajas (2.5–5 mg VO según tolerancia y función renal) vigilando sedación y estreñimiento (profilaxis con laxante), junto con ventilador facial y técnicas de control del pánico respiratorio.",
                        },
                    },
                    {
                        "titulo": "Cirrosis descompensada: paliación paralela al trasplante hepático",
                        "rotulos": [
                            "Compatibilidad con trasplante",
                            "Ascitis y prurito",
                            "Seguridad farmacológica",
                            "Encefalopatía y sangrado",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-paliativos-no-onco",
                            "Manejo sintomático seguro en cirrosis descompensada y compatibilidad concurrente con evaluación de trasplante hepático.",
                        ),
                        "puntos": [
                            "Uno de los mitos más dañinos en hepatología es creer que la evaluación para trasplante hepático excluye los cuidados paliativos. La guía AASLD establece explícitamente que todo paciente con cirrosis descompensada (Child-Pugh C, MELD >=15–20, ascitis refractaria, síndrome hepatorrenal, encefalopatía recurrente o sangrado variceal) debe recibir atención paliativa concurrente, ya que muchos fallecen en lista de espera o presentan una carga sintomática devastadora.",
                            "El manejo sintomático en cirrosis requiere rigor farmacológico para no precipitar descompensación hepática ni encefalopatía. Los AINE están estrictamente contraindicados por riesgo de hemorragia digestiva, lesión renal y retención de sodio. El paracetamol es seguro como analgésico de base en dosis reducida (<=2 g/día en abstinencia). Para dolor moderado a grave, los opioides deben titularse lentamente con intervalos prolongados (hidromorfona o fentanilo preferidos sobre morfina por menor acumulación) siempre acompañados de lactulosa ajustada para evitar estreñimiento.",
                            "Para la ascitis refractaria en no candidatos a TIPS o trasplante, las paracentesis evacuatorias seriadas o, en contextos paliativos seleccionados con esperanza de vida limitada, catéteres abdominales tunelizados permiten controlar tensión y disnea en domicilio. El prurito colestásico se aborda secuencialmente con colestiramina, rifampicina (vigilando función hepática), naltrexona (no si usa opioides) o sertralina según tolerancia.",
                            "Ante riesgo elevado de sangrado variceal masivo en fase terminal no candidato a endoscopia invasiva, resulta prudente preparar un plan anticipado de crisis en casa o piso (paños oscuros para reducir impacto visual, acceso rápido a midazolam/opioide para sedación paliativa de confort si se presenta hemorragia catastrófica) y sostener conversaciones honestas con la familia sobre el significado de la encefalopatía terminal.",
                        ],
                    },
                    {
                        "titulo": "ERC estadio 5 sin diálisis: manejo renal conservador integral",
                        "rotulos": [
                            "Candidatos a conservador",
                            "Uremia y prurito",
                            "Opioides seguros en ERC",
                            "Sobrevida comparable",
                        ],
                        "puntos": [
                            "En adultos mayores frágiles (>75–80 años) con multimorbilidad grave, cardiopatía avanzada o demencia, iniciar hemodiálisis crónica no siempre prolonga la supervivencia y con frecuencia reduce días libres de hospital, acelera pérdida de independencia y multiplica hipotensión intradialítica. Las guías KDIGO 2024 reconocen el manejo renal conservador integral como una alternativa activa, ética y basada en evidencia —nunca sinónimo de 'no hacer nada'— mediante toma de decisiones compartida.",
                            "El manejo conservador mantiene seguimiento nefrológico e internista activo para controlar volumen con diuréticos de asa, corregir acidosis metabólica sintomática, manejar anemia según metas de confort, vigilar hiperkalemia con quelantes tolerables y ajustar fármacos conforme cae la TFG. La meta vira de perseguir cifras analíticas perfectas a maximizar días con buena calidad de vida y menor carga terapéutica.",
                            "La elección segura de opioides resulta crítica en enfermedad renal crónica avanzada (TFG <30 mL/min). Deben evitarse morfina, codeína, tramadol y meperidina por acumulación de metabolitos activos neurotóxicos capaces de inducir mioclonías, delirium e hiperalgesia. Las opciones preferidas de mayor perfil de seguridad son fentanilo, buprenorfina y, con ajuste cuidadoso, hidromorfona u oxicodona monitorizando sedación.",
                            "El prurito urémico refractario deteriora gravemente el sueño y el ánimo: además de emoliencia intensiva y control de hiperfosfatemia, las terapias respaldadas incluyen gabapentina o pregabalina a dosis renales muy bajas (ej. gabapentina 100 mg post-dosis/noche ajustada) y difelikefalina donde esté disponible. El síndrome de piernas inquietas y la xerostomía requieren igualmente atención dirigida en cada consulta.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 81 años con ERC G5 (TFG 9 mL/min), fragilidad severa y demencia moderada presenta dolor neuropático severo y mioclonías tras recibir morfina oral en urgencias. ¿Por qué ocurrió y qué opioide sustituye con mayor seguridad?",
                            "respuesta": "Ocurrió por acumulación de metabolitos neurotóxicos de la morfina (M3G/M6G) ante falla renal severa. Debe suspenderse la morfina, hidratar cuidadosamente si tolera y cambiar a fentanilo o buprenorfina (con rotación equianalgésica reducida), evitando codeína, tramadol y meperidina.",
                        },
                    },
                    {
                        "titulo": "Demencia avanzada: escala FAST, disfagia y alimentación de confort",
                        "rotulos": [
                            "Criterios FAST >=7C",
                            "Alimentación sin PEG",
                            "Evitar antibióticos fútiles",
                            "Soporte al cuidador",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-paliativos-no-oncologicos",
                            "Planificación de confort en demencia avanzada: escala FAST >=7C, rechazo de sonda PEG y prevención del colapso del cuidador.",
                        ),
                        "puntos": [
                            "La demencia avanzada constituye una enfermedad terminal caracterizada por pérdida irreversible de la comunicación verbal inteligible, dependencia total para actividades básicas, incontinencia doble e incapacidad para deambular sin apoyo. El umbral clásico para considerar elegibilidad paliativa corresponde al estadio FAST >=7C, especialmente cuando se añaden complicaciones como neumonía por aspiración recurrente, úlceras por presión grado III–IV, sepsis urinaria o pérdida ponderal >10 % en seis meses.",
                            "La disfagia progresiva y el rechazo al alimento representan el hito clínico que desencadena mayor angustia familiar y solicitudes de sonda de gastrostomía (PEG). Sin embargo, múltiples revisiones sistemáticas (incluyendo Cochrane) y sociedades de geriatría confirman que la PEG en demencia avanzada NO prolonga la supervivencia, NO previene la neumonía por aspiración, NO mejora la cicatrización de úlceras y sí incrementa agitación, sujeción física, infecciones locales y visitas a urgencias. La alimentación oral asistida de confort es superior.",
                            "Durante las intercurrencias infecciosas (neumonía, infección urinaria) y el delirium final, las hospitalizaciones frecuentes suelen acelerar la desorientación, la contención mecánica y la pérdida funcional sin mejorar sobrevida. Cuando las metas de cuidado privilegian confort, el tratamiento en domicilio o residencia evitando accesos venosos invasivos y antibióticos fútiles resulta apropiado, manteniendo higiene, analgesia y cuidado del dolor (escala PAINAD para pacientes no verbales).",
                            "El síndrome de colapso del cuidador (burnout) afecta silenciosamente a familiares que sostienen cuidados continuos durante años. El internista debe evaluar carga del cuidador en cada consulta, validar su agotamiento sin culpas, articular grupos de apoyo, relevos domiciliarios y trabajo social, y preparar anticipadamente el proceso de duelo evitando que la familia llegue desamparada a una guardia de urgencias.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía de activación paliativa temprana por enfermedad no oncológica",
                    "columnas": ["Patología", "Indicador clave de derivación", "Intervención paliativa prioritaria"],
                    "filas": [
                        ["IC terminal", "NYHA III-IV, I NEED HELP, >=2 ingresos/año", "Diuréticos óptimos, opioide bajo, desactivar DAI"],
                        ["EPOC estadio IV", "VEF1 <30 %, O2 domiciliario, mMRC 3-4", "Morfina oral baja, ventilador facial, plan de intubación"],
                        ["Cirrosis descompensada", "Child C, MELD >=15-20, ascitis refractaria", "Paliación concurrente a trasplante, evitar AINE"],
                        ["ERC sin diálisis", "TFG <15, fragilidad severa/multimorbilidad", "Manejo conservador, fentanilo/buprenorfina (no morfina)"],
                        ["Demencia avanzada", "FAST >=7C, disfagia, infecciones recurrentes", "Alimentación oral de confort (no PEG), escala PAINAD"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener activas las descargas de un desfibrilador automático implantable (DAI) en un paciente en agonía o con adecuación terapéutica de confort.",
                    "Prescribir morfina, codeína, tramadol o meperidina en enfermedad renal crónica avanzada (TFG <30 mL/min) ignorando acumulación de metabolitos neurotóxicos.",
                    "Indicar sonda de gastrostomía (PEG) en demencia avanzada FAST >=7C bajo la creencia errónea de que previene aspiración o prolonga supervivencia.",
                    "Posponer la interconsulta a cuidados paliativos en cirrosis descompensada simplemente porque el paciente se encuentra en evaluación para trasplante hepático.",
                ],
                "perlas": [
                    "La pregunta sorpresa ('¿le sorprendería que fallezca en 6–12 meses?') es una herramienta simple y eficaz para activar paliación temprana.",
                    "Los cuidados paliativos tempranos en insuficiencia cardiaca y cirrosis coexisten con diuréticos, inotrópicos paliativos e incluso evaluación para trasplante.",
                    "En EPOC IV, dosis bajas de opioides orales y un ventilador facial alivian la disnea refractaria con alta seguridad clínica.",
                    "El manejo renal conservador integral en ancianos frágiles ofrece días libres de hospital comparables a la diálisis con menor carga terapéutica.",
                    "En demencia avanzada, utiliza la escala PAINAD para detectar dolor en pacientes no verbales y prioriza alimentación oral de confort sobre PEG.",
                    "El cuidado paliativo no está completo si no evalúa y previene activamente el síndrome de colapso del cuidador principal.",
                ],
            },
            "guion": {
                "entrada": "Hoy integramos una competencia esencial del internista contemporáneo: cuidados paliativos tempranos en enfermedades crónicas no oncológicas, mucho antes de los últimos días de vida.",
                "puentes": [
                    "Iniciemos comprendiendo las trayectorias no oncológicas y cómo usar la pregunta sorpresa junto con herramientas como NECPAL o SPICT.",
                    "En insuficiencia cardiaca terminal revisaremos el control de congestión, el uso paliativo de inotrópicos y la desactivación oportuna del DAI.",
                    "Ahora abordemos el EPOC estadio IV: manejo farmacológico con opioides a dosis bajas y alivios no farmacológicos para la disnea refractaria.",
                    "Pasemos a cirrosis descompensada, aclarando por qué la paliación es compatible con la lista de trasplante y cómo prescribir analgésicos con seguridad.",
                    "Revisemos la enfermedad renal crónica avanzada sin diálisis: manejo conservador integral y selección segura de opioides.",
                    "Cerraremos con demencia avanzada FAST >=7C, la evidencia contra la sonda PEG y el cuidado directo de la familia y del cuidador.",
                ],
                "cierre": "Cuando reconoces las trayectorias no oncológicas a tiempo, transformas los últimos meses o años del paciente de un ciclo agotador de urgencias a un periodo de dignidad, alivio real y acompañamiento cercano.",
            },
            "tarjetas": [
                card("¿Qué caracteriza a la trayectoria funcional típica de las fallas orgánicas crónicas (IC, EPOC, cirrosis)?", "Declive lento interrumpido por exacerbaciones agudas graves seguidas de recuperaciones parciales que dificultan predecir el momento exacto de fallecimiento."),
                card("¿En qué consiste la 'pregunta sorpresa' para identificar necesidades paliativas tempranas?", "'¿Le sorprendería que este paciente falleciera en los próximos 6 a 12 meses?'; una respuesta negativa activa evaluación de metas y paliación concurrente."),
                card("¿Qué acción debe realizarse con un desfibrilador automático implantable (DAI) al acercarse la fase agónica?", "Desactivar las terapias de choque/desfibrilación mediante reprogramación o imán para evitar descargas dolorosas e inútiles; no constituye eutanasia."),
                card("¿Cuál es el papel de los diuréticos de asa en los cuidados paliativos de la insuficiencia cardiaca terminal?", "Constituyen una de las medidas paliativas más eficaces para controlar ortopnea, edema y disnea congestiva, manteniéndose activos incluso en etapas avanzadas."),
                card("¿Qué dosis y vía farmacológica respalda GOLD para la disnea refractaria en EPOC estadio IV?", "Opioides a dosis bajas (ej. morfina oral de liberación inmediata 2.5–5 mg según tolerancia y TFG), vigilando sedación y profilaxis de estreñimiento."),
                card("¿Qué intervención física no farmacológica alivia la percepción cortical de disnea en EPOC avanzada?", "Un ventilador de mano dirigido al rostro, que estimula receptores trigeminales de flujo fresco y reduce la sensación de falta de aire."),
                card("¿Es compatible la derivación a cuidados paliativos con la evaluación activa para trasplante hepático en cirrosis?", "Sí; AASLD recomienda cuidados paliativos concurrentes en toda cirrosis descompensada (MELD >=15–20, Child C) incluso en lista de espera."),
                card("¿Qué analgésicos deben evitarse y cuáles se prefieren en cirrosis descompensada con ascitis o falla renal?", "Evitar AINE por hemorragia y nefropatía; paracetamol <=2 g/día en abstinencia y opioides titulados lentamente (hidromorfona o fentanilo) con lactulosa."),
                card("¿Por qué deben evitarse morfina, codeína y tramadol en ERC estadio 5 (TFG <30 mL/min)?", "Por acumulación de metabolitos neurotóxicos de excreción renal que provocan delirium, mioclonías, sedación prolongada e hiperalgesia; preferir fentanilo o buprenorfina."),
                card("¿Qué es el manejo renal conservador integral en pacientes mayores frágiles con ERC estadio 5?", "Alternativa activa centrada en metas de confort, control sintomático (volumen, prurito, anemia) y preservación de días libres de hospital sin diálisis."),
                card("¿Qué evidencia existe sobre la sonda de gastrostomía (PEG) en demencia avanzada (FAST >=7C)?", "No prolonga supervivencia, no previene neumonía por aspiración ni mejora úlceras por presión, pero sí aumenta agitación y complicaciones; se prefiere alimentación oral de confort."),
                card("¿Qué escala clínica se utiliza para evaluar dolor en pacientes con demencia avanzada no verbal?", "La escala PAINAD (Pain Assessment in Advanced Dementia), basada en respiración, vocalización, expresión facial, lenguaje corporal y consolabilidad."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 74 años con insuficiencia cardiaca FEVI 20 % y tres hospitalizaciones en 8 meses presenta hipotensión persistente, ortopnea y disnea NYHA IV pese a diuréticos. Porta un DAI sin descargas recientes. ¿Cuál es la intervención paliativa integral correcta?",
                    [
                        "Suspender diuréticos y planear reprogramación para apagar su marcapasos antibradicardia mientras se mantiene activa la desfibrilación",
                        "Mantener diuréticos optimizados, considerar opioides bajos para disnea, explorar metas de cuidado y discutir desactivación anticipada de choques del DAI",
                        "Diferir toda conversación sobre cuidados paliativos hasta que el paciente ingrese a intubación en UCI",
                        "Indicar que los cuidados paliativos únicamente se reservan para pacientes con cáncer metastásico",
                    ],
                    1,
                    "Optimizar congestión, aliviar disnea y conversar anticipadamente la desactivación de descargas del DAI evita choques dolorosos fútiles en fase final.",
                ),
                preg(
                    "¿Cuál es la ventaja principal de aplicar la pregunta sorpresa combinada con NECPAL o SPICT en consulta externa de Medicina Interna?",
                    [
                        "Predecir con exactitud de días la fecha de muerte para programar el alta hospitalaria",
                        "Sustituir totalmente el tratamiento etiológico de la enfermedad cardiaca o pulmonar",
                        "Identificar proactivamente a pacientes con trayectoria fluctuante que se benefician de paliación temprana en paralelo al tratamiento activo",
                        "Justificar la suspensión automática de todos los fármacos crónicos sin consenso familiar",
                    ],
                    2,
                    "La pregunta sorpresa rompe la parálisis pronóstica propia de enfermedades crónicas no oncológicas y permite integración temprana de metas de cuidado.",
                ),
                preg(
                    "Una mujer de 69 años con EPOC estadio IV (VEF1 24 %, oxígeno domiciliario 24 h) presenta disnea en reposo incapacitante y ansiedad severa pese a triple terapia inhalada, rehabilitación y ausencia de exacerbación infecciosa. ¿Qué estrategia añade mayor alivio sintomático respaldado por evidencia?",
                    [
                        "Duplicar indefinidamente las dosis de esteroides sistémicos orales sin plan de retiro",
                        "Indicar ventilador de mano dirigido al rostro y titular dosis bajas de morfina oral con laxante profiláctico",
                        "Intubar preventivamente para reposo muscular respiratorio en ausencia de acidosis hipercápnica",
                        "Administrar oxígeno de alto flujo indiscriminado buscando SpO2 de 100 %",
                    ],
                    1,
                    "Dosis bajas de opioides y estimulación facial con flujo de aire fresco alivian eficazmente la disnea refractaria en EPOC avanzada.",
                ),
                preg(
                    "Un varón de 61 años con cirrosis alcohólica Child C (MELD 22), ascitis refractaria y dolor lumbar crónico se encuentra en protocolo de trasplante hepático. ¿Cuál afirmación es correcta respecto a cuidados paliativos y analgesia?",
                    [
                        "Los cuidados paliativos están contraindicados hasta que sea rechazado formalmente del programa de trasplante",
                        "Debe prescribirse ibuprofeno o ketorolaco de horario porque evitan sedación hepática",
                        "Es elegible para paliación concurrente desde ahora; evitar AINE y limitar paracetamol <=2 g/día o titular opioides seguros con lactulosa",
                        "Se debe evitar toda analgesia opioide incluso ante dolor severo por el antecedente de consumo alcohólico",
                    ],
                    2,
                    "AASLD respalda paliación concurrente en cirrosis descompensada en lista de trasplante; los AINE están proscritos por riesgo hemorrágico y renal.",
                ),
                preg(
                    "Una paciente de 82 años con ERC G5 (TFG 10 mL/min), fragilidad extrema y multimorbilidad decide junto con su familia optar por manejo renal conservador sin hemodiálisis. Presenta prurito intenso y dolor articular grave. ¿Qué combinación es más segura?",
                    [
                        "Morfina oral estándar cada 4 h más naproxeno nocturno",
                        "Tramadol de liberación prolongada cada 8 h asociado a ketorolaco",
                        "Codeína oral asociada a antihistamínico anticolinérgico a dosis plena",
                        "Fentanilo o buprenorfina para dolor severo y emoliencia con gabapentina ajustada a dosis renal mínima para prurito",
                    ],
                    3,
                    "Fentanilo y buprenorfina evitan metabolitos neurotóxicos renales; gabapentinoides en dosis renales mínimas y emoliencia son eficaces contra prurito urémico.",
                ),
                preg(
                    "En una paciente de 86 años con demencia tipo Alzheimer estadio FAST 7C que presenta disfagia para líquidos y dos neumonías aspirativas en el último año, los familiares preguntan si colocar una sonda PEG prolongará su vida y evitará neumonías. ¿Cuál es la respuesta basada en evidencia?",
                    [
                        "No prolonga supervivencia ni previene broncoaspiración y aumenta agitación y complicaciones; la alimentación oral asistida de confort es la mejor opción",
                        "Sí previene completamente la aspiración de saliva y duplica la esperanza de vida a 5 años",
                        "Es obligatoria legalmente en todos los pacientes con demencia que bajan de peso",
                        "Se recomienda solo porque evita cualquier necesidad de cuidado oral diario",
                    ],
                    0,
                    "La evidencia sistemática demuestra que la PEG en demencia avanzada no mejora sobrevida ni previene aspiración y empeora la carga de complicaciones.",
                ),
                preg(
                    "¿Cuál es la conducta más útil para evaluar presencia e intensidad de dolor en un paciente con demencia avanzada incapaz de expresarse verbalmente?",
                    [
                        "Asumir que la demencia avanzada elimina completamente la percepción de dolor físico",
                        "Aplicar la escala conductual PAINAD (respiración, vocalización, facies, cuerpo y consolabilidad) antes y después de analgesia",
                        "Esperar a que el paciente solicite verbalmente analgésicos por su nombre",
                        "Utilizar exclusivamente la escala visual numérica del 0 al 10 explicada por escrito",
                    ],
                    1,
                    "La escala PAINAD permite cuantificar dolor indirectamente en pacientes no verbales y monitorizar respuesta a intervenciones analgésicas.",
                ),
                preg(
                    "¿Por qué los pacientes mayores con fragilidad extrema que eligen manejo renal conservador integral en lugar de hemodiálisis requieren seguimiento médico continuo?",
                    [
                        "Porque deben regresar mensualmente para intentar convencerlos de iniciar diálisis",
                        "Porque solo es válido legalmente cuando se realizan biopsias renales seriadas",
                        "Porque el manejo conservador trata activamente volumen, anemia, prurito, acidosis, apoyo al cuidador y planificación de crisis sin abandono",
                        "Porque la ley prohíbe suspender la consulta de nefrología hasta el fallecimiento",
                    ],
                    2,
                    "El manejo renal conservador es una modalidad activa de atención que maximiza calidad de vida y días libres de hospitalización mediante control sintomático experto.",
                ),
            ],
            "caso": {
                "titulo": "Consulta externa R4: paliación temprana en ERC G5 y demencia avanzada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta a una mujer de 83 años con enfermedad renal crónica estadio 5 (TFG 11 mL/min), insuficiencia cardiaca diastólica, demencia avanzada FAST 7C y dos ingresos por neumonía aspirativa en seis meses. Su hija cuidadora está visiblemente exhausta y pregunta si deben iniciar hemodiálisis y colocar una sonda de gastrostomía (PEG) para 'hacer todo lo posible'. ¿Cómo orientas el encuadre inicial?",
                        "opciones": [
                            {"t": "Programar ingreso inmediato para catéter de hemodiálisis y PEG porque siempre es obligatorio intervenir", "ok": False, "ir": "n1", "fb": "No prioriza metas de confort ni evidencia actual: en demencia FAST 7C y fragilidad extrema ambas medidas añaden cargas sin beneficio probado."},
                            {"t": "Explorar valores previos de la paciente, explicar honestamente la trayectoria avanzada y presentar manejo renal conservador y alimentación oral de confort como opciones activas", "ok": True, "ir": "n2", "fb": "Enfoque empático, basado en evidencia KDIGO y en medicina centrada en la persona."},
                            {"t": "Recomendar que no vuelva a consulta porque 'ya es un caso paliativo'", "ok": False, "ir": "n1", "fb": "El abandono terapéutico contradice los principios esenciales de los cuidados paliativos."},
                        ],
                    },
                    "n2": {
                        "texto": "La hija acepta el manejo conservador integral, pero refiere que su madre gime al movilizarla, duerme mal por prurito generalizado y recibió en urgencias una receta de morfina oral y naproxeno. ¿Qué ajuste farmacológico realizas?",
                        "opciones": [
                            {"t": "Suspender naproxeno y morfina por toxicidad renal/metabolitos neurotóxicos; iniciar buprenorfina o fentanilo bajo y emoliencia con gabapentina en dosis renal mínima", "ok": True, "ir": "n3", "fb": "Excelente farmacología clínica paliativa adaptada a ERC G5 y evaluación de dolor no verbal."},
                            {"t": "Duplicar la morfina oral y añadir tramadol cada 8 h para cubrir el dolor articular", "ok": False, "ir": "n2", "fb": "Alto riesgo de delirium grave, mioclonías y toxicidad neurológica en TFG 11 mL/min."},
                            {"t": "Suspender todo analgésico porque en demencia no se percibe el dolor", "ok": False, "ir": "n2", "fb": "Falso y dañino: la demencia no abole la nocicepción; se monitoriza con escala PAINAD."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de terminar la consulta, notas que la hija llora en silencio y dice no haber dormido más de tres horas continuas en cuatro meses. ¿Qué acción completa una atención paliativa de excelencia?",
                        "opciones": [
                            {"t": "Ignorar el llanto para mantener objetividad y agendar cita de rutina en seis meses", "ok": False, "ir": "n3", "fb": "Omite el síndrome de colapso del cuidador, factor mayor de reingresos innecesarios."},
                            {"t": "Sugerirle que renuncie a toda ayuda familiar porque nadie cuidará mejor que ella", "ok": False, "ir": "n3", "fb": "Aumenta culpa y riesgo de claudicación familiar."},
                            {"t": "Validar su esfuerzo, activar trabajo social/psicología y red de relevo domiciliario, entregar plan escrito de crisis sin traslados fútiles y citar en 2–4 semanas", "ok": True, "ir": "fin", "fb": "Cierre ejemplar que protege tanto a la paciente como a su cuidadora principal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste manejo renal conservador, evidencia contra PEG en demencia FAST 7C, rotación segura de opioides en ERC G5 y prevención del colapso del cuidador.",
                    },
                },
            },
            "guias": [
                {"nombre": "KDIGO — 2024 Clinical Practice Guideline for the Evaluation and Management of CKD", "anio": 2024, "url": "https://kdigo.org/guidelines/ckd-evaluation-and-management/"},
                {"nombre": "ESC — Guidelines for Acute and Chronic Heart Failure (Palliative Care)", "anio": 2023, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Acute-and-Chronic-Heart-Failure"},
                {"nombre": "GOLD — Global Strategy for Diagnosis, Management, and Prevention of COPD", "anio": 2025, "url": "https://goldcopd.org/"},
                {"nombre": "AASLD — Practice Guidance on Palliative Care and Symptom-Based Management in Decompensated Cirrhosis", "anio": 2022, "url": "https://www.aasld.org/practice-guidelines"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b5-equidad-genero-vulnerables",
            "numero": 4,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Equidad en salud, género y poblaciones vulnerables",
            "subtitulo": "Atención culturalmente competente, violencia familiar/de género en consulta y acceso a medicamentos esenciales",
            "minutos": 19,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Equidad e interseccionalidad, competencia cultural, detección segura de violencia (NOM-046) y acceso a medicamentos esenciales",
            "preguntaInicial": "Atiendes en consulta externa de Medicina Interna a una mujer indígena con diabetes descontrolada, barrera lingüística, hematomas antiguos en antebrazos e incapacidad económica para surtir insulina: ¿cómo integras competencia cultural, tamizaje seguro conforme a NOM-046 y estrategias reales de acceso farmacológico?",
            "resumen": {
                "intro": "La excelencia biomédica resulta insuficiente si ignora los determinantes sociales que impiden a un paciente diagnosticar, comprender o financiar su tratamiento. Como internista R4 en un sistema de salud profundamente diverso y desigual, enfrentarás brechas de género, barreras lingüísticas y culturales, violencia doméstica oculta detrás de motivos somáticos inespecíficos y pacientes que abandonan terapias esenciales por gasto de bolsillo. Esta lección articula herramientas prácticas de competencia cultural, detección y respuesta clínica bajo la NOM-046 y prescripción equitativa centrada en medicamentos esenciales.",
                "secciones": [
                    {
                        "titulo": "Determinantes sociales, equidad e interseccionalidad en Medicina Interna",
                        "rotulos": [
                            "Igualdad vs equidad",
                            "Determinantes sociales",
                            "Interseccionalidad",
                            "Evaluación en consulta",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-equidad-genero",
                            "Ejes integrados de equidad en salud: competencia cultural, perspectiva de género, NOM-046 y medicamentos esenciales.",
                        ),
                        "puntos": [
                            "Igualdad significa ofrecer idéntica intervención a todas las personas; equidad implica asignar recursos, tiempo y ajustes diferenciados según las barreras particulares de cada individuo para alcanzar oportunidades justas de salud. No basta con entregar una receta estándar a dos pacientes con HbA1c de 10 % si uno posee refrigerador, seguro médico y horario flexible, mientras el otro camina dos horas para llegar a la clínica y comparte un cuarto sin energía eléctrica estable.",
                            "La Organización Mundial de la Salud define los determinantes sociales de la salud como las condiciones en que las personas nacen, crecen, viven, trabajan y envejecen: ingreso, escolaridad, inseguridad alimentaria, vivienda, transporte, acceso a agua potable y redes comunitarias. Estos factores explican una proporción sustancial de los reingresos evitables en insuficiencia cardiaca, descontrol metabólico y sepsis tardía atendidos diariamente en nuestros pisos hospitalarios.",
                            "El enfoque de interseccionalidad reconoce que las desigualdades no actúan como compartimentos aislados sino que se potencian entre sí. Una mujer mayor indígena con discapacidad y pobreza extrema enfrenta barreras acumulativas distintas a las de un varón urbano con ingresos similares. Adoptar una mirada interseccional permite abandonar explicaciones simplistas de 'paciente no adherente' o 'incumplidor' y preguntar en cambio qué obstáculo estructural impide realmente seguir el plan terapéutico.",
                            "Integrar preguntas breves de tamizaje social en la historia clínica —seguridad alimentaria, capacidad real de adquirir fármacos, apoyo de transporte, alfabetización en salud y entorno seguro en casa— requiere apenas dos minutos adicionales pero transforma por completo la eficacia del plan terapéutico. Vincular oportunamente con trabajo social, nutrición comunitaria y programas gubernamentales es parte integral de la responsabilidad del internista.",
                        ],
                    },
                    {
                        "titulo": "Atención culturalmente competente y superación de barreras lingüísticas",
                        "rotulos": [
                            "Humildad cultural",
                            "Intérpretes calificados",
                            "Medicina tradicional",
                            "Alfabetización en salud",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-equidad-genero-helsinki",
                            "Aplicación clínica de competencia cultural, perspectiva de género, equidad farmacológica y principios éticos universales.",
                        ),
                        "puntos": [
                            "La humildad y competencia cultural consisten en reconocer los propios sesgos inconscientes, evitar estereotipos sobre grupos étnicos, rurales o migrantes y explorar con respeto genuino cómo comprende el paciente su enfermedad. En México, millones de personas hablan una lengua indígena y poseen cosmovisiones propias sobre salud, cuerpo y familia; ignorar esa realidad genera desconfianza histórica, diagnósticos erróneos y abandono precoz del seguimiento médico.",
                            "Ante una barrera lingüística significativa, el estándar ético y de seguridad exige recurrir a intérpretes médicos calificados, presenciales o remotos, o material visual validado. Utilizar a hijos menores de edad o al acompañante sospechoso de ejercer violencia como traductor constituye un grave error clínico: distorsiona síntomas íntimos, invierte roles familiares y bloquea la revelación de abusos o decisiones sensibles de salud sexual y reproductiva.",
                            "Respecto a herbolaria y medicina tradicional, la confrontación burlona o prohibicionista empuja al paciente a ocultar su consumo. Una actitud respetuosa pregunta abiertamente qué remedios, tés o prácticas complementarias utiliza, distingue entre prácticas inocuas integrables (como infusiones sin toxicidad) y sustancias peligrosas con interacciones hepáticas, renales o farmacológicas concretas (ej. productos contaminados con esteroides o metales pesados), y negocia acuerdos realistas.",
                            "Para mejorar la comprensión con baja alfabetización en salud resulta esencial aplicar lenguaje llano libre de jerga técnica, pictogramas para horarios farmacológicos y la técnica de verificación 'enseñanza de vuelta' (teach-back): pedir amablemente al paciente que explique con sus propias palabras cómo tomará sus medicamentos y qué signos de alarma lo harán regresar a urgencias.",
                        ],
                    },
                    {
                        "titulo": "Sesgos de género y atención digna a diversidad sexual y migrantes",
                        "rotulos": [
                            "Sesgos diagnósticos",
                            "Enfoque de género",
                            "Diversidad sexual",
                            "Población migrante",
                        ],
                        "puntos": [
                            "Los sesgos de género en Medicina Interna producen daños medibles y bien documentados. En cardiopatía isquémica aguda, las mujeres con mayor frecuencia reciben retrasos en el triaje, menor prescripción de estatinas o revascularización y atribución prematura de síntomas como 'ansiedad'. De forma paralela, existen disparidades en la valoración del dolor crónico y en el diagnóstico oportuno de enfermedades autoinmunes o trastornos del ánimo en varones que evitan consultar por mandatos de masculinidad rígidos.",
                            "La atención afirmativa e inclusiva para personas LGBTQ+ comienza por prácticas sencillas pero transformadoras: emplear el nombre elegido y pronombres respetuosos, formular preguntas de historia sexual abiertas y no heteronormativas, evitar asumir automáticamente prácticas de riesgo o patologizar identidades, y garantizar tamizaje preventivo adaptado a la anatomía presente (ej. tamizaje cervical en hombres trans con cuello uterino, salud cardiovascular y ósea).",
                            "Las personas en movilidad humana o migrantes enfrentan barreras jurídicas, xenofobia, trauma psicológico y discontinuidad de tratamientos crónicos (VIH, diabetes, hipertensión, tuberculosis). En consulta requieren atención libre de estigma, resúmenes clínicos portátiles escritos con diagnósticos y esquemas exactos para facilitar continuidad al desplazarse, vacunación actualizada y derivación a redes comunitarias de apoyo.",
                            "Los sesgos implícitos también afectan a adultos mayores (edadismo), personas con obesidad (estigma de peso que retrasa estudios diagnósticos válidos atribuyendo todo síntoma a 'baje de peso') y personas con trastornos por uso de sustancias. Reconocer deliberadamente estos sesgos en el pase de visita previene cierres prematuros y eleva directamente la calidad clínica del servicio.",
                        ],
                    },
                    {
                        "titulo": "Violencia familiar y de género en consulta: detección y marco NOM-046",
                        "rotulos": [
                            "Indicios de alarma",
                            "Entrevista en privado",
                            "Respuesta LIVES/OMS",
                            "Obligación NOM-046",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-equidad-genero",
                            "Flujo de detección segura de violencia familiar y de género en consulta externa: privacidad, respuesta LIVES y aviso NOM-046.",
                        ),
                        "puntos": [
                            "La violencia familiar, física, psicológica, sexual o económica representa un problema prioritario de salud pública que frecuentemente acude disfrazado a Medicina Interna como cefalea crónica, dolor abdominal funcional, insomnio, crisis de ansiedad, descontrol glucémico inexplicable, incumplimiento terapéutico o lesiones en distintas etapas de cicatrización incongruentes con el mecanismo relatado. Un acompañante controlador que responde por la paciente e impide quedarse a solas constituye otra bandera roja mayor.",
                            "Toda indagación sobre violencia debe realizarse exclusivamente en privado, asegurando confidencialidad y explicando con serenidad sus límites legales. Nunca preguntes frente a la pareja, suegros o hijos mayores. Inicia normalizando la pregunta con tacto ('como parte de nuestra atención habitual, preguntamos a todas las personas si se sienten seguras en casa'), utilizando escucha sin juicios y evitando presionar a la víctima a denunciar o abandonar el hogar de inmediato si no está segura.",
                            "La OMS recomienda la respuesta estructurada LIVES: escuchar con empatía (Listen), indagar necesidades y temores (Inquire), validar la experiencia dejando claro que no es culpable (Validate), fortalecer su seguridad evaluando riesgo letal inmediato —armas, estrangulación previa, amenazas de muerte, embarazo— (Enhance safety) y ofrecer apoyo continuo conectándola con refugios, psicología y líneas de emergencia (Support). La seguridad inmediata puede exigir planes de escape discretos.",
                            "En México, la NOM-046-SSA2-2005 obliga al personal de salud a detectar, atender integralmente, registrar detalladamente las lesiones con mapa corporal y temporalidad en el expediente clínico, ofrecer atención psicológica, anticoncepción de emergencia y profilaxis post-exposición ante violencia sexual (dentro de las primeras 72 horas para VIH), e informar al Ministerio Público cuando existan lesiones u otros signos compatibles con violencia familiar o sexual conforme a los procedimientos institucionales y respeto a la víctima.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 años con hipertensión descontrolada acude con su esposo, quien no permite que la interroguen sola; observas equimosis antiguas en brazos y refiere 'golpes al caer en la regadera'. ¿Cómo manejas la situación de forma segura?",
                            "respuesta": "Pide amablemente al acompañante esperar fuera con un motivo clínico rutinario (ej. exploración o toma de muestra). En privado, valida con empatía, realiza tamizaje seguro evaluando riesgo vital (estrangulación, amenazas), documenta objetivamente lesiones con mapa corporal conforme a NOM-046, ofrece red de apoyo/psicología y activa notificación institucional sin confrontar al agresor.",
                        },
                    },
                    {
                        "titulo": "Acceso a medicamentos esenciales y prescripción socialmente responsable",
                        "rotulos": [
                            "Lista OMS esenciales",
                            "Gasto de bolsillo",
                            "Genéricos e intercambiables",
                            "Continuidad terapéutica",
                        ],
                        "puntos": [
                            "El acceso equitativo a medicamentos esenciales constituye un componente nuclear del derecho a la salud. La Organización Mundial de la Salud actualiza periódicamente la Lista Modelo de Medicamentos Esenciales priorizando fármacos con eficacia sólida, seguridad demostrada y relación costo-efectividad favorable para las necesidades prioritarias de la población. Prescribir el fármaco más costoso o de marca reciente cuando existe un equivalente terapéutico sólido excluye silenciosamente a pacientes vulnerables.",
                            "En contextos donde el desabasto institucional o el gasto de bolsillo obligan al paciente a elegir entre alimento, transporte o farmacia, ocurre el fenómeno conocido como 'no adherencia por costo': racionar insulina, partir tabletas de anticoagulantes o suspender estatinas sin confesarlo por vergüenza. Preguntar directamente ('¿en el último mes le costó trabajo pagar o conseguir algún medicamento?') abre espacio para soluciones reales antes de escalar dosis erróneamente pensando en falla terapéutica.",
                            "La prescripción equitativa del internista utiliza denominaciones genéricas internacionales, aprovecha genéricos intercambiables regulados, prefiere regímenes simplificados de una sola toma diaria o combinaciones fijas asequibles, concilia periódicamente para deprescribir fármacos sin beneficio neto y conoce la disponibilidad real en el cuadro básico de su institución antes de diseñar el plan de egreso.",
                            "Para medicamentos de alto costo indispensables —biológicos, antivirales de acción directa para hepatitis C, quimioterapia o anticoagulantes directos en indicaciones específicas—, el internista apoya el acceso mediante criterios clínicos justificados, referencia oportuna a programas públicos de cobertura y educación transparente, evitando tanto el subtratamiento injusto como la prescripción innecesaria influida por promoción comercial.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 63 años sin seguridad social presenta diabetes tipo 2 con albuminuria e ingresos precarios; no puede pagar iSGLT2 de marca ni análogo GLP-1. ¿Cómo diseñas un plan farmacológico equitativo y basado en evidencia?",
                            "respuesta": "Garantizar metformina y enalapril/losartán genéricos asequibles de primera línea (protección renal y cardiovascular probada), valorar si existen genéricos o programas públicos para iSGLT2, simplificar tomas diarias, verificar técnica/almacenamiento y articular con trabajo social para evitar abandono por costo.",
                        },
                    },
                    {
                        "titulo": "Auditoría de equidad, ética pública y prevención de barreras institucionales",
                        "rotulos": [
                            "Justicia distributiva",
                            "Comunicación de egreso",
                            "Vigilancia de calidad",
                            "Abogacía médica",
                        ],
                        "puntos": [
                            "La justicia distributiva en el hospital obliga a asignar camas de terapia intensiva, turnos de diálisis, estudios de imagen y tiempos quirúrgicos con base en criterios clínicos objetivos de necesidad y probabilidad de beneficio, jamás por influencia social, parentesco, nivel socioeconómico ni prejuicios culturales. Toda excepción clínica debe ser auditada con transparencia para preservar la legitimidad ética del servicio público.",
                            "Durante la transición del hospital al hogar, los pacientes vulnerables sufren mayor tasa de reingreso temprano por fallas de comunicación. Un egreso equitativo incluye conciliación medicamentosa verificada con las cajas reales del paciente, recetas legibles con iconos horarios, contacto claro para dudas, verificación de disponibilidad del fármaco en la clínica de primer nivel y cita temprana antes de 14 días en casos de alto riesgo.",
                            "A nivel de servicio, los jefes de residentes e internistas senior pueden fomentar auditorías simples de calidad estratificadas por sexo, edad, lengua o cobertura sanitaria para detectar brechas invisibles en tiempos puerta-balón, solicitud de estudios o tasas de vacunación. Lo que no se desagrega en indicadores tiende a perpetuar inequidades silenciosas año tras año.",
                            "Finalmente, el profesionalismo médico incluye la abogacía responsable: documentar desabastos recurrentes de insulina, reactivos o antimicrobianos esenciales a través de canales institucionales y comités de farmacia, educar a la comunidad con información científica accesible y defender cotidianamente el trato digno e igualitario para cada persona que cruza la puerta de Medicina Interna.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas prácticas de equidad y protección en consulta externa",
                    "columnas": ["Dimensión", "Barrera frecuente", "Intervención clínica inmediata"],
                    "filas": [
                        ["Lengua y cultura", "Uso de menores o agresor como traductor", "Intérprete calificado + teach-back + respeto herbolaria"],
                        ["Género y diversidad", "Retraso diagnóstico cardiaco en mujeres", "Desesgo activo, lenguaje inclusivo y tamizaje anatómico"],
                        ["Violencia (NOM-046)", "Acompañante controlador, lesiones atípicas", "Entrevista en privado, LIVES, mapa corporal y profilaxis"],
                        ["Gasto de bolsillo", "Racionamiento oculto de fármacos crónicos", "Genéricos esenciales OMS, simplificación y trabajo social"],
                        ["Egreso seguro", "Reingreso precoz por barrera comprensiva", "Recetas con pictogramas y cita temprana <=14 días"],
                    ],
                },
                "banderas_rojas": [
                    "Interrogar sobre posible violencia doméstica en presencia de la pareja, familiares o acompañante sospechoso de ejercer agresión.",
                    "Emplear a hijos menores de edad como intérpretes médicos en consultas con diagnósticos graves o temas íntimos.",
                    "Omitir ofrecer anticoncepción de emergencia y profilaxis VIH (<72 h) o registro objetivo de lesiones ante violencia sexual conforme a la NOM-046.",
                    "Escalar dosis de insulina o antihipertensivos asumiendo falla biológica sin preguntar primero si el paciente pudo costear o conservar sus fármacos.",
                ],
                "perlas": [
                    "La equidad no es tratar idénticamente a todos, sino adaptar tiempo, lenguaje y recursos para compensar desventajas injustas evitables.",
                    "Abandona la etiqueta de 'paciente no adherente' e investiga siempre determinantes sociales, barreras económicas y alfabetización en salud.",
                    "En violencia de género aplica el protocolo LIVES de la OMS en absoluta privacidad y cumple el registro y profilaxis obligatorios de la NOM-046.",
                    "Explorar con respeto el uso de medicina tradicional y herbolaria previene interacciones farmacológicas ocultas sin romper la confianza clínica.",
                    "La técnica de teach-back ('cuénteme con sus palabras cómo tomará sus medicinas') reduce drásticamente errores y reingresos prevenibles.",
                    "Prescribir conforme a la Lista de Medicamentos Esenciales de la OMS y genéricos intercambiables protege la salud real de poblaciones vulnerables.",
                ],
            },
            "guion": {
                "entrada": "En esta cuarta lección abordamos un pilar ético ineludible del internista R4: equidad en salud, perspectiva de género, competencia cultural, atención segura de violencia y acceso a medicamentos esenciales.",
                "puentes": [
                    "Primero diferenciemos igualdad de equidad y revisemos cómo los determinantes sociales e interseccionalidad moldean las enfermedades crónicas.",
                    "Ahora analicemos herramientas concretas de humildad cultural, intérpretes calificados y verificación teach-back.",
                    "Revisemos los sesgos de género y las prácticas afirmativas indispensables para diversidad sexual y población migrante.",
                    "A continuación dominemos la detección segura en privado de violencia familiar, el protocolo LIVES y nuestras obligaciones bajo la NOM-046.",
                    "Pasemos al acceso a medicamentos esenciales OMS, la detección de no adherencia por costo y la prescripción con genéricos.",
                    "Cerraremos con justicia distributiva en el hospital, egresos equitativos y abogacía profesional desde Medicina Interna.",
                ],
                "cierre": "Cuando miras más allá de la biología hacia el contexto humano real de cada paciente, tus decisiones se vuelven más justas, más efectivas y profundamente transformadoras.",
            },
            "tarjetas": [
                card("¿Qué diferencia la equidad de la igualdad en la atención sanitaria?", "Igualdad ofrece lo mismo a todos sin distinguir contextos; equidad asigna apoyos, tiempo y recursos diferenciados para cerrar brechas injustas y evitables."),
                card("¿Qué significa el concepto de 'interseccionalidad' aplicado a la clínica?", "Reconocer que distintas condiciones de desventaja (género, etnia, edad, discapacidad, pobreza) interactúan multiplicando barreras y riesgo sanitario."),
                card("¿Por qué no debe utilizarse a un hijo menor ni al acompañante sospechoso como intérprete médico?", "Compromete confidencialidad, distorsiona síntomas íntimos, revierte roles familiares y bloquea la revelación segura de violencia o decisiones sensibles."),
                card("¿En qué consiste la técnica de verificación 'teach-back' al egresar o consultar?", "Solicitar respetuosamente al paciente que explique con sus propias palabras el plan terapéutico y signos de alarma para confirmar comprensión real."),
                card("¿Cómo debe abordarse el uso de herbolaria y remedios tradicionales en la consulta de Medicina Interna?", "Preguntar sin burlas ni juicios, distinguir prácticas inocuas de sustancias tóxicas o con interacciones relevantes y negociar acuerdos seguros."),
                card("¿Qué sesgo de género clásico afecta el pronóstico del síndrome coronario agudo en mujeres?", "Presentaciones menos típicas minimizadas como ansiedad, retrasos en triaje/diagnóstico y menor prescripción oportuna de terapias estándar y revascularización."),
                card("¿Qué significa la sigla LIVES recomendada por la OMS ante violencia familiar o de género?", "Listen (escuchar), Inquire (indagar necesidades), Validate (validar sin culpar), Enhance safety (reforzar seguridad) y Support (vincular a apoyo continuo)."),
                card("¿Qué medidas de urgencia contempla la NOM-046-SSA2-2005 ante violencia sexual reciente?", "Atención médica y psicológica prioritaria, registro clínico objetivo de lesiones, anticoncepción de emergencia y profilaxis post-exposición (VIH dentro de 72 horas)."),
                card("¿Cuál es la regla de oro para realizar tamizaje de violencia doméstica en consulta externa?", "Entrevistar estrictamente en privado sin pareja ni familiares, normalizar la pregunta con tacto y evaluar indicadores de riesgo letal (estrangulación, armas, amenazas)."),
                card("¿Qué es la 'no adherencia por costo' en pacientes con enfermedades crónicas?", "El racionamiento u omisión encubierta de medicamentos esenciales cuando el gasto de bolsillo compite con alimentación, vivienda o transporte."),
                card("¿Qué criterio prioriza la Lista Modelo de Medicamentos Esenciales de la OMS?", "Fármacos que cubren las necesidades sanitarias prioritarias con mayor eficacia probada, perfil de seguridad y relación costo-efectividad favorable."),
                card("¿Qué estrategia mejora la atención longitudinal de pacientes migrantes en Medicina Interna?", "Atención libre de estigma, entrega de resúmenes clínicos portátiles con esquemas exactos, actualización vacunal y enlace a redes comunitarias."),
            ],
            "preguntas": [
                preg(
                    "Acude a consulta un paciente indígena monolingüe con diabetes descontrolada acompañado únicamente por su hijo de 9 años. ¿Cuál es la conducta éticamente correcta respecto a la barrera lingüística?",
                    [
                        "Utilizar al niño de 9 años como intérprete para ahorrar tiempo durante la consulta",
                        "Gestionar un intérprete médico calificado (presencial o remoto), usar apoyos visuales y verificar comprensión con técnica teach-back",
                        "Entregar la receta escrita exclusivamente en terminología técnica sin explicarla",
                        "Solicitar que regrese únicamente cuando aprenda español suficiente",
                    ],
                    1,
                    "Recurrir a menores vulnera la confidencialidad y seguridad clínica; se requieren intérpretes calificados y apoyos visuales adaptados.",
                ),
                preg(
                    "Una mujer de 57 años hipertensa consulta por fatiga súbita, náusea y opresión epigástrica intermitente; el residente anterior consideró 'probable gastritis por estrés' sin solicitar ECG. ¿Qué riesgo ilustra este escenario?",
                    [
                        "Sesgo de disponibilidad favorable a la cardiopatía femenina",
                        "Sobretratamiento preventivo sistemático de mujeres postmenopáusicas",
                        "Sesgo de género que retrasa el diagnóstico de síndrome coronario agudo en mujeres",
                        "Cumplimiento óptimo de la valoración preoperatoria",
                    ],
                    2,
                    "Minimizar síntomas cardiovasculares en mujeres como ansiedad o gastritis retrasa diagnóstico, ECG y terapias de reperfusión vitales.",
                ),
                preg(
                    "En una consulta privada de Medicina Interna, una paciente revela violencia física grave reciente de su pareja, incluyendo un episodio de estrangulación y amenazas de muerte. ¿Cuál es el paso prioritario inmediato?",
                    [
                        "Llamar de inmediato al esposo al consultorio para intentar una terapia de pareja conjunta",
                        "Regañarla por no haber interpuesto denuncia antes y dar por cerrada la consulta",
                        "Anotar únicamente 'problemas personales' y no preguntar más por respeto a su vida privada",
                        "Aplicar respuesta LIVES: validar sin culpar, evaluar riesgo letal inmediato, documentar lesiones conforme a NOM-046 y activar plan de seguridad y apoyo especializado",
                    ],
                    3,
                    "La estrangulación previa y amenazas de muerte indican alto riesgo de feminicidio; exige contención privada, documentación NOM-046 y red de seguridad urgente.",
                ),
                preg(
                    "Conforme a la NOM-046-SSA2-2005, ante una paciente que acude 18 horas después de sufrir violencia sexual, ¿qué medidas preventivas inmediatas deben ofrecerse sin demora?",
                    [
                        "Anticoncepción de emergencia, profilaxis post-exposición para VIH/ITS (<72 h), valoración psicológica y registro clínico objetivo",
                        "Únicamente recomendar reposo domiciliario y esperar resultado serológico a los 6 meses",
                        "Negar atención médica hasta que entregue una copia firmada de denuncia penal",
                        "Exigir autorización escrita del agresor o familiar varón para iniciar profilaxis",
                    ],
                    0,
                    "La atención integral inmediata y la profilaxis post-exposición no pueden condicionarse a denuncia previa y tienen ventanas críticas de eficacia.",
                ),
                preg(
                    "Un varón de 64 años con insuficiencia cardiaca regresa por tercera vez en el año con descompensación congestiva; sus cifras sugieren que no toma furosemida ni enalapril, aunque niega olvidos. ¿Qué pregunta explora mejor la causa raíz equitativa?",
                    [
                        "'¿Por qué es tan irresponsable con las recetas que le damos aquí?'",
                        "'En el último mes, ¿le ha costado trabajo conseguir o pagar sus medicamentos, o tiene dudas sobre cómo tomarlos?'",
                        "'¿Quién le indicó que deje de comer sal?'",
                        "'¿No prefiere que mejor suspendamos las consultas porque no coopera?'",
                    ],
                    1,
                    "Indagar con respeto por barreras económicas, desabasto o comprensión detecta la no adherencia por costo sin estigmatizar al paciente.",
                ),
                preg(
                    "¿Cuál de las siguientes prácticas refleja atención afirmativa basada en evidencia para pacientes LGBTQ+ en Medicina Interna?",
                    [
                        "Asumir automáticamente hábitos sexuales de alto riesgo únicamente por orientación sexual",
                        "Negarse a preguntar la anatomía actual del paciente para evitar incomodidad",
                        "Usar nombre elegido y pronombres respetuosos, realizar historia sexual abierta no heteronormativa y adaptar tamizajes a la anatomía presente",
                        "Registrar diagnósticos estigmatizantes en documentos visibles de recepción",
                    ],
                    2,
                    "La competencia clínica inclusiva se centra en trato respetuoso, preguntas abiertas libres de prejuicio y tamizaje preventivo anatómico real.",
                ),
                preg(
                    "¿Cuál es la conducta clínica óptima frente a un paciente que refiere tomar regularmente tés de herbolaria local para controlar su presión arterial?",
                    [
                        "Ridiculizar la práctica y prohibir cualquier conversación futura sobre remedios caseros",
                        "Sustituir todos sus fármacos antihipertensivos aprobados por infusiones comerciales",
                        "Omitir el registro de esos productos en la historia clínica por no ser fármacos",
                        "Indagar con respeto qué plantas y concentraciones usa, verificar interacciones o toxicidad (hepática/renal) y acordar un plan seguro e integrado",
                    ],
                    3,
                    "La apertura respetuosa permite detectar interacciones reales (ej. toxicidad hepática, esteroides ocultos o alteración de INR) sin romper la alianza terapéutica.",
                ),
                preg(
                    "¿Qué práctica al egreso hospitalario reduce más eficazmente la inequidad y los reingresos en pacientes con baja alfabetización en salud?",
                    [
                        "Conciliar medicamentos en genérico, entregar hoja visual con pictogramas horarios, confirmar comprensión con teach-back y asegurar cita temprana <=14 días",
                        "Entregar únicamente un resumen digital técnico de 8 páginas enviado por correo electrónico",
                        "Decir oralmente los cambios rápidos al familiar mientras caminan hacia el elevador",
                        "Prescribir cinco medicamentos nuevos de marca comercial sin verificar si existen en farmacia pública",
                    ],
                    0,
                    "Los egresos con lenguaje claro, pictogramas, verificación teach-back y seguimiento temprano cierran brechas reales en pacientes vulnerables.",
                ),
            ],
            "caso": {
                "titulo": "Consulta R4: equidad, barrera lingüística y violencia oculta en mujer diabética",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer indígena de 39 años hablante de náhuatl con diabetes descontrolada (HbA1c 11.2 %). Acude con su pareja, quien traduce todo, interrumpe cuando ella intenta hablar y afirma que 'no se toma sus pastillas porque es terca'. Al explorar la piel notas equimosis de distintas antigüedades en brazos y espalda. ¿Cuál es tu primera acción clínica y ética?",
                        "opciones": [
                            {"t": "Aumentar dosis de insulina y reprender a la paciente mediante la traducción del esposo", "ok": False, "ir": "n1", "fb": "Falla grave: utiliza a un posible agresor como traductor y agrava riesgos de hipoglucemia e invisibiliza la violencia."},
                            {"t": "Separar con tacto al acompañante con motivo clínico rutinario y gestionar intérprete calificado en su lengua para entrevistarla en estricta privacidad", "ok": True, "ir": "n2", "fb": "Cumple el estándar ético de seguridad, competencia cultural y tamizaje privado bajo NOM-046."},
                            {"t": "Confrontar abiertamente al esposo gritándole que está bajo sospecha de maltrato", "ok": False, "ir": "n1", "fb": "Pone en peligro físico inmediato a la paciente fuera del consultorio."},
                        ],
                    },
                    "n2": {
                        "texto": "En privado con intérprete calificado, la paciente revela dos cosas: su pareja le esconde el dinero para la insulina y la golpea frecuentemente (incluyendo amenazas recientes). Además toma un preparado herbal recomendado por vecinos. ¿Cuál es tu respuesta integral?",
                        "opciones": [
                            {"t": "Aplicar protocolo LIVES (escucha, validación, evaluación de riesgo vital), documentar lesiones con mapa corporal NOM-046, enlazar apoyo/refugio seguro y revisar con respeto el preparado herbal", "ok": True, "ir": "n3", "fb": "Respuesta clínica humanizada, segura y apegada a NOM-046 y competencia cultural."},
                            {"t": "Indicarle únicamente que deje de tomar tés y vuelva en tres meses", "ok": False, "ir": "n2", "fb": "Omite por completo la violencia grave y las barreras económicas."},
                            {"t": "Presionarla agresivamente para firmar denuncia penal hoy mismo o negarle insulina", "ok": False, "ir": "n2", "fb": "Vulnera su autonomía y puede exacerbar el riesgo; la atención médica jamás se condiciona a denuncia."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de terminar, confirmas que no tiene acceso estable a análogos de insulina costosos ni refrigeración confiable. ¿Cómo aseguras adherencia y equidad farmacológica real?",
                        "opciones": [
                            {"t": "Prescribir la pluma de insulina más cara y sugerirle que 'haga el esfuerzo'", "ok": False, "ir": "n3", "fb": "Garantiza no adherencia por costo y nuevo reingreso por cetoacidosis."},
                            {"t": "Cambiar toda la terapia a infusiones herbales gratuitas sin control glucémico", "ok": False, "ir": "n3", "fb": "Carece de eficacia científica y pone en peligro agudo su vida."},
                            {"t": "Prescribir esenciales asequibles (metformina/insulina humana disponible en cuadro básico), explicar almacenamiento seguro con pictogramas y teach-back, y coordinar trabajo social", "ok": True, "ir": "fin", "fb": "Cierre equitativo y seguro que protege tanto la salud metabólica como la integridad personal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Integraste competencia cultural con intérprete calificado, protocolo LIVES/NOM-046 en privacidad y prescripción basada en medicamentos esenciales.",
                    },
                },
            },
            "guias": [
                {"nombre": "DOF — Norma Oficial Mexicana NOM-046-SSA2-2005, Violencia familiar, sexual y contra las mujeres", "anio": 2009, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5087256&fecha=16/04/2009"},
                {"nombre": "OMS — Health Care for Women Subjected to Intimate Partner Violence or Sexual Violence (LIVES)", "anio": 2014, "url": "https://www.who.int/publications/i/item/9789241548595"},
                {"nombre": "OMS — Model List of Essential Medicines (EML)", "anio": 2023, "url": "https://www.who.int/groups/expert-committee-on-selection-and-use-of-essential-medicines/essential-medicines-lists"},
                {"nombre": "OMS — Social Determinants of Health", "anio": 2024, "url": "https://www.who.int/health-topics/social-determinants-of-health"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b5-etica-investigacion-industria",
            "numero": 5,
            "anio": "R4",
            "bloque": 5,
            "titulo": "Ética en investigación clínica y relación con la industria",
            "subtitulo": "Declaración de Helsinki, buenas prácticas clínicas (BPC), transparencia y manejo de conflictos de interés",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Declaración de Helsinki 2024, Buenas Prácticas Clínicas ICH E6(R3), transparencia editorial y gestión de conflictos de interés",
            "preguntaInicial": "Un laboratorio farmacéutico invita al servicio a participar en un ensayo aleatorizado con placebo en insuficiencia cardiaca y ofrece patrocinar inscripciones a congresos internacionales y asesorías pagadas: ¿cómo evalúas el protocolo bajo Helsinki 2024 y BPC, y cómo gestionas los conflictos de interés?",
            "resumen": {
                "intro": "Todo internista egresado interactúa constantemente con la investigación clínica —ya sea como investigador, lector crítico o prescriptor— y con incentivos comerciales de la industria farmacéutica y de dispositivos médicos. Comprender a fondo la Declaración de Helsinki (actualizada en 2024), las Buenas Prácticas Clínicas (ICH E6 y NOM-012-SSA3-2012) y los estándares de transparencia frente a conflictos de interés protege a los participantes humanos, salvaguarda la integridad científica y mantiene intacta la confianza pública en nuestra especialidad.",
                "secciones": [
                    {
                        "titulo": "Declaración de Helsinki 2024: principios fundacionales y uso ético de placebo",
                        "rotulos": [
                            "Primacía del participante",
                            "Equilibrio riesgo-beneficio",
                            "Reglas de placebo",
                            "Acceso post-ensayo",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-helsinki-coi",
                            "Síntesis visual de ética científica: Declaración de Helsinki 2024, ICH E6(R3) BPC, transparencia y conflictos de interés.",
                        ),
                        "puntos": [
                            "La Declaración de Helsinki de la Asociación Médica Mundial —cuya revisión más reciente se adoptó en octubre de 2024— establece los principios éticos universales para la investigación médica con participantes humanos, extendiendo también su alcance al uso de muestras biológicas y datos identificables. Su postulado central es categórico: el bienestar, derechos e intereses del participante individual prevalecen siempre por encima del objetivo científico, el avance del conocimiento o los intereses de la sociedad o de patrocinadores.",
                            "Entre los aportes clave de la actualización 2024 destacan sustituir 'sujetos' por 'participantes' reconociendo su papel activo, exigir evaluación más cuidadosa de vulnerabilidad contextual (no excluir automáticamente grupos subrepresentados como embarazadas o adultos mayores, privándolos de beneficios de la evidencia), enfatizar sostenibilidad ambiental, prevenir desperdicio científico y reforzar obligaciones de respeto en situaciones de emergencia sanitaria.",
                            "El uso de placebo en ensayos clínicos sigue reglas éticas estrictas: toda nueva intervención debe compararse contra la mejor intervención probada disponible. El placebo o la no intervención solo son éticamente aceptables cuando no existe tratamiento probado, o cuando por razones metodológicas convincentes resulta necesario para determinar eficacia o seguridad y el participante no sufre riesgo adicional de daño grave o irreversible al no recibir la mejor opción existente.",
                            "Helsinki obliga además a garantizar acceso post-ensayo: patrocinadores, investigadores y gobiernos deben prever antes de iniciar el estudio cómo los participantes que obtuvieron beneficio clínico seguirán teniendo acceso a la intervención demostrada eficaz una vez concluido el ensayo. Negar continuidad terapéutica a un paciente que asumió el riesgo de investigar constituye explotación ética.",
                        ],
                    },
                    {
                        "titulo": "Buenas Prácticas Clínicas (ICH E6 y NOM-012-SSA3-2012)",
                        "rotulos": [
                            "Estándar internacional",
                            "Aprobación de comités",
                            "Consentimiento continuo",
                            "Reporte de EAS",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-equidad-genero-helsinki",
                            "Arquitectura regulatoria de la investigación ética: Helsinki 2024, comités de ética, BPC y transparencia científica.",
                        ),
                        "puntos": [
                            "Las Buenas Prácticas Clínicas (BPC / GCP) del Consejo Internacional de Armonización —actualizadas en ICH E6(R3)— constituyen el estándar internacional de diseño, conducción, monitoreo, auditoría, análisis y reporte de ensayos clínicos que asegura simultáneamente dos metas: la protección de los derechos, seguridad y bienestar de los participantes y la credibilidad verificable de los datos generados. En México se complementan obligatoriamente con la NOM-012-SSA3-2012 y el Reglamento de la Ley General de Salud en Materia de Investigación.",
                            "Ningún estudio de investigación con seres humanos puede iniciar sin dictamen aprobatorio previo y escrito de un Comité de Ética en Investigación (CEI) y de un Comité de Investigación (más Bioseguridad cuando aplica), además de autorización regulatoria sanitaria (COFEPRIS en ensayos farmacológicos). Los comités deben operar con independencia real del patrocinador y del investigador principal, vigilando continuamente cualquier enmienda al protocolo durante toda la ejecución.",
                            "El consentimiento informado en investigación es mucho más estricto que el clínico asistencial y constituye un proceso continuo, nunca un trámite único. Debe explicar claramente que se trata de investigación (evitando la 'falacia terapéutica', es decir, la confusión de creer que todo brazo experimental garantiza beneficio personal), procedimientos aleatorizados, riesgos previsibles, alternativas estándar, compensación por daños relacionados, protección de datos y derecho absoluto a retirarse en cualquier momento sin represalias en su atención habitual.",
                            "En materia de farmacovigilancia e integridad, todo evento adverso serio (EAS) —fallecimiento, hospitalización, discapacidad grave, amenaza vital o anomalía congénita— exige notificación expedita al patrocinador y al CEI conforme a los plazos regulatorios estrictos. La documentación fuente debe seguir el principio ALCOA+ (Atribuible, Legible, Contemporáneo, Original, Exacto, Completo, Consistente, Duradero y Disponible), prohibiendo absolutamente fabricar o alterar registros.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el enrolamiento de un ensayo clínico aleatorizado en piso, un paciente pregunta al residente: '¿Este protocolo es el mejor tratamiento nuevo que mi médico escogió especialmente para mí?'. ¿Qué sesgo ético aparece y cómo debes responder?",
                            "respuesta": "Se trata de la falacia terapéutica (confundir investigación con atención clínica individualizada). Debes aclarar con transparencia que el estudio evalúa una hipótesis mediante asignación aleatoria (posiblemente placebo o comparador), que el beneficio no está garantizado, exponer la atención estándar alternativa y reforzar la voluntariedad total.",
                        },
                    },
                    {
                        "titulo": "Integridad científica, transparencia y sesgos de publicación",
                        "rotulos": [
                            "Registro prospectivo",
                            "Resultados negativos",
                            "Autoría ética ICMJE",
                            "Mala conducta científica",
                        ],
                        "puntos": [
                            "Los principios éticos de Helsinki exigen que todo ensayo clínico se registre en una base de datos de acceso público (como ClinicalTrials.gov) ANTES de reclutar al primer participante, especificando desenlaces primarios y secundarios predeterminados. Esta regla impide el 'cambio silencioso de desenlaces' (outcome switching), práctica mediante la cual un estudio que fracasa en su objetivo principal destaca selectivamente un hallazgo secundario fortuito como si hubiera sido su hipótesis original.",
                            "Tanto investigadores como patrocinadores tienen la obligación ética de difundir pública y oportunamente resultados positivos, inconclusos y NEGATIVOS. El sesgo de publicación —ocultar ensayos desfavorables— distorsiona gravemente metaanálisis y guías de práctica clínica, conduciendo a millones de prescripciones de fármacos ineficaces o tóxicos por falta de evidencia completa.",
                            "La autoría científica se rige por los cuatro criterios acumulativos del Comité Internacional de Editores de Revistas Médicas (ICMJE): contribución sustancial a concepción/diseño o adquisición/análisis de datos, redacción o revisión crítica intelectual, aprobación final de la versión publicada y responsabilidad pública sobre la integridad del trabajo. Incluir 'autores honorarios' que no contribuyeron o esconder redactores comerciales mediante 'escritura fantasma' (ghostwriting) constituye fraude ético grave.",
                            "La tríada clásica de mala conducta científica comprende fabricación (inventar datos inexistentes), falsificación (manipular muestras, exclusiones o gráficas para obtener un resultado deseado) y plagio (apropiarse de ideas, texto o datos ajenos sin atribución). Cualquier sospecha en un departamento académico debe investigarse con procedimientos confidenciales, justos y libres de represalias hacia quien reporta de buena fe.",
                        ],
                    },
                    {
                        "titulo": "Conflictos de interés con la industria: identificación y gestión",
                        "rotulos": [
                            "Definición de COI",
                            "Sesgo inconsciente",
                            "Relación con promotores",
                            "Declaración ICMJE",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b5-svg-helsinki-coi",
                            "Espectro de conflictos de interés (financieros e intelectuales) y estrategias institucionales de mitigación y transparencia.",
                        ),
                        "puntos": [
                            "Un conflicto de interés (COI) no es un delito ni prueba automática de corrupción: es un conjunto de circunstancias que generan un riesgo de que el juicio profesional sobre un interés primario (bienestar del paciente o rigor científico) sea influido indebidamente por un interés secundario (ganancia económica, honorarios por conferencias, acciones, viajes patrocinados o prestigio académico). Existen conflictos financieros y también intelectuales o de carrera profesional.",
                            "La psicología conductual demuestra repetidamente que incluso incentivos pequeños —comidas pagadas, muestras médicas, bolígrafos o desayunos hospitalarios— activan reciprocidad inconsciente que modifica patrones de prescripción hacia marcas más caras sin que el médico lo perciba. Negar esta influencia humana ('a mí no me compran con una cena') incrementa paradójicamente la vulnerabilidad al sesgo; reconocer el riesgo permite diseñar barreras institucionales efectivas.",
                            "La declaración transparente de conflictos de interés conforme al formato unificado del ICMJE (reportando relaciones financieras de los últimos 36 meses, relevantes o potencialmente percibidas) es condición indispensable en publicaciones, conferencias docentes, guías de práctica clínica y sesiones de pase de visita. Sin embargo, declarar NO elimina el conflicto por sí solo: en decisiones de alto impacto (como elaborar guías o presidir comités de farmacia) se exige gestión activa, recusación o exclusión de votación.",
                            "La interacción responsable entre residentes e industria en hospitales académicos recomienda prohibir regalos promocionales personales, evitar comidas de laboratorio en sesiones formativas, separar estrictamente educación médica continua de mercadotecnia comercial y sustituir la información sesgada de representantes farmacéuticos por lectura crítica independiente de ensayos completos y fuentes institucionales.",
                        ],
                    },
                    {
                        "titulo": "Lectura crítica de ensayos patrocinados por la industria",
                        "rotulos": [
                            "Comparador adecuado",
                            "Desenlaces duros vs subrogados",
                            "NNT vs RRR",
                            "Análisis por intención de tratar",
                        ],
                        "puntos": [
                            "Una proporción mayoritaria de los grandes ensayos pivotales en cardiología, oncología y medicina interna es financiada por la industria farmacéutica; ello permite desarrollar avances indispensables, pero obliga al internista R4 a leer cada publicación con lupa crítica. Conviene revisar primero financiamiento, papel del patrocinador en el análisis estadístico y si la base de datos estuvo accesible de forma independiente para los autores académicos.",
                            "Verifica siempre la calidad del comparador y la dosis utilizada: enfrentar un fármaco nuevo contra un comparador obsoleto o subdosificado infla artificialmente su ventaja. De igual modo, evalúa si el desenlace primario es clínicamente duro (mortalidad, hospitalización, evento cardiovascular mayor) o un subrogado débil (cambio modesto de un biomarcador de laboratorio) y si existe efecto de confusión por cointervenciones desiguales.",
                            "La promoción comercial suele enfatizar la reducción de riesgo relativo (RRR), que luce dramática aunque el beneficio real sea diminuto. El internista crítico exige reducción absoluta de riesgo (RAR) y número necesario a tratar (NNT = 1/RAR), contrastándolos directamente con el número necesario para dañar (NNH) y con el perfil de eventos adversos serios reportados en el suplemento completo.",
                            "Comprueba también que los ensayos de superioridad empleen análisis por intención de tratar (ITT) para preservar el equilibrio de aleatorización y que las conclusiones del resumen (abstract) no exageren beneficios inexistentes ('spin' editorial) ni minimicen tendencias negativas de seguridad. Contrastar el artículo final con el protocolo registrado originalmente detecta con rapidez desenlaces manipulados.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un folleto promocional anuncia '¡50 % de reducción relativa del riesgo de hospitalización!' con un fármaco nuevo. Al revisar la tabla original, el evento ocurrió en 2.0 % del control frente a 1.0 % del fármaco nuevo a 2 años. ¿Cuál es la RAR, el NNT y tu conclusión crítica?",
                            "respuesta": "RAR = 2.0 % - 1.0 % = 1.0 % (0.01); NNT = 1 / 0.01 = 100 pacientes tratados durante 2 años para evitar una hospitalización. Antes de adoptar la terapia debe contrastarse este beneficio absoluto modesto frente a costo, adherencia y eventos adversos (NNH).",
                        },
                    },
                    {
                        "titulo": "Gobernanza en comités de farmacia, datos clínicos e inteligencia artificial",
                        "rotulos": [
                            "Comités de farmacia",
                            "Privacidad y biobancos",
                            "Investigación con IA",
                            "Ética institucional",
                        ],
                        "puntos": [
                            "Al incorporarte a un hospital como internista titulado podrás participar en comités de farmacia y terapéutica encargados de seleccionar qué medicamentos ingresan al cuadro básico. La gobernanza ética exige cero conflictos de interés no gestionados, evaluaciones basadas en eficacia comparativa, seguridad y costo-efectividad real, y rechazo firme a presiones comerciales directas o indirectas.",
                            "En la era del expediente electrónico, el uso secundario de datos clínicos y biobancos para investigación exige anonimización o seudonimización robusta, autorización del Comité de Ética y consentimiento amplio o dispensa debidamente justificada cuando el riesgo es mínimo y resulta inviable contactar a miles de registros retrospectivos. La comercialización oculta de bases de datos de pacientes sin autorización constituye una violación ética y legal severa.",
                            "La investigación con herramientas de inteligencia artificial y algoritmos predictivos —incorporados explícitamente en los principios modernos de gobernanza ética de datos— debe evaluar sesgos poblacionales de entrenamiento (un modelo entrenado solo en hospitales urbanos de altos ingresos puede fallar gravemente en población rural o indígena), transparencia algorítmica, validación externa prospectiva y supervisión humana clínica obligatoria antes de impactar decisiones reales.",
                            "En definitiva, cultivar integridad ética en investigación e independencia crítica ante la industria protege la credibilidad de toda la Medicina Interna. Ser un buen internista R4 significa saber generar y consumir evidencia honesta, rendir cuentas con transparencia y recordar que ningún avance científico ni incentivo comercial vale más que la dignidad de un solo paciente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Referencia rápida de ética en investigación y conflicto de interés",
                    "columnas": ["Marco / concepto", "Regla esencial", "Errores críticos que evitar"],
                    "filas": [
                        ["Helsinki 2024", "Primacía del participante; placebo restringido", "Negar acceso post-ensayo a terapia benéfica"],
                        ["ICH E6(R3) / NOM-012", "CEI previo, consentimiento continuo, ALCOA+", "Falacia terapéutica o retrasar reporte de EAS"],
                        ["Registro prospectivo", "Publicar protocolo antes de reclutar", "Outcome switching y ocultar resultados negativos"],
                        ["Autoría ICMJE", "4 criterios acumulativos verificables", "Autoría honoraria o ghostwriting comercial"],
                        ["Conflictos de interés", "Declarar (36 meses) + gestionar/recusar", "Creer que regalos pequeños no sesgan decisiones"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar reclutamiento o recolección prospectiva de muestras con seres humanos sin aprobación escrita previa de Comité de Ética en Investigación.",
                    "Asignar brazo placebo en un ensayo cuando existe terapia estándar eficaz cuya omisión genera riesgo grave o daño irreversible.",
                    "Omitir declarar conflictos de interés financieros en sesiones clínicas, artículos o comités de farmacia, o aceptar pagos ocultos de la industria.",
                    "Adoptar un medicamento nuevo guiándose únicamente por la reducción de riesgo relativo (RRR) de un folleto promocional sin revisar RAR, NNT ni NNH.",
                ],
                "perlas": [
                    "Según Helsinki 2024, el bienestar del participante prevalece siempre sobre la ciencia y debe planearse acceso post-ensayo a terapias benéficas.",
                    "En investigación clínica el consentimiento es continuo y debe desmontar la falacia terapéutica explicando claramente la aleatorización.",
                    "El principio ALCOA+ protege la integridad de los datos fuente en Buenas Prácticas Clínicas.",
                    "Todo ensayo debe registrarse prospectivamente antes del primer participante y sus resultados negativos deben publicarse obligatoriamente.",
                    "Declarar un conflicto de interés no lo elimina: en guías clínicas y comités de farmacia requiere gestión activa o recusación.",
                    "Desconfía de anuncios basados en RRR: calcula siempre RAR, NNT y NNH revisando el artículo completo y el registro original.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 5 de Medicina Interna R4 con ética en investigación clínica y relación responsable con la industria farmacéutica: pilares para ejercer como especialista independiente y crítico.",
                "puentes": [
                    "Primero revisemos la Declaración de Helsinki 2024, la primacía del participante, las reglas éticas del placebo y el acceso post-ensayo.",
                    "Ahora analicemos las Buenas Prácticas Clínicas ICH E6, la NOM-012-SSA3-2012, el consentimiento continuo y el reporte de eventos adversos serios.",
                    "A continuación abordemos transparencia científica, registro prospectivo, autoría ICMJE y mala conducta académica.",
                    "Estudiemos qué constituye un conflicto de interés, cómo actúa el sesgo inconsciente y por qué declarar no basta sin gestionar.",
                    "Revisemos cómo leer críticamente un ensayo patrocinado por la industria diferenciando RRR de RAR, NNT y desenlaces subrogados.",
                    "Cerraremos con ética en comités de farmacia, privacidad de datos clínicos y validación justa de inteligencia artificial.",
                ],
                "cierre": "Dominar la bioética, el marco legal, la paliación temprana, la equidad y la integridad científica te gradúa no solo como experto clínico, sino como un internista íntegro al servicio de la sociedad.",
            },
            "tarjetas": [
                card("¿Cuál es el principio supremo de la Declaración de Helsinki 2024 respecto a los participantes?", "Los derechos, bienestar e intereses del participante individual prevalecen siempre por encima del avance científico o de intereses comerciales y sociales."),
                card("¿En qué únicas circunstancias es éticamente aceptable el uso de placebo en un ensayo clínico según Helsinki?", "Cuando no existe intervención probada eficaz o por razones metodológicas convincentes sin exponer al participante a riesgo adicional de daño grave o irreversible."),
                card("¿Qué obligación establece Helsinki sobre el acceso post-ensayo?", "Planear antes del estudio que los participantes beneficiados mantengan acceso a la intervención demostrada eficaz una vez finalizado el ensayo clínico."),
                card("¿Qué es la 'falacia terapéutica' en el consentimiento informado de investigación?", "La creencia errónea del participante de que el objetivo principal de un ensayo clínico aleatorizado es garantizarle el mejor tratamiento personalizado."),
                card("¿Qué significan las siglas ALCOA+ en la integridad de datos de Buenas Prácticas Clínicas (BPC)?", "Atribuible, Legible, Contemporáneo, Original, Exacto (+ Completo, Consistente, Duradero y Disponible)."),
                card("¿Por qué exige Helsinki registrar un ensayo clínico prospectivamente antes de reclutar al primer paciente?", "Para garantizar transparencia, evitar ocultamiento de resultados negativos (sesgo de publicación) y prevenir cambios silenciosos de desenlaces (outcome switching)."),
                card("¿Cuáles son las tres formas clásicas de mala conducta científica grave?", "Fabricación (inventar datos), falsificación (manipular registros, exclusiones o imágenes) y plagio (apropiarse de texto o ideas sin atribución)."),
                card("¿Qué práctica editorial prohíbe el ICMJE denominada 'ghostwriting' (escritura fantasma)?", "Ocultar la participación de redactores financiados por la industria que escriben manuscritos mientras académicos externos prestan su nombre como autores."),
                card("¿Qué es un conflicto de interés (COI) en Medicina Interna?", "Circunstancias donde el juicio profesional sobre un interés primario (paciente o ciencia) corre riesgo de influirse indebidamente por un interés secundario (financiero o intelectual)."),
                card("¿Por qué declarar un conflicto de interés no es suficiente para eliminarlo en decisiones críticas?", "Porque la transparencia informa al público pero no suprime el sesgo; en guías o comités de farmacia se requiere gestión activa, mitigación o recusación de voto."),
                card("¿Qué es el fenómeno de 'spin' editorial al leer el resumen de un ensayo patrocinado?", "Redacción persuasiva que resalta desenlaces secundarios favorables o tendencias no significativas para exagerar el beneficio real de un tratamiento."),
                card("¿Qué exige éticamente la investigación con inteligencia artificial sobre datos clínicos en salud?", "Evaluar sesgos poblacionales de entrenamiento, proteger privacidad, exigir validación externa rigurosa y mantener supervisión clínica humana responsable."),
            ],
            "preguntas": [
                preg(
                    "Un patrocinador propone un ensayo clínico con placebo durante 18 meses para evaluar un nuevo fármaco en insuficiencia cardiaca con FEVI reducida, pidiendo suspender IECA/ARNI y betabloqueadores a los participantes del grupo placebo. ¿Cuál es la postura ética bajo Helsinki 2024?",
                    [
                        "Es inaceptable éticamente porque existe terapia probada que salva vidas y suspenderla expone a daño grave e irreversible",
                        "Es completamente válida siempre que el patrocinador pague el traslado hospitalario",
                        "Es aceptable si no se informa al paciente que podría recibir placebo",
                        "Solo requiere firma del jefe de piso sin revisión de Comité de Ética en Investigación",
                    ],
                    0,
                    "Helsinki restringe estrictamente el placebo cuando existe intervención probada cuya omisión acarrea riesgo grave o irreversible.",
                ),
                preg(
                    "¿Cuál es la diferencia fundamental entre consentimiento informado asistencial y consentimiento informado para investigación clínica (ICH E6 / NOM-012)?",
                    [
                        "El de investigación es únicamente verbal y no requiere testigos ni comité previo",
                        "El de investigación debe ser continuo, aprobado por CEI, desmontar la falacia terapéutica, explicar aleatorización/riesgos y garantizar retiro libre sin represalias",
                        "El de investigación elimina el derecho del paciente a retirarse una vez firmado",
                        "Ambos son idénticos y nunca requieren informar sobre compensación por daños",
                    ],
                    1,
                    "El consentimiento en investigación exige salvaguardas reforzadas de comprensión, voluntariedad continua y transparencia frente a aleatorización e incertidumbre.",
                ),
                preg(
                    "Durante la auditoría de un ensayo clínico multicéntrico, descubres que el investigador borró tres eventos de hospitalización adversa en hojas de recolección porque 'no parecían relacionados al fármaco'. ¿Qué principio viola?",
                    [
                        "Uso correcto del análisis por protocolo",
                        "Protección ética del acceso post-ensayo",
                        "Integridad de datos ALCOA+ y reporte obligatorio de eventos adversos serios (falsificación)",
                        "Declaración voluntaria de conflictos de interés intelectuales",
                    ],
                    2,
                    "Todo EAS debe reportarse independientemente de causalidad percibida; borrar o manipular datos constituye violación grave de BPC y falsificación.",
                ),
                preg(
                    "Un ensayo registrado prospectivamente fijó mortalidad total como desenlace primario. Al resultar no significativo, los autores publican en el resumen únicamente una reducción en un marcador bioquímico secundario proclamando 'éxito rotundo'. ¿Cómo se denomina esta práctica?",
                    [
                        "Cumplimiento estricto de las guías CONSORT",
                        "Alineación transparente con la Declaración de Helsinki",
                        "Aprobación automática de farmacovigilancia regulatoria",
                        "Outcome switching (cambio de desenlace) y 'spin' editorial",
                    ],
                    3,
                    "Sustituir silenciosamente el desenlace primario negativo por un hallazgo secundario favorable distorsiona la evidencia y engaña al lector.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones cumple con los criterios de autoría científica del ICMJE?",
                    [
                        "Contribución sustancial a diseño/análisis, redacción o revisión crítica, aprobación final y responsabilidad pública sobre la integridad del estudio",
                        "Ser jefe del departamento aunque nunca haya leído el manuscrito ni participado en datos",
                        "Financiar económicamente el envío del artículo sin contribución intelectual",
                        "Prestar únicamente el nombre académico para firmar un texto escrito por un redactor comercial oculto",
                    ],
                    0,
                    "El ICMJE exige simultáneamente los cuatro criterios para prevenir autorías honorarias y escritura fantasma (ghostwriting).",
                ),
                preg(
                    "Un internista con honorarios vigentes como conferencista pagado por un laboratorio asegura que 'solo las grandes sumas de dinero influyen en los médicos; las comidas y muestras gratis nunca alteran mi criterio'. ¿Qué demuestra la evidencia?",
                    [
                        "Tiene razón porque la formación científica inmuniza completamente contra sesgos psicológicos",
                        "Incluso obsequios pequeños activan reciprocidad inconsciente que sesga las prescripciones hacia marcas patrocinadoras",
                        "Únicamente los residentes de primer año son susceptibles a promoción farmacéutica",
                        "Las muestras médicas siempre reducen el gasto global del sistema público de salud",
                    ],
                    1,
                    "Múltiples estudios confirman que incluso incentivos mínimos modifican inconscientemente las tasas de prescripción de medicamentos de marca.",
                ),
                preg(
                    "Un residente lee en un anuncio que un anticoagulante nuevo logró 'RRR de 33 %' frente a warfarina; en los datos crudos, la incidencia de evento pasó de 1.5 % a 1.0 % al año. ¿Cuál es el NNT anual correcto?",
                    [
                        "NNT = 3 pacientes",
                        "NNT = 33 pacientes",
                        "NNT = 200 pacientes (RAR = 0.5 %)",
                        "NNT = 20 pacientes",
                    ],
                    2,
                    "RAR = 1.5 % - 1.0 % = 0.5 % (0.005); NNT = 1 / 0.005 = 200 pacientes tratados durante un año para evitar un evento.",
                ),
                preg(
                    "Eres invitado a votar en el Comité de Farmacia sobre la inclusión de un fármaco de alto costo de un laboratorio que financió tus últimos tres congresos internacionales. ¿Cuál es la conducta ética adecuada?",
                    [
                        "Callar el vínculo para evitar preguntas incómodas y votar con firmeza a favor",
                        "Pedir que otra persona del laboratorio vote en tu lugar",
                        "Declarar solo los pagos recibidos en la última semana",
                        "Declarar transparentemente el conflicto financiero (36 meses) y recusarte de participar en la votación conforme a reglas de gestión de COI",
                    ],
                    3,
                    "En decisiones institucionales de compra y guías, declarar no basta: se exige recusación o exclusión del voto para proteger la imparcialidad.",
                ),
            ],
            "caso": {
                "titulo": "Comité académico R4: evaluación de protocolo patrocinado y conflictos de interés",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un laboratorio ofrece financiar en tu hospital un ensayo fase III con un nuevo inmunomodulador en enfermedad autoinmune grave. El borrador propone comparar contra placebo durante 12 meses suspendiendo esteroides e inmunosupresor estándar en los controles, e incluye invitación a un congreso europeo para quienes enrolen más de 10 pacientes. Como representante R4 del comité académico, ¿cuál es tu primera objeción ética?",
                        "opciones": [
                            {"t": "Rechazar el diseño por violar Helsinki 2024: negar terapia estándar probada expone a daño grave, y el pago/viaje por reclutamiento genera conflicto financiero inaceptable", "ok": True, "ir": "n2", "fb": "Análisis ético exacto: protege a los participantes frente a placebo no ético e incentivos indebidos de enrolamiento."},
                            {"t": "Aceptar rápido antes de que otro hospital reciba los boletos al congreso", "ok": False, "ir": "n1", "fb": "Subordina la seguridad del paciente y la integridad del hospital a incentivos comerciales."},
                            {"t": "Autorizar el inicio inmediatamente sin enviarlo al Comité de Ética en Investigación", "ok": False, "ir": "n1", "fb": "Violación directa de la NOM-012-SSA3-2012 y de las Buenas Prácticas Clínicas ICH E6."},
                        ],
                    },
                    "n2": {
                        "texto": "El patrocinador modifica el diseño para comparar contra terapia estándar activa y obtiene aprobación del CEI. Al enrolar a una paciente hospitalizada, ella pregunta ilusionada si 'por fin le darán la cura garantizada'. ¿Cómo procedes con el consentimiento informado?",
                        "opciones": [
                            {"t": "Confirmar que probablemente recibirá la cura para que firme rápido y alcance la meta del mes", "ok": False, "ir": "n2", "fb": "Fomenta la falacia terapéutica e invalida éticamente el consentimiento."},
                            {"t": "Aclarar con calma que es investigación aleatorizada sin beneficio garantizado, explicar riesgos, alternativa estándar, acceso post-ensayo y derecho libre a negarse o retirarse sin represalias", "ok": True, "ir": "n3", "fb": "Consentimiento ético conforme a BPC ICH E6(R3) y Declaración de Helsinki 2024."},
                            {"t": "Pedir que firme sin leer las hojas porque son demasiado técnicas", "ok": False, "ir": "n2", "fb": "Incumple la comprensión genuina y la voluntariedad continua."},
                        ],
                    },
                    "n3": {
                        "texto": "Dos años después, el estudio se publica destacando 'RRR de 40 %' en un desenlace secundario mientras el primario fue neutro, y te invitan a presidir una sesión hospitalaria sobre el fármaco habiendo recibido honorarios de consultoría del mismo patrocinador. ¿Cómo actúas?",
                        "opciones": [
                            {"t": "Repetir únicamente la diapositiva de RRR del patrocinador sin declarar honorarios", "ok": False, "ir": "n3", "fb": "Incurre en ocultamiento de COI y difusión de spin editorial."},
                            {"t": "Exigir que nadie mencione el desenlace primario neutro para no desanimar al auditorio", "ok": False, "ir": "n3", "fb": "Contraviene la transparencia científica y la ética médica."},
                            {"t": "Declarar completamente tus COI (36 meses), recalcular RAR/NNT/NNH reportando el desenlace primario neutro y recusarte de votar su inclusión en el cuadro básico", "ok": True, "ir": "fin", "fb": "Ejemplo impecable de lectura crítica, transparencia ICMJE y gestión activa de conflictos de interés."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Aplicaste Helsinki 2024, Buenas Prácticas Clínicas, prevención de la falacia terapéutica, lectura crítica sin spin y gestión activa de conflictos de interés.",
                    },
                },
            },
            "guias": [
                {"nombre": "WMA — Declaration of Helsinki: Ethical Principles for Medical Research Involving Human Participants (2024)", "anio": 2024, "url": "https://www.wma.net/policies-post/wma-declaration-of-helsinki/"},
                {"nombre": "ICH — Efficacy Guidelines: Good Clinical Practice E6(R3)", "anio": 2025, "url": "https://www.ich.org/page/efficacy-guidelines"},
                {"nombre": "DOF — Norma Oficial Mexicana NOM-012-SSA3-2012, Criterios para la ejecución de proyectos de investigación para la salud en seres humanos", "anio": 2013, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5284148&fecha=04/01/2013"},
                {"nombre": "ICMJE — Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work (Author & COI)", "anio": 2024, "url": "https://www.icmje.org/recommendations/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(5, build_lessons(), anio="R4")
