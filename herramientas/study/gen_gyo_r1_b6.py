"""Generador de Ginecología y Obstetricia R1 Bloque 6: Cirugía Obstétrica y Ginecológica Básica del R1.
Produce apps/study/galeria/gyo-r1-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r1-b6-svg-tecnica-gyo",
        "Principios de técnica quirúrgica en ginecoobstetricia",
        "Incisiones abdominales · Hemostasia y uréter · Suturas USP · Cierre por planos basado en evidencia",
        [
            (
                "INCISIONES",
                "Pfannenstiel, Joel-Cohen y media infraumbilical",
                "Pfannenstiel cosmética y firme; Joel-Cohen disección roma más rápida; media infraumbilical en urgencia o exploración amplia.",
            ),
            (
                "HEMOSTASIA PÉLVICA",
                "Anatomía vascular, uréter y control de pedículos",
                "Identifica el uréter bajo la arteria uterina antes de pinzar; usa transfixión en pedículos y bipolar cerca de vísceras.",
            ),
            (
                "SUTURAS Y AGUJAS",
                "Calibre USP, absorción y tipo de aguja",
                "Sintéticas superan al catgut; calibre 0 o 1 en fascia e histerorrafia, 2-0 a 3-0 en mucosa y 3-0 a 4-0 intradérmica.",
            ),
            (
                "CIERRE POR PLANOS",
                "Fascia firme, peritoneo abierto y tejido >=2 cm",
                "Sutura continua aponeurótica sin estrangular; omitir peritoneo ahorra tiempo y cerrar subcutáneo >=2 cm evita seroma.",
            ),
        ],
        nota="La mejor hemostasia y el cierre más seguro nacen de exponer bien los planos y respetar la irrigación.",
    )
    write_clinical_svg(
        "gyo-r1-b6-svg-cesarea-primaria",
        "Operación cesárea primaria",
        "Robson 1–10 · Profilaxis cefazolina + azitromicina · Misgav-Ladach / Kerr · Oxitocina en infusión",
        [
            (
                "GRUPOS ROBSON",
                "Diez grupos OMS para auditar la tasa primaria",
                "Evalúa paridad, gestación única o múltiple, cefálica o pélvica, cesárea previa, edad gestacional e inicio de labor.",
            ),
            (
                "PROFILAXIS PREVIA",
                "Cefazolina 2–3 g IV y azitromicina 500 mg IV",
                "Dentro de 60 min antes de la incisión; 3 g si peso >=120 kg. Sumar azitromicina en cesárea no electiva en labor o RPM.",
            ),
            (
                "TÉCNICA QUIRÚRGICA",
                "Joel-Cohen / Misgav-Ladach e histerotomía de Kerr",
                "Entrada roma menos sangrado y fiebre; Kerr transversa baja con ampliación digital cefalocaudal protege futuras gestaciones.",
            ),
            (
                "TERCER PERIODO",
                "Pinzamiento tardío y oxitocina en infusión IV",
                "Esperar 30–60 s si RN vigoroso; tracción controlada. Oxitocina 20–40 UI en 1,000 mL IV, nunca en bolo rápido.",
            ),
        ],
        nota="Evitar la primera cesárea injustificada protege todos los embarazos futuros de la paciente.",
    )
    write_clinical_svg(
        "gyo-r1-b6-svg-procedimientos-menores",
        "Procedimientos menores ginecoobstétricos",
        "AMEU preferida (OMS 2022) · Doxiciclina 200 mg · Riesgos de LUI · Bartholin · Biopsias",
        [
            (
                "AMEU VS LUI",
                "Aspiración manual preferida por OMS 2022",
                "Menor sangrado, dolor, perforación y síndrome de Asherman que el legrado cortante. Indicar LUI solo en casos seleccionados.",
            ),
            (
                "PROFILAXIS",
                "Doxiciclina 200 mg VO y bloqueo paracervical",
                "Dosis única previa reduce infección posaborto. Bloqueo con lidocaína 1 % y evaluación anti-D en pacientes Rh negativas.",
            ),
            (
                "COMPLICACIONES LUI",
                "Perforación uterina y sinequias de Asherman",
                "Pérdida súbita de resistencia o grasa en aspirado obliga a detener el procedimiento, estabilizar y avisar al adscrito.",
            ),
            (
                "BARTHOLIN",
                "Marsupialización, cérvix y aspiración endometrial",
                "Evertir pared del quiste hacia vestíbulo evita recidiva; biopsiar si >=40 años. Pipelle detecta cáncer endometrial.",
            ),
        ],
        nota="En procedimientos uterinos menores, la suavidad táctil previene perforación y preserva la fertilidad.",
    )
    write_clinical_svg(
        "gyo-r1-b6-svg-desgarros-perineales",
        "Reparación de desgarros perineales y hematoma",
        "Cuerpo perineal · Grados I–IV y OASIS · Sutura continua no bloqueada · Hematoma vulvovaginal",
        [
            (
                "ANATOMÍA Y TACTO",
                "Cuerpo perineal y tacto rectovaginal obligatorio",
                "Confluyen bulbocavernoso, transverso superficial, esfínter externo estriado e interno liso; explorar siempre posparto.",
            ),
            (
                "GRADOS I A IV",
                "Reconocer OASIS IIIa, IIIb, IIIc y IV a tiempo",
                "I mucosa/piel; II músculo; IIIa <50 % EAE; IIIb >50 % EAE; IIIc EAE + EAI; IV mucosa anorrectal. Escalar al adscrito.",
            ),
            (
                "REPARACIÓN I–II",
                "Vértice vaginal y sutura absorbible continua",
                "Iniciar 1 cm sobre el vértice con poliglactina 2-0 o 3-0 continua sin bloquear; cerrar músculo y piel subdérmica.",
            ),
            (
                "HEMATOMA PUERPERAL",
                "Dolor desproporcionado y retención urinaria",
                "Reanimar con volumen; conservador si <5 cm y estable. Evacuar en quirófano si >5 cm, expansivo o inestable.",
            ),
        ],
        nota="Ante cualquier duda de lesión del esfínter anal, detén la reparación y llama temprano al adscrito.",
    )
    write_clinical_svg(
        "gyo-r1-b6-svg-posop-complicaciones",
        "Cuidados posoperatorios y complicaciones tempranas",
        "ERAS cesárea · Profilaxis TEV · Fiebre poscesárea · Herida e íleo · Lactancia segura",
        [
            (
                "ERAS Y ANALGESIA",
                "Vía oral y retiro de sonda precoces, sin tramadol",
                "Dieta en 2–4 h, deambulación 6–12 h. Paracetamol y AINE seguros en lactancia; evitar tramadol (FDA 2017).",
            ),
            (
                "PROFILAXIS TEV",
                "Compresión mecánica y HBPM estratificada",
                "Botas neumáticas en toda cesárea; añadir enoxaparina según factores de riesgo RCOG/ACOG/Caprini respetando ventana neuroaxial.",
            ),
            (
                "FIEBRE POSCESÁREA",
                "Endometritis, atelectasia, IVU, ISQ y tromboflebitis",
                "Endometritis: clindamicina 900 mg c/8 h más gentamicina IV (cautela renal TFG <30). Fiebre >48–72 h: pensar tromboflebitis.",
            ),
            (
                "HERIDA E ÍLEO",
                "Seroma, dehiscencia fascial e íleo paralítico",
                "Líquido asalmonado alerta dehiscencia fascial urgente. En íleo: electrolitos, pocos opioides, hidratación y movimiento.",
            ),
        ],
        nota="En lactancia evita tramadol; en embarazo recuerda evitar AINE desde la semana 20 y prohibirlos tras la 30.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b6-tecnica-quirurgica-gyo",
            "numero": 1,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Principios de técnica quirúrgica en ginecoobstetricia",
            "subtitulo": "Incisiones abdominales (Pfannenstiel, Joel-Cohen y media infraumbilical), hemostasia pélvica segura, selección de suturas USP y cierre por planos basado en evidencia (CORONIS, STITCH y cierre subcutáneo)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Comparativa de incisiones abdominales ginecoobstétricas, mapa de hemostasia pélvica y uréter, selección de suturas por calibre USP y cierre por planos según ensayos controlados",
            "preguntaInicial": "Una paciente de 29 años con obesidad grado II (panículo adiposo de 4 cm) ingresa para cesárea no programada por desprendimiento placentario con sangrado moderado y feto vivo: ¿qué incisión abdominal eliges, cómo aseguras la hemostasia respetando el uréter, qué planos suturas al cerrar y qué evidencia respalda dejar abierto el peritoneo pero cerrar el tejido subcutáneo?",
            "resumen": {
                "intro": "Todo residente de primer año de Ginecología y Obstetricia construye sus hábitos quirúrgicos durante las primeras guardias. Una incisión mal elegida retrasa la extracción fetal o limita el control vascular; un pinzamiento precipitado lesiona el uréter; y un cierre inadecuado multiplica seromas, infecciones y hernias incisionales. Dominar las tres incisiones fundamentales, la hemostasia ordenada, la física de las suturas y la evidencia actual sobre cierre por planos transforma la asistencia mecánica en criterio operatorio seguro.",
                "secciones": [
                    {
                        "titulo": "Selección de incisiones abdominales: Pfannenstiel, Joel-Cohen y media infraumbilical",
                        "rotulos": [
                            "Incisión de Pfannenstiel",
                            "Incisión de Joel-Cohen",
                            "Línea media infraumbilical",
                            "Variantes transversas amplias",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b6-svg-tecnica-gyo",
                            "Esquema integrador de incisiones abdominales, hemostasia pélvica con relación ureteral, selección de suturas USP y cierre basado en evidencia.",
                        ),
                        "puntos": [
                            "La incisión de Pfannenstiel traza una curva transversa de concavidad superior situada dos a tres centímetros arriba de la sínfisis del pubis. Se corta la aponeurosis transversalmente, se disecan las vainas de los músculos rectos hacia arriba y hacia abajo ligando o coagulando los vasos perforantes, y se separan los rectos en la línea media. Ofrece excelente cosmética, menor dolor y baja tasa de hernia, aunque expone mal el abdomen superior.",
                            "La incisión de Joel-Cohen es recta y ligeramente más alta, aproximadamente tres centímetros por debajo de la línea que une ambas espinas ilíacas anterosuperiores. Tras una pequeña abertura central de la fascia, casi toda la separación lateral de aponeurosis, músculos rectos y peritoneo se ejecuta mediante tracción digital roma. Reduce el tiempo operatorio, la pérdida sanguínea, la fiebre posoperatoria y el consumo de analgésicos frente a la disección cortante tradicional.",
                            "La incisión media infraumbilical sigue la línea alba verticalmente desde el ombligo hasta el pubis. Aunque presenta mayor dolor, peor resultado estético y más riesgo de dehiscencia o hernia incisional, constituye el acceso más rápido y versátil para emergencias con hemorragia masiva, trauma, sospecha de malignidad ginecológica o necesidad de extender la incisión por arriba del ombligo para inspeccionar el abdomen superior sin cortar paquetes vasculares.",
                            "Cuando se requiere una exposición pélvica lateral amplia sin abandonar la orientación transversa en cirugía ginecológica benigna compleja, existen variantes como Maylard (sección transversal de los músculos rectos ligando previamente los vasos epigástricos inferiores) y Cherney (desinserción de los tendones de los rectos cerca del pubis). Para el residente de primer año, la regla práctica es elegir la incisión que resuelva el peor escenario previsible.",
                        ],
                    },
                    {
                        "titulo": "Hemostasia pélvica anatómica y protección ureteral",
                        "rotulos": [
                            "Territorios vasculares pélvicos",
                            "Recorrido crítico del uréter",
                            "Técnica de pinzamiento y ligadura",
                            "Electrocirugía y hemostasia tópica",
                        ],
                        "puntos": [
                            "La pelvis femenina posee irrigación colateral abundante que explica tanto su buena cicatrización como la rapidez del choque hemorrágico. Los pedículos mayores comprenden las arterias uterinas (ramas de la división anterior de la ilíaca interna), las arterias ováricas en el ligamento infundibulopélvico, los plexos venosos parametriales y presacros, y la anastomosis variable denominada corona mortis entre los vasos obturatriz y epigástrico inferior en la cara posterior del pubis.",
                            "La lesión ureteral es una de las complicaciones más temidas en cirugía pélvica. El uréter cruza el estrecho superior de la pelvis sobre la bifurcación de los vasos ilíacos comunes, desciende adherido a la hoja medial del ligamento ancho y pasa por debajo de la arteria uterina —como agua bajo el puente— a uno punto cinco o dos centímetros lateral al cérvix. Identificarlo visual o palpatoriamente antes de pinzar salva el riñón.",
                            "La hemostasia ordenada exige buena exposición, aspiración limpia y compresión digital directa antes de colocar cualquier pinza a ciegas en un charco de sangre. Los pedículos vasculares principales se aseguran con ligadura doble o punto por transfixión, nunca incluyendo masa tisular excesiva que pueda retraerse. Cuando el sangrado proviene de un plexo venoso friable en el lecho retroperitoneal o parametrial, el empaquetamiento compresivo temporal permite reorganizar el campo.",
                            "Respecto a la energía quirúrgica, el electrocauterio monopolar concentra calor y produce dispersión térmica lateral más amplia, por lo que debe usarse con precaución cerca de intestino, vejiga y uréter. La energía bipolar confina la corriente entre las ramas de la pinza y ofrece sellado vascular más seguro en pedículos cercanos al uréter. Los agentes hemostáticos tópicos (celulosa oxidada, matriz de gelatina con trombina) complementan, pero nunca sustituyen, la ligadura firme de un vaso arterial.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el cierre de una extensión lateral de la histerotomía se produce sangrado venoso activo pegado al borde uterino izquierdo. Tu compañero sugiere colocar una pinza grande profunda a ciegas para detenerlo rápido. ¿Qué haces primero?",
                            "respuesta": "Evitar el pinzamiento a ciegas por alto riesgo de lesionar el uréter izquierdo o la arteria uterina. Aplicar compresión directa con gasa húmeda, optimizar luz y retracción, aspirar suavemente para identificar el punto sangrante, palpar o visualizar el uréter y colocar un punto hemostático superficial dirigido o solicitar ayuda inmediata del adscrito.",
                        },
                    },
                    {
                        "titulo": "Preparación preoperatoria, asepsia y seguridad en quirófano",
                        "rotulos": [
                            "Lista de verificación quirúrgica",
                            "Asepsia de piel y vagina",
                            "Posición y prevención neuropática",
                            "Conteo estricto de material",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Delimitar el campo estéril, respetar las barreras de asepsia y mantener orden en la mesa de mayo reducen infecciones y pérdidas de material quirúrgico.",
                        ),
                        "puntos": [
                            "Antes de incidir la piel, todo el equipo ejecuta la lista de verificación de seguridad quirúrgica de la Organización Mundial de la Salud: identidad correcta, sitio y procedimiento confirmados, consentimiento firmado, alergias, riesgo de hemorragia con reserva sanguínea disponible, antibiótico profiláctico administrado en ventana y esterilidad verificada. Esta pausa breve previene errores evitables en guardias nocturnas de alta carga asistencial.",
                            "La antisepsia cutánea con clorhexidina al dos por ciento en alcohol isopropílico al setenta por ciento demuestra menor tasa de infección de sitio quirúrgico en cesárea y cirugía ginecológica que la yodopovidona acuosa, siempre esperando el secado completo para evitar quemaduras por chispa del electrocauterio. Para mucosas vaginales se utiliza yodopovidona acuosa o clorhexidina de baja concentración sin alcohol, evitando irritación química grave.",
                            "El posicionamiento inadecuado genera lesiones nerviosas posoperatorias prevenibles. En decúbito dorsal con inclinación lateral izquierda de quince grados en embarazadas se evita la compresión aortocava; en litotomía se flexionan caderas y rodillas de forma simétrica sin apoyar la cabeza del peroné sobre estribos rígidos (nervio peroneo común) y evitando hiperflexión extrema que comprima el nervio femoral o estiramiento excesivo del obturador.",
                            "El manejo disciplinado de la mesa estéril exige entregar instrumental por la zona neutra o con contacto visual, nunca soltar gasas pequeñas sueltas dentro de la pelvis y completar siempre el conteo de gasas, compresas, agujas e instrumental antes de cerrar el peritoneo o la cavidad, al cerrar la aponeurosis y al concluir la piel. Un conteo discordante obliga a revisar cavidad y tomar radiografía intraoperatoria antes de despertar a la paciente.",
                        ],
                    },
                    {
                        "titulo": "Selección racional de suturas, calibres USP y agujas",
                        "rotulos": [
                            "Absorbibles sintéticas vs catgut",
                            "Monofilamento frente a multifilamento",
                            "Calibres USP por plano anatómico",
                            "Geometría de la aguja quirúrgica",
                        ],
                        "puntos": [
                            "Las suturas sintéticas absorbibles como la poliglactina 910 (trenzada), la poliglecaprona 25 (monofilamento de absorción rápida a intermedia) y la polidioxanona (monofilamento de absorción lenta) ofrecen resistencia tensil predecible y mínima reacción inflamatoria en comparación con el catgut crómico, que provoca mayor reacción tisular, pierde fuerza de manera errática y ha sido desplazado en la práctica moderna basada en evidencia.",
                            "El monofilamento (poliglecaprone, polidioxanona, polipropileno, nylon) desliza con menor fricción, produce menos traumatismo y presenta menor adherencia bacteriana porque carece de intersticios, aunque requiere más nudos para evitar deslizamiento. El multifilamento trenzado (poliglactina 910, seda) se anuda con facilidad y gran seguridad, siendo ideal en pedículos e histerorrafia, pero debe evitarse en cierre cutáneo o zonas altamente contaminadas cuando existe monofilamento adecuado.",
                            "Conocer el calibre según la escala de la farmacopea evita tanto roturas como excesiva carga de material extraño: calibre 1 o 0 para cierre aponeurótico e histerorrafia; 2-0 o 3-0 para mucosas, vísceras, tejido celular subcutáneo y reparación de desgarros perineales; y 3-0 o 4-0 para cierre cutáneo intradérmico. Elegir siempre el calibre más fino capaz de soportar la tensión fisiológica del tejido disminuye la respuesta inflamatoria local.",
                            "La elección de la aguja protege la integridad del borde suturado. Las agujas redondas o ahusadas atraviesan fascia, miometrio, serosa, peritoneo y vasos separando fibras sin rasgarlas ni cortar bordes delicados. Las agujas cortantes o de corte inverso poseen aristas afiladas diseñadas exclusivamente para vencer la resistencia de la piel densa; nunca deben emplearse en intestino, vejiga ni pedículos vasculares porque pueden provocar desgarros y sangrado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Vas a cerrar la incisión abdominal media infraumbilical en una paciente con cirugía ginecológica benigna y abdomen distendido. ¿Qué material, calibre y aguja seleccionas para la aponeurosis y cuáles para la piel intradérmica?",
                            "respuesta": "Para la aponeurosis: monofilamento absorbible lento como polidioxanona calibre 0 o 2-0 con aguja redonda en sutura continua de puntos pequeños. Para piel intradérmica: monofilamento absorbible rápido como poliglecaprona 25 calibre 3-0 o 4-0 con aguja cortante o de corte inverso.",
                        },
                    },
                    {
                        "titulo": "Cierre por planos basado en evidencia: fascia, peritoneo y tejido subcutáneo",
                        "rotulos": [
                            "Fascia continua y proporción 4:1",
                            "No cierre de peritoneo parietal",
                            "Subcutáneo de 2 cm o más",
                            "Sutura intradérmica frente a grapas",
                        ],
                        "puntos": [
                            "La aponeurosis concentra casi toda la resistencia mecánica de la pared abdominal durante la cicatrización. En incisión transversa se realiza sutura continua con absorbible sintético calibre 0 o 1 tomando márgenes firmes sin estrangular el tejido. En línea media, el ensayo aleatorizado STITCH demostró que la técnica de puntos pequeños (cinco milímetros del borde y cinco milímetros entre puntadas, relación longitud de sutura a herida mayor o igual a cuatro a uno) reduce significativamente la hernia incisional frente a puntos grandes.",
                            "Tanto el ensayo CORONIS como revisiones sistemáticas Cochrane respaldan omitir el cierre sistemático del peritoneo visceral y parietal en cesárea y en la mayoría de laparotomías ginecológicas limpias. Dejar el peritoneo abierto ahorra minutos quirúrgicos, reduce el dolor posoperatorio, la fiebre y el uso de analgésicos, sin incrementar las complicaciones mayores a corto o mediano plazo; en casos puntuales con riesgo alto de adherencias densas puede individualizarse según protocolo institucional.",
                            "El metaanálisis clásico de Chelmow demostró que aproximar el tejido celular subcutáneo mediante sutura absorbible cuando su espesor es igual o mayor a dos centímetros reduce de manera significativa los seromas, hematomas y la disrupción de la herida tras cesárea. Por el contrario, cerrar el subcutáneo cuando mide menos de dos centímetros no aporta beneficio demostrable, y colocar drenajes subcutáneos de rutina no previene infecciones ni seromas.",
                            "En el cierre cutáneo de incisiones transversas limpias, los ensayos aleatorizados y metaanálisis encabezados por Mackeen demuestran que la sutura intradérmica continua con monofilamento absorbible se asocia con menor tasa de complicaciones globales de herida —especialmente menor dehiscencia superficial y seroma— y mejor satisfacción estética en comparación con las grapas metálicas, además de evitar una consulta adicional para retirar material.",
                        ],
                        "ejercicio": {
                            "pregunta": "Terminaste una cesárea por incisión transversa en una paciente con tres centímetros de panículo adiposo. Tu residente superior te pide suturar primero el peritoneo parietal con catgut crómico y colocar un drenaje subcutáneo preventivo. ¿Qué evidencia puedes comentar con respeto?",
                            "respuesta": "Comentar que según los ensayos CORONIS y Cochrane, dejar abierto el peritoneo parietal ahorra tiempo y reduce fiebre y dolor sin aumentar la morbilidad; que con espesor subcutáneo igual o mayor a dos centímetros conviene cerrarlo con sutura absorbible sintética (Chelmow) y no se recomienda drenaje subcutáneo de rutina; y usar sutura sintética superior al catgut crómico.",
                        },
                    },
                    {
                        "titulo": "Anudado seguro, manejo atraumático y curva de aprendizaje del R1",
                        "rotulos": [
                            "Tracción suave de tejidos",
                            "Nudos cuadrados y tensión justa",
                            "Ergonomía y exposición del campo",
                            "Cuidado inicial de la herida",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "El vestido estéril, el doble enguantado y una postura ergonómica reducen accidentes cortopunzantes y contaminación durante el aprendizaje quirúrgico.",
                        ),
                        "puntos": [
                            "El manejo delicado de los tejidos resume los principios de Halsted: sujetar bordes sin aplastarlos repetidamente con pinzas traumáticas, evitar la desecación con gasas húmedas, no fulgurar indiscriminadamente superficies extensas y respetar los vasos nutricios de cada capa. El tejido isquémico o carbonizado pierde defensas locales y se convierte en el nicho ideal para seromas, dehiscencias e infecciones de sitio quirúrgico.",
                            "Un nudo seguro es siempre un nudo cuadrado alternado que asienta con la yema del índice sin cruzar ni serruchar el hilo, dejando cabos de longitud adecuada (cinco milímetros en multifilamento, algo más en monofilamento). La tensión debe aproximar los bordes sin blanquearlos: apretar en exceso produce necrosis por presión y desgarros aponeuróticos que precipitan dehiscencia temprana o evisceración en pacientes con tos o vómito.",
                            "El residente de primer año multiplica su seguridad usando doble enguantado (reduce drásticamente las perforaciones de la barrera interna), postura ergonómica con altura de mesa ajustada a los codos, buena iluminación y retracción firme pero gentil que exponga el ángulo lejano al cirujano principal. Nunca se corta una sutura sin visualizar las dos puntas de la tijera y el sitio exacto del nudo.",
                            "Al finalizar la piel se limpia la sangre residual con gasa estéril húmeda, se seca y se coloca apósito estéril oclusivo que idealmente permanece intacto durante veinticuatro a cuarenta y ocho horas salvo saturación o sangrado. Antes de salir del quirófano se comprueba el llenado de la nota posquirúrgica completa (incisión, hallazgos, sangrado cuantificado, suturas empleadas, conteo correcto y profilaxis administrada) según los requisitos documentales de la NOM-004.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa rápida de incisiones abdominales y cierre por planos",
                    "columnas": ["Elemento", "Opción estándar", "Ventaja principal", "Limitación o precaución"],
                    "filas": [
                        ["Pfannenstiel", "Transversa curva suprapúbica", "Cosmética, firmeza, poca hernia", "Exposición limitada del abdomen superior"],
                        ["Joel-Cohen", "Transversa recta más alta, roma", "Más rápida, menos sangrado y fiebre", "Requiere técnica roma cuidadosa"],
                        ["Media infraumbilical", "Vertical en línea alba", "Acceso rápido y extensible", "Mayor dolor, dehiscencia y hernia"],
                        ["Peritoneo parietal", "No cierre rutinario", "Ahorra tiempo y reduce dolor/fiebre", "Individualizar en adherencias complejas"],
                        ["Subcutáneo >=2 cm", "Sutura absorbible sintética", "Reduce seroma y disrupción", "Sin beneficio si <2 cm; no drenar rutina"],
                    ],
                },
                "banderas_rojas": [
                    "Pinzar a ciegas en un sangrado pélvico profundo sin compresión previa ni identificación del uréter a nivel cervical o ilíaco.",
                    "Emplear una incisión de Pfannenstiel pequeña cuando existe hemorragia masiva inestable, sospecha de neoplasia extensa o necesidad de explorar abdomen superior.",
                    "Utilizar agujas cortantes en vísceras, vejiga o pedículos vasculares, o dejar nudos estrangulados con isquemia visible de la fascia.",
                    "Cerrar la piel sin haber verificado el conteo completo de gasas, compresas, agujas e instrumental o ignorar una discrepancia.",
                    "Aplicar electrocauterio monopolar sobre piel mojada con solución alcohólica no seca por riesgo grave de quemadura en quirófano.",
                ],
                "perlas": [
                    "El uréter pasa por debajo de la arteria uterina a 1.5–2 cm lateral al cérvix: agua bajo el puente antes de cualquier ligadura parametrial.",
                    "La incisión de Joel-Cohen con disección roma acorta el tiempo operatorio y disminuye la fiebre y el sangrado frente a la disección cortante.",
                    "En línea media, la técnica de puntos pequeños (STITCH, relación >=4:1) con polidioxanona reduce casi a la mitad las hernias incisionales.",
                    "Omitir el cierre rutinario del peritoneo parietal está respaldado por CORONIS y Cochrane al ahorrar tiempo y disminuir analgesia posoperatoria.",
                    "Cerrar el tejido celular subcutáneo únicamente cuando mide 2 cm o más disminuye seroma y dehiscencia superficial tras cesárea.",
                    "La sutura cutánea intradérmica con monofilamento absorbible supera a las grapas metálicas en complicaciones de herida y satisfacción estética.",
                ],
            },
            "guion": {
                "entrada": "Comenzamos el Bloque 6 de Ginecología y Obstetricia R1 con los cimientos del quirófano: elegir la incisión correcta, controlar el sangrado respetando el uréter, dominar las suturas y cerrar cada plano según la mejor evidencia clínica.",
                "puentes": [
                    "Primero contrastemos Pfannenstiel, Joel-Cohen y la incisión media infraumbilical para saber qué acceso exige cada emergencia.",
                    "Revisemos la irrigación pélvica y el trayecto crítico del uréter para ejercer una hemostasia firme sin pinzar a ciegas.",
                    "Pasemos a la lista de verificación de la OMS, la antisepsia con clorhexidina alcohólica y la prevención de neuropatías por posición.",
                    "Ahora ordenemos las suturas absorbibles sintéticas, calibres USP y agujas redondas frente a cortantes para cada tejido.",
                    "Veamos qué dice la evidencia de STITCH, CORONIS y Chelmow sobre fascia, peritoneo abierto, subcutáneo y piel intradérmica.",
                    "Cerremos con manejo atraumático de tejidos, nudos cuadrados sin estrangular y disciplina de seguridad para tu primera guardia.",
                ],
                "cierre": "La técnica quirúrgica impecable no consiste en operar deprisa, sino en exponer mejor, proteger el uréter, elegir la sutura adecuada y cerrar cada plano con evidencia.",
            },
            "tarjetas": [
                card("En cirugía ginecoobstétrica, ¿dónde se localiza la incisión de Joel-Cohen y qué ventaja central ofrece frente a Pfannenstiel?", "Es una incisión transversa recta ~3 cm debajo de la línea interespinal que usa disección digital roma; acorta el tiempo operatorio y reduce sangrado, fiebre y analgesia posoperatoria."),
                card("¿Cuándo debe preferirse una incisión media infraumbilical sobre una transversa baja en ginecoobstetricia?", "En hemorragia obstétrica inestable, necesidad de acceso ultrarrápido extensible hacia abdomen superior, trauma abdominal o sospecha de neoplasia ginecológica."),
                card("Describe la relación anatómica clásica entre el uréter pélvico y la arteria uterina al lado del cérvix.", "El uréter desciende por debajo de la arteria uterina («agua bajo el puente») a aproximadamente 1.5 a 2 cm lateral al cuello uterino."),
                card("¿Qué estructura vascular une los vasos obturatriz y epigástrico inferior en la cara posterior del pubis y puede sangrar intensamente?", "La corona mortis, una anastomosis arterial o venosa variable relevante durante la disección del espacio de Retzius y pared pélvica anterior."),
                card("En pacientes sometidas a cirugía pélvica en posición de litotomía, ¿qué apoyo inadecuado lesiona el nervio peroneo común?", "La compresión lateral de la cabeza del peroné contra el estribo rígido, produciendo pie caído e hipoestesia en el dorso del pie."),
                card("¿Por qué la clorhexidina al 2 % en alcohol isopropílico exige esperar su secado completo antes de activar el electrocauterio?", "Porque los vapores alcohólicos acumulados bajo los campos pueden inflamarse con la chispa del bisturí eléctrico y causar quemaduras graves."),
                card("¿Qué ventaja ofrecen las suturas sintéticas absorbibles (como poliglactina 910 o polidioxanona) frente al catgut crómico?", "Tienen fuerza tensil predecible, menor reacción inflamatoria tisular y degradación uniforme por hidrólisis, desplazando al catgut enzimático."),
                card("¿Cuál es la indicación estricta de una aguja redonda (ahusada) frente a una aguja cortante en el cierre abdominal?", "La aguja redonda separa fibras sin cortar vísceras, fascia, miometrio ni vasos; la cortante o de corte inverso se reserva para atravesar la piel."),
                card("¿Qué proporción de longitud de sutura respecto a longitud de herida y tamaño de puntada respalda el ensayo STITCH para la línea media?", "Técnica de puntos pequeños (5 mm del borde y 5 mm entre puntadas) logrando una relación sutura:herida >=4:1, lo que reduce hernias incisionales."),
                card("¿Qué respaldo clínico tienen los ensayos CORONIS y Cochrane respecto al cierre del peritoneo parietal en la cesárea?", "Omitir el cierre rutinario del peritoneo ahorra tiempo quirúrgico y reduce fiebre y necesidad de analgésicos sin incrementar morbilidad mayor."),
                card("Según el metaanálisis de Chelmow, ¿a partir de qué espesor debe cerrarse el tejido celular subcutáneo tras una cesárea?", "Cuando mide 2 cm o más de profundidad, aproximarlo con sutura absorbible disminuye significativamente seromas y disrupción de herida; no se recomienda drenaje rutinario."),
                card("¿Qué ventaja clínica mostró la sutura intradérmica absorbible frente a las grapas metálicas para el cierre de piel transversa en cesárea?", "Menor incidencia de complicaciones de herida (especialmente dehiscencia superficial y seroma), mejor estética y ausencia de retiro doloroso de grapas."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente con embarazo a término y hemorragia obstétrica activa por ruptura uterina confirmada requiere laparotomía de máxima urgencia con posibilidad de explorar abdomen superior. ¿Qué incisión abdominal ofrece la mejor combinación de rapidez y exposición?",
                    [
                        ("Pfannenstiel pequeña para priorizar el resultado estético posparto", False, "Limita severamente la exposición del abdomen superior y prolonga el acceso ante inestabilidad grave."),
                        ("Línea media infraumbilical extensible hacia arriba", True, "Exacto: es la vía más rápida hacia la cavidad, evita cortar músculos y vasos epigástricos y permite extenderse por encima del ombligo si la situación lo exige."),
                        ("Incisión subcostal derecha de Kocher", False, "No ofrece acceso adecuado al útero ni a la pelvis para resolver una ruptura uterina."),
                        ("Incisión de McBurney bilateral", False, "Es un abordaje focal para apendicitis sin utilidad en hemorragia uterina masiva."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es la conducta inmediata más segura cuando se observa un sangrado arterial pulsátil en el ligamento ancho cerca del istmo uterino durante una cirugía pélvica?",
                    [
                        ("Aplicar compresión directa, optimizar exposición, identificar el recorrido del uréter y realizar hemostasia dirigida o transfixión", True, "Correcto: nunca se pinza a ciegas en la pelvis; la compresión controlada y la visualización del uréter evitan lesiones graves."),
                        ("Colocar de inmediato dos pinzas grandes profundas a ciegas hacia la pared pélvica lateral", False, "El pinzamiento ciego cerca del borde uterino es una causa principal de sección o ligadura ureteral."),
                        ("Fulgurar extensamente toda el área con electrocauterio monopolar a máxima potencia", False, "La dispersión térmica lateral del monopolar produce necrosis ureteral tardía y fístula urinaria."),
                        ("Cerrar la aponeurosis rápidamente confiando en que el hematoma se autolimitará", False, "Un sangrado arterial activo provoca hematoma expansivo retroperitoneal y choque hemorrágico."),
                    ],
                ),
                preg(
                    3,
                    "Al cerrar una laparotomía media infraumbilical en una mujer con miomatosis gigante, deseas aplicar la evidencia del ensayo STITCH para reducir la incidencia de hernia incisional. ¿Qué técnica empleas en la aponeurosis?",
                    [
                        ("Puntos separados gruesos con seda a 2 cm del borde", False, "La seda no es ideal para fascia y los puntos grandes favorecen necrosis y hernia incisional."),
                        ("Catgut crómico calibre 3-0 con sutura interrumpida floja", False, "Carece de fuerza tensil prolongada para sostener la línea alba durante la cicatrización."),
                        ("Grapas metálicas aponeuróticas sin aproximar la fascia", False, "No sustituyen la sutura continua aponeurótica y carecen de respaldo en pared abdominal."),
                        ("Sutura continua con polidioxanona en puntos pequeños de 5 mm logrando relación sutura:herida mayor o igual a 4:1", True, "Exacto: STITCH demostró reducción significativa de hernia incisional (13 % vs. 21 %) con técnica de pequeños bocados y absorción lenta."),
                    ],
                ),
                preg(
                    4,
                    "¿Qué tipo de aguja y sutura son las más apropiadas para realizar la sutura intradérmica de una incisión de Pfannenstiel limpia?",
                    [
                        ("Polipropileno calibre 1 con aguja redonda gruesa", False, "Demasiado grueso y no absorbible para un plano cutáneo cosmético de baja tensión."),
                        ("Catgut simple 2-0 con aguja ahusada", False, "Genera inflamación intensa y pierde fuerza de modo impredecible en piel."),
                        ("Poliglecaprona 25 calibre 3-0 o 4-0 con aguja cortante o de corte inverso", True, "Correcto: el monofilamento absorbible rápido con aguja cortante atraviesa la dermis limpiamente y minimiza complicaciones y reacción tisular."),
                        ("Poliglactina 910 calibre 1 con aguja cortante para fascia", False, "El calibre 1 es excesivo para dermis y se reserva para planos aponeuróticos o histerorrafia."),
                    ],
                ),
                preg(
                    5,
                    "En una cesárea electiva con un panículo adiposo subcutáneo medido de 3.2 cm, ¿qué combinación de cierre concuerda mejor con la evidencia de Chelmow, CORONIS y Mackeen?",
                    [
                        ("Omitir cierre de peritoneo parietal, suturar el tejido subcutáneo con absorbible sintético y cerrar piel con sutura intradérmica", True, "Exacto: ahorra tiempo, reduce dolor y fiebre, disminuye seromas/disrupción en grasa >=2 cm y baja complicaciones de herida frente a grapas."),
                        ("Cerrar ambos peritoneos con catgut, dejar subcutáneo de 3.2 cm abierto y colocar drenaje de rutina", False, "Contradice la evidencia: peritoneo abierto y subcutáneo >=2 cm cerrado sin drenaje rutinario es el estándar."),
                        ("Dejar la fascia abierta para drenaje libre y grapar la piel a tensión", False, "Propicia evisceración aguda inmediata; la fascia siempre debe cerrarse con firmeza."),
                        ("Cerrar solo la piel con nylon grueso separado incluyendo todo el espesor graso", False, "Aumenta necrosis marginal, cicatriz deficiente, infección y espacio muerto profundo."),
                    ],
                ),
                preg(
                    6,
                    "Una paciente sometida a histeroscopía y laparoscopía ginecológica en litotomía prolongada despierta con incapacidad para realizar dorsiflexión del pie derecho y parestesias en el dorso del pie. ¿Qué nervio se lesionó con mayor probabilidad?",
                    [
                        ("Nervio pudendo interno", False, "Su lesión produce dolor o hipoestesia perineal y disfunción esfinteriana, no pie caído."),
                        ("Nervio hipogástrico superior", False, "Es un plexo autónomo pélvico vinculado con dolor y función visceral, no motor distal de pierna."),
                        ("Nervio ilioinguinal", False, "Su atrapamiento lateral en incisión transversa causa parestesias en ingle o monte de Venus."),
                        ("Nervio peroneo común por compresión contra el estribo", True, "Correcto: el apoyo directo de la cabeza del peroné sobre estribos rígidos comprime el nervio peroneo común y causa pie caído."),
                    ],
                ),
                preg(
                    7,
                    "Antes de cerrar la cavidad abdominal en una cesárea, la enfermera circulante informa que falta una gasa pequeña respecto al conteo inicial. ¿Cuál es la conducta correcta?",
                    [
                        ("Continuar cerrando la piel porque probablemente se cayó debajo de la mesa y anotarlo al día siguiente", False, "Omitir un conteo discordante expone a oblito quirúrgico grave, sepsis y responsabilidad médicolegal."),
                        ("Suspender el cierre, revisar sistemáticamente pelvis y campos quirúrgicos, buscar alrededor de la sala y tomar radiografía intraoperatoria si no aparece", True, "Exacto: todo conteo inconforme obliga a búsqueda exhaustiva y confirmación radiográfica antes de finalizar el acto quirúrgico."),
                        ("Administrar doble dosis de cefazolina y dar de alta sin imagen", False, "Los antibióticos no evitan la reacción de cuerpo extraño ni el absceso por gasa retenida."),
                        ("Cerrar únicamente la aponeurosis y dejar abierto el subcutáneo para vigilar si sale sola", False, "Inaceptable desde el punto de vista clínico y de seguridad del paciente."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la ventaja principal de la energía bipolar frente al electrocauterio monopolar al coagular un pequeño vaso cercano al uréter?",
                    [
                        ("Aumenta la profundidad térmica lateral para sellar todo el parametrio", False, "Una mayor dispersión térmica aumenta el riesgo de fístula y necrosis ureteral."),
                        ("Puede aplicarse sin riesgos sobre piel húmeda con alcohol", False, "Ninguna fuente eléctrica es segura si existe alcohol sin evaporar en el campo."),
                        ("Confina el paso de corriente eléctrica entre las puntas de la pinza con menor dispersión térmica lateral", True, "Correcto: al no requerir placa de retorno corporal y limitar la corriente al tejido pinzado, el daño térmico vecino es notablemente menor."),
                        ("Sustituye por completo la ligadura con sutura en la arteria ilíaca interna", False, "Los grandes troncos arteriales pélvicos exigen ligadura o sutura vascular formal."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Incisión, hemostasia y cierre en cesárea con obesidad",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Asistes en una cesárea primaria de una paciente con IMC de 38 y espesor subcutáneo estimado de 4.5 cm, sin urgencia vital extrema pero con trabajo de parto detenido. El adscrito pregunta qué antisepsia cutánea aplicar y qué margen de seguridad confirmar antes de incidir.",
                        "opciones": [
                            {"t": "Usar alcohol etílico simple e incidir inmediatamente mientras el campo sigue húmedo", "ok": False, "ir": "n1", "fb": "Riesgo severo de quemadura quirúrgica con electrocauterio y peor perfil antiséptico que clorhexidina alcohólica."},
                            {"t": "Aplicar clorhexidina al 2 % en alcohol esperando secado completo y ejecutar la lista de verificación quirúrgica de la OMS (identidad, antibiótico, alergias y equipo)", "ok": True, "ir": "n2", "fb": "Excelente inicio: máxima prevención de infección de sitio quirúrgico y cero quemaduras térmicas."},
                            {"t": "Omitir la antisepsia abdominal porque ya recibió antibiótico intravenoso", "ok": False, "ir": "n1", "fb": "La profilaxis sistémica nunca sustituye la antisepsia cutánea local."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras extraer al recién nacido por incisión de Joel-Cohen, notas un sangrado venoso persistente en el ángulo uterino izquierdo que se extiende lateralmente. ¿Qué paso ejecutas antes de suturar?",
                        "opciones": [
                            {"t": "Pinzar profundamente a ciegas todo el ligamento ancho izquierdo con pinza de Heaney", "ok": False, "ir": "n2", "fb": "Alto riesgo de atrapar o seccionar el uréter izquierdo que discurre 1.5–2 cm lateral al cérvix."},
                            {"t": "Aplicar compresión con gasa húmeda, aspirar y exponer el ángulo identificando el uréter por visión o palpación antes de dar punto hemostático preciso", "ok": True, "ir": "n3", "fb": "Criterio quirúrgico seguro: exposición, respeto anatómico ureteral y ligadura dirigida."},
                            {"t": "Llenar la cavidad con energía monopolar prolongada en toda la fosa ilíaca izquierda", "ok": False, "ir": "n2", "fb": "Riesgo innecesario de lesión térmica diferida sobre uréter y colon sigmoides."},
                        ],
                    },
                    "n3": {
                        "texto": "La hemostasia queda impecable y el conteo de gasas, compresas y agujas es correcto. Estás por cerrar la pared abdominal en esta paciente con panículo de 4.5 cm. ¿Qué estrategia refleja mejor la evidencia actual?",
                        "opciones": [
                            {"t": "Cerrar peritoneo con catgut crómico, dejar subcutáneo abierto y engrapar piel", "ok": False, "ir": "n3", "fb": "Aumenta el riesgo de seroma/disrupción y tiempo operatorio frente a la evidencia moderna."},
                            {"t": "Cerrar fascia con sutura sintética continua, dejar peritoneo abierto, aproximar el subcutáneo de 4.5 cm con sutura absorbible (sin drenaje rutinario) y suturar piel intradérmica", "ok": True, "ir": "fin", "fb": "Impecable: combina evidencia de CORONIS, Chelmow (>=2 cm) y Mackeen (sutura intradérmica sobre grapas)."},
                            {"t": "Colocar un drenaje subcutáneo sin suturar la grasa y cerrar piel con nylon grueso", "ok": False, "ir": "n3", "fb": "El drenaje profiláctico no sustituye la obliteración del espacio muerto subcutáneo >=2 cm."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste los principios de técnica quirúrgica en ginecoobstetricia: selección de incisión, hemostasia respetando el uréter, suturas USP y cierre basado en evidencia.",
                    },
                },
            },
            "guias": [
                {"nombre": "STITCH Trial — Small Bites vs Large Bites for Closure of Abdominal Midline Incisions (Lancet)", "anio": 2015, "url": "https://doi.org/10.1016/S0140-6736(15)60459-7"},
                {"nombre": "CORONIS Collaborative Group — Caesarean Section Surgical Techniques: 3-Year Follow-Up (Lancet)", "anio": 2016, "url": "https://doi.org/10.1016/S0140-6736(16)30421-2"},
                {"nombre": "Chelmow et al. — Suture Closure of Subcutaneous Fat and Wound Disruption After Cesarean Delivery (Obstet Gynecol)", "anio": 2004, "url": "https://doi.org/10.1097/01.AOG.0000124807.76451.47"},
                {"nombre": "Mackeen et al. — Suture Compared With Staples for Skin Closure After Cesarean Delivery (Obstet Gynecol)", "anio": 2014, "url": "https://doi.org/10.1097/AOG.0000000000000227"},
                {"nombre": "WHO Global Guidelines for the Prevention of Surgical Site Infection (2nd edition)", "anio": 2018, "url": "https://www.who.int/publications/i/item/9789241549882"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b6-operacion-cesarea-primaria",
            "numero": 2,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Operación cesárea primaria",
            "subtitulo": "Indicaciones obstétricas y clasificación de Robson OMS (grupos 1–10), profilaxis antibiótica (cefazolina 2–3 g + azitromicina 500 mg en no electiva), técnica Misgav-Ladach/Joel-Cohen e histerotomía de Kerr, pinzamiento tardío y oxitocina en infusión",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Los 10 grupos de Robson OMS, protocolo antibiótico preincisional (cefazolina + azitromicina C/SOAP), pasos Misgav-Ladach e histerotomía de Kerr, y manejo seguro del alumbramiento con oxitocina IV en infusión",
            "preguntaInicial": "Una primigesta de 39 semanas con ruptura de membranas de nueve horas y seis horas en fase activa de labor a siete centímetros desarrolla detención secundaria pese a contracciones adecuadas; pesa 124 kg y tiene alergia no grave documentada: ¿en qué grupo de Robson queda clasificada, qué esquema antibiótico exacto recibe antes de incidir, qué técnica quirúrgica prefieres y cómo administras la oxitocina tras el nacimiento?",
            "resumen": {
                "intro": "La operación cesárea primaria es la cirugía mayor más frecuente en Obstetricia y una de las primeras intervenciones que aprende a realizar el residente de primer año bajo supervisión. Sin embargo, cada cesárea injustificada eleva el riesgo de hemorragia, infección, espectro de acreción placentaria y ruptura uterina en gestaciones futuras. Dominar las indicaciones seguras, auditar los casos con la clasificación de Robson, aplicar la profilaxis antibiótica exacta y ejecutar la técnica Misgav-Ladach con histerotomía de Kerr define una práctica obstétrica responsable.",
                "secciones": [
                    {
                        "titulo": "Indicaciones seguras y clasificación de Robson de la OMS (grupos 1–10)",
                        "rotulos": [
                            "Criterios de prevención primaria",
                            "Grupos 1 a 4 (cefálicas sin cicatriz)",
                            "Grupos 5 a 10 (cicatriz y riesgo)",
                            "Indicaciones absolutas y momento",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b6-svg-cesarea-primaria",
                            "Flujo operativo de cesárea primaria: clasificación de Robson, profilaxis con cefazolina y azitromicina, técnica Joel-Cohen/Kerr y oxitocina en infusión.",
                        ),
                        "puntos": [
                            "La Organización Mundial de la Salud adoptó el sistema de Robson como estándar global para comparar tasas de cesárea sin penalizar injustamente a los hospitales de referencia. Este sistema clasifica de manera prospectiva, mutuamente excluyente y exhaustiva a toda mujer que ingresa para nacimiento usando cinco variables simples: paridad, antecedente de cesárea, inicio del trabajo de parto, número de fetos/presentación y edad gestacional en semanas completas.",
                            "Los primeros cuatro grupos reúnen embarazos únicos en cefálica a término (treinta y siete semanas o más) sin cicatriz uterina: grupo uno nulípara con inicio espontáneo; grupo dos nulípara inducida o con cesárea previa al trabajo de parto; grupo tres multípara sin cesárea previa en inicio espontáneo; y grupo cuatro multípara sin cesárea previa inducida o con cesárea electiva. Los grupos uno, dos y cuatro suelen explicar gran parte del exceso de cesárea primaria.",
                            "El grupo cinco agrupa multíparas con al menos una cesárea previa, feto único cefálico a término (subdividido en una o más cicatrices); el seis corresponde a nulíparas en presentación pélvica; el siete a multíparas en pélvica; el ocho a todo embarazo múltiple; el nueve a situación transversa u oblicua (casi cien por ciento cesárea); y el diez a todo embarazo único cefálico pretérmino menor de treinta y siete semanas.",
                            "Entre las indicaciones obstétricas absolutas figuran placenta previa o vasa previa, prolapso de cordón umbilical, situación transversa en labor, herpes genital activo, cicatriz uterina clásica previa y trazo fetal categoría III persistente. En cambio, según la guía clínica ACOG 2024, la detención de la fase activa solo se diagnostica con dilatación mínima de seis centímetros y membranas rotas tras al menos cuatro horas de dinámica uterina adecuada o seis horas con contracciones inadecuadas pese a oxitocina. Las cesáreas electivas se programan desde las treinta y nueve semanas.",
                        ],
                    },
                    {
                        "titulo": "Preparación preoperatoria y profilaxis antibiótica basada en evidencia",
                        "rotulos": [
                            "Cefazolina preincisional por peso",
                            "Azitromicina en cesárea no electiva",
                            "Alergia a betalactámicos y redosificación",
                            "Asepsia vaginal y preparación básica",
                        ],
                        "puntos": [
                            "La profilaxis antibiótica se administra dentro de los sesenta minutos previos a la incisión cutánea —nunca esperando al pinzamiento del cordón umbilical—, pues reduce significativamente la endometritis y la infección de herida sin aumentar la sepsis neonatal ni ocultar cultivos. El fármaco de primera línea es cefazolina dos gramos por vía intravenosa, incrementando obligatoriamente a tres gramos intravenosos en pacientes con peso corporal igual o mayor a ciento veinte kilogramos.",
                            "En toda cesárea no electiva —es decir, realizada durante el trabajo de parto o con ruptura prematura de membranas de cuatro horas o más—, el ensayo aleatorizado C/SOAP liderado por Tita demostró que añadir azitromicina quinientos miligramos intravenosos en infusión lenta sobre la cefazolina reduce casi a la mitad el compuesto de endometritis, infección de herida e infección materna grave en comparación con cefazolina sola.",
                            "Cuando existe antecedente documentado de alergia grave a betalactámicos (anafilaxia, angioedema, broncoespasmo o reacción cutánea severa), la alternativa estándar es clindamicina novecientos miligramos intravenosos más gentamicina cinco miligramos por kilogramo en dosis única; recuerda vigilar la función renal y ajustar intervalo o evitar gentamicina si la tasa de filtración glomerular es menor de treinta mililitros por minuto salvo indicación vital. Redosificar cefazolina si la cirugía rebasa cuatro horas o el sangrado supera mil quinientos mililitros.",
                            "La preparación integral incluye consentimiento informado específico, reserva sanguínea o tipificación según riesgo de hemorragia, sonda urinaria de Foley colocada bajo técnica estéril, profilaxis de broncoaspiración y anestesia neuroaxial de elección salvo urgencia extrema o contraindicación coagulopática. En pacientes con trabajo de parto o membranas rotas, la limpieza vaginal previa con yodopovidona acuosa al diez por ciento disminuye adicionalmente la endometritis poscesárea.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa a cesárea de urgencia por detención de fase activa una paciente de 126 kg con membranas rotas desde hace diez horas y sin alergias medicamentosas. ¿Qué antibióticos profilácticos exactos y en qué momento se infunden?",
                            "respuesta": "Cefazolina 3 g IV (dosis ajustada por peso >=120 kg) más azitromicina 500 mg IV en infusión (por cesárea no electiva en trabajo de parto y membranas rotas según el ensayo C/SOAP), administrados dentro de los 60 minutos previos a la incisión cutánea, junto con limpieza vaginal con yodopovidona.",
                        },
                    },
                    {
                        "titulo": "Acceso abdominal Misgav-Ladach / Joel-Cohen frente a Pfannenstiel",
                        "rotulos": [
                            "Entrada roma Misgav-Ladach",
                            "Beneficios en ensayos controlados",
                            "Evaluación de vejiga y segmento",
                            "Prevención de lesión vesical",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Colocación correcta de campos estériles, bolsa colectora para cuantificación real del sangrado y protección de vía aérea y hemodinamia materna.",
                        ),
                        "puntos": [
                            "La técnica de Misgav-Ladach combina la incisión cutánea transversa recta de Joel-Cohen con apertura digital roma sucesiva del tejido subcutáneo, la aponeurosis (tras pequeño corte central con tijera o bisturí), la separación manual de los músculos rectos y la entrada roma al peritoneo parietal. Evita el uso rutinario de múltiples pinzas, compresas innecesarias y electrocoagulación agresiva, acortando de forma reproducible el intervalo incisión-nacimiento.",
                            "Comparada con la Pfannenstiel clásica de disección cortante extensa, la estrategia Joel-Cohen/Misgav-Ladach demuestra en ensayos aleatorizados y revisiones Cochrane menor pérdida sanguínea estimada, menor fiebre posoperatoria, menor dolor en los primeros días y recuperación de la dieta y deambulación más temprana. En cesárea primaria con pelvis libre de adherencias, se ha consolidado como la técnica más eficiente para el residente de primer año.",
                            "Una vez dentro de la cavidad abdominal, se introduce con suavidad un separador suprapúbico protegiendo la vejiga urinaria hacia abajo y se valora la rotación uterina fisiológica (dextrorrotación habitual) para orientar la incisión en el plano transverso verdadero. No se recomienda disecar de rutina el colgajo peritoneal vesicouterino salvo cuando la vejiga asciende sobre el segmento inferior o existen adherencias que oscurecen el plano seguro.",
                            "Reconocer el límite vesical —observando la reflexión del peritoneo visceral y, en casos dudosos, palpando el globo de la sonda de Foley— previene la lesión vesical accidental. En pacientes en segunda etapa de trabajo de parto con cabeza muy descendida, el segmento inferior está muy adelgazado y la vejiga se encuentra elevada: realizar la histerotomía uno a dos centímetros más alta evita tanto laceración vesical como extensión hacia vagina o arterias uterinas.",
                        ],
                    },
                    {
                        "titulo": "Histerotomía de Kerr, extensión roma y extracción fetal segura",
                        "rotulos": [
                            "Histerotomía transversa baja de Kerr",
                            "Extensión digital cefalocaudal",
                            "Extracción suave del producto",
                            "Cabeza impactada en pelvis",
                        ],
                        "puntos": [
                            "La incisión transversa baja tipo Kerr en el segmento uterino no contráctil es el estándar indiscutible en cesárea primaria. Frente a la incisión corporal vertical (clásica), sangra menos, cicatriza con menor riesgo de infección, genera menos adherencias intestinales y —de manera crucial— confiere un riesgo sustancialmente menor de ruptura uterina catastrófica en embarazos posteriores (permitiendo en casos selectos intento de parto tras cesárea).",
                            "La apertura central del miometrio se realiza superficialmente con bisturí hasta abombar las membranas íntegras o alcanzar la cavidad evitando lacerar la piel fetal. Una vez dentro, los dedos índices amplían la histerotomía en sentido cefalocaudal (verticalizando suavemente la tracción en lugar de desgarrar solo hacia los lados), maniobra que según ensayos aleatorizados disminuye las extensiones laterales hacia los vasos uterinos y la pérdida sanguínea.",
                            "Para la extracción en presentación cefálica se introduce suavemente la mano dominante bajo el polo cefálico flexionándolo hacia la histerotomía mientras el ayudante ejerce presión fúndica moderada y dirigida —nunca excesiva ni lateral— y se retira el separador suprapúbico. En presentación pélvica se extraen con delicadeza caderas, tronco y hombros manteniendo el dorso anterior antes de asistir la cabeza última sin hiperextensión cervical.",
                            "Ante cabeza fetal profundamente impactada en la segunda etapa del parto, no se debe forzar con los dedos hacia abajo por riesgo de extensión al cuello o fractura craneal fetal. Las opciones seguras incluyen pedir a un ayudante vaginal capacitado que eleve suavemente la presentación con la mano ahuecada («push»), ejecutar extracción podálica inversa («pull» o pie fetal) o considerar dilatación adicional del acceso cutáneo/segmento con soporte del adscrito.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una cesárea en segunda etapa tras cuatro horas de pujo no logras desimpactar la cabeza fetal con la mano derecha. ¿Qué maniobras seguras ejecutas antes de intentar una tracción violenta?",
                            "respuesta": "Suspender la tracción forzada, relajar el segmento uterino con ayuda de anestesia si hay hipertonía, asegurar adecuada longitud de la incisión abdominal y solicitar maniobra vaginal de elevación suave con mano ahuecada (push) o ejecutar extracción podálica inversa (pull) guiada por el adscrito, vigilando el riesgo de extensión de la histerotomía.",
                        },
                    },
                    {
                        "titulo": "Pinzamiento tardío, alumbramiento y oxitocina segura (fila 51)",
                        "rotulos": [
                            "Pinzamiento tardío 30–60 s",
                            "Tracción controlada del cordón",
                            "Oxitocina en infusión IV estricta",
                            "Vigilancia de hemorragia posparto",
                        ],
                        "puntos": [
                            "Si el recién nacido está vigoroso y la madre hemodinámicamente estable, el Colegio Americano de Obstetras y Ginecólogos recomienda el pinzamiento tardío del cordón umbilical entre treinta y sesenta segundos tras el nacimiento tanto en prematuros como en recién nacidos a término. Esta breve espera mejora los depósitos neonatales de hierro, reduce anemia infantil temprana y disminuye hemorragia intraventricular en pretérmino sin aumentar la hemorragia materna.",
                            "Después de pinzar y cortar el cordón —y obtener muestra de sangre del segmento fetal si existe indicación perinatal o Rh negativo materno—, la extracción placentaria debe realizarse mediante tracción suave y controlada del cordón asociada a masaje uterino o espera espontánea, en lugar de la remoción manual rutinaria. Diversos ensayos clínicos confirman que el alumbramiento dirigido reduce significativamente la pérdida sanguínea y la endometritis poscesárea.",
                            "Como uterotónico de primera línea y en estricto apego a nuestra normativa clínica institucional (OMS/FIGO), administra oxitocina de veinte a cuarenta unidades internacionales diluidas en mil mililitros de solución cristaloide en infusión intravenosa continua titulada. Nunca administres oxitocina en bolo intravenoso rápido durante la cesárea, porque precipita vasodilatación sistémica brusca, hipotensión materna grave, taquicardia refleja, náusea intensa e incluso isquemia miocárdica en pacientes con anestesia neuroaxial.",
                            "Mantén cuantificación objetiva de la pérdida sanguínea (bolsa graduada más pesaje de compresas). Recuerda que la definición global actualizada OMS/FIGO/ICM 2025 dispara el paquete de hemorragia posparto ante pérdida igual o mayor a trescientos mililitros acompañada de signos de inestabilidad hemodinámica o igual o mayor a quinientos mililitros en las primeras veinticuatro horas (la referencia tradicional de cesárea también destaca mil mililitros como umbral clásico), priorizando siempre la clínica materna temprana.",
                        ],
                        "ejercicio": {
                            "pregunta": "A los pocos segundos del nacimiento de un producto vigoroso, un compañero pide inyectar diez unidades de oxitocina sin diluir directamente por la llave venosa para contraer el útero rápido. ¿Cuál es la respuesta correcta y por qué?",
                            "respuesta": "Rechazar el bolo intravenoso rápido. En su lugar, esperar 30–60 segundos para pinzar el cordón si el recién nacido está vigoroso e iniciar oxitocina 20–40 UI diluidas en 1,000 mL de cristaloide en infusión IV controlada (OMS/FIGO), evitando hipotensión grave, taquicardia e isquemia coronaria materna.",
                        },
                    },
                    {
                        "titulo": "Histerorrafia, revisión de hemostasia y cierre final seguro",
                        "rotulos": [
                            "Un plano frente a dos planos",
                            "Exteriorización uterina selectiva",
                            "Inspección de ángulos y anexos",
                            "Conteo y prevención de retención",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "La alineación precisa de bordes, la tensión moderada y la verificación de nudos y ángulos evitan sangrados tardíos y debilitamiento de la cicatriz uterina.",
                        ),
                        "puntos": [
                            "La histerorrafia de la incisión de Kerr puede realizarse en uno o dos planos con sutura absorbible sintética calibre 0 o 1 (poliglactina 910). Aunque el ensayo CORONIS no halló diferencias importantes en resultados maternos a corto plazo entre uno y dos planos, muchos equipos prefieren cierre en doble capa no bloqueada en pacientes que desean futuros embarazos para lograr mejor espesor miometrial residual y reducir teóricamente el riesgo de nicho o dehiscencia uterina.",
                            "La exteriorización uterina temporal facilita la reparación de extensiones laterales o atonía refractory, pero no ofrece ventajas demostradas cuando el ángulo es visible dentro de la cavidad; además puede incrementar las náuseas, el dolor transoperatorio bajo bloqueo neuroaxial y rara vez embolia aérea venosa. Por tanto, el cierre intraabdominal debe intentarse siempre que la exposición y el control hemostático sean óptimos.",
                            "Antes de cerrar la pared abdominal es obligatorio revisar meticulosamente ambos ángulos de la histerotomía (sitio más frecuente de sangrado poscesárea), el fondo de saco posterior, ambos anexos, el ligamento ancho y la integridad de la vejiga urinaria (descartando hematuria franca en la sonda de Foley). Si persiste atonía, se escala oportunamente a masaje bimanual, uterotónicos de segunda línea (carbetocina, ergonovina si no hay hipertensión o misoprostol) y suturas compresivas.",
                            "Se confirma que no queden gasas o coágulos retenidos, se realiza el conteo triple completo, se cierra la fascia de forma continua sin tensión excesiva, se deja el peritoneo abierto salvo excepción, se aproxima el subcutáneo si mide dos centímetros o más y se sutura piel de modo intradérmico. Desde la recuperación inmediata se promueve contacto piel a piel, lactancia materna precoz y vigilancia estrecha de signos vitales y tono uterino.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación de Robson OMS (10 grupos) para auditoría de cesárea",
                    "columnas": ["Grupo", "Población obstétrica", "Relevancia clínica", "Intervención clave"],
                    "filas": [
                        ["1 y 2", "Nulípara, único cefálico >=37 sem (espontánea / inducida)", "Motor principal de cesárea primaria", "Criterios estrictos de labor ACOG 2024"],
                        ["3 y 4", "Multípara sin cicatriz, único cefálico >=37 sem", "Tasas esperadas bajas", "Evitar inducciones sin indicación médica"],
                        ["5", "Multípara con cesárea previa, único cefálico >=37 sem", "Consecuencia de la cesárea primaria", "Valorar parto tras cesárea seguro"],
                        ["6 y 7", "Presentación pélvica (nulípara / multípara)", "Alta proporción de cesárea", "Versión cefálica externa en elegibles"],
                        ["8, 9 y 10", "Múltiple (8), transversa/oblicua (9), pretérmino cefálico (10)", "Mayor complejidad perinatal", "Planeación individual y centro adecuado"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar oxitocina en bolo intravenoso rápido sin diluir durante la cesárea por riesgo de hipotensión severa, colapso hemodinámico e isquemia miocárdica.",
                    "Retrasar la cefazolina hasta después de pinzar el cordón umbilical u omitir azitromicina 500 mg IV en cesáreas no electivas (labor o membranas rotas).",
                    "Diagnosticar detención del trabajo de parto antes de seis centímetros de dilatación o sin haber cumplido el tiempo mínimo de contracciones adecuadas.",
                    "Forzar manualmente una cabeza fetal impactada en segunda etapa en vez de usar elevación vaginal suave o extracción podálica inversa controlada.",
                    "Dejar sin explorar un ángulo sangrante o ignorar hematuria franca en la sonda de Foley al término de la histerorrafia.",
                ],
                "perlas": [
                    "El sistema de Robson divide en diez grupos a todas las gestantes para reducir cesáreas primarias innecesarias en los grupos 1, 2 y 4.",
                    "Cefazolina 2 g IV (3 g si peso >=120 kg) dentro de 60 min preincisión más azitromicina 500 mg IV en no electiva (C/SOAP) casi divide a la mitad la endometritis.",
                    "En cesárea primaria, Misgav-Ladach / Joel-Cohen con entrada digital roma reduce tiempo quirúrgico, sangrado y fiebre frente a Pfannenstiel cortante.",
                    "La extensión roma cefalocaudal de la histerotomía de Kerr disminuye desgarros hacia las arterias uterinas comparada con corte lateral con tijera.",
                    "El pinzamiento tardío del cordón de 30 a 60 segundos beneficia al recién nacido vigoroso sin incrementar el sangrado materno.",
                    "Administra oxitocina 20–40 UI en 1,000 mL de cristaloide en infusión IV controlada; jamás la inyectes en bolo rápido.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tema más emblemático del R1 obstétrico: la operación cesárea primaria. Integraremos la clasificación de Robson, la profilaxis antibiótica moderna con azitromicina, la técnica Misgav-Ladach con histerotomía de Kerr y la infusión segura de oxitocina.",
                "puentes": [
                    "Empecemos por las indicaciones reales y los diez grupos de Robson para saber qué cesáreas son evitables desde sala de labor.",
                    "Revisemos la ventana exacta de cefazolina ajustada por peso y cuándo añadir azitromicina según el ensayo C/SOAP.",
                    "Entremos a la pared abdominal comparando la entrada roma Joel-Cohen/Misgav-Ladach frente a la disección clásica de Pfannenstiel.",
                    "Sigamos con la histerotomía transversa baja de Kerr, la ampliación cefalocaudal y el rescate seguro de una cabeza impactada.",
                    "Pensemos ahora en el recién nacido y en la madre: pinzamiento tardío, tracción controlada y oxitocina siempre en infusión diluida.",
                    "Concluyamos con la histerorrafia, la inspección de ángulos y vejiga, y el cierre ordenado rumbo a una recuperación segura.",
                ],
                "cierre": "Una gran cesárea primaria se decide con rigor, se protege antes de cortar, se extrae con delicadeza y cuida el útero pensando en la salud futura de la madre.",
            },
            "tarjetas": [
                card("¿Qué cinco variables obstétricas utiliza la clasificación de Robson de la OMS para asignar a una paciente a uno de los 10 grupos?", "Paridad, antecedente de cesárea, inicio de trabajo de parto (espontáneo/inducido/sin labor), número de fetos/presentación y edad gestacional (<37 vs. >=37 semanas)."),
                card("¿A qué grupo de Robson corresponde una primigesta de 39 semanas con feto único cefálico en trabajo de parto espontáneo?", "Grupo 1 de Robson; junto con los grupos 2 y 4 representan la prioridad mundial para prevenir la primera cesárea innecesaria."),
                card("Según la guía ACOG 2024, ¿cuál es la definición mínima para diagnosticar detención de la fase activa del trabajo de parto?", "Dilatación >=6 cm con membranas rotas y ausencia de cambio cervical tras >=4 h de contracciones adecuadas o >=6 h de contracciones inadecuadas con oxitocina."),
                card("¿Qué dosis exacta de cefazolina profiláctica se indica antes de una cesárea si la paciente pesa 125 kg y en qué momento debe administrarse?", "Cefazolina 3 g IV (2 g si <120 kg) dentro de los 60 minutos previos a la incisión cutánea, nunca después del pinzamiento del cordón."),
                card("¿Qué hallazgo clínico demostró el ensayo C/SOAP (Tita, NEJM 2016) en cesáreas no electivas?", "Añadir azitromicina 500 mg IV a la cefazolina en cesáreas durante trabajo de parto o con membranas rotas reduce casi a la mitad endometritis e infección de herida."),
                card("¿Qué antibióticos profilácticos alternativos se indican en cesárea ante alergia grave a betalactámicos?", "Clindamicina 900 mg IV más gentamicina 5 mg/kg IV dosis única, vigilando la función renal (ajustar o evitar gentamicina si TFG <30 salvo indicación vital)."),
                card("¿Por qué la técnica de Kerr (histerotomía transversa baja) es preferible a la incisión corporal clásica vertical?", "Causa menor sangrado, menor infección, menos adherencias y un riesgo sustancialmente inferior de ruptura uterina en gestaciones futuras."),
                card("¿En qué dirección se recomienda ampliar digitalmente la histerotomía de Kerr para reducir extensiones hacia los vasos uterinos?", "En sentido cefalocaudal suave con los dedos índices, lo que produce menor sangrado y menos desgarros laterales que cortar con tijera."),
                card("¿Cuál es la conducta ante una cabeza fetal profundamente impactada en la segunda etapa del parto durante una cesárea?", "Evitar tracción violenta; solicitar elevación vaginal suave con mano ahuecada («push») o extracción podálica inversa («pull») con apoyo del adscrito."),
                card("¿Qué intervalo de pinzamiento tardío del cordón recomienda ACOG en un recién nacido vigoroso obtenido por cesárea?", "De 30 a 60 segundos, mejorando los depósitos de hierro neonatal y reduciendo morbilidad en prematuros sin elevar la hemorragia materna."),
                card("¿Cómo debe administrarse la oxitocina profiláctica tras el nacimiento en cesárea y qué riesgo mortal evita esa vía?", "20 a 40 UI diluidas en 1,000 mL de cristaloide en infusión IV controlada; nunca en bolo rápido para evitar hipotensión severa, taquicardia e isquemia coronaria."),
                card("¿Qué ventaja tiene el alumbramiento por tracción controlada del cordón sobre la extracción manual rutinaria de la placenta en cesárea?", "Menor pérdida sanguínea estimada y menor incidencia de endometritis posoperatoria al evitar contaminación e inoculación bacteriana manual."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una multípara con antecedente de una cesárea previa, embarazo único de 38.4 semanas en presentación cefálica, ingresa para cesárea iterativa programada. ¿En qué grupo de la clasificación de Robson OMS queda ubicada?",
                    [
                        ("Grupo 1 de Robson", False, "El grupo 1 corresponde exclusivamente a nulíparas sin cicatriz uterina en labor espontánea."),
                        ("Grupo 3 de Robson", False, "El grupo 3 incluye multíparas sin cesárea previa en inicio espontáneo."),
                        ("Grupo 5 de Robson", True, "Exacto: toda multípara con al menos una cesárea previa, feto único cefálico >=37 semanas pertenece al grupo 5."),
                        ("Grupo 9 de Robson", False, "El grupo 9 abarca situaciones transversas u oblicuas."),
                    ],
                ),
                preg(
                    2,
                    "Una paciente de 122 kg ingresa a cesárea no electiva por fracaso de inducción con membranas rotas de siete horas, sin alergias. ¿Qué profilaxis antibiótica preincisional corresponde?",
                    [
                        ("Cefazolina 3 g IV más azitromicina 500 mg IV dentro de 60 minutos antes de incidir", True, "Correcto: 3 g por peso >=120 kg y azitromicina adyuvante por cesárea no electiva (ensayo C/SOAP), siempre antes de la incisión."),
                        ("Cefazolina 1 g IV únicamente después de pinzar el cordón umbilical", False, "Dosis insuficiente, omite azitromicina y retrasar la profilaxis tras el pinzamiento eleva la morbilidad infecciosa materna."),
                        ("Clindamicina sola por vía oral dos horas después de salir de quirófano", False, "No alcanza niveles tisulares adecuados ni cubre la incisión en ausencia de alergia."),
                        ("Vancomicina más meropenem como profilaxis de rutina en toda cesárea", False, "Uso desproporcionado de antibióticos de amplio espectro innecesarios en profilaxis estándar."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes hallazgos cumple de forma estricta con la definición de detención de la fase activa según la guía clínica ACOG 2024?",
                    [
                        ("Dilatación de 3 cm durante cinco horas con membranas íntegras", False, "Antes de 6 cm la paciente aún se halla en fase latente y no debe indicarse cesárea por detención activa."),
                        ("Dilatación de 5 cm durante tres horas sin uso de oxitocina", False, "No alcanza el umbral de 6 cm ni el tiempo mínimo con dinámica adecuada."),
                        ("Dilatación de 4 cm con contracciones cada cinco minutos durante dos horas", False, "Se encuentra en fase latente; requiere manejo expectante o conducción."),
                        ("Dilatación de 7 cm con membranas rotas sin progresión tras cinco horas de contracciones adecuadas", True, "Exacto: >=6 cm con membranas rotas y >=4 h de contracciones adecuadas (o >=6 h inadecuadas con oxitocina) define detención activa."),
                    ],
                ),
                preg(
                    4,
                    "Respecto al modo de administrar la oxitocina tras la extracción fetal en cesárea, ¿cuál enunciado se apega estrictamente a la normativa clínica vigente?",
                    [
                        ("Aplicar 10 UI en bolo IV rápido en menos de diez segundos para evitar atonía", False, "Produce vasodilatación brusca, hipotensión profunda, taquicardia refleja e isquemia miocárdica."),
                        ("Infundir 20 a 40 UI diluidas en 1,000 mL de solución cristaloide intravenosa a ritmo controlado", True, "Correcto: es la pauta segura OMS/FIGO que contrae eficazmente el útero evitando colapso hemodinámico."),
                        ("Inyectar oxitocina exclusivamente por vía oral después de pasar a piso", False, "No es eficaz por vía oral ni previene hemorragia inmediata."),
                        ("Omitir todo uterotónico en cesáreas primarias programadas", False, "El manejo activo con oxitocina es obligatorio para prevenir hemorragia posparto."),
                    ],
                ),
                preg(
                    5,
                    "Durante una cesárea primaria observas que la vejiga urinaria no está adherida ni elevada sobre el segmento uterino inferior. ¿Cuál es la evidencia respecto a disecar un colgajo vesicouterino?",
                    [
                        ("Debe disecarse y suturarse siempre con catgut para evitar fístulas", False, "No previene fístulas y sí alarga el tiempo y el riesgo de sangrado vesical."),
                        ("Sin disección vesicouterina está contraindicada la incisión de Kerr", False, "La histerotomía de Kerr suele realizarse limpiamente sin necesidad de crear un colgajo amplio."),
                        ("Omitir la creación rutinaria del colgajo vesical acorta el tiempo al nacimiento y reduce microhematuria sin aumentar lesiones vesicales", True, "Exacto: los ensayos aleatorizados recomiendan omitir la disección rutinaria salvo vejiga adherida, alta o anatomía compleja."),
                        ("Aumenta obligatoriamente la incidencia de placenta previa en el siguiente embarazo", False, "No existe esa asociación fisiopatológica."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de las siguientes maniobras al extraer la placenta durante una cesárea primaria reduce la pérdida sanguínea y la endometritis poscesárea?",
                    [
                        ("Tracción suave y controlada del cordón umbilical asociada a masaje uterino o espera espontánea", True, "Correcto: reduce significativamente el sangrado y la inoculación bacteriana intrauterina frente a la remoción manual."),
                        ("Despegamiento manual vigoroso inmediato apenas sale la cabeza fetal", False, "Aumenta la pérdida hemática y casi duplica el riesgo de endometritis."),
                        ("Curetaje rutinario enérgico de toda la cavidad endometrial con gasa seca y cureta metálica", False, "Traumatiza el endometrio, eleva sangrado y favorece adherencias futuras."),
                        ("Dejar la placenta retenida tres horas esperando expulsión vaginal", False, "Retrasar el alumbramiento con histerotomía abierta dispara hemorragia e infección."),
                    ],
                ),
                preg(
                    7,
                    "En una cesárea electiva a las 39 semanas se obtiene un recién nacido vigoroso que llora espontáneamente. ¿Cuál es la recomendación respecto al cordón umbilical?",
                    [
                        ("Pinzar y cortar de inmediato en menos de cinco segundos", False, "Priva al neonato de transferencia placentaria fisiológica de sangre y hierro."),
                        ("Exprimir vigorosamente el cordón diez veces antes de cortar en todo prematuro extremo", False, "El ordeño no sustituye el pinzamiento tardío y no se recomienda en prematuros extremos por riesgo hemorrágico."),
                        ("Esperar cinco minutos completos antes de evaluar al neonato y administrar uterotónicos", False, "Excede el rango estándar recomendado y retrasa el manejo del tercer periodo."),
                        ("Realizar pinzamiento tardío entre 30 y 60 segundos mientras se brinda calor y secado", True, "Exacto: recomendado por ACOG CO 814 para mejorar depósitos de hierro y desenlaces neonatales sin aumentar hemorragia materna."),
                    ],
                ),
                preg(
                    8,
                    "Al revisar el campo quirúrgico tras concluir la histerorrafia, observas que el extremo izquierdo continúa sangrando y la orina en la bolsa de la sonda de Foley se tornó francamente roja con coágulos. ¿Qué sospecha prioritaria obliga a actuar de inmediato?",
                    [
                        ("Infección urinaria leve manejable con hidratación oral al día siguiente", False, "La hematuria macroscópica aguda pos-histerotomía sugiere traumatismo quirúrgico, no cistitis simple."),
                        ("Lesión vesical o extensión lateral cercana al trígono que requiere inspección cuidadosa, apoyo del adscrito y prueba de integridad vesical", True, "Correcto: la hematuria franca intraoperatoria es bandera roja de lesión vesical que debe repararse en el mismo acto."),
                        ("Efecto benigno esperado de la infusión lenta de oxitocina", False, "La oxitocina no causa hematuria macroscópica con coágulos."),
                        ("Reacción normal de la clorhexidina cutánea", False, "No guarda relación alguna con sangrado dentro de la vejiga."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Cesárea primaria en paciente con obesidad y ruptura de membranas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Una nulípara de 39.2 semanas, feto único cefálico y 124 kg de peso ingresa en trabajo de parto espontáneo (Robson 1). Tras 10 horas de membranas rotas y 5 horas detenida en 7 cm con contracciones adecuadas se indica cesárea primaria. ¿Qué indicación preincisional ordenas?",
                        "opciones": [
                            {"t": "Cefazolina 3 g IV más azitromicina 500 mg IV dentro de 60 min previos a incidir y limpieza vaginal con yodopovidona", "ok": True, "ir": "n2", "fb": "Exacto: peso >=120 kg requiere 3 g de cefazolina y la cesárea no electiva en labor/RPM exige azitromicina adyuvante (C/SOAP)."},
                            {"t": "Cefazolina 2 g IV únicamente después de extraer la placenta", "ok": False, "ir": "n1", "fb": "Subdosificada para 124 kg, tardía y sin azitromicina adyuvante."},
                            {"t": "Esperar sin antibióticos porque aún no tiene fiebre", "ok": False, "ir": "n1", "fb": "La profilaxis previene endometritis e infección de herida incluso en pacientes afebriles."},
                        ],
                    },
                    "n2": {
                        "texto": "Accedes por técnica de Joel-Cohen/Misgav-Ladach e histerotomía de Kerr. Al abrir la cavidad uterina, amplías la incisión digitalmente en sentido cefalocaudal y nace un recién nacido vigoroso que llora de inmediato. ¿Cuál es la secuencia correcta?",
                        "opciones": [
                            {"t": "Pinzar cordón en <5 s, extraer placenta a mano e inyectar oxitocina 10 UI en bolo IV rápido", "ok": False, "ir": "n2", "fb": "Reúne tres prácticas contrarias a la evidencia: priva de pinzamiento tardío, aumenta endometritis y arriesga hipotensión grave."},
                            {"t": "Pinzar cordón a los 30–60 s, realizar tracción controlada del cordón e infundir oxitocina 20–40 UI en 1,000 mL de cristaloide IV", "ok": True, "ir": "n3", "fb": "Excelente ejecución obstétrica acorde con ACOG CO 814 y OMS/FIGO."},
                            {"t": "No usar oxitocina para no provocar náuseas y dejar la placenta 20 min", "ok": False, "ir": "n2", "fb": "Eleva gravemente el riesgo de atonía y hemorragia posparto."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras el alumbramiento completo y cierre en dos planos no bloqueados, notas un sangrado moderado acumulado estimado en 480 mL y la paciente presenta frecuencia cardiaca de 122 lpm y presión arterial de 88/54 mmHg. ¿Qué criterio activas?",
                        "opciones": [
                            {"t": "Descartar hemorragia posparto porque aún no llega exactamente a 1,000 mL", "ok": False, "ir": "n3", "fb": "Peligroso: la inestabilidad hemodinámica manda sobre el umbral numérico clásico; OMS/FIGO/ICM 2025 ya activa paquete con >=300 mL + signos de hipovolemia."},
                            {"t": "Activar respuesta temprana de hemorragia posparto, revisar tono/ángulos/tejido/coagulación, optimizar volumen y pedir ayuda sin demora", "ok": True, "ir": "fin", "fb": "Decisión que salva vidas: la taquicardia e hipotensión obligan a actuar de inmediato antes de un colapso mayor."},
                            {"t": "Cerrar rápido la piel y valorar signos vitales en recuperación en dos horas", "ok": False, "ir": "n3", "fb": "Retrasar el control hemodinámico y quirúrgico puede ser fatal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste la cesárea primaria segura: auditoría Robson, profilaxis con cefazolina + azitromicina, técnica Misgav-Ladach/Kerr, pinzamiento tardío y oxitocina en infusión IV.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO Statement on Caesarean Section Rates — Robson Classification System", "anio": 2015, "url": "https://www.who.int/publications/i/item/WHO-RHR-15.02"},
                {"nombre": "ACOG Clinical Practice Guideline No. 8 — First and Second Stage Labor Management", "anio": 2024, "url": "https://doi.org/10.1097/AOG.0000000000005447"},
                {"nombre": "ACOG Practice Bulletin No. 199 — Use of Prophylactic Antibiotics in Labor and Delivery", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002833"},
                {"nombre": "Tita et al. (C/SOAP Trial) — Adjunctive Azithromycin Prophylaxis for Cesarean Delivery (NEJM)", "anio": 2016, "url": "https://doi.org/10.1056/NEJMoa1602044"},
                {"nombre": "ACOG Committee Opinion No. 814 — Delayed Umbilical Cord Clamping After Birth", "anio": 2020, "url": "https://doi.org/10.1097/AOG.0000000000004167"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b6-procedimientos-menores-ameu-lui",
            "numero": 3,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Procedimientos menores ginecoobstétricos",
            "subtitulo": "Aspiración manual endouterina (AMEU preferida por OMS 2022), profilaxis con doxiciclina 200 mg VO, indicaciones y riesgos del LUI (perforación y Asherman), marsupialización de Bartholin y biopsias cervical y endometrial",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "AMEU frente a legrado uterino instrumentado (LUI), profilaxis con doxiciclina y bloqueo paracervical, alarma de perforación uterina, marsupialización de Bartholin y biopsias de cérvix y endometrio",
            "preguntaInicial": "Una mujer de 27 años G2P1 con aborto incompleto de nueve semanas hemodinámicamente estable solicita evacuación uterina hoy: ¿por qué eliges AMEU sobre legrado cortante, qué antibiótico profiláctico administras antes, qué signos te alertan de perforación uterina durante el procedimiento y cuándo evalúas inmunoglobulina anti-D?",
            "resumen": {
                "intro": "Gran parte de la actividad procedimental del residente de primer año ocurre fuera de la gran cirugía abdominal: evacuaciones uterinas del primer trimestre, tratamiento de quistes o abscesos de Bartholin y biopsias diagnósticas de cérvix y endometrio. Aunque se etiquetan como procedimientos menores, un error técnico provoca perforación uterina, sinequias irreversibles de Asherman o retraso diagnóstico de cáncer. Ejecutarlos con asepsia, analgesia respetuosa y criterio basado en las guías de la OMS 2022 eleva drásticamente la seguridad de la paciente.",
                "secciones": [
                    {
                        "titulo": "Aspiración manual endouterina (AMEU): estándar preferido sobre LUI",
                        "rotulos": [
                            "Recomendación OMS 2022",
                            "Cánulas, vacío y preparación",
                            "Signos de evacuación completa",
                            "Profilaxis con doxiciclina e inmunoglobulina",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b6-svg-procedimientos-menores",
                            "Resumen operativo de AMEU frente a LUI, profilaxis con doxiciclina, prevención de perforación/Asherman, marsupialización de Bartholin y biopsias.",
                        ),
                        "puntos": [
                            "Tanto la guía de atención al aborto de la Organización Mundial de la Salud 2022 como la Federación Internacional de Ginecología y Obstetricia establecen categóricamente que la aspiración manual endouterina (AMEU) debe preferirse sobre el legrado uterino instrumentado (LUI) con legra metálica cortante en la pérdida gestacional y aborto incompleto hasta doce a catorce semanas. La AMEU produce menos pérdida sanguínea, menos dolor, menor tiempo de estancia y una reducción marcada de perforaciones uterinas y síndrome de Asherman.",
                            "La preparación exige consentimiento informado, tacto bimanual previo para precisar tamaño, posición (anteversión o retroversión) y sensibilidad uterina, maduración cervical previa si el cérvix está cerrado (misoprostol cuatrocientos microgramos según protocolo), vaciamiento vesical y analgesia multimodal: un antiinflamatorio no esteroideo más bloqueo paracervical con diez a veinte mililitros de lidocaína al uno por ciento en los cuadrantes adecuados evitando inyección intravascular. Nota: la precaución fetal de AINE aplica al embarazo viable, no tras decidir evacuación.",
                            "La técnica se ejecuta con asepsia vaginal, pinzamiento del labio anterior cervical con pinza de Pozzi, inserción suave de la cánula flexible acorde a la edad gestacional (milímetros equivalentes a semanas aproximadas) hasta palpar suavemente el fondo y retirar un centímetro antes de activar la jeringa de sesenta mililitros cargada a vacío (seiscientos milímetros de mercurio). Se aspiran las paredes con rotación lenta de trescientos sesenta grados sin salir del orificio interno para conservar el vacío.",
                            "Los cuatro signos clásicos de evacuación completa son: sensación táctil rugosa o áspera (como papel de lija) al deslizar la cánula, aparición de espuma roja rosada en la cánula sin tejido restante, contracción firme del útero abrazando la cánula y cese progresivo del sangrado; siempre se inspecciona el tejido aspirado en gasa o agua para confirmar vellosidades coriales. Como profilaxis antibiótica obligatoria se indica doxiciclina doscientos miligramos por vía oral dosis única preprocedimiento (ACOG PB 200 / OMS 2022), además de evaluar inmunoglobulina anti-D si la paciente es Rh negativa no sensibilizada.",
                        ],
                    },
                    {
                        "titulo": "Legrado uterino instrumentado (LUI): indicaciones residuales y complicaciones",
                        "rotulos": [
                            "Indicaciones selectivas actuales",
                            "Reconocimiento de perforación uterina",
                            "Manejo inmediato de perforación",
                            "Síndrome de Asherman y prevención",
                        ],
                        "puntos": [
                            "El legrado cortante metálico dejó de ser el tratamiento rutinario del aborto en el primer trimestre y queda reservado para escenarios seleccionados: restos placentarios adheridos o posparto tardíos donde la AMEU no logra evacuación completa, sospecha de neoplasia trofoblástica o malignidad endometrial cuando se carece de histeroscopía o cánula adecuada, o ausencia temporal de equipo de aspiración en urgencias con hemorragia incontrolable.",
                            "La perforación uterina ocurre con mayor frecuencia durante la dilatación cervical o con la legra rígida, especialmente en útero retroverso, posparto, séptico o con cicatriz previa. Los datos clásicos son: pérdida súbita de la resistencia apical, introducción del instrumento más allá de la histerometría previa, dolor abdominal agudo, taquicardia, hipotensión o aparición de grasa amarilla, epiplón o tejido intestinal en el aspirado o la legra.",
                            "Ante cualquier sospecha de perforación, detén inmediatamente el procedimiento y retira el instrumento con delicadeza sin volver a introducirlo. Avisa de inmediato al médico adscrito, estabiliza la vía aérea y hemodinamia con cristaloides, solicita biometría hemática y pruebas cruzadas. Si la perforación fue medial/pequeña con instrumento romo y la paciente está estable, puede considerarse observación estrecha hospitalaria; si es lateral (vasos uterinos), con legra cortante, succión activa o inestabilidad, exige laparoscopía o laparotomía exploradora urgente.",
                            "El síndrome de Asherman consiste en sinequias o adherencias intrauterinas fibrosas derivadas del daño de la capa basal del endometrio, manifestándose con hipomenorrea, amenorrea secundaria, dismenorrea o infertilidad. Su incidencia aumenta dramáticamente tras legrado cortante vigoroso, sobre todo en útero posparto o con endometritis activa; prevenirlo implica evitar el raspado agresivo y privilegiar siempre AMEU o histeroscopía dirigida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante un legrado metálico por restos posparto percibes súbitamente que la legra se introduce tres centímetros más de lo medido y desaparece el tope fúndico. ¿Cuál es tu acción inmediata y qué decide entre observación o cirugía?",
                            "respuesta": "Suspender el procedimiento en ese instante, retirar suavemente la legra, llamar al adscrito, canalizar y monitorizar signos vitales con biometría hemática y cruce. Si hubo succión activa, legra cortante en posición lateral, sospecha de lesión visceral, grasa en el aspirado o inestabilidad hemodinámica se requiere laparoscopía o laparotomía urgente; solo perforaciones pequeñas romas completamente estables permiten vigilancia estrecha.",
                        },
                    },
                    {
                        "titulo": "Seguridad, consentimiento y analgesia en procedimientos ambulatorios",
                        "rotulos": [
                            "Evaluación clínica y laboratorio",
                            "Consentimiento con lenguaje claro",
                            "Bloqueo paracervical seguro",
                            "Egreso y signos de alarma",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-vestido-quirurgico",
                            "Las precauciones estándar, guantes estériles y barrera ocular protegen al residente contra salpicaduras de sangre y líquidos biológicos durante la evacuación uterina.",
                        ),
                        "puntos": [
                            "Antes de iniciar cualquier procedimiento menor verifica el grupo sanguíneo y factor Rh, hemoglobina basal si hubo sangrado abundante, signos vitales estables, ausencia de infección pélvica aguda no tratada y descartar firmemente embarazo ectópico cuando la pérdida gestacional carece de ultrasonido intrauterino confirmado. Si se sospecha aborto séptico, inicia antibióticos intravenosos de amplio espectro y estabiliza antes de evacuar el foco.",
                            "El consentimiento informado debe explicarse en lenguaje sencillo e incluir beneficios, alternativas (manejo expectante o médico con misoprostol cuando aplique), molestias esperadas y complicaciones posibles: sangrado persistente, restos retenidos, infección, lesión cervical, perforación uterina, necesidad eventual de cirugía abdominal y formación de adherencias. En pacientes adolescentes o vulnerables es indispensable proteger la confidencialidad y el respeto absoluto según la normativa mexicana.",
                            "Para el bloqueo paracervical con lidocaína al uno por ciento, se recomienda infiltrar superficialmente el sitio de la pinza de Pozzi y luego entre uno y dos centímetros de profundidad en la unión cervicovaginal (habitualmente posiciones de las cuatro y ocho horas, o tres, cinco, siete y nueve), aspirando siempre antes de inyectar para descartar punción vascular y respetar la dosis máxima segura de lidocaína sin epinefrina (aproximadamente cuatro punto cinco miligramos por kilogramo).",
                            "Al egresar tras una AMEU sin complicaciones, la paciente debe comprender que un sangrado leve o cólico similar a menstruación puede durar varios días. No se indican antibióticos prolongados de rutina tras una dosis única de doxiciclina. Se ofrece consejería anticonceptiva inmediata (DIU o implante si lo desea y no hay sepsis) y se explican datos de alarma: fiebre, sangrado que empapa dos o más toallas sanitarias por hora durante dos horas seguidas o dolor abdominal severo.",
                        ],
                    },
                    {
                        "titulo": "Marsupialización de quiste y absceso de la glándula de Bartholin",
                        "rotulos": [
                            "Indicación y exclusión maligna",
                            "Técnica de incisión y eversión",
                            "Antibióticos y cuidados posoperatorios",
                            "Comparación con incisión simple y Word",
                        ],
                        "puntos": [
                            "Los quistes y abscesos de la glándula de Bartholin se ubican en la región posterolateral del vestíbulo vaginal (posiciones de las cuatro o las ocho horas). La simple incisión y drenaje presenta tasas muy altas de recurrencia porque los bordes cutáneos se cierran prematuramente, por lo que no se recomienda como medida definitiva. La marsupialización está indicada en quistes sintomáticos no agudos, recidivas o falla previa del catéter de Word; en mujeres de cuarenta años o más debe realizarse biopsia para descartar carcinoma.",
                            "Bajo anestesia local infiltrativa o regional/sedación si el absceso es muy doloroso, se coloca la paciente en litotomía con asepsia vulvovaginal. Se practica una incisión vertical de uno punto cinco a dos centímetros en la cara mucosa interna del vestíbulo —justo por fuera del anillo himeneal, evitando la piel queratinizada externa— para crear una abertura amplia que respete la anatomía estética y la lubricación fisiológica.",
                            "Se evacua el contenido purulento o mucinoso (tomando cultivo si hay recurrencia, falla terapéutica o sospecha de infección de transmisión sexual), se rompen delicadamente los tabiques internos con el dedo o pinza y se irriga con solución salina tibia. Acto seguido, los bordes de la pared del quiste se evierten y se suturan a la mucosa vestibular con puntos separados de sutura absorbible sintética 2-0 o 3-0 creando un nuevo ostium permanente.",
                            "Los cuidados en casa consisten en baños de asiento con agua tibia dos a tres veces al día durante una semana, higiene suave, analgesia con paracetamol o antiinflamatorio y abstinencia sexual temporal hasta la cicatrización. Los antibióticos sistémicos no son necesarios tras el drenaje adecuado en una mujer sana sin celulitis extensa; se reservan para fiebre, celulitis periférica, inmunosupresión, embarazo o alto riesgo de estafilococo resistente a meticilina.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 46 años acude con un aumento de volumen persistente e indurado en la glándula de Bartholin izquierda que no responde a medidas locales. ¿Qué paso diagnóstico adicional no debes omitir al intervenirla?",
                            "respuesta": "Tomar biopsia de la pared del quiste o realizar escisión orientada para estudio histopatológico, dado que en mujeres >=40 años existe mayor riesgo de carcinoma primario de glándula de Bartholin y un drenaje aislado podría retrasar el diagnóstico.",
                        },
                    },
                    {
                        "titulo": "Biopsia de cérvix y biopsia endometrial por aspiración (Pipelle)",
                        "rotulos": [
                            "Biopsia cervical dirigida",
                            "Hemostasia y contraindicaciones",
                            "Indicaciones de biopsia endometrial",
                            "Sensibilidad y límite ante pólipos",
                        ],
                        "puntos": [
                            "La biopsia cervical en sacabocados se indica ante lesiones macroscópicas sospechosas, citología anormal de alto grado o hallazgos colposcópicos anómalos. Debe dirigirse exactamente hacia la zona de transformación o áreas acetoblancas/yodonegativas de mayor severidad usando pinza de biopsia tipo Tischler o Kevorkian. El espécimen se sumerge de inmediato en formol al diez por ciento rotulado con sitio horario preciso (por ejemplo, radio de las doce).",
                            "El sangrado posterior a una biopsia cervical suele ceder con compresión directa mediante hisopo, aplicación tópica de solución de Monsel (subsulfato férrico) o nitrato de plata; rara vez requiere sutura hemostática o taponamiento vaginal temporal. En pacientes embarazadas puede tomarse biopsia dirigida de lesión sospechosa de cáncer invasor con extrema cautela, pero está estrictamente contraindicado realizar legrado endocervical por riesgo de ruptura de membranas y sangrado grave.",
                            "La biopsia endometrial ambulatoria mediante cánula aspirativa de Pipelle constituye la primera línea para descartar hiperplasia o carcinoma endometrial. Está indicada en todo sangrado uterino posmenopáusico con grosor endometrial anormal (usualmente mayor de cuatro milímetros en ultrasonido transvaginal, o persistente según ACOG CO 734), en sangrado uterino anormal desde los cuarenta y cinco años y en menores de cuarenta y cinco años con factores de riesgo como obesidad, anovulación crónica, síndrome de ovario poliquístico o síndrome de Lynch.",
                            "La cánula flexible de Pipelle se introduce hasta el fondo sin anestesia general, se retira el émbolo creando vacío y se realizan pasadas longitudinales rotatorias de ciento ochenta a trescientos sesenta grados obteniendo una sensibilidad superior al noventa por ciento para cáncer endometrial difuso. Sin embargo, si el sangrado persiste pese a un resultado histológico benigno o muestra insuficiente, recuerda que una biopsia ciega omite lesiones focales como pólipos o cánceres localizados y exige histeroscopía diagnóstica dirigida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 58 años con sangrado posmenopáusico presenta endometrio de 8 mm en ultrasonido y una biopsia Pipelle reportada como «tejido endometrial benigno insuficiente», pero vuelve dos meses después con nuevo sangrado. ¿Qué estudio sigue?",
                            "respuesta": "Histeroscopía diagnóstica con biopsia dirigida o legrado fraccionado bajo visualización, porque una biopsia ciega negativa o insuficiente no descarta patología focal (pólipo, hiperplasia localizada o carcinoma focal) ante sangrado persistente.",
                        },
                    },
                    {
                        "titulo": "Prevención de infecciones, manejo de patología y cultura de seguridad",
                        "rotulos": [
                            "Envío de muestras e histopatología",
                            "Criterios de referencia oportuna",
                            "Higiene y control de síntomas",
                            "Acompañamiento centrado en la paciente",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-preop",
                            "La evaluación clínica previa ordenada —estado hemodinámico, hemoglobina, Rh, comorbilidades y consentimiento— garantiza procedimientos menores seguros desde el primer año.",
                        ),
                        "puntos": [
                            "Toda muestra obtenida —vellosidades coriales en sospecha de aborto completo/mola, pared de quiste de Bartholin en pacientes de cuarenta años o más, fragmentos cervicales y cilindros endometriales— debe enviarse a anatomía patológica con etiquetado correcto, hora, edad, antecedentes menstruales y diagnóstico presuntivo. En el aborto, observar vellosidades macroscópicas ayuda a descartar embarazo ectópico oculto, aunque si existe duda clínica o ausencia de tejido siempre se correlaciona con gonadotropina coriónica seriada.",
                            "La ausencia de vellosidades tras una evacuación uterina obliga a encender la alarma inmediata de embarazo ectópico no diagnosticado (o decidualización endometrial por gestación extrauterina) y activar seguimiento estricto con curva cuantitativa de fracción beta y ultrasonido transvaginal antes de egresar sin plan. Igualmente, todo tejido vesicular «en racimo de uvas» sugiere enfermedad trofoblástica gestacional y requiere seguimiento oncológico estricto.",
                            "En el consultorio y la sala de procedimientos, mantener privacidad visual, explicar cada paso verbalmente antes de tocar a la paciente («voy a colocar el espejo vaginal tibio») y respetar su derecho a detener el procedimiento ante dolor insoportable evita experiencias traumáticas y violencia obstétrica. Un trato empático disminuye incluso la respuesta vasovagal mediada por el estímulo cervical.",
                            "Finalmente, el residente de primer año nunca debe prolongar un procedimiento menor cuando la anatomía es confusa, la dilatación resulta imposible, el sangrado excede lo esperado o la paciente se inestabiliza. Pedir supervisión temprana ante un cérvix estenótico, una masa anexial asociada o una sospecha de perforación protege la fertilidad futura, la integridad orgánica y la vida de la paciente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de procedimientos menores ginecoobstétricos",
                    "columnas": ["Procedimiento", "Indicación principal", "Profilaxis / clave técnica", "Riesgo mayor a vigilar"],
                    "filas": [
                        ["AMEU (OMS 2022)", "Aborto incompleto / pérdida <12–14 sem", "Doxiciclina 200 mg VO + bloqueo paracervical", "Retención, perforación rara, anti-D si Rh-"],
                        ["LUI (cortante)", "Solo si AMEU no disponible/falla o restos", "Evitar raspado agresivo y posparto vigoroso", "Perforación uterina y síndrome de Asherman"],
                        ["Marsupialización", "Quiste/absceso Bartholin recurrente", "Incisión mucosa vestibular; biopsia si >=40 a", "Recidiva si cierre precoz; neoplasia oculta"],
                        ["Biopsia cervical", "Lesión visible o colposcopía anormal", "Dirigida; hemostasia con Monsel", "No legrado endocervical en embarazo"],
                        ["Biopsia Pipelle", "Sangrado posmenopáusico o >=45 a / riesgo", "Aspiración 360°; >90 % sensibilidad difusa", "Falso negativo en lesiones focales (histeroscopía)"],
                    ],
                },
                "banderas_rojas": [
                    "Preferir sistemáticamente el legrado uterino metálico cortante (LUI) sobre la AMEU en abortos del primer trimestre pese a la recomendación OMS 2022.",
                    "Continuar instrumentando el útero ante pérdida súbita de resistencia apical, rebasar la histerometría previa o visualizar grasa en el aspirado.",
                    "Realizar legrado endocervical en una paciente embarazada con citología anormal por riesgo grave de ruptura de membranas y hemorragia.",
                    "Omitir biopsia de la pared de una glándula de Bartholin en pacientes de cuarenta años o más o conformarse con incisión y drenaje simples en recidivas.",
                    "Descartar cáncer endometrial únicamente con una biopsia Pipelle negativa o insuficiente en una paciente cuyo sangrado posmenopáusico persiste.",
                ],
                "perlas": [
                    "Según OMS 2022, la AMEU supera al LUI cortante en dolor, sangrado, perforación y prevención de síndrome de Asherman.",
                    "Una dosis única de doxiciclina 200 mg VO antes de la evacuación uterina reduce significativamente la infección pélvica posaborto.",
                    "Los cuatro signos de evacuación completa en AMEU son: sensación áspera, espuma roja, contracción uterina y vellosidades en la inspección.",
                    "Ante ausencia de vellosidades coriales tras AMEU, piensa primero en embarazo ectópico oculto y solicita curva de hCG seriada.",
                    "En Bartholin, incide siempre en la cara mucosa vestibular y recuerda biopsiar en toda paciente de 40 años o más.",
                    "La biopsia Pipelle detecta más de 90 % de los cánceres endometriales difusos, pero sangrado persistente exige histeroscopía dirigida.",
                ],
            },
            "guion": {
                "entrada": "En este tercer tema dominamos los procedimientos menores del R1 ginecoobstétrico: por qué la AMEU desplazó al legrado cortante, cómo prevenir perforación y Asherman, cómo marsupializar Bartholin y cómo tomar biopsias seguras.",
                "puentes": [
                    "Comencemos por la aspiración manual endouterina recomendada por la OMS 2022, sus cuatro signos de vaciamiento y la doxiciclina profiláctica.",
                    "Revisemos las pocas indicaciones que aún tiene el legrado metálico y cómo reaccionar en segundos ante una perforación uterina.",
                    "Aseguremos la preparación preprocedimiento, el consentimiento informado empático, el bloqueo paracervical seguro y la dosis anti-D.",
                    "Pasemos al vestíbulo vaginal para ejecutar la marsupialización de Bartholin y recordar cuándo descartar carcinoma.",
                    "Analicemos la biopsia cervical dirigida y la biopsia endometrial Pipelle, incluyendo sus límites ante lesiones focales.",
                    "Cerremos con el seguimiento histopatológico, la alarma de ectópico sin vellosidades y cuándo pedir ayuda al adscrito.",
                ],
                "cierre": "Un procedimiento menor bien indicado, con anestesia digna, profilaxis exacta y mano suave, protege la fertilidad y evita tragedias innecesarias.",
            },
            "tarjetas": [
                card("¿Por qué la guía OMS 2022 recomienda la AMEU sobre el legrado uterino instrumentado (LUI) cortante?", "Porque ofrece menor pérdida sanguínea, menos dolor, estancia más breve y menor riesgo de perforación uterina y síndrome de Asherman."),
                card("¿Qué antibiótico profiláctico y en qué dosis se recomienda antes de una evacuación uterina por aborto incompleto o diferido?", "Doxiciclina 200 mg VO en dosis única preprocedimiento (ACOG PB 200 / OMS 2022), reduciendo endometritis e infección pélvica posaborto."),
                card("¿Cuáles son los cuatro signos clásicos que confirman evacuación uterina completa durante una AMEU?", "Sensación áspera o rugosa en las paredes, espuma roja/rosada en la cánula, útero contraído firmemente sobre la cánula e identificación de vellosidades coriales en el tejido."),
                card("¿Qué diagnóstico de alto riesgo obliga a descartar inmediatamente si no se identifican vellosidades coriales en el aspirado de una AMEU?", "Un embarazo ectópico no diagnosticado (requiere curva seriada de hCG beta y ultrasonido transvaginal antes de egresar sin plan)."),
                card("¿Qué signos intraoperatorios durante una AMEU o LUI indican perforación uterina y cuál es el primer paso?", "Pérdida súbita de resistencia, sobrepasar histerometría, dolor agudo o grasa/epiplón en el aspirado. Primer paso: detener el procedimiento, retirar suavemente y avisar al adscrito."),
                card("¿Qué manifestación clínica tardía caracteriza al síndrome de Asherman tras un legrado uterino cortante vigoroso?", "Hipomenorrea, amenorrea secundaria, dismenorrea cíclica o infertilidad causadas por sinequias/adherencias fibrosas intrauterinas."),
                card("¿En qué situación es obligatorio tomar una biopsia de la pared del quiste de Bartholin al realizar marsupialización?", "En mujeres de 40 años o más (o ante induración/masa fija atípica) para descartar carcinoma primario de la glándula de Bartholin."),
                card("¿Por qué la incisión de la marsupialización de Bartholin debe trazarse en la cara mucosa vestibular y no en la piel externa?", "Mantiene el nuevo ostium funcional hacia el vestíbulo para lubricación normal, mejora la cicatrización estética y evita fístulas cutáneas dolorosas."),
                card("¿Cuándo están indicados los antibióticos sistémicos tras drenar o marsupializar un absceso de Bartholin?", "Solo si existe fiebre, celulitis periférica extensa, inmunosupresión, embarazo o sospecha de estafilococo resistente; no se requieren de rutina en pacientes sanas."),
                card("¿Qué hemostáticos tópicos se utilizan habitualmente tras una biopsia cervical en sacabocados y qué procedimiento está prohibido en embarazo?", "Solución de Monsel (subsulfato férrico) o nitrato de plata; está estrictamente contraindicado el legrado endocervical durante la gestación."),
                card("¿A partir de qué criterios se indica una biopsia endometrial ambulatoria tipo Pipelle?", "Todo sangrado posmenopáusico con endometrio anormal o persistente, sangrado uterino anormal >=45 años o <45 años con factores de riesgo (obesidad, anovulación crónica, síndrome de Lynch)."),
                card("¿Qué acción sigue ante una paciente con sangrado posmenopáusico persistente cuya biopsia Pipelle reporta tejido insuficiente o benigno?", "Realizar histeroscopía diagnóstica con biopsia dirigida, pues el muestreo ciego puede pasar por alto pólipos o carcinomas endometriales focales."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 24 años hemodinámicamente estable con diagnóstico ultrasonográfico de aborto incompleto de 9 semanas requiere evacuación uterina. De acuerdo con la guía de la OMS 2022, ¿cuál es la estrategia de primera elección?",
                    [
                        ("Aspiración manual endouterina (AMEU) con doxiciclina 200 mg VO preprocedimiento y bloqueo paracervical", True, "Exacto: AMEU supera al LUI en seguridad y menor riesgo de Asherman, y la dosis única de doxiciclina reduce infección posaborto."),
                        ("Legrado uterino metálico cortante bajo anestesia general seguido de antibiótico oral 14 días", False, "Mayor riesgo de perforación y sinequias; no se recomiendan antibióticos prolongados tras evacuación no complicada."),
                        ("Solo observación durante seis meses pese a sangrado activo", False, "Prolongar sangrado e inestabilidad resulta inseguro cuando se requiere evacuación."),
                        ("Histerectomía abdominal total de urgencia", False, "Completamente desproporcionado en una paciente joven estable con aborto incompleto."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál de los siguientes hallazgos indica con mayor probabilidad la necesidad de laparoscopía o laparotomía urgente tras una perforación uterina sospechada durante un LUI?",
                    [
                        ("Sensación de pequeño tope medial blando con paciente normotensa y sin dolor", False, "Una perforación pequeña roma en línea media estable suele poder vigilarse estrechamente."),
                        ("Hemoglobina sin cambios y ausencia de líquido libre en ultrasonido a las seis horas", False, "Datos tranquilizadores que apoyan manejo conservador bajo observación."),
                        ("Aparición súbita de grasa amarilla en la legra, dolor pélvico agudo o taquicardia progresiva", True, "Correcto: sugiere lesión intestinal, epiploica o vascular activa que requiere exploración quirúrgica inmediata."),
                        ("Presencia esperada de vellosidades coriales blanquecinas tras aspiración limpia", False, "Las vellosidades son el tejido intrauterino esperado en una evacuación completa."),
                    ],
                ),
                preg(
                    3,
                    "Tras una AMEU por supuesta pérdida gestacional de siete semanas, lavas el material aspirado y no identificas vellosidades coriales ni saco gestacional; además no había ultrasonido previo concluyente. ¿Qué sospecha prioritaria obliga a actuar?",
                    [
                        ("Aborto séptico resuelto que permite alta sin seguimiento", False, "La ausencia de vellosidades no descarta embarazo ni sepsis."),
                        ("Embarazo ectópico no diagnosticado que requiere curva de hCG beta y ultrasonido transvaginal", True, "Exacto: ante falta de vellosidades coriales se debe descartar gestación extrauterina para evitar ruptura tubárica mortal."),
                        ("Síndrome de Asherman congénito confirmado", False, "Las adherencias intrauterinas no explican por sí solas una prueba de embarazo positiva sin vellosidades."),
                        ("Quiste de Bartholin roto", False, "No tiene relación anatómica con el aspirado endometrial."),
                    ],
                ),
                preg(
                    4,
                    "En una mujer de 48 años con quiste sintomático recidivante de la glándula de Bartholin derecha, ¿cuál es el manejo más apropiado?",
                    [
                        ("Incisión cutánea externa de 5 mm sin sutura ni seguimiento", False, "Presenta muy alta tasa de recurrencia y deja cicatriz en piel externa."),
                        ("Antibiótico oral exclusivo durante 21 días sin drenaje", False, "No resuelve un quiste ni una colección encapsulada."),
                        ("Marsupialización con incisión en cara mucosa vestibular más biopsia de la pared para descartar carcinoma", True, "Correcto: la marsupialización crea un ostium duradero y la edad >=40 años obliga a excluir neoplasia."),
                        ("Cauterización ciega profunda con electrocauterio monopolar", False, "Produce quemadura vestibular grave, estenosis y omite el diagnóstico histológico."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de las siguientes afirmaciones es correcta respecto a la toma de biopsia cervical durante el embarazo en una paciente con lesión sospechosa de cáncer invasor?",
                    [
                        ("Se prohíbe cualquier biopsia hasta dos años después del parto", False, "Retrasar el diagnóstico de cáncer invasor compromete gravemente la vida materna."),
                        ("Es obligatorio realizar siempre legrado endocervical vigoroso", False, "El legrado endocervical está contraindicado en el embarazo por riesgo de ruptura de membranas y hemorragia."),
                        ("La biopsia debe tomarse a través de la pared rectal posterior", False, "No corresponde a la anatomía cervical."),
                        ("Puede realizarse biopsia dirigida con cautela y hemostasia preparada, evitando el legrado endocervical", True, "Exacto: permite descartar invasión de manera segura mientras se evita el canal endocervical."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer de 61 años presenta sangrado transvaginal escaso de un mes de evolución. El ultrasonido reporta endometrio de 7 mm y la biopsia Pipelle informa tejido benigno. A las ocho semanas regresa con nuevo sangrado. ¿Cuál es el siguiente paso?",
                    [
                        ("Realizar histeroscopía diagnóstica con biopsia dirigida para excluir lesión focal", True, "Correcto: un resultado benigno en biopsia ciega no descarta pólipo o cáncer endometrial focal cuando persiste el sangrado."),
                        ("Asegurarle que el cáncer está descartado de por vida y no volver a estudiarla", False, "Conducta riesgosa ante persistencia de sangrado posmenopáusico."),
                        ("Indicar estrógenos solos para engrosar el endometrio", False, "Contraindicados sin oposición progestágena y ante sangrado posmenopáusico sin esclarecer."),
                        ("Indicar antibióticos para endometritis sin cultivo", False, "No explica el sangrado persistente con endometrio engrosado en posmenopausia."),
                    ],
                ),
                preg(
                    7,
                    "Al realizar un bloqueo paracervical con lidocaína al 1 % antes de una AMEU, ¿qué medida de seguridad reduce el riesgo de toxicidad sistémica por anestésico local?",
                    [
                        ("Inyectar rápidamente a seis centímetros de profundidad lateral sin aspirar", False, "Aumenta el riesgo de inyección intravascular directa en vasos uterinos."),
                        ("Usar lidocaína al 5 % en un solo bolo de 30 mL", False, "Supera ampliamente la dosis máxima segura y produce convulsiones o arritmia."),
                        ("Aspirar antes de cada infiltración superficial y respetar la dosis máxima aproximada de 4.5 mg/kg sin epinefrina", True, "Exacto: la aspiración previa evita la inyección intravenosa accidental y limita la toxicidad neurológica o cardiaca."),
                        ("Omitir todo cálculo de peso porque la mucosa cervical no absorbe fármacos", False, "El cérvix es sumamente vascularizado y absorbe rápidamente los anestésicos locales."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente de 31 años desarrolla amenorrea secundaria y dismenorrea cíclica seis meses después de un legrado uterino instrumentado cortante por retención placentaria posparto. ¿Cuál es el diagnóstico más probable?",
                    [
                        ("Endometriosis inguinal pura", False, "No explica la amenorrea secundaria ni se asocia directamente al legrado posparto."),
                        ("Síndrome de Asherman por sinequias intrauterinas", True, "Correcto: el raspado vigoroso de un útero posparto daña la capa basal endometrial y produce adherencias que obliteran la cavidad."),
                        ("Quiste gigante de la glándula de Bartholin", False, "Afecta al vestíbulo vulvar y no altera la descamación menstrual."),
                        ("Pólipo cervical benigno único", False, "Los pólipos suelen causar sangrado intermenstrual, no amenorrea secundaria."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Evacuación uterina segura y manejo de alarma intraoperatoria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 28 años G2P1, grupo O Rh negativo no sensibilizada, con aborto incompleto de 10 semanas confirmado por ultrasonido y estabilidad hemodinámica. ¿Qué protocolo eliges?",
                        "opciones": [
                            {"t": "AMEU tras doxiciclina 200 mg VO preprocedimiento, bloqueo paracervical y profilaxis con inmunoglobulina anti-D", "ok": True, "ir": "n2", "fb": "Excelente: apego total a OMS 2022 y ACOG PB 200 protegiendo seguridad infecciosa y futura sensibilización Rh."},
                            {"t": "Legrado metálico cortante sin antibiótico y sin revisar el Rh", "ok": False, "ir": "n1", "fb": "Aumenta riesgo de Asherman, perforación, infección e isoinmunización Rh."},
                            {"t": "Egreso inmediato sin evacuación ni consejería de alarma", "ok": False, "ir": "n1", "fb": "Exposición innecesaria a hemorragia aguda e infección pélvica."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la aspiración notas espuma rosada, sensación áspera en todas las paredes y contracción uterina firme alrededor de la cánula. Al lavar el material en una gasa, ¿qué debes confirmar y qué riesgo descartas si NO ves tejido placentario?",
                        "opciones": [
                            {"t": "No revisar el tejido porque ya hubo espuma rosada", "ok": False, "ir": "n2", "fb": "Inspeccionar el aspirado es indispensable para confirmar evacuación y descartar embarazo ectópico o mola."},
                            {"t": "Confirmar presencia de vellosidades coriales; si faltan, descartar embarazo ectópico con hCG beta seriada y ultrasonido", "ok": True, "ir": "n3", "fb": "Criterio diagnóstico impecable que salva vidas ante ectópicos ocultos."},
                            {"t": "Aplicar inmediatamente otro ciclo con legra metálica agresiva hasta escuchar un chasquido", "ok": False, "ir": "n2", "fb": "Provoca síndrome de Asherman y perforación uterina."},
                        ],
                    },
                    "n3": {
                        "texto": "Se confirman vellosidades coriales macroscópicas sin aspecto molar, sangrado mínimo y la paciente se siente tranquila y sin dolor. ¿Qué indicación das al egreso?",
                        "opciones": [
                            {"t": "Doxiciclina oral por 14 días y prohibir anticoncepción durante un año", "ok": False, "ir": "n3", "fb": "Sobretratamiento innecesario y pérdida de oportunidad anticonceptiva."},
                            {"t": "Sin antibióticos extra tras la dosis única previa, analgesia segura, consejería anticonceptiva inmediata y datos claros de alarma", "ok": True, "ir": "fin", "fb": "Atención integral centrada en la paciente conforme a OMS 2022."},
                            {"t": "Repetir una AMEU de rutina en una semana para asegurarse", "ok": False, "ir": "n3", "fb": "Procedimiento invasivo totalmente injustificado si la evacuación fue completa."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste los procedimientos menores ginecoobstétricos: AMEU preferida sobre LUI, profilaxis con doxiciclina, alarma de perforación y ectópico, Bartholin y biopsias.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO Abortion Care Guideline (Vacuum Aspiration Preferred Over Sharp Curettage)", "anio": 2022, "url": "https://www.who.int/publications/i/item/9789240039483"},
                {"nombre": "ACOG Practice Bulletin No. 200 — Early Pregnancy Loss", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002899"},
                {"nombre": "ACOG Practice Bulletin No. 199 — Use of Prophylactic Antibiotics in Labor and Delivery", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002833"},
                {"nombre": "Omole et al. — Bartholin Duct Cyst and Gland Abscess: Office Management (Am Fam Physician)", "anio": 2019, "url": "https://www.aafp.org/pubs/afp/issues/2019/0615/p760.html"},
                {"nombre": "ACOG Committee Opinion No. 734 — Evaluating the Endometrium With Postmenopausal Bleeding", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002631"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b6-desgarros-perineales-hematoma",
            "numero": 4,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Reparación de desgarros perineales y hematoma vulvovaginal",
            "subtitulo": "Anatomía del cuerpo perineal, clasificación grados I–IV y reconocimiento temprano de OASIS (IIIa–IIIc/IV), técnica de sutura continua absorbible para grados I–II, hematoma vulvovaginal y analgesia segura en lactancia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Pirámide del cuerpo perineal, clasificación grados I–IV (incluyendo OASIS IIIa/IIIb/IIIc/IV), tres pasos de sutura continua en grados I–II y diagnóstico/manejo del hematoma vulvovaginal",
            "preguntaInicial": "Tras un parto vaginal prolongado sin episiotomía observas un desgarro profundo que expone fibras rojas estriadas del esfínter anal externo y dos horas más tarde otra puérpera en sala de recuperación refiere dolor perineal insoportable con retención urinaria aguda: ¿cómo clasificas y escalas el primer caso, y qué sospechas y haces inmediatamente en la segunda paciente?",
            "resumen": {
                "intro": "El trauma perineal posparto bien reconocido y reparado marca la diferencia entre una recuperación digna y décadas de dolor, dispareunia o incontinencia fecal. Como residente de primer año debes reparar con excelencia técnica los desgarros grados I y II, identificar sin excusas cualquier lesión obstétrica del esfínter anal (OASIS) para llamar oportunamente al adscrito, y reconocer el hematoma vulvovaginal antes de que provoque choque hipovolémico oculto. Cada exploración posparto meticulosa protege la calidad de vida de la paciente.",
                "secciones": [
                    {
                        "titulo": "Anatomía del cuerpo perineal y exploración rectovaginal sistemática",
                        "rotulos": [
                            "Pirámide del cuerpo perineal",
                            "Esfínter externo e interno",
                            "Irrigación e inervación pudenda",
                            "Tacto rectovaginal obligatorio",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b6-svg-desgarros-perineales",
                            "Mapa clínico de anatomía perineal, clasificación grados I–IV/OASIS, reparación continua I–II y alarma por hematoma vulvovaginal.",
                        ),
                        "puntos": [
                            "El cuerpo perineal es una estructura fibromuscular piramidal situada entre el tercio distal de la pared vaginal posterior y el canal anal. En él convergen y se insertan los músculos bulbocavernosos, los músculos transversos superficiales del periné, la membrana perineal, fibras del músculo elevador del ano (puborrectal), la fascia rectovaginal y la inserción anterior del esfínter anal externo; su reconstrucción correcta restaura la arquitectura y el soporte del piso pélvico.",
                            "Distinguir ambos esfínteres es esencial para evitar incontinencia fecal tardía. El esfínter anal externo está formado por músculo estriado de color rojo oscuro y controla la contracción voluntaria de urgencia. El esfínter anal interno es una lámina delgada, lisa y de color blanco pálido que continúa la capa circular del recto; aunque pasa inadvertido si no se busca, aporta del setenta al ochenta y cinco por ciento del tono anal en reposo.",
                            "El periné recibe sangre principalmente de ramas de la arteria pudenda interna (arterias rectales inferiores, perineales y labiales posteriores) y su inervación sensitiva y motora proviene del nervio pudendo (raíces sacras S2 a S4). La riqueza vascular de los plexos paravaginales explica tanto la extraordinaria capacidad de cicatrización como la facilidad con la que un vaso retraído genera un hematoma puerperal de rápido crecimiento.",
                            "Después de todo parto vaginal con laceración o episiotomía —y especialmente tras parto instrumentado o distocia de hombros— es obligatorio realizar una exploración sistemática con buena iluminación, posición cómoda y analgesia adecuada. Se combina la visualización vaginal profunda con un tacto rectal suavemente pinzado entre el índice dentro del recto y el pulgar en la vagina (palpación en rodamiento) para evaluar continuidad, espesor y tono de ambos esfínteres y descartar desgarros ocultos en ojal.",
                        ],
                    },
                    {
                        "titulo": "Clasificación grados I–IV y reconocimiento temprano de OASIS",
                        "rotulos": [
                            "Grados I y II (competencia R1)",
                            "Subclasificación OASIS IIIa–IIIc",
                            "Grado IV y desgarro en ojal",
                            "Protocolo inmediato al sospechar OASIS",
                        ],
                        "puntos": [
                            "De acuerdo con la clasificación estandarizada del Colegio Americano de Obstetras y Ginecólogos y del Real Colegio Británico (RCOG GTG 29), los desgarros grado I comprometen únicamente la mucosa vaginal y/o la piel perineal sin afectar fibras musculares. Los desgarros grado II se extienden a los músculos del cuerpo perineal (bulbocavernoso y transversos), pero respetan íntegramente el complejo del esfínter anal. Estos dos grados son los que el R1 aprende a reparar directamente.",
                            "Las lesiones obstétricas del esfínter anal (OASIS) agrupan los grados III y IV. El grado III se divide en tres subtipos según la profundidad del daño muscular: IIIa cuando se desgarra menos del cincuenta por ciento del espesor del esfínter anal externo; IIIb cuando se rompe más del cincuenta por ciento del esfínter anal externo manteniendo intacto el interno; y IIIc cuando existe lesión tanto del esfínter anal externo como del interno.",
                            "El grado IV implica la sección completa de los esfínteres anales externo e interno acompañada de rotura de la mucosa o epitelio anorrectal, comunicando la luz vaginal con el canal anal. Mención aparte merece el desgarro aislado en ojal («buttonhole»), donde se perfora la mucosa rectal mientras el esfínter externo luce íntegro; solo se detecta mediante el tacto rectovaginal obligatorio y no repararlo genera fístula rectovaginal devastadora.",
                            "Regla de oro para el residente de primer año: ante cualquier duda mínima o hallazgo confirmado de lesión grado IIIa, IIIb, IIIc, IV o desgarro en ojal, detén la reparación y llama inmediatamente al adscrito o ginecoobstetra con experiencia. La reparación OASIS debe ejecutarse idealmente en quirófano, con iluminación óptima, relajación por anestesia regional o general, dosis única de antibiótico intravenoso profiláctico (cefalosporina de segunda generación más metronidazol, o cefazolina más metronidazol) y seguimiento estrecho posparto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante el tacto rectovaginal posparto percibes rotura de aproximadamente tres cuartas partes del grosor del músculo rojo estriado del esfínter, sin palpar daño en la capa blanca interna ni apertura de la mucosa rectal. ¿Qué grado exacto es y cuál es tu conducta?",
                            "respuesta": "Desgarro grado IIIb (OASIS: >50 % del esfínter anal externo lesionado, esfínter interno y mucosa intactos). No intentar repararlo sin supervisión en la sala de expulsión: avisar de inmediato al adscrito para reparación en quirófano bajo anestesia adecuada y profilaxis antibiótica IV.",
                        },
                    },
                    {
                        "titulo": "Técnica de reparación continua en desgarros grados I y II",
                        "rotulos": [
                            "Preparación y anestesia local",
                            "Anclaje sobre el vértice vaginal",
                            "Músculos perineales sin espacio muerto",
                            "Piel intradérmica y revisión final",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Aproximación anatómica de planos musculares y mucosos evitando tensión excesiva, nudos dolorosos en piel o transfixión inadvertida hacia el recto.",
                        ),
                        "puntos": [
                            "Antes de suturar confirma buena exposición, iluminación directa, consentimiento verbal, anestesia efectiva (refuerzo epidural o infiltración de lidocaína al uno por ciento respetando dosis máxima y aspirando previamente) y conteo inicial explícito de las gasas colocadas. Si colocas un tapón o gasa proximal para contener sangre uterina, deja siempre un extremo largo pinzado fuera de la vagina para impedir su olvido catastrófico al final.",
                            "La revisión Cochrane de Kettle demostró que la sutura continua absorbible no bloqueada con material sintético de absorción rápida (poliglactina 910 calibre 2-0 o 3-0) produce menos dolor a los diez días, menor consumo de analgésicos, menor retiro de suturas y menor dispareunia que los puntos separados. El paso clave consiste en visualizar y colocar el primer punto de anclaje un centímetro por arriba del vértice vaginal para atrapar los vasos submucosos retraídos y evitar un hematoma posterior.",
                            "Desde ese vértice se cierra la mucosa y submucosa vaginal con sutura continua no bloqueada hasta el anillo himeneal, sin tensar en exceso para evitar acortamiento o estenosis. Luego se atraviesa con la misma sutura (o una segunda línea muscular) hacia los músculos transversos y bulbocavernosos del cuerpo perineal para reconstruir su volumen y obliterar completamente el espacio muerto profundo, recuperando la alineación anatómica normal del introito.",
                            "Por último, se sutura la piel perineal mediante puntadas intradérmicas (subcuticulares) continuas regresando hacia el introito para anudar suavemente en la fosa navicular, evitando nudos cutáneos externos dolorosos al sentarse. Antes de dar por terminada la reparación se retira toda gasa, se verifica el conteo exacto y se realiza nuevamente tacto rectal para asegurar que ninguna puntada haya atravesado la mucosa anorrectal.",
                        ],
                    },
                    {
                        "titulo": "Hematoma vulvovaginal y puerperal: detección precoz",
                        "rotulos": [
                            "Clasificación infra y supralevador",
                            "Triada clínica de sospecha",
                            "Diagnóstico diferencial y riesgo oculto",
                            "Estabilización ABC y laboratorios",
                        ],
                        "puntos": [
                            "Los hematomas puerperales ocurren cuando un vaso lesionado —a menudo rama de la arteria pudenda interna o plexos paravaginales— continúa sangrando bajo una mucosa intacta o ya suturada. Se dividen anatómica y clínicamente en infralevadores (vulvares, perineales o paravaginales distales, visibles y contenidos debajo del elevador del ano) y supralevadores (ligamento ancho o retroperitoneales, ramas de la arteria uterina o ilíaca interna, capaces de acumular litros de sangre sin masa externa evidente).",
                            "El síntoma cardinal es el dolor perineal, rectal o glúteo desproporcionado, intenso y punzante que no cede con analgésicos habituales ni con compresas frías en las primeras horas posparto. A menudo se acompaña de tenesmo rectal persistente, sensación de presión pélvica y retención urinaria aguda por compresión directa del cuello vesical o la uretra. Al explorar aparece una tumefacción tensa, violácea y sumamente dolorosa en vulva o pared vaginal.",
                            "El peligro mortal radica en subestimar la pérdida real porque la sangre queda oculta dentro de los tejidos. Una puérpera con taquicardia sostenida, palidez, mareo, hipotensión o descenso inexplicable de hemoglobina pese a útero bien contraído y loquios escasos obliga a inspeccionar de inmediato vagina, recto y periné y considerar ultrasonido o tomografía contrastada si se sospecha hematoma supralevador retroperitoneal.",
                            "La estabilización inicial sigue el protocolo ABC: dos accesos venosos periféricos de calibre grueso, reanimación con cristaloides balanceados según respuesta hemodinámica, analgesia intravenosa adecuada, biometría hemática urgente, tiempos de coagulación (descartar coagulopatía por consumo), grupo sanguíneo y cruce de paquete globular. Se coloca sonda de Foley para resolver la retención urinaria y cuantificar uresis horaria mientras se define manejo conservador frente a evacuación quirúrgica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tres horas después de un parto eutócico con reparación grado II, una paciente refiere dolor rectal insoportable que no calma con paracetamol ni ibuprofeno, imposibilidad para orinar y pulso de 116 lpm con loquios escasos. ¿Qué sospechas y cuál es tu acción inmediata?",
                            "respuesta": "Sospecha prioritaria de hematoma vulvovaginal o paravaginal en expansión. Acción inmediata: exploración pélvica bajo buena luz (avisando al adscrito), marcar límites del hematoma, vía venosa doble, biometría hemática con cruce y tiempos de coagulación, sonda de Foley por retención y preparar evacuación quirúrgica en quirófano si mide >5 cm, crece o hay inestabilidad.",
                        },
                    },
                    {
                        "titulo": "Manejo conservador frente a evacuación quirúrgica del hematoma",
                        "rotulos": [
                            "Criterios de vigilancia conservadora",
                            "Indicaciones de cirugía urgente",
                            "Técnica de evacuación y hemostasia",
                            "Embolización en hematoma supralevador",
                        ],
                        "puntos": [
                            "El manejo conservador se reserva exclusivamente para hematomas infralevadores pequeños (usualmente menores de cinco centímetros), estables hemodinámicamente, no expansivos, sin dolor incontrolable ni necrosis de la mucosa. Consiste en aplicación intermitente de frío local, analgesia multimodal, reposo relativo, sonda de Foley si hay dificultad miccional, marcaje del borde con tinta para vigilancia seriada y biometría hemática de control en cuatro a seis horas.",
                            "Las indicaciones de evacuación quirúrgica urgente en quirófano incluyen: diámetro igual o mayor a cinco centímetros, expansión documentada del volumen, inestabilidad hemodinámica o caída progresiva de hemoglobina, dolor refractario severo, compromiso de la viabilidad cutánea/mucosa o sospecha de ruptura hacia vagina o piel. En estos casos no se debe abrir el hematoma en la cama de recuperación, sino bajo anestesia en quirófano con hemoderivados disponibles.",
                            "En la intervención se practica una incisión amplia preferentemente sobre la mucosa vaginal interna (evita cicatrices vulvares externas dolorosas), se evacuan completamente los coágulos y se identifica cualquier vaso arterial sangrante para ligarlo con puntos seguros. Muy frecuentemente solo se observa rezume venoso difuso, que se controla mediante puntos profundos en ocho, obliteración cuidadosa por planos de la cavidad, taponamiento vaginal firme durante doce a veinticuatro horas con sonda de Foley obligatoria y profilaxis antibiótica.",
                            "En hematomas supralevadores o retroperitoneales que crecen en el ligamento ancho o la pelvis profunda, abrir la cúpula vaginal o evacuar desde abajo rara vez controla la hemorragia y puede desestabilizar un taponamiento natural. En pacientes estables la radiología intervencionista mediante embolización selectiva de arteria uterina o ilíaca interna ofrece el mayor éxito; en pacientes inestables con choque refractario se indica laparotomía urgente con control vascular proximal y eventual empaquetamiento.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la revisión de un hematoma paravaginal de 8 cm en quirófano evacuas los coágulos pero no ves una arteria única, sino sangrado en capa difuso dentro de una cavidad amplia. ¿Cómo aseguras la hemostasia y qué dos medidas acompañan al cierre?",
                            "respuesta": "Colocar suturas hemostáticas en ocho y obliterar la cavidad por planos con poliglactina absorbible, acompañar de taponamiento vaginal firme por 12 a 24 horas (registrado en hoja de guardia), sonda urinaria de Foley obligatoria para evitar retención aguda y vigilancia estrecha de signos vitales y hemoglobina.",
                        },
                    },
                    {
                        "titulo": "Prevención del trauma perineal, analgesia y cuidados posreparación",
                        "rotulos": [
                            "Episiotomía restrictiva y prevención",
                            "Analgesia segura en lactancia",
                            "Laxantes e higiene perineal",
                            "Seguimiento y rehabilitación",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Mantener técnica aséptica, buena luz, conteo de gasas y barreras estériles en la reparación perineal previene dehiscencias, infecciones y gasas olvidadas.",
                        ),
                        "puntos": [
                            "La mejor reparación es la que se evita mediante prevención basada en evidencia durante el segundo periodo: compresas tibias sobre el periné durante el expulsivo, apoyo perineal manual suave y episiotomía estrictamente restrictiva (nunca rutinaria). Cuando existe indicación fetal o materna real para episiotomía, se prefiere la variante mediolateral en ángulo de sesenta grados respecto a la línea media al coronar, pues reduce sustancialmente el riesgo de OASIS frente a la episiotomía media.",
                            "La analgesia posparto segura protege simultáneamente a la madre y al recién nacido alimentado al seno materno. La combinación pautada de paracetamol más antiinflamatorios no esteroideos (como ibuprofeno o diclofenaco, de paso mínimo a la leche materna) constituye el pilar de elección. En cambio, evita estrictamente el tramadol durante la lactancia materna por la advertencia de la FDA 2017 (los metabolizadores ultrarrápidos generan opioide activo que provoca sedación grave y depresión respiratoria fatal en el lactante). Si se requiere dolor previo en el embarazo, recuerda que los AINE deben evitarse desde la semana veinte y están contraindicados tras la treinta.",
                            "Las medidas locales complementan la recuperación: bolsas de hielo envueltas en tela durante periodos breves las primeras veinticuatro a cuarenta y ocho horas, higiene con agua tibia después de orinar o evacuar secando con toques suaves y laxantes osmóticos suaves (polietilenglicol o lactulosa) para evitar pujo intenso sobre la sutura —estos últimos obligatorios durante diez a catorce días tras OASIS— junto con hidratación y dieta rica en fibra.",
                            "Al egreso se instruye a la paciente sobre signos de alarma: fiebre, secreción purulenta o fétida, aumento progresivo del dolor, masa vulvar nueva, dehiscencia visible de bordes o escape involuntario de gases o heces. En desgarros grados I y II sin complicaciones la revisión habitual es a las seis semanas; toda paciente con OASIS requiere seguimiento estructurado por clínica de piso pélvico y rehabilitación muscular para optimizar la continencia futura.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación y conducta inicial en trauma perineal posparto",
                    "columnas": ["Grado / Entidad", "Estructuras lesionadas", "Responsable / entorno", "Clave técnica"],
                    "filas": [
                        ["Grado I", "Mucosa vaginal y/o piel perineal", "R1 supervisado / sala parto", "Continua no bloqueada 2-0/3-0 si sangra"],
                        ["Grado II", "Músculos del cuerpo perineal", "R1 supervisado / sala parto", "Anclar 1 cm sobre vértice; piel subdérmica"],
                        ["Grado IIIa / IIIb", "<50 % o >50 % esfínter externo", "Llamar adscrito / quirófano", "Anestesia regional + antibiótico IV único"],
                        ["Grado IIIc / IV", "EAE + EAI (± mucosa anorrectal)", "Adscrito experto / quirófano", "Reparar mucosa, EAI y EAE; laxantes"],
                        ["Hematoma >5 cm", "Coágulo expansivo infra/supralevador", "Quirófano / radiología interv.", "Evacuar, ligar, taponar 12–24 h y Foley"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir el tacto rectovaginal tras un parto con laceración o episiotomía, dejando pasar un desgarro OASIS o un desgarro rectal en ojal.",
                    "Intentar reparar en solitario en la sala de expulsión una lesión del esfínter anal externo, interno o de la mucosa anorrectal.",
                    "Olvidar una gasa o tapón vaginal proximal al término de la reparación por omitir el conteo estricto y dejarla sin pinzar fuera.",
                    "Tratar con más analgésico sin explorar a una puérpera con dolor perineal desproporcionado y retención urinaria aguda (hematoma oculto).",
                    "Prescribir tramadol para el dolor posparto o posreparación en una madre que se encuentra lactando (riesgo fatal neonatal FDA 2017).",
                ],
                "perlas": [
                    "El esfínter anal interno es pálido y liso pero aporta 70–85 % del tono en reposo; búscalo siempre en el tacto rectovaginal.",
                    "En desgarros grados I–II, la sutura continua absorbible no bloqueada iniciada 1 cm sobre el vértice reduce dolor y hematomas.",
                    "Cualquier sospecha de IIIa, IIIb, IIIc, IV o desgarro en ojal exige detenerte y llamar al adscrito para reparación en quirófano.",
                    "Dolor perineal refractario más tenesmo y retención urinaria posparto equivalen a hematoma vulvovaginal hasta demostrar lo contrario.",
                    "Hematomas infralevadores <5 cm estables pueden vigilarse; >=5 cm, expansivos o inestables requieren evacuación urgente en quirófano.",
                    "En lactancia usa paracetamol más AINE pautados y evita siempre el tramadol por la advertencia FDA 2017 sobre depresión respiratoria neonatal.",
                ],
            },
            "guion": {
                "entrada": "En el tema cuatro revisamos la reparación de desgarros perineales y el hematoma vulvovaginal: dos urgencias cotidianas del posparto donde la anatomía y el tacto rectovaginal marcan el futuro de la paciente.",
                "puentes": [
                    "Repasemos primero el cuerpo perineal, la diferencia entre esfínter externo rojo e interno pálido y el tacto rectovaginal obligatorio.",
                    "Aprendamos a clasificar exactamente los grados I a IV y cuándo frenar de inmediato al reconocer una lesión OASIS.",
                    "Pasemos paso a paso por la sutura continua no bloqueada en grados I y II desde un centímetro arriba del vértice.",
                    "Reconozcamos la señal clásica del hematoma vulvovaginal: dolor desproporcionado, tenesmo y retención urinaria aguda.",
                    "Distingamos el manejo conservador menor de cinco centímetros frente a la evacuación en quirófano o embolización supralevador.",
                    "Cerremos con prevención por episiotomía restrictiva y analgesia segura en lactancia sin tramadol.",
                ],
                "cierre": "Explora siempre por dentro y por fuera tras el parto, escala pronto toda sospecha de OASIS y nunca minimices un dolor perineal extremo.",
            },
            "tarjetas": [
                card("¿Qué diferencia anatómica y funcional distingue al esfínter anal externo del interno durante la exploración posparto?", "El externo es músculo estriado rojo de control voluntario; el interno es músculo liso blanco pálido que aporta el 70–85 % del tono anal en reposo."),
                card("¿Cómo se subclasifican las lesiones obstétricas del esfínter anal (OASIS) grados IIIa, IIIb, IIIc y IV?", "IIIa <50 % del EAE; IIIb >50 % del EAE; IIIc EAE + EAI lesionados; IV lesión de EAE, EAI y epitelio/mucosa anorrectal."),
                card("¿Qué es un desgarro rectal aislado en ojal («buttonhole») y cómo se evita pasarlo por alto?", "Es una rotura de la mucosa rectal con el esfínter anal externo intacto; solo se detecta mediante tacto rectovaginal obligatorio y exige reparación experta para evitar fístula."),
                card("¿Qué debe hacer un residente de primer año en cuanto sospecha un desgarro grado IIIa, IIIb, IIIc o IV en la sala de expulsión?", "Detener la reparación, llamar temprano al adscrito y trasladar a la paciente a quirófano bajo anestesia adecuada con profilaxis antibiótica IV única."),
                card("¿Dónde debe colocarse el primer punto de anclaje al reparar un desgarro vaginal grado II y por qué?", "Aproximadamente 1 cm por arriba del vértice visible para ligar vasos submucosos retraídos y prevenir la formación de hematoma paravaginal."),
                card("¿Qué ventaja mostró la revisión Cochrane de Kettle al usar sutura continua absorbible no bloqueada frente a puntos separados en desgarros I–II?", "Menor dolor perineal a los 10 días, menor uso de analgésicos, menor retiro de suturas y menor dispareunia con poliglactina sintética de absorción rápida."),
                card("¿Qué comprobación final indispensable debe ejecutarse inmediatamente al terminar la sutura de un desgarro perineal?", "Retirar toda gasa vaginal, verificar conteo exacto y repetir el tacto rectal para confirmar que ninguna sutura atravesó la mucosa anorrectal."),
                card("¿Cuál es la triada clínica típica de alerta de un hematoma vulvovaginal puerperal en evolución?", "Dolor perineal/rectal severo y desproporcionado refractario a analgesia habitual, tenesmo rectal y retención urinaria aguda (con masa tensa violácea si es infralevador)."),
                card("¿Qué distingue a un hematoma puerperal supralevador de un infralevador y qué riesgo añade?", "El infralevador se ubica bajo el elevador del ano (vulvar/paravaginal, visible); el supralevador ocupa ligamento ancho o retroperitoneo y puede causar choque oculto sin masa externa."),
                card("¿Cuándo puede manejarse conservadoramente un hematoma vulvovaginal y cuándo exige evacuación quirúrgica urgente?", "Conservador si mide <5 cm, está estable y no crece (hielo, analgesia, Foley, Hb seriada); quirúrgico en quirófano si >=5 cm, expansivo, inestable o dolor refractario."),
                card("En un hematoma puerperal supralevador expansivo en una paciente hemodinámicamente estable, ¿qué intervención vascular suele ser de elección?", "Embolización arterial selectiva (arteria uterina o ilíaca interna) por radiología intervencionista, en lugar de intentar abrirlo a ciegas por vía vaginal."),
                card("¿Por qué está contraindicado prescribir tramadol para el dolor perineal en una madre que amamanta según la alerta FDA 2017?", "Los metabolizadores ultrarrápidos CYP2D6 lo convierten en opioide activo excesivo en la leche materna, causando sedación grave y depresión respiratoria fatal en el lactante."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Al realizar el tacto rectovaginal tras un parto vaginal observas sección completa de los esfínteres externo e interno más laceración visible de la mucosa anal. ¿Cuál es la clasificación correcta y el paso inmediato?",
                    [
                        ("Grado II; suturar con catgut en la sala de expulsión sin antibiótico", False, "Subestima gravemente la lesión y conduce a incontinencia fecal y fístula."),
                        ("Grado IIIa; observar 48 horas para ver si cicatriza solo", False, "El grado IIIa afecta <50 % del EAE sin dañar EAI ni mucosa, y jamás se deja sin reparar."),
                        ("Grado IIIb; colocar únicamente puntos en piel con lidocaína local", False, "No incluye lesión de EAI ni mucosa rectal y requiere experto en quirófano."),
                        ("Grado IV (OASIS); detener la reparación, avisar al adscrito y trasladar a quirófano con anestesia y profilaxis antibiótica IV", True, "Exacto: compromete ambos esfínteres y mucosa anorrectal; exige equipo experimentado, entorno quirúrgico, antibiótico IV y laxantes."),
                    ],
                ),
                preg(
                    2,
                    "¿Cuál es el papel principal del esfínter anal interno en la continencia fecal y cuál es su aspecto anatómico durante la exploración?",
                    [
                        ("Es un músculo estriado rojo que actúa solo durante el pujo", False, "Describe al esfínter anal externo, no al interno."),
                        ("Es una lámina lisa pálida que aporta el 70–85 % del tono anal en reposo", True, "Correcto: su color pálido hace fácil pasarlo por alto, pero no repararlo produce incontinencia pasiva de gases y heces."),
                        ("Es un ligamento subcutáneo sin función muscular", False, "Se trata de músculo liso circular continuo del recto."),
                        ("Carece de relevancia clínica si la piel perineal queda cerrada", False, "Cerrar solo la piel oculta el defecto esfinteriano con consecuencias graves."),
                    ],
                ),
                preg(
                    3,
                    "Al reparar un desgarro grado II no complicado, ¿qué técnica y ubicación del primer punto reducen mejor el dolor posoperatorio y el riesgo de hematoma?",
                    [
                        ("Punto inicial 1 cm por arriba del vértice vaginal con sutura absorbible continua no bloqueada", True, "Exacto: controla los vasos submucosos retraídos y la evidencia de Kettle respalda la sutura continua sintética sobre puntos separados."),
                        ("Iniciar un centímetro por debajo del vértice usando puntos separados de seda", False, "Deja los vasos superiores sangrando y favorece un hematoma oculto."),
                        ("Cerrar únicamente la mucosa dejando los músculos separados", False, "Genera espacio muerto, dehiscencia y pérdida del soporte del cuerpo perineal."),
                        ("Aproximar la piel con grapas metálicas externas en contacto con la vagina", False, "Extremadamente doloroso y contraindicado en mucosa y periné."),
                    ],
                ),
                preg(
                    4,
                    "Una puérpera a las cuatro horas del parto refiere dolor rectal insoportable que no responde a ibuprofeno, no puede orinar y presenta frecuencia cardiaca de 124 lpm con útero bien contraído y loquios mínimos. ¿Cuál es la sospecha prioritaria?",
                    [
                        ("Entuertos fisiológicos normales de lactancia", False, "Los entuertos son cólicos uterinos intermitentes, no dolor rectal extremo con retención y taquicardia."),
                        ("Mastitis puerperal temprana", False, "Suele aparecer después de la primera semana y cursa con dolor mamario."),
                        ("Hematoma vulvovaginal o paravaginal en expansión con choque oculto", True, "Correcto: el dolor desproporcionado, la retención urinaria y la taquicardia sin sangrado externo gritan hematoma puerperal."),
                        ("Cistitis leve que solo requiere jugo de arándano", False, "Ignoraría una hemorragia oculta potencialmente mortal."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de los siguientes casos de hematoma vulvovaginal cumple criterios para intentar manejo conservador bajo vigilancia hospitalaria estrecha?",
                    [
                        ("Hematoma de 9 cm en expansión con presión arterial de 82/50 mmHg", False, "Inestabilidad y tamaño >5 cm obligan a evacuación quirúrgica urgente en quirófano."),
                        ("Hematoma infralevador de 3.5 cm estable, no expansivo, con dolor controlable y signos vitales normales", True, "Correcto: tamaño <5 cm estable admite frío local, analgesia, sonda si requiere, marcaje de bordes y biometría seriada."),
                        ("Hematoma paravaginal de 6 cm con necrosis visible de la mucosa vaginal", False, "Requiere evacuación y hemostasia quirúrgica para evitar ruptura y sepsis."),
                        ("Hematoma retroperitoneal supralevador con caída aguda de hemoglobina de 4 g/dL", False, "Urgencia vascular que amerita embolización o laparotomía."),
                    ],
                ),
                preg(
                    6,
                    "Al finalizar una episiotomía mediolateral y desgarro grado II, ¿qué dos medidas evitan dos errores posparto clásicos (olvido de cuerpo extraño y sutura transrectal)?",
                    [
                        ("Aplicar hielo por cinco minutos y omitir la exploración final", False, "No verifica el canal anal ni descarta gasas retenidas."),
                        ("Administrar un antibiótico de tercera generación en lugar de revisar", False, "Los antibióticos no evitan fístula por hilo en recto ni oblito por gasa."),
                        ("Confiar en que la enfermera recuerda el número de gasas sin anotarlo", False, "El conteo estricto verbal y documentado es innegociable."),
                        ("Conteo completo tras retirar cualquier gasa vaginal y tacto rectal de verificación final", True, "Exacto: evita tanto el olvido de gasas en vagina como dejar suturas penetrando la mucosa anorrectal."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente con desgarro grado II reparado alimenta a su hijo con lactancia materna exclusiva. ¿Qué esquema analgésico es el más seguro y cuál debe evitarse?",
                    [
                        ("Paracetamol e ibuprofeno pautados; evitar tramadol por alerta FDA 2017", True, "Correcto: paracetamol y AINE tienen transferencia mínima a leche materna; tramadol conlleva riesgo de depresión respiratoria neonatal fatal."),
                        ("Tramadol oral cada seis horas y prohibir paracetamol", False, "Exactamente al revés: tramadol está desaconsejado en lactancia y paracetamol es de primera línea."),
                        ("Codeína de liberación prolongada como primera línea", False, "Comparte la misma advertencia FDA 2017 sobre metabolizadores ultrarrápidos que tramadol."),
                        ("Aspirina a dosis analgésicas altas cada cuatro horas", False, "Los salicilatos en dosis altas se evitan en lactancia por riesgo potencial en el lactante."),
                    ],
                ),
                preg(
                    8,
                    "Cuando existe indicación obstétrica real de realizar una episiotomía durante el expulsivo, ¿qué variante se asocia a menor incidencia de lesión del esfínter anal (OASIS)?",
                    [
                        ("Episiotomía media vertical directa hacia el ano", False, "Multiplica drásticamente el riesgo de extensión hacia grados III y IV."),
                        ("Episiotomía bilateral rutinaria en toda primigesta", False, "La episiotomía nunca debe ser rutinaria ni bilateral."),
                        ("Episiotomía mediolateral angulada adecuadamente (~60° respecto a línea media al coronar)", True, "Correcto: aleja el vector de extensión del complejo esfinteriano anal frente a la incisión media."),
                        ("Incisión horizontal transversal paralela al surco glúteo", False, "No es una incisión obstétrica anatómica y daña estructuras laterales."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Reconocimiento de OASIS y hematoma puerperal en sala de recuperación",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes el parto eutócico de una primigesta con producto de 4,100 g. Tras el alumbramiento notas sangrado vaginal activo por un desgarro posterior profundo. ¿Qué paso diagnóstico es obligatorio antes de iniciar cualquier punto?",
                        "opciones": [
                            {"t": "Empezar a suturar la piel inmediatamente para ahorrar tiempo", "ok": False, "ir": "n1", "fb": "Sin exploración adecuada puedes ocultar una lesión esfinteriana o un desgarro rectal en ojal."},
                            {"t": "Explorar bajo buena luz y analgesia combinando inspección vaginal del vértice con tacto rectovaginal en rodamiento", "ok": True, "ir": "n2", "fb": "Conducta ejemplar: evalúa continuidad de esfínter externo, interno y mucosa rectal antes de reparar."},
                            {"t": "Colocar un tapón vaginal sin mirar y mandar a recuperación", "ok": False, "ir": "n1", "fb": "Encubre hemorragia arterial y no diagnostica OASIS."},
                        ],
                    },
                    "n2": {
                        "texto": "Al realizar el tacto rectovaginal detectas interrupción del 70 % del músculo rojo estriado del esfínter anal externo, con el interno y la mucosa intactos. ¿Cuál es tu acción?",
                        "opciones": [
                            {"t": "Repararlo tú solo rápido con dos puntos de catgut en la sala de expulsión", "ok": False, "ir": "n2", "fb": "Un grado IIIb (OASIS) requiere experiencia, quirófano, anestesia óptima y antibiótico IV."},
                            {"t": "Clasificarlo como grado IIIb, detener la reparación y avisar de inmediato al adscrito para reparación en quirófano con profilaxis antibiótica IV", "ok": True, "ir": "n3", "fb": "Exacto: reconocer tus límites y escalar temprano evita incontinencia fecal permanente."},
                            {"t": "Dejarlo cicatrizar por segunda intención con baños de asiento", "ok": False, "ir": "n2", "fb": "Causa incontinencia fecal grave y deformidad perineal."},
                        ],
                    },
                    "n3": {
                        "texto": "Dos horas después, la paciente de la cama contigua (con reparación grado II previa) refiere dolor perineal intolerable, retención urinaria y frecuencia cardiaca de 120 lpm. Notas aumento violáceo tenso vaginal de 7 cm. ¿Qué ordenas?",
                        "opciones": [
                            {"t": "Prescribir tramadol oral cada 6 h y esperar hasta la mañana", "ok": False, "ir": "n3", "fb": "Doble error grave: enmascara un hematoma expansivo de 7 cm y además tramadol debe evitarse en lactancia (FDA 2017)."},
                            {"t": "Reanimación con cristaloides, doble vía, BH/cruce/coagulación, Foley y traslado urgente a quirófano para evacuación y hemostasia; analgesia posop sin tramadol", "ok": True, "ir": "fin", "fb": "Resolución perfecta de ambas urgencias perineales posparto."},
                            {"t": "Abrir el hematoma con bisturí en la cama sin anestesia ni cruce sanguíneo", "ok": False, "ir": "n3", "fb": "Puede desencadenar hemorragia arterial incoercible fuera del entorno quirúrgico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el trauma perineal posparto: cuerpo perineal, OASIS grados III–IV, sutura continua I–II, hematoma vulvovaginal y analgesia segura en lactancia.",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Practice Bulletin No. 198 — Prevention and Management of Obstetric Lacerations at Vaginal Delivery", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002841"},
                {"nombre": "RCOG Green-top Guideline No. 29 — Third- and Fourth-degree Perineal Tears, Management", "anio": 2015, "url": "https://www.rcog.org.uk/guidelines/browse-all-green-top-guidelines/third-and-fourth-degree-perineal-tears-management-green-top-guideline-no-29/"},
                {"nombre": "Kettle et al. — Continuous vs Interrupted Suturing Techniques for Repair of Episiotomy or Second-degree Tears (Cochrane)", "anio": 2012, "url": "https://doi.org/10.1002/14651858.CD000947.pub3"},
                {"nombre": "FDA Drug Safety Communication — Use of Codeine and Tramadol Medicines in Breastfeeding Mothers", "anio": 2017, "url": "https://www.fda.gov/Drugs/DrugSafety/ucm549679.htm"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r1-b6-cuidados-posop-complicaciones",
            "numero": 5,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Cuidados posoperatorios y complicaciones tempranas",
            "subtitulo": "Protocolo ERAS en cesárea, profilaxis de tromboembolia venosa (ACOG/RCOG/Caprini), fiebre poscesárea (endometritis con clindamicina + gentamicina, atelectasia, IVU, ISQ y tromboflebitis pélvica), herida, íleo y seguridad farmacológica en lactancia y embarazo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Recuperación acelerada ERAS en cesárea, estratificación TEV, algoritmo de fiebre poscesárea, manejo de seroma/ISQ/dehiscencia e íleo, y seguridad de tramadol/AINE en lactancia y embarazo",
            "preguntaInicial": "A los tres días de una cesárea no electiva por trabajo de parto detenido, una paciente presenta fiebre de 38.6 °C en dos tomas, sensibilidad uterina marcada y loquios fétidos; pesa 95 kg y amamanta a su hijo: ¿cuál es el diagnóstico más probable, qué esquema antibiótico IV indicas (cuidando función renal), qué medidas ERAS y de tromboprofilaxis mantienes y qué analgésico debes prohibir en lactancia?",
            "resumen": {
                "intro": "El éxito quirúrgico no termina cuando se coloca el último nudo cutáneo, sino cuando la madre regresa sana a casa con su hijo. Los primeros cinco días posoperatorios concentran las causas más frecuentes de morbilidad prevenible: tromboembolia venosa, endometritis poscesárea, infecciones o dehiscencias de herida, íleo paralítico y toxicidad farmacológica neonatal por lactancia. Aplicar el protocolo ERAS junto con una vigilancia estructurada permite detectar y rescatar cada complicación temprana antes de que progrese a sepsis o muerte materna.",
                "secciones": [
                    {
                        "titulo": "Recuperación acelerada ERAS en cesárea y analgesia segura (lactancia vs embarazo)",
                        "rotulos": [
                            "Vía oral, sonda y movilidad ERAS",
                            "Analgesia multimodal ahorradora",
                            "Prohibición de tramadol en lactancia",
                            "Advertencia de AINE en embarazo",
                        ],
                        "figura": fig_svg(
                            "gyo-r1-b6-svg-posop-complicaciones",
                            "Protocolo posoperatorio de cesárea: pilares ERAS, tromboprofilaxis, diagnóstico de fiebre poscesárea, complicaciones de herida e íleo.",
                        ),
                        "puntos": [
                            "Las guías ERAS Society para el cuidado posoperatorio de la cesárea sustituyen los ayunos e inmovilizaciones prolongadas por intervenciones seguras que aceleran la recuperación: reiniciar líquidos claros y dieta regular temprana en las primeras dos a cuatro horas si no hay náusea ni íleo, retirar la sonda urinaria de Foley de forma precoz (seis a doce horas poscesárea en casos no complicados) e iniciar deambulación asistida entre las seis y doce horas para estimular motilidad intestinal y prevenir trombosis.",
                            "La analgesia poscesárea óptima sigue un esquema multimodal ahorrador de opioides que facilita el vínculo madre-hijo y la deambulación. Combina paracetamol programado con antiinflamatorios no esteroideos programados (como ibuprofeno o diclofenaco, o un curso breve de ketorolaco no mayor de cinco días respetando tope de sesenta miligramos diarios en menores de cincuenta kilogramos, mayores de sesenta y cinco años o daño renal), reservando rescates bajos de opioides compatibles si el dolor persiste.",
                            "Durante la lactancia materna los antiinflamatorios no esteroideos de vida media corta y el paracetamol son seguros por su mínima transferencia hacia la leche. En contraste absoluto, evita estrictamente el tramadol en madres lactantes siguiendo la advertencia de la FDA 2017 (al igual que la codeína): las pacientes metabolizadoras ultrarrápidas CYP2D6 generan concentraciones elevadas de metabolito activo en la leche que provocan somnolencia profunda y depresión respiratoria potencialmente fatal en el recién nacido.",
                            "Diferencia claramente lactancia de embarazo: si atiendes a una paciente aún gestante por dolor posquirúrgico ginecológico u obstétrico antes del nacimiento, recuerda la advertencia regulatoria de la FDA 2020 que indica evitar los antiinflamatorios no esteroideos desde la semana veinte por riesgo de disfunción renal fetal y oligohidramnios, y que están estrictamente contraindicados después de la semana treinta por riesgo de cierre prematuro del conducto arterioso.",
                        ],
                    },
                    {
                        "titulo": "Profilaxis de tromboembolia venosa (ACOG, RCOG y Caprini)",
                        "rotulos": [
                            "Riesgo trombótico del puerperio",
                            "Profilaxis mecánica universal",
                            "Estratificación con HBPM",
                            "Ventana segura tras anestesia neuroaxial",
                        ],
                        "puntos": [
                            "El embarazo y especialmente el puerperio multiplican varias veces el riesgo basal de tromboembolia venosa por convergencia de la tríada de Virchow: estado hipercoagulable fisiológico, estasis venosa pélvica y lesión endotelial vascular durante el parto. La operación cesárea duplica o cuadruplica adicionalmente ese riesgo frente al parto vaginal, convirtiendo a la embolia pulmonar en una causa principal de mortalidad materna evitable en México y el mundo.",
                            "Siguiendo las recomendaciones de ACOG PB 196, toda mujer sometida a operación cesárea debe recibir profilaxis mecánica con dispositivos de compresión neumática intermitente desde antes de la cirugía o en el posoperatorio inmediato hasta que logre deambulación plena y sostenida. La deambulación temprana e hidratación adecuada complementan la prevención mecánica sin incrementar el riesgo hemorrágico.",
                            "La profilaxis farmacológica con heparina de bajo peso molecular (como enoxaparina subcutánea) se añade cuando la paciente acumula factores de riesgo según las guías RCOG GTG 37a, ACOG o la escala de Caprini: trombofilia o antecedente trombótico personal, obesidad severa, preeclampsia, hemorragia posparto mayor o transfusión, cesárea de urgencia, infección/sepsis puerperal, inmovilidad prolongada, tabaquismo o edad materna avanzada; recuerda ajustar la dosis en enfermedad renal grave (TFG menor de treinta mililitros por minuto).",
                            "Antes de iniciar cualquier anticoagulante profiláctico tras una cesárea bajo bloqueo neuroaxial (epidural o raquídeo), confirma adecuada hemostasia quirúrgica y respeta el intervalo mínimo de seguridad tras la colocación o el retiro del catéter (habitualmente al menos doce horas para enoxaparina en dosis profiláctica una vez al día, verificando las ventanas vigentes de ASRA 2025 cuando existan esquemas previos). Un error temporal precipita hematoma epidural compresivo con parálisis permanente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 36 años con IMC de 39 y preeclampsia severa se somete a cesárea de urgencia bajo bloqueo epidural y tiene catéter retirado hace 4 horas; sangrado normal. ¿Qué profilaxis TEV activas ahora y cuándo inicias enoxaparina?",
                            "respuesta": "Activar de inmediato compresión neumática intermitente (profilaxis mecánica) y fomentar movilización precoz cuando ceda el bloqueo; dado su alto riesgo acumulado (obesidad, preeclampsia y cesárea urgente), añadir enoxaparina profiláctica respetando la ventana de seguridad posretiro del catéter neuroaxial (al menos 12 horas) y previa verificación de hemostasia y función renal.",
                        },
                    },
                    {
                        "titulo": "Evaluación sistemática de la fiebre poscesárea",
                        "rotulos": [
                            "Definición y causas principales",
                            "Atelectasia y vía urinaria",
                            "Endometritis: esquema primera línea",
                            "Tromboflebitis pélvica séptica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b4-perioperatorio-mins",
                            "El seguimiento clínico seriado posoperatorio integra signos vitales, uresis, dolor, estado respiratorio y perfil de riesgo tromboembólico y séptico.",
                        ),
                        "puntos": [
                            "La morbilidad febril puerperal se define clásicamente como temperatura oral de treinta y ocho grados centígrados o mayor en dos ocasiones separadas por al menos cuatro a seis horas después de las primeras veinticuatro horas posparto (o un pico único mayor o igual a treinta y nueve grados). Ante todo pico febril se realiza historia dirigida y exploración física de pulmones, mamas, útero, herida abdominal, vías urinarias y pantorrillas antes de prescribir antibióticos empíricos.",
                            "La atelectasia basal suele aparecer en las primeras veinticuatro a cuarenta y ocho horas por hipoventilación asociada al dolor incisional; mejora con fisioterapia respiratoria, espirómetro incentivo y deambulación sin requerir antibióticos. La infección de vías urinarias relacionada con la sonda de Foley se investiga con examen general de orina y urocultivo, recordando que la nitrofurantoína no se emplea en pielonefritis ni en sospecha de sepsis porque no alcanza concentraciones parenquimatosas renales.",
                            "La endometritis poscesárea es la causa bacteriana más frecuente, de etiología polimicrobiana ascendente; cursa con fiebre, sensibilidad uterina dolorosa, subinvolución, loquios fétidos y leucocitosis, favorecida por trabajo de parto, membranas rotas y cesárea urgente. Su tratamiento intravenoso estándar es clindamicina novecientos miligramos cada ocho horas más gentamicina (uno punto cinco miligramos por kilogramo cada ocho horas o dosis única diaria de cinco miligramos por kilogramo), vigilando estrictamente la función renal: ajusta intervalo por filtración glomerular y evita gentamicina si la TFG es menor de treinta salvo indicación vital. Si persiste fiebre puede añadirse ampicilina para cubrir Enterococcus; al cumplir veinticuatro a cuarenta y ocho horas afebril no se requiere curso oral adicional.",
                            "La tromboflebitis pélvica séptica es un diagnóstico de exclusión sospechado cuando la fiebre persiste con picos altos más allá de cuarenta y ocho a setenta y dos horas pese a terapia antibiótica correcta con clindamicina y gentamicina, en una paciente que suele verse relativamente bien entre los picos. La tomografía o resonancia puede evidenciar trombosis de la vena ovárica (más frecuente la derecha) y el manejo añade anticoagulación terapéutica manteniendo antibióticos de amplio espectro.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones de la herida: seroma, hematoma, ISQ y dehiscencia",
                        "rotulos": [
                            "Diferenciación de colecciones",
                            "Infección de sitio quirúrgico (ISQ)",
                            "Fascitis necrosante temprana",
                            "Alarma de dehiscencia fascial",
                        ],
                        "puntos": [
                            "Examinar la herida retirando el apósito permite diferenciar rápidamente las colecciones locales. El seroma expulsa líquido claro amarillento no fétido sin eritema ni calor intenso. El hematoma muestra masa violácea fluctuante o salida de sangre oscura que puede asociarse a caída de hemoglobina. En ambos casos, cuando son pequeños y sin infección pueden vigilarse; si son grandes, sintomáticos o se infectan se evacuan estérilmente y se evalúa la integridad de la aponeurosis.",
                            "La infección de sitio quirúrgico suele manifestarse entre los días cuatro y siete con eritema progresivo, calor local, induración, dolor creciente y drenaje purulento. Ante celulitis leve superficial menor de cinco centímetros sin datos sistémicos se considera antibiótico dirigido; si existe absceso o fluctuación, la piedra angular es abrir la piel en el área comprometida, evacuar el pus, desbridar tejido desvitalizado, irrigar y efectuar curaciones húmedas (o terapia de presión negativa en casos extensos), reservando antibióticos sistémicos para celulitis extensa o fiebre.",
                            "Una urgencia potencialmente letal es la fascitis necrosante o infección temprana por estreptococo betahemolítico del grupo A o Clostridium, capaz de aparecer incluso en las primeras veinticuatro a cuarenta y ocho horas. Cursa con dolor insoportable desproporcionado al aspecto cutáneo, coloración violácea o bullas, crepitación, edema leñoso y rápida progresión a choque séptico; exige antibióticos de amplio espectro (incluyendo clindamicina antitoxina) y desbridamiento quirúrgico emergente.",
                            "La salida súbita de líquido serohemático rosado («agua de lavado de carne» o líquido asalmonado) a través de la herida constituye el signo clásico de alerta de dehiscencia fascial aguda. En cuanto se observa, se palpa suavemente el fondo con guante estéril o hisopo para verificar si la aponeurosis cedió. Ante dehiscencia fascial o evisceración se cubren asas con compresas estériles húmedas tibias, se deja en ayuno, se reanima con líquidos y antibióticos y se lleva de urgencia a quirófano para reestructurar la pared.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el día cinco poscesárea, una paciente tose con fuerza y nota salida abundante de líquido color asalmonado empapando el apósito. Está hemodinámicamente estable. ¿Qué sospecha prioritaria descartas y cuál es la conducta?",
                            "respuesta": "Dehiscencia fascial aguda inminente o establecida. Explorar delicadamente con técnica estéril para comprobar la integridad de la aponeurosis (no asumir simple seroma); si hay defecto fascial o asas visibles, cubrir con gasas estériles húmedas, iniciar ayuno, líquidos y antibióticos IV y avisar de urgencia para cierre formal en quirófano.",
                        },
                    },
                    {
                        "titulo": "Íleo paralítico, retención urinaria y lesión visceral oculta",
                        "rotulos": [
                            "Diagnóstico del íleo posoperatorio",
                            "Manejo de soporte y electrolitos",
                            "Obstrucción mecánica vs íleo",
                            "Vía urinaria y fugas ocultas",
                        ],
                        "puntos": [
                            "El íleo paralítico posoperatorio se caracteriza por ausencia de canalización de gases o evacuaciones, distensión abdominal difusa timpánica, náusea o vómito y ruidos intestinales disminuidos o ausentes, habitualmente sin defensa peritoneal rígida ni dolor focal extremo. Los factores que lo agravan son la manipulación intestinal prolongada, el dolor mal controlado con dosis elevadas de opioides, la hipopotasemia, la inflamación peritoneal y la inmovilidad en cama.",
                            "El tratamiento del íleo paralítico es fundamentalmente conservador y ordenado: mantener ayuno temporal (o sorbos escasos según tolerancia), administrar cristaloides balanceados intravenosos, corregir estrictamente electrolitos séricos (potasio, magnesio y calcio), reducir o suspender opioides innecesarios sustituyendo por paracetamol y antiinflamatorios seguros en lactancia, retirar anticolinérgicos, promover deambulación asistida y goma de mascar. La sonda nasogástrica se reserva únicamente para vómitos persistentes o distensión marcada.",
                            "Nunca asumas ciegamente un íleo benigno si el cuadro se acompaña de fiebre, taquicardia sostenida, dolor progresivo localizado, vómito fecaloide o falta de resolución tras setenta y dos horas. Una radiografía o mejor aún una tomografía computarizada contrastada distingue íleo difuso (aire repartido en delgado y colon sin punto de transición) de obstrucción mecánica por bridas/hernia interna, absceso pélvico o perforación intestinal oculta, escenarios que exigen intervención quirúrgica.",
                            "Respecto a la vía urinaria, la retención aguda tras retirar la sonda de Foley se resuelve con sondeo intermitente o reinstalación temporal por veinticuatro horas descartando infección o hematoma vaginal compresivo. Por su parte, oliguria inexplicable, fiebre, distensión ascítica persistente o dolor en flanco deben alertar sobre lesión vesical o ureteral intraoperatoria inadvertida, confirmable mediante elevación de creatinina en el líquido libre o urotomografía/cistografía retrógrada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente en el tercer día poscesárea presenta distensión abdominal timpánica, ausencia de gases, ruidos disminuidos y potasio sérico de 2.9 mEq/L, afebril y sin dolor focal. ¿Cuál es la primera corrección metabólica y qué fármaco minimizas?",
                            "respuesta": "Reponer potasio intravenoso y oral controlado (meta >=3.5–4.0 mEq/L) junto con hidratación balanceada y revisión de magnesio, además de minimizar o suspender los opioides manteniendo analgesia con paracetamol y AINE seguros en lactancia y fomentando deambulación; considerar sonda nasogástrica solo si hay vómito persistente.",
                        },
                    },
                    {
                        "titulo": "Vigilancia estructurada, criterios de egreso y educación materna",
                        "rotulos": [
                            "Pase de guardia orientado a rescate",
                            "Criterios objetivos de alta",
                            "Plan de anticoncepción y lactancia",
                            "Signos de alarma en domicilio",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Buscar sistemáticamente el foco infeccioso —útero, herida, vías urinarias, pulmones, mamas y venas pélvicas— evita antibióticos empíricos ciegos y rescata sepsis a tiempo.",
                        ),
                        "puntos": [
                            "Un buen residente de primer año detecta el deterioro temprano antes del choque. Durante cada pase de guardia revisa la tendencia —no solo la cifra aislada— de frecuencia cardiaca, temperatura, presión arterial, uresis horaria, tolerancia a vía oral, canalización de gases, tono uterino, aspecto de loquios y estado de la herida. Una taquicardia persistente inexplicable mayor de cien latidos por minuto tras analgesia y reposición hídrica jamás es «normal» y exige investigar hemorragia oculta, sepsis o embolia pulmonar.",
                            "Los criterios seguros para el egreso hospitalario (habitualmente entre cuarenta y ocho y setenta y dos horas en cesárea no complicada bajo protocolo ERAS) comprenden: signos vitales estables sin fiebre ni taquicardia por al menos veinticuatro horas, dolor controlado con vía oral sin tramadol en lactancia, micción espontánea adecuada, tolerancia a dieta regular, deambulación independiente, hemoglobina estable sin sangrado anormal y herida limpia y seca.",
                            "Antes del alta se verifica el estado Rh y la aplicación de inmunoglobulina anti-D cuando proceda, se completa la vacunación materna (por ejemplo tétanos/difteria/tosferina acelular o influenza según calendario si quedó pendiente), se apoya la técnica de lactancia materna exclusiva para prevenir mastitis y se ofrece un método anticonceptivo posparto seguro compatible con lactancia (implante, dispositivo intrauterino o progestágeno solo según NOM-005).",
                            "La hoja de egreso debe listar en lenguaje claro y legible los signos de alarma para acudir de urgencia: fiebre mayor o igual a treinta y ocho grados, escalofríos, sangrado que empape dos o más toallas por hora, loquios fétidos, herida enrojecida, abierta o con pus, dolor o hinchazón unilateral en pantorrilla, falta de aire súbita o dolor torácico, cefalea intensa o síntomas visuales, y tristeza profunda o ideas de autolesión.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial y conducta ante fiebre poscesárea",
                    "columnas": ["Causa probable", "Temporalidad típica", "Hallazgo clave", "Conducta principal"],
                    "filas": [
                        ["Atelectasia", "Primeras 24–48 h", "Hipoventilación basal, sin foco séptico", "Fisioterapia respiratoria y movilidad"],
                        ["Endometritis", "Días 2–5 (más común)", "Útero doloroso, subinvolución, loquios fétidos", "Clindamicina + gentamicina IV (cautela renal)"],
                        ["IVU / pielonefritis", "Días 2–7", "Disuria/puñopercusión, urocultivo+", "Antibiótico renal seguro (sin nitrofurantoína en pielo)"],
                        ["ISQ / absceso", "Días 4–7 (<48 h si GAS)", "Eritema, pus o dolor extremo temprano", "Abrir/drenar; urgencia si sospecha necrosante"],
                        ["Tromboflebitis pélvica", ">48–72 h fiebre persistente", "Picos altos pese a clinda + genta", "Exclusión; añadir anticoagulación terapéutica"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir tramadol (o codeína) en una madre lactante para el dolor poscesárea (advertencia FDA 2017 de depresión respiratoria neonatal fatal).",
                    "Usar antiinflamatorios no esteroideos en una mujer embarazada desde la semana veinte (oligohidramnios FDA 2020) o después de la semana treinta (cierre de conducto arterioso).",
                    "Administrar gentamicina en endometritis sin revisar la función renal ni ajustar o evitar si la TFG es menor de treinta mililitros por minuto salvo indicación vital.",
                    "Catalogar como «seroma benigno» la salida súbita de líquido asalmonado abundante sin verificar la integridad de la fascia (riesgo de evisceración).",
                    "Atribuir taquicardia persistente posoperatoria únicamente a ansiedad o dolor sin descartar hemorragia oculta, sepsis, dehiscencia o embolia pulmonar.",
                ],
                "perlas": [
                    "ERAS en cesárea: vía oral a las 2–4 h, retiro de sonda Foley en 6–12 h, deambulación precoz y analgesia multimodal sin tramadol.",
                    "Paracetamol y AINE son seguros en lactancia; en embarazo evítalos desde la semana 20 y prohíbelos tras la 30 (FDA 2020).",
                    "Toda cesárea lleva compresión neumática mecánica; añade HBPM estratificando factores RCOG/ACOG/Caprini y respetando la ventana neuroaxial.",
                    "Endometritis poscesárea: clindamicina 900 mg IV c/8 h más gentamicina (cautela si TFG <30); no requieres antibiótico oral tras 24–48 h afebril.",
                    "Fiebre en picos >48–72 h pese a clindamicina + gentamicina obliga a considerar tromboflebitis pélvica séptica y valorar anticoagulación.",
                    "Líquido asalmonado abundante equivale a dehiscencia fascial hasta demostrar lo contrario; el íleo paralítico mejora corrigiendo potasio y bajando opioides.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 6 con los cuidados posoperatorios y complicaciones tempranas tras cirugía ginecoobstétrica: protocolo ERAS, tromboprofilaxis, fiebre poscesárea, herida, íleo y seguridad farmacológica en lactancia y embarazo.",
                "puentes": [
                    "Primero integremos los pilares ERAS en cesárea y tracemos la línea roja del tramadol en lactancia y los AINE en el embarazo.",
                    "Después estratifiquemos el riesgo trombótico con compresión mecánica universal y heparina de bajo peso molecular respetando el catéter neuroaxial.",
                    "Ahora repasemos las causas de fiebre poscesárea con enfoque en endometritis, ajuste renal de gentamicina y tromboflebitis pélvica séptica.",
                    "Revisemos cómo diferenciar seroma, hematoma, infección de herida, fascitis necrosante temprana y el signo asalmonado de dehiscencia fascial.",
                    "Enfoquemos el íleo paralítico posoperatorio, la corrección del potasio, la retención urinaria y las alarmas de lesión visceral oculta.",
                    "Concluyamos con las tendencias vitales en el pase de guardia, criterios seguros de egreso, anticoncepción y signos de alarma en casa.",
                ],
                "cierre": "Operar bien exige vigilar igual de bien: mueve pronto, evita tramadol en lactancia, prevén trombosis, busca cada foco de fiebre y rescata a tiempo.",
            },
            "tarjetas": [
                card("¿Qué tres acciones tempranas definen el protocolo ERAS posoperatorio en una cesárea no complicada?", "Inicio de dieta oral temprana (2–4 h), retiro precoz de la sonda de Foley (6–12 h) y deambulación asistida temprana (6–12 h) con analgesia multimodal."),
                card("¿Por qué difiere radicalmente la seguridad de los AINE entre la lactancia materna y el embarazo mayor de 20 o 30 semanas?", "En lactancia son seguros y pilar analgésico por paso mínimo a la leche; en embarazo se evitan desde la semana 20 (oligohidramnios, FDA 2020) y están contraindicados tras la 30 (cierre de conducto arterioso)."),
                card("¿Qué riesgo neonatal motivó la advertencia FDA 2017 contra el tramadol y la codeína durante la lactancia?", "En metabolizadores ultrarrápidos CYP2D6 aumentan el metabolito activo en leche materna causando sedación extrema y depresión respiratoria fatal en el lactante."),
                card("¿Qué profilaxis de tromboembolia venosa debe aplicarse de manera universal a toda mujer sometida a operación cesárea según ACOG?", "Profilaxis mecánica mediante compresión neumática intermitente hasta lograr deambulación plena, añadiendo HBPM según estratificación de factores de riesgo (RCOG/ACOG/Caprini)."),
                card("¿Qué precaución temporal es obligatoria antes de iniciar enoxaparina profiláctica tras retirar un catéter epidural de cesárea?", "Respetar al menos 12 horas tras la colocación o retiro del catéter neuroaxial (y confirmar hemostasia) para prevenir hematoma epidural compresivo."),
                card("¿Qué diferencia clínica orienta entre atelectasia basal y endometritis como causa de fiebre poscesárea?", "La atelectasia ocurre en las primeras 24–48 h sin hipersensibilidad uterina ni loquios fétidos y mejora con fisioterapia; la endometritis inicia días 2–5 con dolor uterino y loquios fétidos."),
                card("¿Cuál es el esquema antibiótico IV de primera línea para endometritis poscesárea y qué precaución renal aplica?", "Clindamicina 900 mg IV c/8 h más gentamicina IV (1.5 mg/kg c/8 h o 5 mg/kg c/24 h); ajustar intervalo por TFG/niveles y evitar gentamicina si TFG <30 salvo indicación vital."),
                card("Cuando una paciente con endometritis cumple 24 a 48 horas afebril con mejoría clínica tras clindamicina + gentamicina IV, ¿requiere antibióticos orales al egreso?", "No; la evidencia clínica demuestra que suspender el tratamiento al cumplir 24–48 h afebril y asintomática ofrece igual eficacia sin necesidad de curso oral adicional."),
                card("¿Qué diagnóstico debes sospechar ante fiebre en picos persistente por más de 48–72 horas pese a clindamicina y gentamicina bien dosificadas en poscesárea?", "Tromboflebitis pélvica séptica (diagnóstico de exclusión); suele afectar la vena ovárica derecha y requiere añadir anticoagulación terapéutica manteniendo antibióticos."),
                card("¿Qué signo en el apósito o incisión alerta inmediatamente de una dehiscencia fascial aguda tras una cesárea?", "La salida súbita de líquido serohemático rosado abundante («asalmonado»); obliga a explorar estérilmente la integridad de la aponeurosis."),
                card("¿Qué conjunto de medidas constituye la primera línea en el manejo del íleo paralítico posoperatorio no complicado?", "Ayuno temporal o líquidos según tolerancia, cristaloides balanceados, corrección de potasio/magnesio, reducción de opioides, goma de mascar y movilización precoz."),
                card("¿Por qué está prohibido usar nitrofurantoína si sospechas pielonefritis poscesárea como causa de fiebre?", "Porque la nitrofurantoína no alcanza concentraciones terapéuticas en el parénquima renal ni en sangre; se reserva únicamente para cistitis aguda no complicada."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente en su primer día poscesárea amamanta exclusivamente y presenta dolor incisional moderado. ¿Cuál es la conducta analgésica correcta según la evidencia ERAS y la alerta FDA 2017?",
                    [
                        ("Iniciar tramadol oral programado cada seis horas y suspender ibuprofeno", False, "Tramadol debe evitarse en lactancia (FDA 2017) e ibuprofeno sí es seguro y de primera línea."),
                        ("Indicar paracetamol y un AINE pautados (por ejemplo ibuprofeno) evitando tramadol y codeína", True, "Correcto: los AINE y el paracetamol tienen transferencia mínima a leche materna y reducen necesidad de opioides; tramadol arriesga depresión respiratoria neonatal."),
                        ("Indicar codeína oral combinada con reposo absoluto en cama 72 horas", False, "La codeína comparte la alerta FDA 2017 y el reposo prolongado dispara trombosis e íleo."),
                        ("Retirar la analgesia para que la paciente no enmascare fiebre", False, "El dolor intenso impide movilidad, lactancia y fisioterapia respiratoria; no enmascara fiebre ni sepsis si se vigilan signos vitales."),
                    ],
                ),
                preg(
                    2,
                    "Respecto al uso de antiinflamatorios no esteroideos durante el embarazo (en contraste con el posparto lactante), ¿qué advierte la alerta regulatoria FDA 2020?",
                    [
                        ("Son completamente inocuos hasta el día exacto del parto", False, "Pueden causar disfunción renal fetal grave y cierre prematuro del conducto arterioso."),
                        ("Solo están contraindicados durante las primeras cuatro semanas de gestación", False, "La alerta específica se centra en la segunda mitad del embarazo."),
                        ("Evitarlos desde la semana 20 por riesgo de oligohidramnios y contraindicados después de la semana 30 por cierre del conducto arterioso", True, "Exacto: decisión clínica clave para diferenciar analgesia segura en lactancia frente a riesgos fetales en embarazo."),
                        ("Solo pueden usarse por vía intramuscular semanal a partir de la semana 34", False, "La vía sistémica también atraviesa la placenta y está contraindicada tras la semana 30."),
                    ],
                ),
                preg(
                    3,
                    "En el día tres tras una cesárea urgente con membranas rotas prolongadas, una paciente presenta fiebre de 38.7 °C, útero blando muy doloroso, loquios fétidos y TFG estimada de 78 mL/min. ¿Cuál es el tratamiento IV de primera línea?",
                    [
                        ("Clindamicina 900 mg IV c/8 h más gentamicina IV (1.5 mg/kg c/8 h o 5 mg/kg c/24 h)", True, "Correcto: cubre la flora polimicrobiana ascendente de la endometritis poscesárea; vigilar siempre función renal antes y durante gentamicina."),
                        ("Nitrofurantoína oral cada doce horas", False, "No alcanza niveles uterinos ni sistémicos para tratar endometritis."),
                        ("Espirómetro incentivo únicamente sin antibióticos", False, "Útil en atelectasia de las primeras 24–48 h, insuficiente y peligroso en endometritis bacteriana."),
                        ("Cefalexina oral en monoterapia ambulatoria", False, "No brinda cobertura anaerobia ni gramnegativa suficiente para endometritis poscesárea."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente tratada con clindamicina y gentamicina IV por endometritis continúa con fiebre en picos de 39 °C después de 72 horas pese a descartar absceso, infección de herida o IVU en la exploración y tomografía pélvica sin colecciones. ¿Qué entidad sospechas y qué añades?",
                    [
                        ("Atelectasia fisiológica; suspender todos los antibióticos", False, "Una atelectasia no produce fiebre persistente de 39 °C al quinto día poscesárea."),
                        ("Mastitis congestiva del día dos; aplicar hielo únicamente", False, "No explica los picos sépticos persistentes sin signos mamarios."),
                        ("Efecto benigno del paracetamol; doblar la dosis", False, "El paracetamol reduce fiebre, no causa picos sépticos refractarios."),
                        ("Tromboflebitis pélvica séptica; añadir anticoagulación terapéutica manteniendo cobertura antibiótica", True, "Correcto: diagnóstico de exclusión ante fiebre refractaria >48–72 h pese a terapia antibiótica adecuada para endometritis."),
                    ],
                ),
                preg(
                    5,
                    "¿En qué momento se considera apropiada la profilaxis de tromboembolia venosa en una paciente obesa sometida a cesárea de urgencia con bloqueo epidural?",
                    [
                        ("Omitir cualquier profilaxis hasta que aparezca edema en la pantorrilla", False, "La profilaxis busca prevenir la trombosis y la embolia pulmonar mortal antes de que ocurran."),
                        ("Iniciar enoxaparina diez minutos antes de retirar el catéter epidural", False, "Viola la ventana segura neuroaxial y provoca riesgo severo de hematoma epidural."),
                        ("Compresión neumática inmediata más enoxaparina profiláctica respetando al menos 12 horas tras el retiro del catéter neuroaxial", True, "Exacto: combina protección mecánica universal e inicio farmacológico seguro según ACOG/RCOG/ASRA."),
                        ("Colocar únicamente medias elásticas tras siete días de reposo absoluto en cama", False, "El reposo prolongado dispara el riesgo trombótico y contradice ERAS."),
                    ],
                ),
                preg(
                    6,
                    "A los cinco días poscesárea notas en la herida quirúrgica un drenaje abundante de líquido color rosado asalmonado tras un acceso de tos. ¿Qué acción diagnóstica inmediata evita un desastre?",
                    [
                        ("Indicar solo cambio de apósito y egreso porque carece de pus", False, "El líquido asalmonado es el signo clásico de dehiscencia fascial aguda, no un seroma inocuo."),
                        ("Explorar con técnica estéril la integridad de la aponeurosis y, si está dehiscente, cubrir húmedo y preparar reparación urgente en quirófano", True, "Correcto: detectar a tiempo una dehiscencia fascial evita evisceración, peritonitis y choque séptico."),
                        ("Aplicar crema esteroidea tópica para disminuir la inflamación", False, "Afecta la cicatrización y enmascara una falla estructural mayor."),
                        ("Aumentar dosis de laxantes y revalorar en tres semanas en consulta", False, "Demora inadmisible ante riesgo inmediato de evisceración."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente con herida poscesárea en día dos presenta dolor extremo desproporcionado a un discreto eritema, edema leñoso, ampollas violáceas, crepitación y presión de 84/50 mmHg. ¿Cuál es la prioridad inmediata?",
                    [
                        ("Mantener compresas tibias y revalorar en 24 horas", False, "La fascitis necrosante avanza en horas con altísima mortalidad si no se desbrida."),
                        ("Solo iniciar antibiótico oral para celulitis simple", False, "Totalmente insuficiente ante infección necrosante y choque séptico."),
                        ("Colocar únicamente un drenaje de seroma en la cama", False, "No reseca el tejido fascial necrótico ni controla la toxemia."),
                        ("Reanimación de sepsis, antibióticos IV de amplio espectro (con clindamicina) y desbridamiento quirúrgico emergente", True, "Exacto: sospecha de fascitis necrosante temprana (por ejemplo estreptococo grupo A o Clostridium) que exige cirugía inmediata."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál de los siguientes hallazgos ayuda a distinguir un íleo paralítico poscesárea simple de una obstrucción mecánica o complicación séptica abdominal?",
                    [
                        ("Distensión difusa timpánica sin fiebre ni defensa peritoneal, con aire en intestino delgado y colon sin punto de transición", True, "Correcto: el íleo responde a soporte, electrolitos y menor uso de opioides, mientras que punto de transición o sepsis exigen imagen avanzada/cirugía."),
                        ("Taquicardia de 130 lpm, fiebre de 39 °C y dolor abdominal localizado en rebote", False, "Datos claros de peritonitis, absceso o perforación, no íleo simple."),
                        ("Presencia de líquido asalmonado abundante empapando la cama", False, "Corresponde a dehiscencia fascial aguda."),
                        ("Vómito fecaloide persistente tras cinco días con niveles hidroaéreos escalonados y colon colapsado", False, "Sugiere firmemente obstrucción mecánica por brida o hernia interna."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Fiebre poscesárea, selección renal segura y rescate en lactancia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una paciente en su día tres poscesárea urgente (IMC 36, lactando) que presenta fiebre de 38.6 °C en dos tomas, útero subinvolucionado y doloroso, y loquios fétidos. Su creatinina basal es normal (TFG 85 mL/min). ¿Qué esquema empírico y qué analgésico eliges?",
                        "opciones": [
                            {"t": "Clindamicina 900 mg IV c/8 h + gentamicina IV; analgesia con paracetamol e ibuprofeno evitando tramadol", "ok": True, "ir": "n2", "fb": "Exacto: primera línea en endometritis poscesárea y analgesia segura en lactancia (sin tramadol, FDA 2017)."},
                            {"t": "Nitrofurantoína oral + tramadol programado cada 6 horas", "ok": False, "ir": "n1", "fb": "Nitrofurantoína no sirve en endometritis y tramadol está desaconsejado en lactancia (FDA 2017)."},
                            {"t": "Solo espirómetro incentivo porque aún es fiebre por atelectasia", "ok": False, "ir": "n1", "fb": "Dolor uterino más loquios fétidos en día tres exigen tratamiento inmediato de endometritis."},
                        ],
                    },
                    "n2": {
                        "texto": "Al día cinco (tras 48 h con clindamicina + gentamicina), la paciente continúa con picos de 39 °C aunque se siente bien entre ellos. La herida está limpia, el urocultivo es negativo y la tomografía pélvica descarta absceso y dehiscencia. ¿Qué hipótesis encabeza tu diferencial?",
                        "opciones": [
                            {"t": "Reacción normal al ibuprofeno en la leche materna", "ok": False, "ir": "n2", "fb": "El ibuprofeno no provoca picos febriles sépticos de 39 °C."},
                            {"t": "Tromboflebitis pélvica séptica; valorar anticoagulación terapéutica manteniendo antibióticos IV", "ok": True, "ir": "n3", "fb": "Criterio clínico excelente: fiebre persistente >48–72 h pese a antibiótico adecuado sin colección drenable."},
                            {"t": "Egresar hoy sin cambios porque ya recibió tres días de hospital", "ok": False, "ir": "n2", "fb": "Egresar con fiebre de 39 °C expone a embolia séptica grave."},
                        ],
                    },
                    "n3": {
                        "texto": "Mientras planeas el manejo, notas que el apósito quirúrgico inferior se mancha súbitamente con líquido rosado asalmonado tras un estornudo fuerte. ¿Qué realizas antes de continuar?",
                        "opciones": [
                            {"t": "Desinfectar por fuera sin explorar ni tocar la herida", "ok": False, "ir": "n3", "fb": "Puede pasar por alto una dehiscencia fascial aguda."},
                            {"t": "Explorar con técnica estéril la fascia profunda para descartar dehiscencia; si cede la fascia, cubrir húmedo y activar cirugía urgente", "ok": True, "ir": "fin", "fb": "Dominaste el rescate integral de las complicaciones poscesárea."},
                            {"t": "Indicar tramadol IM y reposo absoluto por una semana", "ok": False, "ir": "n3", "fb": "Ignora el signo de dehiscencia fascial y vuelve a usar tramadol en lactancia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el Bloque 6 de GyO R1: ERAS en cesárea, profilaxis TEV, fiebre poscesárea, herida, íleo y seguridad farmacológica en lactancia y embarazo.",
                    },
                },
            },
            "guias": [
                {"nombre": "ERAS Society Guidelines — Postoperative Care in Cesarean Delivery, Part 3 (AJOG)", "anio": 2019, "url": "https://doi.org/10.1016/j.ajog.2019.04.012"},
                {"nombre": "ACOG Practice Bulletin No. 196 — Thromboembolism in Pregnancy", "anio": 2018, "url": "https://doi.org/10.1097/AOG.0000000000002706"},
                {"nombre": "RCOG Green-top Guideline No. 37a — Reducing the Risk of VTE During Pregnancy and the Puerperium", "anio": 2015, "url": "https://www.rcog.org.uk/guidance/browse-all-guidance/green-top-guidelines/reducing-the-risk-of-thrombosis-and-embolism-during-pregnancy-and-the-puerperium-green-top-guideline-no-37a/"},
                {"nombre": "FDA Drug Safety Communication — Use of Codeine and Tramadol Medicines in Breastfeeding Mothers", "anio": 2017, "url": "https://www.fda.gov/Drugs/DrugSafety/ucm549679.htm"},
                {"nombre": "FDA Drug Safety Communication — Avoid Use of NSAIDs in Pregnancy at 20 Weeks or Later", "anio": 2020, "url": "https://www.fda.gov/drugs/drug-safety-and-availability/fda-recommendations-avoiding-use-nsaids-pregnancy-20-weeks-or-later-because-they-can-result-low"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(6, build_lessons(), anio="R1")
