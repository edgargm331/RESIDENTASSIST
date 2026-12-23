"""Generador de Ginecología y Obstetricia R3 Bloque 3: Cirugía Mínimamente Invasiva Ginecológica Avanzada.
Produce apps/study/galeria/gyo-r3-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r3-b3-svg-htl-laparoscopica",
        "Histerectomía total laparoscópica (HTL)",
        "Espacios retroperitoneales · Pedículos uterinos · Colpotomía y cúpula · Morcelación contenida",
        [
            (
                "RETROPERITONEO",
                "Triángulo paravesical y pararrectal",
                "Abrir peritoneo paralelo al infundíbulo pélvico, identificar uréter en hoja medial y desarrollar Latzko y Okabayashi antes de sellar pedículos.",
            ),
            (
                "VASOS UTERINOS",
                "Esqueletización a nivel del OCI",
                "Desplazar manipulador uterino en sentido cefálico y contralateral; sellar vasos uterinos en ángulo de 90° con bipolar avanzado lejos del uréter.",
            ),
            (
                "COLPOTOMIA",
                "Copa vaginal y cierre de cúpula",
                "Incisión circular sobre el anillo de la copa preservando ligamentos uterosacros; cierre en dos capas o con sutura barbada incluyendo mucosa vaginal.",
            ),
            (
                "MORCELACION",
                "Extracción contenida (FDA 2020)",
                "Preferir vía vaginal intacta o en bolsa. La morcelación eléctrica exige bolsa autorizada y queda contraindicada ante sospecha maligna o menopausia.",
            ),
        ],
        nota="La vía vaginal sigue siendo primera elección cuando es factible (ACOG CO 701); ante útero difícil, la HTL requiere anatomía retroperitoneal clara.",
    )
    write_clinical_svg(
        "gyo-r3-b3-svg-miomectomia-endometriosis",
        "Miomectomía laparoscópica y endometriosis profunda",
        "Pseudocápsula y sutura multicapa · Vasopresina · Ureterólisis · Nódulos rectovaginales",
        [
            (
                "MIOMECTOMIA",
                "Vasopresina y plano de pseudocápsula",
                "Infiltrar vasopresina diluida vigilando presión arterial y edema pulmonar; enuclear dentro de la pseudocápsula conservando fibras y miometrio sano.",
            ),
            (
                "SUTURA CAPAS",
                "Integridad cicatricial obstétrica",
                "Cerrar lecho miometrial en dos o tres planos sin espacios muertos y con coagulación mínima para reducir el riesgo de dehiscencia o rotura uterina.",
            ),
            (
                "URETEROLISIS",
                "Liberación desde el estrecho pélvico",
                "Disecar el uréter desde vasos ilíacos hasta el túnel parametrial en sentido craneocaudal; preservar adventicia vascular y evitar energía monopolar.",
            ),
            (
                "RECTOVAGINAL",
                "Shaving, discoide o segmentaria",
                "Elegir técnica según profundidad muscular, tamaño (>3 cm), multifocalidad y estenosis. Preservar plexo hipogástrico y coordinar coloproctología.",
            ),
        ],
        nota="La morcelación eléctrica no contenida está contraindicada (FDA 2020); planear siempre evaluación endometrial y resonancia magnética previa.",
    )
    write_clinical_svg(
        "gyo-r3-b3-svg-histeroscopia-lasmar",
        "Histeroscopía operatoria avanzada y STEPW",
        "Déficit hídrico AAGL · Puntaje Lasmar (STEPW) · Tabiques uterinos · Síndrome de Asherman",
        [
            (
                "DEFICIT HIDRICO",
                "Límites AAGL y BSGE/ESGE 2016",
                "Medio isotónico (bipolar): máximo 2,500 mL en sana. Hipotónico libre de electrolitos (monopolar): 1,000 mL. En comorbilidad bajar a 750–1,000 mL.",
            ),
            (
                "STEPW / LASMAR",
                "Estratificación de mioma submucoso",
                "Evalúa tamaño, topografía, extensión de base, penetración y pared lateral (0–9 puntos): grupo I (0–4) baja complejidad; III (7–9) no histeroscópico.",
            ),
            (
                "TABIQUE UTERINO",
                "Incisión guiada (ASRM 2024)",
                "Seccionar el tabique fibroso paralelo al plano interostial con tijera fría o bipolar fino, evitando adelgazar el miometrio fundal por debajo de 10 mm.",
            ),
            (
                "ASHERMAN",
                "Adherenciolisis y prevención",
                "Cortar sinequias con tijera fría sin energía térmica; colocar barrera mecánica temporal más estrógenos y planear histeroscopía de segunda revisión.",
            ),
        ],
        nota="Un déficit hídrico en ascenso obliga a medir sodio sérico, suspender el procedimiento y evitar sobrecarga aguda con edema pulmonar o cerebral.",
    )
    write_clinical_svg(
        "gyo-r3-b3-svg-masas-ectopico-lap",
        "Masas anexiales complejas y embarazo ectópico",
        "Riesgo O-RADS · Prevención de derrame · Reserva ovárica · Ectópico tubárico e intersticial",
        [
            (
                "RIESGO ANEXIAL",
                "O-RADS US v2022 y referencia",
                "Integrar morfología ecográfica, vascularidad Doppler, edad y marcadores (CA-125/HE4). Referir a ginecología oncológica ante sospecha de malignidad.",
            ),
            (
                "CERO DERRAME",
                "Extracción en bolsa impermeable",
                "En quiste mucinoso, dermoide o sospecha limítrofe, colocar bolsa antes de aspirar o fragmentar para evitar peritonitis química o siembra peritoneal.",
            ),
            (
                "ECTOPICO TUB.",
                "Salpingectomía vs salpingostomía",
                "Preferir salpingectomía si la trompa contralateral es sana o hay rotura. Tras salpingostomía, vigilar gonadotropina semanal hasta negativización.",
            ),
            (
                "INTERSTICIAL",
                "Criterios ecográficos y manejo",
                "Línea intersticial y manto miometrial <5 mm confirman sospecha. Tratar con vasopresina y resección en cuña o cornuostomía con sutura multicapa.",
            ),
        ],
        nota="La inestabilidad hemodinámica por hemoperitoneo exige cirugía inmediata y reanimación; aplicar inmunoglobulina anti-D en pacientes RhD negativas.",
    )
    write_clinical_svg(
        "gyo-r3-b3-svg-complicaciones-endoscopia",
        "Prevención y manejo de complicaciones endoscópicas",
        "Entrada segura · Electrocirugía · Trauma ureteral e intestinal · Embolia gaseosa por CO2",
        [
            (
                "ENTRADA SEGURA",
                "Palmer, Hasson y presión inicial",
                "Ante cirugías previas o útero grande usar punto de Palmer. Confirmar presión inicial <10 mmHg con Veress y entrada visual controlada bajo tracción.",
            ),
            (
                "ELECTROCIRUGIA",
                "Fallas térmicas ocultas",
                "Vigilar dispersión lateral, acoplamiento directo, fallo de aislamiento y acoplamiento capacitivo. Usar potencias bajas y mantener puntas visibles.",
            ),
            (
                "URINARIO E INT.",
                "Detección intra y postoperatoria",
                "Cistoscopía intraoperatoria AAGL evalúa jets ureterales y vejiga. Sospechar perforación térmica intestinal tardía si hay fiebre, íleo o taquicardia.",
            ),
            (
                "EMBOLIA GASEOSA",
                "Caída abrupta de ETCO2 y choque",
                "Suspender gas o fluido al instante, desinflar neumoperitoneo, maniobra de Durant (decúbito lateral izquierdo y Trendelenburg) y oxígeno al 100 %.",
            ),
        ],
        nota="Una paciente que no mejora en las primeras 24 horas tras laparoscopía tiene una lesión intestinal o urinaria oculta hasta demostrar lo contrario.",
    )


def build_lessons() -> list[dict]:
    return [
        # ------------------------------------------------------------------
        # TEMA 1: Histerectomía total laparoscópica (HTL)
        # ------------------------------------------------------------------
        {
            "esquema": 1,
            "slug": "gyo-r3-b3-histerectomia-total-laparoscopica",
            "numero": 1,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Histerectomía total laparoscópica (HTL)",
            "subtitulo": "Selección de vía quirúrgica, anatomía retroperitoneal laparoscópica, sellado seguro de vasos uterinos, colpotomía, sutura intracorpórea de cúpula y morcelación contenida según FDA 2020 y ACOG",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo anatómico y técnico de la histerectomía total laparoscópica: apertura retroperitoneal con identificación ureteral, esqueletización y sellado de vasos uterinos a nivel del orificio cervical interno, colpotomía sobre copa vaginal, sutura de cúpula y extracción contenida de la pieza",
            "preguntaInicial": "Ingresa una mujer de 46 años con miomatosis uterina sintomática equivalente a 15 semanas gestacionales, dos cesáreas previas y hemorragia refractaria; ¿por qué eliges o descartas la histerectomía total laparoscópica frente a la vía vaginal, qué espacios retroperitoneales abres primero antes de sellar las arterias uterinas y cómo extraes la pieza sin diseminar tejido oculto?",
            "resumen": {
                "intro": "La histerectomía total laparoscópica (HTL) representa un estándar quirúrgico de mínima invasión cuando la vía vaginal no resulta segura o requiere inspección abdominal simultánea. De acuerdo con el consenso del Colegio Americano de Obstetras y Ginecólogos (ACOG, opinión 701), la vía vaginal continúa siendo la primera elección cuando es factible; la HTL evita una laparotomía innecesaria, disminuye el sangrado, reduce infecciones y acelera la recuperación funcional si se ejecuta con dominio estricto de la anatomía retroperitoneal, control vascular preventivo, colpotomía reproducible y extracción segura del útero.",
                "secciones": [
                    {
                        "titulo": "Selección de vía, preparación preoperatoria y ergonomía de puertos",
                        "rotulos": [
                            "Criterio de vía quirúrgica",
                            "Valoración preoperatoria dirigida",
                            "Posicionamiento y prevención neural",
                            "Distribución ergonómica de trocares",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b3-svg-htl-laparoscopica",
                            "Mapa técnico de la histerectomía total laparoscópica: desarrollo de espacios retroperitoneales, sellado perpendicular de vasos uterinos, colpotomía controlada y morcelación en bolsa.",
                        ),
                        "puntos": [
                            "La vía vaginal ofrece menor tiempo operatorio y menor costo cuando la movilidad uterina y el acceso vaginal son adecuados. La HTL se prioriza ante sospecha de adherencias densas, endometriosis, masas anexiales concomitantes, nuliparidad con arco subpúbico estrecho o necesidad de evaluar la cavidad superior y realizar salpingectomía oportunista completa. En contraste, cuando la anatomía permite histerectomía vaginal segura con buena descensión uterina, la literatura confirma menos fiebre postoperatoria y reincorporación más rápida.",
                            "Antes de programar la HTL se requiere biometría hemática, corrección de anemia, citología cervical vigente y biopsia endometrial ante hemorragia uterina anormal en mayores de 45 años o con factores de riesgo para neoplasia endometrial. Cuando existe duda sobre el tamaño, la extensión lateral o la sospecha de sarcoma uterino, se complementa con resonancia magnética pélvica y perfil de lactato deshidrogenasa. La profilaxis antibiótica estándar se administra en los 60 minutos previos a la incisión con cefazolina intravenosa ajustada al peso corporal (dosis adicional si el procedimiento supera cuatro horas o el sangrado excede 1,500 mililitros), acompañada de tromboprofilaxis mecánica y farmacológica según riesgo.",
                            "La paciente se coloca en litotomía dorsal baja con piernas en estribos acojinados y abducción moderada para evitar compresión del nervio peroneo común, del femoral y del ciático. Los brazos se fijan pegados al cuerpo protegiendo el plexo braquial antes de aplicar Trendelenburg de 15 a 25 grados con colchoneta antideslizante. Debe evitarse la flexión excesiva de la cadera y el apoyo de la pantorrilla contra bordes rígidos, así como revisar periódicamente la presión sobre las perneras para prevenir neuropatías periféricas debilitantes tras cirugías prolongadas.",
                            "El puerto óptico suele ubicarse en la cicatriz umbilical o por encima de ella según la altura del fondo uterino (en úteros mayores a 14 semanas resulta útil el punto de Palmer o una posición supraumbilical). Dos puertos accesorios ipsilaterales de cinco milímetros o uno contralateral permiten triangulación cómoda con el cirujano mirando la pelvis sin hiperflexión de muñecas. La colocación de los trocares suprapúbicos y laterales se realiza siempre por fuera de los vasos epigástricos inferiores y a suficiente distancia de la cresta ilíaca anterosuperior para conservar rango amplio de disección y sutura.",
                        ],
                    },
                    {
                        "titulo": "Anatomía retroperitoneal laparoscópica y control ureteral temprano",
                        "rotulos": [
                            "Apertura de hoja posterior y uréter",
                            "Espacio paravesical y arteria uterina",
                            "Espacio pararrectal (Latzko y Okabayashi)",
                            "Protección de la vasculatura ureteral",
                        ],
                        "puntos": [
                            "En pelvis complejas, úteros grandes o antecedente de cesáreas y endometriosis, la identificación visual temprana del uréter antes de cualquier energía resulta indispensable. Se tracciona el ligamento redondo y se incide la hoja posterior del ligamento ancho en dirección paralela al ligamento infundibulopélvico, ingresando al retroperitoneo avascular mediante disección roma controlada. Una vez abierta la ventana peritoneal, el gas de dióxido de carbono penetra naturalmente el tejido laxo facilitando la exposición de los planos vasculares sin necesidad de cortes innecesarios.",
                            "El espacio paravesical medial y lateral queda limitado por la sínfisis púbica hacia delante, la arteria ilíaca interna hacia atrás y la arteria umbilical obliterada dividiéndolo en dos compartimentos. Al seguir la arteria umbilical obliterada en sentido proximal se identifica el origen real de la arteria uterina en su emergencia desde la división anterior de la ilíaca interna, lo cual permite ligadura o clipaje proximal si el sangrado amenaza la visión. Esta maniobra de control vascular temprano resulta especialmente valiosa en úteros miomatosos muy voluminosos o con miomas intraligamentarios que desplazan los pedículos laterales.",
                            "El espacio pararrectal lateral (de Latzko) se ubica lateral al uréter y medial a la arteria ilíaca interna, ideal para exponer los vasos uterinos y la raíz del ligamento cardinal. El espacio pararrectal medial (de Okabayashi) se sitúa medial al uréter y lateral al ligamento uterosacro y al recto, fundamental para preservar el plexo hipogástrico inferior cuando existe fibrosis posterior. Reconocer ambos compartimentos por separado evita desorientación en pelvis distorsionadas.",
                            "El uréter pélvico cruza los vasos ilíacos comunes en la bifurcación y desciende adherido a la hoja medial del ligamento ancho hasta cruzar por debajo de la arteria uterina (a cerca de 1.5 a 2 centímetros laterales al cérvix). Nunca debe esqueletizarse por completo ni recibir energía monopolar directa, pues su irrigación adventicial es delicada y la necrosis isquémica aparece días después. Ante cualquier duda visual, observar su peristaltismo característico al toque suave con pinza atraumática confirma su identidad.",
                        ],
                    },
                    {
                        "titulo": "Manipulador uterino, disección vesicouterina y sellado de pedículos",
                        "rotulos": [
                            "Función estratégica del manipulador",
                            "Ligamento redondo y anexos",
                            "Colgajo vesical en cesáreas previas",
                            "Esqueletización y sellado uterino",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Rigurosa delimitación del campo quirúrgico abdominal y vaginal combinado en HTL para reducir contaminación ascendente e infección de sitio quirúrgico de cúpula.",
                        ),
                        "puntos": [
                            "El manipulador uterino con copa vaginal circunferencial es la herramienta clave de seguridad porque tensa los pedículos vasculares, delinea claramente el fórnix vaginal y desplaza el útero en sentido cefálico. Al empujar hacia arriba y contralateralmente, la distancia entre los vasos uterinos y el uréter se duplica, disminuyendo de manera drástica el riesgo de lesión térmica lateral.",
                            "Tras seccionar el ligamento redondo, se decide entre salpingectomía oportunista bilateral (recomendada en pacientes con riesgo poblacional para reducir cáncer seroso de alto grado de origen tubárico) o anexectomía bilateral según edad, riesgo hereditario y consentimiento informado. La sección del mesoovario o del ligamento infundibulopélvico exige identificar primero el uréter en la hoja medial.",
                            "La apertura del espacio vesicouterino se inicia identificando el pliegue peritoneal blanco-amarillento por encima del borde superior de la copa vaginal. En mujeres con cesáreas previas resulta más seguro el abordaje lateral a través de la ventana paravesical (técnica de disección lateral hacia el centro), avanzando en plano areolar con tijera fría o energía focal para descender la vejiga al menos uno a dos centímetros bajo el labio de la copa. Si la adherencia vesical permanece incierta, llenar retrógradamente la vejiga con 200 mililitros de solución salina tibia ayuda a delimitar con nitidez sus márgenes superiores.",
                            "Una vez liberadas ambas hojas del ligamento ancho y descendida la vejiga, se esqueletizan los vasos uterinos exponiendo el segmento ascendente a la altura del orificio cervical interno. El sellado con pinza bipolar avanzada o dispositivo ultrasónico se ejecuta estrictamente perpendicular a la pared uterina, efectuando al menos dos sellados proximales antes de cortar para asegurar hemostasia firme sin retraer el pedículo hacia el retroperitoneo. Mantener el extremo distal de la pinza alejado de la copa vaginal metálica evita arcos eléctricos accidentales.",
                        ],
                    },
                    {
                        "titulo": "Colpotomía laparoscópica y preservación de los ligamentos uterosacros",
                        "rotulos": [
                            "Referencia anatómica de la copa",
                            "Técnica energética de colpotomía",
                            "Pérdida de neumoperitoneo",
                            "Preservación del soporte apical",
                        ],
                        "puntos": [
                            "La colpotomía se realiza exactamente sobre el borde proximal rígido de la copa vaginal, manteniendo empuje cefálico firme con el manipulador para tensar el fórnix anterior y los laterales. Si la vejiga no ha sido descendida más allá del reborde anterior de la copa, se eleva el riesgo de cistotomía térmica inadvertida.",
                            "Puede emplearse gancho monopolar o espátula en modo de corte puro de baja dispersión térmica (por ejemplo, 30 a 40 watts según generador) o tijera ultrasónica, realizando trazos cortos y limpios. Un tiempo excesivo de activación de coagulación en el manguito vaginal favorece necrosis térmica marginal y dehiscencia tardía de la cúpula vaginal.",
                            "Antes de completar la incisión circunferencial se coloca un dispositivo oclusor vaginal inflable o gasa humedecida estéril en el conducto para evitar la fuga brusca de dióxido de carbono. Preservar el neumoperitoneo garantiza visibilidad óptima durante la sección posterior y la extracción de especímenes pequeños. Conviene planear el orden de la colpotomía iniciando en la pared anterior bajo visión plena y reservando los ángulos laterales y el sector posterior para el momento en que el útero ofrece mayor libertad de tracción.",
                            "La incisión debe mantenerse por dentro de la inserción de los ligamentos uterosacros para conservar el soporte del nivel I de DeLancey y disminuir el prolapso apical a largo plazo. Cuando se prevé un descenso uterovaginal relevante, la colposuspensión de la cúpula a los ligamentos uterosacros se integra de forma sistemática al cierre. Una vez completada la separación, se retira la copa vaginal junto con la pieza uterina si su volumen permite paso seguro.",
                        ],
                    },
                    {
                        "titulo": "Sutura intracorpórea de la cúpula vaginal y prevención de dehiscencia",
                        "rotulos": [
                            "Elección de material de sutura",
                            "Profundidad e inclusión tisular",
                            "Control de ángulos laterales",
                            "Cuidado postoperatorio de cúpula",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Principios de aproximación sin tensión, inclusión completa de mucosa y evitación de necrosis marginal trasladados a la sutura intracorpórea de la cúpula vaginal.",
                        ),
                        "puntos": [
                            "La dehiscencia de cúpula vaginal es ligeramente más frecuente tras HTL que tras histerectomía abdominal o vaginal, con incidencia reportada cercana al 1 por ciento. El cierre puede realizarse con poliglactina 910 calibre 0 o con sutura barbada absorbible de larga duración, ya que esta última distribuye la tensión de manera homogénea y acorta el tiempo operatorio sin requerir nudos intracorpóreos complejos.",
                            "Cada punto debe atravesar todo el espesor de la pared vaginal incluyendo mucosa, capa muscular y fascia pubocervical-rectovaginal, con mordidas de 8 a 10 milímetros desde el borde térmico y separación regular de cinco a ocho milímetros. Evitar puntos superficiales solo en serosa reduce sangrados venosos tardíos y evisceración intestinal. Además, resulta útil revisar que la punta de la aguja nunca incorpore inadvertidamente la pared posterior de la vejiga ni la mucosa rectal anterior durante cada pase.",
                            "Los ángulos vaginales laterales son el origen más habitual de hematoma y hemorragia postoperatoria por la proximidad de las ramas descendentes cervicales de la arteria uterina. Conviene iniciar la sutura justo lateral al vértice izquierdo o derecho incorporando el ligamento uterosacro ipsilateral para hemostasia y suspensión apical simultáneas.",
                            "Al finalizar se irriga con solución salina tibia y se reduce la presión intraabdominal a 5 o 7 milímetros de mercurio durante la inspección hemostática final, pues el neumoperitoneo a 15 milímetros puede enmascarar sangrados venosos. Se indica abstinencia sexual penetrativa por al menos seis a ocho semanas y vigilancia ante fiebre, salida de líquido acuoso o dolor súbito pélvico. El retiro temprano de la sonda vesical y la deambulación en las primeras seis horas aceleran la recuperación.",
                        ],
                    },
                    {
                        "titulo": "Extracción segura de la pieza, morcelación contenida y cistoscopía",
                        "rotulos": [
                            "Extracción vaginal frente a morcelación",
                            "Comunicación FDA 2020 y riesgo oculto",
                            "Técnica de morcelación en bolsa",
                            "Cistoscopía intraoperatoria selectiva o rutinaria",
                        ],
                        "puntos": [
                            "Siempre que el volumen uterino lo permita, se prefiere extraer el útero íntegro por vía vaginal o mediante fragmentación vaginal manual fría (por ejemplo, hemisección o coring controlado) dentro de una bolsa de protección vaginal. Esta alternativa mantiene la extracción rápida, evita ampliar puertos abdominales y reduce dispersión celular.",
                            "La Administración de Alimentos y Medicamentos de Estados Unidos (FDA, actualización de diciembre de 2020) recomienda realizar morcelación eléctrica laparoscópica únicamente dentro de sistemas de contención aprobados y en pacientes cuidadosamente seleccionadas. Está contraindicada en mujeres posmenopáusicas, mayores de 50 años con riesgo elevado, sospecha de malignidad uterina o uso previo de tamoxifeno, dada una prevalencia estimada de sarcoma uterino oculto cercana a uno en 225 a 580 casos (aproximadamente uno en 350 para sarcoma y uno en 495 para leiomiosarcoma).",
                            "Cuando se usa morcelación eléctrica contenida, se introduce la pieza en una bolsa estéril de gran capacidad, se exteriorizan sus bordes por los puertos umbilical y accesorio, se insufla la bolsa para crear un espacio visual aislado y se fragmenta la pieza bajo visión directa sin perforar la pared plástica. Antes del cierre se inspecciona minuciosamente la integridad de la bolsa y la cavidad.",
                            "La Asociación Americana de Ginecólogos Laparoscopistas (AAGL) respalda considerar la cistoscopía intraoperatoria de forma rutinaria o selectiva tras HTL compleja para confirmar indemnidad vesical y chorro ureteral bilateral. Cualquier ausencia de excreción o lesión mucosa detectada antes de abandonar el quirófano se repara de inmediato evitando fístulas tardías.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Pasos críticos y puntos de seguridad en HTL",
                    "columnas": ["Fase quirúrgica", "Referencia anatómica", "Riesgo principal", "Medida preventiva"],
                    "filas": [
                        ["Apertura retroperitoneal", "Hoja medial del ligamento ancho", "Lesión ureteral en cruce ilíaco", "Identificar peristaltismo y respetar adventicia"],
                        ["Sellado uterino", "Orificio cervical interno y copa", "Necrosis térmica ureteral lateral", "Empuje cefálico con manipulador y corte a 90°"],
                        ["Colpotomía circular", "Reborde rígido de copa vaginal", "Cistotomía o dehiscencia de cúpula", "Descender vejiga 1–2 cm y corte puro breve"],
                        ["Extracción de pieza", "Canal vaginal o bolsa FDA", "Diseminación de sarcoma oculto", "Preferir extracción vaginal o morcelación en bolsa"],
                    ],
                },
                "banderas_rojas": [
                    "Sospecha de sarcoma uterino oculto, mujer posmenopáusica con masa en crecimiento o hiperplasia atípica endometrial: prohíbe absolutamente la morcelación eléctrica.",
                    "Sangrado venoso o arterial retroperitoneal de inicio súbito junto al ligamento infundibulopélvico: no aplicar energía ciega a lo ancho por riesgo extremo de quemadura ureteral.",
                    "Hematuria franca, presencia de gas en la bolsa de sonda Foley (signo del globo inflado) o visualización de mucosa vesical: indica cistotomía intraoperatoria inmediata.",
                    "Salida aguda de líquido acuoso serosanguinolento, dolor pélvico brusco o asas intestinales visibles en vagina tras el alta: urgencia quirúrgica por dehiscencia y evisceración de cúpula.",
                    "Fiebre persistente, leucocitosis, lumbalgia unilateral o elevación de creatinina en la primera semana postoperatoria: descartar lesión u obstrucción ureteral oculta con tomografía contrastada.",
                    "Descenso súbito de la diuresis intraoperatoria sin hemorragia masiva ni hipotensión: sospechar atrapamiento o acodamiento ureteral bilateral y verificar con cistoscopía.",
                ],
                "perlas": [
                    "La vía vaginal continúa como primera línea de histerectomía benigna según ACOG; la HTL entra en juego cuando el abordaje vaginal no es seguro o requiere evaluación peritoneal adicional.",
                    "El empuje cefálico sostenido con el manipulador uterino aleja al uréter del ángulo cervical y duplica el margen de seguridad al sellar la arteria uterina.",
                    "Es preferible coagular poco y suturar limpio en la cúpula vaginal: el exceso de energía monopolar sobre el manguito explica gran parte de las dehiscencias tardías.",
                    "Bajar la presión del neumoperitoneo a 5–7 mmHg al final de la cirugía desenmascara sangrados venosos que a 15 mmHg permanecían colapsados.",
                    "En pacientes con riesgo poblacional de cáncer ovárico sometidas a HTL benigna, la salpingectomía oportunista bilateral se integra al procedimiento sin incrementar la morbilidad quirúrgica.",
                    "La morcelación eléctrica no contenida ha quedado obsoleta según FDA 2020 y ACOG 822; la extracción vaginal intacta o la morcelación dentro de bolsa certificada son los estándares vigentes.",
                ],
            },
            "guion": {
                "entrada": "Bienvenida y bienvenido al bloque de cirugía mínimamente invasiva ginecológica avanzada de R3. Arrancamos con la histerectomía total laparoscópica, un procedimiento donde la diferencia entre una cirugía limpia y una complicación grave reside en leer el retroperitoneo antes de activar la pinza de energía.",
                "puentes": [
                    "Antes de tocar el abdomen conviene revisar si la vía vaginal es viable, preparar adecuadamente la ergonomía y anticipar el riesgo de neoplasia oculta.",
                    "Con los trocares instalados, el primer acto de madurez quirúrgica es abrir el retroperitoneo y ubicar ambos uréteres y el origen de la arteria uterina.",
                    "Una vez expuestos los espacios paravesical y pararrectal, el manipulador uterino multiplica nuestro margen de seguridad mientras sellamos los vasos uterinos.",
                    "Al llegar a la colpotomía, respetar el reborde de la copa y la inserción uterosacra evita tanto la cistotomía como el prolapso futuro de cúpula.",
                    "El cierre de la cúpula exige mordidas completas de tejido sano con mínima carbonización, cuidando especialmente los ángulos laterales.",
                    "Finalmente, la extracción segura mediante vía vaginal o morcelación contenida en bolsa y la verificación cistoscópica cierran una HTL moderna y segura.",
                ],
                "cierre": "Recuerda tres anclas mentales: identifica el uréter temprano, empuja con el manipulador antes de sellar y jamás realices morcelación eléctrica sin contención ni cribado oncológico previo.",
            },
            "tarjetas": [
                card(
                    "En HTL, ¿cuál es la vía de histerectomía benigna de primera elección cuando la anatomía lo permite (ACOG CO 701)?",
                    "La vía vaginal; la HTL se elige cuando aquella no es factible o se requiere inspección y tratamiento laparoscópico concomitante.",
                ),
                card(
                    "¿Qué espacio retroperitoneal medial al uréter y lateral al ligamento uterosacro preserva el plexo hipogástrico inferior?",
                    "El espacio pararrectal medial (de Okabayashi); el lateral al uréter y medial a la ilíaca interna es el espacio de Latzko.",
                ),
                card(
                    "¿Qué maniobra inmediata con el manipulador uterino duplica la distancia entre los vasos uterinos y el uréter antes de sellar?",
                    "Empuje cefálico firme con desviación contralateral del útero sobre el anillo de la copa vaginal.",
                ),
                card(
                    "¿A qué altura anatómica exacta deben esqueletizarse y sellarse los vasos uterinos durante una HTL?",
                    "Perpendiculares a la pared uterina a la altura del orificio cervical interno, sobre el borde superior de la copa vaginal.",
                ),
                card(
                    "¿Qué distancia mínima bajo el reborde anterior de la copa debe descenderse la vejiga en una HTL para evitar cistotomía?",
                    "Al menos uno a dos centímetros por debajo del labio anterior de la copa vaginal, idealmente mediante disección lateral en cesáreas previas.",
                ),
                card(
                    "¿Cuál es el signo intraoperatorio del «globo inflado» con gas que alerta sobre una cistotomía inadvertida en HTL?",
                    "Distensión súbita de la bolsa recolectora de orina por entrada de dióxido de carbono desde el neumoperitoneo a la vejiga.",
                ),
                card(
                    "¿Por qué el exceso de energía monopolar en la colpotomía aumenta la dehiscencia tardía de cúpula vaginal?",
                    "Produce desvascularización y necrosis térmica marginal en los bordes del manguito vaginal que debilita la cicatrización.",
                ),
                card(
                    "¿Qué estructura se incluye en los ángulos laterales de la cúpula para lograr hemostasia y soporte apical nivel I en HTL?",
                    "La inserción de los ligamentos uterosacros junto con el espesor completo de mucosa, muscular y fascia vaginal.",
                ),
                card(
                    "¿A qué presión debe descenderse el neumoperitoneo durante la revisión hemostática final de una HTL?",
                    "A 5–7 mmHg para desenmascarar sangrados venosos que permanecen tamponados con presiones de 12–15 mmHg.",
                ),
                card(
                    "¿Qué recomendación central emitió la FDA en diciembre de 2020 respecto a la morcelación eléctrica uterina?",
                    "Realizarla exclusivamente dentro de un sistema de contención en bolsa autorizado y evitarla en sospecha maligna o menopausia.",
                ),
                card(
                    "¿Cuál es la prevalencia aproximada de sarcoma uterino oculto reportada por la FDA en cirugía por presuntos miomas?",
                    "Cerca de uno en 225 a 580 casos (aproximadamente uno en 350 para sarcoma uterino y uno en 495 para leiomiosarcoma).",
                ),
                card(
                    "¿Cuál es el objetivo principal de la cistoscopía intraoperatoria recomendada por AAGL tras HTL compleja?",
                    "Confirmar indemnidad de la mucosa vesical y permeabilidad con excreción bilateral de los meatos ureterales antes del alta de quirófano.",
                ),
            ],
            "preguntas": [
                preg(
                    1,
                    "Mujer de 44 años con útero de 14 semanas por miomatosis, dos cesáreas previas y hemorragia refractaria. Durante la HTL encuentras fibrosis densa en la línea media anterior entre vejiga y cérvix. ¿Cuál es la maniobra más segura para descender la vejiga?",
                    [
                        ("Iniciar disección desde la ventana lateral paravesical hacia la línea media buscando el plano areolar avascular", True, "El abordaje lateral evita la cicatriz fibrosa central de las cesáreas y expone con seguridad los pilares vesicales reduciendo cistotomías."),
                        ("Aplicar energía monopolar en modo coagulación sobre la línea media cicatricial hasta observar la copa", False, "La coagulación ciega sobre fibrosis central eleva drásticamente el riesgo de cistotomía térmica inadvertida y fístula vesicovaginal."),
                        ("Omitir el descenso vesical y realizar la colpotomía directamente por encima del pliegue vesicouterino", False, "Dejar la vejiga alta impide exponer la copa y provoca lesión vesical directa durante la colpotomía."),
                        ("Realizar cistotomía intencional en la cúpula vesical desde el inicio para guiar la disección cervical", False, "La apertura vesical no debe hacerse de rutina; la disección lateral preserva íntegra la vejiga en la gran mayoría de los casos."),
                    ],
                ),
                preg(
                    2,
                    "En una HTL compleja por endometriosis posterior y útero retroverso, decides realizar un control vascular preventivo antes de manipular el ligamento cardinal. ¿Qué punto de referencia te lleva directamente al origen de la arteria uterina?",
                    [
                        ("Seguir en sentido proximal la arteria umbilical obliterada dentro del espacio paravesical hasta su origen en la ilíaca interna", True, "La arteria umbilical obliterada conduce de manera constante al tronco anterior de la ilíaca interna y al origen real de la arteria uterina."),
                        ("Disecar medialmente al recto por el espacio retrorrectal hasta alcanzar la arteria sacra media", False, "El espacio retrorrectal y la sacra media no contienen el origen de las arterias uterinas y elevan el riesgo de sangrado presacro."),
                        ("Traccionar el ligamento redondo hasta su entrada al canal inguinal profundo", False, "Ahí discurren los vasos epigástricos inferiores y la arteria del ligamento redondo, no el tronco de la uterina."),
                        ("Incidir el peritoneo medial al uréter justo por debajo de la bifurcación ilíaca externa", False, "La ilíaca externa no da origen a la arteria uterina; esa rama nace del tronco anterior de la arteria ilíaca interna."),
                    ],
                ),
                preg(
                    3,
                    "Durante el sellado de los vasos uterinos derechos en una HTL, ¿qué combinación de maniobras reduce más eficazmente el riesgo de quemadura térmica ureteral?",
                    [
                        ("Empuje cefálico contralateral con el manipulador, esqueletización a nivel del OCI y sellado bipolar perpendicular", True, "El empuje cefálico duplica la separación ureterouterina, la esqueletización expone el vaso limpio y el sellado a 90° limita la propagación lateral."),
                        ("Tracción caudal del útero hacia la vagina con aplicación horizontal amplia de monopolar en coagulación", False, "La tracción caudal acerca el uréter al pedículo uterino y la coagulación monopolar amplia maximiza el daño térmico lateral."),
                        ("Sellado único sin esqueletizar incluyendo todo el ligamento cardinal lateral cerca de la pared pélvica", False, "Abarcar tejido no esqueletizado próximo a la pared lateral incrementa la probabilidad de atrapar o quemar el uréter."),
                        ("Pinzar únicamente el ligamento redondo y seccionar el pedículo uterino con tijera fría sin sellar", False, "La sección arterial sin hemostasia previa produce hemorragia masiva e incita aplicaciones ciegas de energía sobre el uréter."),
                    ],
                ),
                preg(
                    4,
                    "Al preparar la extracción de un útero de 950 gramos en una mujer de 54 años posmenopáusica con crecimiento rápido en los últimos seis meses, ¿qué conducta cumple estrictamente las recomendaciones FDA 2020 y ACOG 822?",
                    [
                        ("Contraindicar la morcelación eléctrica y extraer la pieza íntegra por minilaparotomía protegida o vía vaginal si es factible sin fragmentar", True, "En mujeres posmenopáusicas con masa en crecimiento existe riesgo elevado de sarcoma uterino oculto, contraindicando la morcelación eléctrica."),
                        ("Realizar morcelación eléctrica directa sin bolsa porque la resonancia magnética descartó metástasis", False, "La FDA prohíbe la morcelación no contenida y ninguna imagen descarta completamente un sarcoma oculto en pacientes posmenopáusicas."),
                        ("Ejecutar morcelación eléctrica en bolsa como alternativa estándar pese al crecimiento uterino posmenopáusico", False, "La edad posmenopáusica con sospecha de malignidad contraindica incluso la morcelación eléctrica contenida según etiqueta FDA 2020."),
                        ("Administrar un ciclo de análogo de GnRH por dos semanas y proceder a morcelación no contenida", False, "Los análogos no excluyen malignidad ni autorizan la morcelación eléctrica abierta en úteros de riesgo."),
                    ],
                ),
                preg(
                    5,
                    "En una HTL, la paciente acude al día 18 postoperatorio con salida súbita de líquido acuoso tras relación sexual temprana, dolor pélvico y sensación de cuerpo extraño vaginal. ¿Cuál es el diagnóstico y conducta prioritarios?",
                    [
                        ("Dehiscencia de cúpula vaginal con probable evisceración; valorar de urgencia, reducir asas si no hay isquemia y reparar quirúrgicamente", True, "La tríada obliga a descartar evisceración intestinal con urgencia quirúrgica, cobertura antibiótica e inspección de vitalidad intestinal."),
                        ("Infección urinaria baja postoperatoria; indicar antibiótico oral ambulatorio y seguimiento en dos semanas", False, "Ignorar la salida de líquido y el cuerpo extraño vaginal tras coito precoz pone en riesgo de estrangulación intestinal."),
                        ("Hematoma superficial de herida umbilical; realizar curación local y alta con analgésico", False, "La clínica es de cúpula vaginal, no de un puerto abdominal superficial."),
                        ("Seroma fisiológico vaginal; indicar duchas vaginales calientes y reposo domiciliario", False, "Las duchas vaginales pueden empeorar la contaminación peritoneal en presencia de una cúpula dehiscente."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál es la ventaja técnica y biológica principal de utilizar sutura barbada absorbible en dos capas o una capa bien aproximada durante el cierre laparoscópico de la cúpula vaginal?",
                    [
                        ("Mantiene tensión continua sin deslizamiento ni necesidad de nudos intracorpóreos y acorta el tiempo de cierre", True, "Las barbas distribuyen la fuerza a lo largo de toda la línea de sutura, disminuyendo aflojamiento y tiempo operatorio."),
                        ("Permite omitir la inclusión de la mucosa vaginal sin aumentar el riesgo de sangrado", False, "Independientemente del tipo de hilo, siempre debe incluirse el espesor completo de la pared vaginal."),
                        ("Elimina por completo la necesidad de restringir la actividad sexual en el postoperatorio", False, "La cicatrización tisular vaginal sigue requiriendo abstinencia penetrativa de seis a ocho semanas."),
                        ("Reemplaza la hemostasia previa de los vasos uterinos antes de iniciar la colpotomía", False, "Los pedículos uterinos deben sellarse de manera definitiva antes de abrir la vagina."),
                    ],
                ),
                preg(
                    7,
                    "Al inspeccionar el campo al final de una HTL encuentras el lecho pélvico seco con neumoperitoneo en 15 mmHg. ¿Cuál es el siguiente paso antes de retirar definitivamente los trocares?",
                    [
                        ("Disminuir la presión intraabdominal a 5–7 mmHg para detectar sangrados venosos colapsados e inspeccionar sitios de puertos", True, "El neumoperitoneo alto comprime vénulas y oculta hematomas futuros; bajar la presión permite verificar hemostasia real."),
                        ("Aumentar la presión intraabdominal a 20 mmHg durante cinco minutos para consolidar la coagulación", False, "Elevar la presión agrava el tamponamiento venoso oculto y aumenta el riesgo hemodinámico y de embolia gaseosa."),
                        ("Retirar de inmediato el laparoscopio manteniendo los trocares puestos para evitar pérdida de gas", False, "Los puertos secundarios deben retirarse bajo visión directa para confirmar que no haya hemorragia de la pared abdominal."),
                        ("Instilar 2 litros de solución glucosada hipertónica en la pelvis para prevenir adherencias", False, "No es una práctica indicada para hemostasia ni prevención de adherencias."),
                    ],
                ),
                preg(
                    8,
                    "Durante una HTL en mujer de 42 años sin antecedentes hereditarios de cáncer, con ovarios macroscópicamente sanos, ¿qué procedimiento anexial oportunista recomiendan las sociedades para disminuir el riesgo de cáncer seroso de alto grado?",
                    [
                        ("Salpingectomía oportunista bilateral preservando los ovarios para conservar la función hormonal", True, "Extirpar ambas trompas conservando el aporte vascular ovárico reduce significativamente el cáncer seroso de alto grado sin inducir menopausia quirúrgica."),
                        ("Ooforectomía bilateral profiláctica obligatoria en toda paciente mayor de 40 años", False, "En riesgo poblacional, la ooforectomía antes de los 50 años incrementa mortalidad cardiovascular y pérdida ósea."),
                        ("Ligadura simple del istmo tubárico dejando las fimbrias intactas", False, "El epitelio fimbrial es el sitio de origen de la mayoría de los carcinomas serosos de alto grado."),
                        ("Resección unilateral exclusiva de la trompa derecha sin revisar el lado izquierdo", False, "No existe base oncológica ni anatómica para realizar una salpingectomía oportunista unilateral."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "HTL en útero miomatoso con dos cesáreas previas y riesgo de morcelación",
                "escenario": None,
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en quirófano a una paciente de 45 años con útero equivalente a 14 semanas por miomas sintomáticos y dos cesáreas previas. Presenta biopsia endometrial benigna y prueba citológica normal. Al entrar al abdomen observas la vejiga ascendida y adherida al segmento uterino anterior. ¿Cómo procedes?",
                        "opciones": [
                            {
                                "t": "Abrir los espacios paravesicales lateralmente e identificar el uréter antes de descender la vejiga desde lo lateral hacia el centro",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente decisión. El abordaje lateral evita la cicatriz fibrosa de las cesáreas y brinda control ureteral temprano.",
                            },
                            {
                                "t": "Incidir con energía monopolar directamente sobre la cicatriz central de la cesárea hasta visualizar la copa vaginal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "La disección energética ciega sobre la cicatriz central tiene altísimo riesgo de cistotomía térmica inadvertida.",
                            },
                            {
                                "t": "Sellar los vasos uterinos antes de abrir el espacio vesicouterino y sin identificar el trayecto ureteral",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Sellar pedículos sin movilizar la vejiga ni controlar el uréter favorece atrapamiento o necrosis ureteral.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Logras descender la vejiga dos centímetros bajo el reborde de la copa y esqueletizar ambos vasos uterinos a nivel del orificio cervical interno. El equipo de anestesia pregunta si utilizarás el morcelador eléctrico abierto para agilizar el cierre. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {
                                "t": "Rechazar la morcelación abierta; intentar extracción vaginal controlada o usar morcelación eléctrica únicamente dentro de bolsa autorizada",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Correcto. Cumple la comunicación FDA 2020 y ACOG 822 al evitar dispersión de tejido con sarcoma oculto.",
                            },
                            {
                                "t": "Aceptar la morcelación eléctrica sin bolsa porque la biopsia endometrial descartó carcinoma",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Una biopsia endometrial negativa no excluye leiomiosarcoma miometrial ni justifica morcelación abierta.",
                            },
                            {
                                "t": "Fragmentar el útero a cielo abierto dentro de la pelvis con tijera monopolar y extraer trozos libres por el puerto umbilical",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Dejar fragmentos libres intracavitarios favorece diseminación tumoral o miomatosis parasitaria.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Concluida la extracción segura y cerrada la cúpula vaginal con sutura barbada, notas que la bolsa de orina está ligeramente tensa aunque sin hematuria macroscópica y los vasos uterinos derechos estuvieron muy próximos al uréter. ¿Qué paso final aseguras antes de revertir la anestesia?",
                        "opciones": [
                            {
                                "t": "Bajar el neumoperitoneo a 5–7 mmHg para revisar hemostasia y realizar cistoscopía intraoperatoria confirmando mucosa íntegra y jets bilaterales",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Abordaje ejemplar: desenmascaras sangrados venosos y descartas lesión vesical o ureteral antes de salir de quirófano.",
                            },
                            {
                                "t": "Cerrar puertos de inmediato porque no hay sangrado visible a 15 mmHg y la orina no es roja",
                                "ok": False,
                                "ir": "n3",
                                "fb": "La presión alta oculta sangrados venosos y la ausencia de hematuria no excluye obstrucción ureteral unilateral.",
                            },
                            {
                                "t": "Administrar furosemida IV de rutina y citar a la paciente en cuatro semanas para urografía",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Retrasar la verificación ureteral convierte una lesión reparable en el acto en fístula o pérdida funcional renal.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la histerectomía total laparoscópica segura: abordaje lateral en cesáreas previas, control ureteral temprano, sellado perpendicular con manipulador, extracción contenida según FDA 2020 y verificación hemostática y cistoscópica final.",
                    },
                },
            },
            "guias": [
                {
                    "nombre": "ACOG Committee Opinion No. 701 — Choosing the Route of Hysterectomy for Benign Disease",
                    "anio": 2017,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/28538495/",
                },
                {
                    "nombre": "ESGE Working Group — Surgical steps of total laparoscopic hysterectomy: Part 1: Benign disease",
                    "anio": 2019,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/31824631/",
                },
                {
                    "nombre": "FDA Safety Communication — Perform Only Contained Morcellation When Laparoscopic Power Morcellation Is Appropriate",
                    "anio": 2020,
                    "url": "https://www.fda.gov/medical-devices/safety-communications/update-perform-only-contained-morcellation-when-laparoscopic-power-morcellation-appropriate-fda",
                },
                {
                    "nombre": "ACOG Committee Opinion No. 822 — Uterine Morcellation for Presumed Leiomyomas",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33595252/",
                },
                {
                    "nombre": "AAGL Practice Guidelines for Intraoperative Cystoscopy in Laparoscopic Hysterectomy",
                    "anio": 2012,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/22748947/",
                },
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ------------------------------------------------------------------
        # TEMA 2: Miomectomía laparoscópica y cirugía de endometriosis profunda
        # ------------------------------------------------------------------
        {
            "esquema": 1,
            "slug": "gyo-r3-b3-miomectomia-lap-endometriosis-profunda",
            "numero": 2,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Miomectomía laparoscópica y cirugía de endometriosis profunda",
            "subtitulo": "Enucleación respetando la pseudocápsula, uso seguro de vasopresina, sutura miometrial multicapa, morcelación en bolsa, ureterólisis retroperitoneal y manejo de nódulos rectovaginales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Esquema combinado de cirugía conservadora avanzada: miomectomía laparoscópica con vasopresina intramiometrial, enucleación dentro de la pseudocápsula y sutura multicapa, junto con ureterólisis craneocaudal y escisión de endometriosis profunda rectovaginal con preservación nerviosa",
            "preguntaInicial": "Atiendes a una nuligesta de 32 años con infertilidad, dismenorrea incapacitante, disquecia catamenial, un mioma intramural FIGO 4 de 7 centímetros y un nódulo rectovaginal de 3.5 centímetros en resonancia magnética; ¿cómo planeas la hemostasia segura sin comprometer futuras gestaciones y qué criterios deciden entre rasurado rectal, resección discoide o resección segmentaria?",
            "resumen": {
                "intro": "La miomectomía laparoscópica y la escisión de endometriosis infiltrante profunda representan dos de los procedimientos de mayor exigencia técnica en la ginecología quirúrgica conservadora. Ambas comparten el objetivo de restaurar la anatomía, aliviar el dolor y preservar la fertilidad con mínima agresión tisular. Mientras la miomectomía exige hemostasia farmacológica segura, disección exacta de la pseudocápsula y reconstrucción miometrial firme para prevenir rotura uterina obstétrica, la endometriosis profunda requiere mapeo preoperatorio por resonancia magnética, ureterólisis retroperitoneal metódica y coordinación estrecha con coloproctología y urología.",
                "secciones": [
                    {
                        "titulo": "Planeación preoperatoria y hemostasia con vasopresina en miomectomía",
                        "rotulos": [
                            "Criterios de selección laparoscópica",
                            "Mapeo con resonancia magnética",
                            "Vasopresina intramiometrial y seguridad",
                            "Alternativas hemostáticas farmacológicas",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b3-svg-miomectomia-endometriosis",
                            "Síntesis visual de la miomectomía laparoscópica en planos y los principios quirúrgicos de ureterólisis y resección de nódulos rectovaginales en endometriosis profunda.",
                        ),
                        "puntos": [
                            "La miomectomía laparoscópica ofrece menor sangrado, estancia breve y recuperación más rápida frente a la laparotomía cuando el tamaño, el número y la ubicación permiten sutura segura (habitualmente miomas menores de 8 a 10 centímetros y hasta tres o cuatro lesiones mayores). En miomas múltiples masivos o muy profundos debe valorarse la destreza en sutura intracorpórea frente a abordaje híbrido. En comparación con la laparotomía clásica, el abordaje laparoscópico también disminuye la fiebre postoperatoria, la formación de adherencias pélvicas extensas y el requerimiento de analgésicos opioides durante los primeros días de recuperación.",
                            "La resonancia magnética pélvica define con precisión la relación del mioma con el endometrio y los ostia tubáricos, distingue adenomiosis focal y ayuda a sospechar características atípicas (necrosis central, márgenes irregulares o alta señal difusa) antes de planear cualquier extracción fragmentada. La paciente debe recibir optimización previa de hemoglobina y consentimiento sobre posible conversión y riesgo obstétrico. Cuando se planea cirugía en mujeres con anemia ferropénica moderada, el uso transitorio de hierro intravenoso o análogos de hormona liberadora de gonadotropinas durante dos a tres meses reduce el volumen tumoral y corrige la reserva eritrocitaria antes de entrar a quirófano.",
                            "La vasopresina diluida (por ejemplo, 20 unidades en 100 a 200 mililitros de solución salina fisiológica) se infiltra en el plano subseroso y miometrial que rodea el mioma, previa aspiración para evitar inyección intravascular directa. Es imperativo notificar siempre a anestesia antes de inyectar, dado el riesgo de bradicardia refleja, hipertensión grave, espasmo coronario o edema pulmonar agudo. Se recomienda administrar la dosis mínima efectiva posible, habitualmente evitando exceder cuatro a seis unidades totales en pacientes de riesgo cardiovascular y esperando unos segundos para constatar el blanqueamiento seroso antes de incidir.",
                            "En lugares sin disponibilidad de vasopresina o con contraindicación cardiovascular se emplea ácido tranexámico intravenoso, misoprostol rectal preoperatorio o torniquete mecánico cervical temporal. La oclusión temporal de las arterias uterinas con clips vasculares laparoscópicos reduce el sangrado en miomas grandes sin exponer a efectos adrenérgicos sistémicos. Independientemente del agente elegido, el equipo debe contar con hemoderivados cruzados y monitorización hemodinámica continua.",
                        ],
                    },
                    {
                        "titulo": "Incisión uterina, enucleación de la pseudocápsula y sutura multicapa",
                        "rotulos": [
                            "Orientación anatómica de la incisión",
                            "Respeto a la pseudocápsula fibrovascular",
                            "Sutura miometrial en dos o tres planos",
                            "Morcelación contenida y prevención adherencial",
                        ],
                        "puntos": [
                            "La incisión uterina longitudinal o diagonal anterior o posterior facilita la sutura intracorpórea en sentido ergonómico según los puertos laterales. Se intenta abordar múltiples miomas adyacentes a través de una sola incisión para disminuir el área cicatricial y las adherencias, evitando siempre el ingreso innecesario a la cavidad endometrial. En miomas posteriores profundos resulta muy práctico emplear puertos ipsilaterales bien separados para mantener un ángulo de sutura cómodo sin tensionar los vasos uterinos.",
                            "Al profundizar la incisión se busca el plano brillante blanquecino de la pseudocápsula fibrovascular que rodea al mioma. Traccionar firmemente el nódulo con tenáculo laparoscópico mientras se diseca romo o con energía ultrasónica mínima preserva los vasos y fibras neuropéptidas miometriales esenciales para una cicatrización elástica. Si durante la enucleación se abre accidentalmente la cavidad endometrial, se identifica con claridad la mucosa y se cierra por separado con sutura absorbible fina extramucosa para disminuir el riesgo de adherencias intrauterinas o fístulas cicatriciales.",
                            "El cierre debe obliterar por completo los espacios muertos profundos en dos o tres capas con poliglactina 910 o sutura barbada absorbible 0 o 2-0, iniciando en el vértice basal del lecho para evitar hematomas intramiometriales. La serosa se afronta en plano continuo imbricado o subseroso para reducir superficie cruenta, y la coagulación en el lecho se restringe al mínimo para no debilitar la cicatriz ante un futuro embarazo. Es aconsejable recomendar un intervalo mínimo de tres a seis meses antes de buscar gestación para permitir la maduración colágena completa de la cicatriz miometrial.",
                            "Una vez enucleado el mioma se coloca de inmediato en un marcador seguro o hilo guía para no perder piezas pequeñas en el abdomen superior. La extracción se efectúa mediante morcelación eléctrica contenida dentro de bolsa aprobada (FDA 2020) o minilaparotomía umbilical protegida, seguida de lavado exhaustivo y barreras antiadherentes seleccionadas si aplica. La inspección final del lecho y del fondo de saco con presión reducida descarta hemorragia venosa persistente.",
                        ],
                    },
                    {
                        "titulo": "Evaluación integral y principios de la endometriosis infiltrante profunda",
                        "rotulos": [
                            "Definición y fenotipos de compromiso",
                            "Estadificación anatómica preoperatoria",
                            "Enfoque multidisciplinario de referencia",
                            "Preservación de la fertilidad y dolor",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Preparación quirúrgica estéril avanzada y trabajo en equipo coordinado para resecciones prolongadas de endometriosis profunda con potencial participación intestinal o urológica.",
                        ),
                        "puntos": [
                            "La endometriosis infiltrante profunda se define por lesiones que penetran más de cinco milímetros bajo la superficie peritoneal, afectando ligamentos uterosacros, tabique rectovaginal, recto-sigmoides, vejiga o uréter. Clínicamente produce dismenorrea progresiva, dispareunia profunda, disquecia cíclica, rectorragia catamenial o hidronefrosis silenciosa que exige descarte dirigido. A menudo se asocia a adenomiosis difusa coexistente, motivo por el cual el interrogatorio preoperatorio debe aclarar si el dolor predominante proviene del foco infiltrante o del útero para ajustar realistamente las expectativas de alivio quirúrgico.",
                            "La guía europea ESGE, ESHRE y WES (2020) y la guía ESHRE (2022) recomiendan mapear todas las lesiones mediante ecografía transvaginal avanzada y resonancia magnética pélvica empleando la clasificación Enzian además de la rASRM. Evaluar el tamaño de los nódulos, la distancia al margen anal, la multifocalidad intestinal y la dilatación pielocalicial permite planear consentimiento e instrumental desde el inicio. Cuando la ecografía transvaginal se complementa con preparación intestinal leve, aumenta notablemente la sensibilidad para detectar infiltración de la capa muscular propia del recto.",
                            "Los casos con compromiso intestinal, estenosis ureteral o vejiga infiltrada deben concentrarse en centros acreditados (modelo BSGE) con equipo multidisciplinario que integre ginecología laparoscópica, coloproctología y urología. Operar sin planeación ni consentimiento específico suele conducir a cirugías incompletas, recidiva precoz y mayor morbilidad acumulada. En particular, debe discutirse siempre con la paciente la posibilidad de ostomía protectora transitoria en resecciones ultrabajas.",
                            "En mujeres con deseo reproductivo activo, la decisión entre cirugía y reproducción asistida individualiza la reserva ovárica (hormona antimülleriana), la severidad del dolor y la permeabilidad tubárica. La escisión completa de nódulos sintomáticos mejora dolor y calidad de vida, aunque debe equilibrarse contra el riesgo de reserva ovárica comprometida y complicaciones digestivas o urinarias. No se recomienda retrasar innecesariamente técnicas de reproducción asistida tras cirugías repetidas cuando la edad materna o la baja reserva comprometen la ventana fértil.",
                        ],
                    },
                    {
                        "titulo": "Ureterólisis retroperitoneal laparoscópica y compromiso urológico",
                        "rotulos": [
                            "Endometriosis ureteral extrínseca e intrínseca",
                            "Disección craneocaudal segura",
                            "Vejiga infiltrada y cistectomía parcial",
                            "Criterios para reimplante ureteral",
                        ],
                        "puntos": [
                            "La afectación ureteral suele ser silenciosa y se localiza principalmente en el tercio distal cerca del ligamento uterosacro o del cruce uterino. Puede ser extrínseca (compresión por fibrosis externa, la más frecuente) o intrínseca (invasión de la muscularis y mucosa), por lo que resulta indispensable contar con estudio renal de imagen y función creatinina antes de intervenir.",
                            "La ureterólisis se inicia siempre en retroperitoneo sano a nivel del estrecho pélvico superior, abriendo el peritoneo medial al infundibulopélvico y descendiendo de forma craneocaudal hacia la zona fibrótica. Se emplea disección roma y tijera fría evitando energía térmica lateral para respetar la delgada vascularización longitudinal de la adventicia ureteral. Liberar el uréter preservando su mesouréter disminuye de manera drástica el riesgo de fístula ureterovaginal tardía por necrosis isquémica.",
                            "En presencia de estenosis significativa o desvascularización segmentaria se coloca un catéter doble J temporal; si existe invasión intrínseca que impide liberar la luz o produce hidronefrosis grave, urología realiza ureteroneocistostomía con fijación vesical (psoas hitch) o resección segmentaria con anastomosis término-terminal. Tras cualquier intervención ureteral extensa se mantiene seguimiento con ecografía renal seriada y función creatinina durante los primeros meses para confirmar la resolución definitiva de la obstrucción.",
                            "Los nódulos vesicales de espesor completo ubicados en la cúpula o pared posterior se tratan con cistectomía parcial laparoscópica delimitando márgenes libres e identificando ambos meatos ureterales con catéteres si la lesión se aproxima al trígono. La vejiga se repara en una o dos capas herméticas con prueba azul de metileno y sonda Foley de drenaje continuo por siete a catorce días.",
                        ],
                    },
                    {
                        "titulo": "Cirugía del nódulo rectovaginal e intestinal: técnicas graduadas",
                        "rotulos": [
                            "Desarrollo del espacio rectovaginal",
                            "Rasurado rectal (shaving)",
                            "Resección discoide (full-thickness)",
                            "Resección segmentaria colorrectal",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Cuidado perioperatorio avanzado en resecciones pélvicas complejas: optimización hemodinámica, analgesia multimodal, tromboprofilaxis y vigilancia temprana de fugas o isquemia.",
                        ),
                        "puntos": [
                            "Para liberar el fondo de saco de Douglas obliterado se disecan primero ambos espacios pararrectales mediales (de Okabayashi) desde lateral sano hacia el plano central entre el recto y el cérvix. Emplear manipulador uterino y sonda rectal permite distinguir en tiempo real el límite muscular digestivo y evitar aperturas inadvertidas.",
                            "El rasurado rectal (shaving) está indicado en nódulos superficiales que no invaden profundamente la muscularis intestinal ni estenosan la luz; consiste en afeitar el nódulo fibroso sobre la serosa y capa muscular longitudinal con tijera fría. Conserva la integridad rectal y reduce fístulas, aunque requiere prueba neumática transrectal de estanqueidad al finalizar. Si al completar el shaving se advierte adelgazamiento focal excesivo de la muscularis propia, debe reforzarse inmediatamente con puntos seromusculares absorbibles transversales.",
                            "La resección discoide o de espesor completo se reserva para lesiones únicas anteriores generalmente menores de tres centímetros que comprometen la muscularis profunda sin abarcar más de un tercio a la mitad de la circunferencia. Se efectúa mediante engrapadora circular transanal o cierre laparoscópico transversal en dos planos para evitar estenosis luminal.",
                            "La resección segmentaria con anastomosis término-terminal se indica en nódulos mayores de tres centímetros, lesiones multifocales, afectación circunferencial mayor al 50 por ciento o estenosis sintomática. Cuando la sutura digestiva coincide con una colpotomía amplia, se interpone un colgajo de epiplón o se valora ileostomía de protección temporal según altura de la anastomosis para mitigar la fístula rectovaginal. Las anastomosis situadas a menos de cinco a seis centímetros del margen anal conllevan el mayor riesgo relativo de dehiscencia.",
                        ],
                    },
                    {
                        "titulo": "Preservación nerviosa (nerve-sparing) y manejo postoperatorio integral",
                        "rotulos": [
                            "Anatomía del plexo hipogástrico inferior",
                            "Consecuencias de lesión autonómica",
                            "Vigilancia digestiva y urinaria",
                            "Supresión hormonal anti-recidiva",
                        ],
                        "puntos": [
                            "El nervio hipogástrico desciende lateralmente al recto en la lámina de Okabayashi y converge con las fibras esplácnicas pélvicas para formar el plexo hipogástrico inferior en la cara lateral de los ligamentos uterosacros y el parametrio profundo. Al resecar nódulos posteriores conviene separar lateralmente esa fascia neuronal antes de aplicar corte.",
                            "La sección bilateral del plexo hipogástrico inferior provoca vejiga neurogénica hipotónica con retención urinaria prolongada, requerimiento de autosondeo vesical intermitente, disfunción defecatoria y alteraciones de la lubricación vaginal. Por ello, si la enfermedad es bilateral asimétrica, se busca preservar intactas las fibras en al menos uno de los lados.",
                            "En el postoperatorio inmediato de cirugía profunda se evalúa el residuo posmiccional antes de retirar la vigilancia vesical, se inicia vía oral progresiva según protocolos de recuperación mejorada y se vigilan signos tempranos de fuga anastomótica o lesión urinaria (fiebre, taquicardia, elevación súbita de proteína C reactiva). Una fístula rectovaginal exige diagnóstico oportuno y derivación temprana. Un residuo mayor de 100 a 150 mililitros en mediciones repetidas indica iniciar entrenamiento vesical y cateterismo limpio intermitente para evitar sobredistensión vesical irreversible.",
                            "En pacientes sin búsqueda inmediata de embarazo se recomienda supresión hormonal postoperatoria (progestágenos continuos, dispositivo liberador de levonorgestrel o anticonceptivos combinados continuos) para reducir de forma sustancial la recurrencia del dolor y de los endometriomas. Los progestágenos orales como dienogest o noretindrona resultan útiles cuando existen contraindicaciones a los estrógenos o se requiere supresión sostenida sin riesgo trombótico adicional.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección técnica en endometriosis intestinal profunda",
                    "columnas": ["Técnica quirúrgica", "Indicación principal", "Ventaja clave", "Riesgo relevante"],
                    "filas": [
                        ["Rasurado (shaving)", "Infiltración superficial sin estenosis", "Menor riesgo de fuga y estenosis", "Recidiva si queda tejido profundo"],
                        ["Resección discoide", "Nódulo único <3 cm en pared anterior", "Preserva rectosigmoides nativo", "Estenosis si se reseca >50 % circunf."],
                        ["Resección segmentaria", "Lesión >3 cm, multifocal o estenosis", "Escisión completa de márgenes", "Fístula rectovaginal y fuga anastom."],
                        ["Preservación nerviosa", "Parametrio y ligamentos uterosacros", "Previene retención urinaria crónica", "Disección técnica compleja en fibrosis"],
                    ],
                },
                "banderas_rojas": [
                    "Taquicardia, hipertensión severa, arritmia o desaturación justo después de infiltrar vasopresina intramiometrial: suspender estímulo quirúrgico y descartar inyección intravascular o edema pulmonar.",
                    "Dismenorrea profunda con dolor lumbar o hallazgo ecográfico de hidronefrosis en endometriosis: urgencia por posible estenosis ureteral silenciosa con daño renal progresivo.",
                    "Fiebre, taquicardia persistente, salida de gas o heces por vagina o elevación rápida de proteína C reactiva tras cirugía rectovaginal: sospechar fuga anastomótica o fístula rectovaginal.",
                    "Residuo posmiccional elevado o incapacidad para vaciar la vejiga tras resección bilateral uterosacra: lesión del plexo hipogástrico inferior con vejiga hipotónica.",
                    "Cierre miometrial incompleto con espacio muerto o exceso de electrocoagulación en el lecho de miomectomía: predispone a hematoma intramiometrial y rotura uterina obstétrica.",
                    "Sospecha de leiomiosarcoma o atipia en resonancia magnética previa a miomectomía: prohíbe cualquier forma de fragmentación eléctrica no contenida.",
                ],
                "perlas": [
                    "Respetar la pseudocápsula fibrovascular del mioma disminuye la pérdida sanguínea y conserva mediadores necesarios para la cicatrización miometrial funcional.",
                    "Notificar siempre al anestesiólogo antes de administrar vasopresina diluida evita interpretar erróneamente una crisis hipertensiva aguda o edema pulmonar intraoperatorio.",
                    "La ureterólisis siempre se inicia en tejido retroperitoneal sano arriba del nódulo y avanza en sentido craneocaudal; nunca se entra a ciegas en el epicentro fibrótico.",
                    "La prueba de estanqueidad neumática transrectal al terminar cualquier disección sobre el recto detecta defectos seromusculares o mucosos antes de cerrar.",
                    "Si una sutura colorrectal coincide con una colpotomía abierta durante escisión rectovaginal, interponer epiplón o proteger la anastomosis reduce el riesgo de fístula.",
                    "Después de una escisión exitosa de endometriosis profunda sin deseo gestacional inmediato, la supresión hormonal continua disminuye marcadamente la recurrencia.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema combinamos dos pilares de la preservación anatómica y reproductiva: la miomectomía laparoscópica y la cirugía de endometriosis infiltrante profunda. En ambos escenarios la calidad del cierre y el respeto a los planos definen el futuro de la paciente.",
                "puentes": [
                    "Una miomectomía segura empieza en el gabinete con resonancia magnética y en quirófano con hemostasia farmacológica coordinada junto con anestesia.",
                    "Durante la enucleación, seguir la pseudocápsula y reconstruir en varias capas sin espacios muertos protege el útero frente al embarazo futuro.",
                    "Al pasar a la endometriosis profunda, el éxito exige estadificar antes de entrar y reunir al equipo multidisciplinario correcto.",
                    "Cuando la fibrosis abraza el uréter, abrir retroperitoneo sano desde arriba permite liberarlo sin comprometer su delicada irrigación.",
                    "En el nódulo rectovaginal, el shaving, la resección discoide o la segmentaria se escogen según profundidad, tamaño y multifocalidad, no por improvisación.",
                    "Preservar el plexo hipogástrico inferior e indicar supresión hormonal postoperatoria consolidan el alivio del dolor sin secuelas urinarias.",
                ],
                "cierre": "Llévate estas reglas: avisa siempre antes de inyectar vasopresina, sutura el miometrio en planos sin quemarlo de más, empieza la ureterólisis en territorio sano y planifica en equipo cualquier nódulo rectal.",
            },
            "tarjetas": [
                card(
                    "¿Qué plano anatómico debe identificarse alrededor del mioma para enuclearlo con menor sangrado y mejor cicatrización?",
                    "La pseudocápsula fibrovascular, manteniendo tracción firme con disección roma o energía mínima sobre su borde blanquecino.",
                ),
                card(
                    "¿Qué precaución obligatoria debe cumplirse antes de infiltrar vasopresina diluida en una miomectomía laparoscópica?",
                    "Aspirar para descartar inyección intravascular y avisar al anestesiólogo por riesgo de hipertensión, bradicardia, espasmo coronario o edema pulmonar.",
                ),
                card(
                    "¿Por qué se limita al mínimo la electrocoagulación en el lecho miometrial durante la miomectomía laparoscópica?",
                    "Porque la necrosis térmica debilita el miometrio reparado y aumenta el riesgo de dehiscencia o rotura uterina en embarazos futuros.",
                ),
                card(
                    "¿Qué profundidad bajo la superficie peritoneal define anatómicamente a la endometriosis infiltrante profunda?",
                    "Una invasión superior a cinco milímetros bajo el peritoneo, afectando con frecuencia ligamentos uterosacros, tabique rectovaginal, intestino o uréter.",
                ),
                card(
                    "¿Qué sistema de clasificación complementa a rASRM para mapear nódulos profundos en resonancia magnética preoperatoria?",
                    "La clasificación Enzian, que describe localización y tamaño exactos en compartimentos anterior, medio, posterior y extragenital.",
                ),
                card(
                    "¿Desde qué punto y en qué dirección debe iniciarse una ureterólisis segura en endometriosis profunda?",
                    "Desde retroperitoneo sano a nivel del estrecho pélvico superior en sentido craneocaudal hacia la zona de fibrosis.",
                ),
                card(
                    "¿Qué maniobra intraoperatoria se indica al concluir la liberación rectal en endometriosis profunda para descartar perforación oculta?",
                    "La prueba neumática transrectal de estanqueidad con la pelvis inundada en solución salina observando burbujeo.",
                ),
                card(
                    "¿Cuándo suele preferirse la resección discoide frente al shaving en endometriosis intestinal?",
                    "Ante un nódulo único de la pared anterior generalmente menor de tres centímetros que invade la muscularis profunda sin afectar >50 % de la circunferencia.",
                ),
                card(
                    "¿Qué hallazgos intestinales favorecen una resección segmentaria con anastomosis término-terminal sobre una discoide?",
                    "Lesiones mayores de tres centímetros, enfermedad multifocal, afectación mayor al 50 % de la circunferencia o estenosis sintomática.",
                ),
                card(
                    "¿Qué secuela clínica causa la lesión bilateral del plexo hipogástrico inferior al resecar ligamentos uterosacros profundos?",
                    "Vejiga neurogénica hipotónica con retención urinaria prolongada, disfunción defecatoria y disminución de la lubricación.",
                ),
                card(
                    "¿Qué factor intraoperatorio aumenta el riesgo de fístula rectovaginal tras resección intestinal por endometriosis?",
                    "La coincidencia de una sutura digestiva adyacente a una colpotomía amplia sin interposición de epiplón o derivación protectora.",
                ),
                card(
                    "¿Qué medida postoperatoria se recomienda en pacientes sin deseo inmediato de embarazo tras escisión de endometriosis profunda?",
                    "Supresión hormonal continua (progestágenos, dispositivo liberador de levonorgestrel o anticonceptivos continuos) para prevenir recurrencia.",
                ),
            ],
            "preguntas": [
                preg(
                    1,
                    "Mujer de 31 años sometida a miomectomía laparoscópica por mioma intramural de 7 cm. Dos minutos después de la infiltración miometrial de vasopresina diluida desarrolla bradicardia de 38 lpm, presión arterial de 205/120 mmHg y caída de saturación. ¿Cuál es la causa más probable?",
                    [
                        ("Efecto sistémico o inyección intravascular accidental de vasopresina", True, "La vasopresina causa vasoconstricción coronaria y sistémica intensa con hipertensión refleja, bradicardia y posible edema pulmonar agudo."),
                        ("Reacción anafiláctica clásica mediada por inmunoglobulina E al dióxido de carbono", False, "El CO2 no induce anafilaxia IgE y la clínica típica sería hipotensión con broncoespasmo, no hipertensión extrema."),
                        ("Embolia gaseosa venosa masiva con colapso de cavidades derechas", False, "La embolia gaseosa produce hipotensión aguda y caída brusca del CO2 espirado, no hipertensión severa."),
                        ("Hemorragia retroperitoneal oculta por lesión de la aorta abdominal", False, "Un sangrado arterial masivo causa taquicardia e hipotensión, opuesto al perfil hipertensivo bradicárdico."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la mejor estrategia técnica para cerrar el lecho de una miomectomía intramural profunda de 6 cm en una mujer que desea embarazo a corto plazo?",
                    [
                        ("Cierre miometrial en dos o tres planos sin espacios muertos usando sutura absorbible y evitando coagulación extensa en el lecho", True, "La reconstrucción multicapa sin necrosis térmica reduce hematomas intramiometriales y optimiza la resistencia cicatricial gestacional."),
                        ("Coagular ampliamente todo el lecho con monopolar y cerrar únicamente la serosa con un plano continuo", False, "Dejar espacio muerto y quemar el miometrio favorece hematomas y rotura uterina en embarazos futuros."),
                        ("Dejar abierto el lecho miometrial colocando celulosa oxidada para evitar isquemia por suturas", False, "No reconstruir la pared muscular provoca sangrado postoperatorio grave y dehiscencia parietal."),
                        ("Utilizar exclusivamente sutura no absorbible trenzada atravesando la cavidad endometrial", False, "La sutura intracavitaria no absorbible induce reacción a cuerpo extraño, adherencias y sangrado crónico."),
                    ],
                ),
                preg(
                    3,
                    "Paciente de 34 años con dismenorrea severa e hidronefrosis izquierda leve en ultrasonido renal secundaria a nódulo endometriósico en ligamento uterosacro izquierdo. ¿Qué estrategia quirúrgica inicial es la más segura?",
                    [
                        ("Iniciar ureterólisis en retroperitoneo sano a nivel de los vasos ilíacos y descender en sentido craneocaudal respetando la adventicia", True, "Entrar en tejido sano superior permite identificar el plano correcto y evitar desvascularizar o lesionar el uréter atrapado."),
                        ("Cortar directamente el centro del nódulo uterosacro con energía monopolar hasta liberar el uréter", False, "El epicentro fibrótico pierde planos y somete al uréter a corte accidental y quemadura térmica lateral."),
                        ("Omitir la cirugía e indicar únicamente analgésicos antiinflamatorios por un año", False, "La hidronefrosis por obstrucción ureteral crónica conlleva pérdida irreversible de función renal si no se resuelve."),
                        ("Realizar ooforectomía izquierda aislada sin explorar el retroperitoneo ni el uréter", False, "Retirar el ovario no libera la obstrucción fibrótica ureteral ya establecida."),
                    ],
                ),
                preg(
                    4,
                    "En una mujer con disquecia severa y rectorragia catamenial, la resonancia magnética muestra un nódulo rectal único anterior de 4.2 cm que invade hasta la submucosa y reduce el calibre luminal al 45 %. ¿Qué técnica intestinal está mejor indicada en conjunto con coloproctología?",
                    [
                        ("Resección segmentaria colorrectal con anastomosis término-terminal", True, "Los nódulos mayores de 3 cm con invasión profunda y estenosis luminal suelen exceder la seguridad del shaving y de la resección discoide."),
                        ("Afeitado superficial simple dejando la porción submucosa intacta", False, "Dejar enfermedad profunda sintomática produce altísima tasa de recidiva y persistencia de la estenosis."),
                        ("Ablación superficial con plasma de argón sobre la mucosa intestinal desde el abdomen", False, "Aplicar energía directa a través de la pared intestinal provoca perforación térmica y peritonitis fecal."),
                        ("Resección en cuña vaginal sin tocar ni informar al equipo de coloproctología", False, "La enfermedad obstructiva intestinal requiere manejo multidisciplinario planificado."),
                    ],
                ),
                preg(
                    5,
                    "Durante una escisión bilateral extensa de nódulos en ambos ligamentos uterosacros y parametrios profundos, ¿qué estructura nerviosa debe preservarse para prevenir vejiga neurogénica hipotónica postoperatoria?",
                    [
                        ("El plexo hipogástrico inferior ubicado lateral a la lámina medial del espacio de Okabayashi", True, "La sección bilateral del plexo hipogástrico inferior interrumpe las vías autónomas vesicales ocasionando retención urinaria prolongada."),
                        ("El nervio obturador a lo largo del borde superior de la arteria ilíaca externa", False, "El nervio obturador es somático (aducción del muslo); su daño produce déficit motor de la pierna, no atonía vesical."),
                        ("El nervio genitofemoral sobre la cara anterior del músculo psoas mayor", False, "El genitofemoral inerva sensibilidad inguinal y labial sin controlar el vaciamiento vesical."),
                        ("El nervio frénico mediante disminución del neumoperitoneo", False, "El frénico explica la omalgia refleja postoperatoria, no la retención urinaria por disección parametrial."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente operada de resección segmentaria por endometriosis rectovaginal presenta al quinto día postoperatorio fiebre de 38.6 °C, taquicardia de 116 lpm y proteína C reactiva en ascenso acelerado. ¿Cuál es la conducta inmediata?",
                    [
                        ("Sospechar fuga anastomótica o perforación intestinal y solicitar de urgencia tomografía contrastada con evaluación quirúrgica", True, "En el postoperatorio de resección intestinal, la taquicardia persistente y la fiebre obligan a descartar dehiscencia anastomótica de forma inmediata."),
                        ("Administrar antipirético y alta hospitalaria asumiendo respuesta inflamatoria normal", False, "Minimizar signos tempranos de sepsis pélvica incrementa drásticamente la mortalidad por peritonitis."),
                        ("Colocar sonda vaginal y esperar siete días para ver si remite espontáneamente la fiebre", False, "El retraso diagnóstico agrava el choque séptico y dificulta una reparación oportuna."),
                        ("Iniciar supresión hormonal con progestágenos orales pensando en recidiva aguda de endometriosis", False, "La recidiva de endometriosis no provoca fiebre ni sepsis en el quinto día postoperatorio."),
                    ],
                ),
                preg(
                    7,
                    "En una nuligesta de 28 años con dolor severo y sin deseo gestacional durante los próximos tres años, se completa escisión laparoscópica satisfactoria de endometriosis profunda y un endometrioma. ¿Qué medida ha demostrado disminuir mejor la recurrencia sintomática?",
                    [
                        ("Iniciar terapia hormonal de supresión continua postoperatoria (progestágenos o dispositivo de levonorgestrel)", True, "Las guías ESHRE respaldan la supresión hormonal prolongada postoperatoria para reducir recurrencia de dolor y endometriomas."),
                        ("Indicar lavados peritoneales mensuales con solución salina hipertónica", False, "No existe evidencia ni indicación terapéutica para lavados peritoneales postoperatorios."),
                        ("Repetir laparoscopía diagnóstica cada seis meses de rutina aunque esté asintomática", False, "Las cirugías repetidas sin indicación aumentan adherencias y reducen innecesariamente la reserva ovárica."),
                        ("Mantener vigilancia expectante absoluta evitando cualquier tratamiento hormonal", False, "Sin supresión hormonal, la tasa de recidiva a 2–5 años tras cirugía es considerablemente más alta."),
                    ],
                ),
                preg(
                    8,
                    "Durante una miomectomía laparoscópica de un mioma de 8 cm en mujer de 39 años, ¿qué método de extracción respeta las recomendaciones FDA 2020 y reduce diseminación de tejido oculto?",
                    [
                        ("Morcelación eléctrica contenida dentro de bolsa aprobada o extracción protegida mediante minilaparotomía umbilical", True, "Ambos métodos impiden la dispersión peritoneal de miomatosis parasitaria o de un sarcoma uterino no sospechado."),
                        ("Morcelación eléctrica abierta estándar para ahorrar diez minutos de anestesia", False, "Está desaconsejada por riesgo de diseminación tumoral oculta y siembra benigna peritoneal."),
                        ("Fragmentación con bisturí monopolar dentro del abdomen y lavado con agua estéril", False, "No ofrece contención y favorece siembra peritoneal difusa."),
                        ("Dejar el mioma libre en el fondo de saco de Douglas esperando necrosis y reabsorción espontánea", False, "Un mioma libre desarrolla neovascularización parasitaria o necrosis séptica aguda."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Miomectomía y nódulo rectovaginal sintomático con hidronefrosis leve",
                "escenario": None,
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 32 años con dismenorrea severa, disquecia cíclica y deseo gestacional a futuro. La resonancia magnética documenta un mioma intramural posterior de 6 cm, un nódulo rectovaginal de 2.4 cm que invade parcialmente la muscularis anterior del recto y dilatación ureteral izquierda leve. ¿Cómo organizas el plan quirúrgico?",
                        "opciones": [
                            {
                                "t": "Coordinar equipo multidisciplinario con coloproctología y urología, obtener consentimiento para ureterólisis y resección intestinal graduada y optimizar hemoglobina",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Planificación óptima según ESGE/ESHRE/WES: cirugía completa en un solo acto con equipo preparado.",
                            },
                            {
                                "t": "Operar de inmediato solo el mioma dejando intactos el nódulo rectal y la hidronefrosis para un tercer tiempo indeterminado",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Ignorar la hidronefrosis progresiva pone en riesgo la función renal y condena a reintervenciones adherenciales más difíciles.",
                            },
                            {
                                "t": "Indicar histerectomía total con ooforectomía bilateral sin discutir alternativas conservadoras",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Descarta injustificadamente el deseo reproductivo en una paciente candidata a cirugía conservadora especializada.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano, tras inyectar vasopresina diluida previo aviso a anestesia, enucleas el mioma dentro de su pseudocápsula y cierras en tres planos sin coagular en exceso el lecho. Ahora debes abordar el nódulo en el ligamento uterosacro izquierdo adherido al uréter. ¿Dónde inicias la disección?",
                        "opciones": [
                            {
                                "t": "Abrir retroperitoneo sano a nivel del estrecho pélvico superior e ir liberando el uréter en sentido craneocaudal con mínima energía térmica",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Correcto. Comenzar en plano sano protege la adventicia ureteral y evita perforaciones térmicas.",
                            },
                            {
                                "t": "Incidir transversalmente con energía monopolar el centro de la fibrosis para separar el uréter rápidamente",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Entrar en el centro fibrótico con monopolar conlleva altísimo riesgo de lesión mecánica o térmica del uréter.",
                            },
                            {
                                "t": "Dejar el uréter envuelto en el nódulo fibroso y coagular la superficie peritoneal con coagulación spray",
                                "ok": False,
                                "ir": "n2",
                                "fb": "No resuelve la obstrucción ureteral y la coagulación profunda aumenta el daño térmico oculto.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Con ambos uréteres liberados y el espacio de Okabayashi preservando las fibras hipogástricas, coloproctología y tú deciden resecar el nódulo único anterior de 2.4 cm mediante técnica discoide cerrada transversalmente en dos planos. ¿Qué verificación realizas antes de concluir la cirugía?",
                        "opciones": [
                            {
                                "t": "Prueba neumática transrectal de estanqueidad bajo irrigación, extracción del mioma en bolsa aprobada y vigilancia de residuo posmiccional postoperatorio",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente cierre de seguridad digestiva, oncológica y neurourológica.",
                            },
                            {
                                "t": "Retirar puertos de inmediato sin probar la sutura rectal y morcelar el mioma sin bolsa para acortar la anestesia",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Omitir la prueba neumática deja pasar microfugas y morcelar sin bolsa vulnera FDA 2020.",
                            },
                            {
                                "t": "Dejar un drenaje de succión de alta presión apoyado directamente sobre la sutura rectal durante tres semanas",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Los drenajes con succión intensa sobre una anastomosis aumentan la erosión y el riesgo de fístula.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste con éxito un caso complejo de miomectomía laparoscópica y endometriosis profunda: planeación multidisciplinaria, hemostasia segura con vasopresina, sutura multicapa, ureterólisis craneocaudal, preservación nerviosa y prueba de estanqueidad rectal.",
                    },
                },
            },
            "guias": [
                {
                    "nombre": "ESGE / ESHRE / WES Working Group — Recommendations for the surgical treatment of endometriosis. Part 2: deep endometriosis",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32064361/",
                },
                {
                    "nombre": "ESHRE Guideline: Endometriosis",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/35350465/",
                },
                {
                    "nombre": "BSGE Endometriosis Centres Cohort Study — Laparoscopic excision of deep rectovaginal endometriosis",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/29632080/",
                },
                {
                    "nombre": "AAGL Practice Report: Morcellation during uterine tissue extraction",
                    "anio": 2014,
                    "url": "https://doi.org/10.1016/j.jmig.2014.05.010",
                },
                {
                    "nombre": "ACOG Committee Opinion No. 822 — Uterine Morcellation for Presumed Leiomyomas",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33595252/",
                },
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ------------------------------------------------------------------
        # TEMA 3: Histeroscopía operatoria avanzada
        # ------------------------------------------------------------------
        {
            "esquema": 1,
            "slug": "gyo-r3-b3-histeroscopia-operatoria-avanzada",
            "numero": 3,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Histeroscopía operatoria avanzada",
            "subtitulo": "Medios de distensión y límites de déficit hídrico AAGL, clasificación STEPW de Lasmar en miomas submucosos, pólipos, septoplastía histeroscópica guiada y adherenciolisis en síndrome de Asherman",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tablero operativo de histeroscopía quirúrgica avanzada: selección de medio isotónico frente a hipotónico con topes de déficit hídrico AAGL y BSGE/ESGE, puntuación STEPW de Lasmar para miomectomía, incisión de tabique uterino y adherenciolisis con tijera fría en síndrome de Asherman",
            "preguntaInicial": "Evalúas a una paciente de 35 años con sangrado abundante y mioma submucoso FIGO 1 de 3.8 centímetros localizado en pared lateral media, además de una segunda paciente con síndrome de Asherman postlegrado; ¿cómo aplicas la clasificación STEPW de Lasmar antes de entrar a quirófano, cuáles son los límites estrictos de déficit hídrico según AAGL y por qué evitas la energía térmica en adherenciolisis?",
            "resumen": {
                "intro": "La histeroscopía operatoria avanzada permite resolver con mínima morbilidad y preservación uterina patologías intracavitarias complejas como miomas submucosos, pólipos endometriales voluminosos, tabiques uterinos y síndrome de Asherman. Su seguridad depende tanto de la destreza visual como del dominio riguroso de los medios de distensión, los límites de déficit hídrico establecidos por AAGL y BSGE/ESGE, la selección preoperatoria mediante la escala STEPW de Lasmar y la elección racional entre energía bipolar, resectoscopía monopolar, morcelación intrauterina mecánica o tijera fría.",
                "secciones": [
                    {
                        "titulo": "Medios de distensión y límites estrictos de déficit hídrico AAGL",
                        "rotulos": [
                            "Solución isotónica frente a hipotónica",
                            "Límites AAGL en pacientes sanas",
                            "Ajuste en comorbilidad y edad avanzada",
                            "Control de presión y balance activo",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b3-svg-histeroscopia-lasmar",
                            "Resumen de seguridad en histeroscopía operatoria: límites de déficit hídrico AAGL/BSGE, puntuación STEPW de Lasmar, incisión de tabique y protocolo de Asherman.",
                        ),
                        "puntos": [
                            "El tipo de instrumento dicta el medio de distensión. La energía bipolar y los dispositivos mecánicos emplean solución isotónica con electrolitos (solución salina al 0.9 % o Ringer lactato), lo cual evita la hiponatremia dilucional hipotónica grave. En cambio, la resectoscopía monopolar requiere medios hipotónicos libres de electrolitos como glicina al 1.5 %, sorbitol al 3 % o manitol al 5 %, asociados a riesgo de encefalopatía hiponatrémica y edema cerebral. Por esta razón, la mayoría de los centros modernos han migrado a sistemas bipolares o mecánicos que ofrecen un perfil de seguridad electrolítica superior.",
                            "De acuerdo con el reporte práctico de la AAGL (2013) y la guía BSGE/ESGE (2016), en pacientes sanas en edad reproductiva el límite máximo de déficit hídrico es de 1,000 mililitros para medios hipotónicos libres de electrolitos y de 2,500 mililitros para soluciones isotónicas. En caso de emplear solución salina al 0.9 % debe contabilizarse además la posibilidad de sobrecarga intravascular y edema agudo pulmonar aunque el sodio permanezca normal. Conviene registrar formalmente el balance cada diez a quince minutos en voz alta entre enfermería, anestesia y cirujano.",
                            "En mujeres adultas mayores, con cardiopatía, insuficiencia renal crónica o baja reserva fisiológica, el tope máximo de déficit hídrico debe reducirse de forma estricta a 750–1,000 mililitros (independientemente de que el medio sea hipotónico o isotónico). Al alcanzar 500 a 750 mililitros con glicina o 1,500 a 2,000 mililitros con salina en pacientes sanas, se emite una alerta obligatoria al anestesiólogo. Esta advertencia temprana permite decidir entre acelerar con seguridad los últimos cortes o detener la cirugía de forma ordenada.",
                            "Debe utilizarse la presión intrauterina más baja capaz de mantener buena visión (habitualmente 70 a 100 milímetros de mercurio o por debajo de la presión arterial media) con un sistema automatizado de bomba y recolección cerrada calibrada. El conteo manual en baldes con bolsas de tres litros subestima hasta 300 mililitros por derrame y aumenta accidentes por intravasación. Además, debe limitarse la apertura repetida de vasos miometriales grandes a presiones altas para no disparar la absorción venosa.",
                        ],
                    },
                    {
                        "titulo": "Clasificación de miomas submucosos: FIGO y sistema STEPW de Lasmar",
                        "rotulos": [
                            "Limitación de la escala FIGO/ESGE",
                            "Cinco variables del acrónimo STEPW",
                            "Interpretación de grupos I, II y III",
                            "Preparación preoperatoria y vasopresina",
                        ],
                        "puntos": [
                            "La clasificación FIGO/ESGE describe únicamente la penetración intramural (tipo 0 pediculado, tipo 1 con menos del 50 % intramural y tipo 2 con 50 % o más intramural). Sin embargo, un mioma de 4 centímetros tipo 1 en el fondo con base ancha implica un riesgo quirúrgico mucho mayor que uno de 1.5 centímetros en el tercio inferior.",
                            "La clasificación STEPW (desarrollada por Lasmar y colaboradores) asigna cero, uno o dos puntos a cinco variables: Tamaño (<=2 cm, 2.1–5 cm, >5 cm), Topografía (inferior, medio, superior), Extensión de la base (<=1/3, >1/3–2/3, >2/3), Penetración (tipo 0, tipo 1, tipo 2) y pared lateral (W, suma un punto adicional si asienta en pared lateral). El puntaje global oscila entre cero y nueve.",
                            "El grupo I (0 a 4 puntos) predice histeroscopía de baja complejidad con alta resección en un tiempo. El grupo II (5 a 6 puntos) corresponde a cirugía compleja que debe advertir probabilidad de procedimiento en dos tiempos y requiere cirujano experimentado. El grupo III (7 a 9 puntos) sugiere evitar la vía histeroscópica exclusiva y preferir una alternativa laparoscópica o combinada. La validación multicéntrica de Lasmar confirmó mayor correlación con resección completa y menor déficit hídrico que la escala europea clásica.",
                            "La maduración cervical selectiva con misoprostol (o preparación hormonal endometrial transitoria) mejora el paso del resectoscopio en nulíparas o posmenopáusicas, aunque no debe sobrepasarse para evitar desgarro cervical ni pérdida de sello. En miomas con componente intramural profundo, la vasopresina diluida intracervical puede reducir el sangrado y la absorción de líquido. Al igual que en la vía laparoscópica, debe informarse previamente al anestesiólogo antes de infiltrar vasopresina por su potencial repercusión hemodinámica.",
                        ],
                    },
                    {
                        "titulo": "Técnica de resectoscopía miomatosa y resección de pólipos",
                        "rotulos": [
                            "Técnica slicing hacia el cirujano",
                            "Hidromasaje y preservación de pseudocápsula",
                            "Resección en dos tiempos planificada",
                            "Pólipos y morcelador intrauterino mecánico",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Apoyo ecográfico transabdominal intraoperatorio en miomas tipo 2 y tabiques complejos para vigilar continuamente el grosor miometrial residual hasta la serosa.",
                        ),
                        "puntos": [
                            "En la miomectomía con resectoscopio bipolar se ejecuta la técnica de rebanado (slicing) activando el asa siempre en retracción hacia el cirujano bajo visión directa y nunca avanzando el asa energizada hacia el fondo uterino. El corte se mantiene estrictamente dentro de la lesión blanca y nacarada hasta visualizar las fibras rosadas circulares de la pseudocápsula.",
                            "El uso de oscilaciones controladas de presión (hidromasaje) junto con estimulación uterotónica prudente o guía ecográfica transabdominal favorece que el componente intramural de los miomas tipo 1 y 2 protruya progresivamente hacia la cavidad. Cuando se aproxima un margen libre menor de cinco milímetros hacia la serosa se debe proceder con máxima cautela. Retirar periódicamente los fragmentos resecados mantiene campo panorámico claro y previene perforaciones inadvertidas por pérdida de orientación visual.",
                            "Detener el procedimiento de manera electiva al acercarse al límite de déficit hídrico o tras una hora de cirugía resulta una decisión de madurez, no un fracaso. El lecho residual suele migrar hacia la cavidad y permite completar la resección en un segundo tiempo programado en seis a ocho semanas con mucho menor riesgo de perforación. Es indispensable enviar siempre el tejido resecado a estudio histopatológico para descartar leiomiosarcoma o atipia endometrial incidental.",
                            "Los pólipos endometriales benignos y los miomas pequeños tipo 0 o 1 se extraen con alta eficacia usando sistemas mecánicos de remoción de tejido (morceladores intrauterinos) o tijera fría bipolar en consultorio. Como los morceladores mecánicos no liberan energía térmica ni generan burbujas, acortan la curva de aprendizaje, reducen adherencias postoperatorias y preservan excelente material histológico.",
                        ],
                    },
                    {
                        "titulo": "Diagnóstico diferencial y septoplastía del tabique uterino (ASRM 2024)",
                        "rotulos": [
                            "Distinción crítica frente a útero bicorne",
                            "Criterios morfológicos actuales",
                            "Técnica de incisión septal guiada",
                            "Prevención de perforación y recidiva",
                        ],
                        "puntos": [
                            "Antes de incidir cualquier septo es obligatorio diferenciar un útero septado (contorno fundal externo liso o con indentación <1 centímetro) de un útero bicorne (hendidura fundal externa >1 centímetro). La ultrasonografía tridimensional o la resonancia magnética pélvica confirman el contorno externo y evitan una perforación masiva por incisión errónea del fondo. También debe evaluarse la existencia simultánea de tabique cervical o vaginal longitudinal durante la exploración física previa.",
                            "Según la clasificación de anomalías müllerianas de ASRM (MAC 2021) y la guía ASRM de tabique uterino (2024), el útero septado suele presentar indentación interna mayor de un centímetro y ángulo agudo (<90°). La metroplastía histeroscópica se orienta sobre todo en pacientes con pérdida gestacional recurrente o infertilidad tras asesoría informada individualizada.",
                            "El tabique fibroso es relativamente avascular; por ello se realiza una incisión medial paralela a la línea imaginaria que une ambos ostia tubáricos empleando tijera fría de cinco French o aguja bipolar fina, más que resecar tejido en cuña. La sección finaliza cuando la cámara panorámica observa ambos ostia en el mismo plano horizontal o cuando la ecografía confirma un grosor fundal residual seguro.",
                            "El margen mínimo de seguridad hacia la serosa fundal suele situarse en torno a 10 milímetros (sin sobrepasar el nivel de los ostia). El control con ultrasonido abdominal en vivo reemplaza en la mayoría de los casos la necesidad de laparoscopía concomitante y previene tanto la perforación como el debilitamiento gestacional del fondo uterino. No se recomienda la resección en cuña amplia ni el adelgazamiento excesivo del miometrio fundal por el riesgo futuro de rotura uterina durante la gestación.",
                        ],
                    },
                    {
                        "titulo": "Adherenciolisis en síndrome de Asherman y prevención de recurrencia",
                        "rotulos": [
                            "Etiología y fisiopatología cicatricial",
                            "Técnica exclusiva con tijera fría",
                            "Estrategias barrera y estrógenos",
                            "Segunda revisión histeroscópica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Vigilancia estrecha de sodio sérico, osmolalidad y balance de líquidos ante cualquier procedimiento histeroscópico prolongado con sospecha de intravasación.",
                        ),
                        "puntos": [
                            "El síndrome de Asherman surge habitualmente tras legrado uterino en un útero grávido o infectado (endometritis postaborto o posparto), donde el daño a la capa basal endometrial reemplaza el tejido regenerativo por puentes fibrosos. Cursa con hipomenorrea, amenorrea secundaria, infertilidad o pérdida gestacional recurrente.",
                            "La guía conjunta AAGL/ESGE (2017) establece la histeroscopía con disección mecánica mediante tijera fría sin energía térmica como el estándar de oro. El uso de asa monopolar o bipolar genera dispersión térmica hacia el endometrio basal residual sano, perpetuando la fibrosis y empeorando el pronóstico reproductivo. Asimismo, la técnica vaginoscópica sin espéculo ni tenáculo minimiza el trauma cervical y el dolor durante revisiones ambulatorias.",
                            "En casos graves o centrales se opera bajo guía ecográfica abdominal continua avanzando de inferior a superior para identificar la arquitectura anatómica y los ostia tubáricos. Tras la lisis completa se aplica una barrera antiadherente temporal (balón intrauterino anatómico o catéter Foley pediátrico sin látex por siete días, o gel de ácido hialurónico reticulado), combinada con estrogenoterapia oral secuencial (por ejemplo, estradiol 2 a 4 miligramos diarios por tres a cuatro semanas más progestágeno los últimos días). Cuando la paciente porta un catéter intrauterino temporal debe valorarse cobertura antibiótica profiláctica breve.",
                            "En adherencias moderadas a graves se programa una histeroscopía de segunda revisión temprana entre las dos y seis semanas siguientes para liberar adherencias nacientes aún laxas antes de que se fibrosen. Ningún dispositivo intrauterino con cobre debe usarse como barrera por su reacción inflamatoria contraproducente.",
                        ],
                    },
                    {
                        "titulo": "Sobrecarga hídrica, perforación y manejo agudo en sala",
                        "rotulos": [
                            "Vigilancia electrolítica ante alerta",
                            "Corrección de hiponatremia sintomática",
                            "Conducta según tipo de perforación",
                            "Hemostasia de sangrado refractario",
                        ],
                        "puntos": [
                            "Si el déficit de solución hipotónica se aproxima o alcanza los 1,000 mililitros, o si aparecen cambios neurológicos, náusea, agitación o bradicardia, se detiene inmediatamente la cirugía y se solicitan sodio sérico, potasio y osmolalidad. La sobrecarga con solución salina al 0.9 % se manifiesta más con estertores crepitantes, hipoxemia y aumento de presiones ventilatorias.",
                            "La hiponatremia aguda sintomática grave (frecuentemente sodio <125 mEq/L con convulsiones o alteración del estado de alerta) requiere bolo de solución salina hipertónica al 3 % (por ejemplo, 100 mililitros IV en 10 minutos, repetible bajo vigilancia estricta en terapia intensiva), restringiendo líquidos y añadiendo diurético de asa si existe edema pulmonar, evitando sobrecorrección excesiva mayor de 6 a 8 mEq/L en 24 horas una vez resuelta la emergencia. El control bioquímico seriado debe incluir potasio, magnesio y estado ácido-base para prevenir arritmias secundarias.",
                            "Ante una perforación mecánica simple con histerómetro, dilatador o tijera fría sin sangrado activo ni energía activada, basta suspender el procedimiento, observar signos vitales y biometría hemática y cubrir con antibiótico según riesgo. En cambio, toda perforación producida por asa energizada, morcelador o punta bipolar exige laparoscopía diagnóstica inmediata para descartar lesión intestinal, vesical o vascular oculta. Si durante la laparoscopía se confirma una perforación uterina pequeña sin daño visceral ni sangrado activo, puede reforzarse o mantenerse vigilancia estrecha documentando claramente el sitio para futuras gestaciones.",
                            "El sangrado endometrial abundante tras una miomectomía se controla inicialmente colocando un catéter Foley intrauterino inflado con 15 a 30 mililitros de solución salina por 12 a 24 horas, además de uterotónicos u ácido tranexámico intravenoso si no hay contraindicación. En presencia de hemorragia persistente que no cede al taponamiento deben descartarse desgarros cervicales profundos, perforación lateral hacia vasos uterinos o alteraciones de la coagulación antes de considerar embolización arterial selectiva.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Límites AAGL/BSGE-ESGE de déficit hídrico y puntajes STEPW",
                    "columnas": ["Parámetro operativo", "Categoría / Valor", "Límite o conducta", "Riesgo principal"],
                    "filas": [
                        ["Medio hipotónico libre electr.", "Glicina 1.5 %, sorbitol 3 %", "Máximo 1,000 mL en sana", "Hiponatremia aguda y edema cerebral"],
                        ["Medio isotónico con electr.", "Salina 0.9 % / Ringer lactato", "Máximo 2,500 mL en sana", "Sobrecarga y edema pulmonar"],
                        ["Comorbilidad / adulta mayor", "Cardiopatía, renal o frágil", "Bajar tope a 750–1,000 mL", "Descompensación hemodinámica rápida"],
                        ["STEPW (Lasmar) 0–9 pts", "I: 0–4 | II: 5–6 | III: 7–9", "I: 1 tpo | II: 2 tpos | III: lap.", "Resección incompleta o perforación"],
                    ],
                },
                "banderas_rojas": [
                    "Déficit hídrico de 1,000 mL con solución hipotónica o 2,500 mL con isotónica (o 750–1,000 mL en comorbilidad): suspender inmediatamente el procedimiento aunque el mioma siga incompleto.",
                    "Agitación, confusión, bradicardia, cefalea intensa o convulsión intraoperatoria con glicina o sorbitol: sospechar encefalopatía hiponatrémica aguda grave y administrar salina hipertónica al 3 %.",
                    "Perforación uterina ocasionada por resectoscopio energizado o morcelador intrauterino: prohibido observar en piso; realizar laparoscopía inmediata para descartar trauma intestinal o vascular.",
                    "Intento de incidir un supuesto tabique sin haber descartado antes útero bicorne por imagen tridimensional o resonancia: riesgo grave de perforación fundal masiva.",
                    "Uso de energía monopolar o bipolar para cortar sinequias de síndrome de Asherman: daña el endometrio basal residual y dispara la recidiva fibrosa.",
                    "Caída súbita de dióxido de carbono espirado y saturación durante dilatación o entrada con burbujas en manguera: protocolo inmediato de embolia gaseosa venosa.",
                ],
                "perlas": [
                    "El sistema STEPW de Lasmar supera a la escala FIGO porque incorpora tamaño, topografía, extensión de la base y pared lateral además de la penetración intramural.",
                    "En pacientes sanas los topes AAGL son 1,000 mL (hipotónico) y 2,500 mL (isotónico), pero la regla de oro de seguridad ante cualquier duda o comorbilidad es cortar en 750–1,000 mL.",
                    "En resectoscopía el asa se activa únicamente retrayéndola hacia el cirujano, jamás avanzando a ciegas hacia el fondo uterino.",
                    "En el síndrome de Asherman la tijera fría más barrera mecánica temporal, estrógenos y segunda revisión temprana superan por mucho a cualquier corte con energía térmica.",
                    "Un morcelador intrauterino mecánico evita energía térmica y reduce burbujas, resultando ideal para pólipos y miomas tipo 0 seleccionados.",
                    "No confundas seguridad electrolítica con ausencia de sobrecarga: la solución salina al 0.9 % previene la hiponatremia hipotónica, pero aún provoca edema agudo pulmonar si excede 2,500 mL.",
                ],
            },
            "guion": {
                "entrada": "Bienvenida y bienvenido al tercer tema: histeroscopía operatoria avanzada. Aquí el enemigo silencioso suele ser el exceso de líquido invisible en el monitor, por eso el liderazgo en sala empieza respetando cada mililitro de déficit hídrico.",
                "puentes": [
                    "Revisemos primero qué medio de distensión acompaña a cada energía y cuáles son los topes AAGL que nadie debe cruzar.",
                    "Antes de tocar un mioma submucoso, la puntuación STEPW de Lasmar nos dice si se resuelve en un tiempo, en dos o si no es histeroscópico.",
                    "En la técnica resectoscópica, retraer siempre el asa hacia nosotros y respetar el grosor residual fundal evita la perforación.",
                    "Al abordar un tabique uterino, confirmar primero el contorno externo normal separa una septoplastía segura de un desastre en un útero bicorne.",
                    "En el síndrome de Asherman, la regla es clara: tijera fría, cero energía térmica, barrera temporal, estrógenos y revisión temprana.",
                    "Cerramos con el manejo agudo de la sobrecarga hídrica, la perforación según haya energía o no y el taponamiento de sangrado.",
                ],
                "cierre": "Cuatro números grabados a fuego: 1,000 mL hipotónico, 2,500 mL isotónico, 750–1,000 mL en comorbilidad y STEPW mayor o igual a siete fuera de la vía histeroscópica exclusiva.",
            },
            "tarjetas": [
                card(
                    "Según AAGL y BSGE/ESGE, ¿cuál es el déficit hídrico máximo en una mujer sana con medio hipotónico libre de electrolitos (p. ej., glicina 1.5 %)?",
                    "1,000 mL; al alcanzarlo se debe suspender la histeroscopía y evaluar electrolitos séricos.",
                ),
                card(
                    "Según AAGL y BSGE/ESGE, ¿cuál es el déficit hídrico máximo en una mujer sana con solución isotónica (p. ej., salina al 0.9 %)?",
                    "2,500 mL; sobrepasar este límite eleva el riesgo de sobrecarga intravascular y edema agudo pulmonar.",
                ),
                card(
                    "En histeroscopía operatoria, ¿a qué rango debe bajarse el límite de déficit hídrico en adultas mayores o pacientes con cardiopatía o nefropatía?",
                    "A 750–1,000 mL independientemente del medio empleado, con vigilancia estrecha de la ventilación y electrolitos.",
                ),
                card(
                    "¿Qué cinco parámetros evalúa la clasificación STEPW de Lasmar para miomas submucosos?",
                    "Tamaño (Size), Topografía, Extensión de la base, Penetración miometrial y afectación de pared lateral (Wall), sumando 0 a 9 puntos.",
                ),
                card(
                    "¿Qué significan los grupos I, II y III en el sistema STEPW de Lasmar?",
                    "Grupo I (0–4): baja complejidad en un tiempo. Grupo II (5–6): alta complejidad/dos tiempos. Grupo III (7–9): considerar vía no histeroscópica.",
                ),
                card(
                    "¿En qué dirección única debe activarse el asa del resectoscopio durante una miomectomía histeroscópica?",
                    "Siempre retrayéndola hacia el cirujano bajo visión directa, nunca avanzándola energizada hacia el fondo uterino.",
                ),
                card(
                    "¿Qué estudio preoperatorio diferencia de forma confiable un útero septado de un útero bicorne antes de una septoplastía?",
                    "Ultrasonografía tridimensional o resonancia magnética pélvica que evalúe la indentación del contorno fundal externo (<1 cm en septado).",
                ),
                card(
                    "En una septoplastía histeroscópica guiada, ¿qué grosor mínimo de miometrio fundal suele respetarse para evitar perforación?",
                    "Aproximadamente 10 mm hacia la serosa fundal, manteniendo la incisión en el plano entre ambos ostia tubáricos.",
                ),
                card(
                    "Según AAGL/ESGE 2017, ¿qué instrumento es el estándar de oro para la adherenciolisis en síndrome de Asherman y por qué?",
                    "La tijera fría sin energía térmica, porque evita dañar el endometrio basal sano residual y reduce la recidiva fibrosa.",
                ),
                card(
                    "¿Por qué se contraindica el dispositivo intrauterino con cobre como barrera preventiva tras adherenciolisis en Asherman?",
                    "Porque induce una reacción inflamatoria endometrial local que favorece nueva fibrosis; se prefieren balones o catéteres sin látex más estrógenos.",
                ),
                card(
                    "En histeroscopía operatoria, ¿qué criterio técnico distingue una perforación uterina manejable con observación de una que exige laparoscopía urgente?",
                    "Si es mecánica simple sin energía ni hemorragia basta observar; si ocurre con energía activada, morcelador o inestabilidad exige laparoscopía inmediata.",
                ),
                card(
                    "¿Cuál es el manejo de emergencia de una hiponatremia aguda sintomática grave (<125 mEq/L con convulsiones) por glicina en histeroscopía?",
                    "Suspender cirugía y administrar bolo de solución salina hipertónica al 3 % (p. ej., 100 mL IV en 10 min) bajo monitoreo intensivo sin sobrecorregir >6–8 mEq/L/24 h tras la urgencia.",
                ),
            ],
            "preguntas": [
                preg(
                    1,
                    "Paciente sana de 37 años sometida a miomectomía histeroscópica bipolar con solución salina al 0.9 %. A los 45 minutos la bomba automatizada marca un déficit acumulado de 2,520 mL y falta un 25 % del mioma. ¿Cuál es la conducta correcta?",
                    [
                        ("Suspender el procedimiento de inmediato, verificar hemostasia y estado respiratorio, y programar un segundo tiempo si persisten síntomas", True, "Se alcanzó el límite máximo isotónico de 2,500 mL recomendado por AAGL y BSGE/ESGE; continuar eleva el riesgo de edema agudo pulmonar."),
                        ("Cambiar a glicina al 1.5 % y disponer de otros 1,000 mL de margen adicional para terminar", False, "Sumar un medio hipotónico tras sobrecarga isotónica multiplica el riesgo de edema cerebral y pulmonar letal."),
                        ("Continuar hasta los 4,000 mL porque el sodio sérico nunca baja con solución isotónica", False, "El límite de 2,500 mL existe precisamente por sobrecarga de volumen e insuficiencia cardíaca/edema pulmonar aunque no haya hiponatremia."),
                        ("Aumentar la presión de la bomba a 150 mmHg para acelerar la resección en cinco minutos", False, "Elevar la presión intrauterina dispara la intravasación vascular exponencialmente."),
                    ],
                ),
                preg(
                    2,
                    "Mujer de 68 años con insuficiencia cardíaca compensada y fracción de eyección de 40 % requiere resección histeroscópica de un mioma tipo 1 con solución salina al 0.9 %. ¿Cuál es el tope de déficit hídrico prudente en esta paciente?",
                    [
                        ("750 a 1,000 mL con vigilancia hemodinámica y suspensión precoz al aproximarse al límite", True, "Las guías AAGL y BSGE/ESGE reducen el umbral a 750–1,000 mL en pacientes ancianas o con cardiopatía o nefropatía."),
                        ("2,500 mL igual que cualquier mujer joven sana", False, "Una cardiopatía estructural tolera muy mal volúmenes elevados y puede desarrollar edema pulmonar fulminante antes de 1,500 mL."),
                        ("3,500 mL siempre que se administre un gramo de paracetamol IV", False, "Es un volumen peligroso que carece de sustento en guías clínicas."),
                        ("No requiere contabilizar déficit porque la salina es isotónica", False, "El balance automatizado es obligatorio en toda histeroscopía operatoria."),
                    ],
                ),
                preg(
                    3,
                    "Calculas el puntaje STEPW de Lasmar para un mioma de 5.5 cm (2), localizado en el tercio superior (2), extensión de base >2/3 (2), penetración tipo 1 (1) y pared lateral (1). ¿Qué total y grupo obtiene y qué decides?",
                    [
                        ("8 puntos, grupo III: evitar la vía histeroscópica exclusiva y considerar abordaje laparoscópico o combinado", True, "Un puntaje de 7 a 9 clasifica como grupo III de muy alta complejidad con baja resección completa y alto riesgo histeroscópico."),
                        ("4 puntos, grupo I: resección ambulatoria simple sin anestesia en un tiempo", False, "La suma exacta es 2+2+2+1+1 = 8 puntos, muy lejos del grupo I."),
                        ("6 puntos, grupo II: completar por vía monopolar sin límite de déficit hídrico", False, "La suma correcta es 8 y jamás se opera sin límite de déficit hídrico."),
                        ("2 puntos, grupo I: morcelador intrauterino en consultorio", False, "Un mioma de 5.5 cm intramural superior en pared lateral no es candidato a consultorio."),
                    ],
                ),
                preg(
                    4,
                    "Paciente de 29 años con amenorrea secundaria de ocho meses tras un legrado uterino séptico postaborto. La histeroscopía diagnóstica revela sinequias centrales densas tipo síndrome de Asherman. ¿Cuál es el manejo quirúrgico estándar?",
                    [
                        ("Adherenciolisis con tijera fría sin energía térmica, seguida de barrera mecánica temporal, estrógenos y segunda revisión temprana", True, "Recomendación AAGL/ESGE 2017 para preservar el endometrio basal sano y evitar re-sinequias."),
                        ("Resección amplia con asa monopolar en modo coagulación intensa para cauterizar las bandas fibrosas", False, "La energía térmica quema el endometrio basal residual y perpetúa la obliteración cavitaria."),
                        ("Inserción de un dispositivo intrauterino con cobre durante seis meses sin cortar las adherencias", False, "El cobre promueve inflamación y fibrosis sin liberar la obstrucción mecánica."),
                        ("Realizar legrado uterino instrumental repetido a ciegas cada tres semanas", False, "El legrado a ciegas empeora severamente la destrucción de la capa basal."),
                    ],
                ),
                preg(
                    5,
                    "Antes de programar una septoplastía histeroscópica en una paciente con dos pérdidas gestacionales tempranas, la ecografía 2D sugiere duplicación cavitaria. ¿Qué hallazgo confirma un útero septado frente a un bicorne?",
                    [
                        ("Contorno fundal externo liso o con indentación <1 cm en ultrasonido 3D o resonancia magnética", True, "La diferencia definitoria radica en la serosa externa: lisa o mínimamente indentada en el septado frente a hendidura >1 cm en el bicorne."),
                        ("Presencia de dos cavidades visibles por histeroscopía diagnóstica simple", False, "La histeroscopía solo ve la mucosa interna y no distingue entre tabique y útero bicorne."),
                        ("Dolor pélvico bilateral durante la menstruación", False, "La dismenorrea es inespecífica y no diferencia anomalías müllerianas."),
                        ("Prueba de embarazo positiva en sangre", False, "No aporta ningún dato sobre la morfología serosa externa del útero."),
                    ],
                ),
                preg(
                    6,
                    "Durante una resectoscopía monopolar con glicina al 1.5 %, la paciente bajo bloqueo regional refiere visión borrosa, náusea intensa y agitación con déficit de 1,350 mL y sodio sérico de 119 mEq/L. ¿Cuál es el tratamiento agudo prioritario?",
                    [
                        ("Detener la cirugía, asegurar vía aérea y administrar solución salina hipertónica al 3 % en bolo controlado bajo monitoreo intensivo", True, "Se trata de hiponatremia hipotónica aguda sintomática grave con riesgo de herniación cerebral; requiere corrección rápida inicial controlada."),
                        ("Administrar un litro de solución glucosada al 5 % IV para lavar la glicina", False, "La glucosa aporta agua libre y empeora drásticamente el edema cerebral hiponatrémico."),
                        ("Cambiar a irrigación con agua estéril bidestilada para terminar el caso en diez minutos", False, "El agua estéril causa hemólisis intravascular masiva e hiponatremia fulminante."),
                        ("Indicar observación ambulatoria durante seis horas con hidratación oral libre", False, "El retraso del tratamiento pone en peligro la vida por edema cerebral y convulsiones."),
                    ],
                ),
                preg(
                    7,
                    "Al utilizar un resectoscopio bipolar dentro de la cavidad uterina, atraviesas inesperadamente el miometrio fundal con el asa activa y visualizas grasa omental. ¿Qué conducta debes seguir?",
                    [
                        ("Suspender la histeroscopía, dejar la cámara fija o retirar con cuidado y realizar laparoscopía diagnóstica inmediata para descartar lesión visceral", True, "Una perforación producida con energía activada obliga a descartar perforación térmica intestinal, vesical o sangrado arterial intraperitoneal."),
                        ("Completar la miomectomía utilizando mayor presión de irrigación para alejar el epiplón", False, "Insistir inyectando líquido a presión en el abdomen agrava el trauma intestinal y la sobrecarga."),
                        ("Retirar el instrumento y dar de alta tras dos horas de observación sin explorar la cavidad abdominal", False, "Una quemadura intestinal inadvertida evoluciona a peritonitis y choque séptico en 48–72 horas."),
                        ("Activar energía de coagulación dentro del defecto fundal para sellar el epiplón", False, "Aplicar energía sobre estructuras abdominales fuera del útero produce lesiones térmicas graves."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la principal ventaja clínica de utilizar un sistema mecánico de remoción intrauterina (morcelador) frente al resectoscopio monopolar para pólipos endometriales grandes?",
                    [
                        ("No utiliza energía térmica ni medios hipotónicos, minimiza burbujas y preserva la integridad histológica disminuyendo adherencias", True, "La extracción mecánica con solución isotónica reduce tiempo operatorio, riesgo electrolítico y daño térmico endometrial."),
                        ("Permite operar indefinidamente sin contabilizar el déficit hídrico", False, "Sigue siendo obligatorio el monitoreo estricto de déficit hídrico isotónico (límite 2,500 mL en sana)."),
                        ("Resulta igual de eficaz para miomas FIGO 2 de 6 cm con componente intramural profundo", False, "Su eficacia decrece drásticamente en miomas intramurales densos o muy profundos frente al resectoscopio."),
                        ("Evita completamente cualquier riesgo de perforación uterina aunque se avance a ciegas", False, "Un morcelador mecánico también puede perforar y lesionar asas intestinales si atraviesa la serosa."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Resectoscopía de mioma submucoso tipo 1 con déficit hídrico en ascenso",
                "escenario": None,
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente sana de 36 años con sangrado abundante y deseo gestacional. Presenta un mioma submucoso de 4 cm (2), topografía en tercio medio (1), extensión de base 1/3 a 2/3 (1), penetración tipo 1 (1) y pared lateral (1). ¿Cómo interpretas su puntaje STEPW de Lasmar?",
                        "opciones": [
                            {
                                "t": "Puntaje 6 (grupo II): alta complejidad; emplear energía bipolar con medio isotónico y advertir posibilidad de resección en dos tiempos",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Cálculo exacto (2+1+1+1+1 = 6). Planeación realista que protege a la paciente.",
                            },
                            {
                                "t": "Puntaje 3 (grupo I): resección rápida con agua estéril en consultorio sin bomba de balance",
                                "ok": False,
                                "ir": "n1",
                                "fb": "El puntaje está mal calculado y el agua estéril produce hemólisis e hiponatremia mortal.",
                            },
                            {
                                "t": "Puntaje 9 (grupo III): programar histerectomía total urgente aunque desee embarazo",
                                "ok": False,
                                "ir": "n1",
                                "fb": "El puntaje real es 6 y no justifica una histerectomía radical en una paciente con deseo reproductivo.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Durante la resectoscopía bipolar con solución salina al 0.9 % (presión 85 mmHg), anestesia avisa que el déficit hídrico subió a 2,150 mL tras 42 minutos. Aún queda un 30 % del mioma intramural. ¿Cómo procedes?",
                        "opciones": [
                            {
                                "t": "Preparar cierre rápido: no pasar de 2,500 mL, evaluar auscultación y saturación, realizar hemostasia y detener electivamente para segundo tiempo",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Decisión madura alineada con AAGL/BSGE: nunca sobrepasar los límites por orgullo quirúrgico.",
                            },
                            {
                                "t": "Elevar la presión de la bomba a 140 mmHg para resecar todo en un solo tiempo sin importar el déficit",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Dispara la intravasación y precipita edema pulmonar agudo.",
                            },
                            {
                                "t": "Desconectar el sensor de balance porque la salina fisiológica no puede causar complicaciones sistémicas",
                                "ok": False,
                                "ir": "n2",
                                "fb": "La solución isotónica sí puede causar sobrecarga severa y edema agudo pulmonar.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al retirar el resectoscopio notas déficit final de 2,420 mL, leve sangrado intracavitario venoso y saturación de 98 % con campos pulmonares limpios. ¿Cuál es la conducta inmediata más adecuada?",
                        "opciones": [
                            {
                                "t": "Colocar catéter Foley intrauterino temporal (15–20 mL), solicitar electrolitos/vigilancia de diuresis y planear segundo tiempo tras involución",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente manejo hemostático conservador y cierre seguro sin superar el tope AAGL.",
                            },
                            {
                                "t": "Cambiar a resectoscopio monopolar con glicina al 1.5 % para coagular el lecho restante",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Mezclar glicina después de 2,420 mL de déficit isotónico es extremadamente peligroso.",
                            },
                            {
                                "t": "Infundir dos litros extra de cristaloides intravenosos para compensar la pérdida urinaria esperada",
                                "ok": False,
                                "ir": "n3",
                                "fb": "La paciente ya absorbió 2.4 litros; administrar más líquido IV provoca edema pulmonar.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Has completado el manejo seguro de histeroscopía operatoria avanzada: estratificación STEPW de Lasmar, uso de medio isotónico con límites AAGL/BSGE, interrupción electiva prudente y taponamiento intracavitario seguro.",
                    },
                },
            },
            "guias": [
                {
                    "nombre": "AAGL Practice Report: Practice Guidelines for the Management of Hysteroscopic Distending Media",
                    "anio": 2013,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/23465255/",
                },
                {
                    "nombre": "BSGE/ESGE Guideline on Management of Fluid Distension Media in Operative Hysteroscopy",
                    "anio": 2016,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/28003797/",
                },
                {
                    "nombre": "AAGL/ESGE Practice Report: Practice Guidelines on Intrauterine Adhesions (Asherman syndrome)",
                    "anio": 2017,
                    "url": "https://doi.org/10.1016/j.jmig.2016.11.008",
                },
                {
                    "nombre": "AAGL Practice Report: Diagnosis and Management of Submucous Leiomyomas",
                    "anio": 2012,
                    "url": "https://doi.org/10.1016/j.jmig.2011.09.005",
                },
                {
                    "nombre": "Lasmar RB et al. — Feasibility of a new system of classification of submucous myomas (STEPW): a multicenter study",
                    "anio": 2011,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/21333985/",
                },
                {
                    "nombre": "ASRM Guideline — Evidence-based diagnosis and treatment for uterine septum",
                    "anio": 2024,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/38556964/",
                },
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ------------------------------------------------------------------
        # TEMA 4: Manejo laparoscópico de masas anexiales complejas y embarazo ectópico
        # ------------------------------------------------------------------
        {
            "esquema": 1,
            "slug": "gyo-r3-b3-laparoscopia-masas-ectopico-complejo",
            "numero": 4,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Manejo laparoscópico de masas anexiales complejas y embarazo ectópico",
            "subtitulo": "Estratificación de riesgo O-RADS US v2022, prevención de ruptura y derrame quístico, preservación de reserva ovárica en endometrioma, salpingectomía frente a salpingostomía y embarazo intersticial",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Guía laparoscópica para masas anexiales y gestación ectópica compleja: estratificación O-RADS y criterios de referencia oncológica, contención estricta en bolsa para evitar derrame mucinoso o químico, quistectomía respetando el hilio ovárico y manejo de ectópico tubárico e intersticial",
            "preguntaInicial": "Se presenta una mujer de 29 años con tumoración quística ovárica compleja de 9 centímetros sugestiva de teratoma maduro y otra paciente de 31 años con embarazo ectópico intersticial derecho de ocho semanas sin rotura; ¿cómo evitas la ruptura y el derrame quístico durante la laparoscopía, cuándo prefieres salpingectomía frente a salpingostomía y qué técnica quirúrgica asegura el control hemostático en el embarazo intersticial?",
            "resumen": {
                "intro": "El manejo laparoscópico de masas anexiales complejas y embarazos ectópicos exige equilibrar seguridad oncológica, control hemostático inmediato y preservación de la fertilidad futura. Antes de introducir el laparoscopio en una masa anexial, la estratificación mediante O-RADS US v2022 y marcadores tumorales permite evitar operar accidentalmente una neoplasia maligna fuera de un equipo oncológico. En la urgencia ectópica, la laparoscopía resulta segura incluso con hemoperitoneo moderado cuando el equipo anestésico estabiliza hemodinámicamente a la paciente y el cirujano elige entre salpingectomía, salpingostomía o resección cornual controlada.",
                "secciones": [
                    {
                        "titulo": "Estratificación preoperatoria de riesgo anexial y criterios de referencia",
                        "rotulos": [
                            "Sistema O-RADS US v2022",
                            "Marcadores séricos según edad",
                            "Criterios de referencia oncológica",
                            "Ventajas y límites de la laparoscopía",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b3-svg-masas-ectopico-lap",
                            "Algoritmo clínico de masas anexiales complejas y embarazo ectópico: estratificación O-RADS, prevención de derrame en bolsa, elección tubárica y manejo del embarazo intersticial.",
                        ),
                        "puntos": [
                            "La ecografía transvaginal Doppler con el léxico estandarizado O-RADS US v2022 (del Colegio Americano de Radiología) clasifica las lesiones anexiales de 1 a 5 según riesgo de malignidad. Las categorías 2 y 3 tienen riesgo bajo (<1 % y 1 a <10 %), la categoría 4 riesgo intermedio (10 a <50 %) y la categoría 5 riesgo alto (>=50 %) por componentes sólidos papilares, septos gruesos vascularizados o ascitis. La versión actualizada aclara además el papel de la sombra acústica posterior en lesiones fibrosas benignas y armoniza criterios con la metodología internacional IOTA.",
                            "De acuerdo con ACOG (boletín de práctica 174), en mujeres premenopáusicas el CA-125 tiene especificidad limitada porque se eleva en endometriosis, miomas, embarazo e inflamación pélvica; se solicita principalmente ante sospecha morfológica o en combinación con HE4 (algoritmo ROMA). En mujeres jóvenes con masa sólida deben solicitarse alfa-fetoproteína, gonadotropina coriónica humana y lactato deshidrogenasa para descartar tumores de células germinales. En lesiones quísticas con componentes mucinosos sospechosos también resulta orientador solicitar antígeno carcinoembrionario y CA 19-9 según criterio clínico.",
                            "Deben referirse a ginecología oncológica las pacientes posmenopáusicas con CA-125 elevado (>35 U/mL), ascitis, enfermedad metastásica o lesiones complejas (O-RADS 4 o 5), así como las premenopáusicas con CA-125 muy elevado, historia familiar de alto riesgo (BRCA o Lynch) o morfología francamente sospechosa. Un estadiaje oncológico inadecuado empeora de manera irreversible la sobrevida. Si una neoplasia inesperada se detecta en la biopsia definitiva, se impone reevaluación oncológica sin demora.",
                            "La laparoscopía es el abordaje estándar para quistes presuntamente benignos por menor dolor, adhesiolisis precisa y estancia breve. Ante masas enormes o sospecha limítrofe donde la integridad capsular no pueda asegurarse por puertos pequeños, se prefiere un abordaje protegido o laparotomía media con patología transoperatoria disponible. Nunca debe sacrificarse la integridad oncológica por evitar una incisión abdominal de tamaño adecuado.",
                        ],
                    },
                    {
                        "titulo": "Prevención de ruptura y técnica de extracción en bolsa impermeable",
                        "rotulos": [
                            "Riesgos específicos del derrame quístico",
                            "Inspección inicial y lavado citológico",
                            "Disección roma y descompresión contenida",
                            "Lavado copioso ante fuga accidental",
                        ],
                        "puntos": [
                            "La ruptura intraoperatoria de un quiste tiene consecuencias graves según su estirpe. En un teratoma maduro (quiste dermoide) el derrame de contenido sebáceo y pelo induce peritonitis química granulomatosa dolorosa y adherencias severas. En un cistoadenoma mucinoso o tumor limítrofe aumenta la recurrencia y produce ascenso de estadio (upstaging) quirúrgico con posible necesidad de quimioterapia adyuvante. En un carcinoma oculto, la fragmentación capsular libre empeora la sobrevida libre de enfermedad.",
                            "Al ingresar al abdomen se inspeccionan sistemáticamente el fondo de saco de Douglas, la superficie hepática, los hemidiafragmas y el epiplón en busca de implantes peritoneales o vegetaciones exofíticas. En masas complejas o con riesgo intermedio conviene obtener lavado peritoneal para citología antes de manipular el ovario. Registrar fotográficamente el aspecto intacto de la cápsula y el anexo contralateral resulta útil en caso de requerir segunda opinión oncológica.",
                            "Para evitar derrame se diseca la cápsula intacta con pinzas atraumáticas y tracción suave contrapuesta, evitando electrocoagulación directa sobre una pared tensa. Una vez liberado el quiste (o previamente si su tamaño supera la entrada), se introduce dentro de una bolsa extractora impermeable y solo dentro de ella se procede a aspirar el líquido claro o fragmentar el componente sólido bajo visión directa. Durante la extracción por un puerto ampliado debe protegerse el borde fascial y retirar completamente cualquier fragmento retenido.",
                            "Si ocurre una fuga accidental de contenido dermoide o mucinoso, debe aspirarse de inmediato todo el material denso y realizarse lavado copioso con dos a tres litros de solución salina fisiológica tibia (usando irrigación en todos los cuadrantes y posición anti-Trendelenburg breve) hasta que el líquido regrese completamente claro. También se documenta claramente el evento en la nota operatoria para orientar el seguimiento clínico.",
                        ],
                    },
                    {
                        "titulo": "Técnica en endometrioma ovárico y preservación de reserva folicular",
                        "rotulos": [
                            "Quistectomía frente a drenaje",
                            "Protección crítica del hilio ovárico",
                            "Alternativas de hemostasia no térmica",
                            "Evaluación de reserva y cirugía previa",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Correlación ecográfica transvaginal y de cabecera para localizar con precisión el borde del hilio ovárico en quistes complejos y la línea intersticial en gestaciones cornuales.",
                        ),
                        "puntos": [
                            "La guía ESHRE (2022) establece que la quistectomía laparoscópica con técnica de despegamiento (stripping) ofrece menor tasa de recurrencia y mejor control del dolor que el drenaje aislado o la fenestración simple en endometriomas mayores de tres a cuatro centímetros. Sin embargo, al no tener una cápsula verdadera como los quistes simples, la extracción agresiva puede arrastrar tejido ovárico sano. Por ello, conviene confirmar cuidadosamente el plano adecuado mediante irrigación salina antes de traccionar todo el perímetro del quiste.",
                            "El hilio ovárico concentra los vasos nutrientes y la mayor reserva de folículos primordiales. Durante el despegamiento se inicia siempre en el borde antimesentérico lejos del hilio, aplicando tracción paralela cuidadosa sin rasgar el estroma vascularizado; las adherencias densas hiliares pueden dejarse con un parche mínimo cauterizado puntualmente o ablacionado con energía superficial controlada. Mantener la visión ampliada permite distinguir la textura lisa de la pseudocápsula endometriósica frente al parénquima ovárico folicular.",
                            "La electrocoagulación bipolar difusa en el lecho ovárico causa una caída marcada y duradera de la hormona antimülleriana (AMH) y del recuento de folículos antrales. En pacientes con deseo reproductivo conviene usar agentes hemostáticos tópicos (matriz de gelatina con trombina o celulosa oxidada) o sutura fina reabsorbible (4-0) para aproximar el parénquima sin carbonizar folículos. Comparaciones prospectivas demuestran un descenso significativamente menor de AMH al evitar energía bipolar sobre el hilio.",
                            "En mujeres con endometriomas recurrentes bilaterales o baja reserva ovárica documentada, debe considerarse la criopreservación de ovocitos antes de una nueva cirugía y discutir si conviene evitar la reintervención cuando el acceso a la estimulación folicular es seguro. Esta asesoría compartida protege tanto la función hormonal como las probabilidades de embarazo.",
                        ],
                    },
                    {
                        "titulo": "Torsión anexial y embarazo ectópico tubárico: salpingectomía vs salpingostomía",
                        "rotulos": [
                            "Torsión anexial y detorsión conservadora",
                            "Criterios de urgencia en ectópico",
                            "Salpingectomía frente a salpingostomía",
                            "Seguimiento de beta-hCG y profilaxis anti-D",
                        ],
                        "puntos": [
                            "La torsión anexial es una urgencia diagnóstica de presentación aguda; la evidencia moderna respalda la detorsión conservadora laparoscópica aunque el ovario luzca violáceo u oscuro, pues el aspecto macroscópico subestima la viabilidad real y en más del 90 por ciento se recupera la función folicular. Se asocia quistectomía o drenaje selectivo si el tejido no es excesivamente friable.",
                            "Según ACOG (boletín de práctica 193) y RCOG (guía 21), cualquier sospecha de embarazo ectópico roto con inestabilidad hemodinámica o hemoperitoneo importante exige cirugía inmediata, no metotrexato. La laparoscopía se realiza de forma segura con reposición agresiva de volumen y hemoderivados cuando el cirujano y anestesia tienen experiencia en reanimación. En pacientes estables que cumplen criterios estrictos para metotrexato (ausencia de actividad cardíaca, masa pequeña, gonadotropina inicial moderada y apego al seguimiento), la vigilancia se realiza los días cuatro y siete esperando un descenso mínimo del quince por ciento.",
                            "Si la trompa contralateral se ve sana, los ensayos aleatorizados (como DEMETER y ESEP) demuestran tasas de embarazo intrauterino similares con salpingectomía y salpingostomía, por lo que se prefiere salpingectomía para eliminar el riesgo de persistencia trofoblástica y recurrencia ipsilateral. La salpingostomía lineal en el borde antimesentérico se reserva para pacientes con trompa contralateral ausente o severamente dañada y deseo reproductivo. Al ejecutar una salpingostomía se emplea incisión limpia con energía mínima seguida de hidrodisección suave evitando cauterizar agresivamente el mesosalpinx.",
                            "Tras una salpingostomía es obligatorio vigilar la fracción beta de gonadotropina coriónica humana (hCG) semanalmente hasta negativización completa por el riesgo de persistencia trofoblástica (cercano al 5 a 15 %), que requiere metotrexato adicional o reintervención. Toda paciente RhD negativa no sensibilizada recibe inmunoglobulina anti-D. En cambio, tras una salpingectomía completa con confirmación anatomopatológica de vellosidades coriales no se exige vigilancia semanal rutinaria de gonadotropina.",
                        ],
                    },
                    {
                        "titulo": "Embarazo ectópico intersticial o cornual: diagnóstico y cirugía hemostática",
                        "rotulos": [
                            "Anatomía y riesgo letal de rotura",
                            "Criterios ecográficos diagnósticos",
                            "Opciones médicas frente a laparoscopía",
                            "Cornuostomía y resección en cuña",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Configuración estéril de emergencia con acceso abdominal rápido y preparación de sutura intracorpórea para hemorragia aguda en gestaciones ectópicas cornuales o rotas.",
                        ),
                        "puntos": [
                            "El embarazo intersticial implanta en la porción intramural de la trompa dentro de la pared muscular uterina (confluencia entre ramas ascendentes uterinas y ováricas). Su distensibilidad retarda los síntomas hasta la semana ocho a doce, pero cuando se rompe genera hemorragia exsanguinante con mortalidad varias veces superior a la del ectópico ampular.",
                            "Los criterios ecográficos clásicos incluyen una cavidad endometrial vacía, un saco gestacional localizado de forma excéntrica a más de un centímetro del borde lateral de la cavidad, rodeado por un manto miometrial fino (<5 milímetros), y el signo de la línea intersticial (eco lineal que conecta el saco con el endometrio).",
                            "En pacientes estrictamente estables, con saco pequeño sin actividad cardíaca y seguimiento garantizado puede valorarse metotrexato sistémico multidosis o dosis única (o manejo combinado). Sin embargo, ante masa voluminosa, actividad cardíaca embrionaria, manto muy fino o inestabilidad hemodinámica, se impone tratamiento quirúrgico laparoscópico o abierto. Durante el manejo conservador es vital contar con accesibilidad inmediata a quirófano y disponibilidad de hemoderivados ante cualquier dolor agudo.",
                            "La técnica laparoscópica se apoya en infiltración miometrial de vasopresina diluida alrededor del cuerno y una sutura de contención en bolsa de tabaco o ligadura proximal previa. En lesiones pequeñas se practica cornuostomía lineal con evacuación e hidrodisección más cierre en dos capas; en sacos grandes o rotura se realiza resección cornual en cuña con reconstrucción firme en dos o tres planos. Las piezas se extraen en bolsa impermeable evitando derrame trofoblástico que pudiera implantarse en peritoneo.",
                        ],
                    },
                    {
                        "titulo": "Masas en el embarazo, embarazos heterotópicos y asesoría reproductiva",
                        "rotulos": [
                            "Momento óptimo para operar en gestación",
                            "Embarazo heterotópico tras técnicas asistidas",
                            "Cuidado de la cicatriz cornual",
                            "Asesoría sobre riesgo de recurrencia",
                        ],
                        "puntos": [
                            "Cuando una masa anexial compleja o persistente mayor de cinco a seis centímetros requiere cirugía durante el embarazo (por sospecha maligna o riesgo de torsión), la ventana más segura es el inicio del segundo trimestre (14 a 20 semanas). La laparoscopía se realiza con entrada segura en punto de Palmer o técnica abierta, presión reducida (10 a 12 mmHg) y mínima manipulación uterina. Además se monitoriza la frecuencia cardíaca fetal antes y después del procedimiento evitando la hipercapnia materna.",
                            "En mujeres que concibieron mediante fertilización in vitro o inducción ovárica debe mantenerse alta sospecha de embarazo heterotópico (coexistencia de gestación intrauterina y ectópica), cuya frecuencia asciende desde uno en 30,000 embarazos espontáneos hasta aproximadamente uno en 100 a 500 en técnicas de reproducción asistida. El tratamiento exige escisión laparoscópica precisa del ectópico sin administrar metotrexato ni emplear manipulador intrauterino para preservar el embrión viable dentro de la cavidad.",
                            "Toda mujer sometida a resección cornual en cuña por embarazo intersticial debe ser informada sobre el riesgo incrementado de rotura uterina en la cicatriz fúndica durante embarazos subsecuentes. Conviene programar vigilancia estrecha y cesárea electiva temprana antes del trabajo de parto activo según la extensión del defecto miometrial reparado. Asimismo, la anticoncepción temporal durante al menos seis meses permite la consolidación fibrosa completa del cuerno reconstruido.",
                            "El asesoramiento final tras un ectópico incluye riesgo de recurrencia aproximado de 10 a 15 por ciento (mayor tras salpingostomía o salpingitis previa) y la recomendación de realizar ecografía transvaginal temprana desde la semana cinco a seis de amenorrea en el siguiente embarazo. También conviene ofrecer anticoncepción efectiva inmediata cuando la paciente no busca concebir pronto.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Toma de decisiones en masas anexiales y embarazo ectópico",
                    "columnas": ["Escenario clínico", "Claves diagnósticas", "Técnica laparoscópica preferida", "Vigilancia postoperatoria"],
                    "filas": [
                        ["Teratoma / mucinoso", "O-RADS 2–4, riesgo derrame", "Disección intacta y bolsa impermeable", "Lavado copioso si ocurre fuga"],
                        ["Endometrioma >=3–4 cm", "Quiste en vidrio esmerilado", "Stripping lejos del hilio sin quemar", "Valorar AMH y supresión hormonal"],
                        ["Ectópico tubárico estable", "Sana vs dañada contralateral", "Salpingectomía si contralateral sana", "Beta-hCG semanal solo en salpingostomía"],
                        ["Ectópico intersticial", "Línea intersticial, manto <5 mm", "Vasopresina + cornuostomía/cuña", "Consejería de cesárea por cicatriz"],
                    ],
                },
                "banderas_rojas": [
                    "Masa anexial O-RADS 4–5, ascitis, nódulos peritoneales o CA-125 muy elevado en mujer posmenopáusica: referir a ginecología oncológica; prohibida la punción ciega o fragmentación libre.",
                    "Derrame intraoperatorio no contenido de un quiste dermoide o mucinoso: riesgo de peritonitis química granulomatosa severa, adherencias densas o upstaging oncológico.",
                    "Inestabilidad hemodinámica, taquicardia, síncope o hemoperitoneo ecográfico libre en ectópico: contraindica metotrexato y exige estabilización con intervención quirúrgica inmediata.",
                    "Cualquier intento de colocar manipulador uterino en un embarazo heterotópico o con sospecha de embarazo intrauterino deseado: riesgo de aborto traumático iatrogénico.",
                    "Saco gestacional lateral con manto miometrial menor de 5 mm y aumento progresivo de beta-hCG: sospechar ectópico intersticial de altísimo riesgo de hemorragia catastrófica.",
                    "Persistencia o meseta de beta-hCG después de una salpingostomía lineal: alerta de tejido trofoblástico residual que puede romperse de forma tardía.",
                ],
                "perlas": [
                    "En una mujer con ovario torcido azulado o violáceo, la detorsión conservadora salva la función ovárica en la inmensa mayoría de los casos; la ooforectomía de rutina está obsoleta.",
                    "Nunca punciones un teratoma maduro o quiste mucinoso fuera de la bolsa impermeable; si accidentalmente se rompe, lava con dos a tres litros de salina tibia hasta aclarar.",
                    "Durante una quistectomía de endometrioma, la hemostasia con sutura fina o sellante tópico protege la hormona antimülleriana mucho mejor que quemar el hilio ovárico con bipolar.",
                    "Con trompa contralateral sana, la salpingectomía ofrece igual fertilidad intrauterina que la salpingostomía y elimina el riesgo de persistencia trofoblástica.",
                    "En embarazo ectópico intersticial, infiltrar vasopresina diluida y asegurar sutura en bolsa de tabaco antes del corte convierte una urgencia hemorrágica en un procedimiento controlado.",
                    "Recuerda administrar inmunoglobulina anti-D en toda paciente RhD negativa con embarazo ectópico tratado médica o quirúrgicamente.",
                ],
            },
            "guion": {
                "entrada": "En el cuarto tema nos enfocamos en dos frentes de la cirugía anexial laparoscópica: preservar sin romper las masas complejas y resolver con precisión el embarazo ectópico, incluyendo el peligroso implante intersticial.",
                "puentes": [
                    "Todo quiste anexial se clasifica antes de entrar con O-RADS US v2022 y marcadores según edad para no operar un cáncer a ciegas.",
                    "Dentro del abdomen, el lema frente a un teratoma o un mucinoso es cero derrame: bolsa impermeable antes de aspirar y lavado generoso si algo escapa.",
                    "En el endometrioma, respetar el hilio ovárico y evitar quemar el lecho marca la diferencia en la reserva folicular futura.",
                    "Ante un ectópico tubárico estable con trompa contralateral sana, la salpingectomía evita persistencia trofoblástica y mantiene igual fertilidad.",
                    "Cuando la gestación anida en la porción intersticial del cuerno uterino, el manto miometrial fino avisa un peligro de hemorragia letal.",
                    "Cerramos revisando la cirugía segura durante el embarazo, el cuidado del embarazo heterotópico y el seguimiento obstétrico futuro.",
                ],
                "cierre": "Grábate tres pilares: estratifica con O-RADS antes de operar, descomprime siempre dentro de bolsa impermeable y jamás omitas el seguimiento de beta-hCG ni la anti-D en el ectópico.",
            },
            "tarjetas": [
                card(
                    "Según O-RADS US v2022, ¿qué rango de riesgo de malignidad representan las categorías 4 y 5 en una masa anexial?",
                    "Categoría 4: riesgo intermedio (10 % a <50 %); categoría 5: riesgo alto (>=50 %), ambas candidatas a evaluación o referencia oncológica.",
                ),
                card(
                    "¿Qué tres marcadores séricos deben solicitarse ante una masa anexial sólida en una adolescente o mujer joven (ACOG PB 174)?",
                    "Alfa-fetoproteína (AFP), gonadotropina coriónica humana (hCG) y lactato deshidrogenasa (LDH) para descartar tumores de células germinales.",
                ),
                card(
                    "¿Qué complicación específica provoca el derrame peritoneal no contenido de un teratoma maduro frente a un cistoadenoma mucinoso?",
                    "El teratoma induce peritonitis química granulomatosa severa y adherencias; el mucinoso causa siembra peritoneal y upstaging oncológico.",
                ),
                card(
                    "¿Qué volumen de lavado se recomienda ante ruptura accidental de un quiste dermoide durante laparoscopía?",
                    "Aspiración inmediata del contenido denso y lavado copioso con dos a tres litros de solución salina fisiológica tibia hasta aclarar.",
                ),
                card(
                    "¿Por qué se evita la electrocoagulación bipolar difusa del hilio ovárico en la quistectomía de un endometrioma?",
                    "Porque destruye folículos primordiales e irrigación ovárica, reduciendo de forma significativa la hormona antimülleriana (AMH).",
                ),
                card(
                    "¿Cuál es la conducta recomendada actualmente ante un ovario torcido de aspecto macroscópico azulado o violáceo en una mujer joven?",
                    "Detorsión conservadora laparoscópica y valoración de quistectomía selectiva, pues la apariencia macroscópica subestima la viabilidad folicular.",
                ),
                card(
                    "En embarazo ectópico tubárico estable con trompa contralateral macroscópicamente sana, ¿por qué suele preferirse la salpingectomía?",
                    "Ofrece tasas comparables de embarazo intrauterino futuro frente a salpingostomía pero evita la persistencia trofoblástica y recurrencia ipsilateral.",
                ),
                card(
                    "¿Cuál es la incidencia aproximada de tejido trofoblástico persistente tras una salpingostomía lineal laparoscópica?",
                    "Cercana al 5–15 %, por lo cual es obligatorio monitorizar beta-hCG semanalmente hasta su negativización completa.",
                ),
                card(
                    "¿Qué hallazgos ecográficos definen clásicamente un embarazo ectópico intersticial o cornual?",
                    "Cavidad endometrial vacía, saco lateral >1 cm del borde endometrial, manto miometrial circundante <5 mm y signo de la línea intersticial.",
                ),
                card(
                    "¿Qué maniobra hemostática previa facilita realizar cornuostomía o resección en cuña laparoscópica en un ectópico intersticial?",
                    "Infiltración miometrial de vasopresina diluida alrededor del cuerno y sutura de contención en bolsa de tabaco o ligadura proximal.",
                ),
                card(
                    "¿Cuál es la ventana gestacional más segura para intervenir quirúrgicamente una masa anexial compleja persistente durante el embarazo?",
                    "El inicio del segundo trimestre (14 a 20 semanas), con entrada protegida, presión reducida (10–12 mmHg) y mínima manipulación uterina.",
                ),
                card(
                    "¿Qué precaución crítica debe cumplirse al operar laparoscópicamente un embarazo heterotópico con feto intrauterino deseado?",
                    "Evitar absolutamente el uso de manipulador intrauterino y de metotrexato, realizando escisión cuidadosa exclusiva del embarazo ectópico.",
                ),
            ],
            "preguntas": [
                preg(
                    1,
                    "Mujer posmenopáusica de 61 años con lesión anexial multilocular-sólida de 8 cm, vegetaciones papilares vascularizadas (O-RADS 5), ascitis leve y CA-125 de 240 U/mL. ¿Cuál es la conducta correcta?",
                    [
                        ("Referir de inmediato a ginecología oncológica para estadificación quirúrgica apropiada evitando drenaje o fragmentación laparoscópica", True, "Cumple ACOG PB 174 y O-RADS US v2022: sospecha alta de cáncer epitelial de ovario que exige equipo oncológico especializado."),
                        ("Puncionar el quiste por vía transvaginal ecoguiada en consultorio para citología", False, "La punción ciega de una masa sospechosa siembra células malignas y empeora el pronóstico."),
                        ("Realizar laparoscopía de urgencia en unidad básica rompiendo la cápsula para extraerla por puerto de 5 mm", False, "Fragmentar un carcinoma ovárico sin estadiaje eleva el estadio tumoral y reduce sobrevida."),
                        ("Repetir ecografía en un año sin solicitar estudios adicionales", False, "Retrasa gravemente el diagnóstico de una neoplasia altamente probable."),
                    ],
                ),
                preg(
                    2,
                    "Durante la quistectomía laparoscópica de un teratoma maduro de 7 cm, ocurre una fuga accidental de sebo y cabello hacia el fondo de saco de Douglas. ¿Qué debes hacer inmediatamente?",
                    [
                        ("Aspirar todo el material denso, introducir el quiste en bolsa impermeable y lavar abundantemente con 2–3 L de salina tibia hasta aclarar", True, "El lavado copioso reduce la carga antigénica sebácea y previene peritonitis química granulomatosa y adherencias severas."),
                        ("Convertir automáticamente a laparotomía xifopúbica y realizar histerectomía con ooforectomía bilateral", False, "La ruptura de un teratoma benigno no justifica cirugía radical ni mutilación reproductiva."),
                        ("Dejar el sebo en la pelvis porque el peritoneo lo reabsorbe en 24 horas sin inflamación", False, "El contenido sebáceo desencadena intensa reacción granulomatosa y dolor crónico."),
                        ("Utilizar alcohol absoluto intraperitoneal para disolver la grasa derramada", False, "El alcohol intraperitoneal es tóxico y causa quemadura química peritoneal grave."),
                    ],
                ),
                preg(
                    3,
                    "Nuligesta de 28 años con deseo reproductivo y endometrioma izquierdo sintomático de 5 cm. Al completar el despegamiento de la cápsula aparece sangrado capilar leve cerca del hilio ovárico. ¿Cuál es la estrategia óptima para preservar su reserva ovárica?",
                    [
                        ("Aplicar agente hemostático tópico o sutura reabsorbible fina sin coagulación bipolar difusa en el hilio", True, "Evitar energía térmica masiva sobre el hilio protege la reserva folicular y limita la caída de hormona antimülleriana."),
                        ("Coagular ampliamente todo el interior del parénquima ovárico con pinza monopolar en modo spray", False, "La fulguración difusa destruye masivamente los folículos primordiales causando menopausia precoz o baja respuesta."),
                        ("Realizar ooforectomía izquierda inmediata para asegurar hemostasia completa", False, "Extirpar el ovario entero por sangrado capilar leve es innecesario en una mujer joven con deseo gestacional."),
                        ("Dejar el quiste sin resecar aplicando solo fenestración de 2 mm", False, "Según ESHRE 2022, la fenestración aislada tiene mayor recurrencia que la quistectomía cuidadosa."),
                    ],
                ),
                preg(
                    4,
                    "Mujer de 22 años con dolor agudo derecho de cuatro horas y doppler sugestivo de torsión anexial con quiste de 6 cm. En la laparoscopía observas el anexo derecho aumentado y de coloración azul oscuro. ¿Qué conducta tiene mayor respaldo?",
                    [
                        ("Realizar detorsión conservadora laparoscópica y valorar aspiración o quistectomía selectiva si el tejido no es friable", True, "Más del 90 % de los ovarios macroscópicamente cianóticos recuperan perfusión y función tras la detorsión."),
                        ("Practicar anexectomía derecha inmediata por el color violáceo del ovario", False, "El aspecto oscuro por congestión venosa no equivale a necrosis irreversible."),
                        ("Inyectar trombolítico directo dentro de la arteria ovárica antes de destorcer", False, "No existe indicación y conlleva alto riesgo de hemorragia masiva."),
                        ("Suspender el procedimiento y esperar una segunda laparoscopía diagnóstica en dos semanas", False, "Mantener el anexo torcido sí produce necrosis irreversible."),
                    ],
                ),
                preg(
                    5,
                    "Paciente hemodinámicamente estable de 30 años con embarazo ectópico ampular derecho de 3 cm y actividad cardíaca presente; la trompa izquierda es macroscópicamente sana y desea fertilidad futura. ¿Qué manejo quirúrgico recomiendas?",
                    [
                        ("Salpingectomía laparoscópica derecha con administración de anti-D si es RhD negativa", True, "Con trompa contralateral sana iguala fertilidad intrauterina a salpingostomía y elimina el riesgo de persistencia trofoblástica."),
                        ("Salpingostomía obligatoria omitiendo el seguimiento de beta-hCG postoperatorio", False, "La salpingostomía exige vigilancia semanal obligatoria de beta-hCG por riesgo de 5–15 % de tejido persistente."),
                        ("Dosis única de metotrexato intramuscular ignorando la actividad cardíaca embrionaria", False, "La actividad cardíaca fetal es una contraindicación relativa fuerte por elevada falla del metotrexato."),
                        ("Histerectomía subtotal laparoscópica con conservación de ovarios", False, "Tratamiento totalmente desproporcionado para un ectópico tubárico."),
                    ],
                ),
                preg(
                    6,
                    "Siete días después de una salpingostomía lineal laparoscópica por embarazo ectópico, la beta-hCG sérica baja apenas un 5 % respecto al día de la cirugía. ¿Cuál es el diagnóstico y conducta?",
                    [
                        ("Sospechar persistencia trofoblástica y administrar metotrexato o valorar nueva intervención según estabilidad", True, "Una meseta o descenso inadecuado de beta-hCG indica trofoblasto residual activo con riesgo de rotura tardía."),
                        ("Asumir resolución normal y suspender las mediciones de beta-hCG", False, "Solo la negativización completa descarta persistencia trofoblástica."),
                        ("Indicar progesterona micronizada para sostener el embarazo restante", False, "Un ectópico residual jamás es viable y amenaza la vida materna."),
                        ("Recomendar reposo absoluto esperando dos meses sin controles", False, "El tejido residual puede erosionar y provocar hemoperitoneo súbito."),
                    ],
                ),
                preg(
                    7,
                    "Mujer de 33 años con amenorrea de nueve semanas presenta dolor pélvico y la ecografía muestra cavidad endometrial vacía con saco gestacional lateralizado a >1 cm rodeado de miometrio de 3 mm y línea intersticial positiva. ¿Qué riesgo destaca en esta entidad?",
                    [
                        ("Hemorragia materna masiva y mayor mortalidad al romperse la rica anastomosis entre vasos uterinos y ováricos", True, "El embarazo intersticial o cornual se distiende más tiempo y su rotura es catastrófica, exigiendo manejo hemostático controlado."),
                        ("Evolución espontánea a placenta previa central sin sangrado durante el primer trimestre", False, "No evoluciona a gestación intrauterina normal; el riesgo es la rotura cornual aguda."),
                        ("Inocuidad quirúrgica que permite evacuarlo mediante legrado cervical simple", False, "El legrado uterino no alcanza el trayecto intersticial y puede perforar el cuerno uterino."),
                        ("Resolución garantizada únicamente con reposo y antibióticos orales", False, "Requiere tratamiento médico estrictamente seleccionado o intervención quirúrgica controlada."),
                    ],
                ),
                preg(
                    8,
                    "Mujer de 34 años con embarazo logrado por fertilización in vitro de ocho semanas presenta gestación intrauterina con latido y simultáneamente masa ectópica ampular izquierda rota con hemoperitoneo moderado. ¿Qué error técnico debe evitarse estrictamente en la laparoscopía?",
                    [
                        ("Colocar manipulador intrauterino o indicar metotrexato postoperatorio, pues ambos dañan el embarazo intrauterino viable", True, "En el embarazo heterotópico la meta es extirpar el ectópico protegiendo la cavidad uterina que alberga la gestación deseada."),
                        ("Realizar salpingectomía izquierda laparoscópica con estabilización hemodinámica", False, "Esa es precisamente la conducta indicada."),
                        ("Aspirar el hemoperitoneo para visualizar el pedículo ampular con seguridad", False, "Evacuar sangre permite control hemostático seguro."),
                        ("Administrar inmunoglobulina anti-D si la paciente es RhD negativa", False, "La profilaxis anti-D sigue estando indicada y es segura para el embrión."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Embarazo intersticial derecho con feto vivo en semana nueve",
                "escenario": None,
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Llega a urgencias una mujer de 32 años RhD negativa con dolor en fosa iliaca derecha de seis horas, presión arterial de 106/68 mmHg y frecuencia cardíaca de 102 lpm. La ecografía transvaginal demuestra cavidad vacía, embrión con latido de 145 lpm en el cuerno derecho y manto miometrial de 3 mm con líquido libre escaso. ¿Qué eliges?",
                        "opciones": [
                            {
                                "t": "Hospitalizar, reservar hemoderivados, preparar inmunoglobulina anti-D y realizar manejo laparoscópico hemostático controlado",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Adecuado: la actividad cardíaca, manto fino y taquicardia contraindican esperar respuesta lenta al metotrexato.",
                            },
                            {
                                "t": "Enviar a casa con dosis única de metotrexato intramuscular y cita en 14 días",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Peligro mortal de rotura cornual exsanguinante fuera del hospital.",
                            },
                            {
                                "t": "Realizar aspiración manual endouterina a ciegas en urgencias para evacuar el saco",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Un ectópico intersticial no es accesible por aspiración intrauterina y aumenta el riesgo de perforación masiva.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "En la laparoscopía observas una protrusión violácea de 3.5 cm en el cuerno derecho aún íntegra. ¿Qué paso técnico realizas antes de incidir el miometrio cornual?",
                        "opciones": [
                            {
                                "t": "Avisar a anestesia, infiltrar vasopresina diluida alrededor del cuerno y colocar sutura de contención hemostática proximal",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Correcto. Prevenir la hemorragia antes de abrir la anastomosis uteroovárica salva volumen sanguíneo y visibilidad.",
                            },
                            {
                                "t": "Cortar directamente la parte más tensa del cuerno con tijera fría sin hemostasia previa",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Provoca sangrado torrencial inmediato que ciega el campo laparoscópico.",
                            },
                            {
                                "t": "Administrar oxitocina en bolo de 40 unidades y observar sin intervenir el saco",
                                "ok": False,
                                "ir": "n2",
                                "fb": "No detiene ni evacua un ectópico intersticial y puede precipitar rotura.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Logras evacuar el producto y completar la resección en cuña con reconstrucción miometrial firme en dos capas, sangrado estimado de 150 mL y envío de la pieza en bolsa. ¿Qué medidas finales completas antes y después del alta?",
                        "opciones": [
                            {
                                "t": "Aplicar inmunoglobulina anti-D, confirmar descenso de beta-hCG hasta negativización y aconsejar cesárea programada en embarazos futuros",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Cierre clínico completo: previene isoinmunización, descarta persistencia y cuida la cicatriz cornual futura.",
                            },
                            {
                                "t": "Omitir anti-D porque el saco no estaba roto y prometer parto vaginal sin riesgos futuros",
                                "ok": False,
                                "ir": "n3",
                                "fb": "La paciente RhD negativa requiere anti-D y una cicatriz cornual profunda eleva riesgo de rotura uterina.",
                            },
                            {
                                "t": "Suspender cualquier seguimiento bioquímico de beta-hCG una vez operada",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Siempre debe confirmarse la negativización para descartar restos trofoblásticos cornuales.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje de un embarazo ectópico intersticial complejo: diagnóstico ecográfico preciso, cirugía laparoscópica con hemostasia preventiva, reconstrucción en planos, anti-D y consejería obstétrica futura.",
                    },
                },
            },
            "guias": [
                {
                    "nombre": "ACOG Practice Bulletin No. 193 — Tubal Ectopic Pregnancy",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/29470343/",
                },
                {
                    "nombre": "ACOG Practice Bulletin No. 174 — Evaluation and Management of Adnexal Masses",
                    "anio": 2016,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/27776072/",
                },
                {
                    "nombre": "ACR O-RADS US v2022 — Update from the Ovarian-Adnexal Reporting and Data System US Committee",
                    "anio": 2023,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/37698472/",
                },
                {
                    "nombre": "RCOG Green-top Guideline No. 21 — Diagnosis and Management of Ectopic Pregnancy",
                    "anio": 2016,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/27813249/",
                },
                {
                    "nombre": "ESHRE Guideline: Endometriosis (manejo conservador de endometrioma y fertilidad)",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/35350465/",
                },
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ------------------------------------------------------------------
        # TEMA 5: Prevención y manejo de complicaciones en cirugía endoscópica
        # ------------------------------------------------------------------
        {
            "esquema": 1,
            "slug": "gyo-r3-b3-complicaciones-cirugia-endoscopica",
            "numero": 5,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Prevención y manejo de complicaciones en cirugía endoscópica",
            "subtitulo": "Entrada laparoscópica segura, física electroquirúrgica y lesiones térmicas ureterales o intestinales, sobrecarga hídrica con hiponatremia en histeroscopía y protocolo de embolia gaseosa por dióxido de carbono",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tablero de seguridad integral en endoscopía ginecológica: acceso laparoscópico en Palmer o Hasson, mecanismos de falla electroquirúrgica y daño térmico oculto, reconocimiento temprano de trauma ureteral e intestinal, sobrecarga hídrica histeroscópica y maniobra de Durant ante embolia gaseosa",
            "preguntaInicial": "A las 72 horas de una histerectomía laparoscópica aparentemente sin incidentes, la paciente regresa con febrícula, taquicardia de 118 lpm y dolor abdominal difuso progresivo; y en otra sala, durante una histeroscopía quirúrgica, el capnógrafo desploma súbitamente el CO2 espirado de 36 a 12 mmHg con hipotensión. ¿Cómo explicas y manejas ambos escenarios desde los principios de física energética y fisiopatología endoscópica?",
            "resumen": {
                "intro": "Alrededor de la mitad de las complicaciones graves de la laparoscopía ocurren durante el primer acceso abdominal, mientras que otro bloque crítico se deriva de lesiones térmicas inadvertidas, sobrecarga hídrica histeroscópica o embolia gaseosa venosa. Para el residente de tercer año, dominar la prevención activa y el reconocimiento rápido transforma eventos potencialmente mortales en incidentes diagnosticados y reparados de inmediato. Toda evolución postoperatoria atípica durante los primeros días exige descartar una perforación térmica oculta hasta demostrar lo contrario.",
                "secciones": [
                    {
                        "titulo": "Acceso laparoscópico seguro y prevención de lesiones de entrada",
                        "rotulos": [
                            "Selección de técnica de entrada",
                            "Punto de Palmer en alto riesgo",
                            "Verificación real con aguja de Veress",
                            "Entrada de trocares y trauma vascular",
                        ],
                        "figura": fig_svg(
                            "gyo-r3-b3-svg-complicaciones-endoscopia",
                            "Panel de control de crisis en cirugía endoscópica: acceso laparoscópico seguro, mecanismos de lesión térmica, algoritmo urinario/intestinal y respuesta inmediata a embolia gaseosa.",
                        ),
                        "puntos": [
                            "Ninguna técnica de entrada (cerrada con aguja de Veress, abierta de Hasson o entrada óptica directa) ha demostrado superioridad absoluta para eliminar todas las complicaciones en la población general. La elección se basa en el entrenamiento del cirujano, el índice de masa corporal, las cicatrices previas y el tamaño uterino, manteniendo siempre estabilización de la pared abdominal y dirección controlada. Las guías destacan que familiarizarse con al menos dos técnicas alternativas reduce improvisaciones ante una entrada fallida o anatomía inesperada.",
                            "En pacientes con cirugías previas por laparotomía media, antecedente de peritonitis, hernia umbilical, útero muy grande (>14 semanas) o sospecha de adherencias densas, debe preferirse el punto de Palmer (cuadrante superior izquierdo, tres centímetros debajo del reborde costal en la línea medioclavicular). Antes de puncionar es indispensable descomprimir el estómago con sonda orogástrica y descartar esplenomegalia. Tras tres intentos fallidos en un mismo sitio se recomienda abandonar esa vía y cambiar de técnica o punto anatómico.",
                            "Con la aguja de Veress se mantiene la mesa completamente horizontal antes de aplicar Trendelenburg, ingresando a 45 grados hacia la pelvis en delgadas y cerca de 90 grados en obesidad. El indicador más confiable de colocación intraperitoneal correcta es una presión inicial de insuflación menor de 10 milímetros de mercurio (preferiblemente 5 a 8 mmHg) tras verificar ausencia de sangre o contenido intestinal al aspirar. Mantener la piel traccionada perpendicularmente evita empujar la pared hacia los grandes vasos retroperitoneales.",
                            "Los trocares accesorios laterales se colocan siempre bajo visión directa identificando por transiluminación y visión peritoneal los vasos epigástricos inferiores (situados laterales al ligamento umbilical lateral) para evitar hematomas masivos de pared. Si ocurre una lesión de aorta o cava al entrar, jamás debe retirarse la aguja o el trocar de inmediato sin control vascular listo: se mantiene firme como referencia y se solicita cirugía vascular urgente realizando laparotomía media. Al finalizar la cirugía también deben retirarse los trocares bajo visión directa para confirmar ausencia de sangrado parietal.",
                        ],
                    },
                    {
                        "titulo": "Principios de electrocirugía y mecanismos de lesiones térmicas ocultas",
                        "rotulos": [
                            "Corte frente a coagulación y energía avanzada",
                            "Acoplamiento directo y fallo de aislamiento",
                            "Acoplamiento capacitivo en trocares",
                            "Estrategias de mitigación en quirófano",
                        ],
                        "puntos": [
                            "El modo corte emplea voltaje bajo y continuo que vaporiza células con mínima dispersión térmica lateral; en cambio, el modo coagulación utiliza alto voltaje pulsado con mucho mayor calor lateral y carbonización. Las pinzas bipolares avanzadas y los dispositivos ultrasónicos limitan significativamente la corriente a través de la paciente, aunque las hojas ultrasónicas conservan calor residual capaz de quemar asas intestinales al contacto inmediato. Esperar unos segundos o enfriar ligeramente la hoja antes de tocar estructuras nobles previene quemaduras por contacto inadvertido.",
                            "Las lesiones electroquirúrgicas no vistas nacen de cuatro mecanismos principales: extensión térmica lateral por exceso de tiempo o potencia, acoplamiento directo (contacto accidental de un instrumento activo con otro metálico no aislado cerca del intestino), fallo de aislamiento (grietas invisibles en la vaina del instrumento que descargan energía fuera del campo visual) y acoplamiento capacitivo.",
                            "El acoplamiento capacitivo ocurre cuando un instrumento monopolar cruza a través de una camisa híbrida (tubo metálico con fijador plástico en la piel) que acumula energía y la descarga hacia una víscera cercana si no llega a tierra. Usar sistemas completamente plásticos o completamente metálicos, así como monitoreo activo de electrodos, evita este fenómeno. La activación en circuito abierto (presionar el pedal antes de tocar tejido) multiplica el voltaje y favorece arcos eléctricos destructivos.",
                            "Para minimizar riesgos térmicos se recomienda usar siempre la menor potencia eficaz, activar solo con la punta metálica completamente visible, evitar colocar instrumentos sobre asas o uréteres inmediatamente después de disparar, revisar el aislamiento plástico antes de cada caso y recordar que la placa de retorno debe adherirse limpia y seca sobre una masa muscular amplia. Además, resulta prudente retirar la cámara un segundo si se acumula humo denso para no activar nunca a ciegas.",
                        ],
                    },
                    {
                        "titulo": "Lesiones del tracto urinario: detección intraoperatoria y reparación",
                        "rotulos": [
                            "Sitios vulnerables vesicales y ureterales",
                            "Valor de la cistoscopía AAGL",
                            "Reparación de cistotomía según localización",
                            "Lesión ureteral mecánica vs térmica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-electrolitos",
                            "Seguimiento analítico urgente de creatinina, potasio y sodio séricos tanto ante sospecha de fístula o lesión urinaria oculta como ante sobrecarga hídrica con hiponatremia histeroscópica.",
                        ),
                        "puntos": [
                            "Las lesiones vesicales ocurren sobre todo en el espacio vesicouterino durante disección tras cesáreas previas o durante la colpotomía; las ureterales predominan en tres puntos anatómicos: cruce del ligamento infundibulopélvico, cruce con la arteria uterina y ángulo lateral de la cúpula vaginal o ligamento uterosacro.",
                            "Hasta tres cuartas partes de las lesiones ureterales pasan inadvertidas durante la cirugía inicial si no se sospechan. La guía práctica de la AAGL respalda la cistoscopía intraoperatoria (con azul de metileno, fluoresceína o fenazopiridina según disponibilidad) para confirmar integridad de la mucosa vesical y salida bilateral rítmica de orina desde los meatos ureterales.",
                            "Una cistotomía intraperitoneal de la cúpula alejada del trígono se repara por vía laparoscópica en dos capas absorbibles (poliglactina 910 o equivalente 2-0 o 3-0) sin tensión, comprobando estanqueidad con 250 a 300 mililitros de solución salina teñida y dejando sonda Foley continua de siete a diez días (con cistografía previa al retiro en casos complejos). Cualquier defecto en el trígono o cerca de los meatos exige evaluación urológica. La reparación inmediata intraoperatoria tiene tasa de éxito superior al 95 por ciento sin secuelas.",
                            "Una ligadura o sección ureteral limpia distal detectada al instante suele requerir ureteroneocistostomía (o anastomosis término-terminal con catéter doble J si es más alta). Las quemaduras térmicas tardías suelen manifestarse entre cinco y catorce días después con fiebre, lumbalgia, íleo, ascitis urinaria o fístula ureterovaginal; el estudio de elección es la tomografía abdominopélvica con fase excretora. Ante sospecha de urinoma o fuga urinaria también debe medirse creatinina en el líquido drenado.",
                        ],
                    },
                    {
                        "titulo": "Lesiones intestinales: reconocimiento agudo frente a perforación térmica tardía",
                        "rotulos": [
                            "Lesión por entrada vs energía térmica",
                            "Reparación primaria según severidad",
                            "Cronología de presentación tardía",
                            "Signos de alarma y conducta urgente",
                        ],
                        "puntos": [
                            "Las perforaciones intestinales mecánicas durante la entrada suelen reconocerse de inmediato si se inspecciona todo el cuadrante bajo la aguja o el trocar; en cambio, las quemaduras térmicas pueden mostrarse inicialmente apenas como una pequeña mancha blanquecina o nacarada en la serosa que progresa a necrosis y perforación completa varios días después.",
                            "Un daño seroso superficial no térmico puede reforzarse con puntos seromusculares absorbibles; una enterotomía pequeña y limpia de intestino delgado detectada en el acto con escasa contaminación se repara en dos planos transversales con apoyo quirúrgico. Lesiones extensas (>50 % de la circunferencia), daño térmico amplio con bordes desvitalizados o perforación colónica contaminada requieren resección segmentaria o derivación según valoración de cirugía general. En lesiones térmicas focales dudosas conviene recortar los márgenes hasta tejido sangrante viable o consultar inmediatamente al cirujano general.",
                            "La cronología clínica ayuda a orientar el mecanismo: las perforaciones mecánicas no advertidas provocan dolor peritoneal y sepsis en las primeras 24 a 48 horas, mientras que las perforaciones térmicas tardías por necrosis suelen manifestarse entre los tres y diez días postoperatorios (con pico clásico entre 48–72 horas y una semana).",
                            "Un principio fundamental de seguridad dictamina que toda paciente cuya evolución no mejora de forma clara a las 24–48 horas tras laparoscopía, o que presenta taquicardia sostenida, leucopenia o leucocitosis, fiebre o íleo progresivo, tiene una lesión intestinal oculta hasta demostrar lo contrario mediante tomografía contrastada y reexploración precoz. Postergar la decisión por falsas mejorías analgésicas constituye la principal causa prevenible de mortalidad.",
                        ],
                    },
                    {
                        "titulo": "Sobrecarga hídrica e hiponatremia en histeroscopía: manejo integrado",
                        "rotulos": [
                            "Prevención por balance automatizado",
                            "Diferencia entre sobrecarga e hiponatremia",
                            "Criterios para salina hipertónica al 3 %",
                            "Riesgo de mielinólisis osmótica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "Monitorización perioperatoria intensiva en complicaciones mayores: control capnográfico continuo, soporte respiratorio avanzado y vigilancia hemodinámica en terapia intermedia o intensiva.",
                        ),
                        "puntos": [
                            "La prevención en histeroscopía descansa en tres barreras: preferir equipos bipolares con medio isotónico siempre que sea posible, mantener la presión intrauterina mínima útil y vigilar el déficit acumulado con sistemas automatizados deteniendo el caso al llegar a 1,000 mL (hipotónico), 2,500 mL (isotónico) o 750–1,000 mL en comorbilidad.",
                            "Mientras los medios hipotónicos libres de electrolitos (glicina al 1.5 %, sorbitol al 3 %) desencadenan hiponatremia dilucional, hipoosmolalidad y edema cerebral agudo con cefalea, bradicardia y convulsiones, las soluciones isotónicas (salina al 0.9 %) precipitan sobrecarga circulatoria con edema agudo pulmonar, estertores, aumento de presión de la vía aérea e hipoxemia.",
                            "Si se presenta hiponatremia aguda sintomática grave (alteración neurológica, vómito incoercible o convulsiones con sodio sérico frecuentemente <125 mEq/L), se suspende el procedimiento y se administra bolo controlado de solución salina hipertónica al 3 % (por ejemplo, 100 mililitros IV en 10 minutos, repetible bajo vigilancia en terapia intensiva si persisten síntomas) junto con soporte ventilatorio. El monitoreo electrolítico se repite cada dos a cuatro horas durante la fase aguda para ajustar el ritmo de corrección con precisión.",
                            "El objetivo inicial es elevar el sodio rápidamente de 4 a 6 mEq/L para revertir el edema cerebral agudo sin exponer posteriormente a sobrecorrección crónica superior a 6–8 mEq/L en 24 horas que cause desmielinización osmótica. La sobrecarga pulmonar isotónica se trata con oxígeno, elevación de cabecera y furosemida intravenosa evaluando diuresis y balance.",
                        ],
                    },
                    {
                        "titulo": "Embolia gaseosa venosa por CO2 o aire: crisis de segundo a segundo",
                        "rotulos": [
                            "Mecanismo en laparoscopía e histeroscopía",
                            "Reconocimiento capnográfico instantáneo",
                            "Protocolo inmediato y maniobra de Durant",
                            "Reanimación y prevención técnica",
                        ],
                        "puntos": [
                            "La embolia gaseosa ocurre cuando el dióxido de carbono del neumoperitoneo (o peor aún, aire ambiente poco soluble introducido al purgar mangueras o con dilataciones repetidas en histeroscopía) penetra directamente a senos venosos miometriales abiertos o a un vaso grande puncionado, formando un tapón gaseoso en la aurícula y ventrículo derechos que bloquea el gasto cardíaco. El diagnóstico diferencial inmediato incluye hemorragia masiva súbita, anafilaxia farmacológica, neumotórax a tensión y embolia pulmonar trombótica aguda.",
                            "El signo más temprano y sensible es el desplome súbito del CO2 espirado (ETCO2) en la capnografía (a veces precedido de un alza fugaz si es CO2), seguido rápidamente de hipotensión severa, taquicardia, desaturación arterial, arritmias y el clásico soplo cardíaco «en rueda de molino». La ecocardiografía transesofágica es el método más sensible si está disponible. Paralelamente, la caída de la saturación y la dilatación aguda de cavidades derechas exigen coordinación estrecha en voz alta con el equipo de anestesiología para acelerar la reanimación y el soporte vasopresor.",
                            "Ante la sospecha se detiene de inmediato la insuflación o irrigación, se desinfla el neumoperitoneo y se retira el histeroscopio ocluyendo la entrada vaginal con gasa húmeda. Se coloca a la paciente en maniobra de Durant (decúbito lateral izquierdo con Trendelenburg leve) para atrapar las burbujas en el vértice del ventrículo derecho y liberar el tracto de salida pulmonar; además se administra oxígeno al 100 % y se solicita código azul.",
                            "En caso de colapso circulatorio se inicia reanimación cardiopulmonar inmediata y puede intentarse aspiración de gas si existe catéter venoso central en aurícula derecha. La prevención exige purgar completamente las mangueras de aire antes de iniciar la histeroscopía, mantener la cabeza sin Trendelenburg extremo con útero abierto y jamás comenzar insuflación rápida ante duda de colocación vascular de la aguja de Veress. Documentar en lista de verificación que las líneas fueron purgadas y la presión está limitada evita la mayoría de los eventos.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Reconocimiento y acción inmediata ante complicaciones endoscópicas",
                    "columnas": ["Complicación aguda", "Signo pivote de alarma", "Acción en los primeros minutos", "Error fatal a evitar"],
                    "filas": [
                        ["Lesión vascular de entrada", "Sangre en Veress o choque brusco", "Mantener aguja/trocar fijo y abrir línea media", "Retirar trocar a ciegas sin control"],
                        ["Quemadura térmica intestinal", "Fiebre/taquicardia 48 h–10 días", "Tomografía contrastada y reexploración", "Atribuir dolor progresivo a gases"],
                        ["Hiponatremia histeroscópica", "Déficit >=1 L glicina y agitación", "Parar cirugía y salina hipertónica al 3 %", "Infundir agua libre o glucosa al 5 %"],
                        ["Embolia gaseosa venosa", "Caída abrupta de ETCO2 e hipotensión", "Cortar gas, Durant, O2 al 100 %", "Seguir insuflando para «ver mejor»"],
                    ],
                },
                "banderas_rojas": [
                    "Caída abrupta del ETCO2 acompañada de hipotensión, arritmia o desaturación en laparoscopía o histeroscopía: asumir embolia gaseosa venosa e iniciar protocolo de Durant y oxígeno al 100 % de inmediato.",
                    "Retorno de sangre roja por la aguja de Veress o hipotensión súbita durante el ingreso primario: lesión vascular mayor; no retirar la aguja, llamar a cirugía vascular y preparar laparotomía media.",
                    "Taquicardia persistente, febrícula, íleo o deterioro clínico a las 24–72 horas de una laparoscopía: sospechar perforación intestinal o lesión térmica oculta hasta descartarla con tomografía y revisión.",
                    "Lumbalgia unilateral, fiebre o elevación aguda de creatinina en los primeros 14 días tras cirugía pélvica: probable lesión u obstrucción ureteral térmica.",
                    "Presencia de burbujas en las mangueras de irrigación histeroscópica o múltiples reinserciones cervicales en Trendelenburg: altísimo riesgo de embolia de aire ambiente (más letal que CO2).",
                    "Acoplamiento capacitivo o fallo de aislamiento en instrumental monopolar viejo: causa quemaduras intestinales graves fuera del ángulo visual de la cámara.",
                ],
                "perlas": [
                    "La presión de apertura inicial menor de 10 mmHg es el indicador más fiable de colocación intraperitoneal adecuada de la aguja de Veress.",
                    "El punto de Palmer con sonda orogástrica previa salva vidas en pacientes con cicatrices medias previas, úteros mayores a 14 semanas o sospecha de adherencias densas.",
                    "La quemadura térmica intestinal suele pasar silenciosa durante el acto y presentarse entre el día tres y el diez; ante cualquier evolución atípica, desconfía y estudia temprano.",
                    "En histeroscopía el aire ambiente es mucho más peligroso que el CO2 porque es muy poco soluble en sangre; purga siempre las líneas antes de conectar al paciente.",
                    "La maniobra de Durant (decúbito lateral izquierdo y Trendelenburg) desplaza la burbuja de gas lejos del tracto de salida del ventrículo derecho.",
                    "La cistoscopía intraoperatoria recomendada por AAGL permite reparar una lesión urinaria en minutos dentro de la misma cirugía evitando fístulas tardías.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque con el tema que protege directamente vidas en el quirófano: prevención y manejo de complicaciones endoscópicas. Aquí gana quien anticipa el riesgo antes del primer corte y reacciona en segundos cuando el monitor avisa.",
                "puentes": [
                    "El primer minuto es decisivo: elegir entre Palmer, Hasson o entrada visual y verificar presión menor de 10 mmHg evita la mitad de las catástrofes.",
                    "Al usar energía, recordar los cuatro mecanismos de daño térmico —lateral, directo, aislamiento y capacitivo— evita quemaduras fuera de cámara.",
                    "En el tracto urinario, una cistoscopía a tiempo convierte una lesión grave en una reparación limpia durante la misma anestesia.",
                    "Frente al intestino, la trampa está en los días siguientes: toda paciente que empeora o mantiene taquicardia merece imagen y sospecha inmediata.",
                    "En histeroscopía, respetar topes hídricos previene crisis; pero si surge hiponatremia sintomática grave, la salina hipertónica al 3 % actúa en minutos.",
                    "Por último, ante un desplome súbito del ETCO2 no se discute: corta el gas, ocluye, maniobra de Durant y oxígeno al 100 %.",
                ],
                "cierre": "Recuerda la máxima de oro del endoscopista maduro: si el postoperatorio de una laparoscopía no mejora día con día, busca una lesión oculta; y si en el monitor cae el ETCO2 en picada, actúa ya por embolia gaseosa.",
            },
            "tarjetas": [
                card(
                    "¿Cuál es la localización anatómica exacta del punto de Palmer y qué precaución previa obligatoria requiere?",
                    "Cuadrante superior izquierdo, 3 cm bajo el reborde costal en línea medioclavicular; exige descompresión gástrica previa con sonda orogástrica.",
                ),
                card(
                    "Con aguja de Veress, ¿qué parámetro cuantitativo confirma de forma más confiable una colocación intraperitoneal segura?",
                    "Una presión inicial de insuflación inferior a 10 mmHg (habitualmente 5–8 mmHg) tras aspiración negativa.",
                ),
                card(
                    "Si ocurre una probable lesión de aorta o cava al insertar un trocar o aguja primaria, ¿qué acción inmediata debe evitarse?",
                    "Retirar el trocar o la aguja de forma ciega; debe mantenerse fijo como referencia hemostática mientras se abre laparotomía media y llega cirugía vascular.",
                ),
                card(
                    "¿Qué diferencia física explica que el modo coagulación monopolar cause más daño térmico lateral que el modo corte puro?",
                    "La coagulación utiliza voltaje muy alto y pulsado con mayor calor lateral y carbonización; el corte emplea voltaje bajo y continuo.",
                ),
                card(
                    "¿En qué consiste el acoplamiento capacitivo durante la cirugía laparoscópica monopolar?",
                    "En la acumulación de corriente sobre un trocar híbrido (camisa metálica con anillo plástico aislante) que luego se descarga a vísceras cercanas.",
                ),
                card(
                    "¿Cuáles son los tres sitios anatómicos más vulnerables a lesión ureteral durante cirugía ginecológica laparoscópica?",
                    "El cruce con el ligamento infundibulopélvico, el cruce con la arteria uterina y el ángulo lateral de la cúpula vaginal o ligamento uterosacro.",
                ),
                card(
                    "¿Qué prueba diagnóstica de elección identifica una fístula o lesión térmica ureteral tardía a los 7–10 días postoperatorios?",
                    "Tomografía abdominopélvica contrastada con fase excretora (urotomografía).",
                ),
                card(
                    "¿En qué intervalo temporal típico suele manifestarse una perforación intestinal térmica tardía tras laparoscopía?",
                    "Habitualmente entre los 3 y 10 días postoperatorios (pico frecuente 48–72 horas a una semana) con dolor, taquicardia, fiebre o íleo.",
                ),
                card(
                    "¿Qué volumen y duración de sonda Foley se recomienda tras reparar laparoscópicamente una cistotomía de la cúpula vesical en dos planos?",
                    "Sonda Foley de drenaje continuo durante 7 a 10 días tras verificar estanqueidad con 250–300 mL de solución teñida.",
                ),
                card(
                    "¿Cuál es el signo de monitoreo más temprano y sensible de una embolia gaseosa venosa aguda durante laparoscopía o histeroscopía?",
                    "La caída abrupta y sostenida del CO2 espirado (ETCO2) en la capnografía, seguida de hipotensión, taquicardia e hipoxemia.",
                ),
                card(
                    "¿En qué posición exacta consiste la maniobra de Durant indicada ante sospecha de embolia gaseosa venosa?",
                    "Decúbito lateral izquierdo con posición de Trendelenburg leve para retener burbujas en el vértice del ventrículo derecho lejos del tracto de salida pulmonar.",
                ),
                card(
                    "¿Por qué una embolia de aire ambiente en histeroscopía es más peligrosa que una embolia por CO2 puro?",
                    "Porque el nitrógeno del aire ambiente es muchísimo menos soluble en sangre que el dióxido de carbono, persistiendo más tiempo en el ventrículo derecho y circulación pulmonar.",
                ),
            ],
            "preguntas": [
                preg(
                    1,
                    "Mujer con antecedente de dos laparotomías medias infra- y supraumbilicales por peritonitis complicada y útero miomatoso de 16 semanas. ¿Qué sitio y medida previa eliges para el acceso laparoscópico inicial?",
                    [
                        ("Sonda orogástrica previa y entrada en el punto de Palmer (cuadrante superior izquierdo) descartando esplenomegalia", True, "Evita la zona periumbilical de alto riesgo adherencial y protege contra perforación gástrica incidental."),
                        ("Entrada cerrada umbilical clásica con aguja de Veress a 90 grados sin sonda gástrica", False, "Elevadísimo riesgo de perforar asas intestinales fijas a la cicatriz media previa o el fondo uterino."),
                        ("Punción en línea media suprapúbica con trocar de 12 mm a ciegas", False, "Un útero de 16 semanas y la vejiga ocupan la pelvis suprapúbica."),
                        ("No requiere ninguna precaución porque el útero protege a los intestinos", False, "Al contrario, desplaza las asas y complica el acceso umbilical."),
                    ],
                ),
                preg(
                    2,
                    "Al introducir la aguja de Veress en una paciente delgada, ¿cuál de los siguientes datos te garantiza mejor que estás en cavidad peritoneal libre antes de elevar el flujo de CO2?",
                    [
                        ("Presión inicial de insuflación menor de 10 mmHg tras aspiración negativa de sangre o contenido intestinal", True, "La presión inicial baja es el indicador más fiable de ubicación intraperitoneal correcta; cifras altas obligan a recolocar."),
                        ("Sensación táctil subjetiva de haber escuchado dos chasquidos", False, "Los chasquidos pueden ocurrir al cruzar fascias o entrar al espacio preperitoneal o epiplón."),
                        ("Aumento rápido de la presión a 22 mmHg con flujo mínimo de un litro por minuto", False, "Presión alta inmediata indica punta en espacio preperitoneal, pared, adherencia o víscera."),
                        ("Salida de burbujas rojas oscuras por la válvula de la aguja", False, "Sangre por la aguja alerta de posible punción vascular mayor o mesentérica."),
                    ],
                ),
                preg(
                    3,
                    "Durante una disección pélvica con gancho monopolar introducido por un trocar híbrido (tubo metálico con rosca plástica), aparece una quemadura puntiforme en un asa ileal alejada de la punta activa. ¿Cuál es el mecanismo más probable?",
                    [
                        ("Acoplamiento capacitivo del trocar híbrido descargando corriente acumulada hacia el intestino", True, "La interfaz metal-plástico actúa como condensador que retiene corriente monopolar y la libera al tocar una víscera."),
                        ("Hipotermia del dióxido de carbono inhalado desde la válvula", False, "El gas frío no produce quemaduras eléctricas focales."),
                        ("Falta de ventilación mecánica por el anestesiólogo", False, "No tiene relación con lesiones eléctricas a distancia."),
                        ("Reacción alérgica local a la poliglactina de la sutura", False, "No explica una escara térmica aguda intraoperatoria."),
                    ],
                ),
                preg(
                    4,
                    "A los cuatro días de una HTL complicada, una mujer de 49 años consulta por fiebre de 38.4 °C, taquicardia de 114 lpm, distensión abdominal y dolor progresivo con leucocitosis de 16,500. ¿Cuál es tu sospecha prioritaria?",
                    [
                        ("Lesión intestinal térmica tardía o perforación oculta; solicitar tomografía contrastada y valoración quirúrgica urgente", True, "Entre los días 3 y 10 post-HTL, la evolución clínica atípica obliga a descartar perforación térmica antes que dar analgésicos."),
                        ("Dolor de hombro típico por gas residual que cede con caminar", False, "El CO2 residual se absorbe en 24–48 horas y no causa fiebre, taquicardia ni leucocitosis marcada."),
                        ("Estreñimiento benigno postoperatorio; indicar laxante oral y alta", False, "Retrasar el estudio de una peritonitis fecal aumenta severamente la mortalidad."),
                        ("Cistitis simple sin necesidad de estudios de imagen", False, "La distensión abdominal progresiva y la taquicardia exigen descartar patología intraperitoneal grave."),
                    ],
                ),
                preg(
                    5,
                    "Durante una histeroscopía operatoria para miomectomía, el anestesiólogo avisa que el ETCO2 cayó abruptamente de 35 a 11 mmHg, la presión bajó a 70/40 mmHg y se ausculta un soplo áspero precordial. ¿Qué secuencia inmediata ejecutas?",
                    [
                        ("Suspender irrigación, retirar histeroscopio ocluyendo vagina, maniobra de Durant (lateral izquierdo/Trendelenburg), O2 al 100 % y código azul", True, "Acción estándar inmediata frente a embolia gaseosa venosa masiva para destrabar el tracto de salida del ventrículo derecho."),
                        ("Subir la presión de la bomba histeroscópica a 160 mmHg para identificar el vaso sangrante", False, "Aumenta de forma letal la entrada de gas o aire hacia la circulación venosa."),
                        ("Colocar a la paciente sentada en posición semifowler alta para mejorar la respiración", False, "La posición erguida favorece el paso de burbujas hacia la circulación pulmonar y cerebral."),
                        ("Aplicar atropina en bolo y esperar cinco minutos sin detener la cirugía", False, "Detener la entrada de gas es indispensable en los primeros segundos."),
                    ],
                ),
                preg(
                    6,
                    "Mujer sometida a HTL acude al día nueve con fiebre leve, dolor en flanco derecho, salida acuosa continua por vagina y creatinina que pasó de 0.7 a 1.5 mg/dL. ¿Qué estudio confirma mejor el diagnóstico sospechado?",
                    [
                        ("Tomografía abdominopélvica contrastada con fase excretora (urotomografía) para descartar lesión térmica ureteral o fístula ureterovaginal", True, "Permite visualizar fuga de contraste ureteral, urinoma retroperitoneal e hidronefrosis con precisión anatómica."),
                        ("Radiografía simple de tórax en bipedestación", False, "No evalúa el trayecto ureteral ni distingue fístula urinaria."),
                        ("Cultivo vaginal simple esperando tres días el resultado antes de actuar", False, "No diagnostica ni resuelve una fístula u obstrucción ureteral aguda."),
                        ("Ecografía tiroidea con Doppler color", False, "No guarda relación clínica alguna con el caso."),
                    ],
                ),
                preg(
                    7,
                    "Al reparar una cistotomía intraperitoneal de 2 cm en la cúpula vesical (lejos del trígono y meatos ureterales) durante una laparoscopía, ¿qué técnica es adecuada?",
                    [
                        ("Cierre laparoscópico hermético en dos capas con sutura absorbible, prueba de estanqueidad con 250–300 mL de salina teñida y sonda Foley 7–10 días", True, "Reparación definitiva segura cuando los meatos ureterales están íntegros y fuera de la lesión."),
                        ("Dejar el defecto vesical abierto confiando en que una sonda Foley de 24 horas lo cerrará", False, "Un defecto intraperitoneal de 2 cm no cierra solo en un día y produce ascitis urinaria y peritonitis."),
                        ("Utilizar grapas metálicas no absorbibles sobre la mucosa vesical", False, "El material no absorbible dentro de la vejiga forma cálculos urinarios crónicos e infecciones."),
                        ("Colocar únicamente un parche de epiplón sin suturar la mucosa ni la muscular", False, "No garantiza hermeticidad ni cicatrización urinaria adecuada."),
                    ],
                ),
                preg(
                    8,
                    "Durante una entrada primaria laparoscópica en paciente muy delgada, al colocar el trocar umbilical sale sangre arterial roja pulsátil intensa y la presión cae a 65/35 mmHg. ¿Cuál es la acción salvavidas correcta?",
                    [
                        ("Dejar el trocar fijo en posición para contención parcial, pedir laparotomía media inmediata, activar transfusión masiva y convocar cirugía vascular", True, "Mantener el trocar guía el sitio lesionado y evita que se desangre libremente al retroperitoneo mientras se abre para control vascular."),
                        ("Retirar rápidamente el trocar, suturar la piel y aplicar compresión digital sobre el ombligo en recuperación", False, "Cerrar la piel con una aorta o ilíaca rota conduce a muerte rápida por hemoperitoneo masivo."),
                        ("Insuflar más CO2 a 25 mmHg para localizar laparoscópicamente el agujero arterial", False, "Induce embolia gaseosa venosa masiva sobre una lesión vascular abierta."),
                        ("Administrar ácido tranexámico oral y repetir signos vitales en media hora", False, "Emergencia vascular extrema que exige laparotomía inmediata."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Crisis múltiple: acceso difícil y sospecha de embolia gaseosa",
                "escenario": None,
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Programas una laparoscopía en una mujer de 43 años con una laparotomía media previa por apendicitis perforada y útero de 15 semanas. Tu equipo sugiere entrada umbilical cerrada directa. ¿Qué decides?",
                        "opciones": [
                            {
                                "t": "Colocar sonda orogástrica y realizar entrada segura en punto de Palmer verificando presión inicial <10 mmHg antes de elevar el flujo",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Adecuado: reduce drásticamente el riesgo de lesionar asas adheridas a la cicatriz media o el útero grande.",
                            },
                            {
                                "t": "Insistir en trocar umbilical ciego a 90 grados para no dejar una incisión extra de cinco milímetros",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Ante cicatriz media séptica y útero grande, la entrada umbilical ciega es de altísimo riesgo visceral.",
                            },
                            {
                                "t": "Entrar en fosa iliaca izquierda sin sonda gástrica e insuflar de inmediato a 20 mmHg",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Riesgo de lesión gástrica, colónica y respuesta hemodinámica adversa por presión elevada.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Durante una cirugía combinada posterior con histeroscopía (después de reiniciar irrigación tras un cambio de bolsa mal purgada), anestesia grita que el ETCO2 cayó de 37 a 12 mmHg y la presión descendió a 68/40 mmHg. ¿Cuál es tu acción en los primeros 10 segundos?",
                        "opciones": [
                            {
                                "t": "Suspender irrigación, retirar histeroscopio ocluyendo vagina, poner a la paciente en maniobra de Durant, O2 al 100 % y activar código de emergencia",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Respuesta correcta de segundo a segundo ante embolia gaseosa venosa por aire ambiente o CO2.",
                            },
                            {
                                "t": "Elevar la presión de irrigación para comprobar si hay hemorragia endometrial y terminar el corte",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Empeora el volumen de aire embolizado causando paro cardíaco inmediato.",
                            },
                            {
                                "t": "Sentar a la paciente a 60 grados y administrar diurético intravenoso pensando en edema pulmonar",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Sentarla favorece migración del émbolo; la clínica súbita con caída de ETCO2 exige maniobra de Durant.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "La paciente recupera estabilidad hemodinámica y en la laparoscopía revisada al día cuatro refiere febrícula de 38.3 °C, taquicardia de 112 lpm y dolor difuso creciente tras haberse usado energía monopolar con trocar híbrido. ¿Qué paso decides?",
                        "opciones": [
                            {
                                "t": "No atribuirlo a gases residuales: solicitar tomografía abdominopélvica contrastada de urgencia y evaluación quirúrgica por sospecha de lesión térmica intestinal",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Cierre perfecto de seguridad: la evolución atípica postlaparoscopía exige descartar perforación térmica oculta sin demora.",
                            },
                            {
                                "t": "Indicar paracetamol y alta a casa pidiendo regresar en siete días si continúa la fiebre",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Riesgo severo de peritonitis y choque séptico no diagnosticado.",
                            },
                            {
                                "t": "Administrar un laxante estimulante y sonda nasogástrica sin estudios de imagen ni laboratorios",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Enmascara la urgencia sin confirmar ni tratar una posible perforación intestinal.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la gestión integral de seguridad en endoscopía ginecológica: acceso seguro en Palmer, respuesta inmediata ante embolia gaseosa con maniobra de Durant y detección temprana de perforación térmica intestinal.",
                    },
                },
            },
            "guias": [
                {
                    "nombre": "AAGL Practice Guidelines for Intraoperative Cystoscopy in Laparoscopic Hysterectomy",
                    "anio": 2012,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/22748947/",
                },
                {
                    "nombre": "BSGE/ESGE Guideline on Management of Fluid Distension Media in Operative Hysteroscopy",
                    "anio": 2016,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/28003797/",
                },
                {
                    "nombre": "AAGL Practice Report: Practice Guidelines for the Management of Hysteroscopic Distending Media",
                    "anio": 2013,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/23465255/",
                },
                {
                    "nombre": "Park EY et al. — Carbon dioxide embolism during laparoscopic surgery (Yonsei Medical Journal)",
                    "anio": 2012,
                    "url": "https://doi.org/10.3349/ymj.2012.53.3.459",
                },
                {
                    "nombre": "AAGL — Demonstration of Safe Entry Techniques for Laparoscopy",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32871275/",
                },
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(3, build_lessons(), anio="R3")
