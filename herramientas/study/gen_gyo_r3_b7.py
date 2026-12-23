"""Generador de Ginecología y Obstetricia R3 Bloque 7: Bioética Reproductiva, Gestión e Investigación (Nivel R3).
Produce apps/study/galeria/gyo-r3-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r3-b7-svg-bioetica-tra-prenatal",
        "Bioética en reproducción asistida y diagnóstico prenatal",
        "Principios en TRA · Embriones criopreservados · PGT y ADN libre · Reducción selectiva",
        [
            (
                "AUTONOMIA TRA",
                "Consentimiento en gametos y embriones",
                "Documentar destino ante divorcio, muerte o abandono; objeción de conciencia institucional sin negar referencia ni urgencias obstétricas.",
            ),
            (
                "EMBRIONES/ERR.",
                "Divulgación transparente y justicia",
                "Ante pérdida, daño o confusión de gametos o embriones (ASRM 2024), divulgar con honestidad inmediata, reparar y analizar causa raíz.",
            ),
            (
                "PGT Y ADN LIBRE",
                "No directividad y límites del tamiz",
                "ADN libre fetal (ACOG PB 226) es tamizaje, no diagnóstico; confirmar con biopsia corial o amniocentesis antes de decisiones irreversibles.",
            ),
            (
                "REDUCCION/SEXO",
                "Beneficencia fetal y equidad moral",
                "En gestaciones de alto orden, asesoría no directiva sobre riesgos materno-fetales; evitar selección de sexo no médica sin política explícita.",
            ),
        ],
        nota="La decisión reproductiva informada exige consejería genética no directiva, consentimiento por escrito y respeto al marco jurídico vigente.",
    )
    write_clinical_svg(
        "gyo-r3-b7-svg-atencion-inclusiva",
        "Salud sexual, diversidad y atención inclusiva",
        "WPATH SOC 8 · ACOG CO 823 · Anticoncepción y testosterona · Tamizaje oncológico",
        [
            (
                "TRATO AFIRMATIVO",
                "Nombre, pronombres e inventario anatómico",
                "Preguntar en privado nombre elegido, pronombres y órganos presentes (cérvix, útero, ovarios, mamas) evitando suposiciones binarias.",
            ),
            (
                "ANTICONCEPCION",
                "La testosterona NO evita el embarazo",
                "Persiste ovulación posible bajo testosterona; ofrecer DIU cobre o levonorgestrel, implante o progestina sola y retirar andrógenos si gesta.",
            ),
            (
                "TAMIZAJE VPH/CA",
                "Cribado guiado por anatomía conservada",
                "Toda persona con cérvix requiere tamizaje de cáncer cervicouterino; autotoma de VPH (OMS 2021) reduce disforia y barreras de acceso.",
            ),
            (
                "SEGURIDAD/ITS",
                "Estrógenos, riesgo trombótico e ITS",
                "Valorar tromboembolismo venoso con estrógenos orales frente a transdérmicos; tamizar ITS con NAAT en todos los sitios anatómicos expuestos.",
            ),
        ],
        nota="Aplica exploración física con trauma-informado: explicar cada paso, pedir permiso continuo y usar espéculo estrecho o lubricante tibio.",
    )
    write_clinical_svg(
        "gyo-r3-b7-svg-investigacion-r3",
        "Investigación clínica y avance de tesis en R3",
        "Pregunta FINER/PICO · Comité ético y NOM-012 · Bioestadística · STROBE/CONSORT/PRISMA",
        [
            (
                "DISEÑO Y PICO",
                "Pregunta factible y tamaño muestral",
                "Definir población, intervención, comparador y desenlace primario; calcular potencia alfa 0.05 y beta 0.20 antes de recolectar datos.",
            ),
            (
                "ETICA Y NORMA",
                "Helsinki 2024 y NOM-012-SSA3-2012",
                "Aprobación obligatoria de comités de investigación y ética antes de incluir pacientes; privacidad, anonimización y consentimiento escrito.",
            ),
            (
                "ESTADISTICA",
                "Elección de prueba y sesgos clínicos",
                "Distinguir paramétricas de no paramétricas, odds ratio frente a riesgo relativo y confusión; preregistrar protocolo para evitar p-hacking.",
            ),
            (
                "REPORTE EQUATOR",
                "STROBE, CONSORT 2025 y PRISMA 2020",
                "Alinear el manuscrito de tesis con listas de cotejo internacionales, diagrama de flujo transparente y disponibilidad declarada de datos.",
            ),
        ],
        nota="Avanzar el protocolo en R2 y cerrar recolección/análisis en R3 asegura una tesis rigurosa, publicable y libre de faltas de integridad.",
    )
    write_clinical_svg(
        "gyo-r3-b7-svg-seguridad-obstetricia",
        "Seguridad del paciente en obstetricia",
        "AESP 2023 CSG · Bundles AIM y HPP 2025 · Comunicación SBAR · ACR, AMFE y divulgación",
        [
            (
                "AESP 2023 CSG",
                "Ocho acciones esenciales en sala",
                "Doble identificación binomio madre-RN, comunicación efectiva SBAR, medicamentos de alto riesgo, pausa quirúrgica e higiene de manos.",
            ),
            (
                "BUNDLES AGUDOS",
                "HPP 2025, sepsis, MgSO4 y AHA",
                "HPP: >=300 mL con inestabilidad o >=500 mL en 24 h; sepsis: bolo 1–2 L y ATB <1 h; MgSO4 ajuste si Cr >1.1; perimortem 4/5 min.",
            ),
            (
                "ACR Y AMFE",
                "Análisis sistémico de queso suizo",
                "Separar error humano de fallas latentes del sistema; AMFE prioriza riesgos antes del daño y ACR reconstruye causas raíz sin culpar.",
            ),
            (
                "CULTURA JUSTA",
                "Divulgación honesta y segunda víctima",
                "Informar eventos adversos con empatía (ACOG CO 681), proteger confidencialidad y brindar apoyo psicológico al equipo clínico afectado.",
            ),
        ],
        nota="La cuantificación objetiva de pérdida sanguínea y los simulacros periódicos reducen demoras diagnósticas y mortalidad materna evitable.",
    )
    write_clinical_svg(
        "gyo-r3-b7-svg-docencia-gyo-r3",
        "Docencia clínica y supervisión de residentes menores",
        "NOM-001-SSA-2023 · Supervisión graduada y EPAs · One-Minute Preceptor · Retroalimentación",
        [
            (
                "MARCO NOM-001",
                "Jornada segura y tutoría obligatoria",
                "Máximo 80 h semanales y 2 guardias/sem con >=3 días entre ellas; toda práctica requiere supervisión acorde al grado y competencia.",
            ),
            (
                "EPAS Y HITOS",
                "Autonomía graduada verificable",
                "Niveles 1–5 de confianza (ten Cate) y hitos ACGME: del apoyo directo en R1 a la práctica independiente supervisada en cirugía obstétrica.",
            ),
            (
                "PIE DE CAMA",
                "One-Minute Preceptor y método SNAPPS",
                "Cinco microhabilidades: compromiso, razonamiento, regla general, refuerzo positivo y corrección específica en menos de cinco minutos.",
            ),
            (
                "FEEDBACK Y CLIMA",
                "Seguridad psicológica y cero maltrato",
                "Retroalimentación R2C2 basada en conducta observable, oportuna y privada; prevenir desgaste profesional y erradicar pedagogía punitiva.",
            ),
        ],
        nota="El residente R3 modela ética, seguridad obstétrica y razonamiento clínico: enseñar con calma protege primero a la paciente y forma mejores colegas.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b7-bioetica-reproduccion-prenatal",
            "numero": 1,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Bioética en reproducción asistida y diagnóstico prenatal",
            "subtitulo": "Aplicación clínica de los principios bioéticos en técnicas de reproducción asistida, destino de embriones criopreservados, errores de laboratorio (ASRM 2024), selección de sexo, tamizaje con ADN fetal libre, diagnóstico invasivo y reducción multifetal",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Marco clínico-bioético para ginecoobstetras R3 en reproducción asistida y diagnóstico prenatal: consentimiento prospectivo sobre embriones, divulgación de eventos adversos en gametos, asesoría genética no directiva ante aneuploidías y criterios éticos de reducción fetal y objeción de conciencia",
            "preguntaInicial": "Una pareja en protocolo de fertilización in vitro con tres embriones criopreservados solicita, previo a una transferencia, descartar embriones portadores de variante patogénica monogénica y además elegir el sexo fetal por preferencia personal; paralelamente se identifica una falla previa en la trazabilidad de criotubos del laboratorio. ¿Qué principios bioéticos entran en tensión, cuál es la obligación ética de divulgación y cómo documentas la consejería?",
            "resumen": {
                "intro": "El avance acelerado de las técnicas de reproducción asistida (TRA) y del diagnóstico prenatal ha colocado al residente de tercer año de Ginecología y Obstetricia frente a dilemas bioéticos cotidianos que rebasan la competencia técnica pura. Tomar decisiones prudentes exige articular autonomía reproductiva, beneficencia, no maleficencia, justicia distributiva y dignidad humana dentro del marco legal mexicano, evitando tanto el paternalismo autoritario como la complacencia acrítica ante demandas sin respaldo clínico ni consentimiento prospectivo riguroso.",
                "secciones": [
                    {
                        "titulo": "Principialismo bioético aplicado a las técnicas de reproducción asistida",
                        "rotulos": [
                            "Equilibrio entre los cuatro principios",
                            "Consentimiento informado reproductivo reforzado",
                            "Autonomía frente a límites de seguridad",
                            "Objeción de conciencia regulada",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b7-svg-bioetica-tra-prenatal",
                            "Síntesis visual de bioética en reproducción asistida y diagnóstico prenatal: consentimiento prospectivo, divulgación ASRM 2024, no directividad en ADN libre y criterios en reducción selectiva.",
                        ),
                        "puntos": [
                            "En medicina reproductiva los cuatro principios clásicos de Beauchamp y Childress rara vez operan aislados: la autonomía respalda la libertad para fundar una familia, pero se pondera frente a la beneficencia hacia la futura descendencia, la no maleficencia materna (evitar síndrome de hiperestimulación ovárica y embarazo múltiple) y la justicia en el acceso equitativo a tecnologías de alto costo en instituciones públicas.",
                            "El consentimiento informado en TRA debe ser específico, continuo y comprensible, jamás un formato burocrático firmado de prisa. Debe detallar tasas reales de nacido vivo por edad materna, alternativas como adopción o conducta expectante, riesgos de transferencia múltiple, costos acumulativos, posibilidad de cancelación de ciclo y límites del conocimiento científico sobre efectos epigenéticos a largo plazo en la descendencia concebida in vitro.",
                            "Respetar la autonomía reproductiva no obliga al médico a ejecutar intervenciones médicamente fútiles o peligrosas, como transferir tres embriones en una mujer joven con cesárea previa o hipertensión descontrolada. La transferencia de embrión único electivo refleja beneficencia y no maleficencia simultáneas, pues reduce radicalmente prematurez extrema, preeclampsia grave, hemorragia obstétrica y morbimortalidad neonatal sin comprometer la tasa acumulada de embarazo.",
                            "La objeción de conciencia protege la integridad moral individual del médico, pero nunca constituye un derecho absoluto para abandonar o humillar a la paciente. Todo hospital o clínica debe contar con políticas escritas previas, garantizar información veraz y completa, mantener la atención de urgencias obstétricas y asegurar la referencia oportuna y respetuosa a otro profesional dispuesto a brindar el procedimiento legalmente permitido.",
                        ],
                    },
                    {
                        "titulo": "Embriones criopreservados, donación de gametos, reproducción póstuma y errores",
                        "rotulos": [
                            "Estatus moral gradual y acuerdos previos",
                            "Donación de gametos y derecho al origen",
                            "Reproducción póstuma y consentimiento expreso",
                            "Divulgación de errores según ASRM 2024",
                        ],
                        "puntos": [
                            "La criopreservación genera dilemas recurrentes sobre embriones supernumerarios cuando ocurren divorcio, fallecimiento, falta de pago o abandono de contacto. Las directivas anticipadas firmadas antes de iniciar la estimulación reducen conflictos judiciales futuros al especificar si los embriones podrán transferirse, donarse a otras parejas con fines reproductivos, destinarse a investigación con aprobación ética o cesar su criopreservación según normativa aplicable.",
                            "En donación de ovocitos, espermatozoides o embriones, el estándar bioético contemporáneo privilegia la transparencia sobre el secreto familiar absoluto. Aunque la legislación mexicana actual regula aspectos contractuales heterogéneos, debe informarse a los progenitores sobre los beneficios psicológicos de la revelación gradual de orígenes genéticos, el tamizaje estricto de enfermedades hereditarias e infecciosas y la prohibición ética de la explotación comercial de donantes vulnerables.",
                            "La reproducción asistida póstuma mediante recuperación o uso de gametos y embriones fallecidos solo se justifica éticamente cuando existe autorización escrita explícita previa de la persona fallecida, o evidencia clara sin oposición documentada según guías internacionales. El simple deseo verbal previo de formar familia durante la vida no equivale a consentimiento automático, pues involucra identidad, filiación, herencia y bienestar futuro del menor.",
                            "Conforme a la opinión ética de la American Society for Reproductive Medicine (ASRM 2024), todo centro tiene el deber ineludible de divulgar de forma inmediata, honesta y documentada cualquier error clínicamente significativo con gametos o embriones, incluyendo pérdida, daño por falla criogénica o confusión de muestras. Ocultar el evento vulnera la autonomía y confianza; además exige apoyo psicológico, análisis de causa raíz y verificación doble.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el mantenimiento criogénico se detecta pérdida de nitrógeno en un tanque que comprometió seis embriones vitrificados de dos parejas, sin evidencia de transferencia errónea. ¿Cuál es la secuencia ética obligatoria según ASRM 2024?",
                            "respuesta": "Notificar de inmediato a la dirección médica y a las parejas afectadas de manera transparente, empática y objetiva; explicar los hechos confirmados y las incertidumbres sin culpar ni especular; ofrecer asesoría genética y apoyo emocional; documentar en expediente y ejecutar un análisis de causa raíz con acciones preventivas verificables antes de reanudar operaciones.",
                        },
                    },
                    {
                        "titulo": "Prueba genética preimplantacional y selección de sexo",
                        "rotulos": [
                            "Diferencia entre PGT-M, PGT-SR y PGT-A",
                            "Limitaciones clínicas del mosaicismo embrionario",
                            "Selección de sexo médica frente a no médica",
                            "Transferencia de embriones con variantes monogénicas",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-bioetica-futilidad-dilemas",
                            "Aplicación de deliberación bioética estructurada para ponderar futilidad clínica, incertidumbre genética y respeto a la autonomía en decisiones de laboratorio embrionario.",
                        ),
                        "puntos": [
                            "La prueba genética preimplantacional distingue modalidades con distinta solidez ética y clínica: PGT-M detecta trastornos monogénicos graves específicos, PGT-SR identifica reordenamientos cromosómicos estructurales equilibrados en progenitores y PGT-A evalúa aneuploidías numéricas. El residente debe evitar prometer que estas pruebas garantizan un hijo sano, pues subsisten riesgos de falsos negativos, falsos positivos y anomalías congénitas no detectables mediante biopsia de trofoectodermo.",
                            "El hallazgo de mosaicismo embrionario ilustra la incertidumbre científica aplicada a la bioética: un porcentaje relevante de embriones mosaico de bajo grado logra nacidos vivos sanos tras asesoría genética especializada. Descartar sistemáticamente todo embrión con señal intermedia puede privar a la paciente de su única oportunidad biológica de gestación, por lo que las clínicas requieren criterios transparentes de priorización y consentimiento específico informado.",
                            "La selección de sexo tiene justificación médica clara cuando previene enfermedades graves ligadas al cromosoma X sin disponibilidad de PGT-M directo. En cambio, la selección de sexo por motivos no médicos (como equilibrio familiar) continúa siendo éticamente controvertida según ASRM 2022: los centros deben definir y publicar previamente su política institucional y explicar que PGT-A puede revelar incidentalmente el sexo embrionario durante el análisis.",
                            "Cuando una pareja solicita transferir un embrión diagnosticado mediante PGT-M con una variante patogénica grave —por ausencia de embriones euploides sanos o convicciones personales—, surgen tensiones intensas entre autonomía procreativa y deber profesional de no causar daño grave. La deliberación ética clínica sugiere distinguir trastornos incompatibles con la vida o devastadores de condiciones tratables, involucrando comité de bioética y consejería multidisciplinaria documentada.",
                        ],
                    },
                    {
                        "titulo": "Tamizaje prenatal con ADN libre fetal y diagnóstico genético invasivo",
                        "rotulos": [
                            "Tamizaje no equivale a diagnóstico definitivo",
                            "Sesgos por valor predictivo positivo y edad",
                            "Indicaciones de biopsia corial y amniocentesis",
                            "Hallazgos secundarios y consentimiento previo",
                        ],
                        "puntos": [
                            "De acuerdo con ACOG Practice Bulletin 226, el tamizaje mediante ADN fetal libre circulante en sangre materna posee sensibilidad y especificidad excepcionales para trisomía 21, 18 y 13, pero continúa siendo una prueba de tamizaje, nunca diagnóstica. Jamás debe adoptarse una decisión clínica irreversible —incluyendo interrupción del embarazo— basándose únicamente en un resultado de alto riesgo sin confirmación invasiva con cariotipo o microarreglos.",
                            "Uno de los errores éticos más frecuentes en consulta prenatal consiste en omitir el valor predictivo positivo según edad materna y prevalencia basal. Una misma prueba con especificidad mayor al 99 por ciento produce muchos más falsos positivos en una mujer de 22 años que en una de 41 años; además, la fracción fetal baja, el mosaicismo confinado a placenta o un gemelo evanescente alteran sustancialmente la interpretación.",
                            "La confirmación diagnóstica requiere biopsia de vellosidades coriales (usualmente entre 10 y 13+6 semanas) o amniocentesis (habitualmente a partir de 15+0 semanas), explicando de manera honesta que en manos experimentadas el riesgo atribuible de pérdida fetal oscila alrededor de 0.1 a 0.3 por ciento. Debe recordarse inmunoprofilaxis anti-D en pacientes Rh negativas no sensibilizadas tras cualquier procedimiento diagnóstico invasivo.",
                            "Los microarreglos cromosómicos y la secuenciación exómica prenatal amplían la detección de microdeleciones, pero también incrementan variantes de significado incierto y hallazgos incidentales sobre salud adulta de los progenitores. El consentimiento informado previo al estudio debe precisar qué categorías de hallazgos desea conocer la pareja, evitando sobrecarga de ansiedad derivada de información genómica ambigua que carece de pronóstico funcional claro durante la gestación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una primigesta de 24 años obtiene un resultado de alto riesgo para trisomía 18 en ADN fetal libre a las 11 semanas con ecografía de primer trimestre estructuralmente normal y solicita interrupción inmediata. ¿Qué postura ética y clínica corresponde?",
                            "respuesta": "Explicar con empatía que el ADN fetal libre es tamizaje y que en mujeres jóvenes la prevalencia baja reduce considerablemente el valor predictivo positivo; desaconsejar decisiones irreversibles sin confirmación diagnóstica mediante ecografía detallada y amniocentesis o biopsia corial (valorando mosaicismo placentario), ofreciendo consejería genética no directiva y acompañamiento emocional.",
                        },
                    },
                    {
                        "titulo": "Consejería genética no directiva y dilemas ante malformaciones graves",
                        "rotulos": [
                            "Definición de consejería no directiva",
                            "Comunicación compasiva de malas noticias",
                            "Cuidados paliativos perinatales integrales",
                            "Estigma de la discapacidad y justicia social",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Integración de pruebas genómicas, interpretación de variantes y consejería genética no directiva previa y posterior a resultados prenatales de alto impacto.",
                        ),
                        "puntos": [
                            "La consejería genética no directiva busca capacitar a la gestante y su familia para decidir conforme a sus propios valores culturales, morales y religiosos, brindando información clínica precisa, actualizada y equilibrada sin presionar hacia ninguna alternativa. Neutralidad no implica frialdad ni abandono: el médico acompaña emocionalmente, corrige mitos con delicadeza, resume opciones viables y respeta los tiempos razonables que la paciente necesita para procesar la noticia.",
                            "Al comunicar anomalías fetales mayores conviene aplicar protocolos estructurados como SPIKES: asegurar privacidad y compañía elegida, explorar qué comprende la paciente, pedir permiso antes de entregar el hallazgo, emplear lenguaje claro sin jerga ni eufemismos, validar reacciones afectivas inmediatas y cerrar con un plan concreto que incluya subespecialistas, líneas de apoyo y cita próxima en pocos días.",
                            "Ante diagnósticos fetales letales o limitantes de la vida (como anencefalia o trisomía 18 grave), los cuidados paliativos perinatales constituyen una alternativa ética robusta para quienes desean continuar la gestación. Implican planificar un nacimiento respetuoso, minimizar intervenciones invasivas sin beneficio, favorecer vínculo afectivo y fotografías de despedida si la familia lo solicita, y asegurar analgesia y acompañamiento de duelo perinatal.",
                            "El residente debe vigilar sus propios sesgos implícitos sobre la discapacidad para no reducir el valor moral de un ser humano a su genotipo. Presentar únicamente déficits y complicaciones sin mencionar redes de rehabilitación, historias reales de inclusión y apoyos sociales disponibles distorsiona la autonomía; simultáneamente, el Estado y el hospital tienen deberes de justicia para apoyar económicamente a las familias cuidadoras.",
                        ],
                    },
                    {
                        "titulo": "Reducción multifetal, gestación subrogada y marco jurídico mexicano",
                        "rotulos": [
                            "Prevención primaria mediante transferencia única",
                            "Reducción selectiva en gestaciones de alto orden",
                            "Gestación subrogada y vulnerabilidad social",
                            "Normativa sanitaria mexicana y registro ético",
                        ],
                        "puntos": [
                            "La estrategia bioética óptima frente a gestaciones múltiples de alto orden no es la reducción fetal posterior sino la prevención primaria: estimular cuidadosamente la ovulación en baja complejidad y favorecer la transferencia de un solo embrión en fertilización in vitro. ACOG Practice Bulletin 231 subraya que trillizos o más elevan exponencialmente prematurez extrema, preeclampsia, hemorragia posparto, parálisis cerebral y mortalidad perinatal.",
                            "Cuando pese a la prevención ocurre una gestación de alto orden (o una anomalía discordante grave en embarazo múltiple), la reducción multifetal plantea ponderación compleja entre riesgo del procedimiento sobre los embriones restantes y disminución demostrada de morbimortalidad materna y neonatal. La asesoría debe explicar diferencias cruciales entre embarazo dicoriónico y monocoriónico antes de cualquier técnica, respetando confidencialidad y libertad de conciencia.",
                            "La gestación subrogada concentra riesgos éticos de coerción económica, autonomía corporal comprometida y vacío regulatorio sobre filiación y atención obstétrica en caso de complicaciones graves o anomalía fetal. Desde la bioética de la salud pública, resulta inaceptable que un contrato restrinja decisiones clínicas vitales de la gestante sobre su propio cuerpo, como elección de vía de nacimiento o aceptación de transfusión.",
                            "En México no existe aún una ley federal unificada de reproducción asistida; los códigos civiles estatales, la Ley General de Salud y las normas de consentimiento informado rigen de manera heterogénea temas como subrogación, criopreservación e interrupción legal del embarazo según entidad federativa. Ante cualquier caso complejo, el residente R3 debe consultar al comité hospitalario de bioética, al departamento jurídico institucional y documentar exhaustivamente cada sesión.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente acude con gestación triple espontánea dicoriónica-triamniótica de 11 semanas solicitando conocer riesgos frente a reducción embrionaria a gemelar. ¿Qué elementos éticos y clínicos debes incluir sin sesgar su decisión?",
                            "respuesta": "Informar cifras objetivas de prematurez, preeclampsia, restricción de crecimiento y pérdida total atribuible al procedimiento, comparar los desenlaces de embarazo triple frente a gemelar, verificar corionicidad exacta, explorar sus valores y red de apoyo sin presionar hacia reducir o continuar, ofrecer referencia oportuna a medicina materno-fetal y documentar la consejería compartida.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz bioética operativa en reproducción asistida y diagnóstico prenatal",
                    "columnas": ["Escenario clínico", "Principios en tensión", "Acción estándar R3", "Error ético frecuente"],
                    "filas": [
                        ["ADN fetal libre de alto riesgo", "Autonomía vs no maleficencia", "Explicar VPP y confirmar con biopsia corial o amniocentesis", "Indicar conducta irreversible sin prueba diagnóstica"],
                        ["Pérdida/confusión de embriones", "Justicia y veracidad vs temor legal", "Divulgación inmediata honesta (ASRM 2024) y análisis raíz", "Ocultar o minimizar el evento adverso"],
                        ["Selección de sexo no médica", "Autonomía procreativa vs equidad", "Aplicar política institucional escrita y consentimiento PGT-A", "Improvisar criterios personales sin transparencia"],
                        ["Anomalía fetal grave/letal", "Beneficencia vs pluralismo moral", "Consejería no directiva y opción de paliativos perinatales", "Imponer sesgos propios sobre discapacidad"],
                        ["Gestación de alto orden", "Beneficencia global vs daño directo", "Prevenir con embrión único; asesorar riesgo-beneficio objetivo", "Omitir corionicidad o presionar la decisión"],
                    ],
                },
                "banderas_rojas": [
                    "Tomar decisiones irreversibles sobre el embarazo basándose exclusivamente en tamizaje con ADN fetal libre sin confirmación diagnóstica invasiva.",
                    "Ocultar o retrasar la divulgación a las parejas tras errores de trazabilidad, daño criogénico o confusión de gametos y embriones.",
                    "Ejercer objeción de conciencia negando información veraz, referencia oportuna o atención obstétrica de urgencia.",
                    "Permitir contratos de reproducción asistida o gestación subrogada que pretendan coartar decisiones médicas vitales de la gestante sobre su cuerpo.",
                    "Transferir múltiples embriones de forma rutinaria sin discutir riesgos prevenibles de prematurez extrema y morbilidad materna grave.",
                ],
                "perlas": [
                    "El consentimiento informado en reproducción asistida debe firmarse prospectivamente e incluir destino explícito de embriones ante divorcio, fallecimiento o abandono de contacto.",
                    "Según ASRM 2024, la divulgación honesta, rápida y documentada de errores con gametos o embriones es un deber ético absoluto, no una opción discrecional.",
                    "La prueba de ADN fetal libre es tamizaje de alta precisión, pero nunca reemplaza cariotipo o microarreglos mediante muestra invasiva antes de decisiones definitivas.",
                    "El valor predictivo positivo del tamizaje cromosómico cae notablemente en gestantes jóvenes; comunicar solo sensibilidad y especificidad induce errores decisionales graves.",
                    "La consejería genética no directiva presenta tanto opciones de manejo como apoyos reales disponibles, incluyendo cuidados paliativos perinatales ante anomalías letales.",
                    "La mejor ética frente a los embarazos de alto orden comienza antes de la implantación mediante transferencia electiva de un solo embrión y estimulación ovárica controlada.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el Bloque 7 de R3 entrando al terreno donde la técnica y los valores morales se encuentran todos los días: bioética en reproducción asistida y diagnóstico prenatal. Hoy aprenderemos a deliberar con rigor, documentar consentimientos blindados y sostener conversaciones difíciles con empatía y precisión.",
                "puentes": [
                    "Primero revisaremos cómo aterrizar autonomía, beneficencia, no maleficencia y justicia en decisiones concretas de fertilización in vitro y objeción de conciencia.",
                    "Después analizaremos el destino de embriones criopreservados, donación, reproducción póstuma y la obligación ASRM 2024 de divulgar errores de laboratorio.",
                    "Enseguida distinguiremos PGT-M, PGT-SR y PGT-A, abordando el dilema del mosaicismo y la controversia de la selección de sexo no médica.",
                    "Luego evitaremos uno de los fallos más frecuentes en medicina fetal: confundir el tamizaje con ADN libre con un diagnóstico definitivo sin valorar valor predictivo positivo.",
                    "A continuación veremos cómo conducir consejería genética no directiva, comunicar malas noticias y ofrecer cuidados paliativos perinatales sin sesgos sobre discapacidad.",
                    "Cerraremos con reducción multifetal, riesgos éticos de gestación subrogada y la heterogeneidad normativa mexicana que exige respaldo del comité de bioética.",
                ],
                "cierre": "Recuerda esta regla de oro: en reproducción asistida y diagnóstico prenatal, un consentimiento escrito claro antes del procedimiento y una divulgación honesta cuando algo sale mal protegen tanto a la familia como la integridad profesional del equipo.",
            },
            "tarjetas": [
                card("En bioética de TRA, ¿qué cuatro elementos mínimos debe incluir el consentimiento prospectivo sobre embriones criopreservados?", "Destino explícito en caso de divorcio, fallecimiento de uno o ambos progenitores, falta de contacto o abandono, e indicación de si se autoriza donación reproductiva, investigación ética o cese de criopreservación."),
                card("Según ASRM 2024, ¿cuál es el deber ético inmediato ante pérdida o confusión de gametos o embriones?", "Divulgación transparente, pronta, empática y documentada a las personas afectadas, seguida de apoyo emocional, asesoría genética y análisis sistémico de causa raíz con medidas correctivas."),
                card("¿Qué requisito ético esencial exige la reproducción asistida póstuma según consenso internacional?", "Autorización escrita previa y explícita de la persona fallecida (o ausencia comprobada de objeción según política escrita institucional); el mero deseo verbal de tener hijos en vida no equivale a consentimiento."),
                card("¿Qué diferencia funcional separa a PGT-M, PGT-SR y PGT-A en fertilización in vitro?", "PGT-M busca variantes monogénicas específicas graves; PGT-SR detecta reordenamientos estructurales equilibrados parentales; PGT-A evalúa aneuploidías numéricas cromosómicas sin descartar enfermedades monogénicas ni anomalías estructurales."),
                card("¿Por qué el mosaicismo embrionario de bajo grado exige consentimiento específico y no descarte automático?", "Porque parte de estos embriones puede dar lugar a nacidos vivos sanos; descartarlos sin discusión ni priorización clara podría privar a la paciente de su única oportunidad biológica de gestación."),
                card("¿Qué postura sostiene ASRM 2022 sobre la selección de sexo por motivos no médicos mediante PGT?", "Sigue siendo éticamente controvertida; las clínicas deben publicar una política transparente previa y advertir durante el consentimiento que PGT-A revela incidentalmente el sexo embrionario."),
                card("¿Por qué el ADN fetal libre de alto riesgo nunca autoriza decisiones irreversibles por sí solo (ACOG PB 226)?", "Porque es una prueba de tamizaje sujeta a falsos positivos (mosaicismo placentario, gemelo evanescente, prevalencia baja en jóvenes); exige confirmación invasiva por biopsia corial o amniocentesis."),
                card("¿Qué cifra aproximada de pérdida atribuible se informa para amniocentesis y biopsia corial en centros expertos?", "Aproximadamente 0.1 a 0.3 %, además de recordar la profilaxis con inmunoglobulina anti-D en gestantes Rh negativas no sensibilizadas tras el procedimiento."),
                card("¿Cuál es la diferencia ética entre objeción de conciencia legítima y abandono clínico en ginecoobstetricia?", "La objeción individual protege la moral del médico pero jamás exime de informar con veracidad, atender urgencias obstétricas ni referir oportunamente a un profesional que garantice el servicio legal."),
                card("¿Qué principio bioético se vulnera al omitir cuidados paliativos perinatales ante una trisomía letal?", "Se vulneran autonomía y beneficencia integral: las familias que deciden continuar requieren plan de nacimiento respetuoso, confort neonatal sin futilidad y acompañamiento compasivo del duelo."),
                card("¿Cuál es la intervención bioética primaria más eficaz para evitar gestaciones múltiples de alto orden en TRA?", "La prevención primaria mediante estimulación ovárica cuidadosa y transferencia electiva de un solo embrión, en lugar de depender de la reducción multifetal posterior."),
                card("¿Qué tres instancias debe consultar el R3 en México ante conflictos complejos de gestación subrogada o filiación?", "Comité hospitalario de bioética, área jurídica institucional y revisión de la legislación civil estatal aplicable junto con la Ley General de Salud vigente."),
            ],
            "preguntas": [
                preg(1, "En un laboratorio de reproducción asistida ocurre una descongelación accidental que destruye cuatro embriones criopreservados de una pareja antes de la transferencia. De acuerdo con ASRM 2024, ¿cuál es la conducta ética correcta?", [
                    ("Informar inmediatamente a la pareja con transparencia, empatía y hechos confirmados, ofrecer apoyo y realizar análisis de causa raíz.", True, "ASRM 2024 establece la obligación ética estricta de divulgar pronta y honestamente los errores con gametos o embriones, además de apoyar a los afectados y corregir fallas sistémicas."),
                    ("Esperar al siguiente ciclo de estimulación gratuito antes de mencionar el incidente para evitar angustia innecesaria.", False, "Ocultar o diferir la divulgación viola la autonomía y destruye la confianza clínica; el daño emocional se agrava al perder credibilidad."),
                    ("Atribuir la pérdida en el expediente a viabilidad embrionaria subóptima sin involucrar al área de calidad.", False, "Falsificar o maquillar la causa constituye una falta ética y legal grave que impide prevenir nuevos eventos adversos."),
                    ("Solicitar que el departamento jurídico se comunique primero con la pareja para bloquear todo contacto médico directo.", False, "Aunque se notifique a la institución, la comunicación clínica empática y honesta corresponde directamente al equipo médico."),
                ]),
                preg(2, "Una mujer de 23 años recibe resultado de alto riesgo para trisomía 18 en prueba de ADN fetal libre a las 11+3 semanas con ultrasonido sin marcadores estructurales evidentes. ¿Cuál es la conducta clínica y ética adecuada?", [
                    ("Indicar interrupción inmediata porque la sensibilidad del ADN fetal libre supera el 95 por ciento.", False, "Confunde tamizaje con diagnóstico; en pacientes jóvenes el valor predictivo positivo puede ser sorprendentemente bajo."),
                    ("Explicar que es una prueba de tamizaje, contextualizar el valor predictivo positivo y ofrecer diagnóstico invasivo confirmatorio con consejería no directiva.", True, "Según ACOG PB 226, ninguna decisión irreversible debe basarse solo en ADN fetal libre; requiere confirmación por biopsia corial o amniocentesis."),
                    ("Repetir la misma prueba de ADN fetal libre tres veces hasta obtener un resultado negativo tranquilizador.", False, "Repetir el tamizaje no resuelve discordancias ni descarta mosaicismo confinado a placenta; retrasa la confirmación real."),
                    ("Descartar por completo el resultado porque el ultrasonido temprano no mostró defectos mayores.", False, "Algunos hallazgos estructurales evolucionan después; tampoco debe descartarse sin valoración especializada y estudio diagnóstico."),
                ]),
                preg(3, "Una pareja solicita fertilización in vitro con PGT-A únicamente para elegir embrión femenino por preferencia de equilibrio familiar, sin antecedentes de enfermedades ligadas al sexo. Según la opinión ética de ASRM 2022, ¿qué principio operativo guía al centro?", [
                    ("La clínica está obligada éticamente a conceder la selección de sexo en todos los casos bajo el principio absoluto de autonomía.", False, "ASRM 2022 afirma explícitamente que el profesional no tiene obligación ética de ofrecer ni de rechazar selección no médica."),
                    ("La práctica debe prohibirse penalmente por ser idéntica a la selección embrionaria para trastornos monogénicos graves.", False, "Son escenarios éticamente distintos; PGT-M previene enfermedades severas y goza de consenso favorable amplio."),
                    ("La clínica debe contar con una política institucional clara, escrita y publicada previamente, con consentimiento explícito sobre revelación incidental del sexo.", True, "ASRM 2022 destaca la controversia ética y recomienda transparencia mediante políticas institucionales previas y consentimiento informado en ciclos con PGT-A."),
                    ("Debe ocultarse siempre el sexo cromosómico en el laboratorio aunque la paciente solicite conocer los hallazgos de PGT-A.", False, "Si la política clínica permite informarlo, el manejo debe pactarse con anticipación mediante consentimiento informado, no con ocultamiento arbitrario."),
                ]),
                preg(4, "Una mujer solicita atención para un procedimiento legalmente permitido en su entidad, pero el residente asignado sostiene objeción de conciencia. ¿Qué acción cumple simultáneamente con la libertad moral y la seguridad de la paciente?", [
                    ("Negar información sobre alternativas disponibles para no facilitar un acto contrario a sus convicciones.", False, "Omitir información veraz vulnera el consentimiento informado y constituye abandono terapéutico."),
                    ("Realizar una reprimenda ética a la paciente y pedirle que busque ayuda por su cuenta en otra ciudad.", False, "La coerción y el maltrato son éticamente inadmisibles; la objeción jamás permite estigmatizar."),
                    ("Atenderla solo si firma una renuncia de responsabilidad sobre posibles complicaciones médicas urgentes.", False, "Los derechos en urgencias obstétricas son irrenunciables y no admiten condicionamiento moral ni legal."),
                    ("Comunicar su objeción con respeto, asegurar estabilización si hay urgencia y referir de inmediato a un colega no objetor que garantice continuidad.", True, "La objeción de conciencia legítima protege al individuo sin perjudicar, retrasar ni abandonar a la paciente."),
                ]),
                preg(5, "Un matrimonio fallece en un accidente; el esposo muere primero dejando esperma criopreservado sin directiva escrita sobre uso póstumo, pero la familia comenta que él 'quería ser papá algún día'. ¿Qué evalúa la ética reproductiva?", [
                    ("El deseo verbal general de formar una familia equivale automáticamente a consentimiento informado para reproducción póstuma.", False, "La intención general en vida no autoriza por sí sola procreación tras la muerte ni resuelve implicaciones de filiación y bienestar infantil."),
                    ("Las clínicas están obligadas a utilizar gametos criopreservados siempre que la pareja superviviente pague el almacenamiento.", False, "El contrato financiero no sustituye el consentimiento bioético ni obliga al centro sin política institucional."),
                    ("Se prefiere autorización escrita previa explícita; en ausencia de ella la clínica debe aplicar política escrita evaluando evidencia fehaciente y ausencia de oposición.", True, "El estándar ético privilegia directivas escritas anticipadas y exige protocolos institucionales rigurosos que protejan la autonomía y al futuro menor."),
                    ("La decisión corresponde exclusivamente al laboratorio de embriología sin intervención de bioética ni asesoría jurídica.", False, "Los casos póstumos sin consentimiento explícito exigen evaluación interdisciplinaria con comité de bioética y área jurídica."),
                ]),
                preg(6, "¿Cuál afirmación describe correctamente la consejería genética no directiva frente al diagnóstico prenatal de una trisomía 18?", [
                    ("Presentar información precisa y equilibrada, validar emociones, ofrecer tanto interrupción donde sea legal como cuidados paliativos perinatales sin presionar.", True, "La no directividad promueve decisiones congruentes con los valores de la familia mediante información completa y acompañamiento compasivo."),
                    ("Omitir la opción de cuidados paliativos perinatales para no generar falsas esperanzas sobre la sobrevida.", False, "Los cuidados paliativos perinatales son una alternativa ética valiosa que brinda dignidad y confort a quienes deciden continuar."),
                    ("Indicar de forma firme que lo más responsable para evitar sufrimiento familiar es interrumpir la gestación.", False, "Esa directiva refleja paternalismo y sesgo sobre el valor vital, socavando la autonomía reproductiva."),
                    ("Entregar el reporte escrito por mensajería instantánea para que la pareja decida sin influencia médica.", False, "No directividad no significa abandono emocional ni comunicación impersonal de noticias devastadoras."),
                ]),
                preg(7, "En una gestación múltiple de alto orden secundaria a estimulación ovárica excesiva, ¿qué factor técnico debe confirmarse antes de asesorar una reducción multifetal (ACOG PB 231)?", [
                    ("El sexo cromosómico de cada embrión para priorizar equidad familiar.", False, "La selección médica de riesgo se basa en viabilidad, accesibilidad y corionicidad, no en preferencias de sexo."),
                    ("La corionicidad exacta, pues las gestaciones monocoriónicas presentan anastomosis vasculares que impiden técnicas habituales con cloruro de potasio.", True, "Diferenciar sacos dicoriónicos de monocoriónicos es esencial para seguridad fetal y selección técnica adecuada."),
                    ("La determinación sérica de progesterona materna en ayuno por tres días consecutivos.", False, "No define seguridad anatómica ni pronóstico del procedimiento de reducción."),
                    ("La antigüedad de la licencia sanitaria del banco de esperma aunque haya sido concepción natural.", False, "Es irrelevante para evaluar el riesgo obstétrico o la técnica de reducción multifetal."),
                ]),
                preg(8, "¿Qué riesgo bioético principal se deriva de incluir secuenciación exómica o microarreglos cromosómicos prenatales sin consentimiento específico sobre hallazgos incidentales?", [
                    ("Disminución irreversible de la fracción fetal circulante en plasma materno.", False, "Las pruebas sobre muestra amniótica o corial no alteran la fracción fetal."),
                    ("Pérdida de validez del ultrasonido morfológico de segundo trimestre.", False, "La ecografía estructural sigue siendo indispensable y complementaria."),
                    ("Generación de variantes de significado incierto y hallazgos parentales inesperados que inducen ansiedad y decisiones precipitadas.", True, "El consentimiento previo debe aclarar qué categorías de variantes inciertas o de aparición adulta desea recibir la pareja."),
                    ("Aumento comprobado de incompatibilidad Rh independientemente del grupo sanguíneo materno.", False, "El riesgo de aloinmunización depende del procedimiento invasivo y del estado Rh materno, no de la plataforma genómica."),
                ]),
            ],
            "caso": {
                "titulo": "Dilema de ADN libre discordante, trazabilidad en TRA y solicitud urgente",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude una pareja de 29 años que concibió mediante fertilización in vitro con transferencia de embrión único. A las 11+2 semanas un tamizaje con ADN fetal libre reporta alto riesgo para trisomía 13. La pareja está devastada y solicita programar interrupción esta misma semana; además preguntan si el laboratorio pudo haber cometido un error al etiquetar la muestra embrionaria. ¿Cuál es el primer paso clínico-ético correcto?",
                        "opciones": [
                            {"t": "Confirmar que el ADN fetal libre es tamizaje, evaluar con ecografía detallada, ofrecer diagnóstico invasivo y revisar trazabilidad del laboratorio con transparencia.", "ok": True, "ir": "n2", "fb": "Excelente enfoque integral: evita decisiones irreversibles sin confirmación diagnóstica y aborda con veracidad la duda sobre trazabilidad embrionaria."},
                            {"t": "Autorizar el procedimiento de interrupción esta semana para aliviar la ansiedad de la pareja dado el alto riesgo del reporte.", "ok": False, "ir": "n1", "fb": "Incorrecto: ACOG PB 226 prohíbe tomar decisiones irreversibles basadas únicamente en ADN fetal libre sin confirmación invasiva."},
                            {"t": "Descartar de inmediato cualquier posible error de laboratorio sin revisar registros para proteger el prestigio del centro.", "ok": False, "ir": "n1", "fb": "Incorrecto: ASRM 2024 exige transparencia y verificación objetiva ante cualquier sospecha de incidente en trazabilidad."},
                        ],
                    },
                    "n2": {
                        "texto": "La ecografía de primer trimestre no muestra holoprosencefalia ni polidactilia, y la auditoría interna confirma trazabilidad íntegra del embrión. La pareja duda entre biopsia corial inmediata a las 12 semanas o esperar amniocentesis a las 15+3 semanas, temiendo pérdida fetal. ¿Cómo conduces la consejería?",
                        "opciones": [
                            {"t": "Les indicas que no hagan ninguna prueba invasiva porque si la ecografía temprana se ve bien es imposible que exista trisomía 13.", "ok": False, "ir": "n2", "fb": "Incorrecto: una ecografía normal reduce probabilidad pero no descarta completamente aneuploidía ni guía el diagnóstico definitivo."},
                            {"t": "Explicas riesgos reales (~0.1–0.3 %), ventajas de biopsia corial vs amniocentesis (mosaicismo placentario) y acompañas su decisión no directiva incluyendo profilaxis anti-D si procede.", "ok": True, "ir": "n3", "fb": "Correcto: equilibras exactitud diagnóstica, riesgos reales y valores parentales respetando la autonomía informada."},
                            {"t": "Decides por ellos realizar biopsia corial hoy mismo sin discutir mosaicismo placentario para terminar el tema rápidamente.", "ok": False, "ir": "n2", "fb": "Incorrecto: la toma de decisiones paternalista viola la autonomía y omite limitaciones clave de la biopsia corial frente a amniocentesis."},
                        ],
                    },
                    "n3": {
                        "texto": "La pareja opta por amniocentesis a las 15+3 semanas y lamentablemente el cariotipo confirma trisomía 13 fetal completa. Ahora preguntan si deben sentir culpa por haber recurrido a fertilización in vitro y qué opciones de acompañamiento existen según sus valores morales. ¿Cuál es el cierre bioético adecuado?",
                        "opciones": [
                            {"t": "Señalar que la reproducción asistida siempre conlleva un castigo biológico y derivar sin seguimiento al área administrativa.", "ok": False, "ir": "n3", "fb": "Incorrecto: estigmatiza, culpabiliza sin sustento y constituye abandono emocional inaceptable."},
                            {"t": "Insistir en una única conducta moralmente correcta para todos los pacientes con trisomía 13 sin explorar sus creencias.", "ok": False, "ir": "n3", "fb": "Incorrecto: impone los valores del médico y anula el respeto al pluralismo moral de la pareja."},
                            {"t": "Validar el duelo sin culpabilización, explicar la naturaleza biológica de la aneuploidía y presentar opciones con empatía: interrupción conforme a marco legal o cuidados paliativos perinatales con apoyo psicológico.", "ok": True, "ir": "fin", "fb": "Impecable cierre compasivo y ético: protege la dignidad de la familia, ofrece alternativas completas y asegura continuidad de acompañamiento."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Aplicaste principialismo bioético, verificación objetiva de trazabilidad (ASRM 2024), diferenciación rigurosa entre tamizaje con ADN libre y confirmación invasiva (ACOG PB 226) y consejería genética no directiva con cuidados paliativos perinatales como opción digna.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASRM Ethics Committee — Disclosure of medical errors and untoward events involving gametes and embryos", "anio": 2024, "url": "https://doi.org/10.1016/j.fertnstert.2024.06.006"},
                {"nombre": "ASRM Ethics Committee — Use of reproductive technology for sex selection for nonmedical reasons", "anio": 2022, "url": "https://doi.org/10.1016/j.fertnstert.2021.12.024"},
                {"nombre": "ACOG Practice Bulletin No. 226 — Screening for Fetal Chromosomal Abnormalities", "anio": 2020, "url": "https://doi.org/10.1097/AOG.0000000000004084"},
                {"nombre": "ACOG Practice Bulletin No. 231 — Multifetal Gestations: Twin, Triplet, and Higher-Order Multifetal Pregnancies", "anio": 2021, "url": "https://doi.org/10.1097/AOG.0000000000004397"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b7-salud-sexual-diversidad-inclusiva",
            "numero": 2,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Salud sexual, diversidad de género y atención ginecológica inclusiva",
            "subtitulo": "Competencia clínica afirmativa y basada en evidencia (WPATH SOC 8, ACOG CO 823, Endocrine Society 2017): inventario anatómico, atención trauma-informada, terapia hormonal de afirmación de género, anticoncepción segura (la testosterona NO es anticonceptivo eficaz), tamizaje oncológico y prevención de ITS",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo integral de ginecología inclusiva y diversidad de género para R3: entorno clínico afirmativo, historia sexual no binaria, exploración pélvica trauma-informada, anticoncepción en personas transmasculinas usuarias de testosterona, tamizaje cervicouterino con autotoma de VPH y vigilancia de terapia hormonal",
            "preguntaInicial": "Acude a consulta ginecológica un hombre transgénero de 27 años bajo tratamiento con testosterona intramuscular desde hace dos años, con cérvix y útero intactos, que refiere pareja sexual con pene, amenorrea y ausencia de tamizaje cervicouterino por experiencias previas de maltrato; cree que la testosterona lo protege contra el embarazo. ¿Cómo conduces una entrevista afirmativa, qué consejería anticonceptiva urgente otorgas y cómo realizas el tamizaje de cáncer cervicouterino e ITS?",
            "resumen": {
                "intro": "Brindar atención ginecológica y obstétrica de excelencia exige superar suposiciones heteronormativas y binarias que históricamente han alejado a personas lesbianas, bisexuales, transgénero, no binarias e intersexuales de los servicios de salud. Para el residente R3, la medicina inclusiva no es solo cortesía verbal: impacta directamente en la detección oportuna de cáncer cervicouterino y de mama, la prevención de embarazos no intencionados bajo terapia con andrógenos, el control de infecciones de transmisión sexual (ITS) y la reducción de violencia médica y disparidades en salud pública en México.",
                "secciones": [
                    {
                        "titulo": "Lenguaje inclusivo, entorno seguro e inventario anatómico centrado en la persona",
                        "rotulos": [
                            "Nombre elegido, pronombres y respeto básico",
                            "Conceptos de sexo, género y orientación",
                            "Inventario de órganos presentes en expediente",
                            "Exploración pélvica con enfoque trauma-informado",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b7-svg-atencion-inclusiva",
                            "Resumen práctico de atención ginecológica inclusiva: trato afirmativo, aclaración de que la testosterona no es anticonceptivo eficaz, tamizaje guiado por anatomía con autotoma VPH y seguridad en terapia hormonal e ITS.",
                        ),
                        "puntos": [
                            "En coherencia con ACOG Committee Opinion 823 y WPATH SOC 8, la consulta inicia en privado preguntando nombre elegido, pronombres y términos preferidos para referirse a sus genitales. Usar consistentemente esos datos —y disculparse brevemente ante un error— reduce ansiedad y disforia.",
                            "Diferenciar sexo asignado al nacer, identidad de género, expresión de género y orientación sexual evita inferencias erróneas sobre conductas o riesgo reproductivo. Asumir que toda persona con vulva es heterosexual o que toda lesbiana carece de riesgo de ITS o embarazo invisibiliza necesidades clínicas reales.",
                            "El expediente debe registrar un inventario anatómico actualizado independientemente del género legal o apariencia: presencia de cérvix, útero, ovarios, trompas, próstata, tejido mamario y cirugías de afirmación. Ese inventario determina objetivamente qué tamizajes preventivos, estudios hormonales e imagen corresponden.",
                            "La exploración pélvica aplica principios trauma-informados: explicar cada paso antes de tocar, pedir permiso continuo, ofrecer acompañante, evitar exposición innecesaria, usar espéculo estrecho con lubricante tibio, permitir pausar al instante y considerar autotoma cuando proceda.",
                        ],
                    },
                    {
                        "titulo": "Anticoncepción, fertilidad y atención prenatal en personas transmasculinas y no binarias",
                        "rotulos": [
                            "La testosterona NO evita el embarazo",
                            "Opciones anticonceptivas compatibles con andrógenos",
                            "Suspensión de testosterona y cuidado prenatal",
                            "Preservación de fertilidad antes de hormonas",
                        ],
                        "puntos": [
                            "La testosterona NO es un método anticonceptivo eficaz, incluso tras meses o años de amenorrea. La ovulación puede persistir de forma impredecible en personas con útero y ovarios; siempre descarta embarazo ante síntomas y ofrece anticoncepción efectiva independientemente de la duración hormonal.",
                            "Opciones compatibles con testosterona incluyen DIU de cobre o levonorgestrel (además reduce sangrado residual), implante de etonogestrel, medroxiprogesterona de depósito, progestina sola y barrera. Con estrógenos combinados evalúa riesgo trombótico y preferencias frente a efectos feminizantes.",
                            "Si un hombre trans o persona no binaria confirma embarazo, suspende la testosterona de inmediato por teratogenicidad y virilización fetal XX. El control prenatal exige lenguaje inclusivo, ajuste farmacológico (AAS 150 mg/noche sem 12–36 si alto riesgo según GPC-IMSS-028-22; evitar AINEs desde sem 20 por FDA 2020) y apoyo psicológico.",
                            "Según WPATH SOC 8 y Endocrine Society 2017, ofrece consejería de preservación de fertilidad (criopreservación de ovocitos o embriones) antes de hormonas o cirugías irreversibles, sin volverla requisito ni barrera paternalista que retrase cuidados afirmativos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre trans de 25 años en terapia con testosterona refiere náuseas matutinas, amenorrea de 14 meses y contacto sexual vaginal sin preservativo hace cinco semanas. Afirma estar seguro de que no puede embarazarse. ¿Qué haces primero?",
                            "respuesta": "Aclarar con empatía que la testosterona NO es un método anticonceptivo eficaz porque la ovulación puede ocurrir pese a la amenorrea; solicitar de inmediato una prueba de embarazo en orina o sangre (beta-hCG), suspender temporalmente la testosterona si resulta positiva y ofrecer opciones respetuosas de continuación prenatal segura o interrupción conforme al marco legal vigente, además de planear anticoncepción posterior.",
                        },
                    },
                    {
                        "titulo": "Terapia hormonal de afirmación de género: supervisión, riesgos y colaboración",
                        "rotulos": [
                            "Monitorización clínica de terapia con testosterona",
                            "Seguridad cardiovascular y trombótica de estrógenos",
                            "Interacciones y vigilancia de laboratorio",
                            "Diagnóstico diferencial de sangrado uterino",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-equidad-genero-helsinki",
                            "Integración de principios de equidad de género, derechos humanos y respeto ético en la prescripción y vigilancia colaborativa de terapia hormonal afirmativa.",
                        ),
                        "puntos": [
                            "Conocer la vigilancia básica de estas terapias (Endocrine Society 2017) evita suspensiones arbitrarias. Con testosterona se monitorizan testosterona total, hematocrito (riesgo de eritrocitosis >50–54 %), lípidos, presión arterial y enzimas hepáticas, ajustando dosis o vía ante elevaciones.",
                            "En mujeres transgénero bajo estrógenos preocupa el tromboembolismo venoso, sobre todo con etinilestradiol oral (desaconsejado), tabaquismo, edad >40 años o trombosis previa. Se prefiere 17-beta-estradiol transdérmico, oral o parenteral fisiológico, más espironolactona o análogos de GnRH vigilando potasio y función renal.",
                            "Aunque muchos regímenes hormonales de afirmación no provocan daño hepático significativo, deben revisarse siempre interacciones con fármacos antirretrovirales, anticonvulsivantes inductores enzimáticos o medicamentos antituberculosos para evitar tanto infradosificación hormonal como efectos adversos. El médico no debe retirar abruptamente las hormonas por temor infundado ni durante hospitalizaciones menores sin riesgo trombótico alto; ante cirugía mayor programada se individualiza suspensión temporal o tromboprofilaxis mecánica y farmacológica.",
                            "El sangrado uterino inesperado tras más de seis a doce meses de amenorrea inducida por testosterona nunca se atribuye automáticamente al tratamiento hormonal. Exige descartar embarazo primero, verificar adherencia o cambios de dosis, evaluar atrofia endometrial o vaginal mediante ultrasonido transvaginal o abdominal según confort y aplicar el esquema etiológico habitual (pólipos, miomas, hiperplasia endometrial o neoplasia), indicando biopsia endometrial si existen factores de riesgo o persistencia.",
                        ],
                    },
                    {
                        "titulo": "Tamizaje de cáncer cervicouterino, de mama y cuidados post-cirugía afirmativa",
                        "rotulos": [
                            "Cribado guiado por presencia de cérvix",
                            "Autotoma de VPH para reducir disforia",
                            "Tamizaje mamario y pélvico tras cirugías",
                            "Manejo de atrofia vaginal bajo andrógenos",
                        ],
                        "puntos": [
                            "Las guías de la OMS 2021 y ACOG CO 823 establecen una regla clara: toda persona que conserve cérvix uterino —incluidos hombres trans y personas no binarias— requiere tamizaje de cáncer cervicouterino con la misma periodicidad que mujeres cisgénero según edad y estado inmunológico. La testosterona no elimina el riesgo oncológico por virus del papiloma humano (VPH); por el contrario, la atrofia epitelial androgénica eleva la tasa de citologías insatisfactorias hasta diez veces.",
                            "La prueba primaria de detección de ADN de VPH de alto riesgo con modalidad de autotoma vaginal (respaldada por la OMS 2021) representa una intervención transformadora de equidad clínica: reduce la disforia, el dolor asociado al espéculo y el rezago de tamizaje manteniendo sensibilidad diagnóstica excelente. Si el resultado de autotoma resulta positivo, se explica con sensibilidad la necesidad de colposcopia o seguimiento adicional, ofreciendo apoyo para minimizar molestia.",
                            "Tras mastectomía de afirmación de género queda escaso tejido mamario residual, por lo que no suele requerirse mamografía rutinaria aunque persiste indicación de exploración clínica dirigida ante masas palpables o alto riesgo hereditario (BRCA). En mujeres trans mayores de 50 años con al menos cinco años de terapia estrogénica se recomienda tamizaje mamario periódico conforme a guías preventivas; quienes tienen vaginoplastía sin cérvix no requieren tamizaje cervical, pero sí vigilancia dermatológica y funcional de la neovagina.",
                            "La deficiencia estrogénica local asociada a testosterona suele generar atrofia vulvovaginal, dispareunia, fisuras mucosas y sangrado postcoital, lo que también incrementa vulnerabilidad a microtrauma e ITS. El uso de estradiol vaginal en dosis bajas (crema, tabletas o anillo) y lubricantes a base de agua o silicona alivia los síntomas con absorción sistémica mínima, sin revertir los cambios masculinizantes ni modificar significativamente la concentración sérica de testosterona.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre trans de 34 años con cérvix intacto bajo testosterona refiere dolor intenso en una toma previa de Papanicolaou y lleva seis años sin tamizaje. ¿Qué estrategia preventiva mejora adherencia y precisión?",
                            "respuesta": "Ofrecer autotoma vaginal para detección molecular de VPH de alto riesgo (OMS 2021) como primera alternativa respetuosa; si se requiere especuloscopía, explicar previamente cada paso, aplicar estradiol tópico por días previos ante atrofia severa si lo desea, usar espéculo estrecho lubricado tibio y validar en todo momento su control sobre la exploración.",
                        },
                    },
                    {
                        "titulo": "Salud sexual positiva, tamizaje de ITS, PrEP y prevención de violencia",
                        "rotulos": [
                            "Historia sexual por prácticas y sitios",
                            "Tamizaje con NAAT y profilaxis VIH",
                            "Salud sexual en mujeres que tienen sexo con mujeres",
                            "Cribado universal de violencia y discriminación",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Enfoque preventivo integral sobre determinantes sociales, vacunación contra VPH, cribado de ITS por sitios anatómicos y reducción de inequidades en salud sexual.",
                        ),
                        "puntos": [
                            "Una historia clínica sexual basada en el modelo de las cinco P (parejas, prácticas, protección contra ITS, pasado de ITS y prevención de embarazo) se enfoca en conductas reales y sitios anatómicos expuestos, nunca en etiquetas de identidad. Preguntar de forma neutra si la persona tiene contacto oral, vaginal o anal —receptivo o insertivo— permite seleccionar pruebas diagnósticas precisas sin generar vergüenza ni omisiones peligrosas.",
                            "Las pruebas de amplificación de ácidos nucleicos (NAAT) para clamidia y gonorrea deben obtenerse de cada sitio expuesto (orofaringe, recto y orina o endocérvix), acompañadas de tamizaje periódico de sífilis y VIH según riesgo individual. Debe ofrecerse de forma activa vacunación contra VPH (esquema vigente hasta los 26 años y decisión compartida hasta los 45), hepatitis A y B, así como profilaxis preexposición (PrEP) y posexposición (PEP) para VIH cuando corresponda.",
                            "Existe la falsa creencia extendida —incluso entre personal médico— de que las mujeres que tienen sexo con mujeres no requieren citología, pruebas de ITS ni vacunación contra VPH. Sin embargo, infecciones como VPH, virus del herpes simple, tricomoniasis, clamidia y vaginosis bacteriana se transmiten mediante contacto piel-mucosa o juguetes sexuales compartidos; conviene aconsejar barreras de látex, limpieza de objetos y el mismo calendario preventivo cervical.",
                            "Las personas de la diversidad sexual y de género experimentan tasas desproporcionadas de violencia de pareja, violencia sexual, depresión y evasión de servicios sanitarios por estigma internalizado o maltrato institucional previo. Integrar preguntas breves de tamizaje sobre seguridad en el hogar, consumo de sustancias y red de apoyo —manteniendo confidencialidad estricta y rutas claras de referencia psicológica y legal— convierte la consulta ginecológica en un verdadero refugio clínico.",
                        ],
                    },
                    {
                        "titulo": "Disfunción sexual, dolor pélvico y marco ético-jurídico de atención en México",
                        "rotulos": [
                            "Abordaje biopsicosocial del deseo y dispareunia",
                            "Cuidados posoperatorios ginecológicos inclusivos",
                            "Consentimiento en personas con variaciones intersex",
                            "Confidencialidad y prohibición de terapias de conversión",
                        ],
                        "puntos": [
                            "La salud sexual incluye bienestar físico, emocional y relacional, no solo ausencia de enfermedad. Al abordar bajo deseo sexual, anorgasmia o dispareunia (por ejemplo, vaginismo o síndrome genitourinario), el R3 integra factores hormonales, medicamentosos (como inhibidores selectivos de recaptura de serotonina), neurológicos, trauma previo, imagen corporal y comunicación de pareja, combinando educación sexual basada en evidencia, rehabilitación de piso pélvico y psicoterapia especializada.",
                            "Al planear histerectomía o salpingooforectomía en personas transmasculinas —ya sea por indicación médica o afirmación de género— se evalúan vías mínimamente invasivas vaginal o laparoscópica, manejo del dolor multimodal respetando el periodo posparto o lactancia si aplica (evitar tramadol en lactancia por alerta FDA 2017) y seguimiento de salud ósea posterior si se suspende la terapia hormonal exógena tras ooforectomía bilateral.",
                            "Respecto a recién nacidos, niñas, niños y adolescentes con diferencias del desarrollo sexual (intersexuales), el consenso bioético internacional actual rechaza cirugías genitales cosméticas irreversibles tempranas sin urgencia médica vital. El principio rector consiste en proteger la integridad corporal y autonomía futura de la persona para que participe activamente en decisiones sobre su cuerpo cuando cuente con madurez y consentimiento informado, ofreciendo apoyo psicológico familiar multidisciplinario.",
                            "En el ámbito jurídico mexicano, el respeto a la dignidad y no discriminación por orientación sexual e identidad de género deriva del artículo primero constitucional, además de las reformas que prohíben y sancionan los llamados esfuerzos para corregir la orientación sexual e identidad de género. Resguardar confidencialidad estricta (evitar revelar la identidad trans ante terceros o familiares sin permiso) y asegurar acceso equitativo a medicamentos esenciales son obligaciones éticas directas del residente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el pase de visita en urgencias, una residente menor comenta frente a otros pacientes en la sala de espera el sexo asignado al nacer de una mujer trans ingresada por dolor abdominal. ¿Cuál es la falla ética y cómo intervienes como R3?",
                            "respuesta": "Se quebranta confidencialidad, privacidad y trato digno (violación a derechos humanos y normativa hospitalaria). Corriges con discreción inmediata usando el nombre y pronombres elegidos, trasladas la comunicación a un cubículo privado y retroalimentas en privado a la residente menor explicando el daño del estigma y la importancia de proteger datos sensibles.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de atención ginecológica inclusiva según anatomía y terapia hormonal",
                    "columnas": ["Perfil clínico", "Riesgo clave frecuentemente omitido", "Intervención preventiva / tamizaje", "Consideración farmacológica"],
                    "filas": [
                        ["Hombre trans / NB con cérvix + testosterona", "Embarazo no deseado y rezago en CaCu", "Test de embarazo ante duda; autotoma ADN VPH (OMS 2021)", "Testosterona NO es anticonceptivo; usar DIU/implante/progestina"],
                        ["Mujer trans con estrógenos", "Tromboembolismo venoso y tamizaje mamario", "Tamizaje mamario (>=50 años y >=5 años hormonas); ITS por sitio", "Preferir 17-beta-estradiol transdérmico; evitar etinilestradiol"],
                        ["Mujer que tiene sexo con mujeres", "ITS por contacto mucosa/objetos y CaCu", "Tamizaje cervical habitual, vacuna VPH y barreras de látex", "Consejería sexual basada en prácticas, no en etiqueta"],
                        ["Post-vaginoplastía sin cérvix", "Atrofia, estenosis o ITS de neovagina", "Sin citología cervical; inspección clínica y NAAT según prácticas", "Lubricación adecuada e higiene respetuosa sin duchas abrasivas"],
                        ["Lactante/menor intersex sin urgencia", "Pérdida de autonomía por cirugía cosmética", "Apoyo psicológico familiar y diferir cirugías irreversibles", "Atender únicamente urgencias metabólicas/urológicas reales"],
                    ],
                },
                "banderas_rojas": [
                    "Afirmar o permitir que una persona usuaria de testosterona con útero y ovarios crea que la amenorrea androgénica constituye anticoncepción eficaz.",
                    "Atribuir un sangrado uterino inesperado bajo testosterona únicamente a la terapia hormonal sin descartar embarazo ni patología endometrial.",
                    "Omitir tamizaje de cáncer cervicouterino en hombres trans o personas no binarias que conservan cérvix, o en mujeres lesbianas.",
                    "Continuar prescribiendo etinilestradiol oral en terapia hormonal feminizante o ignorar riesgo de tromboembolismo venoso y eritrocitosis.",
                    "Divulgar en espacios públicos la identidad de género u orientación sexual de una paciente sin su consentimiento expreso (ruptura de confidencialidad).",
                ],
                "perlas": [
                    "La testosterona NO es un método anticonceptivo eficaz: la ovulación puede persistir incluso con amenorrea prolongada y debe ofrecerse anticoncepción confiable como DIU o implante.",
                    "La anatomía presente, jamás el género legal ni la apariencia externa, determina qué estudios de tamizaje oncológico y reproductivo necesita cada paciente.",
                    "La autotoma vaginal de ADN para VPH de alto riesgo (OMS 2021) reduce barreras de disforia y dolor especular en hombres trans y personas no binarias con cérvix.",
                    "En terapia feminizante evita etinilestradiol oral por alto riesgo trombótico; prefiere 17-beta-estradiol transdérmico especialmente en mayores de 40 años o fumadoras.",
                    "El modelo de las cinco P permite solicitar NAAT para clamidia y gonorrea en todos los sitios anatómicos realmente expuestos (orofaringe, recto, orina o endocérvix).",
                    "La exploración pélvica trauma-informada prioriza permiso continuo, espéculo pequeño lubricado tibio, cobertura corporal y derecho incondicional de pausar el examen.",
                ],
            },
            "guion": {
                "entrada": "Pasamos al segundo tema del bloque: salud sexual, diversidad de género y atención ginecológica inclusiva. Más allá de usar el lenguaje correcto, hoy revisaremos decisiones clínicas concretas que previenen embarazos no intencionados, cánceres detectables y barreras históricas de acceso.",
                "puentes": [
                    "Comenzaremos con lenguaje afirmativo, inventario anatómico y exploración pélvica trauma-informada según WPATH SOC 8 y ACOG CO 823.",
                    "Después fijaremos un mensaje indispensable de seguridad reproductiva: por qué la testosterona no evita el embarazo y cómo elegir anticoncepción compatible.",
                    "Enseguida revisaremos la vigilancia práctica de testosterona y estrógenos, así como el abordaje de sangrado uterino inesperado bajo andrógenos.",
                    "Luego veremos cómo reducir inequidades en cáncer cervicouterino con autotoma molecular de VPH y qué tamizajes corresponden tras cirugías de afirmación.",
                    "A continuación integraremos historia sexual por prácticas, NAAT por sitios expuestos, PrEP, vacunación y atención a mujeres que tienen sexo con mujeres.",
                    "Cerraremos con abordaje biopsicosocial de disfunciones sexuales, ética en variaciones intersexuales y resguardo estricto de confidencialidad en México.",
                ],
                "cierre": "Llévate dos reglas operativas: la anatomía presente dicta el tamizaje preventivo y la testosterona jamás sustituye a un anticonceptivo eficaz. La excelencia clínica comienza haciendo de la consulta un espacio seguro.",
            },
            "tarjetas": [
                card("¿Por qué la testosterona no debe utilizarse nunca como método anticonceptivo en hombres trans con útero y ovarios?", "Porque no suprime de manera confiable la ovulación; puede ocurrir embarazo no intencionado incluso tras meses o años de amenorrea inducida por andrógenos."),
                card("¿Qué anticonceptivos resultan particularmente compatibles y bien tolerados durante terapia con testosterona?", "DIU de cobre, DIU liberador de levonorgestrel (además reduce sangrado residual), implante subdérmico de etonogestrel, medroxiprogesterona de depósito, progestina sola y métodos de barrera."),
                card("¿Qué conducta farmacológica es obligatoria si una persona bajo testosterona confirma un embarazo?", "Suspender de inmediato la testosterona por riesgo teratogénico y virilización genital en fetos XX, iniciar cuidado prenatal afirmativo o informar opciones legales según su decisión."),
                card("¿Qué determina la indicación de tamizaje de cáncer cervicouterino en personas trans y de género diverso?", "Exclusivamente la presencia anatómica de cérvix uterino, independientemente del género legal, identidad, orientación sexual o uso de terapia hormonal."),
                card("¿Qué estrategia respaldada por OMS 2021 disminuye disforia y dolor en el tamizaje cervicouterino transmasculino?", "La autotoma vaginal para detección molecular de ADN de VPH de alto riesgo, acompañada de seguimiento sensible cuando el resultado es positivo."),
                card("¿Qué alteración hematológica se vigila periódicamente en pacientes bajo testosterona (Endocrine Society 2017)?", "La eritrocitosis (hematocrito >50–54 %), junto con niveles de testosterona total, perfil lipídico y presión arterial; valorar cambio a vía transdérmica o ajuste de dosis."),
                card("¿Por qué se desaconseja el etinilestradiol oral en terapia hormonal feminizante moderna?", "Por su riesgo sustancialmente mayor de tromboembolismo venoso; se prefiere 17-beta-estradiol (especialmente transdérmico en mayores de 40 años o con factores trombóticos)."),
                card("¿Cuál es el primer paso diagnóstico ante sangrado uterino inesperado tras un año de amenorrea por testosterona?", "Descartar embarazo primero; posteriormente verificar adherencia o dosis y evaluar causas estructurales, atrofia o neoplasia endometrial según edad y factores de riesgo."),
                card("¿Qué utilidad aporta el estradiol vaginal local en hombres trans con atrofia vulvovaginal por testosterona?", "Alivia dispareunia, fisuras y microtrauma que predisponen a ITS con absorción sistémica mínima, sin revertir los efectos masculinizantes de la testosterona."),
                card("En una historia sexual bajo el modelo de las cinco P, ¿qué define en qué sitios anatómicos tomar NAAT para clamidia y gonorrea?", "Las prácticas sexuales reales reportadas y los sitios expuestos (orofaringe, recto y orina o endocérvix), jamás la etiqueta de identidad u orientación."),
                card("¿Qué principio bioético rige hoy las cirugías genitales en menores con variaciones intersexuales sin urgencia médica?", "Diferir cirugías cosméticas irreversibles hasta que la persona pueda participar con madurez y consentimiento informado, protegiendo su integridad corporal y autonomía futura."),
                card("¿Qué elementos definen una exploración pélvica trauma-informada en ginecología inclusiva?", "Explicar cada paso antes de tocar, solicitar permiso continuo, mantener máxima cobertura corporal, emplear espéculo estrecho lubricado tibio y respetar el derecho a pausar en cualquier momento."),
            ],
            "preguntas": [
                preg(1, "Un hombre trans de 26 años con útero y ovarios intactos usa testosterona intramuscular con amenorrea de 18 meses y refiere relaciones vaginales con pareja masculina sin método adicional. ¿Cuál es la afirmación correcta?", [
                    ("La amenorrea sostenida mayor a un año por testosterona ofrece eficacia anticonceptiva equivalente a un implante.", False, "Es falso y riesgoso: la testosterona no bloquea confiablemente la ovulación ni constituye anticoncepción eficaz."),
                    ("La testosterona NO es un anticonceptivo eficaz; se recomienda ofrecer DIU, implante o progestina sola y descartar embarazo si hay duda.", True, "Tanto WPATH SOC 8 como ACOG CO 823 enfatizan que puede ocurrir ovulación y gestación bajo andrógenos."),
                    ("Solo debe indicarse anticoncepción de emergencia si las concentraciones de testosterona caen por debajo de cero.", False, "No existe umbral sérico seguro que garantice anovulación total durante terapia masculinizante."),
                    ("El único método seguro compatible con testosterona es la anticoncepción oral combinada con etinilestradiol.", False, "Al contrario, los métodos solo de progestina o DIU de cobre suelen preferirse y evitan exposición innecesaria a estrógenos."),
                ]),
                preg(2, "Según OMS 2021 y ACOG CO 823, ¿qué estrategia mejora sustancialmente el cribado de cáncer cervicouterino en un hombre trans de 32 años con cérvix y disforia severa ante la especuloscopía?", [
                    ("Omitir definitivamente el tamizaje porque la terapia con testosterona elimina el riesgo de displasia por VPH.", False, "El riesgo de cáncer cervicouterino persiste mientras exista cérvix; la testosterona no protege contra VPH."),
                    ("Exigir citología convencional cada seis meses sin alternativas para compensar el riesgo hormonal.", False, "La atrofia androgénica eleva muestras insatisfactorias y la frecuencia semestral no se justifica si no hay inmunosupresión o lesión."),
                    ("Ofrecer autotoma vaginal para detección molecular de ADN de VPH de alto riesgo con seguimiento respetuoso si resulta positiva.", True, "La autotoma reduce disforia, dolor y rezago preventivo manteniendo excelente sensibilidad diagnóstica."),
                    ("Realizar histerectomía profiláctica de rutina aunque no exista indicación oncológica ni deseo quirúrgico.", False, "Intervenir quirúrgicamente de forma rutinaria sin indicación clínica ni preferencia del paciente es innecesario y desproporcionado."),
                ]),
                preg(3, "Una mujer trans de 46 años, fumadora ocasional, inicia terapia hormonal feminizante. Conforme a Endocrine Society 2017, ¿qué régimen estrogénico reduce mejor el riesgo de tromboembolismo venoso?", [
                    ("Etinilestradiol oral en dosis altas combinado con progestina sintética de primera generación.", False, "El etinilestradiol oral aumenta significativamente eventos trombóticos y se desaconseja en afirmación de género."),
                    ("17-beta-estradiol transdérmico en dosis fisiológicas vigilando niveles séricos y apoyo para cesación tabáquica.", True, "La vía transdérmica evita el primer paso hepático y minimiza el riesgo protrombótico en mayores de 40 años o fumadoras."),
                    ("Testosterona en gel alternada con levonorgestrel de liberación prolongada.", False, "No corresponde a una terapia feminizante ni disminuye riesgo trombótico relacionado con estrógenos."),
                    ("Suspender todo monitoreo analítico y aumentar dosis según percepción subjetiva de bienestar cada mes.", False, "La terapia hormonal requiere vigilancia estructurada de estradiol, testosterona y seguridad cardiovascular."),
                ]),
                preg(4, "Un hombre trans de 31 años con testosterona estable durante tres años consulta por sangrado transvaginal intermitente de dos meses. ¿Qué evaluación inicial es prioritaria?", [
                    ("Aumentar automáticamente la dosis de testosterona sin estudios porque el sangrado siempre es hormonal.", False, "Atribuir el sangrado sin evaluar puede retrasar diagnósticos graves como embarazo ectópico o hiperplasia endometrial."),
                    ("Indicar histerectomía urgente sin prueba de embarazo ni imagen previa.", False, "Una cirugía definitiva sin diagnóstico diferencial previo es inadecuada."),
                    ("Descartar embarazo primero, verificar adherencia o dosis y evaluar causas estructurales o endometriales mediante imagen y biopsia si procede.", True, "Todo sangrado inesperado tras amenorrea inducida requiere descartar gestación y aplicar estudio etiológico completo."),
                    ("Recomendar duchas vaginales antisépticas diarias y reevaluar en un año.", False, "Las duchas alteran la flora vaginal, empeoran atrofia e ignoran el diagnóstico etiológico."),
                ]),
                preg(5, "Una paciente de 28 años que tiene sexo exclusivamente con mujeres pregunta si necesita vacuna contra VPH, citología/prueba de VPH y tamizaje de ITS. ¿Cuál respuesta está basada en evidencia?", [
                    ("Sí, requiere el mismo tamizaje cervical, consejería de vacunación y pruebas de ITS según prácticas porque existe transmisión piel-mucosa y por objetos.", True, "Múltiples ITS y VPH se transmiten entre mujeres; excluirlas del tamizaje crea inequidades oncológicas e infecciosas prevenibles."),
                    ("No requiere citología cervical ni prueba de VPH salvo que haya tenido parejas masculinas en los últimos cinco años.", False, "Falso: la infección por VPH puede persistir años y transmitirse mediante contacto sexual no penetrativo."),
                    ("Solo debe aplicarse vacuna contra hepatitis A, pero nunca contra VPH.", False, "La vacunación contra VPH está indicada según edad y decisión compartida independientemente de la orientación sexual."),
                    ("No es posible transmitir tricomoniasis ni clamidia sin eyaculación vaginal.", False, "Falso: el intercambio de secreciones y juguetes compartidos sin barrera transmite eficazmente estas infecciones."),
                ]),
                preg(6, "Un recién nacido con cariotipo 46,XX e hiperplasia suprarrenal congénita no clásica estable, o una persona menor con variación intersexual sin urgencia urológica ni metabólica, acude a evaluación. ¿Qué postura bioética contemporánea prevalece?", [
                    ("Ejecutar cirugía genital estética irreversible en el primer mes de vida para evitar preguntas futuras.", False, "El consenso actual rechaza cirugías cosméticas tempranas sin urgencia vital por vulnerar la autonomía corporal futura."),
                    ("Ocultar el diagnóstico genético al paciente hasta la adultez tardía para evitar confusión identitaria.", False, "La transparencia gradual apropiada para la edad es un deber ético y favorece el bienestar psicológico."),
                    ("Diferir intervenciones quirúrgicas cosméticas irreversibles hasta que la persona pueda participar con consentimiento informado y ofrecer apoyo multidisciplinario.", True, "Preserva la integridad corporal y permite decisiones autónomas informadas en el futuro."),
                    ("Suspender todo seguimiento endocrinológico hasta que cumpla dieciocho años.", False, "La supervisión médica/endocrina sí es necesaria cuando hay riesgo metabólico u hormonal; lo que se difiere son cirugías estéticas no urgentes."),
                ]),
                preg(7, "En la consulta de urgencias ginecológicas se atiende a un varón trans que utiliza antibióticos por neumonía y solicita orientación sobre riesgo de eritrocitosis asociada a testosterona. ¿Qué hallazgo de laboratorio alerta riesgo relevante según Endocrine Society 2017?", [
                    ("Leucocitos de 7,500/mm³ con eosinófilos normales.", False, "No guarda relación con eritrocitosis inducida por andrógenos."),
                    ("Plaquetas de 280,000/mm³ y glucosa en ayuno de 88 mg/dL.", False, "Son valores fisiológicos normales sin alerta de hiperviscosidad."),
                    ("Hemoglobina glucosilada de 5.2 % y creatinina de 0.7 mg/dL.", False, "Reflejan metabolismo y función renal conservados."),
                    ("Hematocrito superior a 50–54 % que exige ajustar dosis, espaciar intervalo o migrar a vía transdérmica.", True, "La eritrocitosis es el efecto hematológico más frecuente a vigilar en terapia masculinizante para prevenir hiperviscosidad."),
                ]),
                preg(8, "¿Qué elemento forma parte de un tamizaje correcto de ITS mediante pruebas de amplificación de ácidos nucleicos (NAAT) en población sexualmente diversa?", [
                    ("Tomar muestras únicamente en sangre venosa porque clamidia y gonorrea siempre son detectables por serología.", False, "Las pruebas de elección para clamidia y gonorrea son NAAT en muestras locales expuestas, no serología."),
                    ("Restringir el tamizaje a orina matutina sin preguntar por exposiciones orofaríngeas o rectales.", False, "Omitir faringe y recto pierde una proporción elevada de infecciones asintomáticas transmisibles."),
                    ("Obtener muestras NAAT de todos los sitios anatómicos realmente expuestos (orofaringe, recto, orina o endocérvix) según el modelo de las cinco P.", True, "La historia sexual basada en prácticas anatómicas guía un tamizaje preciso y libre de prejuicios."),
                    ("Evitar ofrecer PrEP a personas trans porque interfiere de forma absoluta con toda terapia hormonal.", False, "La PrEP es segura y altamente eficaz junto con terapia hormonal; debe evaluarse e indicarse según riesgo individual."),
                ]),
            ],
            "caso": {
                "titulo": "Consulta ginecológica inclusiva: amenorrea bajo testosterona y prevención integral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a consulta un hombre trans de 27 años (pronombres él/elle) en terapia con testosterona intramuscular desde hace 2 años. Nunca se ha realizado tamizaje cervicouterino por una experiencia previa humillante. Comenta tener pareja masculina con relaciones vaginales sin preservativo y pregunta si su amenorrea lo exime de embarazo. ¿Cómo inicias la consulta?",
                        "opciones": [
                            {"t": "Utilizas su nombre y pronombres elegidos en privado, realizas inventario anatómico respetuoso y aclaras de inmediato que la testosterona NO es un anticonceptivo eficaz.", "ok": True, "ir": "n2", "fb": "Excelente apertura: construyes seguridad psicológica y desmontas un mito reproductivo de alto riesgo clínico."},
                            {"t": "Le indicas que no hace falta hablar de embarazo mientras mantenga amenorrea inducida por andrógenos.", "ok": False, "ir": "n1", "fb": "Incorrecto: puede ocurrir ovulación y gestación bajo testosterona aun en amenorrea prolongada."},
                            {"t": "Utilizas en voz alta su nombre legal asignado al nacer en la sala de espera para cumplir el registro hospitalario.", "ok": False, "ir": "n1", "fb": "Incorrecto: vulnera privacidad y confidencialidad, reforzando la evasión sanitaria por estigma."},
                        ],
                    },
                    "n2": {
                        "texto": "La prueba de embarazo sérica resulta negativa. El paciente desea un método confiable que reduzca el temor a sangrado y no interfiera con su masculinización, además de ponerse al día en tamizaje cervical pese al miedo intenso al espéculo. ¿Qué plan ofreces?",
                        "opciones": [
                            {"t": "Sugieres únicamente abstinencia total y pospones el tamizaje cervicouterino indefinidamente hasta que desaparezca su disforia.", "ok": False, "ir": "n2", "fb": "Incorrecto: deja al paciente desprotegido frente a embarazo no intencionado y cáncer cervicouterino prevenible."},
                            {"t": "Ofreces anticoncepción compatible (por ejemplo DIU de levonorgestrel, implante o progestina sola) y autotoma vaginal de ADN para VPH de alto riesgo (OMS 2021).", "ok": True, "ir": "n3", "fb": "Muy acertado: maximizas eficacia anticonceptiva, compatibilidad hormonal y accesibilidad diagnóstica trauma-informada."},
                            {"t": "Indicas etinilestradiol oral en dosis altas junto con especuloscopía forzada de rutina el mismo día.", "ok": False, "ir": "n2", "fb": "Incorrecto: ignora preferencias frente a estrógenos combinados y repite una experiencia traumática innecesaria."},
                        ],
                    },
                    "n3": {
                        "texto": "Acepta el implante subdérmico y realiza la autotoma de VPH sin molestia. Refiere además dispareunia leve por resequedad y contactos orales y vaginales ocasionales sin barrera. ¿Cómo cierras el manejo preventivo?",
                        "opciones": [
                            {"t": "Omites pruebas de ITS porque ya tuvo prueba de embarazo negativa y recomiendas solo agua caliente para la resequedad.", "ok": False, "ir": "n3", "fb": "Incorrecto: una beta-hCG negativa no descarta ITS ni trata la atrofia vulvovaginal asociada a andrógenos."},
                            {"t": "Realizas vigilancia con NAAT en sitios anatómicos expuestos, pruebas de VIH/sífilis, valoras vacunas (VPH/hepatitis B), propones lubricante y estradiol vaginal local de mínima absorción sistémica.", "ok": True, "ir": "fin", "fb": "Manejo ejemplar de nivel R3: integral, afirmativo, basado en evidencia y libre de barreras innecesarias."},
                            {"t": "Suspendes la testosterona indefinidamente para tratar la resequedad vaginal sin consultar con el paciente.", "ok": False, "ir": "n3", "fb": "Incorrecto: retirar hormonas afirmativas sin consentimiento causa daño psicológico cuando el estradiol tópico local resuelve el síntoma con seguridad."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Aplicaste atención afirmativa basada en WPATH SOC 8 y ACOG CO 823, desmontaste el mito de la testosterona como anticonceptivo, facilitaste autotoma molecular de VPH (OMS 2021) y completaste prevención sexual integral.",
                    },
                },
            },
            "guias": [
                {"nombre": "WPATH — Standards of Care for the Health of Transgender and Gender Diverse People, Version 8 (SOC 8)", "anio": 2022, "url": "https://doi.org/10.1080/26895269.2022.2100644"},
                {"nombre": "ACOG Committee Opinion No. 823 — Health Care for Transgender and Gender Diverse Individuals", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33630460/"},
                {"nombre": "Endocrine Society — Endocrine Treatment of Gender-Dysphoric/Gender-Incongruent Persons", "anio": 2017, "url": "https://doi.org/10.1210/jc.2017-01658"},
                {"nombre": "OMS — Screening and Treatment of Cervical Pre-cancer Lesions for Cervical Cancer Prevention (2nd ed.)", "anio": 2021, "url": "https://iris.who.int/handle/10665/348154"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b7-investigacion-clinica-tesis-r3",
            "numero": 3,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Investigación clínica y avance de tesis",
            "subtitulo": "Ejecución metodológica de la tesis en R3: pregunta PICO/FINER, selección de diseño observacional o experimental, cálculo de tamaño muestral y potencia, ética en investigación (Helsinki 2024 y NOM-012-SSA3-2012), bioestadística aplicada, sesgos y reporte según STROBE, CONSORT 2025 y PRISMA 2020",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Hoja de ruta de investigación clínica y tesis en Ginecología y Obstetricia R3: del protocolo aprobado por comités éticos a la depuración de base de datos, control de sesgos y confusión, selección correcta de pruebas estadísticas y redacción bajo guías EQUATOR (STROBE, CONSORT 2025 y PRISMA 2020)",
            "preguntaInicial": "Como residente de tercer año cuentas con autorización del comité de investigación para una cohorte retrospectiva que evalúa factores asociados a hemorragia posparto grave en 420 nacimientos, pero tu tutor sugiere añadir diez pruebas de hipótesis no planeadas hasta encontrar un valor p menor a 0.05 y reportar odds ratio como si fuera riesgo relativo. ¿Qué riesgos metodológicos y éticos implica esa sugerencia y qué guía EQUATOR debes aplicar?",
            "resumen": {
                "intro": "En la residencia de Ginecología y Obstetricia en México, el tercer año marca el punto crítico donde el protocolo de tesis deja de ser un documento teórico para transformarse en datos reales, análisis bioestadístico verificable y borrador listo para titulación y publicación científica. Un residente R3 competente no solo recolecta expedientes: entiende la arquitectura causal de un estudio, cumple estrictamente la regulación ética nacional e internacional, evita prácticas cuestionables como la manipulación estadística y comunica hallazgos con total transparencia bajo estándares EQUATOR.",
                "secciones": [
                    {
                        "titulo": "Consolidación de la pregunta clínica, marco PICO/FINER y selección del diseño",
                        "rotulos": [
                            "Criterios FINER para viabilidad real en R3",
                            "Estructura PICO y desenlace primario único",
                            "Correspondencia entre pregunta y diseño",
                            "Definición operacional de variables y sesgo",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b7-svg-investigacion-r3",
                            "Mapa metodológico para tesis en R3: pregunta PICO/FINER, aprobación ética bajo Helsinki 2024 y NOM-012-SSA3-2012, bioestadística libre de p-hacking y guías EQUATOR.",
                        ),
                        "puntos": [
                            "Muchos proyectos se estancan por preguntas demasiado amplias. Los criterios FINER exigen que sea Factible en tiempo y muestra, Interesante para la especialidad, Novedosa al cubrir una brecha local, Ética bajo normativa vigente y Relevante para guías clínicas.",
                            "El formato PICO (Población, Intervención/exposición, Comparador, Desenlace) obliga a declarar un desenlace primario único y pocos secundarios preespecificados. Previene ambigüedad, orienta el tamaño muestral y evita búsquedas aleatorias de asociaciones al final.",
                            "El diseño responde a la pregunta: transversales estiman prevalencia; casos y controles convienen en eventos raros (rotura uterina, eclampsia); cohortes miden incidencia y temporalidad; ensayos aleatorizados prueban causalidad; revisiones sistemáticas con metaanálisis sintetizan evidencia reproducible.",
                            "Define operacionalmente cada variable antes de revisar expedientes: unidad, escala, fuente y manejo de faltantes. En hemorragia posparto, especifica si usaste criterios OMS/FIGO/ICM 2025 (>=300 mL inestable o >=500 mL en 24 h) o estimación visual.",
                        ],
                    },
                    {
                        "titulo": "Ética en investigación humana, Declaración de Helsinki 2024 y NOM-012-SSA3-2012",
                        "rotulos": [
                            "Comités de investigación, ética y bioseguridad",
                            "Clasificación del riesgo y consentimiento informado",
                            "Actualización de la Declaración de Helsinki 2024",
                            "Privacidad, integridad y autoría responsable",
                        ],
                        "puntos": [
                            "En México, la Ley General de Salud, su Reglamento en Materia de Investigación para la Salud y la NOM-012-SSA3-2012 prohíben iniciar reclutamiento o extracción de datos sin dictamen favorable escrito de los comités locales de investigación y ética en investigación (y bioseguridad si aplica). Solicitar aprobación retroactiva tras concluir la tesis constituye una falta ética grave que impide titulación y publicación en revistas arbitradas.",
                            "El reglamento mexicano clasifica los protocolos en investigación sin riesgo (estudios documentales retrospectivos sin modificar variables biológicas ni identificar individuos), riesgo mínimo (por ejemplo, mediciones rutinarias o cuestionarios no sensibles) y riesgo mayor al mínimo. En protocolos sin riesgo suele autorizarse dispensa de consentimiento si existe estricta anonimización; en estudios prospectivos intervencionistas se exige consentimiento firmado detallado con opción real de negarse sin perjuicio asistencial.",
                            "La revisión 2024 de la Declaración de Helsinki de la Asociación Médica Mundial refuerza el respeto a la autonomía y protección de poblaciones vulnerables —incluyendo embarazadas y lactantes, históricamente excluidas de ensayos con perjuicio para la evidencia farmacológica perinatal— al insistir en inclusión ética responsable con mitigación de riesgos. Además subraya justicia global, acceso posestudio a intervenciones benéficas y transparencia total mediante registro público prospectivo de ensayos.",
                            "La protección de datos exige separar la lista de identificadores (nombre, expediente) de la base analítica usando códigos alfanuméricos resguardados bajo contraseña institucional cifrada; jamás se suben hojas con datos personales a plataformas públicas o chats de inteligencia artificial. Finalmente, los criterios de autoría ICMJE exigen contribución sustancial al diseño, adquisición o análisis, redacción crítica, aprobación final y responsabilidad pública por la exactitud del manuscrito.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un residente extrae 150 expedientes de pacientes con preeclampsia severa en una hoja de Excel compartida con nombres completos antes de obtener el número de registro del comité de ética. ¿Qué faltas cometió y cómo se corrige?",
                            "respuesta": "Incumplió NOM-012-SSA3-2012 y privacidad de datos personales al iniciar recolección sin aprobación ética previa y exponer identificadores. Debe detenerse de inmediato, destruir copias no autorizadas con supervisión del comité, someter formalmente el protocolo a revisión ética y recolectar solo tras dictamen favorable usando una base anonimizada y cifrada.",
                        },
                    },
                    {
                        "titulo": "Cálculo de tamaño muestral, potencia estadística y manejo de datos en R3",
                        "rotulos": [
                            "Error alfa, error beta y potencia 80–90 %",
                            "Supuestos clínicos y ajuste por pérdidas",
                            "Limpieza de datos y valores perdidos",
                            "Diccionario de variables y reproducibilidad",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-bioestadistica-cox-metaanalisis",
                            "Selección conceptual de bioestadística avanzada, regresión logística y análisis de supervivencia de Cox o metaanálisis según el desenlace primario de tesis.",
                        ),
                        "puntos": [
                            "Un tamaño de muestra insuficiente genera estudios con baja potencia propensos al error tipo II (beta): concluir falsamente que no existe diferencia cuando el efecto clínico real sí está presente. Convencionalmente se fija un error alfa bilateral de 0.05 y una potencia estadística de 80 por ciento (beta 0.20) o 90 por ciento (beta 0.10), considerando la magnitud mínima clínicamente relevante y la variabilidad esperada en literatura previa.",
                            "Al calcular la muestra para comparar dos medias, dos proporciones o realizar regresión logística (como regla práctica orientativa, al menos diez eventos por cada variable predictora incluida para evitar sobreajuste), conviene añadir entre 10 y 20 por ciento adicional anticipando pérdidas de seguimiento o expedientes incompletos. En estudios con registros institucionales cerrados donde la muestra es fija, se calcula la potencia estadística alcanzada para detectar un efecto realista.",
                            "La depuración de base de datos consume casi la mitad del tiempo analítico real y decide la credibilidad del trabajo. Antes de correr pruebas debe verificarse distribución, valores imposibles (como edad gestacional de 52 semanas o presión diastólica mayor que sistólica), duplicados y patrón de datos faltantes; eliminar automáticamente filas incompletas puede introducir sesgo severo si la ausencia se concentra en pacientes más graves.",
                            "Mantener un diccionario de variables claro, conservar una copia intacta de los datos crudos y guardar el guion de código o sintaxis reproducible (R, Stata, Jamovi o SPSS) permite auditar cada cálculo meses después durante la revisión del jurado. La inteligencia artificial generativa jamás sustituye al asesor estadístico ni puede emplearse para inventar referencias, fabricar resultados ni redactar conclusiones no verificadas sobre los datos reales.",
                        ],
                    },
                    {
                        "titulo": "Bioestadística aplicada: pruebas de hipótesis, medidas de asociación y regresión",
                        "rotulos": [
                            "Paramétricas frente a no paramétricas",
                            "Significancia estadística vs relevancia clínica",
                            "Riesgo relativo, odds ratio y hazard ratio",
                            "Modelos multivariables y análisis de supervivencia",
                        ],
                        "puntos": [
                            "La elección de prueba estadística depende de la naturaleza de la variable y su distribución. Para variables cuantitativas continuas con distribución normal se emplean media y desviación estándar con prueba t de Student o ANOVA; ante distribución asimétrica u ordinales (como índice de Bishop o Apgar) se reportan mediana y rango intercuartílico con U de Mann-Whitney o Kruskal-Wallis; las categóricas usan chi cuadrada o prueba exacta de Fisher.",
                            "Depender ciegamente del valor p menor a 0.05 constituye un vicio metodológico grave. Una muestra enorme detecta diferencias de 20 gramos en peso fetal estadísticamente significativas pero clínicamente irrelevantes; por ello siempre se acompañan estimadores puntuales con su intervalo de confianza al 95 por ciento, que refleja simultáneamente magnitud y precisión del efecto observado. Un intervalo amplio advierte incertidumbre aunque el valor p sea pequeño.",
                            "Las medidas de asociación no son intercambiables: el riesgo relativo (RR) surge de estudios de cohorte o ensayos y compara directamente incidencias; la razón de momios u odds ratio (OR) proviene de casos y controles o regresión logística y sobrestima el riesgo real cuando el desenlace es frecuente (>10 %). El hazard ratio (HR) compara tasas instantáneas en el tiempo mediante análisis de supervivencia.",
                            "Para ajustar por variables confusoras (como edad materna, paridad o índice de masa corporal) se recurre a modelos multivariables: regresión lineal múltiple para desenlace continuo, logística binaria para evento dicotómico y regresión de riesgos proporcionales de Cox cuando importa el tiempo hasta el evento (como latencia hasta parto en ruptura de membranas). Siempre deben verificarse supuestos del modelo y ausencia de colinealidad severa entre predictores.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un estudio de cohorte prospectiva reporta incidencia de preeclampsia de 30 % en expuestas y 15 % en no expuestas; el tesista reporta el odds ratio de 2.43 como 'más del doble de riesgo exacto'. ¿Cuál es el error?",
                            "respuesta": "Confunde odds ratio con riesgo relativo. Cuando la incidencia del desenlace supera 10 %, el OR sobrestima la magnitud del riesgo: el riesgo relativo verdadero es 30 / 15 = 2.0 (el doble exacto), mientras el OR fue 2.43. En cohortes con evento frecuente debe reportarse riesgo relativo o razón de prevalencias.",
                        },
                    },
                    {
                        "titulo": "Sesgos, factores de confusión y prácticas cuestionables de investigación",
                        "rotulos": [
                            "Sesgo de selección, medición y desgaste",
                            "Criterio para identificar una variable confusora",
                            "P-hacking, HARKing y reporte selectivo",
                            "Causalidad frente a correlación clínica",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-consort-prisma-implementacion",
                            "Estándares internacionales de reporte transparente y evaluación crítica de sesgos en ensayos clínicos (CONSORT 2025), revisiones sistemáticas (PRISMA 2020) e implementación clínica.",
                        ),
                        "puntos": [
                            "Los sesgos son errores sistemáticos que no se corrigen aumentando el tamaño de muestra. El sesgo de selección surge si la muestra hospitalaria no representa la población objetivo (como sesgo de Berkson en tercer nivel); el de medición o recuerdo ocurre cuando el evaluador conoce la exposición o los casos rememoran exposiciones con mayor énfasis; el de desgaste distorsiona resultados cuando las pérdidas difieren entre grupos.",
                            "Una variable confusora distorsiona la asociación real porque se relaciona tanto con la exposición como con el desenlace sin formar parte de la vía causal intermedia. Por ejemplo, evaluar la asociación entre edad materna avanzada y parto pretérmino sin ajustar por hipertensión crónica o gestación múltiple genera confusión. Se controla en el diseño mediante aleatorización, restricción o pareamiento, y en el análisis con estratificación o regresión multivariable.",
                            "El p-hacking consiste en ejecutar múltiples análisis no previstos, cambiar puntos de corte o excluir casos atípicos hasta conseguir un valor p menor a 0.05; el HARKing implica formular hipótesis después de ver los resultados presentándolas como si fueran previas. Ambas prácticas inflan falsos positivos y arruinan la reproducibilidad científica. Por eso todo análisis exploratorio debe etiquetarse honestamente como generador de hipótesis, no confirmatorio.",
                            "En estudios observacionales la asociación estadística jamás prueba causalidad definitiva por sí sola; se analiza coherencia con criterios clásicos de Bradford Hill como temporalidad estricta, fuerza de asociación, gradiente dosis-respuesta, plausibilidad biológica y consistencia con evidencia previa. Reconocer abiertamente las limitaciones del diseño propio fortalece la credibilidad de la tesis ante sinodales y revisores de revistas científicas indexadas.",
                        ],
                    },
                    {
                        "titulo": "Redacción científica, guías EQUATOR (STROBE, CONSORT 2025, PRISMA 2020) y cronograma R3",
                        "rotulos": [
                            "STROBE para estudios observacionales",
                            "CONSORT 2025 para ensayos aleatorizados",
                            "PRISMA 2020 para revisiones sistemáticas",
                            "Metas concretas de avance en R3",
                        ],
                        "puntos": [
                            "Las guías de la red EQUATOR estandarizan qué información mínima debe aparecer en un manuscrito para evaluar su validez sin opacidad. Para la mayoría de tesis hospitalarias observacionales (cohortes, casos y controles, transversales), STROBE (von Elm et al., 2007) ofrece una lista de 22 ítems que ordenan título, métodos, control de sesgos, diagrama de participantes, resultados ajustados con intervalos de confianza y discusión crítica.",
                            "En ensayos clínicos aleatorizados debe aplicarse la actualización CONSORT 2025 (Hopewell et al., BMJ 2025), que moderniza la transparencia en asignación aleatoria, cegamiento, adherencia, daños, ciencia abierta (registro prospectivo, protocolo disponible, compartición de datos) y participación de pacientes. Si el ensayo se diseña en obstetricia, detallar tanto desenlaces maternos como neonatales y seguimiento posparto es indispensable para evaluar seguridad global.",
                            "Cuando el trabajo de tesis corresponde a una revisión sistemática con o sin metaanálisis, PRISMA 2020 (Page et al., BMJ 2021) exige protocolo registrado (por ejemplo en PROSPERO), estrategia de búsqueda reproducible en al menos dos o tres bases de datos, cribado duplicado independiente, evaluación formal de riesgo de sesgo (RoB 2 o ROBINS-I), diagrama de flujo actualizado y valoración de certeza de evidencia mediante GRADE.",
                            "Para llegar sin rezagos a R4, el residente R3 debe cerrar recolección completa de datos en el primer semestre del año académico, ejecutar análisis preliminar y depuración con asesoría estadística en el tercer trimestre, y redactar un borrador estructurado (introducción, métodos, resultados, discusión y resumen en formato IMRyD) antes de concluir R3. Ese ritmo facilita someter un resumen a congreso nacional y avanzar publicación arbitrada oportuna.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un colega termina un ensayo aleatorizado de dos esquemas de analgesia obstétrica y planea redactarlo usando únicamente la lista STROBE porque le parece más breve. ¿Qué corrección debes sugerir?",
                            "respuesta": "STROBE aplica solo a estudios observacionales; para un ensayo clínico aleatorizado es obligatorio utilizar la declaración actualizada CONSORT 2025, incluyendo diagrama de flujo de asignación, secuencia de aleatorización, ocultamiento, cegamiento, daños y registro prospectivo del protocolo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de diseño, estadística y reporte EQUATOR para tesis de GyO R3",
                    "columnas": ["Diseño de estudio", "Medida principal", "Prueba/modelo típico", "Guía EQUATOR obligatoria"],
                    "filas": [
                        ["Transversal analítico", "Razón de prevalencias", "Chi cuadrada / Fisher / Poisson robusta", "STROBE (22 ítems)"],
                        ["Casos y controles", "Odds ratio (OR) + IC 95 %", "Regresión logística multivariable", "STROBE"],
                        ["Cohorte (evento frecuente >10 %)", "Riesgo relativo (RR) / HR", "Poisson robusta o regresión de Cox", "STROBE"],
                        ["Ensayo clínico aleatorizado", "RR / reducción absoluta / NNT", "Intención de tratar + IC 95 %", "CONSORT 2025"],
                        ["Revisión sistemática / metaanálisis", "Efecto agrupado + I²", "Efectos aleatorios / evaluación RoB", "PRISMA 2020"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar recolección de expedientes o reclutamiento de pacientes antes de contar con dictamen escrito de los comités de ética e investigación (NOM-012-SSA3-2012).",
                    "Almacenar bases de datos con nombres completos, números de expediente o fotografías clínicas en dispositivos personales o servicios públicos sin cifrado.",
                    "Ejecutar p-hacking, excluir valores atípicos arbitrariamente o presentar hipótesis post hoc como si hubieran sido planeadas (HARKing).",
                    "Reportar odds ratio como equivalente directo de riesgo relativo en estudios con desenlaces frecuentes (>10 %) o basar conclusiones solo en valor p sin IC 95 %.",
                    "Fabricar, duplicar o delegar la generación de referencias y análisis estadístico a herramientas de IA sin verificación directa sobre los datos originales.",
                ],
                "perlas": [
                    "Un desenlace primario único bien definido en formato PICO evita cálculos muestrales confusos y protege la tesis contra análisis exploratorios descontrolados.",
                    "El dictamen escrito del comité de ética e investigación precede siempre al primer expediente revisado; la aprobación retroactiva viola NOM-012-SSA3-2012 y Helsinki 2024.",
                    "El intervalo de confianza al 95 % informa magnitud y precisión clínica mucho mejor que un valor p aislado menor a 0.05.",
                    "En cohortes con incidencia superior al 10 %, el odds ratio sobrestima el riesgo relativo verdadero; utiliza riesgo relativo o regresión de Poisson robusta.",
                    "Alinea tu manuscrito desde el primer borrador con la guía EQUATOR exacta: STROBE para observacionales, CONSORT 2025 para ensayos y PRISMA 2020 para revisiones sistemáticas.",
                    "Cerrar recolección y análisis estadístico al finalizar R3 transforma R4 en etapa de perfeccionamiento editorial, defensa tranquila y publicación científica.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema aterrizamos una prioridad clave de tu penúltimo año: investigación clínica y avance de tesis. Veremos cómo blindar tu protocolo frente a objeciones éticas, elegir la estadística exacta y preparar un manuscrito publicable con estándares internacionales.",
                "puentes": [
                    "Primero estructuraremos una pregunta FINER/PICO factible con desenlace primario único y definiciones operacionales auditables.",
                    "Después repasaremos la obligatoriedad ética de NOM-012-SSA3-2012, la Declaración de Helsinki 2024 y el manejo cifrado de datos personales.",
                    "Enseguida revisaremos tamaño muestral, potencia estadística, regla de diez eventos por variable y limpieza reproducible de bases de datos.",
                    "Luego distinguiremos pruebas paramétricas de no paramétricas, intervalos de confianza y la diferencia real entre riesgo relativo, odds ratio y hazard ratio.",
                    "A continuación identificaremos sesgos, variables confusoras y prácticas prohibidas como p-hacking y HARKing.",
                    "Cerraremos aplicando STROBE, CONSORT 2025 y PRISMA 2020 junto con el cronograma realista para terminar el borrador antes de iniciar R4.",
                ],
                "cierre": "La ciencia clínica rigurosa protege a las pacientes tanto como una buena técnica quirúrgica: transparencia ética, análisis preregistrado y reporte honesto valen mucho más que un valor p artificialmente pequeño.",
            },
            "tarjetas": [
                card("¿Qué norma oficial mexicana prohíbe recolectar expedientes para tesis antes de obtener aprobación de comités éticos?", "NOM-012-SSA3-2012 (junto con la Ley General de Salud y su Reglamento en Materia de Investigación para la Salud)."),
                card("¿Qué actualización clave destaca la Declaración de Helsinki 2024 respecto a poblaciones tradicionalmente excluidas?", "Promueve inclusión ética responsable con mitigación de riesgos (como gestantes y lactantes), acceso posestudio a beneficios, transparencia y registro público prospectivo."),
                card("En el cálculo muestral convencional de una tesis comparativa, ¿qué valores de error alfa y potencia suelen elegirse?", "Error alfa bilateral de 0.05 y potencia estadística de 80 % (beta 0.20) o 90 % (beta 0.10), añadiendo 10–20 % por posibles pérdidas."),
                card("¿Qué prueba no paramétrica sustituye a la t de Student de muestras independientes ante variables continuas muy asimétricas?", "La prueba U de Mann-Whitney, resumiendo los datos con mediana y rango intercuartílico en lugar de media y desviación estándar."),
                card("En una cohorte donde el desenlace ocurre en 30 % de expuestas y 15 % de no expuestas, ¿por qué no debes reportar el OR como riesgo relativo?", "Porque cuando la incidencia supera 10 %, el odds ratio (2.43) sobrestima el riesgo relativo verdadero (2.0); debe reportarse RR o razón de prevalencias."),
                card("¿Qué ventaja informativa tiene el intervalo de confianza al 95 % sobre el valor p aislado?", "Muestra simultáneamente magnitud del efecto, dirección clínica y precisión estadística; el valor p no distingue relevancia clínica de tamaño muestral grande."),
                card("¿Qué regla práctica orientativa previene sobreajuste al construir un modelo de regresión logística multivariable?", "Contar aproximadamente con al menos diez eventos del desenlace por cada variable predictora incluida en el modelo."),
                card("¿En qué consisten exactamente el p-hacking y el HARKing en análisis clínico?", "P-hacking es repetir análisis o alterar cortes hasta obtener p <0.05; HARKing es plantear hipótesis después de observar resultados presentándolas como a priori."),
                card("¿Qué guía EQUATOR corresponde a estudios observacionales (cohorte, casos y controles, transversal)?", "STROBE (22 ítems), verificando sesgos, participantes, estimadores ajustados con IC 95 % y limitaciones."),
                card("¿Qué actualización de 2025 estandariza el reporte de ensayos clínicos aleatorizados?", "CONSORT 2025 (Hopewell et al., BMJ 2025), que refuerza asignación aleatoria, reporte de daños, protocolo accesible y ciencia abierta."),
                card("¿Qué exige PRISMA 2020 antes y durante una revisión sistemática de la literatura?", "Protocolo registrado (p. ej. PROSPERO), búsqueda reproducible, cribado independiente duplicado, evaluación formal de riesgo de sesgo y diagrama de flujo actualizado."),
                card("¿Qué cuatro requisitos componen los criterios ICMJE de autoría científica legítima?", "Contribución sustancial al diseño/datos/análisis, redacción o revisión crítica, aprobación de la versión final y responsabilidad compartida por la integridad del trabajo."),
            ],
            "preguntas": [
                preg(1, "Un residente pretende extraer datos retrospectivos de 200 partos antes de someter el protocolo al comité de ética porque considera que al ser retrospectivo no requiere revisión. ¿Cuál es la postura normativa en México?", [
                    ("Está permitido si el jefe de servicio firma un permiso verbal en el pase de guardia.", False, "Una autorización verbal interna no sustituye el dictamen formal de comités registrados."),
                    ("Incluso estudios documentales 'sin riesgo' requieren aprobación escrita previa de los comités de investigación y ética según NOM-012-SSA3-2012.", True, "La normativa exige dictamen previo y protección de confidencialidad antes de iniciar recolección; puede autorizarse dispensa de consentimiento si es anonimizado."),
                    ("Solo los ensayos farmacológicos requieren evaluación por comité de ética.", False, "Todo proyecto de investigación en seres humanos o sus registros clínicos requiere evaluación previa."),
                    ("Puede solicitarse la aprobación ética el mismo día de la defensa de tesis en R4.", False, "La aprobación retroactiva es una falta ética que invalida el registro y suele impedir la publicación."),
                ]),
                preg(2, "Al analizar 300 expedientes de inducción laboral, la variable 'duración de fase latente' muestra distribución marcadamente asimétrica a la derecha con valores extremos. ¿Cómo debes resumirla y compararla entre dos grupos independientes?", [
                    ("Media y desviación estándar con prueba t de Student.", False, "La media y la t de Student pierden representatividad y validez ante asimetría pronunciada con extremos."),
                    ("Porcentaje simple con prueba exacta de Fisher.", False, "No corresponde a una variable cuantitativa continua."),
                    ("Mediana y rango intercuartílico con prueba U de Mann-Whitney.", True, "Es el resumen y contraste no paramétrico apropiado para datos continuos no normales en dos grupos independientes."),
                    ("Moda aritmética con coeficiente de correlación de Pearson.", False, "Pearson evalúa relación lineal entre variables continuas, no comparación de ubicación entre dos grupos."),
                ]),
                preg(3, "En un estudio de casos y controles sobre rotura uterina se encuentra un odds ratio ajustado de 4.2 (IC 95 %: 0.9 a 19.8; p = 0.068). ¿Cómo debe interpretarse correctamente?", [
                    ("Demuestra de forma concluyente que el factor no produce ningún incremento de riesgo.", False, "Ausencia de significancia estadística con muestra pequeña e intervalo tan amplio no equivale a ausencia de efecto (riesgo de error tipo II)."),
                    ("El estimador sugiere posible asociación, pero existe amplia imprecisión e incertidumbre estadística compatible tanto con ligera reducción como con gran aumento de riesgo.", True, "El IC 95 % amplio revela potencia limitada; debe interpretarse cautelosamente junto con plausibilidad clínica."),
                    ("Debe eliminarse el 10 % de los controles hasta lograr que p caiga por debajo de 0.05.", False, "Manipular la muestra para forzar significancia constituye p-hacking y fraude científico."),
                    ("Confirma un riesgo relativo exactamente igual a 4.2 para la población general.", False, "El intervalo incluye la nulidad y además debe evitarse igualar causalidad sin control de sesgos."),
                ]),
                preg(4, "Un tesista corre 25 comparaciones de subgrupos no planeadas hasta que 'mes de nacimiento' resulta asociado a preeclampsia con p = 0.03 y lo destaca como hallazgo principal predefinido. ¿Qué sesgo o mala práctica cometió?", [
                    ("Sesgo de desgaste diferencial por pérdida de seguimiento.", False, "No se relaciona con abandonos sino con multiplicidad y manipulación analítica."),
                    ("Sesgo de memoria por recolección retrospectiva.", False, "Las fechas de nacimiento son objetivas; el problema radica en la prueba múltiple no ajustada."),
                    ("P-hacking y HARKing, incrementando drásticamente la tasa de falsos positivos por azar.", True, "Múltiples pruebas no previstas sin corrección inflan el error alfa global; presentarlas como hipótesis previa constituye HARKing."),
                    ("Colinealidad perfecta entre variable dependiente e independiente.", False, "El problema descrito es multiplicidad estadística y reporte selectivo, no colinealidad."),
                ]),
                preg(5, "¿Qué modelo multivariable es el más apropiado cuando el desenlace primario es el tiempo transcurrido desde la ruptura prematura de membranas hasta el inicio de trabajo de parto o infección intraamniótica, existiendo datos censurados?", [
                    ("Regresión de riesgos proporcionales de Cox (reportando hazard ratio con IC 95 %).", True, "El análisis de supervivencia y Cox manejan adecuadamente el tiempo al evento y la censura de pacientes."),
                    ("Prueba exacta de Fisher sin ajuste temporal.", False, "Ignora el tiempo al evento, los censurados y las covariables confusoras."),
                    ("ANOVA de un factor para muestras pareadas.", False, "No maneja datos de tiempo al evento censurados ni múltiples predictores simultáneos."),
                    ("Prueba chi cuadrada de independencia únicamente.", False, "Solo contrasta proporciones dicotómicas crudas sin tiempo ni ajuste multivariable."),
                ]),
                preg(6, "¿Cuál de las siguientes parejas asocia correctamente el diseño de investigación con su guía de reporte EQUATOR vigente?", [
                    ("Ensayo clínico aleatorizado — STROBE.", False, "STROBE aplica exclusivamente a estudios observacionales."),
                    ("Cohorte retrospectiva — CONSORT 2025.", False, "CONSORT 2025 es para ensayos clínicos aleatorizados."),
                    ("Serie de casos observacional — PRISMA 2020.", False, "PRISMA 2020 aplica a revisiones sistemáticas y metaanálisis, no a series primarias."),
                    ("Revisión sistemática con metaanálisis — PRISMA 2020.", True, "PRISMA 2020 estandariza revisiones sistemáticas, búsqueda reproducible, riesgo de sesgo y diagrama de flujo."),
                ]),
                preg(7, "En una cohorte obstétrica donde se evalúa si la anemia materna causa parto pretérmino, se observa que el nivel socioeconómico bajo se asocia tanto con anemia como con parto pretérmino sin estar en el medio de la vía biológica anemia→parto. ¿Qué papel juega el nivel socioeconómico?", [
                    ("Variable mediadora obligatoria que jamás debe ajustarse.", False, "Una mediadora estaría dentro de la vía causal intermedia; aquí es antecedente común."),
                    ("Error aleatorio puro que desaparece automáticamente al aumentar la muestra.", False, "La confusión es un sesgo sistemático que persiste por grande que sea la muestra."),
                    ("Variable confusora que requiere control mediante diseño o ajuste multivariable.", True, "Se asocia tanto con exposición como con desenlace fuera de la cadena causal intermedia, distorsionando el efecto crudo."),
                    ("Desenlace secundario subrogado de la anemia.", False, "No es consecuencia de la anemia ni parte del evento obstétrico final."),
                ]),
                preg(8, "¿Qué práctica respecto al uso de inteligencia artificial generativa en la elaboración de tesis de residencia resulta éticamente inaceptable?", [
                    ("Utilizarla para revisar ortografía o claridad sintáctica de un párrafo redactado por el autor sin introducir datos personales.", False, "La edición lingüística con datos anonimizados y revisión humana suele ser aceptable si se declara según políticas editoriales."),
                    ("Pedirle sugerencias generales de estructura para organizar los subtítulos de la introducción.", False, "No viola privacidad ni integridad cuando el autor valida contenido y referencias."),
                    ("Subir la base de datos con nombres de pacientes o aceptar citas bibliográficas inventadas sin verificarlas en fuentes primarias.", True, "Compromete confidencialidad sensible y constituye falta grave de integridad académica por fabricación o alucinación de referencias."),
                    ("Consultar explicaciones conceptuales sobre cuándo aplicar U de Mann-Whitney frente a t de Student.", False, "Su uso educativo conceptual supervisado por el tutor no transgrede integridad de datos."),
                ]),
            ],
            "caso": {
                "titulo": "Auditoría metodológica de una tesis de cohorte en Ginecología y Obstetricia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Como R3 presentas el borrador de tu tesis sobre factores asociados a preeclampsia con datos de severidad en 500 embarazadas (incidencia 18 %). Tu protocolo ya cuenta con aprobación escrita del comité de ética, pero el asesor sugiere publicar antes una tabla con nombres e iniciales en un grupo de mensajería para agilizar la revisión y omitir la verificación de datos faltantes. ¿Qué respondes?",
                        "opciones": [
                            {"t": "Rechazas compartir identificadores en mensajería, trabajas exclusivamente con base anonimizada cifrada y auditas valores perdidos y atípicos con diccionario reproducible.", "ok": True, "ir": "n2", "fb": "Correcto: proteges privacidad bajo NOM-012-SSA3-2012 y aseguras calidad y auditabilidad de los datos antes del análisis."},
                            {"t": "Envías el archivo completo con nombres porque solo lo verán cuatro médicos conocidos.", "ok": False, "ir": "n1", "fb": "Incorrecto: los canales de mensajería no son entornos cifrados institucionales y violan confidencialidad de pacientes."},
                            {"t": "Eliminas silenciosamente los expedientes con datos incompletos sin documentar cuántos eran ni comparar características basales.", "ok": False, "ir": "n1", "fb": "Incorrecto: la exclusión no documentada introduce sesgo de selección oculto y reduce transparencia."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras depurar la base, encuentras incidencia de 27 % en obesidad frente a 13.5 % en peso normal. Un compañero sugiere correr además veinte cruces exploratorios para ver si el día de ingreso da p <0.05 y reportar solo el odds ratio multivariable como si fuera 'riesgo exacto'. ¿Qué decisión estadística es la adecuada?",
                        "opciones": [
                            {"t": "Correr los veinte cruces y ocultar los 19 negativos para que la tesis se vea más interesante.", "ok": False, "ir": "n2", "fb": "Incorrecto: eso es p-hacking y reporte selectivo, contrarios a la integridad científica."},
                            {"t": "Reportar los desenlaces preespecificados con intervalos de confianza al 95 %, usar riesgo relativo (o Poisson robusta) dado que la incidencia es >10 % y distinguir claramente cualquier análisis exploratorio.", "ok": True, "ir": "n3", "fb": "Excelente rigor bioestadístico: evitas sobrestimar el riesgo con OR y proteges la tasa de error alfa."},
                            {"t": "Reportar únicamente valores p redondeados sin intervalos de confianza ni medidas de asociación.", "ok": False, "ir": "n2", "fb": "Incorrecto: el valor p aislado no indica magnitud ni precisión clínica del hallazgo."},
                        ],
                    },
                    "n3": {
                        "texto": "El análisis multivariable queda sólido y el borrador está listo para someterse al comité tutorial y posteriormente a revista indexada. ¿Qué guía de reporte usas para verificar el manuscrito final?",
                        "opciones": [
                            {"t": "No utilizas ninguna lista de cotejo porque los estudios locales no necesitan estándares internacionales.", "ok": False, "ir": "n3", "fb": "Incorrecto: las guías EQUATOR mejoran transparencia y aceptación editorial en cualquier hospital o país."},
                            {"t": "Usas PRISMA 2020 porque se revisaron expedientes clínicos de años previos.", "ok": False, "ir": "n3", "fb": "Incorrecto: PRISMA 2020 es exclusivo para revisiones sistemáticas de literatura, no cohortes de pacientes."},
                            {"t": "Aplicas los 22 ítems de STROBE (diagrama de elegibilidad, control de confusión, IC 95 %, limitaciones) y verificas autoría según criterios ICMJE.", "ok": True, "ir": "fin", "fb": "Cierre perfecto: tesis rigurosa, transparente, ética y lista para titulación y publicación arbitrada."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Aplicaste protección de datos conforme a NOM-012-SSA3-2012 y Helsinki 2024, depuración reproducible, elección correcta de RR frente a OR en desenlaces frecuentes, prevención de p-hacking y reporte STROBE.",
                    },
                },
            },
            "guias": [
                {"nombre": "CONSORT 2025 Statement — Updated guideline for reporting randomised trials (Hopewell et al., BMJ)", "anio": 2025, "url": "https://doi.org/10.1136/bmj-2024-081123"},
                {"nombre": "PRISMA 2020 Statement — Updated guideline for reporting systematic reviews (Page et al., BMJ)", "anio": 2021, "url": "https://doi.org/10.1136/bmj.n71"},
                {"nombre": "STROBE Statement — Reporting observational studies in epidemiology (von Elm et al., Lancet)", "anio": 2007, "url": "https://doi.org/10.1016/S0140-6736(07)61602-X"},
                {"nombre": "Asociación Médica Mundial — Declaración de Helsinki (revisión 2024)", "anio": 2024, "url": "https://www.wma.net/policies-post/wma-declaration-of-helsinki/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b7-seguridad-paciente-obstetricia",
            "numero": 4,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Seguridad del paciente en obstetricia",
            "subtitulo": "Sistemas de alta confiabilidad en salas de labor y quirófano: Acciones Esenciales para la Seguridad del Paciente (CSG/DOF 2023), paquetes clínicos AIM y OMS/FIGO/ICM 2025 para HPP, sepsis, MgSO4 y cesárea perimortem, comunicación SBAR/I-PASS, ACR, AMFE, cultura justa, divulgación (ACOG CO 681) y segunda víctima",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Arquitectura de seguridad obstétrica para R3: ocho Acciones Esenciales 2023 en sala de parto, paquetes de respuesta rápida para HPP 2025 y sepsis, análisis proactivo AMFE y reactivo ACR bajo modelo del queso suizo, comunicación cerrada en urgencias y cultura justa con apoyo a la segunda víctima",
            "preguntaInicial": "Durante una guardia nocturna ocurre una hemorragia posparto masiva con retraso de 22 minutos para activar banco de sangre porque nadie cuantificó la pérdida acumulada ni utilizó comunicación en circuito cerrado; además se administró oxitocina en bolo rápido causando hipotensión y se identificó confusión de expediente entre dos pacientes con apellidos similares. ¿Cómo clasificas las fallas latentes, qué paquete inmediato implementas y cómo conduces el análisis causa raíz y la divulgación a la familia?",
            "resumen": {
                "intro": "La obstetricia opera en un entorno de alta incertidumbre y margen estrecho para el error, donde una falla de comunicación o un retraso terapéutico compromete simultáneamente dos vidas. Las muertes maternas evitables rara vez nacen de incompetencia individual aislada: suelen emerger de fallas latentes de diseño, fatiga, falta de estandarización y silos jerárquicos. El residente R3 asume liderazgo operativo en tococirugía para integrar las Acciones Esenciales para la Seguridad del Paciente (CSG 2023), paquetes clínicos basados en evidencia y cultura justa no punitiva.",
                "secciones": [
                    {
                        "titulo": "Acciones Esenciales para la Seguridad del Paciente (CSG 2023) en obstetricia",
                        "rotulos": [
                            "Identificación inequívoca madre-recién nacido",
                            "Comunicación efectiva y traspaso estructurado",
                            "Medicamentos de alto riesgo y pausa quirúrgica",
                            "Infecciones, caídas, eventos y cultura",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b7-svg-seguridad-obstetricia",
                            "Resumen de seguridad obstétrica: ocho Acciones Esenciales CSG 2023, paquetes críticos (HPP OMS/FIGO/ICM 2025, sepsis, MgSO4 y AHA), análisis ACR/AMFE y divulgación empática.",
                        ),
                        "puntos": [
                            "El CSG actualizó en junio de 2023 (DOF) las ocho Acciones Esenciales para la Seguridad del Paciente de observancia obligatoria en hospitales públicos y privados. En obstetricia, la Acción 1 exige al menos dos identificadores (nombre completo y fecha de nacimiento, nunca número de cama ni diagnóstico) antes de administrar fármacos, transfundir, tomar muestras o realizar procedimientos, evitando intercambios graves entre pacientes homónimas o dentro del binomio madre-recién nacido en alojamiento conjunto.",
                            "La Acción 2 exige la técnica leer-repetir-confirmar ante indicaciones verbales de urgencia o resultados críticos (fibrinógeno, potasio, plaquetas, hemoglobina) y traspasos estructurados al cambio de turno. Los relevos estandarizados SBAR (Situación, Antecedentes, Evaluación, Recomendación) o I-PASS previenen omisiones letales como dosis antibióticas pendientes, progresión del partograma, balance hídrico bajo sulfato de magnesio o alertas activas de preeclampsia con severidad.",
                            "La Acción 3 protege medicamentos de alto riesgo en tococirugía (oxitocina, sulfato de magnesio, heparinas, insulina y electrolitos concentrados) mediante etiquetado claro, separación física y doble verificación independiente antes de preparar o infundir. La Acción 4 impone verificación preoperatoria y tiempo fuera en cesárea, legrado o laparotomía confirmando identidad, profilaxis antibiótica, alergias, disponibilidad sanguínea e instrumental completo.",
                            "Las Acciones 5 a 8 completan la red protectora: higiene de manos en los cinco momentos de la OMS y paquetes contra infecciones asociadas a atención sanitaria (endometritis, herida quirúrgica, sonda urinaria), prevención de caídas durante deambulación posparto o bajo bloqueo neuroaxial y sulfato de magnesio, registro confidencial y análisis de cuasifallas o eventos adversos, y medición periódica de cultura de seguridad institucional.",
                        ],
                    },
                    {
                        "titulo": "Paquetes de seguridad materna (AIM) y metas críticas en emergencias obstétricas",
                        "rotulos": [
                            "HPP 2025: diagnóstico objetivo y primera hora",
                            "Sepsis obstétrica y preeclampsia segura",
                            "Restricciones farmacológicas de seguridad",
                            "Paro materno y cesárea perimortem 4/5 min",
                        ],
                        "puntos": [
                            "Los paquetes AIM estandarizan cuatro dominios: preparación, reconocimiento temprano, respuesta coordinada y aprendizaje posterior. En hemorragia posparto, la guía consolidada OMS/FIGO/ICM 2025 establece diagnóstico objetivo mediante cuantificación gravimétrica o bolsas graduadas: pérdida >=300 mL con inestabilidad hemodinámica o >=500 mL acumulada en 24 h; el manejo inicial incluye oxitocina 20–40 UI/1,000 mL IV lenta (evitando bolo rápido) y ácido tranexámico 1 g IV <3 h.",
                            "En sepsis obstétrica (SMFM Consult 47): reanimación con bolo inicial de 1–2 L de cristaloide balanceado vigilando edema pulmonar, antibióticos empíricos de amplio espectro en <1 h y norepinefrina como vasopresor de primera línea si persiste hipotensión. En preeclampsia con severidad, ajusta sulfato de magnesio a 1 g/h o suspende si creatinina >1.1 mg/dL o diuresis <30 mL/h, verificando reflejos y frecuencia respiratoria.",
                            "Prevención farmacológica: AAS 150 mg/noche sem 12 (<16) a 36 (GPC-IMSS-028-22, FIGO, ISSHP; ACOG/USPSTF 81 mg). Evita AINEs desde sem 20 (FDA 2020) y contraindicados >sem 30; evita tramadol en lactancia (FDA 2017, Grupo II).",
                            "En paro materno >=20 sem (AHA): compresiones con desplazamiento uterino izquierdo continuo, sin monitores fetales, y decisión de cesárea perimortem al minuto 4 para nacimiento <5 min en el sitio del paro, priorizando retorno venoso materno.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa una paciente de 29 semanas con sepsis urinaria, hipotensión (TA 78/42 mmHg), lactato de 4.8 mmol/L y creatinina de 1.4 mg/dL que además recibe MgSO4 por preeclampsia previa. ¿Qué tres acciones críticas de seguridad ejecutas en la primera hora?",
                            "respuesta": "1) Reanimación con bolo inicial de 1–2 L de cristaloide vigilando sobrecarga, antibióticos IV de amplio espectro en <1 hora e inicio de norepinefrina si persiste hipotensión (SMFM Consult 47); 2) ajustar mantenimiento de MgSO4 a 1 g/h o suspenderlo por Cr >1.1 mg/dL vigilando reflejos y respiración; 3) activar comunicación cerrada SBAR con terapia intensiva y neonatología.",
                        },
                    },
                    {
                        "titulo": "Modelo del queso suizo, ACR, AMFE y taxonomía de eventos de seguridad",
                        "rotulos": [
                            "Cuasifalla, evento adverso y evento centinela",
                            "Fallas activas frente a condiciones latentes",
                            "Análisis causa raíz (ACR) retrospectivo",
                            "AMFE prospectivo antes de que ocurra el daño",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Metodología complementaria de análisis de riesgo hospitalario: AMFE prospectivo para priorizar barreras y ACR retrospectivo con diagrama de Ishikawa para eliminar causas raíz.",
                        ),
                        "puntos": [
                            "Se distinguen tres categorías: cuasifalla (detectada antes de alcanzar a la paciente), evento adverso (daño atribuible a la atención) y evento centinela (muerte inesperada, daño permanente grave o confusión de RN). Registrar solo centinelas oculta decenas de cuasifallas preventivas.",
                            "El modelo del queso suizo (Reason) explica cómo fallas activas al pie de cama se alinean con condiciones latentes (fatiga nocturna, ámpulas similares, falta de carro rojo o jerarquía intimidante) para atravesar barreras y dañar a la paciente.",
                            "El ACR es retrospectivo tras un evento grave, sin buscar culpables: usa línea temporal, cinco porqués y diagrama de Ishikawa para instalar barreras fuertes (funciones forzadas, rediseño físico) en vez de exhortaciones débiles como 'tener más cuidado'.",
                            "El AMFE es prospectivo antes del daño: mapea pasos críticos, calcula número de prioridad de riesgo (NPR = severidad x ocurrencia x detectabilidad) y rediseña primero los puntos más peligrosos antes de abrir procesos nuevos.",
                        ],
                    },
                    {
                        "titulo": "Factores humanos, trabajo en equipo, simulación clínica y briefing/debriefing",
                        "rotulos": [
                            "Comunicación en circuito cerrado y TeamSTEPPS",
                            "Pausa de seguridad y liderazgo en código rojo",
                            "Simulacros in situ de alta fidelidad",
                            "Debriefing clínico inmediato no punitivo",
                        ],
                        "puntos": [
                            "Más del sesenta por ciento de los eventos centinela obstétricos involucran fallas de comunicación y trabajo en equipo, no desconocimiento fisiopatológico. El marco TeamSTEPPS aporta herramientas concretas: briefing inicial al arranque de la guardia para repartir roles, rondas rápidas (huddles) cuando cambia el estado de una paciente crítica, comunicación en circuito cerrado (orden nominal, repetición verbal y confirmación al ejecutarse) y llamada de atención asertiva con la regla CUS (preocupado, incómodo, seguridad comprometida).",
                            "Durante una emergencia obstétrica —como distocia de hombros, eclampsia o código rojo— la saturación cognitiva provoca visión en túnel y pérdida de noción del tiempo. Asignar roles claros en voz alta (líder sin tareas manuales, cronometrador, encargado de vía aérea, accesos venosos, medicación y registro exacto) transforma el caos en coreografía clínica. El residente R3 suele dirigir el código hasta el arribo del adscrito, manteniendo tono firme, sereno y respetuoso.",
                            "Los simulacros in situ dentro de la misma sala de tococirugía o quirófano superan ampliamente a las clases teóricas pasivas: descubren fallas latentes invisibles como falta de llave para el botiquín de misoprostol, ausencia de manguito bariátrico, desconocimiento del teléfono directo de banco de sangre o desconexión de tomas de oxígeno. Cada simulacro se repite periódicamente en equipos reales mixtos (médicos, enfermería, anestesiología, camilleros y pediatría).",
                            "Tras cada emergencia real o simulacro debe realizarse un debriefing cálido de cinco a diez minutos enfocado en tres preguntas: qué funcionó bien, qué debe mejorar el sistema y qué acción concreta asumimos en la siguiente guardia. Prohibir reproches públicos y documentar hallazgos de insumos o procesos convierte la adrenalina de una complicación resuelta en aprendizaje organizacional duradero y cohesión interdisciplinaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un ACR tras confusión entre ámpulas de oxitocina y otro medicamento parecido en la charola de anestesia, alguien propone como única medida 'poner un cartel de tengan más cuidado y sancionar al interno'. ¿Por qué falla esa solución?",
                            "respuesta": "Según la jerarquía de efectividad de intervenciones de seguridad, carteles y exhortaciones verbales son medidas débiles que dependen de memoria bajo estrés; sancionar inhibe futuros reportes. Una acción fuerte elimina la falla latente: estandarizar presentación diferenciada, etiquetado con alerta visual, ubicación física separada, bombas inteligentes y doble verificación independiente.",
                        },
                    },
                    {
                        "titulo": "Cultura justa, acreditación CSG, divulgación de eventos adversos y segunda víctima",
                        "rotulos": [
                            "Cultura justa: error humano vs conducta temeraria",
                            "Acreditación hospitalaria e indicadores obstétricos",
                            "Divulgación honesta conforme a ACOG CO 681",
                            "Atención psicológica a la segunda víctima",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-acreditacion-csg-modelos",
                            "Integración de estándares de acreditación del Consejo de Salubridad General, gobernanza de calidad, cultura de seguridad y aprendizaje continuo en servicios obstétricos.",
                        ),
                        "puntos": [
                            "Una cultura justa no equivale a impunidad ni a castigo automático: distingue con equidad tres conductas. El error humano inadvertido (desliz o equivocación de buena fe) merece consuelo y rediseño de sistemas; la conducta de riesgo (tomar atajos normalizados como omitir el tiempo fuera por prisa) requiere coaching y remoción de incentivos perversos; únicamente la conducta temeraria (desprecio consciente e injustificable de un riesgo grave) amerita medida disciplinaria formal.",
                            "Los modelos de acreditación y certificación hospitalaria impulsados por el Consejo de Salubridad General en México, alineados con el Plan de Acción Mundial en Seguridad del Paciente 2021–2030 de la OMS, exigen medir indicadores obstétricos reales: razón de mortalidad materna institucional, porcentaje de cumplimiento de cuantificación de hemorragia, tiempo de administración de antibiótico en sepsis, tasa de cesáreas según clasificación de Robson y seguimiento oportuno de cuasifallas reportadas.",
                            "De acuerdo con ACOG Committee Opinion 681, cuando ocurre un evento adverso que causa daño a la paciente o su neonato, la divulgación honesta, temprana y empática constituye un imperativo ético. Debe realizarse en un sitio privado por el médico de mayor jerarquía junto con acompañamiento institucional: exponer hechos verificados sin especular ni culpar colegas, expresar pesar genuino, detallar pasos terapéuticos inmediatos, asegurar investigación exhaustiva y mantener seguimiento continuo.",
                            "Cuando se produce una muerte materna, lesión fetal grave o complicación devastadora, no solo sufre la familia (primera víctima): los médicos, residentes y personal de enfermería involucrados pueden convertirse en 'segunda víctima', desarrollando culpa intensa, insomnio, ansiedad aguda, despersonalización o ideación suicida. Los hospitales seguros cuentan con protocolos de apoyo por pares, relevo temporal de tareas de alto estrés y referencia confidencial a salud mental sin estigma laboral.",
                        ],
                    },
                    {
                        "titulo": "Seguridad quirúrgica en ginecología, trazabilidad y vigilancia posparto segura",
                        "rotulos": [
                            "Prevención de cuerpos extraños y quemaduras",
                            "Prevención de tromboembolismo en cesárea y pelvis",
                            "Sistemas de alerta temprana materna (MEOWS)",
                            "Egreso seguro y signos de alarma comprensibles",
                        ],
                        "puntos": [
                            "En quirófano ginecológico y obstétrico, el conteo estructurado estandarizado de gasas, compresas, agujas e instrumental antes de iniciar, al cerrar cavidad uterina o peritoneo y al concluir piel previene oblito quirúrgico. Ante cualquier discrepancia se detiene el cierre, se inspecciona cavidad y campo completo y se solicita radiografía intraoperatoria antes de despertar a la paciente; también se vigilan posición anatómica para prevenir neuropatías y retorno correcto de placa electroquirúrgica.",
                            "La enfermedad tromboembólica venosa sigue entre las primeras causas de mortalidad materna evitable. Toda paciente hospitalizada o sometida a cesárea requiere estratificación objetiva de riesgo trombótico (factores como obesidad, preeclampsia, hemorragia masiva, infección, cesárea de urgencia, edad >=35 años o trombofilia previa) para indicar deambulación temprana, compresión mecánica y heparina de bajo peso molecular ajustada a peso y momento exacto tras retiro de catéter neuroaxial.",
                            "Las tablas modificadas de alerta temprana materna (MEOWS) identifican deterioro clínico horas antes del paro cardiorrespiratorio al graficar signos vitales en zonas verde, amarilla y roja (frecuencia cardíaca >120 lpm, tensión arterial sistólica <90 o >=160 mmHg, saturación <95 %, frecuencia respiratoria >24/min o alteración mental). Un solo parámetro rojo o dos amarillos obligan evaluación médica inmediata a pie de cama, evitando normalizar taquicardia posparto como 'ansiedad o dolor'.",
                            "El compromiso con la seguridad del paciente culmina con un egreso estructurado: verificar estabilidad clínica, profilaxis anticonceptiva deseada, cita temprana en la primera semana si hubo hipertensión grave, conciliación medicamentosa clara (evitando tramadol en lactancia y respetando ajuste de dosis) y entrega escrita con técnica teach-back de signos de alarma obstétrica —sangrado abundante, fiebre, cefalea intensa, acúfenos, disnea o dolor en pantorrilla— para acudir de inmediato a urgencias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Seis horas después de una cesárea sin incidentes aparentes, una paciente registra FC 128 lpm, TA 94/58 mmHg, FR 26/min y palidez leve, pero la nota de piso indica 'taquicardia por dolor, solo analgésico'. ¿Qué fallo de seguridad detectas y qué haces?",
                            "respuesta": "Se presenta sesgo de anclaje e incumplimiento de criterios de alerta temprana materna (dos o más parámetros rojos/amarillos). Exige evaluación inmediata a pie de cama descartando hemorragia oculta o intraabdominal, hematometra, sepsis o tromboembolia pulmonar, cuantificar pérdida sanguínea, tomar biometría/lactato/cruzadas, asegurar dos vías gruesas e iniciar reanimación guiada sin esperar deterioro mayor.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas y metas críticas de seguridad del paciente en obstetricia",
                    "columnas": ["Herramienta / paquete", "Momento de aplicación", "Meta / umbral clave", "Efecto esperado"],
                    "filas": [
                        ["AESP 1 y 4 (CSG 2023)", "Toda atención y cirugía", "2 identificadores + pausa quirúrgica completa", "Evitar errores de paciente, sitio y medicamento"],
                        ["HPP (OMS/FIGO/ICM 2025)", "Alumbramiento y 24 h", ">=300 mL inestable o >=500 mL; TXA 1 g IV <3 h", "Reducir choque hipovolémico y muerte materna"],
                        ["Sepsis (SMFM Consult 47)", "Primera hora de sospecha", "Bolo 1–2 L + ATB <1 h + norepinefrina 1a línea", "Disminuir progresión a falla multiorgánica"],
                        ["Cesárea perimortem (AHA)", "Paro materno >=20 sem", "Desplazamiento izq.; decisión 4 min / parto <5 min", "Optimizar retorno venoso y reanimación materna"],
                        ["ACR vs AMFE", "Post-evento vs previo", "Barreras sistémicas fuertes (no culpar ni carteles)", "Eliminar causas latentes recurrentes"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir la cuantificación objetiva de pérdida sanguínea posparto o retrasar el uso de ácido tranexámico más de tres horas en hemorragia activa.",
                    "Administrar oxitocina en bolo IV rápido no diluido o mantener infusión de MgSO4 sin ajustar con creatinina >1.1 mg/dL o diuresis <30 mL/h.",
                    "Normalizar taquicardia materna (>120 lpm) o taquipnea (>24/min) posparto como 'ansiedad o dolor' ignorando alertas tempranas MEOWS.",
                    "Sancionar al personal por un error humano inadvertido o proponer únicamente 'más cuidado y carteles' como conclusión de un análisis causa raíz.",
                    "Demorar la decisión de cesárea perimortem más allá de cuatro minutos durante paro materno >=20 semanas intentando trasladar a la paciente a quirófano.",
                ],
                "perlas": [
                    "Las ocho Acciones Esenciales para la Seguridad del Paciente (DOF 2023) son el piso mínimo obligatorio en cada turno obstétrico de México.",
                    "En hemorragia posparto (OMS/FIGO/ICM 2025) cuantifica siempre de manera objetiva: >=300 mL con inestabilidad o >=500 mL en 24 horas activan manejo escalonado sin demora.",
                    "El modelo del queso suizo recuerda que las barreras fuertes (estandarización física, bombas inteligentes, simulación) previenen errores mucho mejor que carteles o regaños.",
                    "La cultura justa diferencia error humano inadvertido (apoyo y rediseño), conducta de riesgo (coaching) y conducta temeraria (sanción); así se protege el reporte de cuasifallas.",
                    "Divulgar un evento adverso con honestidad y empatía (ACOG CO 681) es un deber ético hacia la familia, complementado por soporte psicológico a la segunda víctima.",
                    "Los simulacros in situ con comunicación en circuito cerrado descubren fallas latentes reales antes de que se alineen en una guardia crítica.",
                ],
            },
            "guion": {
                "entrada": "Entramos al tema cuatro: seguridad del paciente en obstetricia. En tococirugía, un sistema confiable salva muchas más vidas que la heroica improvisación de última hora. Hoy uniremos la normativa mexicana 2023, los paquetes de urgencia más recientes y la cultura justa.",
                "puentes": [
                    "Primero aterrizaremos las ocho Acciones Esenciales del Consejo de Salubridad General 2023 en identificación binomio, SBAR, fármacos de alto riesgo y pausa quirúrgica.",
                    "Después integraremos paquetes AIM y metas de oro en HPP 2025, sepsis obstétrica, ajuste renal de MgSO4, restricciones de AINEs/tramadol y cesárea perimortem.",
                    "Enseguida diferenciaremos cuasifalla, evento adverso y centinela, aplicando el modelo del queso suizo mediante ACR retrospectivo y AMFE prospectivo.",
                    "Luego entrenaremos factores humanos con TeamSTEPPS, comunicación en circuito cerrado, simulacros in situ y debriefing rápido no punitivo.",
                    "A continuación abordaremos cultura justa, acreditación CSG, divulgación honesta según ACOG CO 681 y cuidado de la segunda víctima.",
                    "Cerraremos con conteo quirúrgico seguro, tromboprofilaxis, alertas tempranas MEOWS y egreso estructurado con teach-back.",
                ],
                "cierre": "Liderar una guardia en R3 significa crear entornos donde sea fácil hacer lo correcto y difícil cometer un error catastrófico: estandariza, comunica en voz alta y cuida siempre al equipo tras la tormenta.",
            },
            "tarjetas": [
                card("¿Qué dos identificadores exige la Acción Esencial 1 (CSG 2023) antes de administrar fármacos o transfundir en obstetricia?", "Al menos nombre completo y fecha de nacimiento; nunca número de cama, habitación ni diagnóstico clínico."),
                card("En hemorragia posparto, ¿qué umbral diagnóstico y tiempos terapéuticos establece OMS/FIGO/ICM 2025?", "Pérdida objetiva >=300 mL con inestabilidad hemodinámica o >=500 mL en 24 h; oxitocina 20–40 UI/1,000 mL IV lenta y ácido tranexámico 1 g IV en menos de 3 h."),
                card("En sepsis obstétrica (SMFM Consult 47), ¿cuál es el bolo inicial, ventana antibiótica y vasopresor de primera línea?", "Bolo inicial de 1–2 L de cristaloide balanceado con vigilancia hemodinámica/pulmonar, antibióticos de amplio espectro en <1 h y norepinefrina de primera línea."),
                card("¿Qué parámetros obligan a ajustar o suspender infusión de sulfato de magnesio (ACOG PB 222)?", "Creatinina sérica >1.1 mg/dL o diuresis <30 mL/h: bajar mantenimiento a 1 g/h o suspender de inmediato, vigilando reflejos y respiración >=12/min."),
                card("¿Cuál es la regla de tiempos de la AHA para cesárea perimortem en paro materno >=20 semanas?", "Desplazamiento uterino izquierdo continuo; decidir histerotomía de reanimación al minuto 4 para lograr el nacimiento antes del minuto 5 en el mismo sitio del paro."),
                card("¿Qué diferencia a una cuasifalla de un evento adverso y de un evento centinela?", "Cuasifalla se detiene antes de alcanzar al paciente; evento adverso causa daño no intencional atribuible a la atención; centinela implica muerte inesperada, daño permanente grave o confusión de RN."),
                card("¿Cómo difieren el Análisis Causa Raíz (ACR) y el Análisis de Modo y Efecto de Falla (AMFE)?", "ACR es retrospectivo tras un evento grave para hallar fallas latentes; AMFE es prospectivo antes del daño para priorizar riesgos mediante puntaje NPR y rediseñar pasos críticos."),
                card("En jerarquía de seguridad del paciente, ¿por qué los carteles y regaños son intervenciones débiles?", "Porque dependen de memoria humana bajo estrés; las intervenciones fuertes usan barreras físicas, automatización, funciones forzadas y estandarización."),
                card("¿Qué tres categorías de conducta distingue la cultura justa para no confundir error con impunidad?", "Error humano inadvertido (consuelo y rediseño), conducta de riesgo (coaching y corrección del sistema) y conducta temeraria consciente (acción disciplinaria)."),
                card("¿Qué establece ACOG Committee Opinion 681 cuando ocurre un evento adverso con daño materno o neonatal?", "Obligación ética de divulgación pronta, honesta, privada y empática con hechos confirmados, expresión genuina de pesar, plan clínico y seguimiento continuo."),
                card("¿A quién se denomina 'segunda víctima' en seguridad obstétrica y qué intervención requiere?", "Al profesional de salud afectado emocionalmente tras un evento grave o muerte materna; requiere apoyo por pares, relevo temporal de alto estrés y referencia confidencial a salud mental."),
                card("¿Qué acción inmediata exige la discrepancia en el conteo de gasas o compresas al cierre de una cesárea?", "Detener el cierre, reexplorar cavidad y campo quirúrgico completo y solicitar radiografía intraoperatoria antes de finalizar la anestesia."),
            ],
            "preguntas": [
                preg(1, "En una hemorragia posparto activa por atonía se registra pérdida cuantificada de 620 mL con FC 118 lpm y TA 94/60 mmHg. De acuerdo con OMS/FIGO/ICM 2025, ¿qué combinación es correcta?", [
                    ("Esperar a superar 1,000 mL para iniciar oxitocina y no aplicar ácido tranexámico en parto vaginal.", False, "OMS/FIGO/ICM 2025 marca intervención desde >=500 mL en 24 h (o >=300 mL con inestabilidad); retrasar eleva morbimortalidad."),
                    ("Aplicar oxitocina 20 UI en bolo IV directo rápido en cinco segundos para lograr contracción inmediata.", False, "El bolo rápido IV de oxitocina produce hipotensión grave, taquicardia e isquemia miocárdica."),
                    ("Activar manejo escalonado inmediato con oxitocina 20–40 UI/1,000 mL IV lenta y ácido tranexámico 1 g IV dentro de las primeras tres horas.", True, "Cumple exactamente la definición y protocolo de primera línea vigente de OMS/FIGO/ICM 2025."),
                    ("Indicar tramadol IV para dolor y diferir la cuantificación hasta el cambio de turno.", False, "Además de carecer de efecto uterotónico, el tramadol debe evitarse en lactancia (alerta FDA 2017)."),
                ]),
                preg(2, "Durante un paro cardiorrespiratorio materno en una gestante de 31 semanas en la sala de urgencias, ¿qué conducta maximiza la supervivencia materna según la guía AHA?", [
                    ("Trasladarla rápidamente en camilla al quirófano del tercer piso antes de iniciar compresiones o considerar incisión.", False, "El traslado interrumpe compresiones y desperdicia minutos críticos; la cesárea perimortem se ejecuta en el mismo lugar del paro."),
                    ("Colocarla en decúbito supino estricto sin desplazar el útero para optimizar acceso a la vía aérea.", False, "La compresión aortocava impide el retorno venoso y hace inefectivas las compresiones torácicas."),
                    ("Mantener desplazamiento uterino izquierdo manual y decidir cesárea perimortem a los cuatro minutos para extraer al feto antes del minuto cinco.", True, "Descomprimir la cava inferior mejora la hemodinamia materna y aumenta drásticamente probabilidad de retorno de circulación espontánea."),
                    ("Auscultar foco fetal durante diez minutos antes de decidir cualquier maniobra invasiva.", False, "La prioridad es reanimación materna inmediata; la monitorización fetal interfiere y retrasa la descompresión aortocava."),
                ]),
                preg(3, "¿Cuál de las siguientes herramientas de seguridad obstétrica se aplica de manera prospectiva antes de que ocurra daño para mapear fallas potenciales y priorizarlas con número de prioridad de riesgo (NPR)?", [
                    ("Análisis Causa Raíz (ACR).", False, "El ACR es retrospectivo y se ejecuta después de que ocurre un evento adverso o centinela."),
                    ("Análisis de Modo y Efecto de Falla (AMFE).", True, "El AMFE evalúa severidad, ocurrencia y detectabilidad antes del incidente para rediseñar proactivamente procesos críticos."),
                    ("Informe de autopsia clínica obligatoria.", False, "Es un estudio post mortem retrospectivo."),
                    ("Declaración judicial de perito externo.", False, "Corresponde al ámbito legal posterior al daño, no a prevención proactiva."),
                ]),
                preg(4, "Tras un error de etiquetado de muestra sanguínea detectado a tiempo antes de transfundir a la paciente (no hubo daño), ¿cómo se clasifica el incidente y cuál es el proceder correcto?", [
                    ("Evento centinela que exige sanción pública inmediata al flebotomista.", False, "No alcanzó a la paciente ni causó daño; castigar impide el reporte preventivo."),
                    ("Incidente irrelevante que no requiere registro ni revisión porque nada ocurrió.", False, "Ignorar cuasifallas oculta riesgos sistémicos graves como una futura reacción transfusional mortal."),
                    ("Complicación fisiológica esperada del embarazo sin relación con seguridad.", False, "Un error de etiquetado es siempre un fallo de proceso, nunca evolución natural."),
                    ("Cuasifalla valiosa que debe reportarse confidencialmente para corregir fallas latentes del sistema de identificación.", True, "Las cuasifallas permiten reforzar barreras antes de que ocurra un evento adverso real."),
                ]),
                preg(5, "Una paciente de 33 semanas en puerperio mediato bajo MgSO4 por preeclampsia severa muestra diuresis de 18 mL/h y creatinina de 1.3 mg/dL. ¿Qué acción de seguridad es obligatoria?", [
                    ("Continuar la infusión a 2 g/h para no perder protección anticonvulsiva.", False, "El MgSO4 se elimina por riñón; mantener la dosis produce toxicidad respiratoria y paro cardíaco."),
                    ("Suspender profilaxis con calcio y administrar AINEs en dosis altas por vía IV para aumentar perfusión.", False, "Los AINEs empeoran lesión renal aguda; en caso de toxicidad el antídoto es gluconato de calcio al 10 %."),
                    ("Reducir mantenimiento a 1 g/h o suspenderlo, evaluar reflejos patelares y frecuencia respiratoria >=12/min y tener gluconato de calcio disponible.", True, "Cumple exactamente la alerta de seguridad renal de ACOG PB 222."),
                    ("Cambiar MgSO4 por tramadol en infusión continua durante la lactancia.", False, "Tramadol no previene eclampsia y está desaconsejado en lactancia por alerta FDA 2017."),
                ]),
                preg(6, "Según la filosofía de cultura justa, ¿cómo debe responder la jefatura ante un residente que comete un desliz involuntario administrando mal una dosis por frascos visualmente idénticos no etiquetados durante una urgencia agotadora?", [
                    ("Expulsión temporal sin revisar el diseño de almacenamiento ni la fatiga de la guardia.", False, "Confunde error humano con conducta temeraria y deja intacto el riesgo para futuras pacientes."),
                    ("Ocultar el incidente para evitar que la familia conozca lo ocurrido.", False, "Viola la ética de divulgación (ACOG CO 681) e impide mejorar el sistema."),
                    ("Brindar apoyo humano, rediseñar almacenamiento/etiquetado con barreras fuertes y divulgar con transparencia si existió daño.", True, "En cultura justa el error inadvertido se aborda con soporte emocional y eliminación de condiciones latentes."),
                    ("Asignarle tres guardias consecutivas adicionales como castigo formativo.", False, "Incrementar fatiga multiplica exponencialmente el riesgo de nuevos errores médicos."),
                ]),
                preg(7, "En la Acción Esencial 2 (CSG 2023), ¿qué práctica garantiza comunicación segura al recibir por teléfono un resultado crítico de fibrinógeno de 120 mg/dL durante una hemorragia obstétrica?", [
                    ("Colgar rápidamente y pedir al familiar que lo anote en un papel.", False, "Involucrar familiares en datos críticos incrementa riesgo de error y viola privacidad."),
                    ("Escribir el valor, leerlo de vuelta en voz alta y obtener confirmación explícita del emisor (leer-repetir-confirmar).", True, "Evita errores de transcripción o audición como confundir 120 con 220 mg/dL en urgencias."),
                    ("Dejar el valor únicamente en memoria hasta que termine la cesárea.", False, "La sobrecarga cognitiva borra cifras numéricas en segundos."),
                    ("Esperar al sistema impreso del turno matutino sin modificar el manejo transfusional.", False, "Un fibrinógeno <200 mg/dL en HPP es urgencia crítica que requiere reposición inmediata."),
                ]),
                preg(8, "Tras una complicación quirúrgica grave durante una cesárea, el residente R2 involucrado presenta insomnio, culpa paralizante y llanto constante dos días después. ¿Qué concepto define este cuadro y qué requiere?", [
                    ("Síndrome de segunda víctima; exige apoyo empático por pares, relevo temporal supervisado y acceso confidencial a atención de salud mental.", True, "Atender al clínico afectado es parte integral de una institución segura y previene errores posteriores y desgaste severo."),
                    ("Falta de vocación médica que debe exhibirse en el pase de visita para fortalecer carácter.", False, "El escarnio público agrava el trauma y deteriora la cultura de seguridad del servicio."),
                    ("Conducta temeraria que impide cualquier forma de acompañamiento psicológico.", False, "Una complicación clínica no implica temeridad ni niega soporte humano."),
                    ("Negligencia intencional irreversible que se resuelve suspendiendo el descanso semanal.", False, "La privación de sueño aumenta errores y empeora síntomas de estrés agudo."),
                ]),
            ],
            "caso": {
                "titulo": "Gestión de crisis y análisis sistémico tras hemorragia posparto y error cercano",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante un turno nocturno saturado, una puérpera sufre atonía uterina con pérdida cuantificada en bolsas graduadas de 750 mL, FC 124 lpm y TA 88/54 mmHg. Al solicitar oxitocina, notas que en la gaveta las ámpulas de oxitocina están mezcladas junto con otro uterotónico y una residente menor grita indicaciones sin destinatario. ¿Cuál es tu acción inmediata como R3 líder?",
                        "opciones": [
                            {"t": "Asumes liderazgo con voz serena, asignas roles claros y comunicación en circuito cerrado, verificas doble la oxitocina (20–40 UI/1,000 mL IV lenta), administras ácido tranexámico 1 g IV (<3 h) y activas código rojo.", "ok": True, "ir": "n2", "fb": "Excelente liderazgo operativo: priorizas estabilización con paquete OMS/FIGO/ICM 2025 y evitas error farmacológico bajo estrés."},
                            {"t": "Interrumpes la reanimación quince minutos para redactar un memorando de queja sobre el acomodo del cajón.", "ok": False, "ir": "n1", "fb": "Incorrecto: en emergencia activa primero se estabiliza a la paciente; la mejora sistémica se hace en debriefing y ACR posterior."},
                            {"t": "Ordenas un bolo IV rápido de oxitocina sin verificar etiqueta ni solicitar ácido tranexámico.", "ok": False, "ir": "n1", "fb": "Incorrecto: el bolo rápido induce hipotensión severa y omitir verificación y TXA vulnera seguridad materna."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente responde favorablemente y se estabiliza en terapia intermedia sin requerir histerectomía. Al revisar los hechos durante el cambio de guardia, descubres que el equipo estuvo a punto de equivocarse de ámpula y que nadie conocía el número directo actualizado del banco de sangre. ¿Qué paso sigue en los siguientes 15 minutos?",
                        "opciones": [
                            {"t": "Omites el tema porque la paciente sobrevivió y reprende en privado a enfermería para que no se sepa.", "ok": False, "ir": "n2", "fb": "Incorrecto: perderías la oportunidad de corregir fallas latentes graves y silenciarías futuros reportes."},
                            {"t": "Realizas un debriefing breve y no punitivo (qué salió bien, qué falló en el sistema, mejora inmediata), registras la cuasifalla farmacológica y apoyas emocionalmente al equipo afectado.", "ok": True, "ir": "n3", "fb": "Acertado: transformas un evento de alto estrés en aprendizaje organizacional real protegiendo la cohesión del equipo."},
                            {"t": "Publicas los nombres del personal en un tablero de avisos para que no repitan el error.", "ok": False, "ir": "n2", "fb": "Incorrecto: contradice cultura justa y fomenta ocultamiento de errores."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente el comité de calidad solicita propuestas concretas de mejora para evitar recurrencia. Además la paciente pregunta con preocupación qué ocurrió exactamente durante su hemorragia. ¿Cuál es la respuesta integral correcta?",
                        "opciones": [
                            {"t": "Negarle detalles a la paciente y colocar solo un letrero que diga 'Cuidado con los medicamentos'.", "ok": False, "ir": "n3", "fb": "Incorrecto: falta transparencia ética y propone una barrera débil que no corrige causas raíz."},
                            {"t": "Brindar divulgación clara y empática (ACOG CO 681) sobre lo ocurrido y su recuperación, e implementar barreras fuertes (carro rojo obstétrico estandarizado, separación física y etiquetado, simulacros in situ y directorio visible de banco de sangre).", "ok": True, "ir": "fin", "fb": "Respuesta sobresaliente de nivel R3: combina ética hacia la paciente con rediseño robusto de sistemas."},
                            {"t": "Culpar en el informe al turno previo para deslindar al equipo nocturno sin proponer acciones preventivas.", "ok": False, "ir": "n3", "fb": "Incorrecto: el enfoque punitivo no modifica las condiciones latentes que provocaron el riesgo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Aplicaste AESP 2023, paquete HPP OMS/FIGO/ICM 2025, comunicación cerrada TeamSTEPPS, debriefing no punitivo, divulgación empática (ACOG CO 681) y acciones sistémicas fuertes.",
                    },
                },
            },
            "guias": [
                {"nombre": "CSG / Secretaría de Salud — Acciones Esenciales para la Seguridad del Paciente (Actualización 2023, DOF)", "anio": 2023, "url": "https://dof.gob.mx/nota_detalle.php?codigo=5692439&fecha=16/06/2023"},
                {"nombre": "OMS/FIGO/ICM — Consolidated guidelines for prevention, diagnosis and treatment of postpartum haemorrhage", "anio": 2025, "url": "https://www.who.int/publications/i/item/9789240115637"},
                {"nombre": "AIM — Alliance for Innovation on Maternal Health: Patient Safety Bundles", "anio": 2024, "url": "https://saferbirth.org/patient-safety-bundles/"},
                {"nombre": "ACOG Committee Opinion No. 681 — Disclosure and Discussion of Adverse Events", "anio": 2016, "url": "https://doi.org/10.1097/AOG.0000000000001816"},
                {"nombre": "OMS — Global Patient Safety Action Plan 2021–2030", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240032705"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r3-b7-docencia-clinica-supervision",
            "numero": 5,
            "anio": "R3",
            "bloque": 7,
            "titulo": "Docencia clínica y supervisión de residentes menores",
            "subtitulo": "Liderazgo docente del residente R3 conforme a NOM-001-SSA-2023: supervisión graduada y actividades profesionales confiables (EPAs), hitos ACGME, microhabilidades al pie de cama (One-Minute Preceptor y SNAPPS), retroalimentación efectiva (R2C2), seguridad psicológica, prevención del desgaste y erradicación del maltrato",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Modelo práctico de docencia clínica y supervisión para ginecoobstetras R3: marco normativo NOM-001-SSA-2023 (80 h/sem), niveles de autonomía y EPAs en obstetricia y cirugía, enseñanza rápida con One-Minute Preceptor y SNAPPS, retroalimentación R2C2 basada en conductas y bienestar residente sin maltrato",
            "preguntaInicial": "A las 03:00 h de una guardia de 24 horas, un residente R1 te presenta apresurado una paciente de 35 semanas con cefalea y cifras de 154/102 mmHg diciendo que 'todo va bien, solo necesita paracetamol'; además notas al R1 irritable, agotado y temeroso de equivocarse tras haber sido humillado en otro servicio. ¿Cómo garantizas primero la seguridad clínica, qué técnica docente rápida aplicas al pie de cama y cómo otorgas retroalimentación constructiva sin reproducir pedagogía punitiva?",
            "resumen": {
                "intro": "Al llegar al tercer año de Ginecología y Obstetricia se produce una transición decisiva: además de perfeccionar destrezas quirúrgicas y perinatales propias, el residente R3 asume responsabilidad directa en la formación y supervisión cotidiana de internos, R1 y R2. En México, la enseñanza clínica en residencias está regulada por la NOM-001-SSA-2023, y la evidencia educativa demuestra que el aprendizaje ocurre mejor bajo autonomía graduada, retroalimentación específica basada en hechos observables y ambientes psicológicamente seguros donde pedir ayuda oportunamente protege a las pacientes.",
                "secciones": [
                    {
                        "titulo": "Marco normativo mexicano (NOM-001-SSA-2023) y rol docente del residente R3",
                        "rotulos": [
                            "Jornada máxima y guardias en NOM-001-SSA-2023",
                            "Supervisión presencial y progresión académica",
                            "Responsabilidad compartida sin abandono",
                            "Integridad ética y modelo de rol profesional",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b7-svg-docencia-gyo-r3",
                            "Esquema rector de docencia en R3: límites de jornada NOM-001-SSA-2023, supervisión graduada con EPAs e hitos ACGME, enseñanza al pie de cama (One-Minute Preceptor/SNAPPS) y feedback R2C2.",
                        ),
                        "puntos": [
                            "La NOM-001-SSA-2023 (DOF 19/03/2024) regula las residencias médicas en México: límite máximo de 80 horas semanales promedio, máximo dos guardias por semana con al menos tres días de intervalo entre ellas, y condiciones dignas de descanso, alimentación y espacios académicos protegidos para evitar fatiga asistencial.",
                            "Toda residencia es un proceso educativo estructurado en establecimientos asistenciales, jamás mano de obra sin tutela. Exige supervisión permanente acorde al grado académico y competencia demostrada, programa operativo anual, sesiones académicas protegidas y evaluación periódica documentada; la sobrecarga crónica multiplica eventos adversos obstétricos y errores de prescripción.",
                            "En tococirugía y piso, el R3 sirve de puente entre el médico adscrito y residentes menores (R1, R2 e internos de pregrado). Supervisar implica verificar decisiones críticas —indicaciones de cesárea, interpretación de cardiotocografía, prescripción segura de sulfato de magnesio o antihipertensivos— acompañar procedimientos iniciales y escalar sin demora al adscrito cuando la complejidad rebasa su propio nivel.",
                            "El currículo oculto pesa más que las aulas: cómo el R3 saluda, solicita consentimiento, responde ante complicaciones y trata a enfermería moldea a la cohorte menor. Modelar respeto, evidencia y autocuidado educa cada día.",
                        ],
                    },
                    {
                        "titulo": "Supervisión graduada, Actividades Profesionales Confiables (EPAs) e hitos ACGME",
                        "rotulos": [
                            "Cinco niveles de confianza (ten Cate)",
                            "Diferencia entre competencia e hito observable",
                            "Aplicación de EPAs en obstetricia y quirófano",
                            "Cuándo asumir el control sin humillar",
                        ],
                        "puntos": [
                            "Las EPAs (ten Cate, AMEE Guide 99) traducen competencias en tareas obstétricas confiadas gradualmente en cinco niveles: 1 observa, 2 supervisión directa presencial, 3 indirecta disponible, 4 independiente con revisión posterior y 5 supervisa a otros.",
                            "Los Hitos (Milestones) ACGME/ACOG/ABOG evalúan progresión en seis dominios: atención al paciente, conocimiento, aprendizaje práctico, comunicación, profesionalismo y sistemas. La autonomía se gana con desempeño seguro reproducible, nunca solo por antigüedad.",
                            "En cesárea electiva, un R1 inicia apertura y extracción bajo supervisión directa; un R2 avanza en histerorrafia guiada; el R3 supervisa con respaldo del adscrito, reservando casos complejos (acretismo, adherencias) para mayor jerarquía.",
                            "Pacta antes de entrar metas claras y una señal serena de relevo ('permutemos para mostrarte este ángulo y al cierre retomas tú'); explica el ajuste técnico al salir sin avergonzar al aprendiz.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un R2 con experiencia en diez partos eutócicos te solicita atender solo sin presencia tuya un parto con antecedente de distocia de hombros previa y feto estimado de 4,100 g. ¿Qué nivel de supervisión asignas según EPAs?",
                            "respuesta": "Supervisión directa presencial (nivel 2), además de alertar al adscrito y preparar el equipo completo. El número previo de partos normales no confiere autonomía independiente frente a un escenario de alto riesgo; la confianza graduada siempre se ajusta a la complejidad del caso específico.",
                        },
                    },
                    {
                        "titulo": "Enseñanza clínica al pie de cama: One-Minute Preceptor y método SNAPPS",
                        "rotulos": [
                            "Cinco microhabilidades One-Minute Preceptor",
                            "Beneficios de preguntar antes de dictar",
                            "Modelo SNAPPS liderado por el aprendiz",
                            "Enseñanza breve en guardias de alta demanda",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-docencia-pie-cama",
                            "Estrategias de docencia clínica al pie de cama: microhabilidades de One-Minute Preceptor, método SNAPPS y preguntas de alto valor diagnóstico durante el pase de visita.",
                        ),
                        "puntos": [
                            "La ausencia de tiempo en guardias saturadas no impide enseñar con excelencia cuando se dominan microherramientas estructuradas. El modelo One-Minute Preceptor (OMP) condensa la docencia en cinco pasos breves: primero pedir al menor comprometerse con un diagnóstico o plan; segundo indagar la evidencia que respalda su razonamiento; tercero enseñar una regla general aplicable a casos futuros; cuarto reforzar conductas correctas específicas; y quinto corregir errores puntuales con respeto y precisión.",
                            "La mayoría de los residentes mayores salta directamente al diagnóstico y la orden terapéutica, robando al menor la oportunidad cognitiva de razonar. Preguntar '¿qué datos te apoyan preeclampsia con severidad y qué descartarías primero?' revela en treinta segundos vacíos conceptuales peligrosos (como desconocer criterios de daño a órgano blanco o ajuste renal de MgSO4) que de otro modo permanecerían ocultos hasta provocar un evento adverso nocturno.",
                            "El modelo SNAPPS resulta ideal con residentes R2 o internos avanzados en consulta externa o piso porque transfiere el protagonismo al aprendiz en seis pasos: Resumir brevemente el caso (Summarize), Reducir el diferencial a dos o tres posibilidades (Narrow), Analizar comparando alternativas (Analyze), Sondear dudas concretas al tutor (Probe), Planear manejo inicial (Plan) y Seleccionar un tema de lectura focalizado para revisar después (Select).",
                            "En entornos de urgencia obstétrica (como código rojo o eclampsia), la enseñanza socrática extensa cede inmediatamente paso a órdenes claras y seguridad prioritaria; la discusión pedagógica se reserva para un debriefing de cinco minutos al estabilizar a la paciente. Integrar pequeñas perlas basadas en guías vigentes —una sola regla clara por caso en lugar de una cátedra interminable— mejora significativamente la retención real al final de una jornada de veinticuatro horas.",
                        ],
                    },
                    {
                        "titulo": "Retroalimentación constructiva (R2C2, Pendleton) y evaluación justa",
                        "rotulos": [
                            "Oportunidad, privacidad y foco conductual",
                            "Modelo R2C2 para mensajes difíciles",
                            "Evaluación directa observada (Mini-CEX / OSATS)",
                            "Mitigación de sesgos evaluativos comunes",
                        ],
                        "puntos": [
                            "Decirle a un residente 'vas muy bien' o 'tienes que echarle más ganas' carece de valor formativo porque no especifica qué repetir ni qué cambiar. La retroalimentación efectiva cumple cuatro condiciones: es oportuna (mientras el recuerdo está fresco), se entrega en privado cuando contiene áreas críticas, describe conductas observables específicas (nunca etiquetas sobre la personalidad) y cierra con un plan concreto verificable en la siguiente guardia.",
                            "Para retroalimentación de mayor peso o desempeño deficiente destaca el modelo R2C2: construir Relación y clima de confianza primero; explorar Reacciones emocionales del residente frente al desempeño observado; comprender el Contenido objetivo comparándolo con estándares o hitos; y Co-diseñar un plan de aprendizaje alcanzable con fecha de seguimiento. A diferencia de la técnica del 'sándwich' artificial (elogio-crítica-elogio), R2C2 fomenta reflexión genuina sin confundir ni suavizar en exceso el mensaje clínico.",
                            "Para evaluar de manera objetiva en Ginecología y Obstetricia se combinan instrumentos de observación directa en el lugar de trabajo: Mini-CEX (razonamiento, exploración y comunicación en diez a quince minutos), DOPS u OSATS (listas estructuradas para habilidades técnicas como sutura de desgarro perineal, colocación de DIU o reparación de histerotomía) y registro sistemático de reflexiones en portafolio. Observar directamente evita evaluar únicamente con base en la impresión global de la presentación verbal.",
                            "Los evaluadores inexpertos caen con facilidad en sesgos conocidos: efecto halo (calificar todo excelente porque el residente es simpático), efecto de recencia (valorar solo el último turno), sesgo de lenidad o severidad extrema y sesgos implícitos por género u origen académico. Registrar notas breves contemporáneas a lo largo de la rotación y contrastar criterios concretos con el adscrito asegura evaluaciones justas, útiles y defendibles.",
                        ],
                        "ejercicio": {
                            "pregunta": "Necesitas retroalimentar a un R1 porque omitió revisar plaquetas y creatinina antes de iniciar MgSO4 en una paciente con preeclampsia grave. ¿Qué formulación ejemplifica feedback efectivo frente a feedback destructivo?",
                            "respuesta": "Feedback efectivo (en privado, específico y accionable): 'Antes de hablar de la dosis, ¿cómo te sentiste manejando este caso? Observé que iniciaste MgSO4 sin consultar creatinina ni diuresis; según ACOG PB 222 si Cr >1.1 o diuresis <30 mL/h debemos ajustar a 1 g/h o suspender por riesgo de toxicidad. ¿Qué lista rápida usarás antes de cada infusión en la siguiente guardia?'",
                        },
                    },
                    {
                        "titulo": "Seguridad psicológica, erradicación del maltrato y prevención del desgaste profesional",
                        "rotulos": [
                            "Definición de seguridad psicológica en equipo",
                            "Cero tolerancia al acoso y humillación",
                            "Identificación de agotamiento y depresión",
                            "Mecanismos de apoyo y escalamiento ético",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Articulación entre ética profesional, bienestar del médico residente, calidad de atención basada en valor y erradicación de ambientes hostiles en hospitales escuela.",
                        ),
                        "puntos": [
                            "La seguridad psicológica no significa bajar exigencia académica ni tolerar negligencia: significa cultivar la convicción compartida de que cualquier integrante del equipo puede admitir duda, pedir ayuda temprana, reportar una cuasifalla o señalar un riesgo de seguridad sin temor a humillación ni represalias. Diversos estudios demuestran que los equipos con alta seguridad psicológica detectan más errores oportunamente y logran mejores desenlaces clínicos para las pacientes.",
                            "La cultura histórica del maltrato médico —ridiculizar en el pase de visita, gritar en quirófano, asignar castigos absurdos sin valor formativo o perpetuar hostigamiento y violencia sexual— carece de cualquier sustento pedagógico. De hecho, induce estrés tóxico, bloquea la memoria de trabajo, fomenta ocultamiento de errores clínicos y perpetúa ciclos de violencia hacia pacientes y nuevas generaciones. El R3 debe practicar tolerancia cero y proteger activamente al menor frente a abusos.",
                            "La residencia de Ginecología y Obstetricia conlleva una carga emocional singular por emergencias impredecibles, privación de sueño y pérdidas perinatales. Conviene reconocer signos precoces de síndrome de desgaste profesional (agotamiento emocional, despersonalización hacia las pacientes y baja realización personal), así como síntomas de depresión o riesgo suicida, preguntando genuinamente cómo se encuentra el compañero y promoviendo descansos efectivos, hidratación y respeto a salidas posguardia.",
                            "Cuando un residente menor muestra deterioro abrupto en su rendimiento clínico, ausencias repetidas o señales de crisis emocional, el R3 debe abordar la situación con confidencialidad y empatía, sin diagnosticar ni juzgar, y activar oportunamente a la jefatura de enseñanza, tutoría académica o servicios institucionales de salud mental. El autocuidado y la solicitud temprana de ayuda reflejan madurez profesional y compromiso directo con la seguridad obstétrica.",
                        ],
                    },
                    {
                        "titulo": "Preparación para la transición a R4: liderazgo quirúrgico, conflicto y mentoría",
                        "rotulos": [
                            "Manejo sereno de conflictos interdisciplinarios",
                            "Equilibrio entre enseñanza y eficiencia clínica",
                            "Mentoría estructurada frente a simple jefatura",
                            "Desarrollo docente continuo del futuro R4",
                        ],
                        "puntos": [
                            "En el hospital escuela surgen fricciones cotidianas con enfermería, anestesiología, neonatología o residentes de otras áreas cuando aumenta la presión asistencial. Un liderazgo docente maduro resuelve desacuerdos enfocándose en los hechos clínicos y el beneficio de la paciente —nunca en jerarquías de poder ni ataques personales— escuchando la perspectiva del otro servicio y buscando soluciones compartidas en privado lejos de la cama de la paciente.",
                            "Durante guardias con diez partos y múltiples ingresos, el R3 aprende a equilibrar ritmo asistencial y docencia estratégica: enseñar mientras se prepara el quirófano, revisar una sola duda prioritaria por caso, rotar equitativamente oportunidades quirúrgicas entre R1 y R2 evitando favoritismos y proteger el tiempo mínimo de lectura y sesiones académicas programadas según la NOM-001-SSA-2023.",
                            "Mientras el supervisor verifica tareas y seguridad en el turno, el mentor acompaña la trayectoria global del menor: metas de investigación, habilidades quirúrgicas por consolidar, manejo de estrés y orientación de subespecialidad. Preguntar de forma sincera una vez por mes qué caso lo hizo dudar o qué meta desea alcanzar en la rotación transforma al R3 en un referente profesional respetado mucho después de concluir la residencia.",
                            "Finalmente, enseñar obliga a aprender dos veces: preparar una revisión breve o explicar por qué una guía recomienda ácido acetilsalicílico 150 mg/noche para prevención de preeclampsia o evita tramadol en lactancia consolida el propio conocimiento de cara al examen de certificación del consejo y a la jefatura de residentes en R4. Pedir retroalimentación al propio equipo menor ('¿qué puedo hacer distinto para apoyarlos mejor?') cierra el ciclo virtuoso de mejora docente continua.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el pase de visita, una enfermera y un residente R1 discuten en voz alta frente a una paciente sobre quién omitió administrar la primera dosis de antibiótico en RPM pretérmino. ¿Cómo intervienes como R3?",
                            "respuesta": "Pides calma con tono respetuoso priorizando a la paciente, confirmas de inmediato la administración de la dosis indicada de antibiótico (latencia o triple I según corresponda) y trasladas la conversación a una estación privada para aclarar el fallo de comunicación o registro sin culpar públicamente ni dañar la confianza de la paciente.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas docentes y de supervisión para el residente de GyO R3",
                    "columnas": ["Herramienta / marco", "Cuándo aplicarla", "Pasos clave", "Meta formativa / seguridad"],
                    "filas": [
                        ["NOM-001-SSA-2023", "Organización de guardias", "Máx. 80 h/sem, 2 guardias/sem (>=3 días entre ellas)", "Prevenir fatiga y garantizar tutela académica"],
                        ["EPAs (ten Cate 1–5)", "Asignar procedimientos", "Nivel 1 observa a nivel 5 supervisa según complejidad", "Autonomía graduada segura en tococirugía"],
                        ["One-Minute Preceptor", "Pase rápido de urgencias", "Compromiso, evidencia, regla general, refuerzo y corrección", "Explorar razonamiento en <5 minutos"],
                        ["SNAPPS", "Consulta y piso (R2/MIP)", "Resumir, reducir, analizar, sondear, planear y leer", "Aprendizaje activo centrado en el menor"],
                        ["Modelo R2C2", "Retroalimentación formal", "Relación, Reacciones, Contenido objetivo, Coaching", "Cambios conductuales sin humillación"],
                    ],
                },
                "banderas_rojas": [
                    "Delegar sin supervisión presencial directa procedimientos o pacientes de alto riesgo a residentes menores solo por falta de tiempo en la guardia.",
                    "Ridiculizar, gritar o exhibir errores de un R1 o interno frente a pacientes u otros servicios (destruye seguridad psicológica y oculta futuros fallos).",
                    "Incumplir los límites protectores de jornada y descanso de la NOM-001-SSA-2023 (>80 h/sem o >2 guardias/sem) normalizando agotamiento extremo.",
                    "Otorgar retroalimentación vaga dirigida a la personalidad ('no sirves para esto') en lugar de conductas observables específicas y accionables.",
                    "Ignorar señales de desgaste severo, crisis emocional o riesgo de autolesión en un compañero residente bajo el prejuicio de 'aguantar la presión'.",
                ],
                "perlas": [
                    "La NOM-001-SSA-2023 (DOF 19/03/2024) fija máximo 80 horas semanales y 2 guardias por semana con >=3 días entre ellas, además de supervisión permanente conforme al grado.",
                    "En las EPAs de ten Cate la autonomía se gana por competencia verificada y se recalibra según el riesgo específico de cada paciente, nunca solo por el año de residencia.",
                    "El método One-Minute Preceptor detecta vacíos peligrosos de razonamiento clínico en menos de cinco minutos pidiendo primero al menor comprometerse con un plan.",
                    "La retroalimentación R2C2 en privado, basada en conductas observables y acompañada de una meta concreta, transforma errores en aprendizaje duradero sin humillar.",
                    "La seguridad psicológica exige cero tolerancia al maltrato y multiplica el reporte temprano de dudas y cuasifallas, protegiendo directamente a las pacientes obstétricas.",
                    "Enseñar con calma y rigor consolida el dominio clínico propio: el ejemplo diario del R3 frente a la paciente y el equipo es el currículo más influyente del hospital.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 7 con un tema que transforma tu identidad profesional en este año: docencia clínica y supervisión de residentes menores. En R3 enseñas todos los días —quieras o no— mediante tus decisiones, tu calma bajo presión y la forma en que tratas a quienes aprenden contigo.",
                "puentes": [
                    "Primero revisaremos el marco legal mexicano vigente: la NOM-001-SSA-2023 y tus funciones como puente supervisor entre adscritos y menores.",
                    "Después aterrizaremos los cinco niveles de confianza de las EPAs de ten Cate y los hitos ACGME para dosificar autonomía con seguridad.",
                    "Enseguida entrenaremos microhabilidades rápidas al pie de cama: One-Minute Preceptor para urgencias y SNAPPS para consulta o piso.",
                    "Luego sustituiremos comentarios vagos o regaños por retroalimentación R2C2 estructurada y evaluación directa observada sin sesgos.",
                    "A continuación defenderemos la seguridad psicológica, la erradicación del maltrato médico y la detección temprana de desgaste o crisis emocional.",
                    "Cerraremos con manejo sereno de conflictos interdisciplinarios, mentoría mensual y preparación de liderazgo para tu llegada a R4.",
                ],
                "cierre": "Un gran residente mayor no se mide por cuántos errores señala en público, sino por cuán seguros se sienten sus pacientes y sus compañeros para aprender, pedir ayuda a tiempo y convertirse en mejores ginecoobstetras.",
            },
            "tarjetas": [
                card("¿Qué límites de jornada y guardias fija la NOM-001-SSA-2023 (DOF 19/03/2024) para residencias médicas en México?", "Máximo 80 horas semanales de servicio en promedio y máximo 2 guardias por semana con intervalo mínimo de 3 días entre ellas, además de tutela y supervisión académica."),
                card("¿Qué describen los niveles 1 al 5 de las Actividades Profesionales Confiables (EPAs, ten Cate)?", "1: solo observa; 2: actúa con supervisión directa presencial; 3: supervisión indirecta disponible; 4: práctica independiente con revisión posterior; 5: apto para supervisar a otros."),
                card("¿Cuál es el error más común al asignar autonomía usando hitos ACGME o EPAs en obstetricia?", "Asumir que la autonomía depende solo del año académico o número de partos previos, sin reevaluar el riesgo específico del caso actual."),
                card("¿Cuáles son los cinco pasos del modelo One-Minute Preceptor en el pase rápido de guardia?", "1) Compromiso diagnóstico/plan, 2) indagar evidencia de soporte, 3) enseñar regla general, 4) reforzar lo positivo específico y 5) corregir errores puntuales con respeto."),
                card("¿Qué significan las siglas del método docente SNAPPS liderado por el residente aprendiz?", "Summarize (resumir), Narrow (reducir diferencial), Analyze (analizar), Probe (sondear dudas), Plan (planear) y Select (elegir tema de estudio posterior)."),
                card("¿Qué cuatro etapas componen el modelo de retroalimentación R2C2?", "Relación y clima seguro, Reacciones emocionales del residente, Contenido objetivo comparado con estándares y Co-diseño (Coaching) de un plan de mejora concreto."),
                card("¿Por qué el feedback vago dirigido a la personalidad ('no le echas ganas') carece de valor formativo?", "No describe conductas observables específicas ni señala qué cambiar en el siguiente turno, generando defensividad en lugar de mejora clínica."),
                card("¿Qué ventaja aportan Mini-CEX, DOPS y OSATS frente a la evaluación basada solo en impresión global?", "Utilizan listas estructuradas de observación directa en tiempo real, reduciendo sesgos de halo, recencia o subjetividad."),
                card("¿En qué consiste la seguridad psicológica en un equipo hospitalario escuela?", "Creencia compartida de que cualquier miembro puede admitir dudas, pedir ayuda temprana o reportar riesgos de seguridad sin temer humillación ni represalias."),
                card("¿Por qué el maltrato médico o la humillación pública empeoran la seguridad de la paciente obstétrica?", "Porque el estrés tóxico bloquea memoria de trabajo, inhibe pedir ayuda ante dudas críticas y fomenta el ocultamiento de errores clínicos."),
                card("¿Qué tríada caracteriza al síndrome de desgaste profesional (burnout) en residentes de obstetricia?", "Agotamiento emocional, despersonalización (cinismo hacia pacientes) y baja percepción de realización personal."),
                card("¿Qué conducta ética adopta el R3 cuando detecta un desacuerdo agudo entre un R1 y enfermería frente a una paciente?", "Garantiza primero seguridad y calma frente a la paciente, resuelve la indicación clínica urgente y traslada la aclaración del conflicto a un espacio privado y respetuoso."),
            ],
            "preguntas": [
                preg(1, "De acuerdo con la NOM-001-SSA-2023 publicada en el DOF en marzo de 2024, ¿cuál es el límite máximo establecido de horas semanales y frecuencia de guardias para los médicos residentes en México?", [
                    ("120 horas semanales y tres guardias por semana sin intervalo mínimo.", False, "Supera ampliamente los límites regulatorios de salud laboral y seguridad del paciente."),
                    ("80 horas semanales y máximo dos guardias por semana con al menos tres días de intervalo entre ellas.", True, "Refleja exactamente la norma oficial mexicana vigente que protege formación y seguridad asistencial."),
                    ("60 horas semanales y una guardia quincenal sin actividades docentes.", False, "No corresponde a los topes ni al diseño formativo de la NOM-001-SSA-2023."),
                    ("No existe ningún límite horario porque las residencias carecen de regulación oficial.", False, "La organización y límites de residencias sí están regulados por norma oficial mexicana obligatoria."),
                ]),
                preg(2, "Un residente R1 atiende sin dificultad partos eutócicos de bajo riesgo bajo tu supervisión. Llega una paciente gemelar monocoriónica en labor de 36 semanas. Según el marco de EPAs (ten Cate), ¿qué nivel de supervisión le corresponde en este caso?", [
                    ("Nivel 4: atender completamente solo y comentarlo al día siguiente.", False, "La autonomía en casos simples no se traslada automáticamente a gestaciones gemelares monocoriónicas complejas."),
                    ("Nivel 5: supervisar a un médico interno mientras ejecuta el parto gemelar sin presencia de mayores.", False, "Inapropiado para su nivel de competencia en un caso de alto riesgo."),
                    ("Nivel 2 (supervisión directa presencial) junto con el adscrito, ajustando la confianza a la complejidad del caso.", True, "La progresión EPA siempre depende del riesgo y especificidad de la situación clínica."),
                    ("Exclusión total del quirófano durante toda su residencia para evitar estrés.", False, "Se requiere exposición progresiva supervisada (nivel 1 o 2), no exclusión indefinida."),
                ]),
                preg(3, "En la técnica One-Minute Preceptor aplicada durante una guardia ocupada, ¿cuál es el primer paso que realiza el R3 tras escuchar brevemente el caso presentado por un interno o R1?", [
                    ("Dictar de inmediato la lista completa de órdenes para ahorrar diez segundos.", False, "Impediría evaluar el razonamiento clínico real y perpetuaría pasividad."),
                    ("Pedir al aprendiz que se comprometa con una impresión diagnóstica o plan inicial.", True, "El compromiso inicial permite detectar vacíos de conocimiento y enfocar la enseñanza puntual."),
                    ("Solicitar que escriba una monografía de diez páginas antes de ver a la paciente.", False, "Resulta impráctico en tiempo real y desproporcionado."),
                    ("Exponer sus dudas frente a la paciente y sus familiares para motivarlo.", False, "Erosiona la confianza de la paciente y la seguridad psicológica del aprendiz."),
                ]),
                preg(4, "A las 03:00 h, un R1 agotado presenta a una gestante de 35 semanas con TA 154/102 mmHg y cefalea sugiriendo 'solo paracetamol'. ¿Cuál es la respuesta docente y de seguridad correcta?", [
                    ("Regañarlo en voz alta frente al servicio para que despierte y recuerde la preeclampsia.", False, "Humillar con fatiga agrava errores y deteriora el clima del equipo."),
                    ("Aceptar el plan para permitirle descansar y revisar a la paciente hasta el cambio de turno.", False, "Ignora una posible preeclampsia con datos de severidad y pone en riesgo dos vidas."),
                    ("Evaluar de inmediato a la paciente descartando preeclampsia con severidad y luego, en privado, explorar su razonamiento con One-Minute Preceptor y retroalimentación R2C2 constructiva.", True, "Protege primero la seguridad obstétrica y aprovecha el incidente para aprendizaje respetuoso y específico."),
                    ("Suspender toda supervisión futura sobre el R1 como castigo formativo.", False, "Al contrario: la evidencia de un vacío clínico crítico exige supervisión más estrecha y acompañamiento."),
                ]),
                preg(5, "¿Qué característica distingue al modelo de retroalimentación R2C2 de la llamada 'técnica del sándwich' tradicional?", [
                    ("Oculta los errores graves entre elogios excesivos para evitar incomodar.", False, "Justamente ese defecto se critica en la técnica del sándwich, no en R2C2."),
                    ("Explora reacciones emocionales del aprendiz, contrasta hechos observables con estándares y co-diseña un plan concreto de mejora.", True, "R2C2 fomenta diálogo reflexivo honesto y compromiso real con acciones medibles."),
                    ("Se entrega siempre de forma anónima por correo al finalizar el año académico.", False, "La retroalimentación efectiva debe ser oportuna, directa y dialogada."),
                    ("Permite descalificar la personalidad del residente si el error ocurrió en urgencias.", False, "Siempre se enfoca en conductas observables, jamás en ataques personales."),
                ]),
                preg(6, "Un adscrito califica todas las habilidades quirúrgicas de un R2 como 'sobresalientes' solo porque es muy amable y expuso bien una sesión teórica el día anterior. ¿Qué sesgos evaluativos están operando?", [
                    ("Efecto halo y efecto de recencia.", True, "El efecto halo generaliza una cualidad positiva a dominios no observados; el de recencia sobrevalora el último evento."),
                    ("Sesgo de selección y error alfa.", False, "Corresponden a diseño bioestadístico de investigación, no a evaluación docente."),
                    ("Efecto Hawthorne y confusión biológica.", False, "No describen el mecanismo de distorsión subjetiva del evaluador descrito."),
                    ("Evaluación objetiva estructurada OSATS.", False, "OSATS emplea listas de cotejo de observación directa precisamente para prevenir estos sesgos."),
                ]),
                preg(7, "¿Qué beneficio clínico comprobado ofrece cultivar alta seguridad psicológica en una residencia médica de Ginecología y Obstetricia?", [
                    ("Elimina la necesidad de evaluar conocimientos teóricos o competencias quirúrgicas.", False, "La seguridad psicológica coexiste con estándares académicos altos y rendición de cuentas clara."),
                    ("Garantiza que ningún residente experimente estrés normal durante emergencias.", False, "Las emergencias siguen generando carga cognitiva; lo que se evita es el miedo tóxico a represalias."),
                    ("Permite sustituir totalmente el respaldo presencial del médico adscrito en cirugías complejas.", False, "No sustituye la supervisión graduada ni los requisitos normativos."),
                    ("Aumenta el reporte temprano de dudas, cuasifallas y riesgos, reduciendo eventos adversos evitables.", True, "Equipos seguros detectan errores a tiempo porque nadie teme pedir ayuda ni señalar fallas."),
                ]),
                preg(8, "Notas que una compañera R2 anteriormente dedicada muestra agotamiento extremo, cinismo creciente hacia pacientes, insomnio severo y llanto aislado tras una pérdida fetal. ¿Cuál es la intervención ética y profesional adecuada como R3?", [
                    ("Ignorarlo porque 'la residencia siempre es difícil y debe aprender a aguantar sola'.", False, "Normalizar sufrimiento severo expone a la compañera y a las pacientes a riesgos evitables."),
                    ("Comentar su fragilidad en la entrega de guardia para que todos la vigilen.", False, "Viola confidencialidad y aumenta estigma y aislamiento."),
                    ("Acercarte en privado con empatía, ofrecer escucha sin juzgar, asegurar supervisión segura en el turno y facilitar referencia confidencial a tutoría o salud mental.", True, "Combina cuidado humano, prevención de desgaste/crisis y seguridad asistencial responsable."),
                    ("Recomendarle automedicarse con ansiolíticos o tramadol antes de entrar a quirófano.", False, "La automedicación sedante compromete su salud y la seguridad de las pacientes."),
                ]),
            ],
            "caso": {
                "titulo": "Liderazgo docente nocturno: fatiga, error potencial y retroalimentación segura",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Son las 02:30 h en tococirugía. Un R1 que viene de una semana pesada te llama con alivio diciendo que una primigesta de 36+2 semanas tiene TA 158/104 mmHg y visión borrosa, pero como 'no tiene proteinuria en tira rápida' pensó enviarla a casa con paracetamol. ¿Cuál es tu prioridad inmediata?",
                        "opciones": [
                            {"t": "Acompañas al R1 a reevaluar de inmediato a la paciente, confirmas signos de severidad de preeclampsia, activas estabilización (antihipertensivo/MgSO4 ajustado a función renal) y avisas al adscrito.", "ok": True, "ir": "n2", "fb": "Acertado: garantizas primero seguridad materno-fetal sin abandonar ni humillar al menor en el momento crítico."},
                            {"t": "Le gritas frente a la paciente y enfermería que jamás volverá a dar consulta si no lee el manual.", "ok": False, "ir": "n1", "fb": "Incorrecto: el maltrato destruye seguridad psicológica y confianza de la paciente sin corregir el riesgo clínico inmediatamente."},
                            {"t": "Apruebas el alta con paracetamol para revisarla en consulta externa en una semana.", "ok": False, "ir": "n1", "fb": "Incorrecto: la preeclampsia con datos de severidad puede presentarse sin proteinuria y requiere manejo hospitalario inmediato."},
                        ],
                    },
                    "n2": {
                        "texto": "Una vez estabilizada la paciente y enviados estudios de laboratorio, dispones de cinco minutos tranquilos en la oficina médica con el R1, quien luce apenado y fatigado. ¿Cómo aplicas enseñanza breve y retroalimentación respetuosa?",
                        "opciones": [
                            {"t": "Usas estructura R2C2 y One-Minute Preceptor: preguntas cómo se siente, aclaras con evidencia que la proteinuria no es obligatoria ante datos de severidad, refuerzas que sí consultó antes de dar el alta y acuerdan una lista mental previa al egreso.", "ok": True, "ir": "n3", "fb": "Excelente equilibrio docente: proteges la dignidad del residente, refuerzas la conducta positiva de consultar y fijas una regla clínica salvavidas."},
                            {"t": "No mencionas el error en absoluto para no desmotivarlo, dejándolo con la idea de que la tira negativa descarta preeclampsia.", "ok": False, "ir": "n2", "fb": "Incorrecto: omitir la corrección clínica garantiza que repita un error potencialmente letal."},
                            {"t": "Escribes un reporte punitivo directo a dirección sin hablar primero con el residente.", "ok": False, "ir": "n2", "fb": "Incorrecto: omite la función formativa de supervisión y rompe la confianza para consultar dudas futuras."},
                        ],
                    },
                    "n3": {
                        "texto": "Al siguiente día detectas que el R1 lleva 96 horas acumuladas esta semana por cambios informales no registrados de guardias y muestras de agotamiento importante. ¿Qué acción de liderazgo docente te corresponde?",
                        "opciones": [
                            {"t": "Le asignas la guardia adicional del fin de semana para que 'recupere el tema estudiando en el hospital'.", "ok": False, "ir": "n3", "fb": "Incorrecto: agrava la privación de sueño y viola abiertamente los límites de la NOM-001-SSA-2023."},
                            {"t": "Proteges su descanso inmediato, notificas al jefe de enseñanza/adscrito para reordenar el rol cumpliendo NOM-001-SSA-2023 (<=80 h/sem, máx. 2 guardias/sem) y revisas con el R1 un plan de lectura focalizada y apoyo si presenta desgaste.", "ok": True, "ir": "fin", "fb": "Liderazgo docente ejemplar: unes cumplimiento normativo, bienestar del aprendiz y prevención de errores obstétricos."},
                            {"t": "Le sugieres tomar bebidas energéticas en exceso y ocultar sus horas reales al departamento de enseñanza.", "ok": False, "ir": "n3", "fb": "Incorrecto: encubre infracciones normativas y normaliza prácticas dañinas para el equipo y las pacientes."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido. Priorizaste seguridad clínica, aplicaste One-Minute Preceptor y retroalimentación R2C2 sin maltrato, protegiste la seguridad psicológica y velaste por el cumplimiento de la NOM-001-SSA-2023.",
                    },
                },
            },
            "guias": [
                {"nombre": "Secretaría de Salud / DOF — NOM-001-SSA-2023: Organización y funcionamiento de residencias médicas", "anio": 2024, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5720561&fecha=19/03/2024"},
                {"nombre": "AMEE Guide No. 99 — Curriculum development using Entrustable Professional Activities (ten Cate et al.)", "anio": 2015, "url": "https://doi.org/10.3109/0142159X.2015.1060308"},
                {"nombre": "ACGME / ACOG / ABOG — The Obstetrics and Gynecology Milestone Project", "anio": 2014, "url": "https://doi.org/10.4300/JGME-06-01s1-07"},
                {"nombre": "ten Cate O. — Entrustability of professional activities and competency-based training", "anio": 2005, "url": "https://doi.org/10.1111/j.1365-2929.2005.02341.x"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(7, build_lessons(), anio="R3")
