"""Generador de Cirugía General R4 Bloque 6: Investigación Quirúrgica Avanzada y Publicación Científica.
Produce apps/study/galeria/cx-r4-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r4-b6-svg-estudios-ideal",
        "Diseño de estudios quirúrgicos de alto impacto",
        "ECA quirúrgico · Efecto cirujano · Marco IDEAL 0–4 e IDEAL-D · Target trial emulation · Potencia",
        [
            (
                "ECA QUIRÚRGICO",
                "Cegamiento, efecto cirujano y control técnico",
                "Mitigar sesgo con evaluador cegado, diseño expertise-based o conglomerados, manual operatorio estandarizado y auditoría fotográfica o en video.",
            ),
            (
                "MARCO IDEAL",
                "Etapas 0–4 e IDEAL-D para innovación y dispositivos",
                "Preclínico (0), Idea (1), Desarrollo (2a), Exploración (2b), Evaluación con ECA (3) y Estudio a largo plazo con registros (4) sin saltar fases.",
            ),
            (
                "REGISTROS Y RWE",
                "Cohortes prospectivas y target trial emulation",
                "Registros multicéntricos tipo ACS-NSQIP capturan daño raro. Emular el ensayo objetivo alinea elegibilidad, tiempo cero y análisis secuencial.",
            ),
            (
                "RIGOR INICIAL",
                "Potencia realista y registro prospectivo previo",
                "Calcular muestra según diferencia clínica mínima, alfa, beta y atrición. Registrar protocolo y desenlace primario antes del primer paciente.",
            ),
        ],
        nota="Innovar en quirófano exige evaluar curva de aprendizaje y seguridad antes de declarar superioridad.",
    )
    write_clinical_svg(
        "cx-r4-b6-svg-bioestadistica-cirugia",
        "Bioestadística avanzada aplicada a cirugía",
        "Kaplan-Meier y Cox · Riesgos competitivos · Multivariado · PSM/IPTW (SMD <0.10) · Metaanálisis",
        [
            (
                "SUPERVIVENCIA",
                "Censura, Kaplan-Meier, Cox y Fine-Gray",
                "Verificar proporcionalidad antes de reportar HR. Ante muertes no oncológicas frecuentes, usar Fine-Gray o incidencia acumulada.",
            ),
            (
                "MULTIVARIADO",
                "Confusores, eventos por variable y colinealidad",
                "Regla orientativa >=10–15 eventos por grado de libertad para evitar sobreajuste. Evaluar VIF, linealidad y selección teórica en lugar de stepwise.",
            ),
            (
                "PROPENSIÓN",
                "PSM e IPTW con balance SMD <0.10",
                "Modelar probabilidad de intervención solo con variables preoperatorias; verificar superposición y SMD <0.10. La confusión no medida persiste.",
            ),
            (
                "METAANÁLISIS",
                "Efectos aleatorios, I² y sesgo de publicación",
                "Preferir efectos aleatorios si existe heterogeneidad clínica o estadística (I² elevado). Examinar forest plot, funnel plot y certeza global.",
            ),
        ],
        nota="Un valor p menor a 0.05 no corrige sesgo de confusión residual ni sobreajuste del modelo.",
    )
    write_clinical_svg(
        "cx-r4-b6-svg-defensa-tesis",
        "Culminación y defensa de tesis de especialidad",
        "Cierre de base · Flujograma · Resultados limpios · Discusión crítica · Sustentación oral",
        [
            (
                "BASE AUDITADA",
                "Diccionario, datos faltantes y reproducibilidad",
                "Congelar archivo maestro con código reproducible, reglas de validación, diagrama de flujo de exclusiones e imputación múltiple cuando proceda.",
            ),
            (
                "RESULTADOS",
                "Orden lógico sin repetir tablas ni opinar",
                "Comenzar con flujo de participantes y tabla basal; reportar estimadores puntuales con IC 95 % en texto ágil, sin interpretar ni duplicar cifras.",
            ),
            (
                "DISCUSIÓN",
                "Estructura de cinco pasos y limitaciones honestas",
                "Hallazgo principal, contraste con literatura, plausibilidad fisiopatológica, fortalezas y sesgos reales (selección, información, validez externa).",
            ),
            (
                "SUSTENTACIÓN",
                "Conclusiones exactas y defensa metodológica",
                "Cada conclusión responde a un objetivo específico sin extrapolar. Anticipar preguntas sobre tamaño muestral, confusores y aplicabilidad clínica.",
            ),
        ],
        nota="La credibilidad del tesista se mide por la transparencia de sus limitaciones y trazabilidad del análisis.",
    )
    write_clinical_svg(
        "cx-r4-b6-svg-publicacion-cientifica",
        "Redacción y publicación científica en cirugía",
        "EQUATOR · CONSORT 2025/NPT · STROBE · STROCSS · SCARE · PRISMA 2020 · Revisión por pares · ICMJE",
        [
            (
                "GUÍAS EQUATOR",
                "Listas de verificación según diseño quirúrgico",
                "CONSORT 2025/NPT para ECA; STROBE y STROCSS para cohortes; SCARE para casos clínicos; PRISMA 2020 para revisiones sistemáticas.",
            ),
            (
                "REVISTA META",
                "Indexación real y rechazo a depredadoras",
                "Comprobar alcance, PubMed/MEDLINE, comité editorial y tarifas APC transparentes. Desconfiar de correos masivos, revisión exprés y métricas falsas.",
            ),
            (
                "PEER REVIEW",
                "Carta de presentación y respuesta punto a punto",
                "Carta breve con aporte inédito. Responder con tono respetuoso, cambios por página y línea, y sustento técnico si discrepas.",
            ),
            (
                "INTEGRIDAD",
                "Criterios ICMJE, plagio y manipulación visual",
                "Cuatro criterios ICMJE obligatorios para autoría. Declarar conflictos, uso de IA y financiamiento; prohibida fabricación, autoplagio o edición engañosa.",
            ),
        ],
        nota="Reportar completo según EQUATOR no mejora un diseño defectuoso, pero permite evaluarlo con honestidad.",
    )
    write_clinical_svg(
        "cx-r4-b6-svg-mbe-cirugia",
        "MBE en la toma de decisiones quirúrgicas",
        "Tríada clínica · Sesgo industrial · MCID y fragilidad · GRADE · Reversión de dogmas",
        [
            (
                "TRÍADA MBE",
                "Evidencia, destreza del equipo y valores propios",
                "Integrar estimadores externos con competencia técnica local y metas del paciente mediante toma de decisiones compartida y consentimiento honesto.",
            ),
            (
                "SESGO INDUSTRIA",
                "Subrogados, paro precoz y cambio de desenlace",
                "Auditar ClinicalTrials.gov buscando switching del desenlace primario, patrocinio no declarado, exclusiones posaleatorización y sobreinterpretación.",
            ),
            (
                "RELEVANCIA REAL",
                "MCID, NNT e índice de fragilidad en ECA",
                "Comparar el efecto absoluto frente a la diferencia clínica mínima (MCID). Un índice de fragilidad de 1–3 eventos alerta sobre conclusiones inestables.",
            ),
            (
                "GRADE Y DOGMAS",
                "Certeza, fuerza y abandono de prácticas fútiles",
                "GRADE separa certeza (alta a muy baja) de fuerza de recomendación. Reevaluar dogmas como drenajes rutinarios, sonda nasogástrica o cirugía única.",
            ),
        ],
        nota="La significancia estadística sugiere azar bajo; la decisión quirúrgica exige magnitud clínica y riesgo.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b6-diseno-estudios-ideal",
            "numero": 1,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Diseño de estudios quirúrgicos de alto impacto",
            "subtitulo": "Particularidades de los ensayos clínicos aleatorizados en cirugía, efecto cirujano, marco IDEAL 0–4 e IDEAL-D, registros multicéntricos, emulación de ensayo objetivo, cálculo de potencia y registro prospectivo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "ECA quirúrgico, efecto cirujano, diseño expertise-based, marco IDEAL 0–4 e IDEAL-D, registros prospectivos, emulación de ensayo objetivo, potencia y registro prospectivo",
            "preguntaInicial": "Tu servicio desea introducir una nueva anastomosis robótica esofagogástrica y propone compararla de inmediato con la técnica abierta en un ensayo aleatorizado de dos años con solo 60 pacientes por brazo: ¿qué etapa IDEAL omitieron, cómo controlas el efecto cirujano y qué alternativa metodológica resulta éticamente válida antes del ensayo definitivo?",
            "resumen": {
                "intro": "Investigar en cirugía plantea obstáculos metodológicos ajenos a la farmacología clínica: una intervención operatoria es compleja, evoluciona técnicamente con el tiempo, depende de la habilidad del equipo y rara vez permite cegar al operador. El residente de cuarto año debe dominar cómo adaptar los ensayos clínicos aleatorizados (ECA), ubicar toda innovación dentro del marco IDEAL e IDEAL-D, aprovechar registros multicéntricos y cohortes prospectivas mediante emulación de ensayo objetivo y proteger la validez interna con potencia realista y registro prospectivo obligatorio.",
                "secciones": [
                    {
                        "titulo": "Obstáculos propios de los ensayos clínicos aleatorizados en cirugía",
                        "rotulos": [
                            "Cegamiento asimétrico",
                            "Efecto cirujano y aprendizaje",
                            "Estandarización técnica",
                            "Control de calidad operatoria",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b6-svg-estudios-ideal",
                            "Arquitectura de estudios quirúrgicos de alto impacto: ECA, efecto cirujano, fases IDEAL 0–4 e IDEAL-D, emulación de ensayo objetivo y cálculo de potencia.",
                        ),
                        "puntos": [
                            "El cegamiento completo es excepcional en quirófano porque el cirujano conoce siempre la técnica que ejecuta. Cuando el paciente tampoco puede cegarse mediante incisiones idénticas o procedimientos simulados éticamente justificados, persiste alto riesgo de sesgo de realización y detección. Para mitigarlo se emplean desenlaces objetivos duros (mortalidad, reoperación, fuga radiológica confirmada) y adjudicadores externos cegados que revisan reportes operatorios redactados sin revelar la asignación.",
                            "El efecto cirujano refleja la variación sistemática de resultados entre operadores por volumen hospitalario, destreza, anestesia y cuidado perioperatorio. Comparar una técnica todavía en fase ascendente de su curva de aprendizaje frente a un estándar dominado durante décadas penaliza injustamente a la innovación; conviene exigir credenciales mínimas documentadas, número previo de casos y análisis multinivel ajustado por centro y operador.",
                            "Una operación no es una dosis farmacológica idéntica: comprende preparación, energía, extensión de linfadenectomía, sutura y cuidados posoperatorios. Sin un manual técnico detallado que fije pasos obligatorios, opcionales y prohibidos, la heterogeneidad diluye o confunde el efecto real; también deben uniformarse analgesia multimodal y protocolos de recuperación acelerada entre brazos.",
                            "El control de calidad quirúrgico verifica adherencia intraoperatoria real mediante fotografías estandarizadas de la pieza fresca, auditoría independiente de videos y listas de verificación operatorias antes de incluir centros. Vigilar tasas de conversión, sangrado y ganglios cosechados por institución permite corregir desviaciones tempranas antes de comprometer la potencia.",
                        ],
                    },
                    {
                        "titulo": "Estrategias de aleatorización: expertise-based y conglomerados",
                        "rotulos": [
                            "Aleatorización por experto",
                            "Conglomerados y stepped-wedge",
                            "Momento óptimo de asignar",
                            "Preferencias y reclutamiento",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-diseno-eca-no-inferioridad",
                            "Diseño racional de ensayos aleatorizados, superioridad frente a no inferioridad, poder estadístico y selección de medidas de asociación en investigación clínica.",
                        ),
                        "puntos": [
                            "El diseño basado en experiencia (expertise-based RCT) asigna al paciente a un cirujano que domina exclusivamente el procedimiento A o a otro que domina exclusivamente el procedimiento B, en lugar de forzar a un solo operador a ejecutar técnicas con distinta comodidad o convicción. Así se reduce el efecto cirujano diferencial, disminuye el cruce no planificado entre brazos y mejora el equilibrio ético, aunque complica la logística hospitalaria y exige mayor coordinación institucional.",
                            "La aleatorización por conglomerados (cluster RCT) asigna hospitales, servicios o guardias completas en vez de pacientes individuales. Resulta especialmente valiosa al evaluar intervenciones organizacionales o culturales —como listas de seguridad, paquetes de prevención de infección de sitio quirúrgico o vías de recuperación acelerada— donde contaminar al paciente contiguo es inevitable. En el formato escalonado (stepped-wedge), todos los centros adoptan finalmente la intervención en secuencia aleatoria, aunque exige corregir correlación intraconglomerado y tendencias temporales.",
                            "El momento de la aleatorización define qué pacientes entran al denominador por intención de tratar. Aleatorizar en consulta externa incrementa las cancelaciones y cruces preoperatorios si el paciente progresa o rechaza el brazo; aleatorizar en quirófano tras confirmar resecabilidad laparoscópica evita excluir casos inoperables asimétricamente y reduce desgaste posaleatorización, aunque exige consentimiento informado anticipado y logística ágil del equipo investigador en el área quirúrgica.",
                            "El reclutamiento quirúrgico suele fallar por falta de equilibrio clínico real ante preferencias marcadas de cirujanos y pacientes. Un estudio piloto con entrevista cualitativa, comunicación neutra de la incertidumbre y registro de rechazos sostienen tasas viables de inclusión y representatividad.",
                        ],
                    },
                    {
                        "titulo": "Marco IDEAL 0–4 e IDEAL-D para innovación quirúrgica y dispositivos",
                        "rotulos": [
                            "Etapas preclínica, Idea y Desarrollo",
                            "Etapa 2b: Exploración",
                            "Etapas 3 y 4: ECA y largo plazo",
                            "Extensión IDEAL-D para dispositivos",
                        ],
                        "puntos": [
                            "La Colaboración IDEAL (Idea, Development, Exploration, Assessment, Long-term study) propuso una ruta escalonada equivalente a las fases farmacológicas, ampliada en 2019 con una etapa preclínica 0 en cadáveres, simuladores o modelos animales. La etapa 1 (Idea) describe el primer uso en humanos en uno o pocos casos para demostrar prueba de concepto y seguridad inmediata. La etapa 2a (Desarrollo) incluye series pequeñas consecutivas donde la técnica se modifica de forma iterativa registrando cada ajuste.",
                            "La etapa 2b (Exploración) constituye el puente decisivo antes de un ensayo definitivo: emplea estudios prospectivos multicéntricos colaborativos para estandarizar la intervención, cuantificar la curva de aprendizaje con gráficos de suma acumulada, definir criterios de elegibilidad y alcanzar consenso sobre desenlaces relevantes. Omitir esta fase explica por qué muchos ensayos quirúrgicos prematuros comparan versiones inestables de una operación nueva y arrojan resultados inconcluyentes o engañosos.",
                            "La etapa 3 (Evaluación) corresponde al estudio comparativo formal —idealmente un ECA pragmático o multicéntrico bien potenciado, o cuando resulte inviable un diseño cuasiexperimental robusto— que confronta la innovación madura contra la práctica estándar. Finalmente, la etapa 4 (Estudio a largo plazo) recurre a registros poblacionales obligatorios y seguimiento extendido para vigilar complicaciones tardías raras, durabilidad funcional, migración de indicaciones y desempeño real fuera de centros académicos líderes.",
                            "La extensión IDEAL-D adapta este ciclo al desarrollo regulatorio de dispositivos quirúrgicos como mallas, grapadoras, prótesis endovasculares o plataformas robóticas. Busca sustituir la aprobación binaria basada en equivalencia histórica superficial por vigilancia gradual durante toda la vida útil del producto: trazabilidad única por lote e implante, reporte transparente de fallas mecánicas y acceso condicionado a registro obligatorio cuando la evidencia comparativa aún es inmadura, previniendo desastres poscomercialización.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tres cirujanos acaban de modificar una anastomosis pancreatoyeyunal y planean ejecutar un ECA nacional de 400 pacientes para demostrar menor incidencia de fístula pancreática. Según IDEAL, ¿qué paso intermedio falta antes del ensayo etapa 3?",
                            "respuesta": "Falta completar las etapas 2a (registro prospectivo iterativo de modificaciones técnicas hasta estabilizarla) y 2b (estudio prospectivo multicéntrico de exploración para documentar curva de aprendizaje, seguridad basal, reproducibilidad y consenso sobre criterios de calidad y desenlaces).",
                        },
                    },
                    {
                        "titulo": "Registros multicéntricos prospectivos de gran escala",
                        "rotulos": [
                            "Ventajas de escala y vigilancia",
                            "Estandarización de definiciones",
                            "Auditoría y ajuste por riesgo",
                            "Limitaciones inherentes",
                        ],
                        "puntos": [
                            "Los registros prospectivos multicéntricos de gran escala —como ACS-NSQIP, registros nacionales de hernia, cirugía bariátrica o cáncer colorrectal— complementan al ECA cuando el desenlace es infrecuente, tarda décadas en aparecer o involucra subgrupos excluidos de ensayos clásicos. Permiten detectar señales raras de mortalidad, lesiones vasculares o fallas protésicas con miles de pacientes reales y evaluar equidad y desempeño entre hospitales comunitarios y terciarios.",
                            "La validez de un registro depende por completo de definiciones operacionales estandarizadas y reproducibles desde el ingreso. Clasificar complicaciones según Clavien-Dindo o el índice integral de complicaciones, emplear consensos internacionales como ISGPS para fístula pancreática y fijar ventanas temporales uniformes (30 y 90 días, un año) impide comparaciones distorsionadas entre instituciones que registran únicamente eventos graves frente a quienes documentan toda desviación menor.",
                            "Los registros de alta calidad emplean gestores independientes entrenados, auditorías aleatorias contra expediente electrónico y ajuste validado por riesgo basal. Con ello producen comparaciones justas entre centros (gráficos de embudo o razones observado/esperado) que guían mejora continua de calidad quirúrgica.",
                            "Pese a su potencia y validez externa, los registros sufren confusión residual por indicación, variables omitidas —fragilidad, textura pancreática, dificultad operatoria— y pérdidas tardías. Rara vez sustituyen a un ECA causal, pero sostienen la etapa IDEAL 4 y la mejora institucional.",
                        ],
                    },
                    {
                        "titulo": "Cohortes prospectivas y emulación de ensayo objetivo",
                        "rotulos": [
                            "Protocolo del ensayo ideal",
                            "Alineación del tiempo cero",
                            "Sesgo de tiempo inmortal",
                            "Estimar efecto y robustez",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-rwe-ciencia-datos-desinformacion",
                            "Pipeline de evidencia del mundo real: emulación de ensayo objetivo, alineación temporal, control riguroso de sesgos y lectura crítica de datos observacionales.",
                        ),
                        "puntos": [
                            "Cuando un ECA resulta poco ético, prohibitivamente costoso o inviable por urgencia clínica, la emulación de ensayo objetivo (target trial emulation) de Hernán y Robins obliga a redactar primero el protocolo hipotético del ensayo aleatorizado ideal que respondería la pregunta. Dicho protocolo especifica siete componentes explícitos: criterios de elegibilidad, estrategias de tratamiento, mecanismo de asignación, inicio y fin del seguimiento, desenlace, contraste causal y plan de análisis estadístico.",
                            "El aporte metodológico más transformador de emular un ensayo objetivo es sincronizar exactamente el tiempo cero: el instante en que se verifican criterios de elegibilidad, se asigna la estrategia terapéutica y comienza a medirse el seguimiento debe coincidir. Desalinear estos momentos —por ejemplo, seleccionar pacientes supervivientes hasta cierta semana o evaluar desenlaces antes de confirmar la exposición— induce sesgos severos que ningún ajuste multivariado posterior puede reparar.",
                            "El sesgo de tiempo inmortal surge cuando un paciente debe permanecer libre del evento (sobrevivir o no recurrir) para poder recibir la intervención diferida, como ocurre al comparar quimioterapia adyuvante poscolectomía o reparación electiva frente a vigilancia. Dicho periodo previo se adjudica erróneamente al grupo tratado, inflando de forma artificial la supervivencia. Se corrige mediante asignación secuencial, clonación-censura-ponderación o modelado de la exposición como covariable dependiente del tiempo.",
                            "Además, las cohortes prospectivas de calidad deben definir a priori los confusores basales mediante gráficos acíclicos dirigidos (DAG) para evitar ajustar por mediadores o colisionadores, distinguir con claridad el efecto por intención de tratar del efecto por protocolo y ejecutar análisis de sensibilidad con desenlaces control negativos. Cuando un observacional emula fielmente el ensayo objetivo, sus estimaciones se aproximan notablemente a las de ensayos reales equivalentes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una cohorte compara mortalidad a un año en pacientes con pancreatitis necrotizante sometidos a necrosectomía tardía (después de 4 semanas) frente a manejo conservador inicial, contando el tiempo desde el ingreso en urgencias. ¿Qué sesgo crítico invalida la comparación?",
                            "respuesta": "Sesgo de tiempo inmortal: quienes llegaron a necrosectomía tardía necesariamente sobrevivieron las primeras cuatro semanas sin morir de falla orgánica precoz, otorgando una ventaja artificial enorme al grupo intervenido. Debe emularse un ensayo objetivo alineando el tiempo cero o usando clonación-censura-ponderación.",
                        },
                    },
                    {
                        "titulo": "Cálculo de potencia, margen de no inferioridad y registro prospectivo",
                        "rotulos": [
                            "Componentes del tamaño muestral",
                            "Superioridad vs. no inferioridad",
                            "Atrición y conglomerados",
                            "Registro en ClinicalTrials.gov",
                        ],
                        "puntos": [
                            "Todo estudio comparativo exige calcular muestra a priori con cuatro parámetros: tasa basal en el control, diferencia clínica mínima relevante, error tipo I bilateral (alfa 0.05) y poder estadístico de 80–90 % (beta 0.10–0.20). Asumir efectos exageradamente grandes genera estudios subpotenciados que fracasan por imprecisión.",
                            "En ensayos de no inferioridad —frecuentes al comparar laparoscopía o manejo no operatorio contra cirugía estándar— se fija a priori el margen clínico máximo aceptable (delta), nunca derivado de los datos. Deben reportarse y concordar tanto intención de tratar como por protocolo, pues los cruces diluyen diferencias reales y favorecen falsamente concluir no inferioridad.",
                            "El cálculo crudo debe inflarse considerando pérdidas anticipadas, cruces entre técnicas, riesgos competitivos y efecto de diseño en conglomerados según correlación intraconglomerado y tamaño por centro. Los análisis interinos exigen reglas formales de paro (como O’Brien-Fleming) supervisadas por un comité independiente de monitoreo de datos y seguridad.",
                            "El registro prospectivo en plataformas reconocidas como ClinicalTrials.gov, ISRCTN o PROSPERO (en revisiones sistemáticas) debe completarse antes de reclutar al primer paciente. Esto bloquea el reporte selectivo y cambios ocultos del desenlace primario, exigiendo precisar criterios de elegibilidad, marco temporal exacto y plan estadístico preespecificado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un protocolo quiere demostrar que el drenaje selectivo no es inferior al drenaje sistemático en fístula pancreática grado B/C (tasa basal 15 %), fijando un margen de no inferioridad de +5 % y espera 10 % de pérdidas. ¿Qué análisis deben coincidir para aceptar la conclusión?",
                            "respuesta": "Deben concordar el análisis por intención de tratar y el análisis por protocolo: el límite superior del IC 95 % para la diferencia absoluta no debe rebasar +5 % en ninguno, porque los cruces entre brazos sesgan hacia la hipótesis de no inferioridad.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Ruta metodológica IDEAL y elección de diseño quirúrgico",
                    "columnas": ["Etapa IDEAL", "Objetivo central", "Diseño recomendado", "Métrica o hito clave"],
                    "filas": [
                        ["0 (Preclínico)", "Factibilidad y seguridad biológica", "Cadáver, simulador o modelo animal", "Mecanismo reproducible sin daño crítico"],
                        ["1 (Idea)", "Primera experiencia humana", "Reporte o serie de 1–5 casos", "Prueba de concepto y evento adverso precoz"],
                        ["2a (Desarrollo)", "Estabilizar técnica iterativa", "Cohorte prospectiva secuencial", "Registro explícito de cada modificación"],
                        ["2b (Exploración)", "Estandarización y curva", "Cohorte multicéntrica colaborativa", "Curva de aprendizaje, consenso y piloto"],
                        ["3 (Evaluación)", "Eficacia y efectividad comparada", "ECA (expertise/cluster) o target trial", "Potencia real, control de calidad y registro"],
                        ["4 (Largo plazo)", "Vigilancia tardía e indicaciones", "Registro poblacional auditado", "Complicaciones raras y durabilidad real"],
                    ],
                },
                "banderas_rojas": [
                    "Lanzar un ECA multicéntrico etapa 3 mientras los cirujanos todavía atraviesan la fase ascendente de su curva de aprendizaje.",
                    "Ejecutar un estudio quirúrgico de no inferioridad reportando únicamente análisis por intención de tratar cuando hubo cruces frecuentes entre técnicas.",
                    "Comparar cirugía tardía frente a manejo conservador contando tiempo desde el ingreso sin corregir el sesgo de tiempo inmortal.",
                    "Reclutar pacientes en un ensayo clínico quirúrgico antes de registrarlo prospectivamente en ClinicalTrials.gov o una plataforma equivalente.",
                    "Declarar ausencia de diferencia clínica basándose en un estudio subpotenciado con intervalos de confianza que incluyen beneficios y daños enormes.",
                ],
                "perlas": [
                    "La aleatorización basada en experiencia (expertise-based) reduce el efecto cirujano diferencial y evita que un operador ejecute técnicas que no domina.",
                    "Un manual operatorio con pasos obligatorios y auditoría de videos o fotografías preserva la fidelidad técnica en ensayos quirúrgicos multicéntricos.",
                    "IDEAL 2b es el escalón que con más frecuencia se omite, provocando ensayos etapa 3 prematuros con técnicas inestables y alta variabilidad.",
                    "En IDEAL-D los dispositivos implantables requieren trazabilidad única y vigilancia gradual durante todo su ciclo de vida poscomercialización.",
                    "Alinear elegibilidad, asignación e inicio del seguimiento (tiempo cero) elimina el sesgo de tiempo inmortal en cohortes observacionales.",
                    "Un ensayo de no inferioridad exige margen delta clínico fijado a priori y concordancia entre análisis por intención de tratar y por protocolo.",
                ],
            },
            "guion": {
                "entrada": "Abrimos el bloque de investigación quirúrgica avanzada en R4 analizando cómo diseñar estudios que resistan el escrutinio internacional. Veremos por qué operar no equivale a administrar un fármaco y cómo alinear ECA, marco IDEAL, registros prospectivos y emulación de ensayo objetivo.",
                "puentes": [
                    "Iniciemos con los cuatro desafíos clásicos del ensayo quirúrgico: cegamiento limitado, efecto cirujano, estandarización técnica y auditoría de calidad operatoria.",
                    "Revisemos ahora las herramientas de aleatorización pensadas para quirófano, desde diseños por experto y conglomerados hasta el momento exacto de asignar al paciente.",
                    "Ubiquemos toda técnica y dispositivo nuevo en el marco IDEAL 0 a 4 y su extensión IDEAL-D para no saltar jamás hacia comparaciones prematuras.",
                    "Veamos el papel complementario de los registros prospectivos multicéntricos de gran escala para detectar daños raros y auditar resultados reales entre centros.",
                    "Cuando el ensayo aleatorizado sea inviable, aprendamos a emular un ensayo objetivo alineando el tiempo cero y neutralizando el sesgo de tiempo inmortal.",
                    "Cerraremos con cálculo realista de potencia, rigor en ensayos de no inferioridad y el registro prospectivo obligatorio antes del primer paciente.",
                ],
                "cierre": "La próxima vez que leas o propongas un protocolo quirúrgico, revisa tres sellos de calidad: etapa IDEAL correcta, control explícito del efecto cirujano y registro prospectivo previo con potencia honesta.",
            },
            "tarjetas": [
                card("¿Qué estrategia permite mitigar el sesgo de detección en un ECA quirúrgico cuando no es factible cegar al operador?", "Seleccionar desenlaces objetivos duros y emplear adjudicadores externos enmascarados que revisen reportes operatorios o imágenes sin información sobre la asignación."),
                card("¿En qué consiste el efecto cirujano dentro de un ensayo clínico operatorio y cómo se controla desde el diseño?", "Es la variación sistemática de resultados atribuible a destreza, volumen y entorno del operador; se controla mediante credenciales mínimas, manual técnico estandarizado, auditoría y diseño expertise-based."),
                card("¿Qué ventaja principal ofrece un ensayo aleatorizado basado en experiencia (expertise-based RCT) frente a la aleatorización convencional?", "Permite que cada paciente sea operado por un cirujano que domina plenamente la técnica asignada, reduciendo el aprendizaje asimétrico, los cruces y el sesgo de preferencia."),
                card("¿Cuándo resulta preferible la aleatorización por conglomerados (cluster RCT) en investigación quirúrgica?", "Cuando la intervención es organizacional o cultural (listas de seguridad, protocolos de recuperación acelerada) y asignar pacientes individuales provocaría contaminación entre grupos."),
                card("¿Qué caracteriza a la etapa 2a (Desarrollo) frente a la etapa 2b (Exploración) dentro del marco IDEAL?", "La etapa 2a registra modificaciones iterativas en cohortes pequeñas hasta estabilizar la técnica; la 2b ejecuta un estudio prospectivo multicéntrico para estandarizarla y cuantificar la curva de aprendizaje."),
                card("¿Por qué nació la extensión IDEAL-D para dispositivos médicos y quirúrgicos?", "Para reemplazar la aprobación binaria basada en equivalencia histórica por una evaluación gradual con trazabilidad única y registros obligatorios durante toda la vida útil del implante."),
                card("¿Qué ventaja estructural aporta un registro prospectivo auditado como ACS-NSQIP frente a un ensayo clínico aleatorizado?", "Mayor validez externa, miles de casos del mundo real y potencia para detectar complicaciones tardías o raras, siempre que use definiciones estandarizadas y ajuste por riesgo."),
                card("¿Cuáles son los siete componentes esenciales al redactar el protocolo de una emulación de ensayo objetivo?", "Elegibilidad, estrategias terapéuticas, asignación, tiempo de inicio y fin del seguimiento, desenlace, contraste causal y plan de análisis estadístico explícitos."),
                card("¿Cómo se origina y corrige el sesgo de tiempo inmortal en una cohorte quirúrgica comparativa?", "Surge al exigir sobrevivir libre de evento para recibir una intervención diferida contando el seguimiento desde el ingreso; se corrige alineando el tiempo cero o usando clonación-censura-ponderación."),
                card("¿Qué papel cumplen los gráficos acíclicos dirigidos (DAG) antes de ajustar una cohorte prospectiva?", "Identifican teóricamente qué variables son confusores reales que deben ajustarse y cuáles son mediadores o colisionadores cuyo ajuste introduciría sesgo artificial."),
                card("En un ensayo quirúrgico de no inferioridad, ¿por qué no basta reportar únicamente el análisis por intención de tratar?", "Porque las pérdidas y cruces entre técnicas diluyen diferencias verdaderas y sesgan falsamente hacia no inferioridad; deben concordar intención de tratar y por protocolo."),
                card("¿Qué momento exacto exige el registro público en ClinicalTrials.gov para ser considerado prospectivo?", "Antes de reclutar al primer participante, preespecificando desenlaces primarios, secundarios, marco temporal y plan estadístico para impedir reporte selectivo."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un equipo quirúrgico diseña un ensayo multicéntrico para comparar esofagectomía mínimamente invasiva frente a abierta en adenocarcinoma distal. Solo dos cirujanos conocen la técnica laparoscópica y llevan 12 casos cada uno. ¿Qué riesgo metodológico principal amenaza al estudio?",
                    [
                        ("Efecto cirujano por curva de aprendizaje incompleta que penaliza injustamente al brazo innovador", True, "Exacto: comparar una técnica todavía en aprendizaje contra un estándar consolidado viola el equilibrio técnico y debería precederse por etapa IDEAL 2b."),
                        ("Ausencia de colinealidad entre las variables demográficas basales", False, "La colinealidad pertenece a modelos de regresión multivariada, no a la madurez técnica del operador."),
                        ("Exceso de potencia estadística por incluir dos cirujanos", False, "Un número reducido de operadores inexpertos reduce la validez externa y puede elevar complicaciones."),
                        ("Sesgo de publicación por usar un desenlace binario", False, "El sesgo de publicación ocurre al difundir o retener resultados tras concluir el estudio."),
                    ],
                ),
                preg(
                    2,
                    "Para reducir el cruce de pacientes y la incomodidad técnica de operar abordajes distintos, un protocolo decide asignar cada paciente aleatoriamente a un cirujano experto en vía abierta o a otro experto en vía laparoscópica. ¿Cómo se denomina este diseño?",
                    [
                        ("Estudio transversal retrospectivo multicéntrico", False, "No es observacional ni transversal; existe asignación aleatoria prospectiva."),
                        ("Ensayo aleatorizado basado en experiencia (expertise-based RCT)", True, "Correcto: cada operador ejecuta únicamente la técnica que domina, disminuyendo sesgos por preferencia y aprendizaje diferencial."),
                        ("Estudio de casos y controles anidado", False, "Ese diseño selecciona controles dentro de una cohorte ya existente tras ocurrir el desenlace."),
                        ("Ensayo escalonado por conglomerados (stepped-wedge)", False, "El diseño stepped-wedge despliega la intervención progresivamente por hospitales completos en el tiempo."),
                    ],
                ),
                preg(
                    3,
                    "Una nueva malla bioabsorbible para hernia hiatal ha mostrado factibilidad en cinco pacientes en un solo hospital, pero los cirujanos todavía ajustan la técnica de fijación cada mes. ¿A qué etapa IDEAL corresponde este momento?",
                    [
                        ("Etapa 4 (Estudio a largo plazo)", False, "La etapa 4 vigila desempeño tardío mediante registros una vez establecida la técnica en práctica amplia."),
                        ("Etapa 3 (Evaluación comparativa definitiva)", False, "Es prematuro ejecutar un ensayo definitivo mientras el procedimiento sigue cambiando activamente."),
                        ("Etapa 2a (Desarrollo)", True, "Exacto: series pequeñas consecutivas con modificaciones iterativas documentadas prospectivamente definen la etapa 2a de desarrollo."),
                        ("Etapa 0 (Preclínico)", False, "La etapa 0 comprende pruebas previas al primer uso en humanos, como cadáveres o modelos animales."),
                    ],
                ),
                preg(
                    4,
                    "Un hospital planea implementar un nuevo paquete de prevención de infección de sitio quirúrgico en seis pisos de cirugía. Debido a que residentes y enfermeras rotan entre camas del mismo piso, asignar pacientes de forma individual contaminaría el brazo control. ¿Qué diseño resuelve este problema?",
                    [
                        ("Reporte de serie de casos consecutivos según SCARE", False, "No ofrece grupo control concurrente ni permite estimar efectividad causal."),
                        ("Estudio de casos y controles con emparejamiento 1:1", False, "No evita la contaminación de prácticas en tiempo real ni controla confusión organizacional."),
                        ("Asignación no aleatoria por turno vespertino", False, "Introduce sesgos graves por diferencias en personal, gravedad y recursos por turno."),
                        ("Aleatorización por conglomerados o diseño stepped-wedge por piso/centro", True, "Correcto: asignar unidades completas minimiza contaminación y permite ajustar por correlación intraconglomerado y tendencia temporal."),
                    ],
                ),
                preg(
                    5,
                    "Al revisar un estudio observacional sobre colecistitis aguda grave, notas que compararon colecistostomía seguida de colecistectomía tardía frente a manejo conservador, midiendo supervivencia desde el día del ingreso hospitalario. ¿Qué sesgo crítico compromete la conclusión?",
                    [
                        ("Sesgo de tiempo inmortal en favor de quienes llegaron a colecistectomía tardía", True, "Exacto: tuvieron que sobrevivir sin eventos fatales previos para alcanzar la cirugía diferida, inflando falsamente su supervivencia."),
                        ("Sesgo de recuerdo diferencial por entrevista telefónica", False, "La colecistectomía y la muerte son datos objetivos registrados en expediente, no dependientes de memoria."),
                        ("Sobreajuste por incluir más de 10 eventos por covariable", False, "La regla de 10 eventos por variable previene el sobreajuste, no lo provoca."),
                        ("Sesgo de verificación por estándar de oro ausente", False, "Aplica principalmente a estudios de exactitud diagnóstica, no a cohortes terapéuticas de supervivencia."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es el aporte central de aplicar el marco de emulación de ensayo objetivo (target trial emulation) en grandes bases quirúrgicas prospectivas?",
                    [
                        ("Eliminar automáticamente toda confusión no medida igual que un ECA doble ciego", False, "Ningún método observacional elimina por completo confusores no registrados en la base."),
                        ("Obligar a especificar el protocolo hipotético ideal y alinear criterios de elegibilidad, asignación e inicio del seguimiento (tiempo cero)", True, "Correcto: esta disciplina previene sesgos evitables de selección y tiempo inmortal desde el diseño."),
                        ("Permitir omitir el cálculo del tamaño muestral y la definición de confusores", False, "Al contrario, exige preespecificar confusores con rigor causal y precisión estimada."),
                        ("Sustituir la necesidad de registros auditados como ACS-NSQIP", False, "La emulación aprovecha precisamente registros de alta calidad; no los reemplaza."),
                    ],
                ),
                preg(
                    7,
                    "Un ensayo compara antibióticos solos contra apendicectomía buscando demostrar no inferioridad con un margen delta de 8 % en complicaciones a 90 días. Durante el estudio 28 % de los pacientes en antibióticos cruzan a cirugía. ¿Cómo debe interpretarse la no inferioridad?",
                    [
                        ("Aceptarla solo con el análisis por intención de tratar porque es siempre más estricto", False, "En no inferioridad, el análisis por intención de tratar tiende a aproximar los brazos cuando hay cruces y puede ser anticonservador."),
                        ("Ampliar el margen delta a 15 % tras conocer los resultados finales", False, "Modificar el margen post hoc constituye manipulación metodológica inaceptable."),
                        ("Exigir concordancia entre análisis por intención de tratar y por protocolo sin rebasar el margen de 8 % fijado a priori", True, "Exacto: ambos análisis deben respaldar la no inferioridad para que los cruces no oculten un daño real."),
                        ("Eliminar del artículo al 28 % que cruzó sin mencionarlo en el flujograma", False, "Ocultar participantes viola por completo la transparencia y genera sesgo grave."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuándo debe registrarse un ensayo clínico quirúrgico en ClinicalTrials.gov para proteger su transparencia editorial?",
                    [
                        ("Después de terminar la redacción de la discusión y elegir revista", False, "Constituye registro retrospectivo y motiva rechazo automático en revistas indexadas."),
                        ("Solo si el resultado primario resulta estadísticamente significativo", False, "Esa práctica perpetúa el sesgo de publicación y oculta evidencia negativa."),
                        ("Al cerrar el análisis estadístico antes de la revisión por pares", False, "Ya permite haber cambiado desenlaces o subgrupos tras mirar los datos."),
                        ("De manera prospectiva antes de reclutar al primer participante, detallando desenlaces y plan estadístico", True, "Correcto: el registro previo impide cambiar desenlaces primarios y reduce el reporte selectivo."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "De la idea innovadora al ensayo multicéntrico sin saltar etapas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Tu jefatura quiere lanzar un ECA nacional comparando una nueva anastomosis robótica esofagogástrica realizada solo por dos cirujanos con 8 casos previos frente a la técnica abierta tradicional. ¿Qué recomiendas primero?",
                        "opciones": [
                            {"t": "Frenar el ECA etapa 3 y ejecutar primero una cohorte prospectiva IDEAL 2a/2b para estabilizar la técnica, medir la curva de aprendizaje y auditar seguridad", "ok": True, "ir": "n2", "fb": "Criterio metodológico de alto nivel: evitas un ensayo prematuro distorsionado por efecto cirujano e inestabilidad técnica."},
                            {"t": "Arrancar mañana el ECA con 50 pacientes por brazo sin manual operatorio para publicar rápido", "ok": False, "ir": "n1", "fb": "Doble error: salta IDEAL 2b y carece de potencia y estandarización técnica."},
                            {"t": "Publicar solo los cinco mejores casos exitosos omitiendo las fugas tempranas", "ok": False, "ir": "n1", "fb": "Sesgo de reporte inaceptable y falta grave contra la integridad científica."},
                        ],
                    },
                    "n2": {
                        "texto": "Un año después, con la técnica ya estandarizada en ocho centros y curvas superadas, diseñan el ECA definitivo etapa 3. ¿Cómo blindas la calidad quirúrgica y la evaluación del desenlace primario?",
                        "opciones": [
                            {"t": "Permitir que cada centro opere libremente como acostumbre y pedir al mismo cirujano que juzgue si hubo fuga", "ok": False, "ir": "n2", "fb": "Introduce heterogeneidad técnica extrema y sesgo severo de detección."},
                            {"t": "Establecer manual operatorio obligatorio, auditoría en video de casos aleatorios, adjudicador externo cegado para fugas y registro previo en ClinicalTrials.gov", "ok": True, "ir": "n3", "fb": "Excelente: aseguras fidelidad técnica, evaluación objetiva y transparencia total antes del primer paciente."},
                            {"t": "Registrar el ensayo solo cuando se haya completado el 80 % del reclutamiento", "ok": False, "ir": "n2", "fb": "Es registro retrospectivo y vulnera los requisitos editoriales internacionales."},
                        ],
                    },
                    "n3": {
                        "texto": "Mientras el ensayo recluta, te solicitan comparar en un registro nacional si la resección temprana supera a la diferida en un subgrupo inoperable de pacientes de alto riesgo. ¿Cómo previenes sesgo de tiempo inmortal?",
                        "opciones": [
                            {"t": "Excluir a los que murieron esperando cirugía y mantener el tiempo cero en el diagnóstico", "ok": False, "ir": "n3", "fb": "Eso genera precisamente sesgo de tiempo inmortal artificial a favor de la cirugía."},
                            {"t": "Comparar solo promedios crudos de estancia hospitalaria sin ajuste alguno", "ok": False, "ir": "n3", "fb": "Ignora confusión basal grave y estructura temporal del seguimiento."},
                            {"t": "Rediseñar el análisis como emulación de ensayo objetivo alineando criterios, asignación y tiempo cero mediante clonación-censura-ponderación y confusores definidos por DAG", "ok": True, "ir": "fin", "fb": "Rigor R4 completo: controlas sesgo temporal, confusión medida y delimitas explícitamente los alcances causales."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido con éxito. Dominaste la adaptación del ECA al quirófano, la progresión IDEAL 0–4/IDEAL-D, la auditoría quirúrgica y la emulación de ensayo objetivo.",
                    },
                },
            },
            "guias": [
                {"nombre": "IDEAL Collaboration — Evolution and Further Development of the IDEAL Framework (Annals of Surgery)", "anio": 2019, "url": "https://doi.org/10.1097/SLA.0000000000002794"},
                {"nombre": "IDEAL-D — Rational Framework for Evaluating and Regulating Medical Devices (BMJ)", "anio": 2016, "url": "https://doi.org/10.1136/bmj.i2372"},
                {"nombre": "Hernán & Robins — Using Big Data to Emulate a Target Trial (Am J Epidemiol)", "anio": 2016, "url": "https://doi.org/10.1093/aje/kwv254"},
                {"nombre": "IDEAL Collaboration — Official Framework & Resources", "anio": 2024, "url": "https://www.ideal-collaboration.net/"},
                {"nombre": "ClinicalTrials.gov — U.S. National Library of Medicine Registry", "anio": 2025, "url": "https://clinicaltrials.gov/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b6-bioestadistica-avanzada-cirugia",
            "numero": 2,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Bioestadística avanzada aplicada a cirugía",
            "subtitulo": "Análisis de supervivencia en oncología quirúrgica (Kaplan-Meier, log-rank, Cox y riesgos competitivos Fine-Gray), regresión multivariada, puntaje de propensión (PSM/IPTW) y metaanálisis",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Supervivencia Kaplan-Meier, log-rank, Cox y Fine-Gray, regresión multivariada y EPV, colinealidad, PSM/IPTW con SMD <0.10 y metaanálisis (I², forest y funnel plot)",
            "preguntaInicial": "Un estudio retrospectivo compara gastrectomía robótica frente a laparoscópica en ancianos frágiles reportando HR 0.72 para recurrencia tumoral mediante Cox estándar sin revisar proporcionalidad ni muertes no oncológicas, tras emparejar solo por edad y sexo: ¿qué tres fallas bioestadísticas impiden aceptar ese resultado como causal?",
            "resumen": {
                "intro": "Leer y producir cirugía de alto nivel requiere superar el uso mecánico de pruebas bivariadas y valores p aislados. En oncología quirúrgica dominan los desenlaces dependientes del tiempo con datos censurados y riesgos competitivos; en estudios observacionales se intenta controlar confusión mediante regresión multivariada o puntajes de propensión; y en la síntesis de evidencia el metaanálisis integra estimaciones heterogéneas. Comprender los supuestos y trampas de cada herramienta protege al residente de conclusiones engañosas.",
                "secciones": [
                    {
                        "titulo": "Supervivencia en oncología quirúrgica: censura, Kaplan-Meier y log-rank",
                        "rotulos": [
                            "Naturaleza de los datos censurados",
                            "Censura informativa vs. no informativa",
                            "Curvas de Kaplan-Meier y tablas",
                            "Prueba log-rank y sus límites",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b6-svg-bioestadistica-cirugia",
                            "Mapa conceptual de bioestadística quirúrgica avanzada: supervivencia y Fine-Gray, regresión multivariada, PSM/IPTW y metaanálisis con evaluación de heterogeneidad.",
                        ),
                        "puntos": [
                            "El análisis de supervivencia evalúa no solo si ocurrió el evento —muerte global, recurrencia tumoral o falla de anastomosis—, sino cuándo ocurrió. Su rasgo distintivo es la censura por la derecha: pacientes vivos sin evento al cierre del estudio o perdidos durante el seguimiento aportan tiempo válido hasta su último contacto y no deben eliminarse ni tratarse simplemente como curados.",
                            "La validez de Kaplan-Meier y log-rank exige censura no informativa: quienes dejan de seguirse deben tener igual riesgo futuro del evento que quienes permanecen observados. Si los pacientes más graves abandonan la consulta porque ingresan a cuidados paliativos en otro hospital, la censura es informativa y las curvas sobreestiman artificialmente la supervivencia oncológica real.",
                            "El estimador de Kaplan-Meier recalcula la probabilidad acumulada libre de evento en cada instante exacto de falla, trazando escalones con marcas verticales para censurados. Toda figura quirúrgica publicable debe mostrar debajo la tabla de pacientes en riesgo y bandas de confianza del 95 %, evitando sobreinterpretar la cola derecha con pocos sujetos.",
                            "La prueba log-rank compara globalmente las curvas ponderando igual todo el seguimiento, pero no cuantifica magnitud del efecto ni ajusta confusores como estadio TNM o quimioterapia adyuvante. Además, pierde sensibilidad drásticamente cuando las curvas se cruzan durante el seguimiento —por ejemplo, mayor mortalidad temprana seguida de ventaja tardía— exigiendo tiempo medio restringido de supervivencia.",
                        ],
                    },
                    {
                        "titulo": "Modelo de Cox, proporcionalidad de riesgos y riesgos competitivos Fine-Gray",
                        "rotulos": [
                            "Interpretación del hazard ratio",
                            "Supuesto de riesgos proporcionales",
                            "Qué es un riesgo competitivo",
                            "Fine-Gray vs. causa-específico",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-bioestadistica-cox-metaanalisis",
                            "Síntesis visual de bioestadística aplicada: regresión logística, curvas Kaplan-Meier, riesgos proporcionales de Cox y arquitectura del metaanálisis con diagramas de bosque.",
                        ),
                        "puntos": [
                            "La regresión de riesgos proporcionales de Cox estima el hazard ratio (HR) con intervalo de confianza del 95 % ajustando simultáneamente por covariables pronósticas continuas o categóricas. El HR expresa la razón instantánea de tasas de evento entre dos grupos durante todo el periodo analizado; conviene no confundirlo con un riesgo relativo acumulado, pues un HR de 0.70 indica reducción del 30 % en la tasa instantánea, no necesariamente 30 % más pacientes curados al quinto año.",
                            "El supuesto central de Cox exige proporcionalidad de riesgos: el HR debe permanecer aproximadamente constante a lo largo del tiempo. En cirugía es común violarlo cuando un abordaje causa más complicaciones tempranas pero reduce recaídas tardías. Debe verificarse siempre mediante gráficos y pruebas sobre residuales de Schoenfeld; si se incumple, se recurre a modelos estratificados, coeficientes dependientes del tiempo, análisis por periodos (landmark) o diferencia en tiempo restringido de supervivencia.",
                            "En pacientes oncológicos añosos o con alta comorbilidad cardiovascular existen riesgos competitivos: eventos como muerte por infarto que impiden observar ulteriormente la recurrencia locorregional o la muerte por cáncer. Aplicar Kaplan-Meier clásico censurando las muertes competitivas viola la censura no informativa y sobrestima sistemáticamente la probabilidad real acumulada de recaída oncológica, pudiendo inducir tratamientos adyuvantes excesivos.",
                            "Ante riesgos competitivos conviene reportar dos enfoques complementarios según la pregunta clínica. El modelo de Cox causa-específico estima asociaciones etiológicas (mecanismo biológico de la intervención sobre la tasa instantánea en quienes siguen libres de ambos eventos). En cambio, el modelo de subdistribución de Fine-Gray calcula la función de incidencia acumulada y el subdistribution hazard ratio (SHR), resultando el método idóneo para predicción pronóstica y asesoramiento absoluto al paciente.",
                        ],
                    },
                    {
                        "titulo": "Regresión logística y lineal multivariada: confusores y sobreajuste",
                        "rotulos": [
                            "Elección del modelo según desenlace",
                            "Control de confusión con criterio",
                            "Regla de eventos por variable",
                            "Multicolinealidad y diagnósticos",
                        ],
                        "puntos": [
                            "La regresión multivariada aísla asociaciones independientes manteniendo constantes las demás covariables: lineal múltiple para desenlaces continuos normales (sangrado, función respiratoria), logística binaria para eventos dicotómicos (mortalidad a 30 días, fuga anastomótica, reportando odds ratio), y modelos de Poisson o binomial negativa cuando el desenlace es conteo de complicaciones o días de estancia.",
                            "Cuando la incidencia quirúrgica supera 10 %, el odds ratio diverge del riesgo relativo y exagera la magnitud aparente; conviene emplear regresión log-binomial o Poisson modificada con varianza robusta. Selecciona covariables con sustento clínico previo y DAG causales, evitando el tamizaje automático stepwise que infla coeficientes y falsos positivos.",
                            "El sobreajuste (overfitting) aparece al introducir demasiados predictores respecto a los eventos observados: el modelo memoriza ruido muestral y fracasa al aplicarse a nuevos pacientes. Como regla práctica clásica se exigen al menos 10 a 15 eventos por cada grado de libertad en regresión logística y Cox.",
                            "La multicolinealidad surge cuando dos variables explicativas miden información redundante —peso, talla e IMC simultáneamente, o estadio TNM junto a T, N y M— inestabilizando errores estándar e invirtiendo signos. Se detecta mediante el factor de inflación de varianza (VIF >5–10) y se complementa evaluando linealidad continua con splines.",
                        ],
                        "ejercicio": {
                            "pregunta": "En una serie de 280 pancreatoduodenectomías se presentan 24 fístulas pancreáticas grado B/C. El residente planea una regresión logística con 10 variables predictoras seleccionadas por p <0.20 en el bivariado. ¿Cuál es el problema y cómo lo corriges?",
                            "respuesta": "Sobreajuste severo: con 24 eventos solo se justifican cerca de 2 grados de libertad (regla de 10–15 eventos por variable), además de la inestabilidad del tamizaje bivariado automático. Debes restringir el modelo a 2 variables de máximo sustento teórico o aplicar regresión penalizada (LASSO/ridge) e idealmente ampliar la muestra multicéntrica.",
                        },
                    },
                    {
                        "titulo": "Puntaje de propensión: pareamiento (PSM) e IPTW",
                        "rotulos": [
                            "Fundamento del propensity score",
                            "PSM frente a IPTW",
                            "Diagnóstico de balance SMD",
                            "Confusión residual no medida",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-propensity-nma-bioestadistica",
                            "Flujo metodológico de puntajes de propensión mediante emparejamiento o ponderación inversa (IPTW), verificación de balance y arquitectura de síntesis cuantitativa.",
                        ),
                        "puntos": [
                            "El puntaje de propensión resume en un solo número entre 0 y 1 la probabilidad condicional de recibir el tratamiento estudiado —por ejemplo, cirugía robótica frente a laparoscópica— dadas las covariables basales observadas. Se calcula habitualmente mediante regresión logística usando únicamente características preoperatorias que influyan en la indicación y el desenlace; nunca deben incorporarse variables posoperatorias ni instrumentos que solo predigan la exposición sin relacionarse con el resultado.",
                            "Las dos estrategias más utilizadas son el emparejamiento (PSM) y la ponderación inversa por probabilidad de tratamiento (IPTW). El emparejamiento típico 1:1 vecino más cercano con calibre (habitualmente 0.2 desviaciones estándar del logit del puntaje) crea grupos muy intuitivos y comparables, aunque suele descartar pacientes sin pareja reduciendo muestra y generalizabilidad. IPTW retiene a toda la cohorte reponderándola como una pseudopoblación, pero requiere estabilizar o recortar pesos extremos.",
                            "El éxito de un análisis de propensión nunca se juzga por valores p tras emparejar —pues p depende del tamaño muestral reducido— sino mediante diferencias medias estandarizadas (SMD). Un balance adecuado exige SMD <0.10 en absolutamente todas las covariables basales relevantes, representado visualmente en un gráfico Love plot junto con la inspección del área de soporte común o superposición entre las distribuciones de ambos grupos.",
                            "La limitación fundamental que todo cirujano debe señalar en la discusión es que PSM e IPTW únicamente balancean variables medidas en la base de datos. Si el cirujano eligió vía abierta ante fibrosis tumoral severa, desnutrición oculta o anatomía hostil no capturada electrónicamente, persistirá confusión residual por indicación. Solo análisis de sensibilidad cuantitativos (valor E o límites de Rosenbaum) permiten estimar cuán fuerte tendría que ser un confusor oculto para anular el hallazgo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras realizar pareamiento por puntaje de propensión 1:1 entre cirugía abierta y robótica, el artículo reporta que la edad y ASA tienen p = 0.28, pero no muestra SMD y además excluyó al 60 % de los pacientes abiertos. ¿Es suficiente para concluir balance?",
                            "respuesta": "No. Evaluar balance con valor p es incorrecto porque encoger la muestra artificialmente oculta desequilibrios grandes; se debe exigir SMD <0.10 en todas las variables basales en un Love plot y advertir la pérdida de validez externa al descartar al 60 % del comparador.",
                        },
                    },
                    {
                        "titulo": "Metaanálisis quirúrgico: efectos fijos vs. aleatorios e I²",
                        "rotulos": [
                            "Combinación ponderada de estudios",
                            "Efectos fijos vs. aleatorios",
                            "Heterogeneidad clínica e I²",
                            "Lectura del forest plot",
                        ],
                        "puntos": [
                            "Un metaanálisis combina cuantitativamente las estimaciones de varios estudios comparables sobre una misma pregunta clínica asignando mayor peso a aquellos con menor varianza y mayor precisión (típicamente mayor número de eventos). Antes de agrupar cifras es indispensable verificar homogeneidad clínica y metodológica: no tiene sentido promediar un ensayo aleatorizado con una serie retrospectiva de baja calidad ni combinar distintas definiciones de fuga anastomótica.",
                            "El modelo de efectos fijos asume que todos los estudios estiman exactamente un único efecto verdadero subyacente y que toda variación observada obedece solo al azar muestral. Por el contrario, el modelo de efectos aleatorios reconoce que el efecto verdadero varía entre poblaciones, técnicas y hospitales —lo habitual en cirugía— incorporando la varianza entre estudios (tau²), lo que produce intervalos de confianza más amplios y conservadores cuando existe dispersión.",
                            "La heterogeneidad estadística se cuantifica mediante la prueba Q de Cochran (baja potencia con pocos estudios), tau² y especialmente el estadístico I², que expresa el porcentaje de variabilidad total atribuible a diferencias reales entre estudios y no al azar. Valores orientativos de 25 %, 50 % y 75 % sugieren heterogeneidad baja, moderada y alta. Ante heterogeneidad sustancial no basta elegir efectos aleatorios: hay que explorarla mediante subgrupos preespecificados o metarregresión.",
                            "El diagrama de bosque (forest plot) resume visualmente el peso de cada estudio, su estimación puntual con IC 95 %, el diamante global combinado y la línea de no efecto (1 para razones como OR, RR o HR; 0 para diferencias absolutas). Debe revisarse cuidadosamente la dirección de las etiquetas del eje horizontal, la consistencia de los efectos individuales y el intervalo de predicción, que estima dónde caería el efecto de un futuro estudio quirúrgico similar.",
                        ],
                    },
                    {
                        "titulo": "Sesgo de publicación, funnel plot y validez de la síntesis",
                        "rotulos": [
                            "Asimetría en el funnel plot",
                            "Pruebas de Egger y trim-and-fill",
                            "Limitación con pocos estudios",
                            "Revisión paraguas y metaanálisis en red",
                        ],
                        "puntos": [
                            "El sesgo de publicación ocurre cuando los estudios pequeños con resultados negativos o neutros quedan sin publicar mientras los positivos se difunden rápidamente en revistas de alto impacto, sobreestimando la eficacia combinada de procedimientos nuevos y distorsionando las guías clínicas.",
                            "El gráfico en embudo (funnel plot) enfrenta la precisión o inverso del error estándar (eje vertical) contra la magnitud del efecto (eje horizontal). Sin sesgo forma una pirámide invertida simétrica; vacíos en la esquina inferior de efecto nulo sugieren sesgo de publicación, heterogeneidad real o menor calidad en estudios pequeños.",
                            "Con al menos diez estudios comparables pueden aplicarse pruebas formales de asimetría como la regresión de Egger (o Harbord/Peters en OR). Con menos de diez estudios carecen de potencia confiable; métodos como trim-and-fill solo sirven como análisis de sensibilidad, nunca como verdad empírica.",
                            "En metaanálisis en red que comparan tres o más abordajes quirúrgicos (abierta, laparoscópica y robótica) mediante evidencia directa e indirecta, debe verificarse transitividad y consistencia entre ambas fuentes. Las clasificaciones probabilísticas como SUCRA jamás sustituyen la certeza global ni la magnitud absoluta del efecto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un metaanálisis sobre cierre de pared abdominal reúne 7 estudios observacionales con I² de 79 % y aplica prueba de Egger reportando p = 0.42 para concluir ausencia total de sesgo de publicación. ¿Qué dos objeciones metodológicas planteas?",
                            "respuesta": "Primero, la prueba de Egger carece de potencia confiable con menos de 10 estudios, por lo que p = 0.42 no descarta sesgo de publicación. Segundo, con I² de 79 % entre estudios observacionales existe heterogeneidad alta que obliga a explorar fuentes (tipo de malla, técnica, seguimiento) antes de confiar en un estimador único combinado.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía de selección de métodos estadísticos en cirugía",
                    "columnas": ["Pregunta / Desenlace", "Modelo principal", "Verificación crítica", "Trampa frecuente"],
                    "filas": [
                        ["Supervivencia sin riesgos competitivos", "Kaplan-Meier, log-rank, Cox", "Censura no informativa y residuales Schoenfeld", "Cruzar curvas invalidando log-rank/HR único"],
                        ["Recurrencia con muerte no tumoral alta", "Incidencia acumulada y Fine-Gray", "Distinguir SHR (predicción) de Cox (etiología)", "Usar KM clásico sobrestimando recaída"],
                        ["Complicación binaria a 30 días", "Logística multivariada (o Poisson robusta)", ">=10–15 eventos/variable; VIF y linealidad", "Sobreajuste y leer OR como RR si >10 %"],
                        ["Cohorte comparativa no aleatoria", "PSM o IPTW con variables preop.", "SMD <0.10 (Love plot) y superposición", "Creer que elimina confusión no medida"],
                        ["Síntesis de múltiples estudios", "Metaanálisis de efectos aleatorios", "I², intervalo de predicción y >=10 para embudo", "Mezclar ECA con cohortes heterogéneas"],
                    ],
                },
                "banderas_rojas": [
                    "Reportar un hazard ratio global de Cox cuando las curvas de supervivencia se cruzan sin verificar proporcionalidad mediante residuales de Schoenfeld.",
                    "Usar Kaplan-Meier clásico para estimar recurrencia oncológica ignorando alta mortalidad competitiva no tumoral.",
                    "Construir un modelo logístico con más de una variable por cada 10 eventos basándose en tamizaje automático stepwise.",
                    "Validar el balance de un puntaje de propensión con valores p en lugar de diferencias medias estandarizadas (SMD <0.10).",
                    "Afirmar ausencia de sesgo de publicación usando funnel plot o prueba de Egger en un metaanálisis con menos de diez estudios.",
                ],
                "perlas": [
                    "El hazard ratio es una razón instantánea de tasas, no un riesgo relativo ni una proporción directa de pacientes curados.",
                    "Ante riesgos competitivos: Cox causa-específico responde preguntas etiológicas y Fine-Gray responde predicción absoluta e incidencia acumulada.",
                    "Cuando un evento quirúrgico supera 10 % de incidencia, el odds ratio exagera la magnitud aparente frente al riesgo relativo.",
                    "Las diferencias medias estandarizadas (SMD <0.10) evalúan el balance real en PSM e IPTW independientemente del tamaño muestral.",
                    "Ni PSM ni IPTW corrigen confusores no medidos como fragilidad clínica o dificultad anatómica ausentes en la base de datos.",
                    "Un metaanálisis con I² elevado exige explicar la heterogeneidad mediante subgrupos o metarregresión, no solo activar efectos aleatorios.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema de R4 traducimos la bioestadística avanzada al lenguaje cotidiano del cirujano investigador: supervivencia y riesgos competitivos, regresión multivariada sin sobreajuste, puntajes de propensión y lectura rigurosa de metaanálisis.",
                "puentes": [
                    "Arranquemos con los fundamentos del análisis de supervivencia: censura no informativa, tablas de riesgo en Kaplan-Meier y límites de la prueba log-rank.",
                    "Subamos al modelo de Cox, cómo auditar proporcionalidad de riesgos y cuándo pasar a Fine-Gray ante muertes competitivas.",
                    "Revisemos la regresión logística y lineal multivariada cuidando el sobreajuste, la regla de eventos por variable y la multicolinealidad.",
                    "Entremos a los puntajes de propensión comparando PSM e IPTW, el umbral SMD menor a 0.10 y la amenaza siempre latente de confusión residual.",
                    "Pasemos ahora al metaanálisis quirúrgico: diferencias entre efectos fijos y aleatorios, qué significa realmente I² y cómo leer un forest plot.",
                    "Cerraremos con sesgo de publicación, límites del funnel plot y pruebas de Egger, y requisitos de los metaanálisis en red.",
                ],
                "cierre": "Cada vez que encuentres un modelo estadístico en un congreso o tesis, haz tres preguntas rápidas: ¿se cumplieron los supuestos?, ¿cuántos eventos respaldan al modelo? y ¿qué confusores quedaron fuera de la base?",
            },
            "tarjetas": [
                card("¿Qué exige el supuesto de censura no informativa en una curva de Kaplan-Meier quirúrgica?", "Que los pacientes perdidos o censurados tengan exactamente el mismo riesgo futuro del evento que aquellos que permanecen bajo seguimiento activo."),
                card("¿Por qué pierde validez la prueba log-rank cuando dos curvas de supervivencia se cruzan durante el seguimiento?", "Porque pondera las diferencias asumiendo tasas proporcionales; efectos opuestos tempranos y tardíos se cancelan mutuamente, requiriendo métricas como tiempo medio restringido de supervivencia."),
                card("¿Qué prueba gráfica o estadística verifica el supuesto de riesgos proporcionales en un modelo de Cox?", "El análisis de los residuales de Schoenfeld (gráfico frente al tiempo y prueba estadística global y por covariable)."),
                card("En presencia de alta mortalidad cardiovascular competitiva, ¿en qué difieren Cox causa-específico y Fine-Gray?", "Cox causa-específico evalúa el mecanismo etiológico instantáneo en sujetos libres de ambos eventos; Fine-Gray modela la incidencia acumulada real (SHR) útil para pronóstico absoluto."),
                card("¿Por qué no debe interpretarse un odds ratio como riesgo relativo en complicaciones quirúrgicas frecuentes (>10 %)?", "Porque cuando el evento es común el odds ratio diverge sustancialmente del riesgo relativo y sobreestima la magnitud aparente de la asociación."),
                card("¿Qué regla práctica previene el sobreajuste (overfitting) al ajustar una regresión logística o de Cox?", "Mantener al menos 10 a 15 eventos reales por cada grado de libertad o variable predictora incluida en el modelo final."),
                card("¿Qué estadístico detecta multicolinealidad entre predictores y qué umbral suele alertar inestabilidad?", "El factor de inflación de varianza (VIF); valores superiores a 5 o 10 indican redundancia importante que infla errores estándar y distorsiona coeficientes."),
                card("¿Qué diferencia práctica existe entre pareamiento por puntaje de propensión (PSM) y ponderación inversa (IPTW)?", "PSM forma pares comparables descartando sujetos sin pareja (menor muestra y validez externa), mientras IPTW retiene toda la cohorte reponderada pero exige controlar pesos extremos."),
                card("¿Por qué se prefiere SMD <0.10 sobre el valor p para verificar balance tras PSM o IPTW?", "Porque el valor p depende del tamaño muestral y puede parecer no significativo únicamente por haber reducido la cohorte; SMD mide el desequilibrio independientemente de n."),
                card("¿Cuándo debe elegirse un modelo de efectos aleatorios frente a efectos fijos en un metaanálisis quirúrgico?", "Cuando existe heterogeneidad clínica o estadística plausible entre poblaciones, cirujanos o técnicas; los efectos aleatorios incorporan varianza entre estudios (tau²) con intervalos más conservadores."),
                card("¿Qué porcentaje representa el estadístico I² en un metaanálisis?", "El porcentaje de la variabilidad total observada entre estimaciones que se debe a heterogeneidad real entre estudios y no al azar muestral."),
                card("¿Cuántos estudios comparables se requieren como mínimo para aplicar con fiabilidad pruebas de asimetría como Egger en un funnel plot?", "Al menos diez estudios; con menos estudios tanto la inspección visual del gráfico en embudo como las pruebas estadísticas carecen de potencia adecuada."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En un estudio de seguimiento posesofagectomía, los pacientes con peor estado funcional dejan de acudir porque ingresan a hospicio externo sin notificarse su muerte y son censurados en su última consulta. ¿Qué ocurre con la curva de Kaplan-Meier?",
                    [
                        ("Se vuelve más precisa porque elimina casos extremos", False, "Eliminar implícitamente eventos graves distorsiona la estimación en dirección optimista."),
                        ("No sufre cambios porque toda pérdida al azar es equivalente", False, "La pérdida no ocurrió al azar; estuvo ligada al riesgo de muerte."),
                        ("Sobreestima falsamente la supervivencia por violar el supuesto de censura no informativa", True, "Exacto: censurar pacientes con mayor riesgo futuro de morir produce curvas artificialmente favorables."),
                        ("Subestima la supervivencia global al aumentar el denominador", False, "Los censurados salen del riesgo y al faltar sus muertes la supervivencia parece más alta."),
                    ],
                ),
                preg(
                    2,
                    "Una cohorte de cáncer de colon en octogenarios busca predecir la probabilidad acumulada real de recurrencia local a 5 años considerando que muchos pacientes fallecen por cardiopatía isquémica antes de recaer. ¿Qué modelo resulta más apropiado?",
                    [
                        ("Regresión lineal múltiple con transformación logarítmica", False, "No maneja datos censurados ni eventos de riesgo competitivo."),
                        ("Modelo de riesgos competitivos de subdistribución de Fine-Gray (incidencia acumulada)", True, "Correcto: Fine-Gray estima la incidencia acumulada real incorporando el riesgo competitivo sin sobrestimar la recurrencia."),
                        ("Kaplan-Meier estándar censurando muertes cardiovasculares como pérdidas benignas", False, "Esa técnica sobrestima sistemáticamente la probabilidad real de recurrencia tumoral."),
                        ("Prueba exacta de Fisher a los 5 años ignorando el seguimiento", False, "Descarta el tiempo al evento y la estructura de censura."),
                    ],
                ),
                preg(
                    3,
                    "Un ensayo muestra mortalidad ligeramente mayor en los primeros 30 días con cirugía extensa pero mejor supervivencia entre los años 2 y 5, por lo que las curvas se cruzan al mes 9. ¿Qué acción estadística es correcta?",
                    [
                        ("Reportar únicamente log-rank porque siempre mantiene máxima potencia", False, "Log-rank pierde potencia severamente cuando las curvas se cruzan."),
                        ("Ocultar los primeros 30 días en la figura para preservar proporcionalidad", False, "Omitir la mortalidad operatoria precoz constituye ocultamiento grave."),
                        ("Usar un HR único de Cox sin verificar residuales de Schoenfeld", False, "Viola el supuesto de riesgos proporcionales y resume dos efectos opuestos en una sola cifra engañosa."),
                        ("Documentar la violación de proporcionalidad y complementar con análisis por periodos (landmark) o tiempo medio restringido de supervivencia", True, "Exacto: estos métodos describen honestamente el daño temprano y el beneficio tardío sin asumir HR constante."),
                    ],
                ),
                preg(
                    4,
                    "En una cohorte de 200 pacientes con hernia ventral ocurre infección de sitio quirúrgico en 32 %. El análisis multivariado reporta un odds ratio de 3.8 para tabaco. ¿Cómo debes interpretarlo?",
                    [
                        ("Que el tabaco multiplica por 3.8 veces el riesgo relativo exacto de infección", False, "Cuando la incidencia es alta (32 %), el odds ratio diverge ampliamente del riesgo relativo y lo exagera."),
                        ("Como una razón de momios ajustada que sobreestima la magnitud aparente del riesgo relativo; conviene estimar RR con Poisson robusta", True, "Correcto: con eventos >10 % el OR no aproxima al RR y conviene usar modelos directos de riesgo relativo."),
                        ("Que el tabaco reduce el riesgo absoluto en 38 %", False, "Un OR >1 indica asociación hacia mayor riesgo, no protección."),
                        ("Como un valor inválido porque la regresión logística solo sirve en eventos <1 %", False, "La regresión logística sigue siendo válida para odds; el error radica en traducirlo como RR."),
                    ],
                ),
                preg(
                    5,
                    "Un investigador incluye simultáneamente en un modelo de Cox peso en kg, talla en cm, índice de masa corporal y superficie corporal para predecir complicación posbariátrica, obteniendo errores estándar gigantes. ¿Qué fenómeno explica esto?",
                    [
                        ("Multicolinealidad severa evaluable mediante factor de inflación de varianza (VIF)", True, "Exacto: variables matemáticamente dependientes comparten la misma varianza e inestabilizan las estimaciones."),
                        ("Sesgo de publicación por estudios pequeños", False, "Pertenece a metaanálisis, no a un único modelo individual."),
                        ("Heterogeneidad entre estudios (I² alto)", False, "Aplica a síntesis de múltiples estudios independientes."),
                        ("Riesgo competitivo no ajustado por Fine-Gray", False, "Refiere a eventos excluyentes durante el seguimiento temporal."),
                    ],
                ),
                preg(
                    6,
                    "En un estudio observacional que compara drenaje percutáneo frente a cirugía en abscesos hepáticos se aplica IPTW. ¿Qué criterio confirma balance basal adecuado y qué limitación persiste?",
                    [
                        ("Valores p >0.05 en todas las tablas y eliminación total de confusión oculta", False, "p no mide balance y los métodos de propensión jamás eliminan variables no medidas."),
                        ("Diferencias medias estandarizadas <0.10 en covariables relevantes; persiste posible confusión residual por variables no medidas", True, "Correcto: SMD <0.10 confirma balance observado, pero factores omitidos como fragilidad siguen siendo riesgo."),
                        ("Mantener pesos extremos sin recortar para maximizar la varianza", False, "Pesos extremos inestabilizan la estimación y deben estabilizarse o evaluarse."),
                        ("Incluir complicaciones posoperatorias dentro del cálculo del puntaje", False, "Solo covariables basales preintervención deben entrar al modelo de propensión."),
                    ],
                ),
                preg(
                    7,
                    "Un metaanálisis de 14 ECA sobre cierre fascial reporta riesgo relativo de 0.65 (IC 95 % 0.48–0.88) con I² = 68 %. ¿Cuál es la lectura correcta?",
                    [
                        ("Los 14 ensayos son completamente homogéneos y no requieren exploración adicional", False, "Un I² de 68 % indica heterogeneidad moderada-alta entre estudios."),
                        ("El 68 % del efecto clínico se debe a error tipo I", False, "I² no mide error tipo I sino proporción de variabilidad entre estudios no explicada por azar."),
                        ("Existe heterogeneidad considerable entre estudios; debe mantenerse efectos aleatorios y explorar causas mediante subgrupos o metarregresión", True, "Exacto: conviene reportar también el intervalo de predicción e identificar qué características explican la dispersión."),
                        ("Hay que repetir el metaanálisis usando efectos fijos para estrechar artificialmente el intervalo", False, "Ignorar heterogeneidad con efectos fijos produce falsa precisión."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la utilidad del gráfico en embudo (funnel plot) en un metaanálisis con 15 ensayos quirúrgicos?",
                    [
                        ("Sustituir la evaluación de riesgo de sesgo individual de cada ensayo", False, "No reemplaza herramientas como RoB 2; evalúa patrones de efecto pequeño."),
                        ("Calcular automáticamente el número necesario a tratar absoluto", False, "El NNT se calcula a partir del riesgo basal y la reducción absoluta del riesgo."),
                        ("Verificar el supuesto de riesgos proporcionales de Cox", False, "Eso corresponde a residuales de Schoenfeld en supervivencia."),
                        ("Explorar visualmente asimetría sugestiva de sesgo de publicación o efectos de estudios pequeños", True, "Correcto: una brecha en la esquina inferior de resultados neutros alerta sobre posible literatura no publicada."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Auditoría estadística de un manuscrito de oncología quirúrgica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Revisas un manuscrito retrospectivo de 320 pacientes ancianos con cáncer gástrico que compara vía robótica frente a laparoscópica. El texto reporta recurrencia a 5 años con Kaplan-Meier clásico sin mencionar las 48 muertes cardiovasculares ocurridas sin recaída. ¿Cuál es tu observación prioritaria?",
                        "opciones": [
                            {"t": "Señalar que las muertes no oncológicas son riesgos competitivos y solicitar función de incidencia acumulada con modelo de Fine-Gray (y Cox causa-específico si procede etiología)", "ok": True, "ir": "n2", "fb": "Diagnóstico estadístico preciso: evitas que los autores sobrestimen el riesgo real de recaída tumoral."},
                            {"t": "Pedir que eliminen a los 48 fallecidos cardiovasculares de la base de datos", "ok": False, "ir": "n1", "fb": "Excluir desenlaces competitivos produce sesgo grave de selección y falsifica la cohorte."},
                            {"t": "Aceptar Kaplan-Meier clásico porque las muertes cardíacas no guardan relación con cirugía", "ok": False, "ir": "n1", "fb": "Impiden observar la recurrencia futura; por definición son un riesgo competitivo."},
                        ],
                    },
                    "n2": {
                        "texto": "En la segunda tabla ajustan por 9 variables clínicas pese a contar solo con 31 recurrencias y además emparejan por propensión reportando balance mediante 'p >0.10 en todas las variables'. ¿Qué dos correcciones exiges?",
                        "opciones": [
                            {"t": "Agregar 5 variables adicionales y bajar el umbral de p a 0.01", "ok": False, "ir": "n2", "fb": "Agrava catastróficamente el sobreajuste y perpetúa el uso erróneo de p para balance."},
                            {"t": "Reducir covariables por riesgo de sobreajuste (regla ~10–15 eventos/variable) y exigir SMD <0.10 con Love plot y advertencia de confusión residual no medida", "ok": True, "ir": "n3", "fb": "Correcto: proteges la estabilidad del modelo y exiges la métrica estándar de balance en propensión."},
                            {"t": "Conservar las 9 variables usando stepwise automático para que el software decida", "ok": False, "ir": "n2", "fb": "Stepwise sobreajusta el modelo e infla falsos positivos sobre 31 eventos."},
                        ],
                    },
                    "n3": {
                        "texto": "Finalmente añaden un metaanálisis propio de 6 estudios observacionales con I² = 82 % y declaran 'sin sesgo de publicación (Egger p = 0.35)'. ¿Cuál es tu veredicto?",
                        "opciones": [
                            {"t": "Publicarlo tal cual porque Egger >0.05 garantiza ausencia absoluta de sesgo", "ok": False, "ir": "n3", "fb": "Error conceptual: Egger es poco confiable con menos de 10 estudios."},
                            {"t": "Reemplazar efectos aleatorios por fijos para ocultar el I² de 82 %", "ok": False, "ir": "n3", "fb": "Los efectos fijos no eliminan la heterogeneidad y fabrican falsa precisión."},
                            {"t": "Rechazar la afirmación sobre ausencia de sesgo por baja potencia (<10 estudios) y pedir exploración de la heterogeneidad alta antes de confiar en un estimador único", "ok": True, "ir": "fin", "fb": "Revisión editorial ejemplar: detectas las trampas clásicas de síntesis cuantitativa quirúrgica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado. Demostraste dominio R4 en riesgos competitivos, prevención de sobreajuste, diagnóstico real de puntajes de propensión y lectura crítica de metaanálisis.",
                    },
                },
            },
            "guias": [
                {"nombre": "Fine & Gray — Proportional Hazards Model for the Subdistribution of a Competing Risk (JASA)", "anio": 1999, "url": "https://doi.org/10.1080/01621459.1999.10474144"},
                {"nombre": "Austin — Introduction to Propensity Score Methods (Multivariate Behav Res)", "anio": 2011, "url": "https://doi.org/10.1080/00273171.2011.568786"},
                {"nombre": "Cochrane Handbook for Systematic Reviews of Interventions (v6.5)", "anio": 2024, "url": "https://training.cochrane.org/handbook"},
                {"nombre": "STROBE Statement — Reporting of Observational Studies (The Lancet)", "anio": 2007, "url": "https://doi.org/10.1016/S0140-6736(07)61602-X"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b6-culminacion-defensa-tesis",
            "numero": 3,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Culminación y defensa de tesis de especialidad",
            "subtitulo": "Cierre riguroso de base de datos, manejo de datos faltantes y reproducibilidad, redacción de Resultados y Discusión metodológica, conclusiones exactas y sustentación oral ante comité tutorial",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Cierre de base de datos, datos faltantes e imputación, diagrama de flujo, diccionario y reproducibilidad, Resultados limpios, Discusión de cinco pasos y defensa ante sinodales",
            "preguntaInicial": "A tres semanas de tu examen de grado, detectas que 18 % de los valores de albúmina preoperatoria faltan en expedientes de pacientes urgentes, que tu sección de Resultados duplica todas las cifras de las tablas y que tus conclusiones recomiendan cambiar la guía nacional desde una serie unicéntrica de 90 casos: ¿qué decisiones urgentes salvan el rigor de tu tesis y tu defensa oral?",
            "resumen": {
                "intro": "La tesis de especialidad sintetiza cuatro años de criterio clínico y madurez científica del residente de cirugía. El error más habitual en la recta final no radica en el tema elegido, sino en cerrar una base desordenada sin trazabilidad, repetir tablas mecánicamente en Resultados, escribir una Discusión defensiva que oculta sesgos y defender conclusiones desproporcionadas ante el comité tutorial. Esta lección ordena el cierre analítico, la escritura académica y la sustentación oral con estándar de publicación.",
                "secciones": [
                    {
                        "titulo": "Cierre riguroso de base de datos, auditoría y diccionario de variables",
                        "rotulos": [
                            "Validación y rangos imposibles",
                            "Diccionario operativo de variables",
                            "Versionado y archivo maestro",
                            "Diagrama de flujo de exclusiones",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b6-svg-defensa-tesis",
                            "Hoja de ruta para culminar y defender la tesis de especialidad: base auditada reproducible, resultados limpios, discusión metodológica y sustentación oral.",
                        ),
                        "puntos": [
                            "Antes de correr la estadística definitiva se debe ejecutar una auditoría formal de calidad sobre toda la base: detectar registros duplicados, fechas invertidas (egreso previo a cirugía o recurrencia previa al procedimiento), unidades mezcladas y valores fisiológicamente imposibles como hemoglobina de 92 g/dL o IMC de 4.2 kg/m². Cada corrección exige cotejo directo con la fuente primaria electrónica o el expediente físico y nunca eliminación silenciosa.",
                            "Un diccionario de variables impecable define para cada columna su nombre corto sin espacios ni acentos, etiqueta descriptiva, tipo (continua, ordinal, nominal o fecha), unidades métricas exactas, codificación numérica de categorías, regla de valor faltante y fuente de extracción. Esta pieza evita que un mismo código signifique 'no' en una hoja y 'no evaluado' en otra, y resulta vital si un asesor o coautor audita el análisis meses después.",
                            "El archivo maestro crudo debe congelarse en modo solo lectura con respaldo fechado y nunca sobrescribirse manualmente con cálculos ni filtros. Toda limpieza, recodificación y tabla debe ejecutarse mediante código reproducible (scripts en R, Python, Stata o sintaxis guardada de SPSS) que transforme los datos originales en resultados finales sin pasos manuales ocultos. Además, los identificadores personales se disocian mediante folios anónimos protegidos conforme al dictamen del comité de ética.",
                            "Documentar exactamente cuántos pacientes fueron identificados, evaluados, excluidos —separando cada motivo específico: expediente incompleto, cirugía no programada, menor de edad, pérdida temprana— y finalmente analizados constituye la columna vertebral del diagrama de flujo. Esta contabilidad transparente protege la coherencia numérica entre resumen, texto, tablas y figuras, y permite a los sinodales juzgar de inmediato el potencial sesgo de selección desde la primera revisión.",
                        ],
                    },
                    {
                        "titulo": "Manejo de datos faltantes e imputación sin sesgos",
                        "rotulos": [
                            "Tres mecanismos de pérdida",
                            "Riesgo del análisis completo",
                            "Imputación múltiple vs. media",
                            "Transparencia y sensibilidad",
                        ],
                        "puntos": [
                            "Los datos faltantes rara vez ocurren por pura mala suerte. Se clasifican en completamente al azar (MCAR), al azar condicional a otras variables observadas (MAR, por ejemplo falta albúmina con más frecuencia en cirugías nocturnas de urgencia) y no al azar (MNAR, cuando la ausencia depende del propio valor no medido). Identificar el mecanismo probable analizando la tabla comparativa entre pacientes con y sin dato guía la estrategia correcta.",
                            "El análisis por casos completos (listwise deletion), opción predeterminada de casi todos los programas, reduce innecesariamente el tamaño muestral y produce estimaciones sesgadas cuando los datos no son MCAR. Por ejemplo, si faltan valores de laboratorio principalmente en casos menos graves o en urgencias extremas, excluirlos mutila precisamente el espectro clínico que el cirujano necesita describir y distorsiona la mortalidad ajustada.",
                            "Cuando el porcentaje faltante en covariables relevantes es moderado y resulta plausible el mecanismo MAR, la imputación múltiple por ecuaciones encadenadas (MICE) genera múltiples bases completas incorporando la incertidumbre propia de cada dato faltante antes de combinar resultados con las reglas de Rubin. Nunca debe usarse imputación por la media o mediana simple, pues reduce artificialmente la varianza y fabrica falsa precisión estadística.",
                            "Toda tesis rigurosa debe reportar en una tabla o párrafo inicial el porcentaje faltante por variable, justificar el método elegido y presentar como análisis de sensibilidad si las conclusiones principales cambian al comparar casos completos frente a imputación múltiple. Asimismo, si una variable supera 40 a 50 % de pérdida irrecuperable, habitualmente resulta más honesto omitirla del ajuste multivariable que construir predicciones inestables.",
                        ],
                        "ejercicio": {
                            "pregunta": "En tu base de colecistectomías falta el valor de proteína C reactiva en 22 % de los pacientes, predominantemente en casos electivos no complicados. ¿Conviene reemplazar todos los faltantes con el promedio global o qué estrategia defiendes?",
                            "respuesta": "Nunca uses el promedio global porque aplasta la varianza e introduce sesgo hacia casos complicados. El patrón sugiere pérdida al azar condicional a urgencia/complicación (MAR); documenta el porcentaje faltante, compara características basales y emplea imputación múltiple (MICE) más análisis de sensibilidad frente a casos completos.",
                        },
                    },
                    {
                        "titulo": "Redacción estructurada de Resultados sin duplicar tablas ni interpretar",
                        "rotulos": [
                            "Secuencia narrativa lógica",
                            "Texto complementario a tablas",
                            "Estimadores con IC 95 %",
                            "Separar hallazgo de opinión",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-tesis-defensa-redaccion",
                            "Estructura IMRyD, coherencia metodológica entre pregunta, tablas y conclusiones, y preparación estratégica para la defensa oral de tesis.",
                        ),
                        "puntos": [
                            "La sección de Resultados sigue una secuencia cronológica e inequívoca: primero el flujo de elegibilidad y exclusiones; segundo las características basales clínicas, quirúrgicas y patológicas de los grupos (tabla 1); tercero el desenlace primario; cuarto los desenlaces secundarios; y quinto los análisis de subgrupos o sensibilidad preespecificados. Toda tabla o figura citada en el texto debe aparecer numerada en orden estricto y entenderse por sí sola mediante títulos y notas al pie.",
                            "El vicio estilístico más común en tesis médicas es leer en voz alta la tabla dentro de un párrafo interminable de cifras redundantes. El texto debe destacar únicamente los hallazgos sobresalientes, tendencias, diferencias clínicamente relevantes o anomalías notables, remitiendo al lector a la tabla para el desglose exhaustivo. Repetir idénticamente veinte porcentajes agota al sinodal y oscurece la señal principal del estudio.",
                            "Cada comparación analítica relevante debe acompañarse de magnitud absoluta o relativa (diferencia de medias, diferencia de proporciones, riesgo relativo, odds ratio o hazard ratio), intervalo de confianza del 95 % y valor p exacto —por ejemplo p = 0.032 o p <0.001, jamás 'p = 0.000' ni 'p = NS'— junto con el denominador real de cada porcentaje. Esto permite evaluar precisión clínica y facilita futuros metaanálisis.",
                            "En Resultados rige una regla estricta de neutralidad: prohibido citar literatura previa, proponer explicaciones fisiopatológicas o adelantar recomendaciones clínicas. Si el texto dice 'demostrando que la malla biológica es superior porque induce menos adherencias', está invadiendo la Discusión. Mantener los hechos puros separados de su interpretación fortalece la objetividad del informe y refleja disciplina científica madura.",
                        ],
                    },
                    {
                        "titulo": "Discusión metodológica de alto nivel: cinco movimientos clave",
                        "rotulos": [
                            "Apertura con hallazgo principal",
                            "Contraste y mecanismos plausibles",
                            "Fortalezas y limitaciones honestas",
                            "Validez externa e implicaciones",
                        ],
                        "puntos": [
                            "Una Discusión convincente suele estructurarse en cinco movimientos ordenados. El primer párrafo sintetiza sin repetir cifras crudas el hallazgo principal en respuesta directa a la pregunta de investigación, declarando si confirmó o refutó la hipótesis. No debe abrirse con párrafos históricos genéricos sobre la antigüedad de la enfermedad ni definiciones de libro de texto que ya pertenecen a la Introducción.",
                            "El segundo y tercer movimiento contrastan el hallazgo con estudios comparables recientes —explicando con rigor por qué coinciden o difieren según población, definición de complicación, técnica quirúrgica, volumen del centro o periodo— y ofrecen mecanismos fisiopatológicos o técnicos plausibles sin presentar especulaciones como certezas. Si una teoría alternativa explica los datos, mencionarla demuestra equilibrio intelectual frente a los sinodales.",
                            "El cuarto movimiento evalúa fortalezas genuinas y limitaciones metodológicas concretas. Escribir frases vacías como 'la limitación fue el tamaño muestral pequeño' resulta pobre; el cirujano R4 especifica el sesgo exacto (selección, información, clasificación errónea, confusión no medida por fragilidad o tiempo inmortal), su dirección probable (si acercó o alejó el efecto del valor nulo) y qué medidas ejecutó para mitigarlo.",
                            "El cierre aborda la validez externa —a qué hospitales y perfiles de pacientes resultan extrapolables los resultados y a cuáles no— y plantea implicaciones proporcionadas para la práctica local y líneas realistas de investigación futura, como un estudio prospectivo multicéntrico o la estandarización de un registro. Jamás termina pidiendo cambios universales en guías internacionales cuando el diseño fue unicéntrico u observacional.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tu tesis retrospectiva de 110 casos halló menor infección de herida con cierre subcuticular continuo frente a grapas, pero los cirujanos tendieron a usar grapas en abdomen contaminado. ¿Cómo redactas esa limitación en Discusión?",
                            "respuesta": "Declaras explícitamente riesgo de sesgo de confusión por indicación: la asignación dependió del cirujano y las grapas se usaron con mayor frecuencia en heridas contaminadas, lo que probablemente sesga el efecto en contra de las grapas y sobrestima la ventaja aparente del cierre continuo; además explicas qué ajustes realizaste y qué variables faltaron.",
                        },
                    },
                    {
                        "titulo": "Conclusiones alineadas a los objetivos y coherencia interna",
                        "rotulos": [
                            "Espejo exacto de objetivos",
                            "Cero causalidad sin respaldo",
                            "Verificación cruzada final",
                            "Tono prudente y verificable",
                        ],
                        "figura": fig_png(
                            "bioetica-nb3-piramide-mbe",
                            "Jerarquía de diseños clínicos para calibrar la fuerza de las conclusiones y evitar sobreextrapolaciones causales desde estudios observacionales o unicéntricos.",
                        ),
                        "puntos": [
                            "Las conclusiones deben funcionar como un espejo exacto de los objetivos general y específicos redactados en el protocolo: cada objetivo tiene una conclusión concisa, directa y respaldada estrictamente por los datos mostrados en Resultados. No se permiten hallazgos sorpresa no planteados como objetivos ni comentarios vagos de relleno como 'se requieren más estudios' sin precisar qué diseño o pregunta resolverían.",
                            "El lenguaje debe respetar rigurosamente la jerarquía de evidencia. Un estudio observacional retrospectivo o transversal describe asociaciones independientes, factores pronósticos o frecuencias locales; no permite afirmar que una intervención 'causa', 'garantiza' o 'demuestra eficacia curativa'. Sustituir verbos causales exagerados por fórmulas calibradas ('se asoció con', 'en nuestra población', 'sugiere menor incidencia ajustada') blinda la tesis frente a críticas inmediatas del jurado.",
                            "Antes de encuadernar o enviar el archivo final conviene ejecutar una auditoría de coherencia cruzada completa: comprobar que el tamaño muestral final coincide en resumen, diagrama de flujo, tabla 1 y texto; que la suma de porcentajes y subgrupos cuadra exactamente; que las referencias citadas existen y corresponden al enunciado exacto; y que el título refleja el diseño, población y periodo reales sin adjetivos promocionales.",
                            "Asimismo, la tesis debe verificar aspectos éticos y administrativos finales: número de registro institucional ante comité de investigación y ética, cumplimiento de consentimiento informado o dispensa debidamente justificada, ausencia de datos sensibles en capturas o figuras clínicas (rostros, fechas exactas raras, iniciales) y declaración transparente de conflictos de interés o financiamiento recibido.",
                        ],
                    },
                    {
                        "titulo": "Preparación estratégica de la sustentación oral ante comité tutorial",
                        "rotulos": [
                            "Diapositivas limpias y tiempo",
                            "Guion narrativo del cambio",
                            "Defensa de decisiones difíciles",
                            "Actitud serena ante objeciones",
                        ],
                        "puntos": [
                            "Una presentación de grado de 15 a 20 minutos suele funcionar de manera óptima con 14 a 18 diapositivas visuales: título, problema breve, objetivo, diseño y flujo, dos o tres gráficas claras de resultados, tabla resumida de ajuste multivariable, discusión sintetizada, limitaciones honestas y conclusiones exactas. Deben evitarse muros de texto diminuto, tablas gigantes ilegibles y exceso de diapositivas introductorias que devoran el tiempo de defensa metodológica.",
                            "Prepara un apéndice de diapositivas ocultas (backup slides) tras la conclusión con respuestas gráficas listas para las preguntas previsibles: cálculo de tamaño muestral, tabla completa de datos faltantes, verificación de supuestos estadísticos (Schoenfeld, VIF, Love plot), definiciones operacionales exactas y subgrupos secundarios. Mostrar una gráfica de respaldo en tres segundos proyecta dominio total de la base de datos y rigor investigador.",
                            "Anticipa las preguntas difíciles habituales de los sinodales quirúrgicos: por qué elegiste ese diseño y no otro, cómo definiste operacionalmente cada complicación, qué sesgo consideras más grave y en qué dirección altera tu estimador, por qué usaste cierta prueba estadística en vez de otra y qué cambiarías si iniciaras hoy el protocolo. Ensayar en voz alta cronometrando y recibiendo crítica real de tu tutor elimina muletillas e inseguridad.",
                            "Durante la ronda de preguntas escucha completo el señalamiento sin interrumpir ni adoptar postura defensiva. Si el sinodal tiene razón en una limitación o mejora futura, reconócelo con serenidad ('efectivamente, es una limitación que impacta la validez externa y la abordamos en...'); si cuestiona un dato preciso, responde primero directo al punto y luego aporta la evidencia que sostiene tu decisión. Nunca inventes cifras ni cites referencias que no dominas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante tu sustentación, un sinodal te dice: 'Su estudio retrospectivo tuvo pérdidas del 12 % y carece de aleatorización; entonces no sirve para nada'. ¿Cuál es la respuesta profesional más sólida?",
                            "respuesta": "Agradecer la observación con calma, delimitar que un observacional no busca reemplazar un ECA sino aportar estimación local de referencia y generación de hipótesis, señalar cómo documentaste el flujo, cuantificaste las pérdidas y ajustaste confusores clave, y reconocer explícitamente la dirección probable de los sesgos residuales y el paso siguiente (cohorte prospectiva multicéntrica).",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Lista de control de calidad antes de imprimir o defender la tesis",
                    "columnas": ["Sección o fase", "Entregable indispensable", "Error frecuente a evitar", "Verificación final"],
                    "filas": [
                        ["Base de datos", "Archivo maestro bloqueado + diccionario + script", "Editar Excel a mano sin respaldo", "Reejecutar script desde cero con idéntico resultado"],
                        ["Datos faltantes", "Porcentaje por variable y análisis de sensibilidad", "Imputar con media simple o borrar silencioso", "Justificar MCAR/MAR y comparar casos completos"],
                        ["Resultados", "Flujo, tabla basal y estimadores con IC 95 %", "Leer la tabla completa o interpretar hallazgos", "Cotejar n y porcentajes cruzados; p exacto"],
                        ["Discusión", "5 pasos: hallazgo, contraste, mecanismos, sesgos, alcance", "Frase vacía de 'muestra pequeña' sin dirección", "Explicar dirección del sesgo y validez externa"],
                        ["Conclusiones", "Respuesta exacta espejo de cada objetivo", "Afirmar causalidad desde serie observacional", "Calibrar verbos a la jerarquía de evidencia"],
                        ["Defensa oral", "14–18 diapositivas + backup slides técnicas", "Saturar texto o responder a la defensiva", "Cronometrar 15–20 min y ensayar preguntas"],
                    ],
                },
                "banderas_rojas": [
                    "Sobrescribir la base de datos original con limpiezas manuales sin conservar archivo maestro ni código estadístico reproducible.",
                    "Reportar valores de 'p = 0.000' o 'NS', duplicar en texto todos los renglones de cada tabla o emitir opiniones dentro de Resultados.",
                    "Imputar datos faltantes usando la media aritmética simple o excluir silenciosamente expedientes incompletos sin diagrama de flujo.",
                    "Escribir conclusiones con verbos causales o recomendaciones nacionales desde un estudio unicéntrico retrospectivo.",
                    "Ponerse a la defensiva o inventar cifras frente a una objeción metodológica válida del comité tutorial durante la sustentación.",
                ],
                "perlas": [
                    "Un diccionario de variables y un script reproducible permiten auditar y reconstruir cada tabla de la tesis años después sin errores humanos.",
                    "Nunca sustituyas datos faltantes por la media simple: destruye la varianza; ante MAR usa imputación múltiple (MICE) y análisis de sensibilidad.",
                    "Resultados narra hallazgos clave con IC 95 % y valores p exactos sin interpretar; la fisiopatología y literatura viven en Discusión.",
                    "Las mejores limitaciones especifican el sesgo exacto y su dirección probable (hacia el nulo o alejándolo del nulo).",
                    "Cada conclusión debe responder punto por punto a un objetivo específico con lenguaje calibrado a la jerarquía del diseño.",
                    "Llevar diapositivas ocultas de respaldo (backup slides) con supuestos estadísticos y flujos proyecta dominio absoluto ante los sinodales.",
                ],
            },
            "guion": {
                "entrada": "La culminación y defensa de la tesis marcan el cierre formal de tu especialidad. En este tema transformamos el trabajo acumulado en un documento reproducible, coherente y convincente, listo para resistir las preguntas más incisivas del jurado.",
                "puentes": [
                    "Empecemos blindando el cierre de la base de datos: auditoría de rangos imposibles, diccionario de variables, archivo maestro bloqueado y código reproducible.",
                    "Abordemos ahora qué hacer con los datos faltantes distinguiendo MCAR, MAR y MNAR para elegir entre casos completos e imputación múltiple.",
                    "Pasemos a redactar Resultados limpios y ágiles, con intervalos de confianza y valores p exactos, sin repetir tablas ni colar interpretaciones.",
                    "Revisemos la arquitectura de cinco movimientos de una Discusión metodológica de alto nivel con limitaciones honestas y dirección del sesgo.",
                    "Alineemos cada conclusión exactamente con su objetivo respetando el alcance causal del diseño y ejecutando auditoría cruzada de cifras.",
                    "Concluimos preparando la sustentación oral: estructura visual, diapositivas ocultas de respaldo y temple sereno ante objeciones difíciles.",
                ],
                "cierre": "Una tesis sobresaliente no es la que carece de limitaciones —toda investigación real las tiene—, sino la que audita con transparencia sus datos, reconoce sus sesgos y defiende cada conclusión con serenidad y evidencia.",
            },
            "tarjetas": [
                card("¿Qué tres elementos garantizan la reproducibilidad completa al cerrar la base de datos de una tesis quirúrgica?", "Un archivo maestro crudo en modo solo lectura, un diccionario operativo de variables y un script de análisis documentado que reproduzca cada tabla sin ediciones manuales."),
                card("¿Qué diferencia los mecanismos de datos faltantes MCAR, MAR y MNAR?", "MCAR es pérdida totalmente independiente; MAR depende de otras variables observadas (por ejemplo urgencia o edad); MNAR depende del propio valor ausente no observado."),
                card("¿Por qué está contraindicado imputar variables faltantes con la media o mediana aritmética simple?", "Porque colapsa artificialmente la varianza real de la distribución, subestima errores estándar y genera falsa significancia estadística."),
                card("¿Qué información mínima debe mostrar el diagrama de flujo de selección en una tesis de especialidad?", "Pacientes identificados inicialmente, evaluados, excluidos desglosando cada motivo exacto y el total final analizado en cada grupo."),
                card("¿Cuál es la forma correcta de reportar valores p extremos o no significativos en Resultados?", "Reportar el valor p exacto (p. ej. p = 0.032 o p = 0.41) o p <0.001 cuando sea diminuto; evitar 'p = 0.000' y siglas vacías como 'p = NS'."),
                card("¿Qué dos errores editoriales deben eliminarse por completo al redactar la sección de Resultados?", "Duplicar en prosa todas las cifras ya expuestas en tablas e introducir interpretaciones, referencias previas o recomendaciones clínicas."),
                card("¿Cuáles son los cinco movimientos clásicos de una Discusión metodológica rigurosa?", "Hallazgo principal, comparación con literatura previa, mecanismos plausibles, fortalezas y limitaciones con dirección del sesgo, y validez externa con implicaciones realistas."),
                card("¿Qué convierte una limitación redactada en Discusión en un análisis de nivel R4?", "Nombrar el sesgo específico (selección, confusión por indicación, tiempo inmortal), indicar en qué dirección probable distorsiona el estimador y detallar qué mitigaciones se aplicaron."),
                card("¿Qué relación obligatoria debe existir entre los objetivos de la tesis y sus conclusiones?", "Correspondencia espejo exacta: cada conclusión responde a un objetivo planteado sin extrapolar causalidad más allá del diseño real."),
                card("¿Qué verificación de coherencia cruzada debe completarse antes de enviar el manuscrito final a los sinodales?", "Confirmar que n total, exclusiones, porcentajes, desenlaces y referencias coinciden idénticamente entre resumen, diagrama de flujo, tablas, texto y conclusiones."),
                card("¿Qué contenido conviene incluir en las diapositivas de respaldo (backup slides) para la defensa oral?", "Cálculo muestral, mapa de datos faltantes, pruebas de supuestos estadísticos (Schoenfeld, VIF, Love plot), definiciones operacionales y análisis secundarios."),
                card("¿Cómo debe responder el sustentante cuando un sinodal señala una limitación metodológica real?", "Escuchar sin interrumpir, reconocerla con serenidad, explicar su alcance sobre la validez externa, describir las medidas de mitigación aplicadas y proponer el siguiente paso metodológico."),
            ],
            "preguntas": [
                preg(
                    1,
                    "A dos semanas de entregar tu tesis descubres que eliminaste 14 expedientes manualmente dentro del archivo Excel original sin guardar copia ni anotar los motivos. ¿Qué principio fundamental se vulneró?",
                    [
                        ("Exceso de potencia estadística por depuración estricta", False, "Eliminar sin rastro no aumenta potencia; induce sesgo desconocido."),
                        ("Reproducibilidad, trazabilidad de archivo maestro y transparencia en el diagrama de flujo de exclusiones", True, "Exacto: jamás se altera el archivo crudo ni se excluye sin motivo documentado y script reproducible."),
                        ("Incumplimiento del supuesto de proporcionalidad de riesgos", False, "Ese supuesto pertenece exclusivamente a la regresión de Cox."),
                        ("Sesgo de publicación por ausencia de registro en PROSPERO", False, "PROSPERO se utiliza para protocolos de revisiones sistemáticas."),
                    ],
                ),
                preg(
                    2,
                    "En tu cohorte de apendicitis complicada falta albúmina preoperatoria en 19 % de los pacientes, sobre todo en operados de noche por urgencia. ¿Cuál es la mejor conducta analítica?",
                    [
                        ("Rellenar los huecos con la albúmina promedio de toda la cohorte", False, "La imputación por media simple reduce artificialmente la varianza y distorsiona asociaciones."),
                        ("Asumir pérdida irrelevante sin reportar el porcentaje faltante", False, "Ocultar 19 % de datos ausentes compromete la transparencia científica."),
                        ("Documentar el patrón (probable MAR), aplicar imputación múltiple (MICE) y comparar con casos completos en análisis de sensibilidad", True, "Correcto: preserva potencia y refleja honestamente la incertidumbre de los valores ausentes."),
                        ("Asignar arbitrariamente albúmina normal a todos los casos sin dato", False, "Introduce sesgo direccional sistemático grave."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes enunciados pertenece correctamente a la sección de Resultados?",
                    [
                        ("La fuga anastomótica fue de 6.4 % (9/140) en el grupo A y 11.2 % (15/134) en el grupo B (RR 0.57, IC 95 % 0.26–1.26; p = 0.16).", True, "Exacto: cifra clara con denominador, medida de asociación, intervalo de confianza y p exacto sin interpretar ni opinar."),
                        ("El grupo A fue claramente superior porque el engrapado lineal preserva mejor la irrigación según estudios previos.", False, "Contiene interpretación, fisiopatología y referencia externa, propios de Discusión."),
                        ("Como muestra la tabla 2, edad fue 54, sexo 62 %, IMC 27, ASA I 15 %, ASA II 48 %, ASA III 37 %, tabaco 29 % y diabetes 21 %...", False, "Es lectura mecánica y redundante de la tabla en vez de síntesis focalizada."),
                        ("Se demostró que la técnica A debe adoptarse como estándar obligatorio (p = NS).", False, "Combina recomendación desproporcionada con la sigla inadecuada p = NS."),
                    ],
                ),
                preg(
                    4,
                    "¿Cómo debe abrir idealmente el primer párrafo de la sección de Discusión en una tesis quirúrgica?",
                    [
                        ("Con la etimología griega de la enfermedad y epidemiología mundial desde el siglo XIX", False, "Eso pertenece (muy resumido) a la Introducción y desperdicia el foco de la Discusión."),
                        ("Copiando textualmente la tabla de características basales", False, "Duplica Resultados sin aportar análisis metodológico."),
                        ("Sintetizando el hallazgo principal en respuesta directa a la pregunta y objetivo del estudio", True, "Correcto: orienta de inmediato al lector o sinodal antes de contrastar literatura y discutir sesgos."),
                        ("Pidiendo disculpas extensas por no haber realizado un ensayo clínico aleatorizado", False, "Las limitaciones se analizan de forma técnica y equilibrada más adelante, no en postura apologética."),
                    ],
                ),
                preg(
                    5,
                    "Tu tesis retrospectiva halló que los pacientes con cierre laparoscópico tuvieron menor estancia hospitalaria, pero también eran más jóvenes y sin choque séptico. ¿Qué redacción de limitación muestra mayor rigor?",
                    [
                        ("La única limitación fue contar con pocos pacientes durante el periodo", False, "Es vaga e ignora el sesgo principal real del estudio."),
                        ("No existen limitaciones relevantes porque el valor p fue menor a 0.05", False, "Un valor p pequeño no protege en absoluto contra confusión ni sesgo de selección."),
                        ("Se sugiere que la técnica abierta falló porque la enfermería atiende peor esos casos", False, "Especulación infundada y poco profesional sin respaldo en datos."),
                        ("Existe confusión por indicación y selección favorable hacia laparoscopía que probablemente sobrestima la reducción aparente de estancia, pese al ajuste multivariable", True, "Exacto: nombra el sesgo, especifica su dirección probable y reconoce el límite del ajuste."),
                    ],
                ),
                preg(
                    6,
                    "Tu objetivo específico fue 'determinar factores asociados a reintervención en hernia incisional' mediante una cohorte unicéntrica retrospectiva de 140 casos. ¿Qué conclusión es metodológicamente válida?",
                    [
                        ("La obesidad y la infección previa causan inevitablemente reintervención y debe prohibirse la cirugía abierta mundialmente", False, "Sobrepasa absurdamente el diseño observacional y unicéntrico."),
                        ("En nuestra cohorte, IMC >=35 kg/m² y antecedente de infección se asociaron de forma independiente con mayor probabilidad ajustada de reintervención", True, "Correcto: responde exactamente al objetivo con lenguaje asociativo calibrado a la evidencia."),
                        ("La prótesis sintética reduce en 80 % la mortalidad global en cirugía oncológica", False, "Conclusión totalmente ajena al objetivo y población estudiada."),
                        ("Se recomienda actualizar la guía internacional sin requerir confirmación prospectiva", False, "Extrapola desproporcionadamente desde una serie retrospectiva local."),
                    ],
                ),
                preg(
                    7,
                    "En una defensa oral de 15 minutos, ¿qué estrategia visual y práctica maximiza la claridad y el dominio frente al comité tutorial?",
                    [
                        ("Usar 45 diapositivas llenas de párrafos extensos y leerlos literalmente", False, "Agota el tiempo y oculta los resultados metodológicos esenciales."),
                        ("Omitir limitaciones para que los sinodales no encuentren defectos", False, "Los sinodales detectan las omisiones y penalizan la falta de autocrítica."),
                        ("Presentar 14–18 diapositivas visuales enfocadas en flujo, resultados y limitaciones, respaldadas por backup slides técnicas ocultas", True, "Exacto: favorece claridad narrativa y respuesta rápida basada en datos ante preguntas incisivas."),
                        ("Dedicar 10 minutos a la anatomía básica y 2 minutos a resultados y conclusiones", False, "Desequilibrio grave que debilita la evaluación científica."),
                    ],
                ),
                preg(
                    8,
                    "Durante la revisión final de tu manuscrito detectas que el resumen reporta 186 pacientes, el diagrama de flujo indica 184 y la tabla 1 suma 185. ¿Qué acción es obligatoria antes de entregar?",
                    [
                        ("Entregar así porque una diferencia de dos pacientes es irrelevante", False, "Cualquier discrepancia interna destruye la confianza en toda la base de datos."),
                        ("Ajustar manualmente el número en el resumen sin revisar el análisis", False, "Maquilla la cifra sin corregir el error raíz en el conteo."),
                        ("Promediar los tres valores para escribir 185 en todas partes", False, "Inaceptable: falsifica el tamaño real de la muestra."),
                        ("Auditar el script y los criterios de exclusión hasta reconciliar el conteo exacto y replicar tablas, texto y resumen desde el archivo maestro", True, "Correcto: la coherencia numérica exacta es requisito básico de credibilidad científica."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Rescate metodológico a tres semanas del examen de grado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Tu tutor revisa el borrador de tu tesis sobre complicaciones poscolectomía y señala que falta albúmina en 18 % de los casos urgentes y que dos tablas no coinciden con la n del resumen. ¿Qué haces primero?",
                        "opciones": [
                            {"t": "Congelar el archivo maestro, ejecutar auditoría por script para reconciliar el diagrama de flujo y aplicar imputación múltiple (MICE) documentando sensibilidad", "ok": True, "ir": "n2", "fb": "Primer paso impecable: restauras integridad numérica y manejas los faltantes sin destruir varianza."},
                            {"t": "Rellenar la albúmina faltante con el promedio general y corregir el resumen a mano", "ok": False, "ir": "n1", "fb": "Sesga la varianza y mantiene incongruencia de raíz en las tablas."},
                            {"t": "Borrar toda la columna de albúmina sin mencionarlo en Métodos", "ok": False, "ir": "n1", "fb": "Oculta pérdidas relevantes y reduce transparencia metodológica."},
                        ],
                    },
                    "n2": {
                        "texto": "Corregida la base, tu sección de Resultados ocupa seis páginas repitiendo cada porcentaje de las tablas e interpretando por qué falló la vía abierta. ¿Cómo la editas?",
                        "opciones": [
                            {"t": "Agregar aún más citas bibliográficas para reforzar las opiniones en Resultados", "ok": False, "ir": "n2", "fb": "Empeora la confusión estructural entre Resultados y Discusión."},
                            {"t": "Sintetizar únicamente hallazgos clave con IC 95 % y valores p exactos sin duplicar tablas, trasladando toda interpretación y literatura a Discusión", "ok": True, "ir": "n3", "fb": "Excelente edición: separas evidencia pura de interpretación y das agilidad profesional al manuscrito."},
                            {"t": "Sustituir las tablas por párrafos corridos aún más largos", "ok": False, "ir": "n2", "fb": "Dificulta enormemente la auditoría rápida por parte de los sinodales."},
                        ],
                    },
                    "n3": {
                        "texto": "Llega el día de la defensa oral. Un sinodal te pregunta por el mayor sesgo de tu cohorte retrospectiva y te pide justificar por qué no concluiste causalidad. ¿Cómo respondes?",
                        "opciones": [
                            {"t": "Decir con enojo que la tesis sí demostró causalidad porque p fue 0.01", "ok": False, "ir": "n3", "fb": "Error conceptual y actitud defensiva que comprometen la aprobación."},
                            {"t": "Admitir que todo el estudio estuvo mal hecho y carece de valor", "ok": False, "ir": "n3", "fb": "Tampoco procede descalificar innecesariamente un trabajo honesto y útil."},
                            {"t": "Identificar con serenidad el sesgo de confusión por indicación y su dirección probable, mostrar el backup slide del ajuste y explicar que las conclusiones respetan el alcance asociativo", "ok": True, "ir": "fin", "fb": "Defensa de grado sobresaliente: proyectas madurez crítica, dominio analítico y ética científica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Sustentación aprobada con mención metodológica. Dominaste el cierre reproducible de la base, el manejo de faltantes, la escritura IMRyD y la defensa serena ante el comité tutorial.",
                    },
                },
            },
            "guias": [
                {"nombre": "STROCSS 2024 Guideline — Cohort, Cross-Sectional & Case-Control Studies in Surgery (IJS)", "anio": 2024, "url": "https://doi.org/10.1097/JS9.0000000000001268"},
                {"nombre": "STROBE Statement — Reporting of Observational Studies (The Lancet)", "anio": 2007, "url": "https://doi.org/10.1016/S0140-6736(07)61602-X"},
                {"nombre": "ICMJE — Recommendations for the Conduct, Reporting, Editing, and Publication", "anio": 2025, "url": "https://www.icmje.org/recommendations/"},
                {"nombre": "EQUATOR Network — Enhancing the Quality and Transparency of Health Research", "anio": 2025, "url": "https://www.equator-network.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b6-redaccion-publicacion-consort-strocss",
            "numero": 4,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Redacción y publicación científica",
            "subtitulo": "Guías EQUATOR aplicadas a cirugía (CONSORT 2025 y extensión NPT, STROBE, STROCSS, SCARE y PRISMA 2020), selección de revista indexada, carta de presentación, respuesta a revisión por pares e integridad científica ICMJE",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "EQUATOR, CONSORT 2025 y NPT, STROBE, STROCSS, SCARE, PRISMA 2020, revistas indexadas vs. depredadoras, carta editorial, peer review, criterios ICMJE, plagio y retracciones",
            "preguntaInicial": "Tras enviar tu cohorte quirúrgica a una revista indexada, los editores exigen completar STROCSS y confirmar autoría ICMJE; paralelamente recibes un correo prometiendo publicar tu artículo en 7 días por 1,800 dólares: ¿qué guía corresponde a cada diseño, cómo detectas una revista depredadora y qué exige una respuesta impecable a revisores?",
            "resumen": {
                "intro": "Publicar investigación quirúrgica de calidad no es un adorno curricular: convierte la experiencia clínica en conocimiento verificable para otros cirujanos y pacientes. Sin embargo, el valor de un manuscrito puede perderse por reporte incompleto, envío a revistas depredadoras, respuestas hostiles ante la revisión por pares o descuidos éticos de autoría e integridad. Esta lección domina el ecosistema editorial contemporáneo desde la red EQUATOR hasta los criterios ICMJE.",
                "secciones": [
                    {
                        "titulo": "Guías EQUATOR para ensayos y revisiones: CONSORT 2025, NPT y PRISMA 2020",
                        "rotulos": [
                            "Qué resuelve la red EQUATOR",
                            "CONSORT 2025 para ECA",
                            "Extensión NPT quirúrgica",
                            "PRISMA 2020 en síntesis",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b6-svg-publicacion-cientifica",
                            "Flujo completo de publicación científica en cirugía: selección de guías EQUATOR, evaluación de revistas indexadas, revisión por pares e integridad editorial ICMJE.",
                        ),
                        "puntos": [
                            "La red EQUATOR reúne guías internacionales de reporte transparente específicas para cada diseño de investigación. Es crucial comprender su alcance exacto: una lista de verificación no mide ni garantiza por sí misma la calidad metodológica de un estudio, pero impide omisiones esenciales para que editores, revisores y lectores puedan juzgar su validez interna, riesgo de sesgo y aplicabilidad clínica real.",
                            "Para ensayos clínicos aleatorizados, la declaración CONSORT —actualizada en 2025 con nuevos elementos sobre ciencia abierta, participación de pacientes, daño y transparencia analítica— estandariza título, resumen estructurado, generación y ocultamiento de la secuencia aleatoria, cegamiento, diagrama de flujo de participantes, análisis por intención de tratar y reporte completo de eventos adversos. Su lista de verificación y diagrama deben adjuntarse siempre al envío inicial.",
                            "Dado que la cirugía posee variables ausentes en fármacos, todo ECA operatorio debe complementarse con la extensión CONSORT para tratamientos no farmacológicos (CONSORT-NPT, actualizada en 2017). Esta extensión exige describir con detalle la estandarización técnica de la intervención, el criterio de calificación y volumen previo de los cirujanos, la adherencia real intraoperatoria, el manejo de la curva de aprendizaje y las cointervenciones perioperatorias.",
                            "Cuando el manuscrito es una revisión sistemática o metaanálisis, la guía obligatoria es PRISMA 2020 (27 ítems y diagrama de flujo actualizado). Exige estrategia reproducible exacta de búsqueda en cada base consultada, fecha de última consulta, criterios de elegibilidad, cribado independiente por duplicado, evaluación formal del riesgo de sesgo por estudio (por ejemplo RoB 2 o ROBINS-I), certeza global y registro previo del protocolo en PROSPERO.",
                        ],
                    },
                    {
                        "titulo": "Guías quirúrgicas observacionales y de caso: STROBE, STROCSS y SCARE",
                        "rotulos": [
                            "STROBE en observacionales",
                            "STROCSS para cohortes quirúrgicas",
                            "SCARE en reportes de caso",
                            "Diferencias prácticas al elegir",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-consort-prisma-implementacion",
                            "Mapa operativo de guías EQUATOR (CONSORT, STROBE, PRISMA y reportes clínicos) integrado al ciclo editorial desde el borrador hasta la aceptación.",
                        ),
                        "puntos": [
                            "STROBE establece el estándar general de reporte para estudios observacionales epidemiológicos en tres diseños: cohortes, casos y controles, y transversales. Detalla cómo presentar el contexto, selección de participantes, variables, fuentes de sesgo potencial, tamaño muestral, tratamiento de datos faltantes, análisis de sensibilidad y limitaciones. Muchas revistas médicas y quirúrgicas exigen subir su lista paginada indicando exactamente dónde se cumple cada ítem.",
                            "STROCSS (actualizada en 2024 y con adición para inteligencia artificial en 2025) adapta y profundiza STROBE específicamente para cohortes, estudios transversales y casos y controles en cirugía. Exige pormenorizar experiencia y entrenamiento del equipo quirúrgico, detalles técnicos del abordaje y dispositivo, anestesia, clasificación de complicaciones como Clavien-Dindo, adherencia a seguimiento, registro público del estudio observacional y cumplimiento explícito de la lista de verificación.",
                            "Para reportes de casos quirúrgicos únicos o series muy pequeñas, la guía de referencia en cirugía es SCARE (actualizada en 2023 y 2025 con directrices sobre IA), que adapta los principios CARE al entorno operatorio. Demanda anonimización estricta, consentimiento informado escrito del paciente para publicar texto e imágenes, línea de tiempo clínica, descripción técnica precisa de la operación, complicaciones a corto plazo, seguimiento y perspectiva del paciente.",
                            "Elegir correctamente la lista evita devoluciones administrativas inmediatas: no uses CONSORT para un registro prospectivo ni STROBE aislado cuando la revista quirúrgica pide STROCSS. Más importante aún, conviene descargar la guía desde el diseño del borrador —no la noche previa al envío— porque revela tempranamente vacíos críticos como registro ausente, falta de criterios de exclusión o carencia de consentimiento para fotografías intraoperatorias.",
                        ],
                    },
                    {
                        "titulo": "Elección de revista indexada y detección de revistas depredadoras",
                        "rotulos": [
                            "Alcance, audiencia e indexación",
                            "Factor de impacto y cuartiles",
                            "Acceso abierto y tarifas APC",
                            "Señales de revista depredadora",
                        ],
                        "puntos": [
                            "Antes de adaptar el formato conviene seleccionar tres revistas objetivo verificando que el alcance temático (aims and scope) y el tipo de artículo coincidan con tu estudio; un gran porcentaje de rechazos inmediatos de escritorio (desk rejection) ocurre por enviar una cohorte técnica local a una revista orientada exclusivamente a ensayos multicéntricos. Verifica siempre indexación directa en PubMed/MEDLINE, Scopus o Web of Science en los catálogos oficiales, nunca solo en el sitio web de la revista.",
                            "El factor de impacto (JIF) y los cuartiles (Q1 a Q4) miden citas promedio recientes de una revista, no la calidad individual de cada artículo ni la idoneidad para tu audiencia. Un manuscrito clínico sólido puede impactar mejor a cirujanos generales en una revista Q2 respetada de la especialidad que sufrir múltiples rondas de rechazo en una revista Q1 ultraespecífica. Evalúa también tiempo promedio a primera decisión, tasa de aceptación y rigor de sus artículos recientes.",
                            "Las revistas serias de acceso abierto (open access) cobran con frecuencia un cargo por procesamiento de artículo (APC) tras la aceptación para financiar revisión, maquetación y preservación digital gratuita al lector. Sin embargo, existen modelos híbridos sin APC bajo suscripción y programas de exención o descuento para instituciones de países de ingresos bajos y medios; confirma siempre la tarifa oficial antes de someter y desconfía si se exige pago anticipado para revisar.",
                            "Las revistas depredadoras lucran cobrando APC sin ofrecer revisión por pares real ni preservación bibliográfica. Sus banderas rojas clásicas incluyen correos masivos halagadores invitándote a publicar cualquier tema, promesas de aceptación o publicación en pocos días, comités editoriales falsos o imposibles de verificar, títulos casi idénticos a revistas prestigiosas, errores ortográficos en su portal, ausencia en DOAJ o MEDLINE y uso de métricas inventadas como 'Global Impact Factor'.",
                        ],
                        "ejercicio": {
                            "pregunta": "Recibes un correo que elogia tu resumen de congreso y promete publicar tu tesis en 10 días con revisión acelerada por 1,400 USD en la 'International Journal of Advanced Surgical Science & Health', no listada en PubMed ni DOAJ. ¿Cómo verificas y decides?",
                            "respuesta": "Se trata del perfil clásico de revista depredadora: captación agresiva por correo, promesa irreal de aceptación exprés, nombre genérico imitando títulos reales e indexación ausente en MEDLINE/DOAJ. No envíes el manuscrito ni pagues; verifica candidatos reales en PubMed, Journal Citation Reports o el portal oficial JANE.",
                        },
                    },
                    {
                        "titulo": "Carta de presentación editorial y preparación limpia del envío",
                        "rotulos": [
                            "Propósito de la cover letter",
                            "Estructura breve en cuatro párrafos",
                            "Alineación con instrucciones",
                            "Errores frecuentes al someter",
                        ],
                        "puntos": [
                            "La carta de presentación explica al editor en menos de una página por qué el manuscrito merece revisión externa. Nunca copies el resumen ni uses frases vacías; dirígela por nombre correcto al editor con tono sobrio y preciso.",
                            "Usa cuatro párrafos breves: título, diseño y afinidad con la revista; aporte inédito en dos frases; declaraciones éticas (originalidad, no envío simultáneo, ética, registro y conflictos); y datos del autor de correspondencia.",
                            "Revisa estrictamente las instrucciones para autores: límites de palabras, referencias, formato del resumen, resolución de figuras (300 dpi o vectoriales) y separación de portada si la revisión es doble ciego.",
                            "Se prohíbe el envío simultáneo a varias revistas y el 'salami slicing' (fragmentar un mismo estudio en artículos redundantes para inflar currículo), pues constituyen faltas éticas graves.",
                        ],
                    },
                    {
                        "titulo": "Revisión por pares y respuesta punto por punto a revisores",
                        "rotulos": [
                            "Tipos de peer review y decisiones",
                            "Estrategia ante revisiones mayores",
                            "Formato de respuesta punto a punto",
                            "Cuándo y cómo discrepar",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-tesis-defensa-redaccion",
                            "Transición ordenada del manuscrito IMRyD a la respuesta editorial punto por punto, cambios rastreados y defensa argumentada ante revisión por pares.",
                        ),
                        "puntos": [
                            "Tras superar el filtro editorial, el manuscrito pasa a revisión por pares (ciego simple, doble ciego o abierto). Las decisiones habituales son aceptación directa (rarísima), revisiones menores, revisiones mayores, transferencia a revista hermana o rechazo. Recibir 'revisiones mayores' no es una derrota sino una invitación real a publicar: indica que el tema interesa y que el editor dará una segunda oportunidad si atiendes cada objeción con rigor.",
                            "Antes de contestar conviene dejar reposar la carta de decisión 24 horas para leerla sin frustración emocional. El objetivo del revisor suele mejorar la claridad y validez de tu propio estudio. Clasifica cada comentario en cuatro categorías: ajuste editorial rápido, aclaración conceptual, nuevo análisis estadístico o solicitud inviable. Comparte el plan entre todos los coautores y respeta puntualmente la fecha límite o pide prórroga cortés antes del vencimiento.",
                            "La carta de respuesta (rebuttal letter) debe ser un documento autónomo, impecable y cordial: agradece al editor y revisores, reproduce textualmente y numerado cada comentario seguido de tu respuesta directa, indica exactamente qué cambio se hizo (citando sección, página y línea en la versión con control de cambios) y pega el fragmento nuevo redactado. Facilita tanto la verificación rápida del revisor que rara vez necesita releer todo el artículo.",
                            "No estás obligado a aceptar ciegamente un comentario técnicamente erróneo o un experimento fuera del alcance real del estudio. Para discrepar con éxito mantén cortesía impecable, reconoce el punto válido subyacente, explica con evidencia bibliográfica o metodológica clara por qué la modificación sería inadecuada o imposible y ofrece una alternativa constructiva —como aclarar explícitamente esa limitación en Discusión— evitando siempre sarcasmo, superioridad o respuestas evasivas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un revisor pide erróneamente cambiar tu análisis de Kaplan-Meier a una prueba t de Student para comparar supervivencia con datos censurados. ¿Cómo respondes en tu carta punto a punto?",
                            "respuesta": "Agradeces la revisión con cortesía, explicas objetivamente que los datos contienen censura por la derecha y tiempos desiguales de seguimiento (por lo que una prueba t introduciría sesgo grave al omitir censura), respaldas el uso de Kaplan-Meier/log-rank/Cox con una referencia estándar y añades si ayuda la mediana con IC 95 % y tabla de pacientes en riesgo.",
                        },
                    },
                    {
                        "titulo": "Integridad científica, criterios de autoría ICMJE y retracciones",
                        "rotulos": [
                            "Cuatro criterios ICMJE",
                            "Plagio, fabricación y falsificación",
                            "Manipulación de imágenes e IA",
                            "Erratas, correcciones y retracción",
                        ],
                        "puntos": [
                            "El Comité Internacional de Editores de Revistas Médicas (ICMJE) exige cumplir simultáneamente cuatro criterios para figurar como autor: primero, contribución sustancial a la concepción, diseño, adquisición, análisis o interpretación de datos; segundo, redacción o revisión crítica intelectual importante; tercero, aprobación final de la versión a publicar; y cuarto, acuerdo de asumir responsabilidad íntegra por la exactitud del trabajo. Aportar pacientes o ser jefe del servicio no otorga autoría honoraria ('gift authorship') ni justifica omitir a quien analizó ('ghost authorship').",
                            "Las tres faltas capitales de mala conducta científica son fabricación (inventar datos o pacientes), falsificación (manipular registros, resultados o excluir valores incómodos para alterar conclusiones) y plagio (apropiarse de ideas, texto, tablas o imágenes ajenas sin cita y permiso, incluyendo autoplagio sustancial). La copia literal detectada por software de similitud no solo genera rechazo inmediato, sino posibles sanciones institucionales y bloqueo editorial futuro.",
                            "La integridad visual exige prohibir cualquier edición engañosa de fotografías clínicas, endoscópicas, radiológicas o imágenes de histopatología/Western blot (clonado, borrado selectivo de bandas, ajuste no uniforme de brillo/contraste que oculte artefactos). Respecto a herramientas de inteligencia artificial generativa, las directrices ICMJE prohíben listarlas como autoras, obligan a declarar transparentemente su uso en el manuscrito y responsabilizan completamente al autor humano de exactitud, referencias y ausencia de plagio.",
                            "Finalmente, un error honesto que no altera conclusiones origina una errata formal. En cambio, fallas graves, datos fabricados, plagio o violaciones éticas obligan a la retracción pública del artículo, que permanece marcado para alertar a lectores y guías.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras aceptar un manuscrito, uno de los autores descubre que un residente recortó selectivamente una fotografía de patología para ocultar un margen positivo. ¿Qué medida ética corresponde?",
                            "respuesta": "Notificar de inmediato al editor e institución: la manipulación engañosa de imágenes constituye falsificación científica grave que exige investigación formal y corrección o retracción pública según alcance, nunca encubrir el hallazgo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz rápida de guías EQUATOR e integridad editorial quirúrgica",
                    "columnas": ["Tipo de manuscrito", "Guía obligatoria", "Requisito distintivo clave", "Registro o anexo"],
                    "filas": [
                        ["ECA quirúrgico", "CONSORT 2025 + NPT", "Estandarización técnica, curva y adherencia", "ClinicalTrials.gov + flujo"],
                        ["Estudio observacional general", "STROBE", "Sesgos, datos faltantes y confusores", "Lista paginada EQUATOR"],
                        ["Cohorte/casos-controles cirugía", "STROCSS 2024/2025", "Experiencia del equipo, Clavien-Dindo y técnica", "Registro público + checklist"],
                        ["Reporte de caso quirúrgico", "SCARE 2023/2025", "Consentimiento escrito, línea temporal e imágenes", "Anonimización estricta"],
                        ["Revisión sistemática/metaanálisis", "PRISMA 2020", "Búsqueda reproducible, RoB y certeza", "Protocolo PROSPERO"],
                    ],
                },
                "banderas_rojas": [
                    "Enviar un manuscrito a una revista que promete aceptación en días tras un correo masivo sin indexación verificable en MEDLINE, Scopus o DOAJ.",
                    "Incluir autores honorarios por jerarquía administrativa o excluir colaboradores sustanciales violando los cuatro criterios ICMJE.",
                    "Someter el mismo manuscrito simultáneamente a dos revistas o fragmentarlo artificialmente en múltiples artículos ('salami slicing').",
                    "Usar inteligencia artificial generativa como autora o sin revisar las referencias inventadas ni declarar su uso en el envío.",
                    "Responder a revisión por pares con tono hostil, omitir comentarios o no indicar página y línea exacta de cada modificación.",
                ],
                "perlas": [
                    "Las guías EQUATOR no sustituyen un buen diseño, pero aseguran reporte transparente y evitan devoluciones administrativas inmediatas.",
                    "Todo ECA quirúrgico debe usar CONSORT 2025 junto con la extensión NPT para detallar estandarización técnica y curva de aprendizaje.",
                    "STROCSS 2024 y SCARE 2023/2025 son el estándar específico de cohortes y reportes de caso quirúrgicos, incluyendo requisitos sobre IA.",
                    "Verifica siempre indexación en PubMed/MEDLINE o DOAJ directamente en sus catálogos oficiales, nunca únicamente en la web de la revista.",
                    "En una respuesta punto a punto, cita cada observación literal, contesta con cortesía y señala sección, página y línea con cambios rastreados.",
                    "La autoría ICMJE exige cumplir simultáneamente los cuatro criterios; ser jefe de servicio o prestar pacientes no confiere autoría automática.",
                ],
            },
            "guion": {
                "entrada": "Publicar tu investigación quirúrgica exige combinar rigor metodológico con oficio editorial. En este tema recorremos las guías EQUATOR específicas de cirugía, la elección segura de revista, la respuesta estratégica a revisión por pares y las reglas irrenunciables de integridad científica.",
                "puentes": [
                    "Comencemos diferenciando CONSORT 2025 con su extensión quirúrgica NPT y PRISMA 2020 para ensayos y revisiones sistemáticas.",
                    "Revisemos ahora las tres guías más cotidianas en servicios de cirugía: STROBE, STROCSS para cohortes operatorias y SCARE para reportes de caso.",
                    "Aprendamos a seleccionar revistas indexadas acordes al alcance real de tu trabajo y a blindarnos frente a revistas depredadoras.",
                    "Veamos cómo redactar una carta de presentación editorial convincente y evitar errores graves como envío simultáneo o fragmentación.",
                    "Entremos al corazón del proceso editorial: interpretar decisiones de revisión por pares y construir una respuesta punto a punto impecable.",
                    "Cerraremos con integridad científica: los cuatro criterios ICMJE de autoría, prevención de plagio y manipulación visual, uso responsable de IA y retracciones.",
                ],
                "cierre": "El hábito de trabajar con guías EQUATOR desde el primer borrador, elegir revistas reales y responder con humildad técnica a tus pares transformará tus proyectos de residencia en publicaciones duraderas y éticas.",
            },
            "tarjetas": [
                card("¿Qué diferencia aporta la extensión CONSORT-NPT respecto a la declaración CONSORT estándar en un ECA quirúrgico?", "Añade ítems específicos de tratamientos no farmacológicos: estandarización técnica, calificación y experiencia de cirujanos, curva de aprendizaje y adherencia intraoperatoria."),
                card("¿En qué tipo de estudios quirúrgicos se exige la guía STROCSS en lugar de limitarse a STROBE?", "En cohortes, estudios transversales y casos y controles quirúrgicos, pues incorpora experiencia del operador, detalles técnicos, complicaciones Clavien-Dindo y registro público."),
                card("¿Qué requisito ético indispensable incluye la guía SCARE para publicar un reporte de caso quirúrgico con imágenes?", "Consentimiento informado escrito del paciente y anonimización estricta de texto, fotografías clínicas e imágenes diagnósticas."),
                card("¿Qué elementos obligatorios destaca PRISMA 2020 antes de combinar resultados en una revisión sistemática?", "Estrategia exacta reproducible por base de datos, cribado independiente por duplicado, evaluación de riesgo de sesgo, certeza global y protocolo idealmente registrado en PROSPERO."),
                card("¿Dónde debe verificarse la indexación real de una revista antes de someter un manuscrito?", "Directamente en los catálogos oficiales de PubMed/MEDLINE, Scopus, Web of Science o DOAJ, nunca confiando solo en logotipos del sitio web de la revista."),
                card("¿Qué cuatro señales clásicas delatan a una revista depredadora?", "Correos masivos de invitación halagadora, promesas de publicación en días, tarifas APC opacas o cobro previo a revisión, y ausencia en índices oficiales junto con métricas inventadas."),
                card("¿Qué es el envío simultáneo y por qué constituye una falta ética editorial grave?", "Someter el mismo manuscrito a dos o más revistas al mismo tiempo; desperdicia revisión por pares voluntaria y suele provocar rechazo conjunto y sanción editorial."),
                card("¿Qué se entiende por 'salami slicing' o publicación fragmentada?", "Dividir artificialmente un solo estudio o base de datos en múltiples artículos mínimos redundantes con el fin de inflar el número de publicaciones."),
                card("¿Cuál es la estructura más eficaz para una carta de respuesta punto a punto (rebuttal letter)?", "Agradecimiento cordial, transcripción numerada literal de cada comentario, respuesta directa con evidencia y ubicación exacta (página y línea) del cambio rastreado."),
                card("¿Cómo debe procederse cuando un revisor solicita un cambio estadístico metodológicamente incorrecto?", "Discrepar con respeto citando la justificación técnica y bibliografía apropiada, sin tono defensivo ni omitir la observación, y ofrecer una aclaración constructiva en el texto."),
                card("¿Cuáles son los cuatro criterios obligatorios del ICMJE para otorgar autoría científica?", "Contribución sustancial al diseño o análisis, redacción o revisión crítica intelectual, aprobación final de la versión publicada y responsabilidad íntegra por la exactitud del trabajo."),
                card("¿Cuál es la postura vigente del ICMJE sobre el uso de inteligencia artificial generativa en manuscritos médicos?", "La IA no puede ser autora; los autores humanos deben declarar transparentemente su uso, verificar toda exactitud y referencias, y asumir plena responsabilidad editorial."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Vas a enviar un ensayo clínico aleatorizado que compara hernioplastía laparoscópica TAPP frente a TEP. Además de CONSORT 2025, ¿qué extensión resulta idónea para documentar la experiencia y estandarización de los operadores?",
                    [
                        ("CONSORT-NPT (extensión para tratamientos no farmacológicos)", True, "Exacto: detalla el protocolo operatorio, calificación del cirujano, curva de aprendizaje y adherencia real."),
                        ("SCARE 2023", False, "SCARE es específica para reportes de casos quirúrgicos individuales."),
                        ("PRISMA 2020", False, "PRISMA 2020 corresponde exclusivamente a revisiones sistemáticas y metaanálisis."),
                        ("COREQ", False, "COREQ está diseñada para estudios de investigación cualitativa con entrevistas."),
                    ],
                ),
                preg(
                    2,
                    "Un colega escribe un reporte de caso inusual de vólvulo vesicular con fotografías intraoperatorias y planea enviarlo a una revista internacional de cirugía. ¿Qué guía de EQUATOR y documento ético son obligatorios?",
                    [
                        ("CONSORT 2025 y registro en ClinicalTrials.gov", False, "No aplica a un reporte de caso único ni constituye un ensayo clínico."),
                        ("PRISMA 2020 y protocolo en PROSPERO", False, "Son exclusivos de revisiones sistemáticas."),
                        ("SCARE (2023/2025) y consentimiento informado escrito del paciente con anonimización completa", True, "Correcto: SCARE estandariza el reporte quirúrgico de caso y exige permiso explícito para texto e imágenes."),
                        ("STROBE sin necesidad de consentimiento si no aparece el rostro", False, "El consentimiento escrito para publicar un caso clínico y sus imágenes sigue siendo requisito ético estándar."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál afirmación describe correctamente la utilidad real de las guías EQUATOR (CONSORT, STROBE, STROCSS, PRISMA)?",
                    [
                        ("Garantizan automáticamente que el estudio carece de sesgos y fue bien ejecutado", False, "Las guías regulan la transparencia del reporte, no sustituyen ni reparan un diseño deficiente."),
                        ("Aseguran transparencia completa en el reporte para que editores y lectores evalúen con justicia su rigor metodológico", True, "Correcto: permiten auditar lo que sí y no se realizó en el estudio."),
                        ("Sirven únicamente para calcular el factor de impacto de la revista", False, "El factor de impacto depende de citas, no de listas de reporte."),
                        ("Reemplazan la aprobación del comité de ética hospitalario", False, "La revisión ética institucional es independiente y obligatoria antes de investigar."),
                    ],
                ),
                preg(
                    4,
                    "Al buscar revista para tu cohorte de pancreatitis aguda, encuentras un portal con título casi idéntico a una revista líder, factor de impacto propio inventado ('Universal Impact 6.4'), sin registro en MEDLINE ni DOAJ y promesa de publicar en 5 días pagando 1,500 dólares. ¿Qué decisión tomas?",
                    [
                        ("Enviar el manuscrito porque 5 días acelera tu titulación", False, "Perderías propiedad editorial, dinero y credibilidad curricular en una revista depredadora."),
                        ("Pagar solo la mitad antes de recibir los comentarios de revisión", False, "Las revistas depredadoras no ejecutan revisión por pares rigurosa aunque rebajen el precio."),
                        ("Colocarla como segunda opción si te rechazan en PubMed", False, "No debe utilizarse bajo ningún motivo; el manuscrito no quedará indexado con garantías."),
                        ("Descartarla por múltiples señales de revista depredadora y elegir una revista indexada verificada en MEDLINE, Scopus o DOAJ", True, "Exacto: proteger tu trabajo y el rigor científico exige verificar catálogos oficiales."),
                    ],
                ),
                preg(
                    5,
                    "¿Qué práctica está estrictamente prohibida durante el envío editorial de un artículo quirúrgico original?",
                    [
                        ("Enviar el mismo manuscrito simultáneamente a dos revistas diferentes para elegir la primera que acepte", True, "Correcto: el envío simultáneo es falta ética grave que provoca rechazo y posibles sanciones."),
                        ("Adjuntar la lista de verificación STROCSS paginada", False, "Es una buena práctica frecuentemente exigida."),
                        ("Incluir una carta de presentación dirigida al editor jefe destacando el aporte inédito", False, "Fortalece la evaluación editorial inicial."),
                        ("Declarar con transparencia el financiamiento institucional y conflictos de interés", False, "La transparencia ética es obligatoria en toda publicación."),
                    ],
                ),
                preg(
                    6,
                    "Tras 6 semanas de espera recibes decisión de 'revisiones mayores' con 18 comentarios detallados. ¿Cuál es la mejor respuesta profesional?",
                    [
                        ("Retirar de inmediato el artículo porque revisiones mayores equivalen a rechazo", False, "Al contrario: representan una invitación formal a mejorar y publicar si respondes adecuadamente."),
                        ("Contestar de forma agresiva defendiendo cada párrafo sin hacer cambios", False, "Casi garantiza el rechazo definitivo en segunda ronda."),
                        ("Agradecer, contestar punto por punto de forma cordial y basada en evidencia, e indicar página y línea exacta de cada modificación en versión con control de cambios", True, "Exacto: es la estrategia más eficaz para lograr la aceptación tras revisión por pares."),
                        ("Modificar el manuscrito en silencio enviando una versión limpia sin carta de respuesta", False, "Impide a editores y revisores verificar si atendiste sus observaciones."),
                    ],
                ),
                preg(
                    7,
                    "El jefe administrativo del departamento nunca diseñó el estudio, no analizó datos ni leyó el manuscrito, pero pide figurar como último autor solo por aportar acceso a los quirófanos. Según el ICMJE, ¿qué corresponde?",
                    [
                        ("Incluirlo como autor para cumplir con la jerarquía hospitalaria habitual", False, "Constituye autoría honoraria (gift authorship) y viola los criterios ICMJE."),
                        ("Incluirlo únicamente si cumple simultáneamente los cuatro criterios ICMJE; de lo contrario, reconocer su apoyo en la sección de agradecimientos", True, "Correcto: la contribución logística se agradece, no otorga autoría científica."),
                        ("Listarlo como primer autor de correspondencia sin aprobación final", False, "Aún más grave: falsifica la responsabilidad intelectual del estudio."),
                        ("Eliminar al residente que redactó y analizó para dejar espacio al jefe", False, "Añade autoría fantasma (ghost authorship), otra falta ética grave."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la diferencia fundamental entre una corrección editorial (errata) y una retracción científica?",
                    [
                        ("La retracción corrige comas y la errata se reserva para plagio", False, "Es exactamente al revés."),
                        ("Ambas significan que el artículo debe borrarse completamente de internet sin rastro", False, "Los artículos retractados suelen permanecer accesibles pero claramente marcados como retractados para registro histórico."),
                        ("Una revista indexada nunca emite retracciones una vez aceptado un manuscrito", False, "Al contrario: las revistas rigurosas investigan y retractan artículos cuando existen pruebas sólidas de invalidez."),
                        ("La errata enmienda un error menor que no altera las conclusiones; la retracción invalida un artículo por fallas graves, fabricación, plagio o violaciones éticas", True, "Exacto: la retracción protege la integridad de la literatura y evita seguir citando hallazgos no confiables."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Del manuscrito rechazado en escritorio a la aceptación ética",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Tu cohorte quirúrgica prospectiva sufre rechazo rápido en escritorio por omitir detalles técnicos y falta de lista de verificación. Al mismo tiempo llega un correo ofreciéndote publicación garantizada en 6 días por 1,600 dólares. ¿Qué decides?",
                        "opciones": [
                            {"t": "Descartar la revista depredadora, completar rigurosamente STROCSS 2024 con experiencia del equipo y Clavien-Dindo, y elegir otra revista indexada en MEDLINE", "ok": True, "ir": "n2", "fb": "Decisión editorial impecable: proteges la validez e indexación de tu trabajo y corriges la causa real del rechazo."},
                            {"t": "Pagar los 1,600 dólares para evitar reescribir el manuscrito", "ok": False, "ir": "n1", "fb": "Pierdes financiamiento y reputación académica en una publicación sin revisión real ni indexación."},
                            {"t": "Enviar exactamente el mismo PDF a tres revistas indexadas al mismo tiempo", "ok": False, "ir": "n1", "fb": "El envío simultáneo constituye una falta ética editorial grave."},
                        ],
                    },
                    "n2": {
                        "texto": "Antes de enviar, un compañero sugiere usar un modelo de IA para redactar la Discusión e inventar citas de respaldo, y además añadir como coautor a un médico externo que solo prestó espacio de oficina. ¿Qué límites impones?",
                        "opciones": [
                            {"t": "Aceptar ambas propuestas porque aceleran la entrega", "ok": False, "ir": "n2", "fb": "Introduce referencias fabricadas y autoría honoraria, dos violaciones graves a la integridad científica."},
                            {"t": "Poner al modelo de IA como último autor para cubrir responsabilidad legal", "ok": False, "ir": "n2", "fb": "El ICMJE prohíbe expresamente listar herramientas de IA como autoras."},
                            {"t": "Verificar personalmente cada cita original, declarar cualquier uso editorial de IA y reconocer en Agradecimientos —no como autor— a quien no cumple los cuatro criterios ICMJE", "ok": True, "ir": "n3", "fb": "Estándar ético perfecto conforme a las recomendaciones vigentes del ICMJE."},
                        ],
                    },
                    "n3": {
                        "texto": "La nueva revista emite decisión de 'revisiones mayores'. Un revisor solicita un ajuste estadístico excelente y otro pide por error una prueba t ignorando datos censurados. ¿Cómo procedes?",
                        "opciones": [
                            {"t": "Ignorar el segundo comentario y subir el texto sin carta de respuesta", "ok": False, "ir": "n3", "fb": "Omitir observaciones bloquea la reevaluación y puede provocar rechazo directo."},
                            {"t": "Atender el primer ajuste, discrepar con cortesía técnica ante el segundo explicando la censura y subir carta punto a punto citando página y línea exacta", "ok": True, "ir": "fin", "fb": "Oficio editorial R4 completo: muestras rigor metodológico, humildad profesional y trazabilidad total."},
                            {"t": "Contestar con tono sarcástico que el revisor no sabe bioestadística", "ok": False, "ir": "n3", "fb": "El tono hostil destruye la comunicación editorial incluso cuando tienes la razón técnica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manuscrito aceptado con integridad plena. Dominaste EQUATOR/CONSORT/STROCSS/SCARE/PRISMA, la detección de depredadoras, la revisión por pares y los criterios ICMJE.",
                    },
                },
            },
            "guias": [
                {"nombre": "CONSORT 2025 Statement — Updated Guideline for Reporting Randomised Trials (BMJ)", "anio": 2025, "url": "https://doi.org/10.1136/bmj-2024-081123"},
                {"nombre": "CONSORT-NPT 2017 — Trials of Nonpharmacologic Treatments (Ann Intern Med)", "anio": 2017, "url": "https://doi.org/10.7326/M17-0046"},
                {"nombre": "STROCSS 2024 — Cohort, Cross-Sectional & Case-Control Studies in Surgery (IJS)", "anio": 2024, "url": "https://doi.org/10.1097/JS9.0000000000001268"},
                {"nombre": "SCARE 2023 — Consensus Surgical Case Report Guidelines (IJS)", "anio": 2023, "url": "https://doi.org/10.1097/JS9.0000000000000373"},
                {"nombre": "PRISMA 2020 Statement — Reporting Systematic Reviews (BMJ)", "anio": 2021, "url": "https://doi.org/10.1136/bmj.n71"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b6-mbe-decisiones-quirurgicas",
            "numero": 5,
            "anio": "R4",
            "bloque": 6,
            "titulo": "Medicina basada en evidencia en la toma de decisiones quirúrgicas",
            "subtitulo": "Tríada clínica (evidencia, experiencia y valores del paciente), lectura crítica de estudios patrocinados por la industria, desenlaces subrogados, MCID e índice de fragilidad, GRADE y reversión de dogmas quirúrgicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tríada MBE, lectura crítica de industria, subrogados vs. centrados en paciente, paro precoz, cambio de desenlace, MCID, índice de fragilidad, GRADE, dogmas quirúrgicos y actualización",
            "preguntaInicial": "Un representante comercial te muestra un ensayo financiado por el fabricante donde un nuevo dispositivo hemostático reduce 14 segundos el tiempo de hemostasia (p = 0.04, índice de fragilidad = 1) tras detenerse prematuramente y cambiar el desenlace primario registrado: ¿recomendarías adoptarlo en todo tu hospital o qué evaluación crítica exige la medicina basada en evidencia?",
            "resumen": {
                "intro": "Al egresar de la residencia, el cirujano enfrentará durante décadas literatura acelerada, presión comercial sobre dispositivos costosos y viejos dogmas heredados en el quirófano. La medicina basada en evidencia (MBE) jamás busca convertir al médico en un autómata que obedece recetas estadísticas; al contrario, integra críticamente la mejor evidencia disponible con la competencia técnica propia y los valores del paciente, detectando sesgos de financiamiento, diferencias clínicamente triviales y certezas infladas mediante el marco GRADE.",
                "secciones": [
                    {
                        "titulo": "Integración de la tríada MBE en el quirófano real",
                        "rotulos": [
                            "Mejor evidencia externa",
                            "Pericia y volumen local",
                            "Valores y preferencias del paciente",
                            "Decisión compartida honesta",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b6-svg-mbe-cirugia",
                            "Marco crítico de medicina basada en evidencia en cirugía: tríada clínica, auditoría de sesgos industriales, MCID e índice de fragilidad, GRADE y reversión de dogmas.",
                        ),
                        "puntos": [
                            "La definición clásica de Sackett establece tres pilares indivisibles: la mejor evidencia externa sistemática, la experiencia clínica individual y los valores o preferencias del paciente. En cirugía esta tríada cobra una dimensión adicional porque el resultado de un ensayo publicado por centros de altísimo volumen puede no replicarse de inmediato en un hospital general con infraestructura, anestesia y cuidados intensivos distintos. Aplicar MBE significa adaptar la evidencia al contexto real, no copiar titulares ciegamente.",
                            "La experiencia del cirujano cumple un papel indispensable para juzgar anatomía intraoperatoria imprevista, reserva fisiológica del paciente, fragilidad geriátrica y disponibilidad de rescate endoscópico o intervencionista. Sin evidencia externa actualizada, la experiencia corre el riesgo de cristalizar prácticas obsoletas o sesgo de confirmación ('en mis manos siempre funciona'); sin juicio clínico, los algoritmos rígidos ignoran matices individuales decisivos para evitar catástrofes perioperatorias.",
                            "Las preferencias del paciente resultan decisivas siempre que coexistan dos opciones razonables con distinto perfil de beneficio y daño (equilibrio clínico real): antibióticos frente a apendicectomía, cirugía conservadora de mama frente a mastectomía o abordaje endovascular frente a abierto en aneurisma aórtico. Lo que parece un éxito técnico menor puede resultar intolerable para quien prioriza evitar estoma, dolor crónico o reintervenciones.",
                            "La toma de decisiones compartida traduce estimadores estadísticos a frecuencias absolutas naturales comprensibles —'de cada 100 pacientes similares, aproximadamente 30 requerirán cirugía durante el primer año'— en lugar de hazard ratios o riesgos relativos que exageran beneficios aparentes. Comunicar riesgos absolutos reales, alternativas no operatorias y resultados locales propios convierte el consentimiento informado en un diálogo ético genuino y no en un simple trámite.",
                        ],
                    },
                    {
                        "titulo": "Lectura crítica de literatura patrocinada por la industria",
                        "rotulos": [
                            "Sesgo de financiamiento y diseño",
                            "Desenlaces subrogados vs. reales",
                            "Detención prematura y spin",
                            "Cambio del desenlace primario",
                        ],
                        "figura": fig_png(
                            "bioetica-nb3-piramide-mbe",
                            "Pirámide jerárquica de evidencia y principios de lectura crítica para ponderar ensayos patrocinados frente a sesgos metodológicos antes de cambiar la práctica clínica.",
                        ),
                        "puntos": [
                            "El patrocinio de la industria impulsa valiosa innovación tecnológica en mallas, grapadoras, energía selladora y robótica, pero sistemáticamente se asocia con mayor probabilidad de resultados favorables al producto frente a ensayos independientes. Los sesgos rara vez implican fraude abierto: suelen gestarse en el diseño mediante comparadores subóptimos o anticuados, criterios restrictivos de exclusión, redacción asistida por la empresa (ghostwriting) y acceso restringido de los investigadores académicos a los datos crudos completos.",
                            "Una trampa recurrente consiste en destacar desenlaces subrogados o intermedios —tiempo de sellado en segundos, respuesta radiológica, menor elevación transitoria de citocinas o milímetros de cicatriz— como si equivalieran a beneficios centrados en el paciente. Para justificar un dispositivo costoso o riesgoso deben exigirse desenlaces clínicos duros: mortalidad, complicaciones graves Clavien-Dindo III–V, reoperación, hernia incisional a largo plazo, recurrencia oncológica o calidad de vida validada.",
                            "Los ensayos detenidos prematuramente por supuesto 'beneficio temprano' tienden a sobrestimar drásticamente el efecto real, especialmente cuando ocurrieron pocos eventos totales, porque capturan una fluctuación aleatoria favorable antes de la regresión a la media. Asimismo, vigila el giro retórico ('spin'): redacción en el resumen o conclusión que enfatiza un subgrupo secundario positivo o usa frases como 'fuerte tendencia hacia superioridad' cuando el desenlace primario fue estadísticamente negativo.",
                            "Una verificación indispensable de 60 segundos al leer cualquier ensayo quirúrgico nuevo consiste en abrir su registro original en ClinicalTrials.gov y cotejar el historial de modificaciones. Si el desenlace primario cambió después de iniciar el reclutamiento, se transformó de un evento duro a un compuesto inflado o se modificó la ventana temporal sin explicación metodológica transparente, existe alto riesgo de sesgo por reporte selectivo que obliga a rebajar sustancialmente la confianza en sus conclusiones.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un fabricante presenta un ensayo multicéntrico de una nueva grapadora que reduce la estancia hospitalaria de 5.2 a 4.9 días (p = 0.04) sin cambiar fugas ni reoperaciones, pero el registro muestra que inicialmente el desenlace primario era 'fuga anastomótica a 30 días'. ¿Cómo interpretas el estudio?",
                            "respuesta": "Evidencia altamente sospechosa por cambio de desenlace primario (outcome switching) tras iniciar el ensayo, además de una diferencia absoluta de 0.3 días probablemente irrelevante clínicamente frente al costo adicional. No justifica adoptar sistemáticamente la tecnología.",
                        },
                    },
                    {
                        "titulo": "Significancia estadística, relevancia clínica (MCID) e índice de fragilidad",
                        "rotulos": [
                            "Estadística vs. magnitud clínica",
                            "Diferencia clínica mínima (MCID)",
                            "Reducción absoluta y NNT",
                            "Índice de fragilidad (FI)",
                        ],
                        "puntos": [
                            "Un valor p menor a 0.05 únicamente indica que los datos observados serían improbables si la hipótesis nula fuera cierta y no existiera ningún sesgo; jamás mide el tamaño, la importancia biológica ni la utilidad económica del efecto. Con muestras enormes, diferencias triviales como perder 20 mililitros de sangrado o 4 minutos de quirófano alcanzan p = 0.001 sin mejorar en absoluto el pronóstico ni justificar cambios costosos.",
                            "La diferencia clínica mínima importante (MCID) representa el cambio más pequeño en un desenlace —dolor en escala visual análoga, puntuación de calidad de vida, estancia hospitalaria o tasa de complicación— que un paciente y su cirujano perciben realmente como valioso. Interpretar cualquier ensayo exige comparar el intervalo de confianza del 95 % contra la MCID: si el efecto entero queda por debajo de ese umbral, el resultado es estadísticamente significativo pero clínicamente irrelevante.",
                            "Asimismo, conviene traducir siempre las razones relativas en medidas absolutas: reducción absoluta del riesgo (RAR) y número necesario a tratar (NNT = 1/RAR), junto con el número necesario para dañar (NNH). Una reducción relativa del 50 % suena espectacular en publicidad, pero si la complicación basal era 1 % y baja a 0.5 %, la RAR es 0.5 % y se requiere tratar a 200 pacientes (NNT = 200) para evitar un solo evento, pudiendo hacer inviable su costo o riesgo.",
                            "El índice de fragilidad (Fragility Index, FI) propuesto por Walsh y colaboradores cuantifica cuán robusta es la significancia estadística de un ECA con desenlace binario: indica el número mínimo de pacientes del grupo con menos eventos cuyo resultado tendría que cambiar de 'no evento' a 'evento' para que p cruce de <0.05 a >=0.05. En cirugía numerosos ensayos tienen FI de 1 a 3 —frecuentemente menor que el número de pérdidas de seguimiento—, revelando conclusiones sumamente frágiles.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un ECA quirúrgico reporta 2 frente a 9 infecciones de sitio quirúrgico (p = 0.03) con 12 pacientes perdidos al seguimiento. Si cambiar solo 1 paciente del grupo intervención de 'sano' a 'infectado' eleva p a 0.07, ¿qué revela su índice de fragilidad?",
                            "respuesta": "Un índice de fragilidad (FI) de 1, notablemente inferior a los 12 pacientes perdidos al seguimiento. Demuestra que la significancia estadística pende de un solo caso y es altamente vulnerable a la pérdida de seguimiento, por lo que no puede tratarse como prueba definitiva.",
                        },
                    },
                    {
                        "titulo": "Interpretación práctica del sistema GRADE en guías quirúrgicas",
                        "rotulos": [
                            "Cuatro niveles de certeza",
                            "Cinco dominios para bajar calidad",
                            "Tres dominios para subir calidad",
                            "Fuerza de recomendación separada",
                        ],
                        "puntos": [
                            "El sistema GRADE separa estrictamente dos juicios que los cirujanos suelen confundir: la certeza (calidad) de la evidencia y la fuerza de la recomendación. La certeza se clasifica en cuatro niveles —alta, moderada, baja y muy baja— expresando cuánta confianza tenemos en que el efecto verdadero esté cerca del estimado. Como punto de partida, los ensayos aleatorizados inician en certeza alta y los estudios observacionales en certeza baja.",
                            "Existen cinco dominios estandarizados que pueden degradar la certeza de un cuerpo de evidencia: riesgo de sesgo (falta de ocultamiento, pérdidas graves, cegamiento roto), inconsistencia (heterogeneidad I² elevada no explicada), evidencia indirecta (población, técnica o desenlace subrogado distintos de la pregunta clínica), imprecisión (intervalos de confianza amplios que cruzan beneficio y daño importantes) y sesgo de publicación. En cirugía es habitual hallar certeza baja o moderada incluso tras varios ECA.",
                            "De forma excepcional, un conjunto de estudios observacionales bien conducidos puede subir de certeza ante tres criterios: magnitud de efecto muy grande (por ejemplo RR >2 o <0.5 con consistencia sólida), relación clara dosis-respuesta (mayor volumen o adherencia con mayor beneficio) o confusores residuales plausibles que irían en dirección opuesta al efecto observado, fortaleciendo la confianza en que el efecto real existe o es aún mayor.",
                            "La fuerza de la recomendación puede ser fuerte ('se recomienda') o condicional ('se sugiere'), integrando certeza, balance beneficio-daño, valores del paciente, costos y factibilidad. Por ello existen recomendaciones condicionales aun con evidencia moderada cuando las preferencias difieren.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una guía emite una recomendación 'condicional' con certeza 'baja' a favor de una técnica robótica costosa. ¿Significa que debes implementarla en todos los pacientes?",
                            "respuesta": "No. Certeza baja y recomendación condicional reflejan incertidumbre y equilibrio estrecho; debe individualizarse mediante decisión compartida considerando experiencia local, costos y preferencias del paciente.",
                        },
                    },
                    {
                        "titulo": "Reversión de dogmas quirúrgicos clásicos mediante evidencia",
                        "rotulos": [
                            "Apendicitis y manejo selectivo",
                            "Malla y cierre en pared abdominal",
                            "Drenajes profilácticos rutinarios",
                            "Descompresión nasogástrica y ERAS",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b3-rwe-ciencia-datos-desinformacion",
                            "Ciclo continuo de evaluación crítica, evidencia del mundo real y abandono de prácticas quirúrgicas ineficaces o sesgadas frente a datos robustos.",
                        ),
                        "puntos": [
                            "La historia moderna de la cirugía demuestra que dogmas respetados durante décadas han caído cuando finalmente se sometieron a ensayos bien diseñados. En apendicitis aguda no complicada del adulto, ensayos multicéntricos como APPAC y CODA probaron que la terapia antibiótica es una alternativa segura para muchos pacientes seleccionados —especialmente sin apendicolito—, transformando una urgencia quirúrgica absoluta en una decisión compartida informada sobre tasa de recurrencia ulterior.",
                            "Algo similar ocurrió con múltiples paradigmas de pared abdominal y anestesia perioperatoria. El uso selectivo y correcto de malla en hernia inguinal y ventral redujo sustancialmente las recurrencias frente a reparaciones con tensión, incluso refutando viejos temores absolutos en campos seleccionados con contaminación controlada bajo criterios estrictos. Simultáneamente, el dogma de la preparación mecánica intestinal rutinaria con ayuno prolongado cedió paso a protocolos ERAS basados en evidencia.",
                            "El drenaje abdominal profiláctico rutinario tras colecistectomía, esplenectomía, colectomía no complicada e incluso anastomosis pancreáticas o hepáticas seleccionadas ha sido reiteradamente cuestionado por ECA y metaanálisis: no siempre previene ni detecta precozmente colecciones, puede elevar infecciones ascendentes y prolongar la estancia. Hoy prevalece el drenaje selectivo guiado por riesgo anatómico específico y evidencia propia de cada procedimiento.",
                            "La descompresión nasogástrica rutinaria después de cirugía abdominal electiva representa quizá el ejemplo más pedagógico de reversión médica: durante generaciones se creyó indispensable para proteger anastomosis y evitar íleo, hasta que revisiones sistemáticas demostraron que incrementa complicaciones pulmonares, fiebre y disconfort sin acelerar la recuperación intestinal. Cuestionar con método aquello que 'siempre se ha hecho así' es la marca distintiva del cirujano líder.",
                        ],
                    },
                    {
                        "titulo": "Estrategias eficientes de actualización continua tras la residencia",
                        "rotulos": [
                            "Filtrar ruido con fuentes curadas",
                            "Estrategia push vs. búsqueda activa",
                            "Sesiones de lectura crítica",
                            "Evaluar antes de adoptar",
                        ],
                        "puntos": [
                            "Resulta físicamente imposible leer cada semana decenas de revistas primarias sin agotamiento. Combina vigilancia selectiva (alertas curadas de Annals of Surgery, JAMA Surgery, British Journal of Surgery y guías anuales societarias) con búsquedas focalizadas rápidas al punto de atención cuando surge un dilema quirúrgico concreto.",
                            "Ante un caso complejo sigue la jerarquía de fuentes preevaluadas: primero resúmenes y guías basadas en GRADE actualizadas, después revisiones sistemáticas Cochrane de alta calidad y solo al final ensayos primarios recientes. Esta disciplina ahorra tiempo valioso y reduce el riesgo de adoptar resultados aislados atípicos.",
                            "Un club bibliográfico mensual con lista estructurada (CASP o JAMA) cultiva escepticismo constructivo. Cada sesión debe cerrar definiendo si cambia nuestra práctica mañana, en quién y qué métrica local auditaremos.",
                            "Al adoptar una tecnología nueva aplica cuatro filtros: certeza GRADE o IDEAL 3, beneficio duro mayor a MCID, costo-efectividad con curva local y registro prospectivo que confirme los resultados en tu propio hospital.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas de lectura crítica rápida en cirugía (checklist MBE)",
                    "columnas": ["Alerta o métrica", "Cómo verificarla en 1–2 min", "Señal de cautela", "Acción recomendada"],
                    "filas": [
                        ["Cambio de desenlace", "Revisar historial en ClinicalTrials.gov", "Primario cambiado tras iniciar reclutamiento", "Rebajar confianza por reporte selectivo"],
                        ["Desenlace subrogado", "Preguntar si importa directamente al paciente", "Segundos de sellado o biomarcador aislado", "Exigir mortalidad, Clavien-Dindo o calidad de vida"],
                        ["Relevancia clínica", "Comparar IC 95 % con MCID y calcular NNT", "p <0.05 pero RAR <1 % o bajo MCID", "No cambiar práctica ni costo por p aislada"],
                        ["Índice de fragilidad (FI)", "Eventos a cambiar para volver p >=0.05", "FI de 1–3 o menor que pérdidas", "Interpretar resultado como preliminar/frágil"],
                        ["GRADE", "Separar certeza (alta–muy baja) y fuerza", "Recomendación fuerte con evidencia muy baja", "Revisar valores del paciente y costos locales"],
                    ],
                },
                "banderas_rojas": [
                    "Adoptar un dispositivo quirúrgico costoso basándose únicamente en un estudio patrocinado con desenlace subrogado y p = 0.04.",
                    "Omitir la verificación en ClinicalTrials.gov ante sospecha de cambio de desenlace primario o detención prematura por beneficio.",
                    "Confundir significancia estadística (p <0.05) con relevancia clínica sin calcular reducción absoluta, NNT ni comparar contra la MCID.",
                    "Presentar recomendaciones fuertes incondicionales cuando GRADE marca certeza baja o muy baja con preferencias divididas del paciente.",
                    "Mantener dogmas rutinarios desmentidos por ensayos —como sonda nasogástrica electiva o drenajes indiscriminados— por simple inercia histórica.",
                ],
                "perlas": [
                    "La toma de decisiones compartida traduce riesgos relativos a frecuencias absolutas naturales comprensibles (p. ej. 30 de cada 100).",
                    "Los ensayos detenidos prematuramente por beneficio suelen inflar el efecto real y merecen escepticismo hasta su confirmación.",
                    "Un valor p <0.05 no sustituye a la diferencia clínica mínima importante (MCID) ni al cálculo del número necesario a tratar (NNT).",
                    "Un índice de fragilidad de 1 a 3 —sobre todo menor que las pérdidas de seguimiento— alerta que la conclusión estadística es sumamente inestable.",
                    "GRADE separa la certeza de la evidencia (alta a muy baja) de la fuerza de recomendación (fuerte o condicional), ponderando valores y costos.",
                    "Adoptar innovación en tu hospital exige auditarla prospectivamente en un registro local para confirmar que replica los beneficios publicados.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque integrando todo lo aprendido en la práctica diaria del cirujano egresado: medicina basada en evidencia real. Aprenderemos a combinar evidencia, destreza y valores del paciente, auditar literatura patrocinada, leer GRADE y cuestionar dogmas quirúrgicos con método.",
                "puentes": [
                    "Empecemos revisando la tríada de Sackett adaptada al quirófano y cómo comunicar riesgos absolutos durante la toma de decisiones compartida.",
                    "Entremos a la lectura crítica de literatura patrocinada por la industria: subrogados, paro precoz, spin y verificación de cambios en ClinicalTrials.gov.",
                    "Distingamos ahora significancia estadística de relevancia clínica real mediante MCID, reducción absoluta, NNT e índice de fragilidad.",
                    "Descifremos el sistema GRADE separando certeza de la evidencia y fuerza de recomendación para leer guías quirúrgicas sin malentendidos.",
                    "Hagamos un recorrido por dogmas quirúrgicos clásicos revertidos por la evidencia, desde apendicitis y malla hasta drenajes y sonda nasogástrica.",
                    "Concluiremos con un sistema realista y eficiente de actualización continua para mantener tu criterio afilado mucho después de terminar la residencia.",
                ],
                "cierre": "El mejor cirujano basado en evidencia no es quien memoriza cada valor p, sino quien protege al paciente combinando lectura crítica valiente, honestidad sobre sus resultados locales y respeto profundo por las metas de cada persona.",
            },
            "tarjetas": [
                card("¿Cuáles son los tres pilares indivisibles de la medicina basada en evidencia aplicados a decisiones quirúrgicas?", "La mejor evidencia externa disponible, la experiencia clínica y destreza local del cirujano, y los valores o preferencias informadas del paciente."),
                card("¿Por qué conviene usar frecuencias absolutas naturales durante el consentimiento informado quirúrgico?", "Porque los riesgos relativos exageran visualmente beneficios o daños; las frecuencias absolutas (ej. 30 de cada 100) permiten decisiones compartidas realistas."),
                card("¿Qué sesgos típicos deben buscarse al leer un ensayo quirúrgico patrocinado por la industria?", "Comparadores subóptimos, desenlaces subrogados en vez de clínicos duros, detención prematura por beneficio, spin en conclusiones y cambio de desenlace primario."),
                card("¿Qué comprueba exactamente la auditoría de 60 segundos en ClinicalTrials.gov al evaluar un ensayo nuevo?", "Si el desenlace primario, la ventana temporal y el análisis coinciden con el registro original o si fueron alterados después de iniciar el reclutamiento."),
                card("¿Por qué los ensayos detenidos prematuramente por supuesto beneficio tienden a exagerar la eficacia real?", "Porque frecuentemente capturan una fluctuación aleatoria favorable con pocos eventos acumulados antes de que los datos regresen hacia la media real."),
                card("¿Qué representa la diferencia clínica mínima importante (MCID) en cirugía?", "La menor magnitud de cambio en un desenlace que el paciente y el cirujano perciben realmente como benéfica y suficiente para justificar costos o riesgos."),
                card("¿Cómo se calcula el número necesario a tratar (NNT) y qué ventaja tiene sobre el riesgo relativo?", "Como el inverso de la reducción absoluta del riesgo (1 / RAR); traduce la magnitud del efecto al esfuerzo clínico real necesario para evitar un solo evento."),
                card("¿Qué mide el índice de fragilidad (Fragility Index) de un ECA con desenlace binario?", "El número mínimo de pacientes que tendrían que cambiar de resultado en el grupo con menos eventos para que un valor p <0.05 pase a ser no significativo (>=0.05)."),
                card("¿Qué cinco dominios pueden rebajar la certeza de la evidencia dentro del sistema GRADE?", "Riesgo de sesgo, inconsistencia (heterogeneidad), evidencia indirecta, imprecisión y sesgo de publicación."),
                card("¿Qué separa al concepto de certeza de la evidencia respecto a la fuerza de una recomendación en GRADE?", "La certeza estima confianza en la magnitud del efecto; la fuerza (fuerte o condicional) pondera además balance beneficio-daño, valores del paciente, costos y factibilidad."),
                card("¿Qué conclusión principal aportaron los ensayos APPAC y CODA respecto al dogma quirúrgico de la apendicitis?", "Que en adultos seleccionados con apendicitis no complicada (especialmente sin apendicolito), los antibióticos representan una alternativa válida para decisión compartida."),
                card("¿Qué demostró la evidencia acumulada sobre la descompresión nasogástrica rutinaria en cirugía abdominal electiva?", "Que no protege anastomosis ni acelera la recuperación intestinal, pero sí eleva complicaciones pulmonares, fiebre y malestar, justificando su abandono rutinario."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Al asesorar a un paciente con apendicitis no complicada sin apendicolito, ¿cuál enunciado refleja mejor la toma de decisiones compartida basada en evidencia?",
                    [
                        ("Decirle que los antibióticos son siempre superiores y prohibir la cirugía", False, "No es cierto; persiste una proporción relevante de recurrencia que muchos pacientes prefieren evitar."),
                        ("Explicar con frecuencias absolutas la tasa de éxito inicial, riesgo de recurrencia y complicaciones de ambas opciones, integrando sus metas personales y capacidad local", True, "Exacto: une evidencia externa, experiencia institucional y valores del paciente mediante comunicación honesta."),
                        ("Citar únicamente el hazard ratio y el valor p sin detallar riesgos absolutos", False, "Confunde al paciente y obstaculiza un consentimiento informado comprensible."),
                        ("Operar sin ofrecer alternativas porque históricamente siempre se hizo así", False, "Reproduce un dogma sin considerar la evidencia moderna ni preferencias individuales."),
                    ],
                ),
                preg(
                    2,
                    "Un ensayo patrocinado concluye que una nueva energía hemostática 'revoluciona la cirugía' porque acortó 11 segundos la coagulación del lecho hepático, sin diferencias en transfusión, reoperación ni estancia. ¿Qué crítica MBE es central?",
                    [
                        ("Sustituye desenlaces centrados en el paciente por un desenlace subrogado trivial y exagera con spin", True, "Exacto: 11 segundos carecen de impacto clínico real frente al sobreprecio del dispositivo."),
                        ("Que el estudio no incluyó un diseño de casos y controles", False, "Los ensayos aleatorizados son precisamente más fuertes que casos y controles."),
                        ("Que la coagulación debió medirse usando una curva Kaplan-Meier", False, "Un tiempo operatorio inmediato sin censura no requiere análisis de supervivencia."),
                        ("Que cualquier estudio con financiamiento privado es automáticamente fraudulento", False, "El patrocinio exige escepticismo y auditoría reforzada, no presunción automática de fraude."),
                    ],
                ),
                preg(
                    3,
                    "Revisas el historial de ClinicalTrials.gov de un ensayo publicado recientemente y descubres que a mitad del reclutamiento cambiaron el desenlace primario de 'mortalidad a 90 días' a 'estancia hospitalaria combinada con fiebre'. ¿Qué alerta se activa?",
                    [
                        ("Cumplimiento ejemplar del sistema GRADE", False, "Al contrario, degrada severamente la certeza por riesgo de sesgo."),
                        ("Ventaja del análisis por intención de tratar", False, "No guarda relación con intención de tratar."),
                        ("Cambio de desenlace primario (outcome switching) y alto riesgo de reporte selectivo", True, "Correcto: cotejar el registro inicial detecta modificaciones oportunistas diseñadas para alcanzar significancia estadística."),
                        ("Validación automática de la diferencia clínica mínima importante", False, "Un cambio post hoc no valida relevancia clínica."),
                    ],
                ),
                preg(
                    4,
                    "Un nuevo drenaje impregnado reduce la infección superficial de 2.0 % a 1.0 % (reducción relativa de 50 %, p = 0.04) en 4,000 pacientes. ¿Cuál es el NNT aproximado y cómo influye en la decisión?",
                    [
                        ("NNT = 2; justifica comprarlo obligatoriamente para todos los hospitales", False, "Confunde reducción relativa del 50 % con reducción absoluta; el cálculo correcto es 1 / 0.01 = 100."),
                        ("NNT = 50; demuestra daño grave mayor que el beneficio", False, "No es 50 ni demuestra daño; la RAR es 1.0 % (0.01)."),
                        ("NNT = 200; indica que el estudio carece de significancia estadística", False, "El enunciado marca p = 0.04 y RAR = 0.01 (NNT = 100)."),
                        ("NNT = 100 (RAR = 1.0 %); obliga a ponderar costo, disponibilidad y gravedad real del evento evitado frente a la p aislada", True, "Exacto: traducir el riesgo relativo a NNT permite evaluar relevancia clínica y económica con realismo."),
                    ],
                ),
                preg(
                    5,
                    "Un ECA reporta ventaja estadísticamente significativa de un producto (p = 0.04) pero su índice de fragilidad (FI) es igual a 1 mientras hubo 14 pérdidas de seguimiento. ¿Qué concluyes?",
                    [
                        ("La conclusión es altamente inestable porque un solo cambio de desenlace invierte la significancia y las pérdidas superan ampliamente al FI", True, "Exacto: no debe fundamentar un cambio institucional definitivo sin mayor confirmación."),
                        ("Que el ensayo es inquebrantable porque alcanzó menos de 0.05", False, "Ignora la fragilidad estadística demostrada por el FI."),
                        ("Que debe multiplicarse el valor p por 14 para corregirlo", False, "No existe tal operación estadística válida."),
                        ("Que el producto posee eficacia biológica demostrada de nivel GRADE alto", False, "Al contrario, la imprecisión y pérdidas degradan la certeza GRADE."),
                    ],
                ),
                preg(
                    6,
                    "En una guía quirúrgica basada en GRADE, una recomendación es 'condicional' con certeza 'moderada'. ¿Qué significa esto para tu práctica?",
                    [
                        ("Está prohibido aplicar la intervención hasta que exista certeza alta", False, "Las recomendaciones condicionales son aplicables individualizando el caso."),
                        ("La mayoría de los pacientes la preferirían, pero existe margen relevante según valores individuales, costos o contexto local; exige decisión compartida", True, "Correcto: refleja equilibrio cercano entre beneficios y daños o variabilidad de preferencias."),
                        ("Es exactamente equivalente a una recomendación fuerte obligatoria", False, "Confunde fuerza condicional con recomendación fuerte."),
                        ("Significa que los autores no leyeron ensayos aleatorizados", False, "Puede haber ensayos aleatorizados con certeza moderada y aun así emitirse recomendación condicional por preferencias o costos."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál práctica quirúrgica histórica fue revertida por ensayos y metaanálisis al demostrar mayor morbilidad respiratoria y malestar sin acelerar la función intestinal?",
                    [
                        ("Profilaxis antibiótica preoperatoria antes de la incisión en cirugía limpia-contaminada", False, "La profilaxis oportuna sigue siendo estándar sólido basado en evidencia."),
                        ("Lista de verificación de seguridad quirúrgica de la OMS", False, "Continúa respaldada para reducir eventos adversos evitables."),
                        ("Descompresión rutinaria con sonda nasogástrica tras cirugía abdominal electiva", True, "Exacto: uno de los ejemplos más claros de dogma quirúrgico abandonado gracias a la MBE."),
                        ("Cierre protésico en hernia inguinal sintomática del adulto con técnica estándar", False, "La malla redujo drásticamente las recurrencias frente a técnicas con tensión."),
                    ],
                ),
                preg(
                    8,
                    "Tras terminar la residencia, ¿qué estrategia te mantiene actualizado con mayor eficiencia y menor riesgo de sesgo por estudios aislados?",
                    [
                        ("Leer únicamente folletos mensuales proporcionados por fabricantes de dispositivos", False, "Representan material promocional con fuerte sesgo comercial."),
                        ("Adoptar de inmediato cada estudio preliminar viralizado en redes sociales", False, "Promueve prácticas inestables no replicadas ni auditadas."),
                        ("Suspender toda lectura crítica una vez aprobado el consejo de especialidad", False, "La práctica quirúrgica quedaría obsoleta en pocos años."),
                        ("Combinar alertas curadas de revistas líderes, búsquedas en fuentes sintetizadas GRADE/Cochrane, journal club estructurado y auditoría local antes de adoptar", True, "Correcto: protege tiempo, filtra ruido y valida si los beneficios se replican en tu hospital."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Comité de insumos: ¿adoptamos el nuevo dispositivo hemostático?",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "En el comité hospitalario te piden aprobar un agente hemostático que triplica el gasto actual. El proveedor presenta un ECA financiado que ahorra 14 segundos de sangrado capilar (p = 0.04) sin mejorar transfusiones ni mortalidad. ¿Cuál es tu primer paso?",
                        "opciones": [
                            {"t": "Auditar el registro original en ClinicalTrials.gov buscando cambio de desenlace primario, evaluar si 14 segundos superan la MCID y calcular el índice de fragilidad", "ok": True, "ir": "n2", "fb": "Auditoría MBE precisa: revisas transparencia de registro, relevancia clínica real y solidez estadística antes de gastar recursos."},
                            {"t": "Aprobar la compra masiva inmediata porque p = 0.04 demuestra superioridad absoluta", "ok": False, "ir": "n1", "fb": "Confunde significancia estadística con relevancia clínica en un desenlace subrogado trivial."},
                            {"t": "Rechazarlo sin leer el artículo solo por estar patrocinado", "ok": False, "ir": "n1", "fb": "La lectura crítica audita rigor real; el patrocinio exige vigilancia, no descalificación ciega."},
                        ],
                    },
                    "n2": {
                        "texto": "Al inspeccionar ClinicalTrials.gov descubres que cambiaron el desenlace primario tras iniciar el estudio, que el ensayo se detuvo antes por 'beneficio' y que su índice de fragilidad es 1 con 10 pérdidas. ¿Qué informe presentas al comité?",
                        "opciones": [
                            {"t": "Recomendar adoptarlo en toda cirugía abdominal abierta pero restringirlo en laparoscopía", "ok": False, "ir": "n2", "fb": "No existe sustento para generalizar un resultado tan frágil y sesgado."},
                            {"t": "Clasificar la evidencia como de certeza muy baja/baja (GRADE) por riesgo de sesgo, subrogado y fragilidad, recomendando no adoptarlo de forma rutinaria", "ok": True, "ir": "n3", "fb": "Conclusión impecable: proteges el presupuesto y evitas adoptar tecnología sin beneficio clínico demostrado."},
                            {"t": "Pedir que oculten el hallazgo de ClinicalTrials.gov para no incomodar al proveedor", "ok": False, "ir": "n2", "fb": "Inaceptable ética y clínicamente; el deber del comité es la evidencia íntegra."},
                        ],
                    },
                    "n3": {
                        "texto": "Un colega pregunta entonces cómo deberían incorporar un nuevo protocolo quirúrgico cuando sí exista buena evidencia externa (p. ej. vía ERAS sin sonda nasogástrica rutinaria). ¿Qué plan propones?",
                        "opciones": [
                            {"t": "Implementarlo sin medir nada porque si funcionó en Europa funcionará igual aquí", "ok": False, "ir": "n3", "fb": "Omite verificar aplicabilidad y seguridad en tu población e infraestructura locales."},
                            {"t": "Mantener la sonda nasogástrica otros 10 años por respeto a la tradición del hospital", "ok": False, "ir": "n3", "fb": "Perpetúa un dogma ya desmentido que aumenta morbilidad pulmonar y malestar."},
                            {"t": "Sustituir el dogma mediante protocolo consensuado interdisciplinario y un registro prospectivo local auditando íleo, aspiración, estancia y satisfacción", "ok": True, "ir": "fin", "fb": "Liderazgo quirúrgico R4 completo: cierras el ciclo de la MBE con implementación y auditoría real."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 6 de Cirugía General R4 concluido con excelencia. Integraste diseño IDEAL, bioestadística avanzada, defensa de tesis, publicación EQUATOR/ICMJE y lectura crítica MBE.",
                    },
                },
            },
            "guias": [
                {"nombre": "GRADE Working Group — Emerging Consensus on Rating Quality of Evidence and Strength of Recommendations (BMJ)", "anio": 2008, "url": "https://doi.org/10.1136/bmj.39489.470347.AD"},
                {"nombre": "GRADE Handbook — Official Online Manual", "anio": 2024, "url": "https://gdt.gradepro.org/app/handbook/handbook.html"},
                {"nombre": "Walsh et al. — Fragility Index of Randomized Controlled Trials (J Clin Epidemiol)", "anio": 2014, "url": "https://doi.org/10.1016/j.jclinepi.2013.10.019"},
                {"nombre": "EQUATOR Network — Critical Appraisal & Reporting Hub", "anio": 2025, "url": "https://www.equator-network.org/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(6, build_lessons(), anio="R4")
