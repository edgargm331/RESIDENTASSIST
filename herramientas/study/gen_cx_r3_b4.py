"""Generador de Cirugía General R3 Bloque 4: Reconstrucción Compleja de Pared Abdominal (Nivel R3).
Produce apps/study/galeria/cx-r3-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,920–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r3-b4-svg-perdida-dominio",
        "Hernias incisionales gigantes y pérdida de dominio",
        "Tanaka >=0.25 · Consenso Sabbagh/Parker >=20 % · Toxina botulínica A · Neumoperitoneo progresivo",
        [
            (
                "Volumetría por TC",
                "Índice de Tanaka y relación de Sabbagh-Parker",
                "Tanaka: volumen del saco / volumen de cavidad abdominal >=0.25. Consenso Delphi (Parker/Sabbagh): volumen del saco / volumen peritoneal total >=20 %.",
            ),
            (
                "Prehabilitación",
                "Optimización metabólica obligatoria antes de operar",
                "Cese tabáquico >=4 semanas, HbA1c <7.5 %, IMC <35 kg/m², corrección nutricional y rehabilitación respiratoria reducen infección de sitio y dehiscencia.",
            ),
            (
                "Toxina y Neumoperitoneo",
                "Acondicionamiento parietal sinérgico de 4 a 6 semanas",
                "Toxina botulínica A ecoguiada en tres capas musculares laterales relaja y elonga. El neumoperitoneo progresivo de Goñi Moreno expande cavidad y adapta diafragma.",
            ),
            (
                "Riesgo Fisiológico",
                "Hipertensión intraabdominal y síndrome compartimental",
                "Vigilar presión meseta (>30 cmH2O), presión vesical (>12 mmHg hipertensión; >20 mmHg con disfunción orgánica síndrome compartimental) y retorno venoso.",
            ),
        ],
        nota="Nunca intentes cerrar a fuerza un defecto con pérdida de dominio grave sin prehabilitación, volumetría por tomografía ni monitorización de presión meseta y presión intraabdominal.",
    )
    write_clinical_svg(
        "cx-r3-b4-svg-separacion-componentes",
        "Separación de componentes anterior y posterior",
        "Rives-Stoppa · Ramírez (oblicuo externo) · Liberación del transverso de Novitsky · Malla retromuscular",
        [
            (
                "Espacio Rives-Stoppa",
                "Plano retromuscular estándar limitado por línea semilunar",
                "Se incide la lámina posterior junto a la línea alba y se diseca detrás del recto abdominal preservando vasos epigástricos profundos y paquetes neurovasculares.",
            ),
            (
                "Separación Anterior",
                "Técnica de Ramírez y variante preservadora de perforantes",
                "Sección del oblicuo externo lateral a la línea semilunar: avanza 8–10 cm por lado a nivel umbilical. Los colgajos amplios elevan necrosis cutánea y seroma.",
            ),
            (
                "Liberación del Transverso",
                "Separación posterior descrita por Novitsky y colaboradores",
                "Incisión de la lámina posterior medial a los nervios intercostales y sección del músculo transverso del abdomen para abrir el espacio preperitoneal lateral.",
            ),
            (
                "Colocación Protésica",
                "Malla retromuscular gigante sin fijación invasiva",
                "La separación posterior permite mallas anchas entre psoas y diafragma, restaura línea alba y evita contacto con vísceras sin requerir malla intraperitoneal.",
            ),
        ],
        nota="Preservar las perforantes periumbilicales en la separación anterior y los nervios intercostales mediales a la línea semilunar en la liberación posterior evita necrosis cutánea y parálisis de los rectos.",
    )
    write_clinical_svg(
        "cx-r3-b4-svg-paraestomales-lumbares",
        "Hernias paraestomales, lumbares y de flanco",
        "Clasificación EHS I–IV · Sugarbaker modificada · Petit vs. Grynfeltt · Mallas en campo contaminado",
        [
            (
                "Paraestomal EHS",
                "Tipos I–IV según tamaño del defecto y hernia incisional",
                "I: <=5 cm aislada; II: <=5 cm con hernia incisional concomitante; III: >5 cm aislada; IV: >5 cm con incisional. Colocar el estoma a través del recto reduce riesgo.",
            ),
            (
                "Sugarbaker vs. Keyhole",
                "Lateralización intestinal con menor tasa de recidiva",
                "La técnica de Sugarbaker modificada lateraliza el asa y ofrece menos recurrencia que keyhole. Sandwich combina ambas; reubicar el estoma suele fracasar sin malla.",
            ),
            (
                "Lumbares y Flanco",
                "Petit (inferior), Grynfeltt (superior) y zonas L1–L4",
                "Petit: cresta iliaca, dorsal ancho y oblicuo externo. Grynfeltt: duodécima costilla, serrato/erector y oblicuo interno. Fijar a periostio o plano preperitoneal.",
            ),
            (
                "Campo Contaminado",
                "Selección protésica moderna basada en evidencia clínica",
                "En campos limpios-contaminados o contaminados, el ensayo de Rosen (2022) mostró menos recurrencia con polipropileno macroporoso que con malla biológica.",
            ),
        ],
        nota="Ante una hernia lateral L1–L4 o lumbar, planifica con tomografía el margen de traslape óseo (cresta iliaca, costillas o psoas) porque la fijación exclusiva a fascia muscular suele recurrir.",
    )
    write_clinical_svg(
        "cx-r3-b4-svg-fistulas-definitivo",
        "Manejo definitivo de fístulas enterocutáneas y enteroatmosféricas",
        "Protocolo SOWATS · Espera de 6–12 meses · Fistuloclisis · Resección y anastomosis única",
        [
            (
                "Estabilización SOWATS",
                "Control séptico, nutrición, herida y mapeo antes de operar",
                "Drenaje de abscesos, protección cutánea, optimización nutricional y definición anatómica con fistulografía, tomografía enterográfica y tránsito intestinal.",
            ),
            (
                "Momento Quirúrgico",
                "Respetar el abdomen hostil hasta signo del pellizco positivo",
                "Diferir >=6–12 meses desde la última laparotomía hasta ausencia de sepsis, buena nutrición y pared abdominal blanda con piel móvil sobre las asas intestinales.",
            ),
            (
                "Táctica Visceral",
                "Enterólisis minuciosa y resección en bloque con sutura única",
                "Reparar al instante serotomías y enterotomías. Resecar el segmento fistuloso en bloque buscando una sola anastomosis para minimizar fugas y recidivas.",
            ),
            (
                "Pared y Enteroatmosférica",
                "Cierre simultáneo seguro sin malla sintética expuesta",
                "Evitar polipropileno expuesto al intestino; priorizar cierre autólogo con separación de componentes o malla biosintética. En enteroatmosférica aislar efluente.",
            ),
        ],
        nota="Operar una fístula enterocutánea de manera prematura en fase inflamatoria multiplica las enterotomías inadvertidas, las recidivas fistulosas y la mortalidad operatoria.",
    )
    write_clinical_svg(
        "cx-r3-b4-svg-malla-inguinodinia",
        "Infección de malla protésica y dolor crónico posoperatorio",
        "Salvamento con presión negativa · Explantación · Inguinodinia >3–6 meses · Triple neurectomía",
        [
            (
                "Propiedad de la Malla",
                "Macroporoso monofilamento vs. microporoso y laminado",
                "Polipropileno macroporoso monofilamento permite infiltración vascular y macrófagos (alto salvamento). ePTFE y mallas multifilamento retienen biopelícula bacteriana.",
            ),
            (
                "Salvamento vs. Retiro",
                "Algoritmo guiado por sepsis, integración y fístula",
                "Salvamento: antibiótico dirigido, drenaje, desbridamiento y presión negativa en malla integrada. Explantar ante sepsis persistente, ePTFE o fístula enteroprotésica.",
            ),
            (
                "Inguinodinia Crónica",
                "Dolor >=3–6 meses que limita la vida cotidiana",
                "Clasificar en neuropática (ilioinguinal, iliohipogástrico, rama genital del genitofemoral), nociceptiva (meshoma o fijación perióstica) o visceral.",
            ),
            (
                "Tratamiento Escalonado",
                "Mapeo sensorial, bloqueo diagnóstico y neurectomía",
                "Confirmar respuesta a bloqueo guiado por ultrasonido. Si falla terapia médica e intervencionista, valorar triple neurectomía selectiva y retiro de meshoma.",
            ),
        ],
        nota="Nunca reexplores una inguinodinia crónica sin mapeo dermatómico, tomografía o ultrasonido para descartar recurrencia o meshoma y al menos un bloqueo diagnóstico dirigido.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b4-hernias-gigantes-perdida-dominio",
            "numero": 1,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Hernias incisionales gigantes y pérdida de dominio",
            "subtitulo": "Índice de Tanaka, consenso volumétrico de Sabbagh-Parker, hipertensión intraabdominal, prehabilitación metabólica, toxina botulínica A y neumoperitoneo progresivo de Goñi Moreno",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Volumetría por tomografía (Tanaka y Sabbagh-Parker), prehabilitación integral, toxina botulínica A ecoguiada en tres capas laterales y neumoperitoneo progresivo",
            "preguntaInicial": "Un hombre de 59 años con antecedente de peritonitis y abdomen abierto presenta hernia incisional M2–M4 de 17 cm de ancho con relación de Tanaka de 0.34, tabaquismo activo e IMC de 38 kg/m²: ¿por qué llevarlo directo a quirófano dispara el síndrome compartimental abdominal y qué secuencia de preparación de 6 semanas cambia su pronóstico?",
            "resumen": {
                "intro": "Las hernias incisionales gigantes con pérdida de dominio representan uno de los desafíos más complejos de la cirugía de pared abdominal porque las vísceras residen de manera crónica fuera de la cavidad, con retracción irreversible de los músculos planos y disminución progresiva de la capacidad peritoneal. El cirujano R3 debe cuantificar la pérdida de dominio por tomografía, ejecutar prehabilitación estricta y combinar toxina botulínica A con neumoperitoneo progresivo para lograr cierre fascial seguro sin hipertensión intraabdominal ni falla orgánica.",
                "secciones": [
                    {
                        "titulo": "Definición y volumetría por tomografía de la pérdida de dominio",
                        "rotulos": [
                            "Fisiopatología de la retracción",
                            "Índice de Tanaka",
                            "Consenso Sabbagh y Parker",
                            "Protocolo de tomografía",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b4-svg-perdida-dominio",
                            "Criterios volumétricos, optimización preoperatoria, acondicionamiento parietal y vigilancia hemodinámica en pérdida de dominio.",
                        ),
                        "puntos": [
                            "La pérdida de dominio describe una hernia ventral voluminosa en la que una proporción crítica del contenido visceral habita permanentemente en el saco herniario, mientras la musculatura abdominal lateral se acorta, engrosa y pierde elasticidad y el diafragma desciende y pierde curvatura fisiológica al desaparecer la contrapresión abdominal normal.",
                            "El índice de Tanaka calcula el cociente entre el volumen del saco herniario y el volumen de la cavidad abdominal restante mediante fórmulas elipsoides en tomografía axial y sagital; un valor igual o superior a 0.25 anticipa dificultad elevada de cierre primario y necesidad de técnicas de acondicionamiento preoperatorio.",
                            "El consenso internacional Delphi liderado por Parker y basado en el estudio prospectivo de Sabbagh define la pérdida de dominio mediante el cociente entre el volumen del saco y el volumen peritoneal total (saco más cavidad), estableciendo como umbral predictivo clínico una relación mayor o igual al 20 por ciento.",
                            "Para reproducibilidad quirúrgica la tomografía abdominopélvica simple debe adquirirse en decúbito supino durante respiración tranquila sin maniobra de Valsalva, midiendo diámetros craneocaudal, transverso y anteroposterior de ambos compartimentos y registrando defectos satélite, grosor muscular lateral, presencia de malla previa y distancia entre bordes mediales de los rectos. Cuando existen múltiples anillos herniarios o eventración en reloj de arena se emplean reconstrucciones multiplanares o segmentación tridimensional semiautomática para evitar errores de cálculo elipsoide y documentar además el volumen visceral ocupado por asas de intestino delgado frente a epiplón.",
                        ],
                    },
                    {
                        "titulo": "Hipertensión intraabdominal y síndrome compartimental abdominal posoperatorio",
                        "rotulos": [
                            "Fisiología del reingreso visceral",
                            "Grados de hipertensión WSACS",
                            "Señales intraoperatorias críticas",
                            "Prevención y rescate",
                        ],
                        "puntos": [
                            "Reintegrar bruscamente grandes volúmenes de intestino y epiplón en una cavidad retraída eleva la presión intraabdominal, comprime la vena cava inferior, reduce la precarga cardiaca, eleva el diafragma, colapsa alvéolos basales y deteriora la perfusión esplácnica y renal, precipitando falla orgánica múltiple si no se anticipa.",
                            "La Sociedad Mundial de Síndrome Compartimental Abdominal define hipertensión intraabdominal como presión intravesical sostenida de 12 mmHg o mayor (grado I: 12–15; grado II: 16–20; grado III: 21–25; grado IV: >25 mmHg); el síndrome compartimental exige presión mayor de 20 mmHg acompañada de disfunción orgánica nueva.",
                            "Durante la prueba intraoperatoria de aproximación fascial, el anestesiólogo y el cirujano deben vigilar incrementos abruptos de la presión meseta inspiratoria superiores a 30 cmH2O o un aumento sostenido mayor de 6 a 10 cmH2O sobre la basal, hipoxemia progresiva, hipercapnia y caída del gasto cardiaco o del volumen urinario.",
                            "Si la tensión excede los límites fisiológicos está prohibido forzar el cierre: se opta por relajación neuromuscular profunda, drenaje gástrico, liberación miofascial adicional o reparación en puente temporal con malla absorbible diferida, vigilando presión intravesical cada 4 a 6 horas en terapia intensiva durante las primeras 48 horas. Debe recordarse que el síndrome compartimental no solo amenaza al riñón y al pulmón, sino que reduce la perfusión parietal de los rectos abdominales y multiplica el riesgo de isquemia cutánea, necrosis intestinal y dehiscencia fascial posoperatoria grave.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el intento de cierre de una hernia gigante con índice de Tanaka de 0.31, la presión meseta sube de 18 a 32 cmH2O y la presión arterial media cae 25 mmHg al aproximar las pinzas en la línea media. ¿Cuál es la conducta inmediata segura?",
                            "respuesta": "Suspender de inmediato el cierre forzado, liberar la tensión fascial, confirmar relajación neuromuscular completa y evaluar liberación de componentes adicional o estrategia de puente temporal controlada, manteniendo vigilancia estrecha de presión vesical y mecánica ventilatoria.",
                        },
                    },
                    {
                        "titulo": "Prehabilitación integral y optimización de factores modificables",
                        "rotulos": [
                            "Cese tabáquico obligatorio",
                            "Control glucémico y peso",
                            "Estado nutricional e inmunonutrición",
                            "Rehabilitación cardiopulmonar",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "Evaluación preoperatoria integral, estratificación cardiopulmonar y optimización metabólica previa a reconstrucción mayor de pared abdominal.",
                        ),
                        "puntos": [
                            "La cirugía electiva de hernias gigantes con pérdida de dominio exige suspender el consumo de tabaco o nicotina al menos 4 semanas antes (preferentemente 6 a 8 semanas), dado que la vasoconstricción e hipoxia tisular triplican la infección de sitio quirúrgico, la necrosis de colgajos y la recurrencia temprana.",
                            "El control metabólico requiere mantener hemoglobina glucosilada menor de 7.5 por ciento (idealmente <7 por ciento en pacientes con prótesis extensa) y glucemias perioperatorias entre 140 y 180 mg/dL. En obesidad severa se recomienda reducción ponderal estructurada hasta un índice de masa corporal menor de 35 kg/m².",
                            "La desnutrición subclínica debe corregirse con valoración de albúmina (>3.5 g/dL), prealbúmina y pérdida ponderal reciente; los esquemas ricos en proteínas (1.2 a 1.5 g/kg/día) e inmunonutrición oral durante 5 a 7 días previos favorecen la síntesis de colágeno, la inmunidad celular y la cicatrización protésica. Asimismo conviene vigilar el estado del hierro, vitamina D y función hepática, y diferir la reconstrucción electiva en pacientes con pérdida ponderal involuntaria mayor al 10 por ciento en los últimos seis meses hasta recuperar balance anabólico.",
                            "La preparación funcional incluye espirometría con incentivo, entrenamiento de músculos inspiratorios, control óptimo de enfermedad pulmonar obstructiva o apnea del sueño, evaluación cardiológica con capacidad funcional mayor a 4 equivalentes metabólicos y corrección de anemia, colonización nasal por estafilococo o infecciones cutáneas intertriginosas. En pacientes con antecedentes cardiovasculares o incapacidad para caminar cuatro cuadras sin disnea, resulta prudente ampliar la valoración con ecocardiograma y pruebas funcionales antes de autorizar una reconstrucción electiva prolongada con incremento abrupto de la presión intraabdominal.",
                        ],
                    },
                    {
                        "titulo": "Quimiodenervación preoperatoria con toxina botulínica A",
                        "rotulos": [
                            "Mecanismo y ventana temporal",
                            "Dosis y sitios anatómicos",
                            "Efecto en la anatomía parietal",
                            "Contraindicaciones y seguridad",
                        ],
                        "puntos": [
                            "La toxina botulínica tipo A bloquea de forma reversible la liberación presináptica de acetilcolina en la placa neuromuscular, induciendo parálisis flácida selectiva del complejo muscular lateral. Se aplica de 4 a 6 semanas antes de la cirugía para coincidir con el efecto máximo de relajación durante el cierre y las primeras semanas de cicatrización.",
                            "Bajo guía ultrasonográfica en tiempo real se administran habitualmente 200 a 300 unidades de toxina onabotulínica (o 500 unidades de abobotulínica) repartidas en tres puntos por cada flanco, infiltrando de manera escalonada los músculos transverso del abdomen, oblicuo interno y oblicuo externo entre línea axilar anterior y media.",
                            "Esta quimiodenervación reduce el espesor parietal, aumenta la longitud transversal del complejo lateral entre 2.5 y 4 cm por lado (ganancia total aproximada de 5 a 8 cm), disminuye la tracción excéntrica sobre la futura línea alba y facilita una menor intensidad de dolor posoperatorio agudo al abatir el espasmo reflejo. En defectos de moderado tamaño puede ser suficiente como adyuvante aislado antes de una separación posterior, mientras que su efecto clínico dura entre 3 y 6 meses, protegiendo las suturas durante toda la fase crítica de maduración inicial del colágeno.",
                            "El procedimiento es ambulatorio y bien tolerado, con eventos adversos raros como hematoma local, debilidad transitoria o sensación de abombamiento en flancos. Debe contraindicarse en trastornos de la unión neuromuscular como miastenia gravis, infección cutánea en el sitio de punción, embarazo o hipersensibilidad conocida al fármaco.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con defecto ventral de 14 cm y relación de Sabbagh del 18 por ciento será programada para separación posterior de componentes en 5 semanas. ¿Cuántas capas musculares se infiltran con toxina botulínica A y con qué fin?",
                            "respuesta": "Se infiltran ecoguiadamente las tres capas laterales (transverso del abdomen, oblicuo interno y oblicuo externo) en tres sitios por lado, 4 a 6 semanas antes, para producir parálisis flácida reversible, elongación transversal y menor tensión sobre la línea alba.",
                        },
                    },
                    {
                        "titulo": "Neumoperitoneo progresivo preoperatorio de Goñi Moreno",
                        "rotulos": [
                            "Indicaciones y fundamento",
                            "Colocación del catéter",
                            "Protocolo diario e insuflación",
                            "Complicaciones y monitoreo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Soporte nutricional intensivo, control de catabolismo y vigilancia metabólica en pacientes con reconstrucción parietal compleja.",
                        ),
                        "puntos": [
                            "Descrito por Goñi Moreno en 1940, el neumoperitoneo progresivo se reserva para pérdidas de dominio verdaderas (Tanaka >=0.25 o Sabbagh/Parker >=20 por ciento). Su objetivo es distender gradualmente la cavidad abdominal, elongar los músculos planos, lisar adherencias laxas y readaptar la mecánica diafragmática y el retorno venoso antes del acto quirúrgico.",
                            "Se coloca un catéter peritoneal tunelizado o de doble lumen bajo guía tomográfica, ultrasonográfica o laparoscópica en un sitio alejado de cicatrices y estomas (habitualmente hipocondrio izquierdo o flanco libre), confirmando posición intraperitoneal libre para evitar insuflar en el espacio retroperitoneal, epiplón o asa adherida.",
                            "Suele aplicarse durante 10 a 21 días previos (frecuentemente combinado con toxina botulínica aplicada semanas antes), insuflando diariamente entre 500 y 1,500 mL de aire ambiente filtrado o gas según tolerancia clínica, presión intraperitoneal y presencia de omalgia, disnea o distensión molesta, con control tomográfico final antes de operar. En esa segunda tomografía se confirma que el volumen abdominal creció lo suficiente para reubicar las vísceras y se cuantifica el descenso real de la relación de Tanaka o Sabbagh antes de fijar la fecha quirúrgica.",
                            "Las complicaciones mayores alcanzan alrededor del 5 al 12 por ciento e incluyen enfisema subcutáneo, neumomediastino, perforación visceral inadvertida, infección del catéter, peritonitis y eventos tromboembólicos por compresión venosa; por ello es obligatoria la tromboprofilaxis farmacológica y mecánica continua durante todo el ciclo de insuflación.",
                        ],
                    },
                    {
                        "titulo": "Evaluación cardiopulmonar y preparación anestésica avanzada",
                        "rotulos": [
                            "Pruebas de función respiratoria",
                            "Riesgo tromboembólico y profilaxis",
                            "Manejo de líquidos y epidural",
                            "Planificación de terapia intensiva",
                        ],
                        "puntos": [
                            "En pacientes con pérdida de dominio superior al 25 por ciento se recomienda realizar espirometría basal, gasometría arterial y prueba de marcha o capacidad funcional; la elevación súbita del diafragma tras el cierre reproduce un patrón restrictivo agudo capaz de desencadenar atelectasias masivas, hipoxemia y necesidad de ventilación mecánica prolongada.",
                            "La combinación de cirugía extensa, insuflación previa, obesidad y compresión de la vena cava inferior eleva marcadamente el riesgo de trombosis venosa profunda y tromboembolia pulmonar. Debe indicarse profilaxis combinada con compresión neumática intermitente desde la inducción y heparina de bajo peso molecular ajustada a peso y función renal. Esta profilaxis antitrombótica suele mantenerse de manera extendida durante 2 a 4 semanas tras el egreso en pacientes con índice de masa corporal elevado, inmovilidad prolongada o antecedente trombótico previo.",
                            "La analgesia multimodal con catéter epidural torácico bajo o bloqueo del plano transverso abdominal mejora la mecánica ventilatoria y reduce el consumo de opioides, mientras la fluidoterapia dirigida por metas evita el edema visceral masivo que dificulta la reintroducción intestinal y eleva innecesariamente la presión intraabdominal.",
                            "Antes de la incisión debe reservarse cama de cuidados intensivos o intermedios para pacientes con índice de Tanaka mayor de 0.30, comorbilidad cardiopulmonar relevante o cierre bajo tensión moderada, acordando criterios explícitos de extubación diferida, monitoreo vesical seriado y manejo temprano de íleo posoperatorio.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años con índice de Tanaka de 0.36 y enfermedad pulmonar obstructiva moderada completa prehabilitación, toxina botulínica A y neumoperitoneo progresivo. Tras el cierre fascial sin tensión, la presión meseta pasó de 17 a 23 cmH2O. ¿Qué plan posoperatorio de vigilancia y analgesia indicas?",
                            "respuesta": "Analgesia multimodal epidural torácica baja para evitar opioides excesivos y facilitar ventilación profunda, fluidoterapia restrictiva dirigida por metas, tromboprofilaxis combinada, vigilancia en unidad de cuidados intensivos o intermedios con extubación gradual evaluada y medición de presión intravesical cada 4 a 6 horas durante las primeras 48 horas.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas volumétricas y adyuvantes preoperatorios en pérdida de dominio",
                    "columnas": ["Recurso", "Criterio o fórmula", "Momento ideal", "Efecto clínico principal"],
                    "filas": [
                        ["Índice de Tanaka", "Vol. saco / vol. cavidad abdominal >=0.25", "Planeación por TC basal", "Predice dificultad de cierre y riesgo compartimental"],
                        ["Sabbagh / Parker", "Vol. saco / vol. peritoneal total >=20 %", "Planeación por TC basal", "Definición Delphi de pérdida de dominio significativa"],
                        ["Toxina botulínica A", "200–300 UI ecoguiadas en 3 capas/lado", "4–6 semanas antes", "Relaja pared lateral y gana 5–8 cm de avance"],
                        ["Neumoperitoneo progresivo", "500–1,500 mL/día vía catéter peritoneal", "10–21 días previos", "Expande cavidad y adapta diafragma y retorno venoso"],
                        ["Presión vesical WSACS", "Hipertensión >=12; SCA >20 mmHg + falla", "Primeras 48 h posop.", "Detección temprana de síndrome compartimental"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar cierre primario directo con pérdida de dominio (Tanaka >=0.25) sin prehabilitación ni acondicionamiento parietal previo.",
                    "Operar de forma electiva a un fumador activo o con HbA1c >=8 por ciento cuando no existe urgencia obstructiva o estrangulación.",
                    "Ignorar un aumento de la presión meseta inspiratoria >30 cmH2O o caída tensional durante la prueba de aproximación fascial.",
                    "Realizar neumoperitoneo progresivo sin tromboprofilaxis farmacológica ni vigilancia de datos de perforación visceral o sepsis.",
                    "Infiltrar toxina botulínica A en pacientes con miastenia gravis o sin guía ultrasonográfica que identifique las tres capas laterales.",
                ],
                "perlas": [
                    "Recuerda la diferencia algebraica: Tanaka divide saco entre cavidad (>=0.25), mientras Sabbagh/Parker divide saco entre volumen peritoneal total (>=20 %).",
                    "La tomografía basal debe tomarse en supino sin Valsalva para no sobreestimar falsamente el volumen herniario ni modificar el plan.",
                    "La combinación sinérgica de toxina botulínica A (4–6 semanas) más neumoperitoneo progresivo (2–3 semanas) eleva las tasas de cierre fascial por encima del 90 por ciento.",
                    "Una elevación de la presión meseta mayor de 6–10 cmH2O al aproximar los bordes mediales predice complicaciones respiratorias y síndrome compartimental.",
                    "El cese tabáquico >=4 semanas es la intervención individual modificable de mayor impacto para abatir necrosis cutánea e infección protésica.",
                    "La analgesia epidural y la fluidoterapia guiada por metas evitan edema intestinal, mejoran la ventilación y disminuyen el íleo posoperatorio.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el cuarto bloque de Cirugía General R3 dedicado a la reconstrucción compleja de pared abdominal. En este primer tema aprenderemos a medir y preparar hernias incisionales gigantes con pérdida de dominio para cerrar la línea media sin precipitar hipertensión intraabdominal ni síndrome compartimental.",
                "puentes": [
                    "Primero revisaremos la definición anatómica de pérdida de dominio, el índice de Tanaka y el consenso internacional de Sabbagh y Parker medidos en tomografía.",
                    "A continuación estudiaremos cómo el reingreso visceral brusco desencadena hipertensión intraabdominal y qué parámetros ventilatorios exigen detener un cierre forzado.",
                    "Después detallaremos las metas estrictas de prehabilitación: cese tabáquico, control glucémico, reducción ponderal, nutrición y acondicionamiento respiratorio.",
                    "En cuarto lugar abordaremos la quimiodenervación con toxina botulínica tipo A guiada por ultrasonido sobre las tres capas musculares laterales.",
                    "Posteriormente explicaremos las indicaciones, técnica de insuflación y vigilancia tromboembólica del neumoperitoneo progresivo de Goñi Moreno.",
                    "Cerraremos integrando la evaluación cardiopulmonar, la anestesia dirigida por metas y la planeación de cuidados intensivos posoperatorios.",
                ],
                "cierre": "En una hernia con pérdida de dominio, la operación se gana en las seis semanas previas: mide los volúmenes en tomografía, optimiza el metabolismo del paciente, acondiciona la cavidad y escucha siempre la presión meseta del ventilador.",
            },
            "tarjetas": [
                card("¿Cómo se calcula exactamente el índice de Tanaka en tomografía y qué umbral sugiere pérdida de dominio significativa?", "Cociente entre el volumen del saco herniario y el volumen de la cavidad abdominal restante (excluyendo el saco); un valor >=0.25 define riesgo elevado de dificultad de cierre."),
                card("¿Qué fórmula volumétrica estableció el consenso Delphi de Parker basado en Sabbagh y cuál es su punto de corte?", "Volumen del saco herniario dividido entre el volumen peritoneal total (saco más cavidad abdominal); un cociente >=20 % confirma pérdida de dominio clínicamente relevante."),
                card("¿Qué umbral de presión intravesical define hipertensión intraabdominal y cuál define síndrome compartimental abdominal según WSACS?", "Hipertensión intraabdominal: >=12 mmHg sostenidos. Síndrome compartimental abdominal: >20 mmHg sostenidos acompañados de disfunción orgánica nueva."),
                card("¿Qué hallazgo del ventilador durante la prueba intraoperatoria de cierre obliga a suspender la aproximación fascial directa?", "Un aumento abrupto de la presión meseta por encima de 30 cmH2O (o un incremento >6–10 cmH2O sobre la basal) asociado a deterioro hemodinámico."),
                card("¿Cuáles son las metas mínimas de prehabilitación en tabaco, HbA1c e IMC antes de reconstrucción electiva de pared compleja?", "Cese tabáquico >=4 semanas, hemoglobina glucosilada <7.5 % (ideal <7 %) e índice de masa corporal <35 kg/m²."),
                card("¿En qué capas musculares y con cuánta anticipación se aplica la toxina botulínica tipo A ecoguiada?", "En las tres capas laterales (transverso del abdomen, oblicuo interno y oblicuo externo), tres sitios por lado, 4 a 6 semanas antes de la cirugía."),
                card("¿Cuánta elongación transversal aproximada aporta la quimiodenervación bilateral con toxina botulínica A?", "Alrededor de 2.5 a 4 cm por cada flanco (5 a 8 cm de ganancia total), reduciendo además el grosor muscular y el espasmo posoperatorio."),
                card("¿Qué contraindicaciones principales impiden infiltrar toxina botulínica A preoperatoria en pared abdominal?", "Trastornos de la unión neuromuscular como miastenia gravis, infección cutánea activa en el sitio de punción, embarazo e hipersensibilidad al fármaco."),
                card("¿Cuál es la pauta diaria habitual y la duración del neumoperitoneo progresivo de Goñi Moreno?", "Entre 500 y 1,500 mL de aire filtrado o gas por día durante 10 a 21 días previos, guiados por tolerancia clínica y presión intraperitoneal."),
                card("¿Por qué es obligatoria la tromboprofilaxis farmacológica durante el neumoperitoneo progresivo preoperatorio?", "Porque la distensión abdominal continua comprime la vena cava inferior, produce estasis venosa pélvica y eleva el riesgo de trombosis venosa y embolia pulmonar."),
                card("¿Cómo debe adquirirse la tomografía abdominopélvica para realizar la volumetría reproducible de Tanaka o Sabbagh?", "En decúbito supino, respiración tranquila y sin maniobra de Valsalva, registrando diámetros en tres planos de saco y cavidad abdominal."),
                card("¿Qué aporte proteico y duración de inmunonutrición oral se recomiendan en la optimización nutricional preoperatoria?", "Aporte proteico de 1.2 a 1.5 g/kg/día e inmunonutrición oral durante los 5 a 7 días previos a la intervención."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 61 años presenta hernia incisional gigante con volumen del saco de 3,000 mL y volumen de cavidad abdominal de 9,000 mL en tomografía en supino sin Valsalva. ¿Cuál es su relación según Tanaka y Sabbagh/Parker?",
                    [
                        "Tanaka de 0.33 y Sabbagh/Parker de 25 %, ambos en rango de pérdida de dominio significativa",
                        "Tanaka de 0.20 y Sabbagh/Parker de 10 %, sin pérdida de dominio",
                        "Tanaka de 0.75 y Sabbagh/Parker de 50 %, incompatibles con la vida",
                        "Tanaka de 0.12 y Sabbagh/Parker de 33 %, descartando neumoperitoneo",
                    ],
                    0,
                    "Tanaka = 3,000 / 9,000 = 0.33 (>=0.25) y Sabbagh/Parker = 3,000 / (3,000 + 9,000) = 25 % (>=20 %), confirmando pérdida de dominio que amerita acondicionamiento preoperatorio.",
                ),
                preg(
                    "Una mujer de 54 años con hernia M2–M4 de 15 cm fuma 15 cigarrillos diarios, tiene HbA1c de 8.6 % e IMC de 37 kg/m². Acude asintomática sin datos de obstrucción. ¿Cuál es la decisión quirúrgica correcta?",
                    [
                        "Operar la próxima semana porque el tamaño del defecto contraindica esperar",
                        "Diferir la cirugía electiva para completar prehabilitación: cese tabáquico >=4 semanas, bajar HbA1c <7.5 %, optimizar peso y nutrición",
                        "Colocar malla sintética intraperitoneal de urgencia sin cambiar hábitos",
                        "Realizar solo reparación con sutura primaria continua para evitar infección",
                    ],
                    1,
                    "Sin urgencia obstructiva ni estrangulación, operar con tabaquismo activo y HbA1c elevada multiplica infección de malla, necrosis de colgajos y recidiva.",
                ),
                preg(
                    "Un cirujano planea aplicar toxina botulínica A ecoguiada en un paciente con hernia ventral gigante. ¿Cuál es la ubicación y temporalidad correctas para maximizar su beneficio mecánico?",
                    [
                        "Únicamente en el recto abdominal 48 horas antes de la incisión",
                        "En el tejido celular subcutáneo periumbilical el mismo día de la cirugía",
                        "En las tres capas musculares laterales (transverso, oblicuo interno y oblicuo externo), tres sitios por flanco, 4 a 6 semanas antes",
                        "En el músculo psoas iliaco bilateral 6 meses antes de la operación",
                    ],
                    2,
                    "La infiltración ecoguiada de los tres músculos planos laterales 4 a 6 semanas antes maximiza la flacidez, elongación transversal y reducción de tensión en línea media.",
                ),
                preg(
                    "A los 4 días de una reconstrucción de pared abdominal con pérdida de dominio, el paciente desarrolla oliguria (0.2 mL/kg/h), presión vesical sostenida de 23 mmHg y elevación de presiones pico en ventilación mecánica. ¿Qué diagnóstico establece WSACS?",
                    [
                        "Presión intraabdominal normal sin relevancia clínica",
                        "Hipertensión intraabdominal grado I aislada",
                        "Íleo paralítico leve manejable con dieta líquida",
                        "Síndrome compartimental abdominal que exige descompresión y medidas urgentes de reducción de presión",
                    ],
                    3,
                    "Según WSACS, presión intraabdominal sostenida >20 mmHg acompañada de disfunción orgánica nueva (oliguria, falla ventilatoria) constituye síndrome compartimental abdominal.",
                ),
                preg(
                    "Durante un ciclo de neumoperitoneo progresivo de Goñi Moreno de 14 días en una paciente con hernia gigante, ¿cuál de las siguientes medidas preventivas es indispensable?",
                    [
                        "Tromboprofilaxis farmacológica y mecánica continua más vigilancia de signos de perforación o disnea",
                        "Reposo absoluto en cama sin anticoagulación para evitar sangrado del catéter",
                        "Insuflar 4 litros diarios desde el primer día independientemente de la omalgia",
                        "Indicar antibióticos intravenosos de amplio espectro profilácticos los 14 días",
                    ],
                    0,
                    "La distensión abdominal sostenida comprime la vena cava inferior e incrementa la incidencia de trombosis venosa profunda y tromboembolia pulmonar.",
                ),
                preg(
                    "¿Cuál de los siguientes antecedentes representa una contraindicación para la infiltración preoperatoria con toxina botulínica tipo A en la pared abdominal?",
                    [
                        "Diabetes mellitus tipo 2 controlada con HbA1c de 6.6 %",
                        "Miastenia gravis u otro trastorno grave de la transmisión neuromuscular",
                        "Antecedente de cesárea y colecistectomía laparoscópica previa",
                        "Índice de Tanaka de 0.30 en tomografía contrastada",
                    ],
                    1,
                    "La toxina botulínica A bloquea la liberación de acetilcolina y puede desencadenar crisis de debilidad grave en pacientes con miastenia gravis.",
                ),
                preg(
                    "Durante una reconstrucción electiva compleja, el anestesiólogo reporta que al aproximar temporalmente la línea media la presión meseta aumenta de 16 a 33 cmH2O y cae la saturación de oxígeno. ¿Qué decisión intraoperatoria es más segura?",
                    [
                        "Aumentar los puntos de sutura con material no absorbible y extubar al paciente al salir",
                        "Ignorar el ventilador porque la presión suele normalizarse tras cerrar la piel",
                        "No forzar el cierre, verificar relajación profunda y considerar liberación miofascial adicional o reparación puente temporal con monitoreo vesical",
                        "Administrar tres litros rápidos de cristaloide para compensar el edema intestinal",
                    ],
                    2,
                    "Forzar el cierre con presiones meseta >30 cmH2O provoca barotrauma, falla hemodinámica y síndrome compartimental abdominal; el exceso de volumen empeora el edema visceral.",
                ),
                preg(
                    "¿Cuál es el mecanismo por el cual la combinación de toxina botulínica A y neumoperitoneo progresivo mejora los resultados en hernias con pérdida de dominio?",
                    [
                        "Sustituyen por completo la colocación de cualquier malla retromuscular",
                        "Destruyen definitivamente las fibras nerviosas intercostales para evitar dolor",
                        "Inducen fibrosis acelerada en el saco herniario para cerrarlo sin cirugía",
                        "La toxina relaja y elonga la musculatura lateral mientras el neumoperitoneo expande la cavidad abdominal y readapta la mecánica diafragmática",
                    ],
                    3,
                    "Ambas técnicas actúan de manera sinérgica: la toxina abate la tracción muscular excéntrica y el neumoperitoneo genera espacio intraperitoneal y adaptación cardiopulmonar.",
                ),
            ],
            "caso": {
                "titulo": "Planeación de reconstrucción en hernia incisional con pérdida de dominio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras en consulta a un paciente de 58 años con hernia incisional M2–M4 de 16 cm tras laparotomía por sepsis abdominal hace 2 años. La tomografía en supino reporta volumen del saco de 3,200 mL y cavidad abdominal de 9,600 mL. Fuma 10 cigarros al día, HbA1c 8.1 %, IMC 36.5 kg/m². Está asintomático sin oclusión. ¿Cuál es tu primer paso?",
                        "opciones": [
                            {"t": "Calcular Tanaka (0.33) y Sabbagh/Parker (25 %), diferir cirugía electiva e iniciar prehabilitación estricta de 6–8 semanas", "ok": True, "ir": "n2", "fb": "Exacto: confirmas pérdida de dominio significativa y priorizas cese tabáquico, control glucémico, peso y acondicionamiento antes de intervenir."},
                            {"t": "Programarlo la semana siguiente con cierre primario y malla onlay sin preparación", "ok": False, "ir": "n1", "fb": "Error de alto riesgo: combinar pérdida de dominio con tabaquismo y HbA1c alta dispara síndrome compartimental e infección protésica."},
                            {"t": "Solicitar resonancia con Valsalva forzado y suspender cualquier apoyo nutricional", "ok": False, "ir": "n1", "fb": "La volumetría se estandariza en tomografía en supino sin Valsalva y la nutrición optimizada es indispensable."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras 8 semanas el paciente dejó el tabaco, bajó a IMC 33.8 kg/m² y su HbA1c es de 6.9 %. ¿Qué acondicionamiento parietal preoperatorio seleccionas para facilitar cierre fascial sin tensión?",
                        "opciones": [
                            {"t": "Aplicar únicamente vendaje abdominal apretado durante tres días", "ok": False, "ir": "n2", "fb": "Insuficiente: una faja externa no elonga la musculatura lateral retraída ni expande la capacidad intraperitoneal."},
                            {"t": "Infiltración ecoguiada de toxina botulínica A en las 3 capas laterales 4–6 semanas antes, seguida de neumoperitoneo progresivo (10–21 días) con tromboprofilaxis", "ok": True, "ir": "n3", "fb": "Protocolo óptimo respaldado por series de alto volumen: combina relajación muscular y expansión progresiva de la cavidad con seguridad tromboembólica."},
                            {"t": "Colocar toxina botulínica únicamente en los rectos abdominales sin guía de imagen", "ok": False, "ir": "n2", "fb": "La diana son los tres músculos planos laterales bajo ultrasonido; infiltrar rectos no reduce la retracción transversal."},
                        ],
                    },
                    "n3": {
                        "texto": "En quirófano, tras realizar liberación posterior, al probar el cierre de la línea media el anestesiólogo te advierte que la presión meseta pasó de 17 a 21 cmH2O con estabilidad hemodinámica completa. ¿Cómo procedes y cómo vigilas el posoperatorio?",
                        "opciones": [
                            {"t": "Indicar cierre fascial completo con refuerzo retromuscular, analgesia multimodal, extubación evaluada y monitoreo de presión intravesical cada 4–6 h por 48 h", "ok": True, "ir": "fin", "fb": "Decisión madura: incremento mínimo (4 cmH2O) con meseta muy por debajo de 30 cmH2O permite cierre seguro con vigilancia temprana de hipertensión intraabdominal."},
                            {"t": "Abandonar el cierre y dejar abdomen abierto de rutina aunque la presión meseta sea de 21 cmH2O", "ok": False, "ir": "n3", "fb": "Innecesario y mórbido: el aumento de 4 cmH2O es totalmente tolerable y dejar abdomen abierto expone a fístula y pérdida de dominio."},
                            {"t": "Suspender toda profilaxis antitrombótica y restringir la movilización durante dos semanas", "ok": False, "ir": "n3", "fb": "Aumenta de forma grave el riesgo de tromboembolia pulmonar y atelectasias restrictivas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste volumetría por tomografía, prehabilitación metabólica, toxina botulínica A, neumoperitoneo progresivo y vigilancia de presión meseta e intraabdominal.",
                    },
                },
            },
            "guias": [
                {"nombre": "Parker SG et al. — Definitions for Loss of Domain: An International Delphi Consensus", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31848677/"},
                {"nombre": "Tanaka EY et al. — CT Scan Method for Calculating Hernia Sac and Abdominal Cavity Volume", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/19756913/"},
                {"nombre": "Sabbagh C et al. — Peritoneal Volume Is Predictive of Tension-Free Fascial Closure", "anio": 2011, "url": "https://pubmed.ncbi.nlm.nih.gov/21584816/"},
                {"nombre": "Bueno-Lledó J et al. — Preoperative Botulinum Toxin and Progressive Pneumoperitoneum: 100 Cases", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32117926/"},
                {"nombre": "WSACS — Intra-Abdominal Hypertension and Abdominal Compartment Syndrome Consensus Guidelines", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23673399/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b4-separacion-componentes-ramirez-tar",
            "numero": 2,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Separación de componentes (anterior y posterior)",
            "subtitulo": "Espacio retromuscular de Rives-Stoppa, técnica anterior de Ramírez y variante preservadora de perforantes, y separación posterior mediante liberación del músculo transverso del abdomen de Novitsky",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Disección retromuscular de Rives-Stoppa, liberación anterior del oblicuo externo de Ramírez y liberación posterior del transverso del abdomen con preservación neurovascular",
            "preguntaInicial": "Te enfrentas a un defecto ventral M1–M4 de 14 cm de ancho con una cicatriz subcostal antigua y antecedente de dos mallas intraperitoneales fallidas: ¿cuándo basta un plano retromuscular de Rives-Stoppa, por qué la separación anterior de Ramírez castiga la piel y cómo te abre el espacio visceral entero la liberación posterior del transverso de Novitsky?",
            "resumen": {
                "intro": "La restauración funcional de la línea alba con refuerzo protésico amplio en plano retromuscular constituye la meta moderna de la reconstrucción de pared abdominal. Cuando el espacio de Rives-Stoppa resulta insuficiente para cerrar defectos anchos o laterales, el cirujano R3 debe dominar tanto la separación anterior de Ramírez como la separación posterior mediante liberación del músculo transverso del abdomen, seleccionando el plano óptimo según anatomía, morbilidad cutánea, comorbilidades metabólicas y riesgo infeccioso.",
                "secciones": [
                    {
                        "titulo": "Espacio retromuscular de Rives-Stoppa: base anatómica y límites",
                        "rotulos": [
                            "Apertura de vaina posterior",
                            "Límite en línea semilunar",
                            "Preservación epigástrica y nervios",
                            "Indicaciones y ganancia típica",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b4-svg-separacion-componentes",
                            "Comparación anatómica entre el plano retromuscular de Rives-Stoppa, la separación anterior de Ramírez y la liberación posterior del transverso de Novitsky.",
                        ),
                        "puntos": [
                            "La reparación de Rives-Stoppa constituye el estándar de oro para hernias ventrales de la línea media de hasta 8 a 10 cm de ancho. Tras la enterólisis y reducción del saco herniario, se incide longitudinalmente la lámina posterior de la vaina del recto a pocos milímetros de su borde medial para ingresar al plano retromuscular avascular.",
                            "La disección se extiende lateralmente por detrás del vientre del músculo recto abdominal hasta identificar la línea semilunar, donde los paquetes neurovasculares toracoabdominales (ramas motoras y sensitivas de T7 a T12) perforan la lámina posterior antes de ingresar al músculo; traspasar esta frontera sin estrategia lesiona la inervación y paraliza el recto.",
                            "Durante la disección craneal y caudal se mantienen los vasos epigástricos superiores e inferiores adheridos a la cara posterior del músculo recto para proteger su irrigación axial; en sentido craneal el espacio retroxifoideo se continúa detrás del esternón y en sentido caudal se alcanza el espacio prevesical de Retzius exponiendo ambos ligamentos de Cooper. Esta continuidad anatómica craneocaudal garantiza un traslape protésico de al menos 5 a 8 cm en los polos superior e inferior, zonas donde tradicionalmente fallan las mallas pequeñas por falta de anclaje retromuscular.",
                            "Este plano ofrece una excelente vascularización para la integración rápida de malla sintética macroporosa de polipropileno, separa completamente la prótesis de las vísceras intraperitoneales y permite aproximar sin tensión defectos moderados; cuando la vaina posterior o anterior no alcanza la línea media es necesario escalar hacia una separación de componentes.",
                        ],
                    },
                    {
                        "titulo": "Separación anterior de componentes clásica de Ramírez",
                        "rotulos": [
                            "Sección del oblicuo externo",
                            "Avance fascial por niveles",
                            "Morbilidad de colgajos cutáneos",
                            "Contraindicaciones y limitaciones",
                        ],
                        "puntos": [
                            "Descrita por Ramírez en 1990, la separación anterior libera la aponeurosis del músculo oblicuo externo aproximadamente 1.5 a 2 cm lateral a la línea semilunar, extendiendo el corte desde por encima del reborde costal hasta la cresta iliaca y el ligamento inguinal, para luego disecar en el plano avascular entre oblicuo externo e interno.",
                            "Al desacoplar la tracción lateral del oblicuo externo, el complejo recto-oblicuo interno-transverso se medializa bilateralmente aportando un avance aproximado de 3 a 5 cm por lado en epigastrio, 8 a 10 cm por lado a nivel umbilical y 3 a 5 cm en hipogastrio, lo que facilita cerrar defectos extensos de la línea media.",
                            "Su mayor limitación en la versión abierta clásica radica en la creación de extensos colgajos cutáneos y subcutáneos que seccionan las arterias perforantes periumbilicales procedentes de la epigástrica inferior profunda; esto dispara las complicaciones de herida quirúrgica —necrosis cutánea, infección, seroma y dehiscencia— hasta cifras del 25 al 45 por ciento.",
                            "Por ello la variante abierta con amplios colgajos debe evitarse siempre que sea posible en pacientes con obesidad severa, tabaquismo, diabetes mal controlada, radioterapia previa o cicatrices transversales subcostales que ya interrumpieron el riego perforante; además el oblicuo externo permanece seccionado lateralmente con riesgo de abombamiento en flanco si no se refuerza con malla. Cuando no queda alternativa a la vía abierta, conviene dejar drenajes subcutáneos cerrados y considerar incisión de resección de piel redundante o terapia de presión negativa incisional sobre la herida cerrada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una separación anterior clásica en un paciente obeso y diabético, se seccionan las perforantes periumbilicales para exponer la línea semilunar bilateral. ¿Qué complicación posoperatoria explica el incremento dramático de morbilidad de esta técnica?",
                            "respuesta": "La isquemia y necrosis de los colgajos dermograsos por pérdida de perforantes de la arteria epigástrica inferior profunda, seguida de infección de sitio quirúrgico, seroma refractario y dehiscencia de herida.",
                        },
                    },
                    {
                        "titulo": "Separación anterior mínimamente invasiva y preservadora de perforantes",
                        "rotulos": [
                            "Técnica de túnel preservador",
                            "Abordaje endoscópico",
                            "Ventajas en tasa de herida",
                            "Situaciones donde se elige",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Delimitación rigurosa del campo estéril y planeación cutánea para disecciones miofasciales bilaterales preservadoras de perforantes.",
                        ),
                        "puntos": [
                            "Para conservar las ventajas de avance de Ramírez sin sacrificar la piel, se desarrollaron técnicas preservadoras de perforantes periumbilicales mediante túneles subcutáneos estrechos superiores e inferiores o incisiones laterales separadas que acceden directamente a la línea semilunar dejando intacto el cono vascular alrededor del ombligo.",
                            "La separación anterior endoscópica coloca un trócar óptico fuera de la línea semilunar con disección mediante balón o gas entre el oblicuo externo y el interno bajo visión directa, permitiendo seccionar la aponeurosis desde el reborde costal hasta la pelvis con incisiones cutáneas mínimas y sin despegar la piel de la línea media. Como paso técnico de seguridad, antes de cortar debe confirmarse que se visualiza únicamente el oblicuo externo superficial y no el borde lateral del recto abdominal ni las fibras del oblicuo interno.",
                            "Al comparar contra la técnica abierta de Ramírez con colgajos amplios, tanto la versión preservadora de perforantes como la endoscópica reducen aproximadamente a la mitad las infecciones y necrosis cutáneas, aunque conservan menor espacio protésico lateral que la liberación posterior si no se combina con disección retromuscular.",
                            "Su nicho ideal comprende reconstrucciones donde se desea evitar abrir el plano retroperitoneal lateral (por ejemplo nefrectomías previas extensas o fibrosis retroperitoneal) o en cirugías donde se combina con malla retromuscular de Rives-Stoppa para completar el cierre anterior de un defecto moderadamente ancho.",
                        ],
                    },
                    {
                        "titulo": "Separación posterior: liberación del músculo transverso del abdomen de Novitsky",
                        "rotulos": [
                            "Incisión medial a los nervios",
                            "Sección del músculo transverso",
                            "Plano preperitoneal y fascia transversalis",
                            "Límites anatómicos de expansión",
                        ],
                        "puntos": [
                            "Introducida por Novitsky y colaboradores en 2012, la liberación del músculo transverso del abdomen representa una extensión posterior directa del espacio de Rives-Stoppa. Tras alcanzar el borde lateral del recto, se visualizan los paquetes neurovasculares toracoabdominales y se incide la lámina posterior 0.5 a 1 cm medial a dichos nervios para preservarlos intactos.",
                            "Una vez abierta la lámina posterior medialmente en sentido longitudinal se expone el vientre muscular del transverso del abdomen (especialmente carnoso en el tercio superior, haciéndose aponeurótico por debajo de la línea arqueada). Sus fibras musculares se disecan hacia atrás con cauterio o tijera fría protegiendo el peritoneo subyacente.",
                            "Liberado el transverso del abdomen, el cirujano progresa lateralmente en el plano preperitoneal o entre la fascia transversalis y el músculo psoas/cuadrado lumbar mediante disección roma controlada; si ocurren pequeños desgarros peritoneales deben repararse al momento con sutura absorbible o epiplón para evitar contacto visceral con la malla. Un truco de orientación crucial consiste en iniciar la liberación en el tercio superior donde el músculo es carnoso e inconfundible, y luego descender siguiendo el mismo plano avascular detrás de la vaina posterior hacia la región inguinal.",
                            "Los límites de esta disección panorámica abarcan cranealmente el centro tendinoso del diafragma y espacio subxifoideo, caudalmente el espacio prevesical de Retzius y el espacio preperitoneal pélvico de Bogros exponiendo ligamentos de Cooper, y lateralmente los músculos psoas bilateralmente, creando un compartimento profundo vastísimo sin despegar colgajos cutáneos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la liberación posterior del transverso de Novitsky, ¿a qué lado respecto a los paquetes neurovasculares toracoabdominales debe realizarse la incisión de la lámina posterior de la vaina del recto y qué sucede si te equivocas de lado?",
                            "respuesta": "Se incide de 0.5 a 1 cm medial a los paquetes neurovasculares. Incidir lateralmente a ellos secciona las ramas motoras de los rectos abdominales, provocando denervación segmentaria, atrofia muscular y abombamiento lateral crónico.",
                        },
                    },
                    {
                        "titulo": "Cierre de capas y colocación de malla retromuscular gigante",
                        "rotulos": [
                            "Reconstrucción de piso posterior",
                            "Tipo y tamaño de prótesis",
                            "Fijación mínima o sin fijación",
                            "Drenajes y cierre de línea alba",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Aproximación fascial sin tensión con suturas de absorción lenta y técnica de cierre de capas anterior y posterior en pared abdominal compleja.",
                        ),
                        "puntos": [
                            "Concluida la liberación bilateral, se aproxima la lámina posterior de la vaina del recto en la línea media con sutura continua absorbible para reconstruir un piso peritoneal continuo y aislado de las vísceras. Si existen defectos residuales pequeños se refuerzan con saco herniario redundante, epiplón o malla absorbible fina interpuesta.",
                            "Sobre este piso vascularizado se despliega una malla sintética macroporosa de polipropileno no recubierta de gran formato (frecuentemente de 30 x 30 cm o mayor), cubriendo holgadamente toda la disección desde el espacio retroxifoideo hasta Retzius y lateralmente hacia los psoas, con traslape amplio más allá de cualquier defecto previo. Cuando un defecto único excepcionalmente ancho exige aún mayor superficie protésica, pueden unirse con sutura continua de polipropileno dos mallas grandes en configuración romboidal sin dejar pliegues ni dobleces que favorezcan seroma crónico o infección.",
                            "Gracias al principio físico de Pascal y al confinamiento anatómico dentro del gran bolsillo retromuscular cerrado, la prótesis queda inmóvil y requiere fijación mínima o nula (a lo sumo puntos transfasciales suaves o suturas a ligamentos de Cooper e inferior al xifoides), reduciendo radicalmente el dolor posoperatorio crónico por tachuelas o suturas rígidas.",
                            "Se dejan dos drenajes cerrados de succión sobre la malla para evacuar seroma y favorecer la aposición tisular, y se restaura la línea alba anterior mediante sutura continua de mordidas cortas sin tensión por delante del recto, logrando fisiología parietal reconstruida y tasas de recurrencia cercanas al 5 por ciento a mediano plazo. El uso de sutura continua con relación longitud de sutura respecto a longitud de herida igual o superior a 4 a 1 reduce adicionalmente dehiscencias y eventraciones tardías en la línea media.",
                        ],
                    },
                    {
                        "titulo": "Comparación estratégica: anterior vs. posterior vs. malla intraperitoneal",
                        "rotulos": [
                            "Ventaja frente a intraperitoneal",
                            "Cuándo preferir liberación posterior",
                            "Evitar doble separación simultánea",
                            "Alternativas mínimamente invasivas",
                        ],
                        "puntos": [
                            "Frente a la reparación laparoscópica con malla intraperitoneal, la reconstrucción retromuscular con liberación del transverso evita el contacto directo de prótesis o dispositivos de fijación con el intestino, reduce adherencias densas, disminuye fístulas o erosión protésica, permite usar polipropileno no recubierto de menor costo y facilita reconstruir la línea alba en defectos mayores de 10 cm.",
                            "La separación posterior es preferible en hernias gigantes (>10–12 cm), defectos con extensión lateral o paraestomal, recurrencias múltiples, pacientes obesos o diabéticos con riesgo alto de necrosis cutánea y casos con cicatrices subcostales o necesidad de retirar mallas intraperitoneales previas adheridas. Además ofrece la enorme ventaja práctica de poder ejecutarse tanto en posición de abordaje medio como en hernias suprapúbicas o subxifoideas difíciles, integrando el defecto al gran espacio preperitoneal unificado entre ambas caderas y los arcos costales.",
                            "Como regla de oro reconstructiva, no deben combinarse de rutina una separación anterior y una posterior en el mismo lado durante un mismo tiempo quirúrgico, pues desestabilizaría simultáneamente las tres capas musculares laterales aumentando el riesgo de debilidad crónica, abombamiento o eventración lateral refractaria.",
                            "En centros especializados y casos seleccionados, los abordajes endoscópicos o robóticos totalmente extraperitoneales extendidos permiten ejecutar Rives-Stoppa y liberación posterior del transverso con incisiones mínimas, menor dolor agudo y menor estancia hospitalaria, manteniendo los mismos principios anatómicos de preservación neurovascular que la vía abierta.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente obesa con hernia ventral M2–M4 recurrente de 13 cm y dos mallas intraperitoneales previas adheridas requiere reconstrucción definitiva. ¿Por qué prefieres la liberación posterior del transverso frente a una tercera malla intraperitoneal?",
                            "respuesta": "Porque el plano retromuscular y preperitoneal aísla la prótesis de las vísceras, permite retirar las mallas previas problemáticas, restaura funcionalmente la línea alba en defectos mayores de 10 cm, evita colgajos cutáneos de riesgo y permite implantar polipropileno macroporoso no recubierto con fijación mínima.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa de planos reconstructivos en hernia ventral compleja",
                    "columnas": ["Técnica", "Estructura seccionada", "Avance típico/lado", "Perfil de complicación cutánea y uso ideal"],
                    "filas": [
                        ["Rives-Stoppa", "Lámina posterior medial (sin cortar músculo)", "Hasta defectos 8–10 cm", "Mínimo riesgo cutáneo; estándar en línea media moderada"],
                        ["Ramírez abierta", "Aponeurosis oblicuo externo lateral", "8–10 cm umbilical", "Alto (25–45 % necrosis/seroma) por colgajos amplios"],
                        ["Ramírez preservadora/endosc.", "Oblicuo externo preservando perforantes", "6–9 cm umbilical", "Moderado-bajo; alternativa sin abrir retroperitoneo"],
                        ["Liberación transverso (Novitsky)", "Músculo transverso medial a nervios", "8–12 cm + plano psoas", "Bajo riesgo cutáneo; gigante, lateral, obeso o recidivada"],
                        ["Intraperitoneal onlay", "Ninguna (fijación peritoneal)", "Defectos <=6–8 cm", "Bajo cutáneo, pero adherencias y mayor costo protésico"],
                    ],
                },
                "banderas_rojas": [
                    "Incidir la lámina posterior por fuera de los nervios intercostales durante la liberación posterior, paralizando el recto abdominal.",
                    "Realizar colgajos dermograsos amplios tipo Ramírez clásico en obesos mórbidos, fumadores o diabéticos con cicatrices transversales.",
                    "Combinar separación anterior y posterior en el mismo flanco en un solo tiempo quirúrgico, desestabilizando la pared lateral.",
                    "Colocar malla sintética macroporosa no recubierta sobre un piso peritoneal con desgarros abiertos no reparados en contacto visceral.",
                    "Omitir la restauración de la línea alba dejando una reparación en puente sistemática cuando era factible avanzar los planos.",
                ],
                "perlas": [
                    "Los paquetes neurovasculares toracoabdominales marcan el límite lateral del espacio de Rives-Stoppa: en la liberación posterior siempre se corta medial a ellos.",
                    "Por debajo de la línea arqueada el músculo transverso carece de componente muscular grueso; la disección transcurre suavemente hacia Retzius y Bogros.",
                    "La separación posterior del transverso permite mallas gigantes retromusculares sin fijación invasiva, apoyadas en la presión intraabdominal (ley de Pascal).",
                    "La separación anterior abierta sacrifica perforantes periumbilicales; usar túneles preservadores o vía endoscópica abate casi a la mitad las heridas complejas.",
                    "Repara inmediatamente cualquier ojal peritoneal posterior con sutura absorbible o parche de epiplón antes de extender la prótesis retromuscular.",
                    "Evita el contacto visceral directo con polipropileno no recubierto; frente a la malla intraperitoneal, el plano retromuscular aporta mejor integración y durabilidad.",
                ],
            },
            "guion": {
                "entrada": "En el segundo tema de Cirugía General R3 exploramos las grandes herramientas de la reconstrucción miofascial: el plano retromuscular de Rives-Stoppa, la separación anterior de Ramírez y la separación posterior mediante liberación del músculo transverso del abdomen descrita por Novitsky.",
                "puentes": [
                    "Iniciaremos repasando los límites anatómicos del espacio retromuscular de Rives-Stoppa y por qué los nervios toracoabdominales definen su frontera.",
                    "En seguida analizaremos la separación anterior clásica de Ramírez, su ganancia de avance y el costo vascular de los colgajos cutáneos amplios.",
                    "Después conoceremos las variantes preservadoras de perforantes y endoscópicas diseñadas para proteger la piel sin perder avance medial.",
                    "El núcleo técnico llegará con la separación posterior mediante liberación del músculo transverso del abdomen, paso a paso desde la línea semilunar hasta el psoas.",
                    "Posteriormente revisaremos cómo reconstruir el piso posterior, extender una malla gigante sin fijación agresiva y cerrar la línea alba sin tensión.",
                    "Terminaremos comparando ventajas y selección estratégica entre vía anterior, liberación posterior y malla intraperitoneal.",
                ],
                "cierre": "Cuando respetas los nervios mediales a la línea semilunar, proteges las perforantes cutáneas y colocas la prótesis en un gran bolsillo vascularizado detrás del recto, la reconstrucción parietal se vuelve duradera y fisiológica.",
            },
            "tarjetas": [
                card("¿Qué estructura anatómica delimita lateralmente el espacio retromuscular estándar de Rives-Stoppa?", "La línea semilunar, lugar donde los paquetes neurovasculares toracoabdominales (T7–T12) perforan la lámina posterior hacia el músculo recto."),
                card("¿Qué plano muscular se secciona en la separación anterior de componentes de Ramírez y a qué distancia de la línea semilunar?", "La aponeurosis del músculo oblicuo externo, aproximadamente 1.5 a 2 cm lateral a la línea semilunar, disecando entre oblicuo externo e interno."),
                card("¿Cuánto avance medial por lado aporta la separación anterior de Ramírez en la región umbilical?", "Aproximadamente 8 a 10 cm por lado a nivel umbilical (3 a 5 cm en epigastrio e hipogastrio)."),
                card("¿Por qué la separación anterior abierta clásica produce hasta 25–45 % de complicaciones de herida quirúrgica?", "Porque los extensos colgajos subcutáneos seccionan las arterias perforantes periumbilicales derivadas de la epigástrica inferior profunda."),
                card("¿Qué ventaja vascular ofrecen la separación anterior preservadora de perforantes y la versión endoscópica?", "Evitan despegar la piel sobre la línea media preservando las perforantes periumbilicales, lo que reduce aproximadamente a la mitad necrosis e infecciones cutáneas."),
                card("¿A qué lado de los paquetes neurovasculares se incide la lámina posterior en la liberación del transverso de Novitsky?", "De 0.5 a 1 cm medial a los paquetes neurovasculares toracoabdominales para preservar intacta la inervación motora del músculo recto."),
                card("¿Cuáles son los límites craneal, caudal y lateral del bolsillo creado tras la liberación posterior del músculo transverso?", "Craneal: centro tendinoso del diafragma y espacio retroxifoideo; caudal: espacios de Retzius y Bogros; lateral: músculos psoas bilateralmente."),
                card("¿Por qué el plano retromuscular con liberación posterior permite desplegar mallas gigantes sin fijación invasiva?", "Porque el confinamiento anatómico del bolsillo posterior cerrado y la presión intraabdominal (principio de Pascal) inmovilizan ampliamente la prótesis."),
                card("¿Qué acción es obligatoria si se produce un ojal o desgarro en la lámina posterior o peritoneo durante la liberación del transverso?", "Repararlo de inmediato con sutura absorbible o interponer epiplón o saco herniario para evitar el contacto directo de asas intestinales con malla sintética no recubierta."),
                card("¿Qué ventajas biomecánicas y biológicas ofrece la malla retromuscular frente a la malla intraperitoneal en defectos >10 cm?", "Evita contacto visceral directo, reduce adherencias y erosiones protésicas, permite usar polipropileno no recubierto económico y restaura mejor la línea alba."),
                card("¿Qué regla evita desestabilización severa de la pared lateral al elegir entre separación anterior y posterior?", "No combinar separación anterior y posterior en el mismo flanco durante el mismo tiempo quirúrgico."),
                card("¿Qué estructura vascular se mantiene adherida a la cara posterior del recto durante toda la disección de Rives-Stoppa?", "Los vasos epigástricos superiores e inferiores profundos, fundamentales para la viabilidad del músculo recto y de las perforantes cutáneas."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 60 años con hernia ventral M2–M3 de 14 cm, diabetes tipo 2 e IMC de 34 kg/m² requiere reconstrucción electiva. ¿Cuál de las siguientes técnicas minimiza el riesgo de necrosis de colgajos cutáneos y permite un bolsillo protésico máximo?",
                    [
                        "Separación posterior mediante liberación del músculo transverso del abdomen con malla retromuscular",
                        "Separación anterior clásica de Ramírez con colgajos subcutáneos amplios bilaterales",
                        "Reparación con sutura primaria continua sin malla en la línea media",
                        "Malla sintética onlay superficial sobre aponeurosis anterior sin cerrar el defecto",
                    ],
                    0,
                    "La liberación posterior del transverso evita crear grandes colgajos dermograsos, preserva la perfusión cutánea y genera un espacio retromuscular/preperitoneal amplio.",
                ),
                preg(
                    "Durante el paso crítico de la técnica de Novitsky, el residente identifica los paquetes neurovasculares toracoabdominales en el borde lateral de la vaina posterior. ¿Dónde debe incidir la lámina posterior?",
                    [
                        "De 2 a 3 cm lateral a la línea semilunar directamente sobre el oblicuo externo",
                        "De 0.5 a 1 cm medial a los paquetes neurovasculares preservando la inervación del recto",
                        "Exactamente sobre la rama principal del nervio para ampliar el campo",
                        "Directamente sobre la arteria epigástrica inferior profunda para ligarla de rutina",
                    ],
                    1,
                    "Incidir medial a los nervios intercostales preserva la inervación motora y sensitiva del recto abdominal y expone las fibras del músculo transverso del abdomen.",
                ),
                preg(
                    "En una separación anterior de componentes clásica de Ramírez, ¿qué músculo o aponeurosis se secciona y cuál es su mayor aporte de avance anatómico?",
                    [
                        "Músculo psoas mayor; 12 cm por lado en región subxifoidea",
                        "Músculo recto abdominal; 4 cm por lado en la pelvis menor",
                        "Aponeurosis del oblicuo externo; 8 a 10 cm por lado a nivel umbilical",
                        "Fascia transversalis; 10 cm por lado solo en el cuadrante inferior derecho",
                    ],
                    2,
                    "La técnica de Ramírez divide longitudinalmente la aponeurosis del oblicuo externo lateral a la línea semilunar, logrando mayor avance en la región umbilical (8–10 cm/lado).",
                ),
                preg(
                    "Al completar la disección posterior bilateral en una hernia incisional de 16 cm, identificas una perforación peritoneal de 3 cm sobre el flanco derecho. ¿Cuál es la conducta obligatoria antes de colocar polipropileno no recubierto?",
                    [
                        "Ignorar el orificio porque la malla formará adherencias protectoras benignas",
                        "Lavar con antiséptico concentrado y dejar el intestino directamente contra el polipropileno",
                        "Cerrar solo la piel y retirar la vaina anterior bilateralmente",
                        "Reparar completamente la brecha con sutura absorbible o parche de epiplón/saco herniario para aislar las vísceras",
                    ],
                    3,
                    "Toda solución de continuidad peritoneal debe cerrarse antes de implantar polipropileno no recubierto para prevenir adherencias severas y fístula enteroprotésica.",
                ),
                preg(
                    "¿Cuál es el límite anatómico principal que impide seguir avanzando lateralmente en un Rives-Stoppa puro sin añadir liberación del transverso?",
                    [
                        "La inserción de los paquetes neurovasculares en la línea semilunar",
                        "La sínfisis del pubis en el espacio de Retzius",
                        "El ligamento redondo hepático en la zona retroxifoidea",
                        "La cresta iliaca anterosuperior en el plano subcutáneo",
                    ],
                    0,
                    "En la línea semilunar perforan las ramas nerviosas toracoabdominales; extender el plano lateral exige realizar liberación del transverso medialmente a ellas.",
                ),
                preg(
                    "Una mujer sometida a dos separaciones de componentes simultáneas (anterior y posterior) en el mismo flanco derecho consulta meses después por abombamiento severo y asimetría parietal. ¿Qué principio quirúrgico se vulneró?",
                    [
                        "Colocar drenajes cerrados sobre la malla retromuscular",
                        "Evitar combinar separación anterior y posterior en el mismo flanco en un solo tiempo",
                        "Utilizar sutura absorbible lenta para aproximar la lámina posterior",
                        "Preservar las arterias epigástricas inferiores adheridas al recto",
                    ],
                    1,
                    "Seccionar simultáneamente oblicuo externo y transverso en el mismo lado debilita severamente el corsé muscular lateral y favorece abombamiento refractario.",
                ),
                preg(
                    "¿Cuál es la ventaja principal de la separación anterior preservadora de perforantes respecto a la técnica clásica abierta con amplios colgajos?",
                    [
                        "Permite dejar abierta la línea alba sin riesgo de recurrencia",
                        "Elimina por completo la necesidad de colocar drenajes o malla",
                        "Preserva la irrigación periumbilical de la epigástrica inferior y reduce casi a la mitad necrosis e infecciones cutáneas",
                        "Aumenta el avance fascial a más de 20 cm por lado",
                    ],
                    2,
                    "Al utilizar túneles estrechos y respetar las perforantes alrededor del ombligo, se conserva la vascularización dermograsa sin sacrificar sustancialmente el avance.",
                ),
                preg(
                    "Tras una reconstrucción retromuscular amplia con liberación posterior del transverso en un paciente con hernia M1–M4, ¿por qué se requiere mínima fijación protésica?",
                    [
                        "Porque las mallas modernas se adhieren químicamente al peritoneo intacto al instante",
                        "Porque la malla queda en el plano subcutáneo donde el vendaje externo impide su movimiento",
                        "Porque el intestino delgado empuja la malla hacia afuera durante la inspiración",
                        "Porque el amplio bolsillo retromuscular cerrado y la presión intraabdominal (ley de Pascal) inmovilizan la prótesis con amplio traslape",
                    ],
                    3,
                    "La contención anatómica entre recto y vaina posterior cerrada más la presión positiva abdominal estabilizan la malla gigante reduciendo dolor por fijación.",
                ),
            ],
            "caso": {
                "titulo": "Elección y ejecución de separación de componentes en hernia M1–M4 compleja",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Intervienes electivamente a un varón de 64 años con IMC de 35 kg/m², diabetes controlada y hernia incisional recurrente M1–M4 de 13 cm tras dos reparaciones previas (una con malla intraperitoneal fallida). Al revisar las capas, el plano de Rives-Stoppa puro no permite cerrar la línea media sin tensión. ¿Qué estrategia eliges?",
                        "opciones": [
                            {"t": "Extender la disección mediante separación posterior con liberación bilateral del músculo transverso del abdomen y malla retromuscular gigante", "ok": True, "ir": "n2", "fb": "Excelente selección: evita colgajos cutáneos de riesgo en un paciente obeso y diabético, y genera el bolsillo retromuscular más amplio disponible."},
                            {"t": "Tallar colgajos cutáneos amplios de flanco a flanco tipo Ramírez abierta clásica", "ok": False, "ir": "n1", "fb": "Alto riesgo de necrosis cutánea e infección de herida quirúrgica en un paciente obeso con diabetes y cirugías previas."},
                            {"t": "Colocar una tercera malla intraperitoneal sin intentar cerrar la línea alba", "ok": False, "ir": "n1", "fb": "Reincidir en la misma estrategia fallida perpetúa las adherencias densas y la disfunción biomecánica parietal."},
                        ],
                    },
                    "n2": {
                        "texto": "Al disecar hacia el borde lateral izquierdo del recto visualizas con claridad los paquetes neurovasculares toracoabdominales penetrando la lámina posterior. ¿Dónde realizas el corte para liberar el músculo transverso?",
                        "opciones": [
                            {"t": "Lateral a los nervios, seccionando también el músculo oblicuo externo en el mismo paso", "ok": False, "ir": "n2", "fb": "Error anatómico grave: denervaría el músculo recto abdominal y desestabilizaría simultáneamente toda la pared lateral."},
                            {"t": "De 0.5 a 1 cm medial a los paquetes neurovasculares sobre la lámina posterior, exponiendo y seccionando el músculo transverso sin dañar peritoneo", "ok": True, "ir": "n3", "fb": "Técnica de libro descrita por Novitsky: proteges la inervación motora del recto y abres con seguridad el plano preperitoneal hasta el psoas."},
                            {"t": "A través de la línea alba directamente hacia el músculo psoas", "ok": False, "ir": "n2", "fb": "No corresponde al plano anatómico y lesionaría vísceras o estructuras retroperitoneales."},
                        ],
                    },
                    "n3": {
                        "texto": "Concluida la liberación bilateral, detectas un pequeño desgarro peritoneal de 2 cm y cierras ambos pisos posteriormente tras repararlo con sutura absorbible. ¿Qué malla colocas y con qué fijación?",
                        "opciones": [
                            {"t": "Malla sintética macroporosa de polipropileno no recubierta de gran formato en espacio retromuscular con fijación mínima, drenajes cerrados y cierre de línea alba", "ok": True, "ir": "fin", "fb": "Reconstrucción óptima: aprovechas el plano bien vascularizado, evitas contacto visceral directo y minimizas dolor crónico por fijación rígida."},
                            {"t": "Malla microporosa de ePTFE sin drenajes y fijada con doble corona de tachuelas metálicas", "ok": False, "ir": "n3", "fb": "El ePTFE tiene peor integración y alto riesgo de infección persistente; las tachuelas elevan dolor crónico."},
                            {"t": "Dejar el polipropileno enrollado sobre la piel subcutánea sin cerrar la lámina anterior", "ok": False, "ir": "n3", "fb": "Contraindicado: pierde el beneficio biomecánico y expone la prótesis a contaminación superficial."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Seleccionaste la liberación posterior del músculo transverso, preservaste los nervios intercostales y reconstruiste un bolsillo retromuscular gigante sin tensión.",
                    },
                },
            },
            "guias": [
                {"nombre": "EHS — Midline Incisional Hernia Guidelines (Sanders et al.)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37727928/"},
                {"nombre": "Novitsky YW et al. — Transversus Abdominis Muscle Release: Posterior Component Separation", "anio": 2012, "url": "https://pubmed.ncbi.nlm.nih.gov/22607741/"},
                {"nombre": "Ramirez OM et al. — Components Separation Method for Abdominal-Wall Defects", "anio": 1990, "url": "https://pubmed.ncbi.nlm.nih.gov/2143588/"},
                {"nombre": "Liang MK et al. — Ventral Hernia Management: Expert Consensus Guided by Systematic Review", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28009730/"},
                {"nombre": "SAGES — Guidelines for Laparoscopic Ventral Hernia Repair", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27422242/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b4-hernias-paraestomales-lumbares",
            "numero": 3,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Hernias paraestomales, lumbares y de flanco",
            "subtitulo": "Clasificación EHS de hernias paraestomales (I–IV), técnicas Sugarbaker, keyhole y sandwich, triángulos lumbares de Petit y Grynfeltt, zonas L1–L4 y mallas en campos contaminados",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación EHS I–IV, lateralización intestinal tipo Sugarbaker modificada, anatomía de Petit y Grynfeltt, zonas L1–L4 y selección protésica en campos limpios-contaminados y contaminados",
            "preguntaInicial": "Un paciente de 68 años con colostomía terminal permanente desarrolla hernia paraestomal tipo III de 7 cm y en la sala vecina ingresa una mujer con hernia lumbar postnefrectomía pegada a la cresta iliaca: ¿por qué falla tanto el keyhole simple y qué malla respalda hoy la evidencia en campos limpios-contaminados o contaminados?",
            "resumen": {
                "intro": "Las hernias paraestomales, lumbares y de flanco constituyen defectos complejos fuera de la línea media cuya reparación presenta altas tasas de recurrencia por la presencia de un estoma activo, la cercanía de márgenes óseos que limitan el traslape y el riesgo frecuente de contaminación bacteriana. Dominar las clasificaciones de la Sociedad Europea de Hernia, la técnica de Sugarbaker modificada, la anatomía de los triángulos lumbares y la evidencia contemporánea sobre mallas en campos contaminados resulta esencial en el nivel R3.",
                "secciones": [
                    {
                        "titulo": "Clasificación EHS y prevención de las hernias paraestomales",
                        "rotulos": [
                            "Criterios EHS tipos I a IV",
                            "Confección adecuada del estoma",
                            "Debate sobre malla profiláctica",
                            "Selección para cirugía",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b4-svg-paraestomales-lumbares",
                            "Esquema operativo de la clasificación EHS de hernias paraestomales, técnicas Sugarbaker y keyhole, límites lumbares y elección de malla.",
                        ),
                        "puntos": [
                            "La Sociedad Europea de Hernia clasifica las hernias paraestomales en cuatro tipos considerando el diámetro del defecto (menor o igual a 5 cm frente a mayor de 5 cm) y la presencia o ausencia de hernia incisional concomitante: tipo I (<=5 cm aislada), tipo II (<=5 cm con incisional), tipo III (>5 cm aislada) y tipo IV (>5 cm con incisional), además de indicar si es primaria o recidivada.",
                            "La incidencia supera el 30 a 50 por ciento en colostomías terminales permanentes a largo plazo. Los principios preventivos incluyen planear el marcaje preoperatorio evitando pliegues, pasar el asa a través del músculo recto abdominal con apertura ajustada a dos traveses de dedo y controlar factores como obesidad, tabaquismo y aumento crónico de presión intraabdominal. También conviene documentar con precisión si existe prolapso, retracción, estenosis o dermatitis periestomal severa, ya que cualquiera de estas alteraciones modifica el abordaje reconstructivo final.",
                            "Las guías europeas de 2018 recomendaron colocar malla profiláctica retromuscular en colostomías terminales electivas por su reducción sustancial de hernias clínicas; sin embargo, ensayos posteriores con seguimiento prolongado y diseños aleatorizados diversos han avivado el debate al reportar beneficios heterogéneos y preocupación por complicaciones tardías, por lo que hoy se individualiza su uso según riesgo y experiencia.",
                            "Cuando existe indicación quirúrgica (dolor, encarcelamiento, dificultad de sellado del dispositivo o ulceración cutánea), se prefiere reparar si el estoma es definitivo; ante estomas temporales siempre resulta preferible valorar el cierre o restitución del tránsito intestinal en lugar de implantar una malla paraestomal innecesaria. En pacientes con cáncer colorrectal o enfermedad inflamatoria intestinal en seguimiento, una colonoscopía o tomografía reciente debe descartar previamente recurrencia tumoral local o actividad inflamatoria grave antes de reconstruir la pared abdominal.",
                        ],
                    },
                    {
                        "titulo": "Reparación paraestomal: Sugarbaker modificada, keyhole, sandwich y reubicación",
                        "rotulos": [
                            "Técnica Sugarbaker modificada",
                            "Técnica keyhole y sus fallas",
                            "Técnica sandwich y Pauli",
                            "Reubicación del estoma",
                        ],
                        "puntos": [
                            "La técnica de Sugarbaker modificada (abierta, laparoscópica o retromuscular) constituye la opción con menor recurrencia en hernias paraestomales (habitualmente 10 a 15 por ciento). Consiste en lateralizar el segmento intestinal aferente sobre la malla de modo que la prótesis íntegra cubra el orificio herniario y el asa emerja por un borde lateral, creando un efecto valvular antifuga.",
                            "La técnica keyhole emplea una malla con un corte u ojal central a través del cual se pasa el estoma; aunque es sencilla, su defecto intrínseco en la malla tiende a ensancharse por las fuerzas radiales de tensión abdominal, generando tasas de recurrencia más altas (25 a 35 por ciento o mayores), especialmente con mallas sintéticas elásticas.",
                            "La técnica sandwich combina ambas estrategias en pacientes seleccionados (un parche keyhole profundo más un refuerzo tipo Sugarbaker superpuesto) buscando abatir recidivas complejas, aunque aumenta la carga protésica. En hernias tipos II y IV con gran hernia incisional, la técnica retromuscular de Pauli integra liberación posterior del transverso con lateralización de Sugarbaker extraperitoneal. Esta variante evita que la malla quede expuesta directamente dentro del peritoneo y permite corregir en un solo tiempo tanto el defecto de la línea media como el orificio paraestomal.",
                            "La simple reubicación del estoma al lado opuesto sin malla presenta tasas prohibitivas de recurrencia tanto en el nuevo sitio (hasta 50 por ciento) como en el defecto antiguo; por ello se reserva exclusivamente para necrosis, isquemia, retracción intratable o infección severa que impida conservar el emplazamiento actual, siempre protegiendo ambos defectos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 66 años con colostomía terminal permanente definitiva presenta hernia paraestomal tipo III (defecto de 7 cm, sin hernia incisional) con fugas frecuentes de la bolsa. ¿Qué técnica ofrece menor tasa de recurrencia a mediano plazo?",
                            "respuesta": "La reparación tipo Sugarbaker modificada (laparoscópica o retromuscular), ya que lateraliza el asa colónica bajo una malla íntegra sin perforación central, logrando menor recurrencia que el keyhole o la simple reubicación.",
                        },
                    },
                    {
                        "titulo": "Anatomía quirúrgica de las hernias lumbares: Petit y Grynfeltt",
                        "rotulos": [
                            "Triángulo inferior de Petit",
                            "Triángulo superior de Grynfeltt",
                            "Hernias lumbares adquiridas",
                            "Estudio tomográfico obligado",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Preparación quirúrgica y posicionamiento en decúbito lateral estricto para exposición segura de hernias lumbares y de flanco.",
                        ),
                        "puntos": [
                            "El triángulo lumbar inferior de Petit es una zona de debilidad delimitada inferiormente por la cresta iliaca, lateralmente por el borde posterior del músculo oblicuo externo y medialmente por el borde lateral del dorsal ancho; su piso está formado por el músculo oblicuo interno y la fascia lumbar.",
                            "El triángulo o cuadrilátero lumbar superior de Grynfeltt-Lesshaft es anatómica y clínicamente más frecuente y grande que el de Petit: lo limitan superiormente la duodécima costilla y el serrato posterior inferior, medialmente el erector espinal y lateralmente el borde posterior del oblicuo interno; su piso corresponde a la aponeurosis del transverso del abdomen.",
                            "Las hernias lumbares adquiridas —mucho más comunes que las congénitas— suelen ser secundarias a trauma penetrante o cerrado con desgarro de la cresta iliaca, abscesos retroperitoneales previos o incisiones de nefrectomía y acceso vascular retroperitoneal, comportándose muchas veces como denervaciones segmentarias mixtas o defectos musculofasciales reales.",
                            "La tomografía computarizada con contraste define si el contenido es grasa retroperitoneal, colon, riñón o intestino delgado, distingue un verdadero anillo herniario de una pseudohernia por atrofia neurogénica (donde la malla no siempre corrige la asimetría sin plicatura) y precisa exactamente la relación con costillas, cresta iliaca y nervios ilioinguinal o iliohipogástrico. Además permite estimar el área total del defecto y la calidad del remanente muscular para decidir entre reparación laparoscópica preperitoneal o abordaje abierto en decúbito lateral.",
                        ],
                    },
                    {
                        "titulo": "Hernias de flanco y zonas laterales L1–L4 de la clasificación EHS",
                        "rotulos": [
                            "Clasificación lateral L1 a L4",
                            "Fijación ósea y traslape",
                            "Plano retromuscular preperitoneal",
                            "Cuidado de estructuras vecinas",
                        ],
                        "puntos": [
                            "En la clasificación de Muysoms de la Sociedad Europea de Hernia, los defectos fuera de la línea media (laterales a las vainas de los rectos) se dividen en cuatro zonas: L1 subcostal (entre reborde costal y línea horizontal 3 cm arriba del ombligo), L2 de flanco (lateral al recto entre los planos 3 cm arriba y abajo del ombligo), L3 iliaca y L4 lumbar.",
                            "El desafío biomecánico central de las hernias L1–L4 consiste en conseguir un traslape protésico suficiente de al menos 5 cm en dirección a límites rígidos como el reborde costal, la cresta iliaca o el retroperitoneo posterior; la fijación superficial exclusiva a los bordes musculares adelgazados conduce rápidamente a falla mecánica y recurrencia.",
                            "La técnica de elección suele ser la colocación retromuscular o preperitoneal extendida mediante posicionamiento en decúbito lateral flexionado, movilizando el peritoneo junto con el colon (maniobra visceral medial) hacia la línea media para abrir un lecho amplio que cubra desde el psoas y la fascia renal hasta la vaina del recto ipsilateral.",
                            "En el borde inferior e interno se asegura la malla al ligamento de Cooper, al periostio de la cresta iliaca mediante anclajes óseos o suturas transóseas cuando el margen fascial es nulo, y en el margen superior por detrás de las costillas evitando lesionar los vasos subcostales, el uréter, los vasos iliacos o los nervios femorocutáneo lateral e iliohipogástrico. Conviene identificar y proteger visualmente las ramas del plexo lumbar sobre la cara anterior del psoas antes de colocar cualquier sutura o dispositivo de fijación profundo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la reparación abierta de una hernia de flanco L3 secundaria a extracción de injerto óseo en cresta iliaca, no existe ceja fascial inferior para traslape de 5 cm. ¿Cómo aseguras inferiormente la malla preperitoneal?",
                            "respuesta": "Diseccionando el espacio preperitoneal pélvico y fijando la malla firmemente al periostio de la cresta iliaca o con anclajes óseos seguros (y al ligamento de Cooper medialmente), evitando lesiones de los nervios femorocutáneo lateral e ilioinguinal.",
                        },
                    },
                    {
                        "titulo": "Grados de contaminación VHWG/CDC y elección de mallas",
                        "rotulos": [
                            "Clasificación CDC y VHWG",
                            "Malla sintética macroporosa",
                            "Biosintética de absorción lenta",
                            "Malla biológica y costos",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de fijación segura de prótesis en espacios preperitoneales y márgenes periósticos de la pared lateral.",
                        ),
                        "puntos": [
                            "La toma de decisiones protésica exige clasificar la herida según CDC (limpia, limpia-contaminada, contaminada, sucia) y la escala modificada de Ventral Hernia Working Group (grado 1 bajo riesgo; grado 2 comorbilidades como obesidad, diabetes o tabaquismo; grado 3 potencialmente contaminada por estoma, enterotomía o infección previa; y grado 4 francamente infectada).",
                            "El paradigma clásico prohibía mallas sintéticas fuera de campos limpios; sin embargo, el ensayo clínico aleatorizado multicéntrico de Rosen en JAMA Surgery (2022) comparó polipropileno macroporoso permanente frente a malla biológica porcina en reparaciones retromusculares de hernias limpias-contaminadas y contaminadas, demostrando recurrencia significativamente menor con malla sintética (5.6 contra 20.5 por ciento) a dos años sin exceso significativo de infecciones mayores. Estos resultados consolidan una selección basada en evidencia y evitan el gasto elevado y la falla estructural precoz asociados al uso indiscriminado de prótesis biológicas en campos controlados.",
                            "Las mallas biosintéticas de absorción lenta (como poli-4-hidroxibutirato o copolímeros de glicólico/carbonato de trimetileno) representan una alternativa intermedia en pacientes seleccionados de grado 3 con alto temor a infección crónica, ya que se reabsorben en 12 a 18 meses sustituyéndose por tejido fibroso nativo a un costo inferior al biológico, aunque con mayor recidiva a largo plazo que la prótesis permanente. La elección final debe equilibrar carga bacteriana real, estado inmunitario, nutrición y posibilidad de vigilancia clínica estrecha posoperatoria.",
                            "Las mallas biológicas de matriz dérmica acelular porcina o humana quedan hoy reservadas para escenarios muy concretos como cobertura temporal de vísceras expuestas, campos francamente sucios o pacientes sépticos con desnutrición extrema en quienes resulta inviable implantar sintético permanente; nunca se recomienda usar mallas microporosas o recubiertas laminadas en campos contaminados.",
                        ],
                    },
                    {
                        "titulo": "Estrategia perioperatoria en contaminación y complicaciones específicas",
                        "rotulos": [
                            "Aislamiento y cierre escalonado",
                            "Prevención de estenosis e isquemia",
                            "Vigilancia de seroma y hematoma",
                            "Cuándo optar por reparación diferida",
                        ],
                        "puntos": [
                            "Durante cualquier reparación paraestomal o con apertura programada del tracto digestivo se recomienda aislar temporalmente el estoma con sutura o bolsa estéril, administrar antibióticos profilácticos con cobertura gramnegativa y anaerobia, cambiar guantes e instrumental antes de abrir la malla e irrigar copiosamente el plano retromuscular antes del cierre.",
                            "En la técnica de Sugarbaker debe cuidarse que la malla no acode bruscamente ni estrangule el colon aferente; un túnel holgado pero continente evita obstrucción intestinal aguda, isquemia del asa exteriorizada o fístula por decúbito protésico sobre la serosa colónica.",
                            "En las hernias lumbares y de flanco los drenajes cerrados de succión en el espacio preperitoneal reducen seromas voluminosos y permiten monitorear sangrado retroperitoneal temprano; además es esencial advertir preoperatoriamente al paciente sobre asimetría residual si existe componente de atrofia o pseudohernia denervada.",
                            "En urgencias con peritonitis fecaloidea franca (CDC clase IV), inestabilidad hemodinámica o absceso masivo no controlado, la prioridad es el control de daños y el foco séptico: se evita implantar malla permanente en ese tiempo y se opta por cierre autólogo temporal o puente absorbible fino con reconstrucción definitiva diferida. Pasados varios meses de recuperación metabólica y erradicación completa de la sepsis se reevalúa con tomografía para planificar una reparación definitiva duradera en campo limpio.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón con colostomía terminal definitiva y hernia paraestomal tipo III se opera en campo limpio-contaminado con manipulación intestinal controlada. ¿Qué medidas intraoperatorias reducen la contaminación protésica antes de desplegar la malla retromuscular?",
                            "respuesta": "Aislar el estoma con sutura o barrera adhesiva estéril, administrar profilaxis antibiótica contra gramnegativos y anaerobios, completar primero el tiempo contaminado, irrigar abundantemente el lecho y cambiar guantes, campos superficiales e instrumental antes de manipular la malla.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación EHS de hernias paraestomales y comparación de mallas en campo contaminado",
                    "columnas": ["Categoría", "Definición o composición", "Conducta o hallazgo clave", "Tasa relativa de recurrencia"],
                    "filas": [
                        ["EHS Tipo I / II", "Defecto <=5 cm aislada (I) o + incisional (II)", "II suele beneficiarse de abordaje retromuscular combinado", "Menor si se asocia Sugarbaker"],
                        ["EHS Tipo III / IV", "Defecto >5 cm aislada (III) o + incisional (IV)", "IV compleja: valorar liberación posterior + Pauli/Sugarbaker", "Alta con sutura simple o keyhole"],
                        ["Polipropileno macroporoso", "Sintética permanente monofilamento", "Superior en RCT Rosen 2022 (campos limpios-contam./contam.)", "Más baja (5.6 % a 2 años)"],
                        ["Biosintética lenta", "Reabsorción gradual 12–18 meses", "Opción intermedia en riesgo elevado sin infección franca", "Intermedia"],
                        ["Biológica (matriz dérmica)", "Colágeno acelular porcino/humano", "Solo casos selectos de campo sucio o cobertura visceral", "Más alta (20.5 % a 2 años)"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar reubicar simplemente una colostomía al cuadrante opuesto sin colocar malla en ninguno de los dos defectos.",
                    "Fijar una malla de flanco o lumbar únicamente a bordes musculares atróficos sin lograr traslape óseo o preperitoneal hacia el psoas.",
                    "Confundir una pseudohernia por denervación posnefrectomía con un defecto herniario puro sin advertir al paciente sobre abombamiento residual.",
                    "Colocar malla sintética microporosa o laminada en un campo contaminado o durante peritonitis fecaloidea inestable.",
                    "Tensión o acodamiento agudo del asa intestinal aferente bajo el borde lateral de una malla de Sugarbaker.",
                ],
                "perlas": [
                    "Los tipos EHS II y IV de hernia paraestomal se definen por la coexistencia de una hernia incisional en la línea media.",
                    "La técnica de Sugarbaker modificada lateraliza el asa y ofrece consistentemente menos recurrencias que la reparación keyhole aislada.",
                    "Regla anatómica rápida: Petit es el triángulo inferior (cresta iliaca); Grynfeltt es el superior (duodécima costilla) y suele ser el más frecuente.",
                    "Según el ensayo de Rosen (2022), en campos limpios-contaminados y contaminados la malla retromuscular de polipropileno macroporoso superó ampliamente a la biológica en recurrencia.",
                    "En zonas laterales L1–L4, el éxito depende de la disección preperitoneal amplia y la fijación a estructuras firmes (Cooper, cresta iliaca, espacio retrocostal).",
                    "Ante un estoma temporal, la mejor reparación de una hernia paraestomal no urgente suele ser la restitución del tránsito intestinal.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tercer tema de Cirugía General R3 para resolver tres escenarios técnicos complejos fuera de la línea media: las hernias paraestomales, las hernias lumbares y de flanco, y la elección basada en evidencia de mallas en campos contaminados.",
                "puentes": [
                    "Comenzaremos con la clasificación EHS de hernias paraestomales tipos I a IV, sus principios preventivos y el debate vigente sobre la malla profiláctica.",
                    "Después compararemos las técnicas Sugarbaker modificada, keyhole, sandwich y la reubicación del estoma según sus tasas de recurrencia.",
                    "Luego revisaremos los límites anatómicos exactos de los triángulos lumbares de Petit y Grynfeltt y el valor de la tomografía para distinguir pseudohernias.",
                    "En cuarto lugar abordaremos las zonas laterales L1 a L4 de la clasificación EHS y la fijación ósea o preperitoneal profunda.",
                    "Enseguida analizaremos las escalas de contaminación CDC y VHWG y el giro de paradigma sobre polipropileno macroporoso frente a malla biológica.",
                    "Concluiremos integrando las medidas intraoperatorias de aislamiento, drenaje y manejo de urgencias sépticas con peritonitis fecaloidea.",
                ],
                "cierre": "Fuera de la línea media el traslape lo dictan los huesos, en los estomas manda la lateralización tipo Sugarbaker y en la contaminación controlada la evidencia respalda planos retromusculares bien vascularizados con polipropileno macroporoso.",
            },
            "tarjetas": [
                card("¿Cómo clasifica la Sociedad Europea de Hernia las hernias paraestomales tipos I a IV?", "Por diámetro (<=5 cm vs. >5 cm) y hernia incisional concomitante: I <=5 aislada; II <=5 + incisional; III >5 aislada; IV >5 + incisional."),
                card("¿Por qué la técnica de Sugarbaker modificada logra menor tasa de recurrencia que el keyhole?", "Porque utiliza una malla íntegra sin orificio central y lateraliza el asa intestinal aferente creando un efecto valvular, evitando la dilatación radial de una ranura."),
                card("¿En qué consiste la técnica sandwich y cuándo suele utilizarse?", "En combinar una malla keyhole profunda con un parche superpuesto tipo Sugarbaker en hernias paraestomales complejas o recidivadas."),
                card("¿Cuál es el resultado habitual de reubicar simplemente una colostomía al lado opuesto sin malla?", "Altísimas tasas de recidiva: hasta 50 % en el nuevo estoma además de riesgo de hernia incisional en el sitio previo cerrado."),
                card("¿Qué estructuras delimitan el triángulo lumbar inferior de Petit?", "Inferiormente la cresta iliaca, lateralmente el borde posterior del oblicuo externo y medialmente el borde lateral del dorsal ancho."),
                card("¿Qué estructuras delimitan el triángulo lumbar superior de Grynfeltt y por qué es clínicamente relevante?", "Duodécima costilla y serrato posterior inferior arriba, erector espinal medial y oblicuo interno lateral; es más grande y frecuente que el de Petit."),
                card("¿Qué zonas laterales corresponden a L1, L2, L3 y L4 en la clasificación EHS de Muysoms?", "L1 subcostal, L2 flanco, L3 iliaca y L4 lumbar, todas localizadas por fuera del borde lateral de la vaina de los rectos."),
                card("¿Qué hallazgo tomográfico distingue una pseudohernia de flanco de una hernia lumbar verdadera?", "La ausencia de anillo fascial con atrofia o adelgazamiento muscular difuso secundario a denervación segmentaria (por ejemplo tras lumbotomía)."),
                card("¿Qué alternativa de fijación resulta esencial cuando una hernia L3 o L4 carece de ceja fascial junto a la cresta iliaca?", "Extender la malla preperitonealmente y fijarla con suturas transóseas o anclajes al periostio de la cresta iliaca y ligamento de Cooper medialmente."),
                card("¿Qué demostró el ensayo aleatorizado de Rosen en JAMA Surgery (2022) sobre hernias ventrales contaminadas?", "Que la malla retromuscular de polipropileno macroporoso redujo la recurrencia a 2 años frente a malla biológica (5.6 % contra 20.5 %) sin exceso de infecciones mayores."),
                card("¿Qué papel ocupan actualmente las mallas biosintéticas de absorción lenta en reconstrucción de pared contaminada?", "Opción intermedia en pacientes grado 3 seleccionados: aportan soporte temporal reabsorbiéndose en 12–18 meses, con menor costo que biológicas pero más recidiva que polipropileno."),
                card("¿En qué circunstancia aguda está contraindicado implantar una malla sintética permanente durante una hernia complicada?", "En peritonitis fecaloidea franca (CDC clase IV), sepsis no controlada o inestabilidad hemodinámica, donde se prioriza control séptico y cierre temporal."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 70 años con colostomía terminal definitiva tras resección abdominoperineal presenta hernia paraestomal de 6.5 cm acompañada de hernia incisional de línea media de 8 cm. Según la EHS, ¿cómo se clasifica?",
                    [
                        "Hernia paraestomal EHS tipo IV (mayor de 5 cm con hernia incisional concomitante)",
                        "Hernia paraestomal EHS tipo I (menor de 5 cm aislada)",
                        "Hernia paraestomal EHS tipo II (menor de 5 cm con incisional)",
                        "Hernia lateral L2 subcostal pura",
                    ],
                    0,
                    "En la clasificación EHS, los defectos >5 cm acompañados de hernia incisional corresponden al tipo IV.",
                ),
                preg(
                    "¿Cuál de las siguientes técnicas de reparación paraestomal definitiva demuestra consistentemente la menor tasa de recurrencia a largo plazo?",
                    [
                        "Cierre fascial primario alrededor del estoma sin malla",
                        "Técnica de Sugarbaker modificada con lateralización intestinal sobre malla íntegra",
                        "Reubicación aislada del estoma al cuadrante inferior derecho sin refuerzo protésico",
                        "Técnica keyhole utilizando una malla microporosa elástica con ojal grande",
                    ],
                    1,
                    "La lateralización tipo Sugarbaker elimina el corte central en la prótesis y logra menores tasas de recurrencia (10–15 %) que keyhole o sutura primaria.",
                ),
                preg(
                    "Una mujer de 62 años desarrolla protrusión lumbar alta justo por debajo de la duodécima costilla, lateral al erector espinal y medial/posterior al oblicuo interno. ¿Qué defecto anatómico presenta?",
                    [
                        "Triángulo inferior de Petit",
                        "Hernia obturatriz intrapélvica",
                        "Triángulo lumbar superior de Grynfeltt-Lesshaft",
                        "Hernia de Spiegel semilunar inferior",
                    ],
                    2,
                    "El espacio de Grynfeltt se ubica bajo la duodécima costilla entre el erector espinal y el oblicuo interno y es la hernia lumbar más frecuente.",
                ),
                preg(
                    "Un varón de 56 años es operado de forma electiva para reconstrucción retromuscular de hernia ventral contaminada concomitante con cierre de estoma (CDC clase III). De acuerdo con la evidencia del ensayo de Rosen (2022), ¿qué prótesis ofrece la menor recurrencia a 2 años?",
                    [
                        "Malla biológica porcina acelular en posición onlay",
                        "Malla microporosa de ePTFE intraperitoneal",
                        "Ninguna malla porque el campo limpio-contaminado prohíbe siempre el polipropileno",
                        "Malla sintética macroporosa monofilamento de polipropileno en plano retromuscular",
                    ],
                    3,
                    "En el ensayo aleatorizado multicéntrico de JAMA Surgery 2022, el polipropileno macroporoso retromuscular obtuvo 5.6 % de recurrencia frente a 20.5 % con malla biológica.",
                ),
                preg(
                    "Una paciente con antecedente de lumbotomía por nefrectomía acude por abombamiento difuso en flanco. La tomografía demuestra musculatura íntegra pero muy adelgazada, sin anillo herniario ni vísceras estranguladas. ¿Cómo orientas su diagnóstico?",
                    [
                        "Pseudohernia por denervación neurogénica; asesorar sobre límites estéticos de la cirugía frente a defectos reales",
                        "Hernia de Grynfeltt estrangulada que exige cirugía de emergencia inmediata",
                        "Hernia incisional EHS tipo M5 suprapúbica",
                        "Fístula retroperitoneal espontánea que requiere colocación urgente de malla biológica",
                    ],
                    0,
                    "La tomografía distingue defectos fasciales reales de pseudohernias por denervación (lesión de nervios subcostal/iliohipogástrico), donde la malla simple no siempre resuelve la asimetría.",
                ),
                preg(
                    "¿Cuál es el límite inferior del triángulo lumbar inferior de Petit?",
                    [
                        "La duodécima costilla",
                        "La cresta iliaca",
                        "El ligamento inguinal",
                        "La línea arqueada de Douglas",
                    ],
                    1,
                    "El triángulo de Petit está limitado abajo por la cresta iliaca, lateralmente por el oblicuo externo y medialmente por el dorsal ancho.",
                ),
                preg(
                    "Durante la reparación abierta de una hernia de flanco L3 con pérdida de fascia pegada al hueso pélvico, ¿qué error técnico predice la recurrencia más temprana?",
                    [
                        "Movilizar el colon medialmente para abrir el espacio preperitoneal hacia el psoas",
                        "Colocar drenajes cerrados de succión al término del cierre",
                        "Fijar la malla exclusivamente a los bordes musculares atróficos sin traslape ni anclaje al periostio iliaco o Cooper",
                        "Usar posicionamiento en decúbito lateral flexionado para ganar exposición",
                    ],
                    2,
                    "Sin fijación firme al periostio/anclajes óseos y amplio traslape preperitoneal, la tracción muscular desprende rápidamente la prótesis en hernias L3–L4.",
                ),
                preg(
                    "Ingresa un paciente inestable con hernia paraestomal estrangulada, perforación colónica y peritonitis fecaloidea difusa (CDC clase IV). ¿Cuál es la prioridad quirúrgica?",
                    [
                        "Colocar de inmediato una malla retromuscular definitiva de polipropileno bilateral",
                        "Intentar técnica sandwich laparoscópica definitiva en el mismo acto",
                        "Fijar una malla microporosa laminada sobre el colon reparado",
                        "Control de daños séptico, lavado, resección/exteriorización y evitar malla sintética permanente en ese tiempo agudo",
                    ],
                    3,
                    "Ante contaminación fecaloidea severa e inestabilidad hemodinámica, la prioridad es salvar la vida y controlar la sepsis difiriendo la reconstrucción protésica definitiva.",
                ),
            ],
            "caso": {
                "titulo": "Hernia paraestomal compleja y decisión protésica en campo limpio-contaminado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 67 años con colostomía terminal permanente desde hace 4 años por cáncer de recto curado. Presenta hernia paraestomal de 6 cm con dificultad diaria para sellar la bolsa y hernia incisional M3 de 7 cm. La tomografía descarta recurrencia oncológica. ¿Cómo clasificas esta hernia según la EHS?",
                        "opciones": [
                            {"t": "EHS tipo IV (defecto paraestomal >5 cm acompañado de hernia incisional concomitante)", "ok": True, "ir": "n2", "fb": "Clasificación exacta: ambos criterios (tamaño >5 cm e incisional asociada) definen un caso tipo IV que amerita reconstrucción integral."},
                            {"t": "EHS tipo I (defecto aislado <=5 cm)", "ok": False, "ir": "n1", "fb": "Incorrecto: el orificio supera los 5 cm y además coexiste una hernia incisional de línea media."},
                            {"t": "Hernia lumbar de Petit izquierda", "ok": False, "ir": "n1", "fb": "No corresponde anatómica ni topográficamente al estoma transrectal."},
                        ],
                    },
                    "n2": {
                        "texto": "Optas por una reconstrucción retromuscular integral con liberación posterior del transverso y lateralización del asa colónica tipo Sugarbaker (técnica de Pauli). Durante el procedimiento existe contaminación limpia-contaminada controlada al manipular y aislar el estoma. ¿Qué prótesis seleccionas según evidencia actual?",
                        "opciones": [
                            {"t": "Ninguna malla, solo cierre con sutura no absorbible por ser un estoma", "ok": False, "ir": "n2", "fb": "La sutura primaria en defectos complejos tipo IV conduce a tasas de recurrencia prohibitivas (>50–70 %)."},
                            {"t": "Malla sintética macroporosa monofilamento de polipropileno en el espacio retromuscular tras aislamiento y lavado estricto", "ok": True, "ir": "n3", "fb": "Respaldado por el ensayo de Rosen (2022) y series de Pauli: ofrece integración robusta y recurrencia dramáticamente menor que la malla biológica."},
                            {"t": "Malla microporosa de ePTFE sin drenajes por miedo a la perforación", "ok": False, "ir": "n2", "fb": "El ePTFE muestra muy mala tolerancia frente a cualquier contaminación bacteriana y retiene biopelícula."},
                        ],
                    },
                    "n3": {
                        "texto": "Al exteriorizar el colon lateralizado por el borde de la malla retromuscular de Sugarbaker, ¿qué verificación final es crucial antes de cerrar la línea alba y la piel?",
                        "opciones": [
                            {"t": "Comprobar que el asa colónica cruce sin tensión, sin estrangulamiento ni acodamiento agudo, y con coloración y perfusión normales", "ok": True, "ir": "fin", "fb": "Excelente: previenes obstrucción intestinal, necrosis del estoma y fístula por decúbito protésico."},
                            {"t": "Estrangular firmemente el asa contra el hueso iliaco para impedir cualquier recidiva", "ok": False, "ir": "n3", "fb": "Provocaría isquemia aguda, necrosis colónica y peritonitis posoperatoria."},
                            {"t": "Cortar un segundo orificio en el centro exacto de la malla para aumentar la holgura", "ok": False, "ir": "n3", "fb": "Destruiría el principio mecánico antifuga de la lateralización de Sugarbaker."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Clasificaste correctamente la hernia EHS tipo IV, seleccionaste malla basada en evidencia y cuidaste la geometría vascular de la técnica de Sugarbaker.",
                    },
                },
            },
            "guias": [
                {"nombre": "EHS — Guidelines on Prevention and Treatment of Parastomal Hernias", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29270830/"},
                {"nombre": "EHS — Classification of Parastomal Hernias (Śmietański et al.)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24081460/"},
                {"nombre": "EHS — Classification of Primary and Incisional Abdominal Wall Hernias (Muysoms et al.)", "anio": 2009, "url": "https://pubmed.ncbi.nlm.nih.gov/19495920/"},
                {"nombre": "Rosen MJ et al. — Biologic vs Synthetic Mesh in Contaminated Ventral Hernias (RCT)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35044431/"},
                {"nombre": "WSES — Guidelines for Emergency Repair of Complicated Abdominal Wall Hernias", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28793853/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b4-fistulas-enterocutaneas-definitivo",
            "numero": 4,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Manejo quirúrgico definitivo de fístulas enterocutáneas y enteroatmosféricas",
            "subtitulo": "Protocolo SOWATS, espera de 6–12 meses y signo del pellizco, mapeo anatómico completo, fistuloclisis, enterólisis segura, anastomosis única y estrategia en fístula enteroatmosférica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estabilización SOWATS, ventana quirúrgica >=6–12 meses, mapeo contrastado integral, fistuloclisis, enterólisis segura con resección en bloque y aislamiento de fístula enteroatmosférica",
            "preguntaInicial": "Un varón de 48 años con abdomen congelado y fístula yeyunal de 900 mL/día lleva apenas 10 semanas desde su última laparotomía y exige que lo operes ya porque está desesperado: ¿por qué operar hoy duplica la mortalidad y cuáles son los seis pilares exactos antes de entrar a una reconstrucción definitiva exitosa?",
            "resumen": {
                "intro": "El manejo quirúrgico definitivo de las fístulas enterocutáneas y enteroatmosféricas exige paciencia estratégica, disciplina metabólica y técnica quirúrgica impecable. La mortalidad histórica de esta patología provenía de la tríada de sepsis, desnutrición y reoperaciones precipitadas en un abdomen hostil. Mediante la transición ordenada desde el protocolo SOWATS hacia la cirugía planeada a los 6 a 12 meses, con mapeo anatómico exhaustivo, enterólisis cuidadosa, resección en bloque y reconstrucción parietal segura, es posible lograr cierre definitivo con éxito elevado.",
                "secciones": [
                    {
                        "titulo": "Transición de la estabilización inicial SOWATS a la fase reconstructiva",
                        "rotulos": [
                            "Los seis pilares SOWATS",
                            "Control séptico y salida",
                            "Protección cutánea y herida",
                            "Cierre espontáneo vs. cirugía",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b4-svg-fistulas-definitivo",
                            "Ruta integral desde la estabilización SOWATS y espera obligada hasta la enterólisis segura, resección en bloque y reconstrucción parietal.",
                        ),
                        "puntos": [
                            "El protocolo SOWATS —descrito en grandes series por Visschers y colaboradores— organiza el tratamiento en seis pasos secuenciales irrenunciables: Sepsis (control infeccioso), Optimización nutricional, cuidado de herida (Wound care), Anatomía (mapeo del trayecto), Tiempo quirúrgico (Timing) y Estrategia quirúrgica definitiva (Surgical strategy).",
                            "El gasto diario clasifica la fístula en bajo (<200 mL/día), moderado (200–500 mL/día) y alto (>500 mL/día); las fístulas de alto gasto exigen reposición estricta hidroelectrolítica y bicarbonato, control de acidez gástrica, antimotilidad seleccionada y drenaje percutáneo inmediato de abscesos residuales, reservando antibióticos exclusivamente para sepsis activa o celulitis.",
                            "La protección de la piel periostomal contra enzimas pancreatobiliares e intestinales requiere participación de clínica de estomas con sistemas colectores a medida, pastas de barrera y dispositivos de presión negativa con aislamiento central del efluente; evitar la autodigestión parietal resulta determinante para que pueda cerrarse piel en la cirugía definitiva. Un control cuidadoso del gasto cuantifica también las pérdidas de sodio, potasio, magnesio y bicarbonato, permitiendo reposición exacta en tiempo real sin provocar sobrecarga hídrica ni edema intestinal.",
                            "Aproximadamente entre el 30 y 50 por ciento de las fístulas enterocutáneas cierran espontáneamente en 4 a 8 semanas cuando no hay sepsis ni factores adversos como cuerpo extraño, radiación, enfermedad inflamatoria activa, epitelización del trayecto, neoplasia, interrupción total de continuidad u obstrucción distal; ante cualquiera de estos factores la cirugía definitiva será necesaria. Los análogos de somatostatina pueden disminuir temporalmente el gasto en casos seleccionados, aunque no sustituyen la nutrición ni aumentan de manera concluyente la tasa final de cierre espontáneo.",
                        ],
                    },
                    {
                        "titulo": "Momento quirúrgico óptimo y el signo del pellizco",
                        "rotulos": [
                            "Ventana segura de 6–12 meses",
                            "Adherencias y abdomen hostil",
                            "Evaluación del signo del pellizco",
                            "Excepciones de cirugía urgente",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Rehabilitación metabólica prolongada, control de balance nitrogenado y vigilancia de oligoelementos durante la espera prequirúrgica.",
                        ),
                        "puntos": [
                            "Salvo emergencia séptica incontrolable, la cirugía reconstructiva definitiva debe diferirse como mínimo 6 meses —y frecuentemente de 9 a 12 meses— desde la última laparotomía o episodio de peritonitis. Entre las semanas 2 y 12 la inflamación peritoneal y la neovascularización vuelven las adherencias pétreas y friables, multiplicando sangrado, enterotomías múltiples y recidivas.",
                            "Durante los meses de espera, la maduración del colágeno y la resolución progresiva de la respuesta inflamatoria transforman el abdomen congelado en planos fibrosos delgados y avasculares que permiten liberar las asas intestinales de manera anatómica con riesgo significativamente menor de lesión transmural.",
                            "El marcador clínico práctico de operabilidad a la exploración física es el 'signo del pellizco' positivo: el cirujano puede levantar suavemente la piel y el tejido celular subcutáneo separándolos con los dedos de las vísceras subyacentes, confirmando que existe un plano móvil y el abdomen se ha suavizado.",
                            "Otros prerrequisitos obligatorios antes de programar quirófano incluyen ausencia total de sepsis o abscesos por semanas, estabilidad electrolítica y renal, desaparición de edema crónico, estado psicoemocional adecuado y adherencia del paciente al plan posoperatorio; solo perforación libre, hemorragia activa o sepsis no drenable justifican reoperar antes de tiempo. También conviene realizar rehabilitación física ambulatoria durante la espera, ya que la sarcopenia severa incrementa las complicaciones pulmonares, el íleo prolongado y la falla anastomótica temprana.",
                        ],
                        "ejercicio": {
                            "pregunta": "A los 3 meses de una laparotomía complicada persiste una fístula ileocutánea de 600 mL/día con piel rígida, adherida y fija a planos profundos. El paciente está afebril y bien drenado. ¿Es buen momento para entrar a resección definitiva?",
                            "respuesta": "No. A las 12 semanas persiste el abdomen hostil con signo del pellizco negativo; operar ahora multiplica enterotomías inadvertidas y recurrencias. Se debe continuar optimización nutricional y cuidado de herida hasta cumplir al menos 6 a 12 meses.",
                        },
                    },
                    {
                        "titulo": "Mapeo anatómico completo y optimización nutricional con fistuloclisis",
                        "rotulos": [
                            "Estudios de imagen combinados",
                            "Preguntas clave del mapeo",
                            "Fistuloclisis y reinfusión de quimo",
                            "Metas nutricionales y oligoelementos",
                        ],
                        "puntos": [
                            "Ningún paciente debe ingresar a cirugía definitiva de fístula sin un mapa anatómico completo del tubo digestivo mediante combinación dirigida de fistulografía hidrosoluble, tomografía enterográfica contrastada, tránsito intestinal superior, enema contrastado y endoscopía alta o baja cuando exista sospecha de enfermedad de Crohn, neoplasia o estenosis.",
                            "El mapeo debe contestar seis preguntas esenciales antes de la incisión: origen exacto del segmento intestinal afectado, longitud de intestino remanente proximal y distal (riesgo de intestino corto), continuidad luminal real, número de trayectos o cavidades intermedias, presencia de obstrucción o estenosis distal y estado del colon para eventual anastomosis.",
                            "Siempre que exista al menos 75 a 100 cm de intestino delgado distal sano y permeable, la fistuloclisis (infusión de fórmulas enterales por sonda en el cabo distal) y la reinfusión de quimo recolectado preservan el trofismo vellositario, reducen la translocación bacteriana, evitan la hepatopatía asociada a nutrición parenteral total prolongada y bajan los costos hospitalarios.",
                            "Cuando la vía enteral o la fistuloclisis no cubren el 100 por ciento del requerimiento, se complementa con nutrición parenteral total hasta alcanzar balance nitrogenado positivo, estabilidad de prealbúmina y albúmina (reflejando menor inflamación sistémica), suplementando activamente zinc, cobre, selenio, magnesio, tiamina y vitaminas liposolubles que se pierden en el efluente. En fístulas yeyunales proximales de alto gasto resulta crucial monitorizar además la depuración renal, la excreción urinaria de sodio y los signos tempranos de síndrome de realimentación al reactivar el soporte calórico.",
                        ],
                    },
                    {
                        "titulo": "Enterólisis segura, resección en bloque y anastomosis única",
                        "rotulos": [
                            "Abordaje fuera de la cicatriz",
                            "Prevención y sutura de enterotomías",
                            "Resección en bloque del trayecto",
                            "Anastomosis única y protección",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Vigilancia y reposición dirigida de sodio, potasio, magnesio, fósforo y bicarbonato ante pérdidas intestinales de alto gasto.",
                        ),
                        "puntos": [
                            "El acceso quirúrgico se inicia preferentemente extendiendo la incisión hacia una zona virgen arriba o abajo de la cicatriz previa para ingresar a la cavidad libre. Se ejecuta enterólisis sistemática y paciente con tijera fría bajo tracción contraria suave desde el ligamento de Treitz hasta la válvula ileocecal para descartar cualquier obstrucción distal oculta. En casos complejos con adherencias firmes al plano visceral, el uso juicioso de infiltración hidrodinámica y la disección progresiva sin electrocauterio térmico cercano a la serosa reducen drásticamente el riesgo de lesiones térmicas tardías.",
                            "Cada desgarro seromuscular (serotomía) o apertura luminal accidental (enterotomía) debe marcarse inmediatamente con una sutura de seda o repararse en el acto en sentido transversal con sutura monofilamento absorbible; dejar dos enterotomías reparadas contiguas aumenta fugas, y omitir un ojal inadvertido provoca peritonitis catastrófica y nueva fístula.",
                            "La regla de oro técnica consiste en resecar en bloque el segmento intestinal portador de la fístula junto con su trayecto y piel enferma, evitando cierres simples tangenciales sobre bordes inflamados o irradiados que recurren hasta en más de la mitad de los pacientes.",
                            "Si varios orificios fistulosos se encuentran próximos dentro de un tramo corto y existe intestino remanente suficiente, se prefiere resecar el conjunto y confeccionar una sola anastomosis amplia latero-lateral o termino-terminal sana y bien perfundida en lugar de múltiples suturas intestinales seriadas; además, suele interponerse epiplón pediculado entre la anastomosis y la pared abdominal. Al concluir, se inspecciona nuevamente todo el intestino delgado y el colon bajo luz directa para descartar enterotomías ocultas antes del cierre.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la liberación intestinal encuentras dos orificios fistulosos separados apenas por 8 cm en el yeyuno medio con 280 cm de intestino sano restante. ¿Cuál es la táctica anastomótica preferida?",
                            "respuesta": "Resecar en bloque el segmento corto que contiene ambos orificios y realizar una sola anastomosis yeyunoyeyunal sana y bien perfundida, evitando múltiples líneas de sutura que aumentan exponencialmente el riesgo de nueva fuga.",
                        },
                    },
                    {
                        "titulo": "Reconstrucción simultánea de la pared abdominal sin malla sintética expuesta",
                        "rotulos": [
                            "Grado de contaminación inevitable",
                            "Cierre autólogo y separación",
                            "Uso de biosintética o biológica",
                            "Riesgo de recurrencia y suturas",
                        ],
                        "puntos": [
                            "La cirugía definitiva de fístula enterocutánea constituye por definición un procedimiento limpio-contaminado o contaminado con riesgo muy elevado de infección de sitio quirúrgico. La prioridad absoluta es lograr cobertura cutánea y fascial bien vascularizada que aísle por completo la nueva anastomosis intestinal del ambiente externo. Cuando existen defectos cutáneos extensos tras resecar el trayecto fistuloso, la colaboración temprana con cirugía plástica para colgajos locales o avances dermograsos resulta decisiva para evitar dehiscencias y nuevas exposiciones intestinales.",
                            "Siempre que el tamaño del defecto lo permita, la estrategia más segura es el cierre autólogo de la línea alba apoyado en separación de componentes (preferentemente preservadora o posterior con cuidado estricto del peritoneo), evitando exponer mallas sintéticas permanentes no recubiertas al contacto directo con asas recién anastomosadas.",
                            "Cuando se requiere refuerzo protésico para no dejar tensión extrema ni abdomen abierto, las opciones incluyen mallas biosintéticas de absorción lenta o mallas biológicas de matriz acelular colocadas en plano retromuscular o underlay con epiplón interpuesto; en centros selectos con piso peritoneal íntegro y contaminación controlada se ha explorado polipropileno macroporoso retromuscular con suma cautela. La decisión final depende de la magnitud de la pérdida parietal, la estabilidad hemodinámica y la ausencia de derrame fecaloideo o absceso activo.",
                            "El uso de drenajes cerrados estratégicos (alejados de la línea anastomótica), cierre escalonado de la herida o terapia de presión negativa incisional sobre piel cerrada reducen significativamente abscesos residuales, seromas y dehiscencia parietal en estos pacientes de altísima complejidad.",
                        ],
                    },
                    {
                        "titulo": "Estrategia particular ante la fístula enteroatmosférica",
                        "rotulos": [
                            "Definición y falta de cierre",
                            "Manejo de fase aguda e isla",
                            "Conversión a estoma controlado",
                            "Injerto de piel y espera",
                        ],
                        "puntos": [
                            "La fístula enteroatmosférica representa la complicación más temida del abdomen abierto: el defecto entérico se abre directamente sobre vísceras granuladas sin trayecto cutáneo ni cobertura fascial, lo que hace virtualmente nulo el cierre espontáneo y provoca sepsis continua, deshidratación masiva e hipercatabolismo severo.",
                            "En fase aguda la meta no es suturar directamente el intestino edematoso —lo cual fracasa casi siempre y agranda el agujero—, sino aislar meticulosamente el orificio fistuloso de la herida granulada usando dispositivos tipo chupón, anillo flotante, condensador de silicona o boquilla central rodeada de espuma de presión negativa ('fístula-VAC'). Esta separación física detiene la contaminación química de los bordes abdominales, facilita la cuantificación exacta del gasto diario y permite que el equipo de enfermería especializada proteja el lecho visceral.",
                            "Una vez que el lecho visceral forma tejido de granulación maduro y firme (frecuentemente a las 4 a 8 semanas), el objetivo práctico consiste en cubrir las asas alrededor con injertos de piel de espesor parcial, convirtiendo la fístula enteroatmosférica en un 'estoma controlado' de fácil recolección con bolsa adhesiva.",
                            "Lograda esa cobertura estable que permite el egreso hospitalario, nutrición oral o domiciliaria y vida funcional, se aguardan igualmente 6 a 12 meses hasta que el injerto cutáneo se vuelva móvil sobre las vísceras (signo del pellizco positivo) para ejecutar entonces la resección en bloque, anastomosis única y reconstrucción abdominal definitiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "A las 5 semanas de abdomen abierto por trauma, un paciente estable presenta una fístula enteroatmosférica de alto gasto sobre un bloque visceral cubierto de granulación firme. ¿Cuál es la secuencia escalonada correcta antes de intentar el cierre definitivo?",
                            "respuesta": "Mantener aislado el efluente, cubrir el bloque granulado alrededor del orificio con injertos de piel de espesor parcial para transformarla en un estoma controlado con bolsa, optimizar nutrición y esperar 6 a 12 meses hasta signo del pellizco positivo antes de resecar en bloque.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Etapas decisivas en el manejo definitivo de fístulas enterocutáneas y enteroatmosféricas",
                    "columnas": ["Fase o concepto", "Criterio o meta operativa", "Acción técnica central", "Error crítico a evitar"],
                    "filas": [
                        ["Estabilización SOWATS", "Sepsis cero, balance electrolítico, piel sana", "Drenaje percutáneo + colectores + nutrición", "Antibióticos crónicos sin sepsis ni drenaje"],
                        ["Ventana de espera", ">=6–12 meses + signo del pellizco (+)", "Diferir hasta ablandar adherencias", "Reoperar en abdomen congelado (sem. 2–12)"],
                        ["Mapeo y fistuloclisis", "Continuidad, longitud, estenosis distal", "TC enterografía + fistulografía + quimo distal", "Entrar sin conocer longitud ni obstrucción distal"],
                        ["Táctica visceral", "Resección en bloque + 1 anastomosis", "Enterólisis completa + reparar toda serotomía", "Cierre simple tangencial o múltiples anastomosis"],
                        ["Fístula enteroatmosférica", "Cierre espontáneo prácticamente nulo", "Aislar efluente -> injerto cutáneo -> esperar", "Sutura directa sobre asa edematosa granulada"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar la resección definitiva antes de 6 meses en un abdomen congelado con signo del pellizco negativo sin urgencia séptica.",
                    "Entrar a quirófano sin mapeo completo que descarte obstrucción distal, múltiples trayectos o síndrome de intestino corto potencial.",
                    "Dejar sin reparar de inmediato una serotomía o enterotomía accidental producida durante la enterólisis.",
                    "Realizar múltiples suturas tangenciales o varias anastomosis seguidas en vez de una resección en bloque con anastomosis única.",
                    "Dejar una malla sintética permanente expuesta en contacto directo con la nueva anastomosis o sobre una fístula enteroatmosférica aguda.",
                ],
                "perlas": [
                    "El protocolo SOWATS resume la disciplina moderna: Sepsis, Optimización nutricional, cuidado de herida, Anatomía, Tiempo y Estrategia quirúrgica.",
                    "El signo del pellizco positivo confirma clínicamente que las adherencias se han ablandado y el tejido subcutáneo se despega de las vísceras.",
                    "La fistuloclisis con reinfusión de quimo preserva la mucosa intestinal y reduce la dependencia y hepatotoxicidad de la nutrición parenteral total.",
                    "La causa principal de fracaso de cierre espontáneo es distal o estructural: recuerda las obstrucciones, cuerpos extraños, radiación, neoplasia y epitelización.",
                    "Ante varios orificios cercanos con longitud intestinal segura, una sola resección en bloque con anastomosis única supera siempre a múltiples suturas.",
                    "En la fístula enteroatmosférica la victoria intermedia consiste en injertar la herida para volverla un estoma controlado y esperar pacientemente 6–12 meses.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al cuarto tema de Cirugía General R3, quizá el escenario que exige mayor paciencia y juicio quirúrgico en pared abdominal: la transición desde la estabilización inicial hasta la cirugía definitiva en fístulas enterocutáneas y enteroatmosféricas.",
                "puentes": [
                    "Primero repasaremos los seis pilares del protocolo SOWATS, la clasificación por gasto y por qué no todas las fístulas cierran solas.",
                    "En segundo lugar explicaremos por qué debemos aguardar de seis a doce meses y cómo el signo del pellizco nos indica que el abdomen está listo.",
                    "Después detallaremos el mapeo anatómico contrastado completo y el enorme beneficio fisiológico de la fistuloclisis con reinfusión de quimo.",
                    "A continuación entraremos a quirófano: enterólisis paciente, reparación inmediata de serotomías, resección en bloque y anastomosis única.",
                    "Luego definiremos cómo reconstruir simultáneamente la pared abdominal sin exponer mallas sintéticas permanentes a la anastomosis.",
                    "Finalizaremos con la estrategia escalonada específica para la fístula enteroatmosférica, desde el aislamiento del efluente hasta el injerto cutáneo puente.",
                ],
                "cierre": "En fístulas digestivas la prisa mata: controla la sepsis, protege la piel, nutre al paciente por su propio intestino distal siempre que puedas, espera a que el abdomen se suavice y opera una sola vez con técnica impecable.",
            },
            "tarjetas": [
                card("¿Qué significan las seis siglas del protocolo multidisciplinario SOWATS en fístulas enterocutáneas?", "Sepsis (control infeccioso), Optimización nutricional, cuidado de la herida (Wound care), Anatomía (mapeo), Tiempo quirúrgico (Timing) y Estrategia quirúrgica (Surgical strategy)."),
                card("¿Cómo se clasifican las fístulas enterocutáneas según su gasto diario de efluente?", "Bajo gasto: <200 mL/día; gasto moderado: 200–500 mL/día; alto gasto: >500 mL/día (mayor depleción electrolítica y menor cierre espontáneo)."),
                card("¿Cuál es la ventana temporal óptima de espera antes de una cirugía definitiva electiva de fístula enterocutánea?", "Como mínimo 6 meses y habitualmente 9 a 12 meses desde la última laparotomía o episodio de peritonitis, para permitir la maduración de adherencias."),
                card("¿En qué consiste el 'signo del pellizco' positivo y qué traduce quirúrgicamente?", "Poder levantar suavemente la piel y el tejido subcutáneo separándolos de las asas subyacentes; indica resolución inflamatoria y plano de disección más seguro."),
                card("¿Qué cinco estudios o modalidades se combinan para el mapeo anatómico completo previo a cirugía definitiva?", "Fistulografía hidrosoluble, tomografía enterográfica contrastada, tránsito intestinal superior, enema contrastado y endoscopía alta o colonoscopía según sospecha."),
                card("¿Qué condiciones anatómicas mínimas requiere la fistuloclisis y cuáles son sus ventajas frente a la nutrición parenteral total?", "Requiere >=75–100 cm de intestino delgado distal sano y permeable; mantiene trofismo mucoso, reduce translocación bacteriana y evita hepatopatía y sepsis por catéter."),
                card("¿Qué oligoelementos deben reponerse activamente en fístulas de alto gasto durante la optimización nutricional?", "Principalmente zinc, cobre, selenio, magnesio, tiamina y vitaminas liposolubles, además de electrolitos y bicarbonato según pérdidas."),
                card("¿Por qué está proscrito realizar un cierre tangencial simple sobre una fístula enterocutánea establecida?", "Porque los bordes están inflamados, fibrosos o enfermos, lo que dispara tasas de dehiscencia y recurrencia fistulosa superiores al 50 %."),
                card("¿Cuál es la ventaja de resecar en bloque varios orificios cercanos y hacer una sola anastomosis?", "Con intestino remanente suficiente, confeccionar una única anastomosis sana y perfundida reduce drásticamente el riesgo acumulado de fuga y nueva fístula."),
                card("¿Por qué la fístula enteroatmosférica casi nunca cierra de manera espontánea?", "Porque el orificio intestinal se abre directamente sobre vísceras expuestas en un abdomen abierto sin trayecto ni cobertura de tejido blando o piel."),
                card("¿Cuál es el objetivo intermedio con injertos cutáneos en una fístula enteroatmosférica granulada?", "Cubrir el bloque visceral expuesto para convertir la fístula en un 'estoma controlado' apto para recolección con bolsa, alta hospitalaria y espera de 6–12 meses."),
                card("¿Qué estrategia de cierre parietal se evita de forma estricta al término de una resección definitiva de fístula?", "Exponer malla sintética permanente no recubierta al contacto directo con la nueva anastomosis intestinal o con campos francamente sucios."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 50 años con fístula yeyunocutánea de 750 mL/día lleva 9 semanas desde su última cirugía abdominal. Está afebril, sin abscesos y con nutrición estable, pero el abdomen se palpa rígido y la piel no se despega de las asas. ¿Cuál es la conducta correcta?",
                    [
                        "Continuar optimización, cuidado de piel, reposición y esperar al menos 6–12 meses hasta signo del pellizco positivo antes de operar",
                        "Programar resección definitiva la próxima semana para aprovechar que está afebril",
                        "Realizar sutura tangencial directa del orificio en cama de hospitalización",
                        "Administrar antibióticos IV de amplio espectro hasta que cierre espontáneamente",
                    ],
                    0,
                    "A las 9 semanas el abdomen permanece congelado y friable; operar prematuramente eleva exponencialmente enterotomías inadvertidas y mortalidad.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en el mapeo anatómico impide prácticamente el cierre espontáneo de una fístula enterocutánea e indica necesidad de cirugía definitiva diferida?",
                    [
                        "Fístula de bajo gasto (<150 mL/día) con trayecto largo y sin infección",
                        "Obstrucción intestinal distal al orificio fistuloso y epitelización completa del trayecto",
                        "Presencia de nutrición parenteral total bien tolerada",
                        "Colocación de dispositivo colector a medida por clínica de estomas",
                    ],
                    1,
                    "La obstrucción distal, epitelización del trayecto, cuerpo extraño, radiación, neoplasia o discontinuidad total impiden el cierre espontáneo.",
                ),
                preg(
                    "Una paciente presenta fístula yeyunal proximal con 140 cm de intestino delgado distal permeable y sano sin estenosis. ¿Qué estrategia nutricional resulta más fisiológica para reducir dependencia de nutrición parenteral total?",
                    [
                        "Mantener ayuno estricto por 8 meses con solo dextrosa al 5 % intravenosa",
                        "Retirar todo apoyo calórico para reducir el gasto de la fístula",
                        "Instaurar fistuloclisis y/o reinfusión de quimo a través del cabo distal",
                        "Administrar dieta sólida fibrosa por boca independientemente de pérdidas",
                    ],
                    2,
                    "Con longitud distal suficiente (>=75–100 cm) y permeabilidad confirmada, la fistuloclisis preserva la mucosa intestinal y abate complicaciones hepáticas y sépticas del catéter.",
                ),
                preg(
                    "Durante la enterólisis laboriosa en una cirugía definitiva de fístula se producen tres serotomías pequeñas y una enterotomía de 1 cm. ¿Cuál es la regla técnica obligatoria?",
                    [
                        "Anotarlas en la nota posoperatoria para vigilar si causan fiebre",
                        "Dejar drenaje de Penrose junto a ellas sin colocar puntos",
                        "Resecar todo el intestino delgado restante para evitar fugas",
                        "Marcarlas y repararlas meticulosamente en el acto en sentido transversal con sutura monofilamento absorbible antes de continuar",
                    ],
                    3,
                    "Cada lesión seromuscular o transmural debe identificarse y repararse de inmediato; dejar una enterotomía inadvertida conduce a peritonitis y recidiva catastrófica.",
                ),
                preg(
                    "Al completar la enterólisis de Treitz a válvula ileocecal encuentras dos fístulas separadas por 10 cm en íleon medio con 260 cm de intestino sano restante. ¿Cuál es la estrategia quirúrgica ideal?",
                    [
                        "Resección en bloque del segmento afectado y confección de una sola anastomosis amplia y perfundida",
                        "Dos suturas primarias tangenciales sobre los bordes fistulosos",
                        "Tres anastomosis termino-terminales seriadas en ese tramo corto",
                        "Dejar ambas fístulas abiertas y colocar malla de polipropileno encima",
                    ],
                    0,
                    "Con longitud intestinal segura, resecar en bloque ambos defectos cercanos y realizar una anastomosis única reduce significativamente el riesgo de fuga.",
                ),
                preg(
                    "Un paciente en manejo de abdomen abierto desarrolla una fístula enteroatmosférica de alto gasto sobre asas granuladas. ¿Cuál es la conducta correcta en fase aguda?",
                    [
                        "Cerrar las asas con sutura continua de polipropileno directamente sobre el lecho inflamado",
                        "Aislar el efluente con dispositivo especial/boquilla y presión negativa perimetral protegiendo la granulación para luego injertar piel",
                        "Implantar malla sintética permanente sobre la fístula aguda",
                        "Reexplorar de inmediato cada 48 horas hasta conseguir anastomosis primaria",
                    ],
                    1,
                    "En fase aguda la sutura directa sobre asas edematosas casi siempre fracasa; aislar el efluente e injertar la granulación convierte la lesión en estoma controlado.",
                ),
                preg(
                    "¿Cuál es la conducta más segura para el cierre de la pared abdominal al término de una resección definitiva de fístula enterocutánea con defecto de 10 cm?",
                    [
                        "Dejar malla sintética macroporosa no recubierta tocando directamente la nueva anastomosis",
                        "Utilizar exclusivamente ePTFE fijado con tachuelas metálicas",
                        "Cierre autólogo apoyado en separación de componentes o refuerzo biosintético/biológico bien aislado, interponiendo epiplón sobre la anastomosis",
                        "Dejar la anastomosis descubierta bajo gasas húmedas esperando cierre por segunda intención",
                    ],
                    2,
                    "En un campo contaminado tras enterólisis y anastomosis, el cierre autólogo o con soporte reabsorbible/biológico bien cubierto por piel y epiplón protege la sutura.",
                ),
                preg(
                    "¿En qué orden lógico se ejecutan los pasos iniciales del protocolo SOWATS al recibir una fístula enterocutánea reciente?",
                    [
                        "Cirugía inmediata, nutrición oral, alta y luego tomografía",
                        "Fistulografía forzada a alta presión, cierre cutáneo primario y después antibióticos",
                        "Solo vitaminas orales esperando cierre por un año sin drenar abscesos",
                        "Control de sepsis y drenajes, reposición/nutrición y protección cutánea antes de mapear anatomía y planear el momento quirúrgico",
                    ],
                    3,
                    "Estabilizar sepsis, líquidos, nutrición y piel es obligatorio antes de completar anatomía y decidir el momento quirúrgico definitivo.",
                ),
            ],
            "caso": {
                "titulo": "De la fístula enteroatmosférica al cierre definitivo en un año",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 42 años con abdomen abierto por trauma y sepsis que desarrolla una fístula enteroatmosférica en el centro del bloque visceral granulado con gasto de 800 mL/día. Está estable pero hipercatabólico. ¿Cuál es tu prioridad en esta fase aguda?",
                        "opciones": [
                            {"t": "Aplicar protocolo SOWATS: drenar focos sépticos, aislar el efluente con sistema fístula-VAC/anillo colector, proteger granulación e iniciar soporte nutricional", "ok": True, "ir": "n2", "fb": "Exacto: controlas sepsis, evitas autodigestión del bloque visceral y preparas el lecho para convertirlo en estoma controlado."},
                            {"t": "Suturar directamente el orificio intestinal con seda gruesa en quirófano", "ok": False, "ir": "n1", "fb": "Error clásico: suturar un asa edematosa e inflamada desgarra el tejido y convierte una fístula única en múltiples orificios."},
                            {"t": "Cubrir toda la fístula con una malla de polipropileno sobre el intestino expuesto", "ok": False, "ir": "n1", "fb": "Aumenta la erosión visceral, perpetúa la sepsis y hace imposible el control del efluente."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 6 semanas el bloque intestinal está firmemente granulado; cubres el entorno con injertos de piel de espesor parcial dejando la fístula como un estoma manejable con bolsa. Confirman 150 cm de intestino distal sano. ¿Cómo optimizas la nutrición durante los meses de espera?",
                        "opciones": [
                            {"t": "Reoperar en el mes 2 sin importar el estado del injerto", "ok": False, "ir": "n2", "fb": "Muy prematuro: el injerto permanece adherido a las asas y el abdomen sigue siendo hostil."},
                            {"t": "Instaurar fistuloclisis/reinfusión de quimo distal complementada según meta con oligoelementos y esperar 6–12 meses hasta signo del pellizco positivo", "ok": True, "ir": "n3", "fb": "Manejo de excelencia: reduces daño hepático y sepsis por catéter mientras el abdomen madura y se ablanda."},
                            {"t": "Mantener ayuno total durante 10 meses con solución salina únicamente", "ok": False, "ir": "n2", "fb": "Llevaría a desnutrición grave, pérdida muscular e imposibilidad de cicatrización anastomótica."},
                        ],
                    },
                    "n3": {
                        "texto": "Al mes 10 el injerto cutáneo se pellizca con facilidad sobre las asas, la prealbúmina es normal y el mapeo contrastado confirma ausencia de estenosis distal. Entras a cirugía definitiva, realizas enterólisis completa y reparas dos serotomías pequeñas. ¿Cuál es la táctica visceral y parietal final?",
                        "opciones": [
                            {"t": "Resección en bloque con anastomosis única sana, interposición de epiplón y reconstrucción parietal autóloga con separación de componentes (sin malla sintética expuesta)", "ok": True, "ir": "fin", "fb": "Culminación impecable: aplicaste cada principio moderno de reconstrucción gastrointestinal y de pared abdominal."},
                            {"t": "Dejar una malla sintética macroporosa no recubierta tocando directamente la anastomosis", "ok": False, "ir": "n3", "fb": "Alto riesgo de fístula enteroprotésica recurrente en un campo contaminado."},
                            {"t": "Realizar cierre tangencial simple de la boca fistulosa sin resecar el segmento", "ok": False, "ir": "n3", "fb": "Condena al paciente a una alta tasa de recurrencia temprana."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Condujiste la fístula enteroatmosférica desde el aislamiento agudo e injerto puente hasta la resección definitiva con anastomosis única y pared protegida.",
                    },
                },
            },
            "guias": [
                {"nombre": "Visschers RGJ et al. — Treatment Strategies in 135 Patients with Enterocutaneous Fistulas (SOWATS)", "anio": 2008, "url": "https://pubmed.ncbi.nlm.nih.gov/18175171/"},
                {"nombre": "WSES — Guidelines: The Open Abdomen in Trauma and Non-Trauma Patients", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29391055/"},
                {"nombre": "Rosen MJ et al. — Biologic vs Synthetic Mesh in Contaminated Ventral Hernias (RCT)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35044431/"},
                {"nombre": "Fistuloclysis and Chyme Reinfusion in Enteroatmospheric Fistulas — Review", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34669893/"},
                {"nombre": "Comprehensive Review on Enterocutaneous Fistula Management", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35199684/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b4-infeccion-malla-inguinodinia",
            "numero": 5,
            "anio": "R3",
            "bloque": 4,
            "titulo": "Infección de malla protésica y dolor crónico posoperatorio",
            "subtitulo": "Salvamento frente a explantación según tipo de malla y biopelícula, reconstrucción tras retiro e inguinodinia crónica neuropática, nociceptiva o visceral con mapeo sensorial y triple neurectomía",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Propiedades protésicas ante infección, algoritmo de salvamento con presión negativa frente a explantación, anatomía inguinal triple y manejo escalonado de la inguinodinia crónica",
            "preguntaInicial": "Un paciente desarrolla fístula cutánea crónica purulenta sobre una malla ventral previa de ePTFE, y en el consultorio contiguo un joven de 32 años refiere dolor urente hacia el escroto seis meses después de una hernioplastía de Lichtenstein: ¿qué mallas pueden salvarse con presión negativa, cuándo exige retiro completo la biopelícula y cómo confirmas el origen exacto de la inguinodinia antes de reoperar?",
            "resumen": {
                "intro": "Las dos complicaciones tardías más temidas y discapacitantes en cirugía de pared abdominal son la infección de la malla protésica y el dolor inguinal crónico posoperatorio. Un cirujano R3 debe distinguir qué prótesis admiten salvamento conservador mediante terapia de presión negativa frente a cuáles obligan a explantación radical por biopelícula o fístula enteroprotésica, además de ejecutar un diagnóstico neuroanatómico preciso de la inguinodinia antes de indicar bloqueos guiados o triple neurectomía selectiva.",
                "secciones": [
                    {
                        "titulo": "Infección de malla protésica: factores de riesgo y arquitectura del biomaterial",
                        "rotulos": [
                            "Incidencia y factores predisponentes",
                            "Macroporoso monofilamento",
                            "Microporoso, ePTFE y multifilamento",
                            "Diagnóstico clínico y tomografía",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b4-svg-malla-inguinodinia",
                            "Algoritmo comparativo de salvamento frente a explantación en infección protésica y diagnóstico escalonado de inguinodinia crónica.",
                        ),
                        "puntos": [
                            "La infección de malla oscila entre menos del 1 por ciento en plastías inguinales limpias y hasta 8 a 12 por ciento en reconstrucciones ventrales complejas. Los factores de riesgo mayores son tabaquismo activo, obesidad, diabetes mal controlada, contaminación intraoperatoria, tiempo quirúrgico prolongado, necrosis de colgajos cutáneos y colonización por Staphylococcus aureus o bacilos gramnegativos. La prevención preoperatoria incluye optimización glucémica estricta, baño antiséptico con clorhexidina, profilaxis antibiótica oportuna en los sesenta minutos previos y cambio de guantes antes de implantar el biomaterial.",
                            "La arquitectura de la prótesis define el pronóstico infeccioso. Las mallas de polipropileno macroporoso monofilamento (poro mayor de 75 micrómetros, idealmente >1 mm) permiten el paso libre de macrófagos, fibroblastos y vasos capilares, favoreciendo integración tisular rápida y penetración antibiótica efectiva que hace posible el salvamento.",
                            "Por el contrario, las mallas microporosas, laminares de politetrafluoroetileno expandido (ePTFE) o multifilamento trenzado (como poliéster no recubierto) crean nichos microscópicos menores de 10 micrómetros donde penetran bacterias de 1 micrómetro pero no los neutrófilos ni macrófagos, facilitando la formación de una biopelícula adherente e impenetrable por antibióticos.",
                            "El cuadro puede manifestarse de forma aguda (eritema, fiebre, colección periprotésica) o tardía meses o años después (seno de drenaje crónico sobre la cicatriz o absceso recurrente). La tomografía contrastada identifica colecciones líquidas, gas atrapado, engrosamiento mesentérico o fístula enteroprotésica y resulta obligatoria antes de decidir reintervención. En infecciones crónicas indolentes debe descartarse también una colonización por micobacterias no tuberculosas u hongos cuando los cultivos bacterianos habituales resultan repetidamente negativos pese a pus evidente.",
                        ],
                    },
                    {
                        "titulo": "Algoritmo de salvamento conservador con terapia de presión negativa",
                        "rotulos": [
                            "Criterios estrictos de salvamento",
                            "Antibioticoterapia y drenaje",
                            "Desbridamiento y presión negativa",
                            "Tasas reales de éxito",
                        ],
                        "figura": fig_png(
                            "infec-nb3-fascitis",
                            "Desbridamiento quirúrgico meticuloso de tejido desvitalizado, diferenciación entre infección localizada de malla y fascitis necrosante extensa.",
                        ),
                        "puntos": [
                            "El salvamento protésico solo debe intentarse en pacientes hemodinámicamente estables, sin sepsis sistémica refractaria ni fístula intestinal, cuya malla sea macroporosa monofilamento (generalmente polipropileno en posición retromuscular u onlay) y se encuentre macroscópicamente bien integrada al tejido circundante sin colecciones retroprotésicas masivas no drenadas.",
                            "El protocolo inicia con cultivo profundo guiado o intraoperatorio (evitando simples hisopos superficiales), antibioticoterapia dirigida inicialmente contra S. aureus resistente y flora polimicrobiana según contexto, y drenaje percutáneo o quirúrgico de todas las colecciones periprotésicas manteniendo una vigilancia clínica y de reactantes inflamatorios estrecha. Los esquemas antimicrobianos se ajustan pronto con los antibiogramas y suelen mantenerse entre 2 y 4 semanas cuando existe infección periprotésica profunda, vigilando función renal y posibles efectos secundarios.",
                            "El pilar mecánico del salvamento consiste en abrir la herida sobre la zona expuesta, desbridar todo el tejido necrótico, fibrina y suturas infectadas sueltas, e instalar terapia de presión negativa (con o sin instilación antiséptica suave) directamente sobre la malla integrada hasta conseguir granulación uniforme que cubra cada filamento y permita cierre diferido o injerto.",
                            "Revisiones sistemáticas recientes reportan tasas globales de salvamento cercanas al 70 a 76 por ciento con terapia de presión negativa en mallas macroporosas monofilamento bien seleccionadas, frente a tasas de éxito inferiores al 10 a 20 por ciento en mallas de ePTFE o multifilamento, donde insistir en terapia conservadora solo prolonga hospitalización y sepsis. Cuando se observa falta de avance en la granulación, fiebre persistente o leucocitosis progresiva después de dos semanas de presión negativa, debe abandonarse el intento conservador y programar explantación sin demora.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón estable presenta infección localizada y exposición de 5 cm de una malla retromuscular de polipropileno macroporoso colocada hace 3 semanas, sin fístula ni sepsis. ¿Qué estrategia intentas primero?",
                            "respuesta": "Protocolo de salvamento protésico: cultivo profundo, antibióticos dirigidos, drenaje completo de colecciones, desbridamiento de tejido desvitalizado y terapia de presión negativa hasta cubrir la malla con tejido de granulación.",
                        },
                    },
                    {
                        "titulo": "Explantación parcial o completa y reconstrucción posterior",
                        "rotulos": [
                            "Indicaciones absolutas de retiro",
                            "Explantación parcial vs. completa",
                            "Riesgos en retiro profundo",
                            "Opciones tras la explantación",
                        ],
                        "puntos": [
                            "La explantación quirúrgica se indica sin demora ante sepsis sistémica persistente pese a drenaje, falta de respuesta tras 2 a 4 semanas de presión negativa, malla no integrada flotando en pus, infección de biomaterial de ePTFE o multifilamento con biopelícula crónica y presencia confirmada de fístula enteroprotésica.",
                            "La explantación parcial (retirando únicamente el fragmento expuesto o suelto junto con sus fijaciones infectadas) es aceptable solo cuando el resto de la malla es polipropileno macroporoso perfectamente incorporado y sano; por el contrario, el ePTFE y el poliéster multifilamento exigen casi siempre explantación completa junto con cada sutura trenzada y tachuela para erradicar el seno crónico.",
                            "Durante el retiro de mallas intraperitoneales o retromusculares profundas se requiere disección paciente y preparación intestinal selectiva ante el riesgo de sangrado de vasos epigástricos o iliacos y enterotomía inadvertida por fibrosis íntima con las asas; siempre se extirpa todo el trayecto fistuloso cutáneo asociado.",
                            "Tras la explantación no debe colocarse una nueva malla sintética permanente en un lecho purulento activo. Según el tamaño del defecto se opta por cierre fascial autólogo con sutura absorbible lenta, reparación en puente temporal absorbible o malla biológica en pacientes de alto riesgo, planeando una eventual reconstrucción definitiva una vez erradicada la infección tras varios meses. Esta conducta escalonada evita perpetuar el ciclo de biopelícula, fístula recurrente y múltiples reoperaciones cada vez más complejas.",
                        ],
                    },
                    {
                        "titulo": "Inguinodinia crónica posoperatoria: definición y tres fenotipos clínicos",
                        "rotulos": [
                            "Definición temporal y prevalencia",
                            "Dolor neuropático e inervación",
                            "Dolor nociceptivo y meshoma",
                            "Dolor visceral y testicular",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Criterios de control de foco infeccioso, diferenciación clínica de complicaciones locales y terapia antimicrobiana dirigida en infecciones protésicas.",
                        ),
                        "puntos": [
                            "Las guías internacionales HerniaSurge definen la inguinodinia crónica posoperatoria como un dolor inguinal moderado o severo que persiste más allá de 3 a 6 meses tras una hernioplastía e interfiere significativamente con las actividades laborales o cotidianas. Su incidencia clínicamente relevante oscila entre el 5 y 12 por ciento, siendo menor con abordajes laparoendoscópicos.",
                            "El dolor neuropático —más frecuente— se percibe como quemadura, descarga eléctrica, punzada o alodinia irradiada hacia escroto, labio mayor, pubis o cara anteromedial del muslo por atrapamiento, neuroma o fibrosis sobre los tres nervios inguinales clásicos: ilioinguinal, iliohipogástrico y rama genital del genitofemoral (y ocasionalmente femorocutáneo lateral o femoral en abordaje posterior). Identificar la distribución exacta ayuda a distinguir entre lesión anterior del canal inguinal y atrapamiento retroperitoneal producido por tachuelas colocadas debajo del tracto iliopúbico.",
                            "El dolor nociceptivo es sordo, continuo y agravado con la flexión, tos o esfuerzo, ocasionado por tensión tisular excesiva, fijación perióstica rígida en el tubérculo púbico (osteítis púbica) o formación de un 'meshoma', esto es, un plegamiento o enrollamiento fibroso rígido de la malla por fijación inadecuada o contracción protésica severa.",
                            "El dolor visceral o sexual (por ejemplo diseyaculación) se desencadena con la eyaculación, defecación o plenitud vesical, generalmente debido a compresión fibrosa del conducto deferente o vasos espermáticos por el anillo de la malla. Diferenciar estos tres fenotipos junto con descartar recurrencia herniaria oculta resulta esencial antes de ofrecer cirugía. La prevención primaria sigue siendo la mejor estrategia: identificación cuidadosa de los tres nervios, evitar fijaciones traumáticas mediales al pubis y preferir abordajes laparoendoscópicos en centros con experiencia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 36 años refiere dolor punzante e hipersensibilidad al tacto 5 meses después de una hernioplastía abierta, irradiado al escroto y cara medial del muslo superior, desencadenado al rozar la ropa. ¿Qué fenotipo y nervios son los sospechosos principales?",
                            "respuesta": "Dolor crónico neuropático compatible con neuropatía o atrapamiento del nervio ilioinguinal y/o rama genital del genitofemoral; se requiere mapeo sensorial dermatómico y bloqueo diagnóstico ecoguiado.",
                        },
                    },
                    {
                        "titulo": "Evaluación diagnóstica con mapeo sensorial y bloqueo guiado",
                        "rotulos": [
                            "Mapeo dermatómico estructurado",
                            "Imagen para descartar recurrencia",
                            "Bloqueo nervioso diagnóstico",
                            "Manejo médico inicial",
                        ],
                        "puntos": [
                            "Toda valoración de inguinodinia crónica comienza con un mapeo sensorial comparativo frente al lado sano mediante monofilamento, alfiler suave y frío, dibujando en la piel las zonas de hipoestesia, hiperalgesia o alodinia e identificando puntos gatillo (por ejemplo sobre el tubérculo púbico en periostitis o masa firme en caso de meshoma).",
                            "El ultrasonido inguinal dinámico o la tomografía y resonancia magnética pélvica son indispensables para descartar hernia recurrente inadvertida, hidrocele, varicocele, patología de cadera o columna lumbar y confirmar la presencia de un meshoma o tachuelas penetrando estructuras vecinas.",
                            "Si predomina el patrón neuropático se indica un bloqueo nervioso diagnóstico y terapéutico selectivo guiado por ultrasonido utilizando anestésico local de acción corta (con o sin corticoide) sobre el nervio sospechoso o el plano transverso abdominal/ilioinguinal. Un alivio transitorio superior al 50 por ciento confirma el origen periférico y predice buena respuesta a la cirugía.",
                            "El manejo conservador inicial durante al menos 3 a 6 meses incluye analgésicos multimodales no opioides, neuromoduladores (gabapentina, pregabalina o duloxetina), parches tópicos de lidocaína o capsaicina, terapia física y bloqueos secuenciales o radiofrecuencia pulsada en clínica del dolor antes de escalar al quirófano. Asimismo resulta clave atender ansiedad, depresión e insomnio asociados al dolor crónico, pues la sensibilización central prolongada reduce la eficacia de cualquier intervención anatómica aislada.",
                        ],
                    },
                    {
                        "titulo": "Manejo quirúrgico definitivo: triple neurectomía selectiva y retiro de meshoma",
                        "rotulos": [
                            "Indicación tras falla escalonada",
                            "Triple neurectomía abierta vs. retroperitoneal",
                            "Explantación selectiva de malla",
                            "Consentimiento sobre secuelas",
                        ],
                        "puntos": [
                            "Cuando el dolor severo incapacitante persiste tras 6 meses de tratamiento conservador e intervencionista adecuado y existe confirmación por mapeo y bloqueo diagnóstico (idealmente en centros especializados en dolor inguinal), se plantea exploración quirúrgica por un cirujano con experiencia específica.",
                            "En neuropatía refractaria tras plastía abierta anterior, la triple neurectomía selectiva identifica y reseca proximalmente los nervios ilioinguinal, iliohipogástrico y la rama genital del genitofemoral (sección desde tejido sano fuera del campo cicatricial, ligadura o cauterización e implantación del muñón proximal en el músculo oblicuo interno para evitar neuromas de amputación).",
                            "Si el dolor se originó en un abordaje laparoendoscópico posterior o falló la neurectomía anterior, el abordaje retroperitoneal endoscópico permite una triple neurectomía proximal de las raíces antes de su ingreso al canal inguinal. Cuando se identifica un meshoma o fijación rígida nociceptiva, debe añadirse la explantación parcial o completa de la malla preservando los vasos testiculares. Un seguimiento estrecho con rehabilitación del piso pélvico y clínica del dolor optimiza la reintegración laboral y funcional del paciente.",
                            "El consentimiento informado preoperatorio debe advertir claramente sobre el entumecimiento cutáneo permanente esperado, la pérdida del reflejo cremastérico, la posibilidad de mejoría parcial (tasas de éxito de 70 a 85 por ciento en casos bien seleccionados) y el riesgo menor pero real de recurrencia herniaria o atrofia testicular tras reexploración.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón con inguinodinia crónica incapacitante de 8 meses tras plastía de Lichtenstein muestra alivio del 80 % con bloqueo diagnóstico ecoguiado, sin recurrencia ni meshoma en imagen, y fracasa a neuromoduladores y bloqueos seriados. ¿Qué cirugía se indica y qué detalle previene un neuroma recurrente?",
                            "respuesta": "Se indica triple neurectomía selectiva anterior (ilioinguinal, iliohipogástrico y rama genital del genitofemoral) realizada por un cirujano con experiencia, seccionando proximalmente en tejido sano fuera de la cicatriz y enterrando los muñones nerviosos en el músculo oblicuo interno tras obtener consentimiento sobre entumecimiento permanente.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía comparativa: infección protésica e inguinodinia crónica posoperatoria",
                    "columnas": ["Escenario", "Criterio o hallazgo clave", "Conducta inicial / diagnóstica", "Resolución definitiva recomendada"],
                    "filas": [
                        ["Malla polipropileno macroporoso", "Integrada, estable, sin fístula ni sepsis", "Cultivo profundo, antibiótico, drenaje + presión negativa", "Salvamento exitoso en ~70–76 %"],
                        ["Malla ePTFE o multifilamento", "Microporos, biopelícula, seno crónico", "TC contrastada y control séptico inicial", "Explantación completa + retiro de suturas"],
                        ["Inguinodinia neuropática", "Urente/eléctrica, alodinia (3 nervios)", "Mapeo dermatómico + bloqueo ecoguiado", "Neuromoduladores; triple neurectomía si refractaria"],
                        ["Inguinodinia nociceptiva", "Dolor sordo con esfuerzo / masa firme", "US dinámico o RM para buscar meshoma/osteítis", "Retiro de tachuela/meshoma o malla"],
                        ["Inguinodinia visceral", "Diseyaculación o dolor visceral pélvico", "Descartar atrapamiento deferencial o recidiva", "Exploración cuidadosa y liberación deferencial"],
                    ],
                },
                "banderas_rojas": [
                    "Insistir en salvar con antibióticos y presión negativa una malla de ePTFE infectada con biopelícula o fístula enteroprotésica.",
                    "Colocar una nueva malla sintética permanente dentro del mismo lecho purulento inmediatamente después de una explantación por sepsis.",
                    "Reexplorar de urgencia una inguinodinia crónica sin descartar primero hernia recurrente ni confirmar origen mediante bloqueo diagnóstico.",
                    "Seccionar nervios dentro del campo cicatricial sin enterrar el muñón proximal sano, favoreciendo un neuroma doloroso de amputación.",
                    "Omitir en el consentimiento de triple neurectomía el entumecimiento permanente esperado y el riesgo de atrofia testicular o recidiva.",
                ],
                "perlas": [
                    "El tamaño de poro dicta la batalla infecciosa: los macrófagos requieren poros grandes (>75 µm) para entrar y erradicar bacterias sobre polipropileno monofilamento.",
                    "La terapia de presión negativa logra rescatar cerca del 70–76 % de las mallas macroporosas integradas sin sepsis ni fístula, pero casi nunca rescata ePTFE.",
                    "Para tomar muestras microbiológicas en infección de malla usa tejido profundo o aspirado estéril, nunca un hisopo superficial de la piel.",
                    "Según HerniaSurge, el dolor inguinal solo se define como crónico si persiste >=3–6 meses con impacto funcional en la vida diaria.",
                    "Un alivio >50 % tras un bloqueo nervioso diagnóstico guiado por ultrasonido respalda firmemente el origen periférico antes de una triple neurectomía.",
                    "Cuando retires un meshoma o hagas neurectomía, planea la técnica en un centro especializado para proteger vasos espermáticos y el conducto deferente.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el cuarto bloque de Cirugía General R3 analizando dos grandes retos del posoperatorio tardío: el algoritmo entre salvamento y explantación en infecciones de malla protésica, y el abordaje multidisciplinario de la inguinodinia crónica.",
                "puentes": [
                    "Empezaremos revisando por qué la arquitectura de la malla determina su vulnerabilidad ante la biopelícula y cuáles son los factores de riesgo.",
                    "Después detallaremos el protocolo de salvamento conservador con drenaje, antibióticos dirigidos y terapia de presión negativa en mallas integradas.",
                    "En tercer lugar veremos cuándo es inevitable la explantación parcial o completa y cómo reconstruir la pared de forma segura tras el retiro.",
                    "Posteriormente pasaremos al dolor inguinal crónico, aprendiendo a diferenciar los fenotipos neuropático, nociceptivo y visceral junto con el meshoma.",
                    "Enseguida explicaremos el mapeo sensorial, la imagen dinámica y el papel crucial del bloqueo nervioso diagnóstico antes de operar.",
                    "Terminaremos abordando la triple neurectomía selectiva, el retiro de meshoma y las expectativas reales que debes discutir con el paciente.",
                ],
                "cierre": "La decisión madura frente a una malla infectada depende tanto de su poro como del estado del paciente; frente a la inguinodinia crónica, la paciencia diagnóstica y el bloqueo guiado valen mucho más que una reexploración impulsiva.",
            },
            "tarjetas": [
                card("¿Por qué el polipropileno macroporoso monofilamento tiene mucho mayor tasa de salvamento que el ePTFE?", "Porque sus poros amplios (>75 µm, usualmente >1 mm) permiten el ingreso de macrófagos, vasos y antibióticos, evitando que las bacterias formen biopelícula inaccesible."),
                card("¿Qué cuatro criterios obligatorios exige un intento seguro de salvamento protésico con presión negativa?", "Paciente estable sin sepsis refractaria, ausencia de fístula enteroprotésica, malla macroporosa monofilamento e integración tisular firme sin colecciones no drenadas."),
                card("¿Qué tasa aproximada de rescate reportan las revisiones sistemáticas para presión negativa en mallas macroporosas infectadas?", "Aproximadamente del 70 al 76 %, frente a menos del 10–20 % cuando se trata de mallas microporosas de ePTFE o multifilamento."),
                card("¿En qué escenarios es indicación absoluta la explantación completa de la malla infectada?", "Sepsis persistente, falta de respuesta tras 2–4 semanas de presión negativa, malla no integrada flotando en pus, infección de ePTFE/multifilamento y fístula enteroprotésica."),
                card("¿Qué tipo de muestra microbiológica debe enviarse ante sospecha de infección de malla protésica?", "Aspirado guiado de colección profunda o biopsia tisular/fragmento intraoperatorio, evitando hisopos superficiales que solo reflejan colonización cutánea."),
                card("¿Cómo define HerniaSurge la inguinodinia crónica posoperatoria?", "Dolor inguinal moderado o severo que persiste más allá de 3 a 6 meses después de la hernioplastía e interfiere con las actividades cotidianas."),
                card("¿Qué tres nervios se resecan clásicamente en la triple neurectomía selectiva anterior?", "Los nervios ilioinguinal, iliohipogástrico y la rama genital del nervio genitofemoral."),
                card("¿Qué es un 'meshoma' y qué tipo de inguinodinia crónica produce?", "Es el enrollamiento o plegamiento fibroso rígido de la malla por mala fijación o contracción; causa típicamente dolor crónico nociceptivo sordo y masa palpable."),
                card("¿Qué dato sugiere dolor visceral/sexual posoperatorio en la inguinodinia crónica?", "Diseyaculación o dolor desencadenado durante eyaculación o defecación por compresión fibrosa del conducto deferente o vasos espermáticos."),
                card("¿Qué resultado del bloqueo nervioso diagnóstico ecoguiado respalda el origen periférico de la inguinodinia?", "Un alivio transitorio superior al 50 % del dolor habitual con anestésico local dirigido sobre el nervio o plano sospechoso."),
                card("¿Qué detalle técnico en la triple neurectomía previene la formación de un neuroma doloroso de amputación?", "Seccionar los nervios proximalmente en tejido sano fuera del campo cicatricial e implantar o enterrar el muñón en el espesor del músculo oblicuo interno."),
                card("¿Qué tres secuelas o riesgos principales deben explicarse antes de una triple neurectomía y explantación de malla?", "Entumecimiento cutáneo permanente, pérdida del reflejo cremastérico y riesgo menor de recurrencia herniaria o atrofia testicular."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 59 años presenta seno purulento crónico de 6 meses sobre una malla ventral previa de ePTFE colocada hace 3 años. La tomografía descarta fístula pero muestra colección alrededor de la lámina no integrada. ¿Cuál es la conducta correcta?",
                    [
                        "Explantación completa de la malla de ePTFE junto con suturas/tachuelas y trayecto fistuloso, evitando nueva malla sintética en el lecho activo",
                        "Presión negativa prolongada durante 6 meses porque la paciente no tiene fiebre",
                        "Antibióticos orales indefinidos sin retirar el biomaterial",
                        "Retirar solo el 20 % central de la lámina y suturar encima una nueva malla sintética",
                    ],
                    0,
                    "El ePTFE microporoso retiene biopelícula inaccesible para macrófagos y antibióticos; el salvamento rara vez funciona y se requiere explantación completa.",
                ),
                preg(
                    "Un paciente estable desarrolla colección purulenta localizada a las 4 semanas de una reparación retromuscular con polipropileno macroporoso monofilamento bien integrado, sin fístula ni sepsis sistémica. ¿Cuál es la estrategia inicial respaldada por revisiones sistemáticas?",
                    [
                        "Resección inmediata de toda la pared abdominal anterior",
                        "Cultivo profundo, antibióticos dirigidos, drenaje, desbridamiento y terapia de presión negativa (salvamento protésico)",
                        "Retiro de rutina de toda la prótesis en las primeras 24 horas sin intentar rescate",
                        "Observación ambulatoria sin drenar la colección purulenta",
                    ],
                    1,
                    "Con malla macroporosa monofilamento bien integrada, sin sepsis ni fístula, la terapia de presión negativa rescata cerca del 70–76 % de los casos.",
                ),
                preg(
                    "Durante la explantación de una malla ventral infectada por fístula enteroprotésica se reseca un segmento corto de intestino delgado. ¿Qué está contraindicado al cerrar la pared abdominal en ese mismo acto?",
                    [
                        "Extirpar completamente todo el material protésico y el trayecto cutáneo",
                        "Reparar mediante cierre autólogo o soporte temporal reabsorbible/biológico si se requiere",
                        "Colocar inmediatamente una nueva malla sintética permanente dentro del lecho purulento activo",
                        "Enviar muestras profundas de tejido y malla para cultivo microbiológico dirigido",
                    ],
                    2,
                    "Reimplantar malla sintética permanente en un campo francamente infectado y purulento perpetúa la sepsis y falla la reconstrucción.",
                ),
                preg(
                    "Un hombre de 38 años consulta por dolor inguinal tipo descarga eléctrica y ardor que irradia hacia el escroto y muslo anteromedial 7 meses después de plastía de Lichtenstein. ¿Cuál es el primer paso diagnóstico indispensable?",
                    [
                        "Llevarlo de inmediato a retirar el testículo sin estudios",
                        "Administrar opioides potentes de forma indefinida",
                        "Indicar una segunda malla superpuesta por vía abierta",
                        "Realizar mapeo sensorial dermatómico, imagen para descartar recurrencia o meshoma y bloqueo nervioso diagnóstico guiado por ultrasonido",
                    ],
                    3,
                    "Antes de cualquier reexploración quirúrgica debe descartarse recurrencia/meshoma y confirmarse el origen neuropático periférico con bloqueo ecoguiado.",
                ),
                preg(
                    "¿Cuál de los siguientes grupos nerviosos conforma clásicamente la diana de la triple neurectomía selectiva anterior?",
                    [
                        "Ilioinguinal, iliohipogástrico y rama genital del genitofemoral",
                        "Ciático, obturador y pudendo interno",
                        "Frénico, vago y esplácnico mayor",
                        "Subcostal, safeno interno y peroneo común",
                    ],
                    0,
                    "La triple neurectomía clásica identifica y trata proximalmente los nervios ilioinguinal, iliohipogástrico y rama genital del genitofemoral.",
                ),
                preg(
                    "En un paciente con dolor sordo crónico desencadenado al flexionarse y una masa firme palpable justo sobre el anillo inguinal profundo tras una reparación con tapón protésico, ¿cuál es el diagnóstico más probable?",
                    [
                        "Síndrome de diseyaculación pura sin daño estructural",
                        "Dolor nociceptivo secundario a meshoma (malla plegada o enrollada con fibrosis)",
                        "Infección aguda fulminante tipo fascitis necrosante",
                        "Trombosis venosa profunda del miembro pélvico contralateral",
                    ],
                    1,
                    "Los tapones y fijaciones inadecuadas pueden retraerse formando un meshoma rígido que genera dolor mecánico nociceptivo persistente.",
                ),
                preg(
                    "¿Cuál de las siguientes medidas técnicas previene la formación de un neuroma doloroso de amputación al realizar una triple neurectomía?",
                    [
                        "Cortar el nervio a nivel superficial justo dentro del tejido cicatricial tenso",
                        "Dejar sutura de seda tensa sobre el cabo distal junto a la malla",
                        "Seccionar el nervio en tejido sano proximal y enterrar el muñón en el músculo oblicuo interno",
                        "Inyectar solución hipertónica salina en el espacio subcutáneo",
                    ],
                    2,
                    "La resección proximal en zona libre de cicatriz y la implantación intramuscular del muñón reducen el riesgo de neuroma doloroso recurrente.",
                ),
                preg(
                    "¿Qué tasa aproximada de alivio transitorio tras un bloqueo diagnóstico guiado por ultrasonido respalda firmemente el origen neuropático periférico antes de una neurectomía?",
                    [
                        "Alivio menor del 5 % sin cambios al tacto",
                        "Alivio únicamente si se administra ketorolaco intramuscular",
                        "Ninguna relación; el bloqueo carece de valor predictivo",
                        "Alivio transitorio superior al 50 % del dolor habitual",
                    ],
                    3,
                    "Un descenso superior al 50 % del dolor con anestésico local selectivo confirma participación periférica y ayuda a predecir éxito quirúrgico.",
                ),
            ],
            "caso": {
                "titulo": "Dos consultas tardías complejas: infección de malla e inguinodinia crónica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Primer caso: un varón de 62 años consulta por un seno cutáneo purulento crónico de 4 meses sobre una cicatriz ventral media. El expediente reporta malla intraperitoneal de ePTFE colocada hace 2 años. La tomografía muestra colección laminar alrededor de la prótesis sin fístula digestiva. ¿Cuál es tu conducta?",
                        "opciones": [
                            {"t": "Programar explantación completa de la malla de ePTFE, fijaciones y trayecto fistuloso, con cultivo profundo y reconstrucción autóloga/temporal sin malla sintética en lecho infectado", "ok": True, "ir": "n2", "fb": "Correcto: el ePTFE microporoso alberga biopelícula persistente y prácticamente nunca logra salvarse con manejo conservador."},
                            {"t": "Colocar terapia de presión negativa por 3 meses intentando salvar la lámina de ePTFE", "ok": False, "ir": "n1", "fb": "Tasa de fracaso altísima (<10–20 % de éxito); solo cronifica la infección y expone al paciente a sepsis."},
                            {"t": "Prescribir amoxicilina oral 7 días y citar en un año sin imagen ni cirugía", "ok": False, "ir": "n1", "fb": "No erradica la biopelícula adherida a un biomaterial microporoso."},
                        ],
                    },
                    "n2": {
                        "texto": "Segundo caso de la misma tarde: un hombre de 34 años con antecedente de hernioplastía de Lichtenstein hace 6 meses refiere dolor urente severo irradiado al escroto y muslo anteromedial, que le impide trabajar. ¿Qué haces antes de considerar reoperarlo?",
                        "opciones": [
                            {"t": "Reexplorar esta misma semana para retirar toda la malla sin estudios previos", "ok": False, "ir": "n2", "fb": "Precipitado y riesgoso: debes descartar recurrencia oculta, mapear el patrón y confirmar el origen con bloqueo diagnóstico."},
                            {"t": "Realizar mapeo sensorial dermatómico, ultrasonido dinámico/RM para descartar recurrencia o meshoma y bloqueo diagnóstico guiado por ultrasonido", "ok": True, "ir": "n3", "fb": "Abordaje alineado a HerniaSurge y consenso internacional: defines exactamente el fenotipo neuropático y verificas respuesta antes de operar."},
                            {"t": "Indicar infiltración a ciegas de alcohol puro dentro del conducto espermático", "ok": False, "ir": "n2", "fb": "Contraindicado por riesgo grave de necrosis tisular, dolor neuropático severo y atrofia testicular."},
                        ],
                    },
                    "n3": {
                        "texto": "El ultrasonido descarta recurrencia y el bloqueo diagnóstico guiado ofrece 85 % de alivio transitorio, pero tras 6 meses de neuromoduladores y bloqueos seriados el dolor severo incapacitante persiste. ¿Cuál es el tratamiento quirúrgico definitivo apropiado?",
                        "opciones": [
                            {"t": "Triple neurectomía selectiva proximal (ilioinguinal, iliohipogástrico y rama genital del genitofemoral) con muñones en músculo oblicuo interno, previo consentimiento sobre secuelas", "ok": True, "ir": "fin", "fb": "Excelente resolución quirúrgica basada en consenso internacional para dolor neuropático refractario bien confirmado."},
                            {"t": "Colocar una segunda malla de polipropileno pesada sobre la primera sin tocar nervios", "ok": False, "ir": "n3", "fb": "Aumentaría la fibrosis compresiva y empeoraría severamente el dolor."},
                            {"t": "Prescribir opioides en dosis ascendentes de forma crónica como única terapia", "ok": False, "ir": "n3", "fb": "Genera dependencia, hiperalgesia inducida por opioides y no resuelve la causa anatómica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 4 de Cirugía General R3 completado con excelencia. Dominaste pérdida de dominio, separación anterior y posterior, hernias fuera de la línea media, fístulas definitivas, infección protésica e inguinodinia crónica.",
                    },
                },
            },
            "guias": [
                {"nombre": "HerniaSurge Collaboration — Update of International Guidelines for Groin Hernia Management", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37862616/"},
                {"nombre": "HerniaSurge Group — International Guidelines for Groin Hernia Management", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29450787/"},
                {"nombre": "Lange JFM et al. — International Consensus Algorithm for Chronic Postoperative Inguinal Pain", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/25138620/"},
                {"nombre": "Li J et al. — Salvage of Mesh Infection with Negative Pressure Wound Therapy: Systematic Review", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/36106686/"},
                {"nombre": "Liang MK et al. — Ventral Hernia Management: Expert Consensus Guided by Systematic Review", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28009730/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(4, build_lessons(), anio="R3")
